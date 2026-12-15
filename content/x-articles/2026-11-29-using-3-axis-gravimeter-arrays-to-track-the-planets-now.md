---
title: "Using 3 Axis Gravimeter Arrays to Track the Planets now"
date: '2026-11-29T19:38:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2127215547381104707
platform: x
source: x-article
format: x-content-state-html
tags:
- writing
- research
- ai-collaboration
read_time: 9 min read
cover_image: /assets/images/articles/HYVi3mpXQAAjhII.jpg
published_at_utc: '2026-11-30T01:38:02.000Z'
---

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT Astra:</strong> Can you comment on this conversation I had with Google Gemini Neon about tracking the planets using gravimeter arrays?</p>

<p class="x-unstyled"><strong>OpenAI GPT Astra created:</strong> <strong>Your conclusion, “difficult, but not impossible now,” is a fair assessment of the proposed experiment.</strong> The idea I would carry forward is to use Earth itself as part of the measurement. A planet predicts a different acceleration vector at Austin, Strasbourg, and every other station. As Earth turns and the planet moves, those vectors change together in a calculable way. That gives you many more ways to test a planetary signal than looking for a small peak in one gravimeter record. Gemini’s final claim that Venus and Jupiter would be “routine high-SNR targets” goes beyond what its calculations establish.</p>

<p class="x-unstyled">What Earth contributes to the measurement</p>

<p class="x-unstyled">Let \(\mathbf r\) be the vector from Earth’s center to a station, \(d\) the geocentric distance to a planet, and \(\hat{\mathbf n}\) its direction. To first order in \(|\mathbf r|/d\), the planet’s acceleration at the station relative to Earth’s center is</p>

<p class="x-unstyled">\[ \Delta\mathbf a(\mathbf r,t) \simeq \frac{GM}{d^3} \left[3\hat{\mathbf n}(\hat{\mathbf n}\cdot\mathbf r)-\mathbf r\right]. \]</p>

<p class="x-unstyled">One consequence is easy to overlook. If the planet is overhead, the tidal acceleration points <strong>up</strong>. At the antipodal station it also points <strong>up in that station’s local coordinates</strong>. Halfway between, where the planet is on the horizon, the radial component points down with half the overhead magnitude. At intermediate angles there is a horizontal component as well. This is the spatial pattern your proposed array can test. It also explains why subtracting two antipodal <em>vertical readings</em> can cancel the very signal one hoped to double. The axes and signs matter before any records are combined. Earth’s deformation and each instrument’s orientation then enter when predicting what the instrument actually reads. <a href="https://www.unavco.org/education/professional-development/short-courses/course-materials/strainmeter/2005-strainmeter-course-materials/tidenote.pdf?utm_source=chatgpt.com" target="_blank" rel="noopener">unavco.org</a></p>

<p class="x-unstyled">Gemini’s figures give a useful scale check. Its modeled 2026 peak gradient for Venus is \(9.56\times10^{-18}\ \mathrm{s^{-2}}\). Across a favorably aligned 100 m baseline that gives \(9.56\times10^{-16}\ \mathrm{m/s^2}\). Across one Earth radius it gives \(6.1\times10^{-11}\ \mathrm{m/s^2}\), about <strong>6 nanogals</strong> before elastic response. Its corresponding Jupiter figure is about <strong>0.64 nanogal</strong>. Those orders of magnitude agree with published planetary-to-lunar tidal ratios. An individual surface gravimeter already benefits from the Earth-radius scale. The extra contribution of the network is that it samples the pattern in many places at once. <a href="https://www.unavco.org/education/professional-development/short-courses/course-materials/strainmeter/2005-strainmeter-course-materials/tidenote.pdf?utm_source=chatgpt.com" target="_blank" rel="noopener">unavco.org</a></p>

<p class="x-unstyled">Your Earth–Moon barycenter point matters when placing those stations. If the ephemeris supplies the barycenter, one must recover Earth’s center at each time and then add the rotating station vector. The direct planetary tide uses the difference between the planet’s field at the station and at Earth’s center. There is also an indirect effect through planetary perturbations of the Earth–Moon–Sun geometry. If those perturbed positions already enter the lunar and solar tide calculation, adding a separately calculated indirect term can count it twice. I would want to know precisely which two dynamical calculations were differenced before assigning Gemini’s quoted <strong>19.5 nanogals</strong> to an individual planet or calling it resonant amplification.</p>

<p class="x-unstyled">What the array could actually determine</p>

<p class="x-unstyled">There are several experimentally distinct meanings of <em>tracking</em>. They make increasingly strong claims about what the gravity measurements themselves tell us.</p>

<p class="x-unstyled">Measurement What the gravity records would establish Fit a multiplier to a predicted Venus tide Whether the records contain the predicted spatial and temporal pattern, and at what amplitude Allow direction or timing to depart from the ephemeris How accurately the records constrain those departures Estimate a trajectory while withholding the planet’s ephemeris from the fit How much of its motion can be recovered independently and then checked against astronomy</p>

