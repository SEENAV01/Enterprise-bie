# Review of BIE's build of the 11.8 game (phone 844 x 390, each question answered wrongly once first)

I went through all nine sheets and opened single pictures where a sheet was too small (r1_01, r1_03, r1_04, r1_05,
r1_07, r1_08, r1_09, r1_11, r2_03, r2_06, c_01). Both play reports are clean: every round and the challenge ended,
nothing was stuck, missing or in error. The tablet run (1180 x 820) is clean too. I fixed 11 faults in `khel.json` and
`world-plan.json`, and the check prints `0 problem(s)` again with `--en-only`.

## Fixed

1. **The air's CO₂ beads were spread along the whole bottom edge.** Some sat under the bundle sheath and by the vein
   (r1_01_bs3, r1_04_hco3, r1_05_c4, r1_08_split, r1_11_back, c_01). It looked as if air CO₂ sat right beside the
   bundle sheath, which goes against the heading's point that its walls keep air CO₂ out. The pale ground is one area
   running under both cells, and the bead slots spread across all of it.
   *Changed:* four hidden places (`g1`–`g4`, "Ground", r 140) along the bottom band to the right of the mesophyll.
   Air slots can no longer fall there, so the air pool stays at the bottom left, beside the mesophyll.

2. **The CO₂ piling up in the bundle sheath showed as a single bead** although the count was 2 or 3 (r1_08_split,
   r1_09_rubp, r2_06_w_pred). RuBisCO's point was in the ivory stroma. Code centred that place on the whole stroma, and
   its box left the CO₂ pool almost no slots. So the meter's main point, CO₂ piling up inside, was never seen.
   *Changed:* RuBisCO's point moved to the bundle sheath chloroplast just right of the cut-open one, `[87, 61]`, with
   its chip at `[79, 72]`. The CO₂ pool's point is now the stroma's middle, `[66, 45]`, so the stroma holds the pile.

3. **PEP covered PEPcase's face.** PEP was brought onto PEPcase itself, so PEPcase had no visible face while asking
   the HCO₃⁻ question (r1_04_hco3). *Changed:* PEP is brought to `[34, 36]`, beside PEPcase, in every round and in
   round 2's mend.

4. **Malic acid sat under the PEPcase chip** (r1_07_road). *Changed:* its waiting spot is now `[33, 60]` in the lower
   mesophyll, in round 1 and in rounds 2–3. The gate's `from` and `show` path, and the trip into the bundle sheath,
   now start there too.

5. **The plasmodesmata railway switch showed only one of its three pads.** "Air space" and "Xylem" were off screen,
   so the learner saw no real choice (r1_07_road, r1_07_road_wrong). *Changed:* a hidden place `xylem` `[96, 45]`
   holds the Xylem pad, and the question uses a new view `road` (air, PEPcase, plasmodesmata, xylem) that holds all
   three pads.

6. **The round-2 arrows had their "Vein" pad off screen** (r2_03_way, r2_05_ret). *Changed:* the Vein pad now sits
   at the `xylem` place. Both arrows, and the camera beat before the return arrow, use a new view `span` (mesophyll,
   plasmodesmata, bundle sheath, xylem).

7. **"Plasmodesmata" was written twice, one over the other, in round 1's gate** (r1_07_road): the pad's own label
   sat over the place's chip. *Changed:* that pad's label is gone. The chip names it in round 1, and pad labels only
   show in round 1.

8. **Debate options in the wrong mouth.** BIE played two why questions as a debate, where other characters say the
   options. Options I had written in the first person came out wrong:
   - PEPcase said "My PEPcase makes sugar faster than RuBisCO", and PEP said "The air's CO₂ reaches me first…"
     (r2_01_first, r2_01_first_wrong).
   - The mesophyll cell said "My thick walls barely let gases through…" (r2_07_wall, r2_07_wall_wrong).
   - The true-false statements of r2_02_nosugar ("I lack RuBisCO…", "I have no chloroplasts") had the same problem
     waiting in another mechanism.

   *Changed:* all of these options are now in the third person:
   - "The air's CO₂ reaches the mesophyll first; …"
   - "PEPcase makes sugar faster than RuBisCO"
   - "The mesophyll lacks RuBisCO, so the Calvin cycle cannot run there"
   - "The mesophyll has no chloroplasts"
   - "The bundle sheath's thick walls barely let gases through, …"

9. **An "OAA" badge stayed over PEPcase for the rest of every round,** long after OAA had become malic acid (r1_07
   to r1_13; r3_02_four and later). That was wrong after the change, and in round 3 it showed one answer of "tick
   every 4-carbon molecule". *Changed:* the PEPcase join's badge now says "CO₂ caught", which stays true.

10. **The what-if predict hid what it was about.** Its panel covered PEPcase, the thing being switched off, and the
    speaker RuBisCO's face was cut at the right edge (r2_06_w_pred). *Changed:*
    - PEPcase now asks it about itself: "Say I stop working out here. What happens to the Calvin cycle next door, in
      the bundle sheath?"
    - The question has focus PEPcase and a new view `cycle` (PEPcase, plasmodesmata, RuBisCO, CO₂ pool), so the
      panel opens on the other side.
    - The line's English changed, so its `hi` and `dev` are stale until BIE's language step writes them again.

11. **The mesophyll's question bubble covered its own name chip in round 1** (r1_03_acc, r1_03_acc_wrong: only "Me"
    showed). *Changed:* the mesophyll chip has its own point, `[8, 40]`, up and to the left of its face. The bundle
    sheath cell's chip is pinned at `[54, 84]`, so the new ground places do not push it up into the stroma where the
    CO₂ pile now is.

## Seen, but not fixable in the form (for BIE's code)

- **Faces on things cover their labels.** PEP, malic acid and pyruvate are drawn as pills, and the face is put on
  the pill's middle (`khel_world.js` `addThing`: `makeFace(who, g, 0, -2, .62)`). So the label reads "Mal☺cid" or
  "Pyr☺ate" (r1_07_road, r1_08_split, r1_09_rubp, r1_11_back, r2_03_way, r3_02_four). A pill's face should sit above
  its text, as a small molecule's label sits below it.
- **The conveyor hides the air pool.** Round 1's first question is played as a conveyor whose belt covers the bottom
  fifth of the phone screen, where the air pool is (r1_03_acc). The mechanism and its layout are code's choice.
- **The round-3 balance shows the wrong title.** It shows "Taraazu" instead of the form's title "Bill for one CO₂"
  (r3_05_bill). Round 1's balance showed its own title ("Price of one PEP").

## Checked and fine

- **Title card:** the kicker "BIE · XI, 11.8" and the honest target note are there.
- **Book cards:** they come only after their answers in round 1, and the card's sentence is the book's own.
- **Wrong answers and hints:** each wrong try showed its own reason or hint line, and none repeated the question.
- **Challenge:** it ended 12/12 with no stuck item, and its order, picks, blanks and what-if read correctly.
- **Round 3:** the mirrored world played through.
- **Twists:** round 2's dark torch and round 3's clock played without blocking any question.
