#!/usr/bin/env python3
"""P23 discovery sweep: targeted YouTube search over the POST-P22 corpus residual,
scoped by the owner's "Proceed" on the P23 proposal — the english/humanities
registers — cie-igcse-english-literature-21 (lit-21, 96 left: the P16 opening bound
the Songs of Ourselves Vol 1 P4 + Vol 2 P3 lists, the Ted Hughes 15 and the P16-era
dramas; the residual of record is the Vol 2 Part 4 list (14 poems x2 year variants),
the prose set texts (Purple Hibiscus / Great Expectations / Rebecca / Washington
Square / The Namesake / Picnic at Hanging Rock / Life of Pi / War of the Worlds /
Things Fall Apart / Fire on the Mountain / To Kill a Mockingbird + the Stories of
Ourselves Vol 2 lists) and the 2023-2025 drama lists (Crumbs from the Table of Joy,
Death and the King's Horseman, A Taste of Honey, Antony and Cleopatra)),
cie-as-english-general-paper-21 (GP-21/8021, 70 of 73 left — only the P12 session
anchors ever landed; the GP topic register: history/wars/politics, econ/globalisation,
science/tech, society/education), cie-as-environmental-management-20 (EM-20/8291,
64 left — the 0680 IGCSE face got the P15 pools (Dr. Maria Emam, Everything E.M.);
the AS face's honest register is the AICE-EM class register: biomes/productivity,
food/water security, acid deposition, climate change).

Angle classes of record for this sweep: lit-21 SET-TEXT queries at the
work level (the Vol 2 Part 4 poems by name, the prose novels by name, the
2023-2025 dramas by name — the P16 Class W register, swept never since the
P15 Claire's Notes find), GP-21 TOPIC/ESSAY-SKILL queries (the 8021 register —
never content-swept, only the P12 session anchors), and EM-20 AICE-class
queries (the 8291 AS face — the 0680 face was swept P15/P18/P20; the AS
register by unit topic name).

All query strings are NEW relative to the SEVEN committed caches (P15..P22) —
machine-checked in-script (the all-new law) — so the deduped channels are
sentinel resurfacing or new finds, not re-harvest. Dedupe vs (a) all inventoried
channels (inventory/channels/*-uploads.json — now includes the P22 pools x21),
(b) the P15 sweep's 231 harvested channels, (c) P17's 292, (d) P18's 299,
(e) P19's 389, (f) P20's 476, (g) P21's 110, (h) P22's 96 — swept-but-
uninventoried channels carry a sentinel: flagged, not hidden (re-proposable WITH
disclosure). Cache-resumable: results append to work/p23/sweep.json.

Usage: python3 p23_sweep.py [cluster ...]
"""
import json, os, subprocess, sys, glob

WORK = "/home/z/my-project/work/p23"
RES = "/home/z/my-project/worktrees/p23-gap-profile"
os.makedirs(WORK, exist_ok=True)

# gap clusters -> queries (owner scope: the english/humanities registers; every
# string is NEW vs the seven committed sweep caches)
QUERIES = {
    "lit21-poetry-v2p4": [
        "Songs of Ourselves Volume 2 Part 4 poem analysis CIE IGCSE Literature",
        "Charlotte Mew Rooms poem analysis IGCSE Literature class",
        "Derek Walcott Nearing Forty poem analysis CIE class",
    ],
    "lit21-poetry-classics": [
        "Sir Thomas Wyatt I Find No Peace poem analysis lesson",
        "Percy Bysshe Shelley Stanzas Written in Dejection analysis class",
        "Henry Wotton The Character of a Happy Life analysis lesson",
    ],
    "lit21-prose": [
        "Purple Hibiscus Chimamanda Adichie IGCSE Literature prose analysis",
        "Rebecca Daphne du Maurier IGCSE Literature set text analysis class",
        "Things Fall Apart Chinua Achebe IGCSE Literature prose lesson",
    ],
    "lit21-drama": [
        "Death and the King's Horseman Wole Soyinka drama analysis class",
        "Crumbs from the Table of Joy Lynn Nottage IGCSE Literature analysis",
        "A Taste of Honey Shelagh Delaney IGCSE Literature drama lesson",
    ],
    "gp21-classes": [
        "Cambridge AICE General Paper 8021 essay skills lesson",
        "AS Level English General Paper 8021 topic lesson class",
        "AICE General Paper paper 2 evaluation 8021 walkthrough class",
    ],
    "em20-classes": [
        "AICE Environmental Management AS 8291 unit lesson class",
        "Cambridge AS Environmental Management 8291 revision class",
        "AICE Environmental Management biomes ecosystems productivity lesson",
        "AICE Environmental Management acid deposition climate change class",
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
    """All query strings from the seven committed sweep caches (the all-new law)."""
    prior = set()
    for tag in ("p15", "p17", "p18", "p19", "p20", "p21", "p22"):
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
            (RES + "/Videos/scripts/p21/sweep.json", "p21-swept-uninventoried"),
            (RES + "/Videos/scripts/p22/sweep.json", "p22-swept-uninventoried")):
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
    # ALL-NEW law: every P23 query string must be new vs the seven prior caches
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
