#!/usr/bin/env python3
"""Lossless publisher for an X Article saved from a real browser ("Webpage, Complete").

License: MIT (Richard Collins / The Internet Foundation)
Uses Python 3 standard library only.

Usage:
  python3 publish_from_browser_html.py <status_id> <saved_html_path> <repo_dir> [--published-utc ISO8601]
"""

import argparse
import html as html_lib
import re
import shutil
import sys
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from zoneinfo import ZoneInfo

CT = ZoneInfo("America/Chicago")

ALLOWED_BLOCK_TAGS = {
    "p", "h1", "h2", "h3", "h4", "h5", "h6",
    "ul", "ol", "li", "blockquote", "pre", "figure", "figcaption", "hr",
}
ALLOWED_INLINE_TAGS = {
    "strong", "b", "em", "i", "u", "s", "del", "code", "a", "br", "img", "sup", "sub",
}
VOID_TAGS = {"br", "hr", "img"}

# Tags that only wrap or decorate content; they are dropped but their contents are kept.
WRAPPER_TAGS = {"div", "span", "b", "i", "section", "article", "template", "main", "header", "footer", "nav", "time", "small", "mark"}
# Tags whose contents are skipped entirely (see skip_depth).
SKIPPED_TAGS = {"style", "script", "svg", "button"}
VIDEO_LIMIT_BYTES = 50 * 1024 * 1024


def fail(msg: str):
    """Stop without writing the article, so nothing is silently dropped."""
    sys.exit(f"Error: {msg}. Nothing written; this article needs a converter change before it can be published losslessly.")


def slugify(text: str) -> str:
    text = re.sub(r"[^\w\s-]", "", text.lower())
    return re.sub(r"[\s_-]+", "-", text).strip("-")[:60] or "untitled"


def detect_ext(data: bytes, orig_name: str) -> str:
    if Path(orig_name).suffix.lower() in {".jpg", ".jpeg", ".png", ".webp", ".gif"}:
        return Path(orig_name).suffix.lower()
    if data.startswith(b"\xff\xd8\xff"):
        return ".jpg"
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        return ".png"
    if data.startswith(b"RIFF") and data[8:12] == b"WEBP":
        return ".webp"
    if data.startswith(b"GIF8"):
        return ".gif"
    return ".jpg"


def extract_element_by_attr(raw: str, attr_name: str, attr_value: str) -> str:
    """Extract the inner HTML of the first element matching attr_name='attr_value'."""
    pat = re.compile(rf'<([a-zA-Z0-9]+)\b[^>]*\b{re.escape(attr_name)}="{re.escape(attr_value)}"[^>]*>', re.S)
    m = pat.search(raw)
    if not m:
        return ""
    tag = m.group(1).lower()
    pos = m.end()
    depth = 1
    tag_re = re.compile(rf'<(/?)({tag})\b[^>]*>', re.I | re.S)
    for tm in tag_re.finditer(raw, pos):
        if tm.group(1) == "/":
            depth -= 1
            if depth == 0:
                return raw[pos:tm.start()]
        else:
            if not tm.group(0).rstrip().endswith("/>"):
                depth += 1
    return ""


