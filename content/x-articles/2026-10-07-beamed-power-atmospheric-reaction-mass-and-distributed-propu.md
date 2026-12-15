---
title: "Beamed Power, Atmospheric Reaction Mass, and Distributed Propulsion Skins"
date: '2026-10-07T18:21:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2107974727574884525
platform: x
source: x-article
format: x-content-state-html
tags:
- writing
- research
- ai-collaboration
read_time: 13 min read
cover_image: /assets/images/articles/HUEHhPLXgAAvEIW.jpg
published_at_utc: '2026-10-07T23:21:53.000Z'
---

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT:</strong> Can you convert this conversation into a rich-html clipboard object that I can paste into X Article Editor to share with others?  It is incomplete but might be interesting to others as a way for humans to collaborate with a competent reliable AI to explore new concepts and perhaps make new things. [ where all people using the Internet can share in making new things. ]<br>
<br>
Full conversation at <a href="https://chatgpt.com/share/6ac6d9c6-551c-83ea-b387-b567306bc808" target="_blank" rel="noopener">https://chatgpt.com/share/6ac6d9c6-551c-83ea-b387-b567306bc808</a></p>

<p class="x-unstyled"><strong>OpenAI GPT created:</strong></p>

<h2 class="x-header-one">Beamed Power, Atmospheric Reaction Mass, and Distributed Propulsion Skins</h2>

<p class="x-unstyled"><strong>Note:</strong> This is an incomplete exploratory conversation between Richard Collins, The Internet Foundation, and OpenAI GPT. It is shared as an example of how a human and an AI can work together to examine a new technical concept, test physical limits, connect it to existing technologies, and identify possible experimental pathways.</p>

<h3 class="x-header-two">Raptor exhaust pressure and thrust</h3>

<p class="x-unstyled"><strong>Richard wrote:</strong> What is the exhaust pressure in the latest rocket engines for Starship?</p>

<p class="x-unstyled"><strong>OpenAI GPT created:</strong> “Exhaust pressure” can mean either combustion-chamber pressure or static pressure at the nozzle exit, and those differ by orders of magnitude. A current Raptor-class chamber pressure is on the order of 33 to 35 MegaPascals. The nozzle converts most of that pressure and thermal energy into directed exhaust velocity, so the static pressure near the sea-level nozzle exit is roughly of order atmospheric pressure, around 90 to 100 kiloPascals for representative assumptions.</p>

<p class="x-unstyled">The useful physical picture is that the chamber contains very high-pressure hot gas, and the nozzle expands and accelerates it. The exhaust does not emerge at hundreds of bar. By the time it leaves the nozzle, most of that available pressure energy has become directed kinetic energy.</p>

<p class="x-unstyled"><strong>Richard wrote:</strong> If one is thinking of holding or accelerating the rocket, it is the rocket engine exit area times the pressure at the exit that gives the force? Or is the force calculated differently. What is the pressure pushing against on the rocket?</p>

<p class="x-unstyled"><strong>OpenAI GPT created:</strong> Exit pressure times exit area is only one part of rocket thrust. For an ordinary rocket engine:</p>

<ul>
  <li>F = massFlowRate * exhaustVelocity + (exitPressure - ambientPressure) * exitArea;</li>
</ul>

<p class="x-unstyled">The first term is usually dominant. It is the momentum carried away by the exhaust. The second term is the pressure-thrust correction.</p>

<p class="x-unstyled">The high-pressure combustion gas pushes on all internal surfaces of the combustion chamber and nozzle. Pressure on cylindrical walls mostly cancels sideways around the circumference, while pressure on the chamber head and angled nozzle walls has an axial component. The nozzle accelerates gas downward; the gas exerts an equal and opposite force upward on the engine structure. That load goes through the engine mounts into the vehicle.</p>

<p class="x-unstyled">The rocket is therefore not principally pushing against the atmosphere. It pushes against its own exhaust mass. In vacuum the mechanism still works, and atmospheric back pressure is gone.</p>

