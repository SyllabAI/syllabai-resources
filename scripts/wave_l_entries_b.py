#!/usr/bin/env python3
"""T-OEQ-IAL-PHYSICS-1 Wave L (RUN-012) authored entries, part B: 2020-10
WPH11-01 questions 13-19 (25 entries: structured). S-L1 teaching content
only; every numeric token evidence-backed (problem/stem/MS/mark points/
choices/siblings) or a verified arithmetic chain. Parts 14, 16(a)(i) and
17(a)(iii) have no MS cell of their own (their official content rides the
sibling cells) and author from those siblings per the Wave-G law-3
evidence class. The 2020-10 paper is a reprint of 2020-06 (disclosed):
these entries are freshly worded against the 2020-10 staged sources."""

S_B = {}

S_B["2020-10-01:13-a"] = (
    "**Answer: X is the tension exerted by the aluminium wire on the "
    "flagpole, pulling it up toward the wall; Y is the contact force of "
    "the hinge, pushing on the flagpole at O; Z is the weight of the "
    "flagpole, acting vertically down through its centre of gravity.** A "
    "free-body diagram contains only the forces applied to the body by "
    "things outside it. A wire can only pull along its own length, so X "
    "is a tension. A hinge holds the pole at a fixed point and can push "
    "in whatever direction the loading demands, so Y is the hinge's "
    "reaction. Z is the Earth's gravitational pull \u2014 the one "
    "non-contact force on the diagram \u2014 drawn downward from the pole's "
    "centre of gravity. Together these three arrows are the complete "
    "external force set on the flagpole.")

S_B["2020-10-01:13-b"] = (
    "**Answer: the wire will not break \u2014 it needs to supply a moment of "
    "only 88.29 N m about the hinge, while at the 350 N breaking tension "
    "it could supply up to 350 \u00d7 0.2736 = 95.77 N m.** Taking moments "
    "about the hinge O by the principle of moments: the weight, "
    "15 kg \u00d7 9.81 = 147.15 N, hangs at the middle of the 1.2 m pole, "
    "0.6 m from O, so its clockwise moment is 15 \u00d7 9.81 \u00d7 0.6 = "
    "88.29 N m. The wire is fixed 0.8 m along the pole at 20\u00b0 to it, "
    "so its perpendicular lever arm is 0.8 \u00d7 sin 20\u00b0 = 0.2736 m. "
    "Equating the moments, the tension is 88.29 \u00f7 0.2736 = 322.7 N, "
    "under the 350 N limit \u2014 the same conclusion reached either through "
    "the tension or through the moment comparison.")

S_B["2020-10-01:14"] = (
    "**Answer: the acceleration starts at g because only the weight acts "
    "on the skydiver at exit; it decays toward zero as drag builds; it "
    "spikes downward (deceleration) when the parachute opens at t1; and "
    "it settles back to zero at the slower second terminal velocity "
    "before the landing at t2.** Straight after the jump her speed is "
    "zero, so the drag is zero and the full weight is the resultant: "
    "the downward acceleration is at its greatest. As she gains speed "
    "the air resistance grows with it, the downward resultant shrinks, "
    "and the acceleration eases toward zero \u2014 the first terminal "
    "velocity, reached when drag equals weight. At t1 the parachute "
    "opens and the drag suddenly exceeds the weight, so the resultant "
    "reverses to point upward: the acceleration goes negative and she "
    "slows. Slowing shrinks the drag again until it once more balances "
    "the weight \u2014 at a lower speed this time, which is why the second "
    "terminal velocity is lower \u2014 and the acceleration stays at zero "
    "through the steady drop to the landing at t2.")

S_B["2020-10-01:15-a-i"] = (
    "**Answer: so that the sphere has finished accelerating and is "
    "falling at its terminal velocity by the time it passes the top "
    "band.** Drag exists only while the sphere moves through the oil, "
    "so a sphere released at the surface begins its fall with no "
    "viscous force opposing the weight and therefore accelerates. It "
    "takes a certain distance of travel for that drag to build up to "
    "the point where it balances the weight and the fall becomes "
    "uniform. Timing from the surface would fold that early "
    "accelerating stretch into the measurement, so the recorded time "
    "would not describe steady motion. Placing the top band a short "
    "distance down leaves the transient above the timed section, so "
    "the timing captures only the constant terminal velocity that the "
    "viscosity calculation needs.")

S_B["2020-10-01:15-a-ii"] = (
    "**Answer: the third band turns the timing into a test of its own "
    "assumption: two separate distances can be timed, their velocities "
    "compared, and an average taken.** With three bands the fall is "
    "timed over more than one distance, so a mean value for the time \u2014 "
    "and hence the speed \u2014 can be calculated rather than relying on a "
    "single reading. More valuable still, if the sphere truly moves at "
    "terminal velocity the two sections must give the same velocity; "
    "any disagreement reveals that the sphere is still accelerating, "
    "which would invalidate the constant-velocity assumption behind "
    "the whole experiment. So the extra band earns its place either "
    "as a precision improvement through averaging or as a consistency "
    "check on whether terminal velocity has actually been achieved.")

