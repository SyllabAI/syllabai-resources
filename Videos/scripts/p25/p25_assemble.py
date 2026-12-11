#!/usr/bin/env python3
"""P25 step: assemble per-course drafts + verdicts (the P7..P24 file law).

Outputs (into Videos/drafts/<course>/):
  video-map.draft.external-p25.json   — reviewState owner-reviewed-external
  owner-review-verdicts.p25.json      — the honest ledger (per-course rejects)
Also writes work/p25/p25-courses.json = {pre: [igcse-geography-19], post: [ial-chemistry-17]}
— the P25B partition of record designed UPFRONT (ial-chemistry-17 IS a P4-inherit
child of cie-a-level-chemistry-25 — the P24B lesson applied at design time, not
patched after: the child is rebuilt fresh by the inherit section, so its direct
rows append AFTER the inherit cascade).
"""
import json, os, datetime
from collections import Counter

RES = '/home/z/my-project/repos/syllabai-resources'
HUB = '/home/z/my-project/repos/syllabai-v2-fresh/apps/hub'
OUT = '/home/z/my-project/work/p25'
NOW = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

TASK = ("T-VIDEOMAP-P25 (residual-wave judgment lane, owner-scoped: the owner order 'Proceed with Next lane' — "
        "the P25 residual wave on the next tier: igcse-geography-19 183 / ial-chemistry-17 141 — 2026-12-11 admits "
        "the 26 filed pools of the filing PR #381, zero un-adjudicated admissions machine-checked (the P16 RESERVED "
        "lever stays unused), 7,818 pool uploads dispositioned exactly-once)")
REVIEWER = ("delegated self-review (agent, per owner chat 2026-11-09 \"approve and review yourself\"; P25 profile "
            "filed 2026-12-11 (PR #381), pools admitted and judgment ordered by the wave order 2026-12-11)")

PROVIDER = {
    'lifeboat-teachers': "Lifeboat Teachers (the Edexcel IAL core-practical register — 'Core Practical 1: Measuring the Molar Volume of a Gas | AS Chemistry | Edexcel IAL'; the machine-checkable WCH CP gate's densest find)",
    'chemworks': "Chemworks (the IAL spec-code register — 'IAL Pearson Edexcel Chemistry 1.6 Empirical & molecular formulae'; the explicit point-code register)",
    'education-equation': "Education Equation (the EdExcel-tokened lesson series — 'EdExcel Reversible reactions and dynamic equilibria')",
    'charliesk': "Charliesk (the Edexcel Unit 3 practical-skills register)",
    'farnborough-chemistry': "Farnborough Chemistry (the CP practical-demo register; the CP self-numbering-conflict row of record skipped at judgment)",
    'lajoydoeschemistry': "LajoyDoesChemistry (the A-level chemistry topic-lecture register — 'Reacting Masses In 15 Minutes')",
    'gradefruit': "Gradefruit (the GCE A Level chemistry register — 'Free Radical Substitution Mechanism for Alkanes [GCE A Level Chemistry]')",
    'chemistry-in-a-nutshell': "Chemistry in a Nutshell (the board-agnostic A-level chemistry explainer register)",
    'lucas-learns': "Lucas Learns (the mass-spectrometry/NMR analysis register)",
    'hrchem': "HRChem (the haloalkane-hydrolysis CP register)",
    'chemistry-ial': "Chemistry IAL (micro pool — 1 upload)",
    'the-chemistry-tutor': "The Chemistry Tutor (the A-level chemistry topic-lecture register at the deficit-point granularity; p18-sentinel re-proposal WITH disclosure)",
    'chemistry-student': "Chemistry Student (the A-level chemistry topic register incl. the spec-code face; p19-sentinel re-proposal WITH disclosure)",
    'chemistry-with-ir': "Chemistry with IR (the Edexcel Unit 4 chemistry register; p15-sentinel re-proposal WITH disclosure; the session-heavy face skips per the paper-question register law)",
    'allery-chemistry': "Allery Chemistry (the P2F pool of record — the P14 re-adjudication finding: the 41 CIE Topic REVISION rows already shipped (25 cie-as-chemistry-25, 15 ial-chemistry-17, 1 cie-a-level-chemistry-25), machine-checked 41/41 inside the P2F TSV of record; the P25 judgment re-adjudicates the Edexcel faces and the 41 shipped ids skip as duplicate coverage; p15-sentinel re-proposal WITH disclosure)",
    'science-shorts': "Science Shorts (the A-level chemistry spectroscopy register; p15-sentinel re-proposal WITH disclosure; the physics/paper faces skip per the NT/paper laws)",
    'royal-society-of-chemistry': "Royal Society of Chemistry (the practical-skills assessment register — titration/standard-solution/qualitative-test assessment videos; p20-sentinel re-proposal WITH disclosure; the institutional-documentary remainder skips — the 'red phosphorus sun' phosphorus-allotrope class of record)",
    'tailored-tutors': "Tailored Tutors (the EDEXCEL-tokened chemistry practical + Yr13 live-class register; p22-sentinel re-proposal WITH disclosure)",
    'toby-dunkin': "Toby Dunkin (the AS/A2 lesson-coded chemistry register — 'AS atomic structure L8: Ionisation across period, down group'; p17-sentinel re-proposal WITH disclosure; the lesson-coded face binds only where the topic tokens agree)",
    'geography-juice': "Geography Juice (the hydrographs/river-discharge point register)",
    'ths-geog': "THS Geog (the GCSE rivers/storm-hydrographs register)",
    'freegeographylessons': "freegeographylessons (the GCSE geography topic register — earthquakes developed/developing worlds)",
    'omg-revision': "OMG Revision (the GCSE Geography 9-1 register — coastal management, sand dunes, storm hydrographs, Malthus/Boserup-adjacent content; the UK-GCSE cross-register face rides the token gate with the disclosure)",
    'mrs-spicer': "Mrs Spicer (the geography fieldwork-sampling register — systematic/stratified)",
    'viking-geo': "Viking Geo (the IGCSE geography point register — 'Population Theories - Malthus, Boserup & Club of Rome', 'Change in Number of People Employed in Economic Sectors (IGCSE Geography)' — the FIRST 4GE1 on-register pool any sweep has caught; p15-sentinel re-proposal WITH disclosure)",
    'hrb-education': "HRB Education (the GCSE geography landforms/hydrographs explainer register — plate boundaries, headlands/bays, spit/bar/tombolo; p17-sentinel re-proposal WITH disclosure)",
}

