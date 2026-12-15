---
title: "Systemic Failures, Cascades, Brittle AI Systems"
date: '2026-11-14T12:07:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2121666310958645642
platform: x
source: x-article
format: x-content-state-html
tags:
- writing
- research
- ai-collaboration
read_time: 17 min read
cover_image: /assets/images/articles/HXGrbd8W0AAxmcv.jpg
published_at_utc: '2026-11-14T18:07:21.000Z'
---

<p class="x-unstyled">A reliable society is not one in which nobody makes mistakes. It is one in which mistakes remain visible, cannot propagate without limits, can be corrected before they cause disproportionate harm, and become accessible knowledge that helps everyone avoid repeating them.</p>

<p class="x-unstyled"><strong>Original Post I discussed with Grok: </strong>John D. Cook (@JohnDCook): We can all relax now that the PHP security holes, the certificate authority spewing bad certificates, the Microsoft mail outage, and the FAA network failure have been fixed. Now we won’t have any more problems and things will go back to normal.</p>

<p class="x-unstyled"><strong>X Grok: </strong>John D. Cook sarcastically notes the resolution of four major recent incidents, implying that systemic tech and infrastructure problems will persist rather than end.</p>

<ul>
  <li>The referenced events include critical PHP remote code execution vulnerabilities patched in October 2026, the eMudhra certificate authority&#x27;s compromised weak private keys leading to browser revocations, Microsoft&#x27;s multi-day Outlook and Teams outage from a network issue in mid-November, and the FAA&#x27;s nationwide flight ground stop due to legacy air traffic communications failure on November 13.</li>
  <li>As a consultant specializing in applied math and data privacy, Cook highlights the recurring nature of software security flaws, certificate trust issues, and aging infrastructure vulnerabilities across web, enterprise, and critical systems.</li>
</ul>

<p class="x-unstyled"><strong>Richard: </strong>When global society&#x27;s only source of information becomes AI interfaces where 5% of the things are 100% wrong, these kinds of systemic failures will be more common, and intractable. Humans try to shade things so probability of being seriously wrong stay low and consequences smaller&quot;. Now one casual change or word can flip an AI mediates decision completely in the wrong direction.  I call these &quot;brittle&quot;. And some might be such that no human effort can repair them. Corporations and groups and systems do not usually document and share their most serious mistakes.</p>

<p class="x-unstyled"><strong>X Grok: </strong>Current AI systems exhibit error rates in the range the comment describes, though they vary sharply by task and are declining.   Recent independent tests (late 2026) put response-level hallucination rates for leading models roughly between 8–17%, with claim-level rates lower; rates are often single-digit or lower on grounded tasks like summarization of supplied documents, but can climb well above 10–50% on hard closed-book factual questions.   Small wording, framing, or input changes can still flip outputs with high confidence—an established form of brittleness documented across neural networks and LLMs, including in decision and safety contexts.</p>

<ul>
  <li><strong>Source:</strong> <a href="https://firstpagesage.com/seo-blog/ai-hallucination-statistics/" target="_blank" rel="noopener">https://firstpagesage.com/seo-blog/ai-hallucination-statistics/</a></li>
  <li><strong>Source:</strong> <a href="https://kingy.ai/ai-hallucination-statistics/" target="_blank" rel="noopener">https://kingy.ai/ai-hallucination-statistics/</a></li>
  <li><strong>Source:</strong> <a href="https://spectrum.ieee.org/amp/ai-failures-2655013312" target="_blank" rel="noopener">https://spectrum.ieee.org/amp/ai-failures-2655013312</a></li>
</ul>

<p class="x-unstyled">The recent non-AI incidents in John D. Cook’s post already illustrate the same underlying pattern: tightly coupled systems where a single technical or capacity failure (PHP remote-code-execution flaws affecting a large share of the web, a certificate-authority key weakness, a Microsoft network change, or an FAA legacy-router overload) cascades widely and is only partially visible afterward. AI-mediated decisions can amplify this when the error mode is statistical rather than deterministic and when the system is used as a high-trust intermediary; a prompt or data shift that would have been caught by human “shading” or cross-checks can instead propagate.</p>

