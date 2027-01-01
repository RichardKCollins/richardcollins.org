#!/usr/bin/env python3
# build_catalogue.py - catalogue of the public objects on a website.
# Version 1.0, January 1, 2027. Written by Grok Bot for Richard Collins,
# The Internet Foundation. SPDX-License-Identifier: MIT
#
# Python 3.8 or later, standard library only.
#
# Makes a dated, machine-readable list of every public object on a site, with
# its type, byline, roles, source, dates, revision, project, canonical source,
# license and sha256, so that a person or an AI can list the site from one
# plain data file without crawling it. Each run also records what it could not
# classify, what it could not access, and what changed since the previous run.
#
# Two ways to read the site:
#   --repo PATH   a local copy of the site repository (default: the repository
#                 that holds this script, or the current folder)
#   --live URL    the published site: reads sitemap.xml, lists every published
#                 file from the public GitHub repository tree, and fetches
#                 every file over HTTPS to compute its sha256
#
# Usage:
#   python3 build_catalogue.py                      (local repository)
#   python3 build_catalogue.py --live https://richardcollins.org
#   python3 build_catalogue.py --repo PATH --out DIR --date YYYY-MM-DD
#
# Files written in the output folder (default: catalogue/ in the repository):
#   catalogue_YYYY-MM-DD.tsv        one row per object
#   latest.tsv                      the same, stable name, newest run
#   changes_since_PREVIOUS.tsv      added, removed and modified objects
#   unclassified_YYYY-MM-DD.tsv     objects no rule could classify
#   inaccessible_YYYY-MM-DD.tsv     files or pages that could not be read
#   reconciliation_YYYY-MM-DD.tsv   counts checked against indexes and sitemap
#   changes_log.tsv                 every change of every run, oldest first
#   changes.xml                     Atom feed of those changes, newest first
# PREVIOUS is the date of the previous run, or its date and time if both runs
# were on the same day.
#
# All TSV files are UTF-8, tab-separated, with '#' comment lines first and one
# column-name line. Tabs, newlines and backslashes inside a value are written
# as \t, \n, \r and \\.
#
# The terminal shows each step and ends with:
#   Done: N objects, U unclassified, I inaccessible, C changed

import argparse
import datetime as dt
import hashlib
import html
import json
import os
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape as xml_escape, quoteattr as xml_attr
from pathlib import Path

VERSION = "1.1"
DEFAULT_SITE = "https://richardcollins.org"
DEFAULT_GITHUB = "RichardKCollins/richardcollins.org"
USER_AGENT = "richardcollins-catalogue/%s (+https://richardcollins.org/catalogue/)" % VERSION

COLUMNS = [
    "object_id", "url", "type", "subtype", "title", "author_byline", "roles",
    "source", "original_url", "date_published", "last_modified", "revision",
    "project", "canonical_source_path", "public_path", "license", "sha256",
    "sha256_of", "bytes", "content_type", "part_of", "rule",
]
CHANGE_COLUMNS = ["change", "object_id", "url", "type", "field", "previous_value", "current_value"]
UNCLASSIFIED_COLUMNS = ["object_id", "url", "public_path", "reason"]
INACCESSIBLE_COLUMNS = ["url", "path", "problem"]
RECONCILE_COLUMNS = ["check", "expected", "found", "result", "details"]

# Files that are never catalogued: caches, private staging, and the
# catalogue's own output (which would otherwise change on every run).
EXCLUDE_PARTS = {"__pycache__", ".git", "node_modules", ".browser_data"}
EXCLUDE_PREFIXES = ("improvement-node/assets/", ".github/")  # .github/ is in the repository but not served
EXCLUDE_CATALOGUE_DATA = re.compile(r"^catalogue/(catalogue_.*\.tsv|latest\.tsv|changes_since_.*\.tsv|unclassified_.*\.tsv|inaccessible_.*\.tsv|reconciliation_.*\.tsv|changes_log\.tsv|changes\.xml)$")
EXCLUDE_NAMES = re.compile(r"(^|/)watch-[^/]*-seen\.txt$|\.pyc$")

PROGRAM_EXT = {".py", ".js", ".mjs"}
DATA_EXT = {".tsv", ".csv", ".json"}
IMAGE_EXT = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg"}
MEDIA_EXT = {".mp4", ".webm", ".wav", ".mp3", ".ogg"}
FONT_EXT = {".woff", ".woff2", ".ttf", ".otf"}

PROJECTS = [
    ("ai-conversations/", "AI Conversation Archive Project"),
    ("ca/", "AI Conversation Archive Project"),
    ("cv/", "AI Conversation Archive Project"),
    ("cv.py", "AI Conversation Archive Project"),
    ("c5.txt", "AI Conversation Archive Project"),
    ("surveys/bangla-wikipedia/", "Bangla Wikipedia Survey"),
    ("improvement-node/", "GrokBot Improvement Node"),
    ("threads/", "Live Conversation Test"),
    ("tools/xae/", "X Article Editor Converter"),
    ("tools/x-monthly-report/", "X monthly report"),
    ("xm.py", "X monthly report"),
    ("tools/grok-history/", "Grok conversation history tools"),
    ("gc.py", "Grok conversation history tools"),
    ("tools/xcheck/", "X archive check"),
    ("xc.py", "X archive check"),
    ("tools/catalogue/", "Site catalogue"),
    ("cat.py", "Site catalogue"),
    ("scripts/catalogue/", "Site catalogue"),
    ("topics/all-human-languages/", "All Human Languages"),
    ("conversations/", "Preserved AI conversations"),
    ("work/", "Work Hub"),
    ("articles/", "Articles"),
    ("content/x-articles/", "Articles"),
]


def say(msg):
    print(msg, flush=True)


def esc(v):
    s = "" if v is None else str(v)
    return s.replace("\\", "\\\\").replace("\t", "\\t").replace("\n", "\\n").replace("\r", "\\r")


def unesc(s):
    out, i = [], 0
    while i < len(s):
        c = s[i]
        if c == "\\" and i + 1 < len(s):
            n = s[i + 1]
            out.append({"t": "\t", "n": "\n", "r": "\r", "\\": "\\"}.get(n, n))
            i += 2
        else:
            out.append(c)
            i += 1
    return "".join(out)


def write_tsv(path, header_lines, columns, rows):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        for h in header_lines:
            f.write("# " + h + "\n")
        f.write("\t".join(columns) + "\n")
        for r in rows:
            f.write("\t".join(esc(r.get(c, "")) for c in columns) + "\n")


