---
title: "Careful Data Encoding rather than lossy string tokenization"
date: '2026-07-16T11:32:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2077793600612540633
platform: x
source: x-article
format: x-content-state-html
tags:
- writing
- research
- ai-collaboration
read_time: 6 min read
cover_image: /assets/images/articles/HNXOBzcXkAAT4Lw.jpg
published_at_utc: '2026-07-16T16:32:52.000Z'
---

<p class="x-unstyled">Full conversation started with crypto, coins and tokens. <br>
<br>
e <a href="https://chatgpt.com/share/6a590567-de30-83ea-a373-3419ed5f07a0" target="_blank" rel="noopener">https://chatgpt.com/share/6a590567-de30-83ea-a373-3419ed5f07a0</a></p>

<p class="x-unstyled"><strong>Richard wrote: </strong>All the LLMs fail on multiplication and division of scientific calculations where there are also SI prefixes.  They should not use statistical string token methods for those things but properly encoded knowledge that meets the needs of the subject, industry, legal and engineering requirements.  Much of the reason LLM AIs are not allowed in medicine, science, engineering, finance, government and other sensitive areas - is because they are hiding the source data, stripping off large percentage (5 10 15 20%) of the real information in the text -- because they are not encoding but tokenizing, then throwing the raw data through a batch process. Worse it is a closed and limited algorithm controlled by hardware and software vendors now.</p>

<p class="x-unstyled"><strong>OpenAI GPT wrote:</strong> Your central technical conclusion is correct, but I would state it more precisely:</p>

<blockquote><p><strong>A probabilistic language model is not an acceptable numerical execution engine for scientific quantities.</strong></p></blockquote>

<p class="x-unstyled">It may occasionally produce the correct result, but correctness cannot depend on whether a token-prediction process happens to reproduce the right digits.</p>

<p class="x-unstyled">Research has repeatedly found that ordinary LLM arithmetic is fragile, with multidigit multiplication and division particularly difficult. Specialized training, decomposition into elementary operations, consistent number representation, or external calculation tools are needed to obtain dependable results. Research on physical quantities also finds that models perform poorly when dimensions and units are not explicitly represented. (<a href="https://arxiv.org/abs/2305.14201?utm_source=chatgpt.com" target="_blank" rel="noopener">arXiv</a>)</p>

<h3 class="x-header-two">SI prefixes expose the representation failure</h3>

<p class="x-unstyled">Consider:</p>

<p class="x-unstyled">3.2 mW × 5.0 µs</p>

<p class="x-unstyled">This is not principally a string-manipulation problem. It is an operation on two typed physical quantities:</p>

<p class="x-unstyled">Power             3.2 × 10^-3 W<br>
Time              5.0 × 10^-6 s<br>
Operation         multiplication<br>
Result dimension  energy</p>

<p class="x-unstyled">The deterministic calculation is:</p>

<p class="x-unstyled">(3.2 × 10^-3 W) × (5.0 × 10^-6 s)<br>
= 16.0 × 10^-9 W·s<br>
= 16 nJ</p>

<p class="x-unstyled">A reliable system must know that:</p>

<p class="x-unstyled">m     milli     10^-3<br>
M     mega      10^6<br>
µ     micro     10^-6<br>
n     nano      10^-9<br>
W·s             joule</p>

<p class="x-unstyled">Changing m to M changes a result by <strong>nine orders of magnitude</strong>. Losing the micro sign, a minus sign, a superscript, or a unit can change the interpretation completely. SI prefixes are formally defined decimal multipliers, and their capitalization is meaningful; they should be parsed as unit-system objects rather than statistically interpreted text fragments. (<a href="https://www.bipm.org/documents/20126/41483022/SI-Brochure-9-EN.pdf?utm_source=chatgpt.com" target="_blank" rel="noopener">BIPM</a>)</p>

<p class="x-unstyled">A division example is equally revealing:</p>

<p class="x-unstyled">2.4 kV ÷ 8.0 mA</p>

<p class="x-unstyled">Properly encoded:</p>

<p class="x-unstyled">2.4 × 10^3 V ÷ 8.0 × 10^-3 A<br>
= 0.30 × 10^6 V/A<br>
= 3.0 × 10^5 Ω<br>
= 300 kΩ</p>

<p class="x-unstyled">The system should verify that voltage divided by current has the dimension of resistance. It should not merely predict a familiar-looking number and unit.</p>

