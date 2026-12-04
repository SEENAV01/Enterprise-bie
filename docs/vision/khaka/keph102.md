# Khaka: Physics 11, Chapter 2, Motion in a Straight Line (keph102)

Read fully on 4 Dec 2026. 14 pages, about 15 figures (mostly graphs: x–t, v–t, a–t), 2 tables (2.1 the limit table, 2.2 Galileo's odd numbers; **both table bodies are missing from the text extraction**), 7 worked examples, 18 exercises (many on reading graphs).

## What kind of chapter this is

**A graph chapter.** Motion is described by three graphs (position, velocity, acceleration against time) and five equations. A golden film shows the object and its graphs **together and in sync**:
- a car or ball moves on a track above;
- below it the x–t, v–t and a–t graphs draw themselves with a cursor at "now".

The two calculus ideas of the chapter are both visual:
- **slope of the tangent = velocity**, as the limit of shrinking secants;
- **area under v–t = displacement.**

Every graph point must come from the motion's own equation (code), never drawn by eye.

**The book has a hole:**
- The contents and the introduction promise "2.5 Relative velocity", but the rationalised edition has removed the section.
- The old sections on position, path length, displacement, and average velocity and speed are also gone, yet 2.2 starts with "the average velocity tells us …".
- Exercises 2.9, 2.10 and 2.14 (police van and bullet) need exactly these.

A golden film (S-11) must bring back displacement and distance, average velocity and speed, and relative velocity in one dimension, all in the NEET and JEE syllabus, or the chapter does not hold together.

## Section by section

### 2.1 Introduction
- **Book content:**
  - Motion is everywhere: breathing, blood, leaves, water at a dam, cars, planes, Earth's rotation and revolution, the Sun in the Milky Way, the galaxy in its local group.
  - Motion = change of position with time.
  - Rectilinear motion; point objects valid when the size is much smaller than the distance moved; kinematics (how, not why).
- **How a golden film shows it:**
  - A zoom-out chain from breath to blood to a leaf to a car to Earth's spin to the Sun's orbit to the galaxy: everything moves, and "at rest" is always relative to something (a seed for relative velocity).
  - Point-object idea: a train seen from a plane is a dot; the same train at the platform is not.
- **Line kinds:** zoom-out chain; **approximation and when it holds** (NEW: "point object" as a modelling choice with its condition).
- **Vastu-kosh:**
  - lungs (simple);
  - blood vessel;
  - falling leaf;
  - dam spillway;
  - car;
  - plane;
  - Earth spinning;
  - solar orbit;
  - Milky Way;
  - train seen from far away and from near.

### (Missing in the book, needed) Position, displacement, distance, average velocity and speed
- **How a golden film shows it:**
  - A number line with an origin; right is +, left is − (the book's summary item 1 assumes this).
  - A walk out and back:
    - the path length is the odometer;
    - the displacement is the arrow from start to end.
  - Average velocity = displacement ÷ time; average speed = path ÷ time.
  - The "tired man" of exercise 2.10, whose average velocity for the round trip is zero: why average speed is defined by path length.
- **Line kinds:** contrast of two quantities (path against displacement); number-line motion.
- **Code computes:** exercise 2.10's numbers for 0–30, 0–50 and 0–40 min:
  - velocity 5, 0, 1.875 km/h;
  - speed 5, 6, 5.625 km/h.

### 2.2 Instantaneous velocity and speed
- **Book content:**
  - v = lim Δx/Δt = dx/dt.
  - Fig 2.1 and Table 2.1: x = 0.08 t³. The secant P₁P₂ over 3–5 s becomes Q₁Q₂ over 3.5–4.5 s, then the tangent at P; Δx/Δt for Δt = 2, 1, 0.5, 0.1, 0.01 s approaches 3.84 m/s.
  - Example 2.1: x = a + bt², with a = 8.5 m and b = 2.5 m s⁻²: v = 5t; v(0) = 0, v(2) = 10 m/s; average 2–4 s = 15 m/s.
  - Speed = |velocity| at an instant (but average speed ≥ |average velocity|).
- **How a golden film shows it:**
  - **The limit, made visible:**
    - on the x–t curve, a secant through two points around t = 4;
    - the points slide inward;
    - the secant turns and becomes the tangent;
    - beside it, Table 2.1 fills row by row (3.92 → 3.86 → 3.845 → … → 3.84), each number computed by code.
  - Speedometer against average: a car's speedometer needle (instantaneous) against total distance ÷ total time.
- **Line kinds:**
  - **limit process** (NEW: secant → tangent with a shrinking table);
  - graph-slope reading;
  - calculation step.
- **Vastu-kosh:**
  - x–t plot with draggable secant and tangent (a manim, d3 or plotly template);
  - speedometer;
  - car on a track synced with its graph.
- **Code computes:**
  - Table 2.1, which the text extraction lost entirely. Rebuilt by code from x = 0.08 t³ and checked against the page image.
  - Derivatives (sympy).
  - Example 2.1.
- **Traps:**
  - Slope at a point means the tangent, not the chord.
  - The instantaneous speed equals |v| always; the average quantities differ.
  - Units on the graph axes decide what a slope means.

### 2.3 Acceleration
- **Book content:**
  - Galileo's question: rate of change of velocity with distance, or with time? Free fall and inclined planes show that it is with time that the rate is constant.
  - Average a = Δv/Δt; instantaneous a = dv/dt (slope of v–t). It can be positive, negative or zero; it can come from a change of speed or of direction.
  - x–t curvature (Fig 2.2): upward for a > 0, downward for a < 0, straight for a = 0.
  - v–t graphs for four cases (Fig 2.3, including a turnaround at t₁).
  - Area under v–t = displacement (Fig 2.4; rectangle u × T). "How can an area be a distance? Think of the axes' dimensions."
  - Kinks are not physical; real graphs are smooth.
- **How a golden film shows it:**
  - **Galileo's inclined plane** (an experiment story): a ball rolls down a groove, bells or marks at equal time intervals, and the spacing grows 1 : 3 : 5 : 7. This links to Example 2.5.
  - Three synced panels for each of Fig 2.3's four cases: the object's motion (with arrows for v and a, colour-coded), its v–t line, and its x–t curve bending to match.
  - **Area accumulates:** the shaded area under v–t grows as the object moves, and a counter shows displacement. The dimension link: (m/s) × s = m (ties to Physics 1).
  - Kinks against smooth curves: a real car's velocity can't jump, so the film's own graphs must be smooth or the film says why.
- **Line kinds:**
  - experiment story (Galileo);
  - **synced motion + graph** (NEW core kind for Physics);
  - **area accumulator** (NEW);
  - curvature reading;
  - case comparison (four v–t cases).
- **Vastu-kosh:**
  - inclined plane with a groove;
  - ball;
  - water clock or bells (Galileo-style; generic);
  - car on a track;
  - v and a arrows (colour standard: v one colour, a another, used across all mechanics chapters);
  - shaded-area graph.
- **Code computes:**
  - the motion functions for each case;
  - the areas (integrals);
  - the slopes.
- **Traps:**
  - **Negative acceleration ≠ slowing down** (Points to ponder 3): a falling ball has negative a (upward axis) and speeds up.
  - Zero velocity ≠ zero acceleration (the top of a throw).
  - The **direction of a** against the direction of v decides speeding up or slowing down, independent of the axis.

### 2.4 Kinematic equations
- **Book content:**
  - v = v₀ + at (2.4).
  - Area of trapezium → x = v₀t + ½at² (2.5).
  - x = (v + v₀)t/2 (2.7, average velocity for constant a only).
  - v² = v₀² + 2ax (2.8).
  - General forms with x₀ (2.9).
  - Example 2.2: the calculus derivation, also v dv = a dx.
  - Example 2.3: a ball up at 20 m/s from 25 m, g = 10. It rises 20 m. Total time 5 s by two methods: split path (2 s + 3 s) or one equation (5t² − 20t − 25 = 0).
  - Example 2.4: free fall; v = −9.8t, y = −4.9t², v² = −19.6y; the a–t, v–t and y–t graphs (Fig 2.7).
  - Example 2.5: Galileo's odd-number law (Table 2.2).
  - Example 2.6: stopping distance d = −v₀²/2a, ∝ v₀². A car's braking data: 10, 20, 34, 50 m at 11, 15, 20, 25 m/s; school zones.
  - Example 2.7: reaction time by a falling ruler; d = 21.0 cm gives t ≈ 0.21 s (the answer is lost in the text extraction).
  - Points to ponder 1–6: sign choices, algebraic quantities, constant-a only.
- **How a golden film shows it:**
  - **The trapezium becomes the equation:** the v–t area splits into a rectangle (v₀t) plus a triangle (½·at·t), so x = v₀t + ½at². Each piece lights up as its term is said.
  - **The ball from the building**, true to scale:
    - the building is 25 m;
    - the ball rises 20 m to 45 m above ground;
    - the clock shows 2 s at the top and 5 s at the ground;
    - the y–t parabola draws beside it.
    - The **two methods** are shown as two paths to the same 5 s, and why the one-equation method is better (no need to split the path).
  - **Strobe picture of free fall** (Galileo's law): flashes at equal τ, gaps 1 : 3 : 5 : 7 : 9 measured on screen by code.
  - **Stopping distance:**
    - two cars brake from 36 and 72 km/h and the second needs 4× the road;
    - the book's data points plotted against the v² curve ("nearly consistent");
    - Navin-style real-life link: why school-zone speed limits are low.
  - **Reaction time:**
    - the ruler drop shown;
    - the learner invited to try it with a friend (activity);
    - the answer computed;
    - total stopping = reaction distance + braking distance (extra knowledge, road safety).
  - Sign conventions as a **switchable axis**: flip "up = +" to "down = +" and every sign flips while the motion is the same (Points to ponder 1, 3; exercise 2.6c).
- **Line kinds:**
  - **picture becomes equation** (NEW: geometric pieces → algebraic terms);
  - derivation steps (calculus);
  - **two methods compared**;
  - **strobe picture** (NEW);
  - data against law (NEW: measured points against a theoretical curve);
  - **do-it-yourself activity** (NEW: the learner does a real experiment; also a game);
  - **frame or sign choice** (NEW: switching the axis changes the signs, not the physics);
  - real-life safety link.
- **Vastu-kosh:**
  - multistorey building (25 m scale);
  - ball;
  - stopwatch;
  - strobe frames;
  - cars with brake lights;
  - a school-zone sign (generic);
  - road with distance markers;
  - ruler held between finger and thumb;
  - a hand;
  - axis toggle.
- **Code computes:**
  - every trajectory with a physics engine or analytic formulas (g = 10 or 9.8 *as the problem states*);
  - roots of quadratics;
  - the odd-number table;
  - the stopping-distance fit;
  - the reaction time t = √(2d/g) = 0.207 s;
  - the exercises.
- **Traps:**
  - Using g = 9.8 when the problem says 10, or the reverse.
  - Taking the time of flight as twice the rise time when the launch and landing heights differ (Example 2.3).
  - "Distance" in Example 2.4 means displacement magnitude.
  - The kinematic equations need constant acceleration (Points to ponder 6).

### (Missing in the book, needed) 2.5 Relative velocity
- **How a golden film shows it:**
  - Two trains on parallel tracks.
  - The camera rides on one: the other seems slow (same direction, v_B − v_A) or fast (opposite).
  - The x–t graphs of both, and the gap between the lines as the relative position.
  - Exercise 2.14: the police van at 30 km/h fires at a thief's car at 192 km/h, muzzle speed 150 m/s. The bullet hits at 150 − (53.33 − 8.33) = 105 m/s relative to the car.
- **Line kinds:** viewpoint motion (from Physics 1, the train window); relative x–t gap.
- **Code computes:** relative velocities; exercise 2.14 = 105 m/s.

### Exercises (18)
- Point-object judgement (a) to (d).
- **Graph-reading puzzles:**
  - Fig 2.9: children A and B going home;
  - Fig 2.10: which graphs are impossible (time going back, two positions at once, negative speed, path length decreasing);
  - Fig 2.11: x–t is not the path;
  - Fig 2.12: a situation for each graph;
  - Fig 2.13: SHM signs;
  - Fig 2.14: average speed per interval;
  - Fig 2.15: speed–time intervals.
- Plots to draw:
  - the woman's day (walk at 5 km/h, office, auto at 25 km/h);
  - the drunkard (5 forward, 3 back; falls in the 13 m pit at 37 s);
  - the bouncing ball losing 1/10 of its speed each bounce (90 m drop, speed–time 0–12 s).
- Calculations:
  - car 126 km/h stopping in 200 m: a = −3.06 m/s², t = 11.4 s;
  - ball at 29.4 m/s: up 44.1 m, back in 6 s;
  - true/false on speed, velocity and acceleration;
  - man to market;
  - instantaneous speed = |v|.

These graph puzzles are **game material**: drag the cursor, find where A overtakes B, spot the impossible graph.

## Predicted faults and their checks

| Fault | Check |
|---|---|
| Graph drawn by hand that does not match the motion (curve bending the wrong way, slope wrong) | Every graph sampled from the same function that drives the object; a sync check of object position against graph value per frame |
| Object motion not physical (a thrown ball rising at constant speed, or falling with the wrong g) | The physics sim or analytic trajectory is the only source of motion; a law check of a = constant within tolerance |
| Kinks or jumps in v without reason | Smoothness check on generated v(t) unless the script says "idealised" |
| Sign errors in narration ("acceleration negative so slowing down") | Misconception list per chapter (Points to ponder 1–6) given to the writer; checker flags "negative acceleration → slowing" patterns |
| The book's missing tables (2.1, 2.2) left blank, or invented numbers | Tables rebuilt by code from their formulas; page-image check |
| Figure-number mismatches in the book (the text says Fig 2.4(a)–(c) for the curvature graphs captioned Fig 2.2; "velocity-time graph as shown in Fig 2.4") followed blindly | The film never cites figure numbers (S-10); the reading stage logs the book's cross-reference errors |
| Missing prerequisite (relative velocity, displacement) never taught, yet exercises need it | Syllabus-gap list per chapter (from Physics 1) plus "exercise needs X, the body never teaches X" (the writer rule already exists for Biology) |
| Scale lies (a 25 m building drawn like 5 m beside a 20 m rise) | Scene scale from the problem's numbers; the vastu-kosh object's real height is checked |
| Voice says "x equals v-not t plus half a t squared" badly | Formula-to-Hinglish speech (from Physics 1) |

## Tools and BIE status
- **Synced motion + graph engine:** not built. Pieces exist: plotly, d3, manim and matter-js are demo_proven; remotion-three for scenes. Needed: one BIE block that takes a motion function and renders the object track plus x–t, v–t and a–t panels with a shared cursor and a shaded area.
- **Calculus** (derivatives, integrals, limit tables): sympy, demo_proven; math_intelligence derivation code is IMPLEMENTED (not joined).
- **Physics sim with law check:** matter-js and cannon-es are demo_proven; the law-check harness is missing.
- **Strobe renderer:** simple; not built.
- **Formula speech in Hinglish:** missing (Physics 1).
- **Graph-puzzle games:** studio_game exists (IMPLEMENTED); graph mechanics (drag a cursor on a plot, find an intersection) are not built.

## New line kinds from this chapter
1. **Approximation and its condition** (the point object).
2. **Limit process:** secant → tangent with a shrinking table.
3. **Synced motion + graph:** the core physics kind.
4. **Area accumulator:** displacement grows as shaded area.
5. **Picture becomes equation:** geometric parts → algebraic terms.
6. **Two methods compared:** the same answer by two routes.
7. **Strobe picture:** equal time flashes showing the motion's pattern.
8. **Data against law:** measured points against the theoretical curve.
9. **Do-it-yourself activity:** a real experiment the learner can do (and a game).
10. **Frame or sign choice:** switching the axis flips signs, not physics.
11. **Graph-reading puzzle:** read a graph to answer a question (game-ready).
12. **Impossible-graph spotting:** what cannot be real and why.
13. **Contrast of two quantities:** path against displacement, speed against velocity.

Families:
- 3, 4, 2, 11 and 12 strengthen **"Graph jo khud bane"**, which should be renamed "Graph aur gati" (graph and motion together).
- 5 and 6 go into "Ganit aur hisaab".
- 7 and 8 go into "Prayog aur upkaran".
- 9 is new: **"Khud karke dekho"** (activities), shared with games.
- 10 goes into "Tark aur seema" (from Physics 1).

## Ideas this chapter gave
- **One function, many views:** the object, its three graphs, the table and the narration's numbers all come from one motion function. This one idea removes a whole class of errors.
- **Rationalisation holes are systematic:** NCERT removed sections in 2023 but left their references and exercises. BIE's reading stage should detect "contents lists a section the body lacks" and "exercise uses a term the body never defines", and send both to the syllabus-gap list.
- **Physics exercises are already games:** graph puzzles, the reaction-time ruler, find-the-overtake. The game stage can take them almost directly.
