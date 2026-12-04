# Khaka: Physics 11, Chapter 13, Oscillations (keph206)

Read fully on 5 December 2026; the answer key (keph2an) checked against recomputation. Three pages were looked at as
images (Example 13.2; Example 13.4 with the radian footnote; the exercise figure).
- 19 pages; 21 figures:
  - periodic motions (13.1);
  - a block on a spring and a pendulum (13.2);
  - a particle between ±A and its positions at T/4 steps (13.3–13.4);
  - x against t and the meaning of the symbols (13.5–13.6);
  - different amplitudes, phases and periods (13.7–13.8);
  - circular motion seen edge-on and the reference circle (13.9–13.12);
  - x, v, a against t (13.13);
  - two springs (13.14–13.15);
  - energies against t and x (13.16);
  - the pendulum's forces (13.17);
  - exercise figures (13.18–13.21).
- 1 table (13.1, sin θ against θ; an image).
- 8 examples; 9 Summary points; 9 Points to Ponder; 18 exercises.

## Reading findings
- **Symbols lost in the text layer** (checked on the page images):
  - "√2 sin(ωt + π/4)" in Example 13.2 reads "2 sin(ωt + π/4)" (the root sign is lost);
  - the footnote's "sin(15°) means sine of 15 degree" reads "**sin(150)** means sine of 15 degree" (the degree sign
    becomes a zero and changes the number);
  - "for small θ" reads "for small **q**" (the Symbol-font θ);
  - "ρl" reads "ρ1" in Exercise 13.17.
- **A wrong figure number printed on the page:** the exercise figure for 13.3 is labelled "**Fig. 18.18**"; it is Fig.
  13.18.
- **Example boxes interleave with the text** (Examples 13.3–13.5 and 13.7 are cut by figure captions and section
  text); the layout text is needed.
- Typos: "amplitutde", "plase", "tangental", "is, therefore, calling a linear harmonic oscillator", "the undermined
  constant" (undetermined), "periodlic", "reequired", "sin θ as ma function".

## What kind of chapter this is
**Motion that repeats, and the simplest kind of it.** Periodic and oscillatory motion; period, frequency,
displacement and phase; simple harmonic motion and its link to uniform circular motion; velocity, acceleration and
force; energy; the spring and the simple pendulum.

A golden film must:
- **simulate the oscillators** (a mass on a spring, a pendulum with the full sin θ, a ball in a bowl) and draw x(t),
  v(t), a(t) from the simulation, not from a pre-drawn sine;
- show the **reference circle and the shadow together**, in sync, so SHM is seen to be a projection;
- show **where the small-angle approximation fails** (the real pendulum period grows with amplitude), since the chapter
  states the formula only for small angles.

## Section by section

### 13.1–13.2 Introduction; periodic and oscillatory motion; period, frequency, displacement
- **Book content:** cradles, swings, clocks, boats, pistons; strings, drums, speakers; atoms in solids; AC voltage;
  periodic motions (insect, child on a step, bouncing ball; Fig. 13.1); equilibrium and restoring force; oscillation
  and vibration; SHM as the simplest; damping and driving "later in the chapter"; waves next chapter; period and
  frequency (quartz in µs; Mercury 88 days; Halley's comet 76 years); hertz (Hertz 1857–1894); Example 13.1 (heart:
  **1.25 Hz, 0.8 s** ✓); displacement as any changing quantity; Fourier's theorem (1768–1830); Example 13.2.
- **Stale promise (rationalisation):** "We discuss the phenomena of **damped and forced oscillations later in the
  chapter**." Those sections were removed; the chapter ends at the simple pendulum. Yet Point to Ponder 9 uses "the
  damping constant b" ("approximately so only for time intervals much less than 2m/b"), which is never defined. The
  script must drop the promise and either teach damping briefly (S-11) or drop the point.
- **Stale cross-reference:** the bouncing ball's parabola is "given by the Newton's equation of motion (**see section
  2.6**)"; the kinematic equations are in Section 2.4 of the current book.
