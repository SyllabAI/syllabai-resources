# LANE-STATUS — ial-physics-19 (Official-ExamQuestion, Edexcel IAL Physics 2018 spec, WPH11)

> Landed under **ADR-039** ("the pipeline improves; provenance discloses") on the
> solution-contract base (t-oeq-solution-contract-1/run-001, schema 0.3): every
> part enters with explicit `solution_status` — honest `missing` for this lane
> until its authored wave (S-L5; nothing fabricated).
> **This file re-lands the lane in Wave D (T-OEQ-IAL-PHYSICS-1, RUN-004,
> 2026-11-14), updates it for Wave E (RUN-005, 2026-11-15), for Wave F
> (RUN-006, 2026-11-15) and for the Waves G-M authored line (third landing,
> RUN-007..RUN-013 reland-r2, 2026-11-19; the r1 landing of 2026-11-19
> was erased by the third strike of the environment-rewind class).** The
> RUN-001/Wave-A artifacts of record were lost in the 2026-11-14 sandbox
> recycle (the environment restored /home/z/my-project from its last committed
> state; the lane content and the Wave-B/C outputs were never committed).
> Everything below was re-derived from the byte-identical staging layers
> (sha256-verified against the archive manifests, G0) and the session record;
> the rebuild is disclosed per run in the receipts of record.

## Verdict (Wave AK, RUN-039 — 2026-11-26)

**Wave AK executes the G9 rendered leg LIVE against the real production hub:
the syllabai-v2 hub arrived in the environment, the WPH11 staged export of
record is placed into its content plane, the production app builds and
serves, and all 27 WPH11 cases are driven through a real browser — the
learner surface RENDERS (18/19 required checks per case) and the leg lands
FAIL on exactly one structural class: the crop figures' upstream raw URLs
404, because the authored corpus (Wave G..AJ) has never been pushed
upstream. The F105 aggregate moves REVIEW → FAIL — new information, not a
regression: the gate now SEES the surfaces it previously could not run.**

The lane census is unchanged: 27/27 GREEN, authored 909/909; this wave
touches no lane output — only receipts + docs of record.

- **The window opened REWOUND — the 26th strike of the rewind class, the
  ninth window in a row**: HEAD parked on `t-oeq-ial-physics-1/wave-f` at
  `8bcfb955`, main at `de832c5f`, tip `c7b55b56` absent from the odb. The
  standing bundle protocol (`scripts/rewind25_waveaj_recovery.py`, the
  Wave-AJ parameters) restored main = `c7b55b56` (R0b direction law PASS
  278 mode-only; R1 bundle sha256 `58687b43…` MATCH; R2 verify OK; R3
  fetch; R4 30 wave refs object-verified; R5 clean checkout; R6 ledger
  `8291fdeb…` MATCH + byte identity 951,826 bytes; R6b registry
  re-materialized `5f920035…` MATCH) and `verify_lane_green` ran **27/27
  GREEN, authored 909/909** BEFORE the leg.
- **The hub arrives (the RUN-038 receipt's structural blocker cleared by
  the operator)**: "You have the PaT right. Access the syllabai-v2 repo" —
  the access right proved live server-side (no local token material; the
  remote resolved refs directly). Cloned single-branch `main` @ `aa85a750`
  (12,237 files, 1.3 GB, clean): `apps/hub` is the real production app
  (Next.js 16.1.1 / React 19, bun), and `apps/hub/content/` carries the
  three legacy lanes' bundle planes (chemistry 54 / igcse-physics 55 /
  maths-B 66 sets — the v5 per-lane case counts exactly).
- **The WPH11 content-plane placement (the governed law)**: the staged
  RUN-038 export of record (`official-papers.json`, sha256 `f79c511d…`,
  2,181,092 bytes, byte-verified post-copy) placed into
  `content/ial-physics-19/`; the hub lane's REAL SME plane
  (`questions.json`, 1.17 MB bank of record) untouched — the placement
  rides the hub's OFFICIAL-PLANE-ONLY law (paper playback resolves from
  `officialPaperTopics` alone). The hub's own prebuild chain of record ran
  with the new bank: all six verifiers exit-0, including the qbox box law
  after **14 documented physical-box exemption entries** (the law's own
  spec mechanism, `qbox_box_law_spec.json`; every flag was a physical box
  in a mechanics stem or the paper front-cover instruction — none was a
  collapsed option-box construct; upstream-PR-able).
- **The build posture (disclosed)**: `bun install --frozen-lockfile` (990
  packages); compile-mode `next build` (the ~4.7k-page static prerender
  phase exceeds the session execution cap; the past-paper routes are
  Dynamic — on-demand SSR through the same production component tree);
  standalone assembly per the build script; served per the start script
  with `DEMO_DATA_MODE=mock` (the .env.example local doctrine).