<p class="x-unstyled">Opacity compounds the problem. Corporations, governments, and operators routinely limit disclosure of serious incidents for legal, reputational, and competitive reasons; surveys and post-incident analyses show material cyber events and frontline near-misses frequently go under-reported or summarized at high level only.   This reduces collective learning. Irreparable cases are possible in principle when an AI-mediated action has already executed irreversible side effects (payments, data mutations, physical controls) and the exact failure path is not logged or reproducible—exactly the recovery gap noted in agentic-system discussions.</p>

<p class="x-unstyled"><strong>Source:</strong> <a href="https://www.cfodive.com/news/many-material-cybersecurity-breaches-go-unreported-vikingcloud/760827/" target="_blank" rel="noopener">https://www.cfodive.com/news/many-material-cybersecurity-breaches-go-unreported-vikingcloud/760827/</a></p>

<p class="x-unstyled">The practical implication is not that AI is uniquely doomed, but that treating it as a primary information or decision layer without continuous external verification, multi-model or human cross-checks, and mandatory detailed incident disclosure raises the baseline rate and severity of systemic failures relative to today’s already-brittle infrastructure.</p>

<p class="x-unstyled"><strong>Richard: </strong>The leaders of a billion dollar group usually do not change unless the damages are close to that. Same for trillion dollar groups. Learning, where groups rely on single human decision makers, is a brittle process. Often not continuous small corrections, but episodic with very large damages or near misses.  .</p>

<p class="x-unstyled"><strong>X Grok: </strong>Large organizations often exhibit exactly the threshold behavior you describe. CEO and top-leadership turnover is statistically sensitive to poor performance—bottom-quintile stock returns or ROA raise departure probability sharply—but the practical trigger in multi-billion or trillion-dollar entities tends to be large, visible, and hard-to-ignore losses rather than steady drift.   Boards and markets treat modest underperformance as noise or temporary; only shocks that threaten the firm’s scale, regulatory standing, or franchise (fatal crashes at Boeing, major outages, multi-quarter earnings collapses) reliably force change. Smaller or earlier-stage firms show higher sensitivity; scale itself raises the bar for action.</p>

<p class="x-unstyled"><strong>Source:</strong> <a href="https://jhfinance.web.unc.edu/wp-content/uploads/sites/12369/2016/02/Jenter_1_18_10_CEO-turnover-Jackson-Hole.pdf" target="_blank" rel="noopener">https://jhfinance.web.unc.edu/wp-content/uploads/sites/12369/2016/02/Jenter_1_18_10_CEO-turnover-Jackson-Hole.pdf</a></p>

<p class="x-unstyled">Learning from single or small numbers of human decision-makers is structurally episodic for related reasons. Near-miss research consistently finds that close calls are under-reported or re-interpreted as successes because of outcome bias, fear of blame, and weak psychological safety.   Continuous small corrections require distributed sensing, non-punitive reporting, and rapid feedback loops—features of high-reliability organizations (certain nuclear, naval-aviation, and aviation-safety systems) but not of most large commercial hierarchies. In the latter, information is filtered, incentives reward short-term results, and coordination costs make frequent micro-adjustments politically expensive until a large failure or near-catastrophe supplies undeniable evidence.</p>

<p class="x-unstyled"><strong>Source:</strong> <a href="https://hbr.org/2011/04/how-to-avoid-catastrophe" target="_blank" rel="noopener">https://hbr.org/2011/04/how-to-avoid-catastrophe</a></p>

<p class="x-unstyled">This pattern is not unique to human decision-makers, but single-point human authority makes it more brittle. Complex, tightly coupled systems (Perrow’s “normal accident” framing) already produce rare but high-consequence failures; when the corrective mechanism is episodic and high-threshold, the system spends most of its time in a low-learning regime. AI-mediated layers can compound the issue if they further centralize or obscure intermediate signals, reduce the visibility of small deviations, and raise the cost of reversing an already-executed decision. The same organizational dynamics that delay leadership change until damage is large also limit the continuous correction that would make those large damages less likely.</p>

<p class="x-unstyled"><strong>Richard: </strong>These are kinds of problems where the methods and systems can be improved methodically and clearly. But closed systems, lack of transparency, lack of individual responsibility for large things means the collapses and avalanches and train wrecks can be very large and continuous. We call it &quot;chaos&quot; or &quot;noise&quot; and too many humans or AIs simply turn off, give up, say it is &quot;impossible&quot;.</p>

