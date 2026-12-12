#!/usr/bin/env python3
"""P27 judgment: route the admitted residual-wave filing pools onto the
honest-ladder tier of record. Owner order this session: "Proceed" (2026-12-12,
the next lane after the P26 closeout) — igcse-maths-a-18-foundation (4MA1-F, 86
left, NEVER directly swept), igcse-maths-a-18-higher (4MA1-H, 83 left),
igcse-ict-17 (4IT1, 87 left); the filing tranche rides resources PR #387.

The P15..P26 gate ladder, scoped to the registers the pools honestly carry:

  Tier B  paper/session anchors  — NONE of record this wave (expected): the P22
                                  4MA1-H lesson stands — this wave's deficit is
                                  spec binds; paper/session/question-tokened
                                  titles SKIP per the paper-question register
                                  law.

  Tier A  spec rows              — the TOPIC-LECTURE gate at the committed P24
                                  bar (route B the verbatim adjacent bigram,
                                  both tokens df<=2 with >=1 at df==1; route T
                                  >=3 agreeing tokens with >=1 df==1 defining
                                  token; unique-best over ALL spine points
                                  incl. mapped — duplicate coverage skips;
                                  the GENERIC-META blocklist cannot anchor;
                                  the structural STOP carries the P24
                                  additions) PLUS the two P27 MAPS OF RECORD —
                                  exactly the artifact class the P24/P26
                                  closeouts named as the honest-ladder unlock:

    (1) the TERMINOLOGY MAP of record (scripts/p27/term_map.json, committed at
        filing): phrase-level US->UK normalisation applied to the TITLE before
        tokenisation — slope->gradient, scientific notation->standard form,
        factoring/factorize->factorising. The df1 defining-token law is UNCHANGED
        (the map only makes the tokens agreeable; it does not lower the bar —
        the P24 law "the US-terminology remainder binds only where the tokens
        agree" gets its named map).

    (2) the TRANSFORMATION-ROUTE TABLE of record (the section map for the 5.2
        family — 12 points per maths course, 24 of the 169 owner-scoped):
        fires ONLY when the standard gate found nothing AND the title carries a
        transformation-type token (rotation/reflect/translate/enlarge/describe
        transformations) AND no GRAPH-frame token (graph/function/curve/trig) —
        the transformations-of-graphs polysemy class (3.3B/C) dies at the frame
        guard and rides the standard gate. Candidates = the type family
        (rotation -> 5.2A/B/C, reflection -> 5.2D/E, translation -> 5.2F/G/H,
        enlargement -> 5.2J/K/L, describe -> 5.2M); the bind needs >=1 QUALIFIER
        token (a non-type-token agreement) and the strict unique-best inside the
        family; ties skip (the P26 ambiguity laws); bound codes skip as
        duplicate coverage.

  Multi-board law                — the fiifi dual-side precedent: board-tokenless
                                  UK GCSE maths faces ride the token gate;
                                  boardMismatch disclosed True per the title-only
                                  posture.

Exactly-once disposition of all pool uploads, 0 collisions machine-checked.
Outputs work/p27/: tier-b.json, judgment.json, skips.json, judgment_summary.json
"""
import json, os, re, datetime
from collections import Counter

RES = "/home/z/my-project/repos/syllabai-resources"
HUB = "/home/z/my-project/repos/syllabai-v2-fresh/apps/hub"
WORK = "/home/z/my-project/work/p27"
UTC = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
os.makedirs(WORK, exist_ok=True)

POOLS = json.load(open(os.path.join(WORK, "p27_pools.json")))["pools"]

ICT = "igcse-ict-17"
MAH = "igcse-maths-a-18-higher"
MAF = "igcse-maths-a-18-foundation"
TARGETS = [ICT, MAH, MAF]
for course in TARGETS:
    assert os.path.exists(f"{HUB}/spines/{course}.json"), f"missing {course}"

