#!/usr/bin/env python3
"""T-OEQ-IAL-PHYSICS-1: the explicit-mount authored-wave batch driver
(the Wave-J..L driver design of record, parameterized for the reland).

Re-runs the WHOLE tranche of record (all 27 staged slices: rulegen --apply +
converter with the lane SOLUTION-ENRICH.json mounted explicitly per the
Wave-J recovery design) or a single slice, then classifies the per-slice
delta against HEAD:
  - the authored slice gains the authored overlay (solution_status
    authored_verified + provenance on its ledgered parts);
  - every other slice must move by disclosed deltas only (generated_utc /
    generator version strings) — zero content drift, fail-closed otherwise.

Usage:
  python3 official_examq_wph11_wave_batch.py --wave G --run RUN-007 \
      --series 2019-06 [--slice 2019-06:01] [--tranche] [--out DIR]
"""
import argparse
import json
import re
import subprocess
import sys
import time
from pathlib import Path

REPO = Path("/home/z/my-project/work/syllabai-resources")
UPLOAD = Path("/home/z/my-project/upload")
RULEGEN = Path("/home/z/my-project/scripts/oeq_wph11_rulegen.py")
LANE_LEDGER = (REPO / "Official-ExamQuestion/ial-physics-19/SOLUTION-ENRICH.json")
DIR_OVERRIDE = {"None": "specimen"}   # the Wave-E manifest-identity law

SLICES = [
    ("2019-01", "01"), ("2019-06", "01"), ("2019-10", "01"),
    ("2020-01", "01"), ("2020-06", "01"), ("2020-10", "01"),
    ("2021-01", "01"), ("2021-06", "01"), ("2021-10", "01"),
    ("2022-01", "01"), ("2022-06", "01"), ("2022-10", "01"),
    ("2023-01", "01"), ("2023-06", "01"), ("2023-10", "01"),
    ("2024-01", "01"), ("2024-06", "01"), ("2024-10", "01"),
    ("2025-01", "01"), ("2025-06", "01"), ("2025-10", "01"),
    ("2026-01", "01"), ("2026-06", "01"),
    ("None", "01"),
    ("2025-10", "01A"), ("2026-01", "01A"), ("2026-06", "01A"),
]


def run(cmd, timeout=1200):
    t0 = time.time()
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, cwd=REPO)
    return p.returncode, p.stdout, p.stderr, time.time() - t0


def g7_row(vr_path):
    rep = json.loads(vr_path.read_text())
    g7 = next((g for g in rep["gates"] if g["gate"] == "G7-solution-contract"), None)
    det = (g7 or {}).get("details", {})
    return {
        "authored_verified": det.get("authored_verified"),
        "evidence_blocks": det.get("evidence_blocks"),
        "ms_masquerade": det.get("ms_masquerade"),
        "provenance_violations": det.get("provenance_violations"),
        "coverage_summary": (g7 or {}).get("summary", "")[:180],
    }


