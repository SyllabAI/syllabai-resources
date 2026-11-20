#!/usr/bin/env python3
"""T-OEQ-IAL-PHYSICS-1 Wave T (RUN-020) authored entries, part B: 2023-06
WPH11-01 questions 13-20 (20 entries). Same laws as part A: every numeric
token evidence-backed (problem/stem/MS/choices/siblings) or a verified
plain-arithmetic chain recomputed by code; trig and power-of-ten forms
never carry a claimed result (the printed working is quoted instead).
Disclosed of record: the *18 QWC response is authored from the indicative-
content grading evidence preserved in the flattened mark-scheme stream of
the slice (the IC1-IC6 lines of record ride the 17(b) sibling block), like
every unmatched part of the landed slices; the 17(a) force triangle and
the 19(b) beam geometry ride the stems and the printed working of record,
adjudicated eyes-on against page renders (QP pages 16, 20-22 at 110 dpi)."""

T_B = {}

T_B["2023-06-01:13-a"] = (
    "**Answer: the useful work is the train's kinetic energy at 76 m "
    "s⁻¹, which the printed working evaluates at 2.08 × 10⁹ J — about "
    "2 GJ.** Accelerating the train from rest to its final speed stores "
    "energy in its kinetic energy store, so the useful work done is "
    "given by Ek = a half m v-squared. Substituting the printed mass of "
    "7.2 × 10⁵ kg and the printed final speed of 76 m s⁻¹, the printed "
    "working evaluates a half × 7.2 × 10⁵ × (76 m s⁻¹)² at 2.08 × 10⁹ J. To the "
    "one significant figure of the printed show-that target that is "
    "about 2 GJ, as the question states.")

T_B["2023-06-01:13-b"] = (
    "**Answer: 8.0 × 10⁸ J.** The electrical energy fed in while the "
    "train accelerates is the input power multiplied by the time: with "
    "the printed 16 MW held for 180 s, the printed working evaluates "
    "the input energy at 2.9 × 10⁹ J. Not all of that becomes kinetic "
    "energy: part of it is paid out against air resistance. The useful "
    "output — the kinetic energy from (a) — is 2.1 × 10⁹ J, so the "
    "work done against air resistance is the difference between the "
    "input energy and the useful output: the printed subtraction gives "
    "8.0 × 10⁸ J.")

T_B["2023-06-01:14"] = (
    "**Answer: 130 m (2 significant figures; the printed working gives "
    "134.1 m).** The launch speed splits into components: the vertical "
    "component is 37 × sin 53°, which the printed working evaluates at "
    "29.5 m s⁻¹, and the horizontal component is 37 × cos 53°, "
    "evaluated at 22.3 m s⁻¹. The ball returns to launch height when "
    "its vertical displacement is zero: using s = u t + a half a t² "
    "with a = −g and u = the vertical component, the flight time is "
    "twice the vertical component divided by g, and the printed "
    "working evaluates 2 × 29.5 ÷ 9.81 = 6.02 s. The horizontal "
    "component has no acceleration, so the horizontal distance is the "
    "horizontal component multiplied by the flight time; the printed "
    "working evaluates this at 134.1 m, which rounds to 130 m at the "
    "two significant figures of the printed answer.")

T_B["2023-06-01:15-a"] = (
    "**Answer: the machine recoils backwards so that the total momentum "
    "of the machine-and-ball system stays zero.** Before the launch "
    "everything is stationary, so the total momentum of the system is "
    "zero. The machine sits on frictionless wheels, so no external "
    "horizontal force acts on the system and total momentum is "
    "conserved: the total momentum before the launch equals the total "
    "momentum after it. When the ball is launched it carries momentum "
    "forward; if the machine stayed at rest the total momentum after "
    "the launch would no longer be zero, which conservation forbids. "
    "The machine therefore gains momentum equal in size and opposite "
    "in direction to the ball's momentum, and machine and ball carry "
    "equal but opposite momenta — which is why the machine starts to "
    "move backwards the moment the ball leaves it.")

T_B["2023-06-01:15-b"] = (
    "**Answer: (−)0.087 m s⁻¹ — 0.0869 m s⁻¹ unrounded, the minus sign "
    "meaning the machine moves opposite to the ball.** Momentum is "
    "conserved: the total momentum just before the launch is zero, so "
    "the momenta just after it must sum to zero. Taking the ball's "
    "direction as positive, the momentum balance of record reads: the "
    "machine's momentum, 2.9 × v, plus the ball's momentum, 0.056 × "
    "4.5, sums to zero — 2.9 kg is the "
    "machine's mass, 0.056 kg the ball's mass and 4.5 m s⁻¹ the ball's "
    "velocity. The ball's momentum is 0.056 × 4.5 = 0.252, so the "
    "machine's momentum must be −0.252, and dividing by the machine's "
    "mass gives 0.252 ÷ 2.9 = 0.0869 — the printed working's −0.0869 "
    "m s⁻¹, quoted as (−)0.087 m s⁻¹ to three significant figures.")

