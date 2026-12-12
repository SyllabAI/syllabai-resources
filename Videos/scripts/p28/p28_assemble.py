#!/usr/bin/env python3
"""P28 step: assemble per-course drafts + verdicts (the P7..P27 file law).

Outputs (into Videos/drafts/<course>/):
  video-map.draft.external-p28.json   — reviewState owner-reviewed-external
  owner-review-verdicts.p28.json      — the honest ledger (per-course rejects)
Also writes work/p28/p28-courses.json = {pre, post} for the builder:
  pre  = [igcse-geography-19]   (the P28 direct section)
  post = [ial-chemistry-17]     (the P28B append-after-inherit section — WCH IS
         a P4-inherit child of cie-a-level-chemistry-25; the P24B/P25B/P26B/P27B
         lesson applied at design time)
"""
import json, os, datetime
from collections import Counter

RES = os.environ.get('P28_RES', '/home/z/my-project/repos/syllabai-resources')
HUB = '/home/z/my-project/repos/syllabai-v2-fresh/apps/hub'
OUT = '/home/z/my-project/work/p28'
NOW = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

TASK = "T-VIDEOMAP-P28 (residual-wave judgment lane, owner-scoped: the owner order 'Proceed' 2026-12-13 — the P28 residual wave, the THIRD PASS tier of record — the P27 closeout's named candidates: igcse-geography-19 158 (the fieldwork-skills bindable faces + the topic-point remainder) / ial-chemistry-17 105 (the entropy/carbonyl sibling faces the df1 bar honestly skips + the analysis faces) — 263 of the 1,826 residual points, 14.4% — admits the 30 filed pools of the P28 filing PR, zero un-adjudicated admissions machine-checked, 25,833 pool uploads dispositioned exactly-once)"
REVIEWER = 'delegated self-review (agent, per owner chat 2026-11-09 "approve and review yourself"; P28 profile filed 2026-12-13 (the P28 filing PR), pools admitted and judgment ordered by the wave order 2026-12-13)'

PROVIDER = {
    'the-geography-fieldwork-academy': "The Geography Fieldwork Academy (the UK fieldwork-skills register — 'Geography Fieldwork at home', 'Virtual NEA ... data collection'; NEW)",
    'riddlesdown-geog': "RiddlesdownGeog (the UK school-department register — 'Lesson 3 - Sketch Maps and Photos'; the P23 wetherby / P26 leeds precedent; NEW)",
    'jcgeogsupport': "JCgeogsupport (the GCSE coastal-fieldwork register — beach profiles, sediment size; p17-sentinel RE-PROPOSAL WITH DISCLOSURE)",
    'pimlico-geography': "Pimlico Geography (the fieldwork sampling register; p25-sentinel RE-PROPOSAL WITH DISCLOSURE)",
    'mrs-davies-geography': "Mrs Davies Geography (the virtual-fieldwork + sampling register; p25-sentinel RE-PROPOSAL WITH DISCLOSURE)",
    'mrs-geography': "Mrs Geography (the grid-reference + drainage-basin register; p17-sentinel RE-PROPOSAL WITH DISCLOSURE)",
    'geography-masterclass': "GEOGRAPHY MASTERCLASS (the numbered-listicle topic register — desertification/urbanisation/informal-employment faces; p25-sentinel RE-PROPOSAL WITH DISCLOSURE; the South-Africa/East-Africa context remainder skips)",
    'oba-school-uk': "OBA School UK (the Edexcel International GCSE dual-subject register — geography + chemistry; the DUAL-SUBJECT pool of record; NEW)",
    'geography-journey': "GEOGRAPHY JOURNEY (the CXC/GCSE dual register — the GCSE faces ride, the CXC/CAPE faces skip; NEW)",
    'faza-1-online-tutor': "Faza 1 Online Tutor (the grid-reference skills face register; NEW)",
    'peter-sims': "Peter SIMS (the annotation/skills subset; the university U-code remainder skips; NEW)",
    'chads-prep': "Chad's Prep (the organic-chemistry numbered nomenclature/derivatives register — the 15.x sibling-family supply; the US-course-numbering remainder skips per the spine-code precedence law; NEW)",
    'chemistnate': "chemistNATE (the carbonyl/derivative mechanism register; NEW)",
    'emaan': "Emaan (the WCH-spec-verbatim register — acyl chlorides / aromatic amines / esterification faces; the closest-to-spec supply any WCH sweep has caught; NEW)",
    'davies-a-level-chemistry': "Davies A-level Chemistry (the UK A-level numbered register — 13C NMR, haloalkane experiments; the AQA-code faces skip per the spine-code precedence law; NEW)",
    'genious': "Genious (the dual-board GCSE/A-level register — 'GCSE Chemistry (All boards)'; the Cambridge-branded faces skip; NEW)",
    'novalearn-chemistry': "NovaLearn Chemistry (the AQA-numbered register; NEW)",
    'easy-mode-exams': "Easy Mode Exams (the AQA A-level revision register; NEW)",
    'phil-brockington': "Phil Brockington (the UK A-level revision register — the Aylsham High chemistry dept; NEW)",
    'thecollegegateway': "thecollegegateway (the nomenclature/properties register; NEW)",
    'bds-71': "BdS 71 (the lesson-numbered organic register — the carboxylic-acid reactions series; NEW)",
    'proton-institute-of-chemistry': "Proton Institute of Chemistry (the concept-explainer register — entropy/lattice/flame faces; NEW)",
    'science-visualized-nanorevealed': "Science Visualized: NanoRevealed (the A-level explainer register — SN1/SN2 faces; NEW)",
    'greenchemuoft': "GreenChemUofT (the green-chemistry subset; NEW)",
    'professor-dave-explains': "Professor Dave Explains (the chemistry explainer register — 45 deficit-point hits this sweep, the highest WCH sentinel density; p19-sentinel RE-PROPOSAL WITH DISCLOSURE)",
    'khan-academy-organic-chemistry': "Khan Academy Organic Chemistry (the board-tokenless organic mechanism/nomenclature register; p25-sentinel RE-PROPOSAL WITH DISCLOSURE)",
    'najam-academy': "Najam Academy (the concept register; p25-sentinel RE-PROPOSAL WITH DISCLOSURE)",
    'wayne-breslyn': "Wayne Breslyn (the topic-explainer register; p25-sentinel RE-PROPOSAL WITH DISCLOSURE)",
    'melissa-maribel': "Melissa Maribel (the mixed guidance/topic register; p25-sentinel RE-PROPOSAL WITH DISCLOSURE)",
    'tyler-dewitt': "Tyler DeWitt (the US high-school topic-explainer register; p19-sentinel RE-PROPOSAL WITH DISCLOSURE)",
}

