#!/usr/bin/env python3
"""T-OEQ-IAL-PHYSICS-1 Wave K (RUN-011) authored entries, part B: 2020-06
WPH11-01 questions 13-19 (25 entries: structured). S-L1 teaching content
only; every numeric token evidence-backed (problem/stem/MS/mark points/
choices/siblings) or a verified arithmetic chain. Parts 14, 16(a)(i) and
17(a)(iii) have no MS cell of their own (their official content rides the
sibling cells) and author from those siblings per the Wave-G law-3
evidence class."""

S_B = {}

S_B["2020-06-01:13-a"] = (
    "**Answer: X is the tension in the aluminium wire pulling the "
    "flagpole toward the wall; Y is the push (reaction) of the hinge on "
    "the flagpole at O; Z is the weight of the flagpole, the gravitational "
    "pull acting down through its centre of gravity.** A free-body "
    "diagram shows only the external forces acting on the body itself. "
    "The wire can only pull, so X is a tension directed along the wire "
    "away from the pole. The hinge supports the pole and can push in any "
    "direction the wall requires, so Y is the contact force at the "
    "hinge. Z is the weight, the one non-contact force in the diagram, "
    "drawn vertically downward from the pole's centre of gravity. "
    "Labelled that way, the three arrows are the complete set of forces "
    "exerted on the flagpole by the wire, the hinge and the Earth.")

S_B["2020-06-01:13-b"] = (
    "**Answer: no \u2014 the wire will not break: the tension works out at "
    "about 322.7 N, below the 350 N breaking value.** Take moments about "
    "the hinge O, using the principle of moments. The weight of the "
    "flagpole and flag, 15 kg \u00d7 9.81 = 147.15 N, acts at the centre of "
    "the 1.2 m pole, 0.6 m from O, giving a clockwise moment of "
    "15 \u00d7 9.81 \u00d7 0.6 = 88.29 N m. The wire, attached 0.8 m from the "
    "wall at 20\u00b0 to the pole, supplies an anticlockwise moment of "
    "T \u00d7 0.8 \u00d7 sin 20\u00b0 \u2014 only the component of T perpendicular to the "
    "pole turns it, and 0.8 \u00d7 sin 20\u00b0 = 0.2736 m is the perpendicular "
    "lever arm. Setting the moments equal, 88.29 \u00f7 0.2736 = 322.7 N. "
    "That is comfortably below 350 N, so the wire survives; the "
    "comparison can also be made in moments, since the greatest moment "
    "the wire could supply before breaking is 350 \u00d7 0.2736 = 95.77 N m, "
    "still larger than the 88.29 N m the weight demands.")

S_B["2020-06-01:14"] = (
    "**Answer: the graph starts at g because the skydiver begins from "
    "rest with only weight acting, then falls toward zero as drag grows, "
    "dips sharply negative when the parachute opens at t1, and returns "
    "to zero at a lower speed \u2014 the second, slower terminal velocity \u2014 "
    "before landing at t2.** At the moment of exit the vertical speed is "
    "zero, so the air resistance is zero and the resultant force is the "
    "full weight: the acceleration is a maximum, g downward. As she "
    "speeds up, the air resistance grows with speed, the downward "
    "resultant shrinks, and the acceleration falls smoothly toward "
    "zero: the forces are then balanced and the first, faster terminal "
    "velocity is reached. Opening the parachute at t1 suddenly makes the "
    "air resistance greater than the weight, so the resultant points "
    "upward: the acceleration flips negative and the skydiver "
    "decelerates. As her speed falls, the drag falls with it, until "
    "drag and weight balance again \u2014 the second terminal velocity, "
    "lower than the first because the balance now happens at a smaller "
    "speed. The acceleration then stays at zero through the steady "
    "descent to landing at t2.")

S_B["2020-06-01:15-a-i"] = (
    "**Answer: so that the sphere has already reached its terminal "
    "velocity by the time it reaches the top band.** A sphere released "
    "at the surface starts with no viscous drag acting, because drag "
    "only appears once the sphere moves through the oil. It therefore "
    "accelerates at first, and it needs some distance of travel through "
    "the oil before the growing drag builds up to balance the weight \u2014 "
    "that is where the falling becomes constant-velocity motion. If the "
    "top band sat at the surface itself, the timed run would include "
    "this early accelerating stage, and the measured time would not "
    "correspond to steady motion. Placing the band a short distance "
    "down lets the transient part of the fall happen above the timed "
    "section, so the timing measures the uniform terminal velocity the "
    "viscosity calculation depends on.")