T_B["2023-06-01:16-a"] = (
    "**Answer: the flow of water around the sphere must be laminar.** "
    "Stokes' law is derived for a sphere moving smoothly through a "
    "fluid in straight, parallel layers, so the condition of record is "
    "that the flow around the sphere is laminar — equivalently, that "
    "it is not turbulent. If the flow breaks into turbulence, the "
    "smooth-layer pattern behind the six-pi-eta-r-v relation is lost "
    "and the law no longer describes the drag.")

T_B["2023-06-01:16-b-i"] = (
    "**Answer: the upthrust is 5.19 × 10⁻⁷ N — about 5 × 10⁻⁷ N.** The "
    "upthrust on the bubble equals the weight of the water it "
    "displaces. The displaced water has the bubble's own volume, the "
    "printed 5.3 × 10⁻¹¹ m³, and the printed water density of 998 kg "
    "m⁻³, so its mass is the density multiplied by the volume and its "
    "weight is that mass multiplied by g = 9.81 N kg⁻¹. The printed "
    "working evaluates the product at 5.19 × 10⁻⁷ N, which to the one "
    "significant figure of the printed show-that target is about "
    "5 × 10⁻⁷ N, as the question states.")

T_B["2023-06-01:16-b-ii"] = (
    "**Answer: Stokes' law does not apply to the bubble.** First find "
    "the radius from the volume: for a sphere V = (4 ÷ 3) π r-cubed, "
    "so r is the cube root of 3V ÷ 4π; the printed working evaluates "
    "this for the 5.3 × 10⁻¹¹ m³ bubble at r = 2.33 × 10⁻⁴ m. If "
    "Stokes' law applied, the drag would be F = 6πηrv, and since the "
    "weight of the bubble is ignored and the bubble moves at constant "
    "velocity, that drag would have to equal the upthrust from (b)(i), "
    "5.19 × 10⁻⁷ N. The printed working evaluates the Stokes drag with "
    "the printed viscosity of 9.5 × 10⁻⁴ Pa s, the radius of "
    "2.33 × 10⁻⁴ m and the printed speed of 0.035 m s⁻¹, and it comes "
    "to 1.46 × 10⁻⁷ N — under a third of the upthrust, nowhere near "
    "equal to it. The printed working draws the same comparison the "
    "other way round: for Stokes' law to supply the full upthrust at "
    "this radius and viscosity the bubble would need to move at about "
    "0.12 m s⁻¹, well above its actual 0.035 m s⁻¹. Either comparison "
    "gives the same valid conclusion: the drag Stokes' law predicts "
    "and the upthrust it would have to balance disagree, so Stokes' "
    "law does not apply to this bubble.")

T_B["2023-06-01:17-a-i"] = (
    "**Answer: F = 480 N — the printed working gives 477 N, about the "
    "500 N of the printed show-that target.** The buoy is stationary, "
    "so the horizontal forces balance: the horizontal component of the "
    "chain force, F sin 33°, must exactly balance the 260 N horizontal "
    "force from the flowing water. Equating the two gives "
    "F sin 33° = 260 N, and the printed working evaluates F as 260 N "
    "divided by sin 33°, obtaining 477 N. Quoted to the accuracy of "
    "the printed show-that target, that is about 500 N — the two "
    "significant-figure value printed in the mark evidence.")

T_B["2023-06-01:17-a-ii"] = (
    "**Answer: 2500 N.** The buoy floats, so the vertical forces "
    "balance. Acting down are the buoy's own weight and the vertical "
    "component of the chain force; acting up is the upthrust, which "
    "equals the weight of the displaced water — the given 2.9 kN, "
    "that is 2900 N. The vertical component of the chain force is the "
    "chain tension multiplied by cos 33°, and the printed working "
    "evaluates 477 N × cos 33° at 400 N. Equating the vertical "
    "forces: 400 N + weight of buoy = 2900 N, so the weight of the "
    "buoy is 2900 − 400 = 2500 N. The buoy's weight is smaller than "
    "the upthrust precisely because the taut chain pulls it downward, "
    "taking the remaining 400 N of the vertical balance.")

