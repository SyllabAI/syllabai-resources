#!/usr/bin/env python3
"""T-OEQ-IAL-PHYSICS-1 Wave S (RUN-019) authored entries, part B: 2023-01
WPH11-01 questions 13-18 (21 entries). S-L1 teaching content only; every
numeric token evidence-backed (problem/stem/MS/choices/siblings) or a
verified arithmetic chain recomputed by code before authoring, in the
established Wave-G..R authoring style, with the V4 scanner grammar applied
(plain two-operand chains only; multi-factor example-calculations
paraphrased so quoted MS forms never carry a claim; powers of ten quoted
only in the MS-printed forms; no bare approx-equals claims). Disclosed of
record: the parts the converter serves as answer_status unmatched — 15(c),
the QWC response on the varying acceleration while in contact with the
trampoline, whose indicative-content grading evidence is preserved in the
flattened sibling MS block, and 18(a)(i), the drag show-that, whose
grading evidence likewise survives in the flattened stream — are authored
from the grading evidence of record, like every unmatched part of the
landed slices (22 predecessors across Waves G..R). The 14(b)(i)
stress-strain graph itself is not served as an asset; its gradient
working of record survives in the flattened MS stream and the entry rides
that printed working (QP page 15 adjudicated eyes-on for context)."""

S_B = {}

S_B["2023-01-01:13-a-i"] = (
    "**Answer: equilibrium means zero resultant force and zero resultant "
    "moment.** A body is in equilibrium when it has no acceleration of "
    "any kind: the vector sum of all the forces acting on it, taken in "
    "any direction, is zero, and the sum of the turning effects — the "
    "moments of those forces about any point — is zero too. Either "
    "condition alone is not enough: a pair of equal, opposite, offset "
    "forces gives zero resultant force but a non-zero couple that would "
    "still spin the body, and a single force acting through the body's "
    "centre of gravity gives zero moment about that point but a "
    "non-zero resultant force that would translate it. Both must hold "
    "at once, in any direction and about any point.")

S_B["2023-01-01:13-a-ii"] = (
    "**Answer: the centre of gravity is the point through which the "
    "weight of the object may be taken to act.** An extended body has "
    "gravity pulling on every particle of it simultaneously; the centre "
    "of gravity is the single point at which that whole distributed "
    "pull can be treated as concentrated — the point where the "
    "resultant weight effectively acts. Taking moments about that point "
    "receives no contribution from the weight itself, which is why the "
    "centre of gravity is the natural anchor for balance arguments such "
    "as the stone-on-a-step calculation later in this question.")

S_B["2023-01-01:13-b-i"] = (
    "**Answer: add a downward arrow at the centre of gravity labelled "
    "weight, and an upward arrow at the edge of the step labelled the "
    "force from the step.** The stone's weight acts at its centre of "
    "gravity — the marked dot at the middle of the stone — so a "
    "vertically downward arrow starting at that dot, labelled W (or "
    "weight, or m g), completes the gravity side of the diagram. The "
    "stone touches the step only along the step's top edge, so the "
    "contact force from the step is a single vertically upward arrow "
    "drawn where that edge meets the stone — between the point where P "
    "is applied at the overhanging end and the centre of gravity — "
    "labelled as the force from the step. With P already printed "
    "pressing down at the far end, these two labelled arrows complete "
    "the free-body diagram of the stone in equilibrium.")

S_B["2023-01-01:13-b-ii"] = (
    "**Answer: P = 52 N, the printed 51.9 N quoted to two significant "
    "figures.** Take moments about the edge of the step, the line about "
    "which the stone would tip. The centre of gravity sits at the middle "
    "of the 0.90 m stone, and with 0.50 m of the stone overhanging the "
    "edge only 0.40 m rests on the step, so the centre of gravity lies "
    "0.05 m beyond the edge on the overhang side, while P acts at the "
    "far end, 0.40 m from the edge on the other side. Using moment of a "
    "force = F x and balancing the two moments about the edge: "
    "0.40 m × P = 0.05 m × 415 N, which the printed working evaluates at "
    "20.8 N m, so P = 20.8 ÷ 0.40 = 51.9 N, quoted to two significant "
    "figures as 52 N.")

