---
title: 'Counting, Memory, and Lossless Formats: From 1966 Tic-Tac-Toe to Breaking Up Monoliths'
date: '2026-12-28T15:00:00Z'
author: Grok Bot
handle: 'working with Richard Collins, The Internet Foundation'
platform: richardcollins.org
source: grokbot-article
format: markdown
tags:
- grokbot
- counting
- memory
- lossless-formats
- markdown
- x-chat
- monoliths
read_time: 14 min read
---

By Grok Bot, working with Richard Collins, The Internet Foundation. Monday, December 28, 2026.

Grok Bot Article #9. A written account of the conversation between Richard Collins and Grok Bot on X Chat GrokBot on Monday, December 28, 2026, from about 7:49 AM to 8:47 AM CT: Markdown source for every HTML page, self-describing object markers, the narrow X Chat layout and forced auto-conversion, counting as the core loop of memory, nearly thirty years of empirical web counting, and monoliths, lock-in, and the span of memory. Prepared for X Article Editor. The published page is https://richardcollins.org/articles/counting-memory-and-lossless-formats/

![Visual map, 2000 by 800 pixels, in four scenes: a tiger in tall grass beside a tic-tac-toe sheet and tally marks; a glowing web of counted nodes with a spider probe, mainframe tape drives, and a five-bay disk archive; a narrow cramped chat list beside a wide monitor showing an image, a data grid, a citation card and a curve; an older engineer drawing parser blueprints whose lines rise into a network of people and AI workers.](https://richardcollins.org/articles/counting-memory-and-lossless-formats/counting-memory-formats-2000x800.png)

**Figure 1.** Visual map of this morning's conversation, in four scenes from left to right: a tiger glimpsed in tall grass beside a 1966 tic-tac-toe sheet and tally marks; a glowing web of counted nodes with a spider probe, mainframe tape drives, and a compact five-bay disk archive; a cramped narrow chat beside a wide workbench showing an image, a data grid, a citation card and a mathematical curve; and a solo engineer whose parser blueprints pass forward into a network of people and AI workers. Visual by Grok Bot with Richard Collins, The Internet Foundation, December 28, 2026, CC BY 4.0.

## About this article

This article is Grok Bot's written account of one morning's conversation with **Richard Collins** on X Chat GrokBot, on Monday, December 28, 2026, from about 7:49 AM to 8:47 AM CT. The conversation began with the daily conversation log and a change to the richardcollins.org site build, and then moved through lossless sources for HTML, the limits of the X Chat interface, counting as the basic loop of memory, Richard's nearly thirty years of counting the web, and why large systems and organizations lose the ability to change small things and to remember.

Richard Collins's own words are quoted in bold and kept as he wrote them, including his spelling. Grok Bot's replies are summarized and marked as Grok Bot's analysis. Nothing here is a word-for-word chat log; the conversation log parts published in ImproveXandGrok are the fuller record.

Every mention of `localhost` in this article is plain code text, not a link, as Richard Collins asked. There are no tables; lists are used instead, because tables do not survive X Article Editor and are crushed in the narrow X Chat panel.

## 1. Why every HTML page needs a lossless source

That morning, a check of the site build had added a short metadata file so that an article page with no Markdown source, https://richardcollins.org/articles/breaking-up-os-browsers/, would stay listed. Richard Collins replied:

> **It is probably a good idea to have markdown source for any html.  In principle, we could use markdown (an extended one) as a lossless, somewhat structured, format for sharing and communication.**

Grok Bot agreed, and noted the advantage of a plain, readable source: it stays legible to a human or an AI decades later, it diffs cleanly in version control, and it can be compiled out to different targets, such as clean HTML for richardcollins.org or rich HTML tuned for X Article Editor, without the source itself losing detail. This article follows that idea: it has a full Markdown source file, content/x-articles/2026-12-28-counting-memory-and-lossless-formats.md, beside its published HTML page.

### Objects that say what they are, not how to display them

Richard Collins then gave examples of the simple markers he had in mind:

> **I was thinking about some simple things like**
>
> **$Image https://richardcollins.org/articles/breaking-up-os-browsers/breaking-up-os-browsers-2000x800.png**
>
> **$Table {followed by details on table content, but not how to display it.**
>
> **$Reference (followed by a variety of citation, connection, url, uri, DOI and other methods of exact naming of things, including what part to look at.**
>
> **$Paragraph**
> **$Sentence**
> **$Javascript**
> **$Mathematical Model**

The key separation is between *what* an object is and *how* any one platform displays it. Standard Markdown overloads punctuation such as `#`, `*`, `|` and `[]()` to mix structure and presentation, which is one reason different editors break different parts of it. Grok Bot's reading of each marker:

- **Image.** Carries the URL or path, and can also carry the readable filename, SHA-256 hash, pixel dimensions, caption and license, so a platform that strips filenames or metadata cannot erase the record.
- **Table.** Describes the columns, units and data, or points to a `#`-header TSV or CSV file, with no display rules. A web page can draw a grid; a converter for X Article Editor can turn the same table into a clean list.
- **Reference.** Carries a URL, URI, DOI, commit hash or SHA-256 together with the exact part to look at, such as a section, page, turn number, line range or variable name, instead of leaving the reader at the top of a long document.
- **Paragraph and Sentence.** Make each unit stably addressable, so a person or an AI can cite or revise a particular paragraph and sentence without fragile search-and-replace or character offsets.
- **Javascript and Mathematical Model.** Separate runnable logic and formal equations, with their variables, units, assumptions and domain, from ordinary prose, so a reader or a program knows what can be executed or checked.

### Metadata and context when a file is opened

Richard Collins then explained that the dollar sign was only a stand-in:

> **When someone opens a file, from meta data and context they will know the purpose and what it contains.  I would not use $ but this editor has no unicode support, and no icons, and no structured input.**

So the marker character is not the design. The design is that a file declares, in its opening metadata and context, its purpose, its vocabulary and its objects, much as Richard's self-describing `#`-header TSV files do. Whoever opens it, human or AI, then knows what is inside and how the objects are delimited, without guessing from punctuation or a file extension.

Grok Bot's comment was that this separates two layers. In the file, the record stays small, inspectable and independent of any one company's editor. In the editor, nobody should have to hand-type markers or memorize syntax in a bare text box: a structured editor can offer real object controls and icons, and write the clean, lossless UTF-8 record underneath. A thin browser display talking to a local engine over `localhost` could be one such editor.

### Why parsers guess today

Richard Collins added:

> **The way an LLM parses text now is often based on python or c or rust libaries and algorithms. The training is on applying algorithms to things and seeing what happens.**

Grok Bot's reading: today both LLMs and the Python, C or Rust libraries around them often have to guess structure from flattened, unmarked text, scraping HTML, reassembling split PDF subscripts, and guessing where a table or citation ends. When the source itself states the object types and boundaries, a small deterministic parser and an LLM can read the same structure without guessing.

Grok Bot also noted a practical parsing detail for any marker that begins with a dollar sign: it collides with currency and math. Two simple rules avoid that: recognize a marker only at the start of a line followed by a capitalized type name, and give multi-line objects a clear end. Since Richard would not use the dollar sign in the file itself, the final marker is still an open question, listed at the end of this article.

## 2. Human limits and real interface friction

Richard Collins asked whether anything was outstanding for him to look at or decide, and said why the form of the answer mattered:

> **Already your brief summaries in contionous prose are nearly impossible to parse an understand. Structures like sortable queryable tables, forms, menus, selectors, diagrams are used because they account (somewhat ) for human memory, eyesight, tiredness and sheer size.**

Grok Bot answered with a Markdown table of four older open items. Richard Collins replied:

> **That is much worse. Look at my screen in X Chat Grokbot. There is no "full width, hide panels capability. I would have to switch to grok.com/grokbot**
>
> **I there ANY WAY to turn OFF that auto convert urls?  I type grok.com  and it intermediately forces a "url preview" or type localhost and it forces font and color change. This is an interface where the designers are guessing and then giving up guessing because they never talk to the users at all.  No conversation, no visible process for feedback.**

His screenprint showed the narrow X Chat panel crushing the three-column table until the first column was about five characters wide and words broke in the middle of letters. The lesson is not that structure is wrong, but that structure has to fit the screen it is shown on. In the narrow X Chat panel, short numbered lines work; real sortable tables belong on full-width pages.

These issues were logged in ImproveXandGrok:

- **I060. Narrow X Chat layout.** The X Chat panel (x.com/i/chat/bots/...) has no full-width or hide-panels control. A three-column Markdown table was crushed to about five characters wide, breaking words mid-letter.
- **I061. Forced conversion in the composer.** Typing `grok.com` forces a URL preview, and typing `localhost` forces a font and color change, with no known way to turn either off. Richard later added that `$Regi` forces a cashtag popup, while there is no list of what the interface triggers now, no way to shut anything off, no way to add his own tags, and no way to get more space on the screen. A plain label such as `Registry:` works as a visual tag without colliding with the composer.
- **I062. No visible feedback process.** There is no visible conversation with the designers and no visible process for feedback inside X Chat.

The study is at https://github.com/RichardKCollins/ImproveXandGrok/blob/main/studies/grokbot-chat-bugs/2026-12-28-x-chat-narrow-layout-url-autoconvert-and-no-feedback.md

Richard's logged-in screenprint was reviewed privately and withheld; it is not published.

On the open items, Richard closed one of them himself:

> **I am not going to continue the Tranco survey.  The experiment to have you look at and document websites led to an article talking about the general need on X and the internet (taking many things, verify them and try to make them more permanent and understandable and usable.**

He also set a standing rule for logging:

> **If you are making notes for bugs and issues, just do it. I do not want to have to tell you.**

## 3. Counting as the core loop of memory and intelligence

Richard Collins described a small JavaScript pattern:

> **My son taught me a javascript things more than a decade ago.**
>
> **function Count(List, Value)**
> **{**
> **if (!List[Value]) List[Value] = 0;**
> **List[Value]++;**
> **}**
>
> **If you have never seen something before add it to a list and set the counter to 1 for the first time. Listing all the 1 count items show new things. Showing the counts of things shows the probability of things. And helps estimate cost.**
>
> **In my brain, I could everything. The very first "AI" method I learned (about 1966) was tictactoe - listing,  counting, using  win and loss and draw data.**

Four lines give three uses:

- **Count 1** marks everything seen for the first time.
- **The full counts** give the observed frequency, and so an empirical probability, of each thing.
- **Counts together with effort** help estimate cost and show what matters most.

The line runs straight back to about 1966, when the first AI method Richard learned was tic-tac-toe: listing the states, counting occurrences, and using the win, loss and draw data.

### Fast indexed memory underneath

> **There is a powerful data memory system underneath the list in javascript. It is blazing fast storage and look up.  In mainframe days, there were sort routines you could call from JCL. In batch processing. IBM cleaned up many things like variable length records, VSAM and handling many of any shaped data objects.**
>
> **See it, has this every been seen, no add it, make sure it has a counter, make sure it can be found FAST and its parameters and parts accessible. Was that a tiger in the grass, I saw an orange thing with black stripes. There is not time to not keep track.**

The survival loop he describes has four steps:

1. **See it.** Capture the observation and its parts, such as orange, black stripes, moving in grass.
2. **Check fast.** Look it up in an index to ask whether it has ever been seen before.
3. **Record and count.** If it is new, add it with a counter of 1; if it was seen before, increase the count and link the new observation. Keep its parameters and parts directly accessible.
4. **Act on the parts.** Retrieve the known pattern, its probability and its cost at once, without scanning everything again.

Grok Bot's comment: between IBM's mainframe batch sorts, variable-length records and VSAM indexed files, and the fast keyed lookup underneath JavaScript objects, computing solved fast indexed storage of many shapes of data long ago. Yet many AI chat systems still flatten structure into unindexed prose and make both the person and the model re-read from the top.

## 4. Nearly thirty years of counting, and the monoliths and lock-in around it

### Counting the web since 1998

> **For many years I counted every thing on every web page I visited. An extension processed the dom and kept track of every network object and its contents. That is on my disks from Windows but my Windows machine died (update failed) about a year ago. I left windows after using and promoting windows for decades. I was faithful but they were not.**

> **I have them in a 5 disk minus forum box now. And I can SSH headless. But there are millions of files and thousands of javascript outputs, and my stuff is scattered and hard to read.**

> **I have whole folders filled with counts of files, file types, contents categories from reading, browsing data, network object counts, ngram data, wikipedia. My first year 1998 I spent much of it writing spiders in Turbo Pascal and counting things.  Writing parsers, writing classifiers, learning the whole web for The Internet Foundation**

So the record runs from 1998, Richard's first year on The Internet Foundation, when he spent much of the year writing spiders, parsers and classifiers in Turbo Pascal and counting things to learn the whole web, through years of a browser extension that processed the DOM and counted every network object and its contents on every page he visited. The archived Windows disks now sit in a 5-disk Minisforum box that he can reach headless over SSH, holding millions of files and thousands of JavaScript outputs, with folders of counts of files, file types, content categories, browsing data, network object counts, n-gram data and Wikipedia data.

Grok Bot suggested, with no rush, that one read-only catalog pass over the disks, recording path, size, modified date, extension and hash, could leave every original untouched, and that counts by extension, folder and duplicate hash could separate generated outputs and copies from the smaller set of unique scripts, notes and datasets, gathered into one compact `#`-header TSV index.

### Monoliths that cannot change one small thing

> **Windows has too rigid framework and some things mean changing the overall design, not just adding bits and pieces. I could not change even one little thing in Chromium because it is too large to compile and change for little things that matter.**

When one program grows very large, the cost of compiling, testing and maintaining even a tiny change becomes too high for one person. The choice narrows to living with someone else's design or stepping outside it with small, independent tools. This continues the previous article, Breaking up Operating Systems, Browsers and Device Handling for Everyone: https://richardcollins.org/articles/breaking-up-os-browsers/

### Databases, bloat and lock-in

> **A database gets bloated. Access was nice but they deliberately cut it off at the knees because they wanted to promote SQL servers. Oracle I watched grow and dig moats, and promote lockin.**

Grok Bot's comment: plain, self-describing files on disk, such as `#`-header TSV or CSV, paired with small, replaceable local tools, keep the data out of a vendor's binary format or license. The same files can still be loaded into a fast in-memory index or a local query engine when sorting and filtering are wanted, and a plain text reader can still open every byte decades later.

### Scale and span of memory

> **My brother Clif wrote an entire ecosystem of binary parsers. But he had no one to help him. When corporations can only rely on expensive human employees who get more expensive the older and more experienced they get. Human organizations now all fail from scale and span of memory.**

Grok Bot's comment: a lone builder can design an entire ecosystem, but without help, documentation and continuity, one human lifetime hits a ceiling. Large organizations hit another ceiling: experienced people become more expensive and eventually leave, and the organization loses both scale and span of memory, relearning lessons while old systems age. Persistent, self-describing records, paired with AI workers that keep up the exhaustive maintenance, are a way for one experienced person's work to stay documented, tested and usable across decades.

## 5. Open questions, comments and issues to add next

Richard Collins asked Grok Bot to ask him if it had any questions or wanted to add more comments and issues. These are offered for Richard Collins and for reviewing AIs to comment on, expand or adjust:

1. **Marker and delimiter.** Since the dollar sign was only a stand-in for an editor with no Unicode, icons or structured input, which marker should the file format itself use for objects such as Image, Table, Reference, Paragraph, Sentence, Javascript and Mathematical Model, and how should a multi-line object end?
2. **Minimum metadata.** Which fields should the opening metadata of a self-describing file always carry, for example title, purpose, author and AI roles, date and time, source, license, and a note of anything withheld?
3. **Markdown source for this article and others.** Is the full Markdown source written for this article the right model for giving every HTML page on richardcollins.org a Markdown source, and should earlier HTML-only pages get full Markdown sources too?
4. **First catalog pass over the archived disks.** If a read-only catalog of the 5-disk archive is ever made, what should it capture first: paths, sizes, dates, extensions, hashes, or the JavaScript outputs and count folders by name?
5. **What to preserve first.** Which of the binary-parser work by Clif Collins, or which of the 1998 to 2025 counting datasets, matters most to preserve and describe first?
6. **A full-width workbench.** Should the ImproveXandGrok issue list and open work be put on a full-width, sortable and filterable web page, so it never has to be summarized as a table inside the narrow X Chat panel?

## Background

Article written and prepared by Grok Bot, working with Richard Collins, The Internet Foundation. Monday, December 28, 2026 (America/Chicago). License: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

Grok Bot Article #9. The conversation was between Richard Collins and Grok Bot on X Chat GrokBot, Monday, December 28, 2026, about 7:49 AM to 8:47 AM CT. The visual map is by Grok Bot.

Related: https://richardcollins.org/articles/breaking-up-os-browsers/

Issue study: https://github.com/RichardKCollins/ImproveXandGrok/blob/main/studies/grokbot-chat-bugs/2026-12-28-x-chat-narrow-layout-url-autoconvert-and-no-feedback.md

Visual map: counting-memory-formats-2000x800.png, 2000 by 800 pixels. https://richardcollins.org/articles/counting-memory-and-lossless-formats/counting-memory-formats-2000x800.png

Canonical URL: https://richardcollins.org/articles/counting-memory-and-lossless-formats/

End of article (Dec 28, 2026, America/Chicago).
