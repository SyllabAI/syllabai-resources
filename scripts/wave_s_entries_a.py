#!/usr/bin/env python3
"""T-OEQ-IAL-PHYSICS-1 Wave S (RUN-019) authored entries, part A: 2023-01
WPH11-01 questions 1-12 (13 entries: 10 MCQ + 3 structured). S-L1 teaching
content only; every numeric token evidence-backed (problem/stem/MS/choices/
siblings) or a verified arithmetic chain recomputed by code before
authoring, in the established Wave-G..R authoring style, with the V4
scanner grammar applied (plain two-operand chains only; multi-factor
example-calculations paraphrased so quoted MS forms never carry a claim;
powers of ten quoted only in the MS-printed forms; fraction/graph option
shapes spelled where the served stem flattens them; no bare approx-equals
claims). Disclosed of record: the fraction option rows of Q3, Q5 and Q8
are discussed via the printed fraction shapes adjudicated eyes-on against
page renders of record (QP pages 3, 4, 7 at 110 dpi from the QP PDF of
record), and the vector-diagram option row of Q6 and the graph option row
of Q7 likewise (QP pages 5, 6, with the Q6 C/D arrow senses resolved on
zoomed crops)."""

S_A = {}

S_A["2023-01-01:1"] = (
    "**Answer: C, power.** Power is the rate at which energy is "
    "transferred, energy divided by time, and neither energy nor time "
    "carries a direction of its own — the quotient is a pure magnitude, "
    "so power is a scalar. A is wrong because displacement is the vector "
    "from the start point to the finish point: it names both how far the "
    "object has moved and which way, so it is a vector. B is wrong "
    "because the moment of a force is a turning effect — a force "
    "multiplied by a perpendicular distance about a stated axis — and it "
    "has both a magnitude and a directed sense, clockwise or "
    "anticlockwise, so it is a vector too. D is wrong because weight is "
    "the gravitational force acting on a body, and force is a vector "
    "with a definite line of action.")

S_A["2023-01-01:2"] = (
    "**Answer: A, weight per unit mass.** Gravitational field strength "
    "at a place is defined as the gravitational force acting per unit "
    "mass placed at that point, and the gravitational force on a body is "
    "its weight, so the field strength is the weight divided by the "
    "mass, measured in newtons per kilogram. B is wrong because it "
    "divides an acceleration by a mass: the quantity that defines the "
    "field strength is the weight — a force — not an acceleration, even "
    "though the field strength happens to equal the free-fall "
    "acceleration it produces. C is wrong because gravitational "
    "potential energy divided by mass defines gravitational potential, a "
    "different quantity measured in joules per kilogram, not newtons per "
    "kilogram. D is wrong twice over: it divides an acceleration by a "
    "weight, so neither the numerator nor the denominator is the weight "
    "per mass the definition requires.")

S_A["2023-01-01:3"] = (
    "**Answer: B.** The spring stores elastic energy equal to the area "
    "under its force-extension graph while it was being compressed: a "
    "triangle of base Δx and height F, which is a half F Δx. In the "
    "printed options only A and B carry that half on the left-hand side; "
    "C and D leave the elastic-energy side as the bare product F Δx, "
    "which counts the whole rectangle under the graph instead of the "
    "triangle and is wrong before anything else is considered. As the "
    "spring extends through Δx the object rises, so the store must also "
    "supply the gain in gravitational potential energy, m g Δx, and "
    "whatever remains of the stored energy becomes kinetic energy, a "
    "half m v². The stored elastic energy therefore equals the two terms "
    "added together: a half F Δx = a half m v² + m g Δx, which is option "
    "B. A is wrong because it subtracts the m g Δx term instead of "
    "adding it: the gravitational potential energy gained is energy the "
    "spring supplies, so it belongs on the energy-received side with a "
    "plus sign. D is wrong because it adds the terms correctly but still "
    "omits the half on the elastic-energy side.")

