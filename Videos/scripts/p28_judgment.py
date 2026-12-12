#!/usr/bin/env python3
"""P28 judgment: route the admitted residual-wave filing pools onto the
third-pass tier of record. Owner order this session: "Proceed" (2026-12-13,
the next lane after the P27 closeout) — igcse-geography-19 (4GE1, 158 left —
the THIRD pass: the fieldwork-skills bindable faces + the topic-point
remainder) and ial-chemistry-17 (WCH, 105 left — the entropy/carbonyl sibling
faces the df1 bar honestly skips + the 17.x-adjacent/analysis faces). The
filing tranche rides the P28 filing PR.

The P15..P27 gate ladder, scoped to the registers the pools honestly carry:

  Tier B  paper/session anchors  — NONE of record this wave (expected): the P22
                                  4MA1-H lesson stands; no P28 pool carries a
                                  unit-session primary register.

  Tier A  spec rows              — the STANDING gates of record (verbatim from
                                  the committed lanes):
    (1) the WCH CORE-PRACTICAL gate (P25), the WCH SPEC-CODE gate pass 2 (P25/P26),
    (2) the WCH DEMONSTRATION gate route table (P26),
    (3) the 4GE1 NAMED-CASE-STUDY gate (P26, with the impacts/management
        discriminator and the run-2/3 audit corrections),
    (4) the TOPIC-LECTURE gate (the P24-committed bar: route B the verbatim
        adjacent bigram with both tokens df<=2 and >=1 at df==1; route T >=3
        agreeing tokens with >=1 defining df==1 token; unique-best over ALL
        spine points incl. mapped with bind-only-if-unmapped; the GENERIC-META
        blocklist; the P25 subject-name STOP and modifier-polysemy classes),
    (5) the P26 REGISTER-GATES-BEFORE-BOARD-SKIPS ordering refinement (exam
        branding does not change what the lesson is),
    (6) the envelope tie-break (the duplicated S3/S6 skill families resolve on
        the topic-frame token; ambiguous skip AS CALLED otherwise),
    (7) the point-frame guards of record (WCH 2.4/12.9; 4GE1 S2.175/S8.226/S7.224),
    (8) the hub-union duplicate-coverage skip.

  PLUS the two P28 MAPS OF RECORD — exactly the artifact class the P27 closeout
  named as the third-pass unlock (the P27 transformation-route-table precedent):

    (A) the GEO FIELDWORK-SKILLS ROUTE TABLE of record (the skills register
        section map): fires when the standing gates found nothing AND the title
        carries a SKILL-CLASS head token (sampling/data collection, secondary
        data, graphical skills/flow lines/proportional symbols, grid references/
        map skills, photo-interpretation, sketching, spatial awareness, analysis
        of findings, statistical skills, conflict resolution/stakeholders,
        evaluation of findings, and the four investigation faces). Candidates =
        the skill's DUPLICATED FAMILY {S3.x, S6.x} minus bound faces (duplicate
        coverage skips). THE P28 SKILLS-CO-BIND RULE OF RECORD: a pure-skills
        face binds ALL UNBOUND faces of its duplicated family — the skill text
        is duplicated content in the spine (S3 paper-3 block vs S6 paper-6
        block), NOT evidential ambiguity; the P26 envelope tie-break continues
        to govern LADDER ties (a tie is a tie — the co-bind governs only the
        skills register). The bind needs >=2 agreeing tokens with the family
        faces incl. >=1 head token (the P27 qualifier law analog: the skill
        name IS the evidence because the point titles carry it verbatim —
        content-consistency machine-checked); unique-best inside the family
        (a face that agrees strictly better takes the bind alone). The
        investigation faces are single-face families (they carry the topic
        frame themselves).

    (B) the WCH SIBLING-FACE ROUTE TABLE of record (the named sibling families):
        fires when the standing gates found nothing AND the title carries a
        FAMILY-HEAD token. Two families of record (the P27 closeout's named
        unlock faces): the ENTROPY family (12.1/12.2/12.3/12.4/12.5/12.6/12.8/
        12.9/12.10/12.11/12.15/12.17/12.19 — heads entropy/feasibility/
        spontaneous) and the CARBONYL-ANALYSIS family (15.4/15.5/15.6/15.7/
        15.9/15.10/15.12/15.13/15.14/15.17/15.18/15.19/15.21 — heads carbonyl/
        aldehyde/ketone/carboxylic/acyl/ester/racemic/optical/NMR/chromato-
        graphy). The bind needs >=2 agreeing tokens incl. >=1 head token and
        >=1 qualifier token (a non-head agreement — the bare family head alone
        carries no face evidence); candidates = the family minus bound faces;
        STRICT unique-best inside the family; ties skip (the P26 ambiguity
        laws); the standing point-frame guards ride (the 12.9 feasibility
        frame is carried by the family head itself).

  Multi-board law                — the fiifi dual-side precedent + the P26
                                  refinement: the P28 register faces bind on
                                  the register's own machine-checkable map
                                  regardless of the board branding; the
                                  ladder never sees NT-branded faces (the
                                  board skips run before it).

Exactly-once disposition of all pool uploads, 0 collisions machine-checked.
Outputs work/p28/: tier-b.json, judgment.json, skips.json, judgment_summary.json
"""
import json, os, re, datetime
from collections import Counter

RES = "/home/z/my-project/repos/syllabai-resources"
HUB = "/home/z/my-project/repos/syllabai-v2-fresh/apps/hub"
WORK = "/home/z/my-project/work/p28"
UTC = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
os.makedirs(WORK, exist_ok=True)

POOLS = json.load(open(os.path.join(WORK, "p28_pools.json")))["pools"]

GEO = "igcse-geography-19"
WCH = "ial-chemistry-17"
TARGETS = [GEO, WCH]
for course in TARGETS:
    assert os.path.exists(f"{HUB}/spines/{course}.json"), f"missing {course}"

GEO_POOLS = [
    "the-geography-fieldwork-academy", "riddlesdown-geog", "jcgeogsupport",
    "pimlico-geography", "mrs-davies-geography", "mrs-geography",
    "geography-masterclass", "geography-journey", "faza-1-online-tutor",
    "peter-sims",
]
WCH_POOLS = [
    "chads-prep", "chemistnate", "emaan", "davies-a-level-chemistry", "genious",
    "novalearn-chemistry", "easy-mode-exams", "phil-brockington",
    "thecollegegateway", "bds-71", "proton-institute-of-chemistry",
    "science-visualized-nanorevealed", "greenchemuoft",
    "professor-dave-explains", "khan-academy-organic-chemistry", "najam-academy",
    "wayne-breslyn", "melissa-maribel", "tyler-dewitt",
]
POOL_COURSES = {}
for slug in GEO_POOLS:
    POOL_COURSES[slug] = [GEO]
for slug in WCH_POOLS:
    POOL_COURSES[slug] = [WCH]
POOL_COURSES["oba-school-uk"] = [GEO, WCH]
assert set(POOL_COURSES) == {p["slug"] for p in POOLS}, (
    set(POOL_COURSES) ^ {p["slug"] for p in POOLS})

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
GENERIC_META = {"example", "examples", "formula", "formulas", "course", "training",
                "introduction", "intro", "tutorial", "basics", "recap",
                "walkthrough", "guide", "explained", "practice",
                "range", "ways", "problems", "characteristics",
                "large", "scale", "small",
                "cold", "hot", "dilute", "concentrated", "aqueous"}

def _stem(w):
    if w.endswith("ies") and len(w) > 5:
        return w[:-3] + "y"
    if w.endswith("s") and not w.endswith("ss") and len(w) > 3:
        return w[:-1]
    return w

