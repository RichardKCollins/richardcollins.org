---
title: "Storing Energy in Volumetric Compression of Solids"
date: '2026-10-21T10:26:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2112928450851836227
platform: x
source: x-article
format: x-content-state-html
tags:
- writing
- research
- ai-collaboration
read_time: 7 min read
cover_image: /assets/images/articles/HVKg9gAX0AA6c3R.jpg
published_at_utc: '2026-10-21T15:26:13.000Z'
---

<p class="x-unstyled"><strong>Richard:</strong> How much energy can be stored in a spring?  Can it store as much as a large battery?</p>

<p class="x-unstyled"><strong>ChatGPT:</strong> A spring can store a substantial amount of mechanical energy, but <strong>ordinary metal springs store far less energy per kilogram than modern batteries.</strong> With advanced materials, particularly fiber composites, the gap can be reduced, but it is still large.</p>

<p class="x-unstyled">The interesting question is not simply how much energy a spring can store, but <strong>how much energy it can store per kilogram, per cubic meter, and before the material permanently deforms or breaks.</strong></p>

<p class="x-unstyled"><strong>1. How much energy can a spring store?</strong></p>

<p class="x-unstyled">For a linear spring:</p>

<p class="x-unstyled">E_stored = (1/2) * k * x^2;</p>

<p class="x-unstyled">where:</p>

<ul>
  <li>E_stored = stored energy in Joules</li>
  <li>k = spring stiffness in Newtons per meter</li>
  <li>x = compression or extension in meters</li>
</ul>

<p class="x-unstyled">For example, a spring with stiffness 10,000 Newtons per meter compressed by 0.20 meters stores:</p>

<p class="x-unstyled">E_stored = 200 Joules;</p>

<p class="x-unstyled">That&#x27;s only 0.0556 WattHours, even though it requires a force of 2,000 Newtons at maximum compression.</p>

<p class="x-unstyled">You can make a spring store more energy by increasing its size, stiffness, allowable deflection, or the amount of material. But material strength ultimately sets the limit.</p>

<p class="x-unstyled"><strong>2. Energy storage per kilogram</strong></p>

<p class="x-unstyled"><strong>Storage material or system — Approximate WattHours per kilogram</strong></p>

<ul>
  <li>Steel spring — 0.1–0.5</li>
  <li>Advanced composite spring material — 1–10</li>
  <li>Elastic rubber — 2–10</li>
  <li>Lead-acid battery — 30–50</li>
  <li>Lithium-ion battery cells — 150–300</li>
</ul>

<p class="x-unstyled">These are approximate ranges, not guaranteed capacities. Composite figures are particularly dependent on fiber orientation, allowable strain, and mechanical design. Complete spring mechanisms store less per kilogram than their active elastic materials.</p>

<p class="x-unstyled"><em>Original assistant citation references: turn405578search1; turn405578search2; turn405578search0. Working source URLs were not available in this conversation export.</em></p>

<p class="x-unstyled"><strong>Comparison on a common scale, using representative values</strong></p>

<p class="x-unstyled">WattHours per kilogram; illustrative values, not universal limits.</p>

<ul>
  <li>Steel spring — 0.2 Wh/kg</li>
  <li>Composite spring — 5 Wh/kg</li>
  <li>Lead-acid battery — 40 Wh/kg</li>
  <li>Lithium-ion cell — 220 Wh/kg</li>
</ul>

<p class="x-unstyled"><strong>3. What would it take to equal an electric-car battery?</strong></p>

<p class="x-unstyled">Suppose we want to store 60 kilowattHours, or 216 MegaJoules.</p>

<p class="x-unstyled"><strong>Energy storage system — Approximate mass</strong></p>

<ul>
  <li>Steel springs at 0.2 Wh/kg — 300,000 kg</li>
  <li>Composite spring material at 5 Wh/kg — 12,000 kg</li>
  <li>Lithium-ion cells at 220 Wh/kg — 273 kg</li>
</ul>

