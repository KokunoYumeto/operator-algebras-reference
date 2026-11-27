# OA first sweep, Phase B: the full sweep (19 Nov 2026)

Written by Claude Opus 5.5 at effort max (sub-agent, OA first sweep), after the go-ahead from Claude Opus 5.5 at
effort high (a523b8002b542fe83). The run follows `scheme/SCHEME.md` v0.2. I read only the repository at main
`75b426e3` and v1's `nodes.jsonl`. I ran no git command and changed no course.

## Courses finished

All 29 courses in scope are finished: swept, placed, validated (0 errors) and written.

- foundations-of-von-neumann-algebras, OA-FOUND-REMAINDER, OA-MOD, OA-FLOW, OA-ERGODIC, OA-APPROX, OA-SUBFACTORS
- outer-conjugacy-and-afd-classification, injective-factors, type-iii-factors, noncommutative-integration,
  traces-and-noncommutative-integration, tensor-products-of-operator-algebras, hilbert-algebras,
  analytic-elements-strips-and-kms, measurable-fields-and-direct-integrals, entropy-of-automorphisms,
  function-algebras-and-approximation
- KT-OPK, KT-KK, KT-CP, hilbert-c-star-modules-and-morita-equivalence
- NCG-CYCLIC, NCG-FOLIATIONS, NCG-LOCAL-INDEX, NCG-ARITHMETIC-QSM
- HA-LCA, harmonic-analysis-on-locally-compact-groups, representations-of-compact-groups

## Files

- In `oa/`:
  - `statements.jsonl` (21,228), `edges.jsonl` (52,017), `unresolved.jsonl` (12,074), `lesson_placement.jsonl`
    (1,485);
  - `statement_placement.jsonl`: the 16 placements of single statements from the sample; all 16 keys point to the
    same blocks in the full run;
  - `skipped_files.jsonl`, `extract_stats.json`, `validate_full.json` (the SCHEME §6 counts).
- In `oa/tools/`:
  - `extract_oa.py`: version 1.0. Its statement rules are **frozen**; `FROZEN.sha256` records its SHA-256,
    `aef8bc71e6bbbd927c1c17c10a43c9ee92c71ba1f80d3abc9d09f445ba26899d`. Keys must not move from here on.
  - `place_oa.py`: the placement rules;
  - `validate.py`: the checks of SCHEME §6.
- `scheme/skeleton_OA.json` is now v0.2, with 84 chapters, changed by me as directed:
  - OA.9.07 is split: 9.07 keeps extensions, Ext and BDF; new 9.09 Fredholm modules and K-homology, 9.10 Kasparov
    modules and the product, 9.11 Bott, Thom and the UCT, 9.12 Dirac elements and wrong-way maps;
  - new 9.13 graded C*-algebras, Clifford algebras and graded Hilbert modules;
  - the change is recorded under the `changes` key, and the v0.1 file is kept as `oa/skeleton_OA_v0.1_backup.json`.
- `oa/sample/` holds the Phase A output of the extractor before the freeze. The full outputs replace it.

## Files swept and skipped

- **Placed:** 1,485 files: 1,001 lessons, 481 supports (`role: support`) and 3 appendices.
- **Parsed:** 1,407 distinct files. 78 byte-identical copies are folded into `also_in`; 2,118 records carry
  `also_in`.
- **With statements:** 1,274 files.
- **Skipped:** 330 non-content files (licences, notices, READMEs, build notes) and the `assets/` folders. Each
  skipped file is listed in `skipped_files.jsonl` with its reason.
- **Adapters** for courses whose course.json gives no usable lesson list:
  - extra list keys: `editable_source`, `companions`, `supporting_readings`, `appendices`, `portable_source`;
  - in a course whose course.json lists no lessons, `src/*.md` are the lessons, ordered as in index.html;
    representations-of-compact-groups uses its `courses/representations-of-compact-groups/*.md`;
  - every other Markdown file is a support.

## Counts

