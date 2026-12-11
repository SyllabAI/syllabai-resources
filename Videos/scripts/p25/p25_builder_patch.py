#!/usr/bin/env python3
"""P25 builder patch: append the p25-residual-wave judgment-lane section to
build-content-map-external.mjs (the P24 direct-section clone with the P25 lane
law wording) + the P25B append-after-inherit section (the P24B clone —
ial-chemistry-17 IS a P4-inherit child of cie-a-level-chemistry-25, the
P21B/P22B/P24B shape; the partition p25-courses.json is the committed design:
pre = [igcse-geography-19], post = [ial-chemistry-17]) + the flags want-spread
gains ...P25, ...P25B."""
import re

SRC = "/home/z/my-project/repos/syllabai-resources/Videos/scripts/build-content-map-external.mjs"
src = open(SRC).read()

# ---- (1) locate the PRECISE block boundaries (the P24 direct block ends where
# the P4 inheritance lane begins; the P24B block ends at the gate)
i_p24 = src.find("// ================================================= P24 residual-wave judgment lane =====")
i_p4 = src.find("// ================================================= P4 inheritance lane =====")
i_p24b = src.find("// ================================================= P24B — inherit-child append-after-inherit =====")
i_gate = src.find('if (errors.length) {\n  console.error("GATE FAILURES:')
assert -1 not in (i_p24, i_p4, i_p24b, i_gate) and i_p24 < i_p4 < i_p24b < i_gate, (i_p24, i_p4, i_p24b, i_gate)

p24_block = src[i_p24:i_p4]          # the P24 DIRECT section ONLY
p24b_block = src[i_p24b:i_gate]      # the P24B append-after-inherit section ONLY

# ---- (2) the P25 direct section (clone + rename + narrow the course list)
def rename(t):
    return (t.replace("P24B", "P25B").replace("p24b", "p25b")
             .replace("P24", "P25").replace("p24", "p25"))

p25 = rename(p24_block)
m = re.search(r"const P25 = \[.*?\];", p25, re.S)
assert m
p25 = p25[:m.start()] + 'const P25 = [\n  "igcse-geography-19",\n];' + p25[m.end():]

# the P25 comment header + lane name of record
old_header = re.search(r"// ================================================= P25 residual-wave judgment lane =====\n(// [^\n]*\n)+", p25)
assert old_header
P25_HEADER = '''// ================================================= P25 residual-wave judgment lane =====
// The P25 residual wave (owner-scoped: the 4GE1/WCH tier, owner order
// "Proceed with Next lane", 2026-12-11) — the 26 filed pools of the filing PR
// #381 (zero un-adjudicated admissions machine-checked — the P16 RESERVED lever
// stays unused) were admitted by the wave order per the P15..P24 convention,
// judgment tranche. 7,818 pool uploads dispositioned exactly-once; 80
// owner-reviewed rows onto 2 courses (0 Tier B + 80 spec rows — the
// paper-question register law: the P22 4MA1-H lesson governs the wave design).
// Routing: the WCH machine-checkable CP gate with the content-consistency
// requirement + the spec-code register + the topic-lecture gate (route B
// the verbatim adjacent bigram + route T >=3 tokens with a df==1 defining
// token, unique-best over ALL spine points with bind-only-if-unmapped), the
// GENERIC-META blocklist + the modifier/condition additions, the subject-name
// STOP additions, the POINT-FRAME GUARDS (WCH 2.4; 4GE1 S2.175), NO
// topic-over-code route of record for WCH (the 4CH1-numbering collision class
// — the spine-code precedence law), the CIE-face skip, the chem/geo context
// guards. The P25B partition is the committed design: ial-chemistry-17 rides
// the P25B append-after-inherit section (the P4-inherit child of
// cie-a-level-chemistry-25 — the P21B/P22B/P24B shape), igcse-geography-19
// rides THIS direct section (pre-inherit).
'''
p25 = P25_HEADER + p25[old_header.end():]