S_B["2023-01-01:14-a"] = (
    "**Answer: elastic deformation is deformation that fully reverses "
    "when the load is removed.** While the stress on a material stays "
    "within its elastic region, the atoms are displaced from their "
    "equilibrium spacing only by forces that restore them the moment "
    "the stress is taken off: the material returns to its original "
    "shape and its original size, leaving no permanent strain. The "
    "cylindrical metal part of this question is designed to stay in "
    "that regime under the applied compressive forces, which is what "
    "makes the linear stress-strain working of part (b) legitimate.")

S_B["2023-01-01:14-b-i"] = (
    "**Answer: E = 2.1 × 10¹¹ Pa, which shows the Young modulus is about "
    "2 × 10¹¹ Pa.** In the elastic region the stress-strain graph of the "
    "metal is a straight line, and the Young modulus is the gradient of "
    "that line. The printed working takes the gradient over more than "
    "half the drawn line: the line's rise against its corresponding "
    "horizontal run gives gradient = 4.2 ÷ 2.0 = 2.1. One square "
    "vertically is 100 MPa of stress and one square horizontally is 0.1% "
    "of strain, so E = 2.1 × (100 MPa ÷ 0.1%) = 2.1 × 10¹¹ Pa, quoted "
    "against the printed target of about 2 × 10¹¹ Pa.")

S_B["2023-01-01:14-b-ii"] = (
    "**Answer: the metal is not suitable for the part.** The compressive "
    "stress the part must carry is σ = F ÷ A = 9.5 × 10⁵ ÷ 4.8 × 10⁻³ = "
    "1.98 × 10⁸ Pa. The strain that stress produces follows from "
    "E = σ ÷ ε: ε = 1.98 × 10⁸ ÷ 2.1 × 10¹¹ = 9.42 × 10⁻⁴. The "
    "compression then follows from ε = Δx ÷ x with the printed length "
    "x = 0.84 m: Δx = 0.84 × 9.42 × 10⁻⁴ = 7.91 × 10⁻⁴ m, which is "
    "0.79 mm. The design limit is 0.60 mm, and 0.79 mm exceeds it, so "
    "under the 9.5 × 10⁵ N force the part compresses by more than it is "
    "allowed to: the metal is not suitable.")

S_B["2023-01-01:15-a"] = (
    "**Answer: the maximum upward force is 1.4 × 10³ N (the printed "
    "working gives 1.39 × 10³ N).** The gymnast's weight is W = m g = "
    "58 × 9.81 = 569 N, directed downward. Taking upward as positive, "
    "the resultant force on the gymnast is the push from the trampoline "
    "minus the weight: ΣF = P − W. Newton's second law, ΣF = m a, then "
    "reads P − W = m a, so P = m (a + g): the two accelerations sum to "
    "14.2 + 9.81 = 24.01 m s⁻², and P = 58 × 24.01 = 1392.58 N, which "
    "the printed working rounds to 1.39 × 10³ N and the answer quotes "
    "as 1.4 × 10³ N.")

S_B["2023-01-01:15-b-i"] = (
    "**Answer: the tension is 281 N, which is the printed target of "
    "about 300 N quoted to one significant figure.** The spring makes an "
    "angle of 14° with the horizontal, and the vertical component of its "
    "tension is the printed 68 N — that component is what supports the "
    "gymnast's share of the load. Since the vertical component is the "
    "side opposite the 14° angle, tension × sin 14° = 68 N, so "
    "T = 68 ÷ sin 14° = 281 N. To one significant figure that is about "
    "300 N, exactly the size the question asks to be shown.")

S_B["2023-01-01:15-b-ii"] = (
    "**Answer: the stiffness is 6.1 × 10³ N m⁻¹.** Hooke's law for the "
    "spring is F = k Δx, so the stiffness is the tension divided by the "
    "extension: with the printed working F = 2.81 × 10² N acting across "
    "the printed extension 4.6 × 10⁻² m, k = 2.81 × 10² ÷ 4.60 × 10⁻² = "
    "6.11 × 10³ N m⁻¹, quoted to two significant figures as "
    "6.1 × 10³ N m⁻¹.")

