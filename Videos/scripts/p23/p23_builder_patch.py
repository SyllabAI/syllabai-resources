#!/usr/bin/env python3
"""Append the P23 (direct, pre-inherit — NO P23B: none of the three targets is a
P4 child, the P16 shape) section to build-content-map-external.mjs — a clone of
the P22 direct section with the P23 lane law wording."""
import json as _json, re

SRC = "/home/z/my-project/worktrees/p23-judgment/Videos/scripts/build-content-map-external.mjs"
src = open(SRC).read()

i_p22 = src.find("// ================================================= P22 residual-wave judgment lane =====")
i_p4inh = src.find("// ================================================= P4 inheritance lane =====")
assert -1 not in (i_p22, i_p4inh) and i_p22 < i_p4inh, (i_p22, i_p4inh)

direct = src[i_p22:i_p4inh]       # the P22 direct section ONLY

def rename(t):
    t = t.replace("P22", "P23").replace("p22", "p23")
    return t

direct = rename(direct)

pc = _json.load(open("/home/z/my-project/work/p23/p23-courses.json"))
pre_list = ",\n  ".join(f'"{c}"' for c in pc["pre"])
assert not pc["post"], "P23 expects NO post-inherit children (the P16 shape)"

m = re.search(r"const P23 = \[.*?\];", direct, re.S)
assert m
direct = direct[:m.start()] + "const P23 = [\n  " + pre_list + ",\n];" + direct[m.end():]
m = re.search(r'const P23_LANE_NAME = ".*?";\n', direct, re.S)
assert m, "lane name"
LANE = ('const P23_LANE_NAME = "external-channels-p23 (p23-residual-wave judgment lane, owner-scoped: the fresh post-P22 residual sweep over the english/humanities registers lit-21 96 / GP-21 70 / EM-20 64 — the lit-21 Class W set-text register (wetherby-senior-english\'s Vol 2 Part 4 list BY NAME — the school-department channel carrying the biggest lit-21 residual list —, jazmin-henareh\'s CIE IGCSE Literature register incl. the Stories of Ourselves face, mr-ellis-english\'s Songs of Ourselves REVISION register, aurora-realm-of-english-literature\'s Crumbs drama register — the first dedicated drama-list channel any sweep has caught, the multi-work explainer class of thecursed-culture, the prose set texts and the 2023-2025 drama lists), the GP TOPIC register verbatim (ace-the-exam — the fifth un-adjudicated admission of record, the P16 RESERVED-adjudication precedent) + the 8021 session/paper anchors (the P12 law + the P20 worked-example amendment), and the 8291 EM verbatim topic/section binding + the AICE Unit-N-over-code law (the P20 modular-science analog) — the P23 SURNAME author law (last-token equality; the plain 1-token intersection is NOT agreement) and the SHORT-WORK RE-ADJUDICATION GATE of record (binds of single-word/<10-char work names need an agreeing author or the CIE-lit register token — the first run\'s degenerate idiom/trivia rows corrected: 24 gated) + the GP >=2-informative-token containment bar (the degenerate single-token bar of the P11 lesson); the FIVE un-adjudicated P15-era inventory admissions (english-with-ms-irum 132 / virtual-pathways 349 / miss-cutu 51 / mini-lessons-gp 4 / ace-the-exam 2,500 — machine-checked zero disposition records across p15..p22) admitted per the P16 RESERVED-adjudication precedent; igcse-geography-19 = 0 binds AS CALLED (no pool — the scarcity call of record))";\n')
direct = direct[:m.start()] + LANE + direct[m.end():]

# the section comment block: rewrite the P22-specific wording to the P23 law
i0 = 0
i1 = direct.find("const P23 = [")
assert 0 <= i0 < i1
HEADER = '''// ================================================= P23 residual-wave judgment lane =====
// The P23 residual wave (owner-scoped: the english/humanities registers, owner
// order "Proceed" on the P23 proposal, 2026-12-02) — the 15 filed pools of the
// filing PR #374 PLUS the FIVE un-adjudicated P15-era inventory admissions
// (english-with-ms-irum / virtual-pathways / miss-cutu / mini-lessons-gp /
// ace-the-exam — machine-checked zero disposition records across p15..p22, the
// P16 RESERVED-adjudication precedent) were admitted by the wave order per the
// P15..P22 convention, judgment tranche (this PR). 19,480 pool uploads
// dispositioned exactly-once; 174 owner-reviewed rows onto 3 courses (16 Tier B
// 8021 session/paper anchors + 158 spec rows). Routing: the P16 Class W set-text
// law + the P17/P18 amendments with the P23 SURNAME author law (last-token
// equality) and the SHORT-WORK RE-ADJUDICATION GATE of record (binds of
// single-word/<10-char work names need an agreeing author or the CIE-lit
// register token — the first run's degenerate idiom/trivia rows corrected), the
// GP TOPIC >=2-informative-token containment bar (the degenerate single-token
// bar of the P11 lesson), the 8021 session/paper anchors (the P12 law + the P20
// worked-example amendment), the EM verbatim topic/section-name binding (the
// P13 law), the AICE Unit-N-over-code law (the P20 modular-science analog) and
// the distinctive-token ladder (df<=3). No P23B: none of the three targets is a
// P4 inherit child (the P16 shape — a pre-inherit-only lane).
'''
direct = HEADER + direct[i1:]

src = src[:i_p4inh] + direct + src[i_p4inh:]

# the FRESH spread gains ...P23 (no P23B)
old_spread = "...P21, ...P21B, ...P22, ...P22B, ...Object.keys(inhMap.parents),"
new_spread = "...P21, ...P21B, ...P22, ...P22B, ...P23, ...Object.keys(inhMap.parents),"
assert old_spread in src
src = src.replace(old_spread, new_spread)

open(SRC, "w").write(src)
print("P23 section inserted; FRESH spread updated")
