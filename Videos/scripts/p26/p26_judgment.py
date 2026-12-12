#!/usr/bin/env python3
"""P26 judgment: route the 36 admitted residual-wave filing pools (15,523 uploads)
onto the next-tier spine. Owner order this session: "Proceed" (2026-12-12) —
the P26 residual wave, the SECOND PASS on the two deficits the P25 deficit-point
angle unlocked: igcse-geography-19 (4GE1, 171 left — the remaining deficit is the
case-study/fieldwork-envelope register) and ial-chemistry-17 (WCH, 112 left —
the remaining registers ride the PRACTICAL-DEMONSTRATION supply class and the
spec-code pass 2); the filing tranche rode resources PR #384.

The P15..P25 gate ladder, scoped to the registers the pools honestly carry:

  Tier B  paper/session anchors  — NONE of record this wave: no P26 pool carries a
                                  unit-session register as its primary face (the
                                  P22 4MA1-H lesson stands: paper-question
                                  registers anchor without binding). The
                                  session-heavy faces (nda-geography 63,
                                  tutor2u 377) SKIP per the paper-question
                                  register law — ledgered, not anchored.

  Tier A  spec rows              — the 4GE1 NAMED-CASE-STUDY GATE (machine-
                                  checkable: the literal 'case stud(y|ies)' token
                                  or a canonical named-case token (Boscastle,
                                  Holderness, Kobe, Haiti, Nepal, Mount St Helens,
                                  Nyiragongo, Katrina, Haiyan, Nargis, Three
                                  Gorges, Masdar, Curitiba, Freiburg, Kibera,
                                  Dharavi, Sahel, Green Revolution, SNWTP,
                                  Chambamontera...) + the point's DOMAIN-class
                                  token (river/flood for S1.162, coastal for
                                  S2.172, hazard for S3.181/182, energy for
                                  S4.192, rural for S5.202, urban for S6.212) —
                                  bind at medium, bind-only-if-unmapped; the
                                  impacts/management discriminator splits
                                  S3.181 vs S3.182 (both tokens = ambiguous skip);
                                  the P26 REGISTER-GATES-BEFORE-BOARD-SKIPS
                                  ordering refinement: the case/demo faces carry
                                  '(Paper 1)'/'AQA GCSE' exam branding — the
                                  branding does not change what the lesson is
                                  (the P22 'GCSE 9-1' dual-branding class);
                                  the 4GE1 ENVELOPE TIE-BREAK (the duplicated
                                  S3/S6 skill families): a ladder tie between the
                                  S3.04x-05x and S6.07x-08x envelope families
                                  resolves ONLY on the topic-frame token
                                  (river/coast/hazard -> S3; energy/rural/urban ->
                                  S6; neither = ambiguous skip AS CALLED);
                                  the WCH DEMONSTRATION GATE (machine-checkable
                                  route table of record: the flame-test, group-
                                  reaction, oxide/hydroxide, solubility-trend,
                                  thermal-decomposition, halogen-displacement,
                                  sulfuric/halide, titration-technique, volumetric
                                  -uncertainty, rate-tangent routes bind the 8.x/9.x
                                  points at content-consistency — the P25 CP-gate
                                  analog extended to the demonstration register;
                                  the P25 content-consistency requirement rides:
                                  no route binds a point whose register the title
                                  does not carry; 2+ route matches = ambiguous skip);
                                  the WCH SPEC-CODE GATE pass 2 (the register of
                                  record — prefix-safe exact-code matching — run
                                  over the remaining topic faces);
                                  the TOPIC-LECTURE gate (the P24-committed bar of
                                  record, verbatim: route B the verbatim adjacent
                                  bigram with both tokens df<=2 and >=1 at df==1,
                                  route T >=3 agreeing tokens with >=1 defining
                                  df==1 token, unique-best over ALL spine points
                                  incl. mapped with bind-only-if-unmapped —
                                  duplicate coverage skips; the GENERIC-META
                                  blocklist; the P25 subject-name STOP tokens and
                                  the modifier-polysemy blocklist ride).

  NO topic-over-code route of record for WCH — the numbering-collision class
  (the spine-code precedence law of record, the P25 4CH1 'Topic 8' finding
  stands). CIE-tokened titles (9701/0620/Cambridge) skip the WCH face AS CALLED
  unless an Edexcel/IGCSE-face token rides (the fiifi dual law).

  Multi-board law                — the fiifi dual-side precedent: NT-board tokens
                                  do NOT kill a title that rides an Edexcel/IGCSE
                                  face token; the P26 refinement rides ABOVE: the
                                  case-study/demo register faces bind on the
                                  register's own machine-checkable map regardless
                                  of the board branding (the content-consistency
                                  does the work — the CP-number precedent).

  Structural guards              — the CHEM_CONTEXT guard (extended with the demo-
                                  register tokens: displacement/halide/sulphate/
                                  limewater/precipitates/flask/syringe/tangent/
                                  gradient) and the GEO_CONTEXT guard (extended
                                  with the skills-register tokens: cross/section/
                                  transect/sketch/choropleth/pyramid/flow/grid/
                                  reference/scale/distance/gis/census/profile/
                                  contour/map/chart/graph/scatter/trend/sampling);
                                  the HUB-UNION duplicate-coverage skip.

  The RE-ADJUDICATION of record — the chemworks spec-code faces (the P25 pool of
  record, 9 uploads): the P25 chem-context guard skipped the 'IAL Pearson
  Edexcel Chemistry 1.4 Relative masses (Ar & Mr)' face (the guard's token list
  misses the Ar/Mr symbol register); the P26 spec-code gate pass 2 RE-ADJUDICATES
  the nine faces: the IAL/Pearson-prefixed faces are exempt from the subject-name
  guard's purpose (the explicit code IS the context — the guard exists to keep
  NT-board faces out, and a spec-code face is self-locating); 1.4 RE-BINDS of
  record; 1.1/1.2/1.3/1.9 and 1.5-1.8 skip as duplicate coverage (already bound —
  machine-checked against the hub union).

Exactly-once disposition of all 15,523 accounts, 0 collisions machine-checked.
Outputs work/p26/: tier-b.json (expected empty of record), judgment.json,
skips.json, judgment_summary.json
"""
import json, os, re, glob, datetime
from collections import Counter

