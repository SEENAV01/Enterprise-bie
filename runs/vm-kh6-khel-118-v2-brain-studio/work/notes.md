# Notes: revision game of 11.8 THE C₄ PATHWAY (job kh6-khel-118-v2)

Made from the heading only (lines.md, book.md / book.txt, the film's pictures and film.json); Claude's demo of 11.6 was
not seen. These notes are the maker's records: caution and fact-check words live here, never on the screen (D1-06).

## The picture

`do-cells` (film shots G3, G5, G7): a mesophyll cell on the left, the bundle sheath cell's thick tan wall crossed by six
plasmodesmata in the middle, the bundle sheath cell on the right packed with chloroplasts (one cut open, its stroma is
where RuBisCO and the stored CO₂ sit), and a glimpse of the vein's xylem at the right edge. It is the only picture
that holds the whole Hatch and Slack cycle (both cells, the channel, the wall), so every move of the game happens on
it. The Kranz part of the heading (the ring of cells round the vein) is asked by questions on the same picture; the
maize-block (`makka-patti`) and C₃/C₄ (`c3-c4`) pictures stay in the film.

The film's map has no named points for this world, so every place is a point in percent read off the picture
(1672 × 941): mesophyll open cytoplasm about x 10–38, y 18–80; plasmodesmata tubes at x 38.5–45.5, y 29–70; bundle
sheath interior x 46–91, y 9–80; cut chloroplast stroma x 57–85, y 33–58; vein xylem x 95–100. BIE's eyes may move a
place to the middle of the thing its point falls on (a chloroplast, the wall band); the check found no view too tall.
`air` beads sit in the cream band under the cells (y 86–93), because beads keep off the top 17 % under the score bar.

The thick wall is a hidden `wall` place: its lines run round the bundle sheath, with the plasmodesmata stretch
(y 26–73 on the left side) left open, so a wrong shot of CO₂ at the bundle sheath hits it and falls (the science's
move: thick walls impervious to gaseous exchange).

## Characters (all with faces)

Mesophyll cell (warm), PEPcase (bright), Plasmodesmata (quick), Thick wall (wall voice, face on the tan wall above
the channels), Bundle sheath cell (deep), RuBisCO (big), and two molecules with thing faces that speak only while they
are on the picture: Malic acid (calm) and Pyruvate (electron). No travelling pair: BIE's pair is drawn as two
electrons, which would be wrong here.

## Counts (the form's own; code plays them)

Start of every round: air 4 CO₂, mesophyll pool 1 PEP (region `pool`; was 2 before the review, see review.md),
stored CO₂ in the bundle sheath 2.
One turn: CO₂ taken from air (join at mesophyll, CO₂ + H₂O → HCO₃⁻ + H⁺) → HCO₃⁻ + one PEP from the pool at PEPcase
→ OAA (goal 1) → OAA to malic acid → malic acid through plasmodesmata → malic acid breaks: CO₂ to the store,
pyruvate out → pyruvate back through plasmodesmata → remade into PEP, back into the pool → RuBisCO takes one stored
CO₂ with RuBP → 2 × 3-PGA (goal 2). End: air 3, PEP 1 (cyclic: PEP back), store 2.
Round 2 what-if: RuBisCO uses up the store (2 → 0); after the learner says what mends it, the pump runs once more
(air 2, store 1, PEP back to 1). Nothing is ever made from nothing.

Reactions shown (all balanced by the check, kit formulas):
- CO₂ + H₂O → HCO₃⁻ + H⁺ (script lines 228–231)
- PEP + HCO₃⁻ → OAA + Pi + H⁺
- OAA + NADPH + H⁺ → malate + NADP⁺
- malate + NADP⁺ → pyruvate + CO₂ + NADPH + H⁺
- pyruvate + 2 ATP + H₂O → PEP + 2 ADP + Pi + 2 H⁺
- RuBP + CO₂ + H₂O → 2 3-PGA

Fact-check records (off screen):
- The NADPH in the two malate reactions is the maize (NADP-malic enzyme) route; the book only says "malic acid or
  aspartic acid", and the aspartate route is different. The NADPH spent in the mesophyll comes back in the bundle
  sheath, so the bill stays 5 ATP + 2 NADPH per CO₂, as the script says (one line says so, e2_nadph).
- "2 ATP" to remake PEP is the script's count (line 266). The enzyme (pyruvate phosphate dikinase) actually spends
  ATP → AMP + PPi, which equals 2 ATP → 2 ADP; the reaction card is written in that equal form.
- PEPcase has no oxygenase activity, so "PEPcase never takes O₂" is safe.
- Photorespiration: the book says C₄ plants "lack" it (and 11.9: "does not occur"); the script says it "lagbhag ruk
  jaata hai". The game uses "lack" / "is avoided" and never says RuBisCO joins O₂ "never" (rule 14: true degree).
- The thick wall lets "very little" gas through (script 103, "bahut kam"), so the lines say "hardly any", never
  "none". The what-if's result is "nearly stops", as the script says (line 272).
- The 11.9 benefit (CO₂ crowding round RuBisCO) is asked only as the script taught it (lines 288–289); no 11.9
  sentence is used as a book card.
- The game's target (1 OAA, 1 CO₂ to the Calvin cycle) is one turn of the cycle, said as such on the title card.

## Exam points and where each is asked

| Point | Asked |
|---|---|
| C₄ plants: dry tropical regions | `where` (R1); card b_tropics |
| Examples: maize, sorghum, sugarcane vs wheat, rice, bean | `c4plants` (R3); challenge k1 |
| First CO₂ fixation product OAA, 4C; why "C₄" | `product` (all rounds), `c4name` (R3, why); challenge k2 |
| Main biosynthetic pathway is the Calvin cycle | `main` (R1); card b_main |
| Five specials (classic grouping) | `special` (R1, tick all five); card b_special |
| Bundle sheath = particularly large cells round vascular bundles; Kranz anatomy | card b_kranz; `identify` (R3) |
| Kranz = wreath, arrangement of cells | `kranz` (R1, why); challenge blank b2 |
| Bundle sheath traits: several layers, many chloroplasts, thick walls impervious, no intercellular spaces | `bstraits` (R1, tick, false one fixed); challenge blank b4 |
| Bundle sheath identifies C₄ plants | `identify` (R3, debate proof b_identify) |
| Air's CO₂ reaches mesophyll first; wall blocks it | `co2in` (all, sling against the wall); challenge d3 |
| PEPcase fixes HCO₃⁻ | `hco3` (all) |
| Primary acceptor PEP, 3-carbon, in mesophyll | `acceptor` (all), `pepcarbons` (R1); challenge blank b1 |
| Enzyme PEP carboxylase / PEPcase (PEP vs PEPcase look-alike) | `enzyme` (R1, R3); option "PEP itself" |
| Mesophyll lacks RuBisCO | `nosugar` (R1, R2, why); challenge blank b3 |
| OAA → malic acid or aspartic acid (in mesophyll); why malate travels | `acids` (all), `whymal` (R2, why) |
| Transport to bundle sheath via plasmodesmata | `route` (all, gate); challenge d1 |
| Decarboxylation: CO₂ + 3-carbon molecule | `split` (all), `decarb` (R3) |
| 3-carbon molecule back to mesophyll, converted to PEP (regeneration) | `back` (all), `pepcost` (all, scale: 2 ATP); challenge d2, wi2 |
| Hatch and Slack pathway is cyclic | `cyclic` (R1, R3, why) |
| CO₂ enters Calvin pathway; bundle sheath rich in RuBisCO, lack PEPcase | `who` (all, proof b_rich), `twocells` (R3, two false ones fixed) |
| Calvin in all mesophyll of C₃, only bundle sheath of C₄ | `where3` (R3); challenge d4 |
| Fixed twice, no carbon lost | `twice` (R1, R3) |
| Cost: 5 ATP + 2 NADPH per CO₂; 30/12 vs 18/12 per glucose | `bill` (R3, scale), `glucose` (R3); challenge k3 |
| Why the division of labour; why C₄ still wins in heat | `division`, `worth` (R3, why) |
| What-if PEPcase stops → Calvin nearly stops; thick wall; mending; benefit | R2: `whatif`, `wall` (why, proof b_bs), `mend`, `benefit` (why) |
| What-if leaky bundle sheath wall | challenge wi1 (reasoned) |

Questions: 35 written; asked 20 in round 1, 16 in round 2, 23 in round 3 (the process questions come back in every
round from memory, then mirrored); challenge 14 (one order, four directions, four book blanks, three picks, two
what-ifs). Every book card is shown after the question it answers; no question's stem or hint names its answer.