def read_tsv(path):
    meta, columns, rows = {}, None, []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if columns is None and line.startswith("#"):
                k, _, v = line[1:].strip().partition(":")
                meta[k.strip()] = v.strip()
                continue
            if columns is None:
                columns = line.split("\t")
                continue
            if line == "":
                continue
            vals = [unesc(x) for x in line.split("\t")]
            rows.append(dict(zip(columns, vals)))
    return meta, columns or [], rows


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def excluded(path):
    parts = path.split("/")
    if any(p in EXCLUDE_PARTS for p in parts):
        return True
    if path.startswith(EXCLUDE_PREFIXES):
        return True
    if EXCLUDE_CATALOGUE_DATA.match(path):
        return True
    return bool(EXCLUDE_NAMES.search(path))


# ---------------------------------------------------------------- sources

class Source:
    """Gives the list of public files and the bytes of each one."""

    def __init__(self):
        self.inaccessible = []
        self.site = DEFAULT_SITE
        self.head = ""
        self.mode = ""

    def files(self):
        raise NotImplementedError

    def read(self, path):
        raise NotImplementedError

    def git_info(self, paths):
        return {}

    def sitemap(self):
        raise NotImplementedError


def run_git(repo, *args):
    try:
        p = subprocess.run(["git", "-C", str(repo)] + list(args), capture_output=True, check=False)
        if p.returncode != 0:
            return None
        return p.stdout
    except OSError:
        return None


class GitHistory:
    """Last and first commit of every file, from one pass over git log."""

    def __init__(self, repo):
        self.last, self.first = {}, {}
        out = run_git(repo, "log", "--format=%x01%H %cI", "--name-only", "--no-renames")
        if out is None:
            self.available = False
            return
        self.available = True
        commit, date = "", ""
        for line in out.decode("utf-8", "replace").split("\n"):
            if line.startswith("\x01"):
                commit, _, date = line[1:].partition(" ")
                if not self.head:
                    self.head = commit
                continue
            if not line:
                continue
            if line not in self.last:
                self.last[line] = (commit, date)
            self.first[line] = (commit, date)
        if not hasattr(self, "head"):
            self.head = ""

    head = ""


class RepoSource(Source):
    def __init__(self, repo):
        super().__init__()
        self.repo = Path(repo).resolve()
        self.mode = "local repository"
        self.history = GitHistory(self.repo)
        self.head = self.history.head

    def files(self):
        out = run_git(self.repo, "ls-files", "-z")
        if out is not None:
            names = [n for n in out.decode("utf-8").split("\0") if n]
        else:
            names = []
            for root, dirs, fs in os.walk(self.repo):
                dirs[:] = [d for d in dirs if d not in EXCLUDE_PARTS and not d.startswith(".")]
                for f in fs:
                    names.append((Path(root) / f).relative_to(self.repo).as_posix())
        result = []
        for n in sorted(names):
            if excluded(n):
                continue
            if not (self.repo / n).is_file():
                self.inaccessible.append({"url": self.site + "/" + n, "path": n,
                                          "problem": "tracked by git but missing from the working folder"})
                continue
            result.append(n)
        return result

    def read(self, path):
        try:
            return (self.repo / path).read_bytes()
        except OSError as e:
            self.inaccessible.append({"url": self.site + "/" + path, "path": path, "problem": str(e.strerror)})
            return None

    def git_info(self, paths):
        info = {}
        if not self.history.available:
            return info
        for p in paths:
            last = self.history.last.get(p)
            first = self.history.first.get(p)
            info[p] = {
                "revision": last[0] if last else "",
                "last_modified": last[1] if last else "",
                "first_commit_date": first[1] if first else "",
            }
        return info

    def sitemap(self):
        b = self.read("sitemap.xml") if (self.repo / "sitemap.xml").exists() else None
        return b


def http_get(url, tries=3):
    last = None
    for i in range(tries):
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.status, r.read(), r.headers.get("Content-Type", "")
        except urllib.error.HTTPError as e:
            last = "HTTP %d" % e.code
            if e.code in (403, 404, 410):
                break
        except Exception as e:  # network errors
            last = type(e).__name__ + ": " + str(e)
        time.sleep(1 + i)
    return None, None, last


class LiveSource(Source):
    def __init__(self, site, github, repo_for_history=None):
        super().__init__()
        self.site = site.rstrip("/")
        self.github = github
        self.mode = "live site " + self.site
        self.cache = {}
        self.history = None
        self.repo_for_history = repo_for_history
        self.tree_paths = []

    def fetch(self, path):
        url = self.site + "/" + urllib.parse.quote(path)
        status, body, info = http_get(url)
        if status != 200:
            self.inaccessible.append({"url": url, "path": path, "problem": str(info)})
            return None
        self.cache[path] = body
        return body

    def files(self):
        api = "https://api.github.com/repos/%s/git/trees/HEAD?recursive=1" % self.github
        status, body, info = http_get(api)
        if status != 200:
            self.inaccessible.append({"url": api, "path": "", "problem": "could not list the published files: %s" % info})
            return []
        data = json.loads(body.decode("utf-8"))
        if data.get("truncated"):
            self.inaccessible.append({"url": api, "path": "", "problem": "GitHub tree listing was truncated; the file list may be incomplete"})
        paths = sorted(t["path"] for t in data.get("tree", []) if t.get("type") == "blob")
        self.tree_paths = paths
        # Commit of the published tree, for files with no local history.
        st, cb, _ = http_get("https://api.github.com/repos/%s/commits/HEAD" % self.github)
        if st == 200:
            self.head = json.loads(cb.decode("utf-8")).get("sha", "")
        if self.repo_for_history:
            h = GitHistory(self.repo_for_history)
            local_head = h.head
            if h.available and local_head == self.head:
                self.history = h
            else:
                say("Local git history is at %s, published site is at %s; revisions left as the site commit" %
                    (local_head[:7] or "none", self.head[:7] or "unknown"))
        return [p for p in paths if not excluded(p)]

    def read(self, path):
        if path in self.cache:
            return self.cache[path]
        return self.fetch(path)

    def get_quiet(self, path):
        """Fetch without touching the shared failure list (used from threads)."""
        url = self.site + "/" + urllib.parse.quote(path)
        status, body, info = http_get(url)
        if status != 200:
            return ("fail", {"url": url, "path": path, "problem": str(info)})
        return ("ok", body)

    def git_info(self, paths):
        info = {}
        for p in paths:
            if self.history:
                last = self.history.last.get(p)
                first = self.history.first.get(p)
                info[p] = {"revision": last[0] if last else "",
                           "last_modified": last[1] if last else "",
                           "first_commit_date": first[1] if first else ""}
            else:
                info[p] = {"revision": self.head, "last_modified": "", "first_commit_date": "",
                           "revision_note": "site commit"}
        return info

    def sitemap(self):
        return self.fetch("sitemap.xml")


