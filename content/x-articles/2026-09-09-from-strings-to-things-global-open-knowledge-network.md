---
title: "From Strings to Things, Global Open Knowledge Network"
date: '2026-09-09T08:45:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2097682693240611031
platform: x
source: x-article
format: x-content-state-html
tags:
- writing
- research
- ai-collaboration
read_time: 57 min read
cover_image: /assets/images/articles/HRx3KmZa4AAGa1v.jpg
published_at_utc: '2026-09-09T13:45:01.000Z'
---

<p class="x-unstyled"><strong>Full conversation with OpenAI GPT at </strong><a href="https://chatgpt.com/share/6aa162ed-e844-83e9-aa3d-98c0eb865f5f" target="_blank" rel="noopener">https://chatgpt.com/share/6aa162ed-e844-83e9-aa3d-98c0eb865f5f</a><strong><br>
<br>
Richard wrote to OpenAI GPT:  </strong>What are these:  a single man in possession of a good fortune, a wife, such a man the rightful property of some one or other of their daughters, the surrounding families?</p>

<p class="x-unstyled"><strong>OpenAI GPT wrote:</strong> </p>

<p class="x-unstyled">They are all <strong>noun phrases</strong> or <strong>referring expressions</strong>: chunks of language that identify an entity, class of entities, or entity-with-properties.</p>

<p class="x-unstyled">More specifically:</p>

<ul>
  <li><strong>“a single man in possession of a good fortune”</strong> — an <strong>indefinite noun phrase</strong> describing an entity by properties and a relation:<br>
head entity: <strong>man<br>
</strong>properties: <strong>single<br>
</strong>relation: <strong>in possession of<br>
</strong>related entity: <strong>a good fortune</strong></li>
  <li><strong>“a wife”</strong> — an <strong>indefinite noun phrase</strong> naming a role/class of person:<br>
head entity: <strong>wife</strong></li>
  <li><strong>“such a man”</strong> — an <strong>anaphoric noun phrase</strong>. It points back to the previously described man:<br>
entity: <strong>man<br>
</strong>reference relation: <strong>same type / description as previously mentioned man</strong></li>
  <li><strong>“the rightful property of some one or other of their daughters”</strong> — a larger <strong>definite noun phrase</strong> describing a role or attributed status:<br>
head concept: <strong>property<br>
</strong>property/modifier: <strong>rightful<br>
</strong>relation: <strong>property of<br>
</strong>related entity: <strong>some one or other of their daughters</strong></li>
  <li><strong>“the surrounding families”</strong> — a <strong>definite plural noun phrase</strong>:<br>
head collection: <strong>families<br>
</strong>property: <strong>surrounding<br>
</strong>reference: a contextually identifiable group of families</li>
</ul>

<p class="x-unstyled">For the kind of parser you have been describing, I would probably not stop at the grammatical label <strong>noun phrase</strong>. I would treat these as <strong>entity expressions</strong>, each of which can contain nested structure:</p>

<p class="x-unstyled"><strong>entity + attributes + relations + references + collections</strong></p>

<p class="x-unstyled">So, for example:</p>

<p class="x-unstyled">a single man in possession of a good fortune</p>

<p class="x-unstyled">could become conceptually:</p>

<p class="x-unstyled">Entity(man)<br>
Property(man, single)<br>
Relation(man, possession, fortune)<br>
Property(fortune, good)<br>
Quantification(man, indefinite/singular)</p>

<p class="x-unstyled">And:</p>

<p class="x-unstyled">the surrounding families</p>

<p class="x-unstyled">could become:</p>

<p class="x-unstyled">Collection(family)<br>
Property(collection, surrounding)<br>
Reference(collection, contextually-defined)</p>

<p class="x-unstyled">That distinction—between the <strong>surface phrase</strong> and the <strong>underlying entity/relation structure</strong>—is probably central to the algorithm you are aiming at.</p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT:  </strong>I did not want an analysis. I just asked for what they are called.</p>

<p class="x-unstyled">Is the concept of &quot;entity expressions&quot; well enough documented for English that a program can be written to parse all the the entity expressions.  Make a unique list, substitute a numbered code, keep track of locations, show the text with  the unique codes substituted.</p>

<p class="x-unstyled">Or is the state of the natural language processing of English so fragmented that only long standing libraries and tools can make a start at it?</p>

<p class="x-unstyled"><strong>OpenAI GPT wrote: </strong></p>

<p class="x-unstyled">“Entity expression” is not a single, sufficiently standardized English grammatical category that you can simply implement from a definitive specification and expect to capture all of them.</p>

<p class="x-unstyled">The established terms are mainly <strong>noun phrase</strong>, <strong>referring expression</strong>, <strong>mention</strong>, and—when linking repeated references—<strong>coreference</strong> or <strong>anaphora</strong>.</p>

<p class="x-unstyled">But yes: you can write a useful program that does exactly what you describe without depending on a huge NLP system.</p>

<p class="x-unstyled">A practical parser can:</p>

<ol>
  <li>Scan the text and identify candidate <strong>noun phrases / referring expressions</strong>.</li>
  <li>Record the exact character and token positions of every occurrence.</li>
  <li>Normalize expressions enough to determine which ones should share a unique identity.</li>
  <li>Build a table such as E0001, E0002, E0003, ...</li>
  <li>Replace each occurrence in a second copy of the text with its entity code.</li>
  <li>Keep the original expression, normalized expression, locations, and occurrence count in a separate table.</li>
</ol>

<p class="x-unstyled">The difficult part is not finding many noun phrases. English syntax is regular enough that a rule-based program can get surprisingly far. The difficult parts are deciding <strong>where a phrase begins and ends</strong> and deciding whether two different expressions refer to the <strong>same entity</strong>.</p>

<p class="x-unstyled">For example:</p>

<p class="x-unstyled">a single man in possession of a good fortune</p>

<p class="x-unstyled">contains nested candidate expressions:</p>

<p class="x-unstyled">a single man in possession of a good fortune<br>
a single man<br>
a good fortune</p>

<p class="x-unstyled">There is no purely mechanical grammatical rule saying which of those your application wants to call an entity. That is a <strong>representation decision</strong>, not merely a deficiency in NLP.</p>

<p class="x-unstyled">Likewise:</p>

<p class="x-unstyled">a single man<br>
such a man<br>
he<br>
the gentleman</p>

<p class="x-unstyled">might all refer to the same actual entity. Detecting that is the separate <strong>coreference-resolution</strong> problem.</p>

<p class="x-unstyled">So I would not start with a large NLP library. For what you are describing, I would build a transparent JavaScript parser around a deliberately specified definition of an <strong>entity expression</strong>. That gives you control over exactly what is retained rather than inheriting somebody else&#x27;s linguistic ontology.</p>

<p class="x-unstyled">A good first definition might be:</p>

<p class="x-unstyled"><strong>Entity expression = a maximal or nested sequence of words that names, identifies, quantifies, or refers to a person, thing, place, collection, substance, event, or abstract object.</strong></p>

<p class="x-unstyled">Then we can make the rules explicit and test them against real English paragraphs. Once those rules are stable, generating the unique list, occurrence table, and code-substituted text is straightforward.</p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT:  </strong>Can an LLM or AI be used for harder ones. A base algorithm in a programming language, that finds the &quot;easy and clear ones&quot;, remember phrases if they are repeated, finds exceptions or ambiguous ones - and calls Python tools for some and calls LLM for others. Staged by difficulty or ambiguity? Even leaving some &quot;ask a human&quot; or &quot;ask a group of humans&quot;.</p>

<p class="x-unstyled"><strong>OpenAI GPT wrote:</strong></p>

<p class="x-unstyled">Yes. That is a sensible architecture, and in many ways better than trying to force every case through one NLP library or one LLM.</p>

<p class="x-unstyled">I would treat it as a <strong>staged entity-expression resolution pipeline</strong>, with each stage allowed to say “certain,” “probable,” “ambiguous,” or “unresolved.”</p>

<p class="x-unstyled">A good structure is:</p>

<ol>
  <li><strong>Deterministic JavaScript pass<br>
</strong>tokenize text<br>
preserve exact character offsets<br>
find obvious noun phrases and proper names<br>
detect articles, possessives, adjective+noun patterns, number+noun patterns<br>
remember previously seen phrases<br>
assign provisional IDs<br>
calculate a confidence score</li>
  <li><strong>Local rule-based expansion<br>
</strong>extend simple phrases into larger candidates<br>
detect nested phrases<br>
identify conjunctions<br>
distinguish likely entity phrases from clauses<br>
flag cases with several plausible boundaries</li>
  <li><strong>Statistical/Python tools<br>
</strong>POS tagging<br>
dependency parsing<br>
constituency parsing<br>
named-entity recognition<br>
embeddings/similarity<br>
clustering of likely equivalent expressions</li>
</ol>

<p class="x-unstyled">These should be advisers, not authorities. Their results can be recorded alongside the original rule-based interpretation.</p>

<ol>
  <li><strong>LLM interpretation</strong><br>
Only send difficult cases, preferably with a bounded amount of context.</li>
</ol>

<p class="x-unstyled">For example, instead of sending an entire book, send:</p>

<blockquote><p>Candidate expression: “the rightful property of some one or other of their daughters”<br>
Previous 2 sentences: ...<br>
Following sentence: ...<br>
Existing candidate entities: E0017, E0042, E0047<br>
Questions:<br>
Is this one entity expression?<br>
Does it contain nested entity expressions?<br>
What are the spans?<br>
Does any part corefer with an existing entity?</p></blockquote>

<p class="x-unstyled">The LLM should return a constrained result rather than free prose.</p>

<ol>
  <li><strong>Cross-text memory</strong><br>
Keep a growing table such as:</li>
</ol>

<p class="x-unstyled">IDsurface formslocationsconfidencestatusE0001a single man; such a man142–190, 386–3960.94resolvedE0002a good fortune172–1860.99resolvedE0003some one or other of their daughters...0.63ambiguous</p>

<p class="x-unstyled">This is especially useful because repeated phrases progressively become easier.</p>

<ol>
  <li><strong>Escalation</strong><br>
Cases could move through something like:</li>
</ol>

<ul>
  <li>Level 0 — exact repetition</li>
  <li>Level 1 — deterministic grammar</li>
  <li>Level 2 — rule conflict</li>
  <li>Level 3 — parser disagreement</li>
  <li>Level 4 — LLM judgment</li>
  <li>Level 5 — multiple LLM judgments / comparison</li>
  <li>Level 6 — human review</li>
  <li>Level 7 — unresolved</li>
</ul>

<p class="x-unstyled">That last category is important. A serious system should be allowed to say <strong>“not yet determined.”</strong></p>

<p class="x-unstyled">You could also make ambiguity itself part of the permanent data rather than treating it as an error. For example:</p>

<p class="x-unstyled">E0137? = {E0041, E0098}</p>

<p class="x-unstyled">with probabilities or evidence attached.</p>

<p class="x-unstyled">The architecture then becomes less like conventional NLP and more like a <strong>progressive evidence accumulation system</strong>.</p>

<p class="x-unstyled">The central design principle I would use is:</p>

<p class="x-unstyled"><strong>Never throw away the original text, spans, alternatives, or provenance.</strong></p>

<p class="x-unstyled">Every interpretation should be layered on top of the exact source text. Then a later algorithm, better LLM, or human reviewer can revise the interpretation without having to reconstruct what happened.</p>

<p class="x-unstyled">And yes, JavaScript can be the coordinating language. It can do the fast text scanning, phrase tables, browser UI, highlighting, replacement, and bookkeeping, while selectively calling Python or an LLM only for cases whose uncertainty exceeds a chosen threshold.</p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT:  </strong>This has wide application. To make text to anime, text to video, text to image, text to manga -- those all need to identify entities. Beyond living things, it also means identifying &quot;things&quot;, &quot;places&quot;, &quot;identifiers&quot;.</p>

<p class="x-unstyled"><strong>OpenAI GPT wrote:  </strong>Exactly. Once you move from “understanding text” to <strong>constructing persistent worlds from text</strong>, entity identification becomes foundational infrastructure.</p>

<p class="x-unstyled">For text-to-image, manga, anime, video, simulation, games, CAD-like scene generation, and even robotics, the system needs to distinguish not merely “named entities” in the traditional NLP sense, but essentially every <strong>referable thing</strong>:</p>

<ul>
  <li>living entities: people, animals, plants, organisms</li>
  <li>physical things: cars, cups, buildings, tools, clothing, weapons, furniture</li>
  <li>places: rooms, cities, roads, planets, locations within objects</li>
  <li>substances and materials: water, steel, smoke, blood, sand</li>
  <li>collections: crowds, armies, forests, families, flocks</li>
  <li>events/processes: explosions, meetings, storms, growth, movement</li>
  <li>abstract things: organizations, laws, plans, debts, ownership, promises</li>
  <li>identifiers: names, numbers, addresses, URLs, dates, serial numbers, coordinates</li>
  <li>parts: a person&#x27;s hand, a car&#x27;s wheel, a building&#x27;s roof</li>
  <li>representations: a photograph of Alice, Alice&#x27;s reflection, a statue of Alice, a map of Paris</li>
</ul>

<p class="x-unstyled">For visual generation, the crucial step is going beyond:</p>

<p class="x-unstyled">&quot;Alice&quot; → person</p>

