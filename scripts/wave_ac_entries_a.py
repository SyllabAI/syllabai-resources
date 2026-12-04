#!/usr/bin/env python3
"""T-OEQ-IAL-PHYSICS-1 Wave AC (RUN-029) authored entries, part A: 2026-06
WPH11-01 questions 1-10 (10 MCQ entries). S-L1 teaching content only; every
numeric token evidence-backed (problem/stem/MS/choices/siblings) or a
verified plain-arithmetic chain recomputed by code before authoring
(scripts/wave_ac_chain_check.py), in the established Wave-G..AB authoring
style, with the V4 scanner grammar applied (plain chains only; trig, root,
pi and power-of-ten forms never carry a claimed result — the printed
working is quoted instead).
Disclosed of record: the fraction option shapes of Q6 (the four
acceleration-time area expressions), the radical option shapes of Q8 (the
four resultant-force expressions) and of Q9 (the four diameter expressions)
are adjudicated eyes-on against page renders of record (QP pages 5, 7 and 8
at 110 dpi from the QP PDF of record), because the served choice texts of
record for Q6 B/C/D are empty and for Q8/Q9 carry fragments only — the
flattened-stem disclosure class."""

AC_A = {}

AC_A["2026-06-01:1"] = (
    "**Answer: C, N m⁻².** The Young modulus of a material is defined as "
    "stress divided by strain. Stress itself is force divided by "
    "cross-sectional area, so stress carries the unit newtons per square "
    "metre — N m⁻², which is the pascal. Strain is a ratio of two lengths "
    "(the extension divided by the original length), so it carries no unit "
    "at all, and dividing stress by a unitless number leaves the unit "
    "unchanged: the Young modulus has the same unit as stress, N m⁻². A is "
    "wrong because kg m⁻³ is the unit of density — mass divided by volume — "
    "not of a modulus. B is wrong because N m⁻¹ is the unit of a spring "
    "stiffness constant (force divided by extension), not of the Young "
    "modulus. D is wrong because Pa s is the unit of viscosity — the "
    "pascal-second that appears in Stokes' law — not of the Young modulus.")

AC_A["2026-06-01:2"] = (
    "**Answer: C, momentum changing and kinetic energy constant.** Momentum "
    "is a vector quantity: it carries the direction of motion as well as the "
    "speed. A car moving in a circular path at constant speed is "
    "continually changing direction, so the direction of its momentum "
    "changes continuously even though its speed never changes — the "
    "momentum of the car is changing. Kinetic energy is a scalar quantity: "
    "it depends only on the mass and the square of the speed, and neither "
    "the mass nor the speed of the car changes on the circular path, so the "
    "kinetic energy stays constant. A is wrong because the momentum does "
    "not stay constant — the car changes direction, so the momentum "
    "changes. B is wrong for the same reason on its momentum column: the "
    "momentum is changing, not constant (its kinetic energy column, "
    "changing, is wrong too, since the kinetic energy is constant). D is "
    "wrong because the kinetic energy does not change — the speed is "
    "constant, so one-half times the mass times the speed squared is the "
    "same value all round the circle.")

AC_A["2026-06-01:3"] = (
    "**Answer: B, the wire will not return to its original length because "
    "it has gone beyond its elastic limit.** The force-extension graph of "
    "record is a curve that bends over beyond its initial straighter "
    "section — the wire has been stretched past the region in which it "
    "would load and unload along the same line. Once the force applied "
    "takes the wire beyond its elastic limit, some of the deformation is "
    "plastic: the wire keeps a permanent extension, so when the force F is "
    "removed it will not return to its original length. A is wrong because "
    "a wire that has deformed elastically would return to its original "
    "length when the force is removed — elastic deformation is exactly the "
    "kind that recovers, so it cannot explain a permanent stretch. C is "
    "wrong because plastic deformation does not recover: a wire that has "
    "deformed plastically will not return to its original length, so the "
    "option pairs the wrong outcome with that reason. D is wrong for the "
    "same outcome reason — going beyond the yield point also leaves the "
    "wire stretched permanently, so the wire will not simply return to its "
    "original length as that option claims.")