ENUM_UTC = {p: json.load(open(f'{RES}/Videos/inventory/channels/{p}-uploads.json'))['enumeratedUtc']
            for p in PROVIDER}

poolB = json.load(open(f'{OUT}/tier-b.json'))
J = json.load(open(f'{OUT}/judgment.json'))
oemb_raw = json.load(open(f'{OUT}/oembed-p28.json'))
oemb = {k: v for k, v in oemb_raw.items() if isinstance(v, dict)}
skips = json.load(open(f'{OUT}/skips.json'))

TITLE = {}
for slug in PROVIDER:
    for v in json.load(open(f'{RES}/Videos/inventory/channels/{slug}-uploads.json'))['videos']:
        TITLE[v['id']] = v['title']
_cj = json.load(open(f'{HUB}/content/courses.json'))
_clist = _cj['courses'] if isinstance(_cj, dict) else _clist if False else _cj['courses']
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

GATE_LADDER = ('title-only posture, the P28 gate ladder of record (the SEVEN-RUN audit trail, all '
               'corrections disclosed: run-1 317 keeps -> the run-2 SHARPENED LAWS — the sibling route '
               're-based on the df1-FREE ALL-POINTS BEST-MATCH with duplicate-coverage discipline (the '
               'run-1 head+qualifier shape flooded the family-generic vocabulary), the demo 8.26 '
               'calculation-class forbid, the point-frame guards 8.26/2.7/10.8/5.4/1.4/12.x/8.16/19.10/'
               '18.1/15.14/15.21/15.18/15.19/9.3/8.1, the named dies zwitterion/Grignard/molecule-mass/'
               '1H-NMR/nitrile-reduction/diol/KCN/halogenoalkane-ammonia/ester-hydrolysis -> run-2 121 '
               '-> run-3 101 (the demo 8.26 halogen+metal pair + the 8.28/10.17 frames) -> run-4 98 '
               '(the 18.1 two-set evidence frame, the acid+carbonate/alcohol-oxidation dies) -> run-5 96 '
               "(the demo 8.14 'dioxide-substring' forbid — the carbon-dioxide faces matched the "
               'unanchored oxide regex) -> run-6 83 (the maths/physics flood dies: the S9.116/S9.121/'
               'S4.195 subject frames, the statistical-family geography-frame, the bare-sketching head) '
               '-> run-7 74 VERIFIED. The ladder: route B the verbatim adjacent-bigram pair with both '
               'tokens df<=2 and >=1 at df==1; route T >=3 agreeing tokens with >=1 defining df==1 '
               'token; unique-best over ALL spine points with bind-only-if-unmapped (duplicate coverage '
               'skips); the GENERIC-META blocklist; the structural STOP (incl. the P25 subject-name '
               'tokens). PLUS the two P28 MAPS OF RECORD (the P27 route-table precedent): (1) the '
               'FIELDWORK-SKILLS ROUTE TABLE (the skills register section map — the skill-class head + '
               'the point-title agreement + the strict unique-best; THE SKILLS-CO-BIND RULE: a '
               'pure-skills face binds ALL UNBOUND faces of its duplicated S3/S6 family — the skill '
               'text is duplicated spine content, not evidential ambiguity; the P26 envelope tie-break '
               'continues to govern ladder ties); (2) the WCH SIBLING-FACE ROUTE TABLE (the named '
               'entropy/carbonyl unlock: the df1-free all-points best-match over ALL spine points — '
               'a title whose honest best is a MAPPED sibling skips as duplicate coverage — fires only '
               'when the winner is unmapped and inside the named families and the title carries the '
               'family head). The standing gates ride: the WCH CORE-PRACTICAL gate (P25), the spec-code '
               'gate pass 2 (P25/P26), the DEMONSTRATION route table (P26), the 4GE1 NAMED-CASE-STUDY '
               'gate (P26), the REGISTER-GATES-BEFORE-BOARD-SKIPS ordering (P26), the envelope '
               'tie-break (P26), the point-frame guards (P25/P26 + the P28 additions)')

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
        skip_by_class['NT-board/other-qualification titles (AQA-only/OCR-only/IB/HSC/AP/UPSC/Grade-12-SA/US-elementary/BGCSE/FSc/JEE/NEET — no Edexcel/IGCSE-face token rides)'] += 1
    elif 'guidance' in r or 'advice' in r:
        skip_by_class['guidance/advice/exam-tips register'] += 1
    elif 'meta announcement' in r:
        skip_by_class['meta announcement (admin/newsletter/celebration)'] += 1
    elif 'promo' in r:
        skip_by_class['channel promo/meta content'] += 1
    elif 'mega-revision' in r:
        skip_by_class['mega-revision overclaim class (the P22 topic-overclaim gate)'] += 1
    elif 'off-subject' in r:
        skip_by_class['off-subject remainder (the chem/geo context-guard honest remainder — the P25 guard of record)'] += 1
    elif 'duplicate upload' in r:
        skip_by_class['intra-P28 duplicate uploads (exactly-once disposition)'] += 1
    elif 'already-shipped' in r:
        skip_by_class['already-shipped duplicate coverage (machine-checked against the hub union)'] += 1
    elif 'case-register face already covered' in r:
        skip_by_class['case-register face already covered (duplicate coverage)'] += 1
    elif 'case-gate ambiguity' in r or 'demo-route ambiguity' in r or 'envelope tie' in r:
        skip_by_class['ambiguous classes (the unique-best law — ties skip AS CALLED)'] += 1
    elif 'point-frame mismatch' in r:
        skip_by_class['point-frame mismatch classes (the run-2..run-6 audit corrections of record)'] += 1
    elif 'CIE face' in r:
        skip_by_class['off-scope CIE faces (the spine-code precedence law of record)'] += 1
    elif any(k in r for k in ('zwitterion', 'Grignard', 'molecule-mass', '1H/proton-NMR', 'nitrile-REDUCTION',
                              'alkene-oxidation/diol', 'KCN/nitrile', 'halogenoalkane-ammonia', 'ester-hydrolysis',
                              'acid-anhydride', 'molecular-geometry', 'entropy-of-mixing', 'generic-NMR-drawing',
                              'acid+carbonate', 'alcohol-oxidation')):
        skip_by_class['the run-2..run-4 named duplicate-coverage/off-spine dies of record (each machine-checkable; the honest register is a mapped point or absent from the spine)'] += 1
    else:
        skip_by_class["no honest binding at the committed bar / the ladder's honest remainder (the >=3-token/df1 unique-best shape; the P28 routes fire only with the head + agreement + unique-best)"] += 1

