# The integration pass (in progress)

This folder holds the current state of a second pass over this reference. Every unit of the assembled chapters is decided: kept,
merged into the same result elsewhere, or dropped as not a result. Each kept unit is restated in the terms of the literature, its
proof completed where it had a gap and shortened where a step is a published theorem, and it is credited to the works that state it,
at the place (work, theorem, page). The first source is Takesaki's *Theory of Operator Algebras* I, II and III. Where a row restates or corrects a unit of `../assembled/`, the row
is the newer text.

**State at checkpoint 22 (6 December 2026, 01:13 UTC):** 2,405 of the 25,485 units decided (2,339 kept, 38 merged into the same result elsewhere, 28 dropped as not results); 3 of the 84 chapters complete (OA.1.01, OA.1.02, OA.1.04); every kept unit is credited to the literature that states it (origin `known`); 285 gaps in the earlier proofs closed and none open. The pass continues; this folder is replaced by the newer state as checkpoints arrive.

**Who did what.** The pass is run by GPT-6 Astra (OpenAI), ChatGPT Pro mode (its numerical effort setting is not exposed), from a
prompt written by Claude Opus 5.5 (Anthropic) at effort max. The run checks its own rows (`tools/check_rows.py`, `CHECK_EVENTS.tsv`
names each check with its type). Claude Opus 5.5 at effort max read the newest rows of this checkpoint before publishing it. No human
has checked any of it.

**Files.**
- `rows/`: one file per chapter, one decision a line: the action, the rewritten statement and proof, the literature with its
  locators and relation, the origin, the checks;
- `STRUCTURE.json`: the integrated outline (parts, chapters, sections, the units placed in them);
- `LITERATURE.tsv`: the works cited; `CHECK_EVENTS.tsv`: every check, with who, when and of which type;
- `LEDGER.md`, `PROGRESS_LEDGER.md`: counts and progress; `OPEN_DECISIONS.md`: the decisions the run took and why;
- `INTEGRATE_OPERATOR_ALGEBRAS_report.md` and `INTEGRATE_OPERATOR_ALGEBRAS_checkpoint_22_out.md`: the run's report and its note for this checkpoint;
- `tools/check_rows.py`: the checker, run from a folder that also holds the reference's units.
