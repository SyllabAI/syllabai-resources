#!/usr/bin/env python3
"""official_examq_solution_census.py — the S5 corpus solution census (Stage A of
the solution-contract work, T-OEQ-SOLUTION-CONTRACT-1).

Classifies every question part of every landed topic.json into the canonical
solution classes mandated by the solution-contract audit brief:

  syllabai_authored_verified  solution_md carries explicit SyllabAI authorship
                              provenance whose review state is serving-allowed
  official_ms_verbatim        solution_md is the official mark-scheme block
                              (>= 0.95 5-gram overlap with the part's MS
                              evidence text) and NO authorship provenance
  official_ms_adapted         adapted MS content presented as the teaching
                              solution (0.60..0.95 overlap, no provenance, or
                              a disclosed solution_md edit without authorship)
  generated_unreviewed        generation provenance present but review status
                              is missing/not serving-allowed
  missing                     no solution_md at all (for linked parts; scored
                              separately for unmatched parts)
  ambiguous_provenance        non-MS content (< 0.60 overlap) with no
                              authorship provenance — could be authored but
                              nothing on record proves it
  other_noncompliant          anything the classifier cannot defensibly place

Authorship is NEVER inferred from edit_status or from mere presence in a
ledger file: a record counts as authored only when an explicit provenance
object (or, at the serving layer, a reviewed authored-r0 enrichment entry
whose review state the exporter law accepts) backs it.

The census is read-only: it never writes to topic.json. It reports BOTH layers:

  corpus layer    what topic.json stores (schema 0.2 today: solution_md is the
                  verbatim MS block by the converter's build law)
  serving layer   what the hub exporters actually serve (authored-r0
                  enrichment override else MS-derived)

Usage:
  python3 scripts/official_examq_solution_census.py --root Official-ExamQuestion \
      [--out census/SOLUTION-CENSUS.json] [--md census/SOLUTION-CENSUS.md]
Exit 0 always (a census is a census — noncompliance is DATA, not failure).
"""
import argparse
import json
import re
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

CLASSES = [
    "syllabai_authored_verified",
    "official_ms_verbatim",
    "official_ms_adapted",
    "generated_unreviewed",
    "missing",
    "ambiguous_provenance",
    "other_noncompliant",
]

SERVING_ALLOWED_REVIEW = {"authored-r0"}  # the exporter's F-W20-3 law


def norm(s):
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9\s]", " ", (s or "").lower())).strip()


def ngrams(text, n=5):
    toks = norm(text).split()
    return set(tuple(toks[i:i + n]) for i in range(len(toks) - n + 1))


def overlap(a, b):
    """containment of a's 5-grams in b's 5-grams (0.0..1.0; empty a -> 0.0)."""
    ga = ngrams(a)
    if not ga:
        return 0.0
    gb = ngrams(b)
    return sum(1 for g in ga if g in gb) / len(ga)


def part_slug(pn):
    return pn.replace("(", "-").replace(")", "")


MARK_CODE_RE = re.compile(
    r"^\s*(?:[MCA]\d{1,2}|MP\d+|B\d{1,2}|\(\d\)|\d{1,2}\s*mark(?:s)?|award|allow|reject|"
    r"condone|ignore|ECF|max \d{1,2})\b[.:\s]*", re.IGNORECASE)


def strip_mark_codes(text):
    """Remove per-line leading mark-scheme furniture (M1/M2/(1)/'1 mark'/...)
    so the overlap measures CONTENT, not marker-row formatting."""
    out = []
    for ln in (text or "").splitlines():
        prev = None
        while prev != ln:
            prev = ln
            ln = MARK_CODE_RE.sub("", ln, count=1)
        out.append(ln)
    return "\n".join(out)


def ms_evidence_text(p):
    """The official MS text of record for a part, as the corpus holds it today:
    the verbatim mark_points (which the converter derives from the same MS
    entry block as the old solution_md)."""
    return "\n".join((mp.get("text_md") or "") for mp in (p.get("mark_points") or []))


