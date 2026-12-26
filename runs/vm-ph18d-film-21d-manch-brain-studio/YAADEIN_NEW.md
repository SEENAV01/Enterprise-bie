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