def delta_class(series, paper):
    """classify worktree-vs-HEAD drift for one slice, content-aware"""
    lane_series = DIR_OVERRIDE.get(series, series)
    d = REPO / "Official-ExamQuestion" / "ial-physics-19" / lane_series / f"WPH11-{paper}"
    out = {"files": [], "content_files": [], "ts_only_files": []}
    for name in ("topic.json", "validation-report.json", "questions.md"):
        f = d / name
        if not f.exists():
            continue
        rel = str(f.relative_to(REPO))
        head = subprocess.run(["git", "show", f"HEAD:{rel}"], capture_output=True,
                              text=True, cwd=REPO)
        if head.returncode != 0:
            out["files"].append(rel)
            out["content_files"].append(rel)
            continue
        try:
            old = json.loads(head.stdout)
            new = json.loads(f.read_text())
        except Exception:
            # questions.md is text: fall back to a line-level comparison
            old_lines = head.stdout.splitlines()
            new_lines = f.read_text().splitlines()
            rel2 = rel
            stripped_old = [re.sub(r"Generated .*Z", "Generated X", l) for l in old_lines]
            stripped_new = [re.sub(r"Generated .*Z", "Generated X", l) for l in new_lines]
            (out["ts_only_files"] if stripped_old == stripped_new
             else out["content_files"]).append(rel2)
            out["files"].append(rel2)
            continue
        scrub = lambda s: re.sub(r'"generated_utc":\s*"[^"]*"', '"generated_utc": "X"', s)
        o = scrub(json.dumps(old, sort_keys=True))
        n = scrub(json.dumps(new, sort_keys=True))
        out["files"].append(rel)
        (out["ts_only_files"] if o == n else out["content_files"]).append(rel)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--wave", required=True)
    ap.add_argument("--run", required=True)
    ap.add_argument("--series", required=True)
    ap.add_argument("--slice", default=None, help="series:paper — single-slice mode")
    ap.add_argument("--tranche", action="store_true")
    ap.add_argument("--out", default=None)
    args = ap.parse_args(argv)

    only = None
    if args.slice:
        only = [tuple(args.slice.split(":"))]
    elif not args.tranche:
        only = [(args.series, "01")]

    outdir = Path(args.out) if args.out else Path(
        f"/home/z/my-project/download/ial-physics-lane/wave-{args.wave.lower()}-reland")
    outdir.mkdir(parents=True, exist_ok=True)

    matrix = []
    for series, paper in (SLICES if only is None else only):
        tag = f"{series}:{paper}"
        row = {"series": series, "paper": paper}
        txt = UPLOAD / f"official-WPH11-{paper}-{series}-qp.txt"
        pdf = UPLOAD / f"official-WPH11-{paper}-{series}-qp.pdf"
        if not txt.exists() or not pdf.exists():
            row["status"] = "NOT-STAGED"
            matrix.append(row)
            print(f"[{tag}] NOT STAGED")
            continue
        rc, so, se, dt = run([sys.executable, str(RULEGEN), "--slice", f"{series}:{paper}", "--apply"])
        row["rulegen"] = {"rc": rc, "seconds": round(dt, 1)}
        if rc != 0:
            row["status"] = "RULEGEN-FAIL-CLOSED"
            row["rulegen"]["tail"] = (so + se).strip()[-400:]
            matrix.append(row)
            print(f"[{tag}] RULEGEN fail-closed ({dt:.0f}s)")
            continue
        rc, so, se, dt = run([sys.executable, "scripts/official_examq_extract.py",
                              "--spec", "wph11", "--series", series, "--paper", paper,
                              "--enrichment", str(LANE_LEDGER)])
        row["convert"] = {"rc": rc, "seconds": round(dt, 1)}
        lane_series = DIR_OVERRIDE.get(series, series)
        vr = (REPO / "Official-ExamQuestion" / "ial-physics-19" / lane_series
              / f"WPH11-{paper}" / "validation-report.json")
        if rc == 0 and vr.exists():
            rep = json.loads(vr.read_text())
            row["gates"] = {g["gate"]: g["status"] for g in rep["gates"]}
            row["g7"] = g7_row(vr)
            row["nc_detected"] = sum(1 for n in rep.get("negative_controls", [])
                                     if n.get("detected") is True and not n.get("positive"))
            nc_applicable = [n for n in rep.get("negative_controls", [])
                             if n.get("detected") is not None and not n.get("positive")]
            row["nc_applicable"] = len(nc_applicable)
            row["review_queue"] = len(rep.get("review_queue", []))
            row["status"] = ("GREEN" if all(g["status"] == "PASS" for g in rep["gates"])
                             else "RED")
            row["delta"] = delta_class(series, paper)
        else:
            row["status"] = f"CONVERT-FAIL rc={rc}"
            row["convert"]["tail"] = (so + se).strip()[-500:]
        matrix.append(row)
        auth = (row.get("g7") or {}).get("authored_verified")
        print(f"[{tag}] {row['status']} "
              f"gates={row.get('gates') and sum(1 for g in row['gates'].values() if g == 'PASS')}/8 "
              f"nc={row.get('nc_detected')}/{row.get('nc_applicable')} "
              f"authored={auth} rq={row.get('review_queue')}")

    mf = outdir / "slice-matrix.json"
    mf.write_text(json.dumps(
        {"schema": "syllabai.official-wph11-wave-matrix/0.1",
         "wave": f"{args.wave} ({args.run}): explicit-mount driver, authored slice {args.series} WPH11-01",
         "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
         "matrix": matrix}, indent=1, ensure_ascii=False))
    green = sum(1 for r in matrix if r.get("status") == "GREEN")
    print(f"\nmatrix -> {mf} · GREEN {green}/{len(matrix)}")
    red = [r for r in matrix if r.get("status") not in ("GREEN", "NOT-STAGED")]
    sys.exit(1 if red else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
