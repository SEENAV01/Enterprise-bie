# Khaka: Physics 11, Chapter 10, Thermal Properties of Matter (keph203)

Read fully on 5 December 2026; the answer key (keph2an) checked against recomputation (script:
`kinds/calc/keph203.py`). Three pages were looked at as images (the phase-diagram box, Table 10.1, the Newton's-law
page).
- 24 pages; 20 numbered figures plus the unnumbered phase-diagram figure:
  - tF against tC (10.1);
  - P against T at constant volume, and its extrapolation to absolute zero (10.2–10.3);
  - the three scales side by side (10.4);
  - linear, area and volume expansion (10.5);
  - αv of copper against T (10.6);
  - water's anomaly (10.7);
  - the expanding sheet (10.8);
  - the heating curve with time (10.9);
  - regelation (10.10);
  - the boiling flask (10.11);
  - temperature against heat for water (10.12);
  - the three modes (10.13);
  - a bar between two temperatures (10.14);
  - steel-copper and iron-brass rods (10.15–10.16);
  - sea and land breeze (10.17);
  - blackbody curves (10.18);
  - cooling curve (10.19);
  - Newton's-law apparatus and the log plot (10.20);
  - phase diagrams of water and CO₂ (in the Triple Point box).
- 6 tables: 10.1 α (linear); 10.2 αv; 10.3 specific heats; 10.4 molar heats of gases; 10.5 change-of-state
  temperatures and latent heats; 10.6 thermal conductivities.
- 8 examples; 11 Summary points; 5 Points to Ponder; 20 exercises.

## Reading findings
- **Symbols lost to the Symbol font:** "≈" becomes "j" in the rail-stress line ("2.4 × 10⁷ × 40 × 10⁻⁴ j 10⁵ N"); the
  strain symbol vanishes ("Y steel   ="); in the answer key "–69 °C" reads "– 690C" (a degree sign read as a zero
  turns −69 into −690).
- **Numbers split from their sentences:** Exercise 10.2's "350 B" (the "350" stands alone on a later line, so the
  question reads "200 A and B"); 10.3's "123.4 Ω"; 10.5's four pressures. A reader that takes lines in order
  gets unanswerable questions.
- **Two example boxes interleave.** In the text layer, Example 10.6's answer carries lines of Example 10.7 ("Given,
  L1 = L2 = L = 0.1 m … iron bar"). The two columns must be read by layout, not by line order.
- **"mo1" for "mol"** in Exercise 10.15's table head ("cal mo1⁻¹ K⁻¹"). The PDF's text holds the digit one, so a TTS
  would read it out wrongly though it looks right on the page.
- **The figure's labels lose their Δ** in Fig. 10.5 ("l/l = α T").
- **Stale contents:** the chapter's contents list "Additional Exercises", which the chapter no longer has (the same
  as Chapter 9).
- **Typos the script must not copy:** "Farenheit temperare", "Comparision", "Tungesten", "reveresed", "resonable",
  "evacuted", "coresponding", "transfered", "proceses". On-screen text needs a spelling check.