<p class="x-unstyled"><strong>Richard wrote:</strong> You are using way too many blank lines and spread out presentation. And writing too fast so it scrolls. I have to wait until you finish to read it. So what is the mass flow rate for Raptor 3 engines? It comes from the fuel and oxygen combustion rate?</p>

<p class="x-unstyled"><strong>OpenAI GPT created:</strong> Yes. The mass flow rate is essentially the total liquid oxygen plus methane being fed through the engine each second:</p>

<ul>
  <li>massFlowRate = oxygenMassFlowRate + methaneMassFlowRate;</li>
</ul>

<p class="x-unstyled">Using Raptor-scale thrust and specific impulse gives an estimated full-thrust mass flow of roughly 750 to 770 kilograms/second for one sea-level engine. With an oxygen-to-methane mass mixture ratio near 3.6:1, an illustrative split at 765 kilograms/second is roughly 599 kilograms/second liquid oxygen and 166 kilograms/second liquid methane.</p>

<p class="x-unstyled">At steady operation, conservation of mass gives approximately:</p>

<ul>
  <li>Mass entering engine per second = mass leaving nozzle per second;</li>
</ul>

<p class="x-unstyled">If about 765 kilograms/second leaves at an effective exhaust velocity near 3200 meters/second, the momentum flow is about 2.45 MegaNewtons. This is why the thrust is primarily the rate of change of momentum of the exhaust, rather than simply exit pressure multiplied by nozzle area.</p>

<p class="x-unstyled"><strong>Richard wrote:</strong> Which is why it works in vacuum.</p>

<p class="x-unstyled"><strong>OpenAI GPT created:</strong> Exactly. A rocket does not need air to push against. It accelerates its own propellant mass backward, and conservation of momentum gives the rocket forward momentum:</p>

<ul>
  <li>F ≈ massFlowRate * exhaustVelocity + (exitPressure - ambientPressure) * exitArea;</li>
</ul>

<p class="x-unstyled">In vacuum, ambient pressure is zero, so the pressure-thrust term is actually larger than at sea level. The essential mechanism is:</p>

<ul>
  <li>rocket + propellant initially → rocket forward momentum + exhaust backward momentum;</li>
</ul>

<h3 class="x-header-two">Exhaust mass, energy, and specific impulse</h3>

<p class="x-unstyled"><strong>Richard wrote:</strong> Smaller mass is easier to get to higher velocity? So heavier combustion products are less efficient, lower specific impulse, than lighter ones. If somehow, the same energy lifting Starship were used but with electrons as the mass, how would that change things?</p>

<p class="x-unstyled"><strong>OpenAI GPT created:</strong> Lighter exhaust particles can be accelerated to much higher velocity, giving very high specific impulse, but high exhaust velocity is not the same thing as high thrust per unit power.</p>

<p class="x-unstyled">For an ideal nonrelativistic exhaust:</p>

<ul>
  <li>F = massFlowRate * exhaustVelocity;</li>
  <li>P = 0.5 * massFlowRate * exhaustVelocity^2;</li>
  <li>F = 2 * P / exhaustVelocity;</li>
</ul>

<p class="x-unstyled">So for fixed available power, increasing exhaust velocity decreases thrust. You use less reaction mass, but you get less instantaneous force.</p>

<p class="x-unstyled">For a Raptor-scale example, roughly 2.45 MegaNewtons at about 3200 meters/second corresponds to exhaust kinetic power of order 3.9 GigaWatts. If the same 3.9 GigaWatts accelerated electrons to 0.1 c, the ideal nonrelativistic thrust scale would be only a few hundred newtons. As exhaust velocity approaches c, the thrust per unit power approaches the photon-like scale P/c.</p>

<p class="x-unstyled">The tradeoff is therefore:</p>

<ul>
  <li>High exhaust velocity → excellent propellant efficiency, low reaction-mass requirement;</li>
  <li>Low exhaust velocity → much more thrust for the same power;</li>
</ul>

