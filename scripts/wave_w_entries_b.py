#!/usr/bin/env python3
"""T-OEQ-IAL-PHYSICS-1 Wave W (RUN-023) authored entries, part B: 2024-06
WPH11-01 questions 11-19 (23 structured entries). Same authoring law as
part A: S-L1 teaching content only, every numeric token evidence-backed
(problem/stem/MS/choices/siblings) or a verified plain-arithmetic chain
recomputed by code before authoring (scripts/wave_w_chain_check.py), V4
scanner grammar (plain chains only; trig and power-of-ten forms never
carry a claimed result — the printed working is quoted instead;
superscript forms written only where the flattened evidence carries the
same digits).
Disclosed of record: the part the converter serves as answer_status
unmatched — 16(a), the 6-mark QWC description of the Young-modulus
measurements — is authored from the grading evidence of record preserved
in the staged mark-scheme text stream of the slice (the IC1-IC6
indicative-content lines), like every unmatched part of the landed slices
(27 predecessors across Waves G..V). Figure classes adjudicated eyes-on
against page renders of record (110 dpi from the QP PDF of record): the
Q12 iceberg block diagram (p8), the Q13 plan-view track diagram (p10),
the Q15 collision sequence (p14), the Q16(a) bench-pulley apparatus (p16),
the Q17 launch and tyre diagrams (p18, p19), the Q18 bridge force diagram
(p20) and the Q19 zip-line picture with the 144-degree tension diagram
(p23, p24)."""

W_B = {}

W_B["2024-06-01:11-a"] = (
    "**Answer: about 400 MJ — the printed working gives 4.17 × 10⁸ J.** "
    "The gravitational potential energy gained is ΔE = mgΔh, with the "
    "mass of the train m = 1.7 × 10⁶ kg, the gravitational field "
    "strength g = 9.81 N kg⁻¹ and the vertical height gain Δh = 25 m. "
    "Substituting: ΔE = 1.7 × 10⁶ × 9.81 × 25 — the printed working of "
    "record gives 4.17 × 10⁸ J, and the accepted value of record is 420 "
    "× 10⁶ J. To one significant figure that is about 400 MJ, the "
    "show-that value of the question. Because this is a show-that "
    "question the printed value is quoted at the end of the working.")

W_B["2024-06-01:11-b"] = (
    "**Answer: 2.8 × 10⁸ J.** The work the engine does in the 35 s is "
    "the output power multiplied by the time: 20 × 10⁶ × 35 = 7.0 × 10⁸ "
    "J — the printed working of record gives 7.00 × 10⁸ J. Some of that "
    "work goes into the useful gain of gravitational potential energy, "
    "4.17 × 10⁸ J from part (a); the rest is the work done against "
    "resistive forces. Energy conservation gives work against "
    "resistance = engine work − potential energy gain: 7.00 × 10⁸ − 4.17 "
    "× 10⁸ = 2.83 × 10⁸ J, quoted to two significant figures as 2.8 × "
    "10⁸ J. The train moves at constant velocity, so its kinetic energy "
    "does not change and none of the engine's work is stored as kinetic "
    "energy — the split is entirely between the potential energy gain "
    "and the work against the resistive forces.")

W_B["2024-06-01:12-a"] = (
    "**Answer: 2.4 × 10⁸ N.** The block floats, so its weight equals "
    "the weight of the seawater it displaces. The displaced volume is "
    "the cross-sectional area multiplied by the submerged depth: 3500 × "
    "6.7 = 23450 m³ — the printed working of record gives 2.35 × 10⁴ "
    "m³. The mass of that seawater is the volume multiplied by the "
    "density 1.03 × 10³ kg m⁻³ — the printed working gives 2.42 × 10⁷ "
    "kg. The weight of the block equals the weight of this displaced "
    "water: 2.42 × 10⁷ × 9.81 = 2.37 × 10⁸ N, quoted to two significant "
    "figures as 2.4 × 10⁸ N. No ice density is needed: the floating "
    "condition replaces the ice's own weight by the weight of the "
    "displaced seawater, which is why the submerged depth and the "
    "seawater density are the given data.")