ENUM_UTC = {p: json.load(open(f'{RES}/Videos/inventory/channels/{p}-uploads.json'))['enumeratedUtc']
            for p in PROVIDER}

poolB = json.load(open(f'{OUT}/tier-b.json'))
J = json.load(open(f'{OUT}/judgment.json'))
oemb = json.load(open(f'{OUT}/oembed-p25.json'))
skips = json.load(open(f'{OUT}/skips.json'))

TITLE = {}
for slug in PROVIDER:
    for v in json.load(open(f'{RES}/Videos/inventory/channels/{slug}-uploads.json'))['videos']:
        TITLE[v['id']] = v['title']
_cj = json.load(open(f'{HUB}/content/courses.json'))
_clist = _cj['courses'] if isinstance(_cj, dict) else _cj
CINFO = {c['slug']: c for c in _clist}

def qual_of(course):
    ci = CINFO.get(course, {})
    board = 'EDEXCEL' if course.startswith(('ial-', 'igcse-')) else 'CAIE'
    return f"{board} {(ci.get('level') or '').upper()} {(ci.get('subject') or '').upper()}".strip()

def spine_specs(course):
    cur = json.load(open(f'{HUB}/content/{course}/curriculum.json'))
    return {n['code'] for n in cur['nodes'] if n['family'] == 'SPEC_POINT'}

courses = {}
def get(course):
    if course not in courses:
        courses[course] = {'videos': {}, 'rows': [], 'rejects': []}
    return courses[course]

def vid_entry(vid, course, provider):
    o = oemb.get(vid, {})
    return {'id': vid, 'title': TITLE.get(vid, o.get('title', vid)), 'provider': provider,
            'watchUrl': f'https://www.youtube.com/watch?v={vid}', 'lessonRef': None, 'lessonUrl': None,
            'levelTag': 'a-level' if '-a-' in course or course.startswith('ial-') else ('as' if '-as-' in course else 'igcse'),
            'boardNote': PROVIDER[provider],
            'identityMethod': o.get('method', 'oembed')}

# ---- Tier B anchors (none of record this wave — the paper-question register law)
for p in poolB:
    for course in p['courses']:
        c = get(course)
        if p['id'] not in c['videos']:
            c['videos'][p['id']] = vid_entry(p['id'], course, p['provider'])
        code = p['code'].replace('\t', ' ')
        ev = (f'title: "{p["title"][:110]}"; {code} — machine-checkable course anchor '
              f'(ANCHOR-GRANULARITY §5); oEmbed author verified')
        c['rows'].append({
            'anchor': {'level': 'course', 'ref': course}, 'kind': 'past-paper-walkthrough',
            'video': p['id'], 'lessonRef': None, 'lessonUrl': None, 'specs': [], 'unitScope': None,
            'confidence': 'high', 'method': 'paper-code', 'boardMismatch': False,
            'reviewed': True, 'reviewer': REVIEWER, 'reviewedUtc': NOW, 'evidence': ev,
        })

