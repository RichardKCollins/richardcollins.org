#!/usr/bin/env python3
"""Regenerate sitemap.xml for the public pages of richardcollins.org.

Lists every HTML page in the site repository (index.html pages and other .html
pages), except files under folders that start with a dot, and writes
sitemap.xml at the site root. Each <lastmod> is the date of the last git commit
that changed that page (the file date if git has no record).

Usage, from anywhere inside the repository:
    python3 scripts/build_sitemap.py

The script prints one line: the name of sitemap.xml and the number of pages.
robots.txt points search engines to https://richardcollins.org/sitemap.xml.
"""
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from xml.sax.saxutils import escape

SITE = "https://richardcollins.org"
ROOT = Path(__file__).resolve().parent.parent


def page_url(rel: Path) -> str:
    if rel.name == "index.html":
        parent = rel.parent.as_posix()
        return f"{SITE}/" if parent == "." else f"{SITE}/{parent}/"
    return f"{SITE}/{rel.as_posix()}"


def last_changed(rel: Path) -> str:
    try:
        out = subprocess.run(
            ["git", "log", "-1", "--format=%cs", "--", rel.as_posix()],
            cwd=ROOT, capture_output=True, text=True, check=False,
        ).stdout.strip()
        if out:
            return out
    except OSError:
        pass
    ts = (ROOT / rel).stat().st_mtime
    return datetime.fromtimestamp(ts, timezone.utc).strftime("%Y-%m-%d")


def main() -> int:
    pages = []
    for path in sorted(ROOT.rglob("*.html")):
        rel = path.relative_to(ROOT)
        if any(part.startswith(".") for part in rel.parts) or rel.parts[0] in {"node_modules", "content", "scripts"}:
            continue
        pages.append(rel)
    pages.sort(key=lambda r: (r.as_posix() != "index.html", page_url(r)))

    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for rel in pages:
        lines.append("  <url>")
        lines.append(f"    <loc>{escape(page_url(rel))}</loc>")
        lines.append(f"    <lastmod>{last_changed(rel)}</lastmod>")
        lines.append("  </url>")
    lines.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"sitemap.xml: {len(pages)} pages")
    return 0


if __name__ == "__main__":
    sys.exit(main())
