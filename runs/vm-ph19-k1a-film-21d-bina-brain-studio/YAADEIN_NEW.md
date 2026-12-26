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

# YAADEIN_NEW · h2-1d, job ph19-k1a-film-21d-bina (26 December 2026)

- **Look at a manch's clock first.** The stage writes `t = … s` in its corner. If it reads the same on several lines,
  the scene is frozen by the manch form's `hold` (code puts it at the "last told moment"). Here S1 stood at 60 s for 8
  lines and S2 at 30 s for 2, so nothing moved on "peeche khisakti" or "sarr se nikal jaati".
  - A steady motion has no last moment. Remove `hold` in the form.
  - A hold earlier than the shot's own anchor (30 < 36) is always wrong.
- **A frozen clock also freezes the view.** A riding camera's view label changes after its ease (1.2 s of story time),
  so under a stopped clock "Aapki train se" stands over the ground's labels (100 / 80 instead of 0 / −20).
- **`fit` on a shown-only motion:** code plays the whole model as a time-lapse (2.1c). On a line about a start
  ("chalne lagti hai") that is wrong: the local left a 120 m look within 2 s. Fit to the stretch the lines speak of
  (`[0, 22]`, real speed).
- **Give an arrow and its words their own ids.** `film_frame` keeps one box per sketch id, so the text's box replaced
  the arrow's and the camera leaned past the rolling ball. To keep a moving part's end in view, put its end box in the
  shot's `frame.things`.
- **A road seen from above needs a still camera.** When the camera follows the moving car, the parked-in-the-picture
  car slides on screen and reads as moving. Put the road in `frame.things`.
- **A part named after the line's plural** ("Do gaadiyan" on the one cut car) gets a ring and a label on one car, or on
  the other car when its target is beside it. Name it what it is ("Neeli gaadi").
- **Job ph18d's speck lesson came back unfixed in code's form:** the ball in the farmer's view was again a separate
  part, refused as a speck, and the train did not move. Until code folds a speck into its container, check every part
  under about 0.1 % in step 2 and the review.
