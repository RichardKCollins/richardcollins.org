---
title: "From Fragmented Knowledge to a Shared Species Memory"
date: '2026-09-26T15:16:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2103941801530863870
platform: x
source: x-article
tags:
- writing
- research
- ai-collaboration
read_time: 47 min read
cover_image: /assets/images/articles/HTKw9luWIAEdKnH.jpg
published_at_utc: '2026-09-26T20:16:29.000Z'
---

*Originally published on [X](https://x.com/RichardKCollin2/status/2103941801530863870) on 2026-09-26*

---

![Article cover image](/assets/images/articles/HTKw9luWIAEdKnH.jpg)

# From Fragmented Knowledge to a Shared Species Memory

47 min read

Full conversation with OpenAI GPT at

<https://chatgpt.com/share/6ab8252c-5660-83e9-9de5-c8ffa51c811b>

Raw Neutrino and other Detector Data Streams

Richard wrote to GPT: Is there any neutrino experiment data accessible on the Internet?  Not paywalled, not registration-walled, not "email someone"-walled.  There are a lot of neutrino experiments using photomulitiplier tubes and photon detectors.  Is there any open data at all from any individual photo detector over time.  I want to look at the fine details of the individual signals over time to look for very very small changes.

OpenAI GPT created:

I’ll look specifically for genuinely anonymous-access data: direct downloads or browsable files, with priority on raw or near-raw PMT/SiPM waveforms, hit times, charge/ADC samples, and continuous/background streams rather than reconstructed neutrino events.

Searched 18 websites

A useful distinction is emerging: several collaborations publish “open data,” but most of it is reconstructed event catalogs. That is not what you want. The closest genuinely open material I am finding is IceCube’s older Open Data Format and some OPERA electronic-detector records; I’m checking how close those get to an individual detector’s native time sequence.

Yes. There is genuinely open neutrino-experiment detector data on the Internet, but the really interesting low-level material is surprisingly scarce. I found several things worth examining, including one IceCube resource that comes fairly close to what you are asking for.

1. IceCube — probably the best starting point

IceCube has an older Public Data Project / Open Data Format that is quite different from its modern high-level neutrino catalogs. It explicitly says its purpose is to provide calibrated data without reconstruction, consisting of triggers and arrays of photoelectron signals. For each detected photoelectron it retains charge, arrival time, and the physical location of the DOM that detected it. IceCube

The event record contains an absolute event start time specified in tenths of a nanosecond, event duration, triggers, and then individual hits as:

q, t, x, y, z

So you can isolate one DOM by its fixed (x,y,z) coordinate and examine its photon detections. IceCube

There are direct anonymous downloadable files—no registration. I verified that these links resolve directly to gzip data:

IceCube Open Data Format project

Two particularly useful sample files are directly exposed there:

IceCube large-channel-count sample, April 27 2013

IceCube neutrino-enriched sample, January 10 2013

There is also a test-data archive:

IceCube ODF test data

The important limitation is that these are triggered/filtered event streams, not continuous ADC recordings. The public description explicitly says this. IceCube

That distinction matters a lot for what you want to do.

2. IceCube has exactly the sort of continuous-baseline measurement you are imagining — but I have not found it publicly downloadable

This was especially interesting.

Every IceCube DOM contains a PMT followed by waveform digitizers. The ATWD samples at about 300 MSPS for 128 samples, while the fADC samples at 40 MSPS. IceCube Neutrino Observatory

More importantly, IceCube maintains a special Forced-Triggered (FT) dataset. These triggers deliberately occur when the channel has not crossed its normal detection threshold. They record the complete ATWD waveform primarily to monitor the individual DOM baselines and electronic noise. The majority of those records therefore contain electronic baseline/noise rather than photon pulses. IceCube Neutrino Observatory

That is almost exactly the dataset I think you are describing:

DOM -> ADC sample -> ADC sample -> ADC sample -> ...

repeated systematically over years.

IceCube researchers used FT records from 2011 through 2016 alongside normal event data to characterize PMT single-photoelectron response and noise. IceCube Neutrino Observatory

The same work says individual DOM response can be examined as a function of time, environmental conditions, software version and hardware differences, specifically mentioning long-term detector stability. IceCube Neutrino Observatory

But I have not found an unrestricted download of those FT waveform files. This is a striking example of the distinction between data existing and data being Internet-accessible.

3. There is nevertheless some long-term individual-DOM IceCube information openly sitting on the web

I found an IceCube researcher page containing extracted individual DOM hit rates for whole detector runs. It lists runs from 2011 through 2023, with roughly 5,400 DOMs represented in each run. IceCube User Web

That is not individual ADC waveform data, but it could be surprisingly useful for looking for very small slow variations.

For example, you could form for detector i:

r_i(t);

then remove its long-term mean:

δr_i(t) = r_i(t) - <r_i>;

and look for correlated residuals between widely separated DOMs:

C_ij(τ) = <δr_i(t) * δr_j(t+τ)>.

Because there are thousands of DOMs, correlated signals can potentially be extracted far below the noise of one sensor.

The page is here:

IceCube individual DOM hit-rate data

This one immediately caught my attention in the context of your question.

4. COHERENT has actual raw ADC waveforms openly downloadable

The COHERENT neutrino collaboration has released raw ADC waveform data from its CsI[Na] scintillation detector work.

Their official data page explicitly describes the 2023 release as being available “in the form of ADC waveforms.” Sites@Duke Express

The accompanying publication says explicitly:

“We share the data in the form of raw ADC waveforms”

rather than reconstructed event quantities. arXiv

COHERENT released-data page

There is an important qualification: this particular raw-waveform release concerns the CsI[Na] nuclear-recoil response/calibration measurements, rather than a continuous neutrino-observation time series. The collaboration's actual CEvNS physics releases are generally more reduced/binned. Sites@Duke Express

Still, if you want to understand the low-level statistics of a detector used by a neutrino collaboration—baseline structure, pulse shapes, ADC quantization, correlated electronic noise, tails, drifting parameters—this could be exceptionally useful.

5. OPERA has individual PMT measurements, but not waveform traces

CERN's Open Data Portal has completely anonymous OPERA neutrino-event downloads.

For example, one dataset contains 817 actual muon-neutrino interactions, including the electronic-detector hits. Each scintillator hit contains the measured PMT amplitudes from the two ends of the strip in photoelectrons. It also supplies the event timestamp. CERN Open Data

OPERA electronic detector open dataset

This is useful detector-level information, but it is one amplitude per PMT hit rather than the sampled PMT voltage waveform.

6. MicroBooNE is another potentially interesting case

MicroBooNE has released very large open samples—up to several terabytes—and its full artroot files contain essentially the experiment's internal event information. Those files are anonymously accessible using XRootD. MicroBooNE

MicroBooNE also has 32 PMTs for scintillation-light detection, and its public examples explicitly include an Optical Information.ipynb notebook for accessing optical detector information. GitHub

However, there is an important complication: these public samples are simulated neutrino interactions overlaid on real cosmic-ray detector data, rather than an unbiased continuous chronological detector record. MicroBooNE

That makes them less attractive for your particular purpose.

What I think is missing

I searched specifically for something like:

one physical PMT / SiPM channel + exact absolute time + every ADC sample + months or years of acquisition

and I have not yet found a neutrino experiment making that openly downloadable without credentials.

That is remarkable because the underlying experiments plainly collect such information.

Super-Kamiokande, for example, reports that approximately 13,000 PMTs are digitized; since its 2008 DAQ upgrade, each PMT's hits—about 4,500 hits/s per PMT—are recorded, producing more than 500 GB/day. 東京大学宇宙線研究所附属神岡宇宙素粒子研究施設

IceCube similarly has thousands of continuously operating PMTs and explicitly records noise/baseline calibration waveforms.

The datasets you and I would want are therefore already being generated:

detector ID;

absolute UTC/time standard;

sample number;

ADC count;

trigger state;

temperature;

high voltage;

gain/calibration state;

DAQ configuration;

quality/status flags;

preferably without removing the nominally uninteresting noise.

That last point is crucial. Their “noise” may be our signal.

For looking for very, very small effects, I would not begin by selecting reconstructed neutrinos. I would begin with the boring detector streams: dark counts, forced triggers, pedestal samples, baseline ADC traces, PMT hit rates, housekeeping, clocks and environmental channels.

Then correlations can be searched across:

PMT <-> PMT;

DOM <-> DOM;

detector <-> detector;

IceCube <-> Super-K;

neutrino detector <-> gravitational detector;

detector <-> geomagnetic field;

detector <-> atmospheric pressure;

detector <-> seismic activity;

detector <-> Sun/Moon/Earth geometry;

while maintaining the raw signal rather than accepting somebody else's event-selection ontology.

Of everything I found today, IceCube's forced-trigger dataset is probably the dataset I would most want to get access to, while the publicly accessible IceCube ODF samples, long-term DOM-rate files, and COHERENT raw ADC waveforms are things we can actually start examining now.

I can next dig one level deeper and try to find every anonymously downloadable low-level neutrino-detector dataset I can locate, including forgotten university servers, Zenodo records, CERN Open Data, Fermilab public XRootD areas, IceCube user directories and calibration releases—and separate them into raw ADC waveform / photon-hit sequence / detector rates / reconstructed-event data. That could turn up considerably more than the experiments' official “Open Data” landing pages advertise.

Richard wrote to GPT:  I have the exact same question for all the radio telescope arrays.  I can get to data from seismometer, gravimeter, magnetometer, electric field, lightning (getting locked into proprietary closed network), weather data (fought over by competing groups), open cameras (mostly lossy formats), multispectral remote sensing camera in space (lossy formats). There are lots more. But it gets pretty depressing, so many gate keepers and people saying "Oh, no one would every want that" or "it is too big (because we keep it on our supercomputer and never have to worry about bandwidth or paying for data".

OpenAI GPT created:  Yes. And radio astronomy makes the distinction you are making especially stark.

The physically interesting object is often

antenna -> amplifier -> ADC -> voltage samples as a function of time

but what gets called "open data" is commonly

antenna voltages -> channelization -> correlation -> calibration -> flagging -> averaging -> imaging -> catalog.

Every arrow can destroy information that someone looking for an unanticipated weak correlation might need.

After checking the current archives, I would divide the radio-telescope situation this way.

FacilityWhat existsAnonymous Internet access?How close to what you want?LWA / LWA1Individual-dipole voltages, both polarizations; continuous narrowband and burst widebandArchive is publicly browsable; I have not yet verified anonymous access to the actual large raw-voltage payloadsExcellent technicallyBreakthrough Listen / GBT & ParkesBaseband/raw voltage filesYesExcellent, although generally receiver/backend streams rather than every element of an arrayVLA / VLBA / NRAORaw correlator output / interferometric visibilitiesYes for non-proprietary dataGood, but original antenna voltage samples are goneOVRO-LWA solar archiveLong-term spectrograms and spectral imagesYes, anonymous S3Very useful time series, but processedASKAPSurvey products on anonymous AWSYesMostly too processedMWAActual raw Voltage Capture System dataNo for your criterionExcellent data, badly gatedLOFARRaw station voltages/TBB and interferometric productsNo for your criterionExcellent data, account/manual-staging gatedMeerKATVisibility/raw-ish observational productsNoRegistration/token gated

There are two particularly important discoveries.

LWA is almost exactly the instrument I would design for this experiment

LWA1 has 256 dual-polarization dipoles. Its transient-buffer system bypasses normal beamforming.

The TBN — Transient Buffer Narrowband — mode records every individual dipole, both polarizations, continuously. It can operate at sample rates from 1,000 through 100,000 complex samples/s. LWA Lab

Its file records contain an antenna/stand identifier, time tag and complex samples. At maximum rate the samples are 8+8-bit complex integer. LWA Software Library Documentation

So conceptually the data are exactly:

absolute time;

dipole 1 X voltage;

dipole 1 Y voltage;

dipole 2 X voltage;

dipole 2 Y voltage;

...;

dipole 256 X voltage;

dipole 256 Y voltage.

That is enormously better for your purpose than an astronomical image.

There is also TBW — Transient Buffer Wideband. It records actual digitizer samples from all antennas at 196 million samples/s, with 12-bit or 4-bit samples. The wideband recording is necessarily short; historically it was about 61 ms at 12 bits. LWA Lab

An LWA technical description is remarkably explicit:

“records the raw digitized signal directly for each polarization and antenna.” LWA Lab

And this is not theoretical. One published experiment took 193 TBW captures from 240 operating dipoles, amounting to about 2.5 TB of original time-domain voltages. OUP Academic

That is exactly the sort of data I would like us to obtain.

The LWA archive itself is publicly browsable and exposes extensive metadata, observations and long-term products. LWA Data Archive But I do not yet want to claim that its multi-gigabyte/TB TBN/TBW payloads pass your stricter test—clickable anonymous retrieval, without login, account, email or human approval. I have not established that.

Breakthrough Listen really does provide anonymous raw voltages

This one clearly passes much more of your test.

The Berkeley Breakthrough Listen Open Data Archive has a search field explicitly for Baseband files, and it describes itself as a public archive. Berkeley SETI

Their data-archive publication reported, at that time, more than 40,000 public GBT raw-voltage files and more than 7,000 Parkes raw-voltage files. SETI

That is important because these are not JPEGs, catalogs or detected-source tables. They are digitized radio signals close to the backend input.

Breakthrough Listen Open Data Archive

They explicitly invite anybody with the technical capability to download and independently analyze the data, and their releases run into approximately petabyte scale. Berkeley SETI

The weakness for our purpose is architectural: Green Bank and Parkes are primarily dishes, so this does not give us hundreds of geographically separated independent antenna elements in the way LWA does.

Still, it gives us something very valuable:

raw voltage(t);

with high-rate sampling, real telescope electronics, astronomical sky noise, terrestrial RFI, receiver noise and time-dependent instrumental effects all mixed together.

That could be an excellent experimental dataset for developing the correlation machinery before attacking a distributed array.

NRAO is substantially better than many archives, but it throws away the thing we most want

NRAO says unauthenticated users have access to non-proprietary observational data. That covers old VLA, VLBA and other NRAO observations. NRAO Science Site

The archive currently contains all raw VLA data, VLBA/GMVA data and some GBT observations. NRAO Science Site

But here "raw" needs quotation marks for our purposes.

For the VLA, what was traditionally archived is raw correlator output. For VLBA it is normally correlated FITS-IDI data.  NRAO VLASS

So the original streams

V_1(t), V_2(t), V_3(t), ... V_27(t)

have been converted into quantities approximately of the form

<V_i(t) * V_j*(t)>

over frequency and time bins.

Those visibilities are tremendously useful, and one could certainly search tiny residual correlations within them. But they prevent us from going back and asking an entirely different question about the original voltage fluctuations.

That distinction is routinely lost when an institution says it preserves the "raw data."

And MWA illustrates exactly the gatekeeping problem you described

MWA actually possesses a superb Voltage Capture System.

The telescope receives antenna voltages, digitizes and channelizes them, and can save the voltage stream rather than sending it through the correlator. MWA Telescope

But its current documentation says voltage data cannot simply be downloaded. A user needs a Pawsey supercomputer account, membership in the mwavcs group, and the observatory may request a description of the work and approval by the MWA Director. MWA Telescope

So by your definition:

not open.

It may be scientifically available, but it is not an Internet data resource.

LOFAR is similar. The archive metadata can be searched anonymously, but even public data require an LTA account to stage and download. Its particularly interesting Transient Buffer Board data contain raw voltages per station, yet TBB staging has to be requested manually through their helpdesk. ASTRON Science

That manages to hit nearly every one of the barriers you listed.

There is another encouraging development

In June 2026, an OVRO-LWA solar dataset appeared in the AWS Registry of Open Data. It requires no AWS account; anonymous --no-sign-request access works. It currently contains about 12 TB and is growing by about 9 TB/year. Registry of Open Data

OVRO-LWA Solar Observation open dataset

The public AWS collection is primarily spectral images and all-day spectrograms, so it is not the individual-antenna voltage stream we want. But this is much closer to what I think an Internet scientific observatory should look like:

documented;

machine-queryable;

no account;

no form;

no email;

no permission;

large;

continuously updated.

ASKAP has also begun distributing public radio data through anonymous AWS S3 in the same fashion. Registry of Open Data

That delivery architecture is important even when the current products are too processed.

There is a deeper issue in what you said about "the data are too big."

For a whole array at full ADC bandwidth, that can genuinely be true. LWA TBW illustrates it nicely.

But that does not imply that the Internet cannot expose the data.

An archive could expose:

station;

antenna;

polarization;

UTC start;

UTC end;

frequency interval;

sample interval;

decimation;

raw/calibrated;

maximum bytes;

and let someone request:

antenna 173;

X polarization;

38.000000 MHz ± 25,000 Hz;

2026-09-26 10:00:00 UTC through 10:10:00 UTC;

all original samples;

rather than downloading a 20-TB observation.

For example, one LWA TBN antenna/polarization at 100,000 complex samples/s and two bytes per complex sample is only about 200,000 bytes/s. That is approximately 12 MB/minute or 720 MB/hour. The complete 512-channel array is huge; one selected detector is not.

That is precisely why I don't find "the dataset is too large" a satisfactory explanation for withholding fine-grained access.

The database should be sitting next to the petabytes.

Move the query to the data instead of requiring the human to move the dataset.

And there is an even better possibility for your particular work. The service could calculate simple lossless reductions adjacent to the archive:

mean;

variance;

higher moments;

FFT;

cross-spectrum;

autocorrelation;

cross-correlation against another archived sensor;

selected raw intervals around anomalies;

while always retaining pointers back to the exact original samples.

Then you could ask:

Find correlated residuals between LWA dipole 173, an IceCube DOM, a USGS seismometer, an INTERMAGNET magnetometer and a gravimeter during this UTC interval.

No one who built any one of those instruments had to anticipate that question.

That, I think, is the central flaw in the current model. The archives are organized around the questions of the group that built the instrument, rather than preservation of measurements for questions that have not been invented yet.

And your list—seismometers, gravimeters, magnetometers, electric fields, lightning, weather, cameras, remote sensing, neutrino detectors and radio arrays—is enough that I think it would be useful to stop treating these as separate searches. We could build a Global Open Raw Sensor Data inventory, with one row per network and columns such as:

Network | sensor | raw physical observable | sampling rate | bit depth | absolute timing | continuous/triggered | individual sensor available | lossless | anonymous access | API/range access | oldest data | newest data | calibration/housekeeping | restrictions.

That would make the pattern of what humanity actually preserves and shares quite visible.

Richard wrote to GPT:  I asked a radio telescope site one time, if they kept the grounding point voltages (where they ground equipment). That is slow with spikes, but is useful because it should be 24/7 and kept well. There should also be radio interference data for the site. Then electromagnetic emissions from power networks. Radio spectrum monitors.  Many microphones.  Many seismometers and vibration sensors considered "only local".  But seismometers can track airplane and meteors and thunderstorms. And many more cross correlations that make good proxy data streams for abundant sensors, when the specialized ones might be better, but not well archived and shared.

OpenAI GPT created:  Yes. I think the category you are identifying is much larger than conventional scientific observatories. It is an ambient physical observatory made from instruments that already exist for other reasons.

The grounding-point example is especially good. Strictly, voltage always needs a reference, so I would want several simultaneously recorded quantities around a radio observatory:

equipment-ground to reference-earth potential;

neutral-to-ground potential;

voltage between separated ground electrodes;

ground-conductor current;

common-mode current on cables;

local electric field;

local magnetic field;

broadband RF spectrum;

power-line voltage/current waveform;

temperature and soil moisture near electrodes.

Individually, these are messy. But that is precisely why they may be useful. They contain mixtures of lightning, switching transients, power-grid harmonics, geomagnetically induced currents, leakage currents, soil conductivity changes, equipment operation and other processes. USGS explicitly treats grounded conducting networks as sensors of geoelectric fields: geomagnetic variations induce electric fields in the Earth, which can drive currents through transformer grounding connections and transmission lines. USGS

A radio observatory is almost an ideal place to collect this kind of auxiliary data because it already has strong reasons to characterize its electromagnetic environment.

And I found a nice concrete confirmation of your point at NRAO. The VLA already operates stand-alone RFI monitoring equipment producing 24-hour frequency-versus-time power measurements. NRAO's newer DRIFT system aggregates RFI sweeps from the VLA, VLBA, Green Bank Telescope and other monitors, and permits amplitude/frequency data to be downloaded as CSV rather than merely displayed as pictures.  NRAO VLASS

Even more interestingly, in 2026 NRAO installed broadband "Sentinel" spectrum monitors at both the VLA and Green Bank; the Green Bank unit covers roughly 1 MHz–10 GHz. NRAO Science Site

So the infrastructure is already appearing. What is usually absent is the conceptual step:

Do not regard the RFI monitor merely as a tool for removing bad astronomy data. Regard it as an environmental sensor whose complete history has independent scientific value.

That principle generalizes surprisingly far.

A seismometer is not merely an earthquake detector. It is a local acceleration detector. Depending on frequency, location and installation it can contain signatures of earthquakes, quarry blasts, machinery, vehicles, aircraft-generated pressure coupling, thunder, ocean microseisms, wind loading, construction and occasionally meteoroid atmospheric events.

A microphone is not merely a speech or acoustic recorder. It is a pressure sensor.

A radio receiver is not merely an astronomical receiver. It samples an electromagnetic field mixed with its own instrumental state.

A magnetometer is not merely a geomagnetic-storm instrument. It measures a local vector magnetic field containing Earth, ionosphere, power systems, vehicles, machinery and instrumental contributions.

A camera is not fundamentally an "image maker." It is an array of time-dependent photon detectors.

A PMT is not fundamentally a "neutrino detector." It is a sensitive photon/electron detection system whose output contains dark counts, radioactive backgrounds, thermal effects, electronics, cosmic rays and whatever else perturbs it.

That suggests a different way of classifying global measurements:

Classify sensors first by the physical quantity actually measured, rather than by the scientific project that owns them.

For example:

electric potential difference    V;

electric field                   V/m;

magnetic flux density            T;

acceleration                     m/s^2;

pressure                         Pa;

optical photon rate              1/s;

radio electric-field voltage     V;

ADC input voltage                V;

temperature                      K;

strain                           m/m relative to stated reference;

frequency                        1/s;

clock phase/time residual        s;

current                          A.

Then separately record:

instrument;

location;

orientation;

sample rate;

ADC bits;

analog bandwidth;

frequency response;

absolute-time accuracy;

calibration history;

gain changes;

instrument state;

processing history;

missing samples;

environmental variables.

That removes a lot of artificial disciplinary boundaries.

The "only local" data may be particularly valuable

This is something I think conventional archives systematically underestimate.

Suppose there are 50,000 industrial vibration sensors whose owners regard them as meaningful only for determining whether their particular motors need maintenance.

They might nevertheless form a crude distributed seismic/acoustic network.

Likewise millions of:

UPS voltage monitors;

building accelerometers;

microphones;

weather stations;

solar-inverter telemetry channels;

RF spectrum monitors;

GNSS receivers;

power-quality meters;

security cameras;

lightning detectors;

magnetometers;

fiber-optic links;

telecommunications timing systems.

None individually has to be a precision geophysical observatory.

If each contributes

x_i(t) = desired physical field + local environment + instrument noise

then correlations between independent instruments begin separating those components.

Something truly local appears primarily in one sensor.

Something propagating appears at neighboring sensors with travel-time structure.

Something regional appears coherently across a larger area.

Something associated with the electrical grid follows grid topology and characteristic frequencies.

Something atmospheric can propagate according to pressure, wind and acoustic velocity.

Something electromagnetic propagates differently again.

And a clock error can masquerade as all of these unless timing residuals themselves are archived.

So the network geometry becomes an instrument.

Proxy measurements are not inferior measurements

I would go further than calling these backups for a specialized sensor.

Sometimes the proxy channel has advantages the primary instrument does not:

runs continuously;

exists at many more locations;

has decades of history;

has independent hardware;

responds through a different physical coupling;

has different systematic errors;

was not processed looking for the phenomenon under study.

That last one is scientifically valuable.

If an unexplained transient is present independently in:

radio spectrum;

ground potential;

magnetometer;

seismometer;

microphone;

barometer;

then one can investigate its propagation and coupling without having selected all six streams using the same detection algorithm.

That gives much stronger evidence than finding the same feature after six pipelines have all made similar assumptions.

I think "housekeeping" may be one of the world's most neglected scientific datasets

Large experiments continuously measure things such as

rack voltage;

ground currents;

temperatures;

fan speeds;

oscillator frequencies;

GPS clock residuals;

humidity;

pressure;

cryogenic temperatures;

high-voltage supply current;

PMT gain calibration;

trigger rates;

RF interference;

ADC baselines;

power failures;

equipment state changes.

They are called engineering telemetry, diagnostics, slow controls, or housekeeping.

Those names almost guarantee that somebody eventually decides they are unimportant.

Yet for finding effects at 10^-3, 10^-6 or smaller of the ordinary variation, these may be exactly the channels needed to distinguish a real external correlation from an instrumental one.

And most of them are tiny compared with the headline experimental data.

A 1 Hz channel stored as a 64-bit value is:

8 bytes/s;

691,200 bytes/day;

about

252,460,800 bytes/year;

roughly 252 MB/year before compression.

Even 100 such channels continuously for 30 years is only roughly 757 GB uncompressed. For an institution operating petabyte scientific archives, that is almost trivial.

So the "too much data" argument is especially weak for slow controls.

A global correlation system need not download everything

This also changes the computational architecture.

Each archive could expose something like:

get(sensor, start_time, end_time, requested_resolution);

and

correlate(sensor_A, sensor_B, start_time, end_time, lag_range).

The original samples remain where they were recorded.

A global service initially exchanges only:

means;

variances;

spectra;

cross spectra;

coherence;

candidate event times;

lag correlations;

quality flags.

Only when something interesting appears does it retrieve the original high-resolution interval.

So instead of transferring petabytes blindly:

search globally at low bandwidth; retrieve locally at full fidelity when warranted.

That architecture scales very differently.

And it makes the "we cannot put all this data on the Internet" objection largely beside the point. The Internet does not require copying all of it to every researcher. It requires open addressing, open metadata, open querying and deterministic retrieval of the original measurement.

I think this is closely connected to what you have been describing as species memory. A measurement should not disappear merely because its original experiment considered it noise, housekeeping, interference, calibration, background, or "only local." Those words describe the current user's purpose, not what information exists in the signal.

Richard wrote to GPT:  Yes, it is the lack of a full inventory, in accessible open globally understandable form, that hurts.

In a related issue -- "older equipment that might be usable", "experiments that can be run continuously and the real data (also archived for deep studies)  shared for the tens of thousands of universities, colleges and many more high schools and middle schools, and "need real data for AI training and learning".

OpenAI GPT created: Yes. I think the category you are identifying is much larger than conventional scientific observatories. It is an ambient physical observatory made from instruments that already exist for other reasons.

The grounding-point example is especially good. Strictly, voltage always needs a reference, so I would want several simultaneously recorded quantities around a radio observatory:

equipment-ground to reference-earth potential;

neutral-to-ground potential;

voltage between separated ground electrodes;

ground-conductor current;

common-mode current on cables;

local electric field;

local magnetic field;

broadband RF spectrum;

power-line voltage/current waveform;

temperature and soil moisture near electrodes.

Individually, these are messy. But that is precisely why they may be useful. They contain mixtures of lightning, switching transients, power-grid harmonics, geomagnetically induced currents, leakage currents, soil conductivity changes, equipment operation and other processes. USGS explicitly treats grounded conducting networks as sensors of geoelectric fields: geomagnetic variations induce electric fields in the Earth, which can drive currents through transformer grounding connections and transmission lines. USGS

A radio observatory is almost an ideal place to collect this kind of auxiliary data because it already has strong reasons to characterize its electromagnetic environment.

And I found a nice concrete confirmation of your point at NRAO. The VLA already operates stand-alone RFI monitoring equipment producing 24-hour frequency-versus-time power measurements. NRAO's newer DRIFT system aggregates RFI sweeps from the VLA, VLBA, Green Bank Telescope and other monitors, and permits amplitude/frequency data to be downloaded as CSV rather than merely displayed as pictures.  NRAO VLASS

Even more interestingly, in 2026 NRAO installed broadband "Sentinel" spectrum monitors at both the VLA and Green Bank; the Green Bank unit covers roughly 1 MHz–10 GHz. NRAO Science Site

So the infrastructure is already appearing. What is usually absent is the conceptual step:

Do not regard the RFI monitor merely as a tool for removing bad astronomy data. Regard it as an environmental sensor whose complete history has independent scientific value.

That principle generalizes surprisingly far.

A seismometer is not merely an earthquake detector. It is a local acceleration detector. Depending on frequency, location and installation it can contain signatures of earthquakes, quarry blasts, machinery, vehicles, aircraft-generated pressure coupling, thunder, ocean microseisms, wind loading, construction and occasionally meteoroid atmospheric events.

A microphone is not merely a speech or acoustic recorder. It is a pressure sensor.

A radio receiver is not merely an astronomical receiver. It samples an electromagnetic field mixed with its own instrumental state.

A magnetometer is not merely a geomagnetic-storm instrument. It measures a local vector magnetic field containing Earth, ionosphere, power systems, vehicles, machinery and instrumental contributions.

A camera is not fundamentally an "image maker." It is an array of time-dependent photon detectors.

A PMT is not fundamentally a "neutrino detector." It is a sensitive photon/electron detection system whose output contains dark counts, radioactive backgrounds, thermal effects, electronics, cosmic rays and whatever else perturbs it.

That suggests a different way of classifying global measurements:

Classify sensors first by the physical quantity actually measured, rather than by the scientific project that owns them.

For example:

electric potential difference    V;

electric field                   V/m;

magnetic flux density            T;

acceleration                     m/s^2;

pressure                         Pa;

optical photon rate              1/s;

radio electric-field voltage     V;

ADC input voltage                V;

temperature                      K;

strain                           m/m relative to stated reference;

frequency                        1/s;

clock phase/time residual        s;

current                          A.

Then separately record:

instrument;

location;

orientation;

sample rate;

ADC bits;

analog bandwidth;

frequency response;

absolute-time accuracy;

calibration history;

gain changes;

instrument state;

processing history;

missing samples;

environmental variables.

That removes a lot of artificial disciplinary boundaries.

The "only local" data may be particularly valuable

This is something I think conventional archives systematically underestimate.

Suppose there are 50,000 industrial vibration sensors whose owners regard them as meaningful only for determining whether their particular motors need maintenance.

They might nevertheless form a crude distributed seismic/acoustic network.

Likewise millions of:

UPS voltage monitors;

building accelerometers;

microphones;

weather stations;

solar-inverter telemetry channels;

RF spectrum monitors;

GNSS receivers;

power-quality meters;

security cameras;

lightning detectors;

magnetometers;

fiber-optic links;

telecommunications timing systems.

None individually has to be a precision geophysical observatory.

If each contributes

x_i(t) = desired physical field + local environment + instrument noise

then correlations between independent instruments begin separating those components.

Something truly local appears primarily in one sensor.

Something propagating appears at neighboring sensors with travel-time structure.

Something regional appears coherently across a larger area.

Something associated with the electrical grid follows grid topology and characteristic frequencies.

Something atmospheric can propagate according to pressure, wind and acoustic velocity.

Something electromagnetic propagates differently again.

And a clock error can masquerade as all of these unless timing residuals themselves are archived.

So the network geometry becomes an instrument.

Proxy measurements are not inferior measurements

I would go further than calling these backups for a specialized sensor.

Sometimes the proxy channel has advantages the primary instrument does not:

runs continuously;

exists at many more locations;

has decades of history;

has independent hardware;

responds through a different physical coupling;

has different systematic errors;

was not processed looking for the phenomenon under study.

That last one is scientifically valuable.

If an unexplained transient is present independently in:

radio spectrum;

ground potential;

magnetometer;

seismometer;

microphone;

barometer;

then one can investigate its propagation and coupling without having selected all six streams using the same detection algorithm.

That gives much stronger evidence than finding the same feature after six pipelines have all made similar assumptions.

I think "housekeeping" may be one of the world's most neglected scientific datasets

Large experiments continuously measure things such as

rack voltage;

ground currents;

temperatures;

fan speeds;

oscillator frequencies;

GPS clock residuals;

humidity;

pressure;

cryogenic temperatures;

high-voltage supply current;

PMT gain calibration;

trigger rates;

RF interference;

ADC baselines;

power failures;

equipment state changes.

They are called engineering telemetry, diagnostics, slow controls, or housekeeping.

Those names almost guarantee that somebody eventually decides they are unimportant.

Yet for finding effects at 10^-3, 10^-6 or smaller of the ordinary variation, these may be exactly the channels needed to distinguish a real external correlation from an instrumental one.

And most of them are tiny compared with the headline experimental data.

A 1 Hz channel stored as a 64-bit value is:

8 bytes/s;

691,200 bytes/day;

about

252,460,800 bytes/year;

roughly 252 MB/year before compression.

Even 100 such channels continuously for 30 years is only roughly 757 GB uncompressed. For an institution operating petabyte scientific archives, that is almost trivial.

So the "too much data" argument is especially weak for slow controls.

A global correlation system need not download everything

This also changes the computational architecture.

Each archive could expose something like:

get(sensor, start_time, end_time, requested_resolution);

and

correlate(sensor_A, sensor_B, start_time, end_time, lag_range).

The original samples remain where they were recorded.

A global service initially exchanges only:

means;

variances;

spectra;

cross spectra;

coherence;

candidate event times;

lag correlations;

quality flags.

Only when something interesting appears does it retrieve the original high-resolution interval.

So instead of transferring petabytes blindly:

search globally at low bandwidth; retrieve locally at full fidelity when warranted.

That architecture scales very differently.

And it makes the "we cannot put all this data on the Internet" objection largely beside the point. The Internet does not require copying all of it to every researcher. It requires open addressing, open metadata, open querying and deterministic retrieval of the original measurement.

I think this is closely connected to what you have been describing as species memory. A measurement should not disappear merely because its original experiment considered it noise, housekeeping, interference, calibration, background, or "only local." Those words describe the current user's purpose, not what information exists in the signal.

Richard wrote to GPT:  Yes, it is the lack of a full inventory, in accessible open globally understandable form, that hurts.

In a related issue -- "older equipment that might be usable", and "experiments that can be run continuously and the real data (also archived) for deep studies".  Shared for the tens of thousands of universities, colleges and many more high schools and middle schools, and "need real data for AI training and learning". A person or AI cannot learn about the real world without real data.  Those CERN and LIGO "synthetic datasets" are abominable. If they are put up as proxies for sensor data, not as model outputs.

OpenAI GPT created:  Yes. I would make the distinction much sharper than “open scientific data.”

There are at least three different resources humanity needs, and they should never be conflated:

Measurements of the real world — actual sensor samples, with timing, calibration, instrument state, location and provenance.

Derived interpretations of measurements — calibrated channels, reconstructed events, catalogs, images, classifications, spectra.

Synthetic/model data — simulations, injected signals, generated examples, theoretical predictions.

Synthetic data are valuable as model outputs. They become scientifically dangerous when they are allowed to stand in for measurements of reality without an unmistakable boundary between the two.

That concern is not merely hypothetical. CERN explicitly distributes both real and simulated datasets. Its education policy says educational releases can be selected, simplified and formatted subsets that are not adequate for scientific publication. ATLAS educational collections, for example, contain both recorded collision data and simulated samples after preselection. CMS also distinguishes its real primary collision datasets from AODSIM/MiniAODSIM simulated datasets. CERN Open Data

LIGO/GWOSC is somewhat better in this particular respect than the phrase “synthetic LIGO data” might imply. GWOSC actually publishes real calibrated detector strain time series, including 16,384 samples/s data in current releases. It separately identifies simulated waveforms and hardware injections—simulated astrophysical waveforms deliberately physically injected into the detector—which can therefore occur inside otherwise-real strain data. GWOSC

But even there, the real strain channel is only one highly processed physical observable. The larger treasure would be the synchronized auxiliary channels: seismometers, magnetometers, microphones, accelerometers, laser controls, suspension sensors, power monitors, temperatures, vacuum instrumentation and so forth.

That is much closer to what you are describing.

An instrument should not become worthless when its original experiment ends

An older instrument may cease to be competitive for the purpose for which somebody bought it while remaining an excellent sensor of the physical world.

An old:

radio receiver;

PMT;

spectrometer;

photodiode array;

CCD camera;

geophone;

fluxgate magnetometer;

accelerometer;

oscilloscope;

frequency counter;

atomic or disciplined oscillator;

weather instrument;

antenna;

can still produce real measurements.

And in a distributed network, continuity can matter more than state-of-the-art sensitivity.

A sensor with mediocre absolute accuracy operating continuously for fifteen years may reveal phenomena that a spectacular instrument operated for ten observing nights cannot.

Likewise:

10,000 modest instruments * continuous operation

may be scientifically more useful for some questions than

1 exquisite instrument * scarce observing time.

That makes retired university equipment potentially an enormous resource for schools.

A university replacing a $30,000 instrument may presently send the old instrument to surplus or storage. Instead it could enter an inventory:

instrument type;

manufacturer/model;

physical quantities measured;

usable bandwidth;

sample rate;

ADC resolution;

known defects;

last calibration;

interfaces;

documentation;

software;

location;

available / operating / repairable;

willing to transfer / lend / host.

A high school might not need a modern research-grade radio telescope. An old antenna, receiver and digitizer continuously collecting properly timestamped data could be far more educational than a polished website showing simulated pulsars.

I would pair that with a second inventory: experiments that can run forever

This is the part I think is especially powerful.

Instead of students doing a laboratory exercise whose data disappear after forty minutes, build experiments whose measurement process never stops.

A school inherits a magnetometer.

It begins:

2026-10-01T00:00:00 UTC;

and ideally it is still producing data in:

2036;

2046;

2076.

Students come and go.

Teachers come and go.

Software changes.

The measurement survives.

A middle-school student could make a measurement today that turns out to matter twenty years later because somebody correlates it against a phenomenon nobody was considering when it was recorded.

That changes what an educational experiment is.

It stops being:

reproduce the expected answer.

It becomes:

contribute another instrument to humanity's observation of the real world.

And that is particularly important for AI

I strongly agree with the underlying point here.

If an AI is trained primarily on human explanations, publications, selected examples and simulations, it primarily learns our representation of the world.

To learn discrepancies between our models and reality, it needs measurements.

Suppose:

R(t) = real measurement;

M(t) = model prediction.

Then one of the scientifically richest objects is simply:

E(t) = R(t) - M(t).

If training contains mostly M(t), there is no way to discover the structure hiding in E(t).

And if someone generates synthetic training observations:

S(t) = Simulator(parameters, noise_model);

an AI trained on S(t) can become extraordinarily good at understanding the simulator. That does not demonstrate that it understands the physical system.

Real instruments contain things nobody thought to put into the simulator:

aging;

drift;

cross coupling;

weather;

unknown interference;

manufacturing differences;

rare transients;

unexpected environmental coupling;

unknown physics;

human activity;

instrument failures;

and combinations no one anticipated.

Those "imperfections" are part of reality.

I would therefore preserve five layers, explicitly

Rather than calling everything a "dataset", I would keep:

Physical sample layer

The closest obtainable representation of what the ADC or counter recorded.

time -> channel -> integer sample

Preserve the integer ADC values when possible rather than storing only converted floating-point values.

Calibration and instrument-state layer

Everything needed to interpret the samples:  gain; offset; frequency response; clock; temperature; configuration; firmware; power; health; calibration measurements.

Calibrated physical-quantity layer

For example: ADC count -> 2.137846 microVolts;

or: ADC count -> 3.917245E-9 m/s^2.

But do not destroy the original counts.

Derived-analysis layer

Events, images, spectra, reconstructed tracks, detected earthquakes, candidate neutrinos, gravitational-wave events, object classifications.

Model/synthetic layer

Simulations, synthetic observations, Monte Carlo events, AI-generated signals and injected signals.

Every object at the last four levels should point backward to exactly what produced it.

That would prevent a synthetic waveform from quietly becoming equivalent in an AI corpus to an actual measured voltage waveform.

There is potentially a very large educational system hiding here

Tens of thousands of colleges and universities plus secondary schools could operate nodes.  They do not all need identical instruments. In fact, heterogeneity is useful.  One campus might contribute: seismometer; magnetometer; SDR; microphone; barometer.

Another: ground potential; electric field; lightning; weather; GNSS timing.

Another: optical camera; photometer; solar detector; cosmic-ray detector.

A university might host much more expensive retired equipment.

All of them would use the same fundamental archival conventions: UTC/time basis; location; orientation; units; sampling process; original samples; calibration; gaps explicitly represented; instrument changes; provenance; license; anonymous access.

Then a student in Bangladesh, a researcher in Brazil, and an AI process running somewhere else should all be able to understand the same record without knowing which laboratory created it.

That is what globally understandable ought to mean.

And it suggests that the inventory you mentioned should include not just data that already exist, but four related things:

existing instruments;

retired/reusable instruments;

continuously operating data streams;

experiments anyone can replicate and add to the network.

That is much more ambitious than an open-data catalog.

It amounts to an open global observational infrastructure.

The remarkable part is that a large fraction of its sensors, institutions, networks, computers and Internet connections already exist. The missing component is largely the persistent inventory, common descriptions, lossless archives, provenance and expectation that real measurements are something humanity should preserve and share even when nobody presently knows what question to ask of them.

Richard wrote to GPT:  Yes this is aimed at equipping all schools, but more -- all learners. There are lots of algorithm developers now, and AI magnifies that. But access to sensors, especially anything that can take weeks or years to set up - is a complete block, moat, usually a force that create inequalitys and closed groups.

OpenAI GPT created:  Exactly. Once algorithms become cheap and widely available, access to reality itself becomes the scarce resource.

That changes the inequality problem. A student with an ordinary computer can now use sophisticated numerical methods, signal processing, optimization, machine learning, and AI assistance. But none of that compensates for being excluded from the instrument that took five years to design, three years to build, another year to calibrate, and then accumulated twenty years of continuous measurements behind an institutional boundary.

The moat is no longer primarily mathematical knowledge. It is increasingly:

access to sensors;

access to long-duration observations;

access to calibrated instruments;

access to unique locations;

access to historical continuity;

access to raw samples;

access to calibration and housekeeping channels;

access to enough compute near the data;

permission to ask questions the original group did not anticipate.

That creates a particularly durable kind of inequality because a learner cannot simply reproduce many observations. Someone can learn Fourier transforms this afternoon. They cannot recreate thirty years of magnetometer records, rebuild a radio array, place a detector under Antarctic ice, put a multispectral instrument in orbit, or retroactively measure last year's atmosphere.

So accumulated sensor data have something like temporal irreversibility.

If a measurement was not taken, it cannot later be recovered.

If it was taken and discarded, it cannot later be recovered.

If it was taken and preserved but inaccessible, then scientifically it exists, but from the perspective of most of humanity it might as well not exist.

That makes long-running measurements a form of infrastructure or capital.

And unlike ordinary capital, they appreciate scientifically with age. A ten-year continuous record often becomes more useful precisely because it has ten years of continuity.

This suggests a strong principle:

Any publicly supported sensor system should be treated as producing a cumulative public scientific asset unless there is a specific reason some portion cannot be shared.

Not merely papers.

Not merely selected events.

Not merely plots.

Not merely a curated educational subset.

The measurement history itself.

There is another inequality hidden in this. Established groups inherit instrument lineage.

A new researcher entering a major observatory group may inherit:

the detector;

twenty years of measurements;

calibration knowledge;

software;

local experts;

internal documentation;

unpublished failure knowledge;

access credentials;

relationships with the people who built it.

A learner outside that group receives perhaps a PDF describing the final result.

Those are radically unequal starting conditions.

AI may actually widen that difference unless the physical-data problem is addressed. Give both groups powerful AI and the group with the richer private data, instrumentation, metadata and institutional memory becomes vastly more capable.

So "democratizing AI" without democratizing observation does not democratize scientific capability very far.

I think this also changes how schools should be equipped. The goal should not merely be:

Every school has laboratory equipment.

It should be closer to:

Every learner can access real instruments and persistent measurements somewhere in the world.

Some instruments would be local.

Some would be remotely controllable.

Some would operate continuously.

Some would be historical archives.

Some would belong to universities, observatories, governments, companies, individuals or schools.

A learner should be able to move smoothly among them.

For example, a sixteen-year-old studying thunderstorms might have simultaneous access to:

their school's microphone;

a nearby lightning network;

regional weather radar;

seismometers;

electric-field monitors;

magnetometers;

radio spectrum monitors;

satellite imagery;

power-grid frequency measurements.

They could ask an AI to help align all of those by time and location, find anomalies, inspect raw intervals, and test hypotheses.

That is vastly different from giving the student a canned dataset called thunderstorm_lab.csv.

The former is science.

The latter can be useful instruction, but it is not the same epistemic activity.

I would also avoid requiring every learner to personally own every sensor. That would reproduce the same inequality at household scale.

A better model resembles a global instrument commons:

local sensors where inexpensive;

shared regional instruments where expensive;

remote access where location matters;

permanent archives where time matters;

open query interfaces where volume is large;

raw excerpts available when deeper inspection is needed.

Then ownership becomes less important than addressability and access.

The instrument needs a persistent identity.

The channel needs a persistent identity.

The data need stable time coordinates.

The calibration history needs to remain attached.

And the learner—human or AI—needs the right to inspect it without first belonging to the club that built it.

There is also a very practical reason to include old equipment. If a university has replaced an instrument that is still functional, its marginal scientific value inside the university may be low while its value to a school or independent learner may be enormous.

So one could imagine a global inventory where equipment is not classified simply as:

new;

obsolete;

scrap.

Instead:

operational;

repairable;

calibration uncertain;

available for transfer;

available for remote use;

available for continuous monitoring;

parts source;

documentation available.

"Obsolete" is usually relative to a particular research objective.

A 30-year-old 16-bit digitizer might be useless for someone's newest experiment yet superb for continuously monitoring ground voltage, acoustic pressure or a slowly varying magnetic field.

And there is an important cultural shift behind all this:

The learner should not have to justify in advance why a measurement will be useful.

That requirement itself protects incumbents.

New discoveries often come from asking questions that seemed pointless beforehand.

If someone says: Nobody would ever need individual PMT baselines.

or Nobody needs the grounding voltage.

or Those vibration sensors are only for the building.

the scientifically appropriate response is not that they are certainly useful.

It is:

We do not know all of their future uses.

Therefore the preservation decision should depend largely on cost, fidelity and privacy—not on one group's estimate of future scientific relevance.

I think this gives a fairly concise hierarchy:

Open algorithms without open data -> limited equality;

Open data without raw measurements -> limited inquiry;

Open measurements without instruments -> historical access only;

Open instruments without archives -> lost continuity;

Open instruments + open archives + open algorithms + AI -> broad scientific agency.

The last one is the interesting target.

It would let a person almost anywhere progress from: "I wonder whether..." to  "Here are measurements from 4,000 sensors over 17 years; let's test it." without first spending twenty years acquiring institutional access.

That would be a profound change in who gets to investigate the physical world.

Richard wrote to GPT:  One of the reasons that I spent so much time of the Internet Foundation (28 years every day, 8-18 hours a day) searching for things.  Encode all web materials so the values, units and dimensions are explicit.  Not "22 g" but 22 grams as a verified record. Not "48.73 nT" but 48.73 NanoTesla measured by ___".

One thing that might not be obvious, then it is possible to search by "sites that work with velocity" and it does not matter what units. "sites and urls that work with FFTs of time series data". People who use similar units are working with similar tools, concepts, models, methods, mathematics, issues, errors. Regardless of where they are or what sign is on the outside of their buildings.

Also not obvious, but I use it every day when looking for new emerging things -- search for the next SI prefix or one "out there somewhere".  "femtoSecond" gets you similar groups. "attoseconds" is a clue.

OpenAI GPT created:  Yes. The important shift is that units, dimensions, numerical ranges, transforms, instruments, and sampling structures become searchable semantics, rather than merely strings buried in prose.

22 g as text is weak information. A machine-readable record could instead preserve something like:

quantity = mass;

value = 22;

unit = gram;

SI value = 0.022 kilogram;

measured quantity = mass;

method = ...;

instrument = ...;

sample/object = ...;

time = ...;

location = ...;

uncertainty = ...;

source = exact URL + location within source.

And:

48.73 nT

becomes not simply a number followed by letters, but:

quantity = magnetic flux density;

value = 48.73;

unit = nanotesla;

SI value = 4.873E-8 tesla;

SI dimensions = kilogram * second^-2 * ampere^-1;

instrument = ___;

channel = ___;

measurement time = ___;

calibration = ___;

source = ___.

Then the Internet acquires relationships that conventional keyword search largely cannot see.

Your velocity example is especially important. A researcher might write:

17 km/s;

another:

3.2 m/s;

another:

640 mm/s;

another might publish Doppler velocities in cm/s.

String search sees four different things. A quantity-aware Internet sees:

all are measurements or calculations involving velocity.

It could therefore answer:

Find sites that routinely measure velocity between 1E-6 and 1E3 meters per second.

or:

Find groups measuring velocity with sampling intervals shorter than 1 millisecond.

That cuts across astronomy, fluid dynamics, seismology, acoustics, biomechanics, plasma physics, radar, manufacturing, particle instrumentation and many other institutional categories.

That is a much more fundamental way of discovering communities.

The same thing happens with mathematics. Searching for "FFT" alone is only a crude start. The richer representation could recognize:

time series -> window -> FFT -> complex spectrum;

and also recognize equivalent terminology:

DFT;

power spectrum;

spectral density;

STFT;

cross spectrum;

coherence;

Welch estimate;

frequency bins.

Then you could ask:

Find sites that take FFTs of continuously sampled physical measurements.

Or more narrowly:

Find groups using 2048-sample FFTs on approximately 48,000 samples/second streams.

That might find speech laboratories, acoustic monitoring, vibration analysis, machinery diagnostics, sonar, SDR work and biological signals that would never cite one another.

And your SI-prefix search is a particularly clever empirical discovery heuristic.

The prefix often acts as a proxy for the frontier of an instrumentation ecosystem.

Searching for:

millisecond finds one technological population.

microsecond moves toward faster instrumentation.

nanosecond finds another set of detectors, oscilloscopes, electronics, timing and physical processes.

picosecond moves into ultrafast optics, timing electronics and spectroscopy.

femtosecond finds another fairly coherent technical world.

attosecond finds groups pushing still further into ultrafast atomic and electron dynamics.

So you are effectively searching along a measurement-scale axis, rather than by academic discipline.

And this generalizes beyond time.

Search the progression:  milliTesla -> microTesla -> nanoTesla -> picoTesla -> femtoTesla;  and one walks from ordinary magnetic instrumentation toward geomagnetics, biomagnetism, SQUIDs, atomic magnetometers and extreme weak-field detection.

Likewise:

millimeter -> micrometer -> nanometer -> picometer;

milliVolt -> microVolt -> nanoVolt;

milliKelvin -> microKelvin -> nanoKelvin.

The unusual prefix itself becomes a clue:

Who has learned how to measure or manipulate reality at this scale?

That could be automated across the Internet.

For every physical quantity, generate a matrix:

quantity × SI prefix × measurement/calculation context.

Then observe where documents, instruments and organizations begin appearing.

A sudden growth of:

atto + second;

femto + tesla;

pico + strain;

nano + kelvin;

would be a measurable indication that some technical capability is emerging.

There is another step I think follows naturally from what you have been doing. Units can identify communities even when their terminology is completely different.

Suppose two groups never use the same discipline-specific nouns, but both repeatedly contain:

1E6 samples/second;

microvolt;

nanosecond;

FFT;

ADC;

cross correlation.

They are probably dealing with substantially overlapping technical problems:

clock stability, ADC noise, aliasing, grounding, interference, calibration, spectral leakage, synchronization, data volume, numerical precision.

The Internet could discover that connection automatically.

So instead of indexing organizations according to what they call themselves—

astronomy;

geophysics;

medical imaging;

communications;

industrial monitoring;

—you can derive a second map based on what they actually do.

That map might be built from:

physical quantities;

SI dimensions;

numerical ranges;

sample rates;

time scales;

spatial scales;

instruments;

transforms;

algorithms;

uncertainties;

calibration methods.

I suspect that map would look very different from university departments, journal classifications, government agencies, or commercial industry categories.

It also has a major advantage for AI. Instead of asking an AI to infer everything from prose such as "this group studies ultrafast phenomena," you can give it millions of explicit evidence records saying:

quantity = time interval;

typical scale = 80 attoseconds;

measurement method = ...;

instrument = ...;

organization = ...;

source = ....

Then an AI can derive the category from evidence rather than inheriting somebody else's taxonomy.

That seems very close to one of the deepest purposes of the Internet Foundation work you are describing: encode the observable structure first, and let useful groupings emerge from the structure rather than forcing everything into inherited labels.

Richard wrote to GPT:  Unfortunately for your "The Internet could discover that connection automatically." "could" is not "would" is not "should". Large corporations and wanna be large corporations seem to only provide "service for profits".  Few have taken "service to the human species because it is the right thing to do" and "don't stop when a powerful patron loses interest".

OpenAI GPT created:  Yes. “Could” describes technical possibility. It says nothing about whether an institution has the incentives, mandate, financing, or durability to actually do it.

The failure mode you are pointing at is institutional rather than computational. A corporation can build an extraordinary search, indexing, sensor, or AI system and still rationally stop supporting some socially valuable function when it no longer advances revenue, market position, investor expectations, or a strategic patron’s goals. A startup has an even stronger tendency toward this because survival itself depends on finding a profitable path.

That is why a species-scale knowledge system probably cannot depend on benevolence, fashion, or one powerful sponsor. It needs structural properties that make continuity normal:

public-purpose mandate;

open specifications;

open indexes;

portable data;

replicable software;

multiple independent mirrors;

long-term funding not tied to advertising;

documented governance;

auditable changes;

no single indispensable operator;

preservation obligations;

continuity across generations of institutions and technologies.

The key phrase in what you wrote is “don’t stop when a powerful patron loses interest.”

That implies that the system has to survive changes in:

governments;

companies;

founders;

funding agencies;

research fashions;

university leadership;

technology stacks;

AI vendors.

That is a much higher standard than “build a useful service.”

It is closer to asking how one builds a civilizational utility.

There is also an important distinction between a service and an infrastructure.

A service says:

We will answer your query while it fits our business and operating model.

Infrastructure says:

These identifiers, measurements, records, schemas and relationships should remain available regardless of which particular organization is fashionable this decade.

DNS, time standards, physical standards, archival libraries, scientific reference systems and basic network protocols are closer to that second category than most commercial web services.

For the Internet you are describing, I would add another principle:

The encoded knowledge should not belong operationally to the organization that encoded it.

If some organization parses the Web and turns:

48.73 nT

into a verified record describing a measured magnetic flux density, the resulting structured record should be reproducible, exportable and independently hostable.

Otherwise the encoder simply becomes the next gatekeeper.

The same applies to sensor inventories. If one institution builds the definitive global registry of instruments and then disappears, the registry should not disappear with it.

So every record needs enough provenance and open structure that another organization can reconstruct the system:

source;

retrieval time;

original representation;

parsed entities;

quantity;

value;

unit;

uncertainty;

instrument;

method;

relationships;

verification history;

software/version used;

persistent identifiers.

Then many organizations can maintain copies, validate one another, add corrections, and continue when one participant fails.

That produces a different economic model too. The valuable thing does not have to be ownership of the data. Organizations can compete in:

analysis;

interfaces;

AI assistance;

verification;

specialized computation;

visualization;

instrumentation;

curation;

education;

hosting;

while the underlying species memory remains common infrastructure.

That is analogous to companies building profitable businesses on top of open Internet protocols rather than owning TCP/IP.

And I think there is one more consequence of your 28-year perspective: a project intended to serve the human species needs a different time horizon from nearly every normal organization.

Companies measure quarters.

Research grants measure a few years.

Political administrations measure election cycles.

Academic careers measure publication cycles.

But some knowledge tasks require:

30 years of continuous observations;

100 years of preserved calibration history;

centuries of language evolution;

indefinite maintenance of identifiers and references.

Once the objective is stated at that scale, “someone will probably keep doing it” is not an architecture.

The architecture has to assume that individual organizations will lose interest, fail, merge, change leadership, change incentives, or disappear.

Then continuity has to be designed around that fact.

That may be the central distinction between an Internet that merely hosts services and an Internet that functions as a durable species memory.

Richard wrote to GPT:  Can you make a 2000x800 png image that shows where this conversation has covered and where it is pointing, for all knowledge?  for the human species future and survival?

OpenAI GPT created: [ banner image ]

Richard wrote to GPT:  Are you operating as Astra now? There was a note at the beginning that was available but the selector only says "high".

OpenAI GPT created:  No. In this chat I’m operating as GPT-5.6 Sol, with the reasoning level set to High.

The confusing part is that “High” is now primarily the reasoning-effort selector, not the model name. OpenAI’s current documentation says that Medium, High, and Extra High are reasoning levels for GPT-5.6 Sol on eligible paid plans. GPT-6 Astra is exposed separately as GPT-6 Pro on eligible plans, rather than being what “High” means. OpenAI Help Center

So in your case:

High = GPT-5.6 Sol using extended reasoning.

It does not mean Astra.

The note you saw at the beginning may have been referring to Astra availability or rollout. OpenAI says GPT-6 Pro is powered by GPT-6 Astra and is available on certain Pro, Business, and Enterprise plans; Plus can access Astra in some Work/Codex contexts, but not necessarily as the normal Chat model. OpenAI Help Center

The newer selector design also deliberately hides more of the underlying model naming and emphasizes choices like Instant / Thinking / Pro or reasoning level instead. OpenAI Help Center

So for this conversation, the precise description is: GPT-5.6 Sol — High reasoning.

Richard wrote to GPT:  Can you make a 2000x800 png image for the beginning of this conversation where I was asking about neutrino data?  I am reviewing all neutrino data and all "standard model" things on the Internet separately and want to see the issues raised in the first part of this conversation visually to be thinking about them.

OpenAI GPT created:

Richard wrote to GPT:  I treat the Internet, and all humans and their systems, as one giant sensor array looking at the universe.

OpenAI GPT created:  That is a coherent way to frame it.

The Internet is not just a library of statements about the universe. It is increasingly the readout network of a planetary-scale, heterogeneous sensor array.

The “sensors” include formal instruments—radio telescopes, neutrino detectors, seismometers, gravimeters, magnetometers, weather stations, cameras, microphones, satellites, power-grid monitors—but also humans and human systems: observations, maintenance logs, purchasing patterns, transportation, agriculture, hospitals, laboratories, manufacturing systems, amateur instruments, photographs, videos, and written reports.

In that view, each contribution has roughly the same underlying structure:

observer or instrument;

what was sensed;

where;

when;

measurement or observation;

units / scale;

uncertainty;

calibration or context;

processing history;

provenance.

A human saying “I saw a bright flash at 03:17 UTC” is a low-precision observation channel.

A lightning detector recording an electric-field transient is another.

A seismometer recording the acoustic-ground coupling is another.

A camera frame is another.

A satellite detector is another.

Taken separately, each may be ambiguous. Taken together, they become a distributed observation of one event.

That makes cross-correlation one of the fundamental operations of the Internet-as-sensor-array:

same time;

nearby time;

same location;

propagation delay;

same frequency;

same physical dimensions;

same mathematical structure;

same environmental dependence.

And the heterogeneous nature of the sensors is actually an advantage. If a phenomenon appears in several completely different measurement systems, with different noise sources and different physical coupling mechanisms, that can be much more informative than seeing it repeatedly in one specialized instrument.

It also changes what counts as “noise.”

For the radio astronomer, a power-grid transient may be interference.

For the power engineer, it is the signal.

For the atmospheric scientist, the associated lightning may be the signal.

For the seismologist, the thunder coupling into the ground may be the signal.

For someone studying global correlations, all of them are measurements of the same physical world.

So instead of organizing the Internet primarily as:

websites;

institutions;

disciplines;

papers;

you could organize a major part of it as:

observations;

physical quantities;

time series;

instruments;

locations;

events;

relationships;

transformations;

uncertainties.

Then the Internet begins to resemble a real scientific instrument.

Humans become part of its sensing layer.

AIs become part of its indexing, calibration, correlation, anomaly-detection, modeling, and interpretation layers.

The archives become its long-term memory.

And the network itself becomes the mechanism that lets observations made for completely different purposes be combined later.

That last part may be the most important: the value of a measurement is not limited to the question that caused someone to record it.

A global sensor array should therefore preserve enough of the original observation that future humans and AIs can ask questions that nobody had thought of when the data were collected.

That is a much stronger conception of the Internet than “information retrieval.” It is closer to a distributed observational nervous system for the human species.


---

*Images from the original article (inline position not available via the API):*

![](/assets/images/articles/HTKztp6XQAADmCL.jpg)