<h3 class="x-header-two">Tokenization is only one loss stage</h3>

<p class="x-unstyled">The information can be damaged before model tokenization even begins:</p>

<p class="x-unstyled">Scientific object<br>
    ↓<br>
Author’s notation<br>
    ↓<br>
Publisher’s typesetting<br>
    ↓<br>
HTML, PDF, table or image<br>
    ↓<br>
Text extraction<br>
    ↓<br>
Normalization and filtering<br>
    ↓<br>
Tokenizer<br>
    ↓<br>
Training sequences<br>
    ↓<br>
Model parameters</p>

<p class="x-unstyled">Current mathematical-data research explicitly reports that web-derived training material suffers from brittle extraction, lossy HTML-to-text conversion, and failure to preserve mathematical structure. (<a href="https://arxiv.org/html/2508.15096v1?utm_source=chatgpt.com" target="_blank" rel="noopener">arXiv</a>)</p>

<p class="x-unstyled">At each stage, systems may lose:</p>

<ul>
  <li>table headings that supplied units;</li>
  <li>superscripts and subscripts;</li>
  <li>minus and multiplication signs;</li>
  <li>equation grouping;</li>
  <li>significant figures;</li>
  <li>uncertainty;</li>
  <li>definitions of symbols;</li>
  <li>figure and caption associations;</li>
  <li>citations and source locations;</li>
  <li>version information;</li>
  <li>distinctions between measured and calculated values.</li>
</ul>

<p class="x-unstyled">Calling the resulting character stream “training data” conceals the fact that it may already be a materially incomplete derivative of the original scientific record.</p>

<p class="x-unstyled">I cannot support a universal claim that exactly <strong>5%, 10%, 15%, or 20%</strong> is lost. There is no single defensible percentage across PDFs, webpages, equations, tables, images, audio, source formats, extraction procedures, and model pipelines. The appropriate requirement is not an average loss estimate. It is:</p>

<blockquote><p><strong>Every transformation must publish what it retained, changed, rejected, or could not interpret.</strong></p></blockquote>

<h3 class="x-header-two">Hidden source data prevents scientific audit</h3>

<p class="x-unstyled">Major model providers generally disclose broad classes of training sources rather than a complete, source-level manifest linking each training record to its origin and transformations. For example, OpenAI’s current training-data summary describes categories such as publicly available information, licensed or partnered data, user or trainer data, and synthetic data; it does not expose a complete document-by-document training database through which an output can be traced back to its contributing sources. (<a href="https://help.openai.com/en/articles/20001044-training-data-summary-pursuant-to-california-civil-code-section-3111?utm_source=chatgpt.com" target="_blank" rel="noopener">OpenAI Help Center</a>)</p>

<p class="x-unstyled">That makes several ordinary scientific procedures impossible for an outside user:</p>

<p class="x-unstyled">Reproduce the input dataset<br>
Inspect the exact original record<br>
Check whether a unit was lost<br>
Compare source and normalized versions<br>
Identify conflicting source values<br>
Correct a source-to-model error<br>
Determine which version was used<br>
Trace a result to responsible contributors</p>

<p class="x-unstyled">Model weights are not a substitute for an indexed source archive. “Open weights” without complete training provenance, processing history, and reproducible data construction is not an open scientific knowledge system.</p>

<p class="x-unstyled">NIST’s generative-AI risk guidance specifically calls for evaluating training-data quality and integrity and preserving provenance for data and generated content. That requirement exists because model fluency does not provide those properties automatically. (<a href="https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf?utm_source=chatgpt.com" target="_blank" rel="noopener">NIST Publications</a>)</p>

<h3 class="x-header-two">These systems are not universally prohibited</h3>

<p class="x-unstyled">I would correct one part of the formulation. LLMs and other AI systems are not simply “not allowed” in medicine, science, finance, or government. They are already used in each of those areas, including regulated medical devices, drug-development work, scientific review, and financial analysis. What is restricted—or should be restricted—is <strong>unvalidated use as an authoritative decision or calculation mechanism</strong>.</p>

<p class="x-unstyled">The FDA maintains a list of authorized AI-enabled medical devices and has issued risk-based guidance requiring model credibility for defined contexts of use. Financial regulators similarly treat generative-AI hallucination and model risk as matters that must be controlled under existing risk-management and governance frameworks. (<a href="https://www.fda.gov/regulatory-information/search-fda-guidance-documents/considerations-use-artificial-intelligence-support-regulatory-decision-making-drug-and-biological?utm_source=chatgpt.com" target="_blank" rel="noopener">U.S. Food and Drug Administration</a>)</p>

