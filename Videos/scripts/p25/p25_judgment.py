#!/usr/bin/env python3
"""P25 judgment: route the 26 admitted residual-wave filing pools (7,818 uploads)
onto the next-tier spine. Owner order this session: "Proceed with Next lane" —
the P25 residual wave on the next tier: igcse-geography-19 (4GE1, 183 left — the
scarcity call of record) and ial-chemistry-17 (WCH, 141 left — the
supply-bottleneck call of record); the filing tranche rode resources PR #381.

The P15..P24 gate ladder, scoped to the registers the pools honestly carry:

  Tier B  paper/session anchors  — NONE of record this wave: no P25 pool carries a
                                  unit-session register as its primary face (the
                                  P22 4MA1-H lesson stands: paper-question
                                  registers anchor without binding). The
                                  session-heavy faces (chemistry-with-ir 246
                                  session-pattern titles, science-shorts 126,
                                  toby-dunkin 50) SKIP per the paper-question
                                  register law — ledgered, not anchored.

  Tier A  spec rows              — the WCH CP GATE (machine-checkable: 'core
                                  practical N' in the title binds the spine's CORE
                                  PRACTICAL N point at medium — the P24 WBI
                                  CP-gate analog; WCH CP1/3/5/6/7/15 unmapped of
                                  record; bind-only-if-unmapped);
                                  the WCH SPEC-CODE GATE (the chemworks 'IAL
                                  Pearson Edexcel Chemistry 1.6 <topic>' register —
                                  the explicit point code + >=1 topic-token
                                  agreement with the named point, both
                                  machine-checkable; the code regex is
                                  prefix-safe: (?<![\\d.])CODE(?!\\d));
                                  the TOPIC-LECTURE gate (the P24-committed bar of
                                  record, verbatim: route B the verbatim adjacent
                                  bigram with both tokens df<=2 and >=1 at df==1,
                                  route T >=3 agreeing tokens with >=1 defining
                                  df==1 token, unique-best over ALL spine points
                                  incl. mapped with bind-only-if-unmapped —
                                  duplicate coverage skips; the GENERIC-META
                                  blocklist; the first-run/second-run corrections
                                  of record);
                                  the 4GE1 topic-lecture + fieldwork gate (the same
                                  bar over the geography spine — the S9
                                  transferable-skills meta points carry the
                                  STRUCTURAL 0-bind call of record: their titles
                                  name no distinctive content tokens, no video
                                  supply exists as topic lectures — disclosed, not
                                  silently left).

  NO topic-over-code route of record for WCH — the numbering-collision class:
  the 'EDEXCEL Topic 8 Energetics I REVISION' register is the 4CH1 (A-level)
  numbering (WCH topic 8 is Redox) — a code-over-code bind would be WRONG (the
  spine-code precedence law of record). CIE-tokened titles (9701/0620/Cambridge)
  skip the WCH face AS CALLED (no CIE face in the owner scope).

  Multi-board law                — the fiifi dual-side precedent: NT-board tokens
                                  do NOT kill a title that rides an Edexcel/IGCSE
                                  face token; board-tokenless UK GCSE geography
                                  faces ride the token gate with the cross-register
                                  disclosure.

  Structural guards              — the CHEM_CONTEXT guard (a title with no
                                  chemistry-context token cannot honestly bind a
                                  WCH point — the P24 bio-context guard analog)
                                  and the GEO_CONTEXT guard for the geography
                                  face; the HUB-UNION duplicate-coverage skip (the
                                  allery-chemistry 41 shipped ids of the P2F
                                  lineage — machine-checked against the hub
                                  union).

Exactly-once disposition of all 7,818 accounts, 0 collisions machine-checked.
Outputs work/p25/: tier-b.json (expected empty of record), judgment.json,
skips.json, judgment_summary.json
"""
import json, os, re, glob, datetime
from collections import Counter

RES = "/home/z/my-project/repos/syllabai-resources"
HUB = "/home/z/my-project/repos/syllabai-v2-fresh/apps/hub"
WORK = "/home/z/my-project/work/p25"
UTC = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
os.makedirs(WORK, exist_ok=True)

POOLS = json.load(open(os.path.join(WORK, "p25_pools.json")))["pools"]

GEO = "igcse-geography-19"
WCH = "ial-chemistry-17"
TARGETS = [GEO, WCH]
for course in TARGETS:
    assert os.path.exists(f"{HUB}/spines/{course}.json"), f"missing {course}"