S_B["2020-06-01:15-a-ii"] = (
    "**Answer: a third band makes the timing self-checking \u2014 it lets "
    "the student compare the average velocities over two separate "
    "distances and so confirm that terminal velocity really has been "
    "reached.** With three bands there are two timed sections instead "
    "of one, so more than one distance can be timed for the same fall. "
    "An average value for the time, and hence for the speed, can then "
    "be calculated across the sections, which improves the precision of "
    "the result. More importantly, if the sphere has genuinely reached "
    "terminal velocity, the two sections must yield the same velocity; "
    "a disagreement between them would show that the sphere was still "
    "accelerating, warning the student that the constant-velocity "
    "assumption behind the viscosity calculation is not yet valid. "
    "Either benefit \u2014 averaging for precision, or the consistency check "
    "for the terminal-velocity assumption \u2014 justifies adding the band.")

S_B["2020-06-01:15-b-i"] = (
    "**Answer: the weight of the solid sphere.** The volume of a sphere "
    "is 4\u03c0r\u00b3/3, and multiplying that volume by the density \u03c1s of the "
    "sphere's material gives its mass; multiplying the mass by g turns "
    "it into the gravitational force on the sphere \u2014 its weight. Every "
    "factor in the expression points to that reading: the cube of the "
    "radius builds the volume, the sphere's density converts volume to "
    "mass, and g converts mass to weight. This is the downward force in "
    "the force balance the experiment sets up.")

S_B["2020-06-01:15-b-ii"] = (
    "**Answer: the weight of the oil displaced by the sphere \u2014 in other "
    "words, the upthrust.** The same spherical volume, 4\u03c0r\u00b3/3, filled "
    "this time with the oil's density \u03c1o, is exactly the mass of oil "
    "the submerged sphere has pushed out of the way, and multiplying by "
    "g gives the weight of that displaced oil. That is precisely what "
    "Archimedes' principle calls the upthrust: the upward force the "
    "fluid exerts on a submerged body equals the weight of the fluid "
    "the body displaces. So the expression is the upward member of the "
    "force balance, opposing the sphere's weight.")

S_B["2020-06-01:15-b-iii"] = (
    "**Answer: the viscous drag on the sphere \u2014 the frictional force "
    "the oil exerts on it as it moves through the fluid.** The "
    "expression is Stokes' law itself: for a sphere of radius r moving "
    "at speed v through a fluid of viscosity \u03b7, the drag force is "
    "6\u03c0r\u03b7v. It grows with the sphere's size, with the oil's stickiness "
    "and with the speed \u2014 faster motion stirs the fluid layers harder "
    "and so meets more resistance. In the experiment this is the "
    "upward-acting resistive force that, together with the upthrust, "
    "balances the sphere's weight once terminal velocity is reached.")

S_B["2020-06-01:15-b-iv"] = (
    "**Answer: the most likely reason is that the oil was warmer than "
    "the printed 24 \u00b0C when the student took the readings.** The "
    "viscosity of a liquid falls as its temperature increases, because "
    "warmer oil flows more freely and exerts less drag on the sphere; "
    "if the oil in the cylinder had warmed above 24 \u00b0C, the measured "
    "terminal velocity would have been faster than the accepted-value "
    "experiment, driving the calculated viscosity below the accepted "
    "41 mPa s. Alternative measurement-side explanations exist: the "
    "measured diameter of the sphere could have been less than its "
    "true value, the measured time could have been shorter than the "
    "true time, or the distance between the bands could have been "
    "measured as greater than the true distance \u2014 each of these shifts "
    "the calculated viscosity downward in the same way.")

