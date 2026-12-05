# Khaka: Physics 11, Chapter 6, Systems of Particles and Rotational Motion (keph106)

Read fully on 4 Dec 2026.
- 34 pages; 33 figures:
  - translation, rolling and rotation (6.1–6.6);
  - two-particle and rod CM (6.7–6.8);
  - examples (6.9–6.11);
  - exploding projectile (6.12);
  - radium decay (6.13);
  - binary stars (6.14);
  - right-hand rules (6.15);
  - v = ω × r (6.16–6.17);
  - torque (6.18);
  - constant-velocity L (6.19);
  - equilibrium and couples (6.20–6.22);
  - lever (6.23);
  - CG (6.24–6.25);
  - examples (6.26–6.27);
  - dumbbell (6.28);
  - angle (6.29);
  - work by torque (6.30);
  - flywheel (6.31);
  - swivel chair and acrobat (6.32).
- 2 tables: 6.1 moments of inertia; 6.2 linear against rotational.
- A bicycle-rim experiment box; 12 examples; 17 exercises.

## Reading findings
- **Superscript degree signs are read as zeros:** "θ and (**3600**– θ)", "smaller angle (**<1800**)", "θ = **00** or **1800**", "**sin900**".
  - A script would read 360° as "3600", 180° as "1800" and 90° as "900". sin 900 is a valid number, so nothing obviously breaks.
  - **A check:** an angle above 360 next to a trig function or "angle" is a reading suspect. Re-read from the image.
  - This is a new reading-error type, beyond the Symbol-font Greek losses.
