# Operator Algebras: a reference in the manner of the Stacks project

Every result of the standard material on operator algebras, from Banach and Hilbert spaces and spectral theory through von Neumann algebras, modular theory, weights and flows, approximation and classification, subfactors, ergodic theory, K-theory and KK-theory to noncommutative geometry, in one place, as a reference with its own complete text: each result
a unit with its statement and its complete proof written out in full, a label and later a permanent tag, its place in a
fixed order of parts and chapters, the results it rests on, and the original authors credited. A reader needs nothing
else to read it. Free to use, under CC0 1.0.

## Why

This mathematics matters, but much of it lives in dense research literature that few readers can reach or find their
way through. Our open mathematics courses contain most of it, spread over 1264 CC0 lesson files written as teaching
texts: the same theorem proved in several courses, results resting on earlier lessons, sources cited in passing. This
repository builds from that material a reference of its own, in public, while the work goes on: one home per result,
every result stated and proved so that it stands on its own, every dependency traceable, every result credited and its
proof checked.

## How it is built

1. **Source material:** the CC0 lessons as published in [open-math-courses-public](https://github.com/KokunoYumeto/open-math-courses-public)
   (commit `471edfef5`).
2. **The map** (19 November 2026, by script): where each of 20,494 statements sits in the source material and what it
   cites (57,246 citations), in [records/](records/). It is the working map the reference is built from, not the
   reference.
3. **The judgment pass** (running): every result placed in the [parts and chapters](PARTS.md); the same result proved in
   several lessons merged into one home; the dependencies read from the proofs, the implicit ones included; the
   assumptions each statement takes from its context; the proof state; the original authors; chapter outlines; the
   standard results still missing; then every proof checked. AI runs do this and record it unit by unit.
4. **The text:** from that, every unit is written out in full in the reference's own chapter files (LaTeX, in the
   Stacks project's conventions): the statement with all its assumptions, the complete proof, references to other units
   by label, results from outside the reference cited, the original authors credited. Each unit records the lesson it
   came from as its provenance, and nothing in the text depends on it.
5. **Tags** are minted after merging, in the namespace `OA`, in the form of the Stacks project's tags: four
   characters, permanent, never reused.
6. **The site:** part and chapter pages, a page per tag with the statement, the proof, what it uses, what uses it, the
   credit and the checks, and a search.

The format is in [FORMAT.md](FORMAT.md). The companion reference: [Linear PDE and Microlocal Analysis](https://github.com/KokunoYumeto/microlocal-analysis-reference). Results of algebraic geometry, sheaf theory and homological algebra are
cited from the [Stacks project](https://stacks.math.columbia.edu) and our
[AI-integrated Stacks edition](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts), never copied.

## State (27 November 2026)

The skeleton (10 parts, 84 chapters) and the map are here, and the judgment pass is running. The
chapters will appear in `chapters/` part by part, written out in full, and the site after them.

## Licence

[CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/): the lessons are CC0, and the records and texts here are
our own.

Prepared by Claude (Claude Opus 5.5 at effort max), an AI model made by Anthropic, for KokunoYumeto, 27 November 2026.