POOL_COURSES = {
    # chemistry faces -> WCH
    "lifeboat-teachers": [WCH],
    "chemworks": [WCH],
    "education-equation": [WCH],
    "charliesk": [WCH],
    "farnborough-chemistry": [WCH],
    "lajoydoeschemistry": [WCH],
    "gradefruit": [WCH],
    "chemistry-in-a-nutshell": [WCH],
    "lucas-learns": [WCH],
    "hrchem": [WCH],
    "chemistry-ial": [WCH],
    "the-chemistry-tutor": [WCH],
    "chemistry-student": [WCH],
    "chemistry-with-ir": [WCH],
    "allery-chemistry": [WCH],
    "science-shorts": [WCH],
    "royal-society-of-chemistry": [WCH],
    "tailored-tutors": [WCH],
    "toby-dunkin": [WCH],
    # geography faces -> 4GE1
    "geography-juice": [GEO],
    "ths-geog": [GEO],
    "freegeographylessons": [GEO],
    "omg-revision": [GEO],
    "mrs-spicer": [GEO],
    "viking-geo": [GEO],
    "hrb-education": [GEO],
}
assert set(POOL_COURSES) == {p["slug"] for p in POOLS}, "pool register mismatch"

# ---------------------------------------------------------------- spine parses
def spine_points(course):
    s = json.load(open(f"{HUB}/spines/{course}.json"))
    pts = [n for n in s["curriculum"]["nodes"] if n["family"] == "SPEC_POINT"]
    tops = [n for n in s["curriculum"]["nodes"] if n["family"] == "TOPIC"]
    subs = [n for n in s["curriculum"]["nodes"] if n["family"] == "SUBTOPIC"]
    return pts, tops, subs

GEO_PTS, GEO_TOPS, GEO_SUBS = spine_points(GEO)
WCH_PTS, WCH_TOPS, WCH_SUBS = spine_points(WCH)

STOP = set("""the a an of and or to in on for with without by is are be been use uses using
this that these those which who what when where how why all any both each other its it their
there from into onto about between during before after above below up down out off over under
may can must know understand be able recognise describe explain define outline discuss
evaluate assess analyse analyze demonstrate apply calculate solve show give including include
includes such as well more most some one two number numbers term terms new use used
data different difference various type types kind form forms part parts section chapter unit
lesson video gcse igcse maths math biology level as a2 edexcel cie cambridge pearson
higher foundation paper exam exams revision revise practice questions question
given through coordinate coordinates
able case named developed developing emerging country countries
topic topics unit units
chemistry chem chemical geography geographical geograph
across red""".split())
# the P24 GENERIC-META blocklist of record + the P25 additions (spec-language
# structure words that cannot serve as the distinctive token of any bind)
GENERIC_META = {"example", "examples", "formula", "formulas", "course", "training",
                "introduction", "intro", "tutorial", "basics", "recap",
                "walkthrough", "guide", "explained", "practice",
                "range", "ways", "problems", "characteristics",
                "large", "scale", "small",
                "cold", "hot", "dilute", "concentrated", "aqueous"}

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

GEO_DF, WCH_DF = build_df(GEO_PTS), build_df(WCH_PTS)
GEO_TOKS = {p["code"]: set(toks(p.get("title") or "")) for p in GEO_PTS}
WCH_TOKS = {p["code"]: set(toks(p.get("title") or "")) for p in WCH_PTS}

def seq_toks(s):
    """The title token SEQUENCE (order preserved) for the bigram route."""
    return toks(s)

def bigrams_of(tk):
    return list(zip(tk, tk[1:]))

def build_bigrams(points):
    bi = {}
    for p in points:
        bi[p["code"]] = set(bigrams_of(seq_toks(p.get("title") or "")))
    return bi

GEO_BI, WCH_BI = build_bigrams(GEO_PTS), build_bigrams(WCH_PTS)

# WCH CORE PRACTICAL numbering map (the machine-checkable CP gate of record)
CP_BY_NUM = {}
for p in WCH_PTS:
    m = re.search(r"CORE PRACTICAL\s*(\d+)", (p.get("title") or "").upper())
    if m:
        CP_BY_NUM[int(m.group(1))] = p["code"]

# current bound points (dedup + movement preview) — per target
TREE = f"{HUB}/content/video-map"
bound = {}
for course in TARGETS:
    d = json.load(open(f"{TREE}/{course}.json"))
    s = set()
    for m in d.get("mappings") or []:
        s |= set(m.get("specs") or [])
    bound[course] = s

