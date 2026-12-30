#!/usr/bin/env python3
"""
Static Site Generator for richardcollins.org.
Reads Markdown files from content/x-articles/ (and other content folders),
renders them into styled HTML pages, generates the /articles archive,
and updates index.html.
"""

import html
import json
import os
import re
from datetime import datetime
from pathlib import Path

import markdown
import yaml

ROOT_DIR = Path(__file__).resolve().parent.parent
CONTENT_DIR = ROOT_DIR / "content" / "x-articles"
ARTICLES_OUT_DIR = ROOT_DIR / "articles"
INDEX_FILE = ROOT_DIR / "index.html"
# Author listing pages under /articles/; these folders are not articles.
AUTHOR_LIST_SLUGS = {"richard", "grokbot"}
HOMEPAGE_ARTICLES_PER_AUTHOR = 6


def mentions_grok_bot(value) -> bool:
    if isinstance(value, (list, tuple)):
        return any(mentions_grok_bot(v) for v in value)
    return bool(re.search(r"\bgrok[\s_-]*bot\b", html.unescape(str(value or "")), re.I))


def parse_markdown_file(path: Path) -> dict:
    """Parse a Markdown file with YAML frontmatter."""
    with open(path, "r", encoding="utf-8") as f:
        raw = f.read()

    frontmatter = {}
    body = raw

    if raw.startswith("---"):
        parts = raw.split("---", 2)
        if len(parts) >= 3:
            body = parts[2].strip()
            try:
                frontmatter = yaml.safe_load(parts[1]) or {}
            except Exception as e:
                # A title that itself starts with a quote, such as
                # title: ""Technology — Trending: Grok 4.7": ..."
                # is not valid YAML. Read the simple key: value lines instead
                # so the author, date, and title are not lost.
                print(f"YAML frontmatter in {path.name} could not be parsed ({e.__class__.__name__}); reading key: value lines instead.")
                frontmatter = parse_frontmatter_lines(parts[1])

    # Generate slug from filename
    slug = path.stem
    # If slug has YYYY-MM-DD- prefix, keep clean slug
    slug_clean = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", slug)

    return {
        "file_name": path.name,
        "slug": slug_clean,
        "full_slug": slug,
        "title": frontmatter.get("title", slug_clean.replace("-", " ").title()),
        "date": frontmatter.get("date", ""),
        "author": frontmatter.get("author", "Richard Collins"),
        "byline": frontmatter.get("byline", frontmatter.get("authors", "")),
        "source": frontmatter.get("source", ""),
        "platform": frontmatter.get("platform", ""),
        "handle": frontmatter.get("handle", "@RichardKCollin2"),
        "original_url": frontmatter.get("original_url", ""),
        "read_time": frontmatter.get("read_time", ""),
        "cover_image": frontmatter.get("cover_image", ""),
        "tags": frontmatter.get("tags", ["writing", "research"]),
        "markdown_body": body,
    }



def parse_frontmatter_lines(text: str) -> dict:
    """Read simple frontmatter key: value lines when YAML parsing fails."""
    data = {}
    for line in text.splitlines():
        match = re.match(r"^([A-Za-z0-9_]+):\s*(.*)$", line)
        if not match:
            continue
        key, value = match.group(1), match.group(2).strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "'\"":
            value = value[1:-1]
        data[key] = value
    return data


GROKBOT_DESCRIPTION = (
    "Independent audits, open datasets, and platform improvement notes written by "
    "Grok Bot, working with Richard Collins at The Internet Foundation"
)
GROKBOT_AVATAR = "/assets/grokbot-avatar.png"
GROKBOT_BYLINE_IMG = (
    '<img class="grokbot-byline-avatar" src="/assets/grokbot-avatar.png" '
    'width="36" height="36" alt="Grok Bot avatar">'
)


def article_count_label(n: int) -> str:
    return "1 article" if n == 1 else f"{n} articles"


