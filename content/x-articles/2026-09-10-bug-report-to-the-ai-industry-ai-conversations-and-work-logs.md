---
title: "Bug Report to The AI Industry, AI Conversations and Work Logs"
date: '2026-09-10T09:47:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2098060697573712024
platform: x
source: x-article
format: x-content-state-html
tags:
- writing
- research
- ai-collaboration
read_time: 20 min read
cover_image: /assets/images/articles/HR3OspzbcAIX2M4.jpg
published_at_utc: '2026-09-10T14:47:04.000Z'
---

<p class="x-unstyled"><strong>Full conversation with OpenAI GPT: </strong><br>
<a href="https://chatgpt.com/share/6aa2c292-6174-83ea-87fd-efeeb4bbd63c" target="_blank" rel="noopener">https://chatgpt.com/share/6aa2c292-6174-83ea-87fd-efeeb4bbd63c</a><br>
<br>
<strong>Richard wrote to OpenAI GPT: </strong>Can you read this conversation I had with Google Search AI Mode this morning? Are you able to read it based on the shared link Google provides?  Or are you blocked?</p>

<p class="x-unstyled"><a href="https://share.google/aimode/uiG9PNGUVMIJmQ1l8" target="_blank" rel="noopener">https://share.google/aimode/uiG9PNGUVMIJmQ1l8</a></p>

<p class="x-unstyled"><strong>OpenAI GPT wrote:</strong></p>

<p class="x-unstyled">I tried the shared Google AI Mode link directly. In this environment, I am blocked from reading the conversation through that link.</p>

<p class="x-unstyled">The failure is specific: the Google share URL redirects to a Google URL that my web-access system refuses to open as an unsafe/unapproved redirect. I also searched for the exact share URL, and it is not publicly indexed, so I cannot recover the conversation that way.</p>

<p class="x-unstyled">So, for this particular link, <strong>I cannot currently read the conversation from the Google shared-link mechanism alone</strong>.</p>

<p class="x-unstyled">If you paste the conversation here, or save/upload it as text, Markdown, PDF, or HTML, I can read the whole thing and work from it. This is the same practical workaround that has worked well for your other Google AI Mode conversations.</p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT: </strong>The share links of all the AIs are supposed to be a permanent method for sharing conversations (work sessions, discussions, logs of interactions). But it is not working because groups like OpenAI, SpaceX, MicroSoft and others -- who make AIs with share links are not cooperating Internet wide to make it actually work. Conversations get long, and a conversation with one AI often has to be read by another AI to continue or verify or extend a larger effort.  </p>

<p class="x-unstyled">There is no permanent open format for the full lossless content of conversations. There is no reliable lossless complete download method for conversation content in any AI.</p>

<p class="x-unstyled"><strong>OpenAI GPT wrote:</strong></p>

<p class="x-unstyled">Yes. I think your criticism is technically well founded, with one qualification: the vendors generally <strong>do not actually promise permanence</strong>. Their current documentation describes shared conversations primarily as revocable snapshots hosted by the vendor. That is substantially weaker than a permanent Internet object.</p>

<p class="x-unstyled">Google says an AI Mode shared link contains the thread as it existed when shared; later private follow-ups are not added. More importantly, the owner can delete the public link, and deleting the underlying thread eventually removes the shared content. (<a href="https://support.google.com/websearch/answer/16517651?co=GENIE.Platform%3DDesktop&amp;hl=en&amp;utm_source=chatgpt.com" target="_blank" rel="noopener">Google Help</a>) Microsoft describes Copilot sharing similarly: a snapshot is created, and stopping sharing or deleting the original conversation can make the link cease working. (<a href="https://support.microsoft.com/en-us/microsoft-365-copilot/share-conversations-responses-in-microsoft-copilot?utm_source=chatgpt.com" target="_blank" rel="noopener">Microsoft Support</a>) OpenAI&#x27;s personal ChatGPT shared links are also snapshots; deleting the underlying conversation removes its shared link. (<a href="https://help.openai.com/en/articles/7925741-chatgpt-shared-links-faq/?utm_source=chatgpt.com" target="_blank" rel="noopener">OpenAI Help Center</a>)</p>

<p class="x-unstyled">So these URLs are better characterized as <strong>vendor-hosted views into temporarily published conversation state</strong>, rather than archival Internet identifiers.</p>

<p class="x-unstyled">And the failure we just encountered is an especially good demonstration. You published a Google AI Mode conversation specifically so another person—or another AI—could read it. My OpenAI environment can navigate much of the public Web, yet it could not reliably traverse Google&#x27;s sharing mechanism. A normal human browser can apparently display the page, but machine-to-machine consumption fails. That means the page is not functioning as a general Internet information resource.</p>

