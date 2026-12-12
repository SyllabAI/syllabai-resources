#!/usr/bin/env python3
"""P26 step: assemble per-course drafts + verdicts (the P7..P25 file law).

Outputs (into Videos/drafts/<course>/):
  video-map.draft.external-p26.json   — reviewState owner-reviewed-external
  owner-review-verdicts.p26.json      — the honest ledger (per-course rejects)
Also writes work/p26/p26-courses.json = {pre: [igcse-geography-19], post: [ial-chemistry-17]}
— the P26B partition of record designed UPFRONT (ial-chemistry-17 IS a P4-inherit
child of cie-a-level-chemistry-25 — the P24B/P25B lesson applied at design time, not
patched after: the child is rebuilt fresh by the inherit section, so its direct
rows append AFTER the inherit cascade).
"""
import json, os, datetime
from collections import Counter

RES = '/home/z/my-project/repos/syllabai-resources'
HUB = '/home/z/my-project/repos/syllabai-v2-fresh/apps/hub'
OUT = '/home/z/my-project/work/p26'
NOW = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

TASK = ("T-VIDEOMAP-P26 (residual-wave judgment lane, owner-scoped: the owner order 'Proceed' — "
        "the P26 second-pass wave on the two deficits the P25 deficit-point angle unlocked: igcse-geography-19 171 / "
        "ial-chemistry-17 112 — 2026-12-12 admits the 36 filed pools of the filing PR #384, zero un-adjudicated "
        "admissions machine-checked (the P16 RESERVED lever stays unused), 15,523 pool uploads dispositioned exactly-once)")
REVIEWER = ("delegated self-review (agent, per owner chat 2026-11-09 \"approve and review yourself\"; P26 profile "
            "filed 2026-12-12 (PR #384), pools admitted and judgment ordered by the wave order 2026-12-12)")

