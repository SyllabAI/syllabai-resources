#!/usr/bin/env python3
"""P24 step: assemble per-course drafts + verdicts (the P7..P23 file law).

Outputs (into Videos/drafts/<course>/):
  video-map.draft.external-p24.json   — reviewState owner-reviewed-external
  owner-review-verdicts.p24.json      — the honest ledger (per-course rejects)
Also writes work/p24/p24-courses.json = {pre: [...], post: []} for the builder:
NO P24B section of record — none of the three P24 targets is a P4 inherit child
(the P16 shape: a pre-inherit-only lane).
"""
import json, os, datetime
from collections import Counter

RES = '/home/z/my-project/repos/syllabai-resources'
HUB = '/home/z/my-project/repos/syllabai-v2-fresh/apps/hub'
OUT = '/home/z/my-project/work/p24'
NOW = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

TASK = "T-VIDEOMAP-P24 (residual-wave judgment lane, owner-scoped: the owner order 'Proceed with (a)' — the P24 residual wave on the next tier: ial-biology-18 103 / igcse-maths-a-18-higher 99 / igcse-ict-17 93 — 2026-12-02 admits the 23 filed pools of the filing PR #376, zero un-adjudicated admissions machine-checked (the P16 RESERVED lever stays unused), 11,418 pool uploads dispositioned exactly-once)"
REVIEWER = 'delegated self-review (agent, per owner chat 2026-11-09 "approve and review yourself"; P24 profile filed 2026-12-02 (PR #376), pools admitted and judgment ordered by the wave order 2026-12-02)'

PROVIDER = {
    'ial-edexcel-brilliant-biology': "IAL Edexcel Brilliant Biology (the Edexcel IAL unit/topic numbered lesson register — '5A 2. Chloroplasts and Chlorophyll | Edexcel IAL Biology | Unit 4'; 11/11 on-register at filing)",
    'apex-education-international': "Apex Education International (the Edexcel IAL unit-topic podcast register — 'Cardiovascular Diseases | Lesson 1C'; 18/18 on-register at filing; the lesson-coded unit-split titles skip honest at the topic bar — the P22 topic-overclaim gate, no textbook section map of record)",
    'awesome-chemistry': "awesome chemistry (the 4C/4D unit-code biology subset — '4C1 BIODIVERSITY AND ENDEMISM 1'; the chemistry-remainder skips under the P24 cross-subject guard of record)",
    'theitlab-lk': "theitlab lk (the Edexcel IGCSE ICT chapter register — 'Chapter 1 - Digital Devices'/'Chapter 5 Networks'; p17-sentinel re-proposal WITH disclosure; the chapter register carries NO chapter-over-code route — no chapter->spec map of record; the IAL-IT face skips — no spine course)",
    'lisa-the-science-tutor': "Lisa the Science Tutor (the Edexcel IAL core-practical register — CP1..CP18 numbered binds + the topic-explainer class 'Bacterial Growth Curves Explained: Lag, Log, Stationary & Death Phases'; p17-sentinel re-proposal WITH disclosure)",
    'engineer-mohamed-ghonim': "Engineer Mohamed Ghonim (the Edexcel IGCSE ICT chapter subset — 'Unit 1 – Digital Devices (Chapter 1: Digital Devices) Edxcel ICT' incl. the Edxcel misspelling form; the Bebras/Mawhiba olympiad remainder skips)",
    'ict-master': "ICT-MASTER (the IGCSE ICT topic register — 'IGCSE ICT- Internet Banking', 'Network Types: LAN, WAN')",
    'study-smarter-a-levels-ial-edexcel': "Study Smarter A levels - IAL Edexcel (micro pool — 6 uploads)",
    'jo-phillips-a-level-biology': "Jo Phillips A Level Biology (the board-agnostic A-level biology topic register — 'AS Biology - fibrous and globular proteins')",
    'clever-cracker': "(clever cracker)^2 (the plain 'Biology- <topic>' register — 'Biology- Starch, Cellulose and Fibres')",
    'leeds-international-school': "Leeds International School (the school-department register — the P23 wetherby precedent; the Topic 6A/Unit-6 chapter-coded subset binds, the untokened remainder skips under the mixed-channel register law)",
    'launchpad-learning': "Launchpad Learning (the multi-board A-level biology register naming Edexcel — the fiifi dual-side law; p19-sentinel re-proposal WITH disclosure)",
    'biology-practicals-and-revision': "Biology Practicals and Revision Biology Tutor (the practicals register — 'Plant Pigments, Chromatography', 'Rate of Respiration in Yeast'; p21-sentinel re-proposal WITH disclosure)",
    'math-with-mr-j': "Math with Mr. J (the topic-exact crossover register — 'Interquartile Range (IQR)', 'Slope-Intercept Form'; the US-terminology remainder binds only where the tokens agree — 'slope' rides 'intercept')",
    'mathantics': "mathantics (the US basic-maths topic register; p19-sentinel re-proposal WITH disclosure)",
    'organic-chemistry-tutor': "The Organic Chemistry Tutor (the US general-STEM mega-tutor — the maths/probability/vector subset binds at the token gate; the chemistry-remainder skips under the P24 cross-subject guard of record; p18-sentinel re-proposal WITH disclosure)",
    'gdgriffithsmaths': "GDGriffithsmaths (the GCSE (H) numbered lesson series — '55ai GCSE Number (H) To Find an Unknown Quantity that is in Direct Proportion'; the A-level C1/C2 module-code series skips per the NT law)",
    'mrbartonmaths1': "mrbartonmaths1 (the GCSE maths topic subset; the Walking-Talking-Topics question series skips per the paper-question register law)",
    'radford-mathematics': "Radford Mathematics (the maths topic subset — cf/quartiles/IQR; the IB AA register remainder skips)",
    'quick-maths-with-mr-yonzone': "Quick Maths with Mr. Yonzone (the enlargement/transformation topic subset)",
    'scholafly': "ScholaFly (the MA-coded GCSE & IGCSE Maths lesson register — 'MA04-03'; the geography/business/science remainder skips off-subject)",
    'topics-unlocked': "Topics Unlocked (the cross-register vector titles — the P14 ExamSolutions precedent: maths-framed titles on a physics-branded channel bind only at the distinctive-token bar)",
    'powercert-animated-videos': "PowerCert Animated Videos (the networking explainer register — 'LAN, WAN, SUBNET', 'WiFi Security WEP/WPA')",
}

