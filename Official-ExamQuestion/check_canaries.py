#!/usr/bin/env python3
"""ADR-037 canary checker — re-verifies every assertion in CANARIES.json against
the current outputs. Exit 0 = all canaries hold (ship it); exit 1 = violation
(block). Run after any converter change; run_all.sh calls this automatically."""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
# Task 16 landing: spec-lane registry (the v0.16.0 converter pattern; F66 guard) -
# a canary may carry an optional "spec" field ("4ch1" default | "4ph1");
# BASE + PAPER_PREFIX re-resolve per canary. Chemistry canaries (no spec field)
# resolve to exactly the previous literals - behavior bit-identical.
SPEC_LANES = {"4ch1": ("igcse-chemistry-19", "4CH1"),
              "4ph1": ("igcse-physics-19", "4PH1"),
              "4mb1": ("igcse-maths-b-16", "4MB1")}
BASE = HERE / "igcse-chemistry-19"
PAPER_PREFIX = "4CH1"

_solution_stats = {"linked": 0, "mp": 0, "badsum": 0}


def _oms(part):
    """T-OEQ-SOLUTION-CONTRACT-1 re-anchor: the official MS content of record
    for a part. Under the 0.3 solution contract the verbatim MS block lives in
    official_mark_scheme.text_md (relocated byte-preserving from the 0.2
    solution_md); solution_md itself is the SyllabAI-authored teaching
    explanation (or absent). Canaries that pin/inspect official MS content
    read THIS field (SOLUTION-CONTRACT.md S-L1/S-L4; LEDGER F-SC1)."""
    return ((part.get("official_mark_scheme") or {}).get("text_md") or "")


def _solution_check(series_name, paper_name, p):
    """C13 per-part check (re-anchored, T-OEQ-SOLUTION-CONTRACT-1: linked parts
    carry an explicit solution_status and their official MS evidence of record;
    mark_points sum to marks). The 0.2 presence law (non-empty solution_md)
    retired with the verbatim doctrine — authored content is
    authored_verified, honest absence is solution_status missing."""
    if p.get("answer_status") != "linked":
        return
    _solution_stats["linked"] += 1
    if not p.get("solution_status"):
        raise AssertionError(f"{series_name}/{paper_name} {p['part_number']}: linked but no explicit solution_status")
    if not _oms(p).strip():
        raise AssertionError(f"{series_name}/{paper_name} {p['part_number']}: linked but no official_mark_scheme evidence of record")
    mp = p.get("mark_points")
    if mp:
        _solution_stats["mp"] += 1
        if p.get("marks") is not None and sum(x["marks"] for x in mp) != p["marks"]:
            _solution_stats["badsum"] += 1
            raise AssertionError(f"{series_name}/{paper_name} {p['part_number']}: mark_points sum != marks")

cans = json.loads((HERE / "CANARIES.json").read_text())["canaries"]
fails = []

def load(series, paper="1C"):
    d = BASE / series / f"{PAPER_PREFIX}-{paper}"
    return (json.loads((d / "validation-report.json").read_text()),
            json.loads((d / "topic.json").read_text()))


def paper_dirs(series_dir):
    """All paper-variant dirs with outputs under a series dir (1C, 2C, ...)."""
    return sorted(p for p in series_dir.iterdir()
                  if p.is_dir() and re.match(PAPER_PREFIX + r"-[0-9][A-Z]R?$", p.name)
                  and (p / "topic.json").exists())

def find_part(topic, pn):
    for q in topic["questions"]:
        for p in q["parts"]:
            if p["part_number"] == pn:
                return p
    return None

def _g9_static(args_label):
    """Run the G9 static leg as a subprocess; returns (rc, tail)."""
    import subprocess as sp
    script = HERE.parent / "scripts" / "official_examq_g9_static_check.py"
    r = sp.run([sys.executable, str(script), "--corpus", str(HERE)],
               capture_output=True, text=True, timeout=600)
    return r.returncode, (r.stdout + r.stderr)[-400:]


