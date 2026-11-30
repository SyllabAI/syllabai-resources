#!/usr/bin/env python3
"""P22 judgment: route the 21 admitted residual-wave pools (6,002 uploads) onto the
owner-scoped spine. Owner order this session: "P22 on the chemistry/ICT/maths
registers" (2026-11-30) — the wave order admits the 21 filed pools per the
P15..P21 convention and opens the judgment gate; the filing tranche rode
resources PR #372.

The P15..P21 gate ladder unchanged, scoped to the registers the pools honestly
carry (the P20 TARGETS convention — the owner's named registers drove the SWEEP;
routing follows the pool registers):

  Tier B   paper-code anchors   — the 4IT1 practical/solved-paper register (the
                                 P20 question-set/specimen amendment + the P22
                                 practical-task class: paper-part walkthroughs
                                 'Database Paper 2 May 2023 4IT1 - MS Access');
                                 the 0417/0983 specimen-practical register; the
                                 4MA1 paper-question register ('Nov 2024 Paper
                                 2H Q21') with the 4MA0 old-code form (3H/3HR/4H)
                                 riding the P9 successor law (4MA0 -> 4MA1, the
                                 P14 ExamSolutions precedent); the WCH unit+session
                                 question anchors (the P14 Assil law + the P21
                                 unit-mapping correction).

  Tier A   spec rows            — the distinctive-token ladder (section-marker
                                 narrowing with the label-agreement gate, verbatim
                                 section-name binding, deduped distinctive-token
                                 binds df<=3 on the stemmed vocabulary, the
                                 four-gate topic-lecture class) over the ICT faces
                                 (igcse-ict-17 4IT1 + cie-igcse-ict-21 0417 — the
                                 chapter-scoped 0417 register rides the P19 law),
                                 the 4MA1 maths faces (higher/foundation via the
                                 paper-code face the title names), and the
                                 chemistry faces (the Edexcel A2 content register
                                 onto ial-chemistry-17 with the cross-register
                                 disclosure; the 0620 face under the spine-code
                                 precedence over the O-Level duals; the 9701 face
                                 onto cie-a-level-chemistry-25).

Scope discipline of record: the owner's named registers (chemistry/ICT/maths)
drove the SWEEP; routing follows the pool registers per the P20 TARGETS
convention (burning bindable titles as 'out of scope' would violate the
nothing-silently-dropped duty): igcse-central's CIE-chemistry face and
chemistry-with-tahsan's 0620/9701 faces route onto their named CIE courses; the
GCSE-CS titles skip honest (the Edexcel-CS register has no spine course — the
books 4CP0 class); igcse-maths-a-modular-24-* stay inherit-fed (the P4 children
of igcse-maths-a-18-higher; no P22 pool title carries the honest 4XM unit-paper
form). 4GE1 183 stays open as called (no pool — the scarcity call of record).

Exactly-once disposition of all 6,002 accounts, 0 collisions machine-checked.
Outputs work/p22/: tier-b.json, judgment.json, skips.json, judgment_summary.json
"""
import json, os, re, datetime
from collections import Counter

RES = "/home/z/my-project/worktrees/p22-judgment"
HUB = "/home/z/my-project/worktrees/hub-main-p22/apps/hub"
WORK = "/home/z/my-project/work/p22"
UTC = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
os.makedirs(WORK, exist_ok=True)

JUDGMENT_POOLS = [
    "mr-ike-ict", "igcse-ict-cs-by-rebecca", "ahmad-karam-igcse-maths",
    "prof-pras", "mostafa-mahmoud-ict", "mr-pons", "kendos-ke", "mr-tech-mohamedov",
    "edexcel-it-guru", "thecodeq", "study-mates", "wolsey-academy", "igcse-central",
    "hyperdavester", "andy-lutwyche", "mr-flynn-ib", "burdett-maths", "hypatiamath",
    "bjj-education-igcse-maths", "maths-with-mardon", "chemistry-with-tahsan",
]

