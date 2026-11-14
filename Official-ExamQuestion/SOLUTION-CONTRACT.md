# SOLUTION-CONTRACT — the canonical solution data contract (schema 0.3)

> Status: **RATIFIED for implementation** by T-OEQ-SOLUTION-CONTRACT-1 run-001
> (2026-11-13). Doctrine parent: ADR-039 ("the pipeline improves; provenance
> discloses"). This document defines the field semantics, the status model,
> the migration law, the gate responsibilities and the exporter precedence for
> everything named *solution* in `Official-ExamQuestion/`. Where older prose
> (README/AGENTS sections written under the verbatim doctrine) conflicts with
> this file, THIS file wins for solution fields; the older prose is corrected
> by the same wave that introduced this contract (LEDGER F-SC1).

## 1. The two artifacts

| Artifact | Meaning | Authority | Learner-facing? |
|---|---|---|---|
| `solution_md` | **SyllabAI-authored teaching explanation** — teaches how to understand, approach and solve the part | Pedagogical content of record | Yes |
| `official_mark_scheme.text_md` | The official marking material for the part (the formerly-solution_md verbatim MS block), relocated, never deleted | Authoritative grading evidence | No (audit/validation plane) |
| `mark_points[]` | Structured awardable criteria (id, marks, text_md) — official marking representation, verbatim | Official marking representation | Yes (by product design) |
| `solution_provenance` | Authorship, creation method, review record | Audit and trust | No |
| `answer_status` | MS linkage state (linked/unmatched) | Linkage | No |
| `edit_status` / `edits[]` / `value_trace` | Extraction/correction disclosure for serving fields | G2-D disclosure | No |
| `solution_status` | Authorship + serving-readiness of the teaching solution | Contract state machine | Consumed by exporter/G9 |

The official mark scheme tells us what earns marks. The SyllabAI worked
solution teaches the student how to earn those marks. They are different
artifacts; neither may replace the other; the learner-facing `solution_md`
must always be the genuine SyllabAI-authored teaching explanation or be
honestly absent.

## 2. Field contracts (schema `syllabai.official-paper-questions/0.3`, additive)

Per part (all three lanes):

```json
{
  "solution_md": "…SyllabAI-authored teaching explanation… | null",
  "solution_status": "authored_verified | missing | blocked | pending_review",
  "solution_provenance": {
    "authorship": "syllabai",
    "creation_method": "authored | authored-ported | backsync-disclosed",
    "source_references": ["<series>/<paper> QP", "<series>/<paper> MS", "SOLUTION-ENRICH.json#<series>-<paper>:<part_slug>"],
    "review_status": "authored-r0 | unreviewed | desk-pending",
    "reviewed_by": "official_examq_enrich_verify.py V1–V7 (fail-closed build-time verification)",
    "reviewed_at": "<ISO-8601>",
    "validation_version": "enrich-verify/0.1"
  },
  "official_mark_scheme": {
    "text_md": "…the part's official MS answer block, verbatim…",
    "source_reference": "ms sha256 of record (topic.source.ms_sha256)",
    "source_page": null,
    "extraction_method": "pdf-text | ocr | backsync-pin | ledger-transcription",
    "transcription_status": "verbatim | verified | restored",
    "correction_history": ["<edits[]/ledger references copied from the relocation]>"]
  }
}
```

Laws:

- **S-L1 (one meaning).** `solution_md` holds SyllabAI-authored teaching
  content only. Official MS text lives in `official_mark_scheme.text_md`
  and `mark_points[]`. A verbatim or near-verbatim MS block in
  `solution_md` is a contract violation (G7 masquerade law).
- **S-L2 (no silent authorship).** Authorship is never inferred from
  `edit_status`, from file placement, or from plausibility. It exists only
  when `solution_provenance` records it, backed by a review record
  (today: the SOLUTION-ENRICH authored-r0 entries verified fail-closed by
  `official_examq_enrich_verify.py` V1–V7 + evidence packs).
- **S-L3 (status separation).** `answer_status` (MS linkage),
  `edit_status` (extraction/correction), `solution_status`
  (authorship/serving readiness) and
  `official_mark_scheme.transcription_status` (evidence fidelity) are
  independent states. An extracted part may have a verified MS block and no
  teaching solution; a generated explanation may be complete but
  unreviewed; none of these states may be derived from another.
- **S-L4 (evidence preserved).** Migration never deletes official MS text.
  The pre-migration `solution_md` bytes are relocated to
  `official_mark_scheme.text_md` with their provenance
  (`ms_sha256` reference + `correction_history` copy of any `edits[]`
  entries that touched `solution_md`). The relocation is receipted per
  file (sha256 before/after) and is idempotent.
- **S-L5 (no fabrication).** A missing teaching solution is
  `solution_status: "missing"` (or `"blocked"` with a reason) — never
  padded with marking fragments, never filled to pass a gate.
- **S-L6 (unreviewed ≠ served).** `pending_review` content (e.g.
  generated or back-synced text awaiting desk review) must never carry a
  serving-allowed review status. Only `authored_verified` (review record
  `authored-r0` or later) is serving-allowed.

## 3. Serving model (exporter precedence)

For a part, the learner-facing `solutionMd` is resolved as:

1. corpus `solution_md` when `solution_status == "authored_verified"`
   (schema ≥ 0.3) — the canonical path;
2. legacy bridge, schema-0.2 corpora only: the SOLUTION-ENRICH entry with
   `review == "authored-r0"` (the F-W20-3 law, unchanged for old corpora);
3. otherwise `null` with `solutionStatus: "missing"`.

The MS-derived fallback (serve the extracted MS block as the teaching
solution) is **removed** for schema ≥ 0.3 corpora. `markPoints` continue to
be served verbatim (the marking representation is learner-visible by
product design and is not a teaching explanation). Exported parts gain an
additive `solutionStatus` field. The exporter refuses (fail-closed) to emit
as `solutionMd` any string that is ≥ 0.95 5-gram-overlap of that part's
`official_mark_scheme.text_md` when the corpus is 0.3 (the masquerade law,
mirror of S-L1).

## 4. Gate responsibilities (post-contract)

- **G7 (solution emission & contract)** — structural, fail-closed:
  every linked part declares `solution_status`; `authored_verified` parts
  carry non-empty `solution_md` + complete `solution_provenance`
  (authorship `syllabai`, serving-allowed review record, source references
  resolving to this part's identity); no masquerade (5-gram overlap of
  `solution_md` vs `official_mark_scheme.text_md` < 0.95 for 0.3 corpora);
  MS evidence present and non-empty wherever the MS block was linked;
  `mark_points[]` sum law unchanged. G7 PASS = the contract is structurally
  satisfied and every state is explicit. G7 PASS does **not** mean the
  corpus is teaching-complete: missing solutions are disclosed per part in
  the report's coverage census + review queue.
- **G8 (solution coverage & readiness audit)** — corpus-level educational
  audit: authorship coverage percentages per lane/series/paper, provenance
  completeness, missing/blocked/pending classification, serving-readiness
  verdict (a corpus is serving-ready for a lane only when its authored
  coverage is 100% or its gaps carry explicit blocked dispositions).
  Implemented by `scripts/official_examq_g8_solution_audit.py`; its
  artifacts are `Official-ExamQuestion/G8-SOLUTION-AUDIT.{json,md}`.
- **G9 (learner surface)** — unchanged three-leg law (static-corpus,
  static-bundles, rendered; NOT_RUN can never pass). Extended checks: the
  served `solutionMd` equals the authored source of record (precedence
  law), never the MS evidence text; `solutionStatus` present; a missing
  solution surfaces as null + "missing", never as MS text.

## 5. Migration law (T-OEQ-SOLUTION-CONTRACT-1)

`scripts/official_examq_solution_migrate.py` converts every topic.json from
0.2 to 0.3:

1. relocate the old `solution_md` (converter build law: the verbatim MS
   block) to `official_mark_scheme.text_md` (+ provenance + correction
   history copy). The F47 drawing transcriptions and the F127 back-sync
   restorations are MS evidence of record and relocate identically, their
   ledger references recorded;
2. for parts with a SOLUTION-ENRICH `authored-r0` entry: `solution_md` :=
   the reviewed authored text (byte-identical to the ledger of record);
   `solution_status := "authored_verified"`; provenance stamped;
3. for the (ledger-listed) back-synced `solution_md` fields whose content
   is not MS-recognizable (< 0.60 overlap): PRESERVE the text in
   `solution_md`, `solution_status := "pending_review"`, provenance
   `creation_method: "backsync-disclosed"`, `review_status: "unreviewed"`
   — preserved, disclosed, never silently promoted;
4. otherwise `solution_md := null`, `solution_status := "missing"`;
5. append a per-file `solution_contract_receipt` (schema
   `syllabai.official-solution-contract-receipt/0.1`: before/after sha256,
   per-class counts, tool version) and re-render `questions.md` under the
   new renderer law;
6. the run is deterministic and repeatable; a second run is a no-op
   (0.3 corpora are verified, not re-migrated).

The corpus transition is reported honestly: contract IMPLEMENTED, teaching
coverage per G8 (chemistry 2,607/2,607 authored at cutover; physics and
maths-B authored waves are follow-up work — their parts move to honest
`missing` states, never to fabricated explanations).
