---
title: "Speech Patterns and Computable Culture - Tools for Working With Reality"
date: '2026-10-01T22:03:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2105856279134515559
platform: x
source: x-article
format: x-content-state-html
tags:
- writing
- research
- ai-collaboration
read_time: 31 min read
cover_image: /assets/images/articles/HTmA4YAWEAAZuxi.jpg
published_at_utc: '2026-10-02T03:03:56.000Z'
---

<p class="x-unstyled">Full conversation with OpenAI GPT at<br>
<a href="https://chatgpt.com/share/6abf1ef2-bec0-83ea-9b06-a150e53b3318" target="_blank" rel="noopener">https://chatgpt.com/share/6abf1ef2-bec0-83ea-9b06-a150e53b3318</a></p>

<p class="x-unstyled">Systemics, Patterns and Evolution of Human and AI Speech on the Internet</p>

<p class="x-unstyled"><strong>Richard wrote:  </strong>Has anyone studied the tempo, emphasis, prosody, patterns, or &quot;reports&quot;, &quot;stories&quot;, &quot;documentaries&quot; on the Internet?  It seems that there are certain patterns of speech and delivery now.  Some of it seems to be AI or AIs are picking up some patterns and repeating them.  </p>

<p class="x-unstyled">Since LLMs are statistical methods with long token contexts, has anyone used that to find patterns in phrases, clauses, sentences, paragraphs and fairly short sections of text of spoken speech?</p>

<p class="x-unstyled"><strong>OpenAI GPT created: </strong>Yes. And there is considerably more work on this than I initially expected. But it is scattered among several research communities that often use different terminology for closely related phenomena.</p>

<p class="x-unstyled">The closest description of what you are hearing might be <strong>a changing grammar of spoken presentation</strong>: not grammar in the narrow sense of syntax, but recurring combinations of lexical choices, clause shapes, rhetorical moves, pauses, emphasis, pitch contours, timing, and story structure.</p>

<p class="x-unstyled">There is strong precedent for studying exactly this kind of pattern</p>

<p class="x-unstyled">One older and particularly relevant tradition is Douglas Biber&#x27;s <strong>multi-dimensional register analysis</strong>. Instead of asking whether one phrase occurs frequently, it measures many features together and asks which features repeatedly co-occur in particular kinds of communication. Studies have distinguished things such as involved versus informational discourse, narrative versus non-narrative discourse, explicit versus context-dependent reference, stance, persuasion, and other dimensions. The method has been applied to spoken language and to Internet registers. <a href="https://journals.sagepub.com/doi/abs/10.1177/0075424216628955?utm_source=chatgpt.com" target="_blank" rel="noopener">Sage Journals</a></p>

<p class="x-unstyled">That already gets surprisingly close to your observation:</p>

<ul>
  <li><strong>reports, documentaries, explanations, stories, interviews, commentary, etc. acquire characteristic statistical &quot;shapes.&quot;</strong></li>
</ul>

<p class="x-unstyled">But traditional register analysis largely treats the transcript as text.</p>

<p class="x-unstyled">There is a parallel field studying <strong>prosody</strong>: fundamental-frequency contours, pitch accents, stress, intensity, timing, pauses, phrase-final lengthening, speaking rate and similar features. Newsreaders, for example, have been shown to package information systematically using prominence and expressive behavior. <a href="https://www.sciencedirect.com/science/article/pii/S009544700900062X?utm_source=chatgpt.com" target="_blank" rel="noopener">ScienceDirect</a></p>

<p class="x-unstyled">There is even direct evidence that broadcast delivery styles change historically. One study automatically analyzed French broadcast-news recordings spanning six decades and found measurable changes in mean pitch, pitch movement associated with emphasis, vowel duration, and pre-pausal lengthening. In other words, something like a recognizable &quot;1940s newsreader voice&quot; versus a later newsreader voice can actually be measured rather than merely perceived. <a href="https://pubmed.ncbi.nlm.nih.gov/22783635/?utm_source=chatgpt.com" target="_blank" rel="noopener">PubMed</a></p>

<p class="x-unstyled"><strong>That seems particularly relevant to what you are hearing now.</strong></p>

<p class="x-unstyled">And people really do copy speech patterns</p>

<p class="x-unstyled">There is a substantial literature on <strong>prosodic entrainment</strong>: speakers partially adapting their pitch, timing, rhythm and other properties toward other speakers. Researchers have developed many different quantitative ways of measuring it—including convergence, synchrony, cross-correlation and recurrence methods. <a href="https://pubs.asha.org/doi/10.1044/2023_JSLHR-23-00094?utm_source=chatgpt.com" target="_blank" rel="noopener">ASHA</a></p>

<p class="x-unstyled">So there are at least three mechanisms that can produce the convergence you are noticing:</p>

<ul>
  <li><strong>human → human</strong>, through imitation and shared professional conventions;</li>
  <li><strong>AI → human</strong>, when people repeatedly hear AI narration or use AI-written scripts;</li>
  <li><strong>human → AI → human</strong>, because models learn statistical regularities in human material and then produce especially typical versions of those regularities, which humans subsequently encounter and imitate.</li>
</ul>

<p class="x-unstyled">The third possibility is especially interesting, but observing similarity alone cannot establish that causal chain. Platform incentives, editing conventions, journalism schools, script templates, advertising practice and ordinary cultural imitation can produce the same statistical signature.</p>

<p class="x-unstyled">LLMs are now being used at approximately the scale you suggested</p>

<p class="x-unstyled">And your point about their long context is important.</p>

<ul>
  <li>Instead of analyzing isolated words, researchers now use transformers and LLMs to identify units and structures extending across words, clauses and sentences.</li>
  <li>For example, a 2023 system called <strong>PSST!</strong> uses a transformer to identify <em>intonation-unit boundaries</em> directly in conversational speech. Interestingly, the model&#x27;s decisions depend substantially on lexical/syntactic information as well as acoustics. <a href="https://aclanthology.org/2023.conll-1.31/?utm_source=chatgpt.com" target="_blank" rel="noopener">ACL Anthology</a></li>
  <li>A 2024 study used LLM methods together with manually identified prosodic breaks to segment spontaneous speech into discourse units. Prosodic information improved the segmentation. <a href="https://aclanthology.org/2024.codi-1.5/?utm_source=chatgpt.com" target="_blank" rel="noopener">ACL Anthology</a></li>
</ul>

<p class="x-unstyled">And this year, researchers explicitly proposed <strong>paragraph segmentation of spoken material</strong> as a task. Their datasets include TED talks and YouTube speech, and they use LLMs to discover where paragraph-like boundaries ought to occur in a continuous transcript. <a href="https://aclanthology.org/2026.lrec-1.55/?utm_source=chatgpt.com" target="_blank" rel="noopener">ACL Anthology</a></p>

<p class="x-unstyled">So the hierarchy is becoming computationally accessible:</p>

<ul>
  <li><strong>sound → word → prosodic phrase → clause → discourse unit → sentence → paragraph-like unit → topic/story segment</strong></li>
</ul>

<p class="x-unstyled"><strong>That is almost exactly the hierarchy in your question.</strong></p>

<p class="x-unstyled">Stories are being analyzed this way too</p>

<ul>
  <li>There is also work on finding <strong>narrative content inside podcast conversations</strong>. One project analyzed a corpus of roughly 100,000 podcast episodes and trained systems to recognize which transcript portions constitute narratives. <a href="https://aclanthology.org/2024.eacl-long.161/?utm_source=chatgpt.com" target="_blank" rel="noopener">ACL Anthology</a></li>
  <li>A newer study explicitly uses language models to identify <strong>narrative frames in podcasts</strong>—not merely what people discuss, but <em>how they construct the story around it</em>. <a href="https://arxiv.org/abs/2511.05310?utm_source=chatgpt.com" target="_blank" rel="noopener">arXiv</a></li>
  <li>And a particularly useful resource appeared in 2025: the <strong>Structured Podcast Research Corpus</strong>, with more than <strong>1.1 million podcast transcripts</strong> and, for roughly 370,000 episodes, speaker turns and audio features as well. That is getting toward genuinely Internet-scale study of spoken presentation. <a href="https://aclanthology.org/2025.acl-long.1222/?utm_source=chatgpt.com" target="_blank" rel="noopener">ACL Anthology</a></li>
</ul>

<p class="x-unstyled"><strong>Your AI suspicion also has measurable counterparts</strong></p>

<p class="x-unstyled">Researchers are increasingly finding that LLM output has characteristic distributions rather than merely characteristic words.</p>