class BodyCleaner(HTMLParser):
    """Strip Tailwind/wrapper noise and <style>/<script>, preserve semantic HTML + images."""

    def __init__(self, html_dir: Path, img_dest: Path, video_dest: Path | None = None, status_id: str = ""):
        super().__init__(convert_charrefs=False)
        self.html_dir = html_dir
        self.img_dest = img_dest
        self.video_dest = video_dest
        self.status_id = status_id
        self.copied_videos = []
        self.in_video = 0
        self.in_figcaption = 0
        self.video_figure_depth = 0   # >0 while inside the <figure> that holds a <video> we already wrapped
        self.figure_depth = 0
        self.out = []
        self.skip_depth = 0
        self.copied_images = []
        self.tag_counts = {}

    def _copy_image(self, src: str) -> str:
        rel = src.lstrip("./")
        cand = self.html_dir / rel
        if not cand.is_file():
            return src
        data = cand.read_bytes()
        ext = detect_ext(data, cand.name)
        stem = cand.stem if cand.suffix else cand.name
        dest_name = f"{stem}{ext}"
        dest = self.img_dest / dest_name
        if not dest.exists():
            shutil.copy2(cand, dest)
        self.copied_images.append(dest_name)
        return f"/assets/images/articles/{dest_name}"

    def _local_file(self, src: str) -> Path | None:
        if not src or re.match(r"^(https?:)?//|^data:|^blob:", src):
            return None
        cand = self.html_dir / src.lstrip("./").split("?")[0].split("#")[0]
        return cand if cand.is_file() else None

    def _video(self, ad: dict):
        """Embedded video (added Dec 30, 2026). Keep a local copy when the capture saved one
        and it is at most 50 MB; otherwise keep the poster image linked to the article on X."""
        x_url = f"https://x.com/RichardKCollin2/status/{self.status_id}"
        poster_html = ""
        poster_local = None
        poster = ad.get("poster", "")
        if poster:
            cand = self._local_file(poster)
            if cand is None:
                fail(f"video poster {poster} was not saved locally by the capture")
            poster_local = self._copy_image("." + str(cand.relative_to(self.html_dir)) if not poster.startswith("./") else poster)
        src = ad.get("src", "")
        vid = self._local_file(src) if src else None
        self.pending_video_src = src
        if vid is not None and vid.stat().st_size <= VIDEO_LIMIT_BYTES and self.video_dest is not None:
            self.video_dest.mkdir(parents=True, exist_ok=True)
            dest = self.video_dest / (vid.stem + ".mp4")
            if not dest.exists():
                shutil.copy2(vid, dest)
            self.copied_videos.append(dest.name)
            poster_attr = f' poster="{poster_local}"' if poster_local else ""
            open_fig, close_fig = ("", "") if self.figure_depth > 0 else ('<figure class="x-media x-video">', "</figure>")
            self.video_close_fig = close_fig
            self.out.append(f'{open_fig}<video controls playsinline preload="metadata"{poster_attr}>'
                            f'<source src="/assets/videos/articles/{dest.name}" type="video/mp4"></video>'
                            f'<figcaption class="x-video-link"><a href="{x_url}" target="_blank" rel="noopener">Video on X</a></figcaption>{close_fig}')
            self.video_mode = "local"
        else:
            if not poster_local:
                fail(f"video {src or '(no src)'} has no local copy and no saved poster image")
            open_fig, close_fig = ("", "") if self.figure_depth > 0 else ('<figure class="x-media x-video">', "</figure>")
            self.out.append(f'{open_fig}<a href="{x_url}" target="_blank" rel="noopener">'
                            f'<img src="{poster_local}" alt="Video poster"></a>'
                            f'<figcaption class="x-video-link"><a href="{x_url}" target="_blank" rel="noopener">Watch this video on X</a></figcaption>{close_fig}')
            self.video_mode = "poster-link"
        self.tag_counts["video"] = self.tag_counts.get("video", 0) + 1

    def handle_starttag(self, tag, attrs):
        t = tag.lower()
        if t in SKIPPED_TAGS:
            self.skip_depth += 1
            return
        if self.skip_depth > 0:
            return

        ad = dict(attrs)
        if t == "figure":
            self.figure_depth += 1
        if t == "video":
            self.in_video += 1
            if self.figure_depth > 0:
                self.video_figure_depth = self.figure_depth
            self._video(ad)
            return
        if self.in_video:
            if t == "source":
                return
            fail(f"unexpected <{t}> inside <video>")
        if t == "figcaption":
            self.in_figcaption += 1
        if t == "img":
            src = ad.get("src", "")
            if "profile_images" in src:
                return
            new_src = self._copy_image(src)
            alt = html_lib.escape(ad.get("alt", ""), quote=True)
            self.out.append(f'<img src="{new_src}" alt="{alt}">')
            self.tag_counts["img"] = self.tag_counts.get("img", 0) + 1
            return

        if t == "a":
            href = ad.get("href", "")
            # Drop wrapper zoom links around article images
            if "/article/" in href and "/media/" in href:
                return
            safe_href = html_lib.escape(href, quote=True)
            self.out.append(f'<a href="{safe_href}" target="_blank" rel="noopener">')
            self.tag_counts["a"] = self.tag_counts.get("a", 0) + 1
            return

        if t in ALLOWED_BLOCK_TAGS or t in ALLOWED_INLINE_TAGS:
            # Map h1 inside body down to h2, keep h2/h3 clean
            out_tag = "h2" if t == "h1" else t
            self.out.append(f"<{out_tag}>")
            self.tag_counts[out_tag] = self.tag_counts.get(out_tag, 0) + 1
            return
        if t in WRAPPER_TAGS:
            return
        # Unknown block or inline element: stop instead of dropping it silently (Dec 30, 2026).
        fail(f"unknown element <{t}> in the article body")

    def handle_endtag(self, tag):
        t = tag.lower()
        if t in SKIPPED_TAGS:
            if self.skip_depth > 0:
                self.skip_depth -= 1
            return
        if self.skip_depth > 0:
            return
        if t == "video":
            self.in_video = max(0, self.in_video - 1)
            return
        if self.in_video:
            return
        if t == "figcaption":
            self.in_figcaption = max(0, self.in_figcaption - 1)
        if t in VOID_TAGS:
            return
        if t == "a":
            # Only close <a> if we opened one (simple check: count unmatched <a)
            if self.out and not self.out[-1].endswith("</a>"):
                # Check open <a> balance
                joined = "".join(self.out)
                if joined.count("<a ") > joined.count("</a>"):
                    self.out.append("</a>")
            return
        if t == "figure":
            self.figure_depth = max(0, self.figure_depth - 1)
        if t in ALLOWED_BLOCK_TAGS or t in ALLOWED_INLINE_TAGS:
            out_tag = "h2" if t == "h1" else t
            self.out.append(f"</{out_tag}>")

    def handle_data(self, data):
        if self.skip_depth > 0:
            return
        self.out.append(data)

    def handle_entityref(self, name):
        if self.skip_depth > 0:
            return
        self.out.append(f"&{name};")

    def handle_charref(self, name):
        if self.skip_depth > 0:
            return
        self.out.append(f"&#{name};")


