---
title: "Hours to make a simple plot of  gravitational spectrum"
date: '2026-01-18T11:02:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2012933706659303518
platform: x
source: x-article
tags:
- writing
- research
- ai-collaboration
read_time: 2 min read
cover_image: /assets/images/articles/G-9ff5lWMAEnFrj.jpg
published_at_utc: '2026-01-18T17:02:48.000Z'
---

*Originally published on [X](https://x.com/RichardKCollin2/status/2012933706659303518) on 2026-01-18*

---

![Article cover image](/assets/images/articles/G-9ff5lWMAEnFrj.jpg)

# Hours to make a simple plot of  gravitational spectrum

2 min read

Full conversastion iwth OpenAI GPT 5.2 at <https://chatgpt.com/share/696cc93f-e53c-800b-a628-60f3b420de95>

Richard's initial prompt:  Here is a list of the 4096 second HDF5 files from GWOSC in my working directory this morning.  Each 4096 second files contains 16384 samples per second strain data from a gravitational wave sensor.    16384 = 2^14 and 4096 = 2^12, so there are 2^26 = 67,108,864 samples per file.  Can you write a c program to read one of these HDF5 files, get the strain data, then calculate the Fourier transform  (FFT) for exactly 2^26 = 67,108,864 points?  For instance, for the most recent one,

In that directory,   /media/richard/Models/_GravityWave/O3b/

'1257275392 V-V1_GWOSC_O3b_16KHZ_R1-1257275392-4096.hdf5'

There are supposed to be some narrow line  spectra in these files because the strain data contains many operational and physical resonances and signals from the facility.  Once I can inventory the line frequencies.  In the paper,  Tracking Spectral Noise Lines in Advanced LIGO Data by Gillian Dora Beltz-Mohrmann from 3 Aug 2015,  they used GWpy, numpy, and scipy for the Fourier transform (FFT) and power spectral density (PSD). Particularly, they use "heterodyning" to follow the individual line frequencies' amplitude, phase and power over time.  This allows them to extract the phase over time for individual frequencies.

I attached Figure 4 and Figure 5.  Can you make a c program that reproduces their results and allows working with any specific frequencies in these individual files.  And, later, for contiguous sets of these files?    These files have a unique GPS time  that identifies them.  So that example can be referred to uniquely as "1257275392"

"/media/richard/Models/_GravityWave/O3b/1257275392 V-V1_GWOSC_O3b_16KHZ_R1-1257275392-4096.hdf5"

Two separate programs would keep this modular.  GW4096_16384FFT.c can read an HDF5 file and create the FFT file such as   ./GW4096_16384FFT 1257275392 -0 "1257275392 GW4096_16384FFT.bin"  Another program, GW4096_16384Frequencies.c, could read the bin file and track particular frequencies.

Since this is aimed at making dynamic gravitation field measurements more accessible on the Internet, as part of the Internet Foundation goals, it should be clearly written and documented,

Particularly, the tools and methods should be lossless, complete and readily accessible to any AI for helping humans learn and use gravitational field tools, data and systems.   For all these strain data, the strain must be translated to displacements in zeptoMeters, by multiplying by the total Length in the two arms.  L = Lx + Ly.