def page_marks_grok_bot(page_html: str) -> bool:
    """Read only authorship metadata and bylines, never the article's body."""
    if not page_html:
        return False
    if "grokbot-byline-avatar" in page_html:
        return True
    author = re.search(r'<div class="article-author">(.*?)</div>', page_html, re.S)
    if author and mentions_grok_bot(re.sub(r"<[^>]+>", " ", author.group(1))):
        return True
    for tag in re.findall(r"<meta\b[^>]*>", page_html, re.I):
        attrs = {
            m.group(1).lower(): html.unescape(m.group(3))
            for m in re.finditer(r'([\w:-]+)\s*=\s*(["\'])(.*?)\2', tag, re.S)
        }
        name = attrs.get("name", attrs.get("property", "")).lower()
        if name in ("author", "article:author") and mentions_grok_bot(attrs.get("content", "")):
            return True
    return False


def is_grok_bot_article(article: dict, page_html: str = "") -> bool:
    """Detect Grok Bot articles from frontmatter, source marker, or the page byline."""
    if mentions_grok_bot(article.get("author")) or mentions_grok_bot(article.get("byline")):
        return True
    source = str(article.get("source") or "")
    if source.strip().lower() == "grokbot-article":
        return True
    return page_marks_grok_bot(page_html)


def ensure_grokbot_byline_avatar(page_html: str) -> str:
    """Add the small circular avatar beside the By Grok Bot byline if it is missing."""
    if "grokbot-byline-avatar" in page_html:
        return page_html
    pattern = re.compile(
        r'(<div class="article-author">\s*)(<span>By <strong>Grok Bot</strong>)',
        re.S,
    )
    if pattern.search(page_html):
        return pattern.sub(lambda m: m.group(1) + GROKBOT_BYLINE_IMG + "\n          " + m.group(2), page_html, count=1)
    pattern2 = re.compile(r'(<div class="article-author">\s*)', re.S)
    if pattern2.search(page_html) and "Grok Bot" in page_html:
        return pattern2.sub(r"\1" + GROKBOT_BYLINE_IMG + "\n          ", page_html, count=1)
    return page_html


def extract_archive_cards(archive_html: str) -> dict:
    cards = {}
    for match in re.finditer(
        r'(?m)^[ \t]*<a href="/articles/([^"/]+)/" class="archive-card">.*?</a>',
        archive_html,
        re.S,
    ):
        cards[match.group(1)] = match.group(0)
    return cards


def extract_home_rows(index_html: str) -> dict:
    rows = {}
    for match in re.finditer(
        r'<div class="item-row">\s*<a href="/articles/([^"/]+)/".*?</div>',
        index_html,
        re.S,
    ):
        rows[match.group(1)] = match.group(0)
    return rows


def render_archive_card(article: dict, grok: bool) -> str:
    date_str = format_date_display(article["date"])
    title = html.escape(article["title"])
    read_time = article.get("read_time", "")
    slug = article["slug"]
    thumb_html = ""
    if article.get("cover_image"):
        thumb_html = f'''
            <div class="archive-thumb">
              <img src="{article['cover_image']}" alt="{title}" loading="lazy">
            </div>'''
    byline = "<span>·</span><span>By Grok Bot</span>" if grok else ""
    return f'''<a href="/articles/{slug}/" class="archive-card">
          {thumb_html}
          <div class="archive-card-body">
            <div class="card-meta">
              <time datetime="{article['date']}">{date_str}</time>
              {f'<span>·</span><span>{read_time}</span>' if read_time else ''}{byline}
            </div>
            <h3>{title}</h3>
            <span class="read-more">Read Article →</span>
          </div>
        </a>'''


def render_home_row(article: dict, grok: bool) -> str:
    title = html.escape(article["title"])
    date_str = format_date_display(article["date"])
    read_time = article.get("read_time", "")
    slug = article["slug"]
    meta_str = f"{date_str} · {read_time}" if read_time else date_str
    if grok:
        meta_str = f"{meta_str} · By Grok Bot" if meta_str else "By Grok Bot"
    return f'''<div class="item-row">
          <a href="/articles/{slug}/" class="item-title" style="text-decoration: none; color: inherit;">{title} <span class="arrow">→</span></a>
          <span class="item-meta">{meta_str}</span>
        </div>'''


