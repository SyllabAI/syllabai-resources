#!/usr/bin/env python3
"""P24 spec-join census of record: rows + spec-point refs across the 96 emitted
video-map files at the hub emit tree; every spec ref must exist in the course
spine (apps/hub/spines/<course>.json) — 0 violations is the gate."""
import json, glob, os

HUB = '/home/z/my-project/repos/syllabai-v2-fresh/apps/hub'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'specjoin-census-p25.json')

per_course = {}
total_rows = total_refs = 0
violations = []
for p in sorted(glob.glob(HUB + '/content/video-map/*.json')):
    if p.endswith('registry.json'):
        continue
    course = os.path.basename(p)[:-5]
    d = json.load(open(p))
    spine = json.load(open(f'{HUB}/spines/{course}.json'))
    codes = {n['code'] for n in spine['curriculum']['nodes'] if n['family'] == 'SPEC_POINT'}
    rows = len(d.get('mappings', []))
    refs = 0
    for m in d.get('mappings', []):
        for c in m.get('specs', []):
            refs += 1
            if c not in codes:
                violations.append({'course': course, 'video': m.get('video'), 'spec': c})
    total_rows += rows
    total_refs += refs
    per_course[course] = {'rows': rows, 'refs': refs, 'videos': len(d.get('videos', []))}

out = {
    'lane': 'p25-residual-wave',
    'utc': __import__('datetime').datetime.now(__import__('datetime').timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
    'courses': len(per_course),
    'rows': total_rows,
    'refs': total_refs,
    'violations': violations,
    'perCourse': per_course,
}
json.dump(out, open(OUT, 'w'), indent=1)
print(f"courses {out['courses']} / rows {total_rows} / refs {total_refs} / violations {len(violations)}")
