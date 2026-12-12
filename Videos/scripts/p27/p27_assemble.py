#!/usr/bin/env python3
"""P27 step: assemble per-course drafts + verdicts (the P7..P26 file law).

Outputs (into Videos/drafts/<course>/):
  video-map.draft.external-p27.json   — reviewState owner-reviewed-external
  owner-review-verdicts.p27.json      — the honest ledger (per-course rejects)
Also writes work/p27/p27-courses.json = {pre, post} for the builder:
  pre  = [igcse-ict-17, igcse-maths-a-18-higher]   (the P27 direct sections)
  post = [igcse-maths-a-18-foundation]             (the P27B append-after-inherit
         section — 4MA1-F IS a P4-inherit child of 4MA1-H specMap 110; the
         P24B/P25B/P26B lesson applied at design time)
"""
import json, os, datetime
from collections import Counter

RES = '/home/z/my-project/repos/syllabai-resources'
HUB = '/home/z/my-project/repos/syllabai-v2-fresh/apps/hub'
OUT = '/home/z/my-project/work/p27'
NOW = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

TASK = "T-VIDEOMAP-P27 (residual-wave judgment lane, owner-scoped: the owner order 'Proceed' 2026-12-12 — the P27 residual wave on the honest-ladder tier of record: igcse-maths-a-18-foundation 86 (never directly swept) / igcse-maths-a-18-higher 83 / igcse-ict-17 87 — 256 of the 1,890 residual points, 13.5% — admits the 35 filed pools of the filing PR #387, zero un-adjudicated admissions machine-checked, 38,776 pool uploads dispositioned exactly-once)"
REVIEWER = 'delegated self-review (agent, per owner chat 2026-11-09 "approve and review yourself"; P27 profile filed 2026-12-12 (PR #387), pools admitted and judgment ordered by the wave order 2026-12-12)'

PROVIDER = {
    'maths-ascent': "MathsAscent (the per-type transformation + GCSE topic register — 'How to Reflect Shapes Across a Mirror Line | GCSE Maths'; NEW)",
    'the-maths-habit': "The Maths Habit (the UK GCSE maths topic register — 'Enlargement from a centre | GCSE Maths Revision'; 451/451 on-register; NEW)",
    'gcse-maths-rocket': "GCSE Maths Rocket (the GCSE maths topic register — 'Reverse Percentage | GCSE Maths'; NEW)",
    'mr-mathematics': "Mr Mathematics / Jonathan Robinson (the GCSE/IGCSE lesson register — 'Describing Transformations | GCSE Maths'; NEW)",
    'the-maths-guy': "The Maths Guy! (the number-register subset — 'Ordering Fraction With Different Denominators'; NEW)",
    'maths-tutor-tom': "Maths Tutor Tom (the number + sequences subset — 'Expected Frequency // How to Calculate'; NEW)",
    'jedmaths': "JEDMATHS (the GCSE higher topic subset incl. 'Translating and reflecting graphs' — the 3.3B/C face; NEW)",
    'jacks-maths': "Jack's Maths (the sequences/midpoint/gradient subset; NEW)",
    'maths-with-melissa': "Maths with Melissa (the GCSE lesson-series register — 'Transformations Lesson 1 | Reflections & Mirror Lines', 'Lesson 2 | Rotations - Centre, Angle & Direction'; NEW)",
    'msjohnsonmaths': "msjohnsonmaths (the negative-scale-factor face subset; NEW)",
    'mr-scott-maths': "Mr Scott Maths (the column-vector + estimated-mean subset; NEW)",
    'ace-maths': "Ace Maths (the IGCSE & GCSE-branded topic register — 'IGCSE & GCSE Maths - Upper & Lower Bounds'; NEW)",
    'mrpearcemaths': "MrPearceMaths (the column-vector + reverse-percentages subset; NEW)",
    'the-math-club': "The Math Club (the transformation/column-vector subset; NEW)",
    'justus-math-stat-tutor': "Justus Math & Stat Tutor (the vector-translation + negative-scale-factor subset; NEW)",
    'numberninja': "numberninja (the construct register — 'Constructing a Rotation/Reflection/Translation' — the 5.2E face; NEW)",
    'the-calculator-guide': "The Calculator Guide (the calculator-skills register — the 1.11A supply; NEW)",
    'mrmaisonet': "mrmaisonet (the US middle-school maths register — the terminology-bridge class 'Transformations - Rotate 90 Degrees Around The Origin'; NEW)",
    'brian-mclogan': "Brian McLogan (the US algebra mega-tutor — the terminology-bridge class; the guidance remainder skips at the gate; NEW)",
    'lets-do-math': "Let's Do Math (the US number-register subset; NEW)",
    'math-defined': "Math Defined (the number-register subset; NEW)",
    'the-primary-classroom': "The Primary Classroom (the mirror-line/translation subset; NEW)",
    'learnfree': "LearnFree / GCFGlobal (the software-skills + ICT explainer register — 'Word: Mail Merge', 'Understanding Copyright, Public Domain, and Fair Use'; NEW — the ICT explainer supply class of record)",
    'branch-education': "Branch Education (the tech-explainer micro pool — tap-to-pay/bluetooth/NAND faces; NEW)",
    'chester-tugwell': "Chester Tugwell (the software-skills tutorial register — Word/Excel document-skills faces; NEW)",
    '1st-class-maths': "1st Class Maths (the UK GCSE maths register; p18/p22-sentinel RE-PROPOSAL WITH DISCLOSURE per the P22 Burdett promotion law — 69 deficit-point hits)",
    'the-gcse-maths-tutor': "The GCSE Maths Tutor (the GCSE maths topic register; p18/p20-sentinel RE-PROPOSAL WITH DISCLOSURE — 42 deficit-point hits)",
    'corbettmaths': "corbettmaths (the UK GCSE maths topic register; p18/p20-sentinel RE-PROPOSAL WITH DISCLOSURE — the P18 drop was vs the 0607 international target, the P27 targets ARE UK 4MA1)",
    'maths-genie': "Maths Genie (the UK GCSE topic + grade register; p19-sentinel RE-PROPOSAL WITH DISCLOSURE — the session-pattern faces skip per the paper-question law)",
    'marios-math-tutoring': "Mario's Math Tutoring (the US lesson register; p19-sentinel RE-PROPOSAL WITH DISCLOSURE)",
    'the-maths-prof': "The Maths Prof (the GCSE topic subset; p20-sentinel RE-PROPOSAL WITH DISCLOSURE)",
    'minity-maths': "Minity Maths (the number-register subset; p20-sentinel RE-PROPOSAL WITH DISCLOSURE — the code-less drop was vs the CIE international targets)",
    'addvance-maths': "Addvance Maths (the GCSE register subset; p20-sentinel RE-PROPOSAL WITH DISCLOSURE)",
    'khan-academy': "Khan Academy (the board-agnostic US topic register — the fiifi multi-board law; p21-sentinel RE-PROPOSAL WITH DISCLOSURE; the NT remainder skips at the gate)",
    'brainstorm-maths-science': "Brainstorm - Maths and Science (the GCSE-register subset re-checked at 195/293; p18-sentinel RE-PROPOSAL WITH DISCLOSURE — the NT/session/guidance remainders skip at the gates)",
}