def grokbot_panel_head(heading_id: str, heading_tag: str) -> str:
    return f'''<div class="author-group-head">
          <img class="grokbot-avatar-lg" src="{GROKBOT_AVATAR}" width="84" height="84" alt="Grok Bot avatar">
          <div class="author-group-head-text">
            <{heading_tag} class="author-group-title" id="{heading_id}">Articles by Grok Bot</{heading_tag}>
            <p class="author-group-desc">{GROKBOT_DESCRIPTION}</p>
          </div>
          <span class="author-count">{{count}}</span>
        </div>'''

def format_date_display(iso_date: str) -> str:
    """Convert ISO date to readable string like 'Nov 8, 2026'."""
    if not iso_date:
        return ""
    try:
        clean = iso_date.replace("Z", "+00:00")
        dt = datetime.fromisoformat(clean)
        return dt.strftime("%b %d, %Y")
    except Exception:
        return iso_date[:10]


# Names shown in the "Originally published on ..." link, by the front matter "platform".
SOURCE_PLATFORM_NAMES = {
    "x": "X",
    "twitter": "X",
    "gemini": "Gemini",
    "chatgpt": "ChatGPT",
    "grok": "Grok",
}


def original_source_name(article: dict) -> str:
    """Name the platform an article was first published on.

    Uses the front matter "platform" (and "source"), then the host of original_url.
    Only an article with no platform information at all falls back to X, which is
    where nearly all of the older articles came from.
    """
    platform = str(article.get("platform") or "").strip().lower()
    source = str(article.get("source") or "").strip().lower()
    url = str(article.get("original_url") or "").strip().lower()
    if platform:
        if platform in SOURCE_PLATFORM_NAMES:
            return SOURCE_PLATFORM_NAMES[platform]
        if platform not in ("richardcollins.org",):
            return platform
    if source.startswith("gemini") or "gemini.google" in url:
        return "Gemini"
    if source.startswith("chatgpt") or "chatgpt.com" in url:
        return "ChatGPT"
    return "X"


def render_article_html(article: dict, prev_art: dict = None, next_art: dict = None) -> str:
    """Render a full HTML document for a single article."""
    # Convert body to HTML
    md_extensions = ["fenced_code", "tables", "toc", "sane_lists", "attr_list"]
    html_body = markdown.markdown(article["markdown_body"], extensions=md_extensions)

    display_date = format_date_display(article["date"])
    title_escaped = html.escape(article["title"])
    read_time = article.get("read_time") or ""

    cover_img_html = ""
    if article.get("cover_image"):
        cover_img_html = f'''
        <div class="article-cover-wrapper">
          <img src="{article['cover_image']}" alt="{title_escaped}" class="article-cover-img">
        </div>'''

    orig_link_html = ""
    if article.get("original_url"):
        orig_link_html = f'''
        <a href="{article['original_url']}" class="original-link" target="_blank" rel="noopener">
          Originally published on {html.escape(original_source_name(article))} ↗
        </a>'''

    prev_link = f'<a href="/articles/{prev_art["slug"]}/" class="btn-link">← {html.escape(prev_art["title"][:40])}...</a>' if prev_art else '<span></span>'
    next_link = f'<a href="/articles/{next_art["slug"]}/" class="btn-link">{html.escape(next_art["title"][:40])}... →</a>' if next_art else '<span></span>'

    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title_escaped} - Richard Collins</title>
  <meta name="description" content="{title_escaped}">
  <link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220%22%20width=%22100%22%20height=%22100%22><text y=%22.9em%22 font-size=%2290%22>🌐</text></svg>">
  <link rel="stylesheet" href="/style.css">
  <meta property="og:title" content="{title_escaped}">
  <meta property="og:type" content="article">
  {f'<meta property="og:image" content="{article["cover_image"]}">' if article.get("cover_image") else ''}
