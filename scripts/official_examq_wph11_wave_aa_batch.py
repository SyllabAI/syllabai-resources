#!/usr/bin/env python3
"""T-OEQ-IAL-PHYSICS-1 Wave AA (RUN-027) explicit-mount driver — the
parameterized driver of record (official_examq_wph11_wave_batch.py) pinned
to the Wave-AA authored slice 2025-10 WPH11-01. Pass --tranche for the full
27-slice re-run, or --slice series:paper for a single slice."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from official_examq_wph11_wave_batch import main  # noqa: E402

if __name__ == "__main__":
    main(["--wave", "AA", "--run", "RUN-027", "--series", "2025-10"] + sys.argv[1:])