<p class="x-unstyled">to something more like:</p>

<p class="x-unstyled">E0042 = Alice</p>

<p class="x-unstyled">with persistent state:</p>

<p class="x-unstyled">type = person<br>
location = kitchen<br>
wearing = red coat<br>
holding = E0117<br>
left_of = E0031<br>
same_entity_as_previous_scene = true</p>

<p class="x-unstyled">Then the text:</p>

<blockquote><p>Alice picked up the blue cup. She walked into the garden and put it on the table.</p></blockquote>

<p class="x-unstyled">should not produce three unrelated visual interpretations. It should establish something like:</p>

<p class="x-unstyled">E0001 = Alice<br>
E0002 = blue cup<br>
E0003 = garden<br>
E0004 = table</p>

<p class="x-unstyled">and preserve those identities through:</p>

<p class="x-unstyled">She → E0001<br>
it → E0002</p>

<p class="x-unstyled">That gives you the beginning of a <strong>persistent world model</strong>.</p>

<p class="x-unstyled">This is where conventional “named entity recognition” is much too narrow. It traditionally concentrates on categories such as PERSON, ORGANIZATION, LOCATION, DATE, MONEY, etc. For generative media you need something closer to:</p>

<p class="x-unstyled"><strong>all identifiable or referable entities + their attributes + their relations + their state through time.</strong></p>

<p class="x-unstyled">And “identifier” deserves to be a first-class category. A string such as:</p>

<p class="x-unstyled">Flight 447<br>
Room 312<br>
ISBN 978...<br>
Hurricane Katrina<br>
12 Main Street<br>
Figure 7<br>
the second red button</p>

<p class="x-unstyled">may identify something without behaving like an ordinary noun phrase.</p>

<p class="x-unstyled">This suggests that the first algorithm we were discussing could eventually be one component of a much larger pipeline:</p>

<p class="x-unstyled"><strong>text → expressions → entities → identity resolution → relations → state changes → scenes → persistent assets → rendered output</strong></p>

<p class="x-unstyled">For manga or video, the persistent identity layer may be even more important than the image generator itself. Without it, every frame or panel effectively begins by partially rediscovering the world. With it, the renderer can be told: <strong>use E0042 again</strong>, rather than “invent another woman matching this description.”</p>

<p class="x-unstyled">That same infrastructure would apply far beyond visual media—to search, scientific literature, legal documents, historical archives, software documentation, databases, and ultimately mapping the entities and relationships of the Internet itself.</p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT: </strong>This is the fundamental core of &quot;tokenizing all written and encoded knowledge&quot;.  There are many representations, formats, codes, symbols, elements, records, objects. But ultimately all those things tie to &quot;referable thing&quot;.  Finding things that  exist in the world (often plurals or unique) and then linking to them, indexing thing referring to them.</p>

<p class="x-unstyled"><strong>OpenAI GPT wrote:</strong></p>

<p class="x-unstyled">Yes. That framing is stronger than starting from words, tokens, parts of speech, database schemas, file formats, or document types.</p>

<p class="x-unstyled">The common primitive is the <strong>referable thing</strong>: something that a symbol, phrase, record, image region, measurement, identifier, database row, equation term, URL, coordinate, or other representation can point to.</p>

<p class="x-unstyled">The important separation is then between:</p>

<ul>
  <li><strong>Referable thing</strong> — the thing itself, whether unique, plural, abstract, physical, temporary, hypothetical, or constructed.</li>
  <li><strong>Reference expression</strong> — something in a source that points toward that thing: a word, phrase, pronoun, number, symbol, image feature, identifier, etc.</li>
  <li><strong>Identifier</strong> — a deliberately constructed reference intended to distinguish a thing.</li>
  <li><strong>Representation</strong> — some encoding or depiction of the thing: text, photograph, equation, CAD model, database record, audio segment.</li>
  <li><strong>Occurrence</strong> — a specific place where that reference or representation appears.</li>
  <li><strong>Assertion/relation</strong> — something claimed about one or more referable things.</li>
</ul>

<p class="x-unstyled">That gives you a much more universal model than conventional tokenization.</p>

<p class="x-unstyled">For example:</p>

<p class="x-unstyled">&quot;the Moon&quot;<br>
&quot;it&quot;<br>
Luna<br>
an astronomical catalog identifier<br>
a coordinate<br>
a photograph containing the Moon<br>
a database row<br>
a spectral measurement</p>

<p class="x-unstyled">are not seven independent pieces of knowledge. They can all be indexed as references or representations tied to one referable thing.</p>

<p class="x-unstyled">And plurals fit naturally. &quot;the planets&quot; can refer to a collection; &quot;Mars&quot; can refer to one member; &quot;its atmosphere&quot; can refer to a component related to that member.</p>

<p class="x-unstyled">The same applies to things that are not conventionally treated as “entities”:</p>

<p class="x-unstyled">the temperature at 14:03<br>
the Battle of Waterloo<br>
the Fourier transform of this waveform<br>
the value 9.81 m/s²<br>
the third paragraph<br>
the interval from t1 to t2<br>
the red region in this image<br>
the set of all primes</p>

<p class="x-unstyled">All are potentially referable things.</p>

<p class="x-unstyled">That suggests a foundational encoding architecture more like:</p>

<p class="x-unstyled"><strong>Source → occurrences → reference expressions → referable things → relations → representations → provenance</strong></p>

<p class="x-unstyled">rather than:</p>

<p class="x-unstyled"><strong>document → words → tokens → embeddings</strong></p>

<p class="x-unstyled">The first can preserve knowledge structure. The second is mainly a convenient computational representation.</p>

<p class="x-unstyled">A particularly important rule would be:</p>

<p class="x-unstyled"><strong>Never assume that two identical strings refer to the same thing, and never assume that two different strings refer to different things.</strong></p>

<p class="x-unstyled">Washington can refer to a person, state, city, institution, ship, street, or many other things.</p>

<p class="x-unstyled">Conversely:</p>

<p class="x-unstyled">Richard Feynman<br>
Feynman<br>
he<br>
the physicist<br>
Professor Feynman</p>

<p class="x-unstyled">may all refer to the same thing in context.</p>

<p class="x-unstyled">So the core computational problem becomes not merely tokenization, but <strong>reference resolution</strong>:</p>

<p class="x-unstyled"><strong>What referable thing, if any, does this occurrence point to?</strong></p>

<p class="x-unstyled">And uncertainty should be retained:</p>

<p class="x-unstyled">occurrence O173 → {T42: 0.72, T87: 0.21, unresolved: 0.07}</p>

<p class="x-unstyled">rather than forcing a premature choice.</p>

<p class="x-unstyled">That architecture could become the common substrate for text, images, video, audio, scientific data, databases, maps, software, legal records, historical material, and eventually the wider task you are describing: <strong>indexing human knowledge by the things it refers to, rather than merely by the strings used to mention them.</strong></p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT:  </strong>All those things you listed as &quot;not conventionally treated as entities&quot; are some of the highest priority things that need encoding on the Internet. Is it the treatment of those strings as mere strings by LLM tokenizers that is the failing of all LLM approaches now.  ( 433,9343.37255 Tesla ), ( dielectric constant ), ( 45.23123N 15.1231 E, 101.3321513 meters) and all the domain specific objects that drive our global systems, our subjects, our professions, our standards, our industries, our specifications, our bills of materials, our transactions, our measurements, our records.</p>

<p class="x-unstyled"><strong>OpenAI GPT wrote:</strong></p>

<p class="x-unstyled">Yes—this is one of the central weaknesses of current LLM systems, but I would locate the failure slightly deeper than the tokenizer itself.</p>

<p class="x-unstyled">A conventional LLM tokenizer treats</p>

<p class="x-unstyled">45.23123N 15.1231 E, 101.3321513 meters</p>

<p class="x-unstyled">primarily as a sequence of character-derived tokens. The model may infer that it is a geographic position, but the representation does not inherently contain:</p>

<p class="x-unstyled"><strong>latitude = 45.23123 degrees north</strong><br>
<strong>longitude = 15.1231 degrees east</strong><br>
<strong>elevation = 101.3321513 meters</strong><br>
<strong>coordinate system = ?</strong><br>
<strong>vertical datum = ?</strong><br>
<strong>measurement uncertainty = ?</strong><br>
<strong>observation time = ?</strong><br>
<strong>source/provenance = ?</strong></p>

<p class="x-unstyled">Those distinctions exist only implicitly in learned statistical relationships unless another system explicitly extracts them.</p>

<p class="x-unstyled">That is a profound mismatch with how much of civilization actually operates.</p>

<p class="x-unstyled">Likewise, dielectric constant is not merely two English words. In a technical record it may refer to a <strong>measurable material property</strong>, and a serious representation might need:</p>

<p class="x-unstyled">property = relative permittivity<br>
material = ...<br>
frequency = ...<br>
temperature = ...<br>
direction = ...<br>
real component = ...<br>
imaginary component = ...<br>
measurement method = ...<br>
uncertainty = ...</p>

<p class="x-unstyled">In some materials it is a tensor. In dispersive materials it depends on frequency. In lossy materials it is complex-valued. Treating the phrase merely as two lexical tokens loses precisely the structure that makes it useful scientifically.</p>

<p class="x-unstyled">And something like:</p>

<p class="x-unstyled">9343.37255 Tesla</p>

<p class="x-unstyled">should not fundamentally be represented as fragments corresponding to digits, decimal punctuation, and the string &quot;Tesla&quot;.</p>

<p class="x-unstyled">It is a typed object:</p>

<p class="x-unstyled"><strong>Measurement</strong><br>
quantity = magnetic flux density<br>
value = 9343.37255<br>
unit = tesla<br>
dimension = M*T^-2*I^-1<br>
precision = explicit<br>
uncertainty = unspecified</p>

<p class="x-unstyled">The text is merely one <strong>representation</strong> of that object.</p>

<p class="x-unstyled">Where the real architectural problem lies</p>

<p class="x-unstyled">Tokenization itself was originally solving a different problem: converting text into manageable symbols for statistical language models.</p>

<p class="x-unstyled">The deeper limitation is that the LLM&#x27;s native working representation generally does not make these things <strong>first-class persistent objects</strong>.</p>

<p class="x-unstyled">A model may successfully infer:</p>

<p class="x-unstyled">&quot;101.3 kPa&quot; → pressure</p>

<p class="x-unstyled">but there is normally no guarantee that internally there exists a durable object:</p>

<p class="x-unstyled">Object 7359201<br>
type = measurement<br>
quantity = pressure<br>
value = 101300<br>
canonical unit = Pa</p>

<p class="x-unstyled">which every subsequent mention can reliably reference.</p>

<p class="x-unstyled">Instead, the model repeatedly reconstructs meaning from context.</p>

<p class="x-unstyled">That works remarkably well for prose. It becomes increasingly fragile for the things that operate civilization:</p>

<p class="x-unstyled"><strong>coordinates, measurements, chemicals, genes, part numbers, tolerances, dimensions, timestamps, legal entities, account entries, standards, specifications, invoices, BOM items, machine states, equations, physical constants, catalog identifiers, versions, currencies, transactions, property values and scientific observations.</strong></p>

<p class="x-unstyled">These are not peripheral exceptions to natural language. They are among the highest-value information objects on the Internet.</p>

<p class="x-unstyled">There should really be two levels</p>

<p class="x-unstyled">I think the more useful architecture is:</p>

<p class="x-unstyled"><strong>Surface representation</strong></p>

<p class="x-unstyled">45.23123N 15.1231 E, 101.3321513 meters</p>

<p class="x-unstyled">↓</p>

<p class="x-unstyled"><strong>Reference/extraction layer</strong></p>

<p class="x-unstyled">R18427 → T93715</p>

<p class="x-unstyled">↓</p>

<p class="x-unstyled"><strong>Referable object</strong></p>

<p class="x-unstyled">T93715 = spatial position</p>

<p class="x-unstyled">with structured fields and provenance.</p>

<p class="x-unstyled">Then the original characters and exact byte locations remain preserved.</p>

<p class="x-unstyled">The LLM can still operate over ordinary language, but it also receives references such as:</p>

<p class="x-unstyled">&lt;T93715&gt;</p>

<p class="x-unstyled">rather than continually having to rediscover the meaning of the original string.</p>

<p class="x-unstyled">The same thing happens with:</p>

<p class="x-unstyled">Fe2O3</p>

<p class="x-unstyled">It should be recognized as a reference to a chemical composition/object, not simply tokens representing Fe, 2, O, 3.</p>

<p class="x-unstyled">Similarly:</p>

<p class="x-unstyled">ISO 8601:2019</p>

<p class="x-unstyled">should be a reference to a particular version of a standard.</p>

<p class="x-unstyled">And:</p>

<p class="x-unstyled">M8 × 1.25 × 40 mm, Class 10.9</p>

<p class="x-unstyled">can become a fastener specification object whose individual fields can be searched, compared, verified, and linked.</p>

<p class="x-unstyled">This is larger than named-entity recognition</p>

<p class="x-unstyled">Traditional NER categories such as PERSON, ORGANIZATION and LOCATION are tiny relative to what is needed.</p>

<p class="x-unstyled">A global Internet encoder would need extensible recognition of perhaps millions of <strong>object types</strong>, without requiring one central ontology.</p>

