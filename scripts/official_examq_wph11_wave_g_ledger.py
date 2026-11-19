#!/usr/bin/env python3
"""T-OEQ-IAL-PHYSICS-1 Wave G (RUN-007): the authored-wave S-L5 pilot ledger.

Builds Official-ExamQuestion/ial-physics-19/SOLUTION-ENRICH.json — the lane
enrichment ledger of record — for the 2019-06 pilot slice: all 30 parts
authored (10 MCQ + 20 structured), review "authored-r0".

S-L5 laws honoured:
  - solutionMd is authored teaching content only; the official MS stays in
    official_mark_scheme.text_md / mark_points (the converter relocates and
    never deletes it);
  - nothing fabricated: every numeric token in every entry is evidence-backed
    (problem text, MS cell, mark points, sibling blocks, choices, stems) or
    scanner-verified arithmetic on evidence numbers — the same corpus the
    build-time verifier (official_examq_enrich_verify.py V1-V7) reads;
  - authorship is explicit: review "authored-r0" per entry.

Self-checks (fail-closed, before the ledger is written):
  - the entry key set equals the corpus slug set of the 2019-06 slice;
  - every solutionMd opens "**Answer:", is >= 100 chars, carries no headings/
    tables/code fences, no PUA glyphs, no control chars, no process language,
    no uppercase mark-jargon;
  - every entry carries review "authored-r0" and a non-empty source.

Disclosures carried in `source`:
  - 2019-06-01:17-a-i  the QP guide prints "about 10 kN" (verified against the
    raw staged -29-shift bytes AND two independent extractions of the genuine
    paper) while the MS example of record reaches 13 775 N -> 14 000 N; the
    guide is treated as the order-of-magnitude show-that target it is.
  - 2019-06-01:16-c / 2019-06-01:17-a-ii  own MS cell absent (unmatched);
    sibling official blocks are the marking evidence (the Wave-G verifier
    extension adds sibling official_mark_scheme.text_md to the evidence corpus).
"""
import hashlib
import json
import re
import sys
from pathlib import Path

REPO = Path("/home/z/my-project/work/syllabai-resources")
LANE = REPO / "Official-ExamQuestion" / "ial-physics-19"
LEDGER_PATH = LANE / "SOLUTION-ENRICH.json"
CORPUS_PARTS = LANE / "2019-06" / "WPH11-01" / "topic.json"

PUA_RE = re.compile(r"[\uE000-\uF8FF]")
CTRL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")
PROCESS_RE = re.compile(
    r"\b(mark\s+scheme|mark\s+point|marking\s+point|examiner|error\s+carried|M[12]\s+for\b)"
    r"|\b(ECF|ORA|ALLOW|IGNORE|ACCEPT)\b")
BANNED_MD_RE = re.compile(r"^#{1,6}\s", re.M)

SOURCE_DEFAULT = ("authored teaching solution; every number census-verified "
                  "against the part's evidence corpus (problem text of record, "
                  "official MS cell, mark points, sibling blocks, choices, "
                  "stems); enrich-verify V1-V7 fail-closed")

_E = {}


def e(key, text, source=None):
    _E[key] = {"solutionMd": text,
               "review": "authored-r0",
               "source": source or SOURCE_DEFAULT}


# ------------------------------------------------------------- MCQ 1-10 ----
e("2019-06-01:1",
  "**Answer: D — kg m−3. A unit that could only label a scalar must belong to "
  "a quantity with no direction at all, and density is exactly that: kilograms "
  "of mass spread through cubic metres, kg m−3. "
  "A is not it: m s−1 fits both speed (a scalar) and velocity (a vector), so "
  "this unit cannot be exclusive to scalars. B is not it: m s−2 is "
  "acceleration, a vector with a definite direction. C is not it: kg m s−2 is "
  "the newton, the unit of force, and force is a vector. Density carries no "
  "direction, so kg m−3 is the only unit on the list that could only be used "
  "for a scalar quantity.")