T_B["2023-06-01:17-b"] = (
    "**Answer: both F and θ increase.** The buoy stays stationary, so "
    "the horizontal balance still holds: the horizontal component of "
    "the chain force must grow to match the increased water force. "
    "The vertical balance, by contrast, is unchanged: the upthrust "
    "equals the weight of displaced water, which the question says "
    "does not change, and the buoy's weight is fixed, so the vertical "
    "component of the chain force stays the same. With the "
    "horizontal component up and the vertical component constant, the "
    "chain tension itself grows — the two perpendicular components "
    "combine as F-squared = Fh-squared + Fv-squared, so a larger "
    "horizontal component with the same vertical one makes F larger. "
    "The angle also grows: tan θ = Fh ÷ Fv, so with Fh larger and Fv "
    "the same, θ increases. The same conclusion follows the other way "
    "round: the vertical component F cos θ is constant, so an increase "
    "in either F or θ implies an increase in the other — the chain "
    "both lengthens its pull and steepens its angle as the current "
    "strengthens.")

T_B["2023-06-01:18"] = (
    "**Answer: the balloon's motion is Newton's three laws acting in "
    "sequence.** Start with the third law. As the air rushes backwards "
    "out of the open neck, the balloon exerts a backwards force on "
    "that air; by Newton's third law the air exerts an equal and "
    "opposite forwards force on the balloon, and it is this forwards "
    "push — the thrust — that drives the balloon along the string. "
    "Now the second law explains the speeding-up. While the forwards "
    "force on the balloon is greater than the resistive forces "
    "opposing it — the drag from the surrounding air and the friction "
    "where the straw rides the string — there is a resultant forwards "
    "force, and by Newton's second law a resultant force produces an "
    "acceleration in its own direction: the balloon's velocity "
    "increases from zero. The two competing forces are not fixed in "
    "size. As the balloon speeds up and deflates, the forwards thrust "
    "weakens while the resistive drag grows with speed, and the forces "
    "change until the resistive force equals the forwards force. That "
    "is where the first law takes over. With the forwards and "
    "backwards forces balanced, the resultant force on the balloon is "
    "zero, and by Newton's first law a body with no resultant force "
    "acting on it keeps moving at constant velocity: the acceleration "
    "falls to zero and the balloon travels on at its maximum speed. "
    "So the third law supplies the forwards force, the second law "
    "converts the early imbalance into acceleration from rest, and the "
    "first law fixes the final constant maximum velocity once the "
    "forces balance.")

T_B["2023-06-01:19-a"] = (
    "**Answer: 2.0 × 10⁴ W.** The useful work done lifting the load is "
    "the lifting force times the vertical distance: with the printed "
    "load weight of 4.4 × 10⁴ N raised through 15 m, the printed "
    "working evaluates ΔW = F Δx at 6.6 × 10⁵ J. The useful output "
    "power is that work divided by the lifting time: 6.6 × 10⁵ ÷ 70, "
    "which the printed working evaluates at 9.4 × 10³ W. The motor "
    "runs at the printed efficiency of 47%, and efficiency is the "
    "useful power output divided by the total power input, so the "
    "total input equals the output divided by 0.47; the printed "
    "working evaluates 9.4 × 10³ ÷ 0.47 at 2.0 × 10⁴ W. The input "
    "power is larger than the output because the fraction of the "
    "energy that the efficiency leaves out is wasted inside the motor.")

T_B["2023-06-01:19-b-i"] = (
    "**Answer: the counterweight must be moved further away from the "
    "tower.** The crane stays upright only while the total clockwise "
    "moment about the tower equals the total anticlockwise moment — "
    "the net moment about the tower must be zero. The anticlockwise "
    "moment is due to the counterweight on its side of the tower; the "
    "total clockwise moment is the sum of the moment from the beam's "
    "own weight, acting at the beam's centre of gravity, and the "
    "moment from the load. When the load is moved away from the tower "
    "its distance from the pivot grows, so its clockwise moment "
    "grows, while the beam's contribution stays fixed because the "
    "distance of the beam's centre of gravity remains the same. The "
    "clockwise side is now too heavy by the extra moment, and the "
    "only way to restore the balance is to grow the anticlockwise "
    "side to match: the counterweight's weight cannot change, so its "
    "distance from the tower needs to be increased until its moment "
    "again equals the enlarged clockwise total.")

T_B["2023-06-01:19-b-ii"] = (
    "**Answer: no — the crane would topple before the load reached "
    "the end of the beam.** Take moments about the tower, using "
    "moment = F x with each weight times its horizontal distance. The "
    "beam is uniform, so its centre of gravity sits at the middle of "
    "the 30 m beam — 7.0 m from the tower on the load side, the "
    "position the printed working identifies. The printed working "
    "balances the moments for the greatest load distance x that "
    "still holds the crane in equilibrium: 3.0 × 10⁴ × 7.0 + "
    "4.4 × 10⁴ × x = 1.1 × 10⁵ × 8.0. The anticlockwise side is the "
    "counterweight's 1.1 × 10⁵ × 8.0 = 8.8 × 10⁵ N m; the beam "
    "contributes 3.0 × 10⁴ × 7.0 = 2.1 × 10⁵ N m clockwise before "
    "the load adds anything; so the greatest load moment available "
    "for balance is 8.8 × 10⁵ − 2.1 × 10⁵ = 6.7 × 10⁵ N m, and "
    "dividing by the load weight gives x = 6.7 × 10⁵ ÷ 4.4 × 10⁴ = "
    "15.2 m. The end of the beam lies 22.0 m from the tower, so "
    "15.2 m < 22.0 m: the balance point falls short of the beam's "
    "end, and the printed working concludes the crane would topple if "
    "the load were moved to the end. The same verdict follows from "
    "the comparison the printed working offers the other way round: "
    "with the load at 22 m the clockwise side totals 1.18 × 10⁶ N m "
    "against a maximum anticlockwise moment of 8.8 × 10⁵ N m — the "
    "clockwise side wins by about 3.0 × 10⁵ N m, so the crane "
    "topples.")

