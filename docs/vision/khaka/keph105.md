# Khaka: Physics 11, Chapter 5, Work, Energy and Power (keph105)

Read fully on 4 Dec 2026.
- 21 pages; 15 figures:
  - 5.1 dot product projections;
  - 5.3 rectangles under F(x);
  - 5.4 the trunk-pushing plot;
  - 5.5 the cliff drop;
  - 5.6 the vertical circle;
  - 5.7 spring force cases with the F–x triangle;
  - 5.8 V and K parabolas;
  - 5.9 forces on the car;
  - 5.10 two-body collision;
  - 5.11–5.15 exercise figures.
- 2 tables: 5.1 alternative energy units; 5.2 typical kinetic energies.
- 12 worked examples; 23 exercises; a summary; 9 "points to ponder".

## Reading findings (serious; they change physics)
- **Square-root signs are lost:**
  - "its speed at the bottom is **2gh**";
  - "**vf = 2gH**";
  - "**v0 = 5 gL**";
  - "**vB = 3gL**";
  - "vC = gL".
  - A script copying this text would teach **v = 2gh**, a wrong formula.
  - **Code can catch it:** a **dimensional check on every formula read**. v = 2gH has dimensions L²T⁻², not LT⁻¹, so the line fails and the reader must re-read the equation from the page image. Units are already in BIE's math stage; this turns them into a reading guard.
- **Fractions are lost:** "K  m v.v  mv 2" for K = ½ m v·v = ½ mv².
- **Symbol-font Greek is lost again:** "q = p/2" for θ = π/2; "cos q"; "´" for ×; "¹" for ≠ ("W12 + W21 ¹ 0"). The same as Physics 1–4.
- **Unit-vector hats are broken:** "ɵi, ɵj, kɵ".
- **Nuclide notation is split:** "isotope U … 235 92" for ²³⁵₉₂U (as in Chemistry 2).
- **Tables 5.1 and 5.2 are missing** from the text layer (images).
- **Two-column scramble:** worked examples interleave with the theory text (Example 5.2's answer sits inside §5.2; Example 5.4's answer inside §5.5; Example 5.11 inside §5.11.3). The reading order needs layout-aware block grouping (the 2b reading stage).

## What kind of chapter this is
**One idea seen four ways.** Force × displacement (work) changes motion energy (KE): the work-energy theorem. Some forces store that work (PE), so their total is conserved. The rate is power. Collisions test the conservation laws.

The chapter is **mathematical**:
- dot product;
- integral as area;
- derivative F = −dV/dx;
- quadratic equations;
- vector momentum in 2D.

So the films must show the maths as geometry and **simulations where the numbers come from running physics**: energy bars changing live, graphs drawn by the motion.

## Section by section

### 5.1 Introduction; the scalar product
- **Book content:**
  - Everyday "work, energy, power" against the physics meanings (a karate punch "powerful", close to the physics meaning).
  - **A·B = AB cos θ**, a scalar. B cos θ is the projection of B on A. Commutative and distributive.
  - **A·B = AxBx + AyBy + AzBz.** A·A = A². A·B = 0 if perpendicular.
  - Unit vectors: î·î = 1, î·ĵ = 0.
  - **Example 5.1:** F = 3î + 4ĵ − 5k̂, d = 5î + 4ĵ + 3k̂; F·d = 16; |F|² = |d|² = 50; cos θ = 0.32; θ = cos⁻¹ 0.32. "Also find the projection of F on d."
- **How a golden film shows it:**
  - **The projection as a shadow:** vector A lies on the floor; vector B stands at an angle; a light directly above casts B's shadow onto A's line. The shadow's length is B cos θ. A·B = (A's length) × (shadow length). Rotating B makes the shadow shrink to zero at 90° and go negative (behind) past 90°. All computed live.
  - **The component form:** a 3D grid where F and d are drawn from their components; the products 15, 16 and −15 appear on each axis and add to 16.
  - θ = cos⁻¹ 0.32 = **71.3°** (computed; the book leaves it as cos⁻¹ 0.32).
- **Line kinds:**
  - **projection shadow** (NEW: dot product as a shadow on a line);
  - component sum on 3D axes (the vector kit from Physics 3).
- **Vastu-kosh:** 3D axes; vector arrows; a light source and shadow; a cos θ meter.
- **Code computes:** dot products, angles and projections (numpy); the vector drawings from the numbers.
- **Book omission:** **Example 5.1 asks for "the projection of F on d" but never gives it.** It is F·d/|d| = 16/√50 = **2.26 units** (computed). The student layer would mark this "incomplete". The film supplies it.
- **Trap:** the dot product of two vectors is not a vector, and it can be negative.