S_B["2020-06-01:16-a-i"] = (
    "**Answer: point K is the limit of proportionality.** Up to K the "
    "graph is a straight line through the origin: the force is "
    "proportional to the extension, and Hooke's law is obeyed. At K "
    "the graph first bends away from that straight line, so beyond K "
    "the force is no longer proportional to the extension \u2014 equal "
    "steps of force no longer produce equal steps of extension. K "
    "therefore marks exactly where the linear, Hooke's-law region "
    "ends; it is not the point where the spring loses its elasticity "
    "altogether, which is the later point L.")

S_B["2020-06-01:16-a-ii"] = (
    "**Answer: point L is the elastic limit.** Beyond L the spring "
    "behaves plastically: it no longer returns to its original length "
    "when the deforming force is removed, and the permanent stretch "
    "stays in the spring \u2014 it has been permanently deformed. Below L, "
    "by contrast, the spring is still elastic: once the load is taken "
    "off, all the extension disappears and the spring recovers its "
    "original length. That is the significance of L: it is the "
    "boundary between reversible, elastic behaviour and irreversible, "
    "plastic behaviour, and loading a spring past L damages its "
    "calibration for future use.")

S_B["2020-06-01:16-a-iii"] = (
    "**Answer: because the spring's stiffness has changed \u2014 its spring "
    "constant is smaller on unloading than it was on loading.** The "
    "gradient of a force-extension graph is the spring constant, so a "
    "different gradient means the spring constant itself is different "
    "on the way down. The earlier loading pushed the spring past its "
    "elastic limit, so it was plastically deformed: the coil spacing "
    "and the material's internal structure were altered, leaving the "
    "spring permanently easier to stretch per unit force. It is not "
    "the Young modulus being read here \u2014 for a whole spring the "
    "relevant stiffness measure is the spring constant \u2014 and the "
    "smaller unloading gradient records the spring's altered, "
    "damaged state.")

S_B["2020-06-01:16-b"] = (
    "**Answer: the graph keeps exactly the same shape but is shifted to "
    "the right, starting from a positive extension at zero force.** "
    "Forgetting to subtract the original length adds that constant "
    "original length to every recorded extension, so each plotted "
    "extension is the true extension plus the same fixed offset. The "
    "physics is untouched \u2014 equal force steps still give equal "
    "extension steps \u2014 so the line has the same gradient and the same "
    "straight-line character as the correct graph. What changes is the "
    "starting point: at zero force the plotted extension is not zero "
    "but the original length of the spring, so the whole line sits "
    "displaced along the extension axis with the same slope as "
    "before.")

S_B["2020-06-01:16-c"] = (
    "**Answer: because the same load stretches two identical springs "
    "in a row, so the total extension doubles and the combination is "
    "half as stiff.** The same force acts through both springs \u2014 the "
    "tension is the same at every point of the chain \u2014 and since the "
    "springs are identical, each one extends by the same amount it "
    "would individually under that force. The combined extension is "
    "therefore twice the single-spring extension. With F = k\u0394x for a "
    "spring, the stiffness is inversely proportional to the extension "
    "produced by a given force: doubling the extension for the same "
    "force halves the effective spring constant of the arrangement. "
    "Equivalently, only half the force would be needed to give the "
    "pair the same total extension that one spring alone would take.")

S_B["2020-06-01:17-a-i"] = (
    "**Answer: the path leaves the launch position at an initial angle "
    "of about 30\u00b0 above the horizontal and curves with a parabolic "
    "shape, rising to a single maximum and descending to the sea.** A "
    "projectile launched at an "
    "angle follows this shape: horizontally it moves at a constant "
    "velocity, while vertically gravity first slows the upward motion "
    "to a stop at the top of the flight and then speeds up the "
    "downward motion. The combination of steady horizontal motion and "
    "uniformly changing vertical motion is precisely a parabola. The "
    "curve should leave the launch position \u00d7 climbing at roughly "
    "30\u00b0, as the answer to the next part confirms for the launch "
    "speed, and should fall toward the sea with the same steepening "
    "shape, symmetric about the highest point.")