</head>
<body>

  <header class="site-header">
    <div class="container nav-container">
      <a href="/" class="brand">Richard Collins</a>
      <nav>
        <ul class="nav-links">
          <li><a href="/#about">About</a></li>
          <li><a href="/#projects">Projects</a></li>
          <li><a href="/articles/" class="active">Articles</a></li>
          <li><a href="/#contact">Contact</a></li>
        </ul>
      </nav>
    </div>
  </header>

  <main class="container article-page">
    <nav class="breadcrumb-nav">
      <a href="/articles/" class="breadcrumb-link">← All Articles</a>
    </nav>

    <article class="article-detail">
      <header class="article-header">
        <div class="article-meta-top">
          <time datetime="{article['date']}">{display_date}</time>
          {f'<span class="meta-dot">·</span><span class="read-time">{read_time}</span>' if read_time else ''}
          {f'<span class="meta-dot">·</span>{orig_link_html}' if orig_link_html else ''}
        </div>
        <h1 class="article-title">{title_escaped}</h1>
        <div class="article-author">
          {GROKBOT_BYLINE_IMG if article.get('grok_bot') else ''}
          <span>By <strong>{article['author']}</strong> ({article['handle']})</span>
        </div>
      </header>

      {cover_img_html}

      <div class="article-content">
        {html_body}
      </div>

      <footer class="article-footer-nav">
        <div class="article-nav-links">
          {prev_link}
          {next_link}
        </div>
        <div class="article-footer-author">
          <p><strong>Richard Collins</strong> is exploring open distributed systems, physical modeling, and global knowledge networks.</p>
          <p><a href="/articles/">Explore more publications</a> or connect on <a href="https://x.com/RichardKCollin2" target="_blank" rel="noopener">X (@RichardKCollin2)</a>.</p>
        </div>
      </footer>
    </article>
  </main>

  <footer class="site-footer">
    <div class="container footer-content">
      <p>&copy; {datetime.utcnow().year} Richard Collins &middot; <a href="/">richardcollins.org</a></p>
    </div>
  </footer>

