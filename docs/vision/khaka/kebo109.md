# Khaka: Biology 11, Chapter 9, Biomolecules (kebo109)

Read fully on 4 December 2026.
- 16 pages; 5 figures (9.1 small biomolecules; 9.2 glycogen; 9.3 protein structure levels; 9.4 activation energy;
  9.5 pH, temperature and substrate effects on enzyme activity).
- 5 tables (9.1 elements in crust and body; 9.2 inorganic constituents; 9.3 secondary metabolites; 9.4 average cell
  composition; 9.5 proteins and functions).
- 11 exercises.

## Reading findings
- Tables 9.2, 9.3 and 9.5 interleave with the text; parts of their rows ("Fights infectious agents", "Morphine,
  Codeine, etc.") fall into paragraphs. Use the layout text.
- Figure 9.1's structures (amino acids, sugars, lipids, bases) are images; the text keeps only captions. The chemical
  structures need image reading or, better, BIE's own RDKit drawings from names (OPSIN).

## What kind of chapter this is
**What life is made of, and how its reactions are made fast.**
- Elemental and compound analysis (the acid-soluble pool and the acid-insoluble fraction; ash).
- Small biomolecules (amino acids, lipids, nucleosides and nucleotides); primary and secondary metabolites.
- Macromolecules (proteins, polysaccharides, nucleic acids; lipids in the insoluble fraction because of membranes).
- Protein structure (four levels).
- Enzymes: active site, rates, metabolic pathways, activation energy, the catalytic cycle, factors (temperature, pH,
  substrate concentration, inhibitors), classification, cofactors.

A golden film must:
- draw molecules from verified structures (RDKit), shared with Chemistry 8–9;
- show proteins as real folds (PDB structures: haemoglobin, an enzyme with its active site);
- plot enzyme curves from a model (Michaelis–Menten, a temperature–activity curve), not by hand.

## Section by section

### 9.1 How to analyse chemical composition
- **Book content:**
  - living and non-living matter contain the same elements, with C and H relatively higher in living things (Table
    9.1: H 0.14 against 9.5 %, C 0.03 against 18.5 %, O 46.6 against 65.0 %, Si 27.7 against negligible);
  - grinding in trichloroacetic acid; the acid-soluble pool (filtrate) and the acid-insoluble retentate;
  - wet weight, dry weight, ash;
  - amino acids (α-amino acids as substituted methanes; glycine, alanine, serine; acidic, basic, neutral, aromatic;
    zwitterions);
  - lipids (fatty acids, palmitic 16 C, arachidonic 20 C; saturated and unsaturated; glycerol; mono-, di- and
    triglycerides; oils such as gingelly; phospholipids such as lecithin);
  - nitrogen bases, nucleosides, nucleotides.
- **Small slips:** "phosphorous" (phosphorus). "All the elements present in a sample of earth's crust are also
  present in a sample of living tissue" is broader than the table supports; "most" is safer.
- **Golden film:**
  - **Grind, filter, burn:** a lab sequence with three fractions (filtrate, retentate, ash), each opening into what it
    contains. The two tables appear as bars from their numbers (crust against body, element by element).
  - **Amino acid as a substituted methane:** a central carbon with four arms; swapping the R arm turns glycine into
    alanine into serine (RDKit models); the zwitterion forms as the pH slider moves.

### 9.2 Primary and secondary metabolites
- **Book content:** primary metabolites with known roles; secondary ones in plants, fungi and microbes (alkaloids,
  flavonoids, rubber, essential oils, antibiotics, pigments, scents, gums, spices); Table 9.3; "For reasons that are
  given in **section 9.10**".
- **Stale reference:** section 9.10 does not exist in the rationalised chapter (it ends with enzymes in §9.8; the old
  "living state" sections were removed). The cross-reference check flags it.
- **Golden film:** a plant with its secondary metabolites lighting up where they are made and used (latex, scent,
  colour), each with a human use beside it.

### 9.3 Biomacromolecules
- **Book content:**
  - acid-soluble molecules weigh 18–800 Da; the insoluble fraction holds proteins, nucleic acids, polysaccharides and
    lipids (lipids only because membranes break into insoluble vesicles);
  - Table 9.4 (water 70–90 %, proteins 10–15, carbohydrates 3, lipids 2, nucleic acids 5–7, ions 1);
  - proteins as heteropolymers; essential and non-essential amino acids; Table 9.5; "Collagen is the most abundant
    protein in animal world and … RuBisCO … in the whole of the biosphere";
  - polysaccharides (cellulose a homopolymer of glucose; starch; glycogen; inulin of fructose); "the right end is
    called the reducing end and the left end … the non-reducing end"; starch–iodine blue; cellulose cannot hold I₂;
    chitin;
  - nucleic acids (bases; purines A and G; pyrimidines C, T, U; ribose and 2′-deoxyribose).
- **Wording to fix:** "the right end … reducing, the left end … non-reducing" is a drawing convention. A glycogen
  molecule has **one** reducing end and **many** non-reducing ends (one per branch). The script says it that way;
  the film's glycogen tree shows the branch tips.
- **Golden film:**
  - **Weighing a cell:** Table 9.4 as a filling cell outline (water most, then protein …), computed shares.
  - **Starch against cellulose:** the same glucose units; starch coils into a helix that swallows iodine (blue);
    cellulose stays straight in sheets (no blue). Structures from RDKit and a helix model.
  - **Glycogen's branches:** one reducing end at the root, many ends at the tips, where enzymes work fastest (a
    reason for branching).

