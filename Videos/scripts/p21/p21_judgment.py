#!/usr/bin/env python3
"""P21 judgment: route the 9 admitted residual-wave pools (4,225 uploads) onto the
owner-scoped spine. Owner order this session: "proceed with the next residual wave
(P21) targeting the geography-19 and IAL-science gap" (2026-11-28) — the wave order
admits the 9 filed pools per the P15/P17/P18/P19/P20 convention and opens the
judgment gate; the filing tranche rode resources PR #369.

The P15/P17/P18/P19/P20 gate ladder unchanged, scoped to the registers the pools
honestly carry (the P20 TARGETS convention — the owner's four named deficits drove
the SWEEP; routing follows the pool registers):

  Tier B   paper-code anchors   — the WCH/WPH/WBI IAL unit + session/paper/question
                                 evidence class (the P14 Assil law + the P20
                                 question-set/specimen amendment + the spaced-NN
                                 form WITH the P21 unit-mapping correction, see the
                                 amendment below); the old-GCE Edexcel papers ride
                                 the P9 IAL-cross-register law (the P14
                                 ExamSolutions precedent); the WBI unit-revision
                                 register ('ALL unit 1 edexcel ial biology').

  Tier A   spec rows            — the distinctive-token ladder (section-marker
                                 narrowing with the label-agreement gate, verbatim
                                 section-name binding with the topic-overclaim
                                 re-adjudication gate, deduped distinctive-token
                                 binds df<=3 on the stemmed vocabulary, the
                                 four-gate topic-lecture class) over the IAL faces,
                                 the CIE-IGCSE lesson register (zainul's
                                 0620/0625 lesson series + the topic-only
                                 physics/chemistry question classes), thinka's
                                 multi-board lesson rows (the IAL + 9700 dual-face
                                 bind where the title names both, the fiifi law),
                                 and the combined/co-ordinated faces (the 0653
                                 subject-face law + the 0654 section-scoped
                                 register).

P21 disclosed amendment of record: the spaced-NN unit mapping is corrected to the
honest law (WCH/WBI/WPH 11-16 -> units 1-6 via n-10; 01-06 -> units 1-6 via n;
21-26 -> units 1-6 via n-20). The P19/P20 shipped spaced rows carry the old
pairing label ('WPH 16 ... unit 1' et al.) — disclosed NOT re-opened (the lane
ledger in the content files stays the at-rest source of truth; correcting shipped
rows is an owner-replay decision, not a lane decision; the hub test pins count
rows, not labels, so the at-rest pins are unaffected).

Scope discipline of record: the CIE-IGCSE remainder of zainul-arfeen-ial and the
Cambridge-9700 face of thinka route honestly onto their named faces (the P20
TARGETS convention — burning bindable titles as 'out of scope' would violate the
nothing-silently-dropped duty); the OxfordAQA YBI11/YCH/YPH register has no video
spine course (the books YCH11/YPH11 class) and skips honest; igcse-geography-19
stays a target with the honest expectation of 0 binds (no pool carries the 4GE1
register — the four-sweep scarcity call of record).

Exactly-once disposition of all 4,225 accounts, 0 collisions machine-checked.
Outputs work/p21/: tier-b.json, judgment.json, skips.json, judgment_summary.json
"""
import json, os, re, datetime
from collections import Counter

RES = "/home/z/my-project/worktrees/p21-judgment"
HUB = "/tmp/hub-main-p21/apps/hub"
WORK = "/home/z/my-project/work/p21"
UTC = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
os.makedirs(WORK, exist_ok=True)

JUDGMENT_POOLS = ["zainul-arfeen-ial", "thinka", "fpl-physics", "naturalsciencesolution",
                  "infinity-maths-pro", "gorkem-cavli", "n-ali", "that-physics-guy",
                  "physics-with-dibdabbs"]

TARGETS = [
    # the owner-named P21 scope (2026-11-28)
    "igcse-geography-19",
    "ial-chemistry-17", "ial-biology-18", "ial-physics-19",
    # the honest registers the filed pools carry (the P20 TARGETS convention):
    # zainul's CIE-IGCSE lesson series + thinka's Cambridge-9700 face
    "cie-igcse-chemistry-23", "cie-igcse-physics-23",
    "cie-igcse-science-combined-science-23-biology",
    "cie-igcse-science-combined-science-23-chemistry",
    "cie-igcse-science-combined-science-23-physics",
    "cie-igcse-science-co-ordinated-sciences-double-award-23-biology",
    "cie-igcse-science-co-ordinated-sciences-double-award-23-chemistry",
    "cie-igcse-science-co-ordinated-sciences-double-award-23-physics",
    "cie-a-level-biology-25",
]

