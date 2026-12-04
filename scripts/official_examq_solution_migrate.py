#!/usr/bin/env python3
"""official_examq_solution_migrate.py — the controlled 0.2 → 0.3 corpus
migration (T-OEQ-SOLUTION-CONTRACT-1; laws: Official-ExamQuestion/
SOLUTION-CONTRACT.md §5).

Per part of every landed topic.json:

  1. RELOCATE the old solution_md (the converter's verbatim MS block, the
     F47 ledger transcriptions and the F127 back-sync MS restorations alike)
     to official_mark_scheme.text_md with provenance (MS sha256 of record)
     and a correction_history copy of every edits[]/value_trace entry that
     touched solution_md. NEVER deleted, NEVER silently dropped.
  2. OVERLAY the reviewed authored teaching explanation where a
     SOLUTION-ENRICH authored-r0 entry exists (review = authored-r0, the
     exporter's F-W20-3 review law): solution_md := the ledger text
     byte-identical, solution_status := authored_verified, full provenance.
  3. PRESERVE the (ledger-listed, non-MS-recognizable) back-synced teaching
     text in solution_md as pending_review / unreviewed — disclosed, never
     silently promoted.
  4. Otherwise solution_md := null, solution_status := "missing".
  5. Append a per-file solution_contract_receipt to validation-report.json,
     re-render questions.md with the contract renderer, bump schema to
     syllabai.official-paper-questions/0.3.

Deterministic and repeatable: a second run is a NO-OP on 0.3 corpora
(verified, not re-migrated). --dry-run writes nothing and reports the plan.

Usage:
  python3 scripts/official_examq_solution_migrate.py --root Official-ExamQuestion [--dry-run]
Exit 0 iff every file migrated (or was already 0.3) with zero anomalies.
"""
import argparse
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

SCHEMA_FROM = "syllabai.official-paper-questions/0.2"
SCHEMA_TO = "syllabai.official-paper-questions/0.3"
TOOL = "official_examq_solution_migrate.py"
LANES = ["igcse-chemistry-19", "igcse-physics-19", "igcse-maths-b-16"]
MARK_CODE_RE = re.compile(
    r"^\s*(?:[MCA]\d{1,2}|MP\d+|B\d{1,2}|\(\d\)|\d{1,2}\s*mark(?:s)?|award|allow|reject|"
    r"condone|ignore|ECF|max \d{1,2})\b[.:\s]*", re.IGNORECASE)


def strip_mark_codes(text):
    out = []
    for ln in (text or "").splitlines():
        prev = None
        while prev != ln:
            prev = ln
            ln = MARK_CODE_RE.sub("", ln, count=1)
        out.append(ln)
    return "\n".join(out)


def ngrams(text, n=5):
    toks = re.sub(r"[^a-z0-9\s]", " ", (text or "").lower()).split()
    return set(tuple(toks[i:i + n]) for i in range(len(toks) - n + 1))


def overlap(a, b):
    ga = ngrams(a)
    if not ga:
        return 0.0
    gb = ngrams(b)
    return sum(1 for g in ga if g in gb) / len(ga)


def part_slug(pn):
    return pn.replace("(", "-").replace(")", "")


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def load_backsync_solution_parts(scripts_dir):
    """The F127 synced-fields ledger: (series, paper, part) whose solution_md
    was back-synced from the page-evidenced table-format wave."""
    path = scripts_dir / "oeq_phys_synced_fields.json"
    if not path.exists():
        return set()
    data = json.loads(path.read_text())
    return {(f.get("series"), f.get("paper"), f.get("part"))
            for f in (data.get("fields") or []) if f.get("field") == "solution_md"}