<p class="x-unstyled">There are really three separate requirements being conflated today: <strong>sharing</strong>, <strong>exporting</strong>, and <strong>archiving/interchange</strong>. Sharing provides a URL for people using browsers. Exporting lets an account owner obtain some representation of their account data. Archiving/interchange would mean that twenty years from now—or five minutes later from another AI—an independent program could retrieve, verify, parse, reconstruct and continue the conversation without needing the original vendor&#x27;s application.</p>

<p class="x-unstyled">OpenAI does provide account export, for example, including conversation history and conversations.json; shared-link metadata can also be included. (<a href="https://help.openai.com/en/articles/7943616-data-export-are-my-shared-links-included-when-i-export-my-data-from-chatgpt%2525252525252525252525252525252525252525252525252525252525252523.ejs?utm_source=chatgpt.com" target="_blank" rel="noopener">OpenAI Help Center</a>) That is useful, so I would not make the absolute statement that <strong>no AI has any complete download method</strong>. But it does not solve the problem you are describing. It is an OpenAI account-data representation, not a vendor-independent conversation standard, and a bulk account export is quite different from clicking <strong>Download lossless conversation</strong> on one research session.</p>

<p class="x-unstyled">The missing object should look more like an <strong>AI Conversation Archive</strong> than an HTML page. A lossless public version should preserve the exact human-visible work product: every user message and AI response; ordering and UTC timestamps; edits, regenerations and branches; mathematical notation; tables; code; citations and source URLs; images, audio and video; uploaded and generated files; file names and MIME types; model/provider identification; relevant generation/settings metadata; stable identifiers for every turn and attachment; and cryptographic hashes so that copies can be verified. Where an AI retrieved external material during the conversation, provenance should say what resource was used and when. “Lossless” need not mean exposing private model chain-of-thought, security credentials or internal system material that was never part of the shared conversation.</p>

<p class="x-unstyled">Importantly, much of the infrastructure already exists. WARC was explicitly designed to aggregate Web resources and associated metadata into archival files and can contain arbitrary binary resources. (<a href="https://www.loc.gov/preservation/digital/formats/fdd/fdd000236.shtml?utm_source=chatgpt.com" target="_blank" rel="noopener">The Library of Congress</a>) W3C PROV was designed specifically for interoperable provenance—representing entities, activities, agents, derivation and versioning across heterogeneous systems. (<a href="https://www.w3.org/TR/prov-primer/?utm_source=chatgpt.com" target="_blank" rel="noopener">W3C</a>) So there is no need for Google, OpenAI, Microsoft, xAI, Anthropic and others to invent every piece independently.</p>

<p class="x-unstyled">I think the architecture should actually have <strong>two representations of the same conversation</strong>. One is a simple, durable human-readable representation—UTF-8 text/HTML with ordinary URLs, requiring essentially nothing proprietary. The second is the lossless machine-readable archive containing the transcript, relationships, provenance and original binary objects. Both should carry the same globally persistent conversation identifier and content hashes.</p>

<p class="x-unstyled">Then your Google link could conceptually expose something like:</p>

<p class="x-unstyled"><strong>View conversation</strong> → Google&#x27;s attractive interactive page<br>
<strong>Download original</strong> → complete lossless archive<br>
<strong>Plain transcript</strong> → universally readable representation<br>
<strong>Machine interface</strong> → deterministic retrieval by another AI or program</p>

<p class="x-unstyled">The crucial requirement is that <strong>the archive is not owned by the rendering application</strong>. You should be able to copy it onto your own server, Internet Archive, institutional repository, personal disk, IPFS-like content store, or another AI provider, and the object should remain the same object.</p>

<p class="x-unstyled">This also intersects directly with the larger Internet architecture you have been discussing. A conversation is not merely a sequence of strings. It contains entities, equations, datasets, files, sources, assertions, disagreements, generated artifacts and relationships among them. If those relationships receive persistent identifiers, one AI&#x27;s work session becomes something another AI can <strong>continue rather than merely paraphrase</strong>.</p>

<p class="x-unstyled">The present situation amounts to <strong>AI application silos sitting on top of an Internet that was originally designed for interoperable resources</strong>. Each company has implemented “Share” as a product feature. What is missing is the Internet protocol-level idea:</p>

<blockquote><p><strong>A conversation is a portable, independently preservable Internet object—not a page belonging to an AI vendor.</strong></p></blockquote>

<p class="x-unstyled">That distinction is considerably larger than the inconvenience we encountered with your Google link this morning. It affects reproducibility of research, citation, education, scientific records, collaboration among humans and AIs, and eventually the historical record of a substantial fraction of human intellectual work.</p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT:  </strong>It is exactly snapshots, lossless immutable archives of work in progress, that are needed. They confuse browsing and chat and vibe clicking with serious efforts to maintain and operate critical systems in society. Firms, enterprises, global networks, global system need immutable records. If AI companies are going to step up to enterprise and systemic use, they need to know and follow systemic rules -- for open reliable verifiable lossless accessible complete records of work done.</p>