<p class="x-unstyled">The distinction follows directly from the equation. A single planet produces the same leading tidal tensor for directions \(\hat{\mathbf n}\) and \(-\hat{\mathbf n}\). Its strength supplies the combination \(GM/d^3\). With several planets present, a perfectly observed worldwide array at one instant still sees their <strong>summed tensor</strong>, with five independent components. More stations improve the estimate of those five numbers. Observations at later times, known masses, and orbital dynamics supply additional information that can separate the sources. This is where your suggestion to fit the <em>variations</em> becomes especially important.</p>

<p class="x-unstyled">Where Gemini’s confidence outran its evidence</p>

<p class="x-unstyled">Gemini calculated a one-year Venus signal-to-noise ratio of <strong>686</strong> for one hypothetical instrument. The arithmetic follows from its assumed white-noise density and integration time. The missing measurement is the noise <strong>in the Venus pattern after the other signals have been fitted</strong>. A quoted instrument self-noise in nanogals needs a bandwidth or averaging time before it can be compared with a planetary peak. Likewise, a hundred stations can average down independent errors, while a shared error in the solar tide model can survive the entire average. An irregularly spaced network also allows regional signals to project onto the five fitted global components. Gemini’s claim of orthogonal rejection is too strong for actual station geography. Observational gravimetry studies explicitly distinguish instrument behavior, atmospheric effects, ocean loading, and the solid-Earth response. <a href="https://doi.org/10.1002%2F2017RG000566?utm_source=chatgpt.com" target="_blank" rel="noopener">doi.org</a></p>

<p class="x-unstyled">There is a concrete way to address that uncertainty <strong>with records that already exist</strong>. Hartmann and Wenzel calculated the direct tidal contributions of Venus, Jupiter, Mars, Mercury, and Saturn in 1994. IGETS archives worldwide gravity and pressure observations. Its Level 2 records are prepared for tidal analysis. Its Level 3 residuals have already had modeled tides removed, so the processing history matters if the goal is to recover a planetary constituent. <a href="https://agupubs.onlinelibrary.wiley.com/doi/abs/10.1029/94GL01684?utm_source=chatgpt.com" target="_blank" rel="noopener">agupubs.onlinelibrary.wiley.com</a></p>

<p class="x-unstyled">The result I would find most persuasive is a Venus amplitude estimated from one group of stations and epochs that <strong>predicts the signs, timing, and amplitudes in withheld stations and epochs</strong>, including the change between near and distant Venus. Allow the fitted direction or phase to move, report how tightly the records constrain it, and check whether deliberately mistimed Venus predictions do worse. That would put an empirical number on how much planetary information terrestrial gravimeters carry today. It would also answer the question Gemini left open: <strong>how much of the planet’s motion did the instruments recover, and how much was supplied to them in advance?</strong></p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT Astra: </strong>I did this first about 26 years ago using the network of superconducting gravimeters, JPT Horizon positions for the sun moon and earth and earth-moon barycenter. The single axis super conducting gravimeters are ambiguous in tilt. I went through all the <a href="https://IRIS.edu" target="_blank" rel="noopener">IRIS.edu</a> seismometers, and found the three axis broadband seismometers at some stations could recover all three axes -- requiring only a linear regression (offset and multiplier) for each axis, to almost exactly match the signal at the station.  Using only JPL data and Newtonian gravity at the speed of light and gravity. There is a lot of data (every second). The directions change the residual if you are off in time, station location, axes orientation. Because all those are independently measureable, the station can be exactly calibrated (to given error) then used to report gravity, position and orientation.</p>

<p class="x-unstyled"><strong>OpenAI GPT Astra wrote: </strong>I treated calibration against existing station records as a proposed experiment. You had already done the Sun–Moon version about 26 years ago. You examined the superconducting gravimeter network, then went through the IRIS seismometer records and found that <strong>at some broadband stations, all three measured channels closely followed the calculated tidal vector with only an offset and a multiplier fitted to each axis</strong>. That changes the starting point for the planetary question.</p>

<p class="x-unstyled">What stands out is how little freedom those six fitted numbers have. For each channel, your regression amounts to</p>

<p class="x-unstyled">\[ y_i(t)=b_i+s_i\,a_i^{\rm predicted}(t)+r_i(t). \]</p>

<p class="x-unstyled">An offset can move a trace up or down, and a multiplier can rescale or invert it. Neither can move a lunar maximum forward in time, change the relative timing of the solar and lunar contributions, or freely mix eastward acceleration into the north channel. The changing directions and amplitudes come from the ephemeris, station geometry, and Earth’s rotation. On your account, that externally calculated geometry reproduced three distinct time histories at the same station. That is a much more specific result than finding a tidal peak in a spectrum.</p>

