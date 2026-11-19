#!/usr/bin/env python3
"""T-OEQ-IAL-PHYSICS-1 Wave I (RUN-009) authored entries, part A: 2019-10
WPH11-01 parts 1..13(a) (14 entries: 10 MCQ + 4 structured). S-L1 teaching
content only; every numeric token evidence-backed (problem/stem/MS/mark
points/choices/siblings) or a verified arithmetic chain."""

S_A = {}

S_A["2019-10-01:1"] = (
    "**Answer: A.** The prefixes have fixed meanings in SI: micro means one "
    "millionth of the unit, a multiplier of 10⁻⁶, and centi means one "
    "hundredth, a multiplier of 10⁻². The correct row must therefore pair "
    "micro with 10⁻⁶ and centi with 10⁻², and that is row A. B is wrong "
    "because both of its columns fail — neither prefix is matched to its true "
    "power of ten. C is wrong because its micro column is incorrect, even if "
    "its centi value is right. D is wrong the other way round: its centi "
    "column is incorrect while its micro value is right. Only row A carries "
    "both standard meanings, so A is the answer.")

S_A["2019-10-01:2"] = (
    "**Answer: B.** A moment is a force multiplied by a perpendicular "
    "distance. Expressing each ingredient in SI base units: force is mass "
    "times acceleration, kg m s⁻², and distance is a length in metres, so the "
    "moment of a force comes out in kg m² s⁻², which is option B. Option A "
    "lists kg m s⁻² — the base units of force alone, missing the extra "
    "length factor. Option C lists kg m s⁻¹, the base units of momentum, "
    "mass times velocity. Option D lists kg m² s⁻³, the base units of power, "
    "energy transferred per unit time. Only kg m² s⁻² is a force times a "
    "distance, so only B gives the base units of the moment of a force.")

S_A["2019-10-01:3"] = (
    "**Answer: C.** The five readings cluster tightly between 1.54 and 1.58 "
    "except one: 1.36 sits well below that band, so it is the anomalous "
    "reading and must be discarded before averaging. The correct route "
    "therefore averages the four remaining readings — "
    "1.57 + 1.54 + 1.55 + 1.58 = 6.24 mm spread across the four of them — "
    "and then squares half that mean diameter before multiplying by π: "
    "A = πr² with r equal to half the mean. A and B square the full diameter "
    "without halving it first — they use the diameter where the radius is "
    "wanted, which overstates the area by a factor of four. D fails for a "
    "different reason: it averages all five "
    "readings, so the anomalous 1.36 drags the mean low and distorts the "
    "area. Only C discards the anomaly and squares half the mean diameter.")

S_A["2019-10-01:4"] = (
    "**Answer: D.** Work done is force multiplied by displacement, so the "
    "area under a force against displacement graph — and equally under a "
    "force against extension graph — is work done directly, in joules. Power "
    "is energy transferred per unit time, so power multiplied by time is "
    "energy transferred: the area under a power against time graph is also "
    "work done. Stress is force divided by area and strain is extension "
    "divided by original length, so the area under a stress against strain "
    "graph carries (force/area) × (extension/length): the force-times-"
    "extension of work done divided by the extra factor of area times length. "
    "That area is work done per unit volume, in joules per cubic metre, not "
    "work done. So whichever letter carries the power graph and whichever "
    "carry the two force graphs — options A, B and C between them — their "
    "areas are all work done, and only D, the stress against strain graph, "
    "gives work done per unit volume instead.")

S_A["2019-10-01:5"] = (
    "**Answer: B.** The resultant velocity and its two perpendicular "
    "components form a right-angled triangle with the resultant as the "
    "hypotenuse, so Pythagoras gives v² = vH² + vV². The steps move at "
    "0.5 m s⁻¹ overall and the vertical component is 0.3 m s⁻¹ upwards, so "
    "the horizontal component satisfies vH² = 0.5 × 0.5 − 0.3 × 0.3 = 0.16, "
    "giving vH = √0.16 = 0.4 m s⁻¹. A, C and D do not survive that geometry: "
    "subtracting the magnitudes directly to get 0.5 − 0.3 = 0.2 m s⁻¹ treats "
    "the components as collinear when they are perpendicular, and any value "
    "larger than the 0.5 m s⁻¹ resultant is impossible for a component. The "
    "horizontal component is 0.4 m s⁻¹, which is B.")

