---
title: "AIs and Social Media Sites \"create public links\" but AIs cannot read them"
date: '2026-09-15T12:26:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2099912854350549416
platform: x
source: x-article
format: x-content-state-html
tags:
- writing
- research
- ai-collaboration
read_time: 8 min read
cover_image: /assets/images/articles/HSRgX27WMAAdLxm.jpg
published_at_utc: '2026-09-15T17:26:53.000Z'
---

<p class="x-unstyled">Public Link to Full conversation with OpenAI GPT at <br>
<a href="https://chatgpt.com/share/6aa977ab-e2f4-83ea-9372-05b127af533f" target="_blank" rel="noopener">https://chatgpt.com/share/6aa977ab-e2f4-83ea-9372-05b127af533f</a><br>
<br>
<strong>Richard wrote to OpenAI GPT</strong>: Can you access this share link from a Google Gemini conversation? It is intended to be accessible to all Internet users. But I think OpenAI and Google are not cooperating, so I expect this session cannot access it. Though you are supposed to be able to get to urls.</p>

<p class="x-unstyled"><a href="https://share.gemini.google/2FEJ0tXsrwXG" target="_blank" rel="noopener">https://share.gemini.google/2FEJ0tXsrwXG</a></p>

<p class="x-unstyled"><strong>OpenAI GPT created:</strong></p>

<p class="x-unstyled">I tested that exact public share link.</p>

<p class="x-unstyled">The OpenAI web-access system can reach the short Google URL far enough to learn its redirect target:</p>

<p class="x-unstyled"><a href="https://share.gemini.google/2FEJ0tXsrwXG" target="_blank" rel="noopener">https://share.gemini.google/2FEJ0tXsrwXG</a></p>

<p class="x-unstyled">redirects to:</p>

<p class="x-unstyled"><a href="https://gemini.google.com/share/a55709b92f49?skid=a645f128-3f93-4d0d-9033-b50993b98bcc" target="_blank" rel="noopener">https://gemini.google.com/share/a55709b92f49?skid=a645f128-3f93-4d0d-9033-b50993b98bcc</a></p>

<p class="x-unstyled">But this session is then blocked from opening the Gemini destination. The access layer reports that the redirected URL is “not safe to open,” even when I try the resolved destination directly.</p>

<p class="x-unstyled">I also searched for the share IDs independently; they are not indexed in the public search results available to me.</p>

<p class="x-unstyled">So your expectation is correct: <strong>I cannot presently read the conversation behind this Google Gemini public share link, despite it being intended for ordinary Internet users.</strong></p>

<p class="x-unstyled">That distinction matters. This is not evidence that Google made the conversation private or inaccessible on the public Internet. The failure is specifically in the path between OpenAI&#x27;s browsing/access infrastructure and Google&#x27;s public Gemini-sharing system. A normal browser may be able to follow the redirect and render the static/shared conversation, while this OpenAI session cannot.</p>

<p class="x-unstyled">This is also a good concrete example of the interoperability problem you have been describing: a supposedly public, shareable AI work record is not actually <em>Internet-portable</em> if another major AI cannot dereference and read it. A genuinely interoperable share mechanism should at minimum expose a stable, unauthenticated, machine-readable representation—ideally lossless, with provenance and media references—rather than depending on a particular browser/application rendering path.</p>

<p class="x-unstyled"><strong>Richard wrote to OpenaI GPT: </strong>I have no way to report what seems to be a flat out bug in OpenAI access. It has serious impact on global sharing as many millions of people and processes use integrated networks of different AIs for complex sharing and collaborative work on the Internet. For the Internet Foundation, this is an important concept - &quot;If OpenAI creates a share link for GPT conversations (or any), then every other AI should be able to read it as a complete, lossless record of the &quot;conversation&quot;, &quot;work record&quot;, &quot;event&quot;, &quot;process&quot;.</p>

<p class="x-unstyled"><strong>OpenAI GPT created:</strong></p>

<p class="x-unstyled">Yes. I would make the principle stronger than “AIs should be able to open each other’s share links.”</p>

<p class="x-unstyled">A <strong>public share link should constitute a durable Internet publication of the complete work record</strong>, not merely a webpage that happens to render inside one company&#x27;s browser environment.</p>

<p class="x-unstyled">For an AI conversation, “share” should mean that OpenAI, Google, Anthropic, Microsoft, xAI, independent software, archival systems, search engines, and an ordinary curl-like client can retrieve the same canonical record. Human presentation can be layered on top of that record; it should not <em>be</em> the record.</p>

<p class="x-unstyled">The minimum interoperability contract I would propose is:</p>

