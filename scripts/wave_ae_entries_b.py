#!/usr/bin/env python3
"""T-OEQ-IAL-PHYSICS-1 Wave AE (RUN-031) authored entries, part B: the
2025-10 01A Answer-Book variant WPH11/01A questions 11-19 (23 structured
entries). Same authoring law as part A. The *14 6-mark QWC (vacuum vs oil
velocity-time graphs) is served answer_status unmatched with an empty MS
cell of record; it is authored from the grading evidence of record
preserved in the staged mark-scheme text stream of the slice (the IC1-IC6
indicative-content lines), like every unmatched part of the landed slices
(33 predecessors across Waves G..AD).
Disclosed of record: the Q11 plank geometry (the 950 N person at the far
end 0.90 m from the pivot, the 650 N person at x on the long side, the
250 N weight at the centre 1.10 m from the pivot) was adjudicated eyes-on
against the page render of record (PDF page 7), and the Q19 apparatus (the
balance reading rising from 315 g to 465 g as the sphere is submerged)
against the render of PDF page 14; both archived at
download/ial-physics-lane/wave-ae/evidence/.
"""

AE_B = {}

AE_B["2025-10-01A:11-a"] = (
    "**Answer: four forces act on the plank — three downwards and one "
    "upwards.** Add three downward arrows: the 950 N weight of the person "
    "standing at the far end of the plank, the 250 N weight of the plank "
    "itself acting at its centre (2.0 m from either end, so 1.10 m beyond "
    "the pivot), and the 650 N weight of the second person standing a "
    "distance x beyond the pivot. Add one upward arrow drawn at the "
    "pivot: the upward reaction force of the pivot on the plank, which "
    "balances the three downward forces together."
)

AE_B["2025-10-01A:11-b"] = (
    "**Answer: x = 0.89 m.** Take moments about the pivot. The person's "
    "950 N weight acts 0.90 m from the pivot, giving a moment of "
    "950 N × 0.90 m = 855 N m turning the plank one way. On the other "
    "side, the plank's 250 N weight acts at its centre, 1.10 m from the "
    "pivot, giving 1.10 m × 250 N = 275 N m, and the 650 N person's "
    "weight acts at the unknown distance x. In equilibrium the moments "
    "balance: 855 − 275 = 580 N m must equal 650 N × x, so x = 580 ÷ 650 "
    "= 0.89 m, the value the printed working of record gives."
)

AE_B["2025-10-01A:12-a"] = (
    "**Answer: about 200 W — the printed working gives 180 W.** The "
    "walkway lifts the passenger along the 30° incline, so the rate of "
    "working against gravity is the weight component along the slope "
    "times the speed. The printed working of record gives "
    "72 kg × 9.81 N kg−1 × sin(30°) = 353 N for the component of the "
    "passenger's weight along the walkway, and P = 353 N × 0.51 m s−1 = "
    "180 W — the same 180 W the printed example gives, which rounds to "
    "the 'about 200 W' the question asks to show. (Equivalently, the "
    "vertical rise per second is 0.51 m s−1 × sin(30°) = 0.255 m s−1, and "
    "P = mg × that rise, reaching the same 180 W.)"
)

AE_B["2025-10-01A:12-b"] = (
    "**Answer: about 3500 W.** With 15 passengers each needing the 180 W "
    "found in (a), the useful power output is 15 × 180 = 2700 W. The "
    "efficiency is the useful power output divided by the total power "
    "input, so the input is 2700 W ÷ 0.78 = 3462 W — the printed working "
    "of record gives 3460 W, quoted as 3500 W. (Using the 'show that' "
    "200 W per passenger instead of the computed 180 W would give about "
    "3800 W; the computed value of record is 3500 W.)"
)

AE_B["2025-10-01A:13-a"] = (
    "**Answer: the object must move slowly enough for the flow around it "
    "to stay laminar — an absence of turbulent flow.** Stokes' law is "
    "derived for a small sphere moving at low speed through a fluid, so "
    "the flow lines around it remain smooth and layered; if the speed is "
    "too high the flow becomes turbulent and the drag no longer follows "
    "the 6πηrv law. (The small-sphere condition is already given in the "
    "stem, so the speed/laminar condition is the one to state.)"
)