- **Qualifier:** "Every oscillatory motion is periodic". A damped oscillation is oscillatory but not strictly periodic
  (Point to Ponder 9 itself says damped SHM is not strictly SHM). The script should say "ideal oscillations".
- **Name:** "Heinrich Rudolph Hertz" is usually spelled Heinrich Rudolf Hertz (name register).
- **Golden film:**
  - **What repeats and what swings:** a planet (periodic, not oscillatory) beside a pendulum (both), with their x–t
    graphs drawn live.
  - **Many sines make any shape:** a square wave built up from sines (Fourier), the partial sums drawn by code.

### 13.3 Simple harmonic motion
- **Book content:** x(t) = A cos(ωt + φ); amplitude, phase, phase constant, angular frequency (Fig. 13.6); different
  A, φ and ω (Figs. 13.7–13.8); ω = 2π/T; Example 13.3 (sin ωt − cos ωt = √2 sin(ωt − π/4) ✓; sin²ωt =
  ½ − ½ cos 2ωt, period π/ω ✓).
- **Cross-reference error:** Fig. 13.7(a)'s caption says "as obtained from **Eq. (14.4)**"; it is Eq. (13.4) (a leftover
  from the old Chapter 14).
- **Ambiguous example:** Example 13.3 asks which functions are "(a) simple harmonic motion and (b) periodic but not
  simple harmonic", then says sin²ωt "also represents a harmonic motion with the point of equilibrium occurring at ½".
  So sin²ωt is answered as SHM (about a shifted centre), not as (b). The script should say clearly: "yeh SHM hi hai,
  bas beech ka bindu ½ par hai aur ω do guna hai".
- **Golden film:**
  - **Three dials:** amplitude, ω and φ as sliders; the x–t curve redraws live; Fig. 13.7–13.8 reproduced by moving
    one dial at a time.

### 13.4 SHM and uniform circular motion
- **Book content:** the ball on a string seen edge-on (Fig. 13.9); the reference circle and its projection
  x = A cos(ωt + φ) (Fig. 13.10); the y-projection differs by π/2; the forces differ from the centripetal force;
  Example 13.4 (x = A cos(2πt/4 + π/4); x = B sin(πt/15) with initial phase −π/2 ✓); the radian footnote.
- **Golden film:**
  - **The shadow on the wall:** a ball circling with its shadow on a screen, side by side with x(t) being drawn; the
    phase φ set by where the ball starts.

### 13.5 Velocity and acceleration in SHM
- **Book content:** v = −ωA sin(ωt + φ) and a = −ω²x by projection and by differentiation (Figs. 13.11–13.12); the
  phase differences (π/2 and π) (Fig. 13.13); Example 13.5 (x = 5 cos(2πt + π/4) at 1.5 s: **−3.54 m, 22 m/s,
  140 m s⁻²** ✓, recomputed −3.536 m, 22.2 m/s, 139.6 m s⁻²).
- **Cross-reference slip:** Example 13.5(c) says "Using **Eq.(13.10)**, the acceleration …"; the acceleration is Eq.
  (13.11).
- **Golden film:**
  - **Three curves, one motion:** x, v and a drawn from a simulated spring, with their peaks shifting by a quarter
    and a half period; a moving dot on each curve in step with the block.

### 13.6 Force law for SHM
- **Book content:** F = −mω²x = −kx; ω = √(k/m); the restoring force; two equivalent definitions; linear and
  non-linear oscillators; Example 13.6 (two springs: F = −2kx, T = 2π√(m/2k) ✓).
- **Golden film:**
  - **Push back in proportion:** a force arrow on the block growing with displacement, always pointing to the
    centre; then a "non-linear" spring (with an x³ term) whose period changes with amplitude, computed.

