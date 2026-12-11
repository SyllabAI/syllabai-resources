# P25 — RESIDUAL WAVE LANE, OWNER-SCOPED (the 4GE1 / WCH tier)

**State: FILED 2026-12-11 — the wave order "Proceed with Next lane" (2026-12-11) admits the 26 filed pools (zero un-adjudicated admissions machine-checked — the P16 RESERVED lever stays unused); the filing tranche rides this PR.**
**Authorization: owner — "Proceed with Next lane", the P25 residual wave on the next tier (2026-12-11).**

## Why

The P24 emit (#1197, hub main `21d1c5f4`) moved the corpus to 19,274 catalog-distinct videos (95 net new of the 95 routed — 0 re-binds) and the residual to 1,951. The fresh profile at hub main `6f1f3cca` (scripts/p25/p25_gap_profile.py over the 96-course corpus, committed as `gap_profile_p25.json`) computes the CURRENT residual: **10,814 spec points, 8,863 mapped — 1,951 unmapped across 76 courses** (matches the P24 exit census exactly — the profile is a re-derivation from the shipped files, not a quote).

The owner's order scopes the wave to the next tier after P24 — the two biggest UNWORKED deficits:

| Course | Register | Mapped/Total | Unmapped | Notes of record |
|---|---|---|---|---|
| igcse-geography-19 (4GE1) | **Edexcel IGCSE geography A 4GE1** | 19/202 (9%) | **183** | the scarcity call of record — five dedicated sweeps, 0 honest binds; the residual is topic/fieldwork-shaped: river/coast/hazard topic points + the fieldwork-skills register (the S9 transferable-skills meta points — Problem solving, Collaboration, Empathy… — carry NO video supply as topic lectures: the structural 0-bind class of record, disclosed at judgment) |
| ial-chemistry-17 (WCH) | **Edexcel IAL chemistry WCH11-16** | 178/319 (56%) | **141** | the supply-bottleneck call of record — no pool scoped; the residual is AS+A2 topic-shaped incl. SIX unmapped CORE PRACTICALS (CP1 molar volume, CP3 HCl concentration, CP5 halogenoalkane hydrolysis rates, CP6 2-methylpropan-2-ol chlorination, CP7 propan-1-ol oxidation, CP15 unknowns analysis — the machine-checkable WCH CP gate of record, the P24 WBI CP-gate analog) |

**324 of the 1,951 residual spec points (16.6%)** are in the owner scope.

STRUCTURAL NOTE OF RECORD: **ial-chemistry-17 IS a P4-inherit child** (of cie-a-level-chemistry-25 — the P21B/P22B/P24B shape); igcse-geography-19 is neither child nor parent. The builder partition is designed upfront: **pre = [igcse-geography-19], post = [ial-chemistry-17]** — the P25B append-after-inherit section exists from the first build (the P24B lesson applied at design time, not patched after).

## Sweep

11 gap clusters / **111 NEW-angle queries via ytsearch** (p25_sweep.py) — the fresh-angle classes of record: the geography queries at the **DEFICIT-POINT granularity** (the five prior geography sweeps ran paper/revision/fieldwork-enquiry/case-study/unit-topic queries — 47 strings of record — never the point-level conceptual register) and the chemistry queries at the **DEFICIT-POINT granularity incl. the six specific unmapped CORE PRACTICALS** (the six prior chemistry sweeps ran unit-revision/topic-class/mechanism-series queries — 61 strings of record — never the specific CPs nor the AS-content point register). **Every query string machine-checked NEW vs the NINE committed/work-local caches (482 prior strings from P15+P17+P18+P19+P20+P21+P22+P23+P24; the check is IN the script and gates the run; 0 collisions)** → **489 distinct channels: 385 truly new + 104 known-deduped** (dedupe vs ALL inventoried channels — now including the P22 ×21 + P23 ×15 + P24 ×23 pools — PLUS the committed sweep sentinels P15 231 / P17 292 / P18 299 / P19 389 / P20 476 / P21 110 / P22 96 / P23 118 / P24 246: flagged, re-proposable WITH disclosure, nothing silently dropped). Exam Essentials still excluded-of-record; Cognito (the P2 site pool of record) resurfaced at 51 hits and is NOT re-proposable (the site-lane overlap law); Freesciencelessons resurfaced at 96 hits under the legacy-title exclusion of record.

## Identity gate + enumeration

Identity gate **26/26 resolved** (externalId + og:title agree over the 26 shortlisted candidates). Enumeration over all 26 candidates (uploads-playlist method, cap 15,000): **7,818 uploads** (royal-society-of-chemistry 1,785 the largest; chemistry-student 972; chemistry-with-ir 759).

## Register gate

The gate: **26 filed (13 T1 judgment-ready + 13 T2 thin/sentinel-disclosed) + 23 sweep-level honest drops of record** (`p25_pools.json` sweepLevelDrops: the AP/UPSC/Grade-12-SA/HSC/kids/wide-explainer NT classes + the legacy-title exclusions of record — densities recorded, re-sweepable next lane, nothing silently dropped: the drop is register-level, not overlap-level). **10 of the 26 filed pools are sentinel re-proposals WITH disclosure** (the-chemistry-tutor p18/51 hits, chemistry-student p19/37, chemistry-with-ir p15/14, allery-chemistry p15/13 + the P2F lineage, hrb-education p17/13, science-shorts p15/7, viking-geo p15/7, royal-society-of-chemistry p20/6, tailored-tutors p22/5, toby-dunkin p17/5) — the p15..p22 swept-uninventoried law; the pools the prior sweeps SAW but never inventoried, now ON-scope at the deficit-point granularity. The viking-geo re-proposal directly addresses the 4GE1 scarcity call of record: its IGCSE-geography point register ('Population Theories - Malthus, Boserup & Club of Rome', 'Change in Number of People Employed in Economic Sectors (IGCSE Geography)') is the first 4GE1 on-register pool any sweep has caught.

## Overlap law (the filing_stats gate)

26 pools / **7,818 uploads, 7,818 distinct (0 intra-P25 shared ids)**. Prior lane inventories union (P14..P24, 114,932 ids): **0 overlap — PASS**. Hub shipped union (96 courses incl. P24, 19,274 ids): **41 overlap — all allery-chemistry, machine-checked 41/41 inside the P2F pool TSV of record** (the CIE Topic REVISION rows: 25 cie-as-chemistry-25, 15 ial-chemistry-17, 1 cie-a-level-chemistry-25 — the P14 re-adjudication finding reproduced exactly). Disclosed, not papered over: the P25 judgment re-adjudicates the Edexcel faces; the shipped CIE rows stay untouched and the 41 ids skip at judgment (duplicate coverage).

## Judgment (next)

The P25 gate ladder scoped to the registers the pools honestly carry:

- **WCH CP gate** — the machine-checkable CORE PRACTICAL N numbering ('core practical N' in the title binds the spine's CORE PRACTICAL N point at medium — the P24 WBI CP-gate analog; WCH CP1/CP3/CP5/CP6/CP7/CP15 of record).
- **WCH spec-code gate** — the '1.4'-form spec-code register (chemworks' 'IAL Pearson Edexcel Chemistry 1.6 Empirical & molecular formulae' class) binds the named point machine-checkably.
- **Tier A topic-lecture gate** — the P24-committed bar of record: route B the verbatim adjacent bigram (both tokens df<=2, >=1 at df==1) + route T >=3 agreeing tokens with >=1 defining df==1 token, unique-best over ALL spine points incl. mapped (duplicate coverage skips), the GENERIC-META blocklist, the structural-STOP additions.
- **4GE1 topic-lecture + fieldwork gate** — the same bar over the geography spine; the S9 transferable-skills meta points carry the STRUCTURAL 0-bind call of record (no video supply as topic lectures — disclosed, not silently left).
- **Multi-board law** — the fiifi dual-side precedent; board-tokenless UK GCSE geography faces ride the token gate with the cross-register disclosure (the P22 'GCSE 9-1' dual-branding class).
- **Tier B** — paper/session anchors ONLY where a pool carries the honest unit-session register (none shortlisted carries it as a primary register — the P22 4MA1-H lesson stands: paper-question registers anchor without binding; the session-heavy faces of chemistry-with-ir/science-shorts skip per the paper-question register law, ledgered).

Exactly-once disposition of all 7,818 uploads, 0 collisions machine-checked. Outputs work/p25/: tier-b.json, judgment.json, skips.json, judgment_summary.json.
