#!/usr/bin/env python3
"""T-OEQ-IAL-PHYSICS-1 — WPH11 source-layer repair rule generator (Wave B / RUN-002).

Law of record (ADR-039 family; the F52/F64 hygiene precedent, module
official_examq_text_repairs.py): the staged pdftotext -layout layers of the
WPH11 (Edexcel IAL Physics, 2018 spec) slices carry broken-symbol font
artifacts that the extraction of record cannot serve:

  (1) the uniform -29 ASCII shift class (broken TimesNewRomanPSMT CID subsets
      with no usable ToUnicode: space->0x03, '+ - , . / '->0x0E..0x12,
      digits->0x13..0x1c, lowercase->uppercase-29, uppercase->punct/digit-29)
      — the SAME class the maths-B hygiene wave documented (F64/F52);
  (2) custom-cmap glyph slots in the same broken fonts: í->U+207B (superscript
      minus), ò->½, ¶->’, µ->‘ (quote-pair class), î->×, \\x83->°, ±(cid
      0xB1)->U+207B, ı->σ, İ->ε, ș->θ, Ș->η, \\u05cb->θ, ȡ->ρ, Ȉ->Σ,
      \\x9b->π;
  (3) RTL wrapper marks (U+202B/U+202C) — stripped;
  (4) glyphs pdftotext DROPPED outright (the printed '(' of bracketed
      expressions, a wrapped '9' of '9.81') — recovered from the PDF's own
      character stream (pdfplumber (cid:NN) stream), disclosed per line.

F48 evidence law: every class mapping below carries render evidence. The
pilot slice (2019-06 WPH11-01) is the calibration slice — its classes were
adjudicated eyes-on against 150dpi renders (QP pp2-4: MCQ option superscripts
'm s⁻¹'/'kg m⁻³', the Newton's-2nd-law quote glyph, Q3 '½ of its volume' +
option fractions, Q6 'stress σ against strain ε') and against printed-physics
apposition on the formula/question pages (Stokes' law 6πηrv, ΣF = ma,
ΔW = FΔs, 'F = 0.45ρAv² ... ȡ is the density of the air', projectile θ,
'g = 9.81 m s⁻² (close to Earth's surface)' for the cid-0xB1 class).

F52 guard law: rules are keyed by the EXACT staged file name (rules_by_file),
per-line ordinal over splitlines() of the staged file, each guarded by the
raw line's sha1_12 — application fails closed on any drift.

Alignment algorithm: the staged layer's non-space character sequence is
aligned (difflib) against the PDF page's upright non-space character stream;
a character is BROKEN iff pdfplumber emits it as (cid:NN) or its text form is
a GLYPH_STAGED key. Broken positions decode via the evidenced map (arithmetic
+0x1D for cid 0x03..0x62, the glyph table otherwise); clean positions keep
the staged byte. PDF-only BROKEN characters are recovered (inserted);
PDF-only clean characters are counted as extraction variance and left
undone (the staged layer stays the extraction of record outside the broken
classes). Fail-closed: any (cid) outside the evidenced map aborts the slice
with the full context list — the slice joins the review queue honestly red.
"""
import argparse
import difflib
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

UPLOAD = Path("/home/z/my-project/upload")
TABLE = Path("/home/z/my-project/work/syllabai-resources/scripts/official_examq_text_repairs.json")

CID_RE = re.compile(r"\(cid:(\d+)\)")

