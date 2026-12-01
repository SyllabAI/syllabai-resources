#!/usr/bin/env python3
"""P23 judgment: route the 15 admitted residual-wave filing pools (16,444 uploads)
plus the FIVE un-adjudicated P15-era inventory admissions (3,036 uploads — the
P16 RESERVED-adjudication precedent) onto the english/humanities spine. Owner
order this session: "Proceed" on the P23 proposal — the english/humanities
registers (2026-12-02); the filing tranche rode resources PR #374.

The P15..P22 gate ladder, scoped to the registers the pools honestly carry:

  Class W  set-text work binds    — the P16 lit-21 law + the P17/P18 amendments
                                  (suffix-anchored binds with the author cross-check;
                                  possessive Author's Work; hashtag lookahead) over
                                  the lit-21 spine: the Vol 2 Part 4 poems, the prose
                                  set texts, the Stories of Ourselves lists, the
                                  2023-2025 drama lists. The multi-work tips class
                                  binds ONE multi-spec row at low (the P16 law).

  Tier B   paper/session anchors  — the 8021 GP register (the P12 law: 8021-token +
                                  paper + session evidence; the P20 question-set/
                                  worked-example amendment: 'Breaking down &
                                  analysing a CANDIDATE RESPONSE | 8021').

  Tier A   spec rows              — the GP TOPIC register (ace-the-exam 'Topic N
                                  <name>' — full informative-token containment >= 2
                                  tokens, unique best, the degenerate single-token
                                  bar of the P11 lesson); the EM verbatim topic/
                                  section-name binding (the P13 law) over the 8291
                                  spine; the AICE Unit-N-over-code law (the P20
                                  modular-science analog — AICE EM units 1-8 are the
                                  CIE topics 1-8) at confidence low with the
                                  multi-point disclosure.

Scope discipline of record: the owner's named registers (english/humanities)
drove the SWEEP; routing follows the pool registers per the P20 TARGETS
convention. The mixed-channel register law skips bare 'General Paper' titles
without an 8021/Cambridge-AS token (the 8807 Singapore dual — the P22 ginger
precedent); WAEC/WASSCE/AP/Maharashtra/CBSE and the Edexcel-anthology register
skip honest (NT-board law); readings-only channels skip honest (the audiobook
register — the thi-thuy-bui drop of the filing PR). 4GE1 183 stays open as
called (no pool — the scarcity call of record).

Exactly-once disposition of all 19,480 accounts, 0 collisions machine-checked.
Outputs work/p23/: tier-b.json, judgment.json, skips.json, judgment_summary.json
"""
import json, os, re, datetime
from collections import Counter

RES = "/home/z/my-project/worktrees/p23-judgment"
HUB = "/home/z/my-project/worktrees/hub-main-p23/apps/hub"
WORK = "/home/z/my-project/work/p23"
UTC = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
os.makedirs(WORK, exist_ok=True)

FILED_POOLS = [
    "wetherby-senior-english", "jazmin-henareh", "mr-ellis-english",
    "aurora-realm-of-english-literature", "easyenglitwith-sachin", "thecursed-culture",
    "english-language-and-literature-class", "learning-english-and-literature",
    "unemployed-future-famous-person", "mark-beales-mark-my-words", "iswearenglish",
    "miss-h", "learnwithcat", "riya-shaharkar", "thatgpguy",
]
ADMITTED_POOLS = [
    "english-with-ms-irum", "virtual-pathways", "miss-cutu", "mini-lessons-gp",
    "ace-the-exam",
]

LIT = "cie-igcse-english-literature-21"
GP = "cie-as-english-general-paper-21"
EM = "cie-as-environmental-management-20"
TARGETS = [LIT, GP, EM]
for course in TARGETS:
    assert os.path.exists(f"{HUB}/content/{course}/curriculum.json"), f"missing {course}"

LIT_POOLS = set(FILED_POOLS[:12])  # the 12 lit-register pools
GP_POOLS = {"english-with-ms-irum", "miss-cutu", "mini-lessons-gp", "riya-shaharkar",
            "thatgpguy", "ace-the-exam"}
EM_POOLS = {"virtual-pathways", "learnwithcat"}
assert set(FILED_POOLS) | set(ADMITTED_POOLS) == LIT_POOLS | GP_POOLS | EM_POOLS