MATHS_POOLS = [
    "maths-ascent", "the-maths-habit", "gcse-maths-rocket", "mr-mathematics",
    "the-maths-guy", "maths-tutor-tom", "jedmaths", "jacks-maths",
    "maths-with-melissa", "msjohnsonmaths", "mr-scott-maths", "ace-maths",
    "mrpearcemaths", "the-math-club", "justus-math-stat-tutor", "numberninja",
    "the-calculator-guide", "mrmaisonet", "brian-mclogan", "lets-do-math",
    "math-defined", "the-primary-classroom", "1st-class-maths",
    "the-gcse-maths-tutor", "corbettmaths", "maths-genie",
    "marios-math-tutoring", "the-maths-prof", "minity-maths", "addvance-maths",
    "khan-academy", "brainstorm-maths-science",
]
ICT_POOLS = ["learnfree", "branch-education", "chester-tugwell"]
POOL_COURSES = {}
for slug in MATHS_POOLS:
    POOL_COURSES[slug] = [MAH, MAF]
for slug in ICT_POOLS:
    POOL_COURSES[slug] = [ICT]
assert set(POOL_COURSES) == {p["slug"] for p in POOLS}, (
    set(POOL_COURSES) ^ {p["slug"] for p in POOLS})

# ---------------------------------------------------------------- the P27 terminology map of record
TERM_MAP_PATH = os.path.join(RES, "Videos", "scripts", "p27", "term_map.json")
TERM_MAP = json.load(open(TERM_MAP_PATH))

def apply_term_map(title):
    t = title or ""
    for rule in TERM_MAP["phraseRules"]:
        t = re.sub(rule["pat"], rule["rep"], t, flags=re.I)
    return t

# ---------------------------------------------------------------- spine parses
def spine_points(course):
    s = json.load(open(f"{HUB}/spines/{course}.json"))
    pts = [n for n in s["curriculum"]["nodes"] if n["family"] == "SPEC_POINT"]
    tops = [n for n in s["curriculum"]["nodes"] if n["family"] == "TOPIC"]
    subs = [n for n in s["curriculum"]["nodes"] if n["family"] == "SUBTOPIC"]
    return pts, tops, subs

ICT_PTS, ICT_TOPS, ICT_SUBS = spine_points(ICT)
MAH_PTS, MAH_TOPS, MAH_SUBS = spine_points(MAH)
MAF_PTS, MAF_TOPS, MAF_SUBS = spine_points(MAF)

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
# the P24 GENERIC-META blocklist of record (unchanged — the meta tokens cannot anchor)
GENERIC_META = {"example", "examples", "formula", "formulas", "course", "training",
                "introduction", "intro", "tutorial", "basics", "recap",
                "walkthrough", "guide", "explained", "practice"}

def _stem(w):
    if w.endswith("ies") and len(w) > 5:
        return w[:-3] + "y"
    if w.endswith("s") and not w.endswith("ss") and len(w) > 3:
        return w[:-1]
    return w

def toks(s):
    out = []
    for w in re.findall(r"[a-z0-9]+", apply_term_map(s).lower()):
        if w in STOP or len(w) <= 2 or w in GENERIC_META:
            continue
        out.append(_stem(w))
    return out

def seq_toks(s):
    out = []
    for w in re.findall(r"[a-z0-9]+", apply_term_map(s).lower()):
        if w in STOP or len(w) <= 2 or w in GENERIC_META:
            continue
        out.append(_stem(w))
    return out

def build_df(points):
    df = Counter()
    for p in points:
        for w in set(toks(p.get("title") or "")):
            df[w] += 1
    return df

ICT_DF, MAH_DF, MAF_DF = build_df(ICT_PTS), build_df(MAH_PTS), build_df(MAF_PTS)
ICT_TOKS = {p["code"]: set(toks(p.get("title") or "")) for p in ICT_PTS}
MAH_TOKS = {p["code"]: set(toks(p.get("title") or "")) for p in MAH_PTS}
MAF_TOKS = {p["code"]: set(toks(p.get("title") or "")) for p in MAF_PTS}

def bigrams_of(tk):
    return list(zip(tk, tk[1:]))

def build_bigrams(points):
    bi = {}
    for p in points:
        bi[p["code"]] = set(bigrams_of(seq_toks(p.get("title") or "")))
    return bi

ICT_BI, MAH_BI, MAF_BI = build_bigrams(ICT_PTS), build_bigrams(MAH_PTS), build_bigrams(MAF_PTS)

# current bound points (dedup + duplicate-coverage law)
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
    r"grade\s*[1-8]\b|elementary|kindergarten|\bC[1-4]\b|\bFP[1-3]\b|\bP[1-5]\b|\bM[12]\b|\bS[12]\b|"
    r"\bGCE\b|\bNCEA\b|regents\b", re.I)