TARGETS = [
    # the owner-named P22 scope (2026-11-30): the chemistry/ICT/maths registers
    "igcse-ict-17", "ial-chemistry-17",
    "igcse-maths-a-18-higher", "igcse-maths-a-18-foundation",
    # the honest registers the filed pools carry (the P20 TARGETS convention):
    # the 0417 CIE-ICT face + the CIE chemistry faces of igcse-central/chem-tahsan
    "cie-igcse-ict-21",
    "cie-igcse-chemistry-23", "cie-a-level-chemistry-25",
    # the modular-24 maths units (P4 children of igcse-maths-a-18-higher) stay
    # inherit-fed; listed so the spine asserts cover them if a title honestly
    # names the 4XM unit form (expected 0 direct rows)
    "igcse-maths-a-modular-24-foundation-unit-1",
    "igcse-maths-a-modular-24-foundation-unit-2",
    "igcse-maths-a-modular-24-higher-unit-1",
    "igcse-maths-a-modular-24-higher-unit-2",
]

P4_CHILDREN = set(json.load(open(f"{RES}/Videos/drafts/_p4/inheritance-map.json"))["parents"].keys())
P22B = [c for c in TARGETS if c in P4_CHILDREN]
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
wch14 wch15 wch16 wbi11 wbi12 wbi13 wbi14 wbi15 wbi16 oxfordaqa pearson 4it 0417 4ma0
3hr 4hr q21 unit1 unit2 pearson""".split())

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
RE_SOLVED = re.compile(r"solved|solution|walkthrough|past[- ]?paper|qp\s*_?\d|mark scheme|\bQ\s?\d|\bQ\(|question\s*\d|exam questions?|predictions?!? paper|\bcomplete\b|paper\s*\d|source\s*files|practical\s*(task|exam)", re.I)
RE_GUIDE = re.compile(
    r"tips|tricks?\b|ace your|how to (ace|finish|overcome|stop|prepare|revise|get full|write|score|answer|pass|get an|study)|how (do i|this student|did paper)|"
    r"survival guide|preparation course|orientation|watch (this|before)|podcast|success|result day|"
    r"interview|\bvision\b|challenge|parents? of|\bupdates?\b(?!\s*(?:&|and|to)\s+(?:software|devices|systems))|tour|platform|worried|nervous|resit|message|"
    r"days? left|30 days|60 days|join now|score an a\*|a\* in|game.?chang|blended|covid|"
    r"studysmart|aitutor|revision in|month left|marking schemes|what you (need|can)|can't miss|"
    r"paper breakdown|important topics|fix of|lifesaver|one thing|stress|focus on what|predictions?!"
    r"|sneak preview|live class|whatsapp|daily dose|the reality of|full marks|made easy|sneak peek"
    r"|you (need to|must) know|don't let|i won't let|checklist|shortcuts?\b|exam saving|mock exams?\b|ultimate guide", re.I)
RE_OLEVEL = re.compile(r"\bO\s?-?\s?Levels?\b|\bOL\b|\b4024\b|\b2281\b|\b5070\b|\b5090\b|\b5124\b|\b2210\b|\b4037\b|\b4040\b|\b7707\b|\b7115\b", re.I)
RE_NT_BOARD = re.compile(r"\bAQA\b|\bOCR\b|\bIB\b|\bNCERT\b|\bCBSE\b|\bISC\b|\bJEE\b|\bNEET\b|\bKS[1-4]\b|\bAP\b|\bSAT\b|\bMEI\b|\bMYP\b|\bH2\b|\bWJEC\b|\b4CP0\b|GCSE\s+Computer\s+Science|\b1MA1\b|GCSE\s+(Higher|Foundation)\s+Maths\b", re.I)
RE_0620 = re.compile(r"\b0620\b|\b0971\b", re.I)
RE_9701 = re.compile(r"\b9701\b", re.I)
RE_4IT1 = re.compile(r"\b4IT1\b|\b4IT0\b|IGCSE\s*-?\s*ICT|Edexcel\s*(IGCSE\s*-?\s*)?ICT|ICT\s*IGCSE|Information\s+Comm|i?GCSE\s*ICT|ICT\s*(Paper|Exam|Unit|Chapter|Theory|Practical)|IGCSE\s+ICT", re.I)
RE_0417 = re.compile(r"\b0417\b|\b0983\b|CIE\s*ICT|Cambridge\s*ICT", re.I)
RE_4MA1 = re.compile(r"\b4MA1\b|\b4MA0\b|IGCSE\s*(Edexcel\s*)?Math|Edexcel\s*IGCSE\s*Math|international\s*GCSE\s*Math|Pearson\s*Edexcel\s*IGCSE\s*Math|IGCSE\s+Maths?\b", re.I)
RE_4XM = re.compile(r"\b4XMA[FH]\b|\b4XM\d?\b", re.I)
RE_WCH = re.compile(r"\bWCH\s?\d?\d?\b|IAL\s+[Cc]hemistry|IAS\s+[Cc]hemistry|IA2\s+[Cc]hemistry|IAL\s*(A2|AS)\s*[Cc]hem|Edexcel\s*Chemistry\s*(A2|AS)\b|Edexcel\s*(A2|AS)\s*Chem", re.I)
RE_IAL_ANY = re.compile(r"\bIAL\b|\bIAS\b|\bIA2\b|International\s+A[-\s]?[Ll]evel", re.I)
RE_IGCSE_TOK = re.compile(r"\bIGCSE\b|international\s+GCSE|i\s?GCSE", re.I)
RE_PROMO = re.compile(r"register now|onsite classes|onsite class|money well spent|subscribe|follow (me|us)|visit (our|my)|\bemotional\b|new (course|batch)|enrol|admissions? open|tuition|#GP\w*|is live!|batch registration|are (live|open)|join (now|business|the)|workshop highlights|campus", re.I)
RE_META = re.compile(r"grade boundar|threshold|timetable|teacher profile|birthday|thanks for (all|your)|2000 subs|celebrat|speedrun|farewell|teacher'?s day|graduation|good bye session|monthly assessment", re.I)
RE_PCODE_H = re.compile(r"(?<![A-Za-z0-9])([1-4])H(R)?(?![A-Za-z0-9])")
RE_PCODE_F = re.compile(r"(?<![A-Za-z0-9])([1-2])F(R)?(?![A-Za-z0-9])")
RE_UNIT_N = re.compile(r"\bunit\s*([1-6])\b", re.I)

tier_b, skips = [], []
judgment = {c: [] for c in TARGETS}

def skip(prov, vid, title, reason):
    skips.append({"video": vid, "title": title[:160], "provider": prov, "reason": reason})

def route(course, vid, prov, specs_list, confidence, reason, p22b=False, cross=False):
    judgment[course].append({"id": vid, "provider": prov, "action": "keep",
                             "specs": specs_list, "confidence": confidence, "reason": reason,
                             "p22b": p22b if p22b else course in P22B, "crossReg": cross})

def tb(course_list, vid, prov, title, code, cross=False):
    for course in course_list:
        tier_b.append({"id": vid, "title": title, "provider": prov, "courses": [course],
                       "code": code, "kind": "past-paper-walkthrough",
                       "p22b": course in P22B, "crossReg": cross})

CURRENT_PROV = [None]

def is_guidance(title, has_code):
    if RE_GUIDE.search(title):
        if has_code and re.search(r"solved|solution|walkthrough|selected questions|Q\s?\d|paper\s*\d|practical", title, re.I):
            return False
        if has_code and re.search(r"\d{1,2}\.\d{1,2}", title):
            return False
        return True
    return False

PAPERISH = re.compile(r"solved|solution|walkthrough|past[- ]?paper|mark scheme|\bQ\s?\d|question\s*\d|exam questions?|paper\s*\d|specimen|may\s*[/ ]?june|oct\s*[/ -]?nov|jan\w*\s+20\d\d|20\d\d\s+(jan|jun|nov|feb|mar)|may|june|oct|nov|january|february|march", re.I)

def bind_course(course, vid, prov, t, cross=False):
    sm = section_marker(course, t)
    if sm:
        num, sub, pts = sm
        route(course, vid, prov, [p["code"] for p in pts], "low",
              f"section-marker narrowing: title names section {num} '{sub['title'][:60]}' — section points bound at the disclosed higher title-only bar", cross=cross)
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
              f"section-name binding (verbatim field match): title field names {node['family'].lower()} '{node['title'][:60]}' — section points bound at the disclosed title-only bar", cross=cross)
        return True
    b = best_point(course, t)
    if b:
        p, hits, dmax, nh = b
        conf = "medium" if sum(1 for w in hits if specs_spine[course]["df"].get(w, 99) <= 3) >= 2 else "low"
        route(course, vid, prov, [p["code"]], conf,
              f"title names {p['code']} '{p['title'][:60]}' via token(s) {hits[:5]} (df {dmax})", cross=cross)
        return True
    tb2 = topic_by_unique_token(course, t)
    if tb2:
        ttitle, uniq, allhits, cls = tb2
        pts = topic_points(course, ttitle)
        # the topic-overclaim re-adjudication gate (the P20/P21 law, sharpened for
        # the short-topic-name maths spines): a paper-question/walkthrough title
        # naming a topic word is NOT a topic-complete lecture — those ride the
        # paper-code anchor path; the topic-complete class binds genuine lecture
        # titles only
        if pts and not PAPERISH.search(t):
            route(course, vid, prov, [p["code"] for p in pts], "low",
                  f"topic-complete lecture ({cls}): title names topic '{ttitle[:60]}' via topic-unique token(s) {uniq[:5]} — topic points bound at the disclosed title-only bar", cross=cross)
            return True
    return False

def ict_paper_anchor(vid, prov, t):
    """The P20 question-set/specimen amendment + the P22 practical-task class:
    4IT1 paper-part/practical-task walkthroughs anchor igcse-ict-17; 0417/0983
    specimen/paper walkthroughs anchor cie-igcse-ict-21 (the chapter-scoped 0417
    register of the P19 law, code anchors before the guidance gate)."""
    paperish = RE_SESSION.search(t) or RE_SOLVED.search(t)
    if not paperish:
        return False
    if RE_4IT1.search(t):
        tb(["igcse-ict-17"], vid, prov, t,
           "4IT1 paper/practical-task register anchor (the P20 question-set/specimen amendment + the P22 practical-task class)")
        return True
    if RE_0417.search(t):
        tb(["cie-igcse-ict-21"], vid, prov, t,
           "0417 paper/specimen-practical register anchor (the chapter-scoped 0417 register — the P19 law; code anchors before the guidance gate)")
        return True
    return False

def ict_bind(vid, prov, t):
    """Theory-content binds: 4IT1 face first, then the 0417 face."""
    if RE_4IT1.search(t):
        if bind_course("igcse-ict-17", vid, prov, t):
            return True
    if RE_0417.search(t) or RE_IGCSE_TOK.search(t):
        if bind_course("cie-igcse-ict-21", vid, prov, t):
            return True
    return False

def maths_face_of(t):
    """The paper-code face law: 1F/2F/2FR -> foundation; 1H/2H/3H/4H (+R) -> higher.
    3H/3HR/4H/4HR are the 4MA0-era papers (the P9 successor law)."""
    if RE_PCODE_F.search(t):
        return "igcse-maths-a-18-foundation", False
    if RE_PCODE_H.search(t):
        old = bool(re.search(r"(?<![A-Za-z0-9])3H(R)?(?![A-Za-z0-9])|(?<![A-Za-z0-9])4H(R)?(?![A-Za-z0-9])", t, re.I))
        return "igcse-maths-a-18-higher", old
    return None, False

def maths_paper_anchor(vid, prov, t):
    """The 4MA1 paper-question register (the P20 amendment class) + the 4MA0
    old-code form (3H/3HR/4H) under the P9 successor law (4MA0 -> 4MA1, the
    P14 ExamSolutions precedent)."""
    if not (RE_4MA1.search(t) or RE_IGCSE_TOK.search(t) or RE_4XM.search(t)):
        return False
    paperish = RE_SESSION.search(t) or RE_SOLVED.search(t)
    face, old = maths_face_of(t)
    if face and paperish:
        code = ("4MA0 old-code paper register anchor (3H/4H form — the P9 successor law, "
                "4MA0 -> 4MA1, the P14 ExamSolutions precedent)" if old
                else "4MA1 paper-question register anchor (the P20 question-set/specimen amendment class)")
        tb([face], vid, prov, t, code)
        return True
    return False

def maths_bind(vid, prov, t):
    face, old = maths_face_of(t)
    order = ([face] if face else [])
    order += [c for c in ("igcse-maths-a-18-higher", "igcse-maths-a-18-foundation") if c not in order]
    for course in order:
        if bind_course(course, vid, prov, t, cross=old):
            return True
    return False

def ial_unit_anchor22(vid, prov, t, subject="chem"):
    """The P14 Assil law + the P20 question-set/specimen amendment + the P21
    unit-mapping correction (11-16 -> units 1-6 via n-10; 01-06 -> via n;
    21-26 -> via n-20), scoped to the Edexcel A2/AS chemistry register of
    chemistry-with-tahsan (the P9 IAL-cross-register law)."""
    un = RE_UNIT_N.search(t)
    mw = re.search(r"\bWCH\s?(\d{2})\b", t, re.I)
    sess = RE_SESSION.search(t)
    solved = RE_SOLVED.search(t)
    paperish = re.search(r"past|paper|solved|walkthrough|specimen|question|revision|mark scheme", t, re.I)
    course = "ial-chemistry-17"
    if mw:
        n = int(mw.group(1))
        unit = None
        if 11 <= n <= 16:
            unit = n - 10
        elif 1 <= n <= 6:
            unit = n
        elif 21 <= n <= 26:
            unit = n - 20
        if unit:
            tb([course], vid, prov, t,
               f"IAL chem WCH{n:02d} paper register anchor (unit {unit}, the spaced NN form of the "
               f"P14 Assil law — the P21 unit-mapping correction of record)")
            return True
    if un and (sess or solved or paperish) and (RE_WCH.search(t) or RE_IAL_ANY.search(t) or re.search(r"Edexcel\s*(A2|AS|Chemistry)", t, re.I)):
        tb([course], vid, prov, t,
           f"Edexcel A2/AS chemistry Unit {un.group(1)} + session/paper/question evidence — unit-paper review anchor "
           f"(the P14 Assil law analog, the P20 question-set/specimen amendment, the P9 IAL-cross-register law)")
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
def law_mr_ike_ict(vid, t):
    prov = CURRENT_PROV[0]
    if ict_paper_anchor(vid, prov, t):
        return
    if RE_4IT1.search(t) and bind_course("igcse-ict-17", vid, prov, t):
        return
    skip(prov, vid, t, "4IT1-register title with no paper/practical anchor evidence and no distinctive content match at the df<=3 bar")

def law_rebecca(vid, t):
    prov = CURRENT_PROV[0]
    if RE_NT_BOARD.search(t):
        skip(prov, vid, t, "GCSE-CS/NT title (the Edexcel-CS register has no spine course — the books 4CP0 class)")
        return
    if ict_paper_anchor(vid, prov, t):
        return
    if ict_bind(vid, prov, t):
        return
    skip(prov, vid, t, "ICT-register title with no honest binding at the df<=3 bar across the two ICT faces")

def law_ahmad(vid, t):
    prov = CURRENT_PROV[0]
    if maths_paper_anchor(vid, prov, t):
        return
    if maths_bind(vid, prov, t):
        return
    skip(prov, vid, t, "4MA1-register title with no paper anchor evidence and no distinctive content match at the df<=3 bar")

def law_burdett(vid, t):
    law_ahmad(vid, t)

RE_I17_TOKEN = re.compile(r"\b4MA1\b|\b4MA0\b|\b4XMA[FH]\b|\bIGCSE\b|i\s?GCSE|international\s+GCSE", re.I)

def law_hypatiamath(vid, t):
    prov = CURRENT_PROV[0]
    if RE_NT_BOARD.search(t) and not RE_I17_TOKEN.search(t):
        skip(prov, vid, t, "NT-board title (AQA/OCR/IB/UK-GCE) — no spine course")
        return
    # the mixed-channel register law (the P19 ginger re-adjudication + the P19
    # gcse-maths-tutor drop): the untokened register of this channel is the
    # competition/A-level/UK class — only 4MA1/IGCSE-tokened titles bind
    if not RE_I17_TOKEN.search(t):
        skip(prov, vid, t, "untokened maths title — the mixed channel's untokened register is the competition/A-level/UK class (the mixed-channel register law; the ginger re-adjudication precedent)")
        return
    law_ahmad(vid, t)

def law_mr_flynn(vid, t):
    prov = CURRENT_PROV[0]
    if RE_NT_BOARD.search(t) and not RE_I17_TOKEN.search(t):
        skip(prov, vid, t, "IB-register title — no spine course in the P22 scope")
        return
    if not RE_I17_TOKEN.search(t):
        skip(prov, vid, t, "untokened maths title — the mixed channel's untokened register is the IB/UK class (the mixed-channel register law)")
        return
    law_ahmad(vid, t)

def law_bjj(vid, t):
    law_ahmad(vid, t)

def law_mardon(vid, t):
    prov = CURRENT_PROV[0]
    if maths_bind(vid, prov, t):
        return
    skip(prov, vid, t, "dual-branded maths title with no honest binding at the df<=3 bar")

def law_lutwyche(vid, t):
    prov = CURRENT_PROV[0]
    # the mixed-channel register law: only 4MA0/4MA1/IGCSE-tokened titles bind
    if not RE_I17_TOKEN.search(t):
        skip(prov, vid, t, "untokened maths worksheet title — the mixed channel's untokened register is the UK worksheet class (the mixed-channel register law; the NT worksheet skips)")
        return
    if maths_paper_anchor(vid, prov, t):
        return
    if maths_bind(vid, prov, t):
        return
    skip(prov, vid, t, "IGCSE-tokened worksheet title with no paper anchor evidence and no distinctive content match at the df<=3 bar")

def law_thancodeq(vid, t):
    prov = CURRENT_PROV[0]
    if ict_paper_anchor(vid, prov, t):
        return
    if RE_4IT1.search(t) and bind_course("igcse-ict-17", vid, prov, t):
        return
    if RE_NT_BOARD.search(t):
        skip(prov, vid, t, "NT-board/other-subject title (the Edexcel-CS register has no spine course — the books 4CP0 class)")
        return
    skip(prov, vid, t, "multi-subject title outside the ICT register with no honest binding at the df<=3 bar")

def law_edexcel_it_guru(vid, t):
    prov = CURRENT_PROV[0]
    if ict_paper_anchor(vid, prov, t):
        return
    if RE_4IT1.search(t) and bind_course("igcse-ict-17", vid, prov, t):
        return
    skip(prov, vid, t, "Edexcel-ICT chapter title with no honest binding at the df<=3 bar")

def law_igcse_central(vid, t):
    prov = CURRENT_PROV[0]
    if RE_NT_BOARD.search(t) and not (RE_4IT1.search(t) or RE_0417.search(t) or RE_0620.search(t) or RE_9701.search(t) or RE_IGCSE_TOK.search(t)):
        skip(prov, vid, t, "NT-board title (AQA/OCR/IB/...) — no spine course")
        return
    if ict_paper_anchor(vid, prov, t):
        return
    if RE_9701.search(t):
        if bind_course("cie-a-level-chemistry-25", vid, prov, t):
            return
    if RE_0620.search(t):
        if bind_course("cie-igcse-chemistry-23", vid, prov, t):
            return
    if ict_bind(vid, prov, t):
        return
    skip(prov, vid, t, "multi-subject IGCSE-hub title with no honest binding at the df<=3 bar across the pool's register faces")

def law_prof_pras(vid, t):
    prov = CURRENT_PROV[0]
    if ict_paper_anchor(vid, prov, t):
        return
    if ict_bind(vid, prov, t):
        return
    skip(prov, vid, t, "ICT/guidance title with no honest binding at the df<=3 bar (the advice register skips)")

def law_mostafa(vid, t):
    prov = CURRENT_PROV[0]
    if ict_paper_anchor(vid, prov, t):
        return
    if ict_bind(vid, prov, t):
        return
    skip(prov, vid, t, "CIE-ICT title with no honest binding at the df<=3 bar across the two ICT faces")

def law_mr_pons(vid, t):
    law_mostafa(vid, t)

def law_kendos(vid, t):
    prov = CURRENT_PROV[0]
    if ict_paper_anchor(vid, prov, t):
        return
    if RE_4IT1.search(t) and bind_course("igcse-ict-17", vid, prov, t):
        return
    skip(prov, vid, t, "4IT1 title with no paper anchor evidence and no distinctive content match at the df<=3 bar")

def law_study_mates(vid, t):
    law_kendos(vid, t)

def law_wolsey(vid, t):
    prov = CURRENT_PROV[0]
    if RE_4IT1.search(t):
        if bind_course("igcse-ict-17", vid, prov, t):
            return
        if ict_paper_anchor(vid, prov, t):
            return
    skip(prov, vid, t, "ICT-unit title with no honest binding at the df<=3 bar")

def law_hyperdavester(vid, t):
    prov = CURRENT_PROV[0]
    if RE_NT_BOARD.search(t) and not (RE_4IT1.search(t) or RE_0417.search(t) or RE_4MA1.search(t) or RE_IGCSE_TOK.search(t)):
        skip(prov, vid, t, "NT-board title — no spine course")
        return
    if is_guidance(t, bool(RE_4IT1.search(t) or RE_0417.search(t) or RE_4MA1.search(t))):
        skip(prov, vid, t, "guidance/advice register (the how-I-studied class)")
        return
    if ict_paper_anchor(vid, prov, t):
        return
    if RE_4MA1.search(t):
        if maths_paper_anchor(vid, prov, t):
            return
        if maths_bind(vid, prov, t):
            return
    if ict_bind(vid, prov, t):
        return
    skip(prov, vid, t, "multi-register micro title with no honest binding at the df<=3 bar")

def law_chem_tahsan(vid, t):
    prov = CURRENT_PROV[0]
    # the Edexcel A2/AS chemistry content register (the P9 IAL-cross-register
    # law): content binds onto ial-chemistry-17 with the cross-register
    # disclosure; unit+session paper titles anchor first
    if RE_WCH.search(t) or RE_IAL_ANY.search(t) or re.search(r"Edexcel\s*(A2|AS)\s*Chem|Edexcel\s*Chemistry\s*(A2|AS)", t, re.I):
        if ial_unit_anchor22(vid, prov, t, subject="chem"):
            return
        if bind_course("ial-chemistry-17", vid, prov, t, cross=True):
            return
        skip(prov, vid, t, "Edexcel A2/AS chemistry title with no honest binding in the WCH face at the df<=3 bar and no unit-paper anchor evidence")
        return
    if RE_9701.search(t):
        if bind_course("cie-a-level-chemistry-25", vid, prov, t):
            return
        skip(prov, vid, t, "9701 title with no distinctive match in cie-a-level-chemistry-25 at the df<=3 bar")
        return
    if RE_0620.search(t):
        if bind_course("cie-igcse-chemistry-23", vid, prov, t):
            return
        skip(prov, vid, t, "0620 title with no distinctive match in cie-igcse-chemistry-23 at the df<=3 bar")
        return
    if RE_IGCSE_TOK.search(t) and subj_of_title(t) == "chem":
        if bind_course("cie-igcse-chemistry-23", vid, prov, t):
            return
        skip(prov, vid, t, "IGCSE chemistry title with no distinctive match in the CIE face at the df<=3 bar")
        return
    skip(prov, vid, t, "title outside the pool's chemistry registers with no honest binding at the df<=3 bar")

LAWS = {
    "mr-ike-ict": law_mr_ike_ict,
    "igcse-ict-cs-by-rebecca": law_rebecca,
    "ahmad-karam-igcse-maths": law_ahmad,
    "prof-pras": law_prof_pras,
    "mostafa-mahmoud-ict": law_mostafa,
    "mr-pons": law_mr_pons,
    "kendos-ke": law_kendos,
    "mr-tech-mohamedov": law_mostafa,
    "edexcel-it-guru": law_edexcel_it_guru,
    "thecodeq": law_thancodeq,
    "study-mates": law_study_mates,
    "wolsey-academy": law_wolsey,
    "igcse-central": law_igcse_central,
    "hyperdavester": law_hyperdavester,
    "andy-lutwyche": law_lutwyche,
    "mr-flynn-ib": law_mr_flynn,
    "burdett-maths": law_burdett,
    "hypatiamath": law_hypatiamath,
    "bjj-education-igcse-maths": law_bjj,
    "maths-with-mardon": law_mardon,
    "chemistry-with-tahsan": law_chem_tahsan,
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
        if RE_PROMO.search(t) or len(re.sub(r"\W+", "", t)) < 6:
            skip(slug, vid, t, "channel promo/meta content (no qualification register)")
            continue
        if RE_META.search(t):
            skip(slug, vid, t, "meta announcement (grade thresholds/timetable/results/assessment-admin) — no qualification register")
            continue
        exempt = bool(RE_IGCSE_TOK.search(t) or RE_4IT1.search(t) or RE_0417.search(t) or RE_4MA1.search(t)
                      or RE_4XM.search(t) or RE_WCH.search(t) or RE_0620.search(t) or RE_9701.search(t)
                      or RE_IAL_ANY.search(t))
        if not exempt and RE_NT_BOARD.search(t):
            skip(slug, vid, t, "NT-board title (AQA/OCR/IB/UK-GCSE/UK-GCE) — no spine course")
            continue
        if not exempt and RE_OLEVEL.search(t):
            skip(slug, vid, t, "O-Level register with no IGCSE spine-code token — no O-Level course in the spine (the P14 spine-code precedence law)")
            continue
        if not exempt and is_guidance(t, has_code=False):
            skip(slug, vid, t, "guidance/advice register (no qualification code in the title)")
            continue
        law(vid, t)

def main():
    for slug, law in LAWS.items():
        CURRENT_PROV[0] = slug
        n0_t, n0_a, n0_s = len(tier_b), sum(len(x) for x in judgment.values()), len(skips)
        judge_pool(slug, law)
        print(f"[{slug}] anchors +{len(tier_b)-n0_t}, routed +{sum(len(x) for x in judgment.values())-n0_a}, skips +{len(skips)-n0_s}", flush=True)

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
               "p22bCourses": P22B, "keepsByCourse": by_course},
              open(f"{WORK}/judgment_summary.json", "w"), indent=1)

if __name__ == "__main__":
    main()