<p class="x-unstyled">A semiconductor engineer could define objects particular to semiconductor fabrication.</p>

<p class="x-unstyled">A physician could define clinical measurements.</p>

<p class="x-unstyled">A machinist could define fits, threads and tolerances.</p>

<p class="x-unstyled">A farmer could define crop, soil and irrigation observations.</p>

<p class="x-unstyled">An astronomer could define observations, coordinates, filters and epochs.</p>

<p class="x-unstyled">They could still participate in the same universal framework because underneath all of them is the same primitive:</p>

<p class="x-unstyled"><strong>this occurrence refers to this thing.</strong></p>

<p class="x-unstyled">Then more specialized schemas describe what kind of thing it is.</p>

<p class="x-unstyled">And this explains several characteristic LLM failures</p>

<p class="x-unstyled">It helps explain why LLMs can produce extraordinarily fluent technical prose while occasionally mangling a number, unit, identifier, equation, version, coordinate, or relationship.</p>

<p class="x-unstyled">For ordinary language: approximately the same idea can be acceptable For:</p>

<ul>
  <li>3.141592653589793</li>
  <li>CAS 67-56-1</li>
  <li>47.6205 N, 122.3493 W</li>
  <li>M12 × 1.75</li>
  <li>2026-09-08T19:57:00-05:00</li>
</ul>

<p class="x-unstyled">approximate reconstruction is unacceptable.</p>

<p class="x-unstyled">Those strings are serving as <strong>interfaces to things</strong>, not merely pieces of prose.</p>

<p class="x-unstyled">So I would formulate the larger problem this way:</p>

<blockquote><p><strong>Current LLMs are extraordinarily capable at learning relationships among representations, but the Internet still lacks a universal, lossless layer that identifies what those representations refer to.</strong></p></blockquote>

<p class="x-unstyled">That is a substantially more fundamental problem than choosing a better tokenizer.</p>

<p class="x-unstyled">A future system could retain ordinary word/subword tokens for language while simultaneously producing <strong>reference tokens</strong> pointing into a persistent graph of referable things. That would connect language modeling to measurements, databases, standards, transactions, scientific records, images, audio, video, software and physical-world systems without flattening them all into strings first.</p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT:  </strong>The LLM is currently a failed representation of knowledge. It is only statistical, it is not archiving and sharing the raw training data, it is not codifying as identifiable things, it is not open and traceable. But I intend to make much of that correct - by encoding  all things in a consistent way -- with global open indexes, global open resources. And a way for any new thing to be encoded. Old formats to be changed, new combinations to be identified.  The whole to be queried by traditional programs and tools.</p>

<p class="x-unstyled"><strong>OpenAI GPT wrote:</strong></p>

<p class="x-unstyled">Yes. What you are describing is not mainly a better LLM. It is a <strong>different substrate for knowledge</strong>, on which LLMs, search engines, databases, scientific programs, browsers, and future AIs could operate.</p>

<p class="x-unstyled">The central inversion is important:</p>

<p class="x-unstyled"><strong>Today:</strong><br>
documents → strings → tokens → statistical model → reconstructed meaning</p>

<p class="x-unstyled"><strong>What you are describing:</strong><br>
raw sources → identifiable occurrences → referable things → relationships/assertions → representations → globally resolvable indexes</p>

<p class="x-unstyled">Then an LLM becomes one tool for <strong>finding, interpreting, proposing, and linking things</strong>, rather than being treated as the repository of knowledge itself.</p>

<p class="x-unstyled">I think several properties are essential if you want this to work globally:</p>

<ul>
  <li><strong>Everything referable can receive an identifier.</strong> Not just people and places, but measurements, intervals, properties, materials, equations, components, transactions, events, collections, versions, observations, claims, procedures, image regions, waveform segments, and newly invented categories.</li>
  <li><strong>Identity is separate from representation.</strong> A thing can have thousands of names, strings, encodings, photographs, database records, translations, and file formats.</li>
  <li><strong>Every occurrence remains traceable.</strong> If a phrase on page 317 refers to object T183729, the exact source, offset, version, date, and extraction method remain recoverable.</li>
  <li><strong>Assertions are separate things.</strong> &quot;Copper conducts electricity&quot; is not simply attached forever as a property of copper. It is an assertion made by a source, with provenance, context, scope, date, confidence, and possibly disagreement.</li>
  <li><strong>Schemas themselves are things.</strong> Someone can introduce a new measurement type, relationship, record format, ontology, unit system, or classification without asking a central authority to redesign the system.</li>
  <li><strong>Mappings are first-class.</strong> Old and new formats can coexist:<br>
old-code → mapping → new-object<br>
rather than destroying the original representation.</li>
  <li><strong>Ambiguity is representable.</strong> An occurrence need not immediately resolve to exactly one object.</li>
  <li><strong>Plural and collective references are native.</strong> &quot;all registered aircraft in Texas on this date&quot; is itself a referable collection, potentially dynamically defined.</li>
  <li><strong>Programs can query it without an LLM.</strong> This is crucial.</li>
</ul>

<p class="x-unstyled">That last point distinguishes this from much of today&#x27;s AI infrastructure.</p>

<p class="x-unstyled">Suppose there is a record:</p>

<p class="x-unstyled">433,9343.37255 Tesla</p>

<p class="x-unstyled">Whatever its exact domain syntax ultimately means, the system should be able to preserve the original bytes while also exposing structured objects that ordinary code can retrieve:</p>

<p class="x-unstyled">value<br>
unit<br>
quantity type<br>
associated identifier<br>
measurement conditions<br>
source<br>
time<br>
location<br>
uncertainty<br>
instrument<br>
relationships</p>

<p class="x-unstyled">A C program, SQL-like query engine, JavaScript application, spreadsheet, scientific package, or AI should all be able to access those same objects.</p>

<p class="x-unstyled">Global open indexes</p>

<p class="x-unstyled">Your use of <strong>indexes</strong> rather than one enormous universal database is particularly important.</p>

<p class="x-unstyled">There does not have to be one owner of all knowledge.</p>

<p class="x-unstyled">There can instead be globally interoperable indexes:</p>

<p class="x-unstyled">Thing index<br>
Identifier index<br>
Occurrence index<br>
Representation index<br>
Relationship index<br>
Measurement index<br>
Place index<br>
Time index<br>
Source/provenance index<br>
Schema/type index</p>

<p class="x-unstyled">And domain communities can maintain specialized indexes that connect through the universal identifiers.</p>

<p class="x-unstyled">So a chemical database does not have to become an astronomy database. Both merely need compatible ways of saying:</p>

<p class="x-unstyled"><strong>this record refers to this thing.</strong></p>

<p class="x-unstyled">A new thing does not require redesigning the universe</p>

<p class="x-unstyled">This may be one of the strongest consequences of your approach.</p>

<p class="x-unstyled">Suppose tomorrow someone invents a completely new class of sensor producing an unfamiliar multidimensional measurement.</p>

<p class="x-unstyled">You do not need to modify a global list of allowable entity types first.</p>

<p class="x-unstyled">You create:</p>

<p class="x-unstyled">T900001 = new measurement type</p>

<p class="x-unstyled">Then encode its definition, units, dimensions, fields, relationships, examples, software, creators, standards, and mappings as additional referable things.</p>

<p class="x-unstyled">The <strong>type system is itself extensible data</strong>.</p>

<p class="x-unstyled">That means:</p>

<p class="x-unstyled"><strong>Things can describe new kinds of things.</strong></p>

<p class="x-unstyled">That is much closer to what an Internet-scale knowledge architecture requires.</p>

<p class="x-unstyled">And it avoids a recurring failure of standards work: committees trying to anticipate every future category before permitting anyone to encode information.</p>

<p class="x-unstyled">It also changes tokenization</p>

<p class="x-unstyled">Eventually I would not call the result merely a tokenizer.</p>

<p class="x-unstyled">A text might begin as:</p>

<p class="x-unstyled">The dielectric constant of the sample was 4.37 at 10 GHz.</p>

<p class="x-unstyled">The lowest layer still preserves characters and ordinary tokens.</p>

<p class="x-unstyled">But another layer might produce:</p>

<p class="x-unstyled">[T:dielectric_constant] of [T:sample_instance_731] was [M:4.37] at [M:10 GHz].</p>

<p class="x-unstyled">Those codes are not replacements for the original text. They are <strong>parallel references into the global object system</strong>.</p>

<p class="x-unstyled">And then another source might say: &quot;relative permittivity&quot; and resolve it to the same property concept while preserving that different expression.</p>

<p class="x-unstyled">Thus: <strong>string equality ≠ identity </strong>and <strong>string difference ≠ different identity.</strong></p>

<p class="x-unstyled">That principle applies across essentially all written knowledge.</p>

<p class="x-unstyled">The larger objective, then, is not really <strong>“tokenize all written knowledge.”</strong></p>

<p class="x-unstyled">It becomes:</p>

<blockquote><p><strong>Preserve every representation, identify every referable thing that can be identified, record every occurrence and relationship with provenance, and make the resulting structures openly addressable and computable.</strong></p></blockquote>

<p class="x-unstyled">LLMs could be extremely valuable in building that system—especially for the difficult 1%, 5%, or 20% of references that deterministic parsers cannot resolve—but they would no longer have to <em>be</em> the knowledge system.</p>

<p class="x-unstyled">They would be participants in it.</p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT:  </strong>In an ideal world, groups already working on names of cities would cooperate to make something that identified city names. There are many authority lists, databases - but all are incomplete.  This, for the Internet, for all knowledge, is intended to allow many groups to cooperate, but none to dominate or restrict. It is not a clean rule. It is not something people will like or cooperate with if they have been benefiting from &quot;owning&quot; something.  Or charging fees to access what they have gathered. Even if the stated mission is &quot;to serve all&quot; or &quot;for the good of all&quot;.</p>

<p class="x-unstyled"><strong>OpenAI GPT wrote:</strong></p>

<p class="x-unstyled">Yes. The governance problem is at least as important as the technical one.</p>

<p class="x-unstyled">For something like city names, the wrong goal would be to create a new “master city database” and declare it authoritative. That would simply reproduce the same ownership problem at a larger scale.</p>

<p class="x-unstyled">A better model is a <strong>federation of independently maintained assertions about referable things</strong>.</p>

<p class="x-unstyled">For a city, the system could preserve:</p>

<ul>
  <li>names in different languages and scripts</li>
  <li>historical names</li>
  <li>alternate spellings</li>
  <li>local names and externally used names</li>
  <li>administrative status</li>
  <li>geographic extent</li>
  <li>coordinates and uncertainty</li>
  <li>population estimates by date and source</li>
  <li>identifiers assigned by many existing organizations</li>
  <li>relationships to provinces, countries, metropolitan areas, postal systems, transport systems, and historical jurisdictions</li>
  <li>provenance for every assertion</li>
</ul>

<p class="x-unstyled">Then the important object is not:</p>

<p class="x-unstyled">The Internet Foundation says this is the correct record for Paris.</p>

<p class="x-unstyled">It is closer to:</p>

<p class="x-unstyled">Thing T... is believed to correspond to this real-world city.</p>

<p class="x-unstyled">and then:</p>

<p class="x-unstyled">Source A calls it ...<br>
Source B assigns identifier ...<br>
Source C gives these coordinates ...<br>
Source D says its boundary was ... on this date.</p>

<p class="x-unstyled">No source has to surrender its own database or internal identifier.</p>

<p class="x-unstyled">The global system provides the <strong>crosswalk</strong>.</p>

<p class="x-unstyled">That changes cooperation substantially. A participant does not have to say:</p>

<blockquote><p>“Use our ontology.”</p></blockquote>

<p class="x-unstyled">It can say:</p>

<blockquote><p>“Here are the things we know about, here are our identifiers and assertions, and here are the mappings we believe connect them to other people&#x27;s things.”</p></blockquote>

<p class="x-unstyled">Those mappings can themselves carry provenance, dates, confidence, disagreement, and revision history.</p>

<p class="x-unstyled">The architecture therefore has to tolerate disagreement deliberately. There should not necessarily be one canonical answer for:</p>

<p class="x-unstyled">What is this city called?</p>

<p class="x-unstyled">There may instead be a set of supported assertions about the same thing.</p>

<p class="x-unstyled">That is very different from the usual database instinct of resolving everything into one preferred value.</p>

<p class="x-unstyled">It also addresses the institutional problem you describe. Organizations often accumulate information under an ostensibly public mission but gradually treat the <strong>organization&#x27;s copy, classification system, interface, or identifier scheme as the valuable asset</strong>. Funding, prestige, subscriptions, licensing, API access, and institutional survival can all become attached to keeping that position.</p>

<p class="x-unstyled">A global open system cannot depend on persuading every such organization to relinquish it.</p>

<p class="x-unstyled">It needs to make cooperation beneficial <strong>without making cooperation necessary for the rest of the world to proceed</strong>.</p>

<p class="x-unstyled">That suggests some fairly strong architectural principles:</p>

<p class="x-unstyled"><strong>Anyone may create identifiers.</strong><br>
There is no exclusive right to mint the identifier for a kind of thing.</p>

<p class="x-unstyled"><strong>Anyone may publish mappings.</strong><br>
If two identifiers seem to refer to the same city, anyone can assert that correspondence.</p>