# ---------------------------------------------------------------- spine parses
# lit-21: the P16 spec parser (the committed law) — verbatim shape
HUGHES15 = ["The Thought-Fox", "The Harvest Moon", "The Jaguar", "Football at Slack",
            "The Horses", "Roe-Deer", "Wind", "A Memory", "Relic", "Telegraph Wires",
            "Hawk Roosting", "Anniversary", "Cat and Mouse", "The Other", "Snowdrop"]

def norm(s):
    s = s.replace("\u2018", "'").replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"')
    s = re.sub(r"[^a-z0-9]+", " ", s.lower())
    return re.sub(r"\s+", " ", s).strip()

def clean(t):
    return t.replace("\u2018", "'").replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"')

lit_specs = []
cur_author = None
_litspine = json.load(open(f"{HUB}/spines/{LIT}.json"))
for n in _litspine["curriculum"]["nodes"]:
    if n.get("family") != "SPEC_POINT":
        continue
    raw, code = n.get("title", ""), n.get("code")
    t = clean(raw)
    author, works, kind = None, [], "structural"
    m = re.match(r"^(.{2,60}?),\s*'(.+)'$", t)
    if m:
        author, works, kind = m.group(1), [m.group(2)], "poem"
        if "following 15 poems" in works[0] or "may be found" in works[0]:
            author, works, kind = None, [], "structural"
    else:
        sm = re.match(r"^.*?From Stories of Ourselves Volume 2\s*,\s*the following 10 stories:(.*)$", t, re.S)
        if sm:
            segs = re.split(r"no\.\s*\d+\s*", sm.group(1))
            works, authors = [], []
            for seg in segs:
                m2 = re.match(r"^(.{2,60}?),\s*'((?:[^']|'(?=\w))+?)'(?!\w)", seg.strip())
                if m2:
                    authors.append(m2.group(1)); works.append(m2.group(2))
            author, works, kind = authors or None, works, "stories-list" if works else "structural"
        elif re.match(r"^Ted Hughes,?\s+the following 15 poems", t, re.I):
            author, works, kind = "Ted Hughes", [], "hughes-header"
        elif re.match(r"^(The Thought-Fox|The Jaguar|The Horses|Wind|Relic|Hawk Roosting|Cat and Mouse|Snowdrop)\b", t.strip()):
            works = [p for p in HUGHES15 if norm(p) in " " + norm(t) + " "]
            author, works, kind = cur_author, works, "hughes-pair" if works else "structural"
        else:
            cleaned = re.sub(r"\s*(begin teaching, check the set text list.*|Requirements:.*|Resources:.*|Cambridge School Shakespeare.*|Cambridge Literature series.*|Penguin Shakespeare.*|Oxford School Shakespeare.*|Heinemann Shakespeare.*|Longman School Shakespeare.*)$", "", t, flags=re.I)
            am = re.match(r"^((?:[A-Z][\w'.-]*\s+){1,3}?)([A-Z].+)$", cleaned)
            if am and not re.match(r"^(Candidates|From|Set texts|These)", cleaned):
                author, kind = am.group(1).strip(), "prose-drama"
                words = cleaned.split()
                works = [" ".join(words[k:]) for k in range(1, min(4, len(words)))]
    if kind == "hughes-header":
        cur_author = author
    elif kind != "hughes-pair":
        cur_author = None
    lit_specs.append({"code": code, "raw": raw, "author": author, "works": works, "kind": kind})
assert len(lit_specs) == 203, f"lit spec count {len(lit_specs)} != 203"

# GP-21: the topic-name table (the S1.xxx spine — all 73 under one topic family)
gpspine = json.load(open(f"{HUB}/spines/{GP}.json"))
GP_TOPICS = {n["code"]: (n["title"] or "") for n in gpspine["curriculum"]["nodes"]
             if n["family"] == "SPEC_POINT"}

# EM-20: topic/section nodes + spec points + the df table (the P22 ladder shape)
emspine = json.load(open(f"{HUB}/spines/{EM}.json"))
EM_NODES = emspine["curriculum"]["nodes"]
EM_TOPICS = [n for n in EM_NODES if n["family"] == "TOPIC"]
EM_SUBS = [n for n in EM_NODES if n["family"] == "SUBTOPIC"]
EM_PTS = [n for n in EM_NODES if n["family"] == "SPEC_POINT"]
STOP = set("""the a an of and or to in on for with without by is are be been use uses using
this that these those which who what when where how why all any both each other its it their
there from into onto about between during before after above below up down out off over under
limited include includes including state states describe explain define outline understand
identify evaluate assess analyse analyze demonstrate apply apply calculate solve show give term
terms know knowledge""".split())

