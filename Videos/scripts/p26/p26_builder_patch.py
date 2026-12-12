#!/usr/bin/env python3
"""P26 builder patch: append the p26-residual-wave judgment-lane section to
build-content-map-external.mjs (the P25 direct-section clone with the P26 lane
law wording) + the P26B append-after-inherit section (the P25B clone —
ial-chemistry-17 IS a P4-inherit child of cie-a-level-chemistry-25, the
P21B/P22B/P24B/P25B shape; the partition p26-courses.json is the committed design:
pre = [igcse-geography-19], post = [ial-chemistry-17]) + the flags want-spread
gains ...P26, ...P26B."""
import re

SRC = "/home/z/my-project/repos/syllabai-resources/Videos/scripts/build-content-map-external.mjs"
src = open(SRC).read()

# ---- (1) locate the PRECISE block boundaries
i_p25 = src.find("// ================================================= P25 residual-wave judgment lane =====")
i_p4 = src.find("// ================================================= P4 inheritance lane =====")
i_p25b = src.find("// ================================================= P25B — inherit-child append-after-inherit =====")
i_gate = src.find('if (errors.length) {\n  console.error("GATE FAILURES:')
assert -1 not in (i_p25, i_p4, i_p25b, i_gate) and i_p25 < i_p4 < i_p25b < i_gate, (i_p25, i_p4, i_p25b, i_gate)

p25_block = src[i_p25:i_p4]          # the P25 DIRECT section ONLY
p25b_block = src[i_p25b:i_gate]      # the P25B append-after-inherit section ONLY

# ---- (2) the P26 direct section (clone + rename + narrow the course list)
def rename(t):
    return (t.replace("P25B", "P26B").replace("p25b", "p26b")
             .replace("P25", "P26").replace("p25", "p26"))

p26 = rename(p25_block)
m = re.search(r"const P26 = \[.*?\];", p26, re.S)
assert m
p26 = p26[:m.start()] + 'const P26 = [\n  "igcse-geography-19",\n];' + p26[m.end():]

# the P26 comment header + lane name of record
old_header = re.search(r"// ================================================= P26 residual-wave judgment lane =====\n(// [^\n]*\n)+", p26)
assert old_header
P26_HEADER = '''// ================================================= P26 residual-wave judgment lane =====
// The P26 second-pass residual wave (owner-scoped: the 4GE1/WCH deficits the
// P25 deficit-point angle unlocked, owner order "Proceed", 2026-12-12) — the 36
// filed pools of the filing PR #384 (zero un-adjudicated admissions
// machine-checked — the P16 RESERVED lever stays unused) were admitted by the
// wave order per the P15..P25 convention, judgment tranche. 15,523 pool
// uploads dispositioned exactly-once; 153 owner-reviewed rows onto 2 courses
// (0 Tier B + 153 spec rows — the paper-question register law: the P22 4MA1-H
// lesson governs the wave design). Routing: the 4GE1 NAMED-CASE-STUDY gate
// (the machine-checkable route table — the six case-study points + the S3.181
// impacts register; the register-gates-before-board-skips ordering refinement)
// + the WCH DEMONSTRATION gate (the route table — the P25 CP-gate analog
// extended to the demo/experiment/technique supply class) + the spec-code gate
// pass 2 + the chemworks RE-ADJUDICATION of record + the topic-lecture gate
// (route B the verbatim adjacent bigram + route T >=3 tokens with a df==1
// defining token, unique-best over ALL spine points with bind-only-if-unmapped),
// the ENVELOPE TIE-BREAK, the GENERIC-META blocklist + the subject-name STOP
// additions, the POINT-FRAME GUARDS (the run-2/run-3 corrections of record),
// NO topic-over-code route of record for WCH (the spine-code precedence law),
// the CIE-face skip, the chem/geo context guards, the oEmbed-liveness gate.
// The P26B partition is the committed design: ial-chemistry-17 rides the P26B
// append-after-inherit section (the P4-inherit child of
// cie-a-level-chemistry-25 — the P21B/P22B/P24B/P25B shape),
// igcse-geography-19 rides THIS direct section (pre-inherit).
'''
p26 = P26_HEADER + p26[old_header.end():]