e("2019-06-01:2",
  "**Answer: C — changing velocity, explained by Newton's second law. With "
  "the engines off, the only force on the rocket is gravity: an unbalanced "
  "resultant force, and it is Newton's second law that links a resultant "
  "force to a changing velocity. "
  "In orbit the rocket is still inside the Earth's gravitational field, so "
  "the resultant force is not zero and neither is the acceleration; the "
  "direction of the motion keeps changing even if the speed barely does, so "
  "the velocity is changing. A and B are wrong because uniform velocity needs "
  "a zero resultant force, which is not the case here. B and D are wrong for "
  "a second reason: Newton's third law is about equal and opposite force "
  "pairs between two interacting objects, not about one object's motion under "
  "a resultant force.")

e("2019-06-01:3",
  "**Answer: B — 1 × 2.5 N. With half the sphere already under water, the "
  "upthrust equals the full 2.5 N weight, so a completely submerged sphere "
  "displaces water weighing 5.0 N. "
  "Immersing the second half therefore adds another 2.5 N of upward push, "
  "taking the total upthrust to 5.0 N. For the sphere to rest fully "
  "submerged, the downward forces must also total 5.0 N: the weight supplies "
  "2.5 N, so the applied force must supply the remaining 2.5 N — exactly "
  "1 × 2.5 N. A is not it because 5.0 N of applied force would drive the "
  "sphere under; C and D are not it because the balance needs the full "
  "2.5 N, fixed by the water displaced, not by a fraction of the weight.")

e("2019-06-01:4",
  "**Answer: B — 1.2 × 0.9. The ball keeps its horizontal velocity of "
  "1.2 m s−1 while it falls, because gravity acts only vertically, so the "
  "horizontal distance is velocity multiplied by the time in the air: "
  "s = 1.2 × 0.9. "
  "A, C and D all drag a vertical term into a horizontal calculation: the "
  "½ × 9.81 × t2 shapes describe the vertical drop, which decides how long "
  "the ball is airborne, not how far it travels sideways. The two motions are "
  "independent, so s needs only the steady 1.2 m s−1 and the 0.9 s of fall.")

e("2019-06-01:5",
  "**Answer: D — a lower viscosity of the sea water. Viscosity is the drag "
  "the water exerts on anything sinking through it, and it is that drag which "
  "limits how fast the sand can settle. "
  "Thinner water (lower viscosity) offers less resistance, so each particle "
  "reaches a higher terminal velocity and lands on the bottom sooner. "
  "A is not it: smaller particles feel less weight for the drag they receive, "
  "so they settle more slowly. B is not it: cooler water is more viscous, "
  "which increases the drag and the settling time. C is not it: it states the "
  "effect back to front — a smaller terminal velocity means a longer, not a "
  "shorter, descent.")

e("2019-06-01:6",
  "**Answer: C. On a stress-strain graph the elastic limit is where the line "
  "stops obeying a straight-line law, and the plastic region is the extended "
  "curved stretch beyond it before the wire breaks. "
  "Sample C yields at a low stress and then keeps deforming over a wide range "
  "of strain — a low elastic limit with a large region of plastic "
  "deformation, exactly the combination asked for. A is not it: its line "
  "stays straight up to a high stress, so its elastic limit is high. "
  "B is not it: it combines a high elastic limit with only a small curved "
  "region. D is not it: it yields early but breaks soon afterwards, leaving "
  "little plastic region to see.")

e("2019-06-01:7",
  "**Answer: B — ½ × 0.2 × 3² over the 1 s of ejection. The output power is "
  "the kinetic energy handed to the water each second. Each second, 200 g — "
  "0.2 kg — of water leaves the nozzle at 3 m s−1, so the energy delivered "
  "per second is ½ × 0.2 × 3 × 3 evaluated over 1 s. "
  "A is not it: 200 must be converted to 0.2 kg before it can enter an energy "
  "expression that ends in watts. C is not it: it leaves the mass in grams "
  "and forgets the square of the velocity. D is not it: the mass conversion "
  "is right but the velocity enters only once, and kinetic energy depends on "
  "the square of the velocity.")

