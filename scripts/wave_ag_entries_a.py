#!/usr/bin/env python3
"""T-OEQ-IAL-PHYSICS-1 Wave AG (RUN-033) authored entries, part A: the
2026-06 01A Answer-Book variant WPH11/01A questions 1-10 (10 MCQ entries).
S-L1 teaching content only; every numeric token evidence-backed
(problem/stem/MS/choices/siblings/formula sheet) or a verified
plain-arithmetic chain recomputed by code before authoring
(scripts/wave_ag_preverify.py + scripts/wave_ag_chain_check.py), in the
established Wave-G..AF authoring style, with the V4 scanner grammar applied
(plain chains only; trig, root, pi and power-of-ten forms never carry a
claimed result — the printed working is quoted instead).
Disclosed of record: the load-bearing figure claims (Q4 the velocity-time
walking graph of record: straight-line rise from the origin to 3 m s-1 at
2 s, steady to 7 s, straight-line fall to 0 at 10 s; Q5/Q6 the
force-extension graph: a straight line through the origin reaching 5 N at
4 m; Q9 the two identical springs hung side by side from the same support
to the same bar — the parallel arrangement) were adjudicated eyes-on
against page renders of record (110 dpi from the QP PDF of record; PDF
pages 3, 4 and 6), archived at download/ial-physics-lane/wave-ag/evidence/.
Disclosed: the served choice rows for Q5/Q6 (the stacked fractions 5N/4m
and 4m/5N), Q9 (k/2) and Q10 (the square-root forms) carry fragments or
empty text_md — the flattened-stem class — so the option shapes are
discussed via the preserved printed shapes (Q10's printed options of
record: A √2x, B 2x, C 4x, D x/√2, read eyes-on from the page render).
"""

AG_A = {}

AG_A["2026-06-01A:1"] = (
    "**Answer: B.** Momentum is defined as mass multiplied by velocity, and "
    "velocity is a vector, so momentum inherits a direction: p = mv is a "
    "vector quantity. A is wrong because mass is a pure amount of matter "
    "with no direction — a scalar. C is wrong because temperature has no "
    "direction in space — a scalar measured in kelvin or degrees Celsius. "
    "D is wrong because time does not point anywhere in space — a scalar. "
    "Only momentum of the four carries both a magnitude and a direction "
    "through the velocity it contains."
)

AG_A["2026-06-01A:2"] = (
    "**Answer: C.** Acceleration is measured in m s−2, and Newton's second "
    "law F = ma fixes how the units combine: the newton is kg m s−2, so "
    "dividing both sides by the mass gives a = F ÷ m with the unit "
    "N kg−1 — the unit the formula sheet itself prints for gravitational "
    "field strength g. A is wrong because kg m s−1 is the unit of momentum "
    "(and of impulse). B is wrong because kg m s−2 is the unit of force, "
    "not of acceleration. D is wrong because N m s−1 assembles to units of "
    "power: a newton-metre is a joule, and a joule per second is a watt."
)

AG_A["2026-06-01A:3"] = (
    "**Answer: B.** With air resistance ignored the ball falls from rest "
    "with uniform acceleration g, and the uniform-acceleration equation "
    "for a fall from rest links exactly three quantities: the distance "
    "fallen, the time taken and the acceleration itself. Measuring the "
    "distance the ball falls and the time taken therefore fixes the "
    "acceleration due to gravity — and nothing else is needed. A is wrong "
    "because the diameter of the ball and the viscosity of the air belong "
    "to the Stokes'-law drag model, which the question excludes, and "
    "neither helps time the fall. C is wrong because the viscosity of the "
    "air again plays no role, and a final velocity without a distance or "
    "a time cannot pin the acceleration down. D is wrong because the mass "
    "cancels out of free-fall motion — all masses fall alike — so a mass "
    "and a final velocity still leave the acceleration undetermined."
)

AG_A["2026-06-01A:4"] = (
    "**Answer: B.** On the velocity-time graph of record the person walks "
    "at a steady 3 m s−1 from 2 s to 7 s — the line is horizontal there, "
    "so the gradient, which is the acceleration, is zero. Newton's second "
    "law then gives F = ma = 80 × 0 = 0 N: at constant velocity the "
    "weight and the normal contact force are balanced and the resultant "
    "force is zero. A is wrong because 80 g is the person's weight, a "
    "single force that is already balanced and contributes nothing to the "
    "resultant. C is wrong because 0.5 × (10 + 5) × 3 is the trapezium "
    "area under the whole graph — as plain chains, 10 + 5 = 15 and "
    "0.5 × 15 × 3 = 22.5, the total distance of 22.5 m — not a force. D "
    "is wrong because 3 is just the magnitude of the walking velocity in "
    "m s−1, a quantity with the wrong units for a force."
)

