---
title: "Four USB Microphones: Separate Room Noise, Calibrate Responses,  Weight by Variance"
date: '2026-09-29T15:40:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2105035104150036489
platform: x
source: x-article
format: x-content-state-html
tags:
- writing
- research
- ai-collaboration
read_time: 14 min read
cover_image: /assets/images/articles/HTaP0E_XUAAa1K_.jpg
published_at_utc: '2026-09-29T20:40:53.000Z'
---

<p class="x-unstyled">Full conversation with OpenAI GPT at <br>
<a href="https://chatgpt.com/share/6abc2055-56f0-83e9-9329-86ef36d87142" target="_blank" rel="noopener">https://chatgpt.com/share/6abc2055-56f0-83e9-9329-86ef36d87142</a><br>
<br>
<em>when I got to the end, OpenAI GPT crashed and lost my conversation. I will try later, but I am not hopeful. It was when I clicked &quot;share&quot; that it failed. Then refreshed the page and the conversation was gone completely.</em></p>

<h2 class="x-header-one">Four USB Microphones: Separating Room Noise, Calibrating Response, and Weighting by Variance</h2>

<p class="x-unstyled"><strong>RichardKCollin2 said:</strong></p>

<p class="x-unstyled">I have four identical (I actually have many more but thinking of using four) usb microphones capable of 16 bit 48000 sps. For normal background noise in a quiet room, is there any way to tell which noise is from the microphones and which is from the room? The correlation of the microphones to each other would have similarities because of the common source from the room. But also similar noise from electronics and heat in the microphone, and from a common encoding and decoding path in the computer. If I can add a reference noise source (an encoded sound stream of known intensity or FFT) that might help prove the source is outside the microphones. But it is not perfect.</p>

<p class="x-unstyled"><strong>RichardKCollin2&#x27; Open AI ChatGPT Plus said:</strong></p>

<p class="x-unstyled">Yes. With four microphones you can separate a surprisingly large fraction of “acoustic field in the room” from “noise generated inside each microphone,” but the experiment has to exploit both <strong>cross-correlation and spatial geometry</strong>, not correlation alone.</p>

<p class="x-unstyled">I would model microphone <em>i</em> as:</p>

<ul>
  <li>X_i(f) = H_i(f)*P(r_i,f) + N_i(f) + C_i(f);</li>
</ul>

<p class="x-unstyled">where P(r_i,f) is the acoustic pressure field at the microphone position, H_i(f) is its acoustic/electrical transfer function, N_i(f) is independent microphone noise, and C_i(f) is correlated electrical/computer/common-path contamination.</p>

<p class="x-unstyled">Then calculate the complex cross-power spectra:</p>

<ul>
  <li>S_ij(f) = &lt;X_i(f)*conj(X_j(f))&gt;;</li>
</ul>

<p class="x-unstyled">For independent microphone noise:</p>

<ul>
  <li>&lt;N_i(f)*conj(N_j(f))&gt; -&gt; 0 for i != j as averaging time increases;</li>
</ul>

<p class="x-unstyled">So the six independent cross-spectra from four microphones—12, 13, 14, 23, 24, 34—are extremely useful. The autospectra contain room noise plus microphone noise; the cross-spectra preferentially retain signals common to multiple microphones.</p>

<p class="x-unstyled">There is an important qualification: <strong>correlation by itself does not prove the signal is acoustic</strong>. A common USB power disturbance, clock artifact, computer resampler, electromagnetic pickup, or mechanical vibration can also be correlated. Geometry gives you another discriminator.</p>

<p class="x-unstyled">For an acoustic plane-wave component:</p>

<ul>
  <li>phase_ij(f) = -2*pi*f*tau_ij;</li>
  <li>and approximately:</li>
  <li>tau_ij = dot(r_i-r_j,u)/c_sound;</li>
  <li>At 48000 samples/second:</li>
  <li>T_sample = 1/48000 = 20.833333 microseconds;</li>
  <li>c_sound*T_sample ~= 0.00715 meter;</li>
</ul>

