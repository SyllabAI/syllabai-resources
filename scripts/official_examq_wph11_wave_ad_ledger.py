#!/usr/bin/env python3
"""T-OEQ-IAL-PHYSICS-1 Wave AD (RUN-030): merge the specimen-slice authored
entries into the lane enrichment ledger of record (Official-ExamQuestion/
ial-physics-19/SOLUTION-ENRICH.json), preserving the Wave-G..AC entries
byte-exactly (S-L2) and running the same fail-closed self-checks as the
Wave-G..AC builders before writing."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from wave_ad_entries_a import AD_A  # noqa: E402
from wave_ad_entries_b import AD_B  # noqa: E402

OUT = Path("/home/z/my-project/work/syllabai-resources/Official-ExamQuestion/"
           "ial-physics-19/SOLUTION-ENRICH.json")
SOURCE = ("authored from the printed QP + MS of record "
          "(topic.json official_mark_scheme.text_md + mark_points), "
          "T-OEQ-IAL-PHYSICS-1 Wave AD (specimen)")

AD = {**AD_A, **AD_B}
assert len(AD) == 32, f"expected 32 entries, got {len(AD)}"
assert all(k.startswith("specimen-01:") for k in AD), "foreign key in wave-AD set"

# Key-space law of record (the enrich-verify corpus loader, the Wave-G
# extension): the specimen slice lands at dir 'specimen' while its series
# of record is 'None' (the Wave-E manifest fallback law) — the ledger keys
# join as f"{series}-{paper}:{slug}" with series = None.
KEY_SERIES = "None"
AD_LEDGER = {k.replace("specimen-01:", f"{KEY_SERIES}-01:", 1): v
             for k, v in AD.items()}
assert len(AD_LEDGER) == 32 and all(k.startswith("None-01:") for k in AD_LEDGER), \
    "key remapping broke"

PUA_RE = re.compile(r"[\uE000-\uF8FF]")
CTRL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")
PROCESS_RE = re.compile(
    r"\b(mark\s+scheme|mark\s+point|marking\s+point|examiner|error\s+carried|M[12]\s+for\b)"
    r"|\b(ECF|ORA|ALLOW|IGNORE|ACCEPT)\b")


def check(key, text):
    probs = []
    if not text.lstrip().startswith("**Answer"):
        probs.append("does not open with **Answer:")
    if re.search(r"^#{1,6}\s", text, re.M) or "\n|" in text or "```" in text:
        probs.append("forbidden markdown")
    if len(text) < 100:
        probs.append(f"too thin: {len(text)}")
    if PUA_RE.search(text):
        probs.append("PUA glyph")
    if CTRL_RE.search(text):
        probs.append("control char")
    if PROCESS_RE.search(text):
        probs.append("process language")
    return probs


def main():
    bad = 0
    for k in sorted(AD):
        probs = check(k, AD[k])
        if probs:
            bad += 1
            print("FAIL", k, probs)
    if bad:
        sys.exit(f"{bad} entries failed self-checks")

    ledger = json.loads(OUT.read_text())
    assert ledger["schema"] == "syllabai.official-solution-enrichment/0.1"
    assert ledger["lane"] == "ial-physics-19"
    existing = ledger["entries"]
    prior_keys = [k for k in existing if not k.startswith("None-01:")]
    assert len(prior_keys) == 776, \
        f"unexpected pre-state: {len(existing)} entries " \
        f"({len(prior_keys)} prior / {len(existing) - len(prior_keys)} wave-AD)"
    # re-derivation semantics: an idempotent re-merge replaces this wave's own
    # keys (specimen-01) but never touches the prior waves' (the pre-state check
    # above pins them at exactly 776 entries)
    for k in [k for k in existing if k.startswith("None-01:")]:
        del existing[k]
    # S-L2 preservation: snapshot the carried entries before the merge
    carried_before = {k: existing[k]["solutionMd"] for k in prior_keys}
    for k, v in sorted(AD_LEDGER.items()):
        existing[k] = {"solutionMd": v, "review": "authored-r0", "source": SOURCE}
    ledger["wave"] = ("T-OEQ-IAL-PHYSICS-1 Wave G (RUN-007) pilot: 2019-06 WPH11-01 "
                      "+ Wave H (RUN-008): 2019-01 WPH11-01 + Wave I (RUN-009): 2019-10 WPH11-01 "
                      "+ Wave J (RUN-010): 2020-01 WPH11-01 + Wave K (RUN-011): 2020-06 WPH11-01 "
                      "+ Wave L (RUN-012): 2020-10 WPH11-01 + Wave M (RUN-013): 2021-01 WPH11-01 "
                      "+ Wave N (RUN-014): 2021-06 WPH11-01 + Wave O (RUN-015): 2021-10 WPH11-01 "
                      "+ Wave P (RUN-016): 2022-01 WPH11-01 + Wave Q (RUN-017): 2022-06 WPH11-01 "
                      "+ Wave R (RUN-018): 2022-10 WPH11-01 + Wave S (RUN-019): 2023-01 WPH11-01 "
                      "+ Wave T (RUN-020): 2023-06 WPH11-01 + Wave U (RUN-021): 2023-10 WPH11-01 "
                      "+ Wave V (RUN-022): 2024-01 WPH11-01 "
                      "+ Wave W (RUN-023): 2024-06 WPH11-01 "
                      "+ Wave X (RUN-024): 2024-10 WPH11-01 "
                      "+ Wave Y (RUN-025): 2025-01 WPH11-01 "
                      "+ Wave Z (RUN-026): 2025-06 WPH11-01 "
                      "+ Wave AA (RUN-027): 2025-10 WPH11-01 "
                      "+ Wave AB (RUN-028): 2026-01 WPH11-01 "
                      "+ Wave AC (RUN-029): 2026-06 WPH11-01 "
                      "+ Wave AD (RUN-030): specimen WPH11-01")

    # post-merge preservation check (round-trip equality of every carried entry)
    for k, v in carried_before.items():
        assert existing[k]["solutionMd"] == v, f"carried entry drifted: {k}"

    OUT.write_text(json.dumps(ledger, indent=1, ensure_ascii=False) + "\n")
    print(f"OK: merged {len(AD_LEDGER)} Wave-AD entries (None-01:* key space of "
          f"record) -> {len(existing)} total "
          f"({len(prior_keys)} prior preserved byte-exactly)")


if __name__ == "__main__":
    main()
