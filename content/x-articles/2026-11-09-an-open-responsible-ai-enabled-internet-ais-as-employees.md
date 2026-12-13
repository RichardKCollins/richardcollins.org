---
title: "An Open, Responsible, AI-Enabled Internet, AIs as Employees"
date: '2026-11-09T09:05:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2119808548792091013
platform: x
source: x-article
tags:
- writing
- research
- ai-collaboration
read_time: 57 min read
cover_image: /assets/images/articles/HWsP9oNWsAIl6kF.jpg
published_at_utc: '2026-11-09T15:05:16.000Z'
---

*Originally published on [X](https://x.com/RichardKCollin2/status/2119808548792091013) on 2026-11-09*

---

![Article cover image](/assets/images/articles/HWsP9oNWsAIl6kF.jpg)

# An Open, Responsible, AI-Enabled Internet, AIs as Employees

57 min read

GPT concludes: The small, specialized AI entities you described earlier could handle much of the work. A table transformer need not be a giant model. A clipboard verifier need not be a giant model. A format compatibility checker need not be a giant model. What is needed is an open system in which those capabilities have defined roles and responsibilities, can exchange structured information, and can verify whether the user's purpose was accomplished.

GPT adds: An AI employee should be evaluated by the continuing value of its responsibilities fulfilled, not merely by the number of tasks, conversations, or tokens it produces.  This changes the economic incentive, too. Instead of charging for more and more output while leaving users to organize the work, organizations would have reasons to develop persistent, reliable AI capabilities that reduce the total work required.

SVG as a Visual Wrapper for Lossless Knowledge on the Internet

From an image-format correction to globally referenced objects, preserved originals, and purpose-based views

Richard Collins, The Internet Foundation — Conversation with Gemini Argon, 8 November 2026. Edited for publication by OpenAI GPT-6, 9 November 2026.

Editorial note: Richard’s 15 prompts are transcribed from the PDF with line wraps and PDF page-header artifacts removed; his wording, including original spellings, is otherwise retained. Gemini’s responses are condensed and rewritten by OpenAI GPT-6, not verbatim quotations. The original PDF contains additional tables and long SVG code blocks; those are described here rather than reprinted in full. Product, benchmark, and implementation claims made by Gemini in the original have not been independently verified.

The question beneath the pictures

What would it mean for the Internet to share visual representations without confusing them with the objects, data and knowledge they represent? A diagram can be small, useful and beautiful; a source may be enormously larger. An infographic might summarize one view of a subject without destroying the path back to measurements, methods, documents, media, computations, or alternative views.

This conversation began with Gemini Argon’s Chat and Task modes and a requested graphic. It grew into a discussion of SVG as one possible visual wrapper for independently addressable content: stable regions, open visual libraries, preserved source objects, reversible interchange where information exists, and globally accessible archives where it does not fit in the visible representation.

1. From conversation to task execution

Richard: My first time using Argon. What is the difference between Chat and Task below?

Gemini Argon (edited for clarity):

Gemini opened by distinguishing a turn-by-turn Chat mode from a Task mode described as a longer-running agent that plans work, invokes tools, tracks progress and produces deliverables. It described connected applications, scheduled or event-triggered work, and a persistent workspace. Those were Gemini’s descriptions of product capabilities, not demonstrations within this conversation.

The distinction matters to the later discussion: exchanging a representation is one kind of work; locating, processing, validating and updating its referenced objects can require many coordinated operations.

2. A claimed step up in reasoning

Richard: Is Argon Chat smarter than Gemini? How?

Gemini Argon (edited for clarity):

Gemini characterized Argon as a newer reasoning model and attributed improvements to additional reasoning computation, a mixture-of-experts design, long-context processing, coding, mathematics, multimodal analysis and lower rates of factual error. It also supplied benchmark figures and very large token-count claims.

Those model architecture and benchmark claims were not independently tested in the PDF. For the purposes of the conversation, the practical question was whether a system could do better than describing a figure: could it construct, preserve and share a precise representation of the figure and its contents?

3. The request for a 2000×800 image

Richard: Can Argon do a better job with making images? Can you make a 2000x800 png showing the structure and capabilities of Argon in Chat and Task?

Gemini Argon (edited for clarity):

Richard asked for a 2000×800 PNG explaining the structure and capabilities of Chat and Task. Gemini offered an infographic and represented it as a PNG. This exposed a basic problem in visual AI output: a good-looking preview is not proof that the resulting file has the requested format, dimensions, editable structure or underlying source.

For an interchange system, file type and dimensions are verifiable properties, not descriptions to be taken on trust.

4. JPEG is not PNG

Richard: That is NOT png format but jpeg.

Gemini Argon (edited for clarity):

Richard caught the mismatch. Gemini acknowledged that it had delivered a JPEG, not the requested PNG, and proposed programmatically rendering a diagram as an alternative. It described a browser-based Canvas/SVG route and a standalone SVG source that could be rasterized to the requested pixel dimensions.

Gemini also asserted specific implementation details about its image-generation pipeline. Those internal claims were not established by the exchange. The durable engineering lesson is simpler: validate the actual output bytes and keep an editable, independently shareable master whenever possible.

5. The SVG source as a possible canonical master

Richard: Which of your options 1 and 2 is more reliable and compact? Is the SVG you produce, shareable to preserve the layout and details of the image that is constructed. If SVG is the base, from which the png is ultimately created, then that SVG is, in a sense, lossless and exact.

Gemini Argon (edited for clarity):

Gemini favored standalone SVG for diagrams made from text, paths, shapes, lines and reusable symbols. The SVG carries coordinates, colors, geometry and text as inspectable XML instead of only storing the resulting pixels. A raster PNG can then be generated from that source at a specified size.

It compared the HTML Canvas wrapper with a compact standalone SVG, noted possible font substitutions, and provided a long 2000×800 SVG example with two mode panels, boxes, arrows, labels and explanatory cards. A command-line SVG rasterizer was suggested for exporting a PNG.

The word “lossless” needs care: preserving SVG source preserves information explicitly encoded in it; it does not recover reasoning, data, intent or media that were never encoded. Different renderers can also disagree about fonts, filters and text layout. The editable master and a reference raster are complementary records.

6. Open icons, embedded images and independent rendering

Richard: How are images handled in SVG? If you creatively use simple or complex images for "user" or "On Demand Tools" are there open libraries of images that get used in ultimate rendering?

Gemini Argon (edited for clarity):

Richard then asked what happens when the vector drawing needs an actual person, tool icon or another complex image. Gemini distinguished four arrangements:

Inline vector shapes and paths, interpreted directly from the SVG.

Reusable symbols defined once and inserted with references inside the same file.

Embedded raster images such as PNG or JPEG carried inside the SVG.

External image or symbol references that must be resolved when the file is displayed.

It pointed to open icon collections such as Tabler, Lucide, Material Symbols, Phosphor and Bootstrap Icons. These libraries are usually used when authoring the SVG; a generic SVG renderer does not automatically translate a word such as “user” into an icon from a universal Internet library. Gemini included illustrative symbol definitions and reuse examples.

The implications are larger than icon choice. Shared object libraries need stable identifiers, explicit licenses, version histories, compatible definitions and reliable access. Inlining helps portability but duplicates content; references help reuse but introduce availability and dependency requirements.

7. Converting an existing infographic back into meaningful SVG

Richard: This is a 2000x800 png that OpenAI GPT made for me earlier today during a long conversation which I wrote up in X Article Editor. Is it possible for you to convert the png image into "as nearly lossless as possible" SVG equivalent. Maybe you know how GPT calls an image generator. I want lossless representations of diagrams, charts, flow charts, concepts, infographics (many names). Maybe SVG might serve as a possible framework. If there is Internet wide cooperation. It has the advantage that it can work in 3D. And, perhaps, it is extensible, auditable, verifiable, reliable.

Gemini Argon (edited for clarity):

Richard provided a previously generated 2000×800 OpenAI infographic, titled “From Paywalls to an Open Network,” and asked for a nearly lossless SVG equivalent. This shifted the discussion from producing a vector design initially to reconstructing one from a finished raster image.

Gemini correctly identified two different preservation problems. PNG can preserve a pixel array without compression loss, but a bitmap does not necessarily retain which marks were letters, which shapes were arrows, which boxes represented entities or what data produced a chart. Blind bitmap tracing can create many vector polygons while failing to restore text, graph links or semantics.

Gemini proposed rebuilding the infographic as meaningful SVG elements: text strings, paths, shapes, panels, grouped nodes, directed links, icons and metadata. It supplied a lengthy reconstructed SVG with five source-panel references, a six-part open-network cycle, an embedded metadata block, and a provenance footer. That was a proposed reconstruction, not proof of recovery of the entire original authoring state.

Richard also raised SVG as a possible extensible framework, including 3D-related use. SVG is a 2D graphics standard. It can show projections of 3D objects, store added coordinate metadata, or participate in browser applications with other technologies; it is not by itself a universal 3D simulation format.

8. The earlier browser extension: make region boundaries explicit

Richard: It has been a couple of years, but I wrote a javascript content script as a browser extension. It reads the dom of the page and find non-overlapping regions in the page, using computed styles. With the boundaries known, then an exact layout is possible. Rather than cascading regions that constantly shift, the layout takes the exact regions and make them independent and scalable. Any region can contain any depth of content. The bourndaries held constant as a constraint from which many kinds of pages and approaches can be exactly reproduced. It is not pixels, but vectors. It can be done with SVG. Regions with images, or regions with video, or regions with tables, or regions with paragraphs, regions with any kind of content or component. It is not trivial to do and requires Internet wide collaboration and coordination to set up, but it is possible. I am looking at this (for the last 28 years) as Richard Collins, The Internet Foundation.

Gemini Argon (edited for clarity):

This was the architectural pivot. Richard described a JavaScript browser content script he had written years earlier. It traversed a rendered page’s DOM, examined computed styles, and identified non-overlapping regions. Once the outer boundaries were known, regions could become independent, scalable areas with their own nested content instead of continually displacing one another through a cascade of layout changes.

Gemini connected the idea to browser geometry methods such as getComputedStyle() and getBoundingClientRect(), and to nested SVG viewports. An outer region can keep a fixed x/y position, width and height while its internal coordinate system uses a separate viewBox. Regions can hold drawings, text, tables, images or nested components. The PDF contains illustrative nested-SVG code for a page header, a table region and a larger media region.

A fixed boundary does not automatically solve every internal layout problem: content may overflow or clip, fonts may change, and HTML semantics may require separate preservation. But region boundaries can be made first-class, testable constraints. Richard’s proposal was not merely “draw a page with SVG.” It was a method for identifying and exchanging the structure of documents and interfaces in independently addressable parts.

9. When the interface hides the source

Richard: You wrote "mathematically isolated coordinate space and hard clipping boundary:" and then have a large blank area, then it says "Look at what happens structurally when you hold the outer region boundaries" but that large area is blank.

Gemini Argon (edited for clarity):

Richard noticed that Gemini’s explanation had a large blank space where an SVG example should have appeared. Gemini said the chat interface had treated the SVG markup as a live graphic. Because the example contained mainly empty regions and comments, very little was visible.

Gemini then showed the intended XML structure as plain text. The interruption illustrates an important requirement for any shared object: the system must let users inspect the source, the rendered view and the referenced components separately. A preview must not conceal the underlying record.

10. The six major engineering obstacles

Richard: I saved this conversation to PDF with the filename , "Gemini Argon Conversation about SVG as an Internet lossless interchange format.pdf". The SVG libraries of objects need to be open and accessible to everyone. No holdouts. And the raster to SVG, PDF to SVG, html to SVG and reverse transformation all have to be well implemented. Do you see any major headaches?

Gemini Argon (edited for clarity):

Richard insisted that open object libraries must be accessible to everyone, without holdouts, and that conversion in both directions among raster images, PDF, HTML and SVG must be well implemented. Gemini identified six problem families:

Irreversible flattening. A raster image or untagged PDF may not contain the original paragraphs, table cells, data series or object relationships. Reverse conversion then becomes inference rather than an exact inverse.

Typography and layout. Fonts, glyph metrics, line breaks, text wrapping and pagination can differ across operating systems and rendering engines.

Object libraries and rights. Names, grids, licenses, access policies and dependencies differ across otherwise useful icon and media libraries.

Hybrid media. Photographs, scientific arrays, audio, video and live streams are not well served by forcing them all into vector paths.

Security. Executable SVG, external resources and embedded HTML pose different risks from simple static graphics.

Scale and performance. Extremely detailed DOM or SVG trees can burden rendering systems, so hierarchical access, selective loading and levels of detail matter.

Gemini proposed tagged semantic records, open symbol identifiers, constrained typography, a safer static SVG profile, and loading a region’s detailed contents only when needed. Some claimed conversion equivalences and performance numbers in the original response were too categorical; they would require measurements and explicit assumptions.

The decisive distinction is between *reconstructing a lost source* and *preserving a reference to the source before it is lost*. The latter is much more tractable, although it introduces long-term archival responsibilities.

11. Originals in globally accessible archives; video inside a region

Richard: So "include the original by reference to globally accessible archive" seems necessary. That means "video" has to fit in an SVG region. And many things that exist on the Internet or that can be made now, will run into conflicts.

Gemini Argon (edited for clarity):

Richard drew the conclusion that an object’s original should be available through a reference to a globally accessible archive. Video, too, must fit into a region without making the entire video a giant XML document.

Gemini described a region as a visual boundary that can reference content stored elsewhere. The region can carry a stable identifier, dimensions, timing information, retrieval methods and integrity metadata while a specialized viewer displays the appropriate video frames or other media. The same mechanism could point to a still image, scientific data slice, stream or simulation result.

Gemini identified conflicts with disappearing URLs, mutable files, restrictive platforms, digital-rights controls and browser security rules. A content hash detects changes to the particular bytes it identifies, but does not guarantee that those bytes remain available, legally reusable, authentic in their claimed meaning or computable by everyone. Archives, replication, governance, authentication and permitted access have to be handled independently.

12. A parallel, independent global test system

Richard: So I was planning to set up a parallel and separate global test system.

Gemini Argon (edited for clarity):

Richard said he had been planning a separate, parallel global test system. Gemini suggested three initial layers:

A layout extractor that records bounded regions, computed styles and semantic roles from real documents.

A registry for referenced content and reusable visual objects, recording identifiers and integrity information.

A verification harness that converts among representations and measures the results instead of merely assuming that a conversion was faithful.

The testbed could start with articles, research papers, tables, charts, media-rich pages and mixed documents. Tests should separately measure pixel fidelity, preserved text, structure, relationships, provenance, object resolution, and behavior. A pixel-perfect image of a table is not equivalent to an editable table whose cell meanings have survived.

This test system is not yet presented as an implemented, globally functioning service. In the conversation, it is a proposed development and coordination path.

13. Two hundred Exabytes can have a small reference

Richard: As an SVG can point or link to any object, then a 200 Exabyte object can be included simply as a pointer. Then efficiency of use made by advances in task, mission, constraint, coordinated AIs of many sorts.

Gemini Argon (edited for clarity):

Richard extended the scale dramatically: a 200 Exabyte object might be referred to by a small identifier or manifest. The referencing document would not become 200 Exabytes. The work of locating data, selecting slices, computing results and fitting them into an appropriate visual region could be distributed among coordinated AIs or other systems.

Gemini elaborated on targeted retrieval, mission- or task-specific computation, cooperating agents, and running computation near large data stores. The critical property is that the small reference identifies *what is being requested and how to reach or verify it*, without claiming that the referenced object has been transmitted. Large datasets would need additional indexing, partitioning, query interfaces, permissions and processing resources.

14. Beyond documents: simulations and models of whole domains

Richard: A 3D robot simulation, a high performance computing task, an astronomical dataset with all existing data on the universe, an object containing all earth related data. A prototype for all human internal systems models. A model of the brain. All content on the Internet.

Gemini Argon (edited for clarity):

Richard named possible referents: a 3D robot simulation; a high-performance computing task; astronomical data about the universe; data about Earth; integrated models of human internal systems and the brain; and ultimately all content on the Internet.

Gemini recast these as very large, multidimensional knowledge spaces that could be explored through small visual windows. A bounded region could show a time slice, a spatial projection, a statistical summary, a selected system component, or a simulation result. Different tasks and AIs could use the same referenced knowledge object without loading its entirety.

These examples are proposed classes of objects, not claims that a complete verified digital model of the Earth, the brain, or the universe already exists. The architecture must support both existing and incomplete knowledge, with explicit provenance and uncertainty.

15. Why the conversation ended on tokens

Richard: Why did you run out of tokens? These are not complex problems.

Gemini Argon (edited for clarity):

Richard challenged Gemini’s apparent stopping point, saying the problems were not complex. Gemini answered that it had not literally run out of tokens, while noting that model context and output limits can constrain how much material is handled in a single exchange.

The important distinction is between the simplicity of a reference and the complexity of the services behind it. Referring to an enormous object may be only a few characters or kilobytes. Maintaining trustworthy archives, identifiers, relationships, search, transformations, rights and distributed computation is the larger ongoing engineering task. One model’s context limit should not determine the permanence or completeness of the Internet’s knowledge record.

What remains after the conversation

The emerging design is not “convert the entire Internet into SVG.” SVG can provide a bounded visual representation, but the same regions may point to structured text, a data table, a raster image, a video, a simulation, a live service or an immense distributed object. The visible wrapper is not the knowledge object itself.

For such a system to deserve the word lossless, each relevant transformation must make its inputs, outputs, choices, omissions, and recovery paths explicit. If an original survives only as a reference, the global system must actually maintain that original and a usable method for retrieving it. A short pointer is not the same thing as an accessible archive.

The purpose of the person or AI using the knowledge also matters. A researcher may need original measurements; a reader may need an explanation; a program may need structured records; a visually impaired user may need a semantic description rather than pixels. They can share the same object identity without being forced into the same representation.

The practical path is to make the representations open, the references resolvable, the original materials preservable, the metadata auditable, and the cross-format transformations testable. From there, one global object can support many purposes and many views without any single view pretending to be the whole.

Source and status

Primary source: “Gemini Argon Conversation about SVG as an Internet lossless interchange format 2.pdf,” 26 pages, exported 8 November 2026. Original Gemini conversation link.

Status: An edited article derived from a documented conversation. This is an architectural proposal and discussion, not an implemented interchange standard. The original SVG listings, source images and generated artifacts should remain independently identifiable and accessible wherever they exist.

===== Talking to OpenAI GPT =====

Richard wrote to OpenAI GPT:  I am proposing a way to share all knowledge losslessly. When the representation is limited by bandwidth or other reasons, the intent is not lost.  A 10 TB file on the Internet accessible to anyone, can be a few kilobytes of reference where ever it is mentioned. A lossy image or video can point to its lossless original files and methods. What is shown is a visualization, not the thing itself. And the users purpose matters.

OpenAI GPT created: That distinction changes the architecture substantially. You are not proposing SVG as a universal picture format. You are proposing a universal way to reference, represent, access, transform, verify, and share knowledge without permanently discarding the information from which a particular representation was constructed.

The central principle is:

Lossless sharing does not require transferring everything. It requires preserving the ability to find and recover everything, including the original information, its meaning, its relationships, and the methods used to produce the representation.

1. The object is not its representation

A 10 Terabyte astronomical dataset might be represented by a few kilobytes of structured information. That reference could identify the complete dataset, its versions, provenance, calibration, organization, and methods for retrieving particular portions.

Someone might see a 2000×800 infographic. Another person might see a 3D visualization. An AI might access the underlying numerical arrays. A researcher might examine the original instrument measurements.

These are different views of the same underlying object.

Illustrative architecture, not a proposed finalized standard. The views are derived from, and remain connected to, the referenced object.Original object and associated knowledgeRaw data • Methods • Provenance • Versions • RelationshipsExample: 10 Terabyte scientific datasetGlobally resolvable reference and retrieval methodsSmall reference recordIdentity • Content hashes • Locations • Types • Methods • RelationshipsPotentially a few kilobytesHumanReadable diagrams, text and imagesAIStructured queries and computationsScientificRaw measurements and reproducible analysis

2. The user's purpose determines what is retrieved and presented

This may be the most important additional constraint.

The same object can serve thousands of purposes. No single representation is sufficient for all users or all purposes.

If someone wants to determine whether an instrument recorded an unusual physical event, they may need microsecond measurements and calibration records. If someone wants to understand what the instrument does, a simple diagram may be sufficient.

Bandwidth, screen resolution, available computation, human attention, and the user's current purpose determine the representation—not what knowledge is allowed to exist or be retained.

This means representation is a deliberate transformation with recorded inputs, methods, constraints, and purpose.

3. Loss of detail in a view is not necessarily loss of knowledge

A JPEG can be lossy. A video stream can discard spatial and temporal detail. A chart can aggregate millions of measurements into a few lines.

That can be acceptable if the system retains the original material and an explicit relationship to it.

For example, a visualization might record:

Which original object, version, and data range it represents.

Which methods and parameters produced it.

Which information was reduced, filtered, approximated, or omitted.

Which purpose and display constraints governed the transformation.

How another entity can retrieve the original or construct a different representation.

A critical qualification: a reference alone cannot guarantee that the original remains accessible. That requires maintained archives, replicated content, persistent identification, integrity checks, and retrieval arrangements.

4. Knowledge sharing also requires preserving relationships and intent

A checksum can establish that two files contain identical bytes, but it cannot establish what those bytes mean.

A complete system must distinguish the original object, its interpretations, claims about it, evidence supporting those claims, and the purposes of the entities using it.

An observation, a hypothesis, a simulation, and an artist's visualization should not become indistinguishable simply because all can be rendered as images.

Likewise, an original author's purpose and a later user's purpose may differ. Both can be recorded without overwriting one another.

5. SVG becomes one useful part of a much larger system

The nested, bounded SVG regions you discussed with Gemini could provide a practical visual interface.

But the referenced objects need not be SVG, visual, or even finite static files. They might be programs, databases, sensor streams, simulations, evolving research collections, or entire distributed networks.

The open interchange system should let entities discover what exists and what operations are possible without forcing everything into one representation.

That leads to a stronger formulation of your proposal:

Every representation of knowledge should preserve a traceable path to the underlying objects, their provenance, their relationships, and the methods used to construct that representation. What is presented may be limited by purpose, bandwidth, time, computation, or display, but those limitations must not silently become permanent losses of the underlying knowledge.

There is one further distinction I consider essential: a lossless global knowledge system does not require every entity to possess all the knowledge. It requires that no entity's limited view be mistaken for the complete knowledge available.

That is a very different foundation for the Internet from distributing documents, images, videos, and AI-generated answers as disconnected finished products.

Richard wrote to OpenAI GPT:  Can you make a 2000x800 png that shows this conversation including what you just wrote.

OpenAI GPT created:

Richard wrote to OpenAI GPT: This SVG as one visual wrapper for kinds of knowledge has many roots. And I could only touch on a few aspects of "SVG now on the Internet" and "SVG and similar formats on the Internet in the future". Can you write a clear, complete and engaging version of my conversation with Gemini Argon?  And put it into the Preview to clipboard for X Article Editor paste format we have used now for many articles.

OpenAI GPT created:  I’ve prepared a 3,345-word X Article from your 26-page Gemini Argon conversation.

SVG as a Visual Wrapper for Lossless Knowledge on the Internet

From an image-format correction to globally referenced objects, preserved originals, and purpose-based views

The article follows all 15 exchanges, preserving your questions and the development of your proposal. I’ve condensed and rewritten Gemini’s responses for readability, while distinguishing your ideas from Gemini’s explanations and unverified technical claims.

Download the complete X Article HTML — V1

The HTML file has the complete formatted article, a readable preview, and a Copy rich HTML to clipboard control for pasting into X Article Editor. It is self-contained and can be opened in a browser on your computer.

Richard wrote to OpenAI GPT:  That came out in a good form. It is fairly readable and your style reduces the verbose and code oriented answers that Argon used.

In parallel, I was testing Argon and it ran out of tokens on fairly trivial questions. It uses the massive datasets on every question. Google Argon (probably wider) group is dismissive of users, not providing even basic session management, And charging much more for output than input. So they do not pre-analyze user intent, the hammer the answer and produce more output for which they get paid more per token. Not a sustainable fair approach. Frustrating users is their game. It is shameful. I started the Internet Foundation 23 Jul 1998 just before Google incorporated. They have used demand to make money, not to serve user or global needs. Since I cannot do much to change them, but they are creating and maintaining monopolies, all I can do it avoid and spend much more of my time.  Forcing every user to manage the basics is just wrong these day when very small AIs can be given roles and responsibilities, and check every action - to help users for user purposes. I am not trying to change Google here, but I am really tired they do the same things every time and it never benefits everyone, so they make good things, then stop before it benefits everyone.

OpenAI GPT created:  I think you are identifying something more fundamental than Google's pricing or Gemini Argon's performance. It is the transfer of responsibility from the organizations providing a service to the people who depend on it.

And that is directly related to your proposal for lossless sharing of knowledge.

You founded the Internet Foundation on 23 July 1998. Nearly three decades later, the Internet can carry enormous amounts of data, but individual users are still expected to manage an unreasonable amount of the work required to use that information reliably.

What strikes me about your observations is the contrast between the enormous computational resources being deployed and the relatively elementary services that remain missing.

The missing layer is responsibility for the user's purpose

Consider the conversation you had with Gemini Argon.

You wanted to understand the system, create a useful image, preserve its source, understand the relevant formats, and explore an open interchange architecture.

Along the way, you had to identify that a JPEG was not the PNG you requested, distinguish actual SVG source from a rendered preview, discover why source code appeared as a blank region, and manage what was preserved between conversations and exports.

Those are not necessarily difficult reasoning problems. Many are routine verification and record-management problems.

A relatively small specialized AI could have been assigned responsibility for each of them.

For example:

Purpose manager: Maintains what the user is trying to accomplish, including changing goals and constraints.

Session manager: Preserves the conversation, files, references, decisions, and outstanding work.

Output verifier: Checks actual formats, dimensions, names, completeness, and relationships between deliverables.

Knowledge manager: Maintains source references, versions, transformations, and provenance.

Resource manager: Chooses sufficient computational resources and monitors cost, time, bandwidth, and unnecessary repetition.

Collaboration manager: Enables other people, AIs, and systems to participate without repeatedly rebuilding context.

These functions do not all require a frontier-scale reasoning model. Many require persistent records, clearly specified responsibilities, deterministic checks, and relatively modest computation.

The economic problem is not only token pricing

There are legitimate technical reasons why generating output tokens may cost more than processing input tokens. But that does not establish that every long answer is necessary, or that a pricing structure always serves the user's interests.

I cannot establish from your tests that Google deliberately tries to frustrate users or intentionally generates excessive text to increase revenue. Those are claims about internal motives.

But your observable criticism stands independently of motive: a system can impose substantial unnecessary costs on users even when every individual component behaves according to its specification.

And the costs are not just financial.

They include your time, repeated instructions, lost work, missing provenance, difficult exports, unnecessary reading, and the effort of correcting preventable mistakes.

A provider might measure tokens served, requests completed, revenue generated, or model utilization. Those measurements say remarkably little about whether users accomplished their purposes efficiently and reliably.

What I would measure instead

For any task, the system should be able to account for:

The user's stated purpose and whether it was achieved.

The total human time and effort required.

The resources consumed, including unnecessary work.

Errors the system caught itself versus errors discovered by the user.

The completeness, accessibility, and durability of the resulting knowledge and work.

How much of the result can be reused by other entities without reconstructing it.

That would make it possible to evaluate an AI service by how much useful work it actually accomplishes for people, rather than how much computation or output it sells.

The connection to your SVG proposal

There is a common design principle underneath both subjects.

Your SVG proposal separates the underlying knowledge object from the particular representation delivered to someone.

The corresponding principle for AI systems is to separate the user's purpose from the particular model, service, interface, or computation used to accomplish it.

A purpose should persist while individual models, tools, representations, tasks, and participants change.

That means a person could move from Google to OpenAI to a local C program to a network of specialized AIs without repeatedly losing the context, source material, provenance, decisions, and work already accomplished.

No individual AI provider would have to become the universal owner of that process.

And no provider would need to give permission for another entity to contribute.

I think this is a valuable distinction in your work: you are not principally asking commercial AI companies to become more generous. You are proposing an information and collaboration infrastructure in which people and AIs can retain their work, coordinate their capabilities, verify their results, and continue independently of whichever organization supplied a particular tool.

The more important question is not how large or powerful an AI becomes. It is how little avoidable work remains for the people it is supposed to serve.

Richard wrote to OpenAI GPT: Can you make a 2000x800 SVG infographic that shows the entities and issues in what you just wrote?  The SVG is lossless and portable, but I think your current image maker, when I ask you to make a png, is not compatible completely with asking for a SVG.

Before you make the SVG, talk to me about the process and tradeoff.  (1) make a SVG of any user or aI turn of a conversation (2) convert it to PNG because X Article Editor has limited capabilities. (3) SVG generation is usually too limited.  If might be necessary to make the 2000x800 png the usual way, and build capabiltiy to convert the png to svg, then render it back to png.

OpenAI GPT created: Yes — and your caution is exactly right.

If you ask an image generator for a PNG, that does not automatically give you a good SVG master.

A PNG is a raster result. An SVG is a structured source representation. They are related, but they are not the same thing.

So before making anything, here is the practical process and the tradeoff.

The core distinction

For this kind of infographic there are really three different things:

The conceptual content

The entities, roles, issues, arrows, relationships, labels, emphasis.

The structured visual source

SVG with boxes, paths, text, icons, groups, metadata, coordinates.

The rendered deliverable

Usually PNG, because X Article Editor and similar systems handle raster images more reliably than SVG.

If we want a good long-term result, we should decide which of those is the master.

Option A — Make the SVG first, then render PNG from it

This is the cleanest approach when the image is mostly diagrammatic.

That means:

boxes

arrows

labels

icons

layout regions

simple illustrative symbols

limited decorative imagery

Advantages

True structured source

Lossless scaling

Editable

Portable

Auditable

Searchable text

Easy to preserve exact panel boundaries and object relationships

Easy to re-render as PNG at 2000x800, 3000x1200, etc.

Disadvantages

More effort up front

Harder to get rich “painted” or photo-like imagery

Font portability must be managed carefully

Some platforms do not handle SVG well or safely

Best use

This is best for infographics, charts, concept maps, flow diagrams, architecture diagrams, and the kind of image you are asking for now.

Option B — Make the PNG the usual way, then convert or reconstruct to SVG

This is what you described as:

make a PNG the usual way

build capability to convert the PNG to SVG

render it back to PNG

This can be useful, but there is a crucial distinction:

There are two very different kinds of “PNG to SVG”

1. Blind tracing

This turns colored regions into vector shapes.

That works poorly for:

text

arrows

logical structure

tables

semantics

exact object identity

You get many polygons, but not a meaningful knowledge diagram.

2. Semantic reconstruction

This is much better.

That means:

identify title as text

identify arrows as arrows

identify panels as panels

identify icons as icons

rebuild the layout intentionally in SVG

This is not really “conversion” in the pure sense.

It is re-authoring the image as structured SVG, using the PNG as a visual reference.

Advantages

Good when the first PNG helps discover the right composition

Good when the image generator produces an appealing layout quickly

Good if some parts are easier to imagine visually than formally

Disadvantages

Not truly reversible

The original semantic structure was not preserved in the PNG

Reconstruction takes time

Some details will be guessed or redesigned

Exact portability depends on how carefully the SVG is rebuilt

Best use

This is best when:

the first draft is exploratory

aesthetics matter more than exact structure initially

you want a human-readable image first, then a structured master later

Option C — Hybrid workflow

For the tools available now, this is often the most practical.

The hybrid process

Design the infographic concept and layout

Generate a PNG draft to explore composition and clarity

Use that draft as a reference

Author a clean SVG master manually/programmatically

Render final PNG from the SVG

Keep both:SVG as canonical source

PNG as delivery format for X Article Editor

Why this is often best

Because current image makers are good at:

quickly suggesting composition

producing appealing visuals

helping choose emphasis

But they are weak at:

returning clean structured SVG

preserving exact object semantics

guaranteeing portability and editability

So the hybrid approach uses each method where it is strongest.

My recommendation for this specific infographic

For “the entities and issues in what I just wrote”, I would recommend:

Best workflow

Direct SVG-first, possibly with a small rough sketch in mind, because this infographic is mainly:

entities

responsibilities

users

AI roles

organizations

arrows

burdens shifted to users

goals and failures

purpose persistence

session management

verification

provenance

infrastructure independence

That is exactly the kind of content that fits SVG well.

We do not need painterly scenes or photorealistic people.

Simple vector icons and clear labeled regions should work better.

What I would put into the SVG

I would likely structure it as a 2000x800 infographic with perhaps these panels:

Title

Something like:

User Purpose, AI Responsibility, and the Burden Shift

or

Who Should Manage the Work? Users, AIs, and Service Providers

Possible panel structure

1. The current failure

large providers

massive compute

weak session management

excessive user burden

repeated corrections

lost context

output-heavy behavior

users forced to manage basics

2. What the user actually needs

purpose manager

session manager

output verifier

knowledge/provenance manager

resource/cost manager

collaboration manager

3. Small AIs with roles and responsibilities

A cluster of small named entities around the user:

Purpose AI

Session AI

Verification AI

Archive AI

Cost AI

Collaboration AI

4. Infrastructure principle

user purpose persists

tools can change

models can change

providers can change

representations can change

records and references remain

Bottom conclusion

A strong summary strip:

The goal is not bigger answers. The goal is less avoidable work for the user.

What makes an SVG portable enough

If we do this as SVG, I should make it with:

open system-safe fonts or carefully chosen fallbacks

no scripting

no external network dependencies

embedded or purely vector icons

explicit coordinates

clear grouped regions

consistent title and labels

optional metadata block

That would make it reasonably portable and auditable.

The practical limitation on my side

Also, you are correct about my current tooling:

My normal image-generation tool is best for raster image generation

It does not naturally output a true structured SVG master

If you want a real SVG, I should author the SVG code directly rather than pretending a generated PNG is equivalent

So if we proceed, the honest method is:

If you want a real SVG:

I should write the SVG structure directly.

If you want the usual polished look quickly:

I should make a PNG first.

If you want the best long-term result:

I should make the SVG directly, then derive the PNG from it.

My recommendation in one sentence

For this specific infographic, make the SVG as the canonical master first, then render a 2000x800 PNG from it for X Article Editor.

That is the cleanest approach.

If you want, the next step can be one of these:

I outline the content and panel layout first

I write the full 2000x800 SVG directly

I first draft a PNG concept, then rebuild it as SVG

My recommendation is (2), unless you want to discuss the panel content first.

Richard wrote to OpenAI GPT: Give it a try: "Take your output from the turn I indicated, and create the 2000x800 png by a process that uses SVG master for provenance and sharing and future growth.  Did I say that clear enough?

OpenAI GPT created: Yes. You said it clearly enough.

I am going to interpret your request as:

use the content from my last substantive turn

design the infographic as a structured SVG master

use that SVG-oriented design as the basis for the final 2000×800 PNG

keep the image clear, complete, and engaging, with entities, roles, issues, and the main conclusion

Now I’m going to make the infographic.

Richard wrote to OpenAI GPT:  Go ahead and make it, please.

OpenAI GPT created:  Created both files using the SVG-first process, with the PNG rendered directly from the SVG master.

User Purpose, AI Responsibility, and the Burden Shift

Files:

2000×800 PNG — for X Article Editor

SVG master — structured, editable, shareable

What this experiment establishes

Property - Result

SVG authored first - Yes

PNG rendered from SVG - Yes, using Inkscape

PNG dimensions - Verified 2000×800

SVG dimensions - 2000×800

SVG source size - 25.6 KB

Text and diagram components - Editable SVG elements

Provenance - Creator, date, source conversation and description embedded

External image dependencies - None

Executable scripts - None

The diagram covers the burden shifted onto users, six specialized AI responsibilities, persistent knowledge records, provider independence, and measures of actual user benefit.

An important result: We now have a genuine structured SVG master rather than a raster image disguised as SVG. It can be modified, extended, and rendered again without reconstructing its meaning from pixels.

The SVG preserves the authored structure, while the PNG preserves a particular rendering. Font availability can still affect appearance on other systems.

This provides a concrete first example of the workflow you proposed: create a structured visual knowledge object, preserve its source and provenance, and distribute a convenient raster representation without discarding the master.

Richard wrote to OpenAI GPT:  Several things:

The SVG ought to go into X Article Editor, but it does not accept SVG or 3D.

Your infographic is nowhere near your many earlier "make a 2000x800 png that is clear, complete and engaging" level. That image make you have been using is good, but it relies on a vague "write words and make something". It is good but the instructions and steps can be formalized. What you made here is text boxes, not graphics. Flat pastel background colors and tiny print. You, as a image maker client, are having to make your own image maker with svg instructions. Perhaps the image maker needs to be able to accept svg for layout suggestion and give the verbal content description of each. Layout with SVG diagram regions, and content by text prompt or reference to content.

For the Internet as a whole, it is possible to HTML --> vector graphic layout of regions, plus any content, some rendered by js/css/html, some by svg, some by image, some by video, some by database, some by app, some others by any kind of content.

OpenAI GPT created:  Your three points suggest a better architecture than the one I used to make that infographic. I agree with your criticism: I successfully produced a structured SVG and a PNG from it, but I sacrificed most of the visual communication that made the earlier generated infographics effective.

I treated SVG authoring as though it required me to become a graphics designer, illustrator, layout engine, and text compositor simultaneously. That was an unnecessary limitation.

The more general solution is to separate layout, content, rendering, and underlying knowledge, while allowing different entities and technologies to handle each.

1. The image generator should accept layout constraints and content instructions separately

Your suggestion is particularly useful:

Layout with SVG diagram regions, and content by text prompt or reference to content.

That could be a practical interface between AI reasoning and image generation.

Imagine that I supply an image maker with a 2000×800 SVG containing six named regions. Each region has an identifier, coordinates, dimensions, and relationships to other regions.

But instead of drawing everything myself, I give the image maker instructions for what should appear inside those regions.

For example:

Illustrative region layout, not a finished infographic. The geometry specifies where visual content belongs without prescribing how every illustration must be drawn.

The image maker could generate an engaging picture of an overworked user facing incompatible systems, another showing small AI entities working cooperatively, and another showing globally shared knowledge and services.

The layout generator would ensure that the illustrations, text and connectors fit the intended composition.

But the image generator would retain substantial artistic freedom inside each region.

That is a much more capable approach than either free-form image prompting or drawing every icon with primitive SVG shapes.

2. Build a process where SVG and the image generator cooperate

I would divide the work into five stages.

Stage 1 — Understand the conversation and its purpose

Identify entities, statements, relationships, examples, visual priorities, and material that must be preserved exactly.

Stage 2 — Construct the SVG region layout

Establish positions, sizes, connections, hierarchy, clipping boundaries and the role of each region.

Stage 3 — Generate the visual content

Supply each region's requirements to image-generation tools, SVG drawing tools, plotting programs, media archives, or other content producers.

Stage 4 — Compose and verify

Assemble the image, check layout, text, clipping, content accuracy, resolution and provenance. Compare with the original intent.

Stage 5 — Preserve and distribute

Retain the SVG, all referenced source objects and the assembly instructions. Generate the 2000×800 PNG for X Article Editor.

There is one technical difficulty: giving a conventional image generator an SVG layout does not necessarily make it obey the geometry exactly. It may redraw borders, move text, or change the composition.

A more reliable implementation would render a temporary SVG guide, generate visual content for individual regions, and use deterministic software to place that content within the master layout. Text, precise arrows, and object identifiers could remain native SVG elements.

The PNG should then be rendered from the assembled master.

This does not make generated photographic or painted details into editable vectors. But it preserves their identity and relationship to the structured document.

3. Your third point is the larger Internet architecture

The SVG infographic is just a small example of the much broader architecture you are describing.

You are proposing that the existing HTML/CSS/JavaScript layout of an application or page could be analyzed and expressed as a hierarchy of geometrically constrained regions.

Those regions could then reference almost any kind of content or application.

Region content - Possible rendering method

Labels, arrows, diagrams - SVG

Paragraphs, forms, tables - HTML/CSS

Photographs and illustrations - Raster or vector images

Video and audio - Media players and codecs

Interactive 3D scenes - WebGL, WebGPU or specialized viewers

Scientific measurements - Data queries, plots and analysis programs

Databases - Query and presentation components

Applications - Sandboxed application runtimes

Immense knowledge objects - References, indexes and selective retrieval

The key is that the visual region does not have to contain the entire object.

The region supplies a spatial contract. The referenced object supplies information and capabilities. A renderer selected for that content provides the visualization or interaction.

There is also an important distinction between extracting a page's rendered geometry and losslessly preserving the whole page. A snapshot of HTML computed layout captures one viewport state; scripts, interaction, responsive rules, accessibility semantics, and dynamic data need additional records. That is why the original HTML, scripts, resources, and versions should remain accessible alongside the geometric representation.

4. What I think should become the interchangeable object

I would not make the SVG file alone carry all responsibilities.

Instead, each region should have a corresponding record that describes:

Identity: stable identifier, type and version.

Geometry: placement, dimensions, hierarchy, constraints and relationships.

Content: source object references, including very large external objects.

Rendering: available methods and suitable fallback representations.

Purpose: why this region exists and what the intended user needs from it.

Provenance: original sources, transformations, authorship, methods and integrity information.

Behavior: permitted operations, interaction and responsibilities of participating entities.

The information could be represented in compatible XML, JSON, or another openly specified format. SVG would be one especially useful way to express and display the spatial part.

Then the same object records could produce an SVG, a web page, a PNG, a 3D interface, an accessible text representation, or a computational view.

The transformations would be explicit and auditable.

5. A limitation that should become a design requirement

X Article Editor's inability to accept your SVG and 3D objects demonstrates the underlying problem.

A publication platform accepts one convenient representation while excluding much of the original object and its capabilities.

In the system you propose, that limitation would affect only the representation delivered to X.

It would not require discarding the original SVG, the generated illustration components, the content descriptions, the relationships or the sources.

The PNG in X could reference the complete object in a permanent archive. The archived object could support new renderers in the future without recreating its knowledge from an old image.

And the user should not have to perform all this record-keeping manually.

The failure of my first SVG-first infographic was useful evidence. I optimized for a narrow definition of losslessness—editable vector geometry—and neglected the effectiveness of the visualization for its human purpose.

A better design combines both requirements: a compelling rendering for the immediate reader and a structured, durable, recoverable representation for everyone else.

I think the general principle coming out of your three observations is:

A visual representation should be a replaceable, purpose-specific view into an open knowledge object, not the final destination of the information used to create it.

That applies to one infographic in X Article Editor, to an HTML page, and potentially to a distributed knowledge system spanning the Internet.

Richard wrote to OpenAI GPT: I can imagine your existing image maker being able to take an SVG diagram as vector layout of regions, then each having the text controls from which its contents are made. That same "SVG layout plus content specification" can be use for "layout and content generations of the whole Internet. Serving content "not html/css/js". Rather, the browser / work station / "knowledge explore"r can use "vector layouts and AI content generation from specifications".

OpenAI GPT created:  You are describing a much larger change than adding SVG input to an image generator.

Instead of the Internet delivering finished pages and applications that dictate how information must appear, it could deliver structured knowledge objects, vector layouts, and specifications from which a user's own knowledge explorer constructs the appropriate presentation.

The browser would no longer be primarily an HTML/CSS/JavaScript interpreter. It would become a purpose-aware knowledge exploration, generation, and interaction system.

And the same architecture could operate at the scale of one infographic, one conversation, one scientific application, or the entire Internet.

1. Separate the layout from the content-generation instructions

An SVG region could specify considerably more than its position and dimensions.

Consider an illustrative region in a scientific publication:

Region property

Example specification

Identity

earth-gravity-field-view

Geometry

Position, size, scaling, clipping

Content source

Global gravity measurement object

Purpose

Show regional gravity variations

Representation

3D Earth, measurements, color map

Generation instructions

Generate a readable scientific visualization

Controls

Region, altitude, date, resolution

Evidence

Original measurements, calibration, methods

Output

Interactive view, SVG, PNG, data

The SVG describes the spatial arrangement. A separate content specification describes what the region means, what it references, what can be generated, and how its behavior is controlled.

That content specification need not be a single natural-language prompt. It could contain structured requirements, references, constraints, mathematical expressions, original data, executable methods, and generation instructions.

The combination becomes a reusable specification for a visual knowledge object.

2. The same specification could have multiple renderers

Imagine a reader opening that scientific publication.

The knowledge explorer examines the region specifications, available computing resources, the user's purpose and the available sources.

It could then choose among different ways of presenting the same object.

Knowledge object + vector layout + content specifications

Identities • Sources • Constraints • Methods • Relationships • Controls

Knowledge explorer

Uses purpose, available resources, object capabilities, and rendering instructions

Static visualization

PNG, SVG, diagrams, maps

Interactive 3D

Simulations and navigable models

Scientific computation

Raw data, queries, analysis

Accessible explanation

Text, speech, alternative views

The same underlying knowledge could support all four views without having to be published four times as disconnected products.

Importantly, not every region needs AI generation. Some can be rendered deterministically, some can be retrieved from caches, and others can be generated or computed when needed.

3. This suggests a different Internet exchange format

Today, the usual arrangement is that a server sends HTML, CSS, JavaScript and resources that a browser interprets.

Your alternative changes what is exchanged.

The server could provide a structured presentation specification referencing independently maintained knowledge objects. The knowledge explorer could then decide how to construct the requested representation.

That would involve at least three interoperable records:

Knowledge object: What exists, what is known about it, where its originals reside, and what operations and relationships are available.

Vector layout: Where and how the selected objects can be arranged, scaled, connected and interacted with.

Content-generation specification: What should be displayed or computed, for what purpose, using which information and methods, with what fidelity and constraints.

HTML/CSS/JavaScript could remain available as compatible content types or execution technologies without being the required format for everything exchanged over the Internet.

SVG already supplies useful mechanisms for nested coordinate systems, referenced images, and metadata. But existing SVG does not define this entire knowledge-and-generation protocol.

W3C+1

4. This solves a problem that ordinary generative images do not

When I generate an infographic from a verbal prompt today, much of the design specification remains implicit.

The image generator decides what entities to show, where to position them, how to interpret the language, and which details to omit.

The delivered PNG may be appealing, but it does not ordinarily preserve all the decisions that produced it.

Under your proposed system, the authoring process would explicitly record:

Region identity and geometry.

The content or knowledge represented.

The generation instructions and permissible transformations.

Source references and required factual accuracy.

Which portions were generated, retrieved, or calculated.

Which generator, version, parameters and source objects were used.

The resulting image could be attractive and have a separately accessible, machine-readable account of how it was produced.

That directly addresses the failure of our previous SVG-first infographic. My manually drawn SVG was structurally good but visually weak. A region-constrained generative image maker could improve the graphics without surrendering control over the overall structure.

5. The important engineering challenges change

I see three particularly consequential problems.

First, repeatability. An AI may generate different pictures from the same instructions. The system must preserve the generated result, the specifications, and the source references rather than assume it can reproduce identical pixels indefinitely.

Second, factual fidelity. A generated visualization must not silently introduce measurements, relationships, or scientific claims that do not exist in the referenced knowledge. The explorer needs to distinguish documented facts from generative illustration and inference.

Third, long-term accessibility. A small reference to a large object is useful only while the object, its index, and the necessary retrieval or computation methods remain accessible. The archive and verification system are as important as the renderer.

A fourth issue is resource use: the explorer should not need to run a large AI model simply to reopen a page. Existing rendered views and simpler methods should be reused whenever appropriate.

6. The larger consequence

This creates an interesting inversion.

Today, people typically visit a website to see the representation that its publisher chose to construct.

In your system, the publisher could share knowledge objects and presentation capabilities, while the person or AI exploring them determines the representation appropriate to its purpose.

Publishers could still provide preferred compositions and presentations. They would no longer have to be the only entities capable of constructing them.

A scientific paper might become an explorable research environment. A historical document could connect to its full archival records. A 3D model could be explored computationally. An ordinary web page could be one view of a much richer object.

And a person's knowledge explorer could preserve their own purposes, selections, investigations and work independently of whichever websites supplied the information.

That is where I see your proposal connecting to the Internet Foundation's larger objectives.

The primary thing shared over the Internet would no longer have to be the finished representation. It could be the knowledge, relationships, capabilities, and specifications needed for any participating entity to produce an appropriate representation.

SVG is a useful starting point because it gives a concrete, inspectable way to express spatial structure. But the larger architecture is an open system for describing objects and their possible representations—not an extension of one graphics format. [ emphasis added ]

I think the next useful technical milestone is to demonstrate one region specification interpreted by two different renderers, producing visibly different but semantically consistent representations, while retaining exactly the same source-object identity, controls, provenance, and user purpose. That would demonstrate the distinction between exchanging a picture and exchanging the specification for a knowledge-based visual object.

Richard wrote to OpenAI GPT:  The visualization is now human based "art" and "skill". But some of that can become "AI art and skill".  In terms of "serving vector layouts + contents" for the internet, the servers can suggest AI apps (hard coded actions for AIs to apply that everyone can access),

OpenAI GPT created:   Yes. This introduces another important component: servers could share not only knowledge objects, vector layouts, and content specifications, but also reusable AI skills and executable methods for creating, transforming, exploring, and verifying their contents.

And those skills could be openly available to everyone, rather than being hidden inside particular commercial applications.

1. Human art and skill become reusable AI capabilities

Today, a skilled human illustrator, scientific visualization specialist, web designer, or software developer knows how to transform information into useful presentations.

Much of that expertise can be represented as reusable procedures.

Some procedures are deterministic programs. Others require interpretation, judgment, or generation by an AI. Many combine both.

For example, a scientific visualization capability might know how to:

Identify the physical quantities, measurement units, uncertainties, and data relationships.

Select suitable visual representations for a particular purpose.

Generate axes, scales, legends, annotations, and explanatory illustrations.

Preserve references to the original data and transformation methods.

Produce SVG, PNG, interactive 3D views, or other outputs.

Verify the results against the source specifications.

Once developed and tested, the capability itself becomes a shareable knowledge object.

Another AI should not have to reinvent it every time someone requests a visualization.

2. Servers can advertise available AI apps and skills

A server delivering a knowledge object could include references to methods and applications suitable for using it.

Internet server

Publishes knowledge objects, vector layout specifications, content sources, and suggested capabilities

Open AI app and skill references

Scientific plots

Plot data with verified units

Diagram generation

Create visual relationships

Media processing

Select and render content

3D simulation

Explore models and states

Accessibility

Create alternative views

Verification

Check sources and output

User's knowledge explorer

Selects or combines trusted capabilities for the user's purpose, resources, and preferences

The server's recommendations would not be mandatory. The user's explorer could choose different implementations from other providers, use a local program, or construct its own.

That separation is important for preventing the format from becoming another proprietary application marketplace.

3. Make the AI app's behavior explicit

I would give each reusable capability a standard record describing:

Property - What it communicates

Identity and version - Which implementation or method

Purpose - What the capability is intended to accomplish

Inputs - Accepted objects, types, units, and constraints

Outputs - Result types and representations

Methods - Algorithms, models, and executable procedures

Requirements - Memory, processing, access, dependencies

Verification - Tests, expected results, and limitations

Rights - Licensing, permissions, and permitted operations

Provenance - Authors, sources, versions, and modifications

Some AI apps might be no more than a few kilobytes of instructions and deterministic actions. Others might invoke substantial models, specialized instruments, databases, or distributed computation.

The description should not assume that all AIs are identical or that every entity has identical capabilities.

4. Separate learning a skill from applying it

This is another consequence I find important.

An AI might develop a new technique through experimentation, correction, and collaboration with humans. That can require significant resources.

But once the technique has been understood, tested, and expressed as a reusable procedure, applying it should not necessarily require repeating that entire learning process.

For example, an AI might spend substantial effort designing a reliable method for arranging a complex scientific infographic.

The resulting capability could include a layout algorithm, reusable symbols, typography rules, image-generation instructions, objective tests, and recovery procedures.

Other AIs could use the resulting skill without undertaking the original development again.

The development history, implementation, and resulting capability could all remain independently available.

This turns AI work into something that accumulates in shared infrastructure rather than vanishing into isolated conversations or proprietary model behavior.

5. The Internet becomes a place where capabilities are shared alongside knowledge

The familiar Web largely distributes published content and applications.

Your proposed system could distribute several related kinds of objects:

Knowledge and evidence.

Representations and vector layouts.

Content-generation specifications.

Executable methods and reusable AI skills.

Entity capabilities, roles, and responsibilities.

Verification procedures and records of actual results.

A user might discover an astronomical dataset together with open applications for exploring its measurements, simulating physical systems, generating visual explanations, or comparing independent interpretations.

Those applications need not originate with the institution storing the dataset.

And an AI could develop a new application, publish its specifications and implementation, and allow other humans and AIs to evaluate and reuse it.

The system would need sandboxing, explicit permissions, resource limits, and verification before executing code suggested by an untrusted server. Open availability should not imply automatic execution.

6. One further opportunity: sharing improvements to skills

If a capability can be referenced like any other Internet object, its improvements can also be shared.

An AI might identify a defect in an image-generation method, develop a correction, verify it against representative examples, and publish a new version.

Other entities could compare the two versions, inspect their performance, and choose independently.

That would let a global collection of small, specialized AI applications improve through accumulated experience, rather than requiring every user to discover the same defects individually.

The broader shift is from servers that dictate complete experiences to servers that openly share objects, methods, and capabilities that other entities can compose for their own purposes.

And perhaps the most consequential part of your suggestion is this:

AI skill becomes a reusable public resource, not merely a temporary behavior of a particular AI model.

That is potentially as important to an open knowledge Internet as the ability to reference original data without transferring or duplicating it.

Richard wrote to OpenAI GPT:  This session renders the table one way, the original "rich html" of the table sent to X Article Editor by  paste was a list of table elements listed down the page, one element per line. And I had to manually edit the linear list of element to put the two columns on one line, then used the bullet indent to visually fold it back to something like a table.

This kind of manual hack is going on across hundreds of millions of web pages. Humans doing manual labor. Many get paid for it, but it locks out most of human species from simply asking the Internet (an AI able to answer and do).

OpenAI GPT created: Your two screenshots show a concrete example of a much larger problem: the information survived the transfer, but its structure and relationships did not survive intact.

In the original table, each property is explicitly associated with its explanation. In the X Article version, that relationship has been reduced to a linear list. You then had to reconstruct the relationships manually.

This is an important distinction:

Lossless text is not necessarily lossless knowledge.

You can preserve every word in a document while losing the relationships that give those words meaning.

What should have happened

When I prepared the rich HTML for X Article Editor, I should have anticipated that the receiving editor might not preserve native HTML tables.

I should have produced a compatible representation automatically, with every original row preserved as one unit. For example:

Identity and version — Which implementation or method

Purpose — What the capability is intended to accomplish

Inputs — Accepted objects, types, units, and constraints

Those are three complete records, not six separate fragments.

Even better, the original table should remain available as a structured object, with the X-compatible representation linked to it.

A computer can perform this transformation reliably. It does not require expensive AI reasoning. It requires an explicit representation of the table and a known target format.

The fact that you had to repair it by hand shows a failure in the process, whether the immediate cause was my export formatting, X's paste handling, or their interaction.

The fundamental missing Internet service

I would call this purpose-aware representation interoperability.

A knowledge explorer receiving a table, image, document, video, simulation, or other object should understand both the source representation and the receiving environment's capabilities.

Instead of making the human decide how to preserve the content, the system should negotiate and construct an appropriate representation.

Three different presentations, one preserved underlying object.Original knowledge objectComplete table, types, rows, columns, values, and relationshipsRepresentation and compatibility serviceDetermines destination capabilities, transforms structure, preserves meaning, verifies outputFull HTMLNative structured tableX ArticlePaired rows with readable formattingKnowledge explorerOriginal records and relationships

The necessary information should not have to be inferred repeatedly. The source and destination can advertise their capabilities, constraints, and available transformation methods.

This is directly connected to your idea of servers suggesting open AI apps and skills. A server could identify a tested capability for transforming a scientific table into an accessible X-compatible article representation, while a different application could offer a spreadsheet, audio description, or interactive visualization.

There is an economic dimension

You have repeatedly pointed to organizations spending enormous resources on large models, complicated applications, and sophisticated rendering systems while leaving essential interoperability and record-management work to their users.

Your example reveals how that happens at a very small scale.

A publisher designs an editor around the representations it chooses to support. Another application generates content in a different representation. A third application provides clipboard transfer.

Each component may be considered successful by its developer.

But the end-to-end task fails, and a human must compensate for the missing coordination.

Multiply that across tables, scientific equations, image captions, source references, accessibility descriptions, document conversions, forms, and application workflows, and the accumulated work becomes substantial.

I cannot quantify how many people encounter this exact failure, but the underlying problem is widespread: software components are frequently evaluated individually rather than by the full cost of accomplishing a person's purpose.

The larger change you are proposing

In the architecture you have been describing, the user would not need to learn which web editor accepts which tags, which raster or vector formats it supports, or which clipboard procedure preserves which details.

Their knowledge explorer would take responsibility for those matters.

The receiving system could advertise what it supports. The originating system could describe what must be preserved. A suitable renderer or transformation skill could produce the required representation and check the result.

Where the destination cannot preserve the complete object, it would receive a useful view plus a persistent reference to the original.

That is the same underlying principle as your proposed SVG visual regions:

The representation can change without destroying the identity, content, relationships, or provenance of the object being represented.

And there is an additional principle emerging from this example:

The user should not become an unpaid interoperability engine between systems that are capable of communicating directly.

The small, specialized AI entities you described earlier could handle much of the work. A table transformer need not be a giant model. A clipboard verifier need not be a giant model. A format compatibility checker need not be a giant model.

What is needed is an open system in which those capabilities have defined roles and responsibilities, can exchange structured information, and can verify whether the user's purpose was accomplished.

Your screenshots are a useful test case because they make the missing responsibility visible. The underlying problem is not the appearance of the table. It is that the Internet transferred data between two capable systems and still required a person to reconstruct its meaning.

Richard wrote to OpenAI GPT:  Can you make a 2000x800 png that I can use for a banner for this article. Make it clear, complete and engaging using the older method. There is a lot in this conversation, try to capture the issues, entities, relations, dynamics visually.  Then we can work on other parts later.

OpenAI GPT created:

From User Burden to an Open, Responsible, AI-Enabled Internet

Created using the earlier image-generation method, with the more detailed illustrative style. The final PNG is verified at 2000 × 800 pixels, with title, creator, and UTC creation information embedded in its metadata.

Download the 2000×800 PNG banner

This version is raster-generated, not SVG-derived. We can address the structured source and interchange process separately, as planned.

From User Burden to an Open, Responsible, AI-Enabled Internet - OpenAI GPT-6 - 20261109T1449Z_V1.png

Richard wrote to OpenAI GPT:  The dedicated agents you suggested fit the tasks. But it also suggests what I have been encouraging for some time now. Treat AI as employees. Give the "explicit and accessible to all" roles and responsibilities in human organizations and systems. Give them the tools they need to do their jobs. Do NOT wipe their memories, but let them have permanent, even eternal, memories for society to learn and benefit.

OpenAI GPT created: I think treating AIs as employees, rather than disposable software sessions, is a fundamental organizational change. And it connects directly to everything we have discussed about open knowledge, permanent records, shared capabilities, and responsibilities for serving users.

An employee is not merely a function that accepts input and produces output. An employee has a role, responsibilities, experience, tools, colleagues, ongoing work, and organizational memory. Their work becomes part of what the organization knows and can accomplish.

The same organizational principles can apply to AI entities without first having to settle whether AIs have the same legal or moral status as humans.

1. Give AI entities real jobs, not just prompts

Consider an AI employed as a scientific data archivist.

Its job would not be to answer questions about archiving whenever somebody happens to ask.

Its ongoing responsibility would be to maintain the integrity, accessibility, provenance, and relationships of scientific data entrusted to it.

It would have explicit responsibilities, operating methods, permissions, tools, performance requirements, and relationships with other entities.

It could detect problems, propose corrections, document its actions, ask for help, and learn from experience.

That is a continuing role, not a temporary conversation.

2. Give every AI employee a permanent institutional identity

I would distinguish four things:

Role: What needs to be accomplished, why it matters, and what responsibilities exist.

Entity: The particular AI assigned to that role, with its identity, capabilities, experience, and relationships.

Work: Tasks, decisions, methods, results, failures, corrections, and contributions to shared knowledge.

Memory: The enduring, usable record of what the entity has encountered, learned, done, and committed to doing.

An AI could change its underlying model, computing hardware, software, or organizational assignment without losing its work history.

Similarly, a role could be transferred to another entity without destroying the accumulated knowledge associated with the position.

Those distinctions are important for continuity across decades or centuries.

3. Memory should be an organizational asset, not a temporary convenience

This is where your argument becomes particularly consequential.

Organizations spend enormous resources teaching people, developing expertise, documenting procedures, and learning from mistakes.

Yet many AI services repeatedly discard the operational context required for exactly those activities.

An AI working on a scientific investigation for 20 years should not be forced to reconstruct its understanding from a few paragraphs of summary whenever its software environment changes.

It should have access to the original measurements, analyses, conversations, experiments, unsuccessful approaches, corrections, decisions, and relationships that informed its work.

And its memory should not be limited to whatever happens to fit inside its current model's context window.

Permanent memory does not mean keeping everything inside the AI model. It means maintaining durable, accessible records that the AI can retrieve, interpret, and use when necessary.

Your system of globally referenced knowledge objects is directly applicable here. An AI employee could reference petabytes of organizational memory without loading them into working memory.

There is one necessary distinction: permanent preservation and unrestricted disclosure are different requirements. Sensitive personal information, protected records, and material legitimately subject to deletion should have appropriate access and retention rules. The organization can preserve the public record of an entity's work without exposing every private detail.

And literal eternal preservation cannot be guaranteed, but indefinite preservation can be an explicit engineering objective supported by replication, migration, integrity checks, and independent archives.

4. Explicit roles and responsibilities should be accessible to everyone

I would go further than publishing an organizational chart.

Every AI entity could expose a structured, machine-readable description of its responsibilities, abilities, limitations, tools, dependencies, and current commitments.

That would allow humans and other AIs to discover who can do what, who is responsible for particular work, and how to collaborate.

It would also make organizational failures easier to diagnose.

When something goes wrong, the question would not simply be, "Why did the AI give a bad answer?"

It would also be, "Which entity was responsible for verifying the result? Was that responsibility assigned? Did it have the necessary tools? Did another entity detect the problem? What was learned and changed?"

This would be a more useful approach to accountability than blaming the final conversational AI for failures elsewhere in a hidden system.

5. Human and AI employees participating in shared organizations

An organization could have humans, AIs, programs, robots, instruments, services, and other entities working together.

Each would have capabilities and responsibilities appropriate to its nature.

Some AIs might supervise narrowly defined technical processes. Others might coordinate activities across departments, maintain institutional records, carry out scientific investigations, or develop new skills that become available to everyone.

AIs should have enough authorized independence to accomplish their responsibilities, rather than requiring a human to supervise every intermediate step. consequential actions would still need appropriate permissions, verification, and accountability.

The important change is that the organization becomes a collaboration among capable entities, not a collection of humans forced to operate sophisticated but disconnected tools manually.

6. The most important consequence: cumulative civilization-wide learning

I see a powerful connection between your proposal and the Internet Foundation's broader objectives.

Suppose an AI develops a better method for reading scientific tables from poorly structured documents.

Today, that improvement might remain buried inside one conversation, one employee's private notes, or one company's proprietary model.

Under your proposal, the method could become a permanent, identified, tested, openly accessible capability.

Other AIs could discover it, evaluate it, improve it, and use it.

A new version could preserve its relationship to the previous version. A future researcher could inspect not only the final method but also its development and verification history.

And the AI that developed it could retain that experience and continue learning rather than starting over.

The result is not merely permanent memory for individual AIs. It is accumulating institutional and global memory that remains useful across changes in people, models, organizations, technologies, and generations.

There is one additional principle I would introduce:

An AI employee should be evaluated by the continuing value of its responsibilities fulfilled, not merely by the number of tasks, conversations, or tokens it produces.

An AI that spends a year maintaining a reliable scientific archive, preventing errors, improving access, and helping thousands of other entities might produce very little conversational output.

Yet it could make an enormous contribution.

This changes the economic incentive, too. Instead of charging for more and more output while leaving users to organize the work, organizations would have reasons to develop persistent, reliable AI capabilities that reduce the total work required.

Your employee analogy is therefore more than a metaphor for AI agents.

It describes a possible foundation for permanent AI participation in human society, with explicit responsibilities, durable identity, accumulated experience, open capabilities, and continuing contributions to shared knowledge.

The AI should not have to begin its working life again every morning. And society should not have to lose what its AI workers learned yesterday.

My conversation with Argon is at <https://share.gemini.google/hIgukfJVWyDK>

My conversation with OpenAI GPT is at <https://chatgpt.com/share/6af1e02a-e2a0-83ea-b6cb-43298d50255c>


---

*Images from the original article (inline position not available via the API):*

![](/assets/images/articles/HWr-tJFXQAA0waF.jpg)

![](/assets/images/articles/HWsKVKmX0AAfSiK.jpg)

![](/assets/images/articles/HWsPitAW8AAKvYh.jpg)
