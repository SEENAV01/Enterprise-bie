# YAADEIN_NEW · h2-1e (2.1, the point object), job ph17-film-21e-manch, 26 December 2026

- **A manch scene can play black.** S10's plate (rail2) was drawn with one track under wires and poles, and
  `manch.lay_tracks` raised "no track found". The film page then showed a black stage for 11 lines (74 s) with only
  the subtitle. Look at build-report `dream_problems` and `missing` before anything else. Without new pictures, the
  lines go on a picture the film already has (same_as) with a diagram drawn to scale. For BIE: a failed stage should
  fall back by itself, and the plate's prompt should ask for no wires or poles over the track.
- **Small cut parts fail.** BIE rejects a cut under 0.05 % of the picture ("speck"): a 1.2 % dot on a phone map, or a
  3 %-long toy train on a relief map. Plan anything that small, if it has to move, as a kit move (`what: "dot"`, a
  colour name, `size: 2`) along the drawn road, from the plan onward.
- **`go` and `push` take the part's centre to `toward`.** To move a train 280 m, add 280 m in picture percent to its
  cut centre (`built/parts/result.json` gives the real cut box). Never aim at the place its front should reach, and
  never give the clock as `with_part`: it gets dragged along and leaves a copy.
- **Code's wrong-idea cloud printed the golden film's "e⁻ → ? → ADP"** on a physics line. Read every thought and text
  sketch code writes; the thought belongs on the line that holds the wrong idea (21), and the next line shatters it.
- **A world's misaal_ka_mel from another heading reaches the screen** as an analogy pin ("Earth ka rotation" on the top).
  I flagged it in step 1, but only line fields can be fixed, so it came through. The review must take such pins out.
- **Two-step check for "a name on empty space":** after a part moves (S5's train), every later pin and ✕ of the shot
  must use the part's new place, not its map point.
- **film_check:** the session's allow rule is `<job python> tools/film_check.py`, and the Python paths I tried were
  refused. When it can't run, look for broken commas and brackets with Grep (`,\s*[\]\}]`, `\}\s*\n\s*\{`) and say so.