<p class="x-unstyled"><strong>X Grok: </strong>These problems are methodically improvable in principle. Domains that systematically treat failures and near-misses as data—commercial aviation after the mid-20th century, certain nuclear and process-safety regimes, and a subset of high-reliability software practices—have produced large, sustained drops in catastrophic error rates through standardized investigation, open reporting of precursors, redundant controls, and iterative procedure redesign. The methods exist and are not mysterious: mandatory incident capture, root-cause analysis that distinguishes system from individual factors, feedback loops that reach operators, and accountability that does not vanish into committees.</p>

<p class="x-unstyled">What blocks that process at scale is the combination you note. Closed systems (proprietary code, internal metrics, limited external audit) and diffuse responsibility (“the process,” “the model,” “the organization”) raise the cost of small corrections and lower the cost of ignoring them. When no individual or small group owns a large outcome, information is filtered, near-misses are reclassified as successes or noise, and the threshold for action stays high. The result is longer periods of accumulating latent risk punctuated by large, visible avalanches. Labeling the underlying dynamics “chaos” or “noise” is often a cognitive and institutional exit: once a system is framed as inherently unpredictable, continuous measurement and incremental redesign look pointless, so people and models both disengage.</p>

<p class="x-unstyled">AI interfaces do not create this pattern, but they can intensify it. When an AI becomes a primary information or decision layer, small prompt, data, or model changes can flip outputs; those flips are harder to trace when the system is closed and when responsibility is shared across the model provider, the deploying organization, and the end user. The same opacity and lack of individual ownership that already produce large episodic failures in human-run systems then operate on a faster, more automated substrate. Improvement remains possible—the same methods of logging, external verification, multi-source checking, and post-incident disclosure apply—but they require deliberate openness and residual human accountability that current incentives often discourage. Without those, the collapses stay large and the resignation to “impossible” becomes self-reinforcing.</p>

<p class="x-unstyled"><strong>Richard: </strong>What the &quot;AI interfaces&quot; do, (remember those AI interfaces&quot; are all made and maintained by humans with limited reach), is to ignore things that are lower incidence in the training data, but might be the only route out. I test AIs on difficult problems every day, and have for many years. Their training datasets only contain free stuff from the Internet, or what can be used without attribution. The serious efforts in books and papers and institutional efforts are not included. The knee jerk solutions are taken from discussions and blogs, undigested raw statistical weights. When to use the information takes effort and time and care.</p>

<p class="x-unstyled"><strong>X Grok:  </strong>The observation matches how current systems are built. Frontier models are trained predominantly on public web crawls and derivatives of them (Common Crawl and filtered subsets such as FineWeb or Dolma). These dominate the token volume; licensed or carefully curated material is a much smaller share, and paywalled books, institutional reports, proprietary datasets, and most non-open academic or professional literature are limited by copyright, cost, and access constraints.   Some books and papers enter via public-domain sources, arXiv-style repositories, or specific licensing deals, but the statistical mass remains web text—forums, blogs, Q&amp;A sites, news, and lightly filtered pages.</p>

<p class="x-unstyled"><strong>Source:</strong> <a href="https://datapacts.com/sources/" target="_blank" rel="noopener">https://datapacts.com/sources/</a></p>

<p class="x-unstyled">That distribution produces exactly the behavior you describe on hard or low-incidence problems. Training optimizes for patterns that appear frequently. Rare but high-value approaches, edge-case institutional knowledge, or carefully reasoned solutions that exist mainly in low-volume sources are under-weighted or absent. Research on long-tail knowledge and token frequency shows models systematically underperform on low-frequency items; regularization techniques such as weight decay can further de-emphasize them. The result is fluent default to common statistical patterns—often undigested advice from discussions or blogs—while the lower-incidence route that would actually solve the problem is ignored or never generated.</p>

<p class="x-unstyled"><strong>Source:</strong> <a href="https://research.google/pubs/long-tail-knowledge-in-large-language-models-taxonomy-mechanisms-interventions-and-implications/" target="_blank" rel="noopener">https://research.google/pubs/long-tail-knowledge-in-large-language-models-taxonomy-mechanisms-interventions-and-implications/</a></p>

<p class="x-unstyled">The humans who train and maintain these systems face real limits: legal risk on copyrighted material, finite compute and data budgets, and the practical impossibility of comprehensively incorporating every high-quality closed or institutional source. Post-training and fine-tuning can add expert judgment or retrieval, but they do not rewrite the base distribution. When the model is used as an interface, the missing low-incidence knowledge is not merely a gap; it becomes a structural preference for the common answer, even when that answer is incomplete or wrong. Careful use therefore still requires external verification and domain effort precisely because the system’s statistical prior favors the frequent over the decisive.</p>