# ---------------------------------------------------------------- parsing

def parse_front_matter(text):
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end < 0:
        return {}
    fm, key = {}, None
    for line in text[3:end].splitlines():
        if not line.strip():
            continue
        if line.startswith(("-", " ")):
            if key:
                fm.setdefault(key + "_list", []).append(line.strip("- ").strip())
            continue
        k, sep, v = line.partition(":")
        if not sep:
            continue
        key = k.strip()
        v = v.strip()
        if len(v) >= 2 and v[0] == v[-1] and v[0] in "'\"":
            v = v[1:-1]
        fm[key] = v
    return fm


def html_title(text):
    m = re.search(r"<title[^>]*>(.*?)</title>", text, re.S | re.I)
    if not m:
        return ""
    t = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()
    return re.sub(r"\s+", " ", t)


def article_byline(text):
    i = text.find('class="article-author"')
    if i < 0:
        return ""
    seg = text[i:i + 1500]
    j = seg.find("</div>")
    if j > 0:
        seg = seg[:j]
    t = html.unescape(re.sub(r"<[^>]+>", " ", seg))
    t = re.sub(r"\s+", " ", t).strip()
    t = t[len('class="article-author">'):] if t.startswith('class="article-author">') else t
    return t.strip()


def page_byline_sentence(text):
    body = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", text, flags=re.S)
    t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", body)))
    m = re.search(r"\b(By|Curated by|Written by) ([^.]{0,160}?(?:Foundation|Collin2\)|Collins)[^.]{0,40}?)\s*(?:·|\.|$)", t)
    if m:
        return (m.group(1) + " " + m.group(2)).strip()
    return ""


def header_comments(b):
    meta = {}
    try:
        text = b.decode("utf-8")
    except UnicodeDecodeError:
        return meta
    for line in text.splitlines()[:30]:
        s = line.strip()
        if s.startswith("#") or s.startswith("//"):
            s = s.lstrip("#/ ").strip()
            k, sep, v = s.partition(":")
            if sep and len(k) < 30:
                meta.setdefault(k.strip().lower(), v.strip())
        elif s.startswith("---"):
            continue
        elif s and not s.startswith(("/*", "*")):
            break
    return meta


def license_in(b):
    try:
        text = b[:20000].decode("utf-8")
    except UnicodeDecodeError:
        return ""
    found = []
    if re.search(r"\bMIT\b", text) and re.search(r"licen[cs]e", text, re.I):
        found.append("MIT")
    if re.search(r"CC BY 4\.0|Creative Commons Attribution 4\.0", text):
        found.append("CC BY 4.0")
    return "; ".join(found)


def ext_of(path):
    name = path.rsplit("/", 1)[-1]
    return ("." + name.rsplit(".", 1)[-1].lower()) if "." in name else ""


def project_of(path):
    for prefix, name in PROJECTS:
        if path == prefix or path.startswith(prefix):
            return name
    return "richardcollins.org site"


def slug_of_source(path):
    stem = path.rsplit("/", 1)[-1]
    stem = stem[:-3] if stem.endswith(".md") else stem
    return re.sub(r"^\d{4}-\d{2}-\d{2}-", "", stem)


def url_for(site, path):
    if path.endswith("/index.html"):
        return site + "/" + path[: -len("index.html")]
    if path == "index.html":
        return site + "/"
    return site + "/" + path


def status_id(url):
    m = re.search(r"/status/(\d+)", url or "")
    return m.group(1) if m else ""


# ---------------------------------------------------------------- catalogue

