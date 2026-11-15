# LANE-STATUS — ial-physics-19 (Official-ExamQuestion, Edexcel IAL Physics 2018 spec, WPH11)

> Landed under **ADR-039** ("the pipeline improves; provenance discloses") on the
> solution-contract base (t-oeq-solution-contract-1/run-001, schema 0.3): every
> part enters with explicit `solution_status` — honest `missing` for this lane
> until its authored wave (S-L5; nothing fabricated).
> **This file re-lands the lane in Wave D (T-OEQ-IAL-PHYSICS-1, RUN-004,
> 2026-11-14) and updates it for Wave E (RUN-005, 2026-11-15).** The
> RUN-001/Wave-A artifacts of record were lost in the 2026-11-14 sandbox
> recycle (the environment restored /home/z/my-project from its last committed
> state; the lane content and the Wave-B/C outputs were never committed).
> Everything below was re-derived from the byte-identical staging layers
> (sha256-verified against the archive manifests, G0) and the session record;
> the rebuild is disclosed per run in the receipts of record.

## Verdict (Wave E, RUN-005)

**26 of 27 staged slices convert end-to-end GREEN** (G0–G7 all PASS, negative
controls 9/9 DETECTED each, G3 10/10 MCQ detection AND keying on every Section-A
slice — the F-IAL-4 calibration of record holds corpus-wide): the 14 Wave-D
green slices re-verified byte-stable under converter v0.36.0 (modulo
generated_utc), and the entire 12-slice Wave-D fail-closed queue cleared GREEN
in Wave E through per-line render adjudication (F48 renders of record in
`evidence/wave-e/`). **1 RED (2019-10: the F41 image-only-page class, pages 8+27
rasterized in the archive scan — Q13 loses parts, Σ 5/11; the OCR source layer
is the remedy)**. No slice is served from an unadjudicated layer; nothing is
silently interpreted.

- Staging census of record: 27 slices (23 WPH11-01 series incl. the
  manifest-defective `None` slice + 3 WPH11-01A Answer-Book variants), each
  with qp.pdf+ms.pdf (sha256-pinned) and text layers. The specimen slice's
  missing MS text staging was prepared in Wave E (pdftotext -layout from its
  pinned ms.pdf — the same extraction law as the other 26 slices).
- Repair law (F48/F52): the -29 ASCII shift class + custom-cmap glyph slots
  for the 2019 TimesNewRomanPSMT subsets; **Wave E adds the per-line
  render-adjudication law for the 2024+ SymbolMT subsets** — the subsets are
  re-encoded per document, so the same cid carries different printed truths in
  different slices (0x1F = '−' in 2025-10, '°' in 2024-10, '×' in 2026-06 p5,
  '=' in 2026-06 p8, '+' in 2026-06 p7 inter-option joins, 'Δ' on the 01A
  formula sheet) — and within ONE slice the same cid can carry two truths on
  different lines (2024-06 Q6: '−' in option B, '+' in option C). 413
  sha1-guarded WPH11 rules across 27 staged files (table sha256
  `55c4a852…`); keys = the exact staged file names (the staging_prefixed law).
- Wave E structural laws: the **01A Answer-Book apparatus law** (every
  question's footer prints twice — question page + answer-recording apparatus;
  first occurrence is the question of record, the apparatus blocks blank out of
  the assembly layer — render-evidenced `2025-10-01A_p19_answer-grid.png`);
  the **01A part-marker law** (the question pages repeat the question number
  inside every part marker — '13 (a) (i)' for '(a)(i)', QoWC shape
  '*16 (b)' — normalized for the part parser); the **WPH11 MCQ law** (an MCQ
  part prints exactly A–D — partial label runs are the table-rows class and
  demote to structured, disclosed through edits[] — 2026-06 16(b) beam table);
  the **manifest fallback law** (the specimen slice's schema-v1 manifest omits
  series.normalized — series.type is the series of record, disclosed in G0;
  output dir `specimen/`).
- **F-IAL-2 (Wave E defect finding, corrected)**: the Wave-D N8 negative
  control's target selector carried a free variable (`next(p for q … for pp …
  if <pred on pp>)` yields the enclosing-scope `p`, not the predicate-matched
  part) — the control mutated the SERVED topic's last part, bumping its
  mark_points by +1 in every Wave-D-committed slice while G7 had already
  evaluated. Wave E fixes all five N-control selectors (N4/N6/N7/N8/N9) and
  re-derives the landed layer: 15 slices × exactly 1 corrupted mark_point
  each, corrected to the true sum-law values (e.g. 2023-01 18(b) 4→3). A
  post-control corpus integrity re-check (sum law re-evaluated after the
  controls, aborting before the dump) now guards this class fail-closed.
- G6: no IAL SME spec-point registry joined in this wave — documented gap,
  all parts honest pending-llm (the 4MB1 no-registry posture).
- G7: solution contract 0.3 — authored_verified 0, honest `missing` per part,
  official_mark_scheme evidence preserved, mark_points sum law intact
  (re-verified post-control).

## Open work (pick up from here)

1. **2019-10 OCR source layer** (F41/F101 remedy) for image-only pages 8 + 27 —
   the last RED slice of the tranche.
2. **Spec-point registry join** (G6): the SME ial-physics-19 corpus exists
   upstream; the spec-labels wave follows the IGCSE pattern.
3. **The authored wave** (S-L5): 0/908 parts authored across the 26 green
   slices; honest `missing` until then.
4. **G9 rendered leg** for the WPH11 lane surface (per F105: NOT_RUN never
   counts as PASS).
5. Wave-D cosmetic notes carried for the record: the batch driver's progress
   label prints `gates=N/7` (the gate set is G0–G7 = 8; data unaffected), and
   the converter declared v0.35.0 while the version constant stayed 0.34.0
   (bumped to 0.36.0 in Wave E).