AC_A["2026-06-01:4"] = (
    "**Answer: D, the mass of the object and the time taken to reach the "
    "ground.** The object is dropped from rest, so its initial velocity u "
    "is zero, and the equations of motion connect the acceleration with "
    "the other quantities. A is sufficient: with distance fallen s and "
    "final velocity v, the relationship v squared = u squared + 2as with "
    "the initial velocity u zero rearranges to a = v squared over 2s, so "
    "the acceleration follows. B is sufficient: with distance fallen s "
    "and time t, the relationship s = ut plus one-half at squared with "
    "the initial velocity u zero rearranges to a = 2s over t squared. C "
    "is sufficient: with final velocity v and time t, the relationship "
    "v = u + at with the initial velocity u zero rearranges to a = v "
    "over t. D is not sufficient: the mass of the object appears in none "
    "of the equations of motion — the acceleration of a freely falling "
    "object is independent of its mass — and time taken on its own fixes "
    "no distance or velocity, so no equation can be solved for a. That is "
    "the measurement pair that would not be sufficient.")

AC_A["2026-06-01:5"] = (
    "**Answer: D, the person is accelerating downwards.** Newton's third "
    "law pairs are always equal in magnitude and opposite in direction, "
    "and they act on different objects — those are the properties every "
    "such pair has. The printed options A, B and C each state exactly one "
    "of those properties: option A states the equality of magnitudes, "
    "option B states the opposite directions and option C states that the "
    "forces act on different objects. Because each of those is a feature a "
    "Newton's third law pair does have, none of them can be the reason the "
    "rope tension and the weight fail to be one. Option D is the reason "
    "that works: the person is accelerating downwards, so the resultant "
    "force on the person is not zero and the tension and the weight have "
    "different magnitudes — and two forces of different magnitudes cannot "
    "be a Newton's third law pair, because the forces of such a pair are "
    "always equal in magnitude.")

AC_A["2026-06-01:6"] = (
    "**Answer: C, the printed option shape (t1 × amax over 2) plus (t2 − "
    "t1) × amax.** The velocity of the rocket at time t2 is the area under "
    "the acceleration-time graph between the start and t2. The graph of record "
    "shows the acceleration rising as a straight line through the origin "
    "from zero to amax at t1, and then holding steady at amax from t1 to "
    "t2 (the dashed guide lines mark the changeover at t1 and the plateau "
    "through to t2). That area splits into two pieces: a triangle over the "
    "opening interval up to t1, whose area is one-half times t1 times amax — the printed "
    "fraction shape t1 × amax over 2 — and a rectangle from t1 to t2, "
    "whose area is (t2 − t1) × amax. Adding them gives the velocity at "
    "t2, which is exactly the printed option C. A is wrong because (t1 + "
    "t2) × amax treats the whole area as one rectangle spanning the full "
    "time span at amax, which gives an area greater than the area actually "
    "under the graph. B is wrong because its second piece uses (t2 × amax) "
    "for the rectangle part: the rectangle of record runs from t1 to t2, "
    "so its area should be (t2 − t1) × amax, not t2 × amax. D is wrong "
    "because it swaps the two shapes: it multiplies t1 by amax for the "
    "triangle-sized piece and takes one-half of (t2 − t1) × amax for the "
    "rectangle-sized piece, whereas the triangle should carry the one-half "
    "of (t1 × amax) and the rectangle the full (t2 − t1) × amax.")

AC_A["2026-06-01:7"] = (
    "**Answer: D, the printed fraction shape (260 × 1.8) over cos(35°).** "
    "Work done is the force multiplied by the distance moved in the "
    "direction of the force. The resultant force of 260 N acts along the "
    "slide, and the slide makes an angle of 35 degrees with the "
    "horizontal, so the direction of the force and the horizontal make a "
    "right-angled triangle. The printed distance 1.8 m is the horizontal "
    "distance — the adjacent side of that triangle — so the distance "
    "moved along the slide, in the direction of the force, is the "
    "hypotenuse: the horizontal distance divided by cos(35 degrees). The "
    "work done by the resultant force is therefore 260 multiplied by 1.8 "
    "over cos(35 degrees), which is the printed option D. A is wrong "
    "because it multiplies the horizontal distance by sin(35 degrees): "
    "the trigonometric relationship that connects the adjacent side to the "
    "hypotenuse is the cosine one, and multiplying by the sine of the "
    "angle does not build the distance along the slide. B is wrong "
    "because it divides by sin(35 degrees) — again the identity needed "
    "here is the cosine one, not the sine one. C is wrong because 1.8 m "
    "is the adjacent side, not the hypotenuse: multiplying 260 by 1.8 by "
    "cos(35 degrees) would shrink the horizontal distance, not extend it "
    "to the distance along the slide.")