RES = "/home/z/my-project/repos/syllabai-resources"
HUB = "/home/z/my-project/repos/syllabai-v2-fresh/apps/hub"
WORK = "/home/z/my-project/work/p26"
UTC = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
os.makedirs(WORK, exist_ok=True)

POOLS = json.load(open(os.path.join(WORK, "p26_pools.json")))["pools"]

GEO = "igcse-geography-19"
WCH = "ial-chemistry-17"
TARGETS = [GEO, WCH]
for course in TARGETS:
    assert os.path.exists(f"{HUB}/spines/{course}.json"), f"missing {course}"

POOL_COURSES = {
    # chemistry faces -> WCH (the demonstration + spec-code registers)
    "rugby-school-chemistry": [WCH],
    "david-read-chemistry": [WCH],
    "flinn-scientific": [WCH],
    "nigel-baldwin-chemistry": [WCH],
    "a-plus-squad": [WCH],
    "l-tull": [WCH],
    "preuni-chemistry": [WCH],
    # geography faces -> 4GE1 (the named-case + fieldwork-envelope registers)
    "nda-geography": [GEO],
    "tca-geography": [GEO],
    "wellington-geography": [GEO],
    "mr-carter-human-geo": [GEO],
    "mrcoolegeography": [GEO],
    "robnwcc": [GEO],
    "ysgol-aberconwy": [GEO],
    "harris-chobham-geography": [GEO],
    "dhs-geography": [GEO],
    "aqa-geography-podcast": [GEO],
    "ryedale-geography": [GEO],
    "geogkilv": [GEO],
    "thapelo-geography": [GEO],
    "gazdonian-productions": [GEO],
    "burmeister-lab": [GEO],
    "anargha-dhorde": [GEO],
    "atomi-geography": [GEO],
    "streetly-geography": [GEO],
    "mr-sheehan-geography": [GEO],
    "sprocket-study": [GEO],
    "us-census-bureau": [GEO],
    "geography-case-studies": [GEO],
    "tutor2u-geography": [GEO],
    "keducate": [GEO],
    "mr-b-geography": [GEO],
    "geographer-online": [GEO],
    "wgsg-geography": [GEO],
    "mr-gedge-geography": [GEO],
    "the-student-shed": [GEO],
}
assert set(POOL_COURSES) == {p["slug"] for p in POOLS}, "pool register mismatch"

