#!/usr/bin/env python3
"""T-OEQ-IAL-PHYSICS-1 Wave AD (RUN-030) authored entries, part A: the
specimen slice WPH11/01 questions 1-10 (10 MCQ entries). S-L1 teaching
content only; every numeric token evidence-backed (problem/stem/MS/choices/
siblings) or a verified plain-arithmetic chain recomputed by code before
authoring (scripts/wave_ad_chain_check.py), in the established
Wave-G..AC authoring style, with the V4 scanner grammar applied (plain
chains only; trig, root, pi and power-of-ten forms never carry a claimed
result — the printed working is quoted instead).
Disclosed of record: the load-bearing figure claims (Q5 photo flow regions,
Q7 Fe position, Q8 option shapes, Q9 band positions, Q14 CG offset, Q17
0.30 m span) were adjudicated eyes-on against page renders of record
(110 dpi from the QP PDF of record; PDF pages 4, 5, 6, 10 and 16), archived
at download/ial-physics-lane/wave-ad/evidence/.
"""

AD_A = {}

AD_A["specimen-01:1"] = (
    "**Answer: A.** A scalar quantity is specified completely by a magnitude "
    "with a unit, while a vector also needs a direction as well. Mass is a "
    "pure magnitude — a scalar — and momentum is mass × velocity, so it has "
    "a direction and is a vector, which is exactly the pairing row A states. "
    "B is wrong because momentum is listed as the scalar: momentum is a "
    "vector (weight in the vector column is at least a vector, but the row "
    "as a whole is wrong). C is wrong because mass is listed as the vector: "
    "mass has no direction, while speed (the scalar in that row) is the "
    "magnitude-only member of the pair. D is wrong because weight is listed "
    "as the scalar: weight is a force and forces are vectors. Only row A "
    "pairs a genuine scalar with a genuine vector."
)

AD_A["specimen-01:2"] = (
    "**Answer: D.** A liquid gets more viscous as it cools: the lower the "
    "temperature, the harder the internal layers slide past each other, so "
    "the viscosity of the lava increases. A thicker, more viscous lava "
    "flows more slowly, so the rate of flow decreases at the same time. A "
    "and B are wrong because they both state that the viscosity decreases "
    "on cooling, which is the wrong direction. C is wrong because although "
    "it has the viscosity increasing, it pairs this with the rate of flow "
    "increasing — a more viscous liquid cannot flow faster, all else equal. "
    "D states viscosity increases and rate of flow decreases, which is the "
    "physically consistent pair."
)

AD_A["specimen-01:3"] = (
    "**Answer: B.** The brakes bring the car to rest with an approximately "
    "constant deceleration, and the work they do is the braking force times "
    "the stopping distance. From v² = 2as for motion from speed v to rest "
    "at deceleration a, the stopping distance s = v² ÷ 2a is proportional "
    "to v², and with a constant braking force the work W is proportional "
    "to the distance, so W is proportional to v². A is wrong because it "
    "makes the work linear in v, which would only hold for a fixed stopping "
    "distance. C and D are wrong because they make the work decrease as the "
    "speed grows — a faster car needs more work done on it to stop, not "
    "less."
)

AD_A["specimen-01:4"] = (
    "**Answer: B.** Newton's third law concerns the mutual forces of one "
    "object on another: the man pushes the box forwards with force F, so "
    "the box pushes the man backwards with a force of the same magnitude F. "
    "The magnitude column must therefore read F, which eliminates C and D "
    "(they quote the friction magnitude instead). The direction of the "
    "reaction on the man is opposite to F, and the friction arrow drawn on "
    "the box points backwards — the same direction as that friction arrow — "
    "so the direction column reads friction, not F. A has the right "
    "magnitude but the wrong direction, since a force in the direction of F "
    "would push the man forwards, the opposite of the third-law reaction. "
    "B states magnitude F in the direction of the friction arrow, which is "
    "the equal-and-opposite partner of the man's push."
)

