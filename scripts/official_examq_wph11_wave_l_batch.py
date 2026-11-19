#!/usr/bin/env python3
"""T-OEQ-IAL-PHYSICS-1 Wave L (RUN-012) explicit-mount driver — the
parameterized driver of record (official_examq_wph11_wave_batch.py) pinned
to the Wave-L authored slice 2020-10 WPH11-01. Pass --tranche for the full
27-slice re-run, or --slice series:paper for a single slice."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from official_examq_wph11_wave_batch import main  # noqa: E402

if __name__ == "__main__":
    main(["--wave", "L", "--run", "RUN-012", "--series", "2020-10"] + sys.argv[1:])