<ul>
  <li>One 2025 study measured lexical, syntactic and semantic diversity and found systematic differences between human and LLM output, including less diversity in model-generated language. <a href="https://aclanthology.org/2025.tacl-1.69/?utm_source=chatgpt.com" target="_blank" rel="noopener">ACL Anthology</a></li>
  <li>Another study covering 11 LLMs and eight domains found that newer models showed striking similarity to one another in some stylistic measurements—described by the authors as <strong>homogenization of machine-generated texts</strong>. <a href="https://aclanthology.org/2025.emnlp-main.1163/?utm_source=chatgpt.com" target="_blank" rel="noopener">ACL Anthology</a></li>
  <li>A 2026 analysis of LLM versus human news writing likewise found reduced syntactic and especially lexical diversity in newer instruction-tuned models. <a href="https://aclanthology.org/2026.acl-long.1803/?utm_source=chatgpt.com" target="_blank" rel="noopener">ACL Anthology</a></li>
  <li>There is even diachronic research now looking for changes in real human corpora during the GenAI period. A 2026 study of more than 37,000 NLP papers found post-LLM-era changes in vocabulary and stylistic features; LLM-modified passages tended toward particular syntactic constructions, longer/more complex words and lower lexical diversity. That does not prove all observed historical change was caused by AI, but it demonstrates that this question can be tested statistically. <a href="https://aclanthology.org/2026.lrec-1.142/?utm_source=chatgpt.com" target="_blank" rel="noopener">ACL Anthology</a></li>
  <li>And researchers working on synthetic-speech detection are explicitly using <strong>prosody itself</strong> as a signal because generated speech has measurable prosodic regularities that can survive changes in codec and recording channel. <a href="https://www.sciencedirect.com/science/article/abs/pii/S0167639325000986?utm_source=chatgpt.com" target="_blank" rel="noopener">ScienceDirect</a></li>
</ul>

<h3 class="x-header-two">I think there is still a conspicuous missing experiment</h3>

<p class="x-unstyled">I did <strong>not</strong> find a mature Internet-wide study that combines all of these into one longitudinal measurement:</p>

<p class="x-unstyled"><strong>what people say + how clauses are constructed + how short narratives are organized + exactly how those structures are spoken + how those patterns spread among sources + how those distributions have changed before and after widespread LLM/TTS use.</strong></p>

<p class="x-unstyled">The pieces exist, but they are mostly separate.</p>

<p class="x-unstyled">And it would now be quite practical to represent every recording simultaneously at several time scales:</p>

<ul>
  <li><strong>10–20 milliSeconds:</strong> spectral/acoustic measurements;</li>
  <li><strong>phoneme/syllable:</strong> duration, stress, F0, intensity;</li>
  <li><strong>word:</strong> lexical choice, prominence and timing;</li>
  <li><strong>phrase/intonation unit:</strong> F0 contour, rhythm, pause structure;</li>
  <li><strong>clause/discourse unit:</strong> syntax, stance, emphasis, information structure;</li>
  <li><strong>sentence:</strong> construction and rhetorical function;</li>
  <li><strong>paragraph/15–60 second window:</strong> argument or narrative move;</li>
  <li><strong>whole item:</strong> report, story, documentary, explanation, advertisement, commentary, interview, etc.</li>
</ul>

<p class="x-unstyled">Then I would <em>not</em> start by asking the LLM to label things &quot;AI-like.&quot; I would let the distributions emerge.</p>

<p class="x-unstyled">For every segment, one could make a combined vector something like:</p>

<ul>
  <li>Words + Syntax + DiscourseRelations + SemanticEmbedding + F0Contour + IntensityContour + Durations + Pauses + SpeakingRate + EmphasisLocations + Speaker + Source + Date + Genre;</li>
</ul>

<p class="x-unstyled">Then find recurring sequences.</p>

<p class="x-unstyled">You might discover, for example, that what sounds subjectively like one &quot;AI documentary voice&quot; is actually a repeated structure such as:</p>

<ul>
  <li>short assertion → 300 milliSecond pause → explanatory clause → emphasized contrast → three-item expansion → lowered final pitch → transition phrase;</li>
</ul>

<p class="x-unstyled">And separately discover that the accompanying language has a recurring semantic/rhetorical sequence:</p>

<ul>
  <li>claim → context → complication → reversal → significance;</li>
</ul>

<p class="x-unstyled">Those are much more informative objects than detecting a handful of suspicious words.</p>

<p class="x-unstyled">Most importantly, <strong>the same analysis could be run backward through archived recordings</strong>. One could ask when each pattern appears, how quickly it spreads, which genres use it first, whether humans preceded the AI systems, whether AI systems exaggerate an existing human convention, and whether human speakers subsequently converge toward the model-generated distribution.</p>

<p class="x-unstyled">That would turn your impression—&quot;people and AIs seem to be repeating a new style of telling things&quot;—into something quantitatively testable. And unlike simple AI-text detectors, it could expose the actual phrase, clause, narrative and prosodic structures responsible for the impression.</p>

<p class="x-unstyled"><strong>Richard wrote:  </strong>Yes, the longer context (many words even many dozens of word) their sequences, might after use in society where billions of times or trillions of times things are use &quot;unconsciously&quot; or &quot;not really explicitly&quot; by AI text to voice, and carry hidden &quot;sounds of AIs&quot; or &quot;a way of speech&quot;.  I am old enough to remember TV and radio newscasters, game show hosts, movies, TV, movies, radio, announcers -- that changed the way people heard knowledge and then also repeated it.  Stable longer period patterns that fit human capabilities and communication -- might be learned, even as the words change (shorter time structures).</p>

<p class="x-unstyled"><strong>OpenAI GPT created:  </strong>Yes. I think that is the more interesting hypothesis than simply looking for “AI words.”</p>

<p class="x-unstyled">What may become culturally stable is a <strong>long-duration temporal form</strong>—a pattern lasting several seconds or tens of seconds—while the actual words, phonemes, and sentences occupying that form continually change.</p>

<p class="x-unstyled">Speech already has measurable temporal organization. Across languages, ordinary speech has strong acoustic modulation around roughly 2–10 Hertz, with a broad peak near 5 Hertz, roughly corresponding to syllabic-scale organization. Recent work explicitly argues that rhythm should be thought of in terms of <strong>timescales</strong>, rather than requiring a perfectly periodic beat. <a href="https://www.sciencedirect.com/science/article/pii/S0149763416305668?utm_source=chatgpt.com" target="_blank" rel="noopener">ScienceDirect</a></p>

<p class="x-unstyled">But what you are pointing to extends considerably slower than that.</p>

<p class="x-unstyled">You might have nested structures something like this:</p>

<ul>
  <li><strong>100–300 milliSeconds:</strong> phoneme and syllable events.</li>
  <li><strong>0.5–2 seconds:</strong> words, stresses, short phrases.</li>
  <li><strong>2–8 seconds:</strong> clause-level pitch and intensity arcs.</li>
  <li><strong>5–20 seconds:</strong> explanation/reporting patterns.</li>
  <li><strong>15–60 seconds:</strong> rhetorical or narrative cycles.</li>
  <li><strong>minutes:</strong> overall style of a report, documentary, sermon, sales pitch, news item, podcast segment, etc.</li>
</ul>

<p class="x-unstyled">The numerical boundaries would have to come from measurements rather than being imposed beforehand.</p>

<p class="x-unstyled">And importantly, the <strong>20-second pattern doesn&#x27;t have to contain the same words</strong>.</p>

<p class="x-unstyled">For example, imagine a repeatedly learned form:</p>

<p class="x-unstyled">quiet setup → accelerating explanation → small pause → emphasized proposition → supporting detail → pitch rise → contrast → longer pause → low-pitch conclusion;</p>

<p class="x-unstyled">Next time, every word could be different and the semantic subject could be completely different. Yet a listener might immediately recognize:</p>

<p class="x-unstyled"><em>&quot;That sounds like one of those Internet documentary narrations.&quot;</em></p>

<p class="x-unstyled">That recognition may be perfectly real even though it is difficult for the listener to state exactly what they recognized.</p>

<p class="x-unstyled">There is evidence that machines can learn this kind of thing without anyone explicitly defining it. Google&#x27;s earlier <strong>Global Style Tokens</strong> work is particularly revealing: an unsupervised speech-synthesis model learned text-independent latent variables representing speaking styles, and those styles could be transferred to entirely different text. In other words, the machine discovered recurring acoustic/prosodic organizations by statistical learning rather than being told “this is the documentary style.” <a href="https://research.google/blog/expressive-speech-synthesis-with-tacotron/?utm_source=chatgpt.com" target="_blank" rel="noopener">Google Research</a></p>

