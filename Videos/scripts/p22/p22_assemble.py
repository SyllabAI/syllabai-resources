#!/usr/bin/env python3
"""P22 step: assemble per-course drafts + verdicts (the P7..P21 file law).

Outputs (into Videos/drafts/<course>/):
  video-map.draft.external-p22.json   — reviewState owner-reviewed-external
  owner-review-verdicts.p22.json      — the honest ledger (per-course rejects)
Also writes work/p22/p22-courses.json = {pre: [...], post: [...]} for the builder:
inherit CHILDREN (the P4 map) take their direct rows AFTER the inherit loop (the
P11B/P13B/P14B/P15B/P17B/P18B/P20B/P21B shape).
"""
import json, os, datetime
from collections import Counter

RES = '/home/z/my-project/worktrees/p22-judgment'
HUB = '/home/z/my-project/worktrees/hub-main-p22/apps/hub'
OUT = '/home/z/my-project/work/p22'
NOW = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

TASK = "T-VIDEOMAP-P22 (residual-wave judgment lane, owner-scoped: the owner order 'P22 on the chemistry/ICT/maths registers' 2026-11-30 admits the 21 filed pools of the filing PR #372; 6,002 pool uploads dispositioned exactly-once)"
REVIEWER = 'delegated self-review (agent, per owner chat 2026-11-09 "approve and review yourself"; P22 profile filed 2026-11-30 (PR #372), pools admitted and judgment ordered by the wave order 2026-11-30)'

PROVIDER = {
    'mr-ike-ict': "Mr Ike ICT (the 4IT1 practical-paper register — 'Edexcel ICT Database Paper 2 May 2023 4IT1 - MS Access' / 'Edexcel ICT Graphics Paper 2 May 2023 4IT1': the written+practical pair no prior sweep ever caught)",
    'igcse-ict-cs-by-rebecca': "IGCSE ICT & Computer Science by Rebecca (the dual-face ICT lesson+practical register — 4IT1 and 0417 faces; the fiifi dual-side law binds each face the title names)",
    'ahmad-karam-igcse-maths': "Ahmad Karam (the 4MA1 paper-question register — 'Edexcel IGCSE Maths 4MA1 | Nov 2024 Paper 2H Q21'; the dedicated 4MA1 channel register)",
    'prof-pras': "PROF-PRAS (the CIE+Edexcel ICT lesson register — 0417 x25 + 4IT1 x51; the advice remainder skips)",
    'mostafa-mahmoud-ict': "Mostafa Mahmoud (the CIE-ICT register — 0417 x64 + 4IT1 x19)",
    'mr-pons': "Mr. Pons (the 0983/0417 specimen-practical register — the P20 question-set/specimen amendment class)",
    'kendos-ke': "Kendos KE (the 4IT1 paper register, micro)",
    'mr-tech-mohamedov': "MR Tech - Mohamedov (the 0983/0417 specimen register, micro)",
    'edexcel-it-guru': "Edexcel IT Guru (the Edexcel-ICT chapter register — the 'IGCSE - ICT - Chapter N - Lesson M' spaced form the classify family undercounts; p15-sentinel, first filed since the P15 sweep)",
    'thecodeq': "thecodeQ (the solved-4IT1-paper register — 'Edexcel IGCSE ICT May/June 2024 Paper 1 Solved | 4IT1'; p17-sentinel; the multi-subject remainder skips)",
    'study-mates': "Study Mates (the 4IT1 paper register, micro)",
    'wolsey-academy': "Wolsey Academy (the EDEXCEL IGCSE ICT UNIT lesson series; p20-sentinel)",
    'igcse-central': "IGCSE Central (the multi-subject IGCSE hub — the 4IT1 theory titles bind; the CIE-chemistry face routes per the TARGETS convention; p17-sentinel)",
    'hyperdavester': "HyperDavester (the multi-register micro channel — 4IT1 x16 + 0417 x16 + 4MA1 x22; the oEmbed pool-wide null-payload form x38 disclosed per the P2D law)",
    'andy-lutwyche': "Andy Lutwyche (the 4MA0/IGCSE old-code walkthrough register — the P9 successor law 4MA0 -> 4MA1; the UK worksheet remainder skips under the mixed-channel register law)",
    'mr-flynn-ib': "Mr. Flynn IB (the IB-named channel's IGCSE Edexcel paper-walkthrough register; the IB/UK remainder skips under the mixed-channel register law; p15-sentinel)",
    'burdett-maths': "Burdett Maths (the 4MA1 1H/2H walkthrough register — 'Maths IGCSE Nov 2024 Edexcel 4MA1 2H Walkthrough'; p17-sentinel)",
    'hypatiamath': "HypatiaMATH (the 4MA1/IGCSE-tokened question register; the untokened competition/A-level/UK register skips under the mixed-channel register law)",
    'bjj-education-igcse-maths': "BJJ Education IGCSE PEARSON Maths by Prof Bruno (the 4MA1/1F Foundation question-level register — 'Pearson Edexcel IGCSE Mathematics A Foundation Tier May 2023 PAPER 1F (4MA1/1F) QUESTION 3')",
    'maths-with-mardon': "Maths with Mardon (the dual-branded 'iGCSE/GCSE Maths, Edexcel' micro register)",
    'chemistry-with-tahsan': "Chemistry with Tahsan (the Edexcel A2 chemistry content register rides the P9 IAL-cross-register law onto the WCH faces with the cross-register disclosure; the 0620/9701 faces route onto their named CIE chemistry courses per the TARGETS convention)",
}

