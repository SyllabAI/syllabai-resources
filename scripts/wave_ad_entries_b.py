#!/usr/bin/env python3
"""T-OEQ-IAL-PHYSICS-1 Wave AD (RUN-030) authored entries, part B: the
specimen slice WPH11/01 questions 11-19 (22 structured entries). Same
authoring law as part A: S-L1 teaching content only; every numeric token
evidence-backed (problem/stem/MS/choices/siblings) or a verified
plain-arithmetic chain recomputed by code before authoring
(scripts/wave_ad_chain_check.py); V4 scanner grammar applied (plain chains
only; trig, root, pi and power-of-ten forms never carry a claimed result —
the printed working is quoted instead).
Disclosed of record: the 17(b)(i) fall-height reading (Δh = 0.19 m + 0.06 m
of record; the printed 0.300 m is the base-to-release span, eyes-on
adjudicated against the page render of record, PDF page 16) and the
14(b) moment arm (the printed example measurement 1.3 cm is the horizontal
perpendicular distance from O to the vertical line of action of the weight,
whose order of magnitude the render of record corroborates).
"""

AD_B = {}

AD_B["specimen-01:11"] = (
    "**Answer: measure the wire's diameter, plot a graph of applied weight "
    "against extension, and take the gradient of the linear region; the "
    "Young modulus is gradient × original length ÷ cross-sectional area "
    "with the area from πd²/4.** The additional measurement the student "
    "must take is the diameter of the wire (with a micrometer screw "
    "gauge), because the cross-sectional area A of the wire follows from "
    "it as A = πd²/4. The graphical method: hang each known slotted weight "
    "in turn, read the marker position from the metre rule, and compute "
    "the extension; plot the applied weight on the y-axis against the "
    "extension on the x-axis; the linear (Hooke's-law) region of the plot "
    "is a straight line whose gradient is the stiffness of the wire. The "
    "Young modulus is then E = gradient × L ÷ A, using the original length "
    "L measured at the start. An equivalent route is to convert each "
    "reading first — stress = force ÷ area and strain = extension ÷ "
    "original length — and plot stress against strain, whose linear-region "
    "gradient is E directly; both routes rest on the same diameter "
    "measurement."
)

AD_B["specimen-01:12-a"] = (
    "**Answer: the released spring pushes the two trolleys apart through "
    "an equal-and-opposite force pair.** When the peg is tapped, the "
    "compressed spring inside trolley A is released and extends, applying "
    "a force to trolley B and pushing it forwards. By Newton's third law, "
    "trolley B applies an equal and opposite force back on trolley A "
    "(the spring pushes B one way and B pushes A the other way with a "
    "force of the same size). Neither trolley is anchored, so each "
    "accelerates away from the other under the force it receives: the two "
    "trolleys move apart."
)

AD_B["specimen-01:12-b"] = (
    "**Answer: trolley A — the lighter trolley — moves off with the "
    "greater speed.** The spring push is an internal interaction of the "
    "two-trolley system: the total momentum before release is 0, and on "
    "the smooth track no external horizontal force acts, so the total "
    "momentum after the trolleys separate must still be 0. The momenta are "
    "therefore equal in size and opposite in direction, and with the "
    "printed masses: 0.1 × vA − 0.2 × vB = 0, so 0.1 × vA = 0.2 × vB and "
    "vA = 2vB. Trolley A moves off at twice the speed of trolley B. In "
    "words: equal and opposite momenta mean the smaller mass must carry "
    "the larger speed, so the 0.1 kg trolley A is the faster one."
)

AD_B["specimen-01:13"] = (
    "**Answer: about 2.9 s.** Each ball leaves the child's hands at "
    "20 m s−1 and lands back at the same height it was thrown from, so "
    "each ball's whole flight follows from its vertical launch component. "
    "The printed working of record gives, for the first ball (thrown at "
    "75° to the horizontal), 0 = (20 m s−1 × sin 75°) t1 + ½ g t1² with the "
    "flight time t1 = 3.94 s; and for the second ball (thrown at 15°), "
    "0 = (20 m s−1 × sin 15°) t2 + ½ g t2² with the flight time t2 = 1.06 s "
    "(g the gravitational field strength). The wait between the throws is "
    "the difference of the two flight times: 3.94 s − 1.06 s = 2.88 s, "
    "quoted as 2.9 s. The steep 75° throw spends much longer in the air "
    "because its vertical component is large, so child P must launch the "
    "shallow 15° throw about 2.9 s later for both to arrive at child Q "
    "together."
)