<p class="x-unstyled">so one sample corresponds to about <strong>7.15 millimeters of acoustic propagation</strong>. A microphone separation of 0.1 meter can therefore produce about 14 samples of relative delay, while 0.5 meter gives as much as about 70 samples depending on source direction. That is a very strong signature of a physical sound field.</p>

<p class="x-unstyled">A computer-generated common artifact generally does not obey those geometrical delays when you move the microphones.</p>

<h3 class="x-header-two">I would use several deliberately different experiments</h3>

<p class="x-unstyled">First put the four microphones fairly close together and record a long quiet-room sequence simultaneously. Compute autospectra, all six complex cross-spectra, coherence, and time-domain cross-correlations.</p>

<p class="x-unstyled">Then spread them apart—for example separations of roughly 0.1, 0.25 and 0.5 meter. Real room acoustics should change in a physically sensible way with separation and frequency. At short wavelengths, diffuse room noise becomes less coherent as separation increases.</p>

<p class="x-unstyled">For an approximately isotropic diffuse acoustic field and omnidirectional microphones, the idealized spatial coherence behaves roughly as:</p>

<ul>
  <li>gamma(f,d) ~= sin(2*pi*f*d/c_sound)/(2*pi*f*d/c_sound);</li>
</ul>

<p class="x-unstyled">A real room will be more complicated because of discrete sources and reflections, but that dependence on <strong>distance and wavelength</strong> is valuable evidence. Electronic common-mode noise has no reason to follow it.</p>

<p class="x-unstyled">Then exchange the microphones without changing the positions:</p>

<ul>
  <li>microphone A position 1 -&gt; position 2;</li>
  <li>microphone B position 2 -&gt; position 1;</li>
  <li>and so forth.</li>
</ul>

<p class="x-unstyled">Anything that follows the <strong>position</strong> is evidence for the acoustic environment. Anything that follows the <strong>physical microphone</strong> suggests microphone-specific behavior. Anything that follows a particular USB port, cable or hub suggests an electrical/computer contribution.</p>

<p class="x-unstyled">A particularly revealing experiment is to acoustically isolate one microphone while leaving its power, USB connection and recording software unchanged. Then repeat for the others. A dense, well-damped enclosure is preferable to merely putting tape over the microphone port, because blocking the port changes the microphone&#x27;s acoustic impedance. Signals remaining correlated when acoustic coupling has been strongly suppressed deserve suspicion as electronic, mechanical, USB-power or software artifacts.</p>

<p class="x-unstyled">Your idea of injecting a known signal is very useful, but I would change its purpose slightly. Instead of just calibrated noise with a known FFT, use a <strong>known coded broadband waveform</strong>—a pseudo-random sequence, maximum-length sequence, Golay sequence, chirp, or other deterministic broadband sequence. Then you know not merely its spectrum but its exact waveform.</p>

<p class="x-unstyled">You can calculate:</p>

<ul>
  <li>R_i,ref(tau) = &lt;x_i(t)*reference(t-tau)&gt;;</li>
</ul>

<p class="x-unstyled">That immediately gives the acoustic impulse response from the loudspeaker through the room to each microphone. You should see the direct arrival followed by reflections. More importantly, the difference between direct-arrival times at microphones 1–4 should agree with their geometry.</p>

<p class="x-unstyled">That gives you a calibration of what an <strong>external acoustic signal looks like in the complete four-channel system</strong>.</p>

<p class="x-unstyled">I would actually alternate:</p>

<ul>
  <li>reference source OFF -&gt; measure natural background;</li>
  <li>reference source ON -&gt; measure transfer functions, delay, gain and phase;</li>
  <li>reference source OFF -&gt; measure background again;</li>
  <li>rather than leaving the reference continuously operating.</li>
</ul>

<p class="x-unstyled">There is another major issue with four separate USB microphones: <strong>their ADC clocks may not actually be synchronized</strong>. Four devices all reporting 48000 samples/second can have four slightly different crystal frequencies. For example, one might effectively sample at 47999.3 samples/second and another at 48000.8 samples/second. That produces steadily changing phase and eventually destroys long-duration cross-correlation.</p>