S_B["2020-06-01:17-a-ii"] = (
    "**Answer: at the top of the flight the vertical velocity is "
    "momentarily zero, so taking upward as positive: 0 = (u sin 30\u00b0)\u00b2 "
    "\u2212 2 \u00d7 9.81 \u00d7 42. Rearranged, the launch's vertical component "
    "obeys (u sin 30\u00b0)\u00b2 = 2 \u00d7 9.81 \u00d7 42 = 824.04, so u sin 30\u00b0 = "
    "28.7 m s\u207b\u00b9 \u2014 the vertical part of the launch velocity that "
    "delivers the 42 m maximum height against gravity. Dividing by "
    "sin 30\u00b0 recovers the full launch speed: u = 57.4 m s\u207b\u00b9, which "
    "rounds to the guide value of about 60 m s\u207b\u00b9. The key step is "
    "seeing that only the vertical component, u sin 30\u00b0, is governed "
    "by the vertical equation of motion; the horizontal component "
    "plays no part in reaching the maximum height.")

S_B["2020-06-01:17-a-iii"] = (
    "**Answer: yes \u2014 the flare stays within sight of the rescue boat.** "
    "The horizontal component of the launch velocity is constant: "
    "57.4 \u00d7 cos 30\u00b0 = 49.7 m s\u207b\u00b9. The time of flight comes from the "
    "vertical motion, 0 = 28.7 \u00d7 t \u2212 0.5 \u00d7 9.81 \u00d7 t\u00b2, which gives "
    "t = 5.85 s from launch to splash-down. The horizontal distance "
    "the flare covers is then 49.7 \u00d7 5.85 = 291 m, so it flies about "
    "291 m toward the rescue boat before hitting the sea. The boat "
    "was 8.2 km away, so at splash-down the flare is still 7.9 km "
    "from the rescue boat \u2014 the 291 m flight has eaten only a sliver "
    "of the 8.2 km gap \u2014 which is less than the 8.0 km maximum "
    "distance at which the flare is visible. The flare therefore "
    "travels far enough to be seen from the rescue boat.")

S_B["2020-06-01:17-b"] = (
    "**Answer: that air resistance on the flare is negligible.** The "
    "whole calculation treats the flare as a projectile under gravity "
    "alone: the vertical motion uses the constant downward "
    "acceleration g, and the horizontal motion keeps its constant "
    "velocity precisely because no horizontal force acts. Real drag "
    "would rob the flare of horizontal speed and shorten both its "
    "range and its flight time, so the conclusion in (a)(iii) rests "
    "on the assumption that the drag is small enough to ignore over "
    "the 291 m flight. Stating that assumption \u2014 air resistance "
    "ignored, or negligible \u2014 is what makes the projectile model a "
    "fair description of this flare.")

S_B["2020-06-01:18-a"] = (
    "**Answer: momentum is conserved in the impact with the disc: the "
    "total momentum before equals the total momentum after.** Before "
    "the hit, only the mallet moves: 0.17 \u00d7 1.6 = 0.272 kg m "
    "s\u207b\u00b9 of momentum, all of it forward. After the hit the mallet "
    "keeps 0.17 \u00d7 0.3 = 0.051 kg m s\u207b\u00b9, so the disc must carry the "
    "rest: 0.272 \u2212 0.051 = 0.221 kg m s\u207b\u00b9. The disc's mass is "
    "0.035 kg, so its speed is 0.221 \u00f7 0.035 = 6.3 m s\u207b\u00b9, in the "
    "forward direction. The mallet slows from 1.6 to 0.3 m s\u207b\u00b9 "
    "because it has delivered momentum to the disc; the disc, being "
    "much lighter, takes that momentum at a much higher speed. "
    "Frictional forces are negligible over the brief contact, so the "
    "total momentum before and after the collision is the same.")

S_B["2020-06-01:18-b"] = (
    "**Answer: the frictional force is about 6.6 N.** At the bottom of "
    "the ramp the disc's kinetic energy is \u00bd \u00d7 0.035 \u00d7 5.0 \u00d7 5.0, "
    "which works out at 0.44 J. Climbing 6.5 cm up the 30\u00b0 ramp raises it through a "
    "vertical height of 0.065 \u00f7 2 = 0.0325 m, since sin 30\u00b0 = \u00bd, so "
    "the gain in gravitational potential energy is 0.035 \u00d7 9.81 \u00d7 "
    "0.0325 = 0.0112 J. The rest of the kinetic energy is spent "
    "working against friction over the 6.5 cm path: 0.44 \u2212 0.0112 = "
    "0.43 J of work done against the frictional force. Since work "
    "done is force times distance, the frictional force is "
    "0.43 \u00f7 0.065 = 6.6 N. Energy conservation does the whole job: "
    "what the motion starts with either becomes height or is "
    "dissipated by friction, and the friction share, divided by the "
    "distance travelled up the ramp, is the frictional force.")

