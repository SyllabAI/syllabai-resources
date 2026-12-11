#!/usr/bin/env python3
"""P25 discovery sweep: targeted YouTube search over the POST-P24 corpus residual,
scoped by the owner's "Proceed with Next lane" (2026-12-11) — the P25 residual wave
on the next tier: igcse-geography-19 (4GE1, 183 left — the scarcity call of record:
five dedicated sweeps, 0 honest binds) and ial-chemistry-17 (WCH, 141 left — the
supply-bottleneck call of record: no pool scoped). 324 of the 1,951 residual points
(16.6%). The just-worked tier (4IT1 87 / 4MA1-F 86 / 4MA1-H 83) stays out of scope:
P24 swept exactly that topic-lecture granularity, and those remainders are the
honest-ladder classes re-adjudicable only with a terminology/section map of record.

Angle classes of record for this sweep (the FRESH-ANGLE claim, machine-checked):
4GE1 queries at the DEFICIT-POINT granularity (the five prior geography sweeps ran
paper/revision/fieldwork-enquiry/case-study/unit-topic queries — 47 strings of
record — never the point-level conceptual register: drainage-basin features, storm
hydrographs, water-quality variation, coastal ecosystems, Malthus/Boserup,
informal employment, megacities, desertification, WTO/IMF, sampling procedures);
WCH queries at the DEFICIT-POINT granularity (the six prior chemistry sweeps ran
unit-revision/topic-class/mechanism-series queries — 61 strings of record — never
the specific unmapped CORE PRACTICALS CP1/CP3/CP5/CP6/CP7/CP15 nor the AS-content
point register: relative atomic mass, empirical formula from experimental data,
reacting-mass/gas-volume calculations, halogenoalkane hydrolysis rates,
2-methylpropan-2-ol chlorination, propan-1-ol oxidation, mass-spectrum/IR
interpretation, entropy/Born-Haber, optical activity/SN1-SN2, 13C NMR,
chromatography phases, benzene delocalisation, amines/diazonium/condensation
polymers, Group 1/2 solubility/thermal-stability registers, oxidation numbers,
Maxwell-Boltzmann/Le Chatelier). THE MACHINE-CHECKABLE WCH CP GATE: the WCH spine
binds CORE PRACTICAL N points 1:1 (the P24 WBI CP-gate analog) — the CP queries
target those six machine-checkable points of record.

All query strings are NEW relative to the NINE committed/work-local caches
(P15..P24, 489 prior strings) — machine-checked in-script (the all-new law).
Dedupe vs (a) all inventoried channels (inventory/channels/*-uploads.json —
includes the P22 x21 + P23 x15 + P24 x23 pools), (b) the P15 sweep's 231 harvested
channels, (c) P17's 292, (d) P18's 299, (e) P19's 389, (f) P20's 476, (g) P21's
110, (h) P22's 96 (work cache), (i) P23's 118 (work cache), (j) P24's 246 (work
cache) — swept-but-uninventoried channels carry a sentinel: flagged, not hidden
(re-proposable WITH disclosure). Cache-resumable: results append to
work/p25/sweep.json.

Usage: python3 p25_sweep.py [cluster ...]
"""
import json, os, subprocess, sys, glob

WORK = "/home/z/my-project/work/p25"
RES = "/home/z/my-project/repos/syllabai-resources"
HUB = "/home/z/my-project/repos/syllabai-v2-fresh"
os.makedirs(WORK, exist_ok=True)