<p class="x-unstyled">Newer systems are explicitly becoming <strong>hierarchical</strong>. Long-form TTS research now models inter-sentence context because synthesizing each sentence independently produces the wrong paragraph-level prosody. ContextSpeech, for example, carries text and speech context across sentences, while HiGNN-TTS explicitly extends prosodic modeling from within individual sentences to relationships between sentences. <a href="https://arxiv.org/abs/2307.00782?utm_source=chatgpt.com" target="_blank" rel="noopener">arXiv</a> Recent systems continue to model prosody hierarchically rather than as merely phoneme-by-phoneme intonation. <a href="https://aclanthology.org/2025.coling-main.352/?utm_source=chatgpt.com" target="_blank" rel="noopener">ACL Anthology</a></p>

<p class="x-unstyled">So the machinery capable of creating exactly the phenomenon you describe already exists.</p>

<ul>
  <li>There is another side to it: <strong>humans entrain too</strong>. Prosodic-entrainment researchers measure convergence and synchrony at local utterance scales, across larger stretches of conversation, and using continuous time-series methods. The fact that researchers obtain somewhat different answers at different timescales is itself significant: “speaking alike” isn&#x27;t one phenomenon. <a href="https://pubs.asha.org/doi/10.1044/2023_JSLHR-23-00094?utm_source=chatgpt.com" target="_blank" rel="noopener">ASHA</a></li>
</ul>

<p class="x-unstyled">Your historical observation therefore matters. Radio and television provide an earlier natural experiment.</p>

<p class="x-unstyled">A person growing up hearing:</p>

<ul>
  <li>radio announcers → newsreaders → game-show hosts → sports announcers → movie trailers → television documentaries → cable news → YouTube explainers → podcasts → TikTok narration → AI TTS</li>
</ul>

<p class="x-unstyled">has been exposed to generations of <strong>production conventions</strong>.</p>

<p class="x-unstyled">Some became conscious clichés. Others probably became implicit motor and perceptual habits.</p>

<p class="x-unstyled">AI changes the scale dramatically.</p>

<ul>
  <li>A particular human announcer might influence millions of listeners. But a text-generation/TTS pipeline can potentially produce the same latent structural tendencies <strong>billions of times</strong>, across thousands of nominally different voices and subjects. Humans then hear those structures; creators imitate successful content; recommendation systems amplify successful forms; LLMs ingest material containing those forms; future models generate them again.</li>
</ul>

<p class="x-unstyled">So there can be a loop:</p>

<ul>
  <li><strong>humans → recorded culture → training corpus → statistical model → generated text → TTS → Internet distribution → human perception → human imitation → new recordings → future training corpus</strong></li>
</ul>

<p class="x-unstyled">Nothing in that loop requires anybody to consciously decide, <em>“I shall speak in AI style.”</em></p>

<p class="x-unstyled">Nor does an AI have to possess anything analogous to human unconsciousness. Statistical training is sufficient. Repeated structures get represented because they improve prediction.</p>

<p class="x-unstyled">That suggests that <strong>“the sound of AI” may not primarily be a voiceprint</strong>.</p>

<p class="x-unstyled">It might instead be a distribution of long-duration structures.</p>

<p class="x-unstyled">Two entirely different synthetic voices—different sex, age, accent, pitch and timbre—could nevertheless share a recognizable temporal organization:</p>

<ul>
  <li>information density(t);<br>
pitch range(t);<br>
intensity(t);<br>
speaking rate(t);<br>
pause probability(t);<br>
semantic novelty(t);<br>
syntactic complexity(t);<br>
emphasis probability(t);<br>
sentence-boundary probability(t);<br>
rhetorical function(t);</li>
</ul>

<p class="x-unstyled">Now take those signals over 30 or 60 seconds.</p>

<p class="x-unstyled">Instead of doing an FFT only on the microphone waveform, do something analogous on those <strong>derived time series</strong>. Look for modulation frequencies, autocorrelation, recurrence, repeated state sequences and cross-correlations.</p>

<p class="x-unstyled">That particularly interests me in light of your observation because conventional speech analysis concentrates heavily around syllables, words, pitch accents and sentences. The ordinary acoustic modulation literature finds substantial speech organization around a few Hertz. <a href="https://www.sciencedirect.com/science/article/pii/S0149763416305668?utm_source=chatgpt.com" target="_blank" rel="noopener">ScienceDirect</a> <strong>Your proposed phenomenon could exist far below those frequencies</strong>, at periods of 5, 10, 20, 40 or 100 seconds.</p>

<p class="x-unstyled">I would therefore not initially call it &quot;AI detection.&quot; That prejudges the cause.</p>

<p class="x-unstyled">I would call the measurement something like <strong>long-context speech-pattern analysis</strong>.</p>

<ul>
  <li>Take Internet speech from known dates and sources—preferably going back many decades—and discover the recurring structures without labeling them AI/human first. Then afterward ask where each structure occurs.</li>
</ul>

<p class="x-unstyled">That could yield something much more interesting:</p>

<p class="x-unstyled"><strong>Pattern 1847</strong></p>

<ul>
  <li>First common in 1980s television documentaries.<br>
Expands in 2008–2015 YouTube explainers.<br>
Strongly represented in LLM-generated scripts after 2023.<br>
Extremely common in TTS narration after 2024.<br>
Begins increasing in unscripted human recordings afterward.</li>
</ul>

<p class="x-unstyled">Or perhaps the reverse:</p>

<p class="x-unstyled"><strong>Pattern 721</strong></p>

<ul>
  <li>Barely detectable historically.<br>
Appears strongly across several unrelated TTS systems.<br>
Appears later in human-produced Internet speech.</li>
</ul>

<p class="x-unstyled">That second result would be genuine evidence for something reasonably described as a <strong>learned “sound of AI” propagating into human culture</strong>.</p>

<p class="x-unstyled">And because the analysis works on nested temporal structure rather than particular vocabulary, <strong>changing every noun and verb would not make the pattern disappear.</strong></p>

<p class="x-unstyled">That is the part of your suggestion I think is unusually important: <strong>the long-lived cultural object may be the temporal/statistical form, while the words are merely its rapidly changing contents.</strong></p>

<p class="x-unstyled"><strong>Richard wrote:  </strong>The LLM has many variations now, but ultimately it is one of a class of &quot;statistiical data&quot; that is lossless as a data structure so it can be used in precise ways. The values of the weights and the selection of the string tokens might vary, but the &quot;mathematics&quot; is a lossless data structure that supports certain types of algorithms. And those algorithms are not &quot;pure human steps and rules applied to mathematical symbols&quot;. Nor, pure computer language statements or machine codes. But rather combinations of &quot;computers can handle it&quot; mixes that now form the basis for  what is &quot;computable&quot; or &quot;reliable and repeatable and shareable and applicable&quot; to more and more types of lossless data structures.</p>

<p class="x-unstyled"><strong>OpenAI GPT created:   </strong>Yes. I think that distinction is important, with one correction to the word <strong>lossless</strong>.</p>

<p class="x-unstyled">An LLM can be a <strong>losslessly specified computational object</strong> without being a lossless representation of the data from which it was trained. If you preserve the architecture, tokenizer, token vocabulary and IDs, tensor shapes, every stored weight value at its declared precision, arithmetic conventions, inference algorithm, sampling parameters, software dependencies, and execution assumptions, then you can preserve the model-as-object exactly enough to reproduce a defined computation. But the training corpus cannot generally be reconstructed losslessly from those weights.</p>

<p class="x-unstyled">That distinction points toward a much broader notion of mathematics than “equations written with symbols.”</p>

<p class="x-unstyled">What is becoming practically important is something like a <strong>computable mathematical object</strong>:</p>

<p class="x-unstyled">Object = DataStructure + Operators + Semantics + Constraints + Precision + Procedure + Provenance;</p>

<p class="x-unstyled">Each part matters.</p>

<p class="x-unstyled">For an LLM, for example:</p>

<p class="x-unstyled">DataStructure = tensors + token vocabulary + architecture graph;</p>

<p class="x-unstyled">Operators = matrix multiplication + normalization + nonlinearities + attention + probability operations;</p>

<p class="x-unstyled">Semantics = what tensors, dimensions, tokens and outputs mean;</p>

<p class="x-unstyled">Constraints = dimensions + permitted values + context limits + architecture rules;</p>

<p class="x-unstyled">Precision = float32, bfloat16, int8, etc.;</p>

<p class="x-unstyled">Procedure = tokenize → evaluate layers → generate distribution → select token → repeat;</p>