def classify_part(p, enrich_entry):
    """Return (corpus_class, serving_class, detail)."""
    sol = (p.get("solution_md") or "").strip()
    prov = p.get("solution_provenance")
    status = p.get("solution_status")
    linked = p.get("answer_status") == "linked"
    detail = {}

    # ---- serving layer (what the exporter serves for this part) ----------
    if enrich_entry and enrich_entry.get("review") in SERVING_ALLOWED_REVIEW \
            and enrich_entry.get("solutionMd"):
        serving_class = "syllabai_authored_verified"
        serving_src = "enrichment-ledger:authored-r0"
    elif sol:
        serving_class = "official_ms_verbatim" if not prov else None
        serving_src = "corpus:solution_md"
    else:
        serving_class = "missing"
        serving_src = None

    # ---- corpus layer ----------------------------------------------------
    if prov or status:
        # an explicit record exists — trust it only if it is complete
        authorship = (prov or {}).get("authorship")
        review = (prov or {}).get("review_status") or status
        if authorship == "syllabai" and review in SERVING_ALLOWED_REVIEW and sol:
            corpus_class = "syllabai_authored_verified"
        elif authorship and (not review or review not in SERVING_ALLOWED_REVIEW):
            corpus_class = "generated_unreviewed"
        elif sol:
            corpus_class = "other_noncompliant"
        else:
            corpus_class = "missing"
        detail["declared_status"] = status or (prov or {}).get("review_status")
    elif not sol:
        corpus_class = "missing"
    else:
        ov = overlap(strip_mark_codes(sol), strip_mark_codes(ms_evidence_text(p)))
        detail["ms_overlap"] = round(ov, 4)
        disclosed_edit = any(
            e.get("field") == "solution_md"
            for e in (p.get("edits") or p.get("value_trace") or [])
            if isinstance(e, dict))
        if ov >= 0.95:
            corpus_class = "official_ms_verbatim"
        elif ov >= 0.60:
            corpus_class = "official_ms_adapted"
        elif disclosed_edit:
            corpus_class = "official_ms_adapted"
            detail["disclosed_solution_edit"] = True
        else:
            corpus_class = "ambiguous_provenance"

    if not linked and not sol:
        corpus_class = "missing"  # unmatched parts are a separate census line
    return corpus_class, serving_class, detail


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="Official-ExamQuestion")
    ap.add_argument("--out", default=None)
    ap.add_argument("--md", default=None)
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args()
    root = Path(args.root)

    enrich_path = root / "SOLUTION-ENRICH.json"
    enrich = {}
    if enrich_path.exists():
        enrich = json.loads(enrich_path.read_text()).get("entries", {})

    lanes = ["igcse-chemistry-19", "igcse-physics-19", "igcse-maths-b-16"]
    census = {
        "schema": "syllabai.official-solution-census/0.1",
        "generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "tool": "official_examq_solution_census.py",
        "root": str(root),
        "enrichment_ledger": {
            "path": str(enrich_path),
            "exists": enrich_path.exists(),
            "entries": len(enrich),
        },
        "classes": CLASSES,
        "lanes": {},
        "totals": {c: 0 for c in CLASSES},
        "totals_serving": {},
        "grand": {"parts": 0, "linked": 0, "unmatched": 0, "papers": 0},
    }

    for lane in lanes:
        lane_dir = root / lane
        if not lane_dir.is_dir():
            census["lanes"][lane] = {"exists": False}
            continue
        lane_data = {"series": {}, "totals": {c: 0 for c in CLASSES},
                     "totals_serving": defaultdict(int),
                     "linked": 0, "unmatched": 0, "papers": 0}
        for series_dir in sorted(p for p in lane_dir.iterdir() if p.is_dir()):
            for paper_dir in sorted(p for p in series_dir.iterdir() if p.is_dir()):
                tpath = paper_dir / "topic.json"
                if not tpath.exists():
                    continue
                topic = json.loads(tpath.read_text())
                series = paper_dir.parent.name
                paper = paper_dir.name
                # the enrichment ledger and exporter key the PAPER NUMBER
                # ("1C", "01R") — the dir name carries the course prefix
                # ("4CH1-1C"); strip it (exporter part_slug law).
                paper_no = paper.split("-", 1)[1] if "-" in paper else paper
                lane_data["papers"] += 1
                census["grand"]["papers"] += 1
                skey = f"{series}/{paper}"
                series_cell = lane_data["series"].setdefault(
                    skey, {"totals": defaultdict(int), "parts": 0,
                           "linked": 0, "unmatched": 0,
                           "serving_authored": 0})
                for q in topic.get("questions", []):
                    for p in q.get("parts", []):
                        key = f"{series}-{paper_no}:{part_slug(p.get('part_number', ''))}"
                        entry = enrich.get(key)
                        cc, sc, det = classify_part(p, entry)
                        linked = p.get("answer_status") == "linked"
                        rec = {
                            "part": f"{skey}:{p.get('part_number')}",
                            "corpus_class": cc,
                            "serving_class": sc,
                            "answer_status": p.get("answer_status"),
                            "edit_status": p.get("edit_status"),
                            "solution_status": p.get("solution_status"),
                            "solution_provenance": bool(p.get("solution_provenance")),
                            "enrichment_entry": bool(entry),
                            "marks": p.get("marks"),
                            "ms_overlap": det.get("ms_overlap"),
                        }
                        if cc == "ambiguous_provenance" or cc == "other_noncompliant":
                            census.setdefault("flagged", []).append(rec)
                        series_cell["totals"][cc] += 1
                        series_cell["parts"] += 1
                        if linked:
                            series_cell["linked"] += 1
                            lane_data["linked"] += 1
                            census["grand"]["linked"] += 1
                        else:
                            series_cell["unmatched"] += 1
                            lane_data["unmatched"] += 1
                            census["grand"]["unmatched"] += 1
                        if sc == "syllabai_authored_verified":
                            series_cell["serving_authored"] += 1
                            lane_data["totals_serving"]["authored"] = \
                                lane_data["totals_serving"].get("authored", 0) + 1
                        elif sc == "missing":
                            lane_data["totals_serving"]["missing_serving"] = \
                                lane_data["totals_serving"].get("missing_serving", 0) + 1
                        else:
                            lane_data["totals_serving"]["ms_derived_serving"] = \
                                lane_data["totals_serving"].get("ms_derived_serving", 0) + 1
                        lane_data["totals"][cc] += 1
                        census["totals"][cc] += 1
                        census["grand"]["parts"] += 1
        census["lanes"][lane] = lane_data

    # percentages
    gp = census["grand"]["parts"] or 1
    census["totals_pct"] = {c: round(100.0 * v / gp, 2)
                            for c, v in census["totals"].items()}
    for lane, ld in census["lanes"].items():
        if not ld.get("series") and ld.get("exists") is False:
            continue
        lp = (ld.get("linked") or 0)
        ld["linked_pct"] = {
            c: round(100.0 * ld["totals"][c] / lp, 2) if lp else 0.0
            for c in CLASSES}

    out = json.dumps(census, indent=2, default=dict)
    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(out)
    if args.md:
        write_md(census, Path(args.md))
    if not args.quiet:
        print(out)
    return 0


