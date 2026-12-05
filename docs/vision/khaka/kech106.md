# Khaka: Chemistry 11, Unit 6, Equilibrium (kech106)

Read fully on 4 Dec 2026.
- 47 pages, the longest chapter so far; the unit file also carries the log tables appendix.
- 11 figures, including:
  - Fig 6.1 vapour-pressure apparatus;
  - Fig 6.2 approach to equilibrium;
  - Fig 6.3 the two-cylinder activity;
  - Fig 6.4 Haber data;
  - Fig 6.5 H₂/I₂ from both sides;
  - Fig 6.6 extent against K;
  - Fig 6.7 Q against K;
  - Fig 6.8 adding H₂;
  - Fig 6.9 the NO₂/N₂O₄ temperature demo;
  - Fig 6.10 NaCl dissolving;
  - Fig 6.11 pH paper.
- 9 tables; several (6.2, 6.3, 6.5 Kp, 6.8, 6.9 Ksp) are images.
- 28 worked problems; 73 exercises; biography boxes on Faraday and Arrhenius.

## Reading findings (one is serious)
- **Equation sides flip in raw reading order.** The ⇌ glyph is in a font without a Unicode map, so it disappears; raw reading then sometimes prints the **right-hand side first**. Confirmed against the layout text three times:
  - **Problem 6.3:** the book's **PCl₅ ⇌ PCl₃ + Cl₂** reads as "PCl₃ + Cl₂ ⇌ PCl₅".
  - **Problem 6.5:** the book's **2NOCl ⇌ 2NO + Cl₂** reads as "2NO + Cl₂ ⇌ 2NOCl".
  - **§6.8.2:** the book's **CO + 3H₂ ⇌ CH₄ + H₂O** reads as "CH₄ + H₂O ⇌ CO + 3H₂".
  - A script built on raw text would teach the **wrong direction**, and its K values would look like book errors though the book is right.
  - **Never trust raw order for equations.** Use the layout text or the page image. Check with K consistency: the stated K, the solution's ∆n and the expression must agree with the direction.
- **Formula superscripts lost:**
  - "**CO**" for **CO₃²⁻** in Exercise 6.35 (carbonate becomes carbon monoxide);
  - "Cl" for Cl⁻;
  - charge signs drop throughout.
  - A charge-balance check catches the missing charges; the conjugate-pair logic catches CO.
- **Symbol-font operators lost:** "Kc  [C][D]/[A][B]"; "0.08 – x  0.08" (≈ lost); the ⦵ standard-state symbol lost; "e –∆G </RT 1" garbled.
- **Tables as images:** 6.2 and 6.3 (the H₂/I₂ data showing [HI]²/[H₂][I₂] constant), 6.5 (Kp values), 6.8 (polyprotic Ka values) and **6.9 (Ksp values, needed by Exercises 6.67 and 6.73)**.
- **Problem layouts scrambled:**
  - Problem 6.21's solution carries Problem 6.22's ICE table (0.10, 0.20);
  - Exercise 6.20's "pCO₂ = 0.80 atm" label is lost;
  - Exercise 6.32's Kc values come out detached from their reactions.
- **Letter-spaced headings:** "E Q U IL IBRI U M".

## What kind of chapter this is
**Balance that never stops moving, then the chemistry of water's ions.**
- **Part 1:**
  - physical and chemical equilibria are dynamic;
  - the equilibrium law, Kc and Kp, Q;
  - extent and direction;
  - ICE-table calculations;
  - ∆G⦵ = −RT ln K;
  - Le Chatelier (concentration, pressure, inert gas, temperature, catalyst).
- **Part 2:**
  - electrolytes;
  - the Arrhenius, Brønsted–Lowry and Lewis acid-base concepts;
  - Kw and pH;
  - Ka and Kb;
  - polyprotic acids; acid strength;
  - the common-ion effect;
  - hydrolysis; buffers;
  - Ksp and solubility.

A golden film must:
- **show the molecular dance** behind the constant numbers (two-way traffic, isotope scrambling);
- **draw the concentration-time curves from kinetics** so equilibrium emerges rather than being asserted;
- make **K and Q a visible balance**;
- show **pH as a logarithmic ruler** tied to real liquids.

Every numeric problem is code-solvable. This chapter is where **an equilibrium solver** pays off most.

## Section by section

