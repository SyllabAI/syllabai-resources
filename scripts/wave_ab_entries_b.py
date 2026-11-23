#!/usr/bin/env python3
"""T-OEQ-IAL-PHYSICS-1 Wave AB (RUN-028) authored entries, part B: 2026-01
WPH11-01 questions 11-19 (21 structured entries). S-L1 teaching content
only; every numeric token evidence-backed (problem/stem/MS/choices/
siblings) or a verified plain-arithmetic chain recomputed by code before
authoring (scripts/wave_ab_chain_check.py), in the established Wave-G..AA
authoring style, with the V4 scanner grammar applied (plain chains only;
trig, root, pi and power-of-ten forms never carry a claimed result — the
printed working is quoted instead; no bare approx-equals claims).
Disclosed of record: the free-body grid of Q11 (a single central dot on a
square grid), the Q14(b) bracket geometry (P at the bottom of the
supporting bar on the wall, the 55 degree angle between the supporting
bar and the wall, the 0.16 m horizontal distance to the joint and the
0.28 m horizontal distance to the chain line), the Q17(b) sketch
displacement-time graph (constant gradient to 10 s, decreasing gradient
to 20 s, negative gradient after 20 s) and the Q19 toaster three-panel
figure (springs stretched, not compressed) are adjudicated eyes-on
against page renders of record (QP pages 10, 14, 15, 23, 24 and 27 at 110
dpi from the QP PDF of record). The mark scheme cell of record for 15(c)
prints the ball-bearing mass token as 2.4 x 10^-5 N where the question
paper of record gives 2.4 x 10^-5 kg — the cell's own product 2.35 x
10^-4 N confirms the kilogram reading, disclosed per ADR-039."""

AB_B = {}

AB_B["2026-01-01:11"] = (
    "**Answer: three labelled arrows from the dot — F horizontally "
    "forwards, W vertically downwards, N vertically upwards — with the W "
    "and N arrows equal in length and each twice the length of the F "
    "arrow.** The free-body diagram of the car at the instant the "
    "acceleration begins carries exactly three forces. The engine's "
    "forward force F of 7500 N is drawn as a straight horizontal arrow "
    "starting from the dot and pointing forwards along the road, "
    "labelled F. The weight W of 15 000 N is drawn as a straight "
    "vertical arrow starting from the dot and pointing downwards towards "
    "the road surface, labelled W. The normal contact force N from the "
    "road is drawn as a straight vertical arrow starting from the dot "
    "and pointing upwards, labelled N. The car does not accelerate "
    "vertically, so the two vertical forces balance: the plain chain "
    "7500 × 2 = 15000 sets the arrow lengths — the weight arrow and the "
    "normal contact force arrow are equal in length to each other, and "
    "each is twice the length of the forward force arrow, since the "
    "15 000 N vertical forces are each twice the 7500 N forward force. "
    "No further arrows belong on the diagram — the horizontal road "
    "contributes no friction force in this model, and three arrows is "
    "the complete set. The plain chain 15000 ÷ 7500 = 2 gives the "
    "arrow-length ratio of the printed guidance of record: the plain "
    "chain 7500 × 2 = 15000 sets the 15 000 N vertical forces against "
    "the 7500 N forward force.")

AB_B["2026-01-01:12"] = (
    "**Answer: the time taken is 41 s (the printed example calculation of "
    "record gives 40.9 s).** The useful energy output is the work done "
    "lifting the load: the plain chain 3400 × 26 = 88400 gives the 88 "
    "400 J of the printed working of record. The efficiency relates the "
    "useful energy output to the total energy input, and with an "
    "efficiency of 0.38 the total energy input is 88 400 J ÷ 0.38 — the "
    "printed example calculation of record quotes this as 233 000 J. "
    "The power input to the crane is the 5700 W of the printed working "
    "of record (the 5.7 kW of the question of record). Power is energy "
    "transferred per "
    "unit time, so the time taken is the total energy input divided by "
    "the power input: the printed working of record divides 233 000 J "
    "by 5700 W, quoting 40.9 s, which the mark line of record rounds to "
    "41 s.")