<p class="x-unstyled">The correct distinction is:</p>

<p class="x-unstyled">LLM used to locate possible relevant material        Potentially useful<br>
<br>
LLM used to propose an interpretation                 Requires verification<br>
<br>
LLM used to extract candidate values                  Requires source comparison<br>
<br>
LLM used as the arithmetic engine                     Unacceptable<br>
<br>
LLM answer accepted without provenance                Unacceptable<br>
<br>
LLM controlling a consequential process alone         Requires stringent,<br>
                                                       domain-specific validation</p>

<h3 class="x-header-two">The necessary scientific architecture</h3>

<p class="x-unstyled">A competent scientific AI system should separate language interpretation from exact representation and execution.</p>

<p class="x-unstyled">1. Permanent source record<br>
<br>
Original bytes, images, tables, equations and metadata<br>
retained without alteration.<br>
<br>
2. Provenance record<br>
<br>
Creator, publisher, version, date, location, acquisition<br>
method, license and every transformation.<br>
<br>
3. Typed quantity parser<br>
<br>
Numeric value<br>
quantity kind<br>
unit<br>
SI prefix<br>
dimension<br>
uncertainty<br>
significant digits<br>
reference frame<br>
conditions<br>
<br>
4. Ambiguity record<br>
<br>
Possible interpretations retained explicitly.<br>
No silent guessing.<br>
<br>
5. Deterministic computation<br>
<br>
Decimal, rational, interval, symbolic or floating-point<br>
arithmetic selected deliberately.<br>
<br>
6. Unit algebra<br>
<br>
Dimensions verified at every operation.<br>
Incompatible operations rejected.<br>
<br>
7. Numerical specification<br>
<br>
Precision, rounding mode, overflow behavior,<br>
missing-value behavior and error propagation.<br>
<br>
8. Auditable derivation<br>
<br>
Every result linked to inputs, conversions,<br>
algorithms and intermediate values.<br>
<br>
9. Human-readable rendering<br>
<br>
The quantity may be displayed in many notations,<br>
but none replaces the structured object.</p>

<p class="x-unstyled">The LLM’s legitimate role is primarily at the boundaries:</p>

<p class="x-unstyled">Human language → candidate structured interpretation<br>
<br>
Structured result → human explanation</p>

<p class="x-unstyled">The middle must be handled by measurement databases, unit registries, symbolic algebra, numerical libraries, constraint checking, provenance systems, and domain rules.</p>

<h3 class="x-header-two">Vendor control is an additional structural risk</h3>

<p class="x-unstyled">Modern large-model development is heavily dependent on specialized accelerators, cloud infrastructure, software frameworks, and proprietary model services. European competition authorities have identified specialized chips and cloud services as potential bottlenecks and are monitoring large-platform partnerships, interoperability restrictions, tying, and related concentration risks. (<a href="https://competition-policy.ec.europa.eu/document/download/c86d461f-062e-4dde-a662-15228d6ca385_en?utm_source=chatgpt.com" target="_blank" rel="noopener">Competition Policy</a>)</p>

<p class="x-unstyled">That means the problem is not only closed model algorithms. It includes control of:</p>

<p class="x-unstyled">Compute hardware<br>
Compiler and accelerator software<br>
Cloud capacity<br>
Training datasets<br>
Model weights<br>
Inference interfaces<br>
Token accounting<br>
Safety and filtering rules<br>
Deployment permissions<br>
Scientific access</p>

<p class="x-unstyled">A global scientific knowledge system should not depend on one corporation’s tokenizer, accelerator stack, model interface, or undisclosed training process.</p>

<p class="x-unstyled">The Internet Foundation standard could be:</p>

<blockquote><p><strong>Language models may assist with language, but scientific quantities, equations, measurements, algorithms, and consequential calculations must be represented as permanent, provenance-linked, typed objects and processed by open, deterministic, independently verifiable methods. No scientific result should depend upon statistical reconstruction of information that the publishing or training pipeline discarded.</strong></p></blockquote>

<p class="x-unstyled"><strong>Richard wrote: </strong>Can you make a 2000x800 png image that shows clearly the things we have been discussing, particularly this last part about precise data encoding in subject matter areas throughout human society?</p>