def toks(s):
    out = []
    for w in re.findall(r"[a-z0-9]+", (s or "").lower()):
        if w in STOP or len(w) <= 2 or w in GENERIC_META:
            continue
        out.append(_stem(w))
    return out

def seq_toks(s):
    out = []
    for w in re.findall(r"[a-z0-9]+", (s or "").lower()):
        if w in STOP or len(w) <= 2 or w in GENERIC_META:
            continue
        out.append(_stem(w))
    return out

def spine_points(course):
    s = json.load(open(f"{HUB}/spines/{course}.json"))
    return [n for n in s["curriculum"]["nodes"] if n["family"] == "SPEC_POINT"]

GEO_PTS, WCH_PTS = spine_points(GEO), spine_points(WCH)

def build_df(points):
    df = Counter()
    for p in points:
        for w in set(toks(p.get("title") or "")):
            df[w] += 1
    return df

GEO_DF, WCH_DF = build_df(GEO_PTS), build_df(WCH_PTS)
GEO_TOKS = {p["code"]: set(toks(p.get("title") or "")) for p in GEO_PTS}
WCH_TOKS = {p["code"]: set(toks(p.get("title") or "")) for p in WCH_PTS}

def bigrams_of(tk):
    return list(zip(tk, tk[1:]))

def build_bigrams(points):
    return {p["code"]: set(bigrams_of(seq_toks(p.get("title") or ""))) for p in points}

GEO_BI, WCH_BI = build_bigrams(GEO_PTS), build_bigrams(WCH_PTS)

TREE = f"{HUB}/content/video-map"
bound = {}
for course in TARGETS:
    d = json.load(open(f"{TREE}/{course}.json"))
    s = set()
    for m in d.get("mappings") or []:
        s |= set(m.get("specs") or [])
    bound[course] = s

# the hub shipped union (the duplicate-coverage skip of record)
hub_union = set()
for fp in os.listdir(TREE):
    if fp.endswith("registry.json") or not fp.endswith(".json"):
        continue
    d = json.load(open(os.path.join(TREE, fp)))
    hub_union |= {v["id"] for v in d.get("videos", [])}

# ---------------------------------------------------------------- registers
RE_PAPER = re.compile(
    r"past\s*paper|papers?\s*[0-9]|paper\s*[1-6]\b|\bQ\s?\d+\b|question\s*\d+|"
    r"(may|jun|oct|nov|jan|feb|mar)[a-z]*\s*[/ -]?\s*20\d\d|20\d\d\s*(may|jun|oct|nov|jan)|"
    r"(may|june|october|november|january)\s+20\d\d|\b(M/J|O/N|F/M|ON|MJ|FM)\s?20?\d\d\b|"
    r"specimen|mark\s*scheme|exam\s*solution|worked\s*(solutions?|examples?)|beat the nation|"
    r"classified\s*past|solving\s*papers?|paper\s*discussion|walkthrough|question of the week|"
    r"classified\s+questions?", re.I)
RE_NT = re.compile(
    r"\bAQA\b|\bOCR\b|\bIB\b|IBDP|MYP|CBSE|NCERT|\bICSE\b|\bAP\b\b|\bSAT\b|\bGED\b|"
    r"Maharashtra|class\s*(9|10|11|12)\b|11th\s*|12th\s*|1st\s*Year|Junior\s*Cert|"
    r"Leaving\s*Cert|\bWAEC\b|\bWASSCE\b|\bNECO\b|\bTOEFL\b|common\s*core|nys\s*regents|"
    r"grade\s*[1-8]\b|grade\s*1[012]\b|elementary|kindergarten|\bC[1-4]\b|\bFP[1-3]\b|\bP[1-5]\b|\bM[12]\b|\bS[12]\b|"
    r"\bHSC\b|\bNSC\b|\bATAR\b|\bUPSC\b|\bIAS\b|\bNLSC\b|for\s*kids|grade\s*12\b|BGCSE|FSc\b|FBISE", re.I)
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
    r"course preview|diagnostic questions|misconception|how to get an a\*|get an a\*|a\*\b", re.I)
RE_PROMO = re.compile(r"register now|subscribe|follow (me|us)|visit (our|my)|new (course|batch)|enrol|"
                      r"admissions? open|tuition|#\w+|is live!|batch registration|are (live|open)|"
                      r"workshop|webinar|meet-?up|olympiad|talent|practice questions|free meet", re.I)
RE_META = re.compile(r"grade boundar|threshold|timetable|teacher profile|birthday|thanks for (all|your)|"
                     r"celebrat|farewell|teacher'?s day|graduation|monthly assessment|overview\b|"
                     r"science week|mid ?term|obturation", re.I)
RE_MEGA = re.compile(r"all of|everything (about|you need)|whole of|entire|complete revision|"
                     r"all topics|mega|cram|in one video|in 1 video", re.I)

CHEM_CONTEXT = {"chem","chemical","chemistry","reaction","reactions","react","reacting","reagent","reagents",
                "acid","acids","alkali","alkaline","base","bases","salt","salts","ion","ions","ionic","covalent",
                "bond","bonding","mole","moles","molar","titration","titrations","enthalpy","entropy",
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
                "collision","maxwell","boltzmann","electron","electrons","orbital","orbitals","subshell",
                "ionisation","isotope","isotopes","nucleus","nuclear","proton","neutron","periodic",
                "periodicity","group","halogen","halogens","noble","transition","metal","metals","precipitate",
                "flame","anion","cation","anions","hydrogen","oxygen","carbon","nitrogen","sulfur","sulphur",
                "chlorine","bromine","iodine","fluorine","sodium","potassium","magnesium","calcium","lithium",
                "solution","solutions","concentration","dilution","standard","volumetric","burette","pipette",
                "practical","experiment","experimental","laboratory","crystallisation","organic","synthesis",
                "yield","atom","economy","avogadro","stoichiometry","empirical","molecular","formulae","gas",
                "volume","volumes","polar","polarity","dipole","intermolecular","van","der","waals",
                "displacement","displaces","displaced","halide","halides","sulfate","sulfates","sulphate",
                "sulphates","hydroxide","hydroxides","oxide","oxides","carbonate","carbonates","nitrate",
                "nitrates","limewater","lime","insoluble","soluble","precipitates","flask","syringe",
                "thiosulfate","tangent","gradient","indicator","phenolphthalein","solubility"}

GEO_CONTEXT = {"geograph","geography","river","rivers","coast","coastal","climate","urban","rural","urbanisation",
               "migration","globalisation","tourism","development","welfare","ecosystem","ecosystems","biome",
               "biomes","desertification","deforestation","rainforest","fieldwork","sampling","hydrograph",
               "hydrographs","drainage","basin","watershed","flood","floods","flooding","erosion","deposition",
               "landform","landforms","cyclone","cyclones","hurricane","earthquake","earthquakes","volcano",
               "tectonic","tectonics","plate","hazard","hazards","employment","energy","renewable",
               "megacity","megacities","settlement","settlements","population","malthus","boserup","tourist",
               "trade","wto","imf","stakeholder","choropleth","pyramid","transect","quadrat","hypothesis",
               "cross","section","sections","transects","sketch","sketching","pyramids","flow","grid",
               "reference","references","distance","gis","census","profile","profiles","contour","contours",
               "map","maps","chart","charts","graph","graphs","scatter","trend","sample","questionnaire",
               "storm","surge","tsunami","dam","slum","slums",
               "squatter","boscastle","holderness","katrina","haiyan","nyiragongo","helens","gorges",
               "kibera","dharavi","masdar","curitiba","freiburg","sahel","haiti","nepal","kobe","nargis"}

