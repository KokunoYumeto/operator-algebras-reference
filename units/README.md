# The reworked units of 13 December 2026

The reference is being rewritten unit by unit. On 13 December 2026, at 08:31 UTC, 2,187 of its 25,485 results were reworked, each with its statement and its complete proof in LaTeX, its human sources at exact places, and a review by a second worker. The web pages and the PDF of this repository still show the 2,023 units reworked by 10 December; the 164 reworked since are here, as data, until they are rebuilt. None of the 28 volumes is written yet.

The release [units-2026-12-13](https://github.com/KokunoYumeto/operator-algebras-reference/releases/tag/units-2026-12-13) holds:
- `REWORK_SER_OPERATOR_ALGEBRAS_C6_cp08.jsonl.gz`: the 2,187 reworked units, one JSON record each, with the statement and the proof in LaTeX, the sources, the reviews and the checks;
- `INDEX_SER_OPERATOR_ALGEBRAS_C6_cp08.tsv.gz`: every unit's permanent tag and place;
- `CHECK_EVENTS_SER_OPERATOR_ALGEBRAS_C6_cp08.tsv.gz`: every check, one row per check;
- `REFINEMENTS_SER_OPERATOR_ALGEBRAS_C6_cp08.jsonl` (refinements of known results: 7 accepted, 41 open) and `SUPPLEMENTAL_RESULTS_SER_OPERATOR_ALGEBRAS_C6_cp08.tsv` (39 accepted);
- `SOURCE_OBSERVATIONS_SER_OPERATOR_ALGEBRAS_C6_cp08.tsv`: 2,000 observations on the published sources (conventions, misprints, cross-references), kept apart from errors in our own rows;
- `OPEN_ITEMS_SER_OPERATOR_ALGEBRAS_C6_cp08.tsv`: every result still open, in reading order.

**Who did what.** The units and the registers were written and checked by GPT-6 Astra (OpenAI), ChatGPT Pro mode: each unit is accepted only after a worker other than its author has reviewed it. Claude Opus 5.5 at effort max checked the records of each checkpoint (no accepted unit changed, every check by someone other than the author) and published them here; it did not check the mathematics.

**What comes next.** The next session writes the volumes whose units are all reworked, edits them so that a specialist can read them, checking the mathematics as it edits, and then goes on with the units from reading position 2,140.

Free to use, under CC0 1.0.