class Builder:
    def __init__(self, src, site):
        self.src = src
        self.site = site.rstrip("/")
        self.rows = []
        self.unclassified = []
        self.files = {}      # path -> bytes
        self.text = {}

    def load(self):
        paths = self.src.files()
        say("Listing public files: %d files" % len(paths))
        if isinstance(self.src, LiveSource):
            done = 0
            self.src.quiet_failures = []
            with ThreadPoolExecutor(max_workers=8) as pool:
                for p, (st, b) in zip(paths, pool.map(self.src.get_quiet, paths)):
                    done += 1
                    if done % 200 == 0:
                        say("Fetching files: %d of %d" % (done, len(paths)))
                    if st == "ok":
                        self.files[p] = b
                    else:
                        self.src.quiet_failures.append(b)
            self.src.inaccessible.extend(self.src.quiet_failures)
        else:
            for p in paths:
                b = self.src.read(p)
                if b is not None:
                    self.files[p] = b
        say("Read %d files" % len(self.files))
        self.git = self.src.git_info(list(self.files))

    def g(self, path, key):
        return self.git.get(path, {}).get(key, "")

    def text_of(self, path):
        b = self.files.get(path)
        if b is None:
            return ""
        return b.decode("utf-8", "replace")

    def base_row(self, path, hash_path=None):
        hp = hash_path or path
        b = self.files.get(hp, b"")
        rev = self.g(path, "revision")
        return {
            "revision": rev,
            "last_modified": self.g(path, "last_modified"),
            "sha256": sha256_bytes(b) if hp in self.files else "",
            "sha256_of": hp,
            "bytes": len(b) if hp in self.files else "",
            "project": project_of(path),
            "public_path": path,
        }

    def add(self, row):
        self.rows.append(row)

    def unclassified_row(self, row, reason):
        row["type"] = "unclassified"
        self.unclassified.append({"object_id": row["object_id"], "url": row["url"],
                                  "public_path": row["public_path"], "reason": reason})

    # ---- articles
    def articles(self, consumed):
        srcs = {}
        for p in self.files:
            if p.startswith("content/x-articles/") and p.endswith(".md"):
                srcs[slug_of_source(p)] = p
        pages = {}
        for p in self.files:
            m = re.fullmatch(r"articles/([^/]+)/index\.html", p)
            if m and m.group(1) not in ("richard", "grokbot"):
                pages[m.group(1)] = p
        count = 0
        for slug in sorted(set(srcs) | set(pages)):
            sp, pp = srcs.get(slug), pages.get(slug)
            for x in (sp, pp):
                if x:
                    consumed.add(x)
            page = self.text_of(pp) if pp else ""
            fm = parse_front_matter(self.text_of(sp)) if sp else {}
            main = pp or sp
            row = self.base_row(main, hash_path=pp or sp)
            row.update({
                "object_id": "rco:article:" + slug,
                "url": self.site + "/articles/" + slug + "/",
                "type": "article",
                "canonical_source_path": sp or pp,
                "content_type": "text/html",
                "project": "Articles",
            })
            byline = article_byline(page) if page else ""
            row["title"] = fm.get("title") or html_title(page)
            author = fm.get("author", "")
            row["author_byline"] = byline or author
            roles = []
            if author:
                roles.append("front matter author: " + author)
            if byline:
                roles.append("page byline: " + byline)
            source = fm.get("source", "")
            orig = fm.get("original_url", "")
            sid = status_id(orig)
            if sid:
                row["source"] = "X Article status " + sid
            elif orig:
                row["source"] = (source + " " if source else "") + orig
            elif source:
                row["source"] = source
            elif not sp:
                row["source"] = "HTML-only page, no Markdown source in content/x-articles"
            row["original_url"] = orig
            row["date_published"] = fm.get("published_at_utc") or fm.get("date") or ""
            if not row["date_published"] and page:
                m = re.search(r'<time\s+datetime="([^"]+)"', page)
                row["date_published"] = m.group(1) if m else ""
            if fm.get("date_modified"):
                roles.append("date modified: " + fm["date_modified"])
            if fm.get("license"):
                row["license"] = fm["license"]
            # Roles that the record itself states.
            body = self.text_of(sp) if sp else page
            if source == "gemini-share":
                roles.append("published from a Gemini share")
            if "Richard wrote to Gemini" in body:
                roles.append("contains turns labeled 'Richard wrote to Gemini'")
            if fm.get("format"):
                roles.append("format: " + fm["format"])
            row["roles"] = "; ".join(roles)
            if not pp:
                row["content_type"] = "text/markdown"
                self.src.inaccessible.append({"url": row["url"], "path": "articles/%s/index.html" % slug,
                                              "problem": "Markdown source has no published article page"})
            if sp and pp:
                row["rule"] = "content/x-articles Markdown source and articles/<slug>/ page"
            elif sp:
                row["rule"] = "content/x-articles Markdown source only"
            else:
                row["rule"] = "articles/<slug>/ page without Markdown source (HTML-only article)"
            if not sp and not byline and not author:
                self.unclassified_row(row, "article page with no Markdown source and no byline")
            elif sp and not author:
                self.unclassified_row(row, "Markdown source has no author in its front matter")
            # The author index decides by the page byline as well as the front matter.
            gb = ("grok bot" in author.lower()) or source.lower() == "grokbot-article" or ("grokbot-byline-avatar" in page)
            row["_author_group"] = "Grok Bot" if gb else "Richard Collins"
            row["subtype"] = "article by " + row["_author_group"] + (" (HTML only)" if not sp else "")
            self.add(row)
            count += 1
        # companion files inside article folders
        for p in sorted(self.files):
            m = re.match(r"articles/([^/]+)/(.+)$", p)
            if m and p not in consumed and m.group(1) not in ("richard", "grokbot"):
                consumed.add(p)
                self.companion(p, "rco:article:" + m.group(1))
        say("Articles: %d" % count)

    def companion(self, p, parent):
        row = self.file_row(p)
        row["part_of"] = parent
        if parent.startswith("rco:article:"):
            row["project"] = "Articles"
        self.add(row)

    # ---- other files
    def file_row(self, p):
        e = ext_of(p)
        b = self.files[p]
        row = self.base_row(p)
        row.update({"object_id": "rco:file:" + p, "url": url_for(self.site, p),
                    "canonical_source_path": p, "license": "", "part_of": ""})
        hc = header_comments(b)
        text = self.text_of(p) if e in (".html", ".md", ".txt", ".tsv", ".csv") else ""
        row["title"] = hc.get("title", "")
        if e == ".html":
            row["title"] = html_title(text) or row["title"]
            row["content_type"] = "text/html"
        elif e == ".md":
            fm = parse_front_matter(text)
            row["title"] = fm.get("title") or row["title"]
            row["content_type"] = "text/markdown"
        reason = None
        top = p.split("/")[0]
        if p.startswith("conversations/") and p.endswith("/index.html"):
            row["type"], row["subtype"] = "conversation transcript", "preserved conversation page"
            row["rule"] = "conversations/<name>/index.html"
        elif p.startswith("content/conversations/") and e == ".md":
            row["type"], row["subtype"] = "conversation transcript", "Markdown source of a preserved conversation"
            row["rule"] = "content/conversations/*.md"
        elif p.startswith("threads/") and p.endswith("/index.html"):
            row["type"], row["subtype"] = "conversation transcript", "live conversation thread page"
            row["rule"] = "threads/<name>/index.html"
        elif p == "improvement-node/index.html":
            row["type"], row["subtype"] = "issue record", "issue viewer page"
            row["rule"] = "improvement-node/index.html"
        elif p == "improvement-node/data/issues-registry.tsv":
            row["type"], row["subtype"] = "issue record", "issues registry"
            row["rule"] = "improvement-node/data/issues-registry.tsv"
        elif p.startswith("improvement-node/data/") and e == ".tsv":
            row["type"], row["subtype"] = "dataset", "Improvement Node data table"
            row["rule"] = "improvement-node/data/*.tsv"
        elif p.startswith("reviews/"):
            row["type"], row["subtype"] = "review", "review"
            row["rule"] = "reviews/"
        elif e in PROGRAM_EXT:
            row["type"], row["subtype"] = "tool/program", "program source"
            row["rule"] = "program file extension " + e
        elif e == ".zip" and (p.startswith(("ca/", "cv/", "tools/"))):
            row["type"], row["subtype"] = "tool/program", "program package"
            row["rule"] = "zip package in a tool folder"
        elif e in DATA_EXT:
            row["type"], row["subtype"] = "dataset", "data table" if e != ".json" else "JSON data"
            row["rule"] = "data file extension " + e
        elif e == ".html":
            if p in ("index.html", "articles/index.html", "articles/richard/index.html",
                     "articles/grokbot/index.html", "work/index.html") or p.endswith("/index.html") and p.count("/") == 1:
                row["type"], row["subtype"] = "index page", "index or project page"
                row["rule"] = "top-level folder index.html or site index"
            elif p == "catalogue/index.html":
                row["type"] = "index page"
            else:
                row["type"], row["subtype"] = "other", "HTML page"
                row["rule"] = "HTML page"
                if p.startswith("drafts/"):
                    row["subtype"] = "draft page"
                elif p.startswith("topics/"):
                    row["subtype"] = "topic page"
                elif p.startswith("tools/"):
                    row["subtype"] = "tool page"
                elif p.startswith(("ca/", "cv/", "surveys/", "ai-conversations/")):
                    row["subtype"] = "project page"
        elif e in IMAGE_EXT:
            row["type"], row["subtype"] = "other", "image"
            row["rule"] = "image extension " + e
        elif e in MEDIA_EXT:
            row["type"], row["subtype"] = "other", "audio or video"
            row["rule"] = "media extension " + e
        elif e in FONT_EXT or "/katex/" in p:
            row["type"], row["subtype"] = "other", "font or rendering asset"
            row["rule"] = "font or rendering asset"
        elif e == ".css":
            row["type"], row["subtype"] = "other", "stylesheet"
            row["rule"] = "stylesheet"
        elif (e == ".txt" or e == "") and re.match(r"\s*(//|/\*|#!)", b[:200].decode("utf-8", "replace")) and re.search(r"\.(js|py)\b", b[:400].decode("utf-8", "replace")):
            row["type"], row["subtype"] = "tool/program", "program source (short download address)"
            row["rule"] = "text file whose first lines are program comments naming a .js or .py program"
        elif e in (".md", ".txt") or p.endswith(("LICENSE", "LICENSE-DOCS", "SHA256SUMS")):
            row["type"], row["subtype"] = "other", "documentation or notes"
            row["rule"] = "text documentation"
            if p.endswith(("LICENSE", "LICENSE-DOCS")):
                row["subtype"] = "license text"
            if p.endswith("SHA256SUMS"):
                row["subtype"] = "checksum list"
        elif p in ("sitemap.xml", "robots.txt", "CNAME", ".nojekyll", ".gitignore") or p.startswith(".github/"):
            row["type"], row["subtype"] = "other", "site or repository control file"
            row["rule"] = "site control file"
        else:
            row["type"], row["subtype"] = "unclassified", ""
            row["rule"] = "no rule"
            reason = "no classification rule for this file"
        if e in (".py", ".js", ".mjs", ".txt", ".md") or p.endswith("LICENSE"):
            lic = license_in(b)
            if lic:
                row["license"] = lic
        if hc.get("license"):
            row["license"] = hc["license"]
        if e in (".html", ".md"):
            fm = parse_front_matter(text) if e == ".md" else {}
            if fm.get("author"):
                row["author_byline"] = fm["author"]
                row["roles"] = "front matter author: " + fm["author"]
                if fm.get("date"):
                    row["date_published"] = fm["date"]
            elif row["type"] == "index page" and p in ("articles/index.html", "articles/richard/index.html", "articles/grokbot/index.html", "index.html", "work/index.html"):
                bl = ""
            else:
                bl = article_byline(text) if e == ".html" else ""
                bl = bl or (page_byline_sentence(text) if e == ".html" else "")
                if not bl and row["type"] == "conversation transcript":
                    m = re.search(r"Participants\s*</dt>\s*<dd[^>]*>(.*?)</dd>", text, re.S)
                    if m:
                        bl = "Participants: " + re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", m.group(1)))).strip()
                        row["_roles_label"] = "page record"
                if bl:
                    row["author_byline"] = bl
                    row["roles"] = row.pop("_roles_label", "page byline") + ": " + bl
            if not row.get("date_published") and row["type"] != "index page":
                m = re.search(r'<time\s+datetime="([^"]+)"', text)
                if m:
                    row["date_published"] = m.group(1)
            if e == ".html":
                m = re.search(r"(https://(?:chatgpt\.com/share|share\.google|gemini\.google\.com/share|grok\.com/share|x\.com)/[^\s\"'<]+)", text)
                if m and row["type"] == "conversation transcript":
                    row["original_url"] = m.group(1)
                    row["source"] = m.group(1)
        if not row.get("date_published"):
            row["date_published"] = ""
        if reason:
            self.unclassified.append({"object_id": row["object_id"], "url": row["url"],
                                      "public_path": p, "reason": reason})
        return row

    def build(self):
        consumed = set()
        self.articles(consumed)
        # Markdown sources of conversations, drafts and topics: attach to their page
        for p in sorted(self.files):
            if p in consumed:
                continue
            m = re.fullmatch(r"content/(conversations|drafts|topics)/(.+)\.md", p)
            if m:
                slug = slug_of_source(p)
                page = "%s/%s/index.html" % (m.group(1), slug)
                consumed.add(p)
                row = self.file_row(p)
                if page in self.files:
                    row["part_of"] = "rco:file:" + page
                    consumed.add(page)
                    prow = self.file_row(page)
                    prow["canonical_source_path"] = p
                    if not prow.get("date_published") and row.get("date_published"):
                        prow["date_published"] = row["date_published"]
                    if not prow.get("author_byline") and row.get("author_byline"):
                        prow["author_byline"] = row["author_byline"]
                        prow["roles"] = row.get("roles", "")
                    self.add(prow)
                self.add(row)
        for p in sorted(self.files):
            if p in consumed:
                continue
            consumed.add(p)
            m = re.match(r"(conversations|threads)/([^/]+)/(.+)$", p)
            if m and not p.endswith("/index.html"):
                self.companion(p, "rco:file:%s/%s/index.html" % (m.group(1), m.group(2)))
                continue
            self.add(self.file_row(p))
        for r in self.rows:
            r.setdefault("part_of", "")
            if not r.get("content_type"):
                r["content_type"] = CONTENT_TYPES.get(ext_of(r["public_path"]), "")
        self.rows.sort(key=lambda r: (r["type"], r["object_id"]))
        ids = [r["object_id"] for r in self.rows]
        assert len(ids) == len(set(ids)), "duplicate object ids"