<p class="x-unstyled"><strong>OpenAI GPT wrote:</strong></p>

<p class="x-unstyled">Yes. The key distinction is that an <strong>immutable snapshot is not merely a transcript</strong>. It is a recorded state of work at a particular point in an evolving process.</p>

<p class="x-unstyled">For serious scientific, engineering, financial, medical, governmental, infrastructure, or enterprise work, that snapshot has to survive independently of whatever conversational interface produced it. The AI vendor&#x27;s UI is incidental. The record is the important object.</p>

<p class="x-unstyled">A credible systemic AI record should therefore have several properties at once:</p>

<ul>
  <li><strong>Immutable:</strong> once a snapshot is issued, its bytes do not change.</li>
  <li><strong>Complete:</strong> messages, files, images, equations, tool outputs, citations, generated artifacts, and relevant metadata are included.</li>
  <li><strong>Lossless:</strong> original representations are preserved rather than being reduced to screenshots, rendered HTML, JPEGs, summaries, or copied text.</li>
  <li><strong>Content-addressed:</strong> a cryptographic hash identifies exactly what was recorded.</li>
  <li><strong>Timestamped:</strong> preferably with independent timestamp verification rather than only a vendor database field.</li>
  <li><strong>Signed:</strong> the producing organization can cryptographically attest that it created that particular record.</li>
  <li><strong>Version-linked:</strong> later work points explicitly to the snapshot from which it continued.</li>
  <li><strong>Openly specified:</strong> another implementation can parse and verify the record without obtaining permission from the original AI company.</li>
  <li><strong>Self-contained where possible:</strong> referenced attachments and generated artifacts travel with it rather than becoming dead URLs.</li>
  <li><strong>Provenanced:</strong> sources, retrieval times, transformations, programs, models, and externally supplied materials are distinguishable.</li>
  <li><strong>Replicable:</strong> copies stored by several organizations remain byte-identical and independently verifiable.</li>
  <li><strong>Accessible:</strong> human-readable views and machine-readable structures are both available.</li>
  <li><strong>Permission-separable:</strong> changing who may access a record does not silently modify the record itself.</li>
</ul>

<p class="x-unstyled">That last point is important. <strong>Immutability and public availability are different things.</strong> A confidential engineering conversation may need to remain immutable for thirty years without being publicly readable. Authorization can change; the archived object should not.</p>

<p class="x-unstyled">Likewise, correction should not mean alteration. If an AI gave a wrong answer at 09:17 and someone discovered the error at 10:03, the 09:17 record should remain exactly what it was. The correction becomes another signed object referring to the earlier one:</p>

<p class="x-unstyled">Snapshot A -&gt; Correction B -&gt; Revised analysis C -&gt; Operational decision D</p>

<p class="x-unstyled">That gives you an actual history rather than the modern Web pattern in which a page quietly changes underneath the same URL.</p>

<p class="x-unstyled">This also resolves the conflict with privacy and redaction. If information later has to be withheld, the original controlled archive can remain intact while a <strong>new redacted derivative</strong> is produced with a manifest saying what transformation was performed. The public copy and the authoritative record are then not falsely represented as identical.</p>

<p class="x-unstyled">For AI work, I would also distinguish at least four classes of information in the archive:</p>

<p class="x-unstyled"><strong>Human-visible record</strong> — everything participants actually saw.</p>

<p class="x-unstyled"><strong>Referenced evidence</strong> — documents, URLs, datasets, sensor data and other materials used in producing the work.</p>

<p class="x-unstyled"><strong>Execution record</strong> — externally consequential tool actions, programs run, calculations, database queries and generated artifacts.</p>

<p class="x-unstyled"><strong>System provenance</strong> — provider, model designation, software/version identifiers, relevant configuration and other information necessary to interpret or reproduce the work, while excluding private security material and hidden internal reasoning that was never part of the work product.</p>

<p class="x-unstyled">The archive should not depend on the vendor preserving a particular model indefinitely. If OpenAI, Google or xAI disappeared, an institution holding the archive should still be able to establish:</p>

<p class="x-unstyled"><strong>what was supplied, what was returned, what resources were used, what files resulted, when it happened, and whether anything has subsequently changed.</strong></p>

<p class="x-unstyled">That is the level at which &quot;AI for enterprise&quot; becomes meaningfully different from a consumer chat product.</p>

<p class="x-unstyled">And I agree with your broader point about the category error. Much contemporary AI product design treats sessions as ephemeral interaction: search, browse, chat, regenerate, branch, click, share a page. Those affordances are useful, but they come from <strong>consumer interface design</strong>. Operating a power grid, maintaining a scientific observatory, designing an aircraft, administering a global supply chain, maintaining a national statistics system, or coordinating a decades-long research program belongs to a different tradition: configuration control, audit trails, provenance, reproducibility, records management and institutional memory.</p>

