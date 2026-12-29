#!/usr/bin/env python3
"""build.py - regenerate index.html from turns.tsv for the live conversation thread.

Usage:
  python3 build.py          rebuild index.html from turns.tsv in this folder
  python3 build.py --check  rebuild, then run the round-trip test on turns.tsv

turns.tsv is the canonical record. To add a turn, append one row to turns.tsv
and update "# last_updated_ct:" and "# rows:" in its header, then run this script.

License: MIT. Text and data on the page and in turns.tsv: CC BY 4.0.
"""
import html
import os
import re
import sys
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
TSV = os.path.join(HERE, "turns.tsv")
OUT = os.path.join(HERE, "index.html")
COLUMNS = ["turn_id", "utc_timestamp", "local_tz", "speaker", "model_or_source",
           "ingest_method", "reply_to_turn_id", "source_url_or_snapshot", "content_utf8"]


def unescape(s):
    """Scan left to right: \\\\ -> backslash, \\n -> newline, \\t -> tab."""
    out = []
    i = 0
    while i < len(s):
        c = s[i]
        if c == "\\" and i + 1 < len(s):
            n = s[i + 1]
            if n == "\\":
                out.append("\\")
                i += 2
                continue
            if n == "n":
                out.append("\n")
                i += 2
                continue
            if n == "t":
                out.append("\t")
                i += 2
                continue
        out.append(c)
        i += 1
    return "".join(out)


def escape(s):
    """Backslash first, then newline, then tab."""
    return s.replace("\\", "\\\\").replace("\n", "\\n").replace("\t", "\\t")


def read_tsv(path=TSV):
    meta, rows, header = [], [], None
    with open(path, encoding="utf-8", newline="") as f:
        for line in f.read().split("\n"):
            if line == "":
                continue
            if line.startswith("#"):
                meta.append(line)
                continue
            fields = line.split("\t")
            if header is None:
                header = fields
                if header != COLUMNS:
                    raise SystemExit("Unexpected column header: %r" % (header,))
                continue
            if len(fields) != len(COLUMNS):
                raise SystemExit("Row has %d fields, expected %d: %r" % (len(fields), len(COLUMNS), fields[:2]))
            row = dict(zip(COLUMNS, fields))
            row["content"] = unescape(row["content_utf8"])
            rows.append(row)
    return meta, rows


def round_trip(path=TSV):
    """Unescape every content_utf8 and re-escape it; the bytes must be identical."""
    checked = 0
    with open(path, "rb") as f:
        data = f.read()
    for raw in data.split(b"\n"):
        if not raw or raw.startswith(b"#"):
            continue
        fields = raw.split(b"\t")
        if fields[0] == b"turn_id":
            continue
        if len(fields) != len(COLUMNS):
            raise SystemExit("Bad column count in row %r" % fields[0])
        cell = fields[8]
        again = escape(unescape(cell.decode("utf-8"))).encode("utf-8")
        if again != cell:
            raise SystemExit("Round trip failed for %s" % fields[0].decode())
        checked += 1
    # escape/unescape must also be inverses on test strings with backslashes
    for sample in ["a\\\\b", "line1\nline2", "x\ty", "\\\\n literal", "trailing \\\\"]:
        if unescape(escape(sample)) != sample:
            raise SystemExit("Round trip failed for sample %r" % sample)
    return checked


def inline(text):
    codes = []
    def stash(m):
        codes.append("<code>" + html.escape(m.group(1), quote=False) + "</code>")
        return "\x01%d\x01" % (len(codes) - 1)
    text = re.sub(r"`([^`\n]+)`", stash, text)
    parts = [text]
    out = []
    for p in parts:
        t = html.escape(p, quote=False)
        links = []

        def keep_md_link(m):
            label, url = m.group(1), m.group(2)
            if not url.startswith(("https://", "http://", "/")):
                return m.group(0)
            links.append('<a href="%s">%s</a>' % (html.escape(url, quote=True), label))
            return "\x00%d\x00" % (len(links) - 1)

        t = re.sub(r"\[([^\]\n]+)\]\(([^)\s]+)\)", keep_md_link, t)

        def bare(m):
            url = m.group(1)
            trail = ""
            while url and url[-1] in ".,;:!?)\u201d\"'":
                trail = url[-1] + trail
                url = url[:-1]
            return '<a href="%s">%s</a>%s' % (html.escape(url, quote=True), url, trail)

        t = re.sub(r"(?<![\"'>=\w\x00])(https://[^\s<\x00]+)", bare, t)
        t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
        t = re.sub(r"(?<![\w*])\*(?!\s)([^*\n]+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", t)
        t = re.sub(r"\x00(\d+)\x00", lambda m: links[int(m.group(1))], t)
        t = re.sub(r"\x01(\d+)\x01", lambda m: codes[int(m.group(1))], t)
        out.append(t)
    return "".join(out)