S_B["2020-06-01:19-a-i"] = (
    "**Answer: a greater distance between the pylons \u2014 a longer "
    "unsupported span of cable.** With the towers placed further "
    "apart, the same weight of cable hangs between fewer supports, "
    "and the cable must dip further below the line of support before "
    "the tension in it can hold that longer span up. The same effect "
    "follows from any change that loads the cable more heavily "
    "between the same pylons: a greater weight, mass or density of "
    "the cable per metre means more downward pull for the two "
    "support tensions to balance, and the sag grows to give those "
    "tensions a larger vertical component. Either a longer span or a "
    "heavier cable increases the sag.")

S_B["2020-06-01:19-a-ii"] = (
    "**Answer: the weight is held up by the vertical components of "
    "the tension at the two supports: Mg = 2T sin \u03b8, where \u03b8 is the "
    "angle the cable makes with the horizontal at the pylons.** As "
    "the sag increases, the cable hangs more steeply at its ends, so "
    "\u03b8 \u2014 and with it sin \u03b8 \u2014 increases. The weight of the cable is "
    "fixed, so the product T sin \u03b8 must stay equal to the same Mg; "
    "with sin \u03b8 grown, T itself must shrink for the product to hold "
    "constant. A slack, strongly sagging cable therefore leans on "
    "direction rather than size \u2014 a larger vertical component per "
    "newton of tension \u2014 while a taut cable, with a small \u03b8, needs a "
    "much larger tension to supply the same vertical support. That "
    "is why the tension decreases as the sag increases.")

S_B["2020-06-01:19-b-i"] = (
    "**Answer: the Young modulus is the gradient of the straight, "
    "proportional region of the stress-strain graph \u2014 the region from "
    "0 up to 300 MPa.** Reading the stress and strain over that "
    "linear region and dividing stress by strain gives E steel = "
    "1.5 \u00d7 10\u00b9\u00b9 Pa to 1.8 \u00d7 10\u00b9\u00b9 Pa, depending on exactly where on "
    "the line the readings are taken; a tangent from the origin "
    "gives the same result. The printed guide value of about "
    "2 \u00d7 10\u00b9\u00b9 Pa is the same quantity to one significant figure: "
    "steel's stiffness is of that order, and the graph's gradient "
    "confirms it.")

S_B["2020-06-01:19-b-ii"] = (
    "**Answer: the tension in a span is the tension per metre times "
    "the span: 0.62 \u00d7 270 = 167.4 N.** Dividing that force by the "
    "cross-sectional area of one steel strand, 2.3 \u00d7 10\u207b\u2076 m\u00b2, gives "
    "the stress it carries: 167.4 \u00f7 2.3 = 72.8 in units of MPa once "
    "the micro-metre-squared area is accounted for \u2014 about 70 MPa, "
    "the guide value. The working stress comes out as 72.8 MPa, "
    "comfortably consistent with about 70 MPa, and small enough "
    "that the strand stays far inside the proportional region of "
    "the steel graph.")

S_B["2020-06-01:19-b-iii"] = (
    "**Answer: steel and aluminium divide the roles \u2014 the steel core "
    "provides the stiffness that keeps the cable's stretch and sag "
    "small, while the aluminium strands carry the conductivity that "
    "is the point of the cable.** Under the same working stress of "
    "70 MPa, the strain of steel read from the graph is only "
    "0.0005, so over the 270 m span a steel member would stretch "
    "just 0.14 m; the aluminium strand, stretched by 0.95 m under "
    "the same conditions, extends nearly seven times further. A "
    "cable built only from aluminium would therefore sag much more "
    "between pylons, while a core of steel takes much of the load "
    "with far less extension, stiffening the whole cable and "
    "reducing the total extension and sag. Surrounding that core "
    "with aluminium keeps the excellent conduction and lightness "
    "that steel alone cannot offer: the combination is strong, "
    "stiff enough, and still a good conductor.")