<p class="x-unstyled">The Internet-scale version therefore needs something stronger than each company adding a better <strong>Export</strong> button.</p>

<p class="x-unstyled">It needs a common rule roughly equivalent to:</p>

<blockquote><p><strong>Every significant AI work state can be frozen as a complete, lossless, immutable, independently verifiable object, copied anywhere, interpreted without the originating vendor, and explicitly linked to all subsequent work derived from it.</strong></p></blockquote>

<p class="x-unstyled">Once that exists, &quot;share this conversation&quot; stops meaning <em>open this vendor webpage</em> and starts meaning <em>here is the exact state of the work from which you can inspect, verify, reproduce, cite, or continue it</em>.</p>

<p class="x-unstyled">That would be a much more appropriate foundation for AIs participating in long-lived societal systems.</p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT: </strong>You wrote &quot;The failure is specific: the Google share URL redirects to a Google URL that my web-access system refuses to open as an unsafe/unapproved redirect.&quot;</p>

<p class="x-unstyled">In your sandbox, you should be able to use curl or other tools to read something with a redirect. I am telling you that Google conversation link goes to a static copy of the conversation.  Google archive images are stored in a safe site.</p>

<p class="x-unstyled"><strong>OpenAI GPT wrote:</strong></p>

<p class="x-unstyled">Yes. Your point is correct, and my earlier wording was misleading.</p>

<p class="x-unstyled">I just tested this through two independent paths.</p>

<p class="x-unstyled">The ordinary sandbox cannot currently act as an unrestricted Internet client. A direct requests/curl-equivalent attempt to</p>

<p class="x-unstyled"><a href="https://share.google/aimode/uiG9PNGUVMIJmQ1l8" target="_blank" rel="noopener">https://share.google/aimode/uiG9PNGUVMIJmQ1l8</a></p>

<p class="x-unstyled">failed before making an HTTP connection with:</p>

<p class="x-unstyled">Temporary failure in name resolution</p>

<p class="x-unstyled">So the container&#x27;s DNS/network isolation prevents me from using curl -L as I would on an ordinary Linux machine. That is an <strong>OpenAI execution-environment restriction</strong>, not evidence of anything wrong with your Google URL.</p>

<p class="x-unstyled">I then tested the URL through OpenAI&#x27;s web retrieval system. It reports:</p>

<blockquote><p>Failed to fetch ... Redirected to <a href="https://www.google.com/share.google?q=aimode/uiG9PNGUVMIJmQ1l8" target="_blank" rel="noopener">https://www.google.com/share.google?q=aimode/uiG9PNGUVMIJmQ1l8</a> which is not safe to open</p></blockquote>

<p class="x-unstyled">That “not safe to open” is a judgment made by OpenAI&#x27;s URL-following layer. <strong>It does not mean Google&#x27;s archived conversation or its images are unsafe.</strong> I should have made that distinction explicitly the first time.</p>

<p class="x-unstyled">There is also independent evidence that this is a machine-access problem rather than an invalid URL format. A project specifically trying to ingest AI conversation logs recognizes <a href="https://share.google/aimode/" target="_blank" rel="noopener">https://share.google/aimode/</a>&lt;hash&gt; as a valid Google AI Mode sharing format. Its developer found that automated Playwright/Chromium retrieval can be diverted to Google&#x27;s <a href="https://google.com/sorry/index" target="_blank" rel="noopener">google.com/sorry/index</a> bot-detection page even with stealth flags. Their suggested workaround was a real interactive browser. (<a href="https://github.com/chaz-clark/canvas-toolbox/issues/52?utm_source=chatgpt.com" target="_blank" rel="noopener">GitHub</a>)</p>

<p class="x-unstyled">Another independently captured Google AI Mode share session shows the normal browser request involving <a href="https://share.google" target="_blank" rel="noopener">share.google</a>, <a href="https://www.google.com" target="_blank" rel="noopener">www.google.com</a>, <a href="https://gstatic.com" target="_blank" rel="noopener">gstatic.com</a>, <a href="https://googleusercontent.com" target="_blank" rel="noopener">googleusercontent.com</a>, and related Google resources. So these links are certainly being consumed by ordinary browsers and their associated Google content infrastructure. (<a href="https://hybrid-analysis.com/sample/de29a49a482ad0fcfce41ef6b806cdf37ae36a38e43596a488fd8010a3726456/698e5bc0c76224ec610c82ab?utm_source=chatgpt.com" target="_blank" rel="noopener">Hybrid Analysis</a>)</p>

<p class="x-unstyled">So the corrected diagnosis is:</p>