AD_B["specimen-01:14-a"] = (
    "**Answer: the centre of gravity of a body is the single point through "
    "which its whole weight appears to act.** However the body is "
    "oriented, the combined effect of all the individual gravitational "
    "pulls on its parts is the same as a single force — the weight — "
    "acting at that one point. For the triangle it is the marked point "
    "inside the shape from which the weight's line of action can be taken "
    "to hang."
)

AD_B["specimen-01:14-b"] = (
    "**Answer: about 0.023 N m.** The weight acts vertically through the "
    "marked centre of gravity, so the moment arm about O is the "
    "perpendicular distance from O to that vertical line — the short "
    "horizontal distance, since the line of action is vertical. Measured "
    "on the printed full-size diagram the distance is about 1.3 cm "
    "(0.013 m; any measurement close to that is acceptable). The weight of "
    "the triangle follows from the printed working of record: "
    "0.180 kg × 9.81 N kg−1 = 1.77 N. The moment of the weight about O is "
    "force × perpendicular distance, and the printed working gives "
    "1.77 N × 0.013 m = 0.023 N m."
)

AD_B["specimen-01:14-c"] = (
    "**Answer: it turns until its centre of gravity hangs exactly below O, "
    "and in that orientation the base is not horizontal.** Suspended from "
    "the thread at O, the triangle is free to rotate about O, and it "
    "settles only where the weight produces no moment about O — that is, "
    "with the centre of gravity vertically below O (the perpendicular "
    "distance of the weight's line of action from O is then zero, so there "
    "is no longer any moment to turn it further). The base would be "
    "horizontal only if that no-moment orientation kept the base level; "
    "but the marked centre of gravity does not sit symmetrically above the "
    "base (the triangle is open at one corner, and the marked point lies "
    "off the line that would make the base level), so the orientation that "
    "puts the centre of gravity below O tilts the base away from the "
    "horizontal, and the triangle rests there."
)

AD_B["specimen-01:15-a"] = (
    "**Answer: about 1.9 × 10⁵ N, directed 24° away from the direction of "
    "the 1.2 × 10⁵ N force (that is 31° from the 9.5 × 10⁴ N force).** "
    "Draw a scale vector triangle: one side is the 1.2 × 10⁵ N force "
    "drawn along the ship's direction of motion, the second side is the "
    "9.5 × 10⁴ N force drawn at the printed 55° to it, each side labelled "
    "with its magnitude and direction; the resultant closes the triangle "
    "from the tail of the first force to the head of the second. Measured "
    "off the completed diagram, the resultant has magnitude 1.9 × 10⁵ N "
    "and makes 24° with the 1.2 × 10⁵ N force — equivalently 31° with the "
    "9.5 × 10⁴ N force, the two angles adding up to the 55° between the "
    "two tugs' pulls. The resultant points close to the direction of "
    "motion because the larger 1.2 × 10⁵ N force dominates the pair."
)

AD_B["specimen-01:15-b-i"] = (
    "**Answer: 4.8 × 10⁵ W.** The rate at which work is done by a force "
    "pushing along the motion is the force times the velocity, P = Fv. "
    "The 1.2 × 10⁵ N tug acts along the ship's direction of motion and the "
    "ship moves at 4.00 m s−1, so the printed working of record gives "
    "1.2 × 10⁵ N × 4.00 m s−1 = 4.8 × 10⁵ W — the tug delivers power at "
    "the rate of 4.8 × 10⁵ W to the ship."
)

AD_B["specimen-01:15-b-ii"] = (
    "**Answer: 0.25, about 25 per cent.** The efficiency is the useful "
    "power output divided by the total power input. The useful output "
    "pushing the ship is the 4.8 × 10⁵ W found in (b)(i); the input is "
    "the two engines together, 2 × 950 kW = 1900 kW of total supplied "
    "power. The printed working of record gives 4.8 × 10⁵ W ÷ "
    "(2 × 950 × 10³ W) = 0.25, so about a quarter of the engines' power "
    "reaches the ship as useful pushing power: an efficiency of 0.25, or "
    "25 per cent."
)