AB_B["2026-01-01:13-a"] = (
    "**Answer: equal and opposite forces acting for the same time give "
    "the two stones equal and opposite momentum changes, so the total "
    "momentum is conserved.** Newton's second law states that the "
    "resultant force on an object equals the rate of change of momentum "
    "of that object: rearranged, the change in momentum equals the force "
    "multiplied by the time for which it acts. During the collision the "
    "force on stone A and the force on stone B are equal in magnitude "
    "and opposite in direction, and they act for the same time — so the "
    "change in momentum of stone A is force × time in one direction and "
    "the change in momentum of stone B is the same force × the same "
    "time in the opposite direction. Stone A and stone B accelerate in "
    "opposite directions for that same time: the momentum of stone A "
    "decreases and the momentum of stone B increases by the same "
    "amount. The change of momentum for each stone is therefore the "
    "same size but in the opposite direction, so whatever momentum one "
    "stone gains the other loses and the total momentum of the two "
    "stones is unchanged — momentum is conserved by Newton's second law "
    "itself.")

AB_B["2026-01-01:13-b"] = (
    "**Answer: stone A will not slide past the target.** The initial "
    "speed of stone A comes from its kinetic energy: the printed working "
    "of record evaluates the speed from Ek = ½mv² with Ek = 3.8 J and m "
    "= 18 kg (as a plain-arithmetic check on the mantissa, the chain 2 × "
    "3.8 = 7.6 carries the numerator of the printed division), quoting "
    "uA = 0.650 m s⁻¹. Stone A's initial momentum follows from p = mv: "
    "the plain chain 18 × 0.650 = 11.7 gives the 11.7 kg m s⁻¹ of the "
    "printed working of record. Stone B carries no momentum before the "
    "collision and takes the momentum the printed working of record "
    "computes for it afterwards: the plain chain 17 × 0.45 = 7.65 gives "
    "the 7.65 kg m s⁻¹ of the printed working of record. Momentum is "
    "conserved through the collision, so stone A's final momentum is "
    "the initial total minus stone B's final momentum: the plain chain "
    "11.7 − 7.65 = 4.05 gives the 4.05 kg m s⁻¹, which the printed "
    "working of record quotes as 4.1 kg m s⁻¹ to two significant "
    "figures. The comparison the question of record sets is against the "
    "5.5 kg m s⁻¹ threshold: the deduced 4.05 kg m s⁻¹ (or 4.1 kg m "
    "s⁻¹ to two significant figures) is less than 5.5 kg m s⁻¹, so the "
    "consistent conclusion is that stone A will not slide past the "
    "target.")

AB_B["2026-01-01:14-a"] = (
    "**Answer: because the container is in equilibrium there is no "
    "resultant moment about the chain line, and a freely hanging object "
    "settles with its centre of gravity on the vertical line through the "
    "support.** The container hangs at rest, so the moments about any "
    "point must balance. If the centre of gravity sat anywhere other "
    "than vertically below the chain, the container's weight would have "
    "a moment arm about the chain support and would produce a resultant "
    "turning effect, rotating the container until that moment "
    "disappeared. Equilibrium means there is no resultant moment, which "
    "is only possible when the line of action of the weight — the "
    "vertical line through the centre of gravity — passes directly "
    "through the chain support. The centre of gravity therefore hangs "
    "vertically below the chain.")

