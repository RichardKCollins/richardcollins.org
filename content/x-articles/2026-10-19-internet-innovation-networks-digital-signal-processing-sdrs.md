---
title: "Internet Innovation Networks - Digital Signal Processing, SDRs. AI and such"
date: '2026-10-19T06:40:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2112146912753131755
platform: x
source: x-article
format: x-content-state-html
tags:
- writing
- research
- ai-collaboration
read_time: 16 min read
cover_image: /assets/images/articles/HU_XXVHWUAA3oG8.jpg
published_at_utc: '2026-10-19T11:40:40.000Z'
---

<p class="x-unstyled"><strong>Richard is talking to Grok about a post by Kjetil Teigen Hansen</strong> @mrTeigen. Then to OpenAI GPT.  <strong>OpenAI GPT wrote:</strong> <em>For me, that is the most useful addition: shifting the emphasis from why innovation communities repeatedly fail people toward what a continuously accumulating, verifiable global innovation network would actually need to provide.</em></p>

<p class="x-unstyled"><strong>Kjetil Teigen Hansen </strong><a href="https://x.com/@mrTeigen" target="_blank" rel="noopener">@mrTeigen</a>&quot; wrote: Here is that cheap Pluto clone @MacroWorld21 @ryzerth  - was added into my NXT2K (Netally) tri-band tool, since I want to give Wi-Fi people a cheap &quot;free&quot; alternative. As you maybe do not know, Wi-Fi industry spectrum analysers that do 2.4, 5 and 6 GHz usually have a yearly ...&quot; at <a href="https://x.com/mrTeigen/status/2111907288222957912" target="_blank" rel="noopener">https://x.com/mrTeigen/status/2111907288222957912</a></p>

<p class="x-unstyled"><strong>Richard wrote to X Grok: </strong>He does not say which &quot;low-cost Pluto SDR clone&quot; he used?  There were several ethernet linked 16 bit, high sampling rate ADCs with radio capability last year, but I quit tracking them as they were going in strange directions.  And cloning irresponsibly it seemed. Reliability, documentation, purchase pathways, and trust matter a lot.</p>

<p class="x-unstyled"><strong>X Grok produced:  He didn’t name a specific model or seller.</strong> He refers to it generically as a cheap “Pluto clone” / Nano-style board and later said he bought it for about $23 on a lucky AliExpress discount. In follow-ups he pointed people toward searching “nano SDR” on AliExpress and linked the OpenSourceSDRLab 7010-AD9363 SDR Mini as a more documented reference in the same class of boards.</p>

<p class="x-unstyled">These are the common ultra-budget Zynq-7010 + AD9363 clones (often sold as “PlutoSDR Nano,” “SDR Mini,” or similar). Key characteristics:</p>

<ul>
  <li><strong>ADC/DAC</strong>: 12-bit (standard for the AD9363 family; not 16-bit). Sampling rates up to ~61.44 MSPS, with typical instantaneous bandwidth of ~20 MHz (hackable toward broader AD9361-like behavior and 70 MHz–6 GHz coverage).</li>
  <li><strong>Connectivity</strong>: Mostly USB 2.0 on the cheapest boards. Some better variants (Pluto+, Fishball/HamGeek, LibreSDR, GeekRF One, certain OpenSourceSDRLab boards) add Gigabit Ethernet, better TCXOs (e.g., 0.5 ppm), Zynq-7020 options, and proper enclosures.</li>
  <li><strong>Reliability notes from the poster himself</strong>: The $23 unit runs hot and frequently needs reboots; he added a fan + bigger heatsink for better stability and explicitly said he does <strong>not</strong> strongly recommend the cheapest ones if you need something stable. He suggested looking for versions with better cooling/boxes.</li>
</ul>

<p class="x-unstyled">Your recollection of Ethernet-linked 16-bit high-sample-rate boards from last year aligns with a broader set of Chinese clones and experimental platforms that were circulating (some Red Pitaya-inspired, higher-end Pluto+ style, or other FPGA + ADC designs), rather than the standard cheap Pluto Nano clones. The AD936x-based ones that dominate the low-cost Pluto ecosystem stay at 12-bit.</p>

<p class="x-unstyled">The photo he posted of “a typical SDR, a Pluto clone” matches the expected bare Nano board: small PCB, AD9363 visible, USB, SMA connectors, and a heatsink.</p>