def toks(s):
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

EM_DF = Counter()
for n in EM_NODES:
    if n["family"] in ("TOPIC", "SUBTOPIC"):
        for w in set(toks(n["title"] or "")):
            EM_DF[w] += 1
EM_TOPIC_TOKS = {n["code"]: set(toks(n["title"] or "")) for n in EM_TOPICS}

def topic_points_em(topic_code):
    tnum = topic_code.split("-T")[-1]
    return [p["code"] for p in EM_PTS if re.match(rf"^{re.escape(tnum)}\.\d+", p["code"])]

def sub_points_em(subcode):
    num = subcode.split(":")[-1].replace("SUB", "")
    return [p["code"] for p in EM_PTS if re.match(rf"^{re.escape(num)}\.\d+$", p["code"])]

GP_DF = Counter()
for t in GP_TOPICS.values():
    for w in set(toks(t)):
        GP_DF[w] += 1

# ---------------------------------------------------------------- registers
RE_GUIDE = re.compile(
    r"tips|tricks?\b|ace your|how to (ace|finish|overcome|stop|prepare|revise|write|score|answer|pass|get an|study)|"
    r"how (do i|this student|did|we)|survival guide|watch (this|before)|podcast|success|result day|interview|challenge|"
    r"parents? of|tour|platform|worried|nervous|resit|message|days? left|30 days|60 days|join now|score an a\*|a\* in|"
    r"game.?chang|studysmart|aitutor|revision in|month left|marking schemes|what you (need|can)|can't miss|"
    r"paper breakdown|important topics|fix of|lifesaver|one thing|stress|focus on what|sneak preview|live class|"
    r"whatsapp|daily dose|the reality of|full marks|made easy|sneak peek|you (need to|must) know|don't let|"
    r"checklist|shortcuts?\b|exam saving|ultimate guide|how i (got|wrote|scored)|stop failing|the secret to|"
    r"essay writing techniques|key points|mistakes to avoid|everything you (need|should) know|must know concepts|"
    r"master this fast|learn fast|crash course|concept breakdown|complete concept", re.I)
RE_NT = re.compile(r"\bAQA\b|\bOCR\b|\bIB\b|CBSE|NCERT|\bICSE\b|\bAP\b|Maharashtra|class\s*(9|10)th|"
                   r"\bWAEC\b|\bWASSCE\b|\bNECO\b|Junior\s*Cert|Leaving\s*Cert|\bSAT\b|Edexcel\s*English|"
                   r"An Inspector Calls|My Last Duchess|Half-Caste|War Photographer|Poem at Thirty|"
                   r"Power and Conflict|English Language Paper", re.I)
RE_CIE_TOK = re.compile(r"cambridge|\bCIE\b|\bCAIE\b|igcse|\b0475\b|\b0992\b|songs of ourselves|stories of ourselves", re.I)
RE_GP_TOK = re.compile(r"\b8021\b|general paper|GP\b(?![a-z])", re.I)
RE_CAMB_GP = re.compile(r"\b8021\b|cambridge.*general paper|as level.*general paper|english general paper", re.I)
RE_SESSION = re.compile(
    r"(may\s*[/ ]?\s*june|oct(?:ober)?\s*[/ -]?\s*nov(?:ember)?|feb(?:ruar)?y?\s*[/ -]?\s*mar(ch)?\.?"
    r"|\b(jan|jun|nov|feb|mar)\w*\s+20\d\d|20\d\d\s+(jan|jun|nov|feb|mar)|\b(jan|jun|nov|feb|mar)\s*20\d\d"
    r"|\b(?:ON|MJ|FM|F/M|M/J|O/N)[ ]?20?\d\d\b|\b(?:may|june|oct|nov)\s*20\d\d|\b(Winter|Summer)\s+(session\s+)?20\d\d\b)", re.I)