# the hub shipped union (the P2F allery lineage duplicate-coverage skip)
hub_union = set()
for fp in glob.glob(TREE + "/*.json"):
    if fp.endswith("registry.json"):
        continue
    hub_union |= {v["id"] for v in json.load(open(fp)).get("videos", [])}

# ---------------------------------------------------------------- registers
RE_PAPER = re.compile(
    r"past\s*paper|papers?\s*[0-9]|paper\s*[12]\b|\bQ\s?\d+\b|question\s*\d+|"
    r"(may|jun|oct|nov|jan|feb|mar)[a-z]*\s*[/ -]?\s*20\d\d|20\d\d\s*(may|jun|oct|nov|jan)|"
    r"(may|june|october|november|january)\s+20\d\d|\b(M/J|O/N|F/M|ON|MJ|FM)\s?20?\d\d\b|"
    r"specimen|mark\s*scheme|exam\s*solution|worked\s*(solutions?|examples?)|beat the nation|"
    r"classified\s*past|solving\s*papers?|paper\s*discussion|walkthrough|question of the week|"
    r"classified\s+questions?|unit\s*[1-6]\s*(jan|jun|may|oct|nov)", re.I)
RE_NT = re.compile(
    r"\bAQA\b|\bOCR\b|\bIB\b|IBDP|MYP|CBSE|NCERT|\bICSE\b|\bAP\b\b|\bSAT\b|\bGED\b|"
    r"Maharashtra|class\s*(9|10|11|12)\b|11th\s*|12th\s*|1st\s*Year|Junior\s*Cert|"
    r"Leaving\s*Cert|\bWAEC\b|\bWASSCE\b|\bNECO\b|\bTOEFL\b|common\s*core|nys\s*regents|"
    r"grade\s*[1-8]\b|grade\s*1[012]\b|elementary|kindergarten|\bC[1-4]\b|\bFP[1-3]\b|\bP[1-5]\b|\bM[12]\b|\bS[12]\b|"
    r"\bHSC\b|\bNSC\b|\bATAR\b|\bUPSC\b|\bIAS\b|\bNLSC\b|for\s*kids|grade\s*12\b", re.I)
RE_EDEXCEL_TOK = re.compile(r"edexcel|edxcel|\bial\b|\bwch1[1-6]\b|\b4ge1\b|igcse\s*(chem|geo)|\bpearson\b", re.I)
RE_CIE_FACE = re.compile(r"\bCIE\b|\bCAIE\b|\bCambridge\b|\b9701\b|\b0620\b|\b9700\b|\b5070\b", re.I)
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
    r"course preview|diagnostic questions|misconception|SUCCESS TIPS|HOW TO PASS", re.I)
RE_PROMO = re.compile(r"register now|subscribe|follow (me|us)|visit (our|my)|new (course|batch)|enrol|"
                      r"admissions? open|tuition|#\w+|is live!|batch registration|are (live|open)|"
                      r"workshop|webinar|meet-?up|olympiad|talent|practice questions|free meet", re.I)
RE_META = re.compile(r"grade boundar|threshold|timetable|teacher profile|birthday|thanks for (all|your)|"
                     r"celebrat|farewell|teacher'?s day|graduation|monthly assessment|overview\b|"
                     r"science week|mid ?term|obturation", re.I)
RE_MEGA = re.compile(r"all of|everything (about|you need)|whole of|entire|complete revision|"
                     r"all topics|mega|cram|in one video|in 1 video", re.I)

tier_b, skips = [], []
judgment = {c: [] for c in TARGETS}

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
    if RE_PAPER.search(title):
        return "paper-question register (session/past-paper/question-tokened — the P22 4MA1-H lesson of record: anchors do not bind points; no P25 pool carries a unit-session primary register)"
    if RE_NT.search(title) and not RE_EDEXCEL_TOK.search(title):
        return "NT-board/other-qualification register (AQA-only/OCR-only/IB/HSC/AP/UPSC/Grade-12-SA/US-elementary — no Edexcel/IGCSE-face token rides)"
    return None

