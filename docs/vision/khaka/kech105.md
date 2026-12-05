# Khaka: Chemistry 11, Unit 5, Thermodynamics (kech105)

Read fully on 4 Dec 2026.
- 32 pages; 11 figures:
  - system and surroundings;
  - open, closed and isolated systems;
  - adiabatic and conducting walls;
  - pV work in one step, finite steps and reversibly (5.5a–c);
  - extensive and intensive (5.6);
  - bomb calorimeter (5.7);
  - constant-pressure calorimeter (5.8);
  - Born–Haber cycle (5.9);
  - enthalpy diagrams (5.10);
  - gas diffusion (5.11).
- 4 tables: 5.1 fusion and vaporisation enthalpies; 5.2 formation enthalpies; 5.3 mean bond enthalpies; 5.4 the ∆H and ∆S sign table.
- 14 problems; 22 exercises; an Einstein epigraph.

## Reading findings
- **The text layer is usable** (unlike Unit 4), but:
  - **Symbol-font operators are lost in equations:** "U  q  pex V" for ∆U = q − p_ex∆V; "w    pex dV" for w = −∫p_ex dV; "Stotal  Ssys  Ssurr  0" for ∆S_total = ∆S_sys + ∆S_surr > 0. ∆, −, =, > and ∫ all vanish.
  - The **standard-state symbol ⦵ is lost everywhere** ("adding the superscript  to the symbol ∆H").
  - **Equation arrows and pluses are lost:** "Fe2O3  s   3H2  g   2Fe  s   3H2O  l".
  - **The state symbol "l" is read as the digit "1":** "H2O(1)", "C2H5OH(1)", "Br2(1)".
  - **Subscripts are split onto separate lines:** "C (graphite) + O (g) → CO (g) / 2 / 2".
  - **Exercise 5.14's three equations are scrambled:** the CH₃OH reactant is attached to the wrong line, so the data reads as nonsense. A script built on this reading would solve the wrong problem.
  - **Tables 5.1 and 5.2 are empty** (images); **Table 5.3's triangular matrix is scrambled**; Table 5.4 is recoverable.
