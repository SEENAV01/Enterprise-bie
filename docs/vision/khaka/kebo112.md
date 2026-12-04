# Khaka: Biology 11, Chapter 12, Respiration in Plants (kebo112)

Read fully on 5 December 2026; the ATP balance sheet and the RQ were recomputed in Python.
- 13 pages; 6 figures: glycolysis (12.1); anaerobic pathways (12.2); the citric acid cycle (12.3); the electron
  transport system (12.4); ATP synthesis in mitochondria (12.5); interrelations of metabolic pathways (12.6).
- No tables. 12 exercises.

## Reading findings
- **Pathway figures fall into the text:** the glycolysis chain (Fig. 12.1) and the citric-acid cycle (Fig. 12.3) run as
  long lines of labels in the middle of paragraphs; the TCA summary equation is broken ("2 + FADH2 + ATP"). The
  label-run detector must route them out, and the equations must come from the formula register.
- **Small caps split:** "12.1 D O PLANTS BREATHE?", "12.2 G LYCOLYSIS".
- Typos: "Diagramatic", "H20" (with a zero) in the Fig. 12.6 caption, "respiratory substances" for substrates.

## What kind of chapter this is
**How cells get usable energy out of food.** Why plants manage without lungs; glycolysis; fermentation; aerobic
respiration (pyruvate oxidation, the TCA cycle, the electron transport system, oxidative phosphorylation); the ATP
balance sheet; the amphibolic pathway; the respiratory quotient.

A golden film must:
- keep a **running ledger** of carbons, NADH, FADH₂, ATP and CO₂ from glucose to the end, computed by the stage model
  (the same engine as the Calvin cycle in Chapter 11);
- put the **electron transport chain on the same redox ladder** as the Z scheme, so the two chapters use one picture and
  one sign convention;
- show **where each step happens** (cytoplasm, matrix, inner membrane) with the cell zoomed in.

## Section by section

### Introduction; do plants breathe?
- **Book content:** energy from oxidising food; autotrophs and heterotrophs; "ultimately all the food that is respired
  … comes from photosynthesis"; respiration as breaking C–C bonds by oxidation, step by step, energy trapped as ATP
  (the energy currency); carbon skeletons for biosynthesis; plants exchange gases through stomata and lenticels
  without special organs, for three reasons (each part handles its own needs; low demand; short diffusion
  distances); combustion of glucose.
- **Qualifier:** "ultimately all the food … comes from photosynthesis" has the same exception as Chapter 11
  (chemosynthetic communities). One line in the claims store covers both chapters.
- **Golden film:**
  - **Why a tree needs no lungs:** a cut-away stem and leaf showing living cells near the surface, air spaces in
    parenchyma, lenticels and stomata; oxygen diffusing short distances, computed with a diffusion model.
  - **Burn or step down:** glucose burnt in one flash (all heat) beside the cell's staircase of small steps, with ATP
    caught at some of them.

### 12.2 Glycolysis
- **Book content:** Embden, Meyerhof and Parnas (the EMP pathway); in the cytoplasm of all organisms; sucrose split by
  invertase; hexokinase; ten reactions; ATP used at two steps; NADH formed at PGAL → BPGA; ATP made at BPGA → PGA and
  PEP → pyruvate; "Can you then calculate how many ATP …".
- **Error:** "Glucose and fructose are phosphorylated to give rise to **glucose-6-phosphate** by the activity of the
  enzyme hexokinase. This phosphorylated form of glucose then isomerises to produce fructose-6-phosphate." Fructose is
  phosphorylated to **fructose-6-phosphate** (by hexokinase or fructokinase), not to glucose-6-phosphate; only glucose
  gives glucose-6-phosphate. The script must say "glucose se glucose-6-phosphate, fructose se fructose-6-phosphate".
- **Qualifier:** "In anaerobic organisms, it is the only process in respiration." Some anaerobes respire with other
  final electron acceptors (nitrate, sulphate) and have electron transport chains. "Kai anaerobic jeevon mein" is
  safer.
- **Golden film:**
  - **Ten steps with a ledger:** glucose (6 C) split into two 3-carbon pieces; counters show −2 ATP, then +4 ATP and
    +2 NADH; the net +2 ATP computed, not typed.

### 12.3 Fermentation
- **Book content:** yeast (pyruvic acid decarboxylase, alcohol dehydrogenase → ethanol and CO₂); lactic acid in some
  bacteria and in working muscle (lactate dehydrogenase); NADH reoxidised; "less than seven per cent of the energy in
  glucose is released"; yeast dies at about 13 % alcohol.
- **Number to qualify:** with standard free-energy values, lactic fermentation releases about 7 % of glucose's energy
  and alcoholic fermentation about 8 %; only about 2 % ends up in ATP. "Less than seven per cent" is close for lactic
  fermentation only. The values need a sourced entry in the constants register before narration.