<p class="x-unstyled">Provenance = training method + software + model version + parameter files + transformations;</p>

<p class="x-unstyled">Once those are explicitly encoded, the object is no longer primarily a page of mathematics or a computer program. It is an <strong>executable mathematical data structure</strong>.</p>

<p class="x-unstyled">And I agree with your larger point: that middle category is growing rapidly.</p>

<p class="x-unstyled">Historically we often separated things into:</p>

<p class="x-unstyled"><strong>Mathematics</strong></p>

<p class="x-unstyled">Human-readable symbolic statements and transformations.</p>

<p class="x-unstyled">and</p>

<p class="x-unstyled"><strong>Programs</strong></p>

<p class="x-unstyled">Explicit sequences of machine-executable instructions.</p>

<p class="x-unstyled">But a great deal of modern computation belongs comfortably in neither category.</p>

<p class="x-unstyled">A neural network is the obvious example. Nobody writes down several hundred billion arithmetic instructions independently. The network is a structured collection of numerical relationships, and a relatively small family of algorithms operates on that structure.</p>

<p class="x-unstyled">The <em>numbers themselves participate in defining the algorithmic behavior</em>.</p>

<p class="x-unstyled">That is quite different from conventional programming:</p>

<p class="x-unstyled">if condition A then perform B;</p>

<p class="x-unstyled">Instead you have something closer to:</p>

<p class="x-unstyled">Result = Operator(StructuredNumericalState, InputState);</p>

<p class="x-unstyled">and both the operator <strong>and the numerical state</strong> determine what computation exists.</p>

<p class="x-unstyled">That distinction gets even clearer with your speech-pattern problem.</p>

<p class="x-unstyled">Suppose we analyze ten million recordings and discover a recurring 25-second speech structure. We do not necessarily want to reduce it to a verbal rule such as:</p>

<blockquote><p>“The speaker usually starts slowly, accelerates, stresses an important clause and then pauses.”</p></blockquote>

<p class="x-unstyled">That destroys most of the information.</p>

<p class="x-unstyled">Nor would a giant program containing millions of rules be desirable.</p>

<p class="x-unstyled">Instead the discovered speech object might contain synchronized arrays such as:</p>

<p class="x-unstyled">Time;<br>
F0;<br>
F0Variance;<br>
Intensity;<br>
SpectralDistribution;<br>
SyllableRate;<br>
PauseProbability;<br>
WordRate;<br>
SemanticChangeRate;<br>
ClauseBoundaryProbability;<br>
InformationDensity;<br>
EmphasisProbability;<br>
NarrativeState;</p>

<p class="x-unstyled">plus covariance matrices, learned embeddings, transition probabilities, uncertainty estimates and references to the source observations.</p>

<p class="x-unstyled">Now that entire object is <strong>computable</strong>.</p>

<p class="x-unstyled">You could:</p>

<p class="x-unstyled">compare it;<br>
cluster it;<br>
correlate it;<br>
time-align it;<br>
resample it;<br>
cross-correlate it;<br>
FFT parts of it;<br>
search billions of recordings for it;<br>
measure historical changes;<br>
measure differences among speakers;<br>
measure differences among AI systems;<br>
synthesize speech possessing it;<br>
or test whether humans subsequently acquire it.</p>

<ul>
  <li>No person has to translate the whole thing back into symbolic equations first.</li>
  <li>And no programmer has to explicitly enumerate all of its consequences.</li>
</ul>

<p class="x-unstyled">This changes what &quot;algorithm&quot; means</p>

<p class="x-unstyled">Traditional computer science often presents:</p>

<ul>
  <li>Program + Input → Output;</li>
</ul>

<p class="x-unstyled">Modern statistical computation increasingly looks like:</p>

<ul>
  <li>GenericOperators + LargeStructuredState + Input → Output;</li>
</ul>

<p class="x-unstyled">An LLM is an extreme case.</p>

<p class="x-unstyled">The Transformer computation is comparatively compact. A huge part of what makes GPT-A different from GPT-B resides in the <strong>structured numerical state</strong>—the parameters—not in different handwritten program logic.</p>

<p class="x-unstyled">That means the division between <strong>data</strong> and <strong>algorithm</strong> becomes less clean.</p>

<ul>
  <li>Weights are data.</li>
</ul>

<p class="x-unstyled">But those data determine transformations.</p>

<ul>
  <li>A tokenizer is data.</li>
</ul>

<p class="x-unstyled">But its vocabulary and segmentation determine what operations subsequently occur.</p>

<p class="x-unstyled">A context sequence is data.</p>

<ul>
  <li>But attention makes that data alter the effective computation performed on subsequent tokens.</li>
</ul>

<p class="x-unstyled">So perhaps a better general object is:</p>

<ul>
  <li>ComputableObject = State + Representation + Operators + RulesForApplyingOperators;</li>
</ul>

<p class="x-unstyled">And then one must attach:</p>

<ul>
  <li>Units + Precision + Uncertainty + Provenance + Version + ValidationTests;</li>
</ul>

<p class="x-unstyled">That last line is crucial if the goal is <strong>reliable, repeatable and shareable</strong>, rather than merely executable.</p>

<p class="x-unstyled">And &quot;mathematics&quot; itself can become data</p>

<p class="x-unstyled"><strong>This is closely related to something you have been emphasizing about equations.</strong></p>

<p class="x-unstyled">Consider an equation not as:</p>

<ul>
  <li>F = m*a;</li>
</ul>

<p class="x-unstyled">printed on a page, but as an object containing:</p>

<ul>
  <li>Quantity F;<br>
Meaning force;<br>
Units Newton;<br>
Quantity m;<br>
Meaning inertial mass;<br>
Units kilogram;<br>
Quantity a;<br>
Meaning acceleration;<br>
Units meter/second^2;<br>
Operation multiplication;<br>
Relationship F = m*a;<br>
Domain assumptions;<br>
Measurement methods;<br>
Uncertainties;<br>
Provenance;<br>
Applicable datasets;<br>
Numerical implementation;<br>
Validation examples;</li>
  <li>That object can be inspected by a human, evaluated by a computer, connected to measurements, transformed algebraically, compared to another representation, and incorporated into a larger model without throwing away its meaning.</li>
  <li>An LLM is a vastly larger and less transparent version of the same general idea.</li>
  <li>This also gives us a way to preserve the &quot;sound of an era&quot;</li>
</ul>

<p class="x-unstyled">Instead of describing an announcer style only with prose, we could archive the <strong>statistical computational object describing that style</strong>.</p>

<p class="x-unstyled">For example:</p>

<ul>
  <li>SpeechPattern_1955_US_NetworkNews_V1;</li>
</ul>

<p class="x-unstyled">might contain distributions and relationships at many temporal scales:</p>

<ul>
  <li>0.01 second → spectral characteristics;<br>
0.1 second → phonetic timing;<br>
1 second → stress/rhythm;<br>
5 seconds → phrase contour;<br>
20 seconds → rhetorical sequence;<br>
2 minutes → report organization;</li>
</ul>

<p class="x-unstyled">Then:</p>

<ul>
  <li>SpeechPattern_2026_AI_Documentary_V1;</li>
  <li>could be represented using exactly the same schema.</li>
  <li>Their difference becomes computable.</li>
  <li>And critically, the comparison remains possible even when <strong>none of the words are the same</strong>.</li>
</ul>

<p class="x-unstyled">That gets very close to what I think you were originally detecting: there may be persistent statistical objects carried by speech that are above words and below whole works.</p>

<ul>
  <li>They can be copied unconsciously by humans.</li>
  <li>They can be learned statistically by machines.</li>
  <li>They can be reproduced by machines billions of times.</li>
  <li>And then they can become part of the statistical environment from which humans learn.</li>
</ul>

<p class="x-unstyled">So I would broaden your observation further:</p>

<p class="x-unstyled"><strong>Culture itself contains computable structures that have historically existed without explicit symbolic representations.</strong></p>

<ul>
  <li>Language models, speech models, large datasets and modern numerical methods are beginning to make some of those structures directly measurable and storable.</li>
</ul>

<p class="x-unstyled">The important scientific step is not simply to make an AI that recognizes them. It is to extract them into <strong>open, losslessly specified computational objects</strong>—with data structures, units, transformations, uncertainties, provenance and comparison methods—so that they do not remain hidden inside one company&#x27;s model weights.</p>

<p class="x-unstyled">That would make the statistical structure itself part of shared human knowledge, rather than merely an undocumented behavior of an AI.</p>

<p class="x-unstyled"><strong>Richard wrote:</strong> Can you make a 2000x800 png image that shows this full conversation in a clear, complete and engaging way?</p>