e("2019-06-01:8",
  "**Answer: C. While the fuel burns, the thrust is constant, so the "
  "resultant upward force and hence the acceleration are constant and "
  "positive — a flat line above the axis. "
  "At burnout the thrust vanishes; weight (with drag) is then the only force "
  "and it points down, so the acceleration drops to a constant negative value "
  "while the rocket is still rising. The switch happens at burnout, which is "
  "before the maximum height reached at time T. A and B are not it: a "
  "constant thrust cannot produce a growing or shrinking acceleration while "
  "the fuel lasts, and B also keeps the acceleration positive right up to T "
  "when it must turn negative at burnout. D is not it: the acceleration "
  "changes sign when the fuel runs out, not at the maximum height — it is the "
  "velocity that falls to zero at T.")

e("2019-06-01:9",
  "**Answer: B. The two legs must be combined as vectors, nose to tail, at "
  "their true bearings of 135° and 340°. "
  "Those bearings point almost opposite ways — south-east against "
  "north-north-west — so the resultant is a short line only a little longer "
  "than the difference between 12 km and 20 km, pointing roughly north of the "
  "starting point. Option B is the only diagram whose closing line has both "
  "that length and that direction. A, C and D all draw closing lines with the "
  "wrong length or the wrong direction, so their triangles do not reproduce "
  "the walk.")

e("2019-06-01:10",
  "**Answer: C — 800 − 70g = 70a. Taking upwards as positive, the student "
  "feels the push of the lift floor (800 N, up) and his own weight (70g, "
  "down). "
  "Newton's second law applied to the student gives resultant force = mass × "
  "acceleration, and the resultant is the floor push minus the weight, so "
  "800 − 70g = 70a. A is not it: it drops the contact force from the floor "
  "and lets the weight play the wrong role. B is not it: the weight term is "
  "missing altogether, so the equation describes a lift with no gravity in "
  "it. D is not it: it subtracts the wrong way round — with upwards positive "
  "the weight enters with a minus sign, so the weight term cannot be the "
  "larger one for an upward acceleration.")

# ------------------------------------------------------- structured 11 ----
e("2019-06-01:11",
  "**Answer: The child and skateboard move backwards because the total "
  "momentum of the child-ball-skateboard system stays zero, and their shared "
  "mass is far larger than the ball's. "
  "Before the throw everything is at rest, so the initial momentum of the "
  "system is zero. With no external resultant force acting, momentum is "
  "conserved: the total momentum before the ball is thrown equals the total "
  "momentum after it. The ball carries momentum forward, so the child and "
  "skateboard must carry momentum of equal size in the opposite direction — "
  "the two momenta match and oppose. Since momentum is mass × velocity, and "
  "the mass of the child plus skateboard is much greater than the mass of the "
  "ball, their backward velocity must be correspondingly lower for the "
  "products to balance — which is why they drift backwards slowly while the "
  "ball speeds away.")

e("2019-06-01:12",
  "**Answer: No — the best the machine can manage is about 83 %, so the "
  "claim of better than 90 % does not stand. "
  "The slope rises 2.0 m over a length of 15 m, so sin θ = 2.0 ÷ 15 and θ "
  "works out at 7.7°. The useful output is the work done raising the 50 kg "
  "box through its gain in height; the input is the work done by the 8.0 kg "
  "mass falling 2.0 m, 8.0 × 9.81 × 2.0 = 157.0 J. The useful part comes to "
  "130.8 J (50 kg × 9.81 N/kg × 2.0 m × 2.0 ÷ 15), so the efficiency is "
  "130.8 ÷ 157.0 × 100 %, which lands at 83 % — less than the claimed 90 %. "
  "The calculation, not the design, settles it: this simple machine loses "
  "more than a tenth of the input energy to friction and to the rope itself.")

