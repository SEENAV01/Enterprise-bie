# Review of h11-6-3a (first build), line by line

Causes first (each touched many lines):

- **C1. BIE's icons are misplaced (player fault).** `sketchDo` for kind `icon` puts the icon's place in the SVG
  `transform` attribute, then `skPop` sets CSS `transform-origin: center; transform-box: fill-box` and animates a CSS
  `transform`. During the 0.45 s pop the CSS transform replaces the attribute, so the icon flashes huge at the top-left
  (line 5 at 28.5 s, line 21 at 135 s: a giant flask and tick over CHEMIOSMOTIC); afterwards the kept origin shifts every
  icon by (12 - size/2) % right and (12 - size/2)·16/9 % down (seen: line 5's ✕ in the corner, line 10's ✕ beside its
  arrow, line 15's ✕ under the chalk molecule, line 32's ✕ and wind, line 48's "?" off the disc, line 28's "+" in empty
  space, line 18's ✓ off screen). Every icon in this film is replaced by hand-drawn lines (✕ as two red lines, ✓ as one
  three-point green line, wind as three wavy lines) or a text sketch ("?", "+", "Prayog"). Needs a fix in BIE (player).
- **C2. Kit molecules are drawn very big.** ATP and NADPH at size 1.3-1.6 covered b6f (lines 1, 3, 5) and the CF₁ head
  (lines 23, 25), and NADPH ran off the right edge (line 3). All pops now size 0.5, NADPH ends inside the frame.
- **C3. Effects stay for the rest of the shot.** The glow on the vanished molecule stayed as an orange ghost through
  lines 13 and 15-16 (it read as "the molecule is still there"), and line 30's diffuse grains stayed as white sparkles
  over the scent haze through lines 31-37 (Navin rejected sparkles for a scent). Glows removed; line 30 spreads with
  dots that end with the line; line 33 uses the haze, not grains.
- **C4. The board of open questions sits in the bottom-right corner,** exactly over ADP's empty phosphate slot (line 7,
  the line's own question), ADP on lines 8-10, and the lumen's right end on lines 24-26. The board is removed from the
  film; line 6's branching arrows already say "Kis jagah? Kis tareeke se?".
- **C5. A pin draws a ring at its x, y:** "ADP" and "Kadi" (line 7, 9) and the hypothesis pin (line 21) ringed empty
  space. Pins moved onto the things.

| Line | What is wrong | Change |
|---|---|---|
| 1 | ATP huge, covers b6f | ATP size 0.5 |
| 3 | ATP and NADPH huge; NADPH cut at the right edge | size 0.5; NADPH ends at 88, 29 |
| 4 | fine (one electron goes round to P 700) | ATP size 0.5 |
| 5 | ✕ flashes huge top-left then lands in the corner; "Paani" off the frame when the camera leans | ✕ as two red lines on the dashed arrow; Paani pin at 8, 68 |
| 6 | board appears bottom-right over ADP | board removed |
| 7 | board covers ADP's empty slot, where Pᵢ tries to join; ADP ring on empty space; zap icon misplaced | no board; ADP pin on ADP; Pᵢ path inside the frame (88, 56 → 94, 71); zap dropped (the question card asks) |
| 8 | "Purani galatfahmi" cut at the top | text at 46, 20 |
| 9 | "Kadi" ring on empty space | pin on the third carrier, 34, 37 |
| 10 | ✕ beside the arrow (icon offset) | two red lines on the arrow's bend |
| 11-12 | good: thought cloud, ghost molecule, 1953→1960, heads up | none |
| 13 | glow stays as a ghost after the molecule fades; lens from line 12 still on the bench | glow removed; lens fades on "Bahut" |
| 14 | lightbulb icon misplaced | dropped (the sparkle stays) |
| 15 | ✕ below the chalk molecule; glow stays to line 16; bubble tail at his nose | ✕ as red lines on the chalk molecule; glow removed, camera leans to the board (1.1); bubble from his mouth 57, 31 |
| 16 | the misplaced ✕ sat on the chalk membrane | fixed with 15 |
| 17 | good (frames, bubbles, motion lines, murmur after the line) | none |
| 18 | good (four state frames: tube in acid, lifted, poured, needle up); ✓ off screen | ✓ as a green line beside "ATP" |
| 19 | good | none |
| 20 | good | none |
| 21 | giant flask and tick flash over CHEMIOSMOTIC; pin ring on empty board | text "Prayog" + green line ✓; pin on the chalk membrane 20, 46 |
| 22 | good (CHEMI / OSMOTIC) | none |
| 23, 25 | ATP covers CHEMI and the CF₁ head | size 0.5 |
| 24 | good; board over the lumen | board removed |
| 26 | the ringed H⁺ fades before the ring is drawn: an empty ring | the H⁺ hovers (a small loop) till the shot ends, inside its ring |
| 27 | **science fault:** the cut took the whole atom; it drifted away with its proton and LaMa refilled a blurred cloud, so the cloud stayed and the proton vanished (the reverse of the line) | the proton is the cut part: on "proton bachta" it slides out of the cloud to the dark right side and the camera follows it, so the electron cloud is left behind and one proton remains; cloud named "Electron" |
| 28 | ring, H⁺ and "+" around an empty centre (no proton) | ring, H⁺ name and a "+" text at the proton's new place (82, 48), camera 1.3 on it |
| 30 | diffuse grains stay as sparkles for the whole shot; "Zyada" unreadable over them | three fans of dots from the corner, ending with the line; texts moved clear |
| 31-34 | white sparkles over the scent | no grains (C3); haze only |
| 32 | ✕ and wind icon misplaced | wind as three wavy grey lines, ✕ as two red lines over them |
| 35 | DIFFUSION from line 34 still on the screen; "?" icon misplaced | DIFFUSION gone at the line's start; "?" as text |
| 36 | ✕ icon misplaced | two red lines |
| 37 | good (hand appears, dots pushed to the corner, ENERGY onto the hand) | none |
| 38-40 | good (names, level line, height difference) | none |
| 41 | pressure arrows (`arrows`) stay through 42-43 | drawn as sketches, faded on line 42 |
| 42 | good (water runs from the low water through the pump, up and over); camera leans so the pipe mouth is at the top edge | none |
| 43 | good; the pressure arrows cluttered it | fixed with 41 |
| 44 | good | none |
| 45 | good (membrane stands like the wall, many H⁺ left, few right, dam inset); left side could be fuller | 12 H⁺ on the left |
| 46-47 | PROTON GRADIENT covers the "Membrane" name | Membrane pin lower, at 47, 55 |
| 48 | "?" icon off the lifted disc; board | "?" as text on the disc; board removed |