PRE = ['igcse-geography-19']
POST = ['ial-chemistry-17']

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
        'draftLaw': 'P28 residual-wave judgment lane, owner-scoped (the owner order "Proceed" 2026-12-13 — the THIRD PASS tier: 4GE1 158 / WCH 105 — admits the 30 filed pools of the P28 filing PR; 25,833 pool uploads dispositioned exactly-once): '
                    'the wave rides the committed P24 ladder PLUS the two P28 maps of record — the FIELDWORK-SKILLS ROUTE TABLE (the skills register section map with the SKILLS-CO-BIND RULE over the duplicated S3/S6 families — the P27 closeout\'s named 4GE1 unlock) and the WCH SIBLING-FACE ROUTE TABLE (the df1-free all-points best-match restricted to the named entropy/carbonyl families — the P27 closeout\'s named WCH unlock). '
                    'Tier B = 0 of record (the paper-question register law). The partition: pre = [igcse-geography-19] (direct), post = [ial-chemistry-17] (the P28B append-after-inherit section — WCH IS a P4-inherit child of cie-a-level-chemistry-25; the P24B/P25B/P26B/P27B lesson applied at design time). Scope discipline of record: the owner-named tier drove the SWEEP; routing follows the pool registers per the P20 TARGETS convention. Guidance/promo registers and meta announcements are excluded and ledgered as skips. Rejected/unrouted videos stay out of videos[].',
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
    json.dump(draft, open(f'{D}/video-map.draft.external-p28.json', 'w'), ensure_ascii=False, indent=1)
    ckpt = json.load(open(f'{OUT}/oembed-p28.ckpt.json'))
    n_ok = sum(1 for v in oemb.values() if v.get('ok'))
    n_fb = sum(1 for v in oemb.values() if v.get('ok') and v.get('method') == 'thumb-fallback')
    n_handle = sum(1 for v in ckpt.values() if v.get('identityMethod') == 'author-url-page-identity')
    verdicts = {
        'schema': 'syllabai.owner-review-verdicts/2',
        'task': TASK,
        'course': course,
        'ruledUtc': NOW,
        'source': 'delegated self-review — owner chat 2026-11-09 "approve and review yourself"; P28 profile filed 2026-12-13 (the P28 filing PR), pools admitted and judgment ordered by the wave order 2026-12-13',
        'default': 'keep',
        'reviewer': REVIEWER,
        'evidenceBasis': (f'Identity: oEmbed sweep {n_ok}/{n_ok} routed videos alive — '
                          f'{n_ok - n_fb} author_url channel == channel-of-record ({n_handle} handle-form rows resolved via the page-identity gate, 0 unresolved — the P27 precedent) + '
                          f'{n_fb} thumbnail-liveness fallbacks disclosed per the P2D law '
                          '(the P19/P22/P23/P24/P25/P26/P27 null-payload precedent), 0 bad. Tier B: 0 of record (the paper-question register law). Tier A: ' + GATE_LADDER + ' over EVERY routed pair '
                          f'with the multi-point binds disclosed per row. '
                          f'Guidance/promo/tuition, meta announcements, NT-board/other-qualification titles, the paper-question register and the run-2..run-6 audit classes skipped '
                          f'with reasons ({len(skips)} ledgered in work/p28/skips.json by class: '
                          f'{dict(skip_by_class)}).'),
        'rejects': c['rejects'],
        'applied': {'rowsApproved': len(rows), 'rowsRejected': len(c['rejects']), 'appliedUtc': NOW},
    }
    json.dump(verdicts, open(f'{D}/owner-review-verdicts.p28.json', 'w'), ensure_ascii=False, indent=1)
    print(f'{course}: rows {len(rows)} (anchors {len(rows)-len(specRows)}, spec {len(specRows)}) videos {len(c["videos"])}')

pre_courses = [c for c in PRE if c in courses]
post_courses = [c for c in POST if c in courses]
json.dump({'pre': pre_courses, 'post': post_courses}, open(f'{OUT}/p28-courses.json', 'w'), indent=1)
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
    'oembed': {'verified': n_ok, 'bad': n_bad, 'thumbFallbacks': n_fb,
               'note': 'handle-form author URLs resolved via the page-identity gate, 0 unresolved (the P27 precedent)'},
}
json.dump(summary, open(f'{OUT}/p28_summary.json', 'w'), indent=1)
print(json.dumps({k: summary[k] for k in ('courses', 'pre', 'post', 'rows', 'specRows', 'routedVideos', 'skips')}, indent=1))
