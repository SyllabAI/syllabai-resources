#!/usr/bin/env python3
"""P24 judgment: route the 23 admitted residual-wave filing pools (11,418 uploads)
onto the next-tier spine. Owner order this session: "Proceed with (a)" — the P24
residual wave on the next tier: ial-biology-18 (WBI, 103 left), igcse-maths-a-18-
higher (4MA1-H, 99 left), igcse-ict-17 (4IT1, 93 left); the filing tranche rode
resources PR #376.

The P15..P23 gate ladder, scoped to the registers the pools honestly carry:

  Tier B  paper/session anchors  — NONE of record this wave: the P22 4MA1-H
                                  lesson (paper-question registers anchor without
                                  binding; +533 rows moved the course 100->99) —
                                  this wave's deficit is spec binds, so
                                  paper/session/question-tokened titles SKIP per
                                  the paper-question register law (ledgered, not
                                  anchored). The one machine-checkable exception:
                                  none — no P24 pool carries a unit-session
                                  register for a 4MA1-H/WBI/4IT1 paper of record.

  Tier A  spec rows              — the CORE-PRACTICAL gate (the WBI CP numbering
                                  is machine-checkable: 'core practical N' in the
                                  title binds the spine's CORE PRACTICAL N point
                                  at medium, CP1..CP12+CP14..CP18 of record);
                                  the TOPIC-LECTURE gate (the P17/P20 distinctive-
                                  token ladder SCOPED TIGHTER of record after the
                                  first-run audit: >=2 agreeing stemmed tokens
                                  with >=1 at df<=2 and a strictly-best unique
                                  match -> medium; a distinctive BIGRAM match
                                  (both tokens df<=2, the bigram unique-best
                                  across points) -> medium; the first run's
                                  df=1-sole-token rows ('ecology'->5.14,
                                  'nth'->3.1B) and the generic-2-token floods
                                  corrected of record — the P23 short-work gate
                                  precedent); the UNIT-REVIEW route (the P23 AICE
                                  Unit-N-over-code analog RESTRICTED to the
                                  review register: explicit unit-review/
                                  unit-revision titles bind the unit's unmapped
                                  points at low — LESSON-coded unit-split titles
                                  ('Lesson 3A') are the lesson register, NOT the
                                  review register, and skip per the P22
                                  topic-overclaim gate — no textbook section map
                                  of record exists to re-scope them); the ICT
                                  chapter register carries NO chapter-over-code
                                  route (no chapter->spec map of record — the
                                  chapter-numbered titles bind only via the
                                  point-token gate, disclosed).
  Multi-board law                — the fiifi dual-side precedent: 'OCR, AQA,
                                  Edexcel' listings carry the Edexcel token -> NOT
                                  NT-board skips; boardMismatch disclosed True
                                  per the title-only posture.

Exactly-once disposition of all 11,418 accounts, 0 collisions machine-checked.
Outputs work/p24/: tier-b.json (expected empty of record), judgment.json,
skips.json, judgment_summary.json
"""
import json, os, re, datetime
from collections import Counter

RES = "/home/z/my-project/repos/syllabai-resources"
HUB = "/home/z/my-project/repos/syllabai-v2-fresh/apps/hub"
WORK = "/home/z/my-project/work/p24"
UTC = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
os.makedirs(WORK, exist_ok=True)

POOLS = json.load(open(os.path.join(WORK, "p24_pools.json")))["pools"]

WBI = "ial-biology-18"
MAH = "igcse-maths-a-18-higher"
ICT = "igcse-ict-17"
TARGETS = [WBI, MAH, ICT]
for course in TARGETS:
    assert os.path.exists(f"{HUB}/spines/{course}.json"), f"missing {course}"

POOL_COURSES = {
    "ial-edexcel-brilliant-biology": [WBI],
    "apex-education-international": [WBI],
    "awesome-chemistry": [WBI],
    "lisa-the-science-tutor": [WBI],
    "study-smarter-a-levels-ial-edexcel": [WBI],
    "jo-phillips-a-level-biology": [WBI],
    "clever-cracker": [WBI],
    "leeds-international-school": [WBI, ICT],
    "launchpad-learning": [WBI],
    "biology-practicals-and-revision": [WBI],
    "math-with-mr-j": [MAH],
    "mathantics": [MAH],
    "organic-chemistry-tutor": [MAH, WBI],
    "gdgriffithsmaths": [MAH],
    "mrbartonmaths1": [MAH],
    "radford-mathematics": [MAH],
    "quick-maths-with-mr-yonzone": [MAH],
    "scholafly": [MAH],
    "topics-unlocked": [MAH],
    "theitlab-lk": [ICT],
    "engineer-mohamed-ghonim": [ICT],
    "ict-master": [ICT],
    "powercert-animated-videos": [ICT],
}
assert set(POOL_COURSES) == {p["slug"] for p in POOLS}