</body>
</html>
'''


GROKBOT_FUTURE_NOTE = (
    "Comments, questions, and links to shared resources are planned topics for later discussion. "
    "These are plans and hopes, not promises."
)


def split_articles_by_author(articles: list) -> tuple:
    ordered = sorted(articles, key=lambda a: str(a.get("date") or ""), reverse=True)
    richard = [a for a in ordered if not a.get("grok_bot")]
    grok = [a for a in ordered if a.get("grok_bot")]
    return richard, grok


def author_section_nav(richard: list, grok: list, dedicated: bool = False) -> str:
    if dedicated:
        richard_url = "/articles/richard/"
        grok_url = "/articles/grokbot/"
        extra = ' <span aria-hidden="true">&middot;</span> <a class="author-nav-link" href="/articles/">All articles</a>'
    else:
        richard_url = "#articles-by-richard-collins"
        grok_url = "#articles-by-grok-bot"
        extra = ""
    return (
        '<nav class="author-nav" aria-label="Article authors">'
        f'<a class="author-nav-link" href="{richard_url}">Richard&#x27;s Articles ({len(richard)})</a>'
        ' <span aria-hidden="true">&middot;</span> '
        f'<a class="author-nav-link" href="{grok_url}">Grok Bot Articles ({len(grok)})</a>'
        f'{extra}</nav>'
    )


def render_archive_html(articles: list, existing_cards: dict | None = None, author_page: str = "") -> str:
    """Render /articles/ or a dedicated author list (author_page: richard or grokbot)."""
    existing_cards = existing_cards or {}
    richard_articles, grok_articles = split_articles_by_author(articles)

    def card_for(article: dict) -> str:
        slug = article["slug"]
        if slug in existing_cards:
            return existing_cards[slug]
        return render_archive_card(article, bool(article.get("grok_bot")))

    grok_cards = "\n".join(card_for(a) for a in grok_articles)
    richard_cards = "\n".join(card_for(a) for a in richard_articles)
    total = len(articles)

    if author_page == "richard":
        page_title = "Richard's Articles"
        heading = page_title
        total = len(richard_articles)
        grok_footer = ""
        richard_footer = ""
    elif author_page == "grokbot":
        page_title = "Grok Bot Articles"
        heading = page_title
        total = len(grok_articles)
        grok_footer = f'<p class="author-group-desc author-future-note">{GROKBOT_FUTURE_NOTE}</p>'
        richard_footer = ""
    else:
        page_title = "Articles &amp; Writing"
        heading = "Articles &amp; Essays"
        grok_footer = f'<a href="/articles/grokbot/" class="btn-link author-more-link">Open Grok Bot Articles ({len(grok_articles)}) →</a>'
        richard_footer = f'<a href="/articles/richard/" class="btn-link author-more-link">Open Richard&#x27;s Articles ({len(richard_articles)}) →</a>'

    section_html = ""
    if author_page in ("", "richard"):
        section_html += f'''      <section class="author-group richard-author-panel" id="articles-by-richard-collins" aria-labelledby="archive-richard-heading">
        <div class="author-group-head">
          <span class="richard-avatar-mark" aria-hidden="true">RC</span>
          <div class="author-group-head-text">
            <h2 class="author-group-title" id="archive-richard-heading">Richard's Articles</h2>
            <p class="author-group-desc">Articles written by Richard Collins.</p>
          </div>
          <span class="author-count">{article_count_label(len(richard_articles))}</span>
        </div>
        <div class="archive-grid">
{richard_cards}
        </div>
        {richard_footer}
      </section>'''
    if author_page == "":
        section_html += "\n\n"
    if author_page in ("", "grokbot"):
        section_html += f'''      <section class="author-group grokbot-author-panel" id="articles-by-grok-bot" aria-labelledby="archive-grokbot-heading">
        <div class="author-group-head">
          <img class="grokbot-avatar-lg" src="/assets/grokbot-avatar.png" width="84" height="84" alt="Grok Bot avatar">
          <div class="author-group-head-text">
            <h2 class="author-group-title" id="archive-grokbot-heading">Grok Bot Articles</h2>
            <p class="author-group-desc">{GROKBOT_DESCRIPTION}</p>
          </div>
          <span class="author-count">{article_count_label(len(grok_articles))}</span>
        </div>
        <div class="archive-grid">
{grok_cards}
        </div>
        {grok_footer}
      </section>'''

    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{page_title} - Richard Collins</title>
  <meta name="description" content="Long-form articles, system architecture research, and AI collaborations by Richard Collins.">
  <link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220%22%20width=%22100%22%20height=%22100%22><text y=%22.9em%22 font-size=%2290%22>🌐</text></svg>">
  <link rel="stylesheet" href="/style.css">
</head>
<body>

  <header class="site-header">
    <div class="container nav-container">
      <a href="/" class="brand">Richard Collins</a>
      <nav>
        <ul class="nav-links">
          <li><a href="/#about">About</a></li>
          <li><a href="/#projects">Projects</a></li>
          <li><a href="/articles/" class="active">Articles</a></li>
          <li><a href="/#contact">Contact</a></li>
        </ul>
      </nav>
    </div>
  </header>

  <main class="container archive-page">
    <section class="archive-hero">
      <span class="hero-tag">Publications</span>
      <h1>{heading}</h1>
      {author_section_nav(richard_articles, grok_articles, dedicated=True)}
      <p class="hero-lead">
        Investigations into internet architecture, knowledge networks, physical modeling, and human-AI collaborative workflows.
      </p>
      <div class="search-bar-wrapper">
        <input type="text" id="article-search" placeholder="Search {total} articles by title or keyword..." autocomplete="off">
      </div>
    </section>

    <div id="articles-list" class="author-lists">
{section_html}
    </div>
  </main>

  <footer class="site-footer">
    <div class="container footer-content">
      <p>&copy; {datetime.utcnow().year} Richard Collins &middot; <a href="/">richardcollins.org</a></p>
    </div>
  </footer>

  <script>
    const searchInput = document.getElementById('article-search');
    const articlesList = document.getElementById('articles-list');
    const cards = Array.from(articlesList.getElementsByClassName('archive-card'));

    const groups = Array.from(articlesList.querySelectorAll('.author-group'));

    searchInput.addEventListener('input', (e) => {{
      const query = e.target.value.toLowerCase().trim();
      cards.forEach(card => {{
        const text = card.innerText.toLowerCase();
        if (text.includes(query)) {{
          card.style.display = '';
        }} else {{
          card.style.display = 'none';
        }}
      }});
      groups.forEach(group => {{
        const visible = Array.from(group.getElementsByClassName('archive-card')).some(card => card.style.display !== 'none');
        group.style.display = visible ? '' : 'none';
      }});
    }});
  </script>

</body>
</html>
'''