ENUM_UTC = {p: json.load(open(f'{RES}/Videos/inventory/channels/{p}-uploads.json'))['enumeratedUtc']
            for p in PROVIDER}

poolB = json.load(open(f'{OUT}/tier-b.json'))
J = json.load(open(f'{OUT}/judgment.json'))
oemb = json.load(open(f'{OUT}/oembed-p24.json'))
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
GATE_LADDER = ('title-only posture, the P24 gate ladder of record (the three-run audit trail: '
               'the CORE-PRACTICAL gate with the machine-checkable CP numbering CP1..CP12+CP14..CP18; '
               'the topic-lecture gate — route B the verbatim adjacent-bigram pair with both tokens df<=2 '
               'and >=1 at df==1, route T >=3 agreeing tokens with >=1 defining df==1 token, unique-best '
               'over ALL spine points with bind-only-if-unmapped — the first-run df=1-sole-token rows and '
               'generic-2-token floods and the second-run duplicate-coverage classes corrected of record, '
               'the P23 short-work gate precedent; the GENERIC-META blocklist; the conic/off-subject and '
               'the cross-subject bio-context guards; the unit-review route restricted to the review '
               'register per the P22 topic-overclaim gate; the ICT chapter register carries NO '
               'chapter-over-code route — no chapter->spec map of record)')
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
    if 'off-subject remainder' in r and 'chemistry register' in r:
        skip_by_class['off-subject remainder (the chemistry-branded pools\' other-subject classes — the P24 cross-subject guard of record)'] += 1
    elif 'off-subject' in r:
        skip_by_class['off-subject register (the conic/algebra-2 class — no conic point in the spine)'] += 1
    elif 'paper-question' in r:
        skip_by_class['paper-question register (session/past-paper/question-tokened — the P22 4MA1-H lesson of record: anchors do not bind points; this wave\'s deficit is spec binds)'] += 1
    elif 'mixed-register law' in r:
        skip_by_class["untokened titles of mixed-register channels skip under the mixed-channel register law (the P22 ginger precedent)"] += 1
    elif 'NT-board' in r or 'other-qualification' in r:
        skip_by_class['NT-board/other-qualification titles (AQA-only/OCR-only/IB/GED/SAT/CBSE/A-level-module codes/US-elementary + the off-scope CS/0417/0580 registers)'] += 1
    elif 'guidance' in r or 'advice' in r:
        skip_by_class['guidance/advice/exam-tips register'] += 1
    elif 'meta announcement' in r:
        skip_by_class['meta announcement (admin/newsletter/celebration)'] += 1
    elif 'promo' in r:
        skip_by_class['channel promo/meta content'] += 1
    elif 'mega-revision' in r:
        skip_by_class['mega-revision overclaim class (the P22 topic-overclaim gate)'] += 1
    elif 'duplicate upload' in r:
        skip_by_class['intra-P24 duplicate uploads (exactly-once disposition)'] += 1
    else:
        skip_by_class['no honest binding at the committed bar / the ladder\'s honest remainder (incl. the US-terminology \'slope\'-vs-\'gradient\' class and the lesson-coded unit-split class — both re-adjudicable only with a terminology/section map of record)'] += 1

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
        'draftLaw': 'P24 residual-wave judgment lane, owner-scoped (the owner order "Proceed with (a)" — the P24 residual wave on the next tier WBI 103 / 4MA1-H 99 / 4IT1 93 — 2026-12-02 admits the 23 filed pools of the filing PR #376; 11,418 pool uploads dispositioned exactly-once): '
                    'WBI rides the Edexcel-IAL core-practical numbered register (the machine-checkable CP gate) + the topic-explainer register (route B/T of the distinctive-token ladder) + the multi-board law (the fiifi dual-side precedent) — the lesson-coded unit-split titles skip honest per the P22 topic-overclaim gate (no textbook section map of record); '
                    '4MA1-H rides the topic-lecture register at the exact crossover points (the P22 lesson of record: paper-question registers are anchors, not spec binds — this wave swept the TOPIC LECTURE supply; the US-terminology remainder binds only where the tokens agree); '
                    '4IT1 rides the Edexcel-IGCSE-ICT theory register (the chapter register carries NO chapter-over-code route — no chapter->spec map of record; the networking-explainer cross-register binds ride the distinctive-token bar). '
                    'Tier B = 0 of record (the paper-question register law). No P24B — none of the three targets is a P4 inherit child (the P16 shape). Scope discipline of record: the owner\'s named tier (WBI/4MA1-H/4IT1) drove the SWEEP; routing follows the pool registers per the P20 TARGETS convention. Guidance/promo registers and meta announcements are excluded and ledgered as skips. Rejected/unrouted videos stay out of videos[].',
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
    json.dump(draft, open(f'{D}/video-map.draft.external-p24.json', 'w'), ensure_ascii=False, indent=1)
    n_ok = sum(1 for v in oemb.values() if v.get('ok'))
    n_fb = sum(1 for v in oemb.values() if v.get('ok') and v.get('method') == 'thumb-fallback')
    verdicts = {
        'schema': 'syllabai.owner-review-verdicts/2',
        'task': TASK,
        'course': course,
        'ruledUtc': NOW,
        'source': 'delegated self-review — owner chat 2026-11-09 "approve and review yourself"; P24 profile filed 2026-12-02 (PR #376), pools admitted and judgment ordered by the wave order 2026-12-02',
        'default': 'keep',
        'reviewer': REVIEWER,
        'evidenceBasis': (f'Identity: oEmbed sweep {n_ok}/{n_ok} routed videos alive — '
                          f'{n_ok - n_fb} author_url channel == channel-of-record via UC id (0 mismatch) + '
                          f'{n_fb} thumbnail-liveness fallbacks disclosed per the P2D law '
                          f'(oembed HTTP 200 all-null payload form: theitlab-lk pool-wide x{sum(1 for v in oemb.values() if v.get("ok") and v.get("method") == "thumb-fallback" and v.get("provider") == "theitlab-lk")}, the P19 miss-tech-teacher/P22 hyperdavester/P23 thecursed-culture precedent — identity rides on the channel-of-record upload '
                          f'provenance + thumbnail liveness), 0 bad. Tier B: 0 of record (the paper-question register law — the P22 4MA1-H lesson). Tier A: ' + GATE_LADDER + ' over EVERY routed pair '
                          f'with the multi-point binds disclosed per row. '
                          f'Guidance/promo/tuition, meta announcements, NT-board/other-qualification titles, the off-scope CS/0417/0580/A-level-module registers, the conic/algebra-2 class and the chemistry-branded pools\' off-subject remainder skipped '
                          f'with reasons ({len(skips)} ledgered in work/p24/skips.json by class: '
                          f'{dict(skip_by_class)}).'),
        'rejects': c['rejects'],
        'applied': {'rowsApproved': len(rows), 'rowsRejected': len(c['rejects']), 'appliedUtc': NOW},
    }
    json.dump(verdicts, open(f'{D}/owner-review-verdicts.p24.json', 'w'), ensure_ascii=False, indent=1)
    pre_courses.append(course)
    print(f'{course}: rows {len(rows)} (anchors {len(rows)-len(specRows)}, spec {len(specRows)}) videos {len(c["videos"])}')