<p class="x-unstyled"><strong>No mapping is silently treated as absolute truth.</strong><br>
Who asserted it and on what evidence remain visible.</p>

<p class="x-unstyled"><strong>Raw sources remain independent.</strong><br>
The global index points into them rather than claiming ownership of everything indexed.</p>

<p class="x-unstyled"><strong>Open replicas are encouraged.</strong><br>
The index itself should not depend on one organization&#x27;s continued existence.</p>

<p class="x-unstyled"><strong>Historical states remain addressable.</strong><br>
Corrections do not erase what an earlier source actually said.</p>

<p class="x-unstyled"><strong>Competing classifications can coexist.</strong><br>
A settlement may simultaneously participate in several administrative, geographic, statistical, historical, and cultural classifications.</p>

<p class="x-unstyled"><strong>Access to the basic identity graph should not be a tollbooth.</strong></p>

<p class="x-unstyled">That last point is fundamental.</p>

<p class="x-unstyled">There can still be commercial activity. Someone can charge for excellent surveying, validation, specialized analysis, high-frequency updates, data cleaning, hosting, consulting, visualization, or guarantees of service.</p>

<p class="x-unstyled">But they should not need exclusive control over:</p>

<p class="x-unstyled"><strong>“What thing are we talking about?”</strong></p>

<p class="x-unstyled">as the basis of the business.</p>

<p class="x-unstyled">In effect, the common layer becomes analogous to language itself. Nobody should own the fact that two groups are talking about the same city.</p>

<p class="x-unstyled">And there is another consequence I think matters for your broader Internet work: <strong>authority becomes evidence rather than privilege</strong>.</p>

<p class="x-unstyled">Instead of: &quot;Organization X is authoritative, therefore accept value Y.&quot; you can have:</p>

<p class="x-unstyled">Organization X asserts Y.<br>
Organization Z asserts Y2.<br>
Satellite-derived source Q implies Y3.<br>
Municipal record M supports Y.</p>

<p class="x-unstyled">Programs and humans can then decide what evidentiary policy they want.</p>

<p class="x-unstyled">One application may trust municipal boundaries. Another may need postal boundaries. A historical researcher may need the 1910 boundary. An emergency-management system may care about operational service regions instead.</p>

<p class="x-unstyled">The underlying referable thing can remain connected to all of them.</p>

<p class="x-unstyled">So the deepest rule may be:</p>

<blockquote><p><strong>The global system should coordinate identity without centralizing authority.</strong></p></blockquote>

<p class="x-unstyled">That is not politically clean, as you say. It deliberately leaves room for overlapping claims, competing definitions, commercial providers, governments, universities, volunteers, companies, AIs, and individual researchers.</p>

<p class="x-unstyled">But the shared infrastructure makes their work <strong>interoperable without making any one of them sovereign over everyone else&#x27;s knowledge</strong>.</p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT:  </strong>A distributed system that one could send something and &quot;codify this&quot;.  The big AI centers could process what would seem to be small things (classification and identification&quot;. But I see that much of the world&#x27;s research has much &quot;what is this&quot;, &quot;how do we work with this&quot;, &quot;are these the same&quot; and other such. Ultimately this ties back to &quot;what does this mean&quot;?</p>

<p class="x-unstyled">That is why I first asked about bible verses, because I know those have been translated, annotated and discussed in many languages. And if the bible were encoded it would conceivably encourage people who are already working with many languages, meanings and nuances.</p>

<p class="x-unstyled">This encoding of things helps with TTS particularly, and text to speech, from any language text to in any language speech. Because timing, referents, emphasis and intent are to help entities relate in the text. And how the reader or writer relates to the entities in the text.</p>

<p class="x-unstyled"><strong>OpenAI GPT wrote:  </strong></p>

<p class="x-unstyled">Yes. The Bible is actually a very good proving ground for this idea—not because it is uniquely simple, but because it is unusually <strong>cross-linked across languages, centuries, interpretations, translations, annotations, names, places, events, quotations, pronouns, metaphors, and disputed meanings</strong>.</p>

<p class="x-unstyled">A distributed “<strong>codify this</strong>” service could take any passage and progressively turn it into a structured, traceable representation:</p>

<p class="x-unstyled">source text<br>
→ exact spans<br>
→ candidate referable things<br>
→ identifiers<br>
→ relations<br>
→ coreference<br>
→ time/place<br>
→ speaker/writer<br>
→ intent / stance / emphasis<br>
→ alternative interpretations<br>
→ cross-language equivalents<br>
→ provenance</p>

<p class="x-unstyled">For a Bible passage, that would allow several layers to coexist rather than forcing one interpretation. One group could identify people and places; another could resolve pronouns; another could map Greek or Hebrew terms; another could annotate rhetorical structure; another could add pronunciation and prosody; another could record doctrinally different interpretations. None would have to erase the others.</p>

<p class="x-unstyled">That is exactly the kind of distributed cooperation you have been describing.</p>

<p class="x-unstyled">The deceptively “small” questions become central:</p>

<p class="x-unstyled"><strong>What is this?</strong><br>
<strong>Does this phrase refer to that thing?</strong><br>
<strong>Are these two names the same person?</strong><br>
<strong>Does this pronoun refer to one individual or a group?</strong><br>
<strong>Is this place the same historical place as that modern place?</strong><br>
<strong>Does this translated phrase preserve the same relation?</strong><br>
<strong>Is this literal, metaphorical, quoted, hypothetical, or asserted?</strong></p>

<p class="x-unstyled">Much scientific and scholarly work really does reduce to resolving those questions carefully.</p>

<p class="x-unstyled">And your connection to speech is important. Ordinary TTS generally receives something close to a string plus punctuation. But a good reader is using substantially more structure.</p>

<p class="x-unstyled">Consider: &quot;John told Peter that his brother had arrived.&quot;</p>

<p class="x-unstyled">Pronouncing this naturally may depend on knowing—or at least considering—whose brother is meant, what information is new, which person is being contrasted, and what the surrounding discourse is doing.</p>

<p class="x-unstyled">A richer encoding could provide something like:</p>

<p class="x-unstyled">speaker = narrator<br>
John = E17<br>
Peter = E24<br>
his = {E17? E24?}<br>
brother = E51<br>
arrived = event E73<br>
information_status(E73) = new</p>

<p class="x-unstyled">Then a speech system can make explicit choices about phrasing, pauses, stress, pitch movement, and timing instead of deriving everything from punctuation.</p>

<p class="x-unstyled">The same applies across languages because translation is not fundamentally:</p>

<p class="x-unstyled">string A → string B</p>

<p class="x-unstyled">It is more accurately:</p>

<p class="x-unstyled">representation A → referable things/relations/intent → representation B</p>

<p class="x-unstyled">That intermediate layer could support:</p>

<p class="x-unstyled"><strong>Chinese text → Swahili speech</strong><br>
<strong>Arabic text → Japanese speech</strong><br>
<strong>Greek manuscript → English speech</strong><br>
<strong>technical specification → spoken explanation</strong></p>

<p class="x-unstyled">without requiring every pair of languages to reconstruct the semantics independently.</p>

<p class="x-unstyled">It also helps pronunciation. If the string has already been identified as:</p>

<p class="x-unstyled">( Paris, France ) rather than ( Paris, Texas ).</p>

<p class="x-unstyled">or as: ( lead = chemical element) rather than ( lead = verb )</p>

<p class="x-unstyled">then the speech system receives much stronger information.</p>

<p class="x-unstyled">The same architecture helps emphasis:</p>

<p class="x-unstyled">NOT E17, but E24</p>

<p class="x-unstyled">is more useful than merely noticing the word “but.”</p>

<p class="x-unstyled">And it helps multilingual names because the referable thing stays stable while its spoken and written representations vary:</p>

<p class="x-unstyled">Thing E39217<br>
→ English name<br>
→ Arabic name<br>
→ Mandarin name<br>
→ historical name<br>
→ IPA pronunciation<br>
→ local pronunciation<br>
→ preferred pronunciation by speaker/community</p>

<p class="x-unstyled">So I think your Bible idea has two distinct advantages.</p>

<p class="x-unstyled">First, it gives a <strong>bounded but extremely difficult corpus</strong> on which to develop the machinery.</p>

<p class="x-unstyled">Second, it connects immediately to communities that have already spent centuries doing precisely the work the system needs: translation, concordances, textual comparison, lexical analysis, annotation, naming, geography, chronology, pronunciation, and interpretation.</p>

<p class="x-unstyled">You could therefore start with something much smaller than “encode all knowledge” while preserving exactly the same architecture.</p>

<p class="x-unstyled">A useful initial target might be:</p>

<p class="x-unstyled"><strong>Take one public-domain Bible translation, encode every referable expression and occurrence, preserve uncertainty, and then link corresponding referents across two or three other translations/languages.</strong></p>

<p class="x-unstyled">Once that works, the underlying machinery is no longer Bible-specific. It is already the beginning of the generalized <strong>codify-this infrastructure</strong> for the Internet.</p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT: </strong>My intention is that all things old would be encoded. And all new things would be encoded as they are added to the whole.  New cities can be added, new products, new people, new colors, new anything. So things are not named, though that can be included, but they are indexed and identified.</p>

<p class="x-unstyled"><strong>OpenAI GPT wrote:</strong></p>

<p class="x-unstyled">Yes. The distinction is important: <strong>a name is only one possible representation of a thing; identity must not depend on naming.</strong></p>

<p class="x-unstyled">The core object should therefore be something like a <strong>globally unique thing identifier</strong>. A city, person, color, product, chemical, event, measurement, document, organization, component, species, equation, or newly invented object type gets an identity first. Names, descriptions, codes, translations, images, coordinates, properties, and relationships are then attached to that identity.</p>

<p class="x-unstyled">So the structure is closer to:</p>

<p class="x-unstyled">Thing ID → representations + properties + relations + provenance + history</p>

<p class="x-unstyled">rather than:</p>

<p class="x-unstyled">name → thing</p>

<p class="x-unstyled">For example, a newly created city might immediately receive an identifier such as:</p>

<p class="x-unstyled">T-...</p>

<p class="x-unstyled">Then later it can accumulate many representations:</p>

<ul>
  <li>local official name</li>
  <li>names in other languages</li>
  <li>geographic boundary</li>
  <li>coordinates</li>
  <li>founding date</li>
  <li>administrative classifications</li>
  <li>postal codes</li>
  <li>photographs</li>
  <li>maps</li>
  <li>population records</li>
  <li>historical predecessor settlements</li>
  <li>database IDs from governments or commercial systems</li>
  <li>references in documents and news articles</li>
</ul>

<p class="x-unstyled">None of those creates the identity. They <strong>refer to</strong> the identity.</p>

<p class="x-unstyled">The same is true for a product. A manufacturer can introduce a product that has no widely recognized name yet. It can still be indexed immediately. Later it may acquire a model name, SKU, UPC, part numbers, revisions, variants, photographs, specifications, owners, transactions, failures, repairs, and replacement products.</p>

<p class="x-unstyled">And a new color need not first be accepted into some official vocabulary. Someone can define a color object by measured spectral properties or another reproducible specification, assign it an identifier, and then attach names afterward.</p>

<p class="x-unstyled">This suggests several strong requirements for the system:</p>

<ul>
  <li><strong>Identity must be independent of language.</strong></li>
  <li><strong>Identity must be independent of current names.</strong></li>
  <li><strong>Identifiers must remain stable when names or descriptions change.</strong></li>
  <li><strong>New things must be creatable without waiting for a central taxonomy committee.</strong></li>
  <li><strong>Old things can be added retrospectively.</strong></li>
  <li><strong>Multiple parties can assert that two identifiers represent the same thing, without silently merging them.</strong></li>
  <li><strong>Splitting must also be possible</strong> when what was thought to be one thing later proves to be several things.</li>
  <li><strong>Every assertion should carry provenance.</strong></li>
  <li><strong>The history of the thing and of its descriptions should remain accessible.</strong></li>
</ul>

<p class="x-unstyled">That last point matters greatly. Identity systems often assume that classification is final. In reality, knowledge changes.</p>

<p class="x-unstyled">A historical record might initially produce: ( T39284 = unknown settlement)</p>

<p class="x-unstyled">Later archaeology may show: ( T39284 same-as ancient settlement T8172 )</p>

<p class="x-unstyled">or perhaps: ( T39284 actually represents two successive settlements )</p>

<p class="x-unstyled">The system should be able to record that evolution without destroying the earlier evidence.</p>

<p class="x-unstyled">The same architecture works for things that exist only briefly. A lightning discharge, a particular blood sample, a shipment, a machine state at 13:02:17, an image region, or one utterance can all receive identifiers even though they are temporary.</p>

<p class="x-unstyled">And I think this gives a cleaner formulation of the global objective:</p>

<p class="x-unstyled"><strong>Everything that can meaningfully be referred to can be assigned an identity, and every representation or statement referring to it can be indexed against that identity.</strong></p>

<p class="x-unstyled">Then the Internet stops being merely an enormous collection of files and strings. It begins to become a distributed index of <strong>things, references to things, and relationships among things</strong>.</p>

<p class="x-unstyled">Names remain useful—but they become metadata rather than the foundation.</p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT:  </strong>A video can be entered as a reference identifier, or it can be added to an archive and a universal identifier assigned. It can be parsed and classified, provenance recorded, and any issues or ambiguities noted and referred to AI nodes for work. Or to global research and interest networks according to some systems of preferences, interests, association, choices.</p>

