#!/usr/bin/env python3
"""P28 shortlist -> p28_pools.json. Pulls the UC ids from the sweep cache.

The register-gate shortlist of record (30 pools = 19 NEW + 11 sentinel
re-proposals WITH disclosure). Honest sweep-level drops ledgered separately in
the lane doc (the NT/JEE/NEET/HSC/AP/MCAT/IB classes, the kids/animated class,
the documentary/news/debate class, the mega-overclaim class, the US-homework
ALEKS class, the GIS-professional class). REGENERATED of record after the
concurrent-lane worktree purge (the content is byte-equivalent: the pools,
provenance and assertions are the committed design)."""
import json

WORK = "/home/z/my-project/work/p28"
d = json.load(open(f"{WORK}/sweep.json"))
by_name = {}
for uc, v in d["channels"].items():
    by_name[v["channel"]] = (uc, v.get("knownAs"))

SHORTLIST = [

    ("the-geography-fieldwork-academy", "The Geography Fieldwork Academy",
     "NEW — the UK fieldwork-skills register of record ('Geography Fieldwork at home', 'Virtual NEA ... Using tech in your data collection', 'The stakeholders of the Broads (KS3 Geography narrated lesson)')"),
    ("riddlesdown-geog", "RiddlesdownGeog",
     "NEW — the UK school-department register ('Lesson 3 - Sketch Maps and Photos', 'Lesson 2 - Wealth and Water Consumption') — the P23 wetherby / P26 leeds precedent"),
    ("jcgeogsupport", "JCgeogsupport",
     "p17-sentinel RE-PROPOSAL WITH DISCLOSURE — the GCSE coastal-fieldwork register ('GCSE Geography coastal fieldwork. Beach profile part 1', 'Sediment size and shape') — the swept-uninventoried law, now ON-scope at the skills register"),
    ("pimlico-geography", "Pimlico Geography",
     "p25-sentinel RE-PROPOSAL WITH DISCLOSURE — 'Fieldwork Sampling Strategies' (the skills register face)"),
    ("mrs-davies-geography", "Mrs Davies Geography",
     "p25-sentinel RE-PROPOSAL WITH DISCLOSURE — 'Virtual coasts fieldwork Torcross', 'Geography fieldwork sampling techniques'"),
    ("mrs-geography", "Mrs Geography",
     "p17-sentinel RE-PROPOSAL WITH DISCLOSURE — 'How to find a six figure grid reference', 'The (river) drainage basin' — the grid-reference skills face + the S1.157 topic face"),
    ("geography-masterclass", "GEOGRAPHY MASTERCLASS",
     "p25-sentinel RE-PROPOSAL WITH DISCLOSURE — the numbered-listicle topic register ('7 Causes of Desertification', '10 EFFECTS OF DESERTIFICATION', '7 CAUSES OF URBANIZATION', '10 FACTORS INFLUENCING THE LOCATION OF INDUSTRIES') — the topic-remainder faces at the fiifi law (the South-Africa/East-Africa context remainder skips)"),
    ("oba-school-uk", "OBA School UK",
     "NEW — the Edexcel International GCSE register ('Human causes of desertification - Geography International GCSE', 'GCSE Chemistry Revision - Group 7 - The Halogens') — the DUAL-SUBJECT pool (rides BOTH scope courses, the fiifi dual-side law)"),
    ("geography-journey", "GEOGRAPHY JOURNEY",
     "NEW — the CXC/GCSE dual register ('CXC / GCSE Geography Bradshaw's Model') — the GCSE faces ride, the CXC/CAPE faces skip (the NT law)"),
    ("faza-1-online-tutor", "Faza 1 Online Tutor",
     "NEW — the grid-reference skills face register ('Mastering SIX Figure Grid References') — the NECTA 'Grade External' remainder skips"),
    ("peter-sims", "Peter SIMS",
     "NEW (thin) — the annotation/skills subset ('annotating a diagram') — the university U-code remainder skips"),
    ("chads-prep", "Chad's Prep",
     "NEW — the organic-chemistry numbered nomenclature/derivatives register ('15.2 The Number of Signals in C13 NMR', 'Naming Carboxylic Acids and Acid Derivatives', 'Reduction of Ketones & Aldehydes | NaBH4 vs LiAlH4') — the 15.x sibling-family supply of record (the US-course-numbering remainder skips per the spine-code precedence law)"),
    ("chemistnate", "chemistNATE",
     "NEW — the carbonyl/derivative mechanism register ('Acid Chloride + Ammonia = Amide (Mechanism)', 'Aldehydes and Ketones: Naming + Properties')"),
    ("emaan", "Emaan",
     "NEW — the WCH-spec-verbatim register ('Acyl chlorides react with water,ammonia,alcohols,primary amines' = the 15.14 face; 'Aromatic amines are produced by reducing a nitrocompound tin metal con HCL under reflux' = the 19.5 face) — the closest-to-spec supply any WCH sweep has caught"),
    ("davies-a-level-chemistry", "Davies A-level Chemistry",
     "NEW — the UK A-level numbered register ('3.10 Benzene No 5 Phenylamine - Synthesis by the Reduction of Nitrobenzene', '3.3 Haloalkanes No 5 Comparing the reactivity') — the AQA-code faces skip per the spine-code precedence law; the content tokens route"),
    ("genious", "Genious",
     "NEW — the dual-board GCSE/A-level register ('Addition polymerisation: monomers, repeat units and poly(ethene) | GCSE Chemistry (All boards)') — the Cambridge-branded faces skip (the fiifi law)"),
    ("novalearn-chemistry", "NovaLearn Chemistry",
     "NEW — the AQA-numbered A-level register ('3.1.5.5 Catalysts and Activation Energy | AQA A-Level Chemistry') — the AQA codes skip; the content tokens route (the P26 register-gates-before-board-skips ordering)"),
    ("easy-mode-exams", "Easy Mode Exams",
     "NEW — the AQA A-level revision register ('Acyl Chloride and Acid Anhydride Reactions')"),
    ("phil-brockington", "Phil Brockington",
     "NEW — the UK A-level revision register ('Revision chemistry- equation for addition polymerisation of but-1-ene')"),
    ("thecollegegateway", "thecollegegateway",
     "NEW — the nomenclature/properties register ('Naming Aldehydes & Ketones', 'Physical Properties of Amines')"),
    ("bds-71", "BdS 71",
     "NEW — the lesson-numbered organic register ('Lesson 5: Addition Reactions of Benzene', 'Lesson 20: Carbylamine Test')"),
    ("proton-institute-of-chemistry", "Proton Institute of Chemistry (PIC)",
     "NEW — the concept-explainer register ('Entropy | Complete Concept | ΔS for System & Surrounding', 'Heat of Solution | Lattice Energy', 'Flame Tests')"),
    ("science-visualized-nanorevealed", "Science Visualized: NanoRevealed",
     "NEW — the A-level explainer register ('Nucleophilic Substitution of Halogenoalkanes SN1 SN2 A-level')"),
    ("greenchemuoft", "GreenChemUofT",
     "NEW (thin) — the green-chemistry subset ('Atom Economy - Green Chemistry Principle #2' = the 9.7 face) — the university-branded remainder skips"),
    ("professor-dave-explains", "Professor Dave Explains",
     "p19-sentinel RE-PROPOSAL WITH DISCLOSURE — 45 deficit-point hits this sweep, the highest density of any WCH sentinel — the chemistry explainer register at the entropy/carbonyl/analysis sibling faces ('What is Entropy', the 13C NMR / nomenclature / mechanism series)"),
    ("khan-academy-organic-chemistry", "Khan Academy Organic Chemistry",
     "p25-sentinel RE-PROPOSAL WITH DISCLOSURE — 15 hits — the board-tokenless organic mechanism/nomenclature register ('Nomenclature of aldehydes and ketones', 'Carboxylic acid nomenclature and properties', 'Reduction of carboxylic acids') — the fiifi multi-board law"),
    ("najam-academy", "Najam Academy",
     "p25-sentinel RE-PROPOSAL WITH DISCLOSURE — 21 hits — the concept register ('Nucleophilic Substitution SN1 SN2', 'What is Entropy', 'Oxides, Peroxides and Superoxides', 'Ionization Energy')"),
    ("wayne-breslyn", "Wayne Breslyn (Dr. B.)",
     "p25-sentinel RE-PROPOSAL WITH DISCLOSURE — 15 hits — the topic-explainer register ('Ketone vs Aldehyde', 'Primary, Secondary, and Tertiary Alcohols', 'How to Find Oxidation Numbers')"),
    ("melissa-maribel", "Melissa Maribel",
     "p25-sentinel RE-PROPOSAL WITH DISCLOSURE — 9 hits — the mixed guidance/topic register ('How to Interpret an IR Spectrum', '3 Steps for Naming Alkanes') — the guidance framing faces skip at the gate"),
    ("tyler-dewitt", "Tyler DeWitt",
     "p19-sentinel RE-PROPOSAL WITH DISCLOSURE — the US high-school topic-explainer register (atomic structure/isotopes faces) — the token gate sorts; the NT remainder skips"),
]