# the P27 SA-grades class: grade 9..12 WITHOUT any UK token (Kevinmathscience /
# Jacob Sichamba; UK 'grade 9' advice rides the guidance gate instead)
RE_UK_TOK = re.compile(r"gcse|igcse|4ma1|edexcel|edxcel|\bks[34]\b|key stage", re.I)
RE_GRADE_SA = re.compile(r"grade\s*(9|1[012])\b", re.I)
RE_EDEXCEL_TOK = re.compile(r"edexcel|edxcel|\bigcse\b|\b4ma1\b|\bpearson\b", re.I)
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
RE_MEGA = re.compile(r"all of|everything (about|you need)|whole of|entire|complete revision|"
                     r"all topics|mega|cram|in one video|in 1 video", re.I)
RE_REVIEW_REG = re.compile(r"\breview\b|\brevision\b|\brevising\b|\brecap\b|\bsummar(y|ise|ize)\b", re.I)

# the P27 transformation route table of record (the section map for the 5.2 family)
TRANSFORM_TYPE_TOK = re.compile(r"rotat|reflect|translat|enlarg|transformation", re.I)
GRAPH_FRAME = re.compile(r"\bgraph|\bfunction|f\(x\)|\bcurve\b|trigonometr|\bsin\b|\bcos\b|\btan\b|\bexp\b|\blog\b|e\^", re.I)
TRANSFORM_FAMILY = {
    "rotation": {"5.2A", "5.2B", "5.2C"},
    "reflection": {"5.2D", "5.2E"},
    "translation": {"5.2F", "5.2G", "5.2H"},
    "enlargement": {"5.2J", "5.2K", "5.2L"},
    "describe": {"5.2M"},
}

# the P27 run-1 frame guards of record (the audit trail)
RE_MATRIX = re.compile(r"\bmatrix|\bmatrices\b", re.I)
RE_3D = re.compile(r"\b3d\b|three-dimension", re.I)
RE_MEASURES = re.compile(r"\barea\b|\bperimeter\b", re.I)
RE_CALC = re.compile(r"derivativ|differentiat|calculus|tangent|secant|extrema|extremum|logarith|\bln\b|\bmax\b|\bmin\b|integral|integrat|synthetic|settlement", re.I)
RE_PLOT_FRAME = re.compile(r"\bplot|\bdraw|sketch", re.I)
CALC_POINTS_H = {"2.8B", "2.2A", "2.2E", "3.3G"}

def frame_check(course, code, title):
    """The P27 run-1 audit frame guards (each is a disclosed wrong-class correction):
    (1) the F no-calculus frame — every calculus/log/optimisation face is off-spine
        on the Foundation course;
    (2) the H calculus-frame polysemy guard on the interval-convention/expansion/
        straight-line-gradient points (the 'closed interval max-min' and 'expand a
        logarithmic expression using the product rule' classes);
    (3) the function-algebra flood guard on F 3.3I (df('function')==1 on the F
        spine — the P25 subject-name df1-flood law analog; the bind needs a
        plot/draw/sketch frame token);
    (4) the matrix/3D/measures frames on the 5.2 family (the matrix-transformation,
        rotating-2D-in-3D and area-perimeter-of-enlarged-shapes classes)."""
    if course == MAF and RE_CALC.search(title):
        return "off-spine calculus/log frame (the F no-calculus frame guard — the P27 run-1 audit class)"
    if course == MAH and code in CALC_POINTS_H and RE_CALC.search(title):
        return "calculus-frame polysemy class (the P27 2.8B/2.2A/2.2E/3.3G frame guard — the run-1 audit class)"
    if course == MAF and code == "3.3I" and not RE_PLOT_FRAME.search(title):
        return "function-algebra flood class (the F 3.3I plot-frame guard — df('function')==1 on the F spine, the P25 subject-name df1-flood law analog; the run-1 audit class)"
    if code.startswith("5.2"):
        if RE_MATRIX.search(title):
            return "matrix-transformation frame (the A-level/further-maths matrix class — no matrix content in the 4MA1 spine; the run-1 audit class)"
        if RE_3D.search(title):
            return "3D-rotation frame (the rotating-2D-shapes-in-3D class — no 3D content in the 4MA1 spine; the run-1 audit class)"
        if RE_MEASURES.search(title):
            return "measures-after-enlargement frame (the area-perimeter-of-enlarged-shapes class — no such spine point; the run-1 audit class)"
    return None

