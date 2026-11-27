# Operator Algebras: a reference in the manner of the Stacks project

Every result of the standard material on operator algebras, from Banach and Hilbert spaces and spectral theory through von Neumann algebras, modular theory, weights and flows, approximation and classification, subfactors, ergodic theory, K-theory and KK-theory to noncommutative geometry, in one place: each a unit with its statement and complete proof, a
label and later a permanent tag, its place in a fixed order of parts and chapters, the results it rests on, and the
original authors credited. Free to use, under CC0 1.0.

## Why

This mathematics matters, but much of it lives in dense research literature that few readers can reach or find their
way through. Our open mathematics courses already cover it, in 1264 lesson files under CC0. What they lack is the form
a reference needs: one home per result, every dependency traceable, every result credited and its proof checked. This
repository turns the lessons into that reference, in public, while the work goes on.

## How it is built

1. **The lessons** are the text: the CC0 lessons as published in
   [open-math-courses-public](https://github.com/KokunoYumeto/open-math-courses-public) (commit `471edfef5`).
2. **The sweep** (19 November 2026, by script): 20,494 statement records with their places in those lessons,
   57,246 dependency edges read from explicit citations, and the literature the lessons cite, in [records/](records/).
3. **The judgment pass** (prepared): every result placed in the [parts and chapters](PARTS.md) and cut as a unit; the
   same result proved in several lessons merged into one home; the implicit dependencies read from the proofs; the
   proof state; credit to the original authors; chapter outlines; the standard results still missing; then every proof
   checked. AI runs do this and record it unit by unit; their tables are added here as they come in.
4. **Tags** are minted last, after merging, in the namespace `OA`, in the form of the Stacks project's tags: four
   characters, permanent, never reused.
5. **The reference**: chapters assembled from the units, and a page per tag with the statement, the proof, what it
   uses, what uses it, the credit and the checks.

The format is in [FORMAT.md](FORMAT.md). The companion reference: [Linear PDE and Microlocal Analysis](https://github.com/KokunoYumeto/microlocal-analysis-reference). Results of algebraic geometry, sheaf theory and homological algebra are
cited from the [Stacks project](https://stacks.math.columbia.edu) and our
[AI-integrated Stacks edition](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts), never copied.

## State (27 November 2026)

The plan, the skeleton (10 parts, 84 chapters) and the sweep records are here. No unit is final yet:
the records say where each statement is and what it cites, and the judgment pass will place, merge, credit and check
them.

## Licence

[CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/): the lessons are CC0, and the records and texts here are
our own.

Prepared by Claude (Claude Opus 5.5 at effort max), an AI model made by Anthropic, for KokunoYumeto, 27 November 2026.
