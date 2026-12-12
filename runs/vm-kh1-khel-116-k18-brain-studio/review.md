# Review of the 11.6 khel after BIE's play (phone 844 x 390, tablet 1180 x 820)

The tablet play ran through all three rounds and the challenge with nothing stuck (`play-tablet/report.json`: ok).
The phone play has **no `report.json`**: its last pictures are `r3_09_nadph.png` and `r3_09_nadph_wrong.png`, so it
got stuck at round 3's basket (fault 10). Every picture in `play/` was looked at as a learner would look at it.

The fixes that move bubbles were worked out from the player's bubble placement (`placeBubble` in
`bie/brain/khel/khel_core.js`: above the speaker first, then beside or below it; the answer's place, pads and dragged
things are kept clear, other things are not). They still need BIE's next play to confirm them on screen.

## Faults fixed (16)

1. **light1: Duo's bubble hid PQ, PQ's name and PC** (`r1_01_light1.png`, `r2_01_light1.png`, `r3_01_light1.png`).
   Duo sits inside PS II, the answer's place, so its bubble went to the side, over PQ.
   *Change:* the question, hint, shown answer and two wrong lines are now said by PS II. Its bubble sits above PS II,
   over empty stroma, with PQ, PC and Duo uncovered.
2. **A book card gave light1's answer before the question** (`r1_01_light1.png`: the card "When the two photosystems
   work in a series, first PS II and then the PS I…" is still on screen as the question is asked).
   *Change:* `b_noncyc` moved to the end of the round, just before `b_both`, as the summary of the round.
3. **PS II's bubble hid Duo** at the acceptor (`r1_02_fill.png`, `r3_02_fill.png`; the hint in
   `r1_03_hwhere_wrong.png` too). *Change:* the acceptor spot `acc2` moved up from [19, 25] to [20, 14], above the
   height of PS II's bubble ("they jump up").
4. **An H⁺ bead sat on the "Cytochrome b6f" name** in every view of the sac's left half (`r1_04_next1.png`,
   `r1_05_pqway.png`, `r1_06_chain.png`, `r1_10_grad.png`, `r1_11_gate.png`). *Change:* the chip now reads
   "Cyt b6f" (place name), which is narrower and clear of that bead. The full name stays in the bubble header (cast),
   the lines, the book cards, the alias and the challenge's order.
5. **pqway: the Lumen pad sat on a lumen bead, beside the b6f name; the Stroma pad's name touched Duo's "2e⁻"**
   (`r1_05_pqway.png`, `r3_05_pqway.png`). *Change:* the lumen pad moved to [24, 57] (open lumen beside PS II) and the
   stroma pad to [30, 17] (higher, clear of Duo).
6. **light2: PS I's bubble hid Fd, a wrong target, and its face** (`r1_07_light2.png`, `r1_07_light2_wrong.png`: the
   learner's wrong drop on Fd glows under the bubble). *Change:* Duo, who sits in PS I, now asks the question and says
   the hint, the shown answer and two wrong lines. PS I is the answer's place and is kept clear, so the bubble goes
   beside or below Duo, away from Fd and FNR.
7. **A line before light2 gave away why2's answer.** `s_ps1_low` said "Duo came down the chain and lost energy"
   just before the "why light a second time?" question. *Change:* it now says only "Duo is here with me now, but they
   cannot climb up to Fd on their own."
8. **why2: the hint bubble covered PS I's and Fd's faces, and the options said "they" in Duo's "we" question**
   (`r1_08_why2_wrong.png`, `r3_08_why2_wrong.png`). Duo is near the picture's top, so its bubble could not fit above.
   *Change:* why2 uses a new view, `fnr`, that reaches the picture's top. The hint is now one line ("Hint: what did we
   lose down the chain?"), so it fits above Duo. The options now say "we/us".