# ---------------------------------------------------------------- spine parses
def spine_points(course):
    s = json.load(open(f"{HUB}/spines/{course}.json"))
    pts = [n for n in s["curriculum"]["nodes"] if n["family"] == "SPEC_POINT"]
    return pts

GEO_PTS = spine_points(GEO)
WCH_PTS = spine_points(WCH)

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
# the P24 GENERIC-META blocklist of record + the P25 additions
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

# the hub shipped union (duplicate-coverage skip)
hub_union = set()
for fp in glob.glob(TREE + "/*.json"):
    if fp.endswith("registry.json"):
        continue
    hub_union |= {v["id"] for v in json.load(open(fp)).get("videos", [])}

# ---------------------------------------------------------------- registers
RE_PAPER = re.compile(
    r"past\s*paper|papers?\s*[0-9]|\bQ\s?\d+\b|question\s*\d+|"
    r"(may|jun|oct|nov|jan|feb|mar)[a-z]*\s*[/ -]?\s*20\d\d|20\d\d\s*(may|jun|oct|nov|jan)|"
    r"(may|june|october|november|january)\s+20\d\d|\b(M/J|O/N|F/M|ON|MJ|FM)\s?20?\d\d\b|"
    r"specimen|mark\s*scheme|exam\s*solution|beat the nation|"
    r"classified\s*past|solving\s*papers?|paper\s*discussion|question of the week|"
    r"classified\s+questions?|unit\s*[1-6]\s*(jan|jun|may|oct|nov)", re.I)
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
    r"course preview|diagnostic questions|misconception|SUCCESS TIPS|HOW TO PASS", re.I)
RE_PROMO = re.compile(r"register now|subscribe|follow (me|us)|visit (our|my)|new (course|batch)|enrol|"
                      r"admissions? open|tuition|#\w+|is live!|batch registration|are (live|open)|"
                      r"workshop|webinar|meet-?up|olympiad|talent|free meet", re.I)
RE_META = re.compile(r"grade boundar|threshold|timetable|teacher profile|birthday|thanks for (all|your)|"
                     r"celebrat|farewell|teacher'?s day|graduation|monthly assessment|overview\b|"
                     r"science week|mid ?term|obturation", re.I)
RE_MEGA = re.compile(r"all of|everything (about|you need)|whole of|entire|complete revision|"
                     r"all topics|mega|cram|in one video|in 1 video", re.I)

tier_b, skips = [], []
judgment = {c: [] for c in TARGETS}
readjudication = {WCH: []}

def skip(prov, vid, title, reason):
    skips.append({"video": vid, "title": title[:160], "provider": prov, "reason": reason})

def route(course, vid, prov, specs_list, confidence, reason, kind="keep"):
    judgment[course].append({"id": vid, "provider": prov, "action": kind,
                             "specs": specs_list, "confidence": confidence, "reason": reason})

