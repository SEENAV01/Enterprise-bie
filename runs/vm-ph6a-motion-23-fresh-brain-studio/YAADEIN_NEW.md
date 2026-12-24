## 2026-12-24 · Physics Class 11, Chapter 2, heading 2.3 (Acceleration) · new session, job ph6a-motion-23-fresh

- One running misaal carried all three of the book's traps: a ramp and a ball, with up the ramp as plus. Rolling down
  is graph (c) (minus a, speeding up), pushed up is (b) (minus a, slowing), pushed hard is (d) (stops at t₁, comes back):
  one slope, one acceleration, −1 m s⁻². That became the heading's question ("teen motions, ek niyam ya teen?") and its
  closing answer. Flipping the axis turns (c) into (a), so the same ball shows that the axis changes both signs but not
  speeding up or slowing down. A "velocity meter" (an upright scale with zero in the middle, which is the v axis of the
  v–t graph) makes the rule visible: the marker moving away from zero means speeding up, moving towards zero means slowing.
- Keep the misaal's own physics true: a ball "ludhakti" on a "chikna" (frictionless) ramp would slide, not roll. Say a
  "saaf ramp". The ramp's numbers have to agree everywhere: a = 1 m s⁻², 3 s from rest gives 3 m s⁻¹ after 4.5 m, a push
  up at 3 m s⁻¹ stops after 4.5 m, and the bridge asks whether the triangle's area (½ × 3 × 3) gives that 4.5 m.
- Format points the check enforces: a figure's label facts take the figure's item id (the labels' own ids are not
  heading items), and each figure needs one book fact (its caption). A term has to come after a known, picture, plain or
  why line; a "fact" line before it does not count. An answer must open with its own question's words, even "at ka matlab".
- In Physics the English-share check flags every line with units and signs (metre, per, second, plus, minus): 12 such
  flags were kept, because this is how Hinglish physics is spoken. Say a unit once per line and let the numbers after it
  share that unit. The number engine reads the screen too: write "metre per second ÷ second" or "(3 m s⁻¹) − (1 m s⁻²) × t",
  never "(m s⁻¹) ÷ s = m s⁻²" or "v = 3 − t".
- Cost: only the check tool runs in Bash. chapter_map.json is a single line, so read it with Grep -o on
  `"content": "[^"]{0,380}` with an offset (the 2.3 items are entries 48–86), and the exercises with `where_on_page`.
  naksha.json opens with allow_large. The earlier headings were not in this run's script.json, so `recalls` stayed empty
  and the recap came from the book's 2.2.
