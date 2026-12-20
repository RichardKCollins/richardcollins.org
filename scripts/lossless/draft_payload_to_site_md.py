#!/usr/bin/env python3
# MIT License
#
# Copyright (c) 2026 Richard Collins, The Internet Foundation
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.
"""Convert an X Article draft payload (DraftJS content_state JSON) into clean
semantic HTML for a richardcollins.org article source file.

Python 3 standard library only. Deterministic: same input gives same output.

Usage:
  python3 draft_payload_to_site_md.py PAYLOAD.json --out content/x-articles/FILE.md \
      [--title TITLE] [--date ISO] [--original-url URL] [--cover-image PATH] \
      [--platform gemini] [--source gemini-share] [--format gemini-converted-html] \
      [--tags writing,research,ai-collaboration] [--html-only]

Without --out the HTML (or the full Markdown file) is written to stdout.
With --out and no front-matter options, only the HTML body is written.

Block mapping:
  unstyled              -> <p>
  header-one            -> <h2>
  header-two            -> <h3>
  unordered-list-item   -> <ul><li>
  ordered-list-item     -> <ol><li>
  blockquote            -> <blockquote><p>
Inline mapping: bold -> <b><strong>, italic -> <i><em>, link entities ->
<a href="..." target="_blank" rel="noopener">. All text and URLs are HTML-escaped.
Consecutive list items of the same kind are grouped into one list; consecutive
blockquote blocks are grouped into one <blockquote>.
"""

import argparse
import html
import json
import math
import sys

LIST_TAGS = {"unordered-list-item": "ul", "ordered-list-item": "ol"}
HEADING_TAGS = {"header-one": "h2", "header-two": "h3", "header-three": "h4",
                "header-four": "h4", "header-five": "h5", "header-six": "h6"}
STYLE_TAGS = {"bold": ("b", "strong"), "italic": ("i", "em"),
              "underline": ("u", None), "strikethrough": ("s", None),
              "code": ("code", None)}


def utf16_len(s):
    return len(s.encode("utf-16-le")) // 2


def slice_utf16(units, start, end):
    return units[start * 2:end * 2].decode("utf-16-le")


def render_inline(block, entities):
    """Render a block's text with inline styles and links, HTML-escaped."""
    text = block.get("text", "")
    units = text.encode("utf-16-le")
    n = len(units) // 2
    # boundaries at every style/entity edge
    events = []  # (start, end, kind, value)
    for s in block.get("inline_style_ranges", []) or []:
        events.append((s["offset"], s["offset"] + s["length"], "style", s["style"].lower()))
    links = []
    for e in block.get("entity_ranges", []) or []:
        ent = entities.get(str(e["key"])) or entities.get(e["key"])
        if ent and ent.get("type", "").lower() == "link":
            url = (ent.get("data") or {}).get("url", "")
            links.append((e["offset"], e["offset"] + e["length"], "link", url))
    events.extend(links)
    points = {0, n}
    for a, b, _, _ in events:
        points.add(max(0, min(n, a)))
        points.add(max(0, min(n, b)))
    points = sorted(points)
    out = []
    open_styles = []
    open_link = None

    def close_styles_to(keep):
        while len(open_styles) > keep:
            st = open_styles.pop()
            tags = STYLE_TAGS.get(st)
            if tags:
                out.append("</%s>" % tags[0])
                if tags[1]:
                    out.append("</%s>" % tags[1])

    for i in range(len(points) - 1):
        a, b = points[i], points[i + 1]
        active_styles = [v for s, e, k, v in events if k == "style" and s <= a and b <= e]
        active_links = [v for s, e, k, v in events if k == "link" and s <= a and b <= e]
        link = active_links[-1] if active_links else None
        # close link if changed
        if open_link is not None and link != open_link:
            close_styles_to(0)
            out.append("</a>")
            open_link = None
        # close styles that are no longer active or out of nesting order
        keep = 0
        while keep < len(open_styles) and keep < len(active_styles) and open_styles[keep] == active_styles[keep]:
            keep += 1
        close_styles_to(keep)
        if link is not None and open_link is None:
            out.append('<a href="%s" target="_blank" rel="noopener">' % html.escape(link, quote=True))
            open_link = link
        for st in active_styles[keep:]:
            open_styles.append(st)
            tags = STYLE_TAGS.get(st)
            if tags:
                if tags[1]:
                    out.append("<%s>" % tags[1])
                out.append("<%s>" % tags[0])
        out.append(html.escape(slice_utf16(units, a, b), quote=False))
    close_styles_to(0)
    if open_link is not None:
        out.append("</a>")
    return "".join(out)


