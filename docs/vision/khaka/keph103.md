# Khaka: Physics 11, Chapter 3, Motion in a Plane (keph103)

Read fully on 4 Dec 2026. 22 pages, 20 figures (vectors, addition, resolution, unit vectors, velocity and acceleration limits, projectile, circular motion), 9 worked examples, 22 exercises.

## What kind of chapter this is

**The arrow chapter.** Vectors are the language, and a golden film must draw arrows that are always true:
- the right length to scale;
- the right angle;
- head-to-tail joins exact;
- components exactly perpendicular;
- velocity always tangent to the path;
- acceleration pointing where the physics says (straight down for a projectile, to the centre in uniform circular motion).

The two motions (projectile, circle) are among the most-asked exam topics and the most visual. The golden moments:
- the **two-ball demo**: a dropped ball and a ball thrown sideways land together;
- the **range slider**: 45° gives the maximum, and complementary angles land at the same spot;
- the **string let go**: the stone flies off along the tangent.

These moments are true only if the motion is computed.

## Section by section

### 3.1–3.2 Scalars and vectors; position and displacement; equality
- **Book content:**
  - Scalars: magnitude only, ordinary algebra (rectangle perimeter, temperature difference 35.6 − 24.2 = 11.4 °C, an aluminium cube of 10 cm with 2.7 kg, so density 2.7 × 10³ kg m⁻³).
  - Vectors: magnitude, direction, and the triangle or parallelogram law. Bold or arrow notation.
  - The position vector r = OP. Displacement PP′ is independent of the path (Fig 3.1b: paths PABCQ, PDQ and PBEFQ all have the same PQ).
  - Equal vectors: same magnitude and direction (shift parallel to compare). Free against localised vectors (footnote).
- **How a golden film shows it:**
  - A scalar is just a number on a card; a vector is a number with an arrow. Test: "5 km" tells you nothing about where you are; "5 km towards Delhi" does (Navin-style).
  - Three different paths from P to Q (a winding lane, a straight road, a detour), all with one displacement arrow. The odometers differ.
  - Equality test: slide one arrow parallel onto the other; tips meet (equal) or don't (same length, different direction: not equal).
- **Line kinds:** contrast (scalar against vector); path-independence demo; **parallel-shift test** (NEW).
- **Vastu-kosh:** number card; arrow (a standard style for all physics vectors); map with three paths; odometers.
- **Code computes:** displacement against path lengths; arrow geometry.
- **Traps:**
  - Displacement magnitude ≤ path length (Points to ponder 1).
  - "As mentioned in section 4.2" in 3.4 is a cross-reference left over from the old chapter numbering (should be 3.2). The film never cites sections.

### 3.3 Multiplying a vector by a number
- **Book content:** λA has the same direction for λ > 0 and the opposite for λ < 0, with |λ| times the length (2A, −A, −1.5A). λ may carry its own dimension (velocity × time = displacement).
- **How a golden film shows it:** one arrow stretched to 2A, flipped to −A, flipped and stretched to −1.5A. Velocity × time becomes a displacement arrow, and the units change on the label.
- **Line kind:** scaling animation.
- **Code computes:** arrow lengths to scale.

### 3.4 Addition and subtraction: graphical
- **Book content:**
  - Head-to-tail (triangle) method; commutative (A + B = B + A); associative (Fig 3.4d).
  - Null vector (go to P′ and back gives zero displacement); A − A = 0, with no direction; A + 0 = A.
  - Subtraction: A − B = A + (−B) (Fig 3.5).
  - Parallelogram method is equivalent to the triangle method (Fig 3.6).
  - **Example 3.1:** rain at 35 m/s falls vertically; wind at 12 m/s blows from east to west; R = 37 m/s at 19° from the vertical. Tilt the umbrella towards the east.
- **How a golden film shows it:**
  - **Head-to-tail as walking:** walk A, then walk B, and the shortcut from start to end is R. Then B first, then A, and you reach the same point (commutative), shown as two routes around a parallelogram.
  - **Parallelogram:** both arrows from one point, the parallelogram completing itself, the diagonal lighting up. It is the same R as the triangle, shown by overlaying them.
  - **Subtraction:** flip B and add.
  - **The monsoon bus stop (Example 3.1):**
    - an Indian bus stop, rain falling straight down, a boy with an umbrella held straight;
    - wind starts from the east and the rain slants;
    - the boy gets wet, then tilts the umbrella 19° towards the east;
    - the vector triangle (35 down, 12 west, 37 slanting) overlays the scene;
    - the angle is computed, not guessed.