m = re.search(r'const P26_LANE_NAME = "[^"]*";', p26)
assert m
P26_LANE_NAME = 'const P26_LANE_NAME = "external-channels-p26 (p26-residual-wave judgment lane, owner-scoped: the SECOND PASS on the two deficits the P25 deficit-point angle unlocked — 4GE1 171 left, the case-study/fieldwork-envelope register; WCH 112 left, the practical-demonstration supply class + the spec-code pass 2 — the 62-query all-new sweep (0 collisions vs the TEN caches, 593 prior strings; 489 distinct channels = 356 truly new + 133 known-deduped) + the identity gate 36/36 + the enumeration 15,523 uploads + the register gate 36 filed (13 T1 + 23 T2 thin/sentinel-disclosed) + 25 sweep-level honest drops of record (the FSc/FBISE/NSC/UPSC/Indian-e-content NT classes, the documentary/news/vlog/preview classes, the wide-explainer class, the density-call 2-hit duplicates — densities recorded) + 9 sentinel re-proposals WITH disclosure (geography-case-studies p15/13 — the literal named-case register, tutor2u p18/15, keducate p17/10, mr-b p17/6, geographer-online p19/5, wgsg-geography p25/3, mr-gedge p25/10 — the population-pyramid PRODUCTION face, the-student-shed p25/5 — BGCSE-face skills, rugby-school-chemistry p25/4 — the demo register; Cognito NOT re-proposable — the P2 site pool of record; Freesciencelessons the legacy-title exclusion); the P26 JUDGMENT LAWS of record (the FOUR-run audit trail, the P24/P25-committed bar applied verbatim): the 4GE1 NAMED-CASE-STUDY gate (the literal case-study shape or a canonical named-case token + the point DOMAIN-class token at content-consistency; the impacts/management discriminator splitting S3.181/S3.182; the register-gates-before-board-skips ordering refinement — the exam branding does not change what the lesson is), the WCH DEMONSTRATION gate (the route table — 2+ route matches = ambiguous skip; the run-2 corrections: the element-token-must-not-be-part-of-a-compound rule, the potassium-METAL+halogen face to the 8.13 register, the bare-metal oxidation-number token dies, the flameless-ration class dies), the WCH spec-code gate pass 2 + the chemworks RE-ADJUDICATION of record, the DEFINING-TOKEN rule (>=1 agreeing token at df==1), the ALL-POINTS BEST-MATCH rule (unique-best over ALL spine points incl. mapped — duplicate-coverage titles skip), the ENVELOPE TIE-BREAK (the duplicated S3/S6 skill families resolve ONLY on the topic-frame token), the GENERIC-META blocklist + the subject-name STOP additions, the POINT-FRAME GUARDS (the run-2/run-3 corrections: the WCH 12.9 feasibility frame vs the conservation-of-mass class, the 4GE1 S8.226 institutions frame vs the monetary-policy face, the 4GE1 S7.224 responses frame vs the climate-evidence faces, the scheme-token/coastal-energy/agriculture-frame/high-pressure-formation case-route classes), NO topic-over-code route of record for WCH (the spine-code precedence law), the CIE-face skip unless an Edexcel token rides (the fiifi dual law), the cross-subject chem/geo context guards (extended with the demo-register and skills-register tokens), the oEmbed-liveness gate (the P19 null-payload law — the dead chemworks 1.4 face does not route, disclosed); the S9 transferable-skills meta points KEEP the P25 structural 0-bind call (30 points disclosed); Tier B = 0 of record (the paper-question register law); zero un-adjudicated admissions machine-checked (the P16 RESERVED lever stays unused))";'
p26 = p26[:m.start()] + P26_LANE_NAME + p26[m.end():]

# ---- (3) the P26B append-after-inherit section (clone of P25B + rename + narrow)
p26b = rename(p25b_block)
m = re.search(r"const P26B = \[.*?\];", p26b, re.S)
assert m
p26b = p26b[:m.start()] + 'const P26B = [\n  "ial-chemistry-17",\n];' + p26b[m.end():]

m = re.search(r"// ================================================= P26B[^\n]*\n(// [^\n]*\n)+", p26b)
assert m, "P26B header"
P26B_HEADER = '''// ================================================= P26B — inherit-child append-after-inherit =====
// ONE P4 inherit CHILD carries DIRECT P26 rows (scripts/p26/p26-courses.json is
// the committed partition of record — the P24B/P25B lesson applied at DESIGN
// time: ial-chemistry-17 IS a P4-inherit child of cie-a-level-chemistry-25, the
// P21B/P22B/P24B/P25B shape, so the partition was designed upfront and the
// first build runs the direct section with ial-chemistry-17 in the P26B list
// only): ial-chemistry-17 — the demonstration-gate route-table binds (rugby-
// school-chemistry, david-read-chemistry, nigel-baldwin-chemistry,
// flinn-scientific, a-plus-squad, l-tull, preuni-chemistry — the flame-test,
// group-reaction, solubility-trend, decomposition, displacement,
// sulfuric/halide, titration/volumetric routes). The child is rebuilt fresh by
// the inherit section above (the cascade reads the EMITTED parents), so the
// child's own drafts cannot be appended before it. Same lane, same drafts, the
// P11B/.../P22B/P24B/P25B shape. These drafts carry the llm-draft-external
// method only (Tier B = 0 of record — the paper-question register law).
'''
p26b = P26B_HEADER + p26b[m.end():]

# ---- (4) splice: the P26 direct section right after the P25 direct block
# (before the P4 inherit loop — igcse-geography-19 is pre-inherit); the P26B
# section right after the P25B block (append-after-inherit — ial-chemistry-17
# is the P4-inherit child). Both before the gate.
src = src[:i_p4] + p26 + src[i_p4:]
# recompute the P25B end: the P25B block now runs to the inserted P26B... the
# P26B section must come AFTER the P25B block — find the gate again (the P26B
# block was built from the P25B text ending at the gate; splicing it right
# before the gate lands it after P25B)
i_gate2 = src.find('if (errors.length) {\n  console.error("GATE FAILURES:')
src = src[:i_gate2] + p26b + src[i_gate2:]

# ---- (5) the flags want-spread
old = "...P22, ...P22B, ...P23, ...P24, ...P24B, ...P25, ...P25B, ...Object.keys(inhMap.parents),"
new = "...P22, ...P22B, ...P23, ...P24, ...P24B, ...P25, ...P25B, ...P26, ...P26B, ...Object.keys(inhMap.parents),"
assert old in src, "want-spread anchor"
src = src.replace(old, new)

open(SRC, "w").write(src)
print("P26 builder patch applied: the P26 direct section + the P26B append-after-inherit section + the flags want-spread")