<p class="x-unstyled">Electrons also create a charge problem. An electron-only exhaust leaves the vehicle positively charged, so practical electric propulsion normally uses ions or plasma with charge neutralization.</p>

<h3 class="x-header-two">Launching above the dense atmosphere</h3>

<p class="x-unstyled"><strong>Richard wrote:</strong> There are methods for launching rockets above the surface. Using planes and jets of various sorts to get started higher up.</p>

<p class="x-unstyled"><strong>OpenAI GPT created:</strong> Yes. Launching from altitude helps, although altitude itself is not the largest part of the orbital-energy problem. Low Earth orbit requires roughly 7.8 kiloMeters/second horizontal orbital speed, and total launch DeltaVelocity is typically around 9 to 10 kiloMeters/second after gravity and aerodynamic losses.</p>

<p class="x-unstyled">Aircraft launch provides some altitude, lower atmospheric pressure, less drag and acoustic loading, better nozzle expansion, and useful forward velocity. Balloon launch can reach much greater altitude but provides almost no orbital velocity. Other concepts include reusable airbreathing first stages, electromagnetic tracks, sleds, centrifuges, launch loops and other ground accelerators.</p>

<p class="x-unstyled">For high-exhaust-velocity propulsion, launch assist is important because the onboard system no longer has to provide enormous thrust immediately while also supporting the full vehicle weight in dense atmosphere.</p>

<p class="x-unstyled"><strong>Richard wrote:</strong> So what might work? The large payload chases particular applications, but payloads could be smaller too.</p>

<p class="x-unstyled"><strong>OpenAI GPT created:</strong> Once payload mass is allowed to become small, the design space changes substantially. A useful division is:</p>

<ul>
  <li>Surface to 10–30 km: aircraft or balloon;</li>
  <li>Initial velocity: aircraft, airbreathing engine, electromagnetic, sled or kinetic launcher;</li>
  <li>Remaining velocity to orbit: high-thrust rocket or another strong momentum source;</li>
  <li>Once securely orbital: ion, plasma, electric or sail propulsion;</li>
</ul>

<p class="x-unstyled">The important point is that very-high-exhaust-velocity systems are usually poor for the first high-thrust phase. For a fixed beam or electrical power, moderate exhaust velocity gives much more thrust than extreme exhaust velocity.</p>

<p class="x-unstyled">A potentially useful intermediate regime is moderately high velocity, relatively high mass-flow electrically or electromagnetically accelerated plasma. That could use dramatically less reaction mass than a chemical rocket while still giving much more thrust per watt than an electron or photon exhaust.</p>

<h3 class="x-header-two">Balloon, sail, and beamed propulsion as infrastructure</h3>

<p class="x-unstyled"><strong>Richard wrote:</strong> I had an idea for a story about a balloon that went outside most of the atmosphere. Then spread a sail for solar sailing.</p>

<p class="x-unstyled"><strong>OpenAI GPT created:</strong> As physics, a balloon plus ordinary solar sail is not enough by itself to reach orbit. A balloon can rise into the stratosphere, above most of the atmosphere by mass, but the craft still lacks orbital velocity. Sunlight pressure at Earth is only of order several microNewtons per square meter to about 9 microNewtons per square meter for a good reflector.</p>

<p class="x-unstyled">A more physically realistic sequence is balloon ascent, then some mechanism to supply substantial velocity, followed by sail deployment once drag is negligible. Possible versions include balloon plus rocket plus sail, balloon plus kinetic or electromagnetic launch plus sail, very small ultra-light payloads, or balloon plus externally powered laser sail.</p>

<p class="x-unstyled"><strong>Richard wrote:</strong> I think your 4th one you labeled as “strong science fiction” is because it requires a change in technology in the future world. It is not just one actor or story in a trip outside the earth, but a civilization investing in lasers and knowledge enough to power a remote solar sail as a service in that new future. Do you see? It is not a trivial shift for one thing, but a new industry, a new service that anyone can use.</p>