- **Line kinds:**
  - **vector construction** (head-to-tail or parallelogram; "Teer aur bal");
  - walking analogy;
  - **real-life vector scene** (NEW: a daily scene with its vector triangle overlaid).
- **Vastu-kosh:**
  - arrows with tails and heads;
  - parallelogram construction lines;
  - bus stop;
  - rain streaks (true slant);
  - a boy with an umbrella;
  - a wind indicator;
  - a compass rose.
- **Code computes:** resultants (magnitude and angle); the rain-streak slant equals the computed angle; the umbrella tilt.
- **Traps:**
  - "Towards the east" is right: the umbrella faces into the incoming rain. Films often tilt it the wrong way. Check the umbrella direction against the relative-velocity direction.
  - **A null vector has no direction,** not "zero direction".

### 3.5 Resolution of vectors
- **Book content:**
  - Any A = λa + μb along two non-collinear vectors (Fig 3.8).
  - Unit vectors î, ĵ, k̂ (dimensionless). A = |A| n̂.
  - Components: Aₓ = A cos θ, A_y = A sin θ (each can be positive, negative or zero). A = √(Aₓ² + A_y²), θ = tan⁻¹(A_y/Aₓ).
  - In 3D: direction cosines (α, β, γ); A = √(Aₓ² + A_y² + A_z²); r = xî + yĵ + zk̂.
- **How a golden film shows it:**
  - **Shadows:**
    - a vector arrow standing at an angle;
    - a light from straight above throws its shadow on the x-axis (Aₓ);
    - a light from the side throws its shadow on the y-axis (A_y).
    - As the angle turns, the shadows grow and shrink like cos and sin. A classic, clear analogy (extra knowledge).
  - Unit vectors as three tiny arrows of length 1 on the 3D axes; any vector built as "so many steps of î plus so many of ĵ".
  - Signs of components in each quadrant (an arrow rotating; Aₓ and A_y change sign).
- **Line kinds:**
  - **component shadows** (NEW analogy);
  - 3D axes;
  - quadrant signs.
- **Vastu-kosh:**
  - 2D and 3D axes;
  - unit vectors;
  - vector with dashed projections;
  - lamp lights making shadows.
- **Code computes:** components, magnitudes, angles; direction cosines.
- **Traps:**
  - A component is a scalar (with a sign); Aₓî is a vector (Summary 10).
  - tan⁻¹ needs the quadrant (atan2, extra care in code).
  - Direction cosines are angles in space (footnote).

### 3.6 Analytical addition; laws of cosines and sines
- **Book content:**
  - Rₓ = Aₓ + Bₓ, R_y = A_y + B_y (and z); any number of vectors (T = a + b − c).
  - **Example 3.2:** R = √(A² + B² + 2AB cos θ); tan α = B sin θ/(A + B cos θ); the law of sines (Fig 3.10).
  - **Example 3.3:** a boat going north at 25 km/h in a current of 10 km/h at 60° east of south gives R ≈ 22 km/h (21.8) at φ = 23.4° (east of north).
- **How a golden film shows it:**
  - Components marching: Aₓ and Bₓ line up on the x-axis and add, the y components on the y-axis, then R rebuilt from its new components.
  - The geometric proof of the law of cosines: drop the perpendicular SN; ON = A + B cos θ, SN = B sin θ; Pythagoras gives R². Each segment lights up as its term is said.
  - **A boat on a river** (a Ganga ghat scene, generic boats): the boat points north, the current pushes it, and the actual path slants. The vector parallelogram overlays the water; the boat's track follows the computed resultant.
- **Line kinds:** component addition; **picture becomes equation** (from Physics 2); real-life vector scene.
- **Vastu-kosh:** river with flow lines; motorboat; ghat; compass.
- **Code computes:** all resultants; Example 3.3's angle.
- **Traps:**
  - **Book misprint in Example 3.3:** it writes R = √(v_b² + v_b² + 2v_b v_c cos 120°), with v_b² twice; it should be v_b² + v_c². The result (about 22 km/h) is right. The film shows the right formula; the review page notes it.
  - The angle between the two vectors in Example 3.3 is 120°, not 60°.