S_B["2020-10-01:15-b-i"] = (
    "**Answer: the weight of the solid sphere.** The sphere's volume is "
    "4\u03c0r\u00b3/3; multiplying by the density \u03c1s of the material of which "
    "the sphere is made gives its mass, and multiplying the mass by g "
    "converts it into the gravitational force on it \u2014 its weight. Each "
    "factor tells the same story: the cubed radius constructs the "
    "volume, the sphere's own density turns volume into mass, and g "
    "turns mass into weight. This is the downward force in the "
    "equilibrium the experiment arranges at terminal velocity.")

S_B["2020-10-01:15-b-ii"] = (
    "**Answer: the upthrust \u2014 the weight of the oil that the sphere "
    "displaces.** The identical spherical volume, this time multiplied "
    "by the oil's density \u03c1o, is the mass of oil pushed aside by the "
    "submerged sphere, and multiplying by g gives the weight of that "
    "displaced oil. By Archimedes' principle, that is exactly the "
    "upward force the oil exerts on the submerged sphere. The "
    "expression is therefore the upward member of the force balance, "
    "opposing the sphere's weight alongside the viscous drag.")

S_B["2020-10-01:15-b-iii"] = (
    "**Answer: the viscous drag \u2014 the resistive force with which the "
    "oil opposes the sphere's motion through it.** The expression is "
    "Stokes' law for a sphere: 6\u03c0r\u03b7v, the drag on a sphere of radius "
    "r moving at speed v through a fluid of viscosity \u03b7. The drag "
    "increases with the sphere's size, with how viscous the oil is, "
    "and with the speed of the fall. In this experiment it is the "
    "force that, together with the upthrust, grows to balance the "
    "sphere's weight and so produces the constant terminal velocity.")

S_B["2020-10-01:15-b-iv"] = (
    "**Answer: the strongest candidate is that the oil was warmer than "
    "the stated 24 \u00b0C during the student's measurements.** Liquid "
    "viscosity drops quickly as temperature rises: warmer oil flows "
    "more freely and drags less on the sphere, so the sphere's "
    "terminal velocity would have been faster than it should be and "
    "the viscosity computed from it would fall below the accepted "
    "41 mPa s. Measurement-side causes would act the same way: a "
    "diameter measured smaller than the true diameter, a time "
    "measured shorter than the true time, or a band separation "
    "measured larger than the true separation each drag the "
    "calculated viscosity downward.")

S_B["2020-10-01:16-a-i"] = (
    "**Answer: point K marks the limit of proportionality.** Below K "
    "the graph is a straight line through the origin, meaning force "
    "and extension grow in strict proportion \u2014 Hooke's law holds. At "
    "K the curve first departs from that straight line, so beyond it "
    "equal extra forces no longer produce equal extra extensions. K "
    "is therefore the end of the linear region, not the end of "
    "elasticity itself \u2014 the spring still recovers from loads a bit "
    "past K, and the point where that stops is the later point L.")

S_B["2020-10-01:16-a-ii"] = (
    "**Answer: point L is the elastic limit.** Loading past L changes "
    "the spring's behaviour permanently: once the deforming force is "
    "removed, the spring does not return to its original length \u2014 it "
    "keeps a permanent stretch, having been plastically deformed. Up "
    "to L the behaviour is still elastic: remove the load and all of "
    "the extension disappears as the spring recovers. L is thus the "
    "boundary between the reversible region and the irreversible "
    "region of the spring's behaviour, and any load beyond L damages "
    "the spring's usefulness as a calibrated device.")

S_B["2020-10-01:16-a-iii"] = (
    "**Answer: because the spring has been altered \u2014 its spring "
    "constant is smaller when unloading than it was when loading.** "
    "The gradient of a force-extension graph is the spring constant, "
    "so a changed gradient is a changed stiffness. The first loading "
    "took the spring beyond its elastic limit, plastically "
    "deforming it: the coils and the material's internal structure "
    "no longer recover, leaving a spring that stretches further for "
    "each unit of force. It is the spring constant that has changed, "
    "not the Young modulus \u2014 the material-level stiffness measure "
    "is not what a whole-spring graph reads \u2014 and the smaller "
    "unloading gradient records the permanently altered state.")