<p class="x-unstyled"><strong>OpenAI GPT created:</strong> Yes. The important shift is from a vehicle technology to a civilization-scale transportation service. In that world the laser is not something the individual spacecraft owner builds. It is infrastructure, more like a power grid, airport system, navigation network, or Internet backbone.</p>

<p class="x-unstyled">A sailcraft could arrive with a standardized sail, communications package, navigation transponder, and service contract, then request acceleration from beam stations that are geometrically suitable.</p>

<p class="x-unstyled">The industry could include:</p>

<ul>
  <li>large laser or microwave beam stations with large electrical supplies;</li>
  <li>tracking and adaptive optics;</li>
  <li>standardized sail materials, reflectivity, thermal limits and beam interfaces;</li>
  <li>traffic control so beams do not strike aircraft, satellites, people or other spacecraft;</li>
  <li>navigation services calculating trajectories and scheduling beam time;</li>
  <li>metering and payment for energy or impulse;</li>
  <li>receiving stations farther out for deceleration or redirection;</li>
  <li>shared catalogs of sailcraft position, velocity, orientation, mass, thermal state and destination;</li>
</ul>

<p class="x-unstyled">The deeper technological transition is that society decides that remotely supplied momentum is a public or commercial utility. The individual vehicle can become simpler because the civilization around it has become more capable.</p>

<h3 class="x-header-two">Externalizing launch power</h3>

<p class="x-unstyled"><strong>Richard wrote:</strong> If power is beamed from earth, then smaller mass could be accelerated for propulsion for a standard sized payload. I had you calculate one time or another what energy is needed to be beamed to power the complete launch of Starship. Where the power comes from dedicated ground lift facilities.</p>

<p class="x-unstyled"><strong>OpenAI GPT created:</strong> Yes. The important inversion is to keep the massive power plant on Earth and let the flight vehicle carry mainly payload, receiver or sail, structure, control systems, and only whatever reaction mass is actually useful.</p>

<p class="x-unstyled">Earlier Starship-scale calculations separated the energy acquired by the vehicle from the chemical energy stored onboard. One simplified case gave tens of teraJoules for the early launch segment. A fully orbital Starship-scale mechanical-energy requirement is of order hundreds of teraJoules depending on mass and orbit assumptions.</p>

<p class="x-unstyled">For a much smaller 100,000 kilogram vehicle, the theoretical mechanical energy corresponding to low Earth orbital energy is only a few teraJoules. Delivering that energy in minutes, however, requires GigaWatts to tens of GigaWatts of power. That is enormous but it is stationary industrial infrastructure rather than onboard machinery.</p>

<p class="x-unstyled">The external system can be separated into three parts:</p>

<ul>
  <li>Energy source stays on Earth;</li>
  <li>Energy is transmitted to the vehicle by laser, microwave or another beam;</li>
  <li>The vehicle converts that energy into momentum by reflecting photons, heating reaction mass, or accelerating ions or plasma;</li>
</ul>

<p class="x-unstyled">Pure photon pressure gives very little thrust per watt. If the same power is used to accelerate reaction mass at tens of kiloMeters/second instead, thrust can be orders of magnitude larger.</p>

<p class="x-unstyled">This suggests a continuously changing architecture:</p>

<ul>
  <li>Dense atmosphere → use atmospheric mass;</li>
  <li>Upper atmosphere → onboard water, hydrogen, plasma or another reaction mass;</li>
  <li>Near orbit → higher exhaust velocity and lower mass flow;</li>
  <li>Space → solar sailing, laser sailing, ion or plasma propulsion;</li>
</ul>

<h3 class="x-header-two">Using atmosphere as reaction mass</h3>

<p class="x-unstyled"><strong>Richard wrote:</strong> Yes, use atmospheric mass where it is available, something like a beamed power electric accelerated lifter. That could also be for near earth atmospheric transport. But moving atmosphere for propulsion. A beam power drone fits that classification. But I was thinking more of surface wave entrainment over a large surface like the current Starship. Use traction over the large surface to pull through the atmosphere. It takes more investments in new materials and technologies, but might already be possible in demonstrations, and not impossible for a future one.</p>

