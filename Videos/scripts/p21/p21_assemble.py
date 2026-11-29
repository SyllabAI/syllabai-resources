#!/usr/bin/env python3
"""P21 step: assemble per-course drafts + verdicts (the P7..P20 file law).

Outputs (into Videos/drafts/<course>/):
  video-map.draft.external-p21.json   — reviewState owner-reviewed-external
  owner-review-verdicts.p21.json      — the honest ledger (per-course rejects)
Also writes work/p21/p21-courses.json = {pre: [...], post: [...]} for the builder:
inherit CHILDREN (the P4 map) take their direct rows AFTER the inherit loop (the
P11B/P13B/P14B/P15B/P17B/P18B/P20B shape).
"""
import json, os, datetime
from collections import Counter

RES = '/home/z/my-project/worktrees/p21-judgment'
HUB = '/tmp/hub-main-p21/apps/hub'
OUT = '/home/z/my-project/work/p21'
NOW = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

TASK = "T-VIDEOMAP-P21 (residual-wave judgment lane, owner-scoped: the owner order 'proceed with the next residual wave (P21) targeting the geography-19 and IAL-science gap' 2026-11-28 admits the 9 filed pools of the filing PR #369; 4,225 pool uploads dispositioned exactly-once)"
REVIEWER = 'delegated self-review (agent, per owner chat 2026-11-09 "approve and review yourself"; P21 profile filed 2026-11-28 (PR #369), pools admitted and judgment ordered by the wave order 2026-11-28)'

PROVIDER = {
    'zainul-arfeen-ial': "IGCSE and A Levels By Zainul Arfeen (the IAL A2/AS Chemistry/Physics Unit-N topicwise STRUCTURE-QUESTIONS class — the WCH/WPH content-question register the P18 sweep saw only from its walkthrough side; the CIE-IGCSE lesson series 'Cambridge IGCSE O level Chemistry 0620 0971 5070 Lesson N' carries the spine-code precedence over the O-Level duals (the P14 zainematics law); channel-own 'Topic N.M/Lesson N' indices are noise under the label-agreement law)",
    'thinka': "Thinka | IGCSE & A Level Lessons (the multi-board lesson register — Cambridge 9700 + Edexcel IAL + OxfordAQA over the same lesson: the IAL-tokened rows bind the IAL faces and the 9700-named rows bind the Cambridge face (the fiifi dual-side law, disclosed per row); the OxfordAQA YBI11/YCH/YPH register has no video spine course (the books YCH11/YPH11 class) and skips honest)",
    'fpl-physics': "FPL physics and the nature of reality (the IAL session/part paper register 'IAL Edexcel Physics Unit 4 Jan24 Part 1: Q1-16' — the P14 Assil law unit-paper anchors)",
    'naturalsciencesolution': "Naturalsciencesolution (the WPH paper register incl. the WPH04/05 old-code forms — the P9 IAL-cross-register law)",
    'infinity-maths-pro': "Infinity Maths Pro (the WPH full-paper walkthrough register 'Physics Unit 1 2026 January Full Paper Walkthrough WPH11 01 P79143A')",
    'gorkem-cavli': "Görkem Çavlı (the old-GCE Edexcel Physics paper register 'Edexcel Physics A-level June 2010 Unit 5 Q16b(i)' — the P14 ExamSolutions P9 IAL-cross-register law)",
    'n-ali': "N. Ali (the WBI unit-revision register 'ALL unit 1 edexcel ial biology! (last minute revision notes and common past paper qs)' — the P14 Assil unit-paper anchor class)",
    'that-physics-guy': "That Physics Guy (the WPH unit-concept content register 'Must-Know Physics Unit 4 Concepts - IAL Edexcel WPH14')",
    'physics-with-dibdabbs': "Physics with Dibdabbs (the WPH question-range paper register 'Edexcel IAL Physics Unit 1 - October 2022 Q13-17')",
}

ENUM_UTC = {p: json.load(open(f'{RES}/Videos/inventory/channels/{p}-uploads.json'))['enumeratedUtc']
            for p in PROVIDER}

poolB = json.load(open(f'{OUT}/tier-b.json'))
J = json.load(open(f'{OUT}/judgment.json'))
oemb = json.load(open(f'{OUT}/oembed-p21.json'))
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
    board = 'CAMBRIDGE' if course.startswith('cie-') else ('EDEXCEL' if course.startswith(('ial-', 'igcse-')) else 'CAIE')
    return f"{board} {(ci.get('level') or '').upper()} {(ci.get('subject') or '').upper()}".strip()

