#!/usr/bin/env python3
"""P27 identity sweep: oEmbed over every video entering a P27 draft
(Tier A kept rows — no Tier B of record this wave), author_url channel must
equal the channel of record. Checkpointed, resumable; thumbnail-liveness
fallback (P2D law). UC ids come from the committed inventories' channelId
fields (page-verified at filing)."""
import json, urllib.request, urllib.parse, concurrent.futures, os, html

WORK = '/home/z/my-project/work/p27'
RES = '/home/z/my-project/repos/syllabai-resources'
OUT = f'{WORK}/oembed-p27.json'
CKPT = f'{WORK}/oembed-p27.ckpt.json'

POOLS = json.load(open(f'{WORK}/p27_pools.json'))['pools']
POOLS = [p['slug'] for p in POOLS]

UC, EXPECTED, PROV = {}, {}, {}
for slug in POOLS:
    d = json.load(open(f'{RES}/Videos/inventory/channels/{slug}-uploads.json'))
    UC[slug] = d.get('channelId')
    EXPECTED[slug] = (d.get('channel') or slug)
    for v in d['videos']:
        PROV.setdefault(v['id'], slug)

J = json.load(open(f'{WORK}/judgment.json'))

targets = {}
for c, vs in J.items():
    for v in vs:
        if v['action'] == 'keep':
            targets.setdefault(v['id'], (v.get('reason', v['id']), PROV.get(v['id'])))
print('unique videos to verify:', len(targets), flush=True)

done = {}
if os.path.exists(CKPT):
    done = json.load(open(CKPT))
    print('resuming with', len(done), 'already done', flush=True)
todo = [k for k in targets if k not in done]

def oembed(vid):
    q = urllib.parse.quote(f"https://www.youtube.com/watch?v={vid}", safe="")
    u = f"https://www.youtube.com/oembed?url={q}&format=json"
    try:
        with urllib.request.urlopen(u, timeout=20) as r:
            d = json.loads(r.read())
        if d.get("title") and d.get("author_name"):
            return vid, {"ok": True, "method": "oembed", "title": d.get("title"),
                         "author": d.get("author_name"), "authorUrl": d.get("author_url")}
    except Exception as e:
        pass
    # thumbnail-liveness fallback (the P2D law; the P19/P22/P23/P24/P25/P26 null-payload precedent)
    tu = f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg"
    try:
        req = urllib.request.Request(tu, method="HEAD")
        with urllib.request.urlopen(req, timeout=20) as r:
            if r.status == 200:
                return vid, {"ok": True, "method": "thumb-fallback", "title": None,
                             "author": None, "authorUrl": None,
                             "note": "oEmbed null payload; thumbnail liveness 200"}
    except Exception:
        pass
    return vid, {"ok": False, "method": "dead", "title": None, "author": None, "authorUrl": None}

def author_matches(rec, slug):
    au = rec.get("authorUrl") or ""
    return (not rec.get("authorUrl")) or (UC.get(slug, "").replace("UC", "") and au.rstrip("/").endswith("/channel/" + UC.get(slug, ""))) or UC.get(slug, "") in au

with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
    for vid, rec in ex.map(oembed, todo):
        done[vid] = rec

json.dump(done, open(CKPT, "w"), indent=1)

bad = [k for k, v in done.items() if not v.get("ok")]
dead = [k for k, v in done.items() if v.get("method") == "dead"]
fb = [k for k, v in done.items() if v.get("method") == "thumb-fallback"]
mismatch = []
for vid, rec in done.items():
    if rec.get("method") == "oembed":
        slug = PROV.get(vid)
        au = rec.get("authorUrl") or ""
        if slug and UC.get(slug) and UC[slug] not in au:
            mismatch.append({"video": vid, "pool": slug, "expected": UC[slug], "authorUrl": au})
out = {
    "utc": __import__("datetime").datetime.now(__import__("datetime").timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "checked": len(done),
    "ok": len(done) - len(bad),
    "bad": len(bad),
    "dead": dead,
    "thumbFallback": [f"{k} ({PROV.get(k)})" for k in fb],
    "authorMismatch": mismatch,
}
json.dump(out, open(OUT, "w"), indent=1)
open(OUT, "a").write("\n")
print(json.dumps({k: v for k, v in out.items() if k != "thumbFallback"}, indent=1))
print("thumbFallback:", len(fb), out["thumbFallback"][:8])