AD_B["specimen-01:16-a"] = (
    "**Answer: the ball rises decelerating steadily, stops at t1, falls "
    "back speeding up steadily, bounces at t2 and rises again to its "
    "highest point at t3.** While the ball is in the air the only force on "
    "it is its weight (resistive forces negligible), so it always has the "
    "same constant negative (downward) acceleration of −9.81 m s−2. From "
    "the throw to t1 it moves upwards with velocity v1, slowing steadily; "
    "at t1 it reaches its maximum height, where it is momentarily at rest "
    "and changes direction. From t1 to t2 the ball falls, speeding up "
    "steadily at the same rate. At t2 it hits the ground and bounces — its "
    "velocity reverses to the upward v3. From t2 to t3 it moves upwards "
    "again, slowing steadily until it comes to rest at its new maximum "
    "height at t3; the heights of the ball at t1 and at t3 are the same."
)

AD_B["specimen-01:16-b"] = (
    "**Answer: one straight horizontal line at −9.81 m s−2 for the whole "
    "time from 0 to t3.** With resistive forces negligible, the only force "
    "on the ball while it is in the air is its weight, so the acceleration "
    "is constant and downward for the entire motion — rising, falling and "
    "the bounce aside. On the acceleration-time axes this is a single "
    "straight, horizontal line drawn at −9.81 m s−2 (a value of −9.8 or "
    "−10 is equally acceptable), constant from time 0 to time t3; the "
    "question says to ignore any temporary change in acceleration during "
    "the impact with the ground, so no spike is drawn at t2."
)

AD_B["specimen-01:17-a"] = (
    "**Answer: the disc's weight works out at 26.3 N — about 26 N.** The "
    "disc is a cylinder of diameter 0.12 m (radius 0.06 m) and thickness "
    "0.03 m. Its volume is V = πr²h, and the printed working of record "
    "gives V = π × (0.06 m)² × 0.03 m = 3.39 × 10−4 m³. Its mass follows "
    "from the density, m = ρV = 7900 kg m−3 × 3.39 × 10−4 m³ = 2.68 kg. "
    "Its weight is then W = mg = 2.68 kg × 9.81 N kg−1 = 26.3 N, which is "
    "about 26 N as required."
)

AD_B["specimen-01:17-b-i"] = (
    "**Answer: about 6.6 J.** The change in gravitational potential energy "
    "is Egrav = mgΔh over the whole fall of the disc. The printed 0.300 m "
    "is the height of the release position above the base line on which "
    "the 0.110 m spring stands, so the disc first falls 0.300 m − 0.110 m "
    "= 0.19 m to reach the top of the uncompressed spring and then travels "
    "a further 0.060 m as the spring compresses to its maximum: the total "
    "fall is Δh = 0.19 m + 0.06 m. The printed working of record gives "
    "Egrav = 26.3 N × (0.19 m + 0.06 m) = 6.58 J, quoted as 6.6 J."
)

AD_B["specimen-01:17-b-ii"] = (
    "**Answer: about 220 N.** At maximum compression all the gravitational "
    "potential energy the disc has lost has been stored as elastic energy "
    "in the spring. As the spring compresses, its force rises linearly "
    "from zero to the maximum F, so the energy stored is the area under "
    "the force-compression line: ΔEel = ½ F Δx. Setting the stored energy "
    "equal to the 6.58 J lost, the printed working of record gives "
    "6.58 J = ½ F × 0.06 m and F = 219.3 N, quoted as 220 N — the maximum "
    "force the disc exerts on the spring at maximum compression."
)

AD_B["specimen-01:17-b-iii"] = (
    "**Answer: about 3700 N m−1.** The stiffness (spring constant) k is "
    "the force per unit extension of the spring, F = kΔx, so k = F ÷ Δx. "
    "Taking the maximum force from (b)(ii), the printed working of record "
    "gives 220 = k × 0.06 m and k = 3667 N m−1; as a check, "
    "220 N ÷ 0.060 m = 3667 N m−1. Quoted to the precision the question "
    "expects, the stiffness of the spring is about 3700 N m−1."
)

