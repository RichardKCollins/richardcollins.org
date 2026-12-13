---
title: "Internet Innovation Networks - Digital Signal Processing, SDRs. AI and such"
date: '2026-10-19T06:40:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2112146912753131755
platform: x
source: x-article
tags:
- writing
- research
- ai-collaboration
read_time: 16 min read
cover_image: /assets/images/articles/HU_XXVHWUAA3oG8.jpg
published_at_utc: '2026-10-19T11:40:40.000Z'
---

*Originally published on [X](https://x.com/RichardKCollin2/status/2112146912753131755) on 2026-10-19*

---

![Article cover image](/assets/images/articles/HU_XXVHWUAA3oG8.jpg)

# Internet Innovation Networks - Digital Signal Processing, SDRs. AI and such

16 min read

Richard is talking to Grok about a post by Kjetil Teigen Hansen @mrTeigen. Then to OpenAI GPT.  OpenAI GPT wrote: For me, that is the most useful addition: shifting the emphasis from why innovation communities repeatedly fail people toward what a continuously accumulating, verifiable global innovation network would actually need to provide.

Kjetil Teigen Hansen @mrTeigen" wrote: Here is that cheap Pluto clone @MacroWorld21 @ryzerth  - was added into my NXT2K (Netally) tri-band tool, since I want to give Wi-Fi people a cheap "free" alternative. As you maybe do not know, Wi-Fi industry spectrum analysers that do 2.4, 5 and 6 GHz usually have a yearly ..." at <https://x.com/mrTeigen/status/2111907288222957912>

Richard wrote to X Grok: He does not say which "low-cost Pluto SDR clone" he used?  There were several ethernet linked 16 bit, high sampling rate ADCs with radio capability last year, but I quit tracking them as they were going in strange directions.  And cloning irresponsibly it seemed. Reliability, documentation, purchase pathways, and trust matter a lot.

X Grok produced:  He didn’t name a specific model or seller. He refers to it generically as a cheap “Pluto clone” / Nano-style board and later said he bought it for about $23 on a lucky AliExpress discount. In follow-ups he pointed people toward searching “nano SDR” on AliExpress and linked the OpenSourceSDRLab 7010-AD9363 SDR Mini as a more documented reference in the same class of boards.

These are the common ultra-budget Zynq-7010 + AD9363 clones (often sold as “PlutoSDR Nano,” “SDR Mini,” or similar). Key characteristics:

ADC/DAC: 12-bit (standard for the AD9363 family; not 16-bit). Sampling rates up to ~61.44 MSPS, with typical instantaneous bandwidth of ~20 MHz (hackable toward broader AD9361-like behavior and 70 MHz–6 GHz coverage).

Connectivity: Mostly USB 2.0 on the cheapest boards. Some better variants (Pluto+, Fishball/HamGeek, LibreSDR, GeekRF One, certain OpenSourceSDRLab boards) add Gigabit Ethernet, better TCXOs (e.g., 0.5 ppm), Zynq-7020 options, and proper enclosures.

Reliability notes from the poster himself: The $23 unit runs hot and frequently needs reboots; he added a fan + bigger heatsink for better stability and explicitly said he does not strongly recommend the cheapest ones if you need something stable. He suggested looking for versions with better cooling/boxes.

Your recollection of Ethernet-linked 16-bit high-sample-rate boards from last year aligns with a broader set of Chinese clones and experimental platforms that were circulating (some Red Pitaya-inspired, higher-end Pluto+ style, or other FPGA + ADC designs), rather than the standard cheap Pluto Nano clones. The AD936x-based ones that dominate the low-cost Pluto ecosystem stay at 12-bit.

The photo he posted of “a typical SDR, a Pluto clone” matches the expected bare Nano board: small PCB, AD9363 visible, USB, SMA connectors, and a heatsink.

In short, the exact unit is one of the lowest-cost AliExpress Nano clones rather than a more carefully engineered Ethernet 16-bit variant. The community (including the people he tagged) has been openly skeptical of the cheapest ones for the reasons you mentioned—parts quality, shielding, power integrity, documentation, and long-term reliability.

Richard wrote to X Grok:  So the hope of open SDR depends on small makers who come and go, then larger firms that become bloated and unresponsive?  It is not like "order it and it comes, and it works first time every time"?

X Grok produced:  Yes, that captures a real pattern in the low-cost open SDR hardware space, especially the AD936x/Pluto ecosystem.

The ultra-cheap tier (the $20–100 AliExpress Nano and generic clones) is dominated by small or shifting Chinese sellers and board variants. Quality is inconsistent: poor thermal design (as @mrTeigen saw with frequent heat-induced reboots), marginal power delivery and shielding, TCXO quirks that break external clock use, soldering or component issues, and thin or nonexistent documentation. Community feedback, including from people he interacted with, has called some of them “Chinese ewaste” made from recovered or low-grade parts. Sellers appear, discount heavily, then change or vanish; firmware and support are community-driven or nonexistent. These are not “order it and it works first time every time.”

Better-reviewed options exist in the same family—certain Fishball (HamGeek/OpenSourceSDRLab), Pluto+, LibreSDR, or GeekRF One boards with Ethernet, better TCXOs, Zynq-7020 options, and enclosures—but even those carry “buyer beware” notes about counterfeits and build variation. OpenSourceSDRLab publishes more documentation and firmware than pure no-name AliExpress listings, yet they are still not Analog Devices-level consistency.

The official ADALM-PLUTO from Analog Devices is the closest thing to predictable: it arrives, works with libiio/GNU Radio/MATLAB as expected, and has real (if limited) support. It costs several times more, stays USB-only, and has the stock 325 MHz–3.8 GHz / 20 MHz limits unless you apply the usual hacks. Other more established platforms (HackRF from Great Scott Gadgets, SDRplay, Airspy, BladeRF, LimeSDR) generally sit higher on the reliability and documentation spectrum because their makers are longer-lived and more accountable, though none are as cheap as the bottom-tier clones.

The open-source software side (GNU Radio, SoapySDR, community Pluto firmwares such as Tezuka or Maia SDR, libiio) has been more durable and progressive than the hardware supply chain. Hardware progress often comes from small makers or Chinese board houses that iterate quickly but with uneven quality control; larger firms tend to prioritize higher-margin or educational products and move slowly. The result is a useful but imperfect ecosystem: you can get surprising capability for very little money if you accept variability, community troubleshooting, and the occasional non-working unit, or you can pay more for something closer to “it just works.” It is not a consumer-appliance market.

Richard wrote to X Grok:  The last time I tried to buy from Analog Devices, their purchasing was not reliable. I am not sure what they were doing and did not have time to debug their systems.  Plus it seemed they were still selling the oldest first models.  I don't have time or money to prop up systems where mostly no one cares.  After people get to "show spectrum" then they mostly lose interest or go into collecting long distance verified transmissions.

X Grok produced:  Your experience with Analog Devices matches a common complaint. The ADALM-PLUTO has never been a high-priority product for them. It is an educational/low-cost platform built around the AD9363, and distribution has historically been uneven: stock appears and disappears through Digi-Key, Mouser, Element14, and the AD site itself; regional availability and lead times vary; and the purchasing flow (especially for individuals or small quantities) has felt opaque or error-prone to many people. Analog Devices has also continued to ship units based on the original design for years. Later revisions improved the reference clock somewhat, but the core hardware, form factor, and limitations stayed largely the same. When a company treats something as a secondary educational tool rather than a core commercial product, the support and logistics tend to reflect that priority.

That aligns with the broader pattern you described. On the commercial side, the original maker has limited incentive to keep refining a low-margin educational board once the initial design is done and the silicon is shipping. On the clone side, small makers and Chinese board houses produce volume quickly but with inconsistent quality, documentation, and longevity. The result is a space where reliable “order it and it works the first time” is scarce, and the people who need something that just functions for practical work often end up spending more time and money troubleshooting or working around the hardware than they would with a more conventional instrument.

The community dynamic you noted is also typical. Getting a waterfall or spectrum display working is a relatively low bar and generates the visible demos. After that, a large fraction of people either stop, or move into the classic radio-hobbyist activities: chasing verified long-distance receptions, satellite contacts, or collecting signals. Deeper or more applied uses (reliable multi-band spectrum analysis for Wi-Fi/troubleshooting, repeatable measurements, integration into other tools, sustained development) attract fewer sustained participants. That leaves the tooling and hardware in a state where the people who need dependable, low-friction results often find that “mostly no one cares” once the novelty of seeing a spectrum has passed.

In short, both the official channel and the open/clone ecosystem have structural reasons for the friction you ran into. Neither side has strong incentives to deliver the combination of consistent availability, predictable quality, and ongoing practical support that would make these boards feel like ordinary tools rather than projects.

Richard wrote to X Grok:  I noticed more products with embedded FFT and "embedded AI" the last year.  When I trace them, (mostly not much fun or leading to anything usable) I find it is simply any application of statistics, recording, measurement, sharing of data for longer term goals of society - are diffusing into more places. People get excited, spend a lot of personal time to learn and try, and then when it is stable they get bought out or merged or harvested by investor driven groups.  "Open source" consistently leads to consolidation, gate-keeping and tax on development.

X Grok produced:  Yes. A lot of what is labeled “embedded FFT” or “embedded AI” in recent low-to-mid-end products is ordinary DSP, statistics, logging, or simple pattern matching on sensor or RF data, packaged with a longer-term narrative about shared datasets or societal benefit. Once the demo works, the remaining work is mostly engineering hygiene (calibration, stability, documentation, integration). That stage attracts fewer people who want to keep pouring personal time into it.

The subsequent step you describe is common. Individuals or small groups invest the early learning and prototyping effort. When the result becomes usable and has an audience, larger or better-capitalized entities can acquire the project, the team, the data, or the distribution channel. Contribution pathways often tighten: CLA requirements, dual licensing, cloud dependencies, closed firmware blobs, or paywalled tooling appear. The original open repository may remain public while the practical path to using or extending the work becomes more restricted. This is not unique to any one domain; it shows up in software libraries, hardware platforms, and RF-related projects alike.

Open source lowers the initial barrier and accelerates early experimentation. It does not remove the later incentives for consolidation. Once value (users, data, brand, or working code) exists, parties that can fund sustained maintenance, legal protection, or market access have an advantage. The people who supplied the early unpaid effort are frequently left with a finished artifact they no longer control as freely, or with a project whose active development has moved elsewhere. The pattern is observable across many technical areas, including the SDR and measurement tools discussed earlier.

Richard wrote to OpenAI GPT: Can you comment on this article I am writing on X? Anything useful to add or say?

OpenAI GPT produced:  I read your draft, “Innovation Networks on the Internet – Digital Signal Processing, SDRs and such,” including the exchange with Grok about inexpensive PlutoSDR clones, reliability, hardware development, the spread of embedded FFT and AI, and the eventual consolidation of open-source projects.

I think the most important part of your article is not the SDR hardware itself. It is the larger question:

Why does the Internet make it increasingly easy for people to discover, learn, prototype, and share new technologies, but still fail to produce dependable, affordable, continuously improving tools that anyone can obtain and use?

That question applies far beyond software-defined radio. It applies to sensors, scientific instruments, microcontrollers, embedded DSP, educational equipment, scientific software, AI systems, and the infrastructure people use to exchange knowledge.

Your article identifies a recurring problem: technical capability spreads, but responsibility for maintaining that capability over decades is much less evenly distributed.

I would develop that argument further, rather than simply add more examples of unreliable SDR boards.

1. What I think your article establishes

There are three distinct problems in your conversation with Grok.

First, a working demonstration is not a dependable instrument.

Getting an FFT spectrum displayed is a software and hardware milestone. It does not establish frequency calibration, sensitivity, measurement uncertainty, repeatability, reliability, or suitability for a particular scientific or industrial task.

Second, having source code available is not the same as having a sustainable, open technical capability.

Even when source code remains accessible, usable hardware, firmware, documentation, components, purchasing pathways, and long-term maintenance can become inaccessible.

Third, innovations do not necessarily accumulate into a shared and progressively improving infrastructure.

Thousands of people independently solve similar problems. Their knowledge may be scattered among repositories, forums, videos, datasheets, and products that disappear. The same failures and investigations are repeated.

This third problem is the one I would place at the center of an article titled Innovation Networks on the Internet.

2. Important technical corrections before publication

I checked the PlutoSDR specifications against Analog Devices' documentation. There is one particularly important issue because the original post concerns 2.4, 5, and 6 GHz Wi-Fi spectrum analysis.

Frequency range

Standard ADALM-PLUTO

2.4 GHz Wi-Fi

Covered within specified range

5 GHz Wi-Fi

Outside specified range; firmware modifications can extend tuning, without guaranteed RF performance

6 GHz Wi-Fi

Cannot cover the full band, even with the usual modifications

The AD9363 has a specified tuning range of 325 MHz to 3.8 GHz, a 20 MHz maximum channel bandwidth, and 12-bit ADCs and DACs. Some modifications permit tuning toward 6.0 GHz, but Analog Devices explicitly says operation there is not guaranteed. The US 6 GHz Wi-Fi allocation extends from 5.925 to 7.125 GHz.

📷 Analog Devices +2

That means the cheap Pluto clone is not, by itself, a complete tri-band Wi-Fi spectrum analyzer. The NXT2K project may contain additional hardware or switching arrangements, but that needs explaining.

A second issue is sampling rate versus sustained usable bandwidth. Grok gives 61.44 million samples per second while also discussing USB 2.0 devices. A raw stream of 20 million complex samples per second, with I and Q each stored as 16 bits, requires 640 million bits per second before transport overhead. That already exceeds USB 2.0's nominal 480 million bits per second.

An FPGA may process data locally, decimate it, or return FFT summaries, but the distinction is essential when evaluating a product's actual measurement capability.

This is a concrete illustration of your larger point: impressive component specifications do not automatically translate into a practical instrument.

3. A caution about Grok's conclusions

Grok makes several statements with greater confidence than the evidence in your saved article supports.

It first acknowledges that the original poster did not identify the exact SDR model, but later talks about identifying the exact unit. It also makes broad claims about customer complaints, seller behavior, Analog Devices' priorities, and the proportion of hobbyists who stop developing their projects.

Some of these observations may be reasonable, but the conversation does not establish their frequency or independently document them.

I would distinguish four categories:

Firsthand experiences and directly quoted statements.

Specifications confirmed by manufacturers or measurements.

Community-reported problems whose prevalence is unknown.

Economic and institutional interpretations or hypotheses.

I would also qualify the assertion that open source consistently leads to consolidation. Consolidation is an important possible outcome, not an inevitable property of open-source development.

This distinction would make your criticism harder to dismiss without weakening the underlying argument.

4. What I would add to the article

A. A practical definition of a successful innovation network

An innovation network should not merely connect people who are excited about similar technologies. It should enable results to accumulate and become progressively more reliable.

For example, suppose 100 groups independently purchase inexpensive SDRs. Ideally, their work would produce a growing, shared body of evidence about manufacturing quality, performance, failures, firmware compatibility, useful applications, and costs.

The 101st group should have much less work to do.

Instead, much of the accumulated knowledge is informal, fragmented, and difficult to reproduce. The people who learned the most may leave, the products may change, and new participants begin largely from scratch.

The important measure of the network is not how many people participate, but how much reusable, verified capability survives their participation.

B. Standards for useful results, not just standards for interfaces

You could make this very concrete with SDRs.

What is advertised

What an innovation network should preserve

12-bit ADC

Measured noise, effective resolution, linearity, and calibration

61.44 MSPS

Actual continuous data throughput, sample loss, timing

Frequency coverage

Verified usable coverage, RF response, and uncertainty

Open-source firmware

Exact firmware, reproducible builds, compatibility and regression tests

Low purchase price

Total cost of obtaining, operating, repairing, and maintaining the device

Working FFT display

Raw measurements, processing parameters, reproducible results

There are existing starting points. SigMF addresses portable signal recordings and their metadata, while the Open Source Hardware Association defines requirements for open hardware designs, documentation, and reuse. Neither independently guarantees calibrated performance or sustainable maintenance.

📷 SigMF +1

There is room for a network that adds those missing capabilities across manufacturers and research groups.

C. The economics of maintenance

I would make an additional distinction between paying for genuinely useful services and paying repeatedly for access to something that people have already collectively created.

Production, distribution, calibration, repair, documentation, and sustained software maintenance require resources. Charging for those services can be reasonable.

But locking essential data, specifications, repair pathways, or interoperability behind exclusive arrangements can make everyone dependent on a particular organization.

One alternative is an openly maintained specification and validation system, with independent companies competing to manufacture, distribute, repair, calibrate, and support compliant products.

That would make quality and reliability competitive advantages without requiring any one company to control the knowledge.

The crucial unresolved question is who pays for the common validation and maintenance infrastructure, and how that infrastructure remains accountable to its users.

D. The relationship between embedded DSP and AI

Your observation about embedded FFT and embedded AI deserves expansion.

Signal acquisition, filtering, FFT, statistical estimation, classification, and learned inference are different operations. Some devices use trained models; others use classical statistical algorithms. The presence of an FFT does not establish that AI is being used.

But the larger development is significant: more sensing, computation, and interpretation are moving into small, inexpensive devices.

That could make shared observational networks much more capable.

The danger is that the devices may output increasingly sophisticated interpretations without preserving the original measurements or the details needed to verify those interpretations.

The challenge is not just to put more intelligence into devices. It is to make their observations and conclusions inspectable, reproducible, and useful to other people and systems.

5. A possible addition near the end of your article

This is the direction I would take the conclusion. It complements your existing exchange with Grok rather than rewriting it.

Innovation Networks Must Produce Lasting, Shared Capabilities

The Internet should allow people everywhere to build on what others have already learned, tested, measured, repaired, and documented. That ought to reduce the cost and difficulty of doing useful work, year after year.

Yet many technical communities concentrate on initial demonstrations, introductions of new products, and increasingly sophisticated specifications. The less visible work of calibration, verification, maintenance, reliability testing, preservation, and sharing of failures receives much less attention.

An effective innovation network should preserve not only successful designs but also their measured performance, limitations, versions, dependencies, failures, and the complete data needed to evaluate and extend them.

A low-cost SDR is a useful example. Its value is not simply that someone can display a radio spectrum. Its value grows when independent people can use it reliably, compare measurements, reproduce results, develop new applications, and contribute improvements that remain available to everyone.

If a product disappears, its knowledge should not disappear. If a company changes ownership, the public's capacity to use and improve the technology should not disappear. If a researcher leaves, the measurements, procedures, and verified results should continue to be useful.

Manufacturing, calibration, maintenance, and support must be funded. But the underlying shared knowledge need not become exclusive property merely because one organization has become particularly successful at providing those services.

The measure of an innovation network should be the cumulative capability it creates and preserves for people who are not yet participating, including people decades from now.

That is a different objective from maximizing new products, published demonstrations, user counts, or investment returns.

6. One final observation

There is an important difference between the evidence in your article and the ambition suggested by its title.

At present, the article is mainly a discussion of problems with SDR development, open hardware, and commercial consolidation. Grok largely reinforces your concerns. It does not seriously explore what an alternative innovation network would look like or how to test whether one works better.

I think the article would become substantially more valuable if it established a measurable test of success:

Can an independent person, using affordable equipment and openly accessible information, reproduce a useful result without relying on the original developer, a particular vendor, or a private service?

And can the next person do it with less effort, greater accuracy, or lower cost?

That gives the discussion an operational definition of progress.

It also creates a meaningful connection between the low-cost SDR problem, the diffusion of embedded DSP and AI, and the Internet Foundation's larger interest in persistent, shared scientific and technical resources.

For me, that is the most useful addition: shifting the emphasis from why innovation communities repeatedly fail people toward what a continuously accumulating, verifiable global innovation network would actually need to provide.

Richard wrote to OpenAI GPT:  Can you make a 2000x800 png image that shows the SDR conversation clearly, completely and in an engaging way?

Can you also make another 2000x800 png image that shows what Internet Innovation networks and communities need - clearly, completely and in an engaging way?

OpenAI GPT produced:

Richard wrote to OpenAI GPT:  Your SDR Conversation image, is titled with "Pluto",  and that is  NOT what the conversation with Grok was about. We talked about all SDRs.

OpenAI GPT produced:


---

*Images from the original article (inline position not available via the API):*

![](/assets/images/articles/HU_aGxIXUAA4COI.jpg)

![](/assets/images/articles/HU_W8y3XIAALp0R.jpg)

![](/assets/images/articles/HU_ZwwFW8AAirZG.jpg)