def write_md(c, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    L = []
    L.append("# SOLUTION-CENSUS — corpus solution classification (S5)")
    L.append("")
    L.append(f"Generated {c['generated_utc']} by `{c['tool']}` (read-only census).")
    L.append("")
    L.append(f"- Parts total: **{c['grand']['parts']}** "
             f"(linked {c['grand']['linked']}, unmatched {c['grand']['unmatched']})")
    L.append(f"- Enrichment ledger: {c['enrichment_ledger']['entries']} entries "
             f"(exists={c['enrichment_ledger']['exists']})")
    L.append("")
    L.append("## Corpus-layer totals")
    L.append("")
    L.append("| class | parts | % |")
    L.append("|---|---|---|")
    for cls in CLASSES:
        L.append(f"| {cls} | {c['totals'][cls]} | {c['totals_pct'][cls]} |")
    L.append("")
    L.append("## Serving layer (what the exporters serve today)")
    L.append("")
    L.append("| lane | authored served | MS-derived served | missing serving |")
    L.append("|---|---|---|---|")
    for lane, ld in c["lanes"].items():
        if ld.get("exists") is False:
            continue
        ts = ld.get("totals_serving", {})
        L.append(f"| {lane} | {ts.get('authored', 0)} | "
                 f"{ts.get('ms_derived_serving', 0)} | "
                 f"{ts.get('missing_serving', 0)} |")
    L.append("")
    L.append("## Per-lane corpus classes (linked parts)")
    L.append("")
    for lane, ld in c["lanes"].items():
        if ld.get("exists") is False:
            continue
        L.append(f"### {lane} — papers {ld.get('papers')}, linked {ld.get('linked')}, "
                 f"unmatched {ld.get('unmatched')}")
        L.append("")
        L.append("| class | parts | % of linked |")
        L.append("|---|---|---|")
        for cls in CLASSES:
            L.append(f"| {cls} | {ld['totals'][cls]} | "
                     f"{ld['linked_pct'][cls]} |")
        L.append("")
    flagged = c.get("flagged") or []
    if flagged:
        L.append("## Flagged records (ambiguous / other_noncompliant)")
        L.append("")
        for r in flagged[:200]:
            L.append(f"- {r['part']}: {r['corpus_class']} "
                     f"(ms_overlap={r.get('ms_overlap')})")
        if len(flagged) > 200:
            L.append(f"- … and {len(flagged) - 200} more (see JSON)")
        L.append("")
    path.write_text("\n".join(L))


if __name__ == "__main__":
    sys.exit(main())
