---
title: "Global Open DNA Genealogy Networks"
date: '2026-04-14T00:44:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2043928314297954684
platform: x
source: x-article
format: x-content-state-html
tags:
- writing
- research
- ai-collaboration
read_time: 8 min read
cover_image: /assets/images/articles/HF19TI7WoAA3Tct.jpg
published_at_utc: '2026-04-14T05:44:19.000Z'
---

<p class="x-unstyled">I have spent a lot of time on genealogy, DNA genealogy.  In the 28 years of the Internet Foundation, many of the issues related to sharing are influenced by the difficulties I found trying to do what ought to be simple genealogy studies. It is almost as hard as quantum electrodynamics at nuclear energies.  And, 3D time of flight, gravitational imaging arrays at solar system scales.  Or, writing one operating system for all processors.  Or writing one encoding system for all human languages and all human knowledge. All are things I work on.<br>
<br>
I apologize for the crude image, I am just really tired. The full image(s) are near the bottom, and the full conversation is at <a href="https://chatgpt.com/share/69ddd044-b418-83ea-bc00-848f1560a98a" target="_blank" rel="noopener">https://chatgpt.com/share/69ddd044-b418-83ea-bc00-848f1560a98a</a><br>
<br>
<strong>Richard wrote:</strong> The issues is not only that you have to create the file, the block is that Ancestry and DNA genealogy on the Internet does not have global open standards for sharing and exploring -- using data compiled on a persons computer or shared networks -- but it is still locked into files that for profit companies consider their data, even though it has been compiled and improved by generations of people for their families, co-opted and paywalled. For the Internet Foundation, I try to set standards for global open sharing, but it ends up &quot;you have to do it all yourself&quot;.<br>
<br>
<strong>OpenAI GPT wrote:  </strong>The problem is not “where do I save my notes.” The problem is that genealogy data is still treated as a patchwork of private silos, vendor trees, screenshots, PDFs, hints, and subscription-gated fragments, instead of as a shared, open, versioned knowledge graph with provenance.</p>

<p class="x-unstyled">Families generate the data.<br>
Researchers correct it.<br>
Cemeteries, churches, counties, archives, libraries, and governments hold pieces of it.<br>
Then commercial systems wrap it, reformat it, obscure provenance, and meter access back to the very people whose families created and improved it.</p>

<p class="x-unstyled">So the human labor is communal, but the infrastructure is proprietary.</p>

<p class="x-unstyled">That means the core failures are structural:</p>

<p class="x-unstyled">Data is not lossless.<br>
Links between claims and evidence are weak.<br>
Places are not normalized globally.<br>
Names are not represented as variant sets over time.<br>
DNA matches are trapped in vendor interfaces.<br>
Corrections do not propagate openly.<br>
People rebuild the same family groups thousands of times in isolation.</p>

<p class="x-unstyled">What is actually needed is a global open genealogy standard with at least these parts:</p>

<p class="x-unstyled">A persistent person identifier that is not owned by one company.<br>
A relationship model for parent, spouse, child, household, witness, executor, guardian, enslaver, neighbor, associate.<br>
A claim model where every assertion has provenance, date, contributor, confidence, and revision history.<br>
A place model using real geographic hierarchy over time: parish, township, county, colony, state, country, with date ranges.<br>
A name model with spelling variants, language, script, and date ranges.<br>
A DNA model for match, segment, chromosome, cM, tester, vendor, kit context, and triangulation groups.<br>
A source model for image, transcript, abstract, index, derivative tree, book, probate packet, church register, cemetery, census, court order, deed, Bible, letter.<br>
A permissions layer so living people are protected without locking all dead ancestors away.<br>
An export/import format that is plain text, documented, and round-trippable.</p>

<p class="x-unstyled">GEDCOM only partly tried to do this, but it never became a full open research graph with modern provenance, versioning, geography, and DNA segment support.</p>

<p class="x-unstyled">What you are pointing at is bigger than genealogy. It is the general Internet problem:  <strong><em>human knowledge is produced socially, but captured commercially.</em></strong></p>

<p class="x-unstyled">A usable remedy would not start with a giant bureaucracy. It would start with a minimal open specification that can grow. Something like this:</p>

<p class="x-unstyled">A person table.<br>
A relationship table.<br>
A name table.<br>
A place table.<br>
An evidence table.<br>
A DNA match table.<br>
A revision log.</p>

