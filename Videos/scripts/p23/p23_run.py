#!/usr/bin/env python3
"""P23 gap-profile lane: resolve (identity gate) + enumerate (uploads playlist) + classify.

Per pool in p23_pools.json:
  1. resolve: UC verify via page-identity gate (externalId + og:title must agree)
  2. enumerate: yt-dlp flat over UU<id> uploads playlist, cap 15000, TSV rows
  3. classify: textual register families over titles — the P14/P20/P21/P22 shape scoped to
     the owner-named P23 registers (english/humanities: the lit-21 set-text register,
     the 8021 GP register, the 8291 EM register + the 0680/5014 EM duals) plus the
     honest-drop detectors (NT boards, UK-GCSE-only registers, guidance/advice noise,
     wide-audience classes).
Writes work/p23/<slug>_up.tsv, resolve.json, tabcounts.json, classify.json.

Usage: python3 p23_run.py resolve|enum|classify [slug ...]
"""
import json, os, re, subprocess, sys

WORK = "/home/z/my-project/work/p23"
HERE = os.path.dirname(os.path.abspath(__file__))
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
    "0475 lit register": r"\b0475\b|\b0992\b|IGCSE\s*(English\s*)?Lit(erature)?\b|Literature\s*\(?English\)?|Songs of Ourselves|Stories of Ourselves|CIE\s*Literature|Cambridge\s*Literature|IGCSE\s*Lit\b",
    "8021 GP register": r"\b8021\b|General\s*Paper\b|AICE\s*GP\b|\bGP\s*(Paper|essay|papers)\b|English\s*General\s*Paper",
    "8291 EM register": r"\b8291\b|Environmental\s*Management|AICE\s*EM\b|AS\s*Env(ironmental)?",
    "0680/5014 EM dual": r"\b0680\b|\b5014\b",
    "UK-GCSE English register": r"AQA\s*English|Edexcel\s*English|GCSE\s*English|Power\s*and\s*Conflict|Unseen\s*Poetry|A[-\s]?[Ll]evel\s*English|English\s*Language\s*Paper",
    "AICE US register": r"\bAICE\b",
    "NT AQA/OCR/IB": r"\bAQA\b|\bOCR\b|\bIB\b|MYP|CBSE|NCERT|Junior\s*Cert|Leaving\s*Cert|\bAP\b|\bSAT\b|GCSE\s*Computer\s*Science|\b4CP0\b|\b2210\b|\bIELTS\b|\bTOEFL\b",
    "guidance/advice register": r"tips|tricks|how to (get|ace|study|write|score)|ultimate guide|A\*/9|watch (this|before)|best (way|explanation)|resources and more|grade 9|top marks|exam technique",
    "session pattern": r"(M/J|O/N|F/M|May[/ ]?June|Oct[/ ]?(Nov)?|Feb[/ ]?March|January|October|June|November)\s*20\d\d|Paper\s*[1-6]\b|Specimen\s*Paper|past\s*paper",
    "CIE/CAIE board token": r"\bCIE\b|\bCAIE\b|\bCambridge\b",
    "Edexcel/Pearson board token": r"\bEdexcel\b|\bPearson\b|\bIAL\b|\bIAS\b|\bIA2\b",
    "essay/analysis register": r"analysis|essay|paragraph|quote|theme|character|chapter summary|plot summary|annotat|close reading|critical",
}


def classify_titles(titles):
    out = {k: 0 for k in FAMILIES}
    for t in titles:
        for k, rx in FAMILIES.items():
            if re.search(rx, t, re.IGNORECASE):
                out[k] += 1
    return out


def cmd_resolve(slugs):
    pools = json.load(open(os.path.join(HERE, "p23_pools.json")))["pools"]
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
            p = run(["yt-dlp", "--flat-playlist", "--playlist-items", "1-15000", "-i", "--no-warnings",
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