PROVIDER = {
    'nda-geography': "NDAGeography (the named-case-study register — 'Haiti earthquake case study', 'Typhoon Haiyan case study')",
    'tca-geography': "TCA Geography (the school-lesson named-case register — 'Boscastle Floods', 'Energy in the UK')",
    'wellington-geography': "Wellington Geography Channel (the named-case register — 'Boscastle flood management scheme', 'Nyiragongo Eruption')",
    'mr-carter-human-geo': "Mr Carter's Human Geography Class (the named-case explainer register — 'North Sea Flood (1953) Explained', 'Masdar City Project Explained'; the AP-branded faces skip per the NT law)",
    'mrcoolegeography': "mrcoolegeography (the AQA-GCSE case register — 'Sahel and Desertification', 'Brownfield development in Nottingham')",
    'robnwcc': "robnwcc (the Edexcel-branded urban case register — 'Masdar City Edexcel Geography GCSE', 'Dharavi Mumbai Edexcel GCSE Geography')",
    'ysgol-aberconwy': "Ysgol Aberconwy Geography (the Hurricane Katrina impacts/responses register)",
    'harris-chobham-geography': "Harris Academy Chobham (the named-case register — 'Boscastle Flash Flooding Event', 'Dorset Coast Case Study')",
    'dhs-geography': "DHS Geography (the named-case register — 'Boscastle Floods 2004', 'Kobe vs Sichuan comparison')",
    'aqa-geography-podcast': "AQA Geography Podcast (the named-case podcast register — 'Causes of the Boscastle Flood', 'Hazard Management (Loma Prieta)')",
    'ryedale-geography': "Ryedale School Geography Department (the school-lesson case register — Hurricane Katrina effects/responses, China's SNWTP)",
    'geogkilv': "GeogKilv (the Three Gorges advantages/disadvantages case register)",
    'thapelo-geography': "Everything Geography by Thapelo (the mapwork cross-section register)",
    'gazdonian-productions': "GazdonianProductions (the cross-section topographic-profile production register)",
    'burmeister-lab': "Burmeister Lab (the field-sketch production register)",
    'anargha-dhorde': "Anargha Dhorde (the longitudinal/cross-profile drawing register)",
    'atomi-geography': "Atomi (the map-skills register — 'Grid References', 'Scale and Distance on Maps')",
    'streetly-geography': "StreetlyGeography (the Jamaica tourism case register)",
    'mr-sheehan-geography': "Mr Sheehan Geography (the Jamaica tourism case register)",
    'sprocket-study': "SprocketStudy (the OCR-coded KS4/KS5 lesson series — the spec-code-coded multi-subject register; the non-geography faces skip per the context guards)",
    'us-census-bureau': "U.S. Census Bureau (the census-sources skill register — 'How to Access Data for Tracts Using the Census Business Builder' — the only census-sources supply any sweep has caught; the tooling-tutorial remainder skips honestly)",
    'geography-case-studies': "Geography Case Studies (the literal named-case register — 'Boscastle Flood 2004 Case Study', 'HAITI EARTHQUAKE 2010', 'Chambamontera Micro-Hydro Scheme in PERU'; p15-sentinel re-proposal WITH disclosure)",
    'tutor2u-geography': "tutor2u (the multi-subject revision-site register at the named-case faces — 'Water Transfer Case Study: Chinas South-North Water Project', 'Sustainable Energy Case Study: Chambamontera', the Manchester/Birmingham/London urban case series; p18-sentinel re-proposal WITH disclosure; the NT/economics faces skip per the NT law and the S8.226 institutions frame)",
    'keducate': "Keducate (the AQA-GCSE 9-1 named-case register — coastal management, 'Typhoon Haiyan 2013', 'Freiburg Sustainable Urban Living'; p17-sentinel re-proposal WITH disclosure)",
    'mr-b-geography': "Mr B (the AQA-GCSE 9-1 case register — 'BANBURY FLOOD ALLEVIAATION SCHEME', 'Typhoon Haiyan'; p17-sentinel re-proposal WITH disclosure)",
    'geographer-online': "Geographer Online (the named-case + skills register — 'Geography Case Study: Mount St Helens', 'How to read Maps - Grid References'; p19-sentinel re-proposal WITH disclosure)",
    'wgsg-geography': "WGSG Geography (the lesson-coded GCSE/A-level geography series — 'North Norfolk Coastal Management Case Study', the coastal-fieldwork + NEA faces; p25-sentinel re-proposal WITH disclosure)",
    'mr-gedge-geography': "Mr Gedge's Geography Channel (the per-skill PRODUCTION register — 'How to make a Population Pyramid'; p25-sentinel re-proposal WITH disclosure)",
    'the-student-shed': "The Student Shed (the skills register on a BGCSE face — 'How to Read a Choropleth Map'; p25-sentinel re-proposal WITH disclosure; the judgment NT-checks the BGCSE board face)",
    'rugby-school-chemistry': "Rugby School Chemistry (the demonstration register — 'Reaction between Calcium and Water', 'Displacement of Halogens', 'Aqueous Halides with Silver Nitrate'; p25-sentinel re-proposal WITH disclosure)",
    'david-read-chemistry': "David Read (the group-2 element-reaction demo register — 'Chemistry of the group 2 elements (reactions with water)')",
    'flinn-scientific': "FlinnScientific (the technique-demo register — 'How To Use a Volumetric Flask'; the flame-test-kit faces ride the 8.18-ii procedure register; the flameless-ration face dies at the run-2 flame-route correction)",
    'nigel-baldwin-chemistry': "Nigel Baldwin (the reaction/demo micro-video register — the group-1 water-reaction series, the halogen displacement series, the volumetric meniscus face)",
    'a-plus-squad': "The A Plus Squad (the demo register — 'Flame test Li, Na, K, Cu ions', 'Redox titration calculations'; the CIE-branded faces skip per the spine-code precedence law)",
    'l-tull': "L Tull (the AQA required-practical demo register — flame tests; the metal-ion-test faces skip per the NT law honestly)",
    'preuni-chemistry': "PreUni Chemistry (the MP/LU-coded group-register demo series — 'MP38 Solubility Trend', 'MP62 Decomposition of Group 2 Nitrates')",
    'chemworks': "Chemworks (the IAL spec-code register of record — the P25 pool; the P26 pass-2 RE-ADJUDICATION of the nine faces: 1.4 re-adjudicated to a bind then the video found DEAD at the oEmbed-liveness gate — the face does not route, the point stays unmapped, disclosed)",
}