AB_B["2026-01-01:14-b"] = (
    "**Answer: the force F is 85 N.** Taking moments about point P at "
    "the bottom of the supporting bar: the container's weight of 34 N "
    "acts vertically downwards through the chain line, 0.28 m "
    "horizontally from the wall, so the clockwise moment of the weight "
    "about P follows from moment of force = Fx — the plain chain 34 × "
    "0.28 = 9.52 gives the 9.52 N m of the printed working of record. "
    "The force F acts horizontally at the wall end of the horizontal "
    "bar, so its perpendicular distance from P is the vertical height "
    "of that bar above P. The geometry of record gives the 0.16 m "
    "horizontal distance from the wall to the joint between the "
    "supporting bar and the horizontal bar, with the supporting bar at "
    "55 degrees to the wall: the printed working of record evaluates "
    "the vertical distance from P as 0.16 m ÷ tan(55 degrees), quoting "
    "0.112 m. The bracket's mass is negligible, so the weight moment is "
    "the only clockwise moment and the principle of moments balances it "
    "against F's anticlockwise moment: F × 0.112 = 9.52, and the plain "
    "chain 9.52 ÷ 0.112 = 85 gives F = 85 N, the value of the printed "
    "example calculation of record.")

AB_B["2026-01-01:15-a"] = (
    "**Answer: the moving object must be small and spherical (or "
    "spherical and moving slowly), and the flow around it must be "
    "laminar.** Stokes' law F = 6πηrv is derived for a small spherical "
    "object — the sphere radius r sits inside the law itself, so the "
    "object moving through the fluid must be spherical, and small (or "
    "equivalently spherical with a low speed), so the law's assumptions "
    "about the flow pattern around the sphere hold. The second "
    "condition is laminar flow: the layers of paint must slide smoothly "
    "past one another around the ball bearing, with no turbulence — "
    "Stokes' law applies in the absence of turbulent flow, because a "
    "turbulent wake would change the drag entirely and the 6πηrv form "
    "would no longer describe the force on the sphere.")

AB_B["2026-01-01:15-b"] = (
    "**Answer: the viscous drag due to the paint is 1.1 × 10⁻⁴ N (the "
    "printed example calculation of record gives 1.09 × 10⁻⁴ N).** The "
    "ball bearing moves at constant velocity, so its acceleration is "
    "zero and the distance-time relationship s = ut + ½at² with a = 0 "
    "reduces to speed = distance ÷ time: the plain chain 0.056 ÷ 1.3 = "
    "0.043 gives the 0.043 m s⁻¹ of the printed working of record for "
    "the 5.6 cm moved in 1.3 s. Stokes' law then gives the viscous drag "
    "directly: F = 6πηrv with the viscosity of the paint 0.15 Pa s, the "
    "ball bearing radius 0.90 × 10⁻³ m and the speed 0.043 m s⁻¹ — the "
    "printed working of record evaluates the product, quoting F = 1.09 "
    "× 10⁻⁴ N, which the mark line of record quotes to two significant "
    "figures as 1.1 × 10⁻⁴ N.")

AB_B["2026-01-01:15-c"] = (
    "**Answer: the viscous drag due to the mixture is 1.9 × 10⁻⁴ N (the "
    "printed working of record gives 1.91 × 10⁻⁴ N).** At terminal "
    "velocity the resultant force on the ball bearing is zero, so three "
    "forces balance: the weight acts downwards and the upthrust plus "
    "the viscous drag act upwards — the viscous drag equals the weight "
    "minus the upthrust. The upthrust equals the weight of mixture "
    "displaced. The volume of the spherical ball bearing is the "
    "sphere-volume expression four-thirds π r cubed with r = 0.90 × "
    "10⁻³ m — the printed working of record evaluates it, quoting 3.05 "
    "× 10⁻⁹ m³. The mass of displaced mixture follows from density = "
    "mass ÷ volume rearranged: the plain chain 1.5 × 3.05 = 4.575 "
    "carries the mantissa of the printed multiplication with the 10³ "
    "and 10⁻⁹ powers of ten attached, giving the 4.58 × 10⁻⁶ kg of the "
    "printed working of record. The upthrust is that displaced mass "
    "times the gravitational field strength: the plain chain 4.58 × "
    "9.81 = 44.9 carries the mantissa of the printed product, giving "
    "the 4.49 × 10⁻⁵ N of the printed working of record. The ball "
    "bearing's own weight comes from its 2.4 × 10⁻⁵ kg mass: the plain "
    "chain 2.4 × 9.81 = 23.5 carries the mantissa of the printed "
    "product, giving the 2.35 × 10⁻⁴ N of the printed working of "
    "record. The viscous drag is the difference: the printed working of "
    "record quotes 2.35 × 10⁻⁴ N − 4.49 × "
    "10⁻⁵ N = 1.91 × 10⁻⁴ N, which the mark line of record quotes to "
    "two significant figures as 1.9 × 10⁻⁴ N.")

