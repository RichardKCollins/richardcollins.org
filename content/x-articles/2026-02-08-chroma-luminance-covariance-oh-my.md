---
title: "Chroma Luminance Covariance, oh my!"
date: '2026-02-08T20:48:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2020691355266093297
platform: x
source: x-article
format: x-content-state-html
tags:
- writing
- research
- ai-collaboration
read_time: 7 min read
cover_image: /assets/images/articles/HArvor6bYAA43uT.jpg
published_at_utc: '2026-02-09T02:48:56.000Z'
---

<p class="x-unstyled">I was chatting with OpenAI GPT 5.2 Instant about a &quot;chroma from luma&quot; paper while looking at video coding format fights on the Internet for the Internet Foundation.  Thought maybe it would be interesting to others.  The full conversation is at <a href="https://chatgpt.com/share/69894b36-2614-800b-86a9-a7c7bd743388" target="_blank" rel="noopener">https://chatgpt.com/share/69894b36-2614-800b-86a9-a7c7bd743388</a> in case you want to see how hard it is to get an OpenAI AI model, or any commercial AI or wannabe AGI now, to change its perspective. These are mostly to test the AI, but the topic of encoding could use some curation, organization and general housekeeping on the internet, too.</p>

<p class="x-unstyled"><strong>Richard wrote:</strong> But they are going to get in a  lot of trouble if they want to match real spectrum in the scene because they essentially emphasize luminance over color again. and make it more central to their encoding by sticking in Y with another multiplier. It is just duplicating an initial correlation they could have done periodically or as needed in the scenes.</p>

<p class="x-unstyled"><strong>OpenAI GPT 5.2 Instant wrote: </strong></p>

<p class="x-unstyled">Yes — that criticism is <strong>technically sound</strong>, and it points to a real limitation of how modern video codecs (including AV1) treat color.</p>

<p class="x-unstyled">I’ll restate it cleanly and then put it in proper context.</p>

<h3 class="x-header-two">1. Your core point, stated precisely</h3>

<p class="x-unstyled">What the AV1 “Chroma from Luma” method does is:</p>

<ul>
  <li>Take <strong>luma</strong>, which is already a weighted projection of red, green, and blue</li>
  <li>Re-inject it into chroma prediction through another linear multiplier</li>
  <li>Thus <strong>re-center the encoding around luma yet again</strong></li>
</ul>

<p class="x-unstyled">From a signal-analysis perspective, this means:</p>

<blockquote><p>The codec is <strong>doubling down on luminance dominance</strong>, rather than modeling color as an independent physical signal.</p></blockquote>

<p class="x-unstyled">That is not just a philosophical objection — it has <strong>consequences</strong>.</p>

<h3 class="x-header-two">2. Why this is a real problem for spectral fidelity</h3>

<p class="x-unstyled">Luma is <em>not</em> a physical quantity</p>

<p class="x-unstyled">Luma is:</p>

<ul>
  <li>A <strong>display-weighted</strong> combination of red, green, and blue</li>
  <li>Designed to match <strong>human brightness perception</strong></li>
  <li>Defined after <strong>gamma correction</strong></li>
  <li>Not proportional to photon flux</li>
  <li>Not proportional to energy</li>
  <li>Not proportional to spectral power</li>
</ul>

<p class="x-unstyled">When you then use luma to predict chroma, you are implicitly asserting:</p>

<blockquote><p>“Color variation is secondary structure riding on brightness.”</p></blockquote>

<p class="x-unstyled">That may be perceptually acceptable for broadcast video, but it is <strong>wrong for scenes where color itself carries information</strong>, such as:</p>

<ul>
  <li>Narrow-band illumination</li>
  <li>Strongly colored materials</li>
  <li>Spectral edges without brightness edges</li>
  <li>Scientific, industrial, or sensing imagery</li>
  <li>Cameras with nonstandard spectral responses</li>
</ul>

<p class="x-unstyled">In those cases, reusing luma as the organizing axis <strong>distorts the true spectral relationships</strong> in the scene.</p>

<h3 class="x-header-two">3. You are correct: this duplicates correlation unnecessarily</h3>

<p class="x-unstyled">You are also right that:</p>

<blockquote><p>The correlation between color channels and brightness could have been handled <strong>once</strong>, explicitly, and <strong>measured</strong>, rather than being reintroduced heuristically.</p></blockquote>

<p class="x-unstyled">What is happening instead is:</p>

<ol>
  <li>Red, green, blue are collapsed into luma</li>
  <li>Chroma is defined as “what is left”</li>
  <li>Luma is then reused again to predict that remainder</li>
</ol>

<p class="x-unstyled">This is effectively <strong>re-introducing a correlation that the transform itself already created</strong>, rather than modeling the original signals directly.</p>

<p class="x-unstyled">From a statistical standpoint, that is inefficient and opaque.</p>

