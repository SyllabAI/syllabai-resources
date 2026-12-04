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
| F44 | 2026-10-22 (exporter namespace wave; code landed on main as bf8d56c30f — ledger row back-filled by the crop-pass wave after the gap was found) | the v2 hub bundle of record: official 1C and 2C sets shared one topicSlug sequence, and the G-E1 set-identity check compared slugs that could silently re-order across papers | per-paper topicSlug namespace (v2 law 0776f8dea7) + G-E1b set-level identity closure: official sets carry paper-namespaced slugs and the exporter asserts the set-level identity fields of the bundle of record before any delta comparison — any namespace drift fails with no disclosure path | exporter v3 (G-E1..G-E4 landed wave 12; this commit adds the namespace + G-E1b identity closure) | pinned by the exporter's own fail-closed gates; census in scripts/exporter-disclosures/2026-10-22-wave12.json |
| F45 | 2026-10-22 (crop-pass wave) | corpus-wide: the 8 crop-required stubs (2020-11 5(b)(iv), 2021-06 8(b)(iii), 2023-11 6(b), 2024-06 7(b), 2025-06 9(a)(i), 2026-06 6(b), 2021-11 2C 5(c), 2019-06 15(a)) | the honest-stub doctrine left two convertibly-croppable classes permanently stubbed: (a) text-only dot-and-cross scaffolds (bare printed element letters) that ARE the scaffold a learner completes — the automatic pass has nothing vector to anchor on, but the printed region is still a legitimate figure crop; (b) figures on rasterized archive pages, where no text anchors exist so the automatic pass never sees a cluster — yet the scan itself prints the figure | the optional manual crop pass (v0.10.1): CROP-REVIEW verdict entries may carry `manual_crop` {page, rect-in-PDF-points}; at verdict-application time the converter renders that eyeballed box from qp.pdf at CROP_DPI into assets/<id>.png, flips kind crop-required→crop, sets render=raster when the box sits inside a page raster (archive scans), and marks manual_crop=true on the asset. Fail-closed: requires verdict=accepted on a crop-required stub, the box's page must equal the stub's page, the rect must be well-formed and ≥20pt per side, else the run aborts. All 8 stubs re-eyeballed at 150 dpi with coordinate grids: 4 converted (2020-11 5(b)(iv) CH3Cl skeleton, 2023-11 6(b) H-O-O-H, 2024-06 7(b) N-N, 2019-06 15(a) tests table straight off the 144-dpi scan), 4 re-verified genuinely blank (2021-06 8(b)(iii), 2025-06 9(a)(i), 2026-06 6(b), 2021-11 2C 5(c)) with the fresh evidence appended to their notes — stub-accepted stands | C19 rewritten (7(b) manual scaffold crop), C55 added (15(a) raster manual crop), C22 re-verified; C14 recalibrated (byte floor 1000->250 B for the sparse scaffold class + new 60x40 px dimension floor via PNG IHDR — the sliver guard the byte floor was proxying); crop rects derived from document geometry (PDF text-layer letter bboxes for the three scaffolds, border pixel-profiling for the raster table), NOT from eyeballed grids (the first grid-read draft was off by up to +86pt) |
| F46 | 2026-10-22 (wave-14: answer-linkage closures + PUA pass) | 2023-11 1C MS: the 6(c)(ii)/6(d)(ii) answer rows print at indent 22 — `(ii)   best fit curve starting at 0 and levelling off at 94 cm3` / `(ii)   M1 curve starting at 0 and less steep…` — past MS_ROW_RE's `{0,20}` window, so both rows fell through to content and were absorbed into the (c)(i)/(d)(i) blocks; the two parts stayed honestly unmatched (G5 64/66) while their (i)-siblings served polluted two-part blocks | new MS_DEEP_ROMAN_RE branch (`^ {21,30}\((roman)\)\s+content`), same ascending-sequence gate as the bare-roman branch but keyed on the CURRENT entry's roman (the 2023-11 `(i)` rows arrive via MS_ROW_RE, which never touches last_roman — gating on last_roman alone would expect 'i' again). Scope audited corpus-wide before landing: exactly 2 rows in all 64 source txt files match the shape — both are these. Deep-indent LETTER markers stay refused (the F42 '(g)' fragment lesson) | C58 (both parts linked with their printed M1/M2 blocks) |
| F47 | 2026-10-22 (wave-14) | 2019-06 1C 3(d)(ii): the last honest F42 refusal — the MS Answer cell is a printed IMAGE (bordered 'Property' table with a tick column: ticks on 'high melting point' and 'unreactive'; marks 2), so positional linkage correctly found no text to link and the pipeline refused to fabricate | human-adjudicated MS-linkage ledger `MS-LINK-OVERRIDES.json` (schema syllabai.ms-link-overrides/0.1), the F37 MCQ-KEYS doctrine extended to STRUCTURED parts: rendered MS page viewed (p6, answer cell + full-page renders), the image's verbatim transcription recorded as ms_lines with the evidence chain; converter applies the ledger BEFORE solution emission, fail-closed (only when positional linkage found nothing, never for MCQ parts — those have their own ledger), and reports `ms_link_overrides_applied`. The superseded staged design (interpretive markPoint summary + an ms.pdf-sourced image asset) violates the verbatim doctrine (it rewords) and would extend assets to a second source PDF — declined | C52 rewritten (refusal pin -> adjudicated-linkage pin), C57 (ledger<->corpus bidirectional) |
| F48 | 2026-10-22 (wave-14) | corpus-wide: the source PDFs embed symbol/dingbat fonts (SymbolMT, Wingdings 1/2/3, EuclidExtra, MathType-style CID subsets) whose text layer maps to Unicode Private Use Area — 23 distinct PUA chars, ~3.5k occurrences in the source txt; ~2.4k leaked into served problem/stem/solution strings as invisible garbage glyphs (arrows served as \uf022, ticks as \uf0fc, the summation sign as \uf0e5, bond rules as \uf8e7, 1.7k dotted answer-line rules as \uf0a2…) | evidenced PUA_MAP normalization at text ingest (clean_lines covers QP+MS; page_norm mapped with the same table so anchor probes match both sides): every glyph decided from a PDF font trace + page render, eyeballed — → x3, Δ x2 (Symbol + Wingdings3), ⇌ (EuclidExtra), Σ, ✓, • x3, °, ×, ÷, − (the CID dash serves charge/subtraction/bond; minus matches the arithmetic semantics and the corpus' existing U+2212 style), ─ (the continuous bond rule; double bonds read as one longer line), ↑; dotted answer-line rules and the five cover-page paper-variant ornament pairs (seal/star, pentagons, circles, diamonds, hexagons — Wingdings2, never served) dropped as furniture. FAIL-CLOSED: an unmapped PUA char aborts the run — a new symbol font must earn an evidenced entry, never silently pass. En-route gains: 4 page anchors un-poisoned (2021-06 2C 7(c)(i) -> p18, 2022-06 2C 5(c)(ii) -> p11, 2025-06 2C 6(a)(ii) -> p18, 2026-06 1C 7(a)(ii) -> p20 — each verified a real figure-reference part; the 'Add ticks (✓) to table 1' / ⇌-symbol stems could never probe a page while the furniture chars sat mid-string) | C56 (corpus-wide PUA absence + nine mapping pins); G4 pages_unanchored improved 2->1 on three slices; marks/spec-codes/assets byte-identical corpus-wide (parity-audited) |
| F49 | 2026-10-22 (1CR tranche, trace 1a162ea420f90a75) | 2023-06 1CR | the question-start driver took the LAST QSTART_RE match in the question's footer-bounded region — the isotope label row '3  Li   73Li' inside Q3's body false-matches '^\s*3\s+[A-Za-z(' and truncated the region there: the whole (a) group (4 marks, incl. three MCQs) vanished and (b)(i)/(ii) landed in the virtual roman group as 3(i)/3(ii) (G1 parts_sum 4 vs printed 8) | first-match law: the true question start is the region's earliest '<N> <alpha>' line (lines before it are page furniture only — bare page numbers are stripped pre-scan); digit-leading SOURCE lines can only follow it. Same flip applied to the missing-question branch. Whole-corpus re-run: 32/32 existing outputs byte-identical modulo generator/timestamp | C59 (2023-06 1CR 3(a)(i) keyed A) |
| F50 | 2026-10-22 (1CR tranche, trace 1a162ea420f90a75) | 2019-06 / 2020-11 / 2022-01 / 2026-06 1CR | four printed marker-column degenerations defeated positional MS linkage (14 honest refusals + 1 MCQ key refusal on first pass): (a) 2019-06 old-format rows '3 c (i)' (bare letter + ONE space + paren roman — MS_BARE_LETTER_ROMAN_RE demanded 2+ spaces after a BARE letter), 'a (ii)' (the letter repeats on the roman row) and the glued marker-only 'b(iv)' printed BETWEEN its M1/M2 answer rows; (b) 2020-11 half-paren markers 'b)     i)' + 'ii)' continuation (open parens lost in the text layer); (c) 2026-06 paren-letter + bare roman '(e)      i'; (d) 2022-01 rotated-margin sidebar strip ('all clip with graph') interleaving before '(b)' with the (b)(i) answer sentence wrapping across the (b)/(i) rows | MS_DEGRADED_MARKER_RE branch (paren-pair-capturing; fires ONLY when ≥1 paren is missing — fully-parenthesized rows keep the exact pre-v0.12 MS_ROW_RE path so the 2020-01 '(a)(i) <digit>' rest-content rule is untouched); MS_GLUED_MARKER_RE gains the letter+paren-roman alternative; MS_HALF_ROMAN_RE continuation with the same ascending-sequence gate; MS_SIDEBAR_LETTER_RE gated on tail marks digit + letter-advance. 8(b)(i)'s wrap-split cell is not a single machine-linkable row by design → MS-LINK-OVERRIDES transcription (C64). Whole-corpus re-run: 32/32 byte-identical modulo generator/timestamp | C60 (2019-06 1CR 3(c)(i-iii)/4(b)(iv)/5(a)(ii) linked), C61 (5(a)(ii) keyed B), C62 (2020-11 3(b)(i-ii)), C63 (2026-06 1(e)(i-ii)), C64 (2022-01 8(b)(i-v)) |

| F51 | 2026-10-22 (exporter data-cut law follow-up; operator dispatch "resources-side exporter-law follow-up", v2 lane EXPORTER-LAW-1) | the hub-sync plane: the staged manifest's importSource.ref — the pin the v2 per-course pin law serves (not the corpus; zero corpus files change) | the exporter of record never touched the ref ("importSource.ref stays"), so the pin named whatever an earlier era had stamped: the wave-14 pilot pin under-claimed at the exporter-of-record commit bf8d56c3 while the run consumed 855cddcf — caught of record by v2 PIN-TIGHTEN-1 (fc7a5dc2) and tightened forward by hand; root cause filed open there | G-E5: --source-cut main@<40-hex> required with --manifest (refused without it), format fail-closed; every consumed staging topics file proven content-identical to the declared cut's committed topic.json (modulo the generated_utc/generator converter header — the data plane canonicalized byte-exact; missing staging file, unknown cut or any drift aborts before gates); the declared cut is then STAMPED into the staged manifest's importSource.ref (ref-stays retired). No disclosure path: a runner whose staging copies are not the declared cut re-stages or re-declares | negative controls live-refused before any write (malformed format / well-formed cut absent from the repo / one-byte-tampered staging copy); positive control: full 43-slice run vs the hub bundle of record with the wave-15 disclosure + --allow-new-official — G-E5 + G-E3/G-E2/G-E1/G-E1b/G-E4 green, ref stamped; no canary by design (corpus untouched — the exporter's own gates are the guard) |
| F52 | 2026-10-22 (2CR-wave follow-up; operator dispatch "corpus-wide ǻH→ΔH normalization", trace 1a163a753e3bd999) | 2020-01 1CR + 2020-01 2CR | MyriadPro-It's custom encoding renders the printed italic Delta as U+01FB (bytes C7 BB in the UTF-8 source layers — visually confusable with U+01DF, which is exactly how a first codepoint guess slipped through review and was caught by the no-op parity run: mapping the wrong char produced ZERO content deltas across all 54 slices, a deterministic disproof), so served prose carried 'ǻH' where the page prints italic 'ΔH' — 5 raw-layer hits (2 in the 1CR slice, 3 in the 2CR slice), all immediately before 'H' (Delta-H semantics) | normalize_pua gains the evidenced non-PUA mapping U+01FB → U+0394 applied BEFORE the PUA gate and on both G2 sides (the line scan + the page-level norm), so verbatim overlap is unaffected; census-gated (the 5 hits are the only C7 BB occurrences corpus-wide). Whole-corpus re-run: 158 files normalized-identical (generator/timestamp-normalized), exactly 4 content-diff files (the two 2020-01 R slices' topic.json + questions.md, ǻ→Δ ×5) — the surgical-change proof; no census count moves (ids unchanged, wave-16 stays exact) | C65 (corpus-wide U+01FB absence + the three ΔH pins; the no_pua_served checker gains the optional extra_chars law) |
| F53 | 2026-10-22 (wave-19 UX wave, back-filled from PR #57) | all 427 question stems, corpus-wide | every prior exporter version silently dropped the upstream stem_md — official questions opened cold at part (a), the largest official-vs-SME rendering gap | F-W15-1: exporter v5 restores every stem to the question's first part through the eyeballed STEM-RESTORE.json ledger (26 authored rebuilds, 16 drop-tails, 50 keep+tranche flags) + mechanical cleaning; splice-guard for converter-folded stems | wave-19 bundle PR; canaries C-span of the wave-19 run |
| F54 | 2026-10-22 (wave-19, back-filled) | official part/question ids in the hub bundle | offp_<series>_<part> collided 631x across 1C/2C/1CR/2CR of the same series — saved MCQ answers and typed drafts cross-wired between papers | ids carry the paper: offp_<series>_<paper>_<part>; rename map disclosed (scripts/exporter-disclosures/2026-10-22-wave19-ux-stems.json) and walked by the verify harness | wave-19 G-E1 rename census |
| F55 | 2026-10-22 (wave-19, back-filled) | 21 served solution blocks | the MS answer-grid header ('Question / Answer Notes Marks') printed inside solutionMd/markPoints | F-W15-2: trailing furniture lines stripped at export (solution + markPoints text) | C54 law holds corpus-wide |
| F56 | 2026-10-22 (wave-19, back-filled) | 4 honest stubs served to learners | the stub note still said 'pending scan / queued for human verification' — a queue settled in v0.10.1 | F-W15-4: learner-facing copy (draw the diagram in the answer space) | stubs render honest blanks |
| F57 | 2026-10-22 (wave-20: the stem-figure tranche) | corpus-wide: the wave-19 keep+tranche flags (38 qp-fig + 2 interleaved tables + 9 formulae letter-runs); 2 already-served (2022-06 1C Q4 apparatus, 2022-01 2CR Q3 titration) handled by reference; 1 mis-flag retired (2023-11 1C Q7 — no displayed formulae exist in the question, QP pp.18-19 eyeballed) | figures introduced by a QUESTION STEM with no part-level mention never triggered the F21 lazy crop — the restored stems read "The diagram shows..." with no diagram; displayed formulae flattened into letter runs (H C Cl H H) that no figure class matches; interleaved property tables unreadable as flattened text | converter v0.14.0 question-stem figure pass: STEM-RESTORE.json entries carry stemFigures [{id, page, rect, mention, target}] — the eyeballed crop box (document-geometry derived, eyeballed, 37/48 first-candidate rects corrected for clipped callouts/prose absorption/band slivers before final) — the pass emits crop-required stubs on the target part and the EXISTING F45 manual_crop branch renders them deterministically at verdict time; fail-closed on malformed specs and id collisions. Exporter v6 (F-W20-1): stem-figure assets on the first part render INSIDE the stem block (prose → figure → part text); part-targeted figures render in their own part's figure slot; stemFigureRef inlines already-cropped figures (F28 share-ref collapses resolved through ref_part). F-W20-2: entry.dropSpan [from,to) / entry.dropTail cut the flattened label soup the crop now serves visually (anchors verbatim, fail-closed) | C66 (corpus-wide bidirectional stem-figures ledger), C67 (2019-06 chromatogram), C68 (bond tables on 5(a)(i)), C69 (raster p12 structures), C70 (PQRSTU formulae crop); corpus: 30/54 slices changed, 48 crop assets, every other extraction field byte-identical |
| F58 | 2026-10-22 (wave-20 tooling) | run_all.sh | the runner loops every staged series × paper with no registry guard — 2021-06/2021-11/2023-11/2024-11/2025-11 never printed 1CR/2CR, so a full R-variant run crashed in G0 on the missing manifest | EXPECT_QUESTIONS registry skip guard in the runner loop (the converter's own registry of record) | full 4-paper run green: 54 slices, 22 honest skips |
| F59 | 2026-10-22 (wave-20 baseline receipt) | rebuilt-from-clean staging (this machine) | staging fidelity must be proven before a wave that moves fields: a fresh checkout + archive-fetched 1CR/2CR PDFs + regenerated text layers could silently drift | pre-change baseline: the UNMODIFIED v0.13.1 converter regenerated all 54 committed topic.json byte-identical (modulo generated_utc/generator) and all 365 committed crop PNGs byte-size identical; post-change diff is exactly 30 slices / 48 assets / zero other fields | w20 parity run; F49/F50 determinism holds on the rebuilt environment |
| F60 | 2026-10-22 (wave-20 Part C: solution enrichment) | 2019-06 1C (64 parts) + 2020-01 1C (60 parts): official solutionMd is the mark-scheme cell — median 165 chars of terse answers against SME's 732-char narrative median; the wave-15 UX doctrine sanctions authored worked answers but demands a review pass against value invention | SOLUTION-ENRICH.json (syllabai.official-solution-enrichment/0.1): 124 authored SME-style worked answers (method narrative, worked steps with the printed values, final answer, why-wrong guidance for MCQs); exporter F-W20-3 serves the authored text as solutionMd when the entry carries review=authored-r0 — the MS-derived solution_md and mark_points stay verbatim in the corpus and in the hub's markPoints (marking is never authored). Review pass, enforced at build time: numeric-token census (every data-like number must appear in the question's problem/MS/markPoints evidence, the raw QP text, or verify as correct arithmetic on printed values through an equation scanner that re-computes every ×/÷/− chain), enrichment coverage vs the guidance-stripped marking scheme, PUA/control-char exclusion — 0 problems at ship; the first passes caught and fixed real drafts (a mis-read Q15 starting mass, a wrong 13(b)(ii) mass, a wrong 10-b-i balance narrative) before any ship | C71 (ledger↔corpus bidirectional: entries resolve to real parts, carry authored-r0, differ from the MS cell; the corpus keeps its MS solution — enrichment never baked into the data plane); exporter census grows to 168 disclosed deltas |
| F61 | 2026-10-23 (wave-21: the corpus-wide solution-enrichment wave, tranche 1) | 2,483 solution-bearing parts remained after wave-20's 124-part tranche (2,607 parts corpus-wide across 54 slices, every one carrying only the MS-terse cell — median ~149 chars vs SME's 732-char narrative median); the API rate-limit wall (hard 429s for 1h+ after the ~1,400-call authoring burst) capped the first run mid-wave, so the tranche ships the verified part and queues the rest honestly | SOLUTION-ENRICH.json extended 124 -> 1275 authored-r0 entries (1151 new, all verifier-clean), authored question-by-question in batches (shared stem context, cross-part flow) from the same evidence packs the verifier consumes (question text, group stems, MS cell, mark points, choices, raw QP pages, sibling MS cells). The F60 review pass is now a COMMITTED, reproducible harness (scripts/official_examq_enrich_verify.py — wave-20 ran it locally only, a reproducibility gap this wave closes): V1 resolve, V2 shape, V3 PUA + process-language exclusion, V4 numeric-token census with a chemistry-calibrated equation scanner (3 sf chains exact to 0.6%, approx claims 5%; unicode-subscript formula digits, Group-n/charge/Step-n idioms, printed-range membership, same-sentence product/sum derivatives, sibling-MS cross-reference chains, MS-credited graph readings), V6 MCQ keyed-letter + why-wrong-every-option, V7 marking-point coverage (keyword / formula-symbol / diagram-label routes; guidance clauses split out). The first passes caught and repaired real drafts (mark-scheme narration leaking into teaching voice, MCQ why-wrong gaps, unshown numeric derivations) through hinted re-authoring; ship state: 0 problems in scope. Queued honestly for tranche 2: 1332 parts (1115 not yet authored + 217 repair-flagged drafts whose entries are WITHHELD until the hinted re-authoring verifies clean; the driver is resumable — checkpoints per slice, REDO+HINTS mode) | C71 grew min_entries=1275 (ledger-shrink guard; tranche 2 raises it to 2607); exporter run: G-E1 1151 deltas matched the filed disclosure exactly, G-E1b/E2/E3/E4 green, SME prefix byte-identical; exporter of record UNTOUCHED (v6 semantics; the wave is ledger-only, every corpus topic.json byte-identical) |
| F62 | 2026-10-24 (wave-22: enrichment tranche 2 — the corpus completes) | wave-21 queued 1,332 solution-bearing parts honestly (1,115 unauthored + 217 repair-flagged drafts withheld behind the hinted re-authoring) and shipped with min_entries=1275; the withheld drafts' ephemeral staging died with that session, and the tranche-1 ledger had never been re-verified under the committed harness's current rules | Tranche 2 authored all 1,332 from evidence in 32 question-grouped slices (each slice gated by the F60 harness; incremental per-slice outputs, resumable), then the FULL 2,607-entry ledger was re-verified corpus-wide. The whole-ledger run surfaced 30 latent tranche-1 defects (the wave-20 entries predate V6/V3 in committed form) — repaired in-wave: 6 MCQ why-wrong completions, 2 coverage gaps, 2 unshown intermediates re-chained, 1 process leak. The harness of record grew F-W22-1..5 (mark-point furniture/artifact strips incl. the invisible "cler" PDF fragment verified blank on the rendered page; case-corrected symbol/label coverage routes — they were dead code, which is exactly why pure-label mark points concentrated in the 217 withheld drafts; "Any N from" enumeration-header fall-through; decimal-safe numeric tokeniser — "1.7255" split to "1.725"+"5" under the old thousands-group on both sides; M-label evidence reads — "M2 1275" bridged; uppercase-only marker jargon so learner prose "ignore" is not a leak). 2020-01 2CR 1(b)(i) re-keyed to C: the printed MS answer row says "C number of protons" while its own narrative says "only correct answer is B ... proton number" AND "B is not correct ... neutrons" — the paper contradicts itself; QP options + chemistry of record give C. MCQ-KEYS.json adjudication now carries a paper field, the converter's override lookup is paper-scoped (legacy entries stay series-scoped), validation reports record paper-scoped application markers, C31 checks both forms; 2020-01 2CR regenerated through the converter (all gates PASS; parity exactly 1(b)(i)); the export verify harness's disclosed-class set grows "choices" (first key-change wave — the F-187 gate refused the undisclosed class, then learned it). Ship state: 2,607/2,607 authored, verifier-clean, 0 problems; all 69 canaries hold | C71 min_entries 2607 (completed-corpus assertion); serving delta = solutionMd on 1,341 parts (1,332 tranche-2 + 9 tranche-1 repairs) + the 1(b)(i) choices/markPoints re-key, G-E1-matched against the filed disclosure 2026-10-24-wave22-solution-enrichment.json; extraction fields byte-identical everywhere else |
| F63 | 2026-10-24 (wave-23: the receipts & batteries culture import) | the Task-13 cross-review of the sibling maths-B lane (4MB1) found its PLATFORM discipline ahead of ours — receipts on every claim, leg-structured probe batteries with honest N/M PASS summaries, re-execution-not-receipt-trust, incidents disclosed verbatim, rollback anchors — while its learner-facing output shipped exactly the classes our gates refuse (550/2,412 digit-soup parts, 96 lost-answer solutions, 423 in-part mark-sum mismatches, 1,435 control chars). The gap either way was process observability: this kit's gates existed, but a full run's pass/fail evidence lived only in session scrolls — no per-run artifact, no leg structure, no dirty-tree flag | RECEIPTS-AND-BATTERIES.md — the culture import: 8 laws (receipts; batteries; re-execution not receipt-trust; pre-registration & honest verdicts; census before ship; claims exist once pushed; rollback anchors; gates measure the learner surface), each mapped to machinery we already run, the maths-B failure classes cited, plus the 2 deliberate NON-imports (their per-claim yaml task board would drift against LEDGER/CANARIES; this lane has no prod plane to probe). run_all.sh is now a leg-structured battery: 5 legs (bootstrap-series-index → convert-corpus → cross-diff → aggregate-report → canaries), every failure path still exits 1 AND still writes the receipt (fail-closed unchanged); emits receipts/battery-<UTCSTAMP>-<pid>.json, schema syllabai.examq-battery-receipt/0.1 (legs[] with per-leg exit/seconds, git_head, git_dirty, N/M PASS summary, pass bit computed from legs, never asserted); receipts are LOCAL evidence — gitignored, cited from PRs/LEDGER entries, never committed as routine noise. First battery of record at tip ac59f031: 5/5 PASS in 58s (bootstrap 0s / convert-corpus 57s / cross-diff 0s / aggregate-report 0s / canaries 1s), all 69 canaries hold; the receipt honestly flagged git_dirty=true — the churn inspected line-by-line is metadata-only (generated_utc + generator strings on files last surgically re-generated, the aggregate report's paper-scoped markers), zero content diffs, corpus dirs restored in-wave — exactly the class the flag exists to make visible | none by design — docs+tooling observability wave, zero data-surface change (converter untouched, corpus byte-identical after restore, canary set C1..C71 unchanged and green); the battery receipt IS the runtime evidence, and its git_dirty flag demonstrated its value on the first run |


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

- **Wave 13 — optional crop passes for the 8 honest stubs (this run, v0.10.1)**:
  the corpus's last "figure crop required" items are dispositioned for good. All 8
  crop-required stubs were re-eyeballed against their source pages rendered at 150 dpi
  with PDF-point coordinate grids. 4 became real crops through the F45 manual-crop pass
  (the eyeballed box lives in CROP-REVIEW.json and re-renders deterministically on every
  run): the three text-only dot-and-cross scaffolds that ARE printed skeletons — 2020-11
  5(b)(iv) CH3Cl, 2023-11 6(b) H-O-O-H, 2024-06 7(b) N-N — and 2019-06 15(a)'s tests
  table, cropped straight from the rasterized p26 archive scan (render=raster; the F41
  "no crop can be produced" note is superseded — no text anchors are needed for a manual
  rect). 4 are re-verified genuinely blank (2021-06 8(b)(iii), 2025-06 9(a)(i), 2026-06
  6(b), 2021-11 2C 5(c): blank answer areas / ruled lines only) and keep their
  stub-accepted verdicts with the fresh evidence in the notes. The F19b doctrine is
  unchanged for the AUTOMATIC pass (it still never force-crops text-only scaffolds);
  the manual pass is the eyeballed human decision. Review queue after the wave: only
  the 3 honestly-unmatched answer linkages remain corpus-wide (2019-06 3(d)(ii) MS
  answer is a printed image; 2023-11 6(c)(ii)/6(d)(ii)); zero "figure crop required"
  entries. Parity vs v0.10.0: extraction fields byte-identical on all 32 slices; the
  only corpus deltas are the 4 new crop assets + their topic.json/validation-report
  bookkeeping. Canaries: 53 hold (C19 rewritten, C55 added, floor 0.10.1).

- **Waves 14-15 (v0.11.0; exporter v5) — compact back-fill**: wave-14 closed the last
  answer-linkage refusals (F46 deep-indent roman rows, F47 the human-adjudicated MS-image
  transcription ledger for 2019-06 3(d)(ii), F48 the evidenced PUA normalization table —
  fail-closed on unmapped glyphs) under the then-verbatim doctrine. Wave-15 (the
  operator's UX-doctrine wave, shipped as wave-19, PR #57) retired verbatim transcription
  as the governing law: F53 restored all 427 stems (STEM-RESTORE.json ledger), F54 fixed
  the 631 cross-paper id collisions, F55 stripped MS-grid furniture from served solutions,
  F56 rewrote the stale stub note learner-facing. The 50 keep-verdicts flagged the
  stem-figure tranche this wave closes.
- **Waves 16-18 (v0.12.0/v0.13.0; R-variant tranches) — compact back-fill**: the 1CR
  tranche converted 11 R-papers (F49 QSTART first-match law, F50 the degraded-marker
  branches — bare letter+roman, half-paren, paren+roman, sidebar strips — plus the
  F50-era MS-LINK-OVERRIDES transcription for 2022-01 1CR 8(b)(i)); the 2CR tranche
  followed (79Q/423P/770 marks) with F51 (G-E5 data-cut law) and F52 (corpus-wide
  ǻH→ΔH normalization) closing the exporter-law and source-char wrinkles. Wave-18 was
  the steady-state zero-census disclosure (a no-op re-export proving the gates hold).
- **Wave 20 — the stem-figure tranche (this run, v0.14.0)**: the wave-19 backlog closes
  end-to-end. Every restored stem's figure now reaches the learner: 48 eyeballed crops
  (43 question-stem figures/tables + the 2019-06 2C three-figure split incl. the
  part-targeted bond-energy tables for 5(a)(i); the rasterized 2019-06 p12 structures
  cropped via pixel profiling), 2 already-served figures inlined by reference, 1 mis-flag
  retired with evidence. The flattened label soup leaves the served stems (dropTail x44,
  dropSpan x2) — the crop carries the labels. Corpus: exactly 30/54 slices changed, 48
  crop assets, every other extraction field byte-identical; 68 canaries hold (C66
  corpus-wide bidirectional ledger check + 4 pins); the rebuilt-from-clean staging
  reproduced all 54 committed topics byte-identical before the wave touched anything.
  Part C — the bigger UX prize — opened in the same wave: 124 authored worked answers
  (all of 2019-06 1C + 2020-01 1C) shipped through SOLUTION-ENRICH.json with the
  build-time value-fidelity review pass (F60); the remaining parts queue for the next
  authoring waves.
- **Wave 21 — solution enrichment tranche 1 (this run)**: the wave-20 production line
  ran at corpus scale. 1275 of 2,607 solution-bearing parts now carry authored
  SME-style worked answers in SOLUTION-ENRICH.json (124 of record + 1151 new, median
  ~330 chars vs the MS cell's ~149), every one through the now-committed verify harness
  (scripts/official_examq_enrich_verify.py; C71 grew a min_entries floor). The rate-limit
  wall capped the run: 1332 parts are honestly queued (unauthored + 217
  repair-flagged drafts withheld from the ledger), the driver/verify/merge/ship tooling
  is resumable, and tranche 2 is mechanical: author -> verify clean -> merge -> re-export
  with a fresh disclosure. Exporter of record untouched; serving delta is exactly the
  solutionMd class (1,151 parts across 29 slugs, G-E1-matched).

- **Wave 22 — enrichment tranche 2: the corpus completes (this run, 0.14.1)**: the
  wave-21 queue is empty. All 1,332 remaining solution-bearing parts carry authored,
  verifier-clean worked answers (SOLUTION-ENRICH.json 1,275 -> 2,607, all
  authored-r0; the 217 withheld tranche-1 drafts re-authored from evidence after
  their ephemeral staging died with the wave-21 session). Authoring ran in 32
  question-grouped slices with the F60 harness as the per-slice gate, then the FULL
  2,607-entry ledger was re-verified corpus-wide: 0 problems. The whole-ledger run
  doubled as a regression audit of tranche 1 and surfaced 30 latent defects (the
  wave-20 entries predate V6/V3 in committed form) — repaired in-wave. The harness
  of record grew F-W22-1..5, including two genuine harness bugs the tranche exposed:
  the symbol/label coverage routes were dead code (case-sensitive patterns against
  lowercased text) and the numeric tokeniser split 4+-digit decimals
  ("1.7255" -> "1.725"+"5") on BOTH sides. One MCQ key of record changed: 2020-01
  2CR 1(b)(i) -> C via the paper-scoped MCQ-KEYS.json adjudication (converter 0.14.1;
  the printed MS contradicts itself there — its own narrative rebuts B with C's
  content). Serving delta: solutionMd on 1,341 parts + the 1(b)(i) re-key,
  G-E1-matched against the filed disclosure; extraction fields byte-identical
  everywhere else. All 69 canaries hold (C71 min_entries 2607 — the floor now
  asserts the completed corpus). The enrichment corpus is COMPLETE; what remains on
  this plane is downstream: the v2 hub re-export of record and the standing human
  items (3 no-spec-point parts, 2019-06 archive damage).

- **Wave 23 — the receipts & batteries culture import (this run; docs + tooling, no
  converter change)**: the maths-B cross-review verdict, operationalized. run_all.sh
  is now a leg-structured battery that leaves a receipt for every run — legs[] with
  per-leg exit/seconds, git_head, git_dirty, an honest N/M PASS summary and a pass
  bit computed from the legs (F63; schema syllabai.examq-battery-receipt/0.1;
  receipts live gitignored under receipts/ and are cited, not committed).
  RECEIPTS-AND-BATTERIES.md fixes the eight laws (receipts; batteries; re-execution
  not receipt-trust; pre-registration & honest verdicts; census before ship; claims
  exist once pushed; rollback anchors; gates measure the learner surface) with the
  maths-B failure classes as the evidence, and names the two deliberate non-imports
  (their yaml task board; live-prod probes). First battery of record: 5/5 PASS at
  tip ac59f031 in 58s, all 69 canaries hold, git_dirty=true honestly flagged and
  inspected to metadata-only churn (corpus restored).

- **Wave 25 — the audit §4 text-hygiene + repo-hygiene wave (this run, v0.18.0)**:
  the G8 audit's three OPEN minor classes close at source — and the census before
  ship law grew each of them. (1) F69: the "57 footer lines" estimate was the
  first census pass; the full census found 362 MS page-bottom furniture lines in
  245 corpus text blocks (153 parts, 50 slices) — the question-total footer in
  BOTH printed word orders, the paper-total line, the bare 'Total = N' fragment
  shape (2025-06 layouts), and the closing Pearson copyright block. parse_ms now
  skips every observed shape, so the exporter's serve-time strip (F-W15-2) is a
  redundant second line of defense: 50 mark points that served furniture to
  learners are clean (44 footer tails + 3 footer-only blocks + the furniture
  tails' neighbours), C77 pins the corpus furniture-free. The three footer-only
  blocks were the sharpest find: the furniture was masquerading as a part's
  ENTIRE solution — 2021-01 2CR 7(d) served an EMPTY mark-point text (its printed
  answer is a drawn displayed formula), 2025-06 2CR 7(c)(ii) served the footer
  block while the printed answer 'ethyl ethanoate' sat in a continuation row the
  row-parser mis-attributed, and 2025-06 1CR 9(d)(ii) served Q8's 'Total = 13'
  while its printed answer is two hand-drawn isomer structures. All three are
  linked through the F47 MS-LINK-OVERRIDES ledger with eyeballed verbatim
  transcriptions (canaries C80/C81/C82; the C71 enrichment gate caught the first
  one mid-wave — the battery earning its keep). (2) F70: the 15 BEL strings (6
  question stems + 9 group stems; 2023-06 1C Q6's group stem alone carried 3)
  are stripped in clean_lines and the page_norm anchor index, byte-identical to
  the exporter's stem-side _bulletize strip, C78 pins the corpus BEL-free. (3)
  F71: the 57 pre-existing orphan crop PNGs are pruned; C79 keeps the tree
  orphan-free. Serving delta: markPoints on exactly 50 parts across 48 slugs,
  G-E1-matched against the filed disclosure 2026-10-26-wave25-sec4-hygiene.json;
  problemMd, solutionMd (the authored layer), marks, choices and spec codes
  byte-identical everywhere else. Battery of record 6/6 PASS, all 77 canaries
  hold (receipts/battery-20261025T213434Z-7822.json, the post-merge battery of record).
| F64 | 2026-10-25 (wave-24: G8 fix wave — the ambiguous MCQ) | the first G8 audit (AUDIT-2026-10-25-igcse-chemistry-19.md) confirmed 1 ambiguous MCQ: 2026-06 1C 1(a) options A and D BOTH extracted as "NH4+" — the print has a RAISED 4 on the distractor and the true subscripted ammonium ion on the key; plain-text extraction flattens print scripts corpus-wide (molecular subscripts, ionic charges) | converter v0.17.0 F64 choice-script restoration (v0.16.0 claimed mid-flight by the parallel spec-lane generalization #128; F64 rebased onto it, corpus re-run identical modulo the converter header): option text re-derived from PDF span geometry — small raised span = superscript, small lowered span = subscript, floating charge span picked up geometrically even at full size; visual rows grouped around option-label anchors by baseline proximity (script spans often land in their OWN dict line — dict lines under-group; label+flatten-match row selection also kills the same-label-rows-on-one-page hazard). Fail-closed by construction: a rebuild only lands when it normalizes back to the extracted text (scripts stripped, dashes normalized incl. the en-dash the MS fonts print, whitespace dropped); no candidate, no rebuild; script-free rebuilds keep the extracted text verbatim (layout gaps are content, not noise); formula-length scope guard ≤32 chars keeps prose out. 55 choice strings restored across 14 parts; serving delta G-E1-matched | C72 (2026-06 1C 1(a) A=NH⁴⁺ D=NH₄⁺ pinned byte-exact) |
| F65 | 2026-10-25 (wave-24: G8 fix wave — the figure queue closes) | the same G8 audit confirmed 3 QP-verified missing figures (2019-06 1C Q11(b) apparatus, Q12 calorimeter, 2025-06 1C 9(a) chloroethene stub) and left a 36-part figure-language review queue (parts using figure language with no image in their question) — "the queue is finished when it is empty, not when it is documented" | 26 crops via the F57/F45 stemFigure+manual_crop ledger path: 25 new rects (STEM-RESTORE +25 specs, CROP-REVIEW +26 accepted+manual_crop verdicts incl. the 2025-06 stub upgrade) + 1 upgrade; every rect derived from document geometry (vector anchor-phrase band → drawing/text-span union with page-frame/sidebar/marks-tag filters + paragraph-margin continuation rule; 2019-06 rasterized archive pages via 200-dpi row/column ink-profile snapping) and eyeballed against the printed page (4 systematic derivation bugs found and fixed en route: raster band units, page-frame pollution, stem-continuation over-absorption, prompt-tail clipping). FIGURE-QUEUE.json (syllabai.figure-queue/0.1) is the durable disposition of record: 25 cropped + 10 served_via (question-level crops carried on a sibling part) + 12 dismissed with QP-page evidence (draw/recall tasks, printed equations) | C73 (ledger↔corpus bidirectional: cropped/served_via resolve to real assets, dismissals are real QP-verified decisions, nothing UNREVIEWED ships) |

| F66 | 2026-10-26 (Task 16: the 4PH1 landing wave) | all (tooling, 3rd occurrence) | the concurrent-merge clobber class struck AGAIN: the #136 tree-snapshot merge (T-BOOK-056 u4:c23, e70a7140) reverted the converter to its branch's stale v0.17.2 blob and reverted CHANGELOG.md's top entry, silently erasing the merged v0.17.3 physics PUA tranche (#137, 2254347353) for every downstream consumer — found during the landing pre-flight because main's converter sha no longer matched the merge sha of record (blob archaeology: 7a5c1c5 v0.17.3 → e70a714 v0.17.2; the earlier #133-clobbered-F64 and #136-clobbered-lane-12 incidents are the same class) | the landing re-ships the tranche byte-exact (sandbox copy == 2254347353 blob, sha 54b4bc83) together with the outputs generated by it, per the outputs-and-pipeline law; post-merge spot-checks now pin CONVERTER_VERSION + CHANGELOG top entry on EVERY converter-touching merge; C74 makes the tranche's absence machine-checkable so the next clobber fails a canary instead of shipping silently | C74 (spec-aware no_pua_served over the 4ph1 lane + 2 π-mapping pins) |
| F67 | 2026-10-26 (Task 16, caught by C74 pre-ship) | 2023-06/2023-11/2024-11/2026-06/2021-11/2022-01/2022-06/2019-06/2021-06/2021-01 + corpus-wide 4ph1 | the v0.17.0 vertical MS lane (parse_ms_vertical) takes the RAW layer — clean_lines bypassed by design — and skipped normalize_pua with it: all three entry-append sites stored the raw line, so mapped PUA chars leaked into 4ph1 solution_md on 16 slices (tick U+F050/U+F0B4, arrow U+F068, pi U+F070, space U+F020, dot U+F0B7, checkbox U+F044 — exactly the glyphs that mark keyed MCQ options and allowance notes); the new C74 absence law caught it at the first battery run, before anything shipped | converter v0.17.4: the vertical-lane loop rebinds `ln = normalize_pua(ln)` — indentation preserved (build_solution's NOTES_COL_INDENT column logic reads it), all three append sites store clean text; the gate stays fail-closed (an unmapped codepoint still aborts the run); chemistry bit-identity by construction (parse_ms_vertical is 4ph1-only, ms_layout:'vertical'); 53/53 re-run fresh, 74/74 canaries hold | C74 (the canary that caught it) |
| F68 | 2026-10-26 (Task 16: the 4PH1 landing census) | 4PH1 corpus-wide (parser class + image-only instance) | the physics MS text layer is CELL-PER-LINE (vertical): pdftotext and PyMuPDF render every table cell as its own indent-0 line, so the row-shaped chemistry parser has nothing to grip and clean_lines strips the bare numeral rows the layout depends on (2024-06 2P measured G5 linkage 0% before the v0.17.0 vertical state machine). The remaining disclosed deltas are this class's open census: G3 MCQ keying 39 FAIL / 14 PASS (79 of 138 MCQ parts honestly unkeyed — option-column/tick-glyph semantics), G5 answer linkage 11 FAIL / 42 REVIEW (936 of 2,171 parts unmatched, solution_md honestly absent; 1,235 linked parts all carry their verbatim MS block); plus the image-only scan instance: 2019-06 1P QP is a 144-dpi raster (32-char text layer) and the converter CRASHES on the empty footer census (ValueError max() on empty) instead of failing closed with page attribution — the physics twin of F2/F41 | LANDED-REVIEW-HEAVY under ADR-039 on the operator's explicit order: 53/58 census dirs committed with the fail-closed states disclosed (igcse-physics-19/LANE-STATUS.md is the disclosure of record; MULTI-SERIES-REPORT carries the per-slice matrix); open waves prioritized there: (1) MS-table parser (G3/G5), (2) crop eyeball (65 flagged + 30 stubs, CROP-REVIEW 4ph1 homes), (3) spec-labels (2,171 pending-llm), (4) 2019-06 1P OCR layer + crash→attribution fix, (5) pastpapers repairs (2023-06 2P mislabel bytes; 3× 2020-11 NO-QP stay na:pmt-not-listed); hub handover NOT started (two-file exporter needs a bootstrap decision; H1–H3 when gates go green) | C75 (2P footer law 70) + C76 (1P 2023-06 count 12); the G3/G5 REVIEW states are themselves pinned per-slice by validation-report.json receipts |
| F69 | 2026-10-26 (wave-25: the audit §4 text-hygiene wave — MS page-bottom furniture dropped at source) | the first G8 audit's §4 #1 ("57 Pearson MS footers in mark_points", estimated corpus-side with a single-shape regex) was the first census pass of a LARGER class: the full census found 362 MS page-bottom furniture lines across 245 corpus text blocks (153 parts, 50 slices) — the question-total footer in BOTH printed word orders ('(Total for Question N = M)' and 'Total marks for Question N = M'), the paper-total line ('Total for Paper = 70 marks'), the bare 'Total = N' fragment shape the 2025-06 text layers print, and the closing Pearson copyright block ('Pearson Education Limited. Registered company number 872828' + 'with its registered office at 80 Strand, …'). parse_ms treated all of it as content of the last open MS entry; the exporter's serve-time strip (F-W15-2) caught most shapes but not the tails, so 50 mark points carried furniture to learners (incl. 2021-11 2C 7(c): a triple tail — 'Total marks for Question 7 = 10' + 'Total for Paper = 70' + the copyright block) | converter v0.18.0 (F69): parse_ms skips every observed furniture shape before the marker-regex battery — case-insensitive, both word orders, bare 'Total =' fragment, paren/case/truncation-drift tolerant, NOTHING else; the Pearson copyright block skips as an opener+continuation pair. Three footer-only blocks fell out honestly: the furniture was masquerading as the part's ENTIRE solution — 2021-01 2CR 7(d) (printed answer is a drawn displayed formula; pre-fix served an EMPTY mark-point text), 2025-06 2CR 7(c)(ii) (printed answer 'ethyl ethanoate' + 'IGNORE hyphens' in a continuation row the row-parser mis-attributed) and 2025-06 1CR 9(d)(ii) (printed answer is two hand-drawn isomer structures; pre-fix served Q8's 'Total = 13') — all three linked through the F47 MS-LINK-OVERRIDES ledger with eyeballed verbatim transcriptions against rendered-page evidence (the C71 enrichment gate refused the first draft mid-wave: the battery earned its keep). Serving delta: markPoints on exactly 50 parts / 48 slugs, G-E1-matched against scripts/exporter-disclosures/2026-10-26-wave25-sec4-hygiene.json; solutionMd (the authored layer), problemMd, marks, choices and spec codes byte-identical everywhere else | C77 (corpus-wide: no furniture shape survives in any solution_md or mark_points text — the serve-time strip is a redundant second line of defense, never the only one); C80/C81/C82 pin the three ledger dispositions |
| F70 | 2026-10-26 (wave-25: the audit §4 BEL class — control chars normalized at source) | 15 numbered-method-step strings carried the BEL control char U+0007 (6 question stems + 9 group stems; 2023-06 1C Q6's group stem alone carried 3) — a pdftotext artifact behind 'Step 1 \x07add 25 cm3' constructs; never user-facing (the exporter's stem-side _bulletize strip removed them at serve time) but the corpus plane kept raw control bytes | converter v0.18.0 (F70): BEL stripped in clean_lines (FURNITURE_SUBS, removal without space insertion — the exact _bulletize semantics, so served stems are byte-identical before/after) AND in the page_norm anchor index + the OCR page splice (so part→page anchoring probes stay consistent — the naive corpus-only fix would have silently broken source_page attribution on the affected parts). The 2023-06 Q6 class also showed why the fix belongs in the line cleaner: that paper's layout splits 'measure' across a line break with the BEL inside the gap, and the post-strip whitespace collapse differs from a naive string replace | C78 (corpus-wide no_pua_served extension: no U+0007 anywhere in a served topic.json string) |
| F71 | 2026-10-26 (wave-25: the audit §4 repo-hygiene wave — orphan crops pruned) | 57 PNG files under slice assets/ dirs were referenced by NO topic.json (superseded stem/table crops from earlier extraction iterations; the v0.6/v0.7 waves pruned their own newly-orphaned files but the pre-existing set stayed documented, not deleted) | referenced-asset census over all 54 topic.json files → the 57 unreferenced files deleted; the census re-run to zero. The regeneration-with-prune ordering is verified stable: a full battery re-run after the prune re-renders every REFERENCED crop and resurrects none of the orphans | C79 (corpus-wide: every assets/*.png is referenced by its slice's topic.json — superseded crops are pruned in the wave that supersedes them) |
| F72 | 2026-10-26 (Task 17: the MS-table parser wave, operator order "Proceed with MS-table parser wave"; ledger IDs F69/F70/F71 were taken by wave-25's concurrent merges, so this row ships as F72) | 4PH1 corpus-wide (vertical MS lane) | the Task 16 landing's G3/G5 deltas decomposed into 6 marker-row artifact classes + 3 keying-shape misses, each proven by a census receipt before a line of fix was written (physics-intake/ms-forensics/step1-4): triple rows '4 (a) (i) content' (175 rows - the qn+letter rule swallowed the roman marker into content), letter+content rows '(b) galaxy; allow named galaxy [marks]' (842 rows - the largest loss class: the whole row appended to the PREVIOUS entry, the letter never opened; 2024-06 2P missed 1(b)/2(b)/3(b)/5(b)/7(b) exactly this way), qn+content rows '8 any six from: [marks]' (2024-06 1P Q8 - whole question vanished; 181 of 198 stripped-shape rows are numeric ANSWER content, so acceptance needs the ascending+tail-digit+indent triple gate), notes-column wraps of bare paren tokens at indent 65-70 resetting cur_letter (2020-01 2P 3(b)(ii)), a paren-less letter cell 'b) (i) ...' (2019-06 2P, 1 row), an orphan letter+roman marker '(c) (ii)' for a letter family that never opened (2026-06 2P - pdftotext merged the (c) cell into the (ii) row); keying: bare-key rows 'B;' (2022-01 1P/2P), answer rows whose choice text CONTAINS 'is not' misread as rebuttals (2020-01 1P 9(e)(ii)), 'does not affect' elimination style (2025-11 2P 2(b)) | converter v0.19.0 (re-versioned from the wave's working title 0.18.0 - wave-25 owns that number on main): all six parse families + all three keying shapes, every refinement vertical-lane-gated (chemistry's parse_ms and row-layout keying untouched bit-for-bit; the row-rebuttal lexicon hoisted BYTE-EXACT including its dormant \b\b concatenation quirk); the re-run battery caught one self-inflicted regression pre-ship (first-paren split broke 2025-11 1P 9(b) whose rebuttals carry parenthesized aliases - fixed to paren-span stripping) - the battery law worked twice in one wave (F67's C74, now this); the C74 pi pin exposed a TASK 16 MIS-LINK the wave then corrected (2024-11 1P 1(b)(ii) had served the 1(c) block '22/7 for pi' because the old parser never opened the (c) letter entry; it now serves its true 'B - gravitational;' MCQ block and 1(c) serves its own - pin re-anchored to 1(c)); corpus result: G5 2,171/2,171 linked PASS 53/53 (baseline 1,235/2,171, 936 unmatched), G3 134/138 keyed (PASS 49 / FAIL 4 - the 4 are QP-side structural classes disclosed in LANE-STATUS.md open waves: two choice-label extraction drops (2020-01 1PR 1(b) labels A-C, 2023-06 2PR 7(a) labels A-E) + two non-MCQ questions the QP parser types as multiple_choice (2022-06 2PR 1(a) matching, 2026-06 1PR 1(a) labelling)), review queue 1,080 -> 67; the last unlinked part (2026-06 2P 4(c)(i)) is an embedded equation image - MS-LINK-OVERRIDES.json entry under the F42 doctrine (eyeballed verbatim from the 150 dpi render, never model guessed; the ledger's first physics entry); chemistry no-op receipt: 2023-06 1C pre main-0.18.0 (wave-25) vs post 0.19.0 - topic.json/validation-report.json/questions.md byte-identical modulo version string, 7/7 assets, gate stdout identical | C83 (2024-06 2P G3 - triple-glue MCQ keying) + C84 (2023-01 2P G5 - qn-content bootstrap + indent tolerance) + C85 (2026-06 2P G5 - orphan-roman re-anchor + F42 override); C57's corpus scan made lane-aware (the physics override entry was invisible to its chemistry-scoped loop) |

---

## The maths-B line union (run-004, trace 1a174f587f822f61, operator-approved)

The entries below are the igcse-maths-b-16 lane's ledger of record, authored on the
branch line (t-oeq-mathsb-tranche1 @ 139ee931, converter v0.17.0-of-the-maths-line)
and unioned onto this line by run-004 after the desk-merge conflict check found the
two lines forked from the same F/C namespaces (and, in the same window, the wave-25
hygiene wave extended this line's namespaces further — the renumber targets below
are the ids free at the union landing). Original branch ids renumbered in place:
F64->F73, F65->F74, F66->F75, F67->F76, F68->F77, F69->F78, F70->F79, F71->F80,
F72->F81, F73->F82 (F73a/b->F82a/b), F74->F83, F75->F84; canaries C72->C86,
C73->C87, C74->C88. The v0.17.0-of-the-maths-line version string retires
(SPECS["4mb1"] carries the lane; the CLI axis migrated --course -> --spec 4mb1).

- **F85 — the run-004 reconciliation**: the desk-merge conflict check of PR #110
  (receipt T-OEQ-MATHSB-SERVE-1/desk-merge-check-pr110.json) found the branch tip an
  orphan snapshot with 77 shared paths diverged, a converter version-line fork
  (v0.17.0-maths vs the spec-lane line), an F65 NAME COLLISION (figure-queue vs
  maths furniture) and a C72/C73/C74 id collision with different content. Operator
  approved the reconciliation run. The union: SPECS["4mb1"] carries the COURSES
  payload verbatim; the lane-collided codepoints (F068/F06a/F075) moved to per-lane
  SPECS pua_overrides (both sides' render evidence preserved); the sequence-first
  pre-pass, the control-char census and the implicit-single-part laws are
  lane-scoped to 4mb1 (chemistry/physics byte-identity by construction — proven:
  2020-11 1C and 2023-06 1P regenerate byte-identical modulo
  generated_utc/generator); the detached-'2a' footer anchor reads the active lane's
  footer regex. THREE branch defects fixed and disclosed: (a) the committed branch
  converter's F73a ctx line lost '[m' (ln2[max(0,..) -> ln2ax(0,..) — the file
  parsed only via accidental bracket rebalance and cannot be the script that
  produced the corpus of record); (b) the topic header course_id stayed
  igcse-chemistry-19 on maths emissions (the COURSES rebind missed it); (c)
  chemistry's allowed_gaps {"4CH1-3.15C"} leaked into maths reports. The full 66/66
  corpus re-emitted under v0.19.0 with fresh deterministic staging (poppler 25.03.0):
  ALL gates PASS on every set, negative controls detected, and every emitted file
  byte-identical to the branch corpus of record modulo the five disclosed classes
  (generated_utc, generator version, F-renumber citations, course_id fix,
  allowed_gaps fix) — zero unexplained deltas; assets byte-identical. The union
  canary battery (86 = this line's 83 + C86/C87/C88) holds; C87's body adapted to
  the SPECS registry (the COURSES/PAPER_TOTALS/COURSE_PREFIX/OUTROOT globals
  retired).

| F73 | 2026-10-25 (igcse-maths-b-16 tranche-1 enablement; operator order trace 1a16f0dae0405399 "start the Official-ExamQuestion pipeline for 4MB1. Read the rules first, fetch updated ones from the repo" — the ADR-037 §scheduling-gate Cycle-2 operator decision, recorded here per the handover rule) | the converter was chemistry-hardwired end-to-end: OUTROOT, the staging filename prefix (official-4CH1-*), PAPER_TOTALS, the per-series question-count registry, the footer regex — chemistry prints '(Total for Question N = X marks)', maths-B prints '(Total for Question N is X marks)' — and the spec-resolution chain assumed SME-ExamQuestion/igcse-chemistry-19/spec_point_resolution.json (SME publishes ZERO maths-B questions, T-SME-12, so no maths-B registry exists) | the F34 pattern generalized to courses: COURSES registry {paper_prefix, paper_totals, footer_re, spec_resolution, expect_questions} + --course arg (default igcse-chemistry-19); globals (OUTROOT/COURSE_PREFIX/FOOTER_RE/PAPER_TOTAL/SPEC_RESOLUTION) rebind in main() only when --course is given — chemistry behavior byte-identical (parity proven: 2020-11 1C regenerated post-change, structure+marks sha 7b411e1db487 AND every part's problem_md byte-equal vs committed; earlier same-session parity attempt was VACUOUS — staging files were absent so the compare read the committed file twice; re-done with staged inputs, exit 0); fail-closed per-course --paper validation; G6 tolerates a no-registry course (empty registry, lawful only while 0 codes are emitted — all parts honest pending-llm); H1 baseline census receipt filed (receipts/handover-igcse-maths-b-16-h1-baseline.json, gitignored, cited here: bundle 65 sets / 1,270 q / 2,412 parts / 6,500 marks, every part sourcePaper-provenanced 4MB1/01 ×694 /01R ×516 /02 ×705 /02R ×497 across 21 dates Jun 2018–Nov 2025 = the state H2 must not degrade) | C86 (maths-b tranche-1 gates: 2025-11/02 G0–G7 all PASS), C87 (chemistry inertness: COURSES default rebind-free + the §3.4 fallback is chemistry-inert — chemistry QP/MS texts carry ZERO C0 controls, census disclosed) |
| F74 | 2026-10-25 (igcse-maths-b-16 tranche-1 layout laws — first maths series converted: 2025-11 4MB1-02) | four maths-B layout classes the chemistry-tuned parser had never seen: (a) single-part questions — the QP prints NO (a)/(b) markers, the marks appear as '(N)' after the final stem line (2025-11 Q5 '(6)', Q10 '(7)', Q12 '(6)') → 0 parts extracted, G1 FAIL honestly on the first run; (b) the printed quadratic-formula scaffold in the answer space flattens to debris lines ('b' / 'b 2' / '4ac' / '0 are x' + a detached '2a' denominator after the marks line) and leaked into problem_md; (c) parse_ms files single-part questions' MS answer rows under content-fragment letter keys — a 'b2 − 4ac' fragment keys as 'b', the cosine-rule bracket as 'c', an '(n − 9)(n − 10)' row as 'd' (verified on Q5/Q10/Q12) so the linkage finds nothing; (d) the QP text layer carries SymbolMT private-use C0 controls (156 instances / 10 codepoints on this paper) between numeric terms — probable ×/÷ operators | (a) implicit single-part law: a marker-less question region with a printed total emits ONE part (part_number = the question number, implicit_single_part: true, marks = printed total); chemistry questions carry markers corpus-wide so the branch is unreachable there (parity re-proved); (b) furniture: 'Question N continued' header sub + the exact 4-line box signature removal + the two-sided-anchored detached-'2a' removal (prev = marks line, next = question footer — no other '2a' matches); census: zero box occurrences in the chemistry corpus; (c) single-part MS union law: for implicit single parts ONLY (multi-part questions keep the exact-key laws — a spurious union can never fire there), concatenate every parsed block for the question in file order — G5 went 31/31 → 34/34; (d) spec §3.4 control-char policy: C0 controls in served strings fall back to single space, logged per-instance in CTL_COUNTER and disclosed in the validation report (control_char_fallback + review-queue entry demanding font-trace + render adjudication before these serve as operators); PUA_MAP extended with the 24 T-MIG-141 evidenced mappings (table.v1.json sha 1fdd4b4a — the DB patch of record's corpus-wide Pearson SymbolMT table; the F0E6–F0FB big-paren/bracket piece families, F05B/F05D, π, ≤, ±, ≠, ⇒, mapsto, recurring-dot, braces; F0C0 cover pentagons already mapped since wave-14) — residual PUA on this paper: ZERO after mapping | C86/C87 as F73; tranche-2 items disclosed: mark_points are whole-block points (M1/A1-row splitting is future work), superscript flattening ('4 x 2 y 2' for 4x² − y²) is the pdftotext superscript class — an enrichment-pass candidate under ADR-039, the sequence-rule composed arrows (SEQ-A1..B5) not needed on this paper |
| F75 | 2026-10-25 (tranche-2 glyph surface — the maths-B SymbolMT completion; ~25 render-evidenced mappings) | the tranche-1 PUA_MAP covered only the chemistry-exercised subset; the older maths-B embeddings carry a far wider glyph surface and the fail-closed law aborted run after run (F0A3, F021, F04A, F062/F063/F064/F065/F067/F068/F06A/F06B/F07A, F020, F05C, F0A4/F0FD/F8E6, F8F1-F8F4/F8FC-F8FE, and a WHOLE-PUA number embedding) | PUA_MAP 89 -> 126 entries, every one render-evidenced at 150-600dpi on the staged paper of record: the remaining table.v1.json entries (the F8EB-F8F0/F8F6-F8F8 families were already in), the greek scalar-parameter family (alpha/beta/gamma/delta/epsilon/zeta/eta/theta/kappa/lambda/mu/psi/phi + the script-theta F04A=U+03D1 distinct from F071's upright theta in the SAME MS), the triangle U+25B3, therefore U+2234, almost-equal U+2248, identical-to U+2261, the number sets, the modulus bars F8E6=|, the digit embedding F030-F039/F02C/F02E (the 2020-01 02R decode reproduces the printed '- 0.47, 0.47, 2.53, 2.36' row EXACT), and the full curly-brace piece families (F0EC/ED/EE left, F0FD/FE right, F8F1-3 left, F8FC-FE right). THREE embedding-conflict classes resolved by scoped laws (the run-002b font-split class, now course-scoped): (a) F061 mapsto-vs-alpha (the 'f : x F061' context law keeps mapsto; maths-B standalones are alpha), (b) F067 arrow-vs-gamma (maths-B course-wide gamma; the DB arrow evidence belongs to the 4MA1 run-head embeddings, consumed by the _PUA_SEQ sequence-first pre-pass), (c) the number-set line law (a line carrying the unambiguous F0A4=Q switches F0A5->N and F0A2->Z; elsewhere F0A5=infinity and F0A2=drop stand - the DB's biggest drop class, 5,146 inst, is untouched) | C86/C87 stand; the drain itself is the regression surface (58 slices re-runnable from staged inputs) |
| F76 | 2026-10-25 (tranche-2: the missing-question region law) | a question whose printed footer is absent from the text layer (2023-01 02 Q11) is handled by the missing-question piece path - which fired in EVERY region containing a QSTART@m match: in the Q10 handler's region a right-aligned '(3)' marks tuple after a probability '11' false-matched QSTART@11 (the F49 digit-leading-source class), so Q11 emitted TWICE (a 5-mark fragment + the true 13-mark question; sum 113/100, G1 honest FAIL) | a missing question's content lives ONLY in the first region after it: the piece fires only in the handler whose footer number is the next one above m (prev_qnum < m < qnum); earlier regions' matches are source lines by definition. 2023-01 02 re-run: G1 PASS 100/100 | covered by the C86-class drain re-runnability + the EXPECT_QUESTIONS count registry (58 footer-verified entries now pin every converted slice's question count) |
| F77 | 2026-10-25 (tranche-2: the glued question-number MS marker) | the 2022-01..2023-06 maths-B MS layouts print markers as '6(a)   AB = 5b - 4a ...' - digit and paren-letter GLUED (MS_ROW_RE requires whitespace after the digit so it never matched; MS_GLUED_MARKER_RE expects a bare letter) - parse_ms filed Q6+ as content and G5 collapsed (2023-01 02: 5/30; 2023-06 01: 12/33; 2023-06 02: 5/36; 2022-01 01: 21/31; 2022-01 02: 13/39) | MS_QPAREN_GLUED_RE + a dispatch branch mirroring the mg state machine (marker evidence, _honour_qn ascending gate, optional paren/bare roman sub-part); all five failing papers re-ran to G5 PASS | C86-class re-runnability; the EXPECT_QUESTIONS registry pins the slices |
| F78 | 2026-10-25 (tranche-2: the number-set line law) | the 2022-06 01 Venn-diagram page encodes the double-struck set letters at F0A5/F0A2/F0A4 ('the sets N, Z, Q and E' + 'Q is the set of rational numbers') - but the DB-corpus evidence for F0A5 is INFINITY (11 inst) and for F0A2 the DOTTED ANSWER-LINE RULE (5,146 inst, the corpus's biggest drop class) - a naive course-wide remap would serve hundreds of stray Z glyphs | LINE-SCOPED law anchored on the unambiguous F0A4=Q: a line carrying F0A4 is a set-notation line, so F0A5->U+2115 and F0A2->U+2124 there; everywhere else the infinity/drop mappings stand (verified: non-set lines still serve infinity/drop) | the line law is in the maths-B branch beside the F061/F067 overrides; C87's chemistry-inertness argument extends (chemistry texts carry none of these CPs) |
| F79 | 2026-10-25 (tranche-2: the SymbolMT digit embedding) | 2020-01 02R's MS carries whole TABLE VALUES in PUA - F030-F039 are the digits 0-9, F02C comma, F02E period (the printed row '- 0.47, 0.47, 2.53, 2.36' decodes EXACTLY from the text layer; render-verified) | the digit run + comma + period mapped globally (standard Symbol layout; the decode-vs-print match is the evidence); ALSO the N1 negative-control injector's KeyError guard (a degenerate marks-less part - 2020-01 01R - crashed the mark-bump injection) | the decode test is reproducible from the staged text; C86-class re-runnability |
| F80 | 2026-10-25 (tranche-2: unmarked romans are list items - collapse class) | 2020-11 01R Q20 prints construction steps '(i) closer to DA than to DC, (ii) less than 3 cm from DC, (iii) more than 4 cm from B' with NO per-part marks (a single 5-mark task) - the segmenter built 3 mark-less parts, G1 fail (sum 0 vs 5) | maths-B collapse law: a question whose parts ALL lack marks and which carries a printed total emits ONE implicit part from the whole region (the F74 law's second trigger); the single-part MS union law links it | C86-class re-runnability |
| F81 | 2026-10-25 (tranche-2: unmarked romans are list items - fold class) | 2021-06 02 Q7 prints '(b) Calculate the interest she receives in one year. (2)' then '(i) change his dollars into euros...' '(ii) change his dollars straight into pounds.' with no marks of their own - MIXED groups (a marks-carrying letter part + mark-less roman siblings); the first fold attempt concatenated the roman text into the served part and G2-D honestly refused it (the 5-gram baseline caught the blend) | the fold happens at SEGMENTATION level: a group whose letter probe carries marks and whose romans ALL lack marks finalizes as ONE part built from the group's RAW lines (stem + roman lines) - the extraction baseline stays byte-faithful and G2-D passes | C86-class re-runnability; the G2-D refusal of the first attempt is the negative control that proves the disclosure machinery works |

- **F82 — QP marks recovery for the first-sitting-era layouts (run-003, loops 1-8)**: the tranche-2
  residual tail (8 papers, C88 58/8) closed by three laws + one OCR tranche. F82a: poppler glues the
  right-column `(N)` marks marker INTO the problem text at phrase seams ('diagram (3)for the sets',
  line-initial '(1) be excluded', comma-glued 'in $,(2) that') — bare-digit paren candidates are
  collected in finalize_part (letter-preceded = function application gf(4)/h(3) rejected; direct-glue
  'on(1)the' accepted) and resolved by the QUESTION-LEVEL footer sum law as a unique exact-cover
  assignment (ambiguous → fail-closed); the marker strips from problem_md AND source_norm together
  (G2-D 5-gram provenance stays 1.0) and every fill discloses (edit_status corrected + edits[]
  structural-repair + value_trace corrected:qp-glued-marker-sum-law). F82b: markers that are
  VECTOR-DRAWN in the QP (0 digit spans in the right band via PyMuPDF rawdict/words; 235 vector paths
  — 2019-06 02R p16/p20) recover from the sha-pinned UPLOAD/ocr/<series>-<paper>/marks-patch.json
  (600dpi render transcription + tesseract 5.5.0 draft + MS Mark-column cross-check); the converter
  verifies crop sha256 + MS equality + the sum law and hard-exits on any discrepancy. The topic
  rebuild no longer drops explicit marks:null keys (the write path rendered [?] by design; the
  None-filter KeyError class is dead). 2019-06 02R closed with 15 disclosed fills (14 F82a + 1 F82b).
- **F83 — the singular-mark footer law**: maths-B footers print '(Total for Question N is 1 mark)'
  for 1-mark questions (2020-01 01 Q1, 2022-06 01R); the footer regex required 'marks' so the footer
  vanished and Σ known totals landed at 99/100 with no structural defect to attribute. footer_re
  accepts marks? on BOTH courses (chemistry A/B byte-identical — no 1-mark chemistry footers in the
  era of record).
- **F84 — the numeral-only MS rows**: the 2021-06 1MS prints a question's numeral ALONE on its line
  ('6' — the Working cell wrapped below it); MS_ROW_RE needs trailing content after the numeral, so
  the row fell through as content, the F35 ascending law then rejected 7..15 (jump from 5), and G5
  collapsed to 70% (23/33). clean_lines(keep_bare_numerals=True) preserves COLUMN-0 bare numerals in
  the MS stream only (indented bare numerals = page footers + lone answer fragments, still stripped —
  no hijack class); parse_ms honours a col-0 numeral that advances cur_q+1. 2021-06 01 G5 33/33 (100%),
  2021-06 02 30/36 (83%, PASS). Chemistry A/B byte-identical.
- **run-003 — the 8 residual loops close the drain (66/66)**: the operator's "8 residual loops" order
  (trace of record) drove 2019-06 02R (F82a/b, 15 disclosed fills), 2020-06 01R (ALL PASS first run
  under F82), 2020-01 01 (F83, 27q Σ=100/100), 2022-06 01R (F83), 2021-06 01 (F84), 2021-06 02 (F84),
  2019-01 01 + 01R (F41 OCR layer: prep_ocr_layer_2019mb.py transcribes image-only pp5+16 / p11 from
  600dpi renders, tesseract-draft + MS-arithmetic cross-checked — Q9's MS prints the (-8, 6) vector
  sum the transcribed OA/OB/AC produce, Q21's MS prints the 60-80 frequency 50 + bar height 10 small
  squares, Q17's MS prints 1459.5 and 10^3:3^3; sha-pinned ocr-pages.json, fail-closed in-converter).
  Closing sweep scripts/sweep_maths_b_66.py: ALL 66 papers G0-G7 ALL PASS under poppler 25.03.0 with
  fresh deterministic txt extraction (the environment-drift probe: 2025-11 02 byte-identical modulo
  timestamps). EXPECT_QUESTIONS footer-verified additions: 01 {2020-01: 27, 2021-06: 27, 2019-01: 27},
  01R {2020-06: 26, 2022-06: 27, 2019-01: 28}, 02 {2021-06: 12}, 02R {2019-06: 11}. C88 moved 58/8 →
  66/0 per this entry. Registry latent-defect note: the v0.16.0 chemistry G6-on-regeneration break
  surfaced (empty registry when SME-ExamQuestion/igcse-chemistry-19/spec_point_resolution.json is
  outside the sparse checkout and the legacy UPLOAD fallback is absent) — environment fix, engine
  unchanged (canonical _SPEC_REPO path of record).

## The QP-side wave (Task 18, converter v0.21.0, F85 + F86)

- **F85 — the QP-side structural classes (the wave the MS-table wave could not close)**: the
  Task 17 disclosure named exactly 4 QP-side G3 fails. The F85 census (instrumented re-parse
  of all 53 landed slices' QP text layers through the converter's own QP-side functions;
  138 option-run parts) proved the corpus law and decomposed the 4 fails into two classes:
  (a) **the marks law** — every true 4PH1 single-select MCQ prints exactly 1 mark (129/138);
  the marks>=2 exceptions are exactly the structural shapes the QP parser mis-typed as
  multiple_choice: 2023-06 2PR 7(a) place-ticks-in-the-table (2), 2022-06 2PR 1(a)
  draw-matching-lines (4), 2026-06 1PR 1(a) name-the-object labelling (4). Serving them as
  MCQs was actively WRONG: 7(a) carried a FALSE served key (`C 500 Hz is_correct`, derived
  from the compound tick rule `C and D ticked...` through the single-candidate law) and a
  false mark_point (`Answer C: 500`), and 2026-06 1(a) served its raw dot-run answer lines
  as choice texts. Fix: `finalize_part` disqualifies the option-run when the part carries
  >=2 marks (4PH1-gated) — the rows serve verbatim in problem_md, the part types
  structured, and the MS block links through the ordinary G5 lane (the tick rule, the
  matching scheme, the naming scheme serve as solutions). (b) **the repeat-first-label
  print defect** — 2020-01 1PR 1(b)'s 4th option row prints `A S` where the run is A/B/C/D-S
  (a Pearson typo; the MS of record keys `B - arrow Q` and its rebuttal row names
  `D is incorrect as arrow S`, corroborating the intended label). The row previously leaked
  into problem_md and the run served short (labels A-C). Fix: `parse_mcq_block` completes
  the run when the final row of a 4-option run repeats the FIRST label at expect==3 (the
  canonical printed run is A-D, so the completion is unique; 4PH1-gated; corpus census:
  exactly 1 instance), disclosed on the part as `value_trace.choices:
  "normalized:qp-print-defect-repeat-label ..."`. Corpus result: 53/53 fully PASS (G3
  135/135 keyed, G5 2,171/2,171), review queue 67 -> 65. Chemistry 2023-06 1C parity
  receipt: 10/10 files byte-identical (7 assets byte-exact; json/md identical modulo
  generated_utc + generator string), gate stdout identical modulo the version string. The
  two laws are 4PH1-gated (`ACTIVE_SPEC_CODE`), so chemistry/4MB1 bit-identity is by
  construction AND by receipt. Canaries C89 (slice G3), C90 (1(b) keyed B), C91/C92/C93
  (the three re-typed parts stay structured + choice-free + linked; new `part_structured`
  checker arm). Command of record: the operator's "the QP-side wave" (trace 1a17747d4703bb15).
- **F86 — the battery's drive-by findings (staging-era boundary + the run-004 tick clobber)**:
  assembling the full 91-canary battery environment (chemistry 54 + physics 53 re-emitted
  fresh; maths fetched — lane untouched) surfaced two findings. (1) **A REAL run-004
  regression**: the union added the SymbolMT digit range (F030-F039) to the GLOBAL PUA map
  for the maths 2020-01 02R decode, silently clobbering chemistry's evidence-backed
  ZapfDingbatsITCbyBT tick mapping (`F033 -> ✓`, the F48 `Place ticks (✓) in three boxes`
  entry — v0.19.0 line 262). A fresh chemistry re-emission served `Place ticks (3)`
  (2019-06 1CR 2(a)); C56's pin caught it. Repaired IN THIS WAVE as a chemistry
  `pua_override` (`F033 -> ✓`) — the union's own F068/F06a/F075 lane-split pattern applied
  to the one codepoint the union missed; census: exactly 1 F03x occurrence across all 54
  chemistry staging txt layers, so the blast radius is that glyph alone; 1C parity stays
  byte-identical. (2) **The staging-era boundary class**: three canary items (C61's
  positional key on 2019-06 1CR 5(a)(ii); C56's pins on 2019-06 2C 7(a) and 2021-01 2C
  3(a)(i)) do not reproduce from this workspace's chemistry staging txt layers on ANY
  converter era (v0.19.0/v0.20.0/v0.21.0 A/B-identical on every affected slice) — the
  served corpus keyed/linked them from an earlier staging era whose text-layer line shapes
  differ. Forensics: the row-lane rebuttal regex carries a DORMANT `\b\b` concatenation
  quirk (`...\bcannot\s+be\b` fused with the `is incorrect` alternative — the missing
  alternation `|`), hoisted BYTE-EXACT by the F72 wave per the bit-identity law; on the
  current staging the quirk lets the four rebuttal rows of 5(a)(ii) count as answer rows
  (4 distinct candidates -> the single-candidate law refuses -> unkeyed), while the served
  corpus's staging era keyed B positionally. Not a regression of this wave; the repair
  (chemistry re-staging with the pdftotext -layout method of record + the row-rebuttal
  lexeme fix with its own corpus-wide re-receipt) is queued as open wave #5 of the physics
  LANE-STATUS. Battery of record after this wave: 91 canaries, 90 hold on the fresh
  corpus; the 1 exception is C61 (disclosed above, exonerated by the A/B).

## The hygiene-v2 wave (Task 19, converter v0.21.1, F87 + F88 + F89)

- **F87 — the CONTINUES-footer class (the leak the batteries never knew)**: a user surfaced the
  live leak `…Refer to structure and bonding in your answer. QUESTION 11 CONTINUES ON BACK PAGE`
  on june-2026-4ch1-1cr 11(c). The battery v2 sweep (fa_sweep: every content string of all 54
  corpus slices + 54 hub sets + all 54 live Vercel pages) proved the class corpus-wide: **9 parts
  across 9 papers** (2020-01 1C 10(c)(ii), 2021-01 1C 11(b)(iii), 2023-01 1C 12(b), 2024-11 1C
  11(a)(iv), 2025-11 1C 10(b)(iii), 2024-06 1CR 12(b)(ii), 2026-06 1CR 11(c), 2022-06 2CR 7(c),
  2026-06 2CR 7(b)(ii)) in **5 print shapes** (caps, mixed case, no-number, the
  `NEXT / BACK PAGE` slash form, trailing period), corpus→hub→live end-to-end. Root cause of
  record: the converter battery (F69/v0.18.0, unchanged through v0.21.0) never enumerated the QP
  footer universe — the CONTINUES family was absent from FURNITURE_SUBS/FURNITURE_LINE, so the
  G-gates, the wave-25 census battery and canary C77 were all blind by construction. Task 15's
  "furniture=0" and Task 16's "100% done" were battery-limited, not absolute — disclosed verbatim
  per the honest-verdict law. Fix: the FURNITURE_SUBS regex (case-insensitive, all 5 shapes) +
  the abbreviated `Total for QN = M` footer variant the same sweep proved the v0.18.0 battery
  also missed; exporter gains `_strip_continues` serve-time defense on problemMd too (previously
  strip_furniture covered solution/markPoints only); canary C94 widens the C77 arm to the QP
  footer universe AND to problem_md/stem/group-stem fields. Corpus strips are surgical
  (9 problem_md blocks) and byte-mirror the converter rule; the next full re-run must reproduce
  them (battery covers the family now).
- **F88 — the deep-audit drive-bies (fa_deep battery v3 over corpus+hub)**: (1) **MS-grid residue
  in corpus solution/mark-point texts** — 151 solution + 84 mark-point blocks carried grid
  furniture the serve-time F-W15-2 strip had been silently removing at export: bare
  `Total`/`Answer`/`Notes Marks` lines, the `Question Answer Notes Marks` header row, bare
  `N marks` total rows, and the abbreviated `Total for Q1 = 5` / `Total for question = 5`
  footers (the v0.18.0 battery matched only the spelled-out "Question" word order). The corpus
  of record now carries the serve-clean form via the exporter's own strip semantics (VERBATIM
  clone) plus a mid-text strip limited to the unambiguous classes (bare `Total`-family and
  header rows only — bare `answer`/`mark`/`marks`/`Number` lines are wrap-ambiguous, as when
  "1 mark" splits across lines, and stay); mark-point parity hub↔corpus is EXACT at
  2,607/2,607 after the wave; canary C94 guards it. The converter-side bare-grid strip is
  deliberately NOT added in this wave — the MS-table parser may anchor on header lines; queued
  with that caveat. (2) **one `\x08` backspace** in 2024-06 2C's group stem (`+\x08–`, the
  flattened +/- terminal labels of the electrolysis diagram) — dropped at source like the F70
  BEL law. (3) **one authored caret** (`4.5 × 10^7 dm³` in 2019-06 2CR 7(d)'s authored
  solution) → proper superscript on the hub. (4) Classes measured and disclosed, NOT fixed:
  flat formula subscripts (N2/H2O — house convention of record, C56 pin), flat units (cm3/dm3 —
  F70 note of record), MS sig-fig notation `(3)` and per-row `(1)` tails (MS-faithful),
  answer-line digit runs and flattened table digits (faithful flatten, cosmetic).
- **F89 — the flat-exponent restore**: 125 corpus instances (19 slices) + 68 hub strings (52
  strings) printed `× 1023`/`× 105`/`× 10-23` where the papers print
  `× 10²³`/`× 10⁵`/`× 10⁻²³` — an information-loss class (reads as one thousand twenty-three),
  distinct in kind from the disclosed subscript/unit conventions. `restore_flat_exponents`
  normalizes at source with a validity rule that keeps the legit `× 100`/`× 1000` multipliers
  and refuses out-of-range tails (`× 1050`); canary C95 (`no_flat_exponent_forms`) guards it.
  Applied to both layers so the serve-layer composition (stemFigure transforms) stays exact.
  The converter pass is **gated to the chemistry lane** (`ACTIVE_SPEC_CODE == "4ch1"`): the
  physics lane's pin of record (C74) carries flat `× 103`/`× 108` forms, so 4PH1 decides its
  own tranche after its own census — cross-lane behavior changes are not smuggled through a
  chemistry wave.
- **Deep-audit green axes (re-executed this wave)**: assets 381/381 rawUrls HEAD 200; MCQ 143
  choice-parts 0 anomalies (exactly-one-correct, no dupes, no empty options); marks sums — every
  2C-family paper Σ=70, 1C-family Σ=110; empties 0/2,607 parts both layers; PUA/replacement/
  zero-width census clean of NEW classes; the 467 hub-vs-corpus problem transforms decomposed to
  the disclosed wave-19/20 stemFigure machinery (dropTail + stemFigure crop) and verified
  intact. Over-strip guard: the first transform pass used a wrong furniture word-set (stripped
  bare answer values `3`/`13`/`149`) — caught by pre-push eyeball, reverted, re-run with the
  exporter's verbatim word-set; the shipped prep strips NO numeric-only lines (verified:
  4(b)(i) "3", 9(a) "×2 149" tails intact). Post-transform verify: CONTINUES 0/0, grid
  furniture 0, `\x08` 0, valid flat exponents 0/0, MP parity 2,607/2,607. Battery of record
  after this wave: 93 canaries. Receipts: scripts/live-audit/ (FA-AUDIT.json, fa-sweep.json,
  fa-deep.json, prep-receipt.json + disclosure 2026-10-26-oeq-hygiene-v2.json).

- **F90 (queued, disclosed) — the bare `^\d{1,2}$` page-number rule over-reaches into MS mark_points**: the converter's FURNITURE_LINE bare-number strip (page numbers 1-36) also matches 1-2-digit MS ANSWER VALUES inside mark_points, emptying them at source (corpus) while the older-era hub export preserved them. Known instances: 4 (2021-06 1C 2(b)(ii) `25`, 2021-11 2C 1(d) `73`, 2021-01 2CR 6(c)(i) the `/1000` dm3 conversion line, 2023-06 2CR 7(c)(i) `1`). This wave restores the corpus to the serve-form of record (hub textMd); the converter fix (MS-side-aware bare-number rule, i.e. page-number lines only outside MS-cell extraction) is QUEUED for the next converter pass with its own census — until then the r1 restores are surgical and C94's arm stays number-blind by design (bare digit lines are content, not furniture). Disclosed 2026-10-26, hygiene-v2 r1.
- **r1 parity receipt**: mark-point parity hub<->corpus EXACT 2,607/2,607 after the 4 restores (was 2,603/2,607 pre-r1); corpus/hub/live CONTINUES=0, grid furniture=0, \x08=0, valid flat exponents=0 (postverify.json).
- **F91 — the maths-B serve-hygiene wave (T-OEQ-MATHSB-SERVE-1 run-001, converter v0.22.0)**: the
  wave-25 serve card's G-S4 gate caught the maths-B export carrying 35 C1 controls + 107 U+FFFD
  (run-003, trace 1a1777580eb2a10d); the operator ruled option A — the resources-side hygiene
  wave (trace 1a177a00bc816e05). Root cause: broken-symbol-font glyph slots in the staged
  pdftotext layers — SymbolMT subsets mapping math glyphs into C0/C1 (∠ ∩ ∪ ∈ ∅ ⊂ ∉ △ λ μ π °),
  broken TimesNewRoman subsets applying a uniform **-29 ASCII shift** (space->0x03, '.'->0x11,
  digits->0x13..0x1c, lowercase->uppercase-29, '='->invisible real space), U+FFFD unresolvable
  OCR structures (2019-06/02 MS fraction bars / radicals / matrix parens / tall-paren pieces),
  RTL/bidi wrappers, Cyrillic/Thaana/Latin-1/IPA oddball slots (Ȝ ȝ ʌ ð í ү މ), U+FFFC object
  placeholders. The repair of record: `scripts/official_examq_text_repairs.py` +
  `official_examq_text_repairs.json` — **256 per-line rules over 8 staging files**, each
  adjudicated eyes-on against 150/300/600dpi page renders (evidence pack: wave receipts
  evidence-r2/), the 2019-06/02 MS rules cross-checked against the SME twin's UIUX-TIER-B-RUN-004
  lineage; every rule carries a sha1 line guard (a drifted staged layer FAILS the run,
  fail-closed). Applied at the txt read so the repaired text IS the extraction of record (G2-D
  provenance moves with it); lane-scoped to 4mb1; U+FFFC strips corpus-wide (11 instances / 6
  files). The 12 affected sets re-emitted: G0-G7 ALL PASS; census EXACT 66/1281/2443/6600 with
  question/part/marks structure + part ids STABLE; canaries re-proven at this base (2020-11 1C +
  2023-06 1P content-identical modulo generated_utc; untouched-maths 2020-11/01 identical to
  HEAD). Structured emission audit: repair-class changes only (2019-06/02: 40/122 field blocks,
  every hunk a repaired structure). Known residual, disclosed NOT fixed here: the 2023-2026
  generation QPs carry the same slot class at lower density (~900 txt-layer lines / ~25 files —
  the \x1f inequality/angle/minus slots, i-acute minus, IPA-lambda pi) — pre-existing serving
  style, no H2 regression, filed for a follow-up census. Receipts: T-OEQ-MATHSB-SERVE-1/
  run-001-hygiene-wave.json + evidence-r2/.

## The deep-audit shape-hygiene wave (Task 19 r2, converter v0.23.0, F92–F98)

A user-served report on `june-2026-4ch1-2c` ("It has so many issues") drove the corpus-wide
deep audit beyond the furniture universe (battery v3: 30 furniture families + 10 shape
families + consistency re-checks, all 54 slices / 2,607 parts, corpus+hub+live). The audit's
head finding: the gates' figure machinery is MENTION-driven ("table/diagram/grid/apparatus"
nouns), so printed drawings whose text layers linearize into atom-run garbage served for
years with zero gate coverage — the same battery-blind-spot shape as F87 one level deeper.

- **F92 — the tick-glyph mojibake sub + the mirror law**: `ticks (ü)` → `ticks (✓)`, scoped to
  the instruction phrase (census: 3 instances — 2025-06 2C 5(c)(i), 2025-11 2C 1(a), 2026-06
  2C 2(d)(i); the printed grid-cell tick in 2025-11 2C 1(a) stays verbatim — question content).
  The sub MUST be mirrored into the page-normalized anchoring text: without the mirror the
  subbed parts lost their page anchor live (2025-06 2C 5(c)(i), 2025-11 2C 1(a) → source_page
  None + crop-required downgrade, caught in the wave's own first run). Same mirror pattern as
  the F70 BEL strip.
- **F93 — the third question-total footer word order**: `Total for question = N marks` (number
  after the equals; the F87 pair covered `Q<N> =` and `Question <N> =`). Found in the full
  re-run reconciliation (2022-01 1C Q9 solution tail); the corpus of record is already clean
  (surgical wave), the converter + C94 regex close the class for future runs.
- **F94 — G3 drawing-option MCQ candidates (the vacuous pass)**: 2026-06 2C Q1(b) is a
  printed-options MCQ keyed C whose options are drawings; the v0.22.0 gate reported "0 MCQ
  parts" and passed vacuously. G3 now censuses which-structure/A–D-run parts without
  choices[] into details + review queue. Corpus census: 9 true drawing-option MCQ parts
  (2020-11 2CR 1(b), 2021-11 1C 1(a)(i)–(iii), 2023-01 2C 2(a)(i)–(iii), 2026-06 2C 1(b)) +
  2 battery false positives dismissed (2023-06 1CR 2(c) dye letters, 2023-06 2CR 5(d)
  electrode labels). None ever lost a key — the enrichment layer answered all of them.
- **F95 — G7 mp_answer_gap census (the sum-law blind spot)**: G7 verifies ΣMP == marks, never
  MP content — 2026-06 2C 5(a) passed with served MPs "If M1 and M2 not fully" / "max 1 mark"
  (two fragments of ONE margin note; the two printed displayed-formula answers absent).
  Census: 4 parts (2026-06 2C 5(a), 2023-06 2CR 7(c)(ii), 2024-06 1CR 10(b)(ii), 2025-06 2C
  5(d)(ii)) — the MS-answer-is-a-drawing class; fix needs MS-side crop support (converter
  renders QP-side only today), filed as open wave.
- **F96 — G4 drawing-linearization census (the mention-driven blind spot)**: problem_md with
  ≥4 single-letter atom-token runs or bond-fragment triples and NO figure asset. Corpus census
  at fix time: 18 parts across 14 slices — only 3 had ever entered the G8 figure queue (the
  queue's source census was itself mention-driven). The 2026-06 2C tranche (1(b), 1(c)(ii),
  1(c)(iii)) is fixed in this wave; the remaining 15 are the PINNED open queue (C98 +
  disclosure `drawing_linearization_open`).

  **Task 20 closure (2026-10-27): the pinned 15 were cropped+stripped (16 crops incl. the F94
  particles owner) — and the closure re-census found the census itself UNDER-INCLUSIVE: 6 more
  parts whose atom runs are broken by multi-char tokens (`HO`/`CH3`/`COOCH3`/`C6H4`/bracket
  glyphs) never matched the ≥4-consecutive-shape reads: 2020-01 2C 6(d)(ii), 2021-01 1CR
  8(b)(iii), 2021-06 1C 5(c)(i), 2022-06 1CR 7(d)(i), 2022-06 2CR 5(c)(ii), 2023-06 1CR
  10(c)(i). All six cropped+stripped in the same wave (same machinery, same eyeball ledger).
  The C98 arm counts ≥4 single-letter atom tokens corpus-wide after stripping authored
  element=value patterns ("C = 44.7%" percentage/Ar composition text is chemistry, not
  linearization — the 2026-06 2CR 6(a) false-positive class), pins expected_open = 0, and
  self-validated 15→15+6 on the pre-wave corpus. The 4 solution_md-only residue parts and
  2023-01 2CR 4(b)(ii)'s residual bracket-linearized equation (own crop already serves the
  printed figure) remain the reconciliation wave's class.
- **F97 — the bare-answer fallback (completes F90's queued intent for the real-answer
  parts)**: linked part + marks>0 + empty solution_md + real (non-fragment) MP text ⇒
  re-emit the part's own verbatim MP text as solution_md, disclosed via edits[]. Census:
  2021-06 1C 2(b)(ii) `25`, 2021-11 2C 1(d) `73` — exactly 2 of F90's 4 known instances.
  REFUSES the marks-digit-leak shape (bare digit == part marks; 2023-06 2CR 7(c)(i) `1` —
  the printed answer is a drawing; re-emitting would fabricate). The refusal class is
  fail-visible via F95 + review queue. The 4th F90 instance (2021-01 2CR 6(c)(i) `/1000`
  line) is untouched — its solution_md is non-empty; the missing conversion line is a
  fragment-tranche item for the same MS-crop wave.
- **F98 — text-repairs go file-scoped + the chemistry tranche**: the v0.22.0
  `lane == "igcse-maths-b-16"` gate becomes file-scoped (rule keys are exact staged
  filenames; maths-B behavior byte-identical by construction). 18 new sha1-guarded rules
  blank the 2026-06 2C drawing-linearization lines (1(b): 6; 1(c): 5; 1(c)(ii): 5;
  1(c)(iii): 2) — each blanked line's printed content is served by an eyeballed crop.
- **The 2026-06 2C crop tranche**: `asset_1_b_structures` (p4 [88,554,552,736]), 
  `asset_1_c_displayed-formula` (p5 [215,83,380,150]), `asset_1_c_ii_equation` (p5
  [40,276,548,354]), `asset_1_c_iii_polyester` (p5 [130,415,465,485]) — stemFigure stubs +
  F45 manual_crop renders at 150 dpi, eyeballed twice (rect derivation + rendered PNG).
- **The reproducibility-debt disclosure (a new hazard class)**: a full v0.22/v0.23 re-run of
  the committed corpus diverges from the corpus of record on 14 slices (all default-paper
  1C): MCQ positional keys lost (choices[].is_correct dropped; "Answer B: 3" → raw MS block
  + review-queue), committed superscripts re-flatten (the 0.21.1 restore pass does not fire
  on the staged layers as committed), and the deferred MS-grid residue classes re-enter. The
  corpus of record is NOT re-derivable from HEAD converter + staged layers on those slices;
  the wave therefore shipped SURGICALLY (2 regenerated slices + 3 surgical patches) and the
  reconciliation is filed in AUDIT-2026-10-27 before any future full re-run.
- Ship state: 2 slices regenerated (2026-06 2C: crops + strips + ✓; 2025-11 2C: ✓),
  3 surgical patches (2025-06 2C ✓; 2021-06 1C + 2021-11 2C F97), converter + text-repairs +
  ledgers + 3 canaries (96 total), disclosure 2026-10-27-task19-deep-audit.json (9 changed
  parts = 7 this wave + 2 carried from wave-26). Battery: G0–G7 ALL PASS on both regenerated
  slices; C96/C97/C98 + C22/C73 green on the full 54-slice staging; C13/C71 remain
  red-on-main (pre-existing, the same disclosed 7(c)(i) class) — recorded, not worsened.
| F99 | 2026-10 (Task 21 crop-eyeball wave) | 4PH1 corpus (all 53 slices) | (a) the figural-mention resolver serves WRONG-REGION crops when the mention is conceptual or lexically false — the solar-panel photograph served for 'line graph' (2020-06 2PR 4(b)(v)), the loudspeaker diagram served cross-question for 'graphical method' (2021-11 1P 6(c)), an energy-store table served for 'Draw a Sankey diagram' (2023-01 1P 3(b)(i)), a stem figure served for 'which type of graph' (2023-01 2PR 3(c)), the fission-reactor stem diagram served for 'National Grid' (2026-06 2P 4(c)(ii)); (b) emitted crops can target the wrong page/bounds entirely (Diagram 1 served for a Diagram 2 part; a results table served for the next-page plot grid; a cut y-axis label; a p8 stem illustration for the p9 force diagram; a too-tight nuclear equation; a stem apparatus for the variables table; a ramp diagram for Table 1); (c) stubs whose figure prints one page AFTER the mention anchor could never be manually cropped (the F45 page guard) | verdict vocabulary extension, all fail-closed: 'rejected' (kind==crop) withdraws a wrong-region crop to an honest crop-required stub (review_verdict 'rejected'); 'recrop' (kind==crop) re-renders the same asset id at the eyeballed box; 'page_move: true' consents to a cross-page manual_crop/recrop (the asset's page follows the box, disclosed on the record). CROP-REVIEW.json gains the first 34 `4ph1-<series>:<paper>` homes (65 verdicts); every replacement rect proof-rendered + eyeballed before shipping | C99 (rejected demotion), C100 (recrop page move); C22 vocabulary extended |
| F100 | 2026-10 (Task 21 spec-labels wave) | 4PH1 corpus — all 2,171 parts | the physics lane carried 0/2,171 spec tags (every part honest pending-llm); the SME igcse-physics-19 registry (186 codes) was wired but unexploited. LLM near-misses on the closed vocabulary: '1.28' for 1.28P, '3.19P' for 3.19 (the P-suffix classes are converter practicals, not spec statements), a part label emitted as a code ('9(b)(i)'), '8.1' for 8.2, '5.4P' for 5.4, '1.22P' for 1.22 | per-slice LLM adjudication against the registry with hand adjudication of the 9 near-misses against the published wordings + 93 unresolved parts dispositioned per the F38 wave convention (61 terminal no_spec_point: pure graph/table skills, apparatus choice, safety, design critiques, graph-type justifications, data-relationship tests; 32 hand-filled content tags). Final 2,106 llm-spec-wave + 65 no-spec-point + 0 pending-llm; G6 re-validates every emitted code | C101 (spec-tag terminal, 4 papers, labels↔corpus bidirectional) |
| F102 | 2026-10-27 (Task 22 repair-reconversion + eyeball tranche) | 2023-06 4PH1-2P: the archive defect of record (Task 14) — qp.pdf held the 2PR Examiners' Report bytes whose sha faithfully matched its manifest, so G0 could not see it — was repaired in the archive (Task 15 mislabel-repair wave: the Paperlords plain QP, content-verified) but the lane still had no slice | verify + consume the repair: the repaired qp.pdf re-verified end to end (sha vs the archive manifest; cover 4PH1/2P June 2023; log P71957A matches the MS of record; 8 footers sum 70; Adobe InDesign native, G0-D cover probe clean); the slice reconverted from the repaired bytes (G0–G7 all PASS, 36 parts G5-linked, expect_questions seed 2023-06 2P = 8 added); the 36 parts spec-tagged (34 llm-spec-wave hand-verified per part + 2 terminal no_spec_point: scale-reading on the printed trace, equipment recall); the 'grid' false-mention pair eyeballed: 6(a)(i) is the NATIONAL GRID (the F99 false-mention class recurring) — the emitted crop (the Q6 stem photograph) REJECTED to an honest stub; 3(a)(i) is the oscilloscope's positively-charged grid component (a stem-owned figure the lane does not serve) — stub-accepted; the 2 emitted crops accepted after eyeball (the Temperature–Time plot scaffold; the calorimetry apparatus diagram) | second `4ph1-<series>:<paper>` CROP-REVIEW tranche + spec-labels wave file; the lane's convertible corpus completes (55/58; only the 2020-11 NO-QP trio stands, na:pmt-not-listed, one-round source probe receipted) | C104 (repaired 2P footer law), C105 (repaired 2P count), C106 (the National-Grid rejection demotion); NC 3/3 |
| F101 | 2026-10-27 (Task 22 OCR wave) | 2019-06 4PH1-1P: the archive QP is an image-only Pearson-DAM print-to-PDF scan (zero text layer — the staged pdftotext output is 32 bytes of form feeds; the Task 15 CRASH-RECEIPT: the converter died on the empty footer census with a bare ValueError); physics twin of the F41 chemistry case | the OCR source-layer machinery (F41) is converter-side wired but had never been staged for physics; the crash class had no honest receipt | staged `UPLOAD/ocr/2019-06-1P/` (25 content pages transcribed from the 600-dpi render, tesseract 5.5.0 --psm 6 drafts cross-checked against the healthy MS text layer; per-page corrections ledger with evidence; `ocr-pages.json` sha256-pinned incl. source_pdf_sha256) committed as `scripts/prep_ocr_layer_1p_2019.py` (deterministic, idempotent); the converter verifies every sha (mismatch aborts), splices the prepared text into page_norm (page anchors work end-to-end — 0 unanchored parts), excludes recovered pages from the G1 image-only attribution, and emits `ocr_pages` receipts; CONVERTER: the empty-footer-census branch now fails closed with a machine-readable G1 FAIL attribution (naming the class + the OCR remedy) instead of a bare ValueError — proven by a negative-control run on the original 32-byte text layer (rc=1, G1 FAIL receipted); chemistry 2023-06 1C parity: questions.md byte-identical, 7/7 assets byte-identical, topic.json/validation-report identical modulo generated_utc + generator version; G1 footer law holds on the recovered census (12 footers, 110/110, every part-sum exact); expect_questions seed 2019-06 1P = 12 added | C102 (OCR 1P footer law), C103 (OCR 1P count); NC 3/3 |

| F103 | 2026-10-27 (Task 22 hub-export wave) | the hub plane: igcse-physics-19 served NO official past-paper sets (no official-papers.json; the SME provenance reconstructions were the only Past-Papers source — noisy labels back to 2012, sparse keyed MCQs) and the exporter/verifier of record were chemistry-hardcoded (CORPUS/RAW/slug prefix/EXPECTED_CENSUS/stem-ledger keys/G-E5 rel path/curriculum/topicId seed/dest/manifest note) | the lane-registry generalization (--spec 4ch1\|4ph1, the Task 14 pattern): chemistry default byte-identical (parity receipt: staged questions.json + official-papers.json byte-identical vs the pre-change exporter at the cut; G-E1 no-op; G-E1b 54/54; self-test 4/4); physics lane with the 55-slice frozen census (Task 22 MULTI-SERIES-REPORT @ v0.25.0); topicId seed lane-scoped (the bare-series seed would collide with chemistry's topicIds — the F44 collision class, lane-wide); the bootstrap export (empty official seed + --allow-new-official, 2,254-part 'new' census disclosed exactly: scripts/exporter-disclosures/2026-10-27-task22-physics-bootstrap.json; G-E5 55/55 staging-vs-cut; the compact-serialized v2 questions.json normalized to the canonical indent=1 form, content parsed-level identical — the G-E4 byte law then holds going forward); the F-187 verify green pre-sync + self-test 4/4 post-sync; CI: the physics bootstrap disclosure shadowed the global $LATEST slot (the Task 21 class) — filed the post-bootstrap emptied chemistry census as the new $LATEST, then the verifier artifact sync fix (the run-repo copies of the arg-order + report-key fixes had not made PR #184's first commit) | **H3 CUTOVER LANED**: v2 PR #403 merged c89c71e64aee — official-papers.json (55 official sets: 540 questions / 2,254 parts / 4,970 marks) serves the Past Papers plane, questions.json canonical (24 SME sets content-identical), manifest ref stamped main@6298eb94479a25e3f3d22d66a51c29eb8b67e071; the handover receipts: H1 baseline + H2 comparison (55 official rows vs 43 SME provenance rows, 0 blockers; SME-only rows are the legacy 4PH0-era sessions + the 3 NO-QP 2020-11 dirs; first-match-wins keeps SME there) | the exporter gates are the guard (F51 convention: no canary for a manifest-plane wave); G8 post-completion audit of record in the wave receipt |

- **F104 — canaries shipped without checker dispatch arms (the vacuous-red lesson)**: Task 19
  added C96/C97/C98 to CANARIES.json but check_canaries.py never learned their check types —
  every run failed them as `unknown check type` (red-on-main since Task 19, alongside C22's
  three unledgered `review_verdict: accepted` assets from the 2026-06 2C tranche, flagged by
  C22's reverse direction). Nothing downstream gated on it: a red canary suite merged twice
  (Task 19 r2, physics #185) without anyone noticing the arms were missing. Task 20 lands the
  three arms (tick-mojibake sweep, empty-solution law with the fragment/marks-digit honest
  class, the F96 census with expected_open), backfills the 4 missing CROP-REVIEW entries from
  the STEM-RESTORE rects, and re-homes the C56 Symbol-bracket pin (2022-06 1CR 7(d)(i) →
  2023-01 2CR 4(b)(ii)) because the wave cropped+stripped the linearization the old pin lived
  in. **Rules: (1) a canary PR that adds a new check type MUST add the dispatch arm in the
  same commit — CI must gate check_canaries.py exit code; (2) a wave that removes a pinned
  string re-homes or retires the pin in the same wave with evidence.**
| F104 | 2026-10-27 (G9 learner-surface gate + rendered-question benchmark; operator mission trace 1a17c2d08321db01) | the serving plane had NO rendered-surface gate: G0–G7 + the G8 audit prove conversion/product process, but "a question that looks correct in Markdown but fails in the actual renderer" was an unchecked class — and the first G9 rendered run immediately proved the gap: `images-loaded` FAILED corpus-wide-class on physics (31 crop PNGs across 16 slices — worst the 2019-06 1P OCR tranche with 10 — were pushed through the git-data API as UTF-8 TEXT blobs: every byte >= 0x80 UTF-8-encoded (89 -> C2 89), served bytes start C2 89 50 4E 47, Chromium nosniff refuses decode: BROKEN FIGURES AT HTTP 200 — the exists+200 probe class (G8 artwork item 6, "424 image URLs 200") cannot see it; plus 1 dangling reference (2023-01 4PH1-1P asset_3_b_i_diagram.png, part 3(b)(ii), no blob at path) | **G9 LANDED** (named G9 because the repo already had a G8 post-completion audit — the mission's "G8: Learner-Surface Quality" is not equivalent and a gate-id collision was refused): frozen benchmark contract `benchmark/cases.json` v1 (8 real slices, 3 lanes, 16 risk classes, expected facts/counts/MCQ interaction specs/solution facts); static leg `scripts/official_examq_g9_static_check.py` (corpus + serving-bundle modes; marks/count/MCQ-key laws, asset presence; run in the run_all battery as `g9-static`); rendered leg `scripts/official_examq_g9_render_check.py` (agent-browser drives the REAL syllabai-v2 hub: blocks/marks-meta/images-decoded/facts-visible/no-katex-error/no-raw-tex/no-md-artifacts/MCQ correct+distractor deterministic marking/solution reveal/screenshot; renderer class recorded per receipt); casegen committed for provenance; PASS/REVIEW/FAIL/NOT_RUN semantics with NOT_RUN-never-passes; receipts `syllabai.g9-{static,render}-receipt/0.1` under `benchmark/receipts/2026-10-27-run0/`; canaries C107 (static corpus green) + C108 (mutated-fact negative control MUST FAIL). **THE REPAIR**: the latin1->UTF-8 transform is byte-exactly reversible — 31 blobs re-pushed as base64 after decode-verify (PNG magic) in PR #187 (merged 4a10484a99) — whose blobs initially landed at a stray repo-root assets/ dir (census-relative paths; 2 name collisions) and were re-placed at the slice paths of record + the 29 strays deleted in PR #189 (merged b27fab0ea6); the dangling 2023-01 crop rebuilt from the archive QP at 150 dpi (F45-style, proof-rendered + eyeballed twice, sha256 96603e0c…6714d). **POST-REPAIR STATE**: asset byte census 1192 unique = 1161 valid / 31 mojibake (repaired) / 1 dangling (committed); G9 rendered 8/8 PASS (local syllabai-v2 runtime, Next.js 16.3.8) + 2/2 spot PASS on the deployed hub of record; static corpus 8/8 + static bundles 8/8; mutated-fact control FAILs as required; dead-renderer control NOT_RUNs as required. Documentation reconciliations: README physics status updated to the 55/55 + H3-cutover truth (LANE-STATUS/manifest of record), gate catalog + benchmark cross-linked in AGENTS/README | C107 (g9 static corpus green), C108 (mutated-fact negative control); renderer-class receipts distinguish production-renderer evidence from static evidence |
| F105 | 2026-10-27 (G9 aggregation-semantics correction + the asset-byte guard; operator order "Correct and test G9 aggregation semantics" + "Prevent corrupted binary assets", trace 1a17caefa2eff911) | TWO DEFECTS. (1) DOCUMENTED-VS-IMPLEMENTED AGGREGATION DISCREPANCY: benchmark/README.md said "an aggregate where any case could not be established rises to REVIEW" and "NOT_RUN never treated as PASS", but the static checker's case dispositioner marked a case PASS whenever ANY check passed — corpus-mode `figures-inlined-count: NOT_RUN` (and absent-from-verbatim-layer fact/solfact NOT_RUNs) silently rode inside PASS dispositions, and the render leg had the same class (a mid-run driver failure left overall=PASS; a failed screenshot rode inside PASS). A required check that cannot be established could therefore be masked by successful unrelated checks — exactly the missing-evidence laundering the documented rule forbids. Evidence-honesty finding in passing: the run0 evidence table cited three render/control receipts (`g9-render.receipt.json`, `g9-render-vercel-spot.receipt.json`, `g9-notrun-control.receipt.json`) that were never committed to the repo. (2) THE F104 CORRUPTION BOUNDARY HAD NO GUARD: the 31 mojibake PNGs entered through an ad-hoc git-data API push (UTF-8 TEXT blobs) and NOTHING in the pipeline could refuse that class at any boundary — the committed repair pushers still had only a bare magic assert, and no format-truth validation existed anywhere before publication | (1) THE AGGREGATION LAW AS CODE — `scripts/official_examq_g9_semantics.py` (single source of truth, consumed by both legs + the new aggregator): required-check PASS/FAIL/NOT_RUN law (NOT_RUN never passes; mixed cases REVIEW; pure-NOT_RUN cases NOT_RUN; FAIL dominates), `NOT_APPLICABLE` outcome REQUIREMENTS (a check not applicable at one layer is excluded from that layer's required set ONLY when the contract explicitly names the responsible validation layer in a `responsibility` field — delegations of record: figures-inlined-count -> static-bundles+rendered; absent-from-verbatim fact/solfact -> static-bundles+rendered; never a silent pass), and the OVERALL gate law (`scripts/official_examq_g9_aggregate.py`: PASS only when all three MANDATORY legs static-corpus/static-bundles/rendered ran green AND every delegation is covered by a green responsible leg; FAIL > REVIEW > NOT_RUN > PASS). `official_examq_g9_static_check.py` 0.2 + `official_examq_g9_render_check.py` 0.4 refactored onto the law (screenshot evidence demoted to non-blocking requirement=evidence; driver-failure cases now rise to REVIEW via leg aggregation); both committed repair pushers route through the guard; the law's seven required scenarios + asset fixtures pinned by `scripts/official_examq_g9_tests.py` (zero network) in corpus-gates CI. (2) THE ASSET-BYTE GUARD — `scripts/official_examq_asset_bytes.py` at the earliest reliable boundary BEFORE commit/publish: format-truth validation by actual bytes (PNG signature+chunk CRC walk+IHDR sanity+IDAT zlib decompress+scanline law+IEND; JPEG marker walk+SOF/SOS+EOI; GIF87a/89a+trailer; RIFF/WEBP chunk walk; %PDF-/%%EOF; SVG structure — never "assume PNG", never extension-trust, never URL-status-trust), UTF-8-mojibake rejection (bytes that utf8-decode and latin1-re-encode to a known binary signature — the observed C2 89 50 4E 47 class — with actionable path-naming errors), `publish_git_blob()` (validate BEFORE the POST, base64-only binary encoding, then READ-BACK sha256 byte-identity demand — an HTTP 200 from API or CDN is never evidence by itself), `--scan-corpus` (every assets/ file byte-validated + dangling crop references reported; CI step in corpus-gates), and the static leg's new required `asset-bytes-valid` check per benchmark case. Infra-layer discipline: validators are provider-free; GitHub appears only in the publication wrapper. Regression fixtures: valid/corrupt/mojibake/wrong-signature/empty bytes + dangling topic.json reference + lying-read-back control (a fake API returning 200 with wrong bytes is refused, and invalid bytes never reach the network). **RUN1 EVIDENCE (committed under benchmark/receipts/2026-10-27-run1/)**: static corpus 8/8 PASS (0.2, delegations explicit), static bundles 8/8 PASS (facts REQUIRED+green), rendered 8/8 PASS through the real syllabai-v2 local runtime + deployed-hub spot, mutated-fact control DETECTED (honest `--receipt-out` receipt), dead-renderer control NOT_RUN/exit-2, aggregate receipt, asset-byte scan 0 errors; run0's uncommitted-receipt citation corrected in benchmark/README.md | C107 (static corpus green under 0.2), C108 (mutated-fact control), NEW corpus-gates CI steps (g9 tests + asset-byte scan)
| F106 | 2026-10-27 (benchmark-contract drift found by the F105 legs; benchmark_version 1 -> 2) | the frozen v1 `maths-02r-2019-06` case no longer described the serving bundles of record: v1 pinned crop_assets=10 / crop_required_stubs=1 / crop_inline_gaps=4, but the post-#191 maths-B run-012 figure wave (073639f) + its v2 serving sync moved the served slice to 11 crops / 0 stubs (new gap part 7(b), asset_7_7-b.png) — caught by the FIRST full bundles-leg run under the F105 law (the v1 run never re-ran the bundles leg after the maths waves, and CI does not run G9); the corpus side holds 9 crops + 2 stubs at 073639f, so corpus/bundle/served had drifted apart | re-derived `benchmark/cases.json` via the COMMITTED casegen (`official_examq_g9_casegen.py --bundles-dir <v2>/apps/hub/content` of record) and bumped `benchmark_version` 1 -> 2 in the casegen constant + the artifact: ONLY the maths case moved (crops 10->11, stubs 1->0, crop_inline_gaps gains offp_2019-06_02r_7-b / asset_7_7-b.png); all other 7 cases byte-identical (facts, solfacts, MCQ interaction specs, counts — zero drift, verified by full diff); source evidence: run-012 wave commit 073639f + the v2 run-012-spotcheck receipt (syllabai-v2 03d16e31) | bundles leg green against the v2 case; C107/C108 unaffected (cases[0] = physics-2p-2023-06 unchanged)
| F107 | 2026-10-27 (the 2023-06 4CH1-2CR image-answer repair + the 7(c)(ii) graded-value correction; verification wave post PR #192, operator instruction trace 1a17eb7f9a8d03a5) | THREE STACKED DEFECTS on one MS page, found by the post-merge full-canary re-run (C13/C71 red on main since Task 19 hygiene-v2 r0 — unnoticed because canaries run only in the local battery, not CI): (1) 7(c)(i): the printed MS answer cell is a HAND-ANNOTATED PHOTOGRAPH of the QP displayed formula with the ester functional group circled in pen (no extractable text; pdftotext empty; parsed/ms.md 'P3 (1 mark)') — the original converter read the marks-column digit as the answer (solution_md+MP='1', the marks-digit leak); hygiene-v2 r0 emptied solution_md per F97's honest-empty decision, but C99's promised fail-visible carry (G7 census + review queue) was never materialized, the review_queue shipped empty, and C13/C71 (pre-dating the C99 carve-out) stayed red; (2) 7(c)(ii): the authored-r0 enrichment said 'propanoic acid, CH₃CH₂COOH' with a straight-chain formula — chemically WRONG: the QP p23 displayed formula is methyl 2-methylpropanoate (branched CH₃–CH(CH₃)–C(=O)OCH₃) and the MS's own 7(c)(ii) image answer draws 2-methylpropanoic acid ((CH₃)₂CHCOOH, O–H displayed, consistent with the printed 'REJECT -OH not displayed' note) — a Mode B graded-semantic error SERVED to learners via the hub bundles; (3) the C99-vs-C13 canary-law contradiction (a documented honest-empty class that two other canaries punish) | REPAIRED per the F47 image-answer doctrine (the 2021-01 2CR 7(d) precedent): the eyeballed verbatim transcription of the printed drawing (2D letter arrangement + circle scope) materialized into the corpus 7(c)(i) solution_md + mark_points with edit_status=corrected + edits[] disclosure; F47 ledger entry (MS-LINK-OVERRIDES.json) carries the 300-dpi evidence chain; canary C109 pins the part (part_linked); C99's assertion carries the F107 supersession note (the empty state retires — checks stay strong, no carve-outs); the 7(c)(ii) enrichment corrected to 2-methylpropanoic acid with correction_of_record disclosed in SOLUTION-ENRICH.json (evidence: MS p13 image cell + QP p23 structure, eyeballed twice at 300 dpi); exporter disclosure 2026-10-27-wave28-f107-ms-image-answer.json (2 served deltas: 7-c-i markPoints, 7-c-ii solutionMd); served 7-c-i solutionMd unchanged (it comes from the authored ledger entry, which was already correct) | C109 (new, part_linked 2023-06/2CR/7(c)(i)), C99 assertion amended; C13/C71 return to green
- **F108 — the MS-grid parser tranche (the Finding-5 fix + the F88 caveat + the F90 converter pass, converter v0.28.0)**: three legs, one subsystem (the MS answer grid), landed together because they share the failure surface. **(0) The F90 MS-side-aware bare-number rule** — the `^\d{1,2}$` FURNITURE_LINE strip became GEOMETRY-AWARE in the MS stream: the printed header band's x-columns ('Answer … Marks') split each page into the Question region, the Answer/Notes cell region and the Marks column; a bare 1-2 digit line inside the cell region (left of `Marks_x - 12`, right of `Answer_x - 8`, not directly after a marker row) is MS ANSWER CONTENT and is preserved — the printed fraction denominators the strip had been silently eating for years (2019-06 2CR 6(c)(ii) the mean's ÷3, 2020-01 2CR 5(c)(i) the ÷7 and ÷2 mole divisors, 2020-01 2CR 7(a)(iv) the ÷46 Mr denominator, 2021-01 1C 11(b)(i) 'significant figures except 1') restore to the corpus; the 2020-11 1C 5(c) class (the marker row's marks digit pdftotext split onto its own line) strips via the marker-adjacency guard. Census: marks digits sit 8-12 columns left of the header x; the corpus diff arbitrated every kept digit (content restorations kept, leaks stripped). **(1) The F88-queued converter-side MS-grid furniture strip** (the caveat 'the MS-table parser may anchor on header lines' closed): the exporter's F-W15-2 strip semantics ported byte-verbatim to the source (trailing furniture lines ≤4 from the end + the F88 mid-text unambiguous classes: bare Total-family rows and header rows ≥2 furniture tokens), applied to solution_md and mark_point texts AFTER linkage/keying/M-splitting — never on the raw grid lines; a strip that would empty a text is refused (fail-closed). A full re-run now reproduces the serve-clean corpus of record instead of re-introducing grid furniture for the exporter to remove again (the Finding-8c reproducibility class closes for this family). **(2) The Finding-5 MS answer-grid (box) parser** — the two match-description parts whose printed grids linearized into scrambled text (2021-06 1C 1(a), 2023-06 1CR 4(a)) reconstruct from the pdftotext -layout x-geometry: the 'Information <right header>' line fixes the right column; two-column lines start rows, left-only lines append descriptions, right-only lines append answers (the 2023-06 grid interleaves 'carbon'/'monoxide' wraps), blank lines close rows (preserved collapsed in the MS stream — clean_lines kept none before); fail-closed unless ≥2 rows with both cells reconstruct. Verbatim tokens, rows reassembled — Mode A + G2-D disclosure (edit_status corrected, edits[] evidence LEDGER F108). Both parts serve readable two-column tables (C110/C111 pin them). **Enabling change**: the chemistry lane cfg now passes `keep_bare_numerals=True` (col-0 numeral census: 1 corpus-wide — F75 near-inert) so the MS stream carries blanks + the geometry rule. **Regression repair found en route (the F66 class again)**: the Task-21 merge had clobbered the Task-19-r2 converter hunks — F92 tick sub, F93 third footer word order and the F97 `_mp_only_fragments` helper (+ both call sites) were absent from the v0.25.0 blob; the law-5 baseline dry-run caught it (2023-06 2CR 7(c)(i) served the fabricated marks digit '1' where C97's refusal state requires empty); restored via three-way merge (v0.22.0 base) before the tranche legs. Canaries C109 (no_grid_furniture_lines — the F88 mid-text universe at source), C110/C111 (grid reconstruction pins, new part_solution_md_contains arm) — arms shipped in the same commit (F104 rule 1). Known-divergent classes NOT touched (disclosed, the reconciliation's remaining halves): MCQ positional keys (33 parts, Finding 8a), exponent restore (8 parts, Finding 8b), the Task-20 drawing-strip surgical patches (14 problem_md regions). Battery receipts: local 54/54 exit 0, census census-patched4.json (9/54 slices byte-equal modulo generated_utc; the remainder = the disclosed known classes + the F90 restorations).

| F109 | 2026-10-28 (the F107 v2-hub-sync verification wave + the C57 clobber repair; operator order "execute the v2 hub sync wave (ships the corrected 7-c-ii answer + 7-c-i mark points)") | TWO PARTS. (1) THE SYNC QUESTION: whether the F107 corrected 7-c-ii solutionMd + 7-c-i markPoints still lacked their v2 serving sync (PR #195's follow-up note said they "reach learners only after the v2 hub sync"). (2) A PRE-EXISTING C57 RED found by the wave's full local battery: MS-LINK-OVERRIDES.json entries 2023-06:2CR/7(c)(i) and 2025-06:2CR/7(c)(ii) are applied in the corpus (answer_key_source markers + linked + adjudicated solution_md all verified) but "missing from validation report" — red on main since #197 (68eaf75e), unnoticed because canaries run only in the local battery, not CI (the F104 lesson recurring) | (1) VERIFIED, NO-OP OF RECORD: the sync already happened — v2 PR #415 (merged ecca3c05, built at resources main@68eaf75e) rode both F107 part ids inside the F108 tranche's disclosed 14-part census (2026-10-28-f108-ms-grid-parser-tranche.json lists official-4ch1-2cr-2023-06: [7-c-i, 7-c-ii]), and its diff carries exactly the two F107 hunks (7-c-i MP1: leaked "1" -> the verbatim hand-annotation transcription; 7-c-ii solutionMd: propanoic acid -> 2-methylpropanoic acid, (CH3)2CHCOOH). Fresh evidence at resources main 0c0f0e08 vs v2 main 10011f1e: exporter G-E1 byte-level no-op (0 deltas; the 14-part census fully consumed), G-E1b 54/54 identity byte-equal, G-E4 questions.json byte-identical passthrough (2,605,409 B, sha256 671e3f7f... both sides), staged official-papers.json sha256 d8aa103e... == served; verifier green incl. "census matches the disclosure of record exactly (0 parts)"; self-test 4/4 seeds refused; direct served-state assertions on v2 main both parts green. r2-consumed census of record filed: scripts/exporter-disclosures/2026-10-28-f108-ms-grid-parser-tranche.r2-consumed.json (empty census; holds the CI $LATEST slot in no-op mode). (2) C57 REPAIRED: #197's full-run regeneration of the two validation reports clobbered the ms_link_overrides_applied listings #195 had materialized (["2023-06:2CR/7(c)(i)"] and ["2025-06:2CR/7(c)(ii)"] -> [], the 75997971..68eaf75e diffs show it verbatim) — the F66-class clobber recurring on a generated artifact. Surgical restore of both listings verbatim to the #195 committed values (exactly-once asserted; zero other bytes touched); C57 green again — local battery 107/110 | C57 restored to green; FLAGGED (attributed, not repaired here — the F108 follow-through decision): C110/C111/C112 shipped RED-ON-ARRIVAL at #197's own merge — (a) C111/C112: the leg-2 match-grid reconstructions (2021-06 1C 1(a), 2023-06 1CR 4(a)) exist in the converter (the Finding-5 box parser) but were never applied to the corpus (the disclosed census has no 1-a/4-a entries; #415's diff confirms none landed) while #197's message claims "Finding 5 closes"; (b) C110: the 2 survivors ('=44.55/44.6 for 2 marks' 2023-11 1C 10(c)(i); 'for 2 marks' 2025-06 2C 5(d)(i)) are the F88-kept wrap-ambiguous class over-matched by the new matcher or genuine residue — needs eyeball adjudication. Also noted: the v2 chemistry manifest importSource.ref still names main@118ee4cf (the Task-20 cut; #415 staged no manifest) — provenance stamp lag for the next manifest-staging wave, not fabricated by a no-op wave |

| F110 | 2026-10-28 (the F108 follow-through wave, converter v0.29.1; operator order "F108 follow-through wave") | THREE DEFECT CLASSES on the F108 tranche's own follow-through, all found/executed in one wave: (1) C111/C112 shipped red-on-arrival at #197 — the leg-2 match-grid reconstructions existed in the converter but were never applied to the corpus (F109's flagged decision); (2) C110 over-matched the F88 keep-class (2 survivors: '=44.55/44.6 for 2 marks' 2023-11 1C 10(c)(i), 'for 2 marks' 2025-06 2C 5(d)(i)) — flagged for eyeball adjudication; (3) REGENERATION HAZARDS surfaced the moment leg 2 was actually applied: (a) the F86-documented DORMANT `\b\b` concatenation quirk in `_MS_ROW_REBUTTAL_RE` (final '(is|are) … incorrect' branch unreachable since the v0.17.4 inline text was hoisted byte-exact) bites on current staging — every fresh re-emission of 2021-06 1C de-keys 5(b)(i)/6(b)(ii) (rebuttal rows lacking an 'is not' lexeme count as answer rows → 2–4 distinct candidates → the single-candidate law refuses → G3 FAIL) while the served corpus keys 'A'/'D' from the pre-quirk staging era (the F86 staging-boundary class, its queued repair = physics LANE-STATUS open wave #5); (b) the 0.23.0 wave stripped the propene equation's text-layer remains (atom labels/bonds of the drawn structural formula) from 21 problem_mds DATA-ONLY — regeneration re-introduces them into 2021-06 1C 5(c)(i) and 2023-06 1CR 10(c)(i) (the Finding-8c reproducibility-debt class) | (1) LEG 2 APPLIED: both slices regenerated with the F108 box parser — 2021-06 1C 1(a) and 2023-06 1CR 4(a) now serve the reconstructed two-column tables, verbatim tokens, rows reassembled, `edits[]` structural-repair disclosure per part (G2-D 1 disclosed); eyeball evidence of record: MS PDFs fetched from the archive sha256 == corpus source pins, 200 dpi page renders confirming every row (1(a) 5 rows with copper legitimately twice — good conductor AND basic oxide; 4(a) reassembles the interleaved carbon/monoxide wraps exactly); the two-column-model limitation disclosed: 1(a)'s right header serves 'Substance formulae' (the Notes cell's wrapped 'formulae' interleaved by pdftotext -layout; the print says 'Substance'; the C111 pin of record pins the parser's output). (2) THE F86-QUEUED LEXEME FIX EXECUTES: the missing `\|` restored in `_MS_ROW_REBUTTAL_RE` (comment block rewritten; the corpus-wide re-receipt stays open — 52 untouched slices keep of-record bytes, the battery guards them). (3) C110 NO-DIGIT CARVE-OUT in lockstep (converter mid-text rule + census): a line carrying digits is never a header row (printed bands have none); both survivors eyeballed on the sha-verified MS pages as wrapped second lines of real 'ALLOW … for N marks' guidance — kept verbatim, regeneration-stable. (4) F98 STRIP REGISTRATIONS: the six fragment lines (3 per QP layer) registered in `official_examq_text_repairs.json` — per-line, sha1-12-guarded, repaired=null structural absorption, evidence STEM-RESTORE 2021-06/4CH1-1C:Q5 + 2023-06/4CH1-1CR:Q10 Task-20 verdicts + fresh 150 dpi renders; ordinal law pinned: `str.splitlines()` of the staged layer (\f page separators count; grep/sed line numbers are NOT the key space). Battery 110/110; G0–G7 + NC 3/3 on both slices; assets byte-identical (755→644 mode noise restored); 2021-06 1C review queue +1 honest F95 item (10(c)(i) mark-point answer gap) | C110/C111/C112 green; F86 queue partially executed (lexeme fix; re-receipt open); exporter disclosure + v2 sync ship in the same wave |
| F111 | 2026-10-28 (the F86 corpus-wide re-receipt, converter v0.29.2; operator order "F86 corpus-wide re-receipt" — closes the item F110 left open: "the corpus-wide re-receipt stays open — 52 untouched slices keep of-record bytes, the battery guards them") | the queued corpus-wide re-emission receipt: all 54 chemistry slices re-emitted fresh from the staging of record (upload/ pdftotext -layout layers; G0 sha-verifies the PDFs against the manifest pins in every slice run; 54/54 exit 0, verified at v0.29.1 AND again at v0.29.2), diffed against the corpus of record under the stated normalization law (generated_utc + the version strings in generator/edits[].tool are the only exempt bytes; questions.md byte-raw; assets sha256; validation-report semantic), every delta classified; the census caught a REAL cross-wave defect no gate could see: the F108 leg-0 bare-numeral keep resurrected the marks digits / Total-footer fragments as the ONLY linkage content of the two printed-image answer cells (2023-06 2CR 7(c)(i) fresh-served the fabricated '1', 2025-06 2CR 7(c)(ii) '1'+'15'), defeating the `not lines` MS-LINK-OVERRIDES precondition — the F47/F107 transcriptions never fired and answer_key_source was lost; invisible to C97/C109 (both assert the linkage state, which stayed 'linked' either way) and to C110/C111/C112 — only a full-corpus re-emission could see it | FIXED in this wave (v0.29.2): an all-marks-fragments linkage block (every line a bare 1-2 digit fragment, optionally behind an abbreviated 'Total … =' prefix) no longer defeats the override precondition (_MS_MARKS_FRAGMENT_RE + _all_marks_fragments; the ledger is the human adjudication of record for its 7 parts; blast radius = the 7 entries only — legitimate F90 restorations are not ledger parts). Receipt: 22/54 slices byte-clean after normalization; assets 407/407 byte-identical corpus-wide (0 added/removed); questions.md 0 topic-independent deltas; every gate PASS both sides in all 54 slices; ZERO unexplained deltas. THE F86 TRIO CLOSED: C61 (2019-06 1CR 5(a)(ii) keyed B) + C56's 2019-06 2C 7(a) + 2021-01 2C 3(a)(i) all REPRODUCE from the current staging — C61/C56 PASS on the fresh tree (F86's 1-of-91 battery exception retired). The classified delta universe (32 slices, of-record bytes UNTOUCHED per the F110 standing decision): (1) drawing-strip remains, 19 problem_md parts (Task-20/propene data-only strips; the two text_repairs-registered slices now REPRODUCE — the F98 mechanism confirmed); (2) exponent-restore, 23 parts / 51 field deltas (Finding 8b; the fresh tree fails exactly ONE canary, C95 — the designed guard, battery 109/110); (3) F90 restoration not yet landed: 2022-06 2C 6(a) fresh-serves the printed stacked-fraction denominator '80' the of-record lacks (eyeballed at 150 dpi, MS p11 — fresh is MORE correct; landing = a corpus sync wave, not this receipt); (4) furniture residue: 2020-11 1C 3(c)(ii) keeps a lone 'marks' token (the F88 <2-token fail-closed keep vs the exporter's serve-time strip — the reconciliation's remaining half); (5) 7(c)(i)'s longer curated F107 transcription + (6) the F97/F92 surgical-repair metadata (edit_status/edits[] on 3 parts — the repairs' learner-facing bytes reproduce); (7) F94 shared-asset curation (2020-11 2CR 1(b) ref, 2021-11 1C 1(a)(i)-(iii) mentions, 2020-01 2C 6(d)(ii) text_coverage 0.3→0.305, wave20 stub +1 on 2019-06 1CR). Review-queue drift: 3 new honest F95 items on the fresh reports (2019-06 2C 2(a)+6(d)(ii), 2025-11 1C 5(c)) | C110/C111/C112/C61/C56/C97/C109 all green on of-record AND fresh (fresh = 109/110, the 1 being C95's designed refusal); g9-static PASS both trees; receipt of record AUDIT-2026-10-28-f86-corpus-re-receipt.{md,json} (schema syllabai.official-examq.reemission-rereceipt/0.1); LANE-STATUS item 2 (chemistry re-staging) closed for the current staging of record |
| F112 | 2026-10-28 (the F90 80-denominator restoration, 2022-06 2C 6(a), landed via an exporter-disclosure sync; operator order "land the F90 80-denominator restoration (2022-06 2C 6(a)) via an exporter-disclosure sync") | the last unlanded F90 instance (F111 delta-class item 3): the printed M1 is a stacked fraction (20 × 10⁶ over 80); pdftotext drops the denominator '80' to its own line (staging layer official-2022-06-2C-ms.txt L430-431) and the of-record slice predates the F90/F108 leg-0 keep-law, so its M1 serves '20 × 10⁶ OR 2.5 × 10⁵ (mol)' with the denominator gone — 20×10⁶ ÷ 80 = 2.5×10⁵ is the load-bearing arithmetic of the M1 step (eyeball of record re-taken this wave: MS p11 rendered 150 dpi and READ) | SURGICAL corpus sync (2 files + disclosure, exactly-once asserted with a parsed-level deep-diff guard: exactly the 5 disclosed keys of 6(a) change): topic.json solution_md inserts the '\n80' line after the M1 line (len 379->382 = the F111 census) and mark_points[0].text_md appends '\n80' — byte-exactly the converter of record's (v0.29.2) fresh-emission position, proven by re-emission: post-landing the 6(a) fresh delta reduces to the disclosed exponent-restore class only; the curated Unicode superscripts are preserved (the Finding-8b class is NOT copied — C95 guards it); edit_status extracted->corrected + edits[] (2 denominator-restoration entries) + value_trace.text stamp (the F97/run-017 house form); questions.md blockquote mirror gains '> 80' (mark-point bullets render line 1 only — unchanged); validation-report.json NOT regenerated (the C57/F66 clobber lesson; the F97 slice is the of-record precedent). EXPORTER-DISCLOSURE SYNC: disclosure of record scripts/exporter-disclosures/2026-10-28-f90-denominator-restoration.json (changed: official-4ch1-2c-2022-06 [offp_2022-06_2c_6-a]); exporter G-E1 = 1 delta matching the census exactly, G-E1b 54/54 identity byte-equal, G-E4 questions.json byte-identical passthrough (2,605,409 B, 28 SME sets untouched); verifier: G-E1 census matches the disclosure exactly (1 part, the markPoints field — the hub's enriched solutionMd surface already carried '(20 × 10⁶) ÷ 80' from its authoring, independent corroboration) + self-test 4/4 seeds refused; v2 companion PR ships the staged official-papers.json (parsed-level deep-diff vs served: exactly one leaf, $[23].questions[5].parts[0].markPoints[0].textMd += '\n80'); battery on the edited tree: canaries 110/110 + g9-static PASS | the F90 class closes corpus-wide (all 4 known instances + the F108 leg-0 denominators now serve); exporter disclosure + v2 sync ship in the same wave (the F110 convention); r2-consumed twin files after the v2 merge per the F109 rhythm |

| F113 | 2026-10-28 (the F95/F97 MS-side crop capability wave, converter v0.30.0; operator order "the F95/F97 MS-side crop capability wave") | the F95 ledger's filed open wave verbatim: "fix needs MS-side crop support (converter renders QP-side only today)" — the MS-answer-is-a-drawing class (printed MS answer cells that are figures/tables/hand-drawn photos: the F95 census's true subclass) had NO serve path, and the converter's crop machinery was QP-side only (F45 renders `pdf` = the QP fitz doc; stubs carry `source: "qp.pdf"`); F97's leftover (2021-01 2CR 6(c)(i) `/1000`) named the same wave and had already closed via the F108 leg-0 denominator keep | the CAPABILITY + the application in one wave: (0) `MS-ANSWER-FIGURES.json` — the eyeball ledger of record, one flat verdict per part keyed `<series>/4CH1-<paper>:<part_number>` (id, MS page, mention, note) — emits crop-required stubs (`source: "ms.pdf"`, `ms_answer_figure: true`) consumed by the existing CROP-REVIEW verdict pass; (1) the F45 manual_crop + F99 recrop branches render ms.pdf-sourced assets FROM the MS fitz doc (opened lazily; MS-page validation so the QP/MS page spaces can never be confused; render classification reads the MS page's own image index); (2) fail-closed guards: malformed entries abort, id collisions abort, and ledger keys owned by the running slice that no part consumed abort (slice-scoped — the ledger is corpus-wide); (3) the exporter (same wave, the F110 convention) serves the printed MS answer IN solutionMd — `![… official mark scheme answer figure (ms.pdf p.N)]` after the authored walkthrough — and stamps `source: "ms"` on the assets[] entry; (4) the application: 7 parts across 6 slices, each eyeballed twice (full-page render + proof clip) with geometry-derived rects (rotation_matrix mapping on the two rotated 2019-06 landscape pages; the 2(a) halogen table is an embedded raster — the reason its words never extracted), CROP-REVIEW verdicts with evidence notes, surgical corpus edits (of-record bytes + 7 assets only, the F110 standing decision), disclosure 2026-10-28-f113-ms-answer-figures.json | proof: 6/6 slices exit 0, 8/8 gates PASS each; fresh emissions == surgical edits on every target part (parsed-level) + PNG byte-identity; residual slice deltas = F111 classes only (2022-01 7(e) drawing-strip remains; 2024-11 1(c) exponent-restore; 2023-06 7(c)(i) F107 curated state); round-trip fidelity on all 6 of-record files; canaries 117/117 — C113-C119 pin the 7 parts (asset_state, checker arm existed — no F104 vacuous-red class); the F95 predicate UNCHANGED, its 19-hit census subclassified 7 served + 12 MP-copy-with-trailing-guidance (solutions already serve; disclosed) | C113–C119 (new, part asset_state × 7); C22 ledger↔corpus both directions green; F95 open wave CLOSED; F97 leftover CLOSED (via F108 leg-0, recorded) |
| F114 | 2026-10-29 (the run-017 tranche-3 corpus reconcile + questions.md regen — T-OEQ-MATHSB-SERVE-1 corpusSyncQueued discharge; operator order "Corpus topic.json sync + questions.md regen (3 papers → plane 44f4180e)") | the tranche-3 receipt's queued corpus debt: the run-017 symbol restorations lived only on the serving plane (official-papers.json sha16 44f4180e0d68c8a8, CI 2/2, LIVE BYTE-MATCH of record) while the corpus of record still carried the symbol-loss-era extraction on all 19 restored fields — 26 drifting shared fields across the 10 receipt pids (2025-06 4MB1-01 q6/8(b)/11/12/23(a); 2026-06 4MB1-01R q18/19/25/27(a)/27(b)) plus 5 carried problemMd rebuilds (PR #429 reconciled tranche-2, kept wholesale by the three-way adjudication: 01R q18/19/25/27(a) stems + 2025-06 q12 stem incl its verbatim stem-duplication artifact) and the v0.20.0 re-extraction flattening of 2025-06 q23(a) solution block; separately the r0 wave (2026-06 4MB1-01 q1/13/21/23/26) had synced topic.json but never regenerated questions.md — the ONLY stale render corpus-wide (144-byte delta vs write_questions_md of record) | the next converter run would re-emit the symbol-loss text for the 19 fields and keep the stale render — the restorations would be silently lost at re-baseline | SURGICAL reconcile-to-plane sync (the F112 exporter-disclosure-sync shape, direction reversed: corpus := plane of record, so the next exporter run is a byte-NO-OP vs the served plane — exporter delta expected ZERO post-sync): 26 field-writes in 2 topic.json (10 solution_md + 10 mark_points + 6 problem_md), every tranche-3-manifest-backed value cross-verified byte-exact against t3_manifest_a/b after-texts of record AND the plane before any write; per-part disclosure in the F97 house form (edit_status extracted→corrected, edits[] per field kind=symbol-restoration with per-part page evidence_refs, value_trace.text house stamp); q27(b) problemMd carried VERBATIM with the DISCLOSED #429 bare-caret residual (the receipt's queued 1-field micro-fix lead — NO-GUESS law held, no QP stem read in the sync session); q12 problemMd stem duplication carried VERBATIM and filed as an owning-lane lead; questions.md regenerated via write_questions_md for the 3 ordered papers (2026-06 4MB1-01 = the r0 render debt discharged; post-write render==committed proven on all 3); validation-report.json NOT regenerated (the C57/F66 clobber lesson); exactly-once parsed deep-diff guard (changed file set == exactly 2 topic.json + 3 questions.md; 0 residual plane drift on all 10 pids across all 8 shared fields; PUA/FFFD 0; mark_points sums == part marks; scrub-assert clean); exporter disclosure of record scripts/exporter-disclosures/2026-10-29-run017-t3-corpus-reconcile.json (5+5 pids, 2 sets; 2026-06 4MB1-01 exporter-neutral — questions.md is not exporter surface) | C120-C146 (27 part_field_sha byte pins: every synced field pinned to its reconciled sha256 — re-extraction symbol-loss regression trips fail-closed); battery: see the sync receipt (sparse-sandbox-adjusted per-leg disclosure) |
| F115 | 2026-10-29 (the F88 reconciliation's remaining half, converter v0.30.1; operator order "F88 reconciliation's remaining half" — closes the F111 delta-class item: "furniture residue: 2020-11 1C 3(c)(ii) keeps a lone 'marks' token (the F88 <2-token fail-closed keep vs the exporter's serve-time strip — the reconciliation's remaining half)") | the F111 census's ONE fresh-vs-record furniture disagreement, root-caused and closed at source. The residue: the of-record solution_md of 2020-11 1C 3(c)(ii) is serve-clean, but every fresh emission re-inserted a lone `marks` line MID-TEXT (between `electrons` and `- -`). Root cause of record: the printed page footer at the staging layer is `Total for Q3 = 8 marks` (official-2020-11-1C-ms.txt L229, one of exactly 4 abbreviated-footer-with-marks lines corpus-wide, all in this one file); the F87 abbreviated-footer sub (v0.21.1) matched only `Total for Q3 = 8` and left the ` marks` tail — the sibling F93 sub and the exporter's spelled-form trailing law both already consume their marks suffixes. The tail rode into the assembled entry text; the Q1/Q2/Q10 siblings' tails landed at text end (the trailing pop ate them — the same path the exporter's serve-time F-W15-2 strip had taken at the original authoring), while 3(c)(ii)'s landed mid-text, where the F88 <2-furniture-token keep law (the wrap-ambiguity doctrine) correctly refused it — the two strip laws disagreed on exactly one line corpus-wide | FIX (two lines, one law, v0.30.1): (1) the F87 sub completes its footer match with the printed tail — `(?:\s+marks)?` — the footer line is page furniture VERBATIM and the completion is internal-consistency with F93; (2) `MS_TOTAL_LINE_RE`'s abbreviated alternative recognizes the marks suffix too (consistency leg; with (1) such lines never reach the strip — A/B-proven zero live firing). The F88 wrap-ambiguous keep class is UNTOUCHED: the 12 standing lone-`marks` keeps (2019-06 1C 9(a) + 12(a) x2, 2019-06 1CR 9(c) x2, 2021-11 2C 2(c)(ii), 2023-11 2C 7(d)(i), 2024-11 1C 11(a)(iv) x2, 2025-06 2C 5(d)(i), 2026-06 1CR 6(a)(iii) x2 — corpus+mirror renderings) are wrapped GUIDANCE fragments (content continues after every one: 'Alternative method', 'and either of the following points', 'ALLOW M1×2.5', 'sign required to score', 'M2 strong (ionic) bonds…', 'M1 (28 ÷ 80) × 100') and stay kept by law; C110's carve-out unchanged. PROOF (AUDIT-2026-10-29-f88-furniture-reconciliation.{md,json}): full-corpus A/B, all 54 slices emitted at v0.30.0 AND v0.30.1 from the staging of record (54/54 exit 0 both sides), diffed under the F111 normalization law — 578 files compared, 576 identical, and the ONLY content delta is the reconciliation target in its two of-record renderings (topic.json 3(c)(ii) solution_md minus the lone `marks` line; the questions.md blockquote mirror minus `> marks`); post-fix the F111 class-4 census entry VANISHES (fresh 3(c)(ii) == of-record bytes; the slice's only fresh-vs-HEAD deltas are the spec_point_codes/tagging llm-spec workbench artifact — converter-deterministic pending-llm, absent from the A/B workbench's replay-less pipeline). Corpus of record NOT modified (the F110 standing decision); serve plane unchanged (no exporter disclosure, no v2 companion — the F111 precedent for zero-corpus-byte waves) | canaries 117/117 on the of-record tree; fresh tree 114/117 (C95's designed Finding-8b refusal + C32/C33 spec-tag terminal asserts — the curation-replay artifact, converter-version-independent per the A/B); exporter G-E1 byte-level no-op vs the v2 bundle of record + G-E1b 54/54 + G-E4 passthrough byte-identical (2,605,409 B) + verifier census-exact (0 parts) + self-test 4/4 seeds refused; NEW zero-network unit battery scripts/official_examq_strip_law_tests.py (29 checks: the leak closed at source on all 4 staging footer lines, the 12 keeps preserved by name, the MS_TOTAL_LINE_RE consistency leg, the trailing pop, the fail-closed refusal) — CI step in scripts-tests.yml; the F88 reconciliation is CLOSED corpus-wide (the first half = the hygiene-v2 serve-clean reclamation; this wave = the remaining half); CI-ENABLING REPAIR attributed en route (lane-aware LATEST picker): the run017 maths-b corpus-sync wave (main F114, landed while this wave was in flight) filed scripts/exporter-disclosures/2026-10-29-run017-t3-corpus-reconcile.json (10 maths-b parts) which became the $LATEST the chemistry official-export-gates job consumed — CI refusal 'harness delta census (0 parts) != disclosure of record (10 parts)' — a LATENT red since the first non-chemistry disclosure entered the shared directory (masked while later chemistry files sorted after it; surfaced by this PR because the landing waves' own CI runs were cancelled before a verdict); repair is PICKER-SIDE ONLY: both the exporter and verifier steps now select the newest disclosure whose census sets are wholly chemistry-plane (official-4ch1-* keys, or an empty r2-consumed census) — the exporter's strict-equality G-E1 law is UNCHANGED, the run017 artifact is UNTOUCHED, the maths lane's own exporter coverage stays that lane's business |
| F116 | 2026-10-29 (the remaining F111 census classes, converter v0.31.0; operator order "the remaining F111 census classes (7(c)(i) curated form, F97/F92 metadata, F94 curation, drawing-strip/exponent guards)") | the F111 census's four remaining named classes: (5) 2023-06 2CR 7(c)(i) — the of-record F107 2D transcription (389 B) collapsed to 135 B on every fresh emission because the F47 application fed ms_lines through the prose whitespace law; (6) the F97/F92/F112 surgical edits[]/edit_status records on 2021-11 2C 1(d), 2025-06 2C 5(c)(i), 2022-06 2C 6(a) — the learner-facing bytes reproduce natively, the metadata described repairs the current pipeline no longer performs; (7) the F94 shared-asset curation — fresh emissions LOST the sibling shared refs (2021-11 1C 1(a)(ii)/(iii), 2020-11 2CR 1(b): the figure dropped from the siblings' learner surface + the questions.md shared-with captions), never carried the curated 1(a)(i) mention, and compute text_coverage 0.305 where the corpus of record holds 0.3; plus the unguarded classes (1) drawing-strip remains (19 problem_md parts) and (2) exponent-restore (23 parts / 51 fields) | CLOSED 5/6/7 at source, GUARDED 1/2: (5) MS-LINK-OVERRIDES 7(c)(i) gains transcription_of_record (ledger == corpus == fresh, byte-for-byte) and the F47 application emits it VERBATIM (whitespace-immune, exactly-one-mark-point fail-closed) with a native edits[] replay entry + value_trace.solution provenance stamp; corpus edits[] re-pointed to the native form (the g9_f107_repair.py record retires to the F107 row; learner bytes unchanged); (6) stale metadata dropped per the F114 doctrine (corpus := converter of record; history in the ledger rows); (7) STEM-RESTORE stemFigure entries gain share_with (the exact of-record sibling asset dicts) replayed by the wave-20 pass fail-closed (owner resolved, ref_part resolution, collisions, slice-scoped consumption — the F113 law; idempotent) + the 2-field corpus sync (the curated 1(a)(i) mention incl. its questions.md caption — the ONE served delta, disclosure 2026-10-29-f116-f111-remaining-classes.json; 6(d)(ii) text_coverage := 0.305) + the wave20 2019-06 1CR item classified as report-prose (reports frozen, C57/F66); (1)+(2) 70 part_field_sha guard pins C147–C216 (19 strip problem_md incl. the 2020-01 2C 6(d)(ii) polyester-equation strip + 51 exponent fields over the 23 parts) — any re-extraction or re-baseline that loses the curation of record trips fail-closed. Proof (AUDIT-2026-10-29-f116-f111-remaining-classes.{md,json}): all 54 slices re-emitted at v0.31.0 (54/54 exit 0), census under the F111 normalization law — classes 5/6/7 fields 13 -> 0, the remaining delta universe 70 fields <-> 70 pins set-equal both ways, ZERO unexplained deltas; battery columns: of-record 214/214, fresh 143/214 (the 71 = C95 + the 70 new guards, each a designed fail-visible refusal); exporter G-E1 1 delta == disclosure, G-E1b 54/54, G-E4 byte-identical (2,605,409 B), verifier census-exact + self-test 4/4; zero-network unit battery scripts/official_examq_f116_tests.py (CI step added); corpus sync exactly-once guarded (7 files, key-universe per file, PUA/FFFD 0, mark-point sums exact, reports untouched, assets 414/414 byte-identical) | canaries 214/214 on the of-record tree; census classes 5/6/7 VANISH; the F111 delta universe fully accounted for (closed, synced, or guarded) |
| F117 | 2026-10-29 (the exponent-restore gate fix, converter v0.32.0; operator order "exponent restore and MCQ positional keys" — the two smallest F111/Task-23 reconciliation classes) | the F111 class-2 exponent-restore universe (23 parts / 51 fields, guarded C147–C216 at F116, fresh tree failing C95 + the 51 pins on every census since F86) root-caused at last: NOT a validity-rule refusal (the F116 audit's "a Finding-8b exponent law beyond restore_flat_exponents' validity rule — eyeball-gated, neither prescribed" framing was wrong about the mechanism) but a CASE-SENSITIVITY REGRESSION — clean_lines' F89 gate tested `ACTIVE_SPEC_CODE == "4ch1"` (lowercase) while main() sets `ACTIVE_SPEC_CODE = cfg["spec_code"]` == "4CH1", so the restore law was DEAD CODE in every real conversion since the spec_code value became uppercase; every fresh emission re-flattened the of-record's restored superscripts. Diagnosis chain of record: instrumented run captured ACTIVE_SPEC_CODE == '4CH1' inside main() (clean_lines called exactly twice, both under the uppercase value); the same function on the byte-identical input restored correctly in a REPL (2021-01 1C MS L729 `8.46 × 10-3` → `8.46 × 10⁻³`); blast-radius census proved ZERO-MINT (of-record carries 414 sup chars across 16 series / 54 slices and ZERO flat law-fireable instances, so a live law can only reproduce the of-record). Finding 8a (MCQ positional keys, 33 parts at the deep-audit era) CLOSED BY EVIDENCE, no fix needed: the intervening keying laws (F12/F14/F36/F37 lineage) dissolved the class — the F86 census carries zero choices[] deltas corpus-wide, re-confirmed at v0.31.0 and in this wave's 19-slice fresh census | FIX (one line + its comment, v0.32.0): the gate goes case-robust — `(ACTIVE_SPEC_CODE or "").lower() == "4ch1"` — lane semantics unchanged (physics C74 pin of record stays flat by the "4PH1" gates, maths-B by "4MB1"); PLUS the one re-point the live law exposed: 2024-06 1CR 11(d) solution_md + mark_points := the converter-of-record emission (restored superscripts + the F108-leg0 keep of the printed Notes tail "ALLOW any number of significant figures from 2" — the of-record had truncated the printed note; eyes-on-verified on the 150 dpi MS p13 render; the F112 pattern, disclosure scripts/exporter-disclosures/2026-10-29-f117-exponent-restore-gate.json, 1 part) with C205/C207 re-baselined to the new of-record. Proof: 19/19 exponent-affected slices re-emitted fresh at v0.32.0 from the sha-verified staging of record (G0 pins byte-matched, all gates PASS, G6 PASS); field census — the 51 exponent fields VANISH (49 at source + 2 via the re-point), residual = the F111 class-1 strip parts only (11 in-slice, all class-1-registered) + one local source_page artifact classified staging-drift (eyes-on: 2024-06 1C 3(b) prints on p6 = the of-record anchor; the local poppler layer's line layout differs from the staging of record); canaries 214/214 on the wave tree; zero-network unit battery scripts/official_examq_f117_tests.py (gate casings, 51 live pins, the 11(d) of record, the zero-mint census — CI step added; F116's version assert promoted to a floor) | canaries 214/214; unit battery all-PASS; Finding 8b CLOSED at source (class 2 exits the F111 universe — remaining reproducibility debt = class-1 strip remains only, guarded); exporter disclosure + v2 companion sync ship per the F110 convention (1 changed part) |

| F118 | 2026-10-30 (the F95 ALLOW-lead guard, converter v0.33.0; operator order "merge #220, and continue processing the remaining waves of F88/F111") | the F88/F111 families' LAST OPEN ITEM, filed in the F111 row as review-queue drift item 3-of-3: "the fresh reports raise 3 new honest F95 mark-point-gap items (2019-06 2C 2(a)+6(d)(ii), 2025-11 1C 5(c))" — F113 closed the first two by serving the printed drawing answers; 2025-11 1C 5(c) was never adjudicated | THE ADJUDICATION: FALSE POSITIVE of the F95 fragment law, closed at source. The printed MS answer cell of 2025-11 1C 5(c) legitimately begins "Allow any two from:" and the part's single 2-mark MP1 is the full six-M-row transcription (M1 concentration of copper(II) sulfate … M6 Same (polystyrene) cup) with the two-column Notes weave; the case-insensitive `^ALLOW\b` fragment arm (re.I\|re.S — designed for margin-note fragments like 'ALLOW ORA') swallowed the whole answer text, so the G7 mp_answer_gap census filed a junk review item on every fresh emission (the of-record report shows review_n 0, the fresh report 1 — reporter-side drift only; the fresh topic.json bytes are identical to the of-record per the F86 census's own "topic.json: same" line for the slice). Eyeball of record (the F113 method): the MS PDF sha256-verified against the manifest pin (c8962567547f6f72b0d1edff2e0f56084b0e6ec44f5390497f58e22239c2e0da, 386895 B), the full MS p8 rendered at 150 dpi and read, then the 5(c) proof clip read against it — the band is pure text, the page carries ZERO images (the F86 audit's blanket "printed-drawing answers" phrase was right for the two F113 parts and wrong for this one); the of-record serving is already complete (solution_md == the MP copy) — ZERO corpus bytes move (no exporter disclosure, no v2 companion, the F110 convention) | FIX (the ALLOW arm split out of the shared fragment regex, v0.33.0): the arm refuses to fire when the text carries the printed M-marker ROW structure (`\nM<digit>` at a line start — the answer cell's own content skeleton per the F90/F108 MS-grid laws; a margin note carries inline M-references at most: 'ALLOW M1×2.5', 'If M1 and M2 not fully', 'dep on M1') | PROOF (AUDIT-2026-10-30-f118-f95-allow-lead-guard.{md,json}): corpus-wide A/B with both predicates over all 54 chemistry slices in one process — before 19 hits, after 18, the sole exit is 2025-11/4CH1-1C:5(c), zero enters; every standing classification keeps its flag (the 6 F113-served drawing answers still flagged — 2026-06 2C 5(a) exited at its own F113 serving; the disclosed class-4 `scores`-arm residual unchanged incl. its M-row members 8(a)/6(a)/7(b)(i)/8(b)(i); the F97 founding shapes; the bare-marks-digit leak; the '25' re-emission law; the F108 answer-grid exemption); the F97 site has ZERO empty-solution parts corpus-wide (0 → 0) — no emission can change, and the fresh reports' drift closes (review_n 1 → 0 on 2025-11 1C) | canaries 214/214 on the workbench tree with v0.33.0 in the checkout (three lanes: 54 chemistry + 55 physics + 66 maths slices, 1292 assets fetched; C107's G9 static corpus leg + C108's mutated-fact negative control included); zero-network unit battery scripts/official_examq_f118_tests.py (30 checks) — CI step added; F116/F117/strip-law(29)/G9 batteries all green on the same tree; the f117 version assert promoted to a floor (≥ 0.32.0) per its own ledger note |
| F119 | 2026-10-30 (the printed-part-label serving wave, exporter v4 label emission + the T-OEQ-PARTLABEL-1/2/3 hub line; operator orders "run Option A and report to the self improving docs" + layout "both in the same line" + "the font of the part number could be a little smaller") | the OPERATOR-reported learner-surface gap: on all THREE Official-ExamQuestion courses the question player rendered parts as bare problemMd blocks with a right-aligned marks tag — the printed part labels ((a), (c)(ii)…) appeared NOWHERE. Two-layer root cause: (a) the exporter of record hardcoded `"questionPart": None` (L564-568) so the label survived only inside the part id slug (`offp_2019-06_1p_1-a-i`); the SME plane carried only top-level letters; (b) the player's partLabel prop was aria-only BY DESIGN ("never rendered as a chip") and its only synthetic label was an index letter that would have MISLABELLED sub-part sequences ((a)(i),(a)(ii),(b)(i) → a,b,c). Gate-gap disclosure: G9 (the learner-surface rendered gate) had no part-label visibility case, and the G-E1..E4 byte gates compare exporter output against its own bundle — a field the exporter never emitted could not fail any gate. The defect was invisible to every gate BY CONSTRUCTION; only a human looking at the page caught it | THREE-STAGE FIX. (0) The hub-only interim (Option B, T-OEQ-PARTLABEL-1, v2 #467): lib/part-label.ts derives the label fail-closed from the id slug / SME questionPart — null when off-grammar, NEVER an index guess. (1) The operator layout refinements (T-OEQ-PARTLABEL-2 v2 #469 + -3): the label renders INLINE with the part text on the same line (flex items-baseline row, "(b) Explain why…" — not a chip above the text), then at a smaller label size (text-sm) per the operator's font note. (2) THIS WAVE = Option A, the data-side fix: `printed_part_label()` strips the corpus part_number's leading question number ("1(a)(i)" → "(a)(i)"; fail-closed grammar 1-3 parenthesized [a-z0-9]{1,5} groups; bare "7" → None) and the emission site serves it as sourcePaper.questionPart; the NEW G-E6 label-identity gate (g_e6_label_law, unit-batteried) fails closed in BOTH directions — every official part's questionPart must EQUAL its id slug's path re-wrapped, null IFF path-less — so a label can never vanish or be invented. Physics (55 slices) + chemistry (54 slices) re-served from the corpus of record at the current cut with the full G-E gate suite + the F119 disclosure censuses (scripts/exporter-disclosures/2026-10-30-f119-part-label-serving-4ph1/-4ch1.json); questions.json byte-untouched (G-E4: 2,057,977 B / 2,605,409 B); manifests re-stamped (importSource.ref = the consumed cut, F119 note of record). MATHS-B (66 slices) is the DISCIPLINED EXCEPTION: the serving plane is AHEAD of the corpus there (the T-OEQ-MATHSB-SERVE-1 run-020..025 eyes-on hand-repair chain, 1,461-pid standing debt; the corpus re-export at the a7a34cd9 pin measured 1,466 REGRESSIVE content deltas — census scripts/exporter-disclosures/2026-10-30-f119-maths-b-corpus-lag-census.json), so re-exporting would have resurrected repaired defect classes on the learner surface; the F119 label law went there as a serve-plane FIELD-WRITE instead (1,723 id-derived label writes, 720 path-less stay null, 8/8 fail-closed battery: serialization identity, census EXACT 66/1281/2443/6600, marks+id planes identical, changed-set deep-diff = questionPart only, label law bidirectional, PUA/FFFD/dollar parity, single-line compact shape) — the identical G-E6 rule the exporter enforces, applied where the of-record bytes live | PROOF: unit battery scripts/official_examq_f119_tests.py (30 checks, zero network; CI step added) — derivation law, identity law both directions, emission-site wiring, and the staged exports of all three courses re-verified against the receipt census (2,239+15 / 2,607+0 / 1,723+720); exporter runs G-E5 55/55 + 54/54 pin-proofs, G-E1 2,239 + 2,607 deltas == disclosures exactly (zero content deltas, new=0/gone=0), G-E1b identity, G-E6 841+1398+15 / 778+1829+0 path-level censuses, G-E4 byte-identical; corpus-wide 6,569 of 7,304 official parts now carry first-class printed labels (exactly the path-carrying universe), 735 stay honestly null. QUEUED, not this wave: the G9 rendered-gate label-visibility case (the benchmark now has a named follow-up), the maths-B corpus back-sync (the standing debt; the NEXT re-export must port printed_part_label + G-E6 into the maths-B port BEFORE running), and the part-label.ts data-first consumption on the v2 side (T-OEQ-PARTLABEL-3 card). AUDIT of record: AUDIT-2026-10-30-f119-part-label-serving.md |
| F120 | 2026-10-30 (the G9 label-visibility case, benchmark v3 — the F119 QUEUED follow-up executed; operator order "Repair the label-visibility case on the G9 rendered gate", trace 1a18bc38cda14119) | the F119 gate-gap disclosure, verbatim: the rendered gate had NO case asserting the printed label is VISIBLE — the label was a first-class served field rendered inline by #467/#469, but a field that exists and is never rendered could not fail any leg (the same BY-CONSTRUCTION invisibility that let the original defect ship); the frozen contract of record had also drifted: chemistry-2c-2019-06 crop_assets moved 7 -> 9 under cases v2 (the F113 ms_answer printed-drawing-answer crops for 2(a)/6(d)(ii), served after the 2026-10-27 derivation) | BENCHMARK v3 (the anti-gaming law: version BUMP + this entry): cases.json re-derived via the committed casegen from the bundles of record — every v2 expectation byte-identical except the honest chemistry-2c movement (+2 crop_inline_gaps), plus per case a frozen part_labels sample (one roman-nested "(a)(i)"-class label — the class the original defect mislabelled, one labelled MCQ part, one further labelled part, up to one NULL path-less sample) and the labelled_parts census (36/47/33/45/55/60/39/36 over the 8 cases); THREE-LEG ENFORCEMENT — static-bundles: served sourcePaper.questionPart == frozen label == the id slug's re-wrapped path (the G-E6 pin echoed at the contract layer) + the census REQUIRED; static-corpus: the derivation source (part_number tail via the shared derive law) per sample with the census delegated to the serving legs; rendered (the NEW case, area "labels"): whole-page chip census == labelled_parts with every chip on the attested grammar, per-sample probe (exact frozen label on the chip, chip actually rendered — offsetParent/rects/visibility — and geometrically ON the part text's first line inside the flex items-baseline row) and the fail-closed null probe (a path-less part must render NO chip — never an index guess); the grammar is single-sourced (g9_semantics LABEL_GRAMMAR_SRC injected into the audit JS — the python and JS laws cannot drift); the v2 side carries the stable data-part-row/data-part-label hooks (4 lines, zero visual change, v2 PR #483 MERGED at 0bb552ab4c59, head 85a41023a39 CI verify+hub 2/2 GREEN, merged:true by GET); NEW permanent negative control --negative-control-label (a mutated frozen label must be refused by the derivation layer while the original still derives) | PROOF: receipts of record committed at Official-ExamQuestion/benchmark/receipts/2026-10-30-run0/ — static-corpus 8/8 PASS (g9-static-check/0.3), static-bundles 8/8 PASS, rendered 8/8 PASS (g9-render-check/0.5, renderer class syllabai-v2-local-runtime of the v2 F120 branch — 40/40 label checks green incl. per-sample rect geometry and the maths-B null probe), aggregate PASS over the three mandatory legs; controls: mutated-fact DETECTED, mutated-label DETECTED ("(z)(i)" refused, "(b)(i)" still derives from "1(b)(i)"), dead renderer honestly NOT_RUN; unit battery extended (the F120 block: grammar/derivation law, both static layers through the real CLIs, a mutated SERVED label FAILs the bundles leg, the control DETECTED, the committed-contract shape) — ALL GREEN zero-network, CI-enforced; the rendered-leg screenshot evidence shows the operator's layout of record ("(a) Concrete on top of buildings…" inline, same line, smaller label font). Standing after this wave: the post-deploy vercel spot receipt for v3 (follows the bake; the local-runtime receipt is the renderer of record) and the maths-B corpus back-sync (the standing debt — the label contract only READS the serve-plane field-write) |

| F121 | 2026-10-30 (the group-stem restore wave, exporter v5 — T-OEQ-GROUPSTEM-1; operator order "19-part drawing-strip wave, group-stem restore") | the group-stem class: topic.json questions carry `groups[<letter>].group_stem_md` (567 corpus-wide, all non-empty) — the printed question-group intro (bond-energy-table intros, method bullets, data-table intros) — and the exporter restored QUESTION stems only (F-W15-1): every group intro was silently dropped from the learner surface for the entire serving era, the wave-15 427-stem gap one level down. Found while executing the operator order: the named "19-part drawing-strip wave" (F111 class-1) was ALREADY CLOSED at source by d8fd8acb (PR #220: 73 per-line text-repair registrations over the 16 staged QP layers, corpus bytes untouched, zero served deltas) — this wave re-proved that closure independently (all 54 slices re-emitted fresh at v0.33.0: 20/20 C147–C166 pins reproduce; census clean modulo the F117-adjudicated 2024-06 1C source_page staging-drift artifact; assets 414/414 identical) — leaving the group-stem restore as the live half of the order | the exporter restores every group intro to its group's FIRST part (the printed position, after the question stem and its figures): `restore_group_stem` mirrors F-W15-1 (ledger verdicts → mechanical cleaning, splice-guard, fail-closed verbatim anchors); STEM-RESTORE.json gains the group key space `Q<n>.<letter>` with 36 eyeballed cut verdicts of record (35 drop-tail + 1 dropSpan+dropTail; every cut's printed object is served by a crop asset of record — bond-energy/results/ion-formulae tables, solubility/temperature graphs, displayed formulae — evidence: crop mentions + 16-page 150 dpi QP contact-sheet render check; data tables and displayed formulae with NO serving crop are KEPT verbatim — the wave-19/20 law: a cut needs crop corroboration, never the reverse; one anchor extended to keep served prose complete (2020-01 2CR Q7(c)); one complete-sentence-keep marker (2022-06 2C Q7(d))); 3 group entries declare figures[] (2019-06 2C Q5.a, 2021-11 1C Q1.a/Q6.a) — stem-figure crops re-rendering AFTER the group stem so the served order matches the print; new G-E7 plane law (`g_e7_group_stem_law`, fail-closed both directions: a group stem can never vanish, be invented, or mis-attach; group ledger keys slice-scoped consumed per F113; adjudicated cuts must actually cut — the raw soup-carrying stem must never reach the served bytes; lane-scoped stale-key refusal); zero-network unit battery scripts/official_examq_f121_tests.py (101 checks) + CI step | exporter run at the data cut main@5f170f987 (G-E5 54/54) vs the served bundle of record: G-E1 = 567 deltas == the disclosure exactly (changed == the 567 group-first part ids, set-equal both ways; delta field universe {problemMd: 567} — the group-stem class only, new=0/gone=0); G-E1b identity + G-E3 census constants (54 slices / 4,860 marks) + G-E2 sum laws + G-E4 SME passthrough byte-identical (2,605,409 B) + G-E6 labels (2,607/2,607) + G-E7 (567 accounted, 567 restored, 0 splice-guarded, 36 cuts applied, 36 keys consumed); counts unchanged (54 sets / 477 questions / 2,607 parts / 4,860 marks / 4,161 markPoints / 478 crops / 7 stubs); verifier census-exact (567 parts, problemMd only) + self-test 4/4 seeds refused; F121 battery 101/101; strip-law 29/29 + F116/F117/F118/F119 + G9 batteries all green on the edited tree; keeps verified live (2020-11 2CR 2(c)(i) isotope data intact verbatim; 2024-11 1C 9(d)(i) equation false-positive restores clean) | the group-stem restore item CLOSES corpus-wide (the wave-22 open item retires); the F111 class-1 debt formally retires to the d8fd8acb closure of record (AGENTS.md updated); disclosure 2026-10-30-f121-group-stem-restore-4ch1.json + the v2 companion sync ship in the same wave (the F110 convention); served-byte wave → exporter v5 note of record; receipt of record AUDIT-2026-10-30-f121-group-stem-restore.{md,json} |
| F122 | 2026-10-30 (the R1 maths-B corpus back-sync — T-OEQ-MATHSB-SERVE-1 run-030; operator order "the maths-B corpus back-sync", trace 1a18c23adef78245 — the standing debt queued at F119/T-OEQ-PARTLABEL-3 and re-stated at F120, un-blocking the run-029 disposition) | the T-OEQ-MATHSB-SERVE-1 run-020..028 hand-repair chain (token restorations, rebuilt stems/solutions/mark points, run-012 machine-staged crops, scheme labels) lived only on the SERVING plane while the corpus of record carried pre-backsync forms: fresh G-E1 census at main@9cf6037 vs the plane of record f7a8c687 = 1,471 delta pids (problemMd 852 / solutionMd 1,071 / markPoints 746 / assets 259 pids — 271 crop upgrades incl. the 64 note carriers; ZERO identity/marks/totalMarks/label deltas — the F119 field-write labels were already id-law-clean), every one of the 66 sets touched; a corpus re-export would have regressed the learner surface (the F119 corpus-lag census class); the proof also surfaced three exporter-law gaps: R2 stripped synced problem_md despite the verbatim docstring (the 21 non-strip-stable plane values were unreachable — A1), 41 plane markPoints carry a "label" key and 64 crop assets carry a "note" key the exporter never emitted (A2/A3) | the F114 surgical reconcile-to-plane shape at scale, corpus := the plane of record per field: 2,657 field writes + the asset mirrors (wholesale mark-point rebuilds where the field-writes added/removed entries; the F114 stem-carry form — the served problemMd written verbatim incl. stems, question-level stem_md rows untouched and exporter-inert for ledgered parts); the synced-fields LEDGER OF RECORD landed at scripts/oeq_mathsb_synced_fields.json (2,669 keys = every field the byte-no-op depends on: the written fields + the 12 transform-divergence-only fields; supersedes the run-029 26-field inline ledger — its remaining 14 need no pass-through, the C-pins guard them); the maths-B exporter port LANDED at scripts/official_examq_export_hub_mb.py (r3 = the f119_r2 base + A1 verbatim synced problem_md + A2 label passthrough in the canonical id/marks/label/textMd order + A3 note passthrough + REPO_ROOT=parents[1]; the port precondition from F119 — printed_part_label + G-E6 in the port BEFORE any re-export — held throughout); 2,669 part_field_sha pins (C-law) at scripts/oeq_mathsb_backsync_pins.json + the zero-network CI battery scripts/official_examq_mathsb_backsync_tests.py (B1 pins, B2 ledger==pins, B3 grammar + refusal laws, B4 PUA/FFFD, B5 sum laws, B6 the F114 C-generation still verifies, B7 mutation DETECTED); questions.md regenerated for all 66 touched papers (write_questions_md, double-render determinism proven); validation-report.json NOT regenerated (the C57/F66 lesson); CANARIES C145 re-pointed (98f78f63 -> 8c9d69a3 — the disclosed run-018 bare-caret residual is consumed and the run-029 "minus C145" ledger gap closes) | PROOF: exporter gate suite at the back-synced cut — G-E5 66/66, G-E3 66/20/1281/2443/6600, G-E2 sum laws, G-E1 BYTE-LEVEL NO-OP (0 delta pids vs the served plane), G-E1b identity 66/66, G-E7 2669/2669 corpus==plane IN-RUN, G-E6 labels 1594 one-level / 129 two-level / 720 path-less, G-E4 questions.json passthrough 2,920,322 B byte-identical, determinism stage2==stage3 byte-identical; canaries 211 PASS / 3 FAIL (C32/C33/C101 — pristine-verified pre-existing, disjoint surface, F115-disclosed); battery B1-B7 ALL PASS; the file-level reconciliation of record: the exporter stage output == the plane with exactly ONE normalized class (the 41 markPoints label entries re-keyed to the canonical order — 39 field-write-era flips, content-identical, 20 pids; the normalized plane is byte-identical to the stage output, sha16 bd6f21eab951639e both sides) — the v2 landing (run-030's v2 leg: the staged plane + the manifest re-stamp) applies it; disclosure of record scripts/exporter-disclosures/2026-10-30-mathsb-corpus-backsync.json; standing debt RETIRED — future hand-repairs ride the corpus first (or re-queue a fresh back-sync wave, the F114/F122 shape is repeatable) |

## The printed-part-label serving wave (T-OEQ-PARTLABEL-1/2/3, exporter v4 — F119)

**Why future agents must read this one.** It is the pipeline's first defect class that
was **invisible to every gate by construction**: the corpus gates (G1–G7) verified the
label at the DATA layer (the corpus part_number always carried it), the exporter byte
gates (G-E1..E5) compare the exporter's output against its own historical bundle — a
field the exporter never emitted (`questionPart: None` hardcoded at the part emission
site) cannot drift, and G9's rendered benchmark had no case asserting the label is
VISIBLE. The learner saw bare problemMd blocks on all three courses for the entire
serving era. The catch was a human looking at the page. Two standing rules follow:

1. **A serving field the learner must see needs a rendered-gate case, not just a data
   gate.** G9's benchmark now owes a part-label visibility case (queued in Known open
   work in AGENTS.md). When you add a first-class serving field: exporter emits it
   (fail-closed), an identity gate pins it to the part's own id (the G-E6 pattern —
   label == id-derived, both directions), a unit battery covers the law, AND a G9 case
   covers the pixels.
2. **Never derive a printed label from a part's list index.** The index letter would
   have mislabelled every sub-part sequence ((a)(i),(a)(ii),(b)(i) as a,b,c,d). The
   label lives in the part's identity (corpus part_number / id slug path) or it does
   not exist — null is an honest answer, a guess is a defect.

**The wave shape (three stages, two repos).** Option B landed first as the hub-only
interim (v2 #467 lib/part-label.ts, #469 same-line layout) so learners saw labels while
the data-side work was adjudicated; the operator then ordered Option A ("run Option A
and report to the self improving docs"), the same-line layout ("both being in the same
line"), and the smaller label font. Option A = the exporter emission (`printed_part_label`)
+ the G-E6 identity gate + re-serves. **Per-course serving paths differed — read before
touching maths-B:**

- **4PH1 / 4CH1 (serve == corpus, proven)**: full exporter re-serve at the current cut
  (G-E5 pin-proofs 55/55, 54/54), delta = the label class exactly (2,239 and 2,607
  changed parts, both == the disclosure censuses; zero content deltas), questions.json
  byte-untouched (G-E4), manifests re-stamped with the F119 note of record. The
  player consumes `sourcePaper.questionPart` FIRST (data-first branch in
  lib/part-label.ts) with the slug parse kept as fail-closed fallback.
- **4MB1 (serve AHEAD of corpus — the exception)**: the T-OEQ-MATHSB-SERVE-1
  run-020..025 hand-repair chain (eyes-on, MS/QP-page-verified fix tuples, 1,461-pid
  standing debt) lives on the SERVING plane; the corpus back-sync has only partially
  ridden resources PRs #225/#226. A corpus re-export at ANY pin regresses the learner
  surface (1,466 regressive deltas measured at the a7a34cd9 pin — the corpus-lag
  census). The F119 law went to maths-B as a **serve-plane field-write** (1,723
  id-derived writes, 8/8 fail-closed battery, bytes otherwise untouched). The next
  maths-B corpus catch-up wave MUST port `printed_part_label` + G-E6 into the maths-B
  exporter port BEFORE its re-export, or the corpus re-serve will strip the labels it
  just gained.

**Receipts (local, cited per the F63 law):** baseline no-op proofs (physics + chemistry
pristine runs, byte-level no-op against the served bundles at main@3b2ce8da), the
pass-1/pass-2 gate runs (G-E5/E3/E2/E1/E1b/E6/E4 all green, both lanes), the maths-B
8/8 field-write battery, and the F119 unit battery 30/30 — all re-runnable from the
task card T-OEQ-PARTLABEL-3 (v2) and the disclosure censuses in
scripts/exporter-disclosures/.


| F123 | 2026-10-30 (the 2019-06 stem-figure stub pass — T-OEQ-STEMFIG-2019-06; operator order "the 2019-06 stem-figure stub pass") | the F121 residual class: group stems whose printed figure the F121 soup detector never flagged (false negatives — label runs with no cue token), so 13 June-2019 stem-figure stubs served flattened label soup or nothing at all (1C Q4.b second chromatogram "baseline A B C D", Q8.c chloroethene "H Cl C C H H", Q10.a pentane letter run, Q15.b apparatus + mass table; 1CR Q3.c chromatogram, Q8.b/Q10.b results tables, Q9.b the C60 molecule dropped entirely; 2C Q3.c students table, Q4.c alloy, Q7.b gas syringe; 2CR Q3.a fractionating column — each verified against the printed QP pages at 150 dpi, crop-vs-context contact sheets) | corpus-side restoration under the F121 machinery, zero exporter-code paths added: 13 eyeballed 150 dpi manual crops (the of-record manual-crop asset shape) land in the four 2019-06 slices; STEM-RESTORE.json gains 12 group verdicts (166 -> 178 keys) — 10 cuts every one crop-corroborated (dropTail x8, dropSpan x2 — Q15.b carries dropSpan+dropTail for its two soups; the 1CR Q10.b pre-cut context carries the complete-sentence-keep marker), 1 replace (Q10.a authored rebuild ends complete, the crop serves the formula), 1 pure keep (Q9.b — the stem was clean prose, only the figure was missing); 2 declared figures[] (Q10.a, 2CR Q3.a — both groups whose first part IS the question's first part, print order preserved); exporter note-of-record bumped (_CHEM_F123_NOTE_HEAD chains the F121 head verbatim) | PROOF: pre-flight zero-delta run at the unpatched cut main@b541dda8 = BYTE-LEVEL NO-OP (the wave's only served delta class is its own); gated run vs the bundle of record — G-E3 54/54 (4,860 marks), G-E2 green, G-E1 = 12 deltas == scripts/exporter-disclosures/2026-10-30-f123-stemfig-2019-06-4ch1.json exactly (phase-1 refused with 12 as designed; changed = the 12 carrier parts only, new=0/gone=0), G-E1b identity 54/54, G-E6 labels 2,607/2,607, G-E4 SME passthrough byte-identical (2,605,409 B), G-E7 567 accounted / 567 restored / 46 cuts / 48 keys consumed; counts unchanged (54 sets / 477 questions / 2,607 parts / 4,860 marks / 4,161 markPoints) except figure crops 478 -> 491 (+13), honest stubs 7 unchanged; batteries on the edited tree: F121 125/125 (constants bumped 36->48 verdicts / 3->5 figures[] — the wave's legitimate movements), strip-law 29/29, F116/F117/F118/F119 green; no-action rows receipted (2CR 6(a)(i) recall task; 1CR/2CR 1(a) text-captured boxes; draw tasks 1CR 3(a), 2CR 4(c), 2CR 5(c)(i); prose/equation hits 1C Q5/Q14(f)/Q10(b), 2C Q7(c), 1CR Q9(c)); residual disclosed: the 1CR 8(b)(i) PART-level grid-axis soup (pre-existing, grid already cropped — candidate for a future part-level pass) | the 2019-06 stem-figure stub tranche CLOSES to zero; v2 companion sync ships in the same wave (the F110 convention); receipt of record AUDIT-2026-10-30-f123-stemfig-2019-06.{md,json} |
| F124 | 2026-10-30 (the F121/F123 r2-consumed closure — the shared chemistry gate's stale-disclosure retirement; operator order "F121 regeneration", trace 1a18cc6d37cc78f9) | the F119-section wave-consumption race recurring on BOTH chemistry waves: the F121 disclosure (567-part delta) went stale when its v2 companion #486 consumed the group-stem sync — the red the run-030 receipt disclosed as pre-existing at b541dda8 ("harness delta census (0 parts) != disclosure of record (567 parts)") — and by the time this wave re-grounded (resources c09b05bb / v2 610df69f) the F123 disclosure (12 pids) was consumed too (v2 #499 merged 12:28:33Z), so the lane-aware LATEST pick was about to hand the gate the stale F123 file on the next scripts/** trigger | EYES-ON PER THE GATE'S OWN LAW (every class, not the aggregate): the exporter of record re-run locally at the of-record cut (all 54 staged topics + STEM-RESTORE.json + SOLUTION-ENRICH.json + the v2 main bundles) — fresh census 0; the restore set re-derived INDEPENDENTLY from the corpus groups (restore_group_stem non-None -> the group-first pid) == the F121 disclosure census EXACTLY (567 pids / 54 sets, set-equality both ways — the disclosure covered exactly the restore, nothing more, nothing less); per-pid consumption 567/567 byte-equal v2==rebuilt (the 12 F123-overlap pids included); F123's 12/12 byte-equal; the OFFICIAL G-E7 plane law run against the v2 bundle of record: {groups 567, served 567, splice 0, cuts 46, keys 48} — every group ledger key resolved slice-scoped, every adjudicated cut applied (the raw soup never reaches the served bytes); verdict-class census mechanical(keep/unledgered) 528 / drop-tail 35 / dropSpan+dropTail 2 / replace 1 / dropSpan 1 with full rendered-stem samples per class eyeballed (2 per class) — the cuts remove exactly the flattened soup the crop of record serves, the prose is intact, the print order (question stem < group stem < figures) holds | the F115 convention (the F119-section precedent): r2-consumed twins filed for BOTH stale waves — scripts/exporter-disclosures/2026-10-30-f121-group-stem-restore-4ch1.r2-consumed.json + 2026-10-30-f123-stemfig-2019-06-4ch1.r2-consumed.json (empty census, byte-identical to the F119 twin form, 43 B); the originals UNTOUCHED (they stay the waves' history of record); the lane-aware LATEST pick now lands on the F123 twin and the exporter runs in reproducibility no-op mode; zero corpus bytes, zero exporter/converter changes, zero canary bumps; the F123 twin is a cross-lane closure disclosed here (the stemfig lane's original and its v2 companion #499 are untouched) |
| F125 | 2026-10-31 (the part-level soup pass, exporter v6 — T-OEQ-PARTSOUP-1; operator order "Proceed with 1CR 8(b)(i) part-level soup pass") | the F123 residual of record (AUDIT-2026-10-30-f123-stemfig-2019-06.md): the 1CR 8(b)(i) printed plotting grid's axis block flattened into the PART's OWN problem_md ("Temperature of reaction mixture 25 in °C 0 10 20 30 40 Total volume of acid in cm3" — y-axis title + y-scale + x-scale + x-axis title in one label run) — part-level soup was outside the stem-restore machinery, so no ledger key, no cut, and the serving crop asset_8_b_i_grid (converter-era auto-crop) itself clipped the printed y-axis title | the part-level key space Q<n>.<g>(<i>) joins STEM-RESTORE.json under the same cut law (the cut removes only what a crop of record serves — served_by must resolve to a crop asset OF THE PART; fail-closed verbatim anchors — the pre-cut context ends in complete prose ("…Make sure that the two lines cross."); slice-scoped consumption, G-E7 extended to the part level); the re-cut of record FIRST (wave-19/20 law): asset_8_b_i_grid re-cropped from the sha-verified QP of record (8df7bd6f…, p.19 @ 150 dpi, eyeballed rect [143, 192, 507.5, 533.3], 32,077 → 39,986 B — the full printed grid incl. the y-axis title now inside the crop; the committed bytes byte-verified against the eyeballed candidate); verdict of record 2019-06/4CH1-1CR:Q8.b(i) = keep + dropTail (the axis block) + served_by asset_8_b_i_grid + cropRect; exporter v6 (part_ledger_key + apply_part_cut mirroring the F121 group law byte-identically on the group path; _CHEM_F125_NOTE_HEAD chains F123; the manifest note default bumps); batteries: F121 149/149 (+24 part-level checks incl. the live 8(b)(i) serving pin), strip-law 29/29, F116 family green, clean tree @ 4eb72292; gated run: G-E1 1 delta == the disclosure exactly (offp_2019-06_1cr_8-b-i, the part-soup class only, new=0/gone=0), G-E7 567 group stems + 1 part-level cut on 1 part key, G-E4 SME passthrough byte-identical (2,605,409 B), counts unchanged (54/477/2,607/4,860/4,161/491 crops/7 stubs); the served delta byte-proven: the axis block removed from the part's own problemMd, both printed figures still served, every other field byte-identical; two independent runs byte-identical (bundle sha256 c0864c59…); receipt AUDIT-2026-10-31-f125-part-soup-4ch1.{md,json} |
| F126 | 2026-10-31 (the post-F122 corpus rider discharge, the next converter run — T-OEQ-MATHSB-SERVE-1 run-034; operator order "21 corpus rider pids on the next converter run", trace 1a190c72875ff9d9) | the standing rider law (run-023/024/026/027/028 carried corpus riders; F122 retired the pre-F122 debt class at corpus := f7a8c687; run-033 re-stated the live population): the 21 run-033 wave-6 rider pids (18 solutionMd + 6 problemMd; 3 both — 42 field writes: the 7-tuple ∠-operator restoration batch, the glued/quoted/deleted-sup digit restorations, the πr² restoration) lived on the SERVING plane (bd6f21ea -> 2021ec47) while the corpus of record stayed at F122; the discharge had been operator-gated on the next converter run (NO solo converter trigger, NO solo resources PR) — this order IS that gate lifting | corpus := the plane of record 2021ec4730bf1c83 per field for all 42 rider fields over the 13 affected papers (2018-06/4MB1-01, 2021-11/4MB1-01+02, 2022-01/4MB1-01R+02R, 2022-06/4MB1-02R, 2023-01/4MB1-01, 2024-06/4MB1-01+01R, 2025-06/4MB1-01R+02R, 2026-06/4MB1-01+02R); 7 disclosed corpus-side drift rows riding the same writes (each pre-checked first-hand and written to the plane value): offp_2022-01_02r_11-b + offp_2022-06_02r_2 + offp_2023-01_01_26-b solution_md/mark_points corpus carried a "Total N marks" furniture trailer the rebuilt plane form lacks (the S2 transform-reconciled class, 14 ch each — retirement completes corpus:=plane for those pids); offp_2026-06_02r_6-a problem_md carried the raw 61-ch form vs the plane stem-spliced 294-ch form (the F-W15-1 splice class — the A1 verbatim ledger law exists exactly for it); questions.md regenerated for the 13 papers by the of-record generator (write_questions_md, regen-from-old byte-proof x13 BEFORE any write — the generator reproduces the committed md byte-exactly, so the only md deltas are the rider fields themselves); the synced-fields ledger + back-sync pins grew 2,669 -> 2,684 (27 rider fields re-pointed in place + 15 rider fields JOINED — the unpinned riders become pinned corpus==plane fields, B2 key-set equality held; counts 852/1071/746 -> 857/1078/749); the corpus-side pre-state proof: corpus==projection.old 35/42 exact + the 7 drift rows disclosed above; CANARIES overlap 0 (no re-points owed) | PROOF: battery B1-B7 ALL PASS 2,684/2,684 pins (B1 all pins hold incl. the 15 joins, B2 ledger==pins 2,684/0 delta, B3 grammar+refusals, B4 PUA/FFFD 0, B5/B5b sum laws, B6 C-generation 27/27, B7 mutation DETECTED); the converter run of record (the exporter of record, unchanged since F122, run x3 at the discharged cut main@b797fc28): pass-1 census emission = 0 delta part ids ({changed:{},gone:{},new:{}}), gated determinism x2 — G-E5 66/66 topics content-identical to the declared cut, G-E3 66/20/1281/2443/6600 EXACT, G-E2 sum laws, G-E1 BYTE-LEVEL NO-OP (0 delta pids vs the served plane 2021ec4730bf1c83), G-E1b identity 66/66, G-E7 2,684/2,684 synced-field keys corpus==plane byte-verified IN-RUN, G-E6 labels 1594/129/720, G-E4 questions.json passthrough 2,920,322 B byte-identical; determinism stage2==stage3 byte-identical and the staged official-papers.json sha256 2021ec4730bf1c83 == the served v2 plane BYTE-EXACT (3,722,872 B both sides) — the rider discharge is closed at zero serving delta by construction |
| F127 | 2026-10-31 (the Mode-A notation pass — T-OEQ-NOTATION-1; operator order "scope it as the next pass" then "Proceed") | the last systematic presentation gap: chemistry notation the QP print sets in true sub/superscripts but the PDF text layer linearized FLAT — C2H4, H2O, cm3, Mg2+(aq), SO42-, NO3-, (NO3)2, xH2O — across ALL serve-facing fields (problem_md, stem_md, group_stem_md, mark_points, choices, solution_md; the authored SOLUTION-ENRICH layer carried the same class and joined in lockstep) | the NOTATION-REPAIR.json token ledger (485 tokens: repair classes with per-occurrence guards — adjacent charge sign -> ion via known-ion templates (NH₄⁺/NO₃⁻/SO₄²⁻/CO₃²⁻/PO₄³⁻ chemistry-correct), '(' -> formula, detached charge -> skip+log; withhold 48: isotopes, MS-QUOTED wrong-answer formulas (KSO4/N2Mg3/NH4CO3/2CH4COO/MgCL2 — repairing would falsify the quote), sign-first ALLOW variants, garbled typos, spaced-equation fragments, bond dashes; exclude 25) driving a fail-closed replacer (unmapped token ABORTS — proved live twice: the solutionMd extension surfaced 82 more tokens mid-wave, the tip re-base surfaced the rest; both adjudicated before any write); digit VALUES never change, only typographic position; exporter of record UNCHANGED (corpus-side, the F123 shape); STEM-RESTORE re-derived in the same replacer (16 tails + 11 cut-span anchors incl. dropTail/dropSpan), CANARIES 2 match-strings + 19 part_field_sha pins recomputed, F121 battery 2 corpus-text pins re-derived | 4,678 token applications + 153 bracket-multiplier subscripts; G-E1 967 deltas == the disclosure exactly (54 sets, new=0/gone=0; disclosure scripts/exporter-disclosures/2026-10-31-f127-notation-4ch1.json); G-E2/E3 (54/4860) / G-E4 byte-identical (2605409 B) / G-E6 2607/2607 / G-E7 567+46+1 cuts ALL green post-re-repair; counts unchanged (54/477/2607/4860/4161/491/7); new bundle sha 135ca487ac9b71dd; batteries: F121 149/149, strip-law 29/29, F116/F117/F118/F119 PASS; canaries 165 PASS / 49 missing-infrastructure FAILs (JSON-only local subset: validation-reports, PNGs, spec-labels, FIGURE-QUEUE, CROSS-DIFF, physics/maths lanes) — ZERO byte-regressions, repair-pinned families green; PUA scan 0; the wave RE-BASED onto main e967e75f mid-flight (its original base 8f6a6a80 was orphaned upstream; the repaired corpus verified byte-identical across the rebase — the chemistry corpus never moved); receipt AUDIT-2026-10-31-f127-notation-4ch1.{md,json} |
| F128 | 2026-10-31 (the F127 r2-consumed closure — the shared chemistry gate's stale-disclosure retirement, the F115/F124 convention) | the F127 disclosure (967-pid notation census) went stale the moment its v2 companion consumed it — v2 2f94a744b213ba4aafb86f69accd0bbc6196b06c (official-papers.json + the manifest re-stamped to main@aa61bdec, note chaining F127 -> F125) | the F115 convention: the r2-consumed twin filed for the wave (scripts/exporter-disclosures/2026-10-31-f127-notation-4ch1.r2-consumed.json — empty census, byte-identical to the F119 twin form); the original UNTOUCHED (it stays the wave's history of record); the lane-aware LATEST pick now lands on the twin and the exporter runs in reproducibility no-op mode; zero corpus bytes, zero exporter/converter changes, zero canary bumps; consumed census re-verified: the served bundle at the v2 commit byte-equals the wave's of-record output (sha 135ca487ac9b71dd) | the notation lane CLOSES to zero at both layers; the twin is a cross-lane closure disclosed here (the v2 companion commit is untouched) |

| F130 | 2026-11-02 (the corpus rider discharge of the table->GFM + figure-wiring era — the next converter run itself, T-OEQ-MATHSB-SERVE-1 run-039 per the F126 law; operator go on the lane) | the runs 035/036/037/038 serving waves (GFM tables x134 problemMd, asset drops/attachments x102, RN-DEBRIS-7 joined-run splits x2) lived only on the plane — 236 field writes / 136 pids / 64 sets of corpus lag vs plane 817674ccd6d33f37; accrual estimates (95+29+33 pids, 58+4 PNG events) superseded by the plane-history census (attribution exact, 4 PNG rows are F114-frozen TEXT references that must not delete, 2 pre-debris added) | corpus := plane on all 236; ledger/pins 2,684 -> 2,790 (28 re-points + 106 joins, B2 equality); questions.md x64 regen (byte-proof 64/64); 54 PNGs deleted (52 drops + 2 debris); battery B1-B7 2,790/2,790; exporter x3 at the cut: census 0 delta, G-E1 no-op, G-E7 2,790/2,790, staged == served plane BYTE-EXACT; determinism x2 | discharged — rider class EMPTY of record; C-nothing (CANARIES overlap 0) |
| F131 | 2026-11-17 (the wave-16 residue extraction from #53 — the serving-experience keys the corpus never consumed; provenance branch tip 4b4403d) | PR #53's converter wave (F53-F58, converter v0.14.0 + exporter v4) was superseded on main by PR #57 (exporter v5, the F119/F121 lineage) before its corpus state ever merged; the #53 autopsy proved exactly one corpus-side residue still missing — the two picture-MCQ keying units 2021-11 1C 1(a)(i-iii) and 2023-01 2C 2(a)(i-iii), every key carried by the printed MS's own elimination notes, with main's G3 still filing both trios as drawing-option MCQ candidates | surgical extraction of the ADJUDICATION only: MCQ-KEYS.json +6 entries in the wave-22 paper-scoped homes (bare 2021-11 for the 1C trio; 2023-01 + paper 2C for the 2C trio — the branch's 2023-01:2C+paper double-scope would resolve to the non-existent 2023-01:2C:2C under C31) with the verbatim MS rows; the 6 parts promoted to multiple_choice with ledger-sourced choices/is_correct, answer_key_source and value_trace (mark_points compacted to the Answer-X emission of record); mcq_keys_applied receipts appended to both validation reports; canaries C217-C222 pin all 6 keys (floor stays 0.15); benchmark v4 contract re-baselined for both slugs (mcq 1->4 parts/keyed, mcq_options_total 4->16); ZERO new PNGs and ZERO CROP-REVIEW edits — the printed option figures already serve via the verdict-accepted crops of record (asset_1_a_i_particles.png, asset_2_stem_properties-table.png), the wave-16 side crops superseded per the autopsy; anti-extraction held: main's stricter canary resolutions (C9/C50/C56), floor 0.15, the 2025-06 G8 crop verdict, the 35 mode-only diffs and the serving rewrites all stayed out | census 6 == the disclosure exactly (scripts/exporter-disclosures/2026-11-17-wave16-residue-extraction.json; new=0/gone=0); canaries 220/220; G-E1..G-E7 green locally at main@72ae924 |
| F-SC1 | 2026-11-13/14 (the canonical solution contract — T-OEQ-SOLUTION-CONTRACT-1 run-001; operator contract "solution_md MUST be SyllabAI-authored", S1–S16) | the ADR-037-era verbatim doctrine served the extracted MS block AS the teaching solution: solution_md conflated authoritative grading evidence with pedagogy on all 7,304 parts of the three lanes (S1/S2 violated by construction) | schema `syllabai.official-paper-questions/0.3` (additive): the verbatim MS block relocates to `official_mark_scheme.text_md` (S-L4, never deleted), solution_md holds only SyllabAI-authored teaching text; `solution_status` state machine (authored_verified/missing/blocked/pending_review — S-L3/S-L5/S-L6) + `solution_provenance` (S-L2, authorship never inferred) per SOLUTION-CONTRACT.md; migration `official_examq_solution_migrate.py` (175 files, receipts of record agg relocated 4,689 + authored 2,607 + preserved_pending 2 + already_absent 6 = 7,304; dry-run idempotency 175/175 already-0.3); chemistry authored 2,607/2,607 (the reviewed SOLUTION-ENRICH layer, enrich-verify V1–V7) — physics 2,252 + maths-B 2,443 honest `missing` (+2 backsync `pending_review` preserved, never fabricated); G7 rewritten as the solution-contract gate; G8 authored-coverage audit (`official_examq_g8_solution_audit.py` → G8-SOLUTION-AUDIT.{json,md}: chemistry SERVING-READY, physics/maths-B honestly NOT); exporter precedence law (authored_verified → solutionMd, else null + `solutionStatus`; 0.2 corpora keep the F-W20-3 bridge) with the S-L1 masquerade refusal FAIL-CLOSED at export — run-001 addendum: the refusal existed as a comment but was never wired; now enforced via `export_masquerade_refusal` sharing ONE containment implementation with G7; battery L1–L7 (21 checks: module laws, corpus shape 7,304/0 bad, corpus-wide masquerade scan 0, sum law 0 violations, coverage anchors, receipt reconciliation, exporter mirror N1–N3/P1–P2) ALL PASS; CI scripts-tests.yml wires the battery (+ `Official-ExamQuestion/census` in sparse-checkout) | contract IMPLEMENTED and locally VERIFIED; corpus: chemistry serving-ready at cutover, physics/maths-B NOT learner-ready (authored waves are the disclosed follow-up); G9 static-bundles leg PASS on the contract export locally (committed at benchmark/receipts/2026-11-14-run0/g9-static-bundles.receipt.json); the G9 RENDERED leg post-contract is NOT_RUN (needs the deployed renderer) until the next benchmark wave — never counted as PASS per F105 |



## The G9 label-visibility wave (T-OEQ-G9-LABELVIS-1, benchmark v3 — F120)

**What future agents need to know.** F119 shipped the printed part label as a
served field and rendered it inline — but the G9 rendered gate had no case
asserting the label is actually VISIBLE, so a renderer regression (labels
dropped, aria-only again, index-guessed letters) would have re-shipped the
original defect through a fully green gate suite. F120 closes that with a
versioned contract, not a one-off probe:

- **The contract** (benchmark_version 3, `benchmark/cases.json`): per case a
  frozen `part_labels` sample — one roman-nested label (the "(a)(i)" class the
  original defect mislabelled as a,b,c), one labelled MCQ part, one further
  labelled part, and up to one NULL path-less sample — plus the
  `labelled_parts` census. Derive ONLY via `official_examq_g9_casegen.py`; a
  hand edit needs another BUMP + LEDGER entry (anti-gaming law).
- **Single-source law**: the label grammar lives once, in
  `official_examq_g9_semantics.py` (`LABEL_GRAMMAR_SRC`); the static check, the
  casegen and the rendered audit JS (which receives the pattern string
  injected) all consume it. Changing the grammar changes it everywhere or
  nowhere.
- **Three-leg enforcement**: static-bundles pins served field == frozen label
  == id slug; static-corpus pins the derivation source (part_number tail) and
  delegates the served-field census; the rendered leg probes the REAL DOM:
  chip exists with the exact frozen label, is actually rendered, sits
  geometrically on the part text's first line (flex + items-baseline + rect
  bands — a chip-on-its-own-line layout or an aria-only label fails), the
  whole-page chip census equals `labelled_parts`, and null samples must render
  NO chip.
- **The renderer hooks of record**: `data-part-row` / `data-part-label` on the
  StructuredPart and McqPart baseline rows (v2 PR #483; the same pattern as
  `data-question-block`). Rendered-gate probes should ALWAYS prefer such
  stable hooks over styling classes — a cosmetic v2 restyle must never break
  the gate, and a data attribute never ships broken styles.
- **Negative controls are permanent**: `--negative-control-label` joins
  `--negative-control` (mutated fact) and the notrun control; a mutated label
  must be refused by the derivation layer while the original still derives
  (receipt `g9-mutated-label-negative-control.receipt.json`, status DETECTED).
- **Re-run it** (from a resources checkout + a v2 checkout):
  `python3 scripts/official_examq_g9_static_check.py --corpus
  Official-ExamQuestion`, `--bundles <v2>/apps/hub/content`,
  `python3 scripts/official_examq_g9_render_check.py --base-url <hub>
  --cases Official-ExamQuestion/benchmark/cases.json --out-dir <run>`, then
  `official_examq_g9_aggregate.py`; the zero-network battery is
  `python3 scripts/official_examq_g9_tests.py`.
- **The stale-disclosure retirement rode this wave (honest CI bookkeeping):** the first
  CI run of this PR failed `official-export-gates` at G-E1 — the F119 chemistry
  disclosure of record (2,607-part delta) went stale when v2 PRs #477/#478 landed the
  F119 serving (merged 01:45/01:53 UTC, AFTER resources main's last green exporter run at
  01:27 UTC): staged == live bundles, harness census 0 != 2,607. Any PR after that moment
  fails identically — a wave-consumption race, not a code fault. Fixed by the F115
  convention: `2026-10-30-f119-part-label-serving-4ch1.r2-consumed.json` (+ the physics
  twin) with the empty census sets — the F115 pick selects it as LATEST, the exporter
  runs in reproducibility no-op mode, G-E1..G-E4 verify byte-identical (reproduced
  locally against the live v2 main bundles of record: G-E1 census 0 == disclosure,
  G-E2/G-E3/G-E4 green).
- **Landed post-merge**: the promised vercel spot receipt — `g9-render-vercel-spot.receipt.json`
  in the run0 directory, 2 cases through the DEPLOYED hub of record
  (renderer class `syllabai-v2-vercel`, post-#483 bake), 10/10 label checks green;
  the full-coverage leg of record stays the local-runtime receipt.
- **Landed post-merge 2026-10-31 (full-coverage closure of this standing item):** the
  DEPLOYED-bundle rendered leg at full contract breadth — `g9-render-vercel-spot.receipt.json`
  in `receipts/2026-10-31-run0/`, all 8 frozen v3 cases through
  https://syllabai-hub-v2.vercel.app (renderer class `syllabai-v2-vercel`, the v2 main
  7270b36 bake — Vercel deploy completed 2026-10-31T12:37:43Z, tier-b client-chunk
  marker verified on the case route), **8/8 case PASS, 149/149 checks PASS, zero
  FAIL/REVIEW/NOT_RUN** (13:21:42Z–13:27:01Z): completeness (block/marks/img/MCQ),
  frozen semantic facts, zero `.katex-error`/raw-TeX/markdown artifacts, MCQ
  select→submit correct+distractor, solution reveals, and the F120 label-visibility
  probes (per-sample chip/rect/sameLine geometry + whole-page chip census + the
  maths-B null probe) all green THROUGH the deployed hub. First deployed receipt over
  the F127-served notation plane (v2 consume 2f94a744; bundle sha 135ca487…):
  `f127-notation-on-prod.evidence.json` in the same directory records 206 unicode
  sub/superscript characters (N₂H₄/H₂O₂/H₂O/cm³…) in the served case-page HTML of the
  probed deployment — the Mode-A notation pass is visible on the learner surface.
  Evidence honesty note: the deployment had been live for ~45 min before the probe —
  the SSR-HTML "Show menu" string used by the first deploy-watch attempt is carried by
  course-shell.tsx at BOTH builds (narrow-viewport fallback) and was a ghost
  discriminator; the client-chunk footer-dock class + the GitHub commit-status API
  settled the build identity before any probe ran.
- **Standing**: the maths-B corpus back-sync — EXECUTED by F122 (run-030): the corpus
  carries the plane of record per field, the exporter port (printed_part_label + G-E6 +
  the r3 law set) is landed in scripts/, and the re-export is a byte-level no-op. The
  F119 warning is hereby discharged: any future maths-B re-export MUST run
  scripts/official_examq_export_hub_mb.py with scripts/oeq_mathsb_synced_fields.json
  (G-E7 fail-closed).

## The group-stem restore wave (T-OEQ-GROUPSTEM-1, exporter v5 — F121)

**What it is.** The wave-15 stem restore (F-W15-1) put every QUESTION stem back on the
learner surface; the same defect existed one level down: every question-GROUP intro
(`topic.json` `groups[<letter>].group_stem_md` — 567 corpus-wide) was still silently
dropped by the exporter. These are the printed intros that carry the load-bearing
context for calculation questions: "The tables give the bond energies…", the method
bullets, the data-table intros. This wave restores them to the group's FIRST part —
the printed position — under the same laws as wave-15.

**The cut law (read before touching the group verdicts).** A soup cut needs
crop-corroboration evidence of record: the printed object the soup linearizes MUST be
served by a crop asset (the eyeball chain lives in the verdict's `served_by` + the
16-page 150 dpi QP contact-sheet check of record). Data tables and displayed formulae
with NO serving crop are KEPT verbatim — cutting them would destroy the only
representation of the question's data. A non-punctuated cut context needs the
`complete-sentence-keep` marker in the verdict's `why` (the battery enforces it).

**Standing rules this wave adds:**
1. **G-E7** is a plane law, not a wave artifact: a group stem can never vanish, be
   invented, or mis-attach; group ledger keys are slice-scoped consumed (F113); an
   adjudicated cut must actually cut (the raw soup-carrying stem must never reach the
   served bytes — scoped to the stem because a part's own pre-existing text may
   legitimately repeat soup tokens, the F94 drawing-option letter runs).
2. **Group figures** (`figures[]` on a group verdict) re-render stem-figure crops
   AFTER the group stem so the served order matches the print — declared ids must be
   stem-figure crops of the question's first part (fail-closed otherwise).

**Receipts (local, cited per the F63 law):** the phase-1 census run (567 deltas,
refused as designed), the phase-2 gated run (G-E5/E3/E2/E1/E1b/E6/E4/E7 all green),
the verify-harness census-exact run + 4/4 self-test, the F121 battery 101/101, and
the fresh-tree strip re-verification (20/20 pins) — all re-runnable from the
disclosure census scripts/exporter-disclosures/2026-10-30-f121-group-stem-restore-4ch1.json
and the receipt AUDIT-2026-10-30-f121-group-stem-restore.{md,json}.

## The 2019-06 stem-figure stub pass (T-OEQ-STEMFIG-2019-06, F123)

The F121 group-stem restore left one residual class live: stems whose printed
figure the soup detector never flagged. At main@b541dda8 the June-2019 slice
served 13 of them. This wave adjudicates the slice to zero: every printed
figure is served by an eyeballed 150 dpi manual crop, every soup run is cut
with crop corroboration (the wave-19/20 law), and the no-action rows are
receipted. Twelve new group verdicts (48 total, 10 cuts / 46 total applied),
13 crops (478 -> 491), 12 disclosed part deltas, batteries re-pinned
(F121 125/125). The cut law is unchanged and now proven on the detector's
false-negative class too: adjudicate from the printed page, never from the
soup's own shape.

## The F121/F123 r2-consumed closure (F124)

**What happened.** Both chemistry exporter-disclosures of record went stale by
v2 consumption — the F121 567-part group-stem census (consumed by the v2
companion #486) and the F123 12-part stem-figure census (consumed by #499,
12:28:33Z). The shared official-export-gates pick (the F115 lane-aware LATEST)
would have handed the stale F123 file to the next scripts/**-triggered run —
the same wave-consumption race the F119 wave retired for itself.

**The eyes-on of record (the gate's own law — regenerate only after eyeballing
every class).** All numbers re-proven at the of-record cut in this wave's run:
fresh census 0; the 567-part restore set re-derived independently from the
corpus groups and set-equal to the F121 census both ways; 567/567 per-pid
byte-equality (v2 == rebuilt); G-E7 on the served bundle (567 served / 48 keys
/ 46 cuts / 0 splice-guards); verdict classes 528 mechanical / 35 drop-tail /
2 dropSpan+dropTail / 1 replace / 1 dropSpan — with per-class rendered-stem
samples eyeballed (the cuts remove exactly the soup the crop of record serves).

**The fix (the F115 convention).** r2-consumed twins for both waves, empty
census, byte-identical to the F119 twin form; originals untouched; the pick
lands on the F123 twin -> reproducibility no-op mode. The F123 twin is a
cross-lane closure disclosed here — the stemfig lane's artifacts are untouched.

## The part-level soup pass (T-OEQ-PARTSOUP-1, F125)

The F123 stem-figure pass left exactly one residual on its books: the 1CR
8(b)(i) printed plotting grid's axis block, flattened into the PART's OWN
problem_md — a layer no prior machinery reached (group stems F121, stem
figures F123; a part's own text had no key space). F125 closes it: the
part-level key space `Q<n>.<g>(<i>)` joins STEM-RESTORE.json under the same
cut law, the serving crop was re-cut FIRST (the converter-era auto-crop had
clipped the printed y-axis title — the cut removes only what the crop serves),
and one part verdict adjudicates the axis block to a served crop. Exporter v6
mirrors the F121 cut law part-level (the group path byte-identical), G-E7 now
covers both spaces, and the F121 battery carries 24 new checks including the
live serving pin. The 2019-06 slice is zero at both layers; the machinery is
generic for any future slice.

## The post-F122 rider discharge (T-OEQ-MATHSB-SERVE-1 run-034, F126)

**What future agents need to know.** The rider law works: every plane-touching
wave since run-023 declared its corpus riders and the law held them until the
next converter run. F122 retired the accumulated pre-F122 class (corpus :=
f7a8c687, byte-no-op proven); run-034 discharged the first post-F122 class the
same way, at a scale two orders of magnitude smaller (42 fields vs 2,657)
because the debt no longer accumulates — it rides the very next converter run.
The 15 unpinned rider fields JOINED the synced-fields ledger at discharge: the
ledger is the growing set of fields whose corpus value IS the plane value, and
the G-E7 in-run gate re-proves every one of them per converter run (2,684 and
counting). The 7 drift rows are the lesson worth keeping: a rider pid's corpus
side can carry transform-reconciled classes (furniture trailers the exporter
strips, raw stems the exporter splices) that F122 never pinned — the discharge
writes the plane value and the class retires into the ledger, so the next
converter run needs no transform reconciliation for them at all.

**Cross-lane closure riding this wave (the F124 convention re-applied).** The
PR's official-export-gates red exposed the F124 race RE-OCCURRING on F125: the
v2 companion consumed the part-soup sync (fresh chemistry census 0) while the
F125 disclosure still filed 1 part — first-hand A/B-proven on pristine main
bfcb09ad (same failure) before any fix. The r2-consumed twin
2026-10-31-f125-part-soup-4ch1.r2-consumed.json is filed byte-identical to the
F124 twin form; the original F125 disclosure stays the wave's history of
record; the exporter returns to reproducibility no-op mode and the F-187
verify passes at the discharged cut. The corpus-gates graph failure
(1,694 c11.4/c11.6 anchor failures after 7343e125 deleted the Chemistry IGCSE
Revision Notes directory) is likewise PRE-EXISTING at main tip — proven
byte-identical on pristine main — and belongs to the notes-lane's repair
scope, NOT this wave's.
## The corpus rider discharge of the GFM era (T-OEQ-MATHSB-SERVE-1 run-039, F130)

- The 2026-10-31/11-01 serving waves (runs 035/036/037 table->GFM tranches; run-038 printed-figure wiring; RN-DEBRIS-7 joined-run splits) wrote the PLANE only — the corpus rider class re-accrued and is discharged here wholesale: corpus := plane of record 817674ccd6d33f37, derived from the 5-commit plane history (236 field writes / 136 pids / 64 sets; attribution byte-exact vs every accrual line of record). Assets wired to emission-exactness including run-038's 33 attachments whose PR #278 PNGs had existed unwired since 656ad81; PNG census includes TEXT references (F114-frozen inline URLs — the class an assets-only census would 404); 54 deletions; battery 2,790/2,790; exporter census 0 delta pids; staged == served plane BYTE-EXACT; determinism x2. See scripts/exporter-disclosures/2026-11-02-run039-corpus-rider-discharge.json.

## The 4PH1 corpus back-sync + questions.md regen (T-OEQ-PHYS-FORMAT-1 run-006, F127)

The RESOURCES BACK-SYNC LAW discharge for the physics lane (the maths-B F122
twin): the v2 serving plane (official-papers.json, 55 official sets) carried five
runs of format restorations (run-001 KaTeX tranche-1, run-002 S1 superscript
restore, run-003 KaTeX re-pass, run-004 eyes-on page-evidence wave, run-005
human page-read) while the corpus of record stayed pre-restoration — the
presentation-stale debt every run receipt disclosed ("regen rides the next
converter run"). The operator ordered the regen (trace 1a190e0aa0abae3d).

Shape (the F114 reconcile-to-plane law at physics scale): corpus field := the
served plane value per field — 339 pids / 766 field writes / 54 slices
(164 problem_md, 301 solution_md, 301 mark_points[0], the solution/mp0 mirror
law byte-preserved). Every problem_md write is a WRAP DECOMPOSITION: the
exporter-emitted question-stem prefix and appended asset-figure suffix are
derived per-part from the exporter's own machinery (a sentinel probe), never
guessed, and subtracted — so the corpus keeps the converter's own field
semantics (stem in stem_md, part text in problem_md) rather than the fold
state. 7 parts carried restorations INSIDE the emitted stem prose: their
stem_md is synced to the restored stem region (prefix minus separator), each
accepted only when the of-record rebuild round-trips the plane value
byte-exactly. Closure proof: the exporter re-run over the back-synced corpus
is a G-E1 byte-level NO-OP against the plane of record (55/55 slices, 0
deltas); questions.md re-rendered with the of-record renderer (the regen:
renders went 0 -> 117 $-segments, 1 -> 129 superscript-restoration hits, the
run-005 nuclear-decay line served verbatim; untouched slices byte-identical;
double-render determinism proven; synced stems render exactly once).

The current exporter law (F121/F123/F125 post-date the no-op proof) emits the
group-stem serving class the physics plane does not serve yet: the standing
evolution census (421 pids) is disclosed as
exporter-disclosures/2026-10-31-f127-groupstem-evolution-4ph1-standing.json —
a record of the physics twin of the F121 serving decision, PENDING the
operator's ruling, not executed by this wave. Zero-network battery B1-B7
(766 C-law pins + ledger grammar + G-E2 corpus sums + render determinism +
the nuclear-line pin + negative control) is CI-enforced.

Future 4PH1 hand-repairs: land on the corpus first (or re-run this wave's
shape); the questions.md regen now rides every corpus wave by construction.

## The F121-groupstem physics serving wave (T-OEQ-PHYS-FORMAT-1 run-007, F128)

The operator's ruling on the standing F127 disclosure ("F121-groupstem", trace
1a19135ba51a454d): the physics twin of the chemistry F121 serving decision is
EXECUTED. The v2 plane of record (official-papers.json, PR #548 squash-merged
7e5733ba) learned all 421 question-group intros under the exporter of record's
current law — every write a verified single insertion of the cleaned group
stem + blank-line join into the group's FIRST part's problemMd (318
end-prepends + 103 mid-insertions after served question stems, print order
preserved: stem -> group intro -> part text), problemMd-only (problemMd-masked
leaf identity 55/55), every group intro $-free/PUA-free plain prose, sha256
06d1848f... -> f0945d29.... The class is purely mechanical: STEM-RESTORE
carries ZERO 4PH1 keys (no ledgered dropSpan/replace cuts, no declared group
figures, no part-level cuts; G-E7 groups=421 / served=421 / splice=0 — no
physics group stem had ever been served). Closure at both laws: the
r2-proof-era exporter (438aacb6) re-export stays a byte-level no-op vs the
PRE-serve plane, and the current-law re-export is a byte-level no-op vs the
POST-serve plane (G-E1 no-op + G-E1b 55/55 + G-E2 + G-E3 + G-E4 passthrough
2,057,977 B + G-E6 + G-E7 421/421 in-run). The corpus of record is UNCHANGED
by this wave — a plane-side serve: the manifest importSource.ref stays
main@8f6a6a80 (G-E5 55/55 at the same cut) with the F128 stamp paragraph
prepended v2-side; questions.json untouched (zero offp_ ids).

Bookkeeping here: the f127 standing disclosure retires by consumption — its
r2-consumed twin (the empty-census form, the F115 convention) files beside it;
the zero-network group-stem battery (B0-B5: the 421 C-law pins + the fresh
G-E7 physics accounting + pin grammar + character laws + the mutation negative
control) is CI-enforced as scripts/official_examq_phys_groupstem_tests.py +
scripts/oeq_phys_groupstem_pins.json. Hygiene riding this section (disclosed):
the stray git conflict-marker line at the F127 section tail (a leaked
union-resolution fragment from the F126/F127 rebase race run-006 disclosed)
is removed, and the f126-named disclosure path refs are corrected to the
f127-named file of record.

## The G9 all-papers audit + the validator 0.6/0.7 wave + the v4 contract (T-OEQ-G9-PAPERS-1, F129)

The operator's order of record ("check all the papers … look for issues,
critically", trace 1a19594682b002bd) executed as a full-breadth G9 rendered
audit: EVERY official paper of the three ADR-037 lanes — **175 paper surfaces**
(chemistry 54, physics 55, maths-B 66) — driven through the real syllabai-v2
hub, then the frozen benchmark contract RE-DERIVED at that breadth as
**benchmark_version 4**. Deployment identity settled before the probe
(commit-status API): the sweep window served v2 `d7b199d35b52` (Vercel success
2026-11-01T04:54:08Z) with the three official-papers.json bundles byte-identical
across that sha, v2 main and the audit checkout (chem `135ca487…`, phys
`f0945d29…` — the F128 stamp — maths `801474a7…`); receipts carry
`deployment-identity.json`. The leg of record is the local runtime
(`syllabai-v2-local-runtime`, the README runbook — production app code, not a
mock); the production surface adds a 0.7 vercel spot (3/3 PASS, including the
operator-cited `june-2026-4ch1-1c` route) at the spot-time sha `31028458b111`
where the chemistry/physics bundles are still byte-identical and the maths-B
bundle has moved to `6b6ba879…` under another lane's wave — recorded, not
consumed here.

Three committed sweeps, every FAIL probed to classification before any fix
landed (fail-closed; nothing silenced):

- **run0 (validator 0.5 of record, audit case set r0):** 135 PASS / 40 FAIL.
  All 40 verified as validator-at-breadth defects, none learner-surface
  defects: 39 solution-modal truncation false-FAILs (0.5 sliced
  `body.innerText` at 20000 chars; the View-answer modal is a DOM-tail portal
  — `chemistry-1c-2019-06`'s modal text sits at body index 21918 of 22599,
  verbatim-present), 1 MCQ feedback mispick (`physics-1pr-2020-06`: the 2(c)
  stem carries a "Correct (tick)" table header that matched the `/Correct/`
  filter before the real feedback paragraph, while the marking styles proved
  applied), and the interaction hydration class (pre-hydration click → no-op
  submit) reproduced in calibration.
- **run1 (validator 0.6 — FIX-1 full-text modal probe, FIX-2 interaction
  retry/hydration gate, FIX-3 deterministic feedback-prefix filter):** 149
  PASS / 26 FAIL. `solution-fail-classification.json` files the direct probe
  of every residual: 13 raw-present in the View-answer modal (surface-choice
  artifacts), 13 unrenderable frozen forms (2 markdown list-item heads, 8
  squashed-MS-debris partials, 3 MS-debris absents). Zero learner-surface
  content defects.
- **run2 (validator 0.7 — FIX-5 either-surface solution law + the F129 census
  checks; benchmark v4):** rendered leg **175/175 case PASS, 3058/3058 checks
  PASS, zero FAIL/REVIEW/NOT_RUN**; static-bundles leg (g9-static-check/0.3,
  unchanged of record) **175/175 PASS** over the v4 contract. The corpus leg
  is not run in this wave (no resources checkout in the audit environment) —
  no OVERALL aggregate is claimed, exactly per the F105 law.

The v4 contract (`benchmark/cases.json`, casegen of record bumped to v4):
every official paper topic of the three lanes is a frozen case (the static
175-entry CASE_DEFS list), each case additionally freezing the 0.7 census
expectations (ordered `question_ids`, exact `content_imgs_inlined`, exact
`mcq_options_total`, `marks-meta-strict`). FIX-4 rides the derivation: the
solution-fact picker refuses markdown list-marker heads and mark-scheme debris
(M1/A1/cao/oe/…, `;;;`, Allow/Condone/Ignore verbs) — a paper whose
solutionMd carries no clean prose freezes NO solution fact and runs the honest
reveal-presence path, never a snippet the surface cannot render verbatim.
Double derivation over the bundles of record is byte-identical
(`casegen-determinism.receipt.json`, sha256 `8ca2b2deebec3448…`).

Validator fix ledger (all receipted, none silent): FIX-1..3 (0.6, runner),
FIX-4 (0.7, casegen), FIX-5 (0.7, runner either-surface) — each documented in
the runner/casegen headers and the benchmark README evidence tables with the
run that surfaced it.

Receipts of record: `benchmark/receipts/2026-11-01-run0/` (discovery),
`2026-11-01-run1/` (+classification), `2026-11-01-run2/` (leg of record:
rendered + static-bundles + determinism + identity + 175 DOM audits + 175
post-interaction screenshots + the vercel spot).

## The canonical solution contract (T-OEQ-SOLUTION-CONTRACT-1, F-SC1)

The operator contract (upload/message.txt, S1–S16) is unambiguous: the
learner-facing `solution_md` must always be the genuine SyllabAI-authored
teaching explanation; the official mark scheme remains the authoritative
GRADING evidence and is preserved independently and traceably; the two are
never confused, never replaced by each other. `SOLUTION-CONTRACT.md` is the
ratified law of record (S-L1..S-L6); where older prose conflicts, that file
wins for solution fields.

Implementation of record (this branch, `t-oeq-solution-contract-1/run-001`):

- **Schema 0.3 (additive, backward-compatible)** — `solution_md` (teaching
  only), `solution_status` (`authored_verified | missing | blocked |
  pending_review`), `solution_provenance` (authorship/creation_method/
  source_references/review record/validation_version),
  `official_mark_scheme.text_md` (the relocated verbatim block + source
  reference + extraction method + transcription status + correction history).
- **Migration** (`scripts/official_examq_solution_migrate.py`, receipt
  `Official-ExamQuestion/census/SOLUTION-MIGRATION-RECEIPT.json`) — 175
  topic.json files, every pre-migration solution_md byte preserved (S-L4):
  receipts of record reconcile at relocated 4,689 + authored 2,607 +
  preserved_pending 2 + already_absent 6 = 7,304 parts; re-run is a no-op
  (verified: dry-run over the whole corpus reports 175/175 already-0.3,
  0 would-migrate, 0 unexpected schemas).
- **Authorship census** (`scripts/official_examq_solution_census.py`) —
  syllabai_authored_verified 2,607 (all chemistry linked parts, the reviewed
  SOLUTION-ENRICH layer verified fail-closed by enrich-verify V1–V7);
  official_ms_verbatim 0 (relocated); official_ms_adapted 0;
  generated_unreviewed 2 (the disclosed backsync preservations, honestly
  `pending_review`, never promoted); missing 4,695 (physics 2,252 of 2,254
  linked + maths-B 2,443 incl. 57 unlinked); ambiguous 0; other 0. Coverage
  is NOT invented — physics and maths-B authored waves are the disclosed
  follow-up, and the migration law (S-L5) forbids padding the gap.
- **Gates** — G7 rebuilt as the solution-contract gate (converter v0.34.0);
  G8 is now the authored-coverage & readiness audit
  (`G8-SOLUTION-AUDIT.{json,md}`: chemistry SERVING-READY, physics/maths-B
  NOT — the verdict is honest, not a gate-wash); G9 extended (served
  solutionMd == authored source of record, `solutionStatus` present, missing
  → null never MS text).
- **Exporter** (`official_examq_export_hub.py`) — precedence law enforced
  (authored_verified → authored solutionMd; everything else → null +
  `solutionStatus`; 0.2 corpora keep the F-W20-3 bridge) and the S-L1
  masquerade refusal FAIL-CLOSED at the emitted string
  (`export_masquerade_refusal`, containment ≥0.95 vs the part's own
  `official_mark_scheme.text_md` refused) — the run-001 addendum: the
  refusal was present as a comment but not wired; it is now enforced and
  battery-tested (L7).
- **Verification evidence (2026-11-14, this checkout)** — solution-contract
  battery 21/21 PASS (module laws incl. verbatim/adapted masquerade +
  factual-overlap positive + provenance/status/sum/identity negatives;
  corpus shape 7,304 parts / 7,298 evidence blocks / 0 bad; corpus-wide
  masquerade scan 0; mark_points sum law 0 violations; chemistry 2,607/2,607
  authored anchors; receipt reconciliation; exporter mirror); G8 audit
  re-run byte-stable (modulo generated_utc); census re-run reproduces the
  class counts exactly; exporter of record re-run against the REAL v2 main
  bundles of record with the disclosure of record: G-E1 2,607 deltas match
  the disclosed wave census exactly, G-E2..G-E7 green, G-SC serving law ok
  on 2,607 parts, self-test 4/4 seeds refused; G9 static-bundles leg PASS
  locally on the contract export (benchmark v4 contract,
  (committed at
  `benchmark/receipts/2026-11-14-run0/g9-static-bundles.receipt.json`).
- **Honest NOT_RUN / remaining** — the G9 RENDERED leg post-contract (needs
  the deployed syllabai-v2 renderer) is NOT_RUN and is never counted as a
  pass (F105 law); the physics (2,252) and maths-B (2,443, incl. 57 unlinked)
  authored waves are the disclosed follow-up work — until they land, those
  lanes serve honest `missing` states, not fabricated explanations; the
  hub-bundle re-export for physics/maths-B planes rides their next waves.

## 2026-11-15 — F-IAL-3 (Wave F, RUN-006): the 2019-10 remedy — the blank-page misclassification corrected, the part-marker padding law; 27/27 GREEN

**F-IAL-3 (misdiagnosis of record, corrected in Wave F)**: the Wave-D/E G1
label "2019-10 F41 image-only pages 8+27" was wrong twice over. The Wave-F
investigation (150/300dpi F48 renders of record + tesseract OCR cross-check +
mark-scheme corroboration, `ial-physics-19/evidence/wave-f/`) established:
(1) pages 8/17/27 are the paper's own PRINTED BLANK PAGES — they print
"BLANK PAGE" + page furniture; no content was ever rasterized there, so the
prescribed OCR source-layer remedy had no target; and (2) the real defect was
2019-10 13(b): the rulegen's positional reconstruction emits the QoWC marker
as `*(  b )` (the staged layout spaces sit inside the reconstructed parens;
the star is the PDF-side recovery), the L1_RE part-marker law refused the
inner padding, and the 6-mark QoWC part was swallowed into part (a)'s
problem_md — the census read 5/11. Converter v0.37.0 laws of record: the
part-marker inner-padding law (L1_RE tolerates `'(  b )'` — the same
stray-padding class the MS side acknowledged via pdftotext `'(a )'` shapes)
and the printed blank-page census law (G1 `blank_pages` disclosure, excluded
from image-only/defect attribution; 24 of 27 slices carry printed blanks).
Result of record: the full 27-slice tranche re-ran GREEN (G0–G7, NC 9/9,
G3 keyed); Q13 = (a) 5 + (b) 6 = 11 with the MS-parity numbers (33 m s⁻¹,
28°, 92 m, 4.5 m) corroborated against the mark scheme's example calculation;
13(b) honestly unmatched + review-queued (the 2019-06 16(c) QoWC precedent);
the 26 previously-green slices moved by disclosed deltas only (zero content
drift); the repair table's rules content byte-identical. Carried correction:
the Wave-E receipt's `parts_served: 908` was the ALL-27 total (including the
RED slice's 31 parts), not the 26-green figure it claimed (877); the Wave-F
census of record is 909 parts across 27 green slices.

## 2026-11-14 — F-IAL-1: the IAL Physics lane (T-OEQ-IAL-PHYSICS-1) — Wave D executed; the Wave-B/C rebuild disclosed

Lane of record: `Official-ExamQuestion/ial-physics-19/` (Edexcel IAL Physics 2018
spec, WPH11 Unit 1), landed on the solution-contract base (schema 0.3, honest
`missing`). DISCLOSURE OF RECORD: the RUN-001 lane landing and the approved
Wave-B (broken-symbol evidence pack) / Wave-C (MCQ classifier calibration)
outputs were lost in the 2026-11-14 sandbox recycle before any commit — the
staging layers and the governance survived, the lane content did not. Wave D
re-derived the whole chain from the byte-identical staging (G0 sha256 vs the
archive manifests) and re-executed it with the full gate battery; the rebuild
is disclosed here and in the run receipts (RUN-002/003/004).

- **RUN-002 (Wave B rebuild)**: `scripts/official_examq_wph11_rulegen.py` —
  the F48 evidence chain (pilot renders pp2-4/pp16/pp25 + 2019/2020 tranche
  renders + physics-formula apposition: Stokes 6πηrv, ΣF=ma, ΔW=FΔs,
  F=0.45ρAv², strain ε=Δx/x, the printed suvat law s=(u+v)t/2, the 2020-06
  radical-option render '√75g − √30g') → the F52 sha1-guarded repair table
  (keys = exact staged filenames under the staging_prefixed law; 341 rules
  across 17 QP layers + the radical-row restorations). Pilot G1 80/80
  parts-sum GREEN; G2-D 30/30 parts ≥0.95 5-gram `extracted`.
- **RUN-003 (Wave C rebuild, F-IAL-4)**: the Section A MCQ laws (article-A
  stems, bare labels, strict label strips, fraction stacks, inverted
  positives, the QoWC-asterisk markers) → the pilot G3 10/10 DETECTED AND
  KEYED; negative controls N1-N9 9/9 DETECTED (the N4/N5 target-selection fix:
  the paraphrase law needs ≥104-word blocks; honest inapplicable otherwise).
- **RUN-004 (Wave D)**: the 27-slice tranche — **14 GREEN** (G0-G7 all PASS,
  NC 9/9, G3 10/10 keyed on every green slice), **1 RED** (2019-10: F41
  image-only pages 8+27 — Q13 Σ 5/11; OCR-layer remedy queued), **12
  fail-closed** to the render-adjudication queue (the polysemous cid-0x1F
  class beyond the evidenced contexts, deep-column table fragments, the 01A
  doubled-page census, the manifest-defective None slice). Fail-closed = the
  converter refuses to serve an unadjudicated layer; nothing silent.
- Artifacts of record: `Official-ExamQuestion/ial-physics-19/LANE-STATUS.md`
  (the disclosure + open-work list), the per-slice validation-reports under
  `ial-physics-19/<series>/WPH11-01/`, the repair table
  `scripts/official_examq_text_repairs.json` (WPH11 file keys), the generator
  `scripts/official_examq_wph11_rulegen.py` + the batch driver
  `scripts/official_examq_wph11_wave_d_batch.py` (the P1 law: committed,
  re-runnable, receipted), converter v0.35.0 (CHANGELOG above).
- Author does not self-merge: the lane sits on task branch
  `t-oeq-ial-physics-1/wave-d` for operator review; PR materials in the wave
  dossier (`download/ial-physics-lane/`).

## 2026-11-15 — F-IAL-2: the N-control selector free-variable defect (Wave E corrected) + F-IAL-1 Wave E (RUN-005): the render-adjudication queue cleared

**F-IAL-2 (defect of record, corrected in Wave E)**: the N-family control
target selectors were written `next(p for q in nc["questions"] for pp in
q["parts"] if <predicate on pp>)` — the yield expression `p` is a FREE
VARIABLE (the enclosing main() scope's last loop binding — concretely, the
final part of the G7 census), not the predicate-matched part. Consequences of
record: (a) the N4/N6/N7/N9 controls validated the WRONG part (their verdicts
were coincidentally DETECTED because the laws fail for any part, but the
control targets of record were mislabeled); (b) the N8 control mutated the
SERVED topic (its selector returned the original topic's part object while the
control intended the deep copy) — `_t8["mark_points"][0]["marks"] += 1`
poisoned `topic.json`/`questions.md` AFTER the gates evaluated, so every
Wave-D-committed slice shipped with exactly one corrupted mark_point (the last
part: +1 mark, e.g. 2023-01 18(b) 4 vs part marks 3 — 15 slices × 1 part,
censused exactly in the Wave-E review). Wave E corrections of record: all five
selectors (N4/N6/N7/N8/N9) yield the matched part; a **post-control corpus
integrity re-check** re-evaluates the sum law after the controls and aborts
before the dump (fail-closed against any future control side-effect); the
landed layer was re-derived from the unchanged staging and the 15 corrupted
mark_points are corrected to the true values. The corruption never reached a
learner surface (no export consumed the Wave-D lane corpus).

**Wave E (RUN-005)**: the 12-slice render-adjudication queue cleared GREEN —
26/27 slices GREEN end-to-end (G0–G7 all PASS, NC 9/9 DETECTED, G3 keyed),
1 honest RED (2019-10, OCR remedy queued). Evidence and laws of record:

- **Per-line render adjudication** (`RENDER_ADJUDICATED` in the rulegen;
  explicit / byte-map / suppress forms, sha1-guarded per the F52 rules diff):
  the 2024+ SymbolMT subsets are re-encoded per document — the same cid
  carries different truths per slice (0x1F = '−' 2025-10, '°' 2024-10,
  '×' 2026-06 p5, '=' 2026-06 p8, 'Δ' 01A formula sheet) and within one slice
  per line (2024-06 Q6: '−' B / '+' C / '−' D — the render is the only
  separator). 18 renders of record committed under
  `ial-physics-19/evidence/wave-e/`; the 2026-01:01A density fractions carry
  VECTOR-DRAWN digits (invisible to pdftotext AND pdfplumber) transcribed
  eyes-on from the 300dpi render, disclosed per rule.
- **The 01A Answer-Book apparatus law**: every question's footer prints twice
  (question page + the answer-recording apparatus — the Section A checkbox
  grid and the Section B write-in blocks); the first occurrence is the
  question of record, the apparatus blocks blank out of the assembly layer;
  render of record `2025-10-01A_p19_answer-grid.png`. Before the law the 01A
  census doubled (38 questions, Σ 160/80).
- **The 01A part-marker law**: the question pages repeat the question number
  in every part marker ('13 (a) (i)' for '(a)(i)'; the QoWC shape '*16 (b)')
  — normalized for the part parser (22-23 lines per slice).
- **The WPH11 MCQ law**: an MCQ part prints exactly A–D; partial label runs
  are the table-rows class (2026-06 16(b): the three-row beam table) and
  demote to structured with an edits[] disclosure.
- **The manifest fallback law**: schema-v1 manifests without
  series.normalized fall back to series.type (the specimen slice), disclosed
  in G0; the output dir resolves via `dir_series_override` (`specimen/`); the
  slice's missing MS text staging was prepared (pdftotext -layout from its
  pinned ms.pdf — the law of the other 26 slices).
- Repair table of record: 765 rules (413 WPH11 across 27 staged files + 352
  maths-B legacy, byte-unchanged), sha256 `55c4a852…`. Converter v0.36.0.
- Reproducibility: the 15 Wave-D-landed slices re-run byte-stable under
  v0.36.0 (238 files identical + 30 timestamp-only + 0 drift) modulo the
  F-IAL-2 corrections; the 12 queue slices re-run GREEN with NC 9/9.
- Artifacts: `LANE-STATUS.md` (Wave E verdict + open work), the Wave-E batch
  driver `scripts/official_examq_wph11_wave_e_batch.py`, the evidence dir,
  per-slice validation reports (queue slices), converter CHANGELOG v0.36.0.
- Author does not self-merge: the lane sits on task branch
  `t-oeq-ial-physics-1/wave-e` for operator review; PR materials in the wave
  dossier (`download/ial-physics-lane/wave-e/`).

## 2026-11-26 — F-IAL-5 (Wave AH, RUN-036): the G6 spec-point registry join — the vacuous-posture defect corrected, the 151-code closed vocabulary live

**F-IAL-5 (posture defect of record, corrected in Wave AH)**: since Wave D
the wph11 SPECS entry carried `spec_resolution=False` — the 2026-11-14
environment recycle had removed the staged registry, so G6 ran VACUOUS
('(0 codes)') with a documented gap across the whole Wave-D..AG chain. The
defect class is the staged-copy dependency itself (the F15 fallback was the
only registry path and the recycle wiped it), so the correction is
structural:

- **The registry of record is the repo's own tracked tree**
  (`SME-ExamQuestion/ial-physics-19/spec_point_resolution.json`, blob
  `56b3c64e`, in the ODB since the Wave-F-era checkout, excluded from the
  worktree by the sparse-checkout patterns
  `.github`/`Official-ExamQuestion`/`scripts`) — materialized single-file
  from the tracked blob, byte-identical (sha256 `5f920035…`, 132,400 bytes)
  to the re-staged F15 fallback `upload/spc-resolution.json`; 151 unique
  resolved codes of 265 ids / 209 resolved / 56 unresolved-by-design (the
  registry's own no-guess allowlist note: parts whose ids are all unresolved
  stay uncoded by design), schema `syllabai.sme-spec-point-resolution/1.0`,
  upstream SyllabAI/syllabai-resources, unchanged since INCIDENT-RESTORE-1
  2026-10-19; validation disclosure carried as-is (AI_VALIDATED
  operator-delegated chain; HUMAN_VALIDATED reserved for human review).
- **The posture flip** (`spec_resolution=True`, converter v0.38.0): G6
  NON-vacuous — the 151-code closed vocabulary guards every emitted code,
  out-of-registry fail-closed to registry-gap-review exactly like the
  chemistry/4PH1 lanes; the N3 fake-spec-code control now exercises the live
  membership check (4PH1-9.99 refused, registry empty set → live set).
- **The lane emits ZERO codes** — no seeds, no staged wph11 spec-labels;
  spec_tagging honest of record tagged:0 / pending_llm:909 — nothing
  invented; the spec-labels wave (per-part tagging of the 909 parts,
  following the IGCSE pattern) remains open work.
- **Full 27-slice tranche re-run** under the Wave-AG explicit-mount driver
  of record (batched foreground): 27/27 GREEN, G6 27/27 PASS '(151 codes)',
  zero violations, NC 9/9 per slice, review queues unchanged, authored
  909/909 unchanged; the worktree delta census machine-classified
  leaf-by-leaf — every delta a disclosed class (generated_utc family;
  generator stamp v0.37.0→v0.38.0; G6 summary '(0 codes)'→'(151 codes)';
  text_repairs table_sha256 moving with the rules table's wave_meta run
  timestamps — rules content byte-identical at 765 rules). Zero content
  drift.
- Artifacts: converter CHANGELOG v0.38.0, LANE-STATUS Wave AH verdict +
  open work item 1 (registry join DONE, spec-labels wave remains),
  `download/ial-physics-lane/wave-ah-g6-join/` (slice matrix 27 rows +
  RUN-036 receipt), chain bundle of record
  `lane-chain-waveah-live-<tip>.bundle`.
- Author does not self-merge: the lane sits on task branch
  `t-oeq-ial-physics-1/wave-ah` for operator review; PR materials in the
  wave dossier (`download/ial-physics-lane/wave-ah-g6-join/`).


## 2026-11-26 — F-IAL-6 (Wave AI, RUN-037): the spec-labels wave — the lane's first per-part spec codes, 75/909 tagged with 96 codes, nothing invented; the upstream Density→105 name-fragment false friend defended lane-side by the unit law

**F-IAL-6 (upstream join defect of record, defended lane-side)**: the
upstream resolver's `S1_name_match` mapped the SME spec point **'Density'**
(`spcpt_Z7rxw4cRym4D2YFy`) to `IAL_PHYSICS:105` 'understand and use the
terms magnetic flux density B, flux φ and flux linkage Nφ' (unit 4, score
0.6675) — the token 'density' matching the flux-density statement's tail.
Had the wave trusted the resolution blindly, unit-4 content would have been
served as the tag of unit-1 WPH11 parts (2022-01 15(a) brass-cylinder
floating, 2021-06 18(b), 2021-06 Q2). The registry of record is
upstream-validated (AI_VALIDATED carried as-is) and is NOT edited here; the
correction is structural and lane-side:

- **The unit law (wave gate d)**: a code whose registry unit attribution is
  KNOWN and ≠ 1 is structurally impossible on a WPH11 (unit-1 Mechanics &
  Materials) paper — dropped per-code with disclosure. 69 of the 151
  registry codes carry a known unit upstream; only 105 was hit by this
  wave (3 emissions dropped). Codes with no upstream unit attribution are
  allowed (absence of attribution is not evidence against; wording
  spot-checks govern: 5 vector resolution, 9 terminal velocity, 14 momentum,
  25 Stokes' law, 29 limit of proportionality — all unit-1 statements).
- **The join law of record** (the spec-labels wave, IGCSE pattern): codes
  come EXCLUSIVELY from the SME harvest's own part-level spec_point_ids,
  joined by source-paper provenance ((series(date), paper WPH11/01,
  question_number, question_part) exact vs the official part_number) with
  mark equality and a content-agreement check (official part text, answer
  furniture stripped, contained in the SME md OR token Jaccard ≥ 0.3 — the
  eyes-on adjudication showed the low-overlap class is stem-context
  asymmetry: the official extracted problem_md is a substring of the SME
  md, which carries the full stem), resolved via the SME registry of record
  (blob `56b3c64e`, sha256 `5f920035…`, the same 151-code closed vocabulary
  G6 guards). Delivery: `syllabai.spec-labels/0.1` wave files
  (`wph11-2021-06.json`, `wph11-2021-10.json`, `wph11-2022-01.json`) under
  `Official-ExamQuestion/spec-labels/`, consumed by the converter's
  spec-tag block unchanged (v0.38.0); G6 re-validates membership.
- **The fail-closed tail is honest (nothing invented)**: tagged 75 / 909
  parts, 96 codes, lane-total pending_llm 834, no_spec_point 0. The tail:
  12 SME parts whose official part is sub-split beyond the SME letter
  (SME 'a' vs official 'N(a)(i)') stay pending-llm — per-part attribution
  cannot be pinned; the codes they would have carried are listed in the
  join report, NOT applied. 1 part carries a mixed id set (resolved code
  9 emitted; the unresolved id uncoded per the registry's no-guess
  allowlist). 24 of 27 slices have no WPH11/01 SME citations at all (the
  harvest cites WPH12..WPH16 for the other-unit topics; undated citations
  cannot join — fail-closed). The SME harvest's 88 WPH11/01-citing parts
  are exactly accounted: 76 exact-match candidates → 75 tagged (1 lost to
  the unit law) + 12 sub-split... i.e. 76 = 75 tagged + 1 unit-dropped;
  88 = 76 exact + 12 sub-split.
- **The tranche of record**: full 27-slice re-run under the Wave-AG
  explicit-mount driver (batched foreground) — 27/27 GREEN, G6 27/27 PASS
  zero violations, NC 9/9 per slice, review queues unchanged, authored
  909/909; the worktree delta census machine-classified leaf-by-leaf with
  zero undisclosed deltas and questions.md content unchanged on all 27
  slices; rules content byte-identical at 765 rules (wave_meta timestamps
  only). Join report + slice matrix of record:
  `download/ial-physics-lane/wave-ai-spec-labels/` (join-report.json carries
  per-part evidence: SME part id, source-paper citation, ids, codes,
  content check); the builder of record `wave_ai_spec_labels_build.py`
  (workspace scripts, not tracked) re-runs the join deterministically from
  the tracked tree.
- Author does not self-merge: the lane sits on task branch
  `t-oeq-ial-physics-1/wave-ai` for operator review; PR materials in the
  wave dossier (`download/ial-physics-lane/wave-ai-spec-labels/`).

## 2026-11-26 — F-IAL-7 (Wave AJ, RUN-038): the G9 rendered-leg run — the WPH11 surface enters the benchmark contract (v5) and the serving export; the RUN-035 blockage map's three runnable blockers closed by governed extension; the rendered leg honestly NOT_RUN on the absent hub

- **The mapped item**: the operator's bare "Proceed" (Discord DM, trace
  `63ff2ddee00014c5dd52938e03bc02c9`, 2026-11-26T11:11:11Z) mapped 1:1 onto
  the repository's own next-item pointer per the RUN-037 receipt (open work:
  the G9 rendered leg, "runnable as its own run on the operator's go") —
  one item per go signal; the window opened REWOUND (the 24th strike, the
  seventh window in a row) and the standing bundle protocol
  (`scripts/rewind24_waveai_recovery.py`) restored main = `0eae63b8` (R0b
  direction law PASS; R1 bundle sha256 `074e2469…` MATCH; R2 verify OK;
  R3 fetch; R4 29 wave refs object-verified; R5 clean checkout; R6 ledger
  `8291fdeb…` MATCH + byte identity; R6b registry re-materialized
  `5f920035…` MATCH) with `verify_lane_green` 27/27 GREEN, 909/909 (R7)
  BEFORE the leg.
- **The exporter lane bootstrap** (`official_examq_export_hub.py`):
  `LANES["wph11"]` — the first official-only lane (no SME questions.json;
  the G-E4 passthrough is the honest empty bundle of record, 2 bytes);
  paper schedules of record (01 = 23 series + specimen; 01A = the three
  two-variant sessions); lane-scoped month labels (October) + the Specimen
  law + the IAL curriculum level; the G-E3 census constants of record =
  the authored-wave census (909 parts / 2,160 marks / 508 questions).
  All gates green: G-E5 27/27 staging topics = the declared data cut
  `main@0eae63b8…`; G-E3 27/27; G-E2 sum laws + spec-code shapes (75 parts
  carry registry codes, all strings); G-E1 the 909-part bootstrap census ==
  the disclosure of record exactly; G-E1b identity fields; G-E6 601 labels
  (349 one-level + 252 two-level, 308 path-less — the fail-closed null
  class); G-E7 93 group stems restored (0 splice-guarded, 0 cuts). The
  reproducibility re-run is a byte-level no-op. Export of record: 27 sets /
  508 questions / 909 parts / 868 markPoints / 183 crops / 28 honest stubs;
  manifest stamped to the data cut. The bootstrap disclosure of record:
  `download/ial-physics-lane/run-038/export/disclosure-new-census.json`
  (the bare-census shape the gate compares — {"new","gone","changed"}).
- **The reader entry** (`official_examq_g9_static_check.py`):
  `LANE_BY_SPEC` + `wph11 → ial-physics-19`, both spec-code maps + `WPH11`,
  `parse_topic_slug` admits the specimen series token, and a `--only` case
  filter joins (mirroring the render check's flag).
- **The benchmark contract v5** (`official_examq_g9_casegen.py`, the
  anti-gaming rule: BUMP + this LEDGER entry): the COMPLETE WPH11 case
  universe (27 cases from the staged export; 3 fact parts + 2 solution
  facts + label samples per case) + a `--spec` derivation filter; the 175
  v4 igcse cases carry verbatim (byte-identical, machine-asserted). The
  sentence-fallback hardening for the emphasis-marked authored-solution
  class (`**Answer: D.** …`) freezes only sentences that are verbatim
  substrings of the raw solutionMd (0 violations machine-checked) — never
  a snippet the surface cannot render.
- **The legs of record** (`benchmark/receipts/2026-11-26-run0/`):
  static-corpus 202/202 PASS live (the v5 contract at corpus head
  `0eae63b8`) with both anti-gaming controls DETECTED; static-bundles
  27/27 PASS at the WPH11 scope (the igcse bundle scope disclosed-blocked —
  the hub repo's bundles are absent here); rendered NOT_RUN (driven live,
  connection refused, its own law: "NOT_RUN is not PASS"); the overall
  gate REVIEW per F105. **The one remaining blocker: the syllabai-v2 hub
  app + content plane in the environment** (odb-verified absent at the
  tip). The lane census is unchanged: 27/27 GREEN, 909/909, zero corpus
  deltas — the wave touches only the serving/benchmark layer + docs.
- Author does not self-merge: the lane sits on task branch
  `t-oeq-ial-physics-1/wave-aj` for operator review; artifacts in
  `download/ial-physics-lane/run-038/` + the receipts dir of record.


## 2026-11-26 — F-IAL-8 (Wave AK, RUN-039): the G9 rendered leg EXECUTED LIVE — the syllabai-v2 hub arrives, the WPH11 export is placed, the production app renders the lane surface 18/19 per case, the leg lands FAIL on the single crop-plane upstream-absence class, the F105 aggregate moves REVIEW → FAIL (new information)

- **The mapped item**: the operator's "Proceed" (Discord DM, trace
  `69597c8ef49f0d63516ec7ba4eeb10be`, 2026-11-26T16:07:59Z) mapped 1:1 onto
  the next-item pointer of record ("Say the word and that runs" — the
  rendered-leg sequence reported after the hub access step, itself mapped
  from the RUN-038 receipt's `next_operator_actions[1]` blocker). One item
  per go signal — nothing else executed.
- **The hub access (operator: "You have the PaT right. Access the
  syllabai-v2 repo", trace `02d6b14b323122e970d07a504fb4a9c3`)**: the
  access right proved live server-side; no local token material was
  handled; the clone of `main` @ `aa85a750` is clean at
  `work/syllabai-v2` (12,237 files, 1.3 GB).
- **The legs of record** (`benchmark/receipts/2026-11-26-run1/`):
  static-corpus **PASS 202/202** + both negative controls DETECTED;
  static-bundles **PASS 27/27** WPH11 scope of record + the hub-plane
  widening finding receipt (161/202 — the igcse drift class, 41 cases,
  upstream contract re-derivation item); rendered **FAIL** — 27/27 WPH11
  cases driven live, **18/19 required checks PASS per case**, failing
  union exactly `completeness:images-loaded` (the export's crop URLs 404
  at raw.githubusercontent — the authored corpus never pushed upstream;
  HTTP 404 proven). The F105 aggregate: **FAIL** ("blocked-by: leg
  rendered: FAIL") — the honest gate movement from RUN-038's REVIEW: the
  leg RAN this time; the gate now sees the surfaces.
- **The disclosed postures**: session = the hub's own self-issued e2e test
  session (the guided-walk mint; no production credential, no gate
  modification); build = compile-mode `next build` (the ~4.7k-page
  prerender phase exceeds the session cap; past-paper routes are Dynamic —
  on-demand SSR through the same production component tree);
  `DEMO_DATA_MODE=mock` per the .env.example local doctrine. The hub-side
  placement + the 14 box-law exemption entries are upstream-PR-able; the
  hub clone carries them uncommitted (the hub's own governance owns its
  PRs).
- **The lane census is unchanged**: 27/27 GREEN, authored 909/909, zero
  corpus deltas — the wave touches only receipts + docs.
- Author does not self-merge: the lane sits on task branch
  `t-oeq-ial-physics-1/wave-ak` for operator review; artifacts in
  `download/ial-physics-lane/run-039/` + the receipts dir of record.

## 2026-12-02 — F-IAL-9 (Wave AL, RUN-040): the igcse contract re-derives against the hub-main bundles of record (the RUN-039 widening finding's prescribed item) — benchmark v5 -> v6 BUMP, the 27 WPH11 cases carry byte-equal, static-bundles moves 161/202 -> 202/202 at the FULL scope, the corpus leg receipts the F131 export-lag class honestly (200/202), the aggregate stays FAIL (blocked-by: static-corpus + rendered) — new information, not a regression

- **The mapped item**: the operator's "proceed" (Discord DM, 2026-12-02)
  mapped 1:1 onto the next-item pointer of record (the RUN-039 status line's
  NEW item — the v5 igcse case expectations re-derive against the hub-main
  bundles of record). One item per go signal — nothing else executed.
- **Entry state**: the window opened REWOUND (strike #30) — the standing
  bundle protocol (`scripts/rewind28_waveak_recovery.py`) restored
  main = `f9f765d1` (31 wave refs, ledger `8291fdeb…` byte-identical,
  registry `5f920035…` MATCH) and `verify_lane_green` ran **27/27 GREEN,
  authored 909/909** BEFORE the leg.
- **The re-derivation (governed, deterministic)**: hub clone re-created
  (upstream main moved `aa85a750` -> `8ef5ae81`); the staged WPH11 export of
  record placed per the Wave-AK placement law (sha `f79c511d…` byte-verified);
  `official_examq_g9_casegen.py` full-scope at BENCHMARK_VERSION **6**. The
  delta of record (`run-040/derivation-diff.json`): **95/175 igcse cases
  re-derive differently** — 60 `solution_facts` (the igcse solutions gained
  the enriched "Answer: X —" verdict-head format, the same class the WPH11
  lane authors), 38-39 crop/figure counts, 3 `fact_parts`, 3
  `mcq_interaction`, 1 `part_labels`, 4 `crop_inline_gaps`; the 27 WPH11
  cases carry **byte-equal** (A2 machine-asserted — the staged export is
  unchanged); the widening's 41-case FAIL set is subsumed (every widening
  FAIL case re-derives to its current bundle truth).
- **The legs of record** (`benchmark/receipts/2026-12-02-run0/`):
  static-bundles **PASS 202/202 at the FULL scope** (the widening's
  disclosed-blocked scope, now runnable — the igcse drift class is CLOSED);
  static-corpus **200/202 PASS, 2 honest FAILs** — the F131 EXPORT-LAG class
  (upstream corpus commit `16bbd4e8`, 2026-11-17, promoted 1(a)(i-iii) /
  2(a)(i-iii) to multiple_choice and re-baselined the upstream benchmark
  mcq 1->4; the hub's chemistry bundles predate the promotion — the corpus
  is AHEAD of the bundles; the fix is the upstream hub re-export,
  operator-delegated); both anti-gaming negative controls DETECTED;
  rendered carries on the Wave-AK receipt of record (the WPH11 subset it
  covers is byte-equal in v6; the crop-404 class stands until the content
  PR). The F105 aggregate: **FAIL** (blocked-by: static-corpus + rendered) —
  the gate's honest posture; the lane census is unchanged (27/27 GREEN,
  authored 909/909, zero corpus deltas).

## 2026-12-02 — F-IAL-10 (Wave AM, RUN-041): the post-gate igcse rendered re-proof EXECUTES TO COMPLETION — 175/175 igcse cases driven live on the production hub @ 5be8eba5, 173 PASS the full required-check universe, 2 FAIL on one stable per-part interaction class, the leg lands FAIL (honest), the F105 aggregate stays FAIL (blocked-by: static-corpus + rendered) — new information, not a regression

- **The mapped item**: the operator's "Proceed" (Discord DM, 2026-12-02T16:29Z,
  external_msg_id 1577723353874169998) mapped 1:1 onto the queue's standing
  item — the post-gate igcse rendered re-proof that RUN-039/RUN-040 had queued
  as session-cap constrained. One item per go signal — nothing else executed.
- **Entry state**: the window opened REWOUND (strike #31) — the standing
  bundle protocol (`scripts/rewind30_waveal_recovery.py`, the Wave-AL
  parameters) restored main = `126c08d0` (32 wave refs object-verified, ledger
  `8291fdeb…` byte-identical, registry `5f920035…` MATCH); the census of
  record re-established by equivalent machine assertions (the AI tranche
  matrix 27/27 GREEN, ZERO corpus deltas `git diff 0eae63b8..main` over the
  session dirs, the SOLUTION-ENRICH ledger 909 entries) — the workspace
  `verify_lane_green` script itself was lost to the recycle.
- **The renderer of record**: hub re-cloned at upstream main tip `5be8eba5`
  (one commit past the v6 derivation plane `8ef5ae81`: PR #1198, the
  past-papers anon amendment). Machine-asserted BEFORE the drive: the igcse
  content planes are byte-identical `8ef5ae81..5be8eba5` (`git diff --stat`
  empty), so the v6 contract binds the served surface exactly; the staged
  WPH11 export placed per the Wave-AK placement law (sha `f79c511d…`
  byte-verified post-copy and in the built static corpus plane). Session
  posture ANONYMOUS per the amendment (every case url_path is inside the
  re-opened past-papers subtree); 185/189 interaction checks PASS anonymous.
- **The drive**: build posture per of-record (990 packages; 6 prebuild
  verifiers exit-0 incl. the qbox box law with the documented physical-box
  exemptions re-applied; compile-mode build, Dynamic SSR); 30 governed chunk
  invocations (1 probe + 29 x 6 cases, ~63 s/case, 540 s runner cap, one
  server lifecycle per invocation); 175/175 driven, ZERO cases missed.
- **The legs of record** (`benchmark/receipts/2026-12-02-run1/`): merged
  igcse re-proof receipt — **173 PASS / 2 FAIL, overall FAIL**; the 2 FAILs
  are ONE stable per-part class (`interaction:submit-correct` +
  `interaction:submit-distractor` on physics-1p-2022-01 offp_2022-01_1p_1-b-i
  and physics-1p-2024-06 offp_2024-06_1p_2-b): radios render, submit clicks,
  but NO deterministic submit-marking feedback fires across 2 independent
  drives x 3 fresh-state retries each (the DIAG re-drive receipt is of
  record). The same parts PASSED at benchmark v4 pre-gate (2026-11-01-run2)
  on the then-build — a hub-side per-part player behavior item for the
  operator; NOT a lane contract issue; NOT the WPH11 crop-404 class.
  Everything else PASSES at full scope: blocks, marks meta, images loaded
  (igcse crops resolve upstream), MCQ options, semantic facts, KaTeX/raw-TeX/
  markdown integrity, solution reveal, the F120 label law. The F105 aggregate
  re-run: **FAIL** (blocked-by: static-corpus + rendered) — the rendered leg
  now carries TWO receipts of record (Wave-AK WPH11 crop-404 + run-041 igcse
  interaction); the aggregate tool takes one input per leg, disclosed in the
  receipts. The lane census is unchanged (27/27 GREEN, authored 909/909, zero
  corpus deltas machine-asserted).

## 2026-12-02 — F-IAL-11 (Wave AN, RUN-042): the RUN-041 interaction class closes as a VALIDATOR ARTIFACT — the player is correct per part, the 0.7 probes were block-level, g9-render-check bumps 0.7 -> 0.8 (FIX-6) and the live re-drive proves the class 4/4 PASS — the contract stays v6, no hub action required

- **The mapped item**: the operator's "Review and proceed" (Discord DM,
  2026-12-02T18:15:07Z, trace 8f42426c…) mapped onto the review step of
  record over Wave AM + the RUN-041 finding's follow-up. One item per go
  signal — nothing else executed.
- **The review of record**: 28/28 battery PASS over the Wave AM delta
  (commit census, receipt consistency, docs-vs-receipts, bundle integrity,
  census unchanged) — verdict REPRODUCIBLE, filed.
- **The evidence chain (fail-closed)**: the bundle data for both parts is
  perfect (multiple_choice / linked / B correct / 4 choices); the machine
  census shows all 110 interaction-driven PASS cases carry the frozen
  target at MCQ-index 0 inside its block while BOTH FAIL cases carry it at
  index 1 behind an image-option MCQ whose radio spans render EMPTY; the
  v5->v6 derivation diff re-derived mcq_interaction for exactly the 3
  cases involved; the live DOM (production hub @ 5be8eba5) shows 8 radios
  + TWO submit buttons, both disabled pre-selection; the mechanism: 0.7's
  first-submit click lands on the unanswered first part's DISABLED button
  — a no-op — so no verdict fires anywhere.
- **FIX-6 (0.8)**: group resolution by the frozen correct_text_snippet
  first (fallback = the 0.7 first-match, which single-MCQ blocks keep
  byte-for-byte), the ENABLED submit button after the selection, the
  marking rows read inside the resolved group. Behavior-preserving for the
  passing class by construction and re-proven live (the 4-case re-drive:
  both former FAILs + 2 regression representatives, 4/4 PASS).
- **The classification**: VALIDATOR ARTIFACT — NOT a hub bug (the player
  renders one radio group + one submit per MCQ part and enables exactly
  one group's submit post-selection), NOT a data issue (E1), NOT a
  contract issue (the v6 expectations are correct; the contract stays v6 —
  no benchmark bump). The earlier "hub-side follow-up" flag is WITHDRAWN.
- **Posture**: the RUN-041 leg receipt (173/2 at 0.7) stands of record with
  this entry binding its 2 FAILs to the artifact class; the full-scope 0.8
  re-drive (175 igcse + 27 WPH11) stays queued (window-cap constrained);
  the F105 aggregate is unchanged (FAIL: blocked-by static-corpus +
  rendered of record). The lane census is unchanged (27/27 GREEN,
  authored 909/909).

## 2026-12-03 — F-IAL-12 (Wave AO, RUN-043): the Wave-AN queued item EXECUTES IN FULL — the full-scope g9-render-check/0.8 re-drive drives ALL 202 cases live on the production hub @ c9cc5bac (1 probe + 38 chunk invocations under the session-execution-cap law, ~63 s/case igcse / ~40 s/case WPH11, anonymous per the 2026-12-02 past-papers amendment): 175/175 igcse PASS the full required-check universe — BOTH former RUN-041 interaction-class cases (physics-1p-2021-01-era physics-1p-2022-01 + physics-1p-2024-06) PASS, the Wave-AN FIX-6 validator-artifact closure holds at full scope — and 27/27 WPH11 FAIL on ONE stable class (completeness:images-loaded — the export's raw.githubusercontent crop URLs 404, the authored corpus never pushed upstream, 18/19 checks PASS per case: exactly the Wave-AK receipt class of record reproduced at 0.8), the leg lands FAIL (honest — F104 respected); the F105 aggregate re-runs on FRESH legs of record (static-corpus 200/202 re-materialized at 02c01031 and re-run in-window, the F131 export-lag class REPRODUCED; static-bundles 202/202 PASS re-run on the c9cc5bac planes; rendered FAIL) and stays FAIL (blocked-by: static-corpus + rendered) — both blocks operator-delegated (the content PR + the upstream hub re-export); 3 chunk first-drives hit raw.githubusercontent CDN 404 TRANSIENTS (igcse-03, igcse-16, igcse-22) and were re-driven clean 6/6 on fresh state, originals archived, URLs verified HTTP 200 post-drive, upstream lane main unchanged 1b19aff7 — new information, not a regression; lane census unchanged (27/27 GREEN, authored_verified 909/909, zero corpus deltas — this wave touches no lane output, the receipts + docs of record only). Entry state: the window opened REWOUND — strike #32 of the rewind class (HEAD wave-f 8bcfb955, main de832c5f, wave refs 6, the syllabai-v2 clone a 4 KB shell, the workspace verify_lane_green transiently unreadable) — the standing bundle protocol (scripts/rewind31_wavean_recovery.py, the Wave-AN parameters of record; the Wave-AN bundle sha256 16b0aba7… FIRST ESTABLISHED by this recovery, disclosed; the chain-of-custody extension R6c asserts the Wave-AN review battery's wave-am bundle pin 9422eda4… against the on-disk wave-am bundle AND its presence in the an-tree LANE-STATUS.md) restored main = ebb9d1bc (R2 bundle verify OK; R3 fetch + subject law OK; R4 34 wave refs object-verified against subjects; R4b ancestry law OK; R5 clean checkout modulo the known untracked receipt-bundles file; R6 ledger snapshot 8291fdeb… MATCH + byte identity 951,826 B; R6b registry re-materialized 5f920035… MATCH) and verify_lane_green ran 27/27 GREEN, authored 909/909 BEFORE the leg. Drive-time assertions of record: upstream hub main moved 5be8eba5 -> c9cc5bac (9 commits, receipts/docs/ops only, zero content-plane commits — machine-asserted); git diff --stat 8ef5ae81..c9cc5bac over 'apps/hub/content/igcse-*' is EMPTY (the v6 contract binds the served surface exactly); upstream content/ial-physics-19/ still carries NO official-papers.json (the content PR remains pending operator-side); the staged WPH11 export placed per the Wave-AK placement law (sha f79c511d… byte-verified post-copy, in the built public/corpus static plane, and in the standalone served plane); session posture ANONYMOUS (5be8eba5 verified ancestor of the drive-time tip). Build posture: bun install --frozen-lockfile (990 packages, 5.79s), all 6 prebuild verifiers exit-0 incl. the qbox box law after the documented physical-box exemption entries re-applied from run-039/evidence/hub-box-law-exemptions.diff (target file unchanged since aa85a750 re-asserted), build_corpus_static.mjs (360.3 MB, 1842 index entries), next build --experimental-build-mode=compile (paper routes Dynamic on-demand SSR). ODB hygiene of record: the lane .git had grown to 6.3 GB (packs accumulated across 27 strike recoveries, no gc ever run) and filled the 9.9 GB rootfs mid-window; a reflog-expire + gc --prune=now consolidation (6.3 GB -> 179 MB, the 34 wave refs + main all ref-reachable, fsck clean, verify_lane_green re-verified 27/27 GREEN post-gc) freed the disk — the bundles of record remain the ultimate backup throughout. Artifacts: benchmark/receipts/2026-12-03-run0/ (g9-static-corpus.receipt.json 200/202 + g9-static-bundles.receipt.json 202/202 + both negative controls DETECTED + g9-render.fulldrive-08.receipt.json the merged 202-case leg receipt + g9-aggregate.receipt.json the F105 re-run); download/ial-physics-lane/run-042/ (the merged leg receipt + RUN-042-receipt.json + 39 chunk receipt dirs + chunks-evidence.tgz the archived per-chunk evidence incl. the 3 transient first-drives); scripts/run042_chunk.sh + scripts/run042_drive.sh + scripts/run042_merge_render.py + scripts/rewind31_wavean_recovery.py (workspace, re-runnable); operator directive of record: 'proceed' (Discord DM, 2026-12-03T17:40:34Z, sender ObviousGazelle, external_msg_id 1578103669205897349, trace defae16f198a36340728203ba7b9305d) — 1:1 onto the RUN-042 status line's queued full-scope 0.8 re-drive; author does not self-merge — review + archive wave pending
| F-IAL-13 | 2026-12-04 (RUN-044 — the self-merge of record under the ADVANCE-ABSORB law; operator directive 'Proceed. And also review+self merge' trace 5cd54e8b606efd001812d5ec64f08b7e lifts the author-does-not-self-merge ban) | the chain divergence discovered by the Wave-AO review battery R12: merge-base(origin/main, 4401dc21) == de832c5f (2026-11-13) — 104 upstream-only commits (W-F2..W-F11, Videos P12..P24, IAL-chemistry, T-GL-STAGE-P3, F131, + the W-F11o push-confirm records landing 0269f336 absorbed at the r2 re-composition per ADVANCE-ABSORB) vs the 61-commit lane chain; the Wave-AO review 48/48 REPRODUCIBLE is the gate | merge commit composed (r2 re-composition of record after rewind strike #33 lost the first composition 7479654c — same laws, parents, and message lineage; the upstream advance 1b19aff7→0269f336 absorbed: root LEDGER.md auto-merges to upstream's Wave-72 content, the 3 new upstream-only records/task paths absorb byte-identical): upstream content absorbed byte-identical except the 10 overlap files (root LEDGER upstream side — mode-only lane delta; cases.json --theirs the v6 contract of record binding the SERVED export surface, upstream's F131 v4 re-baseline of the 2 chemistry cases superseded and the F131 export-lag class staying honestly FAIL 200/202; OE-LEDGER/CHANGELOG append-only unions; CANARIES union C217-C222 + the lane's 22 re-anchored assertions; verify_export.py vocabulary union solutionStatus+questionType with upstream's post-F131 seed rework; the 4 igcse-chemistry files field-level JSON 3-way — F131 promotion joined with the 0.3 solution contract, byte-faithful serializer) | lane census re-verified 27/27 GREEN authored 909/909; both surfaces diff exactly the 10 overlap files + this merge's own docs; push executing this round on the operator's re-transited standing delegated credential (env-only transit, value withheld from all records) |