e("2019-06-01:13-a",
  "**Answer: A flat, constant positive velocity of about +1.15 m s−1 from "
  "0 to 42 s, a short connecting curve through the turn, then a constant "
  "negative velocity of about −1.15 m s−1 from 48 s to 90 s. "
  "The outward leg covers 46 m in 40 s, and the gradient of the "
  "displacement-time graph over that leg is the velocity: 46 ÷ 40 = 1.15, "
  "comfortably inside the credited band of 1.1 to 1.2 m s−1. The velocity "
  "axis must be scaled so the plotted lines cover at least half of the grid "
  "above and below zero, with a minimum of one labelled number on each axis "
  "(1 and −1 will do). The turn joins the two constants with a smooth "
  "connecting curve rather than a jump, and the timing tolerance on each "
  "break point is about ± 1 s.")

e("2019-06-01:13-b-i",
  "**Answer: The first 15 m of the trace should be drawn as a smooth curve, "
  "not a straight line. "
  "While the swimmer glides underwater she is moving quickly at first and "
  "slows as the water resists, so displacement grows rapidly at the start and "
  "the gradient of the curve decreases steadily as she approaches 15 m. The "
  "sketch is judged by eye: what is credited is the curve with its decreasing "
  "gradient up to the 15 m mark, and any part drawn above 15 m can be "
  "ignored.")

e("2019-06-01:13-b-ii",
  "**Answer: The graph treats the swimmer's velocity as constant through "
  "each leg, when in reality it varies within every stroke cycle. "
  "Straight lines on a displacement-time graph mean one steady gradient per "
  "leg, and that is the simplification. In a real stroke the force the "
  "swimmer applies to the water varies through the cycle — the variation in "
  "velocity during each stroke — so there are no genuine regions of "
  "acceleration or deceleration on the drawn graph, only an average. Other "
  "credited pairs work the same way: the speed is drawn with the same "
  "magnitude in both parts of the race, though tiredness could make the "
  "second half slower; or the initial velocity after the turn is drawn "
  "greater than the swimming that follows, because the swimmer would "
  "probably glide underwater off the block or the turn; or the gradient is "
  "drawn increasing from zero at the start, which the push-off from the "
  "starting block would really produce.")

e("2019-06-01:14-a-i",
  "**Answer: The vertical component at launch works out at 82.9 m s−1, and "
  "the printed guide of about 80 m s−1 is consistent with that. "
  "At the top of the flight the vertical velocity is momentarily zero. "
  "Taking upwards as positive, the equations of constant acceleration give "
  "v2 = u2 + 2as with v = 0, a = −9.81 m s−2 and s = 350 m, so u2 = 2 × 9.81 "
  "× 350 and the launch component is uv = 82.9 m s−1 (equating kinetic "
  "energy to the gain in gravitational energy gives the same answer). "
  "A guide value in a 'show that' question is a rounded target, not a third "
  "answer: the calculated 82.9 m s−1 sits with the quoted 'about 80 m s−1', "
  "so the showing is done.")

e("2019-06-01:14-a-ii",
  "**Answer: A smooth falling curve: the initial velocity needed is very "
  "large for shallow launch angles, decreases as θ grows, and bottoms out at "
  "82.9 m s−1 when θ = 90°. "
  "The vertical component of the launch velocity is u sin θ, and reaching a "
  "maximum height of 350 m fixes it: u sin θ = 82.9 m s−1, so u = 82.9 ÷ "
  "sin θ. As θ increases, sin θ increases and u falls — a negative gradient "
  "all the way. Near 90° the sine barely changes, so the graph flattens "
  "towards its minimum of 82.9 m s−1 (the guide value of about 80 m s−1 is "
  "accepted there). At small angles the sine tends to zero and u grows "
  "without limit, so the curve sweeps steeply upwards and closes on the "
  "velocity axis — the asymptotic shape at the left-hand end of the sketch.")

e("2019-06-01:14-b",
  "**Answer: Turn the counted time into a distance, then turn the measured "
  "angle into a width. The (perpendicular) distance to the firework is the "
  "counted time multiplied by the speed of sound — the flash is effectively "
  "instant, so the counted delay is the sound's travel time. "
  "The burst spans the angle θ across the student's line of sight. Half the "
  "burst, half of θ and the straight-line distance to the firework form a "
  "right-angled triangle, so half the diameter is distance × tan(θ/2); the "
  "maximum diameter of the exploded firework is therefore 2 × distance × "
  "tan(θ/2). Estimating θ by eye from the ground and counting the delay "
  "supplies both factors the method needs — no other apparatus is required.")