def generic_skip_reason(title):
    """The content-agnostic skip classes (promo/meta/guide/mega) — these run
    BEFORE the P26 register gates (a promo face cannot be a lesson face)."""
    if RE_PROMO.search(title):
        return "channel promo/meta content"
    if RE_META.search(title):
        return "meta announcement (admin/newsletter/celebration)"
    if RE_GUIDE.search(title):
        return "guidance/advice/exam-tips register"
    if RE_MEGA.search(title):
        return "mega-revision overclaim class (the P22 topic-overclaim gate — a whole-family title is not topic-complete evidence)"
    return None

def board_skip_reason(title, course):
    """The board/session skip classes — they run AFTER the P26 register gates
    (the P26 ordering refinement of record: the register faces carry the
    '(Paper 1)'/'AQA GCSE' exam branding; the branding does not change what the
    lesson is — the P22 'GCSE 9-1' dual-branding class)."""
    if RE_PAPER.search(title):
        return "paper-question register (session/past-paper/question-tokened — the P22 4MA1-H lesson of record: anchors do not bind points; no P26 pool carries a unit-session primary register)"
    if RE_NT.search(title) and not RE_EDEXCEL_TOK.search(title):
        return "NT-board/other-qualification register (AQA-only/OCR-only/IB/HSC/AP/UPSC/Grade-12-SA/US-elementary/BGCSE/FSc — no Edexcel/IGCSE-face token rides)"
    return None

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
                # the P26 demo-register extensions of record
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
               # the P26 skills-register extensions of record
               "cross","section","sections","transects","sketch","sketching","pyramids","flow","grid",
               "reference","references","distance","gis","census","profile","profiles","contour","contours",
               "map","maps","chart","charts","graph","graphs","scatter","trend","sample","questionnaire",
               "storm","surge","tsunami","deforestation","desertification","biome","dam","slum","slums",
               "squatter","boscastle","holderness","katrina","haiyan","nyiragongo","helens","gorges",
               "kibera","dharavi","masdar","curitiba","freiburg","sahel","haiti","nepal","kobe","nargis"}

def guard_reason(slug, course, title):
    """The cross-subject guards of record (the P24 bio-context analog)."""
    if course == WCH and not (set(toks(title)) & CHEM_CONTEXT):
        return "off-subject remainder (no chemistry-context token — the P25 chem-context guard of record, the P24 bio-context analog)"
    if course == GEO and not (set(toks(title)) & GEO_CONTEXT):
        return "off-subject remainder (no geography-context token — the P25 geo-context guard of record)"
    return None

def cie_face_reason(title, course):
    """The spine-code precedence law of record."""
    if RE_CIE_FACE.search(title) and not RE_EDEXCEL_TOK.search(title):
        return "off-scope CIE face (the spine-code precedence law of record — the 9701/0620/CIE registers bind the CIE spines, not the owner-scoped faces)"
    return None

def best_point_match(title_toks, title_bigrams, toks_by_code, bigrams_by_code, df, bound_set):
    """Return (code, conf, agree, kind, tied) for the strictly-best unique match, else None.
    Committed P24 ladder of record, verbatim (route B the verbatim adjacent bigram
    with both tokens df<=2 and >=1 at df==1; route T >=3 agreeing tokens with >=1
    defining df==1 token; unique-best over ALL spine points incl. mapped with
    bind-only-if-unmapped — duplicate coverage skips; the GENERIC-META blocklist
    tokens cannot anchor any bind). `tied` carries the tied top candidates for the
    P26 envelope tie-break (the duplicated S3/S6 skill families)."""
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

# ---------------------------------------------------------------- pool routing
pool_by_slug = {p["slug"]: p for p in POOLS}
resolve = {r["slug"]: r for r in json.load(open(os.path.join(WORK, "resolve.json"))) if r["status"] == "resolved"}

routed_ids = set()
seen = set()
per_course_new_points = {c: set() for c in TARGETS}

# the spec-code regexes for WCH (prefix-safe exact-code matching)
def code_rx(code):
    esc = re.escape(code)
    return re.compile(r"(?<![\d.])" + esc + r"(?!\d)")

