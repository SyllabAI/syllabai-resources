#!/usr/bin/env python3
"""T-OEQ-IAL-PHYSICS-1 Wave P (RUN-016) authored entries, part B: 2022-01
WPH11-01 questions 13-18 (18 structured entries, including the *14 QWC
response). S-L1 teaching content only; every numeric token evidence-backed
(problem/stem/MS/choices/siblings) or a verified arithmetic chain, in the
established Wave-G..O authoring style with the V4 scanner grammar applied.
The part the converter serves as answer_status unmatched (*14) is authored
from the grading evidence the flattened stream preserves in its sibling
part's ledgered content, exactly like the unmatched parts of the landed
slices."""

S_B = {}

S_B["2022-01-01:13-a"] = (
    "**Answer: the tension is about 1.3 \u00d7 10\u00b3 N (1 343 N exactly).** The "
    "climber hangs in equilibrium, so the vertical components of the two "
    "tensions must together carry the whole weight. Each tension makes "
    "76\u00b0 with the vertical, so its vertical component is T cos 76\u00b0, and "
    "there are two of them: 650 N = 2 \u00d7 T cos 76\u00b0. Rearranging: T = \u00bd "
    "\u00d7 650 N \u00f7 cos 76\u00b0 = 1 343 N, which to two significant figures is "
    "1.3 \u00d7 10\u00b3 N as the question requires. The shallow angle matters: "
    "cos 76\u00b0 is small, so each rope must pull with a tension "
    "considerably larger than half the weight \u2014 most of each tension "
    "pulls the two anchor points toward each other horizontally, and "
    "only a small fraction of it lifts the climber.")

S_B["2022-01-01:13-b-i"] = (
    "**Answer: the strain in the rope is 0.031 (about 3 percent).** The "
    "climber hangs at the middle of the span, so each half of the rope "
    "stretches from its anchor to the midpoint. Geometry gives the "
    "stretched half-length: half the horizontal span of 60 m sits "
    "opposite the 76\u00b0 angle at each bank, so (x + \u0394x) \u00f7 2 = 60 m \u00f7 sin "
    "76\u00b0 = 61.8 m for the stretched half-length. The "
    "extension is the stretched length minus the unstretched 120 m: "
    "\u0394x = (61.8 \u00d7 2) m \u2212 120.0 m = 3.7 m. Strain is the extension divided by the original "
    "length: \u0394x \u00f7 x = 3.7 \u00f7 120 = 0.031, which is about 3 percent. The "
    "weight of the rope is stated to be negligible, so the tension is "
    "the same throughout and the whole rope carries the strain found "
    "here.")

S_B["2022-01-01:13-b-ii"] = (
    "**Answer: the Young modulus of the rope material is 1.4 \u00d7 10\u2078 Pa "
    "(1.38 \u00d7 10\u2078 Pa with the unrounded inputs).** The Young modulus is "
    "stress divided by strain. The stress is the tension divided by the "
    "cross-sectional area: \u03c3 = 1.34 \u00d7 10\u00b3 N \u00f7 3.14 \u00d7 10\u207b\u2074 m\u00b2 = 4.28 "
    "MPa, using the tension carried from part (a). The strain is the "
    "0.031 found in (b)(i). Dividing: E = 4.28 \u00d7 10\u2076 Pa \u00f7 0.031 = 1.38 "
    "\u00d7 10\u2078 Pa, which rounds to 1.4 \u00d7 10\u2078 Pa. The value carries both "
    "earlier parts \u2014 a different reading of the tension or the extension "
    "shifts the modulus in proportion \u2014 but the order is fixed: a rope "
    "is a compliant material, and this modulus is about a thousand times "
    "smaller than a steel wire's.")

