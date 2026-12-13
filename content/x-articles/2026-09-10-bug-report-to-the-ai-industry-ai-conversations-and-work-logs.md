---
title: "Bug Report to The AI Industry, AI Conversations and Work Logs"
date: '2026-09-10T09:47:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2098060697573712024
platform: x
source: x-article
tags:
- writing
- research
- ai-collaboration
read_time: 19 min read
cover_image: /assets/images/articles/HR3OspzbcAIX2M4.jpg
published_at_utc: '2026-09-10T14:47:05.000Z'
---

*Originally published on [X](https://x.com/RichardKCollin2/status/2098060697573712024) on 2026-09-10*

---

![Article cover image](/assets/images/articles/HR3OspzbcAIX2M4.jpg)

# Bug Report to The AI Industry, AI Conversations and Work Logs

19 min read

Full conversation with OpenAI GPT:

<https://chatgpt.com/share/6aa2c292-6174-83ea-87fd-efeeb4bbd63c>

Richard wrote to OpenAI GPT: Can you read this conversation I had with Google Search AI Mode this morning? Are you able to read it based on the shared link Google provides?  Or are you blocked?

<https://share.google/aimode/uiG9PNGUVMIJmQ1l8>

**OpenAI GPT wrote:**

I tried the shared Google AI Mode link directly. In this environment, I am blocked from reading the conversation through that link.

The failure is specific: the Google share URL redirects to a Google URL that my web-access system refuses to open as an unsafe/unapproved redirect. I also searched for the exact share URL, and it is not publicly indexed, so I cannot recover the conversation that way.

So, for this particular link, I cannot currently read the conversation from the Google shared-link mechanism alone.

If you paste the conversation here, or save/upload it as text, Markdown, PDF, or HTML, I can read the whole thing and work from it. This is the same practical workaround that has worked well for your other Google AI Mode conversations.

Richard wrote to OpenAI GPT: The share links of all the AIs are supposed to be a permanent method for sharing conversations (work sessions, discussions, logs of interactions). But it is not working because groups like OpenAI, SpaceX, MicroSoft and others -- who make AIs with share links are not cooperating Internet wide to make it actually work. Conversations get long, and a conversation with one AI often has to be read by another AI to continue or verify or extend a larger effort.

There is no permanent open format for the full lossless content of conversations. There is no reliable lossless complete download method for conversation content in any AI.

**OpenAI GPT wrote:**

Yes. I think your criticism is technically well founded, with one qualification: the vendors generally do not actually promise permanence. Their current documentation describes shared conversations primarily as revocable snapshots hosted by the vendor. That is substantially weaker than a permanent Internet object.

Google says an AI Mode shared link contains the thread as it existed when shared; later private follow-ups are not added. More importantly, the owner can delete the public link, and deleting the underlying thread eventually removes the shared content. (Google Help) Microsoft describes Copilot sharing similarly: a snapshot is created, and stopping sharing or deleting the original conversation can make the link cease working. (Microsoft Support) OpenAI's personal ChatGPT shared links are also snapshots; deleting the underlying conversation removes its shared link. (OpenAI Help Center)

So these URLs are better characterized as vendor-hosted views into temporarily published conversation state, rather than archival Internet identifiers.

And the failure we just encountered is an especially good demonstration. You published a Google AI Mode conversation specifically so another person—or another AI—could read it. My OpenAI environment can navigate much of the public Web, yet it could not reliably traverse Google's sharing mechanism. A normal human browser can apparently display the page, but machine-to-machine consumption fails. That means the page is not functioning as a general Internet information resource.

There are really three separate requirements being conflated today: sharing, exporting, and archiving/interchange. Sharing provides a URL for people using browsers. Exporting lets an account owner obtain some representation of their account data. Archiving/interchange would mean that twenty years from now—or five minutes later from another AI—an independent program could retrieve, verify, parse, reconstruct and continue the conversation without needing the original vendor's application.

OpenAI does provide account export, for example, including conversation history and conversations.json; shared-link metadata can also be included. (OpenAI Help Center) That is useful, so I would not make the absolute statement that no AI has any complete download method. But it does not solve the problem you are describing. It is an OpenAI account-data representation, not a vendor-independent conversation standard, and a bulk account export is quite different from clicking Download lossless conversation on one research session.

The missing object should look more like an AI Conversation Archive than an HTML page. A lossless public version should preserve the exact human-visible work product: every user message and AI response; ordering and UTC timestamps; edits, regenerations and branches; mathematical notation; tables; code; citations and source URLs; images, audio and video; uploaded and generated files; file names and MIME types; model/provider identification; relevant generation/settings metadata; stable identifiers for every turn and attachment; and cryptographic hashes so that copies can be verified. Where an AI retrieved external material during the conversation, provenance should say what resource was used and when. “Lossless” need not mean exposing private model chain-of-thought, security credentials or internal system material that was never part of the shared conversation.

Importantly, much of the infrastructure already exists. WARC was explicitly designed to aggregate Web resources and associated metadata into archival files and can contain arbitrary binary resources. (The Library of Congress) W3C PROV was designed specifically for interoperable provenance—representing entities, activities, agents, derivation and versioning across heterogeneous systems. (W3C) So there is no need for Google, OpenAI, Microsoft, xAI, Anthropic and others to invent every piece independently.

I think the architecture should actually have two representations of the same conversation. One is a simple, durable human-readable representation—UTF-8 text/HTML with ordinary URLs, requiring essentially nothing proprietary. The second is the lossless machine-readable archive containing the transcript, relationships, provenance and original binary objects. Both should carry the same globally persistent conversation identifier and content hashes.

Then your Google link could conceptually expose something like:

View conversation → Google's attractive interactive page

Download original → complete lossless archive

Plain transcript → universally readable representation

Machine interface → deterministic retrieval by another AI or program

The crucial requirement is that the archive is not owned by the rendering application. You should be able to copy it onto your own server, Internet Archive, institutional repository, personal disk, IPFS-like content store, or another AI provider, and the object should remain the same object.

This also intersects directly with the larger Internet architecture you have been discussing. A conversation is not merely a sequence of strings. It contains entities, equations, datasets, files, sources, assertions, disagreements, generated artifacts and relationships among them. If those relationships receive persistent identifiers, one AI's work session becomes something another AI can continue rather than merely paraphrase.

The present situation amounts to AI application silos sitting on top of an Internet that was originally designed for interoperable resources. Each company has implemented “Share” as a product feature. What is missing is the Internet protocol-level idea:

A conversation is a portable, independently preservable Internet object—not a page belonging to an AI vendor.

That distinction is considerably larger than the inconvenience we encountered with your Google link this morning. It affects reproducibility of research, citation, education, scientific records, collaboration among humans and AIs, and eventually the historical record of a substantial fraction of human intellectual work.

Richard wrote to OpenAI GPT:  It is exactly snapshots, lossless immutable archives of work in progress, that are needed. They confuse browsing and chat and vibe clicking with serious efforts to maintain and operate critical systems in society. Firms, enterprises, global networks, global system need immutable records. If AI companies are going to step up to enterprise and systemic use, they need to know and follow systemic rules -- for open reliable verifiable lossless accessible complete records of work done.

**OpenAI GPT wrote:**

Yes. The key distinction is that an immutable snapshot is not merely a transcript. It is a recorded state of work at a particular point in an evolving process.

For serious scientific, engineering, financial, medical, governmental, infrastructure, or enterprise work, that snapshot has to survive independently of whatever conversational interface produced it. The AI vendor's UI is incidental. The record is the important object.

A credible systemic AI record should therefore have several properties at once:

Immutable: once a snapshot is issued, its bytes do not change.

Complete: messages, files, images, equations, tool outputs, citations, generated artifacts, and relevant metadata are included.

Lossless: original representations are preserved rather than being reduced to screenshots, rendered HTML, JPEGs, summaries, or copied text.

Content-addressed: a cryptographic hash identifies exactly what was recorded.

Timestamped: preferably with independent timestamp verification rather than only a vendor database field.

Signed: the producing organization can cryptographically attest that it created that particular record.

Version-linked: later work points explicitly to the snapshot from which it continued.

Openly specified: another implementation can parse and verify the record without obtaining permission from the original AI company.

Self-contained where possible: referenced attachments and generated artifacts travel with it rather than becoming dead URLs.

Provenanced: sources, retrieval times, transformations, programs, models, and externally supplied materials are distinguishable.

Replicable: copies stored by several organizations remain byte-identical and independently verifiable.

Accessible: human-readable views and machine-readable structures are both available.

Permission-separable: changing who may access a record does not silently modify the record itself.

That last point is important. Immutability and public availability are different things. A confidential engineering conversation may need to remain immutable for thirty years without being publicly readable. Authorization can change; the archived object should not.

Likewise, correction should not mean alteration. If an AI gave a wrong answer at 09:17 and someone discovered the error at 10:03, the 09:17 record should remain exactly what it was. The correction becomes another signed object referring to the earlier one:

Snapshot A -> Correction B -> Revised analysis C -> Operational decision D

That gives you an actual history rather than the modern Web pattern in which a page quietly changes underneath the same URL.

This also resolves the conflict with privacy and redaction. If information later has to be withheld, the original controlled archive can remain intact while a new redacted derivative is produced with a manifest saying what transformation was performed. The public copy and the authoritative record are then not falsely represented as identical.

For AI work, I would also distinguish at least four classes of information in the archive:

Human-visible record — everything participants actually saw.

Referenced evidence — documents, URLs, datasets, sensor data and other materials used in producing the work.

Execution record — externally consequential tool actions, programs run, calculations, database queries and generated artifacts.

System provenance — provider, model designation, software/version identifiers, relevant configuration and other information necessary to interpret or reproduce the work, while excluding private security material and hidden internal reasoning that was never part of the work product.

The archive should not depend on the vendor preserving a particular model indefinitely. If OpenAI, Google or xAI disappeared, an institution holding the archive should still be able to establish:

what was supplied, what was returned, what resources were used, what files resulted, when it happened, and whether anything has subsequently changed.

That is the level at which "AI for enterprise" becomes meaningfully different from a consumer chat product.

And I agree with your broader point about the category error. Much contemporary AI product design treats sessions as ephemeral interaction: search, browse, chat, regenerate, branch, click, share a page. Those affordances are useful, but they come from consumer interface design. Operating a power grid, maintaining a scientific observatory, designing an aircraft, administering a global supply chain, maintaining a national statistics system, or coordinating a decades-long research program belongs to a different tradition: configuration control, audit trails, provenance, reproducibility, records management and institutional memory.

The Internet-scale version therefore needs something stronger than each company adding a better Export button.

It needs a common rule roughly equivalent to:

Every significant AI work state can be frozen as a complete, lossless, immutable, independently verifiable object, copied anywhere, interpreted without the originating vendor, and explicitly linked to all subsequent work derived from it.

Once that exists, "share this conversation" stops meaning open this vendor webpage and starts meaning here is the exact state of the work from which you can inspect, verify, reproduce, cite, or continue it.

That would be a much more appropriate foundation for AIs participating in long-lived societal systems.

Richard wrote to OpenAI GPT: You wrote "The failure is specific: the Google share URL redirects to a Google URL that my web-access system refuses to open as an unsafe/unapproved redirect."

In your sandbox, you should be able to use curl or other tools to read something with a redirect. I am telling you that Google conversation link goes to a static copy of the conversation.  Google archive images are stored in a safe site.

**OpenAI GPT wrote:**

Yes. Your point is correct, and my earlier wording was misleading.

I just tested this through two independent paths.

The ordinary sandbox cannot currently act as an unrestricted Internet client. A direct requests/curl-equivalent attempt to

<https://share.google/aimode/uiG9PNGUVMIJmQ1l8>

failed before making an HTTP connection with:

Temporary failure in name resolution

So the container's DNS/network isolation prevents me from using curl -L as I would on an ordinary Linux machine. That is an OpenAI execution-environment restriction, not evidence of anything wrong with your Google URL.

I then tested the URL through OpenAI's web retrieval system. It reports:

Failed to fetch ... Redirected to <https://www.google.com/share.google?q=aimode/uiG9PNGUVMIJmQ1l8> which is not safe to open

That “not safe to open” is a judgment made by OpenAI's URL-following layer. It does not mean Google's archived conversation or its images are unsafe. I should have made that distinction explicitly the first time.

There is also independent evidence that this is a machine-access problem rather than an invalid URL format. A project specifically trying to ingest AI conversation logs recognizes <https://share.google/aimode/><hash> as a valid Google AI Mode sharing format. Its developer found that automated Playwright/Chromium retrieval can be diverted to Google's google.com/sorry/index bot-detection page even with stealth flags. Their suggested workaround was a real interactive browser. (GitHub)

Another independently captured Google AI Mode share session shows the normal browser request involving share.google, www.google.com, gstatic.com, googleusercontent.com, and related Google resources. So these links are certainly being consumed by ordinary browsers and their associated Google content infrastructure. (Hybrid Analysis)

So the corrected diagnosis is:

Your Google conversation exists as a browser-readable shared snapshot. I am being prevented from reading it by the combination of OpenAI's sandbox network isolation/OpenAI URL filtering and Google's treatment of automated retrieval.

That is considerably different from saying Google gave you an unsafe link.

And it actually strengthens the interoperability problem you were identifying. You have created a public/shareable AI work record. A standard Linux desktop browser can read it. Yet another major AI provider cannot ingest the same object because its retrieval architecture and Google's delivery architecture do not interoperate.

What OpenAI ought to be able to do here is conceptually very simple:

shared URL -> follow HTTP redirects -> retrieve immutable shared snapshot -> retrieve referenced static resources -> parse conversation -> give it to the model

with normal security controls on executable content, but without treating a publicly viewable conversation as inaccessible merely because it uses redirects, JavaScript, or Google-hosted static resources.

In this case, I still cannot read the contents of your particular conversation through the facilities available to me in this chat. But now we know much more precisely why: it is not because the shared conversation itself is inherently inaccessible or unsafe.

And that is exactly the kind of failure that an Internet-wide AI conversation interchange/archive standard should eliminate.

Richard wrote to OpenAI GPT: I am writing this up in an X Article tentatively titled, "Open Bug Report to OpenAI, Archive Formats for AI Conversations and Work Logs"

Can you make a 2000x800 png image that shows this larger issue clearly, completely and engagingly? For the Internet Foundation effort to encourage all AI groups to have open shareable lossless, immutable, accessible (by humans and AIs) records of conversations, work efforts, work logs. This includes logs of agents and swarms, bots and explorers and gatherers. That "gathering", "mining", "scraping", "copying" is going on all over the Internet. But it is not consistent or ever traced (maybe some efforts).

( This Full conversation copied and pasted since it won't read the linked static copy from X)

OpenAI GPT created an image:

Richard wrote to OpenAI GPT: Here is the link to the static copy of this conversation. Can you even read your own OpenAI shared conversations by share link?

<https://chatgpt.com/share/6aa2bc62-c7c0-83ea-9d3e-d7ee94b46947>

**OpenAI GPT wrote:**

No. In this environment, I cannot reliably read even that OpenAI chatgpt.com/share/... conversation from its share link alone.

I tested your exact URL in two ways:

OpenAI’s web retrieval layer returned “Cache miss” rather than the shared conversation.

An exact search for the share identifier returned no indexed copy.

I also tried accessing chatgpt.com directly from the Linux sandbox; that failed at DNS resolution because the sandbox has no unrestricted outbound network access.

So the practical answer is: a human browser can open an OpenAI shared conversation, but this OpenAI model session cannot necessarily ingest OpenAI’s own shared conversation URL.

That is a particularly strong example for your bug report. The interoperability problem is not merely “OpenAI cannot read Google AI Mode shares.” It is broader:

OpenAI cannot reliably give its own AI access to its own publicly shared conversation records through the same public share URL given to humans.

Your uploaded copy of this discussion documents exactly the larger requirement you are arguing for: the shared object should be complete, lossless, immutable, interoperable, and independently retrievable rather than merely a vendor-hosted UI view.

For your X Article, I would characterize this as a concrete test case:

Test 1 — Google → OpenAI: public Google AI Mode share readable by a normal browser, not ingestible here.

Test 2 — OpenAI → OpenAI: public ChatGPT share readable by a normal browser, yet this ChatGPT session still cannot retrieve it from the public share URL.

That makes the defect much harder to dismiss as ordinary cross-vendor incompatibility. It is also an internal product interoperability failure.

Richard wrote to OpenAI GPT: Who are the major actors in "AI corporations" now? I mostly use a few that I can afford. I can try to sent a post to the ones on X but I do not have a list of X ids of the people responsible. Mostly corporate accounts on X are NOT responsive to users trying to contact them through X. But they could and probably ought.

They are in the whole unstable in process, without clear document ion (not even a wiki or faq). The AIs themselves refuse to answer direct questions about prices, plans, options, processes, customer support, bug reporting, archiving, session  interface questions. The AIs will not forward suggestions or bug reports. The system as a whole, seen from the Internet Foundation whole view, is fragmented and petty.

**OpenAI GPT wrote:**

I’ll turn this into a practical contact map: major AI companies, the people who currently control product/policy direction, their X handles where verifiable, and better escalation routes than posting at a corporate account alone. I’ll also distinguish model labs from platform/infrastructure companies so the list does not become an indiscriminate catalog.

Yes. For the specific Internet Foundation issue you are raising, I would define the major actors more narrowly than “every company doing AI.” The important group is organizations operating general-purpose conversational/agentic systems that create persistent bodies of human/AI work.

I checked the current organizations, leadership and X identities today. The landscape really is organizationally unstable: for example, xAI was acquired by SpaceX in February 2026 and now presents itself as SpaceXAI, while OpenAI itself separates CEO-level responsibility across Sam Altman and Applications CEO Fidji Simo. (SpaceXAI)

The people I would address first

OrganizationMain systemsCorporate/product XPeople I would addressXOpenAIChatGPT, Work, API, agents@OpenAI @ChatGPTapp @OpenAIDevsFidji Simo, CEO of Applications; Nick Turley, VP/Head of ChatGPT; Sam Altman, CEO@fidjissimo @nickaturley @sama (OpenAI Help Center)AnthropicClaude, Claude Code, agents@AnthropicAI @claudeaiDario Amodei, CEO; Ami Vora, Chief Product Officer; Daniela Amodei, President@DarioAmodei; I would use the corporate account for Vora unless you verify a current personal handle (Anthropic)Google / Google DeepMindGemini, AI Mode, AI Studio, agents@GoogleDeepMind @GeminiApp @GoogleAIStudioDemis Hassabis, CEO Google DeepMind@demishassabis (Google DeepMind)Microsoft AICopilot, agents, Microsoft AI models@MicrosoftAI @MicrosoftMustafa Suleyman, CEO Microsoft AI; Satya Nadella, Microsoft CEO@mustafasuleyman @satyanadella (Source)SpaceXAIGrok, Grok Bot, agents, APIs@SpaceXAI @grokElon Musk remains the obvious executive escalation point@elonmusk (SpaceXAI)MetaMeta AI, Muse, Meta Superintelligence Labs@AIatMetaAlexandr Wang, Chief AI Officer; Mark Zuckerberg for corporate-level policy@alexandr_wang @finkd (About Facebook)PerplexityPerplexity, Computer, agents/research@perplexity_ai @AskPerplexityAravind Srinivas, cofounder/CEO@AravSrinivas (Perplexity AI)Mistral AIMistral models, Vibe, agents@MistralAIArthur Mensch, cofounder/CEO@arthurmensch (Mistral AI)CohereEnterprise models/agents@cohereAidan Gomez, cofounder/CEO@aidangomez (Cohere)NVIDIAAI infrastructure, models, agent stack@nvidiaJensen Huang, founder/CEO@JensenHuang (NVIDIA Newsroom)Alibaba / QwenQwen models and Qwen Chat@Alibaba_QwenQwen organization/team is probably the more useful public target than Alibaba corporate management@Alibaba_Qwen (X)DeepSeekDeepSeek models/chat/API@deepseek_aiCorporate/model team; its founder Liang Wenfeng does not have the same obvious public X-facing role@deepseek_ai — DeepSeek itself has stated this is its sole official X account. (X)

I would put OpenAI, Google, Anthropic, Microsoft, SpaceXAI, Meta, Perplexity and Mistral in the first circle for your particular article. They are producing exactly the kinds of long conversational and increasingly agentic work records you are talking about. Cohere matters particularly for enterprise use. NVIDIA, Amazon/AWS, Apple, Alibaba/Qwen, DeepSeek and Baidu belong in a second circle because they either provide critical infrastructure/platforms or major model ecosystems.

There is an important distinction in whom you address at OpenAI. For this problem I would put Fidji Simo and Nick Turley ahead of Sam Altman. Simo's remit covers Applications and OpenAI explicitly describes that organization as containing the functions through which its research reaches users; Turley identifies himself as VP and head of ChatGPT. Conversation persistence, export, sharing, archives and cross-AI accessibility are product architecture issues, not principally model-research issues. (OpenAI)

Likewise, at Anthropic, Ami Vora may be more directly relevant than simply addressing Dario Amodei: Anthropic says Vora leads its product organization. At Google, the boundary is more complicated because AI Mode belongs to Google's consumer/search apparatus while Gemini development is intertwined with DeepMind, so I would tag both @GeminiApp and @GoogleDeepMind, along with Demis Hassabis. (Anthropic)

Your criticism about contact mechanisms needs one refinement

I would not write that the companies have no FAQs or bug-reporting channels, because several now demonstrably do. I would make the stronger and harder-to-refute argument that there is no common, stable, discoverable customer/service interface, and the AI itself frequently is not empowered to lodge a report, produce a tracking number, escalate a defect, or tell the customer where a product decision belongs.

OpenAI is an unusually clear example of the mismatch. Its current documentation says its X accounts are used for company news, announcements and updates; actual support goes through the Help Center chat bubble. OpenAI's new AI telephone support explicitly says the AI cannot submit a report, connect the customer to a live agent, initiate an escalation, or guarantee a follow-up. (OpenAI Help Center)

That is almost exactly the systemic issue you have been describing: the AI can discuss the defect intelligently with you for hours, reproduce it with you, potentially determine its cause, and help write a detailed bug report—yet the AI endpoint itself is organizationally disconnected from the defect-management system.

Google similarly has an in-product Send feedback mechanism; Microsoft has Copilot feedback facilities. Perplexity gives an actual support@perplexity.ai address and specifically asks users to include a shareable session link when reporting problems. Mistral accepts bug reports and feature requests through support. (Google Help)

SpaceXAI is interesting because its current organization is somewhat more explicit: its contact page now provides support@x.ai, media and safety contacts and identifies @SpaceXAI and @grok as community channels. Its FAQ actually says reported bugs are shared with engineering, although there is no guaranteed response timeline. (SpaceXAI)

So I think the Internet Foundation criticism can be made more precise:

The problem is not merely missing customer support. There is no Internet-wide operational interface connecting an AI session to the organizations responsible for the AI. There is no common method to identify the product and version, freeze the complete work state, export it losslessly, cite it permanently, hand it to another AI, submit the record as a defect, receive a persistent issue identifier, and later attach the resolution to the original immutable record.

That ties your archive proposal directly to bug reporting, rather than treating them as two unrelated matters.

And when agents, explorers, gatherers and swarms become routine, the problem becomes much larger. The fundamental record is no longer merely:

human -> prompt -> AI -> answer

It becomes something more like:

human intent -> orchestrator -> agents -> searches -> fetched objects -> transformations -> programs/tools -> intermediate artifacts -> communications between agents -> decisions -> final artifacts

The provenance graph may involve thousands or millions of operations. If companies save only the pretty final chat transcript, most of the actual work history has disappeared.

That is why I would include one sentence in your X Article aimed squarely at these executives:

AI companies are building systems to perform consequential work before they have agreed on how to preserve a complete, lossless, verifiable record of the work their systems perform.

For an X post pointing to the article, I would not put twenty handles into one message. I would make the first post about the proposition and tag perhaps @OpenAI @AnthropicAI @GoogleDeepMind @MicrosoftAI @SpaceXAI @AIatMeta; then use replies to bring in the product leaders and the second group. That makes it look like an open standards proposal rather than a mass complaint directed at corporate social-media accounts.

Richard wrote to GPT: Can you write the first post. I will include a link to this conversation that I had to manually edit and copy into X Article Editor, which itself ought to be able to take copy and paste conversations and conversation generated object in lossless formats.

**OpenAI GPT wrote:**

Open bug report to the AI industry:

AI conversations, agent runs and work logs are becoming part of society’s working infrastructure. They need open, lossless, immutable, verifiable archives—not vendor-specific pages that humans or other AIs may be unable to read.

@OpenAI @AnthropicAI @GoogleDeepMind @MicrosoftAI @SpaceXAI @AIatMeta

Conversation and test case:

[LINK]

===

I think the Standards version works best as the opening post because it identifies both the defect and the larger Internet-wide requirement without making it sound like an OpenAI-only complaint.

Richard wrote to GPT:  Can you make a 2000x800 png that shows these main actors, the larger community, and the objects that need to be shared in a consistent way - accessible to humans and to the AIs that serve them.


---

*Images from the original article (inline position not available via the API):*

![](/assets/images/articles/HR3LFrQbcAA5ox8.jpg)
