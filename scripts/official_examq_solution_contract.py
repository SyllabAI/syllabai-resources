#!/usr/bin/env python3
"""official_examq_solution_contract.py — the executable solution-contract laws
(T-OEQ-SOLUTION-CONTRACT-1; normative text: Official-ExamQuestion/
SOLUTION-CONTRACT.md).

Single implementation of the deterministic detectors, imported by the
converter (G7), the migration tool, the G8 audit and the test battery:

  - SOLUTION_STATUSES / SERVING_ALLOWED_REVIEW — the status vocabularies
  - grams5 / containment — 5-gram containment (paraphrase-resistant)
  - masquerade(part)          — S-L1: MS block posing as a teaching solution
  - provenance_ok(part, ident)— S-L2: explicit, review-backed authorship
  - mark_points_sum_ok(part)  — the awardable-criteria sum law (unchanged)
  - part_ident(series, paper, part_number) — the ledger identity of record

No network, no corpus dependency — pure functions over part dicts.
"""
import re

SOLUTION_STATUSES = {"authored_verified", "missing", "blocked", "pending_review"}
SERVING_ALLOWED_REVIEW = {"authored-r0"}

_MARK_CODE_RE = re.compile(
    r"^\s*(?:[MCA]\d{1,2}|MP\d+|B\d{1,2}|\(\d\)|\d{1,2}\s*mark(?:s)?|award|allow|reject|"
    r"condone|ignore|ECF|max \d{1,2})\b[.:\s]*", re.IGNORECASE)


def strip_mark_codes(text):
    out = []
    for ln in (text or "").splitlines():
        prev = None
        while prev != ln:
            prev = ln
            ln = _MARK_CODE_RE.sub("", ln, count=1)
        out.append(ln)
    return "\n".join(out)


def _toks(text):
    return re.sub(r"[^a-z0-9\s]", " ", (text or "").lower()).split()


def grams5(text):
    toks = _toks(text)
    return set(tuple(toks[i:i + 5]) for i in range(len(toks) - 4))


def containment(a, b):
    """|grams5(a) ∩ grams5(b)| / |grams5(a)| (0.0 when a has no 5-grams)."""
    ga = grams5(a)
    if not ga:
        return 0.0
    gb = grams5(b)
    return sum(1 for g in ga if g in gb) / len(ga)


def part_ident(series, paper, part_number):
    return f"{series}-{paper}:{part_number.replace('(', '-').replace(')', '')}"


def masquerade(part):
    """S-L1: a part CLAIMING authored teaching status whose solution_md is a
    verbatim/near-verbatim copy of its own official_mark_scheme.text_md
    (5-gram containment >= 0.95) is marking material masquerading as
    teaching. Only authored_verified (serving-claimed) parts are in scope:
    pending_review content is disclosed-unreviewed by contract (S-L6), and
    missing parts carry no text at all."""
    if part.get("solution_status") not in (None, "authored_verified"):
        return False
    sol = (part.get("solution_md") or "").strip()
    ev = ((part.get("official_mark_scheme") or {}).get("text_md") or "").strip()
    if not sol or not ev:
        return False
    return containment(sol, ev) >= 0.95


def provenance_ok(part, ident):
    """S-L2: authorship is explicit, review-backed, and cites THIS part's
    identity. Never inferred from edit_status or placement."""
    prov = part.get("solution_provenance") or {}
    refs = prov.get("source_references") or []
    return (prov.get("authorship") == "syllabai"
            and prov.get("review_status") in SERVING_ALLOWED_REVIEW
            and bool((prov.get("reviewed_by") or "").strip())
            and any(ident in (r or "") for r in refs)
            and bool((part.get("solution_md") or "").strip()))


def mark_points_sum_ok(part):
    mp = part.get("mark_points")
    if not mp or part.get("marks") is None:
        return True
    return sum((x.get("marks") or 0) for x in mp) == part["marks"]
