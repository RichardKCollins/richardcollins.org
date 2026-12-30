#!/usr/bin/env python3
"""Lossless publisher for one X Article -> richardcollins.org content file.

Usage: python publish_x_article.py <status_id> <repo_dir>
Reads the public article page https://x.com/RichardKCollin2/article/<id>, extracts X's structured
record (headings, lists, quotes, bold/italic, links, images), converts it to HTML block by block,
downloads every image at original resolution into assets/images/articles/, and writes
content/x-articles/YYYY-MM-DD-slug.md whose body is that HTML (the site's Markdown build passes it
through unchanged). Exits non-zero, writing nothing, if anything in the record is not understood."""
import json, os, re, subprocess, sys, urllib.request
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent / "research"))
from xarticle_to_html import Converter, find
from extract import extract

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"

def slugify(text):
    text = re.sub(r"[^\w\s-]", "", text.lower())
    return re.sub(r"[\s_-]+", "-", text).strip("-")[:60] or "untitled"

def fetch(url, path):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r: data = r.read()
    Path(path).write_bytes(data); return data

def main(status_id, repo):
    repo = Path(repo); work = HERE / "pages"; work.mkdir(exist_ok=True)
    page = work / f"a_{status_id}.html"
    saved = os.environ.get("X_ARTICLE_RECORD_JSON")   # reuse a saved ArticleByTweetId record (JSON)
    if saved:
        rec = json.loads(Path(saved).read_text(encoding="utf-8"))
    else:
        fetch(f"https://x.com/RichardKCollin2/article/{status_id}", page)
        rec = extract(str(page))
    if not rec: sys.exit("no ArticleByTweetId record found in the page")
    (work / f"s_{status_id}.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1))
    art = find(rec, "content_state")
    fname = lambda info: info["original_img_url"].rsplit("/", 1)[1]
    images = {}
    def src(mid, info):
        images[fname(info)] = info["original_img_url"]; return "/assets/images/articles/" + fname(info)
    videos = {}                              # local file name -> download URL (added Dec 30, 2026)
    def video_src(mid, info):
        variants = [v for v in info.get("variants", []) if v.get("content_type") == "video/mp4"]
        poster = None
        pv = info.get("preview_image") or {}
        if pv.get("original_img_url"):
            poster_name = pv["original_img_url"].rsplit("/", 1)[1]
            if "." not in poster_name: poster_name += ".jpg"
            images[poster_name] = pv["original_img_url"]; poster = "/assets/images/articles/" + poster_name
        out = {"poster": poster, "x_url": f"https://x.com/RichardKCollin2/status/{status_id}", "src": None}
        if variants:
            best = max(variants, key=lambda v: v.get("bit_rate", 0))
            name = f"{mid}.mp4"
            videos[name] = best["url"]; out["src"] = "/assets/videos/articles/" + name
        return out
    conv = Converter(rec, src)
    conv.video_src = video_src
    conv.keep_captions = "--no-captions" not in sys.argv   # X image captions kept by default (Dec 30, 2026)
    body = conv.convert()                      # raises on anything unknown -> nothing written
    cover = ""
    cm = find(rec, "cover_media_results")
    if cm:
        info = cm["cover_media_results"]["result"]["media_info"]
        images[fname(info)] = info["original_img_url"]; cover = "/assets/images/articles/" + fname(info)
    pub = datetime.fromtimestamp(art["metadata"]["first_published_at_secs"], timezone.utc)
    local = pub.astimezone(ZoneInfo("America/Chicago"))
    words = len(re.sub(r"<[^>]+>", " ", body).split())
    title = art["title"]
    slug = slugify(title)
    out = repo / "content" / "x-articles" / f"{local:%Y-%m-%d}-{slug}.md"
    if "--out-name" in sys.argv:               # rebuild an existing article under its existing filename
        out = repo / "content" / "x-articles" / sys.argv[sys.argv.index("--out-name") + 1]
    for f in (repo / "content" / "x-articles").glob("*.md"):
        if "--out-name" in sys.argv: continue
        if f"/status/{status_id}" in f.read_text(encoding="utf-8"): sys.exit(f"already on site: {f.name}")
    imgdir = repo / "assets" / "images" / "articles"; imgdir.mkdir(parents=True, exist_ok=True)
    for name, url in images.items():           # original resolution, never resized
        if not (imgdir / name).exists(): fetch(url + "?name=orig", imgdir / name)
    viddir = repo / "assets" / "videos" / "articles"
    for name, url in videos.items():
        viddir.mkdir(parents=True, exist_ok=True)
        if not (viddir / name).exists():
            fetch(url, viddir / name)
        if (viddir / name).stat().st_size > 50 * 1024 * 1024:
            sys.exit(f"video {name} is larger than 50 MB; nothing written to content/. Keep the poster with a link to the video on X instead, or decide otherwise")
    fm = ["---", "title: " + json.dumps(title, ensure_ascii=False),
          f"date: '{local:%Y-%m-%dT%H:%M:00}Z'", "author: Richard Collins", "handle: '@RichardKCollin2'",
          f"original_url: https://x.com/RichardKCollin2/status/{status_id}", "platform: x", "source: x-article",
          "format: x-content-state-html", "tags:", "- writing", "- research", "- ai-collaboration",
          f"read_time: {max(1, round(words / 230))} min read"]
    if cover: fm.append(f"cover_image: {cover}")
    fm += [f"published_at_utc: '{pub:%Y-%m-%dT%H:%M:%S.000Z}'", "---", ""]
    out.write_text("\n".join(fm) + "\n" + body + "\n", encoding="utf-8")
    print(json.dumps({"file": str(out.relative_to(repo)), "slug": slug, "title": title,
                      "images": list(images), "videos": list(videos), "report": dict(conv.report)}, ensure_ascii=False))

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
