#!/usr/bin/env python3
"""T-OEQ-IAL-PHYSICS-1 Wave AE (RUN-031) explicit-mount driver — the
parameterized driver of record (official_examq_wph11_wave_batch.py) pinned
to the Wave-AE authored slice 2025-10 01A (the Answer-Book variant).
Pass --tranche for the full 27-slice re-run, or --slice 2025-10:01A for a
single slice."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from official_examq_wph11_wave_batch import main  # noqa: E402

if __name__ == "__main__":
    main(["--wave", "AE", "--run", "RUN-031", "--series", "2025-10"] + sys.argv[1:])
