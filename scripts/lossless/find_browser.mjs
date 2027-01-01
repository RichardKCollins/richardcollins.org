// Find a running box-chrome browser through its local DevTools port.
// The "External browser" window is only a viewer and is never used for capture.
import fs from "node:fs";
import path from "node:path";
import os from "node:os";
import { spawnSync } from "node:child_process";

const LEGACY_PORT = 9223;
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const progress = (s) => console.error(s);

function validPort(n) {
  return Number.isInteger(n) && n > 0 && n <= 65535;
}

function displayNumber(display) {
  const m = /^:(\d+)(?:\.\d+)?$/.exec(display || "");
  return m && Number(m[1]) > 0 ? Number(m[1]) : 1;
}

export function runningBrowsers(procRoot = "/proc") {
  const found = [];
  let entries = [];
  try { entries = fs.readdirSync(procRoot); } catch { return found; }
  for (const pid of entries) {
    if (!/^\d+$/.test(pid)) continue;
    try {
      const base = path.join(procRoot, pid);
      const comm = fs.readFileSync(path.join(base, "comm"), "utf8").trim();
      if (!/^(chrome|chromium|chromium-browse)/i.test(comm)) continue;
      // Chrome may rewrite its NUL-separated arguments into one space-separated string.
      const args = fs.readFileSync(path.join(base, "cmdline"), "utf8").split(/[\0\s]+/).filter(Boolean);
      if (args.some((a) => a.startsWith("--type="))) continue;
      if (!args.includes("--class=box-chrome") || args.includes("--class=sand-external-view")) continue;
      const value = (name) => {
        const a = args.find((x) => x.startsWith(name + "="));
        return a ? a.slice(name.length + 1) : undefined;
      };
      const portArg = value("--remote-debugging-port");
      if (portArg === undefined) continue;
      let port = Number(portArg);
      const profile = value("--user-data-dir");
      if (port === 0 && profile) {
        port = Number(fs.readFileSync(path.join(profile, "DevToolsActivePort"), "utf8").split("\n")[0]);
      }
      if (!validPort(port)) continue;
      let display = null;
      try {
        const env = fs.readFileSync(path.join(base, "environ"), "utf8").split("\0");
        const item = env.find((e) => e.startsWith("DISPLAY="));
        if (item) display = displayNumber(item.slice(8));
      } catch {}
      found.push({ port, display, pid: Number(pid) });
    } catch {
      // Processes can exit while they are being read.
    }
  }
  return found;
}

export async function probe(port) {
  try {
    const r = await fetch(`http://127.0.0.1:${port}/json/version`, { signal: AbortSignal.timeout(1500) });
    if (!r.ok) return null;
    const v = await r.json();
    if (!/^(Chrome|HeadlessChrome|Chromium)\//.test(v.Browser || "")) return null;
    const w = new URL(v.webSocketDebuggerUrl);
    if (w.protocol !== "ws:" || !["127.0.0.1", "localhost", "[::1]"].includes(w.hostname) || Number(w.port) !== port) return null;
    return { port, browser: v.Browser };
  } catch {
    return null;
  }
}

function portBase() {
  const launchers = ["/opt/sand/sand-host/box-launchers/box-chrome", "/usr/local/libexec/sand/box-chrome"];
  for (const f of launchers) {
    try {
      const s = fs.readFileSync(f, "utf8");
      const m = /^SAND_BOX_CDP_PORT_BASE=(\d+)\s*$/m.exec(s);
      return { base: m ? Number(m[1]) : 9222, prepare: s.includes("--sand-prepare") };
    } catch {}
  }
  return { base: 9222, prepare: false };
}

function ordered() {
  const current = displayNumber(process.env.DISPLAY);
  const { base } = portBase();
  const list = runningBrowsers().map((b) => ({
    ...b,
    display: b.display ?? (b.port > base ? b.port - base : null),
  }));
  list.sort((a, b) => {
    const rank = (x) => (x.display === current ? 0 : 1);
    return rank(a) - rank(b) || (a.display ?? 9999) - (b.display ?? 9999) || a.port - b.port;
  });
  return list;
}

async function findRunning() {
  const seen = new Set();
  const candidates = ordered();
  for (const c of candidates) {
    if (seen.has(c.port)) continue;
    seen.add(c.port);
    const ok = await probe(c.port);
    if (ok) return { ...c, ...ok };
  }
  // Compatibility with the previous fixed port, only if no box-chrome browser was found.
  if (candidates.length === 0) {
    const ok = await probe(LEGACY_PORT);
    if (ok) return { ...ok, display: 1 };
  }
  return null;
}

export async function findBrowser() {
  progress("Looking for a running desktop Chrome for article capture...");
  const existing = await findRunning();
  if (existing) return existing;

  const launcher = "/usr/local/bin/box-chrome";
  if (!fs.existsSync(launcher)) {
    throw new Error("No running desktop Chrome was found, and the box-chrome launcher is not installed. Nothing captured.");
  }

  let display = displayNumber(process.env.DISPLAY);
  if (!fs.existsSync(`/tmp/.X11-unix/X${display}`)) {
    const available = [1, 2, 3, 4, 5, 6, 7, 8].find((n) => fs.existsSync(`/tmp/.X11-unix/X${n}`));
    if (!available) throw new Error("No desktop Chrome is running and no desktop display is available. Nothing captured.");
    display = available;
  }

  const info = portBase();
  const external = process.env.SAND_BOX_EXTERNAL_BROWSER_DESKTOP === "1";
  if (external && !info.prepare) {
    throw new Error("Desktop launches open the External browser viewer, and box-chrome has no supported way to prepare a direct browser. Nothing captured.");
  }
  // --sand-prepare starts the same desktop Chrome without opening a window,
  // and bypasses the External browser viewer without changing system settings.
  const args = info.prepare ? ["--sand-prepare"] : [];
  const env = { ...process.env, DISPLAY: `:${display}` };
  delete env.DBUS_SESSION_BUS_ADDRESS;
  progress(`No desktop Chrome is running. Starting one on display :${display} with box-chrome...`);

  const logDir = fs.mkdtempSync(path.join(os.tmpdir(), "x-article-browser-"));
  const logFile = path.join(logDir, "launch.log");
  const fd = fs.openSync(logFile, "w");
  let result;
  let detail = "";
  try {
    result = spawnSync(launcher, args, { env, stdio: ["ignore", fd, fd], timeout: 120000, killSignal: "SIGKILL" });
    detail = fs.readFileSync(logFile, "utf8").trim().split("\n").slice(-8).join("\n");
  } finally {
    fs.closeSync(fd);
    fs.rmSync(logDir, { recursive: true, force: true });
  }
  for (let i = 0; i < 20; i++) {
    const b = await findRunning();
    if (b) return b;
    if (result.error || result.status !== 0) break;
    await sleep(500);
  }
  const status = result.error ? result.error.message : `exit status ${result.status}`;
  throw new Error(`box-chrome did not provide a desktop Chrome (${status}). Nothing captured.${detail ? "\n" + detail : ""}`);
}
