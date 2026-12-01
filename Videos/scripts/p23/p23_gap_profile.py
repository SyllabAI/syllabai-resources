#!/usr/bin/env python3
"""P23 gap profile: fresh residual over the 96-course video-map corpus at hub main
b2dd9a18 (P22 emit #1194 merged, tests 16/16).

Owner order this session: "Proceed" on the P23 proposal — the english/humanities
registers: cie-igcse-english-literature-21 (lit-21, 96 left — the P16 opening bound
the Vol 1 P4 / Vol 2 P3 lists, the Hughes 15 and the P16 dramas; the residual is the
Vol 2 Part 4 list, the prose set texts and the 2023-2025 drama lists),
cie-as-english-general-paper-21 (GP-21/8021, 70 of 73 left — only the P12 session
anchors ever landed), cie-as-environmental-management-20 (EM-20/8291, 64 left — the
0680 IGCSE face got the P15 pools; the AS face stays thin).
"""
import json, glob, os

TREE = '/home/z/my-project/worktrees/hub-main-p23/apps/hub/content/video-map'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gap_profile_p23.json')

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
        'course': d.get('course'),
        'qual': d.get('qual'),
        'total': tot,
        'mapped': mapped,
        'unmapped': unmapped,
        'rows': appr,
        'pct': round(100 * mapped / tot) if tot else None,
    })

rows.sort(key=lambda r: -(r['unmapped'] or 0))
summary = {
    'utc': '2026-12-02',
    'lane': 'p23-gap-profile',
    'baseHub': 'b2dd9a18',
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
print("\n== owner-named P23 scope courses:")
for c in ("cie-igcse-english-literature-21", "cie-as-english-general-paper-21",
          "cie-as-environmental-management-20"):
    r = next(x for x in rows if x['course'] == c)
    print(f"   {r['course']:52s} {r['mapped']}/{r['total']} ({r['unmapped']} left, {r['pct']}%) rows {r['rows']}")