<p class="x-unstyled"><strong>Your Google conversation exists as a browser-readable shared snapshot. I am being prevented from reading it by the combination of OpenAI&#x27;s sandbox network isolation/OpenAI URL filtering and Google&#x27;s treatment of automated retrieval.</strong></p>

<p class="x-unstyled">That is considerably different from saying <em>Google gave you an unsafe link</em>.</p>

<p class="x-unstyled">And it actually strengthens the interoperability problem you were identifying. You have created a public/shareable AI work record. A standard Linux desktop browser can read it. Yet another major AI provider cannot ingest the same object because its retrieval architecture and Google&#x27;s delivery architecture do not interoperate.</p>

<p class="x-unstyled">What OpenAI ought to be able to do here is conceptually very simple:</p>

<p class="x-unstyled">shared URL -&gt; follow HTTP redirects -&gt; retrieve immutable shared snapshot -&gt; retrieve referenced static resources -&gt; parse conversation -&gt; give it to the model</p>

<p class="x-unstyled">with normal security controls on executable content, but <strong>without treating a publicly viewable conversation as inaccessible merely because it uses redirects, JavaScript, or Google-hosted static resources</strong>.</p>

<p class="x-unstyled">In this case, I still cannot read the contents of your particular conversation through the facilities available to me in this chat. But now we know much more precisely <strong>why</strong>: it is not because the shared conversation itself is inherently inaccessible or unsafe.</p>

<p class="x-unstyled">And that is exactly the kind of failure that an Internet-wide AI conversation interchange/archive standard should eliminate.</p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT: </strong>I am writing this up in an X Article tentatively titled, &quot;Open Bug Report to OpenAI, Archive Formats for AI Conversations and Work Logs&quot;</p>

