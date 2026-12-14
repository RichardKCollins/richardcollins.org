---
title: "Draft - Plans for Deterministic Layout for the Internet"
date: "2026-12-14T11:00:00Z"
author: "Richard Collins"
handle: "@RichardKCollin2"
read_time: "6 min read"
tags: ["draft", "internet-foundation", "html", "layout", "plans"]
---

> **Draft. A plan and a hope, not a commitment.** This is a working document from The Internet Foundation. It will change as the ideas are tested.

## Summary

The web was built so that a page *suggests* how it should look and each browser *decides*. Today that decision runs through cascading styles, floats, stacking contexts, layers, compositors, font fallbacks and GPU drivers, and the same page can look different on every device, in every browser, and from one month to the next.

This plan proposes the opposite: **deterministic layout**. A page, its fonts and a stated screen size should produce exactly the same boxes, lines and pixels everywhere, every time. That one property makes pages cheaper to render, possible to test and archive exactly, and readable by AIs and assistive tools without guessing what a person sees.

The plan has three parts:

1. **A simpler page format** with a small, explicit layout model and no hidden cascade.
2. **A CPU-only reference renderer**, small enough for one person to read, that defines the correct output bit for bit.
3. **A gradual path** that converts the new format to today's HTML, so it works in existing browsers from the first day.

## The problem: endless layers and stacks

A modern page is not laid out once. It is resolved through many interacting systems:

- **The cascade.** Thousands of style rules from many sources compete, and the winning value for any property depends on selector specificity, source order, inheritance and media queries.
- **Many layout modes in one tree.** Normal flow, floats, absolute and fixed positioning, flexbox, grid, tables, multi-column and inline formatting all interact.
- **Stacking and layers.** `z-index`, stacking contexts, transforms, opacity and filters decide what is drawn on top, often in ways authors did not intend.
- **Late changes.** Scripts, web fonts and images arriving later cause the page to reflow and jump.
- **The drawing stack.** The final pixels depend on the browser's compositor, the operating system and the GPU driver.

The cost is real. Browser engines have become some of the largest programs ever written. A count of the Firefox source on December 14, 2026 found **496,279 files**, 42% of them tests, written largely to check that layout and rendering agree across browsers. Every device pays for this complexity in memory, energy and time, and every page author pays for it in workarounds.

The deeper cost is that **nobody can say exactly what a page looks like**. Not the author, not an archive, not a search engine, and not an AI asked to help a person use it.

## What deterministic layout means

> Given the same document, the same fonts and the same viewport class, every conforming renderer produces the same layout tree and the same pixels.

This is not a new idea in computing. Donald Knuth designed TeX so that a document typesets identically on every machine, and it has done so for decades. The web chose flexibility instead. The goal here is to recover determinism without giving up what made the web succeed: links, reflow to different screens, and open, readable source.

Determinism does **not** mean one fixed page size. A page can still adapt to a phone, a laptop or a wall display. It means the adaptation is **defined**: for each stated viewport class, there is exactly one correct result.

## Design principles

| Principle | What it means |
|---|---|
| **Small explicit layout model** | A few primitives (blocks, rows, columns, grids and flowing text), each with fully specified rules. No overlapping modes. |
| **No hidden cascade** | Every element's final style is visible in the document or in one named, versioned style sheet. Nothing is inherited by surprise. |
| **Bounded cost** | Layout runs in one predictable pass, with time and memory proportional to the size of the page. |
| **Specified fonts and text shaping** | Fonts are embedded or referenced by content hash, and shaping rules are fixed, so a line breaks at the same place everywhere. |
| **Layout is part of the record** | The computed layout (every box, line and coordinate) can be saved with the page, supporting lossless sharing and exact archives. |
| **Made for AI and assistive tools** | Every element has a stable identity, a meaning and exact coordinates, so a reader or an AI knows what is where without simulating a browser. |
| **Every human language from the start** | Bangla, Arabic, Chinese, Devanagari, vertical and right-to-left text are first-class, not afterthoughts. |
| **CPU-only reference** | The correct output is defined by a renderer that needs no GPU. |

## Why CPU-only rendering

GPUs are fast, but they are a poor foundation for an open, permanent web:

- **Locked down.** Drivers and firmware are mostly closed, vary by vendor, and change without notice.
- **Not reproducible.** Floating-point behavior, anti-aliasing and blending differ between GPUs, so pixel-exact results across devices are not guaranteed.
- **Not universal.** Many small computers, embedded systems and older machines have no usable GPU.

A CPU renderer can be small, fully open, auditable and identical on every machine, from a server to a microcontroller with a display. With a simple, deterministic layout model, CPU drawing is fast enough. Most of today's rendering cost comes from what HTML and CSS allow pages to do, not from drawing pixels. GPUs can still be used later as an *optional accelerator*, checked against the CPU reference.

## What it makes possible

- **AI-integrated browsing.** An AI assistant can read the exact layout tree, with every element's meaning and position, and point to, summarize or act on what the person actually sees.
- **Accessibility.** Screen readers and other tools get a precise, stable structure instead of reverse-engineering a rendered page.
- **Exact archives and lossless sharing.** A page saved today can be shown identically in fifty years, and a shared conversation or article keeps its exact form.
- **Testing by hash.** A renderer is correct if its output matches the reference hash, which is far simpler than today's cross-browser test suites.
- **Global efficiency.** Less computation per page across billions of devices means less energy, longer battery life and older devices staying useful.
- **Term counting and surveys.** The same structured text makes it cheap to count and index topics as people browse (see [Issue #17](https://github.com/RichardKCollins/richardcollins.org/issues/17)).

## A possible path

1. **Sketch the format.** Write a short specification of the layout primitives, text rules and document structure, with worked examples.
2. **Convert to today's HTML.** A small converter turns the new format into plain HTML and CSS restricted to well-behaved features, so pages work in every existing browser immediately.
3. **Build the reference renderer.** A compact program in C draws the format on the CPU to an image file or a Linux framebuffer, and produces a layout tree with exact coordinates.
4. **Publish a test suite.** Documents paired with expected layout trees and image hashes, so anyone can check a renderer.
5. **Convert existing pages.** A converter from a subset of today's HTML into the new format, starting with simple documents such as articles and shared AI conversations.
6. **Try it inside engines.** Experiment with native support in an open engine such as [Servo](https://servo.org), [Ladybird](https://ladybird.org) or Firefox, without depending on any one company.

## Open questions

- How small can the set of layout primitives be while still covering real pages?
- How should fonts be distributed and identified so every renderer has exactly the same ones?
- How should interactive content and scripts be allowed without breaking determinism?
- What viewport classes are needed, and how does a page declare them?
- How should the layout record be stored so it is compact, verifiable and useful to AIs?
- Who would review and maintain an open specification, and how is it kept from being captured by any one company?

## Related

- [Plans and hopes for richardcollins.org](https://github.com/RichardKCollins/richardcollins.org/blob/main/TODO.md)
- [Issue #17: Count my topics and terms as I browse](https://github.com/RichardKCollins/richardcollins.org/issues/17)

---

*Draft prepared on December 14, 2026 with AI assistance (Grok Bot), from a conversation with Richard Collins. Comments are welcome from collaborators.*