W_B["2024-06-01:12-b"] = (
    "**Answer: the block must displace a larger volume of the "
    "lower-density water to make the upthrust match its unchanged "
    "weight.** At floating equilibrium the upthrust equals the weight "
    "of the block — the weight of the block equals the weight of water "
    "displaced, as the printed reasoning of record states. That weight "
    "is fixed: the same block of ice has the same weight whichever "
    "water it floats in. The upthrust is the weight of displaced water, "
    "which is the water's density multiplied by the displaced volume "
    "multiplied by g. When the water density is lower, a larger "
    "displaced volume is needed for that product to reach the same "
    "weight — the printed reasoning of record says a greater volume of "
    "water must be displaced, equivalently that the density of the "
    "water is inversely proportional to the volume displaced. So more "
    "of the block sits below the surface in the lower-density water.")

W_B["2024-06-01:13-a"] = (
    "**Answer: about 1.1 s — the printed working gives t = 1.13 s.** "
    "Car A holds a constant velocity of 93 m s⁻¹; car B starts at the "
    "same speed 9 m behind and accelerates at 14 m s⁻². In a time t car "
    "A travels 93t and car B travels 93t + ½ × 14 × t². The two cars "
    "are side by side when car B has made up exactly the 9 m deficit: "
    "the difference of the two distances is 9 m, so ½ × 14 × t² = 9. "
    "The printed working of record forms t as the square root of 9 "
    "divided by ½ × 14, evaluates the division as 1.29, and takes the "
    "square root to give t = 1.13 s — about "
    "1.1 s as the show-that value requires. The equal 93t terms cancel "
    "from the two sides, which is why the common starting speed does "
    "not affect the catching-up time; only the 9 m deficit and the "
    "acceleration matter.")

W_B["2024-06-01:13-b"] = (
    "**Answer: yes — car A reaches the finish line first.** Car A covers "
    "its 100 m at a constant 93 m s⁻¹, so its time is 100 ÷ 93 = 1.075 "
    "s. Car B is 9 m further back, so it must cover 9 + 100 = 109 m "
    "while accelerating: 109 = 93t + ½ × 14 × t². The printed "
    "working of record solves this quadratic and gives t = 1.084 s for "
    "car B. Comparing the two times, 1.075 s is less than 1.084 s, so "
    "car A gets to the line first. The margin is small — about 9 "
    "thousandths of a second — because car B spends the run catching up "
    "the 9 m deficit as well as covering the 100 m, and at 93 m s⁻¹ "
    "that deficit alone is worth roughly a tenth of the journey time; "
    "the deduction stands on the comparison of the two computed times.")

W_B["2024-06-01:14-a"] = (
    "**Answer: at terminal velocity the resultant force on the grain is "
    "zero — the weight is balanced by the sum of the drag and the "
    "upthrust.** A falling body reaches terminal velocity when the "
    "upward forces grow large enough to cancel the downward weight "
    "completely, leaving no resultant force and hence no further "
    "acceleration. For the sand grain in water the two upward forces "
    "are the viscous drag and the upthrust, so the weight of the grain "
    "is equal to the sum of the drag and the upthrust acting on it — "
    "the condition of record. Equivalently, the resultant force is "
    "zero, or the sum of the upward forces equals the sum of the "
    "downward forces, or the vector sum of the forces is zero: all "
    "restatements of the same equilibrium condition, any one of which "
    "answers the question.")

W_B["2024-06-01:14-b"] = (
    "**Answer: no — Stokes' law does not apply.** At terminal velocity "
    "the viscous drag equals the weight minus the upthrust: 4.3 × 10⁻⁵ "
    "− 1.5 × 10⁻⁵ = 2.8 × 10⁻⁵ N. If Stokes' law applied, that drag "
    "would equal 6πηrv, with the radius half the printed diameter and "
    "the viscosity η = 1.2 × 10⁻³ Pa s. "
    "The printed working of record substitutes these values and gives "
    "v = 1.65 m s⁻¹ — quoted as 1.7 m s⁻¹. The observed terminal "
    "velocity is about 0.050 m s⁻¹, so the speed the grain would need "
    "for Stokes' drag to balance the forces is vastly larger than the "
    "speed it actually falls at: 1.7 ÷ 0.05 = 34, about thirty-four "
    "times larger. Since 1.7 and 0.050 do not agree, the assumption "
    "that the drag obeys Stokes' law is false for this grain — the "
    "printed conclusion of record is that Stokes' law does not apply.")