# --- the evidenced class map ------------------------------------------------
# GLYPH_STAGED: staged/ToUnicode character -> printed truth (render-evidenced)
GLYPH_STAGED = {
    "\u00ed": "\u2212",   # í -> minus sign (the printed glyph; superscript form is a metrics effect — pilot pp2-4 'm s−1', Q10 '800 − 70g')
    "\u00f2": "\u00bd",   # ò -> ½ (pilot p3 Q3 stem + option C)
    "\u00b6": "\u2019",   # ¶ -> ’ (pilot p2 Newton’s, 5 inst)
    "\u00b5": "\u2018",   # µ -> ‘ (quote-pair class: µ...¶ wraps 'fall factor')
    "\u00ee": "\u00d7",   # î -> × (pilot p3 Q4 option C '½ × 9.81')
    "\x83":   "\u00b0",   # C1 0x83 -> ° (Q9 bearings; parallel diagram labels)
    "\u00b1": "\u2212",   # ± (cid 0xB1) -> minus sign (Q15 '10−3 m' = 10⁻³ m, formula sheet 'g = 9.81 m s−2', Q10 options; same font+cid x3)
    "\u0131": "\u03c3",   # ı -> σ (pilot p4 'stress σ against strain ε')
    "\u0130": "\u03b5",   # İ -> ε (same line)
    "\u0219": "\u03b8",   # ș -> θ (projectile launch angle)
    "\u0218": "\u03b7",   # Ș -> η (Stokes' law 6πηrv)
    "\u05cb": "\u03b8",   # θ (Q13 'the angle θ from the top...')
    "\u0221": "\u03c1",   # ȡ -> ρ ('F = 0.45ρAv² ... ȡ is the density of the air')
    "\u0208": "\u03a3",   # Ȉ -> Σ ('ȈF = ma' == ΣF = ma)
    "\x9b":   "\u03c0",   # π (Stokes' law F = 6πηrv)
    "\u202b": "",         # RTL embedding mark — strip (F52 class)
    "\u202c": "",         # RTL pop — strip
}
# GLYPH_BY_RAW: (cid) value -> printed truth, for cids OUTSIDE the -29
# arithmetic range (0x03..0x62 == originals 0x20..0x7F)
GLYPH_BY_RAW = {
    0xB6: "\u2019", 0xED: "\u2212", 0xF2: "\u00bd", 0xB5: "\u2018",
    0xEE: "\u00d7", 0x83: "\u00b0", 0xB1: "\u2212", 0x9B: "\u03c0",
    # the italic-font cid slots (CNALBC+TimesNewRomanPS-ItalicMT, pilot
    # physics-apposition evidence: stress/strain, Stokes, ΣF=ma, density ρ):
    0x1FB: "\u0394",  # ǻ -> Δ (the F52 italic-Delta class, raw-cid side)
    0x131: "\u03c3",  # ı -> σ
    0x130: "\u03b5",  # İ -> ε
    0x219: "\u03b8",  # ș -> θ
    0x218: "\u03b7",  # Ș -> η
    0x5CB: "\u03b8",  # \u05cb -> θ
    0x221: "\u03c1",  # ȡ -> ρ
    0x208: "\u03a3",  # Ȉ -> Σ
    # 2019 tranche render evidence (150dpi, F48):
    0x28C: "\u03c0",  # (cid:652) -> π — 2019-10 p3 option rows 'A π(1.56)²' (italic-font pi slot)
    0x75: "\u00d7",   # (cid:117) -> × — 2019-10 p20 'radius of sphere C 4.8 × 10⁻³ m'
                      #   (physics-definite operator slot; p6/p22 corroborate)
    0xBD8: "",        # (cid:3032) -> invisible/zero-width glyph — 2019-01 p8
                      #   'v2 = u2 + 2as<gid>, where u = 0' renders NOTHING at the slot
}
ARITH_LO, ARITH_HI = 0x03, 0x62   # cid range where raw+0x1D is the printed char

