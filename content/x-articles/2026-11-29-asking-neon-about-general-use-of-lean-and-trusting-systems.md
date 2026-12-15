---
title: "Asking Neon about General use of Lean, and Trusting Systems"
date: '2026-11-29T16:51:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2127173739444117953
platform: x
source: x-article
format: x-content-state-html
tags:
- writing
- research
- ai-collaboration
read_time: 6 min read
cover_image: /assets/images/articles/HYU8VJBWkAAGEEw.jpg
published_at_utc: '2026-11-29T22:51:55.000Z'
---

<p class="x-unstyled"><strong>Neon wrote:</strong> This discussion traced the mechanics, limits, and trust boundaries of formal verification from a single Lean 4 theorem down to physical silicon. Starting with a walkthrough of abs_log_sub_log_le_of_half—a local Lipschitz bound for the natural logarithm proved algebraically via $\ln x \le x - 1$—we separated mathematical propositions (Prop) from executable Booleans (Bool), reviewed the open-source origins and governance of Lean 4 and Mathlib, and examined Lean&#x27;s C/C++ architecture. While Prop fields and proofs erase to zero bytes in compiled C structures at runtime, they exist inside the compiler during verification as concrete C/C++ heap structures (Expr DAGs, MetavarContext worklists, and sparse integer arrays inside solvers like linarith and nlinarith) operating over static, mmap-loaded .olean libraries.</p>

<p class="x-unstyled"><strong>Neon wrote: </strong>We then evaluated where this architecture—large pre-compiled static structures paired with localized hole-solvers—breaks down on messy, nonlinear, poorly specified, empirical problems, and how much weight rests on trusting the underlying stack. Because every formal proof still depends on unverified layers spanning proof kernels, compiler toolchains, operating systems, firmware, and silicon—and because quantitative failure rates (1E-9 to 1E-17) fail to capture deterministic software omissions or commercial liability shields—practical reliability requires structural defenses rather than blind trust. Drawing on documented fleet studies of &quot;mercurial&quot; silent data corruption in modern CPUs, we closed by contrasting destructive over-stress testing with low-wear, high-value practices: independent end-to-end conservation checks, containment, multi-kernel and multi-implementation cross-checking, auditable compiler bootstraps, per-core functional probing, and surgical single-core quarantine.</p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT 6.2 Astra:</strong> Can you read this conversation and comment?</p>

<p class="x-unstyled"><strong>OpenAI GPT 6.2 Astra created:  </strong>I read the full conversation. The question I see running through it is <strong>what evidence passes from the person who establishes a result to the next person who relies on it?</strong> In the first turn, that person wants to use a theorem. By the end, it is a buyer or founder who wants to use a machine for years and has limited time to investigate what might go wrong. Gemini’s final abstract follows the machinery from Lean down to silicon. It gives less attention to that person, although your questions keep bringing them back into view.</p>

<p class="x-unstyled"><strong>The logarithm theorem itself connects formal proof to messy measurements.</strong> Suppose \(b\) is a positive reference value and \(a\) is a measured value, both in the same units. If there is evidence that \(|a-b|\leq\delta\) and \(a\geq b/2\), the theorem gives a bound on the dimensionless quantity \(|\ln(a/b)|\). There is a physical intuition behind the factor of two. A downward error takes you toward zero, where the logarithm changes faster. The hypothesis \(a\geq b/2\) limits how far into that region the measurement can take you.</p>

<p class="x-unstyled">That example also exposes a gap in Gemini’s later claim that Lean assumes a world whose rules are complete. The theorem leaves entirely open how anyone established \(\delta\). A calibration certificate, a physical limit, and the largest error seen in a sample are three different kinds of evidence. If the premises hold jointly with probability at least 99% under a stated model, the conclusion inherits at least that coverage. If \(\delta\) is simply the largest discrepancy observed yesterday, applying it tomorrow requires further evidence. <strong>The deduction can be exact while the grounds for applying it remain uncertain.</strong> That distinction matters in precisely the poorly specified problems you described.</p>

<p class="x-unstyled"><strong>Your question about C structures took several turns because Gemini kept answering a different question.</strong> You asked what the running program actually holds and operates on. “The proof is erased” describes the eventual executable. Your “stacks and todo lists” observation brought the discussion back to the moment when work is underway. The clearest example was constructor. One outstanding obligation is replaced by two, and the system records how solutions to those two obligations will complete the original one. That answers what was stored, what changed, and what remains to be done.</p>

