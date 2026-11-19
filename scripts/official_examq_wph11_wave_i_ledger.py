#!/usr/bin/env python3
"""T-OEQ-IAL-PHYSICS-1 Wave I (RUN-009): merge the 2019-10 authored entries
into the lane enrichment ledger of record (Official-ExamQuestion/
ial-physics-19/SOLUTION-ENRICH.json), preserving the Wave-G pilot (30) and
Wave-H (32) entries byte-exactly (S-L2) and running the same fail-closed
self-checks as the Wave-G/H builders before writing."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from wave_i_entries_a import S_A  # noqa: E402
from wave_i_entries_b import S_B  # noqa: E402

OUT = Path("/home/z/my-project/work/syllabai-resources/Official-ExamQuestion/"
           "ial-physics-19/SOLUTION-ENRICH.json")
SOURCE = ("authored from the printed QP + MS of record "
          "(topic.json official_mark_scheme.text_md + mark_points), "
          "T-OEQ-IAL-PHYSICS-1 Wave I (2019-10)")

S = {**S_A, **S_B}
assert len(S) == 32, f"expected 32 entries, got {len(S)}"
assert all(k.startswith("2019-10-01:") for k in S), "foreign key in wave-I set"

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
    for k in sorted(S):
        probs = check(k, S[k])
        if probs:
            bad += 1
            print("FAIL", k, probs)
    if bad:
        sys.exit(f"{bad} entries failed self-checks")

    ledger = json.loads(OUT.read_text())
    assert ledger["schema"] == "syllabai.official-solution-enrichment/0.1"
    assert ledger["lane"] == "ial-physics-19"
    existing = ledger["entries"]
    pilot_keys = [k for k in existing if k.startswith("2019-06-01:")]
    waveh_keys = [k for k in existing if k.startswith("2019-01-01:")]
    assert len(pilot_keys) == 30 and len(waveh_keys) == 32 and len(existing) == 62, \
        f"unexpected pre-state: {len(existing)} entries " \
        f"({len(pilot_keys)} pilot / {len(waveh_keys)} wave-h)"
    # re-derivation semantics: an idempotent re-merge replaces this wave's own
    # keys (2019-10) but never touches the pilot's or Wave-H's (the pre-state
    # check above pins them at exactly 30 + 32 entries)
    for k in [k for k in existing if k.startswith("2019-10-01:")]:
        del existing[k]
    # S-L2 preservation: snapshot the carried entries before the merge
    carried_before = {k: existing[k]["solutionMd"]
                      for k in list(pilot_keys) + list(waveh_keys)}
    for k, v in sorted(S.items()):
        existing[k] = {"solutionMd": v, "review": "authored-r0", "source": SOURCE}
    ledger["wave"] = ("T-OEQ-IAL-PHYSICS-1 Wave G (RUN-007) pilot: 2019-06 WPH11-01 "
                      "+ Wave H (RUN-008): 2019-01 WPH11-01 "
                      "+ Wave I (RUN-009): 2019-10 WPH11-01")

    # post-merge preservation check (round-trip equality of every carried entry)
    for k, v in carried_before.items():
        assert existing[k]["solutionMd"] == v, f"carried entry drifted: {k}"

    OUT.write_text(json.dumps(ledger, indent=1, ensure_ascii=False) + "\n")
    print(f"OK: merged {len(S)} Wave-I entries -> {len(existing)} total "
          f"(pilot 30 + wave-h 32 preserved byte-exactly)")


if __name__ == "__main__":
    main()