<p class="x-unstyled">Your coded acoustic reference can solve this too. It lets you estimate both instantaneous offset and clock-rate drift for each microphone and resample all four onto a common time basis.</p>

<p class="x-unstyled">Once synchronization and individual transfer functions are corrected, I would form the full 4 x 4 cross-spectral matrix:</p>

<ul>
  <li>S_X(f) = &lt;X(f)*X(f)^H&gt;;</li>
</ul>

<p class="x-unstyled">The diagonal elements are total power in each microphone. The off-diagonal elements describe shared components. Eigenvalue/eigenvector analysis of that matrix is especially interesting: strong acoustic sources or common interference tend to appear as coherent spatial modes, while independent microphone self-noise primarily increases the diagonal.</p>

<p class="x-unstyled">In the simplest nearly-coincident-microphone approximation:</p>

<ul>
  <li>S_ii(f) ~= S_room(f) + S_self_i(f);</li>
  <li>S_ij(f) ~= S_room(f) for i != j;</li>
  <li>and therefore approximately:</li>
  <li>S_self_i(f) ~= S_ii(f) - S_room(f);</li>
  <li>with S_room(f) estimated from the six cross-spectra.</li>
</ul>

<p class="x-unstyled">That is essentially a <strong>correlation noise measurement</strong>, a technique used precisely because independent instrument noise averages away while the common physical signal remains.</p>

<p class="x-unstyled">There is one fundamental limit: a lack of correlation does <strong>not</strong> prove that something is microphone noise. A real acoustic field can become spatially incoherent, particularly at high frequency or in a reverberant room. Conversely, correlation does <strong>not</strong> automatically prove acoustics because electrical common-mode interference can correlate. That is why the combination of <strong>correlation + phase + time of flight + changing microphone spacing + swapping microphones + acoustic isolation + USB-path changes</strong> is much stronger than any single test.</p>

<p class="x-unstyled">With four microphones, I think you can go considerably further than simply saying “some of this is room noise.” You can start estimating a frequency-dependent decomposition such as:</p>

<p class="x-unstyled">measured noise = spatial acoustic modes + microphone-specific noise + common electronic modes + mechanical modes;</p>

<p class="x-unstyled">and attach quantitative confidence to each component.</p>

<p class="x-unstyled">The most powerful discriminator in your particular setup is probably <strong>whether the correlated component propagates through the four-microphone geometry at approximately the speed of sound</strong>. Internal microphone noise cannot plausibly reproduce that behavior.</p>

<p class="x-unstyled"><strong>RichardKCollin2 said:</strong></p>

<p class="x-unstyled">Is there a way to weight the room acoustics for each microphone stream so that it normalizes the response? &quot;the microphone is not responsive at low frequencies or high frequencies and is truest from 100 Hz to 12000 Hz&quot;. But quantitative and reproducible and recorded data, not just vague words.</p>

<p class="x-unstyled">A known test source with a time series as you suggested, would give each microphone a standardization pathway.</p>

<p class="x-unstyled"><strong>RichardKCollin2&#x27; Open AI ChatGPT Plus said:</strong></p>

<p class="x-unstyled">Yes. What you are describing can be turned into a <strong>measured calibration function for every microphone</strong>, rather than a statement such as “usable from 100 Hz to 12000 Hz.”</p>

<p class="x-unstyled">The important distinction is between three transfer functions:</p>

<ul>
  <li>Recorded_i(f) = Source(f) * Loudspeaker(f) * Room_i(f) * Microphone_i(f) * Electronics_i(f);</li>
</ul>

<p class="x-unstyled">If you play a precisely known digital waveform, you know Source(f) exactly, but initially you only measure the product of everything downstream. That is already useful for standardizing the four complete measurement channels, but additional measurements can progressively separate microphone response from room response and loudspeaker response.</p>

<h3 class="x-header-two">1. Measure a complex calibration function, not just an FFT magnitude</h3>

<p class="x-unstyled">Use a known deterministic broadband waveform—logarithmic chirp, pseudo-random sequence, MLS, or similar—and record the original digital reference simultaneously with the four microphones.</p>