S_A["2019-10-01:6"] = (
    "**Answer: C.** A weight is not a contact force: it acts at the object's "
    "centre of gravity, wherever that point sits. For the uniform cube the "
    "centre of gravity is at the geometric centre of the cube, so the cube's "
    "weight Wc must be drawn from a point at the middle of the cube. The "
    "force drawn in the wrong position is C: its dot places Wc away from the "
    "centre, misrepresenting the point at which the weight can be considered "
    "to act. B and D, by contrast, draw their forces where those forces "
    "genuinely apply — contact forces belong at the surfaces where the "
    "objects touch — so their positions are correct as drawn. The placement "
    "is not cosmetic either: moving a force's point of application changes the moment it exerts "
    "about any pivot, so a weight drawn away from the centre gives the wrong "
    "turning effect. C is the wrongly positioned "
    "force.")

S_A["2019-10-01:7"] = (
    "**Answer: C.** A Newton's-third-law pair is two forces of the same type "
    "acting on two different objects: when the cube pushes down on the table, "
    "the table pushes back up on the cube with an equal force at the same "
    "instant, and the two forces never act on the same body. That mutual pair "
    "is what option C describes. Option B's equation Rc = Wc is not it: the "
    "table's upward reaction on the cube and the cube's weight both act on "
    "the same object, so their balance is ordinary equilibrium, not a "
    "third-law interaction. Option A fails because it balances the "
    "floor's reaction on the table against the cube's weight alone, which "
    "ignores the weight of the table itself — and in any case that is again "
    "an equilibrium claim, not a law-three pair. Option D states a correct "
    "equation too, but it pairs forces that are not the mutual "
    "push-and-pull of one interaction, so it is not an instance of the third "
    "law either. C is the statement that identifies a genuine third-law pair.")

S_A["2019-10-01:8"] = (
    "**Answer: C.** Every second, 4 kg of water must be raised through 10 m "
    "and given a speed of 5 m s⁻¹. The gravitational energy supplied each "
    "second is mgh, which for these numbers is 4 × 9.81 × 10 for the 10 m "
    "rise, and the kinetic energy given to the water each second is half the "
    "mass times the square of the exit speed, 4 × 5 × 5/2 for the 5 m s⁻¹ "
    "jet. Power is energy per unit time, and since both energy terms are "
    "delivered every second, the minimum power output is the sum of those "
    "two rates — which is option C. The other options each misaccount the "
    "energy: A and B leave out one of the two rates or attach the mass "
    "factor to only one of them, and D subtracts one rate from the other, "
    "none of which can give the minimum output — dropping the kinetic term "
    "understates the power, dropping the lifting term ignores the 10 m rise "
    "altogether, and the two rates must be added, not netted.")

S_A["2019-10-01:9"] = (
    "**Answer: C.** For a body falling from rest, s = ½gt², so the distance "
    "fallen grows with the square of the time: doubling the time multiplies "
    "the distance fallen by four. Image 1 shows the instant of release, and "
    "image 2 comes one time interval later with the sphere one unit of "
    "distance below the start. Image 3 comes 2 units of time after release, "
    "so by the doubling rule the sphere has then fallen 4 units of distance — "
    "four times the image-1-to-image-2 separation. The only position four units of "
    "distance below the release point is R, so the sphere is at R in image 3. "
    "A, B and D each name a position whose fall distance is not the required "
    "four units below the release point, so none of them matches the doubling "
    "rule; the position in image 3 is R, which is option C.")

