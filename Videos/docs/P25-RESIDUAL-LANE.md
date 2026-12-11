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

## Judgment (2026-12-11, the judgment tranche)

**80 owner-reviewed rows onto 2 courses — 0 Tier B + 80 spec rows (4GE1 ×40 / WCH ×40)**; 7,818 pool uploads exactly-once, 0 collisions. Tier B = 0 of record (the paper-question register law — no P25 pool carries a unit-session primary register).

- **WCH (40 keeps, 29 new points)**: the machine-checkable CORE-PRACTICAL gate — lifeboat-teachers' CP1/CP3/CP5/CP6/CP7/CP15 series with the P25 CONTENT-CONSISTENCY requirement (the farnborough 'Oxidation of Propanol Core Practical 5' self-numbering-conflict class dies: the title's CP number conflicts with its own content) + the spec-code register (chemworks' 'IAL Pearson Edexcel Chemistry 1.4..1.8' point-coded binds, prefix-safe exact-code matching) + the topic-lecture binds at the P24-committed bar (12.12 electron affinity, 12.14 experimental-vs-theoretical lattice enthalpy, 15.3 optical activity, 15.8 nucleophilic addition HCN, 18.2/18.3 benzene delocalisation/bromination, 19.6 azo dyes, 19.8 nylon/polyamides, 19.11 zwitterions ×3, 9.6/9.9 reaction profiles/dynamic equilibrium ×6, 2.4/2.6/2.9/2.13/2.18 the atom-structure register, 4.4/4.5/4.7 homologous/IUPAC/fission, 5.1 alkenes). **NO topic-over-code route of record** (the 4CH1-numbering collision class: Allery's 'Topic 8 Energetics I' is the A-level numbering, WCH topic 8 is Redox — the spine-code precedence law); the CIE faces skip AS CALLED ×79; the 41 allery shipped ids skip as duplicate coverage (machine-checked 41/41 inside the p2f TSV of record).
- **4GE1 (40 keeps, 12 new points)**: the FIRST honest 4GE1 binds of record — the scarcity call is answered by the deficit-point sweep design, not by weakening the bar: the storm-hydrograph register ×6 → S1.158, the plate-boundary register ×6 → S3.178, the coastal-landform register → S2.168/S2.169, the hard/soft COASTAL engineering register ×7 → S2.175 (the river-frame rows die at the P25 frame guard), Malthus/Boserup → S4.191 (viking-geo), Clark-Fisher ×2 → S4.186, employment-sector change → S4.188, energy sources → S4.194, rural-urban fringe → S6.213, development-gap strategies → S9.240, uneven development → S3.066, rainforest management → S7.223. The S9 transferable-skills meta points carry the **STRUCTURAL 0-bind call of record** (30 points with ≤2 content tokens — no video supply as topic lectures, disclosed not silently left).

### The P25 judgment laws sharpened of record (the three-run audit trail, the P23/P24 precedent)

Run-1 98 keeps → the five wrong classes corrected: (1) the **subject-name df1 flood** ('chemistry' was 4.5's defining token — the lifeboat IR/mass-spec titles bound the IUPAC point; chemistry/chemical/geography/geographical join STOP); (2) the **modifier-polysemy classes** (the across-period positional bigram; the cold/hot KMnO4 condition pair binding 8.26's chlorine-disproportionation point; the large-scale agricultural pair binding the coastal-ecosystems point; the red-phosphorus element documentary binding the alcohol-halogenation point — large/scale/small/cold/hot/dilute/concentrated/aqueous join GENERIC_META, across/red join STOP); (3) the **CP self-numbering conflict** (the content-consistency requirement); (4) the **WCH 2.4 number-determination frame guard** (the deflection-of-subatomic-particles mass-spec face dies — its honest face 2.6 is a different point); (5) the **4GE1 S2.175 coastal frame guard** (river-flood-management titles die — the river register carries no strategies point in the spine). Run-2 80 keeps verified (the drainage-basin df2-pair near-miss audited AS CALLED — the committed df1 defining-token bar working as designed, disclosed).

- **oEmbed**: 80/80 alive, 0 bad, 1 omg-revision thumb-fallback disclosed (the P19/P22/P23/P24 null-payload precedent).
- **Honest skips**: 7,738 ledgered by class (the honest remainder ×2,795 at the committed bar; the chem/geo context-guard remainder ×3,020; the paper-question register ×687 incl. the session-heavy chemistry-with-ir/science-shorts faces; NT-board ×374; promo ×418; guidance ×239; the off-scope CIE faces ×79; mega-revision ×66; the 41 shipped ids; the frame guards ×4; the CP conflict ×1).
- **oEmbed identity**: author_url channel == channel-of-record via UC id (0 mismatch) over the 79 oEmbed rows + 1 thumbnail-liveness fallback.
- Drafts ×2 + verdicts ×2 + judgment artifacts scripts/p25/ (judgment/oembed/assemble scripts, judgment.json, tier-b.json, skips.json, judgment_summary.json, oembed-p25.json, p25_summary.json).

## Emit (the builder partition of record)

`p25-courses.json` is the committed partition: **pre = [igcse-geography-19]** (the P25 direct section, pre-inherit) and **post = [ial-chemistry-17]** (the P25B append-after-inherit section — ial-chemistry-17 IS a P4-inherit child of cie-a-level-chemistry-25, the P21B/P22B/P24B shape; the P24B lesson applied at DESIGN time). The builder gains the P25 direct section + the P25B section (the p25_builder_patch.py committed per the file law); the flags want-spread gains ...P25, ...P25B. The emit runs the census; the artifact `scripts/p25/specjoin-census-p25.json` is committed per the P21/P22/P23/P24 convention. Registry lanes + p25 inputs recorded per course (P25_LANE_NAME + the '+ p25-residual-wave' suffix). flags.json status sentence hand-synced per the committed unchanged-course-set law (videoMap.courses unchanged at 96).