### 5.2 Work and kinetic energy: the work-energy theorem
- **Book content:**
  - From v² − u² = 2as, multiplying by m/2: ½mv² − ½mu² = mas = Fs. In 3D, v² − u² = 2a·d gives ½mv² − ½mu² = F·d.
  - So K = ½mv² and W = F·d, and **K_f − K_i = W** (the WE theorem: the change in KE equals the work by the net force).
  - **Example 5.2:**
    - a 1.00 g raindrop falls 1.00 km and hits the ground at 50.0 m/s;
    - ΔK = 1.25 J; W_g = mgh = 10.0 J (g = 10);
    - so the resistive force did W_r = −8.75 J, found without knowing the force.
- **How a golden film shows it:**
  - **The theorem as a ledger:** a block pushed along; a "work bank" meter fills with F·d and the KE meter rises by exactly the same amount, step by step (simulation output).
  - **The raindrop's account book:** gravity deposits +10 J, air resistance withdraws −8.75 J, the drop keeps 1.25 J as KE. Three bars that must add up. Code checks the sum.
- **Line kinds:**
  - **energy ledger** (NEW: work bars deposited and withdrawn, KE as the balance);
  - **unknown found by accounting** (NEW: the work of a force we don't know, from the balance).
- **Code computes:** the ledger sums (1.25 = 10 − 8.75).
- **Book realism note:** a **1 g raindrop has a radius of about 6.2 mm** (computed), larger than real raindrops (big drops break up). The book's 50 m/s impact is also far above real raindrop speeds; exercise 5.13 uses 10 m/s, which is realistic. The film says "abhyaas ke liye sankhyaayein"; the review page notes it. **No caution line on screen** (D1-06).
- **Trap:** the WE theorem uses the **net** force's work, not any single force's.

### 5.3 Work
- **Book content:**
  - **W = (F cos θ) d = F·d.**
  - No work if the displacement is zero (pushing a wall, though muscles tire; a weightlifter holding 150 kg for 30 s); if the force is zero (a block gliding on a smooth table); or if they are perpendicular (gravity on that block; Earth's gravity on the Moon in a circular orbit).
  - Positive for 0–90°, negative for 90–180°; friction often at 180° does negative work.
  - Dimensions [ML²T⁻²]; the joule, named after **James Prescott Joule (1811–1869)**. Table 5.1 lists other units.
  - **Example 5.3:** a cyclist skids to a stop in 10 m with a 200 N road force. Work by the road on the cycle is −2000 J; **work by the cycle on the road is 0** (the road doesn't move).
  - **Lesson:** third-law forces are equal and opposite, but their works need not be.
- **How a golden film shows it:**
  - **The component that counts:** a force arrow at angle θ to the path splits into an along-path part (lit, "yahi kaam karta hai") and a sideways part (greyed). Work = the lit part × distance. Turning θ shows the sign flip.
  - **Three zero-work scenes:**
    - pushing a wall (the wall doesn't budge, a sweat drop, the muscle fibres twitching inside, "thakaan hai par kaam zero");
    - a puck gliding on ice (no horizontal force);
    - **the Moon's orbit** (the force arrow always points to Earth, the velocity always along the circle, perpendicular at every instant, so its speed never changes).
  - **The cyclist and the road:** the same 200 N on each (third law), but the cycle moves 10 m while the road moves 0. Work −2000 J against 0 J. A two-panel freeze: "force barabar, kaam alag".
- **Line kinds:**
  - **component that counts** (NEW: work as only the along-path component);
  - **zero-work gallery** (three reasons, one scene each);
  - **same force, different work** (NEW: a third-law pair with unequal displacements).
- **Vastu-kosh:** a block with force arrows; a wall and a person; an ice puck; the Earth–Moon orbit; a cyclist skidding; a road.
- **Code computes:** W = F d cos θ; the Moon's force and velocity angle (always 90° in a circular orbit).
- **Book errors:**
  - **"James Prescott Joule (1811–1869)" is wrong.** Joule lived **1818–1889** (Britannica). The film says the right dates or no dates; the review page lists the book's.
  - "muscles are **alternatively** contracting and relaxing" for "alternately".
- **Traps:**
  - **No work on the load ≠ no energy used by the body.** Muscles use chemical energy internally (the book says so).
  - "**Work done by friction is negative**" (Points to ponder 2) is true for kinetic friction on a sliding body against a fixed surface, but **static friction can do positive work on a body** (a box on an accelerating truck bed is pushed forward by friction; extra knowledge). The film says "zyadatar"; a qualifier check (as in Biology 4).

### 5.4 Kinetic energy
- **Book content:**
  - K = ½ m v·v = ½mv², a scalar; the work an object can do by its motion (water mills, sails). Table 5.2 gives typical KEs (missing from the text).
  - **Example 5.4:**
    - a 50.0 g bullet at 200 m/s goes through 2.00 cm of plywood and keeps 10% of its KE;
    - K: 1000 J → 100 J; v_f = **63.2 m/s**;
    - "the speed is reduced by approximately 68% (not 90%)".
- **How a golden film shows it:**
  - **KE ∝ v², as a slider:** double the speed and the KE bar quadruples. The bullet's energy bar drops to 10% while its speed bar drops only to 31.6% (√0.1). Both computed.
  - A watermill turning (the stream's KE doing work), as the book's example.
- **Line kind:** **scaling slider** (NEW: change one quantity, watch the dependent one scale by its law).
- **Code computes:** 63.2 m/s; 68.4% (computed; the book says "approximately 68%").
- **Book realism note:** a **50 g bullet is very heavy** for a police pistol (typical bullets are about 8–15 g; extra knowledge). The numbers are for practice. Ballistics is sensitive content: a neutral, no-violence framing ("goli lakdi ke takhte se guzarti hai", no shooting at people).
- **Trap:** "10% of energy left" is not "10% of speed left".

### 5.5 Work by a variable force; 5.6 the WE theorem for a variable force
- **Book content:**
  - ΔW = F(x)Δx; sum the rectangles; as Δx → 0 the sum becomes **W = ∫F(x)dx, the area under the F–x curve** (Fig 5.3).
  - **Example 5.5:**
    - a woman pushes a trunk with 100 N for 10 m, then her force falls linearly to 50 N over the next 10 m; friction is 50 N;
    - W_F = 1000 + ½(100 + 50)(10) = **1750 J**; W_f = −50 × 20 = **−1000 J**;
    - area below the axis is negative.
  - **§5.6 proof:** dK/dt = mv dv/dt = Fv = F dx/dt, so dK = F dx; integrating gives K_f − K_i = ∫F dx = W.
  - The WE theorem is the integral (scalar) form of the second law: it loses the time and direction information.
  - **Example 5.6:**
    - a 1 kg block at 2 m/s crosses a rough patch from x = 0.10 to 2.01 m with F_r = −k/x (k = 0.5 J);
    - K_f = 2 − 0.5 ln(20.1) = **0.5 J**; v_f = **1 m/s**.
- **How a golden film shows it:**
  - **Rectangles to area, live:**
    - the F(x) curve with 5 rectangles, then 10, 50, 500;
    - the summed area converges on the true integral, with the number ticking down to its limit;
    - "∫ ka matlab: patli patli pattiyon ka jod".
    - Computed (Riemann sums against the exact integral). This links to the Maths chapters (integration).
  - **The trunk example as a graph built by the walk:** as the woman walks, the force graph draws itself; the area under it fills green (her work, 1750 J) and the friction area fills red below the axis (−1000 J). Then the WE theorem: the net 750 J is the trunk's KE gain if it started at rest (extra, computed: v = √(2·750/m) once m is known; **the book gives no mass**, so the film doesn't invent one).
  - **Example 5.6:** the −k/x force curve; its area from 0.1 to 2.01 equals 0.5 ln 20.1 ≈ 1.5 J. The ln(20.1) ≈ 3.00 is shown as a calculator step (2.303 log₁₀ 20.1).
  - **Second law against the WE theorem:** a split screen. On the left, a motion-in-time simulation (F → a at each instant, the trajectory with time stamps). On the right, the energy accounting (no clock, no direction). "Energy se 'kitna' milta hai, 'kab' aur 'kis taraf' nahi."
- **Line kinds:**
  - **Riemann sum to area** (NEW, maths in physics; computed);
  - **graph drawn by the motion** (from Physics 3–4);
  - **signed area colouring** (positive green, negative red);
  - **what a theorem keeps and loses** (NEW: two descriptions side by side, showing what information each carries).
- **Vastu-kosh:** F–x graphs; rectangles; a trunk, a woman and a platform; a rough patch; a calculator panel; a split-screen time and energy view.
- **Code computes:**
  - Riemann sums and exact integrals (numpy and sympy);
  - 1750, −1000;
  - K_f = 0.4996 ≈ 0.5 J (computed);
  - v_f = 1.00 m/s.
- **Traps:**
  - Area below the x-axis is negative work.
  - ln is not log₁₀ (the book's own note).

### 5.7 Potential energy
- **Book content:**
  - "Stored" energy: a stretched bow; **fault lines in the crust are like compressed springs, so earthquakes**.
  - Gravitational PE V(h) = mgh (h ≪ R_E; upward positive). F = −dV/dh = −mg. ½mv² = mgh on reaching the ground.
  - PE applies only to forces whose work gets stored. **F(x) = −dV/dx.** ∫F dx = V_i − V_f.
  - The work of a conservative force depends only on the end points. On a smooth incline the speed at the bottom is **√(2gh) whatever the angle** (the √ is lost in the text).
  - Non-conservative forces depend on the path or velocity. ΔV = −FΔx.
- **How a golden film shows it:**
  - **The bow:** drawing the string stores energy (a PE bar filling); releasing turns it into the arrow's KE. The bar empties as the KE bar fills (simulation).
  - **Fault lines** (extra, careful): rock bending slowly like a spring, then snapping back: elastic rebound. A neutral, non-frightening animation; the sensitive-content rule for disasters.
  - **Three inclines of the same height and different angles:** three balls race down frictionless slopes; all arrive with the same speed √(2gh), the steep one sooner. Simulation output, with speed numbers on screen. "Rasta alag, raftaar wahi": path independence seen.
  - **F = −dV/dx as slope:** a V(x) curve with a ball rolling on it like a hill. The force arrow always points downhill, its length the steepness. Computed derivative.
- **Line kinds:**
  - **storage and release bars**;
  - **path-independence race** (NEW: different paths, the same end energy, from simulation);
  - **force as the downhill slope** (NEW: F = −dV/dx shown as a ball on the PE landscape).
- **Vastu-kosh:** bow and arrow; fault-line rock layers; three inclines; PE landscape curves; a ball.
- **Code computes:** incline races (ODE); slopes of V(x) (sympy diff); the speeds.
- **Trap:** PE belongs to the **system** (ball and Earth) and only to conservative forces. The book's phrase "potential energy of the object" is the usual shorthand; say it once.

### 5.8 Conservation of mechanical energy
- **Book content:**
  - ΔK = FΔx and −ΔV = FΔx give **Δ(K + V) = 0**.
  - Three definitions of a conservative force: derivable from V; end-point dependent; zero work around a closed path.
  - **Fig 5.5:** a ball dropped from height H: E_H = mgH = E_h = E_0, so v_f = √(2gH) and v_h² = 2g(H − h).
  - **Example 5.7:**
    - a bob on a string of length L is given v₀ at the bottom A so that it just completes a semicircle, the string going slack only at the top C;
    - at C, T = 0 and mg = mv_C²/L, so **v_C = √(gL)**; E = 5mgL/2, so **v₀ = √(5gL)**; at B (the side), **v_B = √(3gL)**;
    - **K_B/K_C = 3**;
    - at C the velocity is horizontal; if the string is cut, projectile motion; otherwise the circle continues.
- **How a golden film shows it:**
  - **The cliff drop with live energy bars (golden):** a ball falls; beside it, the PE bar shrinks, the KE bar grows and **the total bar never moves**. The numbers update every frame from the simulation, so code checks that the total stays constant.
  - **The vertical circle with tension (golden):**
    - the bob swings round the circle;
    - the string's tension arrow is computed at each angle from T = mv²/L + mg cos(angle) (with the right sign convention), shrinking to zero exactly at the top;
    - the speed readout shows √(5gL), √(3gL), √(gL) as numbers for a chosen L;
    - **then three runs:** v₀ a little less (the string goes slack before the top and the bob falls inside the circle, a projectile path computed), exactly √(5gL) (just makes it) and more (taut all round).
  - **"Cut the string at C":** the bob flies off horizontally in a parabola, linking to the projectile chapter (Physics 3).
- **Line kinds:**
  - **live energy bars** (NEW: PE, KE and total from a running simulation, total constant);
  - **critical-condition sweep** (NEW: run below, at and above the critical value and show the three outcomes);
  - **force arrow tracked through motion** (tension against angle).
- **Vastu-kosh:** a cliff and ball; energy bars; a pendulum bob, string and circle; a tension arrow; projectile paths.
- **Code computes:**
  - ODE simulations (scipy) of the drop and the vertical circle;
  - tension along the path;
  - the slack point for v₀ < √(5gL) (where T = 0);
  - the projectile path after slack.
- **Traps:**
  - At the top, tension can be zero but **speed is not zero** (√(gL)). The commonest slip is "speed zero at the top".
  - The answers carry square roots (the reading stage loses them; see above).
  - The book's "semi-circular trajectory" means it completes the upper half to the top; say "upar tak".

### 5.9 Potential energy of a spring
- **Book content:**
  - Hooke's law F_s = −kx (k in N/m; stiff or soft).
  - Work by the spring for an extension x_m: W_s = −kx_m²/2 (the triangle area, Fig 5.7d); the pulling force does +kx_m²/2.
  - Work depends only on end points; zero around a cycle, so conservative. **V(x) = kx²/2** (zero at equilibrium).
  - ½kx_m² = ½kx² + ½mv²; maximum speed at x = 0: v_m = √(k/m) x_m (Fig 5.8, the parabolas).
  - **Example 5.8:**
    - a 1000 kg car at 18.0 km/h (5 m/s) hits a spring of **k = 5.25 × 10³ N/m**;
    - K = 1.25 × 10⁴ J; **x_m = 2.00 m**;
    - idealised (massless spring, no friction).
  - **Remarks:** no time information; friction is non-conservative; the zero of PE is arbitrary but must stay fixed ("you cannot change horses in midstream!").
  - **Example 5.9:**
    - the same with µ = 0.5;
    - ½mv² = ½kx_m² + µmg x_m; µmg = 5 × 10³ N;
    - kx_m² + 2µmg x_m − mv² = 0; **x_m = 1.35 m**.
  - **E_f − E_i = W_nc**, which depends on the path.
- **How a golden film shows it:**
  - **The spring and its parabolas (golden, Fig 5.8 alive):**
    - a block oscillates on a smooth surface;
    - beneath it, V(x) (a parabola) and K(x) (an inverted parabola) are drawn as the block moves;
    - a dot tracks the current x on each;
    - the sum line stays flat.
    - With friction switched on, the oscillation decays and the total line steps down, each loss coloured as heat.
  - **The crash-test spring:** the car hits the spring; a compression ruler. Without friction the car stops at the computed x_m; with friction, earlier. The **quadratic solved on screen** (the formula with numbers, computed).
  - **"Zero of PE is your choice":** the same ball, the ground chosen as zero, then the table top as zero. The PE values change; the **differences** (and the motion) stay the same.
- **Line kinds:**
  - **energy parabola pair** (from a running simulation);
  - **with and without friction** (comparison runs);
  - **quadratic on screen** (worked solution with the numbers);
  - **reference choice** (NEW: changing the zero changes the numbers, not the physics).
- **Vastu-kosh:** block, spring and wall; V/K parabolas; a car and a crash spring; a compression ruler; a ball and table with two zero lines.
- **Code computes:** spring ODE with and without friction; the energies; quadratic roots; x_m.
- **Book error (number), verified:**
  - **With k = 5.25 × 10³ N/m as printed, Example 5.8 gives x_m = 2.18 m, not 2.00 m, and Example 5.9 gives 1.43 m, not 1.35 m.**
  - **Both printed answers match k = 6.25 × 10³ N/m** (2.00 m and 1.354 m, computed).
  - So the printed **k is a misprint**.
  - The film uses the printed data and the correct results computed from them, or corrects k and says so on the review page. **Never copy both the printed k and the printed answers.** This is exactly what the code layer (S-12) is for: recompute every worked example.
- **Traps:**
  - The spring force is −kx; the external force is +kx.
  - The quadratic has two roots; take the positive one (the book says so).
  - 36 km/h = 10 m/s (the book's handy rule).

### 5.10 Power
- **Book content:**
  - P_av = W/t; P = dW/dt = **F·v**. Scalar; [ML²T⁻³]; the watt (James Watt). **1 hp = 746 W.**
  - **kWh is energy:** 100 W for 10 h = 1 kWh = 3.6 × 10⁶ J.
  - **Example 5.10:** an elevator of 1800 kg at a constant 2 m/s with 4000 N friction: F = 22000 N; P = 44000 W = **59 hp**.
- **How a golden film shows it:**
  - **The same staircase, two climbers:** the same work (mgh), one in 20 s and one in 60 s. A power meter shows three times the reading for the fast one.
  - **The electricity bill decoded:** a 100 W bulb running for 10 h; a kWh meter ticking to 1 unit = 3.6 million joules. A familiar Indian context ("bijli ka 1 unit").
  - **The elevator:** force arrows (weight 18000 N plus friction 4000 N), a constant speed of 2 m/s, so P = F·v; a watt-to-hp converter.
- **Line kinds:** **same work, different time** (NEW); **unit decoder** (kWh ↔ J, hp ↔ W; the unit kit from Physics 1).
- **Vastu-kosh:** two climbers on stairs; a power meter; a bulb; an electricity meter and bill; an elevator with forces.
- **Code computes:** 44000 W; 58.98 ≈ 59 hp (computed); 3.6 × 10⁶ J.
- **Traps:**
  - **kWh is not a unit of power** (the book says so).
  - "Unit" on the Indian bill = kWh.
  - "hp" here is 746 W (mechanical hp is about 745.7 W; extra).

### 5.11 Collisions
- **Book content:**
  - Momentum is always conserved: Δp₁ = F₁₂Δt, Δp₂ = F₂₁Δt and F₁₂ = −F₂₁, so Δp₁ + Δp₂ = 0 even when the forces vary.
  - KE is not necessarily conserved (heat, sound).
  - The "compressed spring" picture: **elastic** (KE returns, though **not constant during contact**); **completely inelastic** (move together); **inelastic** (partly).
  - **1D, completely inelastic:** v_f = m₁v₁ᵢ/(m₁ + m₂); ΔK = ½ m₁m₂/(m₁ + m₂) v₁ᵢ² > 0.
  - **1D, elastic:** v₁f = (m₁ − m₂)v₁ᵢ/(m₁ + m₂); v₂f = 2m₁v₁ᵢ/(m₁ + m₂).
    - Case I (equal masses): they exchange velocities.
    - Case II (m₂ ≫ m₁): the light one bounces back.
  - **Example 5.11, moderators:**
    - a neutron at about 10⁷ m/s must slow to about 10³ m/s for U-235 fission;
    - deuterium (m₂ = 2m₁): f₁ = 1/9 kept, f₂ = 8/9 transferred;
    - carbon: f₁ = 71.6%, f₂ = 28.4%;
    - head-on collisions are rare in practice.
  - **2D:** momentum in x and y (5.28, 5.29); four unknowns, two equations, plus KE if elastic; one more (θ₁) must be measured.
  - **Example 5.12, billiards:** equal masses, elastic, θ₂ = 37° gives θ₁ = 53°; **equal masses in a glancing elastic collision move at right angles**.
  - **Scattering:** comets and alpha particles, action at a distance.
- **How a golden film shows it:**
  - **Momentum bars during contact (golden):**
    - two carts collide through a spring bumper;
    - during contact the KE bar dips (energy stored in the spring) and recovers after (elastic), while **the total momentum bar never moves, at every instant**;
    - in the inelastic version the KE never fully returns (heat and sound shown as escaping energy).
    - Computed with a spring-contact simulation.
    - This is the book's own subtle point ("KE not constant during the collision") made visible.
  - **Equal masses swap:** a carrom striker hitting an identical coin head-on stops dead while the coin moves off. Then **Newton's cradle** (exercise 5.16): the ball bearings pass the motion along and only the last one moves.
  - **Ball on a wall** (m₂ ≫ m₁): the ball bounces back with the same speed and the wall doesn't move.
  - **Moderator curve (golden):**
    - the fraction of energy transferred, f₂ = 4m₁m₂/(m₁ + m₂)², plotted against the mass ratio;
    - it peaks at 1 when the masses are equal (hydrogen);
    - deuterium at 0.889; carbon at 0.284; lead at only 0.019 (computed).
    - "Isliye reactor mein bhari cheez se neutron dheema nahi hota."
    - Then the neutron's energy dropping collision by collision (extra, computed for head-on cases), with the book's caveat that real collisions are not head-on.
  - **The billiards right angle:**
    - the momentum vectors form a triangle (v₁ᵢ = v₁f + v₂f);
    - elastic means v₁ᵢ² = v₁f² + v₂f², which is Pythagoras, so the angle between the final velocities is 90°;
    - the triangle snaps into a right angle on screen;
    - then a carrom or billiards shot showing it.
  - **Scattering:** a comet's path bending round the Sun (hyperbola) and an alpha particle swinging past a nucleus. Computed trajectories with an inverse-square force (links to gravitation and later to atoms; Chemistry 2's Rutherford).
- **Line kinds:**
  - **conserved bar during an event** (NEW: momentum flat, KE dipping);
  - **special-case gallery** (equal masses, heavy target, sticking);
  - **transfer-fraction curve** (NEW: a formula plotted to explain a real engineering choice);
  - **vector triangle proof** (NEW: a geometric proof drawn from conservation laws);
  - **scattering trajectories** (action at a distance).
- **Vastu-kosh:**
  - carts with spring bumpers; momentum and KE bars;
  - carrom striker and coins; Newton's cradle; ball and wall;
  - a neutron and nuclei (H, D, C, Pb); a reactor-core schematic (generic, non-sensitive);
  - billiard table; vector triangle;
  - Sun and comet; alpha particle and nucleus.
- **Code computes:**
  - 1D formulas;
  - contact simulations (a spring model);
  - f₁ and f₂ for any mass ratio (1/9, 8/9, 0.716, 0.284 confirmed);
  - 2D solutions given θ₁;
  - θ₁ = 53°;
  - scattering orbits.
- **Traps:**
  - **"Momentum and energy of each body are conserved in an elastic collision" is false** (exercise 5.7a). Only the **totals** are.
  - KE is conserved only **after** an elastic collision, not during it (Points to ponder 9).
  - "Momentum is always conserved" means the **system's** momentum when there is no external impulse (exercise 5.14: a molecule hitting a wall; its own momentum changes).
  - Uranium notation: ²³⁵₉₂U (the reading stage loses it).
  - Nuclear reactors are sensitive content: a neutral, physics-only framing.

### Summary, points to ponder, exercises
- **Summary slips:**
  - item 2's end points "{xᵢ, xⱼ}" should be {xᵢ, x_f};
  - item 5's "height x **about** the earth's surface" should be "above".
- **Points to ponder:** good misconception list (the work of third-law pairs; the WE theorem in non-inertial frames with pseudoforces; the arbitrary zero of PE; no PE for friction; KE not conserved during a collision). Each is a natural **"galat dhaarna"** line.
- **Exercises:** the code layer recomputed them all (S-12 style):
  - 5.2: μ = 0.1, F = 7 N, 2 kg, 10 s: W_applied = **882 J**, W_f = **−247 J**, W_net = **635 J** = ΔK = **635 J** (g = 9.8). "Interpret": the WE theorem checks out.
  - 5.4: ½(0.5)x² = 1 gives **x = ±2 m**.
  - 5.12: v_e = **5.93 × 10⁷ m/s**, v_p = **4.38 × 10⁶ m/s**, ratio **13.5**. The electron is at about 0.2c, so a relativistic correction of about 2% is ignored (extra note).
  - 5.13: drop mass 3.35 × 10⁻⁵ kg; W_g = **0.082 J** in each half; W_r = **−0.1625 J** in total.
  - 5.15: **43.6 kW**.
  - 5.17: bob A stops (equal masses), so it rises **0**.
  - 5.18: **5.28 m/s**.
  - 5.19: the speed **stays 27 km/h** (sand leaves with the trolley's own velocity).
  - 5.20: **50 J**.
  - 5.21: **4.5 kW** (A = 30 m², v = 10 m/s).
  - 5.22: **49 kJ**; fat **6.45 g**.
  - 5.23: **200 m²**.
- **Rationalisation holes (exercises needing content no longer in the chapter):** the general **law of conservation of energy and the forms of energy** (heat, chemical, nuclear: the old "various forms of energy" section) are gone, yet:
  - 5.5(a) (rocket casing heat);
  - 5.6(d) ("total energy" in an inelastic collision);
  - **5.7(b)** ("total energy always conserved?");
  - 5.22 (fat energy, efficiency);
  - 5.23 (solar energy, efficiency).
  - All need them. The film must supply a short "energy ke roop" bridge as extra knowledge, or the student layer will mark these not_taught.
- **Forward references:**
  - 5.5(b)–(c) (comet orbits; the satellite speeding up as it loses energy) need the Gravitation chapter;
  - 5.6(c) (many-particle momentum) needs the System of Particles chapter;
  - 5.4 (SHM) needs the Oscillations chapter.
  - The script should say "aage padhenge" or teach the minimum.
- **Sensitive content:** exercise **5.22 frames lifting weights as "trying to lose weight" with fat burned.** Body-weight framing is sensitive for some learners (the wellbeing rule). Keep the physics (work against gravity, efficiency) and present it as "vyayam mein kitni urja lagti hai", not as a diet target. This is a quality call for Navin; flag it on the review page.
- **Games:** sign-of-work cards (5.1); "where can't the particle be?" on PE graphs (5.3: turning points from E = V); a collision lab with sliders for masses and elasticity; a power calculator with the household bill.

## Predicted faults and their checks

| Fault | Check |
|---|---|
| Formulas with lost √ or ½ copied (v = 2gh) | A **dimensional check** on every formula read and every formula in the script; a mismatch forces a page-image re-read |
| Worked-example answers copied from a misprinted problem (Examples 5.8 and 5.9) | **Recompute every worked example** from its stated data (S-12); a mismatch is flagged and the correct value used, noted on the review page |
| Energy bars that don't add up, or a total that drifts | Bars driven by the simulation; code asserts K + V = const (within tolerance) for conservative runs |
| "Speed zero at the top of the circle" | A simulation-driven speed readout; a term rule |
| KE shown constant during an elastic collision | A contact simulation drives the bars |
| "Each body's momentum conserved" | A wording rule: "kul momentum" |
| Friction always negative work | A qualifier check against known counter-cases |
| Joule's dates or other biographical facts copied wrong | Outside-fact check (sourced) |
| Exercises needing removed content | A teaching-coverage check flags them; a bridge line is added as extra |
| Weight-loss framing on screen | The sensitive-content rule: neutral framing |

## Tools and BIE status
- **Physics simulation** (scipy ODE; pymunk (MIT) for 2D contact and collisions): MISSING as a BIE block. It is the same need as Physics 3–4 ("motion plus graphs"). This chapter adds **energy-bar overlays** and **contact models**.
- **sympy (BSD)** for symbolic steps (derivatives, integrals, solving the elastic-collision algebra 5.23–5.27): MISSING as a **derivation checker**. Each algebra step in a script can be verified by sympy before it goes on screen.
- **Dimensional checker:** partly exists (BIE's math stage has units); MISSING as a reading guard.
- **Graph-drawn-by-motion, Riemann-sum and energy-bar blocks:** MISSING (Remotion components fed by simulation data).

## New line kinds from this chapter
1. **Projection shadow** (dot product).
2. **Energy ledger** (work deposits and withdrawals, KE balance).
3. **Unknown found by accounting.**
4. **Component that counts** (work).
5. **Zero-work gallery.**
6. **Same force, different work** (third-law pair).
7. **Scaling slider** (KE ∝ v²).
8. **Riemann sum to area.**
9. **Signed area colouring.**
10. **What a theorem keeps and loses.**
11. **Path-independence race.**
12. **Force as the downhill slope** (F = −dV/dx).
13. **Live energy bars** (from simulation).
14. **Critical-condition sweep** (below, at, above √(5gL)).
15. **Energy parabola pair** (spring).
16. **Reference choice** (the zero of PE).
17. **Quadratic on screen.**
18. **Same work, different time** (power).
19. **Unit decoder** (kWh, hp).
20. **Conserved bar during an event** (momentum flat, KE dips).
21. **Transfer-fraction curve** (moderators).
22. **Vector triangle proof** (billiards 90°).
23. **Scattering trajectories.**

Families:
- 1, 8, 9, 12, 17 and 22 deepen **"Ank aur sateekta"** and maths-as-geometry (they serve the Maths books later).
- 2, 3, 13, 15, 20 and 21 belong to **"Asli niyam se chalti cheezein"**. This chapter is the strongest case yet for a **simulation-first film stage**: every number on screen is an output of running physics.
- 5, 6, 10 and 16 join "Tark aur seema".

## Ideas this chapter gave
- **The dimensional check guards reading, not just maths.** Lost radicals and fractions are invisible in text but obvious to a units check. A cheap, general code check that converts a silent reading error into a visible fault.
- **Recompute every worked example from its data.** Examples 5.8 and 5.9 are consistent with each other but not with their printed k. Only recomputation finds this. BIE already planned it (S-12); this chapter proves its value with a real case.
- **Simulation-first films.** Energy bars, tension arrows, momentum during contact and the critical sweep are all outputs of a small simulation. One simulation block plus overlay components covers most of mechanics (Physics 3–7).
- **Rationalisation holes are a pattern** (Chemistry 1, Physics 2, now here). BIE needs an automatic **"exercise needs a removed section"** detector: exercise keywords against the chapter's taught items, with the old syllabus as a hint list.

Sources: James Prescott Joule's dates (1818–1889), Britannica: https://www.britannica.com/biography/James-Prescott-Joule. All other numbers recomputed in Python from the book's data.
