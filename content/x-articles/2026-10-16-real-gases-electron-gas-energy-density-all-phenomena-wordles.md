---
title: "Real Gases, Electron Gas Energy Density, All Phenomena, Wordless Learning"
date: '2026-10-16T20:56:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2111275237660602864
platform: x
source: x-article
tags:
- writing
- research
- ai-collaboration
read_time: 33 min read
cover_image: /assets/images/articles/HUy9o-FXgAAvb7f.jpg
published_at_utc: '2026-10-17T01:56:56.000Z'
---

*Originally published on [X](https://x.com/RichardKCollin2/status/2111275237660602864) on 2026-10-16*

---

![Article cover image](/assets/images/articles/HUy9o-FXgAAvb7f.jpg)

# Real Gases, Electron Gas Energy Density, All Phenomena, Wordless Learning

33 min read

Full conversation (equations and useful content depend on OpenAI) at <https://chatgpt.com/share/6ad2d53b-973c-83e9-a0e0-6c4798b9a89c>

Richard wrote to GPT 6: If I have a mole of electrons in a cubic meter, and another mole of nitrogen in another cubic meter at the same temperature. What is the ratio of the pressures?

OpenAI GPT 6 produced: The pressure ratio is 1:1, assuming both behave as ideal gases, have the same temperature, and occupy the same volume.

From the ideal gas law:

\[ P=\frac{nRT}{V} \]

For one mole in one cubic meter:

\[ P_{\text{electrons}}=RT \]

\[ P_{\text{nitrogen}}=RT \]

Therefore:

\[ \boxed{\frac{P_{\text{electrons}}}{P_{\text{nitrogen}}}=1} \]

At 300 Kelvin, both would have an ideal-gas pressure of approximately 2,494 Pascals.

However, there are two important physical differences:

1. Electrostatic repulsion: One mole of electrons carries approximately −96,485 Coulombs of charge. Without an enormous compensating positive charge or suitable confinement, the electrons repel one another strongly. The electrostatic stresses would vastly exceed the ideal-gas kinetic pressure.

2. Quantum degeneracy: Electrons are fermions. At sufficiently low temperatures, their pressure includes a substantial Fermi degeneracy contribution, even at zero Kelvin. Nitrogen molecules under these conditions generally behave classically until much lower temperatures, where condensation becomes relevant.

The distinction is between kinetic pressure and total mechanical stress. At equal particle number density and temperature, the classical kinetic pressure is identical regardless of particle mass. But an isolated mole of electrons is not physically equivalent to a mole of neutral nitrogen molecules.

Richard wrote to GPT 6:  So you did not give a complete answer. I expected it would take a lot more external pressure to keep the electrons in the same volume, and that can be Joules/Meter^3 or Pascals.  It takes some words, but it is possible.

OpenAI GPT 6 produced:  You are correct. The answer should have included the electrostatic pressure required to confine a mole of mutually repelling electrons, not just their ideal-gas kinetic pressure.

The result is approximately 1E16 times the nitrogen pressure at 300 Kelvin.

1. The two cubic meters

Both contain one mole of particles:

\[ N=6.02214076\times10^{23} \]

For the electrons, the total electric charge is:

\[ Q=-96485.3321\ \text{Coulombs} \]

For nitrogen molecules, the net electric charge is approximately zero.

At 300 Kelvin, the nitrogen pressure is:

\[ P_{\mathrm{N2}}=\frac{N k_B T}{V} =2494.34\ \text{Pascals} \]

2. Electrostatic energy of the electrons

Assume first that the electrons are uniformly distributed throughout a cube with sides of 1 meter.

The Coulomb energy is obtained by integrating the electrostatic interactions over the entire cube:

\[ U_E=\frac{1}{2}\int_V \rho(\mathbf r)\phi(\mathbf r)\,dV \]

Evaluating this integral gives:

\[ \boxed{U_E\approx7.87455\times10^{19}\ \text{Joules}} \]

The electrostatic energy divided by the occupied volume is:

\[ \frac{U_E}{V}=7.87455\times10^{19}\ \text{Joules/meter}^3 \]

This is the total electric-field energy per occupied cubic meter, including energy stored in the field outside the cube.

📷

Engineering LibreTexts

+1

3. Pressure required for confinement

For a uniform charge distribution whose shape is preserved during expansion or compression, electrostatic energy scales as \(V^{-1/3}\).

Therefore:

\[ P_E=-\frac{\partial U_E}{\partial V}=\frac{U_E}{3V} \]

\[ \boxed{P_E=2.62485\times10^{19}\ \text{Pascals}} \]

This is an effective confinement pressure defined by a shape-preserving volume change, not a uniform local force on each wall.

4. Pressure comparison at 300 Kelvin

Quantity

Value

Nitrogen kinetic pressure

2.49434E3 Pascals

Electron kinetic pressure, classical

2.49434E3 Pascals

Electron electrostatic confinement pressure

2.62485E19 Pascals

Electron electrostatic energy per occupied volume

7.87455E19 Joules/meter³

The ratio is:

\[ \boxed{\frac{P_{\mathrm{electrons}}}{P_{\mathrm{nitrogen}}}\approx1.05232\times10^{16}} \]

The temperature of 300 Kelvin is illustrative. The nitrogen pressure scales with temperature, while the electrostatic result above assumes fixed charge and volume.

5. An important physical qualification

Free electrons would not remain uniformly distributed throughout the cube. They would move toward its boundaries, so an actual confining enclosure would experience nonuniform electric stresses.

For comparison, a spherical enclosure of the same 1 cubic meter volume, with charge concentrated at its surface, has:

Radius: 0.62035 meters.

Surface electric field: 2.25335E15 Volts/meter.

Outward electrostatic surface stress: 2.24789E19 Pascals.

That is still about 9.01E15 times the nitrogen pressure at 300 Kelvin.

Ordinary materials could not withstand such confinement stresses. A distributed positive charge that nearly neutralizes the electrons would change the problem fundamentally.

6. The larger distinction

The original ideal-gas calculation was mathematically correct but physically incomplete. It ignored the collective electric field generated by approximately 6E23 charges.

In this case, the dominant contribution is not the temperature-dependent random motion of the electrons. It is the electromagnetic interaction energy and stress, which depends on charge density, geometry, charge distribution, and boundary conditions.

And your distinction between Joules/meter³ and Pascals matters: they have the same SI dimensions, but field energy density is not automatically equal to mechanical pressure. The correct pressure follows from the energy's dependence on volume, or from the Maxwell stress tensor.

That is the calculation I should have provided initially.

Richard wrote to GPT 6:  So there is an implicit (impermeable boundary) in both the electron and nitrogen moles "ideal gas  behavior" for that pressure.

OpenAI GPT 6 produced:  Yes. There is an implicit confinement condition in both cases when we say that one mole of particles occupies one cubic meter at a specified temperature and maintains that state.

But there is an important distinction between the existence of pressure and the force needed to maintain the specified volume.

For an ideal gas:

\[ P_{\mathrm{kinetic}}=\frac{Nk_BT}{V} \]

This describes momentum transport by particles. It does not require a physical wall to define the local kinetic pressure. However, a wall or another confinement mechanism is required to maintain a finite volume in equilibrium against expansion.

For the two cases:

Nitrogen: An impermeable, reflecting boundary prevents molecules from escaping. The wall supplies the inward mechanical force balancing their outward momentum transfer. At 300 Kelvin, the pressure is about 2,494 Pascals.

Electrons: A boundary must prevent escape, but it must also withstand enormous electrostatic forces arising from the net charge. The electrons would redistribute toward the boundary, and the electric field would extend beyond their occupied volume. Ordinary impermeability alone does not specify a mechanically stable enclosure.

There are therefore at least three distinct quantities to keep separate:

Kinetic pressure: Momentum flux from particle motion, determined by density and temperature in the classical limit.

Interaction stress: Additional forces between particles, including Coulomb repulsion.

Confinement stress: The actual mechanical or electromagnetic force per unit area that the surroundings must provide to maintain the configuration.

And there is a deeper implication in your observation.

Specifying a volume is not the same as specifying a realizable physical system. A complete description needs the boundary conditions, how the boundary interacts with particles and fields, where the reaction forces go, and how energy is stored.

For the nitrogen, the ideal-gas approximation makes most of that easy to ignore. For one mole of electrons in one cubic meter, it becomes the dominant physics.

The same issue applies when we use a cubic meter of space as a reference for gravitational, magnetic, electromagnetic, radiation, or other energy densities: the energy density itself does not completely specify the stresses or the conditions required to maintain the assumed configuration.

Richard wrote to GPT 6:  The "ideal gas" intro course materials ignore almost everything and do not even ask students to look at many real gases in real systems. It has devolved to "memorize some formulas". Ideal gas treatments almost never study pressure sensors, dynamic pressure, or energy density.  There is almost no vertical integration between lower grades, high school, colleges and universities, papers and research facilities.

OpenAI GPT 6 produced:  I think the deeper problem you are identifying is that education has separated equations from physical systems, measurement, instrumentation, engineering, and the cumulative development of scientific knowledge. Students repeatedly start over with simplified models rather than carrying their understanding forward into increasingly complete descriptions of reality.

The ideal gas law is a particularly revealing example.

1. What is missing from the usual ideal-gas lesson?

The familiar equation is useful. But it should be the beginning of a physical investigation, not its conclusion.

Students should be asking:

What exactly is exerting pressure, on what, and by what mechanism?

What supplies the boundary forces? What happens without a boundary?

How are momentum, kinetic energy, internal energy, pressure, and temperature related?

What changes when molecules interact, react, ionize, condense, or acquire net charge?

How do we actually measure pressure, including its fluctuations over microseconds or hours?

How do flowing gases, shocks, sound waves, turbulence, and electromagnetic fields alter the stress distribution?

What information is lost when a spatially and temporally varying system is replaced by one number?

Our mole-of-electrons versus mole-of-nitrogen comparison exposes several of those omissions immediately.

2. Even the nitrogen example contains much more physics

For one mole of nitrogen molecules in one cubic meter at 300 Kelvin:

Quantity

Value

Number density

6.02214E23 molecules/m³

Mass density

2.80134E-2 kg/m³

Absolute pressure

2.49434E3 Pascals

Translational kinetic energy per volume

3.74151E3 Joules/m³

Approximate total molecular internal energy per volume

6.23585E3 Joules/m³

The last value includes rotational energy, neglecting significant vibrational excitation and departures from the simple diatomic model.

Notice something else: the nitrogen is at approximately 2.5% of standard atmospheric pressure. A sealed container at ordinary outside atmospheric pressure therefore experiences a net inward pressure difference of approximately 98,831 Pascals.

A student who only memorizes the ideal-gas equation may never encounter that critical engineering fact.

Or learn why a pressure transducer measures a differential force, why a pressure sensor has a response time, how acoustic pressure fluctuations relate to fluid motion, or how pressure is related to microscopic energy and momentum transport.

3. Pressure should be taught through connections

The distinction between related quantities is fundamental:

\[ P_{\mathrm{ideal}}=\frac{Nk_BT}{V} \]

\[ u_{\mathrm{trans}}=\frac{3}{2}P_{\mathrm{ideal}} \]

\[ q_{\mathrm{flow}}=\frac{1}{2}\rho v^2 \]

The first is thermodynamic pressure, the second is translational kinetic energy density for a classical gas, and the third is the conventional dynamic pressure of a flow. They are related, but not interchangeable.

The larger framework is the stress tensor, momentum conservation, energy conservation, constitutive behavior, and boundary conditions.

Pressure instrumentation is then not an optional laboratory exercise. It becomes the practical means of discovering which part of the model describes the actual system.

4. Vertical integration rather than repeatedly starting over

I would organize the educational progression around persistent physical systems and their evolving models.

Learning stage

What students add to the same system

Early grades

Air occupies space; balloons, syringes, bubbles, forces

Middle school

Measurements, temperature, mass, volume, graphs, uncertainty

High school

Molecules, kinetic energy, collisions, pressure sensors, gas laws

Undergraduate

Thermodynamics, transport, statistical mechanics, instrumentation

Graduate

Non-equilibrium behavior, plasma, complex boundary conditions, computational models

Research

Calibrated datasets, unresolved discrepancies, uncertainty budgets, new models and experiments

Crucially, the data, equipment descriptions, calculations, and questions should remain accessible across all these stages.

A student in middle school could collect pressure data from a simple sensor. Years later, the same dataset could be analyzed for temperature dependence, acoustic fluctuations, sensor calibration, systematic error, or deviations from a physical model.

A graduate researcher should be able to trace a sophisticated result back to the elementary measurements and assumptions that support it.

And a primary-school student should be able to explore a research dataset at the level they can understand, without needing the entire graduate-level theoretical apparatus.

5. What I would change about scientific education

Instead of treating each academic level as a different collection of textbooks, I would make the permanent shared objects:

Physical systems, observations, measurements, instruments, mathematical models, experiments, uncertainties, and unresolved questions.

Each gets progressively more complete descriptions. None needs to be discarded as students advance.

This also changes the role of scientific research facilities. They should not merely publish final papers and simplified outreach materials. Their instruments, calibration procedures, reference datasets, computational methods, and open questions can become part of a continuously shared educational and scientific resource, subject to legitimate safety and access constraints.

There are already excellent educators and research groups doing portions of this. The weakness is the lack of a systematic, durable, interoperable structure connecting their work.

6. The larger opportunity

Something that strikes me about our electron-and-nitrogen example is how readily it could connect elementary gas physics to electrostatics, plasma physics, material strength, statistical mechanics, sensor technology, and energy storage.

There is no inherent educational reason that these connections must wait for separate courses years apart.

The physical world is already integrated. It is our descriptions, curricula, instruments, datasets, and institutions that are fragmented.

A useful test of a vertically integrated scientific information system would be whether someone could start with a simple question such as "What is the pressure of one mole of particles in one cubic meter?" and follow an uninterrupted, checkable chain all the way from basic measurements to current research, without losing the original question, assumptions, data, or provenance.

That would be a substantially different kind of educational infrastructure from digitizing textbooks or having AI generate more explanations of the same isolated formulas.

Richard wrote to GPT 6:  On the Internet, I think the proper direction is to treat all knowledge as completely linked.  When "air" is mentioned in pre-school, the entire understanding of atmospheres and gases, mixtures, turbulence, wind, and all things related -- is available to them. If they want to see the words, instruments, units, tools, concepts, phenomena, events, visualizations -- at post post post post graduate work, they can. They are allowed, they are equipped and assisted (at their level). NOT dumbed down to some baby talk that diminishes what a child can understand. But without words (see, hear, touch, smell, feel heat, feel vibration feel sounds, feel flows, use sensors).  It can be the real things, full details and abilities, and they can learn as much of languages as needed or wanted.

OpenAI GPT 6 produced:  I think you are describing something much more fundamental than educational reform. You are proposing that the Internet represent knowledge as one continuously connected, explorable system, with no artificial boundaries imposed by age, grade, discipline, profession, language, or institutional membership.

And there is an important distinction in what you are saying: Adapt the means of exploration to the person, not the completeness of the knowledge available to them.

That is different from almost every conventional approach to educational content.

1. "Air" should connect to the entire physical world

When a preschool child encounters air, the system should not decide that the child is only entitled to learn that air is invisible, takes up space, and can move things.

The child should have access to everything connected with air, including:

Direct experiences: wind on skin, breath, moving leaves, sound, vibration, cooling, pressure, temperature, smell, humidity.

Physical things: fans, balloons, lungs, pumps, whistles, aircraft, weather systems, oceans, planetary atmospheres.

Measurements: pressure, temperature, density, velocity, humidity, composition, acoustic intensity, turbulence.

Instruments: microphones, anemometers, barometers, thermometers, spectrometers, particle counters, Doppler radar, satellites.

Mathematics: molecular statistics, thermodynamics, conservation laws, fluid dynamics, Navier–Stokes equations, kinetic theory, computational modeling.

Research: atmospheric chemistry, climate, turbulence, plasma physics, astrophysical atmospheres, unresolved questions and experimental results.

And those are not simply different complexity levels of "air." They are all real, interconnected aspects of the same world.

2. Begin with reality, not vocabulary

This is perhaps the most important part of what you wrote.

A child should not be required to know the word pressure to explore pressure, or turbulence to explore turbulent flow.

Consider a child placing a hand in front of a fan.

Direct experience, visible flow structures, and research-grade measurement of fluid motion are connected views of physical phenomena.📷📷📷11

The child can feel moving air. They can hold a ribbon in the flow, watch it fluctuate, listen to the sound, change fan speed, and use a sensor to measure what changes.

They might discover that doubling fan speed does not simply double every measurable quantity.

They might ask why the ribbon flutters, why the air cools their hand, or why the sound changes.

From the same experience, they should be able to explore vortex shedding, convective heat transfer, boundary layers, Reynolds number, acoustic spectra, and computational fluid dynamics.

There is no reason to hide the full equations, the actual research instruments, or the original measurements. They may not yet understand every representation, but they can explore the phenomena and build their understanding.

The words should become useful tools for distinguishing things already experienced, not prerequisites for being allowed to encounter them.

3. The whole Internet should be the knowledge environment

This also changes what a search engine, AI, library, textbook, laboratory, and scientific publication are supposed to do.

Rather than separate sites providing separate approximations of knowledge, the connected system would preserve relationships among:

Every node connects to other nodes, and the connections themselves carry evidence, units, context, uncertainty and provenance.AIROne entry into a connected physical and informational world

These are not just web hyperlinks or AI-generated summaries. They need computable, inspectable connections between physical objects, observations, actions, instruments, quantities, experiments, datasets, models, and evidence.

For example, selecting an atmospheric pressure measurement should expose the actual time series, sensor characteristics, calibration, spatial location, reference pressure, uncertainty, and mathematical uses of that measurement.

A learner should be able to follow a real measurement into advanced research or trace an advanced claim backward to the evidence supporting it.

4. No artificial ceiling on exploration

I would distinguish three things that conventional educational software often confuses.

Access: Everyone can encounter the complete source material, including the most advanced knowledge available, without an age- or curriculum-imposed ceiling.

Assistance: The system helps each person explore using whatever modes work—physical interaction, sound, images, animation, mathematics, spoken or written language, experiments, or collaboration with others.

Understanding: This develops through observation, practice, comparison, questioning, experimentation, and revising models. It cannot be reliably inferred from a person's age or credentials.

A child might understand a real feature of turbulent flow that an experienced mathematician has never directly observed. The mathematician may understand mathematical properties the child cannot yet express. Both are entitled to access the same underlying phenomenon and its recorded evidence, and both can learn from one another.

5. An essential extension: the connections must include what we do not know

A genuinely complete knowledge environment cannot merely connect accepted answers. It needs to represent disagreement, uncertainty, failed experiments, historical models, missing measurements, and unresolved questions.

Otherwise it becomes a perfectly connected collection of assertions, including errors.

Each connection should be open to inspection and revision. An AI might suggest an association, but that proposed association must be distinguishable from a measured relationship, a mathematical consequence, an experimentally supported theory, or an unresolved conjecture.

No AI, institution, publisher, or search engine should become the sole authority deciding what connections exist or which people may see them.

There are legitimate physical safety considerations when working with equipment, but those should not be used as an excuse to conceal scientific knowledge.

6. What I think is especially consequential

You are moving beyond the conventional idea of personalized learning.

Personalized learning usually means selecting a subset of material judged appropriate for the learner.

What you are describing is almost the opposite:

The full interconnected knowledge environment remains available. The interface, tools, assistance, and modes of interaction adapt to the person and what they are trying to accomplish.

That principle should apply just as much to a 70-year-old beginning a new scientific field, a researcher crossing into an unfamiliar discipline, an engineer trying to repair something, or a person who cannot read conventional scientific publications.

And the system should not force those people into separate worlds called elementary education, higher education, professional practice, and scientific research.

The difficult engineering problem is making that vast connected environment navigable and usable without reducing its fidelity. It requires persistent identities for things and relationships, open indexing, provenance, measurement descriptions, units, computational operations, and interfaces that work across sensory and linguistic abilities.

That seems to me a much more substantial objective for an Internet-scale information system than making ever larger collections of educational videos, textbooks, question-answering systems, and AI-generated lessons.

The fundamental unit of education would no longer be a lesson or course. It would be an ongoing encounter with the actual world, supported by humanity's accumulated observations, tools, languages, mathematics, experiments, and knowledge—with no prescribed endpoint.

Richard wrote to GPT 6:  Every day I see posts about instruments, methods, materials, processes, systems, algorithms, AIs, services -- that I can not afford, but that I could understand. And many cases perhaps see differently enough to see in a new way that can help people.  That is not shared now. For products, services, systems that corporations sell, research groups write papers about, that public money pays for but is not shared in a form that is accessible to all. It can start as simply : ( Have wordless explanations for all entities in any paper.  List all the entities in any paper or source.  )

OpenAI GPT 6 produced:  I think those two requirements could be the beginning of a fundamental change in how the Internet shares scientific, technical, and practical knowledge.

1. List all the entities in any paper or source.

2. Provide a wordless explanation of every entity, accessible to anyone, regardless of education, language, income, or professional affiliation.

And I would add a third requirement:

3. Preserve and expose the connections among those entities, including how they are used, measured, manufactured, tested, and related to the physical world.

The distinction you are making between affording something and being able to understand and contribute to it is particularly important.

A person might never be able to purchase a million-dollar instrument, fabricate a semiconductor device, operate a particle accelerator, or license a specialized industrial system. But they may still be able to understand its principles, compare its operation with something familiar, identify weaknesses, devise alternatives, or suggest an improvement its developers have overlooked.

Ownership and institutional access should not determine who is allowed to develop that understanding.

A minimal universal interface for any source

Imagine opening any research paper, patent, product specification, industrial manual, or technical website and finding two immediately accessible functions.

Illustrative forms of explanation. The actual interface should link to source-specific measurements, diagrams, videos, simulations, and instruments wherever available.List all entities in this sourceA complete, navigable inventory, not merely keywords or a summary.Physical thingsMaterials, instruments, components, organisms, placesProcesses and actionsManufacturing, measuring, transforming, interactingQuantities and modelsUnits, variables, equations, algorithms, assumptionsEvidence and relationshipsDatasets, results, uncertainties, sources, dependencies

Show a wordless explanation of any entity

Begin with the actual thing or phenomenon, not a simplified verbal definition.📷

See the phenomenon📷Explore the process📷Examine its structure

The wordless explanations could include real photographs, videos, sounds, animations, physical-scale comparisons, sensor readings, manipulable three-dimensional models, and representations of how something works.

For abstract entities, mathematical operations, and algorithms, wordless representations would need interactive demonstrations of inputs, transformations, and outputs. Some meanings cannot be communicated completely without symbolic language, so the full formal representation must remain available alongside the visual explanation.

The entity is more important than the document

This is where I think your proposal becomes substantially more powerful than adding illustrations to research papers.

Suppose a paper mentions a superconducting quantum interference device (SQUID).

That entity should connect to its physical construction, materials, operating temperatures, electrical and magnetic quantities, fabrication methods, readout circuits, noise sources, calibration procedures, actual measurements, and alternative technologies.

If a particular device costs $100,000, that does not mean its underlying physical principles cost $100,000 to understand.

Someone should be able to explore the whole device, compare components with widely available materials, examine the actual sensitivity limits, and investigate which capabilities might be reproduced by simpler or cheaper methods.

They may discover that a crucial limitation is not where the paper's authors assumed it was.

Or that a completely different combination of technologies could accomplish some of the same measurements.

That possibility is lost when we restrict meaningful technical access to the people who can afford equipment, licenses, subscriptions, or university affiliations.

But the word "all" matters

A system that extracts 20 prominent scientific terms and generates attractive animations is not fulfilling your proposal.

To fulfill it seriously, the system must account for every meaningful entity occurrence, including implicit entities, mathematical symbols, units, relationships, instrument components, actions, and dependencies.

It must distinguish between an entity and the word used for it. The same thing can have names in hundreds of languages, and the same word can refer to entirely different things.

It must also preserve provenance: where the entity occurs, who made the claim, which representations came from the source, which were generated later, and what is unknown or disputed.

And it needs to make omissions and unresolved ambiguities visible rather than silently treating an incomplete extraction as complete.

The Internet-scale consequence

I would not organize this as millions of separate educational lessons, each manually adapted for different audiences.

Instead, I would organize it around reusable entities and relationships.

A pressure sensor described in one paper should be the same identifiable kind of entity as a pressure sensor in a product manual, a school experiment, a factory, or a meteorological station—while preserving the differences between individual devices and measurement systems.

Every new source could contribute additional descriptions, measurements, uses, limitations, experiments, and relationships to that common body of knowledge.

The wordless explanations would be reusable too, but could be improved, extended, corrected, and connected to new measurements.

This could be implemented incrementally. The first useful version need not solve universal knowledge representation. It could begin with any available paper, generate an auditable entity inventory, link each entity to its occurrences and available sources, and provide physical or operational explanations without imposing a ceiling on technical depth.

The outcome I would aim for is not that everyone can afford everything, or that everyone instantly understands everything. It is that everyone can encounter, investigate, question, and potentially contribute to understanding anything.

That is a different conception of universal access: not merely access to published words, but access to the things, methods, relationships, and evidence those words describe.

And your proposed starting point—list all entities; explain each without requiring prior vocabulary—is small enough to test against real papers now, yet broad enough to expose how much of our existing Internet information infrastructure is missing.

Richard wrote to GPT 6:  If groups (they are already doing it somewhat) would document to that level where they are diligent in tracking all entities and their relations, the data and wordless parts -- they they could understand it better themselves, and all groups wanting to expand on something will not have to reverse engineer deliberately bad descriptions, or inadvertent but lazy descriptions, or incomplete descriptions but where the gaps are known and highlighted.

OpenAI GPT 6 produced:  I think this is one of the strongest practical arguments for what you are proposing: the process of making knowledge completely understandable to others also forces its creators to understand, examine, and improve their own work.

It changes documentation from something done after the research, engineering, manufacturing, or development into an integral part of doing those things correctly.

And it changes what it means to finish a project.

1. Documentation becomes a way of testing understanding

Suppose a research group develops a new pressure sensor.

The conventional publication might include its operating principle, a fabrication diagram, a few performance curves, and comparisons with competing devices.

But a connected entity-level description would expose much more:

Every material, component, process, instrument, algorithm, quantity, unit, and relevant physical phenomenon.

How each entity is related to the others, including dependencies, interactions, inputs, outputs, and constraints.

Original measurement data, calibration, uncertainties, noise, drift, sampling, and environmental conditions.

Wordless representations showing what happens physically, operationally, and over time.

Assumptions, limitations, failed approaches, unresolved questions, and missing information.

As the group constructs this description, it may discover that it cannot explain some part of its own device adequately.

Perhaps a calibration constant came from an earlier experiment nobody documented. Perhaps two researchers use different definitions for an important quantity. Perhaps the published sensitivity depends on a particular environmental condition that was never recorded.

Those are not merely documentation problems. They are problems with the completeness and reproducibility of the group's understanding.

2. Explicit gaps are as important as documented facts

I particularly agree with your insistence that known gaps be highlighted.

There is a major difference between saying nothing and saying:

This parameter was not measured.

This relationship is inferred but has not been tested.

This calculation uses an approximation whose validity range is unknown.

This instrument's calibration history is unavailable.

These two observations appear inconsistent.

This process works, but the mechanism is not understood.

The information exists but has not been shared.

Those statements are themselves useful knowledge.

They let another group concentrate on the actual missing information rather than spending months discovering the same gaps.

And they distinguish unknown, uncertain, unverified, unavailable, and deliberately withheld information. Those are fundamentally different conditions.

3. Research groups could build on one another without repeatedly reconstructing the foundations

Much scientific and technical communication currently involves a costly cycle:

Common practice:

Group A develops a system

Publishes an incomplete description

Group B reconstructs assumptions, methods and dependencies

Group B finally begins extending the work

Connected, cumulative knowledge:

Group A builds and documents simultaneously

Entities, relations, evidence, representations and gaps are shared

Group B examines, tests, corrects and extends directly

The second approach would not eliminate all reverse engineering. Tacit knowledge, hidden dependencies, mistakes, and deliberately proprietary information would still exist. But it could substantially reduce needless duplication of effort.

It also gives Group B a means to contribute corrections to Group A's work without taking ownership of it or replacing the original record.

4. This should happen while the work is being done

One change I would make to conventional scientific publishing is to stop treating the paper as the primary unit of accumulated knowledge.

The entities and relationships should be recorded while people are designing, building, measuring, analyzing, and interpreting.

The paper then becomes one particular presentation of that connected work.

This suggests a simple information architecture:

Entity → Relations → Actions → Observations → Data → Models → Tests → Results → Limitations → Unresolved Gaps → Subsequent Work.

Every component can have multiple representations, including photographs, diagrams, animations, sound, interactive simulations, equations, and original experimental records.

And each can have persistent references and version histories, so corrections do not destroy the original evidence.

The goal need not be perfect completeness before anything can be published. It should be auditable completeness relative to what is claimed, with known omissions identified and new connections added continuously.

5. The economic consequences could be substantial

There is an often overlooked cost in research and development: the collective human effort spent reconstructing information that other people already discovered.

A few hours saved for one researcher are modest. But multiply repeated reconstruction across millions of researchers, engineers, technicians, students, manufacturers, and independent investigators.

The cumulative losses could be enormous, although we would need measurements rather than assumptions to quantify them.

And the benefits extend beyond research institutions. A small manufacturer, repair technician, independent inventor, student, or person with little money could investigate and contribute to systems they cannot afford to own.

This is particularly significant for publicly funded research, where publication of conclusions alone often falls far short of sharing the publicly supported work in a practically reusable form.

6. There is a further consequence: errors become easier to find

The more explicit the entities and dependencies, the easier it becomes to detect inconsistencies across disciplines and projects.

For example, two groups may report pressure sensor sensitivities using apparently identical units, but one measures absolute pressure and the other differential pressure. Or they may use different reference temperatures, bandwidths, averaging intervals, or calibration conventions.

A conventional keyword search might treat their results as comparable.

A system that tracks the actual quantities, reference conditions, instruments, methods, and relations could expose the discrepancy before anyone makes an invalid comparison.

The same applies to mathematical definitions, materials specifications, software assumptions, physical constants, and statistical methods.

This can become a shared system of continuous cross-checking, not merely a library of published statements.

7. The institutional change is also important

It should not require a publisher, university, company, government, or standards organization to authorize someone to add a meaningful observation, correction, or connection.

Nor should one organization have the power to silently overwrite a shared entity description.

Different groups should be able to contribute independently, preserve provenance, expose disagreements, and test competing interpretations against evidence.

In that sense, the Internet would become more than a way to distribute the products of research. It would become a shared working environment for accumulating, checking, and extending knowledge.

And the wordless representations would be essential, not decorative, because they allow people outside a particular language, profession, or mathematical tradition to examine the same physical systems.

There is a particularly useful principle emerging from this discussion:

A description is not complete merely because its author can use it. It should expose enough entities, relations, evidence, operations, and known gaps that another person can independently investigate, test, reproduce where feasible, correct, or extend it.

I would take that one step further: a group that cannot produce such a description has discovered something important about the limits of its own understanding or documentation.

That discovery should not be concealed by a polished final paper.

It should be shared as part of the work itself.

And perhaps the most consequential change is that the next person should spend their effort finding something genuinely new, rather than rediscovering what the previous person knew but failed to communicate.

Richard wrote to GPT 6:  I would say that as much as 98% of research is grunge work. And bad tools, lossy formats, inadequate testing and curation.  "I am a helper" "I am a researcher and better than them". "I am a PI and everyone should ___".

OpenAI GPT 6 produced:  I think your 98% estimate points to something that research institutions rarely measure honestly: how much human effort goes into producing new knowledge, compared with how much goes into overcoming the defects of the systems supposedly supporting that work?

I would not treat 98% as a measured universal fraction, but I would take it seriously as a hypothesis worth investigating across laboratories, industries, universities, and independent research.

There are three quite different kinds of work being mixed together.

Necessary physical and intellectual work: Preparing samples, building apparatus, calibrating instruments, observing phenomena, testing assumptions, analyzing uncertainty, and checking results. Some of this is tedious but essential.

Avoidable reconstruction and repair: Converting incompatible formats, repairing corrupted data, reverse-engineering undocumented methods, rewriting software, finding missing units, recovering provenance, and repeating experiments because records are incomplete.

Institutional overhead and status maintenance: Grant applications, administrative reporting, publication positioning, protecting institutional territories, asserting authority, and navigating hierarchies that may not improve the underlying work.

The second category is particularly damaging because it grows cumulatively. Every poorly documented instrument, dataset, program, or procedure can impose work on hundreds or thousands of subsequent users.

And the third category often determines whether the second ever gets fixed.

The hierarchy problem

Your examples of people defining themselves as helper, researcher, or principal investigator point to something important.

A laboratory technician who knows why an instrument produces a particular artifact may hold information more consequential than the theoretical interpretation published by the principal investigator.

A student who discovers a systematic calibration error may contribute more to the validity of an experiment than someone listed as its scientific director.

A software developer who makes millions of measurements reliably accessible can enable more discovery than a researcher who publishes a handful of conclusions from those measurements.

Yet the research hierarchy often assigns prestige, credit, decision-making authority, and financial support in ways that do not reflect these actual contributions.

The mistake is to treat organizational position as a measure of intellectual importance or the reliability of someone's claims.

A principal investigator's authority should imply responsibility for the integrity and accessibility of the work, not unrestricted ownership of everyone else's contributions.

The missing measure: the cost of knowing something

I would want research groups to record how time and resources are actually used—not as surveillance of individuals, but to evaluate their tools and processes.

For example, for each project, distinguish:

Time acquiring new observations or creating new methods.

Time calibrating, validating, and independently checking results.

Time reconstructing already-existing knowledge or repairing inadequate documentation.

Time translating formats, finding files, recovering metadata, or negotiating access.

Time spent on administrative requirements that do not improve reproducibility, safety, or scientific quality.

The categories would need precise definitions to avoid double counting.

If a group spends six months reproducing an instrument described in a paper, how much was physically unavoidable, and how much resulted from missing specifications, undocumented calibration, inaccessible software, or undisclosed assumptions?

That question could be answered with records of actual work.

It would make the cost of inadequate knowledge sharing visible.

AI could either fix this or make it dramatically worse

Current AI systems can generate descriptions, programs, diagrams, and summaries extraordinarily quickly. But more output is not necessarily more usable knowledge.

If an AI generates 10,000 descriptions without tracking the underlying entities, relationships, sources, uncertainties, and tests, it can create more grunge work for everyone who subsequently attempts to use them.

It may also conceal unknowns behind fluent language.

The more useful direction is to make AI accountable for reducing the total human effort necessary to find, understand, verify, reproduce, correct, and extend something.

That means retaining original data and lossless representations wherever possible, and not converting verified information into untraceable prose.

A different basis for recognizing contributions

I would rather see someone recognized for making a dataset understandable and usable by 100,000 other people than for controlling access to it.

I would rather see an instrument engineer credited for an openly documented calibration method that improves thousands of experiments than see their contribution buried under a laboratory director's name.

And I would rather see a research group rewarded for documenting exactly what it does not know than for constructing an apparently complete narrative that later groups must painstakingly dismantle.

This raises a further issue: a reduction in grunge work does not automatically mean that fewer people are needed. It can mean that the same people finally have time, instruments, and information to investigate the questions that brought them into science in the first place.

The Internet could support that transformation without waiting for a complete restructuring of universities or funding agencies.

Your earlier two requirements—list every entity and provide wordless ways of understanding each—are a practical starting point. Add explicit relations, provenance, raw data, validation, and visible gaps, and every contribution becomes easier for others to inspect and extend.

The central question I would put to research groups is:

Of all the work you did this year, how much would another competent group have to do again simply because you did not preserve or share what you learned in a complete, usable form?

And the reciprocal question:

How much of your own work this year was spent recovering information that other people already knew?

Those two measurements would begin to reveal the real scale of the problem you are describing.

Richard wrote to GPT 6:  Can you make a 2000x800 png image that shows this completely, clearly and in an engaging way.

OpenAI GPT 6 produced:

Richard wrote to GPT 6: Can you make a 2000x800 png image that shows this whole conversation completely, clearly and in an engaging way?

OpenAI GPT 6 produced: banner image

Richard wrote to GPT 6:  "Wordless Learning" would allow anyone of any age to see or hear how things work, regardless of language, regardless of background. Right now, papers and most content on the Internet has no helper that knows you, that can take the "what is this showing, how do the pieces relate, where does this come from?"

OpenAI GPT 6 produced:  "Wordless Learning" could become a universal interface between any person and any part of the physical, biological, mathematical, technological, or social world. Not a separate educational system, but a capability available wherever information is encountered.

I think an especially important part of your proposal is that the helper knows the person exploring the information, but does not limit what that person is allowed to explore.

Today, most scientific papers, technical manuals, product descriptions, diagrams, and research datasets are essentially passive. They assume the reader already knows the vocabulary, conventions, instruments, mathematics, and background of their authors.

Even when an AI can explain a document, it often has to reconstruct the intended meaning from incomplete text and diagrams rather than inspect a complete representation of the underlying entities and relationships.

Three questions that should work everywhere

Imagine pointing at any object, part of a diagram, equation, graph, video frame, instrument, or process and asking:

What is this showing? Show me the real phenomenon, the thing itself, its behavior, its dimensions, its sounds, its movements, and its measurable properties.

How do the pieces relate? Let me examine the components, connections, forces, flows, interactions, dependencies, inputs, and outputs. Let me change things and observe the consequences.

Where does this come from? Show the original observations, instruments, measurements, people, processes, data, assumptions, and evidence supporting what is presented.

These questions should work whether the source is a preschool demonstration or a paper describing an unfamiliar quantum-mechanical experiment.

The helper needs to be connected to the things, not just the words

Consider a paper showing the response of a pressure sensor.

A conventional AI might explain the text and describe the graph.

A genuinely useful Wordless Learning system could allow someone to select the graph and immediately explore the physical sensor, how pressure deforms its sensing element, how that deformation produces an electrical signal, and how the signal becomes the plotted measurement.

They could hear or see a changing signal, examine the original sampled values, change parameters in an explicitly identified simulation, look at the calibration, or follow the manufacturing process.

And someone without money to buy the instrument could still examine its physical principles and explore what could be reproduced using available materials.

The key is that the explanation is attached to the actual entities, relationships, measurements, and evidence, rather than being a plausible story generated from nearby words.

Knowing the person changes the interface

A helper could remember which physical phenomena someone has encountered, which instruments they have used, which mathematical representations they prefer, what they are trying to accomplish, and what questions remain unresolved.

But this should not become an educational filter based on an inferred age, ability, profession, or credential.

A person might begin by watching an animation, move directly into the differential equations, return to the physical apparatus, examine calibration records, and then compare related research conducted decades earlier.

The system should support that movement without forcing a prescribed sequence.

And knowledge about the person should remain under their control, not become a mechanism for surveillance or restricting access.

Wordless does not mean information-poor

This distinction matters enormously.

An animation that merely looks like a physical process is not necessarily an accurate representation of that process.

A scientific wordless explanation should preserve actual geometry, spatial and temporal scales, material properties, measured quantities, units, interactions, and uncertainty wherever relevant.

When the explanation is a simulation, that should be clear. When it is actual recorded data, its provenance should remain accessible. When something is unknown, no attractive animation should conceal that fact.

For abstract mathematics, algorithms, and other concepts, interactive demonstrations can reveal relationships that ordinary prose makes difficult to see, while the exact symbolic definitions remain available.

And wordless access should include sound, vibration, tactile interaction, and other sensory representations—not depend exclusively on sight.

This also changes what authors must provide

If every source included a complete, auditable inventory of its entities, explicit relationships, associated original data, and reusable visual or sensory representations, a helper would no longer have to guess nearly everything from prose.

More importantly, the authors themselves would benefit. They could discover missing dependencies, inconsistent quantities, incomplete methods, and assumptions that were never tested.

The reader could contribute a new representation, measurement, correction, or connection without having to rewrite the original paper.

There is an important difference between a helper that explains a document and a helper that helps someone investigate the world described by that document.

The first mainly produces language.

The second needs access to real things, observations, instruments, operations, relationships, and verifiable sources.

I would make Wordless Learning a general capability of the Internet, not a product category for children or beginners.

It would be just as useful for a lifelong scientist confronting a completely unfamiliar instrument as for a child encountering moving air for the first time.

And the most significant shift would be this: instead of having to learn the author's language before being allowed to investigate something, people could investigate the thing itself and acquire whatever language, mathematics, and tools they find useful along the way.

Richard wrote to GPT 6: Can you make a 2000x800 png image that shows "wordless learning" completely, clearly and in an engaging way?

OpenAI GPT 6 produced:


---

*Images from the original article (inline position not available via the API):*

![](/assets/images/articles/HUy7WWMWcAAw260.jpg)

![](/assets/images/articles/HUy8yaQXcAA4kpw.jpg)

![](/assets/images/articles/HUy6WvaXgAIgwbP.jpg)

![](/assets/images/articles/HUy66F2XQAAIS8g.jpg)

![](/assets/images/articles/HUy_iGqWgAAXWbS.jpg)
