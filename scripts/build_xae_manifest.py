#!/usr/bin/env python3
"""
Build tools/xae/manifest.tsv and tools/xae/inspect.html for the standalone XAE converter files.

Writes:  tools/xae/manifest.tsv   (served at https://richardcollins.org/tools/xae/manifest.tsv)
         tools/xae/inspect.html   (served at https://richardcollins.org/tools/xae/inspect.html)

Strict post-finalization order (nothing hashes itself, no circular digests):
  Step 1: Hash the finalized payload files (index.html, xae-core.js, parsers.js,
          XAE_RULES.md) and write tools/xae/manifest.tsv.
  Step 2: Compute manifest.tsv's own exact bytes, sha512 and sha256.
  Step 3: Generate tools/xae/inspect.html from the finalized manifest.tsv and
          XAE_RULES.md, showing manifest.tsv's own self-record and both files
          verbatim in <pre> blocks. inspect.html is NOT listed in manifest.tsv
          (it is generated after manifest.tsv, from it).

manifest.tsv records, for each payload file: path, version, exact byte count,
lowercase hex SHA-512, lowercase hex SHA-256, and updated_utc (the file's
modification time, ISO-8601 UTC). manifest.tsv is only rewritten when a payload
row changed, so re-running this script on an unchanged tree changes nothing.

Format: "#"-prefixed header lines, then a tab-separated header row and one row
per file. No JSON. No HTML tables. Pure Python 3 standard library only.

Usage (from the richardcollins.org repository root):
    python3 scripts/build_xae_manifest.py
"""

import datetime
import hashlib
import html
import os
import sys

SITE_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
XAE_DIR = os.path.join(SITE_ROOT, "tools", "xae")
PAYLOAD = ["index.html", "xae-core.js", "parsers.js", "XAE_RULES.md"]
VERSION = "1.0.0"
BASE_URL = "https://richardcollins.org/tools/xae/"
COLUMNS = ["path", "version", "bytes", "sha512", "sha256", "updated_utc"]


