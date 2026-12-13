---
title: "From Strings to Things, Global Open Knowledge Network"
date: '2026-09-09T08:45:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2097682693240611031
platform: x
source: x-article
tags:
- writing
- research
- ai-collaboration
read_time: 57 min read
cover_image: /assets/images/articles/HRx3KmZa4AAGa1v.jpg
published_at_utc: '2026-09-09T13:45:01.000Z'
---

*Originally published on [X](https://x.com/RichardKCollin2/status/2097682693240611031) on 2026-09-09*

---

![Article cover image](/assets/images/articles/HRx3KmZa4AAGa1v.jpg)

# From Strings to Things, Global Open Knowledge Network

57 min read

Full conversation with OpenAI GPT at <https://chatgpt.com/share/6aa162ed-e844-83e9-aa3d-98c0eb865f5f>

Richard wrote to OpenAI GPT:  What are these:  a single man in possession of a good fortune, a wife, such a man the rightful property of some one or other of their daughters, the surrounding families?

**OpenAI GPT wrote:**

They are all noun phrases or referring expressions: chunks of language that identify an entity, class of entities, or entity-with-properties.

More specifically:

“a single man in possession of a good fortune” — an indefinite noun phrase describing an entity by properties and a relation:

head entity: man

properties: single

relation: in possession of

related entity: a good fortune

“a wife” — an indefinite noun phrase naming a role/class of person:

head entity: wife

“such a man” — an anaphoric noun phrase. It points back to the previously described man:

entity: man

reference relation: same type / description as previously mentioned man

“the rightful property of some one or other of their daughters” — a larger definite noun phrase describing a role or attributed status:

head concept: property

property/modifier: rightful

relation: property of

related entity: some one or other of their daughters

“the surrounding families” — a definite plural noun phrase:

head collection: families

property: surrounding

reference: a contextually identifiable group of families

For the kind of parser you have been describing, I would probably not stop at the grammatical label noun phrase. I would treat these as entity expressions, each of which can contain nested structure:

entity + attributes + relations + references + collections

So, for example:

a single man in possession of a good fortune

could become conceptually:

Entity(man)

Property(man, single)

Relation(man, possession, fortune)

Property(fortune, good)

Quantification(man, indefinite/singular)

And:

the surrounding families

could become:

Collection(family)

Property(collection, surrounding)

Reference(collection, contextually-defined)

That distinction—between the surface phrase and the underlying entity/relation structure—is probably central to the algorithm you are aiming at.

Richard wrote to OpenAI GPT:  I did not want an analysis. I just asked for what they are called.

Is the concept of "entity expressions" well enough documented for English that a program can be written to parse all the the entity expressions.  Make a unique list, substitute a numbered code, keep track of locations, show the text with  the unique codes substituted.

Or is the state of the natural language processing of English so fragmented that only long standing libraries and tools can make a start at it?

**OpenAI GPT wrote:**

“Entity expression” is not a single, sufficiently standardized English grammatical category that you can simply implement from a definitive specification and expect to capture all of them.

The established terms are mainly noun phrase, referring expression, mention, and—when linking repeated references—coreference or anaphora.

But yes: you can write a useful program that does exactly what you describe without depending on a huge NLP system.

A practical parser can:

Scan the text and identify candidate noun phrases / referring expressions.

Record the exact character and token positions of every occurrence.

Normalize expressions enough to determine which ones should share a unique identity.

Build a table such as E0001, E0002, E0003, ...

Replace each occurrence in a second copy of the text with its entity code.

Keep the original expression, normalized expression, locations, and occurrence count in a separate table.

The difficult part is not finding many noun phrases. English syntax is regular enough that a rule-based program can get surprisingly far. The difficult parts are deciding where a phrase begins and ends and deciding whether two different expressions refer to the same entity.

For example:

a single man in possession of a good fortune

contains nested candidate expressions:

a single man in possession of a good fortune

a single man

a good fortune

There is no purely mechanical grammatical rule saying which of those your application wants to call an entity. That is a representation decision, not merely a deficiency in NLP.

Likewise:

a single man

such a man

he

the gentleman

might all refer to the same actual entity. Detecting that is the separate coreference-resolution problem.

So I would not start with a large NLP library. For what you are describing, I would build a transparent JavaScript parser around a deliberately specified definition of an entity expression. That gives you control over exactly what is retained rather than inheriting somebody else's linguistic ontology.

A good first definition might be:

Entity expression = a maximal or nested sequence of words that names, identifies, quantifies, or refers to a person, thing, place, collection, substance, event, or abstract object.

Then we can make the rules explicit and test them against real English paragraphs. Once those rules are stable, generating the unique list, occurrence table, and code-substituted text is straightforward.

Richard wrote to OpenAI GPT:  Can an LLM or AI be used for harder ones. A base algorithm in a programming language, that finds the "easy and clear ones", remember phrases if they are repeated, finds exceptions or ambiguous ones - and calls Python tools for some and calls LLM for others. Staged by difficulty or ambiguity? Even leaving some "ask a human" or "ask a group of humans".

**OpenAI GPT wrote:**

Yes. That is a sensible architecture, and in many ways better than trying to force every case through one NLP library or one LLM.

I would treat it as a staged entity-expression resolution pipeline, with each stage allowed to say “certain,” “probable,” “ambiguous,” or “unresolved.”

A good structure is:

Deterministic JavaScript pass

tokenize text

preserve exact character offsets

find obvious noun phrases and proper names

detect articles, possessives, adjective+noun patterns, number+noun patterns

remember previously seen phrases

assign provisional IDs

calculate a confidence score

Local rule-based expansion

extend simple phrases into larger candidates

detect nested phrases

identify conjunctions

distinguish likely entity phrases from clauses

flag cases with several plausible boundaries

Statistical/Python tools

POS tagging

dependency parsing

constituency parsing

named-entity recognition

embeddings/similarity

clustering of likely equivalent expressions

These should be advisers, not authorities. Their results can be recorded alongside the original rule-based interpretation.

LLM interpretation

Only send difficult cases, preferably with a bounded amount of context.

For example, instead of sending an entire book, send:

Candidate expression: “the rightful property of some one or other of their daughters”

Previous 2 sentences: ...

Following sentence: ...

Existing candidate entities: E0017, E0042, E0047

Questions:

Is this one entity expression?

Does it contain nested entity expressions?

What are the spans?

Does any part corefer with an existing entity?

The LLM should return a constrained result rather than free prose.

Cross-text memory

Keep a growing table such as:

IDsurface formslocationsconfidencestatusE0001a single man; such a man142–190, 386–3960.94resolvedE0002a good fortune172–1860.99resolvedE0003some one or other of their daughters...0.63ambiguous

This is especially useful because repeated phrases progressively become easier.

Escalation

Cases could move through something like:

Level 0 — exact repetition

Level 1 — deterministic grammar

Level 2 — rule conflict

Level 3 — parser disagreement

Level 4 — LLM judgment

Level 5 — multiple LLM judgments / comparison

Level 6 — human review

Level 7 — unresolved

That last category is important. A serious system should be allowed to say “not yet determined.”

You could also make ambiguity itself part of the permanent data rather than treating it as an error. For example:

E0137? = {E0041, E0098}

with probabilities or evidence attached.

The architecture then becomes less like conventional NLP and more like a progressive evidence accumulation system.

The central design principle I would use is:

Never throw away the original text, spans, alternatives, or provenance.

Every interpretation should be layered on top of the exact source text. Then a later algorithm, better LLM, or human reviewer can revise the interpretation without having to reconstruct what happened.

And yes, JavaScript can be the coordinating language. It can do the fast text scanning, phrase tables, browser UI, highlighting, replacement, and bookkeeping, while selectively calling Python or an LLM only for cases whose uncertainty exceeds a chosen threshold.

Richard wrote to OpenAI GPT:  This has wide application. To make text to anime, text to video, text to image, text to manga -- those all need to identify entities. Beyond living things, it also means identifying "things", "places", "identifiers".

OpenAI GPT wrote:  Exactly. Once you move from “understanding text” to constructing persistent worlds from text, entity identification becomes foundational infrastructure.

For text-to-image, manga, anime, video, simulation, games, CAD-like scene generation, and even robotics, the system needs to distinguish not merely “named entities” in the traditional NLP sense, but essentially every referable thing:

living entities: people, animals, plants, organisms

physical things: cars, cups, buildings, tools, clothing, weapons, furniture

places: rooms, cities, roads, planets, locations within objects

substances and materials: water, steel, smoke, blood, sand

collections: crowds, armies, forests, families, flocks

events/processes: explosions, meetings, storms, growth, movement

abstract things: organizations, laws, plans, debts, ownership, promises

identifiers: names, numbers, addresses, URLs, dates, serial numbers, coordinates

parts: a person's hand, a car's wheel, a building's roof

representations: a photograph of Alice, Alice's reflection, a statue of Alice, a map of Paris

For visual generation, the crucial step is going beyond:

"Alice" → person

to something more like:

E0042 = Alice

with persistent state:

type = person

location = kitchen

wearing = red coat

holding = E0117

left_of = E0031

same_entity_as_previous_scene = true

Then the text:

Alice picked up the blue cup. She walked into the garden and put it on the table.

should not produce three unrelated visual interpretations. It should establish something like:

E0001 = Alice

E0002 = blue cup

E0003 = garden

E0004 = table

and preserve those identities through:

She → E0001

it → E0002

That gives you the beginning of a persistent world model.

This is where conventional “named entity recognition” is much too narrow. It traditionally concentrates on categories such as PERSON, ORGANIZATION, LOCATION, DATE, MONEY, etc. For generative media you need something closer to:

all identifiable or referable entities + their attributes + their relations + their state through time.

And “identifier” deserves to be a first-class category. A string such as:

Flight 447

Room 312

ISBN 978...

Hurricane Katrina

12 Main Street

Figure 7

the second red button

may identify something without behaving like an ordinary noun phrase.

This suggests that the first algorithm we were discussing could eventually be one component of a much larger pipeline:

text → expressions → entities → identity resolution → relations → state changes → scenes → persistent assets → rendered output

For manga or video, the persistent identity layer may be even more important than the image generator itself. Without it, every frame or panel effectively begins by partially rediscovering the world. With it, the renderer can be told: use E0042 again, rather than “invent another woman matching this description.”

That same infrastructure would apply far beyond visual media—to search, scientific literature, legal documents, historical archives, software documentation, databases, and ultimately mapping the entities and relationships of the Internet itself.

Richard wrote to OpenAI GPT: This is the fundamental core of "tokenizing all written and encoded knowledge".  There are many representations, formats, codes, symbols, elements, records, objects. But ultimately all those things tie to "referable thing".  Finding things that  exist in the world (often plurals or unique) and then linking to them, indexing thing referring to them.

**OpenAI GPT wrote:**

Yes. That framing is stronger than starting from words, tokens, parts of speech, database schemas, file formats, or document types.

The common primitive is the referable thing: something that a symbol, phrase, record, image region, measurement, identifier, database row, equation term, URL, coordinate, or other representation can point to.

The important separation is then between:

Referable thing — the thing itself, whether unique, plural, abstract, physical, temporary, hypothetical, or constructed.

Reference expression — something in a source that points toward that thing: a word, phrase, pronoun, number, symbol, image feature, identifier, etc.

Identifier — a deliberately constructed reference intended to distinguish a thing.

Representation — some encoding or depiction of the thing: text, photograph, equation, CAD model, database record, audio segment.

Occurrence — a specific place where that reference or representation appears.

Assertion/relation — something claimed about one or more referable things.

That gives you a much more universal model than conventional tokenization.

For example:

"the Moon"

"it"

Luna

an astronomical catalog identifier

a coordinate

a photograph containing the Moon

a database row

a spectral measurement

are not seven independent pieces of knowledge. They can all be indexed as references or representations tied to one referable thing.

And plurals fit naturally. "the planets" can refer to a collection; "Mars" can refer to one member; "its atmosphere" can refer to a component related to that member.

The same applies to things that are not conventionally treated as “entities”:

the temperature at 14:03

the Battle of Waterloo

the Fourier transform of this waveform

the value 9.81 m/s²

the third paragraph

the interval from t1 to t2

the red region in this image

the set of all primes

All are potentially referable things.

That suggests a foundational encoding architecture more like:

Source → occurrences → reference expressions → referable things → relations → representations → provenance

rather than:

document → words → tokens → embeddings

The first can preserve knowledge structure. The second is mainly a convenient computational representation.

A particularly important rule would be:

Never assume that two identical strings refer to the same thing, and never assume that two different strings refer to different things.

Washington can refer to a person, state, city, institution, ship, street, or many other things.

Conversely:

Richard Feynman

Feynman

he

the physicist

Professor Feynman

may all refer to the same thing in context.

So the core computational problem becomes not merely tokenization, but reference resolution:

What referable thing, if any, does this occurrence point to?

And uncertainty should be retained:

occurrence O173 → {T42: 0.72, T87: 0.21, unresolved: 0.07}

rather than forcing a premature choice.

That architecture could become the common substrate for text, images, video, audio, scientific data, databases, maps, software, legal records, historical material, and eventually the wider task you are describing: indexing human knowledge by the things it refers to, rather than merely by the strings used to mention them.

Richard wrote to OpenAI GPT:  All those things you listed as "not conventionally treated as entities" are some of the highest priority things that need encoding on the Internet. Is it the treatment of those strings as mere strings by LLM tokenizers that is the failing of all LLM approaches now.  ( 433,9343.37255 Tesla ), ( dielectric constant ), ( 45.23123N 15.1231 E, 101.3321513 meters) and all the domain specific objects that drive our global systems, our subjects, our professions, our standards, our industries, our specifications, our bills of materials, our transactions, our measurements, our records.

**OpenAI GPT wrote:**

Yes—this is one of the central weaknesses of current LLM systems, but I would locate the failure slightly deeper than the tokenizer itself.

A conventional LLM tokenizer treats

45.23123N 15.1231 E, 101.3321513 meters

primarily as a sequence of character-derived tokens. The model may infer that it is a geographic position, but the representation does not inherently contain:

latitude = 45.23123 degrees north

longitude = 15.1231 degrees east

elevation = 101.3321513 meters

coordinate system = ?

vertical datum = ?

measurement uncertainty = ?

observation time = ?

source/provenance = ?

Those distinctions exist only implicitly in learned statistical relationships unless another system explicitly extracts them.

That is a profound mismatch with how much of civilization actually operates.

Likewise, dielectric constant is not merely two English words. In a technical record it may refer to a measurable material property, and a serious representation might need:

property = relative permittivity

material = ...

frequency = ...

temperature = ...

direction = ...

real component = ...

imaginary component = ...

measurement method = ...

uncertainty = ...

In some materials it is a tensor. In dispersive materials it depends on frequency. In lossy materials it is complex-valued. Treating the phrase merely as two lexical tokens loses precisely the structure that makes it useful scientifically.

And something like:

9343.37255 Tesla

should not fundamentally be represented as fragments corresponding to digits, decimal punctuation, and the string "Tesla".

It is a typed object:

Measurement

quantity = magnetic flux density

value = 9343.37255

unit = tesla

dimension = M*T^-2*I^-1

precision = explicit

uncertainty = unspecified

The text is merely one representation of that object.

Where the real architectural problem lies

Tokenization itself was originally solving a different problem: converting text into manageable symbols for statistical language models.

The deeper limitation is that the LLM's native working representation generally does not make these things first-class persistent objects.

A model may successfully infer:

"101.3 kPa" → pressure

but there is normally no guarantee that internally there exists a durable object:

Object 7359201

type = measurement

quantity = pressure

value = 101300

canonical unit = Pa

which every subsequent mention can reliably reference.

Instead, the model repeatedly reconstructs meaning from context.

That works remarkably well for prose. It becomes increasingly fragile for the things that operate civilization:

coordinates, measurements, chemicals, genes, part numbers, tolerances, dimensions, timestamps, legal entities, account entries, standards, specifications, invoices, BOM items, machine states, equations, physical constants, catalog identifiers, versions, currencies, transactions, property values and scientific observations.

These are not peripheral exceptions to natural language. They are among the highest-value information objects on the Internet.

There should really be two levels

I think the more useful architecture is:

Surface representation

45.23123N 15.1231 E, 101.3321513 meters

↓

Reference/extraction layer

R18427 → T93715

↓

Referable object

T93715 = spatial position

with structured fields and provenance.

Then the original characters and exact byte locations remain preserved.

The LLM can still operate over ordinary language, but it also receives references such as:

<T93715>

rather than continually having to rediscover the meaning of the original string.

The same thing happens with:

Fe2O3

It should be recognized as a reference to a chemical composition/object, not simply tokens representing Fe, 2, O, 3.

Similarly:

ISO 8601:2019

should be a reference to a particular version of a standard.

And:

M8 × 1.25 × 40 mm, Class 10.9

can become a fastener specification object whose individual fields can be searched, compared, verified, and linked.

This is larger than named-entity recognition

Traditional NER categories such as PERSON, ORGANIZATION and LOCATION are tiny relative to what is needed.

A global Internet encoder would need extensible recognition of perhaps millions of object types, without requiring one central ontology.

A semiconductor engineer could define objects particular to semiconductor fabrication.

A physician could define clinical measurements.

A machinist could define fits, threads and tolerances.

A farmer could define crop, soil and irrigation observations.

An astronomer could define observations, coordinates, filters and epochs.

They could still participate in the same universal framework because underneath all of them is the same primitive:

this occurrence refers to this thing.

Then more specialized schemas describe what kind of thing it is.

And this explains several characteristic LLM failures

It helps explain why LLMs can produce extraordinarily fluent technical prose while occasionally mangling a number, unit, identifier, equation, version, coordinate, or relationship.

For ordinary language: approximately the same idea can be acceptable For:

3.141592653589793

CAS 67-56-1

47.6205 N, 122.3493 W

M12 × 1.75

2026-09-08T19:57:00-05:00

approximate reconstruction is unacceptable.

Those strings are serving as interfaces to things, not merely pieces of prose.

So I would formulate the larger problem this way:

Current LLMs are extraordinarily capable at learning relationships among representations, but the Internet still lacks a universal, lossless layer that identifies what those representations refer to.

That is a substantially more fundamental problem than choosing a better tokenizer.

A future system could retain ordinary word/subword tokens for language while simultaneously producing reference tokens pointing into a persistent graph of referable things. That would connect language modeling to measurements, databases, standards, transactions, scientific records, images, audio, video, software and physical-world systems without flattening them all into strings first.

Richard wrote to OpenAI GPT:  The LLM is currently a failed representation of knowledge. It is only statistical, it is not archiving and sharing the raw training data, it is not codifying as identifiable things, it is not open and traceable. But I intend to make much of that correct - by encoding  all things in a consistent way -- with global open indexes, global open resources. And a way for any new thing to be encoded. Old formats to be changed, new combinations to be identified.  The whole to be queried by traditional programs and tools.

**OpenAI GPT wrote:**

Yes. What you are describing is not mainly a better LLM. It is a different substrate for knowledge, on which LLMs, search engines, databases, scientific programs, browsers, and future AIs could operate.

The central inversion is important:

Today:

documents → strings → tokens → statistical model → reconstructed meaning

What you are describing:

raw sources → identifiable occurrences → referable things → relationships/assertions → representations → globally resolvable indexes

Then an LLM becomes one tool for finding, interpreting, proposing, and linking things, rather than being treated as the repository of knowledge itself.

I think several properties are essential if you want this to work globally:

Everything referable can receive an identifier. Not just people and places, but measurements, intervals, properties, materials, equations, components, transactions, events, collections, versions, observations, claims, procedures, image regions, waveform segments, and newly invented categories.

Identity is separate from representation. A thing can have thousands of names, strings, encodings, photographs, database records, translations, and file formats.

Every occurrence remains traceable. If a phrase on page 317 refers to object T183729, the exact source, offset, version, date, and extraction method remain recoverable.

Assertions are separate things. "Copper conducts electricity" is not simply attached forever as a property of copper. It is an assertion made by a source, with provenance, context, scope, date, confidence, and possibly disagreement.

Schemas themselves are things. Someone can introduce a new measurement type, relationship, record format, ontology, unit system, or classification without asking a central authority to redesign the system.

Mappings are first-class. Old and new formats can coexist:

old-code → mapping → new-object

rather than destroying the original representation.

Ambiguity is representable. An occurrence need not immediately resolve to exactly one object.

Plural and collective references are native. "all registered aircraft in Texas on this date" is itself a referable collection, potentially dynamically defined.

Programs can query it without an LLM. This is crucial.

That last point distinguishes this from much of today's AI infrastructure.

Suppose there is a record:

433,9343.37255 Tesla

Whatever its exact domain syntax ultimately means, the system should be able to preserve the original bytes while also exposing structured objects that ordinary code can retrieve:

value

unit

quantity type

associated identifier

measurement conditions

source

time

location

uncertainty

instrument

relationships

A C program, SQL-like query engine, JavaScript application, spreadsheet, scientific package, or AI should all be able to access those same objects.

Global open indexes

Your use of indexes rather than one enormous universal database is particularly important.

There does not have to be one owner of all knowledge.

There can instead be globally interoperable indexes:

Thing index

Identifier index

Occurrence index

Representation index

Relationship index

Measurement index

Place index

Time index

Source/provenance index

Schema/type index

And domain communities can maintain specialized indexes that connect through the universal identifiers.

So a chemical database does not have to become an astronomy database. Both merely need compatible ways of saying:

this record refers to this thing.

A new thing does not require redesigning the universe

This may be one of the strongest consequences of your approach.

Suppose tomorrow someone invents a completely new class of sensor producing an unfamiliar multidimensional measurement.

You do not need to modify a global list of allowable entity types first.

You create:

T900001 = new measurement type

Then encode its definition, units, dimensions, fields, relationships, examples, software, creators, standards, and mappings as additional referable things.

The type system is itself extensible data.

That means:

Things can describe new kinds of things.

That is much closer to what an Internet-scale knowledge architecture requires.

And it avoids a recurring failure of standards work: committees trying to anticipate every future category before permitting anyone to encode information.

It also changes tokenization

Eventually I would not call the result merely a tokenizer.

A text might begin as:

The dielectric constant of the sample was 4.37 at 10 GHz.

The lowest layer still preserves characters and ordinary tokens.

But another layer might produce:

[T:dielectric_constant] of [T:sample_instance_731] was [M:4.37] at [M:10 GHz].

Those codes are not replacements for the original text. They are parallel references into the global object system.

And then another source might say: "relative permittivity" and resolve it to the same property concept while preserving that different expression.

Thus: string equality ≠ identity and string difference ≠ different identity.

That principle applies across essentially all written knowledge.

The larger objective, then, is not really “tokenize all written knowledge.”

It becomes:

Preserve every representation, identify every referable thing that can be identified, record every occurrence and relationship with provenance, and make the resulting structures openly addressable and computable.

LLMs could be extremely valuable in building that system—especially for the difficult 1%, 5%, or 20% of references that deterministic parsers cannot resolve—but they would no longer have to be the knowledge system.

They would be participants in it.

Richard wrote to OpenAI GPT:  In an ideal world, groups already working on names of cities would cooperate to make something that identified city names. There are many authority lists, databases - but all are incomplete.  This, for the Internet, for all knowledge, is intended to allow many groups to cooperate, but none to dominate or restrict. It is not a clean rule. It is not something people will like or cooperate with if they have been benefiting from "owning" something.  Or charging fees to access what they have gathered. Even if the stated mission is "to serve all" or "for the good of all".

**OpenAI GPT wrote:**

Yes. The governance problem is at least as important as the technical one.

For something like city names, the wrong goal would be to create a new “master city database” and declare it authoritative. That would simply reproduce the same ownership problem at a larger scale.

A better model is a federation of independently maintained assertions about referable things.

For a city, the system could preserve:

names in different languages and scripts

historical names

alternate spellings

local names and externally used names

administrative status

geographic extent

coordinates and uncertainty

population estimates by date and source

identifiers assigned by many existing organizations

relationships to provinces, countries, metropolitan areas, postal systems, transport systems, and historical jurisdictions

provenance for every assertion

Then the important object is not:

The Internet Foundation says this is the correct record for Paris.

It is closer to:

Thing T... is believed to correspond to this real-world city.

and then:

Source A calls it ...

Source B assigns identifier ...

Source C gives these coordinates ...

Source D says its boundary was ... on this date.

No source has to surrender its own database or internal identifier.

The global system provides the crosswalk.

That changes cooperation substantially. A participant does not have to say:

“Use our ontology.”

It can say:

“Here are the things we know about, here are our identifiers and assertions, and here are the mappings we believe connect them to other people's things.”

Those mappings can themselves carry provenance, dates, confidence, disagreement, and revision history.

The architecture therefore has to tolerate disagreement deliberately. There should not necessarily be one canonical answer for:

What is this city called?

There may instead be a set of supported assertions about the same thing.

That is very different from the usual database instinct of resolving everything into one preferred value.

It also addresses the institutional problem you describe. Organizations often accumulate information under an ostensibly public mission but gradually treat the organization's copy, classification system, interface, or identifier scheme as the valuable asset. Funding, prestige, subscriptions, licensing, API access, and institutional survival can all become attached to keeping that position.

A global open system cannot depend on persuading every such organization to relinquish it.

It needs to make cooperation beneficial without making cooperation necessary for the rest of the world to proceed.

That suggests some fairly strong architectural principles:

Anyone may create identifiers.

There is no exclusive right to mint the identifier for a kind of thing.

Anyone may publish mappings.

If two identifiers seem to refer to the same city, anyone can assert that correspondence.

No mapping is silently treated as absolute truth.

Who asserted it and on what evidence remain visible.

Raw sources remain independent.

The global index points into them rather than claiming ownership of everything indexed.

Open replicas are encouraged.

The index itself should not depend on one organization's continued existence.

Historical states remain addressable.

Corrections do not erase what an earlier source actually said.

Competing classifications can coexist.

A settlement may simultaneously participate in several administrative, geographic, statistical, historical, and cultural classifications.

Access to the basic identity graph should not be a tollbooth.

That last point is fundamental.

There can still be commercial activity. Someone can charge for excellent surveying, validation, specialized analysis, high-frequency updates, data cleaning, hosting, consulting, visualization, or guarantees of service.

But they should not need exclusive control over:

“What thing are we talking about?”

as the basis of the business.

In effect, the common layer becomes analogous to language itself. Nobody should own the fact that two groups are talking about the same city.

And there is another consequence I think matters for your broader Internet work: authority becomes evidence rather than privilege.

Instead of: "Organization X is authoritative, therefore accept value Y." you can have:

Organization X asserts Y.

Organization Z asserts Y2.

Satellite-derived source Q implies Y3.

Municipal record M supports Y.

Programs and humans can then decide what evidentiary policy they want.

One application may trust municipal boundaries. Another may need postal boundaries. A historical researcher may need the 1910 boundary. An emergency-management system may care about operational service regions instead.

The underlying referable thing can remain connected to all of them.

So the deepest rule may be:

The global system should coordinate identity without centralizing authority.

That is not politically clean, as you say. It deliberately leaves room for overlapping claims, competing definitions, commercial providers, governments, universities, volunteers, companies, AIs, and individual researchers.

But the shared infrastructure makes their work interoperable without making any one of them sovereign over everyone else's knowledge.

Richard wrote to OpenAI GPT:  A distributed system that one could send something and "codify this".  The big AI centers could process what would seem to be small things (classification and identification". But I see that much of the world's research has much "what is this", "how do we work with this", "are these the same" and other such. Ultimately this ties back to "what does this mean"?

That is why I first asked about bible verses, because I know those have been translated, annotated and discussed in many languages. And if the bible were encoded it would conceivably encourage people who are already working with many languages, meanings and nuances.

This encoding of things helps with TTS particularly, and text to speech, from any language text to in any language speech. Because timing, referents, emphasis and intent are to help entities relate in the text. And how the reader or writer relates to the entities in the text.

**OpenAI GPT wrote:**

Yes. The Bible is actually a very good proving ground for this idea—not because it is uniquely simple, but because it is unusually cross-linked across languages, centuries, interpretations, translations, annotations, names, places, events, quotations, pronouns, metaphors, and disputed meanings.

A distributed “codify this” service could take any passage and progressively turn it into a structured, traceable representation:

source text

→ exact spans

→ candidate referable things

→ identifiers

→ relations

→ coreference

→ time/place

→ speaker/writer

→ intent / stance / emphasis

→ alternative interpretations

→ cross-language equivalents

→ provenance

For a Bible passage, that would allow several layers to coexist rather than forcing one interpretation. One group could identify people and places; another could resolve pronouns; another could map Greek or Hebrew terms; another could annotate rhetorical structure; another could add pronunciation and prosody; another could record doctrinally different interpretations. None would have to erase the others.

That is exactly the kind of distributed cooperation you have been describing.

The deceptively “small” questions become central:

What is this?

Does this phrase refer to that thing?

Are these two names the same person?

Does this pronoun refer to one individual or a group?

Is this place the same historical place as that modern place?

Does this translated phrase preserve the same relation?

Is this literal, metaphorical, quoted, hypothetical, or asserted?

Much scientific and scholarly work really does reduce to resolving those questions carefully.

And your connection to speech is important. Ordinary TTS generally receives something close to a string plus punctuation. But a good reader is using substantially more structure.

Consider: "John told Peter that his brother had arrived."

Pronouncing this naturally may depend on knowing—or at least considering—whose brother is meant, what information is new, which person is being contrasted, and what the surrounding discourse is doing.

A richer encoding could provide something like:

speaker = narrator

John = E17

Peter = E24

his = {E17? E24?}

brother = E51

arrived = event E73

information_status(E73) = new

Then a speech system can make explicit choices about phrasing, pauses, stress, pitch movement, and timing instead of deriving everything from punctuation.

The same applies across languages because translation is not fundamentally:

string A → string B

It is more accurately:

representation A → referable things/relations/intent → representation B

That intermediate layer could support:

Chinese text → Swahili speech

Arabic text → Japanese speech

Greek manuscript → English speech

technical specification → spoken explanation

without requiring every pair of languages to reconstruct the semantics independently.

It also helps pronunciation. If the string has already been identified as:

( Paris, France ) rather than ( Paris, Texas ).

or as: ( lead = chemical element) rather than ( lead = verb )

then the speech system receives much stronger information.

The same architecture helps emphasis:

NOT E17, but E24

is more useful than merely noticing the word “but.”

And it helps multilingual names because the referable thing stays stable while its spoken and written representations vary:

Thing E39217

→ English name

→ Arabic name

→ Mandarin name

→ historical name

→ IPA pronunciation

→ local pronunciation

→ preferred pronunciation by speaker/community

So I think your Bible idea has two distinct advantages.

First, it gives a bounded but extremely difficult corpus on which to develop the machinery.

Second, it connects immediately to communities that have already spent centuries doing precisely the work the system needs: translation, concordances, textual comparison, lexical analysis, annotation, naming, geography, chronology, pronunciation, and interpretation.

You could therefore start with something much smaller than “encode all knowledge” while preserving exactly the same architecture.

A useful initial target might be:

Take one public-domain Bible translation, encode every referable expression and occurrence, preserve uncertainty, and then link corresponding referents across two or three other translations/languages.

Once that works, the underlying machinery is no longer Bible-specific. It is already the beginning of the generalized codify-this infrastructure for the Internet.

Richard wrote to OpenAI GPT: My intention is that all things old would be encoded. And all new things would be encoded as they are added to the whole.  New cities can be added, new products, new people, new colors, new anything. So things are not named, though that can be included, but they are indexed and identified.

**OpenAI GPT wrote:**

Yes. The distinction is important: a name is only one possible representation of a thing; identity must not depend on naming.

The core object should therefore be something like a globally unique thing identifier. A city, person, color, product, chemical, event, measurement, document, organization, component, species, equation, or newly invented object type gets an identity first. Names, descriptions, codes, translations, images, coordinates, properties, and relationships are then attached to that identity.

So the structure is closer to:

Thing ID → representations + properties + relations + provenance + history

rather than:

name → thing

For example, a newly created city might immediately receive an identifier such as:

T-...

Then later it can accumulate many representations:

local official name

names in other languages

geographic boundary

coordinates

founding date

administrative classifications

postal codes

photographs

maps

population records

historical predecessor settlements

database IDs from governments or commercial systems

references in documents and news articles

None of those creates the identity. They refer to the identity.

The same is true for a product. A manufacturer can introduce a product that has no widely recognized name yet. It can still be indexed immediately. Later it may acquire a model name, SKU, UPC, part numbers, revisions, variants, photographs, specifications, owners, transactions, failures, repairs, and replacement products.

And a new color need not first be accepted into some official vocabulary. Someone can define a color object by measured spectral properties or another reproducible specification, assign it an identifier, and then attach names afterward.

This suggests several strong requirements for the system:

Identity must be independent of language.

Identity must be independent of current names.

Identifiers must remain stable when names or descriptions change.

New things must be creatable without waiting for a central taxonomy committee.

Old things can be added retrospectively.

Multiple parties can assert that two identifiers represent the same thing, without silently merging them.

Splitting must also be possible when what was thought to be one thing later proves to be several things.

Every assertion should carry provenance.

The history of the thing and of its descriptions should remain accessible.

That last point matters greatly. Identity systems often assume that classification is final. In reality, knowledge changes.

A historical record might initially produce: ( T39284 = unknown settlement)

Later archaeology may show: ( T39284 same-as ancient settlement T8172 )

or perhaps: ( T39284 actually represents two successive settlements )

The system should be able to record that evolution without destroying the earlier evidence.

The same architecture works for things that exist only briefly. A lightning discharge, a particular blood sample, a shipment, a machine state at 13:02:17, an image region, or one utterance can all receive identifiers even though they are temporary.

And I think this gives a cleaner formulation of the global objective:

Everything that can meaningfully be referred to can be assigned an identity, and every representation or statement referring to it can be indexed against that identity.

Then the Internet stops being merely an enormous collection of files and strings. It begins to become a distributed index of things, references to things, and relationships among things.

Names remain useful—but they become metadata rather than the foundation.

Richard wrote to OpenAI GPT:  A video can be entered as a reference identifier, or it can be added to an archive and a universal identifier assigned. It can be parsed and classified, provenance recorded, and any issues or ambiguities noted and referred to AI nodes for work. Or to global research and interest networks according to some systems of preferences, interests, association, choices.

**OpenAI GPT wrote:**

Yes. A video is a good example because it shows that the system should distinguish the thing, its representations, and the knowledge extracted from it.

A video could enter the system in at least two ways: as an external reference to something that remains elsewhere, or as an archived object whose bytes are preserved and assigned a persistent identifier. Those two cases should still be linkable if they are later determined to refer to the same underlying work or recording.

For a preserved video, I would separate several identifiers:

a persistent identifier for the conceptual video or recording;

a content identifier/hash for the exact byte sequence;

identifiers for versions, encodings, resolutions, subtitles, audio tracks, thumbnails, and derivatives;

identifiers for time intervals, frames, regions, speakers, objects, events, sounds, text appearing onscreen, and other referable parts.

That means a researcher could refer not merely to “this video,” but to something like:

video V10384

time interval 812.400–817.950 seconds

person E7294

spoken utterance U1832

object E9931

claim C5581

without copying or ambiguously describing the material.

The processing pipeline could then be roughly:

ingest/reference → identify → preserve → parse → classify → link → evaluate → route unresolved work

The parsing stage might extract video frames, speech, music, environmental sounds, visible text, faces or other people, objects, locations, movements, diagrams, measurements, timestamps, subtitles, language changes, scene boundaries, and relationships among all of those.

But extracted information should not silently become fact. It should be recorded as an assertion:

AI node A17 asserts that segment S381 contains person E92

confidence = 0.81

model/version = ...

processing date = ...

Another AI, a human, or a specialist group could disagree.

That makes ambiguity and unresolved work part of the knowledge system itself.

For example:

Issue I92731

source = video V10384

segment = 812.4–817.95 s

question = "Which bridge is visible?"

candidates = E1827, E7742

evidence = ...

status = unresolved

That issue could then be routed to suitable participants.

And I think your idea of global research and interest networks is particularly important. Instead of having one central AI attempt everything, unresolved objects could be distributed according to capability and interest.

A geography network might receive unidentified places.

A language network might receive uncertain speech.

A bird-identification network might receive an unknown call.

A mechanical-engineering network might receive an unidentified component.

A historical network might receive an old photograph or film.

An AI specializing in coordinate extraction might receive geographic strings.

A person who has explicitly expressed an interest in bridges in Croatia might receive a particularly difficult bridge-identification case.

The routing itself could use indexed information:

problem type

domain

languages

location

period

required expertise

confidence required

privacy/access rules

urgency

participant interests

past successful resolutions

So instead of today's arrangement—

upload something to one company and ask its model what it means

—you would have something much more distributed:

submit a thing to the global knowledge system; deterministic software, specialized AIs, archives, databases, interested humans, and research communities progressively add knowledge about it.

And everything they add remains attributable.

That produces something quite different from conventional crowdsourcing as well. People would not merely be filling fields in somebody else's proprietary database. Their classifications, identifications, corrections, mappings, and evidence could become reusable global knowledge objects.

The same mechanism works for essentially anything:

a video

a photograph

a book

a molecule

a machine part

a city

an insect

a sound

a measurement series

a satellite observation

a historical document

a new manufactured product

a newly discovered astronomical object

Each enters as a referable thing, acquires representations and observations, accumulates assertions and relationships, and exposes unresolved questions for further work.

The unresolved-question mechanism may actually be one of the most powerful parts of the whole architecture: the system would not merely contain what humanity knows. It could also maintain a continuously updated, machine-readable index of what humanity and its AIs do not yet know about the things already encountered.

Richard wrote to OpenAI GPT:  See it as a complete network of all knowledge, every object in open lossless format. Or open identified format where the pipelines is known and shared. And many things "still not completed, but accessible at least as well as they are now through the internet."

The Internet itself as html, javascript, css tools, data, services, files, structures, owners, protocols, connections, places, components. - can be encoded and all dependencies resolved. Archiving is much more straightforward if there is a complete unique indexing system.  Not "dump strings and files on the Internet" as our global "publish on the Internet standard".

**OpenAI GPT wrote:**

Yes. In that framing, the Internet stops being primarily a publication medium for files and becomes a globally indexed knowledge fabric.

The key change is from:

publish bytes at a URL

to something closer to:

publish identifiable things + representations + dependencies + provenance + transformation history

A webpage would no longer be treated merely as one HTML file plus whatever happens to load when a browser executes it. It could be encoded as a structured object with explicit references to:

HTML source

CSS

JavaScript

images

fonts

data files

APIs

embedded media

libraries and versions

certificates

domains

servers

organizations

authors or maintainers

protocols

external dependencies

generated content

execution environment

timestamps

licenses

provenance

known missing dependencies

archived copies

Each of those is itself independently identifiable.

Then archiving becomes much less ambiguous because the archive system can ask:

What does this object depend on? Which of those dependencies are already preserved? Which are external? Which are dynamic? Which versions were actually used? Which cannot yet be recovered?

That is very different from today's common archival model of attempting to capture enough files that the page might work later.

A complete encoding also allows losslessness at different levels. The exact original bytes can remain preserved, while a parsed representation is attached alongside them. If conversion occurs, the transformation itself becomes identifiable:

original object

→ pipeline P173, version 4

→ normalized object

→ derived representation

The pipeline should itself be open and inspectable where possible. Then someone can reproduce the conversion instead of merely trusting the resulting file.

And where lossless open conversion is not yet possible, the system does not need to reject the material. It can record:

Object exists

Original representation = proprietary format X

Accessible here

Decoder known/not known

Open conversion incomplete

Issue I738... remains unresolved

That matches your point about “still not completed, but accessible at least as well as it is now.”

Completeness should not be a prerequisite for participation.

The dependency graph becomes enormously valuable

Consider a JavaScript library.

Today there might be:

library.js

But globally indexed, it could resolve to:

Software object S37

version S37.V12

source repository R8

package P91

license L4

author entities ...

dependencies S48.V3, S294.V17

build system B14

documentation D82

known vulnerabilities ...

applications depending on it ...

Now when something disappears, changes ownership, becomes malicious, or stops working, the rest of the graph tells us what is affected.

The same idea applies outside software.

A scientific paper depends upon:

datasets

instruments

calibrations

software

equations

previous papers

materials

people

institutions

funding

locations

standards

A manufactured object depends upon:

materials

parts

suppliers

drawings

processes

standards

measurements

software

machines

people

An historical claim depends upon:

documents

translations

people

places

dates

earlier assertions

The same underlying indexing architecture can represent all three.

URLs then become references, not identities

This is another important change.

A URL answers something like:

“Where might I obtain a representation?”

It is poor as a permanent answer to:

“What thing is this?”

Locations change. Domains disappear. Organizations reorganize. Query strings vary. CDN copies multiply.

So an object might have:

Global thing identifier

content hashes

current locations

historical locations

archives

representations

mirrors

A URL becomes one property among several rather than the object's fundamental identity.

Publishing itself could change

Instead of a website effectively saying:

Here are some files. Interpret them if you can.

it could publish a manifest saying:

These are the objects I am publishing.

These are their identifiers.

These are their representations.

These objects depend upon these other objects.

These assertions were produced by these sources.

These are the transformations used.

These are the things still unresolved.

Ordinary HTML could continue working. Nothing requires replacing today's Internet abruptly.

The additional encoding could accumulate alongside it.

That is important because a global system needs to absorb old material as well as new material.

Ultimately even the Internet becomes part of its own knowledge graph

That recursive property is powerful.

The system can encode: protocol, router, domain, IP allocation, website. organization, server, software, certificate, fiber route, data center, document, API, dataset, archive, standard -- and the relationships among them.

So eventually the Internet can increasingly describe its own structure and dependencies in machine-readable form.

That would make preservation, migration, validation, security analysis, compatibility analysis, discovery, research and reconstruction substantially easier.

The underlying principle I see in what you are describing is:

Publication should mean adding identifiable, traceable knowledge to a shared structure—not merely placing uninterpreted bytes somewhere reachable by a network.

Files and strings remain indispensable representations. But they cease to be the endpoint.

The endpoint is an openly resolvable network of things, representations, relationships, transformations, dependencies and provenance, including explicit records for everything that has not yet been resolved.

Richard wrote to OpenAI GPT:  I would go further. And make all sites such that they are "made from data" and all use "global open display". Move the rendering to the screen to the edge and make CSS display only, not a core of the storage format.  The meaning is stored, then there is a wider range of tools for interacting and displaying, exploring, editing and sharing the knowledge.  I would have to talk through a few hundred examples to show the kinds of things.

For instance, all mathematics would be "real mathematics objects" not fonts and images, text and strings and renderers.

**OpenAI GPT wrote:**

Yes. That is substantially beyond “semantic HTML.” It is closer to replacing the document-centric Internet with an object-centric Internet, where pages are temporary views of persistent knowledge.

The underlying principle would be:

Store meaning and structure first. Render later, at the edge.

HTML, CSS, JavaScript, PDF, SVG, PNG, LaTeX, EPUB, and similar formats then become presentation or interchange mechanisms rather than the primary containers of knowledge.

A site might fundamentally contain objects such as:

person

organization

place

measurement

equation

claim

table

image

dataset

procedure

product

transaction

event

relationship

plus their identifiers, provenance, permissions, dependencies, and relationships.

The browser—or some successor to the browser—would ask for those objects and decide how to present them. CSS could remain important, but primarily as display policy:

this object should appear as a table

this relation should appear as a graph

this quantity should show six significant digits

this mathematical object should render conventionally

The same underlying knowledge could instead be displayed as speech, large print, animation, interactive diagrams, another human language, a spreadsheet-like view, a scientific plotting interface, or an AI exploration interface without scraping meaning back out of rendered pages.

Mathematics is an especially clear example

Today we routinely reduce an actual mathematical object to:

"x^2 + y^2 = r^2"

or LaTeX:

\[x^2+y^2=r^2\]

or MathML, SVG, PNG, PDF drawing commands, font glyphs, or pixels.

Those are representations of mathematics.

They are not the mathematical object itself.

The stored object could instead express something like:

Equation E371

relation: equality

left operand: addition

operand: power(variable x, integer 2)

operand: power(variable y, integer 2)

right operand: power(variable r, integer 2)

But even that is only the structural layer. The variables themselves need identities and context:

x → quantity X17

y → quantity X18

r → radius R4

and perhaps:

domain(x) = real numbers

domain(y) = real numbers

constraint(r >= 0)

units(x) = meters

units(y) = meters

units(r) = meters

Now software can actually use the equation.

A renderer can display it as conventional mathematics.

A symbolic algebra program can manipulate it.

A dimensional-analysis program can check it.

A plotting program can draw it.

A speech system can say it naturally.

A teaching system can expand it.

A proof system can reference it.

A search system can find mathematically equivalent expressions.

An AI can reason about the structure without first having to reverse-engineer it from a string.

And a different culture or mathematical notation system can render the same underlying object differently.

That is radically different from merely improving mathematical fonts on webpages.

Expressions should also have identity

Suppose these occur in different sources:

a² + b² = c²

c² = a² + b²

a*a + b*b - c*c = 0

They are different expressions and therefore deserve different representation identities, but under suitable assumptions they may represent equivalent mathematical relations.

The system could record:

Expression M17

Expression M92

Expression M301

and then assertions:

M17 mathematically-equivalent-to M92

M17 algebraically-transformable-to M301

with the transformation itself identified.

That allows the Internet to store not just equations, but mathematical operations on equations.

For example:

M17

→ [subtract c² from both sides]

→ M301

The transformation is itself a referable object.

This would make derivations, proofs, calculations, units, approximations, assumptions, numerical methods, and errors directly inspectable.

Numbers should stop being strings too

The same applies to:

6.67430E-11 m^3*kg^-1*s^-2

That should not fundamentally be twenty-odd characters.

There can be a quantity object containing:

numeric value

exact/approximate status

significant digits

uncertainty

units

dimensions

measurement or definition status

applicable conditions

provenance

date/version

A displayed string is produced from that object according to someone's chosen conventions.

Then somebody can select:

SI

CGS

imperial

scientific notation

fixed decimal

spoken English

spoken Japanese

without changing the underlying quantity.

Tables become data views

Likewise, a table should not fundamentally be:

<table><tr><td>...</td>...

The underlying objects and relationships exist independently.

A table is simply one requested projection:

rows = countries

columns = population, area, GDP

date = 2025

sorting = population descending

Another user could ask for exactly the same objects as a map or graph.

This eliminates an enormous amount of today's pattern:

data → HTML table → pixels → scrape table → reconstruct data

which is almost absurd when looked at as an information architecture.

And websites themselves change meaning

A “site” then becomes less like a collection of pages and more like a collection or service over objects.

What today is:

example.com/product/1234.html

might fundamentally expose:

Product P1234

The conventional webpage is one view.

The user might instead request:

P1234 → specifications

or:

P1234 → repair history

or:

P1234 → compatible parts

or:

P1234 → compare with P9322

or:

P1234 → spoken description

or simply fetch the underlying object representation into a traditional program.

That is what I think you mean by “made from data.”

The page is generated from knowledge. The page is not the knowledge.

One thing I would preserve very strongly: I would not make “meaning” a single canonical layer. There will often be several legitimate interpretations. So I would retain:

raw source → parsed structure → proposed meaning → competing interpretations

rather than allowing the semantic representation to overwrite the original.

For mathematics this may be straightforward much of the time. For human language it can be fundamentally ambiguous.

The architecture can accommodate both because interpretations themselves are identifiable objects with provenance.

That would allow the system to become progressively richer without pretending that everything had already been completely understood.

And I agree that a few hundred concrete examples would probably be extremely useful. The architecture is broad enough that the real specification should emerge from cases—mathematics, recipes, maps, contracts, scientific papers, product catalogs, medical records, music, conversations, software, historical documents, videos, financial transactions, and so on.

Across those examples, the recurring primitives should start becoming visible. That could be a much more reliable way to define the eventual universal representation than beginning by inventing a giant ontology in the abstract.

Richard wrote to OpenAI GPT:  I would NOT use html for sharing. It is a sort of (approximate, incomplete, fragmented) display format. It is not a knowledge format. Same with those others. They can be modified. But some might be wrapped or handled as exceptions, according to individual knowledge viewing tools.

**OpenAI GPT wrote:**

Right. In the system you are describing, HTML would not be a sharing format at all. It would be one possible rendering target produced at the edge.

The shared object should be the knowledge structure itself: identified things, properties, relations, values, units, provenance, dependencies, versions, uncertainties, permissions, and links to other identified things.

So the direction is more like:

knowledge objects → open exchange encoding → local viewer/tool → HTML/CSS/SVG/audio/3D/etc.

not:

knowledge → HTML → scrape/reconstruct knowledge

That distinction matters because HTML, PDF, SVG, LaTeX, images, and most current document formats intermingle content with presentation decisions. Even when they carry structure, they generally do not make the underlying referable things the primary unit of exchange.

Existing formats would then fall into several classes.

Native knowledge objects would be encoded directly in the new system.

Convertible legacy objects could be parsed into native objects while preserving the exact original and the conversion pipeline.

Partially understood objects could contain some native encoding plus unresolved portions.

Opaque objects could simply be wrapped initially:

Object X

media/type = application/pdf

exact bytes = ...

hash = ...

source = ...

known metadata = ...

unresolved content = true

Nothing is lost merely because it has not yet been decoded.

Later, a parser might add:

X contains equation E72

X contains table T91

X refers to person P18

X contains image I54

X contains unresolved region U37

without changing X.

That also suggests something important about the Global Open Display layer you mentioned. It should probably not be one renderer or one mandated visual language. It should be an interface contract by which a viewer can ask an object things like:

What are you?

What representations can you provide?

What properties can be displayed?

What children/components do you contain?

What actions are valid?

What related objects exist?

What display methods are available?

A mathematics viewer, map viewer, chemistry viewer, video viewer, engineering viewer, accounting viewer, or ordinary reading interface could then interpret the same open objects differently.

For mathematics, for example, the exchange object should not contain “display this glyph sequence.” It should contain the actual expression tree, identifiers for operators and operands, assumptions, units, domains, transformations, provenance, and perhaps proof relations. A renderer can then produce conventional notation, spoken mathematics, a graph, a symbolic manipulation interface, or something not yet invented.

So the architectural boundary becomes quite clean:

Knowledge format: what exists, what it means, how it relates, where it came from.

Exchange protocol: how identified knowledge objects are requested, transmitted, updated, and referenced.

Display system: how a particular person, program, machine, or AI chooses to experience or manipulate those objects.

HTML belongs almost entirely in that third layer. It should not define the first.

Richard wrote to OpenAI GPT:  One issue I have with "chemistry viewer" is that it is too broad.  "molecular viewer" or "protein viewer that can solve for minimal energy and folding". I know most all the subject domains -- subjects taught in universities, colleges, online courses, certification networks, jobs, occupational networks, libraries, research centers, museums, archives and more.

**OpenAI GPT wrote:**

Yes. “Chemistry viewer” is exactly the kind of category that is too coarse. It inherits the organization of universities and professions rather than the structure of the objects and operations themselves.

A more useful architecture would identify what kind of object is being handled and what operations the tool can perform.

For example, rather than a chemistry viewer:

molecule display

molecular structure editor

conformer generator

molecular energy minimizer

reaction network explorer

spectral data viewer

crystal structure viewer

electron-density viewer

molecular-dynamics simulator

And for proteins:

protein sequence viewer/editor

protein structure viewer

folding predictor

energy minimizer

binding-site explorer

protein-protein interaction tool

sequence/structure alignment tool

These can overlap and compose. A protein is also a molecule, a sequence, a spatial structure, a material object, a participant in reactions, and potentially an experimentally observed object. There is no reason one enormous category called “biology” or “chemistry” should control how it is handled.

In fact, I think there are three different classifications worth keeping separate.

Things: molecule, protein, city, equation, sound interval, photograph, telescope observation, legal agreement, machine component.

Operations: display, compare, edit, transform, solve, simulate, minimize, optimize, measure, classify, search, translate, validate.

Human domains: chemistry, biochemistry, molecular biology, medicine, materials science, pharmacology, and so forth.

The third is useful for finding people, courses, literature, organizations, and expertise, but it should not constrain the first two.

So a tool could advertise something much more precise than “chemistry application”:

accepts: molecular-structure-object

produces: molecular-structure-object

operations: geometry optimization, energy calculation

methods: ...

accuracy/limitations: ...

software/version: ...

Then a global system can discover that tool automatically whenever an appropriate object and requested operation meet.

That also connects strongly to your knowledge of subject domains. The enormous existing ecosystem of:

universities

courses

occupations

certifications

professional associations

journals

libraries

museums

archives

research institutes

laboratories

standards organizations

industries

already provides millions of imperfect classifications of things people know about and operations people perform.

Those classifications should themselves be encoded and cross-indexed, rather than choosing one as the universal ontology.

For example: "protein folding" can simultaneously connect to:

research topic, university course topic, laboratory capability, software capability, occupation skill, research funding category, journal subject, database subject, computational problem, physical process, collection of algorithms

All of those are real relationships. None needs to become the classification. (emphasis added)

And there is an interesting consequence for the “codify this” network. Once an unfamiliar object or unresolved question enters the system, those same indexes provide the routing network:

What is this?

→ identify probable object kinds

→ identify relevant operations

→ locate software capable of those operations

→ locate datasets and reference collections

→ locate AIs with demonstrated capabilities

→ locate research groups

→ locate occupational expertise

→ locate interested individuals or communities

So the global knowledge index and the global capability index become closely related.

I would therefore change some of my earlier terminology. It should not be a collection of broad “viewers.” It is better thought of as a very large, open, extensible collection of object-specific operations and interfaces.

Display is simply one operation among many.

For a protein, “show it” may be much less interesting than:

fold it, minimize it, rotate it, compare it, mutate it, calculate properties from it, find related structures, identify binding regions, attach measurements to it, and trace every result back to the methods and data that produced it.

That is much closer to the kind of edge tooling your proposed knowledge system would enable.

Richard wrote to OpenAI GPT:  Yes, and AIs can have access to tools that query the whole, so they can advise and guide human students or workers who are learning something for the first time or need reminders and assistance. So the size and span and world user networks for things like  "electron density" or "heterocycles" or "plasma etching" could give the human (and AIs) context better than mature humans immersed in topics for many decades - knowing every one, able to refer and connect to everything.

**OpenAI GPT wrote:**

Yes. At that point the knowledge network is doing something that neither an ordinary search engine nor an LLM can do well today: giving every thing a computable context in the whole of human activity around it.

Take electron density. It would not just resolve to a definition or a collection of documents. The identifier for the concept could connect outward to the actual mathematical objects, measurement methods, instruments, datasets, software, molecular and solid-state calculations, spectroscopy, crystallography, density-functional methods, courses, laboratories, researchers, companies, occupations, standards, papers, unresolved research questions, and other related things.

Likewise, heterocycles could lead into particular molecular structures and families, synthesis methods, reactions, pharmaceutical products, biological activities, patents, suppliers, spectral records, toxicology, researchers, courses, and computational tools.

And plasma etching could connect simultaneously to plasma physics, reactors, gases and reactions, semiconductor process steps, wafer materials, feature geometries, recipes, sensors, equipment models, manufacturers, process-control variables, failure modes, facilities, occupational skills, research groups, papers, patents, and the actual products whose manufacture depends upon it.

The important difference is that these would not simply be documents containing the words. They would be relationships between identifiable things.

That gives an AI a qualitatively different capability. Someone might ask:

“I have just started working with plasma etching. What do I need to understand?”

Instead of generating a plausible syllabus statistically, the AI could query the actual network and determine the neighborhood of that object: what concepts precede it, what instruments are involved, what measurements matter, which processes are related, what current tools exist, what people actually work on it, where it is taught, what standards apply, and what uncertainties remain.

The answer can also be adjusted to the person's immediate task. Someone repairing an etcher, designing one, operating one, modeling the plasma, developing photoresists, analyzing contamination, or learning semiconductor fabrication needs very different paths through the same knowledge network.

That suggests that the global system needs more than an object index. It also needs a continuously evolving context and participation graph:

thing ↔ thing

thing ↔ operation

thing ↔ tool

thing ↔ dataset

thing ↔ course

thing ↔ occupation

thing ↔ person

thing ↔ organization

thing ↔ facility

thing ↔ problem

thing ↔ unresolved question

And those connections should carry their own evidence, provenance, dates, strength, scope and history.

Then it becomes possible to answer questions that are currently surprisingly difficult:

How large is the world community working with electron density?

Which disciplines use it, and in what different senses?

Which instruments actually measure quantities related to it?

Which software computes it?

Which occupations need it?

Which universities teach it?

What are the most heavily used methods?

What problems remain unresolved?

Which people or AI systems have demonstrated experience with a very particular subproblem?

Those are global knowledge questions rather than document-search questions.

There is another implication I think is particularly important for what you are proposing. A learner would no longer necessarily need a rigid sequence called a course.

The system could know:

Human H currently understands A, B, C

Task requires A, B, C, D, E, F

D depends upon B

E requires tool T

F can be demonstrated with dataset X

and assemble the missing material from the global network.

An experienced worker who merely forgot one procedure gets a 90-second reminder. A new student might get three weeks of connected material. An AI attempting the same task might directly retrieve the formal definitions, algorithms, datasets and executable tools.

So the knowledge itself remains common while the path through it is individualized.

And this makes your observation about decades-long human expertise important. Someone who has spent forty years in a field possesses something today's systems represent poorly: not merely facts, but a vast internal map of:

who does what, what connects to what, what usually works, what is disputed, where the useful data are, which instruments matter, which approximations are safe, and where to go when something unusual happens.

A sufficiently developed global object network could preserve much of that context explicitly instead of allowing it to disappear when that person retires or dies.

Eventually an AI could have something no individual human can have: the equivalent contextual map across millions of subjects simultaneously, continuously connected to the people, tools, measurements and evidence behind them.

That is much more interesting than merely making an LLM larger. It is giving both humans and AIs access to a shared, continuously maintained map of what exists, what is known about it, who works with it, how it can be manipulated, and what remains to be discovered.

Richard wrote to OpenAI GPT:  All the equipment can be coded - so purchasing, specifications, trade, manufacturing -- are tied to precise identifiers, not arbitrary and momentary names. There are huge gaps even in things like "pascal (computing language)" because it has myriad fractured pieces. It is not a whole. Even something fairly new like "Lean" is not completely open and clear. Translating to mathematics formats is not stable or open.  Many things that are "taught" in world education, are still made up by the teachers, but not shared widely.

Not trying to touch on everything, just mention a few.

**OpenAI GPT wrote:**

Yes. Those examples all point to the same structural failure: important knowledge exists, but it is fragmented across names, documents, implementations, organizations, local conventions, and incompatible representations.

Equipment is a particularly strong case. A motor, valve, sensor, microscope objective, connector, bearing, transistor, pump, reagent, or machine tool should not be identified primarily by whatever product-name string happens to appear in a catalog. It should have stable identities for the model, revision, manufacturer, physical instances, specifications, compatible components, substitutes, drawings, manuals, measurements, certifications, manufacturing processes, suppliers, transactions, and failures. Then purchasing, maintenance, manufacturing, trade, inventories, engineering, and research all refer to the same underlying things.

That would eliminate an enormous amount of repeated work now spent answering questions such as:

“Is this actually the same part?”

“Did the manufacturer rename it?”

“Is this revision compatible?”

“Does supplier B sell the identical component?”

“Which specification is authoritative?”

“What machine was this measurement made with?”

The Pascal example illustrates the same problem in software knowledge. “Pascal” is not really one clean thing. There are language specifications, dialects, compiler implementations, runtime systems, libraries, extensions, historical versions, teaching subsets, source files, conventions, and incompatible assumptions. A knowledge system should not collapse all of that into the string Pascal. It should identify each object and explicitly encode the relationships among them.

Lean shows another distinction that matters: open source is not the same as openly encoded knowledge. A project can publish its source code while its mathematical objects, libraries, notation, theorem dependencies, transformations, version relationships, interoperability mappings, and translation paths remain difficult to discover or reuse outside the particular ecosystem. “Open” has to include semantic accessibility and reproducibility, not merely permission to inspect files.

Mathematics exposes this especially sharply. Converting between LaTeX, MathML, theorem-prover expressions, symbolic algebra formats, programming-language expressions, and visual notation is often unstable because each representation has encoded a somewhat different subset of the intended mathematical object. A universal mathematical layer should preserve the object and its semantics; each of those formats should be a reversible representation when possible, with any losses explicitly recorded when not.

And education may be one of the largest hidden reservoirs of uncodified knowledge. A teacher may spend decades developing:

a particularly effective explanation;

examples that expose a misconception;

diagrams;

laboratory procedures;

ordering of concepts;

exercises;

diagnostic questions;

local terminology;

shortcuts used in practice;

connections to neighboring subjects.

Much of that disappears into lectures, course-management systems, handwritten notes, PDFs, or simply the teacher's memory.

In the system you are describing, those would be identifiable contributions to the global knowledge network rather than ephemeral “course materials.”

This also changes the meaning of publishing. A teacher who discovers a useful explanation of heterocycles could add it to the relevant objects and relationships. A machinist who discovers that two supposedly compatible parts differ in an important tolerance could add that evidence. A programmer who documents a Pascal dialect difference could attach it to the exact implementations and language constructs involved.

The network accumulates improvements at the level where they belong.

I think a useful distinction emerging from all of these examples is:

identification → description → specification → implementation → instance → use → observation

Those are often collapsed today.

For equipment: ( pump type → specification → particular model → revision → manufactured unit → installation → measurements )

For software: ( language concept → specification → implementation → version → executable instance → execution )

For mathematics: ( mathematical object → notation → formal encoding → implementation → computation )

For education: ( concept → explanation → exercise → course use → learner interaction )

Keeping those layers distinct but linked would prevent a great deal of the confusion caused by current file- and name-centered systems.

And none of this requires everything to be completed before it becomes useful. Even identifying that these seventeen fractured objects all relate to what people casually call “Pascal” is already valuable knowledge. The missing connections themselves become visible work rather than remaining invisible fragmentation.

Richard wrote to OpenAI GPT:  I cannot afford to do it all myself.  But can you estimate some scale?  I bet the Google Search is only a small part of Google now. Common Crawl is fairly small in funding and tiny in staff.  I know most all the things that could change global education. That is actually fairly small compared to parts and products, and raw data from sensors.

**OpenAI GPT wrote:**

Yes. The scale is enormous in total, but I think the central machinery is much smaller than the total knowledge it can index. That distinction makes the project conceivable.

A few existing systems give useful reference points. GeoNames already exposes more than 11 million place names. Wikidata has about 123 million items. OpenAlex has roughly 317 million core scholarly works and, counting its expansion corpus, more than 510 million works; it also tracks about 119 million authors and billions of citation relationships. GS1 says its system identifies more than 1 billion products, and GS1 barcodes are scanned more than 6 billion times per day. (GeoNames)

Those are already pieces of what you are talking about. The problem is that they are separate systems, with different identifiers, schemas, access arrangements, coverage, definitions and institutional purposes.

My rough scale estimate

These are engineering estimates, not measured census numbers:

LayerPlausible eventual scaleCommentFundamental concepts, quantities, operations, methods, relationships1E6–1E7Surprisingly smallMaterial taught in global education, including specialized technical concepts1E6–1E8Depends strongly on granularityPlaces, organizations, species, chemicals, standards, software concepts, historical entities, etc.1E8–1E9Much already exists in fragmented databasesResearch works, books, standards, courses, datasets, media works1E9–1E10Including historical materialProduct models, industrial parts, materials, commercial variants1E9–1E11This becomes much largerParticular physical instances—machines, components, shipments, manufactured units1E12–1E15+Potentially enormousAssertions and relationships among all of these1E12–1E15+Likely much larger than object countSensor observations / transactional events1E18 upwardEffectively unbounded over time

Your intuition about education is therefore probably right. The conceptual core required to transform global education is relatively small. Products, parts, individual physical objects, transactions and raw sensor observations rapidly dwarf it.

And those huge numbers don't require a central database row for every object.

Suppose sensor stream S437 contains 10 trillion samples. The system does not need 10 trillion globally registered identifiers. A sample can be deterministically addressable:

S437 / sample 8,317,492,118

or by time interval.

Likewise:

Video V71 / frame 481729 / region R4

can be a globally referable thing without somebody registering that image region beforehand.

This is one of the architectural choices that could keep the system tractable:

Globally identifiable does not have to mean globally pre-registered.

Identifiers can be hierarchical, content-derived, namespace-derived, or algorithmically generated.

The metadata itself is not frighteningly large

Suppose there eventually were 10 billion primary indexed things.

If the compact core record averaged 1 kilobyte, that is only about 10 terabytes before indexes, replication and history. Even multiplying that by ten or twenty for indexes, relationships, provenance and replication leaves it well within contemporary distributed-computing capabilities.

At 1 trillion objects, it becomes serious infrastructure, but still technically feasible.

The真正 storage explosion comes from:

video

high-resolution imagery

scientific instruments

industrial telemetry

satellite observations

medical imaging

audio

continuous sensors

Those should generally remain distributed. The global system identifies them, knows where representations exist, knows their hashes and formats, records their provenance and transformations, and optionally points to open archival replicas.

It does not have to own every byte.

Common Crawl is evidence that a small organization can operate at surprising scale

A January 2025 Common Crawl alone contained about 3 billion webpages and 460 TiB of uncompressed content. (Common Crawl)

Yet Common Crawl reports only about 18 staff in 2026. Its 2024 financial filing shows approximately $1.33 million in annual expenses. AWS sponsorship handles important storage/distribution infrastructure. (Common Crawl)

That does not mean your proposed system could run for $1 million per year. Its semantic processing is substantially harder than crawling.

But it demonstrates something important: petabyte/global scale does not inherently require a Google-sized institution.

And one correction to your Google comparison: Search is still financially enormous. Alphabet reported $224.5 billion of 2025 revenue as “Google Search & other,” versus $402.8 billion total revenue. Alphabet doesn't disclose a Search headcount, and that revenue category includes some other Google properties, so it does not tell us organizational size. (SEC)

What I think the project would actually cost

I would separate inventing and proving the infrastructure from encoding the world.

A credible first open system could perhaps be built with roughly 10–30 very capable people and $3M–$10M/year, especially if existing open datasets are imported rather than recreated. That team could establish the identifier architecture, provenance model, mappings, distributed publication protocol, object resolver, query system, “codify this” pipeline, issue/ambiguity system and reference implementations.

A genuinely useful international infrastructure might be 50–200 core people and perhaps $15M–$75M/year, while universities, governments, companies, archives, individuals and AIs contribute the actual domain knowledge.

Something approaching mature worldwide infrastructure could plausibly cost $100M–$500M/year centrally while coordinating vastly more work performed by other organizations. That excludes trying to centrally store every raw video and sensor stream.

For comparison, Alphabet alone spent $91.4 billion on capital expenditures in 2025. (SEC)

So this is not fundamentally beyond humanity's financial capacity. It is primarily an organization, standards, openness, identity and cooperation problem.

The first useful version could be much smaller

You wouldn't need to encode everything yourself.

I think the first decisive demonstration could contain perhaps:

1 million well-identified concepts/things + 100 million imported existing identifiers + mappings among several major open collections + a working “codify this” service.

Take something submitted by a person:

9343.37255 Tesla

a Bible verse,

a Pascal program,

a protein,

a manufacturer's PDF,

a city record,

a photograph,

a mathematical expression,

and show that the same infrastructure can turn each into identifiable objects, references, relations, provenance and unresolved questions.

Then expose all of it through a simple open query protocol usable from C, JavaScript, Python, browsers and AIs.

If that worked convincingly across perhaps 100–500 carefully chosen examples from very different domains, I think the important thing would already have been demonstrated.

The billions of objects could come afterward.

And that is why I don't think you personally need resources remotely comparable to Google. The part that has to be invented first is comparatively small: the rules by which everybody else's existing and future knowledge can become one interoperable, open network without requiring everybody to surrender control to one institution.

Richard wrote to OpenAI GPT: Can you make an SVG that captures visually what we have talked about here? Give me a link to download it. It can be 4000x1600 for viewing.

Then create a 4000x1600 png from the SVG. We did that process at the end of our conversation "Sounds of All Languages, Issues Translating to All Languages". And there we discussed why.