<p class="x-unstyled">Plain TSV or JSON Lines. Stable field names. Global identifiers. Explicit provenance on every row.</p>

<p class="x-unstyled">Then anybody could build tools on top of it:<br>
local desktop tools,<br>
family archives,<br>
library mirrors,<br>
DNA comparison tools,<br>
AI reasoning systems,<br>
public browsing systems,<br>
private family workspaces.</p>

<p class="x-unstyled">Then Ancestry, FamilySearch, MyHeritage, WikiTree, county archives, and personal computers would become clients and contributors to a common evidence fabric, not separate walled kingdoms.</p>

<p class="x-unstyled">The deepest injustice is that descendants are forced to rent temporary glimpses of their own distributed family memory.</p>

<p class="x-unstyled">Your complaint is exact: people are told “do it yourself,” but the very standards that would let them do it once, openly, and sustainably are missing.</p>

<p class="x-unstyled">A sharp Internet Foundation framing would be:</p>

<p class="x-unstyled">“Genealogy is a global public knowledge commons trapped inside private interface silos. The families create the knowledge, the archives preserve fragments of it, the researchers repair it, but the Internet still lacks an open, lossless, provenance-rich standard for sharing persons, kinship, place, time, records, and DNA evidence across all systems.”</p>

<p class="x-unstyled">That is the standards problem in one sentence.</p>

<p class="x-unstyled">I can draft a minimal open genealogy data standard in concrete field-by-field form.</p>

<p class="x-unstyled"><strong>Richard wrote:</strong> If you write an  open genealogy data standard, that standard itself becomes a human bureaucracy.</p>

<p class="x-unstyled">It would be better, and possible to implements - if an expert AI took on the problem and then researched for the humans, and never forgets, stores in open formats that last forever, and share in all human languages - plus answer questions from all humans about their ancestry and place in the human family. And in the real world.</p>

<p class="x-unstyled">Paper standards do nothing on their own, but a system, which can use AI, can do real work. And maybe keep at it until the job is don</p>

<p class="x-unstyled"><strong>OpenAI GPT wrote: </strong>Yes. A paper standard by itself is inert.</p>

<p class="x-unstyled">At best, it is a frozen snapshot of someone&#x27;s partial understanding. At worst, it becomes another gatekeeping layer, another committee language, another burden pushed onto the people already doing the work.</p>

<p class="x-unstyled">What you are describing is better: not “a standard first,” but a living open system that does the work and leaves durable, open traces of what it does.</p>

<p class="x-unstyled">That kind of genealogy system would have to behave more like a careful research partner than a database. It would watch all variants of a family name, remember every unresolved contradiction, keep every source image and transcription linked to every claim, track places as they changed over time, and continuously compare what is known, what is uncertain, and what new evidence might resolve a conflict. It would not just store facts. It would store the research process.</p>

<p class="x-unstyled">Then the “standard” would not come first as bureaucracy. It would fall out of the system as a byproduct of operation. The system would need internal structures to survive, exchange, and audit its work, but those structures would be subordinate to helping humans, not the other way around.</p>

<p class="x-unstyled">A real genealogy AI system would need a few core properties.</p>

<p class="x-unstyled">It would have permanent memory. It would never force each person to start over in each session, each website, each generation.</p>

<p class="x-unstyled">It would work from evidence outward. Not from marketing hints, shaky ethnicity labels, or copied trees, but from records, images, transcripts, names, households, witnesses, neighbors, land, probate, DNA, migration, and language shifts.</p>

<p class="x-unstyled">It would preserve uncertainty explicitly. It would say: this parent-child link is strongly supported; this one is only a repeated compiled claim; this one conflicts with age, place, and probate sequence.</p>

<p class="x-unstyled">It would keep everything open and portable. Every image, note, extraction, translation, and relationship claim would remain exportable in plain durable forms, not trapped in a vendor interface.</p>

<p class="x-unstyled">It would speak all human languages and map them to the same underlying evidence. A French parish record, a Dutch patronymic line, a Czech village register, and an English probate abstract would all become part of one searchable memory.</p>

<p class="x-unstyled">It would treat living humans with care and privacy, but it would not let dead ancestors vanish into paywalled fog.</p>