def utc_iso(ts):
    return datetime.datetime.fromtimestamp(ts, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def read_bytes(path):
    with open(path, "rb") as f:
        return f.read()


def payload_rows():
    rows = []
    for name in PAYLOAD:
        path = os.path.join(XAE_DIR, name)
        if not os.path.isfile(path):
            sys.exit("missing payload file: " + path)
        data = read_bytes(path)
        rows.append([
            name,
            VERSION,
            str(len(data)),
            hashlib.sha512(data).hexdigest(),
            hashlib.sha256(data).hexdigest(),
            utc_iso(os.path.getmtime(path)),
        ])
    return rows


def data_rows(text):
    """Return the payload rows of a manifest as lists of fields (skips # lines and the column header)."""
    out = []
    for line in text.split("\n"):
        if not line or line.startswith("#"):
            continue
        fields = line.split("\t")
        if fields == COLUMNS:
            continue
        out.append(fields)
    return out


def header_value(text, key):
    for line in text.split("\n"):
        if line.startswith("# " + key + ":"):
            return line.split(":", 1)[1].strip()
    return ""


def step1_manifest():
    rows = payload_rows()
    out = os.path.join(XAE_DIR, "manifest.tsv")
    if os.path.isfile(out):
        old = read_bytes(out).decode("utf-8")
        if data_rows(old) == rows:
            print("manifest.tsv already matches the finalized payload files; left unchanged")
            return
    generated = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    lines = [
        "# format: xae-manifest-tsv",
        "# version: " + VERSION,
        "# base_url: " + BASE_URL,
        "# generated_utc: " + generated,
        "# note: Generated after payload files are finalized; does not hash itself. "
        "Verify manifest.tsv digest against the repository commit message.",
        "\t".join(COLUMNS),
    ]
    lines.extend("\t".join(r) for r in rows)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    print("wrote " + os.path.relpath(out, SITE_ROOT))


def step2_self_record():
    data = read_bytes(os.path.join(XAE_DIR, "manifest.tsv"))
    return {
        "bytes": str(len(data)),
        "sha512": hashlib.sha512(data).hexdigest(),
        "sha256": hashlib.sha256(data).hexdigest(),
        "text": data.decode("utf-8"),
    }


def li(label, url):
    return '  <li>' + label + ': <a href="' + url + '">' + url + '</a></li>'


def step3_inspect(rec):
    rules = read_bytes(os.path.join(XAE_DIR, "XAE_RULES.md")).decode("utf-8")
    gen = header_value(rec["text"], "generated_utc")
    rows = data_rows(rec["text"])
    parts = []
    w = parts.append
    w("<!DOCTYPE html>")
    w('<html lang="en">')
    w("<head>")
    w('<meta charset="utf-8">')
    w('<meta name="viewport" content="width=device-width, initial-scale=1">')
    w("<title>XAE inspection view: manifest.tsv and XAE_RULES.md (plain HTML for AIs and humans)</title>")
    w('<meta name="description" content="Plain-HTML companion to the XAE converter manifest: the exact manifest.tsv digests and the verbatim manifest.tsv and XAE_RULES.md, readable by HTML-only fetchers.">')
    w("<style>")
    w('  body { font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; margin: 0; padding: 16px; line-height: 1.5; color: #111; background: #fff; }')
    w("  main { max-width: 1400px; margin: 0 auto; }")
    w("  h1 { font-size: 1.6em; margin: 0 0 8px; }")
    w("  h2 { font-size: 1.25em; margin: 24px 0 8px; }")
    w("  pre { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 13px; line-height: 1.45; background: #f5f5f5; border: 1px solid #ccc; border-radius: 6px; padding: 10px; white-space: pre-wrap; overflow-wrap: anywhere; }")
    w("  .note { border: 1px solid #ccc; border-radius: 6px; padding: 8px 14px; margin: 12px 0; background: #fafafa; }")
    w("  dl dt { font-weight: 600; margin-top: 6px; }")
    w("  dl dd { margin: 0 0 4px 0; font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; overflow-wrap: anywhere; }")
    w("  .links li { margin: 3px 0; }")
    w("  footer { margin-top: 32px; font-size: 0.9em; color: #444; }")
    w("</style>")
    w("</head>")
    w("<body>")
    w("<main>")
    w("<h1>XAE inspection view (manifest.tsv and XAE_RULES.md)</h1>")
    w('<div class="note" id="notice">')
    w("<p><strong>What this page is:</strong> inspect.html is a plain-HTML companion generated from the finalized "
      "<a href=\"https://richardcollins.org/tools/xae/manifest.tsv\">manifest.tsv</a> and "
      "<a href=\"https://richardcollins.org/tools/xae/XAE_RULES.md\">XAE_RULES.md</a> by "
      "<code>scripts/build_xae_manifest.py</code>, so that HTML-only fetchers (such as Gemini, whose fetcher returned "
      "URL_FETCH_STATUS_MISC_ERROR for the raw .tsv and .md files on Dec 22, 2026) can read the digests and rules verbatim.</p>")
    w("<p><strong>Not hashed:</strong> inspect.html is <em>not</em> listed or hashed inside manifest.tsv, because it is generated "
      "after manifest.tsv, from manifest.tsv. The raw files remain the originals: programs and curl should read "
      "manifest.tsv and XAE_RULES.md directly. This page is a readable mirror, not a substitute for cryptographic checking.</p>")
    w("<p>Generation order: (1) hash the finalized payload files and write manifest.tsv; (2) compute manifest.tsv's own "
      "bytes, sha512 and sha256; (3) write this page. Nothing hashes itself.</p>")
    w("</div>")

    w('<h2 id="manifest-self">manifest.tsv self-record</h2>')
    w('<dl id="manifest-self-record">')
    w("  <dt>file</dt><dd>https://richardcollins.org/tools/xae/manifest.tsv</dd>")
    w('  <dt>bytes</dt><dd id="manifest-bytes">' + rec["bytes"] + "</dd>")
    w('  <dt>sha512</dt><dd id="manifest-sha512">' + rec["sha512"] + "</dd>")
    w('  <dt>sha256</dt><dd id="manifest-sha256">' + rec["sha256"] + "</dd>")
    w('  <dt>generated_utc</dt><dd id="manifest-generated-utc">' + html.escape(gen) + "</dd>")
    w("</dl>")

    w('<h2 id="payload-files">Payload files listed in manifest.tsv</h2>')
    w('<ul class="links" id="payload-list">')
    for r in rows:
        if len(r) != 6:
            continue
        w('  <li><a href="' + BASE_URL + html.escape(r[0]) + '">' + html.escape(r[0]) + "</a><br>"
          "version: " + html.escape(r[1]) + "<br>"
          "bytes: " + html.escape(r[2]) + "<br>"
          "sha512: <code>" + html.escape(r[3]) + "</code><br>"
          "sha256: <code>" + html.escape(r[4]) + "</code><br>"
          "updated_utc: " + html.escape(r[5]) + "</li>")
    w("</ul>")

    w('<h2>manifest.tsv (verbatim)</h2>')
    w('<pre id="manifest-tsv">' + html.escape(rec["text"], quote=False) + "</pre>")

    w('<h2>XAE_RULES.md (verbatim)</h2>')
    w('<pre id="xae-rules-md">' + html.escape(rules, quote=False) + "</pre>")

    w("<h2>Links</h2>")
    w('<ul class="links">')
    w(li("Converter page", "https://richardcollins.org/tools/xae/"))
    w(li("Manifest (#-header TSV)", "https://richardcollins.org/tools/xae/manifest.tsv"))
    w(li("Rules engine (JavaScript)", "https://richardcollins.org/tools/xae/xae-core.js"))
    w(li("Source parsers (JavaScript)", "https://richardcollins.org/tools/xae/parsers.js"))
    w(li("Rules (plain text)", "https://richardcollins.org/tools/xae/XAE_RULES.md"))
    w(li("Work Hub", "https://richardcollins.org/work/"))
    w("</ul>")
    w("<footer>Code license: MIT. Page text: CC BY 4.0. Richard Collins, The Internet Foundation. Dec 22, 2026.</footer>")
    w("</main>")
    w("</body>")
    w("</html>")
    text = "\n".join(parts) + "\n"
    out = os.path.join(XAE_DIR, "inspect.html")
    old = read_bytes(out).decode("utf-8") if os.path.isfile(out) else None
    if old == text:
        print("inspect.html already up to date")
    else:
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        print("wrote " + os.path.relpath(out, SITE_ROOT))


def main():
    step1_manifest()
    rec = step2_self_record()
    step3_inspect(rec)
    for r in data_rows(rec["text"]):
        print("  " + r[0] + "  version " + r[1] + "  bytes " + r[2])
    print("manifest.tsv itself (not listed in itself):")
    print("  bytes: " + rec["bytes"])
    print("  sha512: " + rec["sha512"])
    print("  sha256: " + rec["sha256"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