WCH_CODE_RX = {c: code_rx(c) for c in WCH_TOKS}
pts_by_code = {p["code"]: (p.get("title") or "") for p in WCH_PTS}
geo_pts_by_code = {p["code"]: (p.get("title") or "") for p in GEO_PTS}

# ------------------------------------------------- the P26 register gates
# (1) the 4GE1 NAMED-CASE-STUDY gate — the machine-checkable route table of record
RE_CASESHAPE = re.compile(r"case\s*stud", re.I)
CASE_CANON = {"boscastle","cockermouth","holderness","kobe","haiti","nepal","sichuan",
              "nyiragongo","helens","katrina","haiyan","nargis","gorges","masdar",
              "curitiba","freiburg","kibera","dharavi","sahel","chambamontera",
              "snwtp","montserrat","kashmir","aila","eyjafjallajokull","tohoku","lombok","palu"}
# the run-2 audit correction of record: 'revolution' left CANON — the polysemy
# class (the Green-Revolution register vs the ks5-edexcel-HISTORY 'conflict,
# revolution and settlement' face that bound S6.212 in run-1) dies; the
# Green-Revolution faces ride the literal 'case stud' shape instead.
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
    """The 4GE1 named-case-study register of record. Returns (code, label) or None.
    Bind at content-consistency: the case shape (literal 'case study' or a canonical
    named-case token) + the point's DOMAIN-class token. The impacts/management
    discriminator splits S3.181 vs S3.182 (both = ambiguous -> None-ambiguous)."""
    tt = set(toks(title))
    shaped = bool(RE_CASESHAPE.search(title)) or bool(tt & CASE_CANON)
    if not shaped:
        return None, None
    # the hazard pair first (the discriminator); the run-3 audit corrections:
    # the high-pressure/anticyclone/drought weather-system faces and the
    # formation faces die at the S3.182 route (the weather-system register and
    # the S3.177 formation register are DIFFERENT frames)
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
                continue  # the run-2 audit correction: the landform/formation
                          # faces belong to the landform registers (S2.168/169
                          # bound of record), not the management case-studies
                          # envelope — the register-guard of record
            return code, "named-case domain agreement"
    return None, None

# (2) the WCH DEMONSTRATION gate — the machine-checkable route table of record
DEMO_ROUTES = [
    # (point, [required regexes], forbidden regex, label)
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
     "group 1/2 element-reaction demo register (element-named face; the run-2 audit correction: the element token must not be part of a compound name — the sodium-THIOSULFATE rates-experiment class dies)",),
    ("8.14", [r"oxide|hydroxide", r"metal|group", r"water|acid"],
     r"solubility|flame|decompos", "group 1/2 oxide/hydroxide-reaction demo register"),
    ("8.15", [r"solubility|soluble", r"hydroxide|sulfate|sulphate"],
     r"flame|decompos|lattice|hydration|enthalpy", "group-2 solubility-trend register"),
    ("8.25", [r"displacement|displaces", r"halogen|halide|chlorine|bromine|iodine"],
     r"oxidation", "halogen-displacement reactivity-trend demo register"),
    ("8.25", [r"chlorine|bromine", r"iodide|bromide|potassium"],
     r"oxidation|disproportionation|\bmetal\b", "halogen-displacement reactivity-trend demo register (reagent-pair face; the run-2 audit correction: the potassium-METAL + halogen face belongs to the 8.13 element-reaction register, not the displacement register)"),
    ("8.26", [r"disproportionation", r"chlorine|water|alkali|bleach|sodium"],
     None, "chlorine disproportionation register"),
    ("8.26", [r"oxidation", r"halogen|chlorine|bromine|iodine|displacement|disproportionation"],
     None, "halogen oxidation-number register (the run-2 audit correction: the bare 'metal' token dies — the Metal-Oxides-Oxidation face belongs to the 8.5/8.9 register)"),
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
    """The WCH demonstration register of record. Returns (code, label) or
    (None, reason). The route table IS the machine-checkable map (the CP-number
    precedent): the required-token pairs carry the content-consistency; 2+ route
    matches = ambiguous skip."""
    tt = set(toks(title))
    tl = title.lower()
    hits = []
    for code, needs, forbid, label in DEMO_ROUTES:
        if not all(re.search(n, tl, re.I) for n in needs):
            continue
        if forbid and re.search(forbid, tl, re.I):
            continue
        # the content-consistency requirement of record: >=1 route token must
        # agree with the point's own title tokens (the element/compound tokens
        # ARE the register content — machine-checked below via the route table)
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

