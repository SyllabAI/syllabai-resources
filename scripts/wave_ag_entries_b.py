#!/usr/bin/env python3
"""T-OEQ-IAL-PHYSICS-1 Wave AG (RUN-033) authored entries, part B: the
2026-06 01A Answer-Book variant WPH11/01A questions 11-19 (23 structured
entries). S-L1 teaching content only; every numeric token evidence-backed
(problem/stem/MS/choices/siblings/formula sheet) or a verified
plain-arithmetic chain recomputed by code before authoring
(scripts/wave_ag_preverify.py + scripts/wave_ag_chain_check.py), with the
V4 scanner grammar applied (plain chains only; trig, root, pi and
power-of-ten forms never carry a claimed result — the printed working is
quoted instead: the printed T = 20.89 N with the 2 x sin(25 deg) route for
12; the printed u sin(35 deg) = 2.80 m s-1 and u = 4.88 m s-1 root/trig
routes for 18(a); the printed 4.88 x sin(35 deg) = 2.8 and
4.88 x cos(35 deg) = 4.00 m s-1 and the printed quadratic t = 0.86 s for
18(b)).
Disclosed of record: the eyes-on page-render adjudications (110 dpi from
the QP PDF of record; PDF pages 7, 10, 13 and 14, archived at
download/ial-physics-lane/wave-ag/evidence/) cover Q12 the painting
diagram (each wire at 25 deg to the horizontal, tensions along the wires
towards the peg), Q15 the stress-strain pair (common initial gradient;
toffee curves over further and its stress falls past the peak while the
biscuit's keeps rising; similar breaking stresses; biscuit breaks at the
lower strain) and the clamped-bar-plus-pulley rig, Q17 the cupboard
diagram (screw 75 cm above the base level; base 60 cm deep; uniform
cupboard weight at mid-depth 0.30 m) and Q18 the hosepipe diagram
(nozzle 1.2 m above the ground, maximum height 1.6 m above the ground,
launch at 35 deg). Disclosed: the three unmatched-class parts of this
slice — the 6-mark QWC *16(b) momentum discussion and the two iceberg
parts 19(a)/19(b) — are served with empty MS cells of record and are
authored from the points of record preserved in the staged mark-scheme
stream (the IC1-IC6 indicative-content table for *16(b); the upthrust =
weight / density-ratio / 89-percent chain for 19(a); the constant-weight
/ upthrust proportional to displaced volume / density-decrease chain for
19(b)). Q14(b)(iii) rides the answer-book grid: the served assets are the
crop-required graph/grid pair carried on the review queue of record.
"""

AG_B = {}

AG_B["2026-06-01A:11"] = (
    "**Answer: speed is a scalar but velocity is a vector.** Speed is "
    "specified by a magnitude alone, so the car's speed can hold one "
    "steady value along the whole journey. Velocity additionally specifies "
    "a direction, and the road has many bends, so the direction of travel "
    "is continually changing as the car steers through them. With the "
    "direction changing while the magnitude stays fixed, the velocity "
    "changes even though the speed is constant — velocity has magnitude "
    "and direction, but speed does not have direction."
)

AG_B["2026-06-01A:12"] = (
    "**Answer: T ≈ 21 N (printed as 20.89 N).** The painting hangs in "
    "equilibrium, so the vertical components of the two identical "
    "tensions together carry the weight. As a plain chain, "
    "W = mg = 1.8 × 9.81 = 17.658 N, quoted as 17.66 N. Each wire makes "
    "25° with the horizontal, so each contributes T × sin(25°) vertically "
    "(the trigonometry quoted), and the two wires give "
    "2 × T × sin(25°) = 17.66 N. The printed working of record is "
    "T = 17.66 ÷ (2 × sin(25°)) = 20.89 N, which rounds to 21 N to two "
    "significant figures."
)

AG_B["2026-06-01A:13-a-i"] = (
    "**Answer: work done ≈ 4.1 × 107 J (printed as 4.12 × 107 J).** Each "
    "carriage lifts its maximum passenger load of 300 kg plus its own "
    "120 kg: as plain chains, 300 + 120 = 420 kg per carriage and "
    "50 × 420 = 21000 kg lifted in total. The work done against gravity "
    "is ∆W = mg∆h: as plain chains, 21000 × 9.81 = 206010 N and "
    "206010 × 200 = 41202000 J — the printed 4.12 × 107 J, which rounds "
    "to 4.1 × 107 J and matches the show-that target of about "
    "4 × 107 J."
)