<p class="x-unstyled">For microphone i:</p>

<ul>
  <li>H_i(f) = S_yx_i(f) / S_xx(f);</li>
</ul>

<p class="x-unstyled">where x is the known reference signal and y_i is microphone i.</p>

<ul>
  <li>H_i(f) is complex, so it contains both:</li>
  <li>H_i(f) = A_i(f) * exp(j*phi_i(f));</li>
</ul>

<p class="x-unstyled">That gives you:</p>

<ul>
  <li>amplitude response versus frequency;</li>
  <li>phase response versus frequency;</li>
  <li>propagation delay;</li>
  <li>speaker/room reflections;</li>
  <li>microphone/electronic response;</li>
  <li>a statistical estimate of reliability through coherence.</li>
</ul>

<p class="x-unstyled">The coherence is particularly important:</p>

<ul>
  <li>gamma_i^2(f) = |S_yx_i(f)|^2 / (S_xx(f)*S_yy_i(f));</li>
</ul>

<p class="x-unstyled">If coherence is 0.999 at 1000 Hz, the calibration measurement there is extremely convincing. If it is 0.15 at 30 Hz, you should <strong>not</strong> construct a giant correction at 30 Hz merely because the measured response is low.</p>

<h3 class="x-header-two">2. Choose a reference response and calculate the normalization</h3>

<p class="x-unstyled">Suppose the four measured responses are H_1(f) through H_4(f).</p>

<p class="x-unstyled">You could define an array reference response, preferably with a robust geometric mean for amplitude:</p>

<ul>
  <li>A_ref(f) = exp(mean_i(log(A_i(f))));</li>
</ul>

<p class="x-unstyled">Then the amplitude normalization for microphone i is:</p>

<ul>
  <li>W_i(f) = A_ref(f) / A_i(f);</li>
</ul>

<p class="x-unstyled">For complex equalization you could instead use:</p>

<ul>
  <li>W_i(f) = H_ref(f) / H_i(f);</li>
  <li>and:</li>
  <li>Y_normalized_i(f) = W_i(f) * Y_i(f);</li>
</ul>

<p class="x-unstyled">Afterward the four microphones should give almost the same result when exposed to the same acoustic field.</p>

<p class="x-unstyled">That is exactly the quantitative version of saying:</p>

<ul>
  <li>This microphone loses sensitivity below 100 Hz and above 12000 Hz.</li>
</ul>

<p class="x-unstyled">Instead you could record something like:</p>

<ul>
  <li>Mic03 relative sensitivity at 50 Hz = 0.316 relative to reference;</li>
  <li>Mic03 correction at 50 Hz = 3.165;</li>
  <li>Mic03 coherence at 50 Hz = 0.91;</li>
  <li>Mic03 relative sensitivity at 1000 Hz = 1.003;</li>
  <li>Mic03 correction at 1000 Hz = 0.997;</li>
</ul>

<p class="x-unstyled">and preserve those numbers for every FFT frequency bin.</p>

<h3 class="x-header-two">But there is an important trap</h3>

<p class="x-unstyled">You do <strong>not</strong> want blindly to invert the microphone response.</p>

<p class="x-unstyled">Suppose the microphone has almost no sensitivity at 20 Hz:</p>

<ul>
  <li>A_i(20 Hz) = 0.001;</li>
  <li>A direct inverse says:</li>
  <li>W_i(20 Hz) = 1000;</li>
  <li>That mostly amplifies microphone noise by 1000.</li>
  <li>So I would make the calibration explicitly reliability-weighted:</li>
  <li>W_effective_i(f) = Confidence_i(f) * W_i(f) + (1-Confidence_i(f))*1;</li>
  <li>or simply declare frequency regions outside the trustworthy calibration band as invalid rather than “correcting” them.</li>
</ul>

<p class="x-unstyled">Even better is a regularized inverse:</p>

<ul>
  <li>W_i(f) = H_ref(f)*conj(H_i(f)) / (|H_i(f)|^2 + lambda(f));</li>
</ul>

