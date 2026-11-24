#!/usr/bin/env python3
"""T-OEQ-IAL-PHYSICS-1 Wave AD (RUN-030) explicit-mount driver — the
parameterized driver of record (official_examq_wph11_wave_batch.py) pinned
to the Wave-AD authored slice, the specimen paper served as the None series
(the Wave-E manifest-identity law: the slice's manifest carries no
series.normalized, so the identity of record falls back to series.type =
'specimen', and DIR_OVERRIDE lands it at specimen/). Pass --tranche for the
full 27-slice re-run, or --slice None:01 for a single slice."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from official_examq_wph11_wave_batch import main  # noqa: E402

if __name__ == "__main__":
    main(["--wave", "AD", "--run", "RUN-030", "--series", "None"] + sys.argv[1:])