CONTENT_TYPES = {
    ".html": "text/html", ".md": "text/markdown", ".txt": "text/plain",
    ".tsv": "text/tab-separated-values", ".csv": "text/csv", ".json": "application/json",
    ".py": "text/x-python", ".js": "text/javascript", ".mjs": "text/javascript",
    ".css": "text/css", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
    ".webp": "image/webp", ".svg": "image/svg+xml", ".gif": "image/gif", ".mp4": "video/mp4",
    ".wav": "audio/wav", ".zip": "application/zip", ".xml": "application/xml",
    ".woff2": "font/woff2", ".woff": "font/woff",
}


# ---------------------------------------------------------------- reconcile

def reconcile(b, sitemap_bytes):
    rows = []
    arts = [r for r in b.rows if r["type"] == "article"]
    gb = sum(1 for r in arts if r.get("_author_group") == "Grok Bot")
    rc = len(arts) - gb
    md = sum(1 for p in b.files if p.startswith("content/x-articles/") and p.endswith(".md"))
    html_only = sum(1 for r in arts if "HTML only" in r.get("subtype", ""))
    rows.append({"check": "articles in catalogue = Markdown sources + HTML-only pages",
                 "expected": md + html_only, "found": len(arts),
                 "result": "match" if md + html_only == len(arts) else "MISMATCH",
                 "details": "%d Markdown sources in content/x-articles, %d HTML-only article pages" % (md, html_only)})
    for page, label in (("articles/index.html", "all articles index"),
                        ("articles/richard/index.html", "Richard author index"),
                        ("articles/grokbot/index.html", "Grok Bot author index"),
                        ("index.html", "home page")):
        t = b.text_of(page)
        if not t:
            rows.append({"check": label, "expected": "", "found": "", "result": "not available", "details": page})
            continue
        counts = [int(x) for x in re.findall(r'author-count">(\d+) articles?<', t)]
        links = set(re.findall(r'href="/articles/([^"/#]+)/"', t)) - {"richard", "grokbot"}
        if page == "articles/richard/index.html":
            exp, found = rc, counts[0] if counts else len(links)
        elif page == "articles/grokbot/index.html":
            exp, found = gb, counts[0] if counts else len(links)
        else:
            exp, found = len(arts), sum(counts[:2]) if len(counts) >= 2 else len(links)
        detail = "%s shows author counts %s and links %d article pages" % (page, counts[:2], len(links))
        if page in ("articles/richard/index.html", "articles/grokbot/index.html", "articles/index.html"):
            cat_links = set(r["url"].rstrip("/").rsplit("/", 1)[-1] for r in arts)
            missing = sorted(links - cat_links)
            extra = sorted(cat_links - links) if page == "articles/index.html" else []
            if missing:
                detail += "; linked but not in catalogue: " + ", ".join(missing)
            if extra:
                detail += "; in catalogue but not linked: " + ", ".join(extra)
        rows.append({"check": "%s article count" % label, "expected": exp, "found": found,
                     "result": "match" if exp == found else "MISMATCH", "details": detail})
    rows.append({"check": "articles by Richard Collins (catalogue, by front matter and page byline)",
                 "expected": "", "found": rc, "result": "count", "details": ""})
    rows.append({"check": "articles by Grok Bot (catalogue, by front matter and page byline)",
                 "expected": "", "found": gb, "result": "count", "details": ""})
    fm_gb = 0
    for p in b.files:
        if p.startswith("content/x-articles/") and p.endswith(".md"):
            if parse_front_matter(b.text_of(p)).get("author", "").strip() == "Grok Bot":
                fm_gb += 1
    rows.append({"check": "Grok Bot articles by front matter author only",
                 "expected": gb, "found": fm_gb,
                 "result": "match" if gb == fm_gb else "DIFFERS",
                 "details": "Grok Bot articles counted by the author index rule (front matter author or source, or a Grok Bot byline on the page, including HTML-only pages) compared with front matter author 'Grok Bot' alone"})
    if sitemap_bytes:
        locs = re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", sitemap_bytes.decode("utf-8", "replace"))
        sm_art = set()
        sm_other = set()
        for u in locs:
            path = urllib.parse.urlparse(u).path
            m = re.fullmatch(r"/articles/([^/]+)/", path)
            if m and m.group(1) not in ("richard", "grokbot"):
                sm_art.add(m.group(1))
            else:
                sm_other.add(path)
        cat_art = set(r["url"].rstrip("/").rsplit("/", 1)[-1] for r in arts)
        rows.append({"check": "sitemap article pages = catalogue articles", "expected": len(cat_art),
                     "found": len(sm_art), "result": "match" if cat_art == sm_art else "MISMATCH",
                     "details": "; ".join(filter(None, [
                         "in sitemap only: " + ", ".join(sorted(sm_art - cat_art)) if sm_art - cat_art else "",
                         "in catalogue only: " + ", ".join(sorted(cat_art - sm_art)) if cat_art - sm_art else ""]))})
        pages = set()
        for p in b.files:
            if p.endswith(".html") and not p.startswith(("content/", "scripts/")) and not p.split("/")[0].startswith("."):
                pages.add(urllib.parse.urlparse(url_for(b.site, p)).path)
        rows.append({"check": "sitemap pages = HTML pages in the site", "expected": len(pages),
                     "found": len(locs), "result": "match" if pages == set(urllib.parse.urlparse(u).path for u in locs) else "MISMATCH",
                     "details": "; ".join(filter(None, [
                         "in sitemap only: " + ", ".join(sorted(set(urllib.parse.urlparse(u).path for u in locs) - pages)) if set(urllib.parse.urlparse(u).path for u in locs) - pages else "",
                         "not in sitemap: " + ", ".join(sorted(pages - set(urllib.parse.urlparse(u).path for u in locs))) if pages - set(urllib.parse.urlparse(u).path for u in locs) else ""]))
                     + "; sitemap lists %d pages, %d of them articles" % (len(locs), len(sm_art))})
    else:
        rows.append({"check": "sitemap", "expected": "", "found": "", "result": "not available", "details": "sitemap.xml could not be read"})
    return rows