### Opening; 6.1 equilibrium in physical processes
- **Book content:**
  - Haemoglobin with O₂ and CO.
  - Evaporation in a closed container: the rates of evaporation and condensation become equal (dynamic).
  - **Three classes of reactions:** nearly complete; barely proceeding; comparable amounts.
  - **Solid ⇌ liquid:** ice and water in a thermos at 273 K and 1 atm; molecules exchange at the boundary; the normal melting point.
  - **Liquid ⇌ vapour:** a box with a manometer and drying agent; water evaporates until the pressure is constant (the vapour pressure); different liquids have different vapour pressures (more volatile means a lower b.p.); open containers never reach equilibrium; normal b.p. at 1.013 bar; b.p. falls with altitude.
  - **Solid ⇌ vapour:** iodine (violet), camphor, NH₄Cl.
  - **Dissolution:**
    - sugar in a saturated solution (proved dynamic with radioactive sugar);
    - CO₂ in soda (**Henry's law**; solubility falls with T; the bottle goes flat).
  - **General features (Table 6.1):** a closed system; equal rates; constant measurable properties; one characteristic constant.
- **How a golden film shows it:**
  - **The two-way traffic (golden):**
    - a molecular view of a water surface in a closed box;
    - molecules leave (fast ones, energy-coloured) and others return;
    - a counter tallies "gaye" against "aaye" per second;
    - at first more leave; then the two counts match while the motion continues;
    - **the pressure gauge flattens exactly when the counts match.**
    - Computed with a simple Monte-Carlo evaporation model (extra, labelled as a model).
  - **The box experiment (Fig 6.1):** the manometer's mercury creeping up and stopping. Then the same with acetone and ether (higher plateaus; sourced vapour pressures).
  - **Radioactive sugar (golden):** glowing (tagged) sugar crystals dropped into a saturated clear syrup. Over time glow appears in the solution and on other crystals while the total dissolved amount never changes. Proof of "dynamic".
  - **Soda bottle:** pressure released; bubbles fizz until the CO₂ above matches its partial pressure in air. Henry's law as a straight line (concentration against pressure).
  - **Open against closed:** the watch glass in a room (molecules escape forever) against the box (they come back).
- **Line kinds:**
  - **two-way traffic counter** (NEW: forward and backward event counts becoming equal while motion continues);
  - **plateau curve from a model**;
  - **tracer experiment** (NEW: isotope or radioactive tags proving exchange);
  - **open against closed system**;
  - **proportional law line** (Henry).
- **Vastu-kosh:**
  - molecular surface scene;
  - box, manometer, watch glass, drying agent;
  - ice and water in a thermos;
  - iodine crystals and violet vapour;
  - sugar crystals with glow tags;
  - soda bottle and bubbles;
  - a Henry's-law graph.
- **Code computes:** a toy evaporation model; vapour pressures from a sourced table (Antoine constants, NIST); the Henry line.
- **Traps:**
  - **Equilibrium does not mean "equal amounts"**; it means equal rates.
  - **Equilibrium does not mean motion stops** (a key misconception, made explicit).
  - The book's "exits" for "exists" (typo).

### 6.2 Chemical equilibrium is dynamic (Haber, deuterium; H₂ + I₂)
- **Book content:**
  - For A + B ⇌ C + D, the forward rate falls and the reverse rate rises until they are equal (Fig 6.2); equilibrium can be reached from either side.
  - **Haber's data (Fig 6.4):** the composition becomes constant with reactants still present.
  - **The deuterium experiment:** the H₂ and D₂ equilibrium mixtures, combined, give NH₃, NH₂D, NHD₂, ND₃ and H₂, HD, D₂ (mass spectrometer), so the reactions continue.
  - **H₂ + I₂ ⇌ 2HI** from both sides gives the same mixture (Fig 6.5).
  - **Student activity box:** two measuring cylinders and two tubes transferring coloured water back and forth until the levels stop changing (tube diameters set the final levels).
- **How a golden film shows it:**
  - **Concentration curves drawn from rates (golden, computed kinetics):**
    - [A] and [B] fall and [C] and [D] rise;
    - the forward- and reverse-rate curves are plotted beneath them, the forward falling and the reverse rising;
    - **the curves flatten exactly where the rates cross**.
    - Then start from C + D only and reach the same plateau. Fig 6.2 and Fig 6.5 alive, from a rate-law ODE (scipy), with labelled illustrative rate constants.
  - **Isotope scrambling (golden):** two flasks at equilibrium, one with H (white) and one with D (blue); they are mixed; the total NH₃ stays the same, but the molecules swap atoms. A mass-spectrum bar chart appears with NH₃, NH₂D, NHD₂ and ND₃ peaks: proof the reactions never stopped.
  - **The two-cylinder activity:** the classroom demo (Fig 6.3) animated; water levels approach constant values while the tubes keep transferring. Different tube diameters give different final levels, an analogy for different rate constants (extra explanation: level ratio = diameter-squared ratio, computed).
- **Line kinds:**
  - **kinetics-to-equilibrium curves** (NEW: concentration and rate curves from a model, the plateau where the rates meet);
  - **from both sides to one state**;
  - **isotope scrambling with spectrum**;
  - **classroom analogy with a model**.
- **Vastu-kosh:**
  - concentration-time and rate-time plots;
  - Haber reactor (generic);
  - H/D-coloured molecules;
  - mass-spectrum bars;
  - cylinders and tubes with coloured water.
- **Code computes:** rate-law ODEs; isotope statistics (the expected NH₃ isotopologue distribution from random mixing, extra); cylinder levels.
- **Trap:** **reaching equilibrium from either side gives the same mixture only if the total atoms are the same** (the book says so).

### 6.3 The law of chemical equilibrium; equilibrium constant
- **Book content:**
  - **Guldberg and Waage (1864)**, "**Cato Maximillian**".
  - **The H₂ + I₂ ⇌ 2HI data at 731 K** (Tables 6.2 and 6.3, images): [HI]/[H₂][I₂] varies but **[HI]²/[H₂][I₂] is constant**.
  - **The law:** Kc = [C]ᶜ[D]ᵈ/[A]ᵃ[B]ᵇ. The 4NH₃ + 5O₂ ⇌ 4NO + 6H₂O example.
  - **Rules:**
    - reverse reaction, K′ = 1/K;
    - halved equation, K^½;
    - multiplied by n, Kⁿ;
    - always quote K with its balanced equation (Table 6.4).
  - **Problem 6.1:** N₂ + 3H₂ ⇌ 2NH₃ at 500 K: **Kc = 3.55 × 10²**.
  - **Problem 6.2:** N₂ + O₂ ⇌ 2NO at 800 K: **Kc = 0.622**.
- **How a golden film shows it:**
  - **Finding the law from data (golden):**
    - six experiments' equilibrium concentrations (from the book's tables, read from the page image);
    - try [HI]/[H₂][I₂]: the six values scatter (a bar chart, uneven);
    - try [HI]²/[H₂][I₂]: the six bars line up flat;
    - "Ghaat (power) wahi jo samikaran mein gunank."
    - Computed from the data, so the "discovery" is real.
  - **K rules as equation transformations:** reverse an arrow and K flips to 1/K; halve the equation and K takes a square root; double it and K is squared. A K meter updates as the equation card changes.
- **Line kinds:**
  - **discover the law from data** (NEW: trial expressions tested against real data, the constant one wins);
  - **equation card ↔ K meter** (reverse, scale, combine).
- **Vastu-kosh:** a data table; trial-expression bars; equation cards; K meter.
- **Code computes:** trial expressions over the data; the K transformations; **Problem 6.1: 355.6**; **Problem 6.2: 0.622** (computed).
- **Book slip:** "**Maximillian**" should be **Maximilian** (Cato Maximilian Guldberg).

### 6.4 Homogeneous equilibria; Kp and Kc
- **Book content:**
  - Same phase (gases; esters in solution; Fe³⁺ + SCN⁻).
  - **Kp from partial pressures:** p = cRT (R = 0.0831 bar L/mol K); **Kp = Kc(RT)^∆n** (∆n = gaseous products − gaseous reactants); pressures in bar (standard state).
  - **Problem 6.3:** PCl₅ ⇌ PCl₃ + Cl₂ at 500 K (1.59, 1.59, 1.41 M): **Kc = 1.79**.
  - **Problem 6.4:** CO + H₂O ⇌ CO₂ + H₂, Kc = 4.24 at 800 K, 0.10 M each: the quadratic gives **x = 0.067** (reject 0.194).
  - **Problem 6.5:** 2NOCl ⇌ 2NO + Cl₂, Kc = 3.75 × 10⁻⁶ at 1069 K: ∆n = 1, "**Kp = 0.033**".
- **How a golden film shows it:**
  - **Pressure and concentration as one quantity:** gas particles in a box; halving the volume doubles both the concentration count and the pressure gauge (p = cRT). Then Kp against Kc as the same balance in two currencies, with the (RT)^∆n exchange rate shown only when the mole counts differ.
  - **The ICE table as a filling grid:** Initial, Change and Equilibrium rows fill cell by cell for Problem 6.4; the quadratic is solved on screen; the rejected root is shown as "impossible" (it makes a concentration negative). The **check step** substitutes back to give 4.24 (computed).
- **Line kinds:**
  - **two currencies** (Kp ↔ Kc with the conversion factor);
  - **ICE grid filling** (NEW: the standard table built step by step, computed);
  - **root rejection** (physically impossible roots crossed out with the reason).
- **Vastu-kosh:** gas box and gauge; ICE table layout; quadratic panel.
- **Code computes:**
  - Kp ↔ Kc;
  - ICE solutions (sympy or numpy roots);
  - Problem 6.3: **1.793**; Problem 6.4: **x = 0.0673** (computed; it reproduces Kc = 4.24).
- **Book error (number):**
  - **Problem 6.5: Kp = Kc(RT)^∆n = 3.75 × 10⁻⁶ × (0.0831 × 1069)¹ = 3.33 × 10⁻⁴, not 0.033** (computed; RT = 88.83).
  - The book's ∆n = 1 is right for 2NOCl ⇌ 2NO + Cl₂ (as the layout text shows), but **its arithmetic is off by a factor of 100**.
  - (In raw reading the reaction appears reversed, which would wrongly suggest ∆n = −1; see Reading findings.)
- **Traps:**
  - **∆n counts only gases.**
  - **Pressures go in bar** (or as specified).
  - **Kp = Kc only when ∆n = 0** (H₂ + I₂).
  - Problem 6.4's "[H₂-]" (typo).

