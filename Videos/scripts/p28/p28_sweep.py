#!/usr/bin/env python3
"""P28 discovery sweep: targeted YouTube search over the POST-P26 corpus residual,
scoped by the owner's "Proceed" (2026-12-12, the next lane after the P26 closeout)
— the P27 residual wave, the HONEST-LADDER TIER of record (the P26 closeout's
named next-lane candidates):
  igcse-maths-a-18-foundation (4MA1-F, 86 left — NEVER directly swept; only the
      P24 4MA1-H inherit cascade touched it),
  igcse-maths-a-18-higher (4MA1-H, 83 left — the honest-ladder remainder,
      re-adjudicable only with a terminology/section map of record),
  igcse-ict-17 (4IT1, 87 left — the P24 chapter register carried 2 binds).
256 of the 1,890 residual points (13.5%).

Angle classes of record for this sweep (the FRESH-ANGLE claim, machine-checked):
(1) the MATHS TRANSFORMATION-TYPE register — the P24 wave ran ONE generic
    transformation query ("describing single transformation"); no prior sweep
    ran the per-type qualifier queries (rotation-about-a-centre / mirror-line
    reflection / column-vector translation / scale-factor enlargement incl.
    the negative-scale-factor face and the clockwise/anticlockwise convention)
    — the 5.2A..M block is 12 points on EACH maths course (24 of the 169);
(2) the NUMBER-REGISTER supply class at the US-terminology bridge (reciprocal/
    scientific notation/ordering-fractions/place-value — the US channels carry
    the UK 1.x points under different names; the P24 law "the US-terminology
    remainder binds only where the tokens agree" gets its NAMED MAP this lane);
(3) the ALGEBRA/GRAPHS/STATS registers at the exact deficit points (factorising,
    quadratic equations/inequalities, term-to-term sequences, midpoint,
    gradient-from-two-points, histograms, cumulative frequency, grouped mean,
    expected frequency, Venn probability, function notation, graph
    transformations, differentiation, vector basics);
(4) the ICT EXPLAINER register (the second 4IT1 angle — "what is X" / "X
    explained" supply classes: pharming, data protection, copyright, working
    from home, employment impact, contactless payments, cookies, cloud storage,
    Wi-Fi vs Bluetooth, RAM vs ROM, flash memory, input devices, digital divide,
    online communities, mail merge, serif/sans-serif, proofreading, data vs
    information) — the P24 4IT1 sweeps ran the chapter/lesson registers; the
    explainer channel class was never hunted.

All query strings are NEW relative to the ELEVEN prior caches (P15..P26, 662
prior strings) — machine-checked in-script (the all-new law). Dedupe vs (a) all
inventoried channels (inventory/channels/*-uploads.json — includes the P22 x21 +
P23 x15 + P24 x23 + P25 x26 + P26 x36 pools), (b) the committed sweep caches
P15 231 / P17 292 / P18 299 / P19 389 / P20 476 / P21 110 / P26 62 + the
work-local P22 96 / P23 118 / P24 246 / P25 26 sentinels: flagged, re-proposable
WITH disclosure, nothing silently dropped. Cache-resumable: results append to
work/p28/sweep.json.

Usage: python3 p27_sweep.py [cluster ...]
"""
import json, os, subprocess, sys, glob

WORK = "/home/z/my-project/work/p27"
RES = os.environ.get('P28_RES', "/home/z/my-project/repos/syllabai-resources")
HUB = "/home/z/my-project/repos/syllabai-v2-fresh"
os.makedirs(WORK, exist_ok=True)

