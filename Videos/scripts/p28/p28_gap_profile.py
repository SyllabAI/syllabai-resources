#!/usr/bin/env python3
"""P28 gap profile: fresh residual over the 96-course video-map corpus at hub main
d844d782 (carries T-VIDEOMAP-P27/run-001 #1210 merged at 86fb0b42; the P27 exit
numbers of record: residual 1,826 of 10,814). The profile is a re-derivation from
the shipped files — it must match the P27 exit numbers (any drift = a hub-side
change outside the video-map lanes and gets disclosed, not papered over).

Owner order this session: "Proceed" (2026-12-13, the next lane after the P27
closeout) — the P28 residual wave, the THIRD PASS tier of record (the P27
closeout's named next-lane candidates, in order):
  igcse-geography-19 (4GE1, 158 left — the THIRD pass: the S9 fieldwork-skills
      bindable faces + the topic-point remainder),
  ial-chemistry-17 (WCH, 105 left — the entropy/carbonyl sibling faces the df1
      bar honestly skips + the 17.x-adjacent faces).
263 of the 1,826 residual points (14.4%). The unlock of record this lane: the
P27 MAP-OF-RECORD precedent applied to the named sibling/skills faces — a scoped
S9 fieldwork-skills section map + a scoped WCH sibling-face route table.

Also dumps the per-course unmapped spec lists that target the sweep angles
(work/p28/unmapped_<course>.json).
"""
import json, glob, os

TREE = '/home/z/my-project/repos/syllabai-v2-fresh/apps/hub/content/video-map'
SPINES = '/home/z/my-project/repos/syllabai-v2-fresh/apps/hub/spines'
OUT = '/home/z/my-project/work/p28/gap_profile_p28.json'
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
    'utc': '2026-12-13', 'lane': 'p28-gap-profile', 'baseHub': 'd844d782',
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
print("\n== owner-named P28 scope courses (the third-pass tier):")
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
    out = f'/home/z/my-project/work/p28/unmapped_{course}.json'
    json.dump(unm, open(out, 'w'), indent=1)
    print(f"unmapped dump {course}: {len(unm)} points -> {out}")
