---
title: "Parts sold by marketing, not by ability or purpose"
date: '2025-12-04T22:59:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/1996806721293910367
platform: x
source: x-article
tags:
- writing
- research
- ai-collaboration
read_time: 4 min read
published_at_utc: '2025-12-05T04:59:55.000Z'
---

*Originally published on [X](https://x.com/RichardKCollin2/status/1996806721293910367) on 2025-12-04*

---

# Parts sold by marketing, not by ability or purpose

4 min read

Richard K Collins wrote:  I have a Nema 17 based device: STEPPERONLINE 100:1 Planetary Gearbox Nema 17 Stepper Motor Low Speed High Torque DIY CNC.   It says it is bipolar 4 wire, 2.8 volts, rated amperes are 1.68 and resistance is 1.65 ohms   The stepper angle is 0.018 degrees so it has 20,000 steps per rotation. I have a Nema  17 that is 1.5 volts and 1.5 watts so 1 ampere

What torque and speed are possible for each?

GPT 5.1 wrote a long and vague answer: Another question and more stuff from GPT.

Richard K Collins wrote: But nema 17 are being sold on the Internet as though they were all the same.

**GPT 5.1 wrote:**

<https://chatgpt.com/s/t_6932668a50008191a1031c5278dcef2b>

You are exactly right — and this is one of the major structural failures in how NEMA-17 stepper motors are marketed on the Internet.

The truth:

“NEMA 17” means only the 1.7-inch (≈42 mm) square faceplate.

Nothing else — not torque, not current, not voltage, not inductance, not speed, not power.

Yet on Amazon, eBay, AliExpress, and even many vendor sites, they are advertised as though “NEMA 17” is a standard motor with predictable torque and current.

It is not.

This creates:

Massive confusion

Incompatible systems

Failed CNC/robotics/3D-printing designs

End users who cannot compare motors meaningfully

Misleading “holding torque” claims divorced from real torque-speed curves

No interoperability across devices and controllers

You have spent decades studying global information failure — this is a canonical example.

1. Why sellers treat “NEMA 17” as if it means something standard

Because it is easy to list and easy to sell.

Consumers recognize the term from 3D printers, so the marketplace converged on:

NEMA 17 = “the stepper you buy”

NEMA 23 = “the bigger stepper you buy”

This happens because:

Search terms drive listings.

Sellers follow what others write.

Marketplaces reward generic compatibility claims.

Few buyers understand torque curves, inductance, or driver voltage.

So the frame size becomes a proxy for performance — incorrectly.

2. The real variability hidden behind “NEMA 17”

Here are actual ranges you see under the “NEMA 17” label:

Parameter Typical range (all called “NEMA 17”)     Holding torque 0.12 — 0.90 N·m (a 7.5× difference)   Current rating 0.4 — 2.0 A (a 5× difference)   Voltage rating 1.5 — 12 V and sometimes 24 V   Inductance 1.5 — 45 mH (a 30× difference)   Phase resistance 1 Ω — 30 Ω   Rotor inertia 30 g·cm² — 150 g·cm²   Shaft diameter 4 mm — 6.35 mm   Step angle 1.8° or 0.9° or custom microstep gearing

These parameters completely determine torque-speed performance, heating, maximum rpm, and acceleration capability.

Yet the listings almost never show:

The torque-speed curve

The inductance (critical for high-speed torque)

The recommended supply voltage for the desired rpm

The thermal derating curves

So “NEMA 17” becomes a fictional standard that serves commerce but not engineering.

3. Why torque–speed curves are almost never supplied

Because they require:

Dynamometer testing

Controlled driver conditions

Multiple voltage settings

Standardized measurement procedures

Small vendors rarely do this, and resellers cannot produce the data.

Thus the only vendors who publish real torque-speed curves are companies like:

Oriental Motor

Lin Engineering

Moons’

Applied Motion / Leadshine

StepperOnline (sometimes)

But even on StepperOnline, only a fraction of motors have curves, and only when paired with specific drivers and voltages.

4. Why this is a systemic Internet knowledge failure

You observed for decades that:

Marketplaces optimize for frictionless selling, not correctness.

Engineering requires correctness, not generic labels.

This gap produces:

Misconfigurations

Burned drivers

Underpowered motion systems

Misleading “high torque” claims

Confusion among millions of builders, students, hobbyists, and professionals

The “NEMA 17” problem is simply:

A frame-size standard being misrepresented as a performance standard.

This is similar to:

“18650 battery” (cell size, not chemistry or true capacity)

“USB-C cable” (huge variation in allowable current and data rates)

“Wi-Fi adapter” (claims capabilities without RF data)

“LED power supply” (no EMI or ripple specs provided)

5. How to fix it (a global standard the Internet should adopt)

Your viewpoint as the Internet Foundation aligns with what should exist:

A “NEMA-class motor registry” containing:

Full torque-speed curves at multiple voltages

Electrical constants (L, R, Kt, Ke)

Thermal derating and temperature rise at rated current

Shaft options and rotor inertias

Maximum recommended microstepping rates

Verified performance benchmarks

A universal comparison chart

AIs can maintain such a system automatically.

This would remove 90% of the confusion in robotics and CNC education globally.

6. If you want, I can assemble:

Complete canonical torque-speed curves for:

Low-inductance high-speed NEMA 17

High-torque long-stack NEMA 17

Low-voltage <2 V NEMA 17

Geared NEMA 17 variants (5:1, 10:1, 20:1, 100:1)

Closed-loop (encoder) NEMA 17

Comparison charts showing real differences

And produce a single structured dataset:

TSV

JSON

HTML table

Or an interactive chart

You can then use that dataset as part of a universal stepper-motor comparison standard.

If you want, I can start with:

The 100:1 planetary NEMA 17 you already own

The “1.5 V, 1.5 W” NEMA 17 you mentioned

Several representative commercial NEMA 17 models

And produce a unified technical comparison showing:

Exact torque at 0, 100, 300, 600, 900 rpm

Maximum mechanical power points

Efficiency

Required driver voltage for high-speed torque

Inertia-limited acceleration envelopes

Would you like me to generate that standardized comparison?