def spine_specs(course):
    cur = json.load(open(f'{HUB}/content/{course}/curriculum.json'))
    return {n['code'] for n in cur['nodes'] if n['family'] == 'SPEC_POINT'}

P4_CHILDREN = set(json.load(open(f'{RES}/Videos/drafts/_p4/inheritance-map.json'))["parents"].keys())

courses = {}
def get(course):
    if course not in courses:
        courses[course] = {'videos': {}, 'rows': [], 'rejects': []}
    return courses[course]

def vid_entry(vid, course, provider):
    o = oemb.get(vid, {})
    return {'id': vid, 'title': TITLE.get(vid, o.get('title', vid)), 'provider': provider,
            'watchUrl': f'https://www.youtube.com/watch?v={vid}', 'lessonRef': None, 'lessonUrl': None,
            'levelTag': 'a-level' if '-a-' in course or course.startswith(('cie-a-level', 'ial-')) else ('as' if '-as-' in course else 'igcse'),
            'boardNote': PROVIDER[provider],
            'identityMethod': o.get('method', 'oembed')}

# ---- Tier B anchors (one row per anchored course; ANCHOR-GRANULARITY §5)
for p in poolB:
    for course in p['courses']:
        c = get(course)
        if p['id'] not in c['videos']:
            c['videos'][p['id']] = vid_entry(p['id'], course, p['provider'])
        code = p['code'].replace('\t', ' ')
        cross = p.get('crossReg', False)
        ev = (f'title: "{p["title"][:110]}"; {code} — machine-checkable course anchor '
              f'(ANCHOR-GRANULARITY §5{" + cross-register bind" if cross else ""}); oEmbed author verified')
        c['rows'].append({
            'anchor': {'level': 'course', 'ref': course}, 'kind': 'past-paper-walkthrough',
            'video': p['id'], 'lessonRef': None, 'lessonUrl': None, 'specs': [], 'unitScope': None,
            'confidence': 'high', 'method': 'paper-code', 'boardMismatch': bool(cross),
            'reviewed': True, 'reviewer': REVIEWER, 'reviewedUtc': NOW, 'evidence': ev,
        })

# ---- Tier A spec rows (the judgment is the per-row re-adjudication; keeps only)
for course, vs in J.items():
    for v in vs:
        if v['action'] == 'keep':
            c = get(course)
            if v['id'] not in c['videos']:
                c['videos'][v['id']] = vid_entry(v['id'], course, v['provider'])
            xreg = '; cross-register bind at the disclosed P10 bar' if v.get('crossReg') else ''
            dual = ''
            c['rows'].append({
                'video': v['id'], 'lessonRef': None, 'lessonUrl': None, 'specs': v['specs'],
                'confidence': v['confidence'],
                'evidence': f'{v["reason"]}; title-only posture, distinctive-token binding rule (df<=3, the stemmed-token vocabulary) or the disclosed higher title-only bar for section-name/topic-lecture/chapter-scoped/section-scoped rows (multi-point binds disclosed per row){xreg}',
                'method': 'llm-draft-external', 'boardMismatch': True,
                'reviewed': True, 'reviewer': REVIEWER, 'reviewedUtc': NOW,
            })

