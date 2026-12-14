# Review of BIE's play of 11.8 (phone 844 × 390, tablet 1180 × 820)

All 13 sheets were read; single pictures were opened where a sheet was too small (r1_06_co2in, r1_10_enzyme,
r3_stopped). Mechanisms were left as BIE's code chose them.

## Faults fixed (9)

1. **"Vascular bundle" name chip sat on the bundle sheath.** The vein is only a sliver at the picture's right edge
   (x 95–100), and on a phone that edge is under the tray, so the chip was placed to its left, on a bundle sheath
   chloroplast. A learner would read the wrong thing as the vascular bundle.
   Pictures: r1_06_co2in, r1_15_split, r1_15_split_wrong, r1_16_back, r1_19_who, r1_eq4, r1_eq6_done.
   Change: the `vein` place is gone from world-plan.json. Its wrong-drop lines (`w_co2_vein`, `w_back_vein`) are
   removed. The malic-acid gate's third track now goes back to PEPcase, with its own reason: `w_route_pep`, "Back to
   me? I only catch CO₂. Your carbon is meant for RuBisCO, in the next cell."

2. **Broken text in a bubble.** In round 2 the hint said `Count: (C₃H₅O₆P)" style="--tc:#2b8a3e">PEP's 3 carbons…`.
   The player writes a molecule's formula after the first match of its name, ignoring case. The PEP pool region had
   the id `pep`, so the match landed inside the word's own HTML attribute (`data-t="pep"`).
   Pictures: r2_04_product_wrong, r2_eq2.
   Change: the region's id is now `pool` (its on-screen name is still "PEP"), in counts, challenge_counts, both joins
   that take PEP and both splits that give it back. Code note: the formula-adding step in `khel_core.js` (`fm`) can
   match inside an attribute; any place or region id equal to a molecule label will break the same way.

3. **A PEP bead covered the thick wall's face, and the other sat under the "Mesophyll cell" chip.** The pool's beads
   spread to its farthest slots, one of them at the mesophyll's top-right corner, on the wall's face.
   Pictures: r1_06_co2in, r1_09_pepcarbons, r1_10_enzyme, r2_14_wall_wrong.
   Change: the pool's point moved to (20, 30), clear of the chips and faces, and it starts with 1 PEP. Counts still
   play true: 1 → 0 at fixation → 1 after regeneration (and the same in the round 2 mend).

4. **Malic acid waited on top of PEPcase's name chip** after it was made, hiding the chip.
   Picture: r1_eq3_done.
   Change: malic acid now waits at (34, 58), below the chip. The gate's `from`, its `show` path and the trip to the
   bundle sheath start there.

5. **Pyruvate waited on top of RuBisCO's name chip.**
   Pictures: r1_16_back, r1_16_back_wrong, r1_eq4_done.
   Change: pyruvate now waits at (61, 57), left of the chip and clear of the bundle sheath's face. The return trip
   starts there.

6. **The "2 × 3-PGA" product covered RuBisCO's face.** BIE's eyes put RuBisCO at the middle of the stroma, so its
   face was where the product badge rises.
   Pictures: r1_20_twice, r2_14_wall, r2_16_benefit, r2_eq6_done.
   Change: RuBisCO's face is now a point, (72, 51), lower in the stroma, below the badge.

7. **A debate option in the first person was said by another character.** In round 2 Plasmodesmata argued "I lack
   RuBisCO, so the Calvin cycle cannot run in me", so "I" no longer meant the mesophyll.
   Picture: r2_05_nosugar.
   Change: the options now read "The mesophyll lacks RuBisCO, so the Calvin cycle cannot run there" and "No light
   reaches the mesophyll".

8. **A true-or-false statement had no "I" to refer to.** It read "My cell's thick walls are impervious to gaseous
   exchange", with no speaker on screen.
   Picture: r2_14_wall.
   Change: it now reads "The bundle sheath's thick walls are impervious to gaseous exchange" (the book's words).

9. **The mesophyll view wasted a third of the phone screen on blank paper.** The view held the PEP pool, whose slots
   cover the whole mesophyll, so it was tall. A phone fits views by height, so the width ran past the picture's left
   edge. The bundle-sheath view ran past the right edge the same way.
   Pictures: r1_10_enzyme, r1_eq2, r1_eq2_done, r1_eq5_done, r2_16_benefit.
   Change: view `meso` is now mesophyll, PEPcase, regeneration and plasmodesmata (wider and lower). View `sheath`
   adds the plasmodesmata, so it starts further left.

The check (`--en-only`) prints `0 problem(s)` after the changes.

## Seen, not changed (player or play-tester, not the form)

- **Round 3 and the challenge (tablet) were not played to the end.** The tester's click on the round button timed
  out after 30 s. r3_stopped shows round 3 had in fact started (its intro bubble and the mirrored world are on
  screen), so the click went through and the tester lost track. The challenge played fully on the phone (c_01–c_14,
  c_end, 14 of 14). Round 3's own questions (c4plants, identify, c4name, decarb, twocells, where3, division, bill,
  glucose, worth) are therefore not yet seen in pictures; they use the same shapes as rounds 1–2.
- r1_eq5: the OAA badge left at PEPcase overlaps the reaction card's formula line for a moment. The card's place is
  the player's.
- r1_13_acids, r1_15_split: the floating things of a catch pass over the question bubble. The layout is the player's.
- r1_14_route: the speaker's bubble covers the lower end of the track to the air pad. The track can still be chosen.
- The stored CO₂ beads sit along the top edge of the cut chloroplast, not in its middle. RuBisCO's place, centred
  there by BIE's eyes, fills the stroma, so the slots go round it. They are still inside the bundle sheath, next to
  RuBisCO. Left as is.

## Checked and right

Every book card came after the question it proves (b_oaa after the catch, b_malic after the route, b_decarb after the
split, b_back and b_cyclic after "why cyclic", b_calvin and b_rich after "who fixes it"); b_kranz before "what does
Kranz mean" does not give its answer. Each wrong try's picture shows its own reason or the hint, never a bare "try
again". All six reactions played, and their products came (r1_eq1–6_done, r2_eq1–6_done). The what-if's
"▶ PEPcase band karo" button and the mend played. The title card shows the game's target as one turn of the cycle.