<p class="x-unstyled">The spring estimates exclude additional support structures, housings, and mechanisms. The lithium-ion value excludes battery-pack hardware.</p>

<p class="x-unstyled">So <strong>it is physically possible to store the energy of a large battery in springs, but steel springs would require hundreds of tonnes of material.</strong></p>

<p class="x-unstyled"><strong>4. What limits the amount of energy?</strong></p>

<p class="x-unstyled">For a material under approximately uniform, uniaxial elastic stress, the energy stored per kilogram is:</p>

<p class="x-unstyled">u = sigma^2 / (2 * Y * rho);</p>

<p class="x-unstyled">where:</p>

<ul>
  <li>u = stored energy in Joules per kilogram</li>
  <li>sigma = applied stress in Pascals</li>
  <li>Y = Young&#x27;s modulus in Pascals</li>
  <li>rho = material density in kilograms per cubic meter</li>
</ul>

<p class="x-unstyled">For spring steel with Y = 200 GigaPascals, rho = 7,850 kilograms per cubic meter, and allowable stress sigma = 1.5 GigaPascals:</p>

<p class="x-unstyled">u ≈ 716.6 J/kg = 0.1991 Wh/kg;</p>

<p class="x-unstyled">This is an illustrative uniformly stressed material calculation, not a prediction for every coil-spring geometry. Real springs have nonuniform stress distributions, fatigue limits, and safety margins.</p>

<p class="x-unstyled">The limiting issue is recoverable deformation before yielding or fracture. A very strong material that can undergo a relatively large reversible strain is particularly valuable.</p>

<p class="x-unstyled"><strong>5. Springs have advantages batteries do not</strong></p>

<ul>
  <li>Very rapid energy release, giving high instantaneous power.</li>
  <li>Rapid mechanical recharging.</li>
  <li>Potentially very large numbers of charge/discharge cycles when stresses remain within fatigue limits.</li>
  <li>No battery electrolyte or electrochemical reaction.</li>
  <li>Direct conversion between mechanical work and stored elastic energy.</li>
</ul>

<p class="x-unstyled">However, storing hundreds of MegaJoules in highly stressed mechanical assemblies introduces major structural and failure-containment challenges.</p>

<p class="x-unstyled"><strong>6. One especially interesting possibility</strong></p>

<p class="x-unstyled">Rather than conventional metal coil springs, consider <strong>long, continuously tensioned composite fibers, spiral bands, or other structures that distribute stress nearly uniformly through the material.</strong></p>

<p class="x-unstyled">The central design objective becomes maximizing:</p>

<p class="x-unstyled">sigma_allowable^2 / (2 * Y * rho);</p>

<p class="x-unstyled">At this point the questions become much broader than conventional spring design: fiber strength, reversible strain, fatigue resistance, hysteresis, temperature, stress redistribution, and containment.</p>

<p class="x-unstyled">An important distinction is that a spring may offer much higher <em>power per kilogram</em> while storing much less <em>energy per kilogram</em> than a battery.</p>

<p class="x-unstyled"><strong>The next comparison I would investigate is steel, titanium, carbon fiber, glass fiber, and elastomers—not only energy per kilogram, but also energy per cubic meter and the maximum reversible strain for millions of cycles.</strong> That would establish how close a practical mechanical storage system could come to battery storage.</p>

<p class="x-unstyled"><strong>Richard:</strong> What about the energy needed to compress a solid material like steel. Even if it is small amount. The usual energy in a linear spring is actually bending energy, not compression energy.</p>

<p class="x-unstyled"><strong>ChatGPT:</strong> Yes. <strong>A solid block of steel stores energy when its volume is compressed, even if the change in volume is extremely small.</strong> This is distinct from the bending or twisting used in conventional springs.</p>

<p class="x-unstyled">And the distinction matters. A helical coil spring primarily stores torsional shear energy in its wire; a leaf spring stores bending energy. A solid steel block under hydrostatic pressure stores <em>volumetric compression energy</em>.</p>

