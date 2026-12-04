#!/usr/bin/env python3
"""T-OEQ-IAL-PHYSICS-1 Wave AF (RUN-032) authored entries, part B: the
2026-01 01A Answer-Book variant WPH11/01A questions 11-19 (25 structured
entries). Same authoring law as part A. The *15 6-mark QWC (Galilean
thermometer float-until-sink explanation) is served answer_status unmatched
with an empty MS cell of record; it is authored from the grading evidence
of record preserved in the staged mark-scheme text stream of the slice
(the IC1-IC6 indicative-content lines), like every unmatched part of the
landed slices (34 predecessors across Waves G..AE).
Disclosed of record: the Q16 acceleration-time graph of record (+2.0 m s-2
from 0 to 1.6 s, zero from 1.6 s to 3.0 s, -0.8 m s-2 from 3.0 s to 7.0 s)
and the Q19 pulley frame (the rope anchored to the beam, down around the
moving pulley carrying the 5.00 kN load, up over the fixed pulley to the
applied force F — two rope segments supporting the moving pulley) were
adjudicated eyes-on against page renders of record (PDF pages 16 and 19),
archived at download/ial-physics-lane/wave-af/evidence/.
"""

AF_B = {}

AF_B["2026-01-01A:11-a"] = (
    "**Answer: v = 3.1 m s−1, printed as 3.13 m s−1.** The height drop "
    "from A to B is 0.50 m and friction and air resistance are negligible, "
    "so the gravitational potential energy lost becomes kinetic energy: "
    "mg∆h = ½mv². The mass cancels, giving v² = 2 × 9.81 × 0.50 = 9.81 "
    "m² s−2 (with g = 9.81 m s−2 from the formula sheet), and the printed "
    "working of record gives v = 3.13 m s−1 — about 3 m s−1 as the "
    "question asks to show. (The same value follows from the printed "
    "kinematics route: the ramp angle θ = tan−1(0.50 ÷ 2.0) = 14°, the "
    "acceleration along the ramp a = 9.81 × sin(14°) = 2.37 m s−2, and "
    "v² = 2 × 2.37 × 2.06 = 9.76 m² s−2, so v = 3.12 m s−1.)"
)

AF_B["2026-01-01A:11-b"] = (
    "**Answer: t ≈ 1.7 s (printed as 1.65 s, rounding to 1.7 s).** The "
    "ramp length is the hypotenuse of the 2.0 m × 0.50 m slope: as plain "
    "chains, 2.0 × 2.0 = 4.0 and 0.50 × 0.50 = 0.25 and 4.0 + 0.25 = "
    "4.25, and the printed value of record is s = 2.06 m (√4.25 quoted). "
    "Down the ramp the trolley accelerates uniformly from rest to "
    "3.1 m s−1, so the ramp time is 2.06 × 2 ÷ 3.1 = 1.329 s — the "
    "printed 1.33 s. On the horizontal track the speed stays 3.1 m s−1 "
    "(no friction or drag), so the 1.0 m to C takes 1.0 ÷ 3.1 = 0.3226 s, "
    "the printed 0.32 s. The total is 1.33 + 0.32 = 1.65 s, which to two "
    "significant figures is the 1.7 s the printed total states."
)

AF_B["2026-01-01A:12-a"] = (
    "**Answer: yes — the wire can support the weight.** Stress is force "
    "per unit area: σ = F ÷ A. The printed working of record gives "
    "σ = 150 N ÷ 3.97 × 10−7 m2 = 378 MPa. As a plain check, "
    "150 ÷ 3.97 = 37.8, carried through the stated powers of ten to the "
    "printed 378 MPa. The breaking stress of constantan is about "
    "420 MPa, and 378 MPa < 420 MPa, so the applied stress stays below "
    "the breaking stress: the wire supports the 150 N weight with a "
    "margin, and the comparison is consistent with the printed conclusion "
    "'yes, it can support the weight'."
)

AF_B["2026-01-01A:12-b-i"] = (
    "**Answer: k ≈ 1.3 × 104 N m−1 (printed as 1.304 × 104 N m−1).** The "
    "stiffness is the gradient of the straight (proportional) section of "
    "the force-extension graph — the grading evidence of record confines "
    "the straight section to extensions up to about 5.0 mm and forces up "
    "to about 64 N, beyond which the wire starts to give. The printed "
    "example of record reads the gradient between the origin and the "
    "point 4.6 mm, 60 N: 60 ÷ 4.6 = 13.04 N per mm, carried through the "
    "stated powers of ten to the printed k = 1.304 × 104 N m−1, which is "
    "the 'about 1.3 × 104 N m−1' the question asks to show. Reading any "
    "other valid point pair on the same straight section gives the same "
    "gradient within reading tolerance."
)