P4_CHILDREN = set(json.load(open(f"{RES}/Videos/drafts/_p4/inheritance-map.json"))["parents"].keys())
P21B = [c for c in TARGETS if c in P4_CHILDREN]
for course in TARGETS:
    assert os.path.exists(f"{HUB}/content/{course}/curriculum.json"), f"missing {course}"

specs_spine = {}
for course in TARGETS:
    nodes = json.load(open(f"{HUB}/content/{course}/curriculum.json"))["nodes"]
    topic_of, cur = {}, None
    for n in nodes:
        if n["family"] == "TOPIC":
            cur = n["title"]
        topic_of[n["code"]] = cur
    specs_spine[course] = {"nodes": nodes, "topic_of": topic_of}

STOP = set("""the a an of and or to in on for with your how what why when from as is are be
you i we they it its their our my this that these those at by not no do does using use
explained simply vs versus part guide tips tricks answer answering level levels as a2 igcse
cambridge international caie complete full everything need know revision exam exams
prepare preparation skill skills study lesson lectures lecture course class class-watcher
watch before september october november may june feb march oct nov jun jan uk etc new
updated best top must topics topic questions question paper papers past as-level solved
solution walkthrough selected crash practice problems problem basics intro introduction
overview basic further maths math physics chemistry biology economics economic business
accounting accounts computer science 9701 9708 9709 9702 9700 9706 9609 9618 0478 0580
0606 0500 0455 9608 0620 0625 0610 2281 4024 5070 5090 5124 2210 0452 0455 0680 8291 0417
4it0 4it1 4ge0 4ge1 4ma1 4mb1 4bs1 4xm 0475 0653 0654 0460 9231 4037 4040 0450 0413 0607
4ch1 4bi1 4ph1 4sd0 4wch1 4wch2 4wm1 4wm2 wph wbi wch wit wec ybi11 ych11 yph11 9610
p1 p2 p3 p4 p5 p6 m1 m2 s1 s2 fp1 fp2 fp3 c1 c2 c3 c4 c12 c34 edexcel ocr aqa gcse
lesson lect tutorial tutorials mcq mcqs doubts assignment exercise exercises
olevel olevels archived shorts wph11 wph12 wph13 wph14 wph15 wph16 wch11 wch12 wch13
wch14 wch15 wch16 wbi11 wbi12 wbi13 wbi14 wbi15 wbi16 oxfordaqa pearson""".split())

def toks14(s):
    out = []
    for w in re.findall(r"[a-z0-9]+", s.lower()):
        if w in STOP or len(w) <= 2:
            continue
        if w.endswith("ies") and len(w) > 5:
            w = w[:-3] + "y"
        elif w.endswith("s") and not w.endswith("ss") and len(w) > 3:
            w = w[:-1]
        out.append(w)
    return out

for course in TARGETS:
    df = Counter()
    for n in specs_spine[course]["nodes"]:
        for w in set(toks14(n["title"] or "")):
            df[w] += 1
    specs_spine[course]["df"] = df
    specs_spine[course]["pts"] = [n for n in specs_spine[course]["nodes"] if n["family"] == "SPEC_POINT"]
    specs_spine[course]["subs"] = [n for n in specs_spine[course]["nodes"] if n["family"] == "SUBTOPIC"]
    specs_spine[course]["topics"] = [n for n in specs_spine[course]["nodes"] if n["family"] == "TOPIC"]

TDF = {}
for course in TARGETS:
    c = Counter()
    for n in specs_spine[course]["nodes"]:
        if n["family"] in ("TOPIC", "SUBTOPIC"):
            for w in set(toks14(n["title"] or "")):
                c[w] += 1
    TDF[course] = c

def sub_points(course, subcode):
    num = subcode.split(":")[-1].replace("SUB", "")
    return [p for p in specs_spine[course]["pts"] if re.match(rf"^{re.escape(num)}\.\d+$", p["code"])]

def topic_points(course, topic_title):
    return [p for p in specs_spine[course]["pts"] if specs_spine[course]["topic_of"].get(p["code"]) == topic_title]

def best_point(course, title, max_df=3):
    vt = set(toks14(title))
    best, best_score = None, 0
    for p in specs_spine[course]["pts"]:
        pt = set(toks14(p["title"] or ""))
        if not pt:
            continue
        hits = vt & pt
        if not hits:
            continue
        dmax = max(specs_spine[course]["df"].get(w, 99) for w in hits)
        distinctive = [w for w in hits if specs_spine[course]["df"].get(w, 99) <= max_df]
        score = len(distinctive) * 10 + len(hits)
        if len(distinctive) >= 2 or (len(hits) >= 3 and dmax <= 6):
            if score > best_score:
                best, best_score = (p, sorted(hits), dmax, len(hits)), score
    return best

def norm_stop(s):
    s = re.sub(r"[^a-z0-9]+", " ", s.lower())
    return " " + " ".join(w for w in s.split() if w not in STOP and len(w) > 2) + " "

