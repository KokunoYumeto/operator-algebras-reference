<!-- This README is written by hand since 7 December 2026; make_public_ref.py --update leaves it alone. -->
# Operator algebras: an integrated reference

**Read it here: [kokunoyumeto.github.io/operator-algebras-reference](https://kokunoyumeto.github.io/operator-algebras-reference/)**

The standard mathematics of operator algebras, in one place: Banach and Hilbert spaces and spectral theory, C\*-algebras and their
representations, von Neumann algebras, modular theory and weights, crossed products and dynamics, approximation and the classification
of factors, subfactors and index, K-theory and KK-theory, noncommutative geometry. 25,485 results, each with its statement and its proof,
the results it uses and the results that use it, the published work it comes from at the exact place, and the checks it has had. Free to
use, under CC0 1.0.

- **On the web:** a page for every section of the 84 chapters. Every result has a permanent tag and its own address, in the manner of
  the Stacks project: [OA, Tag 07N8] lives at [t/07N8](https://kokunoyumeto.github.io/operator-algebras-reference/t/07N8/). Hovering a
  reference shows the statement it points to; the search covers the whole text.
- **As a PDF:** [`assembled/OA_REFERENCE.pdf`](assembled/OA_REFERENCE.pdf), 17,091 pages. It is the state of 2 December 2026, in the
  lessons' own text; the web pages carry the integrated text described below, and an updated PDF will follow.
- **As data:** [every unit, use, credit and check](https://kokunoyumeto.github.io/operator-algebras-reference/data/), as CSV and JSON.

## Why it exists

Much of this mathematics is hard to get at. It sits in expensive books (Takesaki's three volumes are the standard ones) and in papers
spread over decades of journals, many of them behind paywalls, and few free references give the results with complete proofs. We wanted a
place where anyone can look up a result, read a complete proof, see exactly where in the literature it comes from, and follow what it
depends on and what depends on it. Every result is credited to the mathematicians whose work it is, at the place where they state or
prove it; what the reference adds of its own is marked as such.

## What it is made of, and who made it

The reference is AI-produced. Its text began as our open mathematics courses (CC0 lessons, in
[open-math-courses-public](https://github.com/KokunoYumeto/open-math-courses-public)), cut into one unit per result and organized in the
format of the Stacks project. An integration pass (GPT-6 Astra (OpenAI), ChatGPT Pro mode, 4 to 7 December 2026) then decided every one
of the 25,485 units against the literature:

- 24,440 kept, 923 merged into a result that states the same, 122 set aside as not results;
- 23,003 of the retained results credited to published work at their exact locators, 774 recorded as refinements of a published
  statement, and 711 for which its search found no equivalent statement in the human literature, which are marked as ours;
- 48 corrected statements, kept beside the units they correct, and 388 gaps closed in the earlier proofs;
- a reading of Kirchberg's monograph on the classification of purely infinite C\*-algebras, published in 2025 after his death, with
  1,808 of its passages placed in the reference.

Corrections of printed statements in the literature, each with its counterexample and with what does hold, are on the site with the
units they concern ([what is new, unit by unit](https://kokunoyumeto.github.io/operator-algebras-reference/integration/index.html)).
Claude Opus 5.5 (Anthropic) at effort max assembled the site, the tags and the records.

## What comes next

A series of volumes written from this reference, each result placed in the human literature first and its open sources linked, for
[Hexagon](https://hexagonmath.org).

## The PDF and the data, in detail (state of 2 December 2026)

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

## Licence

[CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/): the lessons are CC0, and the records and texts here are
our own.

Prepared by Claude (Claude Opus 5.5 at effort max), an AI model made by Anthropic, for KokunoYumeto, 27 November 2026.