S_B["2020-10-01:16-b"] = (
    "**Answer: the graph keeps its shape and gradient but starts from "
    "a positive extension where the force is zero.** Omitting the "
    "subtraction adds the same constant \u2014 the original length \u2014 to "
    "every extension reading, so each plotted point carries the "
    "offset. The relation between force and change of extension is "
    "untouched, so the plotted line is as straight and as steep as "
    "the correct one. The difference is purely a shift along the "
    "extension axis: at zero force the plotted extension equals the "
    "original length rather than zero, so the whole line sits to the "
    "right of where it belongs.")

S_B["2020-10-01:16-c"] = (
    "**Answer: in series, one force stretches two identical springs, "
    "so each extends as much as a single spring would and the total "
    "extension doubles \u2014 halving the effective stiffness.** The "
    "tension is the same at every point of the chain, so the same "
    "force acts through both springs, and identical springs under "
    "identical force extend identically. The combined arrangement "
    "therefore stretches twice as far as one spring under the same "
    "load. Since the spring constant is defined through F = k\u0394x, "
    "doubling the extension produced by a given force is exactly "
    "saying the combination's k is half of a single spring's \u2014 "
    "equivalently, only half the force would achieve a given total "
    "extension.")

S_B["2020-10-01:17-a-i"] = (
    "**Answer: the flare climbs away from the launch position at an "
    "initial angle of roughly 30\u00b0 to the horizontal and follows a "
    "parabolic shape to a single peak before falling to the sea.** "
    "That is the signature of projectile motion: horizontally the "
    "flare keeps a constant velocity, while vertically gravity "
    "steadily bends the motion \u2014 first slowing the climb to nothing "
    "at the top, then accelerating the descent. Steady horizontal "
    "motion compounded with uniformly changing vertical motion "
    "traces exactly a parabola. The sketch should leave the \u00d7 "
    "launch position rising at about 30\u00b0, peak once, and steepen on "
    "the way down, symmetric about the highest point.")

S_B["2020-10-01:17-a-ii"] = (
    "**Answer: only the vertical part of the launch velocity fights "
    "gravity, and at the top of the flight it is zero. Taking upward "
    "as positive, the vertical equation of motion gives "
    "(u sin 30\u00b0)\u00b2 = 2 \u00d7 9.81 \u00d7 42 = 824.04, so the vertical "
    "component is u sin 30\u00b0 = 28.7 m s\u207b\u00b9.** The full launch speed "
    "follows on dividing by sin 30\u00b0: u = 57.4 m s\u207b\u00b9, which rounds "
    "to the guide value of about 60 m s\u207b\u00b9. The 42 m maximum height "
    "is reached entirely by the vertical component u sin 30\u00b0; the "
    "horizontal component costs nothing against gravity and plays "
    "no role in reaching the peak.")

S_B["2020-10-01:17-a-iii"] = (
    "**Answer: yes \u2014 the flare is still within range of the rescue "
    "boat when it splashes down.** The horizontal velocity component "
    "is constant at 57.4 \u00d7 cos 30\u00b0 = 49.7 m s\u207b\u00b9. The vertical "
    "motion fixes the flight time: solving 0 = 28.7 \u00d7 t \u2212 0.5 \u00d7 "
    "9.81 \u00d7 t\u00b2 gives t = 5.85 s. The flare therefore travels "
    "49.7 \u00d7 5.85 = 291 m horizontally before hitting the sea. The "
    "rescue boat is 8.2 km from the distressed boat, so once the "
    "flare has covered its 291 m it is still about 7.9 km short of "
    "the rescue boat \u2014 inside the 8.0 km visibility limit, so the "
    "flare can be seen from the rescue boat.")

S_B["2020-10-01:17-b"] = (
    "**Answer: that air resistance can be neglected for the flare.** "
    "Every step of the (a)(iii) calculation treats the flare as a "
    "pure projectile: the vertical motion carries the constant "
    "acceleration g downward, and the horizontal motion keeps its "
    "velocity fixed because no horizontal force is modelled. Real "
    "drag would bleed speed from the flare both vertically and "
    "horizontally, shortening the range and the flight time, so the "
    "visible-range conclusion depends on the drag being small "
    "enough to ignore over the 291 m flight. Naming that assumption "
    "\u2014 air resistance ignored or negligible \u2014 is what makes the "
    "projectile model legitimate here.")

S_B["2020-10-01:18-a"] = (
    "**Answer: momentum conservation decides the disc's speed.** The "
    "mallet arrives with 0.17 \u00d7 1.6 = 0.272 kg m s\u207b\u00b9 of momentum "
    "and leaves with 0.17 \u00d7 0.3 = 0.051 kg m s\u207b\u00b9, so the disc has "
    "carried off the difference: 0.272 \u2212 0.051 = 0.221 kg m s\u207b\u00b9. "
    "With the disc's mass at 0.035 kg, its speed is 0.221 \u00f7 0.035 = "
    "6.3 m s\u207b\u00b9, directed forward.** The mallet's loss is exactly "
    "the disc's gain over the brief contact, during which "
    "frictional forces are too small to matter; the much lighter "
    "disc takes the same momentum at the higher speed.")