def split_fields(title):
    return [x.strip() for x in re.split(r"\|+|[-\u2013\u2014]+", title) if x.strip()]

def section_by_field(course, title):
    fields = [norm_stop(re.sub(r"\([^)]*\)", " ", f)) for f in split_fields(title)]
    best = None
    for n in specs_spine[course]["nodes"]:
        if n["family"] not in ("TOPIC", "SUBTOPIC"):
            continue
        nt = norm_stop(n.get("title") or "")
        if len(nt.strip()) >= 8 and any(nt == f for f in fields):
            if best is None or (n["family"] == "SUBTOPIC" and best["family"] != "SUBTOPIC"):
                best = n
    if not best:
        return None
    if best["family"] == "TOPIC":
        pts = topic_points(course, best.get("title"))
    else:
        pts = sub_points(course, best["code"])
    return (best, pts) if pts else None

def topic_by_unique_token(course, title):
    vt = set(toks14(title))
    vt_stripped = " " + " ".join(re.findall(r"[a-z0-9]+", title.lower())) + " "
    best = None
    for n in specs_spine[course]["nodes"]:
        if n["family"] != "TOPIC":
            continue
        tset = set(toks14(n["title"] or ""))
        subtoks, seen = set(), False
        for m in specs_spine[course]["nodes"]:
            if m is n:
                seen = True
                continue
            if seen and m["family"] == "TOPIC":
                break
            if seen and m["family"] == "SUBTOPIC":
                subtoks |= set(toks14(m["title"] or ""))
        scope = tset | subtoks
        hits = vt & scope
        uniq = [w for w in hits if TDF[course].get(w, 99) <= 1]
        tpair = sorted(w for w in hits if w in tset and TDF[course].get(w, 99) <= 1)
        cls = None
        tt = re.sub(r"[^a-z0-9 ]+", " ", (n["title"] or "").lower())
        tt = " " + " ".join(w for w in tt.split() if w not in STOP and len(w) > 2) + " "
        if len(tt.strip()) >= 8 and tt in vt_stripped:
            cls = "verbatim"
        elif len(uniq) >= 2:
            cls = "multi-uniq"
        elif len(uniq) == 1 and uniq[0] in tset:
            cls = "title-token"
        elif len(tpair) >= 2:
            cls = "title-pair"
        if cls and (best is None or len(uniq) + len(tpair) > len(best[1]) + len(best[2])):
            best = (n["title"], uniq or tpair, sorted(hits), cls)
    return best

def _stem(w):
    for suf in ("ies", "es", "s"):
        if w.endswith(suf) and len(w) > len(suf) + 2:
            return w[: -len(suf)]
    return w

def token_agreement(title, node_title):
    a = set(_stem(w) for w in toks14(title))
    b = set(_stem(w) for w in toks14(node_title or ""))
    if not a or not b:
        return 0.0, 0
    inter = a & b
    return len(inter) / len(a), len(inter)

def sub_by_num(course, a, b):
    num = f"{a}.{b}"
    return next((s for s in specs_spine[course]["subs"] if s["code"].split(":")[-1].replace("SUB", "") == num), None)

def topic_at_index(course, n):
    for t in specs_spine[course]["topics"]:
        m = re.search(r"-T[A-Z]?(\d+)$", t["code"])
        if m and int(m.group(1)) == n:
            return t
    return None

def section_marker(course, title):
    m = re.search(r"\b(\d{1,2})\.(\d{1,2})\s", title + " ")
    if not m:
        m2 = re.search(r"(?<!\d)(\d{1,2})[-\u2013](\d{1,2})(?![\d.])", title)
        if m2:
            s2 = sub_by_num(course, m2.group(1), m2.group(2))
            if s2:
                frac, ninter = token_agreement(title, s2["title"])
                if frac >= 0.3 and ninter >= 1:
                    pts = sub_points(course, s2["code"])
                    if pts:
                        return (f"{m2.group(1)}.{m2.group(2)}", s2, pts)
        return None
    num = f"{m.group(1)}.{m.group(2)}"
    subs = [s for s in specs_spine[course]["subs"] if s["code"].split(":")[-1].replace("SUB", "") == num]
    if subs:
        tail = title[m.end():].strip(" -:|\u2013\u00a0\t")
        if tail and re.search(r"[A-Za-z]{3}", tail):
            frac, ninter = token_agreement(tail, subs[0]["title"])
            if frac < 0.3 or ninter < 1:
                subs = []
    if subs:
        pts = sub_points(course, subs[0]["code"])
        if pts:
            return (num, subs[0], pts)
    return None