S_B["2022-01-01:14"] = (
    "**Answer: while the lift moves at constant velocity the scales read "
    "600 N, and while it decelerates to rest they read less than 600 N.** "
    "The reading on the scales is the contact force the scales exert on "
    "the student \u2014 the scales display the size of that reaction. While "
    "the lift moves at constant velocity the student's acceleration is "
    "zero, so the resultant force on him is zero: the upward reaction R "
    "and the downward weight W are equal in size, R = W = 600 N, and the "
    "scales read exactly his weight \u2014 the same reading he would get "
    "standing at rest, because uniform motion needs no resultant force "
    "to sustain it. When the lift decelerates on the final approach the "
    "student is still moving upwards but slowing, so his acceleration "
    "points downwards. By Newton's second law a downward acceleration "
    "requires a downward resultant force, which means the weight must "
    "now exceed the reaction: R < W. The upward push of the scales on "
    "him has fallen below his 600 N weight, so the reading on the scales "
    "falls below 600 N while the deceleration lasts. When the lift comes "
    "to rest the acceleration returns to zero, the resultant vanishes, R "
    "equals W again, and the reading returns to 600 N.")

S_B["2022-01-01:15-a"] = (
    "**Answer: the cylinder floats because the water pushes up on it "
    "with an upthrust equal to its weight.** A submerged body displaces "
    "water, and the water responds with an upthrust equal to the weight "
    "of the displaced water. The cylinder sits with 63 percent of its "
    "volume underwater, so it displaces enough water for the upthrust "
    "to equal the cylinder's own weight exactly: with that balance the "
    "resultant force is zero and the cylinder rests at that depth. The "
    "same statement in density terms: the cylinder is hollow, and its "
    "overall density \u2014 total mass divided by total volume, brass plus "
    "the negligible air \u2014 is less than the density of the water, so it "
    "cannot sink fully. Only 63 percent needs to submerge before the "
    "displaced water weighs as much as the whole cylinder, which is "
    "precisely the floating condition.")

S_B["2022-01-01:15-b-i"] = (
    "**Answer: the mass of the cylinder is about 9 \u00d7 10\u207b\u00b3 kg (8.8 \u00d7 "
    "10\u207b\u00b3 kg).** The cylinder's volume is \u03c0r\u00b2l with radius 1.05 cm and "
    "length 4.0 cm: V = \u03c0 \u00d7 (1.05 cm)\u00b2 \u00d7 4 cm = 1.39 \u00d7 10\u207b\u2075 m\u00b3. Only "
    "the submerged part displaces water, and 63 percent is underwater, "
    "so the displaced volume is 0.63 \u00d7 1.39 \u00d7 10\u207b\u2075 m\u00b3 = 8.76 \u00d7 10\u207b\u2076 "
    "m\u00b3. Floating requires the displaced water's mass to equal the "
    "cylinder's mass, so m = \u03c1V with the water density: m = 1 000 kg "
    "m\u207b\u00b3 \u00d7 8.76 \u00d7 10\u207b\u2076 m\u00b3 = 8.76 \u00d7 10\u207b\u00b3 kg, which to three "
    "significant figures is 8.8 \u00d7 10\u207b\u00b3 kg \u2014 about 9 \u00d7 10\u207b\u00b3 kg as the "
    "question requires. The route never needs the brass density at all: "
    "floating itself ties the cylinder's mass to the water it "
    "displaces.")

S_B["2022-01-01:15-b-ii"] = (
    "**Answer: no \u2014 a gold cylinder of the same shape would sink.** The "
    "volume of brass in the original is its mass divided by its density: "
    "8.73 \u00d7 10\u207b\u00b3 kg \u00f7 8.7 \u00d7 10\u00b3 kg m\u207b\u00b3 = 1.00 \u00d7 10\u207b\u2076 m\u00b3, and the gold "
    "cylinder holds the same volume of metal. Gold is far denser, so "
    "that metal volume has mass 1.00 \u00d7 10\u207b\u2076 m\u00b3 \u00d7 19.3 \u00d7 10\u00b3 kg m\u207b\u00b3 = "
    "0.019 3 kg. To float, the cylinder must displace water weighing "
    "that much, which needs a displaced volume of 0.019 3 kg \u00f7 (1.00 "
    "\u00d7 10\u00b3 kg m\u207b\u00b3) = 1.93 \u00d7 10\u207b\u2075 m\u00b3. But the greatest volume the "
    "cylinder can displace is its whole volume, 1.39 \u00d7 10\u207b\u2075 m\u00b3, and "
    "1.93 \u00d7 10\u207b\u2075 m\u00b3 is larger than that \u2014 even fully submerged the "
    "cylinder displaces too little water to carry its weight. The "
    "comparison can be made equally with weights (0.19 N needed against "
    "0.14 N available) or masses (0.019 kg against 0.014 kg); every "
    "route gives the same verdict, so the gold cylinder sinks.")

