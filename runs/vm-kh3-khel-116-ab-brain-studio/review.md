# Review of the play-through: 11.6 THE ELECTRON TRANSPORT

I looked at every picture in `play/` (phone, 844 x 390) and read both reports (`play/report.json`,
`play-tablet/report.json`). Every round ended in both. The only "stuck" entry in both was the challenge's second order
question (fault 1). Below: each fault, the pictures it shows in, and what I changed. The check prints `0 problem(s)` after
the changes. The page has **not** been rebuilt or replayed since, so none of these fixes has been seen on screen yet.

## Faults fixed (16)

1. **The challenge's second order question (the carriers of Figure 11.7) counted as missed when it was answered
   rightly.** Seen in `c_02.png` and `c_end.png` ("✗ galat · Membrane ke carriers ka kram"), and listed as stuck in both
   reports. BIE's play-tester answers only one order question per challenge.
   *Change:* `khel.json` challenge now has one order (the Z scheme). The carriers became two picks: "In the thylakoid
   membrane, PQ passes electrons on to… (cytochrome b₆f / PC / Fd)" and "Plastocyanin (PC) carries electrons to… (PS I /
   PS II / FNR)". The `c_order2` line now says "who hands electrons to whom?".
2. **The order card said only "Tap them in order."**, so a learner with sound off could not tell what to order (the
   spoken line's bubble is cleared by the card). Seen in `c_01.png` and `c_02.png`.
   *Change:* the order's `p` now reads "Z scheme: tap from where electrons start to where they stop."
3. **ATP synthase's question bubble hid CF₀ and its name chip.** CF₀ is the wrong place the question tests ("CF₀ or
   CF₁?"). Seen in `r1_19_adp.png`, `r1_19_adp_wrong.png`, `r2_23_adp.png` and `r3_19_adp.png`. The bubble sits above CF₁'s
   face, which is right over CF₀.
   *Change:* `q_adp` and its hint `h_adp` are now said by the thylakoid membrane (face away from CF₀), and the question
   names both parts: "Drag what it needs onto the part of it where ATP is made: CF₀ or CF₁?".
4. **The water molecule covered the water-splitting complex's face, and its "H₂O" label lay on the "PS II" chip.** Seen
   in `r1_14_wout.png`, `r1_14_wout_wrong.png`, `r1_15_wside.png` and `r1_15_wside_wrong.png`.
   *Change:* water is brought to, and split at, a point beside the manganese cluster inside PS II's lower right,
   (21.5, 56.5), not onto the complex's own point. The drop target is still the complex or PS II.
5. **The long "Water-splitting complex" chip ran across the lumen next to PQ.** It crossed the H⁺ arrow's lumen pad and
   lay over lumen beads. Seen in `r1_02_nm680.png`, `r1_04_hdir.png` and `r1_13_water.png`.
   *Change:* `world-plan.json`: the place name is shortened to "Water splitting" (the speaker's name in bubbles stays
   "Water-splitting complex"), and its chip is placed left of the cluster at (8, 55).
6. **Duo sat on PQ's name chip, and on PQ, while at PQ.** Seen in `r1_04_hdir.png`, `r1_04_hdir_wrong.png` and
   `r3_04_hdir.png`.
   *Change:* Duo's PQ spot moved to (28.5, 35.5), still close enough to ride PQ. PQ's chip moved under PQ to (26, 50.5).
7. **The arrow question's "Lumen" pad was at the bottom edge of the screen, with its name cut, on top of an H⁺ bead.**
   Seen in `r1_04_hdir.png` and `r3_04_hdir.png`.
   *Change:* the pads moved to Stroma (29, 21) and Lumen (31, 57), clear of the chips and the screen edge.
8. **The "Cytochrome b₆f" chip was pushed to the right of b₆f onto PS I's edge**, so it read as PS I's name. Seen in
   `r1_03_next.png`, `r1_06_light1.png` and `r1_10_bag.png`.
   *Change:* b₆f's chip is fixed just above b₆f, at (37.5, 27.8).
9. **H⁺ beads sat under the top bar**, half hidden behind the meter and the CC button. Seen in `r1_01_light2.png`,
   `r1_02_nm680.png`, `r1_18_gate.png` and `r3_22_cyl.png`.
   *Change:* a hidden place `zz-top` keeps bead slots below y ≈ 18 % (the top slot row was at 16.7 %, under the bar).
10. **Stroma beads were cut at the bottom of the phone's view, or off it, at the far corners.** H⁺ that came through CF₀
    or the crack flew to those corners instead of staying near CF₁. Seen in `r1_01_light2.png` (corner beads cut),
    `r2_20_leakwhy.png` and `r2_21_seal.png` (only one of the leaked H⁺ in view) and `r3_22_cyl.png` (three beads cut
    along the bottom).
    *Change:* hidden places `zz-bot`, `zz-low-l` and `zz-low-r` keep the lower stroma's slots in one row just under the
    sac, left of CF₁ (about x 46–64 %, y ≤ 85 %). The lower stroma point moved to (55, 85), with a small pool radius.
11. **Lumen beads sat on the sac's rounded tips**, on the membrane rather than in the golden lumen. Seen in
    `r1_01_light2.png`, `r1_02_nm680.png` and `r1_13_water.png`.
    *Change:* hidden places `zz-side-l` and `zz-side-r` keep slots between x 12.5 % and 87.5 %.
12. **In the gate question the membrane's own bubble covered the membrane's face**, so it was unclear who was asking.
    Seen in `r1_18_gate.png`, `r2_22_gate.png` and `r3_18_gate.png`.
    *Change:* the membrane's face moved from the lower-left corner (26, 71) to the middle of the lower membrane (50, 72).
    The gate's "Membrane" pad moved to (34, 71) so the two do not meet.
13. **The ATP badge landed at the bottom edge of the screen, cut off.** Seen in `r3_22_cyl.png` and
    `r3_22_cyl_wrong.png`.
    *Change:* the flow's ATP now goes to (82, 80), right of CF₁ and inside a phone's full view.
14. **In round 3's cycle, Duo jumped to a spot high above Fd.** In the mirrored world that spot ended at the top-left,
    against the sun's pocket, in a view that did not hold Fd. Seen in `r3_23_cyway.png`.
    *Change:* the Fd spot moved to (62, 24), above PS I's top right. The question uses a new view `cycle` (Fd, b₆f, PC,
    PS I), so the return trip through the chain is in view.
