# Khaka: Physics 11, Chapter 7, Gravitation (keph107)

Read fully on 4 Dec 2026. Eight pages were read by OCR (see the reading findings).
- 18 pages; 11 figures:
  - the ellipse and how to draw it with a string (7.1a, 7.1b);
  - equal areas (7.2);
  - the law of areas from angular momentum (7.3);
  - vector form of the law (7.4);
  - three equal masses on a triangle (7.5);
  - Cavendish's torsion balance (7.6);
  - a mass in a mine (7.7);
  - g above and below the surface (7.8);
  - four masses on a square (7.9);
  - two spheres and the neutral point (7.10);
  - the hemispherical shell (7.11, exercises).
- 1 table: 7.1, Kepler's third law for the eight planets.
- 8 examples; 9 Points to Ponder; 21 exercises.

## Reading findings
- **Eight of the eighteen pages have no text layer.** Pages 1, 3, 4, 8, 13, 14, 16 and 18 gave 2, 21, 35, 58, 78, 65, 2 and 0 words through pdftotext. The text on these pages is drawn as outlines, so to a text extractor it is a picture.
  - Lost this way: the chapter opening (history), Kepler's laws and Table 7.1, Newton's moon argument, the universal law, g below the surface, the start of §7.7, Example 7.8, the Summary and exercises 7.2–7.21.
  - **A check:** count words per page. A page with fewer than ~100 words but a full text block in the page image goes to OCR automatically. Without this, a script writer would never know the chapter has Kepler's laws.
  - This is the first chapter where whole pages are missing, not just symbols. It is a stronger case for the 2b page-image reading than any symbol loss.
- **OCR has its own errors** (tesseract, 200 dpi, grey):
  - **Exponents are lost or garbled:** G = 6.672 × 10⁻¹¹ came out as "10"!"; 2 × 10³⁰ kg as "2x10*° kg"; 10⁹ km as "10° km"; 6.4 × 10⁶ m as "6.4 x 10° m".
  - Subscripts are lost: R_E reads "R,", r₁ and r₂ both read "r,", so "−GMm(1/r₂ − 1/r₁)" became "(1/r, − 1/r,)".
  - "l" read as "1" again, inside g(1 − d/R_E).
  - **A check:** every OCR'd number with a unit goes through a magnitude guard against a constants register (Earth's radius is 6.4 × 10⁶ m, never 6.4 m). An exponent that OCR could not read is re-read at a higher dpi, or the number is marked "unreadable", never guessed.
- **Symbol-font Greek lost again:** in the Cavendish passage "restoring torque … equal to τθ. Where **°** is the restoring couple per unit angle"; τ became "°".
- **Two-column scramble:** Example 7.4's answer (the neutral point) is interleaved with §7.8's escape-speed derivation in reading order.
- **Book typo, not a reading error:** "two moons, phobos and **delmos**" for Deimos (both are proper names and should be capitalised).

