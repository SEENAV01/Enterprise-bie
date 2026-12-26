## 26 December 2026 · 2.2e (Physics, Table 2.1, instantaneous velocity), job ph19e: a numbers film from a chhaya

- **A numbers heading has no verb in BIE's code.** `chhaya_film` has no "work it out and write it in its cell".
  Its aana-jaana moves a bead and writes nothing, and its `sutra` shape writes no formula: line 1 split METRE and
  SECOND into halves. The whole of Table 2.1 stayed empty for 26 lines. For a heading whose showing moment is a table
  (or a calculation), look first for numbers on the frames. Needed in code: a `hisaab` verb (a formula sketch for the
  working, a labelled dot flying the result, a text sketch in the cell, kept for the shot), and a `table` world that
  redraws its filled cells when its picture comes back.
- **A picture that comes back as a new shot starts clean.** Sketches do not carry over. Join same-picture runs that
  code split by length (a script film has no length limit), and redraw the state at the first line of every return
  (`on: ""`).
- **Code's scale reading catches numbers it should not.** Any map name that begins with a digit ("2 s", "3.92",
  "84") makes `scale_at` treat the picture as a scale. A road that starts "3.92 →" is then taken as a needle and
  nothing travels it, and `scale_numbers` writes 2-5 under curve points, so a "5" floats inside a graph. Start a road
  at a thing's name; check the frames for stray numbers.
- **`spin` is endless, and on a part that is not round it does not play.** A needle that must turn once to a value is
  `turn` with `turns` in degrees. It turns about the cut's centroid, not the hub (needs a pivot).
- **An image model draws curve shapes, not values.** Map the dots it drew; leave its axis unnumbered unless the
  heights were checked against the formula.
- **Timing:** a sketch's `on` is found by tokens of 2+ characters ([a-z0-9]). "2.16" is timed on "16", "1.0" cannot be
  timed at all, and "t₁" is timed as "t1". A move's label times the move ("3.86" flies on "86").
- **Bash in the review session is only `<job python> tools/film_check.py *`**, and the step's text did not give
  that path. Ask BIE to print the exact command in every step that asks for film_check.