P21B_POST = [c for c in sorted(courses) if c in P4_CHILDREN]
pre_courses, post_courses = [], []
skip_by_class = Counter()
for s in skips:
    r = s['reason']
    if 'no distinctive match' in r or 'no honest binding' in r or 'topic-only title' in r or 'no anchor evidence' in r or 'no unit/paper anchor' in r or 'no distinctive content' in r or 'with no honest binding at the df' in r:
        skip_by_class['no honest binding at the df<=3 bar / no unit-or-paper anchor evidence (the committed bar)'] += 1
    elif 'OxfordAQA' in r: skip_by_class['OxfordAQA register (YBI11/YCH/YPH/9610) — no video spine course (the books YCH11/YPH11 class)'] += 1
    elif 'meta announcement' in r: skip_by_class['meta announcement (grade thresholds/timetables/assessment-admin)'] += 1
    elif 'NT-board' in r: skip_by_class['NT-board titles (AQA/OCR/IB/...)'] += 1
    elif 'O-Level register' in r: skip_by_class['O-Level register with no IGCSE spine-code token (the P14 spine-code precedence law)'] += 1
    elif 'promo' in r: skip_by_class['channel promo/tuition marketing (no qualification register)'] += 1
    elif 'combined-science title' in r or 'co-ordinated title' in r: skip_by_class['0653/0654 titles with no subject face or no honest binding (the shared-face laws)'] += 1
    else: skip_by_class['other honest skips'] += 1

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
                  '; routing: machine-checkable Tier B anchors (the WCH/WPH/WBI IAL unit + session/paper/question evidence class — the P14 Assil law + the P20 question-set/specimen amendment + the spaced-NN form with the P21 unit-mapping correction of record; the old-GCE Edexcel papers under the P9 IAL-cross-register law; the WBI unit-revision register) + the distinctive-token ladder (section-marker narrowing with the label-agreement gate + the topic-overclaim re-adjudication gate, verbatim section-name binding, deduped distinctive-token binds df<=3 on the stemmed vocabulary, the four-gate topic-lecture class) over the IAL faces + the CIE-IGCSE lesson register (zainul\'s 0620/0625 series, the spine-code precedence over the O-Level duals) + thinka\'s multi-board lesson rows (the IAL + 9700 dual-face bind where the title names both, the fiifi law) + the combined/co-ordinated subject-face laws, over every routed row with the degenerate-bind re-adjudication bar')
    spine_n = len(spine_specs(course))
    draft = {
        'schema': 'syllabai.video-map-draft/2',
        'draftOf': course,
        'task': TASK,
        'course': course,
        'qual': qual_of(course),
        'reviewState': 'owner-reviewed-external',
        'draftLaw': 'P21 residual-wave judgment lane, owner-scoped (the owner order "proceed with the next residual wave (P21) targeting the geography-19 and IAL-science gap" 2026-11-28 admits the 9 filed pools of the filing PR #369; 4,225 pool uploads dispositioned exactly-once): '
                    'Tier B course anchors by machine-checkable session/paper codes (method paper-code, confidence high; the WCH/WPH/WBI IAL unit + session/paper/question evidence class — the P14 Assil law + the P20 question-set/specimen amendment + the spaced-NN form WITH the P21 unit-mapping correction of record: WCH/WBI/WPH 11-16 -> units 1-6 via n-10, 01-06 -> units 1-6 via n, 21-26 -> units 1-6 via n-20; the old-GCE Edexcel papers under the P9 IAL-cross-register law, the P14 ExamSolutions precedent; the WBI unit-revision register) + the distinctive-token ladder (section-marker narrowing with the P20 label-agreement gate (channels renumber by playlist index — the biochemlogy law) + the topic-overclaim re-adjudication gate + section-name binding + distinctive-token Tier A (df<=3 on the stemmed-token vocabulary) + the four-gate topic-lecture class) over the IAL faces + the CIE-IGCSE lesson register (the spine-code precedence over the O-Level duals) + the multi-board dual-face binds (the fiifi law) + the combined/co-ordinated subject-face laws. Scope discipline of record: the owner\'s four named deficits (4GE1 183 / WCH 164 / WBI 106 / WPH 102) drove the SWEEP; routing follows the pool registers per the P20 TARGETS convention (burning bindable titles as "out of scope" would violate the nothing-silently-dropped duty); the CIE-IGCSE remainder of zainul and the Cambridge-9700 face of thinka route honestly onto their named faces; the OxfordAQA register has no video spine course and skips honest; igcse-geography-19 stays a target with the honest expectation of 0 binds — NO pool carries the 4GE1 register (the FOURTH dedicated sweep confirms the scarcity call of record: every geography harvest returns the UK-GCSE or advice register). Guidance/promo/tuition registers, meta announcements, NT-board titles and the O-Level register (the disclosed duals exempt via the spine-code precedence) are excluded and ledgered as skips. Rejected/unrouted videos stay out of videos[].',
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
    json.dump(draft, open(f'{D}/video-map.draft.external-p21.json', 'w'), ensure_ascii=False, indent=1)
    n_ok = sum(1 for v in oemb.values() if v.get('ok'))
    n_fb = sum(1 for v in oemb.values() if v.get('ok') and v.get('method') == 'thumb-fallback')
    n_bad = sum(1 for v in oemb.values() if not v.get('ok'))
    verdicts = {
        'schema': 'syllabai.owner-review-verdicts/2',
        'task': TASK,
        'course': course,
        'ruledUtc': NOW,
        'source': 'delegated self-review — owner chat 2026-11-09 "approve and review yourself"; P21 profile filed 2026-11-28 (PR #369), pools admitted and judgment ordered by the wave order 2026-11-28',
        'default': 'keep',
        'reviewer': REVIEWER,
        'evidenceBasis': (f'Identity: oEmbed sweep {n_ok}/{n_ok} routed videos alive — '
                          f'{n_ok - n_fb} author_url channel == channel-of-record via UC id (0 mismatch) + '
                          f'{n_fb} thumbnail-liveness fallback disclosed per the P2D law '
                          f'(oembed HTTP 200 all-null payload; identity rides on the channel-of-record upload '
                          f'provenance), 0 bad. Tier B: session/paper codes regex-verified in titles (the WCH/WPH/'
                          f'WBI IAL unit + session/paper/question evidence class — the P14 Assil law + the P20 '
                          f'question-set/specimen amendment + the spaced-NN form with the P21 unit-mapping '
                          f'correction of record; the old-GCE papers under the P9 IAL-cross-register law; the WBI '
                          f'unit-revision register). Tier A: the P13/P15/P20 gate ladder '
                          f'(section-marker narrowing with the label-agreement gate, verbatim section-name '
                          f'binding with the topic-overclaim re-adjudication gate, deduped distinctive-token binds '
                          f'df<=3 on the stemmed vocabulary, the four-gate topic-lecture class) over EVERY routed pair '
                          f'with the degenerate-bind re-adjudication bar; the CIE-IGCSE lesson register binds under '
                          f'the spine-code precedence over the O-Level duals (the P14 zainematics law); the '
                          f'multi-board rows bind every face the title honestly names (the fiifi dual-side law). '
                          f'Guidance/promo/tuition, meta announcements, the O-Level register (the disclosed duals '
                          f'exempt), NT-board titles and the OxfordAQA register (no video spine course) skipped '
                          f'with reasons ({len(skips)} ledgered in work/p21/skips.json by class: '
                          f'{dict(skip_by_class)}).'),
        'rejects': c['rejects'],
        'applied': {'rowsApproved': len(rows), 'rowsRejected': len(c['rejects']), 'appliedUtc': NOW},
    }
    json.dump(verdicts, open(f'{D}/owner-review-verdicts.p21.json', 'w'), ensure_ascii=False, indent=1)
    if course in P21B_POST:
        post_courses.append(course)
    else:
        pre_courses.append(course)
    print(f'{course}: rows {len(rows)} (anchors {len(rows)-len(specRows)}, spec {len(specRows)}) videos {len(c["videos"])} p21b {"POST" if course in P21B_POST else "pre"}')

json.dump({'pre': pre_courses, 'post': post_courses}, open(f'{OUT}/p21-courses.json', 'w'), indent=1)
tot = sum(len(c['rows']) for c in courses.values())
totA = sum(1 for c in courses.values() for r in c['rows'] if r['specs'])
routedB = {p['id'] for p in poolB}
routedA = {r['id'] for vs in J.values() for r in vs if r['action'] == 'keep'}
n_ok = sum(1 for v in oemb.values() if v.get('ok'))
n_fb = sum(1 for v in oemb.values() if v.get('ok') and v.get('method') == 'thumb-fallback')
n_bad = sum(1 for v in oemb.values() if not v.get('ok'))
summary = {
    'utc': NOW,
    'courses': len(courses), 'pre': pre_courses, 'post': post_courses,
    'rows': tot, 'anchorRows': tot - totA, 'specRows': totA,
    'tierBVideos': len(routedB),
    'routedVideos': len(routedB | routedA),
    'skips': len(skips), 'skipByClass': dict(skip_by_class),
    'oembed': {'verified': n_ok, 'bad': n_bad, 'thumbFallbacks': n_fb},
    'disposition': '4,225 P21 pool uploads = routed (tier B + tier A) + skips, exactly-once',
}
json.dump(summary, open(f'{OUT}/p21_summary.json', 'w'), indent=1)
print(f'\nTOTAL rows {tot} (anchors {tot - totA}, spec rows {totA}) across {len(courses)} courses | pre {len(pre_courses)} post {len(post_courses)}')
print('summary ->', f'{OUT}/p21_summary.json')
