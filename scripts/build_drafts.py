#!/usr/bin/env python3
"""Render content/drafts/*.md to drafts/<slug>/index.html using the article template.
Drafts are kept out of the /articles archive and homepage."""
from pathlib import Path
import build_site as bs

ROOT = bs.ROOT_DIR
SRC = ROOT / "content" / "drafts"
OUT = ROOT / "drafts"

def main():
    files = sorted(SRC.glob("*.md"))
    for f in files:
        art = bs.parse_markdown_file(f)
        page = bs.render_article_html(art)
        page = page.replace('href="/articles/" class="breadcrumb-link">← All Articles',
                            'href="/articles/" class="breadcrumb-link">← All Articles (this page is a draft)')
        d = OUT / art["slug"]; d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(page, encoding="utf-8")
        print("rendered", d.relative_to(ROOT))

if __name__ == "__main__":
    main()