# ---------------------------------------------------------------- spine parses
def spine_points(course):
    s = json.load(open(f"{HUB}/spines/{course}.json"))
    pts = [n for n in s["curriculum"]["nodes"] if n["family"] == "SPEC_POINT"]
    tops = [n for n in s["curriculum"]["nodes"] if n["family"] == "TOPIC"]
    subs = [n for n in s["curriculum"]["nodes"] if n["family"] == "SUBTOPIC"]
    return pts, tops, subs

WBI_PTS, WBI_TOPS, WBI_SUBS = spine_points(WBI)
MAH_PTS, MAH_TOPS, MAH_SUBS = spine_points(MAH)
ICT_PTS, ICT_TOPS, ICT_SUBS = spine_points(ICT)

STOP = set("""the a an of and or to in on for with without by is are be been use uses using
this that these those which who what when where how why all any both each other its it their
there from into onto about between during before after above below up down out off over under
may can must know understand be able recognise describe explain define outline discuss
evaluate assess analyse analyze demonstrate apply calculate solve show give including include
includes such as well more most some one two number numbers term terms new use used
data different difference various type types kind form forms part parts section chapter unit
lesson video gcse igcse maths math biology level as a2 edexcel cie cambridge pearson
higher foundation paper exam exams revision revise practice questions question
given through coordinate coordinates""".split())
# the P24 GENERIC-META blocklist of record (the P23 short-work-gate analog): these
# meta/technique tokens cannot serve as the distinctive token of any bind
GENERIC_META = {"example", "examples", "formula", "formulas", "course", "training",
                "introduction", "intro", "tutorial", "basics", "recap",
                "walkthrough", "guide", "explained", "practice"}

def toks(s):
    out = []
    for w in re.findall(r"[a-z0-9]+", (s or "").lower()):
        if w in STOP or len(w) <= 2 or w in GENERIC_META:
            continue
        if w.endswith("ies") and len(w) > 5:
            w = w[:-3] + "y"
        elif w.endswith("s") and not w.endswith("ss") and len(w) > 3:
            w = w[:-1]
        out.append(w)
    return out

def build_df(points):
    df = Counter()
    for p in points:
        for w in set(toks(p.get("title") or "")):
            df[w] += 1
    return df

WBI_DF, MAH_DF, ICT_DF = build_df(WBI_PTS), build_df(MAH_PTS), build_df(ICT_PTS)
WBI_TOKS = {p["code"]: set(toks(p.get("title") or "")) for p in WBI_PTS}
MAH_TOKS = {p["code"]: set(toks(p.get("title") or "")) for p in MAH_PTS}
ICT_TOKS = {p["code"]: set(toks(p.get("title") or "")) for p in ICT_PTS}
WBI_TOPIC_TOKS = {n["code"]: set(toks(n.get("title") or "")) for n in WBI_TOPS}

def seq_toks(s):
    """The title token SEQUENCE (order preserved) for the bigram route."""
    out = []
    for w in re.findall(r"[a-z0-9]+", (s or "").lower()):
        if w in STOP or len(w) <= 2 or w in GENERIC_META:
            continue
        if w.endswith("ies") and len(w) > 5:
            w = w[:-3] + "y"
        elif w.endswith("s") and not w.endswith("ss") and len(w) > 3:
            w = w[:-1]
        out.append(w)
    return out

def bigrams_of(tk):
    return list(zip(tk, tk[1:]))

def build_bigrams(points):
    bi = {}
    for p in points:
        bi[p["code"]] = set(bigrams_of(seq_toks(p.get("title") or "")))
    return bi

WBI_BI, MAH_BI, ICT_BI = build_bigrams(WBI_PTS), build_bigrams(MAH_PTS), build_bigrams(ICT_PTS)

# WBI unit -> topic (unit N == T{N}; the 5A/5B/5C lesson-split strips to the unit)
def unit_of(code):
    m = re.match(r"^ial-biology-T(\d)$", code)
    return m.group(1) if m else None