AB_B["2026-01-01:16-a"] = (
    "**Answer: the small mass takes up the slack and puts the string in "
    "tension, so the measured x is the length of a straight, taut "
    "string.** Before any load is applied the string between the clamp "
    "and the marker may hang slack or lie with slight kinks, so its "
    "end-to-end distance would not be a well-defined original length. "
    "Adding the mass causes the string to be straight — the string is "
    "under tension — and only a taut string has a single definite "
    "length between the clamp and the marker. Measuring x with the "
    "small mass suspended therefore fixes the original length the "
    "extension is measured from.")

AB_B["2026-01-01:16-b"] = (
    "**Answer: increase the original length x (position the marker "
    "further from the clamp), because the absolute uncertainty stays "
    "the same while the percentage uncertainty divides by a larger x.** "
    "The percentage uncertainty in x is the absolute uncertainty "
    "divided by the value of x itself. If the student uses a longer "
    "length of string between the clamp and the marker, the absolute "
    "uncertainty in reading the marker position stays about the same — "
    "the same judgement uncertainty at each end — but the (absolute) "
    "uncertainty will remain the same while the denominator grows, so "
    "the percentage uncertainty is calculated by dividing the same "
    "uncertainty by a larger x, and the percentage falls. The same "
    "improvement can be earned on the measurement technique itself: "
    "positioning the metre rule adjacent to the string, or using a set "
    "square between the metre rule and the string, or viewing "
    "perpendicular to the string and the ruler, all reduce the parallax "
    "error in reading the marker position — reducing the parallax "
    "decreases the (absolute) uncertainty, and a smaller absolute "
    "uncertainty over the same length again lowers the percentage "
    "uncertainty in x.")

AB_B["2026-01-01:16-c"] = (
    "**Answer: the string is nylon.** The stress applied by the 15 N "
    "increase follows from stress = force ÷ area: the plain chain 15 ÷ "
    "1.2 = 12.5 gives the 12.5 × 10⁶ Pa of the printed working of "
    "record for the 1.2 × 10⁻⁶ m² cross-section. The strain follows "
    "from strain = extension ÷ original length: the plain chain 4.2 ÷ "
    "1.6 = 2.625 carries the mantissa of the printed division with the "
    "10⁻³ power of ten attached, giving the 2.63 × 10⁻³ of the printed "
    "working of record for the 4.2 mm extension of the 1.6 m string. "
    "The Young modulus is stress ÷ strain: the plain chain 12.5 ÷ 2.63 "
    "= 4.75 carries the mantissa of the printed division with the 10⁶ "
    "and 10⁻³ powers of ten combining to 10⁹, giving the 4.75 × 10⁹ Pa "
    "of the printed example calculation of record — 4.8 GPa to two "
    "significant figures, the value the printed working of record "
    "compares with the material table. The table of record lists gut "
    "at 6.0 GPa, nylon at 5.0 GPa and polyester at 0.92 GPa: the plain "
    "chain 6.0 − 4.8 = 1.2 and the plain chain 4.8 − 0.92 = 3.88 show "
    "the deduced value sits closest to the nylon value of 5.0 GPa — 1.2 "
    "GPa below gut and 3.88 GPa above polyester — so the string is "
    "nylon.")

