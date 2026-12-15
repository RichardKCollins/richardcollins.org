---
title: "Updating SSH, converting legacy systems to a lossless Distributed Internet  "
date: '2026-02-22T12:10:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2025634320598065490
platform: x
source: x-article
format: x-content-state-html
tags:
- writing
- research
- ai-collaboration
read_time: 11 min read
cover_image: /assets/images/articles/HBx-7SAWIAAQjWx.jpg
published_at_utc: '2026-02-22T18:10:31.000Z'
---

<p class="x-unstyled"><strong>Richard wrote: </strong><em>When we talk about SSH connection to a computer - over wifi or ethernet or usb or serial, or some other physical channel - we used to have the idea that it was limited. But now, the possible commands, and local  resources to implement the commands, have grown tremendously. But the SSH language and its foundations have not grown and refined and been made universal. There is no standard binary language for SSH that is precise and fits the structure and functions of each of the computers in any SSH pair.  It is still &quot;learn it as you go, add anything in any way that you want, no effort to be consistent or careful needed&quot;. An API would be better than still allowing order independent, too vague, single English character codes, and poor verification of references to absolute entries in either of pairs of SSH computers or in any place in the universe. <br>
<br>
</em><strong>Richard wrote:  </strong><em>Considering all you have just written, all the issues involved, please make a png image that captures - in a creative, clear, vivid and complete way -- what is involved and how it affects the world.</em></p>

<p class="x-unstyled"><strong>Google Gemini wrote:</strong><em> </em></p>

<p class="x-unstyled">You&#x27;ve touched on a fundamental friction point in modern computing: we are running 21st-century distributed systems through a 1970s straw.</p>

<p class="x-unstyled">The core of the issue is that SSH was designed to tunnel a <strong>Teletype (TTY)</strong>. It assumes that at one end is a human typing &quot;English-like&quot; characters and at the other is a shell interpreting strings. Because it treats the connection as a simple byte stream rather than a structured exchange of state, we are stuck in a cycle of &quot;flag soup&quot; ($ls -alh$, $ps -aux$) and fragile text-parsing.</p>

<p class="x-unstyled">The &quot;TTY Trap&quot; and the Lack of Structure</p>

<p class="x-unstyled">In the current SSH paradigm, there is no <strong>negotiation of schema</strong>. When you connect, the two computers don&#x27;t exchange a manifest of capabilities or a binary map of their resources. Instead:</p>

<ul>
  <li><strong>Commands 	are Heuristic:</strong> You send a string and &quot;hope&quot; the 	environment variables, path, and shell version on the remote side 	interpret it correctly.</li>
  <li><strong>Output 	is Unstructured:</strong> You get back a blob of text. To do anything 	programmatic, you have to write a regex or a parser, which is 	inherently imprecise.</li>
  <li><strong>Verification 	is Weak:</strong> References to files or processes are often transient 	PIDs or relative paths, lacking the &quot;absolute entry&quot; 	precision you’re looking for.</li>
</ul>

<p class="x-unstyled"><strong>Moving Toward a Universal Binary Language</strong></p>

<p class="x-unstyled">If we were to rebuild the &quot;Secure Shell&quot; today as a true API-driven system, it would likely look less like a terminal and more like a <strong>Remote Procedure Call (RPC)</strong> or a <strong>Distributed Object Model</strong>.</p>

<p class="x-unstyled"><strong>Feature</strong></p>

<p class="x-unstyled"><strong>Current SSH 				(Text-Based)</strong></p>

<p class="x-unstyled"><strong>Proposed Binary 				API/Schema</strong></p>

<p class="x-unstyled"><strong>Communication</strong></p>

<p class="x-unstyled">Asynchronous Text 				Streams</p>

<p class="x-unstyled">Synchronous Typed 				Methods</p>

<p class="x-unstyled"><strong>Data Format</strong></p>

<p class="x-unstyled">Human-readable Strings 				(UTF-8)</p>

