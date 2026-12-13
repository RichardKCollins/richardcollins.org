---
title: "Updating SSH, converting legacy systems to a lossless Distributed Internet"
date: '2026-02-22T12:10:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2025634320598065490
platform: x
source: x-article
tags:
- writing
- research
- ai-collaboration
read_time: 11 min read
cover_image: /assets/images/articles/HBx-7SAWIAAQjWx.jpg
published_at_utc: '2026-02-22T18:10:31.000Z'
---

*Originally published on [X](https://x.com/RichardKCollin2/status/2025634320598065490) on 2026-02-22*

---

![Article cover image](/assets/images/articles/HBx-7SAWIAAQjWx.jpg)

# Updating SSH, converting legacy systems to a lossless Distributed Internet

11 min read

Richard wrote: When we talk about SSH connection to a computer - over wifi or ethernet or usb or serial, or some other physical channel - we used to have the idea that it was limited. But now, the possible commands, and local  resources to implement the commands, have grown tremendously. But the SSH language and its foundations have not grown and refined and been made universal. There is no standard binary language for SSH that is precise and fits the structure and functions of each of the computers in any SSH pair.  It is still "learn it as you go, add anything in any way that you want, no effort to be consistent or careful needed". An API would be better than still allowing order independent, too vague, single English character codes, and poor verification of references to absolute entries in either of pairs of SSH computers or in any place in the universe.

Richard wrote:  Considering all you have just written, all the issues involved, please make a png image that captures - in a creative, clear, vivid and complete way -- what is involved and how it affects the world.

**Google Gemini wrote:**

You've touched on a fundamental friction point in modern computing: we are running 21st-century distributed systems through a 1970s straw.

The core of the issue is that SSH was designed to tunnel a Teletype (TTY). It assumes that at one end is a human typing "English-like" characters and at the other is a shell interpreting strings. Because it treats the connection as a simple byte stream rather than a structured exchange of state, we are stuck in a cycle of "flag soup" ($ls -alh$, $ps -aux$) and fragile text-parsing.

The "TTY Trap" and the Lack of Structure

In the current SSH paradigm, there is no negotiation of schema. When you connect, the two computers don't exchange a manifest of capabilities or a binary map of their resources. Instead:

Commands 	are Heuristic: You send a string and "hope" the 	environment variables, path, and shell version on the remote side 	interpret it correctly.

Output 	is Unstructured: You get back a blob of text. To do anything 	programmatic, you have to write a regex or a parser, which is 	inherently imprecise.

Verification 	is Weak: References to files or processes are often transient 	PIDs or relative paths, lacking the "absolute entry" 	precision you’re looking for.

Moving Toward a Universal Binary Language

If we were to rebuild the "Secure Shell" today as a true API-driven system, it would likely look less like a terminal and more like a Remote Procedure Call (RPC) or a Distributed Object Model.

Feature

Current SSH 				(Text-Based)

Proposed Binary 				API/Schema

Communication

Asynchronous Text 				Streams

Synchronous Typed 				Methods

Data Format

Human-readable Strings 				(UTF-8)

Binary Serialization 				(e.g., Protobuf, Cap'n Proto)

Consistency

Highly variable 				(OS/Shell dependent)

Rigidly Defined by 				Interface Definition (IDL)

Memorization

High (Thousands of 				flags/commands)

Zero (Discovered via 				Schema/Introspection)

Verification

Post-hoc (Check exit 				codes)

Pre-flight 				(Type-checking and Reference validation)

The "Internet Foundation" Perspective

Replacing "English character codes" with a precise, universal language aligns with the need for a system that doesn't rely on human memory or "creative" command-line hacking. A Universal Binary Language for system-to-system interaction would treat a remote computer as a structured data source rather than a black box that spits out characters.

In this model, "connecting" to a computer via USB or Ethernet would involve an immediate handshake of definitions. The computers would establish a shared mathematical space where every resource—a sensor, a file, a memory address—has a unique, verifiable reference that persists regardless of the session.

Why hasn't it happened?

The primary hurdle is legacy inertia. The "everything is a file" and "everything is a string" philosophy of Unix is so deeply embedded in our infrastructure that moving to a strictly typed, binary API for remote management requires a complete rewrite of the OS interaction layer. However, for high-precision work—like the hardware interfacing and global data systems you focus on—the "learn as you go" approach is clearly reaching its limit.

Would you like to explore what a Schema-based Handshake protocol would look like—specifically how it could map hardware resources (like those MIPI sensors) directly to an API without a shell in the middle?

**X Grok wrote:**

I agree that SSH, while revolutionary in its time for enabling secure remote access over various transports (from WiFi and Ethernet to USB-tethered or even serial links via adapters), has lagged in evolving its core interaction model to match the explosion in computing resources and complexity. The protocol itself—defined in RFCs like 4253—does include a Binary Packet Protocol (BPP) for encapsulating data securely, but this is primarily for transport-level framing, encryption, and integrity. It doesn't impose structure on the higher-layer commands or interactions, which typically fall to whatever shell (e.g., bash, zsh) is running on the remote end. This leads to the ad-hoc, text-based command ecosystem you describe: inconsistent flags, vague single-character options (like -v for verbose), order-independent arguments that can lead to surprises, and weak built-in verification for paths, references, or even cross-system consistency.

The "learn as you go" nature stems from SSH's origins in the 1990s as a drop-in replacement for insecure tools like telnet and rlogin. It prioritized compatibility and flexibility over rigidity, allowing arbitrary extensions without a unified standard for binary representations or machine-specific adaptations. For instance, while subsystems like SFTP (Secure File Transfer Protocol, per RFC 913) provide a binary interface for file operations—complete with structured opcodes, error codes, and version negotiation—there's no equivalent universal binary layer for general command execution or resource management across paired systems. Commands remain human-readable strings piped over the channel, parsed by the remote shell, which can vary wildly between Unix-like systems, Windows (via OpenSSH or PowerShell), or embedded devices.

This lack of a precise, binary-standardized "language" for SSH interactions does create friction in modern scenarios:

Scalability issues: With distributed systems, IoT, cloud orchestration, and edge computing, manually crafting shell commands over SSH feels archaic compared to declarative APIs.

Verification gaps: No inherent schema for validating command structures, parameters, or references (e.g., absolute paths could point to unintended locations without runtime checks).

Inconsistency: Extensions like OpenSSH's multiplexing or key agents are powerful but bolted-on, not universally standardized.

Security and efficiency: Text-based parsing invites injection risks if not handled carefully, and lacks native support for binary data streams without workarounds like base64 encoding.

You're spot on that an API-centric approach would be superior for precision and universality. Instead of vague flags and shell quirks, imagine a protocol where commands are serialized in a binary format (e.g., Protocol Buffers or CBOR) with explicit schemas defining inputs, outputs, error types, and machine-specific adaptations—enforced at the protocol level, not delegated to the shell. This could include:

Order-dependent structures for safety.

Built-in verification of references (e.g., hashing paths or using UUIDs for universal addressing).

Negotiation of capabilities based on the paired computers' architectures (e.g., ARM vs. x86, available libraries).

Recent advancements hint at progress, though nothing has fully realized this vision yet. For example, updates to OpenSSH (the dominant implementation) have focused on security fixes, like the "strict key exchange" mode introduced in 2023 to counter the Terrapin attack, which exploited weaknesses in certain encryption modes (ChaCha20-Poly1305 and CBC-EtM) by manipulating sequence numbers in the BPP. Quantum-safe cryptography is also being integrated, as seen in commercial tools like SSH Communications Security's PrivX and NQX platforms, which emphasize Zero Trust access with FIPS 140-3 compliance as of 2025.

A promising direction is the proposal formerly known as SSH3 (now evolving under names like "Remote Terminal over HTTP/3"), which reimagines SSH semantics atop HTTP/3 (built on QUIC and TLS 1.3). This shifts from TCP-based BPP to a more web-native stack, enabling:

Faster session setup (3 round-trips vs. 5-7 in SSHv2).

Structured authentication via HTTP mechanisms (OAuth 2.0, OpenID Connect, X.509 certs), reducing reliance on vague key files.

UDP port forwarding for efficient tunneling.

Hidden servers (via secret URLs) to evade scans.

Better multiplexing to avoid head-of-line blocking.

It's still experimental—a proof-of-concept with open-source code on GitHub, last updated in late 2024 with features like authentication plugins. An IETF draft (draft-michel-remote-terminal-http3-00) outlines this, mapping SSH's connection protocol over HTTP/3 for richer, API-like extensibility. While not widely adopted yet (mostly researcher interest, with ~5k GitHub stars), it addresses some of your critiques by leveraging HTTP's structured requests/responses, potentially paving the way for binary command payloads.

In practice, many organizations bypass SSH's limitations with higher-level tools:

Automation frameworks like Ansible or Puppet use SSH as transport but define tasks in YAML/JSON—declarative, verifiable, and idempotent.

Modern replacements like Teleport provide API-driven access with RBAC, session auditing, just-in-time privileges, and disposable certificates, aligning with Zero Trust without raw SSH commands.

API protocols over secure channels (e.g., gRPC or REST via HTTPS/WebSockets) offer binary serialization, schema enforcement, and universal referencing—far more precise than shell strings. For "any place in the universe," distributed systems like Kubernetes use such APIs for cross-node orchestration.

Ultimately, SSH's foundations could benefit from a ground-up rethink, perhaps as an IETF working group effort to standardize a binary API extension. Until then, layering structured tools atop it (or migrating to HTTP/3-based evolutions) is the pragmatic path forward. If you're exploring implementations for the Internet Foundation's work, SSH3's draft could be a starting point for advocacy.

**OpenAI GPT 5.2 Thinking wrote:**

You’re pointing at a real architectural mismatch:

The transport and crypto are excellent (SSH as a secure channel).

The “language” riding inside is still basically 1970s remote TTY: bytes → terminal → shell grammar → human conventions → ad-hoc scripts.

Modern systems now have huge, structured, queryable state (hardware inventory, capabilities, services, security domains, sensors, file graphs, provenance, timebases), but SSH largely exposes it through stringly-typed, order-dependent, locale-dependent text with weak typing and weak reference semantics.

What SSH actually standardizes (and what it doesn’t)

SSH standardizes:

secure key exchange, encryption, integrity, authentication

multiplexed channels (session, direct-tcpip, forwarded ports)

a small set of request types (“exec”, “shell”, “subsystem”, PTY, env)

SSH does not standardize:

a typed command vocabulary

object identity / handles across machines

capability discovery beyond “what the server happens to support”

a canonical machine-readable schema for “the computer” and “its resources”

end-to-end verification semantics for references (“this thing exists and is the same thing I meant”)

So the typical outcome is what you described: learn it as you go, glue with shell, parse text, hope formats don’t drift.

Why the “binary SSH language” never emerged

Not because it’s impossible—because the ecosystem found workarounds that were “good enough”:

SFTP became “the file API” over SSH.

Port forwarding turned SSH into “a secure tunnel” for other protocols (HTTP APIs, gRPC, databases).

Configuration management (Ansible, Salt, etc.) standardized practices, not the wire language.

Cloud/containers shifted orchestration to control planes (Kubernetes API, etc.) that already define schemas and auth.

That said, those are layering escapes. They don’t solve your core complaint: the SSH session is still a loosely-typed text pipe by default.

What “better than today” looks like (concretely)

If you want something that actually fixes the defects you listed (vague codes, order-dependence, poor verification, weak references), the design needs a few non-negotiables:

Capability discovery (typed)

Client asks: “What procedures, resources, and schemas do you expose?”

Server replies with a signed manifest: versioned, namespaced, stable IDs.

Typed calls, not shell strings

Requests: {procedure_id, arguments (typed), constraints, idempotency key}

Responses: {status, typed result, error taxonomy, provenance}

Stable object identity and handles

Don’t reference “/dev/video0” or “eth0” as the identity.

Reference objects by stable IDs (hardware path, serials, firmware IDs, devicetree node IDs, PCIe BDF, USB VID:PID:serial, etc.).

Use handles with leases for expensive resources (camera streams, DMA buffers, logs).

Verification semantics

Every reference is either:

globally stable ID (deterministic)

or server-issued handle with integrity and expiry

Responses include the resolved object identity + proof-of-resolution (at least consistent metadata), not just “ok”.

Deterministic, versioned schema

Strict versioning; schema evolution rules.

Namespaces to avoid “single English character codes” and collision.

Machine-checkable contracts.

Transport independence

Must work over ethernet, Wi-Fi, USB gadget, serial, etc.

So the message framing must tolerate:

low MTU, high latency, line noise (serial)

intermittent links (USB/serial)

bandwidth extremes

Security model tighter than “a user runs a shell”

Procedure-level authorization (“can call camera.start”, “can read sensor.temp”, “cannot exec arbitrary binary”)

Auditable logs with request IDs and provenance.

The practical path: keep SSH crypto, replace the session semantics

SSH already supports “subsystems”. That’s how SFTP works. The most compatible move is:

Keep SSH for auth/crypto/mux.

Define a new subsystem: e.g. subsystem="universal-control" (name doesn’t matter).

Inside that subsystem, run a binary RPC protocol with:

length-delimited frames

schema-defined messages

capability manifest

stable object IDs + handles

structured errors

This gives you a universal control plane without fighting SSH’s strengths.

If you want a “universal” model, you need a universal resource graph

What you’re really asking for is not “better SSH” so much as:

a universal node model (each computer/device is a node)

a typed resource graph per node (devices, buses, services, datasets, timebases)

a call/query language over that graph

stable identifiers and provenance (your “absolute entries in either of pairs … or any place in the universe” point)

SSH then becomes just one secure carrier among many.

A crisp way to state the core defect

Current SSH interactive use is:

untyped (strings)

context-sensitive (shell state, env vars, cwd)

order-dependent (side effects, hidden state)

format-fragile (parsing human text)

identity-weak (paths and names drift)

verification-poor (success often means exit code 0, not “the object you intended was acted upon”)

A universal binary control language should be:

typed

explicitly stateful (handles with leases) or explicitly stateless (idempotent calls)

schema-versioned

identity-strong

auditable

transport-agnostic

If you want, I can translate this into a minimal spec skeleton

Without asking you questions, here’s the natural starting skeleton (one screen worth) for such a subsystem:

Frame: [u32 len][u32 msg_type][bytes payload][u32 crc32c optional]

Mandatory messages:

HELLO / HELLO_ACK (protocol version, feature bits)

CAPABILITIES_GET / CAPABILITIES_REPLY (manifest, schemas, procedures)

CALL / CALL_REPLY (typed RPC)

QUERY / QUERY_REPLY (graph query)

HANDLE_OPEN / HANDLE_CLOSE (streams/resources)

EVENT_SUBSCRIBE / EVENT (async telemetry)

ERROR (taxonomy + machine action hints)

Every message carries:

request_id (u128)

node_id (stable)

timestamp_ns + clock_id

auth_context (mapped from SSH principal)

If you say “go”, I’ll write the next step as a tight, versioned definition of:

node_id formats

object_id formats (PCI/USB/I2C/SPI/devicetree/etc.)

error taxonomy

and the minimal procedure set (stat, heap, netinfo, reboot, GPIO/I2C/SPI proxy) in a way that’s actually universal and verifiable.

Google Gemini created:

X Grok Created: (Grok used jpg, only named it image,jpg ad did a pretty poor job. Either X does not give a flip, or they have low prioriting for visualizaton, diagramming, or sharing good tool with x uers. )

OpenAI GPT 5.2 Thinking created:


---

*Images from the original article (inline position not available via the API):*

![](/assets/images/articles/HBx-mpNWUAED1Em.jpg)

![](/assets/images/articles/HBx-hRtXMAAgdpJ.jpg)

![](/assets/images/articles/HBx-vjxXkAAzaSp.jpg)
