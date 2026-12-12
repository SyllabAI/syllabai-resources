#!/usr/bin/env python3
"""P27 builder patch: append the p27-residual-wave judgment-lane section to
build-content-map-external.mjs (the P26 direct-section clone with the P27 lane
law wording) + the P27B append-after-inherit section (the P26B clone —
igcse-maths-a-18-foundation IS a P4-inherit child of igcse-maths-a-18-higher,
specMap 110 — the P21B/P22B/P24B/P25B/P26B shape; the partition
p27-courses.json is the committed design: pre = [igcse-ict-17,
igcse-maths-a-18-higher], post = [igcse-maths-a-18-foundation]) + the flags
want-spread gains ...P27, ...P27B."""
import re

SRC = "/home/z/my-project/repos/syllabai-resources/Videos/scripts/build-content-map-external.mjs"
src = open(SRC).read()

# ---- (1) locate the PRECISE block boundaries
i_p26 = src.find("// ================================================= P26 residual-wave judgment lane =====")
i_p4 = src.find("// ================================================= P4 inheritance lane =====")
i_p26b = src.find("// ================================================= P26B — inherit-child append-after-inherit =====")
i_gate = src.find('if (errors.length) {\n  console.error("GATE FAILURES:')
assert -1 not in (i_p26, i_p4, i_p26b, i_gate) and i_p26 < i_p4 < i_p26b < i_gate, (i_p26, i_p4, i_p26b, i_gate)

p26_block = src[i_p26:i_p4]          # the P26 DIRECT section ONLY
p26b_block = src[i_p26b:i_gate]      # the P26B append-after-inherit section ONLY

# ---- (2) the P27 direct section (clone + rename + narrow the course list)
def rename(t):
    return (t.replace("P26B", "P27B").replace("p26b", "p27b")
             .replace("P26", "P27").replace("p26", "p27"))

p27 = rename(p26_block)
m = re.search(r"const P27 = \[.*?\];", p27, re.S)
assert m
p27 = p27[:m.start()] + 'const P27 = [\n  "igcse-ict-17",\n  "igcse-maths-a-18-higher",\n];' + p27[m.end():]

# the P27 comment header + lane name of record
old_header = re.search(r"// ================================================= P27 residual-wave judgment lane =====\n(// [^\n]*\n)+", p27)
assert old_header
P27_HEADER = '''// ================================================= P27 residual-wave judgment lane =====
// The P27 residual wave (owner-scoped: the honest-ladder tier of record — the
// P26 closeout's named next-lane candidates 4MA1-F 86 / 4MA1-H 83 / 4IT1 87 —
// 256 of the 1,890 residual points, 13.5%, owner order "Proceed", 2026-12-12) —
// the 35 filed pools of the filing PR #387 (zero un-adjudicated admissions
// machine-checked — the P16 RESERVED lever stays unused) were admitted by the
// wave order per the P15..P26 convention, judgment tranche. 38,776 pool
// uploads dispositioned exactly-once; 316 owner-reviewed rows onto 3 courses
// (0 Tier B + 316 spec rows — the paper-question register law: the P22 4MA1-H
// lesson governs the wave design). Routing: the TOPIC-LECTURE gate at the
// committed P24 bar (route B the verbatim adjacent bigram + route T >=3 tokens
// with a df==1 defining token, unique-best over ALL spine points with
// bind-only-if-unmapped) PLUS the two P27 MAPS OF RECORD — (1) the TERMINOLOGY
// MAP of record (term_map.json — phrase-level US->UK title normalisation
// slope->gradient / scientific notation->standard form / factoring->factorising
// / center->centre; the df1 law UNCHANGED — the map only makes tokens
// agreeable); (2) the TRANSFORMATION-ROUTE TABLE of record (the 5.2 family
// section map — fires only when the standard gate found nothing AND a type
// token is present AND no graph-frame token; candidates = the type family; the
// bind needs >=1 qualifier token and the strict unique-best; ties skip; bound
// codes skip as duplicate coverage) — the P24 honest-skip class "re-adjudicable
// only with a terminology/section map of record" gets its named artifact. The
// THREE-RUN audit trail corrections of record: the bare-rotate TYPE_STEMS gap,
// the matrix/3D/measures frame guards on the 5.2 family, the F function-algebra
// df1-flood plot-frame guard (the P25 subject-name law analog), the F
// no-calculus frame + the H calculus-frame polysemy guard on
// 2.8B/2.2A/2.2E/3.3G, the integral/finance-settlement RE_CALC extensions, the
// GENERIC-META blocklist + the structural STOP, the paper-question register
// law, the P27 SA-grades NT class (grade 9..12 with no UK token), the oEmbed
// handle-resolution identity law. The P27B partition is the committed design:
// igcse-maths-a-18-foundation rides the P27B append-after-inherit section
// (the P4-inherit child of igcse-maths-a-18-higher specMap 110 — the
// P21B/P22B/P24B/P25B/P26B shape); igcse-ict-17 + igcse-maths-a-18-higher ride
// THIS direct section (pre-inherit).
'''
p27 = P27_HEADER + p27[old_header.end():]