- **Golden film:**
  - **Why fermentation must recycle NADH:** the NAD⁺ pool draining during glycolysis and refilled by making ethanol or
    lactate, shown as a tank level; without it glycolysis stops.

### 12.4 Aerobic respiration
- **Book content:** pyruvate into the mitochondrion; pyruvate dehydrogenase (Mg²⁺, NAD⁺, CoA) → acetyl CoA + CO₂ +
  NADH; the TCA cycle (Krebs): citrate, isocitrate, two decarboxylations, α-ketoglutarate, succinyl-CoA, GTP → ATP, three
  NADH and one FADH₂ per turn, OAA regenerated; "eight molecules of NADH + H⁺ and two of FADH₂ … besides just two
  molecules of ATP"; the ETS (complexes I–IV, ubiquinone, cytochrome c, cytochrome c oxidase with cytochromes a and a₃
  and two copper centres); ATP synthase (complex V; F1 and F0); "NADH gives rise to 3 molecules of ATP, … FADH₂ … 2";
  "For each ATP produced, 4H⁺ pass through F0"; oxygen as the final hydrogen acceptor; oxidative phosphorylation.
- **Within-chapter inconsistency (computed):** the chapter gives both **"4 H⁺ per ATP"** and **"3 ATP per NADH, 2 per
  FADH₂"**. The chain pumps 10 H⁺ per NADH and 6 per FADH₂; at 4 H⁺ per ATP that is **2.5 ATP per NADH and 1.5 per
  FADH₂**, the values used in current textbooks. The 3 and 2 are older whole-number values. The script must pick one set
  and say which; the film computes yields from the proton counts.
- **Notation:** "FAD⁺" (twice) is wrong; the oxidised form is FAD, reduced FADH₂.
- **Plants and GTP:** "During the conversion of succinyl-CoA to succinic acid a molecule of GTP is synthesised … GTP
  is converted to GDP with the simultaneous synthesis of ATP". In plants this step makes **ATP directly**; GTP is the
  animal (mammalian) version. In a chapter titled "Respiration in Plants" the script should say so.
- **Counting:** "eight molecules of NADH + H⁺" counts the mitochondrial NADH only (2 from pyruvate oxidation and 6 from
  the cycle); with glycolysis's 2 it is 10 per glucose. The ledger should show both numbers with their places.
- **Wording:** "Krebs' cycle which is also called as aerobic respiration": aerobic respiration is the cycle plus the
  electron transport chain, not the cycle alone.
- **Golden film:**
  - **Inside the mitochondrion:** matrix (pyruvate oxidation and the cycle) and inner membrane (the chain and ATP
    synthase) labelled; the ledger counters continuing from glycolysis.
  - **The chain on the ladder:** NADH at the top of the same redox ladder used for photosynthesis, electrons stepping
    down through complexes I, III and IV to O₂; protons pumped at each complex (counts shown); FADH₂ entering lower,
    at complex II.
  - **The turbine:** ATP synthase turning as protons flow back; one ATP per 4 H⁺ (with the source of the number).

### 12.5 The respiratory balance sheet
- **Book content:** four assumptions (a sequential pathway; glycolytic NADH enters the mitochondrion; no
  intermediates withdrawn; glucose only), not valid in a living cell; "there can be a net gain of **38 ATP**"; the
  comparison with fermentation (net 2 ATP).
- **Recomputed:** with 3 and 2 ATP per NADH and FADH₂, the sum is **38** ✓ (2 + 2 ATP from substrate level; 10 NADH ×
  3; 2 FADH₂ × 2). With 2.5 and 1.5 it is **32**, or **30** if glycolysis's NADH enters by the glycerol-phosphate
  shuttle. The book's own 4 H⁺ per ATP points to the lower values. The script should present 38 as the classic
  theoretical maximum and give the modern estimate of about 30–32, with the reason (proton counts).
- **Golden film:**
  - **Two balance sheets:** the 38 sheet and the 30–32 sheet side by side, each line computed from its assumptions; the
    student switches the assumptions and sees the total change.

### 12.6 Amphibolic pathway
- **Book content:** glucose favoured; fats as glycerol (to PGAL) and fatty acids (to acetyl CoA); proteins as amino acids
  entering at pyruvate, acetyl CoA or the cycle; the same intermediates used for synthesis; respiration as amphibolic ✓.
- **Small inconsistency:** "All carbohydrates are usually first converted into glucose before they are used for
  respiration", but 12.2 says fructose enters glycolysis directly (as fructose-6-phosphate). The script uses 12.2.
- **Golden film:**
  - **A two-way road:** the pathway map with arrows that can run in both directions (breakdown and synthesis) at
    acetyl CoA, pyruvate and the cycle's acids.