AF_B["2026-01-01A:12-b-ii"] = (
    "**Answer: E ≈ 1.3 × 1011 Pa (printed as 1.31 × 1011 Pa).** The "
    "Young modulus follows from the given relationship k = EA ÷ x "
    "rearranged as E = kx ÷ A, with the stiffness from (b)(i), the "
    "unstretched length x = 4.00 m and the cross-sectional area "
    "A = 3.97 × 10−7 m2. The printed working of record gives "
    "E = (1.3 × 104 N m−1 × 4.00 m) ÷ 3.97 × 10−7 m2 = 1.31 × 1011 Pa. "
    "As a plain check of the numerator, 13.04 × 4.00 = 52.2, carried "
    "through the stated powers of ten to the printed 1.31 × 1011 Pa — a "
    "sensible Young modulus for a metal alloy."
)

AF_B["2026-01-01A:13-a"] = (
    "**Answer: a horizontal normal contact force from the door on the "
    "coat hook, drawn pointing away from the door (to the left), acting "
    "below the screw.** At the moment three forces act: the weight of the "
    "coat downwards, and the screw's vertical and horizontal force "
    "components. For the hook to be in equilibrium the missing fourth "
    "force must cancel the screw's horizontal push, which means a "
    "horizontal arrow starting at the door and pointing to the left — the "
    "door pressing on the hook. The grading evidence of record places the "
    "arrow starting at the door below the screw and no lower than the "
    "last point of contact between hook and door, labelled with any "
    "normal-contact-force name (R, N, reaction force, normal contact "
    "force, force from the door). The answer is exactly one labelled "
    "arrow — the single normal contact force the door exerts on the "
    "hook."
)

AF_B["2026-01-01A:13-b"] = (
    "**Answer: yes — about 2.1 coats, so more than two could hang.** Take "
    "moments about the pivot P. The screw's horizontal force acts 0.9 cm "
    "from the pivot and is limited to 150 N, so the largest anticlockwise "
    "moment it can supply is 0.9 × 150 = 135 N cm. The coats' weight acts "
    "2.5 cm from the pivot on the other side, so the hook just holds when "
    "weight × 2.5 = 135, giving a maximum weight of 135 ÷ 2.5 = 54 N — "
    "the printed F = 54 N. One coat weighs 2.6 × 9.81 = 25.506 N (the "
    "printed 25.5 N), so the hook can carry 54 ÷ 25.5 = 2.12 coats — the "
    "printed 2.12. Since 2.12 > 2, a person could hang more than two of "
    "these coats from the hook, consistent with the printed conclusion "
    "'2.12 > 2 so yes'."
)

AF_B["2026-01-01A:14-a"] = (
    "**Answer: the object must be small and spherical, moving slowly "
    "enough that the flow around it stays laminar.** Stokes' law F = 6πηrv "
    "is derived for a small sphere creeping through a fluid, so the "
    "small-sphere condition (or equivalently a low speed) is the first "
    "condition of record. The second is laminar flow: the fluid layers "
    "must slide smoothly around the sphere, with no turbulence — the "
    "grading evidence of record accepts an absence of turbulent flow as "
    "the statement of this condition. If either fails — an object that is "
    "not a small sphere, or a speed high enough to make the flow "
    "turbulent — the 6πηrv drag no longer describes the force on it."
)

AF_B["2026-01-01A:14-b-i"] = (
    "**Answer: 7.3 × 10−6 N (printed as 7.3 × 10−6 N, rounding to "
    "7 × 10−6 N).** The radius is half the diameter: 4.5 ÷ 2 = 2.25, so "
    "r = 2.25 × 10−3 m. Stokes' drag is F = 6πηrv, and the printed "
    "working of record gives Fdrag = 6 × π × 7.1 × 10−2 Pa s × "
    "2.25 × 10−3 m × 5.2 × 10−3 m s−1 = 1.57 × 10−5 N, opposing the "
    "motion. The applied force 2.3 × 10−5 N acts in the direction of "
    "motion and the drag against it, so the resultant is their difference: "
    "2.3 − 1.57 = 0.73 on the shared power of ten, the printed "
    "ΣF = 7.3 × 10−6 N, in the forward direction — the sphere is still "
    "speeding up."
)