CHEM_CONTEXT = {"chem","chemical","chemistry","reaction","reactions","react","reacting","reagent","reagents",
                "acid","acids","alkali","alkaline","base","bases","salt","salts","ion","ions","ionic","covalent",
                "bond","bonding","bond","mole","moles","molar","titration","titrations","enthalpy","entropy",
                "energetic","energetics","lattice","born","haber","oxidation","reduction","redox","disproportionation",
                "alkane","alkanes","alkene","alkenes","halogenoalkane","halogenoalkanes","haloalkane","haloalkanes",
                "alcohol","alcohols","aldehyde","aldehydes","ketone","ketones","carbonyl","carbonyls",
                "carboxylic","ester","esters","acyl","chloride","chlorides","amide","amides","amine","amines",
                "amino","nitrile","benzene","arene","arenes","phenol","phenols","aromatic","delocalised",
                "isomer","isomers","isomerism","stereoisomer","chirality","optical","racemic","nucleophile",
                "nucleophilic","electrophile","electrophilic","radical","radicals","homolytic","heterolytic",
                "fission","substitution","addition","elimination","hydrolysis","combustion","distillation",
                "cracking","polymer","polymers","polymerisation","monomer","spectra","spectrum","spectrometry",
                "spectroscopy","nmr","infrared","mass","chromatography","tlc","rate","rates","kinetic","kinetics",
                "catalyst","catalysts","catalysed","equilibrium","equilibria","le","chatelier","reversible",
                "collision","maxwell","boltzmann","electron","electrons","orbital","orbitals","subshell","subshell",
                "ionisation","isotope","isotopes","nucleus","nuclear","proton","proton","neutron","periodic",
                "periodicity","group","halogen","halogens","noble","transition","metal","metals","precipitate",
                "flame","anion","cation","anions","cation","hydrogen","oxygen","carbon","nitrogen","sulfur",
                "chlorine","bromine","iodine","fluorine","sodium","potassium","magnesium","calcium","lithium",
                "solution","solutions","concentration","dilution","standard","volumetric","burette","pipette",
                "practical","experiment","experimental","laboratory","crystallisation","organic","synthesis",
                "yield","atom","economy","avogadro","stoichiometry","empirical","molecular","formulae","gas",
                "volume","volumes","polar","polarity","dipole","intermolecular","hydrogen","van","der","waals"}

GEO_CONTEXT = {"geograph","geography","river","rivers","coast","coastal","climate","urban","rural","urbanisation",
               "migration","globalisation","tourism","development","welfare","ecosystem","ecosystems","biome",
               "biomes","desertification","deforestation","rainforest","fieldwork","sampling","hydrograph",
               "hydrographs","drainage","basin","watershed","flood","floods","flooding","erosion","deposition",
               "landform","landforms","cyclone","cyclones","hurricane","earthquake","earthquakes","volcano",
               "volcano","tectonic","tectonics","plate","hazard","hazards","employment","energy","renewable",
               "megacity","megacities","settlement","settlements","population","malthus","boserup","tourist",
               "trade","wto","imf","stakeholder","choropleth","pyramid","transect","quadrat","hypothesis"}

def guard_reason(slug, course, title):
    """The cross-subject guards of record: a title with no context token of the
    target spine's subject cannot honestly bind (the P24 bio-context guard
    analog)."""
    if course == WCH and not (set(toks(title)) & CHEM_CONTEXT):
        return "off-subject remainder (no chemistry-context token — the P25 chem-context guard of record, the P24 bio-context analog)"
    if course == GEO and not (set(toks(title)) & GEO_CONTEXT):
        return "off-subject remainder (no geography-context token — the P25 geo-context guard of record)"
    return None

def cie_face_reason(title, course):
    """The spine-code precedence law of record: CIE-tokened titles bind the CIE
    faces (out of the owner scope) — they skip the WCH/4GE1 faces AS CALLED unless
    an Edexcel/IGCSE-face token rides (the fiifi dual law)."""
    if RE_CIE_FACE.search(title) and not RE_EDEXCEL_TOK.search(title):
        return "off-scope CIE face (the spine-code precedence law of record — the 9701/0620/CIE registers bind the CIE spines, not the owner-scoped faces)"
    return None

def best_point_match(title_toks, title_bigrams, toks_by_code, bigrams_by_code, df, bound_set):
    """Return (code, conf, agree, kind) for the strictly-best unique match, else None.
    Committed P24 ladder of record, verbatim (route B the verbatim adjacent bigram
    with both tokens df<=2 and >=1 at df==1; route T >=3 agreeing tokens with >=1
    defining df==1 token; unique-best over ALL spine points incl. mapped with
    bind-only-if-unmapped — duplicate coverage skips; the GENERIC-META blocklist
    tokens cannot anchor any bind)."""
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
                      # adjacent pair) — the P24 'resonance structures' class dies here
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
seen = set()  # every dispositioned id (keep or skip) — the exactly-once guard
per_course_new_points = {c: set() for c in TARGETS}

