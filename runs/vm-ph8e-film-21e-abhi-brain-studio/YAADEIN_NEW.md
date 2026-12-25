# Yaadein from h2-1e (25 December 2026, Physics Ch 2, point objects, made from its chhaya)

- **A line's flip-book and visual.steps cannot share a shot.** The player holds a sentence clip's last frame on its
  canvas, the canvas is never cleared, and it sits above the step pictures. Line 9's wobble (frames 1-2-1) hid every
  later tip of the balance: lines 10-15 stayed level although `to_step` was in the data. Use steps alone, or flips on
  every line of the shot, until BIE clears a held clip canvas when its line ends. (BIE fix wanted: player `flip` with
  `hold`.)
- **SAM cannot split one thin object into two parts.** Cutting a long train into "front" and "rear coaches" with an
  outside point on the same train failed (20 % and 0 % of the points on the cut), and the train never moved. A whole
  thin train cut with points all along it, an outside point above, below and beyond, and a tight box works (S6, S8).
  Never plan a fix that needs a part cut out of the middle of one object.
- **Codex ignores exact lengths when two things must keep a ratio.** It was asked three times, and the train/bridge
  ratio came out 1.17 and then 2.08 (asked 1.5). The single long train alone (x 8-48 asked, x 6-50 drawn) came close.
  For a numerical whose lengths are the lesson, ask fewer things per picture, give each its width in plain words and
  in percent, and check the ruler before placing. Better, draw the lengths with BIE's own bars from the numbers, and
  in the end with the motion model (`bie/brain/saancha/gati.py`): its places and times, not the picture's.
- **A map of India by an image model:** ask for borderless land in a phone-map style, with unnamed city patches and no
  country outline; BIE pins the city names. It came out clean, with the route's shape right.
- **A balance as four grid frames** (level, a little, clearly, far) came out with jumps of 1.3-1.5. The pans hang
  straight in every frame, which a cut and turned beam cannot do. Keep this for any tipping or tilting thing.
- **Words: a count's text is centred on its x.** "Train ki lambai × 2300" at x 78 ran off the frame; keep a long
  count's centre at x 72 or less. A sketch text beside a hand-drawn outline gets "crossed" by it: keep text off
  outlines.
- **A pin points at its x, y, not at its label box.** Put the point on the thing itself (the city patch, the pan),
  never on empty land beside it.