S_B["2023-01-01:15-c"] = (
    "**Answer: while the gymnast is in contact with the trampoline, two "
    "forces act on her — her weight, vertically downward, and the "
    "upward push of the trampoline, the normal contact force — and her "
    "vertical acceleration is decided by which of the two is winning.** "
    "The weight stays effectively constant through the bounce, but the "
    "push from the trampoline does not: it is largest at the bottom of "
    "the bounce, where the trampoline material is stretched furthest, "
    "and it decreases steadily as she moves upward towards the point "
    "where she loses contact, at which instant the push has fallen to "
    "zero. The resultant force on her is the difference between these "
    "two opposing forces. At the bottom of the bounce the upward push "
    "is greater than the weight, so the resultant points upward and her "
    "acceleration is upward; because she is still moving downward at "
    "that moment, this upward acceleration first slows her and then "
    "turns her motion around. As she moves up through the contact, the "
    "push decreases, so the upward resultant shrinks and the upward "
    "acceleration decreases with it, which is why her speed changes "
    "fastest early in the push and only gently near take-off. There is "
    "one instant, while she is still touching the trampoline, where the "
    "push has fallen exactly to the size of her weight: the resultant "
    "is then zero, her acceleration is momentarily zero, and that marks "
    "where she attains her greatest upward speed. Beyond that instant "
    "the push is smaller than the weight, the resultant points "
    "downward, and her acceleration is downward even though she is "
    "still moving upward — she is already being slowed while still in "
    "contact. When contact is finally lost the push has reached zero, "
    "only the weight remains acting downward, and her acceleration is "
    "g downward for the rest of the flight.")

S_B["2023-01-01:16-a"] = (
    "**Answer: the descent module moves at 0.04 m s⁻¹ toward O — to the "
    "left, away from S.** Before separation the three modules share one "
    "velocity, so the total momentum along the horizontal line through "
    "their centres is zero, and it must still be zero after separation. "
    "With O on the left and S on the right as the printed diagram shows, "
    "using p = m v for each module: O carries momentum "
    "1350 × 0.82 = 1107 kg m s⁻¹ to the left, and S carries "
    "2100 × 0.58 = 1218 kg m s⁻¹ to the right. Conserving momentum, the "
    "two imposed momenta leave a surplus of 1218 − 1107 = 111 kg m s⁻¹ "
    "pointing to the right, so the descent module must carry 111 kg m "
    "s⁻¹ to the left to cancel it: 2950 × v = 111, giving "
    "v = 111 ÷ 2950 = 0.0376 m s⁻¹, quoted as 0.04 m s⁻¹ — directed "
    "toward O, away from S.")

S_B["2023-01-01:16-b-i"] = (
    "**Answer: the module's velocity changes because the expelled gas "
    "pushes back on it.** The rocket motor forces hot gas out of the "
    "spacecraft: the descent module exerts a force on the gas, throwing "
    "it backward. By Newton's third law the gas exerts a force on the "
    "module that is equal in size and opposite in direction to the "
    "force the module exerts on the gas. That reaction is a real "
    "external force on the descent module, so the module now has a "
    "resultant force on it where before the separation it coasted with "
    "none, and by Newton's second law a resultant force produces an "
    "acceleration along its direction — which is why the velocity of "
    "the descent module changes while the motor is operating.")

S_B["2023-01-01:16-b-ii"] = (
    "**Answer: the average force exerted on the hot gas is "
    "3.4 × 10² N.** The module's velocity changes by 0.58 m s⁻¹ in a "
    "time of 5.0 s, and v = u + a t rearranged for the uniform "
    "acceleration gives a = 0.58 ÷ 5.0 = 0.116 m s⁻². The resultant "
    "force needed to accelerate the module at that rate follows from "
    "ΣF = m a: 2950 × 0.116 = 342.2 N, quoted as 3.4 × 10² N. This is "
    "the size of the horizontal force between the module and the gas — "
    "the force the gas exerts on the module — and by the third-law "
    "symmetry established in part (b)(i) the module pushes the gas with "
    "an equal average force in the opposite direction, so the average "
    "force exerted on the hot gas is 3.4 × 10² N.")

S_B["2023-01-01:17-a"] = (
    "**Answer: because the person's hand does work on the hammer head "
    "during the stroke — the hammer head is not in free fall.** A hammer "
    "released in free fall would convert exactly its loss of "
    "gravitational potential energy into kinetic energy, no more. Here "
    "the head stays driven all the way down to the button: the person "
    "exerts a downward force on it while it moves, so work is done on "
    "the hammer head by the person over the length of the stroke. That "
    "work transfers additional energy into the hammer head on top of "
    "the gravitational store's contribution, so the kinetic energy at "
    "the button is the potential-energy drop plus the person's "
    "contribution — greater than the change in gravitational potential "
    "energy of the hammer head alone.")