# --- STAGED-ADJUDICATED class (T-OEQ-IAL-PHYSICS-1 Wave D) -------------------
# cid 0x1F (SymbolMT-family subsets) is POLYSEMOUS across font instances:
#   '−'  in the radical-option rows (2020-06 p3 render: '√75g − √30g');
#   '+'  in the printed kinematic law 's = (u + v)t / 2' (formula sheet);
#   '×'  in weight calculations ('0.5 × 9.81', 2025-10 MS-parity class).
# A single raw map cannot hold three truths, so 0x1F is adjudicated PER LINE
# from the staged layer (the char is definitionally broken — a C0 byte) via
# the evidenced context rules below; contexts with no ruling stay UNDECODED
# and the converter's WPH11 C0 fail-closed refuses the run (honest red).
STAGED_ADJUDICATED_RAW = {0x1F}
# slices whose radical-option rows carry a 150dpi render adjudication of record
RADICAL_EVIDENCED_FILES = {"official-WPH11-01-2020-06-qp.txt",
                           "official-WPH11-01-2020-10-qp.txt"}
CONTEXT_GLYPHS = [
    # (staged-line regex, replacement for the \x1f occurrence, evidence)
    (re.compile(r"\d ?g \x1f \d ?g"), "−",
     "2020-06 p3 + 2020-10 p3 renders: option rows '√75g − √30g' (the radical is drawn, not a glyph)"),
    (re.compile(r"\(u \x1f v\)t"), "+",
     "the printed kinematic law of record 's = (u + v)t / 2' (every WPH11 formula sheet)"),
    (re.compile(r"\d[\d ]* ?\x1f 9\.81"), "×",
     "weight/force class 'm × g' (2025-10 '0.5 × 9.81' N; MS-parity check per slice)"),
    (re.compile(r"\d[\d ]* \x1f \d[\d ]*"), "−",
     "difference class (2025-06 '15 000 − 14 500' J; 2026-01 '(300 − 50)'; gradient/difference options)"),
    (re.compile(r"\d ?\x1f \d"), "−",
     "squared-term difference class '5² − 3²' (2023-06/2023-01 suvat options; linearized superscripts)"),
    (re.compile(r"\x1f ?x"), "Δ",
     "formula-sheet delta glyph: 'strain ε = Δx/x' and 'ΔEel = FΔx/2' laws of record (2020-06 p27 region; the strain law is corpus-standard)"),
    (re.compile(r"q \x1f p"), "−",
     "spring-extension law of record: extension = final length q − original length p (2024-06 Q6 work-done options; operator flagged for MS-parallel review)"),
    (re.compile(r"\d\x1f\d"), "−",
     "no-space squared-term difference class '5²−3²' (2023-06 L221 option family, sibling row L230 adjudicated '−')"),
]

# radical-row restoration (the F52 '∠' precedent: render-evidenced rewrite of
# lines whose glyphs are drawings): the option rows of the √75g-class questions
RADICAL_ROW_RE = re.compile(r"^(\s*[A-D]\s+)(\d{1,4}) ?g( \x1f (\d{1,4}) ?g)?\s*$")


def _radical_line_repair(line: str):
    m = RADICAL_ROW_RE.match(line)
    if not m:
        return None
    head, n, tail, m2 = m.group(1), m.group(2), m.group(3), m.group(4)
    if tail:
        return f"{head}\u221a{n} g \u2212 \u221a{m2} g"
    return f"{head}\u221a{n} g"



def decode_raw(raw: int):
    if ARITH_LO <= raw <= ARITH_HI:
        return chr(raw + 0x1D)
    if raw in GLYPH_BY_RAW:
        return GLYPH_BY_RAW[raw]
    return None


def _staged_key(ch: str) -> str:
    if ch in GLYPH_STAGED or ch == "\u01fb":
        return "?"
    if ord(ch) < 0x20 and ch not in "\t\n\r":
        return "?"
    if ord(ch) in GLYPH_BY_RAW:
        return "?"
    return ch


