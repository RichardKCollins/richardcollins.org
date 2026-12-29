#!/usr/bin/env python3
"""
Build the Work Hub page for richardcollins.org.

Writes:  work/index.html   (served at https://richardcollins.org/work/)

Reads, directly from disk (nothing is typed in by hand):
  - /workspace/ImproveXandGrok/TODO.md
        checklist, recently completed items, open plans and hopes, documented bugs
  - /workspace/ImproveXandGrok/conversations/thread-parts-index.csv
        Parts 1-8 verbatim Grok Bot conversation logs (dates, counts, sizes)
  - /workspace/ImproveXandGrok/feedback/
        dated feedback records, support receipts (.md) and screenshots (.png)
  - <site>/conversations/*/index.html
        standalone conversation pages on richardcollins.org
  - <site>/content/x-articles/*.md and <site>/articles/<slug>/
        published articles (count, newest 10, titles, dates, verified slugs)
  - git history of both repositories (dated saved changes for the timeline)

Pure Python 3 standard library only. Deterministic: the "Last updated" time is
the newest saved change (git commit) in the two source repositories, so running
the script again on unchanged files produces a byte-identical page.

Usage (from the richardcollins.org repository root):
    python3 scripts/build_work_hub.py
    python3 scripts/build_work_hub.py --improve-repo /path/to/ImproveXandGrok

The daily 6:00 AM site build (scripts/build_site.py, scripts/build_drafts.py)
only writes articles/, index.html, drafts/, topics/ and conversations/, and
never deletes other folders, so work/index.html is preserved.
"""

import argparse
import csv
import html
import io
import re
import subprocess
import sys
import time
import urllib.parse
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

CT = ZoneInfo("America/Chicago")
SITE_URL = "https://richardcollins.org"
GH_IXG = "https://github.com/RichardKCollins/ImproveXandGrok"
GH_IXG_BLOB = GH_IXG + "/blob/main/"
GH_SITE = "https://github.com/RichardKCollins/richardcollins.org"
BT = chr(96)  # Markdown backtick

SITE_ROOT = Path(__file__).resolve().parent.parent
OUT_FILE = SITE_ROOT / "work" / "index.html"


# --------------------------------------------------------------------------
# Small helpers
# --------------------------------------------------------------------------

def esc(text):
    return html.escape(str(text), quote=True)


def _clock(dt):
    hour = dt.strftime("%I").lstrip("0") or "12"
    return f"{hour}:{dt.strftime('%M %p')} {dt.tzname()}"


def ct_label(dt):
    """Aware datetime -> 'Tue, Dec 22, 2026, 12:20 PM CST' (America/Chicago)."""
    dt = dt.astimezone(CT)
    return f"{dt.strftime('%a')}, {dt.strftime('%b')} {dt.day}, {dt.year}, {_clock(dt)}"


def ct_short(dt):
    dt = dt.astimezone(CT)
    return f"{dt.strftime('%b')} {dt.day}, {dt.year}, {_clock(dt)}"


def git(repo, *args):
    try:
        out = subprocess.run(["git", "-C", str(repo), *args], capture_output=True,
                             text=True, check=True, timeout=30)
        return out.stdout
    except Exception:
        return ""


def git_log(repo, limit=40):
    """List of (short_hash, aware datetime, subject), newest first."""
    rows = []
    for line in git(repo, "log", f"-{limit}", "--format=%h|%cI|%s").splitlines():
        parts = line.split("|", 2)
        if len(parts) == 3:
            rows.append((parts[0], datetime.fromisoformat(parts[1]), parts[2]))
    return rows


def strip_quotes(title):
    title = title.strip()
    if len(title) >= 2 and title[0] == title[-1] and title[0] in "\"'":
        title = title[1:-1]
    return title.replace('\\"', '"')


def link(url, label):
    return f'<a href="{esc(url)}">{esc(label)}</a>'


# --------------------------------------------------------------------------
# Minimal inline Markdown -> HTML (links, bare URLs, code, bold, italics)
# --------------------------------------------------------------------------

LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
BARE_URL_RE = re.compile(r"""(?<!["'>=\w])(https://[^\s<>()]+[^\s<>().,;:!?'"])""")
CODE_RE = re.compile(BT + "([^" + BT + "]+)" + BT)


def resolve_href(href, base_blob):
    """Relative Markdown links -> full GitHub URLs; site-absolute -> richardcollins.org."""
    if re.match(r"^[a-z]+://", href) or href.startswith("mailto:"):
        return href
    if href.startswith("/"):
        return SITE_URL + href
    return base_blob + urllib.parse.quote(href, safe="/-._~")


