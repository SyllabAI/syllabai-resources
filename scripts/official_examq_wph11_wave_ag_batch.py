#!/usr/bin/env python3
"""T-OEQ-IAL-PHYSICS-1 Wave AG (RUN-033) explicit-mount driver — the
parameterized driver of record (official_examq_wph11_wave_batch.py) pinned
to the Wave-AG authored slice 2026-06 01A (the final 01A Answer-Book
variant). Pass --tranche for the full 27-slice re-run, or --slice
2026-06:01A for a single slice."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from official_examq_wph11_wave_batch import main  # noqa: E402

if __name__ == "__main__":
    main(["--wave", "AG", "--run", "RUN-033", "--series", "2026-06"] + sys.argv[1:])