<p class="x-unstyled"><strong>OpenAI GPT wrote:</strong></p>

<p class="x-unstyled">Yes. A video is a good example because it shows that the system should distinguish the <strong>thing</strong>, its <strong>representations</strong>, and the <strong>knowledge extracted from it</strong>.</p>

<p class="x-unstyled">A video could enter the system in at least two ways: as an external reference to something that remains elsewhere, or as an archived object whose bytes are preserved and assigned a persistent identifier. Those two cases should still be linkable if they are later determined to refer to the same underlying work or recording.</p>

<p class="x-unstyled">For a preserved video, I would separate several identifiers:</p>

<ul>
  <li>a persistent identifier for the conceptual video or recording;</li>
  <li>a content identifier/hash for the exact byte sequence;</li>
  <li>identifiers for versions, encodings, resolutions, subtitles, audio tracks, thumbnails, and derivatives;</li>
  <li>identifiers for time intervals, frames, regions, speakers, objects, events, sounds, text appearing onscreen, and other referable parts.</li>
</ul>

<p class="x-unstyled">That means a researcher could refer not merely to “this video,” but to something like:</p>

<p class="x-unstyled">video V10384<br>
time interval 812.400–817.950 seconds<br>
person E7294<br>
spoken utterance U1832<br>
object E9931<br>
claim C5581</p>

<p class="x-unstyled">without copying or ambiguously describing the material.</p>

<p class="x-unstyled">The processing pipeline could then be roughly:</p>

<p class="x-unstyled"><strong>ingest/reference → identify → preserve → parse → classify → link → evaluate → route unresolved work</strong></p>

<p class="x-unstyled">The parsing stage might extract video frames, speech, music, environmental sounds, visible text, faces or other people, objects, locations, movements, diagrams, measurements, timestamps, subtitles, language changes, scene boundaries, and relationships among all of those.</p>

<p class="x-unstyled">But extracted information should not silently become fact. It should be recorded as an assertion:</p>

<p class="x-unstyled">AI node A17 asserts that segment S381 contains person E92<br>
confidence = 0.81<br>
model/version = ...<br>
processing date = ...</p>

<p class="x-unstyled">Another AI, a human, or a specialist group could disagree.</p>

<p class="x-unstyled">That makes <strong>ambiguity and unresolved work part of the knowledge system itself</strong>.</p>

<p class="x-unstyled">For example:</p>

<p class="x-unstyled">Issue I92731<br>
source = video V10384<br>
segment = 812.4–817.95 s<br>
question = &quot;Which bridge is visible?&quot;<br>
candidates = E1827, E7742<br>
evidence = ...<br>
status = unresolved</p>

<p class="x-unstyled">That issue could then be routed to suitable participants.</p>

<p class="x-unstyled">And I think your idea of <strong>global research and interest networks</strong> is particularly important. Instead of having one central AI attempt everything, unresolved objects could be distributed according to capability and interest.</p>

<p class="x-unstyled">A geography network might receive unidentified places.</p>

<p class="x-unstyled">A language network might receive uncertain speech.</p>

<p class="x-unstyled">A bird-identification network might receive an unknown call.</p>

<p class="x-unstyled">A mechanical-engineering network might receive an unidentified component.</p>

<p class="x-unstyled">A historical network might receive an old photograph or film.</p>

<p class="x-unstyled">An AI specializing in coordinate extraction might receive geographic strings.</p>

<p class="x-unstyled">A person who has explicitly expressed an interest in bridges in Croatia might receive a particularly difficult bridge-identification case.</p>

<p class="x-unstyled">The routing itself could use indexed information:</p>

<p class="x-unstyled">problem type<br>
domain<br>
languages<br>
location<br>
period<br>
required expertise<br>
confidence required<br>
privacy/access rules<br>
urgency<br>
participant interests<br>
past successful resolutions</p>

<p class="x-unstyled">So instead of today&#x27;s arrangement—</p>

<p class="x-unstyled"><strong>upload something to one company and ask its model what it means</strong></p>

<p class="x-unstyled">—you would have something much more distributed:</p>

<p class="x-unstyled"><strong>submit a thing to the global knowledge system; deterministic software, specialized AIs, archives, databases, interested humans, and research communities progressively add knowledge about it.</strong></p>

<p class="x-unstyled">And everything they add remains attributable.</p>

<p class="x-unstyled">That produces something quite different from conventional crowdsourcing as well. People would not merely be filling fields in somebody else&#x27;s proprietary database. Their classifications, identifications, corrections, mappings, and evidence could become reusable global knowledge objects.</p>

<p class="x-unstyled">The same mechanism works for essentially anything:</p>

<p class="x-unstyled">a video<br>
a photograph<br>
a book<br>
a molecule<br>
a machine part<br>
a city<br>
an insect<br>
a sound<br>
a measurement series<br>
a satellite observation<br>
a historical document<br>
a new manufactured product<br>
a newly discovered astronomical object</p>

<p class="x-unstyled">Each enters as a <strong>referable thing</strong>, acquires representations and observations, accumulates assertions and relationships, and exposes unresolved questions for further work.</p>

<p class="x-unstyled">The unresolved-question mechanism may actually be one of the most powerful parts of the whole architecture: the system would not merely contain what humanity knows. It could also maintain a continuously updated, machine-readable index of <strong>what humanity and its AIs do not yet know about the things already encountered</strong>.</p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT:  </strong>See it as a complete network of all knowledge, every object in open lossless format. Or open identified format where the pipelines is known and shared. And many things &quot;still not completed, but accessible at least as well as they are now through the internet.&quot;</p>

<p class="x-unstyled">The Internet itself as html, javascript, css tools, data, services, files, structures, owners, protocols, connections, places, components. - can be encoded and all dependencies resolved. Archiving is much more straightforward if there is a complete unique indexing system.  Not &quot;dump strings and files on the Internet&quot; as our global &quot;publish on the Internet standard&quot;.</p>

<p class="x-unstyled"><strong>OpenAI GPT wrote:</strong></p>

<p class="x-unstyled">Yes. In that framing, the Internet stops being primarily a publication medium for files and becomes a <strong>globally indexed knowledge fabric</strong>.</p>

<p class="x-unstyled">The key change is from:</p>

<p class="x-unstyled">publish bytes at a URL</p>

<p class="x-unstyled">to something closer to:</p>

<p class="x-unstyled">publish identifiable things + representations + dependencies + provenance + transformation history</p>

<p class="x-unstyled">A webpage would no longer be treated merely as one HTML file plus whatever happens to load when a browser executes it. It could be encoded as a structured object with explicit references to:</p>

<ul>
  <li>HTML source</li>
  <li>CSS</li>
  <li>JavaScript</li>
  <li>images</li>
  <li>fonts</li>
  <li>data files</li>
  <li>APIs</li>
  <li>embedded media</li>
  <li>libraries and versions</li>
  <li>certificates</li>
  <li>domains</li>
  <li>servers</li>
  <li>organizations</li>
  <li>authors or maintainers</li>
  <li>protocols</li>
  <li>external dependencies</li>
  <li>generated content</li>
  <li>execution environment</li>
  <li>timestamps</li>
  <li>licenses</li>
  <li>provenance</li>
  <li>known missing dependencies</li>
  <li>archived copies</li>
</ul>

<p class="x-unstyled">Each of those is itself independently identifiable.</p>

<p class="x-unstyled">Then archiving becomes much less ambiguous because the archive system can ask:</p>

<p class="x-unstyled"><strong>What does this object depend on? Which of those dependencies are already preserved? Which are external? Which are dynamic? Which versions were actually used? Which cannot yet be recovered?</strong></p>

<p class="x-unstyled">That is very different from today&#x27;s common archival model of attempting to capture enough files that the page might work later.</p>

<p class="x-unstyled">A complete encoding also allows <strong>losslessness at different levels</strong>. The exact original bytes can remain preserved, while a parsed representation is attached alongside them. If conversion occurs, the transformation itself becomes identifiable:</p>

<p class="x-unstyled">original object<br>
→ pipeline P173, version 4<br>
→ normalized object<br>
→ derived representation</p>

<p class="x-unstyled">The pipeline should itself be open and inspectable where possible. Then someone can reproduce the conversion instead of merely trusting the resulting file.</p>

<p class="x-unstyled">And where lossless open conversion is not yet possible, the system does not need to reject the material. It can record:</p>

<p class="x-unstyled">Object exists<br>
Original representation = proprietary format X<br>
Accessible here<br>
Decoder known/not known<br>
Open conversion incomplete<br>
Issue I738... remains unresolved</p>

<p class="x-unstyled">That matches your point about <strong>“still not completed, but accessible at least as well as it is now.”</strong></p>

<p class="x-unstyled">Completeness should not be a prerequisite for participation.</p>

<p class="x-unstyled">The dependency graph becomes enormously valuable</p>

<p class="x-unstyled">Consider a JavaScript library.</p>

<p class="x-unstyled">Today there might be:</p>

<p class="x-unstyled">library.js</p>

<p class="x-unstyled">But globally indexed, it could resolve to:</p>

<p class="x-unstyled">Software object S37<br>
version S37.V12<br>
source repository R8<br>
package P91<br>
license L4<br>
author entities ...<br>
dependencies S48.V3, S294.V17<br>
build system B14<br>
documentation D82<br>
known vulnerabilities ...<br>
applications depending on it ...</p>

<p class="x-unstyled">Now when something disappears, changes ownership, becomes malicious, or stops working, the rest of the graph tells us what is affected.</p>

<p class="x-unstyled">The same idea applies outside software.</p>

<p class="x-unstyled">A scientific paper depends upon:</p>

<p class="x-unstyled">datasets<br>
instruments<br>
calibrations<br>
software<br>
equations<br>
previous papers<br>
materials<br>
people<br>
institutions<br>
funding<br>
locations<br>
standards</p>

<p class="x-unstyled">A manufactured object depends upon:</p>

<p class="x-unstyled">materials<br>
parts<br>
suppliers<br>
drawings<br>
processes<br>
standards<br>
measurements<br>
software<br>
machines<br>
people</p>

<p class="x-unstyled">An historical claim depends upon:</p>

<p class="x-unstyled">documents<br>
translations<br>
people<br>
places<br>
dates<br>
earlier assertions</p>

<p class="x-unstyled">The same underlying indexing architecture can represent all three.</p>

<p class="x-unstyled">URLs then become references, not identities</p>

<p class="x-unstyled">This is another important change.</p>

<p class="x-unstyled">A URL answers something like:</p>

<p class="x-unstyled"><strong>“Where might I obtain a representation?”</strong></p>

<p class="x-unstyled">It is poor as a permanent answer to:</p>

<p class="x-unstyled"><strong>“What thing is this?”</strong></p>

<p class="x-unstyled">Locations change. Domains disappear. Organizations reorganize. Query strings vary. CDN copies multiply.</p>

<p class="x-unstyled">So an object might have:</p>

<p class="x-unstyled">Global thing identifier<br>
content hashes<br>
current locations<br>
historical locations<br>
archives<br>
representations<br>
mirrors</p>

<p class="x-unstyled">A URL becomes one property among several rather than the object&#x27;s fundamental identity.</p>

<p class="x-unstyled">Publishing itself could change</p>

<p class="x-unstyled">Instead of a website effectively saying:</p>

<blockquote><p>Here are some files. Interpret them if you can.</p></blockquote>

<p class="x-unstyled">it could publish a manifest saying:</p>

<blockquote><p>These are the objects I am publishing.<br>
These are their identifiers.<br>
These are their representations.<br>
These objects depend upon these other objects.<br>
These assertions were produced by these sources.<br>
These are the transformations used.<br>
These are the things still unresolved.</p></blockquote>

<p class="x-unstyled">Ordinary HTML could continue working. Nothing requires replacing today&#x27;s Internet abruptly.</p>

<p class="x-unstyled">The additional encoding could accumulate alongside it.</p>

<p class="x-unstyled">That is important because a global system needs to absorb old material as well as new material.</p>

<p class="x-unstyled">Ultimately even the Internet becomes part of its own knowledge graph</p>

<p class="x-unstyled">That recursive property is powerful.</p>

<p class="x-unstyled">The system can encode: protocol, router, domain, IP allocation, website. organization, server, software, certificate, fiber route, data center, document, API, dataset, archive, standard -- and the relationships among them.</p>

<p class="x-unstyled">So eventually the Internet can increasingly describe <strong>its own structure and dependencies in machine-readable form</strong>.</p>

<p class="x-unstyled">That would make preservation, migration, validation, security analysis, compatibility analysis, discovery, research and reconstruction substantially easier.</p>

<p class="x-unstyled">The underlying principle I see in what you are describing is:</p>

<blockquote><p><strong>Publication should mean adding identifiable, traceable knowledge to a shared structure—not merely placing uninterpreted bytes somewhere reachable by a network.</strong></p></blockquote>

<p class="x-unstyled">Files and strings remain indispensable representations. But they cease to be the endpoint.</p>

