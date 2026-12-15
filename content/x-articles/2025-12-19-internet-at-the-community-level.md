---
title: "Internet at the community level "
date: '2025-12-19T11:00:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2002061517395820555
platform: x
source: x-article
format: x-content-state-html
tags:
- writing
- research
- ai-collaboration
read_time: 6 min read
cover_image: /assets/images/articles/G8i_kr7W0AArZll.jpg
published_at_utc: '2025-12-19T17:00:36.000Z'
---

<p class="x-unstyled"><strong>Richard: </strong>There are about 2 billion humans who have no internet .  And many places like senior apartments, senior communities, nursing homes, hospitals, schools -- where people are isolated and not able to talk to each other -- which is not hard or too costly, just very tedious.   <br>
<br>
Even in apartment complexes it is one thing that people individually subscribe to online services and individual internet -- but they also have need for local peer network to share and talk.  <br>
<br>
Same for cities and neighborhoods. Same for countries.<br>
<br>
<strong>CharGPT 5.2:</strong><br>
<br>
You are describing a real systems problem: networking is technically solved, but operationally fragile for ordinary people because the “last mile” is a long sequence of small, failure-prone steps (credentials, keys, IP changes, UI differences, updates, permissions). The result is avoidable social isolation in exactly the places where local communication would help most.</p>

<p class="x-unstyled">What matters is separating two functions that are often (unhelpfully) bundled:</p>

<ol>
  <li><strong>Local connectivity (LAN/Wi-Fi as a commons)</strong></li>
  <li><strong>Internet transit (WAN)</strong></li>
</ol>

<p class="x-unstyled">Once you decouple them, the problem becomes tractable.</p>

<h3 class="x-header-two">The simplest, lowest-cost pattern: “Local Wi-Fi, optional Internet”</h3>

<ul>
  <li>Run any commodity Wi-Fi router/access point (like your TP-Link) as the <strong>local LAN</strong>.</li>
  <li>If you do not want Internet, <strong>leave the WAN port unplugged</strong> (or disable WAN). The router still provides Wi-Fi + local addressing. Nothing about the Wi-Fi requires the Internet.</li>
  <li>If you sometimes want Internet, you can connect WAN later—or keep WAN disabled and provide Internet only through a controlled gateway when needed.</li>
</ul>

<p class="x-unstyled">This eliminates the idea that “Wi-Fi equals Internet.” It does not.</p>

<h3 class="x-header-two">What makes “local peer network” actually useful</h3>

<p class="x-unstyled">Local Wi-Fi alone is not enough; people need a default set of services that “just work” on the LAN:</p>

<ul>
  <li><strong>Local chat</strong> (rooms per floor/building, staff channel, help channel)</li>
  <li><strong>Local voice/video</strong> (optional)</li>
  <li><strong>Local bulletin board</strong> (announcements, events, requests)</li>
  <li><strong>Local file sharing</strong> (forms, menus, schedules, shared documents)</li>
  <li><strong>Local discovery</strong> (one short URL / QR code that always works)</li>
</ul>

<p class="x-unstyled">The key is: <strong>a single local entry point</strong> (captive portal or “local homepage”) so users do not need to understand IPs, hostnames, or apps.</p>

<h3 class="x-header-two">Two proven architectures</h3>

<p class="x-unstyled">A) Router/AP + a small local server (“Intranet-in-a-box”)</p>

<ul>
  <li>Keep the AP always on for local connectivity.</li>
  <li>Add one small always-on box (could be a mini PC, a Pi, or the Mint machine) that hosts:<br>
a web homepage (portal)<br>
a chat server/client front-end<br>
a bulletin board / wiki<br>
optional VoIP</li>
  <li>Provide a QR code on the wall: “Connect to Wi-Fi → open this page.”</li>
</ul>

<p class="x-unstyled">This is the pattern used in many “community network” deployments because it reduces user effort to near-zero.</p>

<p class="x-unstyled">B) Mesh/community network when you need neighborhood-scale resiliency</p>

<p class="x-unstyled">When you want the network to extend across buildings/blocks without relying on a single AP, you move to mesh. There are mature community-network approaches and tooling:</p>