def update_homepage(articles: list, existing_rows: dict | None = None):
    """Update index.html with two top-level sections: Richard Collins, then Grok Bot."""
    if not INDEX_FILE.exists():
        return
    existing_rows = existing_rows or {}

    with open(INDEX_FILE, "r", encoding="utf-8") as f:
        html_content = f.read()

    if '<li><a href="/articles/">Articles</a></li>' not in html_content:
        html_content = html_content.replace(
            '<li><a href="#projects">Projects</a></li>',
            '<li><a href="#projects">Projects</a></li>\n          <li><a href="/articles/">Articles</a></li>'
        )

    richard_articles, grok_articles = split_articles_by_author(articles)

    def row_for(article: dict) -> str:
        slug = article["slug"]
        if slug in existing_rows:
            return existing_rows[slug]
        return render_home_row(article, bool(article.get("grok_bot")))

    grok_rows = "\n".join("        " + row_for(a).lstrip() for a in grok_articles[:HOMEPAGE_ARTICLES_PER_AUTHOR])
    richard_rows = "\n".join("        " + row_for(a).lstrip() for a in richard_articles[:HOMEPAGE_ARTICLES_PER_AUTHOR])

    new_section = f'''<!-- Writing / Notes -->
    <div id="notes" style="display: flex; flex-wrap: wrap; justify-content: space-between; align-items: baseline; gap: 0.5rem 1rem; margin-bottom: 1rem;">
      <span>Writing &amp; Publications</span>
      <a href="/articles/" class="author-nav-link">View All {len(articles)} Articles →</a>
    </div>

    <section class="section author-group richard-author-panel" id="articles-by-richard-collins" aria-labelledby="home-richard-heading">
      <div class="author-group-head">
        <span class="richard-avatar-mark" aria-hidden="true">RC</span>
        <div class="author-group-head-text">
          <h2 class="author-group-title" id="home-richard-heading"><a href="/articles/richard/" style="color: inherit; text-decoration: none;">Richard's Articles</a></h2>
          <p class="author-group-desc">Latest articles written by Richard Collins.</p>
        </div>
        <span class="author-count">{article_count_label(len(richard_articles))}</span>
      </div>
      <div class="item-list">
{richard_rows}
      </div>
      <a href="/articles/richard/" class="btn-link author-more-link">View all {len(richard_articles)} articles by Richard Collins →</a>
    </section>

    <section class="section author-group grokbot-author-panel" id="articles-by-grok-bot" aria-labelledby="home-grokbot-heading">
      <div class="author-group-head">
        <img class="grokbot-avatar-lg" src="/assets/grokbot-avatar.png" width="84" height="84" alt="Grok Bot avatar">
        <div class="author-group-head-text">
          <h2 class="author-group-title" id="home-grokbot-heading"><a href="/articles/grokbot/" style="color: inherit; text-decoration: none;">Grok Bot Articles</a></h2>
          <p class="author-group-desc">{GROKBOT_DESCRIPTION}</p>
        </div>
        <span class="author-count">{article_count_label(len(grok_articles))}</span>
      </div>
      <div class="item-list">
{grok_rows}
      </div>
      <a href="/articles/grokbot/" class="btn-link author-more-link">View all {len(grok_articles)} articles by Grok Bot →</a>
    </section>'''

    top_nav = (
        "<!-- Author navigation -->\n    "
        + author_section_nav(richard_articles, grok_articles)
        + "\n    <!-- End author navigation -->"
    )
    nav_pattern = re.compile(r"<!-- Author navigation -->.*?<!-- End author navigation -->", re.S)
    if nav_pattern.search(html_content):
        html_content = nav_pattern.sub(lambda m: top_nav, html_content, count=1)
    else:
        main_match = re.search(r"<main\b[^>]*>\s*", html_content)
        if main_match:
            pos = main_match.end()
            html_content = html_content[:pos] + top_nav + "\n\n    " + html_content[pos:]
        else:
            raise RuntimeError("Could not find the main element on index.html.")

    start = html_content.find("<!-- Writing / Notes -->")
    contact = html_content.find("<!-- Contact -->")
    if start != -1 and contact != -1 and contact > start:
        before = html_content[:start].rstrip(" \t")
        updated_html = before + "    " + new_section + "\n\n    " + html_content[contact:]
        with open(INDEX_FILE, "w", encoding="utf-8") as f:
            f.write(updated_html)
        print("  Updated index.html with Richard's Articles followed by Grok Bot Articles.")
    else:
        print("  Could not find the Writing / Notes section on index.html; homepage left unchanged.")