### 6.5 Heterogeneous equilibria
- **Book content:**
  - More than one phase (water and vapour; Ca(OH)₂ and its ions).
  - **Pure solids and liquids are left out of K** (their "concentration" is constant).
  - CaCO₃ ⇌ CaO + CO₂: **Kp = p(CO₂)**; at 1100 K, 2.0 × 10⁵ Pa, so **Kp = 2.00**.
  - Ni + 4CO ⇌ Ni(CO)₄ (nickel purification).
  - Ag₂O + 2HNO₃ ⇌ 2AgNO₃ + H₂O.
  - A pure solid must still be present.
  - **Units of K:** none when the exponents balance; with standard states K is dimensionless.
  - **Problem 6.6:** CO₂ + C(s) ⇌ 2CO, Kp = 3.0 at 1000 K, p₀(CO₂) = 0.48 bar: x = 0.33, so **p(CO) = 0.66 bar, p(CO₂) = 0.15 bar**.
- **How a golden film shows it:**
  - **The lime-kiln cylinder:** CaCO₃ chips heating in a closed vessel; the CO₂ gauge rises to a fixed value at 1100 K, **whatever the amount of solid** (more chips, the same pressure, if some of each solid remains). Computed.
  - **"Why are solids left out?":** a solid's concentration = density/molar mass, constant like a fixed number (computed for CaCO₃: about 27 mol/L). It folds into K.
- **Line kinds:** **amount-independent plateau** (NEW: more solid, the same pressure); **constant folded into K**.
- **Vastu-kosh:** a closed kiln vessel with chips and a gauge; Ni and Ni(CO)₄ (the Mond process, generic); a density calculation panel.
- **Code computes:** p(CO₂) plateaus; solid "concentrations" from density; **Problem 6.6: x = 0.3325 bar** (computed).
- **Book slip:** "**4x² = 1.44 – x**" should be **1.44 − 3x** (the next line is right).

### 6.6 Applications: extent, direction (Q), calculating concentrations
- **Book content:**
  - **Features of K:** valid only at equilibrium; independent of initial amounts; depends on T; the reverse is the inverse; scaling.
  - **Extent (Fig 6.6):**
    - Kc > 10³, products dominate (H₂ + O₂ at 500 K: 2.4 × 10⁴⁷; H₂ + Cl₂: 4.0 × 10³¹; H₂ + Br₂: 5.4 × 10¹⁸);
    - Kc < 10⁻³, reactants dominate (H₂O decomposition: 4.1 × 10⁻⁴⁸; N₂ + O₂ ⇌ 2NO at 298 K: 4.8 × 10⁻³¹);
    - in between, both appreciable (H₂ + I₂ ⇌ 2HI: 57.0 at 700 K; N₂O₄ ⇌ 2NO₂: 4.64 × 10⁻³ at 25°C).
  - **Direction:** Qc; Qc < Kc goes forward, Qc > Kc reverse (H₂/I₂ example: Qc = 8.0 against 57.0, forward).
  - **Problem 6.7:** Qc = 1 > 2 × 10⁻³, so reverse.
  - **Steps for calculations:** "**three steps**", then five are listed.
  - **Problem 6.8:** 13.8 g N₂O₄ in 1 L at 400 K, total 9.15 bar: **Kp = 85.87, Kc = 2.6**.
  - **Problem 6.9:** 3.00 mol PCl₅ at 380 K, Kc = 1.80: **[PCl₅] = 1.41, [PCl₃] = [Cl₂] = 1.59 M**.
