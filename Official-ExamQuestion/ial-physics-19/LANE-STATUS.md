# LANE-STATUS — ial-physics-19 (Official-ExamQuestion, Edexcel IAL Physics 2018 spec, WPH11)

> Landed under **ADR-039** ("the pipeline improves; provenance discloses") on the
> solution-contract base (t-oeq-solution-contract-1/run-001, schema 0.3): every
> part enters with explicit `solution_status` — honest `missing` for this lane
> until its authored wave (S-L5; nothing fabricated).
> **This file re-lands the lane in Wave D (T-OEQ-IAL-PHYSICS-1, RUN-004,
> 2026-11-14), updates it for Wave E (RUN-005, 2026-11-15) and for Wave F
> (RUN-006, 2026-11-15).** The
> RUN-001/Wave-A artifacts of record were lost in the 2026-11-14 sandbox
> recycle (the environment restored /home/z/my-project from its last committed
> state; the lane content and the Wave-B/C outputs were never committed).
> Everything below was re-derived from the byte-identical staging layers
> (sha256-verified against the archive manifests, G0) and the session record;
> the rebuild is disclosed per run in the receipts of record.

## Verdict (Wave F, RUN-006)

**27 of 27 staged slices convert end-to-end GREEN** (G0–G7 all PASS, negative
controls 9/9 DETECTED each, G3 10/10 MCQ detection AND keying on every
Section-A slice): the last RED of record (2019-10) resolved in Wave F, and the
full tranche re-verified under converter v0.37.0 with the committed Wave-F
driver. No slice is served from an unadjudicated layer; nothing is silently
interpreted.

- **The 2019-10 remedy (the Wave-F finding of record)**: the Wave-D/E G1
  label "F41 image-only pages 8+27" was a MISCLASSIFICATION — the Wave-F
  investigation (150/300dpi F48 renders + tesseract OCR cross-check + MS
  corroboration, evidence of record `evidence/wave-f/`) shows pp8/17/27 are
  the paper's own PRINTED BLANK PAGES (they print "BLANK PAGE" + furniture;
  no content was ever rasterized there), and the real defect was the 13(b)
  part marker: the rulegen's positional reconstruction emits `*(  b )` (the
  staged layout spaces sit inside the parens; the QoWC star is the PDF-side
  recovery) and the L1_RE part-marker law refused the inner padding, so part
  (b) — 6 marks, the QoWC trajectory-explain — was swallowed into part (a)'s
  problem_md and the census read 5/11. The OCR source layer was therefore
  NOT needed; OCR served as the F48 cross-check that adjudicated the remedy.
- **Wave F structural laws (converter v0.37.0)**: the **part-marker inner
  padding law** (L1_RE tolerates `'(  b )'` shapes — the same stray-padding
  class the MS side already acknowledged via pdftotext `'(a )'` shapes;
  2019-10 13(b) — QoWC asterisk prefixes the marker); the **printed
  blank-page census law** (pages printing "BLANK PAGE" are disclosed in the
  G1 details as `blank_pages` — 24 of 27 slices carry them, e.g. 2019-10
  [8, 17, 27] — and are excluded from the F41 image-only/defect attribution).
- 2019-10 post-fix: 17 questions, Σ 80/80, parts-sum True for all questions;
  Q13 = (a) 5 + (b) 6 = 11 ✓ (the MS-parity numbers 33 m s⁻¹ / 28° / 92 m /
  4.5 m corroborated against the mark scheme's own example calculation); G2-D
  32 parts extracted at ≥0.95; G5 MS linkage 28/32 — 13(b) honestly
  `unmatched` + review-queued (the QoWC indicative-content table does not
  auto-link; the established GREEN-slice behavior, cf. 2019-06 16(c)).
- The 26 previously-green slices re-ran under v0.37.0 with the intended
  disclosed deltas only: `generated_utc`/`generator` version strings, the
  `blank_pages` G1 disclosure (24 slices), 2026-06's MCQ edits[] tool string
  — zero content drift.
- Repair table of record unchanged: 765 rules (413 WPH11 across 27 staged
  files + 352 maths-B legacy), rules content byte-identical
  (`rules_by_file` 0 diffs; only the `wave_meta` run timestamp moved).
- G6: no IAL SME spec-point registry joined in this wave — documented gap,
  all parts honest pending-llm (the 4MB1 no-registry posture).
- G7: solution contract 0.3 — authored_verified 0, honest `missing` per part
  (0/909 parts authored across the 27 green slices), official_mark_scheme
  evidence preserved, mark_points sum law intact.

- Staging census of record: 27 slices (23 WPH11-01 series incl. the
  manifest-defective `None` slice + 3 WPH11-01A Answer-Book variants), each
  with qp.pdf+ms.pdf (sha256-pinned) and text layers. The specimen slice's
  missing MS text staging was prepared in Wave E (pdftotext -layout from its
  pinned ms.pdf — the same extraction law as the other 26 slices).
- Repair law (F48/F52): the -29 ASCII shift class + custom-cmap glyph slots
  for the 2019 TimesNewRomanPSMT subsets; **Wave E added the per-line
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

## Open work (pick up from here)

1. **Spec-point registry join** (G6): the SME ial-physics-19 corpus exists
   upstream; the spec-labels wave follows the IGCSE pattern.
2. **The authored wave** (S-L5): 0/909 parts authored across the 27 green
   slices; honest `missing` until then.
3. **G9 rendered leg** for the WPH11 lane surface (per F105: NOT_RUN never
   counts as PASS).
4. Carried cosmetic/history notes: the Wave-D driver's progress label printed
   `gates=N/7` (fixed to /8 in the Wave-F driver); the Wave-D release declared
   v0.35.0 while the version constant stayed 0.34.0 (bumped to 0.36.0 in Wave
   E, 0.37.0 in Wave F); the 13(b) QoWC part's MS auto-link (the indicative-
   content table) remains review-queued like its 2019-06 16(c) precedent.