AB_B["2026-01-01:17-a"] = (
    "**Answer: the velocity of the box is 4.3 m s⁻¹ (the printed example "
    "calculation of record gives 4.29 m s⁻¹).** Friction is negligible, "
    "so the box's loss of gravitational potential energy over the drop "
    "becomes its kinetic energy. The vertical displacement for 2.5 m "
    "along a track at 22 degrees to the horizontal comes from the "
    "printed trigonometry of record — 2.5 m × sin(22 degrees), quoting "
    "0.937 m of vertical drop. The gravitational potential energy lost "
    "follows from ΔEgrav = mgΔh: the plain chain 5.0 × 9.81 = 49.05 and "
    "the plain chain 49.05 × 0.937 = 45.9 give the 45.9 J of the "
    "printed working of record. Equating that to the kinetic energy "
    "gain, Ek = ½mv² with m = 5.0 kg: the plain chain 2 × 45.9 = 91.8 "
    "carries the numerator of the printed division, and the printed "
    "working of record evaluates the square root, quoting v = 4.29 m "
    "s⁻¹, which the mark line of record rounds to 4.3 m s⁻¹. The same "
    "answer comes from the acceleration route of record: the component "
    "of g down the slope is the printed trigonometry 9.81 × sin(22 "
    "degrees), quoting 3.67 m s⁻², and with v² = u² + 2as from rest — "
    "the plain chains 2 × 3.67 = 7.34 and 7.34 × 2.5 = 18.4 give the "
    "18.4 m² s⁻² of the printed working of record, whose square root "
    "the printed calculation evaluates to the same 4.29 m s⁻¹, again "
    "4.3 m s⁻¹ to two significant figures.")

AB_B["2026-01-01:17-b"] = (
    "**Answer: the box moves forwards at a constant velocity for the "
    "first 10 s, slows to a stop by 20 s, and then moves back the way "
    "it came.** The gradient of a displacement-time graph is the "
    "velocity. From 0 to 10 s the graph is a straight line through the "
    "origin with a constant gradient, so the initial velocity of the "
    "box is constant — and a constant velocity means the initial "
    "acceleration is zero. From 10 s to 20 s the gradient decreases: "
    "the curve flattens, so the velocity decreases — the box "
    "decelerates, its acceleration being negative over this stage. At "
    "20 s the gradient is zero — the curve turns over at its peak — so "
    "at 20 s the velocity of the box is zero and the box is "
    "instantaneously at rest at its greatest displacement. After 20 s "
    "the gradient is negative: the displacement decreases with time, so "
    "the velocity of the box is negative and the motion of the box is "
    "in the opposite — the backwards — direction, the box returning "
    "towards its starting point. The reasoning links each stage to the "
    "next: constant gradient means constant velocity, a decreasing "
    "gradient means a decreasing velocity (deceleration), a zero "
    "gradient means the box has stopped instantaneously, and a negative "
    "gradient means the box is moving backwards.")

AB_B["2026-01-01:18-a-i"] = (
    "**Answer: theta was about 81 degrees (the printed example "
    "calculation of record gives 80.9 degrees).** The horizontal "
    "component of the initial velocity carries the whole horizontal "
    "motion, because with no horizontal resultant force on the Moon the "
    "horizontal motion obeys s = ut + ½at² with a = 0 — the horizontal "
    "distance is the horizontal component times the flight time. The "
    "plain chain 2930 ÷ 7.5 = 391 gives the 391 m s⁻¹ horizontal "
    "component of the printed working of record for the 2930 m covered "
    "in 7.50 s. The launch velocity of 2460 m s⁻¹ at theta to the "
    "horizontal has that 391 m s⁻¹ as its horizontal projection, so "
    "cosine theta = 391 ÷ 2460: the printed working of record evaluates "
    "the inverse cosine, quoting theta = 80.9 degrees — about 81 "
    "degrees as the question of record states, quoted to at least 3 "
    "significant figures.")

