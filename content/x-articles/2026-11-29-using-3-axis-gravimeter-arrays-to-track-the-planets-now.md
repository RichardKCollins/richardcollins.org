---
title: "Using 3 Axis Gravimeter Arrays to Track the Planets now"
date: '2026-11-29T19:38:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2127215547381104707
platform: x
source: x-article
tags:
- writing
- research
- ai-collaboration
read_time: 9 min read
cover_image: /assets/images/articles/HYVi3mpXQAAjhII.jpg
published_at_utc: '2026-11-30T01:38:02.000Z'
---

*Originally published on [X](https://x.com/RichardKCollin2/status/2127215547381104707) on 2026-11-29*

---

![Article cover image](/assets/images/articles/HYVi3mpXQAAjhII.jpg)

# Using 3 Axis Gravimeter Arrays to Track the Planets now

9 min read

Richard wrote to OpenAI GPT Astra: Can you comment on this conversation I had with Google Gemini Neon about tracking the planets using gravimeter arrays?

OpenAI GPT Astra created: Your conclusion, “difficult, but not impossible now,” is a fair assessment of the proposed experiment. The idea I would carry forward is to use Earth itself as part of the measurement. A planet predicts a different acceleration vector at Austin, Strasbourg, and every other station. As Earth turns and the planet moves, those vectors change together in a calculable way. That gives you many more ways to test a planetary signal than looking for a small peak in one gravimeter record. Gemini’s final claim that Venus and Jupiter would be “routine high-SNR targets” goes beyond what its calculations establish.

What Earth contributes to the measurement

Let \(\mathbf r\) be the vector from Earth’s center to a station, \(d\) the geocentric distance to a planet, and \(\hat{\mathbf n}\) its direction. To first order in \(|\mathbf r|/d\), the planet’s acceleration at the station relative to Earth’s center is

\[ \Delta\mathbf a(\mathbf r,t) \simeq \frac{GM}{d^3} \left[3\hat{\mathbf n}(\hat{\mathbf n}\cdot\mathbf r)-\mathbf r\right]. \]

One consequence is easy to overlook. If the planet is overhead, the tidal acceleration points up. At the antipodal station it also points up in that station’s local coordinates. Halfway between, where the planet is on the horizon, the radial component points down with half the overhead magnitude. At intermediate angles there is a horizontal component as well. This is the spatial pattern your proposed array can test. It also explains why subtracting two antipodal vertical readings can cancel the very signal one hoped to double. The axes and signs matter before any records are combined. Earth’s deformation and each instrument’s orientation then enter when predicting what the instrument actually reads. unavco.org

Gemini’s figures give a useful scale check. Its modeled 2026 peak gradient for Venus is \(9.56\times10^{-18}\ \mathrm{s^{-2}}\). Across a favorably aligned 100 m baseline that gives \(9.56\times10^{-16}\ \mathrm{m/s^2}\). Across one Earth radius it gives \(6.1\times10^{-11}\ \mathrm{m/s^2}\), about 6 nanogals before elastic response. Its corresponding Jupiter figure is about 0.64 nanogal. Those orders of magnitude agree with published planetary-to-lunar tidal ratios. An individual surface gravimeter already benefits from the Earth-radius scale. The extra contribution of the network is that it samples the pattern in many places at once. unavco.org

Your Earth–Moon barycenter point matters when placing those stations. If the ephemeris supplies the barycenter, one must recover Earth’s center at each time and then add the rotating station vector. The direct planetary tide uses the difference between the planet’s field at the station and at Earth’s center. There is also an indirect effect through planetary perturbations of the Earth–Moon–Sun geometry. If those perturbed positions already enter the lunar and solar tide calculation, adding a separately calculated indirect term can count it twice. I would want to know precisely which two dynamical calculations were differenced before assigning Gemini’s quoted 19.5 nanogals to an individual planet or calling it resonant amplification.

What the array could actually determine

There are several experimentally distinct meanings of tracking. They make increasingly strong claims about what the gravity measurements themselves tell us.

Measurement What the gravity records would establish Fit a multiplier to a predicted Venus tide Whether the records contain the predicted spatial and temporal pattern, and at what amplitude Allow direction or timing to depart from the ephemeris How accurately the records constrain those departures Estimate a trajectory while withholding the planet’s ephemeris from the fit How much of its motion can be recovered independently and then checked against astronomy

The distinction follows directly from the equation. A single planet produces the same leading tidal tensor for directions \(\hat{\mathbf n}\) and \(-\hat{\mathbf n}\). Its strength supplies the combination \(GM/d^3\). With several planets present, a perfectly observed worldwide array at one instant still sees their summed tensor, with five independent components. More stations improve the estimate of those five numbers. Observations at later times, known masses, and orbital dynamics supply additional information that can separate the sources. This is where your suggestion to fit the variations becomes especially important.

Where Gemini’s confidence outran its evidence

Gemini calculated a one-year Venus signal-to-noise ratio of 686 for one hypothetical instrument. The arithmetic follows from its assumed white-noise density and integration time. The missing measurement is the noise in the Venus pattern after the other signals have been fitted. A quoted instrument self-noise in nanogals needs a bandwidth or averaging time before it can be compared with a planetary peak. Likewise, a hundred stations can average down independent errors, while a shared error in the solar tide model can survive the entire average. An irregularly spaced network also allows regional signals to project onto the five fitted global components. Gemini’s claim of orthogonal rejection is too strong for actual station geography. Observational gravimetry studies explicitly distinguish instrument behavior, atmospheric effects, ocean loading, and the solid-Earth response. doi.org

There is a concrete way to address that uncertainty with records that already exist. Hartmann and Wenzel calculated the direct tidal contributions of Venus, Jupiter, Mars, Mercury, and Saturn in 1994. IGETS archives worldwide gravity and pressure observations. Its Level 2 records are prepared for tidal analysis. Its Level 3 residuals have already had modeled tides removed, so the processing history matters if the goal is to recover a planetary constituent. agupubs.onlinelibrary.wiley.com

The result I would find most persuasive is a Venus amplitude estimated from one group of stations and epochs that predicts the signs, timing, and amplitudes in withheld stations and epochs, including the change between near and distant Venus. Allow the fitted direction or phase to move, report how tightly the records constrain it, and check whether deliberately mistimed Venus predictions do worse. That would put an empirical number on how much planetary information terrestrial gravimeters carry today. It would also answer the question Gemini left open: how much of the planet’s motion did the instruments recover, and how much was supplied to them in advance?

Richard wrote to OpenAI GPT Astra: I did this first about 26 years ago using the network of superconducting gravimeters, JPT Horizon positions for the sun moon and earth and earth-moon barycenter. The single axis super conducting gravimeters are ambiguous in tilt. I went through all the IRIS.edu seismometers, and found the three axis broadband seismometers at some stations could recover all three axes -- requiring only a linear regression (offset and multiplier) for each axis, to almost exactly match the signal at the station.  Using only JPL data and Newtonian gravity at the speed of light and gravity. There is a lot of data (every second). The directions change the residual if you are off in time, station location, axes orientation. Because all those are independently measureable, the station can be exactly calibrated (to given error) then used to report gravity, position and orientation.

OpenAI GPT Astra wrote: I treated calibration against existing station records as a proposed experiment. You had already done the Sun–Moon version about 26 years ago. You examined the superconducting gravimeter network, then went through the IRIS seismometer records and found that at some broadband stations, all three measured channels closely followed the calculated tidal vector with only an offset and a multiplier fitted to each axis. That changes the starting point for the planetary question.

What stands out is how little freedom those six fitted numbers have. For each channel, your regression amounts to

\[ y_i(t)=b_i+s_i\,a_i^{\rm predicted}(t)+r_i(t). \]

An offset can move a trace up or down, and a multiplier can rescale or invert it. Neither can move a lunar maximum forward in time, change the relative timing of the solar and lunar contributions, or freely mix eastward acceleration into the north channel. The changing directions and amplitudes come from the ephemeris, station geometry, and Earth’s rotation. On your account, that externally calculated geometry reproduced three distinct time histories at the same station. That is a much more specific result than finding a tidal peak in a spectrum.

The residual carries calibration information because different errors distort the three traces in different ways. A small clock error produces a residual proportional to the time derivative of the predicted signal. A small fixed orientation error puts a fraction of one component into another. A longitude error changes the local hour angle and can closely resemble a clock error over a short interval. An independent clock or surveyed longitude breaks that ambiguity. The one-second records let you follow those residuals continuously. The longer span adds something different: the Sun and Moon present the station with changing geometries, giving repeated opportunities to distinguish errors that looked alike on one day.

That gives precise meaning to your phrase “to given error.” With time, position, and orientation independently measured, you can use them as references, establish the station’s response, and quantify how much a deliberate change in each quantity worsens the fit. Once calibrated, the direction of inference can be reversed. The station record can estimate a change in orientation or position, with an uncertainty set by how distinguishable that change is from timing error, local motion, and changes in gravity. A fixed gain on a horizontal channel can also absorb some repeatable response to tidal ground tilt. A change in tilt introduces apparent horizontal acceleration of approximately \(g\,\delta\theta\), which is why the distinction between gravity in a geographic frame and acceleration along the instrument axis still matters after calibration. agupubs.onlinelibrary.wiley.com

I would preserve one detail explicitly in describing the original calculation: which Horizons position and epoch entered the inverse-square law. JPL distinguishes a geometric vector evaluated at a common epoch from a light-time-corrected vector that uses the target’s earlier position. Your measured agreement belongs to the calculation you actually performed. Determining whether the records distinguish propagation prescriptions would require comparing their predicted differences against the residual timing and orientation uncertainties. naif.jpl.nasa.gov

For the planets, your earlier work supplies an empirical starting point that Gemini’s hypothetical array omitted. You already had a way to identify stations whose three-component response could be calibrated against celestial forcing. The remaining question is narrower: after that calibration, how much of the much weaker Venus or Jupiter vector survives in the residuals, with the right direction, amplitude change, and timing at geographically separated stations? Your Sun–Moon result supplies the calibration method and a way to judge the stations. The planetary residual is the new measurement.

Richard wrote to OpenAI GPT Astra:  Can you make a 2000x800 png that shows this in a visual, complete and engaging way?

OpenAI GPT Astra created: Reading the Tides in Three Dimensions illustrates your circa-2000 calibration method and the question it opens: can a network of calibrated stations recover the predicted directions and timing of Venus and Jupiter in the residuals?

The East, North, and Up traces are illustrative.

Richard wrote to OpenAI GPT Astra: This is what the vertical signal looks like at a superconducting gravimeter station

OpenAI GPT Astra created: The Matsushiro record shows what my illustration missed. Over 30 days of minute samples, successive troughs can have markedly different depths. The peaks develop shoulders, and the shape changes over the month. The blue station record (ma000400) and orange fitted calculation (Calc2) follow one another through those details. The gray residual remains visible near zero on the same scale.

The spreadsheet makes your calibration concrete. It gives an offset of −152.73 and a multiplier of 1.190894. At minute 0, applying those to Calc1 gives \(−152.73 + 1.190894(−134.738) \approx −313.188\), the displayed Calc2. The station reads −330.444, giving a measured-minus-fitted residual of −17.256 in the sheet’s units. The same two coefficients apply across the month. The changing depths and shoulders are already in the calculation.

That is the visual evidence the banner should carry. My smooth “Up” trace discarded much of what makes the agreement informative. I couldn’t produce a revised PNG that preserved your plot exactly.

I revised the banner around your 30-day Matsushiro vertical gravity record. The center shows the changing waveform, fitted curve, and residual. The side panels distinguish your three-axis seismometer calibration from the open question of detecting Venus and Jupiter.

Two limitations matter for publication. The PNG is 1983 × 793 pixels, slightly short of the requested 2000 × 800. The central chart is an illustrative rendering of your screenshot and omits its minute labels.


---

*Images from the original article (inline position not available via the API):*

![](/assets/images/articles/HYVicdYXUAAC8hT.jpg)

![](/assets/images/articles/HYVhbelXoAAYq33.jpg)