## What kind of chapter this is
**One law, from the falling apple to the planets.**
- The chapter starts from history (Ptolemy's epicycles, Copernicus, Kepler's laws from Tycho's data).
- It goes through Newton's moon test (3600 = 60²) to the universal law.
- Then it covers:
  - the shell theorems;
  - g above and below the surface;
  - potential energy (mgh as an approximation of −GMm/r);
  - escape speed;
  - satellites;
  - orbital energy (E = −K, V = 2E).

A golden film must:
- **integrate orbits in code** so every ellipse, equal area and speed change is computed, not drawn by hand;
- show **one law making many pictures** (apple, moon, planet, satellite, escape);
- keep a strict line between **the uniform-Earth model and the real Earth**.

## Section by section

### 7.1 Introduction (history)
- **Book content:**
  - Galileo (1564–1642): all bodies fall with the same acceleration; "It is said that he made a public demonstration" (the book correctly hedges the tower story); inclined planes.
  - Ptolemy "about 2000 years ago": geocentric, circles on circles.
  - "Similar theories were also advanced by Indian astronomers some 400 years later."
  - "**a more elegant model in which the Sun was the centre … the 'heliocentric' model – was already mentioned by Aryabhatta (5 century A.D.) in his treatise.**"
  - Copernicus (1473–1543); Tycho Brahe; Kepler.
- **Book against mainstream history (a C item, Navin's verdict):**
  - The Aryabhatiya uses a **geocentric** model with the **Earth rotating on its axis**. B. L. van der Waerden argued that the model hides a heliocentric origin; Noel Swerdlow called that view "a direct contradiction of the text" (Wikipedia, Aryabhatiya).
  - The St Andrews biography also says Aryabhata held that the heavens' apparent rotation is due to the Earth's axial rotation, without calling his model heliocentric.
  - The safe, sourced line: **"Aryabhata ne kaha ki aasmaan ka ghoomna asal mein Prithvi ka apni dhuri par ghoomna hai."** Whether the script also says "heliocentric" is a book-against-history choice for Navin. It is also a sensitive topic (national pride), so it should never be decided silently.
  - **Internal tension:** "Indian astronomers some 400 years later" (after Ptolemy, about 150 AD, so about 550 AD) advanced epicycle theories, yet a heliocentric model was "already" there in the 5th century. A learner can be confused about the order.
- **Golden film:**
  - **Retrograde motion computed:** two circular orbits (Earth and Mars, real radii and periods); the Earth-centred view of Mars, drawn by code, makes the loop. Then the same motion fitted by a deferent and an epicycle.
  - A timeline (Ptolemy → Aryabhata → Copernicus → Tycho → Kepler → Galileo → Newton) with only sourced claims on it.

### 7.2 Kepler's laws
- **Book content:**
  - Law of orbits: an ellipse with the Sun at one focus; drawing an ellipse with a string and two pins (Fig. 7.1b).
  - Law of areas: equal areas in equal times; it follows from conservation of angular momentum (the force is central).
  - Law of periods: T² ∝ a³; Table 7.1 for the eight planets.
- **Recomputed Table 7.1** (Q = T²/a³ in 10⁻³⁴ y² m⁻³):
  - Venus 3.00, Earth 2.96, Mars 2.98, Jupiter 3.01, Saturn 2.98, Uranus 2.98 (2.985), Neptune 2.99: all match.
  - **Mercury:** 0.24²/5.79³ gives **2.97**, the book prints 2.95. With the more exact T = 0.2408 y it is 2.99. A small rounding slip; the point of the table survives.
- **Golden film:**
  - **The string-and-pins ellipse** drawn live (the sum of the two string lengths stays fixed, shown as a number).
  - **Equal areas:** an orbit integrated by code (velocity Verlet), with sectors shaded every equal Δt; the areas are computed and shown equal; the planet visibly speeds up at perihelion.
  - **Table 7.1 as a log–log plot:** the eight points on a straight line of slope 3/2 (the log-scale block from Geography and Chemistry, reused). The Q column is computed on screen.

### 7.3 The universal law of gravitation
- **Book content:**
  - The moon's centripetal acceleration a_m = 4π²R_m/T²; g/a_m = (R_m/R_E)² = 3600.
  - The law F = G m₁m₂/r², its vector form and superposition (Example 7.1/7.2, three equal masses at a triangle's corners: the force at the centroid is zero).
  - The shell theorems: outside a shell, as if all mass were at the centre; inside, zero.
- **Recomputed:** a_m = 2.72 × 10⁻³ m s⁻² (R_m = 3.84 × 10⁸ m, T = 27.3 d); 9.8/a_m = **3597 ≈ 3600** ✓.
- **Golden film:**
  - **Newton's cannon:** one integrator, the launch speed rising; the ball falls, falls farther, then orbits. The moon is "falling" like the apple.
  - The 3600 ratio built from two numbers on screen.
  - **The shell theorem by summation:** a shell cut into rings; code adds the ring forces at a point inside (zero) and outside (as a point mass). The cancellation is seen: the near side is closer but smaller.

### 7.4 The gravitational constant
- **Book content:** Cavendish (1798), torsion balance; G = 6.67 × 10⁻¹¹ N m² kg⁻².
- **Constants register:** the Summary prints **6.672 × 10⁻¹¹**, the text 6.67 × 10⁻¹¹. The CODATA 2018 value is 6.674 30 × 10⁻¹¹. Both book values are fine at three figures, but the Summary's fourth figure is outdated. The register should hold one value with its source; the script uses 6.67 × 10⁻¹¹.
- **Golden film:** the torsion balance with real lead-sphere masses; the computed twist is tiny, so the scene magnifies it with a light beam and a scale, as the real experiment did.

### 7.5 and 7.6 Acceleration due to gravity, above and below the surface
- **Book content:**
  - Outside: g = GM/R², and g(h) = g(1 − 2h/R) for h ≪ R.
  - Inside (uniform density): only the inner sphere pulls; g(d) = g(1 − d/R).
  - "**The remarkable thing about acceleration due to earth's gravity is that it is maximum on its surface decreasing whether you go up or down.**"
- **Book wording against truth (a C item, Navin's verdict):**
  - The sentence is true **only for a uniform-density Earth**. The real Earth is denser inside. In PREM (Dziewonski and Anderson), g **rises** with depth and peaks at about **10.7 m s⁻²** just outside the outer core (about 2900 km deep).
  - The book's own exercise 7.2(b) says "assume the earth to be a sphere of uniform density", but the sentence in the text has no such qualifier.
  - **The qualifier check catches this:** an absolute claim derived from a model, stated as a fact about the world.
  - The sourced line: **"Agar Prithvi ka ghanatva har jagah ek jaisa ho, to g satah par sabse zyada hota. Asli Prithvi andar zyada ghani hai, isliye g pehle badhta hai."** For NEET and board exams the uniform model is the expected answer, so the script teaches the model and adds the truth as an "asli duniya" line.
- **Golden film:**
  - **Two curves of g(r):** the uniform model (a straight line inside, 1/r² outside) and PREM (a data block). The difference is the lesson.
  - **The approximation's error:** g(1 − 2h/R) against the exact g/(1 + h/R)², the gap growing with height; where the approximation stops being good enough, shown as a number.

### 7.7 Gravitational potential energy
- **Book content:**
  - Near the surface W = mgh + W₀; generally V = −GMm/r, zero at infinity.
  - Example 7.3: four masses at a square's corners.
- **Recomputed Example 7.3:** six pairs (four sides, two diagonals): V = −(4 + √2) Gm²/l = **−5.41 Gm²/l** ✓; potential at the centre −4Gm/(l/√2) = **−4√2 Gm/l** ✓.
- **Symbol trap:** the Summary table uses **V for potential energy** and **U for potential**. Many coaching books and some textbooks use the opposite letters. The script should declare its letters once and keep them (a symbol register, one per course).
- **Golden film:**
  - mgh drawn as the tangent line to −GMm/r at the surface; both curves together; zoom in, they agree; zoom out, they part.
  - **Pair counting** for Example 7.3: the six pair lines light up one by one, each adding its term.

### 7.8 Escape speed
- **Book content:** v_e = √(2GM/R) = √(2gR) ≈ 11.2 km/s; the Moon's is 2.3 km/s, "about five times smaller"; Example 7.4.
- **Recomputed:**
  - √(2 × 9.8 × 6.4 × 10⁶) = **11.2 km/s** ✓; 11.2/2.3 = 4.9 ✓.
  - **Example 7.4:** spheres M and 4M, 6R apart. Neutral point at r = 2R from the smaller one. ½mv² = (9/5 − 3/2) GMm/R, so **v = (3GM/5R)^½** ✓.
- **Golden film:**
  - Launches at 0.8, 1.0 and 1.2 times v_e from one integrator, with an energy bar (K and V, total above or below zero).
  - **Example 7.4's potential hill:** V(x) along the line between the two spheres, computed; the neutral point is the top of the hill; the projectile only needs to reach the top.

### 7.9 Earth satellites
- **Book content:**
  - v = √(GM/(R + h)); T = 2π√((R + h)³/GM); near the surface T₀ = 2π√(R/g) ≈ 85 min.
  - The moon (27.3 d, nearly circular, rotation period about equal to its orbital period).
  - Example 7.5 (Mars from Phobos), 7.6 (weighing the Earth two ways), 7.7 (k in days and km).
- **Recomputed:**
  - T₀ = **84.6 min** ✓.
  - **Example 7.5:** M_Mars = 4π²R³/(GT²) with T = 7 h 39 min, R = 9.4 × 10⁶ m: **6.48 × 10²³ kg** ✓. Mars year from Kepler with a = 1.52 AU: **684 d** ✓ (the real value is 687 d; the difference comes from rounding 1.52).
  - **Example 7.6:** from g, **5.97 × 10²⁴ kg** ✓; from the moon, **6.02 × 10²⁴ kg** ✓; less than 1% apart ✓.
  - **Example 7.7, the book's own arithmetic does not give its answers:**
    - Given k = 10⁻¹³ s² m⁻³: × 10⁹ (m³ → km³) ÷ 86400² (s² → d²) = **1.34 × 10⁻¹⁴ d² km⁻³**; the book prints 1.33 × 10⁻¹⁴.
    - With the book's 1.33 × 10⁻¹⁴ and R = 3.84 × 10⁵ km: T² = 753, **T = 27.4 d**; the book prints 27.3 d, the known value, not the computed one.
    - The S-12 rule (recompute every worked example) catches it. The script should say "lagbhag 27 din" or show 27.4 and say it is close to the real 27.3.
- **Golden film:**
  - The period–height curve from 200 km to the moon, with the ISS, a geostationary orbit and the moon marked (computed T for each).
  - **Weighing the Earth two ways:** two independent routes arriving at nearly the same number, with the 1% gap shown honestly.

### 7.10 Energy of an orbiting satellite
- **Book content:** K = GMm/2r, V = −GMm/r, E = −GMm/2r; a bound orbit has negative energy; Example 7.8 (moving a 400 kg satellite from 2R_E to 4R_E).
- **Recomputed Example 7.8:**
  - ΔE = GMm/8R_E = gR_E m/8 = 9.81 × 6.37 × 10⁶ × 400/8 = **3.12 × 10⁹ J**; the book prints 3.13 × 10⁹ J (a rounding difference, not an error).
  - ΔV = 2ΔE = **6.25 × 10⁹ J** ✓ (the book prints 6.25 × 10⁹).
  - So the book's two numbers are inconsistent with each other (2 × 3.13 = 6.26). A small rounding slip that S-12 flags.
  - ΔK = −3.12 × 10⁹ J: **the higher orbit is slower**, a good "ulti baat" line.
- **Golden film:** three bars (K, V, E) that move together as the orbit radius changes: E = −K and V = 2E always.

### Summary and Points to Ponder
- The Summary is consistent with the body, apart from G = 6.672 × 10⁻¹¹ (see §7.4).
- Points to Ponder are strong "galat dhaarna" lines:
  - weightlessness is free fall, **not** the absence of gravity. **Computed:** at the ISS height (about 400 km) g is **8.7 m s⁻², about 89% of the surface value**. A misconception register entry: "space mein gravity zero hai";
  - angular-momentum conservation (Kepler's second law) holds for any central force;
  - mgh is an approximation;
  - gravitational shielding is impossible;
  - the force between finite bodies need not lie along the line joining their centres.
- **A narrow qualifier:** Point 3 says Kepler's constant is the same "for all planets in circular orbits"; it also holds for ellipses with the semi-major axis (the book says so in §7.9's note), and strictly the constant is 4π²/G(M + m).

### Exercises (recomputed)
- 7.1: (a) no gravitational shielding; (b) a large station can detect tidal differences; (c) the Sun's pull on the Earth is larger, but the Moon's tidal effect is larger. **Computed:** tidal effect ∝ M/d³; Moon/Sun = **2.2**.
- 7.2: g decreases with altitude; decreases with depth (uniform density); independent of the body's mass; −GMm(1/r₂ − 1/r₁) is **more** accurate.
- 7.3: twice as fast means T/2, so a = (1/4)^⅓ = **0.63 times** the Earth's orbit.
- 7.4: Io: M_J = **1.90 × 10²⁷ kg**; M_Sun/M_J = **1050**, about one-thousandth ✓.
- 7.5: galaxy (2.5 × 10¹¹ solar masses, 50,000 ly): T = **3.5 × 10⁸ years**.
  - Model note: the shell theorem needs a spherical mass; the galaxy is a disc with a dark-matter halo, so this is an order-of-magnitude estimate. (The Sun, much closer in, takes about 230 million years; outside fact, needs a source in the vastu-kosh.)
- 7.6: E = −K; launching an orbiting satellite out needs **less** energy than a stationary object at the same height.
- 7.7: escape speed does not depend on the body's mass or the direction; it depends on the location and the height.
  - **Qualifier:** "not on direction" is true in an inertial frame. Relative to the ground, the Earth's rotation (about 0.46 km/s at the equator) makes an eastward launch need less speed.
- 7.8: a comet keeps constant angular momentum and total energy; linear speed, angular speed, KE and PE all change.
- 7.9: swollen face, headache, orientation problems (fluid shift; feet do not swell). Outside fact, needs a space-medicine source.
- 7.10–7.11: hemispherical shell: the answer letters depend on Fig. 7.11, so a figure crop is needed (2b) before any letter is named.
  - The physics: a full shell gives zero field inside, so each half's field is the negative of the other's. Mirror symmetry across the cut then leaves only the component perpendicular to the flat face. So at the centre, and at any point P on the flat face, **the field is perpendicular to the face, pointing towards the dome**.
  - A golden scene: the two halves' arrows computed at P, adding to zero.
- 7.12: the Sun–Earth null point: **2.6 × 10⁸ m** from the Earth's centre.
- 7.13: weigh the Sun: **2.0 × 10³⁰ kg**.
- 7.14: Saturn: 29.5^(2/3) × 1.5 × 10⁸ km = **1.43 × 10⁹ km**.
- 7.15: 63 N at h = R/2: **28 N**.
- 7.16: 250 N halfway down: **125 N**.
- 7.17: 5 km/s straight up: **h = 1.6 × 10⁶ m**.
- 7.18: three times the escape speed: v∞ = √8 × 11.2 = **31.7 km/s**.
- 7.19: 200 kg at 400 km: **5.9 × 10⁹ J**.
- 7.20: two stars from 10⁹ km to touching (radius 10⁴ km each): **2.6 × 10⁶ m/s**.
- 7.21: two 100 kg spheres 1.0 m apart: force at the midpoint zero; potential **−2.67 × 10⁻⁸ J/kg**.
  - **Trap:** the midpoint is a **saddle**: unstable along the line joining the centres, stable at right angles to it. A one-word answer hides this; the script should show the potential surface.
- **Games:**
  - orbit launcher (choose the speed and direction: crash, orbit or escape);
  - Kepler's table detective (find the hidden law from the data);
  - "weigh the planet" from a moon's period;
  - energy-bar matching for orbits.

## Predicted faults and their checks

| Fault | Check |
|---|---|
| Kepler's laws and the history missing from the script because 8 pages have no text | Word-count-per-page check; OCR or page-image reading for low-word pages |
| OCR exponents read wrong (6.4 m for Earth's radius) | Magnitude guard against the constants register; re-read, never guess |
| "g is maximum at the surface" stated as a fact about the real Earth | Qualifier check (model claim without its assumption); PREM data block |
| "Aryabhata gave the heliocentric model" stated as settled | History-claim check: sourced, contested claims flagged to Navin |
| "Space mein gravity nahi hoti" | Misconception register; computed g at ISS height |
| A higher orbit drawn faster | Speeds computed from v = √(GM/r) |
| Kepler's second-law sectors drawn with unequal areas | Areas computed by the integrator |
| Example 7.7's 27.3 d or Example 7.8's 3.13 × 10⁹ J repeated as computed results | S-12 recompute of every worked example |
| V and U swapped between scenes | Symbol register per course |
| Exercise 7.21 answered with one word | A trap note: saddle point, potential surface shown |
| Escape speed "independent of direction" without the frame qualifier | Qualifier check |

## Tools and BIE status
- **Orbit integrator** (two-body and few-body, velocity Verlet or scipy's solve_ivp, energy and angular momentum tracked): MISSING. It is the particle simulator proposed in Physics 5 with a 1/r² force; one small, well-tested core serves Kepler, Newton's cannon, escape, satellites and Example 7.4.
- **Shell-theorem summation** (rings or a point cloud): MISSING; numpy, trivial.
- **PREM data block** (density and g against radius): MISSING. The PREM table is published (Dziewonski and Anderson 1981); its licence and a pinned copy need checking before use.
- **Retrograde and epicycle generator:** MISSING; a few lines of numpy on two circular orbits.
- **Potential-landscape plotter** (1D curves and 2D surfaces, saddle points): MISSING; matplotlib or a Remotion SVG component.
- **Log-scale block:** proposed earlier (Geography, Chemistry); reused here for Table 7.1.
- **Page word-count guard and OCR route:** MISSING (reading stage). tesseract (Apache-2.0) worked here; the magnitude guard must sit after it.

## New line kinds from this chapter
1. **Same law, many pictures** (apple → moon → planet → satellite).
2. **Newton's cannon** (one launch speed slider, three fates).
3. **Data finds the law** (Table 7.1 → slope 3/2).
4. **Equal areas, computed.**
5. **Construction live** (string-and-pins ellipse).
6. **Cancellation by summation** (shell theorem).
7. **Model against reality** (uniform Earth against PREM).
8. **Approximation and its limit** (mgh against −GMm/r; g(1 − 2h/R) against the exact value).
9. **Pair counting** (potential energy of a system).
10. **Energy below zero means bound** (orbit energy bars).
11. **Potential hill** (the neutral point, saddle points).
12. **Two independent routes to one number** (weighing the Earth).
13. **Ulti baat** (higher orbit, slower speed; less KE but more total energy).
14. **History claim with its source** (who said what, and what is contested).

Families:
- 1, 2, 4, 6, 10 and 13 are in **"Asli niyam se chalti cheezein"**: all from one orbit integrator.
- 3 and 12 are in **"Ank aur sateekta"**.
- 7 and 8 join the qualifier-check pattern. They deserve a family of their own across subjects: **"Model aur asli duniya"** (uniform Earth here; ideal gas in Chemistry; the simple proton model in Biology 11).
- 14 is new: **"Itihaas ka dawa"**, a history line that must carry its source and say when historians disagree.

## Ideas this chapter gave
- **Missing pages are a bigger danger than missing symbols.** A chapter can look complete in text and still lack its core law. The page word-count guard should run on every PDF before anything else.
- **One orbit integrator is the backbone of the chapter.** Almost every golden scene (Kepler, the cannon, escape, satellites, energy bars, Example 7.4) is the same code with different starting numbers.
- **"Model aur asli duniya" is a cross-subject family.** The book teaches models (uniform density, circular orbits, point masses) and sometimes states their results as facts about the world. A check that pairs each derived claim with its assumption would catch these in every subject.
- **History claims need the same care as numbers.** The Aryabhata line is sensitive and contested; BIE should source it and hand the wording choice to Navin, never decide it silently.
- **Book answers that match known values but not the book's own arithmetic** (Example 7.7) are a pattern: S-12 should compare the printed answer with the recomputed one and the known one, and report which it matches.

All numbers above were recomputed in Python from the book's data.

Sources:
- PREM g maximum: [Earth Density Model, LibreTexts](https://phys.libretexts.org/Courses/Prince_Georges_Community_College/General_Physics_I%3A_Classical_Mechanics/54%3A_Gravity/54.05%3A_Earth_Density_Model)
- Aryabhata's model: [Aryabhatiya (Wikipedia mirror)](https://ipfs.ssi.eecc.de/ipns/en.wikipedia-on-ipfs.org/wiki/Aryabhatiya); [Aryabhata the Elder, MacTutor](https://mathshistory.st-andrews.ac.uk/Biographies/Aryabhata_I/)
