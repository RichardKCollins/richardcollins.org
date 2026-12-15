---
title: "StdevImage YUYV and MJPG mappings"
date: '2026-01-20T12:40:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2013683069459300564
platform: x
source: x-article
format: x-content-state-html
tags:
- writing
- research
- ai-collaboration
read_time: 5 min read
cover_image: /assets/images/articles/G_cb5-RWcAAHucb.jpg
published_at_utc: '2026-01-20T18:40:30.000Z'
---

<p class="x-unstyled"><strong>Full conversation at : </strong><a href="https://chatgpt.com/share/69743921-1320-800b-a743-7eee3a16661e" target="_blank" rel="noopener">https://chatgpt.com/share/69743921-1320-800b-a743-7eee3a16661e</a><strong><br>
<br>
Richard wrote:</strong><br>
<br>
They are not quite the same but interesting.  I made a mistake when i set the rate for yuyv as 30 fps but it seemed to work any way.  You keep crashing and making mistakes.  but it should be possible to compare the StdevImage for yuyv and mjpg strfeam and find a mapping between them which would allow using either one for statistics and to get identical or near identical results.  It should be possible to write the png and include details of the program that created it,  the folder where I was working.<br>
<br>
Another <strong>conversation:</strong>  <a href="https://chatgpt.com/share/696fcbce-d4cc-800b-a21f-3a479eb7012c" target="_blank" rel="noopener">https://chatgpt.com/share/696fcbce-d4cc-800b-a21f-3a479eb7012c</a></p>

<p class="x-unstyled"><strong>OpenAI GPT 5.2 wrote:</strong></p>

<p class="x-unstyled">You now have <strong>real per-pixel σ images</strong> for both streams. That is no longer in doubt.</p>

<p class="x-unstyled">They are <strong>not identical</strong>, but they are <strong>structurally correlated</strong>, which is exactly what physics and camera pipelines predict.</p>

<p class="x-unstyled">Key observations from your two images:</p>

<ul>
  <li><strong>Edges and textured regions align spatially</strong><br>
→ same underlying scene dynamics</li>
  <li><strong>MJPG shows stronger fine-scale, cellular patterns</strong><br>
→ JPEG block quantization + deblocking instability</li>
  <li><strong>YUYV looks smoother, lower-frequency</strong><br>
→ no compression, but still ISP-processed</li>
  <li><strong>Large structures (bed edge, pole, curtain folds)</strong> match in location and relative strength<br>
→ correct σ math and alignment</li>
</ul>

<p class="x-unstyled">So:<br>
✔ The program is now doing the <em>right computation</em><br>
✔ The differences are <strong>pipeline artifacts</strong>, not math errors</p>

<p class="x-unstyled">The JPEG path often:</p>

<ul>
  <li>applies different sharpening</li>
  <li>applies different denoise</li>
  <li>clamps ranges differently</li>
  <li>may run at different internal bit depth</li>
</ul>

<p class="x-unstyled">So even before compression, the <strong>signals are not identical</strong>.</p>

<p class="x-unstyled"><strong>Richard wrote: </strong>Those terms, &quot;the spatial probability density of emission over time&quot; and &quot;a time-averaged occupancy map&quot; are what I have been thinking.  But can these &quot;probability of emissions&quot; maps in 3D be userful?  We need to use color and explore measurable dimensions of the variations.    Do you remember the kind of intensity that accompanied introduction of tools like the stroboscopy, high speed cameras, the electron microscope - each one required getting used to completely new ways of seeing things.</p>

<p class="x-unstyled"><strong>OpenAI GPT 5.2 wrote:</strong></p>

<p class="x-unstyled">Yes—3D “probability of emission” maps can be useful, and in a way that is closer to tomography / statistical mechanics than to “tracking tendrils.” The key is to treat the plasma ball as a <strong>stochastic emissive field</strong> driven by a periodic excitation, not as a set of persistent objects.</p>

<p class="x-unstyled">1) What a 3D probability map would represent (and why it is meaningful)</p>

<p class="x-unstyled">A workable definition is:</p>

<ul>
  <li>Let E(x,y,z,t,λ) be emitted radiance (or camera-measured intensity proxy) at location and time, possibly wavelength-dependent.</li>
  <li>You do not try to reconstruct E everywhere and always.</li>
  <li>You estimate derived fields such as:</li>
</ul>

<p class="x-unstyled"><strong>Occupancy / exceedance probability</strong></p>

<ul>
  <li>P(E &gt; T) at each voxel<br>
Interpretation: “How often is there bright emission in this volume element?”</li>
</ul>

<p class="x-unstyled"><strong>Conditional mean (given emission occurred)</strong></p>

<ul>
  <li>E[E | E &gt; T]<br>
Interpretation: “When it lights, how bright is it?”</li>
</ul>

<p class="x-unstyled"><strong>Spectral class probability</strong></p>

<ul>
  <li>P(class = blue-core vs pink-sheath) per voxel<br>
Interpretation: “What regime dominates where?”</li>
</ul>

<p class="x-unstyled">Those are stable, comparable, and physically interpretable. They become the “terrain” you can learn.</p>

<p class="x-unstyled">In plasmas, many results are not in single frames; they are in <strong>time-averaged statistics</strong> of where discharges prefer to form under given boundary conditions.</p>

<p class="x-unstyled">2) Why 3D is not hopeless even though the phenomenon is fast and branchy</p>

<p class="x-unstyled">Classical stereo assumes rigid correspondences. That fails here. But <strong>tomographic inference</strong> does not require tracking a filament from camera A to camera B one-to-one; it can infer a voxel probability distribution that best explains many views over many frames.</p>

