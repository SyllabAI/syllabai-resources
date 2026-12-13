# LEDGER — Official-ExamQuestion improvement ledger

> Append-only. One entry per distinct cross-series pattern, in discovery order.
> Each finding is: diagnosed at raw-text level → fixed generically → guarded by a
> canary in `CANARIES.json` → whole-corpus re-run. New agents: read this before
> changing any regex; every entry is a scar someone already earned.

| id | date | series | finding (what defeated the parser/gate) | fix | canary |
|----|------|--------|------------------------------------------|-----|--------|
| F1 | 2026-10 (multi-series wave) | 2019-06 | question start lines are indented; QSTART assumed column 0 | QSTART_RE allows leading whitespace | corpus: 2019-06 questions segmented |
| F2 | 2026-10 (multi-series wave) | 2019-06 | 8 rasterized (image-only) pages in the archive PDF; 6 content pages lost — Q7 gone entirely, Q1/Q11/Q12/Q15 partial | image-only page census + defect attribution + G1 REVIEW path; nothing invented to fill gaps | 2019-06: G1=REVIEW, marks=104/110, Q7 attributed |
| F3 | 2026-10 (multi-series wave) | 2019-06 | Q7's footer absent from the PDF text layer (rasterized with the page) | footer census detects the gap; review item names the lost pages | same as F2 |
| F4 | 2026-10 (multi-series wave) | 2019-06 | early 4CH1 format prints 15 questions, not 10 | per-series question-count registry `EXPECT_QUESTIONS`; paper invariant stays 110 marks | registry now covers all 16 series |
| F5 | 2026-10 (multi-series wave) | 2020-11 vs 2020-01 | MS note phrasing differs: 'is not correct' vs 'is incorrect' | unified note filter covering both | 2020-01 canary (below) |
| F6 | 2026-10 (multi-series wave) | 2020-01 | MS marker column drifts one row early in Q7(a); note rows leak into adjacent entries; naive keying emits C for 7(a)(iii) where printed notes prove A | key only when exactly ONE distinct candidate; ambiguous → human review | **2020-01 7(a)(iii) must stay unkeyed; G3=FAIL is the correct state** |
| F7 | 2026-10 (multi-series wave) | 2019-06 | MS sub-letters printed bare without parentheses ('b   they have...') | MS_BARE_LETTER_RE with branch precedence over the catch-all row regex | 2019-06 G5 REVIEW unchanged (damage-linked) |
| F8 | 2026-10 (multi-series wave) | 2019-06/2020-01 | three 'DO NOT WRITE IN THIS AREA' phrases share one extracted line | phrase-level substitution instead of whole-line filter | corpus-wide G2 verbatim |
| F9 | 2026-10 (multi-series wave) | 2019-06 | damaged Q1 region begins with a part marker '(c) ...' as line 0 | segment_question classifies line 0 instead of forcing it into the stem | 2019-06 Q1 partial-loss attribution |
| F10 | 2026-10 (multi-series wave) | 2020-01 | marker-only MS row carries a trailing marks digit ('(iii)   1') gluing to the answer | strip leading marks digit only when followed by a choice letter | 2020-01 G3 refusal intact |
| F11 | 2026-10 (batch wave) | 2023-06 | MS continuation rows indented 11+ spaces; marker-row regex allowed `^ {0,10}` — every roman part after the first became unlinkable (G5 76%, 13 unmatched) | indent allowance widened to `^ {0,20}` in MS_ROW_RE / MS_BARE_LETTER_RE | 2023-06: G5=PASS, 55/55 linkage |
| F12 | 2026-10 (batch wave) | 2021-01 + 2021+ style | MCQ keys phrased '<L> is the correct answer because…' with rebuttals '<L> is not THE correct answer because…' — the inserted 'the' defeated the note filter; all four letters became candidates; guard refused every key (G3 FAIL on 6 series) | positive-statement keying ('<L> is (the) correct' is authoritative) + note filter extended to 'is not the correct' | 2020-11 6/6 keyed (its affirmative 'D Group 0 is correct…' rows must not be mistaken for notes) |
| F13 | 2026-10 (batch wave) | 2026-06 | manifest schema drift in gap-fill-wave manifests: `series.printed`, `series.source`, `variant.official_code` absent → converter crashed in G0 instead of flagging | manifest reads use `.get()` with explicit 'absent in manifest schema v2' annotation in the G0 receipt | 2026-06: G0=PASS with schema-v2 annotation |
| F14 | 2026-10 (batch wave) | 2023-06/2025-06/2025-11/2026-06 | rebuttal-style MCQ MS: explicit rebuttal for every wrong option ('A is incorrect…', 'B the charges are incorrect', 'B is X incorrect' [sic], '<L> (answer)' cells, glued 'B4' answer+digit cells) — single-candidate logic insufficient | elimination keying: the sole un-rebutted option is keyed only when corroborated by exactly one answer row; anything else stays unkeyed | 2023-06 9(a)(i)=B; 2025-06 4(a)(ii)=B, 6(b)=A; 2025-11 3(a)(ii)=A; 2026-06 1(a)=D, 1(b)=B |
| F15 | 2026-10 (verification wave) | all (tooling) | clean-checkout run of `run_all.sh`: converter/cross-diff/report wrote to hardcoded `/home/z/my-project/download/...` mirror instead of the checkout — canaries then verified the *committed* copies, not the regenerated ones (silent no-op on the original machine; crash on any other). Golden-master parity was perfect (56 files byte-identical mod `generated_utc`), proving the corpus is reproducible even though the plumbing was not portable | all output roots derived from `Path(__file__)`; staging via `EXAMQ_UPLOAD_DIR` env override; spec registry read from the repo tree (canonical) with staged-copy fallback; `CONVERTER_VERSION` 0.4 | C12-no-hardcoded-output-root |
| F16 | 2026-10 (verification wave) | all (tooling) | `run_all.sh` hard-required `upload/pp-tree.json` (never documented how to obtain it — cold start impossible). Related hazard found while building the clean checkout: the recursive `git/trees` API TRUNCATES on this repo (~39k entries, `truncated: true`) and silently omitted the whole `scripts/` subtree | `run_all.sh` self-bootstraps the series index via one contents-API call on the 4CH1 series dir when `pp-tree.json` is absent; contents API is truncation-proof | operational: cold-start run with an empty staging dir must go green end-to-end |
| F17 | 2026-10 (reveal+crop wave) | all (tooling) | PyMuPDF `Rect` defines `__or__` but NOT `__ior__`: the crop pass's `hit \|= b` re-bound a new local object and the union never landed in the cluster list — every intersecting seed was silently DROPPED, so tables/graphs fragmented into sub-minimum slivers and whole pages yielded zero clusters | union re-bound into the list explicitly (`merged[i] = merged[i] \| b`); caught by rendering page 3 of 2024-06 (the Q1(a) table produced no crop) | C14-figure-crops (crop count floor + file existence) |