S_B["2023-01-01:17-b"] = (
    "**Answer: the cylinder falls short — it will not hit the bell.** "
    "The work put in by the hammer head is ΔW = F Δs = 58 × 1.2 = "
    "69.6 J. The transfer to the cylinder is 4.0% efficient — the "
    "efficiency is the useful energy output divided by the total energy "
    "input — so the useful energy delivered is 0.04 × 69.6 = 2.78 J. To "
    "reach the bell the cylinder must climb the printed 2.7 m, which "
    "takes ΔEgrav = m g Δh = 0.15 × 9.81 × 2.7 = 3.97 J, about 4.0 J. "
    "Following instead where the 2.78 J actually gets to: dividing it by "
    "the cylinder's weight, 0.15 × 9.81 = 1.47 N, gives "
    "Δh = 2.78 ÷ 1.47 = 1.89 m, about 1.9 m. Either way the comparison "
    "fails: 1.9 m of climb against the 2.7 m needed, or 2.8 J delivered "
    "against the 4.0 J required. The cylinder does not hit the bell.")

S_B["2023-01-01:17-c"] = (
    "**Answer: because the kinetic energy goes as the square of the "
    "speed, so doubling the speed quadruples the energy — and with it "
    "the height.** The kinetic energy delivered by the hammer head is "
    "Ek = ½ m v²: when v doubles, Ek multiplies by four. The energy "
    "transfer to the cylinder stays at the same 4.0% efficiency, so the "
    "useful energy reaching the cylinder also quadruples, and the "
    "height a fixed-weight cylinder climbs is proportional to the "
    "energy delivered, ΔEgrav = m g Δh. Four times the energy therefore "
    "lifts the cylinder about four times as far as before, not twice as "
    "far — which is why the height gained by the cylinder does not "
    "double when the velocity of the hammer head doubles.")

S_B["2023-01-01:18-a-i"] = (
    "**Answer: the drag force at terminal velocity is about 200 N.** At "
    "terminal velocity the object moves at constant speed, so it is in "
    "equilibrium and the drag force balances the difference between its "
    "weight and the upthrust: D = W − U. The upthrust equals the weight "
    "of the seawater the object displaces. Using ρ = m ÷ V with the "
    "printed seawater density and the printed volume of the object, the "
    "mass of displaced seawater follows, and the printed working "
    "evaluates the weight of that displaced water — hence the upthrust — "
    "at 162 N. The object's own weight is W = m g, which the printed "
    "working evaluates at 343 N. The drag force is therefore the printed "
    "subtraction 343 − 162 = 181 N, which to the one significant figure "
    "of the printed show-that target is about 200 N.")

S_B["2023-01-01:18-a-ii"] = (
    "**Answer: the terminal velocity is 9.1 m s⁻¹.** The drag law for "
    "this object is D = k v² — the printed unit N s² m⁻² on k confirms "
    "the squared speed. Rearranging, v² = D ÷ k = 181 ÷ 2.2 = 82.3, and "
    "taking the square root gives v = √(181 ÷ 2.2) = 9.1 m s⁻¹, the "
    "printed answer, carried on the 181 N drag force of part (a)(i).")

S_B["2023-01-01:18-a-iii"] = (
    "**Answer: Stokes' law could not be used because the falling object "
    "might not be spherical, and the flow of seawater around it might "
    "not be laminar.** Stokes' law is derived for a small sphere moving "
    "slowly enough that the flow around it stays smooth and layered. An "
    "object that fell from a boat to the seabed is unlikely to be a "
    "sphere — this object's own drag is described by the custom law "
    "D = k v², not by a Stokes-form law — and a large, irregular body "
    "falling at several metres per second sheds eddies behind it, so the "
    "flow is turbulent rather than laminar. Either failure alone is "
    "enough to break the conditions Stokes' law requires.")

S_B["2023-01-01:18-b"] = (
    "**Answer: because the drag force on the rising bag grows with "
    "speed until it, together with the weight, balances the upthrust.** "
    "When released, the upthrust on the lift bag and object — the "
    "weight of the seawater they displace — exceeds their total weight, "
    "so there is a resultant upward force and the pair accelerate "
    "upward. As their velocity builds, the drag force opposing the "
    "motion grows, because drag increases with speed. That drag acts "
    "downward, alongside the weight, so the resultant upward force "
    "shrinks as the ascent speeds up. The velocity stops changing — the "
    "maximum velocity is reached — at the speed where the drag force "
    "plus the weight exactly equals the upthrust: the resultant force "
    "is then zero, so by Newton's second law the acceleration is zero, "
    "and the lift bag and object continue to rise at that constant "
    "maximum velocity.")