### 3.7 Motion in a plane: position, velocity, acceleration
- **Book content:**
  - r = xî + yĵ; Δr = r′ − r.
  - Average velocity is along Δr; instantaneous velocity dr/dt is **tangent to the path** (Fig 3.13, secants shrinking); vₓ = dx/dt, v_y = dy/dt.
  - Average acceleration is along Δv (triangle law); instantaneous dv/dt (Fig 3.15, its direction changing as Δt shrinks).
  - In 2D the velocity and acceleration can have any angle (0–180°).
  - **Example 3.4:** r = 3.0t î + 2.0t² ĵ + 5.0 k̂ gives v = 3.0 î + 4.0t ĵ and a = 4.0 ĵ; at 1 s, v = 5.0 m/s at 53°.
- **How a golden film shows it:**
  - A car on a curving road (top view): secant arrows shrink into the tangent; the velocity arrow rides along tangent to the curve all the way.
  - Δv found by putting v and v′ tail to tail (the triangle law); as Δt shrinks, Δv points into the curve. The acceleration arrow is not along the velocity.
  - Example 3.4 as a particle tracing a parabola in x–y with its v arrow (computed) and a constant a arrow pointing up y.
- **Line kinds:** limit process (from Physics 2, now in 2D); tangent-riding arrow; tail-to-tail difference.
- **Code computes:** derivatives (sympy); arrows from the motion function.
- **Traps:**
  - Velocity is always tangent; acceleration generally is not.
  - Points to ponder 3: the vector equations need no axes.

### 3.8 Constant acceleration in a plane
- **Book content:**
  - v = v₀ + at; r = r₀ + v₀t + ½at².
  - **The x and y motions are independent** (two 1D motions at once).
  - **Example 3.5:** v₀ = 5.0 î, a = 3.0 î + 2.0 ĵ; x = 84 m at t = 6 s, y = 36 m, speed 26 m/s.
- **How a golden film shows it:**
  - Split screen: the 2D path, with its shadow on the x-axis moving as one 1D motion and on the y-axis as another. Both clocks share one time.
  - Example 3.5 with x and y counters.
- **Line kind:** **independence of components** (NEW key physics kind).
- **Code computes:** trajectories; Example 3.5.

### 3.9 Projectile motion
- **Book content:**
  - Galileo (Dialogue, 1632): the horizontal and vertical motions are independent. Air resistance neglected.
  - aₓ = 0, a_y = −g; v₀ₓ = v₀ cos θ₀, v₀_y = v₀ sin θ₀.
  - x = (v₀ cos θ₀)t; y = (v₀ sin θ₀)t − ½gt²; vₓ constant, v_y = v₀ sin θ₀ − gt.
  - Path y = (tan θ₀)x − gx²/(2(v₀ cos θ₀)²), a parabola.
  - tₘ = v₀ sin θ₀/g; T_f = 2tₘ; hₘ = (v₀ sin θ₀)²/2g; R = v₀² sin 2θ₀/g, maximum at 45° (Rₘ = v₀²/g).
  - **Example 3.6:** Galileo, angles 45° ± α give equal ranges.
  - **Example 3.7:** a stone thrown horizontally at 15 m/s from a 490 m cliff lands at t = 10 s with speed 99 m/s.
  - **Example 3.8:** a cricket ball at 28 m/s and 30°: hₘ = 10.0 m, T_f = 2.9 s, R = 69 m.