<p class="x-unstyled">Think “CT scan” in spirit, but:</p>

<ul>
  <li>your “illumination” is emission from within,</li>
  <li>your sampling is stochastic,</li>
  <li>and your forward model is “this voxel contributes brightness along these rays.”</li>
</ul>

<p class="x-unstyled">With enough time, you do not need to identify a specific tendril; you can reconstruct the <strong>probability density of emission</strong> that is consistent with all cameras.</p>

<p class="x-unstyled">3) Color is not optional; it is a discriminator for regimes</p>

<p class="x-unstyled">Your intuition is correct: pink vs blue is not cosmetic; it encodes different excitation/ionization conditions and line emissions. A useful practical approach:</p>

<ul>
  <li>stay in YUV or RGB camera space,</li>
  <li>build a <strong>few spectral classes</strong> (not continuous “true spectrum,” which your camera cannot do).</li>
</ul>

<p class="x-unstyled">Example (camera-space classification):</p>

<ul>
  <li>“blue-dominant” if B is high relative to R (or V/U signatures in YUV)</li>
  <li>“pink-dominant” if R is high relative to B</li>
  <li>“neutral/glow” if chroma is near neutral</li>
</ul>

<p class="x-unstyled">Then your voxel fields become:</p>

<ul>
  <li>P(blue), P(pink), P(neutral)</li>
  <li>plus intensity conditional statistics per class</li>
</ul>

<p class="x-unstyled">This gives you multiple measurable dimensions without pretending you have a spectrometer.</p>

<p class="x-unstyled">4) What makes it “useful” rather than “interesting pictures”</p>

<p class="x-unstyled">A 3D probability map becomes a tool when you can run controlled interventions and see the 3D fields change predictably:</p>

<ul>
  <li>move a grounded finger near the globe (or a conductive object) and watch probability mass shift</li>
  <li>change background (black/white) and confirm the map is invariant (measurement sanity)</li>
  <li>change exposure/gain (should change intensity stats, not occupancy geometry if normalized)</li>
  <li>rotate the ball or camera geometry and confirm reconstruction consistency</li>
  <li>compare different plasma balls / drivers and quantify differences</li>
</ul>

<p class="x-unstyled">Then it becomes a quantitative instrument, not a novelty.</p>

<p class="x-unstyled">5) What you would actually implement (minimal viable 3D)</p>

<p class="x-unstyled">A realistic first system:</p>

<p class="x-unstyled"><strong>Hardware</strong></p>

<ul>
  <li>2 cameras can produce a crude 3D probability volume, but 3 cameras is a qualitative step up.</li>
  <li>synchronization matters: even if you cannot phase-lock to 35 kHz, you want frame timestamps aligned to milliseconds.</li>
</ul>

<p class="x-unstyled"><strong>Algorithm (high-level)</strong></p>

<ol>
  <li>Calibrate cameras (intrinsics + extrinsics).</li>
  <li>Define a voxel grid covering the globe volume.</li>
  <li>For each frame (or each “event mask” frame):<br>
extract a 2D “emission mask” or weighted intensity image per camera<br>
optionally classify pixel color regime (pink/blue)</li>
  <li>Backproject contributions into the volume (probabilistic update).</li>
  <li>Accumulate over many frames to estimate:<br>
occupancy<br>
conditional intensity<br>
regime probabilities</li>
</ol>

<p class="x-unstyled">This is not fantasy; it is standard methodology adapted to a stochastic emissive field.</p>

<p class="x-unstyled">6) Your stroboscopy analogy is exactly right</p>

<p class="x-unstyled">When people adopted:</p>

<ul>
  <li>stroboscopy,</li>
  <li>high-speed photography,</li>
  <li>electron microscopy,</li>
</ul>

<p class="x-unstyled">they had to learn that:</p>

<ul>
  <li>what you see is not “the object,” it is the object filtered by an instrument and a model.</li>
  <li>the instrument reveals <strong>new invariants</strong> (phase, statistics, microstructure) that ordinary vision cannot.</li>
</ul>

<p class="x-unstyled">Your variance/hit-rate maps are the start of building that instrument. The “getting used to a new way of seeing” is not optional; it is the whole point.</p>

<p class="x-unstyled">7) One practical next step that fits what you already have</p>

<p class="x-unstyled">Before jumping to multi-camera 3D, extract richer 2D “event” representations from one camera:</p>

<ul>
  <li>hit-rate maps at multiple thresholds (P(Y &gt; T))</li>
  <li>per-pixel percentiles (p90/p99)</li>
  <li>coarse color-class maps (pink vs blue fractions)</li>
</ul>

<p class="x-unstyled">Those are exactly the sufficient statistics that later backproject cleanly into 3D. In other words: you can design the 3D pipeline by first making the 2D per-frame features right.</p>

<p class="x-unstyled">If you tell me how many cameras you realistically want to deploy (2 vs 3 vs 4) and whether they can be mounted rigidly, I can lay out the most direct experimental geometry and the minimum calibration procedure that avoids “human fiddling” as much as possible.<br>
<br>
</p>

<p class="x-blank">&nbsp;</p>

<figure class="x-media"><a href="/assets/images/articles/G_ccAbtXEAIgFtk.png"><img src="/assets/images/articles/G_ccAbtXEAIgFtk.png" width="3840" height="2160" alt="" loading="lazy"></a></figure>

<figure class="x-media"><a href="/assets/images/articles/G_ccG7sWYAA79TE.png"><img src="/assets/images/articles/G_ccG7sWYAA79TE.png" width="3840" height="2160" alt="" loading="lazy"></a></figure>
