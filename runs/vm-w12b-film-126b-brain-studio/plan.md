# Plan · h12-6b · 12.6 AMPHIBOLIC PATHWAY (film 2 of 7) · step 1

## Lines the chhaya gets wrong

- **Line 20 ("Ab dono hisson ka raasta alag hai.") is a science fault.** Its raasta sends the whole fatty acids to the
  Krebs' cycle (`fatty acids (daayein) → Krebs' cycle (neeche daayein)`). A fatty acid never goes into the Krebs' cycle
  whole. It is first cut into two-carbon acetyl CoA pieces (lines 21-23), and only acetyl CoA goes in (line 24). On
  screen the chain would go into the cycle on line 20, then come back to be cut on line 21: a misconception and a
  continuity break. Fixed in `fixes.json`: the fatty acids go to the kainchi (the enzymes that cut them), and glycerol
  keeps its road to the pathway's door.

## Notes for the review and BIE's writer (correct science, so no fix)

- **Lines 21, 22 and 23 carry the same hisaab** (1 fatty acid + 8 CoA → 8 acetyl CoA), so code shows the same cut
  three times. Line 22 only names it (DEGRADE) and line 23 names the product (acetyl CoA). In the review, check that
  no whole fatty acid comes back after line 21. For the writer: 22 and 23 could take a naming kriya instead of a second
  and a third split.
- **Line 32:** the phosphate that joins glycerol comes from ATP (glycerol kinase), not from free Pᵢ. The line does not
  say where it comes from, so the screen should say "phosphate" and never "Pᵢ".
- **Line 8** says "fat aur protein", but only the fat's pieces are shown. Protein's way in (alanine → pyruvic acid) is
  seen only on line 9. This is not wrong.

## Pictures (5, one per new world; S4, S7, S8 and S9 come back as same_as)

| Picture | Shots | Way | Why |
|---|---|---|---|
| `bhandaar` | S1 (1-10), S4 (13) | science illustration at molecular scale: an oil droplet, a starch granule and a protein body on top; the pathway as a deep-blue ladder of empty pads down to the deep-green Krebs' ring | the stores hold many of their molecules, and the one that moves is BIE's own. The pads and entry spots are left empty, so code's glucose, PGAL and acetyl CoA land on them without a painted twin |
| `railway` | S2 (11), S9 (35) | Tareeka 4: a model railway cutaway (analogy) | an analogy's hidden process, as the dam was. Stations have blank yellow boards and the train carries black-ball passengers |
| `figure` | S3 (12) | BIE's own clean flow chart in Figure 12.6's layout, all boxes empty and pale | line 12 only points forward to the figure (S-10: never the book's picture) |
| `fatpaas` | S5 (14-24), S7 (26-28) | structural-biology close-up: the oil droplet, a bronze β-oxidation enzyme with a scissor-like cleft, the pathway's narrow gateway, the Krebs' ring | the fat, glycerol, fatty acids, CoA and acetyl CoA are BIE's molecules, drawn big in the open centre (12.6b's earlier look: a kit fat over a painted fat read as two fats) |
| `seedhi` | S6 (25), S8 (29-34) | the pathway as a deep-blue ladder of empty pads, each faintly tinted in its molecule's colour, with DHAP and PGAL side by side, the Krebs' ring, a CO₂ outlet on the right and the side branch on the left | lines 29-34 happen on the pads. Glycerol, phosphate and fatty acid come in from clear space on the left |

The colours follow the chhaya's vastu_kosh in every prompt: glucose light blue, F1,6BP turquoise, DHAP lavender, PGAL
purple, phosphate orange, pyruvic acid yellow, acetyl CoA coral with a silver CoA, glycerol light pink, fatty acid
golden-yellow, the oil droplet honey gold, the kainchi bronze, glycolysis deep blue, Krebs' cycle deep green, the
train's wagons blue and the station boards yellow. There is no text in any picture; every name is BIE's.
