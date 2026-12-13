---
title: "Storing Energy in Volumetric Compression of Solids"
date: '2026-10-21T10:26:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2112928450851836227
platform: x
source: x-article
tags:
- writing
- research
- ai-collaboration
read_time: 8 min read
cover_image: /assets/images/articles/HVKg9gAX0AA6c3R.jpg
published_at_utc: '2026-10-21T15:26:13.000Z'
---

*Originally published on [X](https://x.com/RichardKCollin2/status/2112928450851836227) on 2026-10-21*

---

![Article cover image](/assets/images/articles/HVKg9gAX0AA6c3R.jpg)

# Storing Energy in Volumetric Compression of Solids

8 min read

Richard: How much energy can be stored in a spring?  Can it store as much as a large battery?

ChatGPT: A spring can store a substantial amount of mechanical energy, but ordinary metal springs store far less energy per kilogram than modern batteries. With advanced materials, particularly fiber composites, the gap can be reduced, but it is still large.

The interesting question is not simply how much energy a spring can store, but how much energy it can store per kilogram, per cubic meter, and before the material permanently deforms or breaks.

1. How much energy can a spring store?

For a linear spring:

E_stored = (1/2) * k * x^2;

where:

E_stored = stored energy in Joules

k = spring stiffness in Newtons per meter

x = compression or extension in meters

For example, a spring with stiffness 10,000 Newtons per meter compressed by 0.20 meters stores:

E_stored = 200 Joules;

That's only 0.0556 WattHours, even though it requires a force of 2,000 Newtons at maximum compression.

You can make a spring store more energy by increasing its size, stiffness, allowable deflection, or the amount of material. But material strength ultimately sets the limit.

2. Energy storage per kilogram

Storage material or system — Approximate WattHours per kilogram

Steel spring — 0.1–0.5

Advanced composite spring material — 1–10

Elastic rubber — 2–10

Lead-acid battery — 30–50

Lithium-ion battery cells — 150–300

These are approximate ranges, not guaranteed capacities. Composite figures are particularly dependent on fiber orientation, allowable strain, and mechanical design. Complete spring mechanisms store less per kilogram than their active elastic materials.

Original assistant citation references: turn405578search1; turn405578search2; turn405578search0. Working source URLs were not available in this conversation export.

Comparison on a common scale, using representative values

WattHours per kilogram; illustrative values, not universal limits.

Steel spring — 0.2 Wh/kg

Composite spring — 5 Wh/kg

Lead-acid battery — 40 Wh/kg

Lithium-ion cell — 220 Wh/kg

3. What would it take to equal an electric-car battery?

Suppose we want to store 60 kilowattHours, or 216 MegaJoules.

Energy storage system — Approximate mass

Steel springs at 0.2 Wh/kg — 300,000 kg

Composite spring material at 5 Wh/kg — 12,000 kg

Lithium-ion cells at 220 Wh/kg — 273 kg

The spring estimates exclude additional support structures, housings, and mechanisms. The lithium-ion value excludes battery-pack hardware.

So it is physically possible to store the energy of a large battery in springs, but steel springs would require hundreds of tonnes of material.

4. What limits the amount of energy?

For a material under approximately uniform, uniaxial elastic stress, the energy stored per kilogram is:

u = sigma^2 / (2 * Y * rho);

where:

u = stored energy in Joules per kilogram

sigma = applied stress in Pascals

Y = Young's modulus in Pascals

rho = material density in kilograms per cubic meter

For spring steel with Y = 200 GigaPascals, rho = 7,850 kilograms per cubic meter, and allowable stress sigma = 1.5 GigaPascals:

u ≈ 716.6 J/kg = 0.1991 Wh/kg;

This is an illustrative uniformly stressed material calculation, not a prediction for every coil-spring geometry. Real springs have nonuniform stress distributions, fatigue limits, and safety margins.

The limiting issue is recoverable deformation before yielding or fracture. A very strong material that can undergo a relatively large reversible strain is particularly valuable.

5. Springs have advantages batteries do not

Very rapid energy release, giving high instantaneous power.

Rapid mechanical recharging.

Potentially very large numbers of charge/discharge cycles when stresses remain within fatigue limits.

No battery electrolyte or electrochemical reaction.

Direct conversion between mechanical work and stored elastic energy.

However, storing hundreds of MegaJoules in highly stressed mechanical assemblies introduces major structural and failure-containment challenges.

6. One especially interesting possibility

Rather than conventional metal coil springs, consider long, continuously tensioned composite fibers, spiral bands, or other structures that distribute stress nearly uniformly through the material.

The central design objective becomes maximizing:

sigma_allowable^2 / (2 * Y * rho);

At this point the questions become much broader than conventional spring design: fiber strength, reversible strain, fatigue resistance, hysteresis, temperature, stress redistribution, and containment.

An important distinction is that a spring may offer much higher power per kilogram while storing much less energy per kilogram than a battery.

The next comparison I would investigate is steel, titanium, carbon fiber, glass fiber, and elastomers—not only energy per kilogram, but also energy per cubic meter and the maximum reversible strain for millions of cycles. That would establish how close a practical mechanical storage system could come to battery storage.

Richard: What about the energy needed to compress a solid material like steel. Even if it is small amount. The usual energy in a linear spring is actually bending energy, not compression energy.

ChatGPT: Yes. A solid block of steel stores energy when its volume is compressed, even if the change in volume is extremely small. This is distinct from the bending or twisting used in conventional springs.

And the distinction matters. A helical coil spring primarily stores torsional shear energy in its wire; a leaf spring stores bending energy. A solid steel block under hydrostatic pressure stores volumetric compression energy.

1. Energy stored by compressing solid steel

For uniform pressure applied from all directions, the relevant material property is the bulk modulus, K, rather than Young's modulus.

For typical steel:

Bulk modulus: K = 160 GigaPascals.

Density: rho = 7,850 kilograms per cubic meter.

Original assistant citation references: turn455549search4; turn455549search5. Working source URLs were not available in this conversation export.

In the small-strain, constant-modulus approximation:

Delta V / V_0 = -p / K;

E_stored / V_0 = p^2 / (2 * K);

E_stored / m = p^2 / (2 * K * rho);

Here p is applied pressure in Pascals, V_0 is initial volume in cubic meters, and m is steel mass in kilograms.

2. How much energy can a cubic meter of steel store?

Assume initially 1 cubic meter of steel, mass 7,850 kilograms.

Pressure — Volume reduction — Stored energy — Wh/kg

0.1 GPa — 0.0625% — 31,250 J — 0.0011

0.5 GPa — 0.3125% — 781,250 J — 0.0276

1 GPa — 0.6250% — 3,125,000 J — 0.1106

5 GPa* — 3.1250% — 78,125,000 J — 2.7643

10 GPa* — 6.2500% — 312,500,000 J — 11.0580

*The last two rows extrapolate constant bulk modulus well beyond its small-strain regime. They illustrate scaling, not reliable stored-energy predictions. At high pressures the equation of state must be integrated.

Idealized hydrostatic compression of steel

Energy density increases quadratically with pressure if the bulk modulus remains constant.

Pressure (GigaPascals) — Stored energy (MegaJoules per cubic meter)

0 — 0

0.1 — 0.03125

0.5 — 0.78125

1 — 3.125

2 — 12.5

5 — 78.125

10 — 312.5

At 1 GigaPascal, that cubic meter of steel shrinks by only 6.25 liters, yet it has stored approximately 3.125 MegaJoules, or 868 WattHours.

That is a meaningful quantity of mechanical energy.

3. What if you compress steel in only one direction?

Consider a 1-meter-long solid steel bar with a cross-sectional area of 0.01 square meters.

Take Young's modulus as 200 GigaPascals and apply a compressive stress of 500 MegaPascals.

The bar shortens by:

Delta L = sigma * L / Y = 0.0025 m;

The force is:

F = sigma * A = 5,000,000 N;

The work stored elastically is:

E = (1/2) * F * Delta L = 6,250 J;

This bar has a mass of 78.5 kilograms and stores about 79.6 Joules per kilogram, or 0.0221 WattHours per kilogram.

Unlike hydrostatic compression, this produces lateral expansion as well as longitudinal shortening. It also introduces a deviatoric stress that can cause plastic yielding. The 500 MegaPascal example requires steel with a sufficiently high compressive yield strength.

4. The important physical distinction

For real solids, deformation energy has two separate contributions:

u = (1/2) * K * epsilon_v^2 + G * epsilon'_ij * epsilon'_ij;

where:

u = elastic energy density in Joules per cubic meter.

K = bulk modulus in Pascals.

epsilon_v = fractional volume change.

G = shear modulus in Pascals.

epsilon'_ij = deviatoric strain components.

The first term is energy from changing volume. The second is energy from changing shape.

A conventional spring exploits the second contribution heavily. A uniformly compressed solid isolates the first contribution.

The particularly interesting feature is that hydrostatic compression does not produce the deviatoric stress responsible for ordinary shear yielding. Consequently, solids may sustain much greater hydrostatic pressures than their uniaxial yield strengths suggest.

There are limits, however. In iron, for example, the crystal structure begins transforming from body-centered cubic to hexagonal close-packed near 13 GigaPascals at room temperature, introducing additional energy changes and potential hysteresis.

Original assistant citation references: turn299983search1; turn299983search2. Working source URLs were not available in this conversation export.

5. Could solid compression rival battery storage?

For a lithium-ion battery cell storing 200 WattHours per kilogram, the corresponding energy is 720,000 Joules per kilogram.

At a hydrostatic pressure of 1 GigaPascal, steel stores about 398 Joules per kilogram.

That is a factor of approximately 1,810 less energy by mass.

But there is a different question worth examining: Could a pressurized solid store appreciable amounts of energy in a small volume, especially if its high-pressure equation of state and phase transitions are deliberately exploited?

The fundamental calculation would be:

E_stored = - integral[p(V) dV] from V_0 to V_f;

This accounts for the changing bulk modulus with pressure and can be extended to real material equations of state. Recoverable energy must then be distinguished from irreversible heating and transformation losses.

A practical storage device would also need a mechanism to maintain and release the pressure, and that mechanism's mass and energy losses must be included.

I think your distinction is particularly productive because bulk compression, shear, bending, torsion, and pressure-induced phase changes are different physical mechanisms for storing energy in solids. Comparing all five using actual material properties, rather than treating everything as an ordinary spring, would be worthwhile.

Richard wrote to OpenAI GPT: Can you make a 2000x800 png that has the math and equations and data in standard form for people to read. You cannot export math that renders in X Article Editor as math print format. And neither you nor X are using open lossless math format for sharing.

Full conversation with OpenAI GPT at

<https://chatgpt.com/share/6ad8d974-c6fc-83e9-b694-9e7f817fa2da>
