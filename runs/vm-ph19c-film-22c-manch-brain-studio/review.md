# h2-2c · review of the first build (step 3)

I looked at the frames of every line (502 frames, twice a second where things move), and read watch.json,
form-report.json and the form itself. The first build was far from teachable: the board's formula never appeared,
the graph lines never drew the chord or the triangle, and many names sat on empty paper. Most faults had **causes**
that hit many lines, so the fixes go by cause, then line by line.

## Causes (each touched many lines)

1. **No formula on the board (lines 1-10, 13).** Code wrote sparkles at the board's centre and pins on empty board
   ("dee x by dee t", "derivative", "coefficient = gunak" with rings pointing at nothing), but never the formula itself.
   A learner saw a black board for 70 s. Fix: BIE's `formula` sketch (MathJax), written on its word, with the reading,
   the rings and the arrows placed on the formula's parts.
2. **Pins pointing at empty places (S1, S4, S7, S8, S10).** Pins whose place is a label spot (not a thing) drew a ring
   on blank paper, grass or sky ("slope = 10 ÷ 100" circled in the sky, "aage" on grass). Fix: such words are text
   sketches or measure labels on the thing they name; no pin without a thing under it.
3. **Pins of S8 stayed into S10** (a picture shown again keeps its names): "slope = Δx/Δt = average velocity", "Δt",
   "s", "Δx", "m s⁻¹" sat on the graph through lines 29-34 and crowded P, P₁ and P₂. Fix: S8 and S10 use sketches only
   (no pins), each removed when its idea is done.
4. **The `naapna` measure at a fixed x = 62 (lines 23, 25, 26, 30, 34).** Code draws a line's measure at x 62 between
   the map's two levels. On the hill it stood in the grass, away from the road; on the graph it crossed the curve and was
   neither Δx nor Δt of any chord. Fix: the measures are drawn on the triangle's own sides (Δt green along the bottom,
   Δx orange up the side), the hypotenuse being the road or the chord.
5. **`follow` and `with_part` on moving parts (lines 12, 16, 17, 28).** The camera chased the car and the card,
   cutting the stopwatch and the graph out of the frame; `with_part` dragged the Δt patti with the card and the orange
   displacement arrow with the car (line 28: the arrow slid off the frame with the car). Fix: `go` with no follow and no
   with_part; the camera stays on the whole picture.
6. **The eyes' "names" polygons** lit wrong areas (a shaded strip at y 35-40 for "Position-time graph", an orange
   wedge for "rekha" that was neither the chord nor the triangle). Removed from the form.

## Line by line

- **1** Exam star kept; a chalk line now marks where the formula will be written ("likhna").
- **2** The formula v = lim(Δt→0) Δx/Δt is written on "likhte" (it was never on the screen).
- **3** The reading appears part by part under the formula: v, barabar, limit, Δt tends to zero, Δx by Δt, each on
  its word (the sparkle at the centre showed nothing).
- **4** A ring round the lim's subscript on "neeche"; a green Δt strip under it shrinks on "zero", "taraf", "raha" to
  "Δt → 0" (the Δt patti of the chhaya; it never touches zero).
- **5** A ring round the ratio Δx/Δt on "ratio"; an arrow from lim to the ratio on "limit".
- **6** "= dx/dt" written beside the limit on "dx/dt"; "dee x by dee t" under it on "padhte" (was a pin on blank board).
- **7** An arrow from dx/dt back to the limit on "wahi"; a sparkle on dx/dt on "chhote".
- **8** DIFFERENTIAL COEFFICIENT kept; "derivative" written under dx/dt (was a pin on blank board at 70, 70).
- **9** The small triangle top right: green dt, orange dx, its hypotenuse; then dx ≈ (dx/dt) × dt written on
  "lagbhag" (nothing was on the screen).
- **10** A ring round dx/dt inside that formula on "gunak"; "coefficient = gunak" under it.
- **11** RATE OF CHANGE OF POSITION WITH RESPECT TO TIME ran off both sides of the frame: now two lines. The cyan
  velocity arrow at the car's front on "dar" with "dar" on it (no arrow was drawn; "dar" floated in the sky).
- **12** The camera followed the car and the "Gaadi" pin stayed behind where the car had been: now the car goes from
  +20 m to aage with the whole road in view, the stopwatch dial turns, the measure "dx/dt × 1 s" spans the trip on
  "chalti", a tick on "second". The velocity arrow fades as the car leaves, so no arrow is left behind.