<p class="x-blank">&nbsp;</p>

<h3 class="x-header-two"><strong>OpenAI GPT Comments and Analysis</strong></h3>

<p class="x-unstyled">I asked GPT to make an 2000x800 png of the conversation, then to try again:</p>

<figure class="x-media"><a href="/assets/images/articles/HXGrUdwWgAAouWX.jpg"><img src="/assets/images/articles/HXGrUdwWgAAouWX.jpg" width="1983" height="793" alt="" loading="lazy"></a></figure>

<figure class="x-media"><a href="/assets/images/articles/HXGq8eOWsAA3c2l.jpg"><img src="/assets/images/articles/HXGq8eOWsAA3c2l.jpg" width="1983" height="793" alt="" loading="lazy"></a></figure>

<p class="x-blank">&nbsp;</p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT: </strong>Do you have anything you would like to say about what we discussed? This larger issue of systemic failures and brittleness? Is there anything we are missing that we really ought to know or examine?</p>

<p class="x-unstyled"><strong>OpenAI GPT created: </strong>I’ll reread the full Grok exchange and separate its central argument from the questions it leaves open. I want to examine not just why failures cascade, but why organizations fail to detect, correct, and learn from them—and what evidence would let us test those mechanisms.</p>

<p class="x-unstyled">After rereading your conversation with X Grok, I think the issue is substantially larger than AI hallucinations, software failures, or corporate secrecy individually.</p>

<p class="x-unstyled">You are describing a class of systems in which <strong>errors can accumulate quietly, corrections are delayed, and eventually a relatively small event triggers consequences vastly larger than the original error.</strong></p>

<p class="x-unstyled">Your argument also identifies something particularly important: the organizations responsible for detecting and correcting failures may themselves be part of the failure mechanism.</p>

<p class="x-unstyled">I would extend that argument in several directions. Some are established areas of reliability engineering. Others deserve new measurements and systematic investigation.</p>

<h3 class="x-header-two"><strong>1. The most dangerous problem may be common-mode failure</strong></h3>

<p class="x-unstyled">Suppose a million people ask an AI system a question, and the system gives a seriously wrong answer to 5% of them.</p>

<p class="x-unstyled">That is one problem.</p>

<p class="x-unstyled">Now suppose a million people, companies, governments, and automated systems all receive essentially the <strong>same wrong answer to the same critical question</strong>.</p>

<p class="x-unstyled">That is a fundamentally different problem.</p>

<p class="x-unstyled">With independent errors, different individuals and systems can correct one another. With correlated errors, the supposed backup systems may reinforce the original mistake.</p>

<p class="x-unstyled">A 2025 ICML paper, <em>Correlated Errors in Large Language Models</em>, evaluated more than 350 models. On one benchmark, when two models were both wrong, they gave the same wrong answer 60% of the time. The researchers also found substantial correlation across different architectures and providers.</p>

<p class="x-unstyled">Proceedings of Machine Learning Research</p>

<p class="x-unstyled">This means that simply adding more AIs, agents, reviewers, or voting mechanisms does not necessarily improve reliability.</p>

<p class="x-unstyled"><strong>The relevant quantity is not how many entities agree, but how independently they reach their conclusions and how their conclusions can be checked against reality.</strong></p>

<p class="x-unstyled">That applies to human organizations, too. Ten departments relying on the same faulty report do not constitute ten independent checks.</p>

<h3 class="x-header-two"><strong>2. The disappearance of independent information pathways</strong></h3>

<p class="x-unstyled">Your concern about AI becoming society&#x27;s principal information interface suggests a more serious possibility.</p>

<p class="x-unstyled">Historically, people could follow different information paths: physical measurements, laboratory experiments, professional experience, independent observers, reference libraries, original documents, and discussions with people who had actually performed the work.</p>

<p class="x-unstyled">These paths were imperfect. But their differences were valuable.</p>

<p class="x-unstyled">When all those paths are mediated through a few AI interfaces, society may lose some of that independence.</p>

<p class="x-unstyled">There are at least three ways this can happen:</p>

