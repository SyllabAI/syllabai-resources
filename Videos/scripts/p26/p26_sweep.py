#!/usr/bin/env python3
"""P26 discovery sweep: targeted YouTube search over the POST-P25 corpus residual,
scoped by the owner's "Proceed" (2026-12-12) — the P26 residual wave, the SECOND
PASS on the two deficits the P25 deficit-point angle just unlocked:
igcse-geography-19 (4GE1, 171 left — the remaining deficit is the
case-study/fieldwork-envelope register: the six case-study points
S1.162/S2.172/S3.182/S4.192/S5.202/S6.212 + the named-impacts point S3.181 + the
bindable fieldwork/skills envelope S3.045-055/S6.070-080/S9.097-129) and
ial-chemistry-17 (WCH, 112 left — the remaining registers ride NEW supply
classes: the PRACTICAL-DEMONSTRATION register for the 8.x group register and the
titration/rates techniques, and the SPEC-CODE pass 2 at the remaining topic
faces). 283 of the 1,910 residual points (14.8%).

Angle classes of record for this sweep (the FRESH-ANGLE claim, machine-checked):
the 4GE1 queries run at the NAMED-CASE-STUDY granularity (never swept — the six
prior geography sweeps ran paper/revision/fieldwork-enquiry/course-level
case-study/unit-topic queries and the P25 wave ran the point-level conceptual
register; the named-case envelope — Boscastle/Holderness/Kobe/Haiti/Katrina/
Three Gorges/Kibera/Curitiba — is the register the spec's case-study points
honestly live in) and at the PER-SKILL PRODUCTION granularity (the P25
fieldwork-skills cluster ran six generic combined queries; P26 runs one query
per skill at the draw/construct/interpret register). The WCH queries run the
PRACTICAL-DEMONSTRATION register (a supply class no prior sweep ran — the demo/
experiment/technique videos the 8.x 'know the reactions / know experimental
procedures' points and the volumetric/rates techniques honestly live in) and
the SPEC-CODE pass 2 (chemworks established the register at topic 1; P26 probes
the remaining topic faces for coded series).

All query strings are NEW relative to the TEN committed/work-local caches
(P15..P25, 593 prior strings) — machine-checked in-script (the all-new law).
Dedupe vs (a) all inventoried channels (inventory/channels/*-uploads.json —
includes the P22 x21 + P23 x15 + P24 x23 + P25 x26 pools), (b) the P15 sweep's
231 harvested channels, (c) P17's 292, (d) P18's 299, (e) P19's 389, (f) P20's
476, (g) P21's 110, (h) P22's 96 (work cache), (i) P23's 118 (work cache),
(j) P24's 246 (work cache), (k) P25's sweep results (work cache) —
swept-but-uninventoried channels carry a sentinel: flagged, not hidden
(re-proposable WITH disclosure). Cache-resumable: results append to
work/p26/sweep.json.

Usage: python3 p26_sweep.py [cluster ...]
"""
import json, os, subprocess, sys, glob

WORK = "/home/z/my-project/work/p26"
RES = "/home/z/my-project/repos/syllabai-resources"
HUB = "/home/z/my-project/repos/syllabai-v2-fresh"
os.makedirs(WORK, exist_ok=True)