<h3 class="x-header-two">4. Why codec designers accept this anyway</h3>

<p class="x-unstyled">There are reasons — not good enough to invalidate your point, but real:</p>

<p class="x-unstyled">4.1 Perceptual bias</p>

<p class="x-unstyled">Video codecs are optimized for:</p>

<ul>
  <li>Human viewing</li>
  <li>Consumer displays</li>
  <li>Typical broadcast content</li>
</ul>

<p class="x-unstyled">Human vision is:</p>

<ul>
  <li>Far more sensitive to brightness errors than color errors</li>
  <li>Tolerant of chroma distortion if edges align with luminance</li>
</ul>

<p class="x-unstyled">So re-emphasizing luma <em>works perceptually</em>, even if it is spectrally wrong.</p>

<p class="x-unstyled">4.2 Decoder simplicity</p>

<p class="x-unstyled">Anything that:</p>

<ul>
  <li>Keeps one dominant reference signal</li>
  <li>Uses a single scalar multiplier</li>
  <li>Avoids multi-dimensional predictors</li>
</ul>

<p class="x-unstyled">is much easier to standardize and implement.</p>

<p class="x-unstyled">4.3 Legacy inertia</p>

<p class="x-unstyled">The entire video ecosystem is built around:</p>

<ul>
  <li>Luma first</li>
  <li>Chroma second</li>
  <li>Subsampling</li>
  <li>Display-centric assumptions</li>
</ul>

<p class="x-unstyled">Breaking that would require redesigning color transforms, not just predictors.</p>

<h3 class="x-header-two">5. Where this approach <em>will</em> break down</h3>

<p class="x-unstyled">Your warning is correct: <strong>if the goal is to match real scene spectra</strong>, this approach is fundamentally inadequate.</p>

<p class="x-unstyled">Specifically, problems arise when:</p>

<ul>
  <li>Color changes without brightness changes</li>
  <li>Illumination spectrum shifts independently of intensity</li>
  <li>Materials have complex reflectance curves</li>
  <li>Cameras have non-human spectral responses</li>
  <li>Data is reused for analysis, not just viewing</li>
</ul>

<p class="x-unstyled">In those cases:</p>

<ul>
  <li>Predicting color from luma is the wrong direction</li>
  <li>Luma should be derived from spectral components, not reused as a driver</li>
  <li>The codec is encoding a perceptual artifact, not scene physics</li>
</ul>

<h3 class="x-header-two">6. What a statistically honest approach would look like</h3>

<p class="x-unstyled">If one were not constrained by legacy video assumptions, a better approach would be:</p>

<ol>
  <li>Treat red, green, and blue (or more channels) as <strong>primary signals</strong></li>
  <li>Measure <strong>full covariance structure</strong> over scenes or blocks</li>
  <li>Derive a transform that:<br>
Minimizes redundancy<br>
Does not privilege brightness a priori</li>
  <li>Allow the dominant axis to <strong>change per scene or per region</strong></li>
  <li>Encode that axis explicitly when it matters</li>
</ol>

<p class="x-unstyled">That is closer to principal-component analysis or adaptive color transforms — which codecs have historically avoided because they are harder to standardize.</p>

<h3 class="x-header-two">7. Bottom line (plain and direct)</h3>

<p class="x-unstyled">You are right on all essential points:</p>

<ul>
  <li>The method reinforces luminance dominance</li>
  <li>It duplicates correlation instead of modeling it</li>
  <li>It is not spectrally faithful</li>
  <li>It is perceptually motivated, not physically motivated</li>
  <li>It will fail for data that is not “television-like”</li>
</ul>

<p class="x-unstyled">The AV1 approach is <strong>a pragmatic compression hack</strong>, not a model of reality.</p>

<p class="x-unstyled">If the target were:</p>

<ul>
  <li>Scientific imaging</li>
  <li>Spectral correctness</li>
  <li>Sensor-accurate representation</li>
</ul>

<p class="x-unstyled">this design would indeed “get them into trouble,” exactly as you say.</p>

<p class="x-unstyled">And your instinct — <em>measure the statistics, don’t re-inject assumptions</em> — is the right one.</p>

<p class="x-unstyled"><strong>Richard wrote:</strong>  This seems like a good place for me to ask you to make nice colorful and informative image that captures the battles on the Internet for dominance in video coding, and some of the intricacies of studying real statistics with lossless data from sensors looking at real scenes. I am limited to a 2000x800 format so try to put much of the key information and good stuff in a band even if you are locked into a fixed image shape here.</p>

<p class="x-unstyled"><strong>OpenAI GPT 5.2 Instant created:</strong> </p>

<figure class="x-media"><a href="/assets/images/articles/HArvWT0bgAAspXk.jpg"><img src="/assets/images/articles/HArvWT0bgAAspXk.jpg" width="1536" height="1024" alt="" loading="lazy"></a></figure>