RE_GP_PAPER = re.compile(r"paper\s*[12]\b|comprehension|essay\b", re.I)
RE_WORKED = re.compile(r"candidate response|example essay|worked|solved|walkthrough|debrief|examiner", re.I)
RE_8291 = re.compile(r"\b8291\b|environmental management|AICE\s*Env", re.I)
RE_UNIT = re.compile(r"\bunits?\s*([1-8])\b(?:\s*[-&]\s*([1-8]))?", re.I)
RE_PROMO = re.compile(r"register now|subscribe|follow (me|us)|visit (our|my)|new (course|batch)|enrol|admissions? open|tuition|#GP\w*|is live!|batch registration|are (live|open)|workshop highlights|campus", re.I)
RE_META = re.compile(r"grade boundar|threshold|timetable|teacher profile|birthday|thanks for (all|your)|celebrat|farewell|teacher'?s day|graduation|monthly assessment|overview\b", re.I)
RE_READING = re.compile(r"read(?:ing)?\s+by\s|poetry collection|audiobook|read aloud|librivox", re.I)

TRAIL_JUNK = re.compile(
    r"\s*(\[?part\s+\d+(\s+of\s+\d+)?\]?|part\s+\d+|analysis|detailed analysis|"
    r"detailed commentary and analysis|commentary and analysis|full analysis|"
    r"line by line analysis|line by line|detailed commentary|commentary|"
    r"study guide.*|summary.*|explained.*|themes?.*|plot summary.*|character.*|"
    r"context.*|revision.*|notes.*|class.*|lesson.*)$", re.I)

tier_b, skips = [], []
judgment = {c: [] for c in TARGETS}

def skip(prov, vid, title, reason):
    skips.append({"video": vid, "title": title[:160], "provider": prov, "reason": reason})

def route(course, vid, prov, specs_list, confidence, reason):
    judgment[course].append({"id": vid, "provider": prov, "action": "keep",
                             "specs": specs_list, "confidence": confidence, "reason": reason})

def tb(course_list, vid, prov, title, code):
    for course in course_list:
        tier_b.append({"id": vid, "title": title, "provider": prov, "courses": [course],
                       "code": code, "kind": "past-paper-walkthrough"})

CURRENT_PROV = [None]

# ---------------------------------------------------------------- lit Class W
def extract_candidates(title):
    """The P16 law + the P17/P18 amendments (possessive Author's Work; hashtag strip)."""
    t = clean(re.sub(r"#\w+", " ", title))          # the P18 hashtag lookahead
    low = norm(title)
    flags = {"board": bool(RE_NT.search(t) and not RE_CIE_TOK.search(t)), "multi": False}
    spans, author = [], None
    mb = re.search(r"\bby\s+([A-Z][\w'.-]*(?:\s+[A-Z][\w'.-]+){0,3})", t)
    if mb:
        author = TRAIL_JUNK.sub("", norm(mb.group(1))).strip() or mb.group(1)  # strip 'Explained/Analysis' tails off captured authors
    if not author:
        mp = re.search(r"([A-Z][\w'.-]*(?:\s+[A-Z][\w'.-]+){0,2})'s\s+[A-Z]", t)  # P17 possessive
        if mp: author = mp.group(1)
    for q in re.findall(r"'((?:[^']|'(?=\w))+?)'(?!\w)(?=\s*by\b|\s*[\u2013\-:;,()]|$)", t):
        if len(norm(q)) >= 3: spans.append(q)
    segs = [s for s in re.split(r"\s+[-\u2013]\s+", t) if s.strip()]
    for i, seg in enumerate(segs):
        ns = norm(seg)
        if len(ns) >= 4: spans.append(seg)
        if 0 < i < len(segs) - 1 and len(ns.split()) <= 3 and not re.search(r"\d", ns) \
           and not re.search(r"igcse|literature|cambridge| cie", ns, re.I) and author is None:
            author = seg
    if ":" in t:
        head = t.split(":")[0]
        if not re.search(r"insights|tips", head, re.I) and len(norm(head)) >= 4:
            spans.append(head)
    for mseg in re.findall(r"(?::|\()\s*([^:()]{10,140}?)(?:\)|$)", t):
        if "," in mseg and not re.search(r"Act\s|scene\s", mseg):
            parts = mseg.split(",")
            good = [p for p in parts if 3 <= len(norm(p)) <= 60]
            if len(good) >= 2:
                spans += good; flags["multi"] = True
    mu = re.match(r"^(.{2,90}?)\s+by\s+[A-Z]", t, re.I)
    if mu and not re.search(r"\bAct\s+\d\b", mu.group(1)):
        spans.append(mu.group(1))
    mj = re.match(r"^([A-Z][^:]{2,60}?)\s+Act\s+(?:[IVXLC]+|\d+)", t)
    if mj: spans.append(mj.group(1))
    if re.search(r"hughes", low):
        for h in HUGHES15:
            nh = norm(h)
            if re.search(r"(?<![a-z0-9])" + re.escape(nh) + r"(?![a-z0-9])", low):
                spans.append(h)
    seen, out = set(), []
    for w in spans:
        nw = norm(w)
        while True:
            nw2 = TRAIL_JUNK.sub("", nw).strip()
            if nw2 == nw: break
            nw = nw2
        if nw and nw not in seen:
            seen.add(nw); out.append(nw)
    return author, out, flags

