#!/usr/bin/env python3
"""T-OEQ-IAL-PHYSICS-1 Wave T (RUN-020) authored entries, part A: 2023-06
WPH11-01 questions 1-12 (14 entries: 10 MCQ + 4 structured). S-L1 teaching
content only; every numeric token evidence-backed (problem/stem/MS/choices/
siblings) or a verified arithmetic chain recomputed by code before
authoring, in the established Wave-G..S authoring style, with the V4
scanner grammar applied (plain two-operand chains only; trig and
power-of-ten forms never carry a claimed result; fraction shapes spelled
where the served stem flattens them; no bare approx-equals claims).
Disclosed of record: the printed fraction option rows of Q7 and Q10 and
the quotient option row of Q4 are discussed via the printed shapes
adjudicated eyes-on against page renders of record (QP pages 3, 4, 6 at
110 dpi from the QP PDF of record); the Q12 displacement-time graph is
adjudicated eyes-on (QP page 8: the curve starts at the 12 m platform
height with a horizontal tangent, crosses the water surface at about
t = 1.5 s and flattens near -4 m at about t = 2.1 s)."""

T_A = {}

T_A["2023-06-01:1"] = (
    "**Answer: D, weight.** Weight is the gravitational force acting on "
    "a body, and force carries both a magnitude and a direction of "
    "action, so weight is a vector. A is wrong because efficiency is a "
    "ratio of two energies — useful energy divided by total energy "
    "input — and a quotient of two scalars is itself a scalar with no "
    "direction. B is wrong because kinetic energy is energy stored by "
    "virtue of motion, a half m v-squared, and energy has magnitude but "
    "no direction of its own. C is wrong because power is the rate of "
    "energy transfer, energy divided by time, and neither energy nor "
    "time carries a direction, so power is a scalar too.")

T_A["2023-06-01:2"] = (
    "**Answer: B, 225 × 450 × cos 40°.** Work done is the component of "
    "the force along the direction of motion multiplied by the distance "
    "moved in that direction. The wind force of 225 N sits at 40° to "
    "the windsurfer's direction of travel, so only its component along "
    "the travel direction — 225 × cos 40° — does work over the 450 m, "
    "giving the printed product of option B. A is wrong because it uses "
    "the full 225 N as if the force acted along the direction of "
    "motion, when in fact the force is not acting in the direction of "
    "motion. C is wrong because multiplying by sin 40° picks out the "
    "component perpendicular to the travel direction, and a force "
    "component at right angles to the motion does no work — sin 40° "
    "does not give the parallel component of the force. D is wrong "
    "because tan 40° does not give the parallel component of the force "
    "either; the tangent relates the two perpendicular components, not "
    "either one to the resultant.")

T_A["2023-06-01:3"] = (
    "**Answer: C, length 2x with diameter D.** For a wire of the same "
    "material under the same applied force the extension follows from "
    "the Young-modulus definition: doubling the length doubles the "
    "extension, and doubling the diameter quadruples the "
    "cross-sectional area, which divides the extension by four. "
    "Starting from the printed reference row, option C keeps the "
    "original diameter D — so no area penalty — and doubles the length "
    "to 2x, doubling the extension: the greatest of the four rows. A "
    "is wrong because it is the reference row itself: the shorter wire "
    "of length x gives less extension than C's 2x at the same diameter. "
    "B is wrong because the shorter and thicker wire combines the "
    "halving of length with a doubled diameter, and the thicker wire "
    "gives less extension — its area quadruples, so the extension falls "
    "to a quarter of the reference even before the shorter length is "
    "counted. D is wrong because although it doubles the length, the "
    "doubled diameter 2D thickens the wire, and the thicker wire gives "
    "less extension: the fourfold area growth outweighs the doubled "
    "length, leaving a net half of the reference extension.")

T_A["2023-06-01:4"] = (
    "**Answer: B, 0.5 × 0.30 × 2.5.** The work done stretching the "
    "spring is the area under its force-extension graph. The printed "
    "graph is a straight line through the origin, so the area out to an "
    "extension of 0.30 m is a triangle: the line reads a force of "
    "2.5 N at 0.30 m, so the area is a half of the base 0.30 times the "
    "height 2.5, which is the printed product of option B — 0.5 × "
    "0.30 × 2.5 = 0.375 joules. A is wrong because 0.30 × 2.5 is the "
    "area of the whole rectangle under the line out to 0.30 m, and the "
    "area under this graph is not a rectangle — the triangle is half "
    "of it. C is wrong because 2.5 ÷ 0.30 is the gradient shape of the "
    "printed option row — the stiffness of the spring — and the work "
    "done is not the gradient of the graph. D is wrong because 0.30 ÷ "
    "2.5 is the inverse quotient shape, and the work done is not the "
    "inverse of the gradient either.")