S_A["2023-01-01:4"] = (
    "**Answer: D, air resistance and upthrust should both be "
    "negligible.** The measurement works by treating the falling ball as "
    "a body with no force acting on it but its weight, so that the "
    "constant-acceleration equation for the measured drop has the "
    "acceleration equal to g exactly. That treatment is only honest when "
    "the drag and the upthrust are small enough to ignore, which is "
    "exactly what D demands. A is wrong because laminar flow does not "
    "remove the drag: a sphere moving smoothly through air still feels a "
    "viscous drag, and the laminar condition belongs to slow settling, "
    "during which the drag is a significant fraction of the weight and "
    "the drop is too slow. B is wrong because the ball bearing should "
    "not be moving at terminal velocity at all: at terminal velocity the "
    "resultant force is zero and the acceleration is no longer g, so a "
    "terminal-velocity phase inside the measured distance would spoil "
    "the value rather than improve it. C is wrong because the "
    "calculation needs the initial velocity of the timed interval: if "
    "the ball begins to fall before the timer is started, that initial "
    "speed is unknown and unmeasured, and the constant-acceleration "
    "equation cannot be solved for g.")

S_A["2023-01-01:5"] = (
    "**Answer: C, 0.5 × (35 + 50) × 5.** The acceleration is uniform, so "
    "the distance between P and Q is the average speed multiplied by the "
    "time, and the average speed of a uniformly accelerating body is the "
    "mean of its initial and final speeds: s = 0.5 × (35 + 50) × 5, "
    "option C. A is wrong because it is the constant-acceleration "
    "rearrangement v² = u² + 2 a s solved for s with the acceleration "
    "inserted as 5 m s⁻² — the printed fraction (50² − 35²) ÷ (2 × 5) — "
    "but the actual acceleration is 50 − 35 = 15, and 15 ÷ 5 = 3 m s⁻², "
    "not 5 m s⁻², so the denominator should read 2 × 3 and A mis-scales "
    "the answer. B is wrong because it builds the distance from a free-fall "
    "term 0.5 × 9.81 × 5²: the car is driven by its engine along the "
    "road, and nothing in the situation sets the acceleration to "
    "9.81 m s⁻². D is wrong because 35 + (9.81 × 5) adds one speed to "
    "another speed, leaving the result in m s⁻¹ rather than metres — "
    "dimensionally wrong as a distance — and it also assumes the "
    "acceleration is g.")

S_A["2023-01-01:6"] = (
    "**Answer: B.** The printed free-body diagram draws P up and to the "
    "left, U up and W down, with W the longer of the two vertical "
    "arrows, so the two vertical forces combine into a single downward "
    "resultant W − U. The resultant on the bubble is the vector sum of P "
    "and that W − U. In option B the F arrow runs from the tail of the "
    "W − U edge to the head of the P edge — exactly the closing vector "
    "that adds P and W − U together — so B shows the true resultant. A "
    "is wrong because its three arrows chase each other head-to-tail all "
    "the way round the triangle and close it: three vectors that sum to "
    "zero describe a balance, so the F drawn there is the force that "
    "would hold the bubble in equilibrium, the opposite of the "
    "resultant. C is wrong because its F arrow runs the other way along "
    "the long edge, away from the apex, an arrangement that constructs "
    "the difference (W − U) − P rather than the sum. D is wrong because "
    "it mirrors that error: its arrow arrangement gives P − (W − U), the "
    "wind force minus the net downward force, instead of adding the two.")

S_A["2023-01-01:7"] = (
    "**Answer: B, the flat line sitting below the time axis.** The "
    "printed displacement-time graph is a single smooth arch that leaves "
    "zero, peaks and returns to zero: the plotted interval is the flight "
    "between the throw and the catch. Throughout that flight the only "
    "force on the ball is its weight, so the acceleration is the "
    "free-fall value g — constant in size and directed vertically "
    "downward, a negative acceleration on the printed axes that does not "
    "change from one moment to the next. A constant negative line is "
    "option B. A is wrong because its line sits above the axis, a "
    "positive acceleration, opposite in direction to the weight. C is "
    "wrong because its line rises through zero, showing the acceleration "
    "increasing, whereas the acceleration holds the same negative value "
    "throughout. D is wrong because its line falls through zero, showing "
    "the acceleration decreasing, which the uniform gravitational force "
    "rules out.")

S_A["2023-01-01:8"] = (
    "**Answer: B, the fraction (50 000 × 9.81 × 25) ÷ 700 000.** The "
    "motor must supply lifting work equal to the weight multiplied by "
    "the height, and the weight is the mass times g, so the time taken "
    "is that work divided by the output power: t = (m g h) ÷ P. With "
    "700 kW meaning 700 000 W, the printed fraction that matches is "
    "(50 000 × 9.81 × 25) ÷ 700 000, which evaluates as "
    "50000 × 9.81 × 25 ÷ 700000 = 17.5 s. A is "
    "wrong because its fraction (50 000 × 25) ÷ 700 000 omits the factor "
    "g: the force the motor works against is the weight, not the bare "
    "mass. C is wrong twice over: its fraction (50 000 × 25) ÷ 700 both "
    "omits g and treats the power as 700 W rather than 700 000 W, losing "
    "the factor of 10³ that the kilo- prefix contributes. D is wrong "
    "because its fraction (50 000 × 9.81 × 25) ÷ 700 keeps g but still "
    "divides by 700 W, again missing the 10³.")