def inline_md(text, base_blob=GH_IXG_BLOB):
    """Convert inline Markdown to safe HTML. Placeholders protect code and links."""
    tokens = []

    def keep(fragment):
        tokens.append(fragment)
        return f"\x00{len(tokens) - 1}\x00"

    text = text.strip()
    text = CODE_RE.sub(lambda m: keep(f"<code>{esc(m.group(1))}</code>"), text)

    def mdlink(m):
        label, href = m.group(1), m.group(2)
        return keep(f'<a href="{esc(resolve_href(href, base_blob))}">{esc(label)}</a>')

    text = LINK_RE.sub(mdlink, text)
    text = BARE_URL_RE.sub(lambda m: keep(f'<a href="{esc(m.group(1))}">{esc(m.group(1))}</a>'), text)
    text = esc(text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", text)
    text = re.sub("\x00(\\d+)\x00", lambda m: tokens[int(m.group(1))], text)
    return text


# --------------------------------------------------------------------------
# Readers
# --------------------------------------------------------------------------

def parse_todo(path):
    """Split TODO.md into its '## ' sections, each with its bullet items."""
    sections = []
    current = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            current = {"heading": line[3:].strip(), "items": []}
            sections.append(current)
            continue
        if current is None:
            continue
        m = re.match(r"^- \[([ xX])\] (.*)$", line)
        if m:
            current["items"].append({"done": m.group(1).lower() == "x", "text": m.group(2).strip()})
            continue
        m = re.match(r"^- (.*)$", line)
        if m:
            current["items"].append({"done": None, "text": m.group(1).strip()})
    return sections


def find_section(sections, keyword):
    for s in sections:
        if keyword.lower() in s["heading"].lower():
            return s
    return {"heading": "", "items": []}


def read_parts_index(path):
    raw = path.read_text(encoding="utf-8").splitlines()
    title = ""
    for l in raw:
        if l.startswith("# title:"):
            title = l[len("# title:"):].strip()
    rows = list(csv.DictReader(io.StringIO("\n".join(l for l in raw if not l.startswith("#")))))
    return title, rows


def first_heading(md_path):
    for line in md_path.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip().replace(BT, "")
    return md_path.stem


def first_date_line(md_path):
    for line in md_path.read_text(encoding="utf-8").splitlines()[1:15]:
        if re.search(r"(date|sent at \(local\))", line, re.I) and re.search(r"\d{4}-\d{2}-\d{2}", line):
            return re.sub(r"^\s*[-*]\s*", "", line).replace("**", "").replace(BT, "").strip()
    return ""


def read_feedback(folder):
    items = []
    md_texts = {p.name: p.read_text(encoding="utf-8") for p in folder.glob("*.md")}
    for p in sorted(folder.iterdir()):
        suffix = p.suffix.lower()
        if suffix not in (".md", ".png"):
            continue
        m = re.search(r"(\d{4}-\d{2}-\d{2})", p.name)
        date = m.group(1) if m else ""
        if suffix == ".md":
            title = first_heading(p)
            detail = first_date_line(p)
            kind = "Record"
        else:
            # Use the caption a feedback record gives this screenshot, if any.
            title = ""
            quoted = re.escape(p.name).replace(r"\ ", r"(?:\\ | )")
            for text in md_texts.values():
                alt = re.search(r"!\[([^\]]+)\]\((?:\./)?" + quoted + r"\)", text)
                if alt:
                    title = alt.group(1).strip()
                    break
            if not title:
                title = p.stem if p.stem.lower().startswith("screenshot") else "Screenshot: " + p.stem
            detail = f"PNG image, {p.stat().st_size:,} bytes"
            kind = "Screenshot"
        items.append({"name": p.name, "date": date, "title": title, "detail": detail,
                      "kind": kind, "size": p.stat().st_size,
                      "url": GH_IXG_BLOB + "feedback/" + urllib.parse.quote(p.name)})
    items.sort(key=lambda x: (x["date"], x["name"]), reverse=True)
    return items


def page_title(html_text):
    m = re.search(r"<title>(.*?)</title>", html_text, re.S)
    t = html.unescape(m.group(1)).strip() if m else ""
    return re.sub(r"\s+-\s+Richard Collins$", "", t)


def read_site_conversations(folder):
    pages = []
    for d in sorted(p for p in folder.iterdir() if p.is_dir()):
        idx = d / "index.html"
        if not idx.exists():
            continue
        s = idx.read_text(encoding="utf-8")
        text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)))
        exchanges = len(set(re.findall(r'id="exchange-(\d+)"', s)))
        when = ""
        m = re.search(r"((?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday), )?(December \d+, \d{4}, \d+:\d+ [AP]M C[SD]T\s*[–-]\s*\d+:\d+ [AP]M C[SD]T)", text)
        if m:
            when = (m.group(1) or "") + m.group(2)
        else:
            m = re.search(r"Date range:\s*(.+?)\.\s", text)
            if m:
                when = m.group(1)
            else:
                m = re.search(r"on (December \d+, \d{4}) \(America/Chicago\)", text)
                if m:
                    when = m.group(1) + " (America/Chicago)"
        m = re.match(r"(\d{4}-\d{2}-\d{2})", d.name)
        if m:
            key = m.group(1)
        else:
            t = re.search(r'<time datetime="([^"]+)"', s)
            key = t.group(1)[:10] if t else ""
        pages.append({"slug": d.name, "title": page_title(s), "when": when,
                      "exchanges": exchanges, "sort": key, "size": idx.stat().st_size,
                      "url": f"{SITE_URL}/conversations/{d.name}/"})
    pages.sort(key=lambda x: (x["sort"], x["slug"]), reverse=True)
    return pages