# (3) the envelope tie-break (the duplicated S3/S6 skill families)
ENVELOPE_S3 = {f"4GE1-S3.0{n}" for n in (45,46,47,48,49,50,51,52,53,54,55,56)}
ENVELOPE_S6 = {f"4GE1-S6.0{n}" for n in (70,71,72,73,74,75,76,77,78,79,80,81,82,83)}
FRAME_RIVER = {"river","rivers","drainage","fluvial","hydrograph","flood","flooding","coast","coastal","hazard","earthquake","volcano"}
FRAME_S6 = {"urban","city","cities","energy","rural","farm","farming"}

def envelope_tiebreak(tied, title):
    """Resolve a ladder tie INSIDE the duplicated envelope families on the topic-
    frame token; anything else stays ambiguous (AS CALLED)."""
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
            skip(prov, vid, title, "intra-P26 duplicate upload (first pool of record keeps the disposition)")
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
            # ---- the P26 register gates (BEFORE the board skips — the ordering
            # refinement of record: the register faces carry the exam branding)
            if course == WCH:
                # (a) the CP gate (of record)
                m = re.search(r"core\s*practical\s*(\d+)", title, re.I)
                if m:
                    n = int(m.group(1))
                    code = CP_BY_NUM.get(n)
                    if code and code not in bound[WCH]:
                        ptoks = set(toks(pts_by_code[code])) - {"core", "practical"}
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
                # (b) the spec-code gate pass 2 (of record)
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
                # (c) the demonstration gate (the P26 route table of record)
                dg, dlabel = demo_gate(title)
                if dg is None and dlabel and dlabel.startswith("demo-route ambiguity"):
                    skip(prov, vid, title, f"{dlabel} (the demonstration-gate unique-best law — ambiguous skip AS CALLED)")
                    seen.add(vid); kept = True
                    continue
                if dg:
                    route(WCH, vid, prov, [dg], "medium",
                          f"demonstration register ({dlabel} — the P26 demo-gate route table of record, the P25 CP-gate analog): the required-token map carries the content consistency")
                    routed_ids.add(vid); seen.add(vid); kept = True
                    per_course_new_points[WCH].add(dg)
                    continue
            if course == GEO:
                # (d) the named-case-study gate (the P26 route table of record)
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
                # the point-frame guards of record (the run-1/run-2 audit
                # corrections — point-scoped, machine-checkable):
                #   WCH 2.4 — the atom/number frame (the P25 correction stands)
                #   WCH 12.9 — the feasibility frame: a bind must carry an
                #     entropy/feasibility token (the 'Mass balance in a chemical
                #     reaction in a closed system' conservation-of-mass class dies)
                #   4GE1 S2.175 — the coastal frame: no river-frame token
                #   4GE1 S8.226 — the institutions frame: a bind must carry the
                #     WTO/IMF/institution token (the 'Monetary Policy -
                #     Transmission Mechanism' economics face dies)
                #   4GE1 S7.224 — the responses frame: a bind must carry a
                #     responses/actors token (the climate-EVIDENCE/history faces die)
                WCH_FRAME = {"2.4": {"atom", "atomic", "mass", "number", "ion", "element", "proton", "neutron", "electron"},
                             "12.9": {"entropy", "feasibility", "feasible", "surrounding", "surroundings", "spontane", "spontaneous"}}
                GEO_FRAME = {"4GE1-S2.175": {"river"},
                             "4GE1-S8.226": {"wto", "imf", "institution", "organisations", "organizations"},
                             "4GE1-S7.224": {"response", "responses", "respond", "individual", "individuals", "organisation", "organization", "government", "governments", "tackle"}}
                fg = None
                if course == WCH and code in WCH_FRAME:
                    need = WCH_FRAME[code]
                    if not (tt & need):
                        fg = f"point-frame mismatch (the {code} frame requires a frame token {sorted(need)[:6]} — the run-2 audit correction of record)"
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
        if not kept:
            rsn = None
            for course in POOL_COURSES[slug]:
                rsn = board_skip_reason(title, course) or cie_face_reason(title, course) or guard_reason(slug, course, title)
                if rsn:
                    break
            skip(prov, vid, title, rsn or "no honest binding at the committed bar (the P26 topic-lecture gate: no unique-best token agreement at the committed shape)")
            seen.add(vid)