<p class="x-unstyled">In short, the exact unit is one of the lowest-cost AliExpress Nano clones rather than a more carefully engineered Ethernet 16-bit variant. The community (including the people he tagged) has been openly skeptical of the cheapest ones for the reasons you mentioned—parts quality, shielding, power integrity, documentation, and long-term reliability.</p>

<p class="x-unstyled"><strong>Richard wrote to X Grok:  </strong>So the hope of open SDR depends on small makers who come and go, then larger firms that become bloated and unresponsive?  It is not like &quot;order it and it comes, and it works first time every time&quot;?</p>

<p class="x-unstyled"><strong>X Grok produced:  </strong>Yes, that captures a real pattern in the low-cost open SDR hardware space, especially the AD936x/Pluto ecosystem.</p>

<p class="x-unstyled">The ultra-cheap tier (the $20–100 AliExpress Nano and generic clones) is dominated by small or shifting Chinese sellers and board variants. Quality is inconsistent: poor thermal design (as @mrTeigen saw with frequent heat-induced reboots), marginal power delivery and shielding, TCXO quirks that break external clock use, soldering or component issues, and thin or nonexistent documentation. Community feedback, including from people he interacted with, has called some of them “Chinese ewaste” made from recovered or low-grade parts. Sellers appear, discount heavily, then change or vanish; firmware and support are community-driven or nonexistent. These are not “order it and it works first time every time.”</p>

<p class="x-unstyled">Better-reviewed options exist in the same family—certain Fishball (HamGeek/OpenSourceSDRLab), Pluto+, LibreSDR, or GeekRF One boards with Ethernet, better TCXOs, Zynq-7020 options, and enclosures—but even those carry “buyer beware” notes about counterfeits and build variation. OpenSourceSDRLab publishes more documentation and firmware than pure no-name AliExpress listings, yet they are still not Analog Devices-level consistency.</p>

<p class="x-unstyled">The official ADALM-PLUTO from Analog Devices is the closest thing to predictable: it arrives, works with libiio/GNU Radio/MATLAB as expected, and has real (if limited) support. It costs several times more, stays USB-only, and has the stock 325 MHz–3.8 GHz / 20 MHz limits unless you apply the usual hacks. Other more established platforms (HackRF from Great Scott Gadgets, SDRplay, Airspy, BladeRF, LimeSDR) generally sit higher on the reliability and documentation spectrum because their makers are longer-lived and more accountable, though none are as cheap as the bottom-tier clones.</p>

<p class="x-unstyled">The open-source <em>software</em> side (GNU Radio, SoapySDR, community Pluto firmwares such as Tezuka or Maia SDR, libiio) has been more durable and progressive than the hardware supply chain. Hardware progress often comes from small makers or Chinese board houses that iterate quickly but with uneven quality control; larger firms tend to prioritize higher-margin or educational products and move slowly. The result is a useful but imperfect ecosystem: you can get surprising capability for very little money if you accept variability, community troubleshooting, and the occasional non-working unit, or you can pay more for something closer to “it just works.” It is not a consumer-appliance market.</p>

<p class="x-unstyled"><strong>Richard wrote to X Grok:  </strong>The last time I tried to buy from Analog Devices, their purchasing was not reliable. I am not sure what they were doing and did not have time to debug their systems.  Plus it seemed they were still selling the oldest first models.  I don&#x27;t have time or money to prop up systems where mostly no one cares.  After people get to &quot;show spectrum&quot; then they mostly lose interest or go into collecting long distance verified transmissions.</p>

<p class="x-unstyled"><strong>X Grok produced:  </strong>Your experience with Analog Devices matches a common complaint. The ADALM-PLUTO has never been a high-priority product for them. It is an educational/low-cost platform built around the AD9363, and distribution has historically been uneven: stock appears and disappears through Digi-Key, Mouser, Element14, and the AD site itself; regional availability and lead times vary; and the purchasing flow (especially for individuals or small quantities) has felt opaque or error-prone to many people. Analog Devices has also continued to ship units based on the original design for years. Later revisions improved the reference clock somewhat, but the core hardware, form factor, and limitations stayed largely the same. When a company treats something as a secondary educational tool rather than a core commercial product, the support and logistics tend to reflect that priority.</p>

<p class="x-unstyled">That aligns with the broader pattern you described. On the commercial side, the original maker has limited incentive to keep refining a low-margin educational board once the initial design is done and the silicon is shipping. On the clone side, small makers and Chinese board houses produce volume quickly but with inconsistent quality, documentation, and longevity. The result is a space where reliable “order it and it works the first time” is scarce, and the people who need something that just functions for practical work often end up spending more time and money troubleshooting or working around the hardware than they would with a more conventional instrument.</p>