AG_B["2026-06-01A:13-a-ii"] = (
    "**Answer: about 2.4 × 107 J (printed as 2.36 × 107 J).** The "
    "engine's total input over the 8 minutes is E = Pt: as plain chains, "
    "8 × 60 = 480 s and 135000 × 480 = 64800000 J — the printed "
    "6.48 × 107 J. Energy conservation splits the input between the "
    "useful lifting work and the work done against resistive forces. The "
    "useful lifting work of (a)(i) is the printed 4.12 × 107 J, so the "
    "resistive part is the difference — as a mantissa chain, "
    "6.48 − 4.12 = 2.36 — i.e. 2.36 × 107 J, quoted as 2.4 × 107 J. The "
    "descending carriages deliver no useful lift and are excluded from "
    "the ledger, as the question directs."
)

AG_B["2026-06-01A:13-a-iii"] = (
    "**Answer: 0.64 (64%).** Efficiency is the useful energy output "
    "divided by the total energy input. The useful output is the printed "
    "4.12 × 107 J from (a)(i) and the input is the printed 6.48 × 107 J "
    "from (a)(ii): as a plain mantissa chain, 4.12 ÷ 6.48 = 0.636 to "
    "three decimal places — the printed value of record — which rounds "
    "to 0.64, an efficiency of 64 percent. Consistently, the wasted share "
    "of the input is the resistive work found in (a)(ii) — the printed "
    "2.36 × 107 J."
)

AG_B["2026-06-01A:13-b"] = (
    "**Answer: lubrication cuts friction, so less of the engine's input "
    "is wasted.** Friction in the moving parts dissipates mechanical "
    "energy as thermal energy — work that does no lifting. Lubricating "
    "all the moving parts reduces the frictional forces, so the work "
    "done against friction decreases. With less input energy diverted "
    "into heating the machinery, a larger share of the 135 kW input "
    "reaches the useful work of raising the carriages, so the efficiency "
    "— useful output divided by total input — rises."
)

AG_B["2026-06-01A:14-a"] = (
    "**Answer: because energy is dissipated in each bounce.** Each "
    "collision with the ground is inelastic: during the deformation and "
    "recovery of the ball and the ground, part of the ball's kinetic "
    "energy is transferred to thermal energy (and to sound), so the "
    "kinetic energy decreases during the collision. After each bounce "
    "the ball therefore leaves the ground with less kinetic energy than "
    "it arrived with. On the way up that reduced kinetic energy is "
    "transferred to gravitational potential energy, and since the maximum "
    "height is set by the energy stored — the reduced kinetic energy "
    "transferred to gravitational potential energy — each bounce peaks "
    "lower than the one before, until the ball comes to rest."
)

AG_B["2026-06-01A:14-b-i"] = (
    "**Answer: about 6.3 m s−1 (printed as 6.26 m s−1).** The ball falls "
    "2.0 m from rest with acceleration g. Using v2 = u2 + 2as with "
    "u = 0: as a plain chain, 2 × 9.81 × 2.0 = 39.2, so v2 = 39.2 m2 s−2 "
    "and the printed square root of record is v = 6.26 m s−1 — quoted as "
    "about 6.3 m s−1 to two significant figures, the show-that target of "
    "about 6 m s−1. The energy route of record reaches the same value "
    "from mgh converted into ½mv2."
)

AG_B["2026-06-01A:14-b-ii"] = (
    "**Answer: about 0.6 s (printed as 0.64 s).** With the impact speed "
    "from (b)(i) and the downward acceleration g, the printed working of "
    "record is v = u + at rearranged as t = 6.26 ÷ 9.81 = 0.639 s — the "
    "printed value of record — which rounds to 0.64 s, the show-that "
    "target of about 0.6 s. The fall is uniform because air resistance "
    "is negligible, so the time is set by the speed gained per second "
    "alone."
)

AG_B["2026-06-01A:14-b-iii"] = (
    "**Answer: a saw-tooth of shrinking peak speeds on velocity-time "
    "axes.** The axes carry time t horizontally and velocity vertically, "
    "and the graph starts as a straight line from the origin — the "
    "uniform g-accelerated fall. Each of the three bounces prints as a "
    "vertical line: the velocity reverses direction instantaneously to a "
    "smaller magnitude, because the inelastic collision dissipates "
    "energy at every bounce. Between bounces the gradient is the same "
    "throughout — the same g acting all the way down — so the falling "
    "segments are parallel straight lines, each rebound reaching a "
    "smaller speed, until the ball finally rests at zero velocity."
)