S_B["2022-01-01:16-a"] = (
    "**Answer: the kinetic energy just after launching is about 4 \u00d7 "
    "10\u207b\u2075 J (3.84 \u00d7 10\u207b\u2075 J exactly).** The kinetic energy is E\u2096 = \u00bdmv\u00b2 "
    "with the mass in kilograms and the speed in metres per second: the "
    "ball's mass is 12 g = 12 \u00d7 10\u207b\u00b3 kg and its launch speed is 8.0 cm "
    "s\u207b\u00b9 = 8.0 \u00d7 10\u207b\u00b2 m s\u207b\u00b9. Substituting: E\u2096 = 0.5 \u00d7 12 \u00d7 10\u207b\u00b3 kg \u00d7 "
    "(8.0 \u00d7 10\u207b\u00b2 m s\u207b\u00b9)\u00b2 = 3.84 \u00d7 10\u207b\u2075 J, which to three significant "
    "figures is 3.8 \u00d7 10\u207b\u2075 J \u2014 about 4 \u00d7 10\u207b\u2075 J as the question "
    "requires. The unit conversions matter: quoting the mass in grams "
    "or the speed in centimetres per second would put the answer out by "
    "orders of magnitude, and the small size of the energy is exactly "
    "what a 12 g ball moving at a few centimetres per second should "
    "carry.")

S_B["2022-01-01:16-b"] = (
    "**Answer: the force on the ball when the spring is released is 1.5 "
    "\u00d7 10\u207b\u00b3 N.** The elastic energy stored in a Hooke's-law spring "
    "compressed by \u0394x is \u0394E = \u00bd F \u0394x, where F is the maximum force the "
    "spring exerts \u2014 the force at the fully compressed position, which "
    "is the launch force on the ball. The stored energy all becomes the "
    "ball's kinetic energy, 3.84 \u00d7 10\u207b\u2075 J carried from part (a), and "
    "the compression is 5.0 cm = 0.05 m. Rearranging: F = 2 \u00d7 \u0394E \u00f7 \u0394x = "
    "3.84 \u00d7 10\u207b\u2075 J \u00f7 0.025 m = 1.54 \u00d7 10\u207b\u00b3 N, which to two significant "
    "figures is 1.5 \u00d7 10\u207b\u00b3 N. The average force during the push is "
    "half of this, because the spring force falls linearly to zero as "
    "the spring extends \u2014 the \u00bd in the energy expression is exactly "
    "that averaging.")

S_B["2022-01-01:16-c"] = (
    "**Answer: the stiffness of the spring is 0.03 N m\u207b\u00b9 (0.031 N "
    "m\u207b\u00b9).** For a spring that obeys Hooke's law the force and the "
    "compression are proportional, F = k\u0394x, and the stiffness k is the "
    "force per unit extension or compression. Using the launch force "
    "carried from part (b): k = 1.54 \u00d7 10\u207b\u00b3 N \u00f7 0.05 m = 0.031 N "
    "m\u207b\u00b9, which to two significant figures is 0.03 N m\u207b\u00b9. The small "
    "value is characteristic of a toy launcher: a stiffness of a "
    "thirtieth of a newton per centimetre means the spring needs only "
    "about one and a half millinewtons to hold a 5 cm compression, and "
    "any difference in the force carried from (b) shifts the stiffness "
    "in the same proportion.")