### 13.7 Energy in SHM
- **Book content:** K = ½kA² sin²(ωt + φ), U = ½kx² = ½kA² cos²(ωt + φ), E = ½kA² (Fig. 13.16); both peak twice per
  period; Example 13.7 (k = 50 N/m, m = 1 kg, A = 10 cm, at 5 cm: ω = 7.07 rad/s, v = **0.61 m/s**, K = **0.19 J**,
  U = **0.0625 J**, E = **0.25 J** ✓).
- **Stale cross-reference:** "In **Chapter 6**, we have seen that the concept of potential energy is possible only for
  conservative forces." Work, Energy and Power is Chapter 5 in this edition.
- **Golden film:**
  - **Energy pouring back and forth:** two bars (K and U) exchanging height as the block moves, their sum a fixed line;
    the bars plotted against x as well as t (Fig. 13.16 from the simulation).

### 13.8 The simple pendulum
- **Book content:** Galileo's chandelier ("It is said") ✓; a home-made pendulum (about 100 cm, period about 2 s);
  forces and torque (Fig. 13.17); τ = Iα; sin θ series; Table 13.1; small-angle SHM; T = 2π√(I/mgL) = 2π√(L/g);
  Example 13.8 (the seconds pendulum: **0.993 ≈ 1 m** ✓).
- **Qualifier with numbers:** "for θ as large as 20 degrees, sin θ is nearly the same as θ expressed in radians". At
  20° they differ by 2 % (0.349 against 0.342), and the true period is **0.77 %** longer than 2π√(L/g) (0.19 % at 10°,
  4 % at 45°, 18 % at 90°; computed with the exact elliptic-integral period). A film should show this growth, so the
  formula's limit is visible.
- **Golden film:**
  - **The pendulum that slows when pushed far:** a simulated pendulum (full sin θ) beside the SHM model; at small
    angles they stay together; at large angles the real one lags, with the computed period ratio on screen.
  - **The seconds pendulum:** a 0.99 m pendulum ticking once a second against a clock.

### Summary and Points to Ponder
- Summary 1–9 are correct (typos aside).
- **Error in Point to Ponder 6:** "A combination of two simple harmonic motions … is periodic **only if frequency of
  one motion is an integral multiple of the other's frequency**." It is periodic whenever the ratio of the frequencies
  is a **rational number**: cos 2t + cos 3t (ratio 3/2) is periodic with period 2π. The script must say "jab
  frequencies ka anupaat ek bhinn (ratio of whole numbers) ho".
