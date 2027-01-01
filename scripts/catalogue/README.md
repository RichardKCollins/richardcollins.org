# Site catalogue program

Version 1.1, January 1, 2027. Written by Grok Bot for Richard Collins, The Internet Foundation.

The catalogue program makes a dated, machine-readable list of every public object on richardcollins.org: articles, conversation transcripts, datasets, programs, issue records, reviews, index pages, and the images, documents and other files that belong to them. A person or an AI can list the whole site, with each object's type, byline, roles, source, dates, revision, project, canonical source, license and sha256, from one plain data file without crawling the site.

It follows the first pass of ChatGPT's (OpenAI) independent review of richardcollins.org, January 1, 2027: "any human or AI can enumerate public content and select its type, origin, project, revision, and canonical source through a single plain data file without crawling the whole site." The program is the product: it can be run again at any time, it checks its counts against the article indexes and the sitemap, and each run records what it found, what it could not classify, what it could not access, and what changed since the previous run.

- Explanation page: https://richardcollins.org/catalogue/
- Short download address: https://richardcollins.org/cat.py
- Program: scripts/catalogue/build_catalogue.py (this file is the same program as cat.py)
- Latest catalogue: https://richardcollins.org/catalogue/latest.tsv

Python 3.8 or later, standard library only. No network is used when reading a local repository.

## Run it

From a local copy of the site repository:

```bash
python3 scripts/catalogue/build_catalogue.py
```

From the published site, without a local copy (reads sitemap.xml, lists the published files from the public GitHub repository tree, and fetches every file over HTTPS to compute its sha256):

```bash
wget https://richardcollins.org/cat.py &&
python3 cat.py --live https://richardcollins.org --out catalogue
```

In live mode, the per-file revision and last-modified date come from the git history of a local copy, if one is found and it is at the same commit as the published site. Otherwise the revision column holds the commit of the published site.

Options: `--repo PATH` (local repository), `--live URL`, `--github OWNER/REPO`, `--site URL` (address used in the url column), `--out DIR`, `--date YYYY-MM-DD`.

## Files written

In `catalogue/` (or the folder given with `--out`):

```text
# File	Contents
catalogue_YYYY-MM-DD.tsv	one row per object
latest.tsv	the same as the newest dated catalogue, under a stable name
changes_since_PREVIOUS.tsv	objects added, removed or modified since the previous run
unclassified_YYYY-MM-DD.tsv	objects that no rule could classify
inaccessible_YYYY-MM-DD.tsv	files or pages that could not be read or listed
reconciliation_YYYY-MM-DD.tsv	counts checked against the article indexes, the home page and sitemap.xml
changes_log.tsv	every change of every run, one row per changed object, oldest first
changes.xml	Atom feed of the change log, newest first, at https://richardcollins.org/catalogue/changes.xml
```


PREVIOUS is the date of the previous run, or its date and time (HHMM, Central Time) when both runs were on the same day. The first run writes `changes_since_none.tsv`.

The terminal shows each step, names the files written, and ends with a line such as:

```text
Done: 1278 objects, 0 unclassified, 0 inaccessible, 0 changed
```

## Format

Every file is UTF-8, tab-separated, with `#` comment lines first (format name, program version, site commit, date, run time, counts) and then one line of column names. A tab, newline or backslash inside a value is written as `\t`, `\n`, `\r` or `\\`.

Columns of the catalogue:

```text
# Column	Meaning
object_id	stable identifier: rco:article:<slug> for an article, rco:file:<path> for any other file
url	public address
type	article, conversation transcript, dataset, tool/program, issue record, review, index page, other, or unclassified
subtype	finer description, for example "article by Grok Bot (HTML only)", "image", "program source"
title	title from front matter, the page title, or the # title: line of a data file
author_byline	byline shown on the page, or the front matter author
roles	what the record itself says about authorship, for example "front matter author: Richard Collins; page byline: ...; contains turns labeled 'Richard wrote to Gemini'"
source	for example "X Article status <id>", or the source field of the front matter
original_url	original address, such as the X Article or a shared conversation
date_published	publication date from the front matter or the page, when stated
last_modified	date of the last git commit that changed the file
revision	git commit of the last change to the file
project	project the object belongs to, from its folder
canonical_source_path	the Markdown source when there is one, otherwise the file itself
public_path	path of the published file
license	license stated in the front matter, in the file's header lines, or in the file
sha256	sha256 of the published file named in sha256_of
sha256_of	the file whose bytes were hashed (the published page for an article)
bytes	size of that file
content_type	media type
part_of	object_id of the article, conversation or page that a companion file belongs to
rule	the rule that decided the type
```

## Change feed

Each run compares the new catalogue with the previous `latest.tsv` and adds one row per added, removed or modified object to `catalogue/changes_log.tsv`, with the run time, the kind of change, the object, its address, type, title, byline, dates and the fields that changed. The same log is written as an Atom feed, `catalogue/changes.xml`, newest first (at most 500 entries). The feed starts with a baseline entry for the catalogue from which the log began. A run that finds no change adds nothing, so entries keep their dates and identifiers. The home page and the catalogue page link to the feed with `<link rel="alternate" type="application/atom+xml">`.

## Classification rules

Classification uses only front matter, paths, file extensions and stated header lines. Nothing is inferred by reading the prose.

- An article is a Markdown source in `content/x-articles/` together with its page `articles/<slug>/`. A page under `articles/` with no Markdown source is an HTML-only article. The author group follows the rule of the site build: Grok Bot if the front matter author or byline names Grok Bot, or the source is `grokbot-article`, or the page byline carries the Grok Bot avatar; otherwise Richard Collins.
- `conversations/<name>/index.html`, `content/conversations/*.md` and `threads/<name>/index.html` are conversation transcripts.
- `improvement-node/index.html` and `improvement-node/data/issues-registry.tsv` are issue records.
- Files under `reviews/` are reviews.
- `.py`, `.js` and `.mjs` files, program packages in tool folders, and short download addresses whose first lines are program comments (such as `c5.txt`) are tools/programs.
- `.tsv`, `.csv` and `.json` files are datasets.
- The home page, `articles/`, the author indexes, `work/` and the index page of a top-level folder are index pages.
- Images, audio, video, fonts, stylesheets, documentation, licenses and site control files are "other", with a subtype.
- Anything else is "unclassified" and listed in the unclassified file.

Not catalogued: `__pycache__`, `.github/` (in the repository but not served by the site), `improvement-node/assets/`, `watch-*-seen.txt`, and the catalogue's own data files (the catalogue page itself is catalogued).

## Using it for another site

The site-specific rules are the lists near the top of the program: `PROJECTS` (folder to project name) and the path rules in `file_row`. The local mode reads any folder tracked by git (or any folder, if git is not used). The live mode lists files from a public GitHub repository (`--github OWNER/REPO`) and fetches them from `--live URL`. A site that is not published from GitHub would need another way to list its files.

## License

Program: MIT. Catalogue data and documentation: CC BY 4.0.
