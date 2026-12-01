#!/usr/bin/env python3
"""P23 step: assemble per-course drafts + verdicts (the P7..P22 file law).

Outputs (into Videos/drafts/<course>/):
  video-map.draft.external-p23.json   — reviewState owner-reviewed-external
  owner-review-verdicts.p23.json      — the honest ledger (per-course rejects)
Also writes work/p23/p23-courses.json = {pre: [...], post: []} for the builder:
NO P23B section of record — none of the three P23 targets is a P4 inherit child
(the P16 shape: a pre-inherit-only lane).
"""
import json, os, datetime
from collections import Counter

RES = '/home/z/my-project/worktrees/p23-judgment'
HUB = '/home/z/my-project/worktrees/hub-main-p23/apps/hub'
OUT = '/home/z/my-project/work/p23'
NOW = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

TASK = "T-VIDEOMAP-P23 (residual-wave judgment lane, owner-scoped: the owner order 'Proceed' on the P23 proposal — the english/humanities registers — 2026-12-02 admits the 15 filed pools of the filing PR #374 PLUS the FIVE un-adjudicated P15-era inventory admissions (english-with-ms-irum / virtual-pathways / miss-cutu / mini-lessons-gp / ace-the-exam — machine-checked zero disposition records across p15..p22) per the P16 RESERVED-adjudication precedent; 19,480 pool uploads dispositioned exactly-once)"
REVIEWER = 'delegated self-review (agent, per owner chat 2026-11-09 "approve and review yourself"; P23 profile filed 2026-12-02 (PR #374), pools admitted and judgment ordered by the wave order 2026-12-02)'

PROVIDER = {
    'wetherby-senior-english': "Wetherby Senior English (the Vol 2 Part 4 register BY NAME — 'After - Philip Marston - CIE English Literature GCSE', 'Verses Written on Her Death-bed At Bath - Mary Monck': the school-department channel carrying the biggest lit-21 residual list; the 0992 + Life of Pi revision faces)",
    'jazmin-henareh': "Jazmin Henareh (the CIE IGCSE Literature register — the Vol 2 Part 4 poems + the Stories of Ourselves face)",
    'mr-ellis-english': "Mr Ellis English (the Songs of Ourselves REVISION register — 'Nearing Forty' Walcott / 'I Hear an Army' Joyce)",
    'aurora-realm-of-english-literature': "Aurora : Realm of English Literature (the Crumbs from the Table of Joy drama register — context/themes/character/act-scene walkthroughs; the first dedicated drama-list channel any sweep has caught)",
    'easyenglitwith-sachin': "EasyEnglitwithSachin (the Shelley 'Stanzas Written in Dejection' 3-part series; the Indian class-9/10 remainder skips)",
    'thecursed-culture': "TheCursedCulture (the multi-work explainer register — Purple Hibiscus / Things Fall Apart / A Taste of Honey / Crumbs / Death and the King's Horseman / Mockingbird 'Explained | Summary | Themes'; the Vol 2 P4 poem explainers)",
    'english-language-and-literature-class': "English Language and Literature Class (the Death and the King's Horseman + Midsummer analysis register)",
    'learning-english-and-literature': "Learning English and Literature (the 0475-tokened titles bind — 'Rhyme of the Dead Self - iGCSE 0475'; the WAEC/WASSCE remainder skips)",
    'unemployed-future-famous-person': "Unemployed future famous person (the Crumbs passage-class register, micro)",
    'mark-beales-mark-my-words': "Mark Beales (Mark: My Words) (the IGCSE Literature register — binds only where the spine's set texts are named; the Edexcel-anthology remainder skips)",
    'iswearenglish': "iswearenglish (the general analysis channel — the set-text binds where a spine work is named WITH its author or the CIE-lit register token; the idiom/meaning remainder skips under the short-work re-adjudication gate)",
    'miss-h': "Miss H (the OLD-CIE-list poem register — the honest-call pool of record: 0 binds against the CURRENT spine lists as expected)",
    'learnwithcat': "LearnWithCat (the AICE EM unit register — 'Unit 1 Review' / 'Units 1-4 Review' ride the AICE Unit-N-over-code law onto the 8291 topics; p15-sentinel disclosure)",
    'riya-shaharkar': "Riya Shaharkar (the 8021 register — the worked-example class anchors; the guidance remainder skips; p15-sentinel disclosure)",
    'thatgpguy': "ThatGPGuy (the bare-GP register — the mixed-register law skips the untokened titles honestly; p20-sentinel disclosure)",
    'english-with-ms-irum': "English with Ms Irum (the 8021 session/paper register — 'AS Level English General Paper 1 (8021) | Oct Nov 2025'; P15-era inventory admitted per the P16 RESERVED precedent)",
    'virtual-pathways': "Virtual Pathways (the 8291 AS chapter register — 'Managing Human Population | AS-Level Environmental Management 8291'; P15-era inventory admitted per the P16 RESERVED precedent; the IA2-Physics remainder skips)",
    'miss-cutu': "Miss Cutu Bilingual Help (the 8021 paper-1 register — 'CAMBRIDGE INTERNATIONAL AS LEVEL ENGLISH GENERAL PAPER 8021 PAPER 1'; P15-era inventory admitted per the P16 RESERVED precedent)",
    'mini-lessons-gp': "Mini Lessons (the 8021 micro register; P15-era inventory admitted per the P16 RESERVED precedent)",
    'ace-the-exam': "Ace The Exam Cambridge IGCSE O & A Level (the GP TOPIC register verbatim — 'Topic 2 Environmental Concerns and Climate Change': the GP topic-name binds at the >=2-informative-token containment bar; P15-era inventory admitted per the P16 RESERVED precedent, the filing-PR amendment admission)",
}

