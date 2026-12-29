# Operator Algebras: a free reference

**Read it here: [kokunoyumeto.github.io/operator-algebras-reference](https://kokunoyumeto.github.io/operator-algebras-reference/)**

**Four finished books (PDF): [*Von Neumann Algebras*](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-29b/VON_NEUMANN_ALGEBRAS.pdf), 255 pages, [*Modular Theory and Noncommutative Integration*](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-29b/MODULAR_THEORY.pdf), 506 pages (both in the second edition of December 2026), [*Crossed Products and Factors of Type III*](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-29b/CROSSED_PRODUCTS.pdf), 272 pages (28 December 2026), and [*Hyperfinite Factors*](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-29b/HYPERFINITE_FACTORS.pdf), 300 pages (29 December 2026)**

## What this is

The standard mathematics of operator algebras in one place, with proofs and references: Banach and Hilbert spaces and spectral theory, C\*-algebras and their representations, von Neumann algebras, weights and modular theory, crossed products and dynamics, approximation and the classification of factors, groupoids and orbit equivalence, subfactors and index, K-theory and KK-theory, noncommutative geometry. 19,222 entries (theorems,
propositions, lemmas, definitions, examples, exercises) in 85 chapters. Every result has a permanent name and a page of its own. There one can read the proof, see where in the
literature the result comes from, and follow what it uses and what uses it. The results are those of the mathematicians cited with them.

## Why it exists

The key results of operator algebras are spread over many books and over papers from many decades. Here they stand in one place, extended a little, and each of them is easy to
find, to read and to cite. That is the main idea. The text

- gives exact statements with their proofs, which stay where they are and can be cited;
- says who found the results and where they are published, as far as we know it;
- keeps different proofs of a theorem if they show different things, because not only the theorems should stay known, but also the ideas around them;
- can be read, copied and changed by everyone.

It has a second use. To write such a text, an AI system goes through a large body of work and sees all of it together. This brings out things that are easy to miss in single papers: gaps and
misprints, shorter proofs, and results that belong together. What has come out of it so far is [below](#results-of-our-own-and-corrections).

## What is finished, and what is a draft

- **Finished: the book *Von Neumann Algebras*.** The general theory, from the operator topologies to tensor products, derivations and
  automorphisms: 274 definitions, theorems and examples in 43 sections. Every result stands once, with a full proof, and many of the main
  theorems have a second or a third one. [PDF](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-29b/VON_NEUMANN_ALGEBRAS.pdf), [LaTeX](book/).
- **Finished: the book *Modular Theory and Noncommutative Integration*.** The theorem of Tomita and Takesaki with its different proofs, weights, Connes
  cocycles, standard forms, conditional expectations and operator valued weights, integration without a trace, and KMS states: 473 definitions, theorems
  and examples in 58 sections. [PDF](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-29b/MODULAR_THEORY.pdf), [LaTeX](book/).
- **Finished: the book *Crossed Products and Factors of Type III*.** Actions of locally compact groups on von Neumann algebras, crossed products and duality, the
  algebras between an algebra and its crossed product, the spectra of Arveson and Connes, the core and the flow of weights, the decompositions of the algebras of type III, dominant
  weights and the distance between normal states: 268 definitions, theorems and examples in 29 sections. [PDF](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-29b/CROSSED_PRODUCTS.pdf), [LaTeX](book/).
- **Finished: the book *Hyperfinite Factors*.** The classification of the injective factors, the theorem on the bicentralizer, central sequences and full factors, the
  actions of amenable groups on injective factors, minimal actions of compact groups, Kadison's question on maximal abelian subalgebras of subfactors, and entropy:
  256 definitions, theorems and examples in 28 sections. [PDF](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-29b/HYPERFINITE_FACTORS.pdf), [LaTeX](book/).
- **Finished: 54 more sections** with 256 entries, on subjects that were missing before: free probability and the free group factors, property (T)
  and the Haagerup property, the Kadison-Singer problem, operator systems and boundary representations, C\*-algebras of type I and the Plancherel theorem,
  and others.
- **Draft: the rest**, 17,695 entries. The mathematics is there, with proofs and references, but many results are proved in more than one place, and the
  order is not yet that of a book. The draft is being rewritten book by book.

On the website the finished sections are marked. Each of their statements has a page of its own, with its proofs, its references, what it uses and what uses
it, and formal proofs in Lean where we know them.

## Results of our own, and corrections to the literature

The two are kept apart.

- **Results.** Three papers came out of the second book. *Normal bimodule maps on dense subalgebras extend to operator valued weights, but not always with the same finite part* ([hexagon:2612.06641](https://hexagonmath.org/2612.06641)) and
  *Every flow on a von Neumann algebra is the modular automorphism group of an operator valued weight* ([hexagon:2612.06603](https://hexagonmath.org/2612.06603)) answer questions of Haagerup. *The commutator inequality for operator monotone functions* ([hexagon:2612.06703](https://hexagonmath.org/2612.06703)) proves
  conjectures of Pedersen and Herrera. The notes [*Extensions of results in M. Takesaki's Theory of Operator Algebras*](notes/takesaki-extensions/) list 112 places where a statement of those volumes can be carried further, by us or by others who are named.
- **Results in the third book.** Statements for which we know no other source are marked in the notes of each section. Among them are a Galois correspondence for actions of compact groups that commute with an ergodic group ([0K8Z](https://kokunoyumeto.github.io/operator-algebras-reference/t/0K8Z/)), the algebras between an algebra and its crossed product with any
  locally compact group, after a theorem of Houdayer and Marrakchi for abelian groups ([0K8R](https://kokunoyumeto.github.io/operator-algebras-reference/t/0K8R/)), the actions whose spectrum can be made equal to the Connes spectrum ([0K9N](https://kokunoyumeto.github.io/operator-algebras-reference/t/0K9N/)), and the comparison of projections in the core ([0K9Z](https://kokunoyumeto.github.io/operator-algebras-reference/t/0K9Z/)).
- **Papers after the third and the fourth book.** Strictly between a factor of type III_1 and its core there is exactly one factor of type III_λ for each 0<λ<1, and no other von Neumann algebra ([hexagon:2612.11009](https://hexagonmath.org/2612.11009)). Strictly outer actions of amenable groups that are not
  compact and have a compact open subgroup on II_1 factors have ergodic cocycle perturbations, a partial answer to a question of Marrakchi and Vaes ([hexagon:2612.11078](https://hexagonmath.org/2612.11078)). There are irreducible embeddings of the hyperfinite II_1 factor whose image contains no maximal
  abelian subalgebra of the larger algebra, which answers questions of Popa ([hexagon:2612.11092](https://hexagonmath.org/2612.11092)). The dynamical entropy of Connes, Narnhofer and Thirring is an affine function of the state ([hexagon:2612.11232](https://hexagonmath.org/2612.11232)).
- **Proofs in the fourth book.** The introduction of *Hyperfinite Factors* lists the statements for which we know no source. For several known theorems it has shorter proofs: one argument for the classification of the injective factors of all types but III_0 ([0KDM](https://kokunoyumeto.github.io/operator-algebras-reference/t/0KDM/)), Krieger's theorem ([0DXA](https://kokunoyumeto.github.io/operator-algebras-reference/t/0DXA/)), Ocneanu's theorem on
  the actions of amenable groups, by one orbit of a Polish group ([0D9Q](https://kokunoyumeto.github.io/operator-algebras-reference/t/0D9Q/)), and Voiculescu's theorem that his entropy of a homeomorphism is the topological entropy, by counting alone ([0KH0](https://kokunoyumeto.github.io/operator-algebras-reference/t/0KH0/)).
- **Corrections** to printed works stand in the [catalogue of mathematical errata](https://github.com/KokunoYumeto/mathematical-errata), those to Takesaki's volumes in [a document of their own](https://github.com/KokunoYumeto/mathematical-errata/tree/main/documents/takesaki-theory-of-operator-algebras).

## Ways to read it

- **On the web:** [https://kokunoyumeto.github.io/operator-algebras-reference/](https://kokunoyumeto.github.io/operator-algebras-reference/). Every chapter opens with its main results. There is an
  [index of all main results](https://kokunoyumeto.github.io/operator-algebras-reference/names/), a search, and a [bibliography](https://kokunoyumeto.github.io/operator-algebras-reference/bib/) that shows for each book and paper where its
  theorems stand here.
- **The finished books:** [VON_NEUMANN_ALGEBRAS.pdf](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-29b/VON_NEUMANN_ALGEBRAS.pdf) (255 pages), [MODULAR_THEORY.pdf](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-29b/MODULAR_THEORY.pdf) (506 pages), [CROSSED_PRODUCTS.pdf](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-29b/CROSSED_PRODUCTS.pdf) (272 pages) and [HYPERFINITE_FACTORS.pdf](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-29b/HYPERFINITE_FACTORS.pdf) (300 pages).
- **Everything, drafts included, as one PDF:** [OA_REFERENCE.pdf](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-29b/OA_REFERENCE.pdf) (14,003 pages).
- **As one PDF for each part.** Chapters and results have the same numbers in all of them:

| Part | Volume | Chapters | Pages |
|---|---|---|---|
| I | [Analytic preliminaries](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-29b/OA-part-01.pdf) | 9 | 4,774 |
| II | [C*-algebras](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-29b/OA-part-02.pdf) | 8 | 806 |
| III | [Von Neumann algebras](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-29b/OA-part-03.pdf) | 9 | 875 |
| IV | [Weights and modular theory](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-29b/OA-part-04.pdf) | 11 | 847 |
| V | [Actions, crossed products and duality](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-29b/OA-part-05.pdf) | 9 | 616 |
| VI | [Approximation and classification of factors](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-29b/OA-part-06.pdf) | 8 | 310 |
| VII | [Measured groupoids and orbit equivalence](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-29b/OA-part-07.pdf) | 5 | 746 |
| VIII | [Subfactors](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-29b/OA-part-08.pdf) | 7 | 961 |
| IX | [K-theory and KK-theory of operator algebras](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-29b/OA-part-09.pdf) | 13 | 1,583 |
| X | [Noncommutative geometry](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-29b/OA-part-10.pdf) | 6 | 2,518 |

- **As data:** [every entry, reference, use and check](https://kokunoyumeto.github.io/operator-algebras-reference/data/), as CSV and JSON.

## Citing a result

Every entry has a permanent tag of four characters, in the manner of the [Stacks project](https://stacks.math.columbia.edu). Cite it as
[OA, Tag 07N8], with the address [https://kokunoyumeto.github.io/operator-algebras-reference/t/07N8/](https://kokunoyumeto.github.io/operator-algebras-reference/t/07N8/). Numbers can change from one edition to the next; tags do not, and
none is used twice. All tags are in [`tags/tags`](tags/tags).

## How it was made, and how far it has been checked

The text was written by AI systems, under the coordination of Floris Alderliefste. It began as a collection of open lessons
([open-math-courses-public](https://github.com/KokunoYumeto/open-math-courses-public)) by GPT-6 Astra and GPT-6.1 Sol at reasoning effort ultra and by Claude Opus 5.5 at effort max. In November and December 2026 GPT-6 Astra (ChatGPT Pro
mode) cut the lessons into single results, removed repetitions, put them in order and traced them to the literature; it also rewrote 2,179 of the
17,695 entries of the present draft after comparing them with their sources. Claude Opus 5.5 at effort max built the reference and its site, and Gemini 4 Neon at effort extra high
marked where entries that had been cut short begin and end. In December 2026 Claude Opus 5.6 at effort max and Claude Sonnet 5.6 at effort medium
repaired formulas, assumptions, titles and layout throughout; Claude Sonnet 5.6 at effort high grouped the sections of each chapter by topic and
picked its main results. The finished sections were written in December 2026 by Claude Opus 5.6 at effort max, from the lessons and from the
literature. The authors of the lessons are named as authors of the books too: GPT-6 Astra and GPT-6.1 Sol, and for the first and the fourth book also Claude Opus 5.5.
The finished sections take the place of 7,783 older entries, whose text can still be read at their old addresses.

Other runs of Claude Opus 5.6 at effort max have derived the proofs in the finished sections again, and the gaps and mistakes that they found have been
corrected. Of the 17,695 entries of the draft AI systems have checked 16,028 at least once and
1,706 at least twice; for 1,667 no check is on record. The checks of each entry are listed on its page. References to the literature stand with
17,872 of the 19,222 entries; the places come from AI systems and have only partly been compared with the sources, so check a place before you cite it.

**As far as we know, no human reader has gone through the whole text yet, so check a statement before you rely on it.** Where a check found a printed statement to be wrong (6
entries), a note at its head says what fails and gives the correct form. If you find a mistake, please
[open an issue](https://github.com/KokunoYumeto/operator-algebras-reference/issues).

## What is in this repository

- `book/`: the LaTeX sources of the finished books;
- `assembled/`: the LaTeX source of the whole reference: `OA_REFERENCE.tex`, one file for each chapter, the figures;
- `tags/`: all tags with their entries, and the tags no longer in use;
- `rework/`, `review/`, `integration/`, `records/`: the working records behind the text: what was compared, corrected and checked;
- [`HISTORY.md`](HISTORY.md): how the reference came about, step by step, up to 18 December 2026.

The companion reference: [Linear Partial Differential Equations and Microlocal Analysis](https://github.com/KokunoYumeto/microlocal-analysis-reference).

## Licence

Any rights we hold in the text and the figures are dedicated to the public domain under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
The works cited belong to their authors. Labels in some figures use the DejaVu and STIX fonts, which have their own free licences.
