#!/usr/bin/env python3
"""P24 discovery sweep: targeted YouTube search over the POST-P23 corpus residual,
scoped by the owner's "Proceed with (a)" — the P24 residual wave on the next tier:
ial-biology-18 (WBI, 103 left — the Edexcel IAL biology topic/core-practical
residual: water-as-solvent, monosaccharides, genetic screening, cell theory,
plant fibres/starch sustainability, chromatography pigments, antibiotics CP,
bacterial growth curve, redox-indicator respiration CP, nervous/hormonal
coordination, microarrays, habituation),
igcse-maths-a-18-higher (4MA1-H, 99 left — the foundation-crossover topic points:
common denominators, ordering decimals, percent-fraction-decimal, Venn sets,
direct proportion, expanding linear products, nth term, non-linear gradients,
maxima/minima by shape, vector resultant, transformations, IQR from cf,
probability complement),
igcse-ict-17 (4IT1, 93 left — the theory-chapter points: digital devices,
mainframe/microprocessor, storage R/RW, bandwidth/latency, client-server,
online payments, digital divide, staying safe online, image types,
software effectiveness).

Angle classes of record for this sweep: WBI TOPIC-LECTURE + CORE-PRACTICAL
queries at the deficit topic level (never swept at this granularity — P21's WBI
finds were unit-revision + structure-questions), 4MA1-H TOPIC-LECTURE queries at
the exact crossover points (the P22 lesson of record: paper-question registers
are anchors, not spec binds — this wave sweeps the topic lecture supply), and
4IT1 THEORY-CHAPTER queries (the P22 find was the practical-paper register; the
theory points were never content-swept).

All query strings are NEW relative to the EIGHT committed caches (P15..P23) —
machine-checked in-script (the all-new law). Dedupe vs (a) all inventoried
channels (inventory/channels/*-uploads.json — includes the P22 x21 + P23 x15
pools), (b) the P15 sweep's 231 harvested channels, (c) P17's 292, (d) P18's
299, (e) P19's 389, (f) P20's 476, (g) P21's 110, (h) P22's 96 (work cache),
(i) P23's 118 (work cache) — swept-but-uninventoried channels carry a sentinel:
flagged, not hidden (re-proposable WITH disclosure). Cache-resumable: results
append to work/p24/sweep.json.

Usage: python3 p24_sweep.py [cluster ...]
"""
import json, os, subprocess, sys, glob

WORK = "/home/z/my-project/work/p24"
RES = "/home/z/my-project/repos/syllabai-resources"
HUB = "/home/z/my-project/repos/syllabai-v2-fresh"
os.makedirs(WORK, exist_ok=True)

QUERIES = {
    "wbi-core-practicals": [
        "Edexcel IAL biology core practical antibiotics bacteria technique lesson",
        "Edexcel IAL biology core practical respiration redox indicator lesson",
        "Edexcel IAL biology chromatography chloroplast pigments lesson",
        "Edexcel IAL biology water potential core practical lesson",
    ],
    "wbi-topic-lectures": [
        "Edexcel IAL biology water solvent transport dipole lesson",
        "Edexcel IAL biology genetic screening carriers lesson",
        "Edexcel IAL biology habituation kinesis taxic topic lesson",
        "Edexcel IAL biology bacterial growth curve phases lesson",
        "Edexcel IAL biology microarrays gene technology lesson",
        "Edexcel IAL biology plant fibres starch sustainability lesson",
        "Edexcel IAL biology cell theory tissues organs lesson",
    ],
    "wbi-unit-revision": [
        "Edexcel IAL biology WBI11 WBI12 topic revision class",
        "Edexcel IAL biology unit 3 topic by topic revision lesson",
        "Edexcel IAL biology unit 4 biodiversity niches revision lesson",
    ],
    "ma1h-topic-lectures": [
        "iGCSE Maths higher cumulative frequency interquartile range lesson",
        "IGCSE Maths describing single transformation fully lesson",
        "IGCSE Maths resultant of two vectors lesson",
        "GCSE higher maths nth term arithmetic sequence lesson",
    ],
    "ma1h-basics": [
        "IGCSE maths common denominators lesson",
        "IGCSE maths ordering decimals lesson",
        "IGCSE maths percentage as fraction and decimal lesson",
        "GCSE maths direct proportion unknown quantity lesson",
        "IGCSE maths expanding product of two linear expressions lesson",
    ],
    "ma1h-probability-sets": [
        "IGCSE maths Venn diagram sets number of elements lesson",
        "IGCSE maths probability complement event lesson",
        "GCSE maths quadratic equation from context lesson",
    ],
    "ict17-theory-ch1": [
        "iGCSE ICT Edexcel chapter 1 digital devices lesson",
        "IGCSE ICT theory mainframe microprocessor lesson",
        "IGCSE ICT storage media recordable rewritable lesson",
    ],
    "ict17-networks-safety": [
        "IGCSE ICT bandwidth latency user experience lesson",
        "IGCSE ICT client server network servers lesson",
        "IGCSE ICT online payment systems lesson",
        "IGCSE ICT staying safe online cyber bullying lesson",
        "IGCSE ICT digital divide unequal access lesson",
    ],
    "ict17-software-images": [
        "IGCSE ICT bitmap vector image types lesson",
        "IGCSE ICT word processing spreadsheet database effectiveness lesson",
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
    """All query strings from the EIGHT prior caches (the all-new law)."""
    prior = set()
    for tag in ("p15", "p17", "p18", "p19", "p20", "p21"):
        path = os.path.join(RES, "Videos", "scripts", tag, "sweep.json")
        d = json.load(open(path))
        for k in d["queries"]:
            prior.add(k.split("::", 1)[1].strip().lower())
    for tag in ("p22", "p23"):  # the P22/P23 caches are work-local of record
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
            ("/home/z/my-project/work/p23/sweep.json", "p23-swept-uninventoried")):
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
        p = subprocess.run(["/home/z/.local/bin/yt-dlp", "--flat-playlist", "--no-warnings", "-i",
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
    for cid, v in ranked[:45]:
        tot = sum(v["clusters"].values())
        print(f"{tot:3d}  {v['channel'][:40]:40s} {cid}  {dict(sorted(v['clusters'].items(), key=lambda x: -x[1]))}")
    print(f"\nknown channels seen (deduped): {sum(1 for v in sweep['channels'].values() if v.get('knownAs'))}")
    print(f"total distinct channels: {len(sweep['channels'])} (new: {len(newc)})")
    json.dump(sweep, open(sweep_path, "w"))


if __name__ == "__main__":
    main()
