## 2026-12-25 · h2-1e (Physics 2.1, point object), first film with BIE's 3D rail world (job ph9e-film-21e-3d)

- The rail world fits where a gati model holds the heading's own numbers (the 600 m train on the 400 m bridge,
  `keph102_2_1` / `pul_train`): the frames showed every clock moment true (t 18 s → engine at 360 m; t 50 s → last coach
  off the bridge). Where no model fits (a 600 m train at 100 km/h: `apni` is 260 m, `pul_train` runs 20 m/s), the line
  stays a drawn picture; a 3D line that disagrees with its own number is worse than a picture.
- `kahani.rate` is constant through a line, so a clock moment can be held only by a very slow rate (from -0.45, rate 0.2
  shows "t = 0 s" all line long; JS prints -0 as "0"), and an event lands where the story time reaches it. Plan rates
  from the real voice lengths (the build's line events), not from word counts: the guessed rates put "20 s" at 18 s.
- A camera key later than the segment (voice + 0.5 s) is never reached: line 1's top view came only in the cut.
- `pos_on` hides the train the camera rides; to watch a train, fix `pos` in the world and follow with `at_on`.
- From 1.3 km a 600 m train is 3 px tall: the span bar (`patti`) is what is seen, and at 12 px it hides the train
  completely (line 3 read as a red stick). Close views without a bar for "a real long train"; a thin bar (6 px) only in
  the wide diagram view.
- `chinh` tags on the far bank (z -300) converge in perspective and overlap; on the near bank (z +250) they sit below the
  track, apart from the train's own `sire` tags. Compute a tag's screen place before choosing its z.
- BIE's N8 corner mark ("Asli mein: … second", from any "N second" in a line) sits top-right, where the 3D clock sits by
  default: put the clock at `"ghadi": "tc"` on such lines. BIE-side: N8 should not mark a moment ("0 second") as a span.
- The player already puts every "?" line on a card at the top; my own question card under it is a duplicate.
- Big words are about 35 % of the frame wide: keep their x at 70-75 at most on the right; a count's text is a prefix
  ("raasta = train × 2300").
- A pin's ring goes exactly where the pin is, its label beside it: pin on the thing itself, never beside it.
- A measure's label sits at its middle: a half-way tick cuts it. Give such a measure no text and put its words at its end.
- A balance tilting in a 2×2 grid of story frames played by FILM was clean (jumps 1.9-2.1), and the tilts ran
  synchronised. Three cut parts could not do that, because BIE runs acts one at a time, 1.2 s apart.
- An AI picture ignores sizes asked in words ("the train from x 9 to 58" came back filling 72 % of the frame): look
  before placing, and spend a redraw when the line's motion needs room the picture does not leave.