def page_char_stream(pdf_path: Path):
    """Yield per-page [(char_text, fontname, upright)] for non-empty upright chars."""
    import pdfplumber
    pages = []
    with pdfplumber.open(pdf_path) as pdf:
        for pg in pdf.pages:
            cs = [c for c in pg.chars if c.get("upright") and (c.get("text") or "").strip()
                  and not (c.get("text") or "").isspace()]
            # visual-line clustering: superscript/subscript glyphs carry a
            # raised/lowered 'top' that would otherwise sort them OUT of their
            # base line (the x-order the staged layout preserves). Cluster
            # tops with a 4pt band, then x-sort inside the band.
            cs.sort(key=lambda c: c["top"])
            bands = []
            for c in cs:
                if bands and c["top"] - bands[-1][0] <= 4.0:
                    bands[-1][1].append(c)
                else:
                    bands.append([c["top"], [c]])
            flat = []
            for _base, band in bands:
                band.sort(key=lambda c: c["x0"])
                flat.extend(band)
            pages.append([(c["text"], c["fontname"], c["x0"], c["top"], c.get("size", 10.0)) for c in flat])
    return pages


def _up_x0(_txt):
    return None  # replaced below; x0 rides P_meta via page stream


def staged_pages(text: str):
    """[(page_lines, first_global_ordinal)] over splitlines() convention (F52).

    splitlines() consumes \\f as a boundary, so the cumulative per-page
    splitlines() concatenation equals the whole-file splitlines() ordinals.
    pdftotext emits a trailing \\f after the final page: a whitespace-only
    last segment is dropped so the census matches the PDF's page count."""
    parts = text.split("\f")
    while len(parts) > 1 and not parts[-1].strip():
        parts.pop()
    out, ordn = [], 0
    for part in parts:
        ls = part.splitlines()
        out.append((ls, ordn))
        ordn += len(ls)
    return out


def _place_recovery(pstart, i1, i2, P_meta, partner_geo, default_nxt, geo, n, stats):
    """Insertion point for a PDF-only char: the first PAIRED staged char after
    the recovery's pdf position whose partner sits in the same visual band with
    a larger x — the printed x-order inside the line. Fraction-stack rows are
    the target class (the '(' of '(½' precedes '½' in x but pdftotext dropped
    it entirely). Falls back to the next staged decision."""
    if geo is None:
        return default_nxt
    rx, rt, _sz = geo
    for k in range(i1, n):
        g = partner_geo.get(pstart + k)
        if g is None:
            continue
        px, pt = g
        if px > rx and abs(pt - rt) <= 6.0:
            stats["recovered_xguided"] += 1
            return pstart + k
    stats["recovered_fallback"] += 1
    return default_nxt