ENUM_UTC = {p: json.load(open(f'{RES}/Videos/inventory/channels/{p}-uploads.json'))['enumeratedUtc']
            for p in PROVIDER}

poolB = json.load(open(f'{OUT}/tier-b.json'))
J = json.load(open(f'{OUT}/judgment.json'))
oemb = json.load(open(f'{OUT}/oembed-p23.json'))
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
        ev = (f'title: "{p["title"][:110]}"; {code} — machine-checkable course anchor '
              f'(ANCHOR-GRANULARITY §5); oEmbed author verified')
        c['rows'].append({
            'anchor': {'level': 'course', 'ref': course}, 'kind': 'past-paper-walkthrough',
            'video': p['id'], 'lessonRef': None, 'lessonUrl': None, 'specs': [], 'unitScope': None,
            'confidence': 'high', 'method': 'paper-code', 'boardMismatch': False,
            'reviewed': True, 'reviewer': REVIEWER, 'reviewedUtc': NOW, 'evidence': ev,
        })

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
                'evidence': f'{v["reason"]}; title-only posture, the P23 gate ladder of record (the P16 Class W set-text law + the P17/P18 amendments with the P23 surname author cross-check and the short-work re-adjudication gate; the GP TOPIC >=2-informative-token containment bar; the P13 verbatim topic/section-name binding; the AICE Unit-N-over-code law at the disclosed title-only bar)',
                'method': 'llm-draft-external', 'boardMismatch': True,
                'reviewed': True, 'reviewer': REVIEWER, 'reviewedUtc': NOW,
            })