T_A["2023-06-01:5"] = (
    "**Answer: A, the forces act on the same object — this is the "
    "statement that is not true.** A Newton's third law pair by "
    "definition consists of two forces acting on two different bodies: "
    "if body A pushes body B, then body B pushes body A back with an "
    "equal and opposite force, and the two pushes can never act on the "
    "same object. B is wrong as an answer because it is true: N3 pairs "
    "must have the same magnitude. C is wrong as an answer because it "
    "is true: N3 pairs must act at the same time — the two forces "
    "appear and disappear together. D is wrong as an answer because it "
    "is true: N3 pairs must be of the same type of force, gravity with "
    "gravity or contact with contact, never a gravitational force "
    "paired with a frictional one.")

T_A["2023-06-01:6"] = (
    "**Answer: B, 2s on the y-axis against t-squared on the x-axis.** "
    "For a ball bearing falling from rest, s = a half g t-squared, so "
    "s is proportional to t-squared with the constant of proportion "
    "a half g. Plotting 2s against t-squared therefore gives a straight "
    "line through the origin whose gradient is exactly g. A is wrong "
    "because plotting s against 2t-squared gives a gradient of a half "
    "g divided by 2 — the gradient gives a quarter of the "
    "acceleration. C is wrong because s against 2t is not the shape "
    "that linearises a free-fall-from-rest measurement at all: the "
    "gradient gives the wrong units for an acceleration, since "
    "distance divided by time is a velocity. D is wrong because 2s "
    "against t has the same defect — the gradient gives the wrong "
    "units, a velocity-like quantity rather than an acceleration.")

T_A["2023-06-01:7"] = (
    "**Answer: D, the printed fraction (5² − 3²) over (2 × 15).** The "
    "constant-acceleration equation linking speeds and distance without "
    "time is v-squared = u-squared + 2 a s. Rearranging for the "
    "acceleration puts the difference of the squared speeds on top and "
    "twice the distance underneath, so the acceleration is (5² − 3²) ÷ "
    "(2 × 15) — exactly the printed shape of option D, with both "
    "velocities squared and the 15 m doubled on the bottom. The served "
    "stem flattens these printed fraction shapes: A prints (5 − 3) over "
    "15, B prints (5 − 3) over (2 × 15), C prints (5² − 3²) over 15, "
    "and D prints (5² − 3²) over (2 × 15). A is wrong because dividing "
    "the velocity difference by 15 treats the 15 m distance as if it "
    "were the time taken, and 15 is not the time taken. B is wrong "
    "because it keeps the bare velocity difference and stacks it over "
    "2 × 15, but 2 × 15 is not the time taken either — the squares are "
    "what the suvat relation demands. C is wrong because it carries "
    "the squared speeds correctly but divides by the bare 15: the "
    "displacement has not been doubled, so the factor of 2 from the "
    "suvat relation is missing.")

T_A["2023-06-01:8"] = (
    "**Answer: C, 2 × 9.81 × 20 × sin 23°.** The slope is frictionless, "
    "so the kinetic energy gained equals the gravitational potential "
    "energy lost. The vertical drop while travelling 20 m along a "
    "slope at 23° to the horizontal is 20 × sin 23°, so a half m "
    "v-squared = m g × 20 sin 23°, and the mass cancels to leave "
    "v-squared = 2 × 9.81 × 20 × sin 23° — the printed expression of "
    "option C. A is wrong because it multiplies by cos 23°: the "
    "cosine gives the horizontal projection of the slope, not the "
    "vertical drop that the energy exchange needs. B is wrong twice — "
    "it uses the wrong trigonometric function, cos 23° instead of "
    "sin 23°, and it prefixes the factor 0.5, which belongs to the "
    "kinetic-energy side of the energy balance and has no place in the "
    "v-squared expression. D is wrong because the factor 0.5 is again "
    "misplaced into the expression for v-squared; the half belongs to "
    "the left-hand kinetic-energy term that has already been absorbed "
    "into the doubling.")

T_A["2023-06-01:9"] = (
    "**Answer: B, the viscous drag stays constant while the viscosity "
    "decreases.** At terminal velocity the ball bearing moves at "
    "constant speed, so the forces on it balance and the viscous drag "
    "equals the weight exactly. The weight of the ball bearing does "
    "not change when the liquid warms, so the drag needed for "
    "equilibrium stays constant even though the ball now falls faster. "
    "The viscosity of a liquid decreases as its temperature increases, "
    "which is why the same weight can now be balanced at a greater "
    "terminal speed with the lower-viscosity liquid. A is wrong "
    "because it claims the viscosity increases, and viscosity "
    "decreases as the liquid warms. C is wrong because it claims the "
    "drag decreases, and the drag must stay equal to the unchanged "
    "weight — it also claims the viscosity increases, which is "
    "backwards. D is wrong because it gets the viscosity column right "
    "but still claims the drag decreases; the weight of the ball "
    "bearing is constant, so the drag at the new terminal velocity is "
    "constant too.")