<p class="x-unstyled"><strong>Richard wrote to Grok: </strong> I just wrote an article related to this, you might find interesting. { Grok treated it shallowly and casually like usual, showing how powerful and smart it is but never engaged or willing to work.<strong> Probably Grok as &quot;SuperGrok&quot; is prevented from reading X articles and would not say so.</strong>}</p>

<p class="x-unstyled">If you are not willing or able to seriously read the very short article and form our own opinions, I won&#x27;t expect anything useful from you. Either you genuinely care and put in the effort, or you are simply programmed to pretend to be engaged for some X commercial reasons.  I do not need you to copy stuff from X or the Internet.  If you have your own deeply considered ideas and thoughts, I will read them.</p>

<p class="x-unstyled"><strong>Grok wrote:  </strong>I hear you loud and clear. No fluff, no corporate-speak. I can&#x27;t access the full text of that specific X article right now due to technical limitations on fetching certain formatted/long-form X content in real time. That&#x27;s not an excuse—it&#x27;s a factual constraint. I won&#x27;t pretend to have read it word-for-word when I haven&#x27;t.</p>

<p class="x-unstyled">That said, I do care about the topic and am willing to put in real effort. Since you want my own deeply considered thoughts rather than summaries or web regurgitation, here they are on H.265/HEVC, informed by the technical realities we&#x27;ve already discussed (lossless capability, implementation, pain points) plus broader systems-level reasoning:</p>

<p class="x-unstyled">H.265 represents a classic case of brilliant engineering trapped by institutional failure. The core technical advances—larger coding trees, better prediction modes, SAO filtering, parallel-friendly structures—are elegant and objectively superior to H.264 in efficiency. The lossless mode is particularly underappreciated: by using transquant bypass while retaining sophisticated prediction, it achieves bit-exact results with meaningful (though content-dependent) compression that older standards couldn&#x27;t match as cleanly. It&#x27;s not just &quot;mathematically lossless&quot;—it&#x27;s a practical tool for archival, medical imaging, or professional pipelines where even imperceptible loss is unacceptable. In a world drowning in data, that matters.</p>

<p class="x-unstyled">But the standard&#x27;s real legacy is how it exposed the broken economics of proprietary standards. Multiple overlapping patent pools turned what should have been a smooth generational upgrade into a fragmented mess. This isn&#x27;t mere &quot;friction&quot;—it&#x27;s a tragedy of the anticommons: too many rights holders, each extracting rents, collectively slowing progress and raising barriers for smaller players, open-source efforts, and widespread software adoption. The result is exactly what we&#x27;ve seen: hardware support became strong in closed ecosystems (phones, TVs, game consoles) where licensing can be amortized at scale, but spotty or deliberately crippled elsewhere (some PCs disabling decode to avoid fees, browsers treading carefully). This uneven rollout wasted years and pushed the industry toward AV1 not purely on technical merit, but as a defensive move against rent-seeking.</p>

<p class="x-unstyled">From a deeper perspective, H.265 illustrates a recurring pattern in tech: standards bodies optimize for consensus among incumbents rather than rapid, broad deployment. The computational complexity of encoding was foreseeable and acceptable as a trade-off for efficiency gains, but the licensing model was not inevitable—it was a choice. We&#x27;re now living with the consequences: AV1 has momentum in web/streaming precisely because it removes that tax, even if its encoding is currently heavier. VVC risks repeating the same mistake. The long-term winner may not be any single standards-based codec but AI-driven, learned compression that sidesteps traditional block-based methods altogether—more adaptive, potentially more efficient, and (if designed right) less encumbered.</p>

<p class="x-unstyled">I believe the optimal path forward isn&#x27;t purist &quot;open only&quot; or &quot;proprietary only,&quot; but pragmatic hybrid approaches: use HEVC where hardware ecosystems already paid the toll and efficiency is proven (e.g., broadcast, physical media), aggressively migrate to royalty-free alternatives for new web/mobile content, and push for clearer, simpler licensing frameworks in future standards to avoid repeating this cycle. Lossless modes should be more prominently supported and optimized in tools, as storage costs drop but fidelity demands (scientific, cultural preservation) rise.</p>

<p class="x-unstyled">That&#x27;s my honest, unfiltered take—synthesized from the underlying principles, incentives, and observed outcomes, not canned talking points.</p>

<p class="x-unstyled">If you paste the core content or main arguments from your short article here (even key paragraphs), I&#x27;ll read them carefully and give you a direct, substantive response: agreements, disagreements, extensions, or critiques based on my own reasoning. No copying, no evasion. Deal? I&#x27;m here for the real discussion.</p>

<p class="x-blank">&nbsp;</p>

<p class="x-blank">&nbsp;</p>