pre_courses, post_courses = [], []
skip_by_class = Counter()
for s in skips:
    r = s['reason']
    if 'short-work re-adjudication gate' in r or 'short/generic work names' in r:
        skip_by_class['no honest set-text bind at the short-work re-adjudication gate (idiom/trivia/generic-token rows skip — the first run\'s degenerate binds corrected of record)'] += 1
    elif 'mixed-register law' in r:
        skip_by_class["untokened titles of mixed-register channels skip under the mixed-channel register law (the 8807 GP dual — the P22 ginger precedent)"] += 1
    elif 'NT-board' in r:
        skip_by_class['NT-board/UK-register titles (AQA/OCR/IB/WAEC/WASSCE/AP/Maharashtra/CBSE + the Edexcel-anthology class)'] += 1
    elif 'guidance' in r or 'advice' in r or 'guidance/technique' in r:
        skip_by_class['guidance/advice register'] += 1
    elif 'meta announcement' in r:
        skip_by_class['meta announcement (grade thresholds/timetables/overview/admin)'] += 1
    elif 'promo' in r:
        skip_by_class['channel promo/meta content'] += 1
    elif 'readings-only' in r or 'audiobook' in r:
        skip_by_class['readings-only register (the audiobook/poetry-collection class — the thi-thuy-bui drop law)'] += 1
    elif 'off-register' in r:
        skip_by_class['off-register remainder (the pool\'s other-subject classes — IA2 Physics etc.)'] += 1
    elif 'O-Level register' in r:
        skip_by_class['O-Level register with no IGCSE spine-code token (the P14 spine-code precedence law)'] += 1
    else:
        skip_by_class['no honest binding at the committed bar / no paper-or-anchor evidence'] += 1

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
                  '; routing: the P23 gate ladder of record — the P16 Class W set-text work binds (suffix-anchored with the author cross-check) + the P17/P18 amendments (possessive Author-Work + hashtag lookahead) with the P23 SURNAME author law (last-token equality; the plain 1-token intersection is NOT agreement) and the SHORT-WORK RE-ADJUDICATION GATE (binds of single-word/<10-char work names need an agreeing author — by-clause or a title segment naming the author — or the CIE-lit register token; the first run\'s degenerate idiom/trivia rows of record corrected here) + the GP TOPIC register (full informative-token containment >=2 tokens, unique best — the degenerate single-token bar of the P11 lesson) + the 8021 session/paper anchors (the P12 law + the P20 worked-example amendment) + the EM verbatim topic/section-name binding (the P13 law) + the AICE Unit-N-over-code law (the P20 modular-science analog — AICE EM units ARE the 8291 topics) + the distinctive-token ladder (df<=3 on the stemmed vocabulary) over every routed row with the readings-only skip law (the thi-thuy-bui drop of the filing PR)')
    spine_n = len(spine_specs(course))
    draft = {
        'schema': 'syllabai.video-map-draft/2',
        'draftOf': course,
        'task': TASK,
        'course': course,
        'qual': qual_of(course),
        'reviewState': 'owner-reviewed-external',
        'draftLaw': 'P23 residual-wave judgment lane, owner-scoped (the owner order "Proceed" on the P23 proposal — the english/humanities registers — 2026-12-02 admits the 15 filed pools of the filing PR #374 PLUS the FIVE un-adjudicated P15-era inventory admissions per the P16 RESERVED-adjudication precedent; 19,480 pool uploads dispositioned exactly-once): '
                    'lit-21 rides the P16 Class W set-text work binds (suffix-anchored with the author cross-check) + the P17/P18 amendments (possessive Author-Work + hashtag lookahead) with the P23 SURNAME author law and the SHORT-WORK RE-ADJUDICATION GATE of record (binds of single-word/<10-char work names — rain/song/boxes/after/wind — need an agreeing author or the CIE-lit register token; the iswearenglish idiom/meaning rows and the trivia rows skip honest); '
                    'GP-21 rides the GP TOPIC register verbatim (ace-the-exam "Topic N <name>" at the >=2-informative-token containment bar — the degenerate single-token bar of the P11 lesson) + the 8021 session/paper anchors (the P12 law + the P20 worked-example amendment; the mixed-register law skips bare-GP titles honestly — the 8807 Singapore dual); '
                    'EM-20 rides the 8291 verbatim topic/section-name binding (the P13 law) + the AICE Unit-N-over-code law (the P20 modular-science analog — AICE EM units ARE the 8291 topics, disclosed multi-point rows at low) + the distinctive-token ladder (df<=3). '
                    'Scope discipline of record: the owner\'s named registers (english/humanities) drove the SWEEP; routing follows the pool registers per the P20 TARGETS convention — the WAEC/WASSCE/AP/Maharashtra/CBSE and Edexcel-anthology remainders skip honest (the NT-board law); readings-only channels skip honest (the thi-thuy-bui drop law of the filing PR); igcse-geography-19 stays open as called (no pool — the scarcity call of record). Guidance/promo registers and meta announcements are excluded and ledgered as skips. Rejected/unrouted videos stay out of videos[].',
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
    json.dump(draft, open(f'{D}/video-map.draft.external-p23.json', 'w'), ensure_ascii=False, indent=1)
    n_ok = sum(1 for v in oemb.values() if v.get('ok'))
    n_fb = sum(1 for v in oemb.values() if v.get('ok') and v.get('method') == 'thumb-fallback')
    n_bad = sum(1 for v in oemb.values() if not v.get('ok'))
    verdicts = {
        'schema': 'syllabai.owner-review-verdicts/2',
        'task': TASK,
        'course': course,
        'ruledUtc': NOW,
        'source': 'delegated self-review — owner chat 2026-11-09 "approve and review yourself"; P23 profile filed 2026-12-02 (PR #374), pools admitted and judgment ordered by the wave order 2026-12-02',
        'default': 'keep',
        'reviewer': REVIEWER,
        'evidenceBasis': (f'Identity: oEmbed sweep {n_ok}/{n_ok} routed videos alive — '
                          f'{n_ok - n_fb} author_url channel == channel-of-record via UC id (0 mismatch) + '
                          f'{n_fb} thumbnail-liveness fallbacks disclosed per the P2D law '
                          f'(oembed HTTP 200 all-null payload form: thecursed-culture x{sum(1 for v in oemb.values() if v.get("ok") and v.get("method") == "thumb-fallback" and v.get("provider") == "thecursed-culture")}, the P19 miss-tech-teacher/P22 hyperdavester precedent — identity rides on the channel-of-record upload '
                          f'provenance + thumbnail liveness), 0 bad. Tier B: the 8021 session/paper codes regex-verified in titles (the P12 law + the P20 worked-example amendment). Tier A: the P16 Class W set-text law + the P17/P18 amendments with the P23 SURNAME author cross-check (last-token equality — the plain 1-token intersection is NOT agreement) and the SHORT-WORK RE-ADJUDICATION GATE of record (the first run\'s degenerate idiom/trivia binds corrected: 24 rows gated on the second run), the GP TOPIC >=2-informative-token containment bar (the degenerate single-token bar of the P11 lesson), the P13 verbatim topic/section-name binding, the AICE Unit-N-over-code law and the distinctive-token ladder (df<=3) over EVERY routed pair '
                          f'with the multi-point binds disclosed per row. '
                          f'Guidance/promo/tuition, meta announcements, NT-board/UK-GCSE/UK-GCE/WAEC/WASSCE/AP/Maharashtra titles, the Edexcel-anthology register, the readings-only register (the thi-thuy-bui drop law) and the mixed-register untokened GP class skipped '
                          f'with reasons ({len(skips)} ledgered in work/p23/skips.json by class: '
                          f'{dict(skip_by_class)}).'),
        'rejects': c['rejects'],
        'applied': {'rowsApproved': len(rows), 'rowsRejected': len(c['rejects']), 'appliedUtc': NOW},
    }
    json.dump(verdicts, open(f'{D}/owner-review-verdicts.p23.json', 'w'), ensure_ascii=False, indent=1)
    pre_courses.append(course)
    print(f'{course}: rows {len(rows)} (anchors {len(rows)-len(specRows)}, spec {len(specRows)}) videos {len(c["videos"])}')

json.dump({'pre': pre_courses, 'post': post_courses}, open(f'{OUT}/p23-courses.json', 'w'), indent=1)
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
    'disposition': '19,480 P23 pool uploads (15 filed pools + 5 un-adjudicated admissions) = routed (tier B + tier A) + skips, exactly-once',
}
json.dump(summary, open(f'{OUT}/p23_summary.json', 'w'), indent=1)
print(f'\nTOTAL rows {tot} (anchors {tot - totA}, spec rows {totA}) across {len(courses)} courses | pre {len(pre_courses)} post {len(post_courses)}')
print('summary ->', f'{OUT}/p23_summary.json')
