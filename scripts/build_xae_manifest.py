#!/usr/bin/env python3
"""
Build tools/xae/manifest.tsv for the standalone XAE converter files.

Writes:  tools/xae/manifest.tsv   (served at https://richardcollins.org/tools/xae/manifest.tsv)

Reads the finalized payload files in tools/xae/:
    index.html, xae-core.js, parsers.js, XAE_RULES.md
and records, for each one: path, version, exact byte count, lowercase hex
SHA-512, lowercase hex SHA-256, and updated_utc (the file's modification time,
ISO-8601 UTC).

Run this AFTER all payload files are final. manifest.tsv never lists or hashes
itself; its own digest is recorded in the saved-change (commit) message.

Format: "#"-prefixed header lines, then a tab-separated header row and one row
per file. No JSON. Pure Python 3 standard library only.

Usage (from the richardcollins.org repository root):
    python3 scripts/build_xae_manifest.py
"""

import datetime
import hashlib
import os
import sys

SITE_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
XAE_DIR = os.path.join(SITE_ROOT, "tools", "xae")
PAYLOAD = ["index.html", "xae-core.js", "parsers.js", "XAE_RULES.md"]
VERSION = "1.0.0"
BASE_URL = "https://richardcollins.org/tools/xae/"


def utc_iso(ts):
    return datetime.datetime.fromtimestamp(ts, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def main():
    rows = []
    for name in PAYLOAD:
        path = os.path.join(XAE_DIR, name)
        if not os.path.isfile(path):
            sys.exit("missing payload file: " + path)
        with open(path, "rb") as f:
            data = f.read()
        rows.append([
            name,
            VERSION,
            str(len(data)),
            hashlib.sha512(data).hexdigest(),
            hashlib.sha256(data).hexdigest(),
            utc_iso(os.path.getmtime(path)),
        ])
    generated = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    lines = [
        "# format: xae-manifest-tsv",
        "# version: " + VERSION,
        "# base_url: " + BASE_URL,
        "# generated_utc: " + generated,
        "# note: Generated after payload files are finalized; does not hash itself. "
        "Verify manifest.tsv digest against the repository commit message.",
        "\t".join(["path", "version", "bytes", "sha512", "sha256", "updated_utc"]),
    ]
    lines.extend("\t".join(r) for r in rows)
    out = os.path.join(XAE_DIR, "manifest.tsv")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    print("wrote " + os.path.relpath(out, SITE_ROOT))
    for r in rows:
        print("  " + r[0] + "  version " + r[1] + "  bytes " + r[2])
    return 0


if __name__ == "__main__":
    sys.exit(main())
