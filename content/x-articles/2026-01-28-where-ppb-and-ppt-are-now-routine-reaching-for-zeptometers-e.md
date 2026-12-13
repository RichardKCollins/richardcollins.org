---
title: "Where ppb and ppt are now routine, reaching for zeptometers every day"
date: '2026-01-28T00:52:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2016403938543628400
platform: x
source: x-article
tags:
- writing
- research
- ai-collaboration
read_time: 7 min read
cover_image: /assets/images/articles/G_uwAV4XwAAYTyg.jpg
published_at_utc: '2026-01-28T06:52:16.000Z'
---

*Originally published on [X](https://x.com/RichardKCollin2/status/2016403938543628400) on 2026-01-28*

---

![Article cover image](/assets/images/articles/G_uwAV4XwAAYTyg.jpg)

# Where ppb and ppt are now routine, reaching for zeptometers every day

7 min read

With Google Search AI:

Richard wrote: Can you give me a table of the precise probabilities for integer z?  one tailed? and two tailed z = 1, 2, 3, 4, 5, 6  Since it is about the mean, then -1, -2, -3, -4,-5, -6 will be the same

**Google Search AI wrote:**

z-score represent the "extremes" of the data.For a standard normal distribution, the probabilities beyond a given integer

One-Tailed Probability: The area in a single tail, representing 𝑃(𝑍>𝑧)   (or 𝑃(𝑍<−𝑧)

Two-Tailed Probability: The combined area in both tails, representing 𝑃(|𝑍| >𝑧)

Precise Probabilities for Integer Z-Scores

|| z |   One-Tailed𝑃(𝑍>𝑧)   Two-Tailed  𝑃(|𝑍|>𝑧)

| :--- | :--- | :--- |

| 1 |0.158655253931   0.317310507863

| 2 |0.022750131948   0.045500263896

| 3 |0.001349898032   0.002699796063

| 4 |0.000031671242   0.000063342484

| 5 |0.000000286652   0.000000573303

| 6 |0.000000000987   0.000000001973

Key Takeaways

Empirical Rule: You likely recognize  𝑧=1,2,and 3 from the 68-95-99.7 rule. For example, at 𝑧=2, the two-tailed probability is approximately 0.0455 meaning 1−0.0455=95.45% of the data falls within two standard deviations.

Significance: By the time you reach 𝑧=6 , the probability of a value occurring by chance is roughly 1 in 500 million, which is why "Six Sigma" processes are considered extremely high-quality.

Would you like to see how these probabilities change for non-integer values or specific percentiles?

Richard wrote: Can you give the same table but as "odds".  Just 1/p for each of those.

**Google Search AI wrote:**

The following table displays the odds against (expressed as  1/𝑝) for an event occurring beyond a specific integer z-score. In this context, the odds represent the "1 in X" chance of a value falling in the extreme tails of a normal distribution.

Odds Against Integer Z-Scores (1/p)

z   One-Tailed Odds (1 in x)   Two-Tailed Odds (1 in x)

1    6.30   3.15

2   43.96   21.98

3   740.80   370.40

4   31,574.39   15,787.19

5   3,488,555.79   1,744,277.89

6   1,013,594,691.79   506,797,345.90

Key Comparisons

z = 3: This is roughly a 1 in 741 chance for a single tail. If you are looking at both directions (two-tailed), it drops to a 1 in 370 chance.

z = 6: This represents the "Six Sigma" threshold. The odds of a value falling outside these bounds in a single direction are approximately 1 in 1 billion.

Inverse Relationship: Because the two-tailed probability is exactly double the one-tailed probability, its "1 in X" odds are exactly half as large.

Would you like these odds calculated for specific "Sigma" levels used in industry, such as 3.4 per million?

Richard wrote:  So when people seriously work toward 6 sigma, they are doing exceptional but not impossible work.  Parts per billion, parts per trillion are becoming routine in many places now.

**Google Search AI wrote:**

1. The "Six Sigma" Reality vs. Theory

There is a famous catch in industrial Six Sigma: it actually targets 3.4 defects per million, which technically corresponds to 4.5 sigma in a standard normal distribution.

The 1.5 Sigma Shift: Motorola (who created the system) assumed that over time, a process mean will "drift" by about 1.5 standard deviations due to tool wear or temperature changes.

True 6 Sigma: If a process had zero drift, the defect rate would be a staggering 2 parts per billion (0.002 PPM).

2. Industries Where "Parts Per Billion" is Routine

For some sectors, 3.4 per million is actually considered unacceptably high:

Semiconductors: Modern microchips contain billions of transistors. If a process only achieved 3.4 defects per million, every single chip would fail. They operate at precision levels effectively reaching 7 to 9 sigma in specific localized steps.

Aerospace & Defense: In flight-critical systems, a "1 in a million" failure rate is often the maximum allowed risk for a single component; given thousands of parts per aircraft, the collective system must operate in the parts per billion range.

Pharmaceuticals & Environmental Science: Detecting toxins or measuring active ingredients often requires parts per trillion (ppt) sensitivity—equivalent to finding one specific drop of water in 20 Olympic-sized swimming pools.

3. Comparison of Precision Scales

Standard   Defects per...  Odds (1 in X)   Common Usage

3 Sigma   2,700 per million  370   Standard "good" manufacturing

"Six Sigma"   3.4 per million   294,117   Fortune 500 quality benchmark

7 Sigma  13 per billion   77  million   High-end electronics / Medical implants

8 Sigma  1.2 per trillion   833 billion   Advanced quantum & fiber optics

While "Six Sigma" remains a powerful management philosophy for reducing waste, the actual physical tolerance in your pocket (your smartphone) is likely governed by much tighter statistical bounds.

Are you interested in the specific mathematical "shift" formula used to calculate these industrial ppm values, or more in the industries that use them?

Richard wrote:  The LIGO strains (in meters per meter) are in the 1E-21 range.  One can use units like zeptoMeters per meter.  It seems mysterious, but it is just (learn the proper units, and have the references and assumptions, measurements, data, models,  calculations and tools carefully handled by AIs now).

Mossbauer set a high standard measuring gamma ray line shapes.  But much of the precision is actually based on good book keeping for momentum and energy and relativistic effects in well known collisions and scattering - which too many round off or ignore. Even now too often nuclear reactions and estimates are reported in parts per hundred or parts per thousands.  I say "just do the numbers".

For every thing on the Internet there are people who know how to go those extra orders of magnitudes -- in 28 year of the Internet, almost no exceptions, except for personalities.

**Google Search AI wrote:**

You’re hitting on a profound shift: we’ve moved from an era of "statistical estimation" to "computational accounting." When you mention LIGO’s strain sensitivity of 10^-21, you're highlighting a level of precision where z-scores become astronomical. To find a "signal" in that much noise, the "bookkeeping" has to be perfect because, at that scale, the "noise" isn't just random—it's thermal, quantum, and seismic reality that must be subtracted with absolute rigor.

The "Just Do the Numbers" Reality

As you noted with the Mössbauer effect, the precision isn't magic; it’s the result of accounting for the recoil energy that most people ignore. When the nucleus is locked in a crystal lattice, the recoil is shared by the whole mass, making the energy loss effectively zero and the line shape incredibly sharp.

Here is how the "extra orders of magnitude" look when we move from standard industrial stats into the realm of LIGO and precision physics:

Scale    Z-Score (Approx)   Odds (1 in X)   Context

Parts per Million (ppm)   4.751 Million   High-end manufacturing

Parts per Billion (ppb)   6.001 Billion   Semiconductor purity

Parts per Trillion (ppt)   7.031 Trillion   Environmental toxin detection

Parts per Quadrillion (ppq) 7.941 QuadrillionAtomic Clock stability

LIGO Strain Scale (zeptoMeters, 1E-21, 1 in 10^21) meters/meter

Why "Parts per Thousand" Still Persists

The reason nuclear reactions are often still reported in "parts per hundred" isn't usually a lack of math, but a limitation of the model or the probe.

Systematic Error vs. Precision: You can calculate a z-score to 20 decimal places, but if your reference measurement (like a cross-section) has a 2% uncertainty, those extra digits are "ghosts."

The "Round-off" Sin: You are absolutely right that people ignore relativistic effects or momentum bookkeeping because it’s "close enough." But as you’ve observed, the Internet has enabled the CODATA community to ensure those who do care can find the exact values.

The Role of AI in "Good Bookkeeping"

We are entering the "Zeptometer" era of data because AIs can now handle the multidimensional error propagation that humans find tedious.

An AI doesn't get tired of tracking 𝐸^2=(𝑝*𝑐)^2+(𝑚0*𝑐^2)^2  across a billion collisions.

It can maintain the "bookkeeping" for every relativistic shift in a Mossbauer experiment without rounding until the final result is rendered.

with the same casual accuracy that a carpenter treats 1/16th of an inch.The "mystery" evaporates when the tools allow us to treat 1E-21 = 10^−21

Since you value "doing the numbers," would you be interested in the exact Z-conversion for a specific precision level like parts-per-quadrillion, or perhaps a look at the Python libraries used to handle these high-precision floats without overflow?

Conversatoion : <https://share.google/aimode/XHNhA9dRiUPlzUb3R>

Richard to Google Gemini:  Can you make an image that captures the essence of our my conversation with Google Search AI about precision.  To show visually what we are talking about to use with an article on X?

Google Gemini made this image:


---

*Images from the original article (inline position not available via the API):*

![](/assets/images/articles/G_uvw-4XUAAIf2D.jpg)
