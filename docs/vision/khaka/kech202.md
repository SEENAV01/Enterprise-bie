# Khaka: Chemistry 11, Unit 8, Organic Chemistry: Some Basic Principles and Techniques (kech202)

Read fully on 4 December 2026, by OCR: the chapter's body text has almost no text layer.
- 39 pages; 17 figures:
  - wedge-and-dash methane (8.1);
  - molecular models (8.2);
  - methyl carbocation and carbanion (8.3);
  - hyperconjugation orbitals (8.4);
  - distillation: simple, fractional, columns, reduced pressure, steam (8.5–8.9);
  - differential extraction (8.10);
  - column and thin-layer chromatography (8.11–8.12);
  - paper chromatography (8.13);
  - C/H estimation (8.14);
  - Dumas (8.15);
  - Kjeldahl (8.16);
  - Carius (8.17).
- 4 tables: common names (8.1), straight-chain alkanes (8.2), alkyl groups (8.3), functional groups and their
  prefixes and suffixes (8.4).
- 24 problems; 40 exercises.

## Reading findings
- **The whole chapter is drawn as outlines.** pdftotext finds 25–164 words on 37 of 39 pages (a text page holds
  500–600). What it does find is headings and formula fragments ("ch ch ch ch"). OCR at 250 dpi gave 15,824 words.
  This is the second chapter after Physics 7 where most of the content is invisible to a text reader. The page
  word-count guard must run first, or BIE would believe this chapter has almost nothing in it.
- **Structural formulas defeat OCR.** Bond-line drawings, wedges, curved arrows and resonance structures come out as
  noise ("H- a § —H po=e"). Subscripts are lost (C₂H₆ → "C,H,"). For this chapter the figure and formula reading (2b)
  is not optional: the problems' questions and answers are structures.
- **Every problem's structure is lost:** "Problem 8.4 Expand each of the following condensed formulas … Solution"
  has neither the formulas nor the answers in text or OCR. A formula-recognition step (image to SMILES; tools such as
  DECIMER or MolScribe, licences to check) or a careful page-image read is needed, then RDKit to verify.
- **OCR's own losses:** oxidation states "(II)" for "(III)" in the Prussian-blue paragraph; "1,0," for I₂O₅;
  "1MH,SO," for 1 M H₂SO₄. The chemistry checks (atom balance, oxidation numbers) catch most of them.

## What kind of chapter this is
**The toolkit for all of organic chemistry.**
- Hybridisation and bonds.
- Ways to draw a molecule (complete, condensed, bond-line, wedge-and-dash, models).
- Classification and IUPAC naming; isomerism.
- Reaction basics: bond cleavage (heterolytic and homolytic), carbocations, carbanions, free radicals, nucleophiles and
  electrophiles, curved arrows.
- Electron displacement effects (inductive, resonance and mesomeric, electromeric, hyperconjugation).
- Purification (sublimation, crystallisation, distillation in four kinds, extraction, chromatography in four kinds).
- Qualitative analysis (Lassaigne) and quantitative analysis (C/H, Dumas, Kjeldahl, Carius, S, P, O).

A golden film must:
- draw every molecule from a **verified structure** (RDKit from SMILES), never by hand;
- make **curved arrows move real electron pairs** on real atoms;
- make the **lab techniques** run as apparatus scenes with the physics right (boiling points, partition, R_f).

## Section by section

### Opening, 8.1–8.2: history and bonding
- **Book content:** catenation; organic compounds in life and materials; vital force ("**Berzilius**"); Wöhler's urea
  (1828); Kolbe's acetic acid (1845); Berthelot's methane (1856); sp³/sp²/sp and s-character; π bonds and restricted
  rotation; Problems 8.1–8.3.
- **Name register:** the Swedish chemist is **Berzelius** (Jöns Jacob Berzelius).
- **Golden film:**
  - **Wöhler's moment:** an inorganic salt in a flask becomes urea; the vital-force idea cracks ("Itihaas ka dawa",
    sourced dates).
  - **s-character dial:** sp³ → sp² → sp; the orbital shortens toward the nucleus, bond length shrinks and
    electronegativity rises (numbers from a data block).
  - **Restricted rotation:** turning one CH₂ of ethene breaks the side-by-side p overlap (computed overlap shown as a
    fading bar).

### 8.3 Structural representations
- **Book content:** complete, condensed and bond-line formulas; wedge-and-dash; framework, ball-and-stick (and
  ball-and-spring for multiple bonds) and space-filling models; Problems 8.4–8.6.