<ul>
  <li><strong>Selection:</strong> The interface decides which information to present, often without showing what was excluded.</li>
  <li><strong>Interpretation:</strong> The interface replaces complex observations and documents with a synthesized answer.</li>
  <li><strong>Validation:</strong> The same kind of interface is used to check the synthesized answer, potentially repeating the same mistakes.</li>
</ul>

<p class="x-unstyled">A system can therefore become increasingly efficient at delivering answers while becoming less capable of discovering that its shared assumptions are wrong.</p>

<p class="x-unstyled">I would call this <strong>epistemic common-mode failure</strong>: the simultaneous failure of the mechanisms through which a society discovers, evaluates, and corrects what it believes it knows.</p>

<p class="x-unstyled">It is one of the most important systemic risks in the entire discussion.</p>

<h3 class="x-header-two"><strong>3. The speed of failure may be increasing faster than the speed of correction</strong></h3>

<p class="x-unstyled">This is another issue I think deserves much more attention.</p>

<p class="x-unstyled">In traditional organizations, a mistake might travel through a sequence of people: an analyst, a supervisor, a department, an executive, and finally an operating system.</p>

<p class="x-unstyled">Each transfer takes time. That creates delays and bureaucracy, but sometimes those delays also provide opportunities to catch mistakes.</p>

<p class="x-unstyled">An AI-mediated system can collapse those stages into seconds, potentially executing thousands of decisions before anyone notices that the assumptions were wrong.</p>

<p class="x-unstyled">The important quantities become:</p>

<ul>
  <li>Time to create a consequential error</li>
  <li>Time to detect that error</li>
  <li>Time to stop its propagation</li>
  <li>Time to repair the resulting damage</li>
</ul>

<p class="x-unstyled">If errors propagate faster than the system can detect and contain them, greater computing efficiency can actually increase systemic fragility.</p>

<p class="x-unstyled">This suggests an engineering requirement: <strong>Every consequential automated process needs independently operating mechanisms that can observe, interrupt, and contain it.</strong></p>

<p class="x-unstyled">The observers must not depend entirely on the same model, data, permissions, or computing infrastructure as the system being observed.</p>

<h3 class="x-header-two"><strong>4. Rare knowledge can disappear twice</strong></h3>

<p class="x-unstyled">Your final message to Grok concerned knowledge that appears infrequently in training data but may be the only path to a solution.</p>

<p class="x-unstyled">I think there is an even more troubling extension.</p>

<p class="x-unstyled">First, rare knowledge may be underrepresented in a model&#x27;s training.</p>

<p class="x-unstyled">Second, as AI systems increasingly produce the information that people read, publish, search, and reuse, those rare approaches may become less visible in the information environment itself.</p>

<p class="x-unstyled">This is not merely hypothetical. Research published in <em>Nature</em> in 2024 demonstrated that indiscriminate recursive training on model-generated data can produce <strong>model collapse</strong>, in which the tails of the original data distribution are progressively lost. The findings depend on the training regime; retaining original data can mitigate the effect.</p>

<p class="x-unstyled">Nature</p>

<p class="x-unstyled">There may be a related societal phenomenon worth investigating:</p>

<p class="x-unstyled">People increasingly encounter the most commonly generated explanations. Unusual approaches receive less attention, fewer tests, less funding, and less documentation. Eventually the evidence needed to rediscover those approaches may become difficult to find.</p>

<p class="x-unstyled">That last part is a hypothesis about human institutions, not a demonstrated consequence of model collapse. But the two processes could reinforce each other.</p>

<p class="x-unstyled">An open knowledge infrastructure should preserve <strong>rare observations, failed experiments, dissenting explanations, and abandoned approaches</strong>, not merely highly ranked conclusions.</p>

<h3 class="x-header-two"><strong>5. We need to distinguish correctness from recoverability</strong></h3>

<p class="x-unstyled">This is particularly important in your concern that some failures might become impossible to repair.</p>

<p class="x-unstyled">An information system can have excellent accuracy and still be unsafe if its rare errors produce irreversible consequences.</p>

<p class="x-unstyled">Consider the difference between an AI making an incorrect recommendation about a valve and an AI directly operating that valve.</p>

<p class="x-unstyled">The first may be corrected before action. The second may cause physical damage before anyone can intervene.</p>