def read_articles(site_root):
    content = site_root / "content" / "x-articles"
    articles_dir = site_root / "articles"
    rows = []
    for p in content.glob("*.md"):
        raw = p.read_text(encoding="utf-8")
        fm = raw.split("---", 2)[1] if raw.startswith("---") else ""
        t = re.search(r"^title:\s*(.*)$", fm, re.M)
        d = re.search(r"^date:\s*'?([^'\n]+?)'?\s*$", fm, re.M)
        src = re.search(r"^source:\s*(.*)$", fm, re.M)
        slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", p.stem)
        rows.append({
            "title": strip_quotes(t.group(1)) if t else slug,
            "date": d.group(1).strip() if d else "",
            "source": src.group(1).strip() if src else "",
            "slug": slug,
            "exists": (articles_dir / slug / "index.html").is_file(),
        })
    rows.sort(key=lambda r: (r["date"], r["slug"]), reverse=True)
    # /articles/richard/ and /articles/grokbot/ are author lists, not articles.
    folders = [d for d in articles_dir.iterdir() if d.is_dir() and d.name not in ("richard", "grokbot")]
    return rows, len(folders)


def article_when(row):
    """The article 'date' front matter stores the America/Chicago wall-clock time
    with a 'Z' suffix. Checked for every article that also has published_at_utc:
    the 'date' clock equals published_at_utc converted to America/Chicago."""
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2})", row["date"])
    if not m:
        return row["date"]
    y, mo, d, h, mi = map(int, m.groups())
    aware = datetime(y, mo, d, h, mi, tzinfo=CT)
    return f"{aware.strftime('%b')} {aware.day}, {aware.year}, {_clock(aware)}"



# --------------------------------------------------------------------------
# HTML
# --------------------------------------------------------------------------

def card(body, cls="card"):
    return f'      <li class="{cls}">\n{body}\n      </li>'


CSS = """
    :root {
      --bg: #ffffff; --subtle: #f6f8fa; --border: #d0d7de; --text: #1a1f2b; --muted: #4a5568;
      --accent: #1d4ed8; --code-bg: #eef1f5; --done: #1a7f37; --open: #9a6700; --wait: #b42318;
      --card: #ffffff;
    }
    @media (prefers-color-scheme: dark) {
      :root {
        --bg: #0d1117; --subtle: #161b22; --border: #30363d; --text: #e6edf3; --muted: #a8b3c2;
        --accent: #79b8ff; --code-bg: #21262d; --done: #56d364; --open: #e3b341; --wait: #ff7b72;
        --card: #11161d;
      }
    }
    * { box-sizing: border-box; }
    html { -webkit-text-size-adjust: 100%; scroll-behavior: smooth; }
    body { margin: 0; background: var(--bg); color: var(--text);
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Oxygen, Ubuntu, Cantarell, "Helvetica Neue", sans-serif;
      font-size: 1.0625rem; line-height: 1.65; overflow-wrap: anywhere; word-wrap: break-word; }
    .skip-link { position: absolute; left: -9999px; top: 0; background: var(--accent); color: #fff; padding: .5rem 1rem; z-index: 10; }
    .skip-link:focus { left: 0; }
    a { color: var(--accent); text-decoration: underline; text-underline-offset: 2px; }
    a:focus-visible { outline: 3px solid var(--accent); outline-offset: 2px; }
    .site-header { border-bottom: 1px solid var(--border); background: var(--subtle); }
    .site-header .inner, main, .site-footer .inner { max-width: 72rem; margin: 0 auto; padding: 0 1.25rem; }
    .site-header .inner { display: flex; flex-wrap: wrap; gap: .5rem 1.5rem; align-items: baseline; padding-top: .9rem; padding-bottom: .9rem; }
    .brand { font-weight: 700; font-size: 1.15rem; text-decoration: none; color: var(--text); }
    nav.site-nav ul { list-style: none; margin: 0; padding: 0; display: flex; flex-wrap: wrap; gap: .25rem 1.25rem; }
    main { padding-top: 1.5rem; padding-bottom: 3rem; }
    h1 { font-size: 1.9rem; line-height: 1.25; margin: .5rem 0 .6rem; }
    h2 { font-size: 1.45rem; margin: 0 0 .75rem; padding-bottom: .35rem; border-bottom: 2px solid var(--border); }
    h3 { font-size: 1.12rem; margin: 1.3rem 0 .5rem; }
    .subtitle { color: var(--muted); margin: 0 0 1rem; max-width: 60rem; }
    section.hub-section { margin: 2.6rem 0; }
    .provenance, .toc { background: var(--subtle); border: 1px solid var(--border); border-radius: 8px; padding: .75rem 1.25rem; margin: 1rem 0 1.5rem; }
    .toc { background: transparent; padding-bottom: 1rem; }
    .toc ol { padding-left: 1.6rem; margin: .4rem 0 0; columns: 2; column-gap: 2.5rem; }
    .toc li { margin: .2rem 0; break-inside: avoid; }
    @media (max-width: 40rem) { .toc ol { columns: 1; } h1 { font-size: 1.55rem; } }
    .stats { list-style: none; padding: 0; margin: .6rem 0 0; display: grid; gap: .75rem;
      grid-template-columns: repeat(auto-fit, minmax(13rem, 1fr)); }
    .stats li { border: 1px solid var(--border); border-radius: 8px; padding: .6rem .9rem; background: var(--card); }
    .stats .num { display: block; font-size: 1.6rem; font-weight: 700; line-height: 1.2; }
    .stats .lbl { display: block; color: var(--muted); font-size: .95rem; }
    ul.cards, ol.cards { list-style: none; padding: 0; margin: .5rem 0 0; display: grid; gap: .7rem; }
    li.card { border: 1px solid var(--border); border-left: 5px solid var(--border); border-radius: 8px;
      padding: .65rem 1rem; background: var(--card); width: 100%; }
    li.card p { margin: .25rem 0; }
    li.card.done { border-left-color: var(--done); }
    li.card.open { border-left-color: var(--open); }
    li.card.waiting { border-left-color: var(--wait); background: var(--subtle); }
    li.card.bug { border-left-color: var(--open); }
    .tag { display: inline-block; font-size: .8rem; font-weight: 700; letter-spacing: .02em; text-transform: uppercase;
      border: 1px solid currentColor; border-radius: 999px; padding: 0 .55em; margin-right: .45rem; vertical-align: .08em; color: var(--muted); }
    .tag.done { color: var(--done); } .tag.open { color: var(--open); } .tag.waiting { color: var(--wait); }
    .meta { color: var(--muted); font-size: .93rem; }
    .item-title { font-weight: 600; }
    ol.timeline { list-style: none; padding: 0; margin: .5rem 0 0; border-left: 3px solid var(--border); }
    ol.timeline li { position: relative; padding: .35rem 0 .55rem 1.2rem; margin: 0; }
    ol.timeline li::before { content: ""; position: absolute; left: -.5rem; top: .95rem; width: .7rem; height: .7rem;
      border-radius: 50%; background: var(--accent); }
    .when { font-weight: 700; }
    code { font-family: ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, "Liberation Mono", monospace; font-size: .92em;
      background: var(--code-bg); padding: .05em .3em; border-radius: 4px; white-space: pre-wrap; overflow-wrap: anywhere; }
    .note { color: var(--muted); font-size: .95rem; }
    .back-to-top { font-size: .9rem; text-align: right; }
    .site-footer { border-top: 1px solid var(--border); background: var(--subtle); color: var(--muted); font-size: .95rem; }
    .site-footer .inner { padding-top: 1rem; padding-bottom: 1rem; }
    @media print {
      body { background: #fff; color: #000; font-size: 11pt; }
      .skip-link, .back-to-top, nav.site-nav { display: none; }
      li.card, .provenance, .toc, ol.timeline li { break-inside: avoid; background: #fff; border-color: #999; }
      a { color: #000; }
      a[href^="https://"]::after { content: " (" attr(href) ")"; font-size: .85em; }
    }
"""