AG_A["2026-06-01A:5"] = (
    "**Answer: B — the fraction 5 N ÷ 4 m.** Stiffness is defined as the "
    "force divided by the extension it produces. The graph of record is a "
    "straight line through the origin reaching 5 N at an extension of "
    "4 m, so as a plain chain the stiffness is 5 ÷ 4 = 1.25 N per m — "
    "exactly the printed fraction of option B. A is wrong because "
    "5 N × 4 m multiplies where the definition divides, giving N m — the "
    "unit of energy, not of stiffness. C is wrong because it inverts the "
    "ratio to 4 m ÷ 5 N, giving metres per newton. D is wrong because "
    "0.5 × 5 N × 4 m = 10 J is the triangular area under the "
    "force-extension graph — the energy stored — not the stiffness."
)

AG_A["2026-06-01A:6"] = (
    "**Answer: D.** The energy stored in a stretched spring is the area "
    "under its force-extension graph. The graph of record is a straight "
    "line from the origin to 5 N at 4 m, so the area is the triangle with "
    "base 4 m and height 5 N: the printed option D, 0.5 × 5 N × 4 m — as "
    "a plain chain, 0.5 × 5 × 4 = 10 J of stored energy. A is wrong "
    "because 5 N × 4 m = 20 J treats the area as a full rectangle, twice "
    "the stored energy, dropping the one-half that comes from the force "
    "growing linearly from zero. B is wrong because 5 N ÷ 4 m is the "
    "stiffness of the spring, not an energy. C is wrong because 4 m ÷ 5 N "
    "is the reciprocal stiffness with the wrong units altogether. Only "
    "the one-half-times-base-times-height form matches the area of the "
    "triangular graph."
)

AG_A["2026-06-01A:7"] = (
    "**Answer: C.** The weight of 8 N acts vertically downwards and the "
    "wind force of 15 N acts horizontally, so the two forces are "
    "perpendicular. The resultant therefore follows from Pythagoras' "
    "theorem on the 8-15 right-angled triangle: as plain chains, "
    "8 × 8 = 64 and 15 × 15 = 225, summing to 289, and the printed square "
    "root of record is 17 N. A is wrong because 7 N would be the "
    "resultant if the two forces acted along one line in opposite "
    "directions: 15 − 8 = 7. B is wrong because 13 N has no vector "
    "meaning here — perpendicular forces add in quadrature, not "
    "arithmetic. D is wrong because 23 N is the straight sum "
    "15 + 8 = 23, which applies only when the two forces point the same "
    "way."
)

AG_A["2026-06-01A:8"] = (
    "**Answer: D.** Stokes' law is derived for a small sphere moving "
    "slowly through a fluid in laminar flow — the fluid layers slide "
    "smoothly past the object and the drag grows linearly with speed. "
    "The printed condition of record is that the falling object should be "
    "in laminar flow. A is wrong because the law requires the object to "
    "be spherical — the option says the opposite. B is wrong because "
    "Stokes' law applies in any fluid, gas or liquid alike; falling "
    "through a liquid is not the requirement. C is wrong because the "
    "object should be moving slowly: at high speed the flow around the "
    "sphere turns turbulent and the linear drag law breaks down."
)

AG_A["2026-06-01A:9"] = (
    "**Answer: A.** The diagram of record shows the two identical springs "
    "hung side by side from the same support to the same bar — the "
    "parallel arrangement. Under a load both springs stretch by the same "
    "extension x and each carries the same restoring force kx, so the "
    "combined restoring force is kx + kx = 2kx for the shared extension: "
    "the stiffnesses add, giving 2k — the printed answer of record. B is "
    "wrong because k is the stiffness of a single spring; the pair is "
    "stiffer than one. C is wrong because k ÷ 2 belongs to the series "
    "arrangement, where the same force passes through both springs one "
    "after another so the extensions add and the combined stiffness "
    "halves. D is wrong because the spring constants would add together, "
    "not multiply — stiffness is not squared by doubling the springs."
)

AG_A["2026-06-01A:10"] = (
    "**Answer: C.** The same constant braking force gives the same "
    "deceleration a in both runs. From the motion equation v2 = 2ax "
    "(coming to rest from speed v over distance x), the braking distance "
    "is proportional to the square of the speed: doubling v quadruples "
    "v2, so the car now travels 4x — the printed answer of record. A "
    "prints √2x and B prints 2x: both scale the distance by less than the "
    "square of the speed ratio, as would fit a distance growing linearly "
    "with speed, which uniform braking does not give. D prints x ÷ √2, "
    "which would make the faster car stop in a shorter distance — "
    "backwards. Only the square-of-the-ratio form 4x matches the "
    "v-squared law of uniformly decelerated motion."
)
