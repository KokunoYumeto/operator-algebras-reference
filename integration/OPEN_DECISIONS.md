# Open decisions and applied conventions

## D001 — A zero-error checker run is not completion

The supplied checker does not reject entirely absent chapter files, unplaced kept units, or unfinished expositions. Its ledger counts remain useful. Completion requires the full conjunction in the prompt: 84/84 chapters, 25,485/25,485 original units, all kept units uniquely placed, all integrated chapters with substantive exposition and learned text, all cited works read and catalogued, and no structural or mathematical errors. We will not infer completion from an error count alone.

## D002 — Duplicate paragraphs are only candidates

Options were to merge equal text automatically or compare each assertion with its standing hypotheses, quantifiers, proof, and dependencies. We choose the latter as FORMAT requires. Composite copied paragraphs can contain several results: Hartogs in ZF and the well-ordering theorem under choice are different assertions even when the extracted paragraph is identical. A fragment is dropped only after its complete mathematical content is located and preserved elsewhere, with that location recorded.

## D003 — Source fields are not evidence of this run's checks

The existing credit, model, checks, and human-review fields are leads. A literature row states precisely which part was actually read. A table of contents supports organization, not theorem equivalence. Human acceptance is recorded only with its identifiable evidence; otherwise the row says `none recorded`. The effort setting is not exposed to the assistant and will not be invented. The present run identifier is 20261204-01; model identity is GPT-6 Astra (ChatGPT Pro mode).

## D004 — Google Drive and telegrams

No callable Google Drive connector is available in this session. The prompt expressly permits leaving Drive out when it cannot be reached without review. No installation, authorization, approval, or confirmation flow is opened. Incoming telegrams read: none; latest incorporated number: none. Checkpoint outgoing messages will be included in the checkpoint ZIP. This is an access limitation, not evidence that the remote telegram folder is empty.

## D005 — Preserve statement content across extraction boundaries

A unit can contain substantive mathematical arguments in its statement field or have an empty statement with content in the proof. Classification by `kind`, title, or empty proof alone is insufficient. We read all fields and restore explicitly borrowed notation. No result is dropped merely because its extraction is malformed. A title alone does not license inventing a missing assertion.

## D006 — Refinement-row inconsistency in the supplied validator

FORMAT requires an additional `<id>-refined` row for a refuted statement, but the checker rejects any row outside the original chapter's unit list. We will preserve the original tool and document a narrowly scoped compatibility remedy if a statement-level refutation requires such a row. A proof sentence corrected without changing the mathematical assertion is recorded as a proof repair; it does not by itself refute the theorem.

Applied during OA.1.02 after the measurable-exact-norm Schur-kernel class was refuted by failure of closure under addition. The original validator is preserved in the unchanged input archive and a temporary source backup; its SHA-256 is recorded in `analysis/MODIFIED_TOOLS.json`. The modified `tools/check_rows.py` accepts only an extra `<original-id>-refined` keep row in the same chapter when the original row has a `refuted` check explicitly naming that ID. It requires the linked refinement and retains all other validation. Additional rows are counted separately from the original 25,485 units and included in placement/origin totals. The original row records the actual refutation and counterexample, rather than merging a false assertion into a different theorem. The integration and checkpoint helpers preserve these linked rows and the modified validator. Six focused structural regression cases exercise ordinary rows, the valid link and original denominator, unlinked or unknown IDs, missing refinements and a non-kept extra row; these are validator checks, not mathematical proof certificates.

## D007 — Exact formulations versus elementary consequences — SUPERSEDED by correction 001 and D017

Historical decision, no longer operative: FORMAT requires a `same` citation for `known`, but an elementary corollary or bundled formulation may have only a general theorem or proof ingredient in the sources actually found. The earlier session used `ours` for these cases. Correction 001 expressly rejects that interpretation. These inherited rows are being individually re-audited under D017; their old labels are not valid novelty claims. Equivalent statements receive `same`, immediate consequences and routine combinations receive `special_case` with component scope and deduction made explicit.

## D008 — Approximation property placement

The first chapter contains projective tensor and approximation-property criteria plus explicit counterexamples. These are prerequisites for nuclearity but need a section of their own. Added C1.8.S6, Approximation property and counterexamples, after Banach tensor constructions; this is a provisional ordering subject to the final dependency pass.

