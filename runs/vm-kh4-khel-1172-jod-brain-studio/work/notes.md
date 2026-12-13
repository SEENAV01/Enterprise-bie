# Khel notes: 11.7.2 The Calvin Cycle (kh4)

Maker: Claude, through the bie-khel-maker skill. Made from this heading's script (`lines.md`), the book's paragraphs
(`book.md`, `book.txt`) and the film's pictures (`film/`). Claude's demo of 11.6 was held back and not used.

## After the play review (see `review.md`)

The ATP, NADPH, ADP and NADP⁺ bead pools are gone: their big molecules made one tangle on the phone. Two sections
below still describe them and are out of date: the layout and counts ("The picture", "Counts") and the review
checklist at the end of this file. The new form is:
- ATP and NADPH keep their homes and faces.
- ATP and NADPH come in as labelled pills: "6 ATP" and "6 NADPH" into reduction, "3 ATP" into regeneration.
- Reduction's leftover shows as a "6 ADP + 6 NADP⁺" label.
- The beads are only CO₂ 3, RuBP 3, 3-PGA 6 and triose phosphate 6.
- The three bills carry `"as": "balance"`.
- The earning gate has its own view, "earn".
- Every place sits inside x ≥ 9.5 %, so a tablet's crop of the "all" view keeps it.

## The picture

`stroma-rubisco`: the RuBisCO protein on the right, with open stroma on the left. It is the only one of the four film
pictures that shows where the cycle runs and who drives it. The other three were left out:
- `dukaan-thaili` is the shop comparison, not the science;
- `patti-hawa` is a whole leaf, too far out to show molecules;
- `pga-paas` has only the two 3-PGA, with no enzyme and nothing for the cycle to run around.

