// Capture the fully rendered HTML of an X Article from the visible desktop Chrome
// via the local DevTools port discovered by find_browser.mjs, then download its images locally
// so scripts/lossless/publish_from_browser_html.py can read it like a
// "Webpage, Complete" save. Node 24+ (built-in WebSocket), no npm packages.
//
// Usage: node capture_rendered_article.mjs <status_id> <out_dir>
import fs from "node:fs";
import path from "node:path";
import { findBrowser } from "./find_browser.mjs";

const [statusId, outDir] = process.argv.slice(2);
if (!statusId || !outDir) { console.error("usage: node capture_rendered_article.mjs <status_id> <out_dir>"); process.exit(2); }
const url = `https://x.com/RichardKCollin2/article/${statusId}`;
let browser;
try {
  browser = await findBrowser();
} catch (e) {
  console.error(`Error: ${e.message}`);
  process.exit(1);
}
const PORT = browser.port;
console.error(`Using ${browser.browser} on display :${browser.display ?? "unknown"}, local port ${PORT}.`);

const tabResponse = await fetch(`http://127.0.0.1:${PORT}/json/new?about:blank`, { method: "PUT" });
if (!tabResponse.ok) {
  console.error(`Error: could not open a new capture tab (HTTP ${tabResponse.status}). Nothing captured.`);
  process.exit(1);
}
const created = await tabResponse.json();
const ws = new WebSocket(created.webSocketDebuggerUrl);
await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
let nextId = 1; const pending = new Map();
ws.onmessage = (ev) => { const m = JSON.parse(ev.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } };
const send = (method, params = {}) => new Promise((res) => { const id = nextId++; pending.set(id, res); ws.send(JSON.stringify({ id, method, params })); });
const evalJs = async (expr) => { const r = await send("Runtime.evaluate", { expression: expr, returnByValue: true, awaitPromise: true }); return r.result?.result?.value; };

await send("Page.enable");
await send("Page.navigate", { url });

let ready = false;
for (let i = 0; i < 60; i++) {
  await new Promise((r) => setTimeout(r, 1000));
  const ok = await evalJs(`!!document.querySelector('[data-article-part="title"]') && !!document.querySelector('[data-article-part="body"]')`);
  if (ok) { ready = true; break; }
}
if (!ready) {
  const snippet = await evalJs("document.body ? document.body.innerText.slice(0,300) : ''");
  console.error(`Error: article title/body did not render within 60 s. Page text: ${snippet}`);
  await fetch(`http://127.0.0.1:${PORT}/json/close/${created.id}`);
  process.exit(1);
}
console.error("Article rendered. Scrolling to load all images and blocks...");
// Scroll through the body so lazy-loaded images and blocks are rendered.
await evalJs(`(async () => { for (let y = 0; y < document.body.scrollHeight; y += 800) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 250)); } window.scrollTo(0, 0); })()`);
await new Promise((r) => setTimeout(r, 2000));

const capture = await evalJs(`(() => {
  const title = document.querySelector('[data-article-part="title"]');
  const body = document.querySelector('[data-article-part="body"]');
  const parts = [...document.querySelectorAll('[data-article-part="cover"], [data-article-part="body"]')];
  const images = parts.flatMap((part) => [...part.querySelectorAll("img")].map((img) => img.getAttribute("src") || ""));
  return { url: location.href, title: title ? title.textContent.trim() : "", body: body ? body.textContent.trim() : "",
           hasBody: !!body, images: images.filter((src) => !src.includes("profile_images")),
           html: document.documentElement.outerHTML };
})()`);
await fetch(`http://127.0.0.1:${PORT}/json/close/${created.id}`);
ws.close();

// Refuse to save a viewer page, an empty page, or a different article.
let problem = "";
if (!capture || typeof capture.html !== "string") problem = "the rendered page could not be read";
else {
  let pageUrl = null;
  try { pageUrl = new URL(capture.url); } catch {}
  if (!pageUrl || pageUrl.protocol !== "https:" || !["x.com", "www.x.com", "twitter.com"].includes(pageUrl.hostname) ||
      !(pageUrl.pathname.split("/").includes(statusId) || /^\/i\/article\/\d+\/?$/.test(pageUrl.pathname))) problem = "the captured page is not the requested X article";
  else if (!capture.title || !capture.hasBody || (!capture.body && capture.images.length === 0)) problem = "the captured page has no article title or body";
}
if (problem) {
  console.error(`Error: ${problem}. Nothing captured.`);
  process.exit(1);
}
let html = capture.html;

fs.mkdirSync(outDir, { recursive: true });
const filesDir = path.join(outDir, `${statusId}_files`);
fs.mkdirSync(filesDir, { recursive: true });