S_B["2020-10-01:18-b"] = (
    "**Answer: the frictional force is about 6.6 N.** The disc starts "
    "up the ramp with kinetic energy \u00bd \u00d7 0.035 \u00d7 5.0 \u00d7 5.0, "
    "which works out at 0.44 J. Climbing 6.5 cm along a 30\u00b0 ramp "
    "lifts it 0.065 \u00f7 2 = 0.0325 m vertically, and that height "
    "stores 0.035 \u00d7 9.81 \u00d7 0.0325 = 0.0112 J of gravitational "
    "potential energy. The remainder of the initial energy is "
    "dissipated against friction along the 6.5 cm path: "
    "0.44 \u2212 0.0112 = 0.43 J of work done against friction, so the "
    "frictional force is 0.43 \u00f7 0.065 = 6.6 N.** The energy audit "
    "is the whole argument: what the motion starts with turns "
    "either into height or into heat against friction, and the "
    "friction share over the distance travelled fixes the force.")

S_B["2020-10-01:19-a-i"] = (
    "**Answer: a longer unsupported span \u2014 a greater distance between "
    "the pylons.** With the towers set further apart, the same cable "
    "hangs as a longer span between fewer supports, and it must dip "
    "further before the tension at its ends can hold the greater "
    "span up. Anything that loads the cable more heavily between "
    "the same two pylons acts the same way: a greater weight, mass "
    "or density per metre of the cable means more downward pull "
    "for the two support tensions to carry, and the sag deepens to "
    "give those tensions more vertical leverage. A longer span or "
    "a heavier cable each deepen the sag.")

S_B["2020-10-01:19-a-ii"] = (
    "**Answer: the weight is carried by the vertical components of "
    "the two end tensions: Mg = 2T sin \u03b8, with \u03b8 the angle at the "
    "pylons. A deeper sag means a larger \u03b8, hence a larger sin \u03b8, "
    "so a smaller T suffices.** The cable's weight does not change, "
    "so the product T sin \u03b8 must keep matching the same Mg. As the "
    "sag deepens the cable's ends steepen, \u03b8 grows, and sin \u03b8 grows "
    "with it; for the product to stay fixed, T must fall. A taut "
    "cable has a small \u03b8 and must pay for its flatness with a very "
    "large tension; a slack cable buys vertical support through "
    "direction rather than size. That trade is why the tension "
    "decreases as the sag increases.")

S_B["2020-10-01:19-b-i"] = (
    "**Answer: the Young modulus is the gradient of the linear "
    "portion of the stress-strain graph \u2014 the region running from 0 "
    "to 300 MPa.** Taking stress and strain readings along that "
    "straight region and dividing gives E steel between 1.5 \u00d7 10\u00b9\u00b9 "
    "Pa and 1.8 \u00d7 10\u00b9\u00b9 Pa, the spread reflecting where on the line "
    "the readings are taken; a tangent drawn from the origin "
    "returns the same value. The guide value of about 2 \u00d7 10\u00b9\u00b9 Pa "
    "is that same stiffness quoted to a single significant figure.")

S_B["2020-10-01:19-b-ii"] = (
    "**Answer: one span of cable carries 0.62 \u00d7 270 = 167.4 N of "
    "tension, using the tension per metre and the 270 m pylon "
    "spacing.** Spreading that force over the strand's "
    "cross-sectional area of 2.3 \u00d7 10\u207b\u2076 m\u00b2 gives the working "
    "stress: 167.4 \u00f7 2.3 = 72.8 in units of MPa once the "
    "micro-squared area is accounted for \u2014 about 70 MPa, as the "
    "guide value suggests. The result also confirms the strand "
    "sits comfortably inside the proportional region of the steel "
    "graph at this working stress.")

S_B["2020-10-01:19-b-iii"] = (
    "**Answer: the two metals split the work \u2014 the steel core "
    "supplies stiffness so the cable neither stretches nor sags "
    "much, while the aluminium strands supply the conductivity.** "
    "At the 70 MPa working stress the steel graph reads a strain of "
    "only 0.0005, so a steel member would stretch 0.0005 \u00d7 270 = "
    "0.135 m over the span \u2014 quoted as 0.14 m \u2014 while the "
    "aluminium strand stretches 0.95 m under the same conditions, "
    "nearly seven times as much. A pure aluminium cable would "
    "therefore sag far more between pylons; a steel core, taking "
    "much of the load at a fraction of the stretch, stiffens the "
    "whole cable and cuts the total extension and sag. Wrapping "
    "that core in aluminium keeps the conduction and the lightness "
    "that steel cannot provide, so the composite cable is both "
    "stiff enough and a good conductor.")