### 12.7 Respiratory quotient
- **Book content:** RQ = CO₂ evolved / O₂ consumed; carbohydrates 1.0 ✓; tripalmitin 2(C₅₁H₉₈O₆) + 145 O₂ → 102 CO₂ +
  98 H₂O, RQ = **0.70** ✓ (the equation balances: C 102, H 196, O 302 on each side); proteins about 0.9; mixed
  substrates in reality.
- **Term error:** "Calculations for **a fatty acid, tripalmitin**". Tripalmitin is a **fat** (a triglyceride of
  palmitic acid), not a fatty acid. Biology Chapter 9 (Biomolecules) defines both; the term register will flag it.
- **Golden film:**
  - **What is it burning?** a respirometer reading CO₂ out against O₂ in for sugar, fat and protein, the RQ computed
    from the balanced equations by code (the equation balance checker from the Chemistry read).

### Summary and exercises
- The Summary restates the chapter; it adds "germinating seeds" as a place for fermentation ✓.
- Exercises 1–12 are answerable from the text; 7(a) ("aerobic and anaerobic respiration") needs the distinction between
  anaerobic respiration and fermentation, which the chapter blurs. Exercise 8 (the assumptions) is a good place for the
  two-balance-sheet game.
- **Games:**
  - fill the ledger (carbons, ATP, NADH, FADH₂, CO₂ through each stage);
  - where does it happen? (drag each step to cytoplasm, matrix or inner membrane);
  - change the assumptions (watch the ATP total move between 30 and 38);
  - guess the fuel from the RQ.

## Predicted faults and their checks

| Fault | Check |
|---|---|
| Fructose → glucose-6-phosphate | Pathway model check (each substrate's real first product) |
| 3 ATP per NADH beside 4 H⁺ per ATP | Within-chapter numeric consistency (compute yields from proton counts) |
| "38 ATP" taught as the yield | Model-or-fact tag; dated-values register (modern 30–32) |
| GTP in a plant chapter | Organism tag on each pathway step (plant or animal) |
| "FAD⁺" | Notation register |
| "Tripalmitin, a fatty acid" | Term register (Biology Chapter 9) |
| "All carbohydrates first become glucose" against fructose entering directly | Within-chapter consistency check |
| "Glycolysis is the only respiration in anaerobes" | Qualifier register |
| "Less than 7 %" for both fermentations | Constants register (sourced free energies) |
| Two different NADH totals (8 and 10) | Ledger with locations |

## Tools and BIE status
- **Pathway stage model with ledgers** (glycolysis, fermentation, pyruvate oxidation, TCA, ETS; yields from proton
  counts with switchable assumptions): MISSING; the same engine proposed for the cell cycle and the Calvin cycle. This
  chapter is its clearest test (38 against 30–32 must come out of the assumptions, not be typed).
- **Redox ladder** (shared with Chapter 11 and Chemistry Unit 7): MISSING.
- **Chemiosmosis animator** (protons and ATP synthase; shared with Chapter 11): MISSING.
- **Equation balance checker** (from the Chemistry read; prototype in Python): used here for the RQ equations;
  IMPLEMENTED as a prototype only, not in BIE.
- **Diffusion block** (oxygen reaching cells in a stem): MISSING; numpy, shared with Physics 10's heat solver (the
  same equation).

## New line kinds from this chapter
1. **Burn or step down** (combustion against stepwise oxidation).
2. **A tank that must refill** (NAD⁺ recycling in fermentation).
3. **The running ledger** (glucose to CO₂ with every carrier counted).
4. **Down the same ladder** (ETS on the redox scale shared with photosynthesis).
5. **The turbine** (ATP synthase and protons).
6. **Two balance sheets** (38 against 30–32 from stated assumptions).
7. **What is it burning?** (RQ from balanced equations).

Families:
- 3, 6 and 7 join **"Hisaab-kitaab wale chakra"** (ledgers).
- 4 and 5 join **"Sharir ke andar"** and **"Asli niyam se chalti cheezein"**.
- 6 joins **"Model aur asli duniya"** (assumptions against the living cell).
- 1 and 2 join **"Samaanta"** (the same goal reached two ways).

## Ideas this chapter gave
- **Make the model derive the famous number.** "38 ATP" should not be typed into a script; the ledger engine should
  produce 38 under the book's assumptions and 30–32 under modern ones. Then the film can teach both honestly, and an
  exam answer (38) and current science (about 30) do not conflict.
- **Plants and animals differ in small steps.** GTP against ATP at succinyl-CoA is minor, but the chapter is about
  plants. An organism tag on each pathway step lets BIE keep plant chapters plant-correct.
- **Photosynthesis and respiration should share their machinery on screen.** The same redox ladder, the same proton
  animator and the same ledger engine serve Chapters 11 and 12; students then see them as mirror images.