## D009 — Repeated composite extraction paragraphs

Case: some distinct atomic units have an identical multi-result paragraph, while their titles and explicit standing hypotheses identify different mathematical assertions (for example Hartogs without choice and well-ordering with choice; boxes, extrema, uniform continuity and the mean-value theorem). Decision: restore the identifiable atomic focus only after reading the entire paragraph and recording clause-by-clause preservation in other named units. Each distinct theorem stays; no merge is licensed by the copied paragraph. Arguments or examples not already held elsewhere must be transferred before a wrapper can be dropped. Where no focus can be recovered unambiguously, keep the full bundle or leave the decision pending. The title alone never supplies a missing theorem.

## D010 — Public mirrors of the parent course

A publicly hosted copy of the package's parent lesson is provenance and can help recover standing conventions, but it is not independent published evidence that the package's own assertion was previously known. Its original/model-authored credit does not become a human acceptance record. Use the copy to identify context only; exact `same` credit requires an independent work actually read.

## D011 — Recover the actual operator scope before closing an extracted application

Case: OA.1.01 unit OA05B7 contains a fixed-N Banach-space argument and an all-orders smooth-kernel application, but omits the common operator’s domain, linearity and topology. Options were to leave that gap open, to assume extra regularization without evidence, or to recover the explicitly referenced geometric application. Root read its published parent context: the introductory strong-dual conventions, the continuous E′→D′ extension in §5 after (G17), and the same AQ acting on every compact distribution in §8 after (G24), where r,N are explicitly allowed to vary. Decision: restore those borrowed application hypotheses explicitly, retain the separate fixed-N finite-order result, and prove compatibility and norm-to-strong E′ convergence. This is a documented extraction repair, not an unrecorded theorem strengthening and not independent literature priority. A second reader independently verified the repaired proof. The parent is catalogued only as provenance under D010.

## D012 — Canonical bibliography keys for identical works

Different readers used different keys for the same Schlumprecht notes, Ryan book, Kochanek lecture and Fremlin volume. The exact source URLs and editions were compared. One canonical key now represents each work, with all genuinely additional reading scopes retained. The two Fremlin chapter files are one volume entry with their separate version notes. Kochanek’s PDF does not give a verified year; the unverified 2014/2015 label is replaced by n.d. The explicit alias map is in analysis/literature_canonical.json and changes citations, not mathematical decisions.

## D013 — Failed checkpoint writes are not completed checkpoints

Case: checkpoint06 ZIP creation failed with ENOSPC and left an unreadable file without a central directory. Options were to treat it as a saved checkpoint, to abandon the scheduled save, or to quarantine the failed attempt and retry the same schedule. Decision: preserve the incomplete bytes under analysis/checkpoint_failed_attempts, outside any returned ZIP; retain its hash and failure record; leave every earlier completed checkpoint immutable; retry06 after recovering space from task-owned reproducible working copies. Future checkpoint creation stages and verifies the complete archive before giving it the deliverable filename and advancing last_checkpoint. No failed partial archive is delivered or counted as a successful checkpoint.

## D014 — Smooth cutoff and partition placement

The expanding OA.1.04cutoff/paracompactness/partition block needs a distinct home instead of being scattered among scalar integration lemmas. Added C1.6.S6, Smooth cutoffs and partitions of unity, immediately after scalar calculus and norm integrals. This is a structural refinement; no unit is merged or removed, and final dependency ordering remains Movement3.

## D015 — Personal reader checks and supplementary consolidation review

Case: mandatory full reading, literature searches, exact source reading and adversarial checks were being repeated wholesale by root after the assigned reader had already completed and recorded them. The prompt requires those acts for each unit, not two complete readings by different agents. Decision: accept explicit frozen decisions by a named assigned reader after root reviews the complete statements, decision, source-reading/search, check, dependency and gap metadata; concentrate additional root proof reading on repaired or refuted assertions, domain changes, merges and D009 content transfers, and any detected concern. Every unit must still have a reader who personally read all original fields and every cited source place, and actually performed its recorded check. Root never claims to have read a proof or source it did not read. The assigned reader's check attribution is retained; supplementary root checks are recorded separately. Consolidation remains an explicit approval of specified frozen ranges, never an automated mathematical classification or an excuse to omit a required search or proof check. This removes a redundant second pass only; all mathematical and documentary requirements persist.