def guard_reason(slug, course, title):
    if course == WCH and not (set(toks(title)) & CHEM_CONTEXT):
        return "off-subject remainder (no chemistry-context token — the P25 chem-context guard of record, the P24 bio-context analog)"
    if course == GEO and not (set(toks(title)) & GEO_CONTEXT):
        return "off-subject remainder (no geography-context token — the P25 geo-context guard of record)"
    return None

def cie_face_reason(title, course):
    if RE_CIE_FACE.search(title) and not RE_EDEXCEL_TOK.search(title):
        return "off-scope CIE face (the spine-code precedence law of record — the 9701/0620/CIE registers bind the CIE spines, not the owner-scoped faces)"
    return None

def board_skip_reason(title, course):
    if RE_PAPER.search(title):
        return "paper-question register (session/past-paper/question-tokened — the P22 4MA1-H lesson of record: anchors do not bind points; no P28 pool carries a unit-session primary register)"
    if RE_NT.search(title) and not RE_EDEXCEL_TOK.search(title):
        return "NT-board/other-qualification register (AQA-only/OCR-only/IB/HSC/AP/UPSC/Grade-12-SA/US-elementary/BGCSE/FSc — no Edexcel/IGCSE-face token rides)"
    return None

def generic_skip_reason(title):
    if RE_PROMO.search(title):
        return "channel promo/meta content"
    if RE_META.search(title):
        return "meta announcement (admin/newsletter/celebration)"
    if RE_GUIDE.search(title):
        return "guidance/advice/exam-tips register"
    if RE_MEGA.search(title):
        return "mega-revision overclaim class (the P22 topic-overclaim gate — a whole-family title is not topic-complete evidence)"
    return None

def best_point_match(title_toks, title_bigrams, toks_by_code, bigrams_by_code, df, bound_set):
    """Return (code, conf, agree, kind, tied) for the strictly-best unique match, else None.
    The committed P24 ladder, verbatim. `tied` carries the tied candidates for the
    P26 envelope tie-break."""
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
            return (code, "medium", bscored[0][2], "bigram", [])
        tied = [c for _, c, _ in bscored if _ == bscored[0][0]]
        return (None, None, None, None, tied)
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
    scored.sort(key=lambda x: (x[0], x[1]), reverse=True)
    top_score, top_code, top_agree = scored[0]
    tied = [c for s, c, _ in scored if s == top_score]
    if len(tied) > 1:
        return (None, None, None, None, tied)
    if top_code in bound_set:
        return None
    all_le2 = all(df[w] <= 2 for w in top_agree)
    return (top_code, "medium" if all_le2 else "low", top_agree, "token", [])

# ---------------------------------------------------------------- P26 gates (standing)
def code_rx(code):
    esc = re.escape(code)
    return re.compile(r"(?<![\d.])" + esc + r"(?!\d)")

WCH_CODE_RX = {c: code_rx(c) for c in WCH_TOKS}
wch_pts_by_code = {p["code"]: (p.get("title") or "") for p in WCH_PTS}
geo_pts_by_code = {p["code"]: (p.get("title") or "") for p in GEO_PTS}

RE_CASESHAPE = re.compile(r"case\s*stud", re.I)
CASE_CANON = {"boscastle","cockermouth","holderness","kobe","haiti","nepal","sichuan",
              "nyiragongo","helens","katrina","haiyan","nargis","gorges","masdar",
              "curitiba","freiburg","kibera","dharavi","sahel","chambamontera",
              "snwtp","montserrat","kashmir","aila","eyjafjallajokull","tohoku","lombok","palu"}
CASE_ROUTES = {
    "4GE1-S1.162": {"domain": {"river","flood","flooding","drainage","hydrograph","levee","embankment","transfer","catchment"},
                    "forbid": r"landform|landforms|process|profile|agricultur|farm|food"},
    "4GE1-S2.172": {"domain": {"coast","coastal","sea","shore","shoreline","cliff","beach","spit"},
                    "forbid": r"landform|formation|formed|processes|erosional|depositional|spit|bar|beach"},
    "4GE1-S4.192": {"domain": {"energy","hydro","hydroelectric","geothermal","dam","power","solar","wind","fuel","micro"},
                    "forbid": r"coast|coastal"},
    "4GE1-S5.202": {"domain": {"rural","farm","farming","agriculture","agricultural","village","depopulation","diversification"}},
    "4GE1-S6.212": {"domain": {"urban","city","cities","slum","slums","squatter","settlement","housing"}},
}
HAZARD_DOMAIN = {"earthquake","volcano","volcanic","eruption","cyclone","hurricane","typhoon","tsunami","storm","hazard","tectonic"}
S3_181_NEED = {"impact","impacts","effect","effects","social","economic","political","environmental","primary","secondary","long","short"}
S3_182_NEED = {"management","response","responses","prepare","preparation","relief","planning","defence","defenses","rebuild","rebuilding","evacuation","evacuate","warning","aid","shelter","recovery"}

def case_gate(title):
    tt = set(toks(title))
    shaped = bool(RE_CASESHAPE.search(title)) or bool(tt & CASE_CANON)
    if not shaped:
        return None, None
    if tt & HAZARD_DOMAIN:
        if re.search(r"high\s*pressure|anticyclone|drought|formation", title, re.I):
            return None, None
        imp = tt & S3_181_NEED
        mgr = tt & S3_182_NEED
        if imp and mgr:
            return "AMBIGUOUS", "S3.181/S3.182"
        if mgr:
            return "4GE1-S3.182", "hazard-management case register"
        if imp:
            return "4GE1-S3.181", "hazard-impacts register"
        return "4GE1-S3.182", "hazard case-study envelope (no impacts/management discriminator token — the case-studies point of record)"
    for code, r in CASE_ROUTES.items():
        if tt & r["domain"]:
            if r.get("forbid") and re.search(r["forbid"], title, re.I):
                continue
            return code, "named-case domain agreement"
    return None, None

CP_BY_NUM = {}
for p in WCH_PTS:
    m = re.search(r"[Cc][Oo][Rr][Ee]\s*[Pp][Rr][Aa][Cc][Tt][Ii][Cc][Aa][Ll]\s*(\d+)", p.get("title") or "")
    if m:
        CP_BY_NUM[int(m.group(1))] = p["code"]

