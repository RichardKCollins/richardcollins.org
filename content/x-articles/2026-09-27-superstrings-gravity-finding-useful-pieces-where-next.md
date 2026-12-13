---
title: "SuperStrings, Gravity, Finding Useful Pieces, Where Next"
date: '2026-09-27T18:48:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2104357536564707404
platform: x
source: x-article
tags:
- writing
- research
- ai-collaboration
read_time: 47 min read
cover_image: /assets/images/articles/HTQta-yWAAEiCrS.jpg
published_at_utc: '2026-09-27T23:48:28.000Z'
---

*Originally published on [X](https://x.com/RichardKCollin2/status/2104357536564707404) on 2026-09-27*

---

![Article cover image](/assets/images/articles/HTQta-yWAAEiCrS.jpg)

# SuperStrings, Gravity, Finding Useful Pieces, Where Next

47 min read

Full conversation at

<https://chatgpt.com/share/6ab9aacc-406c-83e9-b6ae-ea75a3984379>

Richard wrote:  Can you give me the history, details and issues of "superstrings"?

OpenAI GPT created: Yes. The history of superstrings is unusually instructive because the subject did not begin as an attempt at quantum gravity. It began as a model of the strong nuclear interaction, nearly died when QCD succeeded, and was then reinterpreted because one of its unwanted states had exactly the properties expected of a quantum graviton.

The important distinction is that string theory is now better regarded as a large mathematical framework for quantum gravity than as a single finished theory of nature. “Superstring theory” specifically refers to string theories incorporating supersymmetry. The five famous ten-dimensional superstring theories are perturbative limits inside a larger network involving dualities, D-branes and M-theory. That larger structure is impressive, but the step from that structure to our observed universe remains unresolved.

1. Where it came from: hadrons, not gravity

In the 1960s, physicists were trying to understand the bewildering spectrum of strongly interacting particles. Hadrons appeared in families lying approximately on Regge trajectories, relations of roughly the form

J = alpha_0 + alpha_prime * M^2;

where J is angular momentum, M is mass expressed in the corresponding high-energy units, and alpha_prime sets the slope.

In 1968, Gabriele Veneziano discovered that Euler's beta function had remarkable properties as a scattering amplitude: it incorporated crossing symmetry and the observed Regge-like spectrum. He was trying to model hadron scattering, not strings. CERN Alumni

Around 1969–1970, Yoichiro Nambu, Holger Nielsen and Leonard Susskind independently realized that the mathematics could be understood as the quantum mechanics of a one-dimensional vibrating relativistic object. The amplitudes were not merely an arbitrary formula: they arose naturally from strings joining and splitting. Nielsen's historical account explicitly describes these independent string interpretations of the Veneziano model. Cambridge University Press

The first image is a representation of the Veneziano-amplitude/Regge-trajectory connection; the second schematically shows how the five superstring descriptions became connected through M-theory; the third is a three-dimensional visualization associated with a Calabi-Yau geometry. That last picture should not be taken as literally showing a six-dimensional space—it is a visualization of aspects of a higher-dimensional mathematical object.

2. The basic physical replacement

Ordinary quantum field theory begins with pointlike excitations. A point particle sweeps out a worldline through spacetime.

A string has one spatial coordinate along itself. As it evolves, it sweeps out a two-dimensional worldsheet.

For a relativistic string the classical Nambu-Goto action is essentially the area of that worldsheet:

S_NG = -T * Integral(d^2 sigma * sqrt(-det(h_ab)));

Here T is the string tension, an energy per unit length, and h_ab is the induced worldsheet metric.

It is usually easier to work with the equivalent Polyakov formulation, introducing an independent worldsheet metric.

The characteristic string length is normally written l_s, with

alpha_prime = l_s^2;

and, restoring SI quantities,

T = hbar * c / (2*pi*l_s^2);

so a very small string length corresponds to an enormous tension.

When the string is quantized, it possesses an infinite set of harmonic-oscillator-like modes. Instead of saying that an electron, photon or graviton must each be introduced as fundamentally different point particles, string theory asks whether different particles could correspond to different quantum states of strings.

Schematically,

E_N^2 ~ (hbar*c)^2 * N/l_s^2;

apart from intercepts, left/right-moving conditions and theory-dependent factors.

So string theory automatically contains a tower of increasingly massive excitations.

3. Why gravity appeared

Closed strings have no endpoints. Quantization of a closed string inevitably produces a massless spin-2 excitation.

That is extraordinary because a consistent interacting massless spin-2 field at low energies behaves like a gravitational field.

This was initially a nuisance. A massless spin-2 particle had no place in a hadron theory.

Around 1974, Joel Scherk and John Schwarz, and independently Tamiaki Yoneya, argued that instead of discarding this state, one should identify it with the graviton and reinterpret string theory as a theory operating near the quantum-gravity scale rather than the hadronic scale. This changed the physical purpose of string theory almost completely. Physics World

The low-energy effective action of the closed-string sector contains Einstein gravity plus additional fields.

Very schematically,

S_eff ~ Integral(d^D x * sqrt(-g) * [R + corrections]);

where R is the Ricci scalar and the corrections contain other fields and successively higher powers of curvature suppressed by the string scale.

So gravity was not manually inserted afterward. It emerged from the allowed spectrum.

That remains one of the strongest conceptual reasons physicists have taken strings seriously.

4. The problem with the original bosonic string

The simplest string theory is the bosonic string. It has two conspicuous problems.

First, consistency of its quantum worldsheet theory requires

D = 26 spacetime dimensions;

rather than four.

Second, its spectrum contains a tachyonic ground state and contains no spacetime fermions, so it obviously cannot directly describe electrons, neutrinos and quarks.

This drove development of strings containing fermionic degrees of freedom.

5. Why it is called a “superstring”

A bosonic string worldsheet has coordinate fields

X^mu(sigma,tau);

A superstring supplements them with fermionic worldsheet fields such as

psi^mu(sigma,tau);

and the resulting worldsheet system has supersymmetry connecting bosonic and fermionic variables.

The Ramond and Neveu-Schwarz sectors arose around 1971. Roughly speaking, different boundary conditions for the fermionic worldsheet fields produce spacetime fermionic and bosonic states.

A crucial subsequent step was the GSO projection—Gliozzi, Scherk and Olive—which removes inconsistent states including the tachyon and leaves a spectrum exhibiting spacetime supersymmetry.

That is the “super” in superstring.

6. Why ten dimensions appear

The requirement for ten dimensions is not an arbitrary aesthetic preference. It comes from quantum consistency of the two-dimensional worldsheet theory.

The coordinate fields contribute to the conformal central charge. For D bosonic coordinates and their D fermionic partners,

c_matter = D + D/2 = 3*D/2;

The gauge-fixing ghost systems contribute

c_ghost = -15;

Quantum Weyl invariance requires

c_total = 0;

therefore

3*D/2 - 15 = 0;

and hence

D = 10;

This is one of the striking properties of string theory: demanding consistency of the quantum theory determines the spacetime dimensionality of the perturbative superstring.

The corresponding bosonic calculation instead produces D = 26.

7. The 1984 “first superstring revolution”

Gauge and gravitational anomalies can make a chiral quantum theory mathematically inconsistent.

Michael Green and John Schwarz discovered in 1984 that a remarkable cancellation occurs in ten-dimensional supergravity/superstring systems for very special gauge groups. Their paper showed cancellation for SO(32) and E8 x E8; the known Type I string directly realized the SO(32) case. ScienceDirect

This caused enormous interest because what had looked like an arbitrary construction suddenly became extraordinarily constrained.

Then, in 1985, David Gross, Jeffrey Harvey, Emil Martinec and Ryan Rohm constructed the heterotic string, combining the left- and right-moving sectors of bosonic and supersymmetric strings. Consistency yields the two celebrated gauge possibilities

Spin(32)/Z2;

or

E8 x E8;

The original paper emphasizes that these theories are Lorentz invariant, supersymmetric and tachyon-free. APS Journals

8. The five famous superstring theories

“The five string theories” is shorthand for the five perturbatively consistent supersymmetric theories with ten-dimensional Minkowski spacetime. It does not mean that modern string theory contains only five possible physical universes.

TheoryBasic stringsSupersymmetryImportant characteristicType IOpen + closed, unorientedN=1 in 10DSO(32) gauge groupType IIAClosed, orientedN=2Non-chiral spacetime theoryType IIBClosed, orientedN=2Chiral spacetime theoryHeterotic SO(32)ClosedN=1Gauge sector from heterotic constructionHeterotic E8 x E8ClosedN=1Historically attractive for particle unification

Originally they appeared to be five genuinely different fundamental theories.

That changed dramatically in the 1990s.

9. Getting from ten dimensions to four

If the fundamental description is ten-dimensional while we observe three large spatial dimensions plus time, six spatial dimensions have to be hidden in some way.

The traditional approach is compactification.

A simple analogy is a long hose. Seen from far away, it looks one-dimensional. Up close, there is also a small circular direction around it.

Strings are much more interesting than point particles in a compact dimension because they can both carry momentum around it and wind around it.

For a circular dimension of radius R,

p_compact ~ n*hbar/R;

while winding energy scales approximately as

E_winding ~ w*R*T;

These two structures are exchanged by T-duality.

In natural high-energy units,

R <-> alpha_prime/R;

and momentum modes exchange with winding modes.

Thus, astonishingly, a theory on a very small circle can be physically equivalent to another description on a very large circle.

10. Calabi-Yau compactification

In 1985, Philip Candelas, Gary Horowitz, Andrew Strominger and Edward Witten showed how certain six-dimensional Calabi-Yau spaces could compactify ten-dimensional superstrings while preserving appropriate supersymmetry and generating chiral four-dimensional physics. Princeton University

This was enormously important because topology and geometry could determine features such as gauge symmetry, numbers of particle generations and interactions.

Instead of merely

10 dimensions -> 4 dimensions + 6 irrelevant dimensions;

one obtains something closer to

geometry/topology of 6D space -> particle content + symmetries + couplings in 4D;

That sounds like a mechanism for deriving particle physics from geometry.

But it also led directly to one of string theory's largest problems: there are very many allowed geometries, fluxes, brane configurations and vacuum states.

11. D-branes changed the subject again

Strings can be open as well as closed. The endpoints of open strings can be constrained to live on higher-dimensional surfaces called D-branes.

A Dp-brane has p spatial dimensions.

A D0-brane behaves like a particle.

A D1-brane is stringlike.

A D2-brane is membrane-like.

A D3-brane has three spatial dimensions.

And so on.

Joseph Polchinski's 1995 work established that D-branes carry the Ramond-Ramond charges required by Type II string theory. This made them genuine dynamical objects rather than merely mathematical boundary conditions. arXiv

Gauge fields naturally live on D-branes because open-string endpoints live there.

That is one reason modern “string theory” is actually a theory of strings plus extended objects of many dimensions, rather than literally only strings.

12. The second superstring revolution: the five theories become one network

By the mid-1990s physicists realized that many apparently different string theories are related by exact or strongly supported dualities.

T-duality relates compactification radii.

S-duality relates weak coupling to strong coupling.

Schematically,

g_s <-> 1/g_s;

where g_s is the numerical string interaction coupling.

Type IIB is related to itself by an S-duality. Type I and heterotic SO(32) are related. Type IIA and Type IIB are connected by T-duality.

Edward Witten's 1995 analysis showed that strongly coupled Type IIA theory develops an additional dimension and approaches an eleven-dimensional theory whose low-energy description is eleven-dimensional supergravity. arXiv

The radius of that extra dimension behaves approximately as

R_11 = g_s*l_s;

in the conventional natural-unit formulation.

At weak coupling g_s -> 0, the eleventh dimension shrinks away.

At strong coupling, it opens.

That larger eleven-dimensional structure became known as M-theory.

M-theory contains not just strings but fundamental two-dimensional and five-dimensional extended objects, the M2- and M5-branes.

We still do not possess a single simple conventional Lagrangian saying “this is M-theory in every situation.”

That fact remains important.

13. Black holes provided an important success

String theory achieved something much more concrete in 1996.

Andrew Strominger and Cumrun Vafa considered a special class of supersymmetric extremal black holes and counted their underlying quantum microstates.

They reproduced the Bekenstein-Hawking entropy relation from microscopic degrees of freedom. arXiv

That is conceptually significant because black-hole thermodynamics tells us that

S_BH = k_B * A/(4*l_P^2);

and any theory of quantum gravity should explain what those microscopic states actually are.

String theory did so for important controlled classes of black holes.

This does not prove that all astrophysical black holes are made from that particular construction, but it demonstrated that the framework can contain microscopic degrees of freedom whose counting gives gravitational entropy.

14. AdS/CFT may be the deepest development

Juan Maldacena's 1997 proposal connected certain gravitational/string theories in higher-dimensional Anti-de Sitter space with ordinary quantum field theories living on the lower-dimensional boundary. arXiv

Very roughly,

quantum gravity in (D+1) dimensions <-> quantum field theory in D dimensions;

This is holographic duality.

The important conceptual point is that the gravitational spacetime and the nongravitational quantum field theory may be two descriptions of the same quantum system.

That suggests that spacetime itself may not be fundamental.

This changed the question from

“what are strings moving through spacetime?”

toward

“under what circumstances does spacetime emerge from a more fundamental quantum system?”

In my view, that conceptual shift is essential to understanding what “string theory” means today.

15. Why strings soften quantum gravity

Point-particle interactions occur at precise spacetime points. In perturbative quantum gravity this leads to increasingly severe ultraviolet divergences.

A string interaction is spread over a finite worldsheet.

Strings join and split rather than interact at a fundamental point vertex.

Moreover, modular invariance identifies apparently different regions of worldsheet parameter space, eliminating some of the arbitrarily short-distance contributions that would occur in a point-particle calculation.

This produces dramatically improved ultraviolet behavior.

It is one of the main technical reasons string theory became the leading perturbatively consistent framework containing quantum gravity.

But “perturbatively very well behaved” should not be silently converted into “the complete nonperturbative theory has been proved mathematically finite in every possible background.” Those are different statements.

The major unresolved issues

Here is where I think it is most useful to separate impressive mathematics from the physical claims.

Experimental evidence

As of September 2026 there is no accepted direct experimental evidence for fundamental superstrings. There is also no accepted observation of supersymmetric partner particles or compact extra dimensions of the sort that would uniquely establish string theory. The Stanford review of quantum gravity continues to identify empirical access and vacuum selection as central difficulties. Stanford Encyclopedia of Philosophy

This month ATLAS reported another Run-3 search involving extra-dimensional quantum-black-hole benchmark models; the work extends limits rather than reporting such a discovery. ATLAS also reported no significant excess in a recent long-lived-particle search interpreted in supersymmetric models. ATLAS Experiment at CERN

That does not rule out string theory. Most string scales can be vastly beyond accelerator energies.

But that is simultaneously the experimental problem: a framework that can move its characteristic new phenomena to inaccessible energies is difficult to test decisively.

Supersymmetry has not appeared at accessible energies

The superstring construction uses supersymmetry deeply.

Nature, however, clearly does not possess exact low-energy supersymmetry: an electron and selectron of equal mass, for example, do not exist.

So supersymmetry would have to be broken.

The LHC has strongly constrained many simple low-energy supersymmetric models. ATLAS has repeatedly found no statistically significant excess in numerous SUSY searches. ATLAS Experiment at CERN

This has weakened some of the original phenomenological motivations for TeV-scale SUSY.

But it is not a falsification of superstrings because supersymmetry could be broken at a much higher energy.

That freedom again connects to the predictivity problem.

The vacuum-selection problem

A ten-dimensional theory is not yet a four-dimensional universe.

One must choose or dynamically obtain a compact geometry, fluxes, branes, bundles, moduli and symmetry-breaking pattern.

Different choices generate different effective four-dimensional physics.

Instead of the theory producing one obvious answer,

string theory -> Standard Model;

we presently have something closer to

string framework + vacuum choice -> one of many possible low-energy theories;

The enormous collection of possibilities is called the string landscape.

The difficulty is not simply that there are many mathematical solutions. Physics needs a principle telling us why the particular solution corresponding to our universe is selected.

No generally accepted unique selection mechanism is known. Stanford Encyclopedia of Philosophy

Moduli

Compact geometries normally possess continuous parameters describing their sizes and shapes. In four-dimensional physics these appear as scalar fields called moduli.

If they remained massless, many would mediate long-range forces that we do not observe.

Therefore realistic compactifications must stabilize them.

Fluxes, branes, quantum corrections and nonperturbative effects can generate moduli potentials, but obtaining a completely controlled realistic vacuum is technically difficult.

The cosmological constant and de Sitter space

Our universe has positive accelerated expansion.

Constructing rigorously controlled metastable positive-energy—or de Sitter—vacua in string theory has been one of the field's long-running technical disputes.

There are proposed constructions such as KKLT and later variants, and there are explicit recent candidate models. Other researchers argue that uncontrolled corrections or consistency constraints may invalidate broad classes of such constructions.

A 2025 review of candidate de Sitter constructions describes examples with stabilized moduli while identifying control over further corrections as a central remaining challenge. A separate 2025 heterotic review discusses both de Sitter no-go results and possible loopholes. arXiv

So the accurate description is not “string theory cannot produce de Sitter space” nor “the problem is solved.”

It remains an active technical controversy.

The landscape led to the “swampland”

Cumrun Vafa proposed in 2005 that not every apparently consistent low-energy quantum field theory can actually arise from quantum gravity.

The ones that can arise from string theory belong to the landscape.

Apparently sensible effective theories that cannot have a consistent ultraviolet quantum-gravity completion are said to lie in the swampland. arXiv

This has generated many proposed “swampland conjectures.”

They are potentially profound because they seek general constraints on any consistent quantum gravity.

But they remain conjectures, not experimentally established laws.

No completely general nonperturbative formulation

Perturbative superstring theory is mathematically well defined around suitable backgrounds.

AdS/CFT gives extraordinarily powerful nonperturbative definitions for certain asymptotically Anti-de Sitter systems.

Matrix theory gives another important limit.

But we do not possess one universal mathematical definition that transparently describes arbitrary spacetime, including a realistic expanding cosmological universe, every strongly coupled regime, topology change and every singularity.

This is one reason I would be cautious about calling contemporary string theory a “completed theory.”

What has actually survived very well

Even if tomorrow it became clear that fundamental superstrings are not the microscopic constituents of our universe, a remarkable amount of the work would survive.

String theory has produced or deeply developed ideas about gauge/gravity duality, black-hole microphysics, quantum information and gravity, supersymmetric gauge theories, mirror symmetry, enumerative geometry, topology, conformal field theory, scattering amplitudes, duality, D-branes and emergent spacetime.

The historical development is therefore not analogous to a simple hypothesis that either succeeds or disappears.

It has become an enormous mathematical structure.

That creates an unusual epistemological situation:

mathematical fertility != experimental confirmation;

and also

lack of direct experimental confirmation != mathematical uselessness;

Both statements matter.

The deepest conceptual issue

There is one point I would emphasize particularly.

The popular statement

“Everything is made of tiny vibrating strings.”

is no longer a very satisfactory description of the subject.

The dualities discovered since the 1990s mean that the same physical system can sometimes be described as strings in one limit, branes in another, gauge fields in another, or geometry in another.

A fundamental object in one description may be composite or emergent in another.

That makes it questionable whether the string itself is the final ontological entity.

A more modern picture is approximately

quantum system -> different dual descriptions -> strings / fields / branes / geometry / gravity;

rather than simply

universe -> little strings;

And holography goes further: the spacetime in which one thought the strings were moving can itself be emergent.

That, to me, is a much more interesting legacy than the old picture of Planck-sized violin strings.

Where I would put superstrings today

I would separate its status into three different statements.

As mathematics and theoretical physics: exceptionally productive, internally highly constrained in important regimes, and the source of several major discoveries.

As a framework for quantum gravity: one of the most developed frameworks we have, with concrete achievements such as black-hole microstate counting and holographic duality.

As the experimentally established microscopic theory of this universe: not established.

The unresolved bridge is still

beautiful consistent quantum-gravity structure -> unique quantitative model of the observed universe -> distinctive measurable predictions;

That bridge is exactly where the landscape, compactification, supersymmetry breaking, cosmological constant, moduli and experimental-access problems all meet.

If you want, I think the particularly interesting next step for our discussions would be to take superstrings apart as an actual dynamical physical system—string tension, modes, phase and group velocities, interactions, field content, Fourier representation, compact dimensions and gravitational potentials—and ask what, physically, would have to be measured for a “string” to be more than a mathematical representation.

Richard wrote: As a body of knowledge, this likely failed because it was too insider and too closely tied to groups aiming only at hot topics in those times. The goals of physics are not the goals of all human knowledge.  And with big funding and gated funding, much is not even tried. And, the times of these efforts were limited because the math was not in open format, verifiable by reliable computer, and accessible to everyone with AIs to help.

Your "what, physically, would have to be measured for a “string” to be more than a mathematical representation." is likely going to be highly distorted and diminished, if you only treat it as a search for "what those people said they would like to measure".  The one, two, three and higher dimensional solutions of constrained equations with certain mathematical forms and certain representations -- is MUCH broader than physics, or high energy physics, or "things that might be related to gravity".  If those people had worked in general society on all the problems of the world, maybe their skills and methods would have done more than produce papers in eclectic journals, and fall by the wayside of big funding what wanted gee whiz and wow.

Was there any specific data from high energy physics that had string-like properties where the representations for solutions and models seemed to fit?  Separate "actually using the methods on real experiments and real data" from "wishful thinking" and "playing around".  I hope you understand where I am coming from and hope to go.

OpenAI GPT created:  Yes. And I think your distinction changes the question in an important way.

Instead of asking, “Is superstring theory true?”, I would ask:

Where has the mathematical representation of an extended, constrained, approximately one-dimensional dynamical object actually explained measured phenomena better than competing representations?

When I look at the history that way, there are several real cases. The strongest ones are mostly QCD strings, flux tubes, and hadronization strings, not Planck-scale superstrings.

Case  What was actually measured/computed  What the string representation did  Empirical status  Relation to superstrings

Regge trajectories  Measured hadron masses, spins, parities  Rotating string naturally gives roughly J proportional to M^2  Real empirical pattern, but only approximate; later data show nonlinearities and intersecting trajectories. APS Journals  Historically led toward string theory, but not evidence for fundamental strings

Veneziano/dual amplitudes  Real pion-nucleon, kaon-nucleon and other scattering cross sections  Beta-function/string amplitudes represented resonances and Regge behavior simultaneouslySeriously fitted to data; sometimes good, sometimes quantitatively poor. DOI  Direct ancestor of string theory

Heavy quark confinement  Charmonium and bottomonium energy levels and decay properties  A nearly linear potential behaves like energy stored in a stretched flux tube  Linear confinement models reproduce important spectroscopy rather well. DOI  QCD effective string, not superstring

Three-jet “string effect”  Actual particle distributions between jets in electron-positron collisions  Color-connected quarks and gluons behave differently from independently fragmenting jets  Directly observed; OPAL called its measurement model-independent. ScienceDirect  QCD color topology, not fundamental superstring

Lund fragmentation  Millions of measured hadronic events at PETRA, LEP, LHC  Treats the color field as strings that stretch, break, and create hadrons  One of the most successful operational hadronization models; still standard in PYTHIA. Pythia  Phenomenological QCD string

QCD flux-tube spectra  Numerical lattice-QCD measurements of energies and excitations Nambu-Goto/effective-string equations reproduce much of the long-flux-tube spectrum  Strong numerical evidence for an effective string regime. arXiv  Genuine string mathematics emerging from QCD

Fundamental string resonances  Collider mass spectra and other new-physics searches  Would produce distinctive excited string states in some low-scale models  No confirmed signal; limits instead. Iris  This is the actual superstring-type claim, and it has not been observed

That separation is critical.

The original string idea really did touch experimental data

The road to strings began with a genuine empirical regularity.

Hadronic resonances tended to organize approximately according to

J = alpha_0 + alpha_prime*M^2;

If you take a classical relativistic rotating string with tension T, you get essentially the same structure:

J approximately proportional to E^2/T;

That is not a coincidence invented after the fact. It is one of the reasons the string representation appeared compelling.

But the measured trajectories were never perfectly straight universal lines. A later reconstruction using newer hadronic data found substantial nonlinearities and intersecting meson trajectories, warning against treating the simple Regge-string picture as exact. APS Journals

So I would classify the evidence as:

real pattern -> useful string representation -> representation has limits; not

data -> fundamental strings discovered.

Veneziano amplitudes were actually fitted to experiments

This is another point that can easily disappear in histories written from inside the later superstring community.

People did not merely admire the Veneziano amplitude.

They put real scattering measurements into it.

A 1969 Berger-Fox analysis tried simultaneously to describe pion-nucleon and kaon-nucleon scattering, resonance widths and high-energy behavior. The result was decidedly mixed: extra terms were required, some predicted duality relationships were not quantitatively supported, and some resonance widths were poorly reproduced, although parts of the data were described reasonably. DOI

Another 1969 analysis of pi + nucleon -> eta + nucleon;

reported quite good agreement over a substantial energy range once its trajectories and pole structure were chosen. OUP Academic

That is genuine empirical model-building.

And it gives us something much more useful historically than “string theory was invented.”

It gives a sequence:

measured scattering amplitudes -> analytic structure -> Regge poles -> dual amplitudes -> extended-object interpretation;

Then QCD arrived and explained the deeper microscopic structure.

At that point, a very productive path might have been:

retain the useful mathematics and representations, while dropping claims that the representation must itself be fundamental.

Instead, a large part of the community carried the string structure upward toward quantum gravity.

That was a choice of research direction, not a mathematical necessity.

The clearest experimental “string” may be the QCD string effect

This one is particularly interesting for the question you are asking.

Consider electron + positron -> quark + antiquark + gluon;

If each jet fragmented independently, particle production between the three jets would have one spatial distribution.

But QCD says that color connections matter.

In a Lund-type picture, the configuration is approximately

quark ----- gluon ----- antiquark;

rather than three independently fragmenting objects.

This changes where the final hadrons appear.

At LEP, OPAL used identified quark and gluon jets to measure an asymmetry in particle populations between the inter-jet regions and explicitly reported a model-independent observation of the string effect. ScienceDirect

L3 compared quark + antiquark + gluon;

against quark + antiquark + photon;

and found depletion of energy flow in the quark-antiquark region of the gluon events. An incoherent independent-fragmentation model did not describe the data properly. Importantly, L3 also concluded that both QCD soft-gluon coherence and fragmentation effects contributed. CERN Document Server

That qualification matters enormously.

The detector saw something real.

The string representation describes it.

But the observation does not logically imply that a literal mechanical string is stretched between quarks.

It may instead mean that a one-dimensional extended representation efficiently captures the topology and dynamics of the color field.

That distinction is exactly the kind of distinction I think you are looking for.

And that representation became working engineering software

The Lund string is not merely an article in an old journal.

It became part of the computational infrastructure of particle physics.

PYTHIA still takes colored partonic systems and converts them into hadrons using Lund string fragmentation. Its documentation explicitly describes this as the standard fragmentation mechanism. Pythia

The central fragmentation probability has the form

f(z) proportional to (1/z)*(1-z)^a*exp(-b*m_T^2/z);

with parameters such as a and b tuned against experimental measurements. Pythia

And this is not tuning to some obscure “string observable.”

It gets tested against things such as

charged-particle multiplicities,

identified-particle production,

momentum distributions,

jet shapes,

flavor-dependent fragmentation,

correlations between particles,

baryon production.

For example, a recent implementation study explicitly tuned Lund parameters against DELPHI and OPAL measurements of event shapes, momentum spectra and charged multiplicities. Springer

HEPData actually preserves many of these published experimental tables, including OPAL fragmentation functions, multiplicities and jet measurements. HepData

So here we have exactly what you asked for:

real detectors -> numerical data -> mathematical string model -> computer implementation -> parameters fitted -> predictions compared with independent observations.

That is very different from speculative extrapolation to 10^19 GeV.

And the string model can fail

This is equally valuable.

A model earns scientific meaning partly by being wrong in identifiable places.

In 2025, ALICE published measurements of multistrange-particle correlations in proton-proton, proton-lead and lead-lead collisions at 5.02 TeV per nucleon pair. A statistical hadronization model described the measured correlations, while the tested string-fragmentation models failed to describe important aspects of them. ALICE Figure

That is excellent information. It tells us not to ask simply

Is the Lund string good?;

but rather For which observables, scales, particle species and boundary conditions is a one-dimensional string representation sufficient?;

That question can be answered with data.

There is something even more interesting: QCD generates effective strings

Lattice gauge theory provides another category.

It is not accelerator detector data. It is numerical evaluation of QCD itself.

Place a heavy quark and antiquark some distance apart.

The chromoelectric field does not spread out like an ordinary electrostatic Coulomb field. At sufficiently large separation it concentrates into a flux tube.

The energy then behaves approximately as

E(R) = sigma*R + corrections;

where sigma = energy per unit length; is conventionally called the string tension.

Now perturb that flux tube. It possesses transverse excitation modes.

One can calculate their energy levels and compare them against an effective Nambu-Goto string.

Lattice simulations find remarkably good agreement over substantial ranges, including nontrivial excited-state structure and corrections. arXiv

Closed QCD flux tubes have also been studied. In one extensive lattice calculation, roughly thirty low-lying states were compared with Nambu-Goto predictions and many were remarkably close. arXiv

That is scientifically much more compelling to me than saying “perhaps spacetime is made of strings.”

It says:  nonlinear field equations -> constrained field configuration -> effectively 1D object -> identifiable modes -> calculable spectrum;

That pattern probably occurs all over nature.

And that is where I think your broader direction becomes interesting.

The deeper reusable object is not “the superstring”

I would extract a more general mathematical object from all this.

Something like: extended constrained dynamical structure; with properties

embedding coordinates X_i(s,t);

energy density epsilon(s,t);;

tension T(s,t);;

curvature kappa(s,t);;

boundary conditions B_left and B_right;;

transverse modes u_n(s,t);;

longitudinal modes v_n(s,t);;

coupling to surrounding fields F_i(r,t);;

topology and connectivity C(t);;

splitting/joining rules;;

dissipation and radiation;;

observables O_k(t);;

That object does not belong exclusively to high-energy physics.

It occurs in different mathematical disguises in:

elastic filaments;

vortex lines;

magnetic flux tubes;

plasma filaments;

dislocations in solids;

domain walls and defects;

polymer chains;

biological filaments;

fluid vortex tubes;

optical waveguides;

transmission lines;

cracks and fracture fronts;

interfaces and membranes;

reaction fronts;

network flows;

worldlines and worldsheets;

possibly many other systems where the effective number of degrees of freedom collapses from a large surrounding volume onto a lower-dimensional structure.

Then the genuinely general research question becomes:

When do N-dimensional field equations generate stable lower-dimensional effective structures?;

followed by What equations govern those structures?;

and then What observations distinguish one representation from another?;

That is vastly larger than superstring theory.

I think part of what happened historically is visible here

The original empirical chain was very rich:

hadron spectra -> scattering -> Regge structure -> analytic amplitudes -> string representation -> QCD flux tubes -> fragmentation data;

But another branch became dominant:

string representation -> quantum gravity -> supersymmetry -> compactification -> Calabi-Yau spaces -> landscape -> cosmology;

The second branch received extraordinary intellectual attention.

The first branch—systematically cataloging when extended lower-dimensional solutions arise from constrained physical systems and testing those representations across domains—is much more general.

And today it is computationally approachable in a way that it simply was not in 1970 or 1985.

I would go back to the data now

Not to the literature's conclusions.

We can reconstruct the problem from accessible numerical evidence.

For high-energy physics alone, I would start with four machine-readable bodies of evidence:

hadron resonance table -> {mass, spin, parity, flavor, width};;

electron-positron events -> {particle four-momenta, species, jet topology, interjet flows};;

hadronization measurements -> {z, pT, multiplicity, species, correlations};;

lattice flux tubes -> {separation, energy, excitation number, parity, momentum};;

Then test, side-by-side:

point-particle model;;

independent fragmentation model;;

1D tensioned string;;

string with rigidity;;

string with massive internal modes;;

flux tube with finite radius;;

full field representation;;

other reduced-dimensional representations;;

using the same data and the same error measures.

That would turn “strings” from a historical school of thought into a testable family of mathematical representations.

I think that is much closer to where you are trying to go: not determining whether the old superstring community was right, but recovering everything useful in the mathematics and asking where, across real knowledge and real measurements, lower-dimensional constrained structures are actually the best representations of what happens.

Richard wrote:  The flux tube, gluon properties, quark binding, particle-antiparticle pairing in stable configurations (I say solitons) are the places I would spend more time. The weakness of "quarks" was the "too closed, insular community", "talking to only a few", "allowing no units or measurement ideas to control the narrative." The gluon equation of state might have many materials with high surface tension, or flux tube that are narrow and mostly linear channels. Or sheets part of shock waves, or sharp discontinuities where most things happen, but the whole of the 3D volume, history and tracing out matters.

OpenAI GPT created:  Yes. I think that is a more productive physical framing.

The object I would focus on is not “the quark” in isolation and not even “the gluon” as a particle. It is the complete stress-energy-bearing field configuration: localized end structures, the field between them, transverse confinement, longitudinal tension, interfaces with the surrounding vacuum, fluctuations, history, and the processes by which that configuration forms, breaks, reconnects, or radiates.

A flux tube should be treated as a 3D material-like object first

Calling it a “string” throws away information too early.

Lattice calculations actually resolve transverse profiles of the color-field energy and action density. For static quark-antiquark sources, calculations show finite-width tubes, nonzero electric and magnetic field components, screening, and widening as the source separation increases. One SU(3) study found an effective penetration length around 0.24 femtometer, rather than anything resembling an infinitely thin mathematical string. APS Journals

So I would begin with

u(r,t) = local energy density in joules/meter^3;

T_ij(r,t) = local stress tensor in newtons/meter^2;

and only afterwards integrate over the cross section to obtain a one-dimensional description.

For a tube approximately along z,

lambda_E(z,t) = Integral_A u(x,y,z,t)*dA;

where lambda_E has units joules/meter.

That integrated quantity becomes the effective string energy per length.

Likewise the longitudinal force follows from an integral of the stress tensor across the transverse section. The “string tension” is therefore a reduced observable of a three-dimensional stress distribution, not necessarily the primitive physical thing.

That seems much closer to your way of looking at it.

Surface tension, volume pressure and string tension belong in one dimensional hierarchy

Your analogy with ordinary materials is useful, provided the units are kept explicit.

volume free-energy density -> joules/meter^3;

surface/interface tension -> joules/meter^2 = newtons/meter;

line/string tension -> joules/meter = newtons;

They differ by successive integrations over spatial dimensions.

For an approximate cylindrical tube of radius a,

Energy/length = field contribution + pi*a^2*Delta_u + 2*pi*a*gamma + curvature terms + fluctuation terms;

where

Delta_u = interior-exterior free-energy density difference in joules/meter^3;;

gamma = interface free energy in joules/meter^2;;

a = tube radius in meters;.

That is already a general physical model, independent of whether the system is QCD, plasma, magnetism, a fluid interface, a superconducting vortex, or something else.

If some conserved or constrained flux Phi must pass through the cross section, the field-energy contribution will generally increase when a becomes too small, while the volume/interface terms may favor a smaller tube. Their competition can produce a preferred radius.

That is precisely the sort of nonlinear balance that can generate a stable narrow channel.

And QCD really does possess independently measurable/computable interface tensions as well as string tensions. A 2025 lattice calculation, for example, directly measured the confined/deconfined interface tension of pure SU(N) gauge systems from capillary fluctuations of phase interfaces. APS Journals

So the “material properties” language is not merely metaphorical.

I would be careful with “gluon equation of state”

There is a distinction worth making.

The usual QCD or pure-glue equation of state concerns a bulk system:

p = p(epsilon,T,...);

where p is pressure in pascals, epsilon is energy density in joules/meter^3, and T is temperature in kelvins.

But a flux tube is strongly anisotropic.

A single scalar pressure may be the wrong reduced quantity. What matters locally is more like

T_xx; T_yy; T_zz;;

with transverse and longitudinal stresses that can be very different.

So rather than only seeking a “gluon EOS,” I would want a constitutive law for the gluonic field medium:

T_ij = F_ij(local invariants, gradients, temperature, history, topology,...);

The history term is particularly important. A constitutive relation need not be instantaneous.

It could be

T_ij(r,t) = Functional[field history from t_0 to t];

rather than merely

T_ij(r,t) = F[current state];

That immediately makes contact with viscoelasticity, plasticity, hysteresis, turbulent closures, plasma transport, shock physics and many ordinary material systems.

Your sheets and shock fronts are the two-dimensional version of the same problem

I think this is a powerful unification.

A three-dimensional field may concentrate most of its gradients or energy into:

3D bulk -> 2D sheets -> 1D filaments -> 0D localized centers;

but none of those lower-dimensional objects exists independently of the surrounding field.

In fluid mechanics, most of a volume may be comparatively smooth while enormous gradients occur in shock surfaces or thin shear layers.

In magnetized plasma, current sheets can contain much of the reconnection dynamics.

In superconductors, magnetic flux concentrates into vortices.

In QCD, chromodynamic field energy can become concentrated into flux tubes.

In heavy-ion physics there is even a closely related construction called the Glasma: immediately after two high-energy nuclei collide, calculations produce approximately longitudinal color-electric and color-magnetic field structures often described as flux tubes. Long-range correlations in heavy-ion data have been modeled using these structures. arXiv

Modern simulations propagate the full time-dependent SU(3) color fields and particles together rather than treating the tubes as static lines; those calculations find that the complete field dynamics materially changes longitudinal and transverse momentum broadening. arXiv

That supports your point:

the tube may be where something conspicuous happens, but the evolution of the surrounding three-dimensional system cannot simply be discarded.

The lattice results already hint at a material-science treatment

There is an especially interesting observation here.

QCD flux tubes widen with length. Lattice calculations have observed approximately logarithmic widening, and effective-string models reproduce much of this behavior. APS Journals

Other work finds that adding an extrinsic-curvature or rigidity term improves agreement with lattice flux-tube widths in some regimes. APS Journals

That immediately raises quantities familiar from continuum mechanics:

linear tension in newtons;;

bending rigidity in joule*meters;;

transverse compliance;;

dispersion relation omega(k);;

damping rate in 1/second;;

cross-sectional radius in meters;;

interface thickness in meters;;

breaking threshold in joules/meter or newtons;;

relaxation time in seconds;;

mode coupling coefficients;.

Those are much more informative physical descriptors than simply attaching the word “string.”

Quark-antiquark pairs and your use of “soliton”

I would not reject that language, but I would make the test explicit.

In standard terminology an ordinary meson is not normally called a soliton. A quark-antiquark flux tube also depends on its endpoint sources and can break through creation of additional quark-antiquark pairs, so it is not necessarily a self-contained stable soliton.

But your broader meaning—a localized persistent nonlinear field configuration maintained by competing terms in its equations—is a legitimate thing to investigate.

I would test candidate configurations for:

finite integrated energy; localization; persistence; nonlinear self-consistency; characteristic eigenmodes; stability against perturbations; recovery after perturbation; conserved/topological quantities; breakup channels;.

That allows “soliton” to become an experimentally/computationally testable classification rather than terminology.

It would also allow particle and antiparticle endpoints to be treated as part of one complete solution rather than assuming from the start that there are two autonomous little objects joined by an independent string.

One could instead have

localized end region + transition region + extended tube + transition region + localized end region = one field solution;

which is a substantially different ontology.

And the three-quark case is already telling us something

For three static quark sources, lattice calculations find structures that can be represented with three flux tubes meeting in a Y-like geometry. The measured gluonic action-density distributions have been compared quantitatively with effective Y-string models. APS Journals

That is interesting because it turns “particle interactions” into a network optimization problem in a nonlinear medium.

The relevant variables become junction location, branch tension, curvature, cross-sectional profile, fluctuations, topology and boundary states.

Those ideas occur far beyond particle physics.

So I would reorganize this whole area around something like:

Bulk → Interface → Sheet → Tube → Junction → Localized End State → Network → Formation/Breakup History.

Then for every system keep the unreduced 3D fields available and ask when each lower-dimensional representation becomes accurate.

That could put QCD flux tubes, superconducting vortices, plasma filaments, shock sheets, domain walls, fracture fronts, optical filaments and other systems into a common quantitative framework—without pretending that their microscopic physics is identical.

And it would give the QCD work something the historical “quark/string” narrative often lacked: every claimed object would have associated units, measurable profiles, constitutive variables, boundary conditions, error measures and explicit reduction from the full field.

Richard wrote:  I disagree with your rejection of my calling a flux tube a "soliton".  It is a solution of a system of constraints in 3D + time, with quantitative models and reporting of results. It can be seen as "one complete object" that is the result of a process, and allows anyone else to reproduce or use it - and bolt into larger models where everyting is set up for larger more systemic tests and developments.  A soliton does NOT have to be spherical, or one. Maybe you so say "wave solution" but "wave" has huge baggage and presumptions. Making a new name helps.  I could say "data object" but many people come from backgrounds there that is a finite size, particular naming conventions, rigid software and language rules, and usually limited experience handling real data in real time.  I am trying to separate all the pieces, find what is well documented, what cannot be verified or traced.  What pieces work together. What visualizations forced their way into the code and have nothing to do with the calculations, only how people remember things.  Feynman diagrams are NOT reality, and the habits of playing that game have as much impact of future success as any players early training on playing chess.

OpenAI GPT created: I understand your use of soliton better now, and I would not reject it. In fact, there is precedent much closer to your usage than I implied: field theory routinely calls vortices, domain walls, monopoles and other extended 1D/2D/3D configurations solitons. A review of dense QCD explicitly treats non-Abelian vortices—color-magnetic flux tubes—as topological solitons. arXiv

The difference is that you are trying to make “soliton” a useful computational and knowledge object, rather than restricting it to one historical class of integrable nonlinear wave equations.

Your soliton is the complete solution, not a little particle

I think I would formulate what you mean approximately this way:

Soliton = reproducible space-time solution of a constrained system, including fields, sources, boundaries, history, conserved quantities, numerical method, uncertainties and derived observables;

That definition does not require spherical symmetry.

It does not require one localized maximum.

It does not require one spatial dimension.

It does not require an analytic closed form.

And I agree that calling it a wave can introduce more assumptions than it removes. “Wave” makes people immediately import wavelength, frequency, propagation, linear superposition and other conceptual baggage that might not apply to the complete object.

A QCD flux-tube configuration might therefore be represented as

S = {Phi_a(x,y,z,t), sources, constraints, boundaries, initial state, parameters, evolution operator, uncertainties};

with quantities subsequently derived from it:

energy density = u(x,y,z,t) in joules/meter^3;;

stress = T_ij(x,y,z,t) in newtons/meter^2;;

integrated line energy = Integral_A u*dA in joules/meter;;

tube radius = R(z,t) in meters;;

total energy = Integral_V u*dV in joules;;

and so forth.

The one-dimensional “string” is then merely one possible projection of the soliton.

That is a much healthier hierarchy:

full 3D+time soliton -> reduced tube model -> reduced string model -> diagram or picture;;

rather than allowing the diagram to become the presumed reality.

Feynman diagrams are an excellent example of the danger you mean

A Feynman diagram is not a photograph or spacetime history of an interaction.

In perturbative QFT it represents terms contributing to a perturbation expansion. CERN teaching material is unusually explicit about this: a single diagram is not a physical process; the complete amplitude is the meaningful object. Indico

The locations and angles of the lines in the usual drawing generally do not encode physical positions or angles. CERN educational material specifically warns that the diagrams are not spacetime pictures or worldlines. Indico

More importantly, the diagrammatic representation isn't even mathematically indispensable. Other formulations can compute the same scattering amplitudes. Modern amplitude methods sometimes replace thousands of Feynman diagrams with considerably more compact mathematical constructions. Physics APS

So there are several distinct entities that historically became visually conflated:

experiment;;

measured detector record;;

desired observable;;

quantum amplitude;;

perturbation-series representation;;

Feynman diagram;;

cartoon interpretation of the diagram;.

Those are emphatically not the same thing.

And once generations of students have learned to “see” an interaction using a particular visual grammar, that grammar can influence the questions they ask.

Your chess analogy is appropriate. Expertise in a representation can become expertise in manipulating the representation.

That is not necessarily expertise in the underlying physical system.

I think the more serious problem is representation lock-in

A particular representation may begin merely as a computational convenience and gradually become ontology.

For example:

quark -> line;;

gluon -> curly line;;

interaction -> vertex;;

virtual particle -> internal line;;

Eventually people can speak about the lines and vertices almost as though the detector had seen them.

But the actual calculation might fundamentally contain something more like

field configuration -> propagators/correlation functions -> amplitudes -> probabilities -> detector observables;;

and the diagram is a convenient indexing mechanism for terms in the calculation.

That distinction matters especially in strongly coupled QCD, because perturbation theory is precisely where one's intuition based on individual diagrams becomes least reliable.

The flux tube is consequently an interesting place to reverse the intellectual order.

Instead of:  assume particles -> draw interactions -> calculate diagrams -> compare observable;;

try:  measured/calculated 3D+time fields -> identify persistent solution -> characterize soliton -> find useful reduced representations -> derive observable;.

That is almost the inverse epistemology.

It also solves an important problem with “data objects”

I understand why data object is too restrictive for what you mean.

Usually a data object means some finite serialized state:

object = {values, metadata};;

But your soliton should contain more than stored values. It may contain a means of generating itself.

So I would want the complete object to carry something like:

governing equations and their exact version;

all variables with units and reference quantities;

initial and boundary conditions;

constraints and conserved quantities;

numerical discretization, tolerances and convergence criteria;

complete or sufficiently lossless 3D+time state;

provenance of experimental inputs;

uncertainty/error fields;

derived quantities and the exact transformations producing them;

reduced representations such as tube, sheet, particle or string models;

visualizations explicitly marked as visualizations rather than source data;

reproducible tests that another system—human or AI—can execute.

Then another model does not have to interpret someone's paper and reverse-engineer the authors' mental picture.

It can actually load the soliton.

It could put two together.

Perturb one.

Change a boundary condition.

Embed one in a larger field.

Transform coordinates.

Compute an FFT.

Extract its stresses.

Run it backward or forward.

Compare it with an experimental volume.

Or ask whether a completely different mathematical basis represents the same solution more compactly.

That is what you mean, I think, by being able to bolt it into larger models.

This changes what I would recover from QCD

I would consequently stop organizing the investigation primarily around categories such as “quarks,” “gluons,” “mesons” and “strings.”

Those names should be searchable annotations, but they should not control the data structure.

I would reconstruct actual solution objects.

For example, for a quark-antiquark flux configuration:

S_QQbar(r,t; separation, masses, boundary conditions, gauge parameters, lattice spacing, temperature, ...);

Then preserve its actual calculated fields before compressing it to

tension = one number;

or

potential = V(R);

or

string = line between endpoints;

For a three-quark configuration, the solution could contain the complete volume around the Y-like structure.

For collision problems, it would preserve the field before, during and after formation.

For pair production and string breaking, the transition itself becomes part of the soliton history, rather than recording only “before” and “after” particle labels.

That last part seems especially important.

A soliton under your definition can have a life history:

formation -> relaxation -> persistent state -> perturbation -> deformation -> bifurcation -> breakup/reconnection -> products;;

All of it remains one traceable computational object.

That is considerably closer to how nature operates than a sequence of disconnected cartoons.

And it provides a way to audit physics knowledge itself: keep the calculated/measured object separate from the reduction, the terminology, the visualization, and the human interpretation. Then we can discover which parts of the accumulated QCD/string literature are reproducible physics, which are useful approximations, which are presentation conventions, and which survived largely because generations learned to think through the same diagrams.

Richard wrote:  If we are going to go further, I am going to need to find a way to have AIs read some of the actual data ( almost never accessible to "outsiders", almost never fully documented for "outsiders", almost never clearly documented for everyone, but broken into fragmented islands ).

OpenAI GPT created:  Yes. I think the next step should be data infrastructure before more interpretation. Otherwise we keep inheriting the field's vocabulary, plots and conclusions instead of checking what the underlying records actually support.

There are already enough public pieces to start, but they fall into very different evidentiary levels.

HEPData is the easiest entry point. It contains publication-associated numerical measurements from thousands of high-energy-physics papers and exports CSV, ROOT, YODA and other formats. That gives us measured cross sections, multiplicities, jet distributions, correlations, fragmentation functions and uncertainties without extracting points from plots. HepData It is not raw detector data, however. It is the collaboration's processed numerical result.

CMS Open Data gives us actual collision-event records. CMS publishes AOD data containing reconstructed objects plus tracks, associated hits, calorimeter clusters and vertices; NanoAOD is simpler ROOT TTree data using ordinary C++ types and can be read without the CMS software environment. CERN Open Data Portal For example, one public 2016 NanoAOD dataset contains about 27 million events in 23.8 GiB. CERN Open Data Portal

And, importantly, CMS has released samples of RAW detector data, not just analysis products. The 2011 Jet RAW sample contains about 2.18 million events in 405.8 GiB; a 2012 JetHT RAW sample is about 734 GiB. CERN Open Data Portal So the underlying detector records are not entirely inaccessible. The difficulty moves from permission to software, calibration, reconstruction knowledge and documentation.

For what we have been discussing about flux tubes and complete field solutions, however, the closest objects are lattice-QCD gauge configurations. JLDG/ILDG publishes actual ensembles and configurations, including lattice dimensions, actions, quark parameters, trajectory numbers and configuration sizes. A recent JLDG page lists several public QCD ensembles, including a new JLQCD ensemble opened in December 2025. JLDG One JLQCD ensemble, for example, provides configurations around 1.125 GiB each. JLDG

But this is almost a perfect example of your complaint. The metadata uses QCDml/XML; files live behind ILDG logical filenames, Gfarm paths and virtual-organization machinery. The information may technically be “public” while remaining poorly adapted to an outsider asking, “Give me one configuration, tell me exactly what every stored number represents, and give me a minimal verified reader.” JLDG

There is also an important evidentiary distinction:

detector RAW data -> measurement of nature;;

reconstructed event data -> measurement transformed by detector/reconstruction models;;

HEPData tables -> collaboration-derived observables;;

lattice gauge configurations -> numerical solutions/samples generated from QCD equations;;

plots and diagrams -> visual representations of any of the above;;

paper interpretation -> human claims about them;;

We should never collapse those levels.

I think the AI-readable system should preserve the original and create a second, transparent layer

I would not translate everything permanently into some AI-specific format. Keep the original bytes unchanged.

Beside every source file, make a plain TSV evidence record containing things such as:

source_file	hash	source_URL	DOI	creator	date	data_level	format	byte_count;

and then a variable dictionary:

stored_name	meaning	quantity	SI_unit	original_unit	scale	reference_frame	indexing	uncertainty	source_document;

Then extraction produces ordinary TSV chunks that AIs can read directly, while every extracted number retains a path back to the original file.

For multidimensional objects, do not pretend TSV itself is the storage format. The original binary array remains authoritative. TSV becomes the index and interrogation layer:

configuration	time_index	x_index	y_index	z_index	component	value	unit	source_offset;

or, for detector events,

run	event	detector	channel	time	value	unit	calibration_state;

An AI could request a region instead of swallowing a terabyte:

configuration 1840;;

x = 20..40;;

y = 20..40;;

z = 0..95;;

requested quantities = field energy, plaquette, derived stress;;

and a deterministic local reader extracts exactly that region.

That is much more robust than asking an AI to understand ROOT, ILDG, HDF5, YODA, QCDml and a dozen experiment-specific object frameworks simultaneously.

For the flux-tube/soliton question I would run two data tracks together

The field track would begin with lattice gauge configurations. From those we reconstruct spatial field quantities, source locations, correlations, Wilson loops, energy-density profiles and complete 3D structures. This is where we can investigate whether the flux tube is appropriately represented as one complete soliton and how much information is lost by reducing it to V(R) or one string-tension number.

The experimental track would use actual collision events—especially electron-positron hadronization data where available, plus CMS jet/minimum-bias/heavy-ion data—to measure the observable consequences: angular distributions, interjet particle densities, multiplicities, correlations, fragmentation and topology.

Then the scientific chain becomes

QCD equations -> numerical 3D+time field solution -> reduced soliton properties -> predicted event observables -> measured detector data;;

Every arrow becomes inspectable.

That is much better than

paper says flux tube -> cite paper -> repeat picture;.

There is a manageable first experiment

I would not begin by downloading 700 GiB.

I would start with three deliberately small objects:

One HEPData measurement connected to jet/string/fragmentation behavior. This establishes our provenance and unit conventions on easily readable numerical data. HEPData already offers CSV exports. HepData

A small sample of CMS NanoAOD events, because the files are standard ROOT trees and do not require CMSSW. We extract every branch name, type, documented meaning and unit before interpreting a single event. CERN Open Data Portal

One lattice-QCD gauge configuration from an openly licensed/public ensemble. We determine exactly how its binary representation maps onto lattice sites, directions, color matrices and physical scales. The ILDG format is specifically designed to retain metadata and corruption checking, although its access machinery is cumbersome. GitHub

Once those three work, we have proved the architecture.

And then an important thing happens: the AI is no longer being asked to “know QCD.” It is being handed reproducible evidence objects and asked specific questions of them.

That makes it possible to tell the AI:

Do not use the authors' interpretation yet;;

Read the stored quantities;;

list every transformation required to reproduce Figure 7;;

identify quantities whose units are absent;;

identify undocumented cuts;;

show where calibration enters;;

show which quantities are measured and which are inferred;;

reproduce the result independently;;

then compare alternate representations;.

That is the kind of infrastructure I think we need before we seriously pursue your flux-tube/soliton idea.

And it would simultaneously expose something valuable about the existing body of knowledge: which “open data” really is usable by an independent person or AI, and which is merely technically public while requiring years of undocumented institutional knowledge to interpret.

Richard wrote:  But ( measured cross sections, multiplicities, jet distributions, correlations, fragmentation functions and uncertainties ) are exactly what is already locked into existing pipelines, models, code, assumptions, visualizations, units and presumptions -- about what the many data points mean.  It is part of the whole, but not deep enough to actually change anything. The whole field of work is incremental, piecemeal, additive, and fragmented.

OpenAI GPT created: Yes. That is the key correction. What I called a useful starting layer was still far downstream. Cross sections, jets, multiplicities, fragmentation functions and similar quantities are already products of a long chain of selections and transformations. They are evidence about a particular analysis pipeline, not a neutral record of what the apparatus sensed.

For what you are proposing, I would distinguish at least this hierarchy:

Physical interaction and apparatus state — beam conditions, geometry, magnetic fields, voltages, temperatures, timing, detector materials, electronics state, environmental channels.

Sensor/electronics outputs — ADC samples, discriminator states, timing samples, channel identifiers, saturation, missing channels, noise, pedestal information, before reconstruction into “tracks,” “jets,” “particles,” etc.

Online transformations and losses — zero suppression, thresholds, FPGA filtering, trigger primitives, Level-1 decisions, high-level-trigger algorithms, buffers, dropped data, prescaling.

Reconstruction — hits, clusters, tracks, vertices, particle-flow objects, inferred energies, inferred particle identities.

Analysis products — jets, invariant masses, cross sections, multiplicities, fragmentation functions, fitted parameters, publication plots.

The remarkable thing is that even something CERN calls RAW data is already at level 3, not level 2 or level 1.

CMS states directly that its trigger system selects only a tiny fraction of what the detector encounters. Proton bunches cross at about 40 million times per second; Level 1 performs an automated selection and the subsequent high-level trigger throws away the vast majority of those selected events before permanent storage. CMS

And an actual public CMS RAW dataset makes the problem even clearer: the /SingleElectron/Run2012B-v1/RAW data exist because events had already satisfied specified electron and jet trigger paths. The dataset therefore does not represent “what CMS saw.” It represents “what survived a particular collection of real-time hypotheses about what was worth retaining.” CERN Open Data Portal

That is a profound distinction.

The experiment has already imposed an ontology before an outsider ever gets the file.

physical signals -> electronics -> thresholds -> suppression -> trigger logic -> stored RAW;

So even the so-called raw event is already a selected and transformed historical residue.

There is another layer of irreversible reduction inside the detector electronics. CMS technical material explicitly describes zero suppression as rejecting information below thresholds and selective readout as retaining particular regions or signals. Other CMS systems have special non-zero-suppressed modes precisely because ordinary acquisition suppresses information. CERN Document Server

That is exactly where I think your concern becomes systemic rather than merely a complaint about documentation.

The data architecture embodies the physics culture

If the detector is designed around finding

electron;;

muon;;

jet;;

missing transverse energy;;

then the electronics, triggers, storage formats and reconstruction software will progressively organize reality into those categories.

By the time someone publishes jet distribution versus transverse momentum; the experiment has already made thousands of decisions about what constitutes a signal, an event, a track, a jet, an acceptable calibration and an interesting collision.

Those decisions may all have been technically reasonable.

But they prevent us from pretending that the final table is model-independent evidence.

Even the CMS Open Data documentation says that AOD is produced by piecing together raw subdetector information into coherent “physics objects,” and that additional knowledge is required to define what constitutes a good object. CERN Open Data Portal

So if we really wanted to revisit QCD structures rather than merely rerun existing analyses, the critical material would be much deeper:

ADC sample versus time and channel;;

detector position and orientation;;

electronics transfer function;;

gain and offset histories;;

trigger primitive inputs;;

trigger outputs;;

thresholds and prescales;;

zero-suppression rules;;

channels discarded before storage;;

buffer-overflow and dead-time records;;

beam bunch structure;;

magnet currents and field maps;;

temperatures, voltages and detector status;;

complete calibration runs;;

software and firmware versions;.

Then we could decide later what constitutes an object.

That reverses the normal process.

Instead of detector -> standard reconstruction -> accepted objects -> accepted questions;;

we would try for detector state + sensor outputs + complete transformations -> reconstructable evidence object -> many competing interpretations;.

That is deep enough to change things.

And there is an uncomfortable limitation

For many historical accelerator experiments, the deepest information simply does not exist anymore.

It was never stored.

The trigger rejected it.

Zero suppression removed it.

Electronics integrated or thresholded it.

Only selected events were written.

Sometimes only derived representations survived.

No amount of AI can reconstruct information that physically never reached persistent storage.

That fact should itself become part of the data record:

not measured;;

measured but rejected;;

measured then transformed;;

stored but inaccessible;;

stored and documented;;

stored but interpretation-dependent;.

Those categories are scientifically important.

This changes how I would approach the flux-tube question

I would not begin with “find a flux-tube observable.”

That would already inherit the existing worldview.

I would ask instead:

What is the deepest surviving multidimensional detector record associated with these experiments?;

Then: What transformations happened before that record existed?;

Then: Can we reconstruct continuous spatial, temporal, angular, energy and correlation structures without imposing quark/jet/string categories first?;

And only after that:

Do persistent tube-like, sheet-like, localized or connected soliton structures emerge under some representation?;

That is fundamentally different from searching for confirmation of a string model.  It permits the data to suggest a representation.

Lattice QCD is different again

Lattice configurations are potentially extremely useful for your purpose, but they are not experimental evidence.

They are stored numerical realizations of specified equations under specified discretizations and parameters.

That actually makes them attractive for another reason: we can potentially inspect much more of the complete state than with collider detector data.

A lattice configuration can be treated as

equations + parameters + boundary conditions + numerical state + derived quantities;;

rather than merely

paper + plot + conclusion;.

So I would use collider data and lattice calculations for different purposes:

collider detector records -> what nature caused instruments to record;;

lattice configurations -> what specified QCD equations generate computationally;.

Then we can compare the two without confusing them.

And I think this is where your broader criticism of the incremental structure is strongest. The research literature is organized around results, whereas what we need for systemic work is an archive of states, transformations, failures, omissions and provenance.

A paper says:

Here is the new result;.

A systemic knowledge object should instead say:

Here is everything that entered;;

here is everything discarded;;

here is every transformation;;

here are the exact states before and after each transformation;;

here are alternative representations;;

here is what cannot be recovered;;

here is what remains unexplained;.

That would let an AI or another human actually revisit the physics rather than merely inherit it.

And in this case I think the first practical research problem is not “find open high-energy physics data.”

It is:

Find the deepest surviving high-energy-physics sensor data, and map exactly how far each dataset has already been transformed away from the detector electronics and the physical event.

That is the inventory I would build first.

Richard wrote: Can you make a 2000x800 png that shows this conversation in a visual, complete and engaging way?

OpenAI GPT created: banner image