def family_of(title):
    """The transformation-type candidates of the title (route-table key)."""
    t = apply_term_map(title).lower()
    fams = set()
    if re.search(r"rotat", t):
        fams.add("rotation")
    if re.search(r"reflect|mirror", t):
        fams.add("reflection")
    if re.search(r"translat", t):
        fams.add("translation")
    if re.search(r"enlarg", t):
        fams.add("enlargement")
    if re.search(r"transformation", t) and re.search(r"describ|complete", t):
        fams.add("describe")
    return fams

def transform_route(tt, title, pts_by_code, df, bound_set):
    """The P27 transformation route table: candidates = the type family; the bind
    needs >=1 qualifier token (a non-type-token agreement); strict unique-best
    inside the family; ties skip; bound codes skip as duplicate coverage."""
    fams = family_of(title)
    if not fams or GRAPH_FRAME.search(title):
        return None
    cands = set()
    for f in fams:
        cands |= {c for c in TRANSFORM_FAMILY[f] if c in pts_by_code}
    if not cands:
        return None
    TYPE_STEMS = {"rotation", "rotat", "rotate", "reflect", "reflection", "mirror", "translation",
                  "translate", "translating", "enlargement", "enlarge", "transformation"}
    scored = []
    for code in cands:
        ptoks = pts_by_code[code]
        agree = tt & ptoks
        qual = {w for w in agree if w not in TYPE_STEMS}
        if not qual:
            continue  # the bare-type-token title ("Enlargements") carries no point evidence
        scored.append((len(agree), code, agree))
    if not scored:
        return None
    scored.sort(reverse=True)
    if len(scored) > 1 and scored[1][0] == scored[0][0]:
        return None  # tie inside the family — the P26 ambiguity laws
    top_score, code, agree = scored[0]
    if code in bound_set:
        return None  # duplicate coverage
    all_le2 = all(df[w] <= 2 for w in agree)
    return (code, "medium" if all_le2 else "low", agree, "transform-route")

def best_point_match(title_toks, title_bigrams, toks_by_code, bigrams_by_code, df, bound_set):
    """The committed P24 ladder, unchanged: route B the verbatim adjacent bigram
    (both tokens df<=2, >=1 at df==1) unique-best; route T >=3 agreeing tokens
    with >=1 df==1 defining token, unique strictly-best over ALL points (mapped
    included — duplicate coverage skips); the GENERIC-META tokens cannot anchor."""
    def score_set(agree):
        return sum(1 for w in agree if df[w] <= 2) * 10 + sum(1 for w in agree if df[w] > 2)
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
                return None
            return (code, "medium", bscored[0][2], "bigram")
        return None
    scored = []
    for code, ptoks in toks_by_code.items():
        agree = title_toks & ptoks
        if len(agree) < 3:
            continue
        if not any(df[w] == 1 for w in agree):
            continue
        scored.append((score_set(agree), code, agree))
    if not scored:
        return None
    scored.sort(reverse=True)
    top_score, top_code, top_agree = scored[0]
    if len(scored) > 1 and scored[1][0] == top_score:
        return None
    if top_code in bound_set:
        return None
    all_le2 = all(df[w] <= 2 for w in top_agree)
    return (top_code, "medium" if all_le2 else "low", top_agree, "token")

# ---------------------------------------------------------------- pool routing
resolve = {r["slug"]: r for r in json.load(open(os.path.join(WORK, "resolve.json"))) if r["status"] == "resolved"}

tier_b, skips = [], []
judgment = {c: [] for c in TARGETS}
routed_ids = set()
per_course_new_points = {c: set() for c in TARGETS}

def skip(prov, vid, title, reason):
    skips.append({"video": vid, "title": title[:160], "provider": prov, "reason": reason})

def route(course, vid, prov, specs_list, confidence, reason):
    judgment[course].append({"id": vid, "provider": prov, "action": "keep",
                             "specs": specs_list, "confidence": confidence, "reason": reason})