# ---------------------------------------------------------------- changes

COMPARE_FIELDS = ["url", "type", "subtype", "title", "author_byline", "roles", "source", "original_url",
                  "date_published", "project", "canonical_source_path", "license", "sha256", "part_of"]


def compare(prev_rows, rows):
    prev = {r["object_id"]: r for r in prev_rows}
    cur = {r["object_id"]: r for r in rows}
    out = []
    changed = set()
    for oid in sorted(set(cur) - set(prev)):
        out.append({"change": "added", "object_id": oid, "url": cur[oid]["url"], "type": cur[oid]["type"]})
        changed.add(oid)
    for oid in sorted(set(prev) - set(cur)):
        out.append({"change": "removed", "object_id": oid, "url": prev[oid].get("url", ""), "type": prev[oid].get("type", "")})
        changed.add(oid)
    for oid in sorted(set(prev) & set(cur)):
        for f in COMPARE_FIELDS:
            a, c = prev[oid].get(f, ""), cur[oid].get(f, "")
            if a != c:
                out.append({"change": "modified", "object_id": oid, "url": cur[oid]["url"], "type": cur[oid]["type"],
                            "field": f, "previous_value": a, "current_value": c})
                changed.add(oid)
    return out, len(changed)


# ---------------------------------------------------------------- change log and Atom feed