W_B["2024-06-01:14-c"] = (
    "**Answer: warmer water is less viscous, so the terminal velocity "
    "increases.** The viscosity of water falls as its temperature "
    "rises — the printed reasoning of record states that as temperature "
    "increases, viscosity decreases. The Stokes drag on the grain is "
    "proportional to the viscosity: at a given speed a less viscous "
    "water produces a smaller drag. Immediately after the grain reaches "
    "its old terminal speed the drag therefore falls below the "
    "weight-minus-upthrust balance, a resultant force appears, and the "
    "grain accelerates. Its speed — and with it the drag, which grows "
    "with speed — keeps rising until the drag again balances the weight "
    "minus the upthrust, at a higher speed than before. So the terminal "
    "velocity increases when the water is warmer, the increase being "
    "dependent on the viscosity drop; the converse argument for cooler "
    "water giving a lower terminal velocity holds in the same way.")

W_B["2024-06-01:15-a"] = (
    "**Answer: about 0.05 m s⁻¹ — the printed working gives v = 0.048 m "
    "s⁻¹.** Momentum is conserved in the collision. Before it, only "
    "ball A moves: the total momentum is 0.165 × 0.739 = 0.122 N s — "
    "the printed working of record gives 0.122 N s. After it, ball B "
    "moves at 0.691 m s⁻¹ and ball A at the unknown v, both forwards: "
    "0.165 × 0.691 + 0.165 × v = 0.122. The first term is 0.165 × 0.691 "
    "= 0.114 N s, so 0.122 − 0.114 = 0.008 N s is carried by ball A, "
    "and 0.008 ÷ 0.165 = 0.048 m s⁻¹. To one significant figure that is "
    "about 0.05 m s⁻¹, so the show-that value is satisfied. Because the "
    "balls are identical, the mass 0.165 kg factors out of every term — "
    "the same arithmetic applied to any two equal masses would leave "
    "the same 0.048 m s⁻¹ answer for these speeds.")

W_B["2024-06-01:15-b"] = (
    "**Answer: 5.4 × 10⁻³ J.** The kinetic energy before the collision "
    "is 4.5 × 10⁻² J, all belonging to ball A, plus zero for ball B at "
    "rest. After it, the printed working of record evaluates the two "
    "final kinetic energies from Ek = ½mv² with m = 0.165 kg: ball A at "
    "0.048 m s⁻¹ carries 1.90 × 10⁻⁴ J and ball B at 0.691 m s⁻¹ "
    "carries 3.94 × 10⁻² J (the shared factor is 0.5 × 0.165 = 0.0825). "
    "The total final kinetic energy is 3.94 × 10⁻² + 1.90 × 10⁻⁴ = "
    "3.96 × 10⁻² J. The decrease is the initial total minus the final "
    "total: 4.5 × 10⁻² − 3.96 × 10⁻² = 5.4 × 10⁻³ J — the printed "
    "working of record gives 5.40 × 10⁻³ J. Almost all of the lost "
    "energy was ball A's surplus speed "
    "energy; the collision is inelastic and the difference is "
    "transferred to other stores such as heating and sound.")

W_B["2024-06-01:15-c"] = (
    "**Answer: ball B pushes back on ball A with an equal and opposite "
    "force, and that unbalanced force slows ball A down.** During the "
    "contact, ball A exerts a forward force on ball B that accelerates "
    "B from rest. By Newton's third law, forces between two bodies come "
    "in equal-magnitude, opposite-direction pairs: ball B exerts a "
    "force on ball A equal in magnitude and opposite in direction to "
    "the force ball A exerts on ball B — the first grading idea of "
    "record. That reaction force on ball A points backwards, against "
    "A's motion. By Newton's second law, a resultant force on a body "
    "changes its velocity in the direction of the force, so the "
    "backward resultant on ball A causes A to decelerate — the second "
    "grading idea of record. Both named laws are needed: the third law "
    "explains where the backward force comes from, and the second law "
    "explains why it changes A's velocity.")

