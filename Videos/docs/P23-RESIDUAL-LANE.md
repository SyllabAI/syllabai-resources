# P23 — RESIDUAL WAVE LANE, OWNER-SCOPED (english / humanities registers)

**State: JUDGMENT SHIPPED 2026-12-02 — the wave order "Proceed" on the P23 proposal (2026-12-02) admits the 15 filed pools + the FIVE un-adjudicated admissions per the P15..P22 convention; the filing tranche rode resources PR #374, the judgment tranche rides resources PR #375, the hub emit rides the hub T-VIDEOMAP-P23/run-001 PR.**
**Authorization: owner — "Proceed" on the P23 proposal, the english/humanities registers (2026-12-02).**

## Why

The P22 emit (#1194, hub main `b2dd9a18`) moved the corpus to 19,013 distinct videos and the residual to 2,125. The fresh profile at hub main `b2dd9a18` (scripts/p23/p23_gap_profile.py over the 96-course corpus, committed as `gap_profile_p23.json`) computes the CURRENT residual: **10,814 spec points, 8,689 mapped — 2,125 unmapped across 76 courses** (matches the P22 emit exit census exactly — the profile is a re-derivation from the shipped files, not a quote).

The owner's order scopes the wave to the english/humanities registers:

| Course | Register | Mapped/Total | Unmapped | Notes of record |
|---|---|---|---|---|
| cie-igcse-english-literature-21 | **0475/0992 lit-21** | 107/203 (53%) | **96** | the P16 opening bound the Songs of Ourselves Vol 1 P4 + Vol 2 P3 lists, the Ted Hughes 15 and the P16-era dramas (Othello/Midsummer/Journey's End/Twelfth Night/Streetcar); the residual of record is the **Vol 2 Part 4 list (14 poems ×2 year variants)**, the **prose set texts** (Purple Hibiscus / Great Expectations / Rebecca / Washington Square / The Namesake / Picnic at Hanging Rock / Life of Pi / War of the Worlds / Things Fall Apart / Fire on the Mountain / To Kill a Mockingbird + the Stories of Ourselves Vol 2 lists) and the **2023-2025 drama lists** (Crumbs from the Table of Joy / Death and the King's Horseman / A Taste of Honey / Antony and Cleopatra) |
| cie-as-english-general-paper-21 | **8021 GP** | 3/73 (4%) | **70** | only the P12 session anchors ever landed; the P19 benzakademi 8291-misread precedent showed the register needs its own sweep |
| cie-as-environmental-management-20 | **8291 EM** | 62/126 (49%) | **64** | the 0680 IGCSE face got the P15 pools (Dr. Maria Emam, Everything E.M.); the AS face's honest register is the AICE-EM class register |

**230 of the 2,125 residual spec points (10.8%)** are in the owner scope.

## Sweep

6 gap clusters / **19 NEW-angle queries via ytsearch** (p23_sweep.py) — the angle classes of record shift for this wave: **lit-21 SET-TEXT queries at the work level** (the Vol 2 Part 4 poems by name, the prose novels by name, the dramas by name — the P16 Class W register, swept never since the P15 Claire's Notes find), **GP-21 TOPIC/ESSAY-SKILL queries** (the 8021 register — never content-swept), and **EM-20 AICE-class queries** (the 8291 AS face). **Every query string machine-checked NEW vs the SEVEN committed caches (427 prior strings from P15+P17+P18+P19+P20+P21+P22; the check is IN the script and gates the run; 0 collisions)** → **118 distinct channels: 71 truly new + 47 known-deduped** (dedupe vs ALL inventoried channels — now including the P22 pools ×21 — PLUS the committed sweep sentinels P15 231 / P17 292 / P18 299 / P19 389 / P20 476 / P21 110 / P22 96: flagged, re-proposable WITH disclosure, nothing silently dropped). Exam Essentials still excluded-of-record; Cognito (the P2 site pool of record) not re-proposed. Cache-resumable, committed (`sweep.json` 118 channels / 19 queries).

## Identity gate + enumeration

Identity gate **16/16 resolved** (externalId + og:title agree over the 16 shortlisted candidates). Enumeration over all 16 candidates: **24,744 uploads** (uploads-playlist method, cap 15,000 — iswearenglish 15,000 + thi-thuy-bui 8,300 are the two large channels).

## Register gate

The gate: **15 filed (4 T1 judgment-ready + 11 T2 thin/sentinel-disclosed) + 1 enumerated honest drop of record** (`register_gate.json`; the raw per-channel register density census: work/p23/density.json).

**T1 (4):**
- **wetherby-senior-english** — 37 uploads, **the Vol 2 Part 4 register BY NAME** ('After - Philip Marston - CIE English Literature GCSE', 'Verses Written on Her Death-bed At Bath - Mary Monck', 'Nearing Forty - Derek Walcott', 'Stanzas Written In Dejection, Near Naples - Percy Shelley', 'I Hear An Army - James Joyce' — 16/37 set-text-tokened, 43%): the school-department channel carrying the biggest lit-21 residual list; 0992 + Life of Pi revision faces; NEW channel, first time filed in any lane.
- **jazmin-henareh** — 26 uploads, 25/26 the CIE IGCSE Literature register ('CIE IGCSE Literature Poetry - Rooms', '- Verses Written on Her Death-Bed at Bath...', 'CIE IGCSE Literature Short Stories - The Furnished Room' — the Stories of Ourselves face); NEW.
- **mr-ellis-english** — 15 uploads, 100% set-text-tokened — the Songs of Ourselves REVISION register; NEW.
- **aurora-realm-of-english-literature** — 18 uploads, the Crumbs from the Table of Joy register (context/themes/character/act-scene walkthroughs; 44% set-text density); NEW — the first dedicated drama-list channel any sweep has caught.

**T2 (11):** easyenglitwith-sachin 628 (the Shelley 'Stanzas Written in Dejection' 3-part series binds; the Indian class-9/10 remainder skips) · thecursed-culture 175 (the multi-work explainer register — Purple Hibiscus / Things Fall Apart / A Taste of Honey / Crumbs / DKH / Mockingbird 'Explained | Summary | Themes' ×29, 17%) · english-language-and-literature-class 175 (the DKH + Midsummer analysis register ×7) · learning-english-and-literature 155 (the WAEC/WASSCE register dominant — NT-board skips; the 0475-tokened titles bind) · unemployed-future-famous-person 2 (the Crumbs passage-class register, micro) · mark-beales-mark-my-words 167 (the IGCSE Literature register ×37 — binds only where the spine's set texts are named) · iswearenglish 15,000 (the general analysis channel — Class W set-text binds where a spine work is named; 136 set-text titles, 0.9%) · miss-h 15 (the OLD-CIE-list poem register — expected ~0 binds against the CURRENT spine lists, the honest-call pool of record) · learnwithcat 4 (the AICE EM unit register, micro; **p15-sentinel disclosure**) · riya-shaharkar 23 (the 8021 register; **p15-sentinel disclosure**) · thatgpguy 4 (the GP paper-2 workshop register; **p20-sentinel disclosure**).

**Drops:** thi-thuy-bui — 8,300 uploads, the **LibriVox-style audiobook-READING register** (Short Poetry Collection / Multilingual Poetry Collection public-domain readings, NOT set-text teaching; the 230 set-text-tokened titles are spurious poem-reading matches) — register-level drop, re-sweepable next lane; plus the sweep-level not-proposed set (jordan-dischinger-smedes AP-register; jr-tutorials/arrowmite Maharashtra; hey-delphi/literature-with-swati/lash-class essay-mill/hindi/malayalam; the 1-hit generic-explainer tail ×20).

## The GP/EM structural finding of record

The sweep's GP/EM signal is dominated by channels **already inventoried but NEVER adjudicated**: `english-with-ms-irum` (132 uploads), `virtual-pathways` (349), `miss-cutu` (51), `mini-lessons-gp` (4), `ace-the-exam` (2,500) — P15-era inventories machine-checked against EVERY lane's skips/judgment/tier-b/reserved artifacts (p15..p22): **zero disposition records**. They carry the honest 8021/8291 registers ('AS Level English General Paper 1 (8021) | Oct Nov 2025'; 'Introduction to EM (Part 1) | AS-Level Environmental Management 8291'). Per the **P16 RESERVED-adjudication precedent** (the P14/P15 RESERVED lit-0475 titles adjudicated onto the freshly opened lit-21), the P23 judgment admits these five inventories for the first time (ace-the-exam amended into the filing PR pre-merge: swept this lane at 3 cluster hits carrying the GP TOPIC register verbatim — 'Topic 2 Environmental Concerns and Climate Change', 'Master Topic 1 Justice System Prison and Rehabilitation') — **no new inventory files** (their uploads ARE the prior inventory union; the overlap law applies to the NEW filings only and passed at 0/0/0).

## Filing record

**16,444 uploads filed across 15 pools** (enumeratedUtc in filing_stats.json), exactly-once distinct (0 intra-P23 shared ids). **Overlap law ALL PASS: 0 vs the hub shipped union (19,013 incl. P22 @ `b2dd9a18`), 0 vs prior lane inventories (87,070 incl. P22's 6,002), 0 intra-P23.**

The 4GE1 183 deficit STAYS OPEN (no P23 pool — the scarcity call of record stands, now at four sweeps + one dedicated geography cluster family).

Reserved slots unchanged (7 lost names + Skip the Tutor / Bizcon Sessions / Dr Demina).

## Artifacts

- `scripts/p23/p23_gap_profile.py` + `gap_profile_p23.json` — the fresh residual of record
- `scripts/p23/p23_sweep.py` + `sweep.json` — 6 clusters / 19 queries / 118 channels, all-new law machine-checked
- `scripts/p23/p23_run.py` + `classify.json` — identity gate + enumeration + register families
- `scripts/p23/p23_pools.json` — the pool definitions + the un-adjudicated admissions of record
- `scripts/p23/register_gate.json` — 15 filed + drops, with the density census
- `scripts/p23/p23_file.py` + `filing_stats.json` — the overlap law of record
- inventories: `inventory/channels/<pool>-uploads.json` ×15 (new filings only)


## Judgment (T-VIDEOMAP-P23 run-001)

**174 owner-reviewed rows onto 3 courses (16 Tier B 8021 session/paper anchors + 158 spec rows)** from 19,480 pool uploads (15 filed pools 16,444 + the five un-adjudicated admissions 3,036), exactly-once (0 collisions; the machine check is in p23_judgment.py).

**Tier B (16):** the 8021 session/paper anchors of english-with-ms-irum x12 + miss-cutu x2 + riya-shaharkar x2 (the P12 law + the P20 worked-example amendment — 'AS Level English General Paper 1 (8021) | Oct Nov 2025', 'CAMBRIDGE INTERNATIONAL AS LEVEL ENGLISH GENERAL PAPER 8021 PAPER 1', 'Breaking down & analysing a CANDIDATE RESPONSE | 8021').

**Tier A (158):** lit-21 x132 / GP-21 x21 / EM-20 x5.
- **lit-21**: the Class W set-text binds — the Vol 2 Part 4 list lands 26 of its 28 year-variant codes (wetherby's register BY NAME, jazmin, mr-ellis, the cursed-culture/Shelley-and-Walcott explainers, mark-beales' Szirtes/Chattarji guides); the prose set texts (Purple Hibiscus, Things Fall Apart, Rebecca, Great Expectations, Life of Pi, To Kill a Mockingbird, The War of the Worlds + the Stories of Ourselves story guides incl. Mrs Mahmood / The Furnished Room); the 2023-2025 drama lists (Crumbs from the Table of Joy x6 from aurora, Death and the King's Horseman x3 from the ELL class, A Taste of Honey, Antony and Cleopatra).
- **GP-21**: the ace-the-exam TOPIC register verbatim — 21 rows binding 18 distinct topic specs (S1.001 'The role and value of history in modern society' through S1.031 'Rural and urban concerns') at the >=2-informative-token containment bar; the degenerate single-token 'Literature' matches skip honest (the P11 bar).
- **EM-20**: the verbatim topic binding (the P13 law) + the token ladder (virtual-pathways' 'Managing Human Population' x9 points + the 2.5.4 case-study binds) + the AICE Unit-N-over-code rows (learnwithcat's 'Units 1-4 Review' x81 points / 'Unit 1 Review' x30 points at the disclosed multi-point low bar).

**THE P23 JUDGMENT LAWS SHARPENED OF RECORD (the P22 topic-overclaim precedent):**
1. **the P23 SURNAME author law** — with a title author present, agreement requires last-token EQUALITY (or a whole-name subset, or a >=2-token intersection); the plain 1-token intersection is NOT agreement ('Before The Rain by Thomas Bailey Aldrich' does NOT agree Edward Thomas on the shared 'Thomas').
2. **the SHORT-WORK RE-ADJUDICATION GATE** — binds of single-word/<10-char work names (rain/song/boxes/after/wind) need an agreeing author (by-clause or a title segment naming the author after the trailing-junk strip) OR the CIE-lit register token; exact AND suffix binds both gated. The first run's degenerate rows of record: 24 gated on re-adjudication (iswearenglish's idiom/meaning register — 'Get the Show On the Road' -> Cato's 'The Road', 'For a Song' -> Szirtes' 'Song', 'Post Boxes' -> Chattarji's 'Boxes', 'Who is Everest named after?' -> Marston's 'After').

**oEmbed 174/174 alive (0 bad)** with 2 thecursed-culture thumbnail-fallbacks disclosed (the P19 pool-wide null-payload precedent). **Honest skips 19,306 ledgered by class** (work/p23/skips.json): the readings-only class, the iswearenglish idiom remainder x~14k, NT-board/UK-GCSE/WAEC/WASSCE/AP, guidance/technique, promo/meta, the mixed-register untokened GP class (thatgpguy — the 8807 dual), the off-register remainders.

**Honest register calls of record:** miss-h = 0 binds against the CURRENT spine lists AS CALLED (the old-CIE-list pool — the honest-call pool of record); thatgpguy = 0 binds AS CALLED (the bare-GP register — the 8807 mixed-register law); mini-lessons-gp = 0 binds AS CALLED (micro); igcse-geography-19 = 0 binds AS CALLED (no pool — the scarcity call of record stands).

## Emit + gates (hub side)

tests **16/16 (14,851 expects)** — the at-rest pins needed NO updates (none reference the P23 courses; the corpus-at-rest census recomputes green); census **96 courses / 27,814 rows / 100,036 refs / 0 violations** (specjoin-census-p23.json); corpus **19,013 -> 19,187 distinct videos (+174 exact)**; fresh residual **2,125 -> 2,036 unmapped of 10,814 (-89)**: **lit-21 96 -> 42 (107->161 mapped, 53%->79%), GP-21 70 -> 54 (3->19 mapped, 4%->26%), EM-20 64 -> 45 (62->81 mapped, 49%->64%)** — the lit-21 Class W register and the GP TOPIC register moved their courses out of the residual top-8 entirely. flags.json status sentence hand-synced per the committed unchanged-course-set law (videoMap.courses unchanged at 96). Registry lanes + p23 inputs recorded per course (P23_LANE_NAME + the '+ p23-residual-wave' suffix).