DEMO_ROUTES = [
    ("8.17", [r"flame", r"electron|transition|explain|why|reason"], r"flameless|ration",
     "flame-colour formation register (electron-transition face)"),
    ("8.18", [r"flame", r"test|colour|color|ion|wire|loop|compound"], r"electron|transition|explain|why|reason|flameless|ration",
     "flame-test procedure register (the 8.18-ii experimental-procedures face)"),
    ("8.18", [r"decompos", r"nitrate|carbonate", r"group|experiment|procedure|lime|test|collect"],
     r"stability|reason|why|explain",
     "thermal-decomposition procedure register (the 8.18-i experimental-procedures face)"),
    ("8.16", [r"stability|decompos", r"nitrate|carbonate", r"trend|reason|why|stability"],
     None, "thermal-stability trends register"),
    ("8.13", [r"group\s*[12]\b|group\s*[12]\s*(element|metal)", r"react", r"water|oxygen|chlorine|air"],
     r"oxide|hydroxide|carbonate|nitrate|solubility|thiosulfate|thiosulphate",
     "group 1/2 element-reaction demo register"),
    ("8.13", [r"calcium|magnesium|barium|strontium|lithium|sodium|potassium|rubidium|caesium",
              r"water|oxygen|chlorine|air"],
     r"oxide|hydroxide|carbonate|nitrate|solubility|displacement|flame|thiosulfate|thiosulphate|sulfate|sulphate|iodide|bromide",
     "group 1/2 element-reaction demo register (element-named face)"),
    ("8.14", [r"oxide|hydroxide", r"metal|group", r"water|acid"],
     r"solubility|flame|decompos|dioxide|carbonate", "group 1/2 oxide/hydroxide-reaction demo register (the run-4 audit correction: the 'carbon dioxide' substring matches the unanchored oxide regex — the acid+carbonate faces are the mapped 1.12-ii register, not 8.14)"),
    ("8.15", [r"solubility|soluble", r"hydroxide|sulfate|sulphate"],
     r"flame|decompos|lattice|hydration|enthalpy", "group-2 solubility-trend register"),
    ("8.25", [r"displacement|displaces", r"halogen|halide|chlorine|bromine|iodine"],
     r"oxidation", "halogen-displacement reactivity-trend demo register"),
    ("8.25", [r"chlorine|bromine", r"iodide|bromide|potassium"],
     r"oxidation|disproportionation|\bmetal\b", "halogen-displacement reactivity-trend demo register (reagent-pair face)"),
    ("8.26", [r"disproportionation", r"chlorine|water|alkali|bleach|sodium"],
     r"how to|find the oxidation|calculat|number for",
     "chlorine disproportionation register (the run-2 audit correction: the oxidation-NUMBER-CALCULATION class dies — the 'How to find the Oxidation Number for X' faces are the 8.2 register, not the halogen-reactions register)"),
    ("8.26", [r"oxidation", r"halogen|chlorine|bromine|iodine|fluorine", r"metal|group|potassium|sodium|magnesium|calcium|lithium|disproportionation|water|bleach"],
     r"how to|find the oxidation|calculat|number for|displacement|summary|electron transfer|reduction and oxidation",
     "halogen oxidation-number register (the run-2 audit correction: the calculation class dies; the run-3 audit correction: the route needs the halogen+metal oxidation pair — the generic displacement-redox faces are the 8.5 register and the displacement faces the 8.25 register)"),
    ("8.27", [r"sulfuric|sulphuric", r"halide|group\s*1"],
     None, "group-1 halide + sulfuric-acid register"),
    ("8.27", [r"silver", r"nitrate", r"chloride|bromide|iodide|halide|precipitate"],
     None, "halide-anion precipitation-test register"),
    ("8.20", [r"titration|titrate", r"concentration|calculation|standard|solution|indicator|methyl|phenolphthalein"],
     r"uncertainty", "acid-base titration concentration register"),
    ("8.22", [r"volumetric|burette|pipette|titration", r"technique|uncertainty|uncertainties|error|flask|measure|measurement|use"],
     r"concentration|calculation", "volumetric technique/uncertainty register"),
    ("9.3", [r"rate", r"tangent|gradient"], None, "rate-calculation tangent/gradient register"),
]

def demo_gate(title):
    tt = set(toks(title))
    tl = title.lower()
    hits = []
    for code, needs, forbid, label in DEMO_ROUTES:
        if not all(re.search(n, tl, re.I) for n in needs):
            continue
        if forbid and re.search(forbid, tl, re.I):
            continue
        hits.append((code, label))
    codes = {c for c, _ in hits}
    if len(codes) > 1:
        return None, f"demo-route ambiguity ({', '.join(sorted(codes))})"
    if not hits:
        return None, None
    code, label = hits[0]
    if code in bound[WCH]:
        return None, None
    return code, label

ENVELOPE_S3 = {f"4GE1-S3.0{n}" for n in (45,46,47,48,49,50,51,52,53,54,55,56)}
ENVELOPE_S6 = {f"4GE1-S6.0{n}" for n in (70,71,72,73,74,75,76,77,78,79,80,81,82,83)}
FRAME_RIVER = {"river","rivers","drainage","fluvial","hydrograph","flood","flooding","coast","coastal","hazard","earthquake","volcano"}
FRAME_S6 = {"urban","city","cities","energy","rural","farm","farming"}

def envelope_tiebreak(tied, title):
    if not tied:
        return None
    if all(c in ENVELOPE_S3 or c in ENVELOPE_S6 for c in tied):
        tt = set(toks(title))
        s3_cands = [c for c in tied if c in ENVELOPE_S3]
        s6_cands = [c for c in tied if c in ENVELOPE_S6]
        if tt & FRAME_S6 and s6_cands and not (tt & FRAME_RIVER and s3_cands):
            return s6_cands[0]
        if tt & FRAME_RIVER and s3_cands and not (tt & FRAME_S6 and s6_cands):
            return s3_cands[0]
    return None

# ---------------------------------------------------------------- the P28 skills route table of record
SKILL_FAMILIES = [
    (r"grid\s*reference|six\s*figure|four\s*figure|map\s*skills",
     {"4GE1-S3.048", "4GE1-S6.073"}, {"grid", "reference", "map", "skill"},
     "map-skills register (grid references / scale / symbols)"),
    (r"sampl|questionnaire|primary\s*data|data\s*collection",
     {"4GE1-S3.045", "4GE1-S6.070"}, {"sample", "sampling", "primary", "collection", "questionnaire", "data"},
     "primary-data-collection register (quantitative/qualitative techniques)"),
    (r"secondary\s*data",
     {"4GE1-S3.046", "4GE1-S6.071"}, {"secondary"},
     "secondary-data register (two+ secondary sources)"),
    (r"flow\s*line|proportional\s*symbol|choropleth|data\s*presentation",
     {"4GE1-S3.047", "4GE1-S6.072"}, {"flow", "line", "proportional", "symbol", "presentation"},
     "graphical-skills register (graphs/flow lines/proportional symbols/annotating)"),
    (r"aerial|photo\s*interpret|photograph|satellite|vertical|oblique",
     {"4GE1-S3.049", "4GE1-S6.074"}, {"photo", "photograph", "aerial", "satellite", "interpretation", "vertical", "oblique"},
     "photo-interpretation register (vertical/oblique aerial photos & satellite images)"),
    (r"field\s*sketch|sketch\s*map",
     {"4GE1-S3.050", "4GE1-S6.075"}, {"sketch", "sketching"},
     "sketching-skills register (sketch maps & field sketches — the run-5 audit correction: the bare-sketching head dies, the maths cubic-graph-sketching class is not the field-skills register)"),
    (r"spatial\s*aware|relative\s*location",
     {"4GE1-S3.051", "4GE1-S6.076"}, {"spatial", "location"},
     "spatial-awareness register (relative locations & relationships)"),
    (r"best\s*fit|descriptive\s*statistic|lines?\s*of\s*best|mean\b|median|mode\b",
     {"4GE1-S3.053", "4GE1-S6.078"}, {"mean", "median", "mode", "statistic", "fit"},
     "statistical-skills register (descriptive statistics / lines of best fit)"),
    (r"stakeholder|conflict\s*resolution|views\s*of\s*interested",
     {"4GE1-S3.054", "4GE1-S6.079"}, {"stakeholder", "conflict"},
     "conflict-resolution register (stakeholders' views)"),
    (r"evaluat\w*\s*(of|the)?\s*(findings|data|information)|appraisal",
     {"4GE1-S3.055", "4GE1-S6.080"}, {"evaluation", "appraisal", "accurate", "suitable"},
     "evaluation-of-findings register (accuracy/suitability appraisal)"),
    (r"analys\w*\s*of\s*findings|interpreting\s*(quantitative|qualitative|data|information)",
     {"4GE1-S3.052", "4GE1-S6.077"}, {"analysis", "interpreting"},
     "analysis-of-findings register (reviewing & interpreting)"),
    # the single-face investigation families (they carry the topic frame)
    (r"(investigat|fieldwork|enquiry)[^.]{0,40}\b(river|channel)\b|\b(river|channel)\b[^.]{0,40}(investigat|fieldwork|enquiry)",
     {"4GE1-S3.056"}, {"river", "investigation", "fieldwork", "evidence"},
     "river-investigation register (S3 paper-3 investigation face)"),
    (r"(investigat|fieldwork|enquiry)[^.]{0,40}\benergy\b|\benergy\b[^.]{0,40}(investigat|fieldwork|enquiry)",
     {"4GE1-S6.081"}, {"energy", "investigation", "fieldwork", "evidence"},
     "energy-investigation register (S6 paper-6 investigation face)"),
    (r"(investigat|fieldwork|enquiry)[^.]{0,40}\brural\b|\brural\b[^.]{0,40}(investigat|fieldwork|enquiry)",
     {"4GE1-S6.082"}, {"rural", "investigation", "fieldwork", "evidence"},
     "rural-investigation register (S6 paper-6 investigation face)"),
    (r"(investigat|fieldwork|enquiry)[^.]{0,40}\b(urban|inner)\b|\b(urban|inner)\b[^.]{0,40}(investigat|fieldwork|enquiry)",
     {"4GE1-S6.083"}, {"urban", "investigation", "fieldwork", "evidence"},
     "urban-investigation register (S6 paper-6 investigation face)"),
]

