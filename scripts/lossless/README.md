# Lossless X Article Publisher (`scripts/lossless/`)

This folder holds the exact Python scripts used by the daily 6:00 AM CT automation to copy Richard Collins's X Articles (`@RichardKCollin2`) onto `https://richardcollins.org/` without dropping headings, lists, quotes, bold/italic, links, or original-resolution images.

- **License:** MIT (code) / CC BY 4.0 (documentation)
- **Files:**
  - `publish_x_article.py` — Fetches `https://x.com/RichardKCollin2/article/<status_id>`, extracts X's structured `ArticleByTweetId` record, downloads every image at original resolution into `assets/images/articles/`, and writes `content/x-articles/YYYY-MM-DD-slug.md` with the HTML body. Exits with an error and writes nothing if the structured record is missing or contains an unknown block type.
  - `extract.py` — Parses the embedded `ArticleByTweetId` record out of the downloaded HTML page.
  - `xarticle_to_html.py` — Converts X's structured `content_state` blocks and inline styles into clean HTML.
  - `capture_rendered_article.mjs` — Added Dec 20, 2026. Opens `https://x.com/RichardKCollin2/article/<status_id>` in a new tab of the visible desktop Chrome through its local DevTools port (`127.0.0.1:9223`), waits until the rendered `data-article-part="title"` and `data-article-part="body"` sections exist, scrolls the page so lazy images load, saves the rendered HTML as `<out_dir>/<status_id>.html`, and downloads each article image at original resolution into `<out_dir>/<status_id>_files/`, rewriting the image sources to those local files. The result has the same layout as a Chrome "Webpage, Complete" save, so `publish_from_browser_html.py` can read it. It does not depend on Chrome's Save dialog. Node 24+ only, no extra packages. It exits with an error if the article does not render or an image cannot be downloaded.
  - `publish_from_browser_html.py` — Reads a browser-rendered article HTML file (`data-article-part` sections), copies the cover and inline images into `assets/images/articles/`, and writes `content/x-articles/YYYY-MM-DD-slug.md` while keeping headings, lists, bold, italic, links, and images.

## Daily 6:00 AM CT Workflow

1. Check recent posts by `@RichardKCollin2` via X's API and compare status IDs against `original_url` in `content/x-articles/*.md`.
2. For each new X Article (oldest first), capture the rendered page and convert it:
   - `node scripts/lossless/capture_rendered_article.mjs <status_id> /home/box/Downloads`
   - `python3 scripts/lossless/publish_from_browser_html.py <status_id> /home/box/Downloads/<status_id>.html <repo_dir> --published-utc <article created_at>`
   - The older `publish_x_article.py <status_id> <repo_dir>` only works while X still embeds the `ArticleByTweetId` record.
3. Run `/workspace/venv-x/bin/python scripts/build_site.py` (the system `python3` on the bot's computer does not have the `markdown` module) to regenerate `articles/<slug>/index.html`, the archive, and the homepage.
4. Commit and publish to `https://richardcollins.org/`. If any article fails lossless extraction, do not fall back to plain text; leave the site unchanged and report the exact error.

## Known Issue Observed Dec 19, 2026

Starting Dec 19, 2026, plain HTTPS fetches to `https://x.com/RichardKCollin2/article/<status_id>` (and headless Chrome fetches) stopped returning the embedded `ArticleByTweetId` record and instead return a 13,280-byte `"JavaScript is not available"` shell page. X's official API (`get_posts_by_ids` with `article`) currently returns `plain_text`, `title`, `cover_media`, and `entities`, not structured rich-text blocks.

## Change on Dec 20, 2026

The 6:00 AM CT run on Dec 20, 2026 loaded the new article "Why Systemic Problems Persist and How to Fix Them as a Whole" (`2134375139039203361`) in the visible desktop Chrome, but Chrome's Save dialog did not open, so no "Webpage, Complete" file was produced and the article was not published. `capture_rendered_article.mjs` replaces that manual Save step by reading the rendered page directly from the same desktop Chrome.
