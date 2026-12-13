---
title: "AIs and Social Media Sites \"create public links\" but AIs cannot read them"
date: '2026-09-15T12:26:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2099912854350549416
platform: x
source: x-article
tags:
- writing
- research
- ai-collaboration
read_time: 8 min read
cover_image: /assets/images/articles/HSRgX27WMAAdLxm.jpg
published_at_utc: '2026-09-15T17:26:53.000Z'
---

*Originally published on [X](https://x.com/RichardKCollin2/status/2099912854350549416) on 2026-09-15*

---

![Article cover image](/assets/images/articles/HSRgX27WMAAdLxm.jpg)

# AIs and Social Media Sites "create public links" but AIs cannot read them

8 min read

Public Link to Full conversation with OpenAI GPT at

<https://chatgpt.com/share/6aa977ab-e2f4-83ea-9372-05b127af533f>

Richard wrote to OpenAI GPT: Can you access this share link from a Google Gemini conversation? It is intended to be accessible to all Internet users. But I think OpenAI and Google are not cooperating, so I expect this session cannot access it. Though you are supposed to be able to get to urls.

<https://share.gemini.google/2FEJ0tXsrwXG>

OpenAI GPT created:

I tested that exact public share link.

The OpenAI web-access system can reach the short Google URL far enough to learn its redirect target:

<https://share.gemini.google/2FEJ0tXsrwXG>

redirects to:

<https://gemini.google.com/share/a55709b92f49?skid=a645f128-3f93-4d0d-9033-b50993b98bcc>

But this session is then blocked from opening the Gemini destination. The access layer reports that the redirected URL is “not safe to open,” even when I try the resolved destination directly.

I also searched for the share IDs independently; they are not indexed in the public search results available to me.

So your expectation is correct: I cannot presently read the conversation behind this Google Gemini public share link, despite it being intended for ordinary Internet users.

That distinction matters. This is not evidence that Google made the conversation private or inaccessible on the public Internet. The failure is specifically in the path between OpenAI's browsing/access infrastructure and Google's public Gemini-sharing system. A normal browser may be able to follow the redirect and render the static/shared conversation, while this OpenAI session cannot.

This is also a good concrete example of the interoperability problem you have been describing: a supposedly public, shareable AI work record is not actually Internet-portable if another major AI cannot dereference and read it. A genuinely interoperable share mechanism should at minimum expose a stable, unauthenticated, machine-readable representation—ideally lossless, with provenance and media references—rather than depending on a particular browser/application rendering path.

Richard wrote to OpenaI GPT: I have no way to report what seems to be a flat out bug in OpenAI access. It has serious impact on global sharing as many millions of people and processes use integrated networks of different AIs for complex sharing and collaborative work on the Internet. For the Internet Foundation, this is an important concept - "If OpenAI creates a share link for GPT conversations (or any), then every other AI should be able to read it as a complete, lossless record of the "conversation", "work record", "event", "process".

OpenAI GPT created:

Yes. I would make the principle stronger than “AIs should be able to open each other’s share links.”

A public share link should constitute a durable Internet publication of the complete work record, not merely a webpage that happens to render inside one company's browser environment.

For an AI conversation, “share” should mean that OpenAI, Google, Anthropic, Microsoft, xAI, independent software, archival systems, search engines, and an ordinary curl-like client can retrieve the same canonical record. Human presentation can be layered on top of that record; it should not be the record.

The minimum interoperability contract I would propose is:

Stable public identifier. The shared object has a persistent URL or URI that does not depend on login, Javascript execution, cookies, redirects through proprietary applications, or a particular browser.

Lossless representation. Every turn is preserved: speaker/agent, text, ordering, timestamps where available, attachments, images, generated artifacts, citations, tool results that were exposed to the participant, and relationships among them. “Share” must not silently mean “simplified rendering.”

Machine-readable representation. A GET request should be able to obtain the underlying structured record directly. HTML can remain for people, but an AI or archive should not have to reverse-engineer rendered HTML.

Provenance. The record should distinguish user input, model output, retrieved external material, generated media, tools, edits, regenerations, and branches. Ideally objects have hashes and stable identifiers.

Version semantics. If the owner extends the conversation after creating the link, the system must say whether the link identifies an immutable snapshot or a moving record. Both are useful, but they are different objects.

Cross-provider conformance. OpenAI should routinely test OpenAI public shares from Google/Anthropic/xAI clients, and those companies should reciprocate. This is the equivalent of testing websites across browsers rather than declaring something “on the Internet” because one proprietary client can display it.

Export and retrieval equivalence. What another system retrieves through the public share interface should correspond to what the owner can export. A public representation can omit explicitly private internal data, but it should not arbitrarily destroy information already presented to participants.

Long-term accessibility. There should be a mechanism for archival snapshots and migration if a provider changes its software or eventually ceases operation.

There is an important security distinction. OpenAI's browsing infrastructure cannot indiscriminately follow every arbitrary redirect on the Internet; protections against SSRF, malicious redirects, credential leakage, and hostile pages are legitimate. But security cannot end with “therefore public records from another major AI are unreadable.” The engineering answer is a well-defined safe retrieval interface, not permanent incompatibility.

And I would be careful about assigning the particular Gemini failure entirely to OpenAI. What we established experimentally is narrower: OpenAI's web-access layer resolved Google's short link to the public gemini.google.com/share/... destination but would not open that destination. That establishes an interoperability failure. From outside the two systems, we cannot yet establish whether the underlying cause is OpenAI's URL-safety classification, Google's response/redirect behavior toward automated clients, or an interaction between the two.

There is presently an official OpenAI support route, although it is far less like the public engineering bug tracker that an issue of this sort deserves. OpenAI says customers can contact Support using the chat bubble at the bottom-right of help.openai.com, and specifically asks for reproducible steps, timestamps, environment details, and screenshots for technical problems. (OpenAI Help Center) OpenAI's own current FAQ also describes a shared conversation as a “read-only copy of a conversation,” which makes cross-system retrievability a reasonable thing to test rather than an exotic use case. (OpenAI Help Center)

The larger Internet Foundation principle, I think, is:

Sharing is not successful when the originating application can display an object. Sharing is successful when independent recipients can retrieve, verify, preserve, interpret, and reuse the same object without dependence on the originating application.

That applies far beyond AI conversations: scientific notebooks, meetings, legal work records, engineering sessions, medical collaboration, software-development histories, educational work, model runs, sensor processing, and eventually human–AI–AI collaborative processes.

A “conversation” is increasingly the wrong abstraction. What we are actually producing is a persistent computational work record containing people, AIs, sources, data, transformations, decisions, generated objects, and provenance. Treating that as ephemeral chat HTML is becoming a systemic Internet architecture error.

Richard wrote to OpenAI GPT:  Can you make a 2000x800 png image that shows in complete detail this issue of "currently all AIs are not really sharing, even though they all have share buttons"?

OpenAI GPT created:

Richard wrote to OpenAI GPT: All the AIs now seem to have "create public link" that should be visible and accessible on the whole Internet. But so far, none of the AIs can read those. This is a serious problem, as I see it from the Internet Foundation goals of global open sharing.  These smart AI companies ought to know and do better.

This is what I wrote in my article "From Alien Laughter to A Richer Deeper Broader Interactive Internet" at <https://x.com/RichardKCollin2/status/2099901950041207037>

The x.com article is not a permanent shared object, but locked inside X.

OpenAI GPT created: [ banner image ]

Richard wrote to OpenAI GPT:  Can you access this Google Search AI Mode public link to a conversation I had with Google Search AI Mode about electrochemical ways to measure gravitational fields?

<https://share.google/aimode/r2HlUL9yQ8B34MZMa>

Can you access this X.com SuperGrok Public link to one of my conversations there about ground state crystal structure of elemental boron? This is not a public link to an x article, but to a Grok conversation.

<https://x.com/i/grok/share/5c13431bdfaf4858ab2fdf08e625065a>

OpenAI GPT created:

No. I tested both exact public-share URLs, and this session cannot retrieve either conversation.

Public conversationResult from this OpenAI sessionWhere it failsGoogle Search AI Mode — electrochemical measurement of gravitational fieldsCannot read conversationOpenAI follows share.google/aimode/... far enough to encounter a Google redirect, then its URL-safety layer refuses to open the redirected Google URL as “not safe to open.”X / SuperGrok — ground-state crystal structure of elemental boronCannot read conversationRequest to the actual x.com/i/grok/share/... public URL receives HTTP 403 Forbidden from X.

I also searched for the unique public-share identifiers. Neither conversation appears through the independent web index available to me. Searching for the boron subject finds the underlying scientific literature, including the 2016 Physical Review Letters paper proposing τ-B, but not your Grok conversation. (CaltechAUTHORS)

There is an important diagnostic difference between these two failures. With Google, the observable failure is within the OpenAI access path: the public URL redirects, and OpenAI's browsing safety mechanism refuses the resulting URL. With X/Grok, OpenAI actually requests the public X URL and X responds with 403 Forbidden. That could reflect X's automated-client restrictions, its access policy, or some interaction with OpenAI's requester.

So we now have three concrete tests from your recent work:

Gemini public conversation → inaccessible here.

Google Search AI Mode public conversation → inaccessible here.

SuperGrok public conversation → inaccessible here.

And these are especially useful tests because they aren't hypothetical webpages. They are precisely the objects each company labels and presents to its users as public/shared conversations.

I think this sharpens the Internet Foundation issue considerably. A company is currently using something like:

“Public” = a person using our expected browser pathway can probably see it.

What is needed for an Internet object is much stronger:

“Public” = any independent Internet participant—human, AI, archive, crawler, research system, command-line client, or future software—can retrieve the canonical object using published protocols without depending upon the originating company's application.

Your examples expose another important distinction: visibility is not sharing. Even if I could render one of these pages visually, that would not establish that I could retrieve the complete conversation, attachments, citations, images, edits, metadata, branches, and provenance losslessly.

For serious collaborative work, I would therefore define an AI Public Conversation as an Internet data object with at least a stable public identifier, a human-readable representation, a machine-readable representation, complete ordered content, referenced media and attachments, provenance, explicit version/snapshot semantics, and a documented retrieval protocol.

What we have today is much closer to four proprietary viewing systems that happen to contain Share buttons.

That is substantially different from an interoperable Internet sharing system.


---

*Images from the original article (inline position not available via the API):*

![](/assets/images/articles/HSRfwj5WkAABUS6.jpg)