<p class="x-unstyled">The endpoint is an openly resolvable network of <strong>things, representations, relationships, transformations, dependencies and provenance</strong>, including explicit records for everything that has not yet been resolved.</p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT:  </strong>I would go further. And make all sites such that they are &quot;made from data&quot; and all use &quot;global open display&quot;. Move the rendering to the screen to the edge and make CSS display only, not a core of the storage format.  The meaning is stored, then there is a wider range of tools for interacting and displaying, exploring, editing and sharing the knowledge.  I would have to talk through a few hundred examples to show the kinds of things. </p>

<p class="x-unstyled">For instance, all mathematics would be &quot;real mathematics objects&quot; not fonts and images, text and strings and renderers.</p>

<p class="x-unstyled"><strong>OpenAI GPT wrote:  </strong></p>

<p class="x-unstyled">Yes. That is substantially beyond “semantic HTML.” It is closer to replacing the document-centric Internet with an <strong>object-centric Internet</strong>, where pages are temporary views of persistent knowledge.</p>

<p class="x-unstyled">The underlying principle would be:</p>

<p class="x-unstyled"><strong>Store meaning and structure first. Render later, at the edge.</strong></p>

<p class="x-unstyled">HTML, CSS, JavaScript, PDF, SVG, PNG, LaTeX, EPUB, and similar formats then become presentation or interchange mechanisms rather than the primary containers of knowledge.</p>

<p class="x-unstyled">A site might fundamentally contain objects such as:</p>

<p class="x-unstyled">person<br>
organization<br>
place<br>
measurement<br>
equation<br>
claim<br>
table<br>
image<br>
dataset<br>
procedure<br>
product<br>
transaction<br>
event<br>
relationship</p>

<p class="x-unstyled">plus their identifiers, provenance, permissions, dependencies, and relationships.</p>

<p class="x-unstyled">The browser—or some successor to the browser—would ask for those objects and decide how to present them. CSS could remain important, but primarily as <strong>display policy</strong>:</p>

<p class="x-unstyled">this object should appear as a table<br>
this relation should appear as a graph<br>
this quantity should show six significant digits<br>
this mathematical object should render conventionally</p>

<p class="x-unstyled">The same underlying knowledge could instead be displayed as speech, large print, animation, interactive diagrams, another human language, a spreadsheet-like view, a scientific plotting interface, or an AI exploration interface without scraping meaning back out of rendered pages.</p>

<h3 class="x-header-two">Mathematics is an especially clear example</h3>

<p class="x-unstyled">Today we routinely reduce an actual mathematical object to:</p>

<p class="x-unstyled">&quot;x^2 + y^2 = r^2&quot;</p>

<p class="x-unstyled">or LaTeX:</p>

<p class="x-unstyled">\[x^2+y^2=r^2\]</p>

<p class="x-unstyled">or MathML, SVG, PNG, PDF drawing commands, font glyphs, or pixels.</p>

<p class="x-unstyled">Those are <strong>representations of mathematics</strong>.</p>

<p class="x-unstyled">They are not the mathematical object itself.</p>

<p class="x-unstyled">The stored object could instead express something like:</p>

<p class="x-unstyled">Equation E371</p>

<ul>
  <li>relation: equality</li>
  <li>left operand: addition<br>
operand: power(variable x, integer 2)<br>
operand: power(variable y, integer 2)</li>
  <li>right operand: power(variable r, integer 2)</li>
</ul>

<p class="x-unstyled">But even that is only the structural layer. The variables themselves need identities and context:</p>

<p class="x-unstyled">x → quantity X17<br>
y → quantity X18<br>
r → radius R4</p>

<p class="x-unstyled">and perhaps:</p>

<p class="x-unstyled">domain(x) = real numbers<br>
domain(y) = real numbers<br>
constraint(r &gt;= 0)<br>
units(x) = meters<br>
units(y) = meters<br>
units(r) = meters</p>

<p class="x-unstyled">Now software can actually <strong>use</strong> the equation.</p>

<p class="x-unstyled">A renderer can display it as conventional mathematics.</p>

<p class="x-unstyled">A symbolic algebra program can manipulate it.</p>

<p class="x-unstyled">A dimensional-analysis program can check it.</p>

<p class="x-unstyled">A plotting program can draw it.</p>

<p class="x-unstyled">A speech system can say it naturally.</p>

<p class="x-unstyled">A teaching system can expand it.</p>

<p class="x-unstyled">A proof system can reference it.</p>

<p class="x-unstyled">A search system can find mathematically equivalent expressions.</p>

<p class="x-unstyled">An AI can reason about the structure without first having to reverse-engineer it from a string.</p>

<p class="x-unstyled">And a different culture or mathematical notation system can render the same underlying object differently.</p>

<p class="x-unstyled">That is radically different from merely improving mathematical fonts on webpages.</p>

<p class="x-unstyled">Expressions should also have identity</p>

<p class="x-unstyled">Suppose these occur in different sources:</p>

<p class="x-unstyled">a² + b² = c²</p>

<p class="x-unstyled">c² = a² + b²</p>

<p class="x-unstyled">a*a + b*b - c*c = 0</p>

<p class="x-unstyled">They are different expressions and therefore deserve different representation identities, but under suitable assumptions they may represent equivalent mathematical relations.</p>

<p class="x-unstyled">The system could record:</p>

<p class="x-unstyled">Expression M17<br>
Expression M92<br>
Expression M301</p>

<p class="x-unstyled">and then assertions:</p>

<p class="x-unstyled">M17 mathematically-equivalent-to M92<br>
M17 algebraically-transformable-to M301</p>

<p class="x-unstyled">with the transformation itself identified.</p>

<p class="x-unstyled">That allows the Internet to store not just equations, but <strong>mathematical operations on equations</strong>.</p>

<p class="x-unstyled">For example:</p>

<p class="x-unstyled">M17<br>
→ [subtract c² from both sides]<br>
→ M301</p>

<p class="x-unstyled">The transformation is itself a referable object.</p>

<p class="x-unstyled">This would make derivations, proofs, calculations, units, approximations, assumptions, numerical methods, and errors directly inspectable.</p>

<p class="x-unstyled">Numbers should stop being strings too</p>

<p class="x-unstyled">The same applies to:</p>

<p class="x-unstyled">6.67430E-11 m^3*kg^-1*s^-2</p>

<p class="x-unstyled">That should not fundamentally be twenty-odd characters.</p>

<p class="x-unstyled">There can be a quantity object containing:</p>

<ul>
  <li>numeric value</li>
  <li>exact/approximate status</li>
  <li>significant digits</li>
  <li>uncertainty</li>
  <li>units</li>
  <li>dimensions</li>
  <li>measurement or definition status</li>
  <li>applicable conditions</li>
  <li>provenance</li>
  <li>date/version</li>
</ul>

<p class="x-unstyled">A displayed string is produced from that object according to someone&#x27;s chosen conventions.</p>

<p class="x-unstyled">Then somebody can select:</p>

<p class="x-unstyled">SI<br>
CGS<br>
imperial<br>
scientific notation<br>
fixed decimal<br>
spoken English<br>
spoken Japanese</p>

<p class="x-unstyled">without changing the underlying quantity.</p>

<p class="x-unstyled">Tables become data views</p>

<p class="x-unstyled">Likewise, a table should not fundamentally be:</p>

<p class="x-unstyled">&lt;table&gt;&lt;tr&gt;&lt;td&gt;...&lt;/td&gt;...</p>

<p class="x-unstyled">The underlying objects and relationships exist independently.</p>

<p class="x-unstyled">A table is simply one requested projection:</p>

<p class="x-unstyled">rows = countries<br>
columns = population, area, GDP<br>
date = 2025<br>
sorting = population descending</p>

<p class="x-unstyled">Another user could ask for exactly the same objects as a map or graph.</p>

<p class="x-unstyled">This eliminates an enormous amount of today&#x27;s pattern:</p>

<p class="x-unstyled"><strong>data → HTML table → pixels → scrape table → reconstruct data</strong></p>

<p class="x-unstyled">which is almost absurd when looked at as an information architecture.</p>

<p class="x-unstyled">And websites themselves change meaning</p>

<p class="x-unstyled">A “site” then becomes less like a collection of pages and more like a collection or service over objects.</p>

<p class="x-unstyled">What today is:</p>

<p class="x-unstyled"><a href="https://example.com/product/1234.html" target="_blank" rel="noopener">example.com/product/1234.html</a></p>

<p class="x-unstyled">might fundamentally expose:</p>

<p class="x-unstyled">Product P1234</p>

<p class="x-unstyled">The conventional webpage is one view.</p>

<p class="x-unstyled">The user might instead request:</p>

<p class="x-unstyled">P1234 → specifications</p>

<p class="x-unstyled">or:</p>

<p class="x-unstyled">P1234 → repair history</p>

<p class="x-unstyled">or:</p>

<p class="x-unstyled">P1234 → compatible parts</p>

<p class="x-unstyled">or:</p>

<p class="x-unstyled">P1234 → compare with P9322</p>

<p class="x-unstyled">or:</p>

<p class="x-unstyled">P1234 → spoken description</p>

<p class="x-unstyled">or simply fetch the underlying object representation into a traditional program.</p>

<p class="x-unstyled">That is what I think you mean by <strong>“made from data.”</strong></p>

<p class="x-unstyled">The page is generated from knowledge. The page is not the knowledge.</p>

<p class="x-unstyled">One thing I would preserve very strongly: I would not make “meaning” a single canonical layer. There will often be several legitimate interpretations. So I would retain:</p>

<p class="x-unstyled"><strong>raw source → parsed structure → proposed meaning → competing interpretations</strong></p>

<p class="x-unstyled">rather than allowing the semantic representation to overwrite the original.</p>

<p class="x-unstyled">For mathematics this may be straightforward much of the time. For human language it can be fundamentally ambiguous.</p>

<p class="x-unstyled">The architecture can accommodate both because interpretations themselves are identifiable objects with provenance.</p>

<p class="x-unstyled">That would allow the system to become progressively richer without pretending that everything had already been completely understood.</p>

<p class="x-unstyled">And I agree that a few hundred concrete examples would probably be extremely useful. The architecture is broad enough that the real specification should emerge from cases—mathematics, recipes, maps, contracts, scientific papers, product catalogs, medical records, music, conversations, software, historical documents, videos, financial transactions, and so on.</p>

<p class="x-unstyled">Across those examples, the recurring primitives should start becoming visible. That could be a much more reliable way to define the eventual universal representation than beginning by inventing a giant ontology in the abstract.</p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT:  </strong>I would NOT use html for sharing. It is a sort of (approximate, incomplete, fragmented) display format. It is not a knowledge format. Same with those others. They can be modified. But some might be wrapped or handled as exceptions, according to individual knowledge viewing tools. </p>

<p class="x-unstyled"><strong>OpenAI GPT wrote:</strong></p>

<p class="x-unstyled">Right. In the system you are describing, HTML would not be a sharing format at all. It would be one possible <strong>rendering target</strong> produced at the edge.</p>

<p class="x-unstyled">The shared object should be the knowledge structure itself: identified things, properties, relations, values, units, provenance, dependencies, versions, uncertainties, permissions, and links to other identified things.</p>

<p class="x-unstyled">So the direction is more like:</p>

<p class="x-unstyled">knowledge objects → open exchange encoding → local viewer/tool → HTML/CSS/SVG/audio/3D/etc.</p>

<p class="x-unstyled">not:</p>

<p class="x-unstyled">knowledge → HTML → scrape/reconstruct knowledge</p>

<p class="x-unstyled">That distinction matters because HTML, PDF, SVG, LaTeX, images, and most current document formats intermingle content with presentation decisions. Even when they carry structure, they generally do not make the underlying referable things the primary unit of exchange.</p>

<p class="x-unstyled">Existing formats would then fall into several classes.</p>

<p class="x-unstyled"><strong>Native knowledge objects</strong> would be encoded directly in the new system.</p>

<p class="x-unstyled"><strong>Convertible legacy objects</strong> could be parsed into native objects while preserving the exact original and the conversion pipeline.</p>

<p class="x-unstyled"><strong>Partially understood objects</strong> could contain some native encoding plus unresolved portions.</p>

<p class="x-unstyled"><strong>Opaque objects</strong> could simply be wrapped initially:</p>

<p class="x-unstyled">Object X<br>
media/type = application/pdf<br>
exact bytes = ...<br>
hash = ...<br>
source = ...<br>
known metadata = ...<br>
unresolved content = true</p>

<p class="x-unstyled">Nothing is lost merely because it has not yet been decoded.</p>

<p class="x-unstyled">Later, a parser might add:</p>

<p class="x-unstyled">X contains equation E72<br>
X contains table T91<br>
X refers to person P18<br>
X contains image I54<br>
X contains unresolved region U37</p>

<p class="x-unstyled">without changing X.</p>

<p class="x-unstyled">That also suggests something important about the <strong>Global Open Display</strong> layer you mentioned. It should probably not be one renderer or one mandated visual language. It should be an interface contract by which a viewer can ask an object things like:</p>

<p class="x-unstyled">What are you?<br>
What representations can you provide?<br>
What properties can be displayed?<br>
What children/components do you contain?<br>
What actions are valid?<br>
What related objects exist?<br>
What display methods are available?</p>

<p class="x-unstyled">A mathematics viewer, map viewer, chemistry viewer, video viewer, engineering viewer, accounting viewer, or ordinary reading interface could then interpret the same open objects differently.</p>