9. **nadph: FNR's bubble hid Duo and Fd** (`r1_09_nadph.png`, `r3_09_nadph.png`). FNR sat at the view's right
   edge, so its bubble went sideways over Fd and Duo. *Change:*
   - Duo now hops to FNR (spot `at_fnr` [76, 33], FNR's lower part) right after the why question, so Duo sits below
     FNR's bubble.
   - The question is two lines: "Fill my basket with what NADPH needs, then press Make."
   - The new view `fnr` (PS I, Fd, FNR, Duo's spots and a hidden point `sky` [84, 4]) runs up to the picture's top,
     so the bubble fits above FNR.
   - The join now runs alone after the basket.
10. **The basket's 5th tile is cut off at phone height, and the phone play got stuck there** (`r1_09_nadph.png`:
    the O₂ tile cut at the bottom; `r3_09_nadph.png`: NADP⁺, the needed thing, shuffled into that cut-off slot; no
    picture after `r3_09_nadph_wrong.png`, no `report.json`). *Change:* the tray holds 4 things (NADP⁺, H⁺, ATP,
    H₂O), as many as the fill tray, which fits (`r1_02_fill.png`). The O₂ decoy and its line `w_bk_o2` are removed.
11. **grad: the panel hid the right half of the sac and most stroma beads**, so "many inside, few outside" could not
    be seen on the picture (`r1_10_grad.png`). *Change:* the question now points at the H⁺ bar, which is always in
    view: "Look at the H⁺ bar on top: lumen 6, stroma 4." The counts are 6 and 4 at this beat in every round.
12. **gate: the CF₀ pad's own name sat on CF₁'s face and repeated the CF₀ chip; the PC pad repeated the PC chip**
    (`r1_11_gate.png`). *Change:* those two pads have no name (the chips name them in round 1). The Membrane pad keeps
    its name, because the membrane has no chip.
13. **A book card gave whyatp's answer before the question.** `b_cf1` ("The break down of the gradient provides
    enough energy to cause a conformational change in the CF₁ particle…") played just before "Why did I make ATP…?"
    (`r1_12_whyatp.png`). *Change:* `b_cf1` now plays after the why question, as its confirmation. `b_cf0` (the
    channel) stays before it.
14. **whyatp: ATP synthase's hint bubble covered CF₀ and the membrane's face** (`r1_12_whyatp_wrong.png`).
    *Change:* the hint and the shown answer are said by the Membrane. Its face is on the lower membrane left of CF₀,
    so the bubble sits over the lumen and CF₀ and CF₁ stay in view.
15. **wi (round 2): once the predict panel closed, empty paper showed beyond the picture's right edge**
    (`r2_11_wi_wrong.png`). The panel had been on the right. *Change:* `focus: "cf1"` puts the panel on the left,
    as in `whyleak`, so the view stays on the picture.
16. **whyleak (round 2): the hint bubble covered CF₀ and the crack while it talked of CF₀** (`r2_12_whyleak_wrong.png`).
    *Change:* the hint and the shown answer are said by the Membrane, whose bubble sits right of the crack, above CF₀.
    The hint now sends the eye to the crack: "ATP synthase works only when H⁺ flow through CF₀. Where did they flow out
    this time?"

## Seen and left as they are

- First-asked pictures that catch a card or bubble mid-fade (`r1_01_light1.png`, `r1_12_whyatp.png`,
  `r2_12_whyleak.png`, `r2_15_whyatp.png`): the player's fade, not the form's.
- In the whole-picture view, a lumen bead under the "PS II" chip (`r1_10_grad.png`): the name is still readable.
- The gate question's bubble docks at the bottom left (`r1_11_gate.png`) and in round 2 sits under CF₁'s mouth
  (`r2_14_gate.png`): every pad and CF₀ stay in view.
- The ATP badge lands beside a stroma bead (`r2_15_whyatp.png`): it is readable.
- In the mirrored round, FNR's bubble may still reach over Fd's top. Fd is not part of the basket question; Duo now
  stays clear of it.
- A drop's wrong-try picture is taken before the wrong line shows, so the wrong lines themselves were read in
  `khel.json`. Each one says why that thing, place or option is wrong.

## Check

`tools/khel_check.py … --book … --plan … --film …` → `0 problem(s)` after these changes.