<p class="x-unstyled">Here lambda(f) is tied to measured noise variance. Where the microphone has good signal-to-noise ratio, this approaches the true inverse. Where the microphone response disappears into self-noise, the correction remains finite.</p>

<p class="x-unstyled">That is much more defensible experimentally.</p>

<h3 class="x-header-two">Separating microphone response from the room</h3>

<p class="x-unstyled">This is where your four microphones become particularly valuable.</p>

<p class="x-unstyled">If all four microphones are at different places, then:</p>

<ul>
  <li>H_measured_i(f) = H_speaker(f) * H_room_position_i(f) * H_microphone_i(f);</li>
</ul>

<p class="x-unstyled">You cannot uniquely determine the last two factors from a single experiment.</p>

<p class="x-unstyled">But you can make them separable experimentally.</p>

<p class="x-unstyled">Put all four microphone capsules as close together as physically practical. At frequencies whose wavelengths are much larger than their spacing, they see essentially the same room pressure field.</p>

<p class="x-unstyled">Then:</p>

<ul>
  <li>H_i(f) / H_j(f) ~= H_microphone_i(f) / H_microphone_j(f);</li>
</ul>

<p class="x-unstyled">The loudspeaker and most of the room response divide out.</p>

<p class="x-unstyled">That is an extraordinarily useful <strong>relative microphone calibration</strong> and requires no calibrated loudspeaker at all.</p>

<p class="x-unstyled">Then swap microphone positions and repeat. If a spectral feature moves with the microphone, it belongs to the microphone/system. If it remains at the spatial position, it belongs predominantly to the room.</p>

<p class="x-unstyled">I would go even further and repeat the calibration from several source positions and orientations. The room transfer functions will change strongly, while persistent ratios between microphones reveal the individual microphone transfer functions.</p>

<p class="x-unstyled">Conceptually:</p>

<ul>
  <li>Measurement(i,p,s,f) = Microphone(i,f) * Room(position_p,source_s,f) * Source_s(f);</li>
</ul>

<p class="x-unstyled">With many microphones, positions, and source locations, this becomes an overdetermined estimation problem. You can solve simultaneously for microphone characteristics and spatial acoustic characteristics.</p>

<h3 class="x-header-two">Absolute versus relative calibration</h3>

<p class="x-unstyled">Your known digital waveform provides an excellent <strong>relative</strong> standard, but it does not by itself tell you acoustic pressure in Pascals.</p>

<p class="x-unstyled">For that you need one link to an acoustic standard.</p>

<p class="x-unstyled">For example, if a calibrated reference microphone tells you:</p>

<ul>
  <li>P_rms(1000 Hz) = 1.000000 Pascal;</li>
  <li>and your microphone produces:</li>
  <li>ADC_rms = 4182.3 counts;</li>
</ul>

<p class="x-unstyled">then:</p>

<ul>
  <li>Sensitivity_i(1000 Hz) = 4182.3 counts/Pascal;</li>
  <li>Now your entire calibration can ultimately be expressed in physical units:</li>
  <li>Pressure_i(f) = Recorded_i(f) / Sensitivity_i(f);</li>
</ul>

<p class="x-unstyled">A 94 decibel sound-pressure-level calibrator is commonly useful because 94 decibels relative to 20 microPascals corresponds almost exactly to 1 Pascal RMS at its calibration frequency.</p>

<p class="x-unstyled">But you could also use one trusted calibrated reference microphone alongside your USB microphones. Then the reference microphone transfers an absolute Pascal calibration to the others.</p>

<h3 class="x-header-two">I think your standardization pathway should therefore have three levels</h3>

<ol>
  <li><strong>Digital reference</strong> — preserve the exact source time series used for every calibration.</li>
  <li><strong>Relative acoustic calibration</strong> — colocated microphones determine H_i(f)/H_ref(f).</li>
  <li><strong>Absolute acoustic calibration</strong> — one calibrated pressure reference establishes Pascals per ADC count.</li>
</ol>

<p class="x-unstyled">Once you have those, every recording can carry its own calibration record.</p>