### 9.7 Structure of proteins
- **Book content:**
  - "In inorganic chemistry, the structure invariably refers to the molecular formulae (e.g., NaCl, MgCl₂)"; organic
    chemists draw 2D; physicists 3D; biologists four levels;
  - primary (sequence; N- and C-terminus), secondary ("only right handed helices are observed"), tertiary (a "hollow
    woollen ball"), quaternary (haemoglobin α₂β₂).
- **Book wording against science (C, minor):**
  - Inorganic chemists study crystal structures in 3D (Chemistry 4 and Physics both teach 3D arrangements); "invariably
    … molecular formulae" is an old caricature. The script drops the comparison or softens it.
  - "Only right-handed helices": α-helices of L-amino acids are right-handed; left-handed helices are rare but exist
    (for example the polyproline II helix of collagen strands). "Zyadatar" keeps it honest.
- **Golden film:** **four levels with a real protein**: haemoglobin from the PDB (an open database; licence: PDB data
  are free to use). The sequence as beads, helices forming, a chain folding, four chains assembling, each level
  labelled by BIE (S-10).

### 9.8 Enzymes
- **Book content:**
  - almost all enzymes are proteins; ribozymes;
  - the active site; enzymes damaged above about 40 °C; thermophiles' enzymes stable at 80–90 °C;
  - physical against chemical change; Ba(OH)₂ + H₂SO₄ → BaSO₄ + 2H₂O;
  - rate doubles for every 10 °C (rule of thumb);
  - carbonic anhydrase: about 200 H₂CO₃ an hour without the enzyme, about 600,000 a second with it, "about 10 million
    times";
  - metabolic pathways: "Glucose → 2 Pyruvic acid; **C₆H₁₂O₆ + O₂ → 2C₃H₄O₃ + 2H₂O**" (ten steps; lactic acid in
    muscle without oxygen; ethanol in yeast);
  - activation energy and the transition state ("If 'P' is at a lower level than 'S', the reaction is an exothermic
    reaction. One need not supply energy … whether it is an **exothermic or spontaneous** reaction …");
  - the catalytic cycle (ES → EP → E + P; induced fit);
  - factors (optimum temperature and pH; Vmax at saturation; inhibition; competitive inhibition of succinate
    dehydrogenase by malonate);
  - classification ("**6 classes** each with 4–13 subclasses … a four-digit number": oxidoreductases, transferases,
    hydrolases, lyases, isomerases, ligases);
  - cofactors (prosthetic groups such as haem in peroxidase and catalase; coenzymes such as NAD and NADP containing
    niacin; metal ions such as zinc in carboxypeptidase).
- **Recomputed:** 600,000 per second ÷ (200 per hour = 0.0556 per second) = **1.08 × 10⁷**, "about 10 million" ✓. The
  equation balances (C₆H₁₂O₈ on both sides) ✓.
- **Book against science (C items):**
  - **Glycolysis written with O₂.** The equation balances, but glycolysis does not use oxygen: its oxidant is NAD⁺,
    and it runs without oxygen (the same paragraph says lactic acid forms "under anaerobic conditions"). The O₂ in the
    equation plants a wrong idea that Chapter 12 then has to undo. The script writes glucose + 2 NAD⁺ → 2 pyruvate + 2
    NADH, or simply says "without oxygen".
  - **"Exothermic or spontaneous":** an exothermic reaction is not necessarily spontaneous (Chemistry 5 teaches ∆G =
    ∆H − T∆S). A cross-chapter term rule.
  - **"6 classes":** since 2018 the Enzyme Commission lists **7** classes (translocases added). The exam follows the
    book; the register notes the change.
- **Summary error:** "There are 20 types of amino acids and **5 types of nucleotides**". There are five bases, but the
  common nucleotides are eight (four in DNA, four in RNA). The script says "5 bases".
- **Golden film:**
  - **Carbonic anhydrase race:** two flasks; one makes a molecule every 18 seconds, the other 600,000 a second (a
    counter that blurs); the ratio computed.
  - **Activation energy hill:** the uncatalysed path over a high hill, the enzyme's path over a lower one; ∆ between S
    and P unchanged (the enzyme does not change the reaction's energy balance).
  - **Induced fit:** the active site closing around the substrate (a PDB enzyme with its open and closed forms, for
    example hexokinase).
  - **Three curves from models:** activity against temperature (rise, then denaturation), against pH (a peak), against
    substrate (a Michaelis–Menten curve with Vmax and Km marked), each computed, with competitive inhibition shifting
    the curve right while Vmax stays.

### Exercises
- 1: proteins, nucleic acids, polysaccharides (lipids by membrane association).
- 2: tertiary structure (the folded 3D shape).
- 5: a triglyceride is glycerol esterified with three fatty acids.
- 7: alanine (BIE's own RDKit drawing).
- 11: properties of enzymes.
- 3, 4, 6, 8, 9 and 10 are projects. Exercise 10 asks for global cellulose production against paper use; it needs
  sourced figures (net primary production; paper output) before any number is spoken.
- **Games:**
  - build a biomolecule (snap monomers into polymers);
  - enzyme curve lab (move temperature, pH, substrate; the computed curve answers);
  - inhibitor or not (structure similarity to the substrate).

## Predicted faults and their checks

| Fault | Check |
|---|---|
| Glycolysis taught as needing O₂ | Cross-chapter claims check against Chapter 12; misconception register |
| "Exothermic = spontaneous" | Cross-chapter term rule (Chemistry 5's ∆G) |
| "5 types of nucleotides" | Fact check (5 bases, 8 common nucleotides) |
| "6 enzyme classes" without the update | Dated science register (EC 2018: 7 classes) |
| "Section 9.10" | Cross-reference check |
| Glycogen with one non-reducing end | Structure from a real model (many branch tips) |
| Enzyme curves drawn by hand | Curves from models (Michaelis–Menten; denaturation) |
| Protein drawn as a cartoon with wrong handedness | PDB structures rendered as they are |

## Tools and BIE status
- **RDKit + OPSIN** for small biomolecules: RDKit IN BIE; OPSIN MISSING.
- **PDB protein viewer** (three.js or 3Dmol.js, BSD; a 3Dmol demo is in BIE's toolbox): demo only; joining it to the
  film stage would give real folds for this chapter and Chapters 13–19.
- **Enzyme kinetics block** (Michaelis–Menten with competitive and non-competitive inhibition; temperature and pH
  activity models): MISSING; numpy.
- **Energy-diagram block:** proposed in Chemistry 8–9; shared here (activation energy).

## New line kinds from this chapter
1. **Grind, filter, burn** (fractions of a tissue).
2. **One scaffold, many side chains** (amino acids).
3. **Weighing a cell** (composition as a filled outline).
4. **Same unit, different polymer** (starch against cellulose).
5. **Four levels of one protein** (sequence to assembly, from the PDB).
6. **Enzyme race** (catalysed against uncatalysed counts).
7. **Lower hill, same valley** (activation energy).
8. **Closing pocket** (induced fit).
9. **Curve from a model** (temperature, pH, substrate, inhibitor).

Families:
- 2, 4 and 5 are in **"Molecule ka aakaar aur orbital"**, shared with Chemistry.
- 6, 7 and 9 are in **"Graph aur gati"** and **"Ank aur sateekta"**.
- 8 joins **"Sharir ke andar"** at molecular scale.

## Ideas this chapter gave
- **Biology and Chemistry share one molecule library.** The amino acids, sugars and bases drawn here are the same
  objects as Chemistry 8–9's. One RDKit-backed library with names (OPSIN) and real protein structures (PDB) serves
  both books.
- **An equation can balance and still teach a wrong idea** (glycolysis with O₂). Balance checks are necessary, not
  sufficient; claims about mechanisms need the cross-chapter claims store too.
- **Curves should come from models.** Every enzyme graph in this chapter (and in Chapters 11 and 12) is a function of
  a few parameters. A model-driven curve block keeps the shapes right and makes games possible.

All numbers above were recomputed in Python.
