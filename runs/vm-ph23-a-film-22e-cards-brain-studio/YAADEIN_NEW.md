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

## 27 December 2026 · 2.2e again, job ph23-a: the same heading from cards (karo.json), reviewed

- **The cards fixed what ph19e could not.** Table 2.1 fills cell by cell on its words, the board writes each working, the
  chord closes in on P, and the meter, the live fraction Δx/Δt and the small table carry the model's real numbers
  (3.84 + 0.02 Δt², 6.000002 at 5 s). No science fault was on screen. Tie numbers that belong together with `jod`
  (the bar and the chord's gap, the dot and Δt): they stay one truth while they move.
- **A card's limits are checked before anything else.** One number below its minimum (the board's `unchai` 3.2 < 4)
  rejected the whole world, and every later line then read "not a thing of this world": 234 problems from one cause.
  Read each card's min and max before writing `duniya`.
- **The camera cannot rescue a small card.** It leans in at most 1.3×. A card scales about its own x, y, so a thing
  cannot be big in one line and small in a corner later. When the first lines of a world speak of one small thing
  (line 5's intervals on the small graph), give those lines their own shot with that thing large; a later shot of the
  same world opens with its own `vastu`.
- **A badlo lasts up to 2.6 s, and a new one starts from wherever the last one is.** Numbers said quickly one after
  another ("2.0, 1.0, 0.5, 0.1, 0.01") then blur into one glide, with read-outs like 0.5811 between them. Give such
  steps a short `ms` (0.6-0.7 s) so each lands on its word.
- **A light that glides passes every box on its way** (`roshan_k` 7 → 1 lit t₁ when Δt was said). To jump, set it to
  0 and then to the new box on the same word.
- **A board emptied of old working stands as an empty dark box.** Hide it (`dikhe` 0) until the next working comes.
- **A mark that stands where a dot is (the 3.84 nishaan) crosses the dot's name.** Drop the dot's name in those shots
  and name the dot through what the lines write next to it.
- **A big word placed by free room early in a line can land on a thing that grows later in that line** (LIMITING VALUE
  on "Δt = 2 s"). Put big words in the top band when a card grows under them.