<p class="x-unstyled">I would preserve, alongside every calibration, at minimum: raw 48000 samples/second 16-bit streams; exact source waveform; microphone identity; USB device/path identity; microphone coordinates in meters; loudspeaker coordinates and orientation; temperature; sampling-clock corrections; FFT length and window; complex transfer function; coherence; noise power spectral density; correction function; valid frequency range; and calibration date/time.</p>

<p class="x-unstyled">Then instead of metadata saying:</p>

<ul>
  <li>Frequency response = 100 Hz to 12000 Hz;</li>
</ul>

<p class="x-unstyled">you have a machine-usable object such as:</p>

<ul>
  <li>frequency, sensitivity, phase, correction, coherence, self_noise, uncertainty;</li>
</ul>

<p class="x-unstyled">at every measured frequency.</p>

<p class="x-unstyled">And there is one particularly powerful consequence for the experiment you originally described. Once all four microphone streams have been normalized into the <strong>same acoustic-pressure scale</strong>, the 4 x 4 cross-spectral matrix becomes physically meaningful. A common component of 0.000020 Pascal/sqrt(Hertz) really means the same thing in microphone 1 as in microphone 4. You can then start separating <strong>room acoustic pressure, microphone self-noise, correlated electronics, spatial modes, and propagating signals quantitatively</strong>, rather than merely comparing four nominally similar USB data streams.</p>

<p class="x-unstyled"><strong>RichardKCollin2 said:</strong></p>

<p class="x-unstyled">In VLBI networks the various sources are weighted this way. By the variance of the source. So many different sensors can be used together, and the &quot;quality&quot; of each sensor for the final estimate, is stored in the statistics.</p>

<p class="x-unstyled"><strong>RichardKCollin2&#x27; Open AI ChatGPT Plus said:</strong></p>

<p class="x-unstyled">Exactly. That is the better framework for these microphones: <strong>do not force every sensor to become equally “good” by aggressive equalization; calibrate each one, estimate its uncertainty, and let its statistical weight determine how much it contributes.</strong></p>

<p class="x-unstyled">That is closely analogous to interferometric radio astronomy. NRAO documentation describes visibility weighting proportional to inverse variance, W proportional to 1/sigma^2, because that minimizes thermal-noise contribution when combining measurements. It also notes that weights can be derived from measured variances rather than assuming identical sensors.</p>

<p class="x-unstyled">Reference: <a href="https://www.aips.nrao.edu/CookHTML/CookBookse27.html" target="_blank" rel="noopener">NRAO AIPS Cookbook</a></p>

<p class="x-unstyled">For the microphones, I would make the weight frequency-dependent:</p>

<ul>
  <li>w_i(f) = 1 / variance_i(f);</li>
  <li>or, if you want normalized weights:</li>
  <li>W_i(f) = [1/variance_i(f)] / sum_j[1/variance_j(f)];</li>
  <li>Then a combined estimate of acoustic pressure could be:</li>
  <li>P_est(f) = sum_i[W_i(f)*P_i(f)];</li>
  <li>and for statistically independent microphone errors:</li>
  <li>variance_est(f) = 1 / sum_i[1/variance_i(f)];</li>
</ul>

<p class="x-unstyled">So microphone 3 might be excellent around 2000 Hz but poor at 80 Hz. It does not get a single label such as “good microphone” or “bad microphone.” Its quality is a <strong>function of frequency, time, operating condition, and perhaps direction</strong>.</p>

<p class="x-unstyled">That is an important improvement over the inverse-response idea in my previous answer. Suppose one microphone loses 30 times its sensitivity at 40 Hz. Equalizing it by multiplying by 30 does not manufacture information. Its calibrated pressure estimate might still be valid, but the associated variance becomes large. Consequently its statistical weight at 40 Hz becomes small automatically.</p>

<p class="x-unstyled">The calibration record could therefore contain, for every FFT bin and microphone:</p>

<ul>
  <li>frequency_Hz;</li>
  <li>sensitivity_ADC_counts_per_Pascal;</li>
  <li>phase_radian;</li>
  <li>noise_variance_Pascal_squared_per_Hz;</li>
  <li>coherence_to_calibration_source_ratio;</li>
  <li>weight_inverse_variance_1_over_Pascal_squared;</li>
  <li>number_of_averages;</li>
  <li>calibration_uncertainty_Pascal;</li>
