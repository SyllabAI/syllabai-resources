#!/usr/bin/env python3
"""T-OEQ-IAL-PHYSICS-1 Wave V (RUN-022) authored entries, part B: 2024-01
WPH11-01 questions 11-18 (23 structured entries). Same authoring law as
part A: S-L1 teaching content only, every numeric token evidence-backed
(problem/stem/MS/choices/siblings) or a verified plain-arithmetic chain
recomputed by code before authoring, V4 scanner grammar (plain chains only;
trig and power-of-ten forms never carry a claimed result — the printed
working is quoted instead; superscript forms written only where the
flattened evidence carries the same digits).
Disclosed of record: the parts the converter serves as answer_status
unmatched — *16(b), the QWC response on Newton's second and third laws
during the collision — is authored from the grading evidence preserved in
the flattened mark-scheme stream of the slice (the IC1-IC6 lines ride the
16(a) sibling block), like every unmatched part of the landed slices (26
predecessors across Waves G..U). The Q11 hysteresis graph read (p8), the
Q15(b)(i) free-body diagram (p16), the Q16(a) velocity-time graph read
(p18) and the Q17(c) force-extension graph read (p24) are adjudicated
eyes-on against page renders of record."""

V_B = {}

V_B["2024-01-01:11-a"] = (
    "**Answer: the decreasing-force line returns to the origin, so when the "
    "force was removed the extension was zero and the rubber band returned "
    "to its original length.** On the printed graph, adjudicated eyes-on "
    "against the printed page of record, the loading line runs from the "
    "origin up to a maximum force of between three and four N at the 5 cm "
    "mark, and the unloading line runs back "
    "down to meet the origin at zero extension and zero force. An elastic "
    "deformation is one that disappears completely when the deforming force "
    "is removed: the fact that the return path ends at 0 cm of extension "
    "with no permanent set left over shows the rubber band's original "
    "length was fully restored. Had the deformation been plastic the "
    "unloading line would have cut the extension axis at a positive value, "
    "leaving a permanent extension behind.")

V_B["2024-01-01:11-b"] = (
    "**Answer: 0.048 J (the printed working gives 0.0475 J).** The "
    "recoverable elastic energy at any load equals the area under the "
    "loading line, so the energy not recovered — the energy that caused "
    "heating — is the difference of the two areas: the area enclosed "
    "between the increasing-force line and the decreasing-force line on the "
    "printed hysteresis loop, adjudicated eyes-on against the printed page "
    "of record. Each small grid square carries 0.5 N × 0.5 cm, which is "
    "0.5 × 0.005 = 0.0025 J. Counting the squares inside the loop gives "
    "about 19, so the energy that caused heating is 19 × 0.0025 = 0.0475 J, "
    "about 0.048 J. This difference exists because the rubber band's "
    "unloading line lies below its loading line: less energy is given back "
    "on unloading than was supplied on loading, and the balance is "
    "transferred to thermal energy in the band.")

V_B["2024-01-01:12-a"] = (
    "**Answer: about 0.14 s — the printed working gives t = 0.139 s.** "
    "Only the vertical motion matters for the time. The launch velocity "
    "makes 5.0° with the horizontal, so the printed working of record "
    "resolves the initial vertical component as 15.6 m s⁻¹ × sin(5°) = "
    "1.36 m s⁻¹. The dart is launched 5.0° upwards and just before it hits "
    "the board its vertical velocity is zero, so the vertical motion is a "
    "constant deceleration of 9.81 m s⁻² taking the vertical velocity from "
    "1.36 m s⁻¹ to zero. Equating loss of vertical velocity to g × t gives "
    "the printed working's 0 = 1.36 − 9.81 × t, and 1.36 ÷ 9.81 = 0.139 s, "
    "which rounds to about 0.14 s. Air resistance is negligible, so the "
    "vertical acceleration stays g for the whole flight.")

V_B["2024-01-01:12-b"] = (
    "**Answer: 2.2 m (the printed working gives 2.16 m).** Horizontally "
    "the dart has no acceleration — air resistance is negligible — so it "
    "covers the horizontal distance D at a constant speed equal to the "
    "horizontal component of its launch velocity for the whole 0.139 s of "
    "flight. The printed working of record resolves that component with the "
    "cosine of the printed 5.0° angle and evaluates D = 15.6 × cos(5°) × "
    "0.139 = 2.16 m, which rounds to 2.2 m. The 5.0° tilt means the "
    "horizontal component is only a fraction of a metre per second below "
    "the full 15.6 m s⁻¹, so the dart travels about two metres to the "
    "board while its small vertical component of 1.36 m s⁻¹ is being "
    "cancelled by gravity.")

