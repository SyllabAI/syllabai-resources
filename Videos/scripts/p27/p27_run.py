#!/usr/bin/env python3
"""P27 lane: resolve (identity gate) + enumerate (uploads playlist) + classify.

Per pool in p27_pools.json:
  1. resolve: UC verify via page-identity gate (externalId + og:title must agree)
  2. enumerate: yt-dlp flat over UU<id> uploads playlist, cap 15000, TSV rows
  3. classify: textual register families over titles — the P14..P26 shape scoped to
     the owner-named P27 registers (the transformation-type register; the number
     registers at the US-terminology bridge; the algebra/graphs/stats registers;
     the ICT explainer register) plus the honest-drop detectors (NT boards incl.
     the SA-grades/GCE-Zambia/kids classes, guidance/advice noise, wide-audience
     classes, session/paper tokens, mega-revision overclaims).
Writes work/p27/<slug>_up.tsv, resolve.json, tabcounts.json, classify.json.

Usage: python3 p27_run.py resolve|enum|classify [slug ...]
"""
import json, os, re, subprocess, sys

YT_DLP = "/home/z/.venv/bin/yt-dlp" if os.path.exists("/home/z/.venv/bin/yt-dlp") else "yt-dlp"
WORK = "/home/z/my-project/work/p27"
POOLS = os.path.join(WORK, "p27_pools.json")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
os.makedirs(WORK, exist_ok=True)


def run(cmd, timeout):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)


def fetch(url):
    try:
        return run(["curl", "-s", "-L", "--max-time", "40", "-A", UA, url], 50).stdout
    except Exception:
        return ""


def page_identity(url):
    h = fetch(url)
    ext = re.findall(r'"externalId":"(UC[\w-]{22})"', h)
    title = re.findall(r'<meta property="og:title" content="([^"]*)"', h)
    return (ext[0] if ext else None, title[0] if title else None)


FAMILIES = {
    "4MA1 UK GCSE maths register": r"GCSE\s*Maths?|IGCSE\s*Maths?|4MA1|Edexcel\s*(GCSE|IGCSE)?\s*Maths?|Foundation\s*(Tier|\s*Maths)|Higher\s*(Tier|\s*Maths)|Key\s*Stage\s*[34]|KS[34]\b",
    "4MA1 transformation-type register": r"rotat(ion|ing|e|ions)\b|reflect(ion|ing|s)?\b|mirror\s*line|translat(ion|ing|e|es)\b|column\s*vector|enlarg(ement|ing|e|ements)\b|scale\s*factor|invariant|clockwise|anti-?clockwise|describe.{0,20}transformation|transformations?\b",
    "4MA1 number register": r"percent(age|ages|\b)|fraction(s)?\b|decimal(s)?\b|standard\s*form|scientific\s*notation|bounds\b|rounding|significant\s*figures|decimal\s*places|ratio\b|proportion|surds?\b|reciprocal|interest\b|depreciation|calculator|place\s*value|negative\s*numbers|directed\s*numbers",
    "4MA1 algebra/graphs/stats register": r"factoris|factoriz|quadratic|inequalit|sequence(s)?\b|nth\s*term|midpoint|gradient\b|plot(ting)?\b|histogram|cumulative\s*frequency|grouped\s*data|modal\s*class|expected\s*frequency|venn|probabilit|function\s*notation|f\(x\)|differentiat|stationary\s*points|turning\s*points|vectors?\b|simultaneous|expand(ing)?\b|substitut|linear\s*(equation|graph|sequence)",
    "4IT1 ICT explainer register": r"pharming|phishing|data\s*protection|copyright|digital\s*divide|contactless|cookies?\b|cloud\s*(storage|computing)|wi-?fi|bluetooth|\bram\b|\brom\b|flash\s*(memory|drive)|input\s*devices?|online\s*communit|mail\s*merge|serif|proofread|working\s*from\s*home|telework|e-?safety|cyber\s*(bullying|security)|malware|mainframe|peer[-\s]to[-\s]peer|client[-\s]server|bandwidth|latency|streaming\b|online\s*(shopping|payment|services|communities)|hosted\s*applications|spreadsheet|database\b|word\s*process|digital\s*devices?|operating\s*online",
    "US wide-audience / kids": r"\bsong\b|\brap\b|nursery|for\s*kids|kindergarten|elementary|middle\s*school|crash\s*course|in\s*a\s*nutshell|animation\b|cartoon",
    "NT boards": r"\bAP\b|AP\s*Calculus|AP\s*Statistics|\bUPSC\b|\bIAS\b|Grade\s*(8|9|1[012])\b|Gr\s*1[012]\b|HSC\b|\bNSC\b|CBSE|NCERT|Maharashtra|class\s*(9|10|11|12)\b|WAEC|Zambian|Junior\s*Cert|Leaving\s*Cert|MCAT|DAT\b|GRE\b|NCEA|regents\b|\bGCSE\s*Physics\b|\bGCSE\s*Biology\b|\bGCSE\s*Chemistry\b|A\s*Level\s*Physics|A\s*Level\s*Biology|A\s*Level\s*Chemistry|National\s*5|Advanced\s*Higher",
    "guidance/advice register": r"tips|tricks|how to (get|ace|study|write|score|pass|revise)|ultimate guide|A\*/9|watch (this|before)|best (way|explanation)|grade 9\b|top marks|exam technique|full marks|get FULL MARKS|SUCCESS TIPS|HOW TO PASS|stop doing|secrets?",
    "session pattern": r"(M/J|O/N|F/M|May[/ ]?June|Oct[/ ]?(Nov)?|Feb[/ ]?March|January|October|June|November)\s*20\d\d|Paper\s*[1-6]\b|Specimen\s*Paper|past\s*paper|mark\s*scheme|worked\s*(solutions?|answers)",
    "mega-revision register": r"ALL OF|everything you need|whole of|entire|complete revision|all topics",
    "software-skills tutorial register": r"excel\b|word\b|powerpoint|outlook\b|access\b|spreadsheet|formula\b|pivot|vlookup|mail\s*merge|formatting|typography|font\b|document\b",
}