- **Typos that a naive formula parser would accept as real formulas:** "**CaCo3**" (it parses as calcium + **cobalt**) and "Ch4". A formula check must compare against the chemistry context (the reaction's elements, known compounds via RDKit or PubChem), not just grammar.
- So chemistry reading needs: formula-aware vision for equations, a state-symbol rule (l, s, g, aq), an equation balance check (atoms and charge), and table reading. **Balance-checking every equation read** catches lost coefficients (e.g. "½N2 + H2 = NH3", where the 3/2 was lost, fails the balance).

## What kind of chapter this is
**Energy bookkeeping for chemistry, then the arrow of change.**
- **First half (first law):** the system and its walls; U, q and w with the IUPAC signs; pV work; enthalpy; heat capacity; calorimetry; Hess's law and the family of enthalpies (formation, combustion, atomisation, bond, lattice, solution, dilution).
- **Second half (second and third laws):** spontaneity; entropy; Gibbs energy; ∆G and K.

The films must make **invisible energy flows visible**:
- arrows of heat and work crossing a boundary with signs;
- areas under pV curves;
- **enthalpy ladders** (Hess and Born–Haber) that close;
- molecules spreading (entropy as dispersal);
- a ∆H–T∆S balance that tips with temperature.

## Section by section

### 5.1 Thermodynamic terms
- **Book content:**
  - **System, surroundings, boundary;** universe = system + surroundings (practically, the nearby part).
  - **Open** (energy and matter cross), **closed** (only energy), **isolated** (neither; a thermos).
  - **State and state functions** (p, V, T, n), defined by bulk properties, not particle detail.
  - **Internal energy U** (the sum of all energies), changed by heat, work and matter.
  - **Adiabatic work:** **Joule's paddle and electrical-heater experiments (1840–50)**. The same work gives the same ∆T whatever the method, so U is a state function: ∆U = w_ad. **IUPAC sign:** w is positive when done *on* the system.
  - **State functions:** a temperature change of +10°C by any route; a pond's water from rain or a tubewell.
  - **Heat:** energy moving because of a temperature difference; q is positive when heat enters.
  - **The first law:** ∆U = q + w; the energy of an isolated system is constant. Only ∆U is measurable, not absolute U.
  - **Footnote:** the old sign convention (work by the system positive) "is still followed in physics books".
  - Problem 5.1: ∆U = w_ad (adiabatic); ∆U = −q (conducting); ∆U = q − w (closed).
- **How a golden film shows it:**
  - **Three boxes:** an open beaker (steam leaving, heat arrows crossing); a sealed copper vessel (heat arrows crossing, no molecules escaping); a thermos (nothing crossing). The boundary drawn as a glowing outline.
  - **Joule's two routes:** paddles churning water (a falling weight driving them) against an immersion heater given the same 1 kJ. The thermometers rise to the same TB, so "U depends only on the state". A historical scene (Joule, 1840s; a period-style drawing, no famous-person photo per the image rule).
  - **The sign convention as arrows:** energy entering the system (heat or work) gets a **+**; leaving gets a **−**. Then a callout box: "Physics ki kitaab mein W ka chinh ulta hai" with both conventions on one diagram (S-11, the cross-subject clash).
  - **State-function analogy:** two hikers reach the same summit by different trails. The height gained is the same (a state function); the distance walked differs (like q and w, path functions). Extra knowledge, classic, accurate.
  - **∆U = q + w as a bank account:** deposits (heat in, work on) and withdrawals; the balance changes by their sum.
- **Line kinds:**
  - **boundary crossings** (NEW: heat and work arrows with signs crossing a glowing boundary);
  - **two routes, same state** (Joule);
  - **sign convention diagram** with the cross-subject callout;
  - **path against state analogy**;
  - **energy ledger** (from Physics 5, here for U).
- **Vastu-kosh:**
  - beaker, sealed vessel, thermos;
  - boundary glow;
  - paddle apparatus with falling weight; immersion rod;
  - thermometers;
  - mountain with two trails;
  - ledger bars.
- **Code computes:** ∆U = q + w with signs (a sign checker); Problem 5.1 answers.
- **Traps:**
  - **The sign convention clashes with the Physics book** (the book admits it). One stated convention per film, plus the callout.
  - "Isolated" doesn't mean "closed".
  - q and w are not state functions, but their sum is.
  - The book's "**close** system" for "closed".

### 5.2 Applications: work, enthalpy, extensive and intensive, heat capacity, Cp − Cv
- **Book content:**
  - **pV work:** w = −p_ex∆V (compression gives positive w).
  - Stepwise pressure gives −Σp∆V; **reversible** (p_ex = p_in ± dp, infinitely slow) gives w_rev = −∫p dV.
  - **Isothermal reversible ideal gas:** w_rev = −2.303 nRT log(V_f/V_i). **Free expansion** into vacuum: w = 0, and Joule found q = 0, so ∆U = 0.
  - Isothermal irreversible: q = −w = p_ex(V_f − V_i). Adiabatic: ∆U = w_ad. Constant volume: ∆U = q_V.
  - **Problems 5.2–5.4:**
    - 2 L at 10 atm expands isothermally at 25°C to 10 L;
    - into vacuum: q = w = 0;
    - against 1 atm: q = −w = 8 L atm;
    - "**for 1 mol** conducted reversibly": q = −w = 2.303 × 1 × 0.08206 × 298 × log 5 = **39.37 L atm**.
  - **Enthalpy:** H = U + pV; q_p = ∆H; ∆H = ∆U + p∆V; ∆H = ∆U + ∆n_gRT.
  - **Problem 5.5:** water vaporisation, ∆H = 41 kJ/mol at 373 K, gives ∆U = 41 − 3.096 = **37.904 kJ/mol**.
  - **Extensive** (mass, V, U, H, C) against **intensive** (T, density, p); molar quantities are intensive. A partition halves V but keeps T.
  - **Heat capacity:** q = C∆T; molar and specific heat; q = c·m·∆T.
  - **Cp − Cv = R** for an ideal gas.
- **How a golden film shows it:**
  - **Work as area under the pV curve (golden, three panels, Fig 5.5 alive):**
    - one-step compression (a big rectangle);
    - three steps (a staircase);
    - reversible (the smooth curve, the smallest area for compression and the largest for expansion).
    - A piston and gas animation drives each, the area filling as it moves.
    - **Computed:** the areas for given numbers, so the film shows why reversible expansion gets the most work. This links to Physics 5 (work as area).
  - **Free expansion:** gas rushing into an empty half; no piston to push, so w = 0. The thermometer (ideal gas) doesn't change.
  - **Enthalpy as "U plus room-making":** at constant pressure, the reacting gas must push the atmosphere back (a piston lifting against the air). That push costs p∆V, so the heat measured is ∆U + p∆V = ∆H. Visual: a balloon on a reaction flask inflating.
  - **Water boiling:** ∆H = 41 kJ, of which about 3.1 kJ goes into pushing the air back (∆n_gRT) and 37.9 kJ into the molecules (∆U). A split energy bar.
  - **Extensive and intensive:** a tank of gas cut by a partition; the volume and mass meters halve; the thermometer and pressure gauge stay the same.
  - **Heat capacity:** the same heater warming a pot of water and a pot of oil; the oil heats faster (a smaller C). Sourced specific heats.
  - **Cp − Cv = R:** the same gas heated in a rigid box against a box with a piston. In the piston box part of the heat lifts the piston, so more heat is needed per degree: exactly R per mole more. Computed.
- **Line kinds:**
  - **area under pV curve** (NEW in chemistry; linked to Physics 5's Riemann sum);
  - **one step, steps, reversible** comparison;
  - **room-making work** (NEW: enthalpy as the cost of pushing the atmosphere);
  - **split energy bar** (∆H = ∆U + ∆n_gRT);
  - **partition test** (extensive against intensive);
  - **two containers, same heat** (Cp against Cv).
- **Vastu-kosh:**
  - piston and cylinder with gas particles;
  - pV graphs with areas;
  - a vacuum chamber;
  - a flask with a balloon;
  - boiling water;
  - a gas tank with a partition;
  - pots and heaters;
  - rigid and piston boxes.
- **Code computes:**
  - pV areas;
  - isothermal work;
  - ∆n_g from balanced equations (automatically from the equation);
  - ∆U ↔ ∆H;
  - heat q = mc∆T;
  - Cp − Cv.
- **Book errors:**
  - **Problem 5.4's data are inconsistent.** It says "1 mol", but 2 L at 10 atm and 298 K is **0.818 mol** (pV/RT, computed). With the stated p and V, w = −p₁V₁ ln 5 = **−32.19 L atm**; with "1 mol" the book gets 39.37. The film must use one consistent set; the review page notes it.
  - "V_f/V_s" for V_f/V_i (typo).
- **Traps:**
  - **The reversible expansion is an idealisation** (infinitely slow).
  - Compression work is positive in the chemistry convention.
  - ∆n_g counts only gases.
  - **"Solids and liquids do not change volume significantly"** is why ∆H ≈ ∆U for them.

### 5.3 Calorimetry
- **Book content:**
  - **The bomb calorimeter** (constant volume, so ∆U): a steel bomb in water, combustion in pure O₂; q_V from ∆T and C.
  - **The constant-pressure calorimeter** (∆H = q_p = ∆_rH); exothermic means negative, endothermic positive.
  - **Problem 5.6:**
    - 1 g graphite burnt; ∆T 298 → 299 K; C = 20.7 kJ/K;
    - q = −20.7 kJ, "∆U for 1 g graphite = **−20.7 kJK⁻¹**";
    - per mole −2.48 × 10² kJ/mol; ∆n_g = 0, so ∆H = ∆U.
- **How a golden film shows it:**
  - **The bomb calorimeter in cutaway:**
    - the sample in a cup, ignition wires, O₂ under pressure, a steel bomb in a stirred water jacket, a thermometer;
    - the spark; the heat flowing out; the water warming;
    - "deewarein hilti nahi, isliye ∆U".
  - **A coffee-cup calorimeter** for ∆H: two cups, a lid, a thermometer, a stirrer. A simple school version.
  - **Heat lost = heat gained:** the reaction's bar going down by exactly what the water's bar goes up.
- **Line kinds:** **apparatus cutaway** (NEW, chemistry apparatus); **heat lost = heat gained** balance bars.
- **Vastu-kosh:** bomb calorimeter cutaway; coffee-cup calorimeter; water jacket; ignition spark.
- **Code computes:** q = C∆T; scaling per mole (molar mass from the formula).
- **Book errors:**
  - **The unit of ∆U is printed as "kJ K⁻¹"; it should be kJ.**
  - **Problem 5.6 implies a graphite combustion enthalpy of −248 kJ/mol, but the same chapter uses −393.5 kJ/mol** (reaction (i) in Hess's law, Problem 5.9, Exercise 5.5). The problem's data are made up and contradict the chapter's own real value. The film must not present −248 as graphite's combustion enthalpy. Say "is sawaal ke aankdon se", or fix the data so it gives −393.5 (∆T ≈ 1.58 K). The review page notes it.
  - The equation "C(graphite) + O(g) → CO(g)" has lost its subscripts (reading); it is C + O₂ → CO₂.

### 5.4 Reaction enthalpy; standard states; phase changes; formation; thermochemical equations; Hess's law
- **Book content:**
  - ∆_rH = Σa·H(products) − Σb·H(reactants).
  - **Standard state:** pure form at 1 bar at a specified T (usually 298 K); the ⦵ symbol.
  - **Phase changes:**
    - ∆_fusH(water) = 6.00 kJ/mol at 273 K;
    - ∆_vapH = +40.79 kJ/mol at the boiling point;
    - dry ice sublimes at 195 K (∆_subH = 25.2); naphthalene 73.0;
    - stronger intermolecular forces (water's hydrogen bonds against acetone) mean bigger enthalpies (Table 5.1).
  - **Problem 5.7:** a swimmer's 18 g of water film: q = 44.01 kJ at 298 K; ∆_vapU = 41.53 kJ.
  - **Problem 5.8:** 1 mol of water at 100°C to ice at 0°C: −7.56 − 6.00 = **−13.56 kJ/mol**.
  - **Formation enthalpy:**
    - one mole from elements in their reference states (H₂ gas, O₂ gas, C graphite, S rhombic) at 25°C and 1 bar;
    - water −285.8; **CH₄ −74.81**; ethanol −277.7;
    - CaO + CO₂ → CaCO₃ (−178.3) is not a formation;
    - **H₂ + Br₂(l) → 2HBr(g): "∆_rH = −178.3 kJ/mol"**, so ∆_fH(HBr) = −36.4;
    - elements in reference states have ∆_fH = 0;
    - CaCO₃ decomposition = **+178.3 kJ/mol** from Table 5.2.
  - **Thermochemical equations:**
    - ethanol combustion −1367;
    - coefficients are moles;
    - ∆H scales with the coefficients (Fe₂O₃ + 3H₂: −33.3; halved: −16.6);
    - reversing flips the sign (NH₃: −91.8 and +91.8).
  - **Hess's law:** C + ½O₂ → CO from (i) C → CO₂ (−393.5) and the reverse of (ii) CO → CO₂ (−283.0), giving **−110.5 kJ/mol**; the general scheme with a diagram.
- **How a golden film shows it:**
  - **The enthalpy ladder (golden, from Chemistry 4's energy ladder):** every reaction drawn as a level change on a vertical H axis. Reactants on one level, products on another; the arrow length is ∆H, drawn to scale from data.
  - **Hess's law as two routes up a mountain:**
    - route 1 goes C + O₂ → CO₂ directly (down 393.5);
    - route 2 goes C → CO (down 110.5) → CO₂ (down 283.0);
    - **the two routes end at the same level**;
    - the unknown step is found by subtraction, shown as a missing ladder rung filling in.
    - Computed and drawn to scale.
  - **Formation from elements as "sea level":** all elements in reference states at H = 0 (a horizontal sea-level line). Compounds sit above or below: water deep below (−285.8), benzene slightly above (+49), CH₄ below (−74.8). From Table 5.2's data. **Any reaction's ∆H = (products' heights) − (reactants' heights)**, visible.
  - **Phase-change heating curve (golden; extra structure, accurate):**
    - ice at −10°C heated: the temperature rises, then **plateaus at 0°C** while melting (6.0 kJ/mol), rises, then **plateaus at 100°C** while boiling (40.8 kJ/mol);
    - the plateau lengths are to scale, showing why boiling takes about seven times more energy than melting;
    - molecules shown in each segment (vibrating in the lattice → sliding → flying).
    - Computed from Cp and the transition enthalpies (it also solves Exercise 5.10 and Problem 5.8).
  - **The swimmer:** water evaporating from skin, taking 44 kJ per 18 g: why you feel cold coming out of a pool. A familiar Indian context (the matka cooling water, extra).
  - **Scaling and reversing:** the Fe₂O₃ equation halved halves ∆H (an extensive quantity); the NH₃ arrow reversed flips the sign. The ladder arrows double, halve or flip.
- **Line kinds:**
  - **enthalpy ladder** (chemistry's core diagram);
  - **two routes, one destination** (Hess, drawn to scale);
  - **sea-level of elements** (NEW: formation enthalpies as heights from zero);
  - **heating curve with plateaus** (NEW, computed);
  - **scale and flip** (thermochemical rules on the ladder).
- **Vastu-kosh:**
  - an H axis with levels and arrows;
  - a mountain with two routes;
  - a sea-level baseline with compound markers;
  - heating curve and molecules in three phases;
  - a swimmer; a matka;
  - CaCO₃ lime kiln (an industrial context).
- **Code computes:**
  - ∆_rH from ∆_fH tables (with stoichiometry from a balanced equation, checked);
  - Hess combinations (linear algebra on equations: solve for the target as a combination of given equations, automatically);
  - heating curves.
- **Book errors:**
  - **"H₂ + Br₂(l) → 2HBr(g); ∆_rH = −178.3 kJ/mol" is wrong.** That number is copied from the CaO + CO₂ line just above. The book's own ∆_fH(HBr) = −36.4 gives **∆_rH = 2 × (−36.4) = −72.8 kJ/mol**. A copy error that recomputation catches.
  - **Three values for water's ∆_vapH** (41 in Problem 5.5, 40.79 in the text, 44.01 in Problem 5.7). They are at different temperatures (373 K and 298 K), which is legitimate, but the film must say which temperature each time.
  - **Problem 5.8 says "assuming the water vapour to be a perfect gas"**, but no vapour is involved (liquid at 100°C to ice). A leftover line; not to be copied.
  - "Ch4", "CaCo3", "change **form** liquid".
- **Traps:**
  - **"Enthalpies of elements are zero"** (Exercise 5.3) means *formation* enthalpies, by convention; absolute H can't be known. Say "∆_fH zero maana jaata hai".
  - **The reference state of carbon is graphite, not diamond.**
  - Coefficients mean moles, never molecules.
  - Hess's law needs the same temperature.

### 5.5 Enthalpies of different reactions
- **Book content:**
  - **(a) Combustion:**
    - always exothermic;
    - **butane (cooking gas) "2658 kJ" with "5H₂O(l)"**;
    - **"C₆H₁₂O₆(g)"** + 6O₂ → 6CO₂ + 6H₂O(l), −2802 kJ/mol;
    - the body burns food by the same overall process.
  - **Problem 5.9:** benzene burns with 3267.0 kJ; the formation enthalpy from CO₂ (−393.5) and H₂O (−285.83). The book's solution writes the reversed combustion as "**∆H = −3267.0**" and gets "**∆_fH = −48.51 kJ/mol**".
  - **(b) Atomisation:** H₂ → 2H, 435.0; CH₄ → C + 4H, 1665; Na(s) → Na(g), 108.4 (= sublimation).
  - **(c) Bond enthalpy:**
    - diatomic bond dissociation: H–H **435.0**, Cl–Cl **242**, **O=O "428"**;
    - polyatomic: CH₄'s stepwise C–H, 427 + 439 + 452 + 347 = 1665, mean **416**;
    - ∆_rH ≈ Σ bonds broken − Σ bonds formed (gas phase, approximate);
    - **Table 5.3:** H–H **435.8**, Cl–Cl **243**, **O=O 498**, N≡N 946, C≡O 1070 …
  - **(d) Lattice enthalpy:**
    - NaCl(s) → Na⁺(g) + Cl⁻(g), **+788**;
    - the **Born–Haber cycle**: sublimation 108.4 + ionisation 496 + ½ bond 121 + electron gain −348.6 + ∆_fH 411.2 (sign reversed) = **788**;
    - ∆U = 788 − 2RT = 783;
    - the box on IE and EA against enthalpies (the ±5/2 RT correction).
  - **(e) Solution:**
    - ∆_solH = ∆_latticeH + ∆_hydH; NaCl: 788 − 784 = **+4 kJ/mol**;
    - most salts dissolve endothermically, so solubility rises with T;
    - why fluorides are less soluble (high lattice enthalpy).
  - **(f) Dilution:**
    - HCl(g) in 10, 25, 40 and ∞ aq: −69.01, −72.03, −72.79, −74.85;
    - dilution from 25 to 40 aq: **−0.76 kJ/mol**, "the heat **withdrawn from** the surroundings".
- **How a golden film shows it:**
  - **The cooking-gas cylinder:** burning butane on a stove, the energy released per mole and per kg (computed), a familiar context. **Use the correct value** (see errors).
  - **Benzene's formation on the ladder:** CO₂ and H₂O far below; benzene's combustion arrow (−3267) from the benzene level down to them; the elements' combustion arrows (−3218.5) from sea level down to them. The difference puts benzene **48.5 kJ/mol above sea level**: endothermic formation, a positive ∆_fH. The ladder makes the sign impossible to get wrong.
  - **Bond breaking and making as a ledger:**
    - for CH₄ + 2O₂ → CO₂ + 2H₂O, the bonds to break (4 C–H, 2 O=O) as a cost bar;
    - the bonds formed (2 C=O, 4 O–H) as a payback bar;
    - net ≈ ∆H (computed from Table 5.3; compared with the formation-enthalpy value to show "approximate").
    - Molecules as RDKit 3D models, bonds glowing as they break and form.
  - **Methane stripped one H at a time:** four bars of different heights (427, 439, 452, 347) and their average line at 416. "Har bond ek jaisa dikhta hai, par todne ki keemat badalti hai."
  - **The Born–Haber cycle (golden, extends Chemistry 4's ladder):**
    - solid Na and Cl₂ at the start;
    - steps up (sublimation, ionisation, half dissociation), a step down (electron gain), the big drop to the lattice;
    - **the cycle must close: the sum is zero**;
    - the unknown (lattice enthalpy) appears as the gap that closes the loop;
    - all from data, drawn to scale.
  - **Dissolving salt:** the lattice pulled apart (+788), the ions wrapped by water molecules (−784; oriented water dipoles from Chemistry 4), net +4: "namak ghulne par lagbhag na garmi na thand". Then NH₄NO₃ (a cold pack, endothermic; extra knowledge, sourced) against CaCl₂ (a hot pack, exothermic).
  - **Dilution:** a graph of ∆H against the amount of water flattening toward the limit −74.85 (the four data points plotted and joined); the step from 25 to 40 aq is a small drop of −0.76.
- **Line kinds:**
  - **bond ledger** (NEW: break-cost against make-payback bars);
  - **stepwise stripping** (successive bond enthalpies);
  - **closing cycle** (NEW: Born–Haber; the loop sums to zero and the unknown closes it);
  - **dissolving tug-of-war** (lattice against hydration);
  - **approach to a limit** (the dilution curve).
- **Vastu-kosh:**
  - gas stove and cylinder;
  - benzene, CH₄, O₂, CO₂, H₂O 3D models;
  - bond-break glow;
  - the Born–Haber ladder;
  - NaCl lattice and hydrated ions;
  - cold and hot packs;
  - dilution graph.
- **Code computes:**
  - Hess combinations;
  - bond-enthalpy estimates from Table 5.3 (bonds counted from RDKit molecules automatically);
  - the Born–Haber sum (788.0, checked);
  - ∆U = 783.0;
  - ∆_solH;
  - the dilution differences.
- **Book errors (each recomputed or sourced):**
  1. **Butane's combustion enthalpy.** The book prints −2658 kJ/mol with **liquid** water. NIST gives **−2877.5 kJ/mol** (Pittam and Pilcher, 1972; with liquid water). The book's −2658 is the value with water as **vapour** (−2877.5 + 5 × 44.0 = −2657.5, computed). The equation's state symbol and the number don't match.
  2. **Glucose is written "C₆H₁₂O₆(g)"**; glucose is a solid (s).
  3. **Problem 5.9's signs.** Reversing benzene's combustion must give **+3267.0**, not −3267.0. The answer is **∆_fH(benzene, l) = +48.51 kJ/mol** (computed: −3218.49 + 3267.0). The printed answer **"−48.51" has the wrong sign**. Benzene's formation is endothermic, a well-known fact. Labels are also mixed: "∆_cH = −285.83" for water's formation; the final equation re-labelled "(iv)"; "benezene".
  4. **O=O bond enthalpy "428 kJ/mol" in the text against 498 in the same chapter's Table 5.3(b)** (and 498 in Unit 4). 428 is a misprint; O₂'s bond enthalpy is about 498.
  5. **H–H: 435.0 in the text against 435.8 in Table 5.3(a)**; **Cl–Cl: 242 against 243.** Small, but a film must use one value with its source.
  6. **The Born–Haber numbers differ slightly from Unit 4** (ionisation 496 against 495.8; electron gain −348.6 against −348.7). A consistency log.
  7. **Dilution:** ∆H = −0.76 kJ/mol is **heat released to** the surroundings, not "withdrawn from" them. A sign-meaning slip; the film says "chhodi gayi garmi".
- **Traps:**
  - Bond-enthalpy estimates are approximate and only for gas-phase reactions (the book says so).
  - **The lattice enthalpy sign:** this unit defines it as dissociation (+788); Unit 4's example uses formation (−788). Say which each time.
  - **Atomisation of Na equals its sublimation** (a metal), but for H₂ it equals the bond enthalpy.
  - The ±5/2 RT box is fine detail (extra), not needed on screen.

### 5.6 Spontaneity: enthalpy, entropy, Gibbs energy, the second and third laws
- **Book content:**
  - The first law puts no limit on direction; heat flows hot → cold; gases spread; carbon burns, never the reverse.
  - **Spontaneous** means able to proceed without outside help, **not necessarily fast** (H₂ + O₂ mixed for years). A spontaneous process is irreversible.
  - **(a) Is a decrease in enthalpy the criterion?**
    - exothermic examples: NH₃ −46.1; HCl −92.32; H₂O −285.8;
    - **"endothermic yet spontaneous": ½N₂ + O₂ → NO₂ (+33.2); C + 2S(l) → CS₂(l) (+128.5)**;
    - so enthalpy alone isn't enough.
  - **(b) Entropy:**
    - diffusion of two gases (∆H = 0, yet spontaneous): the system becomes "less predictable or more chaotic";
    - entropy as "randomness or disorder"; crystalline solid lowest, gas highest;
    - **∆S = q_rev/T** (heat at low T randomises more);
    - ∆S_total = ∆S_sys + ∆S_surr > 0 for spontaneous change; "at equilibrium entropy is maximum, ∆S = 0".
    - **Problem 5.10:** freezing decreases S; heating a crystal from 0 to 115 K increases it; 2NaHCO₃ → Na₂CO₃ + CO₂ + H₂O increases it; H₂ → 2H increases it.
    - **Problem 5.11:** 4Fe + 3O₂ → 2Fe₂O₃, ∆S = −549.4 J/K/mol, ∆H = −1648 kJ: ∆S_surr = +5530, ∆S_total = **+4980.6 J/K/mol**, so spontaneous.
  - **(c) Gibbs energy:**
    - G = H − TS; ∆G = ∆H − T∆S (constant T); from ∆S_total > 0, **∆G < 0** means spontaneous at constant T and p;
    - −∆G is the "free energy" available for useful work; T∆S is unavailable;
    - a positive ∆H and ∆S can be spontaneous at high T;
    - **Table 5.4:** the six sign combinations.
  - **(d) The second law:** for an isolated system, entropy increases in a spontaneous change; exothermic reactions are common because the released heat raises the surroundings' entropy.
  - **(e) The third law:** translation, rotation and vibration; **the entropy of a pure perfect crystal → 0 as T → 0 K** (not for solutions or supercooled liquids); absolute entropies from Σq_rev/T.
- **How a golden film shows it:**
  - **Spontaneous ≠ fast:** a balloon of H₂ and O₂ sitting for years against a spark making it explode (safely shown, no injury; extra knowledge). A diamond turning into graphite: spontaneous but taking geological ages (a classic, accurate example).
  - **"Why does anything happen?":**
    - water falling downhill (energy decreasing);
    - but then ice melting on a warm day and NH₄NO₃ dissolving (a cold pack), both endothermic yet happening by themselves;
    - so energy isn't the whole story.
    - **Use correct examples** (see errors).
  - **Entropy as spreading (golden):**
    - two gases behind a partition (black and white dots);
    - the partition lifts and they mix;
    - a counter shows the number of possible arrangements exploding (computed: for N particles in two halves, the arrangements C(N, N/2) grow astronomically);
    - the chance of them un-mixing by themselves becomes negligible (1 in 2^N, computed for N = 10, 100, 10²³ in words).
    - "Bikharna zyada sambhav hai": entropy as energy and matter spreading, with "disorder" as the book's word.
  - **∆S = q/T:** the same 1 kJ of heat added to a cold block (a big entropy increase) and a hot block (a smaller one). A bar chart from q/T (computed).
  - **Problem 5.11, rusting:** iron's own entropy drops (gas O₂ locked into solid Fe₂O₃, molecules lined up), but the huge heat released (1648 kJ) spreads into the surroundings and raises their entropy far more (+5530). Two entropy bars, one down and one up, sum positive.
  - **The ∆H and T∆S balance (golden):**
    - a seesaw with ∆H on one side and T∆S on the other;
    - a temperature slider makes T∆S grow;
    - the seesaw tips at T = ∆H/∆S, where ∆G = 0 (Exercise 5.17: 400/0.2 = **2000 K**);
    - then the **six cases of Table 5.4** as six seesaws with their temperature behaviour, from data.
  - **The third law:** a crystal cooled toward 0 K; the atoms' jiggling (vibration) slowing; the entropy bar falling to zero. Then glass (a supercooled liquid) keeping frozen disorder (non-zero; the book's point).
- **Line kinds:**
  - **spontaneous ≠ fast** (NEW: two scenes; thermodynamics against kinetics);
  - **arrangement counter** (NEW: counting microstates to show why mixing wins, computed);
  - **same heat, different temperature** (∆S = q/T);
  - **system against surroundings bars** (entropy sum);
  - **seesaw with temperature slider** (NEW: ∆G = ∆H − T∆S tipping at the crossover);
  - **cooling to absolute zero**.
- **Vastu-kosh:**
  - balloon and spark;
  - diamond and graphite;
  - waterfall; ice cube; cold pack;
  - gas box with partition and two colours of particles;
  - an arrangement counter;
  - hot and cold blocks;
  - rusting iron;
  - a seesaw;
  - crystal and glass.
- **Code computes:**
  - combinatorics (arrangements, probabilities);
  - ∆S = q/T;
  - ∆S_surr = −∆H/T;
  - ∆G and the crossover temperature;
  - Table 5.4 cases from sign rules;
  - Problem 5.11: 5530.2 − 549.4 = **4980.8** (computed; the book rounds 5530 to get 4980.6).
- **Book errors:**
  - **The two "endothermic yet spontaneous" examples are not spontaneous under standard conditions.** For NO₂(g), **∆_fG° = +51.3 kJ/mol**; for CS₂, ∆_fG° is also positive (+67.1 kJ/mol for the gas; data table on Wikipedia's "Standard Gibbs free energy of formation" page). Both formations are **non-spontaneous** at 298 K and 1 bar. The book's claim teaches a falsehood. The film must use real endothermic spontaneous processes (ice melting above 0°C, evaporation of water, dissolving NH₄NO₃). Flag on the review page.
  - **The ∆_rH of "C + 2S(l) → CS₂(l)" (+128.5)** doesn't match standard data for CS₂(l) from rhombic sulphur. Check against a source before using any value.
  - **"½N₂ + H₂ = NH₃"** in the reading (the 3/2 coefficient is lost). The balance check catches it.
  - **"When a system is in equilibrium, the entropy is maximum, ∆S = 0"** is true for an **isolated** system. For a system at constant T and p it is G that is minimum. Say "isolated system mein".
- **Traps:**
  - **"Entropy = disorder" is a shorthand that misleads** (e.g. some ordered-looking processes increase total entropy). Teach the book's word with the spreading picture (extra, accurate).
  - **∆G < 0 says "can happen", not "will happen fast"** (link to kinetics, Class 12).
  - **"−∆G = useful work"** is the maximum non-expansion work at constant T and p (extra precision, review page).
  - **Problem 5.10(ii) "At 0 K particles are static"** is a simplification (zero-point motion; extra). Not for the screen.

### 5.7 Gibbs energy and equilibrium
- **Book content:**
  - At equilibrium ∆_rG = 0; **∆_rG⦵ = −RT ln K = −2.303 RT log K**.
  - Strongly endothermic means small K; strongly exothermic means large K; ∆S also matters.
  - Estimate K from ∆H and ∆S, or ∆G from measured K.
  - **Problem 5.12:** 3/2 O₂ → O₃, Kp = 2.47 × 10⁻²⁹, gives ∆_rG⦵ = **163 kJ/mol**.
  - **Problem 5.13:** ∆_rG⦵ = −13.6 kJ/mol gives log K = 2.38, so **K = 2.4 × 10²**.
  - **Problem 5.14:**
    - N₂O₄ ⇌ 2NO₂ is 50% dissociated at 60°C and 1 atm;
    - p(N₂O₄) = 0.5/1.5, p(NO₂) = 1/1.5, so **Kp = 1.33 atm**;
    - "∆_rG = −8.314 × 333 × 2.303 × **0.1239** = **−763.8 kJ mol⁻¹**".
- **How a golden film shows it:**
  - **The G valley:** G of the reaction mixture plotted against the extent of reaction is a valley. The bottom is equilibrium; a ball (the system) rolls to the bottom from either side. Where the bottom sits (near reactants or near products) depends on ∆G⦵. Computed from G(ξ) for an ideal mixture (extra structure, accurate).
  - **∆G⦵ ↔ K as a logarithmic ladder:** ∆G⦵ = −5.7 kJ/mol ↔ K = 10 (at 300 K, Exercise 5.20); −11.4 ↔ 100; **+163 ↔ 2.5 × 10⁻²⁹** (ozone: practically none forms from O₂). Every 5.7 kJ/mol is a factor of 10 at 300 K (computed rule of thumb).
  - **N₂O₄ ⇌ 2NO₂:** colourless N₂O₄ and brown NO₂ in a sealed tube; at 60°C half dissociated, a brownish colour; the mole fractions and pressures computed on screen. Kp = 1.33, so ∆G⦵ is slightly negative.
- **Line kinds:**
  - **G valley** (NEW: free energy against extent with equilibrium at the minimum);
  - **log ladder** (NEW: ∆G⦵ steps mapped to powers of ten in K);
  - **colour-change equilibrium** (links to the next unit, Equilibrium).
- **Vastu-kosh:** a G(ξ) valley with a ball; a log ladder; sealed tubes with N₂O₄ and NO₂ colour (licensed or rendered accurately); the ozone molecule.
- **Code computes:**
  - ∆G⦵ ↔ K conversions;
  - **Problem 5.12: 163,229 J/mol** (computed; the book says 163000, a rounding, not an error);
  - **Problem 5.13: log K = 2.384, K = 241.8**;
  - **Problem 5.14: Kp = 1.333; log Kp = 0.1249 (the book prints 0.1239, a tiny slip)**;
  - G(ξ) curves.
- **Book error (number and unit):**
  - **Problem 5.14's answer "−763.8 kJ mol⁻¹" is wrong by a factor of about 1000 and in value.** ∆_rG⦵ = −RT ln Kp = −8.314 × 333 × ln 1.333 = **−796.5 J/mol ≈ −0.80 kJ/mol** (computed).
  - Even with the book's own log value (0.1239), the product is about −790 **J**, not −763.8 kJ.
  - A Kp just above 1 must give a **small** negative ∆G⦵. A magnitude check (|∆G| against RT·|ln K|) catches this automatically.
- **Trap:** ∆_rG⦵ (all standard states) is not ∆_rG (actual mixture). The book switches between them; at equilibrium ∆_rG = 0, while ∆_rG⦵ is generally not 0.

### Summary and exercises
- The summary restates the unit. Its formula "∆_rH = Σa_i∆_fH(products) − Σb_i∆_fH(**reactions**)" should say reactants.
- **Exercises, recomputed (S-12 style):**
  - 5.1 (ii) path-independent; 5.2 (iii) q = 0; 5.3 (ii) zero (by convention; see the trap); 5.4 (iii) ∆H < ∆U (∆n_g = −2).
  - 5.5: **(i) −74.8 kJ/mol** (−393.5 + 2(−285.8) + 890.3).
  - 5.6: exothermic with ∆S > 0 means **possible at any temperature** (the options are numbered (i), (ii), (iii), **(v)**, a typo).
  - 5.7: ∆U = 701 − 394 = **307 J**.
  - 5.8: the text says **NH₂CN(s)** but the equation writes **NH₂CN(g)**. For the solid, ∆n_g = +½, so ∆H = **−741.46 kJ/mol**; for the gas it would be −743.94. **A state-symbol inconsistency that changes the answer**; the film uses the solid (as the text says).
  - 5.9: 60.0 g Al = 2.224 mol; q = 2.224 × 24 × 20 = **1.07 kJ**.
  - 5.10: **−7.151 kJ/mol** (the heating curve backwards).
  - 5.11: 35.2 g CO₂ = 0.8 mol, so **314.8 kJ** released.
  - 5.12: **−777.7 kJ/mol**.
  - 5.13: **−46.2 kJ/mol**.
  - 5.14: **−239 kJ/mol** for CH₃OH(l) (once the scrambled reading is fixed).
  - 5.15: CCl₄(g) → C + 4Cl: ∆H = 715 + 2 × 242 + 105 = **1304 kJ/mol**; C–Cl = **326 kJ/mol**.
  - 5.16: ∆S > 0 for a spontaneous change.
  - 5.17: **T > 2000 K**.
  - 5.18: ∆H < 0, ∆S < 0.
  - 5.19: **no temperature is given** (298 K assumed); ∆H = −10.5 − 2.478 = −12.98 kJ; ∆G = −12.98 + 298 × 0.0441 = **+0.16 kJ, so not spontaneous**. Very close to zero, so the answer is sensitive to the assumed T. The film says "298 K maan kar".
  - 5.20: **−5.74 kJ/mol**.
  - 5.21: NO is thermodynamically unstable (∆_fH = +90) and converts to NO₂ (−74).
  - 5.22: ∆S_surr = **+959.7 J/K/mol**.
- **Games:**
  - sign-convention cards;
  - **Hess-law puzzle** (drag equations, flip and scale them to build the target; code checks);
  - Born–Haber cycle builder;
  - a ∆H/∆S seesaw with a temperature slider (predict spontaneity);
  - the heating-curve builder.

## Predicted faults and their checks

| Fault | Check |
|---|---|
| Lost operators or coefficients in equations (Symbol font; ½N₂ + H₂ → NH₃) | **Balance check** on every chemical equation read (atoms and charge); formula-aware vision reading for equations |
| State symbols l/1, s/g mixed (H₂O(1); NH₂CN s/g; glucose g) | A state-symbol rule plus cross-check of states against the text and known substances |
| Typos that parse as other formulas (CaCo3) | A formula check against the reaction's element set and known compounds (RDKit/PubChem) |
| Book numbers copied with copy-paste or sign errors (HBr −178.3; benzene −48.51; O=O 428; Problem 5.14 kJ/J) | **Recompute every worked problem** (S-12) and cross-check every constant against the chapter's own tables and a reference set |
| A false example presented as fact ("NO₂ formation spontaneous") | A **reference-data check** (∆_fG° tables) on spontaneity claims |
| The physics against chemistry sign convention mixed in one film | One convention per film plus the callout (cross-subject rule) |
| Entropy taught only as "messiness" | The film kit's spreading picture with the arrangement counter; "disorder" only as the book's word |
| Spontaneous confused with fast | A term rule: "sambhav" ≠ "jaldi" |
| Missing assumptions (Exercise 5.19's T) | The student layer flags "incomplete data"; the script states the assumption |
| The lattice enthalpy sign clashing with Unit 4 | A consistency log across units |

## Tools and BIE status
- **Chemical-equation parser and balancer** (sympy or own; checks atoms and charge): MISSING. A small, high-value code check.
- **Thermochemistry engine:** Hess combinations (linear algebra over equations), ∆_rH from ∆_fH, bond-enthalpy estimates with RDKit bond counting, Born–Haber sums, ∆G ↔ K. MISSING. All are code, no AI.
- **A reference data set** (∆_fH°, ∆_fG°, S° for common substances; NIST WebBook or the CODATA key values; licence to check, as NIST data are generally public). MISSING. It is needed to catch book data errors (butane, NO₂ spontaneity, O=O).
- **pV-diagram and heating-curve blocks:** MISSING (shared with Physics thermodynamics later).
- **Microstate counter:** trivial code; MISSING as a film block.

## New line kinds from this chapter
1. **Boundary crossings** (signed heat and work arrows).
2. **Two routes, same state** (Joule; state functions).
3. **Sign convention diagram with cross-subject callout.**
4. **Area under pV curve** (one step, steps, reversible).
5. **Room-making work** (enthalpy).
6. **Split energy bar** (∆H = ∆U + ∆n_gRT).
7. **Partition test** (extensive and intensive).
8. **Two containers, same heat** (Cp − Cv).
9. **Apparatus cutaway** (calorimeters).
10. **Enthalpy ladder** and **two routes, one destination** (Hess).
11. **Sea-level of elements** (formation enthalpies).
12. **Heating curve with plateaus.**
13. **Bond ledger** (break against make).
14. **Closing cycle** (Born–Haber).
15. **Dissolving tug-of-war** (lattice against hydration).
16. **Approach to a limit** (dilution).
17. **Spontaneous ≠ fast.**
18. **Arrangement counter** (microstates).
19. **Seesaw with temperature slider** (∆G).
20. **G valley** (equilibrium at the minimum).
21. **Log ladder** (∆G⦵ ↔ K).

Families:
- 10, 11, 13, 14 and 21 form an **"Urja ki seedhi"** (energy ladder) sub-kit inside "Ank aur sateekta". It is the same block used in Chemistry 4 (lattice), here (Hess, Born–Haber) and later (electrochemistry, Class 12).
- 4, 5, 8 and 12 are shared with Physics thermodynamics ("Asli niyam se chalti cheezein").
- 17 and 18 join "Galat dhaarna todna".
- 3 joins the cross-subject consistency rules.

## Ideas this chapter gave
- **This chapter has the most book errors so far** (at least ten: data, sign, unit, state-symbol and false-example errors). **Recomputation plus a reference-data check is not optional for chemistry**; it is the main quality gate.
- **Hess's law is linear algebra.** BIE can solve any "find ∆H from these equations" problem by code (and generate new practice problems with guaranteed-correct answers). AI should never do this arithmetic.
- **Balance-check every equation read.** It catches reading losses (coefficients, subscripts) and book typos in one step.
- **Spontaneity claims need a ∆G⦵ table.** Teaching a false "endothermic but spontaneous" example is worse than no example. A small reference table guards it.
- **Entropy needs a counting picture.** The arrangement counter turns an abstract word into a number the learner can feel, and it is pure code.

Sources:
- NIST WebBook, n-butane combustion enthalpy (−2877.5 kJ/mol): https://webbook.nist.gov/cgi/cbook.cgi?ID=C106978&Mask=1
- ∆_fG° of NO₂ (+51.3), CS₂ gas (+67.1), O₃ (+163.2) and NO (+87.6), from the table on Wikipedia's "Standard Gibbs free energy of formation" page: https://wiki.riteme.site/wiki/Standard_Gibbs_function_of_formation
- All other numbers recomputed in Python from the book's own data.