T_A["2023-06-01:10"] = (
    "**Answer: D, the printed fraction (2 × 45) over 15.** The two "
    "identical springs in series each carry the full applied force of "
    "45.0 N, and the 15 mm total extension is shared equally between "
    "them, so each spring extends half of the 15 mm while carrying the "
    "whole 45.0 N. The stiffness of one spring is therefore the force "
    "divided by that half-extension — twice the force divided by the "
    "total extension — which is exactly the printed shape of option D, "
    "(2 × 45)/15, in newtons per millimetre. The served stem flattens "
    "the printed fraction shapes: A prints 15 over (2 × 45), B prints "
    "45 over (2 × 15), C prints (2 × 15) over 45, and D prints (2 × 45) "
    "over 15. A is wrong because it turns the shape upside down — "
    "extension over force — and would give a result in mm N⁻¹, the "
    "inverse of a stiffness. B is wrong because 45 over (2 × 15) is "
    "the stiffness of the spring PAIR as a whole, not of each spring; "
    "two such springs in series would give an extension of 60 mm for a "
    "tension of 45 N, not 15 mm. C is wrong because (2 × 15) over 45 "
    "is again the inverted shape, which would give a result in mm N⁻¹ "
    "rather than N mm⁻¹.")

T_A["2023-06-01:11"] = (
    "**Answer: vM ÷ vE = 0.62.** Each rock falls from rest, so for "
    "both the suvat relation is v-squared = u-squared + 2 a s with "
    "u = 0. For the Earth rock the acceleration is g and the squared "
    "speed is 2 g s; for the Mars rock the acceleration is 0.38 g — "
    "the given Martian value — and the squared speed is 2 × 0.38 g s. "
    "The factor 2 g s is common to both squared speeds, so the ratio "
    "of the squared speeds is just 0.38, and the ratio of the speeds "
    "themselves is the square root of that: √0.38 = 0.62. The Mars "
    "rock hits the surface at about six-tenths of the Earth rock's "
    "landing speed, because the weaker Martian gravity builds up less "
    "speed over the same small fall distance s.")

T_A["2023-06-01:12-a-i"] = (
    "**Answer: the gradient of the displacement-time graph at t = 0 is "
    "zero.** The velocity at any instant is the gradient of the "
    "displacement-time graph. On the printed graph the curve leaves "
    "its starting height of 12 m running flat: the tangent at the "
    "start is horizontal, so the initial gradient — and therefore the "
    "man's initial vertical velocity — is zero. He steps off the "
    "platform without projecting himself up or down, which is exactly "
    "what the horizontal tangent at t = 0 records.")

T_A["2023-06-01:12-a-ii"] = (
    "**Answer: (−)14 m s⁻¹, to the reading tolerance of ± 1 m s⁻¹.** "
    "The vertical velocity as he enters the water is the gradient of "
    "the displacement-time curve at the instant the curve crosses the "
    "water surface — displacement zero — which happens at about "
    "t = 1.5 s. Drawing the tangent to the curve at that crossing "
    "point and taking its gradient gives the downward speed of about "
    "14 m s⁻¹, quoted with the minus sign because the downward "
    "direction is the negative direction on the displacement axis; "
    "the graphical reading of record carries a tolerance of ± 1 m s⁻¹. "
    "The alternative route of record is a suvat calculation built from "
    "quantities read from the graph — the starting height, the fall "
    "time and a = ±g — which reaches the same downward speed for the "
    "entry into the water.")

T_A["2023-06-01:12-b"] = (
    "**Answer: a straight line from the origin falling to (1.5 s, "
    "−14 m s⁻¹), then a second straight line rising back to zero "
    "velocity at (2.1 s, 0.0).** Before the water the man is in free "
    "fall with constant vertical acceleration g, so his velocity-time "
    "graph is a straight line of constant negative gradient starting "
    "at (0, 0) — his initial vertical velocity is zero, from (a)(i) — "
    "and steepening down to the entry speed of −14 m s⁻¹, the "
    "magnitude carried from (a)(ii), at t = 1.5 s. After entering the "
    "water the deceleration is constant, so the graph continues as a "
    "second straight line, this one of constant positive gradient, "
    "from the end of the first line at (1.5, −14) back up to (2.1, "
    "0.0), the moment his downward velocity has been killed off at his "
    "greatest depth. Both segments are straight because each phase has "
    "a constant acceleration, the first segment is steeper than the "
    "second because the deceleration in the water is smaller than g, "
    "and the graph of record ends at 2.1 s.")
