# Khaka: Physics 11, Chapter 1, Units and Measurement (keph101)

Read fully on 4 Dec 2026 (text plus page images of pp. 2–4). 12 pages, 1 figure (Fig 1.1, plane and solid angle), 2 tables, 5 worked examples, 17 exercises.

## What kind of chapter this is

There is almost no "thing" to show here. The subject is numbers themselves: what a measured number means, how many of its digits can be trusted, and what a quantity is made of (its dimensions). A golden film must make digits, zeros, exponents and units into visible objects that move, light up and combine. This is a new kind of film for BIE: biology films show parts and processes, whereas this film shows the *anatomy of a number*.

The 2023 rationalised book has dropped topics that NEET and JEE still test: accuracy and precision, kinds of error, absolute, relative and percentage error, combining errors, and how the vernier callipers and screw gauge work. Exercises 1.6 and 1.8 still assume the instruments. A Pradeep-style golden film (Navin's S-11) brings these back as extra knowledge that serves the exam. **Needed: a per-chapter "exam syllabus gap" list** (current NEET and JEE Main syllabus against the NCERT chapter), checked against the official syllabus, not taken from memory.

## Section by section

### 1.1 Introduction: measurement means comparing with a unit
- **How a golden film shows it:**
  - Two people measure the same table with their hand-spans and get 7 and 8. Then one common metre stick.
  - "5" alone means nothing; "5 metre" means something.
  - Base and derived units as Lego bricks: 7 kinds of brick build every unit.
- **Line kinds:** story-opening, analogy, definition.
- **Vastu-kosh:** table, hands measuring span by span, metre stick, a number tag with an empty unit slot.
- **Traps:**
  - A unit is "arbitrarily chosen but agreed upon". Learners think units are natural.

### 1.2 The SI system
- **How a golden film shows it:**
  - Three old systems (CGS, FPS, MKS) side by side, then they merge into SI.
  - Seven base units as seven doors.
  - The 2018 redefinition: every unit is now tied to a fixed constant of nature (c, h, Δν_Cs, e, k, N_A, K_cd).
  - Extra-knowledge story (S-11): the kilogram used to be a metal cylinder kept in Paris whose mass drifted, so since 2019 it is defined from Planck's constant. The book says the values need not be memorised, so the film tells the idea, not the digits.
  - Radian: an arc as long as the radius bends around the circle, giving 1 rad ≈ 57.3°; the full circle is 2π rad.
  - Steradian: a cone from a sphere's centre cuts a patch, dΩ = dA/r²; the whole sphere is 4π sr.
  - Table 1.2: units outside SI (minute, hour, day, year = 365.25 d, degree, litre, tonne, carat = 200 mg, bar, curie, roentgen, quintal, barn = 10⁻²⁸ m², are, hectare, atm = 101325 Pa).
- **Line kinds:**
  - history-story;
  - definition-by-constant;
  - geometric-definition (arc/radius, area/r²), which needs a 3D sphere-and-cone scene;
  - table-as-BIE's-own (S-10): "is table mein", never "book ki table".
- **Vastu-kosh:**
  - CGS/FPS/MKS cards;
  - seven unit icons;
  - Paris kilogram cylinder (a generic metal cylinder, no logo);
  - caesium atom (stylised);
  - light beam;
  - circle with an arc;
  - sphere with a cone and patch (3D);
  - degree and radian protractor.
- **Code computes:**
  - 1 rad = 180/π = 57.2958°;
  - 2π rad;
  - 4π sr;
  - unit equivalences in Table 1.2 (3.156 × 10⁷ s in a year);
  - light year = 9.47 × 10¹⁵ m.
- **Traps:**
  - Radian and steradian have units but no dimension.
  - "kelvin", not "degree kelvin".
  - With the mole, the entity (atom, molecule, ion) must be named.
  - Unit symbols are case-sensitive (K, not k; Pa; kg).

### 1.3 Significant figures
- **How a golden film shows it:**
  - Zoom into a mm scale where a pencil's end falls between 6.2 and 6.3 cm; the learner estimates 6.25.
  - Digit tiles: certain digits are solid, the one uncertain digit is dashed or shaky ("1 aur 6 pakke, 2 andaaza" for 1.62 s).
  - Each rule shown on a number whose digits light up as significant or grey out as placeholders:
    - non-zero digits;
    - zeros between non-zero digits;
    - leading zeros in 0.002308;
    - trailing zeros in 12300 with no decimal point;
    - trailing zeros in 3.500.
  - **Change of units never changes the count.** The digits 2, 3, 0, 8 travel together while placeholder zeros join or leave: 2.308 cm → 0.02308 m → 23.08 mm → 23080 µm.
  - The 4.700 m → 4700 mm ambiguity, then scientific notation solves it.
  - Order of magnitude: Earth (1.28 × 10⁷ m) against a hydrogen atom (1.06 × 10⁻¹⁰ m), 17 orders apart, as a powers-of-ten zoom.
  - Exact numbers (the 2 in 2πr, the n in T = t/n) have infinitely many significant digits.
- **Line kinds:**
  - **digit-reading** (a line about particular digits of a number; NEW);
  - **rule with example pairs** (NEW);
  - **scale-zoom** (powers of ten; NEW);
  - instrument-reading (estimating between marks).
- **Vastu-kosh:**
  - mm scale (accurate tick spacing);
  - pencil;
  - pendulum with stopwatch;
  - digit tiles (each digit addressable, with states certain, uncertain and placeholder);
  - scientific-notation card a × 10ᵇ;
  - Earth;
  - hydrogen atom;
  - log-scale ruler.
- **Code computes:**
  - significant-figure count for any written number, including the trailing-zero rule and "ambiguous" for integers like 4700;
  - scientific-notation conversion;
  - order of magnitude **by the book's rule**: a ≤ 5 → 10ᵇ, 5 < a ≤ 10 → 10ᵇ⁺¹. Other books use √10 ≈ 3.16; that is an exam trap.
- **Traps:**
  - Trailing zeros in an integer.
  - The leading "0." is never significant.
  - The power of ten does not count.
  - Changing units does not change the count.
  - Significant figures show precision, not accuracy (extra knowledge).

### 1.3.1 Arithmetic with significant figures
- **How a golden film shows it:**
  - Multiplication and division keep the fewest significant figures, like the weakest link of a chain. The calculator says 1.68804780876 g/cm³ and the film cuts it to 1.69.
  - Light year: 3.00 × 10⁸ × 3.1557 × 10⁷ = 9.47 × 10¹⁵ m (three figures).
  - Addition and subtraction keep the fewest **decimal places**. The numbers stack in aligned columns, the shortest column draws a vertical cut line, and digits beyond it fade:
    - 436.32 + 227.2 + 0.301 = 663.821 → 663.8;
    - 0.307 − 0.304 = 0.003 m.
- **Line kinds:**
  - calculation-step (the result comes from code, never from the writer);
  - **contrast-of-two-rules** (multiplication rule vs addition rule).
- **Code computes:** every result with exact Decimal arithmetic plus the matching rule.
- **Traps:**
  - Using the significant-figure rule for addition gives 664 g, which is wrong.
  - Subtraction can lose figures: 12.9 − 7.06 = 5.8.

### 1.3.2 Rounding off
- **How a golden film shows it:**
  - Digits above 5 round up and digits below 5 drop.
  - **When exactly 5 is dropped: if the digit before it is even, keep it; if odd, raise it.** So 2.745 → 2.74 and 2.735 → 2.74.
  - Keep one extra digit in the middle steps. Reciprocal story: 9.58 → 0.104 → 9.62 (wrong) against 9.58 → 0.1044 → 9.58 (right).
  - π taken as 3.14 or 3.142 as needed.
- **Line kinds:** rule with example pairs; "why the rule exists" story (the reciprocal round trip).
- **Code computes:** rounding with ROUND_HALF_EVEN on Decimal, never on floats. Float 2.745 is stored as 2.74499…, so the result would be accidentally right for the wrong reason, or wrong elsewhere.
- **Traps:**
  - School habit "5 always rounds up" against the book's even/odd rule. Exam questions follow NCERT.
  - Exact constants (2π) do not limit figures.

### Worked examples 1.1 and 1.2
- Cube of side 7.203 m: surface area 311.3 m², volume 373.7 m³.
- 5.74 g in 1.2 cm³: density 4.8 g cm⁻³.
- **How a golden film shows it:** a cube with side tags, the calculator's long answer, then the cut to the right figures, with a voice reason.
- **Code computes:** both, checked against the book's answers. The fixture is the book's answer.

### 1.3.3 Uncertainty in results
- **How a golden film shows it:**
  - A rectangle with fuzzy edges: l = 16.2 ± 0.1 cm (±0.6%), b = 10.1 ± 0.1 cm (±1%).
  - The area band is 163.62 cm² ± 1.6% = 163.62 ± 2.6, quoted as 164 ± 3 cm².
  - Relative error depends on the number itself: ±0.01 on 1.02 g is 1%, on 9.89 g it is 0.1%. Two balances, same tick, different share.
- **Line kinds:** error-band visual; percentage-step.
- **Extra knowledge (S-11, exam):**
  - absolute, relative and percentage error;
  - rules for combining errors: sums add absolute errors; products and quotients add relative errors; a power multiplies the relative error by n;
  - mean of many readings to cut random error (exercise 1.8c).
- **Code computes:** error propagation (an uncertainties-style library, or own exact code).
- **Traps:**
  - Percentage errors add for products even when the quantity is divided.
  - (Withdrawn on 5 December 2026: the page image shows "± 1.6%"; the "+" was a text-layer loss.)

### 1.4 Dimensions
- **How a golden film shows it:**
  - A quantity's dimension is its recipe in base ingredients: force = 1 part M, 1 part L, −2 part T.
  - Exponent tiles M¹ L¹ T⁻² stack and combine.
  - Volume = L × L × L = [L³], with M⁰ and T⁰ shown as empty slots.
  - Initial velocity, final velocity, average velocity, change in velocity and speed all collapse onto one card [L T⁻¹]: magnitude does not matter.
- **Line kinds:** **dimension-algebra** (exponent bookkeeping; NEW); analogy (recipe).
- **Vastu-kosh:** seven base-dimension tiles [L] [M] [T] [A] [K] [cd] [mol] with exponent slots.
- **Code computes:** dimensional formula of any quantity from its defining equation, using BIE's own math_intelligence/dimensional_analysis, which is small today and must grow into a full quantity table (Appendix A9 of the book).

### 1.5 Dimensional formula and dimensional equation
- **How a golden film shows it:** naming only. The formula is [M L T⁻²]; the equation is [F] = [M L T⁻²].
- **Traps:** the two terms are swapped in exams (definition questions).

### 1.6.1 Checking consistency (homogeneity)
- **How a golden film shows it:**
  - You can only add like with like: velocity cannot be added to force ("aam aur sandook").
  - x = x₀ + v₀t + ½at²: every term becomes an [L] box of the same colour.
  - Example 1.3: ½mv² = mgh, both sides [M L² T⁻²].
  - Example 1.4: five kinetic-energy formulas; (a), (c), (e) are ruled out; (b) and (d) cannot be told apart by dimensions.
  - **Logic gate:** failing the test proves the equation wrong; passing does not prove it right.
  - Arguments of sin, log and exp must be dimensionless.
- **Line kinds:** **necessary-not-sufficient logic** (NEW; physics needs many "this proves only this much" lines); elimination (rule out options one by one).
- **Code computes:** a dimension check of every equation on screen. Every formula BIE shows must pass, and BIE's derivation checks already exist in qa/math_v2.
- **Traps:**
  - Dimensionally correct does not mean correct.
  - Pure numbers and ratios (angle, refractive index) have no dimension.
  - Constants like ½ and 3/16 are invisible to dimensions.

### 1.6.2 Deducing a relation (pendulum)
- **How a golden film shows it:**
  - T = k lˣ gʸ mᶻ. Equate exponents: x + y = 0, −2y = 1, z = 0, so x = ½, y = −½, z = 0 and T = k√(l/g); k = 2π comes from elsewhere.
  - **Golden moment:** two pendulums of the same length but very different bob masses swing in perfect step, so mass does not matter. A longer string swings slower.
  - Limits of the method:
    - k cannot be found;
    - it fails for sums and exponentials;
    - it works only up to three independent quantities in mechanics;
    - it cannot tell apart quantities with the same dimension (work and torque, as extra knowledge).
- **Line kinds:**
  - equation-solving steps (simultaneous equations);
  - **physics-sim demonstration** (the sim must obey the law);
  - limits-of-a-method.
- **Vastu-kosh:** simple pendulum (support, string, bob, angle arc), two bobs of different mass, stopwatch.
- **Code computes:**
  - sympy solves the exponents;
  - the pendulum sim's period equals 2π√(l/g) for its drawn length at the film's chosen scale (small-angle check).

### Exercises (things a golden film or notes must handle)
- Unit conversions:
  - 1 cm³ = 10⁻⁶ m³;
  - cylinder surface area in mm²;
  - 18 km/h = 5 m/s;
  - relative density 11.3 → 11.3 g/cm³ = 1.13 × 10⁴ kg/m³;
  - G in cgs = 6.67 × 10⁻⁸;
  - calorie in new units 4.2 α⁻¹β⁻²γ².
- "Large" and "small" mean nothing without a standard (reframe statements). This is a reasoning line kind.
- New unit with c = 1: Sun–Earth distance = 500 light-seconds.
- Most precise device:
  - vernier with 20 divisions → 0.05 mm (assuming a 1 mm main scale);
  - screw gauge 1 mm/100 → 0.01 mm;
  - optical ~ wavelength ~10⁻⁴ mm.
  These need **correct vernier and screw-gauge objects** with real reading logic: reading = main scale + coincident division × least count.
- Hair through a microscope: 3.5 mm / 100 = 0.035 mm.
- Thread diameter by winding turns on a scale.
- Screw-gauge divisions: why accuracy cannot rise arbitrarily.
- Mean of 100 readings beats 5 readings.
- Projector linear magnification = √(1.55 m² / 1.75 cm²) ≈ 94.1.
- Counting significant figures: 0.007 → 1; 2.64 × 10²⁴ → 3; 0.2370 → 4; 6.320 → 4; 6.032 → 4; 0.0006032 → 4.
- Sheet area and volume to the right figures.
- Grocer's balance 2.30 kg plus 20.15 g plus 20.17 g → 2.34 kg; difference 0.02 g.
- Relativity: put c so that m = m₀/√(1 − v²/c²). This is a dimension argument used to fix a formula.
- Atomic volume of a mole of H: (4/3)π(0.5 Å)³ × 6.023 × 10²³ ≈ 3.15 × 10⁻⁷ m³. Ratio to 22.4 L is about 7 × 10⁴ (gases are mostly empty space).
- Train window: near trees race backwards, far hills and the Moon stay still (parallax). This is a **viewpoint-motion** scene: the camera moves and objects at different depths move at different screen speeds.
- Sun's mean density ≈ 1.4 × 10³ kg/m³, a hot plasma with the density of a liquid. This is a surprise insight.

## Predicted faults and their checks

| Fault | Check |
|---|---|
| Rounding by floats, or by "5 rounds up" | All film numbers through one Decimal number engine using the book's half-even rule; compare against the book's printed answers |
| Shown result with wrong significant figures (writer copies 1.688…) | Significant-figure validator on every measured result on screen and in narration |
| Order of magnitude by another book's rule | Engine uses NCERT's a ≤ 5 rule; test with 1.28 × 10⁷ → 7 |
| Greek letters lost in reading. Symbol-font glyphs have no Unicode map (pdffonts: Symbol, uni=no): µm → "mm", dθ → "dq", dΩ → "dW", Δν_Cs → "Dncs" | DOCUMENT_INTELLIGENCE must map Symbol-font codes to Greek, and cross-check with the page image (vision) where symbols matter. Test: "23080 µm" read correctly from p. 3 |
| Lost minus signs and superscripts (10⁻¹⁹ → 1019) | Same. Plus a constants table (CODATA) that flags any printed constant off by its exponent |
| Book misprints copied onto the screen: e = 1.602176634 × 10¹⁹ (the PDF itself has no minus); "kg m² s⁻² k⁻¹" (k for K); "I dm³" (I for 1) in Table 1.2; "163.62 + 1.6%" (+ for ±); "confusion mentioned in (a)" (it is observation (2)) | Misprint detector: constants table plus unit-symbol grammar plus recomputation. Correct silently on screen, note it on the review page (caution lines stay off screen, rule D1-06) |
| Whole table missing from text (Table 1.2 has zero lines in pdftotext output) | Page-image table reading for every table caption found without body text |
| Two-column scrambling (Example 1.1's answer interleaved with 1.3.3) | Each worked example's question and answer re-paired and recomputed; mismatch → re-read from the page image |
| Underline carrying meaning lost ("the underlined zeroes", "the underlined digit") | Keep emphasis spans (bold, italic, underline) in the reading stage |
| Formula spoken badly in Hinglish ("M L T to the power minus two" read as letters) | Formula-to-Hinglish speech (see tools); listen test |
| Pendulum animation with a wrong period, or mass changing the period | Sim timing check against 2π√(l/g) |
| Dimension slips in writer's lines ([K] confused with Boltzmann k, energy as [ML²T⁻¹]) | Dimension engine checks every dimensional formula written in the script |
| Vernier or screw gauge drawn with impossible scales (divisions not matching least count) | Instrument objects are parametric (pitch, divisions) and readings come from code |

## Tools and BIE status
- **Number engine** (Decimal, half-even rounding, significant figures, decimal places, scientific notation, order of magnitude): **MISSING.** BIE has numerical_equivalence and numerical_qa in math_intelligence but no significant-figure logic. Write our own (small, exact, tested against all NCERT examples); a licence-checked library like `sigfig` is optional.
- **Units:**
  - BIE has math_intelligence/unit_parser, unit_conversion, si_normalization and unit_mismatch (IMPLEMENTED, not INTEGRATED with the film stage).
  - `pint` is not in the toolbox. Consider it, with its licence recorded, only if our own code falls short.
- **Dimensions:** math_intelligence/dimensional_analysis exists but is tiny (combine, dimension_of). It needs a full quantity table and checks of every formula in a script.
- **Equation solving:** sympy, demo_proven.
- **Error propagation:** missing. Own code is enough.
- **Formula speech:** bie/audio/compat204/math_pronunciation.py speaks LaTeX in **English only**; other locales are reserved. **Hinglish/Hindi formula speech: MISSING.** Every physics and chemistry chapter needs it.
- **3D sphere-cone (steradian):** three / remotion-three, demo_proven.
- **Powers-of-ten zoom:** a manim, d3 or three template; not built.
- **Pendulum sim:** matter-js or own ODE (scipy), demo_proven; needs a law-check harness.
- **Vernier and screw gauge objects:** missing (parametric SVG).
- **Reading stage:** Symbol-font Greek mapping, superscript recovery and page-image table reading: missing or unproven for physics PDFs. This is the first and biggest physics finding.

## New line kinds from this chapter
1. **Digit-reading:** speaks about particular digits ("pehle do pakke, teesra andaaza"). Needs digit-addressable numbers on screen.
2. **Rule with example pairs:** a rule plus a yes-example plus a no-example, lit one by one.
3. **Calculation step:** one arithmetic step; its result is computed by code and checked for figures and rounding.
4. **Unit-conversion chain:** factor-label steps; each factor checked by code.
5. **Dimension algebra:** exponent bookkeeping on tiles.
6. **Equation solving:** simultaneous equations for unknown powers.
7. **Necessary-not-sufficient logic:** "fail = galat pakka, pass = sahi pakka nahi".
8. **Limits of a method:** what a tool cannot tell us.
9. **Scale zoom:** powers of ten, comparing sizes many orders apart.
10. **Instrument reading:** reading a scale, vernier or screw gauge.
11. **Estimate (Fermi):** hair thickness, molecules in a room, atomic volume.
12. **Law demonstration by sim:** a simulation that must obey the law it shows (equal-length pendulums).
13. **Viewpoint motion:** the camera moves and depth makes near and far objects move differently (train window).
14. **Formula speaking:** every formula must be voiced naturally in Hinglish.

Family mapping:
- 3, 4, 5 and 6 fit "Ganit aur hisaab".
- 10 fits "Prayog aur upkaran".
- 12 fits "Asli physics se chalti cheezein".
- Proposed **new family 13, "Ank aur sateekta"** (digits, precision, rounding, error bands, order of magnitude): kinds 1, 2, 9 and 11.
- Proposed **new family 14, "Tark aur seema"** (logic of laws: necessary/sufficient, limits, assumptions): kinds 7 and 8.
- Kind 13 (viewpoint motion) may belong to "Asli physics" or a camera family; to be decided as more chapters come.
- Kind 14 (formula speaking) is not a family but a cross-cutting need, like the voice itself.

## Ideas this chapter gave (for v2 and beyond)
- A **"number as an object"** primitive in the film stage. Every number on screen carries its significant figures, unit and uncertainty, so the same number can be re-shown in other units and the film can never show a precision the data lacks.
- **Misprint handling as a BIE stage:** detect (constants, unit grammar, recompute), correct on screen, log on the review page. The NCERT physics PDF itself has misprints, so "faithful to the book" must mean faithful to the physics, not to every printed character.
- The **syllabus-gap list** per chapter, the backbone of the "extra knowledge for the exam" Navin asked for (S-11).
- **Physics sims as truth-tellers:** whenever a film shows motion that a law governs, the law drives the motion, so the picture itself can teach (equal-length pendulums swinging together).