AF_B["2026-01-01A:14-b-ii"] = (
    "**Answer: 7.6 × 10−3 m s−1.** The sphere's speed stops rising when "
    "the resultant force on it falls to zero — that happens when the "
    "Stokes drag alone balances the constant applied force of "
    "2.3 × 10−5 N. Setting 6πηrv equal to that force and solving for v, "
    "the printed working of record gives "
    "v = 2.30 × 10−5 N ÷ (6 × π × 7.10 × 10−2 Pa s × 2.25 × 10−3 m) = "
    "7.6 × 10−3 m s−1. Beyond this speed the drag would exceed the "
    "applied force and the sphere would slow, so this is the maximum "
    "horizontal speed."
)

AF_B["2026-01-01A:15"] = (
    "**Answer: a bulb floats because the liquid's upthrust on it balances "
    "its weight, and it keeps floating until the thinning liquid can no "
    "longer supply an upthrust that large.** An immersed bulb displaces "
    "liquid, and by Archimedes' principle the liquid pushes upward on it "
    "with an upthrust equal to the weight of the liquid displaced. A bulb "
    "with its metal disc floats while that upthrust is at least equal to "
    "the total weight of the bulb and disc — the two balance, there is no "
    "resultant force, and the bulb hangs at its level. As the temperature "
    "of the liquid increases the liquid expands, so its density decreases; "
    "the same bulb therefore displaces the same volume of a lighter "
    "liquid, the weight of liquid displaced falls, and with it the "
    "upthrust. Each disc's mass is chosen so that this balance breaks at "
    "a particular temperature: once the liquid's temperature exceeds the "
    "value printed on that disc, the weight of the bulb and disc is "
    "greater than the upthrust, so there is a resultant force downwards "
    "on the bulb and it accelerates downwards, sinking until it reaches "
    "the cooler, denser liquid lower in the cylinder where the upthrust "
    "once again matches its weight. (The bulb's weight is fixed — only "
    "the liquid's density, and so the upthrust, changes with temperature.)"
)

AF_B["2026-01-01A:16-a"] = (
    "**Answer: v = 3.2 m s−1 — about 3 m s−1.** The change in velocity is "
    "the area under the acceleration-time graph. The graph of record "
    "shows a constant acceleration of +2.0 m s−2 from release until "
    "1.6 s, so the area to 1.6 s is 2.0 × 1.6 = 3.2 m s−1 of velocity "
    "gained: starting from rest, v = u + at = 0 + 2.0 × 1.6 = 3.2 m s−1, "
    "the printed value, which is the 'about 3 m s−1' the question asks to "
    "show. (The same maximum follows from the printed alternative route "
    "over the braking phase: the −0.8 m s−2 constant from 3.0 s to 7.0 s "
    "has area 0.8 × 4.0 = 3.2 m s−1 — the velocity lost on the way back "
    "down to rest.)"
)

AF_B["2026-01-01A:16-b"] = (
    "**Answer: a rising straight line from the origin to (1.6 s, "
    "3.2 m s−1), a horizontal line at 3.2 m s−1 from 1.6 s to 3.0 s, then "
    "a falling straight line reaching (7.0 s, 0).** Each phase of the "
    "acceleration-time graph maps onto the velocity-time graph: the "
    "constant +2.0 m s−2 gives a straight line of gradient 2.0 from the "
    "origin up to 3.2 m s−1 at 1.6 s (the printed 'straight line from "
    "origin to (3.2 m s−1, 1.6 s)'); the zero acceleration from 1.6 s to "
    "3.0 s gives a line parallel to the time axis at the maximum velocity; "
    "and the constant −0.8 m s−2 gives a straight line of gradient −0.8 "
    "down from 3.2 m s−1 at 3.0 s to rest at 7.0 s — a consistent check, "
    "since 3.2 ÷ (7.0 − 3.0) = 0.8 m s−2 is exactly the braking "
    "acceleration of the graph of record."
)

AF_B["2026-01-01A:16-c"] = (
    "**Answer: s ≈ 13 m (printed as 13.44 m from the computed maximum; "
    "the show-that value gives 12.6 m).** The distance is the area under "
    "the velocity-time graph, added phase by phase. Launch: the printed "
    "area of record is 2.56 m (½ × 3.2 × 1.6, quoted). Cruise: from "
    "1.6 s to 3.0 s is 1.4 s at a steady 3.2 m s−1 — as a plain chain, "
    "3.2 × 1.4 = 4.48 m. Braking: the printed area of record is 6.40 m "
    "(½ × 3.2 × 4.0, quoted). The total is 2.56 + 4.48 + 6.4 = 13.44 m, "
    "quoted as 13 m. The same total follows by the trapezium route of "
    "record — parallel sides 7.0 s and 1.4 s (7.0 + 1.4 = 8.4) with "
    "height 3.2 m s−1, area ½ × 8.4 × 3.2 quoted. With the show-that "
    "velocity of 3.0 m s−1 the printed check gives 12.6 m."
)