T_B["2023-06-01:20-a"] = (
    "**Answer: the yield point is the stress value at which the "
    "material begins to undergo a sudden or large plastic "
    "deformation.** Below the yield point a loaded material deforms "
    "elastically and returns to its original shape when the load is "
    "removed; at and beyond the yield stress the material suddenly "
    "deforms plastically by a large amount, and the change no longer "
    "reverses when the load is taken off. The same statement can be "
    "made in strain terms: the yield point is the strain value beyond "
    "which the large, sudden plastic extension sets in. For the "
    "cable's safety the force must stay small enough that the cable "
    "material never reaches that stress.")

T_B["2023-06-01:20-b-i"] = (
    "**Answer: because the cable's tension on the harness is greater "
    "than the actor's weight, leaving a resultant force that points "
    "upwards.** Two forces act on the actor: his weight, vertically "
    "down, and the tension from the cable via the harness, vertically "
    "up. For him to leave the ground the upward force from the cable "
    "must be greater than the downward weight of the actor. When the "
    "upward force wins, the two forces do not cancel: there is a "
    "resultant — a net, unbalanced force — pointing upwards. By "
    "Newton's second law that resultant upwards force gives him an "
    "upwards acceleration, which is why he accelerates off the "
    "ground.")

T_B["2023-06-01:20-b-ii"] = (
    "**Answer: the tension is 917 N — about the 920 N of the printed "
    "show-that target.** The actor's weight follows from W = m g: the "
    "printed working evaluates 77 kg × 9.81 N kg⁻¹ = 755 N. While he "
    "accelerates upwards at 2.1 m s⁻², the resultant force on him is "
    "the tension minus the weight, and the second law fixes it: "
    "T − 755 N = 77 kg × 2.1 m s⁻². The printed working evaluates the "
    "right-hand side at 162 N, so the tension is 755 + 162 = 917 N, "
    "which to the two significant figures of the printed show-that "
    "target is about 920 N.")

T_B["2023-06-01:20-b-iii"] = (
    "**Answer: yes — it is safe.** The stress in the cable is the "
    "tension divided by its cross-sectional area. From the printed "
    "diameter of 7.6 × 10⁻³ m the area is π d² ÷ 4, which the printed "
    "working evaluates at 4.54 × 10⁻⁵ m². Dividing the tension from "
    "(b)(ii) by that area, the printed working evaluates the stress "
    "at 2.02 × 10⁷ Pa — 2.03 × 10⁷ Pa if the show-that value of the "
    "tension is carried through instead. The allowed stress is 15% of "
    "the yield-point stress: 0.15 × 2.5 × 10⁸ Pa, which the printed "
    "working evaluates at 3.75 × 10⁷ Pa. Comparing the two, 2.02 × "
    "10⁷ Pa is well below the allowed 3.75 × 10⁷ Pa — the printed "
    "working notes the cable stress is only about 8% of the yield "
    "stress — so the cable stays inside its safety margin and it is "
    "safe to lift the actor with the 2.1 m s⁻² acceleration.")

T_B["2023-06-01:20-c"] = (
    "**Answer: the work done to break the new cable is greater than "
    "the work done to break the original.** Two changes combine. "
    "First, the force needed: the breaking stress is the same for "
    "both cables, but the new cable has a greater diameter, so it has "
    "a greater cross-sectional area, and since stress = force ÷ area "
    "the greater area needs a greater force to reach the same "
    "breaking stress. Second, the extension: the new material has a "
    "smaller Young modulus, and a smaller modulus means a greater "
    "strain for the same stress; because the two cables are the same "
    "length, the greater strain means a greater extension at the "
    "breaking point. Up to breaking both materials obey Hooke's law, "
    "so the work done to break a cable is the elastic strain energy "
    "stored at the breaking point — the area under its force-extension "
    "graph, a half of the breaking force times the extension at "
    "break. For the new cable both factors grow: the force at break "
    "is greater and the extension at break is greater, so the area "
    "under the graph is greater, and the work done to break the new "
    "cable is greater than that for the original cable.")