def generate_for_slice(txt_path: Path, pdf_path: Path):
    """Return (rules, report) for one staged layer. Fail-closed on unmapped cids.

    Alignment law: the staged non-space character stream and the PDF's upright
    non-space stream are aligned difflib on the RAW BYTE VALUE — for the broken
    fonts pdftotext passes the glyph code through unchanged (staged '\x03' ==
    (cid:3), staged 'Z' == (cid:90), staged '\u00b6' == (cid:182)), so a broken
    run keys IDENTICALLY on both sides and the run alignment is exact; clean
    text keys on the Unicode codepoint (ligature/quote variance surfaces as
    short replace blocks and is counted, never rewritten).

    Brokenness is adjudicated on the PDF side per pair: a (cid:NN) char or a
    GLYPH_STAGED-key char. Broken pairs decode via the evidenced map (raw+0x1D
    arithmetic for cid 0x03..0x62, the glyph table otherwise) IN PLACE; PDF-only
    broken chars are recovered immediately BEFORE the next staged decision (the
    wrap-split class: a dropped leading '9' of '9.81' lands at the head of its
    own line), except space-valued recoveries which collapse against the staged
    layout space (pdftotext already renders every space). RTL wrapper marks are
    stripped unconditionally. Clean staged bytes are never rewritten."""
    text = txt_path.read_text(encoding="utf-8", errors="replace")
    slines = text.splitlines()

    spages = staged_pages(text)
    try:
        ppages = page_char_stream(pdf_path)
    except Exception as e:
        return None, {"error": f"pdfplumber failed: {e}"}
    if len(spages) != len(ppages):
        return None, {"error": f"page census mismatch: staged \\f pages={len(spages)} pdf={len(ppages)}"}

    _sep_ctrl = "\x1c\x1d\x1e\x1f"   # shifted printables (> < : ;), not whitespace
    all_S = [ch for ln in slines for ch in ln
             if (not ch.isspace() or ch in _sep_ctrl) and ch not in "\u202b\u202c"]
    page_starts = []
    pos = 0
    for plines, _off in spages:
        cnt = sum(1 for ln in plines for ch in ln
                  if (not ch.isspace() or ch in _sep_ctrl) and ch not in "\u202b\u202c")
        page_starts.append((pos, pos + cnt))
        pos += cnt

    decision = {}      # global char position -> decoded char
    recoveries = {}    # global char position (next decision) -> [chars]
    partner_geo = {}   # global char position -> (x0, top) of its pdf partner
    unmapped = []
    cid_fonts = Counter()
    stats = Counter()

    def _pdf_pair(txt_):
        """-> (raw_or_None, broken, decoded_or_None)"""
        m = CID_RE.fullmatch(txt_)
        if m:
            raw = int(m.group(1))
            if raw in STAGED_ADJUDICATED_RAW:
                return raw, False, None   # staged-side per-line adjudication (CONTEXT_GLYPHS)
            d = decode_raw(raw)
            return raw, True, d
        if txt_ in GLYPH_STAGED or txt_ == "\u01fb":
            return None, True, GLYPH_STAGED.get(txt_, "")
        return None, False, None

    for (plines, _off), pchars, (pstart, pend) in zip(spages, ppages, page_starts):
        S_keys = [ord(ch) for ch in all_S[pstart:pend]]
        P_keys, P_meta = [], []
        for txt_, font, x0, top, size in pchars:
            raw, broken, d = _pdf_pair(txt_)
            if broken and raw is not None:
                cid_fonts[font] += 1
                if d is None:
                    unmapped.append((raw, font))
            P_keys.append(raw if raw is not None else (ord(txt_[0]) if txt_ else 0))
            P_meta.append((raw, broken, d, (x0, top, size)))
        if unmapped:
            break
        n = len(S_keys)
        sm = difflib.SequenceMatcher(None, S_keys, P_keys, autojunk=False)
        stats["ratio_sum"] += sm.ratio()
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag in ("equal", "replace"):
                paired = min(i2 - i1, j2 - j1)
                for k in range(paired):
                    raw, broken, d, geo = P_meta[j1 + k]
                    partner_geo[pstart + i1 + k] = geo
                    if broken:
                        if d is not None:
                            decision[pstart + i1 + k] = d
                            stats["decoded"] += 1
                        else:
                            stats["broken_no_decode"] += 1
                for k in range(paired, j2 - j1):       # pdf-only tail
                    raw, broken, d, geo = P_meta[j1 + k]
                    if broken and d is not None:
                        if geo and geo[2] > 14.0:
                            stats["recovered_boxfurniture_dropped"] += 1
                        elif i2 >= n:
                            stats["recovered_notail_dropped"] += 1
                        else:
                            nxt = _place_recovery(pstart, i1, i2, P_meta, partner_geo,
                                                  pstart + i2, geo, n, stats)
                            recoveries.setdefault(nxt, []).append(d)
                            stats["recovered_tail"] += 1
                    else:
                        stats["variance_pdf_only_clean"] += 1
                stats["staged_only_kept"] += max(0, (i2 - i1) - paired)
            elif tag == "insert":
                for k in range(j1, j2):
                    raw, broken, d, geo = P_meta[k]
                    if broken and d is not None:
                        if geo and geo[2] > 14.0:
                            stats["recovered_boxfurniture_dropped"] += 1
                        elif i1 >= n:
                            stats["recovered_notail_dropped"] += 1
                        else:
                            nxt = _place_recovery(pstart, i1, i2, P_meta, partner_geo,
                                                  pstart + i1, geo, n, stats)
                            recoveries.setdefault(nxt, []).append(d)
                            stats["recovered_insert"] += 1
                    else:
                        stats["variance_pdf_only_clean"] += 1
            elif tag == "delete":
                stats["staged_only_kept"] += i2 - i1

    if unmapped:
        uniq = Counter(unmapped)
        return None, {"error": "unmapped cids (fail-closed)",
                      "unmapped": [[r, f, n] for (r, f), n in uniq.most_common()]}

    # replay onto the staged lines, positionally
    new_lines = list(slines)
    gidx = 0
    for gi, ln in enumerate(slines):
        buf = []
        for ch in ln:
            if ch == "\u202b" or ch == "\u202c":
                stats["rtl_stripped"] += 1
                continue
            if ch.isspace() and ch not in _sep_ctrl:
                buf.append(ch)
                continue
            if gidx in recoveries:
                for rc in recoveries[gidx]:
                    if rc == " ":
                        stats["recovered_space_collapsed"] += 1
                        if buf and not buf[-1].isspace():
                            buf.append(" ")
                        continue
                    buf.append(rc)
            d = decision.get(gidx)
            if d is None and (ch in GLYPH_STAGED or (ord(ch) < 0x20 and ch not in "\t\n\r\x0c")):
                # staged-class fallback: the char is ITSELF a broken-class byte
                # (C0 control or evidenced glyph slot) — rotated-text lines and
                # pairing misses decode via the staged map; clean bytes are
                # never touched
                if ch == "\x1f":
                    d = None
                    if not ln.strip():
                        # box-edge furniture on a whitespace-only staged line: the
                        # blank line IS the extraction of record; drop the glyph
                        d = ""
                        stats["decoded_blankline_furniture"] += 1
                    for rx, rep, _ev in CONTEXT_GLYPHS:
                        if d is None and rx.search(ln):
                            d = rep
                            stats["decoded_context_ruled"] += 1
                            break
                    # an un-ruled \x1f stays raw: the converter's C0 fail-closed
                    # refuses the run honestly (no context evidence)
                else:
                    d = GLYPH_STAGED.get(ch) or chr(ord(ch) + 0x1D)
                    stats["decoded_staged_fallback"] += 1
            buf.append(d if d is not None else ch)
            gidx += 1
        new_lines[gi] = "".join(buf)
    # recoveries still unplaced (keyed past the last staged char of a page or
    # the file): dropped and counted — blank-line furniture dumps are wrong by
    # construction, and a line-trailing drop is disclosed via the suspects
    left = sum(len(v) for v in recoveries.values())
    if left:
        stats["recovered_unplaced_dropped"] = left
    total_S = len(all_S)
    if gidx != total_S:
        stats["walk_mismatch"] = total_S - gidx
    if __debug__ and globals().get("WPH_DEBUG"):
        import os as _os
        print("DEBUG decisions:", len(decision), "recoveries:", len(recoveries),
              "sample keys:", sorted(decision)[:5], "gidx_end:", gidx)

    # suspect-line census: lines touched by a recovery insertion or with a
    # bracket imbalance after repair carry eyes-on-adjudication flags (F48:
    # the render decides; the generator proposes). Fraction-layout option rows
    # are the known class.
    rec_lines = set()
    gidx = 0
    for gi, ln in enumerate(slines):
        for ch in ln:
            if ch.isspace() or ch in "\u202b\u202c":
                continue
            if gidx in recoveries:
                rec_lines.add(gi)
            gidx += 1
        if gidx in recoveries:
            rec_lines.add(gi)
    rules = []
    if txt_path.name in RADICAL_EVIDENCED_FILES:
        for i, old in enumerate(slines):
            rad = _radical_line_repair(old)
            if rad is not None and rad != old:
                rules.append({
                    "sha1_12": hashlib.sha1(old.encode("utf-8")).hexdigest()[:12],
                    "raw": old,
                    "repaired": rad,
                    "line": i + 1,
                    "suspect": True,
                    "flag": "radical-row (render-evidenced class)",
                })
    for i, (old, new) in enumerate(zip(slines, new_lines)):
        if old != new:
            bal = (new.count("(") - new.count(")")) - (old.count("(") - old.count(")"))
            rules.append({
                "sha1_12": hashlib.sha1(old.encode("utf-8")).hexdigest()[:12],
                "raw": old,
                "repaired": new,
                "line": i + 1,
                "suspect": bool(i in rec_lines or bal != 0),
                "flag": ("recovery" if i in rec_lines else "") + ("+bracket-imbalance" if bal else ""),
            })
    report = {
        "staged_lines": len(slines),
        "staged_nonspace": total_S,
        "pdf_chars": sum(len(p) for p in ppages),
        "align_ratio": round(stats["ratio_sum"] / max(len(spages), 1), 4),
        "cid_fonts": dict(cid_fonts),
        "stats": dict(stats),
        "rules": len(rules),
    }
    return rules, report