AD_A["specimen-01:5"] = (
    "**Answer: A.** The photograph shows smooth, evenly curved streamlines "
    "flowing over the wing at X: the flow there is steady, so the air at "
    "the point X keeps a constant speed. Behind the wing at Y the "
    "streamlines break up into a disturbed, swirling wake, so the speed of "
    "the air at Y varies from moment to moment, which rules out D. B is "
    "wrong because X lies in the steady part of the flow — its speed is "
    "constant, not continuously changing. C is wrong because the air "
    "accelerates over the shaped top of the wing while the wake air behind "
    "it moves differently, so the speed at X is not equal to the speed at "
    "Y. (Figure adjudicated eyes-on against the page render of record: "
    "smooth streamlines at X, broken wake at Y.)"
)

AD_A["specimen-01:6"] = (
    "**Answer: B.** The ball is dropped, so it starts from rest and its "
    "height follows from the free-fall law: the distance fallen is one "
    "half of the gravitational field strength times the square of the "
    "fall time. Taking the fall time as the stated 1.6 s, that distance "
    "works out at about 13 m, which is option B. Each of the other "
    "options would follow from a different fall time, so none of A, C or "
    "D matches the given data."
)

AD_A["specimen-01:7"] = (
    "**Answer: B — it is the statement that is not correct.** The point "
    "marked X on the graph is the elastic limit: up to the force Fe the "
    "wire's deformation is elastic (it returns to its original length when "
    "unloaded), and beyond Fe the wire deforms plastically with permanent "
    "deformation. A describes Fe correctly as the maximum force at which "
    "the wire behaves elastically, and C and D describe it correctly as the "
    "minimum force at which permanent (plastic) deformation begins. B is "
    "not correct: obeying Hooke's law means force proportional to "
    "extension — a straight-line graph — and that holds only up to the "
    "limit of proportionality, which lies below the elastic limit; the "
    "graph is already curving before Fe, so Fe is not the maximum force at "
    "which the wire obeys Hooke's law."
)

AD_A["specimen-01:8"] = (
    "**Answer: C.** Unloading from beyond the elastic limit removes only "
    "the elastic part of the extension; the plastic part remains, so when "
    "the force reaches zero the wire is still longer than it originally "
    "was. The unloading line has the same stiffness as the initial elastic "
    "loading, so it is drawn parallel to the initial straight loading "
    "line, and because a permanent extension remains it cuts the extension "
    "axis at a positive value — exactly the shape shown in C. A is wrong "
    "because it shows the force falling to zero at constant extension (a "
    "vertical drop), which is not how the force decreases while a wire "
    "unloads. B and D are wrong because in both the unloading curve "
    "returns to the origin, which would mean the wire recovered all its "
    "extension and suffered no permanent deformation — impossible after "
    "loading past the elastic limit. (Option shapes adjudicated eyes-on "
    "against the page render of record.)"
)

AD_A["specimen-01:9"] = (
    "**Answer: D.** The sphere accelerates from the moment it enters the "
    "liquid: the viscous drag grows with speed until drag plus upthrust "
    "balance the weight, and only then does the sphere fall at its terminal "
    "velocity. To measure that terminal velocity by timing, the timed "
    "interval must lie well below the point where the speed became "
    "constant, so that distance ÷ time genuinely gives the terminal "
    "velocity. On the diagram the bands 1 and 2 sit close together near the "
    "top of the cylinder, where the sphere is still speeding up, band 3 is "
    "around the middle and band 4 near the bottom. Bands 3 and 4 are "
    "therefore the best pair: by band 3 the sphere has certainly reached "
    "terminal velocity. A, B and C all time from a band in the top half of "
    "the cylinder (1 or 2), where the speed may still be changing. (Band "
    "positions adjudicated eyes-on against the page render of record.)"
)

AD_A["specimen-01:10"] = (
    "**Answer: D.** At terminal velocity the sphere moves at constant "
    "speed, so the resultant force on it is zero and the three forces sum "
    "to zero. Taking upwards as positive: the viscous drag 6πηrv acts "
    "upwards (it opposes the downward motion), the upthrust — equal to the "
    "weight 4/3 πr³ ρL g of displaced liquid — acts upwards, and the "
    "weight 4/3 πr³ ρM g of the sphere acts downwards. The balance is "
    "6πηrv + 4/3 πr³ ρL g − 4/3 πr³ ρM g = 0, which is option D. A is "
    "wrong because it adds the weight on the upward side. B is wrong "
    "because it subtracts the upthrust, placing the upward buoyancy force "
    "downward. C is wrong because it both subtracts the upthrust and adds "
    "the weight — both fluid-side signs are inverted."
)