D013 execution safeguard, 2026-12-05, before checkpoint07: a validator process was killed with exit137 before producing a result; a retry completed. The checkpoint helper now refuses to advance or publish a checkpoint if the validator process itself fails. Mathematical incompleteness diagnostics remain visible and do not prevent the scheduled work-in-progress save.

## D016 — Elementary algebra and finite-field placement

The finite-field and elementary algebra block beginning in OA.1.07 supplies later matrix-algebra and MASA constructions. Added C1.1.S5, Elementary algebra and finite fields, to the foundational chapter after finite-dimensional geometry and determinants. This gives the algebraic prerequisites one section without changing any unit decision; final dependency ordering remains Movement3. Recorded 2026-12-05T04:17:26.123488+00:00.

## D017 — Correction 001 supersedes the earlier origin convention

Applied 2026-12-05 in continuation run 20261205-02. The attached correction and actual Drive message 001 were both read. A specialization, equivalent restatement, changed notation or constants, and a routine combination of stated theorems are `known`, with `same` or `special_case` at accurate locators. A precise bundle need not occur verbatim in a source to be known. D007 is withdrawn. All 1,525 inherited `ours` and 3 inherited `refines` rows require individual re-audit, beginning with the two completed chapters, before their novelty labels can be relied upon. No blanket relabelling or inferred reading is permitted. The supplied Takesaki volumes are consulted first, and actual locations read are recorded; a volume that assumes a prerequisite is not falsely credited as stating it. A known result remains a unit. The validator now accepts `known` with either `same` or `special_case`, as the correction expressly requires; this changes no mathematical standard.

## D018 — Preserve check events and identify the reader who performed them

The inherited validator emitted only the latest check and took its date and reader from the chapter header. A new audit would otherwise erase earlier check events or assign its date to the previous run. Additive row fields `check_history` (actual recorded earlier events), `check_date`, and `check_by` preserve those events and identify the current check. The validator emits recorded history followed by the current row check and validates the historical type/date/reader/outcome. An inherited event stays attributed to the inherited record; its presence is not a claim that the new reader performed it. The model is GPT-6 Astra Pro; no unexposed effort setting or human acceptance is invented.

## D019 — Resume artifacts without copying sources or earlier checkpoints

Checkpoint11 includes legacy audit snapshots and nested earlier-checkpoint directories. They remain intact as input, but future ZIPs will include current deliverables, authored audit decisions, necessary continuation scripts and documentation only. They exclude original units, literature, attached books, PDF/text/image source caches, the attached prompt, unmodified supplied tools, and prior checkpoint snapshots/ZIPs. The modified validator is included because it is an authored compatibility change needed to resume; original tools remain recoverable from the unchanged input package. Checkpoint12 is due at 16:25 UTC after 45 minutes of active continuation work.

## D020 — Telegram access in the continuation

D004 accurately described the earlier session, but this continuation has a callable Drive connector. The actual folder PRO_SOURCES/TELEGRAMS/INTEGRATE_OPERATOR_ALGEBRAS was resolved by listing its parents. Its complete listing contained message001, read without review and incorporated under D017. No other message was listed. This is a dated observation, not a claim about future folder contents. No approval or authorization flow was opened.

## D021 — Telegram 002: proof readability without loss of completeness

Received directly in chat on 2026-12-05 and effective immediately. Every new statement and proof must be readable by the Stacks Project audience and comparable to a Stacks proof of the same kind. Reasoning is expressed in sentences; a shortened argument cites every omitted step at its exact source or internal result; proofs longer than about half a page open with their idea; subtle steps receive explanation. Existing proofs are rewritten only for a concrete failure of this standard, not as a blanket stylistic pass. No completeness or mathematical scope requirement is relaxed. The exact message is in analysis/TELEGRAM_002.md; all assigned readers have been informed.


## D022 — Optional Drive checkpoint copies blocked by automatic review