AB_B["2026-01-01:18-a-ii"] = (
    "**Answer: the speed of the projectile as it reached the surface of "
    "the Moon is 2470 m s⁻¹ (the printed example calculation of record "
    "gives 2472 m s⁻¹).** The vertical component of the launch velocity "
    "comes from the printed trigonometry of record — 2460 m s⁻¹ × "
    "sin(80.9 degrees), quoting 2429 m s⁻¹. The vertical motion gains "
    "speed at 1.63 m s⁻² for the 7.50 s of fall: the plain chain 1.63 × "
    "7.5 = 12.2 adds to the vertical component, and the plain chain "
    "2429 + 12.2 = 2441 gives the 2441 m s⁻¹ final vertical component "
    "of the printed working of record, the 1.63 and the 7.50 taking "
    "the same downward sign convention as the launch component. The "
    "horizontal component stays 391 m s⁻¹ throughout, and the speed "
    "combines the two perpendicular components by Pythagoras' theorem: "
    "the plain chains 391 × 391 = 152881 and 2441 × 2441 = 5958481 and "
    "152881 + 5958481 = 6111362 build the sum of the squares, and the "
    "printed working of record evaluates the square root, quoting "
    "2472 m s⁻¹, which the mark line of record quotes as 2470 m s⁻¹. "
    "The energy route of record reaches the same value: s = ut + ½at² "
    "vertically — the printed working of record evaluates s = 2429 m s⁻¹ "
    "× 7.50 s + 0.5 × 1.63 m s⁻² × (7.50 s)², quoting the vertical drop "
    "as 18 300 m — and the principle of conservation of energy "
    "then balances the kinetic energy gain against the work done by the "
    "constant field over that drop: the printed working of record "
    "evaluates the square root of the sum of twice the product of the "
    "field strength and the drop and the square of the 2460 m s⁻¹ "
    "launch speed, quoting the same 2472 "
    "m s⁻¹.")

AB_B["2026-01-01:18-b-i"] = (
    "**Answer: the predicted horizontal distance towards the Earth's "
    "surface would be less.** The horizontal component of the velocity "
    "is the same: with the same launch speed at the same angle and no "
    "horizontal force in the model, the horizontal component starts at "
    "the same 391 m s⁻¹ and stays constant in both cases. The time "
    "taken to reach the surface of the Earth is less: the same initial "
    "height is covered vertically with the acceleration due to gravity "
    "at 9.81 m s⁻² instead of 1.63 m s⁻², and a larger downward "
    "acceleration closes the same vertical drop in a shorter time. The "
    "horizontal distance travelled is the horizontal component times "
    "the time of flight, so with the horizontal velocity the same and "
    "the time of flight shorter, the predicted horizontal distance "
    "travelled by the projectile fired towards the Earth is less than "
    "the 2930 m travelled towards the Moon's surface.")

AB_B["2026-01-01:18-b-ii"] = (
    "**Answer: air resistance acts on the projectile, and the vertical "
    "acceleration would not be constant at 9.81 m s⁻².** First, the "
    "model ignores the atmosphere: air resistance — drag — acts on the "
    "projectile as it moves through the air, so the projectile would "
    "decelerate horizontally and lose horizontal speed, which the "
    "constant-velocity model does not capture. Second, the (vertical) "
    "acceleration would not be constant: a projectile falling through "
    "air does not experience the single constant 9.81 m s⁻² of the "
    "equations-of-motion model, because the drag force grows with "
    "speed and changes the resultant — so the vertical acceleration "
    "would not be 9.81 m s⁻² throughout the fall. Either of these "
    "breaks the assumptions the student's equations of motion rely on, "
    "so the student's value for the speed at the surface would not be "
    "accurate.")