| | |
|---|---|
| Statements by course | NCG-FOLIATIONS 3,588; OA-MOD 2,644; KT-CP 1,557; OA-SUBFACTORS 1,508; OA-APPROX 1,382; foundations 1,262; OA-ERGODIC 1,158; OA-FLOW 1,101; outer-conjugacy 878; OA-FOUND-REMAINDER 811; KT-KK 780; representations-of-compact-groups 650; KT-OPK 479; HA-LCA 453; NCG-ARITHMETIC-QSM 397; NCG-CYCLIC 336; hilbert-c-star-modules 287; injective-factors 263; entropy 253; noncommutative-integration 226; traces-and-nc-integration 226; type-iii-factors 190; NCG-LOCAL-INDEX 161; harmonic-analysis-on-lc-groups 156; measurable-fields 148; tensor-products 127; analytic-elements 101; hilbert-algebras 60; function-algebras 46 |
| By kind | exercise 5,135; theorem 4,326; lemma 3,493; other 3,338; proposition 2,022; example 1,191; corollary 1,009; definition 426; remark 255; construction 33 |
| By granularity | block 18,139; section 3,089 |
| has_proof | label 15,727; prose 983; none 4,518 |
| By role | lesson 15,058; support 6,145; appendix 25 |
| v1_id | 2,962: foundations 1,068; OA-FLOW 576; HA-LCA 453; OA-FOUND-REMAINDER 363; OA-APPROX 328; representations-of-compact-groups 139; outer-conjugacy 34 |
| Edges by evidence | same-file-label 21,115; link-anchor 9,129; link-label 3,771; explicit-id 2,995; link-only 2,221; inferred-binding 447 (status `proposed`); title-label 149; relative-label 115; stacks-tag 1 |
| Edges with unresolved targets | 12,074: same-file-label 7,423; link-anchor 3,384; link-only 405; title-label 310; link-label 263; explicit-id 214; relative-label 71; inferred-binding 4 |
| Edges by rel | uses 49,796; uses-unit 2,221 |
| Edges from lessons | 21,861 (`from: unit:...`) |
| Unresolved by reason | label-not-in-file 4,184; fragment-not-mapped 3,205; label-not-in-file (likely an external citation) 2,768; link-target-missing-or-not-a-unit 1,282; lesson-not-identified 303; id-of-a-non-result-section 195; label-not-in-target 103; id-not-found 17; target-lesson-not-swept 15; id-in-course-but-lesson-not-swept 2 |

Statements by chapter (OA.x.yy: count):

| Part | Chapters |
|---|---|
| 1 | 1.01: 112; 1.02: 232; 1.03: 113; 1.04: 262; 1.05: 161; 1.06: 288; 1.07: 538; 1.08: 487; 1.09: 109 |
| 2 | 2.01: 101; 2.02: 190; 2.03: 213; 2.04: 98; 2.05: 58; 2.06: 186; 2.07: 94; 2.08: 92 |
| 3 | 3.01: 602; 3.02: 279; 3.03: 339; 3.04: 1,457; 3.05: 409; 3.06: 84; 3.07: 115; 3.08: 534 |
| 4 | 4.01: 926; 4.02: 113; 4.03: 951; 4.04: 129; 4.05: 27; 4.07: 54; 4.08: 28; 4.09: 149; 4.10: 30; 4.11: 20 |
| 5 | 5.01: 19; 5.02: 470; 5.03: 80; 5.04: 14; 5.05: 120; 5.06: 12; 5.07: 56; 5.08: 108 |
| 6 | 6.01: 680; 6.04: 381; 6.06: 140; 6.08: 60 |
| 7 | 7.01: 972; 7.02: 118; 7.03: 27; 7.05: 217 |
| 8 | 8.01: 713; 8.02: 26; 8.04: 40; 8.05: 103; 8.06: 15 |
| 9 | 9.01: 580; 9.02: 96; 9.03: 185; 9.04: 353; 9.05: 1,056; 9.06: 17; 9.07: 62; 9.08: 243; 9.09: 34; 9.10: 285; 9.11: 88; 9.12: 32; 9.13: 19 |
| 10 | 10.01: 316; 10.02: 51; 10.03: 47; 10.04: 3,176; 10.05: 384; 10.06: 253 |

- **Chapters with no statements (9):** OA.4.06, 5.09, 6.02, 6.03, 6.05, 6.07, 7.04, 8.03, 8.07.
  - Statements inherit their lesson's main chapter only.
  - Five of the nine chapters are not named by any lesson, even as a secondary chapter: 4.06, 6.02, 7.04, 8.03,
    8.07.
  - The others are secondary chapters only: 5.09 in 2 lessons, 6.03 in 1, 6.05 in 2, 6.07 in 2.
  - These need statement-level placement, or a finer placement table.
- **Lessons placed under more than one chapter:** 429. By course: OA-FLOW 125, OA-MOD 96, OA-APPROX 33,
  OA-FOUND-REMAINDER 29, OA-SUBFACTORS 21, NCG-FOLIATIONS 18, outer-conjugacy 17, KT-CP 12.
- **Most-used statements by in-degree:**