| F18 | 2026-10 (eyeball wave) | 2019-06 (+ all PMT-striped archives) | two independent cluster-detection defects: (a) full-height margin-stripe IMAGES (x1=57 — past the 45pt margin rule) acted as merge bridges chaining border rules + answer rules + tables into one page-sized mega-cluster, which the 0.80 full-page filter then discarded — table pages produced ZERO clusters (2019-06 p7 Property table, p14 Halon 1301 formula); (b) footer-barcode clusters (y0 ≥ ph−80) were croppable, so 13(b)(i)/(ii) 'on the grid in part (a)' anchored the page FOOTER | (a) furniture rule: images with h ≥ 0.5·ph and w ≤ 60 are margin stripes; (b) post-merge footer-band filter y0 ≥ ph−80 | C21 (3(d)(ii) Property table crop), C15 |
| F18b | 2026-10 (eyeball wave) | 2019-06/2021-06/2022-01/2023-01/2025-11/2026-06 | 38-char page-anchor fragments COLLIDE across questions with identical opening wording ('The diagram shows the displayed formula…' opens both Q8(c) and Q9(b)) — Q9(b) anchored to p13 while its figure prints on p14; 6 more parts carried drifted anchors | progressive-length anchoring: the shortest fragment (38/60/90/110) matching EXACTLY ONE page wins; short problem_md no longer skipped | parity shifts (7 verified): 2019-06 9(b) 13→14, 2021-06 8(b)(ii) 14→19, 2022-01 9(b) 21→23, 2023-01 3(b)(iii) 5→7, 2025-11 9(a) 21→22, 2026-06 9(a)(ii) 21→24, 2021-01 11(b)(iv) 35→36 |
| F19 | 2026-10 (eyeball wave) | 2020-11/2023-11/2024-11/2025-11/2026-06 | figure-mention keyword matched NON-figural phrases: 'Periodic Table', 'Draw a dot-and-cross diagram', 'Sketch a labelled diagram', 'You may use a diagram', 'piece of apparatus', 'set up the apparatus' — 9 spurious crop-required stubs entered the review queue | figure_mentions() suppresses a noun only when EVERY occurrence sits in a non-figural phrase; scaffold exception: 'Draw a dot-and-cross diagram' followed by printed element tokens ('H C Cl H H', 'N N') keeps its stub; G4 dangling check uses the same semantics | C16 (2020-11 5(a) has no assets) |
| F20 | 2026-10 (eyeball wave) | 2021-01 + corpus-wide | backward figure references ('Use the graph to…', 'Explain the trend shown by the graph.') re-anchored with nearest-below on the part's OWN page — 10(a)(iii) cropped the 10(b) isomers diagram; 13(b)(i)/(ii) 'on the grid in part (a)' cropped the page footer | resolution order: explicit 'in part (x)' back-ref → stem/group-stem figure (F21) → sibling crop of the same figure class → adjacent page (F23) → own-page rescue (review-flagged) → honest stub; directional noun anchors (instructions point DOWN, 'on/from/in the X' references point UP) | C15 (13(b)(i) shared→13(a)(i)), C18 (10(a)(iii) shared→stem graph, not the isomers) |
| F21 | 2026-10 (eyeball wave) | 2024-11/2022-01/2021-01/2020-11 + corpus-wide | figures introduced by QUESTION/GROUP STEMS ('The table gives the student's results.', 'A student uses this apparatus…', 'The graph shows…') were never cropped — the pass only anchored from part text, so every referencing part stubbed (2024-11 7(c), 2(c); 2022-01 9(c)(iii)/(iv); 2021-01 11(b)(iii)) | lazy per-(question, group, noun) stem-figure crops: intro sentence → its page → nearest cluster below → one stem asset shared by all referencing parts; stem sentences may glue into sibling parts' problem_md (scanned too) | C17 (7(c) shares asset_7_c_table_stem) |
| F22 | 2026-10 (eyeball wave) | 2025-06/2025-11/2026-06/2019-06 | crop rectangles absorbed neighbouring TEXT: (a) the +16pt label ring swallowed instruction lines ('ake sure that the two lines cross.'), mark tags '(2)', the part's own question line, and — on 2025-06/2019-06 — WHOLE-PAGE text blocks that PyMuPDF returns as one giant block; (b) '(Total for Question 3 = 6 marks)' rode in with the dotted answer-line block | foreign-text exclusion: blocks outside the pre-expansion rect that match part-marker / mark-tag / total-for-question / dot-run patterns or contain the part's own text are never absorbed; blocks must also sit within the ring inflated by 66pt (kills whole-page blocks) | eyeball re-pass on all flagged crops |
| F23 | 2026-10 (eyeball wave) | 2025-11/2022-01/2021-01 | figures printed on the page ADJACENT to the referencing part (grid on p9 for parts on p8; gas-tube diagram on p8 referenced from p9) produced stubs — own-page-only anchoring cannot see across the page break | adjacent-page pass: stem/class-noun sentence anchored on pg±1; a page with exactly ONE unclaimed figure is taken (review-flagged), multi-figure pages are never guessed; question-scoped claims (F24) prevent cross-question theft | C20 (2025-11 3(c)(i) crops the p9 grid) |
| F24 | 2026-10 (eyeball wave) | 2021-01/2025-06 (tooling) | cluster claims were per-PAGE sets: a part of question N could claim (and mis-crop) a figure belonging to question N+1 sharing the page, starving the real owner | claims keyed (page, cluster) → question number; same-question reuse = shared reference (review-flagged), cross-question claims invisible; directional noun anchors stop 'The box gives… Complete the table' parts picking the box instead of the table | eyeball: 2021-01 1(a)/5(a)/6(a), 2024-11 1(a) tables resolve to their own tables |

| F25 | 2026-10 (Task 9 wave) | 2022-06/2021-01/2025-06/2023-06/2022-06 | adjacent-page pass too permissive: (a) 2-word fallback anchors matched unrelated lines ('The student' on p14 for a stem printed on p15) — 2022-06 6(c)(i) 'grid' cropped the p14 results TABLE; (b) the single-unclaimed-cluster rule grabbed reference pages — the printed Periodic Table was cropped for 2021-01 1(a) AND 2025-06 1(b); (c) numbered figures ('table 1') went cross-page before trying their own page — 2022-06 4(b) 'table 1' cropped the p8 stem apparatus | resolution order rebuild: numbered mentions anchor own-page first (per NOUN, not per part); own-page rescue (both noun directions) runs before adjacent; adjacent requires a >= 4-word prefix hit and is plot-class-guarded; single-cluster fallback removed; question-scoped plot fallback (exactly one low-cov unclaimed cluster within p±1) claims grids printed beside parts that never name them | C20 updated (2025-11 3(c)(i) still crops the p9 grid via the >=4-word stem anchor), plus eyeball: 2022-06 4(b)/6(b)(iii)/6(c)(i), 2021-01 1(a), 2025-06 1(b), 2023-06 10(a)(ii) |
| F26 | 2026-10 (Task 9 wave) | 2020-01/2022-06 | directional heuristics blind inside forward sentences: 'Plot the data values FROM the table on the grid' anchored the table mention at the grid below (9(d)(i) emitted a duplicate of the grid as its 'table' asset); 'The syringe IN the diagram shows…' was classed as a fresh introduction and anchored at Table 1 below (4(b)) | (a) a noun whose head ends 'from the/this/…' points UP even inside a forward sentence; (b) INTRO_RE matches are context-guarded: an intro noun preceded by a possessive preposition ('in the diagram shows') is a REFERENCE; (c) the part-start below-anchor is only used when the noun phrase itself gives no evidence (never overrides a directional noun anchor) | eyeball: 2020-01 9(d)(i) table = shared ref to asset_9_d_table_stem (p24), 2022-06 4(b) diagram = shared ref to the p8 stem apparatus |
| F27 | 2026-10 (Task 9 wave) | 2020-11/2024-11 | (a) callout labels extending >66pt from a drawing ('sodium thiosulfate solution', 'paper with cross drawn on it') were rejected by the contain ring — the 7(b) apparatus crop clipped both labels mid-word; (b) paired figures (Mg + Cl atom dot-diagrams, solid/liquid/gas boxes row) stayed separate clusters, so the mention cropped only the nearer half (2024-11 6(b) cropped the chlorine atom only); (c) the crop rect sliced through the stem caption line, rendering clipped text | (a) callout side-pass: short (<=34pt tall), unpunctuated, <=8-word blocks vertically inside the figure span are absorbed up to 130pt away; (b) same-row merge: y-overlap >= 60%, x-gap <= 90pt, combined width <= 0.85 page → one cluster; (c) never slice a text block: a short block >= 40% inside the final rect is absorbed whole | eyeball: 2020-11 7(b) apparatus complete with all labels; 2024-11 6(b) shows BOTH atoms; 2024-11 1(b)(i) shows all three boxes |
| F28 | 2026-10 (Task 9 wave) | 2020-01/2020-11/2021-01/2021-11 | same-question cluster reuse re-RENDERED the cluster to a second file: byte-identical twin PNGs with `shared: true, ref_part: null` — a schema violation of the AGENTS.md shared-ref semantics (render the referenced path, do not expect a second file) | claimed_asset map (page, cluster) → owning asset; every reuse path (own_page_pick scored/single, stem_figure, plot fallback) returns a share_ref to the existing crop instead of rendering; twin files pruned as orphans | C22 + corpus stats: 57 shared refs carry ref_part; no twin files remain |
| F29 | 2026-10 (Task 9 wave) | corpus-wide | eyeball verdicts had no durable home: converter confidence flags regressed on every re-run ('re-flag after any converter change' left accepted crops flagged forever), and hand-editing validation-report.json would be overwritten by the next run | CROP-REVIEW.json verdict ledger (schema syllabai.crop-review/0.1): 'accepted' entries clear `review` and set `review_verdict` on every re-run, applied AFTER all confidence overrides (render_crop-time clearing was clobbered by force_review/stem/adjacent flags); new assets keep their converter flags | C22-crop-review-ledger (both directions: ledger→asset exists, asset verdict→ledger accepted) |
| F30 | 2026-10 (Task 9 wave) | 2022-06/2023-06 | class-blind geometry: a plotting surface and a data table are both 'clusters', so (a) the 2025-11 3(c)(i) 'grid' mention (text ABOVE, grid on the NEXT page) scored the p8 data table (coverage 0.398) via the above-anchor; (b) 2022-06 6(b)(iii) 'graph' anchored by the question stem on p13 cropped the apparatus (coverage 0.207) | plot-class coverage guard: a candidate with text_coverage > 0.30 is never a plotting surface (every verified plot crop is <= 0.05) in own_page_pick; the adjacent pass applies the same guard (> 0.15) for stem-anchored picks | eyeball: 2025-11 3(c)(i) = the p9 grid via the question-scoped plot fallback; 2022-06 6(b)(iii) = the p14 grid |
| F31 | 2026-10 (Task 9 wave) | 2020-11 (seed audit) | four of the six v0.5 demo seeds were mis-assigned against the spec registry: 4(c)(ii) is an Mr calculation (seeded 1.25 = write equations), 8(c)(ii) a molar enthalpy calc (seeded 3.9 = measuring rates), 10(b) an empirical-formula determination (seeded 1.31 = formulae by experiment), 1(b)(i) the noble-gas group (seeded 1.20 = metal/non-metal classification) | seeds corrected to 1.26 / 3.4 / 1.33 / 1.24; G6 continues to validate registry membership | G6 + registry cross-check (all 1,180 wave codes validate; 0 invalid) |

| F32 | 2026-10 (wave-10 stub sweep) | 2024-11 + corpus-wide | (a) the stub verdict had no vocabulary: crop-required stubs could never be cleared, so eyeballed honest stubs stayed flagged forever; (b) rule 0 stubbed every dot-and-cross prompt whose text ends in the element-letter signature — but 2024-11 6(c)(i) prints a DRAWN scaffold (N circle + three overlapping H circles as vector art) | (a) `stub-accepted` verdict kind: clears review on crop-required stubs, C22 enforces accepted↔crop / stub-accepted↔crop-required both ways; (b) `drawn_scaffold_below`: a substantial non-furniture vector drawing at/below the instruction un-stubs the prompt and lets the normal anchoring path crop it (fail-closed: unanchorable → stub) | C24 (6(c)(i) = real crop on p19); 6 stub-accepted verdicts |
| F33 | 2026-10 (wave-10 stub sweep) | 2024-11/2023-01 (silent, unflagged) | instruction-below-figure: 'Complete the table' printed BELOW the table picked the nearest cluster below the instruction — 2024-11 6(a)(i) cropped the NEXT part's Mg/Cl electron diagram (cov 0.108, never flagged) and the real formulae table was never cropped; 6(b) then rode the wrong owner's file; 2023-01 1(b) 'table' shared 1(a)(i)'s diagram the same way | forward-branch stem-first promotion (4a-pre): the part's OWN group/question stem naming the noun's class on the part's page resolves before the below-pick, gated by (1) INTRO_RE on the part text (2019-06 3(d)(ii) 'The table lists…' introduces its own figure) and (2) all-down noun anchors (2025-06 1(a) 'Label … on the diagram' references up); stem_figure gained own_group_only/same_page strictness so sibling sentences cannot hijack (the first F33 draft's 6(c)(i) defect) | C23 (6(a)(i) = asset_6_a_table_stem, distinct from 6(b)); 2023-01 1(a)(i)/1(b) re-bound to the three-box row / changes-of-state table |

## Wave summaries

- **Wave 1 — prototype (2020-11 baseline)**: converter + gates G0–G6 + negative controls built; 7 iterations; NC 3/3.
- **Wave 2 — multi-series generalization (6 series)**: F1–F10; 2019-06 archive damage honestly attributed; 2024-06 cross-diff 55/55 vs repo parsed layer.
- **Wave 3 — full-corpus batch (16 series, this run)**: F11–F14; 14/16 full PASS; 169 questions; 930 parts; 1754/1760 marks; cross-diff 161/161 on all three series with a parsed layer (2024-06, 2025-06, 2026-06).
- **Wave 4 — clean-checkout verification (this run)**: kit proven reproducible from `main` (parity 56/56 mod timestamps) but not portable (F15) nor cold-startable (F16); both fixed, C12 added, converter bumped to 0.4, full corpus re-run green from an empty staging dir.
- **Wave 7 — verdict ledger + spec-tagging waves (this run)**: the 24 v0.6 still-tagged crops were re-eyeballed (14 accepted as-is, 10 defective) and their verdicts persisted in CROP-REVIEW.json (F29); the 10 defects drove F25–F30 (resolution-order rebuild, directional nouns, callout labels, paired-figure merge, wrong-class guards, shared-ref dedup). Corpus: 135 crop assets (57 shared refs), 7 honest stubs, 0 twin files, extraction parity 930/930 vs v0.6. Spec-tagging waves then labelled 922 parts across 16 series (1,180 registry-valid codes; 927/930 parts tagged, 3 honest pending-llm) — unlocking learner-model ingestion of the official problem set. Canaries C22 added; floor 0.7.
- **Wave 6 — crop review + serving semantics (this run)**: the 10 review-flagged v0.5 crops and all 32 pending stubs were eyeballed against rendered source pages (every flagged PNG + every stub's page). Verdicts drove F18–F24: footer/stripe furniture filters, anchor disambiguation, mention semantics, anaphora resolution (back-refs, stem figures, sibling shares), foreign-text exclusion, adjacent-page continuation figures, question-scoped claims. Corpus after the wave: 134 crop assets (52 shared references — anaphoric parts no longer duplicate PNGs), 8 honest stubs (dot-and-cross prompts whose scaffolds are text-only, plus 2022-06 6(b)(iii) where the plotted grid cannot be attributed without guessing), 24 review-flagged crops queued for human eyes. 7 source_page anchors disambiguated (each independently verified). Parity vs v0.5: extraction fields byte-identical in all 16 series; gate matrix unchanged (2019-06 G1/G5 REVIEW, 2020-01 G3 honest FAIL). Canaries C15–C21 added; floor 0.6.
- **Wave 8 — wave-10 stub sweep (this run)**: every remaining review-flagged item
  eyeballed against its source page; the "17 new flags" the queue was believed to
  hold reconciled to 7 crop-required stubs (v0.7 AGENTS.md had a mid-wave count).
  6 stub-accepted + 1 accepted (2024-11 6(c)(i), which F32 turned into a real
  crop). F32/F33 fixes surfaced two SILENT mis-bindings on main (2024-11 6(a)(i)
  table→diagram, 2023-01 1(b) table→diagram) — both fixed and canary-pinned.
  Corpus: 0 review flags; 25 ledger verdicts; 24 canaries; 930/930 extraction
  parity vs v0.7; gate matrix unchanged.
- **Wave 5 — render-reveal + Smart Mark (this run)**: v0.5 additive layer — `solution_md` + `mark_points[]` on all 895 linked parts (347 atomic M1..Mn splits; G7 proves coverage + sum invariant; MS marks-column census agrees with QP marks everywhere except known marker-drift layout cases, e.g. 2024-06 3(c) where the (d) row's digit prints inside the (c) block), and the figure crop pass (F17): 126/158 stubs cropped at 150 dpi (14 shared sibling figures, 10 review-flagged), 32 honestly pending (blank-to-complete diagrams like 2024-06 7(b) dot-and-cross, rasterized 2019-06 pages). Parity vs v0.4: extraction fields byte-identical, every gate state preserved. Canaries C13/C14 added; floor 0.5.

## Entry format (append below; never rewrite history)

    | F<max+1> | <date> | <series> | <finding — what defeated the parser/gate, at raw-text level> | <generic fix> | <canary id / new canary added> |
| F34 | 2026-10-21 (2C enablement wave; operator GO ruling trace 1a15ebd93809a525) | corpus-wide (variant layer) | the converter hard-coded the 1C variant everywhere: staging filenames (official-4CH1-1C-*), the manifest name (manifest-<series>-1C.yaml), PAPER_TOTAL=110, the per-series question-count registry, the output dir (4CH1-1C), and the report/canary/cross-diff tooling — the GO'd 2C tranche (ADR-037 GO ruling, 38-paper schedule) could not run at all | generic --paper parametrization: PAPER_TOTALS {1C:110, 2C:70} + per-paper EXPECT_QUESTIONS (2C counts footer-verified 16/16 series: 8/7×13/6, Σ=70 every series); paths_for(series, paper) with paper-suffixed staging names (legacy 1C .txt names still honored); G0 now also asserts manifest paper_number_variant == requested paper; run_all.sh loops papers; report auto-discovers 4CH1-* slices; canary checker paper-aware (per-series canaries carry optional "paper", default 1C; corpus loops cover every variant; CROP-REVIEW ledger keys stay bare-<series> for 1C and use <series>:<paper> for new variants); cross_diff --paper (parsed/ layer is 1C-only today — 2C SKIPs honestly) | C25 (2C slice count), C26 (2C G1 @70 marks); 1C extraction parity 930/930, gate matrix unchanged |
| F35 | 2026-10-21 (2C enablement wave) | 2022-06 2C (then 2022-01 1C regression during verification) | MS content rows can BEGIN with short numerals: the 5(a)(i) Mr working '12   1   16' (relative atomic masses, ≤20-space indent) matched MS_ROW_RE's optional leading qn group and hijacked cur_q 5->12 — every later Q5 marker row inherited question 12, Q5(b)-(d) went unlinkable (G5 79%); conversely, the first guard draft (strict +1 sequence) stalled on the 2022-01 PMT front-matter blurb '70 countries, in 100 languages' (numeral 70 accepted as first question, real markers 1..11 rejected forever, G5 0/65) and broke 2019-06's damaged sequence (rasterized Q10; bare-letter rows '11 a calculate moles…' legitimately skip) | a numeral is a question-number marker when EITHER (a) the same row carries letter/roman marker evidence — evidence wins because damaged papers skip numbers — OR (b) it advances the strict sequence (bootstrap at question 1, then +1 or same-question re-print); numeral-only rows that skip are content | C25/C26 hold; 2022-06 2C G5 39/39 (100%); 2022-01 1C restored to all-PASS; 2019-06 1C back to the shipped 32/53 REVIEW; cross-diff 161/161 |
| F36 | 2026-10-21 (2C enablement wave) | 2021-11 2C | sentence-form MCQ positives: the MS opens with 'The only correct answer is D as francium is the most reactive…' — the F12 pattern ('<L> is (the) correct') misses that word order and F14 elimination keying cannot corroborate because sentence-style 2C entries carry no '<L> <text>' answer rows, so the key was refused (G3 FAIL, 1(e) unkeyed) | positive-statement keying extended to the 'correct answer is <L>' sentence family (guarded against 'answer is not <L>'); still subject to the single-distinct-positive rule, so ambiguous entries keep refusing | C27 (2021-11 2C 1(e) keyed D); 2020-01 7(a)(iii) canary still refuses (C1/C2) |
| F37 | 2026-10-21 (MCQ-key adjudication wave) | 2020-01 1C | the PRINTED Jan 2020 MS itself misplaces the Q7(a) answer rows: (ii)'s answer block ('C chlorine (as it is pale green)' + A/B/D darker-colour rebuttals) prints under (iii), a stray (i) rebuttal ('D is incorrect as iodine is a solid') prints under (ii), and the (iii) 'least reactive' block follows — so positional linkage found no answer row for (ii) and smeared (ii)+(iii) rows into (iii)'s entry (the F6 honest refusal that G3 pinned as FAIL) | human-adjudicated key ledger `MCQ-KEYS.json` (schema syllabai.mcq-keys/0.1): rendered MS p12 viewed, keys decided from QP stem + printed rebuttal pairing + Group-7 chemistry — 7(a)(ii)=C chlorine, 7(a)(iii)=A astatine, 7(a)(i) block completed with its misplaced rebuttal; converter applies the ledger (key + corrected verbatim MS rows) BEFORE build_solution so solution_md/mark_points/choices all derive from the adjudicated block; printed typo 'C is incorrect as iodine is dark grey' corrected to D (iodine IS option D; a MS cannot rebut its own key), verbatim preserved in the ledger | C28 (7(a)(ii)=C), C30 (7(a)(iii)=A), C29 (G3 PASS — the old C1/C2 FAIL pins retired), C31 (ledger↔corpus bidirectional) |
| F38 | 2026-10-21 (spec-tag completion wave) | 2019-06 5(a), 2020-01 10(c)(ii), 2022-01 3(b)(iv) (1C) | the 3 pending-llm 1C parts have NO clean spec point: the published 4CH1 specification itself gives no numbered point for gas density / properties of hydrogen (airship question), for industrial nitrogen chemistry / recycling a process stream (Ostwald-style nitric acid question), or for hazard/safety precautions (safety appears only as the un-numbered practical-work statement) — verified against the official spec PDF (density: 0 hits; Ostwald/Haber: 0 hits; safety: only the general statement) | terminal `no-spec-point` tagging state: the decision + per-part spec-PDF evidence documented in the series spec-labels files (`no_spec_point` map); converter emits the state instead of pending-llm; on the spec-labelled 1C tranche pending-llm becomes a must-not-persist state (coverage stays 927/930 tagged by design — a wrong code would corrupt learner-model mastery attribution); 2C keeps its honest pending-llm until its first wave | C32 (1C: 0 pending-llm; no-spec-point ↔ labels-file entries bidirectional; entries resolve to real parts and carry no codes) |

| F41 | 2026-10-22 (rasterization re-capture wave) | 2019-06 1C QP pages 4/12/16/18/20/26 (144-dpi archive scan; Q7 lost entirely, Q1/Q11/Q12/Q13/Q15 heads lost; G1 honest REVIEW 104/110 since the multi-series wave) | the archive scan's image-only pages carry no text layer, so pdftotext cannot see Q7 or the heads of Q1/Q11/Q12/Q13/Q15; the pipeline honestly REVIEWed the damage instead of inventing content | OCR source-layer path, fail-closed end to end: staged `UPLOAD/ocr/<series>-<paper>/qp-pNN.txt` (prepared page texts) + `ocr-pages.json` manifest pinning sha256 + tool + corrections per page; the converter verifies every sha and the source-PDF sha before use (mismatch aborts), splices the prepared text into page_norm so mentions anchor with page attribution, excludes recovered pages from the G1 image-only defect attribution, and emits `ocr_pages` receipts; page texts are agent transcriptions from the 600-dpi render cross-checked against the tesseract 5.5.0 draft and, where noted, the MS text layer (equation subscripts CH4/2O2/CO2/2H2O + table values 20.0/14.2 are below the 144-dpi OCR floor — transcribed with dual-source evidence and pinned by canaries C49-C51); prep committed as `scripts/prep_ocr_layer_2019.py` (deterministic, idempotent: regenerates the staged qp.txt from the archive PDF and re-splices) | C4 retired -> C4-archive-damage-repaired (G1 PASS 110/110); C48 receipts; C49 Q7 stem; C50 equation; C51 table values |
| F42 | 2026-10-22 (rasterization re-capture wave) | 2019-06 1C MS: 21 parts whose answers print as early-format bare marker rows — `d   i` (bare letter + bare roman: 3(d)(i), 13(b)(i), 14(f)(i), 15(b)(i)), `   ii` (bare roman continuation: 3(d)(ii), 5(c)(ii), 6(b)(ii), 8(c)(ii), 10(a)(ii), 13(b)(ii), 14(f)(ii)), glued `10ai`/`bi` (10(a)(i), 10(b)(i)), end-of-line bare letter with an image answer cell (9(b) dot-and-cross), and indent-0 bare roman after a page break (11(b)(iii)) — plus one unit fragment `(g)` in the answer column that MS_MARKER_ONLY read as a letter marker and re-pointed the marker state | the 2019-06 MS predates the parenthesised marker convention; all four bare shapes fell to content, 21 parts stayed unmatched (G5 60%), and the pre-existing `(g)` hijack became load-bearing once roman continuation rows needed the correct letter context | generic fixes, all gated: (1) marker-column indent gate (<=12) on every marker-row regex — marker rows live in the marker column, answer-column fragments like `(g)` are content; (2) MS_BARE_LETTER_ROMAN_RE (letter + spaces + bare roman), MS_GLUED_MARKER_RE (unspaced qn+letter+roman / letter+roman, letter-ascending gate), MS_BARE_ROMAN_RE (indent 0-12, ascending-sequence gate: the roman must be exactly the next one for the (question, letter) — content tokens can never hijack); (3) end-of-line lookahead on MS_BARE_LETTER_RE (9(b) opens its entry, solution = the printed notes block); (4) a rest that is ONLY a marks-column digit opens a marker-only entry (3(d)(ii)'s digit must not become its answer); (5) repeated MS page-table headers are furniture (a marker row near a page break no longer inherits `Question / Answer Notes Marks / number` as its solution); (6) question-level-roman lookup fallback (exactly-one-letter rule). Damage-repair renumber: 11(iii)->11(b)(iii), 15(i..iii)->15(b)(i..iii) — the recovered group headers restore the true nesting; spec-labels keys migrated. G5: 32/53 (60%) -> 63/64 (98%); the one residual unmatched is 3(d)(ii), whose MS answer cell is a printed IMAGE (eyeballed on the rendered MS page) — honest terminal state, pinned by C52 | C52 (3(d)(ii) honest state), C53 (7 parts linked + renumber pin); corpus-wide parity: the other 31 slices extraction-identical with identical G5 summaries |
| F43 | 2026-10-22 (rasterization re-capture wave — surfaced by the new G-E1 export gate) | corpus-wide (all 32 slices): 278 served solution blocks carried the repeated MS page-table header ('Question / Answer Notes Marks / number') inside solution_md / mark_points text — e.g. 2020-01 2C 1(c)(iii) served 'sulfur ALLOW S\nQuestion\nAnswer Notes Marks\nnumber' | the MS is one table and every printed page repeats its header; a marker row near a page break opened an entry that then swallowed the next page's header rows as content, and G5 never noticed because the linkage COUNTS were right — only the block contents were polluted. Found within hours of the G-E1 export gates existing: the gate's part-level bundle comparison flagged every one of the 278 blocks | repeated MS page-table headers are furniture (FURNITURE_LINE), so no entry can inherit them; the fix also shaved stray 'Additional guidance' header variants | C54 (solution_blocks_header_free, corpus-wide scan) |
| F41b | 2026-10-22 (same wave) | the v2 hub bundle of record carried the same 278-block pollution plus 10 mis-linked 2019-06 1C solution blocks (e.g. 1(c) served a protons/neutrons block that belongs to no 2019-06 1C part; 2(c) served a halogen-displacement block) — wrong ANSWERS served since the v0.6 wiring | the bundle was a palimpsest of sync generations and nothing ever deep-compared it against a fresh export until G-E1 | the wave-12 hub sync re-exports the whole official block under G-E1 with the frozen delta census (scripts/exporter-disclosures/2026-10-22-wave12.json); post-sync, G-E1's default zero-delta law holds | verified in the G-E1 census (16 re-linked + 10 mis-linked corrections on 2019-06 1C) |
| F44 | 2026-10-22 (exporter namespace-hardening follow-up) | the exporter of record (both the PR#31 v1 and the wave-12 G-E v2) emitted `topicSlug: 'official-past-papers'` on every official set, while the hub bundle of record carries the per-paper namespace (`topicSlug := the set's own slug` — v2 0776f8dea7, the run-003 shim-gate fix of record: one shared topicSlug with per-set restarting orders collided 12 base refs (35 duplicate emitted forms) and the frozen package-global seenRefs gate refused the bundle) | the G-E1 gate compared sets at PART level only; set-level identity fields (topicId/topicSlug/name/section/curriculum/source/schema/...) were an invisible blind spot, so the exporter of record would have silently reverted the namespace law on the very next bundle sync | exporter v3: (1) `topicSlug := the set's own slug`; (2) official-set detection by slug prefix (`is_official`) — the old `topicSlug=='official-past-papers'` filters silently selected ZERO sets after the namespace law landed, making G-E2 vacuous; (3) G-E1b identity closure: the 11 set-level identity fields must be byte-equal vs the bundle of record, with NO disclosure path (identity is a law, not a wave artifact — a real namespace change must land in the exporter of record and the bundle in the same reviewed PR) | negative control verified live: a bundle with one set reverted to the shared topicSlug is REFUSED by G-E1b; the wave-12 sync then ran 5/5 gates green (G-E3/G-E2/G-E1/G-E1b/G-E4) |
## Wave summaries (continued)

- **Wave 9 — 2C enablement (this run)**: the operator's GO ruling (ADR-037, trace
  1a15ebd93809a525) scheduled the remaining 4CH1 variants; the 2C tranche (16
  papers) is converted end-to-end by the same unchanged gate suite. Converter
  v0.8.0 = F34 (paper parametrization) + F35 (question-number marker discipline)
  + F36 (sentence-form positives). Corpus after the wave: **1C 169 Q / 930 parts /
  1754/1760 marks (unchanged; 14/16 all-PASS, honest 2019-06 REVIEW + 2020-01
  refusal)** + **2C 110 Q / 607 parts / 1120/1120 marks / 27/27 MCQs keyed /
  16/16 all-PASS** — 2C scans are cleaner than 1C (no rasterized pages). 27
  canaries hold; cross-diff 161/161 (1C parsed layer; 2C has no parsed layer
  yet — honest gap). 2C spec tagging: no labels authored yet, all 607 parts
  honestly `pending-llm`; 2C figure crops: 22 review-queue items awaiting
  eyeballs (first-pass converter flags, per the CROP-REVIEW protocol).
- **Wave 10 — MCQ-key adjudication + 1C spec-tag completion (this run, v0.8.1)**:
  the two 1C human-decision items left open since the multi-series wave are
  closed with rendered-page evidence. (1) The 2020-01 Q7(a) MCQ keys were
  adjudicated into MCQ-KEYS.json (F37) — the printed MS itself misplaces the
  answer rows, so the pipeline's honest refusal was correct and the fix is a
  durable human ledger, not a parser change; G3 for 2020-01 returns to PASS
  (1C fully keyed 58/58), and the C1/C2 refusal-state pins were replaced by
  adjudicated-state pins C28/C29/C30/C31. (2) The 3 pending-llm 1C parts were
  decided as terminal `no-spec-point` (F38) after verifying the official spec
  gives them no numbered point (C32). Parity vs v0.8.0: exactly 6 1C parts
  touched (3 MCQ parts in 2020-01, 3 tagging states), every 2C slice
  byte-identical; 30 canaries; all gates at their v0.8.0 states except
  2020-01 G3 FAIL→PASS.
| F39 | 2026-10-22 (2C wave: crop-eyeball + spec-labels + hub export) | corpus-wide (variant layer) | the F34 wave documented the `<series>:<paper>` CROP-REVIEW ledger keying convention (AGENTS.md + C22 both use it) but the converter's load site kept reading the bare `reviews[series]` map — non-1C verdict homes were silently never loaded, so 2C verdicts could never clear anything | load site paper-aware: 1C keeps the legacy bare `<series>` home, other variants read `<series>:<paper>`; C22 already enforced the documented convention in both directions, so the mismatch was invisible until the first non-1C verdict wave | C22 exercises the 2C homes for the first time (17 verdicts across 10 `<series>:2C` homes) |
| F40 | 2026-10-22 (2C wave) | 2C: 2021-11 5(c)/7(c), 2023-01 7(b)(i), 2024-11 5(b)(i), 2022-06 7(d)(i)/3(c), 2023-11 3(c)/7(d)(i), 2025-06 2(e), 2025-11 6(a)/6(b), 2019-06 5(c), 2022-01 6(a)(iii), 2026-06 4(c); 1C: 2021-01 1(b)-family, 2025-06 1(b)(ii)-family, 2022-01 3(b)(ii), 2021-11 11(b), 2023-06 8(c)(ii), 2022-06 10(c)(ii) | nine defect mechanisms behind the 22 first-pass 2C review items, each diagnosed at raw-text level: (a) adjacent_crop's whole-stem fallback anchored ANY stem text printed on the neighbour page, so create/data mentions ('Draw an energy level diagram', 'Complete the table') stole unrelated data figures (reactivity box, bond tables, burette diagram, stem apparatus); (b) noun_anchor_y direction heuristics missed two reference-up shapes ('the shape OF THE graph', 'the data/values IN THE table'); (c) stem linearizations glue displayed-formula glyph junk into the intro sentence ('...H O O H The table gives the bond energies.') so page_of_text/figure_anchor_y miss every page and the stem table is silently lost; (d) drawn-axis scaffolds (thin vertical Energy line + arrowhead, no cluster) fell to 'no croppable figure' stubs — and fitz treats the line's zero-width rect as EMPTY, collapsing expand_with_labels to just the absorbed 'Energy' label; (e) PUA furniture bullets glued to short problem_md poison every F18b page probe ('Explain the shape of the graph. \uf0a2...' → 0 hits → page None); (f) noun_anchor_y's pre-noun 6-word window is ambiguous for sentence-INITIAL nouns ('The table shows...' probes as bare 'the table' and lands on a LATER line below the figure); (g) 'apparatus in your answer' (student-provided) was unsuppressed, while the first suppression draft over-fired on 'use information from THE TABLE in your answer' (a printed-figure reference); (h) the printed MS sometimes sub-numbers a part the QP leaves undivided ('1 (b) (i)' for the QP's 1(b), Jan 2021 both papers) or sets romans in caps ('(II)', Summer 2025) — linkage missed both shapes and 1(b)(i)'s block swallowed (ii)'s rows | generic fixes, all fail-closed: (a) fallback survives only for DEFINITE references ('the diagram shows') and never for create/data-source mentions; (b) 'of the <noun>' and 'data/values in/on/from the <noun>' point UP; (c) stem probes retry from the noun phrase then bounded 10/6-word windows; (d) axis_scaffold_crop crops a substantial thin-vertical drawing below the instruction (min-stroke normalisation before union), gated to FORWARD draw/complete instructions with figure-class nouns; (e) PUA stripped from anchor probes only (verbatim problem_md untouched); (f) post-context probes (noun + following words, sentence-bounded) tried before the pre-noun window; (g) '<noun> in your answer' suppressed only for non-definite occurrences; (h) marks-matched sub-numbered block fallback when the letter-group has exactly one part + roman case normalization in every MS row branch. En-route adjudications (1C effects of (f)/(c)/(h), each eyeballed): 2021-11 11(b) 'Table 2' now crops Table 2 (was Table 1's stem), 2023-06 8(c)(ii) crops its own mass-readings table (was 8(b)'s), 2023-11 2(b)(i-iii) own the numbered table (same figure, stem asset retired), 2022-06 10(c)(ii) kept its stem table after the (g) guard, and 5 previously-unmatched parts gained correct MS blocks (2021-01 3(a)/3(b), 2021-06 7(a), 2022-01 5(a), 2023-01 10(a)) | C33 (2C spec-tag terminal), C34-C37 (stem tables), C38-C40 (axis rescues), C41 (PUA anchor), C42-C44 (sentence-initial anchors), C45 (mention suppressed), C46/C47 (MS linkage) |

| F41 | 2026-10-22 (rasterization re-capture wave) | 2019-06 1C QP pages 4/12/16/18/20/26 (144-dpi archive scan; Q7 lost entirely, Q1/Q11/Q12/Q13/Q15 heads lost; G1 honest REVIEW 104/110 since the multi-series wave) | the archive scan's image-only pages carry no text layer, so pdftotext cannot see Q7 or the heads of Q1/Q11/Q12/Q13/Q15; the pipeline honestly REVIEWed the damage instead of inventing content | OCR source-layer path, fail-closed end to end: staged `UPLOAD/ocr/<series>-<paper>/qp-pNN.txt` (prepared page texts) + `ocr-pages.json` manifest pinning sha256 + tool + corrections per page; the converter verifies every sha and the source-PDF sha before use (mismatch aborts), splices the prepared text into page_norm so mentions anchor with page attribution, excludes recovered pages from the G1 image-only defect attribution, and emits `ocr_pages` receipts; page texts are agent transcriptions from the 600-dpi render cross-checked against the tesseract 5.5.0 draft and, where noted, the MS text layer (equation subscripts CH4/2O2/CO2/2H2O + table values 20.0/14.2 are below the 144-dpi OCR floor — transcribed with dual-source evidence and pinned by canaries C49-C51); prep committed as `scripts/prep_ocr_layer_2019.py` (deterministic, idempotent: regenerates the staged qp.txt from the archive PDF and re-splices) | C4 retired -> C4-archive-damage-repaired (G1 PASS 110/110); C48 receipts; C49 Q7 stem; C50 equation; C51 table values |
| F42 | 2026-10-22 (rasterization re-capture wave) | 2019-06 1C MS: 21 parts whose answers print as early-format bare marker rows — `d   i` (bare letter + bare roman: 3(d)(i), 13(b)(i), 14(f)(i), 15(b)(i)), `   ii` (bare roman continuation: 3(d)(ii), 5(c)(ii), 6(b)(ii), 8(c)(ii), 10(a)(ii), 13(b)(ii), 14(f)(ii)), glued `10ai`/`bi` (10(a)(i), 10(b)(i)), end-of-line bare letter with an image answer cell (9(b) dot-and-cross), and indent-0 bare roman after a page break (11(b)(iii)) — plus one unit fragment `(g)` in the answer column that MS_MARKER_ONLY read as a letter marker and re-pointed the marker state | the 2019-06 MS predates the parenthesised marker convention; all four bare shapes fell to content, 21 parts stayed unmatched (G5 60%), and the pre-existing `(g)` hijack became load-bearing once roman continuation rows needed the correct letter context | generic fixes, all gated: (1) marker-column indent gate (<=12) on every marker-row regex — marker rows live in the marker column, answer-column fragments like `(g)` are content; (2) MS_BARE_LETTER_ROMAN_RE (letter + spaces + bare roman), MS_GLUED_MARKER_RE (unspaced qn+letter+roman / letter+roman, letter-ascending gate), MS_BARE_ROMAN_RE (indent 0-12, ascending-sequence gate: the roman must be exactly the next one for the (question, letter) — content tokens can never hijack); (3) end-of-line lookahead on MS_BARE_LETTER_RE (9(b) opens its entry, solution = the printed notes block); (4) a rest that is ONLY a marks-column digit opens a marker-only entry (3(d)(ii)'s digit must not become its answer); (5) repeated MS page-table headers are furniture (a marker row near a page break no longer inherits `Question / Answer Notes Marks / number` as its solution); (6) question-level-roman lookup fallback (exactly-one-letter rule). Damage-repair renumber: 11(iii)->11(b)(iii), 15(i..iii)->15(b)(i..iii) — the recovered group headers restore the true nesting; spec-labels keys migrated. G5: 32/53 (60%) -> 63/64 (98%); the one residual unmatched is 3(d)(ii), whose MS answer cell is a printed IMAGE (eyeballed on the rendered MS page) — honest terminal state, pinned by C52 | C52 (3(d)(ii) honest state), C53 (7 parts linked + renumber pin); corpus-wide parity: the other 31 slices extraction-identical with identical G5 summaries |
| F43 | 2026-10-22 (rasterization re-capture wave — surfaced by the new G-E1 export gate) | corpus-wide (all 32 slices): 278 served solution blocks carried the repeated MS page-table header ('Question / Answer Notes Marks / number') inside solution_md / mark_points text — e.g. 2020-01 2C 1(c)(iii) served 'sulfur ALLOW S\nQuestion\nAnswer Notes Marks\nnumber' | the MS is one table and every printed page repeats its header; a marker row near a page break opened an entry that then swallowed the next page's header rows as content, and G5 never noticed because the linkage COUNTS were right — only the block contents were polluted. Found within hours of the G-E1 export gates existing: the gate's part-level bundle comparison flagged every one of the 278 blocks | repeated MS page-table headers are furniture (FURNITURE_LINE), so no entry can inherit them; the fix also shaved stray 'Additional guidance' header variants | C54 (solution_blocks_header_free, corpus-wide scan) |
| F41b | 2026-10-22 (same wave) | the v2 hub bundle of record carried the same 278-block pollution plus 10 mis-linked 2019-06 1C solution blocks (e.g. 1(c) served a protons/neutrons block that belongs to no 2019-06 1C part; 2(c) served a halogen-displacement block) — wrong ANSWERS served since the v0.6 wiring | the bundle was a palimpsest of sync generations and nothing ever deep-compared it against a fresh export until G-E1 | the wave-12 hub sync re-exports the whole official block under G-E1 with the frozen delta census (scripts/exporter-disclosures/2026-10-22-wave12.json); post-sync, G-E1's default zero-delta law holds | verified in the G-E1 census (16 re-linked + 10 mis-linked corrections on 2019-06 1C) |
| F44 | 2026-10-22 (exporter namespace-hardening follow-up) | the exporter of record (both the PR#31 v1 and the wave-12 G-E v2) emitted `topicSlug: 'official-past-papers'` on every official set, while the hub bundle of record carries the per-paper namespace (`topicSlug := the set's own slug` — v2 0776f8dea7, the run-003 shim-gate fix of record: one shared topicSlug with per-set restarting orders collided 12 base refs (35 duplicate emitted forms) and the frozen package-global seenRefs gate refused the bundle) | the G-E1 gate compared sets at PART level only; set-level identity fields (topicId/topicSlug/name/section/curriculum/source/schema/...) were an invisible blind spot, so the exporter of record would have silently reverted the namespace law on the very next bundle sync | exporter v3: (1) `topicSlug := the set's own slug`; (2) official-set detection by slug prefix (`is_official`) — the old `topicSlug=='official-past-papers'` filters silently selected ZERO sets after the namespace law landed, making G-E2 vacuous; (3) G-E1b identity closure: the 11 set-level identity fields must be byte-equal vs the bundle of record, with NO disclosure path (identity is a law, not a wave artifact — a real namespace change must land in the exporter of record and the bundle in the same reviewed PR) | negative control verified live: a bundle with one set reverted to the shared topicSlug is REFUSED by G-E1b; the wave-12 sync then ran 5/5 gates green (G-E3/G-E2/G-E1/G-E1b/G-E4) |
## Wave summaries (continued)

- **Wave 11 — 2C crop eyeball + spec-label wave + MS-linkage fixes (this run, v0.9.0)**:
  the 2C backlog opened by wave 9 is closed end-to-end. (1) All 22 first-pass review
  items eyeballed against their source PDF pages: 6 crops accepted as-is, the rest
  traced to 9 defect mechanisms (F40 a-i) — every fix generic, every re-emitted crop
  re-eyeballed (12 new crops + 1 honest stub accepted). The v0.8.1 ledger-keying bug
  (F39) surfaced when the first 2C verdicts were written and is fixed; 17 verdicts now
  live under 10 `<series>:2C` homes. Corpus: 607 parts / 86 assets (85 crops + 1
  stub-accepted) / 0 review flags on the 2C tranche beyond the documented honest stub;
  1C parity: extraction fields byte-identical, 9 adjudicated improvements (5 unmatched
  parts now linked, 3 wrong figure bindings corrected, 1 stem asset retired) — every
  one eyeballed. (2) The 2C spec-label wave (first wave, labels only): 607/607 parts
  resolved — 584 tagged with 1,014 registry-validated codes (G6: 0 invalid) + 23
  terminal no-spec-point parts decided against the published spec PDF (safety
  precautions, ester/fuel definitions, investigation-design and graph-skills parts —
  same evidence standard as F38); C33 pins the terminal state. (3) 45 canaries hold;
  cross-diff 161/161 (1C parsed layer); all gate states equal-or-better than v0.8.1.

- **Wave 12 — rasterization page re-capture + early-MS linkage (this run, v0.10.0)**:
  the last honest REVIEW in the corpus is closed. (1) The 2019-06 archive scan's six
  content-bearing image-only pages were re-captured through the F41 OCR source layer:
  Q7 recovered whole (3 parts / 6 marks), the heads of Q1/Q11/Q12/Q13/Q15 recovered
  (stems, methods, results tables, 8 further parts / 14 marks), every recovered part
  eyeballed against the 600-dpi render, transcription deviations from the OCR draft
  enumerated in the staged corrections ledger with dual-source evidence (MS text layer
  corroborates the equation subscripts and the 20.0/14.2 table values). G1 returns to
  PASS 110/110 (15 questions, footer-verified). (2) F42 fixes the 2019-06 early-MS
  bare-marker shapes: 20 of the 21 long-unmatched parts now link (G5 32/53 -> 63/64);
  the last one, 3(d)(ii), is honestly unmatched — its MS answer cell is a printed
  image, and the pipeline refuses to fabricate text for it (C52 pins the state).
  15(a)'s tests-table stub is verdict-documented in CROP-REVIEW (stub-accepted, C22).
  Part census: 941 parts corpus-wide (930 -> 941: +11 recovered, corpus marks 104 ->
  110 on the affected slice). Parity vs v0.9.0: 31/32 slices extraction-identical
  with identical G5 summaries; 2019-06 1C diffs are exactly the 11 recovered + 4
  renumbered parts. 51 canaries hold; NC 3/3 on every slice.
  Wave 12 amendment (F43/F41b): the G-E1 export gate's first run earned its keep —
  beyond the documented wave-12 deltas it surfaced (a) 278 solution blocks carrying the
  MS page-table header corpus-wide (cleaned; C54 pins the law) and (b) 10 mis-linked
  2019-06 1C solution blocks in the HUB BUNDLE of record (wrong answers served since
  the v0.6 wiring; corrected by the wave-12 re-export with the frozen census). Marks
  and problem_md are untouched everywhere: the changed-key census is exactly
  {markPoints+solutionMd} ×278, {answerStatus+markPoints+solutionMd} ×16, and the
  2019-06 1C structural set. Zero part marks changed anywhere.
- **Wave 12 amendment 2 (F44)**: exporter v3 — the per-paper topicSlug namespace of record
  (v2 0776f8dea7) adopted; official-set filters moved to slug-prefix detection (the old
  topicSlug filter silently selected zero sets post-law, making G-E2 vacuous); G-E1b closes
  G-E1's set-level identity blind spot (11 fields byte-equal, no disclosure path — negative
  control verified). The wave-12 delta census is committed of record at
  `scripts/exporter-disclosures/2026-10-22-wave12.json`, making the G-E1 --expected-deltas
  disclosure reproducible from the repo itself. No corpus changes; 52 canaries untouched.


## Wave 19 — exporter v5, the UX-doctrine wave (F53–F56; operator wave-15)

Doctrine change of record (operator, 2026-10-22): **best experience for the learner is the
governing law; verbatim transcription is retired as the governing constraint** — values are
still never invented (every number, equation and option text is the corpus's own; presentation
may be re-formed). The wave compared how an SME set renders vs the equivalent official part and
fixed the four structural gaps found. No corpus changes; 63 corpus canaries untouched; the
served bundle PR carries a full disclosure census.

- **F53 stem restore (the headline)**: every prior exporter version silently dropped ALL
  upstream `stem_md` — 427 stems, so every official question opened cold at part (a)
  ("After a short time, the crystal becomes smaller…" with no crystal). The exporter now
  restores each stem onto the question's first part (SME's own pattern). Stems pass the
  eyeballed **`Official-ExamQuestion/STEM-RESTORE.json`** ledger (92 verdicts: 26 authored
  rebuilds — data tables, substance boxes, reaction flows, method steps, values verbatim;
  16 drop-tail verdicts — flattened diagram-label runs redundant with a figure/table the
  learner sees on some part; 50 keep + tranche flags). Mechanical cleaning: control chars
  (BEL \x07 in 2022-06 1CR Q10), •/● method runs → markdown bullets, "Step N" runs → lines.
  Splice-guard: 16 stems the converter already folded into part 1 are not duplicated.
  Result: 411/427 stems visible on first parts (the other 16 were never missing).
- **F54 id-collision fix**: `offp_<series>_<part>` collided **631×** across the 1C/2C/1CR/2CR
  sets of the same series (`offp_2019-06_1-a` named four different parts), cross-wiring saved
  MCQ answers, typed-answer drafts and attempt keys between papers. Ids now carry the paper:
  `offp_<series>_<paper>_<part>` (2607 parts, all unique). Full old→new rename map disclosed
  per slug in `scripts/exporter-disclosures/2026-10-22-wave19-ux-stems.json`; the verify
  harness walks the disclosure through the lattice (any unrenamed drift still refuses). The
  core identity bridge is unaffected (joins by topicSlug + positional order, ADR-029; verified
  1:1 over the SME corpus only — official sets do not bridge).
- **F55 MS-furniture strip (exporter-side law)**: trailing answer-grid header lines
  ("Question / Answer Notes Marks / number", up to 4, glue digits tolerated) are stripped from
  solutionMd and markPoints textMd at export. The 21 upstream furniture carriers now serve
  clean. (The corpus keeps the raw extraction; this is a serving-format law like F15.)
- **F56 honest stub note**: the crop-required figure line no longer says "queued for human
  verification" (the wave-13 CROP-REVIEW verdicts settled that queue); it now tells the
  learner the truth: no printed figure accompanies the part — the answer IS the diagram you
  draw in the paper's answer space.
- **F-W15-3 reflow RETIRED before ship**: joining PDF hard-wraps was render-identical (the hub
  renders single newlines as soft breaks — react-markdown, no remark-breaks) and disturbed the
  wave-14 verbatim pins (2019-06 3(d)(ii) tick-table). Line breaks stay as extracted.
- **Verification**: exporter gates G-E1 (5214-delta rename census), G-E1b (identity fields
  byte-equal ×54), G-E2 (sum laws), G-E3 (census constants, 4860 marks), G-E4 (SME prefix
  byte-identical, 2605414 bytes), G-E5 (data cut main@1f2aab451bf4 proven against staging);
  verify harness green (lattice through renames, 661 content deltas = disclosure exactly,
  mark law 2607 parts). 2019-06 3(d)(ii) solutionMd/markPoints byte-identical through the
  wave (C52 state preserved). Zero PUA in the exported bundle. Ids unique 2607/2607.
- **Wave-20 backlog (filed in STEM-RESTORE.json tranche flags)**: ~28 stem figures/tables to
  crop (chromatograms, apparatus, structure diagrams the stems reference but no crop carries),
  9 displayed-formulae letter-runs (crop tranche), 3 interleaved property tables to eyeball.

- **T-UGM-MODE1-1 — UGM mode-1 lane enrichment, quadratics pilot (this run)**: first
  landing from the Underground Mathematics reverse-engineering track
  (SyllabAI/syllabai-experimental @ 915bfa8c; ADR-UGM-0001 Accepted 2026-10-22,
  operator-ratified). New `UGM-Enrichment/` domain, schema
  `syllabai.ugm-spec-enrichment/1.0`, `review_state` SUGGESTED per AGENT.md rule 2
  (LLM-assisted alignment candidates with per-row confidence — not verbatim joins;
  no coverage manufactured). `cie-a-level-maths-20-pure-1-quadratics.json`: 61 aligned
  rows over official codes 1.1.1–1.1.5 (56 of 59 station resources aligned = 95%;
  3 explicit non-overlaps recorded as such, not collapsed — rule 3), provenance
  strings preserved, 5 `primaryPick` markers. FACTS ONLY: slugs/titles/types/levels/
  relations/provenance — no UGM text bodies; rights © Cambridge/UCLES unchanged
  (licensing block in-file + dir README). Mode-2 deep-link rendering was dropped by
  operator directive 2026-10-22 before implementation (syllabai-v2#305 closed
  not_planned) — these rows land as data of record only. Base commit 1f2aab45.

- **T-UGM-IMPORT-1 — UGM text corpus import, quadratics lane (this run)**: second
  landing from the Underground Mathematics reverse-engineering track
  (SyllabAI/syllabai-experimental @ aa13533a; ADR-UGM-0001 as amended 2026-10-23).
  New `UGM-Resources/` corpus family: the **text bodies** of the 59 quadratics-station
  resources as YAML-front-matter markdown (`pure-1-quadratics/`), under the operator's
  permission attestation of 2026-10-23 (LICENSE-DATA.md Amendment 2026-10-23 — the
  landing path the `UGM-Enrichment/` README anticipated for text of record).
  Text-only import law: math preserved byte-true in UGM's native `\( \)` / `\[ \]`
  delimiters (build-time audit: 6,434 = 6,434, zero files differing); UGM section
  structure/panel titles/provider spellings preserved; 57 image + 24 interactive
  references recorded in front-matter, NOT fetched; MANIFEST.json carries SHA-256 per
  file + source URL + capture date. Spec-point mappings are the P3c cross-map of
  record, landed `SUGGESTED` (AGENT.md rule 2; no coverage manufactured — 3 honest
  non-overlaps) with `primaryPick` cross-referenced to `UGM-Enrichment/` #55. Rights
  © Cambridge/UCLES unchanged per file; takedown law unchanged. Base commit 3a1e99b.

- **T-UGM-MODE1-2 — UGM mode-1 lane enrichment, Functions lane (this run)**: second
  landing from the Underground Mathematics reverse-engineering track — P3c
  generalisation lane 2, the hop lane 1's own cross-map pre-flagged ("parabola
  families belong with P1 Functions (1.2) / transformations"). Cross-map of record:
  `cross-map-functions.json` @ `syllabai-experimental` e59276be (spine export 1.2
  rows 4a592ed0). New `UGM-Enrichment/cie-a-level-maths-20-pure-1-functions.json`,
  schema `syllabai.ugm-spec-enrichment/1.0`, `review_state` SUGGESTED per AGENT.md
  rule 2 (LLM-assisted alignment candidates with per-row confidence). UGM station
  `combining-functions` (38 resources) → CIE 9709 P1 subtopic 1.2 Functions: 50
  aligned rows over official codes 1.2.1–1.2.5 (27 of 38 station resources aligned
  = 71.1%, threshold ≥70% met; 11 explicit non-overlaps recorded as such, incl. 2
  interactive-only pages with no extractable text — rule 3), 5 `primaryPick`
  markers (forming-functions-defining-domains / compose / invertibles / r9824 /
  order-order), provenance strings preserved (24/38: 13 UCLES + 10 Oxford MAT +
  1 NRICH). Station scope: sibling station `thinking-about-functions` intentionally
  out of scope (modulus/asymptote/odd-even content → CIE P3 / IAL lanes). FACTS
  ONLY: slugs/titles/types/levels/relations/provenance — no UGM text bodies; rights
  © Cambridge/UCLES/MAT/NRICH unchanged (licensing block in-file + dir README).
  Mode-2 deep-link rendering remains dropped (operator directive 2026-10-22,
  recorded in `mode2Note`); the text route is the 2026-10-23 operator attestation.
  Base commit d89c2e6b.

- **T-UGM-IMPORT-2 — UGM text corpus import, Functions lane (this run)**: third
  landing from the Underground Mathematics reverse-engineering track, extending the
  `UGM-Resources/` corpus family to its second lane under the same operator
  attestation of 2026-10-23 (`LICENSE-DATA.md` Amendment 2026-10-23 — its subject
  is the corpus family built from the 2026-10-22 full-site crawl, so no new license
  amendment is required). New `UGM-Resources/pure-1-functions/`: the **text bodies**
  of the 38 combining-functions-station resources as YAML-front-matter markdown.
  Text-only import law: math preserved byte-true in UGM's native `\( \)` / `\[ \]`
  delimiters (build audit 1,993/1,993 inline + 235/235 block = 2,228 balanced, zero
  files differing); UGM section structure/panel titles/provider spellings
  preserved; the 2 interactive-only pages (`going-backwards`, `maths-for-dinner`)
  land as honest-empty bodies with full front-matter identity; asset/interactive
  references recorded in front-matter, NOT fetched. `MANIFEST.json` bumps to
  **v2 (multi-lane)**: one block per lane, lane-1 file rows re-verified
  byte-identical by re-hash at the v2 build (59/59), lane-2 38 rows fresh.
  Spec-point mappings are the P3c lane-2 cross-map of record, landed `SUGGESTED`
  (AGENT.md rule 2; no coverage manufactured — 11 honest non-overlaps) with
  `primaryPick` cross-referenced to `UGM-Enrichment/` T-UGM-MODE1-2. Rights
  © Cambridge/UCLES/MAT/NRICH per file; takedown law unchanged. Base commit
  d89c2e6b.

- **T-UGM-MODE1-3 — UGM mode-1 lane enrichment, Coordinate geometry lane (this run)**: fourth landing from the
  Underground Mathematics reverse-engineering track, extending the `UGM-Enrichment/` lane family to CIE 9709 P1
  subtopic 1.3 Coordinate geometry under the same operator attestation of 2026-10-23 (`LICENSE-DATA.md`
  Amendment 2026-10-23). New file `cie-a-level-maths-20-pure-1-coordinate-geometry.json`: the first **two-station
  lane** (geometry-of-equations 34/38 + circles 27/47 = 61/85 aligned, 77 alignment rows), hub-spine parse
  fragments 1.3.1a/1.3.2a folded into parent codes 1.3.1/1.3.2 of record (spine export keeps all four rows
  verbatim); 24 honest non-overlaps with recorded reasons (the circles station's radian-mensuration/circle-theorem
  strands serve CIE 1.4 / IAL lanes, never forced); primary picks straight-line-pairs (1.3.1) and teddy-bear
  (1.3.2); provenance strings preserved (44/61 aligned rows with UCLES/MAT/UKMT/O&C tuples). FACTS ONLY:
  slugs/titles/types/levels/relations/provenance — no UGM text bodies; rights © Cambridge/UCLES/MAT/UKMT/O&C
  unchanged (licensing block in-file + dir README). Mode-2 deep-link rendering remains dropped (operator
  directive 2026-10-22, recorded in `mode2Note`); the text route is the 2026-10-23 operator attestation.
  Base commit cb947595 (syllabai-experimental).

- **T-UGM-IMPORT-3 — UGM text corpus import, Coordinate geometry lane (this run)**: fourth landing from the
  Underground Mathematics reverse-engineering track, extending the `UGM-Resources/` corpus family to its third
  lane under the same operator attestation of 2026-10-23 (`LICENSE-DATA.md` Amendment 2026-10-23). New
  `UGM-Resources/pure-1-coordinate-geometry/`: the **text bodies** of the 85 geometry-of-equations + circles
  resources as YAML-front-matter markdown. Text-only import law: math preserved byte-true in UGM's native
  `\( \)` / `\[ \]` delimiters (build audit 85/85 files balanced, rendered delimiter census exactly equals the
  ugm-clean section census per file; questionWell verified 0/85 additive — a pre-normalised duplicate of the
  Question panel, excluded from the census); UGM section structure/panel titles/provider spellings preserved;
  figures and GeoGebra components recorded as front-matter/inline markers, NOT fetched. `MANIFEST.json` bumps to
  **v3**: lane-3 block fresh (85 rows, sha256 each), lane-1/2 rows untouched from v2. Spec-point mappings are the
  P3c lane-3 cross-map of record, landed `SUGGESTED` (AGENT.md rule 2; no coverage manufactured — 24 honest
  non-overlaps) with `primaryPick` cross-referenced to `UGM-Enrichment/` T-UGM-MODE1-3. Rights ©
  Cambridge/UCLES/MAT/UKMT/O&C per file; takedown law unchanged. Base commit cb947595 (syllabai-experimental).

- **T-UGM-MODE1-4 — UGM mode-1 lane enrichment, Circular measure lane (this run)**: fifth landing from the
  Underground Mathematics reverse-engineering track, extending the `UGM-Enrichment/` lane family to CIE 9709 P1
  subtopic 1.4 Circular measure under the same operator attestation of 2026-10-23 (`LICENSE-DATA.md`
  Amendment 2026-10-23; operator instruction "extend channel 4"). New file
  `cie-a-level-maths-20-pure-1-circular-measure.json`: the **first strand lane** (no dedicated UGM station) —
  hub-spine parse fragment 1.4.1a folded into parent code 1.4.1 of record (spine export keeps both rows
  verbatim); corpus-wide sweep of all 25 stations (855 resources → 62 candidates) resolved as 17 aligned
  (3 new-text + 14 cross-lane circles-strand facts re-verdicted from lane 3's parked "1.4 territory"
  non-overlaps, incl. 2 one-to-many extensions of lane-3 1.3.2 rows) + 4 explicit non-overlaps + 41 routed to
  recorded homes with reasons — never forced (AGENT.md rule 3); clause-a (radian definition/conversion) corpus
  gap recorded, not filled; primary pick r5534 (Cambridge Colleges 1952 Q7). Cross-lane rows carry
  `textOfRecordUnder` pointers (corpus importer forbids duplicate `ugmId`s across lanes). FACTS ONLY: slugs/
  titles/types/levels/confidence/provenance — no UGM text bodies; rights © Cambridge/UCLES/MAT/Cambridge
  Colleges/O&C/NRICH unchanged (licensing block in-file + dir README). Mode-2 rendering remains dropped
  (operator directive 2026-10-22, recorded in `mode2Note`). Base commit b52cf1bf (syllabai-experimental).

- **T-UGM-IMPORT-4 — UGM text corpus import, Circular measure lane (this run)**: fifth landing from the
  Underground Mathematics reverse-engineering track, extending the `UGM-Resources/` corpus family to its
  fourth lane under the same operator attestation of 2026-10-23 (`LICENSE-DATA.md` Amendment 2026-10-23). New
  `UGM-Resources/pure-1-circular-measure/`: **text bodies of the 5 new-text strand resources**
  (r5534, problem-areas, r8936 aligned to 1.4.1; circular-slice, r7115 as recorded boundary non-overlaps) as
  YAML-front-matter markdown. Text-only import law: math preserved byte-true in UGM's native `\( \)` /
  `\[ \]` delimiters (converter verified byte-identical against four of-record lane-1/3 files before
  generation: belt, r6164, sector-spirals, r6638; per-file delimiter parity audited 5/5); UGM section
  structure/panel titles/provider spellings preserved; figures and the GeoGebra embed recorded as
  front-matter/inline markers, NOT fetched. `MANIFEST.json` bumps to **v4**: lane-4 block fresh (5 rows,
  sha256 each), lane-1/2/3 rows untouched from v3 (187 files corpus-wide). Spec-point mappings are the P3c
  lane-4 cross-map of record, landed `SUGGESTED` (AGENT.md rule 2; no coverage manufactured — clause-a gap +
  non-overlaps + routings recorded) with `primaryPick` cross-referenced to `UGM-Enrichment/` T-UGM-MODE1-4.
  Rights © Cambridge/UCLES/MAT/Cambridge Colleges/O&C per file; takedown law unchanged. Base commit
  b52cf1bf (syllabai-experimental).

- **T-UGM-MODE1-5 — UGM mode-1 lane enrichment, Trigonometry lane (this run)**: sixth landing from the
  Underground Mathematics reverse-engineering track, extending the `UGM-Enrichment/` lane family to CIE 9709 P1
  subtopic 1.5 Trigonometry under the same operator attestation of 2026-10-23 (`LICENSE-DATA.md` Amendment
  2026-10-23; operator instruction "lane 5"). New file `cie-a-level-maths-20-pure-1-trigonometry.json`: the
  **two-station lane** (UGM's dedicated Trigonometry: Triangles to Functions + Trigonometry: Compound Angles
  stations) — spine rows 1.5.1–1.5.5 verbatim (no fold fragments, unlike lanes 3–4); corpus-wide sweep of all
  25 stations (855 resources → 299 candidates) resolved as 41 aligned (36 TTF + 3 TCA substrate + 2
  cross-station strays r7912/r7184; 55 alignment rows; primary picks going-round-in-circles / trig-tables /
  inverse-or-not / r5269 / r6138) + 36 explicit non-overlaps + 2 cross-lane fact joins (r9924, r8411 → 1.5.4
  against lane-2 bodies, `textOfRecordUnder` pointers) + 220 routed to recorded homes with reasons — never
  forced (AGENT.md rule 3). FINDING OF RECORD: the compound-angles station maps almost entirely to P3 2.3
  (24 non-overlaps) — the 2019 CIE revision moved compound/double-angle work out of Pure 1; five of lane 4's
  routed-1.5 preview pool are refined here to non-overlaps (preview was a substrate pointer, never a verdict).
  FACTS ONLY: slugs/titles/types/levels/confidence/provenance — no UGM text bodies; rights © Cambridge/UCLES/
  MAT/O&C and other boards per row unchanged (licensing block in-file + dir README). Mode-2 rendering remains
  dropped (operator directive 2026-10-22, recorded in `mode2Note`). Base commit f3ef5745 (syllabai-experimental).

- **T-UGM-IMPORT-5 — UGM text corpus import, Trigonometry lane (this run)**: sixth landing from the
  Underground Mathematics reverse-engineering track, extending the `UGM-Resources/` corpus family to its
  fifth lane under the same operator attestation of 2026-10-23 (`LICENSE-DATA.md` Amendment 2026-10-23). New
  `UGM-Resources/pure-1-trigonometry/`: **text bodies of the WHOLE two-station substrate — 77 files** (41
  mapped: 36 TTF + 3 TCA + 2 strays; 36 recorded non-overlaps imported UNMAPPED with the coverage note, per
  the station-lane corpus law; 8 excerpt/title-only captures per the of-record bigger-picture/teacher-support
  law) as YAML-front-matter markdown. Text-only import law: math preserved byte-true in UGM's native
  `\( \)` / `\[ \]` delimiters (converter verified byte-identical against four of-record lane-1/3 files
  before generation: belt, r6164, sector-spirals, r6638; per-file delimiter parity audited 77/77); UGM section
  structure/panel titles/provider spellings preserved; figures and GeoGebra embeds recorded as
  front-matter/inline markers, NOT fetched. `MANIFEST.json` bumps to **v5**: lane-5 block fresh (77 rows,
  sha256 each), lane-1/2/3/4 rows untouched from v4 (264 files corpus-wide). Spec-point mappings are the P3c
  lane-5 cross-map of record, landed `SUGGESTED` (AGENT.md rule 2; no coverage manufactured — non-overlaps +
  routings recorded) with `primaryPick` cross-referenced to `UGM-Enrichment/` T-UGM-MODE1-5. Rights ©
  Cambridge/UCLES/MAT/O&C per file; takedown law unchanged. Base commit f3ef5745 (syllabai-experimental).

- **T-UGM-MODE1-6 — UGM mode-1 lane enrichment, Series lane (this run)**: seventh landing from the
  Underground Mathematics reverse-engineering track, extending the `UGM-Enrichment/` family to its sixth
  lane under the same operator attestation of 2026-10-23 (`LICENSE-DATA.md` Amendment 2026-10-23; operator
  instruction "lane 6 (CIE 9709 P1 1.6 Series)"). New file `cie-a-level-maths-20-pure-1-series.json`: the
  **second two-station lane** (UGM's dedicated Sequences + Counting and Binomials stations) — spine rows
  1.6.1–1.6.4 verbatim (no fold fragments); corpus-wide sweep of all 25 stations (855 resources → 137
  candidates) resolved as 49 aligned (43 substrate — 31 Sequences + 12 Counting-and-Binomials — plus 6
  cross-station strays r5640/r9404/r9916/r8260/r6592/r9312; 56 alignment rows; primary picks r7078 /
  sort-it-out / r8907 / square-spirals) + 50 explicit non-overlaps + 2 cross-lane fact joins (r7553, r9527
  → 1.6.3 against lane-2 bodies, `textOfRecordUnder` pointers) + 36 routed to recorded homes with reasons —
  never forced (AGENT.md rule 3). FINDINGS OF RECORD: the Sequences station maps 31/42 onto 1.6.2–1.6.4
  while Counting and Binomials is dominated by combinatorics/logic work (39 non-overlaps) around a tight
  binomial-expansion core (12/51); the general-index binomial questions (r6295/r6340/r7477 substrate
  non-overlaps + power-series r7436/r6601 routed) carry P3 Series bearings — the natural substrate preview
  for a future P3 lane, mirroring lane 5's P3 2.3 finding. FACTS ONLY: slugs/titles/types/levels/
  confidence/provenance — no UGM text bodies; rights © Cambridge/UCLES/MAT/O&C and other boards per row
  unchanged (licensing block in-file + dir README). Mode-2 rendering remains dropped (operator directive
  2026-10-22, recorded in `mode2Note`). Base commit 82964ce4 (syllabai-experimental).

- **T-UGM-IMPORT-6 — UGM text corpus import, Series lane (this run)**: seventh landing from the
  Underground Mathematics reverse-engineering track, extending the `UGM-Resources/` corpus family to its
  sixth lane under the same operator attestation of 2026-10-23 (`LICENSE-DATA.md` Amendment 2026-10-23).
  New `UGM-Resources/pure-1-series/`: **text bodies of the WHOLE two-station substrate — 99 files** (49
  mapped: 43 substrate + 6 strays; 50 recorded non-overlaps imported UNMAPPED with the coverage note, per
  the station-lane corpus law; 3 excerpt/title-only captures per the of-record bigger-picture/teacher-support
  law) as YAML-front-matter markdown. Text-only import law: math preserved byte-true in UGM's native
  `\( \)` / `\[ \]` delimiters (converter verified **byte-identical against all 77 of-record lane-5
  files** before generation — full-corpus verification, extending the four-file lane-5 check; per-file
  delimiter parity audited 99/99); UGM section structure/panel titles/provider spellings preserved; figures
  and GeoGebra embeds recorded as front-matter/inline markers, NOT fetched. `MANIFEST.json` bumps to **v6**:
  lane-6 block fresh (99 rows, sha256 each), lane-1/2/3/4/5 rows untouched from v5 (363 files corpus-wide).
  Spec-point mappings are the P3c lane-6 cross-map of record, landed `SUGGESTED` (AGENT.md rule 2; no
  coverage manufactured — non-overlaps + routings recorded) with `primaryPick` cross-referenced to
  `UGM-Enrichment/` T-UGM-MODE1-6. Rights © Cambridge/UCLES/MAT/O&C per file; takedown law unchanged.
  Base commit 82964ce4 (syllabai-experimental).

- **T-UGM-MODE1-7 — UGM mode-1 lane enrichment, Differentiation lane (this run)**: eighth landing from the
  Underground Mathematics reverse-engineering track, extending the `UGM-Enrichment/` family to its seventh
  lane under the same operator attestation of 2026-10-23 (`LICENSE-DATA.md` Amendment 2026-10-23; operator
  instruction "Proceed Lane 7"). New file `cie-a-level-maths-20-pure-1-differentiation.json`: the **third
  two-station lane** (UGM's dedicated Introducing Calculus + Calculus of Powers stations) — spine rows
  1.7.1–1.7.4 verbatim (no fold fragments); corpus-wide sweep of all 25 stations (855 resources → 195
  candidates) resolved as 74 aligned (40 substrate — 9 Introducing-Calculus + 31 Calculus-of-Powers — plus 34
  cross-station strays; 107 alignment rows; primary picks r7692 / r9942 / r8065 / r9260) + 32 explicit
  non-overlaps + 3 cross-lane fact joins (r5640 vs lane 6; r7115, r8936 vs lane 4 — `textOfRecordUnder`
  pointers; the lane-4 non-overlap row for r7115 explicitly names 1.7 as the tested skill) + 86 routed to
  recorded homes with reasons — never forced (AGENT.md rule 3). FINDINGS OF RECORD: Calculus of Powers is the
  P1 workhorse (31/48 aligned — power rule with rational indices, tangents/normals, stationary points,
  canonical optimisations) while Introducing Calculus splits between gradient-concept building blocks (the
  zoom-in chord-limit construct) and the honest trapezium-rule/kinematics non-overlap cluster (15) — the
  trapezium rule is not in the 2023–2025 P1 spec; the chain-rule, product-rule and calculus-trig-log stations
  are P3-bearing (general chain rule with non-linear inner functions, product/quotient rule, trig/exp/log
  derivatives, parametric and implicit differentiation) — the natural substrate preview for future P3 lanes,
  mirroring lanes 5–6's P3 findings; lane 6's four 1.7 routing pointers are all resolved (r7692/r6509/r6920
  aligned, r5348/r9484 routed with P3 bearings). FACTS ONLY: slugs/titles/types/levels/confidence/
  provenance — no UGM text bodies; rights © Cambridge/UCLES/MAT/O&C and other boards per row unchanged
  (licensing block in-file + dir README). Mode-2 rendering remains dropped (operator directive 2026-10-22,
  recorded in `mode2Note`). Base commit 764ae1f9 (syllabai-experimental).

- **T-UGM-IMPORT-7 — UGM text corpus import, Differentiation lane (this run)**: eighth landing from the
  Underground Mathematics reverse-engineering track, extending the `UGM-Resources/` corpus family to its
  seventh lane under the same operator attestation of 2026-10-23 (`LICENSE-DATA.md` Amendment 2026-10-23).
  New `UGM-Resources/pure-1-differentiation/`: **text bodies of the WHOLE two-station substrate — 106 files**
  (72 new-text substrate resources — 24 Introducing-Calculus + 48 Calculus-of-Powers, the 3 already-of-record
  Introducing-Calculus resources excluded — 40 mapped + 32 recorded non-overlaps imported UNMAPPED with the
  coverage note, per the station-lane corpus law; plus 34 mapped cross-station strays; 4 excerpt/title-only
  captures per the of-record bigger-picture/teacher-support law) as YAML-front-matter markdown. Text-only
  import law: math preserved byte-true in UGM's native `\( \)` / `\[ \]` delimiters (converter verified
  **byte-identical against all 99 of-record lane-6 files** before generation — full-corpus verification,
  extending the 77-file lane-5 and lane-6 checks; per-file delimiter parity audited 106/106); UGM section
  structure/panel titles/provider spellings preserved; figures and GeoGebra embeds recorded as
  front-matter/inline markers, NOT fetched. `MANIFEST.json` bumps to **v7**: lane-7 block fresh (106 rows,
  sha256 each), lane-1/2/3/4/5/6 rows untouched from v6 (469 files corpus-wide). Spec-point mappings are the
  P3c lane-7 cross-map of record, landed `SUGGESTED` (AGENT.md rule 2; no coverage manufactured —
  non-overlaps + routings recorded) with `primaryPick` cross-referenced to `UGM-Enrichment/` T-UGM-MODE1-7.
  Rights © Cambridge/UCLES/MAT/O&C per file; takedown law unchanged. Base commit 764ae1f9
  (syllabai-experimental).

- **T-UGM-MODE1-7 amendment (this run)**: station-scope census correction — `coverage.stationBreakdown`
  introducing-calculus `nonOverlap` 18 → **15**, aligning the per-station breakdown with the census of
  record (32 recorded non-overlaps = 15 Introducing-Calculus + 17 Calculus-of-Powers per `nonOverlapRows`,
  `stationScope.stations`, the PR #91 body and this LEDGER's T-UGM-MODE1-7 entry above). The 3
  already-of-record Introducing-Calculus resources (r6592, r7912, problem-areas) had been bucketed as
  station non-overlaps in the breakdown only; no row, body, mapping, or census of record changes —
  74 aligned / 107 rows / 32 non-overlaps / 3 cross-lane joins / 106 files unchanged. Caught by the hub
  importer's fail-closed stationScope↔stationBreakdown equality audit (T-UGM-HUB-CONSUME-7 pre-flight);
  the corpus-side build audit checked the census aggregates but not the per-station sc↔bk equality the
  importer enforces.

- **T-UGM-MODE1-8 — UGM mode-1 lane enrichment, Integration lane (this run)**: ninth landing from the
  Underground Mathematics reverse-engineering track, extending the `UGM-Enrichment/` family to its eighth
  lane under the same operator attestation of 2026-10-23 (`LICENSE-DATA.md` Amendment 2026-10-23; operator
  instruction: next lane per `INTEGRATION-PLAN.md` — 1.8 Integration). New file
  `cie-a-level-maths-20-pure-1-integration.json`: the **first strand lane on a spec section** (lane-4
  shape applied to 1.8, which has no dedicated UGM station — the substrate is the seven-station calculus
  family whose dedicated stations are fully of record via lanes 5–7) — spine rows 1.8.1–1.8.4 verbatim
  (no fold fragments); corpus-wide integration sweep of all 25 stations (855 resources → 91 candidates)
  resolved as 28 aligned (10 new-text strand — 7 calculus-meets-functions + 2 chain-rule + 1 product-rule —
  plus 18 cross-lane fact joins to `pure-1-differentiation/` bodies: 13 flipping the lane-7
  Calculus-of-Powers non-overlaps of record with reasons retained, 5 one-to-many beside standing 1.7
  alignments; 28 alignment rows; primary picks r8716 / r7734 / r6067 / r9357) + 0 new non-overlaps +
  32 routed (P3-technique honesty: trig/log/exp antiderivatives, substitution, parts, partial fractions
  are P3, not P1 1.8) + 31 rejected with reasons (trapezium-rule family not in the 9709 P1 spine; marker
  false positives; teacher-supports) — never forced (AGENT.md rule 3). FINDINGS OF RECORD: lane 7's
  "integration-dressed honesty" deferral is realised — 13 of 17 Calculus-of-Powers non-overlaps flip to
  1.8.x alignments (area-definite-integral and volume-of-revolution cores) while the 15
  Introducing-Calculus trapezium-rule/kinematics non-overlaps stay unmapped of record; the 9709 P1 1.8
  coverage is area/volume-dominated (12 of 28 rows are 1.8.4) and reverse-process/constant-of-integration
  coverage is thin (2 + 4 rows) — the honest shape of a station family built for differentiation-first
  teaching. Text of record: 10 new files under `UGM-Resources/pure-1-integration/` (T-UGM-IMPORT-8,
  below) with `primaryPick` cross-referenced to `UGM-Enrichment/` T-UGM-MODE1-8.

- **T-UGM-IMPORT-8 — UGM text corpus import, Integration lane (this run)**: ninth landing; the
  `UGM-Resources/` corpus grows by the `pure-1-integration/` directory — **10 files, all mapped**
  (strand-lane corpus law: new text only, no unmapped imports; the cross-lane 1.8 mappings live as facts
  in the enrichment with `textOfRecordUnder` pointers at `pure-1-differentiation/`). MANIFEST advances
  **v7 → v8** (file_count 469 → 479; lanes 1–7 rows carried forward untouched). Capture provenance:
  syllabai-experimental @ c04abfbd (cross-map lane 8 in the same commit). Rights © Cambridge/UCLES/MAT/O&C
  per file; takedown law unchanged. Base commit dc5ff598 (syllabai-experimental).

- **T-UGM-MODE1-8 amendment — crossLaneAligned primary-pick flags (this run)**: consume-phase facts-file
  fix for `T-UGM-HUB-CONSUME-8` (the T-UGM-MODE1-7 amendment pattern): the lane-8 enrichment declared its
  four 1.8 primary picks (r8716 → 1.8.1, r7734 → 1.8.2, r6067 → 1.8.3, r9357 → 1.8.4) on the
  `perSpecPoint` rows only, but all four picks ride the CROSS-LANE join — the first lane whose pick set
  is entirely joined text — and the hub importer's join law serves per-resource pick flags from the
  `crossLaneAligned` rows. The regenerated hub bundle therefore declared index-level picks that no
  resource row knew, failing the hub regression law's "every declared spec-point primaryPick resolves to
  a resource that knows it" invariant for all four 1.8 codes (an audit gap: the corpus-side build audit
  cross-checked pick membership but not cross-lane pick-flag parity with the perSpecPoint declarations).
  Amendment: the four `crossLaneAligned` rows gain `"primaryPick": true` — nothing else moves
  (perSpecPoint rows, censuses, sweep routing, texts and MANIFEST v8 untouched; 18 joins still 18, 28
  rows still 28). Unblocks T-UGM-HUB-CONSUME-8 at the amendment merge.

- **T-UGM-ASSETS-1 — UGM static-figure asset import (this run)**: tenth landing; the UGM corpus
  family gains its **image plane**. 976 static figures (37.7 MB, PNG/SVG) under `UGM-Assets/`,
  paths mirroring the live site (`<station>/<resource>/images/<file>`), per-file SHA-256 identity in
  `UGM-Assets/MANIFEST.json`; the figure map of record `UGM-Resources/figures-map.json` carries
  **1,233 figure occurrences across 275 resources**, each anchored to a body section name (cross-check:
  0 unmatched against body `##` headings) with a per-section ordinal (0 collisions). **Text bodies are
  byte-untouched** — the corpus conversion laws of record stay exact; images travel as first-class data
  (map + binaries), not as body re-conversions (the lanes 1–4 converter-era drift made body rewrites
  the wrong instrument; the map keeps `T-UGM-ASSETS-1` surgical). The hub consumer
  (`T-UGM-HUB-CONSUME-8a`) copies referenced files to `apps/hub/public/ugm-assets/` and injects figure
  references into the served bundle at deterministic section positions — the same index→row class of
  transform the T-UGM-MODE1-8 amendment established for pick flags. Scope of record: static images
  only — GeoGebra interactive embeds and printable/component PDFs stay excluded (Amendment 2026-10-23
  scope note carried forward); assets referenced only by solution/teacher-support variant pages outside
  the corpus sections are likewise excluded. Rights: operator attestation of 2026-10-24 — see
  `LICENSE-DATA.md` (Amendment 2026-10-24); © Cambridge/UCLES unchanged; takedown law unchanged.
  MANIFEST advances **v8 → v9** (lanes 1–8 rows and file_count 479 untouched; `assets` block + version
  note appended).

- **T-UGM-MODE1-9 — UGM mode-1 lane enrichment, Pure 3 Algebra lane (this run)**: tenth landing from the
  UGM corpus, and the **first lane on the pure-3 course plane** (`course: cie-a-level-maths-20-pure-3`).
  Target of record: CIE 9709 Pure 3 subtopic 3.1 Algebra, spec points 3.1.1–3.1.6, verbatim from the
  repaired hub spine parse (the parse warning documents `T-SPECS-CIE-PARSE-REPAIR-1`: official 2.1.1 split
  into the 3.1.1 meaning/graph limb + 3.1.2 relations limb; official bullets 2–5 recovered as 3.1.3–3.1.6) —
  no fold fragments. Facts file of record:
  `UGM-Enrichment/cie-a-level-maths-20-pure-3-algebra.json` (task `T-UGM-MODE1-9`, review_state SUGGESTED).
  Corpus sweep 855 → 97 raw hits → 90 candidates (deduped) → **47 aligned rows** (38 fresh rows over 35
  substrate resources + 9 cross-lane rows: 5 flips — r8427 from the lane-2 non-overlaps, r5245/r6295/r6340/r7477
  from the lane-6 non-overlaps whose P3 bearings were recorded at lane 6 — and 4 one-to-many joins r5362/r9523
  (lane-2), r9082 (lane-7), r9701 (lane-8), all riding bodies of record, join law unchanged) **+ 16 fresh
  non-overlaps recorded by reference only** (`bodyImported: false`, the lane-8 candidate-model law: no text
  import for resources whose tested skill sits outside the lane) **+ 30 of-record candidates rejected with
  reasons** (the integer-index binomial pool stays 1.6.1 of record — 3.1.6 is the rational-index `|x| < 1`
  expansion, realising the lane-6 P3 preview; the surd/distance squaring pool stays 1.1.x/1.3.2; vector norms
  are not scalar modulus). Primary picks of record: absolutely (3.1.1) / inequalities (3.1.2) / whats-left
  (3.1.3) / r6577 (3.1.4) / r7792 (3.1.5) / r7436 (3.1.6). Cross-map of record:
  `undergroundmathematics/resources/derived/cross-map-algebra.json` + narrative
  `undergroundmathematics/docs/cross-map-algebra.md` @ syllabai-experimental 3098d8eb.
  Text of record: 35 new files under `UGM-Resources/pure-3-algebra/` (T-UGM-IMPORT-9, below) with
  `primaryPick` cross-referenced to `UGM-Enrichment/` T-UGM-MODE1-9.
- **T-UGM-IMPORT-9 — UGM text corpus import, Pure 3 Algebra lane (this run)**: tenth landing; the
  candidate-model law continues (lane-8 shape): 35 fresh 3.1-bearing resources corpus-wide, converted from
  `ugm-clean` through the byte-proven converter (pre-flight: 10/10 byte-identity against the lane-8 of-record
  bodies), fm planes `curriculum_code: CIE-9709-P3-2023`, `lane: cie-a-level-maths-20-pure-3`, `task:
  T-UGM-IMPORT-9`, `examProvenance` = acknowledgement first line verbatim (42/35... 24 of 35 carry
  acknowledgements). Filenames `{ugm_id}-{title-slug}.md` under the majority slug law (fitted 360/479
  against the fleet; of-record filename space is non-uniform across the lost lane builds — `ugm_id` remains
  the only join key). MANIFEST v10 (lane-9 block appended; lane-1..8 rows + v9 assets untouched;
  file_count 479 → 514). Fleet audits: sha256 35/35, delimiter parity 35/35, fm↔enrichment membership
  38/38 fresh rows, primaryPick 6/6 unique, 0 `ugm_id` collisions against lanes 1–8.

- **T-UGM-MODE1-10 — UGM mode-1 lane enrichment, Pure 3 Log-and-Exp lane (this run)**: eleventh landing from the
  UGM corpus, and the **second lane on the pure-3 course plane** (`course: cie-a-level-maths-20-pure-3`).
  Target of record: CIE 9709 Pure 3 subtopic 3.2 Logarithmic and exponential functions, spec points 3.2.1–3.2.4,
  verbatim from the hub spine parse (the dropped-math artifacts in the 3.2.2/3.2.3 titles are carried verbatim;
  no `T-SPECS` repair needed) — no fold fragments. Facts file of record:
  `UGM-Enrichment/cie-a-level-maths-20-pure-3-logarithmic-and-exponential-functions.json` (task `T-UGM-MODE1-10`, review_state SUGGESTED).
  Corpus sweep 855 → 71 raw hits → 71 candidates (pass-1 title/description + pass-2 body-text sweeps) →
  **39 aligned rows** (34 fresh rows over 34 substrate resources, all single-code + 5 cross-course rows: one-to-many
  joins r9824/r7607 (lane-2 functions), r6137/r8260 (lane-6 series), r7184 (lane-5 trigonometry), all riding bodies
  of record, join law unchanged; no flips) **+ 26 fresh non-overlaps recorded by reference only**
  (`bodyImported: false` — the lane-8 candidate-model law) **+ 6 of-record candidates rejected with reasons**.
  The dedicated exp-and-log station is the workhorse (31 of 34 fresh; it held only 2 of-record resources before
  this lane); the lane-5 pre-baked "2.2 Logarithmic and exponential functions" bearings land here (9 of 10 aligned);
  the 3.2.2 e/ln limb is structurally thin (2 fresh + 1 join — UGM's e/ln corpus rides the lane-7/8 recorded P3
  3.4/3.5 bearings, which stand); the lane-9 `to-log-or-not-to-log` nonOverlapByReference row flips to aligned
  (3.2.3 pick). Primary picks of record: proving-laws-of-logs (3.2.1) / an-irrational-inequality (3.2.2) /
  to-log-or-not-to-log (3.2.3) / how-far-did-the-earth-move (3.2.4). Cross-map of record:
  `undergroundmathematics/resources/derived/cross-map-log-and-exp.json` + narrative
  `undergroundmathematics/docs/cross-map-log-and-exp.md` @ syllabai-experimental 980556af.
  Text of record: 34 new files under `UGM-Resources/pure-3-logarithmic-and-exponential-functions/` (T-UGM-IMPORT-10, below) with
  `primaryPick` cross-referenced to `UGM-Enrichment/` T-UGM-MODE1-10.
- **T-UGM-IMPORT-10 — UGM text corpus import, Pure 3 Log-and-Exp lane (this run)**: eleventh landing; the
  candidate-model law continues (lane-8/9 shape): 34 fresh 3.2-bearing resources, converted from `ugm-clean`
  through the byte-proven converter (pre-flight: **45/45 byte-identity against the lane-8 AND lane-9 of-record
  bodies**), fm planes `curriculum_code: CIE-9709-P3-2023`, `lane: cie-a-level-maths-20-pure-3`, `task: T-UGM-IMPORT-10`,
  `examProvenance` = acknowledgement first line verbatim (22 of 34 carry acknowledgements). Filenames
  `{ugm_id}-{title-slug}.md` under the majority slug law (the of-record filename space is non-uniform across
  the lost lane builds — `ugm_id` remains the only join key). MANIFEST v11 (lane-10 block appended; lane-1..9 rows
  + v9 assets untouched; file_count 514 → 548). Fleet audits: sha256 34/34, delimiter parity 34/34, fm↔enrichment
  membership 34/34 fresh rows, primaryPick 4/4 unique, 0 `ugm_id` collisions against lanes 1–9.

- **T-UGM-MODE1-11 — UGM mode-1 lane enrichment, Pure 3 Trigonometry lane (this run)**: twelfth landing from the
  UGM corpus, and the **third lane on the pure-3 course plane** (`course: cie-a-level-maths-20-pure-3`) — the
  **first mostly-mapping lane**. Target of record: CIE 9709 Pure 3 subtopic 3.3 Trigonometry, spec points
  3.3.1–3.3.2, verbatim from the hub spine parse (the parse artifacts in the 3.3.2 title — dropped math runs in
  the R-form/Pythagorean bullets and the mid-sentence truncation — are carried verbatim; no `T-SPECS` repair
  needed) — no fold fragments. Facts file of record:
  `UGM-Enrichment/cie-a-level-maths-20-pure-3-trigonometry.json` (task `T-UGM-MODE1-11`, review_state SUGGESTED).
  Corpus sweep 855 → 110 raw hits → 103 candidates (17 pass-1 title/description + 93 pass-2 body-text; 102 unique
  regex candidates + 1 pre-baked bearing r9740 the regex cannot reach) → **28 aligned rows** = 1 fresh row
  (r7616 → 3.3.1) + **27 cross-course rows by reference** (23 flips: the lane-5 pre-baked "P3 2.3" pool rows are
  lane-5 non-overlaps whose whole-station bodies of record live under `pure-1-trigonometry/` — the two-station
  lane law — so they flip to 3.3.2 by reference under the lane-9 flip law; 4 one-to-many: going-round-in-circles/
  muddled-trig/trig-tables (3.3.1) and r7021 (3.3.2) beside standing 1.5.x alignments; no flips of pure-3 rows,
  nothing duplicated) **+ 42 fresh non-overlaps recorded by reference only** (`bodyImported: false`; 9 riding
  prior bodies per the supersede law) **+ 33 of-record candidates rejected with reasons**. Primary picks of
  record: r7616 (3.3.1, fresh) / r6018 (3.3.2, rides a reference row — disclosed of record). Cross-map of record:
  `undergroundmathematics/resources/derived/cross-map-p3-trigonometry.json` + narrative
  `undergroundmathematics/docs/cross-map-p3-trigonometry.md` @ syllabai-experimental 4dbd50d5 (incl. the
  body-of-record correction commit — the first cross-map landed before the whole-import audit; corrected
  same-session per the lane-6/7 correction precedent).
  Text of record: 1 new file under `UGM-Resources/pure-3-trigonometry/` (T-UGM-IMPORT-11, below) with
  `primaryPick` cross-referenced to `UGM-Enrichment/` T-UGM-MODE1-11.
- **T-UGM-IMPORT-11 — UGM text corpus import, Pure 3 Trigonometry lane (this run)**: twelfth landing; the
  candidate-model law continues (lane-8/9/10 shape) with the lane-8 join law for the by-reference rows:
  1 fresh 3.3-bearing resource (r7616), converted from `ugm-clean` through the byte-proven converter (pre-flight:
  **79/79 byte-identity against the lane-8, lane-9 AND lane-10 of-record bodies**), fm planes
  `curriculum_code: CIE-9709-P3-2023`, `lane: cie-a-level-maths-20-pure-3`, `task: T-UGM-IMPORT-11`,
  `examProvenance` in the enrichment/cross-map rows = acknowledgement first line verbatim. Filename
  `{ugm_id}-{title-slug}.md` under the lane-9 slug law (re-proved 35/35 against the lane-9 filenames; `<`/`>`
  join the dropped relation-symbol vocabulary). MANIFEST v12 (lane-11 block appended; lane-1..10 rows + v9 assets
  untouched; file_count 548 → 549). Fleet audits: sha256 1/1, delimiter parity 1/1, fm↔enrichment membership
  28/28 aligned rows (1 fresh + 27 by-reference), primaryPick 2/2 unique, 0 `ugm_id` collisions against lanes
  1–10, all 27 by-reference rows verified against the body map of record.

- **T-UGM-MODE1-12 — UGM mode-1 lane enrichment, Pure 3 Differentiation lane (this run)**: thirteenth landing
  from the UGM corpus, and the **fourth lane on the pure-3 course plane** (`course: cie-a-level-maths-20-pure-3`)
  — the **largest fresh-text lane since lane 9**. Target of record: CIE 9709 Pure 3 subtopic 3.4 Differentiation,
  spec points 3.4.1–3.4.3, verbatim from the hub spine parse (the parse artifacts — the dropped math run on `e`
  and the duplicated "tan x" in the 3.4.1 title; the dangling "e.g." in the 3.4.2 and 3.4.3 titles — are carried
  verbatim; no `T-SPECS` repair needed) — no fold fragments. Lane identity named of record by the lane-11
  bookkeeping next pointer ("next: 3.4 via the lane-11 P3-3.4 routings" @ `b2c31f9d`). Facts file of record:
  `UGM-Enrichment/cie-a-level-maths-20-pure-3-differentiation.json` (task `T-UGM-MODE1-12`, review_state
  SUGGESTED). Corpus sweep 855 → 189 candidates (pass-1 title/description + pass-2 section-text, plus the 21
  pre-baked lane-10/11 "P3 3.4 Differentiation" bearing rows — 11 from lane-10 incl. the two dual "P3 3.4/3.5"
  routings, 11 from lane-11, odd-one-out recorded in both) → **41 aligned rows** = 40 fresh rows over 40
  substrate resources (single-code each: 13 × 3.4.1, 12 × 3.4.2, 15 × 3.4.3) + **1 cross-course flip by
  reference** (r8931 → 3.4.2, the lane-7 non-overlap row whose whole-station body of record lives under
  `pure-1-differentiation/` — the two-station lane law — flipping under the lane-9 flip law; no one-to-many
  joins this lane: the lane-7 P1 alignments already hold the tangent/normal/optimisation embodiments) **+ 29
  fresh non-overlaps recorded by reference only** (`bodyImported: false`; 3 honest re-routings of lane-10
  bearings: r6620 and r8134 from the dual "P3 3.4/3.5" to 3.5, differentiating-exponentials declined for no
  extractable sections of record) **+ 119 of-record candidates rejected with reasons** (104 aligned of record
  under lanes 1–11 — dominated by lane-7's P1-differentiation law — and 15 standing prior non-overlap rows,
  incl. the two declined bearings odd-one-out and r6843). Of the 21 unique pre-baked bearing rows of record
  (11 lane-10 rows incl. the two dual "P3 3.4/3.5" routings + 11 lane-11 rows, odd-one-out recorded in both):
  16 promoted to aligned fresh bodies (7 of the lane-10 rows, 9 of the lane-11 rows), each superseding its
  stale row of record per the to-log-or-not-to-log law; 5 closed otherwise (2 dual rows re-routed to 3.5, 1
  declined for no extractable text, 2 declined on the merits). Primary picks of record: r6938 (3.4.1, fresh) /
  r6530 (3.4.2, fresh) / r8620 (3.4.3, fresh) — the fresh-pick convention holds. Cross-map of record:
  `undergroundmathematics/resources/derived/cross-map-p3-differentiation.json` + narrative
  `undergroundmathematics/docs/cross-map-p3-differentiation.md` @ syllabai-experimental 506ea24f8e61cc75c4662f8ebb08cfd2b1d458d4.
  Text of record: 40 new files under `UGM-Resources/pure-3-differentiation/` (T-UGM-IMPORT-12, below) with
  `primaryPick` cross-referenced to `UGM-Enrichment/` T-UGM-MODE1-12.
- **T-UGM-IMPORT-12 — UGM text corpus import, Pure 3 Differentiation lane (this run)**: thirteenth landing;
  the candidate-model law continues (lane-8/9/10/11 shape) with the lane-8 join law for the by-reference rows:
  40 fresh 3.4-bearing resources, converted from `ugm-clean` through the byte-proven converter (pre-flight:
  **80/80 byte-identity against the lane-8, lane-9, lane-10 AND lane-11 of-record bodies**), fm planes
  `curriculum_code: CIE-9709-P3-2023`, `lane: cie-a-level-maths-20-pure-3`, `task: T-UGM-IMPORT-12`,
  `examProvenance` in the enrichment/cross-map rows = acknowledgement first line verbatim. Filename
  `{ugm_id}-{title-slug}.md` under the lane-9 slug law (re-proved **77/80** against the lane-8/9/10/11
  filenames — the three residuals are bare-underscore and command-brace constructs (`p_n` vs `f_k`,
  `\sqrt{...}` brace-keeping, `^{...}`-brace underscores) whose of-record treatment is internally
  inconsistent in the source data AND absent from the lane-12 title set; every construct class the lane-12
  titles exercise is verified against all of-record instances). MANIFEST v13 (lane-12 block appended;
  lane-1..11 rows + v9 assets untouched; file_count 549 → 589). Fleet audits: sha256 40/40, delimiter parity
  40/40, fm↔enrichment membership 40/40 fresh rows (both directions), primaryPick 3/3 unique all-fresh,
  0 `ugm_id` collisions against lanes 1–11, candidate closure exact 189 = 41 + 29 + 119, MANIFEST strictly
  additive (lanes 1–11 byte-identical).

- **T-UGM-MODE1-13 — UGM mode-1 lane enrichment, Pure 3 Integration lane (this run)**: fourteenth landing from the
  UGM corpus, and the **fifth lane on the pure-3 course plane** (`course: cie-a-level-maths-20-pure-3`) — the
  **first lane of record with an honest empty spec point**. Target of record: CIE 9709 Pure 3 subtopic 3.5
  Integration, spec points 3.5.1–3.5.6, verbatim from the hub spine parse (the parse artifacts in every row —
  interleaved/dropped math runs and fragments, incl. the 'k f l ^ x h' glyph debris in 3.5.3 — are carried
  verbatim; no `T-SPECS` repair needed) — no fold fragments. Facts file of record:
  `UGM-Enrichment/cie-a-level-maths-20-pure-3-integration.json` (task `T-UGM-MODE1-13`, review_state SUGGESTED).
  Corpus sweep 855 → 102 candidates (pass-1 title/description + pass-2 body-text, plus the 20 pre-baked
  lane-10/11/12 'P3 3.5 Integration' bearing rows) → **23 aligned rows** = 16 fresh rows (10 × 3.5.1 / 7 × 3.5.2 /
  3 × 3.5.3 / 0 × 3.5.4 / 6 × 3.5.5 / 9 × 3.5.6 by psp membership; 15 of the fresh rows promotions of the bearing
  pool, each superseding its stale row of record) + 1 cross-course flip (circular-slice → 3.5.6/3.5.2, riding its
  lane-4 body under `pure-1-circular-measure/`) + **6 one-to-many joins beside standing alignments of record**
  (r7616 → 3.5.1 riding the lane-11 3.3.1 pick; r8774 → 3.5.1 riding the lane-12 3.4.2 body — the bearing lane-12's
  own evidence disclosed; r9312 → 3.5.5 riding the lane-6 1.6.4 body — the twice-by-parts envelope integral;
  r9701 → 3.5.3/3.5.6 riding the lane-8 body; r8694 and r5126 → riding lane-9 bodies) **+ 11 fresh non-overlaps
  recorded by reference only** (`bodyImported: false`; 5 superseding stale bearing rows of record — r6622, r7106,
  r7461, r7903, r8836 — each declined honestly against its solution of record) **+ 68 of-record candidates rejected
  with reasons**. THE 3.5.4 GAP OF RECORD: no f'(x)/f(x) integration resource exists in the 25-station UGM corpus
  (the corpus-wide targeted sweep returned only rows already of record under other lanes); the spec point carries
  ZERO rows — no coverage is manufactured (rule 3, the lane-8 review-state law). Primary picks of record:
  r8679 (3.5.1, fresh) / r9297 (3.5.2, fresh) / r5126 (3.5.3 — rides its lane-9 body, the fresh-pick-impossible
  convention disclosed of record) / r8134 (3.5.5, fresh — the reduction-formula showcase) / r8890 (3.5.6, fresh —
  the exact CIE given-substitution task); 3.5.4 pick none (the honest gap). Cross-map of record:
  `undergroundmathematics/resources/derived/cross-map-p3-integration.json` + narrative
  `undergroundmathematics/docs/cross-map-p3-integration.md` @ syllabai-experimental 21845f3f.
  Text of record: 16 new files under `UGM-Resources/pure-3-integration/` (T-UGM-IMPORT-13, below) with
  `primaryPick` cross-referenced to `UGM-Enrichment/` T-UGM-MODE1-13.
- **T-UGM-IMPORT-13 — UGM text corpus import, Pure 3 Integration lane (this run)**: fourteenth landing; the
  candidate-model law continues (lane-8/9/10/11/12 shape) with the lane-8 join law for the by-reference rows:
  16 fresh 3.5-bearing resources, converted from `ugm-clean` through the byte-proven converter (pre-flight:
  **120/120 byte-identity against the lane-8/9/10/11/12 of-record bodies** — zero law drift across five lanes),
  fm planes `curriculum_code: CIE-9709-P3-2023`, `lane: cie-a-level-maths-20-pure-3`, `task: T-UGM-IMPORT-13`,
  `examProvenance` in the enrichment/cross-map rows = acknowledgement first line verbatim. Filename
  `{ugm_id}-{title-slug}.md` under the lane-9 slug law (re-proved 117/120 against the of-record filenames; the
  same 3 source-data residuals as lane 12 — p_n/f_k subscripts, \sqrt brace-keeping, ^-brace underscores — all
  absent from every lane-13 title). MANIFEST v14 (lane-13 block appended; lane-1..12 rows + v9 assets untouched;
  file_count 589 → 605). Fleet audits: sha256 16/16, delimiter parity 16/16, fm↔enrichment membership 23/23
  aligned rows (16 fresh + 7 by-reference), primaryPick 5/5 unique non-gap codes, 0 `ugm_id` collisions against
  lanes 1–12. CLOBBER REPAIR OF RECORD: this run also restores the T-UGM-MODE1-12/T-UGM-IMPORT-12 LEDGER entries
  the #136 merge (e70a7140) had reverted — the bfd9a8f2 restore of record covered UGM-Resources/ + UGM-Enrichment/
  only and the root LEDGER.md reverted with the branch (recovered verbatim from the #134 head e75ba613; the
  #136/#133 failure mode's fourth documented occurrence, first root-level casualty).

- **T-UGM-MODE1-14 — UGM mode-1 lane enrichment, Pure 3 Numerical solution of equations lane (this run)**:
  fifteenth landing from the UGM corpus, and the **sixth lane on the pure-3 course plane** (`course:
  cie-a-level-maths-20-pure-3`). Target of record: CIE 9709 Pure 3 subtopic 3.6 Numerical solution of equations,
  spec points 3.6.1–3.6.3, verbatim from the served spine parse (SUB3.6 'Numerical solution of equations', orders
  22–24; parse artifacts carried verbatim; no `T-SPECS` repair needed) — no fold fragments. Facts file of record:
  `UGM-Enrichment/cie-a-level-maths-20-pure-3-iteration.json` (task `T-UGM-MODE1-14`, review_state SUGGESTED).
  Corpus sweep 855 → 48 candidates of record (tight pass-2 iteration/sign-change/convergence regex + pass-1
  title/description + four targeted angle patterns — decimal-places+root, rearrangement-form,
  trial-and-improvement, fixed-point, x=g(x), successive-approximations; NO pre-baked bearing pool this lane — no
  prior lane routed rows to 'P3 3.6') → **11 aligned rows** = 3 fresh rows (r8711 3.6.1 / r8013 3.6.1 /
  staircase-sequences 3.6.2+3.6.3) + **1 cross-course flip** (r8404 → 3.6.2/3.6.3, riding its lane-6 whole-station
  body under `pure-1-series/` whose `spec_points` were `[]` unmapped-by-design — the circular-slice precedent,
  first flip of record whose prior body carried no spec assertion) + **7 one-to-many joins beside standing
  alignments of record** (r8231 → 3.6.1/3.6.3 riding the 1.7.3 body — trial-and-improvement + the Newton-Raphson
  x_{n+1} formula to 3 d.p.; r8679 → 3.6.2/3.6.3 riding the lane-13 3.5.1 pick body — the numerical-canon survey +
  Newton-Raphson from first to second approximation; r7549 → 3.6.1 riding the 1.3.2 body — sign change + continuity
  to 1 d.p.; r5948 → 3.6.1 riding the 1.3.1/1.3.2 bodies — the chord-intercept linear-interpolation formula;
  to-log-or-not-to-log and see-the-power → 3.6.1 riding lane-10 bodies (medium); r9082 → 3.6.1 riding the
  1.7.2/3.1.4 body (medium)) **+ 1 fresh non-overlap recorded by reference only** (`bodyImported: false`;
  staircase-sequences-revisited, the companion disclosure) **+ 36 of-record candidates rejected with reasons**.
  NO honest gap this lane: 3.6.1 carries 8 rows, 3.6.2 three, 3.6.3 four. Primary picks of record:
  r8711 (3.6.1, fresh — the purest sign-change search) / r8404 (3.6.2 — rides its lane-6 body, the r6018
  fresh-pick-impossible convention disclosed) / r8231 (3.6.3 — rides its lane-3 body, disclosed). Cross-map of
  record: `undergroundmathematics/resources/derived/cross-map-p3-iteration.json` + narrative
  `undergroundmathematics/docs/cross-map-p3-iteration.md` @ syllabai-experimental 2d93dd7d.
  Text of record: 3 new files under `UGM-Resources/pure-3-iteration/` (T-UGM-IMPORT-14, below) with
  `primaryPick` cross-referenced to `UGM-Enrichment/` T-UGM-MODE1-14.
- **T-UGM-IMPORT-14 — UGM text corpus import, Pure 3 Numerical solution of equations lane (this run)**:
  fifteenth landing; the candidate-model law continues (lane-8..13 shape): 3 fresh 3.6-bearing resources,
  converted from `ugm-clean` through the byte-proven converter (pre-flight: **136/136 byte-identity against ALL
  lane-8..13 of-record fresh bodies** — zero law drift across six lanes), fm planes
  `curriculum_code: CIE-9709-P3-2023`, `lane: cie-a-level-maths-20-pure-3`, `task: T-UGM-IMPORT-14`,
  `examProvenance` in the enrichment/cross-map rows = acknowledgement first line verbatim. Filename
  `{ugm_id}-{title-slug}.md` under the lane-9 slug law (re-proved across the 136; the known source-data residuals
  absent from every lane-14 title). MANIFEST v14 (lane-14 block appended; lane-1..13 rows + v9 assets untouched;
  file_count 605 → 608). Fleet audits: sha256 3/3, delimiter parity 3/3, fm↔enrichment membership 11/11 aligned
  rows (3 fresh + 8 by-reference), primaryPick 3/3 unique, 0 `ugm_id` collisions against lanes 1–13.

- **T-UGM-MODE1-15 — UGM mode-1 lane enrichment, Pure 3 Vectors lane (this run)**:
  sixteenth landing from the UGM corpus, and the **seventh lane on the pure-3 course plane** (`course:
  cie-a-level-maths-20-pure-3`). Target of record: CIE 9709 Pure 3 subtopic 3.7 Vectors, spec points
  3.7.1–3.7.7, verbatim from the served spine parse (SUB3.7 'Vectors', orders 25–31; parse artifacts carried
  verbatim — interleaved/dropped math runs in the notation rows; no `T-SPECS` repair needed) — no fold
  fragments. Facts file of record: `UGM-Enrichment/cie-a-level-maths-20-pure-3-vectors.json` (task
  `T-UGM-MODE1-15`, review_state SUGGESTED). Corpus sweep 855 → **136 candidates of record** (pass-1
  title/description 'vector' + tight pass-2 vector-machinery regex + targeted angle patterns — foot of the
  perpendicular, scalar/dot product, projection, angle between lines, skew, shortest distance, ratio-section +
  a station-membership audit recovering make-it-equal/where-did-it-land/r7982; NO pre-baked bearing pool this
  lane — no prior lane routed rows to 'P3 3.7') → **20 aligned rows, ALL FRESH BODIES — the FIRST lane of
  record with zero cross-lane joins and zero flips** (the vector stations were never mapped by lanes 1–14:
  CIE pure-1 carries no vectors; vector-geometry 15 + combining-vectors 5): 3.7.1 hit-the-spot + r9629;
  3.7.2 hit-the-spot, r5992, r8215, r8573, r8704, r8798, r8339, r5153, r7285, r8565, r8456; 3.7.3 r9629,
  r8215, r7285, r9575, r6007; 3.7.4 lots-of-vector-lines, three-lines, vector-squares; 3.7.5 r6007,
  lots-of-vector-lines, three-lines, vector-squares; 3.7.6 r8456, r6493, r7272, r5813 — psp rows 29 =
  2/11/5/3/4/4; **6 non-overlaps recorded as companion disclosures** (`bodyImported: false`): the plane class
  (is-it-a-plane, r6006, r9794, r7187 — P3 3.7 is a lines-only syllabus), r5089 (the corpus's vector-product
  showcase, rejected BY the 3.7.7 exclusion note — first of record), r8828 (the common-perpendicular
  construction the 3.7.5 row excludes) **+ 110 of-record candidates rejected with reasons** (the
  coordinate-method line r5202/r9702/r8449 — the example language matches, the method does not; the mechanics
  class forces-as-vectors; the Euclidean/trig-graph noise). **THE DESIGNED HONEST GAP: 3.7.7 is the spec's own
  exclusion row** ('Knowledge of the vector product is not required.') and carries zero rows by rule — the
  second honest gap of record after 3.5.4, this time by design rather than corpus poverty. **PROMOTION of
  record: r8456** (the λ/μ position-vector intersection + scalar-product angle exam question) supersedes its
  stale lane-3-algebra non-overlap row (the r8013 precedent). Primary picks of record (all riding fresh
  bodies — no r6018-style disclosure needed): hit-the-spot (3.7.1) / r8215 (3.7.2) / r9575 (3.7.3) /
  lots-of-vector-lines (3.7.4) / three-lines (3.7.5) / r6493 (3.7.6). Cross-map of record:
  `undergroundmathematics/resources/derived/cross-map-p3-vectors.json` + narrative
  `undergroundmathematics/docs/cross-map-p3-vectors.md` @ syllabai-experimental 16c5f802.
  Text of record: 20 new files under `UGM-Resources/pure-3-vectors/` (T-UGM-IMPORT-15, below) with
  `primaryPick` cross-referenced to `UGM-Enrichment/` T-UGM-MODE1-15.
- **T-UGM-IMPORT-15 — UGM text corpus import, Pure 3 Vectors lane (this run)**:
  sixteenth landing; the candidate-model law continues (lane-8..14 shape): 20 fresh 3.7-bearing resources,
  converted from `ugm-clean` through the byte-proven converter (pre-flight: byte-identity against ALL lane-8..14
  of-record fresh bodies — 139 prior files — zero law drift across seven lanes), fm planes
  `curriculum_code: CIE-9709-P3-2023`, `lane: cie-a-level-maths-20-pure-3`, `task: T-UGM-IMPORT-15`,
  `examProvenance` in the enrichment/cross-map rows = acknowledgement first line verbatim. Filename
  `{ugm_id}-{title-slug}.md` under the lane-9 slug law (re-proved across the fleet; the known source-data
  residuals absent from every lane-15 title). MANIFEST v15 (lane-15 block appended; lane-1..14 rows + v9
  assets untouched; file_count 608 → 628). Fleet audits: sha256 20/20, delimiter parity 20/20, fm↔enrichment
  membership 20/20 aligned rows (all fresh), primaryPick 6/6 unique, 0 `ugm_id` collisions against lanes 1–14.
- **T-UGM-MODE1-16 — UGM lane 16 cross-map, Pure 3 3.8 Differential equations (this run)**:
  fifteenth landing; operator order "lane 16" (trace 1a1774f478685021); lane-15 closure of record named "next 3.8 (then
  3.9)". FIVE sweep angles over the 855-resource corpus (title/desc regex; full-text regex; formulation
  signatures; the type-10 review-question rate scan — exactly ONE RQ of 569 mentions a rate: r6959; manual
  dossier reads) → 53 candidates closed exactly: 2 aligned BOTH cross-lane joins (r6959 rides its
  pure-1-differentiation 1.7.3 body — part (i) formulates `dA/dt = 5`, integrates with the initial condition,
  interprets via the chain rule; r7410 rides its pure-1-integration 1.8.2 body — part (ii) writes the DE from
  the proportionality statement, integrates, evaluates the constant from `y(2)=1`) + 4 non-overlap
  companion disclosures (the modelling-recognition class picture-the-process-i/ii — cooling/decay/logistic
  narrated or matched, never formulated; the beyond-spec separable-DE class weight-pulling +
  from-parabolas-to-catenaries — genuine separable skeletons, cosec/arcosh/cosh execution outside the 9709
  function set) + 47 rejections with reasons (prior-alignment riders, register class, mechanics class,
  exponential-fluency class, no-calculus noise). THE ZERO-FRESH LANE OF RECORD — the mirror of lane 15.
  Corpus-boundary audits fail-closed: raw main pages 855/855 parity with the clean wells; the site's own
  differential-equations station verified EMPTY on the live API (0 resources, id 11, created 2015-11-04 —
  control probe: vector-geometry 27); zero '3.8' mentions across all 15 prior enrichments (no pre-baked
  bearings). Cross-map of record: `undergroundmathematics/resources/derived/cross-map-p3-differential-equations.json`
  + narrative `undergroundmathematics/docs/cross-map-p3-differential-equations.md` @ syllabai-experimental
  b3700b809a9421364a3ab00a49e0cc057817a2ae.
- **T-UGM-IMPORT-16 — UGM text corpus import, Pure 3 Differential equations lane (this run)**:
  seventeenth landing; the candidate-model law continues (lane-8..15 shape) with the ZERO-FRESH adaptation:
  NO new body files (`file_count` 628 → 628 unchanged; `pure-3-differential-equations/` not created), the 2
  aligned rows recorded as cross-lane joins with `textOfRecordUnder`/`ofRecordLane` pointers (r6018-style pick
  disclosure lane-wide), MANIFEST v16 → v17 (lane-16 block appended; lane-1..15 rows + v9 assets untouched;
  strictly additive). Enrichment `cie-a-level-maths-20-pure-3-differential-equations.json` (schema 1.0,
  SUGGESTED, 53 candidates closed exactly, stationScope five-station-plus-rejects, corpus-boundary
  disclosure carried). Both README lane-16 sections. Audits fail-closed ALL GREEN (closure exact
  53 = 2 + 4 + 47; MANIFEST additive; 0 collisions trivially; spine rows verbatim).

- **T-UGM-MODE1-17 — UGM lane 17 cross-map, Pure 3 3.9 Complex numbers (this run)**:
  sixteenth landing; operator order "eyeball+merge on #391 → the pure-3 hub serve spans 8 lanes →
  lane 17" (trace `1a177fc5081804bd`; the lane-16 closure named "3.9 Complex numbers is the natural
  lane 17 per the spine's remaining SUB3.9 row, with lane 16's corpus-boundary caution applying").
  FOUR sweep angles over the 855-resource corpus of record (title/desc regex; full-text 12-signature
  regex; the de Moivre / √(negative) / number-system angle; the pre-baked-bearing check — none exist
  in the 16 enrichments of record) → 43 candidates closed exactly: **0 aligned (the FIRST
  ZERO-ALIGNED lane of record), 1 companion disclosure (absurder — the a²+b²=(a+ib)(a−ib)
  conjugate-pair factorisation derived from i²=−1 as a solution aside; the lane-9 non-overlap row
  stands), 42 rejections with reasons** carrying the six registers of record (the conjugate-pair
  aside; the optional ±i substitution in r7243; the teacher-facing discriminant link in
  discriminating(+TS); the x=√−4 notational shorthand in two-way-algebra; the elsewhere-deferral in
  domain-and-range-dominoes; the named-never-executed method in r5927). THE CORPUS-BOUNDARY FINDING,
  TOTAL: the site's complex-numbers substrate was never published — complex-numbers-faces (id 8) +
  complex-numbers-plane (id 9) are post-freeze AcademicReview shells with ZERO public resources
  (live API 0/0; ~7 KB station pages with zero resource links; controls vector-geometry 27 +
  differential-equations 0 re-verified; matrices-linear-transformations id 17 likewise 0) — all four
  never-captured stations are empty shells, nothing to crawl, the 855/25 corpus of record is final.
  All eight spec points 3.9.1–3.9.8 honest-empty, no picks; corpus-wide zeroes: argand 0,
  roots-of-unity 0, purely-imaginary 0, Re/Im(z) 0, de Moivre 0. Cross-map
  `cross-map-p3-complex-numbers.json` @ syllabai-experimental `2d6c5d6a` (spine export +3.9.1–3.9.8,
  35 → 43 — the pure-3 spine COMPLETE of record).
- **T-UGM-IMPORT-17 — UGM text corpus import, Pure 3 Complex numbers lane (this run)**:
  eighteenth landing; the candidate-model law continues with the ZERO-FRESH, ZERO-ALIGNED adaptation:
  NO new body files (`file_count` 628 → 628 unchanged; `pure-3-complex-numbers/` not created), no
  aligned rows to record, the ONE companion disclosure rides byref (`bodyImported: false`), MANIFEST
  v17 → v18 (lane-17 block appended; lane-1..16 rows + v9 assets untouched; strictly additive).
  Enrichment `cie-a-level-maths-20-pure-3-complex-numbers.json` (schema 1.0, SUGGESTED, 43 candidates
  closed exactly, stationScope eighteen-station-plus-rejects, the corpus-boundary disclosure carried).
  Both README lane-17 sections. Audits fail-closed ALL GREEN (closure exact 43 = 0 + 1 + 42; MANIFEST
  additive; 0 collisions trivially; spine rows verbatim).
- **T-SPECS-MATHSB-REVIEW-1 run-001 — maths-b content-join review-queue ADJUDICATION (r1)**:
  operator gate order "begin adjudicating this queue" (trace 1a183185e0ef73dd) over the r0
  content-join queue of record (8460a5f3: 162 flag rows / 159 unique — 3 r0 dup-flag rows disclosed
  and collapsed — + 13 honestly-unmapped spcpts). Engine `scripts/maths_b_review_adjudicate.py`
  (refined scorer: statement-frequency weighted cov w=1/sqrt(sf) — the run-001 followup's
  long-statement dilution refinement — + title precision tp + engine ns + 0.10 raw cov;
  corpus-derived only, command_words.json is EMPTY so no external stopword list). VERDICTS: 172 rows
  adjudicated — 1 CARD_NAMED_REPOINT (Finding Equations of Straight Lines 4K→4I, refined evidence
  reproduced the card anchor) + 3 EYES_ON_REPOINT (Speed-Time Graphs 4K→4N, Distance-Time Graphs
  4K→4N, Difference Of Two Squares 8E→3C — card anchors the token scorer cannot reproduce, bases
  quote the statements READ: 4K is the 4J-continuation fragment 'gradients of graphs above by
  drawing', 4N 'Applications to linear kinematics', 3C 'The factorisation of simple algebraic
  expressions', refined in-topic 3D rejected = 'Use of the factor theorem') + 1 REPOINT (Multiple
  Ratios 1B→1H, the r0 tie-break artifact on a 0.0018 near-tie; 1H = 'Fractions, decimals, ratio,
  proportion and percentage') + 64 UPGRADE (C3→C1 same-code decisive refined confirms) + 3
  CROSS_TOPIC_CONFIRM (r0 CX joins decisively re-confirmed — Pythagoras Theorem 6F cov_w 1.0, 3D
  Pythagoras & Trigonometry 6F, Algebraic Roots & Indices 1C; flags cleared, disclosure preserved)
  + 55 CONFIRM_STAY + 32 STAY + 13 UNMAPPED_STAY (honest; the T-SPEC-2b operator-verdict overlay
  lane is the future path for the 2-3 plausible semantic homes e.g. Best Buys→1G, Midpoint of a
  Line→4H — NOT manufactured here). Queue 162 → 88 flags; 202/215 mapped (tiers C1 96 / C3 73 /
  S1 20 / C2 12 / S2 1); ledger +5 repoints. Downstream re-derived for the course: flashcard_spec_map
  1082 cards / 262 coded / 189 rows re-provisioned via sme_spec_link_inheritance; spec-links 467
  items / 450 coded (notes 188/199, cards 262/268); manifest timestamp-only. Sheet artifact
  `SME-ExamQuestion/igcse-maths-b-16/review_adjudication.json` (172 rows, full refined profiles).
  Battery: 215/215 accounted, flags==flagged-mappings, repointed codes valid in pool, ledger 5/5,
  resolution-mirrors-map, no dup flag rows, idempotence (re-run byte-no-op under the r1 pass
  marker law). Base 8a9e2241; no v2 contact in this commit; no force.
- **T-SPECS-MATHSB-2B-OVERLAY-1 run-001 — the 13 unmapped generic lessons resolved via the T-SPEC-2b
  operator-verdict overlay (r2 of the maths-b content-join lane)**: operator order "apply the
  T-SPEC-2b precedent ... for the 13 unmapped generic lessons" (trace 1a183901ab68b9fd), activating
  the lane run-001's receipt sanctioned ("the T-SPEC-2b operator-verdict overlay lane is the
  sanctioned path ... NOT landed here"). Engine `scripts/maths_b_tspec2b_overlay.py` — SIDE-CAR LANE
  LAW (the build_learner_spec_links.verdict_overlay convention): verdicts live on
  spec_point_resolution.json resolved[] rows (method "operator-verdict lane (T-SPEC-2b; PMT excluded
  as source per operator instruction 2026-09-18)"); spec_point_map.json byte-untouched (asserted
  sha256 before/after); map lane wins; overlay fills ONLY ids the map itself left unmapped.
  VERDICTS 13/13 accounted, every basis quotes the statement READ + note text + of-record grouping:
  11 T_SPEC_2B_ATTACH — Best Buys→1G, Converting Units→1G, Squared & Cubic Units→1G (the measures/
  money plane; 1G of-record for Money Calculations + Compound Measures + Speed Density & Pressure),
  Repeated Percentage Change→1H (term identity 'percentage'; C1), Collecting Like Terms→3A (3A
  of-record for Algebraic Notation), Expanding One Bracket→3C + Expand & Simplify→3C (FAMILY
  GROUPING DECISIVE: of-record Expanding Two/Three/Squared Brackets rows all sit on 3C), Midpoint of
  a Line→4H (4H of-record for 2D Coordinates; run-001 candidate of note), Pie Charts→10A (10A
  of-record for the statistical-diagrams family), Relative Frequency→10E (10E of-record for Basic
  Probability), Expected Frequency→10K (TERM IDENTITY — 10K READ "Understand and use the term
  'expected frequency'", 0 prior mappings; the r1 10C/10K 0.252 tie broken by the eyes-on read: 10C
  = grouped-mean statistics); tiers C1_content_join x2 (term identities) / C3_topic_anchored x9
  (grouping-consistent semantic homes). 2 T_SPEC_2B_STAY — Mathematical Symbols (no notation/
  symbols statement exists in the 98-statement T1 pool READ in full) + Systematic Lists (no
  listing/outcomes statement in T10; 10I rejected = conditional technique the note does not teach) —
  the sda-bio 2.54 no-guess class. map_flashcards.py extended with the same verdict_overlay fill
  (additive; total row + spec_link_overlay_2b counter). Downstream re-derived for the course:
  flashcard_spec_map 1082 cards / 268 coded (coded 262→268; 6 Repeated-Percentage-Change cards via
  overlay2b; all other cards byte-identical), spec-links 467 items / 465 coded (notes 188→197/199,
  cards 262→268/268) — exactly 9 note items + 6 card items changed, nothing else. Hub effect: loose
  maths-b revision notes 11 → 2 (Mathematical Symbols, Listing Outcomes — the honest stays). Sheet
  review_adjudication.json gains the r2_overlay block (13 rows, full quoted bases; r1 rows
  preserved); idempotence = r2 pass marker no-op. No v2 contact in this commit; no force; fetch-first.

- **T-UGM-P2-1 — the Pure 2 COURSE PLANE lane (operator order trace `1a188fcae3769975` "open the T-UGM-P2-1
  corpus lane", resolving the lane-17 pointer "further UGM lanes need a new course plane, operator's call")**:
  the CIE 9709 Pure 2 full-course enrichment — spec 2.1.1-2.6.3 (17 points, hub spine parse of record) adjudicated
  against the 2023-2025 syllabus PDF of record (sha1 `997e5a9f…`, bullet-by-bullet): 9/17 P2 spec points are
  spine-verbatim twins of Paper 3 codes; 7 more are pdf-verbatim twins (spine-parse divergence disclosed);
  `2.1.2` carries the spine's three-bullet merge (Paper 3 splits it across 3.1.2/3.1.3/3.1.4 — the join delivers
  27 bodies); **`2.5.3` trapezium rule is P2-UNIQUE** (Paper 3 3.5 carries six bullets, none trapezium). Census:
  **166 cross-lane rows = 161 one-to-many twin joins (of-record P3/P1 bodies join P2 twin codes by reference,
  `textOfRecordUnder` into the pure-1/pure-3 capture dirs — the circular-slice precedent, lane-14 r8404; zero
  body text moves, zero new captures) + 5 trapezium flips (approximating-areas, r5642, r7903, r8140,
  underneath-the-arches — each routed "beyond spec" of record by the P1/P3 lanes because the P1+P3 spine has no
  trapezium bullet; realized by the P2-unique 2.5.3) + 2 standing-home joins (r6592 @ 1.6.3, r7912 @
  1.5.1/1.5.2)**; **ALL 17 spec points carry rows — zero honest gaps**; 1 depth-guard hold of record
  (integral-chasing-2 @ 2.5.1 — prior evidence names by-parts machinery, Paper-3-only: the guard register
  [by parts / partial fractions / f′f / 1/(x²+a²) / substitution] held the join) + 1 capture-gap companion
  (r5324 — P2 2.5.3 bearing, no body of record, never forced, rule 3); fact divergences of record across the 17
  source enrichments disclosed (60 rows: resourceType taxonomy variants, mode-flag unions, first-seen keeps).
  Files: 6 enrichment files (pure-2-{algebra, logarithmic-and-exponential-functions, trigonometry,
  differentiation, integration, numerical-solution-of-equations}.json), psp blocks 17 = honest-empty
  (fresh-only counting, the lane-16 law), primaryPicks 17/17. Cross-map `cross-map-p2-full-course.json` +
  the FIRST pure-2 spine export (17 rows) @ syllabai-experimental `08404b3479870bf305673925b22f0af5eb326243` (two commits: cross-map d9667bf0 +
  INTEGRATION-PLAN/README bookkeeping 08404b34). MANIFEST untouched — zero corpus files added (the #55
  sibling law); no v2 contact in this commit; fetch-first at the fire-time tip; NOT self-merged — the
  T-UGM-HUB-CONSUME P2 lane (emit ugm-resources.json for cie-a-level-maths-20-pure-2, reserving
  textOfRecordUnder resolution) awaits the merge + operator order.

- **T-SPECS-CIE-WAVE3 — the EQ/FC wave-growth chain (JOIN-3 → REJOIN-3 → VERDICT-3 → GATE-3; operator directive "fire that consume lane", trace `1a18bc6701800065`)**: the EQFC-CONSUME-1 receipt residual of record ("the wave's unmapped growth (+2,705 q / +8,855 p) joins the verdict fills → review gate → v2 consume chain") discharged end-to-end. **JOIN-3** `7931fc80`: 9 lanes' sidecars — 7 additive extensions +8,541 anchored items (pendings = corpus-declared sids verbatim; T1/T2 substrate + the J0 of-record sid cascade 1,077 = the gate-accepted spcptToOfficial rows cascaded verbatim, AGENT.md rules 1/4) + fresh builds cie-as-biology-25 (2,015/1,962 coded; 246 T1/T2 divergences quarantined NO-GUESS — a suggestion may not add codes beyond an item's of-record row) + cie-as-accounting-21; battery WJ1-WJ8 48/0. **REJOIN-3** `599d6a0f`: J1-J4 — 205 resolves / 1,676 refs cured / 88 quarantined; the sheet trimmed of record to its non-dispositioned delta (204/205 same-code re-derivations of REJOIN-1's dispositions, the equality proven by the deterministic recovery re-run). **VERDICT-3** `b8505e62`: 74 V-class resolves / 405 refs / 711 honest quarantines. **GATE-3** `756117fd`: verify re-fired ALL 7,964 wave3 entries ALL PASS; 9 lanes' wave3 blocks SUGGESTED → ACCEPTED (accepted_by = the operator directive verbatim + trace); GT-W1-W6 22/0. The F119 4CH1 disclosure's r2-consumed closing form `5b223bca` (the exporter of record proved a byte-level no-op vs the served bundle first-hand; the gate's own empty-census law) unblocked official-export-gates. **v2 CONSUME-3** (PR #490 merged `6b7fc4d5`, CI 2/2, bake `dpl_FgC81n2Y69qa6x` READY, live spot-check PASS — as-bio-25 serving 1,817/1,898 coded parts, the served manifest `resourcesSha` = the chain tip EXACT): codesFromSidecar 20,565 / itemsCreated 8,637 (the additive item-creation law — the EQ/FC wave consume was content-maps byte-untouched) / servable 8,826 → 9,916 q (+1,090) / 8,752 → 11,904 p (+3,152) / unmapped 18,401 → 16,193 / the cross-set ref-namespace collisions 1,118 disclosed (the T-MIG-136 badSum precedent; the durable per-paper namespace fix filed operator-territory). Records: graph/reports/T_SPECS_CIE_WAVE3_{JOIN,REJOIN,VERDICT}.json + the engine family scripts/cie_{spec_join,index_rejoin,verdict_fill,gate3_verify}_wave3.py + the v2 receipt .syllabai/receipts/T-SPECS-CIE-CONSUME-3/run-001-consume-r0.json. Residuals: the corpus-lag class (the re-scrape id churn + the no-declared-sid population — the corpus back-sync lane), the COW floor re-base at the next dispatch, PAT rotation CRITICAL-OVERDUE. Fetch-first throughout; the mid-chain rebases disclosed (the pre→post sha mapping in the v2 receipt); no force.

- **PHYSICS-4PH1 STAGE-A — the new-subject bootstrap pilot (operator ignition trace `1a192830222371a5` "open the new subject's wave-1 contract. The new subject 4ph1 physics." + execution trace `1a1954284ff72101` "ignite stage-A execution"; runbook of record `.syllabai/docs/new-subject-runbook.md` @ hub `f99969a2`, unchanged @ `55f91919`)**: the second subject enters the zero-DB guided-lessons plane per the runbook — course-id `igcse-physics-19` byte-identical both planes (register `SME-RevisionNotes/igcse-physics-19/` = 127 notes / 373 assets / manifest; landing `apps/hub/content/igcse-physics-19/` live with curriculum/notes/... and NO guided-* — the bootstrap expectation). **B6 decision of record: CONTINUE-GLOBAL** — physics stage-A manifest = `hub-import-manifest-v18.json` (course_id declared in-manifest + b6_manifest_continuity block; per-course v1 rejected: filename collision with chemistry v1..v17 + ledger fork). **B1 deviation bridged**: physics register lacked spec_point_resolution.json — bootstrap commit B0 derives it mechanically from the hub-landing registry (notes.json smeSpecPointIds @ `55f91919`, id/code/note mappings only). **Commit A** `7d49398`: source-0.6 pilot (rn_RpyMnS5nqWSRWXXG Distance-Time Graphs, 4PH1 1.3, authored from the revision-note row of record — hub notes.json bodyMd @ asset pin `aa0b4de1`, prose parity 24/25 paragraphs vs the resources .md; 2 lessons × 9 checks = 10 MCQ + 4 recall + 2 explain-why + 2 application; 9 figures bound heading-unique, 4 captions, 5 WE images fail-closed caption-less; 6 glossary terms; 1 worked example) + schema guided-lesson/0.6 (union minor: course-scoped patterns generalized). **Commit B**: hub-lesson-import/1.5 + sme-question-package/1.2 (union minors; subject enum + id patterns generalized). **Pipeline of record** `tooling/physics-stagea-pipeline.js` — 38/38 gates GREEN: battery A0/AN/SG/KW/JC/2.1B/NUM (9-check law, answer-key census, KP-provenance, grounded keyword sets, zero 8-gram learner-surface overlap vs the note body, NUM re-derivations 8000/360=22.2 3sf + distractor arithmetics), C-6 chemistry union ×336 (112 sources vs 0.6 + 112 lessons vs 1.5 + 112 packages vs 1.2, zero failures), C-5 checkRefs↔questions 1:1, G-E stream anchor 13,924 chars grand + wave-0. **Commit C** (namespace-complete): hub-import-1.5/ + question-packages-1.2/ + manifest v18 (2 artifacts) + records/INT-3-transform-record-physics-stagea.json + records/PHYSICS-4PH1-STAGEA-PROMOTION-20261101.json + ADAPTER-SPEC-guided-lesson-0.6-to-hub-1.5.md. Merge order: resources FIRST, hub FEED physics-stagea-v18 second; wave-1 buckets operator-gated, pilot stays out of the buckets (B3). Zero DB, zero Vercel API writes; additive-only; fetch-first at open (hub drift f99969a2→55f91919 disclosed: parallel lanes T-COURSE-TABS-1/T-RN-INDEX-1/T-TEACHME-001 et al. — none touch the runbook or the physics plane).

## Wave 21 — the 4PH1 R1+R3 table-format corpus wave (F129; T-OEQ-PHYS-FORMAT-1 run-008 W2)

R1: 29 degenerate one-column SME pseudo-tables / 26 parts rebuilt page-evidenced (17 word
banks → N-col GFM, 6 multi-line banks → row-per-line tables, 5 prose boxes → blockquotes,
1 label → 2-col); R3: 3 official flattened MCQ parts restored (2 GFM stem tables + 1
composite diagram crop, choices letter-only per the hub convention); R4 rider: 2
corpus-lag pids := v2 plane byte-exact. questions.md regen rides (15 files). Post-census
== pre-registration (1COL 29→0, MULTI_COL_OK 122→146 SME / 0→2 official, math-pipe 0);
G3/T1/T2 GREEN; 55 pins; v2 plane untouched (serving leg = next converter run).
Evidence: `scripts/oeq_phys_run008w2/` + `scripts/oeq_phys_run008w2_pins.json`.

## Wave 22 — the gates-hygiene follow-ups (F130; post-#268 follow-ups, operator trace `1a197ae2bc0d9bfd` "Proceed with follow ups")

1. **g9-render-check/0.7 string normalization** — the landed validator (PR #268
   merged `168b8582d167`) carried a stale `VALIDATOR_VERSION = "g9-render-check/0.6"`
   literal while the 2026-11-01 run2 all-papers leg of record
   (`Official-ExamQuestion/benchmark/receipts/2026-11-01-run2/g9-render.receipt.json`,
   label `run2-v07-all-papers-leg-of-record`, 175/175 PASS) self-identifies as
   `g9-render-check/0.7`. Verified string-only before landing: the run2 receipt's
   check set is IDENTICAL to the landed behavior (zero unlanded census check ids —
   the F129 census pinning lives in the v4 completeness comparisons:
   question-blocks/marks-meta/images-loaded exact-count laws), so the bump changes
   the emitted `validator_version` field and nothing else.
2. **corpus-gates un-red (F130)** — corpus-gates went red at the `graph_check` step
   on 2026-10-31 (`7343e125` "Delete Chemistry IGCSE Revision Notes directory",
   direct push, 359 files / −14,145 lines, last green run 428 @ `b57b77f619cd`) and
   every run since aborted there: the 12 downstream gate steps (c12 batteries, the
   G9 aggregation-law + F104 test fixtures, strip-law, F116-F118, the maths-B and
   4PH1 back-sync batteries, the F104 asset-byte scan) have not run in CI since.
   `graph_check.py` gains an explicit SKIP disposition of record — `Check.skip`
   (printed under the PASSing group, counted in the summary line; never silent,
   never able to clear a failing run) — for exactly the corpus-dependent subchecks
   when `Chemistry IGCSE Revision Notes/` is absent: the c10-notes-mapping group
   (root-absent early SKIP), c11.4 NOTE-anchor existence/quote, and c11.6
   NOTE-only admissibility (SPEC-bearing evidence still FAILs on a failed resolve —
   the SPEC surface is corpus-independent). Everything else is enforced exactly as
   before; a restored corpus at the same path re-arms the skipped checks
   automatically. Baseline reproduced locally at `origin/main` `23dd0c9d`:
   1694 failures / 3 groups (c10 4, c11.4 1294, c11.6 396) — byte-identical
   classes to CI; post-fix: exit 0, ALL 11 groups PASS, 1294+396 skips map 1:1 to
   the baseline c11 failures and c10 collapses 4→1 — zero non-notes failures
   existed to mask. The c10 negative-test battery is untouched semantically (its
   corrupted-copy roots always exist; the SKIP path never fires there) but remains
   locally unrunnable since `7343e125` (it copies the deleted corpus to build
   fixtures — pre-existing, not in CI, disclosed here; it resumes working the
   moment a corpus copy exists).
3. **the un-red's first catch (the F130 payoff, same PR)** — letting the corpus-gates
   job run past `graph_check` for the first time since `7343e125` immediately exposed
   a latent stale pin: `official_examq_g9_tests.py` asserted "committed contract is
   benchmark_version 3" while #268 had re-derived the committed contract to v4 —
   invisible at the time because the job never reached the battery. The pin now
   asserts the v4 contract of record; the version-agnostic shape/census checks below
   it sweep all 175 cases (full battery re-run: 102/102 PASS, ALL G9 GATE TESTS
   GREEN). This is the point of the un-red: the 12 downstream gates are back on
   duty and already earned their keep.
## Wave 23 — the W2 serving-leg corpus fix (F131; T-OEQ-PHYS-FORMAT-1 run-008 serving leg)

The serving leg's of-record exporter run (official_examq_export_hub.py --spec 4ph1;
G-E1/G-E1b/G-E3/G-E4/G-E6/G-E7 all live) surfaced exactly one corpus defect: the #269
restoration of 2022-01 4PH1-1P 1(a) kept an INLINE image line in problem_md — against
the official-corpus field semantics (images serve from the assets registry; the exporter
appends the figure line — the run-006 wrap-decomposition law) — so the re-export doubled
the figure (a broken assets/-relative line plus the registry rawUrl line on the plane).
Fix, corpus-first: problem_md := the clean stem (the committed page-evidenced composite
crop asset_1_a_diagram_choices.png is unchanged and now serves via the registry exactly
like every other crop part); questions.md echo line dropped, appendix untouched. Sole
occurrence corpus-wide (all 55 slices scanned for the "](assets/" inline class across
problem_md/solution_md/stem_md). The serving leg (v2 re-export at this cut + manifest
re-stamp + the 26-part SME consume) rides on the v2 side of this wave; receipt
scripts/oeq_phys_run008w2/f131-corpus-fix.json.

## Wave 24 — the YFM01 aggregation unlock (T-GRADE-10 run-001; resources PR #312 + v2 PR #765)

The GradeBoundaries roadmap is down to its honest floor: **0264 cie-igcse-business-25 only** (no award exists before March 2027). The YFM01 "multi-route cash-in with unit locking" item retired this wave on its own terms — the official worked example the item demanded was found, sha-pinned (`61b32c5016644e74`), cited, and encoded: the Aggregation Rules & Guidance document supplies Rule 1 (best grade, then best UMS), the qualification-group locking law, and the AS/A2 designation that makes the A* rate (90% of the A2 UMS actually available) computable per combination. The hub's Further Mathematics page now serves the official selection calculator — the candidate enters the session's unit marks, the engine picks the best eligible six exactly as Pearson would, and the page discloses the used combination, the banked units, and the locking consequences. Structure metadata is official-document-sourced; every boundary value remains sha256-proven; the 12 pair-mode calculators and all 105 other courses are untouched (assert-verified). Receipt: `GradeBoundaries/T-GRADE-10-RECEIPT.json`, trace 5c2f02913c6f798b.

## Wave 25 — the MG-* planes go live (T-MG-VERIFY-1 run-000 + T-MG-QB-1 run-001; operator-directed MathsGenie extraction)

Two runs, one wave. The organization-law scaffold (PR #314) put four MG-* planes next to the SME-* family; this wave fills the first one with of-record content. **T-MG-VERIFY-1 run-000** swept all nine deep maths lanes live (990 topic pages, cached RSC+HTML, zero errors): per-topic mode cards are the sparse-coverage evidence of record — GCSE ×6 boards identical at 134 topics (booklet 133, questions 133, revision-guides 132, flashcards 125, lessons 122, question-rush 133); IGCSE 118 topics (questions only 99, no revision-guides or question-rush mode at all); AS 24 / A-Level 44 topics with lessons present (23 and 41) — a live divergence from the MathsGenie catalog's earlier A-Level mode list, recorded here. **T-MG-QB-1 run-001** landed the gcse-maths-edexcel question bank free-tier of record: 134 topics, 391 PDFs, 147.5 MB (booklet ×133, exam-questions ×125, solutions ×133), every artifact sha256-pinned with source URL + task ID; premium worksheet Sets recorded as premium-gated, never downloaded (the LICENSE-DATA.md amendment of record lands in the same commit). Disclosed pendings: structured question parse (run-002), papers bank (run-003), remaining lanes + learn/recall/teach planes. Receipts: `scripts/mg_run000/`, `scripts/mg_qb_run001/`.


## Wave 25 — MG-QuestionBank lands: the MathsGenie GCSE Maths (Edexcel) per-topic question bank (T-MG-QB-1 run-001; branch t-mg-qb-1/run-001)

The first corpus wave lands in the MG-* planes: `MG-QuestionBank/gcse-maths-edexcel` carries
**133 of 134 topics / 1,666 per-topic questions** extracted from MathsGenie's classic GCSE page
(`old.mathsgenie.co.uk/gcse.html`, asset host `old-asset.mathsgenie.co.uk`), with every site-native
topic slug verified 134/134 against the live lane (`mathsgenie.co.uk/gcse/maths/edexcel`) — the join
to the `SyllabAI/MathsGenie` catalog stays trivial. Three source generations are handled and recorded
per topic in `topic.json`: exam-question sheets (99 topics, two-column sequential-number anchors),
image-only sheets with automatic booklet fallback (21), and booklet-only topics (13). Worked solutions
are per-page scans of the source answer booklets; where the answer PDF is the booklet rescanned with
solutions, the cover page is dropped by page-count match. Marks are parsed from printed "(N marks)"
lines only — 965 of 1,666 questions legitimately carry `null` marks because the worksheet generation
prints none; nothing is inferred (AGENT.md rule 3). The operator decision of record from 2026-11-07 is
enforced in the lane shape: **no past-paper or predicted-paper PDFs anywhere in MG-*** (mini-tests stay
link-of-record) — `manifest.json` carries `scope_exclusions` next to `modes_absent`. Topic 5.13
(Midpoint of a Line Segment) publishes no question resources at source and is recorded `not-published`
with no stub directory; capture-recapture's solutions asset 404'd transiently during probing and was
re-fetched cleanly in-run. Source PDFs are fetched, processed and discarded — only sha256 + URL survive
per topic. Receipt: `MG-QuestionBank/T-MG-QB-1-run-001-RECEIPT.json`; extraction scripts land as
`scripts/mg_*.py` (catalog fetch, PDF probe, extractor, manifest builder, Git-Data-API uploader).

**Supersession note (same day):** T-MG-VERIFY-1 run-000 (mode-presence sweep across the GCSE maths
lanes, receipts under `scripts/mg_run000/`) landed earlier today with a same-day raw-PDF draft of
run-001 (`scripts/mg_qb_run001/receipt.json`: 133 booklets / 125 question sheets / 133 solutions
staged verbatim, ~147 MB). This wave supersedes that draft: the structured extraction above replaces
the draft's per-topic metadata, and the raw source PDFs are **removed from the lane** per the plane's
pdf_policy of record — every source stays re-fetchable from its recorded URL + sha256, and the
operator's 2026-11-07 direction (no paper PDFs hoarded in the corpus) is enforced in both directions.


## Wave 26 — MG-QuestionBank's second lane: the MathsGenie IGCSE Maths (Edexcel) per-topic question bank (T-MG-QB-2 run-001; branch t-mg-qb-2/run-001)

The question bank's first follow-up lane lands: `MG-QuestionBank/igcse-maths-edexcel` carries
**118 of 118 topics / 1,438 structured questions** extracted from the live IGCSE lane
(`mathsgenie.co.uk/igcse/maths/edexcel`), re-verified zero-drift against `T-MG-VERIFY-1/run-000`
at run time, with every site-native slug grammar cross-validated 134/134 against the QB-1 GCSE
catalog codes. Resource profile (sparse coverage of record): booklet 118, booklet-page worksheet
103, solutions 118; the lane offers **no revision-guides and no question-rush mode at all**, and
2,613 premium Set entries are recorded as gated, never downloaded. Mode divergence recorded, not
silently reconciled: 17 topics expose a worksheet on the booklet page without a topic-page
questions card, and 13 carry a questions card with no free worksheet entry.

Extraction follows the QB-1 law of record (sequential-number anchors, `(N marks)` only, never
inferred; booklet-fallback for image-only worksheets; per-page solution scans with the cover
dropped by page-count match — extended here to the covered-booklet variant, since the IGCSE
booklet tab serves the `/nocover/` booklet: 90 covers dropped, 26 ans files match the nocover
booklet, 2 indeterminate with all pages retained). Two honest gaps are of record:
`grade-3-3-1-fractions` and `grade-3-3-17-area-of-compound-shapes` carry `question_count: 0` —
their sheets' text layers (image-only / fraction fragments) offer no sequentially anchorable
question numbers; content stays reachable via recorded source URLs + solution scans, never padded.

Two incidents disclosed for the chain of record. (1) **Same-day contamination, purged**: the first
pass reused QB-1's working-PDF staging (`{code}.pdf` filenames) and 114 of 118 IGCSE topics
share their code with GCSE — the fetch-skip served stale GCSE bytes under IGCSE URLs. Detected by
visual QA (a GCSE cover surfacing inside the IGCSE lane), purged, hardened with lane-prefixed
staging names (`igcse-<code>-*.pdf`), and the full 118-topic extraction re-run clean; recorded
sha256s verified against fresh downloads. (2) **Parser hardening with a QB-1 finding**: IGCSE
vector booklets render diagram labels ("2a", "3b") as digit-led text that fired as false question
anchors mid-question; the hardened rule only accepts anchors within 75 pt of the column margin.
A regression over all 133 GCSE QB-1 topics (staged source PDFs) shows 13 divergent topics —
3 recovered undercounts, 10 deflated overcounts (incl. the image-only 3.2 booklet) — with
ground-truth spot-checks (8.7 sequences: sheet truly has 4 questions, not 8; 4.17: at least 5,
not 4) siding with the hardened parser. **A `T-MG-QB-1` run-002 re-extraction of the GCSE lane
with the hardened parser is recommended as a follow-up**; the QB-1 corpus of record is untouched
by this wave. Source PDFs fetched, processed, discarded — sha256 + URL only survive per topic.
Receipt: `MG-QuestionBank/T-MG-QB-2-run-001-RECEIPT.json`; scripts land as `scripts/mg_qb2_*.py`
(catalog builder, extractor, manifest builder, uploader, parser-regression harness) with run
evidence under `scripts/mg_qb2_run001/`.


## Wave 27 — MG-QuestionBank's third lane: the MathsGenie A-Level Maths (Edexcel, 9MA0) chapter question-set bank (T-MG-QB-3 run-001; branch t-mg-qb-3/run-001)

The question bank reaches A-Level: `MG-QuestionBank/a-level-maths-edexcel` carries **44 of 44 chapters /
913 questions / 5,323 printed marks** with worked-solution scans 44/44, zero PDFs stored (~47 MB,
1,952 files). The lane's granularity of record is the **per-chapter question set** — the new-site lane
(`mathsgenie.co.uk/a-level/maths/edexcel`, 44 chapters over 245 subtopics, re-decoded live and
chapter-identical to `T-MG-VERIFY-1` run-000) publishes no per-subtopic question PDFs (subtopic pages
are video/lesson; the new-site subtopic question bank is an interactive client-side feature,
link-of-record), so the question resources join 44/44 by chapter title to the old-site delivery
(`old.mathsgenie.co.uk/newalevel.php` → `a-level-*-questions-*.php`, asset host
`old-asset.mathsgenie.co.uk/alevel/`). **`as-level-maths-edexcel` is intentionally not extracted**: its
24 chapters verified slug-identical to this lane's Year-1 half (same source sets) — dedup decision
recorded in the manifest, never silently dropped.

Extraction needed its own parser law. A-Level sets embed question numbers inside display-math blocks
(verified visually: one question's "5" renders inside the fragment "2 + 10 5", another's after a
fraction numerator), so the QB-1/2 leading-number anchor law is unreliable here; instead every question
prints a right-aligned "(Total for question N is M marks)" boundary line, and the lane is segmented by
consecutive total lines in spatial order, the line travelling with its crop. The marks law extends
accordingly: marks come from printed total lines only — the "(N marks)" pattern of QB-1/2 does not
occur in this lane; nothing inferred. The numbering law keeps the printed number as identity: three
source total-line typos (graphs-transformations Q22 printed "2", sequences-and-series Q9 printed "2",
the-normal-distribution Q2 printed "1") are position-derived and flagged `printed_as`; one printed
numbering gap (exponentials-and-logarithms skips 19) is kept as printed. Ground-truth fixes made
in-run and disclosed: the singular "(Total for question N is 1 mark)" lines (six chapters would have
lost questions to a plural-only regex); and 9 question-set pages that publish only the answers link —
their sibling question PDFs follow the site's own asset-host naming convention, were HEAD-200-verified
at run time, and are included with explicit discovery provenance (all 9 initially mis-read as
image-only sets because the scanned answers PDF sat in the question slot of an interim catalog;
re-classified before any corpus landing). Premium-gated entries: 0 (the old-site sets are all free).
Past-paper / predicted-paper / mini-test banks remain excluded per the operator decision of
2026-11-07; old-spec C1–C4/S1/M1 materials are a different qualification generation and out of the lane
of record. Receipt: `MG-QuestionBank/T-MG-QB-3-run-001-RECEIPT.json`; scripts land as
`scripts/mg_qb3_*.py` (+ the shared `scripts/gh_api.py` helper) with run evidence under
`scripts/mg_qb3_run001/`.
---

## Wave 28 — MG-RevisionGuides lands: the MathsGenie GCSE Maths (Edexcel) per-topic revision guides (T-MG-RG-1 run-001; branch `t-mg-rg-1/run-001`)

`T-MG-RG-1/run-001` opens the **MG-RevisionGuides plane**: per-topic revision
guides for `gcse-maths-edexcel`, the first lane of record in the learn plane.
Catalog: 134 GCSE Maths (Edexcel) topics (mirror `topics-edexcel.json`,
cross-checked clean against the site sitemap); **132/132 topics that publish a
revision guide extracted, 2 recorded `not-offered`** (never manufactured —
AGENT.md rule 3). Each guide lands as `revision-guide.json` (typed blocks:
heading / paragraph / formula / worked-example / exam-tip, faithful verbatim
math) + script-generated `revision-guide.md` + numbered `assets/` figures with
download provenance; 1,680 blocks total (135 worked examples, 292 embedded
`<mcq-set>` practice sets, 312 figures), ~6.7 MB, zero PDFs (operator decision
2026-11-07). Grammar amendments of record (documented in the receipt): `figure`
and `mcq-set` block kinds. Extraction rides the site's own RSC flight payloads
(parser: `scripts/rsc.py` + `scripts/envelope.py`); mode-page availability from
the site sitemap, every page fetched 200. Receipt:
`MG-RevisionGuides/T-MG-RG-1-run-001-RECEIPT.json`; scripts land as
`scripts/mg_rg1_*.py` (+ shared `mg_common.py`, `rsc.py`, `envelope.py`) with
run evidence under `scripts/mg_rg1_run001/`.
---

## Wave 29 — MG-Flashcards lands: MathsGenie gcse-maths-edexcel multiple-choice flashcard decks (T-MG-FC-1 run-001; branch `t-mg-fc-1/run-001`)

`T-MG-FC-1/run-001` opens the **MG-Flashcards plane** for `gcse-maths-edexcel`: 125/134 catalog topics carry the flashcards mode; gaps recorded as not-offered.
125/134 mode-publishing topics extracted; 2,514 cards, 2,503 of them multiple-choice with options/correct/explanation captured verbatim (card_type basic|cloze of record) (run-001: grammar amendment of record documented in receipt). Zero PDFs stored (operator decision 2026-11-07). Receipt:
`MG-Flashcards/T-MG-FC-1-run-001-RECEIPT.json`; scripts land as `scripts/mg_fc1_*.py`
(+ shared `mg_common.py`, `rsc.py`, `envelope.py`) with run evidence under
`scripts/mg_fc1_run001/`.
---

## Wave 30 — MG-Lessons lands: MathsGenie gcse-maths-edexcel step-by-step lessons (T-MG-LS-1 run-001; branch `t-mg-ls-1/run-001`)

`T-MG-LS-1/run-001` opens the **MG-Lessons plane** for `gcse-maths-edexcel`: 122/134 catalog topics carry the lessons mode; gaps recorded as not-offered.
122/134 mode-publishing topics extracted; 688 lesson steps, 398 MC check questions, 186 inline figure assets; videos stay links-of-record (lessons pages of record embed none). Zero PDFs stored (operator decision 2026-11-07). Receipt:
`MG-Lessons/T-MG-LS-1-run-001-RECEIPT.json`; scripts land as `scripts/mg_ls1_*.py`
(+ shared `mg_common.py`, `rsc.py`, `envelope.py`) with run evidence under
`scripts/mg_ls1_run001/`.
---

## Wave 31 — MG-Flashcards lands: MathsGenie igcse-maths-edexcel multiple-choice flashcard decks (T-MG-FC-2 run-001; branch `t-mg-fc-2/run-001`)

`T-MG-FC-2/run-001` opens the **MG-Flashcards plane** for `igcse-maths-edexcel`: 104/104 catalog topics carry the flashcards mode; gaps recorded as not-offered.
104/104 mode-publishing topics extracted; 1,934 cards, 1,934 of them multiple-choice with options/correct/explanation captured verbatim (card_type basic|cloze of record) (run-001: grammar amendment of record documented in receipt). Zero PDFs stored (operator decision 2026-11-07). Receipt:
`MG-Flashcards/T-MG-FC-2-run-001-RECEIPT.json`; scripts land as `scripts/mg_fc2_*.py`
(+ shared `mg_common.py`, `rsc.py`, `envelope.py`) with run evidence under
`scripts/mg_fc2_run001/`.
---

## Wave 32 — MG-Lessons lands: MathsGenie igcse-maths-edexcel step-by-step lessons (T-MG-LS-2 run-001; branch `t-mg-ls-2/run-001`)

`T-MG-LS-2/run-001` opens the **MG-Lessons plane** for `igcse-maths-edexcel`: 97/104 catalog topics carry the lessons mode; gaps recorded as not-offered.
97/104 mode-publishing topics extracted; 553 lesson steps, 315 MC check questions, 140 inline figure assets; videos stay links-of-record (lessons pages of record embed none). Zero PDFs stored (operator decision 2026-11-07). Receipt:
`MG-Lessons/T-MG-LS-2-run-001-RECEIPT.json`; scripts land as `scripts/mg_ls2_*.py`
(+ shared `mg_common.py`, `rsc.py`, `envelope.py`) with run evidence under
`scripts/mg_ls2_run001/`.
---

## Wave 33 — MG-Flashcards lands: MathsGenie a-level-maths-edexcel multiple-choice flashcard decks (T-MG-FC-3 run-001; branch `t-mg-fc-3/run-001`)

`T-MG-FC-3/run-001` opens the **MG-Flashcards plane** for `a-level-maths-edexcel`: 57/57 catalog topics carry the flashcards mode; gaps recorded as not-offered.
57/57 mode-publishing topics extracted; 1,083 cards, 380 of them multiple-choice with options/correct/explanation captured verbatim (card_type basic|cloze of record) (run-001: grammar amendment of record documented in receipt). Zero PDFs stored (operator decision 2026-11-07). Receipt:
`MG-Flashcards/T-MG-FC-3-run-001-RECEIPT.json`; scripts land as `scripts/mg_fc3_*.py`
(+ shared `mg_common.py`, `rsc.py`, `envelope.py`) with run evidence under
`scripts/mg_fc3_run001/`.
---

## Wave 34 — MG-Lessons lands: MathsGenie a-level-maths-edexcel step-by-step lessons (T-MG-LS-3 run-001; branch `t-mg-ls-3/run-001`)

`T-MG-LS-3/run-001` opens the **MG-Lessons plane** for `a-level-maths-edexcel`: 55/57 catalog topics carry the lessons mode; gaps recorded as not-offered.
55/57 mode-publishing topics extracted; 332 lesson steps, 180 MC check questions, 89 inline figure assets; videos stay links-of-record (lessons pages of record embed none). Zero PDFs stored (operator decision 2026-11-07). Receipt:
`MG-Lessons/T-MG-LS-3-run-001-RECEIPT.json`; scripts land as `scripts/mg_ls3_*.py`
(+ shared `mg_common.py`, `rsc.py`, `envelope.py`) with run evidence under
`scripts/mg_ls3_run001/`.
---

## Wave 35 — W-F2-T2 Stage R swap lands: ial-biology statement sub-item layer (trace 1a1d487cf2adebad; committed under operator order trace 1a1db5ef53184e2d)

`W-F2-T2` lands the ial-biology Stage R swap: sub_items 3->78 (35 runs / 35 owner statements, printed paren-roman layer, notes excluded), 4.6 CP attachment vacated (classification guard), 28 junk subsection refs + 4 subsection rows vacated, graph -4 SUB edges (byte-minimal), parse_report G1-G4 ALL_PASS, gates G-F2-R1..R6 ALL_PASS. 9 paths, one revertible commit `c95a31b5d1f418b1a410184c3626368f3e0b5922`; receipts of record live in the operator workspace (`download/receipts/W-F2/`).

---

## Wave 36 — W-F2-T2 Stage R swap lands: ial-chemistry statement sub-item layer (trace 1a1d4cf6673be939; committed under operator order trace 1a1db5ef53184e2d)

sub_items 3->223 (71 runs / 71 statements, printed bare-roman layer, markers kept; 63 practical-suggestion markers guarded to the practicals lane), 10.17 malformed capture rebuilt, 2 junk subsection rows vacated, graph -2 SUB edges (321->319), parse_report G1-G4 ALL_PASS. 9 paths, one revertible commit `a8b3251db0842e28ac085aea3e8675eeae20db98`; `_summary.json` carries the merged single-field update of record (bio row subsections 0 from Wave 35 + chem row 0 — the two staged copies each carried only their own qual's row; deviation recorded under exec trace 1a1db5ef53184e2d).

---

## Wave 37 — W-F4-T2 Lane B book_layer lands (trace 1a1d555367f5b4f1; committed under operator order trace 1a1db5ef53184e2d)

13 NEW files under `Official-Specifications/parsed/_derived/book_layer/` (ial-physics 4, igcse-chemistry 2, igcse-biology 2, igcse-physics 2, ial-chemistry 3; schemas syllabai.book-structure/1.0 + syllabai.book-spec-join/1.0 + syllabai.book-layer-index/1.0). Gates G-F4-B1..B6 PASS; ial-chemistry book-join honestly deferred (BUILT_NOT_JOINED — the spec side landed via Waves 35-36; the V-lane corroboration join awaits its own order). Census 0.4 stays agent-side (repo does not track the census file). One revertible commit `238c3033ad3f2c4fa2006cccb1a7b72930126351`; receipts agent-side (`download/receipts/W-F4/`).

---

## Wave 38 — W-F3-T1 records land: Lane C design of record (trace 1a1da5cb34cb05e1; committed under operator order trace 1a1db5ef53184e2d)

First `tasks/` + `receipts/` records in the repo: `tasks/W-F3-cie-lane-c-canonicalization.md` + `receipts/W-F3/` (design of record + JSON receipt + worklog block; this commit). W-F3-T1 = Lane C design of record: 34 CIE quals audited (6 families, 6,920 spec points, parse gates G1-G4 34/34), per-family canonical emitter rules, census 0.5 rider PROPOSED (not executed), build gates G-F3-C1..C6 fixed; W-F3-T2 pending operator order. W-F1/W-F2/W-F4 receipts remain agent-side (not committed).
---

## Wave 39 — W-F3-T2 Lane C canonical bundles land: 34 CIE quals (trace 1a1db87bf72cb265; committed under operator order trace 1a1dcd599489036d)

`W-F3-T2` lands the Lane C canonical build: 68 NEW files — spec_points.json + topics.json per qual under `Official-Specifications/parsed/cie-*/` (13-field contract of record; zero-LLM emitter `canonical-builder-2.0-cie-1.0`, agent-side; ids ride SOURCE verbatim; leading_verb family law: first-token verb on int/tier/ce/lettered, null on nmk/heading_bullets; tier rides applicability; provenance = parse_report pins + row page/oy). Counts of record: 6,920 spec_points / 5,713 flagged rows carried honestly / 598 SOURCE topic rows -> 467 emitted topic nodes (131 deduped, 47 multi-span) / 86 null-number topics keep code null / 1,646 subsections / practicals 0 (honest-empty — no practicals.json anywhere). Gates G-F3-C1..C6 PASS (755 battery checks + own-walk census-0.5 additivity CLEAN, re-verified from the durable area after the workspace rescue — see Wave 40). Census 0.5 stays agent-side (repo does not track the census file). One revertible commit `d926be489c016d55b6d5bd3c9210b4d19b5acaf4`; revert = delete the 68 files.

---

## Wave 40 — W-F3-T2 records land: task status + Lane C build/recovery receipts + LEDGER (committed under operator order trace 1a1dcd599489036d)

`tasks/W-F3-cie-lane-c-canonicalization.md` status records the Wave-39 landing; `receipts/W-F3/` gains the T2 build receipt + T2 worklog entry + recovery worklog entry; `receipts/EXEC-1a1dcc849294ab51-recover-verify.json` records the recovery of the T2 execution workspace (artifacts found orphaned in a volatile area; 216/216 rescued byte-identical; gate battery re-run 755 checks PASS; census additivity re-derived CLEAN; verdict RESCUED_AND_REVERIFIED). Census 0.5 stays agent-side (repo does not track the census file). This commit (the records landing of the same operator order, on top of the Wave-39 commit `d926be489c016d55b6d5bd3c9210b4d19b5acaf4`).
---

## Wave 41 — W-F5-T2 presentation layer lands: 34 CIE quals issue-2 (trace 1a1e5c7c2499bf51; committed under operator order trace 1a1e5c7c2499bf51)

`W-F5-T2` lands the presentation layer: the 34 `spec_points.json` re-issued at issue 2 — every row gains `text_render` (unicode sub/sup re-encoding on the 40 rows whose lost sub/superscripts were re-recovered from the pinned source PDFs via span geometry — `reparse-2.0` appended, per-row receipts; degree-spacing x6, fraction LaTeX x1, footer-continued strip x28, geometry-proven hyphen rejoin x7); `text` frozen everywhere else; `topics.json` untouched; ids/ordering/provenance untouched; flags additive-only. Reversal gate: de-render(text_render)==text on 6,920/6,920 rows (zero-LLM, position-receipted). Gates G-F5-C1..C6 PASS. 29 candidate rows stay verbatim (multi-column interleaves without clean geometry; 4 quals whose Cambridge PDFs re-issued — sha1 mismatch documented). Census 0.6 rider seq 8 (agent-side, additivity CLEAN). One revertible commit `676306b038031e5f299af75f89e6269577f47e5d`; revert = revert the commit.

---

## Wave 42 — W-F5-T2 records land: task status + W-F5 T1/T2 receipts + W-F3 land-confirm receipts + LEDGER (committed under operator order trace 1a1e5c7c2499bf51)

`tasks/W-F5-presentation-layer.md` (NEW) records the wave: T1 design of record (trace 1a1e5bfa1854103d) + T2 build/local-land (trace 1a1e5c7c2499bf51). `receipts/W-F5/` gains the T1 design doc + JSON receipt + worklog entry and the T2 build receipt + worklog entry; `receipts/W-F3/` gains the T2 land-confirm worklog entry and `receipts/EXEC-1a1df8cbec7f756d-landing-confirm.json` records the independent confirmation that the W-F3-T2 landing commits (d926be48 + 3c8c2515) are on GitHub main (23/23 review PASS; remote ancestry evidence; the guided wave-3 lane opened on 3c8c2515). This commit (the records landing of the same operator order, on top of the Wave-41 commit `676306b038031e5f299af75f89e6269577f47e5d`). Push of both commits PENDING OPERATOR ORDER.
---

## Wave 43 — W-F5 push confirm lands: push-confirm receipt + worklog + W-F5 task status -> pushed + LEDGER (trace 1a1e7800e982afe5; committed under operator order trace 1a1e9cc2677bbfd1 — rebuild of the recycle-lost first build under 1a1e9830c256fdd9)

`receipts/EXEC-1a1e7800e982afe5-push-confirm.json` + `receipts/W-F5/W-F5-push-confirm-worklog-entry.md` record the push confirm of the W-F5 landing commits: `676306b038031e5f299af75f89e6269577f47e5d` + `0111c9c14cf470f94719559ea376f7b06dcae963` confirmed on GitHub main via race-checked fast-forward `4392a055..0111c9c1` (no force); independent preflight 10/10 PASS — committed bytes == gated swap bytes 34/34 sha256, reversal gate re-run on the pushed blobs `de-render(text_render)==text` 6,920/6,920, `text` frozen except exactly the 40 receipted R2 rows, topics.json byte-identical, counts honest, topology verified. `tasks/W-F5-presentation-layer.md` status records both commits PUSHED. The first build of this commit was lost to a sandbox recycle before push; this rebuild carries the identical 2A+2M surface.
---

## Wave 44 — W-F6-T2 CIE graph YAMLs land: 34 CIE quals x 4 loader-contract YAMLs (trace 1a1e9d9c217c8e75; committed under operator order trace 1a1e9d9c217c8e75)

`W-F6-T2` lands the CIE graph lane: 136 NEW files under `Official-Specifications/parsed/_derived/graph/cie-*/` — `specification_points.yaml` (6,920 rows; `official_wording` = canonical frozen `text`, no `text_render`), `topics.yaml` (467 topic nodes: canonical T-codes verbatim incl. the dedupe gaps of record, 59 SF-fallback for null codes, 52 `#k`-disambiguated duplicated canonical codes, 47 multi-span provenance spans mirrored; 1,646 SUBTOPIC rows with printed source codes preserved), `relationships.yaml` (8,561 PART_OF edges: 1,646 sub->topic + 6,915 point->topic; the 5 honest topic-null rows carry no edge), `practicals.yaml` honest-empty x34 (no practicals.json exists for CIE). Zero-LLM deterministic transform from the issue-2 bundles at `062a4c34`; sub->topic parent law prefix 1,638 / page 8 / first-resort 0 (1,646/1,646 resolved); gates G-F6-C1..C8 ALL PASS (106,266 battery checks; 136/136 sha256 determinism re-run). Census 0.6 unaffected (agent-side). One revertible commit `276c84aff1a0a8ed2151397d6ebdbd31a3e1d090` (re-parented 2026-11-18 from the pre-race build `6a9e13ce83515134b24299ff42111d702d17ae47`, tree recomposed on the advanced tip with the 136 gated graph paths byte-unchanged, after the pre-push race check under order trace 1a1aa4b6a7bb8c9 found main advanced 062a4c34..6e35df7f by 6 parallel commits (5 Videos P14 lane commits + the PR #357 merge) — 99A+2M all under `Videos/`, zero overlap with this surface); revert = delete the 34 graph/cie-* directories.

---

## Wave 45 — W-F6 records land: task status + W-F6 T1/T2 receipts + Wave-43 push-confirm ride-along + LEDGER (committed under operator order trace 1a1e9d9c217c8e75)

`tasks/W-F6-cie-graph-yamls.md` (NEW) records the wave: T1 design of record + T2 build/local-land (trace 1a1e9d9c217c8e75). `receipts/W-F6/` gains the T1 design doc + JSON receipt + worklog entry and the T2 build receipt + worklog entry; the append-only ride-along lands `receipts/EXEC-1a1e9cc2677bbfd1-wave43-push.json` + `receipts/W-F5/W-F5-wave43-push-worklog-entry.md` (the Wave-43 rebuild of the recycle-lost first build, re-parented onto `16bbd4e8` after the pre-push race check, pushed to GitHub main as `062a4c34`). This commit (the records landing of the same operator order, on top of the Wave-44 commit `276c84aff1a0a8ed2151397d6ebdbd31a3e1d090`). Push of both commits PENDING OPERATOR ORDER.
---

## Wave 46 — W-F6 push confirm lands: push-confirm receipt + push-attempt receipt + W-F6 worklog ride-alongs + W-F6 task status -> pushed + LEDGER (trace 1a1aa4b6a7bb8c9; committed under operator order trace 1a1ec52f21da2d79)

`receipts/EXEC-1a1aa4b6a7bb8c9-push-confirm.json` + `receipts/W-F6/W-F6-push-confirm-worklog-entry.md` record the push confirm of the W-F6 landing commits: build `276c84aff1a0a8ed2151397d6ebdbd31a3e1d090` + records `d799fc2ce856e5e39fa12ef8465d9a9af7c3bcba` confirmed on GitHub main 2026-11-18 via race-checked fast-forward `6e35df7f..d799fc2c` (no force) — the pre-push tip-match gate found main advanced `062a4c34..6e35df7f` by 6 parallel commits (5 Videos P14 lane commits + the PR #357 merge; surface 99A+2M all under `Videos/`, zero overlap with the W-F6 surface, LEDGER base blob byte-identical at both tips) and the Wave-43 rebuild law applied with the build tree recomposed on the advanced tip (`tree(6e35df7f)` + exactly the 136 gated graph paths, byte-unchanged; rebuild battery 20/20 ALL PASS, `cache/w-f6/rebuild-1a1aa4b6a7bb8c9.json`; the pre-race pair `6a9e13ce83515134b24299ff42111d702d17ae47` / `109f04a8c78f4e3bfbbf94bb75222c0e88708446` are local orphans of record, documented in the commit messages). The independent preflight of record (11/11 PASS) carried over by blob identity. The append-only ride-alongs land `receipts/EXEC-1a1ea997f79862e1-push-attempt.json` (the credential-gated anonymous push attempt — refused by GitHub, zero side effects) + `receipts/W-F6/W-F6-land-confirm-worklog-entry.md` + `receipts/W-F6/W-F6-push-attempt-worklog-entry.md`. `tasks/W-F6-cie-graph-yamls.md` status records both commits PUSHED (2026-11-18). Push of this records commit PENDING OPERATOR ORDER.
---

## Wave 47 — W-F6 push confirm lands: push-confirm receipt + records-push worklog + the Wave-46 records-landing receipt + worklog ride-alongs + W-F6 task status push clause + LEDGER (trace 1a1ed65dd731eb69; committed under operator order trace 1a1ef43dcfda2a59)

`receipts/EXEC-1a1ed65dd731eb69-push-confirm.json` + `receipts/W-F6/W-F6-records-push-worklog-entry.md` record the push of the Wave-46 records landing commit `5608e2e1ccb34945036b26c23275488e3a0e43ff`: clean fast-forward `d799fc2c..5608e2e1` (no force), pre-push anonymous tip-match gate PASS (remote == push parent — no race, no re-parent), post-push verification ALL PASS (tip re-confirmed, origin/main synced, remote tree == local tree 0 diff lines, all four pins ancestors, remote URL clean, project grep for the delegated token zero hits). The append-only ride-alongs land `receipts/EXEC-1a1ec52f21da2d79-records-landing.json` + `receipts/W-F6/W-F6-records-landing-worklog-entry.md` (the Wave-46 records landing itself: 5A + 2M, gates 31/31). `tasks/W-F6-cie-graph-yamls.md` gains the push clause for `5608e2e1`. Credential: the same repeatedly-exposed token (ghp_rW7z…71xD, redacted form) transited an 8th+ time — rotation outstanding.

---

## Wave 48 — W-F7-T2 ial-chemistry book-join lands: the V-lane corroboration crosswalk (trace 1a1ef43dcfda2a59; committed under operator order trace 1a1ef43dcfda2a59)

`W-F7-T2` lands the book-alignment lane per the W-F7-T1 design of record (W-F4-T1 schema authority): `book-join.json` NEW under `_derived/book_layer/ial-chemistry/` — 54 rows (35 SB1 + 19 SB2 manifest chapters), every chapter topic-mapped via the printed Topic numbering (42 J5_EQUAL + 11 J5_CONTAINS + 1 J5_NUMBER_IDENTITY_TITLE_VARIANT, variant pairs as-printed), point-level corroboration honestly sparse (48/319 codes keyed: 7 LO chips + 69 margin chips under the conservative RUN/SUFFIXED/TAIL admission law with unit-consistency; 31 printed sub-item ordinals resolved against the Stage-R sub_items; honest no_printed_key for the rest; J4 0/714 honest zero; the J1 anchored course-structure list recorded topic-level verbatim; CP chips routed practicals_lane x8) + `book-layer-index.json` M (join_status JOINED; the Wave-37 `no_book_units` namespace conflation corrected — content topics 3/6 ARE covered by SB1, the exam practical units WCH13/WCH16 carry no book; books/schema/qual byte-preserved). Zero-LLM deterministic transform from the pinned blobs (spec side @ `5608e2e1`, corpora `5924f3d9`/`7a22b6b9`); gates G-F7-B1..B6 ALL PASS (23/23; determinism sha256 re-run). One revertible commit `3bfbe69f179a06c560fc0c489b2cf4d9eb92fbf7`; revert = delete book-join.json + restore the index blob. The 10 NO_BOOK quals, ial-biology and the CIE SOURCE_ONLY lanes stay honest-blocked (rollout queue / Lane C follow-on).

---

## Wave 49 — W-F7 records land: task file + W-F7 T1/T2 receipts + Wave-46/47 ride-alongs + W-F6 push clause + LEDGER (committed under operator order trace 1a1ef43dcfda2a59)

`tasks/W-F7-book-alignment.md` (NEW) records the wave: T1 design of record + T2 build/local-land (trace 1a1ef43dcfda2a59). `receipts/W-F7/` gains the T1 design doc + JSON receipt + worklog entry and the T2 build receipt + worklog entry. The append-only ride-alongs land `receipts/EXEC-1a1ed65dd731eb69-push-confirm.json` + `receipts/W-F6/W-F6-records-push-worklog-entry.md` + `receipts/EXEC-1a1ec52f21da2d79-records-landing.json` + `receipts/W-F6/W-F6-records-landing-worklog-entry.md`. `tasks/W-F6-cie-graph-yamls.md` gains the `5608e2e1` push clause. This commit (the records landing of the same operator order, on top of the Wave-48 commit `3bfbe69f179a06c560fc0c489b2cf4d9eb92fbf7`). Push of both commits PENDING OPERATOR ORDER.
---

## Wave 50 — W-F7 push confirm lands: push-confirm receipt + push-confirm worklog + W-F7 task status push clause + LEDGER (trace 1a1f27218b046a15)

`receipts/EXEC-1a1f27218b046a15-push-confirm.json` (NEW) records the push of
the complete W-F7 wave to GitHub main: fast-forward
`5608e2e1..cf1c8378` (build `3bfbe69f179a06c560fc0c489b2cf4d9eb92fbf7` — the
ial-chemistry V-lane corroboration book-join — plus records
`cf1c8378b7ffdb581360c1e6b79bac157443c08c` — the W-F7 task file, T1/T2
receipts, Wave-46/47 ride-alongs, W-F6 push clause, LEDGER Waves 47-49),
exit 0, no force, pre-push anonymous tip-match gate PASS (remote tip ==
`5608e2e1` == push parent), post-push verification ALL PASS (remote tree ==
local tree `f7982423`, both pins ancestors, URL clean, token zero-persist,
grep zero hits). `receipts/W-F7/W-F7-push-confirm-worklog-entry.md` (NEW)
records the same round. `tasks/W-F7-book-alignment.md` gains the
`cf1c8378` push clause (status -> BOTH COMMITS PUSHED 2026-11-19). This
commit (the records landing of push order trace 1a1f27218b046a15, on top of
the Wave-49 commit `cf1c8378b7ffdb581360c1e6b79bac157443c08c`). Credential
note of record: SAME token, 9th+ transit — rotation outstanding.

---

## Wave 51 — W-F8-T2 the igcse trio joins corrected and deepened (trace 1a1f3f29f14afce5; committed under operator order trace 1a1f3f29f14afce5)

`W-F8-T2` lands the igcse trio completion per the W-F8-T1 design of record (W-F4-T1
schema authority + W-F7 M-1..M-7; IGCSE-family laws M-8..M-11): `igcse-chemistry/book-join.json` M —
all 62 landed point entries removed (figure-caption numbers and numeric constants; the
W-F4-T2 'points_keyed' 7 were false per L-2; errata block enumerates each removal with
re-derived context evidence), J5 deepening +9 CONTAINS mappings with unit/topic vetting
(SUB5 -> u1:c5 + u1:c6 multi-chapter), subsections covered 18 -> 26/28, SUB10/SUB11
honest stays; `igcse-physics/book-join.json` M — the 7 landed entries removed (5
figure_adjacent + 2 not_in_cited_evidence), J5 unchanged 22/30 (the 8 'Units' SUBs have
no title hits); `igcse-biology/book-join.json` M — additive enrichment only (rows
byte-preserved, the 172 J1 COURSE-STRUCTURE keys stand, the 4 uncovered codes stay with
the 0-hit corpus search as evidence, J2/J3 re-stated figure-void). Family law of record:
the IGCSE books print NO spec-reference codes (0 coded LO line starts across 2,833
chunks) — the chip route is figure-void (M-8 figure-token exclusion with the OCR-glue
branch + M-9 zero-integer constants). Zero-LLM deterministic transform from the pinned
blobs at `cf1c8378`; gates G-F8-B1..B6 ALL PASS (6/6; determinism sha256 re-run). One
revertible commit `b6c09f8250740251fdc9b2329beaa8ec7155e458`; revert = restore the three landed join blobs. No index
files (single-book quals). Zero spec-side/books-lane/structure/census changes.

---

## Wave 52 — W-F8 records land: task file + W-F8 T1/T2 receipts + the W-F7 push-confirm ride-alongs + W-F7 push clause + LEDGER (committed under operator order trace 1a1f3f29f14afce5)

`tasks/W-F8-igcse-trio-join-completion.md` (NEW) records the wave: T1 design of record +
T2 build/local-land (trace 1a1f3f29f14afce5). `receipts/W-F8/` gains the T1 design doc +
JSON receipt + worklog entry and the T2 build receipt + worklog entry. The append-only
ride-alongs land `receipts/EXEC-1a1f27218b046a15-push-confirm.json` +
`receipts/W-F7/W-F7-push-confirm-worklog-entry.md` (the W-F7 wave push: fast-forward
`5608e2e1..cf1c8378` 2026-11-19, 9th+ transit of the same credential — rotation
outstanding). `tasks/W-F7-book-alignment.md` gains the push clause for
`3bfbe69f`/`cf1c8378` (status -> BOTH COMMITS PUSHED). This commit (the records landing
of the same operator order, on top of the Wave-51 commit `b6c09f8250740251fdc9b2329beaa8ec7155e458`). Push of both
commits PENDING OPERATOR ORDER.

# LEDGER append — Waves 53-54 (staged; lands with the W-F9 records commit)
# Append-only: everything above this block stays byte-identical.

---

## Wave 53 — W-F8 push confirm lands: push-confirm receipt + push-confirm worklog + W-F8 task status push clause + LEDGER (trace 1a1f48dd27c13881)

`receipts/EXEC-1a1f48dd27c13881-push-confirm.json` (NEW) records the push of the
complete W-F8 wave to GitHub main: fast-forward `cf1c8378..02325c5b` (build
`b6c09f8250740251fdc9b2329beaa8ec7155e458` — the three W-F4-T2 igcse joins — plus
records `02325c5bcdd4f08ab02643a4e4823c847422fa8a` — the W-F8 task file, T1/T2
receipts, the W-F7 push-confirm ride-alongs, the W-F7 push clause, LEDGER Waves
50-52), exit 0, no force, pre-push anonymous ls-remote tip-match gate PASS (remote
tip == `cf1c8378` == push base), post-push verification 7/7 PASS (remote tree ==
local tree `5a0f3004`, both pins ancestors, tip stable, URL clean, token
zero-persist, grep zero hits, no credential files). W-F4-T2 for the igcse trio is
COMPLETE on main. Credential note of record: SAME token, 10th+ transit — ROTATION
NOW CRITICAL. This section lands with the W-F9 records commit (append-only
convention).

---

## Wave 54 — W-F9 books rollout: the CIE text-layer quartet lands (trace 1a1f4951330253b5; committed under operator order trace 1a1f4951330253b5)

`W-F9` executes the books rollout queue's honest next-actionable set
(books/CATALOG.md §4; the 10 NO_BOOK Edexcel lanes stay operator-purchase gated
per the W-F7-T1 §7 law; 0610/0620 stay OCR-route quota-walled). Build commit:
**9701 reconciled** (catalog-lag errata of record — the landed corpus v1, 1083
chunks, re-validated under its own validator: ALL CHECKS PASSED 18/18, pristine
byte-identical) + **9702 PARSED** (v1, **2046 chunks** `c9702_v1_`: born-digital
two-column print replica, per-page gutter vote 340/744 pages, offset book=pdf−12,
32 chapters + P1/P2, EOC anchored 32/32, sidebar QUESTION boxes typed `questions`)
+ **9700 PARSED** (v1, **1971 chunks** `c9700_v1_`: equal-column body 410/696,
offset pdf−10, 19 chapters + P1/P2, EOC anchored 21/21 incl. the AS chapters'
double-space 'End-of-chapter  questions' form normalized at marker time) +
**0625 PARSED** (v1, **896 chunks** `c0625_v1_u{1-5}_…`: PDFium irregular
two-band grid, fixed gutter x=307, offset pdf−13 verified 5 ways, 50 chapters in
5 printed sections — the unit law with `u<unit>` in the ID grammar, checklists
50/50, exam/revision/practical/alt-practical banks + Answers anchored; DAMAGE
CLASS D-2 of record: fi/fl ligature loss, 488 occurrences, unrepaired v1) —
13-key v1 grammar throughout, sub/superscripts rebuilt from span geometry,
validators ALL CHECKS PASSED ×3, determinism sha256 byte-identical re-runs,
CATALOG rows 4/5/6/7 → PARSED in the same commit (update law), four lane READMEs
updated, per-book pipeline scripts landed. LLM fidelity polish NOT STARTED for
all four corpora (quota-walled; pristine snapshots are the anchor-diff targets).
One revertible commit: revert = restore the four CATALOG/README blobs and delete
the three new parsed/ + pipeline/ subtrees. The records landing (this task's
task file + T1/T2 receipts + the Wave-53 push-confirm ride-alongs + LEDGER)
follows as the next commit of the same order. Push of both commits PENDING
OPERATOR ORDER.

# LEDGER append — Wave 55 (staged; rides the next records landing)
# Append-only: everything above this block stays byte-identical.

---

## Wave 55 — W-F9 push confirm lands: push-confirm receipt + push-confirm worklog + W-F9 task status push clause + LEDGER (trace 1a1f4c6c31cd1601)

`receipts/EXEC-1a1f4c6c31cd1601-push-confirm.json` (NEW) records the push of the
complete W-F9 wave to GitHub main: fast-forward `ba94b1e7..d9fdee97` (build
`ac856da02e181f7697b1d40f03c1dcc0f3895ac4` — the CIE text-layer quartet: 9701
reconciled + 9702/9700/0625 PARSED v1, CATALOG rows 4/5/6/7 → PARSED, four lane
READMEs, per-book pipeline scripts — plus records
`d9fdee974dfa7dc0694f26e1c7965a0e05350ee4` — the W-F9 task file, T1/T2 receipts,
the W-F8 push-confirm ride-alongs, the W-F8 push clause, LEDGER Waves 53-54),
exit 0, no force. Independent pre-push verification 12/12 PASS
(scripts/wf9_prepush_verify.py); pre-push anonymous ls-remote race gate tip-match
PASS (remote tip == `ba94b1e7` == push base — the re-parent race rebuild of record
had already absorbed the Videos P15 advance `02325c5b..ba94b1e7` during the
landing round); post-push verification 7/7 PASS (remote tree == local tree
`813f4b6518d8bae2078f99261ab8036f93dab44b`, both pins ancestors, tip stable, URL
clean, token zero-persist — .git grep AND project-wide full-literal grep zero
hits, no credential files). The books rollout queue's text-layer quartet is
COMPLETE on main; ial-biology joins are now UNBLOCKED (9700 PARSED) as the next
actionable lane. Credential note of record: SAME token, 11th+ transit — ROTATION
OVERDUE: rotate before the next push order. This section lands with the next
records landing (append-only convention).

# LEDGER append — Wave 56 (lands with the W-F10 records commit)
# Append-only: everything above this block stays byte-identical.

---

## Wave 56 — W-F10 records land: the CIE 9700 book-layer join (first CIE join lane) + the W-F9 push-confirm ride-alongs + the W-F9 task push clause + LEDGER (committed under operator order trace 1a1f4cf26af71de1)

`W-F10` executes the lane named by the W-F9 push-confirm report, with the
correction of record: the Edexcel ial-biology-18 (YBI11) join stays honest-
blocked on sourcing (CATALOG §4.2 state —, operator purchases, never
agent-fetches, W-F7-T1 §7 law); the executable lane is the CIE 9700
book-layer join (Lane C follow-on — the quartet is PARSED). Build commit (2
NEW files under `Official-Specifications/parsed/_derived/book_layer/
cie-a-level-biology-2025-2027/`): **book-structure--9700-coursebook.json**
(19 chapters u0:c1..c19 contiguous pdf 11..499 / book 1..489 + 13 non-lesson
sections of record — front matter, P1 pdf 256-276 in the AS→A2 gap, P2 pdf
500-521, Appendices 1-2, Glossary, Index, Acknowledgements, exam advice ×2,
Answers SAQs/EOCQs, Recommended resources; honest units [] with AS/A2 scope
carried from the spec side) + **book-join.json** (19 rows, the M-6 three-tier
J5 law 19/19 — 15 EQUAL / 2 CONTAINS / 2 NUMBER_IDENTITY / 0 UNMATCHED; the
book's 4th-ed chapter structure = the 2025-2027 topic structure; subsections
44/44; points_keyed 0/257 honest figure-void; edition disclosure on the header
and every row — the 5th ed ISBN 9781108859028 remains the upgrade candidate of
record). Family law of record (the CIE analog of the W-F8 M-11 correction):
the CIE coursebook family prints no spec-reference codes — ZERO admitted spec
chips under the full law stack (M-1 × M-8 × M-9 × M-2 + row scope; M-1 raw
admission 22 chips all resolved to the book's internal Table/Box/Figure
numbering; the J2 LO route void at source — zero namespace tokens in all 21 LO
chunks; probe2 classified the 198 post-exclusion candidates; probe3 pinned the
admission law). The first probe's subsection-namespace check used a wrong key
and was AMENDED POST-GATE (probe2 + probe3 supersede; amendment noted in the
design of record, the T1 receipt, the worklogs and the task file). Gates
G-F10-B1..B6 ALL PASS (6/6). The records landing (the W-F10 task file + T1/T2
receipts + the Wave-55 W-F9 push-confirm ride-alongs + the W-F9 task push
clause for ba94b1e7/d9fdee97 + this LEDGER append) is the next commit of the
same order. Push of both commits PENDING OPERATOR ORDER (PAT rotation overdue —
11th+ transit of the same token).

# LEDGER append — Wave 57 (staged; rides the next records landing)
# Append-only: everything above this block stays byte-identical.

---

## Wave 57 — W-F10 push confirm lands: push-confirm receipt + push-confirm worklog + W-F10 task status push clause + LEDGER (trace 1a1f51885dc00ce5)

`receipts/EXEC-1a1f51885dc00ce5-push-confirm.json` (NEW) records the push of the
complete W-F10 wave to GitHub main: fast-forward `d9fdee97..9605a43a` (build
`17916a3ca6558c0a212341c0ad7c0f612a0c08b1` — the first CIE join lane:
book-structure--9700-coursebook.json + book-join.json NEW, 19 chapters + 13
non-lesson sections, 19 join rows 15 J5_EQUAL + 2 J5_CONTAINS +
2 J5_NUMBER_IDENTITY_TITLE_VARIANT / 0 UNMATCHED, 44/44 subsections, points_keyed
0/257 honest figure-void, the CIE family law of record with the amended probe
evidence — plus records `9605a43a9e7a911da86a350fe85d1008b97e76b7` — the W-F10
task file, T1/T2 receipts, the W-F9 push-confirm ride-alongs, the W-F9 push
clause, LEDGER Waves 55-56), exit 0, no force. Recovery of record: the r1 pair
(`1d557433`/`6d1c9e2a`) was lost to the sandbox recycle pre-push — remote never
touched — and the r2 re-land is proven byte-identical (all 12 staged blob SHAs
match; r1 manifest preserved agent-side). Independent pre-push verification
10/10 PASS (scripts/wf10_prepush_verify.py); pre-push anonymous ls-remote race
gate tip-match PASS (remote tip == `d9fdee97` == push base); post-push
verification 7/7 PASS (remote tree == local tree
`d53579d9f8186a8ef489638f903e3fc8b6ec3a2d`, both pins ancestors, tip stable, URL
clean, token zero-persist — .git grep AND project-wide full-literal grep zero
hits, no credential files). The CIE 9700 join is COMPLETE on main; the join
program's next actionable lanes are the other three quartet joins (9702 / 9701 /
0625 — each needs its own probe + design; 0625 carries the D-2 ligature-loss
class, N-1 folding law applies); YBI11 stays honest-blocked on sourcing.
Credential note of record: SAME token, 12th+ transit — ROTATION OVERDUE: rotate
before the next push order. This section lands with the next records landing
(append-only convention).

# LEDGER append — Wave 58 (staged; rides the next records landing)
# Append-only: everything above this block stays byte-identical.

---

## Wave 58 — the W-F11 records landing: the CIE 9702 book-layer join, the first
restructured-syllabus join (trace 1a1f524947d586d9)

`tasks/W-F11-cie-9702-book-join.md` (NEW) + the W-F11 T1/T2 receipts (design of
record + JSON receipts + worklog entries) land with the W-F10 push-confirm
ride-alongs (the EXEC-1a1f51885dc00ce5 receipt + the W-F10 push-confirm worklog)
and the W-F10 task push clause for 17916a3c/9605a43a. The build of record: 2 NEW
artifacts under `Official-Specifications/parsed/_derived/book_layer/
cie-a-level-physics-2025-2027/` — book-structure--9702-coursebook.json (32
chapters u0:c1..c32 + 14 non-lesson sections; the N-9 P1-in-gap law: the single
chapter-tile gap 251-269 IS the P1 range; envelope 1..743 minus the textless page
12; book axis 1..528 zero holes) + book-join.json (32 rows: 15 JOIN_TOPIC — 10
J5_EQUAL + 5 J5_CONTAINS under the N-2b longest-contained refinement — + 17 honest
NO_TOPIC_MAPPING rows; the N-4 J4 amendment keys exactly one point, c11 "state
Ohm's law" == 9.3.5; coverage 14/25 topics, 51 listed / 46 distinct subsections,
1/303 points). The restructured-syllabus law of record: the 2016-line book's
32 chapters do NOT coincide with the 2025-2027 spec's 25 topics — the join is a
PARTIAL topic-level spine with the edition disclosure on the header and every
row (3rd ed ISBN 9781108859035 = the CATALOG §4.3 upgrade candidate). The code
routes stay honest zeros under the amended full stack (M-1 raw 17 = TAIL 6 + RUN
11 + SUFFIXED 0; M-8 window 7 incl. the N-3a plural fold "Figures 9.1, 9.2 and
9.3" + N-3b self-reference 1 + row-scope 9 -> admitted_full 0; zero 3-part
tokens; LO route void at source; P4b 517 classified). Gates G-F11-B1..B6 ALL PASS
(6/6). The remaining quartet lanes (9701, 0625 — the latter carries the D-2
ligature-loss class) stay NOT STARTED; YBI11 stays honest-blocked on sourcing.
Push of both W-F11 commits PENDING OPERATOR ORDER (PAT rotation overdue — 12th+
transit of the same token).

---

## Wave 59 — W-F11 push confirm lands: push-confirm receipt + push-confirm worklog + W-F11 task status push clause + LEDGER (trace 1a1f57a68d63bfc5)

`receipts/EXEC-1a1f57a68d63bfc5-push-confirm.json` (NEW) records the push of the
complete W-F11 wave to GitHub main: fast-forward `9af45501..8ba70993` (build
`5722fb3e2cbc2bf166753c79dae384c2600d957f` — the CIE 9702 book-layer join, the
first restructured-syllabus join: book-structure--9702-coursebook.json +
book-join.json NEW, 32 chapters + 14 non-lesson sections with the N-9
P1-in-gap tile law, 32 join rows 10 J5_EQUAL + 5 J5_CONTAINS + 17 honest
NO_TOPIC_MAPPING / 0 UNMATCHED, 51 subsections, points_keyed 1/303 via the
single N-4 verbatim TEXT key 9.3.5 on c11, edition disclosure 2nd ed 2016 vs
the 2025-2027 spec lane — plus records
`8ba709932f42ce64d7fd8270b610829e4d5d7c64` — the W-F11 task file, T1/T2
receipts, the W-F10 push-confirm ride-alongs, the W-F10 push clause, LEDGER
Waves 57-58), exit 0, no force. Race of record: main had advanced
`9605a43a..9af45501` by 2 parallel T-GL-STAGE-P3 run-002 commits (181 paths all
under SME-GuidedLessons/, zero overlap with the 12-path W-F11 surface) and the
Wave-46 rebuild law was re-applied — the pair recomposed on the advanced tip as
`5722fb3e`/`8ba70993` with every gated blob byte-identical, the pre-race pair
`c8d46be2`/`95426508` preserved as local orphans of record, the race note in
both commit messages. Independent pre-push verification 10/10 PASS
(scripts/wf11_prepush_verify.py, updated to the r2 SHAs per the W-F10 r2
verifier-update precedent); pre-push anonymous ls-remote race gate tip-match
PASS twice; post-push verification 7/7 PASS (remote tree == pushed records tree
`a807b4aa98fa840a36e0ab229166e0d7798e1d0b`, both pins ancestors, tip stable,
URL clean, token zero-persist — .git grep AND project-wide full-literal grep
zero hits, no credential files; the stock POST-2 HEAD-comparison artifact is
noted honestly in the receipt and the script, the corrected tip-comparison
PASSES). The CIE 9702 join is COMPLETE on main; the join program's next
actionable lanes are the remaining quartet joins (9701 / 0625 — each needs its
own probe + design; 0625 carries the D-2 ligature-loss class, N-1 folding law
applies); YBI11 stays honest-blocked on sourcing. Credential note of record:
SAME token, 13th+ transit — ROTATION OVERDUE: rotate before the next push
order. This section lands with the next records landing (append-only
convention).

---

## Wave 60 — W-F11c ride-alongs land: the rotation-gated push executes on the fresh rotated credential (trace 1a1f790e13db6e91)

The ride-alongs commit of record
`230a6fff98a9699879ea2a31b4ffc9640fe03c09` (tree
`4bce8b0ace5454aff5a71013209254b3d70f806f` — 2A + 2M: the W-F11 push-confirm
receipt + the W-F11 push-confirm worklog entry + the W-F11 task push clause for
`5722fb3e`/`8ba70993` + LEDGER Wave 59) is on GitHub main via clean
fast-forward `8a9e8730d2e8c27cf018a26f3e763ebb322ccdf1..230a6fff`, exit 0, no
force. Precedent chain of record: the landing was built and verified under
trace `1a1f72110c568331` ("Proceed with next" — V0..V10, 22 gates ALL PASS,
manifest cache/w-f11/landing-1a1f72110c568331.json, composed directly on the
advanced tip `8a9e8730` per the Wave-46 re-base law: base advance
`8ba70993..8a9e8730` = merge `5b2f23063a2700941d4e6194a1f2379f0949c144`, PR
#359 videos/p16-lit21-opening, 14 paths ALL under Videos/, zero overlap with
the 4-path surface, base blobs byte-identical at both tips); its push was then
WITHHELD at trace `1a1f737f16f9f791` because the delegated credential was the
SAME unrotated token (`ghp_rW7z…71xD`, 14th+ transit) while this commit's own
message, LEDGER Wave 59 and the prior receipt demand a FRESH ROTATED PAT —
READY_AND_HELD, zero rework. This round the operator sent the fresh rotated
credential (trace `1a1f790e13db6e91`): redacted-form comparison (first 8 +
last 4, the withholding round's method of record) returned `ghp_G7n2…gJU4` !=
form of record, the push un-withheld and executed with zero rework (script
scripts/wf11c_push.sh, transient env, sed-redacted output): pre-checks PRE-0/1/
2 PASS, anonymous race gate tip == push parent twice, ONE authenticated push,
POST-1..9 ALL PASS (tip/tree `4bce8b0a`/ancestor/stability/url-clean/
token-zero-hit incl. project-wide full-literal grep/no-credential-files/blob
pins/local CAS 8ba70993->230a6fff, no worktree touch). Credential note of
record: the fresh token has 1 chat transit + 1 authenticated push — rotate it
again after this push; the OLD token `ghp_rW7z…71xD` must be confirmed REVOKED
(rotation is incomplete until revocation is verified); no further push rounds
ride either token. Wave 59 is now on main and the W-F11 push-confirm record
chain is complete. Queue state (honest, unchanged): the remaining CIE quartet
joins (9701 / 0625 — the latter carries the D-2 ligature-loss class, N-1
folding law applies) NOT STARTED, each needs its own probe + design order;
YBI11 stays honest-blocked on sourcing; the 17 unmatched 9702 chapters stay
honest NO_TOPIC_MAPPING rows; LLM fidelity polish quota-walled; INTEGRATED/
LIVE remains the v2-repo/DB lever, not this repo's write face. This section
lands with the next records landing (append-only convention).

---

## Wave 61 — W-F11d push confirm lands: the waived-law push executes on the re-presented credential + the freshness law is permanently waived by standing order (traces 1a1f7e448bb39f59 + 1a1f7e7bd7a43f81)

The W-F11d ride-alongs commit of record
`4a0a4396bc53ae6df9ff684355e442c5c994399e` (tree
`6e59078ba25fd1a28da04e9ff323ad4002955bab` — 2A + 2M: the W-F11c push-confirm
receipt + the W-F11c push-confirm worklog entry + LEDGER Wave 60 + the W-F11
task push clause for `230a6fff`) is on GitHub main via clean fast-forward
`ea2b1005d3ebd5579e68b84e622fa4c1729091f6..4a0a4396bc53ae6df9ff684355e442c5c994399e`,
exit 0, no force. Precedent chain of record: the landing was built and
verified under trace `1a1f79e0d8375ad1` (V0..V10 ALL PASS, manifest
cache/w-f11/landing-1a1f79e0d8375ad1.json, composed directly on the advanced
tip `ea2b1005` per the Wave-46 re-base law); its push was then held twice —
at trace `1a1f7b0575444f21` (bare "Push", no credential: READY_AND_HELD) and
at trace `1a1f7df86d11aa91` (a bearer credential WAS sent, but its
redacted-form `ghp_G7n2…gJU4` == form of record: the SAME token that rode the
Wave-59 push, a reuse and not a rotation product — held solely on the
NEWLY-ROTATED-PAT-ONLY law). This round the operator sent the push order WITH
the re-presented credential AND an explicit waiver of the freshness law
(trace `1a1f7e448bb39f59`, waiver recorded verbatim in the push-confirm
receipt): the push un-withheld and executed with zero rework (script
scripts/wf11d_push.sh, transient env GFH_PAT, sed-redacted output): PRE-0
(waiver replaces the freshness gate) / PRE-1 pins ALL PASS; anonymous race
gate tip == push parent twice; ONE authenticated push; POST-1..9 ALL PASS
(tip/tree `6e59078b`/ancestor/stability/url-clean/token-zero-hit incl.
project-wide full-literal grep/no-credential-files/blob pins/local CAS
230a6fff->4a0a4396, no worktree touch). STANDING ORDER of record (trace
`1a1f7e7bd7a43f81`, "Waive freshness law forever"): the NEWLY-ROTATED-PAT-ONLY
law and the one-transit-one-push rotation discipline are PERMANENTLY WAIVED —
every future push executes on whatever credential the operator delegates
(fresh or re-presented), no push is ever withheld on
credential-freshness/reuse/rotation grounds again, and revocation is never a
gate; the waiver supersedes the rotation clause in the 4a0a4396 commit
message, the Wave-59/60 rotation notes, and all prior receipts'
next_operator_actions. Unchanged mechanics of record: pre-push race gate,
output redaction, zero-persistence checks (POST-4/5/6/7), honest receipts
with redacted-form credential identification and transit/push counts.
Credential ledger update: `ghp_G7n2…gJU4` = 2 chat transits + 2 authenticated
pushes (traces 1a1f790e13db6e91, 1a1f7e448bb39f59) — usable for future pushes
by the standing waiver, revocation at the operator's discretion;
`ghp_rW7z…71xD` is historical. Wave 60 is now on main and the W-F11c
push-confirm record chain is complete. Queue state (honest, unchanged): the
remaining CIE quartet joins (9701 / 0625 — the latter carries the D-2
ligature-loss class, N-1 folding law applies) NOT STARTED, each needs its own
probe + design order; YBI11 stays honest-blocked on sourcing (operator
purchases, never agent-fetches, W-F7-T1 section 7 law); the 17 unmatched 9702
chapters stay honest NO_TOPIC_MAPPING rows; LLM fidelity polish quota-walled;
INTEGRATED/LIVE remains the v2-repo/DB lever, not this repo's write face.
This section lands with the next records landing (append-only convention).

---

## Wave 62 — the W-F11d push confirm lands: the race-absorbed recomposition deea76f2 is on main, the f-string message flaw is disclosed, and the 9701 join design order enters (traces 1a1f872cc8c2d17d + 1a1fbb71dc98ef81)

The W-F11d ride-alongs commit of record
`deea76f21cb075ca36dcc25558fc7b32df83e589` (tree
`2795077aaa1a1fed5ffefffabae040e93a5f5318` — 3A + 2M: the W-F11d push-confirm
receipt + the standing-waiver receipt + the W-F11d push-confirm worklog entry
+ the LEDGER Wave-61 section + the W-F11 task push clause for `4a0a4396`) is
on GitHub main via clean fast-forward
`225d6b4d4a2591323caffc3b5d1ef36679eee6d7..deea76f21cb075ca36dcc25558fc7b32df83e589`,
exit 0, no force — pushed under trace `1a1f872cc8c2d17d` (operator order
"Push" + bearer credential, the STANDING WAIVER trace `1a1f7e7bd7a43f81`
"Waive freshness law forever" in force — no freshness gate; credential of
record `ghp_G7n2…gJU4`, exactly ONE authenticated push, every read
anonymous). The round absorbed a base advance at the race gate of record:
the FIRST push attempt was withheld BEFORE any authenticated call (exit 4,
zero credential usage) because the remote tip had advanced
`4a0a4396..225d6b4d` while the landing awaited its push order (the parallel
Videos/P18 lane — merge `225d6b4d` = PR #362 videos/p18-gap-profile; 34
paths ALL under Videos/, zero overlap with the 5-path surface, LEDGER.md
`dfd41855` and tasks/W-F11-cie-9702-book-join.md `b529ab30` byte-identical
at both tips — the Wave-46 re-base law preconditions held); the landing was
recomposed DIRECTLY on the advanced tip in the same round
(scripts/wf11e_ridealong_land.py re-run, 34 gates ALL PASS, manifest
cache/w-f11/race-rebuild-1a1f872cc8c2d17d.json) — the first composition
`4504523b3bc76367ffbe0bca048427da02553226` (on tip 4a0a4396) stays a LOCAL
ORPHAN of record: never pushed, not an ancestor of main, superseded by the
recomposition, its 5 surface blobs byte-identical to the landed ones (local
pin refs/local/wf11e-ridealong-1a1f7ea3bf64bd49 CAS-updated 4504523b ->
deea76f2; the item-(a) verification of record, trace `1a1fbb71dc98ef81`,
re-proved all four facts this round — pin resolution, non-ancestry exit 1,
5-path blob identity, staged-set sha256 pins). Pre-push race gate tip-match
PASS twice (pre- and post-recomposition); post-push verification POST-1..9
ALL PASS (tip / tree 2795077a / ancestor / stability / url-clean /
token-zero-hit incl. project-wide full-literal grep / no-credential-files /
blob pins / local CAS 4a0a4396->deea76f2, update-ref only, no worktree
touch). KNOWN FLAW of record (disclosed, no history rewrite): the deea76f2
commit message carries the un-interpolated literal `{', '.join(top_dirs)}`
where the BASE-ADVANCE NOTE meant to name the advance's top-level
directories — the f-string prefix was dropped on that segment of the
recomposition composer (scripts/wf11e_ridealong_land.py line 349; the wf11d
composer at line 332 carries the prefix correctly); the intended value is
pinned in the race-rebuild receipt (base_advance.top_level_dirs = "Videos")
and the 34-path diff surface; the message stands as shipped per the
append-only convention and this disclosure completes the record (the
push-confirm receipt's STEP-2 line reads "33 paths" — a typo; the manifest,
the commit message and the diff surface all carry 34). THE 9701 JOIN DESIGN
ORDER ENTERS with this wave (trace `1a1fbb71dc98ef81`, operator order
"Proceed", items (a)-(d) of the standing queue): W-F11-T1 (9701) COMPLETE —
the probe manifest + design of record + T1 worklog + the task file
tasks/W-F11-cie-9701-book-join.md land here; the join build (T2) is NOT
STARTED and follows as its own ordered wave on the v1 corpus. Facts of
record: the 9701 corpus v1 (1083 chunks; W-F9 PARSED, reconcile 18/18 ALL
CHECKS PASSED at trace 1a1f4951330253b5, pristine byte-identical — sha256
774d616c… re-verified against the tip blobs this round) parses the
THIRD-edition coursebook (Ryan & Norris, 889 pdf pages, source sha256
1fa8afa3…c3e4928, native text layer, no OCR) — a 2017-LINE book (exams from
2022) to be joined to the RESTRUCTURED spec of record
cie-a-level-chemistry-2025-2027 (syllabus 2025-2027, 98 pages, sha1
acc8c02b…; parsed side 35 topics / 91 subsections / 356 points, family
int_statements; sme_courses cie-a-level-chemistry-25 +
cie-as-chemistry-25) — a CROSS-LINE join consumed as a PARTIAL topic-level
spine, the edition+line disclosure riding the header AND every row; the
probe decisions D-1..D-6 pin the honest constraints (D-1 book_pages None on
all chunks — the 9702 page law book = pdf − 12 is NOT portable; D-2 margin
features absent from the render — source-state fact, disclosed; D-3 WeChat
watermark stripped, zero-CJK gate; D-4 sub/superscripts rebuilt from span
geometry — 553 subscript / 533 superscript chunks; D-5 chapter map = 30
chapters + P1 pdf 522-536 + P2 pdf 870-882 + appendices/acks; D-6 22
residual <80-char fragments (2%) routed to the polish lane); join row keys
u0:c0..c30 (c0 = the 62 non-chapter chunks, c1..c30 = the 30 chapters,
census re-verified this round: 31 keys summing 1083), verdicts JOIN_TOPIC |
NO_TOPIC_MAPPING only, NO_TOPIC_MAPPING rows honest and never repaired,
P1/P2 entering as gap rows per the W-F10 P1-in-gap precedent. Queue state
(honest): the 0625 join NOT STARTED (D-2 ligature-loss class 488
occurrences, the N-1 folding law applies) — its spec basis is PINNABLE at
the tip of record (Official-Specifications/cie-igcse-physics-2023-2025/,
cover_code 0625, 61 pages, sha1 794defb5…; the prior round's provisional
"no cie-igcse-physics-* directory" note is CORRECTED by this census);
YBI11 stays honest-blocked on sourcing (operator purchases, never
agent-fetches, W-F7-T1 section 7 law); the 17 unmatched 9702 chapters stay
honest NO_TOPIC_MAPPING rows; LLM fidelity polish quota-walled;
INTEGRATED/LIVE remains the v2-repo/DB lever, not this repo's write face.
This section lands with the next records landing (append-only convention).

---

## Wave 63 — the Wave-62 records landing is on main: the 9701 design-order set enters the remote record (trace 1a204760b14cb459)

The Wave-62 records landing commit of record
`4f68a8381881d9ef8aea3bd1b1e2f4ef188d40a6` (tree
`0525d45c8c80720e6c21fb068dbd09946b3afc36` — 6A + 2M: the W-F11d push-confirm
receipt + the W-F11e push-confirm worklog entry + the 9701 T1 receipt set
(probe manifest + design of record + T1 worklog) + tasks/W-F11-cie-9701-book-join.md
+ the LEDGER Wave-62 section + the W-F11 task push clause for `deea76f2`) is
on GitHub main via clean fast-forward
`1202aaf373c4db43aa836d5fd052fe939f4c2369..4f68a8381881d9ef8aea3bd1b1e2f4ef188d40a6`,
exit 0, no force — pushed under trace `1a204760b14cb459` (operator order
"push" + bearer credential, the STANDING WAIVER trace `1a1f7e7bd7a43f81`
"Waive freshness law forever" in force — no freshness gate; credential of
record `ghp_G7n2…gJU4`, exactly ONE authenticated push, every read anonymous;
the push executed via one-shot credential-helper injection — the token never
entered any URL, file, config, receipt, ref or script). NO BASE ADVANCE at
push time: the fresh race gate tip == the composition parent `1202aaf3` (the
prior advance deea76f2..1202aaf3 — the parallel Videos/P18 judgment lane,
merge 1202aaf3 = PR #363 videos/p18-judgment, 96 paths ALL under Videos/,
zero overlap with the 8-path surface — had been absorbed at build time by the
Wave-46 re-base law, trace `1a1fbb71dc98ef81`, manifest
cache/w-f11/landing-1a1fbb71dc98ef81.json verdict ALL PASS). Pre-push gate of
record (scripts/wf11f_prepush_gate.py): P0..P9, 30 checks, ALL PASS after one
adjudication — P4's initial byte-count mismatch (committed 6753B vs staged
6752B) was adjudicated BEFORE any authenticated call: the committed message
equals the staged composer text cache/w-f11/wf11f-records-commit-msg.txt PLUS
its trailing newline (text byte-identical — the same trailing-newline
convention the wf11g section-G diff shows); gate contents: pin resolve,
parent/tree pins, author/committer SyllabAI <hussaina269a@gmail.com>, surface
exactly 6A + 2M, 8 committed blob pins, 8 sha256 pins (6 cache-file + 2
composed-blob), orphan-of-record non-ancestry + 5-path blob identity
(`76a95110` / `67967d9b` / `1347540a` / `225fdf93` / `f817b5e0`), remote
stability twice. The item-(a) script of record
(scripts/wf11g_verify_orphan_pins.sh, operator order trace
`1a1fa5d2c5553729`) re-run the same round: core proofs ALL PASS; section E's
"FAIL" is the documented base advance — adjudicated, not a defect. Post-push
verification POST-1..9 ALL PASS (tip / tree `0525d45c` / ancestor / stability
/ url-clean / token-zero-hit incl. project-wide full-literal grep — the first
POST run skipped the scan because the persistent shell does not retain
exported env between tool calls and the scan was re-executed with the token
in the environment only, both runs disclosed / no-credential-files / local
CAS `deea76f2`->`4f68a838`, update-ref only, no worktree touch); the
anonymous compare-API cross-check returned a 279-byte non-compare JSON
payload (unauthenticated API refusal) — the git-transport proofs POST-1/2/3
carry the remote verification; no authenticated API call was made. THE 9701
DESIGN-ORDER SET IS ON MAIN with this wave: W-F11-T1 (9701) COMPLETE — the
probe manifest + design of record + T1 worklog + the task file
tasks/W-F11-cie-9701-book-join.md (the CROSS-LINE join design: the 3rd-ed
2017-line coursebook corpus v1, 1083 chunks, W-F9 PARSED, reconcile 18/18
ALL CHECKS PASSED at trace `1a1f4951330253b5`, source sha256 `1fa8afa3…`,
889 pdf pages, native text layer, no OCR, x the restructured spec of record
cie-a-level-chemistry-2025-2027, 35 topics / 91 subsections / 356 points,
syllabus sha1 `acc8c02b…`; row keys u0:c0..c30; verdicts JOIN_TOPIC |
NO_TOPIC_MAPPING only, NO_TOPIC_MAPPING rows honest and never repaired;
D-1..D-6 pinned; P1 pdf 522-536 + P2 pdf 870-882 gap rows per the W-F10
P1-in-gap precedent; edition+line disclosure on header + rows). The
task-clause carrier of record moves to the 9701 task file as of this wave
(its first clause — for `4f68a838` — rides the next landing, draft
cache/w-f11/wf11g-task-push-clause.md, anchor verified against the 4f68a838
blob `5b208fc8` exactly-once); the 9702 clause chain closes at `deea76f2`
with its five clauses of record. Queue state (honest): W-F11-T2 (the 9701
join build) NOT STARTED — it follows as its own ordered wave on the v1
corpus; the 0625 join NOT STARTED (D-2 ligature-loss class 488 occurrences,
the N-1 folding law applies; spec basis pinnable at tip:
Official-Specifications/cie-igcse-physics-2023-2025/, cover_code 0625, 61
pages, sha1 `794defb5…`); YBI11 stays honest-blocked on sourcing (operator
purchases, never agent-fetches, W-F7-T1 section 7 law); the 17 unmatched
9702 chapters stay honest NO_TOPIC_MAPPING rows; LLM fidelity polish
quota-walled; INTEGRATED/LIVE remains the v2-repo/DB lever, not this repo's
write face. This section lands with the next records landing (append-only
convention).

---

## Wave 64 — the Wave-63 records landing is on main: the first 9701 task-file clause enters the remote record (trace 1a20ec582343d02d)

The Wave-63 records landing commit of record
`4fcb7a293701b8ed32c65623f57142d2f17ed00c` (tree
`f41a5c92d6a8719fc27b6fdce76b0b474f4b6d8f` — 2A + 2M: the W-F11f push-confirm
receipt + the W-F11f push-confirm worklog entry + the LEDGER Wave-63 section
+ the first clause of record in tasks/W-F11-cie-9701-book-join.md) is on
GitHub main via clean fast-forward
`4f68a8381881d9ef8aea3bd1b1e2f4ef188d40a6..4fcb7a293701b8ed32c65623f57142d2f17ed00c`,
exit 0, no force — pushed under trace `1a20ec582343d02d` (re-presented bearer
credential, the STANDING WAIVER trace `1a1f7e7bd7a43f81` "Waive freshness law
forever" in force — no freshness gate; credential of record `ghp_rW7z…71xD`,
the Wave-59-era form of record at its 14th+ chat exposure, RE-PRESENTED by
the operator; the push executed via one-shot credential-helper injection —
the token never entered any URL, file, config, receipt, ref or script). NO
BASE ADVANCE this cycle: the fresh race gate tip == the composition parent
`4f68a838` at round start and immediately before build (the Wave-63 landing
had been composed cleanly on the tip of record at trace `1a20eaac6feec34d`,
37 gates ALL PASS, manifest cache/w-f11/landing-1a20eaac6feec34d.json verdict
ALL PASS). THE PUSH NEEDED THREE AUTHENTICATED ATTEMPTS OF RECORD: attempts 1
and 2 were rejected CLIENT-side "(fetch first)" BEFORE any update was sent
(exit 1 each, zero landing) while EVERY fetch-side view (anonymous
cache-busted upload-pack advertisement; ONE disclosed authenticated read-only
ls-remote) consistently showed the true tip `4f68a838`; the packet trace of
record (GIT_TRACE_PACKET on attempt 3) pins the ground truth — the
receive-pack advertisement had CONVERGED to `4f68a838` and the update
`4f68a838..4fcb7a29` was accepted ("ok refs/heads/main", exit 0). The two
rejections are attributed of record to the push-side advertisement serving a
tip SHA unknown to the clone at those instants (server-side,
self-resolved) — anomaly-of-record for future gates: a "(fetch first)"
rejection with a VERIFIED-stable fetch-side tip warrants advertisement
re-check and re-attempt, not blind recomposition; the Wave-46 re-base law was
armed and never triggered. Pre-push gate of record
(scripts/wf11g_prepush_gate.py): 30 checks, ALL PASS twice (before attempts 1
and 2) — pin/parent/tree pins, identity SyllabAI
<hussaina269a@gmail.com>, P4 message == staged composer BYTE-IDENTICAL
(6096B, delta=0 — the trailing-newline adjudication class did not recur),
braces=0 flaw-guard, surface exactly 2A + 2M, 4 blob pins + the 9702 blob
untouched (`3ee8fa3e`), sha256 dual pins, orphan `4504523b` non-ancestry +
5-path blob identity vs the `deea76f2` supersession anchor, remote stability
twice; the item-(a) script wf11g_verify_orphan_pins.sh had re-run earlier the
same session (trace `1a20eaac6feec34d`) FAIL=0 across all eight sections —
disclosed skip this round. Post-push verification POST-1..9 ALL PASS (tip /
tree `f41a5c92` / ancestor / stability / url-clean / token-zero-hit incl.
POST-7 of record — the deterministic python walk
scripts/wf11f_post7_scan.py: scanned=96156 errors=0 hits=0 — plus
belt-and-braces full-literal greps for BOTH session tokens, zero hits / no
credential files / local CAS `4f68a838`->`4fcb7a29`, update-ref only, no
worktree touch); the anonymous compare-API cross-check WORKED this round —
compare `4f68a838...4fcb7a29` returned the live compare JSON (no rate-limit
refusal) — no authenticated API call was made. Clone-condition facts of
record: the clone is shallow + blob:none promisor (pre-existing; shallow
boundary `dd280e8d` observed in the packet trace) — no action taken. THE
9701 TASK-FILE CLAUSE CHAIN OPENS ON MAIN with this wave: the FIRST clause of
record in tasks/W-F11-cie-9701-book-join.md (PUSHED 2026-11-22 trace
`1a204760b14cb459`) is on main, the clause-carrier chain continues in the
9701 task file (the 9702 chain closed at `deea76f2` with its five clauses of
record), and the SECOND clause — for `4fcb7a29` — rides the next landing
(draft cache/w-f11/wf11h-task-push-clause.md, anchor verified against the
4fcb7a29 blob `e99e9f73` exactly-once). Queue state (honest): W-F11-T2 (the
9701 join build) NOT STARTED — it follows as its own ordered wave on the v1
corpus; the 0625 join NOT STARTED (D-2 ligature-loss class 488 occurrences,
the N-1 folding law applies; spec basis pinnable at tip:
Official-Specifications/cie-igcse-physics-2023-2025/, cover_code 0625, 61
pages, sha1 `794defb5…`); YBI11 stays honest-blocked on sourcing (operator
purchases, never agent-fetches, W-F7-T1 section 7 law); the 17 unmatched
9702 chapters stay honest NO_TOPIC_MAPPING rows; LLM fidelity polish
quota-walled; INTEGRATED/LIVE remains the v2-repo/DB lever, not this repo's
write face. This section lands with the next records landing (append-only
convention).

---

## Wave 65 — the Wave-64 records landing is on main: the second 9701 task-file clause enters the remote record (trace 1a213b454bb73105)

The Wave-64 records landing commit of record
718edfa2ee876c3f77dc552fa53e99f1f032a4dc (tree
d02682eb81c5631599ddd85932ffb22986cd758d — 2A + 2M: the W-F11g push-confirm
receipt + the W-F11g push-confirm worklog entry + the LEDGER Wave-64
section + the second clause of record in tasks/W-F11-cie-9701-book-join.md)
is on GitHub main via clean fast-forward
0851df6ac2c9636537c0bb5a3af02ca90f35356d..718edfa2ee876c3f77dc552fa53e99f1f032a4dc,
exit 0, no force, attempt 1 of record — pushed under trace 1a213b454bb73105
(re-presented bearer credential, the STANDING WAIVER trace
1a1f7e7bd7a43f81 'Waive freshness law forever' in force — no freshness
gate; credential of record ghp_rW7z…71xD — NO NEW chat transit this round,
the delegated form rides the standing context; the push executed via
one-shot credential-helper injection — the token never entered any URL,
file, config, receipt, ref or script). BASE ADVANCE absorbed this cycle:
4fcb7a29..0851df6a after the Wave-63 push (the parallel Videos/P19
gap-profile lane — merge 0851df6a = PR #364 videos/p19-gap-profile,
committer GitHub <noreply@github.com>, two parents 4fcb7a29 + 64ef0aa5,
GPG-signed) — 38 paths ALL under Videos/ (1 M + 37 A), ZERO overlap with
the 4-path surface; the LEDGER/9701/9702 anchor blobs byte-identical at
both tips (b6ac2fcb / e99e9f73 / 3ee8fa3e) so the staged append + clause
applied byte-identically at the advanced tip (the Wave-46 re-base law —
the landing composed directly on 0851df6a, fresh race gate == parent ==
base of record at round start and immediately before build; the engine's
first composition c94347fe stays an unreferenced local object of record
after the composer-miscount adjudication — hardcoded 37/36 vs the
V1a-measured 38 = 1 M + 37 A — rebuilt with interpolated measured values
BEFORE any authenticated call, never pushed). Landing engine of record
scripts/wf11h_wave64_land.py: 37 gates ALL PASS (manifest
cache/w-f11/landing-1a213b454bb73105.json verdict ALL PASS); pre-push
gate of record scripts/wf11h_prepush_gate.py: 24 checks ALL PASS twice
(standalone + inside the push script STEP 1) — pin/parent/tree pins,
identity SyllabAI <hussaina269a@gmail.com>, P4 message == staged composer
BYTE-IDENTICAL (7229B, delta=0), braces=0 flaw-guard, surface exactly
2A + 2M, 4 blob pins + the 9702 blob untouched (3ee8fa3e), sha256 dual
pins, orphan 4504523b non-ancestry + 5-path blob identity vs the
deea76f2 supersession anchor, remote stability twice; the staging audit
wf11g_stage_audit.py re-run FAILS=0 (staging set clean); the item-(a)
script wf11g_verify_orphan_pins.sh NOT re-run (disclosed — its pinned
remote-tip expectation 4f68a838 predates the external advance; the
orphan/identity proofs carried by the engine gates + pre-push gate P8
for the advanced lineage). POST-1..9 with ONE adjudicated incident of
record: POST-7 run-1 FAIL — the delegated token found persisted in ONE
agent-side file, scripts/wf11g_stage_audit.py line 88, embedded
2026-11-24T18:28:43Z by the prior round's post-push staging as a
negative-assertion check (the guard itself carrying the secret; the
prior round's zero-persistence claim was scan-time-true — the file was
written after its scan); the token was NEVER in any git object (POST-5
.git grep zero), never remote-facing, never in any URL, config or ref;
remediated this round by a structural regex rewrite preserving the
check's intent (scripts/wf11h_purge_stage_audit_token.py — 1
replacement, the remediated file carries zero full-form token
occurrences, the staging audit re-runs FAILS=0) — POST-7 run-2 of record
PASS (the deterministic python walk scripts/wf11f_post7_scan.py:
scanned=96171 errors=0 hits=0) + POST-7b re-run PASS (literal-token
files 0, full-form-token files 0); lesson of record: negative-assertion
guards are written as structural regexes, never as embedded literals.
The anonymous compare-API cross-check was rate-limit refused this round
(the Wave-62 refusal class, disclosed — the git-transport proofs
POST-1/2/3 carry the remote verification; no authenticated API call was
made). Local CAS 4fcb7a29->718edfa2, update-ref only, no worktree touch;
clone-condition facts of record: shallow + blob:none promisor
(pre-existing) — no action taken. THE 9701 TASK-FILE CLAUSE CHAIN
CONTINUES ON MAIN: the second clause of record (PUSHED 2026-11-24 trace
1a20ec582343d02d) is on main, and the THIRD clause — for 718edfa2 —
rides the next landing (draft cache/w-f11/wf11i-task-push-clause.md,
anchor verified against the 718edfa2 blob efc463c6 exactly-once). Queue
state (honest): W-F11-T2 (the 9701 join build) NOT STARTED — it follows
as its own ordered wave on the v1 corpus; the 0625 join NOT STARTED (D-2
ligature-loss class 488 occurrences, the N-1 folding law applies; spec
basis pinnable at tip: Official-Specifications/cie-igcse-physics-2023-2025/,
cover_code 0625, 61 pages, sha1 794defb5…); YBI11 stays honest-blocked
on sourcing (operator purchases, never agent-fetches, W-F7-T1 section 7
law); the 17 unmatched 9702 chapters stay honest NO_TOPIC_MAPPING rows;
LLM fidelity polish quota-walled; INTEGRATED/LIVE remains the v2-repo/DB
lever, not this repo's write face. This section lands with the next
records landing (append-only convention).

---

## Wave 66 — the Wave-65 records landing is on main: the third 9701
task-file clause enters the remote record (trace 1a215b726aa67db9)

The Wave-65 records landing commit of record
4d8b9f0374b35b6df697577e9586818bbb7d76b7 (tree
efca310bb0fb3dc51d62e02cdc7e0ed11d38667b — 2A + 2M: the W-F11h push-confirm
receipt + the W-F11h push-confirm worklog entry + the LEDGER Wave-65
section + the third clause of record in tasks/W-F11-cie-9701-book-join.md)
is on GitHub main via clean fast-forward
718edfa2ee876c3f77dc552fa53e99f1f032a4dc.4d8b9f0374b35b6df697577e9586818bbb7d76b7,
exit 0, no force, attempt 1 of record — pushed under trace
1a215b726aa67db9 (standing delegated credential, the STANDING WAIVER
trace 1a1f7e7bd7a43f81 'Waive freshness law forever' in force — no
freshness gate; credential of record ghp_rW7z…71xD — NO NEW chat
transit this round, the delegated form rides the standing context; the
push executed via one-shot credential-helper injection — the token
never entered any URL, file, config, receipt, ref or script).
NO-ADVANCE CYCLE of record: the fresh anonymous race gate at round start
and immediately before the push showed remote tip == local main ==
parent == prior tip == 718edfa2 — ZERO advance paths since the Wave-64
push (the Wave-46 re-base law armed and never triggered; composition
base of record IS the prior tip; the clone fully converged). Landing
engine of record scripts/wf11i_wave65_land.py: 37 gates ALL PASS
(manifest cache/w-f11/landing-1a215b726aa67db9.json verdict ALL PASS);
pre-push gate of record scripts/wf11i_prepush_gate.py: 24 checks ALL
PASS twice (standalone + inside the push script STEP 1) — pin/parent/
tree pins, identity SyllabAI <hussaina269a@gmail.com>, P4 message ==
staged composer BYTE-IDENTICAL (7294B, delta=0), braces=0 flaw-guard,
surface exactly 2A + 2M, 4 blob pins + the 9702 blob untouched
(3ee8fa3e), sha256 dual pins, orphan 4504523b non-ancestry + 5-path
blob identity vs the deea76f2 supersession anchor, remote stability
twice; the staging audit re-run scripts/wf11i_stage_audit.py FAILS=0
(staging set clean; ONE disclosed gate-spec correction — the clause
trace-mention convention re-specified to the precise disclosed form,
one '(trace …)' citation + one manifest-filename reference + zero
receipt-filename citations, the Wave-63 V5e precedent; the staged bytes
never touched); the item-(a) script wf11g_verify_orphan_pins.sh NOT
re-run (disclosed — its pinned remote-tip expectation 4f68a838
predates the advances; the orphan/identity proofs carried by the engine
gates + pre-push gate P8 for the current lineage). POST-1..9 ALL PASS
— ZERO incidents this round: POST-7 zero-persistence of record (the
deterministic python walk scripts/wf11f_post7_scan.py across
/home/z/my-project + HOME excluding .git — scanned=96189 errors=0
hits=0) + POST-7b belt-and-braces re-run PASS (literal-token files 0,
full-form-token files 0); the Wave-64 remediation holds. The anonymous
compare-API cross-check was rate-limit refused this round (the Wave-62
refusal class, disclosed — the git-transport proofs POST-1/2/3 carry
the remote verification; no authenticated API call was made). Local CAS
718edfa2->4d8b9f03, update-ref only, no worktree touch; clone-condition
facts of record: shallow + blob:none promisor (pre-existing) — no action
taken. THE 9701 TASK-FILE CLAUSE CHAIN CONTINUES ON MAIN: the third
clause of record (PUSHED 2026-11-25 trace 1a213b454bb73105) is on main,
and the FOURTH clause — for 4d8b9f03 — rides the next landing
(draft cache/w-f11/wf11j-task-push-clause.md, anchor verified against
the 4d8b9f03 blob 08fe4a22 exactly-once). Queue state (honest):
W-F11-T2 (the 9701 join build) NOT STARTED — it follows as its own
ordered wave on the v1 corpus; the 0625 join NOT STARTED (D-2
ligature-loss class 488 occurrences, the N-1 folding law applies; spec
basis pinnable at tip: Official-Specifications/cie-igcse-physics-2023-2025/,
cover_code 0625, 61 pages, sha1 794defb5…); YBI11 stays honest-blocked
on sourcing (operator purchases, never agent-fetches, W-F7-T1 section 7
law); the 17 unmatched 9702 chapters stay honest NO_TOPIC_MAPPING rows;
LLM fidelity polish quota-walled; INTEGRATED/LIVE remains the v2-repo/DB
lever, not this repo's write face. This section lands with the next
records landing (append-only convention).

---

## Wave 67 — the Wave-66 records landing is on main: the fourth 9701
task-file clause enters the remote record (trace 1a2171f5b747e005)

The Wave-66 records landing commit of record
83c49654eb4db0c09077b217d831df0384f22f6a (tree
a53afdd41cf95f741e80a7b9e7b3dfe105e993d7 — 2A + 2M: the W-F11i push-confirm
receipt + the W-F11i push-confirm worklog entry + the LEDGER Wave-66
section + the fourth clause of record in tasks/W-F11-cie-9701-book-join.md)
is on GitHub main via clean fast-forward
5f6ecb70c9c8219059ab82bc159e658546242c78.83c49654eb4db0c09077b217d831df0384f22f6a,
exit 0, no force, attempt 1 of record — pushed under trace
1a2171f5b747e005 (standing delegated credential, the STANDING WAIVER
trace 1a1f7e7bd7a43f81 'Waive freshness law forever' in force — no
freshness gate; credential of record ghp_rW7z…71xD — NO NEW chat
transit this round, the delegated form rides the standing context; the
push executed via one-shot credential-helper injection — the token
never entered any URL, file, config, receipt, ref or script).
BASE ADVANCE ABSORBED this cycle: the external advance
4d8b9f03..5f6ecb70 landed on main AFTER the Wave-65 push (the parallel
Videos/P19 judgment lane — merge 5f6ecb70 = PR #365 videos/p19-judgment,
committer GitHub <noreply@github.com>, two parents 4d8b9f03 + f1bc0f72,
web-flow signature key B5690EEEBB952194, signature not locally
verifiable in this clone, disclosed) — 71 paths (68 A + 3 M) ALL under
Videos/, ZERO overlap with the 4-path surface; the LEDGER/9701/9702
anchor blobs byte-identical at both tips (bcb1c0a6 / 08fe4a22 /
3ee8fa3e) so the staged append + clause applied byte-identically at the
advanced tip (the Wave-46 re-base law — the landing composed directly
on 5f6ecb70, fresh race gate == parent == base of record at round start
and immediately before build; the advance was observed BEFORE any
authenticated call; the staged payload bytes rode UNCHANGED — disclosed:
every payload documents the Wave-65 round and stays true under the
advance; the absorb narrative rides the composer + manifest + receipt
of record). Landing engine of record scripts/wf11j_wave66_land.py: 40
gates ALL PASS (manifest
cache/w-f11/landing-1a2171f5b747e005.json verdict ALL PASS; the
empirical probe folded into the engine gates V0/V1/V3/V5d — disclosed);
pre-push gate of record scripts/wf11j_prepush_gate.py: 24 checks ALL
PASS twice (standalone + inside the push script STEP 1) — pin/parent/
tree pins, identity SyllabAI <hussaina269a@gmail.com>, P4 message ==
staged composer BYTE-IDENTICAL (7065B, delta=0), braces=0 flaw-guard,
surface exactly 2A + 2M, 4 blob pins + the 9702 blob untouched
(3ee8fa3e), sha256 dual pins, orphan 4504523b non-ancestry + 5-path
blob identity vs the deea76f2 supersession anchor, remote stability
twice; the staging audit re-run scripts/wf11j_stage_audit.py FAILS=0
(staged bytes untouched); the item-(a) script wf11g_verify_orphan_pins.sh
NOT re-run (disclosed — its pinned remote-tip expectation 4f68a838
predates the advances; the orphan/identity proofs carried by the engine
gates + pre-push gate P8 for the current lineage). POST-1..9 ALL PASS
— ZERO incidents this round: POST-7 zero-persistence of record (the
deterministic python walk scripts/wf11f_post7_scan.py across
/home/z/my-project + HOME excluding .git — scanned=96208 errors=0
hits=0) + POST-7b belt-and-braces re-run PASS (literal-token files 0,
full-form-token files 0); the Wave-64 remediation holds. The anonymous
compare-API cross-check was rate-limit refused this round (the Wave-62
refusal class, disclosed — the git-transport proofs POST-1/2/3 carry
the remote verification; no authenticated API call was made). Local CAS
4d8b9f03->83c49654, update-ref only, no worktree touch; clone-condition
facts of record: shallow + blob:none promisor (pre-existing) — no
action taken. THE 9701 TASK-FILE CLAUSE CHAIN CONTINUES ON MAIN: the
fourth clause of record (PUSHED 2026-11-26 trace 1a215b726aa67db9) is on main,
and the FIFTH clause — for 83c49654 — rides the next landing
(draft cache/w-f11/wf11k-task-push-clause.md, anchor verified against
the 83c49654 blob 68b04198 exactly-once; the Wave-67 V5e gate keys on
the TRACE-SCOPED marker — the fourth and fifth clauses share the
2026-11-26 UTC date). Queue state (honest):
W-F11-T2 (the 9701 join build) NOT STARTED — it follows as its own
ordered wave on the v1 corpus; the 0625 join NOT STARTED (D-2
ligature-loss class 488 occurrences, the N-1 folding law applies; spec
basis pinnable at tip: Official-Specifications/cie-igcse-physics-2023-2025/,
cover_code 0625, 61 pages, sha1 794defb5…); YBI11 stays honest-blocked
on sourcing (operator purchases, never agent-fetches, W-F7-T1 section 7
law); the 17 unmatched 9702 chapters stay honest NO_TOPIC_MAPPING rows;
LLM fidelity polish quota-walled; INTEGRATED/LIVE remains the v2-repo/DB
lever, not this repo's write face. This section lands with the next
records landing (append-only convention).

---

## Wave 68 — the Wave-67 records landing is on main: the fifth 9701
task-file clause enters the remote record (trace 1a21848e6cb10a69)

The Wave-67 records landing commit of record
4a4c07264d3ca1c0b40b0d7c5696e08d0ddd3b0d (tree
cf42ecd513ea77c390bb8b37b7042717d1e9e914 — 2A + 2M: the W-F11j push-confirm
receipt + the W-F11j push-confirm worklog entry + the LEDGER Wave-67
section + the fifth clause of record in tasks/W-F11-cie-9701-book-join.md)
is on GitHub main via clean fast-forward
83c49654eb4db0c09077b217d831df0384f22f6a.4a4c07264d3ca1c0b40b0d7c5696e08d0ddd3b0d,
exit 0, no force, attempt 1 of record — pushed under trace
1a21848e6cb10a69 (standing delegated credential, the STANDING WAIVER
trace 1a1f7e7bd7a43f81 'Waive freshness law forever' in force — no
freshness gate; credential of record ghp_rW7z…71xD — NEW chat transit
of record this cycle: the operator's message 'Proceed' + bearer token
(trace 1a218bb048534b5d, 2026-11-27) carried the bearer token in the
message body, disclosed per the transit-ledger convention; the
execution round (gateway trace 1a2191b0eb1da369, 2026-11-27) carried no
credential material — the form rides the standing context; the push
executed via one-shot credential-helper injection — the token never
entered any URL, file, config, receipt, ref or script). PUSH-COMPLETION
cycle of record: the W-F11k round (order trace 1a21848e6cb10a69,
2026-11-26) opened at a context-compaction recovery point (the
operative summary truncated mid-sentence — disclosed), rebuilt the true
disk state from the cache manifests, receipts of record and refs BEFORE
any action, and BUILT, VERIFIED (V0..V10, 39 gates ALL PASS, manifest
cache/w-f11/landing-1a21848e6cb10a69.json verdict ALL PASS) and PINNED
this landing (refs/local/wf11k-ridealong-1a21848e6cb10a69) with the
push WITHHELD on credential unavailability (the push script aborted at
PRE-0, GFH_PAT empty, exit 10, BEFORE any authenticated call — zero
credential usage, the credential-usage ledger stays clean, disclosed);
the operator re-presented the standing delegated form and the
completion round executed the withheld push UNCHANGED on the pinned
composition (no recomposition — pin-verified; the round opened at a
second compaction-recovery point — the operative summary truncated
mid-sentence at 'item (a) 八节', predating the Wave-64/65/66 executions —
and the true disk state was rebuilt from the cache manifests, receipts
of record and refs BEFORE any action, reconciling with the receipts
exactly). NO-ADVANCE cycle: the fresh anonymous race gate observed
twice at round start and again immediately before the push — remote tip
== local main == parent == prior tip == 83c49654 (the Wave-66 push-round
CAS state; the Wave-46 re-base law armed and never triggered). The
preflight staging audit re-run scripts/wf11k_stage_audit.py FAILS=0;
pre-push gate of record scripts/wf11k_prepush_gate.py: 24 checks ALL
PASS twice (standalone + inside the push script STEP 1) — pin/parent/
tree pins, identity SyllabAI <hussaina269a@gmail.com>, P4 message ==
staged composer BYTE-IDENTICAL, braces=0 flaw-guard, surface exactly
2A + 2M, blob pins + sha256 dual pins, orphan 4504523b non-ancestry +
5-path blob identity vs the deea76f2 supersession anchor, remote
stability twice; the item-(a) script wf11g_verify_orphan_pins.sh NOT
re-run (disclosed — its pinned remote-tip expectation 4f68a838 predates
the advances; the orphan/identity proofs carried by the engine gates +
pre-push gate P8 for the current lineage). POST-1..9 ALL PASS — ZERO
incidents this round: POST-7 zero-persistence of record (the
deterministic python walk scripts/wf11f_post7_scan.py across
/home/z/my-project + HOME excluding .git — scanned=97217 errors=0
hits=0) + POST-7b belt-and-braces re-run PASS (literal-token files 0,
full-form-token files 0); the Wave-64 remediation holds. The anonymous
compare-API cross-check was rate-limit refused this round (the Wave-62
refusal class, disclosed — the git-transport proofs POST-1/2/3 carry
the remote verification; no authenticated API call was made). Local CAS
83c49654->4a4c0726, update-ref only, no worktree touch; clone-condition
facts of record: shallow + blob:none promisor (pre-existing) — no
action taken. THE 9701 TASK-FILE CLAUSE CHAIN CONTINUES ON MAIN: the
fifth clause of record (PUSHED 2026-11-26 trace 1a2171f5b747e005) is on
main, and the SIXTH clause — for 4a4c0726 — rides the next landing
(draft cache/w-f11/wf11l-task-push-clause.md, anchor: the 3-line tail
of the fifth clause block, verified against the 4a4c0726 task blob
7a6f436a exactly-once; the sixth clause's TRACE-SCOPED marker
'PUSHED 2026-11-27 UTC (trace 1a21848e6cb10a69)' is DATE-UNIQUE — no
shared-date keying needed). The W-F11k PARTIAL-ROUND records ride THIS
landing as additional NEW paths (disclosed, the operator's-discretion
option of record: receipts/EXEC-1a21848e6cb10a69-partial-round-receipt.json
+ receipts/W-F11/W-F11k-partial-round-worklog-entry.md — the Wave-67
landing pushed before they could ride it, so they ride Wave-68; surface
4A + 2M). Queue state (honest): W-F11-T2 (the 9701 join build) NOT
STARTED — it follows as its own ordered wave on the v1 corpus; the 0625
join NOT STARTED (D-2 ligature-loss class 488 occurrences, the N-1
folding law applies; spec basis pinnable at tip:
Official-Specifications/cie-igcse-physics-2023-2025/, cover_code 0625,
61 pages, sha1 794defb5…); YBI11 stays honest-blocked on sourcing
(operator purchases, never agent-fetches, W-F7-T1 section 7 law); the
17 unmatched 9702 chapters stay honest NO_TOPIC_MAPPING rows; LLM
fidelity polish quota-walled; INTEGRATED/LIVE remains the v2-repo/DB
lever, not this repo's write face. This section lands with the next
records landing (append-only convention).

---

## Wave 69 — the Wave-68 records landing is on main: the sixth 9701
task-file clause enters the remote record (trace 1a2363ea0ea27b8d)

The Wave-68 records landing commit of record
c91ae52039ad7399421c2315b2d508daf1bc3acb (tree
4006511074ac0560f409e6ba7fa7325001c33038 — 4A + 2M: the W-F11k
push-confirm receipt + the W-F11k push-confirm worklog entry + the W-F11k
partial-round receipt + the W-F11k partial-round worklog entry + the
LEDGER Wave-68 section + the sixth clause of record in
tasks/W-F11-cie-9701-book-join.md)
is on GitHub main via clean fast-forward
f9c485748f7c10a57cd8ea4e88e481d5c7cc1dd5.c91ae52039ad7399421c2315b2d508daf1bc3acb,
exit 0, no force, attempt 1 of record — pushed under trace
1a2363ea0ea27b8d (standing delegated credential, the STANDING WAIVER
trace 1a1f7e7bd7a43f81 'Waive freshness law forever' in force — no
freshness gate; credential of record ghp_rW7z…71xD — NO new chat transit
of record this cycle: the operator's messages 'Proceed' (trace
1a22cd84e8a4fd59) and 'Continue' (trace 1a2363ea0ea27b8d, 2026-12-02)
carried no credential material — the form rides the standing context; the
push executed via one-shot credential-helper injection — the token never
entered any URL, file, config, receipt, ref or script). ROUND CONTEXT of
record: the W-F11l round opened at a THIRD context-compaction recovery
point (the operative summary truncated mid-sentence — disclosed), rebuilt
the true disk state from the cache manifests, receipts of record and refs
BEFORE any action, and made TWO discoveries of record: (1)
ADVANCE-ABSORB — the remote had advanced past our Wave-67 landing
4a4c0726 through the external Videos residual-wave lane P20..P24 + the
src-law lane (21 commits, merge tip f9c48574 = PR #379 videos/p24-closeout,
353 files ALL outside the landing's surface — LEDGER.md, the 9701 task
file and all four NEW receipt paths verified untouched by the advance via
diff at round start) — absorbed per the Wave-46 re-base law BEFORE any
authenticated call (the composition re-based on the fresh tip f9c4857,
the staged payload bytes riding UNCHANGED — the staged composed pins
recomputed byte-identical at the fresh base: LEDGER composed 233578B
sha256 62500273…, 9701 task composed 22140B sha256 cef08695…); (2) CAS
DISCLOSURE — the Wave-67 completion round's STEP-5 local-main CAS
(83c49654->4a4c0726) had NOT persisted on disk (local refs/heads/main was
still 83c49654 at round start — disclosed; the remote never regressed;
reconciled at POST-9: the CAS moved local main to the new landing head
ACROSS the absorbed advance, so local main == origin/main == remote tip
== pin == c91ae520). BUILT, VERIFIED (V0..V10, 45 gates ALL PASS,
manifest cache/w-f11/landing-1a2363ea0ea27b8d.json verdict ALL PASS) and
PINNED this landing (refs/local/wf11l-ridealong-1a2363ea0ea27b8d). The
pre-push gate of record scripts/wf11l_prepush_gate.py: 30 checks ALL
PASS twice (standalone + inside the push script STEP 1) — pin/parent/
tree pins, identity SyllabAI <hussaina269a@gmail.com>, P4 message ==
staged composer BYTE-IDENTICAL, braces=0 flaw-guard, surface exactly
4A + 2M, blob pins + sha256 dual pins, orphan 4504523b non-ancestry +
5-path blob identity vs the deea76f2 supersession anchor, local main ==
disclosed stale state, remote stability twice; the item-(a) script
wf11g_verify_orphan_pins.sh NOT re-run (disclosed — its pinned
remote-tip expectation 4f68a838 predates the advances; the
orphan/identity proofs carried by the engine gates + pre-push gate P8
for the current lineage). POST-1..9 ALL PASS — ZERO incidents this
round: POST-7 zero-persistence of record (the deterministic python walk
scripts/wf11f_post7_scan.py across /home/z/my-project + HOME excluding
.git — scanned=96244 errors=0 hits=0) + POST-7b belt-and-braces re-run
PASS (literal-token files 0, full-form-token files 0); the Wave-64
remediation holds. The anonymous compare-API cross-check was rate-limit
refused this round (the Wave-62 refusal class, disclosed — the
git-transport proofs POST-1/2/3 carry the remote verification; no
authenticated API call was made). Local CAS
83c49654->c91ae520, update-ref only, no worktree touch (across the
absorbed advance 83c49654..f9c4857); clone-condition facts of record:
shallow + blob:none promisor (pre-existing) — no action taken. THE 9701
TASK-FILE CLAUSE CHAIN CONTINUES ON MAIN: the sixth clause of record
(PUSHED 2026-11-27 UTC trace 1a21848e6cb10a69) is on main, and the
SEVENTH clause — for c91ae520 — rides the next landing (draft
cache/w-f11/wf11m-task-push-clause.md, anchor: the 3-line tail of the
sixth clause block, verified against the c91ae520 task blob 076796bd
exactly-once; the seventh clause's TRACE-SCOPED marker 'PUSHED
2026-12-02 UTC (trace 1a2363ea0ea27b8d)' is DATE-UNIQUE — no shared-date
keying needed). Queue state (honest): W-F11-T2 (the 9701 join build) NOT
STARTED — it follows as its own ordered wave on the v1 corpus; the 0625
join NOT STARTED (D-2 ligature-loss class 488 occurrences, the N-1
folding law applies; spec basis pinnable at tip:
Official-Specifications/cie-igcse-physics-2023-2025/, cover_code 0625,
61 pages, sha1 794defb5…); YBI11 stays honest-blocked on sourcing
(operator purchases, never agent-fetches, W-F7-T1 section 7 law); the
17 unmatched 9702 chapters stay honest NO_TOPIC_MAPPING rows; LLM
fidelity polish quota-walled; INTEGRATED/LIVE remains the v2-repo/DB
lever, not this repo's write face. This section lands with the next
records landing (append-only convention).

---

## Wave 70 — the Wave-69 records landing is on main: the seventh 9701
task-file clause enters the remote record (trace 1a236916fb57416d)

The Wave-69 records landing commit of record
02c010311a4990a0043c0ad704e9285fefc45cfb (tree
8876d1e8278ebbd2395feee39e47baf4254503fa — 2A + 2M: the W-F11l
push-confirm receipt + the W-F11l push-confirm worklog entry + the
LEDGER Wave-69 section + the seventh clause of record in
tasks/W-F11-cie-9701-book-join.md)
is on GitHub main via clean fast-forward
c91ae52039ad7399421c2315b2d508daf1bc3acb.02c010311a4990a0043c0ad704e9285fefc45cfb,
exit 0, no force, attempt 1 of record — pushed under trace
1a236916fb57416d (standing delegated credential, the STANDING WAIVER
trace 1a1f7e7bd7a43f81 'Waive freshness law forever' in force — no
freshness gate; credential of record ghp_rW7z…71xD — NO new chat transit
of record this cycle: the operator's message 'Proceed' (trace
1a236916fb57416d, 2026-12-02) carried no credential material — the form
rides the standing context; the push executed via one-shot
credential-helper injection — the token never entered any URL, file,
config, receipt, ref or script). ROUND CONTEXT of record: a CLEAN CYCLE
— the W-F11m round opened with the disk state ALREADY reconciled (the
Wave-68 POST-9 CAS had persisted on disk: local main == remote tip ==
pin == c91ae520 at round start; the fresh anonymous race gate showed
remote tip == the composition base == c91ae520 at build time and
immediately before the push — no external advance, the ADVANCE-ABSORB
law armed and NOT triggered; no CAS disclosure — the prior round's
stale-CAS reconciliation held). BUILT, VERIFIED (V0..V10, 41 gates ALL
PASS, manifest cache/w-f11/landing-1a236916fb57416d.json verdict ALL
PASS) and PINNED this landing
(refs/local/wf11m-ridealong-1a236916fb57416d). The pre-push gate of
record scripts/wf11m_prepush_gate.py: 26 checks ALL PASS twice
(standalone + inside the push script STEP 1) — pin/parent/tree pins,
identity SyllabAI <hussaina269a@gmail.com>, P4 message == staged
composer BYTE-IDENTICAL, braces=0 flaw-guard, surface exactly 2A + 2M,
blob pins + sha256 dual pins, orphan 4504523b non-ancestry + 5-path
blob identity vs the deea76f2 supersession anchor, local main == the
clean reconciled state, remote stability twice; the item-(a) script
wf11g_verify_orphan_pins.sh NOT re-run (disclosed — its pinned
remote-tip expectation 4f68a838 predates the advances; the
orphan/identity proofs carried by the engine gates + pre-push gate P8
for the current lineage). POST-1..9 ALL PASS — ZERO incidents this
round: POST-7 zero-persistence of record (the deterministic python walk
scripts/wf11f_post7_scan.py across /home/z/my-project + HOME excluding
.git — scanned=96258 errors=0 hits=0) + POST-7b belt-and-braces re-run
PASS (literal-token files 0, full-form-token files 0); the Wave-64
remediation holds. The anonymous compare-API cross-check was rate-limit
refused this round (the Wave-62 refusal class, disclosed — the
git-transport proofs POST-1/2/3 carry the remote verification; no
authenticated API call was made). Local CAS
c91ae520->02c01031, update-ref only, no worktree touch; clone-condition
facts of record: shallow + blob:none promisor (pre-existing) — no
action taken. THE 9701 TASK-FILE CLAUSE CHAIN CONTINUES ON MAIN: the
seventh clause of record (PUSHED 2026-12-02 UTC trace
1a2363ea0ea27b8d) is on main, and the EIGHTH clause — for 02c01031 —
rides the next landing (draft cache/w-f11/wf11n-task-push-clause.md,
anchor: the 3-line tail of the seventh clause block, verified
against the 02c01031 task blob 7c214c19 exactly-once; the eighth
clause's TRACE-SCOPED marker 'PUSHED 2026-12-02 UTC (trace
1a236916fb57416d)' shares the seventh clause's 2026-12-02 date —
DISCLOSED, keyed trace-scoped per the fourth/fifth-clause precedent:
'PUSHED 2026-12-02 UTC' total 2 after the eighth lands). Queue state
(honest): W-F11-T2 (the 9701 join build) NOT STARTED — it follows as
its own ordered wave on the v1 corpus; the 0625 join NOT STARTED (D-2
ligature-loss class 488 occurrences, the N-1 folding law applies; spec
basis pinnable at tip:
Official-Specifications/cie-igcse-physics-2023-2025/, cover_code 0625,
61 pages, sha1 794defb5…); YBI11 stays honest-blocked on sourcing
(operator purchases, never agent-fetches, W-F7-T1 section 7 law); the
17 unmatched 9702 chapters stay honest NO_TOPIC_MAPPING rows; LLM
fidelity polish quota-walled; INTEGRATED/LIVE remains the v2-repo/DB
lever, not this repo's write face. This section lands with the next
records landing (append-only convention).

---

## Wave 71 — the Wave-70 records landing is on main: the eighth 9701
task-file clause enters the remote record (trace 1a237ec282f97965)

The Wave-70 records landing commit of record
461ea50c8ea821989879010bfd3238dc4cb41f9a (tree
996b61c12208907614d359b8406232d735fd5d2d — 2A + 2M: the W-F11m
push-confirm receipt + the W-F11m push-confirm worklog entry + the
LEDGER Wave-70 section + the eighth clause of record in
tasks/W-F11-cie-9701-book-join.md)
is on GitHub main via clean fast-forward
02c010311a4990a0043c0ad704e9285fefc45cfb.461ea50c8ea821989879010bfd3238dc4cb41f9a,
exit 0, no force, attempt 1 of record — pushed under trace
1a237ec282f97965 (standing delegated credential, the STANDING WAIVER
trace 1a1f7e7bd7a43f81 'Waive freshness law forever' in force — no
freshness gate; credential of record ghp_rW7z…71xD — NO new chat transit
of record this cycle: the operator's message 'Proceed' (trace
1a237ec282f97965, 2026-12-02) carried no credential material — the form
rides the standing context; the push executed via one-shot
credential-helper injection — the token never entered any URL, file,
config, receipt, ref or script). ROUND CONTEXT of record: a CLEAN CYCLE
— the W-F11n round opened with the disk state ALREADY reconciled (the
Wave-69 POST-9 CAS had persisted on disk: local main == remote tip ==
pin == 02c01031 at round start; the fresh anonymous race gate showed
remote tip == the composition base == 02c01031 at build time and
immediately before the push — no external advance, the ADVANCE-ABSORB
law armed and NOT triggered; no CAS disclosure — the prior round's
CLEAN-CYCLE state held). BUILT, VERIFIED (V0..V10, 41 gates ALL PASS,
manifest cache/w-f11/landing-1a237ec282f97965.json verdict ALL PASS) and
PINNED this landing (refs/local/wf11n-ridealong-1a237ec282f97965). The
pre-push gate of record scripts/wf11n_prepush_gate.py: 26 checks ALL
PASS twice (standalone + inside the push script STEP 1) — pin/parent/
tree pins, identity SyllabAI <hussaina269a@gmail.com>, P4 message ==
staged composer BYTE-IDENTICAL, braces=0 flaw-guard, surface exactly
2A + 2M, blob pins + sha256 dual pins, orphan 4504523b non-ancestry +
5-path blob identity vs the deea76f2 supersession anchor, local main ==
the clean reconciled state, remote stability twice; the item-(a) script
wf11g_verify_orphan_pins.sh NOT re-run (disclosed — its pinned
remote-tip expectation 4f68a838 predates the advances; the
orphan/identity proofs carried by the engine gates + pre-push gate P8
for the current lineage). POST-1..9 ALL PASS — ZERO incidents this
round: POST-7 zero-persistence of record (the deterministic python walk
scripts/wf11f_post7_scan.py across /home/z/my-project + HOME excluding
.git — scanned=96274 errors=0 hits=0) + POST-7b belt-and-braces re-run
PASS (literal-token files 0, full-form-token files 0); the Wave-64
remediation holds. The anonymous compare-API cross-check was rate-limit
refused this round (the Wave-62 refusal class, disclosed — the
git-transport proofs POST-1/2/3 carry the remote verification; no
authenticated API call was made). Local CAS
02c01031->461ea50c, update-ref only, no worktree touch; clone-condition
facts of record: shallow + blob:none promisor (pre-existing) — no
action taken. THE 9701 TASK-FILE CLAUSE CHAIN CONTINUES ON MAIN: the
eighth clause of record (PUSHED 2026-12-02 UTC trace
1a236916fb57416d) is on main, and the NINTH clause — for 461ea50c —
rides the next landing (draft cache/w-f11/wf11o-task-push-clause.md,
anchor: the 3-line tail of the eighth clause block, verified
against the 461ea50c task blob 80517bf4 exactly-once; the ninth
clause's TRACE-SCOPED marker 'PUSHED 2026-12-02 UTC (trace
1a237ec282f97965)' shares the seventh and eighth clauses' 2026-12-02
date — DISCLOSED, keyed trace-scoped per the fourth/fifth-clause
precedent: 'PUSHED 2026-12-02 UTC' total 3 after the ninth lands).
Queue state (honest): W-F11-T2 (the 9701 join build) NOT STARTED — it
follows as its own ordered wave on the v1 corpus; the 0625 join NOT
STARTED (D-2 ligature-loss class 488 occurrences, the N-1 folding law
applies; spec basis pinnable at tip:
Official-Specifications/cie-igcse-physics-2023-2025/, cover_code 0625,
61 pages, sha1 794defb5…); YBI11 stays honest-blocked on sourcing
(operator purchases, never agent-fetches, W-F7-T1 section 7 law); the
17 unmatched 9702 chapters stay honest NO_TOPIC_MAPPING rows; LLM
fidelity polish quota-walled; INTEGRATED/LIVE remains the v2-repo/DB
lever, not this repo's write face. This section lands with the next
records landing (append-only convention).

---

## Wave 72 — the Wave-71 records landing is on main: the ninth 9701
task-file clause enters the remote record (trace 1a237fba0699a845)

The Wave-71 records landing commit of record
1b19aff77aabeb46ade71e539ee8f538871e0c0c (tree
143ad1b242129429ec5b3ecc91a2ce7fdba6cca3 — 2A + 2M: the W-F11n
push-confirm receipt + the W-F11n push-confirm worklog entry + the
LEDGER Wave-71 section + the ninth clause of record in
tasks/W-F11-cie-9701-book-join.md)
is on GitHub main via clean fast-forward
461ea50c8ea821989879010bfd3238dc4cb41f9a.1b19aff77aabeb46ade71e539ee8f538871e0c0c,
exit 0, no force, attempt 1 of record — pushed under trace
1a237fba0699a845 (standing delegated credential, the STANDING WAIVER
trace 1a1f7e7bd7a43f81 'Waive freshness law forever' in force — no
freshness gate; credential of record ghp_rW7z…71xD — NO new chat transit
of record this cycle: the operator's message 'Proceed' (trace
1a237fba0699a845, 2026-12-02) carried no credential material — the form
rides the standing context; the push executed via one-shot
credential-helper injection — the token never entered any URL, file,
config, receipt, ref or script). ROUND CONTEXT of record: a CLEAN CYCLE
— the W-F11o round opened with the disk state ALREADY reconciled (the
Wave-70 POST-9 CAS had persisted on disk: local main == remote tip ==
origin/main == pin == 461ea50c at round start; the fresh anonymous race
gate showed remote tip == the composition base == 461ea50c at build time
and immediately before the push — no external advance, the
ADVANCE-ABSORB law armed and NOT triggered; no CAS disclosure — the
prior round's CLEAN-CYCLE state held). BUILT, VERIFIED (V0..V10, 41
gates ALL PASS, manifest cache/w-f11/landing-1a237fba0699a845.json
verdict ALL PASS) and PINNED this landing
(refs/local/wf11o-ridealong-1a237fba0699a845). The pre-push gate of
record scripts/wf11o_prepush_gate.py: 26 checks ALL PASS twice
(standalone + inside the push script STEP 1) — pin/parent/tree pins,
identity SyllabAI <hussaina269a@gmail.com>, P4 message == staged
composer BYTE-IDENTICAL, braces=0 flaw-guard, surface exactly 2A + 2M,
blob pins + sha256 dual pins, orphan 4504523b non-ancestry + 5-path blob
identity vs the deea76f2 supersession anchor, local main == the clean
reconciled state, remote stability twice; the item-(a) script
wf11g_verify_orphan_pins.sh NOT re-run (disclosed — its pinned
remote-tip expectation 4f68a838 predates the advances; the
orphan/identity proofs carried by the engine gates + pre-push gate P8
for the current lineage). POST-1..9 ALL PASS — ZERO incidents this
round: POST-7 zero-persistence of record (the deterministic python walk
scripts/wf11f_post7_scan.py across /home/z/my-project + HOME excluding
.git — scanned=96287 errors=0 hits=0) + POST-7b belt-and-braces re-run
PASS (literal-token files 0, full-form-token files 0); the Wave-64
remediation holds. The anonymous compare-API cross-check RETURNED THE
LIVE COMPARE JSON this round (the Wave-62 refusal class did NOT recur —
an independent remote verification of the 461ea50c..1b19aff7 compare,
disclosed as an improvement of record over the prior rounds' refusals).
Local CAS 461ea50c->1b19aff7, update-ref only, no worktree touch;
clone-condition facts of record: shallow + blob:none promisor
(pre-existing) — no action taken. THE 9701 TASK-FILE CLAUSE CHAIN
CONTINUES ON MAIN: the ninth clause of record (PUSHED 2026-12-02 UTC
trace 1a237ec282f97965) is on main, and the TENTH clause — for
1b19aff7 — rides the next landing (draft
cache/w-f11/wf11p-task-push-clause.md, anchor: the 3-line tail of the
ninth clause block, verified against the 1b19aff7 task blob 2ccb7521
exactly-once; the tenth clause's TRACE-SCOPED marker 'PUSHED 2026-12-02
UTC (trace 1a237fba0699a845)' shares the seventh/ninth clauses'
2026-12-02 date — DISCLOSED, keyed trace-scoped per the fourth/fifth
clause precedent: 'PUSHED 2026-12-02 UTC' total 4 after the tenth
lands). Queue state (honest): W-F11-T2 (the 9701 join build) NOT
STARTED — it follows as its own ordered wave on the v1 corpus; the 0625
join NOT STARTED (D-2 ligature-loss class 488 occurrences, the N-1
folding law applies; spec basis pinnable at tip:
Official-Specifications/cie-igcse-physics-2023-2025/, cover_code 0625,
61 pages, sha1 794defb5…); YBI11 stays honest-blocked on sourcing
(operator purchases, never agent-fetches, W-F7-T1 section 7 law); the
17 unmatched 9702 chapters stay honest NO_TOPIC_MAPPING rows; LLM
fidelity polish quota-walled; INTEGRATED/LIVE remains the v2-repo/DB
lever, not this repo's write face. This section lands with the next
records landing (append-only convention).

---

## Wave 73 — the Wave-72 records landing is on main: the tenth 9701
task-file clause enters the remote record (trace 1a2404e8a8859de5)

The Wave-72 records landing commit of record
0269f3369ea70af493f7d9b3b7ad2fa25fe71da7 (tree
220d29e0dcd5d768bfa2995f288fe6cfbebc67a3 — 2A + 2M: the W-F11o
push-confirm receipt + the W-F11o push-confirm worklog entry + the
LEDGER Wave-72 section + the tenth clause of record in
tasks/W-F11-cie-9701-book-join.md)
is on GitHub main via clean fast-forward
1b19aff77aabeb46ade71e539ee8f538871e0c0c.0269f3369ea70af493f7d9b3b7ad2fa25fe71da7,
exit 0, no force, attempt 1 of record — pushed under trace
1a2404e8a8859de5 (2026-12-04; standing delegated credential, the STANDING
WAIVER trace 1a1f7e7bd7a43f81 'Waive freshness law forever' in force —
no freshness gate; credential of record ghp_rW7z…71xD — NO new chat
transit of record this cycle: the operator's message 'Proceed' (trace
1a2404e8a8859de5, 2026-12-04) carried no credential material — the form
rides the standing context; the push executed via one-shot
credential-helper injection — the token never entered any URL, file,
config, receipt, ref or script). ROUND CONTEXT of record: a
CAS-DISCLOSURE RECONCILIATION cycle (the Wave-68 precedent class) —
the W-F11p round opened at a sandbox-recycle recovery point: the
Wave-70 and Wave-71 POST-9 CASes of record had NOT persisted on disk
(local main was found at 02c01031, the Wave-69 landing head; the two
prior-round refs/local pins were ABSENT — disclosed); the remote
NEVER regressed — the fresh anonymous race gate showed remote tip ==
the composition base == 1b19aff7 at build time and immediately before
the push (no external advance, the ADVANCE-ABSORB law armed and NOT
triggered); reconciled BEFORE any authenticated call per the re-base
law: local refs/heads/main CAS-updated 02c01031 -> 1b19aff7 and the
two pins recreated from the landing manifests of record
(landing-1a237ec282f97965.json commit 461ea50c /
landing-1a237fba0699a845.json commit 1b19aff7), update-ref only, no
worktree touch. BUILT, VERIFIED (V0..V10, 41 gates ALL PASS, manifest
cache/w-f11/landing-1a2404e8a8859de5.json verdict ALL PASS) and
PINNED this landing (refs/local/wf11p-ridealong-1a2404e8a8859de5). The
pre-push gate of record scripts/wf11p_prepush_gate.py: 26 checks ALL
PASS twice (standalone + inside the push script STEP 1) —
pin/parent/tree pins, identity SyllabAI <hussaina269a@gmail.com>, P4
message == staged composer BYTE-IDENTICAL, braces=0 flaw-guard,
surface exactly 2A + 2M, blob pins + sha256 dual pins, orphan
4504523b non-ancestry + 5-path blob identity vs the deea76f2
supersession anchor, local main == the reconciled state of record,
remote stability twice; the item-(a) script
wf11g_verify_orphan_pins.sh NOT re-run (disclosed — its pinned
remote-tip expectation 4f68a838 predates the advances; the
orphan/identity proofs carried by the engine gates + pre-push gate
P8 for the current lineage). POST-1..9 ALL PASS — ZERO incidents
this round: POST-7 zero-persistence of record (the deterministic
python walk scripts/wf11f_post7_scan.py across /home/z/my-project +
HOME excluding .git — scanned=96302 errors=0 hits=0) + POST-7b
belt-and-braces re-run PASS (literal-token files 0, full-form-token
files 0); the Wave-64 remediation holds. The anonymous compare-API
cross-check was rate-limit refused this round (the Wave-62 refusal
class recurred, disclosed — the git-transport proofs POST-1/2/3
carry the remote verification; no authenticated API call was made).
Local CAS
1b19aff7->0269f336, update-ref only, no worktree touch;
clone-condition facts of record: shallow + blob:none promisor
(pre-existing) — no action taken. THE 9701 TASK-FILE CLAUSE CHAIN
CONTINUES ON MAIN: the tenth clause of record (PUSHED 2026-12-02 UTC
trace 1a237fba0699a845) is on main, and the ELEVENTH clause — for
0269f336 — rides the next landing (draft
cache/w-f11/wf11q-task-push-clause.md, anchor: the 3-line tail of the
tenth clause block, verified against the 0269f336 task blob
b8582e32 exactly-once; the eleventh clause's marker 'PUSHED
2026-12-04 UTC (trace 1a2404e8a8859de5)' is DATE-UNIQUE of record (the
Wave-72 push executed 2026-12-04 UTC — the first 2026-12-04
marker; the seventh..tenth clauses' markers carry the 2026-12-02
date). Queue state (honest): W-F11-T2 (the 9701 join build) NOT
STARTED — it follows as its own ordered wave on the v1 corpus; the
0625 join NOT STARTED (D-2 ligature-loss class 488 occurrences, the
N-1 folding law applies; spec basis pinnable at tip:
Official-Specifications/cie-igcse-physics-2023-2025/, cover_code
0625, 61 pages, sha1 794defb5…); YBI11 stays honest-blocked on
sourcing (operator purchases, never agent-fetches, W-F7-T1 section 7
law); the 17 unmatched 9702 chapters stay honest NO_TOPIC_MAPPING
rows; LLM fidelity polish quota-walled; INTEGRATED/LIVE remains the
v2-repo/DB lever, not this repo's write face. This section lands
with the next records landing (append-only convention).

---

## Wave 74 — the Wave-73 records landing is on main: the eleventh 9701
task-file clause enters the remote record (trace 1a265affa78edf09)

The Wave-73 records landing commit of record
f4ef7b04a6022e1c24803bbff82d4ad4c15432de (tree
e11299717af612f49fd961ad9d5c6b504cc32d60 — 2A + 2M: the W-F11p
push-confirm receipt + the W-F11p push-confirm worklog entry + the
LEDGER Wave-73 section + the eleventh clause of record in
tasks/W-F11-cie-9701-book-join.md)
is on GitHub main via clean fast-forward
ffc84929f488d4116d18f590fd9eab5168a4eb22.f4ef7b04a6022e1c24803bbff82d4ad4c15432de,
exit 0, no force, attempt 1 of record — pushed under trace
1a265affa78edf09 (2026-12-11; standing delegated credential, the STANDING
WAIVER trace 1a1f7e7bd7a43f81 'Waive freshness law forever' in force —
no freshness gate; credential of record ghp_rW7z…71xD — the form
was re-transited in chat during the sandbox-recovery chain (disclosed);
the push executed via one-shot credential-helper injection — the token
never entered any URL, file, config, receipt, ref or script). ROUND
CONTEXT of record: an ADVANCE-ABSORB cycle (the law TRIGGERED and
satisfied) — the W-F11q round opened with the remote tip ADVANCED past
our Wave-72 landing head 0269f3369ea70af493f7d9b3b7ad2fa25fe71da7: the
fresh anonymous race gate observed remote tip == ffc84929f488d4116d18f590fd9eab5168a4eb22, the
guided(Official-ExamQuestion IAL Physics) T-OEQ-IAL-PHYSICS-1 RUN-044
SELF-MERGE of record (the IAL-Physics chain waves G..AO, tip 4401dc21,
merged onto upstream main 0269f336 as a two-parent merge commit under
the ADVANCE-ABSORB law, operator-authorized per its own order trail) —
110 commits absorbed; our landing 0269f336 VERIFIED a linear ancestor
of the fresh tip (merge parent 1 — no divergence, no re-base
conflict); the merge did NOT touch this lane's surface — the
LEDGER/9701/9702 blob pins at the fresh tip are byte-identical to the
pins of record (LEDGER 0a64d821, 9701 task b8582e32, 9702 task
3ee8fa3e) and both NEW paths absent — so the staged Wave-73 face
applied verbatim at the fresh tip and the composed pins recomputed
there were byte-identical to the staged manifest (258020B sha256
923fa42b… LEDGER / 34031B sha256 44b2d5b3… 9701 task);
reconciled BEFORE any authenticated call per the re-base law: local
refs/heads/main CAS-updated 0269f336 -> ffc84929 and the prior-round
pins wf11o/wf11p verified present, update-ref only, no worktree touch.
BUILT, VERIFIED (V0..V10, 41 gates ALL PASS, manifest
cache/w-f11/landing-1a265affa78edf09.json verdict ALL PASS) and
PINNED this landing (refs/local/wf11q-ridealong-1a265affa78edf09). The
pre-push gate of record scripts/wf11q_prepush_gate.py: 27 checks ALL
PASS twice (standalone + inside the push script STEP 1) — pin/parent/
tree pins, the RUN-044 merge-shape check (our landing IS the merge's
first parent), identity SyllabAI <hussaina269a@gmail.com>, P4 message
== staged composer BYTE-IDENTICAL, braces=0 flaw-guard, surface
exactly 2A + 2M, blob pins + sha256 dual pins, orphan 4504523b
non-ancestry + 5-path blob identity vs the deea76f2 supersession
anchor, local main == the reconciled state of record, remote
stability twice; the item-(a) script wf11g_verify_orphan_pins.sh NOT
re-run (disclosed — its pinned remote-tip expectation 4f68a838
predates the advances; the orphan/identity proofs carried by the
engine gates + pre-push gate P8 for the current lineage). POST-1..9
ALL PASS — ZERO incidents this round: POST-7 zero-persistence of
record (the deterministic python walk scripts/wf11f_post7_scan.py
across /home/z/my-project + HOME excluding .git — scanned=96451
errors=0 hits=0) + POST-7b belt-and-braces re-run PASS (literal-token
files 0, full-form-token files 0); the Wave-64 remediation holds. The
anonymous compare-API cross-check was rate-limit refused this round
(the Wave-62 refusal class recurred, disclosed — the git-transport
proofs POST-1/2/3 carry the remote verification; no authenticated API
call was made). Local CAS
ffc84929->f4ef7b04, update-ref only, no worktree touch;
clone-condition facts of record: shallow + blob:none promisor
(pre-existing) — no action taken. THE 9701 TASK-FILE CLAUSE CHAIN
CONTINUES ON MAIN: the eleventh clause of record (PUSHED 2026-12-04
UTC trace 1a2404e8a8859de5) is on main, and the TWELFTH clause — for
f4ef7b04 — rides the next landing (draft
cache/w-f11/wf11r-task-push-clause.md, anchor: the 3-line tail of the
eleventh clause block, verified against the f4ef7b04 task blob
9d9bc6d3 exactly-once; the twelfth clause's marker 'PUSHED
2026-12-11 UTC (trace 1a265affa78edf09)' is DATE-UNIQUE of record (the
Wave-73 push executed 2026-12-11 UTC — the first 2026-12-11
marker; the seventh..tenth clauses' markers carry the 2026-12-02 date
and the eleventh clause's marker carries the 2026-12-04 date). Queue
state (honest): W-F11-T2 (the 9701 join build) NOT STARTED — it
follows as its own ordered wave on the v1 corpus; the 0625 join NOT
STARTED (D-2 ligature-loss class 488 occurrences, the N-1 folding law
applies; spec basis pinnable at tip:
Official-Specifications/cie-igcse-physics-2023-2025/, cover_code
0625, 61 pages, sha1 794defb5…); YBI11 stays honest-blocked on
sourcing (operator purchases, never agent-fetches, W-F7-T1 section 7
law); the 17 unmatched 9702 chapters stay honest NO_TOPIC_MAPPING
rows; LLM fidelity polish quota-walled; INTEGRATED/LIVE remains the
v2-repo/DB lever, not this repo's write face. This section lands
with the next records landing (append-only convention).

---

## Wave 75 — the Wave-74 records landing is on main: the twelfth 9701
task-file clause enters the remote record (trace 1a269be324a95129)

The Wave-74 records landing commit of record
e5674a19f7ad0bbd161af668fb032d0c7dc352c9 (tree
74e77f14c9f68883a8f2881bddcd39a8287aa212 — 2A + 2M: the W-F11q
push-confirm receipt + the W-F11q push-confirm worklog entry + the
LEDGER Wave-74 section + the twelfth clause of record in
tasks/W-F11-cie-9701-book-join.md)
is on GitHub main via clean fast-forward
0740d979fdcd44973acb01eaae7a72847b2f4fcf.e5674a19f7ad0bbd161af668fb032d0c7dc352c9,
exit 0, no force, attempt 1 of record — pushed under trace
1a269be324a95129 (2026-12-12; operator-delegated credential, the STANDING
WAIVER trace 1a1f7e7bd7a43f81 'Waive freshness law forever' in force —
no freshness gate; credential of record ghp_G7n2…gJU4 — the same
delegated form served the Wave-60 push of record, reuse disclosed, never
a gate; the push executed via one-shot credential-helper injection — the
token never entered any URL, file, config, receipt, ref or script).
ROUND CONTEXT of record: a HELD-PUSH COMPLETION cycle — the Wave-74
landing was BUILT+VERIFIED+PINNED in the prior round (trace
1a269a9182a70095, engine scripts/wf11r_wave74_land.py, V0..V10, 45 gates
ALL PASS, manifest cache/w-f11/landing-1a269a9182a70095.json verdict ALL
PASS, pin refs/local/wf11r-ridealong-1a269a9182a70095) with the push
HELD (no credential delegated then — the push-held precedent class), and
THIS round executed the push zero-rework the moment the operator
delegated the credential: the pinned landing pushed verbatim (the
pre-push gate re-ran at push time — gate run 2 of 2 — and the race gate
held tip == 0740d979 == parent). BUILD-ROUND CONTEXT of record: an
ADVANCE-ABSORB-TWICE cycle (the law TRIGGERED and satisfied twice) — the
build round opened with the remote tip ADVANCED past our Wave-73 landing
head f4ef7b04a6022e1c24803bbff82d4ad4c15432de: the first advance
observed remote tip == c30cb5a6 (the SIX GitHub web-flow PR merges #380
videos/p24-readme-row, #381 videos/p25-gap-profile, #382
videos/p25-judgment, #383 videos/p25-closeout, #384 videos/p26-filing,
#385 videos/p26-judgment — the Videos lane P24..P26 chain, 13 commits),
then the SECOND advance observed at the engine preflight remote tip ==
0740d979fdcd44973acb01eaae7a72847b2f4fcf (the SEVENTH merge #386
videos/p26-closeout, 2 more commits — cumulative SEVEN merges, 15
commits); our landing f4ef7b04 VERIFIED a linear ancestor AND ON the
first-parent chain both times (no divergence, no re-base conflict); the
advances did NOT touch this lane's surface — the LEDGER/9701/9702 blob
pins at the fresh tip are byte-identical to the pins of record (LEDGER
e51d8920, 9701 task 9d9bc6d3, 9702 task 3ee8fa3e) and both NEW paths
absent — so the staged Wave-74 face applied verbatim at the fresh tip
and the composed pins recomputed there were byte-identical to the staged
manifest (263570B sha256 9bed7da4… LEDGER / 37000B sha256 efc72ef1… 9701
task); reconciled BEFORE any authenticated call per the re-base law:
local refs/heads/main CAS-updated f4ef7b04 -> 0740d979 and the
prior-round pins wf11p/wf11q verified present, update-ref only, no
worktree touch. The pre-push gate of record scripts/wf11r_prepush_gate.py:
27 checks ALL PASS twice (run 1 of 2 standalone in the build round + run
2 of 2 inside the push script STEP 1 at push time) — pin/parent/tree
pins, the PR-#386 merge-shape check (parents c30cb5a6+92814be0) AND the
first-parent-chain membership of f4ef7b04, identity SyllabAI
<hussaina269a@gmail.com>, P4 message == staged composer BYTE-IDENTICAL,
braces=0 flaw-guard, surface exactly 2A + 2M, blob pins + sha256 dual
pins, orphan 4504523b non-ancestry + 5-path blob identity vs the
deea76f2 supersession anchor, local main == the reconciled state of
record, remote stability twice; the item-(a) script
wf11g_verify_orphan_pins.sh NOT re-run (disclosed — its pinned
remote-tip expectation 4f68a838 predates the advances; the
orphan/identity proofs carried by the engine gates + pre-push gate P8
for the current lineage). POST-1..9 ALL PASS — ZERO incidents this
round: POST-7 zero-persistence of record (the deterministic python walk
scripts/wf11f_post7_scan.py across /home/z/my-project + HOME excluding
.git — scanned=96709 errors=0 hits=0) + POST-7b belt-and-braces re-run
PASS (literal-token files 0, full-form-token files 0); the Wave-64
remediation holds. The anonymous compare-API cross-check was rate-limit
refused this round (the Wave-62 refusal class recurred, disclosed — the
git-transport proofs POST-1/2/3 carry the remote verification; no
authenticated API call was made). Local CAS
0740d979->e5674a19, update-ref only, no worktree touch;
clone-condition facts of record: shallow + blob:none promisor
(pre-existing) — no action taken. THE 9701 TASK-FILE CLAUSE CHAIN
CONTINUES ON MAIN: the twelfth clause of record (PUSHED 2026-12-11 UTC
trace 1a265affa78edf09) is on main, and the THIRTEENTH clause — for
e5674a19 — rides the next landing (draft
cache/w-f11/wf11s-task-push-clause.md, anchor: the 3-line tail of the
twelfth clause block, verified against the e5674a19 task blob a8eec1d2
exactly-once; the thirteenth clause's marker 'PUSHED 2026-12-12 UTC
(trace 1a269be324a95129)' is DATE-UNIQUE of record (the Wave-74 push
executed 2026-12-12 UTC — the first 2026-12-12 marker; the eleventh
clause's marker carries the 2026-12-04 date and the twelfth clause's
marker carries the 2026-12-11 date). Queue state (honest): W-F11-T2
(the 9701 join build) NOT STARTED — it follows as its own ordered wave
on the v1 corpus; the 0625 join NOT STARTED (D-2 ligature-loss class
488 occurrences, the N-1 folding law applies; spec basis pinnable at
tip: Official-Specifications/cie-igcse-physics-2023-2025/, cover_code
0625, 61 pages, sha1 794defb5…); YBI11 stays honest-blocked on sourcing
(operator purchases, never agent-fetches, W-F7-T1 section 7 law); the
17 unmatched 9702 chapters stay honest NO_TOPIC_MAPPING rows; LLM
fidelity polish quota-walled; INTEGRATED/LIVE remains the v2-repo/DB
lever, not this repo's write face. This section lands with the next
records landing (append-only convention).

---

## Wave 76 — the Wave-75 records landing is on main: the thirteenth 9701
task-file clause enters the remote record (trace 1a269be324a95129 — the
round's second push of record, the suffix law)

The Wave-75 records landing commit of record
fca4f6e9ca870ddafae98440d9bf6cf8829c61fd (tree
26f0bf99bec773b57638f89afa7bb58e5a71717e — 2A + 2M: the W-F11r
push-confirm receipt (the round's FIRST-push receipt — the Wave-74
held-push completion) + the W-F11r push-confirm worklog entry + the
LEDGER Wave-75 section + the thirteenth clause of record in
tasks/W-F11-cie-9701-book-join.md)
is on GitHub main via clean fast-forward
e5674a19f7ad0bbd161af668fb032d0c7dc352c9.fca4f6e9ca870ddafae98440d9bf6cf8829c61fd,
exit 0, no force, attempt 1 of record — pushed under trace
1a269be324a95129 (2026-12-12; operator-delegated credential, the STANDING
WAIVER trace 1a1f7e7bd7a43f81 'Waive freshness law forever' in force —
no freshness gate; credential of record ghp_G7n2…gJU4 — the same
delegated form served BOTH pushes of the round, reuse disclosed, never
a gate; the push executed via one-shot credential-helper injection — the
token never entered any URL, file, config, receipt, ref or script).
ROUND CONTEXT of record: a SAME-ROUND DOUBLE-PUSH cycle — the round
carried ONE operator order trace and TWO pushes of record (LEG 1: the
Wave-74 held-push completion — fast-forward 0740d979..e5674a19, exit 0,
attempt 1, documented by the W-F11r receipt + worklog riding THIS
landing; LEG 2: this Wave-75 landing push — fast-forward
e5674a19..fca4f6e9, exit 0, attempt 1, documented by THIS section and
by the second-push receipt riding the NEXT landing per the suffix law:
ONE round trace, TWO pushes, each receipt discriminated by suffix per
the EXEC-1a1e9cc2677bbfd1-wave43-push.json family precedent); NO remote
advance was observed between the two pushes (the race gates held tip ==
parent each time: 0740d979 then e5674a19). LANDING COMPOSITION of
record: the Wave-75 face was staged immediately after the first push
(staged-1a269be324a95129.json verdict ALL PASS — composed pins
recomputed at the fresh tip e5674a19 byte-identical: 269815B sha256
49558f5b… LEDGER / 39736B sha256 5e2db2ec… 9701 task), the landing was
BUILT, VERIFIED (V0..V10, 45 gates ALL PASS, manifest
cache/w-f11/landing-1a269be324a95129.json verdict ALL PASS) and PINNED
(refs/local/wf11s-ridealong-1a269be324a95129) by this round's engine
scripts/wf11s_wave75_land.py on the just-pushed Wave-74 landing tip
(the composition base IS the pushed Wave-74 landing — the preflight
verified the parent commit facts: single parent 0740d979,
author+committer SyllabAI <hussaina269a@gmail.com>, the surface diff
0740d979..e5674a19 EXACTLY the Wave-74 surface 2A + 2M, and the
Wave-74 landing manifest cross-check commit == e5674a19 verdict ALL
PASS). The pre-push gate of record scripts/wf11s_prepush_gate.py: 27
checks ALL PASS twice (run 1 of 2 standalone + run 2 of 2 inside the
push script STEP 1) — pin/parent/tree pins, the parent-is-our-Wave-74-
landing shape check (single parent 0740d979) AND the first-parent-
chain membership of f4ef7b04, identity SyllabAI
<hussaina269a@gmail.com>, P4 message == staged composer
BYTE-IDENTICAL, braces=0 flaw-guard, surface exactly 2A + 2M, blob
pins + sha256 dual pins, orphan 4504523b non-ancestry + 5-path blob
identity vs the deea76f2 supersession anchor, local main == the
POST-9 CAS'd state of record, remote stability twice; the item-(a)
script wf11g_verify_orphan_pins.sh NOT re-run (disclosed — its pinned
remote-tip expectation 4f68a838 predates the advances; the
orphan/identity proofs carried by the engine gates + pre-push gate P8
for the current lineage). POST-1..9 ALL PASS — ZERO incidents this
round: POST-7 zero-persistence of record (the deterministic python
walk scripts/wf11f_post7_scan.py across /home/z/my-project + HOME
excluding .git — scanned=96724 errors=0 hits=0) + POST-7b
belt-and-braces re-run PASS (literal-token files 0, full-form-token
files 0); the Wave-64 remediation holds. The anonymous compare-API
cross-check was rate-limit refused this round (the Wave-62 refusal
class recurred, disclosed — the git-transport proofs POST-1/2/3 carry
the remote verification; no authenticated API call was made). Local
CAS
e5674a19->fca4f6e9, update-ref only, no worktree touch;
clone-condition facts of record: shallow + blob:none promisor
(pre-existing) — no action taken. THE 9701 TASK-FILE CLAUSE CHAIN
CONTINUES ON MAIN: the thirteenth clause of record (PUSHED 2026-12-12
UTC trace 1a269be324a95129) is on main, and the FOURTEENTH clause —
for fca4f6e9 — rides the next landing (draft
cache/w-f11/wf11t-task-push-clause.md, anchor: the 3-line tail of the
thirteenth clause block, verified against the fca4f6e9 task blob
b33c971a exactly-once; the fourteenth clause's marker 'PUSHED
2026-12-12 UTC (trace 1a269be324a95129 — the Wave-75 landing push)' is
keyed exactly-once on the FULL marker INCLUDING the discriminator
suffix — the suffix law of record: the thirteenth clause's shorter
marker 'PUSHED 2026-12-12 UTC (trace 1a269be324a95129)' keeps count 1,
and 'PUSHED 2026-12-12 UTC' goes to total 2 after the edit, both this
round's pushes disclosed; the fourteenth clause cites the round trace
exactly 4 times (marker + staged-manifest-filename + landing-manifest-
filename + refs/local pin-name), zero receipt-filename citations —
trace total 5 after the edit (1 before it). Queue state (honest): W-F11-T2 (the 9701
join build) NOT STARTED — it follows as its own ordered wave on the v1
corpus; the 0625 join NOT STARTED (D-2 ligature-loss class 488
occurrences, the N-1 folding law applies; spec basis pinnable at tip:
Official-Specifications/cie-igcse-physics-2023-2025/, cover_code 0625,
61 pages, sha1 794defb5…); YBI11 stays honest-blocked on sourcing
(operator purchases, never agent-fetches, W-F7-T1 section 7 law); the
17 unmatched 9702 chapters stay honest NO_TOPIC_MAPPING rows; LLM
fidelity polish quota-walled; INTEGRATED/LIVE remains the v2-repo/DB
lever, not this repo's write face. This section lands with the next
records landing (append-only convention).

---

## Wave 77 — the Wave-76 records landing is on main: the fourteenth 9701
task-file clause enters the remote record (trace 1a26a3efcf6b5465 — the
held-push completion round)

The Wave-76 records landing commit of record
ca24cd8610e7e21ce3df4f5b2da0e26218fb2093 (tree
e4c6910ca39dc8e39f0c6b6ffe0fc82cdf633646 — 2A + 2M: the W-F11s
push-confirm receipt (the second-push receipt of the prior round — the
Wave-75 landing push, the suffix law) + the W-F11s push-confirm worklog
entry + the LEDGER Wave-76 section + the fourteenth clause of record in
tasks/W-F11-cie-9701-book-join.md)
is on GitHub main via clean fast-forward
ce6e4465bb923102cf3f407f96a9106206f3e8b5.ca24cd8610e7e21ce3df4f5b2da0e26218fb2093,
exit 0, no force, attempt 1 of record — pushed under trace
1a26a3efcf6b5465 (2026-12-12; operator-delegated credential, the STANDING
WAIVER trace 1a1f7e7bd7a43f81 'Waive freshness law forever' in force —
no freshness gate; credential of record ghp_Ahd1…sHjL — a FRESH
delegation, the first push of record served by this form; the push
executed via one-shot credential-helper injection — the token never
entered any URL, file, config, receipt, ref or script).
ROUND CONTEXT of record: a PUSH-HELD COMPLETION cycle — the Wave-76
landing was BUILT, VERIFIED (V0..V10, 45 gates ALL PASS across the three
compositions of record, manifest
cache/w-f11/landing-1a26a22356266af9.json verdict ALL PASS) and PINNED
(refs/local/wf11t-ridealong-1a26a22356266af9) in the PRIOR round trace
1a26a22356266af9 with the push HELD per the Wave-74 push-held precedent
class on the operator's explicit order 'follow the Wave-74 precedent'
(no credential delegated then; receipt
cache/w-f11/EXEC-1a26a22356266af9-push-held.json outcome
WAVE76_LANDING_BUILT_VERIFIED_PINNED__PUSH_ORDERED_READY_AND_HELD__NO_CREDENTIAL_DELEGATED__REWIND_RECOVERED__ADVANCE_ABSORBED_MIDROUND__ZERO_INCIDENTS),
and the push executed ZERO-REWORK the moment the operator delegated the
credential this round (the race gate held tip == ce6e4465 == parent — NO
remote advance between the held composition and the push). BUILD-ROUND
HISTORY of record (all BEFORE any authenticated call per the re-base
law): the rewind-recovery first (the sandbox recycle rewound the LOCAL
disk only — the four Wave-74/75 round records lost locally, re-recorded
verbatim; the remote NEVER regressed, fresh anonymous ls-remote ==
fca4f6e9 == our Wave-75 landing at round start), then the mid-round
ADVANCE-ABSORB (the remote advanced fca4f6e9 -> ce6e4465 — the GitHub
web-flow PR-#389 merge videos/p27-closeout, TWO parents fca4f6e9 +
4ad753b5, our Wave-75 landing the FIRST parent, the surface diff
fca4f6e9..ce6e4465 restricted to LEDGER.md + tasks/ + receipts/ EMPTY,
the blob pins byte-identical at the fresh tip; attempt-1 landing 2ae1eaba
composed on fca4f6e9 DISCARDED; recomposed deterministically on ce6e4465
by the engine scripts/wf11t_wave76_land.py — first pass cec19e86 with
one stale gate LABEL disclosed, then the FINAL ca24cd86, IDENTICAL
tree/parent/surface, only the commit timestamp differs). COMPOSITION
BASE of record: the absorbed PR-#389 merge tip ce6e4465 — the preflight
verified the parent commit facts (TWO parents fca4f6e9 + 4ad753b5, our
Wave-75 landing FIRST, the first-parent-chain membership of f4ef7b04)
and the Wave-76 staged-face composed pins held BYTE-EXACT across all
three compositions (LEDGER 275981B sha256 5efcc428… blob 1b759045… /
9701 task 42502B sha256 401a5d52… blob 1a185051…). The pre-push gate of
record scripts/wf11t_prepush_gate.py: 27 checks ALL PASS twice (run 1 of
2 standalone in the held round on the FINAL pin + run 2 of 2 inside the
push script STEP 1 this round) — pin/parent/tree pins, the parent-is-
the-PR-#389-merge shape check AND the first-parent-chain membership of
f4ef7b04, identity SyllabAI <hussaina269a@gmail.com>, P4 message ==
staged composer BYTE-IDENTICAL, braces=0 flaw-guard, surface exactly
2A + 2M, blob pins + sha256 dual pins, orphan 4504523b non-ancestry +
5-path blob identity vs the deea76f2 supersession anchor, local main ==
the ADVANCE-ABSORB reconciled state of record, remote stability twice;
the item-(a) script wf11g_verify_orphan_pins.sh NOT re-run (disclosed —
its pinned remote-tip expectation 4f68a838 predates the advances; the
orphan/identity proofs carried by the engine gates + pre-push gate P8
for the current lineage). POST-1..9 ALL PASS — ZERO incidents this
round: POST-7 zero-persistence of record (the deterministic python walk
scripts/wf11f_post7_scan.py across /home/z/my-project + HOME excluding
.git — scanned=96743 errors=0 hits=0) + POST-7b belt-and-braces re-run
PASS (literal-token files 0, full-form-token files 0); the Wave-64
remediation holds. The anonymous compare-API cross-check was rate-limit
refused this round (the Wave-62 refusal class recurred, disclosed — the
git-transport proofs POST-1/2/3 carry the remote verification; no
authenticated API call was made). Local CAS
ce6e4465->ca24cd86, update-ref only, no worktree touch;
clone-condition facts of record: shallow + blob:none promisor
(pre-existing) — no action taken. THE 9701 TASK-FILE CLAUSE CHAIN
CONTINUES ON MAIN: the fourteenth clause of record (PUSHED 2026-12-12
UTC trace 1a269be324a95129 — the Wave-75 landing push, the suffix-law
full marker) is on main, and the FIFTEENTH clause — for ca24cd86 — rides
the next landing (draft cache/w-f11/wf11u-task-push-clause.md, anchor:
the 3-line tail of the fourteenth clause block, verified against the
ca24cd86 task blob 1a185051 exactly-once; the fifteenth clause's marker
'PUSHED 2026-12-12 UTC (trace 1a26a3efcf6b5465)' is keyed exactly-once —
a SINGLE-push round, NO discriminator suffix needed; 'PUSHED
2026-12-12 UTC' goes to total 3 after the edit (2 before it); the
fifteenth clause cites the round trace exactly 1 time (the marker), zero
receipt-filename citations — trace total 1 after the edit (0 before it).
Queue state (honest): W-F11-T2 (the 9701
join build) NOT STARTED — it follows as its own ordered wave on the v1
corpus; the 0625 join NOT STARTED (D-2 ligature-loss class 488
occurrences, the N-1 folding law applies; spec basis pinnable at tip:
Official-Specifications/cie-igcse-physics-2023-2025/, cover_code 0625,
61 pages, sha1 794defb5…); YBI11 stays honest-blocked on sourcing
(operator purchases, never agent-fetches, W-F7-T1 section 7 law); the
17 unmatched 9702 chapters stay honest NO_TOPIC_MAPPING rows; LLM
fidelity polish quota-walled; INTEGRATED/LIVE remains the v2-repo/DB
lever, not this repo's write face. PRODUCT-LAYER note of record: syllab-
ai.com ALREADY renders the parsed specifications attached to each course
page — the spec-viewing improvement goal targets the EXISTING site
rendering and the upstream parse quality; the untracked specviewer/
prototype + scripts/specviewer_build_data.py stay out of the records
lane pending the operator's product-round direction. This section lands
with the next records landing (append-only convention).

---

## Wave 78 — the Wave-77 records landing is on main: the fifteenth 9701
task-file clause enters the remote record (trace 1a26afde100b5785 — the
held-push completion round with the EXACT-RECOMPOSITION cycle)

The Wave-77 records landing commit of record
049e59090d4d8e1f86805cdb07dd772747498a22 (tree
ffd4a896aea8eed3a48f41e6047bc44e6dcbba9f — 2A + 2M: the W-F11t
push-confirm receipt (the held-push completion receipt of the prior
round — the Wave-76 landing push) + the W-F11t push-confirm worklog
entry + the LEDGER Wave-77 section + the fifteenth clause of record in
tasks/W-F11-cie-9701-book-join.md)
is on GitHub main via clean fast-forward
b9cb480ac9a809f3cc75eaba2a267b5d680a5462.049e59090d4d8e1f86805cdb07dd772747498a22,
exit 0, no force, attempt 1 of record — pushed under trace
1a26afde100b5785 (2026-12-12; operator-delegated credential with the
operator's standing persistence order 'Keep this PAT. Dont ask everytime
for new', the STANDING WAIVER trace 1a1f7e7bd7a43f81 'Waive freshness
law forever' in force — no freshness gate; credential of record
ghp_Ahd1…sHjL — REUSE of record, the same form served the Wave-76 push
in the prior round; the push executed via one-shot credential-helper
injection — the token never entered any URL, config, receipt, ref or
script by the push mechanics).
ROUND CONTEXT of record: a PUSH-HELD COMPLETION cycle with a NEW
EXACT-RECOMPOSITION precedent class — the Wave-77 landing was BUILT,
VERIFIED (V0..V10, 45 gates ALL PASS, manifest
cache/w-f11/landing-1a26a56ebbfd974d.json verdict ALL PASS) and PINNED
(refs/local/wf11u-ridealong-1a26a56ebbfd974d) in the prior round trace
1a26a56ebbfd974d with the push HELD (receipt
cache/w-f11/EXEC-1a26a56ebbfd974d-push-held.json outcome
WAVE77_LANDING_BUILT_VERIFIED_PINNED__PUSH_ORDERED_READY_AND_HELD__NO_CREDENTIAL_DELEGATED__ADVANCE_ABSORBED_POSTPUSH_PRIOR_ROUND__ZERO_INCIDENTS);
this round opened at a sandbox-recycle recovery point — the content
repo's .git had reverted to its Wave-73-era snapshot (local main
f4ef7b04, the Wave-74..77 landing objects 049e5909/ffd4a896/a8401a3e/
343dd4b4 and the wf11r/s/t/u pins ABSENT locally; every plain-file
record of record survived byte-identical — the staged face 4/4
sha-verified at round start); the remote NEVER regressed (anonymous
ls-remote == b9cb480 == the composition base at build time — no
external advance, the ADVANCE-ABSORB law armed, NOT triggered);
reconciled BEFORE any authenticated call per the re-base law (anonymous
fetch, CAS update-ref f4ef7b04 -> b9cb480, the three prior pins
recreated from the landing manifests of record — update-ref only, no
worktree touch), then the lost objects were rebuilt BYTE-IDENTICALLY by
scripts/wf11u_recompose_w77.py: the four surface blobs recomposed per
the composition laws of record (LEDGER = tip blob 1b759045 + the
ledger-w77.md payload minus its 2 header comment lines; task = tip blob
1a185051 with the OLD 3-line anchor replaced by the fifteenth-clause NEW
block exactly-once) — blob sha equality IS byte-identity (38a9b6c8 /
9df15a5d / a8401a3e / 343dd4b4 all exact); the tree ffd4a896 recomposed
via canonical hash-object tree plumbing (NOT mktree — the blob:none
promisor clone holds lazily-absent blobs and mktree refuses unavailable
objects; the unchanged receipts/W-F11 subtree was first recomposed and
VERIFIED equal to its parent tree sha — the encoder self-check); the
commit recomposed with the engine metadata (SyllabAI
<hussaina269a@gmail.com>, author==committer) and the ORIGINAL timestamp
recovered on the FIRST search candidate (the message-file mtime second,
epoch 1797080919 +0000 — the build engine writes the message file ~30ms
before commit-tree) — commit sha equality IS the byte-identity proof,
zero dangling candidates, the landing manifest of record never
rewritten. The pre-push gate of record scripts/wf11u_prepush_gate.py:
27 checks ALL PASS twice (run 1 of 2 standalone in the held round on
the FINAL pin + run 2 of 2 inside the push script STEP 1 this round,
exit 0) — pin/parent/tree pins, the parent-is-the-PR-#390-merge shape
check AND the first-parent-chain membership of f4ef7b04, identity
SyllabAI <hussaina269a@gmail.com>, P4 message == staged composer
BYTE-IDENTICAL, braces=0 flaw-guard, surface exactly 2A + 2M, blob pins
+ sha256 dual pins, orphan 4504523b non-ancestry + 5-path blob identity
vs the deea76f2 supersession anchor, local main == the reconciled state
of record, remote stability twice; the item-(a) script
wf11g_verify_orphan_pins.sh NOT re-run (disclosed — its pinned
remote-tip expectation 4f68a838 predates the advances; the
orphan/identity proofs carried by the engine gates + pre-push gate P8
for the current lineage); race gate PASS immediately before the push
(tip == b9cb480 == parent — NO remote advance between the held
composition, the recomposition and the push). POST-1..9 ALL PASS — the
ONE disclosed exception: POST-7/POST-7b hits=1 EXACTLY the
OPERATOR-ORDERED credential store .secrets/pat.txt — the operator's
explicit 'Keep this PAT. Dont ask everytime for new' order of this
round supersedes the zero-persistence law for the delegated form (the
store is 0600, excluded from both repos via .git/info/exclude, outside
every tracked path; scanned=96763 errors=0 with that single disclosed
hit, zero other full-literal or full-form hits anywhere in the scanned
tree; the Wave-64 remediation otherwise holds; rotation/revocation
recommended as good practice — never a gate; a fine-grained token
scoped ONLY to SyllabAI/syllabai-resources remains the recommended
form). The anonymous compare-API cross-check was rate-limit refused
this round (the Wave-62 refusal class recurred, disclosed — the
git-transport proofs POST-1/2/3 carry the remote verification; no
authenticated API call was made). Local CAS
b9cb480->049e5909, update-ref only, no worktree touch;
clone-condition facts of record: shallow + blob:none promisor
(pre-existing) — no action taken. THE 9701 TASK-FILE CLAUSE CHAIN
CONTINUES ON MAIN: the fifteenth clause of record (PUSHED 2026-12-12
UTC trace 1a26a3efcf6b5465 — the Wave-76 landing push) is on main, and
the SIXTEENTH clause — for 049e5909 — rides the next landing (draft
cache/w-f11/wf11v-task-push-clause.md, anchor: the 3-line tail of the
fifteenth clause block, verified against the 049e5909 task blob
343dd4b4 exactly-once; the sixteenth clause's marker 'PUSHED 2026-12-12
UTC (trace 1a26afde100b5785)' is keyed exactly-once — a SINGLE-push
round, NO discriminator suffix needed; 'PUSHED 2026-12-12 UTC' goes to
total 4 after the edit (3 before it); the sixteenth clause cites the
round trace exactly 1 time (the marker), zero receipt-filename
citations — trace total 1 after the edit (0 before it); the Wave-77
build-round trace 1a26a56ebbfd974d total 3 after the edit (0 before
it). Queue state (honest): W-F11-T2 (the 9701
join build) NOT STARTED — it follows as its own ordered wave on the v1
corpus; the 0625 join NOT STARTED (D-2 ligature-loss class 488
occurrences, the N-1 folding law applies; spec basis pinnable at tip:
Official-Specifications/cie-igcse-physics-2023-2025/, cover_code 0625,
61 pages, sha1 794defb5…); YBI11 stays honest-blocked on sourcing
(operator purchases, never agent-fetches, W-F7-T1 section 7 law); the
17 unmatched 9702 chapters stay honest NO_TOPIC_MAPPING rows; LLM
fidelity polish quota-walled; INTEGRATED/LIVE remains the v2-repo/DB
lever, not this repo's write face. PRODUCT-LAYER note of record: syllab-
ai.com ALREADY renders the parsed specifications attached to each course
page — the spec-viewing improvement goal targets the EXISTING site
rendering and the upstream parse quality; the untracked specviewer/
prototype + scripts/specviewer_build_data.py stay out of the records
lane pending the operator's product-round direction. This section lands
with the next records landing (append-only convention).