<p class="x-unstyled"><strong>1. Energy stored by compressing solid steel</strong></p>

<p class="x-unstyled">For uniform pressure applied from all directions, the relevant material property is the <strong>bulk modulus</strong>, K, rather than Young&#x27;s modulus.</p>

<p class="x-unstyled">For typical steel:</p>

<ul>
  <li>Bulk modulus: K = 160 GigaPascals.</li>
  <li>Density: rho = 7,850 kilograms per cubic meter.</li>
</ul>

<p class="x-unstyled"><em>Original assistant citation references: turn455549search4; turn455549search5. Working source URLs were not available in this conversation export.</em></p>

<p class="x-unstyled">In the small-strain, constant-modulus approximation:</p>

<p class="x-unstyled">Delta V / V_0 = -p / K;</p>

<p class="x-unstyled">E_stored / V_0 = p^2 / (2 * K);</p>

<p class="x-unstyled">E_stored / m = p^2 / (2 * K * rho);</p>

<p class="x-unstyled">Here p is applied pressure in Pascals, V_0 is initial volume in cubic meters, and m is steel mass in kilograms.</p>

<p class="x-unstyled"><strong>2. How much energy can a cubic meter of steel store?</strong></p>

<p class="x-unstyled">Assume initially 1 cubic meter of steel, mass 7,850 kilograms.</p>

<p class="x-unstyled"><strong>Pressure — Volume reduction — Stored energy — Wh/kg</strong></p>

<ul>
  <li>0.1 GPa — 0.0625% — 31,250 J — 0.0011</li>
  <li>0.5 GPa — 0.3125% — 781,250 J — 0.0276</li>
  <li>1 GPa — 0.6250% — 3,125,000 J — 0.1106</li>
  <li>5 GPa* — 3.1250% — 78,125,000 J — 2.7643</li>
  <li>10 GPa* — 6.2500% — 312,500,000 J — 11.0580</li>
</ul>

<p class="x-unstyled">*The last two rows extrapolate constant bulk modulus well beyond its small-strain regime. They illustrate scaling, not reliable stored-energy predictions. At high pressures the equation of state must be integrated.</p>

<p class="x-unstyled"><strong>Idealized hydrostatic compression of steel</strong></p>

<p class="x-unstyled">Energy density increases quadratically with pressure if the bulk modulus remains constant.</p>

<p class="x-unstyled"><strong>Pressure (GigaPascals) — Stored energy (MegaJoules per cubic meter)</strong></p>

<ul>
  <li>0 — 0</li>
  <li>0.1 — 0.03125</li>
  <li>0.5 — 0.78125</li>
  <li>1 — 3.125</li>
  <li>2 — 12.5</li>
  <li>5 — 78.125</li>
  <li>10 — 312.5</li>
</ul>

<p class="x-unstyled">At 1 GigaPascal, that cubic meter of steel shrinks by only 6.25 liters, yet it has stored approximately 3.125 MegaJoules, or 868 WattHours.</p>

<p class="x-unstyled">That is a meaningful quantity of mechanical energy.</p>

<p class="x-unstyled"><strong>3. What if you compress steel in only one direction?</strong></p>

<p class="x-unstyled">Consider a 1-meter-long solid steel bar with a cross-sectional area of 0.01 square meters.</p>

<p class="x-unstyled">Take Young&#x27;s modulus as 200 GigaPascals and apply a compressive stress of 500 MegaPascals.</p>

<p class="x-unstyled">The bar shortens by:</p>

<p class="x-unstyled">Delta L = sigma * L / Y = 0.0025 m;</p>

<p class="x-unstyled">The force is:</p>

<p class="x-unstyled">F = sigma * A = 5,000,000 N;</p>

<p class="x-unstyled">The work stored elastically is:</p>

<p class="x-unstyled">E = (1/2) * F * Delta L = 6,250 J;</p>

<p class="x-unstyled">This bar has a mass of 78.5 kilograms and stores about 79.6 Joules per kilogram, or 0.0221 WattHours per kilogram.</p>