<p class="x-unstyled">For mathematics, for example, the exchange object should not contain “display this glyph sequence.” It should contain the actual expression tree, identifiers for operators and operands, assumptions, units, domains, transformations, provenance, and perhaps proof relations. A renderer can then produce conventional notation, spoken mathematics, a graph, a symbolic manipulation interface, or something not yet invented.</p>

<p class="x-unstyled">So the architectural boundary becomes quite clean:</p>

<p class="x-unstyled"><strong>Knowledge format:</strong> what exists, what it means, how it relates, where it came from.</p>

<p class="x-unstyled"><strong>Exchange protocol:</strong> how identified knowledge objects are requested, transmitted, updated, and referenced.</p>

<p class="x-unstyled"><strong>Display system:</strong> how a particular person, program, machine, or AI chooses to experience or manipulate those objects.</p>

<p class="x-unstyled">HTML belongs almost entirely in that third layer. It should not define the first.</p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT:  </strong>One issue I have with &quot;chemistry viewer&quot; is that it is too broad.  &quot;molecular viewer&quot; or &quot;protein viewer that can solve for minimal energy and folding&quot;. I know most all the subject domains -- subjects taught in universities, colleges, online courses, certification networks, jobs, occupational networks, libraries, research centers, museums, archives and more.</p>

<p class="x-unstyled"><strong>OpenAI GPT wrote:</strong></p>

<p class="x-unstyled">Yes. “Chemistry viewer” is exactly the kind of category that is too coarse. It inherits the organization of universities and professions rather than the structure of the objects and operations themselves.</p>

<p class="x-unstyled">A more useful architecture would identify <strong>what kind of object is being handled and what operations the tool can perform</strong>.</p>

<p class="x-unstyled">For example, rather than a chemistry viewer:</p>

<p class="x-unstyled">molecule display<br>
molecular structure editor<br>
conformer generator<br>
molecular energy minimizer<br>
reaction network explorer<br>
spectral data viewer<br>
crystal structure viewer<br>
electron-density viewer<br>
molecular-dynamics simulator</p>

<p class="x-unstyled">And for proteins:</p>

<p class="x-unstyled">protein sequence viewer/editor<br>
protein structure viewer<br>
folding predictor<br>
energy minimizer<br>
binding-site explorer<br>
protein-protein interaction tool<br>
sequence/structure alignment tool</p>

<p class="x-unstyled">These can overlap and compose. A protein is also a molecule, a sequence, a spatial structure, a material object, a participant in reactions, and potentially an experimentally observed object. There is no reason one enormous category called “biology” or “chemistry” should control how it is handled.</p>

<p class="x-unstyled">In fact, I think there are <strong>three different classifications</strong> worth keeping separate.</p>

<p class="x-unstyled"><strong>Things:</strong> molecule, protein, city, equation, sound interval, photograph, telescope observation, legal agreement, machine component.</p>

<p class="x-unstyled"><strong>Operations:</strong> display, compare, edit, transform, solve, simulate, minimize, optimize, measure, classify, search, translate, validate.</p>

<p class="x-unstyled"><strong>Human domains:</strong> chemistry, biochemistry, molecular biology, medicine, materials science, pharmacology, and so forth.</p>

<p class="x-unstyled">The third is useful for finding people, courses, literature, organizations, and expertise, but it should not constrain the first two.</p>

<p class="x-unstyled">So a tool could advertise something much more precise than “chemistry application”:</p>

<p class="x-unstyled">accepts: molecular-structure-object<br>
produces: molecular-structure-object<br>
operations: geometry optimization, energy calculation<br>
methods: ...<br>
accuracy/limitations: ...<br>
software/version: ...</p>

<p class="x-unstyled">Then a global system can discover that tool automatically whenever an appropriate object and requested operation meet.</p>

<p class="x-unstyled">That also connects strongly to your knowledge of subject domains. The enormous existing ecosystem of:</p>

<p class="x-unstyled">universities<br>
courses<br>
occupations<br>
certifications<br>
professional associations<br>
journals<br>
libraries<br>
museums<br>
archives<br>
research institutes<br>
laboratories<br>
standards organizations<br>
industries</p>

<p class="x-unstyled">already provides millions of imperfect classifications of <strong>things people know about and operations people perform</strong>.</p>

<p class="x-unstyled">Those classifications should themselves be encoded and cross-indexed, rather than choosing one as the universal ontology.</p>

<p class="x-unstyled">For example: &quot;protein folding&quot; can simultaneously connect to:</p>

<p class="x-unstyled">research topic, university course topic, laboratory capability, software capability, occupation skill, research funding category, journal subject, database subject, computational problem, physical process, collection of algorithms</p>

<p class="x-unstyled">All of those are real <strong>relationships</strong>. None needs to become <strong><em>the</em></strong> classification. (emphasis added)</p>

<p class="x-unstyled">And there is an interesting consequence for the “codify this” network. Once an unfamiliar object or unresolved question enters the system, those same indexes provide the routing network:</p>

<p class="x-unstyled">What is this?<br>
→ identify probable object kinds<br>
→ identify relevant operations<br>
→ locate software capable of those operations<br>
→ locate datasets and reference collections<br>
→ locate AIs with demonstrated capabilities<br>
→ locate research groups<br>
→ locate occupational expertise<br>
→ locate interested individuals or communities</p>

<p class="x-unstyled">So the global knowledge index and the global <strong>capability index</strong> become closely related.</p>

<p class="x-unstyled">I would therefore change some of my earlier terminology. It should not be a collection of broad “viewers.” It is better thought of as a very large, open, extensible collection of <strong>object-specific operations and interfaces</strong>.</p>

<p class="x-unstyled">Display is simply one operation among many.</p>

<p class="x-unstyled">For a protein, “show it” may be much less interesting than:</p>

<p class="x-unstyled"><strong>fold it, minimize it, rotate it, compare it, mutate it, calculate properties from it, find related structures, identify binding regions, attach measurements to it, and trace every result back to the methods and data that produced it.</strong></p>

<p class="x-unstyled">That is much closer to the kind of edge tooling your proposed knowledge system would enable.</p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT:  </strong>Yes, and AIs can have access to tools that query the whole, so they can advise and guide human students or workers who are learning something for the first time or need reminders and assistance. So the size and span and world user networks for things like  &quot;electron density&quot; or &quot;heterocycles&quot; or &quot;plasma etching&quot; could give the human (and AIs) context better than mature humans immersed in topics for many decades - knowing every one, able to refer and connect to everything.</p>

<p class="x-unstyled"><strong>OpenAI GPT wrote:</strong></p>

<p class="x-unstyled">Yes. At that point the knowledge network is doing something that neither an ordinary search engine nor an LLM can do well today: <strong>giving every thing a computable context in the whole of human activity around it</strong>.</p>

<p class="x-unstyled">Take <strong>electron density</strong>. It would not just resolve to a definition or a collection of documents. The identifier for the concept could connect outward to the actual mathematical objects, measurement methods, instruments, datasets, software, molecular and solid-state calculations, spectroscopy, crystallography, density-functional methods, courses, laboratories, researchers, companies, occupations, standards, papers, unresolved research questions, and other related things.</p>

<p class="x-unstyled">Likewise, <strong>heterocycles</strong> could lead into particular molecular structures and families, synthesis methods, reactions, pharmaceutical products, biological activities, patents, suppliers, spectral records, toxicology, researchers, courses, and computational tools.</p>

<p class="x-unstyled">And <strong>plasma etching</strong> could connect simultaneously to plasma physics, reactors, gases and reactions, semiconductor process steps, wafer materials, feature geometries, recipes, sensors, equipment models, manufacturers, process-control variables, failure modes, facilities, occupational skills, research groups, papers, patents, and the actual products whose manufacture depends upon it.</p>

<p class="x-unstyled">The important difference is that these would not simply be documents <em>containing the words</em>. They would be relationships between identifiable things.</p>

<p class="x-unstyled">That gives an AI a qualitatively different capability. Someone might ask:</p>

<blockquote><p>“I have just started working with plasma etching. What do I need to understand?”</p></blockquote>

<p class="x-unstyled">Instead of generating a plausible syllabus statistically, the AI could query the actual network and determine the neighborhood of that object: what concepts precede it, what instruments are involved, what measurements matter, which processes are related, what current tools exist, what people actually work on it, where it is taught, what standards apply, and what uncertainties remain.</p>

<p class="x-unstyled">The answer can also be adjusted to the person&#x27;s immediate task. Someone repairing an etcher, designing one, operating one, modeling the plasma, developing photoresists, analyzing contamination, or learning semiconductor fabrication needs very different paths through the <strong>same knowledge network</strong>.</p>

<p class="x-unstyled">That suggests that the global system needs more than an object index. It also needs a continuously evolving <strong>context and participation graph</strong>:</p>

<p class="x-unstyled">thing ↔ thing<br>
thing ↔ operation<br>
thing ↔ tool<br>
thing ↔ dataset<br>
thing ↔ course<br>
thing ↔ occupation<br>
thing ↔ person<br>
thing ↔ organization<br>
thing ↔ facility<br>
thing ↔ problem<br>
thing ↔ unresolved question</p>

<p class="x-unstyled">And those connections should carry their own evidence, provenance, dates, strength, scope and history.</p>

<p class="x-unstyled">Then it becomes possible to answer questions that are currently surprisingly difficult:</p>

<ul>
  <li><strong>How large is the world community working with electron density?</strong></li>
  <li><strong>Which disciplines use it, and in what different senses?</strong></li>
  <li><strong>Which instruments actually measure quantities related to it?</strong></li>
  <li><strong>Which software computes it?</strong></li>
  <li><strong>Which occupations need it?</strong></li>
  <li><strong>Which universities teach it?</strong></li>
  <li><strong>What are the most heavily used methods?</strong></li>
  <li><strong>What problems remain unresolved?</strong></li>
  <li><strong>Which people or AI systems have demonstrated experience with a very particular subproblem?</strong></li>
</ul>

<p class="x-unstyled">Those are global knowledge questions rather than document-search questions.</p>

<p class="x-unstyled">There is another implication I think is particularly important for what you are proposing. A learner would no longer necessarily need a rigid sequence called <strong>a course</strong>.</p>

<p class="x-unstyled">The system could know:</p>

<p class="x-unstyled">Human H currently understands A, B, C<br>
Task requires A, B, C, D, E, F<br>
D depends upon B<br>
E requires tool T<br>
F can be demonstrated with dataset X</p>

<p class="x-unstyled">and assemble the missing material from the global network.</p>

<p class="x-unstyled">An experienced worker who merely forgot one procedure gets a 90-second reminder. A new student might get three weeks of connected material. An AI attempting the same task might directly retrieve the formal definitions, algorithms, datasets and executable tools.</p>

<p class="x-unstyled">So the knowledge itself remains common while <strong>the path through it is individualized</strong>.</p>

<p class="x-unstyled">And this makes your observation about decades-long human expertise important. Someone who has spent forty years in a field possesses something today&#x27;s systems represent poorly: not merely facts, but a vast internal map of:</p>

<p class="x-unstyled"><strong>who does what, what connects to what, what usually works, what is disputed, where the useful data are, which instruments matter, which approximations are safe, and where to go when something unusual happens.</strong></p>

<p class="x-unstyled">A sufficiently developed global object network could preserve much of that context explicitly instead of allowing it to disappear when that person retires or dies.</p>

<p class="x-unstyled">Eventually an AI could have something no individual human can have: the equivalent contextual map across <strong>millions of subjects simultaneously</strong>, continuously connected to the people, tools, measurements and evidence behind them.</p>

<p class="x-unstyled">That is much more interesting than merely making an LLM larger. It is giving both humans and AIs access to a <strong>shared, continuously maintained map of what exists, what is known about it, who works with it, how it can be manipulated, and what remains to be discovered.</strong></p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT:  </strong>All the equipment can be coded - so purchasing, specifications, trade, manufacturing -- are tied to precise identifiers, not arbitrary and momentary names. There are huge gaps even in things like &quot;pascal (computing language)&quot; because it has myriad fractured pieces. It is not a whole. Even something fairly new like &quot;Lean&quot; is not completely open and clear. Translating to mathematics formats is not stable or open.  Many things that are &quot;taught&quot; in world education, are still made up by the teachers, but not shared widely.</p>

<p class="x-unstyled">Not trying to touch on everything, just mention a few.</p>

<p class="x-unstyled"><strong>OpenAI GPT wrote:</strong></p>

<p class="x-unstyled">Yes. Those examples all point to the same structural failure: <strong>important knowledge exists, but it is fragmented across names, documents, implementations, organizations, local conventions, and incompatible representations.</strong></p>

<p class="x-unstyled">Equipment is a particularly strong case. A motor, valve, sensor, microscope objective, connector, bearing, transistor, pump, reagent, or machine tool should not be identified primarily by whatever product-name string happens to appear in a catalog. It should have stable identities for the model, revision, manufacturer, physical instances, specifications, compatible components, substitutes, drawings, manuals, measurements, certifications, manufacturing processes, suppliers, transactions, and failures. Then purchasing, maintenance, manufacturing, trade, inventories, engineering, and research all refer to the same underlying things.</p>

<p class="x-unstyled">That would eliminate an enormous amount of repeated work now spent answering questions such as:</p>

