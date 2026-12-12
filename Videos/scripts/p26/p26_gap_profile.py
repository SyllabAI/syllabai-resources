#!/usr/bin/env python3
"""P26 gap profile: fresh residual over the 96-course video-map corpus at hub main
e6a3b3dc (T-VIDEOMAP-P25/run-001 #1206 merged; the P25 exit numbers of record:
residual 1,910 of 10,814). The profile is a re-derivation from the shipped files —
it must match the P25 exit numbers (any drift = a hub-side change outside the
video-map lanes and gets disclosed, not papered over).

Owner order this session: "Proceed" (2026-12-12) — the P26 residual wave, the
SECOND PASS on the two deficits the P25 deficit-point angle just unlocked:
igcse-geography-19 (4GE1, 171 left — the remaining deficit is the
case-study/fieldwork-envelope register) and ial-chemistry-17 (WCH, 112 left —
the remaining deficit is the A2 unit-5/6 registers, the 17.x/20.x faces). The
honest-ladder tier (4IT1 87 / 4MA1-F 86 / 4MA1-H 83) stays out: its remainders
are re-adjudicable only with a terminology/section map of record. Also dumps
the per-course unmapped spec lists that target the sweep angles.
"""
import json, glob, os

TREE = '/home/z/my-project/repos/syllabai-v2-fresh/apps/hub/content/video-map'
SPINES = '/home/z/my-project/repos/syllabai-v2-fresh/apps/hub/spines'
OUT = '/home/z/my-project/work/p26/gap_profile_p26.json'
os.makedirs(os.path.dirname(OUT), exist_ok=True)

SCOPE = ["igcse-geography-19", "ial-chemistry-17"]

rows = []
for p in sorted(glob.glob(TREE + '/*.json')):
    if p.endswith('registry.json'):
        continue
    d = json.load(open(p))
    cov = d.get('coverage') or {}
    tot = cov.get('specPointsTotal') or 0
    mapped = cov.get('specPointsMapped') or 0
    unmapped = cov.get('specPointsUnmapped') or (tot - mapped if tot else None)
    appr = (d.get('review') or {}).get('rowsApproved') or 0
    rows.append({
        'course': d.get('course'), 'qual': d.get('qual'), 'total': tot,
        'mapped': mapped, 'unmapped': unmapped, 'rows': appr,
        'pct': round(100 * mapped / tot) if tot else None,
    })

rows.sort(key=lambda r: -(r['unmapped'] or 0))
summary = {
    'utc': '2026-12-12', 'lane': 'p26-gap-profile', 'baseHub': 'e6a3b3dc',
    'courses': len(rows),
    'specPointsTotal': sum(r['total'] or 0 for r in rows),
    'specPointsMapped': sum(r['mapped'] or 0 for r in rows),
    'specPointsUnmapped': sum(r['unmapped'] or 0 for r in rows if r['unmapped']),
    'rows': rows,
}
json.dump(summary, open(OUT, 'w'), indent=1)
open(OUT, 'a').write('\n')

print(f"courses: {summary['courses']}; spec points {summary['specPointsTotal']}, "
      f"mapped {summary['specPointsMapped']}, unmapped {summary['specPointsUnmapped']}")
res = [r for r in rows if (r['unmapped'] or 0) > 0]
print(f"\n== residual ranked by unmapped (top 12 of {len(res)}):")
for r in res[:12]:
    print(f"   {r['course']:52s} {r['mapped']:>5}/{r['total']:<5} ({r['unmapped']} left, {r['pct']}%) rows {r['rows']}")
print("\n== owner-named P26 scope courses (the second pass):")
for c in SCOPE:
    r = next(x for x in rows if x['course'] == c)
    print(f"   {r['course']:52s} {r['mapped']}/{r['total']} ({r['unmapped']} left, {r['pct']}%) rows {r['rows']}")

# --------------------------------------------------------------- unmapped lists
for course in SCOPE:
    spine = json.load(open(f'{SPINES}/{course}.json'))
    pts = {n['code']: (n.get('title') or '') for n in spine['curriculum']['nodes']
           if n.get('family') == 'SPEC_POINT'}
    node_by_code = {n.get('code'): n for n in spine['curriculum']['nodes']}
    d = json.load(open(f'{TREE}/{course}.json'))
    bound = set()
    for m in d.get('mappings') or []:
        bound |= set(m.get('specs') or [])
    unmapped = [c for c in pts if c not in bound]
    out = {'course': course, 'unmappedCount': len(unmapped), 'points': []}
    for c in sorted(unmapped):
        n = node_by_code.get(c, {})
        anc = []
        for n2 in spine['curriculum']['nodes']:
            if n2.get('family') in ('TOPIC', 'SUBTOPIC'):
                kids = [k.get('code') for k in (n2.get('children') or [])]
                if c in kids:
                    anc.append(n2.get('title'))
        out['points'].append({'code': c, 'title': pts[c], 'parents': anc[:2]})
    path = f'/home/z/my-project/work/p26/unmapped_{course}.json'
    json.dump(out, open(path, 'w'), indent=1, ensure_ascii=False)
    print(f"wrote {path} ({len(unmapped)} points)")
