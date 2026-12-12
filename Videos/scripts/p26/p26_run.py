#!/usr/bin/env python3
"""P26 gap-profile lane: resolve (identity gate) + enumerate (uploads playlist) + classify.

Per pool in p26_pools.json:
  1. resolve: UC verify via page-identity gate (externalId + og:title must agree)
  2. enumerate: yt-dlp flat over UU<id> uploads playlist, cap 15000, TSV rows
  3. classify: textual register families over titles — the P14..P25 shape scoped to
     the owner-named P26 registers (the 4GE1 named-case-study register + the
     per-skill fieldwork envelope; the WCH Edexcel-IAL chemistry register incl.
     the spec-code sub-register; the PRACTICAL-DEMONSTRATION register) plus
     the honest-drop detectors (NT boards incl. the AP/UPSC/Grade-12-SA/HSC/kids
     classes, guidance/advice noise, wide-audience classes).
Writes work/p26/<slug>_up.tsv, resolve.json, tabcounts.json, classify.json.

Usage: python3 p26_run.py resolve|enum|classify [slug ...]
"""
import json, os, re, subprocess, sys

YT_DLP = "/home/z/.venv/bin/yt-dlp" if os.path.exists("/home/z/.venv/bin/yt-dlp") else "yt-dlp"
WORK = "/home/z/my-project/work/p26"
POOLS = os.path.join(WORK, "p26_pools.json")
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
    "WCH IAL chemistry register": r"IAL\s*Chem|WCH1[1-6]|Edexcel\s*(IAL\s*)?Chem|Edexcel\s*Unit\s*[1-6]\s*Chem|A[-\s]?Level\s*Chem|AS\s*Chemistry|A2\s*Chem|GCE\s*A\s*Level\s*Chem|core\s*practical\s*\d+|Core\s*Practical",
    "WCH spec-code register": r"Chemistry\s*\d+\.\d+|Edexcel\s*Chemistry\s*\d+\.\d+",
    "4GE1 geography register": r"IGCSE\s*[Gg]eog|4GE1|GCSE\s*[Gg]eog|GCSE\s*Geog\b|Edexcel\s*[Gg]eograph|international\s*GCSE\s*[Gg]eograph",
    "4GE1 named-case-study register": r"Boscastle|Holderness|Katrina|Haiyan|Nargis|Kobe\s*(earth)?(quake)?|Haiti|Nepal\s*earth|Nyiragongo|St\s*Helens|Three\s*Gorges|Masdar|Curitiba|Freiburg|Dharavi|Kibera|Sahel|Green\s*Revolution|Cockermouth|North\s*Sea\s*Flood|Mount\s*St|Cyclone|Typhoon|Tsunami\s*Wall|Chambamontera|Jamaica\s*[Tt]ourism|SNWTP|Dorset\s*Coast|North\s*Norfolk",
    "demonstration register": r"demonstrat|experiment|\bpractical\b|test\s*tube|gas\s*syringe|flame\s*test|titration|burette|volumetric\s*flask|displacement\s*(reaction|of)|\bRequired\s*Practical\b|Liebig|condenser|reflux|distill",
    "GCSE/A-level chemistry (multi-board)": r"AQA.*Chem|OCR.*Chem|\bIB\s*Chem",
    "A-level chemistry (board-agnostic)": r"A[-\s]?Level\s*Chem|AS\s*Chemistry|A2\s*Chem",
    "NT boards": r"\bAP\b.*Geograph|AP\s*Human|AP\s*Chem|\bUPSC\b|\bIAS\b|Grade\s*1[012]\b|Gr\s*1[012]\b|HSC\b|\bNSC\b|NLSC|S\.4\b|\bIB\b|MYP|CBSE|NCERT|Maharashtra|class\s*(9|10|11|12)\b|WAEC|Junior\s*Cert|Leaving\s*Cert|MCAT|DAT\b|GRE\b|for\s*kids|kindergarten|elementary",
    "guidance/advice register": r"tips|tricks|how to (get|ace|study|write|score|pass)|ultimate guide|A\*/9|watch (this|before)|best (way|explanation)|grade 9|top marks|exam technique|full marks|get FULL MARKS|SUCCESS TIPS|HOW TO PASS",
    "session pattern": r"(M/J|O/N|F/M|May[/ ]?June|Oct[/ ]?(Nov)?|Feb[/ ]?March|January|October|June|November)\s*20\d\d|Paper\s*[1-6]\b|Specimen\s*Paper|past\s*paper",
    "CIE/CAIE board token": r"\bCIE\b|\bCAIE\b|\bCambridge\b|0620|9701",
    "Edexcel/Pearson board token": r"\bEdexcel\b|\bEdxcel\b|\bPearson\b|\bIAL\b|\bIAS\b|\bIA2\b|EDEXCEL",
    "mega-revision register": r"ALL OF|everything you need|whole of|entire|complete revision|all topics",
    "wide-audience explainer": r"Explained in \d+ Minutes|explained simply|in a nutshell|crash course|101 \||for Kids|animation",
    "lesson-coded register": r"Lesson\s*\d+|L\d+:|Lecture\s*\d+|\bL\d+\b|\d+[abc]\s*[-|]",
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