// Collect image URLs inside cover/body article parts only.
const srcs = new Set();
for (const m of html.matchAll(/<img\b[^>]*\bsrc="([^"]+)"/g)) {
  const s = m[1].replace(/&amp;/g, "&");
  if (/pbs\.twimg\.com\/media\//.test(s)) srcs.add(s);
}
const saved = [];
console.error(`Downloading ${srcs.size} image(s) at original resolution...`);
for (const s of srcs) {
  const u = new URL(s);
  const base = path.basename(u.pathname);
  // Ask for the original resolution.
  u.searchParams.set("name", "orig");
  let resp = await fetch(u);
  if (!resp.ok) resp = await fetch(s);
  if (!resp.ok) { console.error(`Error: could not download image ${s} (HTTP ${resp.status})`); process.exit(1); }
  const buf = Buffer.from(await resp.arrayBuffer());
  fs.writeFileSync(path.join(filesDir, base), buf);
  for (const variant of new Set([s, s.replace(/&/g, "&amp;")])) {
    html = html.split(`src="${variant}"`).join(`src="./${statusId}_files/${base}"`);
  }
  saved.push(`${base} ${buf.length} bytes`);
}
// Embedded videos (added Dec 30, 2026): save each <video> file (MP4, up to 50 MB) and its
// poster image locally and point the saved HTML at those local files. If a video cannot be
// saved, its poster is still saved so the publisher can link to the video on X; if neither
// can be saved, stop with an error.
const videos = [];
const decode = (s) => s.replace(/&amp;/g, "&");
for (const vm of [...html.matchAll(/<video\b[^>]*>/g)]) {
  const tag = vm[0];
  const srcM = tag.match(/\ssrc="([^"]+)"/);
  const posterM = tag.match(/\sposter="([^"]+)"/);
  let posterLocal = null;
  if (posterM) {
    const pu = new URL(decode(posterM[1]), url);
    const pbase = path.basename(pu.pathname) + (path.extname(pu.pathname) ? "" : ".jpg");
    pu.searchParams.set("name", "orig");
    const pr = await fetch(pu);
    if (pr.ok) {
      fs.writeFileSync(path.join(filesDir, pbase), Buffer.from(await pr.arrayBuffer()));
      posterLocal = `./${statusId}_files/${pbase}`;
      html = html.split(posterM[0]).join(` poster="${posterLocal}"`);
    }
  }
  let videoLocal = null;
  if (srcM && /^https?:/.test(decode(srcM[1]))) {
    const vu = new URL(decode(srcM[1]));
    if (/\.mp4$/i.test(vu.pathname)) {
      const vr = await fetch(vu);
      if (vr.ok) {
        const buf = Buffer.from(await vr.arrayBuffer());
        if (buf.length <= 50 * 1024 * 1024) {
          const vbase = path.basename(vu.pathname);
          fs.writeFileSync(path.join(filesDir, vbase), buf);
          videoLocal = `./${statusId}_files/${vbase}`;
          html = html.split(srcM[0]).join(` src="${videoLocal}"`);
        }
      }
    }
  }
  if (!videoLocal && !posterLocal) {
    console.error(`Error: an embedded video could not be saved, and its poster image could not be saved either (${srcM ? srcM[1] : "no src"}).`);
    process.exit(1);
  }
  videos.push(`video ${videoLocal || "(not saved; poster kept)"} poster ${posterLocal || "(none)"}`);
}
// Videos that use blob: sources or only streaming playlists cannot be saved from the tag.
const blobVideos = [...html.matchAll(/<video\b[^>]*\ssrc="blob:/g)].length;
if (blobVideos) console.error(`Note: ${blobVideos} video(s) use blob: sources; the publisher keeps the poster with a link to X if the poster was saved, otherwise it stops.`);

// Every article image must be present locally before the capture is reported as saved.
for (const src of capture.images) {
  const local = src.startsWith("https://") || src.startsWith("http://")
    ? `./${statusId}_files/${path.basename(new URL(src).pathname)}`
    : src;
  const localFile = local.startsWith(`./${statusId}_files/`) ? path.join(outDir, local.slice(2)) : "";
  if (!localFile || !fs.existsSync(localFile) || !html.includes(`src="${local}"`)) {
    console.error(`Error: an article image was not saved locally (${src || "image without src"}). Capture stopped.`);
    process.exit(1);
  }
}

const outHtml = path.join(outDir, `${statusId}.html`);
fs.writeFileSync(outHtml, "<!DOCTYPE html>\n" + html, "utf8");
console.log(`OK captured ${url}`);
console.log(`html: ${outHtml} (${fs.statSync(outHtml).size} bytes)`);
console.log(`images: ${saved.length}`);
for (const s of saved) console.log(`  ${s}`);
console.log(`finished: captured 1 article, ${saved.length} image(s)`);
console.log(`videos: ${videos.length}`);
for (const s of videos) console.log(`  ${s}`);