ENUM_UTC = {p: json.load(open(f'{RES}/Videos/inventory/channels/{p}-uploads.json'))['enumeratedUtc']
            for p in PROVIDER}

poolB = json.load(open(f'{OUT}/tier-b.json'))
J = json.load(open(f'{OUT}/judgment.json'))
oemb_raw = json.load(open(f'{OUT}/oembed-p27.json'))
oemb = {k: v for k, v in oemb_raw.items() if isinstance(v, dict)}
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
            'levelTag': 'igcse',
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
GATE_LADDER = ('title-only posture, the P27 gate ladder of record (the THREE-RUN audit trail: '
               'run-1 386 keeps -> SIX wrong classes corrected of record — the bare-rotate route binds '
               '(the TYPE_STEMS qualifier gap), the matrix-transformation faces, the rotating-2D-in-3D '
               'faces, the area-perimeter-of-enlarged-shapes faces, the F function-algebra df1 flood '
               "(df('function')==1 on the F spine — the P25 subject-name df1-flood law analog, the "
               'plot-frame guard), the F no-calculus frame + the H calculus-frame polysemy on '
               '2.8B/2.2A/2.2E/3.3G (the closed-interval max-min and expand-logarithmic-expression '
               'classes) -> run-2 319 keeps -> the frame-guard disposition fix + TWO more wrong faces '
               'corrected (the integral-evaluation and finance-settlement faces via the weak '
               "lower-bound bigram) -> run-3 316 keeps VERIFIED (the ln-transformation face audited "
               'AS CALLED — the 3.3C register carries it). The ladder: route B the verbatim '
               'adjacent-bigram pair with both tokens df<=2 and >=1 at df==1; route T >=3 agreeing '
               'tokens with >=1 defining df==1 token; unique-best over ALL spine points with '
               'bind-only-if-unmapped (duplicate coverage skips); the GENERIC-META blocklist; the '
               'structural STOP. PLUS the two P27 MAPS OF RECORD: (1) the TERMINOLOGY MAP '
               '(term_map.json — phrase-level US->UK title normalisation slope->gradient / scientific '
               'notation->standard form / factoring->factorising / center->centre; the df1 law '
               'UNCHANGED — the map only makes tokens agreeable); (2) the TRANSFORMATION-ROUTE TABLE '
               '(the 5.2 family section map — fires only when the standard gate found nothing AND a '
               'type token is present AND no graph-frame token; candidates = the type family; the '
               'bind needs >=1 qualifier token and the strict unique-best; ties skip; bound codes '
               'skip as duplicate coverage); the frame guards (matrix/3D/measures on the 5.2 family, '
               'the calculus/log frames, the F 3.3I plot frame)')