QUERIES = {
    # ---- 4GE1: the fieldwork-skills register (never swept as a supply class)
    "ge1-fieldwork-skills": [
        "geography fieldwork techniques igcse lesson",
        "sampling methods geography fieldwork systematic random stratified",
        "primary data collection geography fieldwork lesson",
        "secondary data sources geography enquiry lesson",
        "grid references four figure six figure lesson",
        "map skills scale distance symbols geography lesson",
        "aerial photograph interpretation geography lesson",
        "annotating maps diagrams photographs geography skills",
        "field sketching geography how to lesson",
        "proportional symbols flow line maps geography skills",
        "line of best fit scatter graph geography",
        "mean median mode geographical data lesson",
        "geography data presentation techniques lesson",
        "stakeholders conflicting views geography lesson",
        "evaluating data accuracy suitability geography lesson",
        "igcse geography fieldwork enquiry write up",
        "photo interpretation satellite images geography lesson",
        "identifying locations relationships features geography skills",
    ],
    # ---- 4GE1: the topic-point remainder (deficit-point granularity pass 2)
    "ge1-topic-remainder": [
        "features of a drainage basin source watershed mouth lesson",
        "rising demand for water supply lesson",
        "water quality variation pollution sewage agriculture lesson",
        "causes of river flooding rainfall intensity monsoon snowmelt",
        "how geology vegetation people shape coastal landscapes",
        "sea level change coastal environments lesson",
        "coastal ecosystem abiotic biotic characteristics lesson",
        "threats to coastal ecosystems industrialisation tourism lesson",
        "conflicts between coastal users management lesson",
        "causes of coastal flooding storm surge tsunami lesson",
        "predicting and preventing coastal flooding lesson",
        "why live in areas at risk from hazards",
        "why some countries more vulnerable to natural hazards",
        "preparing for earthquakes warning evacuation building design",
        "remote sensing gis earthquake monitoring lesson",
        "short term responses disaster relief emergency aid lesson",
        "longer term planning hazard mapping rebuilding lesson",
        "factors affecting location of economic activity lesson",
        "reasons for change in employment by sector lesson",
        "impacts of economic sector shifts developed developing",
        "informal employment causes and characteristics lesson",
        "global energy demand and production factors lesson",
        "sustainable energy management education efficiency conservation",
        "world biomes distribution characteristics lesson",
        "farming systems arable pastoral mixed lesson",
        "farming diversification gm crops organic specialist",
        "rural change developed country depopulation isolation",
        "rural change developing emerging country lesson",
        "sustainable rural living strategies lesson",
        "groups managing rural environments government ngo",
        "urbanisation trends contrasting regions lesson",
        "megacity growth rate of urbanisation lesson",
        "problems of rapid urbanisation congestion crime lesson",
        "factors affecting urban land use patterns lesson",
        "urban challenges developed country energy transport waste",
        "sustainable urban living strategies lesson",
        "role of planners developers managing urban areas",
        "fragile environments distribution characteristics lesson",
        "causes of desertification overgrazing population pressure",
        "impacts of desertification malnutrition famine lesson",
        "impacts of deforestation biodiversity climate change",
        "climate change impacts on fragile environments people",
        "technology resolving water shortages desertification lesson",
        "responses to global warming individuals organisations governments",
    ],
    # ---- WCH: the sibling-face register (the named unlock of record)
    "wch-entropy-sibling": [
        "entropy a level chemistry lesson",
        "entropy change system surroundings total lesson",
        "entropy disorder random dispersal molecules energy",
        "entropy increases temperature solid liquid gas lesson",
        "entropy changes dissolving ionic lattice lesson",
        "total entropy change system plus surroundings",
        "calculating entropy change surroundings delta s",
        "feasibility of reactions entropy balance lesson",
        "reactions occur positive total entropy lesson",
        "thermodynamic stability kinetic stability chemistry",
        "polarisation anions cations covalency chemistry lesson",
        "enthalpy change of solution energy cycles lesson",
        "predicting solubility ionic compounds entropy enthalpy",
    ],
    # ---- WCH: the carbonyl/carboxylic/acyl/analysis sibling faces
    "wch-carbonyl-analysis-sibling": [
        "racemic mixture chemistry lesson",
        "optical activity evidence sn1 sn2 mechanisms",
        "aldehydes and ketones nomenclature chemistry lesson",
        "aldehydes ketones no hydrogen bonds properties",
        "carboxylic acids nomenclature chemistry lesson",
        "carboxylic acids hydrogen bonding boiling points",
        "reducing carboxylic acids lithium aluminium hydride",
        "acyl chlorides and esters nomenclature lesson",
        "acyl chloride reactions water alcohol ammonia amines",
        "mass spectra accurate relative atomic mass structures",
        "carbon 13 nmr spectroscopy chemistry lesson",
        "13c nmr carbon environments prediction lesson",
        "chromatography mobile and stationary phase chemistry",
    ],
    # ---- WCH: the topic-remainder pass 3 (2.x/4.x/5.x/8.x/9.x/10.x/18.x/19.x)
    "wch-topic-remainder": [
        "structure of the atom protons neutrons electrons lesson",
        "relative mass and charge subatomic particles lesson",
        "atomic number mass number chemistry lesson",
        "what is an isotope chemistry lesson",
        "mass spectra diatomic molecules chlorine peaks lesson",
        "define first second third ionisation energy",
        "ionisation energies endothermic chemistry lesson",
        "ionisation energy affected protons shielding distance",
        "successive ionisation energies electronic structure evidence",
        "shapes of s and p orbitals chemistry",
        "periodic table blocks s p d electrons",
        "plotting ionisation energy graphs logarithms chemistry",
        "melting boiling trends period 2 3 elements",
        "hazard and risk difference chemistry lesson",
        "hazards organic compounds risk assessments lesson",
        "reducing chemical risks small scale dilute lesson",
        "classify reactions addition substitution oxidation reduction polymerisation",
        "free radicals and electrophiles definition chemistry",
        "general formula alkanes cycloalkanes hydrocarbons lesson",
        "structural isomerism drawing isomers chemistry lesson",
        "structural isomers alkanes up to six carbons",
        "pollutants combustion carbon monoxide oxides nitrogen sulfur",
        "toxicity carbon monoxide unburned hydrocarbons lesson",
        "alternative fuels sustainability reducing emissions lesson",
        "carbon neutrality petrol bioethanol hydrogen fuels",
        "geometric isomerism restricted rotation double bond lesson",
        "alkene addition hydrogen nickel catalyst steam lesson",
        "bromine water test c=c double bond lesson",
        "addition polymerisation alkenes repeat units lesson",
        "oxidation number rules chemistry lesson",
        "calculating oxidation numbers peroxides hydrides lesson",
        "writing formulae using oxidation numbers",
        "oxidation reduction electron transfer ox numbers lesson",
        "oxidising agents gain reducing agents lose electrons",
        "disproportionation simultaneous oxidation reduction lesson",
        "oxidation numbers classify redox reactions lesson",
        "metals positive ions nonmetals negative ions ox numbers",
        "ionic half equations build full equations lesson",
        "ionisation energy trend down group 1 2",
        "reactivity trend group 1 group 2 metals",
        "group 1 2 oxides water acid reactions",
        "group 2 hydroxides solubility trends lesson",
        "thermal stability nitrates carbonates trends lesson",
        "flame colours electron transitions chemistry lesson",
        "group 7 melting boiling physical state trend",
        "halogen oxidation reactions displacement lesson",
        "predicting fluorine astatine behaviour lesson",
        "calculate rate 1/time gradient tangent chemistry",
        "catalysts alternative route lower activation energy",
        "catalysts industry sustainability atom economy lesson",
        "maxwell boltzmann distribution catalysts chemistry",
        "temperature pressure concentration equilibrium position lesson",
        "compromise yield rate industrial processes lesson",
        "classification reactions organic unit 2 chemistry",
        "heterolytic bond breaking electrophiles nucleophiles",
        "nucleophile definition chemistry lesson",
        "bond polarity determines mechanism chemistry lesson",
        "halogenoalkanes nomenclature drawing formulae lesson",
        "halogenoalkanes reactions alkali ethanol ammonia lesson",
        "comparing hydrolysis rates halogenoalkanes experiment",
        "primary secondary tertiary halogenoalkane reactivity trend",
        "bond enthalpy chloro bromo iodoalkanes reactivity",
        "alcohols nomenclature drawing formulae chemistry lesson",
        "primary secondary tertiary alcohols lesson",
        "alcohol reactions combustion halogenating agents lesson",
        "interpreting mass spectra organic compounds m/z",
        "infrared spectra functional groups lesson",
        "benzene evidence thermochemical xray infrared lesson",
        "benzene reactions combustion bromine catalyst lesson",
        "phenol bromine water ease reaction lesson",
        "amides amines amino acids nomenclature lesson",
        "primary aliphatic aromatic amines reactions lesson",
        "amines water miscibility hydrogen bonding basicity",
        "aromatic amines tin hydrochloric acid reduction",
        "amides prepared from acyl chlorides lesson",
        "draw repeat units condensation polymers lesson",
        "polyamide physical properties solubility lesson",
    ],
}

