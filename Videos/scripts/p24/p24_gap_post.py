#!/usr/bin/env python3
"""Post-P24 gap profile: re-derived residual over the 96-course video-map corpus
at the hub emit tree (P24 emit #1197, tests 16/16).

Mirrors the P21/P22/P23-post convention. Reads the shipped coverage blocks and
re-derives the owner-named deficit movements for the P24 next-tier scope plus
the 4MA1-H inheritance-cascade children, plus the corpus distinct-video recount.
"""
import json, glob, os

TREE = '/home/z/my-project/repos/syllabai-v2-fresh/apps/hub/content/video-map'
OUT = '/home/z/my-project/work/p24/gap_profile_p24_post.json'
PRE = '/home/z/my-project/work/p23/gap_profile_p23_post.json'

pre = {r['course']: r for r in json.load(open(PRE))['rows']}

rows = []
vids = set()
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
        'course': d.get('course'),
        'qual': d.get('qual'),
        'total': tot,
        'mapped': mapped,
        'unmapped': unmapped,
        'rows': appr,
        'pct': round(100 * mapped / tot) if tot else None,
    })
    for m in (d.get('mappings') or []):
        v = m.get('video')
        for item in (v if isinstance(v, list) else [v]):
            if item:
                vids.add(str(item))

rows.sort(key=lambda r: -(r['unmapped'] or 0))
summary = {
    'utc': '2026-12-02',
    'lane': 'p24-gap-profile-post',
    'baseHub': 't-videomap-p24/run-001 (P24 emit #1197)',
    'courses': len(rows),
    'specPointsTotal': sum(r['total'] or 0 for r in rows),
    'specPointsMapped': sum(r['mapped'] or 0 for r in rows),
    'specPointsUnmapped': sum(r['unmapped'] or 0 for r in rows if r['unmapped']),
    'distinctVideosRecount': len(vids),
    'rows': rows,
}
json.dump(summary, open(OUT, 'w'), indent=1)
open(OUT, 'a').write('\n')

print(f"courses: {summary['courses']}; spec points {summary['specPointsTotal']}, "
      f"mapped {summary['specPointsMapped']}, unmapped {summary['specPointsUnmapped']}; "
      f"distinct videos recounted (row-key expansion): {summary['distinctVideosRecount']}")
res = [r for r in rows if (r['unmapped'] or 0) > 0]
print(f"\n== residual ranked by unmapped (top 12 of {len(res)}):")
for r in res[:12]:
    print(f"   {r['course']:52s} {r['mapped']:>5}/{r['total']:<5} ({r['unmapped']} left, {r['pct']}%) rows {r['rows']}")
print("\n== P24 owner-named scope movements (pre = P23-post profile):")
for c in ("ial-biology-18", "igcse-maths-a-18-higher", "igcse-ict-17",
          "igcse-maths-a-18-foundation", "igcse-maths-a-modular-24-foundation-unit-1",
          "igcse-maths-a-modular-24-foundation-unit-2", "igcse-maths-a-modular-24-higher-unit-1",
          "igcse-maths-a-modular-24-higher-unit-2"):
    if c in pre:
        p = pre[c]
        n = next(x for x in rows if x['course'] == c)
        print(f"   {c:52s} unmapped {p['unmapped']}->{n['unmapped']} ({p['unmapped']-n['unmapped']:+d}) | "
              f"mapped {p['mapped']}->{n['mapped']} | {n['pct']}% | rows {p['rows']}->{n['rows']}")
print("\n== delta accounting (every course whose unmapped moved):")
tot = 0
for c in sorted(pre):
    n = next(x for x in rows if x['course'] == c)
    d = pre[c]['unmapped'] - n['unmapped']
    if d:
        print(f"   {c:52s} {pre[c]['unmapped']}->{n['unmapped']} ({-d:+d})")
        tot += d
print(f"   sum delta: {-tot}")
