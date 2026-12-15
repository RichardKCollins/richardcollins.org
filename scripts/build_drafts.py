#!/usr/bin/env python3
"""Render content/drafts/*.md to drafts/<slug>/ content/topics/*.md to topics/<slug>/ and content/conversations/*.md to conversations/<slug>/
using the article template. These pages are kept out of the /articles archive and homepage."""
from pathlib import Path
import build_site as bs

ROOT = bs.ROOT_DIR
SECTIONS = [("drafts", "this page is a draft"), ("topics", "topic page"), ("conversations", "preserved conversation")]

def main():
  for name, note in SECTIONS:
    SRC = ROOT / "content" / name
    OUT = ROOT / name
    for f in sorted(SRC.glob("*.md")):
        art = bs.parse_markdown_file(f)
        page = bs.render_article_html(art)
        page = page.replace('href="/articles/" class="breadcrumb-link">← All Articles',
                            f'href="/articles/" class="breadcrumb-link">← All Articles ({note})')
        d = OUT / art["slug"]; d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(page, encoding="utf-8")
        print("rendered", d.relative_to(ROOT))

if __name__ == "__main__":
    main()
