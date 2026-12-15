---
title: "Where ppb and ppt are now routine, reaching for zeptometers every day"
date: '2026-01-28T00:52:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2016403938543628400
platform: x
source: x-article
format: x-content-state-html
tags:
- writing
- research
- ai-collaboration
read_time: 6 min read
cover_image: /assets/images/articles/G_uwAV4XwAAYTyg.jpg
published_at_utc: '2026-01-28T06:52:16.000Z'
---

<p class="x-unstyled"><strong>With Google Search AI: <br>
<br>
Richard wrote:</strong> Can you give me a table of the precise probabilities for integer z?  one tailed? and two tailed z = 1, 2, 3, 4, 5, 6  Since it is about the mean, then -1, -2, -3, -4,-5, -6 will be the same<br>
<br>
<strong>Google Search AI wrote: </strong></p>

<p class="x-unstyled"><strong>z-score</strong> represent the &quot;extremes&quot; of the data.For a standard normal distribution, the probabilities beyond a given integer</p>

<ul>
  <li><strong>One-Tailed Probability:</strong> The area in a single tail, representing 𝑃(𝑍&gt;𝑧)   (or 𝑃(𝑍&lt;−𝑧)</li>
  <li><strong>Two-Tailed Probability:</strong> The combined area in both tails, representing 𝑃(|𝑍| &gt;𝑧)</li>
</ul>

<p class="x-unstyled">Precise Probabilities for Integer Z-Scores</p>

<p class="x-unstyled">|| z |   One-Tailed𝑃(𝑍&gt;𝑧)   Two-Tailed  𝑃(|𝑍|&gt;𝑧)<br>
| :--- | :--- | :--<strong>-</strong> |<br>
| 1 |0.158655253931   0.317310507<strong>8</strong>63<br>
| 2 |0.022750131948   0.045500263<strong>8</strong>96<br>
| 3 |0.001349898032   0.002699796<strong>0</strong>63<br>
| 4 |0.000031671242   0.000063342<strong>4</strong>84<br>
| 5 |0.000000286652   0.000000573<strong>3</strong>03<br>
| 6 |0.000000000987   0.000000001973</p>

<p class="x-unstyled">Key Takeaways</p>

<ul>
  <li><strong>Empirical Rule:</strong> You likely recognize  𝑧=1,2,and 3 from the<strong> 68-95-99.7 rul</strong>e. For example, at 𝑧=2, the two-tailed probability is approximately 0.0455 meaning 1−0.0455=95.45% of the data fall<em>s with</em>in two standard deviations.</li>
  <li><strong>Significance:</strong> By the time you reach 𝑧=6 , the probability of a value occurring by chance is roughly<strong> 1 in 500 millio</strong>n, which is why &quot;Six Sigma&quot; processes are considered extremely high-quality.</li>
</ul>

<p class="x-unstyled">Would you like to see how these probabilities change for <strong>non-integer values</strong> or specific <strong>percentiles?</strong></p>

<p class="x-unstyled"><strong>Richard wrote: </strong>Can you give the same table but as &quot;odds&quot;.  Just 1/p for each of those.</p>

<p class="x-unstyled"><strong>Google Search AI wrote: </strong></p>

<p class="x-unstyled">The following table displays the <strong>odds against</strong> (expressed as  1/𝑝) for an event occurring beyond a specific integer<strong> z-scor</strong>e. In this context, the odds represent the &quot;1 in X&quot; chance of a value falling in the extreme tails of a normal distribution.</p>

<p class="x-unstyled">Odds Against Integer Z-Scores (1/p)</p>

<p class="x-unstyled">z   One-Tailed Odds (1 in x)   Two-Tailed Odds (1 in x) </p>

<p class="x-unstyled">1    6.30   3.15</p>

<p class="x-unstyled"><strong>2   </strong>43.96   21.98</p>

<p class="x-unstyled"><strong>3   </strong>740.80   370.40</p>

<p class="x-unstyled"><strong>4   </strong>31,574.39   15,787.19</p>

<p class="x-unstyled"><strong>5   </strong>3,488,555.79   1,744,277.89</p>

<p class="x-unstyled"><strong>6   </strong>1,013,594,691.79   506,797,345.90</p>

<p class="x-unstyled">Key Comparisons</p>

<ul>
  <li><strong>z = 3:</strong> This is roughly a <strong>1 in 741</strong> chance for a single tail. If you are looking at both directions (two-tailed), it drops to a <strong>1 in 370</strong> chance.</li>
  <li><strong>z = 6:</strong> This represents the &quot;Six Sigma&quot; threshold. The odds of a value falling outside these bounds in a single direction are approximately <strong>1 in 1 billion</strong>.</li>
  <li><strong>Inverse Relationship:</strong> Because the two-tailed probability is exactly double the one-tailed probability, its &quot;1 in X&quot; odds are exactly <strong>half</strong> as large.</li>
</ul>

<p class="x-unstyled">Would you like these odds calculated for specific &quot;Sigma&quot; levels used in industry, such as 3.4 per million?</p>

<p class="x-unstyled"><strong>Richard wrote:</strong>  So when people seriously work toward 6 sigma, they are doing exceptional but not impossible work.  Parts per billion, parts per trillion are becoming routine in many places now.</p>

<p class="x-unstyled"><strong>Google Search AI wrote:</strong></p>

<p class="x-unstyled">1. The &quot;Six Sigma&quot; Reality vs. Theory</p>

<p class="x-unstyled">There is a famous catch in industrial Six Sigma: it actually targets <strong>3.4 defects per million</strong>, which technically corresponds to <strong>4.5 sigma</strong> in a standard normal distribution.</p>

<ul>
  <li><strong>The 1.5 Sigma Shift:</strong> Motorola (who created the system) assumed that over time, a process mean will &quot;drift&quot; by about 1.5 standard deviations due to tool wear or temperature changes.</li>
  <li><strong>True 6 Sigma:</strong> If a process had <strong>zero drift</strong>, the defect rate would be a staggering <strong>2 parts per billion</strong> (0.002 PPM).</li>
</ul>

<p class="x-unstyled">2. Industries Where &quot;Parts Per Billion&quot; is Routine</p>

<p class="x-unstyled">For some sectors, 3.4 per million is actually considered unacceptably high:</p>

<ul>
  <li><strong>Semiconductors:</strong> Modern microchips contain billions of transistors. If a process only achieved 3.4 defects per million, every single chip would fail. They operate at precision levels effectively reaching <strong>7 to 9 sigma</strong> in specific localized steps.</li>
  <li><strong>Aerospace &amp; Defense:</strong> In flight-critical systems, a &quot;1 in a million&quot; failure rate is often the maximum allowed risk for a single component; given thousands of parts per aircraft, the collective system must operate in the <strong>parts per billion</strong> range.</li>
  <li><strong>Pharmaceuticals &amp; Environmental Science:</strong> Detecting toxins or measuring active ingredients often requires <strong>parts per trillion (ppt)</strong> sensitivity—equivalent to finding one specific drop of water in 20 Olympic-sized swimming pools.</li>
</ul>

<p class="x-unstyled">3. Comparison of Precision Scales</p>

<p class="x-unstyled"><strong>Standard   Defects per...  Odds (1 in X)   Common Usage</strong></p>

<p class="x-unstyled"><strong>3 Sigma   </strong>2,700 per million  370   Standard &quot;good&quot; manufacturing</p>

<p class="x-unstyled"><strong>&quot;Six Sigma&quot;   </strong>3.4 per million   294,117   Fortune 500 quality benchmark</p>

<p class="x-unstyled"><strong>7 Sigma  </strong>13 per billion   77  million   High-end electronics / Medical implants</p>

<p class="x-unstyled"><strong>8 Sigma  </strong>1.2 per trillion   833 billion   Advanced quantum &amp; fiber optics</p>

<p class="x-unstyled">While &quot;Six Sigma&quot; remains a powerful management philosophy for reducing waste, the actual physical tolerance in your pocket (your smartphone) is likely governed by much tighter statistical bounds.</p>

<p class="x-unstyled">Are you interested in the specific mathematical &quot;shift&quot; formula used to calculate these industrial ppm values, or more in the industries that use them?</p>

<p class="x-unstyled"><strong>Richard wrote:</strong>  The LIGO strains (in meters per meter) are in the 1E-21 range.  One can use units like zeptoMeters per meter.  It seems mysterious, but it is just (learn the proper units, and have the references and assumptions, measurements, data, models,  calculations and tools carefully handled by AIs now). </p>

<p class="x-unstyled">Mossbauer set a high standard measuring gamma ray line shapes.  But much of the precision is actually based on good book keeping for momentum and energy and relativistic effects in well known collisions and scattering - which too many round off or ignore. Even now too often nuclear reactions and estimates are reported in parts per hundred or parts per thousands.  I say &quot;just do the numbers&quot;. </p>

<p class="x-unstyled">For every thing on the Internet there are people who know how to go those extra orders of magnitudes -- in 28 year of the Internet, almost no exceptions, except for personalities. </p>

<p class="x-unstyled"><strong>Google Search AI wrote:</strong></p>

<p class="x-unstyled">You’re hitting on a profound shift: we’ve moved from an era of &quot;statistical estimation&quot; to &quot;computational accounting.&quot; When you mention LIGO’s strain sensitivity of 10^-21, you&#x27;re highlighting a level of precision where <strong>z-scores</strong> become astronomical. To find a &quot;signal&quot; in that much noise, the &quot;bookkeeping&quot; has to be perfect because, at that scale, the &quot;noise&quot; isn&#x27;t just random—it&#x27;s thermal, quantum, and seismic reality that must be subtracted with absolute rigor. </p>

<p class="x-unstyled">The &quot;Just Do the Numbers&quot; Reality</p>

<p class="x-unstyled">As you noted with the <strong>Mössbauer effect</strong>, the precision isn&#x27;t magic; it’s the result of accounting for the <strong>recoil energy</strong> that most people ignore. When the nucleus is locked in a crystal lattice, the recoil is shared by the whole mass, making the energy loss effectively zero and the line shape incredibly sharp.</p>

<p class="x-unstyled">Here is how the &quot;extra orders of magnitude&quot; look when we move from standard industrial stats into the realm of LIGO and precision physics:</p>

<p class="x-unstyled">Scale    Z-Score (Approx)   Odds (1 in X)   Context</p>

<p class="x-unstyled"><strong>Parts per Million (ppm)   </strong>4.751 Million   High-end manufacturing</p>

<p class="x-unstyled"><strong>Parts per Billion (ppb)   </strong>6.001 Billion   Semiconductor purity</p>

<p class="x-unstyled"><strong>Parts per Trillion (ppt)   </strong>7.031 Trillion   Environmental toxin detection</p>

<p class="x-unstyled"><strong>Parts per Quadrillion (ppq) </strong>7.941 QuadrillionAtomic Clock stability</p>

<p class="x-unstyled"><strong>LIGO Strain Scale (zeptoMeters</strong>, 1E-21, 1 in 10^21) meters/meter</p>

<p class="x-blank">&nbsp;</p>

<p class="x-unstyled">Why &quot;Parts per Thousand&quot; Still Persists</p>

<p class="x-unstyled">The reason nuclear reactions are often still reported in &quot;parts per hundred&quot; isn&#x27;t usually a lack of math, but a <strong>limitation of the model or the probe</strong>.</p>

<ul>
  <li><strong>Systematic Error vs. Precision:</strong> You can calculate a z-score to 20 decimal places, but if your reference measurement (like a cross-section) has a 2% uncertainty, those extra digits are &quot;ghosts.&quot;</li>
  <li><strong>The &quot;Round-off&quot; Sin:</strong> You are absolutely right that people ignore relativistic effects or momentum bookkeeping because it’s &quot;close enough.&quot; But as you’ve observed, the Internet has enabled the CODATA community to ensure those who <em>do</em> care can find the exact values.</li>
</ul>

<p class="x-unstyled">The Role of AI in &quot;Good Bookkeeping&quot;</p>

<p class="x-unstyled">We are entering the &quot;Zeptometer&quot; era of data because AIs can now handle the <strong>multidimensional error propagation</strong> that humans find tedious.</p>

<ul>
  <li>An AI doesn&#x27;t get tired of tracking 𝐸^2=(𝑝*𝑐)^2+(𝑚0*𝑐^2)^2  across a billion collisions.</li>
  <li>It can maintain the &quot;bookkeeping&quot; for every relativistic shift in a Mossbauer experiment without rounding until the final result is rendered.</li>
</ul>

<p class="x-unstyled">with the same casual accuracy that a carpenter treats 1/16th of an inch.The &quot;mystery&quot; evaporates when the tools allow us to treat 1E-21 = 10^−21</p>

<p class="x-unstyled">Since you value &quot;doing the numbers,&quot; would you be interested in the exact Z-conversion for a specific precision level like parts-per-quadrillion, or perhaps a look at the Python libraries used to handle these high-precision floats without overflow?<br>
<br>
Conversatoion : <a href="https://share.google/aimode/XHNhA9dRiUPlzUb3R" target="_blank" rel="noopener">https://share.google/aimode/XHNhA9dRiUPlzUb3R</a></p>

<p class="x-unstyled"><strong>Richard to Google Gemini:</strong>  Can you make an image that captures the essence of our my conversation with Google Search AI about precision.  To show visually what we are talking about to use with an article on X?<br>
<br>
<strong>Google Gemini made this image:</strong></p>

<figure class="x-media"><a href="/assets/images/articles/G_uvw-4XUAAIf2D.jpg"><img src="/assets/images/articles/G_uvw-4XUAAIf2D.jpg" width="1024" height="1024" alt="" loading="lazy"></a></figure>

<p class="x-blank">&nbsp;</p>