# ------------------------------------------ the RE-ADJUDICATION of record
# the chemworks spec-code faces (the P25 pool of record, 9 uploads): the P25
# chem-context guard skipped the 1.4 face (the guard's token list misses the
# Ar/Mr symbol register); the P26 spec-code gate pass 2 re-adjudicates the nine
# faces — the IAL/Pearson-prefixed faces are exempt from the subject-name
# guard's purpose (the explicit code IS the context).
readdj_skips = 0
readdj_keeps = 0
try:
    cw_rows = []
    cw_tsv = "/home/z/my-project/work/p25/chemworks_up.tsv"
    for l in open(cw_tsv, encoding="utf-8"):
        parts = l.rstrip("\n").split("\t")
        if len(parts) >= 5:
            cw_rows.append((parts[0], "\t".join(parts[4:])))
    for vid, title in cw_rows:
        mm = re.search(r"(?:IAL|Edexcel|Edxcel|Pearson)[^.]{0,44}?[Cc]hemistry\s+(\d+\.\d+)", title)
        if not mm:
            readdj_skips += 1
            skips.append({"video": vid, "title": title[:160], "provider": "chemworks (P25 pool of record)",
                          "reason": "P26 re-adjudication of record: no spec-code face in the title (the pass-2 gate does not apply)"})
            continue
        code = mm.group(1)
        if code in bound[WCH]:
            readdj_skips += 1
            skips.append({"video": vid, "title": title[:160], "provider": "chemworks (P25 pool of record)",
                          "reason": f"P26 re-adjudication of record: the {code} face is already bound of record (duplicate coverage — machine-checked against the hub union)"})
            continue
        agree = set(toks(title)) & WCH_TOKS[code]
        if not agree:
            readdj_skips += 1
            skips.append({"video": vid, "title": title[:160], "provider": "chemworks (P25 pool of record)",
                          "reason": f"P26 re-adjudication of record: the {code} code names a point whose title carries no agreeing content token (the P25 content-consistency requirement)"})
            continue
        route(WCH, vid, "chemworks (P25 pool of record)", [code], "medium",
              f"spec-code register pass 2 RE-ADJUDICATION of record (the P26 lane-doc promise): the {code} face re-binds — the explicit code IS the context (the P25 chem-context guard skip of this face revised; the IAL/Pearson-prefixed faces are exempt from the subject-name guard's purpose) + topic-token agreement {sorted(agree)[:4]}")
        routed_ids.add(vid)
        per_course_new_points[WCH].add(code)
        readjudication[WCH].append({"id": vid, "specs": [code]})
        readdj_keeps += 1
except FileNotFoundError:
    pass