AE_B["2025-10-01A:13-b"] = (
    "**Answer: no — Stokes' law cannot be applied to this falling "
    "sphere, because the drag it actually needs is far larger than the "
    "Stokes prediction.** The printed working of record gives, first, "
    "the weight: W = 9.1 × 10−4 kg × 9.81 N kg−1 = 8.93 × 10−3 N. At "
    "constant speed the forces balance, U + D = W, so the drag the water "
    "actually exerts is the weight less the upthrust, which the printed "
    "working gives as 7.83 × 10−3 N (8.93 × 10−3 N less 1.1 × 10−3 N). "
    "Stokes' law for the same sphere (radius 3.0 × 10−3 m, half the "
    "printed 6.0 × 10−3 m diameter) predicts "
    "F = 6π × 8.9 × 10−4 Pa s × 3.0 × 10−3 m × 0.50 m s−1, which the "
    "printed working gives as 2.52 × 10−5 N. The comparison of record "
    "is 7.83 × 10−3 N ≠ 2.52 × 10−5 N: the required drag is hundreds of "
    "times the Stokes value, so the flow around the sphere cannot be "
    "laminar low-speed flow and Stokes' law does not apply."
)

AE_B["2025-10-01A:14"] = (
    "**Answer: the vacuum graph is a straight line of constant gradient "
    "through the origin; the oil graph starts steep and flattens off to a "
    "constant velocity.** The gradient of a velocity-time graph is the "
    "acceleration. In the vacuum there is no fluid, so the drag is zero "
    "and the upthrust is zero: the only force acting on the sphere is its "
    "weight, so the resultant force is constant and equal to the weight, "
    "and the acceleration — the gradient of the vacuum graph — is "
    "constant from release to the end of the fall. In the oil the sphere "
    "meets drag and upthrust: as the speed increases, the drag force "
    "increases, so the resultant force (weight − drag − upthrust) shrinks "
    "and the acceleration — the gradient of the oil graph — decreases as "
    "the graph curves over. The flattening continues until the resultant "
    "force becomes zero, that is until the weight equals the drag plus "
    "the upthrust; from then on the acceleration is zero and the oil "
    "graph runs horizontally at the sphere's terminal velocity. (Authored "
    "from the IC1–IC6 indicative content of record preserved in the "
    "staged mark-scheme stream of the slice; the 6-mark credit also "
    "rewards a coherent, logically structured answer with linkages "
    "between the points and fully sustained lines of reasoning.)"
)

AE_B["2025-10-01A:15-a"] = (
    "**Answer: the Young modulus of a material is its stiffness — the "
    "ratio of stress to strain in the linear (Hooke's-law) region of its "
    "behaviour, E = stress ÷ strain.** In that region the stress is the "
    "force per unit cross-sectional area, σ = F ÷ A, and the strain is "
    "the fractional extension, ε = Δx ÷ x; the Young modulus is the "
    "constant that links them, and it is a property of the material "
    "itself (here the copper), not of the particular wire's length or "
    "thickness."
)

AE_B["2025-10-01A:15-b-i"] = (
    "**Answer: 4.3 × 10−8 m².** The four diameter readings give a mean "
    "of 0.230 + 0.235 + 0.230 + 0.240 = 0.935 mm, and 0.935 ÷ 4 = "
    "0.23375 mm, quoted as 0.234 mm in the printed working of record "
    "(0.234 × 10−3 m). The wire's cross-section is a circle of that mean "
    "diameter, and the printed working gives A = π × (0.234 × 10−3 m)² ÷ "
    "4 = 4.30 × 10−8 m² (equal to 4.3 × 10−2 mm²). Repeating the "
    "measurement at different positions and orientations then averaging "
    "removes the effect of a non-uniform or slightly oval wire."
)

AE_B["2025-10-01A:15-b-ii"] = (
    "**Answer: 1.6 × 10¹¹ Pa.** The graph plots the added mass m against "
    "the extension Δx, and the weight of the added mass is F = mg, so the "
    "stiffness of the wire is the gradient times g. The printed working "
    "of record gives 195 kg m−1 × 9.81 N kg−1 = 1913 N m−1 for the "
    "stiffness. The Young modulus follows from the stiffness: "
    "E = stiffness × length ÷ cross-sectional area, and the printed "
    "working gives E = 1913 N m−1 × 3.50 m ÷ (4.30 × 10−8 m²) = "
    "1.557 × 10¹¹ Pa, quoted as a Young modulus of 1.6 × 10¹¹ Pa for the "
    "copper (the value carries any error from the area found in (b)(i), "
    "since that area sits in the denominator)."
)