AC_A["2026-06-01:8"] = (
    "**Answer: A, the printed radical shape the square root of ((C − A) "
    "squared plus (D − B) squared).** The free-body diagram of record "
    "shows the four forces acting away from a single point: A upwards, B "
    "to the right, C downwards and D to the left. Forces along the same "
    "line oppose each other, so the resultant of the vertical pair is the "
    "difference C − A and the resultant of the horizontal pair is the "
    "difference D − B. Two perpendicular resultants combine by "
    "Pythagoras' theorem: the magnitude of the overall resultant is the "
    "square root of the sum of the square of (C − A) and the square of "
    "(D − B) — exactly the printed option A. B is wrong because it adds "
    "the two squared differences without taking the square root, which "
    "leaves the answer in squared-force units rather than a force: that "
    "sum is the quantity the correct answer should be square-rooted from. "
    "C is wrong because its inner terms are C squared − A squared plus D "
    "squared − B squared: the differences of the squares of the "
    "individual forces, not the squares of the differences of the forces "
    "— the resultant horizontal force is (C − A) and the resultant "
    "vertical force is (D − B), and it is those differences that must be "
    "squared. D is wrong for the same inner-term reason and, like B, it "
    "also lacks the square root the Pythagorean combination needs.")

AC_A["2026-06-01:9"] = (
    "**Answer: A, the printed radical shape the square root of (4m over "
    "πlρ).** The mass of the wire follows from density multiplied by "
    "volume: m = ρV. The wire is a cylinder of length l and diameter d, "
    "so its cross-sectional area is π times d squared over 4 and its "
    "volume is that area multiplied by the length: V = πd²l over 4. "
    "Rearranging m = ρ × πd²l over 4 for the diameter: d squared = 4m "
    "over πlρ, and the diameter itself is the square root of that — the "
    "printed option A. B is wrong because the square root of (m over "
    "πlρ) is the expression for the radius of the wire, not the "
    "diameter: it is missing the factor of 4 that the cross-sectional "
    "area πd²/4 introduces. C is wrong because the square root of (2m "
    "over πlρ) carries the wrong numerator — the rearrangement of the "
    "cylinder-volume relationship produces a factor of 4, not 2, so this "
    "expression does not give the diameter of the wire. D is wrong "
    "because putting the 4 underneath as m over 4πlρ buries the factor "
    "in the wrong place: that expression does not give the diameter "
    "either.")

AC_A["2026-06-01:10"] = (
    "**Answer: D, 60 × (30 + 9.81).** The athlete accelerates vertically "
    "upwards, so the resultant force on the athlete acts upwards: "
    "Newton's second law gives that resultant as the mass multiplied by "
    "the acceleration. Two vertical forces act on the athlete during the "
    "push: the force of the ground on the athlete upwards, N, and the "
    "weight downwards, of size 60 × 9.81 N. The resultant is their "
    "difference: the ground force N minus the weight leaves the 60 × 30 "
    "N resultant that the 30 m s⁻² acceleration of the 60 kg athlete "
    "needs, so the force of the ground on the athlete is 60 × (30 + "
    "9.81) N — the printed option D. A is "
    "wrong because 60 × 30 is the resultant force on the athlete, not "
    "the force of the ground: it omits the weight the ground force must "
    "also overcome. B is wrong because 60 × 9.81 is the weight of the "
    "athlete, not the upward force from the ground during the "
    "acceleration. C is wrong because 60 × (30 − 9.81) would make the "
    "force from the ground smaller than the athlete's weight — but an "
    "upward acceleration needs the ground force to be greater than the "
    "weight, so the 9.81 must be added, not subtracted.")