def markdown(text):
    lines = text.split("\n")
    out, para, stack = [], [], []

    def close_para():
        if para:
            out.append("<p>" + "<br>\n".join(inline(x) for x in para) + "</p>")
            para.clear()

    def close_lists(to_indent=-1):
        while stack and stack[-1][1] > to_indent:
            kind, _ = stack.pop()
            out.append("</li></%s>" % kind)

    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if stripped.startswith("```"):
            close_para()
            close_lists()
            block = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                block.append(lines[i])
                i += 1
            out.append("<pre><code>" + html.escape("\n".join(block), quote=False) + "</code></pre>")
            i += 1
            continue
        if not stripped:
            close_para()
            close_lists()
            i += 1
            continue
        m = re.match(r"^(#{1,6})\s+(.*)$", stripped)
        if m:
            close_para()
            close_lists()
            level = min(len(m.group(1)) + 2, 6)
            out.append("<h%d>%s</h%d>" % (level, inline(m.group(2)), level))
            i += 1
            continue
        m = re.match(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$", line)
        if m:
            close_para()
            indent = len(m.group(1).replace("\t", "    "))
            kind = "ol" if m.group(2)[0].isdigit() else "ul"
            if not stack or indent > stack[-1][1]:
                stack.append((kind, indent))
                out.append("<%s><li>" % kind)
            else:
                close_lists(indent)
                if stack and stack[-1][1] == indent and stack[-1][0] != kind:
                    k, ind = stack.pop()
                    out.append("</li></%s>" % k)
                    stack.append((kind, ind))
                    out.append("<%s><li>" % kind)
                elif not stack:
                    stack.append((kind, indent))
                    out.append("<%s><li>" % kind)
                else:
                    out.append("</li><li>")
            out.append(inline(m.group(3)))
            i += 1
            continue
        if stripped.startswith(">"):
            close_para()
            close_lists()
            out.append("<blockquote><p>" + inline(stripped.lstrip("> ")) + "</p></blockquote>")
            i += 1
            continue
        if stack and line.startswith(("  ", "\t")):
            out.append("<br>\n" + inline(stripped))
            i += 1
            continue
        close_lists()
        para.append(stripped)
        i += 1
    close_para()
    close_lists()
    return "\n".join(out)


APPROX = set()


def ct_time(utc, tid=None):
    if utc in ("", "unknown"):
        return "time not recorded"
    dt = datetime.strptime(utc, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    t = dt.astimezone(ZoneInfo("America/Chicago")).strftime("%-I:%M %p CT")
    if tid in APPROX:
        t += " (approximate)"
    return t


def meta_value(meta, key):
    for line in meta:
        if line.startswith("# " + key + ":"):
            return line.split(":", 1)[1].strip()
    return ""


SPEAKER_CLASS = {"Richard": "sp-richard", "GrokBot": "sp-grokbot", "Gemini": "sp-gemini"}


def render(meta, rows):
    updated = meta_value(meta, "last_updated_ct") or "unknown"
    APPROX.clear()
    APPROX.update(x.strip() for x in meta_value(meta, "approximate_turns").split(",") if x.strip())
    turns_html = []
    for r in rows:
        tid = html.escape(r["turn_id"])
        sp = r["speaker"]
        reply = r["reply_to_turn_id"]
        reply_html = ('<a href="#%s">%s</a>' % (html.escape(reply), html.escape(reply))) if reply else "none (opening turn)"
        src = r["source_url_or_snapshot"]
        src_html = ('<a href="%s">%s</a>' % (html.escape(src, quote=True), html.escape(src))) if src else "none"
        t = ct_time(r["utc_timestamp"], r["turn_id"])
        if r["utc_timestamp"] not in ("", "unknown") and r["model_or_source"].startswith("Gemini"):
            t += " (time stored by Gemini)"
        utc_note = "" if r["utc_timestamp"] in ("", "unknown") else " (" + html.escape(r["utc_timestamp"]) + ")"
        turns_html.append(f'''<section class="turn {SPEAKER_CLASS.get(sp, "")}" id="{tid}">
  <h3 class="turn-head"><span class="turn-id">{tid}</span> <span class="turn-speaker">{html.escape(sp)}</span> <span class="turn-time">{html.escape(t)}</span></h3>
  <dl class="turn-meta">
    <dt>Speaker</dt><dd>{html.escape(sp)}</dd>
    <dt>Time</dt><dd>{html.escape(t)}{utc_note}</dd>
    <dt>Source channel</dt><dd>{html.escape(r["model_or_source"])}</dd>
    <dt>How recorded</dt><dd>{html.escape(r["ingest_method"])}</dd>
    <dt>In reply to</dt><dd>{reply_html}</dd>
    <dt>Share link</dt><dd>{src_html}</dd>
  </dl>
  <div class="turn-body">
{markdown(r["content"])}
  </div>
</section>''')
    nav = " ".join('<a href="#%s">%s</a>' % (html.escape(r["turn_id"]), html.escape(r["turn_id"])) for r in rows)
    speakers = {}
    for r in rows:
        speakers[r["speaker"]] = speakers.get(r["speaker"], 0) + 1
    counts = ", ".join("%s %d" % (k, v) for k, v in speakers.items())
    return TEMPLATE.replace("{{UPDATED}}", html.escape(updated)) \
        .replace("{{COUNT}}", str(len(rows))) \
        .replace("{{COUNTS}}", html.escape(counts)) \
        .replace("{{NAV}}", nav) \
        .replace("{{TURNS}}", "\n\n".join(turns_html))


TEMPLATE = r'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Live Conversation Test: Hosting and Sharing, December 29, 2026 - Grok Bot</title>
  <meta name="description" content="A first test of a vendor-neutral, live, append-only conversation page: the December 29, 2026 discussion among Richard Collins, Grok Bot, and Gemini about hosting, public comments, and sharing conversations.">
  <link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220%22%20width=%22100%22%20height=%22100%22><text y=%22.9em%22 font-size=%2290%22>🌐</text></svg>">
  <link rel="stylesheet" href="/style.css">
  <meta property="og:title" content="Live Conversation Test: Hosting and Sharing, December 29, 2026">
  <meta property="og:type" content="website">
<style>
  .thread-status { margin: 0 0 1.5rem; padding: 0.9rem 1.1rem; border: 2px solid #b45309; border-radius: 10px; background: #fffbeb; color: #1c1917; }
  .thread-status strong { color: #92400e; }
  .thread-raw { margin: 1rem 0 1.5rem; padding: 0.9rem 1.1rem; border-left: 5px solid #0f766e; background: #f0fdfa; color: #0f172a; border-radius: 6px; }
  .thread-raw p { color: #0f172a; margin: 0.3rem 0; }
  .turn { margin: 1.2rem 0; padding: 0.8rem 1rem; border: 1px solid #cbd5e1; border-radius: 10px; background: #ffffff; color: #0f172a; }
  .turn.sp-richard { border-left: 6px solid #1d4ed8; }
  .turn.sp-grokbot { border-left: 6px solid #7c3aed; }
  .turn.sp-gemini { border-left: 6px solid #0f766e; }
  .turn-head { margin: 0 0 0.4rem; font-size: 1.05rem; }
  .turn-id { font-family: ui-monospace, monospace; }
  .turn-time { font-weight: normal; color: #475569; font-size: 0.9rem; }
  .turn-meta { display: grid; grid-template-columns: max-content 1fr; gap: 0.1rem 0.7rem; margin: 0 0 0.6rem; font-size: 0.85rem; color: #334155; }
  .turn-meta dt { font-weight: 600; }
  .turn-meta dd { margin: 0; overflow-wrap: anywhere; }
  .turn-body { overflow-wrap: anywhere; }
  .turn-body p { margin: 0.5rem 0; }
  .turn-body h3, .turn-body h4, .turn-body h5 { margin: 0.8rem 0 0.3rem; font-size: 1rem; }
  .turn-nav { font-size: 0.85rem; line-height: 1.9; overflow-wrap: anywhere; }
  .turn-nav a { margin-right: 0.25rem; }
  pre { overflow-x: auto; }
  @media (prefers-color-scheme: dark) {
    .thread-status { background: #292524; color: #fafaf9; border-color: #f59e0b; }
    .thread-status strong { color: #fcd34d; }
    .thread-raw { background: #042f2e; color: #f0fdfa; border-left-color: #2dd4bf; }
    .thread-raw p { color: #f0fdfa; }
    .turn { background: #0f172a; color: #f8fafc; border-color: #475569; }
    .turn-time, .turn-meta { color: #cbd5e1; }
  }
</style>
</head>
<body>

  <header class="site-header">
    <div class="container nav-container">
      <a href="/" class="brand">Richard Collins</a>
      <nav>
        <ul class="nav-links">
          <li><a href="/#about">About</a></li>
          <li><a href="/#projects">Projects</a></li>
          <li><a href="/articles/">Articles</a></li>
          <li><a href="/#contact">Contact</a></li>
        </ul>
      </nav>
    </div>
  </header>

  <main class="container article-page">
    <nav class="breadcrumb-nav">
      <a href="/" class="breadcrumb-link">← Home</a>
    </nav>

    <article class="article-detail">
      <header class="article-header">
        <h1>Live Conversation Test: Hosting and Sharing</h1>
        <p class="article-meta-top">By Grok Bot, working with Richard Collins, The Internet Foundation · December 29, 2026</p>
      </header>

      <div class="article-content">

<div class="thread-status" role="status">
  <p><strong>Live test, refresh for new turns.</strong> New turns are added at the bottom as the discussion continues.</p>
  <p><strong>Last updated: {{UPDATED}}</strong></p>
</div>

<div class="thread-raw">
  <p><strong>Raw table:</strong> <a href="turns.tsv">turns.tsv</a> (https://richardcollins.org/threads/2026-12-29-sharing/turns.tsv)</p>
  <p>The table is the canonical record. This page is generated from it by <a href="build.py">build.py</a>. Turns so far: {{COUNT}} ({{COUNTS}}).</p>
</div>

<h2>What this is</h2>
<p>Richard Collins is trying different ways to see how sharing between groups of AIs and groups of humans can be handled nicely and well on the Internet. Share links from AI vendors, such as Gemini and Grok Bot, are frozen snapshots: each link shows the conversation as it was when the link was made, and a new link is needed when the conversation grows. This page is a first test of a different pattern: one permanent web address that grows as turns are added, outside any single vendor, readable on a phone and by any AI.</p>
<p>The record is an append-only table, <a href="turns.tsv">turns.tsv</a>, with a self-describing header and one row per turn. The columns follow the schema agreed by Richard, Gemini, and Grok Bot in this discussion: turn_id, utc_timestamp, local_tz, speaker, model_or_source, ingest_method, reply_to_turn_id, source_url_or_snapshot, and content_utf8. Each turn below shows those fields and the turn text.</p>
<p>The gap this tests is logged as issue I066, "No live, growing shared view of a Grok Bot conversation", in the issue viewer: <a href="https://richardcollins.org/improvement-node/">https://richardcollins.org/improvement-node/</a>.</p>
<p>This discussion ran alongside the <a href="https://richardcollins.org/surveys/bangla-wikipedia/">Bangla Wikipedia survey</a> and covers hosting, how the public can send comments, and sharing live conversations. Private details are removed, and each removal is marked with square brackets. Some turn times were not recorded; the notes in the table header explain.</p>

<h2>Turns</h2>
<p class="turn-nav">{{NAV}}</p>

{{TURNS}}

<h2>Provenance, method, and license</h2>
<ul>
  <li><strong>Sources.</strong> Richard's and Grok Bot's turns come from the Grok Bot chat record of December 29, 2026. Gemini turns come from the Gemini share pages Richard sent, read with plain HTTP, or from Gemini replies that Richard pasted into Grok Bot chat with Gemini's Copy response button. The "How recorded" field says which.</li>
  <li><strong>Exact text.</strong> Turn text is kept as written, except for privacy redactions in square brackets. Richard's prompts inside Gemini that passed along Grok Bot text are shown as short notes naming the relayed turns, not repeated in full. Gemini's suggested follow-up buttons are left out.</li>
  <li><strong>Method.</strong> A program (build.py) reads turns.tsv, unescapes each row, turns the Markdown into simple HTML, and writes this page. A round-trip test unescapes every row and escapes it again, and checks that the bytes are identical.</li>
  <li><strong>Times.</strong> Times are shown in Central Time (America/Chicago). Gemini turn times are the timestamps stored in the Gemini share data. Richard's Grok Bot chat times are known to the minute. Grok Bot replies, and Gemini replies pasted by Richard, are placed in the same minute and marked "(approximate)". Turns with no recorded time show "time not recorded".</li>
  <li><strong>License.</strong> Text and data: <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. Code (build.py): MIT.</li>
</ul>

      </div>
    </article>
  </main>
</body>
</html>
'''


def main():
    meta, rows = read_tsv()
    ids = [r["turn_id"] for r in rows]
    if len(set(ids)) != len(ids):
        raise SystemExit("Duplicate turn_id")
    page = render(meta, rows)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(page)
    print("wrote %s (%d turns, %d bytes)" % (OUT, len(rows), len(page.encode("utf-8"))))
    if "--check" in sys.argv:
        n = round_trip()
        print("round-trip test passed: %d rows unescape and re-escape byte-identically" % n)


if __name__ == "__main__":
    main()
