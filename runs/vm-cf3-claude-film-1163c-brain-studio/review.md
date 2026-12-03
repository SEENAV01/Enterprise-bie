# h11-6-3c · review of the first build (Claude, 3 December 2026)

I watched every line's frames (twice a second where things move), the watcher's report (17 lines with text outside the
frame, no ghost found by it) and the build report (7 parts wanted, 7 cut, no problems). What a learner would see, line by
line, and what I change. "BIE ✚" marks what the form cannot fix.

## Two general causes found

1. **BIE's `held` (studio_film.held):** a move shorter than 60 % of its line keeps repeating until the line ends. So an
   electron hop of 2.4 s in a 6.5 s line ran 2–3 times, and in line 37 the e⁻ and H⁺ that should ride on PQ looped on
   their own while PQ moved once (they lagged behind it, a copy-like fault). Fix: single trips get ms ≥ 60 % of the line;
   riders go as carried moves (`by: pq`, which never repeat).
2. **The bottom ~12 % of every picture sits under the subtitle band,** and the camera cannot pan far at 1.1–1.3. Big
   words at y 90, the ELECTRON CARRIER word, the O₂ and ATP made at y 84–90, the bead counts at y 92 and the "Lumen" pin
   were hidden. Fix: every action and label above y ~82.

## Line by line