QUERIES = {
    # ---- WCH: the machine-checkable CORE PRACTICAL register (the six unmapped CPs)
    "wch-core-practicals": [
        "Edexcel IAL chemistry core practical 1 molar volume of a gas experiment lesson",
        "Edexcel IAL chemistry core practical 3 concentration hydrochloric acid titration lesson",
        "Edexcel IAL chemistry core practical 5 hydrolysis halogenoalkanes rates experiment lesson",
        "Edexcel IAL chemistry core practical 6 chlorination 2-methylpropan-2-ol lesson",
        "Edexcel IAL chemistry core practical 7 oxidation propan-1-ol propanal lesson",
        "Edexcel IAL chemistry core practical 15 inorganic organic unknowns analysis lesson",
    ],
    # ---- WCH: moles/formulae/equations (topic 1 register)
    "wch-moles-formulae": [
        "Edexcel IAL chemistry relative atomic mass relative molecular mass lesson",
        "Edexcel IAL chemistry concentration solution mol dm-3 g dm-3 lesson",
        "Edexcel IAL chemistry empirical molecular formula experimental data lesson",
        "Edexcel IAL chemistry reacting masses gas volumes calculation lesson",
        "Edexcel IAL chemistry determine formula by experiment evaluation lesson",
        "Edexcel IAL chemistry ionic full equations state symbols test tube lesson",
    ],
    # ---- WCH: AS organic (topics 4-5)
    "wch-organic-as": [
        "Edexcel IAL chemistry IUPAC nomenclature alkanes alkenes lesson",
        "Edexcel IAL chemistry structural isomers alkanes cycloalkanes lesson",
        "Edexcel IAL chemistry alkane combustion pollutants alternative fuels lesson",
        "Edexcel IAL chemistry homologous series functional group lesson",
        "Edexcel IAL chemistry free radical electrophile homolytic heterolytic lesson",
        "Edexcel IAL chemistry alkene reactions hydrogenation bromine water lesson",
        "Edexcel IAL chemistry geometric isomerism restricted rotation lesson",
        "Edexcel IAL chemistry addition polymerisation repeat unit lesson",
    ],
    # ---- WCH: A2 organic halogenoalkanes/alcohols/analysis (topic 10)
    "wch-organic-a2-halogenol": [
        "Edexcel IAL chemistry classify reactions addition elimination substitution lesson",
        "Edexcel IAL chemistry heterolytic fission electrophile nucleophile lesson",
        "Edexcel IAL chemistry bond polarity reaction mechanism lesson",
        "Edexcel IAL chemistry halogenoalkanes nomenclature reactions KOH lesson",
        "Edexcel IAL chemistry primary secondary tertiary halogenoalkane reactivity trend lesson",
        "Edexcel IAL chemistry halogenoalkane bond enthalpy chloro bromo iodo lesson",
        "Edexcel IAL chemistry alcohols classification oxidation combustion PCl5 lesson",
        "Edexcel IAL chemistry mass spectrum interpretation organic structures lesson",
        "Edexcel IAL chemistry infrared spectra functional groups lesson",
    ],
    # ---- WCH: entropy/lattice/Born-Haber (topic 12)
    "wch-energetics-entropy": [
        "Edexcel IAL chemistry entropy disorder system surroundings lesson",
        "Edexcel IAL chemistry entropy total feasibility spontaneous lesson",
        "Edexcel IAL chemistry lattice enthalpy electron affinity atomisation lesson",
        "Edexcel IAL chemistry born haber cycle experimental theoretical lesson",
        "Edexcel IAL chemistry anion polarisation covalency ionic bond lesson",
        "Edexcel IAL chemistry enthalpy solution energy cycles lesson",
        "Edexcel IAL chemistry thermodynamic kinetic stability lesson",
        "Edexcel IAL chemistry entropy solubility ionic compounds predict lesson",
    ],
    # ---- WCH: carbonyl/acids/acyl/NMR/benzene (topics 15+18)
    "wch-carbonyl-acids-nmr": [
        "Edexcel IAL chemistry optical activity polarimetry racemic lesson",
        "Edexcel IAL chemistry optical activity SN1 SN2 mechanism evidence lesson",
        "Edexcel IAL chemistry aldehydes ketones nomenclature reactions lesson",
        "Edexcel IAL chemistry Fehling Tollens carbonyl tests lesson",
        "Edexcel IAL chemistry carboxylic acids nomenclature properties lesson",
        "Edexcel IAL chemistry acyl chlorides esters reactions ammonia lesson",
        "Edexcel IAL chemistry carbon 13 NMR spectra environments lesson",
        "Edexcel IAL chemistry chromatography mobile stationary phase lesson",
        "Edexcel IAL chemistry benzene delocalised structure stability lesson",
        "Edexcel IAL chemistry phenol bromine water reactivity lesson",
    ],
    # ---- WCH: amines/polymers/amino acids (topic 19)
    "wch-amines-polymers": [
        "Edexcel IAL chemistry amines amides amino acids nomenclature lesson",
        "Edexcel IAL chemistry butylamine reactions primary aliphatic amines lesson",
        "Edexcel IAL chemistry aromatic amines reduction nitro tin lesson",
        "Edexcel IAL chemistry diazonium ions azo dyes lesson",
        "Edexcel IAL chemistry condensation polymerisation nylon polyamide lesson",
        "Edexcel IAL chemistry amino acids characteristic behaviour experiments lesson",
    ],
    # ---- WCH: atomic structure + groups + redox (topics 2+8)
    "wch-atomic-groups-redox": [
        "Edexcel IAL chemistry ionisation energies trends explanation lesson",
        "Edexcel IAL chemistry orbitals sub-shells electron configuration lesson",
        "Edexcel IAL chemistry mass spectrometer principles spectra lesson",
        "Edexcel IAL chemistry mass spectra diatomic chlorine peak heights lesson",
        "Edexcel IAL chemistry periodic table blocks s p d lesson",
        "Edexcel IAL chemistry group 1 group 2 reactions oxygen chlorine water lesson",
        "Edexcel IAL chemistry group 2 hydroxides sulfates solubility trend lesson",
        "Edexcel IAL chemistry thermal stability nitrates carbonates trend lesson",
        "Edexcel IAL chemistry flame colours electron transitions lesson",
        "Edexcel IAL chemistry oxidation numbers rules peroxides lesson",
        "Edexcel IAL chemistry ionic half equations construction lesson",
        "Edexcel IAL chemistry group 7 halogens reactivity displacement lesson",
        "Edexcel IAL chemistry volumetric analysis uncertainty titration lesson",
    ],
    # ---- WCH: rates/equilibria (topic 9)
    "wch-rates-equilibria": [
        "Edexcel IAL chemistry rate calculation 1/t tangent lesson",
        "Edexcel IAL chemistry catalysts activation energy alternative route lesson",
        "Edexcel IAL chemistry maxwell boltzmann distribution catalyst lesson",
        "Edexcel IAL chemistry dynamic equilibrium reversible reactions lesson",
        "Edexcel IAL chemistry le chatelier temperature pressure concentration lesson",
        "Edexcel IAL chemistry industrial compromise conditions evaluate data lesson",
    ],
    # ---- 4GE1: physical topics at deficit-point granularity (rivers/coasts/hazards)
    "ge1-physical-points": [
        "drainage basin features watershed channel network geography lesson",
        "river regimes storm hydrograph factors geography lesson",
        "river flooding causes rainfall intensity monsoon geography lesson",
        "water quality variation pollution agriculture sewage geography lesson",
        "river management strategies developed country case study lesson",
        "coastal erosion depositional landforms headlands bays geography lesson",
        "coastal ecosystems coral reefs mangroves sand dunes geography lesson",
        "coastal management strategies hard soft engineering conflict lesson",
        "coastal flooding storm surge tsunami causes prediction lesson",
        "tropical cyclone formation ocean temperature wind shear geography lesson",
        "volcanic earthquake hazards plate boundaries hotspots lesson",
        "hazard vulnerability developed developing countries geography lesson",
        "hazard management responses relief risk assessment geography lesson",
    ],
    # ---- 4GE1: human topics at deficit-point granularity (econ/rural/urban/global)
    "ge1-human-points": [
        "employment sector shifts primary secondary tertiary geography lesson",
        "informal employment characteristics causes geography lesson",
        "Malthus Boserup population resource theory geography lesson",
        "energy demand production global variation geography lesson",
        "energy sustainability efficiency conservation geography lesson",
        "world biomes distribution characteristics geography lesson",
        "farming systems food supply rural change geography lesson",
        "rural change diversification developed country geography lesson",
        "urbanisation trends megacities rate factors geography lesson",
        "rapid urbanisation problems congestion squatter geography lesson",
        "urban land use patterns values accessibility geography lesson",
        "rural urban fringe housing retail development geography lesson",
        "sustainable urban living strategies geography lesson",
        "desertification causes impacts management geography lesson",
        "deforestation impacts biodiversity climate geography lesson",
        "rainforest sustainable management strategies geography lesson",
        "global institutions WTO IMF world trade geography lesson",
        "migration push pull factors types geography lesson",
        "globalisation impacts benefits costs geography lesson",
        "mass tourism growth impacts management geography lesson",
    ],
    # ---- 4GE1: the fieldwork/skills register (the bindable S3/S6/S9 points)
    "ge1-fieldwork-skills": [
        "geography fieldwork sampling systematic random stratified lesson",
        "geography fieldwork data presentation graphs analysis lesson",
        "geography statistics mean median interquartile scatter lesson",
        "population pyramids choropleth flow line maps interpretation lesson",
        "geography sketch maps photo interpretation skills lesson",
        "geography fieldwork risk assessment equipment accuracy lesson",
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
    """All query strings from the NINE prior caches (the all-new law)."""
    prior = set()
    for tag in ("p15", "p17", "p18", "p19", "p20", "p21"):
        path = os.path.join(RES, "Videos", "scripts", tag, "sweep.json")
        d = json.load(open(path))
        for k in d["queries"]:
            prior.add(k.split("::", 1)[1].strip().lower())
    for tag in ("p22", "p23", "p24"):  # the P22/P23/P24 caches are work-local of record
        path = f"/home/z/my-project/work/{tag}/sweep.json"
        d = json.load(open(path))
        for k in d["queries"]:
            prior.add(k.split("::", 1)[1].strip().lower())
    return prior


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
            ("/home/z/my-project/work/p22/sweep.json", "p22-swept-uninventoried"),
            ("/home/z/my-project/work/p23/sweep.json", "p23-swept-uninventoried"),
            ("/home/z/my-project/work/p24/sweep.json", "p24-swept-uninventoried")):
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
    prior = prior_query_strings()
    coll = [q for qs in QUERIES.values() for q in qs if q.strip().lower() in prior]
    if coll:
        print("ALL-NEW LAW VIOLATION — these strings exist in a prior cache:")
        for q in coll:
            print("  !", q)
        sys.exit(1)
    nq = sum(len(v) for v in QUERIES.values())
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
        json.dump(sweep, open(sweep_path, "w"))
        print(f"knownAs refreshed on {refreshed} cached entries")
    clusters = sys.argv[1:] or list(QUERIES)
    done = 0
    for cl in clusters:
        for q in QUERIES[cl]:
            if f"{cl}::{q}" in sweep["queries"]:
                continue
            rows = search(q)
            sweep["queries"][f"{cl}::{q}"] = {"n": len(rows), "rows": rows}
            done += 1
            print(f"[{cl}] {q!r} -> {len(rows)} hits", flush=True)
            for r in rows:
                c = sweep["channels"].setdefault(r["channelId"], {
                    "channel": r["channel"], "clusters": {}, "titles": [],
                    "knownAs": known_as(r["channelId"], r["channel"], ucs, titles)})
                c["clusters"][cl] = c["clusters"].get(cl, 0) + 1
                if len(c["titles"]) < 4:
                    c["titles"].append(r["title"])
            json.dump(sweep, open(sweep_path, "w"))
    if done == 0:
        print("all queries already cached")
    print("\n=== per-channel cluster density (truly new channels, ranked) ===")
    newc = {k: v for k, v in sweep["channels"].items() if v.get("knownAs") is None}
    resurf = {k: v for k, v in sweep["channels"].items()
              if (v.get("knownAs") or "").endswith("-swept-uninventoried")}
    if resurf:
        top = sorted(resurf.items(), key=lambda kv: -sum(kv[1]["clusters"].values()))[:10]
        print("swept-uninventoried resurfacing (top 10):")
        for cid, v in top:
            print(f"  {sum(v['clusters'].values()):3d}  {v.get('knownAs')[:4]}  {v['channel'][:36]:36s} {cid}")
    excl = {k: v for k, v in sweep["channels"].items() if (v.get("knownAs") or "").startswith("p2f")}
    if excl:
        print(f"excluded-of-record still surfacing: {[(v['channel'], sum(v['clusters'].values())) for v in excl.values()]}")
    ranked = sorted(newc.items(), key=lambda kv: -sum(kv[1]["clusters"].values()))
    for cid, v in ranked[:50]:
        tot = sum(v["clusters"].values())
        print(f"{tot:3d}  {v['channel'][:40]:40s} {cid}  {dict(sorted(v['clusters'].items(), key=lambda x: -x[1]))}")
    print(f"\nknown channels seen (deduped): {sum(1 for v in sweep['channels'].values() if v.get('knownAs'))}")
    print(f"total distinct channels: {len(sweep['channels'])} (new: {len(newc)})")
    json.dump(sweep, open(sweep_path, "w"))


if __name__ == "__main__":
    main()