S_A["2019-10-01:10"] = (
    "**Answer: B.** The stiffness of a spring is its spring constant k, and "
    "the force needed to compress it by a distance x follows Hooke's law, "
    "F = kx. The first spring needs F = kx. The second spring has double the "
    "stiffness, k′ = 2k, and it is compressed by the same distance x, so it "
    "needs F′ = k′x = 2kx = 2F. Doubling the stiffness doubles the force at "
    "the same compression, because the force is proportional to the stiffness "
    "when x is fixed. A, C and D each break that proportionality: leaving "
    "the force unchanged ignores that F tracks k directly at fixed x, and "
    "any other multiple would need the stiffness or the compression to "
    "change, and neither does. The magnitude of the force on the second "
    "spring is 2F, which is B.")

S_A["2019-10-01:11"] = (
    "**Answer: the work done on the box decreases as θ increases, and "
    "increases as θ decreases.** The box moves horizontally, so only the "
    "horizontal component of the pull does work on it: that component is "
    "F cos θ, and the work done over the fixed distance s is W = F cos θ × s. "
    "As θ increases, cos θ decreases, so the horizontal component shrinks and "
    "the work done on the box over the same distance decreases with it; with "
    "the rope pulled toward a right angle the horizontal component vanishes "
    "altogether and the work done tends to zero. Lowering θ does the "
    "opposite: cos θ grows toward its maximum and the work done increases "
    "toward F × s. The vertical component of F never contributes, because the "
    "box has no vertical displacement — the whole variation of the work done "
    "is carried by cos θ.")

S_A["2019-10-01:12-a"] = (
    "**Answer: gradient = mg/F.** While the trolley runs down the slope it "
    "loses gravitational potential energy mgh, and on the horizontal section "
    "that energy is all transferred to work done against the frictional "
    "force F over the stopping distance d: mgh = Fd. Rearranging for the "
    "plotted quantities gives d = (mg/F) × h, which is the equation of a "
    "straight line through the origin with d on the vertical axis and h on "
    "the horizontal axis. The gradient of the d-against-h graph is therefore "
    "the coefficient of h, which is mg/F — the weight of the trolley divided "
    "by the frictional force. Equivalently, dividing mgh = Fd through by h "
    "and by F separately gives d/h = mg/F, and d/h is exactly the ratio the "
    "gradient of the graph measures.")

S_A["2019-10-01:12-b"] = (
    "**Answer: the student was correct: v = √(2gh)/2 = √(gh/2).** Ignoring "
    "friction, trolley A's loss of gravitational potential energy mgh becomes "
    "kinetic energy on the level: mgh = ½mu², so its speed just before the "
    "collision is u = √(2gh). Trolley B is initially at rest, and after the "
    "collision the two identical trolleys move off joined together, so "
    "conservation of momentum gives mu = (m + m)v. Solving, v = mu/(2m) = "
    "u/2 = √(2gh)/2, and since 2 = √4 this is √(2gh/4) = √(gh/2) — exactly "
    "the student's prediction. Momentum conservation is the essential step: "
    "equating the energy before and after the collision directly would give "
    "v = √(gh), which is wrong because kinetic energy is not conserved when "
    "the trolleys couple together — some of it is transferred to "
    "deformation and sound at the moment of impact. The route through "
    "momentum gives √(gh/2), so the student's prediction stands.")

S_A["2019-10-01:13-a"] = (
    "**Answer: an upper level 4.5 m high is not sufficient.** Resolve the "
    "launch velocity: the vertical component is 33 sin 28° = 15.5 m s⁻¹ and "
    "the horizontal component is 33 cos 28° = 29.1 m s⁻¹. For the ball to "
    "travel the required 102 m horizontally, the flight time would have to "
    "be t = 102/29.1 = 3.50 s (92 + 10 = 102 m). In that time the vertical "
    "displacement, s = uvt − ½gt², works out to −5.8 m: while still crossing "
    "the 102 m mark the ball would already be 5.8 m below the lower launch "
    "level, so a rise of more than 5.8 m above it would be needed for the "
    "trajectory to reach 102 m from a raised level. The "
    "proposed upper level raises the launch point by only 4.5 m, which is "
    "less than the required 5.8 m, so a ball launched from it reaches the "
    "ground before covering 102 m. The height is insufficient.")