WBI_TOPIC_BY_UNIT = {}
for n in WBI_TOPS:
    u = unit_of(n["code"])
    if u:
        WBI_TOPIC_BY_UNIT[u] = n

CP_BY_NUM = {}
for p in WBI_PTS:
    m = re.search(r"CORE PRACTICAL\s*(\d+)", (p.get("title") or "").upper())
    if m:
        CP_BY_NUM[int(m.group(1))] = p["code"]

# current bound points (dedup + movement preview)
TREE = f"{HUB}/content/video-map"
bound = {}
for course in TARGETS:
    d = json.load(open(f"{TREE}/{course}.json"))
    s = set()
    for m in d.get("mappings") or []:
        s |= set(m.get("specs") or [])
    bound[course] = s

# ---------------------------------------------------------------- registers
RE_PAPER = re.compile(
    r"past\s*paper|papers?\s*[0-9]|paper\s*[12]\b|\bQ\s?\d+\b|question\s*\d+|"
    r"(may|jun|oct|nov|jan|feb|mar)[a-z]*\s*[/ -]?\s*20\d\d|20\d\d\s*(may|jun|oct|nov|jan)|"
    r"(may|june|october|november|january)\s+20\d\d|\b(M/J|O/N|F/M|ON|MJ|FM)\s?20?\d\d\b|"
    r"specimen|mark\s*scheme|exam\s*solution|worked\s*(solutions?|examples?)|beat the nation|"
    r"classified\s*past|solving\s*papers?|paper\s*discussion|walkthrough|question of the week|"
    r"classified\s+questions?", re.I)
RE_NT = re.compile(
    r"\bAQA\b|\bOCR\b|\bIB\b|IBDP|MYP|CBSE|NCERT|\bICSE\b|\bAP\b\b|\bSAT\b|\bGED\b|"
    r"Maharashtra|class\s*(9|10|11|12)\b|11th\s*|12th\s*|1st\s*Year|Junior\s*Cert|"
    r"Leaving\s*Cert|\bWAEC\b|\bWASSCE\b|\bNECO\b|\bTOEFL\b|common\s*core|nys\s*regents|"
    r"grade\s*[1-8]\b|elementary|kindergarten|\bC[1-4]\b|\bFP[1-3]\b|\bP[1-5]\b|\bM[12]\b|\bS[12]\b", re.I)
RE_EDEXCEL_TOK = re.compile(r"edexcel|edxcel|\bial\b|\bwbi1[1-4]\b|\b4ma1\b|igcse\s*ict|\bpearson\b", re.I)
RE_GUIDE = re.compile(
    r"tips|tricks?\b|ace your|how to (ace|finish|overcome|stop|prepare|revise|write|score|answer|pass|get an|study)|"
    r"survival guide|watch (this|before)|success|result day|interview|parents? of|tour|platform|worried|"
    r"resit|message|days? left|30 days|60 days|join now|score an a\*|a\* in|game.?chang|studysmart|"
    r"month left|marking schemes?|what you (need|can)|can't miss|important topics|fix of|lifesaver|"
    r"one thing|stress|sneak (preview|peek)|live class|whatsapp|daily dose|the reality of|made easy|"
    r"you (need to|must) know|don't let|checklist|shortcuts?\b|exam saving|ultimate guide|"
    r"how i (got|wrote|scored)|stop failing|the secret to|key points|mistakes to avoid|"
    r"everything you (need|should) know|must know concepts|learn fast|concept breakdown|"
    r"exam tips|exam technique|how to answer|quiz|t-?shirt|announcement|newsletter|"
    r"course preview|diagnostic questions|misconception", re.I)
RE_PROMO = re.compile(r"register now|subscribe|follow (me|us)|visit (our|my)|new (course|batch)|enrol|"
                      r"admissions? open|tuition|#\w+|is live!|batch registration|are (live|open)|"
                      r"workshop|webinar|meet-?up|olympiad|talent|practice questions|free meet", re.I)
RE_META = re.compile(r"grade boundar|threshold|timetable|teacher profile|birthday|thanks for (all|your)|"
                     r"celebrat|farewell|teacher'?s day|graduation|monthly assessment|overview\b|"
                     r"science week|mid ?term|obturation", re.I)
RE_CONIC = re.compile(r"\bparabola\b|\bconic\b|\bhyperbola\b", re.I)
RE_MEGA = re.compile(r"all of|everything (about|you need)|whole of|entire|complete revision|"
                     r"all topics|mega|cram|in one video|in 1 video", re.I)