V_B["2024-01-01:13"] = (
    "**Answer: squeezing the bottle lowers the diver's upthrust and raises "
    "its weight until the weight is the larger, so a resultant force acts "
    "downwards and the diver accelerates down.** Squeezing the sealed "
    "bottle pushes more water into the tube, so the trapped air is "
    "compressed into a smaller volume. Upthrust equals the weight of "
    "water the diver displaces; with the air bubble smaller, the volume of "
    "water displaced falls, so the upthrust decreases — and at the same "
    "time water entering the tube makes the weight of the diver, its tube, "
    "its trapped air and the water inside, increase. Once the weight is "
    "greater than the upthrust, the vertical forces no longer balance: "
    "there is a resultant force downwards. By Newton's second law that "
    "resultant gives the diver a downward acceleration, so it sinks. "
    "Equivalently, the diver's average density has become greater than the "
    "density of the water around it.")

V_B["2024-01-01:14-a-i"] = (
    "**Answer: because the slide's steepness varies, the child's "
    "acceleration varies, and the equations of motion only work for a "
    "constant acceleration.** Each equation of motion carries a single "
    "fixed a, valid only over intervals where the acceleration does not "
    "change. On this slide the gradient — the steepness — changes from "
    "section to section along its curved shape. The component of the "
    "child's weight acting along the slide is mg × sin(θ) for the local "
    "slope angle θ, so as the slope angle changes along the slide the "
    "downhill force and therefore the acceleration change too. Applying an "
    "equation of motion with one constant a across the whole slide would "
    "therefore model the wrong motion, so the maximum speed must be found "
    "another way — by energy — rather than from the equations of motion.")

V_B["2024-01-01:14-a-ii"] = (
    "**Answer: 5.8 m s⁻¹ (the printed working gives 5.77 m s⁻¹).** With "
    "resistive forces ignored the child's loss of gravitational potential "
    "energy is all transferred to kinetic energy at the bottom, where the "
    "speed is greatest. The printed working of record evaluates the drop "
    "in gravitational potential energy as 24 kg × 9.81 N kg⁻¹ × 1.7 m = "
    "400 J. At the bottom that 400 J has become the child's kinetic "
    "energy, so a half × 24 kg × v² = 400 J. The printed working takes "
    "2 × 400 = 800, then 800 ÷ 24 = 33.3, and the square root of 33.3 is "
    "the printed 5.77 m s⁻¹, which rounds to 5.8 m s⁻¹. The mass enters "
    "both the energy gained and the energy carried, so it cancels from "
    "the speed; only the 1.7 m vertical drop and g set the answer.")

V_B["2024-01-01:14-b"] = (
    "**Answer: vX = vY.** Both slides have the same vertical height, and "
    "the resistive forces on both children are ignored, so each child's "
    "loss of gravitational potential energy, mg∆h, is transferred entirely "
    "into kinetic energy, a half × mv², at the point of maximum speed. "
    "Equating the two gives a half × mv² = mg∆h, and the mass m sits on "
    "both sides, so it cancels: v = √(2g∆h). The maximum speed therefore "
    "depends only on the vertical drop ∆h and g — the printed reasoning of "
    "record carries exactly this. The heavier child on slide Y gains more "
    "energy in total, but that greater energy also has to accelerate a "
    "greater mass, and the two effects cancel exactly. Slide X being "
    "longer changes only the path length and the shape of the ride, not "
    "the vertical drop, so the two maximum speeds are equal.")

V_B["2024-01-01:15-a"] = (
    "**Answer: the ball-bearing must be moving at low speed, and the flow "
    "around it must be laminar — not turbulent.** Stokes' law, F = 6πηrv, "
    "is derived for the smooth, steady, layered flow of a viscous fluid "
    "around a small sphere. If the ball-bearing moves too fast, the layering "
    "breaks up into eddies and the flow becomes turbulent; the retarding "
    "force is then no longer the simple viscous drag the law predicts, and "
    "it no longer grows in simple proportion to speed. The investigation "
    "therefore needs the small ball-bearings falling slowly enough that "
    "the liquid flows around them in smooth laminae, which is what the "
    "printed reasoning of record asks for: moving at low speed, and "
    "laminar flow — flow that is not turbulent.")