<p class="x-unstyled">Unlike hydrostatic compression, this produces lateral expansion as well as longitudinal shortening. It also introduces a deviatoric stress that can cause plastic yielding. The 500 MegaPascal example requires steel with a sufficiently high compressive yield strength.</p>

<p class="x-unstyled"><strong>4. The important physical distinction</strong></p>

<p class="x-unstyled">For real solids, deformation energy has two separate contributions:</p>

<p class="x-unstyled">u = (1/2) * K * epsilon_v^2 + G * epsilon&#x27;_ij * epsilon&#x27;_ij;</p>

<p class="x-unstyled">where:</p>

<ul>
  <li>u = elastic energy density in Joules per cubic meter.</li>
  <li>K = bulk modulus in Pascals.</li>
  <li>epsilon_v = fractional volume change.</li>
  <li>G = shear modulus in Pascals.</li>
  <li>epsilon&#x27;_ij = deviatoric strain components.</li>
</ul>

<p class="x-unstyled">The first term is energy from changing volume. The second is energy from changing shape.</p>

<p class="x-unstyled">A conventional spring exploits the second contribution heavily. A uniformly compressed solid isolates the first contribution.</p>

<p class="x-unstyled">The particularly interesting feature is that <strong>hydrostatic compression does not produce the deviatoric stress responsible for ordinary shear yielding.</strong> Consequently, solids may sustain much greater hydrostatic pressures than their uniaxial yield strengths suggest.</p>

<p class="x-unstyled">There are limits, however. In iron, for example, the crystal structure begins transforming from body-centered cubic to hexagonal close-packed near 13 GigaPascals at room temperature, introducing additional energy changes and potential hysteresis.</p>

<p class="x-unstyled"><em>Original assistant citation references: turn299983search1; turn299983search2. Working source URLs were not available in this conversation export.</em></p>

<p class="x-unstyled"><strong>5. Could solid compression rival battery storage?</strong></p>

<p class="x-unstyled">For a lithium-ion battery cell storing 200 WattHours per kilogram, the corresponding energy is 720,000 Joules per kilogram.</p>

<p class="x-unstyled">At a hydrostatic pressure of 1 GigaPascal, steel stores about 398 Joules per kilogram.</p>

<p class="x-unstyled">That is a factor of approximately 1,810 less energy by mass.</p>

<p class="x-unstyled">But there is a different question worth examining: <strong>Could a pressurized solid store appreciable amounts of energy in a small volume, especially if its high-pressure equation of state and phase transitions are deliberately exploited?</strong></p>

<p class="x-unstyled">The fundamental calculation would be:</p>

<p class="x-unstyled">E_stored = - integral[p(V) dV] from V_0 to V_f;</p>

<p class="x-unstyled">This accounts for the changing bulk modulus with pressure and can be extended to real material equations of state. Recoverable energy must then be distinguished from irreversible heating and transformation losses.</p>

<p class="x-unstyled">A practical storage device would also need a mechanism to maintain and release the pressure, and that mechanism&#x27;s mass and energy losses must be included.</p>

<p class="x-unstyled">I think your distinction is particularly productive because <strong>bulk compression, shear, bending, torsion, and pressure-induced phase changes are different physical mechanisms for storing energy in solids.</strong> Comparing all five using actual material properties, rather than treating everything as an ordinary spring, would be worthwhile.</p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT:</strong> Can you make a 2000x800 png that has the math and equations and data in standard form for people to read. You cannot export math that renders in X Article Editor as math print format. And neither you nor X are using open lossless math format for sharing.</p>

<p class="x-unstyled"><strong>Full conversation with OpenAI GPT at </strong><br>
<a href="https://chatgpt.com/share/6ad8d974-c6fc-83e9-b694-9e7f817fa2da" target="_blank" rel="noopener">https://chatgpt.com/share/6ad8d974-c6fc-83e9-b694-9e7f817fa2da</a></p>