- **How a golden film shows it:**
  - **The K ruler (golden; Fig 6.6 as a log scale):** a horizontal log axis from 10⁻⁵⁰ to 10⁵⁰. Each reaction placed by its K (from the book's values). The middle band (10⁻³ to 10³) is shaded "dono maujood"; the right end "lagbhag poora", the left "lagbhag shuru hi nahi". **Sourced K values**, computed positions.
  - **Q against K as a balance (golden):** a beam balance with Q on one pan and K fixed on the other. If Q < K, the beam tilts and the reaction "flows" forward (an arrow), Q rising until the beam levels. The H₂/I₂ example (Q = 8 to 57) animated with concentrations updating (computed by solving the new equilibrium).
  - **Problem 6.8, step by step:** the N₂O₄ moles become an initial pressure (4.98 bar); the ICE table in pressures; the total pressure gives x; Kp; Kc. Each step checked by code.
- **Line kinds:**
  - **K log ruler** (NEW: reactions placed by K magnitude);
  - **Q–K balance** (NEW: a beam tipping until Q = K);
  - **multi-step solution with checks**.
- **Vastu-kosh:** log ruler; beam balance; ICE tables; pressure gauges.
- **Code computes:**
  - Qc; direction;
  - new equilibria after disturbance (a numeric solver);
  - **Problem 6.8: Kp = 85.87, Kc = 2.586**;
  - **Problem 6.9: x = 1.592** (computed).
- **Book slips:**
  - **"The following three steps" is followed by five.**
  - "**equilbrium**", "**concentartion**".
  - **Kc for H₂ + I₂ is 57.0 at 700 K here and 54.8 at 700 K in Exercise 6.15.** Two values for the same reaction and temperature; a consistency log.
- **Trap:** **a big K says nothing about speed** (the book says it: K does not give the rate). H₂ + O₂ has K = 10⁴⁷ yet sits unreacted for years (link to Unit 5's "spontaneous ≠ fast").

### 6.7 K, Q and ∆G
- **Book content:**
  - ∆G = ∆G⦵ + RT ln Q; at equilibrium ∆G = 0 and Q = K, so ∆G⦵ = −RT ln K and K = e^(−∆G⦵/RT).
  - ∆G⦵ < 0 means K > 1; ∆G⦵ > 0 means K < 1.
  - **Problem 6.10:** glucose phosphorylation, ∆G⦵ = 13.8 kJ/mol: **Kc = 3.81 × 10⁻³**.
  - **Problem 6.11:** sucrose hydrolysis, Kc = 2 × 10¹³ at 300 K: **∆G⦵ = −7.64 × 10⁴ J/mol**.
- **How a golden film shows it:** **reuse Unit 5's G valley and log ladder**, now linked to Q. The ball's position on the valley is Q; its slope is ∆G; the bottom is K. A biological example (glycolysis' first step; sucrose digestion) as context (extra, neutral).
- **Line kinds:** G valley with a Q marker (reused); log ladder (reused).
- **Code computes:** **Problem 6.10: 3.81 × 10⁻³**; **Problem 6.11: −76,389 J/mol** (computed).
- **Trap:** **∆G⦵ fixes K; ∆G (at a given Q) decides the direction now.** The book's bullets mix "∆G" and "∆G⦵" (garbled in reading).

### 6.8 Factors affecting equilibria (Le Chatelier)
- **Book content:**
  - Le Chatelier's principle (a change makes the system counteract it).
  - **Concentration:**
    - adding H₂ shifts H₂ + I₂ ⇌ 2HI forward (Fig 6.8; Qc < Kc);
    - removing a product drives the reaction (liquefied NH₃; CO₂ out of a lime kiln).
    - **Demo:** Fe³⁺ + SCN⁻ ⇌ [Fe(SCN)]²⁺ (deep red); oxalic acid removes Fe³⁺ and HgCl₂ removes SCN⁻ (the colour fades); more KSCN deepens it.
  - **Pressure:**
    - **CO + 3H₂ ⇌ CH₄ + H₂O** (4 mol gas → 2): halving the volume shifts it forward (Qc < Kc by a factor of 4);
    - C(s) + CO₂ ⇌ 2CO goes backward under pressure.
  - **Inert gas at constant volume:** no change.
  - **Temperature:**
    - K changes; exothermic means K falls with T; endothermic means K rises;
    - N₂ + 3H₂ ⇌ 2NH₃, **∆H = −92.38 kJ/mol** (low T favours NH₃ but is slow, so a catalyst);
    - **2NO₂ ⇌ N₂O₄** (∆H = −57.2): the cold tube goes pale and the hot tube browner;
    - **"[Co(H₂O)₆]³⁺ + 4Cl⁻ ⇌ [CoCl₄]²⁻ + 6H₂O"**: pink ⇌ blue, endothermic.
  - **Catalyst:**
    - faster both ways, the same equilibrium; lowers Ea equally;
    - the contact process (2SO₂ + O₂ ⇌ 2SO₃, Kc = 1.7 × 10²⁶, slow without Pt or V₂O₅);
    - Haber's iron catalyst; **optimum about 500°C and 200 atm**;
    - "**annual world production of ammonia is about hundred million tones**".
- **How a golden film shows it:**
  - **Le Chatelier as a disturbed balance (golden, computed):**
    - the system's concentrations at equilibrium as bars;
    - a disturbance (add H₂) spikes one bar;
    - then all bars relax to a new equilibrium: H₂ partly consumed (still higher than before), HI higher, I₂ lower;
    - the new values computed by solving K again, so "minimise the change" is shown as numbers, not just words (Fig 6.8 alive).
  - **The thiocyanate colours (golden, real chemistry):** a test-tube row: the deep red equilibrium; adding KSCN (redder); adding oxalic acid (paler; Fe³⁺ locked in a complex); adding HgCl₂ (paler; SCN⁻ locked). Real licensed footage or an accurate colour animation, with the colour intensity computed from [Fe(SCN)]²⁺ by Beer's law (extra).
  - **Pressure in a piston:** CO + 3H₂ ⇌ CH₄ + H₂O. Squeeze to half volume: the particle count drops as molecules combine (4 → 2), reducing the pressure rise. Qc computed as Kc/4 at the instant of squeezing, then relaxing.
  - **Inert gas:** argon pumped into a rigid box; the partial pressures of the reactants unchanged; nothing shifts. (Extra: at constant **pressure**, adding inert gas dilutes and shifts toward more moles; the book omits this case. Note on the review page.)
  - **The NO₂/N₂O₄ tubes (golden, a classic):** two sealed tubes of equal brown; one into ice (pales) and one into hot water (darkens). The colour from computed [NO₂] at each T (sourced ∆H and K).
  - **The cobalt chloride colour change:** pink in cold, blue in warm (the endothermic direction). **Use the correct formula (Co²⁺; see errors).**
  - **Haber's compromise (golden):** a yield-against-temperature curve at several pressures (computed from sourced K(T)) alongside a rate curve. The sweet spot is shaded at about 400–500°C and 150–300 bar. "Kam taapmaan zyada paidawar, par dheema; isliye utprerak aur madhyam taapmaan."
  - **The catalyst on an energy diagram:** the hill lowered for both directions equally; the equilibrium levels (reactants and products) unchanged.
- **Line kinds:**
  - **disturb and relax** (NEW: bars spike and settle to the computed new equilibrium);
  - **colour as concentration** (NEW: colour intensity computed from concentration);
  - **piston squeeze with particle count**;
  - **inert-gas test**;
  - **hot and cold tubes**;
  - **compromise curves** (NEW: yield and rate against T and p, with the industrial sweet spot);
  - **lowered hill, unchanged levels** (catalyst).
- **Vastu-kosh:**
  - concentration bars;
  - test tubes with thiocyanate colours;
  - piston with molecules;
  - rigid box with argon;
  - NO₂ tubes in ice and hot water;
  - cobalt-chloride tubes;
  - Haber plant schematic (generic);
  - yield and rate graphs;
  - energy diagram with and without a catalyst.
- **Code computes:**
  - new equilibria after each disturbance (a numeric solver);
  - Qc after compression;
  - colour intensities (Beer's law with illustrative ε);
  - K(T) via the van 't Hoff equation from sourced ∆H (extra);
  - yield curves.
- **Book errors and outdated figures:**
  1. **"[Co(H₂O)₆]³⁺ (pink) + 4Cl⁻ ⇌ [CoCl₄]²⁻ (blue)" has the wrong charge.** The pink aqua complex is **[Co(H₂O)₆]²⁺** (cobalt(II)), as is [CoCl₄]²⁻.
     - **The equation as printed does not balance in charge** (+3 − 4 = −1 against −2); **a charge-balance check catches it automatically.**
     - The book also labels a species "colourless" between pink and blue (garbled; the water is colourless).
  2. **∆H for N₂ + 3H₂ ⇌ 2NH₃ is −92.38 kJ/mol here and −91.8 kJ/mol in Unit 5.** A consistency log.
  3. **"Annual world production of ammonia is about hundred million tones" is outdated** (current production is well above 150 Mt; check the latest USGS or IFA figure). Also "**tones**" for tonnes.
  4. **"500°C and 200 atm" as the optimum** is the classic textbook figure; modern plants run at about 400–450°C and 100–250 bar (extra; sourced before stating). The film says "lagbhag".
  5. "**freesing**" for freezing; "**thiocynate**" for thiocyanate.
- **Traps:**
  - **Only temperature changes K**; concentration and pressure change Q.
  - **A catalyst doesn't shift equilibrium**; it only speeds the approach.
  - **The added-H₂ case:** the new [H₂] is higher than the original but lower than right after the addition (the book says so; the bars show it).

### 6.9–6.10 Ionic equilibrium; acids, bases and salts; Arrhenius, Brønsted–Lowry, Lewis
- **Book content:**
  - Faraday's electrolytes and non-electrolytes; strong (NaCl ~100%) against weak (acetic acid <5%).
  - Gastric HCl "**1.2–1.5 L/day**"; vinegar; citric, ascorbic and tartaric acids; litmus; bases taste bitter and feel soapy; washing soda.
  - **NaCl dissolving:** water's dielectric constant of 80 weakens the attraction; hydration (Fig 6.10).
  - Dissociation against ionisation (used interchangeably).
  - **Hydronium:** a bare proton (~10⁻¹⁵ m) binds water to give H₃O⁺, which is further hydrated (H₅O₂⁺, H₇O₃⁺, H₉O₄⁺); likewise OH⁻.
  - **Arrhenius:** H⁺ and OH⁻ givers; limited to water; can't explain NH₃.
  - **Brønsted–Lowry:** proton donors and acceptors; conjugate pairs (NH₃/NH₄⁺, H₂O/OH⁻; HCl/Cl⁻, H₃O⁺/H₂O); water amphoteric.
  - **Problems 6.12–6.14:** conjugate bases and acids; the table for H₂O, HCO₃⁻, HSO₄⁻, NH₃.
  - **Lewis (1923):** electron-pair acceptor and donor; BF₃ + :NH₃; AlCl₃, Co³⁺, Mg²⁺ as acids; H₂O, NH₃, OH⁻ as bases.
  - **Problem 6.15:** OH⁻ and F⁻ are bases; H⁺ and BCl₃ are acids.
  - **Boxes:**
    - **Faraday** (1791–1867): a bookbinder's apprentice; Davy's assistant; Director (1825); the first Fullerian Professor (1833); electrolysis laws (1834); "**declined all honours**", "**never had any assistant**".
    - **Arrhenius** (1859–1927): thesis 1884; Nobel 1903; the Arrhenius equation; "**the first to discuss the 'green house effect' calling by that name**".
- **How a golden film shows it:**
  - **Conductivity test:** a bulb circuit dipped into sugar water (dark), salt water (bright) and vinegar (dim). Ions shown moving (strong: many; weak: few). Computed bulb brightness from an illustrative conductivity.
  - **NaCl dissolving (Fig 6.10 in 3D):** water dipoles orienting around Na⁺ (oxygen inward) and Cl⁻ (hydrogens inward); the lattice coming apart; the dielectric constant shown as the attraction arrow shrinking by 80× (computed Coulomb force ratio).
  - **The proton never alone:** H⁺ shown as a tiny dot instantly grabbed by water into H₃O⁺, then wrapped by more water (H₉O₄⁺). "H⁺ likhte hain, matlab H₃O⁺."
  - **Three definitions as nested circles:** Arrhenius inside Brønsted–Lowry inside Lewis (each wider; Venn from Biology 4). Examples placed in each region (HCl in all; NH₃ in BL and Lewis; BF₃ only Lewis).
  - **Conjugate pairs as one-proton steps:** a ladder where each acid sits one H⁺ above its conjugate base (H₃O⁺/H₂O/OH⁻; H₂CO₃/HCO₃⁻/CO₃²⁻; NH₄⁺/NH₃/NH₂⁻). Moving down a rung removes one proton. The amphoteric species sit on middle rungs.
  - **The Lewis arrow:** NH₃'s lone pair (from Chemistry 4's Lewis structures) flowing into BF₃'s empty orbital; a curved electron-pair arrow; the adduct forming (3D, RDKit).
- **Line kinds:**
  - **conductivity bulb test**;
  - **3D hydration shells** (from Chemistry 4);
  - **nested definitions** (Venn);
  - **one-proton ladder** (NEW: conjugate pairs as rungs);
  - **electron-pair arrow** (NEW: Lewis acid-base with a curved arrow).
- **Vastu-kosh:**
  - bulb circuit with beakers;
  - NaCl lattice and water molecules;
  - H₃O⁺ and its hydrates;
  - Venn circles;
  - proton ladder;
  - BF₃ and NH₃ 3D models;
  - litmus paper; fruits (lemon, orange, tamarind); vinegar; washing soda.
- **Code computes:** Coulomb reduction by εr = 80; conjugate pairs by proton arithmetic (formula ± H, charge ± 1; a code rule that checks Problems 6.12–6.14 and Exercises 6.35–6.39).
- **Book errors and claims to check:**
  1. **"Faraday … never had any assistant" is false.** Charles Anderson was his laboratory assistant for decades (extra; to be sourced, e.g. Royal Institution history).
  2. **"He declined all honours"** overstates it. He declined a knighthood and the presidency of the Royal Society but accepted many scientific honours (e.g. Royal Society medals; to be sourced).
  3. **"Arrhenius … the first to discuss the greenhouse effect calling by that name"** is disputed. Arrhenius quantified CO₂ warming (1896); the term "greenhouse" is usually credited to Nils Ekholm (1901). Check before stating.
  4. **"Hydrochloric acid … secreted … 1.2–1.5 L/day"** confuses gastric **juice** volume with HCl. The stomach secretes about 1.5–2 L of gastric juice a day, of which HCl is a component (extra, sourced).
  5. "**Flouride**", "**hyrdoiodic**", "**Bronsted**/**Brönsted**" spelled two ways; "conjugate base ions ClO₄⁻, **Cl**" (the charge is lost).
- **Traps:**
  - **NH₄OH isn't a real discrete molecule** (aqueous NH₃; extra caution). The book uses "NH₄OH" throughout; the film says "jaliya NH₃ (NH₄OH likha jaata hai)".
  - **"Strong acid" means completely ionised, not "concentrated".**

### 6.11 Ionisation of acids and bases: Kw, pH, Ka, Kb, polyprotic acids, acid strength, common ion, hydrolysis
- **Book content:**
  - **Strength by proton-donating tendency:**
    - strong acids (HClO₄, HCl, HBr, HI, HNO₃, H₂SO₄) have very weak conjugate bases;
    - "**weak acids have very strong conjugate bases**", e.g. NH₂⁻, O²⁻, H⁻;
    - indicators (phenolphthalein, bromothymol blue) are weak acids with two colours.
  - **Kw:** 2H₂O ⇌ H₃O⁺ + OH⁻; Kw = [H⁺][OH⁻] = 1.0 × 10⁻¹⁴ at 298 K; [H₂O] = 55.55 M; about 2 in 10⁹ molecules ionised.
  - **pH:**
    - pH = −log a(H⁺) (≈ [H⁺] in dilute solutions); pH + pOH = 14;
    - "**although Kw may change with temperature the variations in pH with temperature are so small that we often ignore it**";
    - pH paper (±0.5); pH meter (0.001).
    - **Table 6.5 (common liquids):** saturated NaOH ~15 … gastric juice ~1.2 … concentrated HCl ~−1.0.
  - **Problem 6.16:** soft drink [H⁺] = 3.8 × 10⁻³, so **pH 2.42**.
  - **Problem 6.17:** 10⁻⁸ M HCl gives **pH 6.98** (water's own H⁺ counts).
  - **Ka:**
    - Ka = cα²/(1 − α);
    - **Table 6.6:** HF **3.5 × 10⁻⁴**, HNO₂ 4.5 × 10⁻⁴, HCOOH 1.8 × 10⁻⁴, niacin 1.5 × 10⁻⁵, acetic **1.74 × 10⁻⁵**, benzoic 6.5 × 10⁻⁵, **HOCl 3.0 × 10⁻⁸**, **HCN 4.9 × 10⁻¹⁰**, **phenol 1.3 × 10⁻¹⁰**;
    - pKa; a seven-step method.
  - **Problem 6.18:** HF (**Ka 3.2 × 10⁻⁴**), 0.02 M: α = 0.12 ("**roots +0.12 and −0.12**"), pH 2.62.
  - **Problem 6.19:** pH 4.50 of 0.1 M HA gives **Ka = 1.0 × 10⁻⁸, pKa = 8**.
  - **Problem 6.20:** **HOCl, "Ka = 2.5 × 10⁻⁵"**, 0.08 M: **pH 2.85, 1.76%** dissociated.
  - **Kb:**
    - **Table 6.7:** dimethylamine 5.4 × 10⁻⁴, triethylamine 6.45 × 10⁻⁵, NH₃ 1.77 × 10⁻⁵, quinine 1.10 × 10⁻⁶, pyridine 1.77 × 10⁻⁹, aniline 4.27 × 10⁻¹⁰, urea 1.3 × 10⁻¹⁴;
    - amines (methylamine, codeine, quinine, nicotine) are weak bases.
  - **Problem 6.21:** 0.004 M hydrazine at pH 9.7: "**[H⁺] = antilog(−9.7) = 1.67 × 10⁻¹⁰**", [OH⁻] = 5.98 × 10⁻⁵, **Kb = 8.96 × 10⁻⁷, pKb = 6.04**.
  - **Problem 6.22:** 0.2 M NH₄Cl + 0.1 M NH₃ (pKb 4.75): **pH 8.95**.
  - **Ka × Kb = Kw** (NH₄⁺ 5.6 × 10⁻¹⁰ × NH₃ 1.8 × 10⁻⁵); K_net = K₁K₂; pKa + pKb = 14.
  - **Problem 6.23:** 0.05 M NH₃: α = 0.018, **pH 10.97**, Ka(NH₄⁺) = **5.64 × 10⁻¹⁰**.
  - **Polyprotic acids:** Ka₁ > Ka₂ > Ka₃ (removing H⁺ from an anion is harder); Table 6.8 (image); "**H₂A being a strong acid**, the primary reaction …".
  - **Acid strength:**
    - down a group, bond strength decides (HF << HCl << HBr << HI; H₂S > H₂O);
    - across a period, polarity decides (CH₄ < NH₃ < H₂O < HF).
  - **Common ion:** 0.05 M acetate + 0.05 M acetic acid gives **pH 4.74**.
  - **Problem 6.24:** 0.10 M NH₃ (pH 11.12); after half-neutralising with HCl, **pH 9.24**.
  - **Hydrolysis:**
    - cations of strong bases and anions of strong acids don't hydrolyse (pH 7);
    - CH₃COONa is basic; NH₄Cl is acidic;
    - CH₃COONH₄: **pH = 7 + ½(pKa − pKb)**, independent of concentration.
  - **Problem 6.25:** **pH 7.005**.
- **How a golden film shows it:**
  - **Water's own ions:** 555 million water molecules (a scaled picture: one litre has about 3.3 × 10²⁵) of which only about two in a billion carry an extra or missing proton at any instant (computed ratio, 1.8 × 10⁻⁹). Then the protons hop (the Grotthuss idea; extra, accurate).
  - **The pH ruler (golden):**
    - a vertical logarithmic ruler from −1 to 15 with real liquids placed by pH (Table 6.5's values, sourced): concentrated HCl, gastric juice, lemon, vinegar and soft drinks, tomato, black coffee, saliva, milk, blood, sea water, milk of magnesia, lime water, NaOH;
    - **each step down is ten times more H⁺**, shown by a stack of dots multiplying by 10 per step;
    - "Ek pH = das guna."
  - **pH paper and meter:** strips changing colour; a meter's reading. The book's activity (pH of juices and water samples) as "Khud karke dekho".
  - **The 10⁻⁸ M HCl surprise (golden):** naive pH = 8 (basic!) is impossible for an acid. Water's own 10⁻⁷ M H⁺ must be added: the quadratic gives 6.98. A misconception trap turned into a lesson (computed).
  - **Weak acid ionisation as a small fraction:** 1000 HF molecules in 0.02 M solution; about 119 ionise (α = 0.119, computed); the rest stay intact. Then dilute and α rises (Ostwald dilution, extra).
  - **Ka ladder:** acids placed on a log scale by Ka (Table 6.6); conjugate bases placed opposite by Kb = Kw/Ka (a mirror scale). Strong acid means a weak conjugate base, seen as mirrored positions.
  - **Acid strength trends:** H–X bonds lengthening down the group (HF to HI; bond enthalpies from Chemistry 5's Table 5.3) against polarity rising across a period (electronegativity colours; from Chemistry 3).
  - **Common-ion effect:** acetic acid's ionisation shrinking when acetate is added (a computed α bar dropping from 1.9% to 0.036%).
  - **Hydrolysis by type:** three beakers (CH₃COONa basic, NH₄Cl acidic, NaCl neutral) with pH paper. The ion reacting with water shown for each.
- **Line kinds:**
  - **one-in-a-billion picture** (scaled counts);
  - **pH log ruler with real liquids** (NEW);
  - **naive answer against correct answer** (NEW: an impossible result exposed and fixed);
  - **fraction ionised** (dot counts);
  - **mirror log scales** (Ka ↔ Kb);
  - **trend arrows on the periodic table**;
  - **common-ion shrinking bar**;
  - **three-beaker hydrolysis**.
- **Vastu-kosh:**
  - water molecules with H₃O⁺ and OH⁻;
  - pH ruler with liquid icons (lemon, coffee, milk, blood drop (non-graphic), sea, soap);
  - pH paper; pH meter;
  - HF, HCl, HBr, HI bars;
  - Ka/Kb mirror scales;
  - beakers with indicators.
- **Code computes:** all pH, α, Ka and Kb calculations (an exact-quadratic and approximation solver with an "approximation valid?" check, e.g. α < 5%).
- **Book errors (recomputed):**
  1. **Problem 6.21's arithmetic is wrong.** antilog(−9.7) = 10^(−9.7) = **2.0 × 10⁻¹⁰**, not 1.67 × 10⁻¹⁰. So [OH⁻] = **5.0 × 10⁻⁵**, **Kb = 6.3 × 10⁻⁷**, **pKb = 6.20** (computed), not 8.96 × 10⁻⁷ and 6.04.
  2. **Problem 6.18's roots are +0.119 and −0.135**, not "+0.12 and −0.12" (the quadratic's roots aren't symmetric). The accepted answer (0.12) stands.
  3. **Three different Ka values for HF in one unit:** 3.5 × 10⁻⁴ (Table 6.6), 3.2 × 10⁻⁴ (Problem 6.18), **6.8 × 10⁻⁴** (Exercise 6.43).
  4. **Two values for HCN differing tenfold:** 4.9 × 10⁻¹⁰ (Table 6.6) against **4.8 × 10⁻⁹** (Exercise 6.43).
  5. **Two values for phenol:** 1.3 × 10⁻¹⁰ (Table 6.6) against 1.0 × 10⁻¹⁰ (Exercise 6.44).
  6. **Two values for acetic acid:** 1.74 × 10⁻⁵ against 1.8 × 10⁻⁵ (its pKa is quoted as 4.74, 4.75 and 4.76).
  7. **HOCl: Table 6.6 gives Ka = 3.0 × 10⁻⁸ but Problem 6.20 uses 2.5 × 10⁻⁵**, a thousandfold discrepancy. The real Ka of HOCl is about 3 × 10⁻⁸ (the table is right). The problem's numbers describe a different, much stronger acid. The film must not present Problem 6.20 as "hypochlorous acid's" real pH.
  8. **"The variations in pH with temperature are so small that we often ignore it"** is contradicted by the book's own **Exercise 6.65**: at 310 K, Kw = 2.7 × 10⁻¹⁴, so **neutral pH = 6.78** (computed), a 0.22 shift for only 12 K. At 100°C neutral water is about pH 6.1 (extra, sourced). Say "neutral pH bhi taapmaan se badalta hai".
  9. **"Weak acids have very strong conjugate bases"** over-generalises. Acetate and fluoride are weak bases. Only the conjugates of **extremely** weak acids (NH₃, OH⁻, H₂) are very strong bases (NH₂⁻, O²⁻, H⁻, the book's examples). Say "jitna kamzor acid, utna majboot conjugate base (tulnaatmak)".
  10. **"H₂A being a strong acid, the primary reaction involves the dissociation of H₂A"** in a passage about weak polyprotic acids (H₂CO₃). The intended meaning is "stronger than HA⁻".
  11. **"pKa value for ammonia is 9.25"** should be the pKa of **NH₄⁺** (the conjugate acid of ammonia); "s9.25" is a typo.
- **Traps:**
  - **pH can be below 0 or above 14** (Table 6.5 shows −1.0 and 15). It surprises learners.
  - **Kw is 10⁻¹⁴ only at 298 K.**
  - **The 5% rule for dropping x** must be checked, not assumed.

### 6.12 Buffer solutions
- **Book content:**
  - Buffers resist pH change on dilution or on small additions of acid or base (blood, urine, cosmetics).
  - Acetic acid/acetate around **pH 4.75**; NH₄Cl/NH₄OH around **9.25**.
  - **Henderson–Hasselbalch:** pH = pKa + log([salt]/[acid]); for basic buffers, pOH = pKb + log([BH⁺]/[B]), or pH = pKa(BH⁺) + log([B]/[BH⁺]).
  - Equal concentrations give pH = pKa; dilution doesn't change pH (the ratio is unchanged).
- **How a golden film shows it:**
  - **The buffer as a shock absorber (golden, computed):**
    - two beakers (pure water and an acetate buffer) each get 1 mL of 0.1 M HCl;
    - the water's pH plunges from 7 to about 3; the buffer's barely moves (about 4.76 to 4.75, computed);
    - in the buffer, H⁺ is caught by acetate, shown as molecules.
  - **Blood's bicarbonate buffer** (extra, sourced): why blood stays near 7.4.
  - **Designing a buffer:** a slider for the salt-to-acid ratio, with the pH following the HH equation, and an acid chosen with its pKa near the target.
- **Line kinds:**
  - **shock-absorber comparison** (NEW: the same addition, two beakers, computed pH);
  - **ratio slider** (HH equation);
  - **molecule capture** (H⁺ grabbed by A⁻).
- **Vastu-kosh:** two beakers with pH meters; molecules; a ratio slider; a blood vessel (non-graphic).
- **Code computes:** buffer pH before and after additions (exact equilibrium, not just HH); buffer capacity (extra).
- **Book slips:**
  - Equations (6.39)–(6.40) are images; the text reads "Rearranging the expression we have, [blank]".
  - The acid buffer's pH is quoted as **4.75 and 4.76**.
  - "You will learn more about buffer solutions in higher classes."
- **Trap:** **dilution doesn't change the pH** in the HH approximation, but very large dilution eventually does (extra).

### 6.13 Solubility equilibria (Ksp)
- **Book content:**
  - Solubility depends on lattice enthalpy against solvation enthalpy.
  - "**As a general rule, for a salt to be able to dissolve … its solvation enthalpy must be greater than its lattice enthalpy**".
  - Categories: soluble (above 0.1 M), slightly soluble (0.01–0.1 M), sparingly soluble (below 0.01 M); "**lithium fluoride … have so little solubility that they are commonly termed as insoluble**".
  - **Ksp:**
    - BaSO₄: 1.1 × 10⁻¹⁰, so S = 1.05 × 10⁻⁵ M;
    - Zr₃(PO₄)₄: Ksp = 6912 S⁷;
    - general Ksp = xˣyʸS^(x+y);
    - Q against Ksp for precipitation.
  - **Problem 6.26:** A₂X₃, Ksp = 1.1 × 10⁻²³: 108S⁵, so **S = 1.0 × 10⁻⁵**.
  - **Problem 6.27:** Ni(OH)₂ (2.0 × 10⁻¹⁵) against AgCN (6 × 10⁻¹⁷): S₁ = 7.8 × 10⁻⁹, "**S₂ = 0.58 × 10⁻⁴**", so Ni(OH)₂ is more soluble.
  - **Common ion:**
    - HCl gas precipitates very pure NaCl from brine;
    - gravimetric analysis (AgCl, Fe(OH)₃, BaSO₄).
  - **Problem 6.28:** Ni(OH)₂ in 0.10 M NaOH: **S = 2.0 × 10⁻¹³ M**.
  - **pH effect:** salts of weak acids (phosphates) dissolve more at lower pH: S = {Ksp([H⁺] + Ka)/Ka}^½.
- **How a golden film shows it:**
  - **Saturated solution at the molecular level:** BaSO₄ crystal faces with ions leaving and returning at equal rates (the same two-way traffic as §6.1). The ion counts in solution match Ksp (computed for a scaled volume).
  - **Q against Ksp precipitation (golden):** mixing two solutions; the Q bar rises past the Ksp line and **cloudiness appears** (precipitate) until Q falls back to Ksp. Below the line it stays clear (Exercise 6.69: copper iodate stays clear, computed).
  - **The common-ion squeeze:** a saturated brine; bubbling HCl gas makes the Cl⁻ bar rise and NaCl crystals rain out (the book's purification example). Then Ni(OH)₂'s solubility collapsing from 7.9 × 10⁻⁶ M (pure water) to 2.0 × 10⁻¹³ M in 0.10 M NaOH, a ten-million-fold drop (computed).
  - **Solubility rising in acid:** a phosphate or benzoate salt in a buffer series; the solubility bar climbing as the pH falls (Exercise 6.70: 3.3× more soluble at pH 3.19, computed).
- **Line kinds:**
  - **Q crosses Ksp, cloud appears** (NEW: precipitation threshold made visible);
  - **common-ion squeeze**;
  - **solubility against pH**;
  - two-way traffic at a crystal (reused).
- **Vastu-kosh:** BaSO₄ crystal with ions; mixing beakers with a precipitate cloud; brine with HCl bubbles and NaCl crystals; a solubility-pH curve.
- **Code computes:**
  - S from Ksp for any formula (xˣyʸ);
  - Q against Ksp;
  - common-ion solubility (exact);
  - the pH-dependent solubility formula;
  - Exercises 6.67–6.73 once Table 6.9 is read.
- **Book errors (recomputed):**
  1. **Problem 6.27: for Ni(OH)₂, 4S³ = 2.0 × 10⁻¹⁵, so S = 7.9 × 10⁻⁶ M, not 0.58 × 10⁻⁴** (computed; off by a factor of about 7). The conclusion (Ni(OH)₂ more soluble than AgCN, S = 7.7 × 10⁻⁹) still holds. "6 × **0**–17" for 6 × 10⁻¹⁷ is a typo.
  2. **"Lithium fluoride … commonly termed insoluble"** contradicts the book's own categories. LiF dissolves to about **0.05 M** (about 1.3 g/L; computed from a sourced solubility), which is "**slightly soluble**" (0.01–0.1 M) in the book's scheme.
  3. **"Solvation enthalpy must be greater than lattice enthalpy" for dissolving** contradicts **Unit 5's own NaCl numbers** (lattice +788, hydration −784, so ∆_solH = +4 kJ/mol), yet NaCl dissolves readily. **Entropy** drives it (Unit 5's ∆G = ∆H − T∆S). A cross-unit contradiction; the film says "ghulna ∆G par nirbhar hai, sirf ∆H par nahi".
- **Traps:**
  - **Comparing solubilities by Ksp alone fails when the formulas differ** (Problem 6.27 does it correctly by computing S).
  - **For NaCl, activities replace concentrations** (the book notes it).

### Summary and exercises
- **Summary:** "Catalyst does not **effect**" (affect).
- **Exercises recomputed (selection; all are code-solvable):**
  - 6.2: **Kc = 12.2**.
  - 6.3: **Kp = 0.267 bar** (2.67 × 10⁴ Pa).
  - 6.5: **(i) 4.33 × 10⁻⁴; (ii) 1.87**.
  - 6.6: 1/(6.3 × 10¹⁴) = **1.59 × 10⁻¹⁵**.
  - 6.10: **Kc = 7.48 × 10¹¹**.
  - 6.11: **Kp = 4.0**.
  - 6.12: **Qc = 2379 > 170, so it shifts backward**.
  - 6.14: **0.444**.
  - 6.15: **[H₂] = [I₂] = 0.068 M**.
  - 6.16: **[ICl] = 0.446, [I₂] = [Cl₂] = 0.167 M**.
  - 6.17: **p(C₂H₆) = 3.62 atm**.
  - 6.18: **Kc = 3.92**; (iii) Qc = 0.204, **not at equilibrium**.
  - 6.19: **0.0204 M** each.
  - 6.20: **p(CO) = 1.74, p(CO₂) = 0.46 atm** (once the lost "p(CO₂) = 0.80" label is restored).
  - 6.21: Qc = 0.0104 < 0.061, **forward**.
  - 6.22: **[BrCl] = 2.7 × 10⁻⁴ M**.
  - 6.23: **Kp = 14.1 atm, Kc = 0.153**.
  - 6.24: ∆G⦵ = **−35 kJ/mol**; **K = 1.37 × 10⁶**. The ∆_fG(NO₂) given here is 52.0, against 51.3 in standard tables.
  - 6.27: **p(H₂) = p(Br₂) = 0.0249 bar**; HBr ≈ 9.95 bar.
  - 6.31: **p(H₂) = 3.04 bar**.
  - 6.33: **[O₃] = 2.86 × 10⁻²⁸ M**.
  - 6.34: **[CH₄] = 0.0585 M**.
  - 6.35: "**CO**" should read **CO₃²⁻** (reading).
  - 6.43: uses Ka values that clash with Table 6.6 (HF 6.8 × 10⁻⁴; HCN 4.8 × 10⁻⁹).
  - 6.65: **neutral pH = 6.78 at 310 K** (the text's pH 7 is for 298 K, so there is no contradiction).
  - 6.67 and 6.73: **need Table 6.9 (an image), unreadable in the text**, so a reading gap.
  - 6.68: **ratio 92**.
  - 6.69: Q = 1 × 10⁻⁹ < 7.4 × 10⁻⁸, **no precipitate**.
  - 6.70: **3.32×**.
  - 6.72: **2.43 L**.
  - **Games:**
    - ICE-table builder;
    - Q-against-K predictor;
    - Le Chatelier "which way?" cards;
    - pH ruler placing;
    - buffer designer;
    - precipitation predictor.

## Predicted faults and their checks

| Fault | Check |
|---|---|
| **Equation direction reversed by raw reading** (PCl₅, NOCl, methanation) | **Use layout or image for equations; a direction-consistency check** (stated K, ∆n in the solution and the expression must agree) |
| Missing charges and superscripts (CO for CO₃²⁻; Cl for Cl⁻) | Charge balance on equations; conjugate-pair arithmetic; a formula grammar |
| A charge error in the book ([Co(H₂O)₆]³⁺ with [CoCl₄]²⁻) | **Charge balance check** |
| Book arithmetic errors (Problems 6.5, 6.21, 6.27) | **Recompute every problem** (equilibrium solver) |
| The same constant given different values (HF ×3, HCN ×2, acetic ×2, HI Kc ×2, ∆H of NH₃ ×2) | A **constants register**: one value per quantity per film, with its source; the book's variants logged |
| Problem data inconsistent with the chapter's own table (HOCl) | Problem data checked against the constants register |
| False general statements (pH independent of T; weak acids → very strong conjugate bases; LiF insoluble; solvation > lattice) | A qualifier check against the book's own exercises and earlier units |
| Equilibrium shown as static | A film-kit rule: equilibrium scenes always show two-way traffic |
| "Equal amounts at equilibrium" | A wording rule: "equal rates" |
| Approximations used where invalid | The solver checks the 5% rule and uses the exact root when it fails |
| Exercises needing image tables (Table 6.9) | Table reading from images; the counting rule flags exercises with missing data |

## Tools and BIE status
- **Equilibrium solver** (symbolic and numeric: ICE tables, Kp ↔ Kc, Q against K, Le Chatelier re-equilibration, weak acid and base pH with exact quadratics, buffers, hydrolysis, Ksp with common ions and pH): MISSING. sympy and scipy cover it; this is the single biggest code-for-AI win in chemistry so far (100 problems in one unit).
- **Charge- and atom-balance checker:** MISSING (the same as Unit 5's equation balancer, plus charges).
- **Constants register** (Ka, Kb, Ksp, K, ∆H with sources: CRC, NIST, IUPAC; licence to check): MISSING.
- **Rate-law ODE block** (concentration-time curves to equilibrium): MISSING (also for Class 12 kinetics).
- **Colour-from-concentration block** (Beer's law): MISSING.
- **Layout-mode or image equation reading:** MISSING. BIE's reading must avoid raw order for equations.

## New line kinds from this chapter
1. **Two-way traffic counter** (dynamic equilibrium).
2. **Tracer experiment** (radioactive sugar; deuterium scrambling).
3. **Kinetics-to-equilibrium curves** (rates meet where curves flatten).
4. **From both sides to one state.**
5. **Discover the law from data.**
6. **Equation card ↔ K meter.**
7. **Two currencies** (Kp ↔ Kc).
8. **ICE grid filling** with **root rejection**.
9. **Amount-independent plateau** (heterogeneous).
10. **K log ruler.**
11. **Q–K balance.**
12. **Disturb and relax** (Le Chatelier, computed).
13. **Colour as concentration.**
14. **Compromise curves** (Haber).
15. **Lowered hill, unchanged levels** (catalyst).
16. **Nested definitions** (acids and bases).
17. **One-proton ladder** (conjugate pairs).
18. **Electron-pair arrow** (Lewis).
19. **pH log ruler with real liquids.**
20. **Naive answer against correct answer** (10⁻⁸ M HCl).
21. **Mirror log scales** (Ka ↔ Kb).
22. **Shock-absorber comparison** (buffers).
23. **Q crosses Ksp, cloud appears.**
24. **Common-ion squeeze.**

Families:
- 10, 19 and 21 join the **log-scale** idea from Unit 5 (∆G ladder): "**Ank aur sateekta**" needs a **log-scale block** used across pH, K, Ka, earthquakes and decibels (later).
- 1–4, 12 and 23 are in "**Asli niyam se chalti cheezein**" (kinetics models driving pictures).
- 5 joins "**Itihaas aur kahani**" (how a law was found).
- 20 joins "**Galat dhaarna todna**".
- 13 and 14 are new kinds of evidence (colour and industrial trade-offs).

## Ideas this chapter gave
- **Raw reading order can silently reverse chemistry.** It is the most dangerous reading defect found so far, because it creates *false book errors* and *wrong teaching* at once. BIE must read equations from layout or the page image and check the direction against K and ∆n.
- **An equilibrium solver is a must.** About 100 numerical items in one unit; at least 4 printed answers are wrong. Code solves them all exactly, checks approximations, and can generate unlimited practice with correct answers.
- **A constants register stops drift.** This unit alone gives HF three Ka values and HCN two (tenfold apart). Films must use one sourced value per quantity, and the review page lists the book's variants.
- **Cross-unit contradictions are real.** "Solvation must beat lattice" (Unit 6) against NaCl's +4 kJ/mol (Unit 5); "pH barely changes with T" against Exercise 6.65. BIE's khaka per chapter should be cross-checked against earlier chapters' facts automatically: a knowledge graph of claims.
- **Equilibrium must always look alive.** One film-kit rule (two-way traffic in every equilibrium scene) prevents the most common misconception.

All numbers above were recomputed in Python from the book's data. Outside facts marked "to be sourced" (Faraday's assistant, Ekholm 1901, ammonia production, gastric juice volume, LiF solubility, neutral pH at 100°C) are to be checked against references before any film uses them.
