---
title: "Mathematics on the Internet, Yang-Mills example, X Article Editor case"
date: '2026-09-29T11:53:00Z'
author: Richard Collins
handle: '@RichardKCollin2'
original_url: https://x.com/RichardKCollin2/status/2104977805389799707
platform: x
source: x-article
tags:
- writing
- research
- ai-collaboration
read_time: 6 min read
published_at_utc: '2026-09-29T16:53:12.000Z'
---

*Originally published on [X](https://x.com/RichardKCollin2/status/2104977805389799707) on 2026-09-29*

---

# Mathematics on the Internet, Yang-Mills example, X Article Editor case

6 min read

Richard wrote to OpenAI GPT : Can you make rich text version of an article to see if it can paste into the x article editor?  I do not want to have you spend time and my time and find what you say you can produce will not be accepted and correct for X article editor.

OpenAI GPT created:

{\rtf1\ansi\deff0

{\fonttbl{\f0 Arial;}}

\fs24

\b\fs34 Yang-Mills as a Usable Digital Knowledge Object\b0\fs24\par

\par

\b Richard wrote:\b0  Yang-Mills on the Internet too often collapses into insider jargon, simplified boasting, or lectures. What is missing is a usable digital object built from mathematics, datasets, algorithms, and 3D+time visualizations of collision processes.\par

\par

\b OpenAI GPT comment:\b0  The important distinction is between \i describing a theory\i0  and making the theory usable. A useful Yang-Mills object should let a human or AI inspect, run, compare, modify, verify, and visualize real collision processes.\par

\par

\b\fs28 What the object should contain\b0\fs24\par

\par

\li360 \u8226? \b Mathematics\b0  — exact relations, variables, units, constraints, assumptions, and provenance.\par

\li360 \u8226? \b Datasets\b0  — detector signals, reconstructed events, uncertainties, calibration, and source records.\par

\li360 \u8226? \b Algorithms\b0  — simulation, reconstruction, fitting, comparison, inference, and verification.\par

\li360 \u8226? \b 3D+time visualization\b0  — collision geometry, changing energy density, fields, emergent states, decay, and detector response.\par

\li360 \u8226? \b Human interface\b0  — a clean way to explore the same object at different depths without requiring insider vocabulary.\par

\li0

\par

\li540\ri540 \i The mathematical notation is not the mathematical object. LaTeX is presentation markup, not an executable specification of meaning, dependencies, units, provenance, or workflow.\i0\par

\li0\ri0

\par

\b\fs28 Equation-paste test\b0\fs24\par

\par

The next line is intentionally left as ordinary text rather than converted into X LaTeX:\par

\par

F_\{mu nu\} = partial_mu A_nu - partial_nu A_mu + g * [A_mu, A_nu];\par

\par

\b\fs28 Why this matters\b0\fs24\par

\par

The working object should connect measured data, mathematical structure, algorithms, uncertainty, and visualization so that a person can move continuously between \b what happened\b0 , \b how it was measured\b0 , \b how it was modeled\b0 , and \b what can be tried next\b0 .\par

\par

\i End of X Article rich-text paste test.\i0\par

}

Richard wrote:  That rtf will not paste into the X article editor. It treats it only as text. They might use some variant of rtf underneath, but does not seem to accept (by copy and paste nor by "load document") that rtf file you gave me.

OpenAI GPT created: Good. Then we can rule out RTF completely.

The most promising path now is browser-rendered HTML copied through the clipboard, because X’s editor is itself a browser rich-text editor. That is different from giving X an .rtf file: Chrome can place both text/html and text/plain versions of the selected content onto the clipboard, and X may choose the HTML representation.

If the HTML test I gave you preserves headings, bold, italics, bullets, and spacing when copied from Chrome into X, then we have a workable production path.

If it does not, the next test should be even more controlled: a tiny local HTML page with a Copy for X button that explicitly writes both a simple HTML fragment and a plain-text fallback to the clipboard. That would let us test exactly which HTML structures X accepts, without building the full Yang-Mills article first.

So at this point:

RTF: failed — discard it.

HTML browser copy: the important test.

Controlled HTML clipboard writer: next fallback if ordinary browser copy is unreliable.

That is enough experimentation to avoid wasting time on the full article before we know the actual clipboard path.

Richard pasted html copy and paste:

Yang-Mills as a Usable Digital Knowledge Object

Richard wrote: Yang-Mills on the Internet too often collapses into insider jargon, simplified boasting, or lectures. What is missing is a usable digital object built from mathematics, datasets, algorithms, and 3D+time visualizations of collision processes.

OpenAI GPT comment: The important distinction is between describing a theory and making the theory usable. A useful Yang-Mills object should let a human or AI inspect, run, compare, modify, verify, and visualize real collision processes.

What the object should contain

Mathematics — exact relations, variables, units, constraints, assumptions, and provenance.

Datasets — detector signals, reconstructed events, uncertainties, calibration, and source records.

Algorithms — simulation, reconstruction, fitting, comparison, inference, and verification.

3D+time visualization — collision geometry, changing energy density, fields, emergent states, decay, and detector response.

Human interface — a clean way to explore the same object at different depths without requiring insider vocabulary.

The mathematical notation is not the mathematical object. LaTeX is presentation markup, not an executable specification of meaning, dependencies, units, provenance, or workflow.

Equation-paste test

The next line is intentionally left as ordinary text rather than converted into X LaTeX:

F_{mu nu} = partial_mu A_nu - partial_nu A_mu + g * [A_mu, A_nu];

Why this matters

The working object should connect measured data, mathematical structure, algorithms, uncertainty, and visualization so that a person can move continuously between what happened, how it was measured, how it was modeled, and what can be tried next.

End of X Article rich-text paste test.

Richard wrote: The HTML opened as a somewhat clumsy panel in this OpenAI session. I highlighted and copied and pasted to the X editor and it showed clearly. But the equation is not rendered in the editor as math symbols or "equation".  Rendering of math on the Internet is "every person, every different software, every different situation, invent a new way, or do without".

OpenAI GPT created: Yes. That test tells us something useful: ordinary rich text is portable enough; mathematics is not.

The failure is structural:

HTML text formatting has a reasonably shared interchange model: headings, bold, italics, lists, links, paragraphs.

Mathematics does not. LaTeX, MathML, Unicode math, images, CAS expressions, notebook objects, symbolic trees, and application-specific equation editors are all separate islands.

Most systems exchange the appearance or source notation, not the actual mathematical object.

So copying an equation usually loses either its rendering, its semantics, its computability, or all three.

For the X articles, I think we should stop fighting that battle. We now know the practical rule:

Use browser-rendered HTML for the article structure. Preserve equations as literal source text exactly as they occurred in the conversation.

For especially important equations, we could later insert an image containing the rendered equation plus a diagram or explanatory context—but that would be an illustration, not the canonical mathematical object.

The larger Internet problem is exactly what you said: there ought to be one transportable equation object containing:

meaning + structure + symbols + units + executable operations + provenance + multiple renderings.

Then LaTeX, MathML, ASCII, spoken mathematics, program code, plots, and 3D visualizations would merely be views of the same underlying object.

Instead, today we repeatedly translate between representations and hope nothing important gets lost.

For the Yang-Mills X article, though, the HTML experiment succeeded enough that I think we now have a viable route for the full text.

Richard wrote:  So can you make an html object that I can open here, then copy and paste into an empty x article editor session?

OpenAI GPT created:
