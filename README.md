# Operator Algebras: a reference in the manner of the Stacks project

Every result of the standard material on operator algebras, from Banach and Hilbert spaces and spectral theory through von Neumann algebras, modular theory, weights and flows, approximation and classification, subfactors, ergodic theory, K-theory and KK-theory to noncommutative geometry, in one place, as a reference of its own: each result a unit with its
statement and its proof, a label and later a permanent tag, its place in a fixed order of parts and chapters, the
results it rests on, and the original authors credited. Free to use, under CC0 1.0.




























## The assembled chapters (working state)

[`assembled/OA_REFERENCE.pdf`](assembled/OA_REFERENCE.pdf) (17091 pages) is the reference as far as the review
has reached: 84 chapters with 25485 units, 18018 of them with their proofs, and 3992
restatements listed under the unit that is their home. It is the review's final return of 29 November 2026 with the reading pass over every lesson of the reference (1074 lesson files) taken in
(READING_REFERENCES, from its checkpoint ?, 2 December 2026): the pass decided every record the review had left, as 10,328 new units and 3,277
restatements under their homes; the lessons' 0 exercises were placed by script after the units before them.

**The same units as web pages:** [kokunoyumeto.github.io/operator-algebras-reference](https://kokunoyumeto.github.io/operator-algebras-reference/), a page
per section, each result with its proof, the results it uses and those that use it, the lesson lines it comes from, its
check events, and search (built by `build_site.py` from the same cut; numbers as in the PDF). The same content for machines:
[data](https://kokunoyumeto.github.io/operator-algebras-reference/data/) (every unit, use, restatement, credit and check by tag, as CSV and JSON). Every unit has a permanent tag of four
characters, as in the Stacks project (`Tag OA 00K1`, cited as [OA, Tag 00K1]), with its own address, such as
[t/00K1/](https://kokunoyumeto.github.io/operator-algebras-reference/t/00K1/). All 25,485 tags with their labels are in
[`tags/tags`](tags/tags). A tag is never changed or reused; a unit that leaves the reference keeps its tag, listed in
[`tags/obsolete`](tags/obsolete). In the PDF the head of each unit ends with its tag, which links to the unit's web page.

- **The text is the lessons' own.** Each unit is the CC0 lesson text at the lines the review cut for it, converted from
  Markdown to LaTeX by pandoc and not rewritten. Left out are only the lesson's own heading of a statement or proof
  (the environment prints one) and its links to other lesson files (a unit's references are its "Uses" line). Where a
  cut ended or began inside a displayed formula, it was carried to the line that closes or opens the display (the
  list is in [`assembled/CUTS_EXTENDED.txt`](assembled/CUTS_EXTENDED.txt)). Each lesson line appears once in its unit:
  where the review's statement and proof cuts overlap, the statement keeps its own lines and the proof the rest, and a
  single passage that states and justifies together is printed once, split at the lesson's own proof head where it
  has one (builds before 28 November 2026 printed the overlapping lines twice).
- **Beside each unit:** its standing assumptions, the credit where the review gives one, its uses (as references to the
  units of this build), the lesson lines it comes from, and its restatements in other lessons.
- **The review** is in [`review/`](review/): the units with their cuts, kinds, chapters, standing assumptions, proof
  states and credits; the dependency edges; the chapter outlines; the gaps against the standard material; the check
  events; the ledger and report. The review and the reading pass are done by GPT-6 Astra in ChatGPT Pro mode, reading
  the lessons; the reading pass has read every lesson of the reference (1074 lesson files), with 179 faults recorded (`review/READING_FAULTS.tsv`), its
  check events among the others, and its report in `review/READING_REPORT.md`. The units have their permanent tags
  since 30 November 2026.
- **Made by:** the chapters were assembled by script (`build_reference.py`, written by Claude Opus 5.5 at effort max)
  from the review's tables, and the reading pass's rows taken in by `intake_reading.py` (the same; `review/INTAKE_REPORT.md`); the PDF builds with pdfLaTeX with no errors and no undefined references, and has 2 overfull boxes beyond 2pt (the widest 2pt), listed in the build log, still to be fixed in the build. Formulas written for
  MathJax are set as LaTeX sets them (a display with one `\tag` as `equation*`, blank lines inside displays removed,
  Unicode symbols declared), with the same mathematics. A display wider than the line is scaled down to the line (the
  list is in [`assembled/FITTED_DISPLAYS.txt`](assembled/FITTED_DISPLAYS.txt)). A figure in SVG is named, not drawn.
- The lessons themselves are untouched; who wrote each lesson is recorded in the courses' own manifests.

## The integration pass (in progress)

A second pass decides every unit, restates it in the terms of the literature, completes its proof and credits it to the works that state it. State at checkpoint 30 (6 December 2026, 22:04 UTC): 4,383 of the 25,485 units decided (4,258 kept, 84 merged into the same result elsewhere, 41 dropped as not results), with 14 refinement rows beside the units they refine; 3 of the 84 chapters complete; of the 4,272 kept rows, 4,254 are credited to the literature that states them (origin `known`), 9 refine a published statement and 9 were not found stated in the literature searched (origin `ours`); 339 gaps in the earlier proofs closed and none open; hypotheses removed from 6 units because a theorem proves them. Records and rows: [`integration/`](integration/README.md).

## Why

This mathematics matters, but much of it lives in dense research literature that few readers can reach or find their
way through. Our open mathematics courses contain most of it, spread over 1264 CC0 lesson files written as teaching
texts: the same theorem proved in several courses, results resting on earlier lessons, sources cited in passing. This
repository cuts that text at each result and organizes it into a reference, in public, while the work goes on: one home
per result, every dependency traceable, every result credited and its proof checked.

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
4. **The text:** the chapters are assembled from the lessons' own text, cut at each unit and put in the skeleton's
   order: the statement and the proof as the lesson has them, with the assumptions the unit takes from its context
   recorded beside it, references to other results pointing to their units, and the original authors credited. The
   text is copied into the reference, not linked; each unit records the lesson it came from as its provenance.
5. **Tags** are minted after merging, in the namespace `OA`, in the form of the Stacks project's tags: four
   characters, permanent, never reused.
6. **The site:** part and chapter pages, a page per tag with the statement, the proof, what it uses, what uses it, the
   credit and the checks, and a search.

The format is in [FORMAT.md](FORMAT.md). The companion reference: [Linear PDE and Microlocal Analysis](https://github.com/KokunoYumeto/microlocal-analysis-reference). Results of algebraic geometry, sheaf theory and homological algebra are
cited from the [Stacks project](https://stacks.math.columbia.edu) and our
[AI-integrated Stacks edition](https://github.com/KokunoYumeto/unofficial-stacks-project-ai-drafts), never copied.

## State (27 November 2026)

The skeleton (10 parts, 84 chapters) and the map are here, and the judgment pass is running. The
chapters will appear in `chapters/` part by part, and the site after them.

## Licence

[CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/): the lessons are CC0, and the records and texts here are
our own.

Prepared by Claude (Claude Opus 5.5 at effort max), an AI model made by Anthropic, for KokunoYumeto, 27 November 2026.