# ---------------------------------------------------------------- registers
RE_SESSION = re.compile(
    r"(may\s*[/ ]?\s*june|oct(?:ober)?\s*[/ -]?\s*nov(?:ember)?|feb(?:ruar)?y?\s*[/ -]?\s*mar(ch)?\.?"
    r"|\b(jan|jun|nov|feb|mar)\w*\s+20\d\d|20\d\d\s+(jan|jun|nov|feb|mar)|\b(jan|jun|nov|feb|mar)\s*20\d\d"
    r"|\b(?:ON|MJ|FM|F/M|M/J|O/N)[ ]?20?\d\d\b|_(?:s|w|q)\d{2}_|/M/J/\d{2}|/O/N/\d{2}|/F/M/\d{2}"
    r"|\b(?:may|june|oct|nov)\s*20\d\d|\b(Winter|Summer)\s+(session\s+)?20\d\d\b|\bm/j\b|\bo/n\b|\bqp\b|\bW1[1-9]\b|\bS1[1-9]\b|\bM1[1-9]\b)", re.I)
RE_SOLVED = re.compile(r"solved|solution|walkthrough|past[- ]?paper|qp\s*_?\d|mark scheme|\bQ\s?\d|\bQ\(|question\s*\d|exam questions?|predictions?!? paper|\bcomplete\b|paper\s*\d", re.I)
RE_GUIDE = re.compile(
    r"tips|tricks?\b|ace your|how to (ace|finish|overcome|stop|prepare|revise|get full|write|score|answer|pass)|how (do i|this student|did paper)|"
    r"survival guide|preparation course|orientation|watch (this|before)|podcast|success|result day|"
    r"interview|\bvision\b|challenge|parents? of|\bupdates?\b(?!\s*(?:&|and|to)\s+(?:software|devices|systems))|tour|platform|worried|nervous|resit|message|"
    r"days? left|30 days|60 days|join now|score an a\*|a\* in|game.?chang|blended|covid|"
    r"studysmart|aitutor|revision in|month left|marking schemes|what you (need|can)|can't miss|"
    r"paper breakdown|important topics|fix of|lifesaver|one thing|stress|focus on what|predictions?!"
    r"|sneak preview|live class|whatsapp|daily dose|the reality of|full marks|made easy|sneak peek"
    r"|you (need to|must) know|don't let|i won't let|checklist|shortcuts?\b|exam saving|mock exams?\b", re.I)
RE_OLEVEL = re.compile(r"\bO\s?-?\s?Levels?\b|\bOL\b|\b4024\b|\b2281\b|\b5070\b|\b5090\b|\b5124\b|\b2210\b|\b4037\b|\b4040\b|\b7707\b|\b7115\b", re.I)
RE_NT_BOARD = re.compile(r"\bAQA\b|\bOCR\b|\bIB\b|\bNCERT\b|\bCBSE\b|\bISC\b|\bJEE\b|\bNEET\b|\bKS[1-4]\b|\bAP\b|\bSAT\b|\bMEI\b|\bMYP\b|\bH2\b", re.I)
RE_0610 = re.compile(r"\b0?610\b|\b0973\b|\b5090\b", re.I)
RE_0620 = re.compile(r"\b0620\b|\b0971\b", re.I)
RE_0625 = re.compile(r"\b0625\b|\b0972\b", re.I)
RE_0452 = re.compile(r"\b0452\b|\b0985\b", re.I)
RE_0455 = re.compile(r"\b0455\b", re.I)
RE_0460 = re.compile(r"\b0460\b|\b0976\b|IGCSE\s+Geography", re.I)
RE_4GE1 = re.compile(r"\b4GE1\b|International\s+GCSE\s+Geography|Edexcel\s+i?GCSE\s+Geography", re.I)
RE_WPH = re.compile(r"\bWPH\s?\d?\d?\b|\bWPH0\d\b|IAL\s+[Pp]hysics|IAS\s+[Pp]hysics|IA2\s+[Pp]hysics|edexcel\s*IAL\s*[Pp]hysics|IAL\s*[Ee]dexcel\s*[Pp]hysics|[Ee]dexcel\s*[Pp]hysics\s*A[-\s]?[Ll]evel", re.I)
RE_WBI = re.compile(r"\bWBI\s?\d?\d?\b|IAL\s+[Bb]iology|IAS\s+[Bb]iology|IA2\s+[Bb]iology|edexcel\s*ial\s*biolog", re.I)
RE_WCH = re.compile(r"\bWCH\s?\d?\d?\b|IAL\s+[Cc]hemistry|IAS\s+[Cc]hemistry|IA2\s+[Cc]hemistry|IAL\s*(A2|AS)\s*[Cc]hem", re.I)
RE_OXFORDAQA = re.compile(r"\bY(BI|CH|PH)\d{2}\b|Oxford\s?AQA|\b9610\b", re.I)
RE_9700 = re.compile(r"\b9700\b", re.I)
RE_IAL_ANY = re.compile(r"\bIAL\b|\bIAS\b|\bIA2\b|International\s+A[-\s]?[Ll]evel", re.I)
RE_IGCSE_TOK = re.compile(r"\bIGCSE\b|international\s+GCSE", re.I)
RE_PROMO = re.compile(r"register now|onsite classes|onsite class|money well spent|subscribe|follow (me|us)|visit (our|my)|\bemotional\b|new (course|batch)|enrol|admissions? open|tuition|#GP\w*|is live!|batch registration|are (live|open)|join (now|business|the)|workshop highlights|campus", re.I)
RE_META = re.compile(r"grade boundar|threshold|timetable|teacher profile|birthday|thanks for (all|your)|2000 subs|celebrat|speedrun|farewell|teacher'?s day|graduation|good bye session|monthly assessment", re.I)
RE_REVISION_SERIES = re.compile(r"last minute revision|complete unit|all unit", re.I)
RE_0653 = re.compile(r"\b0653\b|\b5129\b|[Cc]ombined\s*[Ss]cience", re.I)
RE_0654 = re.compile(r"\b0654\b|[Cc]o-?ordinated|[Dd]ouble\s*[Aa]ward", re.I)
RE_0654_SEC = re.compile(r"(?<![A-Za-z0-9])([BPC])(\d{1,2})(?![A-Za-z0-9])")