W_B["2024-06-01:16-a"] = (
    "**Answer: measure the original length and the extension, convert "
    "the load to weight, form stress and strain, and take their ratio.** "
    "Using the printed apparatus, adjudicated eyes-on against the "
    "printed page of record — wire clamped at one end over a pulley "
    "with masses on the other, a marker on the wire and a metre rule "
    "fixed alongside — the remaining measurements are these. Let L be "
    "the original length of the wire from the clamp to the marker and "
    "d the already-measured diameter. First, read the original length L "
    "against the metre rule. Second, add a mass, let the wire settle, "
    "and measure the distance the marker moves: the extension is that "
    "distance, or equivalently the new length minus the original "
    "length. Third, convert each added mass to the stretching force "
    "with W = mg, where m is the total added mass and g the "
    "gravitational field strength (a newtonmeter may be used to read "
    "the weight directly). Fourth, form the cross-sectional area A from "
    "the diameter. Fifth, compute the stress as the force divided by A "
    "and the strain as the extension divided by the original length L. "
    "Finally, the Young modulus is the stress divided by the strain — "
    "or, taking readings for several loads, the gradient of the "
    "straight section of a force-extension or stress-strain graph. Each "
    "symbol used — L, d, m, g, A — is defined above, and the ratio "
    "stress over strain is the Young modulus of copper.")

W_B["2024-06-01:16-b"] = (
    "**Answer: 4.6 × 10⁻⁴ m — the printed working gives 4.61 × 10⁻⁴ m.** "
    "The cross-sectional area comes from the diameter: the radius is "
    "half the diameter, 0.56 ÷ 2 = 0.28, so the printed working of "
    "record forms A = π × (0.28 × 10⁻³)² and gives A = 2.46 × 10⁻⁷ m². "
    "The stress is the "
    "force divided by the area: 5.0 ÷ 2.46 × 10⁻⁷ = 2.03 × 10⁷ Pa. The "
    "Young modulus relates stress to strain, E = stress ÷ strain, so "
    "the strain is the stress divided by the modulus: 2.03 × 10⁷ ÷ 1.1 "
    "× 10¹¹ = 1.85 × 10⁻⁴. The strain is the extension divided by the "
    "original length, so the extension is the strain multiplied by the "
    "length: 1.85 × 10⁻⁴ × 2.5 = 4.6 × 10⁻⁴ m — the printed working of "
    "record, carrying the unrounded strain, gives 4.61 × 10⁻⁴ m. The "
    "extension is a fraction of a millimetre, which is why the marker "
    "and metre rule in part (a) are read carefully: the small strain "
    "1.85 × 10⁻⁴ multiplied by the 2.5 m length gives the answer.")

W_B["2024-06-01:17-a"] = (
    "**Answer: the vertical component is about 5 m s⁻¹ and the "
    "horizontal component about 4 m s⁻¹ — the printed working gives "
    "5.16 m s⁻¹ and 3.61 m s⁻¹.** The launch velocity of 6.3 m s⁻¹ at "
    "55° to the horizontal resolves into two perpendicular components: "
    "the vertical component is the speed multiplied by sin 55° and the "
    "horizontal component the speed multiplied by cos 55°. The printed "
    "working of record evaluates these trigonometric forms: 6.3 m s⁻¹ × "
    "sin 55° = 5.16 m s⁻¹ and 6.3 m s⁻¹ × cos 55° = 3.61 m s⁻¹. To one "
    "significant figure those are about 5 m s⁻¹ and about 4 m s⁻¹, so "
    "both show-that values are satisfied. The vertical component is the "
    "larger because 55° is steeper than the forty-five-degree angle at "
    "which the two components would be equal — the geometry of the "
    "printed "
    "diagram, with the 55° angle marked from the horizontal at the "
    "1.25 m release height, agrees with this resolution.")