<p class="x-unstyled">Binary Serialization 				(e.g., Protobuf, Cap&#x27;n Proto)</p>

<p class="x-unstyled"><strong>Consistency</strong></p>

<p class="x-unstyled">Highly variable 				(OS/Shell dependent)</p>

<p class="x-unstyled">Rigidly Defined by 				Interface Definition (IDL)</p>

<p class="x-unstyled"><strong>Memorization</strong></p>

<p class="x-unstyled">High (Thousands of 				flags/commands)</p>

<p class="x-unstyled">Zero (Discovered via 				Schema/Introspection)</p>

<p class="x-unstyled"><strong>Verification</strong></p>

<p class="x-unstyled">Post-hoc (Check exit 				codes)</p>

<p class="x-unstyled">Pre-flight 				(Type-checking and Reference validation)</p>

<p class="x-unstyled">The &quot;Internet Foundation&quot; Perspective</p>

<p class="x-unstyled">Replacing &quot;English character codes&quot; with a precise, universal language aligns with the need for a system that doesn&#x27;t rely on human memory or &quot;creative&quot; command-line hacking. A <strong>Universal Binary Language</strong> for system-to-system interaction would treat a remote computer as a structured data source rather than a black box that spits out characters.</p>

<p class="x-unstyled">In this model, &quot;connecting&quot; to a computer via USB or Ethernet would involve an immediate <strong>handshake of definitions</strong>. The computers would establish a shared mathematical space where every resource—a sensor, a file, a memory address—has a unique, verifiable reference that persists regardless of the session.</p>

<p class="x-unstyled">Why hasn&#x27;t it happened?</p>

<p class="x-unstyled">The primary hurdle is <strong>legacy inertia</strong>. The &quot;everything is a file&quot; and &quot;everything is a string&quot; philosophy of Unix is so deeply embedded in our infrastructure that moving to a strictly typed, binary API for remote management requires a complete rewrite of the OS interaction layer. However, for high-precision work—like the hardware interfacing and global data systems you focus on—the &quot;learn as you go&quot; approach is clearly reaching its limit.</p>

<p class="x-unstyled">Would you like to explore what a <strong>Schema-based Handshake</strong> protocol would look like—specifically how it could map hardware resources (like those MIPI sensors) directly to an API without a shell in the middle?</p>

<p class="x-unstyled"><strong>X Grok wrote: </strong></p>

<p class="x-unstyled">I agree that SSH, while revolutionary in its time for enabling secure remote access over various transports (from WiFi and Ethernet to USB-tethered or even serial links via adapters), has lagged in evolving its core interaction model to match the explosion in computing resources and complexity. The protocol itself—defined in RFCs like 4253—does include a Binary Packet Protocol (BPP) for encapsulating data securely, but this is primarily for transport-level framing, encryption, and integrity. It doesn&#x27;t impose structure on the higher-layer commands or interactions, which typically fall to whatever shell (e.g., bash, zsh) is running on the remote end. This leads to the ad-hoc, text-based command ecosystem you describe: inconsistent flags, vague single-character options (like -v for verbose), order-independent arguments that can lead to surprises, and weak built-in verification for paths, references, or even cross-system consistency.</p>

<p class="x-unstyled">The &quot;learn as you go&quot; nature stems from SSH&#x27;s origins in the 1990s as a drop-in replacement for insecure tools like telnet and rlogin. It prioritized compatibility and flexibility over rigidity, allowing arbitrary extensions without a unified standard for binary representations or machine-specific adaptations. For instance, while subsystems like SFTP (Secure File Transfer Protocol, per RFC 913) provide a binary interface for file operations—complete with structured opcodes, error codes, and version negotiation—there&#x27;s no equivalent universal binary layer for general command execution or resource management across paired systems. Commands remain human-readable strings piped over the channel, parsed by the remote shell, which can vary wildly between Unix-like systems, Windows (via OpenSSH or PowerShell), or embedded devices.</p>

<p class="x-unstyled">This lack of a precise, binary-standardized &quot;language&quot; for SSH interactions does create friction in modern scenarios:</p>

<ul>
  <li><strong>Scalability issues</strong>: With distributed systems, IoT, cloud orchestration, and edge computing, manually crafting shell commands over SSH feels archaic compared to declarative APIs.</li>
  <li><strong>Verification gaps</strong>: No inherent schema for validating command structures, parameters, or references (e.g., absolute paths could point to unintended locations without runtime checks).</li>
  <li><strong>Inconsistency</strong>: Extensions like OpenSSH&#x27;s multiplexing or key agents are powerful but bolted-on, not universally standardized.</li>
  <li><strong>Security and efficiency</strong>: Text-based parsing invites injection risks if not handled carefully, and lacks native support for binary data streams without workarounds like base64 encoding.</li>
</ul>

<p class="x-unstyled">You&#x27;re spot on that an API-centric approach would be superior for precision and universality. Instead of vague flags and shell quirks, imagine a protocol where commands are serialized in a binary format (e.g., Protocol Buffers or CBOR) with explicit schemas defining inputs, outputs, error types, and machine-specific adaptations—enforced at the protocol level, not delegated to the shell. This could include:</p>

<ul>
  <li>Order-dependent structures for safety.</li>
  <li>Built-in verification of references (e.g., hashing paths or using UUIDs for universal addressing).</li>
  <li>Negotiation of capabilities based on the paired computers&#x27; architectures (e.g., ARM vs. x86, available libraries).</li>
</ul>

<p class="x-unstyled">Recent advancements hint at progress, though nothing has fully realized this vision yet. For example, updates to OpenSSH (the dominant implementation) have focused on security fixes, like the &quot;strict key exchange&quot; mode introduced in 2023 to counter the Terrapin attack, which exploited weaknesses in certain encryption modes (ChaCha20-Poly1305 and CBC-EtM) by manipulating sequence numbers in the BPP. Quantum-safe cryptography is also being integrated, as seen in commercial tools like SSH Communications Security&#x27;s PrivX and NQX platforms, which emphasize Zero Trust access with FIPS 140-3 compliance as of 2025.</p>

<p class="x-unstyled">A promising direction is the proposal formerly known as SSH3 (now evolving under names like &quot;Remote Terminal over HTTP/3&quot;), which reimagines SSH semantics atop HTTP/3 (built on QUIC and TLS 1.3). This shifts from TCP-based BPP to a more web-native stack, enabling:</p>

<ul>
  <li>Faster session setup (3 round-trips vs. 5-7 in SSHv2).</li>
  <li>Structured authentication via HTTP mechanisms (OAuth 2.0, OpenID Connect, X.509 certs), reducing reliance on vague key files.</li>
  <li>UDP port forwarding for efficient tunneling.</li>
  <li>Hidden servers (via secret URLs) to evade scans.</li>
  <li>Better multiplexing to avoid head-of-line blocking.</li>
</ul>

<p class="x-unstyled">It&#x27;s still experimental—a proof-of-concept with open-source code on GitHub, last updated in late 2024 with features like authentication plugins. An IETF draft (draft-michel-remote-terminal-http3-00) outlines this, mapping SSH&#x27;s connection protocol over HTTP/3 for richer, API-like extensibility. While not widely adopted yet (mostly researcher interest, with ~5k GitHub stars), it addresses some of your critiques by leveraging HTTP&#x27;s structured requests/responses, potentially paving the way for binary command payloads.</p>

<p class="x-unstyled">In practice, many organizations bypass SSH&#x27;s limitations with higher-level tools:</p>

<ul>
  <li><strong>Automation frameworks</strong> like Ansible or Puppet use SSH as transport but define tasks in YAML/JSON—declarative, verifiable, and idempotent.</li>
  <li><strong>Modern replacements</strong> like Teleport provide API-driven access with RBAC, session auditing, just-in-time privileges, and disposable certificates, aligning with Zero Trust without raw SSH commands.</li>
  <li><strong>API protocols</strong> over secure channels (e.g., gRPC or REST via HTTPS/WebSockets) offer binary serialization, schema enforcement, and universal referencing—far more precise than shell strings. For &quot;any place in the universe,&quot; distributed systems like Kubernetes use such APIs for cross-node orchestration.</li>
</ul>

<p class="x-unstyled">Ultimately, SSH&#x27;s foundations could benefit from a ground-up rethink, perhaps as an IETF working group effort to standardize a binary API extension. Until then, layering structured tools atop it (or migrating to HTTP/3-based evolutions) is the pragmatic path forward. If you&#x27;re exploring implementations for the Internet Foundation&#x27;s work, SSH3&#x27;s draft could be a starting point for advocacy.</p>

<p class="x-unstyled"><strong>OpenAI GPT 5.2 Thinking wrote:</strong><br>
<br>
You’re pointing at a real architectural mismatch:</p>

<ul>
  <li><strong>The transport and crypto are excellent</strong> (SSH as a secure channel).</li>
  <li><strong>The “language” riding inside is still basically 1970s remote TTY</strong>: bytes → terminal → shell grammar → human conventions → ad-hoc scripts.</li>
  <li>Modern systems now have <strong>huge, structured, queryable state</strong> (hardware inventory, capabilities, services, security domains, sensors, file graphs, provenance, timebases), but SSH largely exposes it through <strong>stringly-typed, order-dependent, locale-dependent text</strong> with weak typing and weak reference semantics.</li>
</ul>

<p class="x-unstyled">What SSH actually standardizes (and what it doesn’t)</p>

<p class="x-unstyled">SSH standardizes:</p>

<ul>
  <li>secure key exchange, encryption, integrity, authentication</li>
  <li>multiplexed channels (session, direct-tcpip, forwarded ports)</li>
  <li>a small set of request types (“exec”, “shell”, “subsystem”, PTY, env)</li>
</ul>

<p class="x-unstyled">SSH does <strong>not</strong> standardize:</p>

<ul>
  <li>a typed command vocabulary</li>
  <li>object identity / handles across machines</li>
  <li>capability discovery beyond “what the server happens to support”</li>
  <li>a canonical machine-readable schema for “the computer” and “its resources”</li>
  <li>end-to-end verification semantics for references (“this thing exists and is the same thing I meant”)</li>
</ul>

<p class="x-unstyled">So the typical outcome is what you described: <em>learn it as you go</em>, glue with shell, parse text, hope formats don’t drift.</p>

<p class="x-unstyled">Why the “binary SSH language” never emerged</p>

<p class="x-unstyled">Not because it’s impossible—because the ecosystem found workarounds that were “good enough”:</p>

<ul>
  <li><strong>SFTP</strong> became “the file API” over SSH.</li>
  <li><strong>Port forwarding</strong> turned SSH into “a secure tunnel” for <em>other</em> protocols (HTTP APIs, gRPC, databases).</li>
  <li><strong>Configuration management</strong> (Ansible, Salt, etc.) standardized <em>practices</em>, not the wire language.</li>
  <li><strong>Cloud/containers</strong> shifted orchestration to control planes (Kubernetes API, etc.) that already define schemas and auth.</li>
</ul>

<p class="x-unstyled">That said, those are <em>layering escapes</em>. They don’t solve your core complaint: the SSH <em>session</em> is still a loosely-typed text pipe by default.</p>

<p class="x-unstyled">What “better than today” looks like (concretely)</p>

<p class="x-unstyled">If you want something that actually fixes the defects you listed (vague codes, order-dependence, poor verification, weak references), the design needs a few non-negotiables:</p>

<ol>
  <li><strong>Capability discovery (typed)<br>
</strong>Client asks: “What procedures, resources, and schemas do you expose?”<br>
Server replies with a signed manifest: versioned, namespaced, stable IDs.</li>
  <li><strong>Typed calls, not shell strings<br>
</strong>Requests: {procedure_id, arguments (typed), constraints, idempotency key}<br>
Responses: {status, typed result, error taxonomy, provenance}</li>
  <li><strong>Stable object identity and handles<br>
</strong>Don’t reference “/dev/video0” or “eth0” as <em>the</em> identity.<br>
Reference objects by <strong>stable IDs</strong> (hardware path, serials, firmware IDs, devicetree node IDs, PCIe BDF, USB VID:PID:serial, etc.).<br>
Use <strong>handles</strong> with leases for expensive resources (camera streams, DMA buffers, logs).</li>
  <li><strong>Verification semantics<br>
</strong>Every reference is either:<br>
globally stable ID (deterministic)<br>
or server-issued handle with integrity and expiry<br>
Responses include the resolved object identity + proof-of-resolution (at least consistent metadata), not just “ok”.</li>
  <li><strong>Deterministic, versioned schema<br>
</strong>Strict versioning; schema evolution rules.<br>
Namespaces to avoid “single English character codes” and collision.<br>
Machine-checkable contracts.</li>
  <li><strong>Transport independence<br>
</strong>Must work over ethernet, Wi-Fi, USB gadget, serial, etc.<br>
So the message framing must tolerate:<br>
low MTU, high latency, line noise (serial)<br>
intermittent links (USB/serial)<br>
bandwidth extremes</li>
  <li><strong>Security model tighter than “a user runs a shell”<br>
</strong>Procedure-level authorization (“can call camera.start”, “can read sensor.temp”, “cannot exec arbitrary binary”)<br>
Auditable logs with request IDs and provenance.</li>
</ol>

<p class="x-unstyled">The practical path: keep SSH crypto, replace the session semantics</p>

<p class="x-unstyled">SSH already supports “subsystems”. That’s how SFTP works. The most compatible move is:</p>

<ul>
  <li>Keep SSH for auth/crypto/mux.</li>
  <li>Define a <strong>new subsystem</strong>: e.g. subsystem=&quot;universal-control&quot; (name doesn’t matter).</li>
  <li>Inside that subsystem, run a <strong>binary RPC protocol</strong> with:<br>
length-delimited frames<br>
schema-defined messages<br>
capability manifest<br>
stable object IDs + handles<br>
structured errors</li>
</ul>

<p class="x-unstyled">This gives you a universal control plane without fighting SSH’s strengths.</p>

<p class="x-unstyled">If you want a “universal” model, you need a universal resource graph</p>

<p class="x-unstyled">What you’re really asking for is not “better SSH” so much as:</p>

<ul>
  <li>a <strong>universal node model</strong> (each computer/device is a node)</li>
  <li>a <strong>typed resource graph</strong> per node (devices, buses, services, datasets, timebases)</li>
  <li>a <strong>call/query language</strong> over that graph</li>
  <li>stable identifiers and provenance (your “absolute entries in either of pairs … or any place in the universe” point)</li>
</ul>

<p class="x-unstyled">SSH then becomes just one secure carrier among many.</p>

<p class="x-unstyled">A crisp way to state the core defect</p>

<p class="x-unstyled">Current SSH interactive use is:</p>

<ul>
  <li><strong>untyped</strong> (strings)</li>
  <li><strong>context-sensitive</strong> (shell state, env vars, cwd)</li>
  <li><strong>order-dependent</strong> (side effects, hidden state)</li>
  <li><strong>format-fragile</strong> (parsing human text)</li>
  <li><strong>identity-weak</strong> (paths and names drift)</li>
  <li><strong>verification-poor</strong> (success often means exit code 0, not “the object you intended was acted upon”)</li>
</ul>

<p class="x-unstyled">A universal binary control language should be:</p>

<ul>
  <li>typed</li>
  <li>explicitly stateful (handles with leases) or explicitly stateless (idempotent calls)</li>
  <li>schema-versioned</li>
  <li>identity-strong</li>
  <li>auditable</li>
  <li>transport-agnostic</li>
</ul>

<p class="x-unstyled">If you want, I can translate this into a minimal spec skeleton</p>

<p class="x-unstyled">Without asking you questions, here’s the natural starting skeleton (one screen worth) for such a subsystem:</p>

<ul>
  <li>Frame: [u32 len][u32 msg_type][bytes payload][u32 crc32c optional]</li>
  <li>Mandatory messages:<br>
HELLO / HELLO_ACK (protocol version, feature bits)<br>
CAPABILITIES_GET / CAPABILITIES_REPLY (manifest, schemas, procedures)<br>
CALL / CALL_REPLY (typed RPC)<br>
QUERY / QUERY_REPLY (graph query)<br>
HANDLE_OPEN / HANDLE_CLOSE (streams/resources)<br>
EVENT_SUBSCRIBE / EVENT (async telemetry)<br>
ERROR (taxonomy + machine action hints)</li>
  <li>Every message carries:<br>
request_id (u128)<br>
node_id (stable)<br>
timestamp_ns + clock_id<br>
auth_context (mapped from SSH principal)</li>
</ul>

<p class="x-unstyled">If you say “go”, I’ll write the next step as a tight, versioned definition of:</p>

<ul>
  <li>node_id formats</li>
  <li>object_id formats (PCI/USB/I2C/SPI/devicetree/etc.)</li>
  <li>error taxonomy</li>
  <li>and the minimal procedure set (stat, heap, netinfo, reboot, GPIO/I2C/SPI proxy) in a way that’s actually universal and verifiable.<br>
<br>
</li>
</ul>

<p class="x-unstyled"><strong>Google Gemini created:</strong></p>

<figure class="x-media"><a href="/assets/images/articles/HBx-mpNWUAED1Em.jpg"><img src="/assets/images/articles/HBx-mpNWUAED1Em.jpg" width="1408" height="768" alt="" loading="lazy"></a></figure>

<p class="x-unstyled"><strong>X Grok Created: (</strong>Grok used jpg, only named it image,jpg ad did a pretty poor job. Either X does not give a flip, or they have low prioriting for visualizaton, diagramming, or sharing good tool with x uers. <strong>) </strong></p>

<figure class="x-media"><a href="/assets/images/articles/HBx-hRtXMAAgdpJ.jpg"><img src="/assets/images/articles/HBx-hRtXMAAgdpJ.jpg" width="1280" height="720" alt="" loading="lazy"></a></figure>

<p class="x-unstyled"><strong>OpenAI GPT 5.2 Thinking created: </strong></p>

<figure class="x-media"><a href="/assets/images/articles/HBx-vjxXkAAzaSp.jpg"><img src="/assets/images/articles/HBx-vjxXkAAzaSp.jpg" width="1536" height="1024" alt="" loading="lazy"></a></figure>

<p class="x-blank">&nbsp;</p>