AE_B["2025-10-01A:15-b-iii"] = (
    "**Answer: the shorter wire gives a steeper gradient, but the same "
    "Young modulus.** For the same added mass the extension is "
    "proportional to the original length (strain = Δx ÷ x), so halving "
    "the length to 2.00 m roughly halves the extension each mass "
    "produces: the mass against extension graph is steeper, and the "
    "gradient the second student measures will be greater than 195 kg "
    "m−1. The Young modulus, though, is computed as gradient × g × length "
    "÷ area, and the shorter length cancels the steeper gradient: E "
    "depends only on the material, so both students obtain the same "
    "Young modulus for the copper (any difference between their values "
    "comes from measurement uncertainty, not from the wire's length)."
)

AE_B["2025-10-01A:16-a"] = (
    "**Answer: about 37 m s−1.** Each second, 300 kg of seawater leaves "
    "the pipe. The printed working of record gives the volume per second "
    "as V = 300 kg ÷ 1030 kg m−3 = 0.291 m³, and the pipe's "
    "cross-sectional area as A = π × (0.050 m)² = 7.85 × 10−3 m². The "
    "volume passing through in one second is the area times the speed, "
    "so the printed working gives v = 0.291 m³ s−1 ÷ 7.85 × 10−3 m² = "
    "37.10 m s−1 — about 37 m s−1 as required."
)

AE_B["2025-10-01A:16-b"] = (
    "**Answer: backwards — away from the direction the water is "
    "projected.** The pump applies a forward force to the water to "
    "accelerate it out of the pipe; by Newton's third law the water "
    "applies an equal and opposite force backward on the pump (and so on "
    "the boat). The same reasoning runs through the pipe: the pump pushes "
    "the pipe forward, the pipe pushes back on the pump. Either route "
    "gives the same direction: the reaction to pushing water (or pipe) "
    "forwards is a force on the pump pointing backwards."
)

AE_B["2025-10-01A:16-c"] = (
    "**Answer: turning on the pump adds a backward force, so the boat "
    "slows until the forces balance again at a lower speed.** When the "
    "pump is turned on there is a resultant force backwards on the boat "
    "(the engine's forward thrust is no longer the only horizontal "
    "force), so the boat decelerates. As the speed decreases, the drag "
    "force from the water decreases with it. The boat settles at the "
    "lower constant speed at which the resultant force is zero — when "
    "the drag plus the backward force from pumping equals the forward "
    "force from the engine — and below that speed the balance would tip "
    "the other way, so the boat holds that lower steady speed."
)

AE_B["2025-10-01A:17-a-i"] = (
    "**Answer: a symmetrical parabolic arc.** From the marked × the path "
    "leaves the launch position at 30° to the horizontal, rises in a "
    "smooth parabola with its highest point above the middle of the "
    "flight, and curves back down at a mirror-image angle to hit the sea "
    "surface downrange to the right. The sketch should show the curve "
    "leaving the × at the printed launch angle and returning to sea "
    "level, judged by eye for the parabolic shape — rising vertical "
    "component shrinking to zero at the top and growing downward "
    "afterwards, while the horizontal progress stays steady."
)

AE_B["2025-10-01A:17-a-ii"] = (
    "**Answer: about 60 m s−1 — the printed working gives 57.4 m s−1.** "
    "At the maximum height the vertical velocity is zero, and the "
    "printed working of record applies the equations of motion to the "
    "vertical motion: 0² = (u vertical)² + 2 × (−9.81 m s−2) × 42 m, so "
    "the vertical launch component is u vertical = √824 = 28.7 m s−1. "
    "That component is u sin(30°), and the printed working completes the "
    "trigonometry: u = 28.7 m s−1 ÷ sin(30°) = 57.4 m s−1 — a launch "
    "speed of about 60 m s−1 as the question asks to show."
)

AE_B["2025-10-01A:17-a-iii"] = (
    "**Answer: yes — the flare travels about 291 m, which is farther "
    "than the 200 m by which the rescue boat lies beyond the flare's "
    "visibility radius.** The printed working of record gives the flight "
    "time from the vertical motion: t = 2 × 57.4 m s−1 × sin(30°) ÷ "
    "9.81 m s−2 = 5.85 s, and the horizontal component "
    "u horizontal = 57.4 m s−1 × cos(30°) = 49.7 m s−1. The horizontal "
    "distance travelled is then s = 49.7 × 5.85 = 291 m, which the "
    "printed working gives as 291 m. The "
    "rescue boat is 8.2 km from the distress boat while the flare is "
    "visible only from 8 km — a shortfall of 200 m — and 291 m is "
    "greater than 200 m, so the flare closes the gap and can be seen "
    "from the rescue boat (the 'show that' speed of 60 m s−1 would give "
    "about 320 m, also greater than 200 m)."
)