RE_UNIT_WBI = re.compile(r"\bunit\s*([1-8])([abc])?\b")
RE_REVIEW_REG = re.compile(r"\breview\b|\brevision\b|\brevising\b|\brecap\b|\bsummar(y|ise|ize)\b", re.I)

tier_b, skips = [], []
judgment = {c: [] for c in TARGETS}
CURRENT = [None]

def skip(prov, vid, title, reason):
    skips.append({"video": vid, "title": title[:160], "provider": prov, "reason": reason})

def route(course, vid, prov, specs_list, confidence, reason):
    judgment[course].append({"id": vid, "provider": prov, "action": "keep",
                             "specs": specs_list, "confidence": confidence, "reason": reason})

def gate_skip_reason(title, course):
    """Ordered honest-skip classification (the ledger classes of record)."""
    if RE_PROMO.search(title):
        return "channel promo/meta content"
    if RE_META.search(title):
        return "meta announcement (admin/newsletter/celebration)"
    if RE_GUIDE.search(title):
        return "guidance/advice/exam-tips register"
    if RE_MEGA.search(title):
        return "mega-revision overclaim class (the P22 topic-overclaim gate — a whole-family title is not topic-complete evidence)"
    if RE_CONIC.search(title):
        return "off-subject register (the conic/algebra-2 class — no conic point in the spine; the title names a different subject family)"
    if RE_PAPER.search(title):
        return "paper-question register (session/past-paper/question-tokened — the P22 4MA1-H lesson of record: anchors do not bind points; this wave's deficit is spec binds)"
    if RE_NT.search(title) and not RE_EDEXCEL_TOK.search(title):
        return "NT-board/other-qualification register (AQA-only/OCR-only/IB/GED/SAT/CBSE/US-elementary — no Edexcel token rides)"
    return None

BIO_CONTEXT = {"biology","bio","cell","gene","genetic","dna","rna","enzyme","protein",
               "bacteria","bacterial","virus","pathogen","organism","photosynthesis",
               "respiration","chloroplast","chlorophyll","membrane","nerve","neuron",
               "neurone","hormone","immunity","immune","antibody","antigen","antibiotic",
               "microbial","microbe","habitat","ecosystem","ecology","biodiversity",
               "evolution","species","pollen","seed","germination","plant","animal",
               "blood","heart","lung","brain","muscle","diffusion","osmosis","mitosis",
               "meiosis","mutation","tissue","organ","microscope","quadrat","transect",
               "tropism","auxin","phytochrome","myelination","synapse","neurotransmitter",
               "allele","phenotype","genotype","chromosome","vaccination","stem"}

def guard_reason(slug, course, title):
    """The cross-subject guard of record: chemistry-branded pools binding WBI need
    a bio-context token in the title (the kinetics/catalyst -> enzyme-mechanism and
    growth-decay -> bacterial-curve polysemy classes)."""
    if course == WBI and slug in ("organic-chemistry-tutor", "awesome-chemistry"):
        if not (set(toks(title)) & BIO_CONTEXT):
            return "off-subject remainder (the pool's chemistry register classes — no bio-context token; the P24 cross-subject guard of record)"
    return None