def gate_skip_reason(title, course):
    if RE_PROMO.search(title):
        return "channel promo/meta content"
    if RE_META.search(title):
        return "meta announcement (admin/newsletter/celebration)"
    if RE_GUIDE.search(title):
        return "guidance/advice/exam-tips register"
    if RE_MEGA.search(title):
        return "mega-revision overclaim class (the P22 topic-overclaim gate)"
    if RE_PAPER.search(title):
        return "paper-question register (session/past-paper/question-tokened — the P22 4MA1-H lesson of record)"
    if RE_GRADE_SA.search(title) and not RE_UK_TOK.search(title):
        return "NT-board/other-qualification register (the P27 SA-grades class — grade 9..12 with no UK token)"
    if RE_NT.search(title) and not RE_EDEXCEL_TOK.search(title):
        return "NT-board/other-qualification register (AQA-only/OCR-only/IB/GED/SAT/CBSE/US-elementary — no UK token rides)"
    return None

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
            skip(prov, vid, title, "intra-P27 duplicate upload (first pool of record keeps the disposition)")
            continue
        kept = False
        frame_rsns = []
        for course in POOL_COURSES[slug]:
            if kept:
                break
            gsr = gate_skip_reason(title, course)
            if gsr:
                continue
            tt = set(toks(title))
            tb = set(bigrams_of(seq_toks(title)))
            if course == MAH:
                toks_by_code, bigrams_by_code, df = MAH_TOKS, MAH_BI, MAH_DF
            elif course == MAF:
                toks_by_code, bigrams_by_code, df = MAF_TOKS, MAF_BI, MAF_DF
            else:
                toks_by_code, bigrams_by_code, df = ICT_TOKS, ICT_BI, ICT_DF
            bm = best_point_match(tt, tb, toks_by_code, bigrams_by_code, df, bound[course])
            if bm:
                code, conf, agree, kind = bm
                fr = frame_check(course, code, title)
                if fr:
                    frame_rsns.append(fr)
                    continue
                route(course, vid, prov, [code], conf,
                      f"topic-lecture gate ({kind} route of the committed P24 ladder, unique best {code}): evidence {sorted(w for w in agree)}")
                routed_ids.add(vid); kept = True
                per_course_new_points[course].add(code)
                continue
            if course in (MAH, MAF):
                tr = transform_route(tt, title, toks_by_code, df, bound[course])
                if tr:
                    code, conf, agree, kind = tr
                    fr = frame_check(course, code, title)
                    if fr:
                        frame_rsns.append(fr)
                        continue
                    route(course, vid, prov, [code], conf,
                          f"transformation-route table (the P27 section map of record, {kind}, unique best {code} inside the type family): evidence {sorted(w for w in agree)}")
                    routed_ids.add(vid); kept = True
                    per_course_new_points[course].add(code)
                    continue
        if not kept:
            rsn = None
            for course in POOL_COURSES[slug]:
                rsn = gate_skip_reason(title, course)
                if rsn:
                    break
            skip(prov, vid, title, rsn or (frame_rsns[0] if frame_rsns else None) or "no honest binding at the committed bar (the P24 distinctive-token ladder: no unique-best token agreement at the >=3-token/df1 shape; the transformation route fired only with a qualifier and a unique best)")

# ---------------------------------------------------------------- disposition
pool_counts = {}
for p in POOLS:
    rec = resolve.get(p["slug"])
    if rec and os.path.exists(os.path.join(WORK, f"{p['slug']}_up.tsv")):
        pool_counts[p["slug"]] = sum(1 for _ in open(os.path.join(WORK, f"{p['slug']}_up.tsv")))

n_uploads = sum(pool_counts.values())
n_skips = len(skips)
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
    "disposition": f"{n_uploads:,} P27 pool uploads ({sum(1 for p in POOLS if p['slug'] in pool_counts)} filed pools, 0 un-adjudicated admissions) = routed + skips, exactly-once",
    "termMapOfRecord": TERM_MAP["name"],
    "routeTablesOfRecord": ["transformation-route table (the 5.2 section map)", "the committed P24 ladder"],
}
json.dump(out, open(os.path.join(WORK, "judgment_summary.json"), "w"), indent=1)
json.dump(tier_b, open(os.path.join(WORK, "tier-b.json"), "w"), indent=1)
json.dump(judgment, open(os.path.join(WORK, "judgment.json"), "w"), indent=1)
json.dump(skips, open(os.path.join(WORK, "skips.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
print("\nskip classes:")
for k, v in skip_by_class.most_common():
    print(f"  {v:6,}  {k}")
print("\nnew points per course:")
for c, pts in per_course_new_points.items():
    print(f"  {c}: {len(pts)} -> {sorted(pts)[:40]}")
