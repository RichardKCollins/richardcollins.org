# Lossless X Article Publisher (`scripts/lossless/`)

This folder holds the exact Python scripts used by the daily 6:00 AM CT automation to copy Richard Collins's X Articles (`@RichardKCollin2`) onto `https://richardcollins.org/` without dropping headings, lists, quotes, bold/italic, links, or original-resolution images.

- **License:** MIT (code) / CC BY 4.0 (documentation)
- **Files:**
  - `publish_x_article.py` — Fetches `https://x.com/RichardKCollin2/article/<status_id>`, extracts X's structured `ArticleByTweetId` record, downloads every image at original resolution into `assets/images/articles/`, and writes `content/x-articles/YYYY-MM-DD-slug.md` with the HTML body. Exits with an error and writes nothing if the structured record is missing or contains an unknown block type.
  - `extract.py` — Parses the embedded `ArticleByTweetId` record out of the downloaded HTML page.
  - `xarticle_to_html.py` — Converts X's structured `content_state` blocks and inline styles into clean HTML.

## Daily 6:00 AM CT Workflow

1. Check recent posts by `@RichardKCollin2` via X's API and compare status IDs against `original_url` in `content/x-articles/*.md`.
2. For each new X Article (oldest first), run `publish_x_article.py <status_id> <repo_dir>`.
3. Run `scripts/build_site.py` to regenerate `articles/<slug>/index.html`, the archive, and the homepage.
4. Commit and publish to `https://richardcollins.org/`. If any article fails lossless extraction, do not fall back to plain text; leave the site unchanged and report the exact error.

## Known Issue Observed Dec 19, 2026

Starting Dec 19, 2026, plain HTTPS fetches to `https://x.com/RichardKCollin2/article/<status_id>` (and headless Chrome fetches) stopped returning the embedded `ArticleByTweetId` record and instead return a 13,280-byte `"JavaScript is not available"` shell page. X's official API (`get_posts_by_ids` with `article`) currently returns `plain_text`, `title`, `cover_media`, and `entities`, not structured rich-text blocks.
