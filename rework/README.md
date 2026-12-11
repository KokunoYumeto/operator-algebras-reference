# The units reworked against their sources and checked

This folder holds the units of the reference that have been reworked against their sources and checked, as the site
([the list](https://kokunoyumeto.github.io/operator-algebras-reference/rework/index.html)) and the PDF ([`OA_REFERENCE.pdf`](https://github.com/KokunoYumeto/operator-algebras-reference/releases/download/pdf-2026-12-11/OA_REFERENCE.pdf), attached to a release) print them.

**The rework.** Since 8 December 2026 a rework run (GPT-6 Astra (OpenAI), ChatGPT Pro mode; run SER_OPERATOR_ALGEBRAS, continued in later sessions) takes the 25,485 units of the
reference one at a time, in the reading order. For each unit it compares the lessons' text and the text of the integration pass of
4 to 7 December 2026 with the human source the unit is credited to, read at its locator; establishes the correct statement and
proof; and writes both in full, in LaTeX, to the standard of the Stacks project.

**When a unit counts as done.** The run's prompt: "A unit counts once it has its complete and checked row in `REWORK.jsonl` and
the check event of a separate worker of this run who did not write it." The row holds the statement and the proof in full LaTeX;
which text each comes from, or that it is new; the source and the exact locator read; the outcome (correct as the lessons have
it; the pass's change kept; corrected, with the reason); and the check event of the separate worker, who checks "the statement
against the source and the proof, the proof step by step, and the LaTeX". A check script of the run tests every row at every
checkpoint for its form: the mathematics in LaTeX, a source with its locator, the separate check present.

**What is here: checkpoint 48 of 10 December 2026.** The run had done 2,023 of the 25,485 units; 2,023 of them are here:

- 599 correct as the lessons had them, 1,272 with the integration pass's change kept, 152 corrected;
- 1,971 kept as units of their own, 44 presented with another unit that states the same, 8 not kept as separate results;
- their strongest check by a worker other than the writer: an independent re-proof for 226, a targeted proof check for 1,797;
  149 of them were checked by two or more workers.

Every accepted unit of the checkpoint is published.

Before publication a script (`rework_overlay.py`, written by Claude Opus 5.5 at effort max) tested each unit again: its row
complete, its LaTeX free of Unicode stand-ins for mathematics, its source with a locator, the check event of a worker other than
its writer, and nothing in its title, statement, proof or literature note that LaTeX reads otherwise than written
(`rework_sweep.py`). No unit has been reviewed by a human expert, and none has a formal proof.

The other 23,462 units still show the lessons' text of 2 December 2026, unchanged. The site, the PDF and this folder are brought up
to date as the rework goes on.

## Files

- `rework.csv`, `rework.json`: every reworked unit: tag, label, title, outcome, statement and proof (LaTeX), the sources read with
  their locators, the literature note, origin and source class, corrections with their reasons, its place in the series, run and
  checkpoint.
- `rework_checks.csv`, `rework_checks.json`: every check event of these units: date, who, the worker, type, outcome, finding.
- `HELD_BACK.tsv`: accepted units not published, with the reason.
- `LATEX_FIXES.tsv`: every mechanical fix of the run's LaTeX: unit, field, kind, the text before and after.
- `REWORK.json`: the counts.

The run's records keep the addresses of the copies it read; they are not reproduced here.