def skills_route(title):
    """The P28 FIELDWORK-SKILLS ROUTE TABLE of record. Returns (specs, label) or
    (None, None). The P28 SKILLS-CO-BIND RULE: a pure-skills face binds ALL
    UNBOUND faces of its duplicated family — the skill text is duplicated spine
    content (S3 paper-3 vs S6 paper-6), not evidential ambiguity; the P26
    envelope tie-break continues to govern LADDER ties. The bind needs the head
    hit + >=2 agreeing tokens with the family faces incl. >=1 head token
    (content-consistency machine-checked via the point-title agreement).
    RUN-5 AUDIT CORRECTIONS: (1) the statistical family needs a GEOGRAPHY-FRAME
    token (the 'Further Statistics 1.29 Data Mean' maths-course class dies —
    its honest spine is the maths course, not the 4GE1 fieldwork-skills face);
    (2) the bare-sketching head dies (the maths-sketching class)."""
    tt = set(toks(title))
    tl = title.lower()
    best = None
    for head_rx, fam, head_toks, label in SKILL_FAMILIES:
        if not re.search(head_rx, title, re.I):
            continue
        if "statistical" in label and not re.search(r"geograph|fieldwork|scatter|survey", tl):
            continue  # the maths-course statistics class dies (the run-5 correction)
        cands = sorted(c for c in fam if c not in bound[GEO])
        if not cands:
            continue
        scored = []
        for code in cands:
            agree = tt & GEO_TOKS[code]
            head_agree = {w for w in agree if _stem(w) in head_toks or w in head_toks}
            if len(agree) >= 2 and head_agree:
                scored.append((len(agree), code, agree))
        if not scored:
            continue
        scored.sort(reverse=True)
        # strict unique-best: a face that agrees strictly better takes the bind
        # alone; otherwise the co-bind (all faces at the top score)
        top = scored[0][0]
        winners = [c for n, c, _ in scored if n == top]
        if len(scored) > 1 and top > scored[1][0]:
            winners = [scored[0][1]]
        if best is None or len(winners) > len(best[0]):
            best = (winners, label, scored[0][2])
    if not best:
        return None, None
    winners, label, agree = best
    return winners, (label, agree)

# ---------------------------------------------------------------- the P28 sibling route table of record
ENTROPY_FAMILY = ["12.1", "12.2", "12.3", "12.4", "12.5", "12.6", "12.8", "12.9",
                  "12.10", "12.11", "12.15", "12.17", "12.19"]
ENTROPY_HEAD_RX = r"entropy|feasib|spontane"
ENTROPY_HEAD_TOKS = {"entropy", "feasible", "feasibility", "spontaneous", "spontaneity"}
CARBONYL_FAMILY = ["15.4", "15.5", "15.6", "15.7", "15.9", "15.10", "15.12", "15.13",
                   "15.14", "15.17", "15.18", "15.19", "15.21"]
CARBONYL_HEAD_RX = r"carbonyl|aldehyde|ketone|carboxylic|acyl|esters?\b|racemic|optical|nmr|chromatograph|13c"
CARBONYL_HEAD_TOKS = {"carbonyl", "aldehyde", "ketone", "carboxylic", "acyl", "ester",
                      "racemic", "optical", "nmr", "chromatography", "13c", "activity", "mixture"}

def sibling_route(title):
    """The P28 WCH SIBLING-FACE ROUTE TABLE of record — the RUN-2 SHARPENED LAW
    (the run-1 audit corrections of record): the df1-FREE ALL-POINTS BEST-MATCH —
    >=2 agreeing tokens, df-weighted score, STRICT unique-best over ALL spine
    points (MAPPED INCLUDED — the P24 all-points law: a title whose honest best
    is a mapped point skips as duplicate coverage); the bind fires ONLY when the
    winner is UNMAPPED and inside one of the two NAMED families AND the title
    carries the family head token. Ties skip. (The run-1 head+qualifier shape
    flooded the family-generic vocabulary — the carbonyl head matched every
    carboxylic/carbonyl face to the best-scoring sibling; the all-points law
    restores the honest-best discipline while keeping the family unlock.)
    Returns (code, conf, agree, label, why) or None."""
    tt = set(toks(title))
    tl = title.lower()
    fam = None
    head_rx = None
    label = None
    if re.search(ENTROPY_HEAD_RX, tl):
        fam, head_rx, label = ENTROPY_FAMILY, ENTROPY_HEAD_RX, "entropy sibling family"
    elif re.search(CARBONYL_HEAD_RX, tl):
        fam, head_rx, label = CARBONYL_FAMILY, CARBONYL_HEAD_RX, "carbonyl/analysis sibling family"
    if not fam:
        return None
    # the df1-free all-points best-match (mapped included)
    scored = []
    for code, ptoks in WCH_TOKS.items():
        agree = tt & ptoks
        if len(agree) < 2:
            continue
        sc = sum(1 for w in agree if WCH_DF[w] <= 2) * 10 + sum(1 for w in agree if WCH_DF[w] > 2)
        scored.append((sc, code, agree))
    if not scored:
        return None
    scored.sort(key=lambda x: (x[0], x[1]), reverse=True)
    top_sc, top_code, top_agree = scored[0]
    tied = [c for s, c, _ in scored if s == top_sc]
    if len(tied) > 1:
        return None  # tie — the P26 ambiguity laws
    if top_code in bound[WCH]:
        return None  # duplicate coverage (the honest best is a mapped sibling)
    if top_code not in fam:
        return None  # the honest best is outside the named families — the remainder
    all_le2 = all(WCH_DF[w] <= 2 for w in top_agree)
    return (top_code, "medium" if all_le2 else "low", top_agree, label, "df1-free all-points best")

# ---------------------------------------------------------------- pool routing
pool_by_slug = {p["slug"]: p for p in POOLS}
resolve = {r["slug"]: r for r in json.load(open(os.path.join(WORK, "resolve.json"))) if r["status"] == "resolved"}

routed_ids = set()
seen = set()
per_course_new_points = {c: set() for c in TARGETS}
tier_b, skips = [], []
judgment = {c: [] for c in TARGETS}

def skip(prov, vid, title, reason):
    skips.append({"video": vid, "title": title[:160], "provider": prov, "reason": reason})

def route(course, vid, prov, specs_list, confidence, reason):
    judgment[course].append({"id": vid, "provider": prov, "action": "keep",
                             "specs": specs_list, "confidence": confidence, "reason": reason})