AE_B["2025-10-01A:18-a"] = (
    "**Answer: v = 6.3 m s−1.** Momentum is conserved in the collision: "
    "the printed working of record gives the momentum before as "
    "0.17 kg × 1.6 m s−1 = 0.272 kg m s−1, and after as "
    "0.17 kg × 0.30 m s−1 + 0.035 kg × v (the mallet keeps moving "
    "forward at its lower 0.30 m s−1 while the disc carries off the "
    "rest). Equating before and after: 0.272 − 0.051 = 0.221 kg m s−1 "
    "belongs to the disc, so v = 0.221 ÷ 0.035 = 6.31 m s−1, quoted as "
    "6.3 m s−1 in the same direction as the mallet's motion."
)

AE_B["2025-10-01A:18-b"] = (
    "**Answer: about 6.6 N.** At the bottom of the ramp the disc's "
    "kinetic energy is Ek = ½mv² with m = 0.035 kg and v = 5.0 m s−1. "
    "Climbing the 6.5 cm ramp at 30°, the disc gains the vertical height "
    "0.065 m × sin(30°) — the printed working shows exactly that "
    "trigonometry — so it stores gravitational potential energy "
    "ΔEgrav = mgΔh on the way up (equivalently, it works against the "
    "component of its weight acting along the slope). By conservation of "
    "energy, whatever kinetic energy is not stored as height gain has "
    "been worked against the frictional force; dividing that energy by "
    "the 0.065 m travelled gives the frictional force, and the printed "
    "working of record gives F = 6.6 N."
)

AE_B["2025-10-01A:19-a"] = (
    "**Answer: three forces — the tension and the upthrust upwards, the "
    "weight downwards.** From the marked dot draw an upward arrow "
    "labelled T (or F thread) along the thread: the tension with which "
    "the thread supports the sphere. Draw a second upward arrow "
    "labelled U: the upthrust exerted on the sphere by the water. Draw "
    "a downward arrow labelled W (or mg): the sphere's weight. All "
    "arrows start from the dot, and because the sphere hangs in "
    "equilibrium the downward arrow's length is drawn equal to the two "
    "upward arrows' lengths combined."
)

AE_B["2025-10-01A:19-b-i"] = (
    "**Answer: the water pushes the sphere up, and by Newton's third law "
    "the sphere pushes the water down, adding to the balance's reading.** "
    "When the sphere hangs in the water, the water exerts an upwards "
    "force on it — the upthrust. By Newton's third law the sphere "
    "exerts an equal and opposite downward force on the water. That "
    "extra downward force is transmitted through the water (and the "
    "beaker) to the balance, so the force the balance reads increases "
    "by the size of the upthrust, and the reading rises from 315 g to "
    "465 g."
)

AE_B["2025-10-01A:19-b-ii"] = (
    "**Answer: 0.30 kg.** The reading rose by 465 − 315 = 150 g, an "
    "increase of 0.150 kg, and the printed working of record identifies "
    "that increase with the mass of water displaced by the sphere: "
    "0.465 kg − 0.315 kg = 0.150 kg. The volume of the sphere follows "
    "from the density of water: the printed working gives "
    "0.150 kg ÷ 1000 kg m−3 = 1.50 × 10−4 m³. The sphere's own density "
    "is 2000 kg m−3, so the printed working completes it: mass of "
    "sphere = 2000 kg m−3 × 1.50 × 10−4 m³ = 0.30 kg. (The same answer "
    "follows directly from the sphere being twice as dense as the "
    "water it displaces.)"
)

AE_B["2025-10-01A:19-b-iii"] = (
    "**Answer: the reading will increase by less than before — the final "
    "reading will be lower than 465 g.** The oil is less dense than the "
    "water, so the same sphere displaces a smaller weight of oil: the "
    "upthrust on the sphere will be less (equivalently, the weight of "
    "displaced oil is less). By Newton's third law the downward force "
    "the sphere exerts on the liquid is correspondingly less, so the "
    "balance reading increases by less than the 150 g it gained in "
    "water, and the final reading settles below 465 g."
)