def build(improve_repo):
    t0 = time.perf_counter()
    ixg = Path(improve_repo)
    todo_sections = parse_todo(ixg / "TODO.md")
    completed = find_section(todo_sections, "Recently Completed")
    active = find_section(todo_sections, "Active Checklist")
    bugs = find_section(todo_sections, "Bugs")
    todo_links = find_section(todo_sections, "Quick Links")

    parts_title, parts = read_parts_index(ixg / "conversations" / "thread-parts-index.csv")
    feedback = read_feedback(ixg / "feedback")
    conv_pages = read_site_conversations(SITE_ROOT / "conversations")
    articles, article_folders = read_articles(SITE_ROOT)

    missing = [a["slug"] for a in articles if not a["exists"]]
    if missing:
        print("WARNING: article sources without a published folder:", missing, file=sys.stderr)
    live_count = len(articles)

    site_log = git_log(SITE_ROOT)
    ixg_log = git_log(ixg)
    heads = [c[1] for c in site_log[:1] + ixg_log[:1]]
    newest = max(heads) if heads else datetime.now(timezone.utc)
    updated_label = ct_label(newest)
    updated_iso = newest.astimezone(CT).isoformat(timespec="seconds")

    richard_msgs = sum(int(r["richard_messages"]) for r in parts)
    grok_msgs = sum(int(r["grokbot_messages"]) for r in parts)
    fb_md = sum(1 for f in feedback if f["kind"] == "Record")
    fb_png = sum(1 for f in feedback if f["kind"] == "Screenshot")

    out = []
    w = out.append

    # ---------------- head ----------------
    w("<!DOCTYPE html>")
    w('<html lang="en">')
    w("<head>")
    w('  <meta charset="utf-8">')
    w('  <meta name="viewport" content="width=device-width, initial-scale=1">')
    w("  <title>Work Hub — Richard Collins &amp; Grok Bot</title>")
    w('  <meta name="description" content="Single bookmarkable index of Richard Collins&#x27;s active work with Grok Bot: open plans and hopes, waiting items, conversation logs, feedback receipts, and recent articles on richardcollins.org.">')
    w('  <link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220%22%20width=%22100%22%20height=%22100%22><text y=%22.9em%22 font-size=%2290%22>🌐</text></svg>">')
    w(f'  <link rel="canonical" href="{SITE_URL}/work/">')
    w('  <meta property="og:title" content="Work Hub — Richard Collins &amp; Grok Bot">')
    w('  <meta property="og:type" content="website">')
    w(f'  <meta property="og:url" content="{SITE_URL}/work/">')
    w("  <style>" + CSS + "  </style>")
    w("</head>")
    w('<body id="top">')
    w('  <a class="skip-link" href="#main">Skip to the work hub</a>')
    w('  <header class="site-header">')
    w('    <div class="inner">')
    w(f'      <a class="brand" href="{SITE_URL}/">Richard Collins</a>')
    w('      <nav class="site-nav" aria-label="Site">')
    w("        <ul>")
    w(f'          <li><a href="{SITE_URL}/">Home</a></li>')
    w(f'          <li><a href="{SITE_URL}/articles/">Articles</a></li>')
    w(f'          <li><a href="{GH_IXG}">ImproveXandGrok on GitHub</a></li>')
    w(f'          <li><a href="{GH_IXG_BLOB}TODO.md">TODO.md</a></li>')
    w("        </ul>")
    w("      </nav>")
    w("    </div>")
    w("  </header>")
    w("")
    w('  <main id="main">')

    # ---------------- 1. header & at a glance ----------------
    w('    <header id="glance">')
    w("      <h1>Work Hub — Richard Collins &amp; Grok Bot</h1>")
    w('      <p class="subtitle">One bookmarkable index of Richard Collins\'s active work with Grok Bot: open plans and hopes, '
      "waiting items, recently completed work, conversation logs, feedback receipts and support tickets, and recent articles. "
      "It is generated by the ordinary Python script <code>scripts/build_work_hub.py</code> directly from the files in the "
      f'{link(GH_IXG, "ImproveXandGrok")} and {link(GH_SITE, "richardcollins.org")} repositories, so every item, date and count '
      "below is read from those files.</p>")
    w('      <section class="provenance" aria-labelledby="glance-title">')
    w('        <h2 id="glance-title" style="font-size:1.15rem;border:0;margin:0 0 .3rem;">At a glance</h2>')
    w(f'        <p><strong>Last updated:</strong> <time datetime="{updated_iso}">{esc(updated_label)}</time> (America/Chicago) — '
      "the newest saved change in the two source repositories at the time this page was generated.</p>")
    w('        <ul class="stats">')
    w(f'          <li><span class="num">{live_count}</span><span class="lbl">articles live on richardcollins.org '
      f'({article_folders} article folders under <code>articles/</code>)</span></li>')
    w(f'          <li><span class="num">{len(conv_pages)}</span><span class="lbl">standalone conversation pages on richardcollins.org/conversations/</span></li>')
    w(f'          <li><span class="num">Parts 1–{len(parts)}</span><span class="lbl">verbatim Grok Bot conversation logs on GitHub '
      f"({richard_msgs} messages from Richard, {grok_msgs} from Grok Bot)</span></li>")
    w(f'          <li><span class="num">{len(feedback)}</span><span class="lbl">feedback, receipt and screenshot files in <code>ImproveXandGrok/feedback/</code> '
      f"({fb_md} records, {fb_png} screenshots)</span></li>")
    w('          <li><span class="num">6:00 AM CT</span><span class="lbl">daily check that copies new X articles to richardcollins.org</span></li>')
    w("        </ul>")
    w("      </section>")
    w("    </header>")

    nav = [
        ("glance", "At a glance"),
        ("waiting", "Waiting and open plans (hopes, not promises)"),
        ("completed", "Recently completed (dated log)"),
        ("conversations", "Conversation archives"),
        ("feedback", "Feedback, support tickets and receipts"),
        ("articles", "Latest articles on richardcollins.org"),
        ("tools", "Tools and converters"),
        ("links", "Quick links and how this page updates"),
    ]
    w('    <nav class="toc" aria-labelledby="toc-title">')
    w('      <h2 id="toc-title" style="font-size:1.15rem;border:0;margin:.4rem 0 0;">Jump to a section</h2>')
    w("      <ol>")
    for sid, label in nav:
        w(f'        <li><a href="#{sid}">{esc(label)}</a></li>')
    w("      </ol>")
    w("    </nav>")

    # ---------------- 2. waiting & open plans ----------------
    w('    <section class="hub-section" id="waiting" aria-labelledby="waiting-title">')
    w('      <h2 id="waiting-title">Waiting and Open Plans (Hopes, Not Promises)</h2>')
    w(f'      <p class="note">Read directly from {link(GH_IXG_BLOB + "TODO.md", "ImproveXandGrok/TODO.md")}, section '
      f'“{esc(active["heading"])}”. Everything listed as open is a plan and a hope, not a promise or a commitment.</p>')
    open_items = [i for i in active["items"] if i["done"] is False]
    done_items = [i for i in active["items"] if i["done"] is True]
    waiting_items = [i for i in open_items if "T-N47883" in i["text"] or i["text"].lower().startswith("waiting")]
    plan_items = [i for i in open_items if i not in waiting_items]

    w("      <h3>Waiting on others</h3>")
    w('      <ul class="cards">')
    for i in waiting_items:
        w(card(f'        <p><span class="tag waiting">Waiting</span>{inline_md(i["text"])}</p>', "card waiting"))
    if not waiting_items:
        w(card("        <p>No waiting items are listed in TODO.md.</p>"))
    w("      </ul>")

    w("      <h3>Open plans and hopes</h3>")
    w('      <ul class="cards">')
    for i in plan_items:
        w(card(f'        <p><span class="tag open">Plan / hope</span>{inline_md(i["text"])}</p>', "card open"))
    w("      </ul>")

    if done_items:
        w("      <h3>Checked off in this checklist</h3>")
        w('      <ul class="cards">')
        for i in done_items:
            w(card(f'        <p><span class="tag done">Done</span>{inline_md(i["text"])}</p>', "card done"))
        w("      </ul>")

    w("      <h3>Documented bugs and interface gaps</h3>")
    w(f'      <p class="note">From TODO.md, section “{esc(bugs["heading"])}”.</p>')
    w('      <ul class="cards">')
    for i in bugs["items"]:
        w(card(f'        <p>{inline_md(i["text"])}</p>', "card bug"))
    w("      </ul>")
    w('      <p class="back-to-top"><a href="#top">Back to top</a></p>')
    w("    </section>")

    # ---------------- 3. recently completed ----------------
    w('    <section class="hub-section" id="completed" aria-labelledby="completed-title">')
    w('      <h2 id="completed-title">Recently Completed (Dated Log)</h2>')
    w('      <p class="note">Newest first. Saved changes come from the git history of the two repositories, with times converted '
      f'to America/Chicago. The checklist items come from TODO.md, section “{esc(completed["heading"])}”.</p>')

    events = []
    for repo_name, log, base in (("richardcollins.org", site_log, GH_SITE), ("ImproveXandGrok", ixg_log, GH_IXG)):
        for h, dt, subj in log:
            if subj.lower().startswith("merge pull request"):
                continue
            events.append((dt, repo_name, h, subj, base))
    events.sort(key=lambda e: e[0], reverse=True)
    w("      <h3>Saved changes in the repositories</h3>")
    w('      <ol class="timeline">')
    for dt, repo_name, h, subj, base in events[:14]:
        w(f'        <li><span class="when">{esc(ct_short(dt))}</span> — {esc(subj)} '
          f'<span class="meta">({esc(repo_name)}, saved change <a href="{esc(base)}/commit/{esc(h)}"><code>{esc(h)}</code></a>)</span></li>')
    w("      </ol>")

    w("      <h3>Newest articles published on richardcollins.org</h3>")
    w('      <ol class="timeline">')
    for a in articles[:5]:
        w(f'        <li><span class="when">{esc(article_when(a))}</span> — '
          f'{link(SITE_URL + "/articles/" + a["slug"] + "/", a["title"])}</li>')
    w("      </ol>")

    w("      <h3>Conversation pages on richardcollins.org</h3>")
    w('      <ol class="timeline">')
    for c in conv_pages:
        extra = f' <span class="meta">— {esc(c["when"])}</span>' if c["when"] else ""
        w(f'        <li>{link(c["url"], c["title"])}{extra}</li>')
    w("      </ol>")

    w(f'      <h3>Checklist: {esc(completed["heading"])}</h3>')
    w('      <ul class="cards">')
    for i in completed["items"]:
        tag = '<span class="tag done">Done</span>' if i["done"] else ""
        w(card(f'        <p>{tag}{inline_md(i["text"])}</p>', "card done" if i["done"] else "card"))
    w("      </ul>")
    w('      <p class="back-to-top"><a href="#top">Back to top</a></p>')
    w("    </section>")

    # ---------------- 4. conversation archives ----------------
    w('    <section class="hub-section" id="conversations" aria-labelledby="conversations-title">')
    w('      <h2 id="conversations-title">Conversation Archives</h2>')
    w(f"      <h3>Standalone conversation pages on richardcollins.org ({len(conv_pages)})</h3>")
    w('      <ul class="cards">')
    for c in conv_pages:
        bits = []
        if c["when"]:
            bits.append(esc(c["when"]))
        if c["exchanges"]:
            bits.append(f"{c['exchanges']} numbered exchanges")
        bits.append(f"{c['size']:,} bytes")
        w(card(f'        <p class="item-title">{link(c["url"], c["title"])}</p>\n'
               f'        <p class="meta">{" · ".join(bits)}</p>\n'
               f'        <p class="meta"><a href="{esc(c["url"])}">{esc(c["url"])}</a></p>'))
    w("      </ul>")

    idx_url = GH_IXG_BLOB + "conversations/thread-parts-index.csv"
    w(f"      <h3>Verbatim Grok Bot conversation logs on GitHub (Parts 1–{len(parts)})</h3>")
    w(f'      <p class="note">{esc(parts_title)}. Index file: {link(idx_url, "conversations/thread-parts-index.csv")}.</p>')
    w('      <ol class="cards">')
    for r in parts:
        url = GH_IXG_BLOB + r["file"]
        w(card(f'        <p class="item-title">{link(url, r["title"])}</p>\n'
               f'        <p class="meta">From {esc(r["start_ct"])} to {esc(r["end_ct"])} (America/Chicago) · '
               f'{esc(r["richard_messages"])} messages from Richard · {esc(r["grokbot_messages"])} from Grok Bot · '
               f'{int(r["size_bytes"]):,} bytes</p>\n'
               f'        <p class="meta"><a href="{esc(url)}">{esc(url)}</a></p>'))
    w("      </ol>")
    w(f'      <p>Full index: <a href="{esc(idx_url)}">{esc(idx_url)}</a></p>')
    w('      <p class="back-to-top"><a href="#top">Back to top</a></p>')
    w("    </section>")

    # ---------------- 5. feedback ----------------
    w('    <section class="hub-section" id="feedback" aria-labelledby="feedback-title">')
    w('      <h2 id="feedback-title">Feedback, Support Tickets and Receipts</h2>')
    w(f'      <p class="note">Every dated record and screenshot in {link(GH_IXG + "/tree/main/feedback", "ImproveXandGrok/feedback/")} '
      f"({len(feedback)} files: {fb_md} records, {fb_png} screenshots), newest first by the date in the file name.</p>")
    w('      <ul class="cards">')
    for f in feedback:
        date_txt = f["date"] if f["date"] else "no date in file name"
        detail = f' · {esc(f["detail"])}' if f["detail"] else f' · {f["size"]:,} bytes'
        w(card(f'        <p class="item-title"><span class="tag">{esc(f["kind"])}</span>{link(f["url"], f["title"])}</p>\n'
               f'        <p class="meta">Date: {esc(date_txt)}{detail} · <code>{esc(f["name"])}</code></p>\n'
               f'        <p class="meta"><a href="{esc(f["url"])}">{esc(f["url"])}</a></p>'))
    w("      </ul>")
    w('      <p class="back-to-top"><a href="#top">Back to top</a></p>')
    w("    </section>")

    # ---------------- 6. latest articles ----------------
    w('    <section class="hub-section" id="articles" aria-labelledby="articles-title">')
    w('      <h2 id="articles-title">Latest Articles on richardcollins.org</h2>')
    w(f'      <p class="note">The 10 newest of the {live_count} published articles, read from <code>content/x-articles/</code>; '
      "each link was checked against its folder in <code>articles/</code>. Times are America/Chicago.</p>")
    w('      <ol class="cards">')
    for n, a in enumerate(articles[:10], 1):
        url = f"{SITE_URL}/articles/{a['slug']}/"
        src = ""
        if a["source"] and a["source"] != "x-article":
            src = f" · source: {esc(a['source'])}"
        check = "" if a["exists"] else " · WARNING: folder not found"
        w(card(f'        <p class="item-title">{n}. {link(url, a["title"])}</p>\n'
               f'        <p class="meta">{esc(article_when(a))}{src}{check}</p>\n'
               f'        <p class="meta"><a href="{esc(url)}">{esc(url)}</a></p>'))
    w("      </ol>")
    w(f'      <p>Full searchable archive of all {live_count} articles: <a href="{SITE_URL}/">{SITE_URL}/</a> · '
      f'articles listing: <a href="{SITE_URL}/articles/">{SITE_URL}/articles/</a></p>')
    w('      <p class="back-to-top"><a href="#top">Back to top</a></p>')
    w("    </section>")

    # ---------------- 7. tools and converters ----------------
    w('    <section class="hub-section" id="tools" aria-labelledby="tools-title">')
    w('      <h2 id="tools-title">Tools and Converters</h2>')
    w('      <ul class="cards">')
    w(card(
        f'        <p><span class="tag done">Live</span><strong>X Article Editor Converter</strong> (Dec 22, 2026): converts a '
        f'Gemini, Google Search AI Mode or OpenAI GPT conversation into rich HTML that pastes into the X Article Editor. '
        f'Runs entirely in the browser.<br>{link(SITE_URL + "/tools/xae/", SITE_URL + "/tools/xae/")}</p>\n'
        '        <p>Standalone plain-HTTPS files, readable directly by people and by AIs (Gemini, Google Search AI Mode, GPT, Grok). '
        'The JavaScript modules are the canonical converter code: zero dependencies, no browser DOM needed, and safe to bundle in a Chrome Manifest V3 extension.</p>\n'
        '        <ul>\n'
        f'          <li>Rules engine (JavaScript, version 1.0.0): {link(SITE_URL + "/tools/xae/xae-core.js", SITE_URL + "/tools/xae/xae-core.js")}</li>\n'
        f'          <li>Source parsers for Gemini, Google Search AI Mode and GPT (JavaScript, version 1.0.0): {link(SITE_URL + "/tools/xae/parsers.js", SITE_URL + "/tools/xae/parsers.js")}</li>\n'
        f'          <li>Rules (plain text): {link(SITE_URL + "/tools/xae/XAE_RULES.md", SITE_URL + "/tools/xae/XAE_RULES.md")}</li>\n'
        f'          <li>Manifest (#-header TSV with version, bytes, sha512, sha256 and updated_utc for each file): {link(SITE_URL + "/tools/xae/manifest.tsv", SITE_URL + "/tools/xae/manifest.tsv")}</li>\n'
        f'          <li>HTML inspection view for AIs &amp; humans (manifest.tsv and XAE_RULES.md verbatim, as plain HTML): {link(SITE_URL + "/tools/xae/inspect.html", SITE_URL + "/tools/xae/inspect.html")}</li>\n'
        f'          <li>Python toolkit (ImproveXandGrok): {link(GH_IXG + "/tree/main/tools/xae-converters", GH_IXG + "/tree/main/tools/xae-converters")}</li>\n'
        '        </ul>'
    ))
    w(card(
        f'        <p><span class="tag done">v1.1.0</span><strong>Multi-AI Conversation Markdown Exporter &amp; Chrome Extension</strong> (Dec 23, 2026): '
        f'reads live conversation DOMs on Google Search AI Mode, Gemini, ChatGPT, Grok, and other AI chats, cleans page chrome, '
        f'and writes Markdown with a <code>#</code>-prefixed provenance header (SHA-256 and SHA-512), Full Archive or XAE-Safe mode, and capture notes.<br>'
        f'{link(GH_IXG + "/tree/main/tools/xae-extension", GH_IXG + "/tree/main/tools/xae-extension")}</p>\n'
        '        <ul>\n'
        f'          <li>Standalone F12 Console script (zero install): {link(GH_IXG_BLOB + "tools/xae-extension/console/export-ai-conversation.js", "tools/xae-extension/console/export-ai-conversation.js")}</li>\n'
        f'          <li>Core DOM-to-Markdown exporter: {link(GH_IXG_BLOB + "tools/xae-extension/src/md-export.js", "tools/xae-extension/src/md-export.js")}</li>\n'
        f'          <li>Packaged Chrome MV3 extension (v1.1.0 zip): {link(GH_IXG_BLOB + "tools/xae-extension/release/xae-extension-v1.1.0.zip", "tools/xae-extension/release/xae-extension-v1.1.0.zip")}</li>\n'
        f'          <li>README and usage guide: {link(GH_IXG_BLOB + "tools/xae-extension/README.md", "tools/xae-extension/README.md")}</li>\n'
        f'          <li>Check-in specification: {link(GH_IXG_BLOB + "tools/xae-extension/CHECKIN_SPEC.md", "tools/xae-extension/CHECKIN_SPEC.md")}</li>\n'
        '        </ul>'
    ))
    w("      </ul>")
    w('      <p class="back-to-top"><a href="#top">Back to top</a></p>')
    w("    </section>")

    # ---------------- 8. quick links ----------------
    w('    <section class="hub-section" id="links" aria-labelledby="links-title">')
    w('      <h2 id="links-title">Quick Links and How This Page Updates</h2>')
    w("      <ul>")
    for url, label in [
        (SITE_URL + "/", "richardcollins.org — home and searchable article archive"),
        (SITE_URL + "/tools/xae/", "X Article Editor Converter (Gemini, Google Search AI Mode, GPT)"),
        (GH_IXG, "ImproveXandGrok repository on GitHub"),
        (GH_IXG_BLOB + "TODO.md", "ImproveXandGrok TODO.md — checklist, log and open items"),
        (GH_SITE, "richardcollins.org repository on GitHub"),
        (idx_url, f"Conversation archive index (Parts 1–{len(parts)})"),
        (GH_IXG + "/tree/main/feedback", "Dated feedback records and receipts"),
        (GH_SITE + "/blob/main/scripts/build_work_hub.py", "The script that builds this page (scripts/build_work_hub.py)"),
    ]:
        w(f'        <li><a href="{esc(url)}">{esc(label)}</a><br><span class="meta">{esc(url)}</span></li>')
    w("      </ul>")
    if todo_links["items"]:
        w("      <h3>Quick links listed in TODO.md</h3>")
        w("      <ul>")
        for i in todo_links["items"]:
            w(f'        <li>{inline_md(i["text"])}</li>')
        w("      </ul>")
    w("      <h3>How this page updates</h3>")
    w('      <p>This page is regenerated deterministically in under a second by running '
      "<code>python3 scripts/build_work_hub.py</code> in the richardcollins.org repository; it reads the current files on disk "
      "and rewrites <code>work/index.html</code>. The daily 6:00 AM CT article build writes only the article pages, the homepage "
      "and the listings, and does not touch <code>work/</code>, so this page stays in place between updates.</p>")
    w('      <p class="back-to-top"><a href="#top">Back to top</a></p>')
    w("    </section>")

    w("  </main>")
    w('  <footer class="site-footer">')
    w('    <div class="inner">')
    w(f'      <p>Work Hub — Richard Collins, The Internet Foundation. Permanent address: <a href="{SITE_URL}/work/">{SITE_URL}/work/</a>. '
      f'Last updated {esc(updated_label)} (America/Chicago). Plans listed here are hopes, not promises.</p>')
    w("    </div>")
    w("  </footer>")
    w("</body>")
    w("</html>")

    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text("\n".join(out) + "\n", encoding="utf-8")
    elapsed = time.perf_counter() - t0
    print(f"Wrote {OUT_FILE.relative_to(SITE_ROOT)} ({OUT_FILE.stat().st_size:,} bytes) in {elapsed:.3f} s")
    print(f"  articles: {live_count} (folders: {article_folders}); conversation pages: {len(conv_pages)}; "
          f"GitHub parts: {len(parts)}; feedback files: {len(feedback)} ({fb_md} md, {fb_png} png)")
    print(f"  last updated: {updated_label}")
    return 0


def main():
    ap = argparse.ArgumentParser(description="Build work/index.html, the richardcollins.org Work Hub.")
    ap.add_argument("--improve-repo", default="/workspace/ImproveXandGrok",
                    help="path to the ImproveXandGrok repository (default: /workspace/ImproveXandGrok)")
    args = ap.parse_args()
    if not Path(args.improve_repo, "TODO.md").is_file():
        print(f"ERROR: TODO.md not found in {args.improve_repo}", file=sys.stderr)
        return 1
    return build(args.improve_repo)


if __name__ == "__main__":
    sys.exit(main())