# the point-frame guards of record (verbatim from P26) + the P28 run-2 audit
# corrections (each is a disclosed wrong-class fix — the run-1 audit trail):
#   8.26  the halogen-reactions frame (the oxidation-NUMBER-calculation class dies)
#   2.7   the mass-spectra frame (the molecule-mass class dies)
#   10.8  the halogenoalkane + aqueous-alkali/elimination/silver-nitrate frame
#         (the KOH-pH/molarity class and the ammonia/KCN classes die — the
#         ammonia faces are the 19.4 register, KCN the 10.9 register, both mapped)
#   5.4   the alkene-ADDITION frame (the nitrile-reduction and alkene-oxidation
#         classes die — 19.4-ii and the off-spine diol register)
#   1.4   the relative-mass frame (the ppm/concentration class dies)
#   12.x  the entropy-content frames (the gas-laws class dies on 12.3)
#   8.16  the nitrate/carbonate frame (the periodic-properties MCQ class dies)
#   19.10 the polyamide/poly(ethenol) frame (the Li-salts solubility class dies)
#   18.1  the benzene-evidence frame (the sulfonation and Born-Haber classes die)
#   15.14/15.21/15.18/15.19/9.3 the register-head frames (safety)
ENTROPY_FRAME_TOKS = {"entropy", "feasibility", "feasible", "spontane", "spontaneous", "spontaneity"}
WCH_FRAME = {"2.4": {"atom", "atomic", "mass", "number", "ion", "element", "proton", "neutron", "electron"},
             "12.9": ENTROPY_FRAME_TOKS,
             "8.26": {"disproportionation", "water", "treatment", "metal", "bleach", "group"},
             "2.7": {"spectra", "spectrum", "peak", "abundance", "isotopic", "chlorine"},
             "10.8": {"halogenoalkane", "haloalkane"},
             "5.4": {"addition"},
             "1.4": {"relative", "atomic", "molecular", "formula"},
             "8.16": {"nitrate", "carbonate"},
             "8.28": {"astatine", "prediction", "trend"},
             "8.14": {"oxide", "hydroxide"},
             "10.17": {"alcohol", "combustion", "halogenat", "bromoalkane", "chloroalkane", "iodoalkane", "pcl5", "pcl", "phosphorus", "iodine"},
             "19.10": {"polyamide", "polyethenol", "poly", "laundry", "detergent", "hydrogen", "polymer"},
             "18.1": {"benzene", "aromatic"},
             "15.14": {"acyl", "chloride"},
             "15.21": {"chromatograph"},
             "15.18": {"nmr", "13c"},
             "15.19": {"nmr", "13c"},
             "9.3": {"rate"},
             "8.1": {"oxidation"}}
# the 12.x entropy-content frames (face-scoped: 12.1..12.11 need the entropy/
# feasibility/spontaneity token; 12.15 the polarisation token; 12.17/12.19 the
# solution/solubility token — the gas-laws and entropy-of-mixing classes die)
WCH_FRAME_12 = {"12.1": ENTROPY_FRAME_TOKS, "12.2": ENTROPY_FRAME_TOKS, "12.3": ENTROPY_FRAME_TOKS,
                "12.4": ENTROPY_FRAME_TOKS, "12.5": ENTROPY_FRAME_TOKS, "12.6": ENTROPY_FRAME_TOKS,
                "12.8": ENTROPY_FRAME_TOKS, "12.10": ENTROPY_FRAME_TOKS, "12.11": ENTROPY_FRAME_TOKS,
                "12.15": {"polarisation", "polarization", "covalency", "fajan", "anion", "cation"},
                "12.17": {"solution", "hydration", "lattice", "cycle", "enthalpy", "energy"},
                "12.19": {"solution", "solubility", "hydration", "lattice", "enthalpy", "entropy"}}
WCH_FRAME.update(WCH_FRAME_12)
GEO_FRAME = {"4GE1-S2.175": {"river"},
             "4GE1-S8.226": {"wto", "imf", "institution", "organisations", "organizations"},
             "4GE1-S7.224": {"response", "responses", "respond", "individual", "individuals", "organisation", "organization", "government", "governments", "tackle"},
             # the run-6 audit corrections of record (the maths/physics-flood class):
             # the S9 skills faces need their subject frame — the maths histogram /
             # direct-proportion and the physics energy-dissipation faces die (their
             # honest spines are 4MA1-H / GCSE physics, both mapped)
             "4GE1-S9.116": {"geograph", "fieldwork", "data", "present"},
             "4GE1-S9.121": {"geograph", "fieldwork", "magnitude", "frequency", "logarithmic", "flood"},
             "4GE1-S4.195": {"sustain", "renewable", "manage", "education"}}