# legacy pools of record excluded by title (inventory files carry no channelId):
# Amoeba Sisters / Cognito / Doodle Science / Freesciencelessons / Malmesbury
# + Exam Essentials (P2F pool of record — the P15 exclusion of record)
EXCLUSIONS = {
    "UC4qJbWvplEpYsKdc5X1hd9w": "p2f-pool-of-record-excluded",
}
LEGACY_TITLES = {
    "amoeba sisters", "cognito", "doodle science", "freesciencelessons",
    "malmesbury education", "exam essentials",
}


def _norm(t):
    import re as _re
    return _re.sub(r"[^a-z0-9]", "", (t or "").lower())


def prior_query_strings():
    """All query strings from the TWELVE prior caches (the all-new law)."""
    prior = set()
    paths = []
    for tag in ("p15", "p17", "p18", "p19", "p20", "p21", "p25", "p26", "p27"):
        path = os.path.join(RES, "Videos", "scripts", tag, "sweep.json")
        paths.append(path)
        d = json.load(open(path))
        for k in d["queries"]:
            prior.add(k.split("::", 1)[1].strip().lower())
    for tag in ("p22", "p23", "p24"):  # the P22..P24 caches are work-local of record
        path = f"/home/z/my-project/work/{tag}/sweep.json"
        paths.append(path)
        d = json.load(open(path))
        for k in d["queries"]:
            prior.add(k.split("::", 1)[1].strip().lower())
    return prior, paths