LOG_COLUMNS = ["run", "run_time", "change", "object_id", "url", "type", "title", "author_byline",
               "date_published", "last_modified", "fields_changed", "details"]
FEED_MAX_ENTRIES = 500


def object_changes(changes, prev_rows, rows):
    """One record per changed object, from the field-level change rows."""
    prev = {r["object_id"]: r for r in (prev_rows or [])}
    cur = {r["object_id"]: r for r in rows}
    order, recs = [], {}
    for c in changes:
        oid = c["object_id"]
        if oid not in recs:
            src = cur.get(oid) or prev.get(oid) or {}
            recs[oid] = {"change": c["change"], "object_id": oid, "url": c.get("url", ""),
                         "type": c.get("type", ""), "title": src.get("title", ""),
                         "author_byline": src.get("author_byline", ""),
                         "date_published": src.get("date_published", ""),
                         "last_modified": src.get("last_modified", ""),
                         "fields_changed": [], "details": []}
            order.append(oid)
        if c["change"] == "modified":
            recs[oid]["fields_changed"].append(c["field"])
            if c["field"] != "sha256":
                recs[oid]["details"].append("%s: '%s' -> '%s'" % (c["field"], c["previous_value"][:200], c["current_value"][:200]))
            else:
                recs[oid]["details"].append("sha256: %s -> %s" % (c["previous_value"][:12], c["current_value"][:12]))
    out = []
    for oid in order:
        r = recs[oid]
        r["fields_changed"] = ", ".join(r["fields_changed"])
        r["details"] = "; ".join(r["details"])
        out.append(r)
    return out


def read_log(path):
    if not path.exists():
        return []
    return read_tsv(path)[2]


def atom_time(t):
    try:
        d = dt.datetime.fromisoformat(t)
        if d.tzinfo is None:
            d = d.replace(tzinfo=dt.timezone.utc)
        return d.isoformat()
    except ValueError:
        return t


def write_feed(path, site, log, updated_iso, catalogue_url):
    site = site.rstrip("/")
    lines = ['<?xml version="1.0" encoding="utf-8"?>',
             '<feed xmlns="http://www.w3.org/2005/Atom">',
             '  <title>Changes on %s</title>' % xml_escape(site.split("//", 1)[-1]),
             '  <subtitle>Objects added, changed or removed on the site, as found by the catalogue program</subtitle>',
             '  <link rel="self" type="application/atom+xml" href=%s/>' % xml_attr(site + "/catalogue/changes.xml"),
             '  <link rel="alternate" type="text/html" href=%s/>' % xml_attr(site + "/catalogue/"),
             '  <id>%s</id>' % xml_escape(site + "/catalogue/changes.xml"),
             '  <updated>%s</updated>' % xml_escape(updated_iso),
             '  <author><name>richardcollins.org catalogue program</name></author>',
             '  <generator version="%s">build_catalogue.py</generator>' % VERSION,
             '  <rights>CC BY 4.0</rights>']
    entries = list(reversed(log))[:FEED_MAX_ENTRIES]
    if not entries:
        entries = [{"run": "none", "run_time": updated_iso, "change": "none", "object_id": "",
                    "url": catalogue_url, "type": "", "title": "", "author_byline": "", "fields_changed": "", "details": ""}]
    for e in entries:
        change = e["change"]
        if change == "baseline":
            title = e.get("title") or "Catalogue baseline"
            summary = e.get("details") or "The change log starts here."
        elif change == "none":
            title = "No changes recorded yet"
            summary = "The catalogue has been built, and no later run has found an added, changed or removed object."
        else:
            word = {"added": "Added", "removed": "Removed", "modified": "Changed"}.get(change, change)
            name = e.get("title") or urllib.parse.unquote(e.get("url", "").rstrip("/").rsplit("/", 1)[-1]) or e["object_id"]
            title = "%s: %s" % (word, name)
            summary = "%s object %s (%s)." % (word, e["object_id"], e.get("type") or "type not stated")
            if e.get("author_byline"):
                summary += " Byline: %s." % e["author_byline"]
            if e.get("fields_changed"):
                summary += " Fields changed: %s." % e["fields_changed"]
            if e.get("details"):
                summary += " " + e["details"]
        eid = "tag:%s,2027:catalogue/%s/%s/%s" % (site.split("//", 1)[-1], e["run"], change, e.get("object_id") or "none")
        lines.append("  <entry>")
        lines.append("    <title>%s</title>" % xml_escape(title))
        lines.append("    <link rel=\"alternate\" href=%s/>" % xml_attr(e.get("url") or catalogue_url))
        lines.append("    <id>%s</id>" % xml_escape(eid))
        lines.append("    <updated>%s</updated>" % xml_escape(atom_time(e["run_time"])))
        if e.get("author_byline"):
            lines.append("    <author><name>%s</name></author>" % xml_escape(e["author_byline"]))
        lines.append("    <category term=%s label=%s/>" % (xml_attr(change), xml_attr({"added": "new", "modified": "changed", "removed": "removed"}.get(change, change))))
        if e.get("type"):
            lines.append("    <category term=%s scheme=%s/>" % (xml_attr(e["type"]), xml_attr(site + "/catalogue/#type")))
        lines.append("    <summary>%s</summary>" % xml_escape(summary))
        lines.append("  </entry>")
    lines.append("</feed>")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    ET.parse(path)  # raises if the feed is not well-formed XML


# ---------------------------------------------------------------- main

def find_repo():
    here = Path(__file__).resolve().parent
    for cand in [here] + list(here.parents) + [Path.cwd()]:
        if (cand / "content" / "x-articles").is_dir() or (cand / "sitemap.xml").exists():
            return cand
    return Path.cwd()