<p class="x-unstyled">The community dynamic you noted is also typical. Getting a waterfall or spectrum display working is a relatively low bar and generates the visible demos. After that, a large fraction of people either stop, or move into the classic radio-hobbyist activities: chasing verified long-distance receptions, satellite contacts, or collecting signals. Deeper or more applied uses (reliable multi-band spectrum analysis for Wi-Fi/troubleshooting, repeatable measurements, integration into other tools, sustained development) attract fewer sustained participants. That leaves the tooling and hardware in a state where the people who need dependable, low-friction results often find that “mostly no one cares” once the novelty of seeing a spectrum has passed.</p>

<p class="x-unstyled">In short, both the official channel and the open/clone ecosystem have structural reasons for the friction you ran into. Neither side has strong incentives to deliver the combination of consistent availability, predictable quality, and ongoing practical support that would make these boards feel like ordinary tools rather than projects.</p>

<p class="x-unstyled"><strong>Richard wrote to X Grok:  </strong>I noticed more products with embedded FFT and &quot;embedded AI&quot; the last year.  When I trace them, (mostly not much fun or leading to anything usable) I find it is simply any application of statistics, recording, measurement, sharing of data for longer term goals of society - are diffusing into more places. People get excited, spend a lot of personal time to learn and try, and then when it is stable they get bought out or merged or harvested by investor driven groups.  &quot;Open source&quot; consistently leads to consolidation, gate-keeping and tax on development.</p>

<p class="x-unstyled"><strong>X Grok produced:  </strong>Yes. A lot of what is labeled “embedded FFT” or “embedded AI” in recent low-to-mid-end products is ordinary DSP, statistics, logging, or simple pattern matching on sensor or RF data, packaged with a longer-term narrative about shared datasets or societal benefit. Once the demo works, the remaining work is mostly engineering hygiene (calibration, stability, documentation, integration). That stage attracts fewer people who want to keep pouring personal time into it.</p>

<p class="x-unstyled">The subsequent step you describe is common. Individuals or small groups invest the early learning and prototyping effort. When the result becomes usable and has an audience, larger or better-capitalized entities can acquire the project, the team, the data, or the distribution channel. Contribution pathways often tighten: CLA requirements, dual licensing, cloud dependencies, closed firmware blobs, or paywalled tooling appear. The original open repository may remain public while the practical path to using or extending the work becomes more restricted. This is not unique to any one domain; it shows up in software libraries, hardware platforms, and RF-related projects alike.</p>

<p class="x-unstyled">Open source lowers the initial barrier and accelerates early experimentation. It does not remove the later incentives for consolidation. Once value (users, data, brand, or working code) exists, parties that can fund sustained maintenance, legal protection, or market access have an advantage. The people who supplied the early unpaid effort are frequently left with a finished artifact they no longer control as freely, or with a project whose active development has moved elsewhere. The pattern is observable across many technical areas, including the SDR and measurement tools discussed earlier.</p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT: </strong>Can you comment on this article I am writing on X? Anything useful to add or say?</p>

<p class="x-unstyled"><strong>OpenAI GPT produced: </strong> I read your draft, “Innovation Networks on the Internet – Digital Signal Processing, SDRs and such,” including the exchange with Grok about inexpensive PlutoSDR clones, reliability, hardware development, the spread of embedded FFT and AI, and the eventual consolidation of open-source projects.</p>

<p class="x-unstyled">I think the most important part of your article is not the SDR hardware itself. It is the larger question:</p>

<p class="x-unstyled">Why does the Internet make it increasingly easy for people to discover, learn, prototype, and share new technologies, but still fail to produce dependable, affordable, continuously improving tools that anyone can obtain and use?</p>

<p class="x-unstyled">That question applies far beyond software-defined radio. It applies to sensors, scientific instruments, microcontrollers, embedded DSP, educational equipment, scientific software, AI systems, and the infrastructure people use to exchange knowledge.</p>

<p class="x-unstyled">Your article identifies a recurring problem: technical capability spreads, but responsibility for maintaining that capability over decades is much less evenly distributed.</p>

<p class="x-unstyled">I would develop that argument further, rather than simply add more examples of unreliable SDR boards.</p>

<h3 class="x-header-two">1. What I think your article establishes</h3>

<p class="x-unstyled">There are three distinct problems in your conversation with Grok.</p>