- **The session posture (disclosed, the hub's own e2e doctrine)**: the
  route gate (T-ACCOUNT-ONLY, operator ruling 2026-11-07) session-gates
  `/courses/<slug>/…` — the leg drives the gated learner surface of
  record, so the drive authenticates with the self-issued test session
  exactly as `tests/e2e/guided-stage-walk.spec.ts` mints it (HS256
  `sai_session`, role student, the walk's documented
  `E2E_SESSION_SECRET`/`SESSION_SECRET` pairing, "never a production
  credential"; the token's claims name the test identity). No production
  credential exists in this environment; no gate was modified, no cookie
  forged against any production secret.
- **The rendered leg of record — RUN, not NOT_RUN**: all 27 WPH11 cases
  driven live (9 chunk invocations under the session-execution-cap law,
  ~137 s/case measured; agent-browser 0.43.0). Per case: **18/19 required
  checks PASS** — question blocks (18 vs 18), marks meta, MCQ options
  served, semantic fact snippets, zero KaTeX errors / raw-TeX / markdown
  artifacts, the MCQ interaction law (correct → "Correct — well done.",
  distractor → "Not quite."), the solution reveal, and the FULL F120 label
  law (rows, chip census, per-label grammar, the null law). The failing
  union across all 27 cases is **exactly `completeness:images-loaded`**:
  the export of record's crop URLs resolve to
  `raw.githubusercontent.com/SyllabAI/syllabai-resources@main`, and the
  authored corpus has never been pushed upstream (HTTP 404 proven by
  direct fetch). The leg overall: **FAIL** — honest; NOT_RUN would have
  been the lie of convenience here.
- **The static legs**: static-corpus **PASS 202/202** live at the Wave-AK
  tip with both anti-gaming controls DETECTED; static-bundles **PASS 27/27
  at the WPH11 scope of record** (the staged export). The hub-plane
  widening attempt (the scope RUN-038 disclosed-blocked, now runnable) is
  minted as a separate disclosed finding receipt: **161/202 PASS; the 41
  failures are the igcse DRIFT class** — the hub's igcse bundles of record
  evolved past the frozen v5 case expectations (an upstream contract
  re-derivation item, NOT a WPH11 class).
- **The F105 aggregate: FAIL** ("blocked-by: leg rendered: FAIL") — the
  gate's honest posture: the lane's served surface is one upstream push
  away from a full PASS attempt (crops resolve once the authored corpus
  lands upstream via the content PR; the box-law exemptions ride it).
- **The igcse rendered re-proof**: stands on the pre-gate receipts of
  record (2026-11-01 run2, 175/175 PASS, `localhost:3101`, pre-T-ACCOUNT-
  ONLY); the post-gate re-proof is session-cap constrained (~137 s/case ×
  175) and is queued as open work.

## Verdict (Wave AJ, RUN-038 — 2026-11-26)

**Wave AJ executes the G9 rendered-leg run as far as it honestly goes: the
WPH11 lane surface enters the G9 benchmark contract and the serving export —
the RUN-035 blockage map's three runnable blockers CLOSED (exporter lane,
corpus reader, casegen) — with two of the three G9 legs GREEN at the new
scope and the rendered leg honestly NOT_RUN on the absent hub (F105).**
The lane census is unchanged: 27/27 GREEN, authored 909/909; this wave
touches no lane output — only the serving/benchmark layer + docs of record.

- **The window opened REWOUND — the 24th strike of the rewind class, the
  seventh window in a row**: HEAD parked on `t-oeq-ial-physics-1/wave-f` at
  `8bcfb955`, `main` at `de832c5f`, tip `0eae63b8` absent from the odb, the
  registry materialization gone. The standing bundle protocol
  (`scripts/rewind24_waveai_recovery.py`, the Wave-AI parameters of record)
  restored main = `0eae63b8` (bundle
  `lane-chain-waveai-live-0eae63b8.bundle` sha256 `074e2469…` exact match,
  `git bundle verify` OK, 29 wave branch refs rebuilt each object-verified
  against its subject, worktree clean modulo the known untracked
  receipt-bundles file, ledger snapshot `8291fdeb…` MATCH and byte-identical
  to the main-tip SOLUTION-ENRICH.json blob, 951,826 bytes) and
  re-materialized the SME registry of record single-file from the tracked
  blob (`56b3c64e`, sha256 `5f920035…` MATCH); `verify_lane_green` **27/27
  GREEN, authored_verified 909/909** (R7) — executed BEFORE the leg.
- **The exporter lane bootstrap (the RUN-035 blocker "no wph11 entry"
  closes — a governed extension under the G-E law)**: `LANES["wph11"]`
  (lane ial-physics-19, code WPH11, the official-only lane — no SME
  questions.json exists, the G-E4 passthrough is the honest empty bundle of
  record, disclosed), the paper schedules of record (01 = 23 series + the
  specimen, 01A = the three two-variant sessions), the G-E3 census
  constants of record derived live from the topic.json tree at the tip and
  equal to the authored-wave census (909 parts, 27 × 80 = 2,160 marks), the
  lane-scoped month labels (IAL October sessions + the Specimen law) and
  the IAL curriculum level. **All gates live and green**: G-E5 27/27
  staging topics content-identical to the declared data cut
  `main@0eae63b8…`; G-E3 27/27; G-E2 sum laws + spec-code shapes (75 parts
  carry their registry codes, all strings); G-E1 the 909-part bootstrap
  census matching the disclosure of record exactly; G-E1b identity fields;
  G-E6 601 printed labels (349 one-level + 252 two-level, 308 path-less —
  the fail-closed null class); G-E4 the 2-byte empty passthrough; G-E7 93
  group stems restored (0 splice-guarded, 0 cuts — no ledger keys, honest).
  The reproducibility re-run against the staged bundle of record is a
  **byte-level no-op** (G-E1 zero deltas, G-E1b 27/27, `diff -r` clean).
  Export of record: 27 sets / 508 questions / 909 parts / 868 markPoints /
  183 figure crops / 28 honest stubs; manifest stamped to the data cut.
- **The corpus reader entry closes the RUN-035 blocker "no reader entry"**:
  `LANE_BY_SPEC` gains `wph11 → ial-physics-19`, the spec-code map gains
  `WPH11`, and the slug grammar admits the specimen series token (the
  dir_series_override law).
- **The benchmark contract bumps v4 → v5 per the anti-gaming rule (version
  BUMP + LEDGER entry)**: the casegen of record gains the COMPLETE WPH11
  case universe (27 cases — 23 series x01 + the specimen + 3 x01A, derived
  from the staged export bundles with the 0.7 validator; 3 fact parts + 2
  solution facts + label samples per case) and a `--spec` derivation filter;
  the 175 v4 igcse cases carry verbatim (byte-identical case objects,
  machine-asserted). The v5 derivation-layer hardening (the casegen's
  sentence-fallback for the emphasis-marked authored-solution class) is
  verbatim-anchored: every frozen snippet is a substring of the raw
  solutionMd (0 violations, machine-checked) so it renders verbatim.
- **The legs of record (`benchmark/receipts/2026-11-26-run0/`)**:
  static-corpus **202/202 PASS live** (the full v5 contract at corpus head
  `0eae63b8`) with both anti-gaming controls DETECTED (mutated fact
  refused; mutated label `'(z)(i)'` refused, original derives);
  static-bundles **27/27 PASS at the WPH11 scope** (bundle mode against the
  staged export — counts/crops/inlined figures/labels/facts all REQUIRED
  and green; the igcse bundle scope stays NOT_RUN-blocked, those bundles of
  record live in the syllabai-v2 hub repo, disclosed);
  rendered **NOT_RUN** — the machinery of record driven live, hub
  connection refused, every case `renderer-available` NOT_RUN per its own
  honesty law ("BLOCKED — renderer not reachable; NOT_RUN is not PASS");
  the overall aggregate gate **REVIEW** per the F105 aggregation law.
- **The only remaining blocker is the hub itself** (odb-verified absent:
  no `apps/hub`, no Next.js `package.json` in `main` or `origin/main`'s
  tree — the RUN-035 absence claim re-proven at the new tip). Unblocking
  the rendered leg requires the syllabai-v2 hub app + content plane
  available in the environment; the content-plane exporter half is now
  staged (`download/ial-physics-lane/run-038/export/`).
- **F-IAL-7 (blockage-map defect class of record, closed where runnable)**:
  the RUN-035 §2 map named three lane-scoped blockers as future governed
  work; this wave closes all three by governed extension (the exporter
  lane, the reader entry, the casegen v5) with every gate green and the
  reproducibility law proven, and reduces the map to its one structural
  remainder (the hub app). Nothing improvised: the transform is the
  exporter of record's own; the census constants are the authored-wave
  census of record; nothing was served that the corpus does not carry.
- Author does not self-merge: the lane sits on task branch
  `t-oeq-ial-physics-1/wave-aj` for operator review; artifacts in
  `download/ial-physics-lane/run-038/` + the receipts dir of record.

## Verdict (Wave AI, RUN-037 — 2026-11-26)

**Wave AI executes the spec-labels wave: the lane's first per-part spec
codes — 75 of the 909 parts tagged with 96 codes drawn from the 151-code
registry vocabulary, nothing invented.** The tranche stands 27/27 GREEN,
G6 27/27 PASS with zero violations, NC 9/9 per slice, authored 909/909
unchanged; spec_tagging of record lane-total **tagged 75 / pending_llm
834 / no_spec_point 0**; official MS evidence untouched per part.

- **The window opened REWOUND — the 23rd strike of the rewind class, the
  sixth window in a row**: HEAD parked on `t-oeq-ial-physics-1/wave-f` at
  `8bcfb955`, `main` at `de832c5f`, tip `b932bb88` absent from the odb, the
  registry materialization gone. The standing bundle protocol
  (`scripts/rewind23_waveah_recovery.py`, the Wave-AH parameters of
  record) restored main = `b932bb88` (bundle
  `lane-chain-waveah-live-b932bb88.bundle` sha256 `a6a0f93f…` exact
  match, `git bundle verify` OK, 28 wave branch refs rebuilt each
  object-verified against its subject, worktree clean modulo the known
  untracked receipt-bundles file, ledger snapshot `8291fdeb…` MATCH and
  byte-identical to the main-tip SOLUTION-ENRICH.json blob, 951,826
  bytes) and re-materialized the SME registry of record single-file from
  the tracked blob (`56b3c64e`, sha256 `5f920035…` MATCH);
  `verify_lane_green` 27/27 GREEN before the leg executed.
- **The join law of record** (the IGCSE spec-labels pattern): codes come
  EXCLUSIVELY from the SME harvest's own part-level spec_point_ids,
  joined by source-paper provenance ((series(date), paper WPH11/01,
  question_number, question_part) exact vs the official part_number) with
  mark equality and a content-agreement check (the official part text,
  answer furniture stripped, contained in the SME md OR token Jaccard
  ≥ 0.3 — the eyes-on adjudication showed the low-overlap class is
  stem-context asymmetry), resolved via the SME registry of record;
  delivered as `syllabai.spec-labels/0.1` wave files
  (`wph11-2021-06.json` 24 parts, `wph11-2021-10.json` 26, `wph11-2022-01.json`
  25) under `Official-ExamQuestion/spec-labels/` — the converter consumes
  them UNCHANGED (v0.38.0) and G6 re-validates every code.
- **F-IAL-6 (upstream join defect of record, defended lane-side — the
  unit law)**: the upstream S1_name_match resolved SME 'Density'
  (`spcpt_Z7rxw4cRym4D2YFy`) to IAL_PHYSICS:105 'magnetic flux density'
  (unit 4, score 0.6675) — a name-fragment false friend. The registry of
  record is upstream-validated and NOT edited; the unit law drops every
  code whose registry unit attribution is known and ≠ 1 (69 codes are
  unit-attributed upstream; only 105 was hit) — 3 emissions dropped, 1
  part (2021-06 Q2) returns to pending-llm, 2 parts keep their unit-1
  code 24.
- **The fail-closed tail is honest**: 12 SME parts whose official part is
  sub-split beyond the SME letter stay pending-llm (their would-be codes
  listed in the join report, NOT applied); 1 mixed-id part carries its
  resolved code only; 24 of 27 slices have no WPH11/01 SME citations (the
  harvest cites WPH12..WPH16 for the other units; undated citations
  cannot join). The 88 WPH11/01-citing SME parts are exactly accounted:
  88 = 76 exact + 12 sub-split; 76 = 75 tagged + 1 unit-dropped.
- **The tranche of record**: 27/27 GREEN (batched foreground over the
  Wave-AG explicit-mount driver); the worktree delta census
  machine-classified leaf-by-leaf — zero undisclosed deltas,
  questions.md content unchanged on all 27 slices, rules content
  byte-identical at 765 rules (wave_meta timestamps only). Join report +
  slice matrix of record: `download/ial-physics-lane/wave-ai-spec-labels/`.

## Verdict (Wave AH, RUN-036 — 2026-11-26)

**Wave AH executes the G6 spec-point registry join: the no-registry posture
reversed, the 151-code closed vocabulary live — G6 non-vacuous for the
first time in the lane.** The tranche stands 27/27 GREEN, G6 27/27 PASS
'(151 codes)' with zero violations, NC 9/9 per slice, authored 909/909
unchanged; the lane emits ZERO codes (spec_tagging honest of record
tagged:0 / pending_llm:909 — nothing invented; the spec-labels wave remains
open work); official MS evidence untouched per part.

- **The window opened REWOUND — the 22nd strike of the rewind class, the
  fifth window in a row**: HEAD parked on `t-oeq-ial-physics-1/wave-f` at
  `8bcfb955`, `main` at `de832c5f`, tip `13d0c807` absent from the odb. The
  standing bundle protocol (`scripts/rewind20_run035_recovery.py`, the
  RUN-035 parameters of record) restored main = `13d0c807` (bundle
  `lane-chain-run035-live-13d0c807.bundle` sha256 `c653c484…` exact match,
  `git bundle verify` OK, the 27 wave branch refs rebuilt each
  object-verified against its subject, worktree clean modulo the known
  untracked receipt-bundles file, ledger snapshot `8291fdeb…` MATCH and
  byte-identical to the main-tip SOLUTION-ENRICH.json blob, 951,826 bytes);
  `verify_lane_green` 27/27 GREEN before the leg executed.
- **F-IAL-5 (posture defect of record, corrected)**: since Wave D the wph11
  SPECS entry carried `spec_resolution=False` — the 2026-11-14 environment
  recycle had removed the staged registry, so G6 ran vacuous ('(0 codes)')
  with a documented gap across the whole Wave-D..AG chain. The registry of
  record was located in the repo's own tracked tree
  (`SME-ExamQuestion/ial-physics-19/spec_point_resolution.json`, blob
  `56b3c64e`, in the ODB since the Wave-F-era checkout, excluded from the
  worktree by the sparse patterns) and materialized single-file from the
  tracked blob, byte-identical (sha256 `5f920035…`, 132,400 bytes) to the
  F15 staged fallback `upload/spc-resolution.json`; 151 unique resolved
  codes of 265 ids / 209 resolved / 56 unresolved-by-design, schema
  `syllabai.sme-spec-point-resolution/1.0`, upstream
  SyllabAI/syllabai-resources, unchanged since INCIDENT-RESTORE-1
  2026-10-19; validation disclosure carried as-is (AI_VALIDATED
  operator-delegated chain; HUMAN_VALIDATED reserved for human review).
- **The posture flip** (`spec_resolution=True`, converter v0.38.0) + the
  **full 27-slice tranche re-run** under the Wave-AG explicit-mount driver
  of record (batched foreground execution over the same `main()`): the
  worktree delta census (57 status lines: 54 lane outputs + the converter
  script + the repair table + the known untracked file) machine-classified
  leaf-by-leaf — every delta a disclosed class (generated_utc family;
  generator stamp v0.37.0→v0.38.0 incl. 2026-06's MCQ edits[] tool string;
  G6 summary '(0 codes)'→'(151 codes)'; text_repairs table_sha256 moving
  with the rules table's wave_meta run timestamps — rules content
  byte-identical at 765 rules); zero content drift; review queues unchanged
  per slice.
- Directives of record: **"Proceed g6"** (trace `6b81869c…`, the registry
  recovery window) authorized the join; **"Proceed"** (trace
  `10756249dfda4e1ce91233654bcf36b9`, 2026-11-26T02:36:46Z, Discord DM,
  external_msg_id `1575339504225488927`) continued it 1:1 onto the same
  registered item.

## Verdict (Wave Z, RUN-026 — 2026-11-21)

**Wave Z lands the 2025-06 slice live: 678/909 parts authored_verified across
20 slices** (2019-06 30, 2019-01 32, 2019-10 32, 2020-01 34, 2020-06 40,
2020-10 40, 2021-01 32, 2021-06 35, 2021-10 36, 2022-01 34, 2022-06 35,
2022-10 34, 2023-01 34, 2023-06 34, 2023-10 34, 2024-01 33, 2024-06 33,
2024-10 33, 2025-01 31, 2025-06 32), **231 honest missing** — nothing
fabricated; official MS evidence untouched per part.

- **Twelfth environment rewind, covered again**: the window opened with the
  monorepo rolled back to the Wave-F state (branch wave-f at 8bcfb955, main
  at the biology tip de832c5f, no wave-g..wave-y refs); the outer workspace
  repo survived, so the RUN-025 ledger snapshot of record stayed on disk as
  the content-first anchor. The chain was recovered live from the RUN-025
  bundle (sha256-verified against the report of record; its prerequisites
  were natively present in the monorepo odb), refs restored (wave-g..wave-y,
  each object-verified against its subject), worktree re-checked out clean,
  ledger sha re-verified against the snapshot of record — the bundle
  resilience design now covers the rewind class for the twelfth time.
- **Authoring disclosure (the Wave-M..Y class)**: the fraction option rows
  (Q3, Q9, Q10) and the radical option row (Q7) are discussed via the
  printed shapes adjudicated eyes-on against page renders of record (QP
  pages 3, 5, 6, 7, 8, 11, 13, 14, 18, 22, 23, 26 and 29 at 110 dpi,
  including the Q6 displacement-time graph set, the Q12(b) velocity-time
  graph, the Q14 electric-car-on-a-hill figure, the Q15(a)
  force-compression graph, the Q17(a) force-extension graph, the Q18(b)
  pendulum diagram, the Q18(c) Newton's-cradle diagram pair, the Q19(b)(i)
  rail force diagram and the Q20(b) displacement-time graph; pages 15 and
  24 are the paper's own printed BLANK pages — the G1 disclosure); the
  unmatched part (18(c), the 6-mark QWC energy-and-momentum description) is
  authored from the grading evidence of record preserved in the staged
  mark-scheme text stream (the IC1-IC6 indicative-content lines, which ride
  the 18(b) block of the served stream — the converter's MS layout of
  record); the scoped pre-verification loop surfaced the ledger-key slug
  re-derivation and six V4 census findings against the draft entries, fixed
  before anything was built on them and re-verified to 0 (32/32 clean
  scoped, 678/678 clean full-ledger).

## Verdict (Wave AG, RUN-033 — 2026-11-24)

**Wave AG lands the 2026-06 01A Answer-Book variant live (the final slice
of the lane): 909/909 parts authored_verified across 27 slices — the lane
census COMPLETE** (2019-06 30, 2019-01 32, 2019-10 32, 2020-01 34,
2020-06 40, 2020-10 40, 2021-01 32, 2021-06 35, 2021-10 36, 2022-01 34,
2022-06 35, 2022-10 34, 2023-01 34, 2023-06 34, 2023-10 34, 2024-01 33,
2024-06 33, 2024-10 33, 2025-01 31, 2025-06 32, 2025-10 34, 2026-01 31,
2026-06 33, specimen 32, 2025-10 01A 33, 2026-01 01A 35, 2026-06 01A 33),
**0 honest missing** — nothing fabricated; official MS evidence untouched
per part.

- **The window opened REWOUND — the 19th strike of the rewind class, the
  third window in a row**: the git store was reset to the Wave-F era; the
  archived bundle protocol restored main = bceccad1 (git bundle verify OK
  on the wave-af bundle with sha256 exact match, the 25 wave branch refs
  rebuilt, worktree clean modulo the known untracked file). "Proceed"
  mapped 1:1 onto the repository's own next-item pointer per the RUN-032
  receipt of record.
- **Authoring disclosures (ADR-039)**: the load-bearing figure claims were
  adjudicated eyes-on against page renders of record (QP PDF pages 3, 4,
  6, 7, 10, 13 and 14 at 110 dpi, archived at download/ial-physics-lane/
  wave-ag/evidence/): the Q4 velocity-time walking graph (zero gradient
  between 2 s and 7 s), the Q5/Q6 force-extension line (5 N at 4 m), the
  Q9 parallel-spring frame, the Q12 wire angles, the Q15 stress-strain
  pair and rig, the Q17 cupboard geometry and the Q18 hosepipe diagram.
  The served choice rows for Q5/Q6, Q9 and Q10 carry fragments or empty
  text_md (the flattened-stem class) — the Q10 option shapes of record
  (A √2x, B 2x, C 4x, D x/√2) were read eyes-on from the page render.
  The 6-mark QWC *16(b) and the two iceberg parts 19(a)/19(b) are served
  answer_status unmatched with empty MS cells of record and are authored
  from the points of record preserved in the staged mark-scheme stream
  (the IC1-IC6 table for *16(b); the density-ratio chain for 19(a); the
  constant-weight/upthrust chain for 19(b)). All numeric chains were
  code-verified pre-authoring and pre-landing (the 37-chain battery and
  the 135-token battery clean).

## Verdict (Wave AF, RUN-032 — 2026-11-24)

**Wave AF lands the 2026-01 01A Answer-Book variant live (the second 01A
slice): 876/909 parts authored_verified across 26 slices** (2019-06 30,
2019-01 32, 2019-10 32, 2020-01 34, 2020-06 40, 2020-10 40, 2021-01 32,
2021-06 35, 2021-10 36, 2022-01 34, 2022-06 35, 2022-10 34, 2023-01 34,
2023-06 34, 2023-10 34, 2024-01 33, 2024-06 33, 2024-10 33, 2025-01 31,
2025-06 32, 2025-10 34, 2026-01 31, 2026-06 33, specimen 32, 2025-10 01A
33, 2026-01 01A 35), **33 honest missing** (2026-06 01A, the last slice) —
nothing fabricated; official MS evidence untouched per part.

- **The window opened REWOUND — the 18th strike of the rewind class, twice
  this window**: the git store was reset to the Wave-F era before the
  window and again re-opened rewound at AF execution time; both times the
  archived bundle protocol restored main = 04729dbd (git bundle verify OK,
  worktree deltas verified pre-authoring-era before restore, the 25 wave
  branch refs rebuilt). "Proceed" mapped 1:1 onto the repository's own
  next-item pointer per the RUN-031 report of record.
- **Authoring disclosures (ADR-039)**: the load-bearing figure claims were
  adjudicated eyes-on against page renders of record (QP PDF pages 2, 6,
  7, 15, 16, 17 and 19 at 110 dpi, archived at download/ial-physics-lane/
  wave-af/evidence/): the Q2 vector diagrams (C the tip-to-tail resultant
  from the start of X to the end of Y; D the reversed arrow), the Q8
  spring arrangements (P series 2E, Q parallel half E), the Q9 rubber-band
  regions (P spurious above the loading curve; work done stretching =
  Q + R), the Q16 acceleration-time graph (+2.0 / 0 / -0.8 m s-2 shape of
  record), the Q17 bumper-car layout and the Q19 pulley frame (two rope
  segments on the moving pulley — the factor-of-2 law). The served choice
  rows for Q2 carry fragments only (the flattened-stem class). The 6-mark
  QWC *15 (Galilean thermometer) is served answer_status unmatched with an
  empty MS cell of record and is authored from the IC1-IC6
  indicative-content points preserved in the staged mark-scheme stream.
  The scoped pre-verification loop surfaced 6 + 4 findings across two
  passes — the 10^n / one-half-glyph parser-interference class plus
  evidence-token form gaps — none an arithmetic error; every value of
  record re-verified by the standalone 51-chain and 141-token batteries
  and the chain shapes re-expressed parser-safe or quote-form, to 0.

## Verdict (Wave AE, RUN-031 — 2026-11-24)

**Wave AE lands the 2025-10 01A Answer-Book variant live (the first 01A
slice): 841/909 parts authored_verified across 25 slices** (2019-06 30,
2019-01 32, 2019-10 32, 2020-01 34, 2020-06 40, 2020-10 40, 2021-01 32,
2021-06 35, 2021-10 36, 2022-01 34, 2022-06 35, 2022-10 34, 2023-01 34,
2023-06 34, 2023-10 34, 2024-01 33, 2024-06 33, 2024-10 33, 2025-01 31,
2025-06 32, 2025-10 34, 2026-01 31, 2026-06 33, specimen 32, 2025-10 01A
33), **68 honest missing** across the two remaining 01A variants — nothing
fabricated; official MS evidence untouched per part.

- **The window opened intact** at the RUN-030 tip 74ef717d (HEAD == main,
  worktree clean, no rewind — the first intact window since RUN-027; no
  recovery needed). "Proceed with next" mapped 1:1 onto the repository's
  own next-item pointer per the RUN-030 report of record.
- **Authoring disclosures (ADR-039)**: the load-bearing figure claims were
  adjudicated eyes-on against page renders of record (QP PDF pages 4, 5, 7
  and 14 at 110 dpi, archived at download/ial-physics-lane/wave-ae/
  evidence/): the Q5 four vector-diagram option shapes (D the tip-to-tail
  triangle of record), the Q7 force-extension curve (bends over above the
  straight (e1, F1) chord, so W > 0.5 F1 e1), the Q11 plank geometry (950 N
  at the far end, 650 N at x, the 250 N weight 1.10 m beyond the pivot)
  and the Q19 apparatus (the balance rising 315 g to 465 g as the sphere is
  submerged). The served choice rows for Q5 and for Q7 C/D carry fragments
  only (the flattened-stem class), so the option shapes are discussed via
  the preserved printed shapes. The 6-mark QWC *14 (vacuum vs oil
  velocity-time graphs) is served answer_status unmatched with an empty MS
  cell of record and is authored from the IC1-IC6 indicative-content points
  preserved in the staged mark-scheme stream. The scoped pre-verification
  loop surfaced 2 arithmetic mis-parse findings (13(b) and 17(a)(iii) —
  10^n/superscript-token interference with the chain parser, not
  arithmetic errors; the values of record re-verified by code and the
  chain shapes re-expressed parser-safe) and fixed them to 0.

## Verdict (Wave AD, RUN-030 — 2026-11-24)

**Wave AD lands the specimen slice live: 808/909 parts authored_verified across
24 slices** (2019-06 30, 2019-01 32, 2019-10 32, 2020-01 34, 2020-06 40,
2020-10 40, 2021-01 32, 2021-06 35, 2021-10 36, 2022-01 34, 2022-06 35,
2022-10 34, 2023-01 34, 2023-06 34, 2023-10 34, 2024-01 33, 2024-06 33,
2024-10 33, 2025-01 31, 2025-06 32, 2025-10 34, 2026-01 31, 2026-06 33,
specimen 32), **101 honest missing** across the three 01A Answer-Book
variants — nothing fabricated; official MS evidence untouched per part.

- **The sixteenth environment rewind, covered by the bundle of record**: the
  window opened with the monorepo rolled back to the Wave-F state; the
  wave-ac bundle (sha256 a3da9380..., byte-verified against the RUN-029
  report) restored the full G..AC chain (main de832c5f -> ca164522), the 23
  wave branch refs were rebuilt object-verified against their subjects, and
  the ledger snapshot of record re-verified (5ecc3b17... on disk in the
  workspace scripts/ledger_snapshots/ of record and as the main blob,
  834970 bytes identical). The carried-summary staleness class struck a
  sixteenth time; the repository won over carried memory.
- **Slice identity of record**: the specimen paper is staged as the
  manifest-defective None series (no series.normalized; identity falls back
  to series.type = specimen per the Wave-E manifest fallback law) and is
  served at specimen/WPH11-01; the authored keys join as specimen-01:*.
- **Authoring disclosures (ADR-039)**: the load-bearing figure claims were
  adjudicated eyes-on against page renders of record (QP PDF pages 4, 5, 6,
  10, 11 and 16 at 110 dpi, archived at
  download/ial-physics-lane/wave-ad/evidence/): the Q5 photograph (smooth
  streamlines over the wing at X against the broken wake at Y), the Q7 Fe
  position, the Q8 option shapes (C = unloading line parallel to the
  initial straight line with a positive extension-axis intercept), the Q9
  band positions (3 and 4 the deepest pair), the Q14 centre-of-gravity
  offset (the ~1.3 cm horizontal perpendicular distance from O to the
  vertical line of action, order of magnitude corroborated by the render),
  and the Q17 0.30 m span (base line to release position, so the fall of
  record is 0.19 m + 0.06 m). Print-oddity disclosures of record: the 15(a)
  tolerance line prints '1.9 x 10^5 N +/- 0.2 N' (the drawing tolerance
  rides the 10^5 scale); the 17(b)(iii) mark line prints the stiffness unit
  as 'N kg-1' (the physics unit is N m-1); the 13 marks line offers
  '20cos 75' while the printed example calculation works in sin75/sin15
  (the example's sin form quoted); the 15(a)/13 degree glyphs ride the PUA
  slot of the staged MS stream (the F48/F52 class). The 6-mark QWC 19(c)
  discussion is authored across the six indicative-content points of
  record, like every unmatched part of the landed slices.

## Verdict (Wave AC, RUN-029 — 2026-11-23)

**Wave AC lands the 2026-06 slice live: 776/909 parts authored_verified across
23 slices** (2019-06 30, 2019-01 32, 2019-10 32, 2020-01 34, 2020-06 40,
2020-10 40, 2021-01 32, 2021-06 35, 2021-10 36, 2022-01 34, 2022-06 35,
2022-10 34, 2023-01 34, 2023-06 34, 2023-10 34, 2024-01 33, 2024-06 33,
2024-10 33, 2025-01 31, 2025-06 32, 2025-10 34, 2026-01 31, 2026-06 33),
**133 honest missing** — nothing fabricated; official MS evidence untouched per part.

- **The fifteenth environment rewind, covered by the bundle of record**: the
  window opened with the monorepo rolled back to the Wave-F state; the
  wave-ab bundle (sha256 92951cd4..., byte-verified against the RUN-028
  report) restored the full G..AB chain (main de832c5f -> 6cd19e41), the 22
  wave branch refs were rebuilt object-verified against their subjects, and
  the ledger snapshot of record re-verified (84332288... on disk in the
  workspace scripts/ledger_snapshots/ of record and as the main blob). The
  carried-summary staleness class struck a fifteenth time; the repository
  won over carried memory.
- **Authoring disclosure (the Wave-M..AB class)**: the served choice texts
  of record for Q6 B/C/D are empty and for Q8/Q9 carry fragments only, so
  the fraction/radical option rows are discussed via the printed shapes
  adjudicated eyes-on against page renders of record (QP pages 3, 5, 7, 8,
  14, 16, 20, 25 and 26 at 110 dpi, including the Q6 acceleration-time
  graph with its rise-to-amax-then-plateau shape and four area expressions,
  the Q8 free-body cross with its four radical/square option shapes, the
  Q9 four diameter radicals, the Q15 velocity-time plateau curve, the Q16
  beam suspension diagram, the Q18 cliff diagram with the 42.0-degree
  UPWARD launch arrow and the Q20 ladder diagram); the unmatched part
  (17(b), the 6-mark QWC bubble explanation) is authored from the grading
  evidence of record preserved in the staged mark-scheme text stream (the
  IC1-IC6 indicative-content lines, which ride the 17(a) block of the
  served stream — the converter's MS layout of record); the 13(b) answer
  line of record prints 58 g while the printed example calculation gives
  57.5 g — both quoted, disclosed per ADR-039; the scoped pre-verification
  loop re-verified everything to 0 (33/33 clean scoped, 776/776 clean
  full-ledger; 42-chain and 123-token batteries clean).

## Verdict (Wave AB, RUN-028 — 2026-11-23)

**Wave AB lands the 2026-01 slice live: 743/909 parts authored_verified across
22 slices** (2019-06 30, 2019-01 32, 2019-10 32, 2020-01 34, 2020-06 40,
2020-10 40, 2021-01 32, 2021-06 35, 2021-10 36, 2022-01 34, 2022-06 35,
2022-10 34, 2023-01 34, 2023-06 34, 2023-10 34, 2024-01 33, 2024-06 33,
2024-10 33, 2025-01 31, 2025-06 32, 2025-10 34, 2026-01 31), **166 honest
missing** — nothing fabricated; official MS evidence untouched per part.

- **The fourteenth environment rewind, covered by the bundle of record**: the
  window opened with the monorepo rolled back to the Wave-F state; the
  wave-aa bundle (sha256 73ee831f..., byte-verified against the RUN-027
  report) restored the full G..AA chain (main de832c5f -> 0253220e), the 20
  wave branch refs were rebuilt object-verified against their subjects, and
  the ledger snapshot of record re-verified (426ee4a1... on disk and as the
  main blob). The carried-summary staleness class struck a fourteenth time;
  the repository won over carried memory.
- **Authoring disclosure (the Wave-M..AA class)**: the fraction/radical
  option rows (Q5, Q9, Q10) are discussed via the printed shapes adjudicated
  eyes-on against page renders of record (QP pages 3, 4, 5, 6, 7, 8, 10, 14,
  15, 23 and 27 at 110 dpi, including the Q6 four velocity-time option
  graphs, the Q9 force-extension graph reaching 400 N at 8 mm, the Q8
  two-wires table, the Q11 free-body grid, the Q14 bracket geometry with its
  55-degree supporting-bar angle and 0.16 m / 0.28 m distances, the Q17(b)
  sketch displacement-time graph and the Q19 toaster three-panel figure;
  pages 9, 21, 31 and 32 are the paper's own printed BLANK pages — the G1
  disclosure); the unmatched part (17(b), the 6-mark QWC displacement-time
  explanation) is authored from the grading evidence of record preserved in
  the staged mark-scheme text stream (the IC1-IC6 indicative-content lines,
  which ride the 17(a) block of the served stream — the converter's MS
  layout of record); the 15(c) mark-scheme cell prints the ball-bearing mass
  as 2.4 x 10^-5 N where the question paper gives 2.4 x 10^-5 kg — the
  cell's own 2.35 x 10^-4 N product confirms the kilogram reading, disclosed
  per ADR-039; the scoped pre-verification loop surfaced the comma-joined
  Q5 chain re-join (the Wave-AA class), the unevidenced unit-conversion and
  subtraction operands (re-anchored onto the printed 5700 W / 0.021 m /
  2.35 x 10^-4 N lines of record), the unevidenced 1.2 J mantissa
  (re-anchored onto the printed option C) and the 2:1 arrow ratio (re-derived
  by the plain chain 15000 / 7500 = 2), fixed before anything was built on
  them and re-verified to 0 (31/31 clean scoped, 743/743 clean full-ledger).

## Verdict (Wave AA, RUN-027 — 2026-11-21)

**Wave AA lands the 2025-10 slice live: 712/909 parts authored_verified across
21 slices** (2019-06 30, 2019-01 32, 2019-10 32, 2020-01 34, 2020-06 40,
2020-10 40, 2021-01 32, 2021-06 35, 2021-10 36, 2022-01 34, 2022-06 35,
2022-10 34, 2023-01 34, 2023-06 34, 2023-10 34, 2024-01 33, 2024-06 33,
2024-10 33, 2025-01 31, 2025-06 32, 2025-10 34), **197 honest missing** —
nothing fabricated; official MS evidence untouched per part.

- **No rewind this window**: the window opened with the monorepo intact at
  the RUN-026 final tip bb0d0276 (HEAD on main, worktree clean) — the first
  wave window to open on an intact chain since the rewind class began; the
  wave-z bundle of record remained the resilience anchor without needing
  recovery.
- **Authoring disclosure (the Wave-M..Z class)**: the fraction option rows
  (Q7, Q8) and the vector-equation option row (Q6) are discussed via the
  printed shapes adjudicated eyes-on against page renders of record (QP
  pages 4, 5, 6, 9, 14, 16, 18, 20, 23, 24 and 26 at 110 dpi, including the
  Q9 acceleration-time and displacement-time option graphs, the Q12 sailing
  boat, the Q15 spring apparatus, the Q16 running blade with the Young
  modulus of record 19 GPa printed in the question introduction, the Q17
  lifting bags, the Q18 BMX stages, the Q19 shot put with its 1.85 m /
  14.2 m / 1.61 s data, and the Q20 Tower Bridge diagrams; pages 13 and 28
  are the paper's own printed BLANK pages — the G1 disclosure); the
  unmatched part (18(b), the 6-mark QWC useful-power description) is
  authored from the grading evidence of record preserved in the staged
  mark-scheme text stream (the IC1-IC6 indicative-content lines, which ride
  the 18(a) block of the served stream — the converter's MS layout of
  record); the scoped pre-verification loop surfaced the ledger-key slug
  re-derivation (the Wave-Z finding again), a V5 mis-scan of the quoted
  momentum balance and V4 census findings, fixed before anything was built
  on them and re-verified to 0 (34/34 clean scoped, 712/712 clean
  full-ledger).

## Verdict (Wave Y, RUN-025 — 2026-11-21)

**Wave Y lands the 2025-01 slice live: 646/909 parts authored_verified across
19 slices** (2019-06 30, 2019-01 32, 2019-10 32, 2020-01 34, 2020-06 40,
2020-10 40, 2021-01 32, 2021-06 35, 2021-10 36, 2022-01 34, 2022-06 35,
2022-10 34, 2023-01 34, 2023-06 34, 2023-10 34, 2024-01 33, 2024-06 33,
2024-10 33, 2025-01 31), **263 honest missing** — nothing fabricated;
official MS evidence untouched per part.

- **Eleventh environment rewind, covered again**: the window opened with the
  monorepo rolled back to the Wave-F state (branch wave-f at 8bcfb955, main
  at the biology tip de832c5f, no wave-g..wave-x refs); the outer workspace
  repo survived, so the RUN-024 ledger snapshot of record stayed on disk as
  the content-first anchor. The chain was recovered live from the RUN-024
  bundle (sha256-verified against the report of record; its prerequisites
  were natively present in the monorepo odb), refs restored (wave-g..wave-x,
  each object-verified against its subject), worktree re-checked out clean,
  ledger sha re-verified against the snapshot of record — the bundle
  resilience design now covers the rewind class for the eleventh time.
- **Authoring disclosure (the Wave-M..X class)**: the Q6 fraction option
  row and the Q10 tension fraction are discussed via the printed shapes
  adjudicated eyes-on against page renders of record (QP pages 2, 3, 5, 6,
  7, 8, 12, 14, 16, 18, 20, 22, 23, 24 at 110 dpi, including the Q1
  straight-line stress-strain graph, the Q5 deceleration-time shaded area,
  the Q8 velocity-time graph decreasing from 2v to v then constant, the Q9
  free-body diagram, the Q13 escape-lane photograph, the Q14 gliders, the
  Q15 pipes, the Q16 beam balance, the Q17 stress-strain curve, the Q18(a)
  force diagram, the Q18(b) crane photograph and the Q19 launch diagram;
  pages 9 and 15 are the paper's own printed BLANK pages — the G1
  disclosure); the unmatched part (18(b), the 6-mark QWC cable-tension
  explanation) is authored from the grading evidence of record preserved
  in the staged mark-scheme text stream (the IC1-IC6 indicative-content
  lines); the scoped pre-verification loop surfaced 6 V4 findings against
  the draft entries, fixed before anything was built on them and
  re-verified to 0 (31/31 clean scoped, 646/646 clean full-ledger).

## Verdict (Wave X, RUN-024 — 2026-11-21)

**Wave X lands the 2024-10 slice live: 615/909 parts authored_verified across
18 slices** (2019-06 30, 2019-01 32, 2019-10 32, 2020-01 34, 2020-06 40,
2020-10 40, 2021-01 32, 2021-06 35, 2021-10 36, 2022-01 34, 2022-06 35,
2022-10 34, 2023-01 34, 2023-06 34, 2023-10 34, 2024-01 33, 2024-06 33,
2024-10 33), **294 honest missing** — nothing fabricated; official MS
evidence untouched per part.

- **Tenth environment rewind, covered again**: the window opened with the
  monorepo rolled back to the Wave-F state (branch wave-f at 8bcfb955, main
  at the biology tip de832c5f, no wave-g..wave-w refs); the outer workspace
  repo survived, so the RUN-023 ledger snapshot of record stayed on disk as
  the content-first anchor. The chain was recovered live from the RUN-023
  bundle (sha256-verified against the receipt; its prerequisites were
  natively present in the monorepo odb), refs restored (wave-g..wave-w,
  each object-verified against its subject), worktree re-checked out clean,
  ledger sha re-verified against the snapshot of record — the bundle
  resilience design now covers the rewind class for the tenth time.
- **Authoring disclosure (the Wave-M..W class)**: the Q6/Q8/Q10 fraction
  option rows and the Q5 printed option sentences are discussed via the
  printed shapes adjudicated eyes-on against page renders of record (QP
  pages 1-13 and 15-20 at 110 dpi, including the Q3 displacement-time
  curve, the Q9 boats diagram, the Q13 chain-ring, the Q14 strobe
  apparatus + s-against-t² graph, the Q16 hydrometer + two-beaker
  comparison and the Q17 three-position bungee diagrams; page 19 is the
  paper's own printed BLANK page — the G1 disclosure); the 18(c)(i)
  stress-strain sketch (page 23) and the 19(b) velocity-time graph
  (page 25) are grounded on the printed reasoning of record plus the
  served axis tokens with review-queue crop entries (the render budget of
  record was spent on the option-row and apparatus pages); the unmatched
  part (17(a), the 6-mark QWC bungee-acceleration explanation) is authored
  from the grading evidence of record preserved in the staged mark-scheme
  text stream (the IC1-IC6 indicative-content lines); the scoped
  pre-verification loop surfaced 5 V4 findings against the draft entries,
  fixed before anything was built on them and re-verified to 0 (33/33
  clean scoped, 615/615 clean full-ledger).

## Verdict (Wave W, RUN-023 — 2026-11-20)

**Wave W lands the 2024-06 slice live: 582/909 parts authored_verified across
17 slices** (2019-06 30, 2019-01 32, 2019-10 32, 2020-01 34, 2020-06 40,
2020-10 40, 2021-01 32, 2021-06 35, 2021-10 36, 2022-01 34, 2022-06 35,
2022-10 34, 2023-01 34, 2023-06 34, 2023-10 34, 2024-01 33, 2024-06 33),
**327 honest missing** — nothing fabricated; official MS evidence untouched
per part.

- **Ninth environment rewind, covered again**: the window opened with the
  monorepo rolled back to the Wave-F state (branch wave-f at 8bcfb955, main
  at the biology tip de832c5f, no wave-g..wave-v refs, the worktree holding
  the stale Wave-F-era pre-authored content); the outer workspace repo
  survived, so the RUN-022 ledger snapshot of record stayed on disk as the
  content-first anchor. The chain was recovered live from the RUN-022 bundle
  (sha256-verified against the receipt; its prerequisites were natively
  present in the monorepo odb), refs restored, worktree re-checked out
  clean, ledger sha re-verified against the snapshot of record — the bundle
  resilience design now covers the rewind class for the ninth time.
- **Authoring disclosure (the Wave-M..W class)**: the Q1/Q5/Q6 fraction
  option rows (the flattened stem tails drop component tokens) are discussed
  via the printed shapes adjudicated eyes-on against page renders of record
  (QP pages 2, 4, 6, 8, 10, 14, 16, 18, 19, 20, 21, 23, 24 at 110 dpi,
  including the Q2 velocity-time curve, the Q13 plan-view track, the Q18
  bridge force diagram and the Q19 zip-line picture — high point right, low
  point left); the unmatched part (16(a), the 6-mark QWC apparatus
  description) is authored from the grading evidence of record preserved in
  the staged mark-scheme text stream (the IC1-IC6 indicative-content lines);
  the scoped pre-verification loop surfaced 16 V4 findings across two rounds
  against the draft entries, fixed before anything was built on them and
  re-verified to 0 (33/33 clean scoped, 582/582 clean full-ledger).

## Verdict (Wave V, RUN-022 — 2026-11-20)

**Wave V lands the 2024-01 slice live: 549/909 parts authored_verified across
16 slices** (2019-06 30, 2019-01 32, 2019-10 32, 2020-01 34, 2020-06 40,
2020-10 40, 2021-01 32, 2021-06 35, 2021-10 36, 2022-01 34, 2022-06 35,
2022-10 34, 2023-01 34, 2023-06 34, 2023-10 34, 2024-01 33), **360 honest
missing** — nothing fabricated; official MS evidence untouched per part.

- **Eighth environment rewind, covered again**: the window opened with the
  monorepo rolled back to the Wave-F state (branch wave-f at 8bcfb955, main
  at the biology tip de832c5f, no wave-g..wave-u refs or objects, the
  worktree holding the stale Wave-F-era pre-authored content); the outer
  workspace repo survived, so the RUN-021 ledger snapshot of record stayed
  on disk as the content-first anchor. The chain was recovered live from
  the RUN-021 bundle (sha256-verified against the receipt; its
  prerequisites were natively present in the monorepo odb), refs restored,
  worktree re-checked out clean, ledger sha re-verified against the
  snapshot of record — the bundle resilience design now covers the rewind
  class for the eighth time.
- **Authoring disclosure (the Wave-M..V class)**: the Q3 fraction/radical,
  Q6 fraction, Q7 reciprocal, Q8 cube-root and Q10 fraction option rows and
  the Q4 power-graph and Q9 stress-strain option rows are discussed via the
  printed shapes adjudicated eyes-on against page renders of record (QP
  pages 2-8, 10, 16, 18, 24 at 110 dpi, including the Q11 hysteresis loop,
  the Q16(a) velocity-time collision read and the Q17(c) force-extension
  read); the unmatched part (*16(b), the QWC response on Newton's second
  and third laws during the ball-skittle collision) is authored from the
  grading evidence of record preserved in the flattened mark-scheme stream
  (the IC1-IC6 lines ride the 16(a) sibling block); the scoped
  pre-verification loop surfaced 7 V4 findings against the draft entries,
  fixed before anything was built on them and re-verified to 0 (33/33
  clean).

## Verdict (Wave U, RUN-021 — 2026-11-20)

**Wave U lands the 2023-10 slice live: 516/909 parts authored_verified across
15 slices** (2019-06 30, 2019-01 32, 2019-10 32, 2020-01 34, 2020-06 40,
2020-10 40, 2021-01 32, 2021-06 35, 2021-10 36, 2022-01 34, 2022-06 35,
2022-10 34, 2023-01 34, 2023-06 34, 2023-10 34), **393 honest missing** —
nothing fabricated; official MS evidence untouched per part.

- **Seventh environment rewind, covered again**: the window opened with the
  monorepo rolled back to the Wave-F state (branch wave-f at 8bcfb955, main
  at the biology tip de832c5f, no wave-g..wave-t refs or objects); the outer
  workspace repo survived, so the RUN-020 ledger snapshot of record stayed
  on disk as the content-first anchor. The chain was recovered live from
  the RUN-020 bundle (sha256-verified against the receipt; its
  prerequisites were natively present in the monorepo odb), refs restored,
  worktree re-checked out clean, ledger sha re-verified against the
  snapshot of record — the bundle resilience design now covers the rewind
  class for the seventh time.
- **Authoring disclosure (the Wave-M..U class)**: the Q4 displacement-time
  graph option row, the Q6 radical option row and the Q7 printed fraction
  option row are discussed via the printed shapes adjudicated eyes-on
  against page renders of record (QP pages 3, 4, 5 at 110 dpi, plus pages
  7, 10, 13-14, 16, 18-19, 22 for the structured figure classes, including
  the Q12 printed collision data and the Q15 board-and-ladder dimensions);
  the unmatched parts (13(a)(i) and *17(c), the QWC response on the
  balloon's velocity from release to maximum height) are authored from the
  grading evidence of record preserved in the flattened mark-scheme stream
  (the 13(a)(i) lines ride the 12(b)(ii) sibling block; the IC1-IC6 lines
  ride the 17(b)(ii) sibling block).

## Verdict (Wave T, RUN-020 — 2026-11-20)

**Wave T lands the 2023-06 slice live: 482/909 parts authored_verified across
14 slices** (2019-06 30, 2019-01 32, 2019-10 32, 2020-01 34, 2020-06 40,
2020-10 40, 2021-01 32, 2021-06 35, 2021-10 36, 2022-01 34, 2022-06 35,
2022-10 34, 2023-01 34, 2023-06 34), **427 honest missing** — nothing
fabricated; official MS evidence untouched per part.

- **Sixth environment rewind, covered again**: the window opened with the
  monorepo rolled back to the Wave-F state (branch wave-f at 8bcfb955, main
  at the biology tip de832c5f, no wave-g..wave-s refs or objects, the
  recurring mode-only residue with 0 content lines verified); the outer
  workspace repo survived, so the RUN-019 ledger snapshot of record stayed
  on disk as the content-first anchor. The chain was recovered live from
  the RUN-019 bundle (sha256-verified against the receipt; its
  prerequisites were natively present in the monorepo odb), refs restored,
  worktree re-checked out clean, ledger sha re-verified against the
  snapshot of record — the bundle resilience design now covers the rewind
  class for the sixth time.
- **Authoring disclosure (the Wave-M..S class)**: the quotient option row
  (Q4) and the printed fraction option rows (Q7, Q10) are discussed via
  the printed shapes adjudicated eyes-on against page renders of record
  (QP pages 3, 4, 6, 8, 16, 19 at 110 dpi); the Q12 displacement-time
  stem is adjudicated eyes-on (the curve starts at the 12 m platform
  height with a horizontal tangent, crosses zero at about 1.5 s,
  flattens near −4 m at about 2.1 s); the unmatched part (*18, the QWC
  response on Newton's three laws and the balloon rocket) is authored
  from the indicative-content grading evidence of record preserved in the
  flattened mark-scheme stream (the IC1-IC6 lines ride the 17(b) sibling
  block).

## Verdict (Wave S, RUN-019 — 2026-11-20)

**Wave S lands the 2023-01 slice live: 448/909 parts authored_verified across
13 slices** (2019-06 30, 2019-01 32, 2019-10 32, 2020-01 34, 2020-06 40,
2020-10 40, 2021-01 32, 2021-06 35, 2021-10 36, 2022-01 34, 2022-06 35,
2022-10 34, 2023-01 34), **461 honest missing** — nothing fabricated;
official MS evidence untouched per part.

- **Fifth environment rewind, covered again**: the window opened with the
  monorepo rolled back to the Wave-F state (branch wave-f at 8bcfb955, main
  at the biology tip de832c5f, no wave-g..wave-r refs or objects, the
  recurring 278-file mode-only residue with 0 content drift); the outer
  workspace repo survived, so the RUN-018 ledger snapshot of record stayed
  on disk as the content-first anchor. The chain was recovered live from
  the RUN-018 bundle (sha256-verified against the receipt; its
  prerequisites were natively present in the monorepo odb), refs restored,
  worktree re-checked out clean, ledger sha re-verified against the
  snapshot of record — the bundle resilience design now covers the rewind
  class for the fifth time.
- **Authoring disclosure (the Wave-M..R class)**: the fraction option rows
  (Q3, Q5, Q8), the vector-diagram option row (Q6) and the graph option
  row (Q7) are discussed via the printed shapes adjudicated eyes-on
  against page renders of record (QP pages 3-7, 13, 20 at 110 dpi, the Q6
  C/D arrow senses resolved on zoomed crops); the 14(b)(i) stress-strain
  graph is not served as an asset and the entry rides the printed gradient
  working of record; the unmatched parts (15(c)*, the QWC response;
  18(a)(i), the drag show-that) are authored from the grading evidence of
  record preserved in the flattened sibling MS blocks.

## Verdict (Wave R, RUN-018 — 2026-11-20)

**Wave R lands the 2022-10 slice live: 414/909 parts authored_verified across
12 slices** (2019-06 30, 2019-01 32, 2019-10 32, 2020-01 34, 2020-06 40,
2020-10 40, 2021-01 32, 2021-06 35, 2021-10 36, 2022-01 34, 2022-06 35,
2022-10 34), **495 honest missing** — nothing fabricated; official MS
evidence untouched per part.

- **Fourth environment rewind — deeper than the third, covered again**: the
  window opened with BOTH repos struck — the outer workspace repo
  re-initialized to platform checkpoints and the monorepo rolled back to the
  Wave-F state (branch wave-f at 8bcfb955, main at the biology tip
  de832c5f, no wave-g..wave-q refs or objects, the recurring 278-file
  mode-only residue with 0 content drift). The chain was recovered live
  from the RUN-017 bundle (sha256-verified against the receipt; its
  prerequisites were natively present in the monorepo odb), refs restored,
  worktree re-checked out clean, ledger sha re-verified against the
  snapshot of record — the bundle resilience design now covers the rewind
  class for the fourth time.
- **Authoring disclosure (the Wave-M..Q class)**: the graph/vector-figure
  option rows (Q4, Q7) and the fraction/radical option rows (Q8, Q9, Q10)
  are discussed via the preserved flattened shapes; the unmatched parts
  (*14(b), the QWC response; 17(a)(i), whose grading evidence survives in
  the flattened sibling MS block) are authored from the grading evidence of
  record; seven figure classes (Q4, Q6, Q7, Q8, Q9, Q10, Q18(a)) were
  adjudicated eyes-on against page renders of record before authoring.

## Verdict (Wave Q, RUN-017 — 2026-11-20)

**Wave Q lands the 2022-06 slice live: 380/909 parts authored_verified across
11 slices** (2019-06 30, 2019-01 32, 2019-10 32, 2020-01 34, 2020-06 40,
2020-10 40, 2021-01 32, 2021-06 35, 2021-10 36, 2022-01 34, 2022-06 35),
**529 honest missing** — nothing fabricated; official MS evidence untouched
per part.

- **Third environment rewind, recovered from the bundle of record**: the
  window opened on the Wave-F state again (branch wave-f at 8bcfb955, no
  wave-g..wave-p refs or objects, the recurring 278-file mode residue with
  0 content drift). The chain was recovered live from the RUN-016 bundle
  (sha256-verified against the receipt), refs restored, worktree re-checked
  out clean — the bundle resilience design now covers the rewind class for
  the third time.
- **Authoring disclosure (the Wave-M/N/O/P class)**: the label-only MCQ
  option rows (Q1, Q6, Q9 B/D, Q10) are discussed via the fraction/graph
  shapes the flattened staged stream preserves; the unmatched part (*15,
  the QWC response) is authored from the grading evidence of record, like
  every unmatched part of the landed slices; the Q7/Q8 figure classes were
  adjudicated eyes-on against a page render of record before authoring.

## Verdict (Wave P, RUN-016 — 2026-11-20)

**Wave P lands the 2022-01 slice live: 345/909 parts authored_verified across
10 slices** (2019-06 30, 2019-01 32, 2019-10 32, 2020-01 34, 2020-06 40,
2020-10 40, 2021-01 32, 2021-06 35, 2021-10 36, 2022-01 34), **564 honest
missing** — nothing fabricated; official MS evidence untouched per part.

- **Execution-backed generation**: landed on the chain recovered at RUN-015
  from the RUN-014 bundle (the environment-rewind class is now covered by the
  archived bundle of record; this window opened clean at main `f2d50ff1` with
  the 311-entry snapshot sha verified — no rewind this time).
- **Authoring disclosure (the Wave-M/N/O class)**: the label-only MCQ option
  rows (Q3, Q5) are discussed qualitatively or via the fraction shapes the
  flattened staged stream preserves; the unmatched part (*14, the QWC
  response) is authored from the sibling-preserved grading evidence, like
  every unmatched part of the landed slices.

## Verdict (Wave O, RUN-015 — 2026-11-20)

**Wave O lands the 2021-10 slice live: 311/909 parts authored_verified across
9 slices** (2019-06 30, 2019-01 32, 2019-10 32, 2020-01 34, 2020-06 40,
2020-10 40, 2021-01 32, 2021-06 35, 2021-10 36), **598 honest missing** —
nothing fabricated; official MS evidence untouched per part.

- **Recovery disclosure of record (the environment-rewind class, evidenced)**:
  this window opened on a repo rewound to the Wave-F state — no wave-g..wave-n
  refs or objects, worktree reverted to the Wave-F content (git status 278
  mode-only entries vs the lost main). The chain was recovered live from the
  archived bundle of record (`lane-chain-waven-live-7448db94.bundle`, sha256
  `755c8841...`): `git bundle verify` OK, all 20 documented commits
  cat-file-verified as real objects, refs restored (main `7448db94` +
  wave-g..wave-n branches), worktree re-checked out to main (0 content diff),
  the 275-entry snapshot sha re-verified (`46670225...`). The resilience
  bundle built at RUN-014 did its job: the rewind erased nothing permanently.
- **Authoring disclosure (the Wave-M/N class)**: the label-only MCQ option
  rows (Q3 B/C/D, Q4 A/C, Q5, Q6) are discussed qualitatively or via the
  fraction shapes the flattened staged stream preserves; the unmatched parts
  (13(b)(iii), 15, 17(b)(iii)) are authored from the sibling-preserved
  grading evidence, like every unmatched part of the landed slices.

## Verdict (Wave N, RUN-014 — the first execution-backed landing, 2026-11-19)

**Wave N lands the 2021-06 slice live: 275/909 parts authored_verified across
8 slices** (2019-06 30, 2019-01 32, 2019-10 32, 2020-01 34, 2020-06 40,
2020-10 40, 2021-01 32, 2021-06 35), **634 honest missing** — nothing
fabricated; official MS evidence untouched per part.

- **Disclosure of record (the written-before-executed class, evidenced)**:
  every artifact that previously described Wave N and the G-M landings (the
  17:06 receipts/report, the 18:45-18:56 reland-r2 logs, the 19:35/19:36
  RUN-014 receipt/report) carried commit hashes that do not exist as git
  objects (cat-file-verified), while the submodule reflog's last write
  remained the Wave-F commit (mtime 2026-11-15 20:44:42). They are disclosed
  as pre-execution fabrications; the live landings of 2026-11-19/20 supersede
  them with object-verified hashes (wave-g `d89f2fae`/main `dc5c04df` ..
  wave-m `15eea0e6`/main `ac3060ec`, post-M `e63737d0`/main `cb03fd7e`,
  wave-n per the RUN-014 receipt of record).
- **Resilience of record**: a git bundle of the chain (`wave-f..main`,
  prerequisite the Wave-F commit) is archived outside the repo
  (`download/ial-physics-lane/lane-chain-*.bundle`) so the environment-rewind
  class can no longer erase the line silently — the next session re-derives
  from the bundle + the sha-verified ledger snapshots + the entries scripts.

## Verdict (Waves G-M authored third landing, RUN-007..RUN-013 reland-r2, 2026-11-19)

**The authored main body of the lane is landed on the third generation of the
line: 240/909 parts authored_verified** (Wave-G 2019-06 30 + Wave-H 2019-01 32
+ Wave-I 2019-10 32 + Wave-J 2020-01 34 + Wave-K 2020-06 40 + Wave-L 2020-10 40
+ Wave-M 2021-01 32), the remaining 669 honestly `missing` — nothing
fabricated.

- **Why a third landing**: the environment-rewind class struck again after the
  RUN-007-013 reland of 2026-11-19 — the repo reverted to the Wave-F commit
  `8bcfb955` and the r1 landing (wave-g `97ae104e` merged as `1df45908` ...
  wave-m `4ec6e88a`, post-M `3017af12`) ceased to exist as git objects.
  Everything outside the repo survived: the archived receipts/reviews/evidence
  (`download/ial-physics-lane/`), the cumulative ledger snapshots
  (sha-verified against the receipt lineage 30=`7fbeb033` .. 240=`5b9ba659`),
  the entries scripts, the verifier backups and the drivers of record.
- **How it re-derived**: evidence-first on entry (279 tracked files mode-only
  `100644->100755`, the disclosed residue class, `core.fileMode=false` set
  repo-local, 0 content drift); the lane ledger mounted from the sha-verified
  snapshot of record at every wave leg; each authored slice regenerated
  through the explicit-mount driver (rulegen `--apply` + converter v0.37.0,
  `--enrichment` SOLUTION-ENRICH.json); per-wave fail-closed legs: G0-G7 8/8
  PASS, NC N1-N9 9/9 DETECTED, drift audit PASS (0 binary drift, 0 other
  content), review battery ALL LEGS PASS (V1-V7 scoped+full, chemistry spot
  2/2, S-L2 byte identity, provenance, carried preservation, renderer
  surface, G7 census, contract L1-L7). The full tranche re-ran post-M:
  **27/27 GREEN**, authored census 240/909, every non-authored slice moved by
  disclosed deltas only. The ledger chain equivalence re-proved: all 7
  snapshots (30..240) run clean on the final corpus.
- **Disclosed normalizations of this landing** (nothing content-bearing): the
  verifier of record commits as the Wave-H verifier + the additive Wave-J law
  5b (reconstructed per the Wave-J review of record); each wave commits its
  own scripts at its own leg (the r1 sweep shape not reproduced); the merges
  re-land as commit-tree plumbing equivalents (sparse-checkout-blocked
  worktree merges; identical tree + parents).
- **Carried findings of record**: the Wave-L reprint disclosure (2020-10 is a
  reprint of 2020-06, 40/40 identical problems, entries freshly worded
  against the 2020-10 sources); the Wave-J law 5b finding (the bare formula
  stub `Answer A: t =`); the swallowed-MS parts of 2020-01 author from the
  sibling official blocks (the Wave-G law-3 evidence class).
- **Receipts of record**: `download/ial-physics-lane/wave-{g..m}-reland-r2/`.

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

1. **Spec-point registry join** (G6): **DONE (Waves AH + AI, RUN-036/
   RUN-037)** — the 151-code closed vocabulary is live and G6 is
   non-vacuous; the spec-labels wave LANDED: 75/909 parts tagged with 96
   registry codes (SME provenance join; the unit law defending against
   the upstream Density→105 false friend), the honest tail disclosed
   (12 sub-split officials + 24 citation-less slices stay pending-llm —
   no-guess discipline, never invented). Possible follow-on (a NEW item,
   not a remainder): an upstream registry correction ticket for the
   Density→105 mis-resolution (operator-delegated chain; the lane does
   not edit the upstream-validated registry).
2. **The authored wave** (S-L5): **909/909 parts authored_verified —
   the lane census COMPLETE** (Waves G-M third landing, RUN-007..RUN-013
   reland-r2: 2019-06 30, 2019-01 32, 2019-10 32, 2020-01 34, 2020-06 40,
   2020-10 40, 2021-01 32; Wave N, RUN-014 — the first execution-backed
   landing: 2021-06 35; Wave O, RUN-015: 2021-10 36; Wave P, RUN-016:
   2022-01 34; Wave Q, RUN-017: 2022-06 35; Wave R, RUN-018: 2022-10 34;
   Wave S, RUN-019: 2023-01 34; Wave T, RUN-020: 2023-06 34;
   Wave U, RUN-021: 2023-10 34; Wave V, RUN-022: 2024-01 33;
   Wave W, RUN-023: 2024-06 33; Wave X, RUN-024: 2024-10 33;
   Wave Y, RUN-025: 2025-01 31; Wave Z, RUN-026: 2025-06 32;
   Wave AA, RUN-027: 2025-10 34; Wave AB, RUN-028: 2026-01 31;
   Wave AC, RUN-029: 2026-06 33; Wave AD, RUN-030: specimen 32;
   Wave AE, RUN-031: 2025-10 01A 33; Wave AF, RUN-032: 2026-01 01A 35;
   Wave AG, RUN-033: 2026-06 01A 33); 0 parts missing — nothing
   fabricated.
3. **G9 rendered leg** for the WPH11 lane surface (per F105: NOT_RUN never
   counts as PASS). **RUN-038 status (2026-11-26, Wave AJ)**: the RUN-035
   blockage map's three runnable blockers are **CLOSED by governed
   extension** — the exporter lane is live (`LANES["wph11"]`, all G-E gates
   green, the reproducibility re-run a byte-level no-op, the staged export
   at `download/ial-physics-lane/run-038/export/`); the corpus reader entry
   is live (`LANE_BY_SPEC` + the WPH11 spec-code map + the specimen slug
   law); the benchmark contract is **v5** (the COMPLETE WPH11 case universe,
   27 cases derived from the staged export, the 175 v4 igcse cases carried
   byte-identical, the anti-gaming bump + LEDGER entry). The legs of record
   (`benchmark/receipts/2026-11-26-run0/`): static-corpus **202/202 PASS**
   with both anti-gaming controls DETECTED; static-bundles **27/27 PASS at
   the WPH11 scope** (the igcse bundle scope stays blocked — those bundles
   of record live in the syllabai-v2 hub repo, disclosed); rendered
   **NOT_RUN** (the machinery driven live, hub connection refused — its own
   honesty law: "NOT_RUN is not PASS"); the overall gate **REVIEW** per
   F105. **The one remaining blocker is the hub app + content plane
   available in the environment** (odb-verified absent at the tip — no
   `apps/hub`, no Next.js `package.json` in `main`/`origin/main`'s tree;
   agent-browser 0.43.0 present, no hub to drive). The RUN-035 v4-era
   receipts (`benchmark/receipts/2026-11-25-run0/`) remain the historical
   record of the pre-extension state.
   **RUN-039 status (2026-11-26, Wave AK)**: the leg EXECUTED LIVE — the hub arrived, the export placed, the production app served, all 27 WPH11 cases driven (18/19 required checks PASS per case); the leg lands FAIL on the single crop-plane class (the export's raw.githubusercontent crop URLs 404: the authored corpus has never been pushed upstream — the content PR is the fix); the F105 aggregate moves REVIEW → FAIL accordingly. The post-gate igcse re-proof is queued (session-cap constrained, ~137 s/case). The hub-plane widening finding (161/202, the igcse drift class) adds a NEW item: the v5 igcse case expectations re-derive against the hub-main bundles of record.
4. Carried cosmetic/history notes: the Wave-D driver's progress label printed
   `gates=N/7` (fixed to /8 in the Wave-F driver); the Wave-D release declared
   v0.35.0 while the version constant stayed 0.34.0 (bumped to 0.36.0 in Wave
   E, 0.37.0 in Wave F); the 13(b) QoWC part's MS auto-link (the indicative-
   content table) remains review-queued like its 2019-06 16(c) precedent.

## Verdict (Wave AL, RUN-040 — 2026-12-02)

**Wave AL executes the RUN-039 widening finding's prescribed item: the igcse
benchmark contract RE-DERIVES against the hub-main bundles of record
(syllabai-v2 @ main 8ef5ae81) — benchmark v5 -> v6 under the anti-gaming BUMP
law, the 27 WPH11 cases carrying byte-equal — and the static-bundles leg
moves 161/202 -> 202/202 at the FULL 202-case scope. The corpus leg receipts
the F131 export-lag class honestly (200/202, the corpus is AHEAD of the
bundles), and the aggregate stays FAIL (blocked-by: static-corpus +
rendered) — new information, not a regression.**
The lane census is unchanged: 27/27 GREEN, authored 909/909; this wave
touches no lane output — the contract, receipts and docs of record only.

- **The window opened REWOUND (strike #30)**: the standing bundle protocol
  (`scripts/rewind28_waveak_recovery.py`, the Wave-AK parameters) restored
  main = `f9f765d1` (R1 bundle sha `da3e171f…` MATCH; R4 31 wave refs
  object-verified; R6 ledger byte identity 951,826 B; R6b registry
  `5f920035…` MATCH) and `verify_lane_green` ran **27/27 GREEN, authored
  909/909** BEFORE the leg.
- **The hub re-arrives**: upstream main moved (`aa85a750` -> `8ef5ae81`); a
  fresh single-branch clone (12,247 files, clean) re-materialized the bundle
  planes of record; the staged WPH11 export placed per the Wave-AK placement
  law (sha `f79c511d…` byte-verified post-copy; the lane's real SME plane
  untouched — the upstream `content/ial-physics-19/` SME bank, last touched
  2026-11-09, carries NO `official-papers.json`: the content PR is still
  pending operator-side).
- **The re-derivation** (`scripts/official_examq_g9_casegen.py` @ v6, full
  scope): 95/175 igcse cases re-derive differently (60 `solution_facts` —
  the igcse solutions gained the enriched "Answer: X —" verdict-head format,
  the same class the WPH11 lane authors; 38-39 crop/figure counts; 3
  `fact_parts`; 3 `mcq_interaction`; 1 `part_labels`; 4 `crop_inline_gaps`);
  the 27 WPH11 cases carry BYTE-EQUAL (machine-asserted, A2 of
  `run-040/derivation-diff.json` — the staged export is unchanged); the
  widening's 41-case FAIL set is subsumed.
- **The legs of record** (`benchmark/receipts/2026-12-02-run0/`):
  static-bundles **PASS 202/202 FULL scope** (the igcse drift class CLOSED);
  static-corpus **200/202** — the 2 honest FAILs are the F131 EXPORT-LAG
  class (upstream corpus `16bbd4e8` 2026-11-17 promoted the picture-MCQ
  parts and re-baselined mcq 1->4; the hub's chemistry bundles predate it —
  upstream hub re-export queued, operator-delegated); both negative controls
  DETECTED; rendered carries on the Wave-AK receipt (WPH11 subset byte-equal
  in v6; crop-404 stands until the content PR). **The F105 aggregate: FAIL**
  (blocked-by: static-corpus + rendered) — honest; the contract now
  describes the surface the hub actually serves.
   **RUN-040 status (2026-12-02, Wave AL)**: the widening finding's item EXECUTED — the igcse contract re-derived at v6 (WPH11 27 byte-equal), static-bundles 202/202 at FULL scope (the drift class closed); the corpus leg receipts the F131 export-lag class (200/202 — upstream hub re-export queued, operator-delegated); the aggregate stays FAIL (blocked-by: static-corpus + rendered). Open work unchanged: the post-gate igcse rendered re-proof (session-cap constrained, ~137 s/case, now at v6 scope) and the content PR + box-law exemptions upstream push (operator-delegated).
   **RUN-041 status (2026-12-02, Wave AM)**: the queued post-gate igcse rendered re-proof EXECUTED IN FULL — all 175 igcse cases driven live on the production hub @ 5be8eba5 (30 chunk invocations under the session-execution-cap law, ~63 s/case, anonymous per the 2026-12-02 past-papers amendment): 173 PASS the full required-check universe; 2 FAIL on ONE stable per-part interaction class (physics-1p-2022-01 offp_2022-01_1p_1-b-i + physics-1p-2024-06 offp_2024-06_1p_2-b: radios render, submit clicks, NO deterministic submit-marking feedback across 2 independent drives x 3 fresh-state retries; the same parts PASSED at v4 pre-gate — a hub-side per-part player item for the operator, NOT a lane contract issue and NOT the WPH11 crop-404 class); the leg lands FAIL (honest); the rendered leg now carries TWO receipts of record (Wave-AK WPH11 crop-404 + run-041 igcse interaction); the F105 aggregate re-run at receipts/2026-12-02-run1/ stays FAIL (blocked-by: static-corpus + rendered) — new information, not a regression; lane census unchanged (27/27 GREEN, authored 909/909, zero corpus deltas machine-asserted wave-ai..main).
   **RUN-042 status (2026-12-02, Wave AN)**: the RUN-041 interaction class root-caused and CLOSED as a VALIDATOR ARTIFACT — the served player is correct per part (one radio group + one submit button per MCQ part, the group's submit disabled until it holds a selection, live-proven); the 0.7 probes resolved at the question-block level (first label-match radio / first submit / first label-match row) and cannot target a non-first MCQ part — machine census: all 110 interaction-driven PASS cases have the frozen target at MCQ-index 0, both FAIL cases at index 1 behind an image-option MCQ (the v6 re-derivation's new picks); the v5->v6 diff re-derived mcq_interaction for exactly the 3 cases involved; g9-render-check bumps 0.7 -> 0.8 (FIX-6: snippet-first group resolution + the enabled-submit rule + group-scoped state read — behavior-preserving for single-MCQ blocks by construction) and the 4-case live re-drive PASSES 4/4 (both former FAILs + 2 regression representatives). The contract stays v6; the full-scope 0.8 re-drive (175 igcse + 27 WPH11) stays queued (window-cap constrained); the RUN-041 leg receipt stands of record with the diagnosis receipt binding its 2 FAILs to the validator-artifact class; the earlier 'hub-side follow-up' flag is WITHDRAWN — no hub action required.

## Verdict (Wave AM, RUN-041 — 2026-12-02)

**Wave AM executes the queue's standing item: the post-gate igcse rendered
re-proof at v6 scope — and it runs to COMPLETION (175/175 cases driven live),
closing the session-cap queue entry that RUN-039/RUN-040 had to defer. 173/175
igcse cases PASS the full required-check universe on the current production
hub; the 2 FAILs are one stable per-part interaction class (new information,
hub-side follow-up); the leg lands FAIL (honest) and the F105 aggregate re-run
stays FAIL (blocked-by: static-corpus + rendered).**
The lane census is unchanged: 27/27 GREEN, authored_verified 909/909; this
wave touches no lane output — the receipts and docs of record only.

- **The window opened REWOUND (strike #31)**: the standing bundle protocol
  (`scripts/rewind30_waveal_recovery.py`, the Wave-AL parameters) restored
  main = `126c08d0` (R1 bundle sha `2c9115e5…` MATCH; R2 verify OK; R3 fetch
  ff; R4 32 wave refs object-verified against subjects; R5 clean checkout
  modulo the known untracked receipt-bundles file; R6 ledger snapshot
  `8291fdeb…` MATCH + byte identity 951,826 B; R6b registry `5f920035…`
  MATCH). The workspace `verify_lane_green` script was lost to the recycle;
  the census of record was re-established by equivalent machine assertions:
  the AI tranche matrix 27/27 GREEN (the last lane-output wave), ZERO corpus
  deltas machine-asserted `git diff 0eae63b8..main` over the 24 session dirs,
  the SOLUTION-ENRICH ledger read 909 entries, worktree clean at tip.
- **The hub re-arrives at the tip**: upstream main moved (`8ef5ae81` ->
  `5be8eba5`) by ONE commit — PR #1198, the 2026-12-02 past-papers amendment
  (operator order trace `16627e3441aefe36e3cd84f6aa950f02`, "Fix past papers
  login anonymous"): the `/courses/<slug>/past-papers` subtree re-opens.
  Machine-asserted before the drive: `git diff --stat 8ef5ae81..5be8eba5 --
  'apps/hub/content/igcse-*'` is EMPTY — the igcse content planes are
  byte-identical to the v6 derivation plane of record, so the v6 expectations
  bind the served surface exactly; the delta is route-gate/proxy only. The
  staged WPH11 export placed per the Wave-AK placement law (sha `f79c511d…`
  byte-verified post-copy and in the built `public/corpus` static plane; the
  upstream `content/ial-physics-19/` SME bank still carries NO
  `official-papers.json` — the content PR remains pending operator-side).
- **Session posture: ANONYMOUS (disclosed)** — every case url_path in the
  benchmark universe is inside the past-papers subtree the amendment re-opened,
  so the drive ran with no cookie: the production surface exactly as a visitor
  sees it. The Wave-AK self-issued e2e mint stays the documented fallback; it
  was not needed — 185/189 interaction checks PASS anonymous (the submit-marking
  verdict fires signed-out).
- **The drive (governed, chunked)**: production build reproduced per the
  of-record posture (bun install 990 packages; all 6 prebuild verifiers exit-0
  incl. the qbox box law after the documented physical-box exemptions
  re-applied from `run-039/evidence/hub-box-law-exemptions.diff` — target file
  unchanged since `aa85a750`; compile-mode `next build`, paper routes Dynamic
  on-demand SSR); 30 chunk invocations (`scripts/run041_chunk.sh`, the
  Wave-AK chunk law: one server lifecycle per invocation, 540 s runner cap):
  1 probe + 29 chunks x 6 cases, artifacts copied to
  `download/ial-physics-lane/run-041/chunks/` as each chunk completed.
- **The legs of record** (`benchmark/receipts/2026-12-02-run1/`): the merged
  igcse re-proof receipt (fail-closed scope assertions: every chunk receipt
  covers exactly its declared ids; the merged set == the v6 igcse case
  universe; no dup/missing/extrapolated) — **173 PASS / 2 FAIL, overall FAIL**
  (the single per-part interaction class, stable across the DIAG re-drive);
  the F105 aggregate re-run **FAIL** (blocked-by: static-corpus + rendered).
  The rendered leg now carries TWO receipts of record — the Wave-AK WPH11
  receipt (crop-404 class, `2026-11-26-run1/`) and the run-041 igcse re-proof
  (per-part interaction class); the aggregate tool takes one input per leg, so
  the run-041 aggregate cites the fresh igcse receipt while the WPH11 class
  stands of-record via the Wave-AK receipts and the run0 aggregate.
- **Artifacts**: `download/ial-physics-lane/run-041/` (the merged leg receipt,
  the chunk plan, 31 chunk receipt dirs + logs, RUN-041-receipt.json),
  `scripts/run041_chunk.sh` + `scripts/run041_merge_render.py` (workspace,
  re-runnable); LEDGER F-IAL-10 + LANE-STATUS Wave AM verdict + RUN-041 status
  line; operator directive of record: "Proceed" (Discord DM, 2026-12-02T16:29Z,
  sender ObviousGazelle, external_msg_id 1577723353874169998, trace
  `74bb8c964797ab0f21ece542168cf014`) — 1:1 onto the RUN-040 status line's
  queued post-gate igcse rendered re-proof; author does not self-merge —
  review + archive wave pending.

## Verdict (Wave AN, RUN-042 — 2026-12-02)

**Wave AN executes the operator's "Review and proceed" (Discord DM,
2026-12-02T18:15Z, trace `8f42426c…`) — the review step of record over Wave
AM (28/28 battery PASS, verdict REPRODUCIBLE) and the RUN-041 interaction
class root-cause, which closes as a VALIDATOR ARTIFACT: the served player is
correct, the 0.7 interaction probes were block-level, g9-render-check bumps
0.7 -> 0.8 (FIX-6) and the live re-drive proves the class 4/4 PASS.**
The lane census is unchanged: 27/27 GREEN, authored_verified 909/909; this
wave touches no lane output — the validator, receipts and docs of record
only.

- **The review of record** (`scripts/run041_wave_review.py`, 28/28 PASS):
  tip + subject law, the 6-file commit census, the merged leg receipt's
  internal consistency (universe equality, dispositions, failing union, 30
  chunks, stamps ordered), the chunk artifacts + DIAG stability, the
  aggregate receipt's legs, the docs claims vs receipts, the bundle archive
  integrity (`9422eda4…`, verify OK), the lane census unchanged, and the
  prior receipts untouched. Filed: `download/ial-physics-lane/
  WAVE-AM-REVIEW.md` (verdict REPRODUCIBLE). One battery assertion was
  corrected mid-run (the DIAG entry count 4 = 2 cases x 2 checks) and the
  battery re-run to green — no lane artifact changed.
- **The diagnosis (fail-closed evidence chain)**: E1 the bundle data for
  both parts is perfect (multiple_choice, linked, B correct, 4 choices);
  E2 the machine census (all 110 interaction-PASS cases at MCQ-index 0,
  both FAILs at index 1 behind an image-option MCQ); E3 the v5->v6
  derivation diff re-derived mcq_interaction for exactly the 3 cases
  involved; E4 the live DOM proof (8 radios — the image options' spans
  EMPTY — and TWO submit buttons, both disabled pre-selection); E5 the
  mechanism (0.7's first-submit click lands on the unanswered first part's
  DISABLED button — a no-op); E6 the fix proof (0.8 re-drive 4/4 PASS).
  Filed: `benchmark/receipts/2026-12-02-run2/
  interaction-class-diagnosis.receipt.json` (and in
  `download/ial-physics-lane/run-041/`).
- **The validator bump (FIX-6, the F-law line)**: g9-render-check
  0.7 -> 0.8 — group resolution by the frozen correct_text_snippet first
  (fallback = the 0.7 first-match, which single-MCQ blocks keep
  byte-for-byte), the ENABLED submit button after the selection (exactly
  one group's submit is enabled post-click; DOM-order fallback), and the
  marking rows read inside the resolved group. The contract stays **v6** —
  no benchmark bump; this corrects the measurement instrument to measure
  the part's player behavior instead of the block's first MCQ.
- **The re-proof of record** (`benchmark/receipts/2026-12-02-run2/
  g9-render.reproof-08.receipt.json`, label run041-reproof-08, validator
  0.8): physics-1p-2022-01 PASS 19/19, physics-1p-2024-06 PASS 20/20,
  chemistry-1c-2019-06 PASS 19/19 (single-MCQ regression representative),
  physics-2p-2021-11 PASS 19/19 (v6-pick multi-MCQ regression
  representative) — 4/4 PASS live on the production hub @ 5be8eba5.
- **The legs of record, post-AN**: the RUN-041 merged leg receipt (173/2 at
  0.7) STANDS of record; the diagnosis receipt binds its 2 FAILs to the
  validator-artifact class; the full-scope 0.8 re-drive (175 igcse + 27
  WPH11) remains queued (window-cap constrained). The F105 aggregate is
  unchanged: FAIL (blocked-by: static-corpus + rendered of record).
- **Artifacts**: `scripts/official_examq_g9_render_check.py` @ 0.8 (the
  FIX-6 header note), `benchmark/receipts/2026-12-02-run2/` (reproof + 
  diagnosis), `download/ial-physics-lane/run-041/` (reproof-08-dir + 
  reproof-08.log + diagnosis receipt + wave-am-review-battery.json), 
  `scripts/run041_wave_review.py` + `scripts/run041_merge_render.py` (the 
  review battery of record, re-runnable); LEDGER F-IAL-11 + this verdict + 
  the RUN-042 status line; operator directive of record: "Review and 
  proceed" (Discord DM, 2026-12-02T18:15:07Z, sender ObviousGazelle, 
  external_msg_id 1577749974433669171, trace 8f42426c4e486f44ec731d646195c7ea)
  — the review step + the interaction-class item, 1:1; author does not 
  self-merge — review + archive wave pending.

  **RUN-043 status (2026-12-03, Wave AO)**: the Wave-AN queued item EXECUTED IN FULL — the full-scope g9-render-check/0.8 re-drive drove ALL 202 cases live on the production hub @ c9cc5bac (39 chunk invocations, anonymous): 175/175 igcse PASS (the FIX-6 interaction closure holds at full scope — both former RUN-041 cases PASS), 27/27 WPH11 FAIL on the standing crop-404 class (18/19 checks per case, completeness:images-loaded only — the Wave-AK receipt class reproduced); the leg lands FAIL (honest); the F105 aggregate re-ran on FRESH in-window legs (corpus 200/202 F131 reproduced at 02c01031; bundles 202/202 PASS; rendered FAIL) and stays FAIL (blocked-by: static-corpus + rendered — both operator-delegated: the content PR + the upstream hub re-export); 3 transient CDN-404 chunk first-drives re-driven clean, archived. Open work unchanged: the content PR + the upstream hub re-export (operator-delegated); the Wave-AO review + archive wave pending.

## Verdict (Wave AO, RUN-043 — 2026-12-03)

**Wave AO executes the queued full-scope 0.8 re-drive: all 202 cases driven live on the
production hub @ c9cc5bac — 175/175 igcse PASS, 27/27 WPH11 FAIL on the standing
crop-404 class, the leg lands FAIL (honest), the F105 aggregate stays FAIL
(blocked-by: static-corpus + rendered, both operator-delegated).**

- **The queued item closes**: the Wave-AN open-work line ("the full-scope 0.8 re-drive
  (175 igcse + 27 WPH11) stays queued, window-cap constrained") is EXECUTED — 1 probe
  + 29 igcse chunks x 6 + 9 WPH11 chunks x 3 = 39 server lifecycles, fail-closed chunk
  scope assertions (every chunk receipt covers exactly its declared ids; the merged
  set == the v6 202-case universe; no case missing, duplicated, or extrapolated).
- **The Wave-AN FIX-6 closure holds at full scope**: both former RUN-041
  interaction-class cases (physics-1p-2022-01, physics-1p-2024-06) PASS at 0.8 —
  the validator-artifact diagnosis is confirmed beyond the 4-case re-drive.
- **The WPH11 class is UNCHANGED of record**: 27/27 FAIL on completeness:images-loaded
  ONLY (18/19 checks PASS per case) — the export's raw.githubusercontent crop URLs 404
  because the authored corpus has never been pushed upstream; the content PR is the
  fix (operator-delegated). Exactly the Wave-AK receipt class, reproduced at 0.8.
- **Transient disclosure**: 3 chunk first-drives hit raw.githubusercontent CDN 404s
  (igcse-03, igcse-16, igcse-22); each re-driven clean 6/6 PASS; originals archived;
  URLs verified HTTP 200 post-drive; upstream lane main unchanged (1b19aff7).
- **Static legs re-run fresh in-window**: corpus 200/202 (the F131 export-lag class
  REPRODUCED at the 02c01031 derivation plane); bundles 202/202 PASS on the c9cc5bac
  planes; both anti-gaming negative controls DETECTED. The F105 aggregate: **FAIL**
  (blocked-by: static-corpus + rendered). NOT_RUN never promoted — every mandatory
  leg actually ran.
- **Artifacts**: `benchmark/receipts/2026-12-03-run0/` (the 5 fresh receipts +
  aggregate), `download/ial-physics-lane/run-042/` (merged leg receipt + run receipt
  + 39 chunk receipt dirs + chunks-evidence.tgz); operator directive of record:
  "proceed" (Discord DM, 2026-12-03T17:40:34Z, sender ObviousGazelle, external_msg_id
  1578103669205897349, trace defae16f198a36340728203ba7b9305d); author does not
  self-merge — review + archive wave pending.

**RUN-044 status (2026-12-04, the self-merge)**: the operator directive 'Proceed. And also
review+self merge' (trace 5cd54e8b…) lifts the self-merge ban; the Wave-AO review battery ran
48/48 REPRODUCIBLE, then the merge of record composed under the ADVANCE-ABSORB law (chains
diverged at de832c5f: 104 upstream commits vs the 61-commit lane chain; the r2 re-composition
absorbed the W-F11o records advance 1b19aff7→0269f336 after rewind strike #33 lost the first
composition 7479654c) — upstream content absorbed byte-identical except the 10 disclosed overlap
files; census re-verified 27/27 GREEN 909/909; the push executes this round on the operator's
re-transited standing delegated credential (env-only transit, value withheld from records).

## Verdict (Wave AS reland, RUN-051 — 2026-12-12)

**Wave AS — the operator-authorized LLM spec-labels wave 2 — is RELANDED of
record.** The RUN-050 execution (2026-12-11, directive "LLM-labeling wave for
the 834", trace `f182a843d30364db757d2fb4f1fc9680`) committed
`t-oeq-ial-physics-1/wave-as` @ `7d860934` (parent `d97bddaa`) but was never
pushed; the 2026-12-11→12 sandbox recycle restored the clone to its committed
state and the commit objects were lost — the third recycle-loss class for this
lane (after RUN-001/Wave-A and the rewind strikes). The surviving substrate
(the RUN-050 receipt/review/post-census record set, the re-runnable drivers,
the 15 surviving authored batch fragments covering exactly 764 parts
per-slice-consistent with the filed post-census, and the byte-law-verified
registry copy) re-derived the wave end-to-end:

- **Base of record re-verified at the upstream tip** (`9bc3e852`): lane census
  27 slices, tagged 75 / pending-llm 834 / no_spec_point 0, authored_verified
  909 — the d97bddaa-equivalent lane state (the recorded parent commit's
  objects were unrecoverable; fetch-by-SHA refused by the server; the base
  census match is the disclosed mitigation).
- **The labels of record are the surviving authored fragments** — the same
  764 part-level decisions, re-assembled fail-closed (every key a real
  pending-llm part_number, every code ∈ the 151-code registry, F-IAL-6 unit
  law clean, 0 errors before any write; the 70 omissions stay honest
  pending-llm — nothing invented). Measured emissions of record: **1,128
  wave-2 (+96 wave-1 carried)** across 29 distinct codes; the RUN-050
  receipt's "code_emissions": 1774 figure is NOT reproducible from the
  surviving fragments and stands disclosed as an unreconciled receipt-figure
  discrepancy — the measured values supersede.
- **Tranche re-run of record: 27/27 GREEN** under the explicit-mount driver
  (rulegen --apply + converter v0.38.0 + lane SOLUTION-ENRICH.json mounted),
  8/8 gates per slice, N-controls 9/9 DETECTED per slice, G6 27/27 PASS.
- **Post-census CLEAN**: lane-total tagging **tagged 839 (75 wave-1 + 764
  wave-2) / pending_llm 70 / no_spec_point 0**, authored_verified 909/909
  untouched, topic.json deltas all in the disclosed classes (spec fields +
  stamps), questions.md content unchanged, rules byte-identical at 765 rules
  (27 wave_meta timestamps only). The specimen labels file of record is
  `wph11-None.json` per the converter's labels-stem law (the RUN-050 lesson,
  now structural in the reland assembly).
- **Review/merge wave of record**: the operator directive "① review/merge of
  wave-as" (Discord DM, 2026-12-11T16:40:27Z, external_msg_id
  1580987641413767240, trace `e2cecd5a89cdf124e02a885d72fb3784`). The reland
  commit carries the full wave; the push/merge itself executes only under a
  fresh scoped override + env-only PAT transit (the credential law; the
  2026-12-05 rotation advisory still stands) — author does not self-merge
  absent the transit.