def spine_hits(span):
    """Returns (spec, kind) pairs — kind is 'exact' or 'suffix' (the re-adjudication
    gate keys on it: suffix binds of SHORT/GENERIC work names leak the idiom/meaning
    register ('Get the Show On the Road', 'For a Song', 'Post Boxes', 'Bump in the
    Road') and the trivia register ('Who is Everest named after?') — the first run's
    degenerate rows of record, corrected here."""
    hits = []
    for s in lit_specs:
        if not s["works"]: continue
        for w in s["works"]:
            nw = norm(w)
            if not nw: continue
            if span == nw:
                hits.append((s, "exact")); break
            if (len(nw) >= 4 and span.endswith(" " + nw)) \
               or nw == "the " + span or nw == "a " + span:
                hits.append((s, "suffix")); break
    return hits

def author_ok(title_author, spec_author):
    """The P23 SURNAME law (the re-adjudication tightening of record): with a title
    author present, agreement requires the surname (last token) to match, OR a
    whole-name subset relation (initials/honorific variants), OR a >=2-token
    intersection. The plain 1-token intersection is NOT enough ('Thomas Bailey
    Aldrich' vs 'Edward Thomas' must NOT agree on the shared 'Thomas')."""
    if not title_author: return True
    ta = set(norm(title_author).split())
    if not ta: return True
    sa_list = spec_author if isinstance(spec_author, list) else [spec_author]
    if not sa_list or all(not s for s in sa_list): return True
    for sa in sa_list:
        sa_t = set(norm(sa).split())
        if not sa_t:
            continue
        if ta <= sa_t or sa_t <= ta:
            return True
        # the SURNAME law: last-token EQUALITY both ways (membership is too weak —
        # 'Thomas Bailey Aldrich' carries 'thomas' as a first name)
        if norm(title_author).split()[-1] == norm(sa).split()[-1]:
            return True
        if len(ta & sa_t) >= 2:
            return True
    return False


def _short_work(nw):
    return len(nw) < 10 or " " not in nw

RE_LIT_REG = re.compile(r"cambridge|\bCIE\b|\bCAIE\b|igcse|\b0475\b|\b0992\b|songs of ourselves|stories of ourselves|english literature|\bliterature\b", re.I)