TRIO = {"bio": "cie-igcse-biology-23", "chem": "cie-igcse-chemistry-23", "phys": "cie-igcse-physics-23"}
COORD = {"bio": "cie-igcse-science-co-ordinated-sciences-double-award-23-biology",
         "chem": "cie-igcse-science-co-ordinated-sciences-double-award-23-chemistry",
         "phys": "cie-igcse-science-co-ordinated-sciences-double-award-23-physics"}
COMBINED = {"bio": "cie-igcse-science-combined-science-23-biology",
            "chem": "cie-igcse-science-combined-science-23-chemistry",
            "phys": "cie-igcse-science-combined-science-23-physics"}

tier_b, skips = [], []
judgment = {c: [] for c in TARGETS}

def skip(prov, vid, title, reason):
    skips.append({"video": vid, "title": title[:160], "provider": prov, "reason": reason})

def route(course, vid, prov, specs_list, confidence, reason, p21b=False, cross=False):
    judgment[course].append({"id": vid, "provider": prov, "action": "keep",
                             "specs": specs_list, "confidence": confidence, "reason": reason,
                             "p21b": p21b if p21b else course in P21B, "crossReg": cross})

def tb(course_list, vid, prov, title, code, cross=False):
    for course in course_list:
        tier_b.append({"id": vid, "title": title, "provider": prov, "courses": [course],
                       "code": code, "kind": "past-paper-walkthrough",
                       "p21b": course in P21B, "crossReg": cross})

CURRENT_PROV = [None]

def is_guidance(title, has_code):
    if RE_GUIDE.search(title):
        if has_code and re.search(r"solved|solution|walkthrough|selected questions|Q\s?\d|paper\s*\d", title, re.I):
            return False
        if has_code and re.search(r"\d{1,2}\.\d{1,2}", title):
            return False
        return True
    return False

def bind_course(course, vid, prov, t, p21b=None):
    if p21b is None:
        p21b = course in P21B
    sm = section_marker(course, t)
    if sm:
        num, sub, pts = sm
        route(course, vid, prov, [p["code"] for p in pts], "low",
              f"section-marker narrowing: title names section {num} '{sub['title'][:60]}' — section points bound at the disclosed higher title-only bar", p21b)
        return True
    sg = section_by_field(course, t)
    if sg:
        node, pts = sg
        mp = re.search(r"\b\d{1,2}\.\d{1,2}\b", t) or re.search(r"(?<!\d)\d{1,2}[-\u2013]\d{1,2}(?![\d.])", t)
        if node["family"] == "TOPIC" and mp:
            sg = None
    if sg:
        node, pts = sg
        route(course, vid, prov, [p["code"] for p in pts], "low",
              f"section-name binding (verbatim field match): title field names {node['family'].lower()} '{node['title'][:60]}' — section points bound at the disclosed title-only bar", p21b)
        return True
    b = best_point(course, t)
    if b:
        p, hits, dmax, nh = b
        conf = "medium" if sum(1 for w in hits if specs_spine[course]["df"].get(w, 99) <= 3) >= 2 else "low"
        route(course, vid, prov, [p["code"]], conf,
              f"title names {p['code']} '{p['title'][:60]}' via token(s) {hits[:5]} (df {dmax})", p21b)
        return True
    tb2 = topic_by_unique_token(course, t)
    if tb2:
        ttitle, uniq, allhits, cls = tb2
        pts = topic_points(course, ttitle)
        if pts:
            route(course, vid, prov, [p["code"] for p in pts], "low",
                  f"topic-complete lecture ({cls}): title names topic '{ttitle[:60]}' via topic-unique token(s) {uniq[:5]} — topic points bound at the disclosed title-only bar", p21b)
            return True
    return False