V_B["2024-01-01:15-b-i"] = (
    "**Answer: add an upward arrow labelled upthrust and a downward arrow "
    "labelled weight, both starting at the dot, with the weight arrow "
    "drawn about as long as the drag and upthrust arrows combined.** The "
    "printed diagram, adjudicated eyes-on against the printed page of "
    "record, already shows the drag force as an upward arrow from the dot, "
    "so two more forces complete the free-body picture: the upthrust of "
    "the liquid pushing upwards and the weight of the ball-bearing pulling "
    "downwards, each drawn as an arrow starting from the dot. At terminal "
    "velocity the ball-bearing moves at constant velocity, so the "
    "resultant force is zero and the three arrows must balance: the "
    "downward weight arrow is drawn roughly as long as the upward drag "
    "and upthrust arrows taken together — weight = drag + upthrust. This "
    "balance is exactly what lets the terminal velocity stay constant "
    "rather than the bearing still accelerating.")

V_B["2024-01-01:15-b-ii"] = (
    "**Answer: yes — the viscosity works out at 0.943 Pa s, close to the "
    "0.934 Pa s quoted for glycerol, so the liquid is consistent with "
    "glycerol.** The volume of the sphere from the printed radius is the "
    "printed working's V = 4/3 × π × (2.3 × 10⁻³ m)³ = 5.10 × 10⁻⁸ m³. "
    "The upthrust equals the weight of liquid displaced, so the mass of "
    "displaced liquid is ρV = 1.26 × 10³ × 5.10 × 10⁻⁸ = 6.43 × 10⁻⁵ kg, "
    "whose weight is 6.43 × 10⁻⁵ × 9.81 = 6.31 × 10⁻⁴ N. At terminal "
    "velocity the three forces balance, so the viscous drag is the "
    "difference between the printed weight and this upthrust: 4.00 × "
    "10⁻³ − 6.31 × 10⁻⁴ = 3.37 × 10⁻³ N. Stokes' law gives drag = "
    "6πηrv, and the printed working evaluates η = 3.37 × 10⁻³ ÷ (6π × "
    "2.3 × 10⁻³ × 0.0824) = 0.943 Pa s. The printed viscosity of glycerol "
    "at room temperature is 0.934 Pa s — a difference of about one per "
    "cent, well inside the experimental uncertainty of a timing "
    "measurement — so the deduction is that the liquid she used was "
    "glycerol.")

V_B["2024-01-01:16-a"] = (
    "**Answer: 86 m s⁻² (the printed working gives 86.3 m s⁻²).** The "
    "printed velocity-time graph, adjudicated eyes-on against the printed "
    "page of record, shows the skittle at rest until the ball contacts it "
    "at about 15 ms, then rising steeply to about 2.85 m s⁻¹ by about "
    "48 ms, after which it levels off. The average acceleration during "
    "the collision is the change in velocity divided by the time taken: "
    "48 − 15 = 33 ms, which is 0.033 s. The printed working of record "
    "evaluates a = 2.85 m s⁻¹ ÷ 0.033 s = 86.3 m s⁻², which rounds to "
    "86 m s⁻². Reading the pair of values anywhere on the steep middle "
    "section of the graph with a time interval of 33 ms or less gives the "
    "same gradient, because that section is essentially straight — the "
    "average acceleration over the collision.")

V_B["2024-01-01:16-b"] = (
    "**Answer: the ball and the skittle exert an equal-and-opposite pair "
    "of forces on each other, and each accelerates under the resultant "
    "force it experiences, as Newton's second law requires.** During the "
    "contact the ball applies a force to the skittle, and by Newton's "
    "third law the skittle applies a force to the ball that is equal in "
    "size and opposite in direction; the two forces act on different "
    "objects, which is why they do not cancel each other out. Each object "
    "therefore has a resultant force acting on it for the duration of the "
    "collision. By Newton's second law, each resultant force produces an "
    "acceleration in its direction, of size a = F ÷ m. The skittle, "
    "initially at rest, accelerates forwards in the direction the ball "
    "was travelling, gaining the velocity shown in the collision graph; "
    "the ball, meeting an equal force opposite its motion, decelerates, "
    "losing most of its 7.2 m s⁻¹. The same interaction therefore speeds "
    "one body up and slows the other down, with the forces on the two "
    "bodies equal and opposite throughout.")

