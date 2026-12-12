#!/usr/bin/env python3
"""P27 discovery sweep: targeted YouTube search over the POST-P26 corpus residual,
scoped by the owner's "Proceed" (2026-12-12, the next lane after the P26 closeout)
— the P27 residual wave, the HONEST-LADDER TIER of record (the P26 closeout's
named next-lane candidates):
  igcse-maths-a-18-foundation (4MA1-F, 86 left — NEVER directly swept; only the
      P24 4MA1-H inherit cascade touched it),
  igcse-maths-a-18-higher (4MA1-H, 83 left — the honest-ladder remainder,
      re-adjudicable only with a terminology/section map of record),
  igcse-ict-17 (4IT1, 87 left — the P24 chapter register carried 2 binds).
256 of the 1,890 residual points (13.5%).

Angle classes of record for this sweep (the FRESH-ANGLE claim, machine-checked):
(1) the MATHS TRANSFORMATION-TYPE register — the P24 wave ran ONE generic
    transformation query ("describing single transformation"); no prior sweep
    ran the per-type qualifier queries (rotation-about-a-centre / mirror-line
    reflection / column-vector translation / scale-factor enlargement incl.
    the negative-scale-factor face and the clockwise/anticlockwise convention)
    — the 5.2A..M block is 12 points on EACH maths course (24 of the 169);
(2) the NUMBER-REGISTER supply class at the US-terminology bridge (reciprocal/
    scientific notation/ordering-fractions/place-value — the US channels carry
    the UK 1.x points under different names; the P24 law "the US-terminology
    remainder binds only where the tokens agree" gets its NAMED MAP this lane);
(3) the ALGEBRA/GRAPHS/STATS registers at the exact deficit points (factorising,
    quadratic equations/inequalities, term-to-term sequences, midpoint,
    gradient-from-two-points, histograms, cumulative frequency, grouped mean,
    expected frequency, Venn probability, function notation, graph
    transformations, differentiation, vector basics);
(4) the ICT EXPLAINER register (the second 4IT1 angle — "what is X" / "X
    explained" supply classes: pharming, data protection, copyright, working
    from home, employment impact, contactless payments, cookies, cloud storage,
    Wi-Fi vs Bluetooth, RAM vs ROM, flash memory, input devices, digital divide,
    online communities, mail merge, serif/sans-serif, proofreading, data vs
    information) — the P24 4IT1 sweeps ran the chapter/lesson registers; the
    explainer channel class was never hunted.

All query strings are NEW relative to the ELEVEN prior caches (P15..P26, 662
prior strings) — machine-checked in-script (the all-new law). Dedupe vs (a) all
inventoried channels (inventory/channels/*-uploads.json — includes the P22 x21 +
P23 x15 + P24 x23 + P25 x26 + P26 x36 pools), (b) the committed sweep caches
P15 231 / P17 292 / P18 299 / P19 389 / P20 476 / P21 110 / P26 62 + the
work-local P22 96 / P23 118 / P24 246 / P25 26 sentinels: flagged, re-proposable
WITH disclosure, nothing silently dropped. Cache-resumable: results append to
work/p27/sweep.json.

Usage: python3 p27_sweep.py [cluster ...]
"""
import json, os, subprocess, sys, glob

WORK = "/home/z/my-project/work/p27"
RES = "/home/z/my-project/repos/syllabai-resources"
HUB = "/home/z/my-project/repos/syllabai-v2-fresh"
os.makedirs(WORK, exist_ok=True)

