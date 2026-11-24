#!/usr/bin/env python3
"""T-OEQ-IAL-PHYSICS-1 Wave AF (RUN-032) authored entries, part A: the
2026-01 01A Answer-Book variant WPH11/01A questions 1-10 (10 MCQ entries).
S-L1 teaching content only; every numeric token evidence-backed
(problem/stem/MS/choices/siblings/formula sheet) or a verified
plain-arithmetic chain recomputed by code before authoring
(scripts/wave_af_chain_check.py), in the established Wave-G..AE authoring
style, with the V4 scanner grammar applied (plain chains only; trig, root,
pi and power-of-ten forms never carry a claimed result — the printed
working is quoted instead).
Disclosed of record: the load-bearing figure claims (Q2 the four vector
diagrams — C the tip-to-tail construction with the resultant drawn from
the start of X to the end of Y, D the same triangle with the resultant
arrow reversed; Q8 P the two-spring series line and Q the two-spring
parallel frame; Q9 the rubber-band loading/unloading loop with P the
spurious area above the loading curve, Q the loop interior and R the area
under the unloading curve; Q16 the acceleration-time graph of record: +2.0
m s-2 from 0 to 1.6 s, zero from 1.6 s to 3.0 s, -0.8 m s-2 from 3.0 s to
7.0 s; Q19 the pulley frame with two rope segments supporting the moving
pulley) were adjudicated eyes-on against page renders of record (110 dpi
from the QP PDF of record; PDF pages 2, 6, 7, 15, 16, 17 and 19), archived
at download/ial-physics-lane/wave-af/evidence/; the Q2 served choice rows
carry fragments only (the flattened-stem class), so the option shapes are
discussed via the preserved printed shapes.
"""

AF_A = {}

AF_A["2026-01-01A:1"] = (
    "**Answer: D.** A scalar quantity is specified completely by a "
    "magnitude with a unit, and work done is energy transferred — a plain "
    "number of joules with no direction attached. A is wrong because force "
    "is a vector: it carries the direction in which it pushes or pulls. B "
    "is wrong because momentum is mass multiplied by velocity, and the "
    "velocity brings the direction with it. C is wrong because velocity is "
    "speed with its direction of motion, the textbook vector. Only work "
    "has no direction of its own."
)

AF_A["2026-01-01A:2"] = (
    "**Answer: C.** Vectors are added tip-to-tail: X is drawn first, Y is "
    "drawn starting from the tip of X, and the resultant closes the "
    "triangle from the start of X to the end of Y, pointing the way the "
    "two forces together would actually push. Option C shows exactly that "
    "construction — X along the top, Y continuing from the tip of X, and "
    "the resultant force arrow drawn in the direction from the start of X "
    "to the end of Y. A and B are wrong because X and Y are drawn from the "
    "same starting point (tail-to-tail) rather than one after the other, "
    "so the vectors have not been added. D is wrong because the resultant "
    "arrow runs backwards along the closing side — from the end of Y back "
    "towards the start of X — the wrong direction. (Option shapes "
    "adjudicated eyes-on against the page render of record.)"
)

AF_A["2026-01-01A:3"] = (
    "**Answer: D.** On a stress-strain graph the material obeys Hooke's "
    "law only up to the limit of proportionality, after which it deforms "
    "plastically: the point at which it first gives way and continues to "
    "strain without extra stress is the yield point. Point X sits beyond "
    "the straight-line region, where the curve flattens as copper yields. "
    "A is wrong because the fracture point lies at the extreme end of the "
    "graph, where the material finally breaks, not at this first flattening. "
    "B is wrong because proportionality ends earlier, where the curve "
    "first leaves the straight line, before X is reached. C is wrong "
    "because the graph climbs higher after X — the tensile strength is the "
    "maximum of the curve, not this first plateau."
)

AF_A["2026-01-01A:4"] = (
    "**Answer: B.** Power is the rate of energy transfer, so the useful "
    "work done in time t is P × t, measured in joules. That work goes into "
    "pulling the trailer through the distance s against the force F, and "
    "work = force × distance, so F = Pt ÷ s. The units confirm it: "
    "W × s ÷ m equals J ÷ m, which is N. A is wrong because P × t × s "
    "gives units of J m, not N. C is wrong because its arrangement gives "
    "units of W m s−1, not N. D is wrong because its arrangement gives "
    "units of m s W−1, not N."
)