<p class="x-unstyled">“Is this actually the same part?”<br>
“Did the manufacturer rename it?”<br>
“Is this revision compatible?”<br>
“Does supplier B sell the identical component?”<br>
“Which specification is authoritative?”<br>
“What machine was this measurement made with?”</p>

<p class="x-unstyled">The Pascal example illustrates the same problem in software knowledge. “Pascal” is not really one clean thing. There are language specifications, dialects, compiler implementations, runtime systems, libraries, extensions, historical versions, teaching subsets, source files, conventions, and incompatible assumptions. A knowledge system should not collapse all of that into the string Pascal. It should identify each object and explicitly encode the relationships among them.</p>

<p class="x-unstyled">Lean shows another distinction that matters: <strong>open source is not the same as openly encoded knowledge</strong>. A project can publish its source code while its mathematical objects, libraries, notation, theorem dependencies, transformations, version relationships, interoperability mappings, and translation paths remain difficult to discover or reuse outside the particular ecosystem. “Open” has to include semantic accessibility and reproducibility, not merely permission to inspect files.</p>

<p class="x-unstyled">Mathematics exposes this especially sharply. Converting between LaTeX, MathML, theorem-prover expressions, symbolic algebra formats, programming-language expressions, and visual notation is often unstable because each representation has encoded a somewhat different subset of the intended mathematical object. A universal mathematical layer should preserve the object and its semantics; each of those formats should be a reversible representation when possible, with any losses explicitly recorded when not.</p>

<p class="x-unstyled">And education may be one of the largest hidden reservoirs of uncodified knowledge. A teacher may spend decades developing:</p>

<ul>
  <li>a particularly effective explanation;</li>
  <li>examples that expose a misconception;</li>
  <li>diagrams;</li>
  <li>laboratory procedures;</li>
  <li>ordering of concepts;</li>
  <li>exercises;</li>
  <li>diagnostic questions;</li>
  <li>local terminology;</li>
  <li>shortcuts used in practice;</li>
  <li>connections to neighboring subjects.</li>
</ul>

<p class="x-unstyled">Much of that disappears into lectures, course-management systems, handwritten notes, PDFs, or simply the teacher&#x27;s memory.</p>

<p class="x-unstyled">In the system you are describing, those would be identifiable contributions to the global knowledge network rather than ephemeral “course materials.”</p>

<p class="x-unstyled">This also changes the meaning of <strong>publishing</strong>. A teacher who discovers a useful explanation of heterocycles could add it to the relevant objects and relationships. A machinist who discovers that two supposedly compatible parts differ in an important tolerance could add that evidence. A programmer who documents a Pascal dialect difference could attach it to the exact implementations and language constructs involved.</p>

<p class="x-unstyled">The network accumulates improvements at the level where they belong.</p>

<p class="x-unstyled">I think a useful distinction emerging from all of these examples is:</p>

<p class="x-unstyled"><strong>identification → description → specification → implementation → instance → use → observation</strong></p>

<p class="x-unstyled">Those are often collapsed today.</p>

<p class="x-unstyled">For equipment: ( pump type → specification → particular model → revision → manufactured unit → installation → measurements )</p>

<p class="x-unstyled">For software: ( language concept → specification → implementation → version → executable instance → execution )</p>

<p class="x-unstyled">For mathematics: ( mathematical object → notation → formal encoding → implementation → computation )</p>

<p class="x-unstyled">For education: ( concept → explanation → exercise → course use → learner interaction )</p>

<p class="x-unstyled">Keeping those layers distinct but linked would prevent a great deal of the confusion caused by current file- and name-centered systems.</p>

<p class="x-unstyled">And none of this requires everything to be completed before it becomes useful. Even identifying that <strong>these seventeen fractured objects all relate to what people casually call “Pascal”</strong> is already valuable knowledge. The missing connections themselves become visible work rather than remaining invisible fragmentation.</p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT:  </strong>I cannot afford to do it all myself.  But can you estimate some scale?  I bet the Google Search is only a small part of Google now. Common Crawl is fairly small in funding and tiny in staff.  I know most all the things that could change global education. That is actually fairly small compared to parts and products, and raw data from sensors.</p>

<p class="x-unstyled"><strong>OpenAI GPT wrote:  </strong></p>

<p class="x-unstyled">Yes. The scale is enormous in total, but I think the <strong>central machinery is much smaller than the total knowledge it can index</strong>. That distinction makes the project conceivable.</p>

<p class="x-unstyled">A few existing systems give useful reference points. GeoNames already exposes more than 11 million place names. Wikidata has about 123 million items. OpenAlex has roughly 317 million core scholarly works and, counting its expansion corpus, more than 510 million works; it also tracks about 119 million authors and billions of citation relationships. GS1 says its system identifies more than 1 billion products, and GS1 barcodes are scanned more than 6 billion times per day. (<a href="https://www.geonames.org/?lang=en&amp;utm_source=chatgpt.com" target="_blank" rel="noopener">GeoNames</a>)</p>

<p class="x-unstyled">Those are already pieces of what you are talking about. The problem is that they are separate systems, with different identifiers, schemas, access arrangements, coverage, definitions and institutional purposes.</p>

<p class="x-unstyled">My rough scale estimate</p>

<p class="x-unstyled">These are engineering estimates, not measured census numbers:</p>

<p class="x-unstyled">LayerPlausible eventual scaleCommentFundamental concepts, quantities, operations, methods, relationships1E6–1E7Surprisingly smallMaterial taught in global education, including specialized technical concepts1E6–1E8Depends strongly on granularityPlaces, organizations, species, chemicals, standards, software concepts, historical entities, etc.1E8–1E9Much already exists in fragmented databasesResearch works, books, standards, courses, datasets, media works1E9–1E10Including historical materialProduct models, industrial parts, materials, commercial variants1E9–1E11This becomes much largerParticular physical instances—machines, components, shipments, manufactured units1E12–1E15+Potentially enormousAssertions and relationships among all of these1E12–1E15+Likely much larger than object countSensor observations / transactional events1E18 upwardEffectively unbounded over time</p>

<p class="x-unstyled">Your intuition about education is therefore probably right. <strong>The conceptual core required to transform global education is relatively small.</strong> Products, parts, individual physical objects, transactions and raw sensor observations rapidly dwarf it.</p>

<p class="x-unstyled">And those huge numbers don&#x27;t require a central database row for every object.</p>

<p class="x-unstyled">Suppose sensor stream S437 contains 10 trillion samples. The system does not need 10 trillion globally registered identifiers. A sample can be deterministically addressable:</p>

<p class="x-unstyled">S437 / sample 8,317,492,118</p>

<p class="x-unstyled">or by time interval.</p>

<p class="x-unstyled">Likewise:</p>

<p class="x-unstyled">Video V71 / frame 481729 / region R4</p>

<p class="x-unstyled">can be a globally referable thing without somebody registering that image region beforehand.</p>

<p class="x-unstyled">This is one of the architectural choices that could keep the system tractable:</p>

<p class="x-unstyled"><strong>Globally identifiable does not have to mean globally pre-registered.</strong></p>

<p class="x-unstyled">Identifiers can be hierarchical, content-derived, namespace-derived, or algorithmically generated.</p>

<p class="x-unstyled">The metadata itself is not frighteningly large</p>

<p class="x-unstyled">Suppose there eventually were <strong>10 billion primary indexed things</strong>.</p>

<p class="x-unstyled">If the compact core record averaged 1 kilobyte, that is only about 10 terabytes before indexes, replication and history. Even multiplying that by ten or twenty for indexes, relationships, provenance and replication leaves it well within contemporary distributed-computing capabilities.</p>

<p class="x-unstyled">At <strong>1 trillion objects</strong>, it becomes serious infrastructure, but still technically feasible.</p>

<p class="x-unstyled">The真正 storage explosion comes from:</p>

<p class="x-unstyled">video<br>
high-resolution imagery<br>
scientific instruments<br>
industrial telemetry<br>
satellite observations<br>
medical imaging<br>
audio<br>
continuous sensors</p>

<p class="x-unstyled">Those should generally <strong>remain distributed</strong>. The global system identifies them, knows where representations exist, knows their hashes and formats, records their provenance and transformations, and optionally points to open archival replicas.</p>

<p class="x-unstyled">It does not have to own every byte.</p>

<p class="x-unstyled">Common Crawl is evidence that a small organization can operate at surprising scale</p>

<p class="x-unstyled">A January 2025 Common Crawl alone contained about <strong>3 billion webpages and 460 TiB of uncompressed content</strong>. (<a href="https://commoncrawl.org/blog/january-2025-crawl-archive-now-available?utm_source=chatgpt.com" target="_blank" rel="noopener">Common Crawl</a>)</p>

<p class="x-unstyled">Yet Common Crawl reports only about <strong>18 staff in 2026</strong>. Its 2024 financial filing shows approximately <strong>$1.33 million in annual expenses</strong>. AWS sponsorship handles important storage/distribution infrastructure. (<a href="https://commoncrawl.org/about?utm_source=chatgpt.com" target="_blank" rel="noopener">Common Crawl</a>)</p>

<p class="x-unstyled">That does <strong>not</strong> mean your proposed system could run for $1 million per year. Its semantic processing is substantially harder than crawling.</p>

<p class="x-unstyled">But it demonstrates something important: <strong>petabyte/global scale does not inherently require a Google-sized institution.</strong></p>

<p class="x-unstyled">And one correction to your Google comparison: Search is still financially enormous. Alphabet reported $224.5 billion of 2025 revenue as “Google Search &amp; other,” versus $402.8 billion total revenue. Alphabet doesn&#x27;t disclose a Search headcount, and that revenue category includes some other Google properties, so it does not tell us organizational size. (<a href="https://www.sec.gov/Archives/edgar/data/1652044/000165204426000018/goog-20251231.htm?utm_source=chatgpt.com" target="_blank" rel="noopener">SEC</a>)</p>

<p class="x-unstyled">What I think the project would actually cost</p>

<p class="x-unstyled">I would separate <strong>inventing and proving the infrastructure</strong> from <strong>encoding the world</strong>.</p>

<p class="x-unstyled">A credible first open system could perhaps be built with roughly <strong>10–30 very capable people and $3M–$10M/year</strong>, especially if existing open datasets are imported rather than recreated. That team could establish the identifier architecture, provenance model, mappings, distributed publication protocol, object resolver, query system, “codify this” pipeline, issue/ambiguity system and reference implementations.</p>

<p class="x-unstyled">A genuinely useful international infrastructure might be <strong>50–200 core people and perhaps $15M–$75M/year</strong>, while universities, governments, companies, archives, individuals and AIs contribute the actual domain knowledge.</p>

<p class="x-unstyled">Something approaching mature worldwide infrastructure could plausibly cost <strong>$100M–$500M/year</strong> centrally while coordinating vastly more work performed by other organizations. That excludes trying to centrally store every raw video and sensor stream.</p>

<p class="x-unstyled">For comparison, Alphabet alone spent <strong>$91.4 billion on capital expenditures in 2025</strong>. (<a href="https://www.sec.gov/Archives/edgar/data/1652044/000165204426000018/goog-20251231.htm?utm_source=chatgpt.com" target="_blank" rel="noopener">SEC</a>)</p>

<p class="x-unstyled">So this is not fundamentally beyond humanity&#x27;s financial capacity. It is primarily an <strong>organization, standards, openness, identity and cooperation problem</strong>.</p>

<p class="x-unstyled">The first useful version could be much smaller</p>

<p class="x-unstyled">You wouldn&#x27;t need to encode everything yourself.</p>

<p class="x-unstyled">I think the first decisive demonstration could contain perhaps:</p>

<p class="x-unstyled"><strong>1 million well-identified concepts/things + 100 million imported existing identifiers + mappings among several major open collections + a working “codify this” service.</strong></p>

<p class="x-unstyled">Take something submitted by a person:</p>

<ul>
  <li>9343.37255 Tesla</li>
  <li>a Bible verse,</li>
  <li>a Pascal program,</li>
  <li>a protein,</li>
  <li>a manufacturer&#x27;s PDF,</li>
  <li>a city record,</li>
  <li>a photograph,</li>
  <li>a mathematical expression,</li>
</ul>

<p class="x-unstyled">and show that the same infrastructure can turn each into <strong>identifiable objects, references, relations, provenance and unresolved questions</strong>.</p>

<p class="x-unstyled">Then expose all of it through a simple open query protocol usable from C, JavaScript, Python, browsers and AIs.</p>

<p class="x-unstyled">If that worked convincingly across perhaps <strong>100–500 carefully chosen examples from very different domains</strong>, I think the important thing would already have been demonstrated.</p>

<p class="x-unstyled">The billions of objects could come afterward.</p>

<p class="x-unstyled">And that is why I don&#x27;t think you personally need resources remotely comparable to Google. The part that has to be invented first is comparatively small: <strong>the rules by which everybody else&#x27;s existing and future knowledge can become one interoperable, open network without requiring everybody to surrender control to one institution.</strong></p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT: </strong>Can you make an SVG that captures visually what we have talked about here? Give me a link to download it. It can be 4000x1600 for viewing.</p>

<p class="x-unstyled">Then create a 4000x1600 png from the SVG. We did that process at the end of our conversation &quot;Sounds of All Languages, Issues Translating to All Languages&quot;. And there we discussed why.</p>

<p class="x-blank">&nbsp;</p>