## What kind of chapter this is
**Heat as energy on the move, and what it does to matter.**
- Temperature and heat; thermometers and scales; the gas thermometer and absolute zero.
- Expansion (linear, area, volume; water's anomaly; thermal stress).
- Specific heat, molar heat, calorimetry.
- Change of state; latent heat; the phase diagram and the triple point.
- Conduction, convection, radiation; blackbody radiation (Wien, Stefan–Boltzmann).
- Newton's law of cooling.

A golden film must:
- keep the **particle picture** under every macroscopic law (jiggling particles for temperature, wider spacing for
  expansion, broken bonds for latent heat, collisions passing energy along for conduction);
- **compute** every curve it draws (Planck curves for Fig. 10.18, the cooling exponential, the heating curve from the
  real specific and latent heats, the steady-state temperature profile in a composite rod);
- separate **"how much heat" from "how hot"** in every scene (heat in joules, temperature in kelvin or °C; the
  heating-curve plateaus are where the two part company).

## Section by section

### 10.1–10.4 Temperature, heat, scales, the ideal gas and absolute zero
- **Book content:**
  - temperature as a measure of hotness; touch is unreliable;
  - heat as energy transferred because of a temperature difference (iced water warms, hot tea cools);
  - liquid-in-glass thermometers; ice and steam points; 32–212 °F against 0–100 °C (180 against 100 divisions);
  - the tF–tC straight line (Fig. 10.1);
  - Boyle's and Charles' laws; PV = µRT with R = 8.31 J mol⁻¹ K⁻¹;
  - the constant-volume gas thermometer; lines for different gases extrapolate to −273.15 °C (Figs. 10.2–10.3);
  - the Kelvin scale (Fig. 10.4).
- **History errors:**
  - "Jacques Charles (**1747**–1823)": he was born on 12 November **1746** ([Britannica](https://www.britannica.com/biography/Jacques-Charles)).
  - "Robert Boyle … the **English** Chemist": he was born in Lismore, Ireland (Anglo-Irish). It goes to the
    science-timeline register with a sourced line before any scene names him.
- **Tension within the section:** 10.3 says mercury and alcohol volumes vary "linearly with temperature over a wide
  range", and 10.4 then says liquid-in-glass thermometers disagree away from the fixed points "because of differing
  expansion properties". Both cannot be strictly true. The script should say "nearly linear", which is why two
  liquid thermometers agree only at the fixed points.
- **Outdated since 2019:** Point to Ponder 1 says T = 273.16 K for the triple point of water is "exact (by choice)".
  Since the SI redefinition of 20 May 2019 the kelvin is fixed by the Boltzmann constant, and the triple point of
  water is a measured value, 273.16 K to within about 0.1 mK
  ([NIST, the kelvin](https://www.nist.gov/si-redefinition/kelvin-present-realization)). The script can teach the
  book's version as the classic definition and add one line on the 2019 change. Exercise 10.4(a)'s reasoning still
  holds: the triple point is unique.
- **Golden film:**
  - **Two thermometers, one bath:** mercury and alcohol columns agree at 0 and 100 and differ slightly between them.
  - **Gas lines meet at one point:** P–T lines of three gases drawn from data; extend them dashed to −273.15 °C.
  - **Three rulers:** K, °C and °F scales sliding beside one thermometer; the conversion is done by code.

### 10.5 Thermal expansion
- **Book content:**
  - linear, area and volume expansion (Fig. 10.5); αl, αv;
  - Table 10.1 (α) and Table 10.2 (αv);
  - αv of copper against T (Fig. 10.6);
  - water's anomaly: maximum density at 4 °C; lakes freeze from the top (Fig. 10.7);
  - αv of an ideal gas = 1/T: 3.7 × 10⁻³ K⁻¹ at 0 °C (recomputed 3.66 × 10⁻³ ✓), about 3300 × 10⁻⁶ K⁻¹ at room
    temperature ✓;
  - αv = 3αl (cube argument);
  - Example 10.1: area expansivity = 2αl;
  - thermal stress in a rail (5 m, 40 cm², 10 °C; stress 2.4 × 10⁷ N m⁻²; force 9.6 × 10⁴ N ≈ 10⁵ N ✓);
  - Example 10.2: blacksmith's ring, **218 °C** ✓.
- **Book error (checked on the page image):** Table 10.1 gives **lead 0.29 × 10⁻⁵ K⁻¹**. Lead's linear expansion
  coefficient is about **2.9 × 10⁻⁵ K⁻¹** (28.9 × 10⁻⁶; [Engineering Toolbox](https://engineeringtoolbox.com/linear-expansion-coefficients-d_95.html)),
  ten times larger. As printed, lead would expand less than pyrex, which is false: lead expands more than any other
  metal in the table.
- **Cross-table check:** 3 × α from Table 10.1 against αv in Table 10.2: Al 7.5 against 7; brass 5.4 against 6;
  iron 3.6 against 3.55; pyrex 0.96 against 1. The tables are close but not consistent. The exercises use brass
  α = 2.0 × 10⁻⁵ (10.9, 10.10) against 1.8 in Table 10.1. The constants register keeps one sourced value per
  material and says which one each exercise uses.
- **Qualifier:** "For liquids, the coefficient of volume expansion is relatively independent of the temperature" sits
  beside water's anomaly, where αv even changes sign at 4 °C. Water is the exception the script must name.
- **Fig. 10.6** (copper's αv against T) is qualitative. At room temperature it reads about 3.5–4 × 10⁻⁵ K⁻¹, while
  copper's real αv is about 5 × 10⁻⁵ K⁻¹ (3 × 16.6 × 10⁻⁶). A film should draw it from data or label it a sketch.
- **Golden film:**
  - **Lattice that breathes:** a particle grid whose spacing grows with temperature; a ruler on top reads Δl.
  - **The ring and the rim:** the ring's diameter grows on heating until it passes the rim (5.231 → 5.243 m at
    218 °C, computed).
  - **The 4 °C lake:** density against T from data (CoolProp or IAPWS); layers in a lake sort themselves; ice
    forms on top.
  - **Rails that buckle:** two clamped rails with the force shown in kilonewtons as the temperature rises.

### 10.6–10.7 Specific heat capacity and calorimetry
- **Book content:**
  - the three-step heating activity (twice the rise → twice the time; twice the water → twice the time; mustard oil
    heats faster);
  - s = ΔQ/(mΔT); molar specific heat C = ΔQ/(µΔT); Cp and Cv;
  - Table 10.3 (water 4186 J kg⁻¹ K⁻¹); Table 10.4 (He, H₂, N₂, O₂, CO₂);
  - water as coolant and in hot-water bags; sea breeze; deserts heat and cool fast;
  - Example 10.3: aluminium sphere, **0.911 kJ kg⁻¹ K⁻¹** ✓.
- **Overclaim:** "From Table 10.3 you can note that water has the **highest specific heat capacity compared to other
  substances**." It is the highest **in that table** and among common liquids, not of all substances: liquid ammonia
  is about 4.7 kJ kg⁻¹ K⁻¹ and hydrogen gas about 14 kJ kg⁻¹ K⁻¹ ([Ammonia data page](https://www.wikipedia.org/wiki/Ammonia_(data_page))).
  The script should say "among the highest of common substances".
- **Constants that disagree within the chapter:**
  - water's specific heat: 4186 (Table 10.3, Examples 10.4–10.5) against 4.18 × 10³ (Example 10.3);
  - ice's latent heat: 3.33 × 10⁵ (text and Table 10.5) against 3.34 × 10⁵ (Example 10.4's result) against 3.35 × 10⁵
    (Example 10.5, Exercise 10.13).
  These are fine as given data, but the narration must never state two different values as "the" value.
- **Table 10.4 against Exercise 10.15:** helium's Cv is 12.5 J mol⁻¹ K⁻¹ = 2.99 cal mol⁻¹ K⁻¹ ((3/2)R = 2.98), but
  the exercise says a monatomic gas is "typically 2.92 cal/mol K". The 2.92 is about 2 % low.
- **Typo in a table:** "Tungesten".
- **Golden film:**
  - **Same flame, different pots:** water and mustard oil on identical burners; the thermometers climb at rates
    set by s.
  - **Heat ledger:** Example 10.3's heat lost and heat gained shown as two bars that come out equal (the ledger
    line kind from Chemistry 5).

### 10.8 Change of state; latent heat; the triple point
- **Book content:**
  - the melting activity; the temperature–time plateau (Fig. 10.9);
  - regelation (the wire through the ice slab, Fig. 10.10);
  - boiling; the flask activity (closing the outlet raises the boiling point; cooling the closed flask makes it boil
    again; Fig. 10.11);
  - the Triple Point box with the water and CO₂ phase diagrams;
  - latent heat; Table 10.5; Fig. 10.12 (temperature against heat; Lf = 3.33 × 10⁵, Lv = 22.6 × 10⁵ J kg⁻¹);
  - Example 10.4: Lf from a mixture, **3.34 × 10⁵ J kg⁻¹** ✓;
  - Example 10.5: 3 kg of ice at −12 °C to steam, **9.1 × 10⁶ J** ✓.
- **Book error (checked on the page image):** the Triple Point box says water's triple point is at "273.16 K and
  pressure **6.11 × 10⁻³ Pa**". The pressure is **611.657 Pa**, that is 6.11 × 10⁻³ **bar** (about 0.006 atm)
  ([Triple point](https://en.wikipedia.org/wiki/Triple_point)). The unit is wrong by a factor of 10⁵. The box's own
  figure marks the point at 0.006 atm, so the text and its figure contradict each other.
- **Repeated sentence** in the same box: "The points on sublimation curve represent states in which solid and vapour
  phases coexist" is followed at once by the same sentence again ("The point on the sublimation curve BO represent
  …").
- **The phase-diagram figure's values check out:** water's critical point 218 atm and 374 °C ✓; CO₂'s triple point
  5.11 atm and −56.6 °C ✓; CO₂'s critical point 73.0 atm and 31.1 °C ✓; CO₂ sublimes at −78.5 °C at 1 atm ✓. Water's
  fusion line correctly leans left, CO₂'s leans right.
- **Misconception taught as fact:** "Skating is possible on snow due to the formation of water under the skates.
  Water is formed due to the increase of pressure and it acts as a lubricant."
  - Skating is on ice, not snow.
  - Pressure melting is far too weak to explain it: a skater lowers the melting point by only a fraction of a
    degree, yet skating works at −20 °C. Frictional heating and a thin premelted liquid-like surface layer explain
    it ([Rosenberg, "Why is ice slippery?", Physics Today 2005](https://physicstoday.aip.org/features/why-is-ice-slippery)).
  - Regelation itself (the wire through the slab) is real and fine to show. The skating line should not be
    narrated as fact; the script can mention it as the old explanation and give the modern one, or drop it.
- **Golden film:**
  - **Plateaus that eat heat:** the heating curve of 3 kg of ice from −12 °C (Example 10.5) computed segment by
    segment, the energy meter running on while the thermometer stops; slopes set by s(ice) and s(water).
  - **Map of phases:** an interactive P–T diagram (water and CO₂) where a dot moves along a path and the matter
    beside it changes state; the triple point and critical point marked with sourced values.
  - **Boiling on demand:** the flask experiment, with the boiling point read off the vapour-pressure curve as the
    pressure changes.

### 10.9 Heat transfer: conduction, convection, radiation
- **Conduction:**
  - H = KA(TC − TD)/L; Table 10.6 (silver 406 … air 0.024 W m⁻¹ K⁻¹);
  - copper-bottomed pots; foam insulation; concrete roofs and earth layers;
  - Example 10.6: steel-copper junction **44.4 °C** ✓;
  - Example 10.7: iron-brass bar, junction **315 K**, K′ = **91.6 W m⁻¹ K⁻¹**, H = **916.1 W** ✓.
- **Cross-reference error:** "note the low thermal conductivity of air in the **Table 10.5**". Air is in Table 10.6;
  Table 10.5 is latent heats. The same paragraph earlier says "listed in Table 10.6".
- **Table 10.6's values** are classic textbook values (silver 406, copper 385, aluminium 205; modern handbook values
  are 429, 401, 237). Water is given as 0.8 W m⁻¹ K⁻¹, while the usual value at 20 °C is about 0.6. These go to the
  constants register as checks, not as errors to announce.
- **Convection:**
  - natural (buoyancy) and forced (pump; the heart; car radiators);
  - sea and land breezes (Fig. 10.17);
  - trade winds: "the steady surface wind on the earth blowing in from north-east towards the equator"; the
    equator's air moves east at 1600 km/h; the air descends at 30° N.
- **Qualifiers for convection:**
  - The north-east trade wind is the **northern** hemisphere's. The southern trades blow from the south-east.
  - The equator's eastward speed is about 1670 km/h (40 075 km in a sidereal day); "1600" is a rounded figure.
  - **Cross-book link:** the same winds and breezes come in Geography Part I's atmosphere chapters (not yet read).
    The claims store must hold one consistent account across the two books.
- **The book's two definitions of convection disagree.** Section 10.9.2 includes forced convection (matter moved by
  a pump). Point to Ponder 4 defines convection as flow "due to unequal temperatures of its parts". Point to Ponder 5
  then says a hot bar under a running tap loses heat "by conduction … and not by convection within water", though
  water forced along by a tap is what engineers call forced convection. The script must use one definition
  throughout. Recommended: teach natural and forced convection as the section does, and present Point 5 as "heat
  leaves the bar's surface by conduction into the moving water, which carries it away".
- **Radiation:**
  - no medium needed; speed of light; thermal radiation;
  - black bodies absorb and emit better; white clothes in summer, dark in winter; blackened pot bottoms;
  - the Dewar flask;
  - blackbody spectra (Fig. 10.18); Wien's law with b = 2.9 × 10⁻³ m K; the moon at 14 µm → **207 K** (book "200 K")
    ✓; the sun at 4753 Å;
  - Stefan–Boltzmann law with σ = 5.67 × 10⁻⁸ W m⁻² K⁻⁴; emissivity;
  - the tungsten lamp; the human body (**66.4 W** ✓, against 120 W produced at rest); arctic clothing with a
    metallic layer.
- **Numbers in radiation (checked 5 December 2026: not errors):**
  - **Sun:** 2.9 × 10⁻³ / 4753 Å = **6101 K** (6097 K with b = 2.898 × 10⁻³); the book prints **6060 K**, which is what
    b = 2.88 × 10⁻³ m K gives. The script uses one constant and the value it gives.
  - **Tungsten lamp:** 0.3 × 10⁻⁴ × 0.4 × 5.67 × 10⁻⁸ × 3000⁴ = **55 W**; the book prints "= 60 W". With one
    significant figure in the area, "about 60 W" is defensible, but "=" is not.
- **Colour is not emissivity.** "Black bodies absorb and emit radiant energy better than bodies of lighter colours"
  mixes the visible colour of a surface with its emissivity at the body's own (infrared) wavelengths. Skin of every
  colour has e ≈ 0.97 in the infrared (the book's own number), and snow, white to the eye, is nearly black in the
  infrared. A film can show the clothing example for sunlight (visible absorption), but must not say dark clothes make
  the body radiate more. This goes to the misconception register.
- **Golden film:**
  - **Energy passed hand to hand:** a 1D chain of particles, hot at one end; the steady-state temperature profile of
    the composite rod computed (a kink at the junction, steeper in steel).
  - **Sea breeze by day, land breeze by night:** a 2D convection cell from a small flow solver, arrows reversing at
    dusk.
  - **Rainbow of a hot body:** Planck curves at several temperatures drawn from the formula; the peak slides by
    Wien's law; the area grows as T⁴; a heated iron bar's colour matched to the curve.
  - **Thermos cutaway:** each wall and gap labelled with the mode it blocks.

### 10.10 Newton's law of cooling
- **Book content:**
  - the calorimeter activity; the cooling curve (Fig. 10.19);
  - −dQ/dt = k(T2 − T1) (10.19); dQ = ms dT2 (10.20); dT2/(T2 − T1) = −K dt with K = k/ms (10.21);
    logₑ(T2 − T1) = −Kt + c (10.22); T2 = T1 + C′e^(−Kt) (10.23);
  - the double-walled verification apparatus; the straight log plot (Fig. 10.20);
  - Example 10.8: pan from 94 to 86 °C in 2 min, then 71 to 69 °C: **0.7 min = 42 s** ✓ (the exact exponential
    gives 41.96 s).
- **Cross-reference error (checked on the page image):** "From Eqs. (10.15) and (10.16) we have −ms dT2/dt = …".
  Equations 10.15 and 10.16 are Wien's and Stefan's laws; the derivation combines **(10.19) and (10.20)**.
- **Loose wording:** "The above activity shows that a hot body loses heat to its surroundings **in
  the form of heat radiation**", but a few paragraphs later: "the rate of cooling, due to **conduction, convection,
  and radiation combined**, is proportional to the difference in temperature". Water in a calorimeter cools mostly by
  convection and evaporation. The script uses the second statement.
- **Unclear wording:** in the verification apparatus, T1 is called the temperature "of **hot** water in between the
  double walls". That water is the surroundings and must stay at a steady temperature; calling it hot confuses the
  set-up.
- **Golden film:**
  - **The cooling curve and its straight shadow:** temperature against time (an exponential) beside ln(ΔT) against
    time (a straight line), both computed from one K.
  - **Average method against exact law:** Exercise 10.20 solved both ways side by side (9 min against 10 min; see
    below).

### Summary and Points to Ponder
- Summary 1–11 restate the chapter correctly, apart from the spelling ("Farenheit temperare").
- Point 1 is outdated since 2019 (see 10.1–10.4).
- Point 2 (phases in equilibrium share P and T and differ in molar volume) ✓.
- Point 3 (heat needs a temperature difference) ✓; a good line for the script.
- Points 4 and 5 conflict with the section's forced convection (see 10.9).

### Exercises (recomputed) and the key
- 10.1: neon **−248.58 °C = −415.44 °F**; CO₂ **−56.60 °C = −69.88 °F** ✓.
- 10.2: TA = (4/7) TB ✓ (from 200 A and 350 B; the 350 is lost in the text layer).
- 10.3: **384.8 K** ✓.
- 10.4: (d) **491.69** ✓; (a) see the 2019 note.
- 10.5: TA = **392.69 K**, TB = **391.98 K** ✓; the reason (real gases; extrapolate to zero pressure) ✓.
- 10.6: Δl = **0.0136 cm**; 63.0 cm at 27 °C ✓.
- 10.7: **−68.8 ≈ −69 °C** ✓ (printed as "– 690C" in the text layer).
- 10.8: **1.44 × 10⁻² cm** ✓.
- 10.9: **3.8 × 10² N** (377 N) ✓.
- 10.10: brass 0.21 cm, steel 0.126 cm, total **0.34 cm**; no thermal stress ✓.
- 10.11: **1.47 × 10⁻²** ✓. The key gives no sign; the density **falls** by 1.47 %.
- 10.12: **103 °C** ✓.
- 10.13: **1.5 kg** (1.46 kg) ✓.
- 10.14: **0.43 J g⁻¹ K⁻¹**; "smaller" ✓.
- 10.15: the key's reasoning (rotational modes; chlorine's vibration) ✓; the 2.92 cal figure is about 2 % low (see
  10.6–10.7).
- 10.16: **4.3 g/min** ✓.
- 10.17: **3.7 kg** ✓ using the outer area (0.54 m²). With the inner area (20 cm cube, 0.24 m²) it would be 3.86 kg,
  and 3.79 kg with the geometric mean. The key's choice is unstated; the script should say "using the outer
  surface" so a student who uses the inner surface knows why the answers differ.
- 10.18: **238 °C** ✓.
- 10.19: reasoning (reflectivity; touch; pyrometer; atmosphere; steam's latent heat); no numeric answer.
- 10.20: **9 min** in the key, which is the **average-temperature method** (Example 10.8's method). The exact law
  the chapter derives (Eq. 10.23) gives **10 min**: ln(60/30) = 5K and ln(40/10) = Kt, so t = 2 × 5 = 10 min. The
  temperature range is too wide for the average method. The script must say which method it uses, and the film
  should show both. This is a teaching gem: an approximation that fails visibly.
- **Games:**
  - thermometer maker (choose two fixed points and a liquid; the code shows where it disagrees with a gas
    thermometer);
  - fit the ring (choose the temperature; the ring grows by α);
  - heat ledger (balance heat lost and gained in a calorimeter);
  - phase-map explorer (drag P and T; see the state);
  - which mode? (sort everyday cases into conduction, convection, radiation);
  - cool the cup (predict the time; the exact law and the average method race).

## Predicted faults and their checks

| Fault | Check |
|---|---|
| "6.11 × 10⁻³ Pa" for the triple point copied | Constants register (611.657 Pa); unit sanity check (a triple-point pressure below 1 Pa is flagged) |
| Lead's α as 0.29 × 10⁻⁵ | Constants register; order check (lead expands more than pyrex) |
| "Water has the highest specific heat of all substances" | Overclaim check: "highest" claims need a scope ("of common liquids") |
| Pressure melting as the reason skating works | Misconception register (premelting and frictional heating) |
| "Dark clothes make the body radiate more" | Misconception register (colour ≠ infrared emissivity) |
| 273.16 K called exact today | Dated-facts register (SI 2019) |
| A worked number whose constant is not named (Sun 6060 K needs b = 2.88 × 10⁻³) | Recompute every worked number in code |
| "Eqs. (10.15) and (10.16)", "Table 10.5" for conductivities | Cross-reference check |
| Exercise 10.20 answered 9 min by the exact law | Method check: the answer's method named; exact and approximate both computed |
| Two values of Lf or of s(water) narrated as "the" value | Constants register (one sourced value; per-exercise given data marked) |
| Convection defined two ways | Definition register (one definition per term per course) |
| "–690C" read from the key | Degree-sign detector in the reading layer |
| Trade winds "from north-east" for the whole earth | Hemisphere qualifier; cross-book claims store with Geography |
| Charles born 1747; Boyle "English" | Science-timeline register |

## Tools and BIE status
- **Planck and Stefan–Boltzmann block** (spectral curves, Wien peak, total power, emissivity): a few lines of numpy;
  MISSING as a block.
- **1D/2D heat-equation solver** (transient and steady state; composite rods; the cooling of a body; insulation
  layers): numpy finite differences; MISSING. It serves this chapter, Geography (earth's interior heat, land and sea
  heating) and Chemistry (calorimetry).
- **Water and CO₂ properties** (density against T for the 4 °C anomaly, vapour-pressure curve, phase diagram,
  latent heats): **CoolProp** (MIT licence, to be recorded and pinned) or the IAPWS-95 formulation. The Python
  `iapws` package is GPL-3.0, so it needs Navin's licence decision; CoolProp avoids that. MISSING.
- **Unit and scale converter** (K, °C, °F; Pa, bar, atm, torr; cal and J): in the unit register proposed in
  Chapter 9; MISSING.
- **Small 2D flow solver** for convection cells (sea breeze; a heated pan): the same solver proposed in Chapter 9;
  MISSING.
- **Particle simulator** (temperature as motion; expansion; melting; conduction along a chain): proposed in Physics
  5, 7 and 9 and Geography 2; MISSING. This chapter needs it in almost every scene.
- **Degree-sign detector and split-number joiner** for the reading layer ("– 690C"; "350" on its own line):
  MISSING; add to the font-map detector.
- **Method-aware answer check** (a key's answer recomputed by both the exact law and the textbook approximation,
  flagging which one matches): MISSING; Exercise 10.20 is a clean test case.

## New line kinds from this chapter
1. **Particles that jiggle harder** (temperature as motion).
2. **Lines that meet below zero** (gas lines extrapolated to absolute zero).
3. **Scales side by side** (K, °C, °F).
4. **A lattice that breathes** (expansion).
5. **The 4 °C turnover** (water's anomaly in a lake).
6. **Two bars that balance** (calorimetry ledger).
7. **Plateaus on a climb** (heating curve with latent heat).
8. **A map of phases** (P–T diagram with a moving state).
9. **Energy hand to hand** (conduction along a chain; the composite rod's profile).
10. **A loop of rising and sinking** (convection cells; sea and land breeze).
11. **A rainbow that slides** (blackbody curves and Wien's law).
12. **A curve and its straight shadow** (exponential cooling and its log plot).
13. **Approximation against exact** (Exercise 10.20, average method against the exponential).

Families:
- 1, 4, 9 join **"Kan-drishya"** (molecules as countable things), from the particle simulator.
- 6 and 7 join **"Hisaab-kitaab wale chakra"** (energy ledgers).
- 8 and 11 join **"Asli niyam se chalti cheezein"**, drawn from property data and the Planck formula.
- 10 joins **"Asli niyam se chalti cheezein"** too, from the flow solver.
- 2, 12 and 13 join **"Model aur asli duniya"** (an idealisation, and where it bends).
- 3 joins **"Samaanta"** (the same quantity in different units).

## Ideas this chapter gave
- **One heat solver, three subjects.** Conduction, insulation, cooling and the earth's heat flow are the same
  equation. One tested solver serves Physics 10, Geography's interior and atmosphere chapters, and Chemistry's
  calorimetry.
- **Approximations should be shown failing.** Exercise 10.20's 9 against 10 minutes is the clearest case in the
  Physics books so far. A "method check" that recomputes keys by both routes turns such gaps into lessons instead of
  silent mismatches.
- **Dated facts need a register.** The 2019 SI change makes "273.16 K is exact" outdated in a 2026–27 reprint. A
  dated-facts register (claim, the year it changed, the source) lets the script teach the book's version honestly
  and add the update in one line.
- **Units hide errors.** The triple-point pressure is wrong by 10⁵ only because of its unit (Pa for bar). A unit
  sanity check (a known quantity's magnitude in each unit) would catch it automatically.

All numbers above were recomputed in Python from the book's data (`kinds/calc/keph203.py`).