| # | What I saw | Change |
|---|---|---|
| 1 | Figure-like membrane, card "Aaj ki kahani ka naksha", page sound. Clear. | — |
| 2 | Gold line traces the closed loop ✓; the name "Thylakoid membrane" at x 96 runs off the right edge (and stays off on lines 3–7, 16–25). | Name on the lower membrane at (25, 64). |
| 3 | Lumen named ✓, but only 1–2 H⁺ appear during the line (one move of 8, 850 ms apart, starting late on "H⁺"). "Zyada" not felt. | Two crowd moves of 4 on two loops, so the lumen fills in about 4 s. |
| 4 | Stroma named, 2 H⁺ ✓. | — |
| 5 | Two light rays land on PS II and PS I on "Light" ✓. | — |
| 6 | PS II · P680, PS I · P700 on their proteins ✓. | — |
| 7 | Water breaks under PS II into ½O₂ and H⁺ ✓; "Stroma (low H⁺)" pushed out of frame by the 1.25 zoom. | Zoom (30, 46, 1.15). |
| 8 | Dive into PS II ✓; water comes to the Mn cluster and two electrons go up into PS II ✓. The big word OXIDATION OF WATER sits under the subtitle and stays on into lines 9–10. | Word at y 80; `gone` at the start of line 9. |
| 9 | The wrong idea: the two O dots, bond and cut line were joined into one red zigzag (sketch items with one id become one drawing), and it appeared only on "aadha", 0.5 s before the ✕ — no time to read it. | Each piece its own id, all shattered on "nahi"; drawn from "dhyan" so it stands ~3 s; moved off the edge to x 12–22. |
| 10 | O atoms and O₂ made at y 80–84 under the subtitle; the bead count at x 82 runs off the right edge. | Reactions on the left lumen at y 64–74; short bead labels, count at (30, 76). |
| 11–16 | Electron hops carrier to carrier on its words ✓, b6f lights and is named ✓, PC on the lumen face ✓ (science right). Each hop repeats 2–3 times (`held`). | Single trips: ms 3800–4400. |
| 17–18 | FNR glows, full-name card ✓. | — |
| 19 | NADPH (size 1.3) is a huge ball-and-stick that covers FNR and leaves the top; its label sits above the frame and stays on lines 20–25. | Size 0.6, no react label (the molecules carry their own tags). |
| 20 | The Z is squashed into the top 15 % and the chalk drop lines are white on ivory: invisible. | Z spread over y 2–18, drop lines in ink. |
| 21 | Lumen crowd ✓, H⁺ on the three flows ✓, but the green trails barely show. | H⁺ on the flows a little bigger. BIE ✚: a green arrow/sketch style (N2, "hare teer"). |
| 22 | ATP synthase named, but the name's ring stands in empty stroma. | Name on the head (56, 80); camera (52, 62, 1.2) so the head clears the subtitle. |
| 23 | CF₀/CF₁ ✓; ADP + Pᵢ → ATP happens under the subtitle; its label stays on lines 24–25. | Reaction at the head's top (57, 80), ATP to (70, 72), no label; CF₁ name at (52, 80). |
| 24 | Wedge High → Low drawn ✓ but its lower half is under the subtitle and the place label. | Wedge at y 72–86; camera (30, 70, 1.1). |
| 25 | "?" by the green flow ✓; the other two "?" under the subtitle; board ✓. | "?" at (20, 70) and (61, 72). |
| 26 | Dive into PS II–PQ–b6f ✓. | — |
| 27 | Light on the reaction centre, electron up to the primary acceptor, both named ✓; the jump repeats (`held`). | e⁻ ms 4600. |
| 28 | Arrow from the acceptor up to the stroma ✓; "PS II" name at x 10 goes off-frame whenever the camera leans right (lines 30–39). The arrow stays on all later lines. | Name at (24, 74); arrow fades on line 29. |
| 29 | b6f holds only e⁻, PQ holds e⁻ and H⁺ ✓ — reads exactly as the line. | — |
| 30 | ELECTRON CARRIER flies to b6f but lands under the subtitle. | Lands on b6f itself (76, 50). |
| 31–32 | H CARRIER; e⁻ + H⁺ form a hydrogen atom under it ✓. The react label stays on lines 33–39 and goes off-frame. | No react label. |
| 33 | e⁻ goes to PQ ✓; the ✕ by ELECTRON CARRIER was under the subtitle. | ✕ at (76, 43), above the word on b6f. |
| 34 | PQ glows, named; H CARRIER flies onto it; the figure inset top-right ✓. | — |
| 35 | Question card ✓, e⁻ on PQ ✓. | — |
| 36 | H⁺ from the stroma into PQ ✓, but repeats 3 times (looks like 3 H⁺). | ms 4000; PQ's second act `tight` (it closes on the H⁺; also gives P1's plate PQ's place). |
| 37 | **Fault:** PQ swims to the inner side, but its e⁻ and H⁺ loop on their own and lag ~2 s behind it. | Riders as carried moves `by: pq` (PQ and both riders move as one, no repeat). BIE ✚: the carrier then goes back to its place, so on lines 38–39 the e⁻ and H⁺ leave from where it let them go; a carrier that stays until a later line is needed. |
| 38 | e⁻ to b6f, b6f closes on it, named ✓; the hop repeats. | ms 4200, starts where PQ let it go. |
| 39 | H⁺ drops into the lumen, but its end and the "Lumen" name are under the subtitle; board lit ✓. | H⁺ ends at (45, 80), "Lumen" at (36, 80); ms 4000. |
| 40 | **Fault:** the cut boat took the wooden jetty with it, left its oar standing in the water, and left its dark shadow and a smudged jetty behind; the name "naav" stays at the old place. | New placement: jetty and posts outside, the oar and the shadow inside, box from x 24.8. Part named "boat" (no Hinglish name on screen; the next line's pins name it). |
| 41 | Mapping pins on both banks and the passenger ✓, close-up inset top-right ✓. | — |
| 42 | **Fault:** two PQs on screen — the carried PQ and a copy at home. P2's only motion was a carried move, which BIE does not count as uncovering, so no filled plate was made. Bead count under the subtitle. | Line 43's PQ act becomes `tight` (an uncovering act), so P2 gets its plate; e⁻ ms 4800; count at (40, 80). BIE ✚: a carried move (`by`) should make the plate by itself. |
| 43 | 2 e⁻ and 2 H⁺ into PQ, "PQH₂" ✓; they repeat; count hidden. | ms 3200 (no repeat); count at (40, 80). |
| 44 | Pump works, water climbs the pipe and over the wall ✓, mapping pins ✓, inset ✓. The part's own name "pump" stands beside the pin "Pump = PQ". BIE's camera leans in mid-line and the top pipe leaves the frame for a moment. | Part named "motor" (no extra label). |
| 45 | "PQ pump" named on "pump", gold "energy" arrow to PQ, electron runs past ✓, dam inset ✓. | — |

Science checked again: H⁺ taken from the stroma and released into the lumen; ATP made at CF₁ on the stroma side; NADPH at
FNR on the stroma side; water split on the lumen side; PC on the lumen face; ½O₂ = one O atom per water. No face, no
story frames, no bubbles in this film.
