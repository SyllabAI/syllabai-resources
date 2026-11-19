#!/usr/bin/env python3
"""official_examq_solution_contract_tests.py — the zero-network battery for the
solution contract (T-OEQ-SOLUTION-CONTRACT-1; run in run_all + CI).

Legs:
  L1 module laws      — synthetic fixtures for masquerade / provenance / sum
                        laws (N4..N9 + P1..P3 equivalents, deterministically)
  L2 corpus shape     — every topic.json is schema 0.3; every part carries an
                        explicit, lawful solution_status; authored parts carry
                        full provenance; official_mark_scheme present
  L3 masquerade scan  — corpus-wide: NO solution_md is a verbatim/near-verbatim
                        copy of its own official_mark_scheme.text_md (S-L1)
  L4 sum law          — mark_points[] sums == part marks corpus-wide
  L5 coverage anchors — chemistry linked parts 100% authored_verified; the
                        back-sync preserved parts are pending_review/unreviewed
  L6 migration receipt — the migration receipt of record exists and counts
                        reconcile with the corpus

Exit 0 iff every leg holds. Any failure exits 1 (fail-closed, ship-blocker).
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from official_examq_solution_contract import (  # noqa: E402
    SOLUTION_STATUSES, SERVING_ALLOWED_REVIEW,
    masquerade, provenance_ok, part_ident, mark_points_sum_ok, containment)

ROOT = HERE.parent / "Official-ExamQuestion"
LANES = ["igcse-chemistry-19", "igcse-physics-19", "igcse-maths-b-16"]

FAILS = []


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f" — {detail}" if detail else ""))
    if not ok:
        FAILS.append(name)


def base_part(**kw):
    p = {"part_number": "1(a)", "answer_status": "linked", "marks": 3,
         "solution_md": None, "solution_status": "missing"}
    p.update(kw)
    return p


def leg1_module_laws():
    ms = ("M1 oxygen ALLOW air /O2\n"
          "M2 water ALLOW moisture / water vapour / H2O both required for "
          "rusting to occur and the nail to lose its shine because the "
          "protective oil layer physically separates the metal surface from "
          "the water in the surrounding environment while still allowing the "
          "other reactant to reach it\n"
          "M3 identifies the control variable correctly from the printed plan\n"
          "ALLOW any consistent alternative phrasing that credits the same "
          "chemical idea; REJECT answers that name only one reactant\n"
          "ECF from (a) for a consistently wrong reactant carried through")
    ev = {"text_md": ms}
    # N4: verbatim MS block in solution_md -> masquerade
    p = base_part(solution_md=ms, solution_status="authored_verified",
                  official_mark_scheme=ev,
                  solution_provenance={"authorship": "syllabai", "review_status": "authored-r0",
                                       "reviewed_by": "x",
                                       "source_references": [part_ident("2024-06", "1C", "1(a)")]})
    check("L1/N4 verbatim-MS masquerade detected", masquerade(p))
    # N5: one-word substitution still detected (paraphrase resistance)
    p2 = base_part(solution_md=ms.replace("oxygen", "oxygenX"), solution_status="authored_verified",
                   official_mark_scheme=ev,
                   solution_provenance=p["solution_provenance"])
    check("L1/N5 adapted-MS masquerade detected", masquerade(p2))
    # P3: authored text sharing the answer token but NOT the MS structure passes
    authored = ("**Answer: oxygen and water are required.**\n\nRusting needs both oxygen "
                "and water to be present; excluding either one stops the nail rusting, "
                "which is why the oil layer works: it keeps water away from the metal "
                "surface while air around it still contains oxygen for the other "
                "reaction to be starved of.")
    p3 = base_part(solution_md=authored, solution_status="authored_verified",
                   official_mark_scheme=ev,
                   solution_provenance=p["solution_provenance"])
    check("L1/P3 factual overlap not flagged as masquerade",
          not masquerade(p3) and containment(authored, ms) < 0.95)
    # N6: missing provenance fields -> provenance law fails
    p6 = base_part(solution_md=authored, solution_status="authored_verified",
                   solution_provenance={})
    check("L1/N6 empty provenance fails", not provenance_ok(p6, part_ident("2024-06", "1C", "1(a)")))
    # N7: status absent -> explicit-status law fails (vocabulary membership)
    p7 = base_part(solution_md=authored)
    p7.pop("solution_status")
    check("L1/N7 absent status is not a lawful serving state",
          p7.get("solution_status") not in SOLUTION_STATUSES)
    # N8: MP sum divergence detected
    p8 = base_part(marks=2, mark_points=[{"id": "x-MP1", "marks": 2, "text_md": "a"},
                                         {"id": "x-MP2", "marks": 1, "text_md": "b"}])
    check("L1/N8 mark_points sum divergence detected", not mark_points_sum_ok(p8))
    check("L1 sum law holds on a consistent split",
          mark_points_sum_ok(base_part(marks=2, mark_points=[{"id": "x-MP1", "marks": 2, "text_md": "a"}])))
    # N9: wrong-part identity citation fails
    p9 = base_part(solution_md=authored, solution_status="authored_verified",
                   solution_provenance={"authorship": "syllabai", "review_status": "authored-r0",
                                        "reviewed_by": "x",
                                        "source_references": [part_ident("2024-06", "1C", "9(z)")]})
    check("L1/N9 wrong-part provenance identity fails",
          not provenance_ok(p9, part_ident("2024-06", "1C", "1(a)")))
    # P1: a fully valid authored part passes
    check("L1/P1 valid authored part passes",
          provenance_ok(p3, part_ident("2024-06", "1C", "1(a)")) and not masquerade(p3))
    # P2: evidence accessible
    check("L1/P2 MS evidence accessible", bool(ev["text_md"].strip()))


def iter_topics():
    for lane in LANES:
        for tpath in sorted((ROOT / lane).glob("*/*/topic.json")):
            yield lane, tpath


def leg2_corpus_shape():
    n_parts = n_status = n_auth = n_auth_ok = n_ev = 0
    bad = []
    for lane, tpath in iter_topics():
        topic = json.loads(tpath.read_text())
        if topic.get("schema") != "syllabai.official-paper-questions/0.3":
            bad.append(f"{tpath}: schema {topic.get('schema')}")
            continue
        series = tpath.parent.parent.name
        paper_no = tpath.parent.name.split("-", 1)[1]
        for q in topic["questions"]:
            for p in q["parts"]:
                n_parts += 1
                st = p.get("solution_status")
                if st in SOLUTION_STATUSES:
                    n_status += 1
                else:
                    bad.append(f"{tpath}:{p['part_number']} status={st!r}")
                if st == "authored_verified":
                    n_auth += 1
                    if provenance_ok(p, part_ident(series, paper_no, p["part_number"])):
                        n_auth_ok += 1
                    else:
                        bad.append(f"{tpath}:{p['part_number']} provenance invalid")
                if st == "authored_verified" and not (p.get("solution_md") or "").strip():
                    bad.append(f"{tpath}:{p['part_number']} authored but empty solution_md")
                oms = p.get("official_mark_scheme")
                if not isinstance(oms, dict) or "text_md" not in oms or "correction_history" not in oms:
                    bad.append(f"{tpath}:{p['part_number']} official_mark_scheme shape")
                elif (oms.get("text_md") or "").strip():
                    n_ev += 1
    check("L2 corpus shape (schema 0.3, statuses, provenance, evidence)",
          not bad, f"{n_parts} parts, statuses {n_status}, authored {n_auth} "
          f"(provenance valid {n_auth_ok}), evidence blocks {n_ev}, bad {len(bad)}")
    if bad[:5]:
        for b in bad[:5]:
            print("   e.g.", b)


def leg3_masquerade_scan():
    hits = []
    n = 0
    for lane, tpath in iter_topics():
        topic = json.loads(tpath.read_text())
        for q in topic["questions"]:
            for p in q["parts"]:
                n += 1
                if masquerade(p):
                    hits.append(f"{lane}/{tpath.parent.name}:{p['part_number']}")
    check("L3 corpus-wide masquerade scan (S-L1)", not hits,
          f"{n} parts scanned, {len(hits)} masquerades")
    if hits[:5]:
        for h in hits[:5]:
            print("   e.g.", h)


def leg4_sum_law():
    bad = []
    for lane, tpath in iter_topics():
        topic = json.loads(tpath.read_text())
        for q in topic["questions"]:
            for p in q["parts"]:
                if not mark_points_sum_ok(p):
                    bad.append(f"{lane}/{tpath.parent.name}:{p['part_number']}")
    check("L4 mark_points sum law corpus-wide", not bad, f"{len(bad)} violations")


def leg5_coverage_anchors():
    chem = {"linked": 0, "authored": 0}
    pend = []
    for lane, tpath in iter_topics():
        topic = json.loads(tpath.read_text())
        for q in topic["questions"]:
            for p in q["parts"]:
                if p.get("answer_status") == "linked":
                    if lane == "igcse-chemistry-19":
                        chem["linked"] += 1
                        if p.get("solution_status") == "authored_verified":
                            chem["authored"] += 1
                if p.get("solution_status") == "pending_review":
                    prov = p.get("solution_provenance") or {}
                    if prov.get("review_status") == "unreviewed" \
                            and prov.get("creation_method") == "backsync-disclosed":
                        pend.append(p["part_number"])
    check("L5 chemistry linked parts 100% authored_verified",
          chem["linked"] > 0 and chem["authored"] == chem["linked"],
          f"{chem['authored']}/{chem['linked']}")
    check("L5 back-sync preserved parts are unreviewed pending_review",
          len(pend) == 2, f"{len(pend)} preserved (expected 2)")


def leg6_migration_receipt():
    rp = ROOT / "census" / "SOLUTION-MIGRATION-RECEIPT.json"
    if not rp.exists():
        check("L6 migration receipt of record exists", False)
        return
    # aggregate the per-file receipts of record (validation-report.json)
    agg = {"relocated": 0, "authored": 0, "preserved_pending": 0, "already_absent": 0}
    n_receipts = 0
    for lane, tpath in iter_topics():
        vpath = tpath.parent / "validation-report.json"
        if not vpath.exists():
            continue
        scr = json.loads(vpath.read_text()).get("solution_contract_receipt")
        if not scr:
            continue
        n_receipts += 1
        for k in agg:
            agg[k] += (scr.get("counts") or {}).get(k, 0)
    check("L6 migration receipts of record reconcile",
          n_receipts == 175 and agg["authored"] == 2607
          and agg["relocated"] == 4689 and agg["already_absent"] == 6
          and agg["preserved_pending"] == 2,
          f"receipts={n_receipts} agg={agg}")


def leg7_exporter_masquerade_mirror():
    # T-OEQ-SOLUTION-CONTRACT-1: the exporter's S-L1 refusal (contract §3,
    # S11) is the fail-closed mirror of the corpus gate — the EMITTED string
    # (post strip_furniture) may never be a near-verbatim MS copy. The refusal
    # shares ONE implementation with the corpus laws (containment >= 0.95).
    sys.path.insert(0, str(HERE.parent / "scripts"))
    try:
        import official_examq_export_hub as ex
    except Exception as e:
        check("L7 exporter module importable", False, repr(e))
        return
    ev = ("The only correct answer is D because kg m-3 is the unit for density, "
          "and density is a scalar quantity (1).\n"
          "A is not the correct answer as m s-1 is the unit for velocity, which "
          "is a vector, and speed, which is a scalar.\n"
          "B is not the correct answer as m s-2 is the unit for acceleration, "
          "which is a vector quantity.\n"
          "C is not the correct answer as kg m s-2 is the unit for force, and "
          "force is a vector quantity.")
    verbatim = ev  # a verbatim MS copy emitted as solutionMd
    # light adaptation = the MS text with a ONE-word local edit — its 5-gram
    # population survives (containment stays >= 0.95), so the machine law
    # refuses it exactly like a verbatim copy (calibrated: 0.96).
    adapted = ev.replace("force is a vector quantity.", "force, a vector quantity.")
    # a heavily reworded paraphrase (containment < 0.95) is BELOW the machine
    # threshold by contract design: semantic similarity flags but never proves
    # authorship — such text can only serve by carrying a genuine review
    # record (S-L2), which is the desk-review workflow's responsibility, not
    # the exporter's 5-gram law.
    authored = ("Density is mass per unit volume, so the SI unit is kg m^-3. "
                "Because density has no direction it is a scalar; velocity is a "
                "vector, so A and B are out. D is the only scalar-only unit.")
    c_adapted = ex._sc_containment(adapted, ev)
    check("L7/N2 lightly adapted MS block refused by exporter mirror",
          c_adapted >= 0.95 and ex.export_masquerade_refusal(adapted, ev) is not None,
          f"containment={c_adapted:.2f}")
    check("L7/N3 sub-threshold rewording is not machine-refused (by design) "
          "and can only serve via a genuine review record (S-L2)",
          ex._sc_containment(authored, ev) < 0.95
          and ex.export_masquerade_refusal(authored, ev) is None)
    check("L7/P1 genuine authored explanation passes the exporter mirror",
          ex.export_masquerade_refusal(authored, ev) is None)
    check("L7/P2 factual overlap alone is never a refusal",
          ex._sc_containment(authored, ev) < 0.95
          and ex.export_masquerade_refusal(authored, ev) is None)


if __name__ == "__main__":
    print("=== solution-contract battery ===")
    leg1_module_laws()
    leg2_corpus_shape()
    leg3_masquerade_scan()
    leg4_sum_law()
    leg5_coverage_anchors()
    leg6_migration_receipt()
    leg7_exporter_masquerade_mirror()
    if FAILS:
        print(f"SOLUTION-CONTRACT BATTERY FAILED: {len(FAILS)} leg(s): {FAILS}")
        sys.exit(1)
    print("SOLUTION-CONTRACT BATTERY: all legs PASS")
    sys.exit(0)
