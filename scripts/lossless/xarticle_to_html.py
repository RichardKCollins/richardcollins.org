"""Convert an X Article's structured record (ArticleByTweetId content_state, read from the
public article page HTML) into HTML, block by block. Fails loudly on anything it does not know,
so nothing is silently dropped."""
import html, json, re, sys
from collections import Counter

KNOWN_STYLES = {"Bold": "strong", "Italic": "em", "Strikethrough": "s", "Underline": "u", "Code": "code"}
BLOCK_TAGS = {"unstyled": "p", "header-one": "h2", "header-two": "h3", "header-three": "h4",
              "blockquote": "blockquote", "code-block": "pre"}
LIST_TAGS = {"unordered-list-item": "ul", "ordered-list-item": "ol"}

def u16_units(text):
    """Split text into per-UTF-16-unit slots (Draft.js offsets are UTF-16). A surrogate pair
    becomes the char followed by an empty string, so slicing by offset stays exact."""
    out = []
    for ch in text:
        out.append(ch)
        if ord(ch) > 0xFFFF: out.append("")
    return out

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

def href_for(t):
    return t if re.match(r"^[a-z]+://", t, re.I) else "https://" + t

class Converter:
    def __init__(self, record, image_src):
        self.art = find(record, "content_state")
        self.cs = self.art["content_state"]
        em = self.cs["entity_map"]
        self.entities = {str(e["key"]): e["value"] for e in em} if isinstance(em, list) else em
        self.media = {m["media_id"]: m["media_info"] for m in self.art.get("media_entities", [])}
        self.image_src = image_src          # function(media_id, info) -> src used in the page
        self.report = Counter()
        self.used_media = []

    def inline(self, b):
        units = u16_units(b["text"])
        n = len(units)
        styles = [set() for _ in range(n)]
        for r in b["inline_style_ranges"]:
            if r["style"] not in KNOWN_STYLES: raise ValueError(f"unknown inline style {r['style']}")
            self.report["style:" + r["style"]] += 1
            for i in range(r["offset"], min(n, r["offset"] + r["length"])): styles[i].add(r["style"])
        links = [None] * n
        for u in b["data"].get("urls", []):
            self.report["autolink"] += 1
            for i in range(u["from_index"], min(n, u["to_index"])): links[i] = href_for(u["text"])
        for er in b["entity_ranges"]:
            e = self.entities[str(er["key"])]
            t = e["type"]
            self.report["entity:" + t] += 1
            if t == "LINK":
                for i in range(er["offset"], min(n, er["offset"] + er["length"])): links[i] = e["data"]["url"]
            elif t == "TWEMOJI":
                pass  # the emoji character itself is in the text
            elif t == "MEDIA" and b["type"] == "atomic":
                pass
            else:
                raise ValueError(f"unhandled entity {t} in block {b['key']}")
        # group runs with identical (styles, link)
        out, i = [], 0
        order = ["Code", "Bold", "Italic", "Underline", "Strikethrough"]
        while i < n:
            j = i
            while j < n and styles[j] == styles[i] and links[j] == links[i]: j += 1
            seg = html.escape("".join(units[i:j])).replace("\n", "<br>\n")
            for s in reversed([s for s in order if s in styles[i]]):
                tag = KNOWN_STYLES[s]; seg = f"<{tag}>{seg}</{tag}>"
            if links[i]:
                seg = f'<a href="{html.escape(links[i])}" target="_blank" rel="noopener">{seg}</a>'
            out.append(seg); i = j
        return "".join(out)

    def atomic(self, b):
        parts = []
        for er in b["entity_ranges"]:
            e = self.entities[str(er["key"])]
            if e["type"] != "MEDIA": raise ValueError(f"atomic block with {e['type']}")
            for item in e["data"]["media_items"]:
                mid = item["media_id"]
                info = self.media.get(mid)
                if not info or info.get("__typename") != "ApiImage":
                    raise ValueError(f"media {mid} missing or not an image: {info}")
                self.used_media.append(mid)
                src = self.image_src(mid, info)
                w, h = info["original_img_width"], info["original_img_height"]
                parts.append(f'<figure class="x-media"><a href="{html.escape(src)}"><img src="{html.escape(src)}" '
                             f'width="{w}" height="{h}" alt="" loading="lazy"></a></figure>')
        return "\n".join(parts)

    def convert(self):
        """Return HTML; each top-level block is separated by a blank line so Markdown
        processors pass it through as raw HTML unchanged."""
        out, open_list, items = [], None, []
        def close():
            nonlocal open_list, items
            if open_list:
                out.append(f"<{open_list}>\n" + "\n".join(items) + f"\n</{open_list}>")
            open_list, items = None, []
        for b in self.cs["blocks"]:
            t = b["type"]; self.report["block:" + t] += 1
            if b.get("depth", 0): raise ValueError("nested list depth not handled yet")
            lt = LIST_TAGS.get(t)
            if open_list and open_list != lt: close()
            if lt:
                open_list = lt
                items.append(f"  <li>{self.inline(b)}</li>")
            elif t == "atomic":
                out.append(self.atomic(b))
            elif t in BLOCK_TAGS:
                tag = BLOCK_TAGS[t]; inner = self.inline(b)
                if t == "blockquote": out.append(f"<blockquote><p>{inner}</p></blockquote>")
                elif t == "code-block": out.append(f"<pre><code>{inner}</code></pre>")
                elif t == "unstyled" and not b["text"].strip(): out.append('<p class="x-blank">&nbsp;</p>')
                else: out.append(f'<{tag} class="x-{t}">{inner}</{tag}>')
            else:
                raise ValueError(f"unknown block type {t}")
        close()
        unused = set(self.media) - set(self.used_media)
        if unused: raise ValueError(f"media in record but not placed: {unused}")
        return "\n\n".join(out)

if __name__ == "__main__":
    rec = json.load(open(sys.argv[1]))
    c = Converter(rec, lambda mid, info: info["original_img_url"] + "?name=orig")
    print(c.convert())
    print(dict(c.report), file=sys.stderr)
