#!/usr/bin/env python3
"""P24 identity sweep: oEmbed over every video entering a P24 draft
(Tier A kept rows — no Tier B of record this wave), author_url channel must
equal the channel of record. Checkpointed, resumable; thumbnail-liveness
fallback (P2D law). UC ids come from the committed inventories' channelId
fields (page-verified at filing)."""
import json, urllib.request, urllib.parse, concurrent.futures, os, html

WORK = '/home/z/my-project/work/p26'
RES = '/home/z/my-project/repos/syllabai-resources'
OUT = f'{WORK}/oembed-p26.json'
CKPT = f'{WORK}/oembed-p26.ckpt.json'

POOLS = [
    "nda-geography",
    "tca-geography",
    "wellington-geography",
    "mr-carter-human-geo",
    "mrcoolegeography",
    "robnwcc",
    "ysgol-aberconwy",
    "harris-chobham-geography",
    "dhs-geography",
    "aqa-geography-podcast",
    "ryedale-geography",
    "geogkilv",
    "thapelo-geography",
    "gazdonian-productions",
    "burmeister-lab",
    "anargha-dhorde",
    "atomi-geography",
    "streetly-geography",
    "mr-sheehan-geography",
    "sprocket-study",
    "us-census-bureau",
    "geography-case-studies",
    "tutor2u-geography",
    "keducate",
    "mr-b-geography",
    "geographer-online",
    "wgsg-geography",
    "mr-gedge-geography",
    "the-student-shed",
    "rugby-school-chemistry",
    "david-read-chemistry",
    "flinn-scientific",
    "nigel-baldwin-chemistry",
    "a-plus-squad",
    "l-tull",
    "preuni-chemistry",
]

UC, EXPECTED, PROV = {}, {}, {}
for slug in POOLS:
    d = json.load(open(f'{RES}/Videos/inventory/channels/{slug}-uploads.json'))
    UC[slug] = d.get('channelId')
    EXPECTED[slug] = (d.get('channel') or slug)
    for v in d['videos']:
        PROV.setdefault(v['id'], slug)

# the re-adjudication pool of record (chemworks — the P25 committed inventory)
d = json.load(open(f'{RES}/Videos/inventory/channels/chemworks-uploads.json'))
UC['chemworks'] = d.get('channelId')
EXPECTED['chemworks'] = (d.get('channel') or 'chemworks')
for v in d['videos']:
    PROV.setdefault(v['id'], 'chemworks')

J = json.load(open(f'{WORK}/judgment.json'))

targets = {}
for c, vs in J.items():
    for v in vs:
        if v['action'] == 'keep':
            prov_raw = v.get('provider') or PROV.get(v['id'])
        prov_raw = (prov_raw or '').replace(' (P25 pool of record)', '')
        targets.setdefault(v['id'], (v.get('reason', v['id']), prov_raw if prov_raw in EXPECTED else PROV.get(v['id'])))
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
        err = "oembed 200-null-payload"
    except Exception as e:
        err = f"oembed {type(e).__name__}"
    tu = f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg"
    try:
        with urllib.request.urlopen(tu, timeout=20) as r:
            ok = r.status == 200 and r.headers.get('content-type', '').startswith('image')
        return vid, {"ok": ok, "method": "thumb-fallback",
                     "err": err + ("" if ok else " + thumb dead")}
    except Exception as e2:
        return vid, {"ok": False, "method": "thumb-fallback",
                     "err": f"{err}; thumb {type(e2).__name__}"}

batch = 400
todo_now = todo[:]
for i in range(0, len(todo_now), batch):
    chunk = todo_now[i:i + batch]
    with concurrent.futures.ThreadPoolExecutor(8) as ex:
        for vid, res in ex.map(oembed, chunk):
            done[vid] = res
    json.dump(done, open(CKPT, 'w'))
    print(f'  {min(i + batch, len(todo_now))}/{len(todo_now)}', flush=True)

json.dump(done, open(CKPT, 'w'))
out = {}
for vid, res in done.items():
    if vid not in targets:
        continue
    t, prov = targets[vid]
    out[vid] = {'title': t, 'provider': prov, **res}
json.dump(out, open(OUT, 'w'), ensure_ascii=False, indent=1)

bad = []
fallbacks = []
def _nm(s):
    return html.unescape(s or '').strip().lower().rstrip('.').replace('\u2019', "'")
for vid, res in out.items():
    t, prov = targets[vid]
    exp = EXPECTED[prov]
    uc = UC[prov]
    if not res['ok']:
        bad.append((vid, prov, 'DEAD ' + res.get('err', '')[:60]))
    elif res['method'] == 'thumb-fallback':
        fallbacks.append((vid, prov))
    elif res['method'] == 'oembed':
        au = (res.get('authorUrl') or '')
        auc = (au.split('/channel/')[1].split('/')[0] if '/channel/' in au else None)
        if auc is not None and uc is not None:
            if auc != uc:
                bad.append((vid, prov, f"CHANNEL {auc} != {uc} (author {res.get('author')!r})"))
        elif _nm(res.get('author')) != _nm(exp):
            bad.append((vid, prov, f"AUTHOR {res.get('author')!r} != {exp!r}"))
n_ok = sum(1 for v in out.values() if v.get('ok'))
print(f'verified: {len(out)} | ok: {n_ok} | thumb-fallbacks: {len(fallbacks)} | bad: {len(bad)}')
for b in bad[:20]:
    print('  BAD', b)
for f in fallbacks[:20]:
    print('  FALLBACK', f)
