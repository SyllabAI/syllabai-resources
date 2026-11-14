# LANE-STATUS — ial-physics-19 (Official-ExamQuestion, Edexcel IAL Physics 2018 spec, WPH11)

> Landed under **ADR-039** ("the pipeline improves; provenance discloses") on the
> solution-contract base (t-oeq-solution-contract-1/run-001, schema 0.3): every
> part enters with explicit `solution_status` — honest `missing` for this lane
> until its authored wave (S-L5; nothing fabricated).
> **This file re-lands the lane in Wave D (T-OEQ-IAL-PHYSICS-1, RUN-004,
> 2026-11-14).** The RUN-001/Wave-A artifacts of record were lost in the
> 2026-11-14 sandbox recycle (the environment restored /home/z/my-project from
> its last committed state; the lane content and the Wave-B/C outputs were
> never committed). Everything below was re-derived from the byte-identical
> staging layers (sha256-verified against the archive manifests, G0) and the
> session record; the rebuild is disclosed per run in the receipts of record.

## Verdict (Wave D, RUN-004)

**14 of 27 staged slices convert end-to-end GREEN** (G0-G7 all PASS, negative
controls 9/9 DETECTED each, G3 10/10 MCQ detection AND keying on every green
slice — the F-IAL-4 calibration of record holds corpus-wide on the tranche);
**1 RED (2019-10: the F41 image-only-page class, pages 8+27 rasterized in the
archive scan — Q13 loses parts, Σ 5/11; the OCR source layer is the remedy)**;
**12 fail-closed to the review queue** (their staged layers carry broken-symbol
classes whose per-line render adjudication is owed: the polysemous cid-0x1F
operator class beyond the evidenced contexts, deep-column table fragments, and
the 01A Answer-Book doubled-page census). No slice is served from an
unadjudicated layer; nothing is silently interpreted.

- Staging census of record: 27 slices (23 WPH11-01 series incl. the manifest-defective
  `None` slice + 3 WPH11-01A Answer-Book variants), each with qp.pdf+ms.pdf
  (sha256-pinned) and pdftotext -layout text layers.
- Repair law (F48/F52): the -29 ASCII shift class + custom-cmap glyph slots,
  decoded via the render-evidenced class map; per-line sha1-guarded rules in
  `scripts/official_examq_text_repairs.json` (keys = the exact staged file
  names, the staging_prefixed law); 341 rules of record across 17 slices +
  the 2020 radical-row restorations (the F52 ∠-precedent class).
- The cid-0x1F operator class is POLYSEMOUS across SymbolMT subsets
  ('−' radical options / '+' the printed suvat law / '×' weight rows / 'Δ'
  formula-sheet deltas): adjudicated per line via CONTEXT_GLYPHS with the
  evidence of record; un-ruled contexts fail closed.
- G3 (F-IAL-4): the Section A laws of record — article-A stems cannot hijack
  the option run (last-complete-run law), bare-label rows (graph/diagram
  options), whole-label-strip rows (strict A-D sequence), stacked-fraction
  content tolerance, inverted positives ('X is the only correct answer').
- G6: no IAL SME spec-point registry joined in this wave — documented gap,
  all parts honest pending-llm (the 4MB1 no-registry posture).
- G7: solution contract 0.3 — authored_verified 0, honest `missing` per part,
  official_mark_scheme evidence preserved, mark_points sum law intact.

## Open work (pick up from here)

1. **Wave E — the render-adjudication queue**: the 12 fail-closed slices
   (2024-01, 2024-06, 2024-10, 2025-01, 2025-06, 2025-10, 2026-01, 2026-06,
   the three 01A variants, None) + the residual 2019-10 G1 class. Each slice's
   fail-closed receipt names its unmapped contexts; the F48 renders decide.
2. **2019-10 OCR source layer** (F41/F101 remedy) for pages 8 + 27.
3. **The 01A Answer-Book structural decision**: its staged text layer doubles
   every page (2-up extraction); either a source-layer re-extraction or a
   per-page dedupe law with render evidence.
4. **Spec-point registry join** (G6): the SME ial-physics-19 corpus exists
   upstream; the spec-labels wave follows the IGCSE pattern.
5. **The authored wave** (S-L5): 0/280 parts authored; honest `missing` until then.