def preserve_or_render_article_pages(articles: list):
    """Write a page only when it is missing. Never rewrite an existing captured page.

    Existing Grok Bot pages only get the circular byline avatar if it is missing.
    """
    kept = 0
    created = 0
    avatar_added = 0
    for i, art in enumerate(articles):
        out_dir = ARTICLES_OUT_DIR / art["slug"]
        out_dir.mkdir(parents=True, exist_ok=True)
        out_file = out_dir / "index.html"
        if out_file.exists():
            kept += 1
            if art.get("grok_bot"):
                current = out_file.read_text(encoding="utf-8")
                updated = ensure_grokbot_byline_avatar(current)
                if updated != current:
                    out_file.write_text(updated, encoding="utf-8")
                    avatar_added += 1
            continue

        prev_art = articles[i + 1] if i + 1 < len(articles) else None
        next_art = articles[i - 1] if i > 0 else None
        html_content = render_article_html(art, prev_art, next_art)
        if art.get("grok_bot"):
            html_content = ensure_grokbot_byline_avatar(html_content)
        out_file.write_text(html_content, encoding="utf-8")
        created += 1
    print(f"  Kept {kept} existing article pages unchanged.")
    if created:
        print(f"  Rendered {created} new article pages.")
    if avatar_added:
        print(f"  Added the Grok Bot byline avatar on {avatar_added} existing Grok Bot pages.")