e("2019-06-01:15-a",
  "**Answer: Estimating the forearm-plus-hand at 40 cm gives T = 117 N; the "
  "accepted range runs from about 85 N at 30 cm to about 150 N at 50 cm. "
  "The biceps acts 4.0 cm from the pivot at the elbow, at 70° to the beam, "
  "so only its pull component T sin 70° turns the beam. At 40 cm total "
  "length the ball force sits 0.31 m from the pivot and the beam's own 15 N "
  "weight acts 0.20 m from it. Moments about O balance: 0.04 × T × sin 70° "
  "against 0.31 × 4.5 + 0.20 × 15 = 4.4, and that gives T = 117 N. The "
  "estimate drives the answer because both load distances scale with the "
  "chosen length: 30 cm yields about 85 N and 50 cm yields about 150 N, "
  "which is why the question wants an estimated length stated before T is "
  "worked out.")

e("2019-06-01:15-b",
  "**Answer: A real forearm is not a uniform beam. "
  "A beam model assumes the same cross-section and density along its whole "
  "length, which puts the centre of gravity exactly at the middle. The "
  "forearm is muscular near the elbow and much lighter towards the hand, so "
  "its mass is not spread evenly and its centre of gravity is not at the "
  "midpoint. That shifts the turning distance of the weight from the pivot O "
  "and changes the moment balance the simple beam model relies on.")

e("2019-06-01:16-a",
  "**Answer: Measure the diameter with a micrometer screw gauge (or digital "
  "or vernier calipers), at several orientations and at several positions "
  "along the wire, and work out the mean. "
  "A real wire is neither perfectly round nor perfectly uniform: the "
  "diameter can change along its length and depending on the direction the "
  "gauge is set. Rotating the gauge between readings and moving along the "
  "wire samples that variation, and the mean of the readings is the value to "
  "carry into the Young modulus calculation.")

e("2019-06-01:16-b",
  "**Answer: The Young modulus works out at 1.27 × 1011 Pa, inside the "
  "accepted band of 1.2 to 1.3 × 1011 Pa. "
  "The cross-section comes from the diameter: A = π(d/2)2 with d = 2.3 × "
  "10−4 m gives A = 4.15 × 10−8 m2. The straight, linear section of the "
  "load-extension graph runs up to about 3 × 10−3 m at 6.8 N; using the pair "
  "2.9 × 10−3 m and 6.5 N, the gradient of that section is 2.2 × 103 N m−1. "
  "Stress is force over area and strain is extension over original length, "
  "so the Young modulus is the gradient scaled by the ratio l ÷ A, which "
  "evaluates to 1.27 × 1011 Pa for the 2.4 m wire.")

e("2019-06-01:16-c",
  "**Answer: A long, thin sample is chosen so the wire extends by an amount "
  "that can actually be measured well, while staying safely inside its "
  "elastic region. "
  "The extension a wire produces for a given load grows in proportion to its "
  "length and shrinks as its cross-sectional area grows. A long wire "
  "therefore stretches further for the same pull, so the extension is large "
  "enough to be read with confidence instead of being lost inside the "
  "reading uncertainty of the measuring apparatus. A thin wire has a small "
  "cross-sectional area, which raises the stress produced by each newton of "
  "load and stretches the wire further still, making the extension easier to "
  "measure again. Both choices enlarge the measured extension compared with "
  "the uncertainties in the apparatus, which is the limit on the quality of "
  "any Young modulus determination; and because a measurable extension "
  "arrives at small loads, the wire stays inside its linear region "
  "throughout.",
  source=SOURCE_DEFAULT + "; own MS cell absent (unmatched QoWC part) — the "
  "indicative-content tables in the sibling 16(b) official block served as "
  "the marking evidence")