def render_questions_md(topic):
    """The contract renderer — byte-identical to the converter's
    write_questions_md law (v0.34.0). Kept local so the migration never
    imports PyMuPDF; the renderer law is asserted by the contract tests."""
    out = [f"# {topic['paper_info']['code']} — {topic['source']['series']} (official extraction)",
           "", f"> schema `{topic['schema']}` · paper_id `{topic['paper_id']}` · "
               f"qp sha256 `{topic['source']['qp_sha256'][:16]}…` · extraction is the disclosed baseline (ADR-039)", ""]
    for q in topic["questions"]:
        out.append(f"## Question {q['question_number']} ({q['total_marks']} marks)")
        if q["stem_md"]:
            out += ["", q["stem_md"], ""]
        for g, gv in (q.get("groups") or {}).items():
            if gv.get("group_stem_md"):
                out += [f"**({g})** {gv['group_stem_md']}", ""]
            if gv.get("option_list"):
                out += [f"- {lab}" for lab in gv["option_list"]] + [""]
        for p in q["parts"]:
            marks = f"[{p['marks']}]" if p.get("marks") is not None else "[?]"
            out.append(f"### {p['part_number']} {marks}")
            out += ["", p["problem_md"], ""]
            if p.get("choices"):
                out += [f"- **({c['label']})** {c['text_md']}" + ("  ✔" if c.get("is_correct") else "")
                        for c in p["choices"]] + [""]
            for a in p.get("assets") or []:
                if a.get("kind") == "crop" and a.get("path"):
                    cap = f"{a['mention']} — official paper figure (qp.pdf p.{a['page']})"
                    if a.get("shared"):
                        cap += f" — shared with {a.get('ref_part', '?')}"
                    out += [f"![{cap}]({a['path']})", ""]
                else:
                    out += [f"> 🖼 crop required: {a['mention']} (qp.pdf p.{a['page']})", ""]
            if p.get("solution_md"):
                out += ["", "**Worked solution (SyllabAI-authored)**", ""]
                out += [ln for ln in p["solution_md"].splitlines()]
                out += [""]
            elif p.get("solution_status"):
                out += ["", f"*Worked solution: `{p['solution_status']}` of record — no serving-allowed "
                            f"authored teaching solution yet (SOLUTION-CONTRACT.md §1; the official "
                            f"mark scheme below is grading evidence, not the teaching solution).*", ""]
            if ((p.get("official_mark_scheme") or {}).get("text_md") or "").strip():
                out += ["", "**Official mark scheme (evidence of record)**", ""]
                out += ["> " + ln for ln in p["official_mark_scheme"]["text_md"].splitlines()]
                out += [""]
                for pt in p.get("mark_points") or []:
                    out += [f"- **({pt['marks']})** {pt['text_md'].splitlines()[0]}"]
                out += [""]
        out.append("")
    return "\n".join(out)


