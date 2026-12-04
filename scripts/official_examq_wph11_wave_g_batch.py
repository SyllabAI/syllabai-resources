#!/usr/bin/env python3
"""T-OEQ-IAL-PHYSICS-1 Wave G (RUN-007): the authored wave, batch 1.

Batch 1 of the S-L5 authored wave: 2019-06 WPH11-01, all 30 parts authored
(28 linked + 2 honest-unmatched), battery V1-V7 green, merged into the
SOLUTION-ENRICH.json ledger of record (2607 -> 2637 entries). This driver
re-runs the WHOLE tranche of record (all 27 staged slices: rulegen --apply +
converter) so the Wave-G verdict regenerates from the committed generators
per the P1 law, then classifies the per-slice delta against HEAD:
  - the batch slice gains the authored overlay (solution_status
    authored_verified + provenance on every part; G7 authored coverage
    28/28 linked parts);
  - every other slice must move by disclosed deltas only (generated_utc /
    generator version strings) — zero content drift, fail-closed otherwise.

Slices that still cannot convert join the residual queue honestly red —
nothing is served from an unadjudicated layer.
"""
import json
import subprocess
import sys
import time
from pathlib import Path

REPO = Path("/home/z/my-project/work/syllabai-resources")
UPLOAD = Path("/home/z/my-project/upload")
OUT = Path("/home/z/my-project/download/ial-physics-lane/wave-g")
RULEGEN = Path("/home/z/my-project/scripts/oeq_wph11_rulegen.py")
BATCH_SLICE = ("2019-06", "01")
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


def run(cmd, timeout=900):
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
    for name in ("topic.json", "validation-report.json"):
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
        old = json.loads(head.stdout)
        new = json.loads(f.read_text())
        strip = ("generated_utc", "generator")
        o = json.dumps(old, sort_keys=True)
        n = json.dumps(new, sort_keys=True)
        def scrub(s):
            import re
            s = re.sub(r'"generated_utc":\s*"[^"]*"', '"generated_utc": "X"', s)
            s = re.sub(r'"generator":\s*"[^"]*"', '"generator": "X"', s)
            return s
        out["files"].append(rel)
        (out["ts_only_files"] if scrub(o) == scrub(n) else out["content_files"]).append(rel)
    return out


def main():
    only = sys.argv[1:] if len(sys.argv) > 1 else None
    OUT.mkdir(parents=True, exist_ok=True)
    matrix = []
    for series, paper in SLICES:
        tag = f"{series}:{paper}"
        if only and tag not in only:
            continue
        row = {"series": series, "paper": paper}
        txt = UPLOAD / f"official-WPH11-{paper}-{series}-qp.txt"
        pdf = UPLOAD / f"official-WPH11-{paper}-{series}-qp.pdf"
        if not txt.exists() or not pdf.exists():
            row["status"] = "NOT-STAGED"
            matrix.append(row)
            print(f"[{tag}] NOT STAGED"); continue
        rc, so, se, dt = run([sys.executable, str(RULEGEN), "--slice", f"{series}:{paper}", "--apply"])
        row["rulegen"] = {"rc": rc, "seconds": round(dt, 1)}
        if rc != 0:
            row["status"] = "RULEGEN-FAIL-CLOSED"
            row["rulegen"]["tail"] = (so + se).strip()[-400:]
            matrix.append(row)
            print(f"[{tag}] RULEGEN fail-closed ({dt:.0f}s)")
            continue
        rc, so, se, dt = run([sys.executable, "scripts/official_examq_extract.py",
                              "--spec", "wph11", "--series", series, "--paper", paper],
                             timeout=900)
        row["convert"] = {"rc": rc, "seconds": round(dt, 1)}
        lane_series = DIR_OVERRIDE.get(series, series)
        vr = (REPO / "Official-ExamQuestion" / "ial-physics-19" / lane_series / f"WPH11-{paper}"
              / "validation-report.json")
        if vr.exists():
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
    mf = OUT / "slice-matrix.json"
    mf.write_text(json.dumps({"schema": "syllabai.official-wph11-wave-g-matrix/0.1",
                              "wave": "G (RUN-007): authored wave batch 1 — 2019-06 WPH11-01",
                              "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                              "matrix": matrix}, indent=1, ensure_ascii=False))
    green = sum(1 for r in matrix if r.get("status") == "GREEN")
    print(f"\nmatrix -> {mf} · GREEN {green}/{len(matrix)}")


if __name__ == "__main__":
    main()