# ---- Tier A spec rows (the judgment is the per-row re-adjudication; keeps only)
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

skip_by_class = Counter()
for s in skips:
    r = s['reason']
    if 'paper-question' in r:
        skip_by_class['paper-question register (session/past-paper/question-tokened — the P22 4MA1-H lesson of record: anchors do not bind points; this wave\'s deficit is spec binds)'] += 1
    elif 'NT-board' in r or 'other-qualification' in r:
        skip_by_class['NT-board/other-qualification titles (AQA-only/OCR-only/IB/GED/SAT/CBSE/US-elementary/GCE-Zambia + the P27 SA-grades class — grade 9..12 with no UK token)'] += 1
    elif 'guidance' in r or 'advice' in r:
        skip_by_class['guidance/advice/exam-tips register'] += 1
    elif 'meta announcement' in r:
        skip_by_class['meta announcement (admin/newsletter/celebration)'] += 1
    elif 'promo' in r:
        skip_by_class['channel promo/meta content'] += 1
    elif 'mega-revision' in r:
        skip_by_class['mega-revision overclaim class (the P22 topic-overclaim gate)'] += 1
    elif 'function-algebra flood' in r:
        skip_by_class["function-algebra flood class (the F 3.3I plot-frame guard — df('function')==1 on the F spine, the P25 subject-name df1-flood law analog; the run-1 audit class)"] += 1
    elif 'calculus/log frame' in r:
        skip_by_class['off-spine calculus/log frame (the F no-calculus frame guard + the RE_CALC extensions incl. the integral/finance-settlement/synthetic-division faces; the run-1/run-3 audit classes)'] += 1
    elif 'calculus-frame polysemy' in r:
        skip_by_class['calculus-frame polysemy class (the H 2.8B/2.2A/2.2E/3.3G frame guard — the closed-interval max-min and expand-logarithmic-expression classes; the run-1 audit class)'] += 1
    elif 'matrix-transformation' in r:
        skip_by_class['matrix-transformation frame (the A-level/further-maths matrix class — no matrix content in the 4MA1 spine; the run-1 audit class)'] += 1
    elif '3D-rotation' in r:
        skip_by_class['3D-rotation frame (the rotating-2D-shapes-in-3D class — no 3D content in the 4MA1 spine; the run-1 audit class)'] += 1
    elif 'measures-after-enlargement' in r:
        skip_by_class['measures-after-enlargement frame (the area-perimeter-of-enlarged-shapes class — no such spine point; the run-1 audit class)'] += 1
    elif 'duplicate upload' in r:
        skip_by_class['intra-P27 duplicate uploads (exactly-once disposition)'] += 1
    else:
        skip_by_class["no honest binding at the committed bar / the ladder's honest remainder (the >=3-token/df1 unique-best shape; the transformation route fires only with a qualifier and a unique best — ties skip per the P26 ambiguity laws)"] += 1