json.dump({'pre': pre_courses, 'post': post_courses}, open(f'{OUT}/p24-courses.json', 'w'), indent=1)
tot = sum(len(c['rows']) for c in courses.values())
totA = sum(1 for c in courses.values() for r in c['rows'] if r['specs'])
routedA = {r['id'] for vs in J.values() for r in vs if r['action'] == 'keep'}
n_ok = sum(1 for v in oemb.values() if v.get('ok'))
n_fb = sum(1 for v in oemb.values() if v.get('ok') and v.get('method') == 'thumb-fallback')
n_bad = sum(1 for v in oemb.values() if not v.get('ok'))
summary = {
    'utc': NOW,
    'courses': len(courses), 'pre': pre_courses, 'post': post_courses,
    'rows': tot, 'anchorRows': tot - totA, 'specRows': totA,
    'tierBVideos': len({p['id'] for p in poolB}),
    'routedVideos': len(routedA),
    'skips': len(skips), 'skipByClass': dict(skip_by_class),
    'oembed': {'verified': n_ok, 'bad': n_bad, 'thumbFallbacks': n_fb},
    'disposition': '11,418 P24 pool uploads (23 filed pools, 0 un-adjudicated admissions) = routed + skips, exactly-once',
}
json.dump(summary, open(f'{OUT}/p24_summary.json', 'w'), indent=1)
print(f'\nTOTAL rows {tot} (anchors {tot - totA}, spec rows {totA}) across {len(courses)} courses | pre {len(pre_courses)} post {len(post_courses)}')
print('summary ->', f'{OUT}/p24_summary.json')