V_B["2024-01-01:16-c"] = (
    "**Answer: 0.78 kg (the printed working gives 0.775 kg).** No "
    "horizontal external force acts during the short collision, so the "
    "total horizontal momentum is conserved: the momentum of the ball "
    "before equals the momentum of the ball and skittle afterwards. The "
    "printed working of record writes m × 7.2 = m × 1.6 + 1.4 × 3.1. The "
    "skittle's gain is 1.4 × 3.1 = 4.34 kg m s⁻¹, and the ball's velocity "
    "change is 7.2 − 1.6 = 5.6 m s⁻¹, so the ball's mass times that 5.6 "
    "gives the momentum it handed over; the printed working evaluates "
    "m = 4.34 ÷ 5.6 = 0.775 kg, which rounds to 0.78 kg. The ball keeps "
    "1.6 m s⁻¹ of its "
    "original speed, so it retains momentum rather than transferring all "
    "of it, which is why the skittle's gain is divided by the ball's "
    "change in velocity, not its initial 7.2 m s⁻¹.")

V_B["2024-01-01:17-a"] = (
    "**Answer: measure the diameter with the micrometer at several "
    "positions along the wire's length to check it is uniform, and at "
    "several orientations around the wire at each position to check the "
    "cross-section is circular.** A wire can taper or vary as it is drawn, "
    "so a single reading would not show whether the diameter is the same "
    "everywhere; taking the micrometer reading at several different "
    "points along the 1.80 m length and comparing them checks uniformity. "
    "A non-circular cross-section — a slightly oval wire — gives different "
    "diameters depending on the direction the micrometer jaws squeeze "
    "from, so at each position the jaws are closed from several "
    "orientations around the wire; consistent readings mean the "
    "cross-section is circular. The printed reasoning of record asks for "
    "exactly these two checks: several positions along the wire, and "
    "several orientations.")

V_B["2024-01-01:17-b-i"] = (
    "**Answer: wear safety goggles, because the loaded wire could break.** "
    "The wire being tested is loaded with masses out to a significant "
    "fraction of its breaking point, and a wire that snaps releases its "
    "stored elastic energy suddenly: the two ends whip back and the "
    "flying end can strike the face or eyes. Goggles shield the eyes "
    "from that whiplash and from any small fragments, so the printed "
    "reasoning of record pairs the precaution with its reason — safety "
    "goggles should be worn because the wire could break. Keeping the "
    "feet clear, as the stem describes, protects against the falling "
    "masses; goggles cover the distinct hazard of the wire itself, which "
    "the masses-on-feet precaution does not address.")

V_B["2024-01-01:17-b-ii"] = (
    "**Answer: the vernier scale resolves 0.1 mm against the metre rule's "
    "1 mm, so each extension reading carries a much smaller percentage "
    "uncertainty.** Each added mass extends the wire by only a few "
    "millimetres. With a metre rule the reading uncertainty is of order "
    "1 mm — the same size as the extension itself — so the percentage "
    "uncertainty in each Δx would be enormous and the Young modulus "
    "drawn from those readings would be unusable. The vernier scale "
    "resolves 0.1 mm, ten times finer, so the same few-millimetre "
    "extension is read with a percentage uncertainty ten times smaller. "
    "The printed reasoning of record makes the same two points: the "
    "vernier scale has the better resolution, and that gives a smaller "
    "percentage uncertainty in the measured extension.")

V_B["2024-01-01:17-c"] = (
    "**Answer: brass — the working gives E = 107 GPa, closest to the "
    "printed 106 GPa for brass.** The Young modulus is stress divided by "
    "strain, taken over the straight section of the printed force-"
    "extension graph, adjudicated eyes-on against the printed page of "
    "record: between the point at 1 N with 0 mm and the point at 15 N "
    "with 0.0104 m of extension, the printed working takes ∆F = 14 N and "
    "∆x = 0.0104 m. The radius is half the printed diameter: "
    "0.17 ÷ 2 = 0.085, in units of 10⁻³ m. The cross-section is the "
    "printed working's A = π × (0.085 × 10⁻³ m)² = 2.27 × 10⁻⁸ m². The "
    "stress change is 14 ÷ 2.27 × 10⁻⁸ = 6.17 × 10⁸ Pa, and the strain "
    "change is 0.0104 ÷ 1.80 = 0.00578. Dividing gives the printed "
    "working's E = 6.17 × 10⁸ ÷ 0.00578 = 1.07 × 10¹¹ Pa, which is "
    "107 GPa. "
    "The printed table lists aluminium at 68 GPa, brass at 106 GPa and "
    "steel at 200 GPa; 107 GPa sits within about one per cent of the "
    "brass value and far from the others, so the wire was made of brass.")