S_A["2023-01-01:9"] = (
    "**Answer: B, diameter and original length of the wire.** The Young "
    "modulus is tensile stress divided by tensile strain. The stress "
    "needs the cross-sectional area of the wire, which the student gets "
    "from the diameter measured directly with the calliper; the strain "
    "is the extension divided by the original length, so the original "
    "length is needed alongside the measured extensions. The two direct "
    "measurements still missing are therefore the diameter and the "
    "original length — option B. A is wrong because the mass of the wire "
    "plays no role in either the stress or the strain. C is wrong "
    "because it swaps the diameter for the radius — the radius is not a "
    "quantity the calliper reads directly, it is derived by halving the "
    "diameter — and it keeps the unneeded mass. D is wrong because it "
    "offers the original length, which is indeed needed, but pairs it "
    "with the radius, which cannot be directly measured.")

S_A["2023-01-01:10"] = (
    "**Answer: B, they are the same type of force and act on different "
    "bodies.** A Newton's third law pair is the two sides of a single "
    "interaction: body X pushes body Y, and body Y pushes body X back. "
    "The two forces are equal in magnitude, opposite in direction, and "
    "of the same physical type — both contact forces, both gravitational "
    "pulls, and so on — but they can never act on the same body, because "
    "each one is a force exerted on the other body of the pair. B states "
    "exactly this. A is wrong because two forces acting on the same body "
    "can balance each other, but balancing is a different idea from the "
    "third-law pairing: a true pair always distributes across two "
    "bodies. C is wrong because it claims the magnitudes differ, whereas "
    "the paired forces are always equal in size. D is wrong because it "
    "keeps the same-type condition but still asserts different "
    "magnitudes, which the equality at the heart of Newton's third law "
    "forbids.")

S_A["2023-01-01:11"] = (
    "**Answer: the stone lands 5.9 m from the foot of the cliff.** "
    "Split the motion into its two independent directions. Vertically "
    "the stone starts with u = 0 and accelerates at a = g, so "
    "s = u t + ½ a t² gives 12 = ½ g t², hence t² = 24 ÷ g, and the "
    "flight time follows from the printed height alone. Horizontally no "
    "horizontal force acts, so a = 0 along that line and applying "
    "s = u t + ½ a t² with a = 0 for the horizontal displacement leaves "
    "the stone covering ground at its constant 3.8 m s⁻¹ for the whole "
    "flight: the horizontal distance is 3.8 × t = 5.9 m, the printed "
    "answer, quoted to the two significant figures of the printed data.")

S_A["2023-01-01:12-a"] = (
    "**Answer: weigh the ball, measure its diameter, build the upthrust "
    "from the known liquid density, and subtract the two from one "
    "another.** The balance gives the ball's mass, and multiplying that "
    "mass by g turns it into the weight; alternatively the balance can "
    "be set to read force directly in newtons. The digital calliper "
    "measures the ball's diameter, and from that diameter the volume of "
    "the spherical ball follows. The upthrust is the weight of the "
    "liquid the ball displaces: the displaced volume equals the ball's "
    "own volume, so the weight of the displaced liquid is that volume "
    "multiplied by the known density of the liquid and by g. With the "
    "weight and the upthrust both in hand, the drag force at terminal "
    "velocity follows from the printed balance of forces, drag force = "
    "weight of ball − upthrust.")

S_A["2023-01-01:12-b"] = (
    "**Answer: 2.2 × 10² Pa s.** Stokes' law for a sphere in laminar "
    "flow is F = 6 π η r v, so the viscosity is the drag force divided "
    "by 6 π times the product of the radius and the terminal velocity. "
    "The printed radius and terminal velocity multiply to "
    "r v = 0.50 × 10⁻² × 5.4 × 10⁻⁴ = 2.7 × 10⁻⁶ m² s⁻¹, and the printed "
    "working then divides the 1.1 × 10⁻² N drag force by 6 π × 2.7 × "
    "10⁻⁶ to give η = 216 Pa s, quoted to two significant figures as "
    "2.2 × 10² Pa s.")