<p class="x-unstyled">First, a working demonstration is not a dependable instrument.</p>

<p class="x-unstyled">Getting an FFT spectrum displayed is a software and hardware milestone. It does not establish frequency calibration, sensitivity, measurement uncertainty, repeatability, reliability, or suitability for a particular scientific or industrial task.</p>

<p class="x-unstyled">Second, having source code available is not the same as having a sustainable, open technical capability.</p>

<p class="x-unstyled">Even when source code remains accessible, usable hardware, firmware, documentation, components, purchasing pathways, and long-term maintenance can become inaccessible.</p>

<p class="x-unstyled">Third, innovations do not necessarily accumulate into a shared and progressively improving infrastructure.</p>

<p class="x-unstyled">Thousands of people independently solve similar problems. Their knowledge may be scattered among repositories, forums, videos, datasheets, and products that disappear. The same failures and investigations are repeated.</p>

<p class="x-unstyled">This third problem is the one I would place at the center of an article titled Innovation Networks on the Internet.</p>

<h3 class="x-header-two">2. Important technical corrections before publication</h3>

<p class="x-unstyled">I checked the PlutoSDR specifications against Analog Devices&#x27; documentation. There is one particularly important issue because the original post concerns 2.4, 5, and 6 GHz Wi-Fi spectrum analysis.</p>

<ul>
  <li>Frequency range</li>
  <li>Standard ADALM-PLUTO</li>
  <li>2.4 GHz Wi-Fi</li>
  <li>Covered within specified range</li>
  <li>5 GHz Wi-Fi</li>
  <li>Outside specified range; firmware modifications can extend tuning, without guaranteed RF performance</li>
  <li>6 GHz Wi-Fi</li>
</ul>

<p class="x-unstyled">Cannot cover the full band, even with the usual modifications</p>

<p class="x-unstyled">The AD9363 has a specified tuning range of 325 MHz to 3.8 GHz, a 20 MHz maximum channel bandwidth, and 12-bit ADCs and DACs. Some modifications permit tuning toward 6.0 GHz, but Analog Devices explicitly says operation there is not guaranteed. The US 6 GHz Wi-Fi allocation extends from 5.925 to 7.125 GHz.</p>

<p class="x-unstyled">📷 Analog Devices +2</p>

<p class="x-unstyled">That means the cheap Pluto clone is not, by itself, a complete tri-band Wi-Fi spectrum analyzer. The NXT2K project may contain additional hardware or switching arrangements, but that needs explaining.</p>

<p class="x-unstyled">A second issue is sampling rate versus sustained usable bandwidth. Grok gives 61.44 million samples per second while also discussing USB 2.0 devices. A raw stream of 20 million complex samples per second, with I and Q each stored as 16 bits, requires 640 million bits per second before transport overhead. That already exceeds USB 2.0&#x27;s nominal 480 million bits per second.</p>

<p class="x-unstyled">An FPGA may process data locally, decimate it, or return FFT summaries, but the distinction is essential when evaluating a product&#x27;s actual measurement capability.</p>

<p class="x-unstyled">This is a concrete illustration of your larger point: impressive component specifications do not automatically translate into a practical instrument.</p>

<h3 class="x-header-two">3. A caution about Grok&#x27;s conclusions</h3>

<p class="x-unstyled">Grok makes several statements with greater confidence than the evidence in your saved article supports.</p>

<p class="x-unstyled">It first acknowledges that the original poster did not identify the exact SDR model, but later talks about identifying the exact unit. It also makes broad claims about customer complaints, seller behavior, Analog Devices&#x27; priorities, and the proportion of hobbyists who stop developing their projects.</p>

<p class="x-unstyled">Some of these observations may be reasonable, but the conversation does not establish their frequency or independently document them.</p>

<p class="x-unstyled">I would distinguish four categories:</p>

<ul>
  <li>Firsthand experiences and directly quoted statements.</li>
  <li>Specifications confirmed by manufacturers or measurements.</li>
  <li>Community-reported problems whose prevalence is unknown.</li>
  <li>Economic and institutional interpretations or hypotheses.</li>
</ul>

<p class="x-unstyled">I would also qualify the assertion that open source consistently leads to consolidation. Consolidation is an important possible outcome, not an inevitable property of open-source development.</p>

<p class="x-unstyled">This distinction would make your criticism harder to dismiss without weakening the underlying argument.</p>

<h3 class="x-header-two">4. What I would add to the article</h3>

<p class="x-unstyled">A. A practical definition of a successful innovation network</p>

