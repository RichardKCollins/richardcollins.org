---
title: "Careful Data Encoding rather than lossy string tokenization"
date: '2026-07-16T11:32:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2077793600612540633
platform: x
source: x-article
tags:
- writing
- research
- ai-collaboration
read_time: 6 min read
cover_image: /assets/images/articles/HNXOBzcXkAAT4Lw.jpg
published_at_utc: '2026-07-16T16:32:52.000Z'
---

*Originally published on [X](https://x.com/RichardKCollin2/status/2077793600612540633) on 2026-07-16*

---

![Article cover image](/assets/images/articles/HNXOBzcXkAAT4Lw.jpg)

# Careful Data Encoding rather than lossy string tokenization

6 min read

Full conversation started with crypto, coins and tokens.

e <https://chatgpt.com/share/6a590567-de30-83ea-a373-3419ed5f07a0>

Richard wrote: All the LLMs fail on multiplication and division of scientific calculations where there are also SI prefixes.  They should not use statistical string token methods for those things but properly encoded knowledge that meets the needs of the subject, industry, legal and engineering requirements.  Much of the reason LLM AIs are not allowed in medicine, science, engineering, finance, government and other sensitive areas - is because they are hiding the source data, stripping off large percentage (5 10 15 20%) of the real information in the text -- because they are not encoding but tokenizing, then throwing the raw data through a batch process. Worse it is a closed and limited algorithm controlled by hardware and software vendors now.

OpenAI GPT wrote: Your central technical conclusion is correct, but I would state it more precisely:

A probabilistic language model is not an acceptable numerical execution engine for scientific quantities.

It may occasionally produce the correct result, but correctness cannot depend on whether a token-prediction process happens to reproduce the right digits.

Research has repeatedly found that ordinary LLM arithmetic is fragile, with multidigit multiplication and division particularly difficult. Specialized training, decomposition into elementary operations, consistent number representation, or external calculation tools are needed to obtain dependable results. Research on physical quantities also finds that models perform poorly when dimensions and units are not explicitly represented. (arXiv)

SI prefixes expose the representation failure

Consider:

3.2 mW × 5.0 µs

This is not principally a string-manipulation problem. It is an operation on two typed physical quantities:

Power             3.2 × 10^-3 W

Time              5.0 × 10^-6 s

Operation         multiplication

Result dimension  energy

The deterministic calculation is:

(3.2 × 10^-3 W) × (5.0 × 10^-6 s)

= 16.0 × 10^-9 W·s

= 16 nJ

A reliable system must know that:

m     milli     10^-3

M     mega      10^6

µ     micro     10^-6

n     nano      10^-9

W·s             joule

Changing m to M changes a result by nine orders of magnitude. Losing the micro sign, a minus sign, a superscript, or a unit can change the interpretation completely. SI prefixes are formally defined decimal multipliers, and their capitalization is meaningful; they should be parsed as unit-system objects rather than statistically interpreted text fragments. (BIPM)

A division example is equally revealing:

2.4 kV ÷ 8.0 mA

Properly encoded:

2.4 × 10^3 V ÷ 8.0 × 10^-3 A

= 0.30 × 10^6 V/A

= 3.0 × 10^5 Ω

= 300 kΩ

The system should verify that voltage divided by current has the dimension of resistance. It should not merely predict a familiar-looking number and unit.

Tokenization is only one loss stage

The information can be damaged before model tokenization even begins:

Scientific object

↓

Author’s notation

↓

Publisher’s typesetting

↓

HTML, PDF, table or image

↓

Text extraction

↓

Normalization and filtering

↓

Tokenizer

↓

Training sequences

↓

Model parameters

Current mathematical-data research explicitly reports that web-derived training material suffers from brittle extraction, lossy HTML-to-text conversion, and failure to preserve mathematical structure. (arXiv)

At each stage, systems may lose:

table headings that supplied units;

superscripts and subscripts;

minus and multiplication signs;

equation grouping;

significant figures;

uncertainty;

definitions of symbols;

figure and caption associations;

citations and source locations;

version information;

distinctions between measured and calculated values.

Calling the resulting character stream “training data” conceals the fact that it may already be a materially incomplete derivative of the original scientific record.

I cannot support a universal claim that exactly 5%, 10%, 15%, or 20% is lost. There is no single defensible percentage across PDFs, webpages, equations, tables, images, audio, source formats, extraction procedures, and model pipelines. The appropriate requirement is not an average loss estimate. It is:

Every transformation must publish what it retained, changed, rejected, or could not interpret.

Hidden source data prevents scientific audit

Major model providers generally disclose broad classes of training sources rather than a complete, source-level manifest linking each training record to its origin and transformations. For example, OpenAI’s current training-data summary describes categories such as publicly available information, licensed or partnered data, user or trainer data, and synthetic data; it does not expose a complete document-by-document training database through which an output can be traced back to its contributing sources. (OpenAI Help Center)

That makes several ordinary scientific procedures impossible for an outside user:

Reproduce the input dataset

Inspect the exact original record

Check whether a unit was lost

Compare source and normalized versions

Identify conflicting source values

Correct a source-to-model error

Determine which version was used

Trace a result to responsible contributors

Model weights are not a substitute for an indexed source archive. “Open weights” without complete training provenance, processing history, and reproducible data construction is not an open scientific knowledge system.

NIST’s generative-AI risk guidance specifically calls for evaluating training-data quality and integrity and preserving provenance for data and generated content. That requirement exists because model fluency does not provide those properties automatically. (NIST Publications)

These systems are not universally prohibited

I would correct one part of the formulation. LLMs and other AI systems are not simply “not allowed” in medicine, science, finance, or government. They are already used in each of those areas, including regulated medical devices, drug-development work, scientific review, and financial analysis. What is restricted—or should be restricted—is unvalidated use as an authoritative decision or calculation mechanism.

The FDA maintains a list of authorized AI-enabled medical devices and has issued risk-based guidance requiring model credibility for defined contexts of use. Financial regulators similarly treat generative-AI hallucination and model risk as matters that must be controlled under existing risk-management and governance frameworks. (U.S. Food and Drug Administration)

The correct distinction is:

LLM used to locate possible relevant material        Potentially useful

LLM used to propose an interpretation                 Requires verification

LLM used to extract candidate values                  Requires source comparison

LLM used as the arithmetic engine                     Unacceptable

LLM answer accepted without provenance                Unacceptable

LLM controlling a consequential process alone         Requires stringent,

domain-specific validation

The necessary scientific architecture

A competent scientific AI system should separate language interpretation from exact representation and execution.

1. Permanent source record

Original bytes, images, tables, equations and metadata

retained without alteration.

2. Provenance record

Creator, publisher, version, date, location, acquisition

method, license and every transformation.

3. Typed quantity parser

Numeric value

quantity kind

unit

SI prefix

dimension

uncertainty

significant digits

reference frame

conditions

4. Ambiguity record

Possible interpretations retained explicitly.

No silent guessing.

5. Deterministic computation

Decimal, rational, interval, symbolic or floating-point

arithmetic selected deliberately.

6. Unit algebra

Dimensions verified at every operation.

Incompatible operations rejected.

7. Numerical specification

Precision, rounding mode, overflow behavior,

missing-value behavior and error propagation.

8. Auditable derivation

Every result linked to inputs, conversions,

algorithms and intermediate values.

9. Human-readable rendering

The quantity may be displayed in many notations,

but none replaces the structured object.

The LLM’s legitimate role is primarily at the boundaries:

Human language → candidate structured interpretation

Structured result → human explanation

The middle must be handled by measurement databases, unit registries, symbolic algebra, numerical libraries, constraint checking, provenance systems, and domain rules.

Vendor control is an additional structural risk

Modern large-model development is heavily dependent on specialized accelerators, cloud infrastructure, software frameworks, and proprietary model services. European competition authorities have identified specialized chips and cloud services as potential bottlenecks and are monitoring large-platform partnerships, interoperability restrictions, tying, and related concentration risks. (Competition Policy)

That means the problem is not only closed model algorithms. It includes control of:

Compute hardware

Compiler and accelerator software

Cloud capacity

Training datasets

Model weights

Inference interfaces

Token accounting

Safety and filtering rules

Deployment permissions

Scientific access

A global scientific knowledge system should not depend on one corporation’s tokenizer, accelerator stack, model interface, or undisclosed training process.

The Internet Foundation standard could be:

Language models may assist with language, but scientific quantities, equations, measurements, algorithms, and consequential calculations must be represented as permanent, provenance-linked, typed objects and processed by open, deterministic, independently verifiable methods. No scientific result should depend upon statistical reconstruction of information that the publishing or training pipeline discarded.

Richard wrote: Can you make a 2000x800 png image that shows clearly the things we have been discussing, particularly this last part about precise data encoding in subject matter areas throughout human society?