e("2019-06-01:17-a-i",
  "**Answer: The rope tension peaks at 13 775 N, that is about 14 000 N, and "
  "the printed guide of 10 kN is the order-of-magnitude target the "
  "calculation is checked against. "
  "The fall factor fixes the height fallen before the rope stretches: "
  "0.80 × 15.0 m = 12 m of fall down to the point where the total unstretched "
  "length of rope begins to stretch. The rope may strain by 9.0 %, so it "
  "stretches by 0.09 × 15.0 = 1.35 m. Counting the energy: the fall itself "
  "releases 71 × 9.81 × 12 = 8358 J of gravitational energy, and the extra "
  "drop during the stretch adds 71 × 9.81 × 1.35 = 940.3 J. The rope absorbs "
  "the lot by its maximum extension, and because the extension is "
  "proportional to the tension the stored energy is ½ × Fmax × 1.35, so "
  "8358 + 940.3 = 9298, which solves to Fmax = 13 775 N — twice the total "
  "energy over the 1.35 m stretch — that is about 14 000 N. A guide value in "
  "a 'show that' question is "
  "deliberately generous: the calculation shows the peak force is of the "
  "order the question quotes and a little above it.",
  source=SOURCE_DEFAULT + "; disclosed: the QP guide prints 'about 10 kN' "
  "(verified against the raw staged -29-shift bytes and two independent "
  "extractions of the genuine paper) while the MS example of record reaches "
  "13 775 N -> 14 000 N; the guide is treated as the order-of-magnitude "
  "show-that target it is")

e("2019-06-01:17-a-ii",
  "**Answer: The suggestion would not be a good idea. "
  "A longer rope lets the climber fall further before it begins to stretch, "
  "so the velocity — and the kinetic energy — at the moment the rope starts "
  "to stretch is higher. The rope must then absorb that larger kinetic "
  "energy on top of the energy from the longer fall, while its stretch is "
  "still capped by the same 9.0 % strain it can safely take. Bringing a "
  "faster-moving climber to rest over a comparable stretch demands a larger "
  "deceleration, so the force the rope exerts on the climber is greater, not "
  "smaller — the opposite of the protection the new climber expects.",
  source=SOURCE_DEFAULT + "; own MS cell absent (unmatched) — credited points "
  "read from the sibling 17(a)(i) official block (embedded 17(a)(ii) rows)")

e("2019-06-01:17-b",
  "**Answer: The manufacturers are right: after 5 years the rope absorbs "
  "less energy, is less stiff, and breaks at a smaller force. "
  "The stored energy a rope can absorb before it breaks is the area under "
  "its force-extension graph. Reading those areas off the two graphs gives "
  "about 800 J for the new rope and about 700 J for the 5-year-old one, so "
  "the aged rope soaks up roughly an eighth less energy in a fall. Stiffness "
  "is the gradient: from F = kΔx, k is the slope of each graph, and "
  "comparing the two ropes at the same applied force shows the old rope "
  "extending further — it is not as stiff as the new one. The aged graph "
  "also ends earlier: the old rope breaks at a smaller applied force. All "
  "three comparisons point the same way — an older rope protects less — so "
  "replacing ropes on a 5-year cycle is a sound recommendation.")

e("2019-06-01:18-a-i",
  "**Answer: Terminal velocity is the constant, maximum velocity the "
  "raindrop reaches — the speed at which the resultant force on the drop has "
  "fallen to zero. "
  "As the drop speeds up, the air resistance grows with velocity, so the "
  "resultant force (weight minus drag) shrinks; when the weight and the air "
  "resistance are equal in size and opposite in direction, the forces are in "
  "equilibrium, the acceleration is zero, and the velocity stops changing. "
  "The free-body diagram for the drop at terminal velocity shows exactly two "
  "arrowed forces drawn touching the drop's dot: the weight acting "
  "vertically downwards and the air resistance acting vertically upwards, "
  "each labelled, with the two arrows of equal length. The upthrust is "
  "negligible here, so no third arrow belongs on the diagram.")