def best_point_match(title_toks, title_bigrams, toks_by_code, bigrams_by_code, df, bound_set):
    """Return (code, conf, agree, kind) for the strictly-best unique match, else None.
    Committed P24 ladder (third-run scope of record):
      route B (bigram): a title bigram equals a point bigram, BOTH tokens df<=2 with
                        >=1 token at df==1 (the defining-token rule), the bigram
                        unique-best across ALL points -> medium.
      route T (token):  >=2 agreeing tokens with >=1 at df==1, unique strictly-best
                        score across ALL points -> medium if all agree tokens df<=2,
                        else low.
    The unique-best is computed over ALL spine points (mapped included) — a title
    whose honest best match is an ALREADY-MAPPED point skips as duplicate coverage
    instead of binding a wrong unmapped point (the second-run audit correction:
    'nucleic acids' -> the mapped DNA points, not 5.4; 'transport in flowering
    plants' -> the mapped transport point, not 3.13).
    The GENERIC-META blocklist tokens cannot anchor any bind (the third-run
    correction: the 'Conservation of Momentum Worked Examples' -> 5.26 and the
    'Concentration of Solution Formulas' -> CP1 classes)."""
    def score_set(agree):
        return sum(1 for w in agree if df[w] <= 2) * 10 + sum(1 for w in agree if df[w] > 2)
    # route B first (verbatim phrases with a defining token)
    bscored = []
    for code, pb in bigrams_by_code.items():
        hit = [g for g in title_bigrams if g in pb]
        if not hit:
            continue
        strong = [g for g in hit if df[g[0]] <= 2 and df[g[1]] <= 2 and (df[g[0]] == 1 or df[g[1]] == 1)]
        if not strong:
            continue
        bscored.append((len(strong), code, strong))
    if bscored:
        bscored.sort(reverse=True)
        if len(bscored) == 1 or bscored[0][0] > bscored[1][0]:
            code = bscored[0][1]
            if code in bound_set:
                return None  # the honest best is already covered — duplicate coverage
            return (code, "medium", bscored[0][2], "bigram")
        return None  # tie at the strongest shape — not unique
    scored = []
    for code, ptoks in toks_by_code.items():
        agree = title_toks & ptoks
        if len(agree) < 3:
            continue  # route T: the 2-token case rides route B only (the verbatim
                      # adjacent pair) — the 'resonance structures' -> 8.15 class
                      # (a df1 polysemous anchor + a df>=3 generic) dies here
        if not any(df[w] == 1 for w in agree):
            continue  # the defining-token rule: >=1 agreeing token unique to the point
        scored.append((score_set(agree), code, agree))
    if not scored:
        return None
    scored.sort(reverse=True)
    top_score, top_code, top_agree = scored[0]
    if len(scored) > 1 and scored[1][0] == top_score:
        return None  # tie — not a unique best (the P17 unique-best law)
    if top_code in bound_set:
        return None  # the honest best is already covered — duplicate coverage
    all_le2 = all(df[w] <= 2 for w in top_agree)
    return (top_code, "medium" if all_le2 else "low", top_agree, "token")

# ---------------------------------------------------------------- pool routing
pool_by_slug = {p["slug"]: p for p in POOLS}
resolve = {r["slug"]: r for r in json.load(open(os.path.join(WORK, "resolve.json"))) if r["status"] == "resolved"}

routed_ids = set()
per_course_new_points = {c: set() for c in TARGETS}

