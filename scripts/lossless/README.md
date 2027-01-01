# Lossless X Article Publisher (`scripts/lossless/`)

This folder holds the exact Python scripts used by the daily 6:00 AM CT automation to copy Richard Collins's X Articles (`@RichardKCollin2`) onto `https://richardcollins.org/` without dropping headings, lists, quotes, bold/italic, links, or original-resolution images.

- **License:** MIT (code) / CC BY 4.0 (documentation)
- **Files:**
  - `publish_x_article.py` — Fetches `https://x.com/RichardKCollin2/article/<status_id>`, extracts X's structured `ArticleByTweetId` record, downloads every image at original resolution into `assets/images/articles/`, and writes `content/x-articles/YYYY-MM-DD-slug.md` with the HTML body. Exits with an error and writes nothing if the structured record is missing or contains an unknown block type.
  - `extract.py` — Parses the embedded `ArticleByTweetId` record out of the downloaded HTML page.
  - `xarticle_to_html.py` — Converts X's structured `content_state` blocks and inline styles into clean HTML.
  - `capture_rendered_article.mjs` — Added Dec 20, 2026. Opens `https://x.com/RichardKCollin2/article/<status_id>` in a new tab of the visible desktop Chrome through its local DevTools port (`127.0.0.1:9223`), waits until the rendered `data-article-part="title"` and `data-article-part="body"` sections exist, scrolls the page so lazy images load, saves the rendered HTML as `<out_dir>/<status_id>.html`, and downloads each article image at original resolution into `<out_dir>/<status_id>_files/`, rewriting the image sources to those local files. The result has the same layout as a Chrome "Webpage, Complete" save, so `publish_from_browser_html.py` can read it. It does not depend on Chrome's Save dialog. Node 24+ only, no extra packages. It exits with an error if the article does not render or an image cannot be downloaded.
  - `find_browser.mjs` — Added Jan 1, 2027. Finds running desktop browsers started by `box-chrome`, preferring the current desktop, and starts one with `box-chrome --sand-prepare` if none is running.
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

## Change on Dec 30, 2026: dividers and embedded videos

The last 2 of the 273 older X articles were rebuilt after the converter learned two more things:

- **Dividers.** In X's record a divider is an `atomic` block whose entity type is `DIVIDER`. `xarticle_to_html.py` now writes `<hr class="x-divider">`, shown as a centered "···" like on X (`style.css`). The browser path already kept `<hr>`.
- **Embedded videos.** A media item whose `__typename` is `ApiVideo` is now written as `<video controls>` with the highest-bitrate MP4 saved under `assets/videos/articles/` and the poster image saved under `assets/images/articles/`, plus a "Video on X" link to the article. `capture_rendered_article.mjs` now saves each `<video>` MP4 (up to 50 MB) and its poster next to the images, and `publish_from_browser_html.py` copies them into the site. If the video file was not saved or is over 50 MB, the poster image is kept with a "Watch this video on X" link.
- **Unknown content stops.** Unknown block or entity types in X's record still stop the converter. `publish_from_browser_html.py` now also stops, writes nothing, and prints the tag name when the article body contains an element it does not know (for example `<table>` or `<iframe>`), instead of silently dropping it. Wrapper tags such as `div` and `span` are still unwrapped as before.
- **Options for rebuilding an existing article** with `publish_x_article.py`: set `X_ARTICLE_RECORD_JSON=<saved record>.json` to reuse a saved `ArticleByTweetId` record instead of fetching X; `--out-name <existing file>.md` writes over that existing file instead of refusing because the article is already on site; `--no-captions` leaves out X image captions. Since Dec 30, 2026 captions are kept by default.
- Note: `scripts/build_site.py` keeps existing `articles/<slug>/index.html` pages unchanged. After changing an existing article's Markdown, render that page again (for example by moving the old page aside before the build, then checking the previous/next links).

## Change on Dec 30, 2026: image captions restored

The Dec 15, 2026 rebuild of the older articles did not write X image captions. 38 of those articles have 61 captions in X's records. `restore_image_captions.py <repo_dir> <saved_records_dir> <report.json> [--apply]` inserts each missing caption as `<figcaption class="x-caption">` just before `</figure>` of its image, in both the content file and the built page, and changes nothing else. It skips and lists a caption that is already a `<figcaption>` or whose image figure is not found exactly once. A caption is inserted even when the same text also appears in the article body, because X shows both. On Dec 30, 2026 it added 59 captions in 37 articles (45 in the first run and 14 in a second run); 2 were already present (the dog article). All 61 captions in 38 articles are now shown.

## Change on Jan 1, 2027: automatic browser discovery and startup

The daily run on Jan 1, 2027 at about 5:55 AM CT failed because the capture script always used port 9223. Each desktop has its own browser: `box-chrome` assigns port 9222 plus the display number, so display :1 uses 9223 and display :2 uses 9224. At the time of diagnosis, no browser listened on 9223. Chrome 158 was running on display :2 and port 9224. On display :1, the enabled External browser mode opened an "External browser" viewer window. That viewer uses a private pipe and does not contain the article itself; saving it as "Webpage, Complete" saved only the viewer.

The same capture command now finds the port from the running `box-chrome` processes. It prefers the current desktop's browser and otherwise uses another running desktop browser. If none is running, it runs `box-chrome --sand-prepare` on the current desktop to start the desktop browser without a window. It never launches a raw Chrome binary. It opens only its own new tab and closes that tab afterward, leaving existing tabs alone.

Before saving, the script checks that the page is on X and contains the article title and body. It also stops if an article image was not saved locally. Image downloading, original resolution, video handling, and conversion are unchanged. If capture fails, do not treat the "External browser" viewer as the article. Follow the workflow above and leave the site unchanged rather than publishing a partial or plain-text copy.