def ial_unit_anchor21(vid, prov, t, subject=None):
    """The P14 Assil law + the P20 question-set/specimen amendment + the spaced-NN
    form WITH the P21 unit-mapping correction of record: 11-16 -> units 1-6 via
    n-10, 01-06 -> units 1-6 via n (the old-code form), 21-26 -> units 1-6 via
    n-20. The P19/P20 shipped labels carry the old pairing — disclosed not re-opened."""
    un = re.search(r"unit\s*([1-6])", t, re.I)
    mw = re.search(r"\bW(CH|BI|PH)\s?(\d{2})\b", t, re.I)
    sess = RE_SESSION.search(t)
    solved = RE_SOLVED.search(t)
    paperish = re.search(r"past|paper|solved|walkthrough|specimen|question|revision", t, re.I)
    subj = subject
    if mw:
        subj = {"CH": "chem", "BI": "bio", "PH": "phys"}[mw.group(1).upper()]
        n = int(mw.group(2))
        unit = None
        if 11 <= n <= 16:
            unit = n - 10
        elif 1 <= n <= 6:
            unit = n
        elif 21 <= n <= 26:
            unit = n - 20
        if unit:
            course = {"bio": "ial-biology-18", "chem": "ial-chemistry-17", "phys": "ial-physics-19"}[subj]
            tb([course], vid, prov, t,
               f"IAL {subj} W{mw.group(1).upper()}{n:02d} paper register anchor (unit {unit}, the spaced NN form of the "
               f"P14 Assil law — the P21 unit-mapping correction of record)")
            return True
    if subj is None:
        if re.search(r"biolog", t, re.I):
            subj = "bio"
        elif re.search(r"chem", t, re.I):
            subj = "chem"
        elif re.search(r"physic", t, re.I):
            subj = "phys"
    if subj is None:
        return False
    course = {"bio": "ial-biology-18", "chem": "ial-chemistry-17", "phys": "ial-physics-19"}[subj]
    if un and (sess or solved or paperish):
        tb([course], vid, prov, t,
           f"IAL {subj} Unit {un.group(1)} + session/paper/question evidence — unit-paper review anchor "
           f"(the P14 Assil law analog, the P20 question-set/specimen amendment)")
        return True
    return False

def subj_of_title(t):
    if re.search(r"biolog", t, re.I):
        return "bio"
    if re.search(r"chem", t, re.I):
        return "chem"
    if re.search(r"physic", t, re.I):
        return "phys"
    return None

# ---------------------------------------------------------------- pool laws
def law_zainul(vid, t):
    prov = CURRENT_PROV[0]
    # IAL register first (the WCH/WPH content-question classes — the P21 scope drivers)
    subj = None
    if re.search(r"IAL\s*(A2|AS|IA2)?\s*[Cc]hem", t, re.I):
        subj = "chem"
    elif re.search(r"IAL\s*(A2|AS|IA2)?\s*[Pp]hys", t, re.I):
        subj = "phys"
    if subj:
        course = {"chem": "ial-chemistry-17", "phys": "ial-physics-19"}[subj]
        if bind_course(course, vid, prov, t):
            return
        if ial_unit_anchor21(vid, prov, t, subject=subj):
            return
        skip(prov, vid, t, "IAL title with no honest binding in the IAL face at the df<=3 bar and no unit-question anchor evidence")
        return
    # CIE-IGCSE lesson register (the 0620/0971/5070 dual-coded series; the spine-code
    # precedence law exempts the O-Level duals)
    if RE_0653.search(t):
        s2 = subj_of_title(t)
        if s2 and bind_course(COMBINED[s2], vid, prov, t):
            return
        skip(prov, vid, t, "combined-science title with no subject face and no honest binding (the shared-paper law binds named faces only)")
        return
    if RE_0654.search(t):
        m = RE_0654_SEC.search(t)
        if m:
            letter, n = m.group(1).upper(), int(m.group(2))
            s2 = {"B": "bio", "P": "phys", "C": "chem"}.get(letter)
            co = COORD[s2]
            tp = None
            for tt in specs_spine[co]["topics"]:
                mm = re.search(r"-T[A-Z]?(\d+)$", tt["code"])
                if mm and int(mm.group(1)) == n:
                    tp = tt; break
            if tp:
                frac, ninter = token_agreement(t, tp["title"])
                if frac >= 0.5 and ninter >= 1:
                    pts = topic_points(co, tp["title"])
                    if pts:
                        route(co, vid, prov, [p["code"] for p in pts], "low",
                              f"0654 section-scoped register: title names section {letter}{n} '{tp['title'][:60]}' (stem agreement "
                              f"{ninter} token(s)) — co-ordinated topic points bound at the disclosed title-only bar (the shared "
                              f"0654 section numbering)", None)
                        return
        s2 = subj_of_title(t)
        if s2 and bind_course(COORD[s2], vid, prov, t):
            return
        skip(prov, vid, t, "co-ordinated title with no honest binding at the df<=3 bar")
        return
    if RE_0620.search(t):
        if bind_course(TRIO["chem"], vid, prov, t):
            return
        skip(prov, vid, t, "0620 title with no distinctive match in cie-igcse-chemistry-23 at the df<=3 bar")
        return
    if RE_0625.search(t):
        if bind_course(TRIO["phys"], vid, prov, t):
            return
        skip(prov, vid, t, "0625 title with no distinctive match in cie-igcse-physics-23 at the df<=3 bar")
        return
    if RE_0610.search(t):
        if bind_course(TRIO["bio"], vid, prov, t):
            return
        skip(prov, vid, t, "0610 title with no distinctive match in cie-igcse-biology-23 at the df<=3 bar")
        return
    if RE_IGCSE_TOK.search(t) or re.search(r"Cambridge", t):
        s2 = subj_of_title(t)
        if s2 and bind_course(TRIO[s2], vid, prov, t):
            return
        if s2:
            skip(prov, vid, t, f"IGCSE/Cambridge {s2} title with no distinctive match in the trio face at the df<=3 bar")
            return
    # topic-only question classes (the channel's IGCSE/IAL lesson register):
    # honest ladder across the faces the pool's register carries
    for c in ("ial-physics-19", "cie-igcse-physics-23", "ial-chemistry-17", "cie-igcse-chemistry-23"):
        if bind_course(c, vid, prov, t):
            return
    skip(prov, vid, t, "topic-only title with no honest binding at the df<=3 bar across the pool's register faces (the channel-own 'Topic N.M' index is noise under the label-agreement law)")

