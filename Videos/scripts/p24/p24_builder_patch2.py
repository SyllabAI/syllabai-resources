#!/usr/bin/env python3
"""P24B correction of record: the P24 direct section listed all three targets as
pre-inherit, but ial-biology-18 IS a P4-inherit child (of cie-a-level-biology-25 —
the P21B/P22B shape). The inherit cascade rebuilds child files AFTER the direct
sections, so WBI's direct P24 rows were dropped on the first build. This patch:
(1) narrows const P24 to the two non-children, (2) inserts the P24B
append-after-inherit section for ial-biology-18 (the P22B clone), (3) adds
...P24B to the flags want-spread, (4) rewrites the committed partition
p24-courses.json, (5) corrects the lane doc."""
import json as _json, re

SRC = "/home/z/my-project/repos/syllabai-resources/Videos/scripts/build-content-map-external.mjs"
src = open(SRC).read()

# (1) narrow the P24 pre list
m = re.search(r"const P24 = \[.*?\];", src, re.S)
assert m, "P24 list"
src = src[:m.start()] + 'const P24 = [\n  "igcse-ict-17",\n  "igcse-maths-a-18-higher",\n];' + src[m.end():]

# (2) the P24B section — clone of the P22B block
i_p22b = src.find("// ================================================= P22B — inherit-child append-after-inherit =====")
i_gate = src.find("if (errors.length) {\n  console.error(\"GATE FAILURES:")
assert -1 not in (i_p22b, i_gate) and i_p22b < i_gate, (i_p22b, i_gate)
p22b = src[i_p22b:i_gate]

def rename(t):
    return t.replace("P22B", "P24B").replace("p22b", "p24b").replace("P22", "P24").replace("p22", "p24")

p24b = rename(p22b)

m = re.search(r"const P24B = \[.*?\];", p24b, re.S)
assert m
p24b = p24b[:m.start()] + 'const P24B = [\n  "ial-biology-18",\n];' + p24b[m.end():]

m = re.search(r"// ================================================= P24B[^\n]*\n(// [^\n]*\n)+", p24b)
assert m, "P24B header"
HEADER = '''// ================================================= P24B — inherit-child append-after-inherit =====
// ONE P4 inherit CHILD carries DIRECT P24 rows (scripts/p24/p24-courses.json is
// the committed partition of record — the P24B correction of record: the first
// emit build ran the direct section with all three targets pre-inherit and the
// inherit cascade then rebuilt ial-biology-18 fresh from the EMITTED parent
// cie-a-level-biology-25, dropping its 47 direct rows): ial-biology-18 —
// lisa-the-science-tutor's Edexcel-IAL core-practical CP1..CP18 numbered register
// + the topic-explainer class, launchpad-learning's multi-board A-level biology
// register, biology-practicals-and-revision's practicals register, clever-cracker
// and jo-phillips' topic registers. The child is rebuilt fresh by the inherit
// section above (the cascade reads the EMITTED parents), so the child's own
// drafts cannot be appended before it. Same lane, same drafts, the
// P11B/.../P21B/P22B shape. These drafts carry the llm-draft-external method
// only (Tier B = 0 of record — the paper-question register law).
'''
p24b = HEADER + p24b[m.end():]

src = src[:i_gate] + p24b + src[i_gate:]

# (3) the flags want-spread
old = "...P22, ...P22B, ...P23, ...P24, ...Object.keys(inhMap.parents),"
new = "...P22, ...P22B, ...P23, ...P24, ...P24B, ...Object.keys(inhMap.parents),"
assert old in src
src = src.replace(old, new)

open(SRC, "w").write(src)

# (4) the committed partition
pc = _json.load(open("/home/z/my-project/work/p24/p24-courses.json"))
pc["pre"] = ["igcse-ict-17", "igcse-maths-a-18-higher"]
pc["post"] = ["ial-biology-18"]
_json.dump(pc, open("/home/z/my-project/work/p24/p24-courses.json", "w"), indent=1)

# (5) the lane doc correction
DOC = "/home/z/my-project/repos/syllabai-resources/Videos/docs/P24-RESIDUAL-LANE.md"
doc = open(DOC).read()
doc = doc.replace(
    "flags.json status sentence hand-synced per the committed unchanged-course-set law (videoMap.courses unchanged at 96). Registry lanes + p24 inputs recorded per course (P24_LANE_NAME + the '+ p24-residual-wave' suffix).",
    "flags.json status sentence hand-synced per the committed unchanged-course-set law (videoMap.courses unchanged at 96). Registry lanes + p24 inputs recorded per course (P24_LANE_NAME + the '+ p24-residual-wave' suffix). **The P24B partition correction of record: ial-biology-18 IS a P4-inherit child (of cie-a-level-biology-25 — the P21B/P22B shape); the first emit build ran the direct section with all three targets pre-inherit and the inherit cascade rebuilt WBI fresh, dropping its 47 direct rows — the P24B append-after-inherit section re-appends them (p24-courses.json is the committed partition: pre = igcse-ict-17 + igcse-maths-a-18-higher, post = ial-biology-18).**")
open(DOC, "w").write(doc)
print("P24B correction applied: builder + partition + lane doc")
