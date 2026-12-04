# Khaka: Chemistry 11, Unit 7, Redox Reactions (kech201)

Read fully on 4 December 2026. The damaged lines and Table 7.1 were read again by OCR from the page images.
- 21 pages; 3 figures: Zn in copper nitrate (7.1), Cu in silver nitrate (7.2), the Daniell cell (7.3).
- 2 tables: the highest oxidation number in period 3; Table 7.1, standard electrode potentials.
- 1 box: the paradox of fractional oxidation numbers.
- 10 problems; 30 exercises.

## Reading findings
- **One font subset has a broken text map.** The PDF carries two subsets of Bookman-Light; one maps some glyphs to
  nothing. Lines in that subset lose **h, u, m, p, w, b, f, y, M, T, ½ and the digit 4**:
  - "co o nds is –2 Ho ever, e co e across" (compounds is –2. However, we come across);
  - "oxidation n er o –( )" (oxidation number of –½);
  - "en t e occ r as alide ions" (when they occur as halide ions).
- **Lost digit 4 changes chemistry.** Oxidation-number labels lose their +4: "C(s)+O2 → CO2" with "+ –2" over CO2;
  "CaCO3 +2 + –2". In Problem 7.4, "sulphur is oxidised ro –2 state to + state" (from –2 to +4).
- **Element symbols vanish.** "TiCl4 + 2 g (s) → i (s)" (2Mg, Ti); "3 g(s)" for 3Mg.
- **Table 7.1's bottom half is gone.**
  - Metal symbols are lost: "→ (s)" for Pb, "→ n(s)" for Sn and Zn, "→ a(s)" for Na.
  - Values lose digits: "–0 1" for –0.14, "–0" for –0.44, "–1" for –1.66, "–2 3" for both –2.36 and –2.93.
  - OCR gave all 29 values back.
- **Superscript exponents lost:** the permanganate end point "as low as 10– mol dm–3" (10⁻⁶).
- **Underlines carry data:** exercises 7.1 and 7.2 ask about "the underlined elements"; the text layer has no underline.
  It is the same class of loss as italic binomials in Biology and bold reserves in Geography.
- **Checks:**
  - Code computes every oxidation number from the formula (rule 6: the sum equals the charge) and compares it with
    the labels read. A label that disagrees, or a "+" with no number, is a reading suspect.
  - A run of words with missing letters ("co o nds", "n er") sends the page to OCR.
  - Underlines are read from the page image.

## What kind of chapter this is
**One idea grows three times.**
- Oxidation starts as adding oxygen, then removing hydrogen, then losing electrons, and finally an increase in
  oxidation number (a bookkeeping rule).
- Then it covers:
  - the four types (combination, decomposition, displacement, disproportionation);
  - balancing by two methods;
  - redox titrations;
  - the electrode potential series, which ranks reducing and oxidising power.

A golden film must:
- make **electron transfer visible and countable** (every electron that leaves arrives somewhere);
- turn the oxidation-number rules into **code that checks every number on screen**;
- make the **E° ladder** the picture that later chapters (Biology 11, the Z scheme) stand on.

## Section by section

### 7.1 Classical idea
- **Book content:** oxidation as addition of oxygen or an electronegative element, or removal of hydrogen or an
  electropositive element; reduction the reverse; "redox" because both always happen together. Problem 7.1.
- **Recomputed:** every equation balances (atoms and charges, by code). This includes 2K₄[Fe(CN)₆] + H₂O₂ →
  2K₃[Fe(CN)₆] + 2KOH and 3Fe₃O₄ + 8Al → 9Fe + 4Al₂O₃.
- **Small slips:** reaction 7.8 (2HgO → 2Hg + O₂) has no arrow or heat sign in the text layer. "Dioxygen (~20 %)": the
  air is about 21 % O₂.
- **Golden film:** the definition widening in three steps, each with its own reaction; the older definition stays
  visible as a special case of the newer one.

### 7.2 Electron transfer; 7.2.1 competitive electron transfer
- **Book content:**
  - half reactions;
  - Zn in Cu²⁺ (blue fades, red copper);
  - the reverse does not happen (the sensitive CuS test);
  - Cu in Ag⁺;
  - Co and Ni²⁺ at a balanced equilibrium;
  - the electron-release order Zn > Cu > Ag, linked to acid strength (release of protons).
- **Golden film:**
  - **A beaker that counts:** each Zn atom gives two electrons to one Cu²⁺; a counter shows electrons lost = electrons
    gained; the blue fades in step with the Cu²⁺ count.
  - **The analogy to acids** (proton release against electron release) is a "Samaanta" line that links Chemistry 6
    (equilibrium) to this chapter.