AG_B["2026-06-01A:15-a"] = (
    "**Answer: same initial stiffness, then the toffee gives way "
    "progressively while the biscuit breaks.** Both curves climb from "
    "the origin with the same initial gradient — at low strain the "
    "stress is similar for both bars, so the Young modulus is similar. "
    "As the strain increases the gradient of both graphs decreases, but "
    "the gradient of the toffee graph decreases more than that of the "
    "biscuit graph — for a given stress the toffee bar strains further. "
    "Both bars fail at about the same breaking stress (the same ultimate "
    "tensile stress), but the biscuit breaks at a lower strain than the "
    "toffee bar. Past its peak the toffee's stress decreases with strain "
    "— its gradient becomes negative — while the biscuit's stress only "
    "increases with strain until it snaps; the area under the toffee "
    "graph at breaking is greater, so the toffee absorbs more energy "
    "before failure."
)

AG_B["2026-06-01A:15-b"] = (
    "**Answer: the material returns to its original shape when the load "
    "is removed.** Elastic deformation is the behaviour in which the "
    "material returns to its original shape, size or length when the "
    "stress — the force or tension deforming it — is removed. While "
    "elastically deformed the strain is reversible: the atoms are "
    "displaced from their equilibrium positions but not permanently "
    "rearranged, so no permanent set remains once the stress is taken "
    "off. It is the opposite of plastic deformation, where the material "
    "keeps part of the stretch after unloading."
)

AG_B["2026-06-01A:15-c-i"] = (
    "**Answer: measure the bar's length before and after each load with "
    "a metre rule and subtract.** Clamp the toffee bar and record its "
    "initial length with a metre rule placed alongside it (a vernier or "
    "digital calliper would also serve). Add a mass to the hanger so the "
    "string over the pulley tensions the bar, let it settle, and measure "
    "the extended length with the same rule; repeat for a range of "
    "masses, taking one reading before and one after each added load. "
    "The extension for each mass is then the extended length minus the "
    "original length — calculating the difference between the two "
    "readings, not reading an extension scale directly."
)

AG_B["2026-06-01A:15-c-ii"] = (
    "**Answer: about 4.9 × 104 Pa (printed as 48800 Pa).** Read a "
    "corresponding force-extension pair from the linear graph — the "
    "printed reading of record is 4.0 N at an extension of 0.10 m. "
    "Stress = F ÷ A: as a mantissa chain, 4.0 ÷ 1.27 = 3.15, carried "
    "through the 10−4 m2 area to the printed 31500 Pa. Strain = "
    "extension ÷ original length: as a plain chain, 0.10 ÷ 0.155 = 0.645 "
    "(the 15.5 cm length expressed as 0.155 m). Young modulus E = stress "
    "÷ strain: as a plain chain, 31500 ÷ 0.645 = 48800 to the printed "
    "figures — the printed Young modulus of record, 48800 Pa, quoted as "
    "4.9 × 104 Pa, inside the accepted reading range of about "
    "4.7 × 104 Pa to 5.1 × 104 Pa."
)

AG_B["2026-06-01A:16-a"] = (
    "**Answer: 3.0 m s−1.** Momentum is conserved: the total momentum "
    "before the collision equals the total after. Before, only the white "
    "ball moves, and p = mv gives 2m × 2.1 = 4.2m (as a plain chain). "
    "After, the white ball carries 2m × 0.6 = 1.2m (as a plain chain) and "
    "the green ball carries mv in the same direction. Setting "
    "4.2m = 1.2m + mv and cancelling the mass terms: 4.2 − 1.2 = 3.0, so "
    "v = 3.0 m s−1 — the printed value of record."
)

AG_B["2026-06-01A:16-b"] = (
    "**Answer: momentum is conserved because the balls exchange equal "
    "and opposite forces.** Initially the white ball has all the "
    "momentum, mass 2m moving at 2.1 m s−1 while the green ball rests. "
    "During contact the white ball applies a force to the green ball and "
    "the green ball applies a force to the white ball. By Newton's third "
    "law these forces are equal in magnitude and opposite in direction, "
    "and they act for the same contact time. So there is a resultant "
    "force on each ball for that same time: by Newton's second law the "
    "white ball decelerates and the green ball accelerates. Equal forces "
    "for equal times mean equal and opposite changes of momentum, so the "
    "momentum of the white ball decreases by exactly the amount the "
    "momentum of the green ball increases — the total momentum of the "
    "two-ball system is unchanged by the collision, as (a) confirmed "
    "numerically: 4.2m before and 1.2m + 3.0m = 4.2m after."
)

AG_B["2026-06-01A:17-a-i"] = (
    "**Answer: resultant force zero and resultant moment zero.** For the "
    "cupboard to be in equilibrium two independent conditions must both "
    "hold. First, the resultant force on it is zero — the screw's pull, "
    "the wall's push and the weights must cancel as vectors, so the "
    "cupboard has no linear acceleration. Second, the resultant moment "
    "about any point is zero — the clockwise turning effects balance the "
    "anticlockwise ones, so the cupboard has no rotational acceleration. "
    "Together the two conditions keep the cupboard fixed and upright."
)