m = re.search(r"const P25_LANE_NAME = \"[^\"]*\";", p25)
assert m
P25_LANE_NAME = 'const P25_LANE_NAME = "external-channels-p25 (p25-residual-wave judgment lane, owner-scoped: the fresh post-P24 residual sweep over the next tier 4GE1 183 / WCH 141 — the geography queries at the DEFICIT-POINT granularity the five prior geography sweeps never ran (the 47 prior strings were paper/revision/case-study/unit-topic level) and the chemistry queries at the DEFICIT-POINT granularity incl. the SIX specific unmapped CORE PRACTICALS the six prior chemistry sweeps never ran (CP1 molar volume, CP3 HCl concentration, CP5 halogenoalkane hydrolysis rates, CP6 2-methylpropan-2-ol chlorination, CP7 propan-1-ol oxidation, CP15 unknowns analysis) — the 111-query all-new sweep (0 collisions vs the NINE caches, 482 prior strings; 489 distinct channels = 385 truly new + 104 known-deduped) + the identity gate 26/26 + the enumeration 7,818 uploads + the register gate 26 filed (13 T1 + 13 T2 thin/sentinel-disclosed) + 23 sweep-level honest drops of record (the AP/UPSC/Grade-12-SA/HSC/kids/wide-explainer NT classes, densities recorded) + 10 sentinel re-proposals WITH disclosure (the-chemistry-tutor p18/51, chemistry-student p19/37, chemistry-with-ir p15/14, allery-chemistry p15/13+P2F lineage, hrb-education p17/13, science-shorts p15/7, viking-geo p15/7 — the FIRST 4GE1 on-register pool any sweep has caught, royal-society-of-chemistry p20/6, tailored-tutors p22/5, toby-dunkin p17/5); the P25 JUDGMENT LAWS of record (the three-run audit trail, the P24-committed bar applied verbatim): the WCH CP gate with the CONTENT-CONSISTENCY requirement (the CP self-numbering-conflict class dies), the SPEC-CODE gate (the explicit point code + topic-token agreement, prefix-safe), the DEFINING-TOKEN rule (>=1 agreeing token at df==1), the ALL-POINTS BEST-MATCH rule (unique-best over ALL spine points incl. mapped — duplicate-coverage titles skip), the GENERIC-META blocklist + the P25 modifier/condition additions (large/scale/small, cold/hot/dilute/concentrated/aqueous) and the subject-name STOP additions (chemistry/chemical/geography/across/red), route B the verbatim adjacent bigram + route T >=3 tokens with a df1 defining token, the POINT-FRAME GUARDS (the WCH 2.4 number-determination frame; the 4GE1 S2.175 coastal frame vs the river-management class), NO topic-over-code route of record for WCH (the 4CH1-numbering collision class — the spine-code precedence law), the CIE-face skip (9701/0620/Cambridge) unless an Edexcel token rides (the fiifi dual law), the cross-subject chem/geo context guards, the 41 allery shipped ids skipping as duplicate coverage (the P2F pool of record lineage, machine-checked 41/41 inside the p2f TSV); the S9 transferable-skills meta points carry the STRUCTURAL 0-bind call of record (30 points with <=2 content tokens — no video supply as topic lectures, disclosed); Tier B = 0 of record (the paper-question register law); zero un-adjudicated admissions machine-checked (the P16 RESERVED lever stays unused))";'
p25 = p25[:m.start()] + P25_LANE_NAME + p25[m.end():]

# ---- (3) the P25B append-after-inherit section (clone of P24B + rename + narrow)
p25b = rename(p24b_block)
m = re.search(r"const P25B = \[.*?\];", p25b, re.S)
assert m
p25b = p25b[:m.start()] + 'const P25B = [\n  "ial-chemistry-17",\n];' + p25b[m.end():]

m = re.search(r"// ================================================= P25B[^\n]*\n(// [^\n]*\n)+", p25b)
assert m, "P25B header"
P25B_HEADER = '''// ================================================= P25B — inherit-child append-after-inherit =====
// ONE P4 inherit CHILD carries DIRECT P25 rows (scripts/p25/p25-courses.json is
// the committed partition of record — the P24B lesson applied at DESIGN time:
// ial-chemistry-17 IS a P4-inherit child of cie-a-level-chemistry-25, the
// P21B/P22B/P24B shape, so the partition was designed upfront and the first
// build runs the direct section with ial-chemistry-17 in the P25B list only):
// ial-chemistry-17 — lifeboat-teachers' Edexcel-IAL core-practical CP1/CP3/CP5/
// CP6/CP7/CP15 numbered register (the machine-checkable WCH CP gate + the
// content-consistency requirement), chemworks' IAL spec-code register, the
// A2-topic lecture registers (chemistry-student, chemistry-with-ir,
// the-chemistry-tutor, lifeboat's A2 faces, toby-dunkin, education-equation,
// allery-chemistry's Edexcel faces, gradefruit, chemistry-in-a-nutshell,
// science-shorts) and the allery-chemistry 41 shipped-id duplicate-coverage
// skips. The child is rebuilt fresh by the inherit section above (the cascade
// reads the EMITTED parents), so the child's own drafts cannot be appended
// before it. Same lane, same drafts, the P11B/.../P22B/P24B shape. These drafts
// carry the llm-draft-external method only (Tier B = 0 of record — the
// paper-question register law).
'''
p25b = P25B_HEADER + p25b[m.end():]

# ---- (4) splice: the P25 direct section right after the P24 direct block
# (before the P4 inherit loop — igcse-geography-19 is pre-inherit); the P25B
# section right after the P24B block (append-after-inherit — ial-chemistry-17
# is the P4-inherit child). Both before the gate.
src = src[:i_p4] + p25 + src[i_p4:]
# recompute the gate index after the first insertion
i_gate2 = src.find('if (errors.length) {\n  console.error("GATE FAILURES:')
src = src[:i_gate2] + p25b + src[i_gate2:]

# ---- (5) the flags want-spread
old = "...P22, ...P22B, ...P23, ...P24, ...P24B, ...Object.keys(inhMap.parents),"
new = "...P22, ...P22B, ...P23, ...P24, ...P24B, ...P25, ...P25B, ...Object.keys(inhMap.parents),"
assert old in src, "want-spread anchor"
src = src.replace(old, new)

open(SRC, "w").write(src)
print("P25 builder patch applied: the P25 direct section + the P25B append-after-inherit section + the flags want-spread")