def law_thinka(vid, t):
    prov = CURRENT_PROV[0]
    # the multi-board lesson register: bind every face the title honestly names
    landed = []
    subj = subj_of_title(t)
    if subj and re.search(r"IAL|IAS\b|IA2|Edexcel", t, re.I):
        course = {"bio": "ial-biology-18", "chem": "ial-chemistry-17", "phys": "ial-physics-19"}[subj]
        if bind_course(course, vid, prov, t):
            landed.append(course)
    if RE_9700.search(t) and subj == "bio":
        if bind_course("cie-a-level-biology-25", vid, prov, t):
            landed.append("cie-a-level-biology-25")
    if len(landed) >= 2:
        judgment[landed[-1]][-1]["reason"] += "; dual-face bind disclosed per row (the fiifi dual-side law: the title names both the IAL and the Cambridge face)"
        return
    if landed:
        return
    if RE_OXFORDAQA.search(t):
        skip(prov, vid, t, "OxfordAQA register (YBI11/YCH/YPH/9610) — no video spine course (the books YCH11/YPH11 class); the IAL/9700 faces not honestly named")
        return
    skip(prov, vid, t, "title with no honest binding at the df<=3 bar across the pool's register faces")

def law_wphpaper(vid, t):
    prov = CURRENT_PROV[0]
    if ial_unit_anchor21(vid, prov, t, subject="phys"):
        return
    if bind_course("ial-physics-19", vid, prov, t):
        return
    skip(prov, vid, t, "WPH-register title with no unit/paper anchor evidence and no distinctive content match at the df<=3 bar")

def law_gorkem(vid, t):
    prov = CURRENT_PROV[0]
    # the old-GCE Edexcel Physics paper register (the P14 ExamSolutions P9
    # IAL-cross-register law): unit + session question-part solutions anchor
    un = re.search(r"unit\s*([1-6])", t, re.I)
    sess = RE_SESSION.search(t)
    if un and sess and RE_WPH.search(t):
        tb(["ial-physics-19"], vid, prov, t,
           f"old-GCE Edexcel Physics Unit {un.group(1)} session paper anchor (the P9 IAL-cross-register law, the P14 ExamSolutions precedent)")
        return
    if bind_course("ial-physics-19", vid, prov, t):
        return
    skip(prov, vid, t, "old-GCE physics title with no unit/session anchor evidence and no distinctive content match at the df<=3 bar")

def law_nali(vid, t):
    prov = CURRENT_PROV[0]
    if ial_unit_anchor21(vid, prov, t, subject="bio"):
        return
    if bind_course("ial-biology-18", vid, prov, t):
        return
    skip(prov, vid, t, "WBI-register title with no unit/paper anchor evidence and no distinctive content match at the df<=3 bar")

def law_tpg(vid, t):
    prov = CURRENT_PROV[0]
    # the WPH unit-concept content register ('Must-Know Physics Unit 4 Concepts -
    # IAL Edexcel WPH14'): content binds first, then the unit anchor
    if bind_course("ial-physics-19", vid, prov, t):
        return
    if ial_unit_anchor21(vid, prov, t, subject="phys"):
        return
    skip(prov, vid, t, "physics title with no honest binding at the df<=3 bar and no unit anchor evidence")