W_B["2024-06-01:17-b"] = (
    "**Answer: about 3 m above the water — the printed working gives "
    "2.61 m.** At the top of the flight the vertical velocity is "
    "momentarily zero, so for the vertical motion v² = u² + 2as with u "
    "= the 5.16 m s⁻¹ vertical component and a = −g. The printed "
    "working of record squares the vertical component to 26.6 m² s⁻² "
    "and divides by 2 × 9.81 = 19.6 m s⁻²: 26.6 ÷ 19.6 = 1.36 m of "
    "additional height gained above the release point. The stone "
    "leaves the hand 1.25 m above the water, so the greatest height "
    "above the water is 1.36 + 1.25 = 2.61 m — the printed value of "
    "record. To one significant figure 2.61 m is about 3 m, so the "
    "show-that value is satisfied. The two contributions must not be "
    "confused: 1.36 m is the rise above the hand, and the 1.25 m "
    "release height has to be added to get the height above the water "
    "surface the question asks for.")

W_B["2024-06-01:17-c"] = (
    "**Answer: yes — the stone lands inside the tyre.** The horizontal "
    "distance travelled before the stone returns to water level decides "
    "it. The printed working of record finds the time of flight from "
    "the vertical motion — the stone starts 1.25 m up, falls back "
    "through that height and lands with a vertical component of 7.15 m "
    "s⁻¹ downward, giving a total flight time of t = 1.25 s. The "
    "horizontal velocity stays constant at 3.61 m s⁻¹, so the horizontal "
    "distance is 3.61 × 1.25 = 4.5 m — the printed working gives 4.51 "
    "m. The tyre's near edge is 3.9 m from the side of the water and "
    "its inside diameter is 0.8 m, so the far edge is 3.9 + 0.8 = 4.7 "
    "m away. The landing distance 4.5 m lies between 3.9 m and 4.7 m — "
    "the printed comparison of record runs 3.9 m < 4.5 m < 4.7 m — so "
    "the stone clears the near rim and drops inside the tyre before "
    "reaching the far rim. Deduction: the stone does land inside the "
    "tyre.")

W_B["2024-06-01:18-a"] = (
    "**Answer: P = 7.9 × 10⁵ N and Q = 6.1 × 10⁵ N.** Take moments "
    "about point X, where force P acts, so P has no moment there. The "
    "printed diagram, adjudicated eyes-on against the printed page of "
    "record, places the lorry force 4.2 × 10⁵ N at 35 m from X, the "
    "bridge weight 9.8 × 10⁵ N at its centre — 35 + 25 = 60 m from X — "
    "and force Q at the far column 60 + 60 = 120 m from X. The "
    "clockwise moments of the two downward loads are 4.2 × 10⁵ × 35 N m "
    "and 9.8 × 10⁵ × 60 N m — the printed working of record totals them "
    "as 7.35 × 10⁷ N m. In equilibrium this "
    "equals the anticlockwise moment of Q: Q × 120 = 7.35 × 10⁷, and "
    "the printed working of record gives Q = 6.12 × 10⁵ N, quoted as "
    "6.1 × 10⁵ N. Vertical equilibrium then gives P + Q = 4.2 × 10⁵ + "
    "9.8 × 10⁵, so P = 4.2 × 10⁵ + 9.8 × 10⁵ − 6.12 × 10⁵ = 7.88 × "
    "10⁵ N, quoted as 7.9 × 10⁵ N. Both answers carry units — without "
    "them the printed allocation is reduced.")

W_B["2024-06-01:18-b"] = (
    "**Answer: the lorry's moment about X grows as it moves away from "
    "X, so Q's balancing moment — and hence Q — must grow.** While the "
    "lorry advances across the bridge its distance from point X "
    "increases, so the moment about X due to the lorry's force "
    "increases, that force itself being unchanged. The bridge stays in "
    "equilibrium, so the sum of the clockwise and anticlockwise "
    "moments about X remains zero: the growing clockwise moment of the "
    "lorry must be matched by a growing anticlockwise moment from Q. "
    "The distance from X to Q is fixed at the full span of the bridge, "
    "so the only way for Q's moment to grow is for Q itself to "
    "increase. The same reasoning runs the other way about the far "
    "column: the lorry's distance from it shrinks, its moment there "
    "falls, P falls — and since the total upward force P + Q must "
    "still balance the unchanged total downward load, the drop in P is "
    "exactly matched by the rise in Q. Every step rides on the "
    "equilibrium condition: moments sum to zero about any point, and "
    "the vertical forces sum to zero.")