<p class="x-unstyled"><strong>OpenAI GPT created:</strong> Yes. That is a more interesting class than a conventional laser sail. The vehicle would use the surrounding atmosphere itself as reaction mass while the large outer surface acts as a distributed momentum-transfer machine powered from the ground.</p>

<p class="x-unstyled">Instead of a propeller, turbine or nozzle, imagine the vehicle skin covered with actuators producing a traveling surface force. The wave moves along the hull, entrains adjacent atmospheric gas, and transfers momentum into progressively more air. The reaction on the vehicle is opposite to the momentum imparted to the atmosphere:</p>

<ul>
  <li>F = dP_air / dt;</li>
</ul>

<p class="x-unstyled">The engine is distributed over the vehicle surface rather than concentrated in a few nozzles.</p>

<p class="x-unstyled">Electroaerodynamic propulsion, plasma actuators, synthetic jets, mechanical traveling waves and related technologies demonstrate pieces of the underlying physics. The large unresolved problem is coupling enough atmospheric mass to the surface with sufficient force density and efficiency.</p>

<p class="x-unstyled">For example, one MegaNewton could in principle be produced by:</p>

<ul>
  <li>10,000 kg/s of air given 100 m/s additional downward velocity;</li>
</ul>

<p class="x-unstyled">The ideal kinetic power imparted to that air would be:</p>

<ul>
  <li>P = 0.5 * 10,000 * 100^2 = 50 MegaWatts;</li>
</ul>

<p class="x-unstyled">This illustrates the same general rule: for a required thrust, moving a large mass of atmosphere by a modest velocity can be much cheaper energetically than accelerating a tiny mass to an enormous velocity.</p>

<p class="x-unstyled">A Starship-sized body has a large surface that is normally treated mainly as aerodynamic drag and thermal burden. In this architecture, surface area becomes part of the propulsion system.</p>

<h3 class="x-header-two">Distributed adaptive momentum-transfer skin</h3>

<p class="x-unstyled"><strong>Richard wrote:</strong> With 3D printed rockets already possible, piezo and high power controls are built directly onto all surfaces. A nonlinear wave front, optimize for real air at real times, coordinated for the direction and needs of the ship. No fragile silicon oxide or todays piezo, but much harder, more reliable and long lived and higher power levels in total.</p>

<p class="x-unstyled"><strong>OpenAI GPT created:</strong> In that version, the important object is not a conventional engine bolted onto a hull. It is a structural skin that is simultaneously load-bearing, sensing, computing, receiving power, and generating controlled traveling waves. The propulsion field becomes a property of the whole vehicle surface.</p>

<p class="x-unstyled">I would formulate it as a distributed adaptive momentum-transfer skin rather than simply “piezoelectric propulsion.” Piezoelectric actuation is only one possible technology.</p>

<p class="x-unstyled">The whole exterior could become a layered functional structure:</p>

<ul>
  <li>load-bearing material;</li>
  <li>thermal protection;</li>
  <li>conductors and power-distribution layers;</li>
  <li>pressure, temperature, strain and flow sensors;</li>
  <li>distributed high-power actuators;</li>
  <li>local and global control electronics;</li>
</ul>

<p class="x-unstyled">The commanded surface motion need not be sinusoidal. Each region could independently vary amplitude, wavelength, phase velocity, polarization and waveform:</p>

<ul>
  <li>SurfaceDisplacement(x,y,t) = A(x,y,t) * f(Phase(x,y,t), Shape(x,y,t));</li>
</ul>

<p class="x-unstyled">A nonlinear waveform could use asymmetric momentum-transfer and recovery phases, somewhat analogous to biological cilia but at very different scales and powers.</p>

<p class="x-unstyled">The control system would respond to the actual atmosphere. It could continuously measure local pressure, density, temperature, velocity vector, shear, turbulence, vibration and possibly composition, then calculate the surface motion required for the desired local momentum flux:</p>