AD_B["specimen-01:18-a"] = (
    "**Answer: Kevlar is both stiffer and stronger than nylon.** From the "
    "stress-strain graphs, Kevlar's line is much steeper than nylon's: "
    "Kevlar has the greater Young modulus, so it is stiffer, and under the "
    "same load the extension (strain) of a Kevlar cable is much smaller "
    "than that of a nylon cable — the cable stretches far less when "
    "pulling the same heavy load. Kevlar's graph also reaches a higher "
    "breaking stress than nylon's: Kevlar is stronger, so a Kevlar cable "
    "carries heavier loads before it snaps. Two advantages of record: the "
    "much smaller extension under the same load (greater stiffness), and "
    "the higher breaking stress (greater strength)."
)

AD_B["specimen-01:18-b-i"] = (
    "**Answer: Kevlar is more suitable for the outer casing.** Kevlar has "
    "the greater breaking stress, so a thinner Kevlar casing provides the "
    "same stress and strength as a thicker casing made of steel — the "
    "strength per unit mass of material is far higher. And for the same "
    "casing thickness, Kevlar's much lower density (1400 kg m−3 against "
    "7800 kg m−3 for steel) makes the weight of the cable much less, which "
    "matters because the cable must be light enough to lift out of the "
    "water. So the casing can be either thinner for the same strength or "
    "much lighter at the same thickness: Kevlar is more suitable than "
    "steel for the outer casing of the communications cable."
)

AD_B["specimen-01:18-b-ii"] = (
    "**Answer: about 31 N.** The apparent weight in the seawater is the "
    "true weight minus the upthrust. The weight of the sample is its "
    "density × volume × g (ρK V g) and the upthrust equals the weight of "
    "displaced seawater (ρw V g). The printed working of record gives "
    "(1400 kg m−3 × 8.5 × 10−3 m³ × 9.81 N kg−1) − (1030 kg m−3 × 8.5 × "
    "10−3 m³ × 9.81 N kg−1) = 30.9 N, quoted as 31 N — the Kevlar sample's "
    "apparent weight in seawater."
)

AD_B["specimen-01:19-a"] = (
    "**Answer: two forces only — the weight and the tension.** The "
    "free-body diagram of the accelerating yo-yo shows its weight W (or "
    "mg) as an arrow pointing vertically downwards from the yo-yo's "
    "centre, and the tension T as an arrow acting along the string, at the "
    "angle θ to the vertical, towards the child's hand. Air resistance is "
    "negligible, so no third force is drawn; the string is inclined "
    "because the resultant of exactly these two forces is the horizontal "
    "force that accelerates the yo-yo with the train."
)

AD_B["specimen-01:19-b"] = (
    "**Answer: about 1.4 m s−2.** Resolve for the yo-yo: vertically there "
    "is no acceleration, so T cos θ = mg; horizontally the resultant "
    "accelerates the yo-yo with the train, so T sin θ = ma. Dividing the "
    "horizontal equation by the vertical one eliminates T and the mass: "
    "tan θ = a ÷ g. With θ = 8.0° and g = 9.81 N kg−1, the printed working "
    "of record gives a = 1.38 m s−2, quoted as 1.4 m s−2 — the mass "
    "0.050 kg cancels, so the acceleration depends only on the angle."
)

AD_B["specimen-01:19-c"] = (
    "**Answer: no to both — while the train accelerates the string can be "
    "neither completely vertical nor completely horizontal.** This is a "
    "quality-of-written-communication question: the marks reward a "
    "coherent and logically structured answer, with linkages between the "
    "points and fully sustained lines of reasoning, so the argument should "
    "build step by step. For the yo-yo to accelerate along with the train "
    "there must be a horizontal resultant force acting on it, and the only "
    "horizontal force available is the horizontal component of the "
    "string's tension; a completely vertical string provides no horizontal "
    "component at all, so the string could never hang completely vertical "
    "while the train accelerates — with no horizontal force the yo-yo "
    "could not share the train's acceleration and would trail behind. The "
    "yo-yo also has weight, so there must always be a vertical force "
    "supporting it, and that vertical force is the vertical component of "
    "the tension; a completely horizontal string provides no vertical "
    "component at all, so the string could never become completely "
    "horizontal — with no vertical component there would be nothing to "
    "balance the yo-yo's weight. The string therefore always sits at an "
    "angle strictly between vertical and horizontal: as the acceleration "
    "grows, tan θ = a ÷ g shows the angle moving towards horizontal, but "
    "it can reach neither extreme."
)