The film map names only `rubisco` [70, 49]. Every other point is the game's own, on the open stroma left of the enzyme
(x 4–42 %). It is laid out as a 3 × 3 grid that goes round the way the book's figure does:
- RuBisCO (carboxylation) on the right;
- 3-PGA at the bottom right;
- NADP⁺ at the bottom middle (it comes out of reduction);
- triose phosphate at the bottom left, with "Sucrose, starch" below it in the corner (the figure's downward branch);
- ATP in the middle (it feeds both reduction and regeneration);
- RuBP at the top middle and CO₂ at the top right, both next to RuBisCO;
- ADP at the top left.

Each pool has a home place of its own name. The place gives the pool its name chip in round 1, a drop target and,
for the speakers, a face. The beads sit in a ring around the home (pool `r` 6–8.5 %), so the face does not cover a bead.
RuBisCO is given `r` 260 units, because the whole protein is the place. If the eyes find a smaller lobe, the place
moves to that lobe.

## Cast (who speaks, from where)

| who | face | voice | speaks about |
|---|---|---|---|
| RuBisCO | the protein | big | carboxylation, its name (oxygenation), where it works, which stage is free, C₃/C₄ |
| RuBP | its pool's home | warm | the capital: opens, target, how many come back, the what-if, the end |
| 3-PGA | its pool's home | deep | what carboxylation made |
| NADPH | its pool's home | calm | reduction's bill, what comes out |
| ATP | its pool's home | quick | regeneration's bill, the cost per CO₂, cyclic photophosphorylation, glucose |
| Triose phosphate | its pool's home | bright | why it is called "reduction", the earning, turns per glucose, the potato |

All six voices are different.

## Counts (true in every round; `khel_check` plays them)

Start of each round: CO₂ 3, RuBP 3, ATP 9, NADPH 6; 3-PGA, triose phosphate, ADP and NADP⁺ 0.
- Carboxylation: 3 CO₂ + 3 RuBP join at RuBisCO; a 6-carbon pill appears and splits into 6 × 3-PGA.
- Reduction: 6 × 3-PGA + 6 ATP + 6 NADPH join at 3-PGA, and out come 6 triose phosphate, 6 ADP and 6 NADP⁺.
- Regeneration: 5 triose phosphate + 3 ATP join at RuBP, and out come 3 RuBP and 3 ADP.
- Earning: 1 triose phosphate leaves at "Sucrose, starch". This makes the goal.

End of the round: RuBP is back to 3. ATP and NADPH are 0; ADP is 9 and NADP⁺ is 6. That is 9 ATP and 6 NADPH for
3 CO₂, which is 3 ATP + 2 NADPH per CO₂, as the book says. Round 2's what-if sends all 6 triose phosphate out
(tp → 0). After the questions, an `auto` replay puts the 6 back (reason in `why_auto`), and the turn then runs the
right way.

## Rounds

- **Round 1** (names and the book's cards): which gas (drag; O₂ and H₂O each have their own reason) · what the
  6-carbon becomes · why the name is RuBP carboxylase-oxygenase (why) · reduction's bill (balance 6 + 6) · what comes
  out of reduction (multi, with NAD⁺ and CO₂ as decoys) · why it is called "reduction" (why) · how many triose
  phosphate go back (5) · regeneration's bill (balance 3 ATP) · where the spare one goes (gate) · the bill per CO₂
  (balance 3 + 2) · where the extra ATP comes from (why: cyclic). Cards come after each answer: 3-PGA, the name,
  2 ATP + 2 NADPH, 1 ATP for regeneration, acceptor/uninterrupted, 3 + 2, cyclic.
- **Round 2** (from memory, with a what-if): CO₂ acceptor first · the same turn · why carboxylation is the most
  crucial step (why; the wrong line says it spends no ATP) · **what-if**: "all 6 triose phosphate go out" (predict →
  run → RuBisCO is stuck → judge → "which stage was skipped?", a new step, not a repeat → the acceptor card →
  rewind) · turns per glucose (6) · ATP and NADPH per glucose (18/12) · what goes in and out (said).
- **Round 3** (mirrored): stroma first · "which molecule is the stable intermediate" (the definition card after) · the
  same turn · bill per CO₂ · cyclic · which stage spends nothing (carboxylation) · where the potato's starch was made ·
  C₃/C₄ (the "all photosynthetic plants" card after).
- **Challenge** (11 items): the stages' order; 5 picks (stroma, RuBP as acceptor, the free stage, 3 + 2 per CO₂,
  18 + 12 per glucose); 4 blanks from cards seen in play (CO₂ in the definition, 3-PGA, uninterrupted, one ATP); 1
  what-if (light goes off → runs a short while, then stops; the book's sentence from 11.7 comes after).

## Exam points and where each is asked

1. Cyclic; RuBP is regenerated: how many back (every round), the what-if and the skipped stage (r2), the end line,
   the "uninterrupted" blank.
2. Runs in all photosynthetic plants, C₃ or C₄: plants question (r3) and its card.
3. Stroma: where (r3) and the challenge.
4. Three stages and their order: challenge order, skipped stage, free stage.
5. Definition of carboxylation (stable organic intermediate): stable question (r3), its card, the CO₂ blank.
6. Most crucial step: the crux question (r2) and its card.
7. RuBP carboxylase gives two 3-PGA: the 6-carbon question (r1, r2), its card and blank.
8. Oxygenation activity, hence RuBisCO: the O₂ wrong line (every round), the name question (r1) and its card.
9. Reduction uses 2 ATP + 2 NADPH per CO₂: the bill (every round), what comes out, why "reduction", its card.
10. 6 turns (6 CO₂) per glucose: turns (r2), its card, the challenge.
11. Regeneration of the acceptor RuBP; 1 ATP: regeneration's bill (every round), acceptor (r2), the cards, two blanks.
12. 3 ATP + 2 NADPH per CO₂: bill per CO₂ (r1, r3), its card, the challenge.
13. Cyclic phosphorylation probably meets the difference: the cyclic question (r1, r3) and its card.
14. 18 ATP + 12 NADPH per glucose: glucose (r2) and the challenge.
15. What goes in and out (ADP, NADP⁺): the multi question, the in/out line (r2), the ADP and NADP⁺ pools.
16. Triose phosphate becomes sucrose and starch: the earning gate (every round) and the potato (r3).
17. Look-alikes: O₂ and H₂O beside CO₂; NAD⁺ beside NADP⁺; ADP and NADP⁺ as decoys on every bill; 3-PGA and
    RuBisCO beside RuBP; reduction vs phosphorylation.
18. Carboxylation spends no ATP: the crux wrong line (r2), the free stage (r3), the challenge.

## Choices and cautions (kept here, off the screen; D1-06)

- The target ("3 CO₂ in, 1 triose phosphate out, 3 RuBP back") is the cycle's real count for three turns. The title
  card says three turns are played together so the counts stay whole, and that 6 turns make a glucose.
- The book's figure shows "CO₂ + H₂O" entering carboxylation. So the H₂O wrong line says water does take part but
  brings no carbon. It does not say water has nothing to do with this step.
- The book's in/out table prints "12 NADP" for NADP⁺ (careless). It is not used. The in/out line writes NADP⁺.
- The book says the cyclic phosphorylation takes place "probably" to meet the difference; the question says
  "most likely". The card keeps the book's words, including "dark reaction".
- The chapter does not name the 6-carbon intermediate. The game calls it "6-carbon (unstable)", as the script does.
- Two cards come from other headings of the same chapter, and both are checked against the book:
  `b_stroma` (11.4, "In stroma, enzymatic reactions synthesise sugar…") and `b_dark` (11.7, light off → continues
  for some time, then stops).
- "Calvin cycle" is said by the cards only. The characters say "this cycle". No line names the book.
- Every line is English only. BIE's language step writes `hi` and `dev`.

## For the review step to look at

- The left half holds 9 small homes and 8 pools. Watch for crowding on a phone. The 3-PGA pool (y ≈ 79 %) and the
  "Sucrose, starch" corner (y 89 %) are near the bottom edge of a phone's landscape crop.
- The faces of the pool characters sit on open stroma, in the middle of their bead ring. They may need a bigger
  `face_scale` if they read as too small.
- The ADP pool ends a round with 9 beads, and its disc is clipped by the picture's top-left edge. If beads stack,
  move it, or raise its `r`.
- Mechanisms are left to `khel_jod` (no `as`). The four bills have `need_n`, so they play as a balance. The earning
  gate has `from` and a `token`, so it can play as a railway switch. The gas drag can play as a sling or launcher.