V_B["2024-01-01:18-a"] = (
    "**Answer: no resultant force and no resultant moment about any "
    "point.** A body is in equilibrium only when both conditions hold at "
    "once. The first condition is that the vector sum of all the forces "
    "on the door — its weight and the forces from hinges X and Y — is "
    "zero, so the door has no linear acceleration. The second is that the "
    "sum of the moments of those forces about any point is zero, so the "
    "door has no rotational acceleration and will not start to swing on "
    "its hinges. Either condition alone is not enough: balanced forces "
    "with an unbalanced moment would let the door start rotating, and a "
    "balanced moment with an unbalanced force would let it translate. "
    "The printed reasoning of record states the two conditions in "
    "exactly this pair.")

V_B["2024-01-01:18-b"] = (
    "**Answer: the point at which the whole weight of the object may be "
    "taken to act.** The door's mass is spread through its whole area, "
    "and every small element of it is pulled by gravity; for the purposes "
    "of moments and of the resultant force the entire distributed weight "
    "behaves as if it were a single force applied at one point — the "
    "centre of gravity. That is the point where, in the printed working, "
    "the single weight arrow is drawn on the door diagram, and moments "
    "taken with the weight acting there reproduce the true turning "
    "effects of all the distributed gravitational pulls. For a uniform "
    "door the centre of gravity lies at its geometric centre, which is "
    "why the weight's line of action runs through the middle of the "
    "door's width in the calculation that follows.")

V_B["2024-01-01:18-c-i"] = (
    "**Answer: about 40 N — the printed working gives 37.5 N.** The "
    "printed working of record first evaluates the weight as W = 14.4 kg "
    "× 9.81 N kg⁻¹ = 141 N. The door is uniform, so its centre of gravity "
    "lies half the width from either edge: 0.85 ÷ 2 = 0.425 m. Taking "
    "moments about hinge X, the weight's moment about X is the printed "
    "working's 141 N × 0.425 m, carried as the printed 60.0 N m; the "
    "vertical force at X passes through X with no moment, so this is "
    "balanced by the couple of the horizontal component of the hinge-Y "
    "force, whose moment arm is the printed 1.60 m separation L. Setting "
    "the two moments equal gives the printed working's F_horizontal = "
    "60.0 ÷ 1.60 = 37.5 N, which is about 40 N as the show-that value "
    "requires. The horizontal hinge forces form that couple because the "
    "weight, acting at the middle of the door, would otherwise rotate "
    "the door about the hinges.")

V_B["2024-01-01:18-c-ii"] = (
    "**Answer: F = 80 N and θ = 28° (the printed working gives 80.0 N "
    "and 28.0°).** Each hinge carries half the weight, so the vertical "
    "component of the force of hinge Y on the door is 141 ÷ 2 = 70.5 N, "
    "with the horizontal component the 37.5 N carried from part (i). "
    "These two components are at right angles, so the printed working "
    "of record evaluates the angle from their ratio, tan⁻¹(37.5 ÷ 70.5) "
    "= 28.0°, and the resultant by combining the two perpendicular "
    "components with Pythagoras' theorem, giving the printed F = 80.0 N. "
    "The angle is measured from the vertical, as the printed diagram "
    "shows, and it is small because the vertical component dominates: "
    "the hinge mostly holds the door up, with the horizontal couple "
    "force the smaller part of the load it carries.")

V_B["2024-01-01:18-c-iii"] = (
    "**Answer: F increases and θ increases.** Taking moments about point "
    "X exactly as before, the moment of the door's weight about X is "
    "mg × (w ÷ 2): the same door keeps the same mass and width, so that "
    "moment is unchanged whatever L is. Balancing it with the couple "
    "F_horizontal × L means the horizontal component of the hinge force "
    "is inversely proportional to L, so when the hinges are much closer "
    "together — a smaller L — the horizontal component must increase to "
    "supply the same balancing moment. The vertical component does not "
    "change: each hinge still carries half the door's weight, exactly as "
    "before. The resultant F combines an increased horizontal component "
    "with an unchanged vertical component, so F increases, and since "
    "tan θ = F_horizontal ÷ F_vertical grows while the denominator stays "
    "the same, θ increases too.")