### 7.3 Oxidation number
- **Book content:**
  - the electron shift in covalent bonds;
  - oxidation number as bookkeeping;
  - six rules;
  - peroxides –1 and superoxides –½; OF₂ +2 and O₂F₂ +1;
  - metal hydrides –1;
  - the highest oxidation number (the group number, or the group number minus 10);
  - Stock notation;
  - Problems 7.3–7.4.
- **Book error (seen in the page image):** the period-3 table gives **HClO** for chlorine's highest oxidation number,
  **+7**. In HClO chlorine is **+1**; the compound with +7 is **HClO₄** (perchloric acid). Code finds it at once: the
  sum of oxidation numbers in HClO with Cl = +7 is +6, not 0.
- **Golden film:**
  - **Electron-pair tug of war:** in each bond the pair slides fully to the more electronegative atom (the bookkeeping
    assumption), and the oxidation numbers appear over the atoms, computed.
  - **A rule ladder:** apply the rules in order (free element 0, ion = charge, F –1, O –2 with its exceptions, H +1
    with its exception, sum = charge).

### 7.3.1 Types of redox reactions
- **Book content:**
  - combination (C + O₂, 3Mg + N₂, CH₄ + 2O₂);
  - decomposition (2H₂O, 2NaH, 2KClO₃; CaCO₃ is not redox);
  - displacement, both metal (CuSO₄ + Zn, V₂O₅ + 5Ca, TiCl₄ + 2Mg, Cr₂O₃ + 2Al) and non-metal (alkali metals and
    Ca, Sr, Ba with cold water; Mg and Fe with steam; metals with acids; F₂ with water; Cl₂ with Br⁻ and I⁻, the
    layer test);
  - disproportionation (H₂O₂, P₄, S₈, Cl₂ in alkali, the oxoanions of chlorine; F₂ does not disproportionate);
  - Problems 7.5–7.7;
  - the fractional oxidation number box.
- **Book against chemistry (C items):**
  - **Reaction 7.36: "2Fe(s) + 3H₂O(l) → Fe₂O₃(s) + 3H₂(g)".** Iron with steam gives **Fe₃O₄** (3Fe + 4H₂O(g) →
    Fe₃O₄ + 4H₂). The book's equation balances, so a balance check passes it; only a chemistry-fact check catches it.
    The book also writes H₂O(l) under "react with steam".
  - **Reaction 7.35: "Mg(s) + 2H₂O(l) → Mg(OH)₂ + H₂"** under "react with steam". With steam magnesium gives MgO + H₂;
    with hot water, Mg(OH)₂.
  - For NEET the book's equations are what is examined. The script teaches the book's reaction as written and adds the
    true product as an "asli duniya" line. The wording is Navin's choice.
- **Small slips:**
  - "Phosphorous" for the element phosphorus;
  - ionic forms numbered "(7.41a)" and "(7.42b)";
  - "I₂, though insoluble in water", where "sparingly soluble" is meant (a qualifier).
- **Recomputed:** every equation in the section balances by code (P₄ + 3OH⁻ + 3H₂O → PH₃ + 3H₂PO₂⁻; S₈ + 12OH⁻ →
  4S²⁻ + 2S₂O₃²⁻ + 6H₂O; 2F₂ + 2OH⁻ → 2F⁻ + OF₂ + H₂O; the three chlorine disproportionations; Pb₃O₄ with HCl and
  HNO₃). The fractional averages are right: C₃O₂ 4/3 (+2, 0, +2), Br₃O₈ 16/3 (+6, +4, +6), S₄O₆²⁻ 2.5 (+5, 0, 0, +5).
- **Golden film:**
  - **Disproportionation as a fork:** one oxidation state splits into a higher and a lower one, with the electron
    count shown.
  - **Fractional oxidation numbers:** the average number appears, then the structure opens and shows the real whole
    numbers ("average ek ganit hai, banawat sach hai").
  - **The layer test** as a lab scene: violet iodine or orange bromine colouring the CCl₄ layer.

### 7.3.2 Balancing; 7.3.3 titrations; 7.3.4 limits
- **Book content:**
  - the oxidation-number method (Problems 7.8 dichromate + sulphite, 7.9 permanganate + bromide);
  - the half-reaction method (Fe²⁺ + dichromate; Problem 7.10 permanganate + iodide in base);
  - titrations: MnO₄⁻ as self-indicator, diphenylamine for dichromate, iodometry with starch and thiosulphate;
  - the electron-density view of oxidation.