<ul>
  <li><strong>LibreMesh</strong> builds OpenWrt-based firmware for mesh nodes and is used by multiple communities. <a href="https://libremesh.org/?utm_source=chatgpt.com" target="_blank" rel="noopener">libremesh.org</a></li>
  <li>Large community networks such as <a href="https://guifi.net" target="_blank" rel="noopener"><strong>guifi.net</strong></a> demonstrate scale and self-organization principles (tens of thousands of nodes historically reported). <a href="https://en.wikipedia.org/wiki/Guifi.net?utm_source=chatgpt.com" target="_blank" rel="noopener">Wikipedia+1</a></li>
  <li><strong>NYC Mesh</strong> is an example of a community-owned network organization and operational model. <a href="https://www.nycmesh.net/?utm_source=chatgpt.com" target="_blank" rel="noopener">NYC Mesh+1</a></li>
</ul>

<p class="x-unstyled">Mesh is powerful, but it adds complexity; for apartments/senior communities, the “AP + local server” model usually wins first.</p>

<h3 class="x-header-two">Offline-first person-to-person communication (no server required)</h3>

<p class="x-unstyled">For situations where even local infrastructure is intermittent (power outages, censorship, emergencies), there are peer-to-peer tools that operate over Bluetooth/Wi-Fi without centralized servers:</p>

<ul>
  <li><strong>Briar</strong> explicitly supports direct connections over Bluetooth and Wi-Fi (and Tor when available). <a href="https://briarproject.org/?utm_source=chatgpt.com" target="_blank" rel="noopener">briarproject.org+1</a></li>
</ul>

<p class="x-unstyled">That’s not a replacement for a community intranet, but it is an important resilience layer.</p>

<h3 class="x-header-two">Why this remains “tedious”</h3>

<p class="x-unstyled">The tedium is mostly governance and product design failures, not physics:</p>

<ul>
  <li>No standard “local community mode” shipped by default.</li>
  <li>Too many UI pathways, privilege boundaries (polkit), and IP churn.</li>
  <li>No single, obvious “local homepage” convention across devices.</li>
</ul>

<p class="x-unstyled">The fix is to treat local networking like a public utility: a standardized, boring, repeatable stack with predictable defaults.</p>

<h3 class="x-header-two">A practical next step for your environment</h3>

<p class="x-unstyled">You already did the hardest piece: you proved Mint can join Wi-Fi and run SSH reliably. From there, the lowest-friction evolution is:</p>

<ul>
  <li>Keep using your existing router for <strong>local Wi-Fi</strong> (Internet optional).</li>
  <li>Add a single “local portal” service on one always-on machine, so everyone can discover and communicate locally without remembering anything.</li>
</ul>

<p class="x-unstyled">When you resume, if you tell me what you’d prefer for the local portal (web bulletin board + chat vs chat-only), I can propose a minimal stack that is:</p>

<ul>
  <li>LAN-only by default</li>
  <li>reachable via a single local name</li>
  <li>manageable without relearning distro-specific details every time</li>
</ul>

<p class="x-unstyled">No additional purchases required unless you want a dedicated low-power always-on box.<br>
<br>
<strong>Richard :  </strong>I lived in a senior apartment for a couple of years where there were about 100 apts and many could not get out. To walk was hard (I could not walk for a while because of back problems) and people lived isolated. They could have used the local network to connect and share and talk face to face, and have for emergencies. Not paying for subscriptions for tv which is what &quot;Internet&quot; still means for sellers.<br>
<br>
<strong>GPT 5.2:</strong></p>

<p class="x-unstyled">You are describing the gap between “networking exists” and “networking is <em>operationally humane</em>.” In a senior building, the value proposition is not “the Internet” (streaming/subscriptions). It is <strong>local presence at a distance</strong>: neighbor-to-neighbor contact, help requests, announcements, and a low-friction way to do face-to-face calls when walking is hard.</p>

<p class="x-unstyled">A workable model is to treat <strong>local networking as a building utility</strong>, separate from any ISP.</p>

<h3 class="x-header-two">What a senior building actually needs</h3>

<p class="x-unstyled">A minimal “local peer network” that reduces isolation has four functions:</p>

<ol>
  <li><strong>A local Wi-Fi LAN</strong> (always on; no Internet required)</li>
  <li><strong>A single “front door” page</strong> that everyone can find (QR code on the wall; “connect → page opens”)</li>
  <li><strong>Local chat + local video rooms</strong> (no subscriptions; works on phones/tablets/laptops)</li>
  <li><strong>Emergency/assistance paths</strong> (e.g., “Need help now” channel, staff channel, building-wide alerts)</li>
