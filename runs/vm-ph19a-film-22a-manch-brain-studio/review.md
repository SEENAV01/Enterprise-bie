# h2-2a · review of the first build (step 3)

I looked at the frames of every line (614 frames, about 3 to 5 a line, more where something moves) and at watch.json,
form-report.json and film_check. Most faults came from three causes, not from single lines. I fixed each cause on
every line it touched; film.json for S1–S4, S7 and S9 is written again by hand from the chhaya.

## Causes (each seen on many lines)

1. **The car's act carried the stopwatch along.** Code wrote `push` with `with_part: ghadi` (the stopwatch as the
   car's "pusher"). On lines 1, 6 and 32 the whole stopwatch flew across the sky with the car and left a copy behind
   (watch: "a copy of part ghadi is left"). Fix: the car `go`es to its place; the stopwatch `spin`s where it stands
   while time runs, and `stop`s when the instant freezes.
2. **Word names placed on empty sky or field grew into areas of the whole sky or field.** In step 2 I put "kitni tezi",
   "displacement", "path length", "doori" and others on empty places. BIE's eyes grew each one into the whole sky or
   the whole wheat field, and code lit those as `area` sketches on lines 7, 27, 28, 30 and 33 (a yellow wash over half
   the screen). Fix: no area lights; words are written as text beside their thing. maps.json now puts these names on
   their things: the car, and the road between +20 and +50 m.
3. **Code's showing of the road lines was clutter, not the idea.** There was a branching "naksha" arrow over the
   stopwatch (5, 6), a long diagonal arrow from the car to the stopwatch for "velocity" (7, 40), the stopwatch's
   "kab" written over its own hand, METRE and SAMAY split into "M ETRE" and "S AMAY" ('s' is for second, not samay;
   29–33), and pins pointing at nothing. The displacement and path-length lines were never drawn on S7. Fix: each
   line does one clear thing on its word (below).

## Line by line (what was wrong → what it does now)

- **1**: the stopwatch flew with the car → the stopwatch runs and the car goes 0 → +50 m. "samay" sits under the
  dial and "position" where the car arrives. The voice now breaks after "kya hai?" (film_check C4).
- **2**: the lungs were pushed to the face, the Earth slid sideways with a copy left behind, the gold beads were big
  and the "Dharti" pin sat on the wall → the lungs breathe (`stretch`). The Earth turns about its own axis
  **anticlockwise**, as it does seen from above the North Pole. `spin` turns clockwise, which would be the wrong
  way, so it is two `turn`s of −180°. Faint sky-blue dots go from the nose to the lungs, "hawa" sits by the nose,
  and a dot with "dhuri" marks the axis.
- **3–4**: nothing happened (still for 4 and 6 s) → line 3: a ring round the train, then a maroon point travels on
  along the track to the horizon ("chalti cheez = ek point"). Line 4: the camera stands back and two measuring strips
  appear, "train: lagbhag 0.5 km" along the train and "raasta: sainkdon km" along the track. This fills code's
  "naapna, no two levels" gap.
- **5**: the naksha arrows lay over the stopwatch → the stopwatch runs, the car goes to +20 m, "kab" under the dial
  and "kahan" above the car. No force arrow (only describing).
- **6**: the stopwatch flew again → the car goes on to +50 m and "kitni tezi" appears over it.
- **7**: a yellow wash covered the sky and an arrow ran from the car to the stopwatch → a short hand-drawn arrow from
  "kitni tezi" to a clock mark with "ek pal par?", and a tick on "pal".
- **8** (the chhaya fix of step 1): the stopwatch stops, the car stands still, "Δt = 0" by the dial and "Δx = 0" at
  the car. Nothing moves on "na gaadi aage khisakti hai".
- **9**: a big "position" over the copied stopwatch and stray pins → "position" at the car, an orange displacement
  arrow from +20 to +50, and Δx/Δt with "average velocity" in the sky, each on its word.