def law_lit(vid, title):
    prov = CURRENT_PROV[0]
    author, works, flags = extract_candidates(title)
    # segment-author fallback: a title segment naming the spine author (after the
    # trailing-junk strip) IS author evidence — "'After' - Philip Bourke Marston
    # REVISION" resolves the author without a 'by' clause
    seg_authors = []
    raw_t = clean(re.sub(r"#\w+", " ", title))
    work_norms = set()
    for w in works:
        work_norms.add(w)
    for seg in re.split(r"\s+[-\u2013]\s+", raw_t):
        ns = TRAIL_JUNK.sub("", norm(seg)).strip()
        if ns and ns not in work_norms:
            seg_authors.append(ns)
    matched = {}
    for w in works:
        for s, kind in spine_hits(w):
            # the re-adjudication gate of record: SHORT/GENERIC work names (single-word
            # or <10 chars — rain/song/boxes/after/wind) need a REAL agreeing author
            # (by-clause or a title segment naming the author) OR the CIE-lit register
            # token — exact AND suffix binds both gated (the first run's degenerate
            # idiom/trivia rows of record: 'Get the Show On the Road' -> 'The Road',
            # 'For a Song' -> 'Song', 'Post Boxes' -> 'Boxes', 'Evolutionary Hymn' ->
            # 'Song' via a bare exact 'Song' segment)
            sa_list = s["author"] if isinstance(s["author"], list) else ([s["author"]] if s["author"] else [])
            seg_agrees = bool(sa_list) and any(
                author_ok(seg_a, s["author"]) for seg_a in seg_authors if seg_a)
            if any(_short_work(norm(w2)) for w2 in s["works"]
                   if norm(w2) and (norm(w2) == w or w.endswith(" " + norm(w2)))):
                if not ((author and author_ok(author, s["author"])) or seg_agrees
                        or RE_LIT_REG.search(title)):
                    continue
            if author_ok(author, s["author"]):
                matched.setdefault(s["code"], s)
    if flags["board"] and not matched:
        skip(prov, vid, title, "NT-board/UK-GCSE/Edexcel-anthology title with no spine set-text bind (the NT-board law)")
        return
    if not matched:
        skip(prov, vid, title, "no spine set-text bind at the committed Class W predicate bar (the P16 suffix-anchored law + the P23 short-work re-adjudication gate: suffix binds of short/generic work names need an agreeing author or the CIE-lit register token)")
        return
    codes = sorted(matched)
    multi = flags["multi"] or len(codes) > 1
    route(LIT, vid, prov, codes, "low" if multi else "medium",
          f"Class W set-text bind (the P16 law + the P17/P18 amendments; suffix-anchored with the P23 surname author cross-check and the short-work gate): "
          f"title names {', '.join(c for c in codes[:4])}{' ...' if len(codes) > 4 else ''} — "
          f"{'multi-work row at the disclosed low bar' if multi else 'single-work bind'}")

# ---------------------------------------------------------------- GP laws
def law_gp(vid, title):
    prov = CURRENT_PROV[0]
    has_tok = bool(RE_GP_TOK.search(title))
    has_camb = bool(RE_CAMB_GP.search(title))
    # Tier B: the 8021 session/paper anchor register (the P12 law + the P20 worked-example amendment)
    if has_camb and RE_SESSION.search(title) and RE_GP_PAPER.search(title):
        tb([GP], vid, prov, title,
           "8021 session/paper register anchor (the P12 law; the Cambridge-AS GP token + paper + session evidence)")
        return
    if has_camb and RE_WORKED.search(title):
        tb([GP], vid, prov, title,
           "8021 worked-example register anchor (the P20 question-set/worked-example amendment)")
        return
    if has_camb and re.search(r"\bpaper\s*[12]\b", title, re.I):
        tb([GP], vid, prov, title,
           "8021 paper-level register anchor (the P12 law)")
        return
    # Tier A: the GP TOPIC register — full informative-token containment >= 2 tokens, unique best
    tt = set(toks(title))
    best, best_score = None, 0
    for code, name in GP_TOPICS.items():
        nt = set(toks(name))
        if len(nt) < 2:
            continue
        if nt <= tt and len(nt) >= 2:
            score = len(nt) * 10 + sum(1 for w in nt if GP_DF.get(w, 99) <= 3)
            if score > best_score:
                best, best_score = (code, name, sorted(nt)), score
            elif score == best_score and best:
                best = (code, name, sorted(nt)) if len(nt) > len(set(toks(best[1]))) else best
    if best:
        code, name, toks_hit = best
        uniq = [w for w in toks_hit if GP_DF.get(w, 99) <= 3]
        if len(uniq) >= 1 and len(set(toks(name))) >= 2:
            route(GP, vid, prov, [code], "low",
                  f"GP TOPIC register bind (full informative-token containment, >=2 tokens — the degenerate single-token bar of the P11 lesson): "
                  f"title names topic {code} '{name[:60]}' via token(s) {toks_hit[:6]}")
            return
    if has_tok and not has_camb:
        skip(prov, vid, title, "bare 'General Paper' title without the Cambridge-AS/8021 token — the mixed-register law skips (the 8807 Singapore dual; the P22 ginger precedent)")
        return
    if RE_GUIDE.search(title) or not has_tok:
        skip(prov, vid, title, "guidance/technique register or off-register title with no honest GP bind at the committed bar")
        return
    skip(prov, vid, title, "8021-register title with no paper/session anchor evidence and no distinctive topic match at the committed bar")

