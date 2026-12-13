---
title: "Four USB Microphones: Separate Room Noise, Calibrate Responses,  Weight by Variance"
date: '2026-09-29T15:40:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2105035104150036489
platform: x
source: x-article
tags:
- writing
- research
- ai-collaboration
read_time: 14 min read
cover_image: /assets/images/articles/HTaP0E_XUAAa1K_.jpg
published_at_utc: '2026-09-29T20:40:53.000Z'
---

*Originally published on [X](https://x.com/RichardKCollin2/status/2105035104150036489) on 2026-09-29*

---

![Article cover image](/assets/images/articles/HTaP0E_XUAAa1K_.jpg)

# Four USB Microphones: Separate Room Noise, Calibrate Responses,  Weight by Variance

14 min read

Full conversation with OpenAI GPT at

<https://chatgpt.com/share/6abc2055-56f0-83e9-9329-86ef36d87142>

when I got to the end, OpenAI GPT crashed and lost my conversation. I will try later, but I am not hopeful. It was when I clicked "share" that it failed. Then refreshed the page and the conversation was gone completely.

Four USB Microphones: Separating Room Noise, Calibrating Response, and Weighting by Variance

RichardKCollin2 said:

I have four identical (I actually have many more but thinking of using four) usb microphones capable of 16 bit 48000 sps. For normal background noise in a quiet room, is there any way to tell which noise is from the microphones and which is from the room? The correlation of the microphones to each other would have similarities because of the common source from the room. But also similar noise from electronics and heat in the microphone, and from a common encoding and decoding path in the computer. If I can add a reference noise source (an encoded sound stream of known intensity or FFT) that might help prove the source is outside the microphones. But it is not perfect.

RichardKCollin2' Open AI ChatGPT Plus said:

Yes. With four microphones you can separate a surprisingly large fraction of “acoustic field in the room” from “noise generated inside each microphone,” but the experiment has to exploit both cross-correlation and spatial geometry, not correlation alone.

I would model microphone i as:

X_i(f) = H_i(f)*P(r_i,f) + N_i(f) + C_i(f);

where P(r_i,f) is the acoustic pressure field at the microphone position, H_i(f) is its acoustic/electrical transfer function, N_i(f) is independent microphone noise, and C_i(f) is correlated electrical/computer/common-path contamination.

Then calculate the complex cross-power spectra:

S_ij(f) = <X_i(f)*conj(X_j(f))>;

For independent microphone noise:

<N_i(f)*conj(N_j(f))> -> 0 for i != j as averaging time increases;

So the six independent cross-spectra from four microphones—12, 13, 14, 23, 24, 34—are extremely useful. The autospectra contain room noise plus microphone noise; the cross-spectra preferentially retain signals common to multiple microphones.

There is an important qualification: correlation by itself does not prove the signal is acoustic. A common USB power disturbance, clock artifact, computer resampler, electromagnetic pickup, or mechanical vibration can also be correlated. Geometry gives you another discriminator.

For an acoustic plane-wave component:

phase_ij(f) = -2*pi*f*tau_ij;

and approximately:

tau_ij = dot(r_i-r_j,u)/c_sound;

At 48000 samples/second:

T_sample = 1/48000 = 20.833333 microseconds;

c_sound*T_sample ~= 0.00715 meter;

so one sample corresponds to about 7.15 millimeters of acoustic propagation. A microphone separation of 0.1 meter can therefore produce about 14 samples of relative delay, while 0.5 meter gives as much as about 70 samples depending on source direction. That is a very strong signature of a physical sound field.

A computer-generated common artifact generally does not obey those geometrical delays when you move the microphones.

I would use several deliberately different experiments

First put the four microphones fairly close together and record a long quiet-room sequence simultaneously. Compute autospectra, all six complex cross-spectra, coherence, and time-domain cross-correlations.

Then spread them apart—for example separations of roughly 0.1, 0.25 and 0.5 meter. Real room acoustics should change in a physically sensible way with separation and frequency. At short wavelengths, diffuse room noise becomes less coherent as separation increases.

For an approximately isotropic diffuse acoustic field and omnidirectional microphones, the idealized spatial coherence behaves roughly as:

gamma(f,d) ~= sin(2*pi*f*d/c_sound)/(2*pi*f*d/c_sound);

A real room will be more complicated because of discrete sources and reflections, but that dependence on distance and wavelength is valuable evidence. Electronic common-mode noise has no reason to follow it.

Then exchange the microphones without changing the positions:

microphone A position 1 -> position 2;

microphone B position 2 -> position 1;

and so forth.

Anything that follows the position is evidence for the acoustic environment. Anything that follows the physical microphone suggests microphone-specific behavior. Anything that follows a particular USB port, cable or hub suggests an electrical/computer contribution.

A particularly revealing experiment is to acoustically isolate one microphone while leaving its power, USB connection and recording software unchanged. Then repeat for the others. A dense, well-damped enclosure is preferable to merely putting tape over the microphone port, because blocking the port changes the microphone's acoustic impedance. Signals remaining correlated when acoustic coupling has been strongly suppressed deserve suspicion as electronic, mechanical, USB-power or software artifacts.

Your idea of injecting a known signal is very useful, but I would change its purpose slightly. Instead of just calibrated noise with a known FFT, use a known coded broadband waveform—a pseudo-random sequence, maximum-length sequence, Golay sequence, chirp, or other deterministic broadband sequence. Then you know not merely its spectrum but its exact waveform.

You can calculate:

R_i,ref(tau) = <x_i(t)*reference(t-tau)>;

That immediately gives the acoustic impulse response from the loudspeaker through the room to each microphone. You should see the direct arrival followed by reflections. More importantly, the difference between direct-arrival times at microphones 1–4 should agree with their geometry.

That gives you a calibration of what an external acoustic signal looks like in the complete four-channel system.

I would actually alternate:

reference source OFF -> measure natural background;

reference source ON -> measure transfer functions, delay, gain and phase;

reference source OFF -> measure background again;

rather than leaving the reference continuously operating.

There is another major issue with four separate USB microphones: their ADC clocks may not actually be synchronized. Four devices all reporting 48000 samples/second can have four slightly different crystal frequencies. For example, one might effectively sample at 47999.3 samples/second and another at 48000.8 samples/second. That produces steadily changing phase and eventually destroys long-duration cross-correlation.

Your coded acoustic reference can solve this too. It lets you estimate both instantaneous offset and clock-rate drift for each microphone and resample all four onto a common time basis.

Once synchronization and individual transfer functions are corrected, I would form the full 4 x 4 cross-spectral matrix:

S_X(f) = <X(f)*X(f)^H>;

The diagonal elements are total power in each microphone. The off-diagonal elements describe shared components. Eigenvalue/eigenvector analysis of that matrix is especially interesting: strong acoustic sources or common interference tend to appear as coherent spatial modes, while independent microphone self-noise primarily increases the diagonal.

In the simplest nearly-coincident-microphone approximation:

S_ii(f) ~= S_room(f) + S_self_i(f);

S_ij(f) ~= S_room(f) for i != j;

and therefore approximately:

S_self_i(f) ~= S_ii(f) - S_room(f);

with S_room(f) estimated from the six cross-spectra.

That is essentially a correlation noise measurement, a technique used precisely because independent instrument noise averages away while the common physical signal remains.

There is one fundamental limit: a lack of correlation does not prove that something is microphone noise. A real acoustic field can become spatially incoherent, particularly at high frequency or in a reverberant room. Conversely, correlation does not automatically prove acoustics because electrical common-mode interference can correlate. That is why the combination of correlation + phase + time of flight + changing microphone spacing + swapping microphones + acoustic isolation + USB-path changes is much stronger than any single test.

With four microphones, I think you can go considerably further than simply saying “some of this is room noise.” You can start estimating a frequency-dependent decomposition such as:

measured noise = spatial acoustic modes + microphone-specific noise + common electronic modes + mechanical modes;

and attach quantitative confidence to each component.

The most powerful discriminator in your particular setup is probably whether the correlated component propagates through the four-microphone geometry at approximately the speed of sound. Internal microphone noise cannot plausibly reproduce that behavior.

RichardKCollin2 said:

Is there a way to weight the room acoustics for each microphone stream so that it normalizes the response? "the microphone is not responsive at low frequencies or high frequencies and is truest from 100 Hz to 12000 Hz". But quantitative and reproducible and recorded data, not just vague words.

A known test source with a time series as you suggested, would give each microphone a standardization pathway.

RichardKCollin2' Open AI ChatGPT Plus said:

Yes. What you are describing can be turned into a measured calibration function for every microphone, rather than a statement such as “usable from 100 Hz to 12000 Hz.”

The important distinction is between three transfer functions:

Recorded_i(f) = Source(f) * Loudspeaker(f) * Room_i(f) * Microphone_i(f) * Electronics_i(f);

If you play a precisely known digital waveform, you know Source(f) exactly, but initially you only measure the product of everything downstream. That is already useful for standardizing the four complete measurement channels, but additional measurements can progressively separate microphone response from room response and loudspeaker response.

1. Measure a complex calibration function, not just an FFT magnitude

Use a known deterministic broadband waveform—logarithmic chirp, pseudo-random sequence, MLS, or similar—and record the original digital reference simultaneously with the four microphones.

For microphone i:

H_i(f) = S_yx_i(f) / S_xx(f);

where x is the known reference signal and y_i is microphone i.

H_i(f) is complex, so it contains both:

H_i(f) = A_i(f) * exp(j*phi_i(f));

That gives you:

amplitude response versus frequency;

phase response versus frequency;

propagation delay;

speaker/room reflections;

microphone/electronic response;

a statistical estimate of reliability through coherence.

The coherence is particularly important:

gamma_i^2(f) = |S_yx_i(f)|^2 / (S_xx(f)*S_yy_i(f));

If coherence is 0.999 at 1000 Hz, the calibration measurement there is extremely convincing. If it is 0.15 at 30 Hz, you should not construct a giant correction at 30 Hz merely because the measured response is low.

2. Choose a reference response and calculate the normalization

Suppose the four measured responses are H_1(f) through H_4(f).

You could define an array reference response, preferably with a robust geometric mean for amplitude:

A_ref(f) = exp(mean_i(log(A_i(f))));

Then the amplitude normalization for microphone i is:

W_i(f) = A_ref(f) / A_i(f);

For complex equalization you could instead use:

W_i(f) = H_ref(f) / H_i(f);

and:

Y_normalized_i(f) = W_i(f) * Y_i(f);

Afterward the four microphones should give almost the same result when exposed to the same acoustic field.

That is exactly the quantitative version of saying:

This microphone loses sensitivity below 100 Hz and above 12000 Hz.

Instead you could record something like:

Mic03 relative sensitivity at 50 Hz = 0.316 relative to reference;

Mic03 correction at 50 Hz = 3.165;

Mic03 coherence at 50 Hz = 0.91;

Mic03 relative sensitivity at 1000 Hz = 1.003;

Mic03 correction at 1000 Hz = 0.997;

and preserve those numbers for every FFT frequency bin.

But there is an important trap

You do not want blindly to invert the microphone response.

Suppose the microphone has almost no sensitivity at 20 Hz:

A_i(20 Hz) = 0.001;

A direct inverse says:

W_i(20 Hz) = 1000;

That mostly amplifies microphone noise by 1000.

So I would make the calibration explicitly reliability-weighted:

W_effective_i(f) = Confidence_i(f) * W_i(f) + (1-Confidence_i(f))*1;

or simply declare frequency regions outside the trustworthy calibration band as invalid rather than “correcting” them.

Even better is a regularized inverse:

W_i(f) = H_ref(f)*conj(H_i(f)) / (|H_i(f)|^2 + lambda(f));

Here lambda(f) is tied to measured noise variance. Where the microphone has good signal-to-noise ratio, this approaches the true inverse. Where the microphone response disappears into self-noise, the correction remains finite.

That is much more defensible experimentally.

Separating microphone response from the room

This is where your four microphones become particularly valuable.

If all four microphones are at different places, then:

H_measured_i(f) = H_speaker(f) * H_room_position_i(f) * H_microphone_i(f);

You cannot uniquely determine the last two factors from a single experiment.

But you can make them separable experimentally.

Put all four microphone capsules as close together as physically practical. At frequencies whose wavelengths are much larger than their spacing, they see essentially the same room pressure field.

Then:

H_i(f) / H_j(f) ~= H_microphone_i(f) / H_microphone_j(f);

The loudspeaker and most of the room response divide out.

That is an extraordinarily useful relative microphone calibration and requires no calibrated loudspeaker at all.

Then swap microphone positions and repeat. If a spectral feature moves with the microphone, it belongs to the microphone/system. If it remains at the spatial position, it belongs predominantly to the room.

I would go even further and repeat the calibration from several source positions and orientations. The room transfer functions will change strongly, while persistent ratios between microphones reveal the individual microphone transfer functions.

Conceptually:

Measurement(i,p,s,f) = Microphone(i,f) * Room(position_p,source_s,f) * Source_s(f);

With many microphones, positions, and source locations, this becomes an overdetermined estimation problem. You can solve simultaneously for microphone characteristics and spatial acoustic characteristics.

Absolute versus relative calibration

Your known digital waveform provides an excellent relative standard, but it does not by itself tell you acoustic pressure in Pascals.

For that you need one link to an acoustic standard.

For example, if a calibrated reference microphone tells you:

P_rms(1000 Hz) = 1.000000 Pascal;

and your microphone produces:

ADC_rms = 4182.3 counts;

then:

Sensitivity_i(1000 Hz) = 4182.3 counts/Pascal;

Now your entire calibration can ultimately be expressed in physical units:

Pressure_i(f) = Recorded_i(f) / Sensitivity_i(f);

A 94 decibel sound-pressure-level calibrator is commonly useful because 94 decibels relative to 20 microPascals corresponds almost exactly to 1 Pascal RMS at its calibration frequency.

But you could also use one trusted calibrated reference microphone alongside your USB microphones. Then the reference microphone transfers an absolute Pascal calibration to the others.

I think your standardization pathway should therefore have three levels

Digital reference — preserve the exact source time series used for every calibration.

Relative acoustic calibration — colocated microphones determine H_i(f)/H_ref(f).

Absolute acoustic calibration — one calibrated pressure reference establishes Pascals per ADC count.

Once you have those, every recording can carry its own calibration record.

I would preserve, alongside every calibration, at minimum: raw 48000 samples/second 16-bit streams; exact source waveform; microphone identity; USB device/path identity; microphone coordinates in meters; loudspeaker coordinates and orientation; temperature; sampling-clock corrections; FFT length and window; complex transfer function; coherence; noise power spectral density; correction function; valid frequency range; and calibration date/time.

Then instead of metadata saying:

Frequency response = 100 Hz to 12000 Hz;

you have a machine-usable object such as:

frequency, sensitivity, phase, correction, coherence, self_noise, uncertainty;

at every measured frequency.

And there is one particularly powerful consequence for the experiment you originally described. Once all four microphone streams have been normalized into the same acoustic-pressure scale, the 4 x 4 cross-spectral matrix becomes physically meaningful. A common component of 0.000020 Pascal/sqrt(Hertz) really means the same thing in microphone 1 as in microphone 4. You can then start separating room acoustic pressure, microphone self-noise, correlated electronics, spatial modes, and propagating signals quantitatively, rather than merely comparing four nominally similar USB data streams.

RichardKCollin2 said:

In VLBI networks the various sources are weighted this way. By the variance of the source. So many different sensors can be used together, and the "quality" of each sensor for the final estimate, is stored in the statistics.

RichardKCollin2' Open AI ChatGPT Plus said:

Exactly. That is the better framework for these microphones: do not force every sensor to become equally “good” by aggressive equalization; calibrate each one, estimate its uncertainty, and let its statistical weight determine how much it contributes.

That is closely analogous to interferometric radio astronomy. NRAO documentation describes visibility weighting proportional to inverse variance, W proportional to 1/sigma^2, because that minimizes thermal-noise contribution when combining measurements. It also notes that weights can be derived from measured variances rather than assuming identical sensors.

Reference: NRAO AIPS Cookbook

For the microphones, I would make the weight frequency-dependent:

w_i(f) = 1 / variance_i(f);

or, if you want normalized weights:

W_i(f) = [1/variance_i(f)] / sum_j[1/variance_j(f)];

Then a combined estimate of acoustic pressure could be:

P_est(f) = sum_i[W_i(f)*P_i(f)];

and for statistically independent microphone errors:

variance_est(f) = 1 / sum_i[1/variance_i(f)];

So microphone 3 might be excellent around 2000 Hz but poor at 80 Hz. It does not get a single label such as “good microphone” or “bad microphone.” Its quality is a function of frequency, time, operating condition, and perhaps direction.

That is an important improvement over the inverse-response idea in my previous answer. Suppose one microphone loses 30 times its sensitivity at 40 Hz. Equalizing it by multiplying by 30 does not manufacture information. Its calibrated pressure estimate might still be valid, but the associated variance becomes large. Consequently its statistical weight at 40 Hz becomes small automatically.

The calibration record could therefore contain, for every FFT bin and microphone:

frequency_Hz;

sensitivity_ADC_counts_per_Pascal;

phase_radian;

noise_variance_Pascal_squared_per_Hz;

coherence_to_calibration_source_ratio;

weight_inverse_variance_1_over_Pascal_squared;

number_of_averages;

calibration_uncertainty_Pascal;

Now you have something much closer to a scientific sensor network than four audio devices.

There is an even more important extension. With microphones in the same room, their errors are not necessarily independent. Air-conditioning noise, computer fans, building vibration, electrical pickup, and common USB interference can produce covariance. So eventually the scalar 1/variance weights should become a full covariance treatment.

For four microphones at frequency f:

C(f) = covariance matrix of microphone errors;

Then the statistically optimal common-signal estimator, for microphones measuring the same calibrated pressure, is:

P_est(f) = [1^T * C(f)^-1 * P(f)] / [1^T * C(f)^-1 * 1];

and:

variance_est(f) = 1 / [1^T * C(f)^-1 * 1];

That formulation is much more powerful than treating each microphone independently. The diagonal of C(f) contains each microphone's variance. The off-diagonal elements tell you which noise components are shared.

For example:

C_11(f) = variance seen by microphone 1;

C_12(f) = covariance between microphones 1 and 2;

C_34(f) = covariance between microphones 3 and 4;

and so forth.

Now a signal that appears identically in all four channels is not automatically counted four times. The covariance tells the estimator, in effect, “these four measurements contain some of the same information.”

This also suggests a very clean way to preserve “quality.” I would not store one quality score. Store the measurements from which quality is derived:

transfer function H_i(f);

noise variance sigma_i^2(f);

cross-covariance C_ij(f);

coherence gamma_ij^2(f);

clock uncertainty;

calibration-source uncertainty;

number of independent averages;

time interval over which those statistics were measured;

environmental conditions;

Then the weighting can always be recomputed for a different purpose.

For example, the optimal weighting for estimating a common diffuse room-noise spectrum is not necessarily the same as the weighting for locating a narrowband sound source. Nor is it the same as the weighting for detecting a transient. The sensor statistics are primary; the weight is derived for the particular estimator.

That, I think, is the principle you are getting at from VLBI: heterogeneous instruments can participate in one quantitative network because they do not have to pretend to be identical. Each contributes according to its measured sensitivity and uncertainty. NRAO's VLBA documentation makes the same point from the radio side: sensitivity depends on system noise, bandwidth, integration interval and individual antenna characteristics, and heterogeneous arrays require weighting appropriate to those differences.

Reference: NRAO VLBA Observational Status Summary / Reference Manual

For your microphone system I would therefore think in terms of:

raw time series -> calibration -> physical units -> variance/covariance estimation -> application-specific weighting -> combined estimate;

rather than:

raw time series -> equalize all microphones -> average them;

The first is much closer to how I would build a reusable distributed acoustic measurement network. And it scales naturally from four microphones to forty, four hundred, or microphones mixed with quite different sensors.