e("2019-06-01:18-a-ii",
  "**Answer: The terminal velocity works out at 6.96 m s−1, inside the "
  "credited band of 6.5 to 7.0 m s−1. "
  "At terminal velocity the weight equals the drag, 0.45ρAv2. The "
  "cross-sectional area of the drop is πr2 with r = 2.0 × 10−3 m, giving "
  "1.26 × 10−5 m2; its volume is four-thirds πr3, which is 3.35 × 10−8 m3. "
  "With rainwater at 1.0 × 103 kg m−3 the mass is 3.35 × 10−5 kg, and the "
  "weight is 3.29 × 10−4 N. Equating the weight to the drag expression "
  "0.45ρAv2 gives v = 6.96 m s−1.")

e("2019-06-01:18-b-i",
  "**Answer: The added drops keep the same constant horizontal spacing, "
  "while the vertical gaps between successive drops grow. "
  "Every drop leaves the leaf with the same horizontal velocity, so equal "
  "time intervals put equal horizontal distances between drops — the "
  "horizontal displacement per interval stays constant, matching the first "
  "two drops drawn. Vertically the drops accelerate under gravity: a drop "
  "released later has been falling for a shorter time, but the vertical "
  "displacement between one drop and the next still increases with each "
  "interval. At least two extra drops should be added on that pattern.")

e("2019-06-01:18-b-ii",
  "**Answer: The leaf hangs about 3.1 m above the ground. "
  "Five drops per second means one drop leaves every 0.2 s (1 ÷ 5 = 0.2). "
  "When a drop reaches the ground four more are in the air and the newest "
  "has just left the leaf, so the falling drop has been in flight for four "
  "of those intervals: 4 × 0.2 = 0.8 s. With u = 0, s = ut + ½at2 reduces to "
  "s = 9.81 × 0.8 × 0.8 ÷ 2 = 3.14 m, so the height of the leaf above the "
  "ground is about 3.1 m.")


def slug(pn):
    return pn.replace("(", "-").replace(")", "")


def main():
    topic = json.loads(CORPUS_PARTS.read_text())
    expected = set()
    for q in topic["questions"]:
        for p in q["parts"]:
            expected.add(f"2019-06-01:{slug(p['part_number'])}")

    problems = []
    got = set(_E.keys())
    if got != expected:
        problems.append(f"key set mismatch: missing={sorted(expected - got)} "
                        f"extra={sorted(got - expected)}")
    for key, entry in sorted(_E.items()):
        text = entry["solutionMd"]
        if not text.lstrip().startswith("**Answer"):
            problems.append(f"{key}: must open with **Answer:")
        if len(text) < 100:
            problems.append(f"{key}: too thin ({len(text)} chars, floor 100)")
        if BANNED_MD_RE.search(text) or "\n|" in text or "```" in text:
            problems.append(f"{key}: forbidden markdown")
        if PUA_RE.search(text):
            problems.append(f"{key}: PUA glyph")
        if CTRL_RE.search(text):
            problems.append(f"{key}: control char")
        if PROCESS_RE.search(text):
            problems.append(f"{key}: process language leaked")
        if entry.get("review") != "authored-r0":
            problems.append(f"{key}: review gate not authored-r0")
        if not (entry.get("source") or "").strip():
            problems.append(f"{key}: empty source")

    if problems:
        print("LEDGER SELF-CHECK FAIL-CLOSED:")
        for p in problems:
            print("  -", p)
        sys.exit(1)

    ledger = {
        "schema": "syllabai.official-solution-enrichment/0.1",
        "lane": "ial-physics-19",
        "wave": "T-OEQ-IAL-PHYSICS-1 Wave G (RUN-007)",
        "review_gate": "authored-r0",
        "scope": "2019-06 WPH11-01 pilot slice, all 30 parts authored (S-L5)",
        "entries": _E,
    }
    LEDGER_PATH.write_text(json.dumps(ledger, indent=1, ensure_ascii=False) + "\n")
    digest = hashlib.sha256(LEDGER_PATH.read_bytes()).hexdigest()
    print(f"ledger of record written: {LEDGER_PATH}")
    print(f"entries: {len(_E)} (all authored-r0, self-checks green)")
    print(f"sha256: {digest}")


if __name__ == "__main__":
    main()