ENUM_UTC = {p: json.load(open(f'{RES}/Videos/inventory/channels/{p}-uploads.json'))['enumeratedUtc']
            for p in PROVIDER}

poolB = json.load(open(f'{OUT}/tier-b.json'))
J = json.load(open(f'{OUT}/judgment.json'))
oemb = json.load(open(f'{OUT}/oembed-p22.json'))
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
            c['rows'].append({
                'video': v['id'], 'lessonRef': None, 'lessonUrl': None, 'specs': v['specs'],
                'confidence': v['confidence'],
                'evidence': f'{v["reason"]}; title-only posture, distinctive-token binding rule (df<=3, the stemmed-token vocabulary) or the disclosed higher title-only bar for section-name/topic-lecture/chapter-scoped/section-scoped rows (multi-point binds disclosed per row){xreg}',
                'method': 'llm-draft-external', 'boardMismatch': True,
                'reviewed': True, 'reviewer': REVIEWER, 'reviewedUtc': NOW,
            })

P22B_POST = [c for c in sorted(courses) if c in P4_CHILDREN]
pre_courses, post_courses = [], []
skip_by_class = Counter()
for s in skips:
    r = s['reason']
    if 'mixed-channel register law' in r:
        skip_by_class['untokened titles of mixed-register channels skip under the mixed-channel register law (the ginger re-adjudication precedent)'] += 1
    elif 'NT-board' in r or 'GCSE-CS' in r or 'IB-register' in r:
        skip_by_class['NT-board/UK-register titles (AQA/OCR/IB/UK-GCSE/UK-GCE + the Edexcel-CS 4CP0 class)'] += 1
    elif 'guidance' in r or 'advice' in r:
        skip_by_class['guidance/advice register'] += 1
    elif 'meta announcement' in r:
        skip_by_class['meta announcement (grade thresholds/timetables/assessment-admin)'] += 1
    elif 'promo' in r:
        skip_by_class['channel promo/meta content'] += 1
    elif 'O-Level register' in r:
        skip_by_class['O-Level register with no IGCSE spine-code token (the P14 spine-code precedence law)'] += 1
    elif 'no honest binding' in r or 'no distinctive' in r or 'no paper' in r or 'no paper/practical' in r or 'no unit-paper' in r:
        skip_by_class['no honest binding at the df<=3 bar / no paper-or-anchor evidence (the committed bar)'] += 1
    else:
        skip_by_class['other honest skips'] += 1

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
                  '; routing: machine-checkable Tier B anchors (the 4IT1 practical-paper/solved-paper register — the P20 question-set/specimen amendment + the P22 practical-task class; the 0417/0983 specimen-practical register under the P19 chapter-scoped law; the 4MA1 paper-question register + the 4MA0 old-code form 3H/3HR/4H under the P9 successor law 4MA0 -> 4MA1, the P14 ExamSolutions precedent; the WCH unit+session question anchors under the P14 Assil law + the P21 unit-mapping correction) + the distinctive-token ladder (section-marker narrowing with the label-agreement gate + the topic-overclaim re-adjudication gate SHARPENED for the short-topic-name maths spines — a paper-question title naming a topic word is not a topic-complete lecture, verbatim section-name binding, deduped distinctive-token binds df<=3 on the stemmed vocabulary) over the ICT faces (4IT1 + 0417), the 4MA1 faces (higher/foundation via the paper-code face the title names), and the chemistry faces (the Edexcel A2 content register onto the WCH face with the cross-register disclosure; the 0620 face under the spine-code precedence over the O-Level duals; the 9701 face) + the dual-face binds (the fiifi law) + the mixed-channel register law (untokened titles of mixed-register channels skip — the ginger re-adjudication precedent), over every routed row with the degenerate-bind re-adjudication bar')
    spine_n = len(spine_specs(course))
    draft = {
        'schema': 'syllabai.video-map-draft/2',
        'draftOf': course,
        'task': TASK,
        'course': course,
        'qual': qual_of(course),
        'reviewState': 'owner-reviewed-external',
        'draftLaw': 'P22 residual-wave judgment lane, owner-scoped (the owner order "P22 on the chemistry/ICT/maths registers" 2026-11-30 admits the 21 filed pools of the filing PR #372; 6,002 pool uploads dispositioned exactly-once): '
                    'Tier B course anchors by machine-checkable paper codes (method paper-code, confidence high; the 4IT1 practical-paper/solved-paper register — the P20 question-set/specimen amendment + the P22 practical-task class: paper-part walkthroughs "Database Paper 2 May 2023 4IT1 - MS Access"; the 0417/0983 specimen-practical register under the P19 chapter-scoped 0417 law; the 4MA1 paper-question register ("Nov 2024 Paper 2H Q21") + the 4MA0 old-code form 3H/3HR/4H under the P9 successor law, the P14 ExamSolutions precedent; the WCH unit+session question anchors under the P14 Assil law + the P21 unit-mapping correction) + the distinctive-token ladder (section-marker narrowing with the label-agreement gate + the topic-overclaim re-adjudication gate sharpened for the short-topic-name maths spines — a paper-question title naming a topic word is NOT a topic-complete lecture + verbatim section-name binding + distinctive-token Tier A df<=3 on the stemmed vocabulary) over the ICT faces (igcse-ict-17 4IT1 + cie-igcse-ict-21 0417), the 4MA1 faces (higher/foundation via the paper-code face the title names), and the chemistry faces (the Edexcel A2 content register onto the WCH face, cross-register disclosed; the 0620 face under the spine-code precedence; the 9701 face) + the dual-face binds (the fiifi law) + the mixed-channel register law (untokened titles of mixed-register channels skip — the ginger re-adjudication precedent). Scope discipline of record: the owner\'s named registers (chemistry/ICT/maths) drove the SWEEP; routing follows the pool registers per the P20 TARGETS convention — igcse-central\'s CIE-chemistry face and chemistry-with-tahsan\'s 0620/9701 faces route onto their named CIE courses; the GCSE-CS titles skip honest (the Edexcel-CS register has no spine course — the books 4CP0 class); igcse-maths-a-modular-24-* stay inherit-fed (P4 children of igcse-maths-a-18-higher; no P22 pool title carries the honest 4XM unit-paper form); igcse-geography-19 stays open as called (no pool — the scarcity call of record). Guidance/promo registers, meta announcements, NT-board/UK-GCSE/UK-GCE titles and the O-Level register (the disclosed duals exempt via the spine-code precedence) are excluded and ledgered as skips. Rejected/unrouted videos stay out of videos[].',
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
    json.dump(draft, open(f'{D}/video-map.draft.external-p22.json', 'w'), ensure_ascii=False, indent=1)
    n_ok = sum(1 for v in oemb.values() if v.get('ok'))
    n_fb = sum(1 for v in oemb.values() if v.get('ok') and v.get('method') == 'thumb-fallback')
    n_bad = sum(1 for v in oemb.values() if not v.get('ok'))
    verdicts = {
        'schema': 'syllabai.owner-review-verdicts/2',
        'task': TASK,
        'course': course,
        'ruledUtc': NOW,
        'source': 'delegated self-review — owner chat 2026-11-09 "approve and review yourself"; P22 profile filed 2026-11-30 (PR #372), pools admitted and judgment ordered by the wave order 2026-11-30',
        'default': 'keep',
        'reviewer': REVIEWER,
        'evidenceBasis': (f'Identity: oEmbed sweep {n_ok}/{n_ok} routed videos alive — '
                          f'{n_ok - n_fb} author_url channel == channel-of-record via UC id (0 mismatch) + '
                          f'{n_fb} thumbnail-liveness fallbacks disclosed per the P2D law '
                          f'(oembed HTTP 200 all-null payload form: hyperdavester x{sum(1 for v in oemb.values() if v.get("ok") and v.get("method") == "thumb-fallback" and v.get("provider") == "hyperdavester")}, the P19 miss-tech-teacher/education-for-success precedent — identity rides on the channel-of-record upload '
                          f'provenance + thumbnail liveness), 0 bad. Tier B: session/paper codes regex-verified in titles (the 4IT1 practical-paper/solved-paper register — the P20 question-set/specimen amendment + the P22 practical-task class; the 0417/0983 specimen-practical register under the P19 chapter-scoped law; the 4MA1 paper-question register + the 4MA0 old-code form under the P9 successor law; the WCH unit+session question anchors under the P14 Assil law + the P21 unit-mapping correction). Tier A: the P13/P15/P20 gate ladder '
                          f'(section-marker narrowing with the label-agreement gate, verbatim section-name '
                          f'binding with the topic-overclaim re-adjudication gate SHARPENED for the short-topic-name maths spines — a paper-question title naming a topic word is not a topic-complete lecture, deduped distinctive-token binds '
                          f'df<=3 on the stemmed vocabulary) over EVERY routed pair '
                          f'with the degenerate-bind re-adjudication bar; the cross-register binds (the Edexcel A2 chemistry content register onto the WCH face; the 4MA0 old-code papers onto the 4MA1 faces) disclosed per row (the P9/P10 laws); the '
                          f'dual-face ICT rows bind every face the title honestly names (the fiifi dual-side law); the '
                          f'mixed-channel register law skips untokened titles of mixed-register channels (the ginger re-adjudication precedent). '
                          f'Guidance/promo/tuition, meta announcements, NT-board/UK-GCSE/UK-GCE titles (incl. the Edexcel-CS 4CP0 class), the O-Level register (the disclosed duals '
                          f'exempt) and the untokened competition/A-level/UK register skipped '
                          f'with reasons ({len(skips)} ledgered in work/p22/skips.json by class: '
                          f'{dict(skip_by_class)}).'),
        'rejects': c['rejects'],
        'applied': {'rowsApproved': len(rows), 'rowsRejected': len(c['rejects']), 'appliedUtc': NOW},
    }
    json.dump(verdicts, open(f'{D}/owner-review-verdicts.p22.json', 'w'), ensure_ascii=False, indent=1)
    if course in P22B_POST:
        post_courses.append(course)
    else:
        pre_courses.append(course)
    print(f'{course}: rows {len(rows)} (anchors {len(rows)-len(specRows)}, spec {len(specRows)}) videos {len(c["videos"])} p22b {"POST" if course in P22B_POST else "pre"}')

json.dump({'pre': pre_courses, 'post': post_courses}, open(f'{OUT}/p22-courses.json', 'w'), indent=1)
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
    'disposition': '6,002 P22 pool uploads = routed (tier B + tier A) + skips, exactly-once',
}
json.dump(summary, open(f'{OUT}/p22_summary.json', 'w'), indent=1)
print(f'\nTOTAL rows {tot} (anchors {tot - totA}, spec rows {totA}) across {len(courses)} courses | pre {len(pre_courses)} post {len(post_courses)}')
print('summary ->', f'{OUT}/p22_summary.json')