- **13** The question card stood on an empty board: now v = lim Δx/Δt = ? is written and the "?" is ringed on "kaise".
- **14** The card went down the graph road alone and "v = ?" floated off the plaza: now the card steps to the fork,
  "v = ?" under it, an arrow down each road with "graphically" and "numerically" under their signboards.
- **15** Nothing happened: now the four stops are numbered 1-4 between the roads and the matching gates on both roads
  are marked on "ek jaise".
- **16** The camera chased the card and the Δt patti was dragged with it: now the card goes to stop 2; on the ruler,
  4 s is ringed on "pal", equal green bands on both sides on "barabar", v̄ = Δx/Δt written on "average".
- **17** The card's last trip is not on this line (BIE's check: the line does not name the card), so the strip itself
  (part renamed "interval", the word the line says) squeezes on "chhota", the bands narrow, and the destination is ringed
  with a chime on "tikti".
- **18** A brown line ran from the camera to the tape: removed. Two red click marks now slide from 3 s and 5 s towards
  4 s through the line, the camera flashes on "click", the graph card and the table card are ringed on "graph" and
  "numbers", the tape reads 3 s, 4 s, 5 s (was 3, 4, 5), and the analogy is named: click ke beech ka gap = Δt.
- **19-22 (manch)** Left as BIE's code made it: the car runs, the x-t graph grows with it and the clock counts. Seen,
  not fixed here: the full curve shows faint before the car reaches it, and lines 20 and 22 (a point at each tick, the
  points joined) are one growing line, not dots that join; the car's marker sits about 3 m behind its front at t ≈ 0.
- **23** A vertical gold measure stood in the grass at x 62: now the triangle on the road itself, green "aage" along the
  bottom on "aage", orange "upar" up the side on "upar".
- **24** The walker's feet ended 7 % below the road (his centre was sent to the road's height): now he walks up to the
  triangle's top corner standing on the road. The sides read "100 m aage" and "10 m upar"; slope = 10/100 is written
  on "slope" (was a ring round empty sky).
- **25** The chord P₁P₂ was never drawn; a shaded wedge and a measure across the curve stood instead. Now Δx (orange)
  on "upar", Δt (green) on "aage", the chord joining two points of the curve on "rekha", and slope = Δx/Δt = average
  velocity written on "slope" (fix of plan.md: a line of the car's own curve).
- **26** "m" and "m s⁻¹" overlapped (6 % apart): now "m" by Δx, "s" by Δt and m/s = m s⁻¹ written on "aata".
- **27** Only a green tick showed: now the angle at P₁ is ringed on "kona", a copy of the triangle with its t-side half
  as long (the same Δt on a changed scale) is drawn on "scale", its steeper angle ringed on "badal", and "kona ✕
  Δx/Δt ✓" on "velocity" (fix of plan.md).
- **28** The camera followed the car, cutting the graph, and the orange arrow left with the car: now the car drives to
  O in full view, the displacement arrow stays and glows, the falling line gets its Δt (green) and a downward Δx −
  (orange) on "Δx", and "slope − velocity −" on "slope". The arrow sits near the bottom of the picture; its lower edge
  is close to the subtitle band.
- **29** P was a pin with a ring: now "4 s" under the axis, a thin line up to the curve, the point P and its name.
- **30** A gold measure crossed the curve at x 62: now the green Δt = 2 s band from 3 s to 5 s, 4 s ringed in the
  middle, 3 s and 5 s written under the axis.
- **31** CENTRED AT t = 4 s kept; the extra "centred" text and the Δt patti pin removed.
- **32** Only a ring at P₁: now thin lines up from 3 s and 5 s, the points P₁ and P₂ with their names, and the amber
  chord P₁P₂ drawn on "rekha".
- **33** CHORD and SECANT both as big words, and "chord / secant" on the chord itself.
- **34** A measure across the curve and an X at the wrong place: now the triangle on the chord (2 s, 7.84 m),
  7.84 m / 2 s = 3.92 m s⁻¹ and "average velocity, 3 s se 5 s" written, P ringed red with "4 s ki velocity ✕".
  The numbers are the book's own (x = 0.08 t³).

## Not fixed here (for BIE)

- The graph in S8/S10 is drawn bent in the frames (wavy grid, bowed axis), while the picture itself is straight;
  something in the player bends it. I could not find the cause from the form. It is BIE's to look at.
- film_check names "shot S6: no picture in pictures.json": S6 is the manch's own stage (its plate and car come from
  manch.json), so this is the check not knowing manch shots, not a missing picture.
- The words still standing on the screen through the S1 board lines (formula pieces) depend on MathJax drawing them at
  the build; the build report will say if a formula could not be drawn.

film_check after the fixes: problems 0, dream_problems 0 (only the S6 note above).