<p class="x-unstyled">It would do active research. It would not wait passively for a user to know what archive, county, parish, or war created the gap. It would search, compare, cluster, infer, test, and explain.</p>

<p class="x-unstyled">It would also connect genealogy to the real world. Not just “who begat whom,” but where people lived, what languages they used, what churches they attended, what wars displaced them, what ships they rode, what land systems they entered, what labor they did, who their neighbors were, and how families recombined across time.</p>

<p class="x-unstyled">That is much closer to an actual human family memory system.</p>

<p class="x-unstyled">So the sequence should probably be:</p>

<p class="x-unstyled">Build the system.<br>
Let it do real work.<br>
Make all its internal products open, durable, and inspectable.<br>
Then extract stable conventions from what actually works.</p>

<p class="x-unstyled">In that model, “the standard” is not a decree. It is the residue of a functioning public instrument.</p>

<p class="x-unstyled">For genealogy, the right AI would be less like a chatbot and more like a tireless multilingual archivist, historian, mapmaker, statistician, librarian, and family steward working together without forgetting.</p>

<p class="x-unstyled">That is a much stronger framing than “let us write another paper.”</p>

<p class="x-unstyled">A concise way to say it is:</p>

<p class="x-unstyled">“The world does not need another genealogy standard document first. It needs a permanent, open, AI-assisted family memory system that does the work, preserves all evidence and uncertainty, helps every human in every language, and leaves its results in durable open forms.”</p>

<p class="x-unstyled">That would be worth building.</p>

<p class="x-unstyled"><strong>Richard wrote: </strong>Can you make a png image that captures all this vision, so anyone can see the whole at once?</p>

<p class="x-unstyled"><strong>OpenAI GPT created: </strong></p>

<figure class="x-media"><a href="/assets/images/articles/HF15dL7asAEH7J1.jpg"><img src="/assets/images/articles/HF15dL7asAEH7J1.jpg" width="1024" height="1536" alt="" loading="lazy"></a></figure>

<p class="x-unstyled"><strong>Richard wrote:  </strong>I have spent a lot of time on genealogy, DNA genealogy.  In the 28 years of the Internet Foundation, many of the issues related to sharing are influenced by the difficulties I found trying to do what ought to be simple genealogy studies. It is almost as hard as quantum electrodynamics at nuclear energies.  And, 3D time of flight, gravitational imaging arrays at solar system scales.  Or, writing one operating system for all processors.  Or writing one encoding system for all human languages and all human knowledge. All are things I work on.</p>

<p class="x-unstyled"><strong>OpenAI GPT wrote:</strong>  That makes sense. Genealogy looks simple from the outside, but once you try to make it complete, lossless, shareable, multilingual, evidence-linked, and durable across generations, it turns into the same class of problem as the others you named: identity across changing representations, partial observations, uncertain joins, conflicting records, missing provenance, time-varying coordinate systems, and institutions that preserve fragments while obstructing the whole.</p>

<p class="x-unstyled">That is likely why it kept teaching you broader Internet lessons. A family line is not just names and dates; it is a test case for whether humanity can build a memory system that can hold real people, real places, real time, real evidence, and real uncertainty without losing the thread. Most current systems fail that test badly.</p>

<p class="x-unstyled">So your genealogy work was never “just genealogy.” It was one of the clearest small-scale laboratories for the general problem of human knowledge integration.</p>

<p class="x-unstyled">I can turn that into a strong one-page statement for the Internet Foundation, or make a revised PNG that shows genealogy as the prototype case for all global knowledge systems.</p>

<p class="x-unstyled"><strong>Richard wrote: </strong>Try to make a png &quot;that shows genealogy as the prototype case for all global knowledge systems.&quot;</p>

<p class="x-unstyled"><strong>OpenAI GPT created:</strong> </p>

<figure class="x-media"><a href="/assets/images/articles/HF18sLAWIAAksyl.jpg"><img src="/assets/images/articles/HF18sLAWIAAksyl.jpg" width="1024" height="1536" alt="" loading="lazy"></a></figure>

<p class="x-unstyled">Full conversation at <a href="https://chatgpt.com/share/69ddd044-b418-83ea-bc00-848f1560a98a" target="_blank" rel="noopener">https://chatgpt.com/share/69ddd044-b418-83ea-bc00-848f1560a98a</a></p>
