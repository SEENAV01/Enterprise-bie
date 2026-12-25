# YAADEIN_NEW · h2-1d (Physics 2.1, relative velocity), 25 December 2026

- A chhaya line of shape "teer-bal" with a raasta (20, 21) came out of code as arrows only: no cut part, no act, even
  though maps.json gave the part. Look for "parts": [] on a moving line; add the part, placed.json and an act in the
  review. BIE fix: a teer-bal line whose thing has a cut part should move it as well as draw its arrow.
- The N8 corner mark reads "10 km per ghanta" as a time span ("Asli mein: 10 km per ghanta"): TIME_SAID in
  studio_film should not match a speed ("km per ghanta", "per second").
- Manch, riding camera: a fixed offset of −40 m shows the other train only while the gap is small; by line 9 it was
  200 m and the train was gone. Choose offset and width from the model's gap at the line's time (or BIE frames both
  movers itself).
- Manch, ground camera: watching one mover hides the other while the line subtracts its velocity; watch both and widen
  (700 m kept two 220-260 m trains readable).
- Manch faults to fix in BIE: a scene whose anchor puts its first line before the model's t = 0 shows the trains
  standing at "0 km/h"; a mover with negative velocity is drawn facing right with x as its right end, so it runs
  cab-last and 220 m off its model front.
- A person's thought as a pin draws a ring on blank wall: use a cloud with its tail to the head (in the sky of the
  picture, off the window that the line is about).
- An act "push" with follow true zooms the camera 2x onto the pushed part; for a ball carried by a train use follow
  false and with_part the train, so both move by the same amount and the ball's hole in the train stays covered.
- A board question answered a few lines later reappears in the corner of the last non-aside shot: do not add it.
- Station picture: two pillars in front of the trains would have been covered by the sliding train; one redraw without
  them (ask "nothing stands in front of the moving thing" in the first prompt).