- **10–24 (manch S5, S6)**: the camera followed the car 30 m wide, so the pole and O were never in view. The car was
  still moving on "pahunchi", and on line 20 the 50 m end of the −20 m arrow was out of frame → one fixed camera from
  −27 m to +57 m (0, ±20, 30 and 50 all in view), number-line steps of 10 m, and a flag "khamba (O)" at x = 0
  (`markers`). New anchors make the 20 → 50 m move finish within line 16, hold the car at 50 m through lines 17–19,
  and make the return to 30 m happen on line 20. On line 23, beads count 30 + 20 = 50 m (film_check).
- **25**: a red ✕ on the road and nothing else → under the road the places O, +20, +30, +50. A yellow path-length
  line +20 → +50 ("30 m"), then +50 → +30, and the count changes to "30 + 20 = 50 m" while the car goes to +50 and
  back to +30. "negative" is crossed out.
- **26**: the car drove off and no arrow was drawn → three orange displacements on their words: +30 m, −20 m, and
  "laut kar wahin: 0 m".
- **27–28**: the whole field lit up and the labels pointed at nothing → "path length = distance" under the yellow
  line. Then "30 m = distance?" over the unsigned arrow, which clears on "saaf" into the two clean names "path length"
  (yellow) and "displacement" (orange).
- **29**: "M ETRE", "S AMAY" → a white measure O → +20 "20 m" with "metre (m)", "second (s)" under the stopwatch (it
  glows), and "SI unit: m aur s".
- **30**: speed = doori ÷ samay written as a formula. "doori" is the yellow line, "samay" sits by the stopwatch.
- **31** (the chhaya fix of step 1): the formula becomes velocity = displacement ÷ samay, the yellow line becomes
  the orange arrow, and "disha" sits at its head.
- **32**: the copied stopwatch and overlapping words → Δx on the arrow, Δt by the stopwatch, Δx/Δt, and the big word
  AVERAGE VELOCITY.
- **33**: the formula m s⁻¹ and "s⁻¹ = per second".
- **34–39 (manch S8)**: the clock started at t = 14400 s, the end of the 4 hours. The car drove on past 200 km at
  30 km/h while line 35 said 50 km/h, and the number line read +200100 m. The cause is code's anchor from the fact
  "4 h" on line 34. Fix: new anchors, so the clock starts at 0 and each line shows its moment from the gati model:
  2000 s in the crowd (30), 4130 s at the signal (0) running to 7000 s on the open highway (80), then 10000 s for the
  speed gun. The car's own speed label now plays the speedometer. The cards are "Shehar A se Shehar B: 200 km ·
  4 ghante", "Signal: 0 · Highway: 80 · Bheed: 30" (code's card had left out 80), and "Speed gun: us pal ki tezi,
  safar ka average nahi". Still missing (needs list, plan.md): a speedometer dial and a police speed gun on the manch.
- **40**: the velocity arrow pointed at the stopwatch and "kis disha" pointed backwards (left) → a short cyan arrow
  from the car's front, pointing right along the road, with "kitni tezi" and "kis disha". "pal t" sits under the dial.
- **41**: the big word INSTANTANEOUS VELOCITY in cyan, and "instant = pal" by the stopwatch.
- **42**: "velocity" and a cyan "v" at the arrow's head.
- **43** (the chhaya fix of step 1): the frame is frozen and the cyan v arrow stays (the car is moving), "Δt = 0",
  v = Δx/Δt = 0/0 ?, and a ring round v.

## Other changes

- S9 had no cut parts (`parts: []`) while code gave it acts. It needs no moving part now: the instant is frozen.
- placed.json is unchanged for S1, S2, S4 and S7; flips.json stays empty (no grids).
- film_check: problems 0, dream_problems 0. Its three "shot S5/S6/S8: no picture in pictures.json" notes are BIE's
  own: the check does not skip manch shots, whose plate and movers BIE draws itself.

## Not done (needs BIE or a later round)

- The manch has no speedometer or speed gun yet (lines 36, 37, 39), and no way to replay the full 20 → 50 → 30 trip
  on line 22 after it has played (manch time only runs forward).
- maps.json: the points are corrected, but the eyes' grown areas for those names are left from the old points. They
  are regrown the next time the eyes run.
