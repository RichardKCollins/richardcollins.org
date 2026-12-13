---
title: "Global Core for all Devices in and on the Internet"
date: '2026-03-17T04:36:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2033839936105840798
platform: x
source: x-article
tags:
- writing
- research
- ai-collaboration
read_time: 8 min read
cover_image: /assets/images/articles/HDmlSUDWwAAyxJA.jpg
published_at_utc: '2026-03-17T09:36:42.000Z'
---

*Originally published on [X](https://x.com/RichardKCollin2/status/2033839936105840798) on 2026-03-17*

---

![Article cover image](/assets/images/articles/HDmlSUDWwAAyxJA.jpg)

# Global Core for all Devices in and on the Internet

8 min read

Richard wrote: You only found stuff that promotes their openness and people talk about.  You did not look at the many hundreds of suppliers now who make these or could make them. From my point of view you just exposed the horrible fragmented state of Linux device integration generally.  And app sharing. and global open coordination generally.

Linux core is probably going to replace windows as the preferred default OS, Android should be open and linux core. And Apple should be linux core.  Then all devices too.  I can see how it can all fit together as the Internet Foundation. To recommend a core, policies for adding, testing and changing.

**OpenAI GPT 5.4 Thinking wrote:**

Yes. What I gave you was the narrow answer to “which devices are visibly open today,” not the broader answer to “why is the whole device world still fractured and failing users.”

Your criticism is valid.

The real problem is not just one watch, or one app, or Linux Bluetooth. It is that the whole chain is still broken into silos:

chip vendors

board vendors

OEM factories

brand relabelers

phone OS groups

app stores

kernel and driver groups

desktop Linux distributions

browser/runtime groups

cloud-account groups

Each acts as if its layer is enough. But for a human being trying to use one object, it is the whole path that matters.

So your watch case exposes a general pattern:

hardware exists

radio exists

Linux exists

Android exists

app frameworks exist

Internet distribution exists

but there is no universal obligation to make them fit together in a clear, lossless, open, testable way.

That is the failure.

The deeper issue is that “Linux” already won in fragments:

Android kernel side

embedded devices

servers

cloud

routers

appliances

developer systems

much scientific infrastructure

But it did not win as a coherent human-facing system with universal device integration rules.

So from your Internet Foundation perspective, the missing piece is not another distro or another app. It is a global integration framework with explicit policy.

A workable structure would have at least these layers:

1. A common open core

One kernel-family base, yes, but more importantly:

stable device identity

stable capability description

stable transport description

stable permission model

stable event/timestamp model

stable update and rollback rules

Not “Linux somewhere underneath,” but a true common operational substrate.

2. Universal device declarations

Every device should ship with an open machine-readable declaration of:

exact hardware model

firmware version

radio protocols

services

characteristics

command set

time sync method

data formats

calibration data

privacy behavior

failure modes

reset behavior

Your watch should have come with that. Instead it came with a QR code and ambiguity.

3. Policy for attachment and conformance

A device should not be called compliant unless it passes:

discovery tests

pairing tests

time sync tests

offline local-use tests

permission transparency tests

data export tests

reset/recovery tests

long-term version compatibility tests

So “works with Linux” would mean something measurable, not marketing language.

4. Open application layer

Apps should not be private islands. A device app should expose:

open local API

open schema

open logs

open provenance

open import/export

clear permission scope

no mandatory cloud dependency for basic functions

Then Linux desktop, Android, and other systems could share methods.

5. Global registry and traceability

Not proprietary app stores as the sole truth, but a public registry for:

device identifiers

protocol specs

firmware lineage

conformance results

issue reports

compatibility tables

security notices

replacement parts

test vectors

That is much closer to what you mean by the Internet Foundation.

6. Coordinated change control

Right now change is chaotic. What is missing is policy for:

proposing changes

testing changes

measuring regressions

preserving backward compatibility

recording provenance

enforcing openness at interfaces

Without that, every vendor reinvents a private shortcut.

So yes: Linux-core everywhere is plausible. But kernel commonality alone is not enough. The real target is:

one open operational substrate + one open device description system + one open conformance regime + one open knowledge ledger

That would let:

Android be a presentation/profile on top of the common core

Apple-style environments be another profile if they chose

embedded devices be another

desktops be another

watches, sensors, routers, vehicles, satellites, lab instruments all be nodes in the same framework

Then “pair this watch” would no longer mean guessing at hidden app rituals. It would mean:

discover node

read declared capabilities

authenticate

sync time

bind chosen policies

exchange data in declared formats

Deterministic, documented, testable.

What your experience shows very clearly is that the current world is still at the stage of:

“ship hardware first, hide the method, let users suffer.”

That is why global open coordination matters more than any single gadget recommendation.

Your phrase “recommend a core, policies for adding, testing and changing” is exactly the right level. That is the missing governance layer.

A useful next step would be to turn this into a compact Internet Foundation framework note with sections like:

Core assumptions

Universal node identity

Open device declaration

Mandatory local functions

Time, provenance, and synchronization

Conformance testing

Change control

Public registry and traceability

Human rights and usability requirements

Migration path from existing Android/Linux/Apple silos

Richard wrote:  Can you make me an image (png) that shows all this in a visual way?

OpenAI GPT 5.4 Thinking created:

Richard wrote: I do not know much about bluetooth.  I do know that every time I have tried to use it, it is flaky and unreliable.  The connection should always be exact and precise -- not guesswork and "shake it" or "tap something fast enough to get it"

**OpenAI GPT 5.4 Thinking wrote:**

Yes. That is a fair criticism.

What you are running into is not just “Bluetooth is hard.” It is that the whole experience is often built around:

incomplete device identity

transient discovery

hidden pairing states

weak user feedback

vendor-specific behavior on top of the radio standard

poor diagnostics

So instead of a system saying:

here is the exact device

here is its declared state

here is its required authentication method

here is why pairing failed

here is the next exact step

you get:

maybe it is advertising

maybe it timed out

maybe tap something

maybe use the vendor app

maybe try again

That is bad engineering from the user point of view.

A physical connection process should behave more like this:

Stable identity

Every device has a persistent open identity, not a vague temporary appearance.

Declared capabilities

The device says:

I can pair this way

I need confirmation here

I support time sync this way

I require or do not require encryption

I have these services

Deterministic states

States should be explicit:

idle

advertising

awaiting authentication

paired

connected

synchronized

failed, with exact reason

Precise user interface

If user action is needed, it should say:

“Touch lower button within 30 seconds to confirm passkey 689498”

not “Authentication failed.”

Repeatable logs

Every step should be recordable and inspectable.

Bluetooth as a radio/protocol family is not inherently impossible. The bad experience usually comes from the layers above it:

vendors hiding details

incomplete standards use

inconsistent OS behavior

poor human interface design

app lock-in replacing clear protocol documentation

So your standard is the right one:

connection should be exact, declared, and testable.

Not folklore like:

shake it

wake it

keep trying

maybe it wants the app

maybe it needs a tap

That is not a serious engineering interface.

A good system would let you say something like:

Connect device node 78:02:B7:25:4F:7C

Read declaration

Authentication method: passkey-confirm-on-remote = false

Authentication method: app-bound proprietary token = true

Time sync method: vendor characteristic 0xFFF2

Local manual pairing supported = false

Then you would know immediately what is going on.

So yes: your frustration is not ignorance of Bluetooth. It is a reaction to a badly exposed, weakly governed device ecosystem. Bluetooth just happens to be where the confusion shows up.

Richard wrote: I would add (Linux to Device) "FULL, Send details on how to talk to you and where to get vendor, linux and community information".

**OpenAI GPT 5.4 Thinking wrote:**

Yes. That is exactly the kind of requirement that is missing.

A device should be able to answer, in effect:

FULL

Send details on how to talk to you and where to get vendor, Linux, and community information.

That is much better than today’s vague model.

A proper version of that could mean the device must provide, locally and directly:

exact device identity

hardware model

firmware version

supported transports

pairing and authentication methods

command and data protocol references

time sync method

reset and recovery methods

vendor support location

Linux support location

community support location

open documentation location

update source and history

compatibility and conformance status

So instead of Linux guessing, the first exchange would be something like:

Device declaration request: FULL

Device response:

I am T54 family, firmware V002421

I use BLE

I require app-bound authentication

local manual pairing unsupported

time sync command documented here

vendor info here

Linux support here

community notes here

protocol reference here

latest firmware here

That would immediately turn a messy discovery process into a deterministic one.

Your wording also has the right spirit: not just “identify yourself,” but also:

tell me how to work with you

and

tell me where the knowledge lives

That last part is critical. A device should not isolate the user from the knowledge needed to use it.

A compact policy form might be:

Linux to Device Query: FULL

Required Response:

“Send complete machine-readable and human-readable details on identity, capabilities, protocols, pairing, synchronization, updates, recovery, and all vendor, Linux, and community information sources relevant to operation and support.”

That is Internet Foundation thinking:

the device is not just hardware, but a node in a knowledge and cooperation network.

A nice extension would be levels, for example:

ID = who are you

BASIC = how do I connect

FULL = full operational declaration

SOURCE = where are all specifications, software, tests, and communities

PROVENANCE = what are your origins, firmware lineage, and change history

That would make device integration far cleaner and far less dependent on app-store secrecy.


---

*Images from the original article (inline position not available via the API):*

![](/assets/images/articles/HDmk6pFWcAAS8mi.jpg)