</ul>

<p class="x-unstyled">Now you have something much closer to a scientific sensor network than four audio devices.</p>

<p class="x-unstyled">There is an even more important extension. With microphones in the same room, their errors are <strong>not necessarily independent</strong>. Air-conditioning noise, computer fans, building vibration, electrical pickup, and common USB interference can produce covariance. So eventually the scalar 1/variance weights should become a full covariance treatment.</p>

<p class="x-unstyled">For four microphones at frequency f:</p>

<p class="x-unstyled">C(f) = covariance matrix of microphone errors;</p>

<p class="x-unstyled">Then the statistically optimal common-signal estimator, for microphones measuring the same calibrated pressure, is:</p>

<ul>
  <li>P_est(f) = [1^T * C(f)^-1 * P(f)] / [1^T * C(f)^-1 * 1];</li>
  <li>and:</li>
  <li>variance_est(f) = 1 / [1^T * C(f)^-1 * 1];</li>
</ul>

<p class="x-unstyled">That formulation is much more powerful than treating each microphone independently. The diagonal of C(f) contains each microphone&#x27;s variance. The off-diagonal elements tell you which noise components are shared.</p>

<p class="x-unstyled">For example:</p>

<ul>
  <li>C_11(f) = variance seen by microphone 1;</li>
  <li>C_12(f) = covariance between microphones 1 and 2;</li>
  <li>C_34(f) = covariance between microphones 3 and 4;</li>
  <li>and so forth.</li>
</ul>

<p class="x-unstyled">Now a signal that appears identically in all four channels is not automatically counted four times. The covariance tells the estimator, in effect, <strong>“these four measurements contain some of the same information.”</strong></p>

<p class="x-unstyled">This also suggests a very clean way to preserve “quality.” I would not store one quality score. Store the measurements from which quality is derived:</p>

<ul>
  <li>transfer function H_i(f);</li>
  <li>noise variance sigma_i^2(f);</li>
  <li>cross-covariance C_ij(f);</li>
  <li>coherence gamma_ij^2(f);</li>
  <li>clock uncertainty;</li>
  <li>calibration-source uncertainty;</li>
  <li>number of independent averages;</li>
  <li>time interval over which those statistics were measured;</li>
  <li>environmental conditions;</li>
</ul>

<p class="x-unstyled">Then the weighting can always be recomputed for a different purpose.</p>

<p class="x-unstyled">For example, the optimal weighting for estimating a common diffuse room-noise spectrum is not necessarily the same as the weighting for locating a narrowband sound source. Nor is it the same as the weighting for detecting a transient. <strong>The sensor statistics are primary; the weight is derived for the particular estimator.</strong></p>

<p class="x-unstyled">That, I think, is the principle you are getting at from VLBI: heterogeneous instruments can participate in one quantitative network because they do not have to pretend to be identical. Each contributes according to its measured sensitivity and uncertainty. NRAO&#x27;s VLBA documentation makes the same point from the radio side: sensitivity depends on system noise, bandwidth, integration interval and individual antenna characteristics, and heterogeneous arrays require weighting appropriate to those differences.</p>

<p class="x-unstyled">Reference: <a href="https://science.nrao.edu/facilities/vlba/docs/manuals/oss/referencemanual-all-pages" target="_blank" rel="noopener">NRAO VLBA Observational Status Summary / Reference Manual</a></p>

<p class="x-unstyled">For your microphone system I would therefore think in terms of:</p>

<ul>
  <li>raw time series -&gt; calibration -&gt; physical units -&gt; variance/covariance estimation -&gt; application-specific weighting -&gt; combined estimate;</li>
  <li>rather than:</li>
  <li>raw time series -&gt; equalize all microphones -&gt; average them;</li>
</ul>

<p class="x-unstyled">The first is much closer to how I would build a reusable <strong>distributed acoustic measurement network</strong>. And it scales naturally from four microphones to forty, four hundred, or microphones mixed with quite different sensors.</p>