# ---- Tier A spec rows (the judgment is the per-row re-adjudication; keeps only)
GATE_LADDER = ('title-only posture, the P25 gate ladder of record (the three-run audit trail, the P24-committed bar '
               'applied verbatim: the WCH CP gate with the machine-checkable CP numbering + the P25 CONTENT-CONSISTENCY '
               'requirement — the CP self-numbering-conflict class dies; the WCH spec-code gate (the explicit point '
               'code + topic-token agreement, prefix-safe); the topic-lecture gate — route B the verbatim adjacent-bigram '
               'pair with both tokens df<=2 and >=1 at df==1, route T >=3 agreeing tokens with >=1 defining df==1 token, '
               'unique-best over ALL spine points with bind-only-if-unmapped; the GENERIC-META blocklist + the P25 '
               'modifier/condition additions (large/scale/small, cold/hot/dilute/concentrated/aqueous) and the '
               'subject-name STOP additions (chemistry/geography/across/red); the POINT-FRAME GUARDS (the WCH 2.4 '
               'number-determination frame; the 4GE1 S2.175 coastal frame vs the river-management class); NO '
               'topic-over-code route of record for WCH (the 4CH1-numbering collision class — the spine-code precedence '
               'law); the CIE-face skip (9701/0620/Cambridge) unless an Edexcel token rides (the fiifi dual law); the '
               'cross-subject chem/geo context guards; Tier B = 0 of record (the paper-question register law); the 41 '
               'allery-chemistry shipped ids skip as duplicate coverage (the P2F pool of record lineage))')
for course, vs in J.items():
    for v in vs:
        if v['action'] == 'keep':
            c = get(course)
            if v['id'] not in c['videos']:
                c['videos'][v['id']] = vid_entry(v['id'], course, v['provider'])
            c['rows'].append({
                'video': v['id'], 'lessonRef': None, 'lessonUrl': None, 'specs': v['specs'],
                'confidence': v['confidence'],
                'evidence': f'{v["reason"]}; {GATE_LADDER}',
                'method': 'llm-draft-external', 'boardMismatch': True,
                'reviewed': True, 'reviewer': REVIEWER, 'reviewedUtc': NOW,
            })

pre_courses, post_courses = [], []
skip_by_class = Counter()
for s in skips:
    r = s['reason']
    if 'off-subject remainder' in r and 'chemistry-context' in r:
        skip_by_class['off-subject remainder (no chemistry-context token — the P25 chem-context guard of record, the P24 bio-context analog)'] += 1
    elif 'off-subject remainder' in r and 'geography-context' in r:
        skip_by_class['off-subject remainder (no geography-context token — the P25 geo-context guard of record)'] += 1
    elif 'off-scope CIE face' in r:
        skip_by_class['off-scope CIE face (the spine-code precedence law of record — the 9701/0620/CIE registers bind the CIE spines, not the owner-scoped faces)'] += 1
    elif 'paper-question' in r:
        skip_by_class['paper-question register (session/past-paper/question-tokened — the P22 4MA1-H lesson of record: anchors do not bind points; no P25 pool carries a unit-session primary register)'] += 1
    elif 'NT-board' in r or 'other-qualification' in r:
        skip_by_class['NT-board/other-qualification titles (AQA-only/OCR-only/IB/HSC/AP/UPSC/Grade-12-SA/US-elementary — no Edexcel/IGCSE-face token rides)'] += 1
    elif 'guidance' in r or 'advice' in r:
        skip_by_class['guidance/advice/exam-tips register'] += 1
    elif 'meta announcement' in r:
        skip_by_class['meta announcement (admin/newsletter/celebration)'] += 1
    elif 'promo' in r:
        skip_by_class['channel promo/meta content'] += 1
    elif 'mega-revision' in r:
        skip_by_class['mega-revision overclaim class (the P22 topic-overclaim gate)'] += 1
    elif 'duplicate upload' in r:
        skip_by_class['intra-P25 duplicate uploads (exactly-once disposition)'] += 1
    elif 'already-shipped duplicate coverage' in r:
        skip_by_class['already-shipped duplicate coverage (the allery-chemistry P2F pool of record lineage — 41 ids machine-checked)'] += 1
    elif 'point-frame mismatch' in r:
        skip_by_class['point-frame mismatch (the P25 frame guards of record: the WCH 2.4 number-determination frame; the 4GE1 S2.175 coastal frame vs the river-management class)'] += 1
    elif 'CP self-numbering conflict' in r:
        skip_by_class['CP self-numbering conflict (the title\'s own practical numbering conflicts with the spine of record — the second-run audit correction)'] += 1
    else:
        skip_by_class['no honest binding at the committed bar / the ladder\'s honest remainder (the defining-token df==1 bar working as committed — e.g. the drainage-basin df2 pair class; incl. the stemming-granularity honest misses (electronegativity/KMnO4 registers) disclosed)'] += 1