- **Recomputed:** all worked equations balance in atoms and charge.
- **Golden film:**
  - **Balancing as a two-pan scale:** electrons lost on one pan, gained on the other; multipliers appear until the pans
    level; then the charges, then H⁺ or OH⁻, then water. The scale is code, so it can never show a wrong balance.
  - **The titration flask:** the pink appears at the first excess drop. The 10⁻⁶ mol dm⁻³ figure becomes a "one drop
    in a big bucket" picture, computed.

### 7.4 Redox reactions and electrode processes
- **Book content:**
  - the Daniell cell, the salt bridge (KCl or NH₄NO₃ in agar);
  - the redox couple notation;
  - the standard electrode potential, with the hydrogen electrode at 0.00 V;
  - Table 7.1 (29 couples, F₂ +2.87 V to Li –3.05 V);
  - "a negative E° means the couple is a stronger reducing agent than H⁺/H₂".
- **Internal contradiction (probable typo):** "Now reaction takes place in either of the beakers …" (before the
  beakers are joined), and a few lines later "When the switch is in the off position, no reaction takes place in
  either of the beakers." The first should read "No reaction". The script must say no reaction happens until the
  circuit is closed.
- **Constants register: Table 7.1 against current CRC values.** Most values agree. Four are older values:
  | Couple | Book | CRC Handbook |
  | --- | --- | --- |
  | AgBr/Ag, Br⁻ | 0.10 V | 0.071 V |
  | Au³⁺/Au | 1.40 V | 1.498 V |
  | Co³⁺/Co²⁺ | 1.81 V | 1.92 V |
  | Cr₂O₇²⁻/Cr³⁺ | 1.33 V | 1.232 V |
  - The exam expects the book's values. The register holds both, with sources, and the script uses one set and never
    mixes them.
- **Cross-chapter link (important):** this table fixes the sign convention: **more negative E° = stronger reducing
  agent = gives electrons more readily**. Biology 11 (§11.6) calls the Z scheme's upper acceptors "greater redox
  potential" and the reviewer flagged chapter 11's script for explaining that as "more energy height". Chemistry 7 is
  the learner's own reference: the upper carriers have **more negative** potentials. The knowledge graph should carry
  this link, so a Biology script is checked against the Chemistry chapter the same learner has read.