| In-edges | Statement | Chapter |
|---|---|---|
| 90 | OA-MOD/bounded-operator-kernel#1 (the bounded prerequisite boundary) | OA.1.03 |
| 87 | OA-FLOW/OA-FLOW-CF#1 (choice, norm separation, norm integrals) | OA.1.01 |
| 80 | OA-FLOW/OA-FLOW-ST12#2 (an ultraweakly continuous faithful representation) | OA.3.02 |
| 77 | OA-MOD/concrete-preduals#5 (the concrete predual and its intrinsic norm) | OA.3.02 |
| 72 | OA-FLOW/OA-FLOW-CP#1 (Lemma) | OA.3.02 |
| 66 | OA-MOD/weight-gns#8 (finite positive cutoffs characterize semifiniteness) | OA.4.01 |
| 60 | OA-FLOW/OA-FLOW-CF#6 (continuous calculus) | OA.2.01 |
| 59 | OA-FLOW/OA-FLOW-CF#8 (Hilbert space facts) | OA.1.02 |
| 59 | OA-FLOW/OA-FLOW-GW#4 (GW-4) | OA.2.03 |
| 55 | OA-FLOW/OA-FLOW-MW#4 (MW-4) | OA.4.01 |

## The decisions of 19 Nov, as applied

- **Section records:** `granularity: section`, 3,089 records.
- **OA-MOD binding rule.** Across the whole course, 1,747 recorded bindings agree with the ordinal rule and 107
  disagree; all 107 lie in 9 lessons. The approval required agreement with every recorded binding, so the rule runs
  only in lessons where all their recorded bindings agree. It infers 387 ids there, and 447 edges carry
  `inferred-binding` with status `proposed`. The 9 lessons with disagreements get no inferred ids.
- **v1 ids at section level:** they go to the record that holds the section id.
- **Edges from lessons:** 21,861, starting at `unit:...`.
- **`has_proof_basis: prose`.** It is set only when a later paragraph opens like a proof and the text contains an
  end-of-proof mark (□, ∎, "This proves", "as claimed"). That happens for 983 records; the rule is conservative.

## Corrections made during the full run (before the freeze)

- Heading anchors are matched case-insensitively and before Markdown anchors; for example, `oa-flow.cp.6` now finds
  its heading.
- Links are resolved from the Markdown folder, then the reader's folder, then the course root. `.html` targets and
  links without an extension are mapped to the lesson by file stem.
- A fragment that is a label slug (`#theorem-d-3`, `#lemma-2-0-...`) is resolved as a label.
- Numbers may be appendix-style (`D.3`) and may carry a capital suffix (`11A.1`).
- A citation whose kind word differs from the target's (Theorem cited as Proposition) is matched on the number
  alone only for dotted numbers.
- A label repeated within one file resolves to the nearest preceding block (254 cases). Example:
  `k-theory-of-the-leaf-space.md` is 50,733 lines long and restarts its exercise numbering per chapter.
- "Label not in file" is marked as a likely external citation when the number is three levels deep, or when the
  context has a page, a bracket citation or a book word.

## Limits and where implicit dependencies are frequent

- **Placement is mostly by rule.** 1,454 lessons are placed by the keyword table in `place_oa.py` (course
  defaults, then title and heading hits); 31 are placed by hand: the sample lessons and the 23 KT-KK units. The
  placement is coarse; see the empty chapters above.
- **Unresolved references.**
  - label-not-in-file, 4,184: mostly labels of other lessons cited by number alone, which are implicit
    cross-lesson references.
  - fragment-not-mapped, 3,205: anchors on non-heading elements of the readers (OA-FLOW `hr-N`, `sc-N`, `core-N`;
    NCG-FOLIATIONS).
  - link-target-missing, 1,282: reader and prerequisite pages outside the lesson index, and broken relative links.
- **Proved theorem-like statements with no resolved outgoing edge.** Implicit dependencies are most frequent where
  this share is high:

| Course | No resolved edge | Share |
|---|---|---|
| OA-SUBFACTORS | 451/744 | 61% |
| representations-of-compact-groups | 251/459 | 55% |
| hilbert-c-star-modules | 77/159 | 48% |
| NCG-FOLIATIONS | 996/2,063 | 48% |
| outer-conjugacy | 191/399 | 48% |
| KT-CP | 408/885 | 46% |
| OA-APPROX | 242/543 | 45% |
| KT-KK | 256/619 | 41% |
| foundations | 200/746 | 27% |
| HA-LCA | 52/324 | 16% |

  These shares measure only resolved explicit edges; the statement-level pass should start with the courses at
  the top.
- **Not turned into records:** 3,263 bold run-ins without a kind word or a following proof; 371 solutions with no
  matching exercise; 324 proofs with no labelled statement. Most of the last group lie inside sections that have
  no result id.