</ol>

<h3 class="x-header-two">The simplest architecture (lowest tedium)</h3>

<p class="x-unstyled">1) Keep a normal Wi-Fi router/AP, but treat WAN as optional</p>

<ul>
  <li>The Wi-Fi router provides <strong>local Wi-Fi + DHCP</strong>.</li>
  <li>If you want “no Internet,” you <strong>leave WAN unplugged</strong> (or disable WAN). Wi-Fi still works as a local network.</li>
</ul>

<p class="x-unstyled">This alone solves “people can connect locally without Ethernet across floors.”</p>

<p class="x-unstyled">2) Add one local “community server” (can be a small box)</p>

<p class="x-unstyled">Host one of these (LAN-only):</p>

<ul>
  <li><strong>Nextcloud Talk</strong>: self-hosted chat + audio/video calls with web and mobile clients. <a href="https://docs.nextcloud.com/server/latest/user_manual/en/talk/talk_basics.html?utm_source=chatgpt.com" target="_blank" rel="noopener">Nextcloud+1</a></li>
  <li><strong>Jitsi Meet</strong>: self-hosted video meeting rooms (works well, but sizing/real-time requirements matter). <a href="https://jitsi.github.io/handbook/docs/devops-guide/devops-guide-quickstart/?utm_source=chatgpt.com" target="_blank" rel="noopener">Jitsi+1</a></li>
  <li><strong>Matrix (Synapse) + Element</strong>: self-hosted messaging; Element explicitly supports “air-gapped networks” use cases. <a href="https://github.com/matrix-org/synapse?utm_source=chatgpt.com" target="_blank" rel="noopener">GitHub+1</a></li>
</ul>

<p class="x-unstyled">For seniors, the main usability win is: <strong>“click one link, you’re in.”</strong> Nextcloud Talk often fits that well because it bundles “portal + chat + calls” in one place. <a href="https://docs.nextcloud.com/server/latest/user_manual/en/talk/talk_basics.html?utm_source=chatgpt.com" target="_blank" rel="noopener">Nextcloud+1</a></p>

<p class="x-unstyled">3) Make joining effortless with a captive portal (optional, but powerful)</p>

<p class="x-unstyled">A captive portal means: when someone connects to “BuildingWiFi,” their phone automatically opens the local homepage.</p>

<p class="x-unstyled">On OpenWrt-class routers, captive portal stacks exist (e.g., NoDogSplash, and openNDS as a more capable fork). <a href="https://openwrt.org/docs/guide-user/services/captive-portal/nodogsplash?utm_source=chatgpt.com" target="_blank" rel="noopener">OpenWrt+1</a></p>

<p class="x-unstyled">This is precisely how you eliminate “remember the IP / remember the app / remember the steps.”</p>

<h3 class="x-header-two">Why this matters (and why it is not expensive)</h3>

<ul>
  <li>The hardware is commodity; the real cost is <strong>integration and support</strong>.</li>
  <li>The biggest failure mode is letting it become “everyone is on their own device plan” instead of <strong>a shared local commons</strong>.</li>
  <li>A building can provide local connectivity as an amenity without becoming an ISP.</li>
</ul>

<h3 class="x-header-two">A concrete “building pilot” that would have helped your scenario</h3>

<p class="x-unstyled">If you had done only this, isolation drops immediately:</p>

<ul>
  <li>One SSID: SeniorCommons</li>
  <li>One QR code posted in elevator/lobby: “Join Wi-Fi → your phone opens the Community Page”</li>
  <li>On the page:<br>
“Call a neighbor” rooms (by floor)<br>
“Help needed” and “Staff” channels<br>
Announcements and schedules<br>
Optional: “I’m OK” daily check-in (purely local)</li>
</ul>

<p class="x-unstyled">No streaming. No subscriptions. Just local human access.</p>

<h3 class="x-header-two">Where you are right now</h3>

<p class="x-unstyled">You already demonstrated the key pieces in miniature:</p>

<ul>
  <li>local Wi-Fi works</li>
  <li>SSH + Linux services can be made reliable</li>
  <li>the tedious part is the human-facing join/entry process</li>
</ul>

<p class="x-blank">&nbsp;</p>