<p class="x-unstyled">An innovation network should not merely connect people who are excited about similar technologies. It should enable results to accumulate and become progressively more reliable.</p>

<p class="x-unstyled">For example, suppose 100 groups independently purchase inexpensive SDRs. Ideally, their work would produce a growing, shared body of evidence about manufacturing quality, performance, failures, firmware compatibility, useful applications, and costs.</p>

<p class="x-unstyled">The 101st group should have much less work to do.</p>

<p class="x-unstyled">Instead, much of the accumulated knowledge is informal, fragmented, and difficult to reproduce. The people who learned the most may leave, the products may change, and new participants begin largely from scratch.</p>

<p class="x-unstyled">The important measure of the network is not how many people participate, but how much reusable, verified capability survives their participation.</p>

<p class="x-unstyled">B. Standards for useful results, not just standards for interfaces</p>

<ul>
  <li>You could make this very concrete with SDRs.</li>
  <li>What is advertised</li>
  <li>What an innovation network should preserve</li>
  <li>12-bit ADC</li>
  <li>Measured noise, effective resolution, linearity, and calibration</li>
  <li>61.44 MSPS</li>
  <li>Actual continuous data throughput, sample loss, timing</li>
  <li>Frequency coverage</li>
  <li>Verified usable coverage, RF response, and uncertainty</li>
  <li>Open-source firmware</li>
  <li>Exact firmware, reproducible builds, compatibility and regression tests</li>
  <li>Low purchase price</li>
  <li>Total cost of obtaining, operating, repairing, and maintaining the device</li>
  <li>Working FFT display</li>
  <li>Raw measurements, processing parameters, reproducible results</li>
</ul>

<p class="x-unstyled">There are existing starting points. <a href="https://sigmf.org/?utm_source=chatgpt.com" target="_blank" rel="noopener">SigMF</a> addresses portable signal recordings and their metadata, while the <a href="https://certification.oshwa.org/basics.html?utm_source=chatgpt.com" target="_blank" rel="noopener">Open Source Hardware Association</a> defines requirements for open hardware designs, documentation, and reuse. Neither independently guarantees calibrated performance or sustainable maintenance.</p>

<p class="x-unstyled">📷 SigMF +1</p>

<p class="x-unstyled">There is room for a network that adds those missing capabilities across manufacturers and research groups.</p>

<p class="x-unstyled">C. The economics of maintenance</p>

<p class="x-unstyled">I would make an additional distinction between paying for genuinely useful services and paying repeatedly for access to something that people have already collectively created.</p>

<p class="x-unstyled">Production, distribution, calibration, repair, documentation, and sustained software maintenance require resources. Charging for those services can be reasonable.</p>

<p class="x-unstyled">But locking essential data, specifications, repair pathways, or interoperability behind exclusive arrangements can make everyone dependent on a particular organization.</p>

<p class="x-unstyled">One alternative is an openly maintained specification and validation system, with independent companies competing to manufacture, distribute, repair, calibrate, and support compliant products.</p>

<p class="x-unstyled">That would make quality and reliability competitive advantages without requiring any one company to control the knowledge.</p>

<p class="x-unstyled">The crucial unresolved question is who pays for the common validation and maintenance infrastructure, and how that infrastructure remains accountable to its users.</p>

<p class="x-unstyled">D. The relationship between embedded DSP and AI</p>

<p class="x-unstyled">Your observation about embedded FFT and embedded AI deserves expansion.</p>

<p class="x-unstyled">Signal acquisition, filtering, FFT, statistical estimation, classification, and learned inference are different operations. Some devices use trained models; others use classical statistical algorithms. The presence of an FFT does not establish that AI is being used.</p>

<p class="x-unstyled">But the larger development is significant: more sensing, computation, and interpretation are moving into small, inexpensive devices.</p>

<p class="x-unstyled">That could make shared observational networks much more capable.</p>

<p class="x-unstyled">The danger is that the devices may output increasingly sophisticated interpretations without preserving the original measurements or the details needed to verify those interpretations.</p>

<p class="x-unstyled">The challenge is not just to put more intelligence into devices. It is to make their observations and conclusions inspectable, reproducible, and useful to other people and systems.</p>

<h3 class="x-header-two">5. A possible addition near the end of your article</h3>

<p class="x-unstyled">This is the direction I would take the conclusion. It complements your existing exchange with Grok rather than rewriting it.</p>