AF_B["2026-01-01A:17-a-i"] = (
    "**Answer: mQ ≈ 150 kg (printed as 151.3 kg).** Momentum is conserved "
    "in the collision: p = mv before equals p = mv after. Before, only P "
    "moves: 250 × 2.10 = 525 kg m s−1. After, P carries "
    "250 × 1.15 = 287.5 kg m s−1 and Q carries mQ × 1.57. So "
    "525 − 287.5 = 237.5 kg m s−1 must equal mQ × 1.57, giving "
    "mQ = 237.5 ÷ 1.57 = 151.3 kg — the printed value, which is the "
    "'about 150 kg' the question asks to show."
)

AF_B["2026-01-01A:17-a-ii"] = (
    "**Answer: that no external horizontal forces acted on the system "
    "during the collision.** The momentum bookkeeping in (a)(i) is only "
    "valid for a closed system: friction and drag from the floor and the "
    "air, or any push from the surroundings, would change the total "
    "momentum between the before and after snapshots and spoil the "
    "conservation step. The grading evidence of record accepts any "
    "statement of that single idea — no external forces acted during the "
    "collision, no friction or drag during the collision, or that the "
    "two cars form a closed system. The collision is assumed fast enough "
    "that such impulses are negligible."
)

AF_B["2026-01-01A:17-a-iii"] = (
    "**Answer: 176 N (printed as 175.6 N; the show-that mass value gives "
    "174 N).** The force on Q follows from how fast its momentum changes: "
    "Q arrives at rest and leaves at 1.57 m s−1, so ∆pQ = mQ∆v = "
    "151 × 1.57 = 237.1 kg m s−1 (the printed value). Divided by the "
    "collision time, F = ∆p ÷ ∆t = 237.1 ÷ 1.35 = 175.6 N, which rounds "
    "to the 176 N of record. As a plain check of the same physics, the "
    "acceleration route gives a = 1.57 ÷ 1.35 = 1.163 m s−2 and "
    "ΣF = ma = 151 × 1.163 = 175.6 N — the same force, quoting the "
    "printed working."
)

AF_B["2026-01-01A:17-b"] = (
    "**Answer: because Q pushes back on P with an equal and opposite "
    "force, and that backwards resultant slows P down.** During the "
    "contact, P exerts a forward force on Q; by Newton's third law Q "
    "exerts a force on P that is equal in magnitude and opposite in "
    "direction. That backward force is the only horizontal force on P "
    "during the impact, so the resultant force on P points opposite to "
    "its direction of motion. By Newton's first and second laws, a "
    "resultant force opposite to the velocity produces a deceleration — "
    "P's momentum drops from 250 × 2.10 to 250 × 1.15 — which is exactly "
    "the observed slowing from 2.10 m s−1 to 1.15 m s−1 while Q speeds "
    "up in the forward direction."
)

AF_B["2026-01-01A:18-a"] = (
    "**Answer: vh = 31.7 m s−1, vv = 14.8 m s−1.** The launch velocity of "
    "35 m s−1 at 25° above the horizontal splits into the components of "
    "record: the horizontal component vh = 35 × cos(25°) and the vertical "
    "component vv = 35 × sin(25°). The printed working of record gives "
    "vh = 31.7 m s−1 and vv = 14.8 m s−1 — the trigonometry forms are the "
    "evidence of record, quoted here rather than recomputed."
)

AF_B["2026-01-01A:18-b"] = (
    "**Answer: yes — the rider lands about 2 m beyond the far bank "
    "(printed as 101.8 m > 100 m).** Vertically, the rider leaves the "
    "ramp 3.0 m above the landing level with vv = 14.8 m s−1 upward and "
    "accelerates at −9.81 m s−2: the printed working of record solves "
    "−3.0 = 14.8t − ½ × 9.81 × t² to give t = 3.21 s in the air. "
    "Horizontally there is no acceleration, so the distance covered in "
    "that time is s = 31.7 × 3.21 = 101.8 m — as a plain chain, "
    "31.7 × 3.21 = 101.76, the printed 101.8 m. Since 101.8 m > 100 m, "
    "the rider clears the river and lands on the other side, consistent "
    "with the printed '102 m > 100 m so yes'."
)