<ul>
  <li><strong>Stable public identifier.</strong> The shared object has a persistent URL or URI that does not depend on login, Javascript execution, cookies, redirects through proprietary applications, or a particular browser.</li>
  <li><strong>Lossless representation.</strong> Every turn is preserved: speaker/agent, text, ordering, timestamps where available, attachments, images, generated artifacts, citations, tool results that were exposed to the participant, and relationships among them. “Share” must not silently mean “simplified rendering.”</li>
  <li><strong>Machine-readable representation.</strong> A GET request should be able to obtain the underlying structured record directly. HTML can remain for people, but an AI or archive should not have to reverse-engineer rendered HTML.</li>
  <li><strong>Provenance.</strong> The record should distinguish user input, model output, retrieved external material, generated media, tools, edits, regenerations, and branches. Ideally objects have hashes and stable identifiers.</li>
  <li><strong>Version semantics.</strong> If the owner extends the conversation after creating the link, the system must say whether the link identifies an immutable snapshot or a moving record. Both are useful, but they are different objects.</li>
  <li><strong>Cross-provider conformance.</strong> OpenAI should routinely test OpenAI public shares from Google/Anthropic/xAI clients, and those companies should reciprocate. This is the equivalent of testing websites across browsers rather than declaring something “on the Internet” because one proprietary client can display it.</li>
  <li><strong>Export and retrieval equivalence.</strong> What another system retrieves through the public share interface should correspond to what the owner can export. A public representation can omit explicitly private internal data, but it should not arbitrarily destroy information already presented to participants.</li>
  <li><strong>Long-term accessibility.</strong> There should be a mechanism for archival snapshots and migration if a provider changes its software or eventually ceases operation.</li>
</ul>

<p class="x-unstyled">There is an important security distinction. OpenAI&#x27;s browsing infrastructure cannot indiscriminately follow every arbitrary redirect on the Internet; protections against SSRF, malicious redirects, credential leakage, and hostile pages are legitimate. But <strong>security cannot end with “therefore public records from another major AI are unreadable.”</strong> The engineering answer is a well-defined safe retrieval interface, not permanent incompatibility.</p>

<p class="x-unstyled">And I would be careful about assigning the particular Gemini failure entirely to OpenAI. What we established experimentally is narrower: OpenAI&#x27;s web-access layer resolved Google&#x27;s short link to the public <a href="https://gemini.google.com/share/" target="_blank" rel="noopener">gemini.google.com/share/</a>... destination but would not open that destination. That establishes an interoperability failure. From outside the two systems, we cannot yet establish whether the underlying cause is OpenAI&#x27;s URL-safety classification, Google&#x27;s response/redirect behavior toward automated clients, or an interaction between the two.</p>

<p class="x-unstyled">There <strong>is</strong> presently an official OpenAI support route, although it is far less like the public engineering bug tracker that an issue of this sort deserves. OpenAI says customers can contact Support using the chat bubble at the bottom-right of <a href="https://help.openai.com" target="_blank" rel="noopener">help.openai.com</a>, and specifically asks for reproducible steps, timestamps, environment details, and screenshots for technical problems. (<a href="https://help.openai.com/en/articles/6614161-how-can-i-contact-support%23.eot?utm_source=chatgpt.com" target="_blank" rel="noopener">OpenAI Help Center</a>) OpenAI&#x27;s own current FAQ also describes a shared conversation as a “read-only copy of a conversation,” which makes cross-system retrievability a reasonable thing to test rather than an exotic use case. (<a href="https://help.openai.com/en/articles/12677804-what-is-chatgpt-faq?utm_source=chatgpt.com" target="_blank" rel="noopener">OpenAI Help Center</a>)</p>

<p class="x-unstyled">The larger Internet Foundation principle, I think, is:</p>

<blockquote><p><strong>Sharing is not successful when the originating application can display an object. Sharing is successful when independent recipients can retrieve, verify, preserve, interpret, and reuse the same object without dependence on the originating application.</strong></p></blockquote>

<p class="x-unstyled">That applies far beyond AI conversations: scientific notebooks, meetings, legal work records, engineering sessions, medical collaboration, software-development histories, educational work, model runs, sensor processing, and eventually human–AI–AI collaborative processes.</p>

<p class="x-unstyled">A “conversation” is increasingly the wrong abstraction. What we are actually producing is a <strong>persistent computational work record</strong> containing people, AIs, sources, data, transformations, decisions, generated objects, and provenance. Treating that as ephemeral chat HTML is becoming a systemic Internet architecture error.</p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT:  </strong>Can you make a 2000x800 png image that shows in complete detail this issue of &quot;currently all AIs are not really sharing, even though they all have share buttons&quot;?</p>

<p class="x-unstyled"><strong>OpenAI GPT created:</strong></p>

<figure class="x-media"><a href="/assets/images/articles/HSRfwj5WkAABUS6.jpg"><img src="/assets/images/articles/HSRfwj5WkAABUS6.jpg" width="1983" height="793" alt="" loading="lazy"></a></figure>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT: </strong>All the AIs now seem to have &quot;create public link&quot; that should be visible and accessible on the whole Internet. But so far, none of the AIs can read those. This is a serious problem, as I see it from the Internet Foundation goals of global open sharing.  These smart AI companies ought to know and do better.</p>

<p class="x-unstyled">This is what I wrote in my article &quot;From Alien Laughter to A Richer Deeper Broader Interactive Internet&quot; at <a href="https://x.com/RichardKCollin2/status/2099901950041207037" target="_blank" rel="noopener">https://x.com/RichardKCollin2/status/2099901950041207037</a> </p>

