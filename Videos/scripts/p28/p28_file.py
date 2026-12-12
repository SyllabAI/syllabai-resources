#!/usr/bin/env python3
"""P28 filing: build inventories xN (the filed pools) + the overlap law + filing_stats.

The register gate files ALL 35 shortlisted pools (T1 x15 judgment-ready + T2 x20
thin/micro/sentinel-disclosed) + 0 enumeration drops of record — every pool
carries deficit-register density (the sweep was deficit-point-targeted; the
honest per-title sorting happens at the token gates + the P27 route tables at
judgment). Verdicts + disclosures: register_gate.json (committed).
"""
import json, os, glob, datetime

WORK = "/home/z/my-project/work/p28"
RES = os.environ.get('P28_RES', "/home/z/my-project/repos/syllabai-resources")
HERE = os.path.join(RES, "Videos", "scripts", "p27")
OUT = os.path.join(RES, "Videos", "inventory", "channels")
HUB = "/home/z/my-project/repos/syllabai-v2-fresh/apps/hub/content/video-map"
NOW = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
os.makedirs(HERE, exist_ok=True)

pools_all = json.load(open(os.path.join(WORK, "p28_pools.json")))["pools"]
resolve = {r["slug"]: r for r in json.load(open(os.path.join(WORK, "resolve.json"))) if r["status"] == "resolved"}


def parse_tsv(path):
    vids = []
    for l in open(path, encoding="utf-8"):
        parts = l.rstrip("\n").split("\t")
        if len(parts) >= 5:
            vid, dur, views, ts = parts[0], parts[1], parts[2], parts[3]
            title = "\t".join(parts[4:])
            vids.append({
                "id": vid,
                "title": title,
                "duration": int(dur) if dur.isdigit() else None,
                "viewCount": int(views) if views.isdigit() else None,
                "timestamp": None if ts in ("NA", "None", "") else ts,
            })
    return vids


pool_ids = {}
for p in pools_all:
    slug = p["slug"]
    rec = resolve.get(slug)
    if not rec:
        print(f"[skip] {slug}: unresolved"); continue
    tsv = os.path.join(WORK, f"{slug}_up.tsv")
    if not os.path.exists(tsv):
        print(f"[skip] {slug}: no enum"); continue
    vids = parse_tsv(tsv)
    uc = rec["uc"]
    inv = {
        "channel": rec["title"],
        "channelId": uc,
        "channelUrl": f"https://www.youtube.com/channel/{uc}/videos",
        "playlistTitle": f"{rec['title']} uploads (uploads playlist)",
        "count": len(vids),
        "enumeratedUtc": NOW,
        "provenance": p.get("provenance", "new"),
        "videos": vids,
    }
    json.dump(inv, open(os.path.join(OUT, f"{slug}-uploads.json"), "w"), ensure_ascii=False, indent=1)
    pool_ids[slug] = {v["id"] for v in vids}
    print(f"[inv] {slug}: {len(vids)} uploads")

# overlap law
hub_union = set()
for fp in glob.glob(HUB + "/*.json"):
    if fp.endswith("registry.json"):
        continue
    hub_union |= {v["id"] for v in json.load(open(fp)).get("videos", [])}
prior_union = set()
for fp in glob.glob(OUT + "/*-uploads.json"):
    d = json.load(open(fp))
    prior_union |= {v["id"] for v in d.get("videos", [])}
# exclude the files this script just wrote (they are IN the inventory dir now)
for slug in pool_ids:
    fp = os.path.join(OUT, f"{slug}-uploads.json")
    d = json.load(open(fp))
    prior_union -= {v["id"] for v in d.get("videos", [])}
allp = set().union(*pool_ids.values()) if pool_ids else set()
dup_intra = sum(len(s) for s in pool_ids.values()) - len(allp)
ov_hub = allp & hub_union
ov_prior = allp & prior_union
print(f"\npools: {len(pool_ids)}; uploads total {sum(len(s) for s in pool_ids.values())}; distinct {len(allp)} (intra-P28 shared ids: {dup_intra})")
print(f"hub shipped union (96 courses, main incl. P27): {len(hub_union)}; overlap: {len(ov_hub)} {'PASS' if not ov_hub else str(len(ov_hub))}")
print(f"prior lane inventories union (incl. P14..P27): {len(prior_union)}; overlap: {len(ov_prior)} {'PASS' if not ov_prior else str(len(ov_prior))}")
for s in sorted(pool_ids):
    oh, op = len(pool_ids[s] & hub_union), len(pool_ids[s] & prior_union)
    if oh or op:
        print(f"  !! {s}: hub {oh} / prior {op}")
        d = json.load(open(os.path.join(OUT, f"{s}-uploads.json")))
        ids = {v["id"] for v in d["videos"]}
        if op:
            sample = list(ids & prior_union)[:3]
            for vid in sample:
                for fp in glob.glob(OUT + "/*-uploads.json"):
                    dd = json.load(open(fp))
                    if os.path.basename(fp).replace("-uploads.json", "") == s:
                        continue
                    if any(v["id"] == vid for v in dd["videos"]):
                        print(f"     {vid} also in {os.path.basename(fp)}  '{next(v['title'] for v in dd['videos'] if v['id']==vid)[:80]}'")
json.dump({"poolIds": {k: len(v) for k, v in pool_ids.items()},
           "distinct": len(allp), "hubUnion": len(hub_union), "ovHub": sorted(ov_hub),
           "priorUnion": len(prior_union), "ovPrior": sorted(ov_prior), "intraShared": dup_intra,
           "enumeratedUtc": NOW},
          open(os.path.join(HERE, "filing_stats.json"), "w"), indent=1)
open(os.path.join(HERE, "filing_stats.json"), "a").write("\n")
import shutil; shutil.copy(os.path.join(HERE, "filing_stats.json"), "/home/z/my-project/work/p28/filing_stats.json")
print("wrote filing_stats.json")