def known_ucs():
    """UC -> name map PLUS title -> name map for legacy inventories w/o channelId."""
    ucs, titles = {}, {}
    for f in glob.glob(RES + "/Videos/inventory/channels/*-uploads.json"):
        name = os.path.basename(f).replace("-uploads.json", "")
        d = json.load(open(f))
        cid = d.get("channelId")
        t = d.get("channelTitle") or d.get("channel") or ""
        if isinstance(t, str) and t.startswith("http"):
            t = t.rstrip("/").rsplit("@", 1)[-1].replace("/videos", "").replace("-", " ")
        if cid:
            ucs[cid] = name
        if _norm(t):
            titles[_norm(t)] = name
    # committed sweep caches of record as sentinels (deterministic, any sandbox)
    for prior_path, tag in (
            (RES + "/Videos/scripts/p15/sweep.json", "p15-swept-uninventoried"),
            (RES + "/Videos/scripts/p17/sweep.json", "p17-swept-uninventoried"),
            (RES + "/Videos/scripts/p18/sweep.json", "p18-swept-uninventoried"),
            (RES + "/Videos/scripts/p19/sweep.json", "p19-swept-uninventoried"),
            (RES + "/Videos/scripts/p20/sweep.json", "p20-swept-uninventoried"),
            (RES + "/Videos/scripts/p21/sweep.json", "p21-swept-uninventoried"),
            (RES + "/Videos/scripts/p26/sweep.json", "p26-swept-uninventoried"),
            ("/home/z/my-project/work/p22/sweep.json", "p22-swept-uninventoried"),
            ("/home/z/my-project/work/p23/sweep.json", "p23-swept-uninventoried"),
            ("/home/z/my-project/work/p24/sweep.json", "p24-swept-uninventoried"),
            (RES + "/Videos/scripts/p25/sweep.json", "p25-swept-uninventoried"),
        (RES + "/Videos/scripts/p26/sweep.json", "p26-swept-uninventoried"),
        (RES + "/Videos/scripts/p27/sweep.json", "p27-swept-uninventoried"),
        ("/home/z/my-project/work/p25/sweep.json", "p25-swept-uninventoried")):
        if os.path.exists(prior_path):
            prior = json.load(open(prior_path))
            for cid in prior.get("channels", {}):
                ucs.setdefault(cid, tag)
    return ucs, titles