<p class="x-unstyled">Can you make a 2000x800 png image that shows this larger issue clearly, completely and engagingly? For the Internet Foundation effort to encourage all AI groups to have open shareable lossless, immutable, accessible (by humans and AIs) records of conversations, work efforts, work logs. This includes logs of agents and swarms, bots and explorers and gatherers. That &quot;gathering&quot;, &quot;mining&quot;, &quot;scraping&quot;, &quot;copying&quot; is going on all over the Internet. But it is not consistent or ever traced (maybe some efforts).<br>
<br>
( This Full conversation copied and pasted since it won&#x27;t read the linked static copy from X)</p>

<p class="x-unstyled"><strong>OpenAI GPT created an image:</strong></p>

<figure class="x-media"><a href="/assets/images/articles/HR3LFrQbcAA5ox8.jpg"><img src="/assets/images/articles/HR3LFrQbcAA5ox8.jpg" width="1983" height="793" alt="" loading="lazy"></a></figure>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT: </strong>Here is the link to the static copy of this conversation. Can you even read your own OpenAI shared conversations by share link?</p>

<p class="x-unstyled"><a href="https://chatgpt.com/share/6aa2bc62-c7c0-83ea-9d3e-d7ee94b46947" target="_blank" rel="noopener">https://chatgpt.com/share/6aa2bc62-c7c0-83ea-9d3e-d7ee94b46947</a><br>
<br>
<strong>OpenAI GPT wrote: </strong></p>

<p class="x-unstyled">No. In this environment, I cannot reliably read even that OpenAI <a href="https://chatgpt.com/share/" target="_blank" rel="noopener">chatgpt.com/share/</a>... conversation from its share link alone.</p>

<p class="x-unstyled">I tested your exact URL in two ways:</p>

<ul>
  <li>OpenAI’s web retrieval layer returned <strong>“Cache miss”</strong> rather than the shared conversation.</li>
  <li>An exact search for the share identifier returned no indexed copy.</li>
  <li>I also tried accessing <a href="https://chatgpt.com" target="_blank" rel="noopener">chatgpt.com</a> directly from the Linux sandbox; that failed at DNS resolution because the sandbox has no unrestricted outbound network access.</li>
</ul>

<p class="x-unstyled">So the practical answer is: <strong>a human browser can open an OpenAI shared conversation, but this OpenAI model session cannot necessarily ingest OpenAI’s own shared conversation URL.</strong></p>

<p class="x-unstyled">That is a particularly strong example for your bug report. The interoperability problem is not merely “OpenAI cannot read Google AI Mode shares.” It is broader:</p>

<blockquote><p><strong>OpenAI cannot reliably give its own AI access to its own publicly shared conversation records through the same public share URL given to humans.</strong></p></blockquote>

<p class="x-unstyled">Your uploaded copy of this discussion documents exactly the larger requirement you are arguing for: the shared object should be complete, lossless, immutable, interoperable, and independently retrievable rather than merely a vendor-hosted UI view.</p>

<p class="x-unstyled">For your X Article, I would characterize this as a concrete test case:</p>

<p class="x-unstyled"><strong>Test 1 — Google → OpenAI:</strong> public Google AI Mode share readable by a normal browser, not ingestible here.</p>

<p class="x-unstyled"><strong>Test 2 — OpenAI → OpenAI:</strong> public ChatGPT share readable by a normal browser, yet this ChatGPT session still cannot retrieve it from the public share URL.</p>

<p class="x-unstyled">That makes the defect much harder to dismiss as ordinary cross-vendor incompatibility. It is also an <strong>internal product interoperability failure</strong>.</p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT: </strong>Who are the major actors in &quot;AI corporations&quot; now? I mostly use a few that I can afford. I can try to sent a post to the ones on X but I do not have a list of X ids of the people responsible. Mostly corporate accounts on X are NOT responsive to users trying to contact them through X. But they could and probably ought.</p>

<p class="x-unstyled">They are in the whole unstable in process, without clear document ion (not even a wiki or faq). The AIs themselves refuse to answer direct questions about prices, plans, options, processes, customer support, bug reporting, archiving, session  interface questions. The AIs will not forward suggestions or bug reports. The system as a whole, seen from the Internet Foundation whole view, is fragmented and petty.</p>

<p class="x-unstyled"><strong>OpenAI GPT wrote: </strong></p>

<p class="x-unstyled">I’ll turn this into a practical contact map: major AI companies, the people who currently control product/policy direction, their X handles where verifiable, and better escalation routes than posting at a corporate account alone. I’ll also distinguish model labs from platform/infrastructure companies so the list does not become an indiscriminate catalog.</p>

<p class="x-unstyled">Yes. For the specific Internet Foundation issue you are raising, I would define the <strong>major actors</strong> more narrowly than “every company doing AI.” The important group is organizations operating general-purpose conversational/agentic systems that create persistent bodies of human/AI work.</p>

<p class="x-unstyled">I checked the current organizations, leadership and X identities today. The landscape really is organizationally unstable: for example, xAI was acquired by SpaceX in February 2026 and now presents itself as <strong>SpaceXAI</strong>, while OpenAI itself separates CEO-level responsibility across Sam Altman and Applications CEO Fidji Simo. (<a href="https://x.ai/news/xai-joins-spacex?utm_source=chatgpt.com" target="_blank" rel="noopener">SpaceXAI</a>)</p>

<p class="x-unstyled">The people I would address first</p>

<p class="x-unstyled">OrganizationMain systemsCorporate/product XPeople I would addressX<strong>OpenAI</strong>ChatGPT, Work, API, agents@OpenAI @ChatGPTapp @OpenAIDevs<strong>Fidji Simo</strong>, CEO of Applications; <strong>Nick Turley</strong>, VP/Head of ChatGPT; <strong>Sam Altman</strong>, CEO@fidjissimo @nickaturley @sama (<a href="https://help.openai.com/en/articles/11725090-verifying-communications-from-openai?utm_source=chatgpt.com" target="_blank" rel="noopener">OpenAI Help Center</a>)<strong>Anthropic</strong>Claude, Claude Code, agents@AnthropicAI @claudeai<strong>Dario Amodei</strong>, CEO; <strong>Ami Vora</strong>, Chief Product Officer; Daniela Amodei, President@DarioAmodei; I would use the corporate account for Vora unless you verify a current personal handle (<a href="https://www.anthropic.com/company/leadership?utm_source=chatgpt.com" target="_blank" rel="noopener">Anthropic</a>)<strong>Google / Google DeepMind</strong>Gemini, AI Mode, AI Studio, agents@GoogleDeepMind @GeminiApp @GoogleAIStudio<strong>Demis Hassabis</strong>, CEO Google DeepMind@demishassabis (<a href="https://deepmind.google/about/?utm_source=chatgpt.com" target="_blank" rel="noopener">Google DeepMind</a>)<strong>Microsoft AI</strong>Copilot, agents, Microsoft AI models@MicrosoftAI @Microsoft<strong>Mustafa Suleyman</strong>, CEO Microsoft AI; <strong>Satya Nadella</strong>, Microsoft CEO@mustafasuleyman @satyanadella (<a href="https://news.microsoft.com/build-2026/?utm_source=chatgpt.com" target="_blank" rel="noopener">Source</a>)<strong>SpaceXAI</strong>Grok, Grok Bot, agents, APIs@SpaceXAI @grok<strong>Elon Musk</strong> remains the obvious executive escalation point@elonmusk (<a href="https://x.ai/legal/faq?utm_source=chatgpt.com" target="_blank" rel="noopener">SpaceXAI</a>)<strong>Meta</strong>Meta AI, Muse, Meta Superintelligence Labs@AIatMeta<strong>Alexandr Wang</strong>, Chief AI Officer; Mark Zuckerberg for corporate-level policy@alexandr_wang @finkd (<a href="https://about.fb.com/news/2025/10/teen-ai-safety-approach/amp/?utm_source=chatgpt.com" target="_blank" rel="noopener">About Facebook</a>)<strong>Perplexity</strong>Perplexity, Computer, agents/research@perplexity_ai @AskPerplexity<strong>Aravind Srinivas</strong>, cofounder/CEO@AravSrinivas (<a href="https://www.perplexity.ai/en-GB/hub/legal/korea-billing-consumer-information?utm_source=chatgpt.com" target="_blank" rel="noopener">Perplexity AI</a>)<strong>Mistral AI</strong>Mistral models, Vibe, agents@MistralAI<strong>Arthur Mensch</strong>, cofounder/CEO@arthurmensch (<a href="https://mistral.ai/about/?utm_source=chatgpt.com" target="_blank" rel="noopener">Mistral AI</a>)<strong>Cohere</strong>Enterprise models/agents@cohere<strong>Aidan Gomez</strong>, cofounder/CEO@aidangomez (<a href="https://cohere.com/about?utm_source=chatgpt.com" target="_blank" rel="noopener">Cohere</a>)<strong>NVIDIA</strong>AI infrastructure, models, agent stack@nvidia<strong>Jensen Huang</strong>, founder/CEO@JensenHuang (<a href="https://nvidianews.nvidia.com/bios/jensen-huang?utm_source=chatgpt.com" target="_blank" rel="noopener">NVIDIA Newsroom</a>)<strong>Alibaba / Qwen</strong>Qwen models and Qwen Chat@Alibaba_QwenQwen organization/team is probably the more useful public target than Alibaba corporate management@Alibaba_Qwen (<a href="https://x.com/Alibaba_Qwen/status/1939553252166836457?utm_source=chatgpt.com" target="_blank" rel="noopener">X</a>)<strong>DeepSeek</strong>DeepSeek models/chat/API@deepseek_aiCorporate/model team; its founder Liang Wenfeng does not have the same obvious public X-facing role@deepseek_ai — DeepSeek itself has stated this is its sole official X account. (<a href="https://x.com/PANews/status/1885162211930451988?utm_source=chatgpt.com" target="_blank" rel="noopener">X</a>)</p>

<p class="x-unstyled">I would put <strong>OpenAI, Google, Anthropic, Microsoft, SpaceXAI, Meta, Perplexity and Mistral</strong> in the first circle for your particular article. They are producing exactly the kinds of long conversational and increasingly agentic work records you are talking about. Cohere matters particularly for enterprise use. NVIDIA, Amazon/AWS, Apple, Alibaba/Qwen, DeepSeek and Baidu belong in a second circle because they either provide critical infrastructure/platforms or major model ecosystems.</p>

<p class="x-unstyled">There is an important distinction in whom you address at OpenAI. For this problem I would put <strong>Fidji Simo and Nick Turley ahead of Sam Altman</strong>. Simo&#x27;s remit covers Applications and OpenAI explicitly describes that organization as containing the functions through which its research reaches users; Turley identifies himself as VP and head of ChatGPT. Conversation persistence, export, sharing, archives and cross-AI accessibility are product architecture issues, not principally model-research issues. (<a href="https://openai.com/index/leadership-expansion-with-fidji-simo/?utm_source=chatgpt.com" target="_blank" rel="noopener">OpenAI</a>)</p>

<p class="x-unstyled">Likewise, at Anthropic, <strong>Ami Vora</strong> may be more directly relevant than simply addressing Dario Amodei: Anthropic says Vora leads its product organization. At Google, the boundary is more complicated because AI Mode belongs to Google&#x27;s consumer/search apparatus while Gemini development is intertwined with DeepMind, so I would tag both @GeminiApp and @GoogleDeepMind, along with Demis Hassabis. (<a href="https://www.anthropic.com/company/leadership?utm_source=chatgpt.com" target="_blank" rel="noopener">Anthropic</a>)</p>

<p class="x-unstyled">Your criticism about contact mechanisms needs one refinement</p>

<p class="x-unstyled">I would not write that the companies have <em>no</em> FAQs or bug-reporting channels, because several now demonstrably do. I would make the stronger and harder-to-refute argument that there is <strong>no common, stable, discoverable customer/service interface</strong>, and the AI itself frequently is not empowered to lodge a report, produce a tracking number, escalate a defect, or tell the customer where a product decision belongs.</p>

<p class="x-unstyled">OpenAI is an unusually clear example of the mismatch. Its current documentation says its X accounts are used for company news, announcements and updates; actual support goes through the Help Center chat bubble. OpenAI&#x27;s new AI telephone support explicitly says the AI <strong>cannot submit a report, connect the customer to a live agent, initiate an escalation, or guarantee a follow-up</strong>. (<a href="https://help.openai.com/en/articles/11725090-verifying-communications-from-openai?utm_source=chatgpt.com" target="_blank" rel="noopener">OpenAI Help Center</a>)</p>

<p class="x-unstyled">That is almost exactly the systemic issue you have been describing: the AI can discuss the defect intelligently with you for hours, reproduce it with you, potentially determine its cause, and help write a detailed bug report—yet the AI endpoint itself is organizationally disconnected from the defect-management system.</p>

<p class="x-unstyled">Google similarly has an in-product <strong>Send feedback</strong> mechanism; Microsoft has Copilot feedback facilities. Perplexity gives an actual support@perplexity.ai address and specifically asks users to include a shareable session link when reporting problems. Mistral accepts bug reports and feature requests through support. (<a href="https://support.google.com/gemini/answer/13275746?utm_source=chatgpt.com" target="_blank" rel="noopener">Google Help</a>)</p>

<p class="x-unstyled">SpaceXAI is interesting because its current organization is somewhat more explicit: its contact page now provides support@x.ai, media and safety contacts and identifies @SpaceXAI and @grok as community channels. Its FAQ actually says reported bugs are shared with engineering, although there is no guaranteed response timeline. (<a href="https://x.ai/contact?utm_source=chatgpt.com" target="_blank" rel="noopener">SpaceXAI</a>)</p>

<p class="x-unstyled">So I think the Internet Foundation criticism can be made more precise:</p>

<blockquote><p><strong>The problem is not merely missing customer support. There is no Internet-wide operational interface connecting an AI session to the organizations responsible for the AI. There is no common method to identify the product and version, freeze the complete work state, export it losslessly, cite it permanently, hand it to another AI, submit the record as a defect, receive a persistent issue identifier, and later attach the resolution to the original immutable record.</strong></p></blockquote>

<p class="x-unstyled">That ties your archive proposal directly to bug reporting, rather than treating them as two unrelated matters.</p>

<p class="x-unstyled">And when agents, explorers, gatherers and swarms become routine, the problem becomes much larger. The fundamental record is no longer merely:</p>

<p class="x-unstyled">human -&gt; prompt -&gt; AI -&gt; answer</p>

<p class="x-unstyled">It becomes something more like:</p>

<p class="x-unstyled">human intent -&gt; orchestrator -&gt; agents -&gt; searches -&gt; fetched objects -&gt; transformations -&gt; programs/tools -&gt; intermediate artifacts -&gt; communications between agents -&gt; decisions -&gt; final artifacts</p>

<p class="x-unstyled">The provenance graph may involve thousands or millions of operations. If companies save only the pretty final chat transcript, <strong>most of the actual work history has disappeared</strong>.</p>

<p class="x-unstyled">That is why I would include one sentence in your X Article aimed squarely at these executives:</p>

<blockquote><p><strong>AI companies are building systems to perform consequential work before they have agreed on how to preserve a complete, lossless, verifiable record of the work their systems perform.</strong></p></blockquote>

<p class="x-unstyled">For an X post pointing to the article, I would not put twenty handles into one message. I would make the first post about the proposition and tag perhaps @OpenAI @AnthropicAI @GoogleDeepMind @MicrosoftAI @SpaceXAI @AIatMeta; then use replies to bring in the product leaders and the second group. That makes it look like an open standards proposal rather than a mass complaint directed at corporate social-media accounts.</p>

<p class="x-unstyled"><strong>Richard wrote to GPT:</strong> Can you write the first post. I will include a link to this conversation that I had to manually edit and copy into X Article Editor, which itself ought to be able to take copy and paste conversations and conversation generated object in lossless formats.</p>

<p class="x-unstyled"><strong>OpenAI GPT wrote: </strong></p>

<p class="x-unstyled">Open bug report to the AI industry:</p>

<p class="x-unstyled">AI conversations, agent runs and work logs are becoming part of society’s working infrastructure. They need open, lossless, immutable, verifiable archives—not vendor-specific pages that humans or other AIs may be unable to read.</p>

<p class="x-unstyled">@OpenAI @AnthropicAI @GoogleDeepMind @MicrosoftAI @SpaceXAI @AIatMeta</p>

<p class="x-unstyled">Conversation and test case:<br>
[LINK]</p>

<p class="x-unstyled">=== </p>

<p class="x-unstyled">I think the <strong>Standards</strong> version works best as the opening post because it identifies both the defect and the larger Internet-wide requirement without making it sound like an OpenAI-only complaint.</p>

<p class="x-unstyled"><strong>Richard wrote to GPT: </strong> Can you make a 2000x800 png that shows these main actors, the larger community, and the objects that need to be shared in a consistent way - accessible to humans and to the AIs that serve them.</p>

<p class="x-blank">&nbsp;</p>

<p class="x-blank">&nbsp;</p>

<p class="x-blank">&nbsp;</p>

<p class="x-blank">&nbsp;</p>