# the spec-code regexes for WCH (prefix-safe exact-code matching)
def code_rx(code):
    esc = re.escape(code)
    return re.compile(r"(?<![\d.])" + esc + r"(?!\d)")

WCH_CODE_RX = {c: code_rx(c) for c in WCH_TOKS}

# the point-title map for the CP content-consistency check
pts_by_code = {p["code"]: (p.get("title") or "") for p in WCH_PTS}

# the POINT-FRAME GUARDS of record (the second-run audit corrections — the P24
# structural-guard analog, point-scoped and machine-checkable):
#   WCH 2.4 — the number-determination frame: a 2.4 bind must carry an atom/number
#     frame token (the 'Deflection of subatomic particles in an electric field'
#     mass-spec-deflection class dies — the honest face 2.6 is a DIFFERENT point)
WCH_FRAME = {"2.4": {"atom", "atomic", "mass", "number", "ion", "element", "proton", "neutron", "electron"}}
#   4GE1 S2.175 — the coastal frame: a coastal-management-strategies bind must NOT
#     carry the river-frame token (the 'Managing river floods - hard engineering'
#     class dies — the river-management register has no strategies point in the
#     spine; S1.162 is the CASE-STUDIES point, a different frame)
GEO_FRAME = {"4GE1-S2.175": {"river"}}

def frame_guard(course, code, title):
    if course == WCH:
        need = WCH_FRAME.get(code)
        if need and not (set(toks(title)) & need):
            return "point-frame mismatch (the 2.4 number-determination frame requires an atom/number frame token — the mass-spec-deflection class, the second-run audit correction of record)"
    else:
        bad = GEO_FRAME.get(code)
        if bad and (set(toks(title)) & bad):
            return "point-frame mismatch (the S2.175 COASTAL strategies point cannot bind a river-frame title — the river-flood-management class, the second-run audit correction of record; the river-management register carries no strategies point in the spine)"
    return None

