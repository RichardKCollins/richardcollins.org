---
title: "Andrei Sakharov, Vacuum Tension, Gravitational Energy Density, Planck and Einstein - Units"
date: '2026-10-02T19:52:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2106185635589423437
platform: x
source: x-article
tags:
- writing
- research
- ai-collaboration
read_time: 15 min read
cover_image: /assets/images/articles/HTqlVmtWUAQXQ8v.jpg
published_at_utc: '2026-10-03T00:52:41.000Z'
---

*Originally published on [X](https://x.com/RichardKCollin2/status/2106185635589423437) on 2026-10-02*

---

![Article cover image](/assets/images/articles/HTqlVmtWUAQXQ8v.jpg)

# Andrei Sakharov, Vacuum Tension, Gravitational Energy Density, Planck and Einstein - Units

15 min read

Full conversation with OpenAI GPT at

<https://chatgpt.com/share/6ac05180-cf9c-83ea-bef8-291e2b0b4fe0>

Sakharov, Gravity, Spectra, and the Living Structure of Physics

Richard wrote:  I am reading "Vacuum quantum fluctuations in curved space and the theory of gravitation" by Andrei Sakharov from May 1991 which is online at <https://ayuba.fr/pdf/sakharov_qvf.pdf>

Can you read that paper? It is short.

OpenAI GPT created:  Yes. I read the complete English paper and treated the 1991 appearance as a republication of Sakharov’s much earlier induced-gravity idea. The central proposal is that the Einstein gravitational action may be an induced response of the quantum vacuum to curvature — what Sakharov calls the “metrical elasticity” of space.

S(R) = -(1/(16*pi*G)) * Integral(dx * sqrt(-g) * R);

L(R) = L(0) + A * Integral(k dk) * R + B * Integral(dk/k) * R^2 + ...;

1/G ~ Integral(k dk);

The key physical idea is not merely “vacuum fluctuations cause gravity,” but that the coefficient governing the resistance of spacetime to curvature could arise as an induced vacuum response.

Richard wrote: That is not how the equation is written. It shows "-g * R" inside the square root.

Perhaps you should find a more modern version of the action equation in SI units, rather than guessing.

OpenAI GPT created:

You were right that I should not have silently rewritten Sakharov’s notation. On checking the scan carefully, the radical covers -g, while R follows it; the printed structure is the usual Einstein-Hilbert integrand.

S(R) = -(1/(16*pi*G)) * Integral((dx) * sqrt(-g) * R);

S_g = (c^3/(16*pi*G)) * Integral(d^4x * sqrt(-g) * R);

S_g = (c^3/(16*pi*G)) * Integral(d^4x * sqrt(-g) * (R - 2*Lambda));

[R] = Meter^-2;

[Lambda] = Meter^-2;

[S_g] = Joule*Second;

With ordinary time explicitly separated, the same action can be written with c^4 and dt*d^3x instead of c^3 and d^4x. The coordinate convention determines which power of c appears.

The invariant volume element is sqrt(-g)*d^4x, with R multiplying it. If R were under the square root, it would define a different theory.

Richard wrote:  So it is in powers of (1/r^2) where r is in meters. And since it is vacuum, for the lab, would be small. And forces, a power series representation of force. But probably somewhere you will see a “spatial symmetry” or hand waving to drop odd powers. And somewhere else they also exclude (1/r) in favor of (1/r*2). So he is simply saying “some function of distance like familiar force expressions” and not more modern “spatial correlations” or 3D FFT or orthogonal representations.

But Joule * Second is the unit for Planck's constant.

And Andrei's notion is "generalized forces which oppose the curving of space".

Do you remember the roots of the term "magnetic rigidity"?

OpenAI GPT created:  I would distinguish curvature scale from source-distance law. R has units of inverse area, so one can introduce a characteristic curvature length L with R ~ 1/L^2, but R is not generally 1/r^2 from a source. In the Schwarzschild vacuum, for example, R = 0 even though the spacetime is curved; the curvature is in the full Riemann/Weyl tensor.

There is no general rule that odd powers of curvature are discarded: the Einstein term is itself linear in R.

Joule*Second is indeed the SI unit of both action and Planck’s constant. In quantum mechanics, S/hbar controls phase.

Magnetic rigidity comes from the bending of charged-particle trajectories in magnetic fields. For transverse motion:

F = q*v*B;

B*rho = p/q;

The quantity B*rho is called magnetic rigidity or magnetic stiffness because a larger momentum-to-charge ratio makes the trajectory harder to bend. Structurally, this is close to Sakharov’s language of a generalized resistance to curvature.

In the Einstein action, 1/G rather than G is the stiffness-like quantity.

Richard wrote:  If you take the gravitational energy density and set it equivalent to the magnetic energy density in the simplest form.

B^2/(2*mu0) = g^2/(8*pi*G) where g = grad(Phi);

B = g * sqrt(2*mu0/(8*pi*G));

And that constant is about 38.708 Tesla per Meter/Second^2.

What I am looking at is the relation between mu0, the vacuum magnetic permeability ("his induction") and G. An equivalence between B and g is more like saying "there is a resistance that depends on velocity. Particularly if B, in Webers/Meter^2, is underneath a dynamic emergent process, not a static given.

OpenAI GPT created:  The clean comparison is to write the two quadratic field-energy forms side by side:

u_B = (1/2)*(1/mu0)*B^2;

u_g = (1/2)*(1/(4*pi*G))*g^2;

B/g = sqrt(mu0/(4*pi*G)) = 38.70768 Tesla/(Meter/Second^2);

The coefficients 1/mu0 and 1/(4*pi*G) occupy analogous mathematical positions as inverse susceptibilities or stiffness-like coefficients, though they do not have the same units.

I would call mu0 a constitutive or reactive coefficient rather than a dissipative resistance. The vacuum quantity with resistance units is:

Z0 = mu0*c = 376.730313412 Ohm;

The Weber also exposes a useful bridge:

1 Weber = 1 Volt*Second;

1 Tesla = 1 Weber/Meter^2;

Weber = Joule*Second/Coulomb;

So magnetic flux can be read as action per charge.

Using the energy-density mapping and Gauss gravity gives a useful derived scale:

Phi_B_equivalent = -sqrt(4*pi*G*mu0)*M_enclosed;

sqrt(4*pi*G*mu0) = 3.24648E-8 Weber/kilogram;

That is not an electromagnetic coupling law; it is a consequence of the equal-energy-density normalization.

Richard wrote:  I am just trying to guess at what Andrei Sakharov might have been visualizing as ways to use the gravitational “action” in 1991. Remember that this B = 38.708 * g gives about 379 Tesla for g = 9.8 meters/second^2. That is not a trivial magnetic field, and it is comparable to magnetic fields for energy densities inside atoms and the older MeV scale nuclear physics before the colliders boasted about their GeVs and TeVs.

Sakharov died in 1989, so that note is posthumous or reprint?

In 1951 he invented explosive flux compression generators.

The gravitational potential field and the gravitational energy density fields are fine grained and powerful enough to also make the strong fields that particle accelerators label “vacuum”. They are both fundamental views of small, high energy density, things. Gathering and simply using what people have found is curation and use, verification and documentation, modeling and calculation.

OpenAI GPT created:  The 1991 appearance is posthumous. Sakharov died in 1989, and the paper is a republication of his 1967 note.

His earlier magnetic-cumulation work makes the physical language of “metrical elasticity” especially interesting. Flux-compression experiments associated with his work reached fields of order 150 Tesla in early tests and much higher fields later.

g = 9.8 Meter/Second^2;

B_equivalent = 38.70768*g;

B_equivalent ~= 379 Tesla;

u = g^2/(8*pi*G) = B^2/(2*mu0) ~= 5.7E10 Joule/Meter^3;

That puts ordinary terrestrial g, under this energy-density normalization, onto the scale of extreme laboratory magnetic-field engineering.

I would still distinguish this from saying 379 Tesla is itself a nuclear energy density. The comparison is most useful as a calibrated field-energy representation.

Richard wrote:  Lets skip over to Einstein for a moment. He got enamored with tensor notation and matrices. But he was trying to understand the atomic scale effects of the gravitational potential field (and its gradients and time derivatives) on forces and gravitational radiation, and exchange of forces.

OpenAI GPT created:  A useful way to read Einstein is to separate the physical questions from the mathematical machinery. Before the full tensor formulation, he was already reasoning about gravitational potential, clock rates, light propagation, acceleration, and measurable forces.

Phi(x,t) -> Grad(Phi) -> accelerations/forces -> changing mass distribution -> changing gravitational field -> gravitational radiation;

g_00 ~= -(1 + 2*Phi/c^2);

Grad(Phi) = g;

The tensor machinery later packages those local relations in a coordinate-independent way, but detector-level questions still unpack them into measurable gradients, time derivatives, tidal differences, correlations, and radiation.

Einstein also recognized that applying classical gravitational radiation to atomic electronic motion created a conceptual collision with atomic stability, which pointed toward the need for quantum modifications.

Richard wrote:  Looking at your G_mu_nu, I am remembering your earlier mention of 1/G. In the sqrt(2 * mu0/(8 * pi * G)) the reason we get such large magnetic field values in Tesla is because G is on the bottom. The energy density stays the same, and to produce the same action the gravitational field at its core, has to be much stronger. At a macro level we keep saying gravity is weak and G is small. But to do what gravity does, the energy density in the atoms where most of the mass resides has to be large. Putting things in magnetic units simply makes it more accessible to the many more electrical engineers, than there are egg head tensor manipulators using hidden natural units.

OpenAI GPT created:  The useful engineering translation is to move the small G out of the numerator and look at 1/G as a very large gravitational stiffness scale.

G_mu_nu = (8*pi*G/c^4)*T_mu_nu;

T_mu_nu = (c^4/(8*pi*G))*G_mu_nu;

c^4/(8*pi*G) ~= 4.81545E42 Newton;

Because curvature has units around 1/Meter^2, multiplying by that coefficient produces a stress or energy-density scale.

The magnetic normalization remains:

B_equivalent = g*sqrt(mu0/(4*pi*G));

B_equivalent ~= 379.6 Tesla for g = 9.80665 Meter/Second^2;

But the large coefficient does not mean ordinary atoms contain comparably enormous gravitational self-field energy. A proton’s own Newtonian gravitational field is tiny because its total mass is tiny. The much larger internal nuclear and QCD energy densities are not numerically the same thing as the proton’s gravitational self-field.

A useful field-accounting view is to keep distinct: matter/rest/interaction energy density, gravitational field or potential-gradient energy representation, and spacetime curvature response to stress-energy.

Richard wrote:  The usual prescription is "mass is the source of the gravitational potential field". But all the Dirac and Schrodinger and particle accelerators stuff says "the mass (the source of the gravitational potential) is concentrated in the nucleus and the atomic electrons and somehow the binding energy matters.

Did that ever bother you? In the formulation, the binding energy reduces the total gravitational mass of the reactants, but the material is storing the binding energy tension.

OpenAI GPT created:  Yes. The shorthand “mass density is the source” is incomplete once one looks inside bound systems. In general relativity, energy density, momentum flow, pressure, shear, and tension all enter T_mu_nu.

For a bound system:

M_bound*c^2 = M_free*c^2 - E_binding;

The lower mass of the bound system and the presence of internal stresses are not contradictory. Positive kinetic energy, local field energy, negative interaction energy, pressure, tension, and shear can all be present simultaneously.

Hydrogen is a clean example:

kinetic energy ~= +13.6 electronVolt;

Coulomb interaction energy ~= -27.2 electronVolt;

total binding contribution ~= -13.6 electronVolt;

Even the electromagnetic field-energy decomposition contains cross terms that encode interaction energy.

The general lesson is: one cannot count stored energy while discarding the stresses required to store it.

Richard wrote:  So inside a neutron star, or a black hole region, there is a lot of binding energy, that is not counted. It is a tension in the vacuum for sure, but it is not ordinary mass. Are we just not accounting for all the high energy density cores in the universe and the tension accounts are not being counted? Not to mention the early universe could have made a lot of dark cores fast and only later emitting stars show up?

OpenAI GPT created:  The key distinction is between “not locally assignable” and “not counted.” For neutron stars, gravitational binding energy is counted in the total mass seen from far away, but it is not usually represented as a unique positive local density.

E_binding = (M_baryon - M_gravitational)*c^2;

U_gravity = -(1/(8*pi*G))*Integral(g^2*dV);

The sign matters: the magnitude g^2/(8*pi*G) can be used as a field-energy scale, but gravitational binding lowers the total energy relative to separated constituents.

In neutron stars, positive internal energy and pressure contribute to gravity while negative binding lowers the net gravitational mass. In black holes, global energy accounting is robust, but localizing gravitational energy is not unique.

The early Universe can also make compact dark objects before stars. Primordial black holes are one established class of models in which collapse can occur during the radiation-dominated era, long before luminous stellar populations.

Richard wrote:  All that is needed, to get started, is to do the detailed accounting for the many kinds of atomic and nuclear energies, say which are gravitational sources and then slowly calibrate the whole. A star is not “masses” but atoms and nuclei, ultimately “vacuum energy density fields”.

OpenAI GPT created:  As a research program, the first step can be much more concrete than inventing a new theory: build a complete energy-momentum ledger for atoms, nuclei, nucleons, and condensed matter, and state how each measured contribution enters the gravitational source.

I would phrase the microscopic end as quantum-field configurations and their energy, momentum, stresses, and correlations rather than assuming all of it is vacuum energy.

T_00 -> energy density;

T_0i -> energy/momentum flow;

T_ij -> pressure, tension, shear, momentum flux;

For an atom, one can separately record nuclear internal energy, nuclear binding, electron rest energy, electron kinetic energy, interaction energies, spin interactions, hyperfine energy, QED corrections, excitation energy, thermal motion, and center-of-mass motion.

For a nucleus, one can separately record free nucleon rest energies, nucleon kinetic energy, strong interaction/binding energy, electromagnetic energy, pairing energy, shell/deformation energy, excitation energy, pressure, and internal stresses.

A useful database would store energy contribution, energy density, pressure/tension, spatial scale, time scale, momentum density, measured mass difference, corresponding gravitational source term, equivalent g-field scale, equivalent B-field-energy scale, provenance, and uncertainty.

Richard wrote:  The proton model now has internal structure, and constraints of whatever model is used -- curation, documentation, data handling, archiving, units management, testing, measurements, calibration, those things.

OpenAI GPT created:  Exactly. Once the proton is treated as an object with internal structure, the problem becomes a measurement-and-model infrastructure problem, not only an equation problem.

A useful proton object would carry measured observables, raw detector records, calibration histories, units, coordinate systems, alternative models, uncertainties, covariance information, provenance, and every transformation used to obtain inferred distributions.

The processing chain should remain explicit:

instrument -> raw data -> calibration -> corrected data -> derived observable -> fitted parameters -> spatial/momentum reconstruction -> physical interpretation;

Constraints should also be first-class objects:

total charge = +e;

total momentum fraction = 1 relative to total proton momentum;

total angular momentum = hbar/2;

integrated energy = proton rest energy in the proton rest frame;

stress conservation = partial_mu T^mu_nu = 0 for an isolated system, within the chosen representation;

Then every proton model can be tested against the same ledger rather than existing only as a competing narrative.

Richard wrote:  Yes, "equation" is forced on everyone as a magical talisman, a one shot relationship, a formula for incantation, a human memory and reminder aid. But global systems now are all the products of a living system of literally tens of millions of workers, computers, groups, software, formats and some AIs.

OpenAI GPT created:  An equation is often a compressed interface, not the living system itself.

Historically that compression was necessary: a person could remember and transmit a compact relation, put it on a blackboard, and calculate a few cases. Modern physical objects can instead be maintained as living computational systems containing measurements, raw data, calibrations, units, coordinate systems, equations, numerical solvers, alternative models, uncertainties, correlations, provenance, software versions, visualizations, and links to experiments.

A valid physical relationship can now be represented as more than a one-line closed form:

measured multidimensional response kernel;

3D+time field array;

FFT representation;

correlation function;

lookup/interpolation table;

numerically solved differential system;

ensemble with covariance;

trained estimator with calibration data;

The requirements should be computability, reproducibility, units, provenance, uncertainty, and experimental validity — not whether one famous person can write the whole system on one line.

Richard wrote:  Look at the units for Planck's constant. It is Joule * Seconds. But it is also Watt * Seconds^2.

Or Joules/Hertz

The units matter as a way to remind people of what thing have been found that can be implemented or used. A Joule/Hertz is useful in electronics, communications, computation, power transmission and many other places. A Joule * Second is almost in a form that it cannot be used. Kind of like Weber which is not a thing but a Volt * Second or a Volt/Hertz.

OpenAI GPT created:  Equivalent unit representations can expose different operational meanings.

h = 6.62607015E-34 Joule*Second;

h = 6.62607015E-34 Joule/Hertz;

h = 6.62607015E-34 Watt*Second^2;

E = h*f;

h = E/f;

The Joule/Hertz form places Planck’s constant directly into spectral language. It does not mean h is automatically a spectral density, but it exposes a useful implementation-oriented interpretation.

The Weber has the same kind of multiple representation:

1 Weber = 1 Volt*Second;

1 Weber = 1 Volt/Hertz;

Weber = Joule*Second/Coulomb;

Named units are compact labels, but keeping multiple equivalent decompositions makes physical quantities searchable from many engineering and scientific directions.

Richard wrote: I learned the hydrogen spectrum first and all its magnetic, electric, relativistic, isotopic and chemical variants. Spectroscopy is before quantum mechanics. Chemistry and industries came before physics, before mathematics. Today the roosters all crow louder from those places, but the reasons they get paid are because humans use electricity, cars, planes, rockets, food, housing, clothese and basic things.

In hydrogen, the model evolved as new measurements found more details in the spectrum. The fine structure constant is the ratio of the speed of the electron in its orbit, and the speed of light. It is not magical. It is a model parameter with a known history. Power of the fine structure were useful to add smaller things, but it is just a “shared number”, a touch stone, a referent.

The Planck's constant in E = h * f was added as an assumption that the spherical harmonic wave function was static in space. A standing wave. The numbers worked, we named them for someone, we used it. Then the origins got lost and the derivatives and arguments are all that new generations remember.

OpenAI GPT created:  Hydrogen is an excellent example of measurement preceding the mature theory. Spectroscopy supplied wavelengths, line series, splittings, isotope shifts, Zeeman and Stark shifts, pressure effects, chemical effects, line widths, and intensities before Schrödinger’s wave mechanics existed.

The fine-structure constant has a concrete model history. In the Bohr-Sommerfeld picture:

alpha = e^2/(4*pi*epsilon0*hbar*c);

alpha = v_1/c;

v_n/c ~= Z*alpha/n;

Powers of alpha then organize successively smaller corrections.

The historical correction is that Planck’s E = h*f predates Schrödinger wavefunctions by about 25 years. Planck introduced h in blackbody radiation; Einstein applied the relation to light quanta; de Broglie and Schrödinger later connected h to matter waves and stationary atomic states.

The broader point survives: constants are best understood as shared quantitative referents that keep reappearing across measurements, not as sacred named numbers detached from their measurement histories.

Richard wrote: But the unit is a unit of angular momentum, Joules/Hertz. So the action of the vacuum can likely be connected there before many other things.

OpenAI GPT created:  Yes. Joule*Second, Joule/Hertz, and angular momentum all belong to the same action scale.

[L] = kilogram*Meter^2/Second = Joule*Second;

S = Integral(Energy*dt);

[S] = Joule*Second;

J_action = Integral_over_cycle(p*dq);

J_action = E/f for a harmonic oscillator;

Integral(p*dq) = n*h;

For a quantum oscillator mode:

E_n = (n + 1/2)*h*f;

E_vacuum_mode = (1/2)*h*f;

E_vacuum_mode/f = h/2;

E_0 = hbar*omega/2;

That gives a natural chain from action per mode to frequency, energy, mode density, geometry, spectral change, vacuum action, and generalized force.

vacuum mode -> frequency;

quantum action per mode -> ~h;

frequency * action -> energy;

spatial mode density -> energy density;

change geometry -> change allowed modes/frequencies;

change mode spectrum -> change vacuum action;

gradient of that changed action -> generalized force;

That is very close to Sakharov’s induced-gravity intuition, where the Einstein gravitational action is identified with the change in quantum-vacuum action under curvature.

Richard wrote: Can you make a 2000x800 png image that shows this full conversation in a complete, clear and engaging way?

OpenAI GPT created:  A wide infographic was created with the title “Sakharov, Gravity, Spectra, and the Living Structure of Physics,” organized into six linked panels:

Sakharov’s idea;

gravity in magnetic-energy units;

Einstein, atoms, and source accounting;

hydrogen and spectroscopy came first;

Planck’s constant and useful unit views;

physics as a living system, not a talismanic equation.

The image can be inserted separately into the X Article editor.

Richard wrote: When you generate an html of this conversation that I can copy and paste in to the X Article Editor, there are things you highlighted here in this conversation with grey background. But those all need to be dot indented, since that is the only “color” I have. Can you make an html that I load into Chrome browser so I can copy and paste into X Article Editor?

I use this form:

**Richard wrote:**

OpenAI GPT created:

**Richard wrote:**

OpenAI GPT created:
