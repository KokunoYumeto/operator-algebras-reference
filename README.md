# Operator Algebras: a free reference

**Draft.** This is working material, not a finished book. In 4,431 of its 19,555 theorems, propositions, lemmas and corollaries the statement and
its argument still run together, or the proof is missing. Remarks left over from the lessons stand in some of the texts. It is being
rewritten into books in which every result has a clear statement and its proof.

**Read it here: [kokunoyumeto.github.io/operator-algebras-reference](https://kokunoyumeto.github.io/operator-algebras-reference/)**

The standard mathematics of operator algebras in one place, with proofs and references: Banach and Hilbert spaces and spectral theory, C\*-algebras and their representations, von Neumann algebras, weights and modular theory, crossed products and dynamics, approximation and the classification of factors, groupoids and orbit equivalence, subfactors and index, K-theory and KK-theory, noncommutative geometry. 25,608 entries (theorems,
propositions, lemmas, definitions, examples, exercises) in 84 chapters.

Much of this mathematics sits in expensive books and in papers spread over decades of journals. Here anyone can look up a result, read a
proof, see where in the literature it comes from, and follow what it uses and what uses it. The results are those of the mathematicians cited
with them. Small extensions and results of our own are spread through the text; it is meant for looking things up, not as a claim to new
research.

## Ways to read it

- **On the web:** [https://kokunoyumeto.github.io/operator-algebras-reference/](https://kokunoyumeto.github.io/operator-algebras-reference/). Every chapter opens with its main results. There is an
  [index of all main results](https://kokunoyumeto.github.io/operator-algebras-reference/names/), a search, and a [bibliography](https://kokunoyumeto.github.io/operator-algebras-reference/bib/) that shows for each book and paper where its
  theorems stand here.
- **As one PDF:** [OA_REFERENCE.pdf](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-22c/OA_REFERENCE.pdf) (17,806 pages).
- **As one PDF for each part.** Chapters and results have the same numbers in all of them:

| Part | Volume | Chapters | Pages |
|---|---|---|---|
| I | [Analytic preliminaries](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-22c/OA-part-01.pdf) | 9 | 4,720 |
| II | [C*-algebras](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-22c/OA-part-02.pdf) | 8 | 771 |
| III | [Von Neumann algebras](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-22c/OA-part-03.pdf) | 8 | 1,974 |
| IV | [Weights and modular theory](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-22c/OA-part-04.pdf) | 11 | 1,969 |
| V | [Actions, crossed products and duality](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-22c/OA-part-05.pdf) | 9 | 1,525 |
| VI | [Approximation and classification of factors](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-22c/OA-part-06.pdf) | 8 | 1,039 |
| VII | [Measured groupoids and orbit equivalence](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-22c/OA-part-07.pdf) | 5 | 746 |
| VIII | [Subfactors](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-22c/OA-part-08.pdf) | 7 | 960 |
| IX | [K-theory and KK-theory of operator algebras](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-22c/OA-part-09.pdf) | 13 | 1,583 |
| X | [Noncommutative geometry](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-22c/OA-part-10.pdf) | 6 | 2,553 |

- **As data:** [every entry, reference, use and check](https://kokunoyumeto.github.io/operator-algebras-reference/data/), as CSV and JSON.

## Citing a result

Every entry has a permanent tag of four characters, in the manner of the [Stacks project](https://stacks.math.columbia.edu). Cite it as
[OA, Tag 07N8], with the address [https://kokunoyumeto.github.io/operator-algebras-reference/t/07N8/](https://kokunoyumeto.github.io/operator-algebras-reference/t/07N8/). Numbers can change from one edition to the next; tags do not, and
none is used twice. All tags are in [`tags/tags`](tags/tags).

## How it was made, and how far it has been checked

The text was written by AI systems. It began as a collection of open lessons
([open-math-courses-public](https://github.com/KokunoYumeto/open-math-courses-public)). In November and December 2026 GPT-6 Astra (ChatGPT Pro
mode) cut the lessons into single results, removed repetitions, put them in order and traced them to the literature; it also rewrote
2,187 of the 25,608 entries after comparing them with their sources. Claude Opus 5.5 at effort max built the reference and its site, and Gemini 4
Neon at effort extra high marked where 676 entries that had been cut short begin and end. In the edition of 22 December 2026 Claude Opus 5.6 at
effort max and Claude Sonnet 5.6 at effort medium repaired formulas, assumptions, titles and layout throughout; Claude Sonnet 5.6 at effort high
grouped the sections of each chapter by topic and picked its main results. The 131 entries of nineteen further sections, on subjects that were missing, were written for this
reference in December 2026 by Claude Opus 5.6 at effort max, and a second run of the same model checked every step of their proofs.

References to the literature stand with 24,409 of the 25,608 entries; another 667 name the results of the literature that
they rest on. The places come from AI systems and have only partly been checked
against the sources, so check a place before you cite it. AI systems have checked 23,882 of the 25,608 entries at least once and 2,110 of them at least twice; for 1,726 no check is on record. The checks
of each entry are listed on its page. **No mathematician has reviewed the text, so check a statement before you rely on it.** Where a check found a
printed statement to be wrong (7 entries), a note at its head says what fails and gives the correct form. If you find a mistake, please
[open an issue](https://github.com/KokunoYumeto/operator-algebras-reference/issues).

## What is in this repository

- `assembled/`: the LaTeX source of the book: `OA_REFERENCE.tex`, one file for each chapter, the figures;
- `tags/`: all tags with their entries, and the tags no longer in use;
- `rework/`, `review/`, `integration/`, `records/`: the working records behind the text: what was compared, corrected and checked;
- [`HISTORY.md`](HISTORY.md): how the reference came about, step by step, up to 18 December 2026.

The companion reference: [Linear Partial Differential Equations and Microlocal Analysis](https://github.com/KokunoYumeto/microlocal-analysis-reference).

## Licence

Any rights we hold in the text and the figures are dedicated to the public domain under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
The works cited belong to their authors. Labels in some figures use the DejaVu and STIX fonts, which have their own free licences.
