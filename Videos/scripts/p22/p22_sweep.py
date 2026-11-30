#!/usr/bin/env python3
"""P22 discovery sweep: targeted YouTube search over the POST-P21 corpus residual,
scoped by owner order to the chemistry/ICT/maths registers — ial-chemistry-17
(WCH, 141 left — the P21 topicwise-question classes landed anchors + 78 spec rows
but the content binds stay thin), igcse-ict-17 (4IT1, 106 left — NO pool ever
filed; the ICT register has NEVER been swept in any prior lane), igcse-maths-a-18-
higher (4MA1-H, 100 left) + igcse-maths-a-18-foundation (4MA1-F, 95 left) — the
linear faces of the 4MA1 register whose modular-24 unit courses (4XMAF/4XMAH)
ride the same register (the P20 TARGETS convention: pools route onto the faces
the titles honestly name).

Angle classes of record for this sweep: ICT THEORY-REGISTER queries (the 4IT1
spec's hardware/software/networks/systems topics by name — a register never
harvested before), ICT paper-level classes (the 4IT1 written + practical exam
pair), chemistry CONTENT queries at the unit-topic level (organic synthesis,
transition metals, equilibria, NMR/analysis), and maths TOPIC-NAME + paper-level
classes (4MA1 statistics/geometry/number topics; 1H/2H/1F walkthroughs).

All query strings are NEW relative to the SIX committed caches (P15..P21) —
machine-checked in-script (the all-new law) — so the deduped channels are
sentinel resurfacing or new finds, not re-harvest. Dedupe vs (a) all inventoried
channels (inventory/channels/*-uploads.json — now includes the P21 pools x9),
(b) the P15 sweep's 231 harvested channels, (c) P17's 292, (d) P18's 299,
(e) P19's 389, (f) P20's 476, (g) P21's 110 — swept-but-uninventoried channels
carry a sentinel: flagged, not hidden (re-proposable WITH disclosure).
Cache-resumable: results append to work/p22/sweep.json.

Usage: python3 p22_sweep.py [cluster ...]
"""
import json, os, subprocess, sys, glob

WORK = "/home/z/my-project/work/p22"
RES = "/home/z/my-project/worktrees/p22-gap-profile"
os.makedirs(WORK, exist_ok=True)

# gap clusters -> queries (owner scope: the chemistry/ICT/maths registers; every
# string is NEW vs the six committed sweep caches)
QUERIES = {
    "ict-theory-classes": [
        "Edexcel IGCSE ICT 4IT1 hardware software theory lesson",
        "Edexcel international GCSE ICT networks database systems class",
        "IGCSE ICT Edexcel operating system user interfaces lesson"],
    "ict-paper-classes": [
        "Edexcel IGCSE ICT paper 1 written paper walkthrough",
        "4IT1 paper 2 practical exam lesson source files",
        "Edexcel IGCSE ICT exam questions worked answers class"],
    "wch-content-3": [
        "IAL chemistry organic synthesis mechanisms WCH14 lesson series",
        "Edexcel IAL chemistry transition metals WCH15 topic class",
        "IAL chemistry acid base equilibria pH WCH13 lesson"],
    "wch-analysis-3": [
        "IAL chemistry NMR chemical shifts WCH15 spectra class",
        "Edexcel IAL chemistry core practical titration WCH12 lesson",
        "IAL chemistry uncertainty errors WCH16 project lesson"],
    "maths-topic-classes": [
        "Edexcel IGCSE maths 4MA1 cumulative frequency bounds lesson",
        "IGCSE maths Edexcel vectors transformation Higher 4MA1 class",
        "Edexcel international GCSE maths algebraic fractions surds lesson"],
    "maths-paper-classes": [
        "Edexcel IGCSE maths 4MA1 Higher paper 1H walkthrough",
        "4MA1 Foundation paper 1F exam solutions lesson",
        "Edexcel IGCSE maths January 2024 paper 2H walkthrough class"],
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
    """All query strings from the six committed sweep caches (the all-new law)."""
    prior = set()
    for tag in ("p15", "p17", "p18", "p19", "p20", "p21"):
        path = os.path.join(RES, "Videos", "scripts", tag, "sweep.json")
        d = json.load(open(path))
        for k in d["queries"]:
            q = k.split("::", 1)[1].strip().lower()
            prior.add(q)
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
            (RES + "/Videos/scripts/p21/sweep.json", "p21-swept-uninventoried")):
        if os.path.exists(prior_path):
            prior = json.load(open(prior_path))
            for cid in prior.get("channels", {}):
                # swept-but-uninventoried channels carry a sentinel: flagged, not
                # hidden — a corrected-code cluster hitting one hard is re-proposable
                # WITH the disclosure (nothing silently dropped).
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
        p = subprocess.run(["yt-dlp", "--flat-playlist", "--no-warnings", "-i",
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
    # ALL-NEW law: every P22 query string must be new vs the six prior caches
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
    # reclassification pass: refresh knownAs on cached entries under the fixed dedupe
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
    # report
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
