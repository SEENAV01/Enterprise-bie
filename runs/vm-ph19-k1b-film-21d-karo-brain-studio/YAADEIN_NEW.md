# YAADEIN_NEW · h2-1d, job ph18d (26 December 2026)

- **Manch: read the built page's `tracks` before reading the frames.** Here they were near 0.4941 and far 0.4952: one
  line. The second train hid behind the first for 9 lines, then met it head-on on the same rails. At 640 px a hidden
  train looks like "no train", so search the page for `"tracks"`. The form cannot fix it: it is `manch.lay_tracks`
  re-finding only the laid track.
- **Manch cards** built from a fact's `kya` are the line said again. They wrap to three rows, end in "…" and cover the
  far mover's label. Write each card as the working only ("80 − 100 = −20 km/h", "Minus = peeche ki taraf"), and never
  repeat a number the mover's label already shows (PH-7).
- **`manch.json` is written before fixes.json is read.** A sutra the plan corrected (line 11, "−80 − 100 = ?") still
  reaches the screen: change its card in film.json in the review.
- **The cutter refuses a part under about 0.05 % of the picture ("a speck").** One refused part leaves the whole shot
  without a plate, so nothing moves (line 21: neither the car nor the ball).
  - A small thing that a big part carries (a ball inside a train) is an inside point of the big part's cut, never a part
    of its own.
  - In step 2, check each small part's share before mapping it.
- **Code's teer-bal arrow on a picture world runs from the map's "Velocity ka teer" point to the road's end.** A point
  put in the sky or on the bench gave long slant lines that read as roads (lines 20, 21, 22, 24).
  - In step 2, put "Velocity ka teer" just ahead of the moving thing, at its own height.
  - In the review, draw sums head-to-tail where the line adds (100 + 10).
- **No `flow` mapped for a train, a window or a road** worked: the frames show the motion through the acts, with no stray
  dots.
- **film_check runs only as** `/var/lib/bie/venv/bin/python tools/film_check.py --film ... --question ... --pictures ...`
  from the repository. Any other python is refused.

## karo (job ph19-k1b, 26 December 2026)

- **`karo_problems` counts `likho` as a second verb** beside `teer` or `naap` (`likho` is in `KARO_VERBS`), so the form the
  task itself gives (`{"teer": [a, b], "likho": ...}`, and every `naap`) is refused as "one verb". BIE fix: leave `likho`
  out of the verb count when `teer` or `naap` is there, with a test. Until then, write an arrow's words as their own
  `likho` with `par` on the arrow's end.
- **A cut part's karo name is where it was cut, not where it went.** After the blue car went on line 22, "Do gaadiyan"
  in a teer or likho still meant its first place; marks on lines 23-24 use the map points where it stopped ("paas",
  "baayan lane ki or (zara sa)").
- **The maps lack the points some showings need:** two equal arrows ahead of both cars (23) and head-to-tail 100 + 10
  arrows (21) need lane and sky points the maps do not have, so 23 has one "ek hi raftaar" arrow and 21 a formula over
  two separate arrows. In step 2, map a point ahead of each moving thing and the ends of any arrows the dekhna adds.
- No colour in karo: the dekhna's green velocity arrows and magenta force arrow (25) come out gold.

## Review of the karo film (job ph19-k1b, step 3)

- **Manch `hold` freezes the lesson.** S1 held t = 60 s from line 2 to line 9: two trains standing for 8 lines, and the
  camera's line times collapsed, so the "Aapki train se" view kept ground numbers. S2 held t = 30 while its own anchor
  said line 15 is t = 36, so the opposite train froze nose to nose and never went "sarr se".
  - In the review, read `hold`, `anchor(s)` and `fit` in each manch shot before the frames: a clock stuck at one
    value ("t = 60.0 s" on every frame) is this.
  - BIE fix: no hold for a motion whose later part only repeats the told velocities, and never a hold below the last
    anchor.
- **A shown-only motion time-lapsed whole (`fit` 0-180 s) loses the moment the lines are about.** The local train "chalne
  lagti hai" left the frame within line 16, so 17-18 showed one train. `fit` should cover only the stretch the lines
  speak of (here 0-16 s).
- **karo marks stay where they are drawn; karo parts move.** Velocity arrows and labels of a thing that goes (the rail
  car, the blue car) belong where the thing is not: in the sky above it, or at its nose. On the thing they are left
  behind and pile up on each other.
- **The build's maps.json was step 2's, not the one karo was written against:** "patri (daayein)" had moved from
  (63.6, 42.1) back to (60, 50), and khet had its "Gend" part again. So karo's teer resolved to a slanting line. Read
  maps.json again in the review before trusting a karo point.
- **A karo `bada` never leaves:** "Relative velocity" from line 22 stayed and covered line 24's words. Give it a
  `"do": "gone"` on the next line (BIE: by_karo should do this itself).
- **An act's name label cannot be switched off in the form** (`named` is not in the act's schema): a part named for a
  pair ("Do gaadiyan") is labelled with the pair's name. Name a cut part for the one thing it is.
- **A part that goes far can leave the frame when the camera leans in** (line 20: ball to x 91). Keep a goal 10-15 %
  inside the edge.