W_B["2024-06-01:19-a"] = (
    "**Answer: three forces — the force from the wire acting upwards "
    "along the wire toward the wheel, the weight acting vertically "
    "downwards, and the drag acting opposite to the motion.** The "
    "printed picture, adjudicated eyes-on against the printed page of "
    "record, shows the high point of the cable on the right and the "
    "low point on the left, with the person hanging from the wheel and "
    "accelerating down toward the low point; the free-body frame "
    "supplies a single dot for the person. The force from the wire is "
    "drawn to the left and upwards, along the wire toward the wheel — "
    "the person trails slightly, so the wire points up and back toward "
    "the high side. The weight is drawn vertically downwards, labelled "
    "W or mg. The viscous drag or air resistance is drawn opposing the "
    "motion, to the right and slightly upwards. The resultant of the "
    "three forces points down the cable toward the low point, which is "
    "what accelerates the person in that direction; no force from the "
    "cable acts on the person directly, because the cable acts on the "
    "wheel and the wheel acts on the person only through the wire.")

W_B["2024-06-01:19-b-i"] = (
    "**Answer: about 740 N — the printed working gives 741.6 N.** The "
    "printed diagram, adjudicated eyes-on against the printed page of "
    "record, shows the two 1200 N tensions acting on the wheel along "
    "the two directions of the cable, with 144° between them. Each "
    "tension makes the same angle with the line that bisects the "
    "144°: 144 ÷ 2 = 72°. The two equal tensions combine along that "
    "bisector, and the printed working of record evaluates the "
    "combination as R = 2 × 1200 N × cos 72°, with 2 × 1200 = 2400 N, "
    "giving R = 741.6 N — quoted as 742 N. To the precision the "
    "question asks for, 741.6 N is about 740 N, so the show-that value "
    "is satisfied. The force on the wheel from the cable is the "
    "resultant of the two pulls, and it points away from the cable's "
    "span along the bisector, toward the side opposite the 144° angle.")

W_B["2024-06-01:19-b-ii"] = (
    "**Answer: about 400 N by scaled vector diagram — the accepted "
    "range of record is 390 N to 410 N.** Choose a scale and draw the "
    "two forces as labelled arrows from a single point: the 800 N "
    "force from the wire as a straight line at least 8 cm long at the "
    "chosen scale, and the 742 N force from the cable at 150° to it, "
    "with all three arrowheads in the correct relative directions. "
    "Complete the vector triangle or parallelogram — at least two "
    "sides labelled — and draw the resultant from the starting point "
    "to the opposite corner; the resultant is the shortest side of the "
    "triangle. Measuring its length against the scale gives a "
    "resultant of about 400 N, and the range of record accepts 390 N "
    "to 410 N. The resultant is much smaller than either force because "
    "the two forces act at 150° — close to opposing each other — so "
    "most of each force cancels the other and only the small "
    "unbalanced remainder is left, pulling along the direction that "
    "closes the triangle.")

W_B["2024-06-01:19-c"] = (
    "**Answer: the potential energy lost becomes kinetic energy, the "
    "mass cancels from that transfer, and resistive losses are "
    "negligible.** A person descending from the high point loses "
    "gravitational potential energy mgΔh and gains kinetic energy ½mv² "
    "— most of the potential energy is transferred to kinetic energy. "
    "The mass m appears on both sides of that transfer and cancels, so "
    "the final speed satisfies v² = 2gΔh: the speed depends only on "
    "the vertical drop Δh and on g, which is constant — the printed "
    "form of record writes the speed as the square root of 2gΔh. Two "
    "people of different masses therefore arrive at the low point with "
    "speeds that are about the same, because the same height drop "
    "produces the same speed whatever the mass. The qualification the "
    "argument needs is that the work done against resistive forces — "
    "air drag and wheel friction — is negligible: if it were not, "
    "heavier people would lose a smaller fraction of their energy to "
    "drag and would arrive slightly faster, but the printed reasoning "
    "of record bases the answer on that negligible-resistance "
    "assumption.")
