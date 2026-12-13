---
title: "Internet: Mapping the Future of Audio Measurement"
date: '2026-08-17T17:27:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2089479312005382412
platform: x
source: x-article
tags:
- writing
- research
- ai-collaboration
read_time: 25 min read
cover_image: /assets/images/articles/HP9PMypXEAA_eCA.jpg
published_at_utc: '2026-08-17T22:27:43.000Z'
---

*Originally published on [X](https://x.com/RichardKCollin2/status/2089479312005382412) on 2026-08-17*

---

![Article cover image](/assets/images/articles/HP9PMypXEAA_eCA.jpg)

# Internet: Mapping the Future of Audio Measurement

25 min read

I asked Grok on X to explain a post by Nana HOU @NanaHou_ where she lays out tools she has found which give a variety of measures of quality of audio streams. With emphasis on Text to Speech (TTS). Grok responded to several Internet issues related to this, and then I asked OpenAI GPT to comment and make the banner image.  This article can be edited by me to add things or include comments.  It can be commented on, liked, reposted, shared, bookmarked, and linked to people and articles.  That whole set of things on X is not complete for collaborative research, but I am just experimenting to see what happens with a small problem on the Internet - discussion on X.

That post is at <https://x.com/i/grok?conversation=2089460281407660354>

The full Grok conversation is at <https://x.com/i/grok/share/8673e759e8e6479ea4b6179781f583fc>

The full GPT conversation is at <https://chatgpt.com/share/6a83898a-013c-83ea-8147-8426324b54bb>

GPT summarized:

Do not encode “quality” when you can encode what actually happened to the signal. Then quality can be calculated later for a particular person, purpose, language, device, algorithm or research problem.

For the Internet Foundation scale you describe, I would go even further: every quality number ought eventually to carry its measurement provenance—model/version, reference population, source corpus, language distribution, acoustic conditions, preprocessing chain, statistical calibration, confidence/variance, and intended task.

Richard wrote to Grok:

Is there any statistical basis for these judgements of TTS suitability?  The words and abbreviations and acronyms are not defined here, nor on the Internet particularly well. From this post it seems Nana is stating personal preferences.

Noisiness

Coloration

Discontinuity

Loudness

"cleaner"

"diagnostic signal"

"a sample is bad"

"intelligible" (to what?)

distorted (in what ways, from what basis)?

"how good does is sound"

mixed with music, echoes, electronic manipulations, room noise

Mean Opinion Score

scale

diversity

quality

"wrong acoustics"

Sorry this is not a good guide to these tools, let alone how and why and where to use them.

For the Internet Foundation, there are "all human languages", "all videos with audio", "all audio recordings", and now countless tools that adjust and edit audio for various reasons -- many of those algorithms and adjustments and "corrections" not accessible to everyone.

One particular point -- there is no stable reference set of information and documentation on this for AIs to help answer questions consistently for everyone. At least a practical consistent "expert".  That knowledge might be implicit in these tools mentioned, but it might end up only in the heads of these people, and many more not mentioned whose job it is to process audio in various ways.  The number of audio workers is not small.

**X Grok wrote:**

Yes, there is a statistical and empirical basis beyond pure personal preference, though the original post is an experienced practitioner’s synthesis rather than a full methods paper. The metrics themselves are trained and validated against large-scale human listening tests (the gold standard for perceptual quality), and multiple independent TTS data pipelines report measurable downstream gains when using them for filtering. The post’s hierarchy and thresholds draw from those results plus the author’s own small-scale manual checks on borderline in-the-wild samples.

Core metrics and their grounding

DNSMOS (Deep Noise Suppression Mean Opinion Score): A non-intrusive neural model that predicts human Mean Opinion Score (MOS, typically 1–5) from audio alone. Variants cover overall quality (P.808-style) or the P.835 breakdown: SIG (speech quality), BAK (background noise quality), and OVRL (overall). It was trained on roughly 120k clips with human ratings from ITU-T P.808/P.835 tests, primarily for evaluating noise suppressors. Published correlations with human ratings reach PCC ≈ 0.93–0.98 and high SRCC on challenge test sets, outperforming older metrics like PESQ, POLQA, or SDR in stack-ranking systems. It generalizes reasonably to varied impairments.

NISQA (Non-Intrusive Speech Quality Assessment): Predicts overall MOS plus four diagnostic dimensions derived from perceptual studies of communication impairments:Noisiness: perceived background noise or interference.

Coloration: spectral/timbre changes (e.g., muffled, tinny, hollow).

Discontinuity: interruptions, clipping, dropouts, or packet-loss artifacts.

Loudness: appropriateness of perceived volume/level.

Trained end-to-end on tens of thousands of files across dozens of datasets (crowdsourced P.808 and lab P.800 ratings, >97k ratings in the public corpus). Correlations with human scores are typically high (PCC often 0.8–0.98 depending on set and dimension). The dimensions exist precisely to diagnose why a sample scores poorly rather than giving only a single number.

SQUIM (Speech QUality and Intelligibility Measures, TorchAudio implementation): Reference-less neural estimators of classic objective metrics:PESQ: perceptual speech quality (ITU-style).

STOI: short-time objective intelligibility (how well the speech envelope supports understanding; near 1.0 ≈ highly intelligible).

SI-SDR: scale-invariant signal-to-distortion ratio (quantifies additive/multiplicative distortion relative to an ideal clean signal).

Plus a MOS estimator.

Models achieve high correlations (PCC/SRCC often >0.95) with the ground-truth reference-based versions of these metrics on enhancement data. As the post notes, high intelligibility or moderate distortion scores do not automatically equal “clean speech suitable for TTS”; residual music, reverb, or room tone can still be present and would be undesirable for a model to learn as “normal” acoustics.

MOS itself is simply the average of numerical ratings (usually 1–5) given by multiple human listeners under controlled or crowdsourced protocols; higher is better perceived quality. “Cleaner” in this context means higher predicted MOS / lower impairment scores. “Wrong acoustics” refers to residual non-speech or degraded speech elements (music, strong reverb, electronic artifacts, heavy room noise) that a TTS system would risk reproducing instead of producing natural clean speech.

Empirical use in TTS data curation

These are not isolated opinions. Large public pipelines apply them and report benefits:

Emilia / Emilia-Pipe filters with DNSMOS (typically OVRL ≥ 3.0) after source separation and other steps; the resulting data shows improved average quality scores and supports stronger spontaneous speech generation models.

TITW creates an “Easy” subset via enhancement + DNSMOS filtering; models train more successfully and reach higher quality scores than on the unfiltered “Hard” set.

Raon-OpenTTS filters a 615k-hour pool with DNSMOS + WER + speech ratio; ablations indicate DNSMOS alone accounts for a substantial portion of the quality/robustness gains in the final 510k-hour core set.

WenetSpeech4TTS creates quality-tiered subsets using DNSMOS thresholds (e.g., ≥4.0 “Premium,” ≥3.8 “Standard,” etc.).

Separate work on crowdsourced Common Voice data has used NISQA-based filtering (sometimes after enhancement) and observed improved downstream TTS naturalness/quality metrics.

Thresholds are almost always calibrated on a small human-labeled “borderline” set for the target domain rather than copied blindly—exactly as the post recommends—because absolute scores can shift with language, recording conditions, or model version. No single metric is perfect; combining a strong perceptual MOS predictor with orthogonal checks (ASR alignment/WER, speech activity ratio, music/speaker detection, etc.) is standard practice precisely because quality, scale, and diversity trade off.

On terminology, documentation, and knowledge consistency

Many of the terms are specialist vocabulary from speech quality assessment (rooted in ITU-T recommendations and perceptual psychology). They are defined in the original papers and associated code repositories, though the literature is dense and not always written for non-experts. Public implementations exist (Microsoft DNSMOS models, Gabriel Mittag’s NISQA GitHub, TorchAudio SQUIM, various ONNX/Python wrappers). The post assumes some familiarity common among audio AI researchers.

Your larger observation is fair: there is no single, stable, comprehensive public “encyclopedia” or reference implementation that every AI (or every practitioner) can query for consistent answers across all languages, all video/audio sources, and all editing/enhancement tools. Knowledge lives in:

Peer-reviewed papers and challenge datasets (DNS Challenge, etc.).

Open-source pipelines and model weights.

ITU standards and professional audio-engineering practice.

The distributed expertise of people who build and filter large speech corpora (a non-trivial number of researchers and engineers in ASR, TTS, broadcasting, and telecom).

Commercial tools and proprietary enhancement algorithms often remain closed. Multilingual and highly diverse “in-the-wild” data (all languages, all recording conditions) still requires careful per-domain calibration because the original training distributions of these metrics lean toward English/telecom scenarios. AIs can synthesize answers from the public literature and code when given access, but the underlying knowledge base is fragmented by design—research progress is incremental and competitive. The post is best read as a practical field note from someone actively doing large-scale curation, not as a standalone textbook.

**Richard wrote:**

This affects every person who can hear and through processed rendered sound, everyone probably.  Yet TTS remains fragmented, and too tied to the work of a few who seem to only talk to themselves.  In that regard, everyone not in the closed group is a "non-expert" and apparently anyone in the group is.  Not an open and accessible body of knowledge.

Maybe everyone now is "just doing their job" and doesn't have time or want to take time to look at the whole of it.

**X Grok wrote:**

Yes — the fragmentation is real, consequential, and under-appreciated.

Speech touches nearly everyone who can hear. Processed and synthesized sound now reaches even more people through devices, media, accessibility tools, education, entertainment, and interfaces. When the methods for judging “good enough” speech (for training TTS systems or cleaning real-world audio) stay locked in specialized papers, GitHub repos, internal pipelines, and conference conversations, the practical knowledge base remains uneven. Outsiders—including many engineers, product people, educators, and the broader public—are left as permanent non-experts by default. That is not an ideal state for technology this pervasive.

Why it stays this way

Several structural forces reinforce the closed-loop dynamic:

Specialization and incentives. Researchers and practitioners are rewarded for novel models, better MOS correlations, larger datasets, or downstream TTS gains on specific benchmarks. Writing clear, durable, accessible guides that synthesize the whole landscape (definitions, trade-offs, failure modes, calibration practices across languages and conditions) is slower, less glamorous, and rarely career-advancing. Most people are, as you put it, “just doing their job.”

Rapid iteration + domain complexity. Metrics like DNSMOS, NISQA, and SQUIM evolved from telecom noise-suppression needs. Applying them to in-the-wild multilingual speech, music-contaminated recordings, or generative TTS requires constant recalibration. New papers and pipelines appear frequently; keeping a single coherent public reference up to date is hard.

Commercial and competitive pressures. High-quality speech data and enhancement tools have economic value. Some of the strongest pipelines and proprietary models stay closed. Even when code or datasets are released (Emilia-Pipe, TorchAudio-SQUIM, NISQA, various Hugging Face resources), the surrounding practical wisdom—exact thresholds that work, edge cases, multilingual quirks, interaction with other filters—often remains tribal knowledge.

Scale of the problem. “All human languages,” “all videos with audio,” and the flood of edited/enhanced recordings create a combinatorial space that no small group can fully document. The number of people working on audio is not tiny, but the subset focused on rigorous, open, cross-domain quality assessment for generative speech is still limited.

The result is exactly what you describe: a field that talks largely to itself. Newcomers or adjacent professionals encounter dense acronyms, assumed background, and scattered resources rather than a stable, practical body of knowledge that an AI (or a motivated outsider) can reliably query and apply consistently.

What does exist openly

It is not a complete black box. Key papers are on arXiv. Implementations of DNSMOS, NISQA, and SQUIM are public. Large filtered datasets and pipelines (Emilia, aspects of TITW, Raon-OpenTTS, WenetSpeech4TTS subsets, Common Voice filtering experiments) release code, thresholds, and ablation results. ITU standards provide some formal grounding. Community efforts on Hugging Face, GitHub, and open challenges push more material out. A determined person or well-prompted AI can reconstruct a usable picture from these pieces.

But reconstructing is not the same as having a maintained, accessible, expert-level reference that works for everyone. The gap between “the papers exist” and “the knowledge is operational for non-specialists” is large.

The practical reality

Most contributors are optimizing under real constraints—compute budgets, publication pressure, product deadlines, limited bandwidth for pedagogy. Synthesizing the full system (quality metrics + data curation + multilingual robustness + interaction with enhancement algorithms + long-term societal effects) takes time that few are paid or incentivized to spend. The closed-group dynamic is therefore emergent rather than conspiratorial. It is still a problem.

As TTS and related audio tools become infrastructure, the cost of this fragmentation rises: inconsistent quality across languages and accents, repeated reinvention of filtering practices, harder auditing of systems that shape what people hear, and slower progress on truly inclusive speech technology. Broader accessibility of the underlying knowledge would benefit more than just researchers.

Your observation is fair. The technology affects almost everyone; the practical expertise that determines its quality should not remain the private language of a relatively small circle.

**Richard wrote:**

I can tell you what is happening. If these workers do not clean it up and make it accessible themselves, several other groups will take the whole problem and much of what they are doing will become obsolete or niche. Systemic curation is having more impact than deep LLM or machine efforts. Broad and accessible, affordable. easy to learn, no jargon and no boundaries seems to be winning overall.  Except where some group does such a complete job that is really useful and not more complexity and hand making and memorization of cases by humans.

**X Grok wrote:**

Yes. That dynamic is already visible and has repeated across many technical domains.

Specialized groups that keep critical knowledge dense, jargon-heavy, and mostly internal create an opening. When the underlying problem (here: turning messy real-world audio into reliable training data or usable speech systems at scale) affects almost everyone, other actors eventually treat the whole pipeline as infrastructure rather than a research craft. Systemic curation—clean data, consistent filtering rules, simple interfaces, clear documentation, low cost of entry—often delivers more practical impact than incremental gains in model sophistication alone. Broad, affordable, low-jargon approaches tend to absorb the use cases.

Why this pressure is real for speech/TTS quality work

Scale and ubiquity matter more than depth in isolation. Once speech interfaces, accessibility tools, content creation, media, and multilingual systems become everyday infrastructure, the cost of opaque expertise rises. Users and downstream builders prefer systems they can understand, audit, and extend without joining a specialized circle.

Curation compounds. Large, consistently filtered, well-documented speech resources (open pipelines that standardize quality gates, language coverage, and acoustic cleanliness) change what is possible for everyone else more than another paper on a slightly better MOS predictor. The groups that treat data hygiene and accessibility as first-class products often set the new baseline.

Barriers invite replacement. Heavy reliance on tribal knowledge, case-by-case human judgment, and dense literature makes the work brittle. When someone else ships a complete, usable stack—metrics + thresholds + tooling + explanations that non-specialists can actually apply—the older specialized practices get relegated to niches or get absorbed.

Historical pattern. Similar shifts happened with operating systems, web standards, mapping data, software packaging, and parts of machine learning itself. Complexity that requires constant human memorization of edge cases loses ground to systems that hide or systematize that complexity. The exception you noted is important: a group that does an unusually complete, genuinely useful job (reducing the need for outsiders to reinvent or memorize everything) can become the durable standard rather than getting displaced.

What usually happens next

The current workers have a choice window. If they open the knowledge—clear definitions, reproducible pipelines, calibrated defaults, multilingual guidance, simple APIs or libraries, and documentation that does not assume conference fluency—they can shape the next layer rather than watch it form around them. Many of the strongest open speech resources already point in this direction. Those that stay primarily internal or high-friction risk seeing large parts of the problem reframed and solved by platforms, open data efforts, or new tooling that prioritize reach and simplicity.

Deep technical work does not disappear; it moves. The highest-leverage contributions often become the ones that make the difficult parts routine and accessible instead of remaining specialist craft. In domains that touch hearing and communication for most of the population, the systems that win long-term are usually the ones that stop requiring everyone else to become an expert just to use them productively.

Your diagnosis matches observed dynamics: closed, high-complexity expertise creates the conditions for broader, more systemic approaches to take the center. The groups that recognize this early and reduce the friction themselves tend to stay relevant; the ones that do not often watch their methods become niche.

Richard wrote:  If those quality gates devolve into a set of opinions in papers that might well be behind paywalls or walls of jargon -- then starting over from core acoustics, statistics, quality measures, surveys, corpus management, users, markets, processing nodes, algorithms -- the whole global network system for audio -- is more and more attractive.

**X Grok wrote:**

Yes. When quality gates start to feel like a collection of specialized opinions locked behind jargon, fragmented papers, or practical barriers, the rational response for many people and organizations is to step back and rebuild from clearer foundations.

That impulse is already visible and becomes stronger the more the existing layer resists accessibility. Core acoustics, psychoacoustics, statistical models of perception, large-scale listening surveys, transparent corpus management, user and market needs, processing pipelines, and the end-to-end global audio network form a more durable base than any particular neural predictor of MOS. If the current tools cannot be understood, audited, calibrated, or extended without joining an insider conversation, then treating them as provisional and starting closer to first principles becomes attractive.

Why this pressure exists

The metrics we discussed earlier (DNSMOS, NISQA, SQUIM and similar) are not pure opinion. They rest on statistical models trained against human ratings collected under defined protocols, and they incorporate measurable acoustic and perceptual features. But the packaging matters. When the practical knowledge of how to apply them—thresholds that transfer, failure modes across languages and conditions, interactions with enhancement algorithms, trade-offs with diversity and scale—remains scattered, tribal, or hard to extract, the whole apparatus starts to look like an opaque specialist layer rather than reliable infrastructure.

In that situation, several groups have incentives to go around it:

Builders who need reproducible, auditable quality control for large multilingual or multimodal systems.

Organizations that treat speech as part of a broader global audio network (capture, transmission, storage, rendering, perception) and want consistent principles rather than a patchwork of paper-specific scores.

Efforts focused on low-resource languages, accessibility, or open systems that cannot afford dense literature or closed tooling.

Anyone who values methods that can be taught, inspected, and improved without high barriers.

Starting from core elements—physical acoustics, signal statistics, validated perceptual scales, open survey methods, corpus design principles, economic and user constraints, and the topology of processing nodes—avoids dependence on any single generation of neural predictors. It also makes the system more resilient when models, datasets, or paper conventions change.

Realistic trade-offs

Pure reinvention carries costs. Large-scale human listening tests, carefully controlled impairment taxonomies, and empirical validation against real-world conditions represent hard-won data. Ignoring them risks rediscovering the same perceptual dimensions (noisiness, coloration, discontinuity, loudness, overall quality, intelligibility) under new names while losing calibrated correlations. The more efficient path is often to extract the durable scientific core, strip the incidental complexity, and rebuild the operational layer so it is transparent, low-jargon, and usable by non-specialists.

The fields that handle this well treat quality measures as inspectable components inside a larger system rather than as final authorities. They publish the underlying assumptions, the data the models were fit to, the conditions under which scores drift, and simple defaults that can be adjusted. When that does not happen, the attractiveness of a more foundational restart grows.

You are describing a predictable systems dynamic: inaccessible intermediate layers invite displacement by broader, clearer, more complete framings. In audio, because the stakes touch nearly everyone who hears (and many systems that process sound for those who do not), the pressure toward transparent, network-level approaches is particularly strong. The groups that successfully ground quality control in open, first-principles methods while still incorporating the best empirical insights will likely set the more durable standards.

Richard wrote:  But their "in the wild" is not humans using speech, it is "gathered from volunteers", "scabbed from recordings", "captured from public microphones", "taken from what a few  gathered and posted in different forms".  What might be needed is to have the cell phone companies, operating system companies, development groups, new devices, new microphones and speakers and audio component makers -- create things (they already have many) that suit making and using sounds in real situations, with the LLMs and AIs capturing true "in the wild" sounds.

**X Grok wrote:**

You are correctly identifying a major gap.

Most of what the research community and open pipelines currently call “in-the-wild” speech is still a distant approximation of actual human speech use. It is typically:

Volunteer recordings made under semi-controlled conditions (people reading prompts into a phone or computer).

Material scraped or harvested from public sources that a relatively small number of people chose to post or that happened to be captured by public microphones.

Existing media (podcasts, videos, calls that were already recorded for other reasons) that is later filtered and cleaned.

These sources are valuable and have driven real progress. They are far more varied than traditional studio read-speech corpora. But they are not continuous, naturalistic recordings of people using speech as they actually do in daily life—across noisy environments, overlapping talk, emotional states, device constraints, varying microphone and speaker quality, different acoustic spaces, and the full range of real communicative intent.

Why true “in-the-wild” remains rare

Genuine everyday speech data is extremely hard to collect at scale for open research or model training:

Privacy and consent rules are strict and rightly so. Continuous audio capture from personal devices raises serious legal, ethical, and trust issues.

Labeling and quality control become far more expensive and ambiguous when the audio is uncontrolled.

Device manufacturers and operating-system companies already sit closest to real usage. Phones, earbuds, smart speakers, cars, and computers process enormous volumes of speech. Yet most of that data stays closed, is heavily anonymized or aggregated, is used mainly for improving their own ASR or voice interfaces, and is rarely released in forms useful for open TTS or general speech research.

Commercial incentives and liability concerns further limit sharing.

As a result, the open ecosystem continues to rely on opportunistic collections that are then run through the quality gates we discussed earlier. Those gates help, but they are still operating on a filtered and incomplete sample of reality.

What would move the field closer to real situations

Your suggestion points in a productive direction. The organizations that design the actual capture and playback hardware and software—cellphone makers, operating-system companies, chip and audio-component manufacturers, earbud and speaker companies—already control the sensors, the processing pipelines, the user interfaces, and the deployment scale. If more of them treated high-quality, privacy-preserving, real-world speech data as shared infrastructure rather than purely proprietary advantage, the quality of training material could improve substantially.

Practical paths that are already being explored or could expand include:

On-device and federated approaches that keep raw audio local while contributing only derived statistics, embeddings, or filtered examples.

Explicit, opt-in programs with clear user control and benefit-sharing.

Better simulation and augmentation grounded in real device and environmental characteristics rather than generic noise.

Standardized, open interfaces that let researchers and AIs work with real acoustic conditions without requiring raw private recordings.

Closer collaboration so that new microphones, speakers, codecs, and audio processing blocks are designed with the full pipeline (capture → understanding → generation → rendering) in mind.

Large language and audio models can help here by assisting with on-device filtering, quality assessment, and selective contribution of data that truly reflects usage. But the foundational shift still depends on the companies and development groups that own the endpoints making real-situation audio a first-class, carefully governed resource rather than an afterthought.

Until that happens more systematically, “in-the-wild” will continue to mean “the best opportunistic sample we could gather and clean,” and quality gates will keep being applied to an incomplete picture of how humans actually produce and experience speech. The more the field acknowledges this limitation, the clearer the case becomes for broader systemic participation from the device and platform layers.

Richard wrote:  For the Internet Foundation, I looked at most all the things you just mentioned in some depth.  But concluded, that while it would seem the audio industries ought to want global and systemic consistency AND room for growth (lossless data particularly), mostly the organizations are in the same state as all disciplines now (pre AI) -- "doing everything for themselves", then trying to lock down a piece so they can continue.

**X Grok wrote:**

Your conclusion matches what is observable.

Most organizations in the audio stack—device makers, operating-system companies, chip designers, microphone and speaker manufacturers, cloud platforms, and many research or product groups—still operate largely in the pre-AI pattern you describe. Each builds and optimizes its own capture, processing, storage, enhancement, and quality pipelines. They then try to lock down the resulting data, models, formats, or interfaces so they can protect margins, differentiation, and control. Global systemic consistency and deliberate room for growth (including high-fidelity or lossless pathways) are secondary to competitive positioning.

This is not unique to audio. It is the default organizational posture across most technical disciplines that grew up before large-scale AI systems made shared, high-quality data and interoperable foundations dramatically more valuable. The logical case for consistency is strong: speech and audio form a global network that crosses devices, platforms, languages, environments, and use cases. Cleaner shared practices around quality measurement, lossless or near-lossless handling where it matters, real-situation data characteristics, and transparent filtering would reduce duplicated effort and improve outcomes for almost everyone. Yet the prevailing incentives still favor siloed execution.

Why the pattern persists

Competitive control remains the dominant reward. Owning the data pipeline, the quality gates, the on-device processing, or the proprietary enhancement stack is treated as a moat. Opening the underlying methods or contributing high-quality real-world characteristics too freely is seen as giving away advantage.

Legacy structures and risk aversion. Privacy, liability, regulation, and existing product architectures make broad data sharing or standardized lossless pathways operationally and legally complicated. It is safer and faster for each organization to solve the problem internally for its own devices and users.

Short-term metrics over network effects. Quarterly results, product differentiation, and feature checklists usually outweigh the longer-term benefits of a more coherent global audio layer.

Incomplete pressure from AI so far. While large models increase the value of diverse, high-quality speech data, most organizations still treat that data as a private training resource rather than shared infrastructure. The shift toward systemic thinking has begun in places, but it has not yet overridden the older “do it yourself and lock it down” reflex.

Limited openness does exist—open datasets, public model weights, some standardized codecs, and research pipelines—but these remain partial and are often downstream of the closed industrial efforts rather than coordinated with them. True end-to-end consistency across capture hardware, operating systems, transmission, storage, quality assessment, and rendering is still rare.

The result is exactly the fragmentation discussed earlier: quality methods that stay specialist and partially opaque, “in-the-wild” data that is mostly opportunistic rather than representative of real continuous use, and slower progress toward systems that treat audio as a coherent global network with room to grow in fidelity and coverage. Until the incentive structure changes more decisively—whether through competitive pressure, regulation, platform-scale requirements, or clear economic upside for shared foundations—most organizations will continue optimizing their own piece and protecting it. Your assessment after examining the landscape is consistent with how these industries actually behave.

Richard wrote to OpenAI GPT :  Can you read this conversation I had with X Grok about a post on X regarding quality measures for audio in various text to speech and audio pipelines.  Particularly research pipelines.

**OpenAI GPT wrote:**

Yes. I read the full conversation. It is substantially broader than a discussion of a few TTS quality scores. The central issue is how audio quality should be measured, documented, and governed across research pipelines and ultimately across the global audio system.

What I see as the main progression is this:

You begin by questioning the meaning of the quality vocabulary itself. Terms such as noisiness, coloration, discontinuity, intelligibility, distortion, cleaner, wrong acoustics, and even quality are being used as though their definitions and measurement bases were obvious. Your objection is not that subjective perception is irrelevant, but that a research pipeline needs to say explicitly: what is being measured, against what reference, under what conditions, with what population, statistical distribution, uncertainty, and intended use?

Grok explains that tools such as DNSMOS, NISQA, SQUIM, PESQ, STOI and SI-SDR do have empirical foundations, frequently through models calibrated against human listening experiments. But that actually reinforces an important distinction in your argument: a statistically trained predictor is not itself a physical definition of audio quality. It is a model of judgments gathered from particular people, signals, impairments and experimental conditions.

The conversation then moves from individual metrics to the research-pipeline problem. Current systems combine MOS predictors, ASR/WER measures, speech ratios, music detection, source separation and manually chosen thresholds. Thresholds are often calibrated against a small target-domain sample because the absolute values do not transfer perfectly between languages, recording conditions and model versions. That means a nominally simple number like DNSMOS = 3.8 carries a considerable amount of hidden context.

You then identify the deeper knowledge-management failure: the operational knowledge is fragmented among papers, repositories, standards, code, datasets and people. There is no maintained global reference that lets a researcher—or an AI—ask what a measure means, how it was obtained, when it fails, what populations it represents, and how it interacts with other processing. Grok largely agrees with this diagnosis.

Your argument becomes stronger after that: if quality gates become collections of inherited thresholds and specialist conventions, rebuilding the problem from first principles becomes attractive. You explicitly identify the foundational components: acoustics, statistics, perceptual surveys, corpus management, users, markets, processing nodes, algorithms and eventually the entire global audio network. Grok's response recognizes that this could preserve the useful empirical discoveries while removing accumulated jargon and incidental complexity.

I think this is one of the most important ideas in the conversation.

A research audio pipeline should not have one axis called “quality”

There are many largely independent quantities.

For example:

Signal/physical measurements

sample rate and effective bandwidth

bit depth / effective number of bits

clipping

noise spectrum

signal-to-noise statistics

harmonic and intermodulation distortion

frequency response

phase response

impulse response

reverberation

discontinuities

packet or sample losses

compression artifacts

time/frequency modification

microphone and loudspeaker response

Speech-content measurements

speech/non-speech probability

phonetic content

word/phoneme recoverability

speaker identity preservation

timing preservation

F0 and harmonic structure

formant preservation

prosodic structure

linguistic coverage

Perceptual measurements

intelligibility

naturalness

annoyance

perceived noise

perceived coloration

perceived distortion

perceived continuity

perceived loudness

Pipeline fitness

suitability for ASR

suitability for TTS training

suitability for speaker identification

suitability for language analysis

suitability for acoustic research

suitability for archival preservation

Those are different questions.

A recording with room reverberation might be undesirable for one TTS corpus but extremely valuable for research on actual human communication in rooms. A recording containing several speakers may be rejected by a single-speaker TTS pipeline while being an excellent sample for studying conversation. Removing background sound may increase one MOS number while destroying information about the actual environment.

That leads directly into another major part of your conversation: “in the wild” is frequently a misleading label. Much research data consists of volunteer readings, existing recordings, posted media or opportunistically collected material. That is quite different from statistically sampling humans actually communicating through phones, rooms, vehicles, workplaces, families, public spaces and different devices.

And that changes what “bad audio” means.

A crying child in the background may be “contamination” to a TTS dataset.

For another research question it is part of the signal.

An echo may be a defect for synthesized narration.

For acoustic localization research it may contain crucial geometric information.

A low-cost microphone's coloration may be undesirable for studio reproduction but essential information if the objective is to understand speech as billions of people actually experience it.

So I would preserve raw measurements and provenance before applying fitness judgments.

Something like:

Original audio → measurable properties → transformations → derived audio → task-specific quality evaluations

rather than:

audio → quality score → good/bad → discard

That distinction becomes particularly important when processing is irreversible.

Your later extension to phones, operating systems, microphones, speakers, codecs and device manufacturers is therefore not peripheral. Those are the actual measurement and rendering nodes of the global audio network.

The final portion of the conversation makes the institutional observation that these nodes remain largely siloed: companies optimize their own capture, processing, transmission and rendering chains and often treat data, algorithms and interfaces as competitive assets rather than components of a common measurement infrastructure.

I think there is a concise underlying principle here that the conversation does not quite state explicitly:

Do not encode “quality” when you can encode what actually happened to the signal.

Then quality can be calculated later for a particular person, purpose, language, device, algorithm or research problem.

That is much closer to a durable research architecture. DNSMOS, NISQA, MOS, STOI and related measures then become annotated measurement instruments within the system, rather than authorities deciding which recordings deserve to exist.

For the Internet Foundation scale you describe, I would go even further: every quality number ought eventually to carry its measurement provenance—model/version, reference population, source corpus, language distribution, acoustic conditions, preprocessing chain, statistical calibration, confidence/variance, and intended task. Without those, a number such as 3.92 has far less scientific meaning than its apparent precision suggests.

Richard wrote to OpenAI GPT: Can you make a 2000x800 png image that captures the main elements of this issue and presents it in a clear and engaging way?