QUERIES = {
    # ---- 4GE1: the named case-study envelope register (never swept)
    "ge1-case-studies": [
        "Boscastle flood 2004 flood defence scheme geography lesson",
        "Bangladesh river flooding management embankments geography lesson",
        "Holderness coast coastal management scheme geography lesson",
        "coastal management case study groynes sea wall managed retreat lesson",
        "Bangladesh coastal flooding storm surge case study geography lesson",
        "Japan 2011 tsunami hazard management defences geography lesson",
        "Kobe earthquake 1995 responses hazard management geography lesson",
        "Haiti earthquake 2010 impacts responses geography lesson",
        "Nepal earthquake 2015 case study hazard management geography lesson",
        "Mount St Helens eruption 1980 case study impacts geography lesson",
        "Nyiragongo eruption 2002 volcano case study geography lesson",
        "Hurricane Katrina New Orleans impacts responses geography lesson",
        "Typhoon Haiyan Philippines impacts responses geography lesson",
        "Cyclone Nargis Myanmar case study impacts geography lesson",
        "China Three Gorges dam energy resource management geography lesson",
        "Kenya geothermal energy development case study geography lesson",
        "UK energy mix energy resource management case study geography lesson",
        "rural depopulation diversification UK case study geography lesson",
        "Green Revolution India farming case study geography lesson",
        "Kibera squatter settlement Nairobi case study geography lesson",
        "Dharavi slum upgrading case study geography lesson",
        "Curitiba sustainable urban planning case study geography lesson",
        "Masdar City sustainable urban case study geography lesson",
        "Freiburg sustainable city case study geography lesson",
        "Sahel desertification case study management geography lesson",
    ],
    # ---- 4GE1: the per-skill production register (one query per skill)
    "ge1-fieldwork-skills-p26": [
        "how to draw a population pyramid geography lesson",
        "choropleth map how to draw interpret geography lesson",
        "flow line map how to draw geography lesson",
        "scatter graph trend line correlation geography lesson",
        "geography cross section river valley how to draw lesson",
        "grid references eastings northings OS maps geography lesson",
        "map scale distance direction skills geography lesson",
        "site situation shape of settlements geography lesson",
        "GIS geographic information systems analysis geography lesson",
        "census data geography investigation skills lesson",
        "fieldwork data collection sheet design geography lesson",
        "geography field sketch how to draw lesson",
        "geography fieldwork conclusions evaluation lesson",
    ],
    # ---- WCH: the practical-demonstration register (a supply class no prior sweep ran)
    "wch-practical-demos": [
        "flame tests demonstration group 1 group 2 compounds chemistry",
        "group 2 metals reactions water oxygen chemistry demonstration",
        "group 2 oxides water dilute acid reactions experiment chemistry",
        "group 2 hydroxides sulfates solubility trend experiment chemistry",
        "thermal decomposition group 2 carbonates nitrates experiment chemistry",
        "halogens displacement reactions experiment bromide iodide chemistry",
        "halides concentrated sulfuric acid experiment observations chemistry",
        "oxidation reduction electron transfer demonstration chemistry",
        "disproportionation chlorine water demonstration chemistry",
        "ionic half equations construction practice chemistry lesson",
        "titration technique burette pipette uncertainty chemistry practical",
        "rate of reaction tangent gradient graph method chemistry",
        "measuring gas volume collection experiment chemistry practical",
        "preparing standard solution volumetric flask chemistry practical",
    ],
    # ---- WCH: the spec-code register pass 2 (the remaining topic faces)
    "wch-spec-code-pass2": [
        "IAL Pearson Edexcel chemistry 2.1 structure of atom lesson",
        "IAL Pearson Edexcel chemistry 2.8 ionisation energy lesson",
        "IAL Pearson Edexcel chemistry 8.1 oxidation numbers lesson",
        "IAL Pearson Edexcel chemistry 8.13 group 1 group 2 reactions lesson",
        "IAL Pearson Edexcel chemistry 9.3 rate calculation lesson",
        "IAL Pearson Edexcel chemistry 10.15 alcohols nomenclature lesson",
        "IAL Pearson Edexcel chemistry 12.2 entropy lesson",
        "IAL Pearson Edexcel chemistry 15.6 aldehydes ketones lesson",
        "IAL Pearson Edexcel chemistry 18.1 benzene evidence lesson",
        "IAL Pearson Edexcel chemistry 19.1 amines amides nomenclature lesson",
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
    """All query strings from the TEN prior caches (the all-new law)."""
    prior = set()
    for tag in ("p15", "p17", "p18", "p19", "p20", "p21"):
        path = os.path.join(RES, "Videos", "scripts", tag, "sweep.json")
        d = json.load(open(path))
        for k in d["queries"]:
            prior.add(k.split("::", 1)[1].strip().lower())
    for tag in ("p22", "p23", "p24", "p25"):  # the P22..P25 caches are work-local of record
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
            ("/home/z/my-project/work/p24/sweep.json", "p24-swept-uninventoried"),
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
