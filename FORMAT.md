# The format of the reference

The references on operator algebras (`OA`) and on linear PDE and microlocal analysis (`MA`) share one format, close to
the Stacks project's.

## The text

The reference holds its text. `chapters/<code>.tex` holds one chapter of the skeleton in the Stacks project's LaTeX
conventions: sections, and in them the units in order, each with its `\label`, its statement and its proof, cut from
the lessons and copied as they stand, with the assumptions the unit takes from its lesson's context recorded beside it.
References to other results point to their units, results outside the reference keep their citations, and each unit
carries its credit. The lesson a unit came from is recorded in its record, as provenance.

## Units and tags

- A **unit** is one result with its proof (or a definition, example, construction or remark), as the Stacks project
  makes units. Each has a **label**, a slug of our own (`tomita-takesaki-theorem`), never a book's numbering.
- A **tag** is four characters from `0-9A-Z`, opaque, permanent and never reused, written `OA:0042` in data and
  `Tag OA 0042` on pages. Tags are minted last, after merging, so that a duplicate never takes a tag. A removed unit
  keeps its tag, marked obsolete. The tag file `tags` has one line `TAG,label` per unit, as the Stacks project's
  `tags/tags`.
- Our namespaces never collide with others: the Stacks project's tags are cited as `stacks:01H8`, Kerodon's as
  `kerodon:XXXX`.

## The statement records of the sweep (`records/statements.jsonl`)

One JSON object per statement found in a lesson: its pre-mint `key` (`<course>/<file-stem>#<n>`), the lesson and its
public place (`public_source`, `public_line`, `public_sha256`, and `anchor`, saying whether the line was carried over
unchanged or found again in a lesson changed since the sweep), the label as written, its `kind`, title, an excerpt, the
hash of the statement, whether a proof follows, the chapter it was placed in by script, and the identifiers other lessons
cite it by. Links between lessons point at the same files in the public snapshot.

## Edges (`records/edges.jsonl`, `records/edges_resolved.jsonl`)

`{from, rel, to, evidence, status, by}`: from the using statement to the used one; `rel` is `uses`, `uses-unit`,
`same-as-candidate` or `generalizes`; `to` is a statement key, a lesson, a Stacks or Kerodon tag, a literature citation
(`ext:`), or an unresolved reference with its reason (`records/unresolved_after.jsonl`); `evidence` says how the edge was
found (an explicit id, a link with a label, a label in the same file, a citation, ... and `model` for a use found by
reading).

## Units (the judgment pass)

Each unit record adds to its statement: `label`; `chapter`, `section` and `order`; `statement_at` and `proof_at` (the
exact cut, as public path and line range); `duplicate_of` and `also_at` (one home per result); `uses` (read in the
proof, implicit uses included); `standing` (the assumptions the unit takes from its lesson, written out); `proof`
(complete, conditional, later-in-text, provider-elsewhere, statement-only, not-applicable); `credit` (author, work,
year, statement) with `credit_basis` (`lesson` or `literature`); `status` and `by` (the model with its effort and run).
Every check of a proof is a check event: statement, date, who (model, effort, run), type (targeted proof check,
independent re-proof, computation or formal certificate, used and rechecked, carried without fault found, refuted with
the refined statement), outcome.

## What the reference is measured by

Coverage of the field's standard material; complete and checked proofs; navigation, every statement with its tag and
its dependencies; and the original authors credited at each result. How far it goes beyond the literature is not the
measure: new results come after the standard material is complete.