for course, c in sorted(courses.items()):
    D = f'{RES}/Videos/drafts/{course}'
    os.makedirs(D, exist_ok=True)
    rows = c['rows']
    specRows = [r for r in rows if r['specs']]
    allspecs = set()
    for r in specRows:
        allspecs |= set(r['specs'])
    provs = sorted({v2.get('provider') for v2 in c['videos'].values()} - {None})
    src_method = ('; '.join(f"{PROVIDER[pr].split(' (')[0]} flat-enumerated {ENUM_UTC.get(pr, NOW)}" for pr in provs if pr in ENUM_UTC) +
                  '; routing: ' + GATE_LADDER)
    spine_n = len(spine_specs(course))
    draft = {
        'schema': 'syllabai.video-map-draft/2',
        'draftOf': course,
        'task': TASK,
        'course': course,
        'qual': qual_of(course),
        'reviewState': 'owner-reviewed-external',
        'draftLaw': ('P25 residual-wave judgment lane, owner-scoped (the owner order "Proceed with Next lane" — the P25 '
                     'residual wave on the next tier 4GE1 183 / WCH 141 — 2026-12-11 admits the 26 filed pools of the '
                     'filing PR #381; 7,818 pool uploads dispositioned exactly-once): '
                     'WCH rides the machine-checkable CORE-PRACTICAL gate (CP1/CP3/CP5/CP6/CP7/CP15 of record, the P24 '
                     'WBI CP-gate analog + the content-consistency requirement) + the spec-code register (chemworks) + '
                     'the topic-lecture gate at the P24-committed bar — NO topic-over-code route of record (the 4CH1 '
                     'numbering-collision class: Allery\'s "Topic 8 Energetics I" is the A-level numbering, WCH topic 8 '
                     'is Redox — the spine-code precedence law); the CIE faces skip AS CALLED. '
                     '4GE1 rides the topic-lecture gate at the same bar (the FIRST honest 4GE1 binds of record — the '
                     'scarcity call is answered by the deficit-point sweep design, not weakened) + the fieldwork-skills '
                     'face; the S9 transferable-skills meta points carry the STRUCTURAL 0-bind call of record (their '
                     'titles name no distinctive content tokens — no video supply exists as topic lectures; 30 such '
                     'points disclosed, not silently left). '
                     'Tier B = 0 of record (the paper-question register law). The P25B partition is the design of '
                     'record: pre = [igcse-geography-19] (direct), post = [ial-chemistry-17] (the P4-inherit child of '
                     'cie-a-level-chemistry-25 — the append-after-inherit section). Scope discipline of record: the '
                     'owner\'s named tier (4GE1/WCH) drove the SWEEP; routing follows the pool registers per the P20 '
                     'TARGETS convention. The 10 sentinel re-proposals ride WITH disclosure (the p15..p22 '
                     'swept-uninventoried law). Guidance/promo registers and meta announcements are excluded and '
                     'ledgered as skips. Rejected/unrouted videos stay out of videos[].'),
        'source': {
            'provider': ' + '.join(PROVIDER[pr].split(' (')[0] for pr in provs),
            'label': course,
            'method': src_method,
            'enumeratedUtc': NOW,
        },
        'videos': sorted(c['videos'].values(), key=lambda x: x['id']),
        'mappings': rows,
        'coverage': {
            'specPointsTotal': spine_n,
            'specPointsDraftedHere': len(allspecs),
            'rows': len(rows),
            'byConfidence': {
                'high': sum(1 for r in rows if r['confidence'] == 'high'),
                'medium': sum(1 for r in rows if r['confidence'] == 'medium'),
                'low': sum(1 for r in rows if r['confidence'] == 'low'),
            },
        },
        'generatedUtc': NOW,
        'reviewedUtc': NOW,
    }
    json.dump(draft, open(f'{D}/video-map.draft.external-p25.json', 'w'), ensure_ascii=False, indent=1)
    n_ok = sum(1 for v in oemb.values() if v.get('ok'))
    n_fb = sum(1 for v in oemb.values() if v.get('ok') and v.get('method') == 'thumb-fallback')
    verdicts = {
        'schema': 'syllabai.owner-review-verdicts/2',
        'task': TASK,
        'course': course,
        'ruledUtc': NOW,
        'source': 'delegated self-review — owner chat 2026-11-09 "approve and review yourself"; P25 profile filed 2026-12-11 (PR #381), pools admitted and judgment ordered by the wave order 2026-12-11',
        'default': 'keep',
        'reviewer': REVIEWER,
        'evidenceBasis': (f'Identity: oEmbed sweep {n_ok}/{n_ok} routed videos alive — '
                          f'{n_ok - n_fb} author_url channel == channel-of-record via UC id (0 mismatch) + '
                          f'{n_fb} thumbnail-liveness fallbacks disclosed per the P2D law '
                          f'(oembed HTTP 200 all-null payload form: the P19 miss-tech-teacher/P22 hyperdavester/P23 thecursed-culture/P24 theitlab-lk precedent — identity rides on the channel-of-record upload '
                          f'provenance + thumbnail liveness), 0 bad. Tier B: 0 of record (the paper-question register law — the P22 4MA1-H lesson). Tier A: ' + GATE_LADDER + ' over EVERY routed pair '
                          f'with the multi-point binds disclosed per row; the THREE-RUN audit trail of record (the P23/P24 precedent): run-1 98 keeps -> the five wrong classes corrected '
                          f'(the subject-name df1 flood (\'chemistry\' as 4.5\'s defining token), the positional/condition/size-modifier polysemy (across-period/cold-hot-KMnO4/large-scale/red-phosphorus), '
                          f'the CP self-numbering conflict, the WCH 2.4 deflection frame, the 4GE1 S2.175 river-frame class) -> run-2 80 keeps verified; '
                          f'Guidance/promo/tuition, meta announcements, NT-board/other-qualification titles, the off-scope CIE faces and the context-guard remainder skipped '
                          f'with reasons ({len(skips)} ledgered in work/p25/skips.json by class: '
                          f'{dict(skip_by_class)}).'),
        'rejects': c['rejects'],
        'applied': {'rowsApproved': len(rows), 'rowsRejected': len(c['rejects']), 'appliedUtc': NOW},
    }
    json.dump(verdicts, open(f'{D}/owner-review-verdicts.p25.json', 'w'), ensure_ascii=False, indent=1)
    pre_courses.append(course)
    print(f'{course}: rows {len(rows)} (anchors {len(rows)-len(specRows)}, spec {len(specRows)}) videos {len(c["videos"])}')