QUERIES = {
    # ---- 4MA1-F/H: the transformation-type register (per-type qualifier queries — never swept)
    "maths-transformations": [
        "rotation about a centre gcse maths lesson",
        "rotate a shape through an angle gcse maths lesson",
        "reflection mirror line gcse maths lesson",
        "construct a mirror line reflection gcse maths lesson",
        "translation by a column vector gcse maths lesson",
        "translate a shape distance and direction gcse maths lesson",
        "enlargement from a centre scale factor gcse maths lesson",
        "enlargement negative scale factor gcse maths lesson",
        "describe the single transformation gcse maths rotation reflection translation",
        "invariant points under transformation gcse maths lesson",
        "clockwise anticlockwise rotation positive negative angle maths lesson",
        "transformations gcse maths rotation reflection translation enlargement lesson",
    ],
    # ---- 4MA1-F (+H): the number registers incl. the US-terminology bridge supply
    "maths-number-registers": [
        "reverse percentages gcse maths lesson",
        "compound interest and depreciation gcse maths lesson",
        "upper and lower bounds gcse maths lesson",
        "standard form gcse maths lesson",
        "scientific notation maths lesson standard form",
        "rounding to significant figures gcse maths lesson",
        "rounding to decimal places maths lesson",
        "ordering fractions with different denominators maths lesson",
        "fraction of a quantity maths lesson",
        "converting between fractions decimals and percentages maths lesson",
        "reciprocal of a fraction maths lesson",
        "negative numbers real life contexts maths lesson",
        "dividing a quantity in a given ratio gcse maths lesson",
        "direct and inverse proportion gcse maths lesson",
        "surds simplifying gcse maths lesson",
        "using a scientific calculator gcse maths lesson",
    ],
    # ---- 4MA1-F/H: the algebra / graphs / statistics registers at the deficit points
    "maths-algebra-graphs-stats": [
        "factorising quadratic expressions gcse maths lesson",
        "solving quadratic equations by factorising gcse maths lesson",
        "quadratic inequalities gcse maths lesson",
        "linear inequalities shading regions gcse maths lesson",
        "term to term rule sequences gcse maths lesson",
        "nth term of a linear sequence gcse maths lesson",
        "midpoint of a line segment gcse maths lesson",
        "gradient of a straight line from two points gcse maths lesson",
        "plotting quadratic graphs gcse maths lesson",
        "histograms gcse maths lesson",
        "cumulative frequency diagrams gcse maths lesson",
        "mean from grouped data gcse maths lesson",
        "expected frequency probability gcse maths lesson",
        "venn diagram probability problems gcse maths lesson",
        "function notation f(x) gcse maths lesson",
        "transformations of graphs gcse maths lesson",
        "differentiation powers of x gcse maths lesson",
        "introduction to vectors gcse maths lesson",
        "adding and subtracting vectors gcse maths lesson",
    ],
    # ---- 4IT1: the explainer register (the never-hunted supply class)
    "ict-explainer-register": [
        "pharming attack explained",
        "data protection act explained ict lesson",
        "copyright law digital content explained lesson",
        "working from home advantages and disadvantages ict lesson",
        "impact of ict on employment lesson",
        "contactless payments explained",
        "how cookies work online tracking explained",
        "cloud storage vs local storage explained lesson",
        "wifi vs bluetooth difference explained",
        "ram vs rom explained gcse",
        "flash memory explained lesson",
        "input devices explained gcse ict lesson",
        "what is the digital divide explained",
        "online communities advantages disadvantages ict lesson",
        "mail merge word database tutorial",
        "serif and sans serif fonts design lesson",
        "proofreading and checking documents lesson",
        "data and information difference gcse ict lesson",
    ],
}

# legacy pools of record excluded by title (inventory files carry no channelId):
# Amoeba Sisters / Cognito / Doodle Science / Freesciencelessons / Malmesbury
# + Exam Essentials (P2F pool of record — the P15 exclusion of record)
EXCLUSIONS = {
    "UC4qJbWvplEpYsKdc5X1hd9w": "p2f-pool-of-record-excluded",
}
LEGACY_TITLES = {
    "amoeba sisters", "cognito", "doodle science", "freesciencelessons",
    "malmesbury education", "exam essentials",
}


def _norm(t):
    import re as _re
    return _re.sub(r"[^a-z0-9]", "", (t or "").lower())


def prior_query_strings():
    """All query strings from the ELEVEN prior caches (the all-new law)."""
    prior = set()
    for tag in ("p15", "p17", "p18", "p19", "p20", "p21", "p26"):
        path = os.path.join(RES, "Videos", "scripts", tag, "sweep.json")
        d = json.load(open(path))
        for k in d["queries"]:
            prior.add(k.split("::", 1)[1].strip().lower())
    for tag in ("p22", "p23", "p24", "p25"):  # the P22..P25 caches are work-local of record
        path = f"/home/z/my-project/work/{tag}/sweep.json"
        d = json.load(open(path))
        for k in d["queries"]:
            prior.add(k.split("::", 1)[1].strip().lower())
    return prior