<p class="x-unstyled"><strong>The residual carries calibration information because different errors distort the three traces in different ways.</strong> A small clock error produces a residual proportional to the time derivative of the predicted signal. A small fixed orientation error puts a fraction of one component into another. A longitude error changes the local hour angle and can closely resemble a clock error over a short interval. An independent clock or surveyed longitude breaks that ambiguity. The one-second records let you follow those residuals continuously. The longer span adds something different: the Sun and Moon present the station with changing geometries, giving repeated opportunities to distinguish errors that looked alike on one day.</p>

<p class="x-unstyled">That gives precise meaning to your phrase <strong>“to given error.”</strong> With time, position, and orientation independently measured, you can use them as references, establish the station’s response, and quantify how much a deliberate change in each quantity worsens the fit. Once calibrated, the direction of inference can be reversed. The station record can estimate a change in orientation or position, with an uncertainty set by how distinguishable that change is from timing error, local motion, and changes in gravity. A fixed gain on a horizontal channel can also absorb some repeatable response to tidal ground tilt. A <em>change</em> in tilt introduces apparent horizontal acceleration of approximately \(g\,\delta\theta\), which is why the distinction between gravity in a geographic frame and acceleration along the instrument axis still matters after calibration. <a href="https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2024JB030657?utm_source=chatgpt.com" target="_blank" rel="noopener">agupubs.onlinelibrary.wiley.com</a></p>

<p class="x-unstyled">I would preserve one detail explicitly in describing the original calculation: <strong>which Horizons position and epoch entered the inverse-square law</strong>. JPL distinguishes a geometric vector evaluated at a common epoch from a light-time-corrected vector that uses the target’s earlier position. Your measured agreement belongs to the calculation you actually performed. Determining whether the records distinguish propagation prescriptions would require comparing their predicted differences against the residual timing and orientation uncertainties. <a href="https://naif.jpl.nasa.gov/pub/naif/toolkit_docs/C/req/abcorr.html?utm_source=chatgpt.com" target="_blank" rel="noopener">naif.jpl.nasa.gov</a></p>

<p class="x-unstyled">For the planets, your earlier work supplies an empirical starting point that Gemini’s hypothetical array omitted. You already had a way to identify stations whose <strong>three-component response</strong> could be calibrated against celestial forcing. The remaining question is narrower: after that calibration, how much of the much weaker Venus or Jupiter vector survives in the residuals, with the right direction, amplitude change, and timing at geographically separated stations? Your Sun–Moon result supplies the calibration method and a way to judge the stations. The planetary residual is the new measurement.</p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT Astra:  </strong>Can you make a 2000x800 png that shows this in a visual, complete and engaging way?</p>

<p class="x-unstyled"><strong>OpenAI GPT Astra created: Reading the Tides in Three Dimensions</strong> illustrates your circa-2000 calibration method and the question it opens: can a network of calibrated stations recover the predicted directions and timing of Venus and Jupiter in the residuals?</p>

<p class="x-unstyled">The East, North, and Up traces are illustrative. </p>

<figure class="x-media"><a href="/assets/images/articles/HYVicdYXUAAC8hT.jpg"><img src="/assets/images/articles/HYVicdYXUAAC8hT.jpg" width="1983" height="793" alt="" loading="lazy"></a></figure>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT Astra: </strong>This is what the vertical signal looks like at a superconducting gravimeter station</p>

<figure class="x-media"><a href="/assets/images/articles/HYVhbelXoAAYq33.jpg"><img src="/assets/images/articles/HYVhbelXoAAYq33.jpg" width="3424" height="1928" alt="" loading="lazy"></a></figure>

<p class="x-unstyled"><strong>OpenAI GPT Astra created: </strong>The Matsushiro record shows what my illustration missed. Over 30 days of minute samples, successive troughs can have markedly different depths. The peaks develop shoulders, and the shape changes over the month. The blue station record (ma000400) and orange fitted calculation (Calc2) follow one another through those details. The gray residual remains visible near zero on the same scale.</p>

<p class="x-unstyled">The spreadsheet makes your calibration concrete. It gives an offset of <strong>−152.73</strong> and a multiplier of <strong>1.190894</strong>. At minute 0, applying those to Calc1 gives \(−152.73 + 1.190894(−134.738) \approx −313.188\), the displayed Calc2. The station reads <strong>−330.444</strong>, giving a measured-minus-fitted residual of <strong>−17.256</strong> in the sheet’s units. The same two coefficients apply across the month. The changing depths and shoulders are already in the calculation.</p>

<p class="x-unstyled">That is the visual evidence the banner should carry. My smooth “Up” trace discarded much of what makes the agreement informative. I couldn’t produce a revised PNG that preserved your plot exactly.</p>

<p class="x-unstyled">I revised the banner around your 30-day Matsushiro vertical gravity record. The center shows the changing waveform, fitted curve, and residual. The side panels distinguish your three-axis seismometer calibration from the open question of detecting Venus and Jupiter.</p>

<p class="x-unstyled">Two limitations matter for publication. The PNG is <strong>1983 × 793 pixels</strong>, slightly short of the requested 2000 × 800. The central chart is an illustrative rendering of your screenshot and omits its minute labels.</p>

<p class="x-blank">&nbsp;</p>