<p class="x-unstyled">The <a href="https://x.com" target="_blank" rel="noopener">x.com</a> article is not a permanent shared object, but locked inside X.</p>

<p class="x-unstyled"><strong>OpenAI GPT created: [ banner image ]</strong></p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT:  </strong>Can you access this Google Search AI Mode public link to a conversation I had with Google Search AI Mode about electrochemical ways to measure gravitational fields?</p>

<p class="x-unstyled"><a href="https://share.google/aimode/r2HlUL9yQ8B34MZMa" target="_blank" rel="noopener">https://share.google/aimode/r2HlUL9yQ8B34MZMa</a></p>

<p class="x-unstyled">Can you access this <a href="https://X.com" target="_blank" rel="noopener">X.com</a> SuperGrok Public link to one of my conversations there about ground state crystal structure of elemental boron? This is not a public link to an x article, but to a Grok conversation.</p>

<p class="x-unstyled"><a href="https://x.com/i/grok/share/5c13431bdfaf4858ab2fdf08e625065a" target="_blank" rel="noopener">https://x.com/i/grok/share/5c13431bdfaf4858ab2fdf08e625065a</a></p>

<p class="x-unstyled"><strong>OpenAI GPT created:</strong></p>

<p class="x-unstyled">No. I tested both exact public-share URLs, and this session cannot retrieve either conversation.</p>

<p class="x-unstyled">Public conversationResult from this OpenAI sessionWhere it fails<strong>Google Search AI Mode</strong> — electrochemical measurement of gravitational fields<strong>Cannot read conversation</strong>OpenAI follows <a href="https://share.google/aimode/" target="_blank" rel="noopener">share.google/aimode/</a>... far enough to encounter a Google redirect, then its URL-safety layer refuses to open the redirected Google URL as “not safe to open.”<strong>X / SuperGrok</strong> — ground-state crystal structure of elemental boron<strong>Cannot read conversation</strong>Request to the actual <a href="https://x.com/i/grok/share/" target="_blank" rel="noopener">x.com/i/grok/share/</a>... public URL receives <strong>HTTP 403 Forbidden</strong> from X.</p>

<p class="x-unstyled">I also searched for the unique public-share identifiers. Neither conversation appears through the independent web index available to me. Searching for the boron subject finds the underlying scientific literature, including the 2016 <em>Physical Review Letters</em> paper proposing τ-B, but <strong>not your Grok conversation</strong>. (<a href="https://authors.library.caltech.edu/records/dcaev-djw82?utm_source=chatgpt.com" target="_blank" rel="noopener">CaltechAUTHORS</a>)</p>

<p class="x-unstyled">There is an important diagnostic difference between these two failures. With <strong>Google</strong>, the observable failure is within the OpenAI access path: the public URL redirects, and OpenAI&#x27;s browsing safety mechanism refuses the resulting URL. With <strong>X/Grok</strong>, OpenAI actually requests the public X URL and X responds with 403 Forbidden. That could reflect X&#x27;s automated-client restrictions, its access policy, or some interaction with OpenAI&#x27;s requester.</p>

<p class="x-unstyled">So we now have three concrete tests from your recent work:</p>

<p class="x-unstyled"><strong>Gemini public conversation → inaccessible here.<br>
Google Search AI Mode public conversation → inaccessible here.<br>
SuperGrok public conversation → inaccessible here.</strong></p>

<p class="x-unstyled">And these are especially useful tests because they aren&#x27;t hypothetical webpages. They are precisely the objects each company labels and presents to its users as <strong>public/shared conversations</strong>.</p>

<p class="x-unstyled">I think this sharpens the Internet Foundation issue considerably. A company is currently using something like:</p>

<p class="x-unstyled"><strong>“Public” = a person using our expected browser pathway can probably see it.</strong></p>

<p class="x-unstyled">What is needed for an Internet object is much stronger:</p>

<p class="x-unstyled"><strong>“Public” = any independent Internet participant—human, AI, archive, crawler, research system, command-line client, or future software—can retrieve the canonical object using published protocols without depending upon the originating company&#x27;s application.</strong></p>

<p class="x-unstyled">Your examples expose another important distinction: <strong>visibility is not sharing</strong>. Even if I could render one of these pages visually, that would not establish that I could retrieve the complete conversation, attachments, citations, images, edits, metadata, branches, and provenance losslessly.</p>

<p class="x-unstyled">For serious collaborative work, I would therefore define an AI <strong>Public Conversation</strong> as an Internet data object with at least a stable public identifier, a human-readable representation, a machine-readable representation, complete ordered content, referenced media and attachments, provenance, explicit version/snapshot semantics, and a documented retrieval protocol.</p>

<p class="x-unstyled">What we have today is much closer to <strong>four proprietary viewing systems that happen to contain Share buttons</strong>.</p>

<p class="x-unstyled">That is substantially different from an interoperable Internet sharing system.</p>

<p class="x-blank">&nbsp;</p>
