# h11-6-3c · review of the second build (Claude, 3 December 2026, step 3, round 2)

I looked at the frames of every line (two a second wherever something moves), the watcher's report (3 screen problems:
line 22 "Stroma (low H⁺)" off the top edge, line 25 a "?" under the subtitle, line 40 still for 3.8 s) and the build
report (no problems, 7 parts cut, no flip-books). The first round's fixes held: single trips go once, big words stay
above the subtitle, the boat leaves its jetty behind, and PQ's riders stay with it during the trip. What is still wrong,
and what I changed in `film.json` and `placed.json` (no new pictures; `flips.json` has no story frames, so nothing changed there).
"BIE ✚" marks what the form cannot fix.

## Causes found this round

1. **The camera follows the line's first event, not the zoom I write** (`studio_film.camera_track`). On any line with a
   move, a meeting or an act, the camera goes, on that thing's word, to the first move's first point at 1.2, to a
   meeting at 1.25 or to an acting part at up to 1.3, and follows a move to its end. The sentence zoom only sets the start, and a line
   with only an effect keeps the camera where it was. That is why line 3 looked at the lumen's left end, line 7 lost its
   product off the left edge, line 21 put the ATP synthase route under the subtitle, line 17 never went in to FNR, and
   line 44 sat at 1.3 on the pump while the water climbed over the wall out of view. Fix: the first move starts where
   the eye should be (a crowd's loop starts at its middle), products land near their meeting, and an act whose zoom hides the action is taken
   out.
2. **A carried move (`by`) always sends its carrier home 0.65 s after it arrives, and its riders vanish on arrival**
   (`carrierStep`). Line 37: PQ swam down and came back up inside the line, so lines 38–39 sent the e⁻ and H⁺ from
   empty membrane. Fix: the carried trip lasts the whole line and arrives in the gap after it, then a `go` on the next
   line holds PQ at the inner side (BIE does not send a part home after a `go`).
3. **A picture shown again (`same_as`) keeps its earlier names**, smaller. A name near the top edge slides off when the
   camera goes down (line 22). Fix: put a region's name where every camera of the shot keeps it inside.
4. **Show it on the thing** (Navin on film B, 17:12) was still missing: the H atom formed in empty stroma (32), no green
   arrows (21: the H⁺ trail colour does not show), no orange arrows (5), no route not taken (33), small "?" off their
   things (25).

## Line by line

| # | What I saw | Change |
|---|---|---|
| 1 | Card "Aaj ki kahani ka naksha", page sound, the whole figure. Clear. | — |
| 2 | Gold line round the closed loop ✓, name on the membrane ✓. | — |
| 3 | The H⁺ came one at a time, only about 2 on screen by the line's end, so "zyada" was not felt; the camera went to the lumen's left end (first point of the first move), so the right half was out of view; one loop crossed PS II. | Six H⁺, one per move, appear together on "H⁺"; loops stay clear of every protein; the first loop starts at the lumen's middle so the camera centres it. |
| 4 | "Stroma (low H⁺)" pinned at y 10 (it later slid off the top on line 22); the 2 H⁺ came 3.4 s apart. | Pin at (51, 24) between b6f and PS I, inside every later camera of F1/F2; two separate H⁺. |
| 5 | Only small photon squiggles, late; the script reads "narangi teer ... Light". | Two hand-drawn orange (`narangi`) arrows from the top onto PS II and PS I on "teer", "Light" written in orange; photons keep falling on "light". The arrows fade on line 7. |
| 6 | PS II · P680 and PS I · P700 on their proteins ✓. | — |
| 7 | **Science:** one water gave a whole O₂ (two red atoms tagged O₂), but lines 9–10 say one water gives one O atom; the product also left the left edge. BIE's check refuses an O atom here because the line says "½O₂", not "oxygen". | The water breaks into two H⁺ beside PS II (landing near the meeting, inside the camera); ½O₂ stays in the label, and the O atom itself comes on line 10. BIE ✚: let "½O₂" name an O atom. |
| 8 | The water came in behind the big word OXIDATION OF WATER. Electrons up into PS II ✓. | Water comes from the left (28, 74), above the word. (O and 2 H⁺ as products were refused: every molecule in a meeting must be named by the line.) |
| 9 | Wrong idea drawn from "dhyan" ✓, shattered on "nahi" ✓; the ✕ was small and grey; a thin dark vertical line stood across the frame from the shatter to the line's end (x ≈ 34 % of the screen), cause not found in the player. | ✕ as a big red cupboard icon; the vertical "cut" line fades instead of shattering (my guess at the source). BIE ✚: find that line. |
| 10 | The second O came from empty lumen on the left; O₂ formed about 2 s before "do paani ... O₂". | First O from water 1 at the Mn cluster; the second starts beside the cluster (legend "doosre paani se"); a slow join (6 s) so O₂ forms near "do paani milkar". BIE allows one joining and at most two meetings a line, so the second water cannot break visibly here. BIE ✚: `timed()` reads "O₂" with its subscript, so a product named O₂ is never put on its word. |
| 11 | e⁻ PS II → PQ once ✓. | — |
| 12 | One H⁺ made "PQH₂"; line 43 says two. | Two H⁺ (2800 ms, so neither repeats nor runs past the line). |
| 13–16 | e⁻ hops on their words ✓, b6f glows and is named ✓, PC on the lumen face ✓, Fd/FNR ✓. | — |
| 17 | FNR glowed faintly; the 1.3 zoom never came (a line with only an effect keeps the camera). | Hand-drawn gold ring round FNR on "FNR" (a sketch moves the camera in); kept on line 18, fades on 19. |
| 18–19 | Full-name card ✓; NADP⁺ + H⁺ meet at FNR, NADPH made ✓. | — |
| 20 | Z drawn over the carriers, ink drop lines ✓. | — |
| 21 | No green anywhere: the H⁺ trail colour does not show, so the "hare teer" were missing; camera on the lumen's left end, the route through ATP synthase under the subtitle. | Three hand-drawn green (`hara`) arrows on "teer": PS II's water site → lumen, stroma → past PQ → lumen, lumen → CF₀ → stroma; H⁺ keep moving along them; the crowd's first loop starts at the lumen's middle; the last route ends above the subtitle. |
| 22 | "Stroma (low H⁺)" slid off the top as the camera went down (watcher). | Stroma name moved (line 4); camera (50, 52, 1.2), where line 21 leaves it; pin on the head's top (56, 78). |
| 23 | CF₀, CF₁ ✓; ADP + Pᵢ → ATP at CF₁ ✓. | Same camera as line 22 until the meeting takes it, so no name sits on the top edge. |
| 24 | Wedge High → Low ✓. | — |
| 25 | Three small "?" that were not on their things; one passed under the subtitle during the dive (watcher). | Gold question-mark icons by the green arrows, by the wedge and by the machine; they fade on "kholte", before the dive. Board ✓. |
| 26–27 | Dive, light, e⁻ up to the primary acceptor, both named ✓. | — |
| 28 | "PS II" pin at (24, 74) fell under the subtitle at this camera. | Pin at (9, 44), on PS II's body. |
| 29–31 | b6f holds only e⁻, PQ e⁻ + H⁺ ✓; ELECTRON CARRIER flies to b6f ✓; H CARRIER ✓. | — |
| 32 | **Navin's note on film B, not yet taken:** the H atom formed under the floating H CARRIER in empty stroma. | e⁻ ("PS II se") and H⁺ ("stroma se") meet on PQ's ring head; the H atom forms there, size 2.2, camera 1.3. |
| 33 | e⁻ to PQ ✓, but the ✕ was small and white and the route not taken was not drawn. | A grey hand-drawn arc from the acceptor to b6f on "kisi", a red ✕ icon on it on "nahi", while the e⁻ goes to PQ; both fade on line 34. |
| 34 | PQ glows, H CARRIER flies to it, figure inset ✓. | PQ named by a hand-drawn ring with "PQ" instead of a pin (a pin stays at PQ's home after PQ swims; a sketch can fade). |
| 35 | Question card ✓, e⁻ on PQ ✓; the candidate H⁺ came one at a time, late, under the question card. | Three H⁺, one per move, lower in the stroma (y 11–24). |
| 36 | H⁺ from the stroma into PQ ✓; the `tight` act jerked PQ up out of the bilayer. | Glow only (PQ's plate now comes from its carried move). |
| 37 | **Fault:** PQ went down with its e⁻ and H⁺, then the riders vanished and PQ swam back home within the line. | Carried trip over the whole line (6150 ms, arriving in the gap after it), shorter (+3, +10) so PQ stays inside the bilayer; H CARRIER leaves and the PQ ring fades as PQ goes. |
| 38 | e⁻ left from empty membrane (PQ was home); b6f slid left as it closed. | PQ `go` to the inner side at 0.68 s, which holds it there through line 39; e⁻ leaves from PQ's head; the H⁺ waits on PQ the whole line. b6f closing kept. |
| 39 | H⁺ dropped from empty membrane. | Drops from PQ's head into the lumen; "Lumen" ✓, board lit ✓. Still weak: the H⁺ is gone for about 1.3 s at the start of the line (a move lasts at most 8 s). BIE ✚: a molecule that stays where it was left until a later line moves it. |
| 40 | Boat crosses ✓, jetty stays ✓. **Copy:** the boat's shadow stayed on the water as a dark streak; 3.8 s still (watcher). | Inside points on the shadow, outside points on clean water under it; a gold ring on the passenger on "sawaari", a short arrow from the boat to the ghat on "utaar". |
| 41 | Mapping pins on both banks and the passenger, inset ✓. | — |
| 42 | PQ carries one H⁺ again, beads ✓. | Trip (+3, +10) as on line 37; beads at y 73. |
| 43 | 2 e⁻ + 2 H⁺ into PQ, PQH₂ ✓; the beads slid in under the subtitle. | Beads at y 73. |
| 44 | Camera sat at 1.3 on the pump for 4.6 s of 6.2 (BIE zooms to an acting part) and hid the water climbing over the wall; the "Pump = PQ" ring was on empty wall. | No act on the pump: the water flowing through it and the pump sound show it working, and the camera now follows the water up and over. Pin on the pump's motor end (89.5, 77); BIE refuses a pump pin within 10 % of the water's path unless the pump carries. BIE ✚: on an aside whose parts act, the camera should stay on the whole picture. |
| 45 | "PQ pump" named on "pump", energy arrow, e⁻ runs, dam inset ✓. | — |

Science checked again: H⁺ from the stroma into PQ and out into the lumen; e⁻ to b6f on the inner side; water split on
the lumen side; one water → one O atom, two → one O₂; ATP at CF₁ and NADPH at FNR on the stroma side; PC on the lumen
face; PQH₂ = 2 e⁻ + 2 H⁺. No faces, no story frames, no bubbles in this film.

---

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