def law_dibdabbs(vid, t):
    prov = CURRENT_PROV[0]
    law_wphpaper(vid, t)

LAWS = {
    "zainul-arfeen-ial": law_zainul,
    "thinka": law_thinka,
    "fpl-physics": law_wphpaper,
    "naturalsciencesolution": law_wphpaper,
    "infinity-maths-pro": law_wphpaper,
    "gorkem-cavli": law_gorkem,
    "n-ali": law_nali,
    "that-physics-guy": law_tpg,
    "physics-with-dibdabbs": law_dibdabbs,
}
assert set(LAWS) == set(JUDGMENT_POOLS)

pool = []
_seen = set()
for slug in JUDGMENT_POOLS:
    for v in json.load(open(f"{RES}/Videos/inventory/channels/{slug}-uploads.json"))["videos"]:
        if v["id"] in _seen:
            continue
        _seen.add(v["id"])
        pool.append({"id": v["id"], "title": v["title"], "provider": slug})

def judge_pool(slug, law):
    for v in pool:
        if v["provider"] != slug:
            continue
        vid, t = v["id"], v["title"]
        if RE_PROMO.search(t) or RE_LIVE_OK.search(t) or len(re.sub(r"\W+", "", t)) < 6:
            skip(slug, vid, t, "channel promo/meta content (no qualification register)")
            continue
        if RE_META.search(t):
            skip(slug, vid, t, "meta announcement (grade thresholds/timetable/results/assessment-admin) — no qualification register")
            continue
        if RE_NT_BOARD.search(t):
            skip(slug, vid, t, "NT-board title (AQA/OCR/IB/...) — no spine course")
            continue
        exempt = bool(RE_0620.search(t) or RE_0625.search(t) or RE_0610.search(t) or RE_IGCSE_TOK.search(t)
                      or RE_WPH.search(t) or RE_WBI.search(t) or RE_WCH.search(t) or RE_9700.search(t)
                      or RE_IAL_ANY.search(t) or RE_0653.search(t) or RE_0654.search(t))
        if not exempt and RE_OLEVEL.search(t):
            skip(slug, vid, t, "O-Level register with no IGCSE spine-code token — no O-Level course in the spine (the P14 spine-code precedence law)")
            continue
        law(vid, t)

RE_LIVE_OK = re.compile(r"^$")

def main():
    for slug, law in LAWS.items():
        CURRENT_PROV[0] = slug
        n0_t, n0_a, n0_s = len(tier_b), sum(len(x) for x in judgment.values()), len(skips)
        judge_pool(slug, law)
        print(f"[{slug}] anchors +{len(tier_b)-n0_t}, routed +{sum(len(x) for x in judgment.values())-n0_a}, skips +{len(skips)-n0_s}", flush=True)

    TITLE_OF = {v["id"]: v["title"] for v in pool}
    json.dump(tier_b, open(f"{WORK}/tier-b.json", "w"), indent=1)
    json.dump(judgment, open(f"{WORK}/judgment.json", "w"), indent=1)
    json.dump(skips, open(f"{WORK}/skips.json", "w"), indent=1)

    routed = {p["id"] for p in tier_b} | {r["id"] for vs in judgment.values() for r in vs if r["action"] == "keep"}
    skip_ids = {s["video"] for s in skips}
    overlap_rs = routed & skip_ids
    assert not overlap_rs, f"collisions routed/skipped: {list(overlap_rs)[:5]}"
    allacct = routed | skip_ids
    missing = [v["id"] for v in pool if v["id"] not in allacct]
    print(f"\ntier B anchors: {len(tier_b)} rows over {len({p['id'] for p in tier_b})} videos")
    print(f"tier A keeps: {sum(1 for vs in judgment.values() for r in vs if r['action']=='keep')}")
    print(f"skips: {len(skips)}")
    print(f"disposition: {len(allacct)} of {len(pool)} accounts exactly-once; missing {len(missing)}")
    assert not missing, f"un-dispositioned: {missing[:5]}"
    by_course = {c: sum(1 for r in vs if r["action"] == "keep") for c, vs in judgment.items() if vs}
    print("keeps by course:", by_course)
    json.dump({"tierBRows": len(tier_b), "tierBVideos": len({p['id'] for p in tier_b}),
               "tierAKeeps": sum(1 for vs in judgment.values() for r in vs if r['action'] == 'keep'),
               "skips": len(skips), "poolUploads": len(pool),
               "p21bCourses": P21B, "keepsByCourse": by_course},
              open(f"{WORK}/judgment_summary.json", "w"), indent=1)

if __name__ == "__main__":
    main()
