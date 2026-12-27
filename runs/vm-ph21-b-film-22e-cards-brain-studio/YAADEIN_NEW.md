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

## 26 December 2026 · 2.2e again, job ph21-b: the same heading from the fixed form (karo) and the thing cards

- **Cards made the numbers film work.** All 40 lines were written in karo; karo-report had 0 problems. Table 2.1
  (naap.talika) filled cell by cell on the spoken numbers, and code checked each row against x = 0.08 t³. The first
  run left the whole table empty.
- **Tie what belongs together with `jod`, then change only the source.** The Δt bar's lambai and shuru, and the
  P₁/P₂ dots, follow the chord's gap, so one badlo of the gap moves the bar, both dots and the chord together. The
  ratio dot follows 3.84 + 0.02 Δt² from the bar, and the road's fraction is worked out from the two clicks. Every
  frame was right, with no number written by hand.
- **No arrows from a board to a table's cells.** A long arrow across the screen crosses the other numbers (watch:
  "crossed" on 11 lines). The talika's own light (roshan_p/roshan_k) already shows where a number lands.
- **A live number gives away an answer.** `{maan|~4}` writes 3.840002 as "3.84", so the dot "answered" the question
  line before the answer line, and contradicted "never exactly 3.84". Where the exact digits matter, write them as the
  thing's naam (ank 0), one per spoken number.
- **A bar that fills its line hides the line's name.** naap.rekha writes its naam above the right end. Make tak a
  little longer than the longest bar (2.2 for a 2 s bar), and keep a click dot off the right end the same way.
- **A shot that comes back opens with the last state, stale boards included.** Line 35 opened with line 3's working.
  In a return shot's vastu, hide what the line does not use (dikhe 0) and show it on its word.
- **Timing a list of spoken numbers:** single-digit tokens ("2.0", "1.0") cannot carry `on`. For a change that should
  run with a spoken list, start it on the word before the list and give it the list's length in `ms`;
  `in_the_line` keeps it inside the line. The Hindi voice reads numbers slowly: line 5 was 15 s, not 8 s.
- **Small things:** "≠" draws as a broken glyph, so write words ("theek 3.84 nahi"). A ✓ icon (size 5) is bigger than
  its free-place estimate, so place it by hand off the numbers. A ring on an empty cell or a ring over a name
  means nothing; one ring per line is enough. A glow on a lamp that is already lit does not show; ring it.
- **Missing in BIE:** a talika head-size property (the head names are about 17 px at seven columns); car and road
  movers off the manch.
