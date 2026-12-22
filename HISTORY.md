# How this reference came about

The description of the repository as it stood on 18 December 2026, kept as a record. The current one is in [README.md](README.md).

---

## Operator algebras: an integrated reference

**Read it here: [kokunoyumeto.github.io/operator-algebras-reference](https://kokunoyumeto.github.io/operator-algebras-reference/)**

The standard mathematics of operator algebras, in one place: Banach and Hilbert spaces and spectral theory, C\*-algebras and their
representations, von Neumann algebras, modular theory and weights, crossed products and dynamics, approximation and the classification
of factors, subfactors and index, K-theory and KK-theory, noncommutative geometry. 25,485 units: 19,447 theorems, propositions, lemmas
and corollaries, with statements, definitions, constructions, examples, exercises and remarks; 18,909 of the units are printed with a
proof. Each unit comes with the results it uses and the results that use it, the checks it has had, and credits to published work where
the review or the rework has made them. Free to use, under CC0 1.0.

- **On the web:** a page for every section of the 84 chapters. Every result has a permanent tag and its own address, in the manner of
  the Stacks project: [OA, Tag 07N8] lives at [t/07N8](https://kokunoyumeto.github.io/operator-algebras-reference/t/07N8/). Hovering a
  reference shows the statement it points to; the search covers the whole text.
- **As a PDF:** [`OA_REFERENCE.pdf`](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-18b/OA_REFERENCE.pdf), 18,261 pages (125 MB), with the same mathematics as the web pages. Since 18 December 2026 (release `pdf-2026-12-18b`) the PDF prints each unit's sources as citations right after its statement, with a bibliography at the end of each chapter, made by script from the sources the rework read and the credits the review gives; the notes on how each unit was made and checked are no longer printed in the PDF but are on each unit's web page and, word for word, in `OA_PROVENANCE.zip` in the release (the PDF of `pdf-2026-12-18` keeps them). It is attached to the release [`pdf-2026-12-18b`](https://github.com/KokunoYumeto/operator-algebras-reference/releases/tag/pdf-2026-12-18b), because GitHub's API, by which this repository is now updated, does not take a file of that size in a commit; [`assembled/OA_REFERENCE.pdf`](assembled/OA_REFERENCE.pdf) is still the PDF of 2 December 2026, without the rework.
- **The newest reworked units (14 December 2026, 03:57 UTC):** 2,391 units, with their checks and registers, in the release [units-2026-12-14T0357Z](https://github.com/KokunoYumeto/operator-algebras-reference/releases/tag/units-2026-12-14T0357Z); see [`units/`](units/README.md).
  The site and the PDF have the 2,187 units reworked by 13 December 2026; the 204 reworked since then are in this release only, not yet
  on the site or in the PDF.
- **The text:** the lessons' own text of 2 December 2026, except the 2,187 units that the rework described below had reworked against
  their sources and checked by 13 December 2026; each unit's web page says which it is.
- **Statements a check found false:** the 7 units whose printed text a check found false open with a note, "Not correct as
  printed", that says who made the check and when, what fails with its counterexample, and the correct form; the notes are also in
  [`rework/NOT_CORRECT_AS_PRINTED.tsv`](rework/NOT_CORRECT_AS_PRINTED.tsv).
- **Proofs and statements completed:** 654 printed proofs and 189 printed statements stopped in the middle of a sentence; since
  17 December 2026 they end it, with the lesson's own lines. In 220 of the proofs and in the statements the review's cut had
  ended a line or more before the display or line that finishes the sentence; in the other 434 proofs the sentence went on
  into the unit's own statement, printed above the proof, and the lines that close it are now repeated in the proof
  ([`assembled/PROOFS_COMPLETED.tsv`](assembled/PROOFS_COMPLETED.tsv),
  [`assembled/STATEMENTS_COMPLETED.tsv`](assembled/STATEMENTS_COMPLETED.tsv)). Since 18 December 2026, 676 more units whose
  statement or proof stopped in the middle of a sentence, most of them statements whose sentence went on into the unit's proof,
  are cut anew: each statement and proof begins and ends where the lesson's own sentence does. Where to cut was marked by
  Gemini 4 Neon (Google) at extra high effort, as a line of the lesson and the words there; our script cut the text at those
  words, so every word is the lesson's. In 468 of these units the claim and its justification are one passage of the lesson,
  printed together as the statement, with no separate proof ([`assembled/BOUNDARIES.tsv`](assembled/BOUNDARIES.tsv): every
  cut, with Gemini's reason; [`assembled/UNITS_RECUT.tsv`](assembled/UNITS_RECUT.tsv): every unit). 41 units are printed as
  before and listed there with the reason: Gemini left them undecided, or a new cut failed one of our checks (the build's
  functions must give back the unit's present LaTeX exactly, and the new cut must keep the words of the unit's title about as
  well as the present one); they are to be completed in a later version.
- **As data:** [every unit, use, credit and check](https://kokunoyumeto.github.io/operator-algebras-reference/data/), as CSV and JSON.

## Why it exists

Much of this mathematics is hard to get at. It sits in expensive books (Takesaki's three volumes are the standard ones) and in papers
spread over decades of journals, many of them behind paywalls, and few free references give the results with complete proofs. We wanted a
place where anyone can look up a result, read a complete proof, see exactly where in the literature it comes from, and follow what it
depends on and what depends on it. Where the review or the rework has placed a result in the literature, it is credited to the
mathematicians whose work it is; the rework gives the place where they state or prove it, for every unit it reaches, and marks what the
reference adds of its own.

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

The pass's records as they stood at its checkpoint 30 (6 December 2026, 22:04 UTC; 4,383 units decided), with its rows and its checks, are in [`integration/`](integration/); the records of its final return (7 December 2026, 23:15 UTC), from which the counts above come, are not in this repository. Its text is not printed here: it had written the
mathematics of 15,077 statements and 6,883 proofs as plain text with Unicode symbols, which cannot be typeset, so the site went back to
the lessons' text of 2 December 2026, and the rework below takes the pass's findings in one unit at a time, each checked against its
source. Claude Opus 5.5 (Anthropic) at effort max assembled the site, the tags and the records.

## The rework (since 8 December 2026)

A rework run (GPT-6 Astra (OpenAI), ChatGPT Pro mode; run SER_OPERATOR_ALGEBRAS) takes the 25,485 units one at a time, in the reading
order. For each it compares the lessons' text and the integration pass's text with the human source the unit is credited to, read at
its locator; establishes the correct statement and proof; and writes both in full, in LaTeX, to the standard of the Stacks project. A
unit counts as done only when its row is complete and a separate worker of the run, who did not write it, has checked the statement
against the source and against the proof, the proof step by step, and the LaTeX.

At its checkpoint of 13 December 2026 (run SER_OPERATOR_ALGEBRAS_C6, checkpoint 08) 2,187 units were done, and all of them are
printed on the site and in the PDF with the rework's statement, proof, sources and checks: 649 correct as the lessons had them,
1,383 with the integration pass's change kept, 155 corrected; 44 of them are presented with another unit that states the same, and 8
are not kept as separate results. Their strongest separate check is an independent re-proof for 226 of them and a targeted proof
check for 1,961. In one of them the run's LaTeX had a literal `&` outside an alignment, set as `\&` with the same words (1 place,
listed in [`rework/LATEX_FIXES.tsv`](rework/LATEX_FIXES.tsv)). Where a unit's text gives the address of the copy the run read and
that copy is a book put online by someone other than its author or publisher, the address is not printed (3 addresses in 3 units);
the citation stays. The other 23,298 units show the lessons' text of 2 December 2026, unchanged. Checks of the review
(27 November to 2 December 2026) found the printed text of 7 units false, among them two units that print the same text under the
review's corrected title; these 7 units open with a note that says so, naming who made the check, with the counterexample and the
correct form. No unit has been reviewed by a
human expert. The reworked units and their checks are in [`rework/`](rework/) and on the site ([the
list](https://kokunoyumeto.github.io/operator-algebras-reference/rework/index.html)); both are brought up to date as the rework goes
on.

## What comes next

A series of volumes written from this reference, each result placed in the human literature first and its open sources linked, for
[Hexagon](https://hexagonmath.org).

## The PDF and the data, in detail

[`OA_REFERENCE.pdf`](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-18b/OA_REFERENCE.pdf) (18,261 pages, in the release [`pdf-2026-12-18b`](https://github.com/KokunoYumeto/operator-algebras-reference/releases/tag/pdf-2026-12-18b), where each unit's notes are replaced by citations and a bibliography per chapter) is the reference as far as the review
has reached, with the 2,187 units reworked by 13 December 2026 set in the rework's text (since 11 December 2026; brought up to date on 13 December 2026; since 17 December 2026 the 7 units whose printed text a check found false say so at their head): 84 chapters with
25485 units, 18,909 of them with their proofs, and 3992
restatements listed under the unit that is their home. It is the review's final return of 29 November 2026 with the reading pass over every lesson of the reference (1074 lesson files) taken in
(READING_REFERENCES, its final return of 2 December 2026, 16:01 UTC): the pass decided every record the review had left, as 10,328 new units and 3,277
restatements under their homes; none of the lessons' exercises was left for the script to place.

**The same units as web pages:** [kokunoyumeto.github.io/operator-algebras-reference](https://kokunoyumeto.github.io/operator-algebras-reference/), a page
per section, each unit with its proof where it has one, the results it uses and those that use it, the lesson lines it comes from,
its check events, and search (built by `build_site.py` from the same cut; numbers as in the PDF). The same content for machines:
[data](https://kokunoyumeto.github.io/operator-algebras-reference/data/) (every unit, use, restatement, credit and check by tag, as CSV and JSON). Every unit has a permanent tag of four
characters, as in the Stacks project (`Tag OA 00K1`, cited as [OA, Tag 00K1]), with its own address, such as
[t/00K1/](https://kokunoyumeto.github.io/operator-algebras-reference/t/00K1/). All 25,485 tags with their labels are in
[`tags/tags`](tags/tags). A tag is never changed or reused; a unit that leaves the reference keeps its tag, listed in
[`tags/obsolete`](tags/obsolete). In the PDF the head of each unit ends with its tag, which links to the unit's web page.

- **The reworked units** (2,187 by 13 December 2026) are printed in the rework's text: its title, statement and proof in its own
  LaTeX, as the run wrote them, with a note of who reworked and checked the unit, the outcome, its place in the series and the
  sources read with their locators. Their records are in [`rework/`](rework/).
- **The text of the other units is the lessons' own.** Each unit is the CC0 lesson text at the lines the review cut for it, converted from
  Markdown to LaTeX by pandoc and not rewritten. Left out are only the lesson's own heading of a statement or proof
  (the environment prints one) and its links to other lesson files (a unit's references are its "Uses" line). Where a
  cut ended or began inside a displayed formula, it was carried to the line that closes or opens the display (the
  list is in [`assembled/CUTS_EXTENDED.txt`](assembled/CUTS_EXTENDED.txt)). Where the cut of a proof or a statement stopped a line or more before the display or line that
  finishes its sentence, it is carried on to the end of that sentence and no further (since 17 December 2026: 220 proofs and 189
  statements); where a proof's last sentence goes on into the unit's own statement, printed above the proof, the lines that
  close it are repeated in the proof (434 proofs). Both are listed in [`assembled/PROOFS_COMPLETED.tsv`](assembled/PROOFS_COMPLETED.tsv)
  and [`assembled/STATEMENTS_COMPLETED.tsv`](assembled/STATEMENTS_COMPLETED.tsv). Since 18 December 2026 the units printed from the lessons whose
  statement or proof still stopped in the middle of a sentence are cut at the lesson's own sentence boundaries (676 units; 41 are
  printed as before and listed in [`assembled/UNITS_RECUT.tsv`](assembled/UNITS_RECUT.tsv)). Apart from those repeated lines, each lesson line appears once in its unit:
  where the review's statement and proof cuts overlap, the statement keeps its own lines and the proof the rest, and a
  single passage that states and justifies together is printed once, split at the lesson's own proof head where it
  has one (builds before 28 November 2026 printed the overlapping lines twice).
- **Beside each unit:** its standing assumptions and, in the PDF since 18 December 2026, its sources as citations; on its web page also
  the credit where the review gives one, its uses (as references to the units of this build), the lesson lines it comes from, and its
  restatements in other lessons.
- **The review** is in [`review/`](review/): the units with their cuts, kinds, chapters, standing assumptions, proof
  states and credits; the dependency edges; the chapter outlines; the gaps against the standard material; the check
  events; the ledger and report. The review and the reading pass are done by GPT-6 Astra in ChatGPT Pro mode, reading
  the lessons; the reading pass has read every lesson of the reference (1074 lesson files), with 179 faults recorded (`review/READING_FAULTS.tsv`), its
  check events among the others, and its report in `review/READING_REPORT.md`. The units have their permanent tags
  since 30 November 2026.
- **Made by:** the chapters were assembled by script (`build_reference.py`, written by Claude Opus 5.5 at effort max)
  from the review's tables, and the reading pass's rows taken in by `intake_reading.py` (the same; `review/INTAKE_REPORT.md`); the
  reworked units were set into the chapters by `rework_pdf.py` (the same, 11 December 2026, and again on 13 and 17 December 2026), which declares the characters their
  text brings (Vietnamese letters in the T5 encoding, Cyrillic runs in T2A). The PDF builds with pdfLaTeX with no errors and no undefined references, and has 2 overfull boxes beyond 2pt (the widest 2.03pt), listed in the build log. Formulas written for
  MathJax are set as LaTeX sets them (a display with one `\tag` as `equation*`, blank lines inside displays removed,
  Unicode symbols declared), with the same mathematics. A display wider than the line is scaled down to the line (the
  list is in [`assembled/FITTED_DISPLAYS.txt`](assembled/FITTED_DISPLAYS.txt)). The lessons' figures are drawn from their files in the public lessons repository ([open-math-courses-public](https://github.com/KokunoYumeto/open-math-courses-public), commit `46b3d847`): 113 figures from 104 files, in [`assembled/figures/`](assembled/figures/), 55 of them PNG as they are and 49 SVG printed to PDF by headless Chrome; the web pages show the same files.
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
   recorded beside it, references to other results pointing to their units, and the original authors credited where the
   review names them. The text is copied into the reference, not linked; each unit records the lesson it came from as its provenance.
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

Prepared by Claude (Claude Opus 5.5 at effort max), an AI model made by Anthropic, for KokunoYumeto, 27 November 2026; brought up to date with the rework on 11 and 13 December 2026, and with the notes on the statements a check found false and the completed proofs and statements on 17 December 2026, and with the units cut anew at the lessons' sentence The citations in the PDF of 18 December 2026 (release pdf-2026-12-18b) were made by script from the review's records, by Claude (Claude Opus 5.5 at effort max).
boundaries on 18 December 2026.
