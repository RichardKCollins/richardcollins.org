---
title: "Internet at the community level"
date: '2025-12-19T11:00:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2002061517395820555
platform: x
source: x-article
tags:
- writing
- research
- ai-collaboration
read_time: 6 min read
cover_image: /assets/images/articles/G8i_kr7W0AArZll.jpg
published_at_utc: '2025-12-19T17:00:36.000Z'
---

*Originally published on [X](https://x.com/RichardKCollin2/status/2002061517395820555) on 2025-12-19*

---

![Article cover image](/assets/images/articles/G8i_kr7W0AArZll.jpg)

# Internet at the community level

6 min read

Richard: There are about 2 billion humans who have no internet .  And many places like senior apartments, senior communities, nursing homes, hospitals, schools -- where people are isolated and not able to talk to each other -- which is not hard or too costly, just very tedious.

Even in apartment complexes it is one thing that people individually subscribe to online services and individual internet -- but they also have need for local peer network to share and talk.

Same for cities and neighborhoods. Same for countries.

CharGPT 5.2:

You are describing a real systems problem: networking is technically solved, but operationally fragile for ordinary people because the “last mile” is a long sequence of small, failure-prone steps (credentials, keys, IP changes, UI differences, updates, permissions). The result is avoidable social isolation in exactly the places where local communication would help most.

What matters is separating two functions that are often (unhelpfully) bundled:

Local connectivity (LAN/Wi-Fi as a commons)

Internet transit (WAN)

Once you decouple them, the problem becomes tractable.

The simplest, lowest-cost pattern: “Local Wi-Fi, optional Internet”

Run any commodity Wi-Fi router/access point (like your TP-Link) as the local LAN.

If you do not want Internet, leave the WAN port unplugged (or disable WAN). The router still provides Wi-Fi + local addressing. Nothing about the Wi-Fi requires the Internet.

If you sometimes want Internet, you can connect WAN later—or keep WAN disabled and provide Internet only through a controlled gateway when needed.

This eliminates the idea that “Wi-Fi equals Internet.” It does not.

What makes “local peer network” actually useful

Local Wi-Fi alone is not enough; people need a default set of services that “just work” on the LAN:

Local chat (rooms per floor/building, staff channel, help channel)

Local voice/video (optional)

Local bulletin board (announcements, events, requests)

Local file sharing (forms, menus, schedules, shared documents)

Local discovery (one short URL / QR code that always works)

The key is: a single local entry point (captive portal or “local homepage”) so users do not need to understand IPs, hostnames, or apps.

Two proven architectures

A) Router/AP + a small local server (“Intranet-in-a-box”)

Keep the AP always on for local connectivity.

Add one small always-on box (could be a mini PC, a Pi, or the Mint machine) that hosts:

a web homepage (portal)

a chat server/client front-end

a bulletin board / wiki

optional VoIP

Provide a QR code on the wall: “Connect to Wi-Fi → open this page.”

This is the pattern used in many “community network” deployments because it reduces user effort to near-zero.

B) Mesh/community network when you need neighborhood-scale resiliency

When you want the network to extend across buildings/blocks without relying on a single AP, you move to mesh. There are mature community-network approaches and tooling:

LibreMesh builds OpenWrt-based firmware for mesh nodes and is used by multiple communities. libremesh.org

Large community networks such as guifi.net demonstrate scale and self-organization principles (tens of thousands of nodes historically reported). Wikipedia+1

NYC Mesh is an example of a community-owned network organization and operational model. NYC Mesh+1

Mesh is powerful, but it adds complexity; for apartments/senior communities, the “AP + local server” model usually wins first.

Offline-first person-to-person communication (no server required)

For situations where even local infrastructure is intermittent (power outages, censorship, emergencies), there are peer-to-peer tools that operate over Bluetooth/Wi-Fi without centralized servers:

Briar explicitly supports direct connections over Bluetooth and Wi-Fi (and Tor when available). briarproject.org+1

That’s not a replacement for a community intranet, but it is an important resilience layer.

Why this remains “tedious”

The tedium is mostly governance and product design failures, not physics:

No standard “local community mode” shipped by default.

Too many UI pathways, privilege boundaries (polkit), and IP churn.

No single, obvious “local homepage” convention across devices.

The fix is to treat local networking like a public utility: a standardized, boring, repeatable stack with predictable defaults.

A practical next step for your environment

You already did the hardest piece: you proved Mint can join Wi-Fi and run SSH reliably. From there, the lowest-friction evolution is:

Keep using your existing router for local Wi-Fi (Internet optional).

Add a single “local portal” service on one always-on machine, so everyone can discover and communicate locally without remembering anything.

When you resume, if you tell me what you’d prefer for the local portal (web bulletin board + chat vs chat-only), I can propose a minimal stack that is:

LAN-only by default

reachable via a single local name

manageable without relearning distro-specific details every time

No additional purchases required unless you want a dedicated low-power always-on box.

Richard :  I lived in a senior apartment for a couple of years where there were about 100 apts and many could not get out. To walk was hard (I could not walk for a while because of back problems) and people lived isolated. They could have used the local network to connect and share and talk face to face, and have for emergencies. Not paying for subscriptions for tv which is what "Internet" still means for sellers.

GPT 5.2:

You are describing the gap between “networking exists” and “networking is operationally humane.” In a senior building, the value proposition is not “the Internet” (streaming/subscriptions). It is local presence at a distance: neighbor-to-neighbor contact, help requests, announcements, and a low-friction way to do face-to-face calls when walking is hard.

A workable model is to treat local networking as a building utility, separate from any ISP.

What a senior building actually needs

A minimal “local peer network” that reduces isolation has four functions:

A local Wi-Fi LAN (always on; no Internet required)

A single “front door” page that everyone can find (QR code on the wall; “connect → page opens”)

Local chat + local video rooms (no subscriptions; works on phones/tablets/laptops)

Emergency/assistance paths (e.g., “Need help now” channel, staff channel, building-wide alerts)

The simplest architecture (lowest tedium)

1) Keep a normal Wi-Fi router/AP, but treat WAN as optional

The Wi-Fi router provides local Wi-Fi + DHCP.

If you want “no Internet,” you leave WAN unplugged (or disable WAN). Wi-Fi still works as a local network.

This alone solves “people can connect locally without Ethernet across floors.”

2) Add one local “community server” (can be a small box)

Host one of these (LAN-only):

Nextcloud Talk: self-hosted chat + audio/video calls with web and mobile clients. Nextcloud+1

Jitsi Meet: self-hosted video meeting rooms (works well, but sizing/real-time requirements matter). Jitsi+1

Matrix (Synapse) + Element: self-hosted messaging; Element explicitly supports “air-gapped networks” use cases. GitHub+1

For seniors, the main usability win is: “click one link, you’re in.” Nextcloud Talk often fits that well because it bundles “portal + chat + calls” in one place. Nextcloud+1

3) Make joining effortless with a captive portal (optional, but powerful)

A captive portal means: when someone connects to “BuildingWiFi,” their phone automatically opens the local homepage.

On OpenWrt-class routers, captive portal stacks exist (e.g., NoDogSplash, and openNDS as a more capable fork). OpenWrt+1

This is precisely how you eliminate “remember the IP / remember the app / remember the steps.”

Why this matters (and why it is not expensive)

The hardware is commodity; the real cost is integration and support.

The biggest failure mode is letting it become “everyone is on their own device plan” instead of a shared local commons.

A building can provide local connectivity as an amenity without becoming an ISP.

A concrete “building pilot” that would have helped your scenario

If you had done only this, isolation drops immediately:

One SSID: SeniorCommons

One QR code posted in elevator/lobby: “Join Wi-Fi → your phone opens the Community Page”

On the page:

“Call a neighbor” rooms (by floor)

“Help needed” and “Staff” channels

Announcements and schedules

Optional: “I’m OK” daily check-in (purely local)

No streaming. No subscriptions. Just local human access.

Where you are right now

You already demonstrated the key pieces in miniature:

local Wi-Fi works

SSH + Linux services can be made reliable

the tedious part is the human-facing join/entry process