def merge_rules(table: dict, fname: str, rules: list, meta: dict) -> dict:
    rbf = table["rules_by_file"]
    existing = rbf.get(fname) or {}
    merged = {}
    for r in sorted(rules, key=lambda r: r["line"]):
        merged[str(r["line"])] = {
            "sha1_12": r["sha1_12"], "raw": r["raw"], "repaired": r["repaired"],
        }
    rbf[fname] = merged
    if meta:
        table.setdefault("wave_meta", {})[fname] = meta
    return table


def main():
    ap = argparse.ArgumentParser(description="WPH11 repair rule generator (Wave B)")
    ap.add_argument("--slice", required=True, help="series[:paper], e.g. 2019-06:01 or 2019-06")
    ap.add_argument("--apply", action="store_true", help="write rules into the text-repairs table")
    ap.add_argument("--preview", type=int, default=0, help="print first N repaired lines")
    args = ap.parse_args()
    series, _, paper = args.slice.partition(":")
    paper = paper or "01"
    staged = UPLOAD / f"official-WPH11-{paper}-{series}-qp.txt"
    pdf = UPLOAD / f"official-WPH11-{paper}-{series}-qp.pdf"
    if not staged.exists() or not pdf.exists():
        print(f"staging missing: {staged} / {pdf}"); return 1
    print(f"=== {staged.name}")
    rules, report = generate_for_slice(staged, pdf)
    if rules is None:
        print(json.dumps(report, indent=1)[:2000])
        return 2
    print(json.dumps(report, indent=1, ensure_ascii=False))
    if args.preview:
        text = staged.read_text(encoding="utf-8", errors="replace")
        slines = text.splitlines()
        byline = {r["line"]: r["repaired"] for r in rules}
        shown = 0
        for i, old in enumerate(slines):
            if i + 1 in byline:
                print(f"{i+1:5d} OLD |{old[:100]}|")
                print(f"      NEW |{byline[i+1][:100]}|")
                shown += 1
                if shown >= args.preview:
                    break
    if args.apply:
        table = json.loads(TABLE.read_text(encoding="utf-8"))
        meta = {"generated_utc": __import__("time").strftime("%Y-%m-%dT%H:%M:%SZ"),
                "generator": "oeq_wph11_rulegen.py (Wave B / RUN-002)",
                "classes": "shift29+cmap-glyphs; evidence: pilot renders pp2-4/pp16/pp25 + physics apposition",
                "report": {k: v for k, v in report.items() if k != "cid_fonts"}}
        table = merge_rules(table, staged.name, rules, meta)
        TABLE.write_text(json.dumps(table, indent=1, ensure_ascii=False), encoding="utf-8")
        print(f"TABLE UPDATED: {staged.name} -> {len(rules)} rules")
    return 0


if __name__ == "__main__":
    sys.exit(main())