for slug in sorted(POOL_COURSES):
    rec = resolve.get(slug)
    if not rec:
        continue
    tsv = os.path.join(WORK, f"{slug}_up.tsv")
    if not os.path.exists(tsv):
        continue
    prov = slug
    rows = []
    for l in open(tsv, encoding="utf-8"):
        parts = l.rstrip("\n").split("\t")
        if len(parts) >= 5:
            rows.append((parts[0], "\t".join(parts[4:])))
    for vid, title in rows:
        if vid in routed_ids:
            skip(prov, vid, title, "intra-P24 duplicate upload (first pool of record keeps the disposition)")
            continue
        kept = False
        for course in POOL_COURSES[slug]:
            if kept:
                break
            gsr = gate_skip_reason(title, course) or guard_reason(slug, course, title)
            if gsr:
                continue
            tt = set(toks(title))
            if course == WBI:
                # (a) the CP gate — machine-checkable numbering
                m = re.search(r"core\s*practical\s*(\d+)", title, re.I)
                if m:
                    n = int(m.group(1))
                    code = CP_BY_NUM.get(n)
                    if code and code not in bound[WBI]:
                        route(WBI, vid, prov, [code], "medium",
                              f"CORE PRACTICAL {n} numbering match (the machine-checkable CP gate of record): title carries 'Core Practical {n}', the spine binds CP{n} at {code}")
                        routed_ids.add(vid); kept = True
                        per_course_new_points[WBI].add(code)
                        continue
                # (b) the unit-review route (the P23 AICE Unit-N analog, RESTRICTED
                #     to the review register — the P22 topic-overclaim gate)
                um = RE_UNIT_WBI.search(title)
                if um and RE_REVIEW_REG.search(title):
                    u = um.group(1)
                    top = WBI_TOPIC_BY_UNIT.get(u)
                    if top is not None:
                        ttoks = WBI_TOPIC_TOKS[top["code"]]
                        agree = tt & ttoks
                        if len(agree) >= 1:
                            pts = [p["code"] for p in WBI_PTS
                                   if p["code"].startswith(f"{u}.") and p["code"] not in bound[WBI]]
                            if pts:
                                route(WBI, vid, prov, pts, "low",
                                      f"unit-review register (the P23 AICE Unit-N-over-code analog, restricted to the review register, disclosed multi-point rows): unit {u} review title + topic tokens {sorted(agree)} — {top.get('title')}")
                                routed_ids.add(vid); kept = True
                                per_course_new_points[WBI] |= set(pts)
                                continue
                # (c) the topic-lecture gate
                bm = best_point_match(tt, set(bigrams_of(seq_toks(title))), WBI_TOKS, WBI_BI, WBI_DF, bound[WBI])
                if bm:
                    code, conf, agree, kind = bm
                    route(WBI, vid, prov, [code], conf,
                          f"topic-lecture gate ({kind} route of the P17/P20 distinctive-token ladder as scoped by the P24 first-run correction, unique best {code}): evidence {sorted(w for w in agree)}")
                    routed_ids.add(vid); kept = True
                    per_course_new_points[WBI].add(code)
                    continue
            elif course == MAH:
                bm = best_point_match(tt, set(bigrams_of(seq_toks(title))), MAH_TOKS, MAH_BI, MAH_DF, bound[MAH])
                if bm:
                    code, conf, agree, kind = bm
                    route(MAH, vid, prov, [code], conf,
                          f"topic-lecture gate ({kind} route of the P17/P20 distinctive-token ladder as scoped by the P24 first-run correction, unique best {code}): evidence {sorted(w for w in agree)}")
                    routed_ids.add(vid); kept = True
                    per_course_new_points[MAH].add(code)
                    continue
            elif course == ICT:
                bm = best_point_match(tt, set(bigrams_of(seq_toks(title))), ICT_TOKS, ICT_BI, ICT_DF, bound[ICT])
                if bm:
                    code, conf, agree, kind = bm
                    route(ICT, vid, prov, [code], conf,
                          f"topic-lecture gate ({kind} route; the ICT chapter register carries no chapter-over-code route — no chapter->spec map of record; unique best {code}): evidence {sorted(w for w in agree)}")
                    routed_ids.add(vid); kept = True
                    per_course_new_points[ICT].add(code)
                    continue
        if not kept:
            rsn = None
            for course in POOL_COURSES[slug]:
                rsn = gate_skip_reason(title, course) or guard_reason(slug, course, title)
                if rsn:
                    break
            skip(prov, vid, title, rsn or "no honest binding at the committed bar (the P24 distinctive-token ladder: no unique-best token agreement at the >=2-token/df<=3 shape)")

# ---------------------------------------------------------------- disposition
pool_counts = {}
for p in POOLS:
    rec = resolve.get(p["slug"])
    if rec and os.path.exists(os.path.join(WORK, f"{p['slug']}_up.tsv")):
        pool_counts[p["slug"]] = sum(1 for _ in open(os.path.join(WORK, f"{p['slug']}_up.tsv")))

n_uploads = sum(pool_counts.values())
n_skips = len(skips)
n_keeps = len({k for c in judgment.values() for k in (r["id"] for r in c)})
assert n_uploads == n_skips + len(routed_ids), f"disposition mismatch: {n_uploads} != {n_skips} + {len(routed_ids)}"

skip_by_class = Counter(s["reason"].split(" (")[0] for s in skips)

out = {
    "utc": UTC,
    "tierBRows": len(tier_b),
    "tierBVideos": len({b["id"] for b in tier_b}),
    "tierAKeeps": sum(len(v) for v in judgment.values()),
    "routedVideos": len(routed_ids),
    "skips": n_skips,
    "poolUploads": n_uploads,
    "keepsByCourse": {c: len(v) for c, v in judgment.items()},
    "newPointsByCourse": {c: len(v) for c, v in per_course_new_points.items()},
    "disposition": f"{n_uploads:,} P24 pool uploads (23 filed pools, 0 un-adjudicated admissions) = routed + skips, exactly-once",
}
json.dump(out, open(os.path.join(WORK, "judgment_summary.json"), "w"), indent=1)
json.dump(tier_b, open(os.path.join(WORK, "tier-b.json"), "w"), indent=1)
json.dump(judgment, open(os.path.join(WORK, "judgment.json"), "w"), indent=1)
json.dump(skips, open(os.path.join(WORK, "skips.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
print("\nskip classes:")
for k, v in skip_by_class.most_common():
    print(f"  {v:6,}  {k}")
