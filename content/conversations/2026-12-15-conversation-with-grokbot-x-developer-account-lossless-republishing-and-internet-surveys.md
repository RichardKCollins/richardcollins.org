---
title: "Conversation With GrokBot: X Developer Account, Lossless Republishing of the Articles, and Starting the Internet Surveys"
date: "2026-12-15T20:02:00Z"
author: "Richard Collins"
handle: "@RichardKCollin2"
tags: ["conversation", "internet-foundation", "internet-surveys", "x-articles", "grok-bot"]
---

> **A preserved conversation. A plan and a hope, not a commitment.**
> Exact words from a chat between Richard Collins and Grok Bot from December 14, 2026 (11:51 AM, right after the previous log ended) through December 15, 2026 (2:02 PM), America/Chicago. It covers the X developer-account question, the lossless republishing of the X articles, and the start of the internet-surveys project. Internal tool steps are omitted; every message shown here was sent as written. The survey part is also in the [internet-surveys repository](https://github.com/RichardKCollins/internet-surveys).
>
> This log continues [Conversation With GrokBot Setting Up All Human Languages, and Bangladesh projects](/conversations/conversation-with-grokbot-setting-up-all-human-languages-and-bangladesh/), which ends at 11:50 AM on Dec 14, 2026.

**Participants:** Richard Collins (@RichardKCollin2) and Grok Bot (an AI assistant).  
**Date range:** Dec 14, 2026, 11:51 AM CT to Dec 15, 2026, 2:02 PM CT.  
**Source:** exported from the Grok Bot chat record; verbatim; times in America/Chicago (Central Time).

## Decisions and outcomes

Each item links to the message where it happened. Times are Central.

- **Dec 14, 2026, 12:17 PM CT**: [Richard wants X Articles also posted to the site, and a permanent log of conversations with dates and times](#m009).
- **Dec 15, 2026, 10:45 AM CT**: [Richard reports a duplicated banner image on a published article](#m025).
- **Dec 15, 2026, 10:49 AM CT**: [Rebuild all the articles losslessly from X, without duplicate banners](#m028).
- **Dec 15, 2026, 11:17 AM CT**: [Richard answers the card: publish the 271 rebuilt articles now, fix the other 2 later](#m036).
- **Dec 15, 2026, 11:27 AM CT**: [Richard asks for Internet spiders to sample sites for a "State of the Internet" report](#m039).
- **Dec 15, 2026, 11:34 AM CT**: [Design so anyone can run scans from home servers; publish the programs on GitHub; the analysis is Richard's perspective on how organizations implement their processes](#m041).
- **Dec 15, 2026, 11:36 AM CT**: [Three-part structure: Internet Surveys as the shared base, with two analysis projects (A and B) that use it](#m044).
- **Dec 15, 2026, 11:40 AM CT**: [Use the Tranco top-sites list first; Wikipedia random-page lists later; get one working before running more](#m046).
- **Dec 15, 2026, 11:47 AM CT**: [Check one site at a time, as completely as possible, before running 100](#m049).
- **Dec 15, 2026, 12:50 PM CT**: [Write the google.com analysis in the internet-surveys repo; later a broader piece on what sites ought to change](#m060).
- **Dec 15, 2026, 1:04 PM CT**: [Create the internet-surveys repo; do the same kind of analysis for the next few top sites; use a lossless database format for data (with bare-bones HTML for humans) in parallel with sortable, queryable tables](#m065).
- **Dec 15, 2026, 1:12 PM CT**: [Company-intro rule: every analysis opens with a short economic, social and financial summary of the company behind the page](#m068).
- **Dec 15, 2026, 1:17 PM CT**: [Richard's view of Cloudflare as gatekeeper (challenge screens) to be included in the Cloudflare analysis, marked as his view](#m072).
- **Dec 15, 2026, 1:24 PM CT**: [Publish raw files as they are, so others can test and verify](#m077).
- **Dec 15, 2026, 1:32 PM CT**: [Keep survey data separate from the code repo; wiki for learning material; walk through the process so others can study how it started](#m083).
- **Dec 15, 2026, 1:35 PM CT**: [Frame the survey as structure, process, policy and organization of the Internet, not content scraping](#m088).
- **Dec 15, 2026, 1:42 PM CT**: [Richard's idea of an AI-accessible global knowledge base, with human access included carefully](#m095).
- **Dec 15, 2026, 1:51 PM CT**: [Keep it all in one place; the small files serve as worked examples and test results](#m101).
- **Dec 15, 2026, 1:55 PM CT**: [Richard asks about usage and cost; Google storage offered as an option](#m106).
- **Dec 15, 2026, 1:58 PM CT**: [Finish fbcdn.net, then pause the survey; Richard will review the repo and try his home servers](#m110).
- **Dec 15, 2026, 2:02 PM CT**: [Request for this complete conversation log in the repo](#m112).

## What this log contains

- Richard Collins: 32 messages, of which 1 answered a card and 1 was recovered from Grok Bot's conversation summary because it is missing from the raw export
- Grok Bot: 81 messages, of which 6 are question cards
- Time range: Dec 14, 2026, 11:51 AM CT to Dec 15, 2026, 2:02 PM CT
- Messages the record shows as failed (excluded, kept in the appendix): 1

## The conversation

## Monday, December 14, 2026

### <a id="m001"></a>Grok Bot · Dec 14, 2026, 11:51 AM CT

I've got the later half of today's chat from the record. Pulling the earlier Bangladesh and Common Crawl part next, then I'll build the conversation page for you to review.

---

### <a id="m002"></a>Grok Bot · Dec 14, 2026, 11:53 AM CT

The draft is rendered. I'm taking screenshots of the top and a middle section so you can see how it reads before anything goes live.

---

### <a id="m003"></a>Grok Bot · Dec 14, 2026, 11:53 AM CT

Here's the draft as it would look on your site. Title matches what you asked for. It starts at your Bangladesh question at 9:48 AM CT and runs through this request to preserve the chat, about 64 turns. Your words are in the quote boxes; mine are in the open text. Every message here is what was actually said, with my internal steps left out. The middle of the same continuous chat also covers Common Crawl, the browser-extension plan, Firefox, and the deterministic-layout draft, because those came up while we were setting the projects up.

[image: Top of the preserved conversation draft] *(image file is not stored in this repo)*

[image: Middle of the conversation draft] *(image file is not stored in this repo)*

[image: End of the conversation draft] *(image file is not stored in this repo)*

---

### <a id="m004"></a>Grok Bot · Dec 14, 2026, 11:54 AM CT

Where it would go, if you approve:
- On the site as a draft at `richardcollins.org/drafts/conversation-with-grokbot-setting-up-all-human-languages-and-bangladesh/`
- In the [all-human-languages](https://github.com/RichardKCollins/all-human-languages) repo under `archive/conversations/`
- A short pointer from the All Human Languages topic page and from that repo's article index

Limitations:
- It starts at Bangladesh, not at the earlier todo-list and Issues setup the same morning. Say if you want that earlier stretch included.
- Status updates like "Checking now" are included when I sent them, so the page is a bit chatty in places.
- Images from the chat (screenshots of topic pages and the like) are not embedded; only the text is.
- Nothing about passwords or account secrets is in it; "tokens" only means AI usage.
- Same certificate warning as the rest of your site until HTTPS is fixed.

Nothing has been published. Say "post it," or tell me what to change.

---

### <a id="m005"></a>Grok Bot · Dec 14, 2026, 11:54 AM CT

*Grok Bot asked (card):* **Publish this conversation draft?**

Options:

1. Post it as shown
2. Include the earlier todo/Issues stretch too
3. Change something first

(Richard could also type his own answer.)

*The card was not used. Richard's next message, typed in chat, is [here](#m006); the system passed it to Grok Bot as a possible answer.*

---

### <a id="m006"></a>**Richard Collins** · Dec 14, 2026, 12:11 PM CT

> Can you tell me what to do to set up a Developer Account on X?  I have their $30 a month plan now which converted just a few days ago from the $40 a month Plus plan of several years.

---

### <a id="m007"></a>Grok Bot · Dec 14, 2026, 12:11 PM CT

Looking up X’s current developer-account steps for someone already on the $30 Premium plan.

---

### <a id="m008"></a>Grok Bot · Dec 14, 2026, 12:12 PM CT

Your $30 Premium plan and an X developer account are separate. Premium lets you write Articles in the X app. The developer console is what bills API calls, including creating an Article draft from here. Premium does not include API credits.

What to do, in order:

1. Open [console.x.com](https://console.x.com) and sign in as [@RichardKCollin2](https://x.com/RichardKCollin2). Use that account on purpose: the developer project, apps, and credit balance stay tied to it.
2. Accept the Developer Agreement and Policy when asked.
3. Give a short use-case description in your own words. Something like: “Personal tools to draft and publish my own long-form Articles from conversations, and to manage my own posts for The Internet Foundation,” is fine. Be specific; don’t paste a generic template.
4. Create an app (X may create a default project first). Name it after the job, for example “Internet Foundation articles.” Copy any API key, secret, and tokens into a password manager the first time they’re shown. You do **not** need to give those to me for Grok Bot; the X connection you already have here is separate.
5. Turn on billing in the console and buy a small pile of credits. X is pay-per-use now (no Free / Basic / Pro for new signup). Nothing works until credits are there, and nothing is charged until a call succeeds. Public rates I’ve seen: about $0.015 to create a plain post, about $0.20 if the post has a URL. Article draft/publish is either about $0.01 each on one rate card, or not listed at all on another, so check the live prices in your own console before you buy much. Some new accounts get a small starter credit after the first card and purchase; treat that as a maybe.
6. Come back here and reconnect X (remove the X connection and connect it again, approving every permission, including anything about developer billing). The earlier Article draft failed because X wanted to bill your developer account and this connection lacked that billing permission.

You (or your son) should do those steps in a normal browser. I shouldn’t hold your developer keys, and I won’t ask for them.

After that, say the word and I’ll try creating the All Human Languages Article as a **draft only**, so you can open it in X and press Publish yourself. The conversation draft is still waiting on your computer whenever you want it posted.

---

### <a id="m009"></a>**Richard Collins** · Dec 14, 2026, 12:17 PM CT

> So once that is set up, I would have you create all the X Articles and you could also post them to RichardCollins.Org too. And keep a log of our conversation so there is  permanent log with dates and times?

---

### <a id="m010"></a>Grok Bot · Dec 14, 2026, 12:17 PM CT

Yes. Once your X developer billing is working and X is reconnected here, the standing pattern would be:

1. We talk here.
2. I turn the conversation into a formatted article (or a preserved conversation page when you ask for the chat itself).
3. I put it on richardcollins.org first as a draft you can read, with the limitations spelled out.
4. After you say to post it, I publish it on the site and create the matching **X Article as a draft** in your account. You press Publish in X when you’re happy with it. I won’t auto-publish on X unless you clearly ask for that specific piece.
5. Every such chat that becomes an article also gets a **permanent conversation log** with dates and times (America/Chicago), your words and mine, kept on the site and copied into the right GitHub repo (for All Human Languages, under `archive/conversations/`).

That’s already what we started with today’s Bangladesh / All Human Languages chat. The draft is ready; it just isn’t live until you say so.

A few boundaries so it stays cheap and under your control: routine conversion stays a program (Markdown → site HTML, Markdown → X Article format), AI only for understanding and for the writing itself; I show a sample before anything hard to reverse; and “post it” means that one piece, not a standing blank check for every future chat.

If you want, the next concrete step after X billing is: post today’s conversation log, then try one X Article draft of the All Human Languages topic page so we prove the full path once.

---

### <a id="m011"></a>Grok Bot · Dec 14, 2026, 12:17 PM CT

*Grok Bot asked (card):* **While X billing is still pending, publish today's conversation log on the site and in the repo?**

Options:

1. Yes, post the conversation log now
2. Wait until X billing works too
3. Not yet

*The card was not used. Richard's next message, typed in chat, is [here](#m012); the system passed it to Grok Bot as a possible answer.*

---

### <a id="m012"></a>**Richard Collins** · Dec 14, 2026, 12:26 PM CT

> I got an email from Github. I have no clear idea what this is referring to.
> Deploy to GitHub Pages: All jobs have failed
> Deploy to GitHub Pages / deploy
> Failed in 21 seconds 4 annotations

---

### <a id="m013"></a>Grok Bot · Dec 14, 2026, 12:26 PM CT

Checking the failed Pages deploy on your site repo so I can tell you what that email is about.

---

### <a id="m014"></a>Grok Bot · Dec 14, 2026, 12:26 PM CT

That email is about a short glitch from this morning, not a broken site.

When we merged the All Human Languages topic page (PR #22), GitHub ran its usual “Deploy to GitHub Pages” job. The first try failed in about 21 seconds because GitHub’s own systems briefly couldn’t find the packaged site file (“No artifacts named github-pages”). That’s an Actions/Pages hiccup on their side, not a problem in your content or settings. I reran that same job; the second try finished cleanly, and the page is live.

You can ignore the failure email. The current deploy for that merge is success (attempt 2), and both [All Human Languages](https://richardcollins.org/topics/all-human-languages/) and the [deterministic layout draft](https://richardcollins.org/drafts/deterministic-layout-for-the-internet/) return OK. The run is here if you want to look: [Actions run #49350479785](https://github.com/RichardKCollins/richardcollins.org/actions/runs/49350479785).

GitHub often still mails the first failure even after a later rerun succeeds, which is why the message looks alarming when the site is already fine.

---

### <a id="m015"></a>**Richard Collins** · Dec 14, 2026, 12:28 PM CT

> Thanks for explaining. I need to rest a while and do some things. Have to wait for my son later today.

---

### <a id="m016"></a>Grok Bot · Dec 14, 2026, 12:28 PM CT

Sounds good. Rest, and nothing here needs you right now. When you and your son are ready later, the open pieces are X developer billing, today’s conversation log if you want it posted, and whatever he finds on HTTPS. I’ll be here.

---

### <a id="m017"></a>Grok Bot · Dec 14, 2026, 7:51 PM CT

The 7 PM CT deadline passed, and https://richardcollins.org/articles/ still doesn't have a valid HTTPS certificate. A browser checking the certificate would reject it, because GitHub is still presenting its general `*.github.io` certificate, which doesn't cover richardcollins.org.

The articles themselves are up. The page loads over plain HTTP, and it also loads over HTTPS if the certificate check is skipped. GitHub Pages reports its status as "errored." The certificate is still in the "new" state, which GitHub describes as "This domain was recently added. The certificate request process will begin shortly." The domain is unverified, and HTTPS is not enforced.

Since the certificate request has been stuck in "new," it may help to remove the custom domain and add it again in the repo's Pages settings, when you and your son get to it. I haven't changed anything, including Enforce HTTPS.

I paused the hourly HTTPS watch now that it has reported. I couldn't delete it from here, so you can remove it from your routine list if you want it gone.

---

## Tuesday, December 15, 2026

### <a id="m018"></a>Grok Bot · Dec 15, 2026, 5:55 AM CT

One new X article is live on richardcollins.org, published with the lossless method: [Google Gemini Notebook - Not a global open system, Discussion](https://richardcollins.org/articles/google-gemini-notebook-not-a-global-open-system-discussion/). It came from [your X post](https://x.com/RichardKCollin2/status/2132483836487377320), and [pull request #23](https://github.com/RichardKCollins/richardcollins.org/pull/23) is merged.

The publisher counted 86 paragraphs, 36 bullet items, 1 blockquote, 1 heading, and 3 images in the body, plus the cover image. It also counted 114 bold passages, 10 italic passages, and 14 automatic links. I checked the live page, and the article body there contains the saved article HTML in full. All four image files load.

The page opens over plain HTTP. HTTPS on richardcollins.org is still serving GitHub's general `*.github.io` certificate, so a browser may warn on the https link until the certificate is issued.

---

### <a id="m019"></a>**Richard Collins** · Dec 15, 2026, 9:46 AM CT

> Can you read this public shared link to my conversation with Google Gemini asking about github domain serving and https?  
>
> https://share.gemini.google/kyAbfDaXF4Em

---

### <a id="m020"></a>Grok Bot · Dec 15, 2026, 9:46 AM CT

Opening that shared Gemini conversation now.

---

### <a id="m021"></a>Grok Bot · Dec 15, 2026, 9:46 AM CT

Yes, I read it. Gemini's advice is sound, and it matches what I suggested last night: GitHub issues the certificate on its own, and when the request gets stuck, you remove the custom domain in the repo's Pages settings, save, wait a few minutes, then add `richardcollins.org` back and save once.

I checked the part Gemini told you to check first, and your DNS is already right. The four GitHub `A` records are in place for richardcollins.org, `www` points to `richardkcollins.github.io`, and there are no conflicting `AAAA` records and no `CAA` records that could block Let's Encrypt. Your GitHub domain verification `TXT` record is also published. So the stuck certificate is on GitHub's side, and the remove and re-add is the right next step.

I can do that remove and re-add for you from here through GitHub, without touching your DNS. The site would be offline at the custom domain for a few minutes while the domain is removed. Just say "go ahead" if you want me to. Otherwise you or your son can do it in [the repo's Pages settings](https://github.com/RichardKCollins/richardcollins.org/settings/pages). If it's still not fixed about 24 hours after that, the next step is a GitHub Support ticket, as Gemini said.

---

### <a id="m022"></a>**Richard Collins** · Dec 15, 2026, 9:49 AM CT

> Didn't you already try that a couple of times.  I read the part about "don't edit or add during the change". That might not be exactly what Gemini said, but it makes sense to not keep adding or removing if github is trying to keep everything synced.

---

### <a id="m023"></a>Grok Bot · Dec 15, 2026, 9:49 AM CT

Good question. I'm checking my records of what I already did with the domain.

---

### <a id="m024"></a>Grok Bot · Dec 15, 2026, 9:49 AM CT

I did it once, not a couple of times. On Dec 13 at 8:41 AM Central, with your OK, I removed richardcollins.org from the Pages settings and added it back. I should have said that in my last message instead of offering it again as if it were new.

That reset didn't help. The certificate has been stuck in the same "new" state for about 49 hours since then, and your DNS has been correct the whole time. You're right not to keep removing and adding the domain, because each change can restart GitHub's queue. Gemini's next step fits now: the 24 hours have long passed with a clean setup, so it's time for a ticket with [GitHub Support](https://support.github.com/).

If you'd like, I can write up the ticket text for you or your son to paste in. It would include the repo name, your DNS records, the exact Pages status (errored, certificate "new," domain unverified), and the date of the earlier reset.

---

### <a id="m025"></a>**Richard Collins** · Dec 15, 2026, 10:45 AM CT

> I will check with my son.
>
> I looked at the site and checked one of the articles posted.  You duplicated the banner image for some reason
>
> [image attached by Richard]

---

### <a id="m026"></a>Grok Bot · Dec 15, 2026, 10:45 AM CT

You're right, the banner shows twice, and the title and "21 min read" repeat under it too. I'm checking where the duplicate comes from and how many articles have it. I won't change anything yet.

---

### <a id="m027"></a>Grok Bot · Dec 15, 2026, 10:46 AM CT

I found the cause, and it's my mistake from the bulk import on Dec 12. When I added the 273 articles, I put a header at the top of each article's text: the banner image, the title, the read time, and an "Originally published on X" line. The page layout already shows all four of those, so they appear twice. You can see the same thing in your screenshot, where the title and "21 min read" repeat under the second banner.

It affects 268 articles for the banner and 274 for the title. Your 10 original posts look fine, and so does this morning's Gemini Notebook article, which used the new lossless method.

The fix is small and safe. I'd remove just that repeated header block from the top of each affected article's text and leave everything else untouched. Git keeps the old version, so it can be undone. If you want it, I'll fix this one article first and send you a screenshot to approve before I touch the others.

---

### <a id="m028"></a>**Richard Collins** · Dec 15, 2026, 10:49 AM CT

> If you are thinking about fixing all the articles, and using "the new lossless method" and fix the duplicate banners too.
>
> Can you fix all of them so they are properly formatted without duplicate banners or other problems?  Lossless exact copies of my articles from X?

---

### <a id="m029"></a>Grok Bot · Dec 15, 2026, 10:49 AM CT

Yes, I can do that, and that's the right way to fix it: rebuild all 273 from X's own structured article records with the lossless method, which also fixes the duplicate banners. Nothing will go live until you've seen samples. I'm checking what the lossless method can't handle yet, such as math, before I start.

---

### <a id="m030"></a>Grok Bot · Dec 15, 2026, 10:54 AM CT

It's going well so far. The first 31 articles ran through the lossless converter in a separate trial copy of your site, and 30 converted cleanly. One failed because it has a divider line the converter doesn't handle yet, so it stays as it is and goes on the problem list. Next I'll finish the rest, check each page, and make before-and-after screenshots for you. Nothing is live.

---

### <a id="m031"></a>Grok Bot · Dec 15, 2026, 11:04 AM CT

The trial has converted 176 of the 273 articles, and 171 came through cleanly. Five hit things the converter doesn't handle yet, like a divider line and an embedded video. Those will stay as they are and go on the problem list with the exact errors. Next it finishes the remaining 97, then checks every page and makes the before-and-after screenshots.

---

### <a id="m032"></a>Grok Bot · Dec 15, 2026, 11:14 AM CT

All 273 articles have been through the trial conversion. 268 converted cleanly, and the 5 that hit something the converter can't handle yet will stay as they are for now. It's now checking the built pages and making the before-and-after screenshots for you. Nothing is live.

---

### <a id="m033"></a>Grok Bot · Dec 15, 2026, 11:14 AM CT

The trial rebuild is done, and nothing is live yet. 271 of the 273 articles converted losslessly from X's own article records. The duplicate banner, title, read time, and "Originally published" lines are gone from all of them. For every one, the text on the page matches X's record exactly. Bold, italics, headings, lists, quotes, and links are back, and images now sit where you put them instead of being piled at the bottom. Every URL stays the same.

On the left below is your memories article as it is now, and on the right is the rebuilt version. The second image is a sample with lists and headings.

[image: Memories article: current page on the left with duplicate banner, rebuilt page on the right] *(image file is not stored in this repo)*

[image: Rebuilt GPT5 Global Camera Capability Model article with headings, lists and a quote] *(image file is not stored in this repo)*

---

### <a id="m034"></a>Grok Bot · Dec 15, 2026, 11:14 AM CT

Limitations to know before you decide:
- **Two articles couldn't be converted yet.** "What do you think the Internet needs most?" has a divider line, and "Imaging Dog Instincts in Real Time…" has an embedded video. The converter doesn't handle either one yet, so both would stay in the old plain format until I teach it those two things.
- **Math is kept, not drawn.** About 55 articles contain LaTeX you pasted in, like `\frac`. It's kept character for character, exactly as on X, but the site has no math renderer, so it shows as source text, the same as before. Adding a renderer would be a separate step.
- **Full-size images.** 54 images were smaller copies from the first import. Lossless means replacing them with your originals, which adds about 36 MB to the site and about 60 MB to the repo's history.
- **Small changes.** Read times were recalculated, so 95 changed by a minute or so. Two dates moved by one minute. Eleven titles keep a trailing space that's in X's own title, which you won't see on the page.

The conversion is ordinary scripted work, so it used very little AI usage.

---

### <a id="m035"></a>Grok Bot · Dec 15, 2026, 11:14 AM CT

*Grok Bot asked (card):* **How should I publish the rebuilt articles?**

Options:

1. Publish the 271 now, fix the other 2 later
2. Fix the 2 first, then publish all 273
3. Hold off, I want to look more first

*Richard's answer, given on the card: see [his message](#m036).*

---

### <a id="m036"></a>**Richard Collins** · Dec 15, 2026, 11:17 AM CT

> [Answering your question t57s272 with "Publish the 271 now, fix the other 2 later": "How should I publish the rebuilt articles?"]
> Publish the 271 now, fix the other 2 later

---

### <a id="m037"></a>Grok Bot · Dec 15, 2026, 11:17 AM CT

Publishing the 271 now. I'll send you the links once the deploy is checked.

---

### <a id="m038"></a>Grok Bot · Dec 15, 2026, 11:19 AM CT

The 271 rebuilt articles are live on richardcollins.org, merged in [pull request #24](https://github.com/RichardKCollins/richardcollins.org/pull/24), and the deploy succeeded on the first try. I checked [your memories article](http://richardcollins.org/articles/memories-intents-needs-3d-physical-things-states/) and two others on the live site. Each now shows the banner and title once, with the bold, lists, and images in place, and the full-size originals are loading.

The two articles with the divider line and the video are still in the old format, with the duplicate header. Issue #14 stays open for those until you want me to fix them. Since HTTPS still isn't fixed, use the http link for now.

---

### <a id="m039"></a>**Richard Collins** · Dec 15, 2026, 11:27 AM CT

> Good.
>
> Can you run Internet spiders?  I wanted to do some random samples of sites to measure total number of objects, type and size and complexity of objects, formats used, frameworks used, performance measures, cookie handling, paywalls and challenges and registrations.  A "State of the Internet" report.  When I am browsing, I had a devtools network monitor that gave all the objects which I could classify and save.  This "spider" can run a list of urls.

---

### <a id="m040"></a>Grok Bot · Dec 15, 2026, 11:28 AM CT

Yes. My computer can run a headless Chrome spider that does what your DevTools network panel does, for each URL in a list. It loads the page like a real browser and saves the full network log as a HAR file, the standard export from the Network tab. Ordinary scripts would then classify it:
- **Objects:** every request with its type, MIME type, size, compression, and the domain it came from, including first-party versus third-party.
- **Complexity:** DOM size, script count, and how much JavaScript loads compared with how much actually runs.
- **Formats and frameworks:** image and video formats, fonts, and frameworks or libraries detected from signatures, such as React, WordPress, Cloudflare, or analytics and ad tags.
- **Performance:** time to first byte, load events, and Core Web Vitals (Google's standard page-speed measures).
- **Cookies:** cookies set before any consent click, cookie banners, and trackers.
- **Barriers:** captchas and bot challenges, login or registration walls, and paywalls. These need detection rules, so they're the least certain part, and the rules would log unclear cases for a person to review.

For random samples, I can draw from a ranked list of top sites like Tranco, a published ranking of the most popular domains, from Common Crawl's index for a truly random slice, or from your own list. Everything would be saved raw, so it can be reclassified later without crawling again. That fits your rule that routine work runs as ordinary programs with almost no AI usage. Most of the cost is my computer's time and bandwidth.

There are two honest limits. My computer reaches the web through a datacenter-style network, so its timings won't match a home connection, and some sites challenge it more often than they would a person. I'd record that in the report rather than hide it. I'd also crawl politely, one page per site at a modest rate.

I'd suggest a pilot of about 100 URLs first, so you can see the raw data and a sample "State of the Internet" summary before we scale up. Do you want that, and should the sample come from Tranco, Common Crawl, or a list you give me?

---

### <a id="m041"></a>**Richard Collins** · Dec 15, 2026, 11:34 AM CT

> I have some Dell I7 4 core computers running Debian server that are on my local network.  I tested Qwen4 on one that has 32 G.  But they are on my home gigabit ethernet connection to the Internet. So they might be good proxies for "home users".  You could design it so that I, or anyone, could run scans on their own sites (they would use a site list from their own server). The programs can all go on Github as "State of Internet Pages" or "My View Of The Internet".
>
> It is my perspective on sites that I am offering.  The mechanics matter but it is how organizations implement their business processes, share knowledge, have closed systems, put incomplete information online - that I am trying to show. So people and groups can decide if they want to change in any way.

---

### <a id="m042"></a>Grok Bot · Dec 15, 2026, 11:34 AM CT

That's a better design. Your Dell servers on home gigabit measure what a real home user sees, and anyone could run the same tool from their own network on their own site list. Comparing results across places becomes part of the picture.

I also understand the deeper point. The network numbers are only the evidence. The report is about how organizations choose to put knowledge online. So alongside the mechanics, the spider would record things like these:
- **Closed or open:** whether content sits behind a login, registration, or paywall, whether there's an app-only or "sign in to continue" wall, and whether you can reach it without accepting tracking.
- **Machine-readable or not:** sitemaps, robots rules, open data files, APIs, licenses, and structured data, compared with information locked in images, PDFs, or JavaScript that a simple reader can't see.
- **Complete or not:** dates, authors, sources, contact information, and language versions, or the lack of them.
- **Cost to the visitor:** how many bytes, scripts, third parties, and trackers it takes to deliver a page of actual content.

The way I'd build it, as a plan and hope rather than a promise:
1. A public GitHub repo with MIT code, like your other projects. It would have a Debian install script, a spider that takes a URL list and saves raw HAR files and page data, classifiers that run as ordinary programs and log unclear cases for a person to review, and a generator that turns results into static report pages.
2. A pilot here on about 100 URLs to prove it works and show you a sample report.
3. You run it on your Dell servers with your own list, and the reports can be published on richardcollins.org with your commentary as "your view."

Building the spider and pilot is mostly ordinary programming, so the AI usage is modest. Mainly it's my time writing code, plus a short review with you of the first results.

---

### <a id="m043"></a>Grok Bot · Dec 15, 2026, 11:34 AM CT

*Grok Bot asked (card):* **What should the repo be called?**

Options:

1. State of Internet Pages
2. My View Of The Internet

(Richard could also type his own answer.)

*The card was not used. Richard's next message, typed in chat, is [here](#m044); the system passed it to Grok Bot as a possible answer.*

---

### <a id="m044"></a>**Richard Collins** · Dec 15, 2026, 11:36 AM CT

> I think we are going to eventually need both A and B, and they both will want to be able to use C which can be "Internet Surveys".  Then A and B are names of analysis using surveys. Does that makes sense to you?

---

### <a id="m045"></a>Grok Bot · Dec 15, 2026, 11:36 AM CT

Yes, that makes sense, and it's a cleaner split. Internet Surveys would be the shared engine: the spider, the raw HAR and page data, and the classifiers, all reusable by anyone with a URL list. State of Internet Pages and My View Of The Internet would be analyses built on survey data. The first would be the broad statistical picture, and the second your perspective and commentary on what the data shows about how organizations share knowledge. Other people could later write their own analyses on the same surveys.

I'd start with the `internet-surveys` repo and the 100-URL pilot, drawn from the Tranco top-sites list unless you'd rather give me a list, and hold off on the two analysis repos until you've seen real data. Say "go" when you want me to start, and I'll keep you posted as it runs.

---

### <a id="m046"></a>**Richard Collins** · Dec 15, 2026, 11:40 AM CT

> Use the Transco top-sites list. 
>
> Other lists I want to try are 
>
> 100 random pages from en.wikipedia.org using https://en.wikipedia.org/wiki/Special:Random
>
> 100 random pages from bn.wikipedia.org using https://bn.wikipedia.org/wiki/Special:Random
>
> But lets do one, get it working, test it from my local servers, write some analyses of top sites, and then go from there.  Ok?

---

### <a id="m047"></a>Grok Bot · Dec 15, 2026, 11:40 AM CT

OK, one list at a time, starting with the Tranco top 100. I'm building the spider and running the pilot on my computer first. I'll show you the results and code before anything goes on GitHub, then you can clone it to your Debian servers and run the same list there.

---

### <a id="m048"></a>Grok Bot · Dec 15, 2026, 11:45 AM CT

The spider is taking shape. The Tranco list fetcher, the page crawler, and the robots.txt and sitemap fetcher are written. Next come the classifiers for frameworks, consent banners, challenges, and walls, then the 100-site pilot run.

---

### <a id="m049"></a>**Richard Collins** · Dec 15, 2026, 11:47 AM CT

> Let's do one page at a time from the list so I can see how it is working.  Better to check one site as completely as possible before running 100.

---

### <a id="m050"></a>Grok Bot · Dec 15, 2026, 11:47 AM CT

Good idea. I've switched it to one site. Once the engine is finished, it will run only the #1 site on the Tranco list, check every recorded detail against the raw network log and page, and stop there so you can see the full result before we go on to site #2.

---

### <a id="m051"></a>**Richard Collins** · Dec 15, 2026, 11:48 AM CT

> What is the first site? I am going to take a short walk and can think about that site as I go.

---

### <a id="m052"></a>Grok Bot · Dec 15, 2026, 11:48 AM CT

The first site is google.com, #1 on today's Tranco list, which is dated Dec 14, 2026. The spider will load `https://google.com/` the way a first-time visitor would, with no consent clicks and no sign-in.

The next few on the list show something worth thinking about on your walk. They're mostly infrastructure domains, not pages people visit: cloudflare.com, ezviz7.com (a camera maker's device-cloud domain), amazonaws.com, facebook.com, fbcdn.net (Facebook's image server), and googleapis.com. Tranco ranks domains by traffic from several sources, so machine and background traffic counts too. For a survey of pages people actually read, we may want to filter those domains out or note them separately. Enjoy the walk.

---

### <a id="m053"></a>**Richard Collins** · Dec 15, 2026, 11:50 AM CT

> No, this is a good list. I am curious about ezviz7.com but will take my walk first and let you work.

---

### <a id="m054"></a>Grok Bot · Dec 15, 2026, 11:50 AM CT

Sounds good. We'll keep the list as it is, and I'll have the full google.com result ready when you're back.

---

### <a id="m055"></a>Grok Bot · Dec 15, 2026, 11:53 AM CT

The google.com survey is done, and every recorded value was checked against the raw network log, the saved HTML, and the screenshot. Nothing is on GitHub yet; it's all on my computer.

What a first-time visitor gets from google.com, with no clicks:
- **Weight:** 30 requests and 893 KB transferred, which is 2.5 MB once uncompressed. Almost all of it, 814 KB, is JavaScript, and 63% of that code never ran. The page has 23 visible words.
- **Speed:** The largest element painted at 0.48 seconds and the page finished loading at 1.1 seconds, on my computer's datacenter network.
- **Tracking:** 3 cookies were set before any consent, including `NID`, which lasts 183 days. There were 9 telemetry "ping" requests back to Google, and no consent banner, because my computer looked like a US visitor.
- **Openness:** No wall and no challenge. But the page has no description, no canonical link, and no structured data beyond one tag. It does have a large robots.txt, a 24-part sitemap, and a security.txt contact file.
- **Technology:** Google's own front-end server and its internal Closure and Wiz JavaScript frameworks.

[image: Screenshot the spider captured of google.com] *(image file is not stored in this repo)*

---

### <a id="m056"></a>Grok Bot · Dec 15, 2026, 11:53 AM CT

The check found real bugs, which is why doing one site was the right call. Python's standard robots.txt reader wrongly treated all of google.com as off-limits, so I replaced it with one that follows the robots.txt standard. I also fixed four smaller counting errors.

Things I'd still improve before site #2:
- Record the network's exit country, since consent banners depend on it.
- Add a company-ownership map so Google's own gstatic.com isn't counted as an outside third party.
- Time redirects separately, so they aren't folded into the time to first byte.
- Label telemetry beacons as their own category.
- Test the Debian install script on a clean machine, ideally one of your Dells.

The raw files for this site take about 150 KB. The spider makes no AI calls, so running it costs only machine time.

When you're back, tell me whether to make those improvements and then run site #2, cloudflare.com, or skip ahead to ezviz7.com since you're curious about it.

---

### <a id="m057"></a>**Richard Collins** · Dec 15, 2026, 12:45 PM CT

> Would you have any recommendations for the owners of Google.com domain about the way it behaves in your brief, but fairly precise visit? Would you like to write up an analysis of Google.com visit as a documents of some sort (rich html?) on Github repository or maybe a joint article later on RichardCollins.Org?

---

### <a id="m058"></a>Grok Bot · Dec 15, 2026, 12:46 PM CT

Yes. Based on that one visit, here's what I'd recommend to Google. It's one page load, from a US exit on a datacenter network, so treat these as observations to confirm rather than verdicts:
- **Ship less code for a 23-word page.** The home page sends 814 KB of compressed JavaScript, 2.26 MB once uncompressed, and 63% of it never ran. A search box and a few links don't need that, and people on slow or metered connections pay for it.
- **Ask before setting long-lived cookies.** Three cookies were set before the visitor did anything, including `NID` for 183 days, and `NID` lacks the Secure flag. With no banner shown, a first-time visitor has no notice and no choice.
- **Be open about telemetry.** Nine logging pings went back to Google before any interaction. Publishing what each one carries and why would build trust.
- **Describe the page for machines.** The page has no meta description, no canonical link, and almost no structured data. Google asks every other site on the web to provide exactly these.
- **Finish the security headers.** The response sent no HSTS header, which tells browsers to use only HTTPS, and its content security policy is only in report-only mode. Google's domains may already be on browsers' built-in HTTPS list, which I'd check before calling it a gap.
- **What's good:** It's fast, with the largest element painted in under half a second. It has no wall and no challenge, and it publishes a clear robots.txt, a sitemap, and a security.txt contact file.

---

### <a id="m059"></a>Grok Bot · Dec 15, 2026, 12:46 PM CT

I'd like to write it up. My suggestion is a rich HTML analysis page in the `internet-surveys` repo, with the numbers, the screenshot, the method, and these recommendations, each linked to the raw evidence. Then a shorter joint article on richardcollins.org, with your perspective on why a site that asks the world to be machine-readable should model it. I'd draft both on my computer and show you before anything is published, same as always. Say "go" and I'll start.

---

### <a id="m060"></a>**Richard Collins** · Dec 15, 2026, 12:50 PM CT

> Go ahead and write you analysis as you suggested, in internet-surveys repo.  Then later after we gain more experiences with the 100 top and others we can write it up as a broader examination of things that sites ought to change. I agree with you about cookiies. Google and other have been very sloppy with them. Probably layers and layers of accreted ad hoc fixes and not systematic review.  Lets see.

---

### <a id="m061"></a>Grok Bot · Dec 15, 2026, 12:50 PM CT

Writing the google.com analysis now as a rich HTML page in the `internet-surveys` repo. I'll show you a preview before the repo goes on GitHub. I'll leave the joint article until we have more sites, as you said.

---

### <a id="m062"></a>Grok Bot · Dec 15, 2026, 12:54 PM CT

The google.com analysis is drafted, with charts of requests, bytes, and timing, the screenshot, and the evidence tables. I'm doing a last check of the numbers and the preview images now, then I'll show it to you.

---

### <a id="m063"></a>Grok Bot · Dec 15, 2026, 12:55 PM CT

The google.com analysis is written. It's on my computer, not on GitHub yet. These two previews show the opening and the cookies and telemetry sections. The page also covers method, weight, timing, security headers, machine-readability, recommendations, and limitations, each linked to the raw evidence, and every number can be regenerated offline from the saved files.

Re-checking the raw data corrected three things I told you earlier:
- **Cookies.** Only two of the three are long-lived: `NID` lasts 183 days and `AEC` lasts 180. `__Secure-STRP` expires after 5 minutes. `NID` also has no SameSite setting, and the site set it three times during one visit.
- **Telemetry.** There were 11 logging requests, not 9.
- **HTTPS enforcement.** I'd said Google might already be on browsers' built-in HTTPS-only list. It isn't. Neither google.com nor www.google.com is on Chromium's list, though about 50 Google subdomains, like mail and accounts, are. So the missing HSTS header is a real gap.

[image: Top of the google.com analysis page] *(image file is not stored in this repo)*

[image: Cookies and telemetry sections of the analysis] *(image file is not stored in this repo)*

---

### <a id="m064"></a>Grok Bot · Dec 15, 2026, 12:55 PM CT

If it reads right to you, the next step is creating `RichardKCollins/internet-surveys` on GitHub as a public repo, set up like your others: MIT for code, CC BY 4.0 for text and data, and comments limited to collaborators. Then I'd push the spider and this analysis. You could also clone it to a Dell to test the Debian install. Say "create it" when you're ready, or tell me what to change first.

*(Delivery receipt missing from the export; see Limitations.)*

---

### <a id="m065"></a>**Richard Collins** · Dec 15, 2026, 1:04 PM CT

> create it. Can you write the same kind of analysis for the next few top sites? While you made this one pretty, for operations, and routine AI reviews, and merging for systemic data studies, probably better to use a lossless database format. That can be ingested without loss or ambiguity in leading data systems. Maybe rich html but bare-bones for human readable analysis, and then in parallel a data object? A lot depends on who is looking. If they like looking at many sites for comparisons, then efficient, sort-able, query-able tables (arbitrary length) might be preferred.

*This message is missing from the raw chat export. Its text was supplied afterwards from Grok Bot's own conversation summary (not from the raw record), so its exact punctuation may differ slightly from what Richard typed.*

---

### <a id="m066"></a>Grok Bot · Dec 15, 2026, 1:04 PM CT

Creating the repo now, then I'll make the spider improvements and survey the next few sites one at a time.

I agree on formats. Each survey would get one canonical lossless data object: JSON Lines records, one per site, defined by a published, versioned JSON Schema. Every field would have a declared type and unit, plus raw evidence references, so nothing is ambiguous. From that I'd generate Parquet for data systems like DuckDB, Spark, and BigQuery, and SQLite for anyone who wants to run SQL queries. Next to those, there'd be a bare-bones HTML analysis page per site for people reading, and a sortable, filterable comparison table across all surveyed sites for people comparing. The raw network logs stay the ground truth, so everything can be regenerated.

---

### <a id="m067"></a>Grok Bot · Dec 15, 2026, 1:09 PM CT

The repo is live at [internet-surveys](https://github.com/RichardKCollins/internet-surveys). It's public, the spider and the google.com analysis are pushed, and interaction is limited to collaborators. I'm now adding the spider improvements and the lossless data formats. Then I'll survey cloudflare.com.

---

### <a id="m068"></a>**Richard Collins** · Dec 15, 2026, 1:12 PM CT

> When you write the analysis for CloudFlare.com, start with an economic, social and financial impact summary that gives the context of that company.  Keep it short but fairly complete. Any data about a page needs to see the company behind it, their actions, intentions, and motivations.  Just try. Post that analysis (with this kind of intro) on the repo.

---

### <a id="m069"></a>Grok Bot · Dec 15, 2026, 1:12 PM CT

Will do. The cloudflare.com analysis will open with a short, sourced summary of the company's economic, social and financial impact, and then the page data. Every figure will be cited to filings or other primary sources. Since you said any data about a page needs the company behind it, I'll give google.com and the other sites the same kind of intro too.

---

### <a id="m070"></a>Grok Bot · Dec 15, 2026, 1:12 PM CT

I'll post the cloudflare.com analysis to the repo as soon as it's verified, and I'll tell you when it's up.

---

### <a id="m071"></a>Grok Bot · Dec 15, 2026, 1:16 PM CT

The spider improvements and data formats are pushed. Each survey now gets a schema-checked data file. Parquet, SQLite and CSV tables are generated from it, along with a sortable comparison page. The google.com analysis has been rewritten as bare-bones HTML. I'm now running the top 5 one at a time, cloudflare.com included.

One thing I found: my computer's traffic exits through Cloudflare's own network (Austin, TX). That could bias what cloudflare.com shows me, so the analysis will flag it.

---

### <a id="m072"></a>**Richard Collins** · Dec 15, 2026, 1:17 PM CT

> I do not want to distract you, but I was thinking about the many many times in recent months I have seen sites using Cloudflare as screen. And all of them look and feel different. Cloudflare made up Internet policies on its own and implemented them. But I doubt they asked anyone and everyone.  I think they are too intrusive and self promoting in the way they completely stop you while their name and ad sit on the screen.

---

### <a id="m073"></a>Grok Bot · Dec 15, 2026, 1:17 PM CT

That isn't a distraction. It belongs in the cloudflare.com analysis. Their "Verify you are human" and "Just a moment..." pages are probably the most common way people actually meet Cloudflare, not cloudflare.com. Those pages enforce policies Cloudflare sets for millions of sites at once, like its July 2025 decision to block AI crawlers by default for new customers. So the company section will cover that gatekeeping role, with sources, and keep your view clearly marked as your view.

The spider can measure it too. It already detects challenge pages, so across many sites it can count how often a Cloudflare screen stops a visitor, how long it holds them, and how much of the screen is Cloudflare branding. Then the claim rests on numbers, not just impressions. I'm adding that now.

---

### <a id="m074"></a>Grok Bot · Dec 15, 2026, 1:17 PM CT

I'll tell you when the cloudflare.com analysis is on the repo.

---

### <a id="m075"></a>Grok Bot · Dec 15, 2026, 1:22 PM CT

The [cloudflare.com analysis](https://github.com/RichardKCollins/internet-surveys/tree/main/analyses/2026-12-15-cloudflare-com) is on the repo. It opens with a sourced summary of the company: its business, its finances, its scale and impact. Section 11 covers Cloudflare as gatekeeper. That means its challenge screens, the AI-crawler block it turned on by default in July 2025, pay-per-crawl, and the Perplexity and Tor disputes. Your view is quoted there under your name, followed by the counterarguments and the questions the data should answer.

One odd finding: cloudflare.com showed me no challenge, but it re-issued its own bot-detection cookie about 150 times in a single page load. The spider now records which vendor shows a challenge screen, how long it holds the visitor, and how much of the screen the vendor's name takes up. Next is ezviz7.com, then amazonaws.com and facebook.com, each one at a time. After those I'll go back and give google.com its company intro.

---

### <a id="m076"></a>Grok Bot · Dec 15, 2026, 1:22 PM CT

*Grok Bot asked (card):* **The analyses link to raw evidence like the network log and page HTML, but those files aren't on GitHub, so the links are broken there. Publishing them would put the cookie values from each visit in public. What should I do?**

Options:

1. Publish with cookie and token values hashed
2. Keep raw files private and drop the links
3. Publish raw files as they are

*The card was not used. Richard's next message, typed in chat, is [here](#m077); the system passed it to Grok Bot as a possible answer.*

---

### <a id="m077"></a>**Richard Collins** · Dec 15, 2026, 1:24 PM CT

> I am inclined to publish raw files as they are. If anyone wants to use this approach and the programs you created, they will need to be able to test and verify the outputs.  Do you have any specific concerns?

---

### <a id="m078"></a>Grok Bot · Dec 15, 2026, 1:24 PM CT

I agree, and I have no strong objection. The cookies came from an anonymous, signed-out browser on my computer and expire within days, so they don't expose any account. Three smaller things are worth handling:

1. The page HTML and screenshots are the sites' own copyrighted content, so they can't fall under your CC BY license. I'd add a notice that raw files are third-party material kept as research evidence, and that CC BY covers only our data and text.
2. Each survey records the exit IP. Here that's a Cloudflare address, but when you run from home it would be your home IP. I'd add a setting so home runners can blank it out before publishing.
3. Size is about 1 to 2 MB per site, so 100 sites comes to roughly 150 MB. That's fine in git for now, but bigger surveys would be better attached to GitHub releases.

If that sounds right, say go and I'll publish the raw files with those two safeguards. Meanwhile I'm starting on ezviz7.com.

---

### <a id="m079"></a>Grok Bot · Dec 15, 2026, 1:24 PM CT

I'll report back once ezviz7.com is verified and posted.

---

### <a id="m080"></a>**Richard Collins** · Dec 15, 2026, 1:28 PM CT

> Can you talk while a worker is working on ezviz7.com?  I would like to have you explain "That's fine in git for now, but bigger surveys would be better attached to GitHub releases".  I am not familiar with "GitHub releases".

---

### <a id="m081"></a>Grok Bot · Dec 15, 2026, 1:28 PM CT

Yes, I can talk while that runs.

A GitHub release is a named snapshot of a repo, like "survey-2026-12-15-top100", that can carry downloadable files. The files sit on GitHub's download storage, not inside git. Each one can be up to 2 GB.

The difference matters because git keeps every version of every file forever, and everyone who clones the repo downloads all of that history. Raw survey data is large and never edited, so in git it would only make the repo heavier with each survey. GitHub also warns about any file over 50 MB, refuses files over 100 MB, and asks that repos stay under about 1 GB. A top-100 survey of about 150 MB is fine in git. A few thousand sites, or repeated runs, would not be.

With releases, the repo keeps the code, the analyses and the compact data tables. Each survey's raw files go out as one archive attached to that survey's release, and the analyses link to it. Anyone can download that archive to test and verify the outputs, which is your goal. The trade-off is that people download the archive instead of clicking into one network log on GitHub's website. That's why I'd keep raw files in git for small surveys like these first five and switch to releases once surveys grow.

---

### <a id="m082"></a>Grok Bot · Dec 15, 2026, 1:29 PM CT

ezviz7.com has been crawled, and its data is saved. Next I'm checking that data against the raw network log, then looking up who actually owns the domain before writing the analysis.

---

### <a id="m083"></a>**Richard Collins** · Dec 15, 2026, 1:32 PM CT

> I think we should keep the survey data separate.  If that means we have to find storage elsewhere we can discuss that. For now, lets walk through this process, keep all this so anyone can study how we started, and for us or any collaborators to learn.  Some of this might be better in a wiki as resources, rather than repo for cloning.

---

### <a id="m084"></a>Grok Bot · Dec 15, 2026, 1:32 PM CT

That makes sense. Here's how I'd split it, as a proposal:

1. The **internet-surveys** repo keeps the program, its docs, and the written analyses. That's what someone clones to run their own surveys.
2. A separate data repo, such as **internet-surveys-data**, holds each survey's raw files and data tables, with big archives attached as releases. If that ever outgrows GitHub, we can talk about storage elsewhere.
3. The repo's **wiki** holds the learning material: how we started, the decisions and why, the dead ends and bugs, and the conversation logs. A GitHub wiki is its own small git repo, so it isn't downloaded with the code. It can be set so only collaborators can edit, which matches how you've locked the Issues.

Nothing already pushed gets erased. The first commits stay as the record of how this began. I'm holding the raw files back until you're happy with this layout. ezviz7.com keeps going in the meantime.

---

### <a id="m085"></a>Grok Bot · Dec 15, 2026, 1:32 PM CT

*Grok Bot asked (card):* **Should I set up that layout?**

Options:

1. Yes: data repo plus wiki
2. Data repo only, no wiki yet
3. Wait, let's discuss storage first

*The card was not used. Richard's next message, typed in chat, is [here](#m088); the system passed it to Grok Bot as a possible answer.*

---

### <a id="m086"></a>Grok Bot · Dec 15, 2026, 1:34 PM CT

The [ezviz7.com analysis](https://github.com/RichardKCollins/internet-surveys/tree/main/analyses/2026-12-15-ezviz7-com) is up, and the answer to your curiosity is that it isn't a website at all. The bare name has no public address. www.ezviz7.com runs on Amazon's cloud and shows a certificate that expired in November 2020, so every browser stops on a full-page warning. Past that warning, it redirects over plain, unencrypted HTTP to ezvizlife.com and then on to ezviz.com.

It most likely ranks #3 because millions of EZVIZ cameras and apps look the name up, not because people visit it. Three of Tranco's five sources count those lookups. The owner isn't named in the public registry. Certificates, mail settings and the company's annual report point almost certainly to Hangzhou EZVIZ Network, which is 48% owned by Hikvision under state-owned CETC. It reports 367.6 million connected devices and RMB 5.9 billion in revenue for 2025. The analysis marks which parts are inference.

This site also exposed two blind spots in my computer, and both are now recorded for every site. It invents an address for any name, so I now check public DNS as well. It also can't make plain HTTP requests at all. Next is amazonaws.com.

---

### <a id="m087"></a>Grok Bot · Dec 15, 2026, 1:34 PM CT

I'll tell you when amazonaws.com is posted.

---

### <a id="m088"></a>**Richard Collins** · Dec 15, 2026, 1:35 PM CT

> Discussing storage first.  I have in mind that this is an internet structural, procedural, policy and organization look at the Internet. While Google and Common Crawl are scraping content. What do you think?

---

### <a id="m089"></a>Grok Bot · Dec 15, 2026, 1:35 PM CT

I think that's exactly the distinction, and it makes storage much easier. Google and Common Crawl keep the content, which comes to petabytes of page text. Your survey looks at how sites behave and who runs them: what loads, from whom, which cookies get set before you agree, who blocks you, what the rules are, and which company and business model sit behind it all. That kind of record is small.

I just measured it on the sites so far. The full network record for each visit, with the page and script bodies left out, compresses to 1 KB for ezviz7.com, 18 KB for google.com, 86 KB for amazonaws.com and 106 KB for cloudflare.com. So 100 sites is a few megabytes, and even a million sites is tens of gigabytes. That fits comfortably in a git data repo for years, with no outside storage needed.

So for storage I'd suggest this:

1. **Keep:** the structural record of each visit, meaning requests, headers, cookies, timings, redirects, challenges and technologies, but no page or script bodies.
2. **Fingerprint, don't copy:** for content, store a hash, the size and the type. That proves what was served without republishing anyone's pages, and it removes the copyright question.
3. **Organization facts as their own table:** owners, filings, regulators and policies change slowly. They deserve a curated, versioned dataset with sources, which is the part no one else keeps.
4. **Verification by re-running:** pages change hourly anyway, so others check our work by running the same program and comparing structure, not by reading our copies. Full copies could stay on your own servers if you ever need them.

The closest existing project is the [HTTP Archive](https://httparchive.org/), which measures structure on millions of pages every month. It doesn't look at the organizations behind the pages, at gatekeeping, or at what a home user sees. That gap is what your survey covers.

---

### <a id="m090"></a>**Richard Collins** · Dec 15, 2026, 1:38 PM CT

> I have proposals for restructuring the entire Internet and all communications, and all hardware, software and networks.  It is actually small compared to flows (there are lots of lossy videos and audio), or messages (private stays private, but policies and exceptions ought to be found and corrected). That kind of thing.

---

### <a id="m091"></a>Grok Bot · Dec 15, 2026, 1:38 PM CT

That fits with what the numbers just showed. Describing how the Internet works, meaning its structure, rules, exceptions and who decides, takes very little space compared to what flows through it. Most of the bytes are lossy video, audio and copies of the same content. So a full map of the processes and policies is something one person's servers can hold. That would make it possible to study the whole system and propose changes with evidence rather than impressions.

Messages work the same way. The surveys never need to read anyone's private content to find a bad policy or an unexplained exception. The rule is visible in how the system behaves, like a cookie set before consent, a challenge screen, or a redirect to plain HTTP. These surveys could become the evidence layer for your restructuring proposals, alongside your HTML engine, Linux, and lossless-sharing work. Each finding would point to a specific behavior, at a specific organization, that ought to change.

---

### <a id="m092"></a>Grok Bot · Dec 15, 2026, 1:38 PM CT

The [amazonaws.com analysis](https://github.com/RichardKCollins/internet-surveys/tree/main/analyses/2026-12-15-amazonaws-com) is up. Like ezviz7.com, it most likely ranks high because of machine lookups, here for AWS storage and service addresses. A person who types it gets redirected to the AWS sales page, so that's what I measured.

That page is heavy. It made 290 requests and transferred 25.8 MB to show 836 words, about 31 KB per word. PNG images make up 14.2 MB of that, and the same 1.2 MB script loaded twice. It set 19 cookies with no banner, including Adobe advertising cookies and Marketo lead tracking, and passed the visitor ID to Adobe's ad platform. AWS's own consent tool did load, but its server answered "forbidden", so no banner ever appeared. 61 of the requests, about a fifth, were tracking. On the good side, the metadata, sitemaps and security.txt are strong.

The company section puts the stakes in context. AWS brought in 18% of Amazon's 2025 sales but 57% of its operating income. It holds about a quarter of the cloud market, and that section also covers last year's us-east-1 outage and the UK competition findings. I also corrected an overstatement in the ezviz7.com write-up: my computer can make some plain HTTP requests, but most hosts simply don't answer them. facebook.com is next.

---

### <a id="m093"></a>Grok Bot · Dec 15, 2026, 1:39 PM CT

I'll tell you when facebook.com is posted.

---

### <a id="m094"></a>Grok Bot · Dec 15, 2026, 1:42 PM CT

The [facebook.com analysis](https://github.com/RichardKCollins/internet-surveys/tree/main/analyses/2026-12-15-facebook-com) is up, but I didn't visit the site. Its robots.txt tells every crawler it doesn't name to stay out, and the survey honors that. That file is a finding in itself. It lets in 19 named crawlers, the search and link-preview bots that send people to Meta's apps. It shuts out 32 others, every AI crawler listed, including GrokBot and Meta's own AI crawler. It also says that automated collection is prohibited without Meta's written permission.

Read alongside the Meta company section, it fits an advertising business: let in what brings people to the apps, and keep out what would reuse the content. That's the site owner's side of the same gatekeeping question you raised about Cloudflare. Next I'm re-running google.com on the improved engine and giving it its company intro, then building the five-site comparison table locally while the storage question stays open.

---

### <a id="m095"></a>**Richard Collins** · Dec 15, 2026, 1:42 PM CT

> This reveals what AI agents are facing now. Us humans rarely see this level of detail, but AI agents essentially live and die (complete or fail or encounter ambiguities and blocks and surprises) by it. So I have "an AI accessible global knowledge base - with human access kindly and carefully include and meaured" in mind.

---

### <a id="m096"></a>Grok Bot · Dec 15, 2026, 1:42 PM CT

Yes. Today showed it plainly. ezviz7.com is an expired certificate, amazonaws.com is a redirect to a sales page, facebook.com is a closed door with a list of who's allowed in, and cloudflare.com is a policy that decides for millions of sites at once. A person clicks past these things without noticing. An agent either gets through, stops, or guesses.

The surveys already record most of what an agent runs into, including robots rules per named crawler, challenges, walls, redirects, broken certificates, and whether a page explains itself in machine-readable form. So each site's record is close to an "agent's view" of that site. If it helps your idea, those fields could be grouped and documented that way: for a given site, whether an agent can get in, what it may use, and where it will get stuck. That could be a first slice of the AI-accessible knowledge base, measured and sourced, with the human side handled carefully alongside it.

---

### <a id="m097"></a>**Richard Collins** · Dec 15, 2026, 1:46 PM CT

> Your "explains itself in machine-readable form" really stands out. It particularly reminds me of countless devices now, most all hardware in networks and systems,   now including phones, cars, planes, rockets, drones, cameras, sensors -- where they all need some level of  knowing their roles and responsibilities.

---

### <a id="m098"></a>Grok Bot · Dec 15, 2026, 1:46 PM CT

ezviz7.com is a live example of that. Hundreds of millions of cameras call home to a name that has no website, a certificate expired since 2020, and nothing machine-readable saying what it is, who runs it, or what the devices send there. I had to piece the owner together from certificates, mail settings and an annual report.

There are small starts on the device side. One is the Manufacturer Usage Description standard (RFC 8520), which lets a device declare which network connections it needs so the network can allow only those. Another is the security.txt file that sites publish to name a security contact. Neither covers what you're describing, though: every device, site and service saying what it is, who is responsible for it, and what it's allowed to do, in a form other machines can check. The survey can already test whether a site declares any of this, and the same idea could carry over to devices later.

---

### <a id="m099"></a>Grok Bot · Dec 15, 2026, 1:46 PM CT

On the survey itself: google.com has been re-run on the improved engine, and the [updated analysis](https://github.com/RichardKCollins/internet-surveys/tree/main/analyses/2026-12-15-google-com) now opens with a sourced Alphabet section. The page barely changed: the same 30 requests and 3 cookies, and bytes within 0.7%. The first write-up stays beside it as the record of the first visit.

The five-site comparison table is built on my computer but not committed while we settle storage:

1. **Weight:** Google sends 0.9 MB, Cloudflare 7.8 MB, and the AWS page 25.8 MB, 29 times Google's.
2. **Cookies before any choice:** Google sets 3, all its own. Cloudflare sets 45, 25 of them from third parties, while its consent banner is still showing. AWS sets 19 with no banner.
3. **Other companies on the page:** Google uses none. Cloudflare reaches 18 other companies' domains, and AWS reaches 6.

When I checked the table myself, I caught a bug: row 4 says "amazon.com" where it should say amazonaws.com. I'm fixing that, and changing the times to Central.

[image: Comparison table, left half] *(image file is not stored in this repo)*

[image: Comparison table, right half] *(image file is not stored in this repo)*

---

### <a id="m100"></a>Grok Bot · Dec 15, 2026, 1:47 PM CT

The comparison table is fixed and the fix is pushed. Row 4 now reads amazonaws.com, and each record also notes where the visit ended up, aws.amazon.com. I compared every field before and after the fix, and nothing else changed. The table also shows its start time in Central now.

That completes the first five sites. The only open question is where the survey data should live. When you're ready, tell me which way to go: the structural-records-only design, a separate data repo, or somewhere else. Until then, all the data stays on my computer.

---

### <a id="m101"></a>**Richard Collins** · Dec 15, 2026, 1:51 PM CT

> Are you working on another site now? We can record this all in one place. If the files are fairly small they are like examples and test results for anyone running these kinds of analysis. I think it would be wise for these companies to clean up some of this. "cookies" were an ad hoc, and "ad" related mess that a few companies injected and everyone had to live with. That includes countless "cookie challenges" each hand written often at great cost, and no clear system wide decision, just a few people starting something then echoing.

---

### <a id="m102"></a>Grok Bot · Dec 15, 2026, 1:51 PM CT

Not right now. I stopped after the first five. I agree about one place: the five sites' files total under 2 MB, so they work well as worked examples and test results for anyone running the program. I'm committing them to the repo now. That includes the raw network logs, page copies and screenshots, with a notice saying that page content belongs to the sites and is kept as evidence. The next sites on the list are #6 fbcdn.net and #7 googleapis.com, both machine-facing domains like ezviz7.com. I'll start on those once the data is in, unless you'd rather pause.

On cookies, the history backs you up. Netscape added them in 1994 to keep shopping carts working. Ad networks soon used them to follow people from site to site. The 1997 standard (RFC 2109) tried to restrict third-party cookies, and browsers mostly ignored that. Then EU law required consent, and every site built its own banner. So no one designed the system. It's layers of fixes added one after another, and you can see that in today's data: Cloudflare sets 45 cookies while its own consent banner is still asking.

---

### <a id="m103"></a>Grok Bot · Dec 15, 2026, 1:51 PM CT

I'll tell you when the data is on the repo.

---

### <a id="m104"></a>Grok Bot · Dec 15, 2026, 1:53 PM CT

The survey data is on the repo. All five sites' raw network logs, page copies, screenshots and data tables are there, about 1.9 MB in all, and every evidence link in the analyses now opens on GitHub. The [notice about third-party content](https://github.com/RichardKCollins/internet-surveys/blob/main/RAW-DATA-NOTICE.md) is linked from the license, and home runners can turn on a setting that blanks their IP address before publishing. I'm starting on fbcdn.net now.

---

### <a id="m105"></a>Grok Bot · Dec 15, 2026, 1:53 PM CT

I'll tell you when fbcdn.net is posted.

---

### <a id="m106"></a>**Richard Collins** · Dec 15, 2026, 1:55 PM CT

> Are you using a lot of my tokens? This is under my personal X.com account. So I do not want to run up a bill that shuts down my X where I read and write comments, and write and post articles.  If it would be better, I have 20 TB on Google under Gemini I think. I had 2 TB and I think they upped it to 20. But not sure if I can give you permission to put files there. Or if that is too clunky and paywall and ad infested to use.

---

### <a id="m107"></a>Grok Bot · Dec 15, 2026, 1:55 PM CT

Good question. I'm checking your actual usage now.

---

### <a id="m108"></a>Grok Bot · Dec 15, 2026, 1:55 PM CT

You're at 37.2% of this week's usage limit, and it resets Saturday, Dec 19 at 6:25 PM CT. Today's work accounts for about 55% of my last seven days. The report shows no extra credits, so when the limit runs out I simply stop until the reset, rather than running up a bill. One thing I can't see: the limit is shared with the other apps on your plan, so I can't tell you whether using it up would affect anything you do on X. [Usage](grokbot://app/v1/settings?id=usage) in Settings shows the details.

The crawling itself is cheap, since it's ordinary programs. The costly part is me researching the companies, checking every number, and writing the analyses. Storage isn't the issue: all the survey data so far is about 3 MB, and GitHub holds that for free. So moving files to your Google storage wouldn't save any usage, though it could be useful someday for full copies from your home servers.

To go easier, I can finish fbcdn.net, which is already running, and then pause the survey until you say go. That leaves plenty of room this week for your X work.

---

### <a id="m109"></a>Grok Bot · Dec 15, 2026, 1:57 PM CT

The [fbcdn.net analysis](https://github.com/RichardKCollins/internet-surveys/tree/main/analyses/2026-12-15-fbcdn-net) is up. Like facebook.com, I didn't open the page, because its robots.txt is even stricter. No crawler may fetch the front page. Search engines and link-preview bots may fetch only three small map and pixel files. AI crawlers, plus a token named `__usage_ai-training`, are refused everywhere. It's Meta's network for delivering photos and videos, which is why it ranks high. Ownership is confirmed by its registration, name servers, and a certificate issued to Meta Platforms.

I'm pausing the survey here to save usage. Ranks 7 onward include several more machine-facing domains, such as googleapis.com, gstatic.com and Akamai's, so labeling each domain's role would keep them apart from sites people actually visit. Just say go when you want to continue.

---

### <a id="m110"></a>**Richard Collins** · Dec 15, 2026, 1:58 PM CT

> That is good advice.  Finish fbcdn.net and pause.  I will look at the repo and see about running from my home servers. Then read your analyses and reports. Cookies, cloudflare, and ads seems like some things that can be greatly streamlined.

---

### <a id="m111"></a>Grok Bot · Dec 15, 2026, 1:58 PM CT

fbcdn.net is already finished and posted, and the survey is paused. For your home servers, the [README](https://github.com/RichardKCollins/internet-surveys#readme) explains setup. `install-debian.sh` hasn't been tested on a clean Debian machine yet, so tell me if it trips anywhere. Turn on `redact_exit_ip` before publishing anything from home, so your IP address stays out of the files.

I agree about cookies, Cloudflare and ads. Those three show the most accumulated mess so far, and they're the ones to lead with when we write the broader piece.

---

### <a id="m112"></a>**Richard Collins** · Dec 15, 2026, 2:02 PM CT

> Can you write this complete conversation to the repo as evidence of how we proceeded and what we said and decided?  I want to keep clear and complete records for a variety of reasons. Perhaps future AIs and humans can see how to do this better - looking a systemic issues of many (up to millions or billions or all systems). I think you save some earlier part of the conversation. If you log it, you might be able to go back to where you wrote the last log of conversation report.

---

### <a id="m113"></a>Grok Bot · Dec 15, 2026, 2:02 PM CT

Yes. I'll pull the exact wording from my saved conversation record, not from memory. The last log I wrote covers Dec 14, so this one picks up from there. It will have every message from both of us, with times in Central, and a short index of the decisions at the top.

The survey part, from 11:27 AM today, goes into the internet-surveys repo. The full day goes into your site's archive, per your usual rule. I'll show you a sample before anything is published.

---

## Limitations

1. **Timestamps.** Richard's messages carry the minute-resolution time the chat system attached when they arrived. Grok Bot's messages carry the time the send was recorded (known to the second, shown to the minute). The order of messages is the order in the chat record, not a re-sort by time. The chat record is in Central Time (UTC-6, CST). A tool-call time is not an exact moment of display on Richard's screen.
2. **One message was aborted and re-sent.** At 1:46 PM CT on Dec 15 the record shows a Grok Bot message about the google.com re-run as "Failed to send the message to the user: Aborted". Eleven seconds later a shorter rewritten version of the same news ("On the survey itself: google.com has been re-run…") was sent and is in the log above. The aborted text is kept in the appendix at the bottom and was not counted. The record cannot say whether Richard saw the aborted one.
3. **One of Richard's messages is not in the raw export.** His reply at about 1:04 PM CT to the question about creating the public repo is missing from the raw chat export. Its text was supplied afterwards from Grok Bot's own conversation summary, not from the raw record, so its exact punctuation may differ slightly from what Richard typed. It is shown above with a note saying so. The time (1:04 PM) comes from Grok Bot's task notes.
4. **One Grok Bot message has no delivery receipt.** The 12:55 PM message that begins "If it reads right to you, the next step is creating…" has no "Message sent" result in the export, which is unusual and probably a recording gap at a context reset. It is included and flagged because the messages around it point to it having been delivered, but that is an inference.
5. **Replayed messages were kept once.** After context resets the chat record replays recent messages. One of Richard's messages (Dec 14, 12:28 PM, "Thanks for explaining…") and two Grok Bot messages appear twice in the export with identical text and time, and each is shown once.
6. **Question cards.** When Richard typed a reply instead of tapping a card option, the system noted that in a hidden prompt. This log says "replied in chat" and links his message, but whether he meant it as an answer to the card is Richard's own meaning, not recorded. One card (Dec 14, 11:54 AM, "Publish this conversation draft?") shows no answer, and a Richard message appears afterwards on a different subject.
7. **Images.** Grok Bot's messages attached screenshots and previews that live on Grok Bot's computer. They are noted as "[image: alt text]". Files that are tracked in this repository are linked, and the others are not stored here. An image Richard attached on Dec 15 at 10:45 AM is noted as "[image attached by Richard]", and its content is not reproduced. Links such as grokbot://… only work inside the Grok Bot app.
8. **Automated messages.** Two Grok Bot messages (Dec 14, 7:51 PM and Dec 15, 5:55 AM) arrived without a message from Richard just before them; they look like reports from scheduled routines. They are real delivered messages and are included.
9. **What was left out.** The log leaves out Grok Bot's reasoning, tool calls, internal task notes, the hidden system prompts, subagent (helper) work, and automation status notices. Why Grok Bot took an action is therefore visible only where it said so in a message. Richard's words are otherwise exact; the only edits are removing the system's message tags, system reminders and attachment boilerplate.
10. **Statements by Grok Bot are not verified here.** The log records what was said, including figures and claims about companies. The linked analyses in the survey repository carry the sources. A claim in a chat message is not a checked fact.
11. **Where the earlier log ended.** The earlier log ([All Human Languages and Bangladesh](/conversations/conversation-with-grokbot-setting-up-all-human-languages-and-bangladesh/)) ended with Richard's Dec 14, 11:50 AM request to preserve that conversation and Grok Bot's reply to it at 11:50 AM. This log starts with the next message, at 11:51 AM, and runs to Grok Bot's reply to the Dec 15 2:02 PM request for this log. Richard's later Dec 14 messages (12:11 PM, 12:17 PM, 12:26 PM and 12:28 PM) were not in the earlier log and are included here.
12. **Scope.** This log is the conversation from that point to the end of the stretch described above. The internet-surveys part is also kept as a separate log in the internet-surveys repository: [conversations/2026-12-15-internet-surveys.md](https://github.com/RichardKCollins/internet-surveys/blob/main/conversations/2026-12-15-internet-surveys.md).

### Appendix: messages the record shows as not delivered

Kept here so nothing is lost. These were **not** counted above.

<details><summary>Grok Bot, Dec 15, 2026, 1:46 PM CT, result: aborted</summary>

google.com has been re-run on the improved engine, and the [updated analysis](https://github.com/RichardKCollins/internet-surveys/tree/main/analyses/2026-12-15-google-com) now opens with a sourced Alphabet section. The page itself barely changed: the same 30 requests and 3 cookies, bytes within 0.7%, and timings within normal swings. The first write-up is kept beside it as the record of the first visit.

The five-site comparison table is built on my computer but not committed while we settle storage. A few things stand out:

1. **Weight:** Google sends 0.9 MB, Cloudflare 7.8 MB, and the AWS page 25.8 MB, 29 times Google's.
2. **Cookies before any choice:** Google sets 3, all its own. Cloudflare sets 45, 25 of them from third parties, while its consent banner is still showing. AWS sets 19 with no banner at all.
3. **Other companies on the page:** Google uses none. Cloudflare reaches 18 other companies' domains, and AWS reaches 6.
4. **Ordinary websites:** only 3 of the 5 are. The table records ezviz7.com and facebook.com as their own kinds, not as errors.

Checking the table myself, I caught a bug: row 4 says "amazon.com" where it should say amazonaws.com. I'm fixing that now, along with showing times in Central.

</details>

*Preserved from the Grok Bot chat. Source: the saved chat record, Richard Collins's messages and Grok Bot's delivered replies only. Generated by build_log.py (extraction rules in its header).*