Checkpoint12 and its outgoing message were successfully saved durably. The optional Drive upload calls returned automatic-review rejections about disclosure of unpublished project material and missing destination-specific authorization. The supplied prompt (§4, Where to save and Telegrams) permits those copies only without review and expressly says to omit Drive when review is required. Accordingly no retry, bypass, or permission request is made. Read-only folder access succeeded. This does not suspend any mathematical or checkpoint work. Receipts are in analysis/checkpoint_12_library_receipt.json and analysis/checkpoint_12_drive_receipt.json.

## D023 — Progress during the mandatory attribution correction

2026-12-05T18:40:06.970721+00:00: The three-hour check records zero movement under the prompt definition: neither another original chapter nor an exposition/learned pair has become complete. Attribution corrections are substantive required work but are not substituted for that metric. The inherited OA103 original-decision backlog is moved to the end of the deferred queue, and the next original chapter after the mandatory correction is OA104. Concurrent correction readers continue their already assigned OA103, OA104 and OA105 ranges; finishing an assigned source audit does not block the other ranges or authorize an unreviewed new original row. This ordering preserves Correction001 and the required progress rotation without relaxing any completion condition.

### D017 completion — 2026-12-05T20:31:09.187698+00:00

The individual sweep is complete through manifest116:1,525 inherited `ours` and3 inherited `refines` are now `known`, with exact sources and deduction scopes recorded per row. All1,976 retained rows are known. Additional fixes to previously known rows retain their earlier check events. New-original decisions are explicitly released; no blanket novelty attribution rule is reinstated.

## D024 — Direct authorization for Google Drive uploads

2026-12-05T21:53:30.768945+00:00: The user explicitly grants full permission and requests that all project work be posted to Google Drive as checkpoints are completed. This later direct instruction supersedes the earlier omission of optional Drive copies under D022. Completed checkpoint ZIPs and accompanying outgoing notes are to be uploaded to the top level of My Drive, the destination already specified in the original prompt, and verified by metadata readback. Future checkpoints receive the same treatment without another permission request. If authored work is lost, consult the responsible agents or surviving audits, reconstruct carefully from the original material, preserve a duplicate and upload the recovered work immediately. The earlier automatic-review refusals remain historical records; no access restriction is bypassed.

## D025 — Hourly original-chapter rotation after OA104

2026-12-05T22:59:33.553814+00:00: No chapter completion occurred in the whole look since21:58UTC. Although101 original decisions were completed, the prompt defines movement only by a completed chapter or completed exposition/learned pair. OA104, now393/559 decided, is placed at the end of the deferred queue; the main original-reading progression moves to OA105. Existing disjoint OA104 allocations and their complete peer/source reviews continue concurrently, so prior work is neither discarded nor counted prematurely. Root's OA105 fresh-reading boundary starts at24 and will be recorded individually. No completeness or citation requirement is waived.

## Hourly rotation at 2026-12-06T00:00:06.471641+00:00 — application of D025

No new original chapter or integrated exposition/learned pair became complete during the hour, despite104 accepted original decisions. Apply the same prompt-required rotation: deferOA105 and advance the main progression toOA106. Existing disjoint OA104/OA105 assignments and reviews continue so that completed work reaches integration; no draft counts as a decided original. The activeOA106 is removed from the deferred queue. The detailed validator and allocation record is analysis/session13_hourly_review_0000.md.

## D026 — Classical bundle foundations follow finite-dimensional geometry

2026-12-06T00:33:02.079550+00:00: The pending OA10660–75 block concerns classical finite-dimensional principal/associated bundles and connections. The title Connections inC10.4.S3 belongs to Kasparov cycles and products; C11.4.S5 is a foliation product section. After checking both parent contexts, place the foundational geometric results inC1.1.S4 after hopf-local-component-86 and their actual prerequisites, with middle60–65 before dependent first66–75 rows. Keep the separate set-theoretic pairing63 inC1.1.S1 and topological-basis64 inC1.1.S2. No new section is required; later specialized applications remain with their subject. Exact placement anchors and dependency checks are recorded when each candidate is approved.

## D027 — An adelic section after Haar and quotient measure