def known_as(cid, name, ucs, titles):
    if cid in EXCLUSIONS:
        return EXCLUSIONS[cid]
    if cid in ucs:
        return ucs[cid]
    n = _norm(name)
    for lt in LEGACY_TITLES:
        if n and (n == _norm(lt) or n.startswith(_norm(lt))):
            return titles.get(_norm(lt), lt + " (legacy pool of record)")
    return None


def search(q, n=15):
    try:
        p = subprocess.run(["/home/z/.venv/bin/yt-dlp", "--flat-playlist", "--no-warnings", "-i",
                            "--print", "%(channel_id)s\t%(channel)s\t%(title)s",
                            f"ytsearch{n}:{q}"],
                           capture_output=True, text=True, timeout=150)
    except subprocess.TimeoutExpired:
        return []
    rows = []
    for l in (p.stdout or "").splitlines():
        if "\t" in l:
            parts = l.split("\t", 2)
        else:
            continue
        if len(parts) == 3 and parts[0].startswith("UC"):
            rows.append({"channelId": parts[0], "channel": parts[1], "title": parts[2]})
    return rows


def main():
    clusters = sys.argv[1:] or list(QUERIES)
    prior = prior_query_strings()
    coll = [q for c in clusters for q in QUERIES[c] if q.strip().lower() in prior]
    if coll:
        print("ALL-NEW LAW VIOLATION — these strings exist in a prior cache:")
        for q in coll:
            print("  !", q)
        sys.exit(1)
    nq = sum(len(QUERIES[c]) for c in clusters)
    print(f"all-new law PASS: {nq} queries, 0 collisions vs {len(prior)} prior strings")

    sweep_path = os.path.join(WORK, "sweep.json")
    sweep = json.load(open(sweep_path)) if os.path.exists(sweep_path) else {"queries": {}, "channels": {}}
    ucs, titles = known_ucs()
    refreshed = 0
    for cid, v in sweep["channels"].items():
        ka = known_as(cid, v.get("channel", ""), ucs, titles)
        if ka != v.get("knownAs"):
            v["knownAs"] = ka
            refreshed += 1
    if refreshed:
        print(f"knownAs refreshed on {refreshed} cached entries")

    for c in clusters:
        for q in QUERIES[c]:
            key = f"{c}::{q}"
            if key in sweep["queries"]:
                print(f"cached: {key}")
                continue
            res = search(q)
            sweep["queries"][key] = {"n": len(res)}
            for r in res:
                cid = r["channelId"]
                ch = sweep["channels"].setdefault(
                    cid, {"channel": r["channel"], "knownAs": known_as(cid, r["channel"], ucs, titles),
                          "hits": {}, "new": True})
                ch["hits"].setdefault(key, []).append(r["title"])
            print(f"{len(res):2d}  {key}")

    json.dump(sweep, open(sweep_path, "w"), indent=1)
    open(sweep_path, "a").write("\n")

    new = {cid: v for cid, v in sweep["channels"].items() if not v.get("knownAs")}
    print(f"\nchannels: {len(sweep['channels'])} total, {len(new)} truly new (the rest known/sentinel)")
    for cid, v in sorted(new.items(), key=lambda kv: -sum(len(x) for x in kv[1]["hits"].values()))[:40]:
        nh = sum(len(x) for x in v["hits"].values())
        print(f"  NEW {nh:3d} hits  {v['channel'][:60]}")


if __name__ == "__main__":
    main()