def classify_titles(titles):
    out = {k: 0 for k in FAMILIES}
    for t in titles:
        for k, rx in FAMILIES.items():
            if re.search(rx, t, re.IGNORECASE):
                out[k] += 1
    return out


def cmd_resolve(slugs):
    pools = json.load(open(POOLS))["pools"]
    pools = [p for p in pools if not slugs or p["slug"] in slugs]
    rp = os.path.join(WORK, "resolve.json")
    recs = []
    if os.path.exists(rp):
        recs = [r for r in json.load(open(rp)) if r["slug"] not in {p["slug"] for p in pools}]
    for p in pools:
        uc, title = page_identity(f"https://www.youtube.com/channel/{p['knownUc']}")
        status = "resolved" if uc == p["knownUc"] and title else "FAILED"
        recs.append({"slug": p["slug"], "label": p["label"], "uc": uc if uc == p["knownUc"] else None,
                     "title": title, "status": status, "provenance": p.get("provenance")})
        print(f"[resolve] {p['slug']}: {status} title={title!r}", flush=True)
    json.dump(recs, open(rp, "w"), indent=1)


def cmd_enum(slugs):
    recs = [r for r in json.load(open(os.path.join(WORK, "resolve.json"))) if r["status"] == "resolved" and (not slugs or r["slug"] in slugs)]
    tcp = os.path.join(WORK, "tabcounts.json")
    tabcounts = json.load(open(tcp)) if os.path.exists(tcp) else {}
    for rec in recs:
        slug, uc = rec["slug"], rec["uc"]
        uu = "UU" + uc[2:]
        out = os.path.join(WORK, f"{slug}_up.tsv")
        if os.path.exists(out) and os.path.getsize(out) > 0:
            print(f"[enum] {slug}: cached ({sum(1 for _ in open(out))} rows)", flush=True)
            continue
        print(f"[enum] {slug} {uc} -> {uu} ...", flush=True)
        try:
            p = run([YT_DLP, "--flat-playlist", "--playlist-items", "1-15000", "-i", "--no-warnings",
                     "--print", "%(id)s\t%(duration)s\t%(view_count)s\t%(timestamp)s\t%(title)s",
                     f"https://www.youtube.com/playlist?list={uu}"], 2400)
            vids = [l for l in (p.stdout or "").splitlines() if l.count("\t") >= 4]
        except subprocess.TimeoutExpired:
            vids = []
            print("  uploads TIMEOUT", flush=True)
        with open(out, "w", encoding="utf-8") as f:
            for l in vids:
                f.write(l + "\n")
        tabcounts[slug] = {"uploads": len(vids)}
        print(f"  uploads: {len(vids)}", flush=True)
        json.dump(tabcounts, open(tcp, "w"), indent=1)


def cmd_classify(slugs):
    recs = {r["slug"]: r for r in json.load(open(os.path.join(WORK, "resolve.json"))) if r["status"] == "resolved"}
    out = {}
    for slug in (slugs or sorted(recs)):
        tsv = os.path.join(WORK, f"{slug}_up.tsv")
        if not os.path.exists(tsv):
            continue
        titles = []
        for l in open(tsv, encoding="utf-8"):
            parts = l.rstrip("\n").split("\t")
            if len(parts) >= 5:
                titles.append("\t".join(parts[4:]))
        fam = classify_titles(titles)
        out[slug] = {"title": recs[slug]["title"], "uc": recs[slug]["uc"], "uploads": len(titles),
                     "families": {k: v for k, v in sorted(fam.items(), key=lambda x: -x[1]) if v}}
        print(f"[classify] {slug}: {len(titles)} uploads; top: {dict(list(out[slug]['families'].items())[:5])}", flush=True)
    json.dump(out, open(os.path.join(WORK, "classify.json"), "w"), indent=1)


if __name__ == "__main__":
    cmd = sys.argv[1]
    getattr(sys.modules[__name__], f"cmd_{cmd}")(sys.argv[2:])