15. **A hint misstated Duo's route** (rule 15). `h_name` asked "Did our electrons come back to where they started, or
    stop at NADP⁺?", but Duo stopped in P700; by the book it is P700's electrons that reach NADP⁺. Seen in
    `r1_21_name_wrong.png`.
    *Change:* the hint now reads "Was this route a circle back to its start, or did it run one way, from water to
    NADP⁺?"
16. **The Z question said "Draw our whole route…"**, but Duo's own route ends at PS I. Seen in `r1_12_zname.png`.
    *Change:* the question now reads "Draw the whole route, PS II to NADP⁺, on a redox potential scale…".

## Seen, not fixed in the form

- FNR's basket question bubble covers the "Fd" chip (`r1_10_bag.png`). The player places the bubble beside FNR's face;
  the electrons at Fd stay visible, so I left it.
- Hint bubbles briefly cover a neighbour's face (`r1_05_used_wrong.png`, `r1_17_three_wrong.png`). They are short and
  the asker stays in view.
- After a flow, BIE lays out a region's beads by their order in the list, not by where they arrived. With the stroma in
  two pieces (above and below the sac), a bead that came out of CF₀ can still move to an upper slot. This is code for
  BIE's bead layout to change (keep arriving beads in the piece nearest where they arrived), not something the form can
  fix.
- The hidden `zz-…` places are a workaround: the world plan has no way to say "beads stay in this band". A
  `slots_within` or `keep_out` field in `bie.khel-world/1` would do this honestly. I'm noting it for seekh → BIE.