# the run-2 named-class dies of record (machine-checkable):
# the ZWITTERION class — the honest register is 19.11 (the P25-bound zwitterion
# register); the df1-free law cannot see it (19.11's title carries no zwitterion
# token), so the class dies by name:
RE_ZWITTERION = re.compile(r"zwitterion|dipolar\s*ion|inner\s*salt", re.I)
# the US-orgo Grignard class (no Grignard register in the WCH spine):
RE_GRIGNARD = re.compile(r"grignard", re.I)
# the molecule-mass class (the 1.x moles register — mapped): the 'mass of one
# molecule' faces die before the 2.7 frame can misfire
RE_MOLECULE_MASS = re.compile(r"mass of (one|a) molecule", re.I)
# the 1H/proton-NMR class (the 15.20 register — mapped): the '1H NMR' faces die
RE_1H_NMR = re.compile(r"1\s*H\s*nmr|proton\s*nmr", re.I)
# the esterification-hydrolysis duplicate-coverage pair: ester HYDROLYSIS faces
# are the 15.15 register (mapped) — the df1-free law usually sends them there
# anyway; the named die keeps it deterministic
RE_ESTER_HYDROLYSIS = re.compile(r"hydrolysis|hydrolyse|hydrolyz", re.I)
RE_CARBOXYLIC_ONLY = re.compile(r"carboxylic", re.I)
RE_ESTER_TOKEN = re.compile(r"\bester\b", re.I)
# the KCN/nitrile-formation class (the 10.9 mechanism register — mapped)
RE_KCN = re.compile(r"cyanide|nitrile\b|\bKCN\b|hydroxynitrile", re.I)
# the ammonia/amines class (the 19.4 register — mapped)
RE_AMMONIA_AMINE = re.compile(r"ammonia|amines?\b", re.I)
# the diol-oxidation class (off-spine)
RE_DIOL = re.compile(r"\bdiol\b|oxidation of an alkene", re.I)
# the nitrile-REDUCTION class (19.4-ii — mapped)
RE_NITRILE_REDUCTION = re.compile(r"nitrile[^.]{0,30}(reduc|hydrogen)|reduc[^.]{0,30}nitrile", re.I)
# the run-3 named-class dies of record (the second audit pass):
RE_ANHYDRIDE = re.compile(r"anhydride", re.I)                     # off-spine (no acid-anhydride register in WCH)
RE_PCL5_GEOMETRY = re.compile(r"molecular geometry|bond angles?|lewis structure|vsepr", re.I)  # the mapped 3.x bonding-shape register
RE_ENTROPY_MIXING = re.compile(r"entropy of mixing|s[_\s]*mix|delta\s*s\s*mix", re.I)         # off-spine (no entropy-of-mixing register)
RE_GENERIC_NMR_DRAW = re.compile(r"draw the nmr|given the nmr|interpret (the|this) nmr|from (an|the) nmr", re.I) # ambiguous 13C/proton (15.20 mapped) — the explicit-13C faces survive
RE_13C_TOKEN = re.compile(r"13\s*c|c-?13|carbon-?13", re.I)
# the acid+carbonate class (the mapped 1.12-ii typical-acid-reactions register —
# the 8.14 face is oxides/hydroxides only): the 'carboxylic acids react with
# metal carbonates' faces die by name
RE_CARBONATE_ACID = re.compile(r"carbonates?", re.I)
RE_ACID_TOKEN = re.compile(r"carboxylic|\bacid\b", re.I)
# the alcohol-oxidation class (the 15.11 register — mapped: 'carboxylic acids
# can be prepared by the oxidation of alcohols')
RE_ALCOHOL_OXIDATION = re.compile(r"alcohols? to carboxylic|oxidation of alcohols?|alcohols? convert", re.I)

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
            skip(prov, vid, title, "intra-P28 duplicate upload (first pool of record keeps the disposition)")
            continue
        if vid in hub_union:
            skip(prov, vid, title, "already-shipped duplicate coverage (machine-checked against the hub union)")
            seen.add(vid)
            continue
        gsr = generic_skip_reason(title)
        if gsr:
            skip(prov, vid, title, gsr)
            seen.add(vid)
            continue
        kept = False
        for course in POOL_COURSES[slug]:
            if kept:
                break
            # ---- the register gates (BEFORE the board skips — the P26 ordering
            # refinement: exam branding does not change what the lesson is)
            if course == WCH:
                # (a) the CP gate (standing)
                m = re.search(r"core\s*practical\s*(\d+)", title, re.I)
                if m:
                    n = int(m.group(1))
                    code = CP_BY_NUM.get(n)
                    if code and code not in bound[WCH]:
                        ptoks = set(toks(wch_pts_by_code[code])) - {"core", "practical"}
                        ctoks = set(toks(title)) - {"core", "practical"}
                        if ctoks & ptoks:
                            route(WCH, vid, prov, [code], "medium",
                                  f"CORE PRACTICAL {n} numbering match with content consistency (the machine-checkable WCH CP gate of record): title carries 'Core Practical {n}' + content tokens {sorted(ctoks & ptoks)}")
                            routed_ids.add(vid); seen.add(vid); kept = True
                            per_course_new_points[WCH].add(code)
                            continue
                        skip(prov, vid, title, f"CP self-numbering conflict (the title's 'Core Practical {n}' conflicts with its own content tokens — the second-run audit correction of record)")
                        seen.add(vid); kept = True
                        continue
                # (b) the spec-code gate pass 2 (standing)
                mm = re.search(r"(?:IAL|Edexcel|Edxcel|Pearson)[^.]{0,44}?[Cc]hemistry\s+(\d+\.\d+)", title)
                if mm:
                    code = mm.group(1)
                    if code in WCH_TOKS and code not in bound[WCH]:
                        agree = set(toks(title)) & WCH_TOKS[code]
                        if agree:
                            route(WCH, vid, prov, [code], "medium",
                                  f"spec-code register pass 2 (the machine-checkable WCH spec-code gate of record): title carries the explicit point code {code} + topic-token agreement {sorted(agree)[:4]}")
                            routed_ids.add(vid); seen.add(vid); kept = True
                            per_course_new_points[WCH].add(code)
                            continue
                # (c) the demonstration gate (standing)
                dg, dlabel = demo_gate(title)
                if dg is None and dlabel and dlabel.startswith("demo-route ambiguity"):
                    skip(prov, vid, title, f"{dlabel} (the demonstration-gate unique-best law — ambiguous skip AS CALLED)")
                    seen.add(vid); kept = True
                    continue
                if dg:
                    route(WCH, vid, prov, [dg], "medium",
                          f"demonstration register ({dlabel} — the P26 demo-gate route table of record): the required-token map carries the content consistency")
                    routed_ids.add(vid); seen.add(vid); kept = True
                    per_course_new_points[WCH].add(dg)
                    continue
                # (c2) the run-2 named-class dies of record (the audit trail — each
                # is a machine-checkable duplicate-coverage/off-spine die whose
                # honest register is a MAPPED point or absent from the spine):
                if RE_ZWITTERION.search(title):
                    skip(prov, vid, title, "the zwitterion class (the honest register is 19.11 — the P25-bound zwitterion register — duplicate coverage; the run-2 audit correction of record)")
                    seen.add(vid); kept = True; continue
                if RE_GRIGNARD.search(title):
                    skip(prov, vid, title, "the Grignard class (no Grignard register in the WCH spine — off-spine; the run-2 audit correction of record)")
                    seen.add(vid); kept = True; continue
                if RE_MOLECULE_MASS.search(title):
                    skip(prov, vid, title, "the molecule-mass class (the honest register is the mapped 1.x moles register — duplicate coverage; the run-2 audit correction of record)")
                    seen.add(vid); kept = True; continue
                if RE_1H_NMR.search(title):
                    skip(prov, vid, title, "the 1H/proton-NMR class (the honest register is 15.20 — the mapped proton-NMR face — duplicate coverage; the run-2 audit correction of record)")
                    seen.add(vid); kept = True; continue
                if RE_NITRILE_REDUCTION.search(title):
                    skip(prov, vid, title, "the nitrile-REDUCTION class (the honest register is 19.4-ii — the mapped nitrile-reduction face — duplicate coverage; the run-2 audit correction of record)")
                    seen.add(vid); kept = True; continue
                if RE_DIOL.search(title):
                    skip(prov, vid, title, "the alkene-oxidation/diol class (off-spine — no diol register in the WCH spine; the run-2 audit correction of record)")
                    seen.add(vid); kept = True; continue
                if RE_KCN.search(title) and (re.search(r"carbonyl|aldehyde|ketone", title, re.I) or re.search(r"halogenoalkane|haloalkane", title, re.I)):
                    skip(prov, vid, title, "the KCN/nitrile-formation class (the honest register is 15.8-iii or 10.9 — both mapped — duplicate coverage; the run-2 audit correction of record)")
                    seen.add(vid); kept = True; continue
                if RE_AMMONIA_AMINE.search(title) and re.search(r"halogenoalkane|haloalkane", title, re.I) and not re.search(r"acyl|chloride", title, re.I):
                    skip(prov, vid, title, "the halogenoalkane-ammonia class (the honest register is 19.4-i — the mapped amine-preparation face — duplicate coverage; the run-2 audit correction of record)")
                    seen.add(vid); kept = True; continue
                if RE_ESTER_HYDROLYSIS.search(title) and RE_ESTER_TOKEN.search(title) and not RE_CARBOXYLIC_ONLY.search(title):
                    skip(prov, vid, title, "the ester-hydrolysis class (the honest register is 15.15 — the mapped hydrolysis face — duplicate coverage; the run-2 audit correction of record)")
                    seen.add(vid); kept = True; continue
                if RE_ANHYDRIDE.search(title):
                    skip(prov, vid, title, "the acid-anhydride class (off-spine — no anhydride register in the WCH spine; the run-3 audit correction of record)")
                    seen.add(vid); kept = True; continue
                if RE_PCL5_GEOMETRY.search(title):
                    skip(prov, vid, title, "the molecular-geometry class (the honest register is the mapped 3.x bonding-shape register — duplicate coverage; the run-3 audit correction of record)")
                    seen.add(vid); kept = True; continue
                if RE_ENTROPY_MIXING.search(title):
                    skip(prov, vid, title, "the entropy-of-mixing class (off-spine — no entropy-of-mixing register in the WCH spine; the run-3 audit correction of record)")
                    seen.add(vid); kept = True; continue
                if RE_GENERIC_NMR_DRAW.search(title) and not RE_13C_TOKEN.search(title):
                    skip(prov, vid, title, "the generic-NMR-drawing class (ambiguous between the mapped 15.20 proton register and 15.19 13C — ambiguous skip AS CALLED; the run-3 audit correction of record)")
                    seen.add(vid); kept = True; continue
                if RE_CARBONATE_ACID.search(title) and RE_ACID_TOKEN.search(title):
                    skip(prov, vid, title, "the acid+carbonate class (the honest register is the mapped 1.12-ii typical-acid-reactions face — the 8.14 face is oxides/hydroxides only — duplicate coverage; the run-4 audit correction of record)")
                    seen.add(vid); kept = True; continue
                if RE_ALCOHOL_OXIDATION.search(title):
                    skip(prov, vid, title, "the alcohol-oxidation class (the honest register is 15.11 — the mapped oxidation-of-alcohols face — duplicate coverage; the run-4 audit correction of record)")
                    seen.add(vid); kept = True; continue
            if course == GEO:
                # (d) the named-case-study gate (standing)
                cg, clabel = case_gate(title)
                if cg == "AMBIGUOUS":
                    skip(prov, vid, title, f"case-gate ambiguity ({clabel}: the title carries both the impacts and the management discriminator tokens — ambiguous skip AS CALLED)")
                    seen.add(vid); kept = True
                    continue
                if cg and cg not in bound[GEO]:
                    route(GEO, vid, prov, [cg], "medium",
                          f"named-case-study register ({clabel} — the P26 case-gate route table of record): the case shape + the point's domain class carry the content consistency")
                    routed_ids.add(vid); seen.add(vid); kept = True
                    per_course_new_points[GEO].add(cg)
                    continue
                elif cg and cg in bound[GEO]:
                    skip(prov, vid, title, f"case-register face already covered ({cg} bound of record — duplicate coverage)")
                    seen.add(vid); kept = True
                    continue
            # ---- the board skips (paper/NT/CIE) + the guards
            bsr = board_skip_reason(title, course) or cie_face_reason(title, course) or guard_reason(slug, course, title)
            if bsr:
                continue
            tt = set(toks(title))
            tb = set(bigrams_of(seq_toks(title)))
            # (e) the topic-lecture gate — the P24-committed bar, verbatim
            pts, toks_by_code, bigrams_by_code, df = ((WCH_PTS, WCH_TOKS, WCH_BI, WCH_DF) if course == WCH
                                                      else (GEO_PTS, GEO_TOKS, GEO_BI, GEO_DF))
            bm = best_point_match(tt, tb, toks_by_code, bigrams_by_code, df, bound[course])
            if bm:
                code, conf, agree, kind, tied = bm
                if code is None and tied:
                    tb_code = envelope_tiebreak(tied, title) if course == GEO else None
                    if tb_code and tb_code not in bound[course]:
                        route(course, vid, prov, [tb_code], "medium",
                              f"topic-lecture gate (the envelope tie-break of record: the duplicated S3/S6 skill families resolved on the topic-frame token — unique best {tb_code}): evidence {sorted(set(toks(title)) & set(toks(geo_pts_by_code.get(tb_code,''))))[:6]}")
                        routed_ids.add(vid); seen.add(vid); kept = True
                        per_course_new_points[course].add(tb_code)
                        continue
                    if course == GEO and tied:
                        skip(prov, vid, title, f"envelope tie ({', '.join(sorted(tied)[:4])} — the duplicated S3/S6 skill families carry no topic-frame token; ambiguous skip AS CALLED)")
                        seen.add(vid); kept = True
                        continue
                    continue  # the generic tie — the P17 unique-best law
                fg = None
                if course == WCH and code in WCH_FRAME:
                    need = WCH_FRAME[code]
                    if not (tt & need):
                        fg = f"point-frame mismatch (the {code} frame requires a frame token {sorted(need)[:6]} — the run-2 audit correction of record)"
                if course == WCH and code == "18.1" and not fg:
                    # the run-4 two-set 18.1 frame: the benzene-EVIDENCE register
                    # needs a benzene token AND an evidence token (the sulfonation
                    # mechanism class dies — its honest register is 18.5, mapped)
                    if not (tt & {"thermochem", "ray", "infrared", "evidence", "structure", "stability", "delocalis", "delocaliz", "diffraction"}):
                        fg = "point-frame mismatch (the 18.1 frame requires an evidence token (thermochemical/X-ray/infrared/structure/stability) — the run-4 audit correction of record)"
                if course == GEO and code in GEO_FRAME:
                    need = GEO_FRAME[code]
                    if code == "4GE1-S2.175":
                        if tt & need:
                            fg = "point-frame mismatch (the S2.175 COASTAL strategies point cannot bind a river-frame title — the river-flood-management class, the P25 second-run audit correction of record)"
                    elif not (tt & need):
                        fg = f"point-frame mismatch (the {code} frame requires a frame token {sorted(need)[:6]} — the run-2 audit correction of record)"
                if fg:
                    skip(prov, vid, title, fg)
                    seen.add(vid); kept = True
                    continue
                route(course, vid, prov, [code], conf,
                      f"topic-lecture gate ({kind} route of the P24-committed bar, unique best {code}): evidence {sorted(w for w in agree)}")
                routed_ids.add(vid); seen.add(vid); kept = True
                per_course_new_points[course].add(code)
                continue
            # ---- the P28 MAPS OF RECORD (the register gates of this wave)
            if course == GEO:
                # (f) the fieldwork-skills route table — the P28 map of record
                sr, slabel = skills_route(title)
                if sr:
                    winners, (sk_label, agree) = sr, slabel
                    winners = [c for c in winners if c not in bound[GEO]]
                    if winners:
                        route(GEO, vid, prov, winners, "medium",
                              f"fieldwork-skills register ({sk_label} — the P28 SKILLS-ROUTE TABLE of record, the co-bind rule: the duplicated S3/S6 skill family binds ALL unbound faces): evidence {sorted(agree)[:8]}")
                        routed_ids.add(vid); seen.add(vid); kept = True
                        for c in winners:
                            per_course_new_points[GEO].add(c)
                        continue
            if course == WCH:
                # (g) the sibling-face route table — the P28 map of record
                sr = sibling_route(title)
                if sr:
                    code, conf, agree, sk_label, why = sr
                    fg = None
                    if code in WCH_FRAME:
                        need = WCH_FRAME[code]
                        if not (tt & need):
                            fg = f"point-frame mismatch (the {code} frame requires a frame token {sorted(need)[:6]} — the run-2 audit correction of record)"
                    if fg:
                        skip(prov, vid, title, fg)
                        seen.add(vid); kept = True
                        continue
                    route(WCH, vid, prov, [code], conf,
                          f"sibling-face register ({sk_label} — the P28 SIBLING-FACE ROUTE TABLE of record, {why}: the named entropy/carbonyl unlock over ALL spine points with duplicate-coverage discipline): evidence {sorted(w for w in agree)}")
                    routed_ids.add(vid); seen.add(vid); kept = True
                    per_course_new_points[WCH].add(code)
                    continue
        if not kept:
            rsn = None
            for course in POOL_COURSES[slug]:
                rsn = board_skip_reason(title, course) or cie_face_reason(title, course) or guard_reason(slug, course, title)
                if rsn:
                    break
            skip(prov, vid, title, rsn or "no honest binding at the committed bar (the P28 gate ladder: no unique-best token agreement at the committed shape; the skills/sibling routes fired only with the head + qualifier + unique-best)")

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
    "disposition": f"{n_uploads:,} P28 pool uploads ({sum(1 for p in POOLS if p['slug'] in pool_counts)} filed pools, 0 un-adjudicated admissions) = routed + skips, exactly-once",
    "mapsOfRecord": ["the P28 fieldwork-skills route table (the skills register section map + the co-bind rule)",
                     "the P28 WCH sibling-face route table (the named entropy/carbonyl unlock)",
                     "the committed P24 ladder + the P25/P26 standing gates"],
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