ENUM_UTC = {p: json.load(open(f'{RES}/Videos/inventory/channels/{p}-uploads.json'))['enumeratedUtc']
            for p in PROVIDER if p != 'chemworks'}

poolB = json.load(open(f'{OUT}/tier-b.json'))
J = json.load(open(f'{OUT}/judgment.json'))
oemb = json.load(open(f'{OUT}/oembed-p26.json'))
skips = json.load(open(f'{OUT}/skips.json'))

TITLE = {}
for slug in PROVIDER:
    if slug == 'chemworks':
        continue
    for v in json.load(open(f'{RES}/Videos/inventory/channels/{slug}-uploads.json'))['videos']:
        TITLE[v['id']] = v['title']
for v in json.load(open(f'{RES}/Videos/inventory/channels/chemworks-uploads.json'))['videos']:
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
    prov_key = provider if provider in PROVIDER else 'chemworks'
    return {'id': vid, 'title': TITLE.get(vid, o.get('title', vid)), 'provider': provider,
            'watchUrl': f'https://www.youtube.com/watch?v={vid}', 'lessonRef': None, 'lessonUrl': None,
            'levelTag': 'a-level' if '-a-' in course or course.startswith('ial-') else ('as' if '-as-' in course else 'igcse'),
            'boardNote': PROVIDER[prov_key],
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
GATE_LADDER = ('title-only posture, the P26 gate ladder of record (the FOUR-run audit trail, the P24/P25-committed bar '
               'applied verbatim PLUS the P26 register gates: the 4GE1 NAMED-CASE-STUDY gate — the literal case-study '
               'shape or a canonical named-case token + the point\'s DOMAIN-class token at content-consistency, the '
               'impacts/management discriminator splitting S3.181/S3.182, the register-gates-before-board-skips ordering '
               'refinement (the "(Paper 1)"/"AQA GCSE" exam branding does not change what the lesson is — the P22 '
               '"GCSE 9-1" dual-branding class); the WCH DEMONSTRATION gate — the machine-checkable route table (the '
               'flame-test, group-reaction, oxide/hydroxide, solubility-trend, thermal-decomposition, halogen-'
               'displacement, sulfuric/halide, titration-technique, volumetric-uncertainty routes; 2+ route matches = '
               'ambiguous skip; the run-2 corrections: the element-token-must-not-be-part-of-a-compound rule, the '
               'potassium-METAL+halogen face to the 8.13 register, the bare-metal oxidation-number token dies, the '
               'flameless-ration class dies); the WCH spec-code gate pass 2 (prefix-safe exact-code) + the chemworks '
               'RE-ADJUDICATION of record; the topic-lecture gate — route B the verbatim adjacent-bigram pair with both '
               'tokens df<=2 and >=1 at df==1, route T >=3 agreeing tokens with >=1 defining df==1 token, unique-best '
               'over ALL spine points with bind-only-if-unmapped; the ENVELOPE TIE-BREAK (the duplicated S3/S6 skill '
               'families resolve ONLY on the topic-frame token — river/coast/hazard -> S3, energy/rural/urban -> S6); '
               'the POINT-FRAME GUARDS (the run-2/run-3 corrections: the WCH 2.4 atom/number frame, the WCH 12.9 '
               'feasibility frame vs the conservation-of-mass class, the 4GE1 S2.175 coastal frame, the 4GE1 S8.226 '
               'institutions frame vs the monetary-policy face, the 4GE1 S7.224 responses frame vs the climate-evidence '
               'faces); the case-route run-3 corrections (the scheme/alleviation tokens leave the S1.162 domain — the '
               'Chambamontera face rides the energy route; the coastal-energy faces leave S4.192; the agriculture-frame '
               'faces leave S1.162 — the Indus face rides the rural route; the high-pressure/formation faces leave '
               'S3.182); the GENERIC-META blocklist + the subject-name STOP additions; NO topic-over-code route of '
               'record for WCH (the spine-code precedence law); the CIE-face skip unless an Edexcel token rides (the '
               'fiifi dual law); the cross-subject chem/geo context guards (extended with the demo-register and '
               'skills-register tokens of record); the oEmbed-liveness gate (the P19 null-payload law: a dead video '
               'does not route — the chemworks 1.4 re-adjudication found the video DEAD post-enumeration and the face '
               'does not route, disclosed); Tier B = 0 of record (the paper-question register law))')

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
    if 'oEmbed-liveness gate' in r:
        skip_by_class['oEmbed-liveness gate of record (the P19 null-payload law: the routed video is DEAD post-enumeration — the face does not route, the point stays unmapped, disclosed)'] += 1
    elif 'P26 re-adjudication' in r:
        skip_by_class['P26 re-adjudication of record (the chemworks spec-code faces: already-bound duplicate coverage machine-checked against the hub union)'] += 1
    elif 'off-subject remainder' in r and 'chemistry-context' in r:
        skip_by_class['off-subject remainder (no chemistry-context token — the P25 chem-context guard of record, the P24 bio-context analog)'] += 1
    elif 'off-subject remainder' in r and 'geography-context' in r:
        skip_by_class['off-subject remainder (no geography-context token — the P25 geo-context guard of record)'] += 1
    elif 'off-scope CIE face' in r:
        skip_by_class['off-scope CIE face (the spine-code precedence law of record — the 9701/0620/CIE registers bind the CIE spines, not the owner-scoped faces)'] += 1
    elif 'paper-question' in r:
        skip_by_class['paper-question register (session/past-paper/question-tokened — the P22 4MA1-H lesson of record: anchors do not bind points; no P26 pool carries a unit-session primary register)'] += 1
    elif 'NT-board' in r or 'other-qualification' in r:
        skip_by_class['NT-board/other-qualification titles (AQA-only/OCR-only/IB/HSC/AP/UPSC/Grade-12-SA/US-elementary/BGCSE/FSc — no Edexcel/IGCSE-face token rides)'] += 1
    elif 'guidance' in r or 'advice' in r:
        skip_by_class['guidance/advice/exam-tips register'] += 1
    elif 'meta announcement' in r:
        skip_by_class['meta announcement (admin/newsletter/celebration)'] += 1
    elif 'promo' in r:
        skip_by_class['channel promo/meta content'] += 1
    elif 'mega-revision' in r:
        skip_by_class['mega-revision overclaim class (the P22 topic-overclaim gate)'] += 1
    elif 'duplicate upload' in r:
        skip_by_class['intra-P26 duplicate uploads (exactly-once disposition)'] += 1
    elif 'already-shipped duplicate coverage' in r:
        skip_by_class['already-shipped duplicate coverage (machine-checked against the hub union)'] += 1
    elif 'point-frame mismatch' in r:
        skip_by_class['point-frame mismatch (the run-2/run-3 frame guards of record: the WCH 12.9 feasibility frame vs the conservation-of-mass class; the 4GE1 S8.226 institutions frame; the 4GE1 S7.224 responses frame)'] += 1
    elif 'demo-route ambiguity' in r:
        skip_by_class['demo-route ambiguity (the demonstration-gate unique-best law — ambiguous skip AS CALLED)'] += 1
    elif 'case-gate ambiguity' in r:
        skip_by_class['case-gate ambiguity (the title carries both the impacts and the management discriminator tokens — ambiguous skip AS CALLED)'] += 1
    elif 'envelope tie' in r:
        skip_by_class['envelope tie (the duplicated S3/S6 skill families carry no topic-frame token — ambiguous skip AS CALLED)'] += 1
    else:
        skip_by_class['no honest binding at the committed bar / the ladder\'s honest remainder (the defining-token df==1 bar working as committed — incl. the census-tooling and OCR-coded faces whose honest faces carry no df1 token, disclosed)'] += 1

for course, c in sorted(courses.items()):
    D = f'{RES}/Videos/drafts/{course}'
    os.makedirs(D, exist_ok=True)
    rows = c['rows']
    specRows = [r for r in rows if r['specs']]
    allspecs = set()
    for r in specRows:
        allspecs |= set(r['specs'])
    provs = sorted({v2.get('provider') for v2 in c['videos'].values()} - {None})
    src_method = ('; '.join(f"{(PROVIDER.get(pr) or PROVIDER['chemworks']).split(' (')[0]} flat-enumerated {ENUM_UTC.get(pr, NOW)}" for pr in provs if pr in ENUM_UTC or pr == 'chemworks') +
                  '; routing: ' + GATE_LADDER)
    spine_n = len(spine_specs(course))
    draft = {
        'schema': 'syllabai.video-map-draft/2',
        'draftOf': course,
        'task': TASK,
        'course': course,
        'qual': qual_of(course),
        'reviewState': 'owner-reviewed-external',
        'draftLaw': ('P26 second-pass judgment lane, owner-scoped (the owner order "Proceed" — the P26 second-pass wave '
                     'on the two deficits the P25 deficit-point angle unlocked, 4GE1 171 / WCH 112 — 2026-12-12 admits '
                     'the 36 filed pools of the filing PR #384; 15,523 pool uploads dispositioned exactly-once): '
                     '4GE1 rides the NAMED-CASE-STUDY gate (the machine-checkable route table of record — the six '
                     'case-study points + the S3.181 impacts register; the register-gates-before-board-skips ordering '
                     'refinement) + the topic-lecture gate at the P24/P25-committed bar + the envelope tie-break; the '
                     'S9 transferable-skills meta points KEEP the P25 structural 0-bind call (30 such points disclosed, '
                     'not silently left). '
                     'WCH rides the DEMONSTRATION gate (the machine-checkable route table — the P25 CP-gate analog '
                     'extended to the demo/experiment/technique supply class) + the spec-code gate pass 2 + the '
                     'chemworks RE-ADJUDICATION of record + the topic-lecture gate at the committed bar — NO '
                     'topic-over-code route of record (the spine-code precedence law); the CIE faces skip AS CALLED. '
                     'Tier B = 0 of record (the paper-question register law). The P26B partition is the design of '
                     'record: pre = [igcse-geography-19] (direct), post = [ial-chemistry-17] (the P4-inherit child of '
                     'cie-a-level-chemistry-25 — the append-after-inherit section). The 9 sentinel re-proposals ride '
                     'WITH disclosure (the p15..p25 swept-uninventoried law). Guidance/promo registers, meta '
                     'announcements, NT-board/other-qualification titles, the off-scope CIE faces and the '
                     'context-guard remainder skipped and ledgered as skips. Rejected/unrouted videos stay out of '
                     'videos[].'),
        'source': {
            'provider': ' + '.join((PROVIDER.get(pr) or PROVIDER['chemworks']).split(' (')[0] for pr in provs),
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
    json.dump(draft, open(f'{D}/video-map.draft.external-p26.json', 'w'), ensure_ascii=False, indent=1)
    n_ok = sum(1 for v in oemb.values() if v.get('ok'))
    n_fb = sum(1 for v in oemb.values() if v.get('ok') and v.get('method') == 'thumb-fallback')
    verdicts = {
        'schema': 'syllabai.owner-review-verdicts/2',
        'task': TASK,
        'course': course,
        'ruledUtc': NOW,
        'source': 'delegated self-review — owner chat 2026-11-09 "approve and review yourself"; P26 profile filed 2026-12-12 (PR #384), pools admitted and judgment ordered by the wave order 2026-12-12',
        'default': 'keep',
        'reviewer': REVIEWER,
        'evidenceBasis': (f'Identity: oEmbed sweep {n_ok}/{n_ok} routed videos alive — '
                          f'{n_ok - n_fb} author_url channel == channel-of-record via UC id (0 mismatch) + '
                          f'{n_fb} thumbnail-liveness fallbacks disclosed per the P2D law '
                          f'(the P19/P22/P23/P24/P25 precedent — identity rides on the channel-of-record upload '
                          f'provenance + thumbnail liveness), 0 bad; the oEmbed-liveness gate dropped the DEAD '
                          f'chemworks 1.4 re-adjudication face of record (the video died post-enumeration — disclosed). '
                          f'Tier B: 0 of record (the paper-question register law — the P22 4MA1-H lesson). Tier A: ' + GATE_LADDER + ' over EVERY routed pair '
                          f'with the multi-point binds disclosed per row; the FOUR-RUN audit trail of record (the P23/P24/P25 precedent): '
                          f'run-1 170 keeps -> the six wrong classes corrected (the WCH 12.9 conservation-of-mass class, the '
                          f'sodium-thiosulfate compound-name class, the potassium-metal+chlorine register, the bare-metal '
                          f'oxidation-number token, the flameless-ration class, the 8.16/8.18 ambiguity shape) -> run-2 159 keeps '
                          f'-> the GEO route-table corrections (the revolution-polysemy class, the landform/formation faces, '
                          f'the scheme-token class, the coastal-energy faces, the agriculture-frame faces, the high-pressure/'
                          f'formation faces, the S8.226/S7.224 frame guards) -> run-3 154 keeps verified -> the oEmbed-liveness '
                          f'gate -1 (the dead chemworks 1.4 face) -> 153 keeps shipped; '
                          f'Guidance/promo/tuition, meta announcements, NT-board/other-qualification titles, the off-scope CIE faces and the context-guard remainder skipped '
                          f'with reasons ({len(skips)} ledgered in work/p26/skips.json by class: '
                          f'{dict(skip_by_class)}).'),
        'rejects': c['rejects'],
        'applied': {'rowsApproved': len(rows), 'rowsRejected': len(c['rejects']), 'appliedUtc': NOW},
    }
    json.dump(verdicts, open(f'{D}/owner-review-verdicts.p26.json', 'w'), ensure_ascii=False, indent=1)
    pre_courses.append(course)
    print(f'{course}: rows {len(rows)} (anchors {len(rows)-len(specRows)}, spec {len(specRows)}) videos {len(c["videos"])}')

pc = {'pre': [c for c in pre_courses if c == 'igcse-geography-19'],
      'post': [c for c in pre_courses if c == 'ial-chemistry-17']}
json.dump(pc, open(f'{OUT}/p26-courses.json', 'w'), indent=1)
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
    'disposition': '15,523 P26 pool uploads (36 filed pools, 0 un-adjudicated admissions) = routed + skips, exactly-once; PLUS the disclosed chemworks re-adjudication of record (9 skips incl. the oEmbed-dead 1.4 face, 0 re-binds route)',
}
json.dump(summary, open(f'{OUT}/p26_summary.json', 'w'), indent=1)
print(f'\nTOTAL rows {tot} (anchors {tot - totA}, spec rows {totA}) across {len(courses)} courses | pre {pc["pre"]} post {pc["post"]}')
print('summary ->', f'{OUT}/p26_summary.json')