- Point 9's damping constant b is undefined in this edition (see 13.1).
- Points 1–5, 7 (contrast with Kepler's third law) and 8 ✓.

### Exercises (recomputed) and the key
- 13.1: (b), (c) ✓.
- 13.2: (b), (c) SHM; (a), (d) periodic, not SHM ✓.
- 13.3: (b) and (d) periodic with period 2 s ✓ (read from the figure).
- 13.4: (a) SHM, 2π/ω; (b) sin³ωt periodic, not SHM; (c) SHM, π/ω; (d) periodic, 2π/ω; (e), (f) non-periodic ✓.
- 13.5: the signs ✓ (all six checked with the mean at the mid-point).
- 13.6: (c) ✓.
- 13.7: A = **√2 cm**, φ = **7π/4** (−π/4); sine form B = √2 cm, α = **π/4** ✓.
- 13.8: k = 2450 N/m, m = 22.3 kg, weight **219 N** ✓.
- 13.9: **3.2 Hz**, **8.0 m s⁻²**, **0.4 m/s** ✓.
- 13.10: 2 sin 20t, 2 cos 20t, −2 cos 20t ✓.
- 13.11: from the figures (not recomputed here; the key gives −3 sin πt and −2 cos(πt/2)).
- 13.12: reference circles to draw (no key; a good game).
- 13.13: F/k in both; T = 2π√(m/k) and 2π√(m/2k) ✓.
- 13.14: **100 m/min** ✓.
- 13.15: **8.4 s** ✓.
- 13.16: T = 2π√(l / √(g² + v⁴/R²)) ✓, but the key's hint says the effective g "will get **reduced** due to radial
  acceleration". It **increases**: the effective g is the vector sum, √(g² + v⁴/R²) > g, so the period gets shorter.
  The hint contradicts its own formula.
- 13.17: T = 2π√(hρ/(ρl g)) ✓ (the question's wording is garbled: "a cylindrical piece of cork of density of base area
  A").
- 13.18: SHM of the mercury column ✓.
- **Games:**
  - periodic or not? (sort motions and graphs);
  - match the shadow (set A, ω and φ to match a target x–t curve);
  - draw the reference circle (Exercise 13.12 as an interactive task);
  - pendulum detective (find g from a simulated pendulum's period; then see the error at large angles).

## Predicted faults and their checks

| Fault | Check |
|---|---|
| "Damped and forced oscillations later in the chapter"; b undefined | Stale-promise and coverage check |
| "Periodic only if one frequency is an integral multiple" | Fact register (rational ratio) |
| Key: effective g "reduced" in a turning car | Recompute and logic check against the key's own formula |
| "sin(150)" read for sin(15°); "2 sin" for √2 sin; "q" for θ | Reading-layer detectors (degree sign; root sign; Symbol font) |
| "Fig. 18.18", "Eq. (14.4)", "section 2.6", "Chapter 6", "Eq.(13.10)" for acceleration | Cross-reference check |
| T = 2π√(L/g) used at large angles | Validity range attached to each formula (small angles; error shown) |
| sin²ωt classed against the question's own categories | Example-key consistency check |
| "Every oscillatory motion is periodic" | Qualifier (ideal, undamped) |

## Tools and BIE status
- **Oscillator simulator** (ODE integration for springs, pendulums with full sin θ, coupled and non-linear
  oscillators, damping and driving): MISSING; scipy's `solve_ivp` (BSD) is enough. It extends the orbit integrator
  proposed for Gravitation.
- **Reference-circle animator** (a rotating phasor with its projection and the x–t trace): MISSING; SVG or canvas.
- **Fourier block** (partial sums of a series; the spectrum of a signal): MISSING; numpy. Waves (next chapter) needs
  it too.
- **Elliptic-integral period** for the pendulum: a few lines (scipy.special.ellipk); MISSING.
- **Formula validity register** (each formula with its conditions: small angle, no damping, ideal spring): MISSING;
  it would stop the film from using T = 2π√(L/g) where it fails.

## New line kinds from this chapter
1. **The shadow on the wall** (circular motion and its projection).
2. **Three dials** (A, ω, φ redraw the curve).
3. **Three curves, one motion** (x, v, a in phase steps).
4. **Energy pouring back and forth** (K and U bars with a fixed sum).
5. **Where the formula bends** (the real pendulum against the small-angle model).
6. **Many sines make any shape** (Fourier sums).

Families:
- 1, 3 and 4 join **"Asli niyam se chalti cheezein"** (from the oscillator simulator).
- 4 also joins **"Hisaab-kitaab wale chakra"** (an energy ledger).
- 5 joins **"Model aur asli duniya"** (an approximation shown failing).
- 2 and 6 join **"Andaaza lagao"** (predict the curve before the dial moves).

## Ideas this chapter gave
- **Every formula needs its validity range on screen.** T = 2π√(L/g) is for small angles; the chapter says so in
  words, but a film can show it with numbers (0.8 % at 20°, 18 % at 90°). A formula register with conditions lets
  BIE do this everywhere (Newton's cooling, ideal gases, small oscillations).
- **Answer keys need logic checks too.** The key for 13.16 gives the right formula and a wrong sentence about it. A
  check that compares a key's words with its own formula (increase or decrease) is simple and catches this.
- **Rationalisation removed whole topics but left their traces** (damping and forced oscillations here; heat engines in
  Chapter 11; Poiseuille in Chapter 9). A per-chapter list of "promised but missing" topics should be produced before
  any script.
- **One simulator family covers mechanics.** The orbit integrator, the oscillator simulator and the particle simulator
  are all ODE integrations; building them as one tested engine with different force laws saves work and keeps them
  consistent.