- **How a golden film shows it:**
  - **The two-ball demo** (a golden moment; extra knowledge, the classic Galileo experiment):
    - from a table edge, one ball is dropped and one is flicked sideways at the same instant;
    - a strobe shows them at equal times;
    - **their heights match at every flash and they land together.**
    - Horizontal speed doesn't change falling.
  - **The cricket throw (Example 3.8):**
    - a fielder throws at 28 m/s, 30°;
    - the ball's trail is a parabola (computed);
    - at chosen instants, two component arrows ride on the ball: vₓ the same length every time, v_y shrinking to zero at the top and then growing downward;
    - the resultant v arrow stays tangent to the trail;
    - an acceleration arrow g points straight down the whole time;
    - labels appear as the ball reaches them: hₘ = 10 m, T_f = 2.9 s, R = 69 m.
  - **The angle slider:**
    - the launch angle sweeps 15° → 75°;
    - ghost trajectories stay on screen;
    - 45° goes furthest;
    - **30° and 60° land on the same spot** (Galileo's statement), the two parabolas highlighted, one high and one flat.
  - **The cliff:** a hiker on a 490 m cliff throws a stone horizontally; a 10 s clock; the impact speed 99 m/s with its components 15 and 98.
  - Air resistance as extra knowledge: a real ball falls short of the ideal parabola. Shown once, labelled, so the learner knows the model's limit (approximation and its condition).
- **Line kinds:**
  - **independence demo** (two balls; NEW golden kind);
  - **trajectory with live component arrows** (NEW);
  - **parameter slider with invariants** (NEW: what stays equal, where the maximum is);
  - strobe picture (from Physics 2);
  - approximation and its condition.
- **Vastu-kosh:**
  - table edge and two balls;
  - strobe;
  - a cricket ground (generic; no team logos) with a fielder and ball;
  - a cliff with a hiker;
  - angle protractor;
  - ghost trails.
- **Code computes:**
  - trajectories (analytic);
  - tₘ, T_f, hₘ, R;
  - the slider family;
  - the impact speed;
  - exercise answers: ceiling 25 m with v = 40 gives a maximum range of 150.5 m at 33.6°; a cricketer with a maximum range of 100 m gives a maximum height of 50 m (straight up).
- **Traps:**
  - **At the top, v_y = 0 but v = vₓ ≠ 0, and a = g ≠ 0.** The most-asked misconception.
  - Equal ranges for complementary angles hold only for launch and landing at the same level.
  - T_f = 2tₘ holds only for the same level (contrast Example 3.7's cliff).
  - Using sin θ where cos θ belongs (the components swapped).
  - Points to ponder 7: the same g gives a straight line or a parabola depending on the initial velocity.

### 3.10 Uniform circular motion
- **Book content:**
  - Constant speed, changing direction, so acceleration.
  - Δv found by the triangle law points to the centre as Δt → 0 (Fig 3.18).
  - Similar triangles (CPP′ against the velocity triangle) give |Δv|/v = |Δr|/R, so a_c = v²/R toward the centre ("centripetal", Newton's word; Huygens 1673).
  - The direction keeps changing, so it is not a constant vector.
  - Angular speed ω = Δθ/Δt; v = Rω; a_c = ω²R; T, ν; v = 2πRν; a_c = 4π²ν²R.
  - **Example 3.9:** an insect in a 12 cm groove, 7 revolutions in 100 s: ω = 0.44 rad/s, v = 5.3 cm/s, a = 2.3 cm/s².
- **How a golden film shows it:**
  - **A stone on a string** whirled in a horizontal circle: the velocity arrow tangent, the acceleration arrow to the centre, the same length all round but turning.
  - **The derivation as a picture:**
    - two positions P and P′, their r arrows, and their v arrows moved tail to tail beside;
    - the two triangles shown similar (same angle Δθ, highlighted in matching colours);
    - the ratio written;
    - Δt shrinks and a_c = v²/R appears.
  - **Let go of the string:** the stone flies off along the tangent, not outward. This kills the "centrifugal" misconception and sets up Newton's first law (Chapter 4).
  - ω, v and R together: a merry-go-round (a fair ride, an Indian mela): everyone has the same ω, and the outer riders go faster (v = Rω).
  - Example 3.9's insect in a groove with counters.
  - Points to ponder 6: if the speed changes, the acceleration has a tangential part too (a quick arrow split, extra knowledge).
- **Line kinds:**
  - **geometric derivation by similar triangles** (NEW: proof as a picture);
  - **"let go" demo** (NEW: a revealing moment that removes a force);
  - same-ω analogy (merry-go-round);
  - arrows riding a circle.
- **Vastu-kosh:**
  - stone on a string with a hand;
  - circle with radius arrows;
  - similar-triangle diagram;
  - merry-go-round (mela);
  - insect in a circular groove;
  - aircraft in a horizontal loop (exercise 3.15).
- **Code computes:**
  - ω, v, a_c, T, ν;
  - the tangential fly-off path;
  - exercise answers: a stone on 80 cm, 14 rev in 25 s gives 9.9 m/s²; an aircraft at 900 km/h in a 1 km loop gives 62.5 m/s² = 6.4 g.
- **Traps:**
  - **"Centrifugal force pushes it out":** no; in the ground frame there is only the inward pull. When released, the stone goes tangent.
  - Uniform circular motion has acceleration even at constant speed.
  - The kinematic equations don't apply (Points to ponder 4).
  - a_c is constant in magnitude, not as a vector.

### Points to ponder and exercises
- Points to ponder 1–7 go into the misconception list (path against displacement; average speed against velocity; no axes needed; kinematic equations not for uniform circular motion; resultant against relative velocity; centripetal only at constant speed; the trajectory depends on initial conditions).
- Exercises:
  - classify scalars and vectors;
  - meaningful operations;
  - vector inequalities (triangle inequality, geometric);
  - a + b + c + d = 0 statements;
  - three skaters on a 200 m radius ground (displacement 400 m for all);
  - the cyclist in a 1 km park (displacement 0, average speed 21.4 km/h);
  - **the motorist turning 60° every 500 m** traces a hexagon. Displacement at the 3rd, 6th and 8th turns: 1000 m, 0, 866 m against path 1500, 3000, 4000 m. A lovely geometric visual.
  - the dishonest cabman (23 km path against 10 km displacement in 28 min);
  - ceiling 25 m;
  - maximum height from a 100 m range;
  - stone on a string;
  - aircraft loop;
  - true/false on circular motion;
  - position-vector calculus;
  - unit vectors î ± ĵ;
  - which relations hold for arbitrary motion;
  - what scalars are;
  - **the aircraft at 3400 m subtending 30° in 10 s: 182 m/s.**

The cabman, hexagon, skaters and cyclist exercises are **game and visual material**: draw the path, compare the odometer with the displacement arrow.

## Predicted faults and their checks

| Fault | Check |
|---|---|
| Arrow length or angle not to scale; head-to-tail joins off; resultant from the wrong point | Vector block draws from computed vectors only; a geometric check that tail(B) = head(A) and R = A + B within tolerance |
| Components not perpendicular or with wrong signs | Components from the vector; axis-aligned by construction |
| Projectile path not a parabola, asymmetric, or v arrow not tangent | Trajectory sampled from the equations; tangent check (the v direction equals the path derivative) |
| Acceleration arrow shown along velocity for a projectile, or outward in a circle | Physics rules in the vector kit (projectile a = −g ĵ; uniform circular motion a toward the centre) |
| Umbrella tilted the wrong way | Relative-velocity direction check against the umbrella axis |
| Saying "velocity zero at the top" or "centrifugal force" | Misconception list (Points to ponder plus the classic ones) given to the writer and the checker |
| Book misprints copied (the Example 3.3 formula, "section 4.2") | Recompute; the film never cites sections; misprint log |
| The two balls not landing together (an animation shortcut) | Both driven by the same physics; the landing times equal by check |

## Tools and BIE status
- **Vector arrow block** (2D and 3D, construction lines, components, labels): the toolbox has a vector_field demo; not a BIE film block. Needed for all of mechanics and electromagnetism.
- **Physics trajectories:** analytic formulas suffice here (numpy); matter-js and cannon-es (demo_proven) for richer scenes.
- **Strobe and ghost-trail renderer:** not built (shared with Physics 2).
- **Parameter slider in films:** films can animate a parameter sweep; games can make it interactive (studio_game).
- **sympy** for derivatives (demo_proven).

## New line kinds from this chapter
1. **Parallel-shift test** (equality of vectors).
2. **Vector construction** (head-to-tail, parallelogram).
3. **Real-life vector scene** (umbrella in rain, boat in current).
4. **Component shadows** (resolution as shadows from two lights).
5. **Independence of components** (2D as two 1D motions).
6. **Independence demo** (the two balls land together).
7. **Trajectory with live component arrows.**
8. **Parameter slider with invariants** (45° maximum, complementary angles).
9. **Geometric derivation by similar triangles.**
10. **"Let go" demo** (removing a force reveals the motion).
11. **Same-ω analogy** (merry-go-round).
12. **Tail-to-tail difference** (Δv by the triangle law).

Families:
- 1, 2, 3, 4 and 12 are in **"Teer aur bal"**, which now clearly needs a full vector kit.
- 5, 6, 7 and 10 are in "Asli niyam se chalti cheezein".
- 8 is in "Graph aur gati" and games.
- 9 is in "Ganit aur hisaab" (proof as picture).
- 11 is an analogy.

## Ideas this chapter gave
- **A vector kit is to physics what the counting rule is to chemistry:** arrows drawn only from computed vectors, with geometric checks. It catches almost every vector picture error automatically.
- **"Let go" and "drop together" moments** are the most powerful teaching shots in mechanics. They are true only when computed, and they kill the two biggest misconceptions (centrifugal force, heavier or faster falls differently).
- **Indian daily scenes make vectors real:** a monsoon umbrella, a ghat boat, a cricket throw, a mela ride. Navin's style of teaching through familiar life fits physics perfectly.