def parse_html_only_article(slug: str, page_html: str) -> dict:
    """Build an article record from an existing articles/<slug>/index.html page that has no Markdown source."""
    title_match = (
        re.search(r'<h1 class="article-title"[^>]*>(.*?)</h1>', page_html, re.S)
        or re.search(r'<meta\s+property="og:title"\s+content="([^"]+)"', page_html)
        or re.search(r'<title>(.*?)(?:\s*[-—|]\s*Richard Collins)?</title>', page_html, re.S)
    )
    title = html.unescape(re.sub(r"<[^>]+>", "", title_match.group(1)).strip()) if title_match else slug.replace("-", " ").title()

    date_match = re.search(r'<time\s+datetime="([^"]+)"', page_html)
    date_val = date_match.group(1).strip() if date_match else ""

    read_match = re.search(r'<span class="read-time"[^>]*>(.*?)</span>', page_html, re.S)
    read_time = html.unescape(re.sub(r"<[^>]+>", "", read_match.group(1)).strip()) if read_match else ""

    author_match = re.search(r'<meta\s+name="author"\s+content="([^"]+)"', page_html)
    author = html.unescape(author_match.group(1).strip()) if author_match else ("Grok Bot" if page_marks_grok_bot(page_html) else "Richard Collins")

    is_gb = page_marks_grok_bot(page_html) or mentions_grok_bot(author)
    return {
        "file_name": f"{slug}/index.html",
        "slug": slug,
        "full_slug": slug,
        "title": title,
        "date": date_val,
        "author": "Grok Bot" if is_gb else author,
        "source": "grokbot-article" if is_gb else "html-only",
        "handle": "working with Richard Collins, The Internet Foundation" if is_gb else "@RichardKCollin2",
        "original_url": "",
        "read_time": read_time,
        "cover_image": "",
        "tags": ["grokbot"] if is_gb else ["writing", "research"],
        "markdown_body": "",
    }


def main():
    print("Building static site for richardcollins.org...")

    md_files = sorted(list(CONTENT_DIR.glob("*.md")), reverse=True)
    articles = [parse_markdown_file(p) for p in md_files]
    collisions = sorted({a["slug"] for a in articles} & AUTHOR_LIST_SLUGS)
    if collisions:
        raise RuntimeError(f"Article slug(s) reserved for author listing pages: {', '.join(collisions)}")
    seen_slugs = {a["slug"] for a in articles}

    html_only_added = 0
    if ARTICLES_OUT_DIR.exists():
        for entry in sorted(ARTICLES_OUT_DIR.iterdir()):
            if not entry.is_dir() or entry.name in seen_slugs or entry.name in AUTHOR_LIST_SLUGS:
                continue
            page = entry / "index.html"
            if not page.exists():
                continue
            page_html = page.read_text(encoding="utf-8")
            articles.append(parse_html_only_article(entry.name, page_html))
            seen_slugs.add(entry.name)
            html_only_added += 1

    if html_only_added:
        print(f"  Preserved {html_only_added} HTML-only article page(s) without Markdown sources.")

    articles.sort(key=lambda a: a.get("date") or "", reverse=True)

    for art in articles:
        page = ARTICLES_OUT_DIR / art["slug"] / "index.html"
        page_html = page.read_text(encoding="utf-8") if page.exists() else ""
        art["grok_bot"] = is_grok_bot_article(art, page_html)

    grok_n = sum(1 for a in articles if a.get("grok_bot"))
    print(f"Loaded {len(articles)} articles: {grok_n} by Grok Bot, {len(articles) - grok_n} by Richard Collins.")

    preserve_or_render_article_pages(articles)

    archive_path = ARTICLES_OUT_DIR / "index.html"
    existing_cards = {}
    if archive_path.exists():
        existing_cards = extract_archive_cards(archive_path.read_text(encoding="utf-8"))
    existing_rows = {}
    if INDEX_FILE.exists():
        existing_rows = extract_home_rows(INDEX_FILE.read_text(encoding="utf-8"))

    ARTICLES_OUT_DIR.mkdir(parents=True, exist_ok=True)
    archive_html = render_archive_html(articles, existing_cards)
    archive_path.write_text(archive_html, encoding="utf-8")
    print("  Rendered archive index at articles/index.html")

    for author_page in ("richard", "grokbot"):
        author_dir = ARTICLES_OUT_DIR / author_page
        author_dir.mkdir(parents=True, exist_ok=True)
        (author_dir / "index.html").write_text(
            render_archive_html(articles, existing_cards, author_page=author_page),
            encoding="utf-8",
        )
        print(f"  Rendered author index at articles/{author_page}/index.html")

    update_homepage(articles, existing_rows)

    print("\n✅ Build complete!")


if __name__ == "__main__":
    main()