# ---------------------------------------------------------------- EM laws
def em_verbatim_topic(title):
    tn = norm(re.sub(r"\|.*$", "", title))
    for n in EM_TOPICS:
        nt = norm(n.get("title") or "")
        if len(nt) >= 8 and nt and nt in tn:
            pts = topic_points_em(n["code"])
            if pts:
                return (n, pts, "verbatim-topic")
    for n in EM_SUBS:
        nt = norm(n.get("title") or "")
        if len(nt) >= 8 and nt and nt in tn:
            pts = sub_points_em(n["code"])
            if pts:
                return (n, pts, "verbatim-section")
    return None

def em_token_bind(title):
    tt = set(toks(title))
    best, best_score = None, 0
    for n in EM_PTS:
        pt = set(toks(n["title"] or ""))
        if not pt:
            continue
        hits = tt & pt
        if not hits:
            continue
        dmax = max(EM_DF.get(w, 99) for w in hits)
        distinctive = [w for w in hits if EM_DF.get(w, 99) <= 3]
        score = len(distinctive) * 10 + len(hits)
        if len(distinctive) >= 2 or (len(hits) >= 3 and dmax <= 6):
            if score > best_score:
                best, best_score = (n, sorted(hits), dmax), score
    return best

def law_em(vid, title):
    prov = CURRENT_PROV[0]
    has_em = bool(RE_8291.search(title))
    # the AICE Unit-N-over-code law (the P20 modular-science analog): AICE EM units 1-8
    # ARE the CIE topics 1-8 of the 8291 spine — disclosed multi-point rows at low
    if has_em:
        un = RE_UNIT.search(title)
        if un:
            lo = int(un.group(1))
            hi = int(un.group(2)) if un.group(2) else lo
            pts = []
            for k in range(lo, hi + 1):
                tp = next((n for n in EM_TOPICS if re.search(rf"-T{k}$", n["code"])), None)
                if tp:
                    pts += topic_points_em(tp["code"])
            if pts:
                multi = hi > lo
                route(EM, vid, prov, pts, "low",
                      f"AICE Unit-N-over-code bind (the P20 modular-science analog — AICE EM units ARE the 8291 topics): "
                      f"'{title[:70]}' names unit(s) {lo}{('-' + hi.__str__()) if multi else ''} — "
                      f"topic points bound at the disclosed {'multi-unit ' if multi else ''}title-only bar")
                return
        v = em_verbatim_topic(title)
        if v:
            n, pts, cls = v
            route(EM, vid, prov, pts, "low",
                  f"{cls} binding (the P13 law): title names {n['family'].lower()} '{(n.get('title') or '')[:60]}' — "
                  f"points bound at the disclosed title-only bar")
            return
        b = em_token_bind(title)
        if b:
            n, hits, dmax = b
            conf = "medium" if sum(1 for w in hits if EM_DF.get(w, 99) <= 3) >= 2 else "low"
            route(EM, vid, prov, [n["code"]], conf,
                  f"title names {n['code']} '{(n['title'] or '')[:60]}' via token(s) {hits[:5]} (df {dmax})")
            return
    if not has_em:
        skip(prov, vid, title, "off-register title (the pool's non-EM remainder — IA2 Physics/GCSE-science classes etc.) with no spine course in the P23 scope")
        return
    skip(prov, vid, title, "8291-register title with no verbatim/topic/token binding at the committed bar")

LAWS = {}
for slug in LIT_POOLS:
    LAWS[slug] = law_lit
for slug in GP_POOLS:
    LAWS[slug] = law_gp
for slug in EM_POOLS:
    LAWS[slug] = law_em
assert set(LAWS) == set(FILED_POOLS) | set(ADMITTED_POOLS)

# ---------------------------------------------------------------- pool load
pool = []
_seen = set()
for slug in FILED_POOLS + ADMITTED_POOLS:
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
            skip(slug, vid, t, "meta announcement (grade thresholds/timetable/overview/admin) — no qualification register")
            continue
        if RE_READING.search(t):
            skip(slug, vid, t, "readings-only register (the audiobook/poetry-collection class — the thi-thuy-bui drop law of the filing PR)")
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
               "keepsByCourse": by_course},
              open(f"{WORK}/judgment_summary.json", "w"), indent=1)

if __name__ == "__main__":
    main()