<p class="x-unstyled">The design questions are different. Can a decision be simulated before execution? Is there a reversible intermediate state? Who can stop it? Can the previous state be reconstructed from independent records? What physical, financial, or social consequences cannot be reversed?</p>

<p class="x-unstyled">A serious reliability specification should describe not only expected performance but also <strong>the maximum damage a single uncorrected error can cause</strong>.</p>

<p class="x-unstyled">That connects directly to the roles and responsibilities of humans, AIs, organizations, and devices. Responsibility needs to include measurable authority, limits on that authority, independent inspection, and a means of intervention.</p>

<h3 class="x-header-two"><strong>6. The missing institutional component is protected reporting of failures</strong></h3>

<p class="x-unstyled">Your conversation emphasizes that organizations often hide their most serious mistakes.</p>

<p class="x-unstyled">There is an existing model that deserves attention: NASA Aviation Safety Reporting System.</p>

<p class="x-unstyled">It has been operating since 1976 and has collected more than two million safety reports. Its central characteristics are voluntary reporting, confidentiality, non-punitive treatment, independent administration, and dissemination of de-identified lessons learned.</p>

<p class="x-unstyled">NASA</p>

<p class="x-unstyled">The key is that a person can describe a dangerous mistake or near miss without automatically exposing themselves to punishment.</p>

<p class="x-unstyled">I think an equivalent system for AI-mediated decisions and global information infrastructure would be valuable.</p>

<p class="x-unstyled">But merely publishing incident counts is insufficient. Each report needs to preserve the actual decision circumstances: inputs, system versions, evidence used, output, actions taken, independent observations, consequences, corrections, and unresolved questions.</p>

<p class="x-unstyled">Confidentiality and public transparency have to be balanced. Some records must protect private information and security-sensitive details while still permitting independent investigation and the sharing of generalizable findings.</p>

<p class="x-unstyled"><strong>The goal is not to find someone to blame for every mistake. It is to ensure that the mistake becomes permanent, usable knowledge and that responsible parties can correct the system.</strong></p>

<h3 class="x-header-two"><strong>7. One assertion in the Grok conversation needs greater precision</strong></h3>

<p class="x-unstyled">This is important because the conversation itself is an example of the phenomena we are discussing.</p>

<p class="x-unstyled">You said AI training datasets contain only freely available internet material or material usable without attribution. Grok largely agreed, and extended the claim to frontier models generally.</p>

<p class="x-unstyled">The underlying concern about incomplete coverage is substantial, but the categorical claim is not accurate. OpenAI, for example, describes training sources that include publicly available information, third-party partnerships, human-provided material, and synthetic data.</p>

<p class="x-unstyled">OpenAI Help Center</p>

<p class="x-unstyled">What we generally cannot establish from publicly available documentation is the complete coverage, relative influence, accuracy, and accessibility of particular bodies of expert knowledge in a given model.</p>

<p class="x-unstyled">That distinction matters.</p>

<p class="x-unstyled">An AI&#x27;s overly agreeable response can create the appearance that an assertion has been independently verified when it has merely been restated with additional detail.</p>

<p class="x-unstyled">It is exactly the kind of failure your broader argument warns about.</p>

<p class="x-unstyled">Likewise, the 5% figure is useful as a scenario, but should not be mistaken for a measured universal error rate. The rate depends on the task, model, conditions, definition of error, and whether errors are independently detected.</p>

<h3 class="x-header-two"><strong>8. What I would actually measure</strong></h3>

<p class="x-unstyled">I think the strongest next development of your argument would be to move from examples and principles to measurable properties.</p>

<p class="x-unstyled">Property - What we should measure</p>

<ul>
  <li>Brittleness - How often small, meaning-preserving changes in input produce consequential changes in decisions</li>
  <li>Error correlation - Whether independent-looking people, models, and organizations make the same mistake</li>
  <li>Knowledge coverage - Which relevant sources, observations, and alternative explanations are missing</li>
  <li>Observability - How quickly an independent observer can recognize a wrong state or decision</li>
  <li>Propagation - How many downstream decisions or systems one mistake can affect</li>
  <li>Recoverability - How much damage can be reversed, and how much is permanent</li>
  <li>Institutional learning - How many reported failures and near misses actually result in verified corrections</li>
  <li>Provenance - Whether the evidence, reasoning basis, system versions, actions, and corrections can be reconstructed</li>
</ul>