- **Golden film:** **one molecule, five drawings**: 2-bromobutane morphs from Lewis to complete to condensed to
  bond-line to 3D, the atoms staying in place so the learner sees that each is the same molecule. All from one RDKit
  molecule.

### 8.4 Classification; 8.5 IUPAC nomenclature
- **Book content:**
  - acyclic, alicyclic and aromatic (benzenoid, heterocyclic); functional groups; homologous series;
  - trivial names (citric acid from citrus, formic acid from *formica*, buckminsterfullerene from Fuller's domes);
  - paraffin ("little affinity");
  - straight-chain names; alkyl groups (Me, Et, Pr, Bu; iso-, sec-, tert-, neopentyl);
  - the branched-alkane rules (longest chain, lowest locants, alphabetical order, di/tri ignored, iso- and neo- counted);
  - the functional-group priority order; polyfunctional and unsaturated names; benzene derivatives (o-, m-, p-; lowest
    locants);
  - Problems 8.7–8.10.
- **Checked:** worked names agree with the rules: 6-ethyl-2-methylnonane, 3-ethyl-6-methyloctane,
  7-hydroxyheptan-2-one, 3-bromoprop-1-ene, ethane-1,2-diol.
- **Small slips:** "heterocylic", "comounds", "hetrocyclic", "substitutents".
- **Golden film:**
  - **Naming as a procedure:** the longest chain lights, numbering runs from both ends with the locant sets compared,
    substituents sort alphabetically, and the name assembles piece by piece. OPSIN (MIT) parses the final name back to a
    structure, so the film can never show a name that does not match its drawing.
  - **Priority ladder:** when two groups meet, the higher one takes the suffix and the other becomes a prefix.

### 8.6 Isomerism
- **Book content:** structural isomerism (chain, position, functional group, metamerism); stereoisomerism (geometrical
  and optical, named only).
- **Golden film:** **same formula, different molecules**: C₄H₁₀O as a set of cards (alcohols and ethers), each
  generated and verified by RDKit (enumeration of isomers is code). The flow chart of kinds becomes a
  classification tree.

### 8.7 Fundamental concepts in organic reaction mechanism
- **Book content:**
  - substrate and reagent; heterolytic cleavage (carbocations: planar, sp², 3° > 2° > 1° > methyl) and carbanions
    (pyramidal, sp³); homolytic cleavage (fish-hook arrows; free radicals, 3° > 2° > 1°);
  - nucleophiles and electrophiles; curved-arrow rules;
  - inductive effect (dies after about three bonds; −I and +I groups);
  - resonance (benzene 139 pm; nitromethane; rules for contributors; resonance energy); the mesomeric effect (+R, −R);
    conjugation;
  - electromeric effect (+E, −E; temporary);
  - hyperconjugation (the ethyl cation; partial ionic C–H);
  - reaction types (substitution, addition, elimination, rearrangement);
  - Problems 8.11–8.19.
- **Internal contradiction (book):** right after classifying reactions as heterolytic ("ionic or heteropolar or just
  polar reactions"), a paragraph says "**Ions are generally not formed in the reactions of organic compounds.
  Molecules as such participate in the reaction.**" It then defines substrate and reagent a second time. It is an old
  paragraph left in during an edit (the same definition already opens §8.7). The script teaches polar reactions with
  ionic intermediates and does not repeat that sentence.
- **Small slips:** "sextext", "polarlisation", "Eelctromeric", "electomeric".
- **Golden film:**
  - **Curved arrows that carry electrons:** every arrow moves a visible electron pair from a lone pair or bond to its
    target, and the formal charges update by code (atoms counted, charges conserved).
  - **Three intermediates, three shapes:** a planar carbocation with an empty p orbital, a pyramidal carbanion with a
    lone pair, and a radical with one electron, each built in 3D from computed geometry.
  - **Inductive fade:** δ+, δδ+, δδδ+ shrinking along a chain (bars that halve).
  - **Resonance as one hybrid:** benzene's two Kekulé drawings flicker and settle into the hybrid with equal 139 pm
    bonds (the numbers on the bonds). Contributors are drawn as ideas, the hybrid as the real thing.
  - **Hyperconjugation:** the C–H σ orbital turning into line with the empty p orbital and sharing its density; tert-butyl
    with nine C–H bonds against methyl with none.

### 8.8 Purification
- **Book content:**
  - sublimation; crystallisation (mother liquor, charcoal, mixed solvents);
  - distillation: simple, fractional (theoretical plates; crude oil), reduced pressure (glycerol from spent lye), steam
    (aniline);
  - differential extraction;
  - chromatography: adsorption (column; TLC with R_f, UV, iodine, ninhydrin) and partition (paper);
  - purity by sharp melting or boiling points.
- **Book error in a caption:** Fig. 8.8, "A liquid boils at a temperature below its **vapour pressure** by reducing the
  pressure". A temperature cannot be below a pressure. Meant: below its normal boiling point, because it boils when its
  vapour pressure equals the reduced external pressure. A dimension check on prose comparisons ("temperature below
  … pressure") would catch it.
- **Golden film:**
  - **Steam distillation's trick:** two vapour pressures stack until their sum reaches the atmosphere, so the mixture
    boils below 373 K (vapour-pressure curves computed, for example aniline and water).
  - **Fractional column:** vapour rises through plates; at each plate it condenses and re-boils, getting richer in the
    low-boiling liquid (a computed McCabe–Thiele-style staircase drawn as the column itself).
  - **TLC:** spots climb with the solvent front; R_f = x/y computed live; a colourless spot appears under UV.

### 8.9 Qualitative analysis; 8.10 Quantitative analysis
- **Book content:**
  - C and H with CuO (lime water; anhydrous CuSO₄);
  - Lassaigne's test (N as Prussian blue; S with lead acetate or nitroprusside; N + S as blood-red thiocyanate;
    halogens with AgNO₃ after boiling with HNO₃; P with ammonium molybdate);
  - quantitative estimation: C/H (Problem 8.20), Dumas (8.21), Kjeldahl (8.22; not for nitro, azo or ring N), Carius
    halogen (8.23), sulphur (8.24), phosphorus (as the phosphomolybdate, M = 1877, or Mg₂P₂O₇, M = 222), oxygen
    (Unterzaucher: 2C + O₂ → 2CO ×5; I₂O₅ + 5CO → I₂ + 5CO₂ ×2; 32 g O₂ → 88 g CO₂);
  - CHN analysers (1–3 mg).
- **Recomputed:**
  - **Problem 8.20:** C 21.95 %, H 4.58 % ✓.
  - **Problem 8.21:** V(STP) = 41.9 mL; N = 17.46 % ✓ (the same 17.46 % from pV = nRT directly).
  - **Problem 8.22:** 56.0 % ✓.
  - **Problem 8.23:** Br 34.04 % ✓.
  - **Problem 8.24:** S 42.10 % ✓.
  - The phosphomolybdate's molar mass is 1876.5 (book 1877) ✓.
  - The Unterzaucher scheme's ratio (one O₂ to two CO₂) ✓.
- **Convention register:** the Dumas working uses 760 mm and 22,400 mL at STP (the old 1 atm STP), consistent within
  itself. Other places in the chemistry books use the IUPAC STP (1 bar, 22.7 L). The convention register records both,
  and the script names which STP it uses each time.
- "emperical" (empirical).
- **Golden film:**
  - **Lassaigne's test as a decision tree:** the sodium fusion extract splits into four tubes, each with its colour
    (Prussian blue, black PbS, violet, blood red, white/pale yellow/yellow AgX), and each colour is tied to its ion and
    equation.
  - **The Dumas tube:** gas bubbles up through KOH, CO₂ disappears, N₂ collects; the volume is corrected to STP on
    screen (each correction step one move).
  - **Kjeldahl as accounting:** acid taken, acid left, acid used by NH₃, then N, as a ledger (the "Hisaab-kitaab"
    family).

### Summary
- Consistent with the body. "complimentary pairs" (complementary). The list of purification methods leaves out
  crystallisation, which the body teaches.

### Exercises (recomputed where numeric)
- 8.5: (a) 2,2-dimethylpentane; (b) 2,4,7-trimethyloctane (lower locants); (c) 2-chloro-4-methylpentane;
  (d) but-3-yn-1-ol.
- 8.20(b): +I effect lowers acidity: CH₃CH₂COOH > (CH₃)₂CHCOOH > (CH₃)₃CCOOH ✓.
- 8.27: camphor sublimes, calcium sulphate does not; so sublimation.
- 8.29: CCl₄ gives no AgCl precipitate (covalent C–Cl, no free Cl⁻).
- **8.32:** 0.20 g with 69 % C and 4.8 % H gives **0.506 g CO₂** and **0.0864 g H₂O**.
- **8.33:** acid taken 25 mmol; left 15 mmol (by 30 mmol NaOH); used 10 mmol H₂SO₄ = 20 mmol NH₃; **N = 56 %**.
- **8.34:** **Cl = 37.57 %**.
- **8.35:** **S = 19.60 %**.
- 8.36: "hydridised" (hybridised); C2–C3 in CH₂=CH–CH₂–CH₂–C≡CH is sp²–sp³.
- 8.40: "the best and latest technique": chromatography (the book's own absolute; fine for the exam).
- Structure-based exercises (8.1–8.4, 8.6–8.19, 8.37–8.39) need the page images; their structures are not in text.
- **Games:**
  - name-it race (OPSIN checks the learner's name);
  - curved-arrow puzzle (drag the arrow; code checks electrons and charges);
  - Lassaigne colour lab;
  - R_f measuring.

## Predicted faults and their checks

| Fault | Check |
|---|---|
| The chapter read as nearly empty (outlined text) | Page word-count guard; OCR route |
| A structure drawn by hand with the wrong valence | Every structure from SMILES through RDKit (valence and charge sanitised) |
| A name that does not match its drawing | OPSIN round trip (name → structure → compare) |
| A curved arrow moving electrons that are not there | Arrow-electron bookkeeping (each arrow starts at a lone pair or bond; formal charges recomputed) |
| "Ions are not formed in organic reactions" repeated | Internal-contradiction check |
| Fig. 8.8's caption copied | Dimension check on comparisons in prose |
| STP mixed between 22.4 L and 22.7 L | Convention register |
| Lassaigne colours swapped | A small sourced table of test colours |
| "Berzilius" | Name register |

## Tools and BIE status
- **RDKit** (BSD) for structures, 2D and 3D coordinates, isomer enumeration: IN BIE (the film stage draws RDKit 3D
  molecules), so this chapter is close to INTEGRATED for drawing. Naming and arrows are missing.
- **OPSIN** (MIT; name to structure): proposed earlier; MISSING.
- **Formula image recognition** (image to SMILES: DECIMER, Apache-2.0, or MolScribe, MIT; licences to confirm):
  MISSING. Needed to read this chapter's problems at all.
- **Curved-arrow engine** (electron-pair moves on an RDKit molecule with formal charges): MISSING. It is the "curved
  arrow saancha" named in the first analysis.
- **Vapour-pressure and distillation block** (Antoine data; steam distillation; the fractional column): MISSING.
- **Page word-count guard and OCR route:** MISSING (proposed in Physics 7; this chapter makes it urgent).

## New line kinds from this chapter
1. **One molecule, many drawings** (morph between representations).
2. **Name built by procedure** (chain, locants, alphabetical order).
3. **Isomer card set** (same formula, enumerated).
4. **Arrow that carries a pair** (curved-arrow mechanics).
5. **Shape of an intermediate** (planar, pyramidal, radical).
6. **Fading effect along a chain** (inductive).
7. **Contributors against hybrid** (resonance).
8. **Two vapour pressures stack** (steam distillation).
9. **Column of plates** (fractional distillation).
10. **Spot and front** (R_f).
11. **Test-tube decision tree** (Lassaigne).
12. **Analysis ledger** (Kjeldahl, Dumas, Carius).

Families:
- 1–7 are in **"Molecule ka aakaar aur orbital"** and **"Reaction aur equilibrium"**.
- 8–10 are in **"Prayog aur upkaran"**.
- 11 is in **"Vargikaran aur pehchaan"**.
- 12 is in **"Hisaab-kitaab wale chakra"**.

## Ideas this chapter gave
- **Reading is the first gate, again, and harder here.** A chapter whose content is pictures of formulas needs
  formula recognition before any script. The order for padav 2b: page word-count → OCR for prose → image-to-SMILES for
  structures → RDKit verification.
- **Organic chemistry is the most code-checkable chapter so far.** Structures (RDKit), names (OPSIN), arrows (electron
  bookkeeping) and analysis sums (arithmetic) can all be verified, so a golden organic film can be held to near-zero
  factual faults.
- **Edited textbooks keep old paragraphs.** The "ions are not formed" paragraph and the second definition of substrate
  are leftovers inside one section, like the Summary orphans elsewhere. The contradiction check should compare claims
  within a section as well as across chapters.

All numbers above were recomputed in Python.