m = re.search(r'const P27_LANE_NAME = "[^"]*";', p27)
assert m
P27_LANE_NAME = 'const P27_LANE_NAME = "external-channels-p27 (p27-residual-wave judgment lane, owner-scoped: the honest-ladder tier of record — the P26 closeout\'s named next-lane candidates: 4MA1-F 86 left (NEVER directly swept; only the P24 4MA1-H inherit cascade touched it), 4MA1-H 83 left, 4IT1 87 left — 256 of the 1,890 residual points, 13.5% — the 65-query all-new sweep (0 collisions vs the ELEVEN caches, 655 unique prior strings; 390 distinct channels = 300 truly new + 90 known/sentinel) + the identity gate 35/35 + the enumeration 38,776 uploads + the register gate 35 filed (15 T1 + 20 T2 thin/micro/sentinel-disclosed) + 0 enumeration drops of record + 10 sentinel re-proposals WITH disclosure per the P22 Burdett promotion law (1st Class Maths x69 / GCSE Maths Tutor x42 / corbettmaths x38 / Maths Genie x19 / Mario\'s x13 / Khan x8 / Addvance x8 / Maths Prof x8 / Minity x7 / Brainstorm x7 deficit-point hits — the corrected-density evidence the P22 record names; the corbettmaths P18 drop was vs the 0607 international target, the P27 targets ARE UK 4MA1; Cognito NOT re-proposable — the P2 site pool of record; mathantics/Math-with-Mr-J/Organic-Chemistry-Tutor already-inventoried P24 pools, dedupe at judgment); the P27 JUDGMENT LAWS of record (the THREE-RUN audit trail, the P24/P25/P26-committed bar applied verbatim): the TOPIC-LECTURE gate (route B the verbatim adjacent bigram, both tokens df<=2 with >=1 at df==1; route T >=3 agreeing tokens with >=1 defining df==1 token; unique-best over ALL spine points incl. mapped — duplicate-coverage titles skip), the TERMINOLOGY MAP of record (term_map.json — the US->UK phrase-level title normalisation; the df1 law unchanged), the TRANSFORMATION-ROUTE TABLE of record (the 5.2 family section map — the qualifier law + the strict unique-best inside the family + the graph-frame guard; the P24 honest-skip class \'re-adjudicable only with a terminology/section map of record\' gets its named artifact), the DEFINING-TOKEN rule, the ALL-POINTS BEST-MATCH rule, the GENERIC-META blocklist + the structural STOP, the THREE-RUN audit corrections (the bare-rotate TYPE_STEMS gap, the matrix/3D/measures 5.2 frame guards, the F function-algebra df1-flood plot-frame guard, the F no-calculus frame, the H calculus-frame polysemy on 2.8B/2.2A/2.2E/3.3G, the integral/finance-settlement RE_CALC extensions), the paper-question register law (Tier B = 0 of record), the P27 SA-grades NT class (grade 9..12 with no UK token), the oEmbed handle-resolution identity law (309 handle-form author_url rows resolved via the page-identity gate, 0 unresolved), the thumbnail-liveness fallbacks disclosed (7 — the P19..P26 null-payload precedent); zero un-adjudicated admissions machine-checked (the P16 RESERVED lever stays unused))";'
p27 = p27[:m.start()] + P27_LANE_NAME + p27[m.end():]

# ---- (3) the P27B append-after-inherit section (clone of P26B + rename + narrow)
p27b = rename(p26b_block)
m = re.search(r"const P27B = \[.*?\];", p27b, re.S)
assert m
p27b = p27b[:m.start()] + 'const P27B = [\n  "igcse-maths-a-18-foundation",\n];' + p27b[m.end():]

m = re.search(r"// ================================================= P27B[^\n]*\n(// [^\n]*\n)+", p27b)
assert m, "P27B header"
P27B_HEADER = '''// ================================================= P27B — inherit-child append-after-inherit =====
// ONE P4 inherit CHILD carries DIRECT P27 rows (scripts/p27/p27-courses.json is
// the committed partition of record — the P24B/P25B/P26B lesson applied at DESIGN
// time: igcse-maths-a-18-foundation IS a P4-inherit child of
// igcse-maths-a-18-higher specMap 110, the P21B/P22B/P24B/P25B/P26B shape, so
// the partition was designed upfront and the first build runs the direct
// section with igcse-maths-a-18-foundation in the P27B list only):
// igcse-maths-a-18-foundation — the FIRST direct sweep of record (the
// foundation number register: the multiplicative-inverse bigram, the
// compound-interest df1, the upper/lower bounds accuracy register, collect-
// like-terms, the open/closed convention, the inequality-region register, the
// four-quadrants/midpoint/gradient faces, modal class, expected frequency) +
// the transformation block. The child is rebuilt fresh by the inherit section
// above (the cascade reads the EMITTED parents), so the child's own drafts
// cannot be appended before it. Same lane, same drafts, the
// P11B/.../P22B/P24B/P25B/P26B shape. These drafts carry the
// llm-draft-external method only (Tier B = 0 of record — the paper-question
// register law).
'''
p27b = P27B_HEADER + p27b[m.end():]

# ---- (4) splice: the P27 direct section right after the P26 direct block
# (before the P4 inherit loop — ICT + 4MA1-H are pre-inherit); the P27B
# section right after the P26B block (append-after-inherit — 4MA1-F is the
# P4-inherit child). Both before the gate.
src = src[:i_p4] + p27 + src[i_p4:]
i_gate2 = src.find('if (errors.length) {\n  console.error("GATE FAILURES:')
src = src[:i_gate2] + p27b + src[i_gate2:]

# ---- (5) the flags want-spread
old = "...P22, ...P22B, ...P23, ...P24, ...P24B, ...P25, ...P25B, ...P26, ...P26B, ...Object.keys(inhMap.parents),"
new = "...P22, ...P22B, ...P23, ...P24, ...P24B, ...P25, ...P25B, ...P26, ...P26B, ...P27, ...P27B, ...Object.keys(inhMap.parents),"
assert old in src, "want-spread anchor"
src = src.replace(old, new)

open(SRC, "w").write(src)
print("P27 builder patch applied: the P27 direct section + the P27B append-after-inherit section + the flags want-spread")