pools = []
for slug, label, prov in SHORTLIST:
    if slug in ("jcgeogsupport", "melissa-maribel", "mrs-davies-geography", "mrs-geography",
                "najam-academy", "pimlico-geography", "professor-dave-explains", "tyler-dewitt",
                "wayne-breslyn", "geography-masterclass", "khan-academy-organic-chemistry"):
        uc, ka = by_name[label]
        assert ka and "swept-uninventoried" in ka, f"{slug}: expected sentinel, got {ka}"
    else:
        uc, ka = by_name[label]
        assert ka is None, f"{slug}: expected NEW, got knownAs={ka}"
    pools.append({"slug": slug, "label": label, "knownUc": uc, "provenance": prov})

out = {
    "lane": "p28-residual-wave",
    "utc": "2026-12-13",
    "ownerOrder": "Proceed (2026-12-13, the next lane after the P27 closeout) — the P28 residual wave, the THIRD PASS tier of record (the P27 closeout's named candidates): igcse-geography-19 158 + ial-chemistry-17 105 = 263 of the 1,826 residual points (14.4%)",
    "note": "30 pools = 19 NEW + 11 sentinel re-proposals WITH disclosure; the honest sweep-level drops ledgered in the lane doc",
    "pools": pools,
}
json.dump(out, open(f"{WORK}/p28_pools.json", "w"), indent=1)
print(f"wrote p28_pools.json: {len(pools)} pools")