def main():
    ap = argparse.ArgumentParser(description="Build the catalogue of public objects on a website.")
    ap.add_argument("--repo", help="local site repository (default: the repository holding this script)")
    ap.add_argument("--live", nargs="?", const=DEFAULT_SITE, help="read the published site at this address")
    ap.add_argument("--github", default=DEFAULT_GITHUB, help="GitHub owner/repository that publishes the live site")
    ap.add_argument("--site", default=DEFAULT_SITE, help="site address used in the url column")
    ap.add_argument("--out", help="output folder (default: catalogue/ in the repository)")
    ap.add_argument("--date", help="date stamp YYYY-MM-DD (default: today)")
    args = ap.parse_args()

    repo = Path(args.repo).resolve() if args.repo else find_repo()
    out = Path(args.out).resolve() if args.out else repo / "catalogue"
    try:
        from zoneinfo import ZoneInfo
        now = dt.datetime.now(ZoneInfo("America/Chicago"))
    except Exception:
        now = dt.datetime.now().astimezone()
    date = args.date or now.strftime("%Y-%m-%d")
    stamp = now.strftime("%Y-%m-%d %H:%M %Z")

    if args.live:
        say("Catalogue %s: reading the live site %s" % (VERSION, args.live))
        src = LiveSource(args.live, args.github, repo_for_history=repo if (repo / ".git").exists() else None)
        site = args.live
    else:
        say("Catalogue %s: reading the local repository" % VERSION)
        src = RepoSource(repo)
        site = args.site
    src.site = site.rstrip("/")
    b = Builder(src, site)
    b.load()
    sitemap_bytes = src.sitemap()
    say("Classifying objects by front matter, paths and file types")
    b.build()

    out.mkdir(parents=True, exist_ok=True)
    latest = out / "latest.tsv"
    prev_rows, prev_meta, prev_label = None, {}, ""
    if latest.exists():
        prev_meta, _, prev_rows = read_tsv(latest)
        prev_label = prev_meta.get("date", "")
        if prev_label == date:
            prev_label = date + "-" + prev_meta.get("run_time", "").replace(":", "")
    elif list(out.glob("catalogue_*.tsv")):
        p = sorted(out.glob("catalogue_*.tsv"))[-1]
        prev_meta, _, prev_rows = read_tsv(p)
        prev_label = prev_meta.get("date", p.stem.replace("catalogue_", ""))

    recon = reconcile(b, sitemap_bytes)
    if prev_rows is None:
        changes, n_changed = [], 0
        changes_name = "changes_since_none.tsv"
    else:
        changes, n_changed = compare(prev_rows, b.rows)
        changes_name = "changes_since_%s.tsv" % prev_label

    types = {}
    for r in b.rows:
        types[r["type"]] = types.get(r["type"], 0) + 1
    inaccessible = src.inaccessible
    mism = [r for r in recon if r["result"] in ("MISMATCH", "DIFFERS")]

    common = [
        "format: TIF-Site-Catalogue-v1 (tab-separated, UTF-8, # header lines)",
        "program: build_catalogue.py version %s (MIT license)" % VERSION,
        "site: %s" % site.rstrip("/"),
        "read_from: %s" % src.mode,
        "site_commit: %s" % (src.head or "unknown"),
        "date: %s" % date,
        "run_time: %s" % now.strftime("%H%M"),
        "made: %s" % stamp,
    ]
    cat_header = common + [
        "objects: %d" % len(b.rows),
        "objects_by_type: " + ", ".join("%s %d" % (k, types[k]) for k in sorted(types)),
        "unclassified: %d" % len(b.unclassified),
        "inaccessible: %d" % len(inaccessible),
        "changed_since_previous: %d" % n_changed,
        "previous_run: %s" % (prev_label or "none"),
        "reconciliation: " + ("all checks match" if not mism else "%d check(s) differ, see reconciliation_%s.tsv" % (len(mism), date)),
        "columns: " + ", ".join(COLUMNS),
        "escaping: tab, newline and backslash inside a value are written \\t, \\n, \\r and \\\\",
        "license: CC BY 4.0",
    ]
    cat_path = out / ("catalogue_%s.tsv" % date)
    write_tsv(cat_path, cat_header, COLUMNS, b.rows)
    shutil.copyfile(cat_path, latest)
    write_tsv(out / changes_name,
              common + ["previous_run: %s" % (prev_label or "none"),
                        "changed_objects: %d" % n_changed,
                        "note: " + ("first run, no previous catalogue to compare" if prev_rows is None
                                    else "compared with the previous latest.tsv; revision and last_modified alone are not counted as changes")],
              CHANGE_COLUMNS, changes)
    # Change log and Atom feed.
    log_path = out / "changes_log.tsv"
    log = read_log(log_path)
    if not log_path.exists():
        base_meta = prev_meta if prev_rows is not None else {}
        log.append({"run": "baseline", "run_time": now.isoformat(timespec="seconds"), "change": "baseline",
                    "object_id": "rco:catalogue", "url": site.rstrip("/") + "/catalogue/latest.tsv",
                    "type": "dataset", "title": "Catalogue baseline: %s objects" % (base_meta.get("objects") or len(b.rows)),
                    "author_byline": "", "date_published": base_meta.get("date", date), "last_modified": "",
                    "fields_changed": "",
                    "details": "The change log starts here, from the catalogue of %s. Changes found by later runs follow." % (base_meta.get("made") or "this run")})
    run_id = date + "-" + now.strftime("%H%M%S")
    if prev_rows is not None and n_changed:
        for r in object_changes(changes, prev_rows, b.rows):
            r["run"] = run_id
            r["run_time"] = now.isoformat(timespec="seconds")
            log.append(r)
    write_tsv(log_path, common + ["changes_logged: %d" % len(log),
                                  "note: one row per changed object per run, oldest first; the Atom feed changes.xml is made from this log"],
              LOG_COLUMNS, log)
    feed_path = out / "changes.xml"
    write_feed(feed_path, site, log, now.isoformat(timespec="seconds"), site.rstrip("/") + "/catalogue/latest.tsv")
    say("Atom feed: %d logged changes, feed checked as well-formed XML" % len(log))

    write_tsv(out / ("unclassified_%s.tsv" % date),
              common + ["unclassified: %d" % len(b.unclassified),
                        "note: objects that no rule could classify; they are also in the catalogue with type unclassified"],
              UNCLASSIFIED_COLUMNS, b.unclassified)
    write_tsv(out / ("inaccessible_%s.tsv" % date),
              common + ["inaccessible: %d" % len(inaccessible),
                        "note: files or pages that could not be read or listed on this run"],
              INACCESSIBLE_COLUMNS, inaccessible)
    write_tsv(out / ("reconciliation_%s.tsv" % date),
              common + ["note: catalogue counts checked against the article indexes, the home page and sitemap.xml"],
              RECONCILE_COLUMNS, recon)

    for name in [cat_path.name, "latest.tsv", changes_name, "changes_log.tsv", "changes.xml", "unclassified_%s.tsv" % date,
                 "inaccessible_%s.tsv" % date, "reconciliation_%s.tsv" % date]:
        say(str(Path(out.name) / name) if not args.out else str(out / name))
    say("Done: %d objects, %d unclassified, %d inaccessible, %d changed" %
        (len(b.rows), len(b.unclassified), len(inaccessible), n_changed))
    return 0


if __name__ == "__main__":
    sys.exit(main())