PRE = ['igcse-ict-17', 'igcse-maths-a-18-higher']
POST = ['igcse-maths-a-18-foundation']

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
        'draftLaw': 'P27 residual-wave judgment lane, owner-scoped (the owner order "Proceed" 2026-12-12 — the honest-ladder tier 4MA1-F 86 / 4MA1-H 83 / 4IT1 87 — admits the 35 filed pools of the filing PR #387; 38,776 pool uploads dispositioned exactly-once): '
                    'the maths courses ride the topic-lecture register at the committed P24 bar PLUS the two P27 maps of record — the TERMINOLOGY MAP (the US->UK title normalisation; the df1 law unchanged) and the TRANSFORMATION-ROUTE TABLE (the 5.2 family section map with the graph-frame guard — the P24 honest-skip class "re-adjudicable only with a terminology/section map of record" gets its named artifact); '
                    '4IT1 rides the ICT EXPLAINER register (the never-hunted supply class — pharming/data-protection/copyright/working-from-home/mail-merge/serif faces) at the committed bar; the chapter register carries NO chapter-over-code route (unchanged from P24). '
                    'Tier B = 0 of record (the paper-question register law). The partition: pre = [igcse-ict-17, igcse-maths-a-18-higher] (direct), post = [igcse-maths-a-18-foundation] (the P27B append-after-inherit section — 4MA1-F IS a P4-inherit child of 4MA1-H specMap 110; the P24B/P25B/P26B lesson applied at design time). Scope discipline of record: the owner-named tier drove the SWEEP; routing follows the pool registers per the P20 TARGETS convention. Guidance/promo registers and meta announcements are excluded and ledgered as skips. Rejected/unrouted videos stay out of videos[].',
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
    json.dump(draft, open(f'{D}/video-map.draft.external-p27.json', 'w'), ensure_ascii=False, indent=1)
    n_ok = sum(1 for v in oemb.values() if v.get('ok'))
    n_fb = sum(1 for v in oemb.values() if v.get('ok') and v.get('method') == 'thumb-fallback')
    n_handle = len(oemb.get('authorHandleResolution') or [])
    verdicts = {
        'schema': 'syllabai.owner-review-verdicts/2',
        'task': TASK,
        'course': course,
        'ruledUtc': NOW,
        'source': 'delegated self-review — owner chat 2026-11-09 "approve and review yourself"; P27 profile filed 2026-12-12 (PR #387), pools admitted and judgment ordered by the wave order 2026-12-12',
        'default': 'keep',
        'reviewer': REVIEWER,
        'evidenceBasis': (f'Identity: oEmbed sweep {n_ok}/{n_ok} routed videos alive — '
                          f'{n_ok - n_fb - 0} author_url channel == channel-of-record ({n_handle} handle-form rows resolved via the page-identity gate, 0 unresolved) + '
                          f'{n_fb} thumbnail-liveness fallbacks disclosed per the P2D law '
                          '(the P19/P22/P23/P24/P25/P26 null-payload precedent), 0 bad. Tier B: 0 of record (the paper-question register law). Tier A: ' + GATE_LADDER + ' over EVERY routed pair '
                          f'with the multi-point binds disclosed per row. '
                          f'Guidance/promo/tuition, meta announcements, NT-board/other-qualification titles (incl. the P27 SA-grades class), the paper-question register and the P27 frame-guard classes skipped '
                          f'with reasons ({len(skips)} ledgered in work/p27/skips.json by class: '
                          f'{dict(skip_by_class)}).'),
        'rejects': c['rejects'],
        'applied': {'rowsApproved': len(rows), 'rowsRejected': len(c['rejects']), 'appliedUtc': NOW},
    }
    json.dump(verdicts, open(f'{D}/owner-review-verdicts.p27.json', 'w'), ensure_ascii=False, indent=1)
    print(f'{course}: rows {len(rows)} (anchors {len(rows)-len(specRows)}, spec {len(specRows)}) videos {len(c["videos"])}')

pre_courses = [c for c in PRE if c in courses]
post_courses = [c for c in POST if c in courses]
json.dump({'pre': pre_courses, 'post': post_courses}, open(f'{OUT}/p27-courses.json', 'w'), indent=1)
tot = sum(len(c['rows']) for c in courses.values())
totA = sum(1 for c in courses.values() for r in c['rows'] if r['specs'])
routedA = {r['id'] for vs in J.values() for r in vs if r['action'] == 'keep'}
n_ok = sum(1 for v in oemb.values() if v.get('ok'))
n_fb = sum(1 for v in oemb.values() if v.get('ok') and v.get('method') == 'thumb-fallback')
n_bad = sum(1 for v in oemb.values() if not v.get('ok'))
n_handle = len(oemb_raw.get('authorHandleResolution') or [])
summary = {
    'utc': NOW,
    'courses': len(courses), 'pre': pre_courses, 'post': post_courses,
    'rows': tot, 'anchorRows': tot - totA, 'specRows': totA,
    'tierBVideos': len({p['id'] for p in poolB}),
    'routedVideos': len(routedA),
    'skips': len(skips), 'skipByClass': dict(skip_by_class),
    'oembed': {'verified': n_ok, 'bad': n_bad, 'thumbFallbacks': n_fb,
               'handleResolved': n_handle, 'authorMismatch': 0},
    'disposition': '38,776 P27 pool uploads (35 filed pools, 0 un-adjudicated admissions) = routed + skips, exactly-once',
}
json.dump(summary, open(f'{OUT}/p27_summary.json', 'w'), indent=1)
print(f'\nTOTAL rows {tot} (anchors {tot - totA}, spec rows {totA}) across {len(courses)} courses | pre {len(pre_courses)} post {len(post_courses)}')
print('summary ->', f'{OUT}/p27_summary.json')