2026-12-06T00:43:16Z: The actual adelic originals OA10624–42 concern restricted products, lattice counting and approximation. C3.1 previously had no section for this material. Add C3.1.S6, Adelic groups and approximation, immediately after C3.1.S2 (Modular functions and quotient measures) and before C3.1.S3 (Convolution algebras). This keeps its Haar foundations earlier and its arithmetic examples together. Root24–29 are ordered24,25,26,27,29,28, with the full closed bound following its focused prerequisites. Middle30–42 follow in their logical order. The original range43–52 concerns amenability and53–59 convolution; those remain in their appropriate existing sections. No later unit is assigned to the new section merely because its original index follows an adelic unit. Section creation accompanies approved integration; protected candidate placements do not count as official retained rows.

## D028 — Fourier duality in the group Hilbert algebra

The characterization of translations by the group-like tensor equation starts with arbitrary operators on the Haar Hilbert space. Its domain conclusion already places them in the group von Neumann algebra. The intermediate results construct the Fourier module action using this Hilbert algebra. Place OA.1.06.138–145 and then 137 in C5.1.S2. Put the finite shear before the compact core that uses it. Eymard's normalization of evaluation at a translation is reconciled with the package's choice of inverse at his (3.16). A bound for a Fourier module map need not be presented as new when Eymard's theorem already gives its exact norm.

## D029 — Resumption timing and delivery

Use active wall time beginning with restoration at 16:01:56 UTC. The hours when the earlier environment was inactive contribute no work. The current direct prompt permits Drive writes only when they are known to avoid review. Use the durable ChatGPT destination for checkpoint ZIPs. Retrieve telegrams by their verified Drive folder. No attachment was missing. The externally timestamped prompt filename has the same 20,913 bytes and SHA-256 as the Drive manifest entry PROMPT.md.

## D030. Takesaki comparisons after the direct attachment and telegram 003

The newly attached archive matches the purchased archive already read. Maintain a dated comparison for each current-session original, including merges, drops and amended survivors. A second volume repeating a result may be recorded with its locator. Give an earlier work its exact credit when it states the same theorem. When a volume supplies the calculation on a coset, in one representation, or in a special measure convention, identify that scope and cite the additional source for the whole claim. The revised subgroup, smoothing and quotient arguments retain their original conclusions; see source corrections S40–S42.

## 6 December 2026 — withdrawn source attribution S37

The purchased Takesaki I p. 384 explicitly assumes surjectivity in A.16. Earlier checkpoint reports, notes and review events that describe this assumption as omitted are superseded. Four affected OA.1.05 source comparisons and the literature registry have been corrected. S22 concerns two demonstrated defects in the proof: independent minima and a reversed cylinder bound. The selector statements remain valid on their stated domains.

## Five restored OA.1.03 results, 6 December 2026

Rows 112, 160, 161, 171 and 172 were initially read as source summaries. Reviewing their conjunctions identified explicit mathematical claims, including four distinct form models, an operator-norm proof, a bounded spectral calculus, and two combined character theorems. Each has been retained and linked to its component proofs. D009 applies only when the unit’s own focused content or purely navigational purpose can be established. A genuine joint proposition with no equivalent survivor is retained.

## Dated application of D009 to product and regularity lemmas

An identical multiclause statement can accompany two distinct one-clause titles and their respective distinct proofs, plus a third title with the combined proof. The title, proof and logical dependencies together identify each one-clause assertion. Preserve the joint unit and its two separately recoverable results with links. The common paragraph and identical standing assumptions alone do not settle the decision. Reviewed OA.1.05 #185–187 and OA.1.07 #305–307 on 6 December.

## Withdrawal of the earlier Effros formula note

6 December 2026. The checkpoint 24 note incorrectly reported a missing minus sign in Effros (1965), §2 formula (3), p. 1155. Both the preceding inequality and the displayed lower endpoint contain −‖x+u‖−f(u). A fresh rendering of the publisher’s original page confirms the sign. The coordinating reader and the field reader inspected that rendering. For the zero subspace and a unit vector the printed endpoints are indeed −1 and 1. The earlier claim is withdrawn. [Publisher scan, pp. 1155–1157](https://msp.org/pjm/1965/15-4/pjm-v15-n4-p07-s.pdf). The literature register and the original comparison receipt were corrected.