def known_ucs():
    """UC -> name map PLUS title -> name map for legacy inventories w/o channelId."""
    ucs, titles = {}, {}
    for f in glob.glob(RES + "/Videos/inventory/channels/*-uploads.json"):
        name = os.path.basename(f).replace("-uploads.json", "")
        d = json.load(open(f))
        cid = d.get("channelId")
        t = d.get("channelTitle") or d.get("channel") or ""
        if isinstance(t, str) and t.startswith("http"):
            t = t.rstrip("/").rsplit("@", 1)[-1].replace("/videos", "").replace("-", " ")
        if cid:
            ucs[cid] = name
        if _norm(t):
            titles[_norm(t)] = name
    # committed sweep caches of record as sentinels (deterministic, any sandbox)
    for prior_path, tag in (
            (RES + "/Videos/scripts/p15/sweep.json", "p15-swept-uninventoried"),
            (RES + "/Videos/scripts/p17/sweep.json", "p17-swept-uninventoried"),
            (RES + "/Videos/scripts/p18/sweep.json", "p18-swept-uninventoried"),
            (RES + "/Videos/scripts/p19/sweep.json", "p19-swept-uninventoried"),
            (RES + "/Videos/scripts/p20/sweep.json", "p20-swept-uninventoried"),
            (RES + "/Videos/scripts/p21/sweep.json", "p21-swept-uninventoried"),
            (RES + "/Videos/scripts/p26/sweep.json", "p26-swept-uninventoried"),
            ("/home/z/my-project/work/p22/sweep.json", "p22-swept-uninventoried"),
            ("/home/z/my-project/work/p23/sweep.json", "p23-swept-uninventoried"),
            ("/home/z/my-project/work/p24/sweep.json", "p24-swept-uninventoried"),
            ("/home/z/my-project/work/p25/sweep.json", "p25-swept-uninventoried")):
        if os.path.exists(prior_path):
            prior = json.load(open(prior_path))
            for cid in prior.get("channels", {}):
                ucs.setdefault(cid, tag)
    return ucs, titles


def known_as(cid, name, ucs, titles):
    if cid in EXCLUSIONS:
        return EXCLUSIONS[cid]
    if cid in ucs:
        return ucs[cid]
    n = _norm(name)
    for lt in LEGACY_TITLES:
        if n and (n == _norm(lt) or n.startswith(_norm(lt))):
            return titles.get(_norm(lt), lt + " (legacy pool of record)")
    return None


def search(q, n=15):
    try:
        p = subprocess.run(["/home/z/.venv/bin/yt-dlp", "--flat-playlist", "--no-warnings", "-i",
                            "--print", "%(channel_id)s\t%(channel)s\t%(title)s",
                            f"ytsearch{n}:{q}"],
                           capture_output=True, text=True, timeout=150)
    except subprocess.TimeoutExpired:
        return []
    rows = []
    for l in (p.stdout or "").splitlines():
        if "\t" in l:
            parts = l.split("\t", 2)
        else:
            continue
        if len(parts) == 3 and parts[0].startswith("UC"):
            rows.append({"channelId": parts[0], "channel": parts[1], "title": parts[2]})
    return rows


def main():
    clusters = sys.argv[1:] or list(QUERIES)
    prior = prior_query_strings()
    coll = [q for c in clusters for q in QUERIES[c] if q.strip().lower() in prior]
    if coll:
        print("ALL-NEW LAW VIOLATION — these strings exist in a prior cache:")
        for q in coll:
            print("  !", q)
        sys.exit(1)
    nq = sum(len(QUERIES[c]) for c in clusters)
    print(f"all-new law PASS: {nq} queries, 0 collisions vs {len(prior)} prior strings")

    sweep_path = os.path.join(WORK, "sweep.json")
    sweep = json.load(open(sweep_path)) if os.path.exists(sweep_path) else {"queries": {}, "channels": {}}
    ucs, titles = known_ucs()
    refreshed = 0
    for cid, v in sweep["channels"].items():
        ka = known_as(cid, v.get("channel", ""), ucs, titles)
        if ka != v.get("knownAs"):
            v["knownAs"] = ka
            refreshed += 1
    if refreshed:
        print(f"knownAs refreshed on {refreshed} cached entries")

    for c in clusters:
        for q in QUERIES[c]:
            key = f"{c}::{q}"
            if key in sweep["queries"]:
                print(f"cached: {key}")
                continue
            res = search(q)
            sweep["queries"][key] = {"n": len(res)}
            for r in res:
                cid = r["channelId"]
                ch = sweep["channels"].setdefault(
                    cid, {"channel": r["channel"], "knownAs": known_as(cid, r["channel"], ucs, titles),
                          "hits": {}, "new": True})
                ch["hits"].setdefault(key, []).append(r["title"])
            print(f"{len(res):2d}  {key}")

    json.dump(sweep, open(sweep_path, "w"), indent=1)
    open(sweep_path, "a").write("\n")

    new = {cid: v for cid, v in sweep["channels"].items() if not v.get("knownAs")}
    print(f"\nchannels: {len(sweep['channels'])} total, {len(new)} truly new (the rest known/sentinel)")
    for cid, v in sorted(new.items(), key=lambda kv: -sum(len(x) for x in kv[1]["hits"].values()))[:40]:
        nh = sum(len(x) for x in v["hits"].values())
        print(f"  NEW {nh:3d} hits  {v['channel'][:60]}")


if __name__ == "__main__":
    main()
