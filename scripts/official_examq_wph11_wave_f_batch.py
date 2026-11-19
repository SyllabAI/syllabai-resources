#!/usr/bin/env python3
"""T-OEQ-IAL-PHYSICS-1 Wave F (RUN-006): the 2019-10 remedy wave.

Wave F resolves the last RED slice of record. The Wave-D/E G1 label
"image-only pages 8+27" was a MISCLASSIFICATION of record: the Wave-F
investigation (F48 renders + tesseract OCR cross-check + MS corroboration)
shows pp8/17/27 are the paper's own PRINTED BLANK PAGES, and the real defect
was the 13(b) part marker — the rulegen's positional reconstruction emits
'*(  b )' (the staged layout spaces sit inside the parens; the QoWC star is
the PDF-side recovery), which the L1_RE part-marker law refused to match, so
part (b) was swallowed into part (a) and the census read 5/11.

The converter v0.37.0 laws of record:
  1. the part-marker cell tolerates inner padding ('(  b )' shapes) —
     2019-10 13(b) (the same stray-padding class the MS side already
     acknowledged via pdftotext '(a )' shapes);
  2. the printed-blank-page census — pages printing 'BLANK PAGE' are
     disclosed in the G1 details (blank_pages) and excluded from the F41
     image-only/defect attribution.

This driver re-runs the WHOLE tranche of record (all 27 staged slices:
rulegen --apply + converter + the per-slice gate matrix) so the Wave-F
verdict regenerates from the committed generators per the P1 law. Slices
that still cannot convert join the residual queue honestly red — nothing is
served from an unadjudicated layer.
"""
import json
import subprocess
import sys
import time
from pathlib import Path

REPO = Path("/home/z/my-project/work/syllabai-resources")
UPLOAD = Path("/home/z/my-project/upload")
OUT = Path("/home/z/my-project/download/ial-physics-lane/wave-f")
RULEGEN = Path("/home/z/my-project/scripts/oeq_wph11_rulegen.py")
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


def main():
    only = sys.argv[1:] if len(sys.argv) > 1 else None
    OUT.mkdir(parents=True, exist_ok=True)
    matrix = []
    for series, paper in SLICES:
        tag = f"{series}:{paper}"
        if only and tag not in only and f"{series}:{paper}" not in only:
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
        try:
            rep = json.loads(so[so.index("{"):so.rindex("}") + 1])
            row["repair_rules"] = rep.get("rules", 0)
            row["render_adjudicated"] = rep.get("render_adjudicated")
        except Exception:
            row["repair_rules"] = None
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
            g1 = next((g for g in rep["gates"] if g["gate"] == "G1-structure"), None)
            if g1:
                row["g1_details"] = {
                    "blank_pages": g1.get("details", {}).get("blank_pages", []),
                    "image_only_pages": g1.get("details", {}).get("image_only_pages", []),
                }
            row["g3"] = next((g["summary"][:80] for g in rep["gates"] if g["gate"] == "G3-mcq-integrity"), None)
            row["nc_detected"] = sum(1 for n in rep.get("negative_controls", [])
                                     if n.get("detected") is True and not n.get("positive"))
            nc_applicable = [n for n in rep.get("negative_controls", [])
                             if n.get("detected") is not None and not n.get("positive")]
            row["nc_applicable"] = len(nc_applicable)
            row["review_queue"] = len(rep.get("review_queue", []))
            row["status"] = ("GREEN" if all(g["status"] == "PASS" for g in rep["gates"])
                             else "RED")
        else:
            row["status"] = f"CONVERT-FAIL rc={rc}"
            row["convert"]["tail"] = (so + se).strip()[-500:]
        matrix.append(row)
        print(f"[{tag}] {row['status']} rules={row.get('repair_rules')} "
              f"gates={row.get('gates') and sum(1 for g in row['gates'].values() if g == 'PASS')}/8 "
              f"nc={row.get('nc_detected')}/{row.get('nc_applicable')}")
    mf = OUT / "slice-matrix.json"
    mf.write_text(json.dumps(matrix, indent=1, ensure_ascii=False))
    green = sum(1 for r in matrix if r.get("status") == "GREEN")
    print(f"tranche: {green}/{len(matrix)} GREEN ->", mf)


if __name__ == "__main__":
    main()