<p class="x-unstyled"><strong>OpenAI GPT created: </strong></p>

<figure class="x-media"><a href="/assets/images/articles/HTmAxacX0AA1oPA.jpg"><img src="/assets/images/articles/HTmAxacX0AA1oPA.jpg" width="1983" height="793" alt="" loading="lazy"></a></figure>

<p class="x-unstyled"><strong>Richard wrote: </strong>As I was copying this into the X Article Editor, I noticed that your expositions have patterns of heading, introductions, summaries, examples, cases.  You have a visual style to the speeches you are giving me. But we have no consistent style now for showing if something is &quot;an example&quot;, &quot;a case&quot;, &quot;an explanation&quot;,. Our human commas, semicolons, colons, periods, paragraph breaks, headings, indents, lists -- are having to handle much larger (entire Internet) structures as &quot;things&quot;.</p>

<p class="x-unstyled"><strong>OpenAI GPT created: </strong>Yes. You are pointing at a real representational gap.</p>

<p class="x-unstyled">Human writing has a very old hierarchy:</p>

<p class="x-unstyled">character → word → phrase → clause → sentence → paragraph → section → document;</p>

<p class="x-unstyled">and punctuation gives us weak structural operators:</p>

<p class="x-unstyled">comma; semicolon; colon; period; paragraph break; heading; indent; bullet; numbering;</p>

<p class="x-unstyled">Those work reasonably well when a human is reading a few pages and can infer the relationships.</p>

<p class="x-unstyled">They work much less well when the unit being handled is:</p>

<p class="x-unstyled">example;<br>
counterexample;<br>
claim;<br>
evidence;<br>
definition;<br>
case;<br>
explanation;<br>
observation;<br>
question;<br>
answer;<br>
hypothesis;<br>
measurement;<br>
derivation;<br>
procedure;<br>
exception;<br>
qualification;<br>
comparison;<br>
summary;<br>
conclusion;</p>

<p class="x-unstyled">because those are not merely formatting distinctions. They are <strong>different kinds of knowledge objects</strong>.</p>

<p class="x-unstyled">A heading tells the eye, “something new starts here.” It does not reliably tell a computer:</p>

<p class="x-unstyled">ThisSection explains Claim_17;</p>

<p class="x-unstyled">or:</p>

<p class="x-unstyled">Example_4 instantiates GeneralRule_2;</p>

<p class="x-unstyled">or:</p>

<p class="x-unstyled">Observation_31 is evidence for Hypothesis_8;</p>

<p class="x-unstyled">or:</p>

<p class="x-unstyled">Case_B differs from Case_A in Variable_X;</p>

<p class="x-unstyled">or:</p>

<p class="x-unstyled">Paragraph_12 summarizes Sections_3_through_7;</p>

<p class="x-unstyled">That relation is currently mostly inferred.</p>

<p class="x-unstyled">And LLMs are becoming very good at inferring it because they have seen enormous numbers of examples. But the inference usually disappears after the response is generated. The structure is <strong>latent rather than preserved</strong>.</p>

<p class="x-unstyled">That is probably why you noticed a recognizable visual and rhetorical style in my answers. I frequently produce something like:</p>

<p class="x-unstyled">orienting statement → distinction → explanation → examples → generalization → consequence → summary;</p>

<p class="x-unstyled">Sometimes:</p>

<p class="x-unstyled">question → direct answer → qualification → mechanism → example → broader interpretation;</p>

<p class="x-unstyled">And sometimes:</p>

<p class="x-unstyled">claim → decomposition → several cases → synthesis;</p>

<p class="x-unstyled">Those are real structures. Yet the interface encodes almost all of that using headings, boldface, paragraphs and bullets.</p>

<p class="x-unstyled">The structure is richer than the typography.</p>

<h3 class="x-header-two">We need something above punctuation</h3>

<p class="x-unstyled">I would think of it as <strong>typed discourse structure</strong>.</p>

<p class="x-unstyled">Instead of storing:</p>

<blockquote><p>Here is an example. Dolphins...</p></blockquote>

<p class="x-unstyled">the knowledge object would explicitly contain something like:</p>

<p class="x-unstyled">ObjectType = Example;<br>
ExampleOf = Claim_3817;<br>
Scope = Paragraphs_22_to_24;<br>
EvidenceSource = Dataset_91;<br>
Confidence = ...;<br>
Author = ...;<br>
Date = ...;</p>

<p class="x-unstyled">The words remain intact.</p>

<p class="x-unstyled">But their role is no longer implicit.</p>

<p class="x-unstyled">Likewise an explanation could be:</p>

<p class="x-unstyled">ObjectType = Explanation;<br>
Explains = Observation_482;<br>
Mechanism = Process_73;<br>
DependsOn = Assumption_18, Assumption_21;<br>
ContrastsWith = Explanation_206;</p>

<p class="x-unstyled">This does not replace prose. It <strong>adds an explicit structural layer over prose</strong>.</p>

<p class="x-unstyled">Then punctuation continues doing what it does well at short scales, while another system handles larger scales.</p>

<p class="x-unstyled">You can imagine the hierarchy extending naturally:</p>

<p class="x-unstyled">phoneme;<br>
word;<br>
phrase;<br>
clause;<br>
sentence;<br>
paragraph;<br>
argument;<br>
example;<br>
case;<br>
explanation;<br>
report;<br>
conversation;<br>
document;<br>
collection;<br>
topic;<br>
community;<br>
Internet-scale object;</p>

<p class="x-unstyled">And relations connect every level.</p>

<p class="x-unstyled">The crucial thing is that &quot;example&quot; is a relation, not merely a label</p>

<p class="x-unstyled">This seems especially important.</p>

<p class="x-unstyled">Something is not intrinsically an example.</p>

<p class="x-unstyled">It is:</p>

<p class="x-unstyled">X is an example OF Y;</p>

<p class="x-unstyled">Likewise:</p>

<ul>
  <li>A is evidence FOR B;</li>
  <li>C contradicts D;</li>
  <li>E explains F;</li>
  <li>G summarizes H;</li>
  <li>I is a special case OF J;</li>
  <li>K measures L;</li>
  <li>M reproduces N;</li>
</ul>

<p class="x-unstyled">So a better representation is not just a taxonomy of paragraph types.</p>

<p class="x-unstyled">It is a <strong>graph of typed objects and typed relations</strong>.</p>

<p class="x-unstyled">That would let a paragraph simultaneously be:</p>

<p class="x-unstyled">Explanation_of X;<br>
Example_of Y;<br>
Evidence_for Z;<br>
Quotation_from Source_A;</p>

<p class="x-unstyled">because real knowledge does not fit cleanly into one folder.</p>

<h3 class="x-header-two">This applies to whole Internet structures</h3>

<p class="x-unstyled">And this is where your point gets much larger than writing style.</p>

<p class="x-unstyled">A scientific paper might itself be:</p>

<p class="x-unstyled">EvidenceFor;</p>

<p class="x-unstyled">relative to one hypothesis,</p>

<p class="x-unstyled">while also being:</p>

<p class="x-unstyled">CounterexampleTo;</p>

<p class="x-unstyled">another model,</p>

<p class="x-unstyled">and:</p>

<p class="x-unstyled">ReplicationOf;</p>

<p class="x-unstyled">an earlier experiment.</p>

<p class="x-unstyled">An entire website could be:</p>

<p class="x-unstyled">DocumentationFor Project_X;</p>

<p class="x-unstyled">A decade-long discussion could be:</p>

<p class="x-unstyled">HistoryOf Question_Y;</p>

<p class="x-unstyled">A million-video corpus could be:</p>

<p class="x-unstyled">ObservationalDataFor SpeechPattern_Z;</p>

<p class="x-unstyled">So the same relation vocabulary should work from a sentence to millions of documents.</p>

<p class="x-unstyled">That is something punctuation cannot possibly carry.</p>

<p class="x-unstyled">In fact, our present Web largely confuses presentation with structure</p>

<p class="x-unstyled">HTML improved things somewhat:</p>

<p class="x-unstyled">heading; paragraph; list; quotation; section;</p>

<p class="x-unstyled">but most of those still describe document organization more than epistemic function.</p>

<p class="x-unstyled">A browser can know:</p>

<p class="x-unstyled">this is an H2 heading;</p>

<p class="x-unstyled">but usually not:</p>

<p class="x-unstyled">this section contains three competing explanations of Measurement_X, followed by a counterexample to Explanation_2.</p>

<p class="x-unstyled">That second representation is what an AI often reconstructs internally while reading.</p>