AF_A["2026-01-01A:5"] = (
    "**Answer: C.** Density is mass divided by volume, and the stem gives "
    "the weight, not the mass: the mass must come from W = mg. As plain "
    "chains, the mass is 35.0 ÷ 9.81 = 3.57 kg (with g = 9.81 N kg−1 from "
    "the formula sheet), and 3.57 ÷ 1.32 = 2.70 for the mantissa — with "
    "the 10−3 m3 volume carried through the powers of ten, this is the "
    "printed option C, 35.0 ÷ (9.81 × 1.32 × 10−3): the weight divided by "
    "g and by the volume in one line, giving the density of the aluminium "
    "in kg m−3. A is wrong because it multiplies by g instead of "
    "dividing, giving units of m3 kg−1 — an inverse density. B is wrong "
    "because it multiplies the weight by g as well as by the volume. D is "
    "wrong because it multiplies the weight and g and only then divides "
    "by the volume, giving units of N2 kg−1 m−3."
)

AF_A["2026-01-01A:6"] = (
    "**Answer: C.** For a fall from rest, s = ½at², so a = 2s ÷ t²: the "
    "2 belongs above the line and the time is squared underneath. With "
    "s = 0.32 m and t = 0.63 s, the expression of record is "
    "(2 × 0.32) ÷ 0.63² — as plain chains, 2 × 0.32 = 0.64 and "
    "0.63 × 0.63 = 0.3969, giving 0.64 ÷ 0.3969 = 1.61 m s−2, a sensible "
    "value for the Moon. A is wrong because it puts the 2 below the line "
    "and squares the wrong number. B is wrong because the 2 sits below "
    "the line. D is wrong because it never squares the 0.63."
)

AF_A["2026-01-01A:7"] = (
    "**Answer: B.** The sphere is already fully submerged, so the volume "
    "of liquid it displaces does not change as it falls: the upthrust, "
    "which equals the weight of that displaced liquid, stays constant "
    "throughout. The viscous drag, however, grows with speed, and the "
    "sphere is speeding up as it accelerates downwards, so the drag "
    "increases until it balances the resultant and the sphere reaches "
    "terminal velocity. A and C are wrong because the upthrust does not "
    "increase — the displaced volume is fixed. C and D are wrong because "
    "the drag is not constant — it rises with the increasing speed."
)

AF_A["2026-01-01A:8"] = (
    "**Answer: D.** With one spring alone carrying force F, the elastic "
    "strain energy is E = ½Fe, where e is its extension. In arrangement P "
    "the two identical springs hang in series, end to end, so each spring "
    "carries the full force F and extends by e; the total extension is "
    "2e and the total energy is ½F × 2e = Fe = 2E. In arrangement Q the "
    "two springs sit side by side in parallel between the two bars, so "
    "each carries half the force, F ÷ 2, and extends by e ÷ 2; the total "
    "extension is e ÷ 2 and the total energy is ½F × (e ÷ 2) = E ÷ 2. "
    "A and B are wrong because springs in series increase the extension, "
    "they do not halve it. C is wrong because springs in parallel decrease "
    "the extension for the same force, they do not double it. (The P "
    "series line and the Q parallel frame adjudicated eyes-on against the "
    "page render of record.)"
)

AF_A["2026-01-01A:9"] = (
    "**Answer: B.** The work done in stretching is the area under the "
    "loading curve, from the origin up to the maximum extension. On the "
    "graph of record that area splits into Q, the lens-shaped region "
    "between the loading and unloading curves, and R, the region under "
    "the unloading curve down to the extension axis — so the work done is "
    "Q + R. A is wrong because P is spurious — it lies above the loading "
    "curve, outside the area under it, and R is not included. C is wrong "
    "because R alone omits Q, the region between the two curves. D is "
    "wrong because Q alone omits R, the region under the unloading curve. "
    "(The P, Q and R regions adjudicated eyes-on against the page render "
    "of record.)"
)

AF_A["2026-01-01A:10"] = (
    "**Answer: B.** A Newton's-third-law pair acts on two different "
    "objects, is equal in magnitude and opposite in direction, and is of "
    "the same type. X — the person pushing the trolley — and Y — the "
    "trolley pushing back on the person — are exactly that pair: the same "
    "contact interaction seen from the two sides. A is wrong because W "
    "(the floor on the person) and Y (the trolley on the person) both act "
    "on the same object, the person. C is wrong because X and Z both act "
    "on the same object, the trolley. D is wrong because W and Z are not "
    "the same type of force — a normal contact force from the floor "
    "against a drag force."
)
