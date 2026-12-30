#!/usr/bin/env python3
"""Restore X image captions that the Dec 15, 2026 lossless rebuild did not carry over.

Usage: python3 scripts/lossless/restore_image_captions.py <repo_dir> <saved_records_dir> <report.json> [--apply]

For every saved X article record (s_<status_id>.json) whose media entities have a caption,
find the article's content file and built page, locate the one <figure> that shows that image,
and insert <figcaption class="x-caption">caption</figcaption> just before </figure>.
Only that text is inserted; nothing else changes.

A caption is skipped (and listed) when:
- it is already a <figcaption> under that image,
- its text already appears in the article body (content file or built page),
- the image's figure is not found exactly once in the content file or the built page.
Writes a JSON report; prints only the report file name.
"""
import html, json, re, sys
from pathlib import Path

def find(o, k):
    if isinstance(o, dict):
        if k in o: return o
        for v in o.values():
            r = find(v, k)
            if r is not None: return r
    if isinstance(o, list):
        for v in o:
            r = find(v, k)
            if r is not None: return r

def norm(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()

def body_of_md(t):
    return t.split("---", 2)[2] if t.startswith("---") else t

def body_of_page(t):
    m = re.search(r'<div class="article-content">(.*?)</div>\s*<footer class="article-footer-nav">', t, re.S)
    return m.group(1) if m else None

def main():
    repo = Path(sys.argv[1]); recs = Path(sys.argv[2]); report_path = Path(sys.argv[3]); apply = "--apply" in sys.argv
    byid = {}
    for f in (repo / "content" / "x-articles").glob("*.md"):
        m = re.search(r"/status/(\d+)", f.read_text(encoding="utf-8"))
        if m: byid.setdefault(m.group(1), []).append(f)
    report = {"articles_with_captions": 0, "captions_in_records": 0, "inserted": [], "skipped": [], "articles_changed": []}
    for rf in sorted(recs.glob("s_*.json")):
        sid = rf.name[2:-5]
        art = find(json.loads(rf.read_text(encoding="utf-8")), "content_state")
        cs = art["content_state"]; em = cs["entity_map"]
        ents = [e["value"] for e in em] if isinstance(em, list) else list(em.values())
        media = {m["media_id"]: m["media_info"] for m in art.get("media_entities", [])}
        caps = []
        for e in ents:
            if e["type"] == "MEDIA" and e["data"].get("caption"):
                items = e["data"]["media_items"]
                info = media.get(items[0]["media_id"], {}) if items else {}
                url = info.get("original_img_url") or (info.get("preview_image") or {}).get("original_img_url", "")
                caps.append((e["data"]["caption"], url.rsplit("/", 1)[-1], len(items)))
        if not caps: continue
        report["articles_with_captions"] += 1
        report["captions_in_records"] += len(caps)
        files = byid.get(sid, [])
        if len(files) != 1:
            for c, img, n in caps: report["skipped"].append({"status_id": sid, "caption": c, "reason": f"{len(files)} content files for this status"})
            continue
        md = files[0]
        slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", md.stem)
        page = repo / "articles" / slug / "index.html"
        mt = md.read_text(encoding="utf-8"); pt = page.read_text(encoding="utf-8")
        changed = False
        for c, img, n in caps:
            entry = {"status_id": sid, "file": md.name, "slug": slug, "image": img, "caption": c}
            if n != 1 or not img:
                report["skipped"].append({**entry, "reason": "caption belongs to several media items or image unknown"}); continue
            fig_re = re.compile(r'<figure class="x-media"><a href="/assets/images/articles/' + re.escape(img) + r'">.*?</figure>', re.S)
            mf = fig_re.findall(mt); pf = fig_re.findall(pt)
            if len(mf) != 1 or len(pf) != 1:
                report["skipped"].append({**entry, "reason": f"figure found {len(mf)} times in content and {len(pf)} times in page"}); continue
            if "<figcaption" in mf[0] or "<figcaption" in pf[0]:
                report["skipped"].append({**entry, "reason": "caption already present as <figcaption>"}); continue
            nc = norm(c)
            in_md = nc in norm(body_of_md(mt)); pb = body_of_page(pt)
            in_pg = pb is None or nc in norm(pb)
            if in_md or in_pg:
                report["skipped"].append({**entry, "reason": "caption text already appears in the body" + (" (content file)" if in_md else "") + (" (built page)" if in_pg else "")}); continue
            cap_html = f'<figcaption class="x-caption">{html.escape(c, quote=False)}</figcaption>'
            new_mf = mf[0][:-len("</figure>")] + cap_html + "</figure>"
            new_pf = pf[0][:-len("</figure>")] + cap_html + "</figure>"
            mt = mt.replace(mf[0], new_mf, 1); pt = pt.replace(pf[0], new_pf, 1)
            changed = True
            report["inserted"].append(entry)
        if changed:
            report["articles_changed"].append(md.name)
            if apply:
                md.write_text(mt, encoding="utf-8"); page.write_text(pt, encoding="utf-8")
    report["applied"] = apply
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    print(report_path)

if __name__ == "__main__":
    main()