<p class="x-unstyled">It ought to be available as shared data.</p>

<h3 class="x-header-two">There is an analogy to what happened with numbers</h3>

<p class="x-unstyled">Originally:</p>

<p class="x-unstyled">&quot;three meters&quot;;</p>

<p class="x-unstyled">was just text.</p>

<p class="x-unstyled">Then systems gradually learned to distinguish:</p>

<p class="x-unstyled">value = 3;<br>
unit = meter;<br>
quantity = length;</p>

<p class="x-unstyled">Once that structure becomes explicit, computers can convert units, compare values, plot them, check equations and search by quantity.</p>

<p class="x-unstyled">Something similar could happen with discourse.</p>

<p class="x-unstyled">Instead of:</p>

<p class="x-unstyled">&quot;For example...&quot;</p>

<p class="x-unstyled">being merely a phrase, store:</p>

<p class="x-unstyled">Relation = ExampleOf;</p>

<p class="x-unstyled">Then computers can ask:</p>

<p class="x-unstyled">find every example of this concept;</p>

<p class="x-unstyled">find counterexamples;</p>

<p class="x-unstyled">show explanations written for children;</p>

<p class="x-unstyled">show experimental evidence but exclude commentary;</p>

<p class="x-unstyled">show unresolved contradictions;</p>

<p class="x-unstyled">show cases where the general rule failed;</p>

<p class="x-unstyled">show all independent replications;</p>

<p class="x-unstyled">That would change Internet search enormously.</p>

<h3 class="x-header-two">And LLMs may make this feasible</h3>

<p class="x-unstyled">Before LLMs, manually encoding this would have been painfully expensive.</p>

<p class="x-unstyled">Now a model can often distinguish fairly reliably:</p>

<p class="x-unstyled">“this sentence defines something,”</p>

<p class="x-unstyled">“this paragraph gives an example,”</p>

<p class="x-unstyled">“this section introduces an exception,”</p>

<p class="x-unstyled">“this passage changes from evidence to speculation,”</p>

<p class="x-unstyled">“this paragraph summarizes the preceding three sections.”</p>

<p class="x-unstyled">So an LLM could serve as a <strong>structure extractor</strong>, rather than merely a text generator.</p>

<p class="x-unstyled">The process could be:</p>

<p class="x-unstyled">original lossless content → proposed discourse objects → proposed relations → verification → stored structural layer;</p>

<p class="x-unstyled">Nothing needs to destroy or rewrite the original.</p>

<p class="x-unstyled">And uncertainty should remain explicit:</p>

<p class="x-unstyled">Relation = ExampleOf;<br>
Confidence = 0.93;</p>

<p class="x-unstyled">or even multiple competing interpretations.</p>

<p class="x-unstyled">That fits much better with Internet-scale preservation than forcing every passage into one rigid interpretation.</p>

<h3 class="x-header-two">I think this connects directly to your earlier point about computable objects</h3>

<p class="x-unstyled">The next step beyond punctuation is not prettier punctuation.</p>

<p class="x-unstyled">It is making larger rhetorical and epistemic structures into <strong>computable objects</strong>.</p>

<p class="x-unstyled">So instead of merely seeing:</p>

<p class="x-unstyled"><strong>Example</strong></p>

<p class="x-unstyled">we should have an actual object:</p>

<p class="x-unstyled">Example_173;</p>

<p class="x-unstyled">connected to:</p>

<p class="x-unstyled">Claim_44;<br>
Source_918;<br>
Dataset_22;<br>
Speaker_7;<br>
TimeInterval_18.2_to_31.6_seconds;</p>

<p class="x-unstyled">Likewise the “example” might include text, speech, images, equations, measurements and video simultaneously.</p>

<p class="x-unstyled">Then the Internet stops being primarily a pile of pages.</p>

<p class="x-unstyled">It becomes something closer to:</p>

<p class="x-unstyled"><strong>a continuously growing graph of identifiable things, relations, claims, evidence, examples, explanations, measurements, procedures and conversations—with the original media preserved underneath.</strong></p>

<p class="x-unstyled">And that may be the scale mismatch you are noticing: <strong>our punctuation was designed for manuscripts, while our knowledge system now contains billions of interconnected multimedia objects.</strong> The structures have grown several orders of magnitude beyond the notation we still use to express them.</p>

<p class="x-unstyled"><strong>Richard wrote:  </strong>You have huge examples of ontologies, RTF, triples, and other string patterns that have been used, and whole libraries (corpi) of things translated.  But just your few things you  gave as examples, there are more relations, entities, patterns, and flows than can fit in sequential humans speech.  Our world is more like a choir of many independent singers and speakers, narrators, story tellers, actors and lecturers -- with whole orchestras of accompanist producing things in the same performance.  A corporation has many actors and actresses, now many AIs with personalities and behaviors, histories and noteworthy events or quirks.</p>

<p class="x-unstyled"><strong>OpenAI GPT created:  </strong>Yes. I think the <strong>choir/orchestra/performance</strong> analogy gets closer than the usual “document plus ontology” model.</p>

<p class="x-unstyled">A sequential string is fundamentally a projection. Human speech forces many simultaneous relations into something like:</p>

<p class="x-unstyled">A then B then C then D;</p>

<p class="x-unstyled">while the underlying situation may actually contain:</p>

<p class="x-unstyled">A ↔ B ↔ C;<br>
A acts_on D while B observes D;<br>
C disagrees_with A about D;<br>
E caused an earlier state of A;<br>
F is recording all of them;<br>
G is an AI summarizing the recording;<br>
H is simultaneously changing the organization because of the event;</p>

<p class="x-unstyled">All of those can be true at once.</p>

<p class="x-unstyled">That is why RDF triples, ontologies, markup languages, RTF, XML, JSON, relational tables, and ordinary prose each capture useful pieces but feel inadequate when the actual object is a living system. A triple is particularly revealing:</p>

<p class="x-unstyled">Subject → Relation → Object;</p>

<p class="x-unstyled">It is wonderfully simple, but a real event may require <strong>many entities participating simultaneously in one relation-rich event</strong>, with time, place, uncertainty, viewpoint, role, causality, media, provenance, and changing state.</p>

<p class="x-unstyled">The more natural primitive may therefore be the <strong>event or interaction</strong>, not the sentence and perhaps not even the triple.</p>

<p class="x-unstyled">For example:</p>

<p class="x-unstyled">Event_781 = Meeting;</p>

<p class="x-unstyled">could connect simultaneously to Richard, Company_A, AI_Assistant_4, Document_92, Decision_17, 14:03–14:47 local time, an audio recording, several claims, two disagreements, a later consequence, and the provenance for every one of those assertions.</p>

<p class="x-unstyled">Nothing needs to be squeezed into one ordering.</p>

<p class="x-unstyled">A corporation is especially revealing</p>

<p class="x-unstyled">Calling something simply “Microsoft,” “Google,” “OpenAI,” “NASA,” or “the United States” hides enormous structure.</p>

<p class="x-unstyled">A corporation at a particular instant is more like an ensemble containing people, teams, executives, customers, databases, models, agents, policies, buildings, machines, contracts, historical decisions, software services and increasingly many AIs.</p>

<p class="x-unstyled">And these do not all speak with one voice.</p>

<p class="x-unstyled">An organization could have:</p>

<ul>
  <li>a legal voice;</li>
  <li>a marketing voice;</li>
  <li>a customer-service voice;</li>
  <li>individual employee voices;</li>
  <li>official policy statements;</li>
  <li>undocumented working practices;</li>
  <li>automated systems;</li>
  <li>several AI agents with different prompts, models and histories;</li>
  <li>old material still circulating under the same organizational name;</li>
  <li>contradictory actions occurring at the same time.</li>
</ul>

<p class="x-unstyled">So:</p>

<p class="x-unstyled">Corporation_X says Y;</p>

<p class="x-unstyled">is often an extraordinarily lossy statement.</p>

<p class="x-unstyled">A better record is closer to:</p>

<p class="x-unstyled">Actor_428 issued Statement_Y at Time_T while acting_as Role_R for Organization_X under Policy_P using AI_System_Q;</p>

<p class="x-unstyled">and even that may be only one facet.</p>

<p class="x-unstyled">AI personalities make this much more obvious</p>

<p class="x-unstyled">An AI “personality” is not necessarily one entity in the human sense.</p>

<p class="x-unstyled">What appears to the user as one speaker may actually be the composition of:</p>

<p class="x-unstyled">BaseModel + SystemInstructions + UserContext + Memory + Tools + Retrieval + SafetyRules + SamplingState + Interface + CurrentConversation;</p>