AF_B["2026-01-01A:18-c"] = (
    "**Answer: air resistance would shorten the jump — the rider may not "
    "reach the other side.** Air resistance opposes the motion, so it "
    "acts backwards along the flight. The horizontal component of the "
    "velocity is no longer constant: the drag decelerates the rider "
    "horizontally, so the horizontal speed falls throughout the flight "
    "instead of staying at 31.7 m s−1. The vertical acceleration is no "
    "longer the bare 9.81 m s−2 either, because the drag adds to or "
    "subtracts from the weight component depending on the direction of "
    "the vertical motion. The combined effect is that the horizontal "
    "distance covered before the rider drops back to landing height "
    "decreases below the 101.8 m of the drag-free calculation — the jump "
    "falls short of the 100 m river, and the maximum height reached is "
    "lower as well. Equivalently, the drag force does work against the "
    "motion, so the kinetic energy the rider can convert into range is "
    "reduced."
)

AF_B["2026-01-01A:19-a"] = (
    "**Answer: because a longer rope stretches more for the same force, "
    "and stiffness is force divided by extension.** The stiffness of the "
    "rope as a whole is k = F ÷ ∆x. For a rope of material Young modulus "
    "E, cross-section A and length x, the extension under a force F is "
    "∆x =Fx ÷ (EA) — the extension is proportional to the original "
    "length, because a longer rope has more material strung in series "
    "along the load path, each bit of which contributes its own stretch. "
    "Substituting into k = F ÷ ∆x gives k = EA ÷ x: the stiffness constant "
    "is inversely proportional to the length. Doubling the length doubles "
    "the extension for the same force, so the same rope's stiffness "
    "halves — the greater the length of a rope, the smaller the stiffness."
)

AF_B["2026-01-01A:19-b-i"] = (
    "**Answer: k ≈ 1.4 × 105 N m−1 (printed as 1.35 × 105 N m−1).** The "
    "stiffness follows from the material properties through k = EA ÷ x, "
    "with E = 2.70 GPa = 2.70 × 109 Pa, A = 3.00 × 10−4 m2 and the "
    "overall rope length x = 6.00 m. The printed working of record gives "
    "k = (2.7 × 109 Pa × 3.00 × 10−4 m2) ÷ 6.00 m = 1.35 × 105 N m−1. As "
    "plain checks of the mantissas, 2.7 × 3.0 = 8.1 and 8.1 ÷ 6 = 1.35, "
    "carried on the stated powers of ten to the printed 1.35 × 105 N m−1 "
    "— the 'about 1.4 × 105 N m−1' the question asks to show."
)

AF_B["2026-01-01A:19-b-ii"] = (
    "**Answer: ∆x = 1.85 × 10−2 m (the show-that stiffness value gives "
    "1.79 × 10−2 m).** In this pulley frame the load hangs from the "
    "moving pulley, which is supported by two rope segments (adjudicated "
    "eyes-on against the page render of record), so with frictionless "
    "pulleys and weightless rope each segment carries half the load: "
    "F = 5000 ÷ 2 = 2500 N — the printed tension. The extension follows "
    "from ∆F = k∆x: as a plain chain, 2500 ÷ 1.35 = 1852 on the mantissa, "
    "carried through the stated powers of ten to the printed "
    "∆x = 1.85 × 10−2 m for the 2500 N tension on the 1.35 × 105 N m−1 "
    "stiffness of (b)(i). (Using the show-that stiffness of "
    "1.4 × 105 N m−1 instead, the printed check gives 1.79 × 10−2 m.)"
)

AF_B["2026-01-01A:19-b-iii"] = (
    "**Answer: W ≈ 23 J (printed as 23.1 J; the show-that values give "
    "22.3 J).** The work done in stretching the rope is the elastic "
    "strain energy stored, ∆Eel = ½F∆x, with the steady tension "
    "F = 2500 N from (b)(ii) and the extension ∆x = 0.0185 m. As plain "
    "chains, 2500 × 0.0185 = 46.25 and 46.25 ÷ 2 = 23.125 — the printed "
    "23.1 J, quoted as the 23 J of record. Re-running the same product "
    "with the printed show-that extension of 1.79 × 10−2 m gives about "
    "22.3 J, the printed show-that check."
)
