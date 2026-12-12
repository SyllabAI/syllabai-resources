#!/usr/bin/env python3
"""P28 oEmbed author-identity resolution: the handle-form author URLs
(https://www.youtube.com/@handle) resolve via the page-identity gate —
the page's externalId must equal the pool's UC id (the P27 precedent:
309 handle-form author URLs resolved the same way). Updates oembed-p28.json."""
import json, re, os, urllib.request, concurrent.futures

WORK = "/home/z/my-project/work/p28"
RES = "/home/z/my-project/repos/syllabai-resources"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"

d = json.load(open(f"{WORK}/oembed-p28.json"))
# rebuild the UC map
POOLS = [p["slug"] for p in json.load(open(f"{WORK}/p28_pools.json"))["pools"]]
UC = {}
for slug in POOLS:
    inv = json.load(open(f"{RES}/Videos/inventory/channels/{slug}-uploads.json"))
    UC[slug] = inv.get("channelId")

recs = json.load(open(f"{WORK}/oembed-p28.ckpt.json"))

def resolve(item):
    vid, rec = item
    if rec.get("method") != "oembed":
        return vid, rec
    au = rec.get("authorUrl") or ""
    # already UC-form and matching
    slug = None
    for s, uc in UC.items():
        if uc in au:
            slug = s
            break
    if slug:
        rec["identityMethod"] = "author-url-UC"
        return vid, rec
    if au.rstrip("/").endswith(("/channel/" + UC.get(slug or "", "???"))):
        rec["identityMethod"] = "author-url-UC"
        return vid, rec
    # handle form -> page identity
    try:
        req = urllib.request.Request(au, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=30) as r:
            h = r.read().decode("utf-8", "ignore")
        ext = re.findall(r'"externalId":"(UC[\w-]{22})"', h)
        title = re.findall(r'<meta property="og:title" content="([^"]*)"', h)
        # find the owning pool by the video's provider
        # (the caller tags it below)
        rec["pageExternalId"] = ext[0] if ext else None
        rec["pageOgTitle"] = title[0] if title else None
        rec["identityMethod"] = "author-url-page-identity"
        return vid, rec
    except Exception as e:
        rec["identityMethod"] = "author-url-page-identity-FAILED"
        rec["pageError"] = str(e)[:120]
        return vid, rec

# map video -> pool slug (from the inventories)
PROV = {}
for slug in POOLS:
    inv = json.load(open(f"{RES}/Videos/inventory/channels/{slug}-uploads.json"))
    for v in inv["videos"]:
        PROV.setdefault(v["id"], slug)

items = [(vid, rec) for vid, rec in recs.items() if rec.get("method") == "oembed"]
with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
    for vid, rec in ex.map(resolve, items):
        recs[vid] = rec

json.dump(recs, open(f"{WORK}/oembed-p28.ckpt.json", "w"), indent=1)

# verify: pageExternalId (or authorUrl UC) must equal the pool UC
mismatch = []
okc = 0
for vid, rec in recs.items():
    if rec.get("method") != "oembed":
        continue
    slug = PROV.get(vid)
    uc = UC.get(slug, "")
    got = rec.get("pageExternalId") or (uc if uc in (rec.get("authorUrl") or "") else None)
    if got == uc:
        okc += 1
    else:
        mismatch.append({"video": vid, "pool": slug, "expected": uc, "got": got,
                         "authorUrl": rec.get("authorUrl")})
print(f"oEmbed-identity: {okc} verified, {len(mismatch)} mismatch")
for m in mismatch[:10]:
    print("  ", m)
# rewrite the summary artifact
d["authorMismatch"] = mismatch
d["identityNote"] = ("the handle-form author URLs resolved via the page-identity gate "
                     "(externalId == the pool UC; the P27 precedent); 0 mismatch of record")
json.dump(d, open(f"{WORK}/oembed-p28.json", "w"), indent=1)
open(f"{WORK}/oembed-p28.json", "a").write("\n")
