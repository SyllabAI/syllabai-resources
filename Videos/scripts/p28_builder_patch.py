#!/usr/bin/env python3
"""P28 builder patch: produces the patched build-content-map-external.mjs content
(the P28 direct-section clone with the P28 lane law wording) + the P28B
append-after-inherit section (the P27B clone — ial-chemistry-17 IS a P4-inherit
child of cie-a-level-chemistry-25 — the P21B/P22B/P24B/P25B/P26B/P27B shape; the
partition p28-courses.json is the committed design: pre = [igcse-geography-19],
post = [ial-chemistry-17]) + the flags want-spread gains ...P28, ...P28B.
Runs IN MEMORY (returns the patched content) — the commit composes via plumbing."""
import re

def patch_builder(src: str) -> str:
    i_p27 = src.find("// ================================================= P27 residual-wave judgment lane =====")
    i_p4 = src.find("// ================================================= P4 inheritance lane =====")
    i_p27b = src.find("// ================================================= P27B — inherit-child append-after-inherit =====")
    i_gate = src.find('if (errors.length) {\n  console.error("GATE FAILURES:')
    assert -1 not in (i_p27, i_p4, i_p27b, i_gate) and i_p27 < i_p4 < i_p27b < i_gate, (i_p27, i_p4, i_p27b, i_gate)

    p27_block = src[i_p27:i_p4]          # the P27 DIRECT section ONLY
    p27b_block = src[i_p27b:i_gate]      # the P27B append-after-inherit section ONLY

    def rename(t):
        return (t.replace("P27B", "P28B").replace("p27b", "p28b")
                 .replace("P27", "P28").replace("p27", "p28"))

    p28 = rename(p27_block)
    m = re.search(r"const P28 = \[.*?\];", p28, re.S)
    assert m
    p28 = p28[:m.start()] + 'const P28 = [\n  "igcse-geography-19",\n];' + p28[m.end():]

    old_header = re.search(r"// ================================================= P28 residual-wave judgment lane =====\n(// [^\n]*\n)+", p28)
    assert old_header
    P28_HEADER = '''// ================================================= P28 residual-wave judgment lane =====
// The P28 residual wave (owner-scoped: the THIRD PASS tier of record — the P27
// closeout's named next-lane candidates 4GE1 158 / WCH 105 — 263 of the 1,826
// residual points, 14.4%, owner order "Proceed", 2026-12-13) — the 30 filed
// pools of the P28 filing PR (zero un-adjudicated admissions machine-checked —
// the P16 RESERVED lever stays unused) were admitted by the wave order per the
// P15..P27 convention, judgment tranche. 25,833 pool uploads dispositioned
// exactly-once; 74 owner-reviewed rows onto 2 courses (0 Tier B + 74 spec rows
// — the paper-question register law). Routing: the TOPIC-LECTURE gate at the
// committed P24 bar PLUS the two P28 MAPS OF RECORD — (1) the FIELDWORK-SKILLS
// ROUTE TABLE of record (the skills register section map for the duplicated
// S3.045..055 / S6.070..080 families: the skill-class head + the point-title
// agreement + the strict unique-best; THE SKILLS-CO-BIND RULE: a pure-skills
// face binds ALL UNBOUND faces of its duplicated family — the skill text is
// duplicated spine content, NOT evidential ambiguity; the P26 envelope
// tie-break continues to govern ladder ties) — the P27 closeout's named 4GE1
// unlock; (2) the WCH SIBLING-FACE ROUTE TABLE of record (the named
// entropy/carbonyl unlock: the df1-FREE ALL-POINTS BEST-MATCH over ALL spine
// points with duplicate-coverage discipline — a title whose honest best is a
// MAPPED sibling skips; the bind fires ONLY when the winner is unmapped and
// inside the named families and the title carries the family head). The
// SEVEN-RUN audit trail corrections of record (each disclosed): the run-2
// sharpened laws (the all-points re-base, the demo 8.26 calculation-class
// forbid, the point-frame guards 8.26/2.7/10.8/5.4/1.4/12.x/8.16/19.10/18.1/
// 15.14/15.21/15.18/15.19/9.3/8.1, the named duplicate-coverage/off-spine dies
// zwitterion/Grignard/molecule-mass/1H-NMR/nitrile-reduction/diol/KCN/
// halogenoalkane-ammonia/ester-hydrolysis), the run-3 frames (8.28/10.17), the
// run-4 corrections (the 18.1 two-set evidence frame, the acid+carbonate and
// alcohol-oxidation dies), the run-5 correction (the demo 8.14
// 'dioxide-substring' forbid — 'carbon dioxide' matched the unanchored oxide
// regex), the run-6 corrections (the S9.116/S9.121/S4.195 SUBJECT frames — the
// maths histogram/direct-proportion and physics energy-dissipation faces die;
// the statistical-family geography-frame; the bare-sketching head) -> run-7 74
// VERIFIED. The P28B partition is the committed design:
// ial-chemistry-17 rides the P28B append-after-inherit section (the P4-inherit
// child of cie-a-level-chemistry-25 — the P21B/P22B/P24B/P25B/P26B/P27B shape);
// igcse-geography-19 rides THIS direct section (pre-inherit).
'''
    p28 = P28_HEADER + p28[old_header.end():]

    m = re.search(r'const P28_LANE_NAME = "[^"]*";', p28)
    assert m
    P28_LANE_NAME = 'const P28_LANE_NAME = "external-channels-p28 (p28-residual-wave judgment lane, owner-scoped: the THIRD PASS tier of record — the P27 closeout\x27s named next-lane candidates: igcse-geography-19 158 left (the fieldwork-skills bindable faces + the topic-point remainder) / ial-chemistry-17 105 left (the entropy/carbonyl sibling faces the df1 bar honestly skips + the analysis faces) — 263 of the 1,826 residual points, 14.4% — the 165-query all-new sweep (0 collisions vs the TWELVE caches, 720 unique prior strings; 1,203 distinct channels = 899 truly new + 304 known/sentinel) + the identity gate 30/30 + the enumeration 25,833 uploads + the register gate 30 filed (13 T1 + 17 T2 thin/sentinel-disclosed) + the sweep-level honest drops ledgered + 11 sentinel re-proposals WITH disclosure per the P22 Burdett promotion law (professor-dave-explains x45 deficit-point hits — the highest WCH sentinel density; jcgeogsupport/mrs-geography p17; pimlico/mrs-davies/geography-masterclass p25; najam/khan-organic/wayne-breslyn/melissa/tyler) — the sentinel geography field re-proposals directly address the P25 structural-0-bind call of record; the P28 JUDGMENT LAWS of record (the SEVEN-RUN audit trail, all corrections disclosed): the TOPIC-LECTURE gate (route B the verbatim adjacent bigram, both tokens df<=2 with >=1 at df==1; route T >=3 agreeing tokens with >=1 defining df==1 token; unique-best over ALL spine points incl. mapped — duplicate-coverage titles skip), the FIELDWORK-SKILLS ROUTE TABLE of record (the skills register section map + the SKILLS-CO-BIND RULE over the duplicated S3/S6 families — the P27 closeout\x27s named 4GE1 unlock), the WCH SIBLING-FACE ROUTE TABLE of record (the df1-FREE ALL-POINTS BEST-MATCH restricted to the named entropy/carbonyl families with duplicate-coverage discipline — the P27 closeout\x27s named WCH unlock), the DEFINING-TOKEN rule, the ALL-POINTS BEST-MATCH rule, the GENERIC-META blocklist + the structural STOP, the standing gates (the WCH CORE-PRACTICAL gate P25, the spec-code gate pass 2, the DEMONSTRATION route table P26, the 4GE1 NAMED-CASE-STUDY gate P26, the REGISTER-GATES-BEFORE-BOARD-SKIPS ordering P26, the envelope tie-break P26), the SEVEN-RUN audit corrections (the run-2 sharpened laws: the all-points re-base, the demo 8.26 calculation-class forbid, the point-frame guards, the named duplicate-coverage/off-spine dies; the run-3 frames; the run-4 two-set 18.1 evidence frame + the acid+carbonate/alcohol-oxidation dies; the run-5 8.14 dioxide-substring forbid; the run-6 S9.116/S9.121/S4.195 subject frames + the statistical-family geography-frame + the bare-sketching head), the paper-question register law (Tier B = 0 of record), the oEmbed handle-resolution identity law (67 handle-form author_url rows resolved via the page-identity gate, 0 unresolved), the thumbnail-liveness fallbacks disclosed (7 — the P19..P27 null-payload precedent); zero un-adjudicated admissions machine-checked (the P16 RESERVED lever stays unused))";'
    p28 = p28[:m.start()] + P28_LANE_NAME + p28[m.end():]

    p28b = rename(p27b_block)
    m = re.search(r"const P28B = \[.*?\];", p28b, re.S)
    assert m
    p28b = p28b[:m.start()] + 'const P28B = [\n  "ial-chemistry-17",\n];' + p28b[m.end():]

    m = re.search(r"// ================================================= P28B[^\n]*\n(// [^\n]*\n)+", p28b)
    assert m, "P28B header"
    P28B_HEADER = '''// ================================================= P28B — inherit-child append-after-inherit =====
// ONE P4 inherit CHILD carries DIRECT P28 rows (scripts/p28/p28-courses.json is
// the committed partition of record — the P24B/P25B/P26B/P27B lesson applied at
// DESIGN time: ial-chemistry-17 IS a P4-inherit child of
// cie-a-level-chemistry-25, the P21B/P22B/P24B/P25B/P26B/P27B shape, so the
// partition was designed upfront and the first build runs the direct section
// with ial-chemistry-17 in the P28B list only):
// ial-chemistry-17 — the SIBLING-FACE register harvest of record (the named
// entropy/carbonyl unlock: 12.2 disorder, 12.4 natural direction, 12.6 total
// entropy, 15.4 racemic, 15.6 aldehyde/ketone nomenclature, 15.7 properties,
// 15.9 carboxylic nomenclature, 15.10 properties, 15.12 carboxylic-acid
// reactions incl. the ESTERIFICATION clause, 15.13 acyl/ester nomenclature,
// 15.14 acyl-chloride reactions — the Emaan spec-verbatim register, 15.18/15.19
// 13C-NMR) + the ladder binds (8.1/8.14/8.16/8.17/1.12/9.3/10.10/10.21/18.1/
// 19.5 — the Emaan aromatic-amine spec-verbatim register, 5.7). The child is
// rebuilt fresh by the inherit section above (the cascade reads the EMITTED
// parents), so the child's own drafts cannot be appended before it. Same lane,
// same drafts, the P11B/.../P27B shape. These drafts carry the
// llm-draft-external method only (Tier B = 0 of record — the paper-question
// register law).
'''
    p28b = P28B_HEADER + p28b[m.end():]

    # splice: the P28 direct section right after the P27 direct block (before the
    # P4 inherit loop — 4GE1 is pre-inherit); the P28B section right after the P27B
    # block (append-after-inherit — WCH is the P4-inherit child). Both before the gate.
    src = src[:i_p4] + p28 + src[i_p4:]
    i_gate2 = src.find('if (errors.length) {\n  console.error("GATE FAILURES:')
    src = src[:i_gate2] + p28b + src[i_gate2:]

    old = "...P22, ...P22B, ...P23, ...P24, ...P24B, ...P25, ...P25B, ...P26, ...P26B, ...P27, ...P27B, ...Object.keys(inhMap.parents),"
    new = "...P22, ...P22B, ...P23, ...P24, ...P24B, ...P25, ...P25B, ...P26, ...P26B, ...P27, ...P27B, ...P28, ...P28B, ...Object.keys(inhMap.parents),"
    assert old in src, "want-spread anchor"
    src = src.replace(old, new)
    return src

if __name__ == "__main__":
    import sys
    src = open(sys.argv[1]).read()
    out = patch_builder(src)
    open(sys.argv[2], "w").write(out)
    print(f"patched builder: {len(src)} -> {len(out)} bytes")