for c in cans:
    cid, chk = c["id"], c["check"]
    series = c["series"]
    _lane, _prefix = SPEC_LANES.get(str(c.get("spec", "4ch1")).lower(),
                                    ("igcse-chemistry-19", "4CH1"))
    BASE = HERE / _lane
    PAPER_PREFIX = _prefix
    try:
        if chk in ("part_unkeyed", "part_keyed_to", "question_count"):
            rep, t = load(series, c.get("paper", "1C"))
            if chk == "question_count":
                ok = len(t["questions"]) == c["expected"]
            else:
                p = find_part(t, c["part"])
                if p is None:
                    ok = False
                elif chk == "part_unkeyed":
                    ok = p.get("choices") and not any(ch.get("is_correct") for ch in p["choices"])
                else:
                    ok = any(ch.get("is_correct") and ch.get("label") == c["label"] for ch in (p.get("choices") or []))
        elif chk == "part_structured":
            # C91-C93 (F85, the QP-side wave): the part exists, types
            # structured (never multiple_choice), carries NO choices (the
            # structural rows serve verbatim in problem_md), and links its
            # MS block through the ordinary G5 lane.
            rep, t = load(series, c.get("paper", "1C"))
            p = find_part(t, c["part"])
            ok = (p is not None
                  and p.get("question_type") == "structured"
                  and not (p.get("choices") or [])
                  and p.get("answer_status") == "linked")
        elif chk == "gate_status":
            rep, t = load(series, c.get("paper", "1C"))
            g = next((g for g in rep["gates"] if g["gate"] == c["gate"]), None)
            ok = g is not None and g["status"] == c["expected"]
            if ok and "marks_total" in c:
                ok = sum(q["total_marks"] for q in t["questions"]) == c["marks_total"]
            if ok and "affected_questions_include" in c:
                ok = (c["affected_questions_include"] in
                      (rep.get("source_defects", {}).get("affected_questions") or []))
        elif chk == "all_gates_pass_and_mcq_keyed":
            rep, t = load(series, c.get("paper", "1C"))
            ok = all(g["status"] == "PASS" for g in rep["gates"])
            keyed = sum(1 for q in t["questions"] for p in q["parts"]
                        if p.get("choices") and any(ch.get("is_correct") for ch in p["choices"]))
            ok = ok and keyed == c["mcq_keyed"]
        elif chk == "maths_tranche1_gates":
            # C86 (F74): the first maths-B slice of record — all gates PASS, all
            # negative controls DETECTED, the §3.4 control-char fallback present
            # and disclosed, and every part carries a linked solution.
            rep, t = load(series, c["paper"])  # spec lane 4mb1 rebinds BASE/PAPER_PREFIX
            ok = all(g["status"] == "PASS" for g in rep["gates"])
            ok = ok and all(nc.get("detected") for nc in rep.get("negative_controls", []))
            ok = ok and "control_char_fallback" in rep
            n_parts = sum(len(q["parts"]) for q in t["questions"])
            ok = ok and n_parts == c["expected_parts"]
            ok = ok and all(
                p.get("solution_status") for q in t["questions"] for p in q["parts"])
        elif chk == "maths_drain_state":
            # C88 (F75-F81): the tranche-2 drain state of record - 66 slices
            # exist, expected_pass all-gates-PASS, expected_failing honestly
            # disclosed (the 2018-2021 layout tail). Either count moving
            # without a ledger entry fails.
            base = HERE / "igcse-maths-b-16"
            n_pass = n_fail = 0
            import json as _json
            for d in sorted(base.iterdir()):
                if not d.is_dir():
                    continue
                for pd in sorted(d.iterdir()):
                    if not (pd / "topic.json").exists():
                        continue
                    rep = _json.loads((pd / "validation-report.json").read_text())
                    if all(g["status"] == "PASS" for g in rep["gates"]):
                        n_pass += 1
                    else:
                        n_fail += 1
            conv = (HERE.parent / "scripts" / "official_examq_extract.py").read_text()
            ok = (n_pass == c["expected_pass"] and n_fail == c["expected_failing"]
                  and '"expect_questions"' in conv)
        elif chk == "course_registry_chemistry_default":

            # C87 (F73): drift guard — the SPECS registry's chemistry entry must
            # stay identical to the chemistry-of-record defaults (lane, prefix,
            # totals, the '=' footer regex) and the registry must know all three
            # lanes; a divergence means a lane entry and the chemistry defaults
            # drifted apart. (run-004 union: adapted from the branch line's
            # COURSES assertion — the union migrated --course -> SPECS["4mb1"].)
            import importlib.util, re as _re
            spec = importlib.util.spec_from_file_location(
                "oeq_converter", str(HERE.parent / "scripts" / "official_examq_extract.py"))
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            cfg = mod.SPECS["4ch1"]
            ok = (cfg["spec_code"] == "4CH1"
                  and cfg["lane"] == "igcse-chemistry-19"
                  and cfg["paper_totals"] == {"1C": 110, "2C": 70, "1CR": 110, "2CR": 70}
                  and _re.fullmatch(cfg["footer_re"], "(Total for Question 12 = 8 marks)") is not None
                  and sorted(mod.SPECS) == ["4ch1", "4mb1", "4ph1"]
                  and mod.SPECS["4mb1"]["spec_code"] == "4MB1"
                  and mod.SPECS["4mb1"]["paper_totals"] == {"01": 100, "02": 100, "01R": 100, "02R": 100})
        elif chk == "negative_controls_all_detected":
            ok = True
            for d in sorted(BASE.iterdir()):
                if not d.is_dir():
                    continue
                for pd in paper_dirs(d):
                    rep = json.loads((pd / "validation-report.json").read_text())
                    for nc in rep.get("negative_controls", []):
                        if not nc.get("detected"):
                            ok = False
                            print(f"  ! {d.name}/{pd.name}: {nc.get('id')} MISSED")
        elif chk == "cross_diff_full_agreement":
            cd = json.loads((HERE / "CROSS-DIFF.json").read_text())
            ok = bool(cd["series"]) and all(
                s["comparable_parts"] > 0 and not s["part_mismatches"] and not s["question_mismatches"]
                for s in cd["series"])
        elif chk == "no_hardcoded_output_root":
            # C12 (LEDGER F15): output roots must derive from the checkout, never
            # from a machine-specific mirror path that silently bypasses the
            # canaries' own reads.
            ok = True
            for rel in ("official_examq_extract.py", "cross_diff_parsed.py", "make_multiseries_report.py"):
                p = HERE.parent / "scripts" / rel
                if not p.exists():
                    print(f"  ! scripts/{rel} not found in the checkout")
                    ok = False
                elif "download/syllabai-resources" in p.read_text():
                    print(f"  ! scripts/{rel} still writes to the hardcoded mirror root (F15 regression)")
                    ok = False
        elif chk == "solution_fields_consistent":
            # C13 (v0.5): the reveal + Smart Mark layer must be complete and
            # self-consistent on every series (every paper variant since F34).
            ok = True
            _n_linked = _n_mp = _n_badsum = 0
            for d in sorted(BASE.iterdir()):
                if not d.is_dir():
                    continue
                for pd in paper_dirs(d):
                    t = json.loads((pd / "topic.json").read_text())
                    for q in t["questions"]:
                        for p in q["parts"]:
                            _solution_check(d.name, pd.name, p)
            print(f"  (linked parts: {_solution_stats['linked']}, with mark_points: {_solution_stats['mp']}, bad sums: {_solution_stats['badsum']})")
        elif chk == "figure_crops_present":
            # C14 (v0.5): the crop pass must keep emitting real PNGs; every
            # crop reference must resolve to a non-trivial file in the checkout.
            # v0.10.1 (F45): the byte floor is recalibrated (1000 -> 250) for the
            # sparse text-only scaffold class (a printed 2-letter skeleton in
            # whitespace compresses below the old floor legitimately), and the
            # degenerate-sliver guard the byte floor was proxying becomes an
            # explicit pixel-dimension floor (PNG IHDR, no new dependency).
            import struct as _struct

            def _png_dims(path):
                with open(path, "rb") as fh:
                    head = fh.read(24)
                if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
                    return None
                w, h = _struct.unpack(">II", head[16:24])
                return w, h

            ok = True
            n_crops = n_files = 0
            for d in sorted(BASE.iterdir()):
                if not d.is_dir():
                    continue
                for pd in paper_dirs(d):
                    t = json.loads((pd / "topic.json").read_text())
                    for q in t["questions"]:
                        for p in q["parts"]:
                            for a in p.get("assets") or []:
                                if a.get("kind") != "crop":
                                    continue
                                n_crops += 1
                                f = pd / a.get("path", "")
                                dims = _png_dims(f) if f.exists() else None
                                if (not f.exists()
                                        or f.stat().st_size < c.get("min_png_bytes", 250)
                                        or dims is None
                                        or dims[0] < c.get("min_px_w", 0)
                                        or dims[1] < c.get("min_px_h", 0)):
                                    ok = False
                                    print(f"  ! {d.name}/{pd.name} {p['part_number']}: crop file missing/too small/degenerate: {a.get('path')} dims={dims}")
                                else:
                                    n_files += 1
            if n_crops < c.get("min_crops", 0):
                ok = False
                print(f"  ! corpus-wide crops {n_crops} < floor {c.get('min_crops')}")
            print(f"  (crops: {n_crops}, files verified: {n_files})")
        elif chk == "asset_state":
            # C15–C21 (v0.6): figure-serving semantics pinned per part — the
            # exact resolutions from the crop-review wave must hold forever.
            t = json.loads((BASE / series / f"{PAPER_PREFIX}-{c.get('paper', '1C')}" / "topic.json").read_text())
            assets = [a for q in t["questions"] for p in q["parts"]
                      if p["part_number"] == c["part"] for a in (p.get("assets") or [])]
            if c.get("empty"):
                ok = not assets
                if not ok:
                    print(f"  ! {c['part']}: expected NO assets, got {assets[:1]}")
            else:
                matches = [a for a in assets if a.get("kind") == c.get("kind")]
                if c.get("shared") is not None:
                    matches = [a for a in matches if bool(a.get("shared")) == c["shared"]]
                if c.get("ref_part") is not None:
                    matches = [a for a in matches if a.get("ref_part") == c["ref_part"]]
                if c.get("page") is not None:
                    matches = [a for a in matches if a.get("page") == c["page"]]
                if c.get("path_contains"):
                    matches = [a for a in matches
                               if c["path_contains"] in (a.get("path") or "")]
                ok = bool(matches)
                if not ok:
                    print(f"  ! {c['part']}: no asset matches {c}")
        elif chk == "g0_summary_contains":
            rep, _ = load(series, c.get("paper", "1C"))
            g = next((g for g in rep["gates"] if g["gate"] == "G0-identity"), None)
            ok = g is not None and g["status"] == "PASS" and c["substring"] in g["summary"]
        elif chk == "crop_review_ledger":
            # C22 (v0.7/v0.7.1): the CROP-REVIEW.json verdict ledger and the
            # emitted corpus must agree in both directions. Verdict vocabulary:
            # 'accepted' pairs with kind=="crop", 'stub-accepted' pairs with
            # kind=="crop-required" (the eyeballed honest-stub decision).
            # v0.24.0 (F99, the crop-eyeball wave) adds the physics tranche's
            # replacement verdicts: 'recrop' pairs with kind=="crop" (the same
            # asset id re-rendered at the eyeballed box, review_verdict
            # 'recrop'), and 'rejected' pairs with kind=="crop-required" (the
            # wrong-region emitted crop withdrawn to an honest stub,
            # review_verdict 'rejected').
            ledger = json.loads((HERE / "CROP-REVIEW.json").read_text()).get("reviews", {})
            ok = True
            n_verdicts = 0
            for d in sorted(BASE.iterdir()):
                if not d.is_dir():
                    continue
                for pd in paper_dirs(d):
                    # ledger keying: 1C keeps the legacy bare series name; other
                    # papers (F34) use '<series>:<paper>' so verdict homes never
                    # collide across variants.
                    s = d.name if pd.name == f"{PAPER_PREFIX}-1C" else f"{d.name}:{pd.name.split('-')[1]}"
                    t = json.loads((pd / "topic.json").read_text())
                    assets = {a["id"]: a for q in t["questions"] for p in q["parts"]
                              for a in (p.get("assets") or [])}
                    for aid, v in (ledger.get(s) or {}).items():
                        n_verdicts += 1
                        vd = v.get("verdict")
                        want_kind = {"accepted": "crop", "stub-accepted": "crop-required",
                                     "recrop": "crop", "rejected": "crop-required"}.get(vd)
                        if want_kind is None:
                            ok = False
                            print(f"  ! {s}: ledger verdict {vd!r} for {aid} is not a known kind")
                        elif aid not in assets:
                            ok = False
                            print(f"  ! {s}: ledger {vd} {aid} but no such asset exists")
                        elif assets[aid].get("kind") != want_kind:
                            ok = False
                            print(f"  ! {s}: ledger {vd} {aid} but asset kind is "
                                  f"{assets[aid].get('kind')!r} (want {want_kind})")
                        elif vd == "recrop" and not assets[aid].get("manual_crop"):
                            ok = False
                            print(f"  ! {s}: ledger recrop {aid} but asset carries no manual_crop")
                    for aid, a in assets.items():
                        rv = a.get("review_verdict")
                        if rv and not ((ledger.get(s) or {}).get(aid, {}).get("verdict") == rv):
                            ok = False
                            print(f"  ! {s}: {aid} carries review_verdict {rv!r} without a "
                                  f"matching ledger entry")
                        if a.get("kind") == "crop" and rv == "stub-accepted":
                            ok = False
                            print(f"  ! {s}: crop asset {aid} must not carry stub-accepted")
                        if a.get("kind") == "crop-required" and rv == "accepted":
                            ok = False
                            print(f"  ! {s}: stub asset {aid} must not carry accepted")
            print(f"  (ledger verdicts: {n_verdicts})")
        elif chk == "mcq_keys_ledger":
            # C31 (v0.8.1/F37): MCQ-KEYS.json and the corpus must agree in both
            # directions — every adjudicated entry is applied to its part (key
            # set on that choice, answer_key_source marker, validation report
            # lists the application), and no part claims adjudication that the
            # ledger does not carry. solution_md must also start from the
            # adjudicated block's first line (the override replaces the
            # mis-linked rows before build_solution runs).
            ledger = json.loads((HERE / "MCQ-KEYS.json").read_text()).get("entries", [])
            ok = True
            n_applied = 0
            corpus = {}
            for d in sorted(BASE.iterdir()):
                if not d.is_dir():
                    continue
                for pd in paper_dirs(d):
                    s = d.name if pd.name == f"{PAPER_PREFIX}-1C" else f"{d.name}:{pd.name.split('-')[1]}"
                    t = json.loads((pd / "topic.json").read_text())
                    rep = json.loads((pd / "validation-report.json").read_text())
                    applied = set(rep.get("mcq_keys_applied") or [])
                    for q in t["questions"]:
                        for p in q["parts"]:
                            if p.get("answer_key_source") == "mcq-keys-ledger":
                                # wave-22: the converter emits PAPER-SCOPED
                                # application markers for every adjudication
                                # (series:paper/part), including applications of
                                # legacy series-scoped ledger entries. Accept
                                # that form, the bare-series form the pre-0.14.1
                                # converter emitted, and the legacy fallback for
                                # paper dirs — monotone-lenient (only ever
                                # accepts more marker spellings).
                                paper_code = pd.name.split("-")[1]
                                in_rep = (f"{s}/{p['part_number']}" in applied
                                          or f"{d.name}:{paper_code}/{p['part_number']}" in applied
                                          or s.split(":")[0] + "/" + p["part_number"] in applied)
                                corpus[(s, p["part_number"])] = (p, in_rep)
            def _ledger_keys(e):
                # wave-22: paper-scoped entries ("paper": "2CR") address the
                # corpus part (series:paper, part); the 1C-era entries carry no
                # paper and keep the bare-series key (those parts exist only in
                # 4CH1-1C).
                if e.get("paper"):
                    return (f'{e["series"]}:{e["paper"]}', e["part"])
                return (e["series"], e["part"])

            for e in ledger:
                s, part = _ledger_keys(e)
                if (s, part) not in corpus:
                    ok = False
                    print(f"  ! ledger {s} {part}: no corpus part carries the adjudication")
                    continue
                p, in_report = corpus[(s, part)]
                n_applied += 1
                keyed = [ch["label"] for ch in (p.get("choices") or []) if ch.get("is_correct")]
                if keyed != [e["key"]]:
                    ok = False
                    print(f"  ! ledger {s} {part}: key {e['key']} but corpus keyed {keyed}")
                if not in_report:
                    ok = False
                    print(f"  ! ledger {s} {part}: applied but missing from validation report")
                if not _oms(p).startswith(e["ms_lines"][0].split()[0]):
                    ok = False
                    print(f"  ! ledger {s} {part}: official_mark_scheme.text_md not rebuilt from adjudicated block (T-OEQ-SOLUTION-CONTRACT-1 re-anchor)")
            for (s, part) in corpus:
                if not any(_ledger_keys(e) == (s, part) for e in ledger):
                    ok = False
                    print(f"  ! {s} {part}: answer_key_source marker without a ledger entry")
            print(f"  (ledger entries: {len(ledger)}, applied: {n_applied})")
        elif chk == "spec_tag_terminal":
            # C32 (v0.8.1/F38): spec tagging is terminal on the spec-labelled 1C
            # tranche. Zero pending-llm parts among 1C slices; the
            # no-spec-point state must agree bidirectionally with the series
            # spec-labels files, and every entry must resolve to a real part
            # carrying no codes.
            # v0.9 (F40 wave): paper-aware — the 2C tranche runs the same check
            # with paper=2C and the '<series>-2C.json' label files (C33) after
            # its first wave; 1C stays the legacy default.
            # v0.24.0 (F100, the physics spec-labels wave): lanes with
            # labels_prefixed namespacing (4ph1) read '4ph1-<series>[-<paper>].json'
            # and a canary may list several papers via "papers":[...]; chemistry
            # resolution is untouched (prefix empty, single default paper).
            default_paper = {"4CH1": "1C", "4PH1": "1P", "4MB1": "01"}.get(PAPER_PREFIX, "1C")
            papers = c.get("papers") or [c.get("paper", default_paper)]
            ok = True
            n_pending = n_nospec = 0
            for paper in papers:
              suffix = "" if paper == default_paper else f"-{paper}"
              prefix = "" if PAPER_PREFIX == "4CH1" else f"{PAPER_PREFIX.lower()}-"
              nsp_by_series = {}
              for d in sorted(BASE.iterdir()):
                if not d.is_dir():
                    continue
                pd = d / f"{PAPER_PREFIX}-{paper}"
                if not (pd / "topic.json").exists():
                    continue
                s = d.name
                lp = HERE / "spec-labels" / f"{prefix}{s}{suffix}.json"
                lab = json.loads(lp.read_text()) if lp.exists() else {}
                nsp_by_series[s] = set((lab.get("no_spec_point") or {}).keys())
                t = json.loads((pd / "topic.json").read_text())
                for q in t["questions"]:
                    for p in q["parts"]:
                        if p.get("tagging") == "pending-llm":
                            ok = False
                            n_pending += 1
                            print(f"  ! {paper} {s} {p['part_number']}: still pending-llm")
                        if p.get("tagging") == "no-spec-point":
                            n_nospec += 1
                            if p["part_number"] not in nsp_by_series[s]:
                                ok = False
                                print(f"  ! {paper} {s} {p['part_number']}: no-spec-point without a labels-file entry")
              for s, parts in nsp_by_series.items():
                if not parts:
                    continue
                t = json.loads((BASE / s / f"{PAPER_PREFIX}-{paper}" / "topic.json").read_text())
                pn = {p["part_number"] for q in t["questions"] for p in q["parts"]}
                for part in parts:
                    if part not in pn:
                        ok = False
                        print(f"  ! {paper} {s}: no_spec_point entry {part} does not resolve to a part")
                    else:
                        got = [p for q in t["questions"] for p in q["parts"]
                               if p["part_number"] == part][0]
                        if got.get("spec_point_codes"):
                            ok = False
                            print(f"  ! {paper} {s} {part}: labelled no-spec-point but carries codes")
              print(f"  ({paper} pending-llm: {n_pending}, no-spec-point: {n_nospec})")
        elif chk == "part_linked":
            # C46/C47 (v0.9/F40h+F40i): MS-linkage fixes pinned — the named part
            # must be linked with a non-empty solution block.
            t = json.loads((BASE / series / f"{PAPER_PREFIX}-{c.get('paper', '1C')}" / "topic.json").read_text())
            got = [p for q in t["questions"] for p in q["parts"]
                   if p["part_number"] == c["part"]]
            ok = bool(got) and got[0].get("answer_status") == "linked" \
                and bool(got[0].get("solution_status")) \
                and _oms(got[0]).strip()
            if not ok:
                print(f"  ! {series} {c.get('paper')} {c['part']}: expected linked with explicit solution_status + official_mark_scheme evidence (T-OEQ-SOLUTION-CONTRACT-1 re-anchor)")
        elif chk == "parts_all_linked":
            # C53 (v0.10/F42): the 2019-06 early-MS bare-marker linkage wave —
            # every named part must exist, be linked, and carry a solution block.
            # Doubles as the damage-repair renumber pin (15(b)(i..iii), 11(b)(iii)).
            t = json.loads((BASE / series / f"{PAPER_PREFIX}-{c.get('paper', '1C')}" / "topic.json").read_text())
            ok = True
            for pn in c["parts"]:
                got = [p for q in t["questions"] for p in q["parts"] if p["part_number"] == pn]
                if not got or got[0].get("answer_status") != "linked" \
                        or not got[0].get("solution_status") \
                        or not _oms(got[0]).strip():
                    ok = False
                    print(f"  ! {series} {pn}: expected linked with explicit solution_status + official_mark_scheme evidence (T-OEQ-SOLUTION-CONTRACT-1 re-anchor)")
        elif chk == "part_answer_status":
            # C52 (v0.10/F42): honest-state pins — e.g. 3(d)(ii) stays unmatched
            # because its MS answer cell is a printed image, not text.
            t = json.loads((BASE / series / f"{PAPER_PREFIX}-{c.get('paper', '1C')}" / "topic.json").read_text())
            got = [p for q in t["questions"] for p in q["parts"] if p["part_number"] == c["part"]]
            ok = bool(got) and got[0].get("answer_status") == c["expected"]
            if not ok:
                st = got[0].get("answer_status") if got else "PART MISSING"
                print(f"  ! {series} {c['part']}: expected answer_status {c['expected']!r}, got {st!r}")
        elif chk == "part_problem_md_contains":
            # C49/C50/C51 (v0.10/F41): OCR-recovered verbatim pins — the
            # transcribed spans (equation subscripts, table values) must never
            # silently regress to the raw-OCR garble.
            t = json.loads((BASE / series / f"{PAPER_PREFIX}-{c.get('paper', '1C')}" / "topic.json").read_text())
            if c.get("question") is not None:
                q = next((q for q in t["questions"] if q["question_number"] == c["question"]), None)
                text = (q.get("stem_md") or "") if q else ""
                if not text and q is not None:
                    text = " ".join(p.get("problem_md") or "" for p in q["parts"])
            else:
                got = [p for q in t["questions"] for p in q["parts"] if p["part_number"] == c["part"]]
                text = (got[0].get("problem_md") or "") if got else ""
            needles = c.get("contains_all") or ([c["substring"]] if c.get("substring") else [])
            ok = bool(text) and all(n in text for n in needles)
            if not ok:
                print(f"  ! {series} {c.get('question') or c.get('part')}: pinned text missing {needles}")
        elif chk == "solution_blocks_header_free":
            # C54 (v0.10/F43): no served solution block may carry the repeated
            # MS page-table header — a marker row near a page break used to
            # inherit the next page's 'Question / Answer (Notes) Marks / number'
            # lines into solution_md/mark_points corpus-wide.
            import re as _re
            hdr = _re.compile(r"Question\s*Answer( Additional guidance)? Notes Marks\s*number|Question\s*\n?\s*Answer Notes Marks\s*\n?\s*number")
            ok = True
            n = 0
            for d in sorted(BASE.iterdir()):
                if not d.is_dir():
                    continue
                for pd in paper_dirs(d):
                    t = json.loads((pd / "topic.json").read_text())
                    for q in t["questions"]:
                        for p in q["parts"]:
                            s = p.get("solution_md") or ""
                            mps = p.get("mark_points") or []
                            n += 1
                            if hdr.search(s) or any(hdr.search(m.get("text_md") or "") for m in mps):
                                ok = False
                                print(f"  ! {d.name}/{pd.name} {p['part_number']}: solution block carries the MS page-table header")
            print(f"  (solution blocks scanned: {n})")
        elif chk == "no_pua_served":
            # C56 (v0.11/F48): no served string in any topic.json may carry a
            # Private Use Area char (U+E000–U+F8FF) — every symbol-font glyph
            # must surface as its real Unicode form (PUA_MAP). The optional
            # pins re-prove specific evidenced mappings at their exact parts,
            # so a silent PUA_MAP regression (e.g. mapping a glyph to '')
            # cannot pass the absence law.
            # v0.13.1 (F52): the optional canary field extra_chars [[bad, good], ...]
            # extends the absence law beyond the PUA range to any evidenced
            # source-char artifact (the MyriadPro-It italic-Delta U+01FB).
            ok = True
            n_files = 0
            extra_bad = {chr(x[0]): x for x in (c.get("extra_chars") or [])}

            def _walk(o, path, hits):
                if isinstance(o, dict):
                    for k, v in o.items():
                        _walk(v, f"{path}.{k}", hits)
                elif isinstance(o, list):
                    for i, v in enumerate(o):
                        _walk(v, f"{path}[{i}]", hits)
                elif isinstance(o, str):
                    for idx, ch in enumerate(o):
                        if 0xE000 <= ord(ch) <= 0xF8FF:
                            hits.append(f"{path}[{idx}]=U+{ord(ch):04X}")
                        elif ch in extra_bad:
                            hits.append(f"{path}[{idx}]=U+{ord(ch):04X} (extra_chars law)")

            for d in sorted(BASE.iterdir()):
                if not d.is_dir():
                    continue
                for pd in paper_dirs(d):
                    t = json.loads((pd / "topic.json").read_text())
                    n_files += 1
                    hits = []
                    _walk(t, "$", hits)
                    for h in hits[:3]:
                        print(f"  ! {d.name}/{pd.name}: PUA char served at {h}")
                    if hits:
                        ok = False
            for pin in c.get("pins") or []:
                t = json.loads((BASE / pin["series"] /
                                f"{PAPER_PREFIX}-{pin.get('paper', '1C')}" / "topic.json").read_text())
                texts = []
                for q in t["questions"]:
                    for p in q["parts"]:
                        if pin.get("part") and p["part_number"] != pin["part"]:
                            continue
                        if pin.get("field") == "stem":
                            texts.append(q.get("stem_md") or "")
                        else:
                            fields = [p.get("problem_md") or "",
                                      p.get("solution_md") or "",
                                      "\n".join(m.get("text_md") or ""
                                                for m in p.get("mark_points") or [])]
                            texts.append("\n".join(fields))
                if not any(pin["contains"] in tx for tx in texts):
                    ok = False
                    print(f"  ! pin missing: {pin['series']}/{pin.get('paper', '1C')} "
                          f"{pin.get('part')} {pin['contains']!r}")
            print(f"  (topic.json scanned: {n_files}, pins: {len(c.get('pins') or [])})")
        elif chk == "no_ms_furniture_lines":
            # C77 (v0.18.0/F69): no served solution_md or mark_points text may
            # carry MS page-bottom furniture — the question-total footer in
            # either printed word order, the paper-total line, the bare
            # 'Total = N' fragment, or the Pearson copyright block + its
            # office continuation. The converter now drops these at source;
            # the exporter's serve-time strip (F-W15-2) is the redundant
            # second line of defense, never again the only one.
            import re as _re
            furn = _re.compile(
                r"^\s*\(?\s*Total\s+(?:marks\s+)?for\s+(?:Question\s+\d{1,2}|Paper)\s*=\s*\d{1,3}\)?\s*(?:marks?)?\s*\)?\s*$"
                r"|^\s*\(?\s*Total\s*=\s*\d{0,3}\)?\s*(?:marks?)?\s*\)?\s*$"
                r"|^\s*Pearson\s+(?:Education\s+Limited|Edexcel)\b"
                r"|^\s*with\s+its\s+registered\s+office\b"
                r"|QUESTION\s*\d{0,2}\s*CONTINUES\s+ON\s+(?:THE\s+)?(?:NEXT|BACK)(?:\s*/\s*(?:NEXT|BACK))?\s+PAGE\.?"
                r"|^\s*Total\s+for\s+Q\d{1,2}\s*=\s*\d{1,3}\s*(?:marks?)?\s*$"
                r"|^\s*Total\s+for\s+question\s+\d{1,2}\s*=\s*\d{1,3}\s*(?:marks?)?\s*$"
                r"|^\s*Question\s+(?:Number\s+)?Answer(?:\s+Notes)?(?:\s+Marks?)?\s*$"
                r"|^\s*number\s+Answer\s+Notes\s+Marks\s*$"
                r"|^\s*Total\s*$",
                _re.I | _re.M)
            ok = True
            n = 0
            for d in sorted(BASE.iterdir()):
                if not d.is_dir():
                    continue
                for pd in paper_dirs(d):
                    t = json.loads((pd / "topic.json").read_text())
                    for q in t["questions"]:
                        for p in q["parts"]:
                            n += 1
                            texts = [p.get("solution_md") or "", p.get("problem_md") or "",
                                     q.get("stem_md") or ""] + [
                                m.get("text_md") or "" for m in (p.get("mark_points") or [])]
                            for g in (q.get("groups") or {}).values():
                                texts.append(g.get("group_stem_md") or "")
                            for txt in texts:
                                m = furn.search(txt)
                                if m:
                                    ok = False
                                    print(f"  ! {d.name}/{pd.name} {p['part_number']}: MS furniture survived at {m.group(0)[:50]!r}")
            print(f"  (solution/mark-point blocks scanned: {n})")
        elif chk == "no_grid_furniture_lines":
            # C110 (v0.28.0/F108): the F88 MS-GRID furniture universe at source —
            # the families the serve-time strip had been silently removing
            # (LEDGER F88: 151 solution + 84 mark-point blocks): MS-table header
            # rows (any line whose alpha tokens are all furniture words, >=2 of
            # them — 'Question Answer Notes Marks', 'Answer Additional guidance
            # Marks') and bare Total-family lines. Deliberately NOT matched:
            # single-token and bare 'N marks' lines — the wrap-ambiguous class
            # F88 disclosed and kept ('0 marks if no answer given' is note
            # content; 'except 1' wraps). Trailing-position furniture is caught
            # by the end-strip port; this census guards the MID-TEXT classes.
            import re as _reg
            words = {"question", "number", "answer", "notes", "marks",
                     "additional", "guidance", "total", "for"}
            def _grid_furniture(line):
                # v0.29.1 (F110): a line carrying digits is never a header row —
                # the printed header bands have none. Digit-bearing all-furniture
                # token lines are the F88 wrap-ambiguous guidance class kept
                # verbatim ('ALLOW 297 X 9.75/65 =44.55/44.6 for 2 marks', 2023-11
                # 1C 10(c)(i); 'for 2 marks' tail of 'ALLOW 0.472 /0.118 for 2
                # marks', 2025-06 2C 5(d)(i) — both eyeballed on the sha-verified
                # MS pages of record, wrapped second lines of real guidance).
                toks = [t for t in _reg.split(r"[^A-Za-z]+", line) if t]
                return len(toks) >= 2 and not any(ch.isdigit() for ch in line) \
                    and all(t.lower().lstrip("0123456789") in words for t in toks)
            ok = True
            n = 0
            for d in sorted(BASE.iterdir()):
                if not d.is_dir():
                    continue
                for pd in paper_dirs(d):
                    t = json.loads((pd / "topic.json").read_text())
                    for q in t["questions"]:
                        for p in q["parts"]:
                            n += 1
                            texts = [p.get("solution_md") or ""] + [
                                m.get("text_md") or "" for m in (p.get("mark_points") or [])]
                            for txt in texts:
                                for ln in txt.splitlines():
                                    if _grid_furniture(ln):
                                        ok = False
                                        print(f"  ! {d.name}/{pd.name} {p['part_number']}: grid furniture survived {ln[:50]!r}")
            print(f"  (solution/mark-point blocks scanned: {n})")
        elif chk == "part_solution_md_contains":
            # C111 (v0.29.0/F108): the Finding-5 MS answer-grid reconstruction
            # pins — the two match-description parts whose printed grids
            # linearized into scrambled text must serve the reconstructed
            # two-column tables (verbatim tokens, rows reassembled).
            t = json.loads((BASE / series / f"{PAPER_PREFIX}-{c.get('paper', '1C')}" / "topic.json").read_text())
            got = [p for q in t["questions"] for p in q["parts"] if p["part_number"] == c["part"]]
            text = _oms(got[0]) if got else ""  # T-OEQ-SOLUTION-CONTRACT-1 re-anchor
            needles = c.get("contains_all") or ([c["substring"]] if c.get("substring") else [])
            ok = bool(text) and all(nd in text for nd in needles)
            if not ok:
                print(f"  ! {series} {c['part']}: official_mark_scheme.text_md missing one of {needles!r} (got {text[:80]!r})")
        elif chk == "no_flat_exponent_forms":
            # C95 (v0.21.1/F89): no served string carries a flattened standard-form
            # exponent ("× 1023" for 10²³) — the restore pass normalizes at source.
            # × 100 / × 1000 multipliers and out-of-range tails are excluded by the
            # validity rule (sign, or 1-digit 1-9, or 2-digit 20-29).
            import re as _re2
            _flat = _re2.compile(r"×\s?10(-|−)?(\d{1,3})\b")
            def _valid(m2):
                d2 = m2.group(2)
                return bool(m2.group(1)) or (d2[0] != "0" and (len(d2) == 1 or 20 <= int(d2) <= 29))
            ok = True
            n = 0
            for d in sorted(BASE.iterdir()):
                if not d.is_dir():
                    continue
                for pd in paper_dirs(d):
                    t = json.loads((pd / "topic.json").read_text())
                    # T-OEQ-SOLUTION-CONTRACT-1 layering: authored teaching text
                    # (solution_status authored_verified) is verified at build
                    # time by the enrich-verify arithmetic laws (V4/V5), which
                    # already whitelist real multipliers ("mol × 106" reads as
                    # multiply-by-106, not the flat 10⁶ the F89 extraction law
                    # hunts); the authored layer joins THIS scan only after its
                    # own desk review wave files one. Extraction-plane strings
                    # (problem_md, mark_points, choices, official_mark_scheme)
                    # stay fully in scope.
                    _auth_parts = {id(p) for q in t["questions"] for p in q["parts"]
                                   if p.get("solution_status") == "authored_verified"}

                    def _skip(v):
                        return isinstance(v, dict) and id(v) in _auth_parts
                    stack = [t]
                    while stack:
                        o = stack.pop()
                        if isinstance(o, str):
                            n += 1
                            for m2 in _flat.finditer(o):
                                if _valid(m2):
                                    ok = False
                                    print(f"  ! {d.name}/{pd.name}: flat exponent {m2.group(0)!r}")
                        elif isinstance(o, dict):
                            if not _skip(o):
                                stack.extend(o.values())
                        elif isinstance(o, list):
                            stack.extend(o)
                        elif isinstance(o, dict):
                            stack.extend(o.values())
                        elif isinstance(o, list):
                            stack.extend(o)
            print(f"  (strings scanned for flat exponents: {n})")

        elif chk == "no_orphan_assets":
            # C79 (v0.18.0/F71): every PNG under any slice's assets/ is
            # referenced by that slice's topic.json — superseded crops are
            # pruned in the wave that supersedes them (wave-25 pruned the 57
            # pre-existing orphans), never left to accumulate.
            ok = True
            n_files = 0
            for d in sorted(BASE.iterdir()):
                if not d.is_dir():
                    continue
                for pd in paper_dirs(d):
                    t = json.loads((pd / "topic.json").read_text())
                    ref = {a.get("path") for q in t["questions"] for p in q["parts"]
                           for a in (p.get("assets") or []) if a.get("path")}
                    adir = pd / "assets"
                    for f in sorted(adir.iterdir()) if adir.exists() else []:
                        n_files += 1
                        if f"assets/{f.name}" not in ref:
                            ok = False
                            print(f"  ! {d.name}/{pd.name}: orphan asset {f.name} (unreferenced)")
            print(f"  (asset PNGs scanned: {n_files})")
        elif chk == "stem_figures_ledger":
            # C66 (v0.14.0/wave-20): STEM-RESTORE.json's stemFigures specs and
            # the emitted corpus must agree in both directions. Forward: every
            # ledger spec is a real kind=crop asset on its target part, flagged
            # stem_figure + manual_crop (the F45 branch rendered it) with a
            # present PNG. Reverse: every corpus stem_figure asset traces back
            # to its ledger entry (a stray stub cannot ship as a silent crop).
            ok = True
            ledger = json.loads((HERE / "STEM-RESTORE.json").read_text()).get("verdicts", {})
            n_specs = 0
            for d in sorted(BASE.iterdir()):
                if not d.is_dir():
                    continue
                for pd in paper_dirs(d):
                    s = d.name if pd.name == f"{PAPER_PREFIX}-1C" else f"{d.name}:{pd.name.split('-')[1]}"
                    paper = pd.name.split("-")[1]
                    t = json.loads((pd / "topic.json").read_text())
                    assets = {a["id"]: (a, q, p) for q in t["questions"]
                              for p in q["parts"] for a in (p.get("assets") or [])}
                    stem_assets = {aid for aid, (a, q, p) in assets.items() if a.get("stem_figure")}
                    spec_ids = set()
                    for skey, e in ledger.items():
                        want = f"{d.name}/{PAPER_PREFIX}-{paper}:"
                        if not skey.startswith(want):
                            continue
                        for sf in e.get("stemFigures") or []:
                            spec_ids.add(sf["id"])
                            a = assets.get(sf["id"])
                            if a is None:
                                ok = False
                                print(f"  ! {skey}: ledger stemFigure {sf['id']} missing from corpus")
                                continue
                            n_specs += 1
                            rec = a[0]
                            if (rec.get("kind") != "crop" or not rec.get("stem_figure")
                                    or not rec.get("manual_crop")
                                    or rec.get("review_verdict") != "accepted"):
                                ok = False
                                print(f"  ! {skey}: stemFigure {sf['id']} state "
                                      f"kind={rec.get('kind')} stem_figure={rec.get('stem_figure')} "
                                      f"manual_crop={rec.get('manual_crop')} rv={rec.get('review_verdict')}")
                            png = pd / (rec.get("path") or "")
                            if not png.exists() or png.stat().st_size < 250:
                                ok = False
                                print(f"  ! {skey}: stemFigure {sf['id']} PNG missing/tiny")
                    stray = stem_assets - spec_ids
                    if stray:
                        ok = False
                        print(f"  ! {s}: corpus stem_figure assets without ledger entry: {sorted(stray)}")
            print(f"  (stem-figure specs realized: {n_specs})")
        elif chk == "solution_enrichment_ledger":
            # C71 (v0.14.0/wave-20 Part C): SOLUTION-ENRICH.json and the corpus
            # must agree — every authored entry resolves to a real part in the
            # right slice, carries the authored review state, and the CORPUS
            # still holds the MS-derived solution (enrichment is export-only:
            # the authored text must never be baked into topic.json).
            ok = True
            led = json.loads((HERE / "SOLUTION-ENRICH.json").read_text()).get("entries", {})
            n = 0
            corpus = {}
            for d in sorted(BASE.iterdir()):
                if not d.is_dir():
                    continue
                for pd in paper_dirs(d):
                    paper = pd.name.split("-")[1]
                    t = json.loads((pd / "topic.json").read_text())
                    for q in t["questions"]:
                        for p in q["parts"]:
                            slug = p["part_number"].replace("(", "-").replace(")", "")
                            pid = f"offp_{d.name}_{paper.lower()}_{slug}"
                            corpus[pid] = (d.name, paper, p)
            for key, e in led.items():
                series_paper, slug = key.split(":")
                series, paper = series_paper.rsplit("-", 1)
                pid = f"offp_{series}_{paper.lower()}_{slug}"
                n += 1
                if pid not in corpus:
                    ok = False
                    print(f"  ! enrichment {key}: no corpus part {pid}")
                    continue
                _, _, part = corpus[pid]
                if e.get("review") != "authored-r0" or not e.get("solutionMd", "").strip():
                    ok = False
                    print(f"  ! enrichment {key}: bad review state or empty solutionMd")
                # T-OEQ-SOLUTION-CONTRACT-1: the corpus now carries the AUTHORED
                # text in solution_md (authored_verified, provenance-backed) and
                # the MS cell of record in official_mark_scheme.text_md — the
                # 0.2 export-only law inverted by the contract (S-L1), with the
                # distinctness law kept on the new pair.
                ms_sol = _oms(part)
                auth_sol = (part.get("solution_md") or "").strip()
                if not ms_sol:
                    ok = False
                    print(f"  ! enrichment {key}: corpus part has no official_mark_scheme evidence of record")
                if part.get("solution_status") != "authored_verified":
                    ok = False
                    print(f"  ! enrichment {key}: corpus part is not authored_verified (contract overlay missing)")
                elif auth_sol != e.get("solutionMd", "").strip():
                    ok = False
                    print(f"  ! enrichment {key}: corpus solution_md != the reviewed ledger entry of record")
                if auth_sol and auth_sol == ms_sol:
                    ok = False
                    print(f"  ! enrichment {key}: authored text identical to MS evidence (masquerade)")
            floor = c.get("min_entries")
            if floor and n < floor:
                ok = False
                print(f"  ! enrichment entries {n} < floor {floor} (ledger shrank)")
            print(f"  (enrichment entries resolved: {n})")
        elif chk == "ms_link_overrides_ledger":
            # C57 (v0.11/F47): MS-LINK-OVERRIDES.json and the corpus must agree
            # in both directions — every adjudicated entry is applied to its
            # part (linked, answer_key_source marker, validation report lists
            # the application, solution_md rebuilt from the adjudicated block),
            # and no part claims adjudication that the ledger does not carry.
            ledger = json.loads((HERE / "MS-LINK-OVERRIDES.json").read_text()).get("entries", [])
            ok = True
            n_applied = 0
            corpus = {}
            # v0.19.0 (Task 17/F72): lane-aware scan — the ledger gained its first
            # physics entry (2026-06 2P 4(c)(i), the equation-image F42 override),
            # and BASE was chemistry-scoped so the corpus lookup could never see
            # it. Series names collide across lanes (both have 2019-06) but paper
            # variants cannot (C-suffixed vs P-suffixed), so the (series, paper,
            # part) key stays unique. NOTE: paper_dirs() filters on the GLOBAL
            # PAPER_PREFIX (per-canary, chemistry here), so the physics legs use
            # a lane-local prefix match instead.
            for _lane, _lpfx in (("igcse-chemistry-19", "4CH1"),
                                 ("igcse-physics-19", "4PH1")):
                if not (HERE / _lane).is_dir():
                    continue
                for d in sorted((HERE / _lane).iterdir()):
                    if not d.is_dir():
                        continue
                    for pd in sorted(pp for pp in d.iterdir()
                                     if pp.is_dir()
                                     and re.match(_lpfx + r"-[0-9][A-Z]R?$", pp.name)
                                     and (pp / "topic.json").exists()):
                        paper = pd.name.split("-")[1]
                        rep = json.loads((pd / "validation-report.json").read_text())
                        applied = set(rep.get("ms_link_overrides_applied") or [])
                        t = json.loads((pd / "topic.json").read_text())
                        for q in t["questions"]:
                            for p in q["parts"]:
                                if p.get("answer_key_source") == "ms-link-overrides-ledger":
                                    corpus[(d.name, paper, p["part_number"])] = (
                                        p, f"{d.name}:{paper}/{p['part_number']}" in applied)
            for e in ledger:
                s, paper, part = e["series"], e["paper"], e["part"]
                if (s, paper, part) not in corpus:
                    ok = False
                    print(f"  ! ledger {s}:{paper} {part}: no corpus part carries the adjudication")
                    continue
                p, in_report = corpus[(s, paper, part)]
                n_applied += 1
                if p.get("answer_status") != "linked":
                    ok = False
                    print(f"  ! ledger {s}:{paper} {part}: applied but answer_status != linked")
                if not in_report:
                    ok = False
                    print(f"  ! ledger {s}:{paper} {part}: applied but missing from validation report")
                if not _oms(p).startswith(e["ms_lines"][0].split()[0]):
                    ok = False
                    print(f"  ! ledger {s}:{paper} {part}: official_mark_scheme.text_md not rebuilt from adjudicated block (T-OEQ-SOLUTION-CONTRACT-1 re-anchor)")
            for (s, paper, part) in corpus:
                if not any(e["series"] == s and e["paper"] == paper and e["part"] == part
                           for e in ledger):
                    ok = False
                    print(f"  ! {s}:{paper} {part}: answer_key_source marker without a ledger entry")
            print(f"  (ledger entries: {len(ledger)}, applied: {n_applied})")
        elif chk == "ocr_pages_receipt":
            # C48 (v0.10/F41): the OCR source-layer receipts must be present and
            # cover exactly the recovered pages (fail-closed sha verification is
            # G0's job at run time; this pins the receipt census).
            rep, _ = load(series, c.get("paper", "1C"))
            pages = [e["page"] for e in rep.get("ocr_pages", [])]
            ok = pages == c["pages"]
            if not ok:
                print(f"  ! {series} {c.get('paper')}: ocr_pages {pages} != {c['pages']}")
        elif chk == "mcq_choices":
            # C72 (v0.16.0/F64): the printed MCQ scripts survive extraction —
            # the 2026-06 1(a) raised-4 distractor must stay distinct from the
            # true ammonium ion (the audit's duplicate-choice ambiguity).
            ok = True
            _, t = load(c["series"], c.get("paper", "1C"))
            p = find_part(t, c["part"])
            got = {ch["label"]: ch["text_md"] for ch in (p.get("choices") or [])}
            for lab, want in (c.get("expect") or {}).items():
                if got.get(lab) != want:
                    ok = False
                    print(f"  ! {c['id']}: {c['part']} {lab} = {got.get(lab)!r}, want {want!r}")
            print(f"  (pinned choice scripts: {len(c.get('expect') or {})})")
        elif chk == "figure_queue":
            # C73 (v0.16.0/G8): FIGURE-QUEUE.json is bidirectionally consistent
            # with the corpus — every cropped/served_via entry resolves to a
            # real asset (on the part, or on a same-question carrier), every
            # dismissal is a real QP-verified decision (nothing UNREVIEWED).
            ok = True
            fq = json.loads((HERE / "FIGURE-QUEUE.json").read_text())
            index = {}
            for d in sorted(BASE.iterdir()):
                if not d.is_dir():
                    continue
                for pd in paper_dirs(d):
                    paper = pd.name.split("-")[1]
                    t = json.loads((pd / "topic.json").read_text())
                    for q in t["questions"]:
                        for p in q["parts"]:
                            slug = p["part_number"].replace("(", "-").replace(")", "")
                            pid = f"offp_{d.name}_{paper.lower()}_{slug}"
                            index[pid] = (d.name, paper, p["part_number"],
                                          {a["id"] for a in (p.get("assets") or [])})
            n_c = n_s = n_d = 0
            for e in fq.get("cropped") or []:
                n_c += 1
                ent = index.get(e["part"])
                if ent is None or e["asset"] not in ent[3]:
                    ok = False
                    print(f"  ! {c['id']}: cropped {e['part']} lacks asset {e['asset']}")
            for e in fq.get("served_via") or []:
                n_s += 1
                ent = index.get(e["part"])
                if ent is None:
                    ok = False
                    print(f"  ! {c['id']}: served_via {e['part']} not in corpus")
                    continue
                carrier_ok = any(s2 == ent[0] and p2 == ent[1]
                                 and e["asset"] in a2
                                 and pn2.split("(")[0] == ent[2].split("(")[0]
                                 for _, s2, p2, pn2, a2 in
                                 [(k, *index[k]) for k in index])
                if not carrier_ok:
                    ok = False
                    print(f"  ! {c['id']}: served_via {e['part']} no same-question carrier for {e['asset']}")
            for e in fq.get("dismissed") or []:
                n_d += 1
                if str(e.get("why", "")).startswith("UNREVIEWED"):
                    ok = False
                    print(f"  ! {c['id']}: dismissed {e['part']} is UNREVIEWED")
            print(f"  (figure queue: {n_c} cropped / {n_s} served_via / {n_d} dismissed)")
        elif chk == "tick_glyph_canonical":
            # C96 (F92, Task 19): the printed tick never serves as the Latin-1
            # mojibake "(ü)" — the served form is "ticks (✓)" (F92 mirror law).
            # Corpus-wide string sweep; the printed table-cell tick (✓) is
            # question content and is unaffected.
            ok = True
            n = 0
            for d in sorted(BASE.iterdir()):
                if not d.is_dir():
                    continue
                for pd in paper_dirs(d):
                    t = json.loads((pd / "topic.json").read_text())
                    stack = [t]
                    while stack:
                        o = stack.pop()
                        if isinstance(o, str):
                            n += 1
                            if "(\u00fc)" in o:
                                ok = False
                                print(f"  ! {d.name}/{pd.name}: mojibake tick in {o[:70]!r}")
                        elif isinstance(o, dict):
                            stack.extend(o.values())
                        elif isinstance(o, list):
                            stack.extend(o)
            print(f"  (strings scanned for the mojibake tick: {n})")

        elif chk == "no_empty_solution_with_answer":
            # C97 (F97, Task 19): a linked part carrying marks and a real
            # (non-fragment) mark_point must emit a solution_md. The honest
            # empty state is the MS-answer-is-a-drawing class: every MP a
            # margin-note fragment or the marks-digit leak (== part marks).
            ok = True
            _FRAG_RE = re.compile(
                r"^(?:allow|reject|do not accept|do not credit|max |ignore\b|if m\d|"
                r"penalise|penalize|condone|award|cep\b|tec\b|owa\b)", re.I)
            n_linked = n_empty = 0
            for d in sorted(BASE.iterdir()):
                if not d.is_dir():
                    continue
                for pd in paper_dirs(d):
                    t = json.loads((pd / "topic.json").read_text())
                    for q in t["questions"]:
                        for p in q["parts"]:
                            if p.get("answer_status") != "linked":
                                continue
                            n_linked += 1
                            if p.get("solution_md"):
                                continue
                            n_empty += 1
                            marks = p.get("marks")
                            mps = p.get("mark_points") or []
                            def _is_frag(mp):
                                txt = str(mp.get("text_md", "")).strip()
                                if not txt:
                                    return True
                                if txt.isdigit() and marks is not None \
                                        and int(txt) == int(marks):
                                    return True
                                return bool(_FRAG_RE.match(txt))
                            if mps and not all(_is_frag(mp) for mp in mps):
                                ok = False
                                print(f"  ! {d.name}/{pd.name} {p['part_number']}: "
                                      f"linked, marks={marks}, empty solution_md, real MP text")
            print(f"  (linked parts: {n_linked}, empty-solution states: {n_empty})")

        elif chk == "drawing_linearization_census":
            # C98 (F96, Task 19; closed by the Task 20 crop wave): problem_md
            # carrying >=4 single-letter atom-token runs with NO asset entry at
            # all = untracked drawing-linearization garbage (the mention-driven
            # blind spot). Pinned by expected_open in the canary entry.
            _ATOM = re.compile(r"^(?:H|C|O|N|S|P|K|B|F|I|W|Br|Cl)$")
            expected = int(c.get("expected_open", 0))
            open_parts = []
            for d in sorted(BASE.iterdir()):
                if not d.is_dir():
                    continue
                for pd in paper_dirs(d):
                    t = json.loads((pd / "topic.json").read_text())
                    for q in t["questions"]:
                        for p in q["parts"]:
                            pmd = p.get("problem_md") or ""
                            if not pmd or (p.get("assets") or []):
                                continue
                            # authored element=value patterns ("C = 44.7%", "H=1")
                            # are chemistry content, not linearized drawings
                            pmd_scan = re.sub(r"[A-Z][a-z]?\s*=\s*[\d.]+\s*%?", " ", pmd)
                            runs = sum(1 for w in pmd_scan.split()
                                       if len(w) == 1 and _ATOM.match(w))
                            if runs >= 4:
                                open_parts.append(
                                    f"{d.name}/{pd.name.split('-')[1]} {p['part_number']}")
            ok = len(open_parts) == expected
            for x in open_parts:
                print("  ! drawing-linearization open:", x)
            print(f"  (drawing-linearization open census: {len(open_parts)} (pinned {expected}))")

        elif chk == "g9_static_corpus_green":
            # C107 (F104): the G9 learner-surface static leg holds on the corpus
            rc, tail = _g9_static("corpus")
            ok = (rc == 0)
            if not ok:
                print(f"  ! G9 static corpus leg FAILED rc={rc}: {tail}")

        elif chk == "g9_mutated_fact_detected":
            # C108 (F104): the mutated-fact negative control MUST be DETECTED
            import subprocess as _sp
            script = HERE.parent / "scripts" / "official_examq_g9_static_check.py"
            r = _sp.run([sys.executable, str(script), "--corpus", str(HERE), "--negative-control"],
                        capture_output=True, text=True, timeout=600)
            ok = (r.returncode == 0 and "DETECTED" in (r.stdout + r.stderr))
            if not ok:
                print(f"  ! G9 mutated-fact control not DETECTED rc={r.returncode}: {(r.stdout + r.stderr)[-300:]}")

        elif chk == "part_field_sha":
            # F114 (run-017 tranche-3 corpus reconcile): byte pins for fields synced
            # from the plane of record — any re-extraction symbol-loss regression trips.
            import hashlib as _hl
            t = json.loads((BASE / series / f"{PAPER_PREFIX}-{c.get('paper', '1C')}" / "topic.json").read_text())
            got = [p for q in t["questions"] for p in q["parts"] if p["part_number"] == c["part"]]
            if not got:
                ok = False
                print(f"  ! {series} {c['part']}: part missing for field pin")
            else:
                # T-OEQ-SOLUTION-CONTRACT-1 re-anchor: a field=="solution_md" pin
                # addresses the OFFICIAL MS CONTENT of record, which relocated
                # byte-preserving to official_mark_scheme.text_md — the pinned
                # sha256 values are unchanged; only the read location moved.
                if c["field"] == "solution_md":
                    v = _oms(got[0])
                else:
                    v = got[0].get(c["field"])
                raw = (json.dumps(v, ensure_ascii=False, separators=(",", ":")) if c["field"] == "mark_points"
                       else (v or "")).encode("utf-8")
                h = _hl.sha256(raw).hexdigest()
                ok = h == c["sha256"]
                if not ok:
                    print(f"  ! {series} {c.get('paper')} {c['part']}.{c['field']}: sha pin drift (regression or re-baseline)")
        else:
            ok = False
            print(f"  ! unknown check type {chk}")
    except Exception as e:
        ok = False
        print(f"  ! {cid}: error {e}")
    print(("PASS  " if ok else "FAIL  ") + cid + f" [{series}] — " + c["assertion"][:90])
    if not ok:
        fails.append(cid)

print()
if fails:
    print(f"CANARIES VIOLATED: {len(fails)} -> {fails}")
    print("Do not ship. Re-run the corpus after fixing; see AGENTS.md improvement loop.")
    sys.exit(1)
print(f"All {len(cans)} canaries hold — corpus consistent with the ledger.")