S_B["2022-01-01:16-d"] = (
    "**Answer: the velocity starts at zero, rises with a gradient that "
    "steadily decreases, and levels off horizontal at 8.0 cm s\u207b\u00b9 when "
    "the spring reaches its original length L.** At the moment of "
    "release the spring is at its compressed length, L \u2212 5 cm, and the "
    "ball is still at rest, so the line starts on the horizontal axis "
    "at a non-zero length. While the spring is still compressed it "
    "keeps pushing, so the ball keeps speeding up \u2014 but the push "
    "weakens in proportion to the remaining compression, so the "
    "velocity grows more and more slowly: the curve has a positive but "
    "decreasing gradient. The moment the spring reaches its original "
    "length L the compression and the force are both zero, so from "
    "there the ball no longer accelerates: the line becomes horizontal "
    "at length L and stays there, at the launch speed of 8.0 cm s\u207b\u00b9. "
    "Marking the starting length L \u2212 5 in centimetres and the final "
    "flat level at 8.0 cm s\u207b\u00b9 completes the sketch.")

S_B["2022-01-01:17-a"] = (
    "**Answer: Stokes' law is valid when the object is a sphere, when it "
    "moves slowly, and when the flow around it is laminar.** The law's "
    "derivation assumes all three conditions, and each is needed. The "
    "sphere matters because the drag formula's constants belong to that "
    "shape \u2014 a cylinder or irregular body has a different drag "
    "behaviour at the same size and speed. The low speed and the laminar "
    "flow belong together: at low speed the fluid slides past in smooth "
    "layers, and the drag grows in simple proportion to the speed, the "
    "radius and the viscosity; if the speed rises the layers break up "
    "into turbulence, the smooth-layer pattern is lost, and the simple "
    "proportionality no longer describes the drag.")

S_B["2022-01-01:17-b-i"] = (
    "**Answer: the resultant horizontal force on the sphere is 7 \u00d7 "
    "10\u207b\u2076 N.** The sphere's radius is half the printed diameter: 2.25 "
    "\u00d7 10\u207b\u00b3 m. Stokes' law gives the drag at the instant's speed: "
    "6\u03c0\u03b7rv = 6\u03c0 \u00d7 7.1 \u00d7 10\u207b\u00b2 Pa s \u00d7 2.25 \u00d7 10\u207b\u00b3 m \u00d7 5.2 \u00d7 10\u207b\u00b3 m "
    "s\u207b\u00b9 = 1.6 \u00d7 10\u207b\u2075 N. The constant driving force of 2.3 \u00d7 10\u207b\u2075 N "
    "acts forward and the drag acts backward, so the resultant is the "
    "difference: 2.3 \u00d7 10\u207b\u2075 N \u2212 1.6 \u00d7 10\u207b\u2075 N = 0.7 \u00d7 10\u207b\u2075 N, which is "
    "7 \u00d7 10\u207b\u2076 N in standard form. The resultant is forward, so the "
    "sphere is still speeding up horizontally at this instant \u2014 it has "
    "not yet reached the maximum speed examined in part (b)(ii).")

S_B["2022-01-01:17-b-ii"] = (
    "**Answer: the maximum horizontal speed of the sphere is 7.6 \u00d7 "
    "10\u207b\u00b3 m s\u207b\u00b9.** The sphere stops accelerating when the drag has "
    "grown to equal the constant driving force, so at the maximum speed "
    "the drag is the full 2.3 \u00d7 10\u207b\u2075 N. Stokes' law with that force: "
    "2.30 \u00d7 10\u207b\u2075 N = 6\u03c0 \u00d7 7.10 \u00d7 10\u207b\u00b2 Pa s \u00d7 2.25 \u00d7 10\u207b\u00b3 m \u00d7 v, so v = "
    "2.30 \u00d7 10\u207b\u2075 \u00f7 (6\u03c0 \u00d7 7.10 \u00d7 10\u207b\u00b2 \u00d7 2.25 \u00d7 10\u207b\u00b3) = 7.64 \u00d7 10\u207b\u00b3 m "
    "s\u207b\u00b9, which to two significant figures is 7.6 \u00d7 10\u207b\u00b3 m s\u207b\u00b9. The "
    "maximum speed exceeds the 5.2 \u00d7 10\u207b\u00b3 m s\u207b\u00b9 of part (b)(i), as it "
    "must: at that instant the drag was still smaller than the driving "
    "force, so the sphere had further to accelerate before the two "
    "balanced.")

