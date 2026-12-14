---
title: "All Human Languages"
date: "2026-12-14T12:00:00Z"
author: "Richard Collins"
handle: "@RichardKCollin2"
tags: ["topic", "internet-foundation", "languages", "sounds"]
---

> **Topic page. A plan and a hope, not a commitment.** This page gathers The Internet Foundation's work on all human languages and their sounds, and links to the open project where the data and programs are being built.

## Purpose

There are about 8.3 billion people and roughly 6 billion Internet users, and most of them cannot read most of the world's scripts. A page of Bangla, Chinese, Arabic or Devanagari is closed to anyone who did not learn that script, even when the spoken words are simple.

The goal of **All Human Languages** and **Sounds of All Human Languages** is to open every language to every person, starting with sound:

1. **Convert each script to its own sounds.** Each language's writing is converted to the closest encoding of how that language is actually spoken: not translated into English, but rendered as the sounds of the original language.
2. **A small universal set of sound symbols.** Move toward a core set of sound symbols that anyone, child or adult, can learn quickly, with equivalent sound reminders shown in the scripts of all languages.
3. **Listen, transcribe and speak.** Give people ways to practice hearing, writing down and producing the sounds of all human languages, beginning with a core small enough to learn quickly.
4. **Lossless and open.** Keep every layer side by side (the original script, an exact letter transliteration, the pronunciation and the universal symbols), so nothing is lost and anyone can check or improve the conversion. All data and code are open.

## The layers, with a Bangla example

The first case is Bangla, spoken by about 175 million people in Bangladesh, and more in India and around the world. The sample is the opening of the Bangla Wikipedia article on China:

> চীন (চীনা: 中国 ঝোংগুও), সাংবিধানিক নাম গণপ্রজাতন্ত্রী চীন বা সংক্ষেপে গণচীন, পূর্ব এশিয়ার একটি রাষ্ট্র। ১৪২ কোটি[১২] জনসংখ্যার দেশটি ভারতের পরে বিশ্বের দ্বিতীয় বৃহৎ জনবহুল রাষ্ট্র।

| Layer | Example | What it keeps |
|---|---|---|
| Original script | সাংবিধানিক নাম … ১৪২ কোটি | Everything, for readers of Bangla |
| Exact letters (ICU transliteration) | sāmbidhānika nāma … 142 kōṭi | Every letter, reversible, but not how it sounds |
| Pronunciation (espeak-ng, IPA) | ʃˈaŋbidʰˌanik nˈam … ˈækʃˈo bˈiallˈiʃ kˈoʈi | How it is spoken, including numbers read as Bangla words |
| Google romanization | sangbidhanik naam … 14dui koti | Approximate sound, with errors such as "14dui" for ১৪২ |
| Universal core symbols | *to be designed* | Sounds anyone can learn to read and say |

Listen to the open-source espeak-ng synthesizer reading the first four sentences in Bangla: [bn-china-espeak-ng.wav](/assets/audio/bn-china-espeak-ng.wav). Free tools already get most of the way, and their mistakes (a silent letter pronounced, a vowel dropped, Chinese characters read in English) show exactly where careful data and human review are needed.

## Open project

The data, programs and archives are being built openly on GitHub:

- **Repository:** [github.com/RichardKCollins/all-human-languages](https://github.com/RichardKCollins/all-human-languages)
- **Plans:** see the repository's Issues, starting with the Bangla pilot.

The approach is to use AI to understand each problem, then automate the routine work as ordinary, efficient programs that log uncertain cases and ask a human, rather than spending AI effort on every word.

## Articles

Conversations with Google, OpenAI and other AIs, published on X and copied here:

- [Ngram Frequencies Words Sounds Breathing](/articles/ngram-frequencies-words-sounds-breathing-ai-answers-and-imag/) (Feb 22, 2026). Whether word and sound frequencies relate to how hard sounds are to form and breathe, across all human languages.
- [All human languages, global open tokens, Internet Foundation](/articles/all-human-languages-global-open-tokens-internet-foundation/) (May 12, 2026). All human languages and the idea of global open tokens.
- [Language, access, and the digital divide](/articles/language-access-and-the-digital-divide/) (Jun 16, 2026). Hangul as a writing system anyone could learn quickly, moving from sound to writing and back.
- [Serving all human languages on the Internet and in human society](/articles/serving-all-human-languages-on-the-internet-and-in-human-soc/) (Jun 21, 2026). Showing a speaker's face, lips and expression to enrich and preserve spoken language.
- [Sounds of All Human Languages](/articles/sounds-of-all-human-languages/) (Jun 28, 2026). Timing and ranges of speech sounds, starting from consonant durations.
- [Tower of Babel: Trade, Power, Language, Social Dynamics](/articles/tower-of-babel-trade-power-language-social-dynamics/) (Jul 22, 2026). The social and historical dynamics behind language division.
- [Internet Foundation: Global Open Indexing of All Knowledge](/articles/internet-foundation-global-open-indexing-of-all-knowledge/) (Aug 6, 2026). Open indexing of all knowledge, the wider setting for open language data.
- [Sounds of All Languages, Issues Translating to All Languages](/articles/sounds-of-all-languages-issues-translating-to-all-languages/) (Sep 9, 2026). Open standards for translation and the gaps in ancient and modern vocabularies.
- [Speech Patterns and Computable Culture](/articles/speech-patterns-and-computable-culture-tools-for-working-wit/) (Oct 1, 2026). Patterns of tempo, emphasis and prosody in speech on the Internet, human and AI.

## Hopes for this page

Topic pages like this one are meant to summarize and link everything on a subject. A later hope is an AI chat box here, so visitors can ask questions or make suggestions, filtered and with its costs tracked.

---

*Prepared on December 14, 2026 with AI assistance (Grok Bot), from a conversation with Richard Collins.*