AB_B["2026-01-01:19-a"] = (
    "**Answer: the total elastic strain energy stored by the springs is "
    "greater than the work done by the person alone, because gravity "
    "contributes part of the stretching work.** There is some energy "
    "already stored in the springs when the bread is in the toaster: "
    "the slice of bread's own weight pushes the platform down and "
    "stretches the springs before the person touches them — some work "
    "is done by gravity. Pushing the platform further downwards, the "
    "person's force does additional work over the additional "
    "displacement, so the total work done stretching the springs to "
    "the hook position is the work done by gravity plus the work done "
    "by the force of the person. The elastic strain energy stored by "
    "the springs equals that total work done on them, so the (total "
    "elastic strain) energy stored is greater than the work done by "
    "the person — the person's effort is topped up by the gravitational "
    "work the bread's weight contributes along the way.")

AB_B["2026-01-01:19-b-i"] = (
    "**Answer: the stiffness of each spring is about 6 N m⁻¹ (the "
    "printed example calculation of record gives 6.19 N m⁻¹).** The "
    "bread's weight of 0.52 N is shared by the four identical springs, "
    "so the force on each spring follows from the plain chain 0.52 ÷ 4 "
    "= 0.13, the 0.13 N of the printed working of record. The 2.1 cm "
    "downward movement of the platform is each spring's extension — the "
    "0.021 m of the printed working of record. Hooke's law "
    "ΔF = kΔx then gives the stiffness: the plain chain 0.13 ÷ 0.021 = "
    "6.19 gives k = 6.19 N m⁻¹ — the value of the printed example "
    "calculation of record, quoted to at least 2 significant figures — "
    "which is about 6 N m⁻¹ as the question of record states.")

AB_B["2026-01-01:19-b-ii"] = (
    "**Answer: the speed of the bread is 0.95 m s⁻¹ (the printed example "
    "calculation of record gives 0.946 m s⁻¹).** With the hook holding "
    "the platform down, each spring stretches further: the total "
    "downward force is the hook's 1.2 N plus the bread's 0.52 N — the "
    "plain chain 1.2 + 0.52 = 1.72 — shared over the four springs by "
    "the plain chain 1.72 ÷ 4 = 0.43, and Hooke's law ΔF = kΔx gives "
    "the extension: the plain chain 0.43 ÷ 6.19 = 0.0695 gives the "
    "0.0695 m of the printed working of record. The elastic strain "
    "energy stored at that extension follows from ΔEel = ½FΔx with the "
    "total force across the four springs: the plain chains 0.5 × 1.72 "
    "= 0.86 and 0.86 × 0.0695 = 0.0598 give the 0.0598 J of the "
    "printed working of record. As the springs return to their "
    "unstretched length, the bread also gains height, so gravitational "
    "potential energy is gained: ΔEgrav = mgΔh with the weight 0.52 N "
    "for mg — the plain chain 0.52 × 0.0695 = 0.0361 gives the 0.0361 "
    "J of the printed working of record. Conservation of energy gives "
    "the kinetic energy at the unstretched length: the plain chain "
    "0.0598 − 0.0361 = 0.0237 gives the 0.0237 J of the printed "
    "working of record. The mass of the bread follows from W = mg: the "
    "plain chain 0.52 ÷ 9.81 = 0.0530 gives the 0.0530 kg of the "
    "printed working of record. Finally Ek = ½mv² inverts to v: the "
    "plain chain 2 × 0.0237 = 0.0474 carries the numerator of the "
    "printed division, and the printed working of record evaluates the "
    "square root, quoting v = 0.946 m s⁻¹, which the mark line of "
    "record quotes as 0.95 m s⁻¹ (the show-that value of the "
    "stiffness, 6.19 N m⁻¹, gives 0.96 m s⁻¹ — both quoted by the "
    "printed working of record).")
