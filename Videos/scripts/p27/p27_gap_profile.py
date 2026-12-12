#!/usr/bin/env python3
"""P27 gap profile: fresh residual over the 96-course video-map corpus at hub main
191d634d (T-VIDEOMAP-P26/run-001 #1209 merged; the P26 exit numbers of record:
residual 1,890 of 10,814). The profile is a re-derivation from the shipped files —
it must match the P26 exit numbers (any drift = a hub-side change outside the
video-map lanes and gets disclosed, not papered over).

Owner order this session: "Proceed" (2026-12-12, the next lane after the P26
closeout) — the P27 residual wave, the HONEST-LADDER TIER of record (the P26
closeout's named next-lane candidates):
  igcse-maths-a-18-foundation (4MA1-F, 86 left — NEVER directly swept; only the
      P24 4MA1-H inherit cascade touched it),
  igcse-maths-a-18-higher (4MA1-H, 83 left — the P24 lesson: paper-question
      registers are ANCHORS, not spec binds; the honest-ladder remainder,
      re-adjudicable only with a terminology/section map of record),
  igcse-ict-17 (4IT1, 87 left — the P24 chapter register carried 2 binds
      honestly; the remainder rides the explainer register no sweep has hunted).
256 of the 1,890 residual points (13.5%). The unlock of record this lane: the
P27 TERMINOLOGY/SECTION MAPS (the US->UK terminology equivalence + the
transformation-type route table — exactly the artifact class the P24/P26
closeouts named as the re-adjudication precondition).

Also dumps the per-course unmapped spec lists that target the sweep angles
(work/p27/unmapped_<course>.json).
"""
import json, glob, os

TREE = '/home/z/my-project/repos/syllabai-v2-fresh/apps/hub/content/video-map'
SPINES = '/home/z/my-project/repos/syllabai-v2-fresh/apps/hub/spines'
OUT = '/home/z/my-project/work/p27/gap_profile_p27.json'
os.makedirs(os.path.dirname(OUT), exist_ok=True)

SCOPE = ["igcse-maths-a-18-foundation", "igcse-maths-a-18-higher", "igcse-ict-17"]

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
    'utc': '2026-12-12', 'lane': 'p27-gap-profile', 'baseHub': '191d634d',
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
print(f"\n== residual ranked by unmapped (top 10 of {len(res)}):")
for r in res[:10]:
    print(f"   {r['course']:52s} {r['mapped']:>5}/{r['total']:<5} ({r['unmapped']} left, {r['pct']}%) rows {r['rows']}")
print("\n== owner-named P27 scope courses (the honest-ladder tier):")
for r in rows:
    if r['course'] in SCOPE:
        print(f"   {r['course']:52s} {r['mapped']:>5}/{r['total']:<5} ({r['unmapped']} left, {r['pct']}%) rows {r['rows']}")

# ---- per-course unmapped dumps for the sweep angles
for course in SCOPE:
    spine = json.load(open(f'{SPINES}/{course}.json'))
    vm = json.load(open(f'{TREE}/{course}.json'))
    nodes = {n['code']: n for n in spine['curriculum']['nodes'] if n['family'] == 'SPEC_POINT'}
    mapped = set()
    for m in vm['mappings']:
        for c in (m.get('specs') or []):
            mapped.add(c)
    unm = [{'code': c, 'title': nodes[c]['title']}
           for c in nodes if c not in mapped]
    out = f'/home/z/my-project/work/p27/unmapped_{course}.json'
    json.dump(unm, open(out, 'w'), indent=1)
    print(f"unmapped dump {course}: {len(unm)} points -> {out}")