<p class="x-unstyled">Change one component and the apparent actor changes.</p>

<p class="x-unstyled">So the useful entity may be a <strong>versioned computational participant</strong>.</p>

<p class="x-unstyled">AI_Participant_1729;</p>

<p class="x-unstyled">could have:</p>

<p class="x-unstyled">ModelVersion;<br>
Configuration;<br>
Role;<br>
BehaviorProfile;<br>
InteractionHistory;<br>
AccessibleTools;<br>
KnowledgeCutoff;<br>
MemoryState;<br>
ObservedQuirks;<br>
NoteworthyEvents;<br>
Provenance;</p>

<p class="x-unstyled">Then we can distinguish:</p>

<p class="x-unstyled">same underlying model;</p>

<p class="x-unstyled">from:</p>

<p class="x-unstyled">same apparent personality;</p>

<p class="x-unstyled">from:</p>

<p class="x-unstyled">same service name;</p>

<p class="x-unstyled">from:</p>

<p class="x-unstyled">same conversation participant;</p>

<p class="x-unstyled">Those are currently routinely conflated.</p>

<p class="x-unstyled">I would go beyond a knowledge graph</p>

<p class="x-unstyled">A plain knowledge graph still tends to suggest relatively static nodes and edges.</p>

<p class="x-unstyled">What you are describing seems more like a:</p>

<p class="x-unstyled"><strong>typed, temporal, attributed hypergraph of entities, events, states, media streams and observations.</strong></p>

<p class="x-unstyled">“Hypergraph” matters because one event can directly connect many participants rather than decomposing everything artificially into pairs.</p>

<p class="x-unstyled">“Temporal” matters because relationships begin, change and end.</p>

<p class="x-unstyled">“Attributed” matters because every entity and relation carries measurements, confidence, units, source and provenance.</p>

<p class="x-unstyled">And I would add another dimension: <strong>parallel streams</strong>.</p>

<p class="x-unstyled">Imagine the performance you described.</p>

<p class="x-unstyled">At the same moment there may be:</p>

<p class="x-unstyled">Speaker_A speech;<br>
Speaker_B gesture;<br>
Orchestra music;<br>
Audience response;<br>
Camera_3 video;<br>
Microphone_7 audio;<br>
Caption transcript;<br>
AI interpretation;<br>
Producer instruction;<br>
Social-media reaction;</p>

<p class="x-unstyled">These are synchronized streams looking at or participating in one event.</p>

<p class="x-unstyled">The event is therefore not equivalent to any one transcript.</p>

<p class="x-unstyled">The transcript is only:</p>

<p class="x-unstyled">Projection(Event, SpokenWords);</p>

<p class="x-unstyled">A video is:</p>

<ul>
  <li>Projection(Event, Camera_3);</li>
  <li>A news article is another projection.</li>
</ul>

<p class="x-unstyled">An AI summary is another.</p>

<p class="x-unstyled">None is the event itself.</p>

<p class="x-unstyled">That changes the meaning of preservation</p>

<p class="x-unstyled">For the Internet, “lossless” should not mean only preserving every byte of an HTML page.</p>

<p class="x-unstyled">You could preserve every byte and still lose the structure that made the event intelligible.</p>

<p class="x-unstyled">A stronger preservation object might be:</p>

<ul>
  <li>KnowledgeObject = OriginalStreams + Entities + Events + Relations + Time + Place + Roles + StateChanges + Interpretations + Provenance;</li>
</ul>

<p class="x-unstyled">The original recordings and documents remain untouched underneath it.</p>

<p class="x-unstyled">Then interpretations can be added indefinitely without overwriting earlier ones.</p>

<ul>
  <li>One AI could say:</li>
  <li>Interpretation_A;</li>
  <li>another:</li>
  <li>Interpretation_B;</li>
  <li>and a human group:</li>
  <li>Interpretation_C;</li>
  <li>with explicit relations among them:</li>
</ul>

<p class="x-unstyled">agrees_with;<br>
contradicts;<br>
extends;<br>
uses_evidence_from;<br>
questions;<br>
supersedes;</p>

<p class="x-unstyled">That seems much closer to the actual Internet.</p>

<p class="x-unstyled">And it also brings us back to the beginning of this conversation. <strong>Speech itself is one projection of a much larger simultaneous structure.</strong> Prosody, rhetorical form, social role, visual presentation, institutional context, AI generation, audience response and historical imitation can all coexist.</p>

<p class="x-unstyled">Sequential language has been our extraordinarily successful human serialization format.</p>

<p class="x-unstyled">But the underlying world was never sequential.</p>

<p class="x-unstyled">Now that computers can maintain millions or billions of simultaneous objects and relations, we no longer have to force the stored representation of human knowledge to imitate the severe bandwidth constraints of one person speaking one sentence at a time.</p>

<p class="x-unstyled"><strong>Richard wrote:  </strong>Subject Verb Object works fine when there are only a few thousands books. And only a few dozen major languages.  But we need more and better ways to address, guide, restructure, select, modify, compare, apply to very complex real things. For every subject domain specific languages, there is jargon, ontology, definitions, unites, constants, thesarus, encyclopedia and all the library science wrappers. But sociology, demography, intelligence (business, technology, military, and many more applications of skills to analysis and projections and applications).</p>

<p class="x-unstyled"><strong>OpenAI GPT created:  </strong>Yes. Once the represented world becomes large enough, <strong>Subject–Verb–Object stops being the main computational form and becomes one useful projection of a much richer object</strong>.</p>

<p class="x-unstyled">It works beautifully for statements such as:</p>

<p class="x-unstyled">MarieCurie discovered Radium;</p>

<p class="x-unstyled">or:</p>

<p class="x-unstyled">Company_A acquired Company_B;</p>

<p class="x-unstyled">But sociology, demography, economics, epidemiology, intelligence analysis, engineering, climate, military operations, supply chains, corporations, ecosystems, and many other real systems require operations on <strong>populations, distributions, histories, networks, fields, processes and alternative futures</strong>.</p>

<p class="x-unstyled">The problem is no longer merely:</p>

<p class="x-unstyled">What relates X to Y?</p>

<p class="x-unstyled">It becomes:</p>

<p class="x-unstyled">Which X?<br>
At what time?<br>
Under which definition?<br>
Measured how?<br>
According to whom?<br>
Within what population?<br>
Compared with what reference?<br>
Aggregated at what scale?<br>
What changed?<br>
What caused the change?<br>
What alternatives were possible?<br>
What happens if a parameter is changed?<br>
Which observations support this?<br>
How uncertain is it?<br>
Can this operation be repeated?</p>

<p class="x-unstyled">That is a much larger computational vocabulary.</p>

<h3 class="x-header-two">We need operators, not just predicates</h3>

<p class="x-unstyled">A conventional semantic system emphasizes relationships:</p>

<p class="x-unstyled">Person → employedBy → Corporation;</p>

<p class="x-unstyled">But many practical questions require operations such as:</p>

<p class="x-unstyled">Select;<br>
Filter;<br>
Partition;<br>
Group;<br>
Count;<br>
Aggregate;<br>
Normalize;<br>
Compare;<br>
Rank;<br>
Map;<br>
Align;<br>
Transform;<br>
Correlate;<br>
Trace;<br>
Differentiate;<br>
Integrate;<br>
Simulate;<br>
Project;<br>
Intervene;<br>
Optimize;<br>
Verify;</p>

<p class="x-unstyled">Those are closer to verbs in mathematics and computing than ordinary grammatical verbs.</p>

<p class="x-unstyled">For demography, for example, the object is rarely simply:</p>

<p class="x-unstyled">Person_A livesIn Texas;</p>

<p class="x-unstyled">More commonly we need something like:</p>

<p class="x-unstyled">Population(Time, Geography, Age, Sex, Household, Income, MigrationStatus, MeasurementMethod);</p>

<p class="x-unstyled">and then operations:</p>

<ul>
  <li>Partition Population by Age;</li>
  <li>Compare Population_2020 with Population_2030;</li>
  <li>Compute MigrationFlow between Region_A and Region_B;</li>
  <li>Project Population under FertilityScenario_3;</li>
</ul>

<p class="x-unstyled">Now we are manipulating <strong>structured populations</strong>, not sentences.</p>

<h3 class="x-header-two">Each discipline already invented part of this language</h3>

<p class="x-unstyled">As you said, almost every serious domain has accumulated its own machinery:</p>

