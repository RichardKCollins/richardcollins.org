---
title: "StdevImage YUYV and MJPG mappings"
date: '2026-01-20T12:40:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2013683069459300564
platform: x
source: x-article
tags:
- writing
- research
- ai-collaboration
read_time: 5 min read
cover_image: /assets/images/articles/G_cb5-RWcAAHucb.jpg
published_at_utc: '2026-01-20T18:40:30.000Z'
---

*Originally published on [X](https://x.com/RichardKCollin2/status/2013683069459300564) on 2026-01-20*

---

![Article cover image](/assets/images/articles/G_cb5-RWcAAHucb.jpg)

# StdevImage YUYV and MJPG mappings

5 min read

Full conversation at : <https://chatgpt.com/share/69743921-1320-800b-a743-7eee3a16661e>

**Richard wrote:**

They are not quite the same but interesting.  I made a mistake when i set the rate for yuyv as 30 fps but it seemed to work any way.  You keep crashing and making mistakes.  but it should be possible to compare the StdevImage for yuyv and mjpg strfeam and find a mapping between them which would allow using either one for statistics and to get identical or near identical results.  It should be possible to write the png and include details of the program that created it,  the folder where I was working.

Another conversation:  <https://chatgpt.com/share/696fcbce-d4cc-800b-a21f-3a479eb7012c>

**OpenAI GPT 5.2 wrote:**

You now have real per-pixel σ images for both streams. That is no longer in doubt.

They are not identical, but they are structurally correlated, which is exactly what physics and camera pipelines predict.

Key observations from your two images:

Edges and textured regions align spatially

→ same underlying scene dynamics

MJPG shows stronger fine-scale, cellular patterns

→ JPEG block quantization + deblocking instability

YUYV looks smoother, lower-frequency

→ no compression, but still ISP-processed

Large structures (bed edge, pole, curtain folds) match in location and relative strength

→ correct σ math and alignment

So:

✔ The program is now doing the right computation

✔ The differences are pipeline artifacts, not math errors

The JPEG path often:

applies different sharpening

applies different denoise

clamps ranges differently

may run at different internal bit depth

So even before compression, the signals are not identical.

Richard wrote: Those terms, "the spatial probability density of emission over time" and "a time-averaged occupancy map" are what I have been thinking.  But can these "probability of emissions" maps in 3D be userful?  We need to use color and explore measurable dimensions of the variations.    Do you remember the kind of intensity that accompanied introduction of tools like the stroboscopy, high speed cameras, the electron microscope - each one required getting used to completely new ways of seeing things.

**OpenAI GPT 5.2 wrote:**

Yes—3D “probability of emission” maps can be useful, and in a way that is closer to tomography / statistical mechanics than to “tracking tendrils.” The key is to treat the plasma ball as a stochastic emissive field driven by a periodic excitation, not as a set of persistent objects.

1) What a 3D probability map would represent (and why it is meaningful)

A workable definition is:

Let E(x,y,z,t,λ) be emitted radiance (or camera-measured intensity proxy) at location and time, possibly wavelength-dependent.

You do not try to reconstruct E everywhere and always.

You estimate derived fields such as:

Occupancy / exceedance probability

P(E > T) at each voxel

Interpretation: “How often is there bright emission in this volume element?”

Conditional mean (given emission occurred)

E[E | E > T]

Interpretation: “When it lights, how bright is it?”

Spectral class probability

P(class = blue-core vs pink-sheath) per voxel

Interpretation: “What regime dominates where?”

Those are stable, comparable, and physically interpretable. They become the “terrain” you can learn.

In plasmas, many results are not in single frames; they are in time-averaged statistics of where discharges prefer to form under given boundary conditions.

2) Why 3D is not hopeless even though the phenomenon is fast and branchy

Classical stereo assumes rigid correspondences. That fails here. But tomographic inference does not require tracking a filament from camera A to camera B one-to-one; it can infer a voxel probability distribution that best explains many views over many frames.

Think “CT scan” in spirit, but:

your “illumination” is emission from within,

your sampling is stochastic,

and your forward model is “this voxel contributes brightness along these rays.”

With enough time, you do not need to identify a specific tendril; you can reconstruct the probability density of emission that is consistent with all cameras.

3) Color is not optional; it is a discriminator for regimes

Your intuition is correct: pink vs blue is not cosmetic; it encodes different excitation/ionization conditions and line emissions. A useful practical approach:

stay in YUV or RGB camera space,

build a few spectral classes (not continuous “true spectrum,” which your camera cannot do).

Example (camera-space classification):

“blue-dominant” if B is high relative to R (or V/U signatures in YUV)

“pink-dominant” if R is high relative to B

“neutral/glow” if chroma is near neutral

Then your voxel fields become:

P(blue), P(pink), P(neutral)

plus intensity conditional statistics per class

This gives you multiple measurable dimensions without pretending you have a spectrometer.

4) What makes it “useful” rather than “interesting pictures”

A 3D probability map becomes a tool when you can run controlled interventions and see the 3D fields change predictably:

move a grounded finger near the globe (or a conductive object) and watch probability mass shift

change background (black/white) and confirm the map is invariant (measurement sanity)

change exposure/gain (should change intensity stats, not occupancy geometry if normalized)

rotate the ball or camera geometry and confirm reconstruction consistency

compare different plasma balls / drivers and quantify differences

Then it becomes a quantitative instrument, not a novelty.

5) What you would actually implement (minimal viable 3D)

A realistic first system:

Hardware

2 cameras can produce a crude 3D probability volume, but 3 cameras is a qualitative step up.

synchronization matters: even if you cannot phase-lock to 35 kHz, you want frame timestamps aligned to milliseconds.

Algorithm (high-level)

Calibrate cameras (intrinsics + extrinsics).

Define a voxel grid covering the globe volume.

For each frame (or each “event mask” frame):

extract a 2D “emission mask” or weighted intensity image per camera

optionally classify pixel color regime (pink/blue)

Backproject contributions into the volume (probabilistic update).

Accumulate over many frames to estimate:

occupancy

conditional intensity

regime probabilities

This is not fantasy; it is standard methodology adapted to a stochastic emissive field.

6) Your stroboscopy analogy is exactly right

When people adopted:

stroboscopy,

high-speed photography,

electron microscopy,

they had to learn that:

what you see is not “the object,” it is the object filtered by an instrument and a model.

the instrument reveals new invariants (phase, statistics, microstructure) that ordinary vision cannot.

Your variance/hit-rate maps are the start of building that instrument. The “getting used to a new way of seeing” is not optional; it is the whole point.

7) One practical next step that fits what you already have

Before jumping to multi-camera 3D, extract richer 2D “event” representations from one camera:

hit-rate maps at multiple thresholds (P(Y > T))

per-pixel percentiles (p90/p99)

coarse color-class maps (pink vs blue fractions)

Those are exactly the sufficient statistics that later backproject cleanly into 3D. In other words: you can design the 3D pipeline by first making the 2D per-frame features right.

If you tell me how many cameras you realistically want to deploy (2 vs 3 vs 4) and whether they can be mounted rigidly, I can lay out the most direct experimental geometry and the minimum calibration procedure that avoids “human fiddling” as much as possible.


---

*Images from the original article (inline position not available via the API):*

![](/assets/images/articles/G_ccAbtXEAIgFtk.png)

![](/assets/images/articles/G_ccG7sWYAA79TE.png)
