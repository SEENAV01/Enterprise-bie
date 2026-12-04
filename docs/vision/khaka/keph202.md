# Khaka: Physics 11, Chapter 9, Mechanical Properties of Fluids (keph202)

Read fully on 4 December 2026; the answer key (keph2an) checked against recomputation.
- 22 pages; 21 figures:
  - normal force and the pressure gauge (9.1);
  - Pascal's prism (9.2);
  - a fluid column (9.3);
  - hydrostatic paradox (9.4);
  - barometer and manometer (9.5);
  - Pascal's transmission and the hydraulic lift (9.6);
  - streamlines (9.7–9.8);
  - Bernoulli's pipe (9.9);
  - Torricelli (9.10);
  - Magnus effect and aerofoil (9.11);
  - viscous layers (9.12–9.13);
  - surface molecules (9.14);
  - film (9.15);
  - balance (9.16);
  - drops on leaf and plastic (9.17);
  - drop, cavity, bubble (9.18);
  - capillary (9.19);
  - exercise figures (9.20–9.21).
- 3 tables: 9.1 densities (an image); 9.2 viscosities; 9.3 surface tensions with heats of vaporisation.
- 10 examples; 8 Points to Ponder; 20 exercises.

## Reading findings
- **Table 9.1 is an image** (only its STP footnote is text). It needs OCR or the page image.
- **The contents list "Additional exercises" and "Appendix"**, which the rationalised chapter no longer has (stale
  contents; the orphan detector covers the chapter's own contents list too).
- Exponents lost in a worked line: "(10 kg m-3)" for 10³ kg m⁻³ in the capillary example.
- Greek in the Summary falls back to Latin letters: "P = Pa + rgh", "6phav" (ρ, π, η lost; the Symbol-font loss).

## What kind of chapter this is
**Fluids at rest, fluids in motion, and fluid surfaces.**
- Pressure and Pascal's law; pressure with depth; the hydrostatic paradox; barometer and manometer; hydraulic machines.
- Streamlines; continuity; Bernoulli; Torricelli; dynamic lift (Magnus effect, aerofoil).
- Viscosity; Stokes' law and terminal velocity.
- Surface energy and tension; contact angle; drops and bubbles; capillary rise.

A golden film must:
- simulate flow so streamlines and speeds are computed (continuity and Bernoulli visibly hold);
- keep the **molecular picture** (surface molecules missing neighbours) beside the macroscopic laws;
- show pressure as a **scalar at a point** (arrows only on surfaces, normal to them).

## Section by section

### 9.1–9.2 Pressure; Pascal's law; depth; atmospheric and gauge pressure; hydraulics
- **Book content:**
  - fluids flow and resist shear very little ("about million times smaller than that of solids");
  - the needle and the spoon; the elephant on the plank;
  - normal forces on a submerged surface; the ideal pressure gauge; P = F/A as a scalar;
  - density and relative density; Table 9.1 (STP = 0 °C and **1 atm**);
  - Example 9.1 (femurs);
  - Pascal's law (prism proof; the same pressure at the same height);
  - P = Pa + ρgh; Example 9.2 (swimmer); the hydrostatic paradox;
  - Torricelli's barometer (76 cm Hg; 1 torr = 133 Pa; bar and millibar);
  - the open-tube manometer;
  - Example 9.3 (a uniform atmosphere would be 8 km high); "a drop … by 10 mm or more is a sign of an approaching
    storm";
  - Example 9.4 (submarine window);
  - Pascal's transmission; the hydraulic lift and brakes; Examples 9.5 and 9.6.
- **Recomputed:**
  - **Example 9.1:** 400 N/20 cm² = 2 × 10⁵ Pa ✓.
  - **Example 9.2:** 2.01 × 10⁵ Pa ✓; at 1 km the increase is about 100 atm ✓.
  - **Example 9.3:** h = 1.01 × 10⁵/(1.29 × 9.8) = **7,989 m** ✓.
  - **Example 9.4:** ρgh = 1.03 × 10⁷ Pa; absolute 1.040 × 10⁷ Pa ✓. The book's "≈ 104 atm" and "≈ 103 atm" treat
    10⁵ Pa as 1 atm. In true atmospheres they are **102.7** and **101.7 atm**. A small slip; the script says "lagbhag
    100 atm". F = 4.12 × 10⁵ N ✓.
  - **Example 9.5:** F₂ = 90 N; L₂ = 0.67 cm ✓.
  - **Example 9.6:** F₁ = 1,470 N; p = 1.87 × 10⁵ Pa, "almost double the atmospheric" ✓.
- **Convention register:** this chapter's STP is 0 °C and 1 atm (22.4 L per mole); chemistry also uses the IUPAC STP
  (1 bar, 22.7 L). The register records both (noted since Chemistry 1).
- **Golden film:**
  - **Pressure at a point:** a tiny cube in a liquid with equal arrows on all six faces; turned any way, the arrows stay
    equal (Pascal); moved deeper, all arrows lengthen together (ρgh computed).
  - **Hydrostatic paradox:** three oddly shaped vessels filling to one level, with a pressure gauge at the same depth in
    each reading the same number.
  - **Barometer:** the mercury column falls to 76 cm, leaving a near-vacuum; the same with water would need 10.3 m
    (and Pascal's wine 10.5 m, exercise 9.6), drawn to scale.
  - **Hydraulic lift:** a small piston pushed far, a big piston rising a little, volumes equal (colour slices), forces
    in the ratio of areas.

### 9.3 Streamline flow
- **Book content:** steady flow; streamlines (tangents give velocity; they never cross); continuity A·v = constant;
  critical speed and turbulence (white-water rapids); laminar against turbulent sketches.
- **Golden film:** **a computed flow through a narrowing pipe** (a simple potential-flow or lattice solver): tracer
  dots speed up where the streamlines crowd; a counter shows A·v the same at three sections. Beyond a critical speed
  the same pipe becomes turbulent (eddies), shown as a different regime.

### 9.4 Bernoulli's principle; Torricelli; dynamic lift
- **Book content:**
  - derivation by the work–energy theorem ("Chapter 6"); P + ½ρv² + ρgh = constant;
  - its limits (no viscosity, incompressible, steady);
  - Torricelli's efflux √(2gh) (and the pressurised-tank case, rocket propulsion);
  - dynamic lift: no spin (symmetric), spin (the Magnus effect, "partly explained" by Bernoulli), the aerofoil
    (streamlines crowd above because of the wing's orientation);
  - Example 9.7 (a Boeing: ∆p and the speed difference).
- **Recomputed:**
  - **Example 9.7:** ∆p = 6.47 × 10³ Pa ✓; (v₂ − v₁)/v_av = ∆p/(ρv_av²) = **0.076 ≈ 8 %** ✓.
- **Stale references:** "the work–energy theorem (**Chapter 6**)" and, in §9.5, "refer back to **Example 6.2**". Work,
  energy and power is Chapter 5 of the rationalised book. It is the renumbering trail again.
- **Good:** the aerofoil paragraph avoids the "equal transit time" myth (it credits the wing's orientation). The script
  must not add that myth back; a misconception-register entry.
- **Golden film:**
  - **Bernoulli as an energy ledger:** at two points of one pipe, three bars (pressure, ½ρv², ρgh) changing height
    while their sum stays fixed (computed).
  - **Torricelli:** jets from holes at different depths, their speeds and ranges computed (the deeper hole spurts
    faster).
  - **Magnus effect:** a spinning ball in a computed airflow curving off its parabola (a cricket swing as the hook,
    with "partly" honest on screen).

### 9.5 Viscosity; Stokes' law
- **Book content:**
  - internal friction; the plate-and-layers picture; the velocity profile in a pipe;
  - η = shear stress/strain rate; "**The SI unit of viscosity is poiseiulle (Pl)**";
  - Table 9.2; blood "thicker" than water; viscosity falls with temperature in liquids and rises in gases;
  - Example 9.8;
  - Stokes' law F = 6πηav; terminal velocity vₜ = 2a²(ρ − σ)g/(9η); Example 9.9.
- **Recomputed:**
  - **Example 9.8:** η = 0.98/(0.085/0.30 × 10⁻³) = **3.46 × 10⁻³ Pa s** ✓.
  - **Example 9.9:** η = 2(2 × 10⁻³)²(7.4 × 10³)(9.8)/(9 × 0.065) = **0.99 Pa s** ✓.
- **Name and unit register:** "poiseiulle" is a misspelling of **poiseuille**. The poiseuille (Pl) is not an
  SI-approved name; the SI unit is the **pascal second (Pa s)**, which the book gives as "other units". The script
  says Pa s first.
- **Constants register (to check against a sourced table):** Table 9.2's **glycerine 830 mPa s at 20 °C** is low
  (common references give about 1,400 at 20 °C; 830 fits about 25 °C). **Honey "200 mPa s"** is far below common
  values (several thousand mPa s). Exercise 9.13 uses 0.83 Pa s for glycerine, so the book is self-consistent; the
  register should note the temperature dependence.
- **Golden film:**
  - **Layers like cards:** the top plate dragging layers whose speeds fall linearly to zero (the profile drawn by
    code); in a pipe the profile becomes a parabola.
  - **Terminal velocity:** a ball dropped in oil; three forces (weight, buoyancy, drag) as arrows growing until they
    balance; the speed–time curve flattening at vₜ (one function drives both).

### 9.6 Surface tension
- **Book content:**
  - why surfaces have extra energy (surface molecules have about half the neighbours; about half the heat of
    vaporisation; water about 40 kJ/mol);
  - the film on a sliding wire (S = F/2l; two surfaces);
  - Table 9.3 (He, O₂, ethanol, water 0.0727, mercury **0.4355** N/m with heats of vaporisation);
  - interface energies; measuring S with a balance;
  - contact angle (Sla cos θ + Ssl = Ssa; lotus leaf obtuse, clean plastic acute; mercury non-wetting; detergents and
    waterproofing);
  - drops and bubbles (spheres minimise area; Pi − Po = 2S/r for a drop, 4S/r for a soap bubble);
  - capillary rise h = 2S cos θ/(ρga) (2.98 cm for a = 0.05 cm);
  - Example 9.10 (a bubble at a capillary's end).
- **Recomputed:**
  - Capillary: 2 × 0.073/(10³ × 9.8 × 5 × 10⁻⁴) = **2.98 cm** ✓.
  - **Example 9.10:** Po = 1.01784 × 10⁵ Pa; excess 146 Pa; Pi = 1.02 × 10⁵ Pa ✓.
- **Internal inconsistency:** Table 9.3 gives mercury's surface tension at 20 °C as **0.4355 N/m**; exercise 9.19 gives
  **0.465 N/m** at 20 °C. Common references give about 0.485 N/m. The table's value looks like a misprint (0.4855
  with a digit lost?). The constants register settles one value with a source.
- **Symbols change meaning:** Pi and Po mean inside and outside of a drop in Eq. 9.23–9.26. At the capillary meniscus
  (Eq. 9.27–9.28) the same letters stand for the air side and the water side, and "P₀ + hρg = Pi" reads as if
  atmospheric pressure sat below the meniscus. The script defines its letters for each picture (the symbol register).
- **Golden film:**
  - **Missing neighbours:** a molecule inside pulled equally all round, a surface molecule pulled only down and
    sideways; the extra energy as a missing-arrow count.
  - **Film on a slider:** pulling the bar adds two surfaces; work = S × 2 × area (computed).
  - **Contact angle on three surfaces:** a drop on lotus, glass and plastic; the three tension arrows at the contact
    line balancing (Young's equation drawn).
  - **Capillary race:** tubes of three radii, water rising to heights in the ratio 1/a; mercury dipping.

### Summary and Points to Ponder
- **Qualifier:** Summary 2, "A liquid is incompressible". The previous chapter computed water's compressibility (1.36 %
  at 3 km). "Lagbhag incompressible" is honest.
- Summary 9, "Though shear strain in a fluid does not require shear stress …", is garbled (a fluid at rest can take no
  shear stress; under shear stress it flows).
- **Cross-reference error:** Point to Ponder 2 points to "the one shown in **Fig. 9.4**" for the fluid element; it is
  Fig. 9.2 (9.4 is the hydrostatic paradox).
- Point 3, "… and hence is a constant with height", is garbled (the density is constant).

### Exercises (recomputed) and the key
- 9.5: **6.2 × 10⁶ Pa** ✓.
- 9.6: wine column **10.5 m** ✓.
- 9.7: about 3 × 10⁷ Pa at 3 km, far below 10⁹ Pa, so suitable ✓ (the key's heading prints "19.7" for 9.7).
- 9.8: **6.92 × 10⁵ Pa** ✓.
- 9.9: specific gravity **0.8** ✓.
- 9.10: **0.221 cm**, with mercury rising on the spirit side ✓.
- 9.13: ∆p = 8ηLQ/(πr⁴) = **975 Pa** (key 9.8 × 10² Pa) ✓; Reynolds number **0.31** (laminar) ✓.
  - **Coverage gap:** Poiseuille's equation and the Reynolds number are **not taught** in the rationalised chapter, but
    the exercise and its key need both. The script must teach them as S-11 content, or the exercise is unanswerable
    from the chapter.
- 9.14: lift **1.5 × 10³ N** ✓.
- 9.16: **0.64 m/s** ✓.
- 9.17: **2.5 × 10⁻² N/m** ✓.
- 9.18: the same 4.5 × 10⁻² N (it depends on the slider's length, not the film's area).
- 9.19: excess **310 Pa**; total 1.0131 × 10⁵ Pa ✓.
- 9.20: soap bubble excess **20 Pa**; the air bubble at 40 cm: **1.06 × 10⁵ Pa** ✓.
- 9.1–9.4 and 9.11–9.12, 9.15 are reasoning questions; their answers come from the text (9.3(e): turbulence sets in at
  a greater speed for the model).
- **Games:**
  - pressure at a point (move the probe; predict the reading);
  - design a hydraulic lift (choose areas for a car's weight);
  - streamline artist (draw a pipe; the code runs the flow);
  - capillary or not (choose liquid and tube).

## Predicted faults and their checks

| Fault | Check |
|---|---|
| "104 atm" from 104 × 10⁵ Pa | Unit conversion done by code (1 atm = 1.013 × 10⁵ Pa) |
| Pressure drawn as one arrow at a point | Film rule: pressure as a scalar; arrows only on surfaces, normal to them |
| The equal-transit-time myth for wing lift | Misconception register |
| "Poiseiulle" as the SI unit | Unit and name register (SI: Pa s) |
| Mercury's surface tension in two values | Constants register (one sourced value) |
| Exercise 9.13 set without Poiseuille's law taught | Coverage check: every exercise's needed law is taught (S-11) |
| "Chapter 6", "Example 6.2", "Fig. 9.4" repeated | Cross-reference check |
| Pi and Po mixed between pictures | Symbol register per scene |
| "A liquid is incompressible" | Qualifier check against the previous chapter's bulk modulus |

## Tools and BIE status
- **2D flow solver** (potential flow for streamlines; a lattice-Boltzmann or vortex method for turbulence and the
  Magnus effect): MISSING. Python options: a small potential-flow code (numpy) and an LBM (MIT-licensed examples
  exist; licence to check).
- **Hydrostatics and capillarity calculators** (pressure at depth, Pascal, capillary rise, Laplace pressure): simple
  numpy; MISSING as a block.
- **Molecular surface picture** (a 2D particle simulation with attraction showing the surface): the particle simulator
  proposed in Physics 5, 7 and Geography 2; MISSING.
- **Coverage check for exercises** (each exercise's needed formula is in the chapter or marked S-11): MISSING; this
  chapter's 9.13 is a clean test case.

## New line kinds from this chapter
1. **Equal arrows on a turning cube** (pressure is the same in all directions).
2. **Same level, odd shapes** (hydrostatic paradox).
3. **Column in balance** (barometer, manometer).
4. **Volume in, volume out** (hydraulic lift).
5. **Crowding streamlines** (continuity).
6. **Three bars, one sum** (Bernoulli).
7. **Jets from different depths** (Torricelli).
8. **Forces that balance into a steady speed** (terminal velocity).
9. **Missing neighbours** (surface energy).
10. **Contact-line balance** (Young's equation).
11. **Rise by thinness** (capillary).

Families:
- 5–8 are in **"Asli niyam se chalti cheezein"**, from a flow solver and the particle simulator.
- 6 is also in **"Hisaab-kitaab wale chakra"** (an energy ledger).
- 9–11 join **"Kan-drishya"** (molecules as countable things).

## Ideas this chapter gave
- **A flow solver is the fluids chapter's backbone**, as the orbit integrator is Gravitation's. Streamlines,
  continuity, Bernoulli, lift and turbulence are one simulation with different settings.
- **Exercises reach past the rationalised text** (Poiseuille and Reynolds here; electrolysis in Chemistry 7). A
  coverage check should list, per exercise, the laws it needs and whether the chapter teaches them.
- **Units carry history:** poise, poiseuille, torr, mm Hg, bar and atm all live in this chapter. A unit register with
  SI status and exact conversions keeps the script and the film consistent.

All numbers above were recomputed in Python from the book's data.