- **Vectors vanish from example statements:**
  - Example 6.4 reads "a = and b ="; the vectors appear only in the answer.
  - **Example 6.5** reads "Find the torque of a force + – about the origin … position vector is ."; the force and position vectors are gone from the question, and **the answer τ = 2î + 12ĵ + 10k̂ is missing entirely** (recomputed from the answer's r and F).
  - Equation-image reading is needed (2b).
- **Square roots lost again:** "BC = 2 2 m" for 2√2; "F1 = W 4 2" for W/(4√2); "k = L 12" for L/√12. Caught by the dimensional and number checks (Physics 5).
- **Greek lost:** "r × dp/dt = r × F = **t**" for τ.
- **Two-column scramble:** the bicycle-rim box is shredded word by word; Example 6.9's solution interleaves with §6.9.

## What kind of chapter this is
**From a point to a body.**
- Extended bodies are systems of particles with a centre of mass whose motion obeys **MA = F_ext**.
- Rigid bodies add **rotation**, with a parallel vocabulary: θ, ω, α, I, τ, L.
- It also covers:
  - the cross product (the maths for τ and L);
  - equilibrium (forces and torques both zero);
  - the centre of gravity;
  - moments of inertia;
  - rotational kinematics and dynamics (τ = Iα);
  - conservation of angular momentum.

A golden film must:
- **simulate rigid bodies** (velocity fields, spinning bodies, precession) so every arrow is computed;
- make the **3D right-hand rules** concrete;
- build the **linear ↔ rotational analogy** as a visible two-column structure.

## Section by section

### 6.1 What motions can a rigid body have?
- **Book content:**
  - A rigid body keeps all its inter-particle distances (an ideal).
  - **Pure translation:** all particles share the same velocity (a block sliding).
  - **Rolling:** not pure translation; the contact point has v = 0 without slipping (Fig 6.2).
  - **Rotation about a fixed axis:** every particle moves in a circle perpendicular to the axis, centred on it; points on the axis stay still (a fan, a potter's wheel, a giant wheel).
  - **A moving axis:** a spinning top precesses; a pedestal fan oscillates; one point fixed.
  - **Summary:** unconstrained means translation, or translation plus rotation; pivoted means rotation.
  - The chapter restricts itself to fixed axes.
- **How a golden film shows it:**
  - **Velocity arrows on every point (golden, computed v = V + ω × r):**
    - a sliding block, every arrow the same;
    - a rolling cylinder, arrows varying: **the bottom point 0, the centre V, the top 2V**, the arrows all perpendicular to the line from the contact point (extra knowledge, accurate);
    - a spinning wheel on a fixed axle, arrows circling, zero on the axle.
  - **Fig 6.6 alive:** the same book thrown twice, once sliding (its marked corner keeps its orientation) and once spinning (the corner rotates). The centre of mass traces the same path in both.
  - **The top precessing** (rigid-body simulation) and a pedestal fan oscillating. "Ek bindu fixed, axis ghoomti hai."
- **Line kinds:**
  - **velocity field on a body** (NEW: computed arrows on all points; translation against rolling against rotation);
  - same path, different spin;
  - precession demo.
- **Vastu-kosh:** block and incline; cylinder; ceiling fan; potter's wheel; giant wheel; top; pedestal fan; a book with a marked corner.
- **Code computes:** velocity fields (v = V + ω × r); rigid-body ODE for the top (a simple symmetric-top integrator).
- **Rationalisation note:** **the rolling-motion section was removed** from this edition, yet Figs 6.2 and 6.6, the opening discussion and Points to Ponder 2 (K = K′ + MV²/2) still rely on it. The film keeps rolling as a picture (extra) but doesn't teach rolling dynamics as book content.

### 6.2 Centre of mass
- **Book content:**
  - **Two particles:** X = (m₁x₁ + m₂x₂)/(m₁ + m₂), a mass-weighted mean (the midpoint if the masses are equal).
  - n particles; 2D; three equal masses give the **centroid**; 3D: **R = Σmᵢrᵢ/M**. Σmᵢrᵢ = 0 about the CM.
  - **Continuous bodies:** R = (1/M)∫r dm; symmetry puts the CM at the geometric centre for homogeneous rods, rings, discs and spheres (the reflection argument).
  - **Example 6.1:** an equilateral triangle of side 0.5 m with masses 100, 150 and 200 g gives **X = 5/18 m, Y = 1/(3√3) m**, not the centroid ("Why?").
  - **Example 6.2:** a triangular lamina's CM lies on the medians, so at the centroid.
  - **Example 6.3:** an L-shaped lamina (three 1 m squares, 3 kg) gives **X = Y = 5/6 m**, on the line OD.
- **How a golden film shows it:**
  - **The see-saw slider:** two masses on a light rod with a fulcrum that slides to the balance point; changing a mass moves the balance point toward the heavier one. The formula appears as the slider settles (computed).
  - **The triangle of unequal masses:** three spheres sized by mass; the CM dot computed and shown off-centroid, pulled toward the 200 g mass. "Bhaari kone ki taraf khinchta hai."
  - **Symmetry pairs:** a rod with element pairs at ±x lighting up and cancelling, so the CM is at the middle. Then a ring, a disc, a sphere.
  - **The L-shape:** three squares, each with its own CM dot, combined as three point masses, so 5/6, 5/6, on the diagonal (symmetry). Then **"can the CM be outside the body?"** (Exercise 6.1): a ring's CM in empty space; a boomerang (extra); the L-shape's CM sits just inside the corner (computed).
  - **The spinning wrench (golden, extra classic):** a wrench thrown spinning across a table or through the air. Its handle and jaws wobble wildly, but **one point (the CM) moves in a straight line or a parabola**. Computed rigid-body simulation with the CM trace highlighted.
- **Line kinds:**
  - **balance-point slider** (NEW: the weighted mean as a physical balance);
  - **symmetry pairs cancel** (NEW: the integral argument shown as paired elements);
  - **composite body** (sub-parts' CMs combined);
  - **CM outside the body**;
  - **the calm point in a wild motion** (NEW: the CM trace in a spinning object).
- **Vastu-kosh:** rod and masses with a fulcrum; triangle with mass spheres; rod, ring, disc and sphere with element pairs; L-shaped lamina; wrench.
- **Code computes:** CMs (numpy); X = 5/18 = **0.278 m**, Y = **0.192 m**; the L-shape's 5/6 m; the wrench simulation.
- **Traps:**
  - **Centroid = CM only for equal masses or a uniform body** (Example 6.1's "Why?").
  - "Homogeneous" means uniform density.

### 6.3 Motion of the centre of mass; 6.4 linear momentum of a system
- **Book content:**
  - MR = Σmᵢrᵢ; MV = Σmᵢvᵢ; MA = ΣFᵢ. Internal forces cancel (third law), so **MA = F_ext**.
  - The CM moves as if all the mass were there and all external forces acted there, whatever the internal motions. This justifies treating bodies as particles in earlier chapters.
  - **Fig 6.12:** a projectile explodes mid-air; **the CM continues on the same parabola**.
  - P = MV; dP/dt = F_ext; if F_ext = 0, P is constant (three components).
  - **Radium → radon + alpha:** the CM keeps moving uniformly; in the CM frame the products fly back to back.
  - **Binary stars:** in the lab frame the paths look complicated; in the CM frame both circle the CM, diametrically opposite.
  - The CM frame is convenient.
- **How a golden film shows it:**
  - **The exploding firework (golden, computed):** a shell on a parabola bursts into fragments flying in all directions; a glowing marker at the computed CM of all fragments **keeps tracing the original parabola** until the first fragment lands (extra caveat: after a fragment hits the ground an external force acts).
  - **Radium decay in two frames:** a moving radium nucleus splits; in the lab frame the alpha and radon go off at angles; switch to the CM frame and they fly exactly back to back, the alpha faster (in the mass ratio 222 : 4; computed speeds from momentum balance).
  - **Binary stars in two frames (golden):** two equal-mass stars; the lab-frame loopy paths (as the CM drifts) against the CM frame's two circles. A frame toggle shows the same motion two ways.
- **Line kinds:**
  - **the CM ignores internal chaos** (fragments scattered, CM unchanged);
  - **frame toggle** (NEW: lab ↔ CM frame for the same event, computed);
  - momentum balance bars.
- **Vastu-kosh:** firework shell and fragments; radium, radon and alpha particles; binary stars with orbits; a frame-toggle control.
- **Code computes:** fragment trajectories with momentum conservation (random but constrained); the CM path; decay speeds; two-body orbits (Kepler, equal masses).
- **Traps:**
  - **The fragments' CM follows the parabola only until some fragment is stopped by the ground** (an external force). The book doesn't say it; add it as extra so no misconception forms.
  - "Internal forces can't move the CM" is not "internal forces can't move parts".

### 6.5 The vector product
- **Book content:**
  - **|a × b| = ab sin θ**, perpendicular to the plane; direction by the right-handed screw or the right-hand rule (the smaller angle, below 180°).
  - **Not commutative:** a × b = −b × a. Distributive. a × a = 0.
  - î × ĵ = k̂, cyclic (ĵ × k̂ = î, k̂ × î = ĵ); the reverse order gives negatives.
  - The component form and the determinant.
  - "**Under reflection (i.e. on taking the plane mirror image) we have x → −x, y → −y and z → −z** … a × b does not change sign".
  - **Example 6.4:** a = 3î − 4ĵ + 5k̂, b = −2î + ĵ − 3k̂: a·b = **−25**; a × b = **7î − ĵ − 5k̂**; b × a = −7î + ĵ + 5k̂.
- **How a golden film shows it:**
  - **The right hand in 3D (golden):** a hand model (generic, no real person) curling from a to b with the thumb giving c; the camera orbits so the direction is unambiguous. Then the screw turning and advancing.
  - **Magnitude as area:** the parallelogram on a and b shades; its area equals |a × b| (Exercise 6.4: the triangle is half). Rotating b changes the area (sin θ), zero when parallel.
  - **The determinant as a mechanical recipe:** the 3×3 grid with cover-up steps producing 7, −1, −5 (computed and checked).
  - **Order matters:** a × b points up, b × a points down. One flip of the hand.
- **Line kinds:**
  - **3D right-hand rule** (NEW: an orbiting hand model with vectors);
  - **cross product as area**;
  - **determinant recipe** (step-by-step computation, checked);
  - order-flip comparison.
- **Vastu-kosh:** 3D axes; vectors; a right-hand model; a screw; a parallelogram; a determinant grid.
- **Code computes:** cross and dot products (numpy); parallelogram area; the determinant steps.
- **Book error:** **"Under reflection (plane mirror image) x → −x, y → −y, z → −z" is wrong.**
  - A plane mirror reverses only **one** coordinate (the one perpendicular to the mirror).
  - Reversing all three is **inversion through a point** (the parity transformation).
  - The conclusion (a × b is unchanged when a → −a, b → −b) is about inversion.
  - The film says "teeno nirdeshank ulte = bindu se ulatna (inversion)", or leaves out this optional paragraph; the review page notes it.
- **Traps:**
  - **Use the smaller angle** between the vectors.
  - The cyclic order (i → j → k) is positive.
  - **Left-hand mistakes:** the film never shows a left hand for this rule.

### 6.6 Angular velocity; v = ω × r; angular acceleration
- **Book content:**
  - ∆θ/∆t → ω = dθ/dt; v = ωr for each particle (r is the perpendicular distance); the same ω for all particles, so it is "the angular velocity of the body".
  - **ω is a vector along the axis** (right-handed screw), accepted without proof.
  - **v = ω × r** with r from an origin on the axis (ω × OC = 0, so ω × CP; magnitude ωr⊥, tangential). It also holds with one point fixed (the top; "[Fig. 6.6(a)]").
  - For a fixed axis ω's direction is fixed; in general both its magnitude and direction change.
  - **α = dω/dt**; for a fixed axis it is a scalar.
- **How a golden film shows it:**
  - **One ω, many speeds:** a rotating disc with points at different radii. Their speed arrows grow with r (v = ωr) while all sweep the same angle per second (equal angle markers, computed). A merry-go-round: the outer horse moves faster.
  - **ω as an arrow along the axle:** a spinning wheel with the ω vector shown along the axle by the right-hand rule; reversing the spin flips the arrow.
  - **v = ω × r, constructed:** r from an origin on the axis to a point; split into OC (along the axis, contributes nothing) and CP (the radius); ω × CP gives the tangent arrow. Animated vector construction.
- **Line kinds:**
  - **one ω, many v** (NEW: the same angle, different speeds by radius);
  - **axial vector** (ω along the axis);
  - vector decomposition construction.
- **Vastu-kosh:** disc with marked points; merry-go-round; wheel with axle; vector arrows.
- **Code computes:** speeds by radius; ω × r; angle sweeps.
- **Book slips:**
  - **"[Fig. 6.6(a)]" for the top should be Fig. 6.5(a)** (a stale cross-reference; the film never cites figure numbers).
  - "kinetic variables" for **kinematic** variables (§6.6.1).

### 6.7 Torque and angular momentum
- **Book content:**
  - **The door:** a force at the hinge does nothing; at the edge, perpendicular, it is most effective.
  - Torque is "**also referred to as torque or couple**".
  - **τ = r × F;** |τ| = rF sin θ = r⊥F = rF⊥; zero if r = 0, F = 0, or the line of action passes through the origin. Dimensions ML²T⁻² (like energy, but a vector); N m. Reversing F reverses τ; reversing both keeps it.
  - **Angular momentum l = r × p;** |l| = rp sin θ = r⊥p = rp⊥.
  - **dl/dt = τ** (since v × mv = 0): the rotational second law for a particle.
  - **Bicycle-rim box:** a spinning rim held by one string **precesses** about it; torque makes the angular momentum precess.
  - **System:** L = Σrᵢ × pᵢ; internal torques cancel if the forces are central and third-law pairs, so **dL/dt = τ_ext**; if τ_ext = 0, L is constant (three components).
  - **Example 6.5:** the torque of 7î + 3ĵ − 5k̂ at r = î − ĵ + k̂ (the answer is lost in reading; recomputed **τ = 2î + 12ĵ + 10k̂**).
  - **Example 6.6:** a particle at constant velocity has constant l about any point (r sin θ = OM is constant; the direction is fixed). "Is there any external torque?"
- **How a golden film shows it:**
  - **The door (golden):** the same push at three places (the hinge, the middle, the edge) and at different angles. The door's angular acceleration is computed (τ/I) and shown as a spin-up meter. Then the **lever arm**: the perpendicular from the hinge line to the force's line of action, drawn as a dashed line. "Bal ki kriya-rekha ki doori."
  - **A spanner and pipe extension:** a stuck nut loosened by a longer arm (torque = r⊥F; computed with the force needed).
  - **τ = r × F in 3D:** the right-hand rule again; the torque arrow along the hinge axis.
  - **Constant velocity, constant L (golden, extra geometry):** a particle gliding in a straight line past a point O; the line from O to it **sweeps equal areas in equal times** (triangles with the same base along the path and the same height OM). That is why l stays constant. **Link to Kepler's second law** (the Gravitation chapter): a planet keeps L constant too.
  - **The bicycle-rim experiment (golden, simulated plus real):**
    - held by one string, the non-spinning rim falls over;
    - the spinning rim doesn't fall: it turns slowly around the string;
    - torque (gravity × lever arm) shown as an arrow, L along the axle;
    - the tip of L swings toward τ, which is precession.
    - Computed with a gyroscope ODE; a real-footage reference if licensed. The book's "verify all these statements" is done on screen.
- **Line kinds:**
  - **lever-arm construction** (NEW: the perpendicular distance to the line of action);
  - **same force, different place**;
  - **equal areas from a straight line** (NEW: the geometric proof of constant L);
  - **gyroscope precession** (NEW: the τ and L vectors with the L tip chasing τ, computed).
- **Vastu-kosh:** door with hinge; spanner, nut and pipe; 3D torque arrows; particle path with swept triangles; a bicycle rim with axle, strings and hand; τ and L vectors.
- **Code computes:**
  - torques and angular momenta (cross products);
  - **Example 6.5: τ = (2, 12, 10)** (computed);
  - swept areas;
  - gyroscope precession rate (Ω = τ/L, extra).
- **Book slips:**
  - **"Moment of force … also referred to as torque or couple"** and later "**a couple or torque**". A couple is a *pair of forces* that produces a torque; it is not a synonym for torque. The film says "couple ek jodi bal hai jo torque deta hai".
  - The internal-torque cancellation needs **central forces** (the book states the assumption). Good; keep it.
- **Traps:**
  - **Torque and work have the same units but are different quantities** (vector against scalar). The book says it; the film shows the unit "N m" for torque against "J" for work.
  - **Angular momentum exists even for straight-line motion** (about a point off the line). It surprises learners; Example 6.6 is the place to show it.

### 6.8 Equilibrium of a rigid body; principle of moments; centre of gravity
- **Book content:**
  - **Mechanical equilibrium:** ΣF = 0 (translational) and Στ = 0 (rotational), six scalar conditions (three if the forces are coplanar).
  - If ΣF = 0, Στ is independent of the origin.
  - **Partial equilibrium:**
    - equal parallel forces at the ends of a light rod give rotational but not translational equilibrium;
    - equal and opposite forces at the ends (**a couple**) give translational but not rotational equilibrium, pure rotation.
  - **Couples:** opening a bottle lid; a compass needle in Earth's field.
  - **Example 6.7:** the moment of a couple = AB × F, independent of the origin.
  - **The lever:** fulcrum, load, effort; d₁F₁ = d₂F₂; **M.A. = F₁/F₂ = d₂/d₁**; a see-saw; a balance beam.
  - **CG:** balancing a cardboard on a pencil tip; the CG is the point of zero gravitational torque; CG = CM in uniform gravity "**or gravity-free space**"; they differ if g varies; finding the CG by suspension (plumb lines).
  - **Example 6.8:**
    - a 70 cm, 4 kg bar on knife edges 10 cm from each end, with a 6 kg load at 30 cm;
    - **R₁ = 54.88 N, R₂ = 43.12 N**.
  - **Example 6.9:**
    - a 3 m, 20 kg ladder against a frictionless wall, its foot 1 m out;
    - **F₁ = 34.6 N; F = 34.6 N; N = 196 N; F₂ = 199 N at about 80°**.
- **How a golden film shows it:**
  - **Two kinds of partial equilibrium:** a rod floating in space (no gravity, extra framing) pushed at both ends the same way (it moves without turning) and opposite ways (it spins in place). Force and torque meters show which sum is zero.
  - **The see-saw (golden, Indian park):** a child and a parent balance by sitting at different distances. d₁F₁ = d₂F₂ computed live as the parent slides; the plank levels exactly at the computed point.
  - **Levers around you:** scissors, a nutcracker, a crowbar, the balance beam, the forearm (extra). Fulcrum, load and effort labelled; M.A. computed from the arm lengths.
  - **CG by balancing and by plumb lines:**
    - an irregular cardboard balanced on a pencil tip;
    - then hung from three holes with plumb lines;
    - the lines meet at one point (computed from the shape's polygon, so the lines really do meet at the CG).
    - A "Khud karke dekho" activity.
  - **The knife-edge bar (Example 6.8):** the bar, the load, the weight at the centre and two reaction arrows whose lengths are computed (54.88 against 43.12 N). Shift the load and watch the reactions change; at a knife edge the other reaction goes to zero (extra: tipping).
  - **The ladder (Example 6.9):** the force arrows (weight at the middle, the wall push horizontal, the floor's normal and friction), the moment arm about the foot drawn, and the solved values. Then **what if friction is too small?** The ladder slips (extra: the required µ = F/N = 0.177, computed).
- **Line kinds:**
  - **force and torque meters** (two conditions shown separately);
  - **balancing slider** (the see-saw);
  - **lever gallery** (everyday levers with M.A.);
  - **plumb-line construction** (NEW: the intersection found by experiment and computed);
  - **reaction arrows that respond** (NEW: move a load, the reactions recompute);
  - **free-body diagram with solved values** (the "force on A by B" rule from earlier chapters).
- **Vastu-kosh:**
  - rod with forces;
  - bottle lid and fingers;
  - compass needle;
  - see-saw with a child and a parent;
  - scissors, nutcracker, crowbar, balance;
  - irregular cardboard, pencil, plumb lines;
  - bar on knife edges with a load;
  - ladder, wall and floor.
- **Code computes:**
  - equilibrium solutions (linear equations);
  - **R₁ = 54.88, R₂ = 43.12 N; F₁ = 34.65 N, F₂ = 199.04 N, α = 79.98°** (computed);
  - polygon CGs;
  - the ladder's minimum µ.
- **Book slips:**
  - **"CG coincides with CM in uniform gravity or gravity-free space."** In gravity-free space there is no gravitational torque, so the "centre of gravity" isn't defined there. The film says "samaan gurutva mein".
  - "Example 6.9's α ≈ 80" (the degree sign is lost in reading).
- **Traps:**
  - **Taking moments about a smart point** (where unknown forces act) eliminates them; the book does this. The film highlights the choice.
  - **Anticlockwise positive** is a convention.
  - **The CG need not be inside the body.**

### 6.9 Moment of inertia
- **Book content:**
  - K = Σ½mᵢrᵢ²ω² = ½(Σmᵢrᵢ²)ω², so **I = Σmᵢrᵢ²**, the rotational analogue of mass. It depends on the mass distribution and the axis.
  - A ring about its axis: MR². Two masses on a light rod about the centre: Ml²/4.
  - **Table 6.1:**
    - rings: MR² about the axis, MR²/2 about a diameter;
    - rod about its middle: ML²/12;
    - disc: MR²/2 about the axis, MR²/4 about a diameter;
    - hollow cylinder: MR²; solid cylinder: MR²/2;
    - solid sphere: 2MR²/5;
    - derivations "beyond the scope".
  - **Radius of gyration** k (I = Mk²): rod k = L/√12; disc about a diameter k = R/2.
  - **Flywheel** "resists sudden increase or decrease of the speed of the vehicle … smooth ride".
- **How a golden film shows it:**
  - **Same mass, different spread (golden):**
    - a ring and a disc of equal mass and radius on frictionless axles, each given the same torque;
    - **the disc spins up twice as fast** (I_ring = 2 × I_disc);
    - computed α = τ/I with angular-speed meters.
    - "Mass kahan hai, yeh maayne rakhta hai."
  - **I as a sum you can see:** a body made of small beads; each bead's contribution mᵢrᵢ² shown as a bar growing with the **square** of its distance. The far beads dominate.
  - **Table 6.1 as a gallery:** each shape spinning about its axis with its formula; the same mass and radius, so the I values can be compared as bars (computed). The **axis matters**: the ring about its axis against about a diameter (MR² against MR²/2).
  - **Radius of gyration:** the whole mass squeezed into a single ring of radius k that spins exactly like the body. For a rod k = L/√12 ≈ 0.289L (computed).
  - **The flywheel** in an engine (extra, accurate): an engine's power strokes come in pulses; the heavy flywheel stores rotational energy and evens out the speed **of the crankshaft**. A pulse-torque against smoothed-speed graph from a small simulation.
- **Line kinds:**
  - **same torque, different I** (NEW: a spin-up race);
  - **contributions by r²** (bead bars);
  - **shape gallery with formulas**;
  - **equivalent ring** (radius of gyration);
  - **smoothing by inertia** (the flywheel simulation).
- **Vastu-kosh:**
  - ring, disc, rod, hollow and solid cylinders, sphere on axles;
  - bead models;
  - I bars;
  - equivalent ring;
  - engine flywheel with crankshaft (generic).
- **Code computes:** I from point masses (Σmr²) and from formulas; α = τ/I; k; flywheel speed smoothing (ODE with pulsed torque).
- **Loose wording (not an error; checked 5 December 2026):** **the flywheel "resists sudden increase or decrease of the speed of the vehicle … a smooth ride for the passengers"** misplaces the effect. A flywheel smooths the **engine's** rotation between power strokes, not the vehicle's speed changes (brakes and gears do that). The film says "engine ka ghoomna samaan rakhta hai"; the review page notes it.
- **Traps:**
  - **I is not a fixed property of a body; it depends on the axis.**
  - **The rotational KE ½Iω² is not extra energy beyond ½Mv²**; for a body rotating about a fixed axis through its CM, it is the KE.

### 6.10 Kinematics of rotation about a fixed axis
- **Book content:**
  - One degree of freedom (θ). ω = dθ/dt, α = dω/dt (scalars for a fixed axis).
  - **Analogous equations:** ω = ω₀ + αt; θ = θ₀ + ω₀t + ½αt²; ω² = ω₀² + 2α(θ − θ₀).
  - **Example 6.10:** derive ω = ω₀ + αt by integration.
  - **Example 6.11:**
    - a motor wheel goes from 1200 to 3120 rpm in 16 s;
    - ω₀ = 40π rad/s, ω = 104π rad/s, so **α = 4π rad/s²**;
    - θ = 1152π rad, so **576 revolutions**.
- **How a golden film shows it:**
  - **The analogy table built side by side (golden; Table 6.2's kinematic half):** the linear equations on the left; each symbol morphs into its rotational partner (x → θ, v → ω, a → α) on the right. The same structure, new letters.
  - **The motor wheel:** a tachometer needle sweeping 1200 → 3120 rpm; an rpm ↔ rad/s converter; a revolution counter ticking to 576 (computed from the equation and checked by summing the simulated angle).
- **Line kinds:**
  - **analogy morph** (NEW: equations transforming symbol by symbol from linear to rotational);
  - **unit converter** (rpm ↔ rad/s);
  - **counter checked by simulation**.
- **Vastu-kosh:** an equation pair layout; tachometer; motor wheel; revolution counter.
- **Code computes:** α = 4π; θ = 1152π; 576 rev (computed); a simulation cross-check.
- **Trap:** **rpm must be converted to rad/s** (× 2π/60). The commonest slip.

### 6.11 Dynamics of rotation about a fixed axis
- **Book content:**
  - Only the forces in planes perpendicular to the axis and the perpendicular parts of position vectors matter; constraint forces cancel the other torque components.
  - **Work by a torque: dW = τ dθ**, so **P = τω**.
  - In a rigid body the work goes into KE: d(½Iω²)/dt = Iωα, so **τ = Iα** (the rotational second law).
  - **Table 6.2:** x ↔ θ, v ↔ ω, a ↔ α, M ↔ I, F = Ma ↔ τ = Iα, dW = F ds ↔ "W = τ dθ", K = Mv²/2 ↔ Iω²/2, P = Fv ↔ τω, p = Mv ↔ L = Iω.
  - **Example 6.12:**
    - a cord on a 20 kg, 20 cm flywheel pulled with 25 N;
    - τ = 5.0 N m, I = 0.4 kg m², **α = 12.5 s⁻²**;
    - work for 2 m of cord = **50 J**;
    - θ = 10 rad, ω² = 250, so **KE = 50 J**;
    - work = KE (no friction).
- **How a golden film shows it:**
  - **The flywheel and the cord (golden):** a hand pulls the cord steadily; the wheel spins up. The **live energy bars** (from Physics 5) show the work done by the pull (F × distance) filling exactly as the rotational KE (½Iω²) fills: 50 J each at 2 m. Computed from a simulation, so the two bars are checked to match.
  - **The full analogy table (Table 6.2):** nine rows appearing as pairs, each with a mini animation on both sides (a pushed block against a twisted wheel).
  - **Why only perpendicular forces count:** a force along the axle pushes the wheel sideways (resisted by the bearings), not round. A force in the plane turns it.
- **Line kinds:**
  - **live energy bars** (reused);
  - **analogy table with paired mini scenes**;
  - **what counts for rotation** (axial against in-plane forces).
- **Vastu-kosh:** flywheel, cord and hand; bearings; energy bars; analogy table layout.
- **Code computes:** α; the work; ω² = 2αθ; KE (all computed, matching the book); the simulation check.
- **Book slips:**
  - **Table 6.2 writes "Work W = τ dθ"; it should be dW = τ dθ** (the book writes it correctly in Eq. 6.39).
  - "**OP₁ = OC + OP₁**" should be OC + CP₁ (§6.11 typo).

### 6.12 Angular momentum for fixed-axis rotation; conservation
- **Book content:**
  - A particle's l = OC × mv + CP × mv; the part along the axis is l_z = mr⊥²ω k̂; the other part is perpendicular. **For a particle, l and ω need not be parallel.**
  - For a body: L = L_z + L⊥, with L_z = Iω k̂. For bodies **symmetric about the axis**, L⊥ = 0, so L = Iω k̂.
  - dL_z/dt = τ k̂; dL⊥/dt = 0; d(Iω)/dt = τ, so τ = Iα when I is constant.
  - **Conservation:** if τ = 0, Iω is constant.
    - The **swivel chair:** arms out slows, arms in speeds up.
    - **An acrobat and a diver.**
    - **Skaters and classical dancers (Indian or Western) doing a pirouette.**
- **How a golden film shows it:**
  - **The swivel chair with dumbbells (golden, computed):** a person (generic figure) spinning with the arms folded; arms out, I up, ω down; arms in, I down, ω up. An L meter stays flat while the I and ω bars trade, so Iω is constant.
  - **A diver's somersault** (extra, accurate): tucking speeds up the spin, opening up slows it before entry. The I and ω curves are computed for a simple model.
  - **A Kathak dancer's chakkar** (the book's "classical Indian dancers"): spins speed up as the arms come in. A respectful, generic animated dancer, no real person.
  - **L not along ω for an unsymmetric body** (extra, optional): a lopsided dumbbell spinning on a shaft wobbles the bearings (L⊥ rotating). It shows why wheels are balanced (car wheel balancing weights; extra, accurate).
- **Line kinds:**
  - **I and ω trade, L flat** (NEW: conservation shown as a constant bar with two trading bars);
  - **sport and dance examples** (diver, dancer);
  - **balanced against unbalanced rotor**.
- **Vastu-kosh:** swivel chair and person with dumbbells; diver; Kathak dancer (generic animation); acrobat; unbalanced rotor; car wheel with balancing weights.
- **Code computes:** ω₂ = I₁ω₁/I₂; KE changes (Exercise 6.12(b): KE rises by the factor I₁/I₂); diver model curves.
- **Traps:**
  - **Pulling the arms in increases the KE** (Exercise 6.12(b)): the person does work against the "outward pull" (in the rotating frame). L is conserved, KE is not. A classic confusion.
  - **"Pirouette (a spinning about a tip–top)"** is the book's phrasing; a pirouette is a spin on one foot.

### Summary and Points to Ponder
- The summary is consistent with the body. "**intertia**" (typo).
- **Points to Ponder 2 (K = K′ + MV²/2)** relies on the removed rolling section; it is never derived here, so it is a rationalisation leftover.
- Points 4–8 are good "galat dhaarna" lines:
  - internal torques cancel only for central forces;
  - force-free does not mean torque-free;
  - torque is origin-independent if ΣF = 0;
  - CG = CM only in uniform g;
  - L is not always parallel to ω.

### Exercises (recomputed)
- 6.1: CMs at the centres (sphere, cylinder, ring, cube); **the CM need not be inside** (a ring).
- 6.2: HCl: the CM is **1.235 Å from H** (computed: 35.5 × 1.27/36.5).
- 6.3: the trolley and child: the CM speed **stays V** (internal forces).
- 6.4–6.5: the triangle area is ½|a × b|; a·(b × c) is the parallelepiped volume. **Geometry visuals.**
- 6.6: l components (yp_z − zp_y, zp_x − xp_z, xp_y − yp_x); in the x–y plane only l_z.
- 6.7: two antiparallel particles: L is the same about any point (since P_total = 0).
- 6.8: the non-uniform bar with strings at 36.9° and 53.1°: **d ≈ 0.72 m** (computed 0.721).
- 6.9: the car: **each front wheel 3675 N, each back wheel 5145 N** (g = 9.8).
- 6.10: the same torque on a hollow cylinder (MR²) and a solid sphere (2MR²/5): **the sphere gains more ω**.
- 6.11: **KE = 3125 J; L = 62.5 J s**.
- 6.12: **ω = 100 rev/min**; **KE increases by a factor of 2.5** (the child does work).
- 6.13: hollow cylinder: **α = 25 rad/s², a = 10 m/s²**.
- 6.14: **P = 36 kW** (the note on frictional torque is good).
- 6.15: a disc with a hole: the CG at **R/6 from the centre**, on the side away from the hole.
- 6.16: the metre stick: **m = 66 g**.
- 6.17: O₂: **ω ≈ 6.75 × 10¹² rad/s**.
- **Games:**
  - CM-balancing puzzles;
  - right-hand-rule direction quiz (3D);
  - lever designer (find the M.A.);
  - swivel-chair simulator (predict ω).

## Predicted faults and their checks

| Fault | Check |
|---|---|
| Degree signs read as zeros (3600, 1800, sin900) | An angle-range check on read text (angles > 360 next to trig or "angle"); page-image re-read |
| Example vectors or answers missing (Examples 6.4 and 6.5) | The counting rule flags examples whose question lacks data; equation-image reading |
| Wrong cross-product direction (left-hand use, the larger angle) | Directions computed by numpy; the hand model posed from the computed vectors |
| Velocity arrows on a rolling body drawn equal | Computed velocity fields |
| CM shown at the centroid for unequal masses | CM computed |
| "Couple = torque" wording | A term rule |
| The plane-mirror reflection error copied | A fact check; the paragraph flagged |
| The flywheel effect worded loosely | A fact note |
| Exploding-projectile CM continuing after ground contact | A simulation rule: stop the CM parabola claim at the first impact |
| "Arms in, KE conserved" | Computed KE shown alongside L |
| Rolling taught as book content though removed | A coverage note: rolling only as extra picture |

## Tools and BIE status
- **Rigid-body simulation** (CM motion, spinning bodies, tops, gyroscopes, contacts): MISSING. scipy ODE plus a small rigid-body integrator; **pymunk** (MIT) for 2D rigid bodies; for 3D tops and gyroscopes a custom quaternion integrator (simple, testable).
- **3D vector rendering with a right-hand model:** MISSING (three.js, MIT, is already named in CLAUDE.md as allowed; or Blender).
- **Analogy-table block** (paired equations with symbol morphing): MISSING (Remotion component).
- **Equilibrium solver** (linear equations for statics problems): MISSING (numpy; trivial).
- **An angle-reading guard:** MISSING (reading stage).

## New line kinds from this chapter
1. **Velocity field on a body** (translation, rolling, rotation).
2. **Same path, different spin.**
3. **Balance-point slider** (CM).
4. **Symmetry pairs cancel.**
5. **Composite body CM.**
6. **The calm point in a wild motion** (the CM of a spinning wrench).
7. **The CM ignores internal chaos** (exploding projectile).
8. **Frame toggle** (lab ↔ CM: radium decay, binary stars).
9. **3D right-hand rule.**
10. **Cross product as area.**
11. **Determinant recipe.**
12. **One ω, many v.**
13. **Lever-arm construction.**
14. **Equal areas from a straight line** (constant L).
15. **Gyroscope precession** (the bicycle rim).
16. **Force and torque meters** (partial equilibrium).
17. **Balancing slider** (see-saw).
18. **Plumb-line construction.**
19. **Reaction arrows that respond.**
20. **Same torque, different I.**
21. **Equivalent ring** (radius of gyration).
22. **Smoothing by inertia** (flywheel).
23. **Analogy morph / analogy table.**
24. **I and ω trade, L flat.**
25. **Balanced against unbalanced rotor.**

Families:
- 1, 6, 7, 8, 15, 20, 22 and 24 are in **"Asli niyam se chalti cheezein"**. This chapter needs a **rigid-body simulator**, the next level after Physics 5's particle simulator.
- 9–11 and 13–14 are in "Ank aur sateekta" (vector geometry).
- 23 is a new cross-cutting pattern, **"Samaanta" (analogy)**, worth a family of its own: linear ↔ rotational here; later electric ↔ gravitational, mechanical ↔ electrical oscillators.

## Ideas this chapter gave
- **The analogy is the chapter's spine.** A film block that builds two columns in parallel (linear ↔ rotational) can teach half the chapter by reuse. The learner already knows the left column.
- **A rigid-body simulator is the next tool after the particle simulator.** Many golden scenes (the wrench, the top, the bicycle rim, the swivel chair, the flywheel) need only a small, well-tested integrator.
- **Reading errors keep finding new forms:** degree-as-zero here, radicals in Physics 5, Symbol-font Greek in all of Physics. A **number-sanity guard** (impossible angles, wrong dimensions, impossible magnitudes) is the general fix: code that knows physics catches what OCR and text layers miss.
- **Removed sections leave fingerprints** (rolling here; energy forms in Physics 5). An automatic orphan detector (references in figures, summaries and Points to Ponder to removed topics) should run on every chapter.

All numbers above were recomputed in Python from the book's data.