- **Golden film:**
  - **The E° ladder:** couples on a vertical scale computed from Table 7.1; a reducing agent high on the ladder hands
    electrons down to an oxidising agent lower down. "Feasible" is shown as a downhill electron.
  - **The Daniell cell running:** electrons through the wire, ions through the salt bridge, the current arrow
    opposite to the electron flow (the book's caption says this; a common trap).

### Summary
- Consistent with the body. "combination, decomposition displacement and disproportionation" lacks a comma.

### Exercises (recomputed)
- **Book errors in the exercises (found by the balance check):**
  - **7.14:** "S₂O₃²⁻ + 2Br₂ + 5H₂O → 2SO₄²⁻ + 4Br⁻ + 10H⁺". The atoms balance but the **charge does not** (–2 on the
    left, +2 on the right), and the electrons do not (S gives 8 e⁻, two Br₂ take 4). Correct: S₂O₃²⁻ + **4**Br₂ + 5H₂O
    → 2SO₄²⁻ + **8**Br⁻ + 10H⁺ (checked in the page image; the error is printed, not a reading loss).
  - **7.17(b):** "H₃PO₂ + 2CuSO₄ + 2H₂O → H₃PO₄ + 2Cu + H₂SO₄": sulphur 2 against 1. Correct: **2**H₂SO₄ (page
    image checked).
- **A stale reference:** 7.26 says "Using the standard electrode potentials given in the **Table 8.1**". The table is
  7.1 (a renumbering leftover from rationalisation). The cross-reference check catches it.
- **7.29:** "Hg²⁺/Hg = 0.79 V". 0.79 V is the Hg₂²⁺/Hg couple; Hg²⁺/Hg is about 0.85 V (CRC). The order the exercise
  asks for does not change.
- **7.27 (electrolysis products)** is not taught in this chapter ("you will study at a later stage"), so the exercise
  reaches past the text. The script must teach the minimum (which ion is discharged and why) or mark it.
- **7.25:** 10.00 g NH₃ (0.587 mol) and 20.00 g O₂ (0.625 mol); O₂ is limiting (0.734 mol needed); NO = 0.500 mol =
  **15.00 g**.
- **7.21:** 2Mn³⁺ + 2H₂O → Mn²⁺ + MnO₂ + 4H⁺.
- **7.22:** F only negative; Cs only positive; I both; Ne neither.
- **7.23:** Cl₂ + SO₂ + 2H₂O → H₂SO₄ + 2HCl.
- **7.28:** Mg > Al > Zn > Fe > Cu.
- **7.9** links to Biology 11: 12 H₂O and the oxygen from water; the isotope technique (¹⁸O) is the technique asked
  for.
- **7.16:** "XeO₃(g)": XeO₃ is a solid; minor.
- **7.19(b):** "Cl⁻(g)": aq; minor.
- **Games:**
  - oxidation-number calculator duel (code checks);
  - the balancing scale;
  - "who gives electrons to whom" on the E° ladder;
  - a layer-test colour match.

## Predicted faults and their checks

| Fault | Check |
|---|---|
| +4 read as "+", Mg as "g", Ti as "i" (font map loss) | Oxidation numbers recomputed from formulas; letter-loss runs send the page to OCR |
| Table 7.1 values with missing digits | OCR; values checked against the constants register |
| HClO shown with +7 | Oxidation-number check (sum = charge) |
| An unbalanced equation copied from the exercises (7.14, 7.17b) | Atom and charge balance check on every equation |
| Fe + steam → Fe₂O₃ taught as fact | Chemistry-fact register (known products) beside the balance check |
| "No reaction" and "Now reaction" both said about the beakers | Internal-contradiction check (claims about the same object) |
| Current drawn in the electron direction | Direction rule for circuits (current opposite to electrons) |
| A Biology script calling the top of the Z scheme "higher redox potential" | Cross-chapter claims check against Chemistry 7's sign convention |
| "Table 8.1" repeated | Cross-reference check |
| E° values from two sources mixed | Constants register, one source per course |

## Tools and BIE status
- **Equation balance checker** (atoms, charge, electrons): a 60-line Python prototype ran on this chapter's
  34 equations and found the two book errors. MISSING in BIE as a check. Small, pure code. It should also read
  half-reactions and count electrons.
- **Oxidation-number engine** (rules 1–6 with the peroxide, superoxide, hydride and fluoride exceptions; averages for
  mixed states): MISSING. It is pure code and serves the reading guard, the script check and games.
- **Chemistry-fact register** (known products of standard reactions: Fe + steam → Fe₃O₄; KClO₃ needs heat): MISSING.
  Sourced, small, grows by chapter.
- **E° ladder block** (a computed vertical scale with couples, feasibility arrows): MISSING (Remotion component).
- **Font-map damage detector** (word runs with missing letters; two subsets of one font): MISSING (reading stage).

## New line kinds from this chapter
1. **A definition widening** (old definition kept as a special case).
2. **Electrons counted across** (lost = gained, a counter on screen).
3. **Bookkeeping tug of war** (the pair slides to the more electronegative atom).
4. **Rule ladder** (rules applied in order, each lighting its atom).
5. **Fork of states** (disproportionation).
6. **Average against structure** (fractional oxidation numbers).
7. **Balancing scale** (electrons, charges, then water).
8. **First lasting colour** (titration end point).
9. **Downhill electrons on a ladder** (E° feasibility).
10. **Circuit with two flows** (electrons in the wire, ions in the bridge, current opposite).
11. **Activity race** (which metal displaces which).

Families:
- 2, 7 and 9 are in **"Ank aur sateekta"**: all computed by code, never drawn by hand.
- 1 and 6 are in **"Model aur asli duniya"** (bookkeeping model against real bonding).
- 11 joins **"Vargikaran aur pehchaan"**.

## Ideas this chapter gave
- **The balance check found two printed book errors in one chapter.** Every chemical equation in every chapter
  (exercises included) should pass through it before a script uses it. Pure code, ₹0, no AI.
- **A balanced equation can still be wrong chemistry** (Fe + steam). The balance check needs a companion: a small
  sourced register of known products.
- **Cross-subject knowledge is a check, not only a link.** Chemistry 7 fixes the E° sign convention that Biology 11's
  Z scheme needs. When BIE writes a Biology heading, the claims check should consult the Chemistry chapter the learner
  already has.
- **Font-map damage is a new reading-loss type** (Chemistry 4 dropped letters too). It changes chemistry (+4 → +), so
  the oxidation-number recompute is a reading guard as much as a teaching tool.

All numbers above were recomputed in Python; the equations were checked by a balance script.

Sources:
- Standard reduction potentials (CRC values): [Appendix E: Standard Reduction Potentials](https://saylordotorg.github.io/text_general-chemistry-principles-patterns-and-applications-v1.0/s33-appendix-e-standard-reduction-.html)