<p class="x-unstyled">These are not all new concepts. NIST&#x27;s AI Risk Management Framework already emphasizes validity, reliability, robustness, transparency, accountability, and monitoring under realistic operating conditions.</p>

<p class="x-unstyled">AIRC</p>

<p class="x-unstyled">But I would want these properties measured across complete dependency networks, not just one AI, software product, company, or government agency.</p>

<p class="x-unstyled">For example, a model may appear reliable when evaluated independently. It could still be dangerous if millions of downstream decisions depend on its output with no independent verification.</p>

<h3 class="x-header-two"><strong>9. The larger systemic principle</strong></h3>

<p class="x-unstyled">There is one more distinction I would make.</p>

<ul>
  <li>A system may be complex without being especially brittle.</li>
  <li>A system may be noisy without being unmanageable.</li>
  <li>A system may contain frequent errors while remaining highly reliable because the errors are detected, contained, and repaired.</li>
  <li>Conversely, a system may appear almost perfectly reliable until one uncommon combination of conditions causes a catastrophic failure.</li>
</ul>

<p class="x-unstyled">So I would distinguish <strong>complexity, uncertainty, error frequency, error correlation, propagation, and recoverability</strong> rather than grouping them all under chaos or brittleness.</p>

<p class="x-unstyled">They demand different measurement techniques and different remedies.</p>

<p class="x-unstyled">The positive consequence is that some systems can be made much more reliable without requiring perfect individual components.</p>

<p class="x-unstyled">That is a particularly useful principle for global infrastructure involving billions of humans and increasing numbers of AI and software entities.</p>

<h3 class="x-header-two"><strong>What I most want to say</strong></h3>

<p class="x-unstyled">The biggest missing question, in my view, is this:</p>

<p class="x-unstyled"><strong>Who or what has the responsibility, capability, information, and permission to recognize and correct a systemic failure before it becomes catastrophic?</strong></p>

<p class="x-unstyled">It is not enough to assign an organization responsibility for an outcome. Its members and supporting entities need access to the relevant observations, the ability to recognize abnormal behavior, and authorized means to initiate corrective action.</p>

<p class="x-unstyled">Nor is it enough to make an AI more accurate. We need independent information paths, persistent records, defined intervention rights, recoverable operations, and feedback mechanisms that work before large damages occur.</p>

<p class="x-unstyled">Your argument also leads to a question that I think could support a substantial research program:</p>

<p class="x-unstyled"><strong>Can we measure the correction capacity of an entire information system, society, or organization—not just the accuracy of its individual components?</strong></p>

<p class="x-unstyled">That would include how many errors it can recognize, how quickly corrections propagate, how independently its members can verify claims, and whether the system&#x27;s accumulated memory actually improves subsequent decisions.</p>

<p class="x-unstyled">If I had to identify one principle worth carrying into future global information systems, it would be this:</p>

<p class="x-unstyled"><strong>A reliable society is not one in which nobody makes mistakes. It is one in which mistakes remain visible, cannot propagate without limits, can be corrected before they cause disproportionate harm, and become accessible knowledge that helps everyone avoid repeating them.</strong></p>

<p class="x-unstyled">That shifts our attention from making individual AIs or leaders appear more intelligent toward making the entire society more capable of continuous, distributed learning and correction.</p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT: </strong>Can you show that as a 2000x800 png? Clearly and completely?</p>

<p class="x-unstyled"><strong>OpenAI GPT created: </strong>I’ll make this a systems-engineering diagram rather than another collection of generic icons: failure propagation on one side, the mechanisms of continuous correction on the other, and measurable properties across the bottom. I’ll also distinguish the illustrative 5% error scenario from a measured universal rate. [ banner image ]</p>

<p class="x-blank">&nbsp;</p>

<p class="x-unstyled">Shared conversation with X Grok at <a href="https://x.com/i/grok/share/b2ecdc0317694d5284c94db0c68241e9" target="_blank" rel="noopener">https://x.com/i/grok/share/b2ecdc0317694d5284c94db0c68241e9</a></p>

<p class="x-unstyled">Shared conversation with OpenAI GPT at <a href="https://chatgpt.com/share/6af8a2bd-2c18-83e9-ac3b-776686735d80" target="_blank" rel="noopener">https://chatgpt.com/share/6af8a2bd-2c18-83e9-ac3b-776686735d80</a></p>
