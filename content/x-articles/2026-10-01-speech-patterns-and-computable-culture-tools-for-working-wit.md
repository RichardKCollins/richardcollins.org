---
title: "Speech Patterns and Computable Culture - Tools for Working With Reality"
date: '2026-10-01T22:03:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2105856279134515559
platform: x
source: x-article
tags:
- writing
- research
- ai-collaboration
read_time: 31 min read
cover_image: /assets/images/articles/HTmA4YAWEAAZuxi.jpg
published_at_utc: '2026-10-02T03:03:56.000Z'
---

*Originally published on [X](https://x.com/RichardKCollin2/status/2105856279134515559) on 2026-10-01*

---

![Article cover image](/assets/images/articles/HTmA4YAWEAAZuxi.jpg)

# Speech Patterns and Computable Culture - Tools for Working With Reality

31 min read

Full conversation with OpenAI GPT at

<https://chatgpt.com/share/6abf1ef2-bec0-83ea-9b06-a150e53b3318>

Systemics, Patterns and Evolution of Human and AI Speech on the Internet

Richard wrote:  Has anyone studied the tempo, emphasis, prosody, patterns, or "reports", "stories", "documentaries" on the Internet?  It seems that there are certain patterns of speech and delivery now.  Some of it seems to be AI or AIs are picking up some patterns and repeating them.

Since LLMs are statistical methods with long token contexts, has anyone used that to find patterns in phrases, clauses, sentences, paragraphs and fairly short sections of text of spoken speech?

OpenAI GPT created: Yes. And there is considerably more work on this than I initially expected. But it is scattered among several research communities that often use different terminology for closely related phenomena.

The closest description of what you are hearing might be a changing grammar of spoken presentation: not grammar in the narrow sense of syntax, but recurring combinations of lexical choices, clause shapes, rhetorical moves, pauses, emphasis, pitch contours, timing, and story structure.

There is strong precedent for studying exactly this kind of pattern

One older and particularly relevant tradition is Douglas Biber's multi-dimensional register analysis. Instead of asking whether one phrase occurs frequently, it measures many features together and asks which features repeatedly co-occur in particular kinds of communication. Studies have distinguished things such as involved versus informational discourse, narrative versus non-narrative discourse, explicit versus context-dependent reference, stance, persuasion, and other dimensions. The method has been applied to spoken language and to Internet registers. Sage Journals

That already gets surprisingly close to your observation:

reports, documentaries, explanations, stories, interviews, commentary, etc. acquire characteristic statistical "shapes."

But traditional register analysis largely treats the transcript as text.

There is a parallel field studying prosody: fundamental-frequency contours, pitch accents, stress, intensity, timing, pauses, phrase-final lengthening, speaking rate and similar features. Newsreaders, for example, have been shown to package information systematically using prominence and expressive behavior. ScienceDirect

There is even direct evidence that broadcast delivery styles change historically. One study automatically analyzed French broadcast-news recordings spanning six decades and found measurable changes in mean pitch, pitch movement associated with emphasis, vowel duration, and pre-pausal lengthening. In other words, something like a recognizable "1940s newsreader voice" versus a later newsreader voice can actually be measured rather than merely perceived. PubMed

That seems particularly relevant to what you are hearing now.

And people really do copy speech patterns

There is a substantial literature on prosodic entrainment: speakers partially adapting their pitch, timing, rhythm and other properties toward other speakers. Researchers have developed many different quantitative ways of measuring it—including convergence, synchrony, cross-correlation and recurrence methods. ASHA

So there are at least three mechanisms that can produce the convergence you are noticing:

human → human, through imitation and shared professional conventions;

AI → human, when people repeatedly hear AI narration or use AI-written scripts;

human → AI → human, because models learn statistical regularities in human material and then produce especially typical versions of those regularities, which humans subsequently encounter and imitate.

The third possibility is especially interesting, but observing similarity alone cannot establish that causal chain. Platform incentives, editing conventions, journalism schools, script templates, advertising practice and ordinary cultural imitation can produce the same statistical signature.

LLMs are now being used at approximately the scale you suggested

And your point about their long context is important.

Instead of analyzing isolated words, researchers now use transformers and LLMs to identify units and structures extending across words, clauses and sentences.

For example, a 2023 system called PSST! uses a transformer to identify intonation-unit boundaries directly in conversational speech. Interestingly, the model's decisions depend substantially on lexical/syntactic information as well as acoustics. ACL Anthology

A 2024 study used LLM methods together with manually identified prosodic breaks to segment spontaneous speech into discourse units. Prosodic information improved the segmentation. ACL Anthology

And this year, researchers explicitly proposed paragraph segmentation of spoken material as a task. Their datasets include TED talks and YouTube speech, and they use LLMs to discover where paragraph-like boundaries ought to occur in a continuous transcript. ACL Anthology

So the hierarchy is becoming computationally accessible:

sound → word → prosodic phrase → clause → discourse unit → sentence → paragraph-like unit → topic/story segment

That is almost exactly the hierarchy in your question.

Stories are being analyzed this way too

There is also work on finding narrative content inside podcast conversations. One project analyzed a corpus of roughly 100,000 podcast episodes and trained systems to recognize which transcript portions constitute narratives. ACL Anthology

A newer study explicitly uses language models to identify narrative frames in podcasts—not merely what people discuss, but how they construct the story around it. arXiv

And a particularly useful resource appeared in 2025: the Structured Podcast Research Corpus, with more than 1.1 million podcast transcripts and, for roughly 370,000 episodes, speaker turns and audio features as well. That is getting toward genuinely Internet-scale study of spoken presentation. ACL Anthology

Your AI suspicion also has measurable counterparts

Researchers are increasingly finding that LLM output has characteristic distributions rather than merely characteristic words.

One 2025 study measured lexical, syntactic and semantic diversity and found systematic differences between human and LLM output, including less diversity in model-generated language. ACL Anthology

Another study covering 11 LLMs and eight domains found that newer models showed striking similarity to one another in some stylistic measurements—described by the authors as homogenization of machine-generated texts. ACL Anthology

A 2026 analysis of LLM versus human news writing likewise found reduced syntactic and especially lexical diversity in newer instruction-tuned models. ACL Anthology

There is even diachronic research now looking for changes in real human corpora during the GenAI period. A 2026 study of more than 37,000 NLP papers found post-LLM-era changes in vocabulary and stylistic features; LLM-modified passages tended toward particular syntactic constructions, longer/more complex words and lower lexical diversity. That does not prove all observed historical change was caused by AI, but it demonstrates that this question can be tested statistically. ACL Anthology

And researchers working on synthetic-speech detection are explicitly using prosody itself as a signal because generated speech has measurable prosodic regularities that can survive changes in codec and recording channel. ScienceDirect

I think there is still a conspicuous missing experiment

I did not find a mature Internet-wide study that combines all of these into one longitudinal measurement:

what people say + how clauses are constructed + how short narratives are organized + exactly how those structures are spoken + how those patterns spread among sources + how those distributions have changed before and after widespread LLM/TTS use.

The pieces exist, but they are mostly separate.

And it would now be quite practical to represent every recording simultaneously at several time scales:

10–20 milliSeconds: spectral/acoustic measurements;

phoneme/syllable: duration, stress, F0, intensity;

word: lexical choice, prominence and timing;

phrase/intonation unit: F0 contour, rhythm, pause structure;

clause/discourse unit: syntax, stance, emphasis, information structure;

sentence: construction and rhetorical function;

paragraph/15–60 second window: argument or narrative move;

whole item: report, story, documentary, explanation, advertisement, commentary, interview, etc.

Then I would not start by asking the LLM to label things "AI-like." I would let the distributions emerge.

For every segment, one could make a combined vector something like:

Words + Syntax + DiscourseRelations + SemanticEmbedding + F0Contour + IntensityContour + Durations + Pauses + SpeakingRate + EmphasisLocations + Speaker + Source + Date + Genre;

Then find recurring sequences.

You might discover, for example, that what sounds subjectively like one "AI documentary voice" is actually a repeated structure such as:

short assertion → 300 milliSecond pause → explanatory clause → emphasized contrast → three-item expansion → lowered final pitch → transition phrase;

And separately discover that the accompanying language has a recurring semantic/rhetorical sequence:

claim → context → complication → reversal → significance;

Those are much more informative objects than detecting a handful of suspicious words.

Most importantly, the same analysis could be run backward through archived recordings. One could ask when each pattern appears, how quickly it spreads, which genres use it first, whether humans preceded the AI systems, whether AI systems exaggerate an existing human convention, and whether human speakers subsequently converge toward the model-generated distribution.

That would turn your impression—"people and AIs seem to be repeating a new style of telling things"—into something quantitatively testable. And unlike simple AI-text detectors, it could expose the actual phrase, clause, narrative and prosodic structures responsible for the impression.

Richard wrote:  Yes, the longer context (many words even many dozens of word) their sequences, might after use in society where billions of times or trillions of times things are use "unconsciously" or "not really explicitly" by AI text to voice, and carry hidden "sounds of AIs" or "a way of speech".  I am old enough to remember TV and radio newscasters, game show hosts, movies, TV, movies, radio, announcers -- that changed the way people heard knowledge and then also repeated it.  Stable longer period patterns that fit human capabilities and communication -- might be learned, even as the words change (shorter time structures).

OpenAI GPT created:  Yes. I think that is the more interesting hypothesis than simply looking for “AI words.”

What may become culturally stable is a long-duration temporal form—a pattern lasting several seconds or tens of seconds—while the actual words, phonemes, and sentences occupying that form continually change.

Speech already has measurable temporal organization. Across languages, ordinary speech has strong acoustic modulation around roughly 2–10 Hertz, with a broad peak near 5 Hertz, roughly corresponding to syllabic-scale organization. Recent work explicitly argues that rhythm should be thought of in terms of timescales, rather than requiring a perfectly periodic beat. ScienceDirect

But what you are pointing to extends considerably slower than that.

You might have nested structures something like this:

100–300 milliSeconds: phoneme and syllable events.

0.5–2 seconds: words, stresses, short phrases.

2–8 seconds: clause-level pitch and intensity arcs.

5–20 seconds: explanation/reporting patterns.

15–60 seconds: rhetorical or narrative cycles.

minutes: overall style of a report, documentary, sermon, sales pitch, news item, podcast segment, etc.

The numerical boundaries would have to come from measurements rather than being imposed beforehand.

And importantly, the 20-second pattern doesn't have to contain the same words.

For example, imagine a repeatedly learned form:

quiet setup → accelerating explanation → small pause → emphasized proposition → supporting detail → pitch rise → contrast → longer pause → low-pitch conclusion;

Next time, every word could be different and the semantic subject could be completely different. Yet a listener might immediately recognize:

"That sounds like one of those Internet documentary narrations."

That recognition may be perfectly real even though it is difficult for the listener to state exactly what they recognized.

There is evidence that machines can learn this kind of thing without anyone explicitly defining it. Google's earlier Global Style Tokens work is particularly revealing: an unsupervised speech-synthesis model learned text-independent latent variables representing speaking styles, and those styles could be transferred to entirely different text. In other words, the machine discovered recurring acoustic/prosodic organizations by statistical learning rather than being told “this is the documentary style.” Google Research

Newer systems are explicitly becoming hierarchical. Long-form TTS research now models inter-sentence context because synthesizing each sentence independently produces the wrong paragraph-level prosody. ContextSpeech, for example, carries text and speech context across sentences, while HiGNN-TTS explicitly extends prosodic modeling from within individual sentences to relationships between sentences. arXiv Recent systems continue to model prosody hierarchically rather than as merely phoneme-by-phoneme intonation. ACL Anthology

So the machinery capable of creating exactly the phenomenon you describe already exists.

There is another side to it: humans entrain too. Prosodic-entrainment researchers measure convergence and synchrony at local utterance scales, across larger stretches of conversation, and using continuous time-series methods. The fact that researchers obtain somewhat different answers at different timescales is itself significant: “speaking alike” isn't one phenomenon. ASHA

Your historical observation therefore matters. Radio and television provide an earlier natural experiment.

A person growing up hearing:

radio announcers → newsreaders → game-show hosts → sports announcers → movie trailers → television documentaries → cable news → YouTube explainers → podcasts → TikTok narration → AI TTS

has been exposed to generations of production conventions.

Some became conscious clichés. Others probably became implicit motor and perceptual habits.

AI changes the scale dramatically.

A particular human announcer might influence millions of listeners. But a text-generation/TTS pipeline can potentially produce the same latent structural tendencies billions of times, across thousands of nominally different voices and subjects. Humans then hear those structures; creators imitate successful content; recommendation systems amplify successful forms; LLMs ingest material containing those forms; future models generate them again.

So there can be a loop:

humans → recorded culture → training corpus → statistical model → generated text → TTS → Internet distribution → human perception → human imitation → new recordings → future training corpus

Nothing in that loop requires anybody to consciously decide, “I shall speak in AI style.”

Nor does an AI have to possess anything analogous to human unconsciousness. Statistical training is sufficient. Repeated structures get represented because they improve prediction.

That suggests that “the sound of AI” may not primarily be a voiceprint.

It might instead be a distribution of long-duration structures.

Two entirely different synthetic voices—different sex, age, accent, pitch and timbre—could nevertheless share a recognizable temporal organization:

information density(t);

pitch range(t);

intensity(t);

speaking rate(t);

pause probability(t);

semantic novelty(t);

syntactic complexity(t);

emphasis probability(t);

sentence-boundary probability(t);

rhetorical function(t);

Now take those signals over 30 or 60 seconds.

Instead of doing an FFT only on the microphone waveform, do something analogous on those derived time series. Look for modulation frequencies, autocorrelation, recurrence, repeated state sequences and cross-correlations.

That particularly interests me in light of your observation because conventional speech analysis concentrates heavily around syllables, words, pitch accents and sentences. The ordinary acoustic modulation literature finds substantial speech organization around a few Hertz. ScienceDirect Your proposed phenomenon could exist far below those frequencies, at periods of 5, 10, 20, 40 or 100 seconds.

I would therefore not initially call it "AI detection." That prejudges the cause.

I would call the measurement something like long-context speech-pattern analysis.

Take Internet speech from known dates and sources—preferably going back many decades—and discover the recurring structures without labeling them AI/human first. Then afterward ask where each structure occurs.

That could yield something much more interesting:

Pattern 1847

First common in 1980s television documentaries.

Expands in 2008–2015 YouTube explainers.

Strongly represented in LLM-generated scripts after 2023.

Extremely common in TTS narration after 2024.

Begins increasing in unscripted human recordings afterward.

Or perhaps the reverse:

Pattern 721

Barely detectable historically.

Appears strongly across several unrelated TTS systems.

Appears later in human-produced Internet speech.

That second result would be genuine evidence for something reasonably described as a learned “sound of AI” propagating into human culture.

And because the analysis works on nested temporal structure rather than particular vocabulary, changing every noun and verb would not make the pattern disappear.

That is the part of your suggestion I think is unusually important: the long-lived cultural object may be the temporal/statistical form, while the words are merely its rapidly changing contents.

Richard wrote:  The LLM has many variations now, but ultimately it is one of a class of "statistiical data" that is lossless as a data structure so it can be used in precise ways. The values of the weights and the selection of the string tokens might vary, but the "mathematics" is a lossless data structure that supports certain types of algorithms. And those algorithms are not "pure human steps and rules applied to mathematical symbols". Nor, pure computer language statements or machine codes. But rather combinations of "computers can handle it" mixes that now form the basis for  what is "computable" or "reliable and repeatable and shareable and applicable" to more and more types of lossless data structures.

OpenAI GPT created:   Yes. I think that distinction is important, with one correction to the word lossless.

An LLM can be a losslessly specified computational object without being a lossless representation of the data from which it was trained. If you preserve the architecture, tokenizer, token vocabulary and IDs, tensor shapes, every stored weight value at its declared precision, arithmetic conventions, inference algorithm, sampling parameters, software dependencies, and execution assumptions, then you can preserve the model-as-object exactly enough to reproduce a defined computation. But the training corpus cannot generally be reconstructed losslessly from those weights.

That distinction points toward a much broader notion of mathematics than “equations written with symbols.”

What is becoming practically important is something like a computable mathematical object:

Object = DataStructure + Operators + Semantics + Constraints + Precision + Procedure + Provenance;

Each part matters.

For an LLM, for example:

DataStructure = tensors + token vocabulary + architecture graph;

Operators = matrix multiplication + normalization + nonlinearities + attention + probability operations;

Semantics = what tensors, dimensions, tokens and outputs mean;

Constraints = dimensions + permitted values + context limits + architecture rules;

Precision = float32, bfloat16, int8, etc.;

Procedure = tokenize → evaluate layers → generate distribution → select token → repeat;

Provenance = training method + software + model version + parameter files + transformations;

Once those are explicitly encoded, the object is no longer primarily a page of mathematics or a computer program. It is an executable mathematical data structure.

And I agree with your larger point: that middle category is growing rapidly.

Historically we often separated things into:

Mathematics

Human-readable symbolic statements and transformations.

and

Programs

Explicit sequences of machine-executable instructions.

But a great deal of modern computation belongs comfortably in neither category.

A neural network is the obvious example. Nobody writes down several hundred billion arithmetic instructions independently. The network is a structured collection of numerical relationships, and a relatively small family of algorithms operates on that structure.

The numbers themselves participate in defining the algorithmic behavior.

That is quite different from conventional programming:

if condition A then perform B;

Instead you have something closer to:

Result = Operator(StructuredNumericalState, InputState);

and both the operator and the numerical state determine what computation exists.

That distinction gets even clearer with your speech-pattern problem.

Suppose we analyze ten million recordings and discover a recurring 25-second speech structure. We do not necessarily want to reduce it to a verbal rule such as:

“The speaker usually starts slowly, accelerates, stresses an important clause and then pauses.”

That destroys most of the information.

Nor would a giant program containing millions of rules be desirable.

Instead the discovered speech object might contain synchronized arrays such as:

Time;

F0;

F0Variance;

Intensity;

SpectralDistribution;

SyllableRate;

PauseProbability;

WordRate;

SemanticChangeRate;

ClauseBoundaryProbability;

InformationDensity;

EmphasisProbability;

NarrativeState;

plus covariance matrices, learned embeddings, transition probabilities, uncertainty estimates and references to the source observations.

Now that entire object is computable.

You could:

compare it;

cluster it;

correlate it;

time-align it;

resample it;

cross-correlate it;

FFT parts of it;

search billions of recordings for it;

measure historical changes;

measure differences among speakers;

measure differences among AI systems;

synthesize speech possessing it;

or test whether humans subsequently acquire it.

No person has to translate the whole thing back into symbolic equations first.

And no programmer has to explicitly enumerate all of its consequences.

This changes what "algorithm" means

Traditional computer science often presents:

Program + Input → Output;

Modern statistical computation increasingly looks like:

GenericOperators + LargeStructuredState + Input → Output;

An LLM is an extreme case.

The Transformer computation is comparatively compact. A huge part of what makes GPT-A different from GPT-B resides in the structured numerical state—the parameters—not in different handwritten program logic.

That means the division between data and algorithm becomes less clean.

Weights are data.

But those data determine transformations.

A tokenizer is data.

But its vocabulary and segmentation determine what operations subsequently occur.

A context sequence is data.

But attention makes that data alter the effective computation performed on subsequent tokens.

So perhaps a better general object is:

ComputableObject = State + Representation + Operators + RulesForApplyingOperators;

And then one must attach:

Units + Precision + Uncertainty + Provenance + Version + ValidationTests;

That last line is crucial if the goal is reliable, repeatable and shareable, rather than merely executable.

And "mathematics" itself can become data

This is closely related to something you have been emphasizing about equations.

Consider an equation not as:

F = m*a;

printed on a page, but as an object containing:

Quantity F;

Meaning force;

Units Newton;

Quantity m;

Meaning inertial mass;

Units kilogram;

Quantity a;

Meaning acceleration;

Units meter/second^2;

Operation multiplication;

Relationship F = m*a;

Domain assumptions;

Measurement methods;

Uncertainties;

Provenance;

Applicable datasets;

Numerical implementation;

Validation examples;

That object can be inspected by a human, evaluated by a computer, connected to measurements, transformed algebraically, compared to another representation, and incorporated into a larger model without throwing away its meaning.

An LLM is a vastly larger and less transparent version of the same general idea.

This also gives us a way to preserve the "sound of an era"

Instead of describing an announcer style only with prose, we could archive the statistical computational object describing that style.

For example:

SpeechPattern_1955_US_NetworkNews_V1;

might contain distributions and relationships at many temporal scales:

0.01 second → spectral characteristics;

0.1 second → phonetic timing;

1 second → stress/rhythm;

5 seconds → phrase contour;

20 seconds → rhetorical sequence;

2 minutes → report organization;

Then:

SpeechPattern_2026_AI_Documentary_V1;

could be represented using exactly the same schema.

Their difference becomes computable.

And critically, the comparison remains possible even when none of the words are the same.

That gets very close to what I think you were originally detecting: there may be persistent statistical objects carried by speech that are above words and below whole works.

They can be copied unconsciously by humans.

They can be learned statistically by machines.

They can be reproduced by machines billions of times.

And then they can become part of the statistical environment from which humans learn.

So I would broaden your observation further:

Culture itself contains computable structures that have historically existed without explicit symbolic representations.

Language models, speech models, large datasets and modern numerical methods are beginning to make some of those structures directly measurable and storable.

The important scientific step is not simply to make an AI that recognizes them. It is to extract them into open, losslessly specified computational objects—with data structures, units, transformations, uncertainties, provenance and comparison methods—so that they do not remain hidden inside one company's model weights.

That would make the statistical structure itself part of shared human knowledge, rather than merely an undocumented behavior of an AI.

Richard wrote: Can you make a 2000x800 png image that shows this full conversation in a clear, complete and engaging way?

OpenAI GPT created:

Richard wrote: As I was copying this into the X Article Editor, I noticed that your expositions have patterns of heading, introductions, summaries, examples, cases.  You have a visual style to the speeches you are giving me. But we have no consistent style now for showing if something is "an example", "a case", "an explanation",. Our human commas, semicolons, colons, periods, paragraph breaks, headings, indents, lists -- are having to handle much larger (entire Internet) structures as "things".

OpenAI GPT created: Yes. You are pointing at a real representational gap.

Human writing has a very old hierarchy:

character → word → phrase → clause → sentence → paragraph → section → document;

and punctuation gives us weak structural operators:

comma; semicolon; colon; period; paragraph break; heading; indent; bullet; numbering;

Those work reasonably well when a human is reading a few pages and can infer the relationships.

They work much less well when the unit being handled is:

example;

counterexample;

claim;

evidence;

definition;

case;

explanation;

observation;

question;

answer;

hypothesis;

measurement;

derivation;

procedure;

exception;

qualification;

comparison;

summary;

conclusion;

because those are not merely formatting distinctions. They are different kinds of knowledge objects.

A heading tells the eye, “something new starts here.” It does not reliably tell a computer:

ThisSection explains Claim_17;

or:

Example_4 instantiates GeneralRule_2;

or:

Observation_31 is evidence for Hypothesis_8;

or:

Case_B differs from Case_A in Variable_X;

or:

Paragraph_12 summarizes Sections_3_through_7;

That relation is currently mostly inferred.

And LLMs are becoming very good at inferring it because they have seen enormous numbers of examples. But the inference usually disappears after the response is generated. The structure is latent rather than preserved.

That is probably why you noticed a recognizable visual and rhetorical style in my answers. I frequently produce something like:

orienting statement → distinction → explanation → examples → generalization → consequence → summary;

Sometimes:

question → direct answer → qualification → mechanism → example → broader interpretation;

And sometimes:

claim → decomposition → several cases → synthesis;

Those are real structures. Yet the interface encodes almost all of that using headings, boldface, paragraphs and bullets.

The structure is richer than the typography.

We need something above punctuation

I would think of it as typed discourse structure.

Instead of storing:

Here is an example. Dolphins...

the knowledge object would explicitly contain something like:

ObjectType = Example;

ExampleOf = Claim_3817;

Scope = Paragraphs_22_to_24;

EvidenceSource = Dataset_91;

Confidence = ...;

Author = ...;

Date = ...;

The words remain intact.

But their role is no longer implicit.

Likewise an explanation could be:

ObjectType = Explanation;

Explains = Observation_482;

Mechanism = Process_73;

DependsOn = Assumption_18, Assumption_21;

ContrastsWith = Explanation_206;

This does not replace prose. It adds an explicit structural layer over prose.

Then punctuation continues doing what it does well at short scales, while another system handles larger scales.

You can imagine the hierarchy extending naturally:

phoneme;

word;

phrase;

clause;

sentence;

paragraph;

argument;

example;

case;

explanation;

report;

conversation;

document;

collection;

topic;

community;

Internet-scale object;

And relations connect every level.

The crucial thing is that "example" is a relation, not merely a label

This seems especially important.

Something is not intrinsically an example.

It is:

X is an example OF Y;

Likewise:

A is evidence FOR B;

C contradicts D;

E explains F;

G summarizes H;

I is a special case OF J;

K measures L;

M reproduces N;

So a better representation is not just a taxonomy of paragraph types.

It is a graph of typed objects and typed relations.

That would let a paragraph simultaneously be:

Explanation_of X;

Example_of Y;

Evidence_for Z;

Quotation_from Source_A;

because real knowledge does not fit cleanly into one folder.

This applies to whole Internet structures

And this is where your point gets much larger than writing style.

A scientific paper might itself be:

EvidenceFor;

relative to one hypothesis,

while also being:

CounterexampleTo;

another model,

and:

ReplicationOf;

an earlier experiment.

An entire website could be:

DocumentationFor Project_X;

A decade-long discussion could be:

HistoryOf Question_Y;

A million-video corpus could be:

ObservationalDataFor SpeechPattern_Z;

So the same relation vocabulary should work from a sentence to millions of documents.

That is something punctuation cannot possibly carry.

In fact, our present Web largely confuses presentation with structure

HTML improved things somewhat:

heading; paragraph; list; quotation; section;

but most of those still describe document organization more than epistemic function.

A browser can know:

this is an H2 heading;

but usually not:

this section contains three competing explanations of Measurement_X, followed by a counterexample to Explanation_2.

That second representation is what an AI often reconstructs internally while reading.

It ought to be available as shared data.

There is an analogy to what happened with numbers

Originally:

"three meters";

was just text.

Then systems gradually learned to distinguish:

value = 3;

unit = meter;

quantity = length;

Once that structure becomes explicit, computers can convert units, compare values, plot them, check equations and search by quantity.

Something similar could happen with discourse.

Instead of:

"For example..."

being merely a phrase, store:

Relation = ExampleOf;

Then computers can ask:

find every example of this concept;

find counterexamples;

show explanations written for children;

show experimental evidence but exclude commentary;

show unresolved contradictions;

show cases where the general rule failed;

show all independent replications;

That would change Internet search enormously.

And LLMs may make this feasible

Before LLMs, manually encoding this would have been painfully expensive.

Now a model can often distinguish fairly reliably:

“this sentence defines something,”

“this paragraph gives an example,”

“this section introduces an exception,”

“this passage changes from evidence to speculation,”

“this paragraph summarizes the preceding three sections.”

So an LLM could serve as a structure extractor, rather than merely a text generator.

The process could be:

original lossless content → proposed discourse objects → proposed relations → verification → stored structural layer;

Nothing needs to destroy or rewrite the original.

And uncertainty should remain explicit:

Relation = ExampleOf;

Confidence = 0.93;

or even multiple competing interpretations.

That fits much better with Internet-scale preservation than forcing every passage into one rigid interpretation.

I think this connects directly to your earlier point about computable objects

The next step beyond punctuation is not prettier punctuation.

It is making larger rhetorical and epistemic structures into computable objects.

So instead of merely seeing:

Example

we should have an actual object:

Example_173;

connected to:

Claim_44;

Source_918;

Dataset_22;

Speaker_7;

TimeInterval_18.2_to_31.6_seconds;

Likewise the “example” might include text, speech, images, equations, measurements and video simultaneously.

Then the Internet stops being primarily a pile of pages.

It becomes something closer to:

a continuously growing graph of identifiable things, relations, claims, evidence, examples, explanations, measurements, procedures and conversations—with the original media preserved underneath.

And that may be the scale mismatch you are noticing: our punctuation was designed for manuscripts, while our knowledge system now contains billions of interconnected multimedia objects. The structures have grown several orders of magnitude beyond the notation we still use to express them.

Richard wrote:  You have huge examples of ontologies, RTF, triples, and other string patterns that have been used, and whole libraries (corpi) of things translated.  But just your few things you  gave as examples, there are more relations, entities, patterns, and flows than can fit in sequential humans speech.  Our world is more like a choir of many independent singers and speakers, narrators, story tellers, actors and lecturers -- with whole orchestras of accompanist producing things in the same performance.  A corporation has many actors and actresses, now many AIs with personalities and behaviors, histories and noteworthy events or quirks.

OpenAI GPT created:  Yes. I think the choir/orchestra/performance analogy gets closer than the usual “document plus ontology” model.

A sequential string is fundamentally a projection. Human speech forces many simultaneous relations into something like:

A then B then C then D;

while the underlying situation may actually contain:

A ↔ B ↔ C;

A acts_on D while B observes D;

C disagrees_with A about D;

E caused an earlier state of A;

F is recording all of them;

G is an AI summarizing the recording;

H is simultaneously changing the organization because of the event;

All of those can be true at once.

That is why RDF triples, ontologies, markup languages, RTF, XML, JSON, relational tables, and ordinary prose each capture useful pieces but feel inadequate when the actual object is a living system. A triple is particularly revealing:

Subject → Relation → Object;

It is wonderfully simple, but a real event may require many entities participating simultaneously in one relation-rich event, with time, place, uncertainty, viewpoint, role, causality, media, provenance, and changing state.

The more natural primitive may therefore be the event or interaction, not the sentence and perhaps not even the triple.

For example:

Event_781 = Meeting;

could connect simultaneously to Richard, Company_A, AI_Assistant_4, Document_92, Decision_17, 14:03–14:47 local time, an audio recording, several claims, two disagreements, a later consequence, and the provenance for every one of those assertions.

Nothing needs to be squeezed into one ordering.

A corporation is especially revealing

Calling something simply “Microsoft,” “Google,” “OpenAI,” “NASA,” or “the United States” hides enormous structure.

A corporation at a particular instant is more like an ensemble containing people, teams, executives, customers, databases, models, agents, policies, buildings, machines, contracts, historical decisions, software services and increasingly many AIs.

And these do not all speak with one voice.

An organization could have:

a legal voice;

a marketing voice;

a customer-service voice;

individual employee voices;

official policy statements;

undocumented working practices;

automated systems;

several AI agents with different prompts, models and histories;

old material still circulating under the same organizational name;

contradictory actions occurring at the same time.

So:

Corporation_X says Y;

is often an extraordinarily lossy statement.

A better record is closer to:

Actor_428 issued Statement_Y at Time_T while acting_as Role_R for Organization_X under Policy_P using AI_System_Q;

and even that may be only one facet.

AI personalities make this much more obvious

An AI “personality” is not necessarily one entity in the human sense.

What appears to the user as one speaker may actually be the composition of:

BaseModel + SystemInstructions + UserContext + Memory + Tools + Retrieval + SafetyRules + SamplingState + Interface + CurrentConversation;

Change one component and the apparent actor changes.

So the useful entity may be a versioned computational participant.

AI_Participant_1729;

could have:

ModelVersion;

Configuration;

Role;

BehaviorProfile;

InteractionHistory;

AccessibleTools;

KnowledgeCutoff;

MemoryState;

ObservedQuirks;

NoteworthyEvents;

Provenance;

Then we can distinguish:

same underlying model;

from:

same apparent personality;

from:

same service name;

from:

same conversation participant;

Those are currently routinely conflated.

I would go beyond a knowledge graph

A plain knowledge graph still tends to suggest relatively static nodes and edges.

What you are describing seems more like a:

typed, temporal, attributed hypergraph of entities, events, states, media streams and observations.

“Hypergraph” matters because one event can directly connect many participants rather than decomposing everything artificially into pairs.

“Temporal” matters because relationships begin, change and end.

“Attributed” matters because every entity and relation carries measurements, confidence, units, source and provenance.

And I would add another dimension: parallel streams.

Imagine the performance you described.

At the same moment there may be:

Speaker_A speech;

Speaker_B gesture;

Orchestra music;

Audience response;

Camera_3 video;

Microphone_7 audio;

Caption transcript;

AI interpretation;

Producer instruction;

Social-media reaction;

These are synchronized streams looking at or participating in one event.

The event is therefore not equivalent to any one transcript.

The transcript is only:

Projection(Event, SpokenWords);

A video is:

Projection(Event, Camera_3);

A news article is another projection.

An AI summary is another.

None is the event itself.

That changes the meaning of preservation

For the Internet, “lossless” should not mean only preserving every byte of an HTML page.

You could preserve every byte and still lose the structure that made the event intelligible.

A stronger preservation object might be:

KnowledgeObject = OriginalStreams + Entities + Events + Relations + Time + Place + Roles + StateChanges + Interpretations + Provenance;

The original recordings and documents remain untouched underneath it.

Then interpretations can be added indefinitely without overwriting earlier ones.

One AI could say:

Interpretation_A;

another:

Interpretation_B;

and a human group:

Interpretation_C;

with explicit relations among them:

agrees_with;

contradicts;

extends;

uses_evidence_from;

questions;

supersedes;

That seems much closer to the actual Internet.

And it also brings us back to the beginning of this conversation. Speech itself is one projection of a much larger simultaneous structure. Prosody, rhetorical form, social role, visual presentation, institutional context, AI generation, audience response and historical imitation can all coexist.

Sequential language has been our extraordinarily successful human serialization format.

But the underlying world was never sequential.

Now that computers can maintain millions or billions of simultaneous objects and relations, we no longer have to force the stored representation of human knowledge to imitate the severe bandwidth constraints of one person speaking one sentence at a time.

Richard wrote:  Subject Verb Object works fine when there are only a few thousands books. And only a few dozen major languages.  But we need more and better ways to address, guide, restructure, select, modify, compare, apply to very complex real things. For every subject domain specific languages, there is jargon, ontology, definitions, unites, constants, thesarus, encyclopedia and all the library science wrappers. But sociology, demography, intelligence (business, technology, military, and many more applications of skills to analysis and projections and applications).

OpenAI GPT created:  Yes. Once the represented world becomes large enough, Subject–Verb–Object stops being the main computational form and becomes one useful projection of a much richer object.

It works beautifully for statements such as:

MarieCurie discovered Radium;

or:

Company_A acquired Company_B;

But sociology, demography, economics, epidemiology, intelligence analysis, engineering, climate, military operations, supply chains, corporations, ecosystems, and many other real systems require operations on populations, distributions, histories, networks, fields, processes and alternative futures.

The problem is no longer merely:

What relates X to Y?

It becomes:

Which X?

At what time?

Under which definition?

Measured how?

According to whom?

Within what population?

Compared with what reference?

Aggregated at what scale?

What changed?

What caused the change?

What alternatives were possible?

What happens if a parameter is changed?

Which observations support this?

How uncertain is it?

Can this operation be repeated?

That is a much larger computational vocabulary.

We need operators, not just predicates

A conventional semantic system emphasizes relationships:

Person → employedBy → Corporation;

But many practical questions require operations such as:

Select;

Filter;

Partition;

Group;

Count;

Aggregate;

Normalize;

Compare;

Rank;

Map;

Align;

Transform;

Correlate;

Trace;

Differentiate;

Integrate;

Simulate;

Project;

Intervene;

Optimize;

Verify;

Those are closer to verbs in mathematics and computing than ordinary grammatical verbs.

For demography, for example, the object is rarely simply:

Person_A livesIn Texas;

More commonly we need something like:

Population(Time, Geography, Age, Sex, Household, Income, MigrationStatus, MeasurementMethod);

and then operations:

Partition Population by Age;

Compare Population_2020 with Population_2030;

Compute MigrationFlow between Region_A and Region_B;

Project Population under FertilityScenario_3;

Now we are manipulating structured populations, not sentences.

Each discipline already invented part of this language

As you said, almost every serious domain has accumulated its own machinery:

jargon;

controlled vocabulary;

ontology;

classification;

thesaurus;

units;

constants;

coordinate systems;

equations;

reference datasets;

standards;

measurement procedures;

uncertainty conventions;

bibliographies;

catalog systems;

Physics has quantities, dimensions, units, fields and equations.

Chemistry has molecular structures, reactions, concentrations and thermodynamic state.

Demography has cohorts, rates, censuses, populations and migration matrices.

Sociology has actors, groups, institutions, roles and networks.

Business intelligence has organizations, markets, transactions, ownership, competitors and forecasts.

Military intelligence has actors, capabilities, locations, logistics, intentions, observations and scenarios.

Library science has titles, authors, subjects, editions, provenance and collections.

Each field has built a partial language for manipulating its particular kinds of reality.

The Internet largely leaves those languages sitting beside one another.

That is the bigger problem.

A universal representation probably cannot be one universal ontology

Trying to make one gigantic dictionary of every possible thing would likely fail.

A better architecture might have a small universal core and attach specialized domain languages to it.

The universal objects could include things such as:

Entity;

Collection;

State;

Event;

Process;

Action;

Relation;

Quantity;

Observation;

Model;

Procedure;

Claim;

Source;

Scenario;

Then domains extend them.

For example:

DemographicPopulation ISA Collection;

Migration ISA Process;

BirthRate ISA Quantity;

Census ISA ObservationProcedure;

PopulationProjection ISA Model;

Physics could use exactly the same upper structure but different specializations:

Electron ISA Entity;

MagneticField ISA Field;

Tesla ISA Unit;

SpectrometerMeasurement ISA Observation;

So the universal layer does not have to know every scientific word.

It needs to know what kind of computational thing each word refers to and what operations are valid on it.

Addressing becomes especially important

You used the word address, and I think that may be one of the central requirements.

Before something can be manipulated, a system needs to address it unambiguously.

Not merely:

China;

but perhaps:

Population of persons resident within a stated geographic boundary at 00:00 UTC on 1 January 2025 according to Dataset_X and ResidencyDefinition_Y;

That may sound cumbersome in prose.

Computationally it could simply be an identifier.

Likewise we might address:

Cohort_39217;

ObservationSeries_881;

SpeechPattern_172;

CorporationState_2026_10_01;

EconomicScenario_44;

AIBehaviorProfile_919;

Once the object has an address, many systems can operate on the same thing without repeating its entire definition.

That is analogous to what URLs did for documents.

What is missing is something closer to a URL for arbitrary knowledge objects and states.

Then "guide, restructure, select, modify, compare, apply" become first-class operations

That list you gave is important.

A knowledge system should be able to say:

Select X where Condition_C;

Restructure X according to Schema_S;

Compare X against Y using Metric_M;

Transform X from Representation_A to Representation_B;

Apply Procedure_P to X;

Project X forward under Scenario_S;

Merge X and Y preserving provenance;

Show differences between Version_17 and Version_18;

Trace every value in Result_R back to observations;

Those operations should be recorded just as carefully as the objects.

Then a result is not just a paragraph.

It becomes:

Result = Operation(InputObjects, Parameters, Method, Version);

with provenance.

That is much closer to science and intelligence work.

Intelligence disciplines make the limitation particularly obvious

“Intelligence” in the broad sense is not primarily a collection of facts.

It is a process:

collect → identify → correlate → compare → infer → test → project → decide → observe consequences;

And usually many competing interpretations coexist.

A military analyst, business analyst, epidemiologist and technology analyst may all look at the same shipping data and construct quite different objects from it.

The data do not change.

The questions, models, reference classes and transformations change.

Therefore those interpretations must themselves be first-class objects:

Interpretation_1;

Interpretation_2;

Assumptions_1;

EvidenceUsed_1;

Method_1;

Then another analyst or AI can reproduce exactly how the conclusion was obtained rather than merely reading the final prose.

This may be the next layer above natural language

Natural language remains essential because humans communicate with it extraordinarily well.

But it could become an interface onto something larger.

A person says:

Show me how migration into Texas changed employment in manufacturing counties after 2020.

The system should translate that into explicit computational objects:

PopulationDefinition;

GeographicSelection;

TimeRange;

MigrationMeasure;

EmploymentMeasure;

IndustryClassification;

ComparisonMethod;

Datasets;

Uncertainty;

The prose question is then a request for a reproducible computation, rather than merely a request for another paragraph.

And when the answer comes back, the paragraph is only one rendering.

The same result could also render as:

table;

map;

graph;

model;

simulation;

dataset;

equations;

narrative explanation;

all pointing to the same underlying knowledge object.

That, to me, is the substantial transition you are describing:

from language primarily describing knowledge to language addressing and operating on explicit knowledge structures.

Subject–Verb–Object remains useful for human communication. But at Internet scale we need addressable objects + typed relations + operators + transformations + provenance + time + uncertainty + models + executable procedures.

That is closer to a language for working with reality than a language merely for talking about it.

Richard wrote: That is closer to a TOOL for working with reality than a spoken or sequential language merely for talking about it.

Can you make a 2000x800 png image that captures this part of our conversation clearly, completely and in an engaging way?

OpenAI GPT created:


---

*Images from the original article (inline position not available via the API):*

![](/assets/images/articles/HTmAxacX0AA1oPA.jpg)
