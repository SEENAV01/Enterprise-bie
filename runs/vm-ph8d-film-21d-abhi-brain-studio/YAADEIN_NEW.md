## 2026-12-25 · h2-1d (Physics Ch 2, relative velocity on two trains) · VM film job ph8d

- A cut part bigger than about 40 % of its picture is refused ("the cut covers 46% ... took the background"). The
  next train filling the whole window did not cut. Ask for a moving thing smaller in its picture, or cut it as two
  halves at a natural seam (a door edge) and move them together with `push` + `with_part`.
- BIE plays a line's acts one after another, at least 1.2 s apart; a `go` takes 1.9 s. Two things that must move
  *together* (two cars side by side) move with `push` on one and `with_part` the other. Two things at different speeds
  (trains at 100 and 80) cannot start together: show the gap with a measure instead, and put the need on the list.
- A part's label from `glow`, `push` or `leave` stands at the part's *drawn* centre, even after it has moved. Only a
  `go` is labelled where it arrives. So glow a part before it moves, never after; and give a part that moves away a
  name the line does not say, so no label stays on the empty place.
- A question line gets a card at the top (y 3-10), and a think question also gets BIE's own "?" and clock. Keep that
  band clear on question lines, and do not add your own "?" or clock. `board` questions stay to the end of the film,
  so use them only for a question that stays open.
- The `real_time` corner mark is also made from the line's own words, and `TIME_SAID` takes "100 km per ghanta" for a
  time span ("Asli mein: 100 km per ghanta" on every speed line). In a relative-velocity film that labels the
  relative speed "asli". This is a BIE fix (needs list), not something the form can do.
- E8's moving-word list does not know "bhaag rahi", "bhaagti", "ja rahi" or "aa rahi", so it rejects acts on four of
  this film's motion lines. Read `MOVING_WORDS` before planning which line carries the motion.
- When the look's page freezes (`watch.json` "frozen"), every frame after the first of a line is black, the first frame
  shows the *previous* shot in its transition, and words (`.skt`) are hidden there. Judge only placement from such
  frames, never motion or missing words, and say that the motion has to be watched again.
- Science checks of a chhaya world: in "station par do trainein" the platform was between the two trains, so the
  window would have shown it and the "my train moved" feeling would not happen. Check that a world can produce the
  effect its lines describe.
