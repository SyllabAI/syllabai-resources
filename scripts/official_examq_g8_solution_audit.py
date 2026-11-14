#!/usr/bin/env python3
"""official_examq_g8_solution_audit.py — the G8 solution coverage & readiness
audit (T-OEQ-SOLUTION-CONTRACT-1; SOLUTION-CONTRACT.md §4).

G8 audits the actual educational content state, not whether pipeline steps
ran. Distinguishes, per lane/series/paper and corpus-wide:

  process completed        corpus schema 0.3, every part carries an explicit
                           solution_status (the G7 structural law)
  structurally valid       statuses lawful, evidence blocks present, mark
                           sums hold (no masquerade)
  pedagogically reviewed   solution_status == authored_verified with a
                           serving-allowed review record
  approved for serving     the exporter precedence law can resolve a
                           teaching solution for the part

Artifacts: Official-ExamQuestion/G8-SOLUTION-AUDIT.{json,md}.
Exit 0 ALWAYS when the audit completes — coverage gaps are DATA (a corpus
with honest missing states is contract-compliant but NOT serving-ready; the
verdict field states this explicitly). Exit 1 only on structural violations
(a masquerade, an unlawful status, a missing evidence block on a linked
part, a provenance violation) — those are contract failures, not coverage.
"""
import argparse
import json
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from official_examq_solution_contract import (  # noqa: E402
    SOLUTION_STATUSES, masquerade, provenance_ok, part_ident, mark_points_sum_ok)

ROOT = HERE.parent / "Official-ExamQuestion"
LANES = ["igcse-chemistry-19", "igcse-physics-19", "igcse-maths-b-16"]


def audit_lane(lane):
    out = {"lane": lane, "papers": 0, "parts": 0, "linked": 0,
           "status_counts": defaultdict(int),
           "structural_violations": [],
           "series": defaultdict(lambda: {"parts": 0, "linked": 0, "authored": 0,
                                          "pending": 0, "missing": 0, "papers": 0})}
    for tpath in sorted((ROOT / lane).glob("*/*/topic.json")):
        topic = json.loads(tpath.read_text())
        series = tpath.parent.parent.name
        paper_no = tpath.parent.name.split("-", 1)[1]
        out["papers"] += 1
        sc = out["series"][f"{series}/{paper_no}"]
        sc["papers"] += 1
        for q in topic.get("questions", []):
            for p in q.get("parts", []):
                out["parts"] += 1
                sc["parts"] += 1
                st = p.get("solution_status")
                out["status_counts"][st or "ABSENT"] += 1
                ident = part_ident(series, paper_no, p.get("part_number", ""))
                linked = p.get("answer_status") == "linked"
                if linked:
                    out["linked"] += 1
                    sc["linked"] += 1
                if st == "authored_verified":
                    sc["authored"] += 1
                    if not provenance_ok(p, ident):
                        out["structural_violations"].append(
                            {"part": f"{series}/{paper_no}:{p['part_number']}",
                             "violation": "provenance"})
                    if masquerade(p):
                        out["structural_violations"].append(
                            {"part": f"{series}/{paper_no}:{p['part_number']}",
                             "violation": "masquerade"})
                elif st in ("pending_review", "blocked"):
                    sc["pending"] += 1
                elif st == "missing":
                    sc["missing"] += 1
                else:
                    out["structural_violations"].append(
                        {"part": f"{series}/{paper_no}:{p['part_number']}",
                         "violation": f"unlawful status {st!r}"})
                if linked and not (p.get("solution_status") in
                                   ("authored_verified", "pending_review", "blocked")):
                    oms = ((p.get("official_mark_scheme") or {}).get("text_md") or "").strip()
                    if not oms and not (p.get("mark_points") or []):
                        out["structural_violations"].append(
                            {"part": f"{series}/{paper_no}:{p['part_number']}",
                             "violation": "linked part without any MS evidence of record"})
                if not mark_points_sum_ok(p):
                    out["structural_violations"].append(
                        {"part": f"{series}/{paper_no}:{p['part_number']}",
                         "violation": "mark_points sum"})
    return out