def load_entities(content_state):
    ents = {}
    raw = content_state.get("entities")
    if isinstance(raw, list):
        for item in raw:
            ents[str(item.get("key"))] = item.get("value") or {}
    elif isinstance(raw, dict):
        for k, v in raw.items():
            ents[str(k)] = v
    em = content_state.get("entityMap")
    if isinstance(em, dict):
        for k, v in em.items():
            ents[str(k)] = v
    return ents


def blocks_to_html(content_state):
    entities = load_entities(content_state)
    lines = []
    counts = {}
    open_group = None  # 'ul', 'ol', or 'blockquote'

    def close_group():
        nonlocal open_group
        if open_group:
            lines.append("</%s>" % open_group)
            open_group = None

    for block in content_state.get("blocks", []):
        btype = block.get("type", "unstyled")
        counts[btype] = counts.get(btype, 0) + 1
        inner = render_inline(block, entities)
        if btype in LIST_TAGS:
            tag = LIST_TAGS[btype]
            if open_group != tag:
                close_group()
                lines.append("<%s>" % tag)
                open_group = tag
            lines.append("<li>%s</li>" % inner)
        elif btype == "blockquote":
            if open_group != "blockquote":
                close_group()
                lines.append("<blockquote>")
                open_group = "blockquote"
            lines.append("<p>%s</p>" % inner)
        elif btype in HEADING_TAGS:
            close_group()
            tag = HEADING_TAGS[btype]
            lines.append("<%s>%s</%s>" % (tag, inner, tag))
        elif btype == "atomic":
            close_group()
            # media blocks carry no text; keep a visible note rather than dropping silently
            lines.append("<p>[Media block in the draft payload. Not included here.]</p>")
        else:
            close_group()
            if btype == "code-block":
                lines.append("<pre><code>%s</code></pre>" % inner)
            else:
                lines.append("<p>%s</p>" % inner)
    close_group()
    return "\n".join(lines) + "\n", counts


def word_count(content_state):
    return sum(len(b.get("text", "").split()) for b in content_state.get("blocks", []))


def yaml_quote(s):
    return '"' + str(s).replace("\\", "\\\\").replace('"', '\\"') + '"'


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("payload")
    ap.add_argument("--out")
    ap.add_argument("--title")
    ap.add_argument("--date")
    ap.add_argument("--author", default="Richard Collins")
    ap.add_argument("--handle", default="@RichardKCollin2")
    ap.add_argument("--original-url")
    ap.add_argument("--cover-image")
    ap.add_argument("--platform")
    ap.add_argument("--source")
    ap.add_argument("--format")
    ap.add_argument("--tags", default="writing,research,ai-collaboration")
    ap.add_argument("--words-per-minute", type=float, default=220.0)
    ap.add_argument("--html-only", action="store_true")
    args = ap.parse_args(argv)

    with open(args.payload, encoding="utf-8") as f:
        payload = json.load(f)
    cs = payload.get("content_state", payload)
    body, counts = blocks_to_html(cs)
    words = word_count(cs)
    minutes = max(1, int(math.floor(words / args.words_per_minute + 0.5)))

    title = args.title or payload.get("title", "")
    if args.html_only or not (args.date or args.original_url or args.cover_image):
        text = body
    else:
        fm = ["---", "title: %s" % yaml_quote(title)]
        if args.date:
            fm.append("date: '%s'" % args.date)
        fm.append("author: %s" % args.author)
        fm.append("handle: '%s'" % args.handle)
        if args.original_url:
            fm.append("original_url: %s" % args.original_url)
        if args.platform:
            fm.append("platform: %s" % args.platform)
        if args.source:
            fm.append("source: %s" % args.source)
        if args.format:
            fm.append("format: %s" % args.format)
        fm.append("tags:")
        for t in [t.strip() for t in args.tags.split(",") if t.strip()]:
            fm.append("- %s" % t)
        fm.append("read_time: %d min read" % minutes)
        if args.cover_image:
            fm.append("cover_image: %s" % args.cover_image)
        fm.append("---")
        text = "\n".join(fm) + "\n\n" + body

    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(text)
    else:
        sys.stdout.write(text)

    summary = {"title": title, "blocks": sum(counts.values()), "block_types": counts,
               "words": words, "read_time_min": minutes}
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