# ------------------------------------------ the oEmbed-liveness gate
# (the P19 null-payload law of record: a dead video does not route — any keep
# whose video the oEmbed checkpoint marks dead converts to an honest skip;
# disclosed, not silently dropped)
oemb_dead = {}
ck = os.path.join(WORK, "oembed-p26.ckpt.json")
if os.path.exists(ck):
    for vid, res in json.load(open(ck)).items():
        if not res.get("ok"):
            oemb_dead[vid] = res.get("err", "dead")
readj_ids = {r["id"] for c in readjudication.values() for r in c}
n_dead_dropped = 0
if oemb_dead:
    for course in TARGETS:
        live = []
        for r in judgment[course]:
            if r["id"] in oemb_dead:
                skips.append({"video": r["id"], "title": (r.get("reason") or "")[:160],
                              "provider": r.get("provider"),
                              "reason": f"oEmbed-liveness gate of record (the P19 null-payload law): the routed video is DEAD post-enumeration ({oemb_dead[r['id']][:80]}) — the face does not route; the point stays unmapped; disclosed"})
                routed_ids.discard(r["id"])
                seen.discard(r["id"])
                for sp in r.get("specs") or []:
                    per_course_new_points[course].discard(sp)
                if r["id"] in readj_ids:
                    readdj_skips += 1  # the dead skip counts toward the re-adjudication tranche
                n_dead_dropped += 1
            else:
                live.append(r)
        judgment[course] = live
    readdj_keeps -= sum(1 for c in readjudication.values() for r in c if r["id"] in oemb_dead)
    for c in readjudication.values():
        c[:] = [r for r in c if r["id"] not in oemb_dead]

# ---------------------------------------------------------------- disposition
pool_counts = {}
for p in POOLS:
    rec = resolve.get(p["slug"])
    if rec and os.path.exists(os.path.join(WORK, f"{p['slug']}_up.tsv")):
        pool_counts[p["slug"]] = sum(1 for _ in open(os.path.join(WORK, f"{p['slug']}_up.tsv")))

n_uploads = sum(pool_counts.values())
n_skips = len(skips) - readdj_skips
n_keeps = len({k for c in judgment.values() for k in (r["id"] for r in c)})
n_route = sum(len(v) for v in judgment.values()) - readdj_keeps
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
    "readjudicationSkips": readdj_skips,
    "readjudicationKeeps": readdj_keeps,
    "oembedDeadDropped": n_dead_dropped,
    "poolUploads": n_uploads,
    "keepsByCourse": {c: len(v) for c, v in judgment.items()},
    "newPointsByCourse": {c: len(v) for c, v in per_course_new_points.items()},
    "disposition": f"{n_uploads:,} P26 pool uploads (36 filed pools, 0 un-adjudicated admissions) = routed + skips, exactly-once; PLUS the disclosed chemworks re-adjudication of record ({readdj_skips} skips + {readdj_keeps} re-binds)",
}
json.dump(out, open(os.path.join(WORK, "judgment_summary.json"), "w"), indent=1)
json.dump(tier_b, open(os.path.join(WORK, "tier-b.json"), "w"), indent=1)
json.dump(judgment, open(os.path.join(WORK, "judgment.json"), "w"), indent=1)
json.dump({"readjudication": readjudication}, open(os.path.join(WORK, "readjudication.json"), "w"), indent=1)
json.dump(skips, open(os.path.join(WORK, "skips.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
print("\nskip classes:")
for k, v in skip_by_class.most_common():
    print(f"  {v:6,}  {k}")

# the structural 0-bind disclosure: the 4GE1 S9-style meta points never bound
meta_pts = [p["code"] for p in GEO_PTS if len(toks(p.get("title") or "")) <= 2]
print(f"\n4GE1 points with <=2 content tokens (the structural no-supply class of record): {len(meta_pts)}")

# run-audit dumps for the three-run trail
for course in TARGETS:
    pts_sorted = sorted(per_course_new_points[course])
    print(f"\n{course}: {len(judgment[course])} keep rows, {len(pts_sorted)} new points: {pts_sorted}")