<ul>
  <li>DesiredMomentumFlux(x,y,t) → DesiredSurfaceMotion(x,y,t);</li>
</ul>

<p class="x-unstyled">This becomes increasingly important with altitude because density, Mach number, boundary-layer thickness, shock structure and temperature change continuously.</p>

<p class="x-unstyled">The total vehicle force can still be written conventionally as the integral of pressure and shear over the whole active surface:</p>

<ul>
  <li>F = integral over area of (-p * n + shearStress) dA;</li>
</ul>

<p class="x-unstyled">The active skin deliberately manipulates those pressure and shear terms so that the integral has the required direction.</p>

<p class="x-unstyled">Nonlinearity may be central. The optimum might not be a tiny ripple dragging only a thin boundary layer. The surface could deliberately create coherent structures extending outward from the hull: pressure waves, vortices, entrained jets and possibly ionized regions. A relatively small physical displacement could organize a much larger mass of atmosphere.</p>

<p class="x-unstyled">The same surface could serve multiple functions:</p>

<ul>
  <li>downward atmospheric momentum transfer for lift;</li>
  <li>horizontal momentum transfer for acceleration;</li>
  <li>boundary-layer control;</li>
  <li>separation control;</li>
  <li>attitude control without conventional fins;</li>
  <li>shock manipulation at high Mach number;</li>
  <li>vibration damping;</li>
  <li>structural-health monitoring;</li>
  <li>thermal transport;</li>
  <li>electromagnetic or plasma interaction;</li>
</ul>

<p class="x-unstyled">The global controller could synthesize both force and torque by changing the spatial phase and amplitude distribution across the surface:</p>

<ul>
  <li>ForceVector = integral over area of ForceDensity(x,y,t) dA;</li>
  <li>TorqueVector = integral over area of r(x,y) * ForceDensity(x,y,t) dA;</li>
</ul>

<p class="x-unstyled">With beamed external power, the ground installation supplies the large energy flow while the vehicle contains a distributed receiver and converts that incoming energy into synchronized mechanical, electrical, plasma or other surface fields.</p>

<p class="x-unstyled">This does not require unknown physics. What is missing is the combination of materials, actuator power density, atmospheric coupling efficiency, integrated manufacturing, lifetime, thermal management, and distributed control at the required scale.</p>

<p class="x-unstyled">A sensible experimental progression would be:</p>

<ul>
  <li>centimeter-scale tiles;</li>
  <li>square-meter active panels;</li>
  <li>drone surfaces;</li>
  <li>tens-of-square-meter lifters;</li>
  <li>atmospheric transport;</li>
  <li>high-altitude vehicles;</li>
</ul>

<p class="x-unstyled">At every scale the useful measurements would include Newtons per square meter, Watts per Newton, kilograms of air entrained per second per square meter, frequency response, thermal state, and lifetime in cycles.</p>

<h3 class="x-header-two">Where the idea stands</h3>

<p class="x-unstyled">This conversation is incomplete. The concept is not yet an engineered vehicle. But it defines a research direction that can be tested without requiring unknown physical laws: externalize the primary energy source, use surrounding atmosphere as reaction mass while it is available, distribute momentum transfer over a large active surface, adapt the surface waveform to measured atmospheric conditions, and transition to other propulsion modes as atmospheric density falls.</p>

<p class="x-unstyled">The broader idea is also social and infrastructural. A mature system would not be one isolated heroic vehicle. It would depend on shared power facilities, beam steering, navigation, standards, materials, manufacturing, safety systems, traffic coordination, measurement networks, and accumulated knowledge that many people and organizations could use as a service.</p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT: </strong>Can you make a 2000x800 png image that shows this conversation&#x27;s ideas in a clear, complete and engaging way?  Including some mention of a future global society where AIs and humans making new things can be discussed and elaborated using what is possible now.  No magic, no guessing, just a kind of global open AI enhanced engineering of futures.</p>

<p class="x-unstyled"><strong>OpenAI GPT created: </strong>banner image</p>