def spec_code_gate(title, course):
    """The WCH spec-code register of record: the explicit point code in an
    IAL/Edexcel chemistry title ('IAL Pearson Edexcel Chemistry 1.6 Empirical &
    molecular formulae') + >=1 topic-token agreement with the named point — both
    machine-checkable. Returns (code, agree) or None."""
    if course != WCH:
        return None
    m = re.search(r"(?:IAL|Edexcel|Edxcel|Pearson)[^.]{0,44}?[Cc]hemistry\s+(\d+\.\d+)", title)
    if not m:
        return None
    code = m.group(1)
    if code not in WCH_TOKS or code in bound[WCH]:
        return None
    agree = set(toks(title)) & WCH_TOKS[code]
    if not agree:
        return None
    return code, agree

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
        if vid in seen:
            skip(prov, vid, title, "intra-P25 duplicate upload (first pool of record keeps the disposition)")
            continue
        if vid in hub_union:
            skip(prov, vid, title, "already-shipped duplicate coverage (the P2F pool of record lineage — machine-checked against the hub union)")
            seen.add(vid)
            continue
        kept = False
        for course in POOL_COURSES[slug]:
            if kept:
                break
            gsr = gate_skip_reason(title, course) or cie_face_reason(title, course) or guard_reason(slug, course, title)
            if gsr:
                continue
            tt = set(toks(title))
            tb = set(bigrams_of(seq_toks(title)))
            # (a) the WCH CP gate — machine-checkable numbering with content consistency
            if course == WCH:
                m = re.search(r"core\s*practical\s*(\d+)", title, re.I)
                if m:
                    n = int(m.group(1))
                    code = CP_BY_NUM.get(n)
                    if code and code not in bound[WCH]:
                        # the CONTENT-CONSISTENCY requirement of record (the second-run
                        # audit correction): the title must carry >=1 CONTENT token
                        # agreeing with the CP point's title beyond the register
                        # tokens ('core','practical') — the 'Oxidation of Propanol
                        # Core Practical 5' self-numbering-conflict class (the
                        # channel's own practical numbering conflicts with the spine
                        # of record) dies here
                        ptoks = set(toks(pts_by_code[code])) - {"core", "practical"}
                        ctoks = set(toks(title)) - {"core", "practical"}
                        if ctoks & ptoks:
                            route(WCH, vid, prov, [code], "medium",
                                  f"CORE PRACTICAL {n} numbering match with content consistency (the machine-checkable WCH CP gate of record — the P24 WBI CP-gate analog + the P25 content-consistency requirement): title carries 'Core Practical {n}' + content tokens {sorted(ctoks & ptoks)}")
                            routed_ids.add(vid); seen.add(vid); kept = True
                            per_course_new_points[WCH].add(code)
                            continue
                        skip(prov, vid, title, f"CP self-numbering conflict (the title's 'Core Practical {n}' conflicts with its own content tokens — the spine binds CP{n} at {code} whose title carries no agreeing content token; the second-run audit correction of record)")
                        seen.add(vid); kept = True
                        continue
                # (b) the spec-code gate
                sc = spec_code_gate(title, course)
                if sc:
                    code, agree = sc
                    route(WCH, vid, prov, [code], "medium",
                          f"spec-code register (the machine-checkable WCH spec-code gate of record): title carries the explicit point code {code} + topic-token agreement {sorted(agree)[:4]}")
                    routed_ids.add(vid); seen.add(vid); kept = True
                    per_course_new_points[WCH].add(code)
                    continue
            # (c) the topic-lecture gate — the P24-committed bar, verbatim
            pts, toks_by_code, bigrams_by_code, df = ((WCH_PTS, WCH_TOKS, WCH_BI, WCH_DF) if course == WCH
                                                      else (GEO_PTS, GEO_TOKS, GEO_BI, GEO_DF))
            bm = best_point_match(tt, tb, toks_by_code, bigrams_by_code, df, bound[course])
            if bm:
                code, conf, agree, kind = bm
                fg = frame_guard(course, code, title)
                if fg:
                    skip(prov, vid, title, fg)
                    seen.add(vid); kept = True
                    continue
                route(course, vid, prov, [code], conf,
                      f"topic-lecture gate ({kind} route of the P24-committed bar, unique best {code}): evidence {sorted(w for w in agree)}")
                routed_ids.add(vid); seen.add(vid); kept = True
                per_course_new_points[course].add(code)
                continue
        if not kept:
            rsn = None
            for course in POOL_COURSES[slug]:
                rsn = gate_skip_reason(title, course) or cie_face_reason(title, course) or guard_reason(slug, course, title)
                if rsn:
                    break
            skip(prov, vid, title, rsn or "no honest binding at the committed bar (the P25 topic-lecture gate: no unique-best token agreement at the committed shape)")
            seen.add(vid)

# ---------------------------------------------------------------- disposition
pool_counts = {}
for p in POOLS:
    rec = resolve.get(p["slug"])
    if rec and os.path.exists(os.path.join(WORK, f"{p['slug']}_up.tsv")):
        pool_counts[p["slug"]] = sum(1 for _ in open(os.path.join(WORK, f"{p['slug']}_up.tsv")))

n_uploads = sum(pool_counts.values())
n_skips = len(skips)
n_keeps = len({k for c in judgment.values() for k in (r["id"] for r in c)})
n_route = sum(len(v) for v in judgment.values())
assert n_uploads == n_skips + n_route, f"disposition mismatch: {n_uploads} != {n_skips} + {n_route}"
assert len(seen) == n_skips + n_route, f"seen-set mismatch: {len(seen)} != {n_skips} + {n_route}"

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
    "disposition": f"{n_uploads:,} P25 pool uploads (26 filed pools, 0 un-adjudicated admissions) = routed + skips, exactly-once",
}
json.dump(out, open(os.path.join(WORK, "judgment_summary.json"), "w"), indent=1)
json.dump(tier_b, open(os.path.join(WORK, "tier-b.json"), "w"), indent=1)
json.dump(judgment, open(os.path.join(WORK, "judgment.json"), "w"), indent=1)
json.dump(skips, open(os.path.join(WORK, "skips.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
print("\nskip classes:")
for k, v in skip_by_class.most_common():
    print(f"  {v:6,}  {k}")

# the structural 0-bind disclosure: the 4GE1 S9-style meta points never bound
g_codes = {p["code"] for p in GEO_PTS}
g_new = per_course_new_points[GEO]
meta_pts = [p["code"] for p in GEO_PTS if len(toks(p.get("title") or "")) <= 2]
print(f"\n4GE1 points with <=2 content tokens (the structural no-supply class of record): {len(meta_pts)}")