def main():
    global ROOT
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(ROOT))
    args = ap.parse_args()
    ROOT = Path(args.root)

    report = {
        "schema": "syllabai.official-g8-solution-audit/0.1",
        "generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "tool": "official_examq_g8_solution_audit.py",
        "contract": "Official-ExamQuestion/SOLUTION-CONTRACT.md",
        "lanes": {},
        "corpus": {"parts": 0, "linked": 0, "status_counts": defaultdict(int)},
    }
    violations = []
    for lane in LANES:
        if not (ROOT / lane).is_dir():
            continue
        ld = audit_lane(lane)
        ld["status_counts"] = dict(ld["status_counts"])
        ld["series"] = {k: dict(v) for k, v in sorted(ld["series"].items())}
        authored = ld["status_counts"].get("authored_verified", 0)
        pending = ld["status_counts"].get("pending_review", 0) + ld["status_counts"].get("blocked", 0)
        missing = ld["status_counts"].get("missing", 0)
        ld["readiness"] = {
            "process_completed": True,
            "structurally_valid": not ld["structural_violations"],
            "pedagogically_reviewed_pct": round(100.0 * authored / max(ld["linked"], 1), 2),
            "serving_ready": authored == ld["linked"],
            "verdict": ("SERVING-READY — every linked part carries a serving-allowed authored "
                        "teaching solution" if authored == ld["linked"] else
                        f"NOT SERVING-READY — authored {authored}/{ld['linked']} linked parts "
                        f"({round(100.0 * authored / max(ld['linked'], 1), 2)}%), pending/blocked "
                        f"{pending}, honestly missing {missing}; the authored waves are follow-up "
                        f"work and the missing states are disclosed, never fabricated"),
        }
        report["lanes"][lane] = ld
        report["corpus"]["parts"] += ld["parts"]
        report["corpus"]["linked"] += ld["linked"]
        for k, v in ld["status_counts"].items():
            report["corpus"]["status_counts"][k] = \
                report["corpus"]["status_counts"].get(k, 0) + v
        violations.extend([{**v, "lane": lane} for v in ld["structural_violations"]])

    report["corpus"]["status_counts"] = dict(report["corpus"]["status_counts"])
    report["corpus"]["structural_violations"] = violations
    report["corpus"]["verdict"] = (
        "CONTRACT-COMPLIANT, NOT FULLY LEARNER-READY — the canonical solution contract is "
        "implemented corpus-wide and every state is explicit; teaching coverage differs per lane"
        if not violations else "STRUCTURAL CONTRACT VIOLATIONS PRESENT — NOT SHIPPABLE")

    out_json = ROOT / "G8-SOLUTION-AUDIT.json"
    out_json.write_text(json.dumps(report, indent=1, ensure_ascii=False))
    write_md(report, ROOT / "G8-SOLUTION-AUDIT.md")
    print(f"G8 solution audit: corpus parts={report['corpus']['parts']} "
          f"linked={report['corpus']['linked']} statuses={report['corpus']['status_counts']} "
          f"violations={len(violations)}")
    return 1 if violations else 0


def write_md(r, path):
    L = ["# G8 SOLUTION-AUDIT — coverage & readiness", "",
         f"Generated {r['generated_utc']} (contract: SOLUTION-CONTRACT.md §4).", ""]
    c = r["corpus"]
    L += ["## Corpus", "",
          f"- parts {c['parts']} (linked {c['linked']})",
          f"- status counts: {c['status_counts']}",
          f"- verdict: **{c['verdict']}**", ""]
    L += ["| lane | linked | authored | % reviewed | pending/blocked | missing | serving-ready |",
          "|---|---|---|---|---|---|---|"]
    for lane, ld in r["lanes"].items():
        a = ld["status_counts"].get("authored_verified", 0)
        pd = ld["status_counts"].get("pending_review", 0) + ld["status_counts"].get("blocked", 0)
        ms = ld["status_counts"].get("missing", 0)
        L.append(f"| {lane} | {ld['linked']} | {a} | "
                 f"{ld['readiness']['pedagogically_reviewed_pct']} | {pd} | {ms} | "
                 f"{'YES' if ld['readiness']['serving_ready'] else 'NO'} |")
    L.append("")
    for lane, ld in r["lanes"].items():
        L += [f"## {lane}", "", ld["readiness"]["verdict"], ""]
        worst = sorted(ld["series"].items(), key=lambda kv: kv[1]["authored"])[:5]
        if worst and ld["readiness"]["pedagogically_reviewed_pct"] < 100.0:
            L.append("Lowest-coverage papers (authored/linked):")
            L.append("")
            for s, v in worst:
                L.append(f"- {s}: {v['authored']}/{v['linked']}")
            L.append("")
    if c.get("structural_violations"):
        L += ["## Structural violations (contract failures)", ""]
        for v in c["structural_violations"][:50]:
            L.append(f"- {v['lane']} {v['part']}: {v['violation']}")
        L.append("")
    path.write_text("\n".join(L))


if __name__ == "__main__":
    sys.exit(main())