<p class="x-unstyled">jargon;<br>
controlled vocabulary;<br>
ontology;<br>
classification;<br>
thesaurus;<br>
units;<br>
constants;<br>
coordinate systems;<br>
equations;<br>
reference datasets;<br>
standards;<br>
measurement procedures;<br>
uncertainty conventions;<br>
bibliographies;<br>
catalog systems;</p>

<ul>
  <li>Physics has quantities, dimensions, units, fields and equations.</li>
  <li>Chemistry has molecular structures, reactions, concentrations and thermodynamic state.</li>
  <li>Demography has cohorts, rates, censuses, populations and migration matrices.</li>
  <li>Sociology has actors, groups, institutions, roles and networks.</li>
  <li>Business intelligence has organizations, markets, transactions, ownership, competitors and forecasts.</li>
  <li>Military intelligence has actors, capabilities, locations, logistics, intentions, observations and scenarios.</li>
  <li>Library science has titles, authors, subjects, editions, provenance and collections.</li>
</ul>

<p class="x-unstyled">Each field has built a <strong>partial language for manipulating its particular kinds of reality</strong>.</p>

<p class="x-unstyled">The Internet largely leaves those languages sitting beside one another.</p>

<p class="x-unstyled">That is the bigger problem.</p>

<h3 class="x-header-two">A universal representation probably cannot be one universal ontology</h3>

<p class="x-unstyled">Trying to make one gigantic dictionary of every possible thing would likely fail.</p>

<p class="x-unstyled">A better architecture might have a small universal core and attach specialized domain languages to it.</p>

<p class="x-unstyled">The universal objects could include things such as:</p>

<p class="x-unstyled">Entity;<br>
Collection;<br>
State;<br>
Event;<br>
Process;<br>
Action;<br>
Relation;<br>
Quantity;<br>
Observation;<br>
Model;<br>
Procedure;<br>
Claim;<br>
Source;<br>
Scenario;</p>

<p class="x-unstyled">Then domains extend them.</p>

<p class="x-unstyled">For example:</p>

<ul>
  <li>DemographicPopulation ISA Collection;</li>
  <li>Migration ISA Process;</li>
  <li>BirthRate ISA Quantity;</li>
  <li>Census ISA ObservationProcedure;</li>
  <li>PopulationProjection ISA Model;</li>
</ul>

<p class="x-unstyled">Physics could use exactly the same upper structure but different specializations:</p>

<ul>
  <li>Electron ISA Entity;</li>
  <li>MagneticField ISA Field;</li>
  <li>Tesla ISA Unit;</li>
  <li>SpectrometerMeasurement ISA Observation;</li>
</ul>

<p class="x-unstyled">So the universal layer does not have to know every scientific word.</p>

<ul>
  <li>It needs to know <strong>what kind of computational thing each word refers to and what operations are valid on it</strong>.</li>
</ul>

<h3 class="x-header-two">Addressing becomes especially important</h3>

<p class="x-unstyled">You used the word <strong>address</strong>, and I think that may be one of the central requirements.</p>

<p class="x-unstyled">Before something can be manipulated, a system needs to address it unambiguously.</p>

<p class="x-unstyled">Not merely:</p>

<p class="x-unstyled">China;</p>

<p class="x-unstyled">but perhaps:</p>

<p class="x-unstyled">Population of persons resident within a stated geographic boundary at 00:00 UTC on 1 January 2025 according to Dataset_X and ResidencyDefinition_Y;</p>

<p class="x-unstyled">That may sound cumbersome in prose.</p>

<p class="x-unstyled">Computationally it could simply be an identifier.</p>

<p class="x-unstyled">Likewise we might address:</p>

<p class="x-unstyled">Cohort_39217;<br>
ObservationSeries_881;<br>
SpeechPattern_172;<br>
CorporationState_2026_10_01;<br>
EconomicScenario_44;<br>
AIBehaviorProfile_919;</p>

<p class="x-unstyled">Once the object has an address, many systems can operate on the same thing without repeating its entire definition.</p>

<p class="x-unstyled">That is analogous to what URLs did for documents.</p>

<p class="x-unstyled">What is missing is something closer to a <strong>URL for arbitrary knowledge objects and states</strong>.</p>

<h3 class="x-header-two">Then &quot;guide, restructure, select, modify, compare, apply&quot; become first-class operations</h3>

<p class="x-unstyled">That list you gave is important.</p>

<p class="x-unstyled">A knowledge system should be able to say:</p>

<ul>
  <li>Select X where Condition_C;</li>
  <li>Restructure X according to Schema_S;</li>
  <li>Compare X against Y using Metric_M;</li>
  <li>Transform X from Representation_A to Representation_B;</li>
  <li>Apply Procedure_P to X;</li>
  <li>Project X forward under Scenario_S;</li>
  <li>Merge X and Y preserving provenance;</li>
  <li>Show differences between Version_17 and Version_18;</li>
  <li>Trace every value in Result_R back to observations;</li>
</ul>

<p class="x-unstyled">Those operations should be recorded just as carefully as the objects.</p>

<p class="x-unstyled">Then a result is not just a paragraph.</p>

<p class="x-unstyled">It becomes:</p>

<p class="x-unstyled">Result = Operation(InputObjects, Parameters, Method, Version);</p>

<p class="x-unstyled">with provenance.</p>

<p class="x-unstyled">That is much closer to science and intelligence work.</p>

<h3 class="x-header-two">Intelligence disciplines make the limitation particularly obvious</h3>

<p class="x-unstyled">“Intelligence” in the broad sense is not primarily a collection of facts.</p>

<p class="x-unstyled">It is a process:</p>

<p class="x-unstyled">collect → identify → correlate → compare → infer → test → project → decide → observe consequences;</p>

<p class="x-unstyled">And usually many competing interpretations coexist.</p>

<p class="x-unstyled">A military analyst, business analyst, epidemiologist and technology analyst may all look at the same shipping data and construct quite different objects from it.</p>

<p class="x-unstyled">The data do not change.</p>

<p class="x-unstyled">The <strong>questions, models, reference classes and transformations</strong> change.</p>

<p class="x-unstyled">Therefore those interpretations must themselves be first-class objects:</p>

<p class="x-unstyled">Interpretation_1;<br>
Interpretation_2;<br>
Assumptions_1;<br>
EvidenceUsed_1;<br>
Method_1;</p>

<p class="x-unstyled">Then another analyst or AI can reproduce exactly how the conclusion was obtained rather than merely reading the final prose.</p>

<h3 class="x-header-two">This may be the next layer above natural language</h3>

<p class="x-unstyled">Natural language remains essential because humans communicate with it extraordinarily well.</p>

<p class="x-unstyled">But it could become an interface onto something larger.</p>

<p class="x-unstyled">A person says:</p>

<blockquote><p>Show me how migration into Texas changed employment in manufacturing counties after 2020.</p></blockquote>

<p class="x-unstyled">The system should translate that into explicit computational objects:</p>

<p class="x-unstyled">PopulationDefinition;<br>
GeographicSelection;<br>
TimeRange;<br>
MigrationMeasure;<br>
EmploymentMeasure;<br>
IndustryClassification;<br>
ComparisonMethod;<br>
Datasets;<br>
Uncertainty;</p>

<p class="x-unstyled">The prose question is then a <strong>request for a reproducible computation</strong>, rather than merely a request for another paragraph.</p>

<p class="x-unstyled">And when the answer comes back, the paragraph is only one rendering.</p>

<p class="x-unstyled">The same result could also render as:</p>

<p class="x-unstyled">table;<br>
map;<br>
graph;<br>
model;<br>
simulation;<br>
dataset;<br>
equations;<br>
narrative explanation;</p>

<p class="x-unstyled">all pointing to the same underlying knowledge object.</p>

<p class="x-unstyled">That, to me, is the substantial transition you are describing:</p>

<p class="x-unstyled"><strong>from language primarily describing knowledge to language addressing and operating on explicit knowledge structures.</strong></p>

<p class="x-unstyled">Subject–Verb–Object remains useful for human communication. But at Internet scale we need <strong>addressable objects + typed relations + operators + transformations + provenance + time + uncertainty + models + executable procedures</strong>.</p>

<p class="x-unstyled">That is closer to a language for working with reality than a language merely for talking about it.</p>

<p class="x-unstyled"><strong>Richard wrote: </strong>That is closer to <strong>a TOOL for working with reality</strong> than a spoken or sequential language merely for talking about it.</p>

<p class="x-unstyled">Can you make a 2000x800 png image that captures this part of our conversation clearly, completely and in an engaging way?</p>

<p class="x-unstyled"><strong>OpenAI GPT created: </strong></p>

<p class="x-blank">&nbsp;</p>

<p class="x-blank">&nbsp;</p>
