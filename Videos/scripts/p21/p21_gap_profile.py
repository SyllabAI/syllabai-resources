#!/usr/bin/env python3
"""P21 gap profile: fresh residual over the 96-course video-map corpus at hub main.

Post-P20 state — the coverage blocks in the shipped files reflect the P20 emit
(+1,870 rowsApproved direct + the P4-inherit cascade), so this is the CURRENT gap
map, not the stale P20-filing numbers (2,660 unmapped) quoted in the P20 receipt.
Owner order this session: "proceed with the next residual wave (P21) targeting the
geography-19 and IAL-science gap" — the profile scopes the sweep to the four
courses the owner named: igcse-geography-19 (4GE1), ial-chemistry-17 (WCH),
ial-biology-18 (WBI), ial-physics-19 (WPH).
"""
import json, glob, os

TREE = '/tmp/hub-main-p21/apps/hub/content/video-map'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gap_profile_p21.json')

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
    'utc': '2026-11-28',
    'lane': 'p21-gap-profile',
    'baseHub': 'fa11969f',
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
print(f"\n== residual ranked by unmapped (top 40 of {len(res)}):")
for r in res[:40]:
    print(f"   {r['course']:50s} {str(r['qual'])[:30]:30s} {r['mapped']}/{r['total']} ({r['unmapped']} left, {r['pct']}%) rows {r['rows']}")
print("\n== owner-named P21 scope courses:")
for c in ("igcse-geography-19", "ial-chemistry-17", "ial-biology-18", "ial-physics-19"):
    r = next(r for r in rows if r['course'] == c)
    print(f"   {r['course']:50s} {r['mapped']}/{r['total']} ({r['unmapped']} left, {r['pct']}%) rows {r['rows']}")
