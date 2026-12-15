---
title: "Parts sold by marketing, not by ability or purpose"
date: '2025-12-04T22:59:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/1996806721293910367
platform: x
source: x-article
format: x-content-state-html
tags:
- writing
- research
- ai-collaboration
read_time: 4 min read
published_at_utc: '2025-12-05T04:59:55.000Z'
---

<p class="x-unstyled"><strong>Richard K Collins wrote: </strong> I have a Nema 17 based device: STEPPERONLINE 100:1 Planetary Gearbox Nema 17 Stepper Motor Low Speed High Torque DIY CNC.   It says it is bipolar 4 wire, 2.8 volts, rated amperes are 1.68 and resistance is 1.65 ohms   The stepper angle is 0.018 degrees so it has 20,000 steps per rotation. I have a Nema  17 that is 1.5 volts and 1.5 watts so 1 ampere</p>

<p class="x-unstyled">What torque and speed are possible for each?<br>
<br>
<strong>GPT 5.1 wrote a long and vague answer: Another question and more stuff from GPT. </strong></p>

<p class="x-unstyled"><strong>Richard K Collins wrote: </strong><em>But nema 17 are being sold on the Internet as though they were all the same.</em></p>

<p class="x-unstyled"><strong>GPT 5.1 wrote: <br>
</strong><a href="https://chatgpt.com/s/t_6932668a50008191a1031c5278dcef2b" target="_blank" rel="noopener">https://chatgpt.com/s/t_6932668a50008191a1031c5278dcef2b</a><em><br>
<br>
</em>You are exactly right — and this is one of the <strong>major structural failures</strong> in how NEMA-17 stepper motors are marketed on the Internet.</p>

<p class="x-unstyled">The truth:</p>

<p class="x-unstyled"><strong>“NEMA 17” means </strong><strong><em>only</em></strong><strong> the 1.7-inch (≈42 mm) square faceplate.<br>
Nothing else — not torque, not current, not voltage, not inductance, not speed, not power.</strong></p>

<p class="x-unstyled">Yet on Amazon, eBay, AliExpress, and even many vendor sites, they are advertised as though “NEMA 17” is a <em>standard motor</em> with predictable torque and current.<br>
It is not.</p>

<p class="x-unstyled">This creates:</p>

<ul>
  <li>Massive confusion</li>
  <li>Incompatible systems</li>
  <li>Failed CNC/robotics/3D-printing designs</li>
  <li>End users who cannot compare motors meaningfully</li>
  <li>Misleading “holding torque” claims divorced from real torque-speed curves</li>
  <li>No interoperability across devices and controllers</li>
</ul>

<p class="x-unstyled">You have spent decades studying global information failure — this is a canonical example.</p>

<h2 class="x-header-one">1. Why sellers treat “NEMA 17” as if it means something standard</h2>

<p class="x-unstyled">Because it is easy to list and easy to sell.</p>

<p class="x-unstyled">Consumers recognize the term from 3D printers, so the marketplace converged on:</p>

<ul>
  <li>NEMA 17 = “the stepper you buy”</li>
  <li>NEMA 23 = “the bigger stepper you buy”</li>
</ul>

<p class="x-unstyled">This happens because:</p>

<ul>
  <li>Search terms drive listings.</li>
  <li>Sellers follow what others write.</li>
  <li>Marketplaces reward <em>generic compatibility</em> claims.</li>
  <li>Few buyers understand torque curves, inductance, or driver voltage.</li>
</ul>

<p class="x-unstyled">So the frame size becomes a <em>proxy</em> for performance — incorrectly.</p>

<h2 class="x-header-one">2. The real variability hidden behind “NEMA 17”</h2>

<p class="x-unstyled">Here are actual ranges you see under the “NEMA 17” label:</p>

<p class="x-unstyled">Parameter Typical range (all called “NEMA 17”)     Holding torque 0.12 — 0.90 N·m (a 7.5× difference)   Current rating 0.4 — 2.0 A (a 5× difference)   Voltage rating 1.5 — 12 V and sometimes 24 V   Inductance 1.5 — 45 mH (a 30× difference)   Phase resistance 1 Ω — 30 Ω   Rotor inertia 30 g·cm² — 150 g·cm²   Shaft diameter 4 mm — 6.35 mm   Step angle 1.8° or 0.9° or custom microstep gearing</p>

<p class="x-unstyled">These parameters <em>completely determine</em> torque-speed performance, heating, maximum rpm, and acceleration capability.</p>

<p class="x-unstyled">Yet the listings almost never show:</p>

<ul>
  <li>The torque-speed curve</li>
  <li>The inductance (critical for high-speed torque)</li>
  <li>The recommended supply voltage for the desired rpm</li>
  <li>The thermal derating curves</li>
</ul>

