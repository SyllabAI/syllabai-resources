#!/usr/bin/env python3
"""P22 gap profile: fresh residual over the 96-course video-map corpus at hub main.

Post-P21 state — the coverage blocks in the shipped files reflect the P21 emit
(1,048 rowsApproved direct + the P4-inherit cascade), so this is the CURRENT gap
map. Owner order this session: "P22 on the chemistry/ICT/maths registers" — the
profile scopes the wave to the named registers: ial-chemistry-17 (WCH, 141 left —
the content binds stay thin after the P21 topicwise-question classes),
igcse-ict-17 (4IT1, 106 left — NO pool ever filed, the ICT register has never
been swept), igcse-maths-a-18-higher (4MA1-H, 100 left) and igcse-maths-a-18-
foundation (4MA1-F, 95 left) — the linear faces of the 4MA1 register whose
modular-24 unit courses (4XMAF/4XMAH) ride the same register.
"""
import json, glob, os

TREE = '/home/z/my-project/worktrees/hub-main-p22/apps/hub/content/video-map'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gap_profile_p22.json')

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
    'utc': '2026-11-30',
    'lane': 'p22-gap-profile',
    'baseHub': '943117e2',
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
print(f"\n== residual ranked by unmapped (top 30 of {len(res)}):")
for r in res[:30]:
    print(f"   {r['course']:52s} {r['mapped']:>5}/{r['total']:<5} ({r['unmapped']} left, {r['pct']}%) rows {r['rows']}")
print("\n== owner-named P22 scope courses:")
for c in ("ial-chemistry-17", "igcse-ict-17", "igcse-maths-a-18-higher",
          "igcse-maths-a-18-foundation"):
    r = next(x for x in rows if x['course'] == c)
    print(f"   {r['course']:52s} {r['mapped']}/{r['total']} ({r['unmapped']} left, {r['pct']}%) rows {r['rows']}")