def publish_one(status_id: str, html_path: Path, repo: Path, published_utc: str | None = None):
    raw = html_path.read_text(encoding="utf-8", errors="replace")

    title_html = extract_element_by_attr(raw, "data-article-part", "title")
    title = html_lib.unescape(re.sub(r"<[^>]+>", "", title_html)).strip()
    if not title:
        sys.exit(f"Error: no data-article-part='title' found in {html_path}")

    body_raw = extract_element_by_attr(raw, "data-article-part", "body")
    if not body_raw:
        sys.exit(f"Error: no data-article-part='body' found in {html_path}")

    img_dest = repo / "assets" / "images" / "articles"
    img_dest.mkdir(parents=True, exist_ok=True)

    # Extract cover image
    cover_html = extract_element_by_attr(raw, "data-article-part", "cover")
    cover_rel = None
    cm = re.search(r'<img[^>]+src="([^"]+)"', cover_html)
    if cm:
        cand = html_path.parent / cm.group(1).lstrip("./")
        if cand.is_file():
            data = cand.read_bytes()
            ext = detect_ext(data, cand.name)
            stem = cand.stem if cand.suffix else cand.name
            dest_name = f"{stem}{ext}"
            dest = img_dest / dest_name
            if not dest.exists():
                shutil.copy2(cand, dest)
            cover_rel = f"/assets/images/articles/{dest_name}"

    cleaner = BodyCleaner(html_path.parent, img_dest, repo / "assets" / "videos" / "articles", status_id)
    cleaner.feed(body_raw)
    body_html = "".join(cleaner.out).strip()
    # Clean excessive blank lines
    body_html = re.sub(r"\n{3,}", "\n\n", body_html)

    # Compute read time from plain text words
    plain_words = len(re.sub(r"<[^>]+>", " ", body_html).split())
    read_mins = max(1, round(plain_words / 220))

    if published_utc:
        dt_utc = datetime.fromisoformat(published_utc.replace("Z", "+00:00"))
    else:
        dt_utc = datetime.now(timezone.utc)
    dt_ct = dt_utc.astimezone(CT)
    date_prefix = dt_ct.strftime("%Y-%m-%d")
    date_iso = dt_ct.strftime("%Y-%m-%dT%H:%M:00Z")
    pub_utc_str = dt_utc.strftime("%Y-%m-%dT%H:%M:%S.000Z")

    slug = slugify(title)
    out_md = repo / "content" / "x-articles" / f"{date_prefix}-{slug}.md"

    escaped_title = title.replace('"', '\\"')
    fm_lines = [
        "---",
        f'title: "{escaped_title}"',
        f"date: '{date_iso}'",
        "author: Richard Collins",
        "handle: '@RichardKCollin2'",
        f"original_url: https://x.com/RichardKCollin2/status/{status_id}",
        "platform: x",
        "source: x-article",
        "format: x-browser-rendered-html",
        "tags:",
        "- writing",
        "- research",
        "- ai-collaboration",
        f"read_time: {read_mins} min read",
    ]
    if cover_rel:
        fm_lines.append(f"cover_image: {cover_rel}")
    fm_lines.append(f"published_at_utc: '{pub_utc_str}'")
    fm_lines.append("---")

    out_md.write_text("\n".join(fm_lines) + "\n\n" + body_html + "\n", encoding="utf-8")
    print(f"OK {status_id} -> {out_md.name} | words={plain_words} | cover={cover_rel} | inline_imgs={cleaner.copied_images} | videos={cleaner.copied_videos} | tags={cleaner.tag_counts}")
    return out_md


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("status_id")
    ap.add_argument("saved_html")
    ap.add_argument("repo_dir")
    ap.add_argument("--published-utc", default=None)
    args = ap.parse_args()
    publish_one(args.status_id, Path(args.saved_html), Path(args.repo_dir), args.published_utc)


if __name__ == "__main__":
    main()
