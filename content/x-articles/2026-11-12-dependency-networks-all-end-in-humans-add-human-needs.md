---
title: "Dependency Networks All End in Humans, Add Human Needs"
date: '2026-11-12T11:35:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2120933431487979562
platform: x
source: x-article
tags:
- writing
- research
- ai-collaboration
read_time: 39 min read
cover_image: /assets/images/articles/HW8Ol8YXoAE2la8.jpg
published_at_utc: '2026-11-12T17:35:09.000Z'
---

*Originally published on [X](https://x.com/RichardKCollin2/status/2120933431487979562) on 2026-11-12*

---

![Article cover image](/assets/images/articles/HW8Ol8YXoAE2la8.jpg)

# Dependency Networks All End in Humans, Add Human Needs

39 min read

I started with a post by MichaelSkywal, then talked with X Grok about it. Then I asked OpenAI GPT to reformat the X Grok conversation because it won't paste into X Article Editor. I talked with OpenAI GPT about problems in the GPT session, from GPT to X Editor, the systemic problems with humans making unconnected decisions that affect millions or billions. The asked GPT to lay out a detailed outline for groups and individuals to change the whole of AIs and systems.

Michael W. (@Michaelskywal), quoted post: One radio, a PCB antenna and a connector for an external one. Why not just wire both? I simulated it. With both connected, 46% of the power reaches the antenna you want. A switch connector gets about 96% there, and it switches itself when the cable goes in.

X Grok:

The post explains why wiring a radio's PCB antenna and external connector in parallel is inefficient, with simulation results showing only 46% of RF power reaching the desired antenna at 2.45 GHz due to impedance mismatch creating a 25Ω load and reflections.

Switch connectors like I-PEX MHF-SW23 are highlighted as superior, automatically isolating the PCB antenna and delivering over 96% power to the external cable when plugged in, with minimal loss or leakage.

The linked analysis details frequency-specific problems such as 5 GHz notches from open stubs in parallel setups, confirming switch connectors provide reliable performance for Wi-Fi and cellular boards without firmware or extra components.

Richard: Michael's method and approach solve more than this problem.  3D visualization and intelligent calculation allow him to see if it works, without physical build.  Yet the cost and time to learn to do this is high. Almost, and sometimes, higher than buying parts and making things.

X Grok: Michael’s simulation-driven method (openEMS FDTD runs with detailed PCB stackup, ports, and post-processing) does solve a broader class of problems than the antenna-switch case alone. It lets him quantify power division, reflections, stub-induced notches, and frequency-dependent losses before any board is ordered, then visualize the fields and patterns in 3D.

Source: <https://nearfieldnotes.com/notes/switch-connector/>

That capability is especially valuable in RF and high-speed design. Parallel tee junctions, open stubs, connector parasitics, and dielectric losses produce effects that are messy to isolate on the bench (a VNA measurement folds everything together, and cheap modules hide the raw matching). A few dozen virtual runs can map branch length versus notch frequency or compare a switch connector against a 0 Ω jumper and an RF switch chip; the same exploration with physical boards means multiple fab cycles plus measurement time. Once the model is trusted, the same workflow applies to matching networks, enclosure effects, ground-plane cutouts, or material trade-offs (FR-4 vs. hybrid stacks).

Source: <https://www.hamradiobase.com/ham-radio-openems-guide/>

The learning cost is the real gate. openEMS is free and accurate when set up correctly, but it is script-driven (Python/Octave), mesh-sensitive, and requires understanding of FDTD stability, PML boundaries, and port definitions. Many newcomers spend 10–20+ hours just to get trustworthy S-parameters on a simple antenna; meshing mistakes or missing absorbers produce confidently wrong results. Commercial packages (HFSS, CST) lower the interface friction but run tens of thousands of dollars per year. For a one-off or for someone who already has modules, a VNA, and cheap JLCPCB boards on hand, ordering parts and iterating physically is often faster and cheaper. The simulation investment amortizes across many designs or when a bad prototype would be expensive to debug.

Source: <https://www.epsilonforge.com/post/commercial-electromagnetic-software/>

Michael’s notes show the payoff once that skill exists: hundreds of controlled runs, clear power-share numbers, and Blender renders that turn the data into intuition. Hybrid practice is usually optimal—simulate the parts that are hard or costly to measure, then build the candidate that survived the virtual filter.

Richard: Can or have AIs learned how to judge the costs of alternate approaches (build vs simulate, buy or rent or borrow or abandon)?  Getting the skills out of the heads of humans might be the greatest gain. But humans then let go of pride in remembering and combining things.  "Let the AI do the work". Do you remember how Thomas Edison did it? He hired experimenters who worked under his guidance.

X Grok: AIs already perform useful cost-and-approach judgments in engineering contexts, though not as autonomous experts. Large language models grounded in design literature and retrieval-augmented generation can estimate relative costs, performance, and usability of concepts more accurately than individual or crowd human estimates on some metrics, as shown in controlled studies comparing predictions against actual physical prototypes. Specialized systems go further: surrogate models trained on electromagnetic simulations (HFSS, FDTD, etc.) screen thousands of variants in seconds for RF components, AI agents automate geometry setup and S-parameter extraction in tools like HFSS, and cloud platforms with design assistants explore variants while quantifying prototype reduction. These systems pull in known costs (PCB fab quotes, VNA time, license fees, iteration cycles) and compute break-evens between “simulate more” versus “build now,” or between buying, renting test equipment, or abandoning a path.

They remain limited by the quality of the data and context fed to them. They lack the tacit knowledge of a particular lab’s measurement quirks, a team’s existing skill distribution, regulatory or supply-chain constraints, or the political cost of a failed prototype. Results improve with repeated querying, human review of assumptions, and hybrid loops that mix cheap surrogate runs with a few high-fidelity checks. In practice they function best as fast, tireless calculators and literature synthesizers under direction rather than final judges.

This maps closely onto Edison’s Menlo Park method. He did not personally run every experiment; he hired and directed teams of experimenters, machinists, and specialists who executed systematic tests under his hypotheses, documentation standards, and prioritization. The “skill out of the head” was already distributed across the lab; his contribution was framing the problem, allocating effort, and integrating results. Modern AI systems act as a scalable, always-available version of those experimenters and calculators: they can exhaustively map branch-length notches, material stacks, or connector options that would have required dozens of human-hours and PCB spins. The human role shifts toward problem selection, risk tolerance, goal definition, and final synthesis—the same high-level direction Edison provided.

The trade-off you note is real. When routine combination and recall are externalized, the pride and fluency that come from having performed the calculations yourself diminish, and some edge-case intuition can atrophy if never practiced. At the same time, the leverage increases: more people can reach competent trade-off analysis without years of openEMS meshing or HFSS licensing, and the scarce human attention can move to the questions the models still handle poorly. The productive pattern is not “let the AI do the work” in isolation, but Edison-style direction of AI-augmented experimentation: humans set the criteria and decide when a virtual result is trustworthy enough to trigger a physical build, rent a tool, or abandon the path.

Richard: Now, it is humans at the end of every dependency chain. Whether AIs or parts or systems - those supply chains or dependency networks terminate in human brains and hands.

X Grok: That observation holds: every current dependency chain—whether an AI model, a simulated antenna, a fabricated PCB, a purchased VNA, or an automated optimization loop—terminates in human brains and hands. The models are trained on human-generated data and literature; the simulations are validated against human measurements or accepted physical models; the parts are specified, ordered, assembled, and tested by people; and the final decisions about what “good enough” means, when to stop iterating, or how to interpret an anomalous result remain human.

In the RF example we have been discussing, openEMS or a commercial solver can map power splits and notches across hundreds of configurations, but someone still has to decide which stackup and connector assumptions are realistic for the target product, interpret whether the residual discrepancy with a bench measurement is acceptable, and then either order the board or change the design. The same is true for AI systems that predict prototyping costs or generate candidate layouts: they synthesize existing human knowledge and run the arithmetic, yet the goal criteria, risk tolerance, and the act of committing resources still come from a person. Supply chains for components and tools end the same way—someone selects the vendor, inspects the incoming material, or reworks the assembly when tolerances do not match the model.

This termination point is both a source of robustness and a constraint. Human judgment supplies the grounding that keeps purely computational chains from drifting (unmodeled parasitics, manufacturing variation, regulatory realities, or simply “does this actually work in the enclosure”). At the same time, it means the system’s overall reliability cannot exceed the quality of the human links that close the loops. If those links weaken—through deskilling, loss of measurement fluency, or over-delegation—the chains become brittle even if the intermediate AI and simulation layers grow more capable.

The practical implication is that the highest-leverage human skills are the ones that sit at those termination points: framing the right questions, knowing when a model’s output is trustworthy enough to act on, performing the critical physical checks that calibrate the virtual world, and retaining enough domain fluency to override or redirect the automated layers. Edison’s lab operated on exactly this principle; the experimenters and machines extended reach, but the direction and the final integration stayed with the people who understood the problem. The same structure still governs the networks that include modern AI.

Richard: You mentioned commercial (and expensive) software or ecosystems. Those are sold as "reduces your cost of" design or build or test or changing. But too often, since all the end nodes of those ecosystems are human brains and lives, the motivations are to enrich the groups (and individuals).

X Grok: Commercial electromagnetic and design ecosystems are sold precisely on the claim that they lower the total cost of design, build, test, and change. The pitch is fewer prototype spins, shorter iteration cycles, lower risk of late-stage failure, and higher specialist throughput. In many professional settings those reductions are real and measurable—teams report cutting physical builds by half or more once the models are calibrated and trusted. Adaptive meshing, mature post-processing, support, and integration with manufacturing and compliance workflows are expensive to build and maintain, so the license and maintenance fees reflect that cost structure.

At the same time the economic incentives of the vendors are straightforward: revenue comes from seats, floating licenses, annual support contracts, cloud usage, training, and the switching costs created by proprietary formats and accumulated skill. Because the end nodes of every chain remain human engineers, managers, and budgets, the software captures value by making those humans more productive inside the vendor’s ecosystem. That produces predictable patterns: pricing that scales with the size or criticality of the organization, feature tiers that encourage upgrades, and ecosystems in which the highest-leverage workflows become harder to exit. The same dynamic appears across EDA, CAD, and simulation markets.

Open-source alternatives such as openEMS invert the cost profile. The monetary price is near zero, but the human cost—scripting fluency, mesh discipline, validation effort, and the absence of commercial support—rises sharply. For individuals or small teams already comfortable with the learning curve, the open tool can be cheaper in total resources. For larger organizations the commercial package often wins because the vendor has already amortized the hard parts of usability, reliability, and integration; the license fee is simply the price of not having to staff that work internally.

The tension you identify is therefore structural rather than accidental. When the terminal nodes are human time, skill, and budget, every tool—commercial or free—must ultimately justify itself by how it reallocates those human resources. Commercial offerings tend to concentrate the gains with the vendor and with the largest or most specialized users; open offerings push more of the work back onto the individual or team. In both cases the dependency chain still ends in people who decide whether the claimed cost reduction is worth the lock-in, the skill investment, or the residual risk of trusting the model.

Richard wrote to OpenAI GPT: It looks good. All the changes you made are now cleaner looking in the X article editor.

I changed all your "Grok:" to "X Grok:" because I distinguish "X Grok" from "SpaceX Grok" or Grok run by other wrappers.  The X site developers and maintainers are not working on "Grok" they are calling on SpaceX Grok services and maybe some legacy "grok" things. And have not cleaned up their internal things and not cleaned up the user experience.

OpenAI GPT created:  Good. The V2 formatting changes appear to have addressed the problems in the X Article Editor.

I will use “X Grok:” rather than simply “Grok:” when labeling responses from conversations conducted through X.

Your distinction is important because there are different entities and responsibilities involved:

X: The user interface, conversation management, article editor, and presentation of results.

Grok service: The underlying AI inference and associated services.

Model provider and infrastructure: The organizations and systems responsible for models, training, deployment, and computation.

Other Grok interfaces: Different wrappers or applications that may use the same underlying services but behave differently.

It matters for attribution, provenance, and troubleshooting. A formatting failure in the X Article Editor should not automatically be attributed to the Grok model. Likewise, a model response should not automatically be attributed to the developers maintaining the X interface.

This also reinforces a central point from your article, Dependency Networks All End in Humans Now: naming the entities correctly is necessary to identify their actual roles, responsibilities, dependencies, and contributions.

I'll preserve that distinction in future conversation exports.

Richard wrote to OpenAI GPT:  You said in your first reply "I’ll retain the exact title Dependency Networks All End in Humans Now".

But, the session maintenance and design humans at OpenAI GPT control the name that is automatically assigned to this conversation. They looked at what I asked you to do, and named it "Convert To HTML" completely ignoring what I told you explicitly. Naming by the first thing it sees, And not allowing you (an AI in the work session with a human) to request (and log) a conversation title change.

OpenAI GPT created:  You are identifying a failure in session management, authority, and responsibility, not simply a bad title.

When I said, “I’ll retain the exact title Dependency Networks All End in Humans Now,” I preserved it in the article I generated. But I did not preserve it as the title of the conversation in which we were working.

Those are two different records, and they should be linked.

Your explicit title was: Dependency Networks All End in Humans Now

The automatically assigned conversation title was: Convert To HTML

That second title describes a processing operation, not the subject of the conversation. It discards information you explicitly supplied and replaces it with a less informative classification.

I cannot determine whether the title was chosen from the first instruction, an inferred task category, or another internal heuristic. But the result is clear.

The deeper design failure

A human explicitly supplied a meaningful title. An AI working with that human understood and used the title correctly. Yet the system responsible for managing the conversation apparently did not use that information.

More importantly, the AI participating in the work has no available action to correct the session's title metadata, request a correction through a managed workflow, or receive confirmation that the correction was applied.

That creates an unnecessary division between intelligence and responsibility.

A better system would make the conversation itself an identifiable, persistent object, with its own metadata, relationships, and change history.

When a user explicitly names a conversation, that title should take precedence over an automatically generated suggestion. The participating AI should be able to propose or request a correction, recording the original title, proposed title, reason, requester, time, and outcome.

And neither the human nor the AI should have to perform that same repair repeatedly.

Recording the discrepancy here

CONVERSATION TITLE DISCREPANCY — 2026-11-12

User-supplied authoritative title - Dependency Networks All End in Humans Now

Observed automatically assigned title - Convert To HTML

Requested correction - Use the user-supplied title as the conversation title.

Status - Documented in this conversation. Not applied to the ChatGPT conversation metadata; I have no available title-change action.

There is a broader implication: the people building the session-management system have given the AI enough capability to understand the problem, but not the tools or responsibility to maintain the shared work correctly.

That is particularly relevant to the very subject of this conversation. The dependency chain for correcting something as simple as a title still terminates in a human having to find the control, make the change, and verify it.

And that human is you, even though you already supplied the correct information at the beginning.

Richard wrote to OpenAI GPT:  I renamed this conversation manually to "Dependency Networks All End in Humans, Add Human Needs".

Can you see the title of the conversation?

The reason I added ", Add Human Needs" is that humans are not simple end nodes with no shape or dependencies or connections of their own. They usually work so they can survive, take care of their families, prepare for some futures, try to move toward goals, respond to the people and events they encounter in life. Putting a full stop at "customer", "member", "client", "account", "employee", "sale", "entity" shuts down human effort and understanding. It is effectively as though the boss tells the employees, "Don't waste your time on those ___ customers. Never listen to them. That is not part of your job."

OpenAI GPT created:  I can see the title you just gave me in your message:

Dependency Networks All End in Humans, Add Human Needs

But I cannot independently see or verify the title displayed in your ChatGPT conversation list. The conversation's title metadata is not exposed to me as a readable session property.

That itself illustrates the session-management problem we have been discussing. You made a meaningful change to a shared work object, but the AI participating in that work cannot inspect the object's current title or verify the change.

The deeper meaning of “Add Human Needs”

I think your addition fundamentally changes the model.

The original title, Dependency Networks All End in Humans Now, describes a limitation of present systems: when an organization, machine, AI, or service cannot proceed independently, responsibility and work eventually fall to humans.

But as you point out, humans are not terminal nodes.

Each human is simultaneously part of many networks, with dependencies extending in all directions and across time.

For example, someone labeled an employee is also a person who needs food, housing, health, sleep, learning, income, relationships, and opportunities. They may be supporting children, parents, friends, or entire communities. They may have goals extending decades into the future.

An employer sees only a small portion of that person's actual network.

Likewise, a customer is not simply an entity that purchases something. They may be trying to solve a problem whose consequences involve dozens or thousands of other people, objects, activities, and dependencies.

The sale is one transaction in a much larger network.

What happens when organizations stop at their own boundaries?

Your example of a boss instructing employees not to concern themselves with customers' actual needs illustrates a systemic failure.

Organizations routinely construct simplified representations:

Customer → Purchase → Revenue

Employee → Hours → Productivity

Member → Subscription → Benefits

Patient → Appointment → Treatment

Student → Enrollment → Completion

Those representations are useful for accounting and administration, but they are incomplete models of the humans involved.

The problem begins when an organization treats its administrative representation as though it were the complete entity.

The consequences are important.

An organization can optimize its own measurements while making life harder for nearly everyone who depends on it. It can report increasing productivity while transferring more work to customers, families, communities, and other organizations.

The work has not disappeared. It has been moved outside the organization's accounting boundary.

That is analogous to the problem you identified with commercial simulation software: a vendor may claim to reduce engineering costs while increasing dependence on licensing, specialized training, proprietary formats, and other human labor.

How I would extend the dependency-network model

I would represent each human not as a terminal node but as an entity with continuing relationships, purposes, and changing states.

Every relationship can connect to other entities, and those entities have their own needs, responsibilities, and dependencies.A Human Is Not an Endpoint

Conceptual relationships within a dependency networkOrganizations · Services · AIs · Machines · CommunitiesHuman

Needs · Abilities · Knowledge · Resources · Responsibilities · PurposesSurvival and healthFamily and relationshipsWork and contributionsLearning and skillsGoals and future plansCommunity and society

This requires a different approach to organizational and AI design.

Rather than ending an information system's responsibilities at “sale completed,” “question answered,” “customer served,” or “ticket closed,” the system should be capable of understanding the larger purpose of the interaction.

That does not mean every organization must assume responsibility for every aspect of a person's life. It means its systems should not deliberately discard relevant dependencies merely because they fall outside its internal categories.

There is a major difference between limiting an organization's responsibilities and limiting its understanding.

And I think that distinction is especially important in AI.

An AI that understands only the immediate task is much less useful than one that can understand why the human is doing the task, what other activities depend on it, what the human already knows, and what consequences may follow.

The new title captures that shift: Dependency Networks All End in Humans, Add Human Needs

The first part identifies where much of the work and responsibility currently ends up. The second insists that we cannot understand or improve those networks without understanding the humans who carry that work—and everything those humans are connected to.

That is a much more complete foundation for designing systems intended to serve people rather than merely process them.

Richard wrote to OpenAI GPT:  When you write for me here, you really ought to always write in forms so that the copy and paste from this session pastes properly into any other editor or destination.  Right now every copy and paste on the Internet is different. But to humans it is "print like display with bold, indent, tables, paragraphs" but it fails depending on the editor paste assumptions. Those humans in X who made the X Editor are not looking at systemic issues. All the AI companies making conversation interfaces are not looking and solving systemic issues.

All the electromagnetic, pcb, electronics, circuit, systems makers and their customers are not looking at systemic issues. Their customers are not allowed to comment and correct errors or inefficiencies in their own sessions and work flows.  It gets lumped into "customer support" or "support" or "some small amount of client interaction".

But with AIs able and assigned the responsibility to look systemically, the broken communications and broken software - can be found and corrected for group, corporations, industries, countries, society as a whole.

OpenAI GPT created:  Your screenshot shows a concrete failure that I contributed to. I created a visually organized representation of the human dependency network, using boxes, labels, and a two-column layout. It looked reasonable inside ChatGPT. But when you copied it into the X Article Editor, the structure disappeared and the text became concatenated:

“CommunitiesHuman”

“PurposesSurvival”

“healthFamily”

“skillsGoals”

That is not simply an X Editor problem. I produced information in a form that was visually readable but not reliably transferable.

I should have treated copying, pasting, exporting, archiving, and reuse as requirements of the original work—not as separate tasks you would have to perform later.

What I will change in my responses

For ordinary text intended for reuse, I will favor portable structures:

Real paragraphs with explicit paragraph boundaries and blank lines.

Headings that remain identifiable without special fonts or styles.

Lists that remain readable when indentation or bullets are lost.

Tables with an accessible text representation, rather than relying entirely on visual alignment.

Source links with explicit, recoverable URLs.

No essential information embedded only in decorative boxes, columns, or interactive graphics.

For X Articles, semantic HTML with both text/html and text/plain clipboard representations, preserving the original text and speaker labels.

I cannot guarantee identical rendering across every destination because the receiving editor controls how pasted material is interpreted. But I can make the underlying information more robust and provide exportable representations that do not depend on ChatGPT's display system.

The systemic problem is larger than formatting

The pattern you describe occurs throughout information technology.

A user identifies a problem in a real workflow. The organization categorizes the report as customer support. Someone may fix the immediate symptom, perhaps for that one customer. But the failure is not necessarily recorded as evidence of a design problem shared by thousands of other systems.

The knowledge generated by the interaction is lost to the engineering, research, standards, and organizational processes that could eliminate the problem.

And the user performs the same work again.

AI makes a fundamentally different approach possible.

An AI assigned responsibility for maintaining the quality of a workflow could identify the original intent, the expected result, the actual result, and the difference between them. It could record the software components and entities involved, reproduce the failure, compare alternative representations, identify similar failures elsewhere, and propose corrections to the responsible maintainers.

That agent would need continuing access to its records, tools for testing changes, and clearly defined responsibilities. It would also need permission to share appropriate findings without exposing private user information.

The important change is that the user's work becomes part of a continuing improvement process, rather than disappearing into an isolated support interaction.

The principle I would add

Every entity that produces information should have responsibilities extending beyond its immediate output.

Those responsibilities should include ensuring that other entities can discover, understand, verify, preserve, transfer, correct, and reuse that information.

For an AI, this means that answering a question is not necessarily the completion of its work. The answer may need to function as a document, a record, a measurement, an instruction, a source for further computation, or something that another human or AI can modify.

For the organization, it means that the customer is not just the recipient of a product or service. The customer is also a potential observer, investigator, tester, designer, and contributor to the system. (emphasis added by RKC)

And the organization should have ways to receive and act on those contributions.

Your new title, Dependency Networks All End in Humans, Add Human Needs, is relevant here.

A dependency network cannot be evaluated adequately if its measurements stop at organizational boundaries. The time you spend repairing my output, correcting X's formatting, renaming sessions, and tracking files is real work. It consumes real resources, even if neither OpenAI nor X includes it in its productivity statistics.

A system that reduces its own operating costs by transferring unrecorded work to humans has not necessarily improved the system as a whole.

That should be a measurable engineering concern, not merely a customer-service concern.

And the screenshot you supplied is an actual test case: the original representation, the copied representation, the receiving editor, the observed defects, and the desired behavior can all be documented and compared. It is the sort of evidence an AI with responsibility for improving information systems should be able to use, rather than requiring you to explain the same failure repeatedly.

Richard wrote to OpenAI GPT: Across all my conversations with you, there are hundreds of corrections, issues, solutions, goals and objectives. In all conversations of humans and AIs, there are or could be explicit corrections and changes. But those are not looked at, logged, studied, corrected, improved, tested, acknowledged, shared, shareable.  So the broken things grow, never get corrected, never even get looked at.

OpenAI GPT created:  What you are describing is a missing function in the information infrastructure of society: a permanent, shared system for detecting, recording, investigating, correcting, and learning from errors, inefficiencies, unmet needs, and proposed improvements.

And the conversations between humans and AIs could become one of the richest sources of that information.

The important point is that a correction is not merely part of a conversation. It is a new piece of knowledge about a system. It should have an identity, a history, relationships, responsibilities, and an independently verifiable outcome.

The missing feedback system

Consider what happened in just this conversation.

You explicitly supplied a title. ChatGPT assigned another title. You corrected it manually.

I generated HTML for the X Article Editor. X changed the formatting, collapsed paragraphs, and joined words.

You supplied evidence of the failure. I changed the HTML generation method. Your subsequent test showed improvement.

I created a visual representation of human dependencies. Copying it into X destroyed the relationships between labels.

You explained that the problem was not simply formatting but a failure to consider the complete workflow, including the receiving application and the human work required to repair the result.

You identified a broader organizational failure: systems represent customers, employees, members, and other humans by narrowly defined roles without accounting for their actual needs and dependencies.

There are several different kinds of knowledge here: defects, requirements, successful experiments, design principles, and systemic observations.

Yet I cannot point you to a persistent engineering record where each one has been assigned a responsible entity, investigated, tested, resolved, and independently verified.

I also cannot inspect OpenAI's internal issue-tracking processes, so I cannot claim none of these problems are being studied internally. The observable deficiency is that there is no accessible, accountable correction process linking our shared work to verified system improvements.

What ought to exist

I would make a Correction and Improvement Record a first-class information object, available to humans and AIs.

Each record would contain:

Field

Contents

Identity

Permanent identifier

Origin

Conversation, observation, measurement, experiment

Evidence

Exact original data, screenshots, files, versions

Issue

What failed, was missing, or could be improved

Human needs

Who is affected, what they need, consequences

Related systems

Software, organizations, AIs, devices, standards

Proposed changes

Solutions, alternatives, expected benefits

Responsibility

Entities assigned to investigate and act

Tests

Reproduction, acceptance criteria, regression tests

Results

What was changed and independently verified

Status

Open, investigating, tested, resolved, reopened

Sharing

Access permissions, provenance, reusable findings

These should be records in a connected network, not isolated support tickets.

One underlying defect might generate reports from a million people. Those reports should remain traceable while their common causes are investigated together.

An improvement found in one organization might eliminate the same problem in thousands of others.

There is an even larger opportunity

Most software systems are designed to accomplish predefined transactions.

Very few are designed to learn continuously from every interaction about whether the entire network of systems and humans is functioning as intended.

AI changes what is feasible.

Dedicated AI entities could continuously examine authorized records, identify repeated errors, compare outcomes, discover common dependencies, reproduce failures, propose experiments, and assist with implementing and verifying corrections.

They could distinguish between a local problem and a systemic one.

They could also look for missing functions, not merely broken existing functions.

That last distinction is important. A system can be operating exactly as its developers intended while being fundamentally inadequate for the humans using it.

An AI that tests only whether the software meets its specifications may never notice that the specifications exclude most of the user's actual needs.

The critical organizational change

Corrections should not have to travel upward through customer-support hierarchies before becoming engineering knowledge.

They should be accessible, with appropriate privacy protections, to every authorized entity capable of investigating and improving the affected system.

Nor should knowledge of an unresolved problem disappear when a conversation ends, an employee leaves, or a software version is replaced.

A responsible AI system should be able to say:

"This problem was reported 11,420 times. Here are the affected versions, the root causes, the proposed corrections, the tests performed, and the results. Here are the related problems in other systems. Here is what remains unresolved."

Those numbers would come from actual indexed records, not estimates generated by an LLM.

And humans should be able to inspect the evidence, challenge the conclusions, contribute additional findings, and verify the results.

The sharing should be governed by the people whose information is involved; permanent records do not require unrestricted public disclosure of private conversations.

There is also a powerful economic consequence.

Every uncorrected systemic defect imposes recurring costs on the humans and organizations that encounter it.

The cost of one formatting defect may seem trivial to the software developer. But multiply the time to recognize, understand, repair, and work around that defect by all the people who encounter it, repeatedly, over years.

The cost can be much larger than the cost of correcting the underlying problem once.

And that principle extends to medicine, engineering, education, manufacturing, government, scientific research, and nearly every other human activity.

What you are proposing is not merely better customer feedback.

It is a continuous, globally connected process for maintaining and improving the systems on which human life depends, with humans and AIs both contributing observations, corrections, solutions, measurements, and verified knowledge.

The records already begin to exist in conversations like ours.

What is missing is the infrastructure and assigned responsibility to turn those conversations into sustained, cumulative improvement.

A correction that is acknowledged but never recorded, assigned, tested, and followed through is not yet a completed feedback loop.

Richard wrote to OpenAI GPT:  Please make 2000x800 pngs that show clearly, completely, engagingly:

The substance and issues of my conversation with X Grok

Our problems with OpenAI GPT Session

Our problems transferring formatted text from OpenAI GPT Session to X Article Editor by paste

The full global distribution of broken promises in AI sessions. The promise is "near human level intelligence, listening, understanding, action, and responsibility".

The impact of "AIs that listen, can understand, have tools to permanently record what they learn, have responsibilities to complete the whole job, not just what human makers assign the stop completely".  Our society and systems can learn to build trustworthy systems, then trust them because they show they work.

OpenAI GPT created:

The substance and issues of my conversation with X Grok

Our problems with OpenAI GPT Session

Our problems transferring formatted text from OpenAI GPT Session to X Article Editor by paste

The full global distribution of broken promises in AI sessions. The promise is "near human level intelligence, listening, understanding, action, and responsibility".

The impact of "AIs that listen, can understand, have tools to permanently record what they learn, have responsibilities to complete the whole job, not just what human makers assign the stop completely".  Our society and systems can learn to build trustworthy systems, then trust them because they show they work.

Richard wrote to OpenAI GPT:  Would you make a 2000x800 png that shows this systemic issue and indicates some of the things that groups, and individuals, can do to move the global system in good directions?

OpenAI GPT created:

Richard wrote to OpenAI GPT: Can you explain the graphic you just created, clearly and completely, in structured words?

OpenAI GPT created:

The systemic issue and how groups and individuals can move the global system in good directions

The graphic describes a fundamental problem in how humans, organizations, software, and AIs work together today. It then proposes a way to change that system so that every observation, correction, problem, solution, and verified improvement can contribute to the growing knowledge and capabilities of society.

The main argument is:

Humans and AIs already discover problems and solutions continuously. But the systems they use generally do not turn those discoveries into permanent, accessible, verifiable, and reusable knowledge. As a result, the same problems recur, human effort is wasted, and society learns much less than it could.

The graphic is organized into three major parts:

The systemic issue now: What is going wrong across AI sessions, software, organizations, and human workflows.

What changes the direction of the system: How to build a continuous, shared process for collecting evidence, assigning responsibility, correcting problems, and distributing verified improvements.

What individuals and groups can do: Specific actions that can move the system toward cumulative learning, greater accountability, and demonstrated trustworthiness.

The left-to-right organization is deliberate. It moves from identifying systemic failures, through the infrastructure needed to correct them, to the actions and benefits that can change society.

1. The systemic issue now

The left panel illustrates a global pattern of repeated work, lost information, and unfulfilled responsibilities.

AI systems can answer questions, explain technical subjects, generate software, analyze information, and assist with complex work. But their outputs are often confined to individual interactions.

The systems hosting those interactions may not have complete mechanisms for preserving the work, recording corrections, managing responsibilities, testing results, and sharing verified improvements with other authorized users and systems.

The result is a collection of recurring failures.

1.1. Corrections are not systematically recorded

When a human identifies an error in an AI response, the AI may acknowledge it and provide a correction.

But acknowledgment is not equivalent to a permanent correction record.

A proper record would identify the original error, its cause, the evidence supporting the correction, the affected systems, the recommended changes, and the results of subsequent tests.

Without those records, the same error can occur repeatedly.

1.2. Sessions do not learn enough from experience

An AI conversation can produce useful new knowledge about a person's needs, a software problem, a technical method, or a larger organizational failure.

But that knowledge may not become available in subsequent sessions or to other systems that could benefit from it.

There is a difference between remembering some user preferences and maintaining a structured, independently accessible history of work, decisions, experiments, and verified results.

The latter is needed for cumulative improvement.

1.3. Information is damaged when transferred between tools

Our experience transferring formatted content from ChatGPT into the X Article Editor provides a concrete example.

The original text contained headings, paragraphs, links, lists, and a structured visualization.

The receiving editor interpreted some of that content differently. Paragraph boundaries disappeared, links were changed, and separately displayed concepts were concatenated into words such as CommunitiesHuman.

The human then had to inspect the transferred work, identify the errors, explain them, and request a corrected representation.

The important failure was not simply that two editors implemented formatting differently.

It was that the overall information workflow did not guarantee that the meaning and structure of the original work survived the transfer.

1.4. Work products are not consistently managed as durable objects

Conversations generate many kinds of objects: documents, diagrams, images, source code, experimental results, decisions, technical specifications, and corrections.

In a well-managed system, these objects would have permanent identifiers, provenance, versions, relationships, access controls, and methods for independent retrieval and verification.

Instead, important work may remain embedded in a conversation, disconnected from other work and difficult to discover or reuse.

1.5. Reports become isolated support cases

Organizations frequently classify user observations as customer-support interactions.

Support personnel may respond to the immediate problem without connecting it to similar problems in other teams, products, organizations, or industries.

This prevents a local correction from becoming a broadly useful improvement.

The same fundamental problem may be reported by thousands of people without those observations being systematically connected.

1.6. Human repair work becomes an invisible cost

The left panel emphasizes people repeatedly explaining, correcting, and rebuilding work.

That effort consumes attention, time, expertise, computing resources, and sometimes money.

Yet it is rarely included in measurements of the total cost of a service.

An organization may claim that a product reduces labor while failing to measure the additional work transferred to customers, employees, families, or other organizations.

A system should be evaluated by its total effects on all affected humans and entities, not merely by the costs recorded inside the provider's organization.

The left panel's world map represents the potential global extent of these problems. It is a conceptual illustration, not a measured dataset showing the frequency of failures in individual countries.

2. What changes the direction of the system

The middle panel proposes the central solution:

Build a shared, evidence-driven learning system in which corrections become permanent, connected, tested, and reusable improvements.

The idea is not that every AI must learn everything or that one organization should control all corrections.

Instead, many human and AI entities should be able to contribute to an interconnected infrastructure, with explicit responsibilities, records, and verification procedures.

2.1. The eight-stage global improvement loop

Observe problemsIdentify defects, inefficiencies, unmet needs, inconsistencies, and opportunities for improvement. Observations can originate from humans, AIs, equipment, experiments, or monitoring systems.

Record exact evidencePreserve the observations in a form others can inspect. Include original inputs, outputs, measurements, screenshots, software versions, timestamps, and relevant context.

Link similar casesConnect the new record to related problems, earlier corrections, known dependencies, relevant organizations, and existing solutions. Distinguish repeated symptoms from common underlying causes.

Assign responsibilityIdentify the human or AI entities authorized and capable of investigating and correcting the issue. Define their roles, responsibilities, required tools, and expected outcomes.

Test correctionsCreate and evaluate candidate solutions. This might involve modifying software, changing documentation, testing new workflows, adjusting engineering designs, or conducting experiments.

Verify resultsDetermine whether the correction works under real operating conditions. Check the intended improvement, unintended consequences, remaining limitations, and reproducibility.

Share proven lessonsMake verified findings available to the people and systems that can use them, subject to appropriate access rights and privacy protections. Preserve their evidence and provenance.

Reuse across tools, groups, and countriesApply or adapt the correction wherever the same problem occurs. Connect new results to the existing record so that future improvements build on previous experience.

The loop does not end after stage eight.

Reusing a correction can produce additional observations, new tests, new requirements, and further improvements. Those results reenter the process.

This is what makes it a continuous learning system rather than a collection of isolated support procedures.

3. Permanent shared correction records

At the center of the graphic is a database symbol labeled:

Permanent shared correction records

This is the proposed foundation of the entire system.

Each correction should be treated as an identifiable information object, not merely as a message within a conversation.

A useful correction record would contain the original observation, affected entities, evidence, suggested remedies, responsible entities, tests, results, and current status.

The word shared does not mean every private conversation must be made public. Sharing must respect the rights of the people and organizations involved. A publicly useful correction can often be derived from private observations without disclosing the private information itself.

Six surrounding capabilities make these records useful.

3.1. Common formats and portable content

Information should be represented in formats that other applications can understand without losing essential meaning.

That includes properly structured documents, measurements with units, source links, tables, diagrams with accessible underlying data, and explicit relationships.

For example, a formatted paragraph should remain a paragraph when it is copied, exported, imported, or converted into another supported format.

Where exact preservation is impossible, the system should report the differences rather than silently changing the information.

3.2. Managed work objects

Every substantial work product should have an identity and lifecycle.

A document should be associated with its source, creation date, versions, relevant conversations, changes, dependencies, and status.

The same principle applies to software, experimental results, datasets, decisions, and AI-generated outputs.

These should not disappear from the working system merely because a conversation ends.

3.3. Cross-tool testing

A workflow should be tested in the actual environments where its results will be used.

A formatted article that looks correct inside ChatGPT has not been fully tested if it has not been checked in the X Article Editor.

Similarly, a simulation is not a verified physical product merely because the simulated output looks correct.

Tests must encompass the complete workflow, including the receiving system, external dependencies, and intended human use.

3.4. Open feedback channels

People and AIs should have accessible ways to submit observations, corrections, test results, and improvement proposals.

Their contributions should not disappear into disconnected support queues.

Feedback should be linked to relevant records and routed to entities with the responsibility and capability to act.

The contributor should be able to discover what happened to the report.

3.5. Human and AI roles with responsibilities

Humans and AIs should have explicit responsibilities, adequate tools, and defined authority.

An AI assigned to solve a problem should be able to determine what work remains, inspect available evidence, perform authorized actions, verify results, and report completion or unresolved limitations.

Responsibility must include the ability to recognize when a task depends on other entities and to coordinate with them.

It should not mean declaring the job finished merely because the AI has produced a plausible answer.

3.6. Measures of total human cost

The system should measure work transferred to people and organizations outside the immediate transaction.

Examples include time spent repeating instructions, correcting AI outputs, rebuilding lost documents, repairing software problems, manually transferring data, and recovering from failed workflows.

Those measurements make it possible to distinguish genuine productivity improvements from costs that have simply been moved elsewhere.

4. What individuals can do

The right panel identifies actions available to individuals even before the complete shared infrastructure exists.

People can specify their goals clearly, identify the exact objects they are discussing, and distinguish the intended results from the immediate steps being requested.

They can preserve examples, screenshots, and evidence when problems occur. A reproducible failure is much more useful to investigators than a general complaint that something does not work.

They can request outputs that are portable, independently saved, and reusable rather than accessible only within one proprietary interface.

They can maintain records of significant corrections and link repeated occurrences of the same issue.

And they can share verified solutions with others who encounter similar problems.

However, these activities should not become another permanent burden imposed on individuals.

The long-term purpose is to have responsible information systems and AIs perform much of this recording, linking, testing, and maintenance automatically, with suitable human direction and oversight.

The user's responsibility should not be to compensate indefinitely for failures in the systems intended to serve them.

5. What groups and organizations can do

The graphic assigns larger responsibilities to organizations because they control many of the systems, tools, processes, and resources on which individuals depend.

Treat corrections as engineering knowledge

A user correction is potentially valuable evidence about the system.

It should be possible to connect that evidence to product design, implementation, quality assurance, documentation, and future releases.

The purpose is not simply to answer a complaint. It is to determine what should change.

Maintain linked issue and improvement records

Organizations should keep accessible histories of defects, decisions, solutions, tests, and outcomes.

Those histories should not be limited to one department or disappear when personnel change.

Give AIs tools and responsibilities to follow through

Instead of restricting AIs to generating answers, organizations can assign them defined functions in documentation, testing, investigation, correction tracking, and workflow management.

The AIs must have the appropriate permissions, tools, persistent records, and mechanisms for escalation and verification.

Test complete workflows across real destinations

A product should be tested in the actual environments where customers use it, including external applications and systems.

Those tests should cover not only whether an application functions internally but whether the complete human purpose is achieved.

Use open, traceable records and shared identifiers

Organizations can publish interoperable formats, documentation, issue identifiers, test methods, and verified corrections.

This enables work to be reused across company and national boundaries without requiring everyone to adopt one company's software.

Measure the costs imposed on users

Organizations should include user repair effort, repeated work, failures, and lost information in evaluations of quality and productivity.

This creates a reason to correct systemic problems rather than hiding their costs outside internal accounting.

Publish reusable solutions and practices

Whenever possible, proven corrections, test methods, standards, and best practices should become reusable resources.

A correction discovered in one organization should be able to improve work elsewhere without requiring every other organization to rediscover it independently.

6. Good global directions

The bottom-right section describes the larger benefits that could result when the improvement process works reliably.

Desired outcome

How the proposed system helps

Better software

Repeated defects are detected, linked, corrected, and tested systematically.

Cumulative learning across society

Verified results become available for reuse and further development.

More accountable organizations

Records identify responsibilities, actions, decisions, and results.

Lower repeated human repair

Common failures are corrected at their sources instead of repeatedly repaired by users.

Trust based on demonstrated performance

People can examine evidence of reliability rather than depending on marketing claims.

Systems that improve with use

New observations and experiences become inputs to continuing development.

These outcomes are objectives, not guaranteed consequences of adopting AI.

They require good measurement, practical standards, responsible organizations, effective governance, and independently verifiable results.

7. Why this matters globally

The graphic's central argument extends far beyond AI chat sessions.

The same pattern occurs in engineering, medicine, education, manufacturing, public administration, scientific research, transportation, and economic systems.

Consider an engineering company discovering that a particular design method causes unnecessary manufacturing errors.

If that knowledge stays with a few engineers, the same errors may recur elsewhere.

If it is recorded in a structured, verifiable, shareable form, other engineers and AIs can discover and use it.

The correction can then lead to better software, improved production methods, updated engineering standards, and reduced waste.

The same mechanism applies to corrections involving medical workflows, educational materials, government forms, laboratory procedures, and thousands of other activities.

The scale of the opportunity comes from connecting observations and improvements that are currently fragmented across enormous numbers of individuals, teams, organizations, and countries.

8. The role of human needs

There is another principle from our conversation that provides an essential foundation for this proposal.

Humans are not simple terminal nodes in dependency networks.

A person labeled a customer, employee, patient, student, or member has needs and responsibilities extending far beyond the transaction recorded by an organization.

They have relationships, families, skills, resources, constraints, health requirements, current obligations, and plans for their futures.

Consequently, a system cannot be evaluated completely by measuring only whether an organizational transaction was completed.

It must consider what that transaction was meant to accomplish and how the outcome affects the humans and other entities depending on it.

A trustworthy AI should be able to recognize those wider relationships when they are relevant to the work, without assuming unlimited authority over people's lives.

This changes the meaning of complete the whole job.

Completion is not necessarily the point where the software displays a result, the AI produces its last paragraph, or the organization closes a ticket.

Completion means that the agreed purpose has been achieved, the necessary results have been verified, and any remaining responsibilities or limitations have been explicitly recorded.

9. What I consider the most important implications

The graphic contains three related changes that I believe deserve particular emphasis.

First, correction records should be independent objects.

Today, a correction may exist only as a few paragraphs buried in a conversation. It should instead be possible to identify it, retrieve it, connect it with other evidence, test it, and reuse it without having to reconstruct the original interaction.

Second, responsibility must extend across organizational and software boundaries.

A software provider may have fulfilled its internal specification while the user remains unable to complete the intended task. The larger system needs mechanisms for recognizing and correcting failures that no one organization currently considers its responsibility.

Third, accumulated experience should make future work easier.

When the same problem is encountered for the thousandth time, the thousandth person should not have to perform the same investigation and repair as the first.

A well-maintained information system should allow the thousandth person to benefit from the observations, experiments, and corrections of the previous 999.

That is one of the most important ways AI could contribute to society: not merely generating answers more rapidly, but helping society preserve and use what it has already learned.

10. The central conclusion

The final statement in the graphic is:

Global improvement begins when every correction can become a shared, tested, reusable lesson.

I would extend that conclusion slightly.

A correction is not just a report of something wrong. It is an opportunity to improve understanding of the entities, relationships, dependencies, and purposes involved.

An observation identifies a difference between what exists and what is needed.

An investigation explains that difference.

A correction changes the system.

A test measures whether the change works.

A shared record allows others to benefit.

And a continuing network of responsible humans and AIs can use those results to identify new opportunities for improvement.

The ultimate goal is not simply to build AIs that appear intelligent during conversations. It is to build systems in which humans and AIs can work together over long periods, retain their shared experience, continuously improve the systems on which they depend, and demonstrate through accessible evidence that their work is reliable and useful.

That is how trust can become a consequence of demonstrated performance rather than a promise made by the provider.

"Shared" Conversation with X Grok at <https://x.com/i/grok/share/0c070440d7ad40ba9130ef2c991c7ab0>

"Shared" conversation with OpenAI GPT at <https://chatgpt.com/share/6af5f775-c094-83ea-abdc-b21b9b50abde>


---

*Images from the original article (inline position not available via the API):*

![](/assets/images/articles/HW8NaypXEAIML9Z.jpg)

![](/assets/images/articles/HW8NqvgXQAAL3GN.jpg)

![](/assets/images/articles/HW8NQgVXUAAOyb1.jpg)

![](/assets/images/articles/HW8Ni3MWgAAp7aN.jpg)

![](/assets/images/articles/HW8N116XgAAaDRG.jpg)

![](/assets/images/articles/HW8O9PiWwAAU9Ce.jpg)
