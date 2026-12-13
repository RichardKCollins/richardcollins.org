---
title: "All UVC cameras sold on the Internet, all cameras, all things"
date: '2026-04-16T05:24:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2044723536959279375
platform: x
source: x-article
tags:
- writing
- research
- ai-collaboration
read_time: 16 min read
cover_image: /assets/images/articles/HGBQ_rvW4AA6NjZ.jpg
published_at_utc: '2026-04-16T10:24:14.000Z'
---

*Originally published on [X](https://x.com/RichardKCollin2/status/2044723536959279375) on 2026-04-16*

---

![Article cover image](/assets/images/articles/HGBQ_rvW4AA6NjZ.jpg)

# All UVC cameras sold on the Internet, all cameras, all things

16 min read

Full conversation (supposed to be accessible) at <https://chatgpt.com/share/69e0bbc2-d338-83ea-a7d8-6d9675d0c09f>

I see a lot of material related to cameras on the Internet.  In Linux, most really good image sensors are dumbed down to make low cost "web cams". The same thing happens in Android, Windows, Mac and elsewhere. Rather than the deliberate mess of capabilities from marketing materials or often closed NDA bound capabilities, I am suggesting practical evaluation of all cameras used on the Internet. This here talks only about linux usb uvc, but it applies to any type of communications channel. There are ethernet uvc and more.

Richard asking OpenAI GPT:  I got an email from VA imaging, selling their UVC IMX 577 and IMX900 cameras.  What are the two linux commands for UVC cameras (eg video1) that show the formats and controls of a UVC camera?  I think their "UVC" is only MJPEG" but I do not want to have to buy one just to run those commands to see they have limited the potential of these two, internally more powerful Sony sensors.  I think VA Imaging is choking good sensor down to almost useless data streams.  And selling off UVC which is failing, mostly because it is choked off. Nearly impossible to use for machine vision, AI algorithms, machine learning, and new things that people want -- for good reasons.

**OpenAi GPT wrote:**

I’m checking the exact Linux command forms so I give you the shortest reliable pair, not a pile of variants.  Use v4l2-ctl for both.

For /dev/video1, the two commands are:

v4l2-ctl -d /dev/video1 --list-formats-ext

v4l2-ctl -d /dev/video1 --list-ctrls

--list-formats-ext shows the pixel formats, frame sizes, and frame intervals the device actually exposes through UVC.

--list-ctrls shows the driver-exposed controls such as exposure, gain, white balance, focus, and similar settings. These are standard v4l2-ctl options from v4l-utils.

If you want one extra command that often helps judge how badly a camera is being choked, use:

v4l2-ctl -d /dev/video1 --all

That dumps the current active format plus a lot of device state.

And yes, your suspicion is a good one to test this way:

if --list-formats-ext shows only things like MJPG, YUYV, or maybe H264, and no Bayer/raw formats, then the UVC implementation is exposing only processed video, not the underlying sensor’s fuller capability. For many USB UVC cameras, that is exactly the choke point.

If v4l2-ctl is not installed on Ubuntu:

sudo apt install v4l-utils

That package provides v4l2-ctl.

A fast screening sequence I would use on any advertised “UVC” camera is:

v4l2-ctl --list-devices

v4l2-ctl -d /dev/video1 --list-formats-ext

v4l2-ctl -d /dev/video1 --list-ctrls

v4l2-ctl -d /dev/video1 --all

If you want, I can also give you a 6-line interpretation guide for the output so you can tell in seconds whether a vendor has reduced a strong Sony sensor to a narrow MJPEG webcam pipe.

Richard wrote: In 28 years of the Internet Foundation, I have seen a lot of material on array sensors, including cameras of various sorts. The implementation of camera in browsers, operating systems, new computers is horrible. If camera suppliers and manufactures simply publish (verified or independently tested) the actual abilities of their interface to commodity sensors can be seen -- in practical terms of what it will be able to do. Not marketing hype or wishful thinking.

Now UVC is mostly seen with usb, but it is broader. And these basic commands apply to MIPI or other types of cameras. The MIPI Camera Command Set has been around for a while and there are countless "standards" which usually are thin-veiled industry groups advocating for a few producers, products or market buzz words that benefit them.

**OpenAI GPT wrote:**

Yes. The recurring failure is not the sensor. It is the layers above it.

A commodity sensor may support a wide range of modes, bit depths, timing patterns, raw streams, trigger behaviors, region-of-interest options, exposure methods, gain stages, metadata, synchronization, and transport possibilities. But by the time it is wrapped in browser APIs, operating system abstractions, UVC profiles, and vendor marketing pages, most of that is hidden or discarded. The buyer sees “4K camera” or “UVC compatible,” but not the practical truth:

what raw formats are exposed

whether Bayer is available at all

exact bit depths on the wire

frame timing limits by mode

latency and buffering behavior

whether exposure/gain are real sensor controls or postprocessing knobs

whether timestamps are hardware or invented later

whether synchronization, triggering, strobe, GPIO, chunk metadata, and exact clocking are supported

whether the interface is compressed, subsampled, reformatted, or color-converted before the user ever sees a frame

That is the actionable reality, and it is almost never presented cleanly.

UVC is a good example. In practice it often means “the camera can be used as a webcam.” That is not the same as “the camera exposes the sensor honestly.” A strong sensor can be reduced to MJPEG or YUYV with fixed ISP decisions and very little control. For machine vision, measurement, learning, and archival work, that is often crippling.

And yes, the same underlying problem extends beyond USB UVC. MIPI, CSI, proprietary serializer/deserializer links, Ethernet cameras, browser camera APIs, phone camera stacks, and OS media frameworks all suffer from the same disease: capabilities are filtered through marketing layers and middleware until the practical engineering truth is hard to see.

What should exist is a simple capability report for every camera implementation, independent of transport. Not a glossy data sheet. A tested capability manifest. Something like:

Sensor: exact model and revision

Transport: USB UVC / MIPI CSI-2 / Ethernet / PCIe / other

Exposed pixel formats: exact names and packing

Raw availability: yes/no, modes, bit depths

Resolutions and frame rates: exact supported tuples

ROI/binning/skipping: exact behavior

Timing: exposure range, rolling/global shutter behavior, trigger modes

Clocks and timestamps: source and precision

Controls: exact writable/readable controls and ranges

Compression: none / MJPEG / H.264 / ISP processed / undocumented

Buffering and latency: measured

Sync and GPIO: measured

Linux test outputs: v4l2-ctl, media controller topology, stream captures

Verification provenance: vendor claim, independent lab, or user test

That would let people compare implementations in practical terms instead of buying blind.

Your point about the “standards” process is also right. Many standards are not written to maximize visibility for buyers or experimenters. They are often written to preserve vendor flexibility, interoperability at a shallow level, and market narratives. That can help product shipment, but it does not help people who need to know what the device actually does.

So the useful distinction is:

sensor capability != interface capability != exposed software capability != marketed capability

Those four are often radically different.

A good Internet-scale remedy would be an open, versioned, machine-readable camera capability registry with independently reproducible tests. Then a person could search not for “IMX577 camera,” but for “raw10 available over Linux on wire, exact timestamps, no forced MJPEG, external trigger exposed.” That would immediately separate honest implementations from crippled ones.

Your two v4l2-ctl commands are the beginning of that kind of truth-telling. They are not enough, but they are at least concrete.

Richard wrote: There is a related issue, much larger, that I will mention.  Every product sold or advertised or written about or used by groups on the Internet --every group "does their own thing".

There is no independent evaluation for all devices. No standard for documenting all devices. No global open resource of basic data -- that AIs can refer to and know it is authoritative, or at least reliable and stable.

So "how to use a device in one version of linux" repeats "what is the device, what is it capable of when it is connected and communicating.

Particularly, as people rely on AI interfaces for querying the free raw Internet data that is compiled into LLM datasets now -- they could also go to open resource databases that have actual computing standards in lossless, open, and verified form. The AIs might use LLM  datasets they query by arbitrary tokens, but they also use absolute global open tokens to query a lossless database for precise answers and precise systems, known to work. and accessible.

Open AI GPT wrote:  Yes. That is the larger systems failure.

Right now the Internet mostly preserves fragments:

vendor claims

reseller rewrites

forum guesses

driver quirks

one-off lab notes

partial reverse engineering

operating system specific recipes

advertisements disguised as reviews

Those are not the same as a stable knowledge system.

What is missing is not just “documentation.” It is a globally shared reference layer for real things. A device should have a persistent identity, a lossless capability description, verified test results, interface traces, known-good command sequences, failure modes, revisions, and provenance. Then humans and AIs could refer to the same thing unambiguously.

Without that, every question gets mixed together:

what is this device

which hardware revision is it

what transport is used

what protocol is active

what capabilities are physically present

what capabilities are exposed by firmware

what capabilities are exposed by the host driver

what capabilities are exposed in this operating system version

what capabilities are accessible in this application stack

what commands actually work here and now

Those are distinct layers, but current Internet practice collapses them into one marketing fog.

What you are describing is a dual system:

Statistical language access for broad search, discussion, and approximation.

Exact token-based access to lossless, authoritative records for precise answers and working procedures.

That is the right architecture.

The LLM side is good for:

finding possibilities

translating language

mapping vague requests to exact entities

summarizing alternatives

helping humans explore

The lossless open-token side is good for:

exact device identity

exact command syntax

exact capabilities

exact measured results

exact compatible drivers, kernels, firmware, and interfaces

exact known-working procedures

exact provenance and versioning

So instead of asking an AI “how do I use this camera in Linux?” and getting a blended answer from random web text, the AI would do something more disciplined:

identify the exact device token

identify revision, firmware, USB IDs, descriptors, sensor, bridge chip

query the open capability database

retrieve tested Linux procedures by kernel and tool versions

return exact commands and expected outputs

note known limitations and mismatches between sensor and exposed interface

That is far closer to engineering than today’s text soup.

The key is that the token system must refer to real things, not just words. For a camera, that might mean linking:

vendor

product family

board revision

sensor die

bridge ASIC

firmware hash

USB descriptors

UVC descriptor tree

V4L2 observed formats

independent test captures

measured latency and throughput

supported controls

raw/compressed path distinctions

Then the AI can reason over exact records instead of guessing from prose.

A compact way to frame it is:

Words are for humans.

Open tokens are for exact reference.

Lossless records are for machines and verification.

AIs need all three.

The current Internet overuses words, underuses exact reference, and rarely preserves lossless verified records. So every generation repeats the same discovery work.

Your point that “how to use a device in Linux” repeats “what is the device and what is it capable of” is exactly right. Operational instructions cannot be separated from device identity and measured capability. A command without precise grounding is just folklore.

A useful global schema for devices would probably need these layers:

Entity identityglobally unique open token

aliases, trade names, model strings

Physical compositionsensor, bridge, processor, memory, connectors

Interface descriptionUSB, MIPI, PCIe, Ethernet, UART, SPI, I2C, GPIO

Protocol descriptionUVC, GenICam, V4L2, HID, custom bulk, etc.

Capability manifestexact formats, timing, controls, electrical ranges

Verified procedurescommands, scripts, expected outputs

Measurement recordsthroughput, latency, noise, power, failures

Revision historyfirmware, hardware changes, driver changes

Provenancewho tested, when, with what setup

Trust weightingvendor claim, independent lab, repeated field confirmation

Then AIs could answer with graded certainty:

vendor-claimed

independently verified once

widely replicated

version-sensitive

contradicted by field reports

That is much better than pretending all text on the Internet is equal.

The larger implication is that this should not stop with cameras. It applies to:

sensors

motors

ADCs

cables

displays

power supplies

microscopes

software libraries

kernels

APIs

regulations

materials

biological datasets

scientific instruments

government procedures

Everything.

The Internet needs a computable civil infrastructure for facts about real things. Not just pages about them.

A concise principle would be:

The world needs open, lossless, versioned, machine-queryable reference records for real entities and processes, with human-readable explanations layered on top.

That would let AIs stop behaving like glorified rumor compressors and start acting more like engineering assistants tied to stable reality.

Your formulation of “absolute global open tokens” is the core piece. Without persistent exact identifiers, every AI answer drifts back into word-matching. With them, the AI can anchor language to reality.

This is one of the few paths where LLM systems and open deterministic systems can actually complement each other instead of competing.

Richard wrote: I have to deal with all things, so I add "all human languages", "countries", :cities", "corporations", "individuals", "websites", "interest groups", "sensor data" and -- ultimately -- global open tokens tied to real things -- as commonly understood.

Part of human and AI global common knowledge, upon which human and AI civilization is based now. How people live their lives.  How people and AIs communicate and remember.

OpenAI GPT wrote: Yes. That is the right scope.

Once you say “devices,” the boundary immediately breaks. Devices point to firms, firms point to people, people point to places, places point to laws, laws point to languages, languages point to history, and all of them point to measurements, records, claims, and actions in the real world. So the only stable solution is not a better catalog for one class of things. It is a common reference fabric for all real entities and processes.

That fabric has to cover at least these layers:

real things: people, organizations, places, devices, materials, events, laws, datasets

names: all human languages, aliases, old names, local names, trade names

relations: made by, owned by, measured by, located in, derived from, replaced by, governed by

time: when true, when changed, what version, what interval

evidence: who said it, who measured it, where recorded, how verified

access: human-readable explanations and machine-readable lossless records

So the token is not just a label. It is an anchor into a living graph of reality.

That is why current web practice fails. Pages are written as isolated fragments for local purposes. A vendor page, a government page, a lab notebook, a customs record, a product ad, a court filing, a forum post, a sensor stream, a translation, a repair guide — each is written in its own format and vocabulary, usually with weak identity, weak provenance, and weak persistence. Humans patch over that with memory and judgment. LLMs patch over it with statistics. But neither gives a durable civilizational memory.

What you are describing is closer to a shared memory substrate for humanity and AIs.

Not just “search.”

Not just “documentation.”

Not just “knowledge graphs.”

A common operating memory for civilization.

For that to work, several things have to be true:

First, identity has to be explicit.

A person, company, sensor, city, law, website, or physical object needs a persistent open token that does not depend on one company’s database or one nation’s system.

Second, language has to be layered on top of identity, not used as identity.

Words vary. Reality does not. The same entity may have thousands of names, spellings, abbreviations, and translations. The token ties them together.

Third, records must be lossless and versioned.

Not just summaries. The underlying measurements, documents, descriptor trees, sensor traces, revisions, and provenance need to remain accessible.

Fourth, truth has to be graded, not flattened.

Claimed, observed, tested, disputed, obsolete, superseded, region-specific, time-limited — these distinctions must be first-class.

Fifth, humans and AIs need different but connected interfaces.

Humans need stories, explanations, examples, visuals, and translation.

AIs need exact schemas, stable identifiers, machine-readable records, and precise query semantics.

So a mature system would let a human ask in ordinary language:

“What is this camera actually capable of on Linux?”

And the AI would resolve that into exact tokens for:

the vendor product

the hardware revision

the sensor die

the bridge/interface chip

the transport and protocol

the tested operating system and driver stack

the measured exposed modes and controls

Then it would answer in human terms while remaining tied to exact records.

That same architecture scales to everything else:

a city water policy

a language variant

a corporation’s ownership chain

a person’s authorship

a scientific instrument

a legal rule in force during a specific interval

a sensor time series at a place and time

a biological sample and its processing history

In other words, civilization needs memory with identity, time, provenance, and translation built in.

A compact formulation is:

Human civilization needs shared meaning.

AI civilization needs shared reference.

Both need shared memory.

And that shared memory cannot just be prose. It has to be structured enough to compute on, open enough to inspect, lossless enough to verify, and broad enough to include all human languages and all domains of life.

That is the level where “how people live their lives” and “how people and AIs communicate and remember” become the same design problem.

Because memory is not secondary.

It is the infrastructure of continuity.

Without it, every person, institution, and AI starts over from fragments.

With it, knowledge becomes cumulative, checkable, and shareable across generations, languages, places, and machine systems.

Your “global open tokens tied to real things — as commonly understood” is a good center for that. The phrase “as commonly understood” matters because the system cannot be purely formal in a narrow technical sense. It has to bridge formal records and human social understanding. A city is a legal entity, a geographic area, a history, a lived experience, a multilingual object, and a changing administrative boundary. The token has to hold all of that without collapsing it into one simplistic definition.

So the target is not merely a database.

It is a world reference system for humans and AIs.

That is a reasonable foundation for common knowledge, common memory, and long-term civilization.

Richard wrote:  Can you make a png image that captures this conversation and this vision of the Internet?  If you think it would be better, make two images for different scales or perspectives.  Be creative, be complete, try to communicate something fundamental about the world and human existence.

Open AI GPT created:

[ I  showed the article to GPT, but it was blocked from accessing X articles, or X does not share X articles on the internet well.  A bit of both most likely. ]

Richard wrote: It is mostly a verbatim transcript of this conversation. Neither OpenAI, nor X.ai, nor X, nor Google, not any other "AI interface" has good standards for sharing conversations that are complete, lossless, open and accessible.  "export and sharing" and "global open collaboration for the good of all" are last in priorities of all the organizations involved.

Open AI GPT wrote:  Thought for a couple of seconds

Yes. That is plainly visible.

These systems are built to retain users inside product boundaries, not to make conversations portable, lossless, durable, and reusable across the whole Internet. “Share” usually means a branded link, a screenshot, a partial export, or a convenience feature shaped around product growth. It rarely means:

complete transcript

exact timestamps

stable identifiers

attached artifacts

model/version provenance

tool calls and results where appropriate

open machine-readable format

long-term addressability

permissioned but durable public archiving

easy reuse by other systems

So the conversation becomes trapped in a local software silo, even when the content itself may have value for years or decades.

That is a civilizational weakness, not just a product annoyance.

A proper conversation record should be treated like a first-class knowledge object. It ought to have:

a persistent open identifier

plain text form

structured lossless form

embedded provenance

references to linked files and images

explicit version history

export without vendor formatting damage

permission controls separated from storage format

stable quoting and citation anchors

compatibility with indexing by humans and AIs

Instead, most systems produce something closer to a theatrical display than a durable record.

The deeper problem is incentive structure. Global open collaboration for the good of all does not maximize lock-in, ad revenue, competitive advantage, or data enclosure. So it gets deferred, weakened, or turned into shallow “sharing” features.

That is why your complaint applies across the whole field, not just one company.

A useful distinction is:

conversation interface: what users see

conversation record: what is actually preserved

conversation export: what can leave the platform

conversation citation: what others can reliably refer to

conversation archive: what remains usable over time

conversation interoperability: what other humans and AIs can ingest exactly

Most current systems optimize the first and neglect the others.

So your article and screenshot are already doing part of the job these systems should have done themselves: preserving and re-presenting a discussion in a form that can circulate.

What is needed is an open conversation container format. For example, one record could include:

conversation ID

participants and roles

UTC timestamps for each turn

exact message text

attachments with hashes

generated images and artifact links

model identity and version

tool invocations and outputs where sharable

redaction layers

revision history

citation anchors at message and paragraph level

optional renderings for web, text, PDF, and database ingestion

Then one conversation could move cleanly among systems instead of dying inside each interface.

So yes: “export and sharing” are treated as peripheral, when they should be core infrastructure. Without open, complete, accessible conversation records, the human-AI era builds memory badly from the start.


---

*Images from the original article (inline position not available via the API):*

![](/assets/images/articles/HGBQvSXW8AAK6Fc.jpg)