S_B["2022-01-01:17-c"] = (
    "**Answer: the maximum speed of the larger, colder-liquid sphere is "
    "lower.** Two changes work in the same direction. First, the "
    "diameter is larger, so at any given speed the sphere presents more "
    "liquid to push aside and the Stokes' drag \u2014 proportional to the "
    "radius \u2014 is larger; a larger drag balances the same constant "
    "driving force at a lower speed. Second, the liquid is at a lower "
    "temperature, and liquids get more viscous as they cool, so the "
    "viscosity \u03b7 is greater; that too makes the drag larger at any "
    "given speed, again lowering the speed at which drag can equal the "
    "driving force. With both effects pushing the same way, the speed "
    "at which the drag reaches 2.3 \u00d7 10\u207b\u2075 N falls on two counts, so "
    "the maximum speed decreases \u2014 and it decreases by more than "
    "either change alone would manage.")

S_B["2022-01-01:18-a"] = (
    "**Answer: the horizontal component is 32 m s\u207b\u00b9 and the vertical "
    "component is 15 m s\u207b\u00b9.** The launch speed of 35 m s\u207b\u00b9 makes 25\u00b0 "
    "with the horizontal, so the components come from the two "
    "trigonometric ratios of that right-angled triangle: v\u2093 = 35 \u00d7 cos "
    "25\u00b0 = 31.7 m s\u207b\u00b9, which to two significant figures is 32 m "
    "s\u207b\u00b9, and v\u1d67 = 35 \u00d7 sin 25\u00b0 = 14.8 m s\u207b\u00b9, which to two significant "
    "figures is 15 m s\u207b\u00b9. The horizontal component is the larger of "
    "the two because the angle is measured from the horizontal, and "
    "the cosine of the small 25\u00b0 angle is close to one while the sine "
    "is small \u2014 the rider launches mostly along the river and only "
    "modestly upwards.")

S_B["2022-01-01:18-b"] = (
    "**Answer: yes \u2014 the rider lands on the other side of the river.** "
    "The river is 100 m wide, and the horizontal velocity of 31.7 m "
    "s\u207b\u00b9 is unchanged during the flight, so the flight over the river "
    "lasts t = 100 \u00f7 31.7 = 3.15 s. In that time the vertical motion "
    "carries the rider from the ramp end, which stands 3.0 m above the "
    "landing level. The vertical displacement after 3.15 s of flight, "
    "using the unrounded time, is 14.8 \u00d7 3.15 \u2212 0.5 \u00d7 9.81 \u00d7 3.15\u00b2 = "
    "\u22122.12 m: the rider has fallen only 2.12 m below the take-off "
    "point when he reaches the far bank. Since the fall needed to "
    "reach the water is 3.0 m and 2.1 m is less than 3.0 m, the rider "
    "is still above the landing level when he crosses \u2014 he lands on "
    "the other side, with about 0.9 m of the drop still in hand.")

S_B["2022-01-01:18-c"] = (
    "**Answer: air resistance would shorten the jump and could cost the "
    "rider the far bank.** Air resistance always opposes the motion, "
    "so it pushes backward against the rider's horizontal travel and "
    "downward-backward against the climb. Horizontally it decelerates "
    "the rider, so the horizontal speed falls during the flight and "
    "the 100 m of river takes longer to cross. Vertically it robs the "
    "rider of speed on the way up, so the maximum height reached is "
    "lower than the frictionless prediction. Both effects reduce the "
    "horizontal distance the rider covers before descending 3.0 m: "
    "the flight is shorter in the air, the crossing is slower, and "
    "the landing point moves back toward the take-off bank \u2014 so the "
    "margin of safety found in part (b), about 0.9 m of unused drop, "
    "shrinks, and a strong enough headwind-like drag would leave the "
    "rider short of the far side.")