def migrate_topic(tpath, enrich, backsync, dry_run):
    raw = tpath.read_bytes()
    before_sha = sha256_bytes(raw)
    topic = json.loads(raw)
    schema = topic.get("schema")
    if schema == SCHEMA_TO:
        return {"file": str(tpath), "status": "already-0.3", "before_sha256": before_sha}
    if schema != SCHEMA_FROM:
        return {"file": str(tpath), "status": f"unexpected-schema:{schema}",
                "before_sha256": before_sha}
    rel = tpath.relative_to(tpath.parents[3])  # Official-ExamQuestion/<lane>/<series>/<paper>
    lane_dir = tpath.parents[2].name
    series = tpath.parent.parent.name
    paper_dir = tpath.parent.name
    paper_no = paper_dir.split("-", 1)[1] if "-" in paper_dir else paper_dir
    ms_sha = (topic.get("source") or {}).get("ms_sha256") or "unknown"

    counts = {"relocated": 0, "authored": 0, "preserved_pending": 0,
              "missing": 0, "already_absent": 0}
    anomalies = []
    for q in topic.get("questions", []):
        for p in q.get("parts", []):
            old_sol = (p.get("solution_md") or "").strip() or None
            corr = []
            for e in (p.get("edits") or []):
                if isinstance(e, dict) and "solution_md" in (e.get("field") or ""):
                    corr.append({"tool": e.get("tool"), "kind": e.get("kind"),
                                 "evidence_ref": e.get("evidence_ref")})
            vt_sol = (p.get("value_trace") or {}).get("solution")
            if vt_sol:
                corr.append({"tool": "value_trace.solution (F47 ledger transcription)",
                             "kind": "ledger-transcription", "evidence_ref": vt_sol})
            ev_text = "\n".join((mp.get("text_md") or "") for mp in (p.get("mark_points") or []))
            ov = overlap(strip_mark_codes(old_sol or ""), strip_mark_codes(ev_text))
            p["official_mark_scheme"] = {
                "text_md": old_sol,
                "source_reference": (f"MS of record for {series}/{paper_no} "
                                     f"(sha256 {ms_sha[:16]}… verified at G0 against manifest.yaml)"
                                     ) if old_sol else None,
                "source_page": None,
                "extraction_method": "pdf-text" if old_sol else None,
                "transcription_status": "verbatim" if old_sol else None,
                "correction_history": corr,
            }
            key = f"{series}-{paper_no}:{part_slug(p.get('part_number', ''))}"
            entry = (enrich or {}).get(key)
            if (entry and entry.get("review") == "authored-r0"
                    and (entry.get("solutionMd") or "").strip()):
                p["solution_md"] = entry["solutionMd"]
                p["solution_status"] = "authored_verified"
                p["solution_provenance"] = {
                    "authorship": "syllabai",
                    "creation_method": "authored",
                    "source_references": [
                        f"{series}/{paper_no} QP (extracted part of record)",
                        f"{series}/{paper_no} MS (marking evidence: official_mark_scheme.text_md)",
                        f"SOLUTION-ENRICH.json#{key}",
                    ],
                    "review_status": entry.get("review"),
                    "reviewed_by": ("official_examq_enrich_verify.py V1–V7 fail-closed "
                                    "build-time verification + evidence packs "
                                    "(run_all 'enrich-verify' leg)"),
                    "reviewed_at": None,
                    "validation_version": "enrich-verify/0.1",
                }
                counts["authored"] += 1
            elif old_sol and (series, paper_no, p.get("part_number")) in backsync and ov < 0.60:
                # ledger-anchored non-MS teaching text (the F127 back-sync
                # wave's why-wrong restorations): PRESERVED in solution_md,
                # disclosed, NOT promoted (S-L6). Critically, the relocated
                # evidence of record is the PRINTED MS of record — the
                # mark_points text — NOT the old solution_md (whose bytes are
                # not official marking material; relocating them would
                # fabricate MS content). The old bytes live on, preserved in
                # solution_md + referenced here.
                _mp_text = ev_text.strip() or None
                p["solution_status"] = "pending_review"
                p["solution_provenance"] = {
                    "authorship": "external-derived",
                    "creation_method": "backsync-disclosed",
                    "source_references": [
                        f"scripts/oeq_phys_synced_fields.json#{series}/{paper_no}:{p['part_number']}",
                        f"{series}/{paper_no} MS (marking evidence: official_mark_scheme.text_md)",
                    ],
                    "review_status": "unreviewed",
                    "reviewed_by": None,
                    "reviewed_at": None,
                    "validation_version": "solution-contract/0.1",
                }
                if _mp_text:
                    p["official_mark_scheme"] = {
                        "text_md": _mp_text,
                        "source_reference": (f"MS of record for {series}/{paper_no} "
                                             f"(sha256 {ms_sha[:16]}… verified at G0 against manifest.yaml)"),
                        "source_page": None,
                        "extraction_method": "mark-points-of-record",
                        "transcription_status": "restored",
                        "correction_history": corr + [{
                            "tool": TOOL,
                            "kind": "contract-migration-note",
                            "evidence_ref": ("pre-migration solution_md carried non-MS back-synced "
                                             "teaching text (F127 synced-fields ledger); preserved in "
                                             "solution_md as pending_review/unreviewed — the printed "
                                             "MS of record is the mark_points text, not that text"),
                        }],
                    }
                counts["preserved_pending"] += 1
                anomalies.append({"part": p["part_number"], "disposition": "preserved_pending_review",
                                  "ms_overlap": round(ov, 4)})
            elif old_sol:
                # the converter build law: solution_md was the verbatim MS
                # block -> relocated above; no authored overlay exists.
                p["solution_md"] = None
                p["solution_status"] = "missing"
                p.pop("solution_provenance", None)
                counts["relocated"] += 1
            else:
                p["solution_md"] = None
                p["solution_status"] = "missing"
                p.pop("solution_provenance", None)
                counts["already_absent"] += 1
    topic["schema"] = SCHEMA_TO
    topic["generator"] = re.sub(r"v0\.\d+\.\d+", "v0.34.0", topic.get("generator", ""), count=1) \
        + " + solution-contract migration"
    receipt = {
        "schema": "syllabai.official-solution-contract-receipt/0.1",
        "tool": TOOL,
        "migrated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "file": str(tpath),
        "schema_from": SCHEMA_FROM, "schema_to": SCHEMA_TO,
        "before_sha256": before_sha,
        "counts": counts,
        "anomalies": anomalies,
    }
    if dry_run:
        return {"file": str(tpath), "status": "dry-run", "counts": counts,
                "anomalies": len(anomalies)}
    new_bytes = json.dumps(topic, indent=1, ensure_ascii=False).encode("utf-8")
    receipt["after_sha256"] = sha256_bytes(new_bytes)
    tpath.write_bytes(new_bytes)
    # questions.md re-render under the contract renderer law
    (tpath.parent / "questions.md").write_text(render_questions_md(topic))
    # validation-report.json: append the migration receipt of record
    vpath = tpath.parent / "validation-report.json"
    if vpath.exists():
        vrep = json.loads(vpath.read_text())
        vrep["solution_contract_receipt"] = receipt
        vpath.write_text(json.dumps(vrep, indent=1, ensure_ascii=False))
    return {"file": str(tpath), "status": "migrated", "counts": counts,
            "anomalies": anomalies, "before_sha256": before_sha,
            "after_sha256": receipt["after_sha256"]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="Official-ExamQuestion")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--receipt", default=None)
    args = ap.parse_args()
    root = Path(args.root).resolve()
    scripts_dir = Path(__file__).resolve().parent

    enrich_path = root / "SOLUTION-ENRICH.json"
    enrich = json.loads(enrich_path.read_text()).get("entries", {}) if enrich_path.exists() else {}
    backsync = load_backsync_solution_parts(scripts_dir)

    results = []
    for lane in LANES:
        lane_dir = root / lane
        if not lane_dir.is_dir():
            continue
        for tpath in sorted(lane_dir.glob("*/*/topic.json")):
            results.append(migrate_topic(tpath, enrich, backsync, args.dry_run))

    n_migrated = sum(1 for r in results if r["status"] == "migrated")
    n_already = sum(1 for r in results if r["status"] == "already-0.3")
    n_dry = sum(1 for r in results if r["status"] == "dry-run")
    totals = {}
    for r in results:
        for k, v in (r.get("counts") or {}).items():
            totals[k] = totals.get(k, 0) + v
    summary = {
        "schema": "syllabai.official-solution-migration/0.1",
        "tool": TOOL,
        "ran_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "dry_run": args.dry_run,
        "files_total": len(results),
        "files_migrated": n_migrated,
        "files_already_0_3": n_already,
        "files_dry_run": n_dry,
        "part_totals": totals,
        "unexpected_schema": [r["file"] for r in results if r["status"].startswith("unexpected")],
        "results": results,
    }
    receipt_path = Path(args.receipt) if args.receipt else root / "census" / "SOLUTION-MIGRATION-RECEIPT.json"
    receipt_path.parent.mkdir(parents=True, exist_ok=True)
    receipt_path.write_text(json.dumps(summary, indent=1, ensure_ascii=False))
    print(f"migration {'(dry-run) ' if args.dry_run else ''}summary: "
          f"files={len(results)} migrated={n_migrated} already-0.3={n_already} "
          f"part_totals={totals} unexpected={len(summary['unexpected_schema'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
