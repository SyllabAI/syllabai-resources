#!/usr/bin/env python3
"""P24 gap profile: fresh residual over the 96-course video-map corpus at hub main
b45a1f06 (P23 emit #1195 merged, tests 16/16).

Owner order this session: "Proceed with (a)" — the P24 residual wave on the next
tier: ial-biology-18 (WBI, 103 left), igcse-maths-a-18-higher (4MA1-H, 99 left),
igcse-ict-17 (4IT1, 93 left). Also dumps the per-course unmapped spec lists that
target the sweep angles.
"""
import json, glob, os

TREE = '/home/z/my-project/repos/syllabai-v2-fresh/apps/hub/content/video-map'
SPINES = '/home/z/my-project/repos/syllabai-v2-fresh/apps/hub/spines'
OUT = '/home/z/my-project/work/p24/gap_profile_p24.json'
os.makedirs(os.path.dirname(OUT), exist_ok=True)

SCOPE = ["ial-biology-18", "igcse-maths-a-18-higher", "igcse-ict-17"]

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
    'utc': '2026-12-02', 'lane': 'p24-gap-profile', 'baseHub': 'b45a1f06',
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
print("\n== owner-named P24 scope courses:")
for c in SCOPE:
    r = next(x for x in rows if x['course'] == c)
    print(f"   {r['course']:52s} {r['mapped']}/{r['total']} ({r['unmapped']} left, {r['pct']}%) rows {r['rows']}")

# --------------------------------------------------------------- unmapped lists
for course in SCOPE:
    spine = json.load(open(f'{SPINES}/{course}.json'))
    pts = {n['code']: (n.get('title') or '') for n in spine['curriculum']['nodes']
           if n.get('family') == 'SPEC_POINT'}
    # parents for context (TOPIC/SUBTOPIC titles)
    node_by_code = {n.get('code'): n for n in spine['curriculum']['nodes']}
    d = json.load(open(f'{TREE}/{course}.json'))
    bound = set()
    for m in d.get('mappings') or []:
        bound |= set(m.get('specs') or [])
    unmapped = [c for c in pts if c not in bound]
    out = {'course': course, 'unmappedCount': len(unmapped), 'points': []}
    for c in sorted(unmapped):
        n = node_by_code.get(c, {})
        # find enclosing topic/subtopic
        anc = []
        for n2 in spine['curriculum']['nodes']:
            if n2.get('family') in ('TOPIC', 'SUBTOPIC'):
                kids = [k.get('code') for k in (n2.get('children') or [])]
                if c in kids:
                    anc.append(n2.get('title'))
        out['points'].append({'code': c, 'title': pts[c], 'parents': anc[:2]})
    path = f'/home/z/my-project/work/p24/unmapped_{course}.json'
    json.dump(out, open(path, 'w'), indent=1, ensure_ascii=False)
    print(f"wrote {path} ({len(unmapped)} points)")