AG_B["2026-06-01A:17-a-ii"] = (
    "**Answer: the point through which the weight appears to act.** The "
    "centre of gravity of an object is the single point at which the "
    "whole weight of the object — here the cupboard — may be taken to "
    "act. However the object is oriented, the distributed pull of "
    "gravity on all its parts is equivalent to one force, its weight, "
    "applied at that point. For the uniform cupboard of part (b) the "
    "centre of gravity sits at mid-depth of the 60 cm base — half of the "
    "0.60 m depth, the 0.30 m from the wall that part (b)'s moment "
    "balance takes for the cupboard's weight."
)

AG_B["2026-06-01A:17-b"] = (
    "**Answer: the suggestion is not correct — the screw force reaches "
    "about 425 N, more than twice its 200 N limit.** As a plain chain, "
    "the box weight is W = mg = 50 × 9.81 = 490.5 N, quoted as 491 N, "
    "and the worst case is the box at the outer edge of the base, 0.60 m "
    "from the wall. Taking moments about the front edge of the base, the "
    "screw force 0.75 m above the base must balance the clockwise "
    "moments: as plain chains, 80 × 0.30 = 24 for the uniform cupboard's "
    "weight and 491 × 0.60 = 294.6 for the box, and 24 + 294.6 = 318.6 — "
    "the printed moment total of record, 319 N m. The screw force is "
    "318.6 ÷ 0.75 = 424.8 N, the printed 425 N — greater than 200 N, so "
    "the screw would fail and the suggestion is incorrect."
)

AG_B["2026-06-01A:18-a"] = (
    "**Answer: about 4.9 m s−1 (printed as 4.88 m s−1).** At the highest "
    "point the water's vertical velocity is momentarily zero, and it has "
    "risen 1.6 − 1.2 = 0.4 m above the nozzle (as a plain chain). With "
    "the vertical launch component u sin(35°), the motion equation "
    "v2 = u2 + 2as gives, as a plain chain, 2 × 9.81 × 0.4 = 7.848, and "
    "the printed square root of record is u sin(35°) = 2.80 m s−1. The "
    "printed trigonometry of record is u = 2.80 ÷ sin(35°) = 4.88 m s−1 "
    "— about 5 m s−1, the show-that target."
)

AG_B["2026-06-01A:18-b"] = (
    "**Answer: about 3.4 m (printed as 3.44 m).** Horizontally the water "
    "moves at constant velocity; vertically it accelerates down at g. "
    "The printed working of record: the vertical component is "
    "4.88 × sin(35°) = 2.8 m s−1 (quoted), and solving the motion "
    "equation for the fall to the ground 1.2 m below — "
    "−1.2 = 2.8 × t − ½ × 9.81 × t2, quoted — gives the printed time "
    "t = 0.86 s. The horizontal component is the printed "
    "4.88 × cos(35°) = 4.00 m s−1 (quoted), and with no horizontal "
    "acceleration the range is s = ut: as a plain chain, "
    "4.00 × 0.86 = 3.44 m, quoted as d = 3.4 m."
)

AG_B["2026-06-01A:19-a"] = (
    "**Answer: the claim is not correct — about nine-tenths of the "
    "iceberg lies below the surface, far more than 70 percent.** The "
    "iceberg floats in equilibrium, so the resultant force on it is zero "
    "and the upthrust equals its weight: the weight of displaced "
    "seawater equals the weight of the iceberg. Writing each weight as "
    "ρ V g: ρ_seawater × V_displaced × g = ρ_ice × V_ice × g, the g "
    "cancels, and as a plain chain the displaced fraction is the density "
    "ratio 917 ÷ 1025 = 0.89 to two decimal places — the displaced "
    "fraction of record. Because the iceberg is uniform, the fraction of "
    "its mass below the surface equals the fraction of its volume below "
    "the surface: about nine-tenths, not the claimed 70 percent — the "
    "book's claim is not true."
)

AG_B["2026-06-01A:19-b"] = (
    "**Answer: the submerged volume increases.** The iceberg does not "
    "melt, so its weight is constant; it keeps floating, so the upthrust "
    "must remain equal to that constant weight — the weight of seawater "
    "displaced stays constant. Upthrust is proportional to the volume of "
    "seawater displaced, through ρ V g. As the seawater warms its "
    "density decreases, so to keep the same upthrust from a less dense "
    "fluid the volume of seawater displaced must increase — and with it "
    "the volume of the iceberg under the surface of the seawater."
)