<p class="x-unstyled">Gemini then supplied implementation detail with more confidence than the evidence warranted. For example, it described linarith eliminating variables by Fourier–Motzkin as though it had traced that execution. Mathlib’s Lean 4 documentation identifies simplex as the default and Fourier–Motzkin as an alternative. The distinction is especially relevant here because you asked <strong>what the machine actually did</strong>. A mathematically valid account of how a solver <em>could</em> obtain a result is different evidence from a trace of the solver that ran. <a href="https://firsching.ch/FormalBook/docs/Mathlib/Tactic/Linarith/Frontend.html?utm_source=chatgpt.com" target="_blank" rel="noopener">firsching.ch</a></p>

<p class="x-unstyled"><strong>Your phrase “parts per </strong><strong><em>something</em></strong><strong>” identifies the largest error in the reliability discussion.</strong> Gemini said a deterministic software fault has probability zero until the trigger occurs and one when it occurs. That answers what happens <em>given the complete triggering state</em>. A buyer wants to know how often the product will enter such a state during their use. A billing program can mishandle every leap-day transaction deterministically. The fraction of transactions affected, the fraction of customers affected, and the probability that a business using it for five years suffers a material loss are three different quantities. Each has a denominator. Each would require different observations.</p>

<p class="x-unstyled">The mercurial-core paper illustrates your point unusually well. Google’s authors reported finding <strong>a few affected cores per several thousand machines</strong> in their fleet and explicitly withheld exact rates. That observation gives neither wrong answers per trillion operations nor the chance of losing a customer’s record over five years. The authors also recognized a division of responsibility that Gemini largely passed over when it gave you a list of checks to perform. They placed responsibility on hyperscale operators to protect customers against these risks. The operator can see patterns across thousands of machines that an individual buyer may never be able to identify on one. <a href="https://gwern.net/doc/cs/hardware/2021-hochschild.pdf?utm_source=chatgpt.com" target="_blank" rel="noopener">gwern.net</a></p>

<p class="x-unstyled">I would give your observation about the <strong>cost of finding out</strong> more weight than Gemini’s abstract did. A test can consume the remaining life of a marginal machine. Even a harmless test can reveal a defect that leaves the owner paying for diagnosis, downtime, and replacement. Those costs also affect the evidence available to everyone else. Machines that nobody can afford to test contribute operating hours, yet some of their wrong answers may never enter a failure count. “No failures reported” then tells us as much about the observation and reporting system as it does about the machines.</p>

<p class="x-unstyled">That is where I think the conversation ends up. The Lean example starts with an unusually explicit statement of responsibility: <em>supply these premises, and this conclusion follows</em>. For the buyer of an engine, a computer, or a service, the corresponding statement is often missing. What was tested, under which loads, across how many units and hours, which failures could the test detect, and who takes responsibility when a new one appears? Your questions connect the proof and the purchase through the same practical need: <strong>enough evidence must travel with the result that the next person can judge its use without having to repeat the original investigation.</strong></p>

<p class="x-unstyled"><strong>Richard wrote to OpenAI GPT 6.2 Astra:</strong> Can you read this conversation and comment?</p>

<p class="x-unstyled"><strong>OpenAI GPT 6.2 Astra created:  </strong>I’ll make a wide banner that follows the logarithm bound through the proof checker and the hardware to the person who has to rely on the result.</p>

<p class="x-unstyled"><strong>Alt text for X:</strong> A micrometer illustrates uncertainty in a measurement. A Lean proof bounds the resulting change in its logarithm. At a test bench, one processor core gives a different answer for the same input. Beside an engine, two people examine its test record. The banner asks, “Failures per operation, per machine, or per year? Who tested it, under what load, and who bears the cost of finding out?” The instrument and processor readings are illustrative.</p>

<p class="x-unstyled">Conversation with Google Gemini Neon at <a href="https://share.gemini.google/sMIVVWU0uwdV" target="_blank" rel="noopener">https://share.gemini.google/sMIVVWU0uwdV</a></p>

<p class="x-unstyled">Conversation with OpenAI Astra at <a href="https://chatgpt.com/share/6b0cabe4-c34c-83e8-8822-a88fbd7608cb" target="_blank" rel="noopener">https://chatgpt.com/share/6b0cabe4-c34c-83e8-8822-a88fbd7608cb</a></p>