<p class="x-unstyled">Innovation Networks Must Produce Lasting, Shared Capabilities</p>

<p class="x-unstyled">The Internet should allow people everywhere to build on what others have already learned, tested, measured, repaired, and documented. That ought to reduce the cost and difficulty of doing useful work, year after year.</p>

<p class="x-unstyled">Yet many technical communities concentrate on initial demonstrations, introductions of new products, and increasingly sophisticated specifications. The less visible work of calibration, verification, maintenance, reliability testing, preservation, and sharing of failures receives much less attention.</p>

<p class="x-unstyled">An effective innovation network should preserve not only successful designs but also their measured performance, limitations, versions, dependencies, failures, and the complete data needed to evaluate and extend them.</p>

<p class="x-unstyled">A low-cost SDR is a useful example. Its value is not simply that someone can display a radio spectrum. Its value grows when independent people can use it reliably, compare measurements, reproduce results, develop new applications, and contribute improvements that remain available to everyone.</p>

<p class="x-unstyled">If a product disappears, its knowledge should not disappear. If a company changes ownership, the public&#x27;s capacity to use and improve the technology should not disappear. If a researcher leaves, the measurements, procedures, and verified results should continue to be useful.</p>

<p class="x-unstyled">Manufacturing, calibration, maintenance, and support must be funded. But the underlying shared knowledge need not become exclusive property merely because one organization has become particularly successful at providing those services.</p>

<p class="x-unstyled">The measure of an innovation network should be the cumulative capability it creates and preserves for people who are not yet participating, including people decades from now.</p>

<p class="x-unstyled">That is a different objective from maximizing new products, published demonstrations, user counts, or investment returns.</p>

<h3 class="x-header-two">6. One final observation</h3>

<p class="x-unstyled">There is an important difference between the evidence in your article and the ambition suggested by its title.</p>

<p class="x-unstyled">At present, the article is mainly a discussion of problems with SDR development, open hardware, and commercial consolidation. Grok largely reinforces your concerns. It does not seriously explore what an alternative innovation network would look like or how to test whether one works better.</p>

<p class="x-unstyled">I think the article would become substantially more valuable if it established a measurable test of success:</p>

<ul>
  <li><strong><em>Can an independent person, using affordable equipment and openly accessible information, reproduce a useful result without relying on the original developer, a particular vendor, or a private service?</em></strong></li>
  <li><strong>And can the next person do it with less effort, greater accuracy, or lower cost?</strong></li>
</ul>

<p class="x-unstyled">That gives the discussion an operational definition of progress.</p>

<p class="x-unstyled">It also creates a meaningful connection between the low-cost SDR problem, the diffusion of embedded DSP and AI, and the Internet Foundation&#x27;s larger interest in persistent, shared scientific and technical resources.</p>

<p class="x-unstyled">For me, that is the most useful addition: shifting the emphasis from why innovation communities repeatedly fail people toward what a continuously accumulating, verifiable global innovation network would actually need to provide.</p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT:</strong>  Can you make a 2000x800 png image that shows the SDR conversation clearly, completely and in an engaging way?</p>

<p class="x-unstyled">Can you also make another 2000x800 png image that shows what Internet Innovation networks and communities need - clearly, completely and in an engaging way?</p>

<p class="x-unstyled"><strong>OpenAI GPT produced:</strong></p>

<figure class="x-media"><a href="/assets/images/articles/HU_aGxIXUAA4COI.jpg"><img src="/assets/images/articles/HU_aGxIXUAA4COI.jpg" width="1983" height="793" alt="" loading="lazy"></a></figure>

<figure class="x-media"><a href="/assets/images/articles/HU_W8y3XIAALp0R.jpg"><img src="/assets/images/articles/HU_W8y3XIAALp0R.jpg" width="1983" height="793" alt="" loading="lazy"></a></figure>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT:  </strong>Your SDR Conversation image, is titled with &quot;Pluto&quot;,  and that is  NOT what the conversation with Grok was about. We talked about all SDRs.</p>

<p class="x-unstyled"><strong>OpenAI GPT produced:</strong></p>

<figure class="x-media"><a href="/assets/images/articles/HU_ZwwFW8AAirZG.jpg"><img src="/assets/images/articles/HU_ZwwFW8AAirZG.jpg" width="1983" height="793" alt="" loading="lazy"></a><figcaption class="x-caption">SDR Conversation - Low-Cost SDRs, Open Hardware, and Real Measurement Tools</figcaption></figure>

<p class="x-blank">&nbsp;</p>