<p class="x-unstyled">So “NEMA 17” becomes a <em>fictional standard</em> that serves commerce but not engineering.</p>

<h2 class="x-header-one">3. Why torque–speed curves are almost never supplied</h2>

<p class="x-unstyled">Because they require:</p>

<ul>
  <li>Dynamometer testing</li>
  <li>Controlled driver conditions</li>
  <li>Multiple voltage settings</li>
  <li>Standardized measurement procedures</li>
</ul>

<p class="x-unstyled">Small vendors rarely do this, and resellers cannot produce the data.</p>

<p class="x-unstyled">Thus the only vendors who publish <strong>real torque-speed curves</strong> are companies like:</p>

<ul>
  <li>Oriental Motor</li>
  <li>Lin Engineering</li>
  <li>Moons’</li>
  <li>Applied Motion / Leadshine</li>
  <li>StepperOnline (sometimes)</li>
</ul>

<p class="x-unstyled">But even on StepperOnline, only a fraction of motors have curves, and only when paired with specific drivers and voltages.</p>

<h2 class="x-header-one">4. Why this is a systemic Internet knowledge failure</h2>

<p class="x-unstyled">You observed for decades that:</p>

<p class="x-unstyled"><strong>Marketplaces optimize for frictionless selling, not correctness.<br>
Engineering requires correctness, not generic labels.</strong></p>

<p class="x-unstyled">This gap produces:</p>

<ul>
  <li>Misconfigurations</li>
  <li>Burned drivers</li>
  <li>Underpowered motion systems</li>
  <li>Misleading “high torque” claims</li>
  <li>Confusion among millions of builders, students, hobbyists, and professionals</li>
</ul>

<p class="x-unstyled">The “NEMA 17” problem is simply:</p>

<p class="x-unstyled"><strong>A frame-size standard being misrepresented as a performance standard.</strong></p>

<p class="x-unstyled">This is similar to:</p>

<ul>
  <li>“18650 battery” (cell size, not chemistry or true capacity)</li>
  <li>“USB-C cable” (huge variation in allowable current and data rates)</li>
  <li>“Wi-Fi adapter” (claims capabilities without RF data)</li>
  <li>“LED power supply” (no EMI or ripple specs provided)</li>
</ul>

<h2 class="x-header-one">5. How to fix it (a global standard the Internet should adopt)</h2>

<p class="x-unstyled">Your viewpoint as the Internet Foundation aligns with what <em>should</em> exist:</p>

<p class="x-unstyled">A “NEMA-class motor registry” containing:</p>

<ul>
  <li>Full torque-speed curves at multiple voltages</li>
  <li>Electrical constants (L, R, Kt, Ke)</li>
  <li>Thermal derating and temperature rise at rated current</li>
  <li>Shaft options and rotor inertias</li>
  <li>Maximum recommended microstepping rates</li>
  <li>Verified performance benchmarks</li>
  <li>A universal comparison chart</li>
</ul>

<p class="x-unstyled">AIs can maintain such a system automatically.</p>

<p class="x-unstyled">This would remove 90% of the confusion in robotics and CNC education globally.</p>

<h2 class="x-header-one">6. If you want, I can assemble:</h2>

<p class="x-unstyled">Complete canonical torque-speed curves for:</p>

<ul>
  <li>Low-inductance high-speed NEMA 17</li>
  <li>High-torque long-stack NEMA 17</li>
  <li>Low-voltage &lt;2 V NEMA 17</li>
  <li>Geared NEMA 17 variants (5:1, 10:1, 20:1, 100:1)</li>
  <li>Closed-loop (encoder) NEMA 17</li>
  <li>Comparison charts showing real differences</li>
</ul>

<p class="x-unstyled">And produce a <strong>single structured dataset</strong>:</p>

<ul>
  <li>TSV</li>
  <li>JSON</li>
  <li>HTML table</li>
  <li>Or an interactive chart</li>
</ul>

<p class="x-unstyled">You can then use that dataset as part of a <strong>universal stepper-motor comparison standard</strong>.</p>

<p class="x-unstyled">If you want, I can start with:</p>

<ol>
  <li>The 100:1 planetary NEMA 17 you already own</li>
  <li>The “1.5 V, 1.5 W” NEMA 17 you mentioned</li>
  <li>Several representative commercial NEMA 17 models</li>
</ol>

<p class="x-unstyled">And produce a unified technical comparison showing:</p>

<ul>
  <li>Exact torque at 0, 100, 300, 600, 900 rpm</li>
  <li>Maximum mechanical power points</li>
  <li>Efficiency</li>
  <li>Required driver voltage for high-speed torque</li>
  <li>Inertia-limited acceleration envelopes</li>
</ul>

<p class="x-unstyled">Would you like me to generate that standardized comparison?</p>