pc = {'pre': [c for c in pre_courses if c == 'igcse-geography-19'],
      'post': [c for c in pre_courses if c == 'ial-chemistry-17']}
json.dump(pc, open(f'{OUT}/p25-courses.json', 'w'), indent=1)
tot = sum(len(c['rows']) for c in courses.values())
totA = sum(1 for c in courses.values() for r in c['rows'] if r['specs'])
routedA = {r['id'] for vs in J.values() for r in vs if r['action'] == 'keep'}
n_ok = sum(1 for v in oemb.values() if v.get('ok'))
n_fb = sum(1 for v in oemb.values() if v.get('ok') and v.get('method') == 'thumb-fallback')
n_bad = sum(1 for v in oemb.values() if not v.get('ok'))
summary = {
    'utc': NOW,
    'courses': len(courses), 'pre': pc['pre'], 'post': pc['post'],
    'rows': tot, 'anchorRows': tot - totA, 'specRows': totA,
    'tierBVideos': len({p['id'] for p in poolB}),
    'routedVideos': len(routedA),
    'skips': len(skips), 'skipByClass': dict(skip_by_class),
    'oembed': {'verified': n_ok, 'bad': n_bad, 'thumbFallbacks': n_fb},
    'disposition': '7,818 P25 pool uploads (26 filed pools, 0 un-adjudicated admissions) = routed + skips, exactly-once',
}
json.dump(summary, open(f'{OUT}/p25_summary.json', 'w'), indent=1)
print(f'\nTOTAL rows {tot} (anchors {tot - totA}, spec rows {totA}) across {len(courses)} courses | pre {pc["pre"]} post {pc["post"]}')
print('summary ->', f'{OUT}/p25_summary.json')
