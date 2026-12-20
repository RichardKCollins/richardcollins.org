// Capture the fully rendered HTML of an X Article from the visible desktop Chrome
// via its local DevTools port (127.0.0.1:9223), then download its images locally
// so scripts/lossless/publish_from_browser_html.py can read it like a
// "Webpage, Complete" save. Node 24+ (built-in WebSocket), no npm packages.
//
// Usage: node capture_rendered_article.mjs <status_id> <out_dir>
import fs from "node:fs";
import path from "node:path";

const [statusId, outDir] = process.argv.slice(2);
if (!statusId || !outDir) { console.error("usage: node capture_rendered_article.mjs <status_id> <out_dir>"); process.exit(2); }
const url = `https://x.com/RichardKCollin2/article/${statusId}`;
const PORT = 9223;

const created = await (await fetch(`http://127.0.0.1:${PORT}/json/new?about:blank`, { method: "PUT" })).json();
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
// Scroll through the body so lazy-loaded images and blocks are rendered.
await evalJs(`(async () => { for (let y = 0; y < document.body.scrollHeight; y += 800) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 250)); } window.scrollTo(0, 0); })()`);
await new Promise((r) => setTimeout(r, 2000));

let html = await evalJs("document.documentElement.outerHTML");
await fetch(`http://127.0.0.1:${PORT}/json/close/${created.id}`);
ws.close();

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
const outHtml = path.join(outDir, `${statusId}.html`);
fs.writeFileSync(outHtml, "<!DOCTYPE html>\n" + html, "utf8");
console.log(`OK captured ${url}`);
console.log(`html: ${outHtml} (${fs.statSync(outHtml).size} bytes)`);
console.log(`images: ${saved.length}`);
for (const s of saved) console.log(`  ${s}`);
