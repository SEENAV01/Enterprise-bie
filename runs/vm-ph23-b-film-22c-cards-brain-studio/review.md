# h2-2c · review of the build from the fixed form (karo, cards) · step 3

I looked at the frames of every line (502 frames), watch.json, build-report.json and form-report.json. The cards
worked where they were meant to: the board writes the formula and lights its pieces, the Δt bar shrinks to 0.01 s,
the roads' ruler and the live fraction settle at 3.84 m/s, the x-t graph squeezes its t-scale while Δx/Δt stays 3.92,
the chord, P, P₁, P₂ and the triangle stand exactly on x = 0.08 t³. The science on the screen is right. Five causes
hit many lines, then line by line.

## Causes

1. **The manch shot S6 (lines 19-22) played 21 s of black with a broken image.** BIE's build: "the manch stage could
   not be made: ValueError: no road found on the plate" (`manch.road_lanes` finds no grey band wide enough on
   plate-sadak, whose road is thin and broken by its lane dashes and edge lines). No new picture and no code change in
   this step, so S6 now stands on the straight-road picture (`same_as` S2) with BIE's cards: a dark panel holding the
   stopwatch and an x-t graph (0-6 s, 0-20 m); L19 the car drives and the stopwatch runs 0 → 6 s, the axes come on
   "banate"; L20 the car glows (film_check rule E2: the line only names it) and six points of x = 0.08 t³ appear one
   by one; L21 gold arrows run along the time axis on "leti" and the position axis on "khadi"; L22 the curve grows
   through the points on "jodo". For BIE: the road finder needs a fix (or a plate with a wide plain road), and a manch
   that cannot be made should fall back to something visible, as the track finder already does.
2. **Changes on words BIE's voice clock cannot find came at the line's start** (`studio_film.said_at` skips one-letter
   words and stop words: "v", "by", "ek", "3", "4", "5", "P", "Δx" → 0.3 s). Worse, `in_the_line` ends each change before
   the same thing's next one, so one early change pulled every earlier one with it: line 3 lit all five pieces of the
   formula in its first two seconds. Every such word is now a word the clock finds (line 3 "padhte" … "zero"; 15
   "jaise", "hain"; 24 "upar"; 28 "minus"; 29 "point", "velocity"; 30 "yaani", "tak"; 31 "interval"; 32 "P₂"; 34
   "velocity").
3. **Words on light ground** (watch: under 3:1): white text on a pale sky (the stopwatch reading), red click numbers on
   grass, white "ink" text on the white graph card of S9. Fixed by a dark plate under the reading (S2), the clicks'
   numbers off (S5), BIE's dark "thought" ink on the white card (S9).
4. **A label that changes its form cross-fades into itself** (L27: the triangle's "Δt" and "Δt = 2 s" stood on each
   other while ank went 0 → 1). The triangle now carries its numbers from the start of S8 (the book's 2 s and 7.84 m).
5. **A world that comes back opened as it last stood and then animated back** (S10 opened with S8's squeezed scale,
   the triangle and the chord, and undid them during L29). S10 now opens restored: t-scale 2-6 s, triangle and chord
   hidden, the chord's slope hidden until L34.

## Line by line

- **1** Formula place lights on "likhna", "exam ki likhawat" kept; the exam star added on "exam" (sawaal: no star).
- **2** Right: "v = lim Δt→0 Δx/Δt" written on "likhte".
- **3** All pieces were lit in the first 2 s (cause 2): now v on "padhte", = on "barabar", lim on "limit", Δt→0 on
  "tends", Δx/Δt on "zero" (no word for Δx is findable; it comes about half a second early).
- **4** Right: Δt→0 lit, the green Δt bar shrinks from 2 s to 0.01 s on "zero" and stays seen.
- **5-7** Right: ratio lit, limit lit; "v = dx/dt" written with "dee x by dee t"; the light goes limit → dx/dt.
- **8** DIFFERENTIAL COEFFICIENT and "exam: derivative" right; the exam star added.
- **9-10** Right: dx ≈ (dx/dt) × dt written, the small triangle dt (green) and dx (orange) on its line; (dx/dt) lit with
  "coefficient = gunak".
- **11** Right: the cyan arrow grows from the car's front with "dar", RATE OF CHANGE / OF POSITION W.R.T. TIME. The
  stopwatch reading "t = 0 s" was 1.81:1 on the sky: a dark plate under it.
- **12** The arrow vanished at the line's start and nothing happened for 5 s: now a ring on the stopwatch on "second",
  and the arrow fades as the car starts on "gaadi"; the car goes 1 s on, the reading turns to t = 1 s, the measure
  "dx/dt × 1 s" spans the trip.
- **13** Right: the question card, the limit line lit, p2 and p3 cleared.
- **14** Arrows only, and BIE's check: "the line says 'nikalte' but nothing moves". Now two gold dots leave the plaza,
  "graph" down the left road on "graph" and "table" down the right road on "table"; "graphically" and "numerically"
  under the signboards stay.
- **15** The four rings were radius 4 and lay on each other like a chain, one came at the start ("ek"): rings now
  smaller (no overlap), with the numbers 1-4 inside them, on "chaar", "kadam", "jaise", "hain"; the numbers stay as
  the stops' names through lines 16-17.
- **16** Right: 4 s marked on the ruler on "pal", the green interval 3-5 s on "barabar", the fraction 7.84 m / 2 s =
  3.92 m/s on "average"; rings made smaller.
- **17** Right: the interval shrinks to 0.2 s and 0.02 s, the fraction works out 0.0768 m / 0.02 s = 3.84 m/s and its
  answer is ringed on "tikti", "v = 3.84 m/s" at the destination; rings smaller.
- **18** A stream of seven gold balls ran along the road (the chhaya's background car as a looping "dot" flow): removed.
  The click numbers 3.75 and 4.25 were red on grass (2.3:1): numbers off, the two red clicks still close in on the
  gold 4 s mark; camera, graph card and table rings kept. The analogy pin (film_check) is the chhaya's choice: left.
- **19-22** Black (cause 1): rebuilt as above.
- **23** The vertical side ran slanted from x 84 to the slope's top at x 88 (the eyes moved "dhalaan ke upar" to 88, 56
  after the form was written): the flat side now ends at x 88 and the vertical stands at x 88; "upar" beside it,
  inside the triangle. maps.json and karo.json's anchor line corrected to end at x 88.
- **24** Same sides; "10 m upar" came with "100 m aage" ("10" matched inside "100"): now on "upar"; the slope formula
  sat on the road, now in the open sky (y 30).
- **25** Right: triangle on the chord between 3 s and 5 s, slope = Δx/Δt = average velocity; the triangle now shows
  Δt = 2 s and Δx = 7.84 m from here on (cause 4).
- **26** The units came as renamed labels ("Δx (m)"); now the "m" of 7.84 m and the "s" of 2 s are ringed on "metre"
  and "second", then slope = m/s = m s⁻¹.
- **27** Labels covered each other (cause 4): fixed. The squeezed t-scale, the steeper angle ringed and "kona ✕,
  Δx/Δt ✓" with dhaal = 3.92 m s⁻¹ unchanged are right.
- **28** The orange Δx arrow lay at y 79.5, under the three-line subtitle: raised to y 74.5 on the road. "slope −,
  velocity −" and "Δx −" were white on the white card (1.29:1): dark ink. The Δx side came at the line's start: now
  on "minus".
- **29** Opened mid-way back from S8's scale (cause 5): S10 opens restored; P on "point", the arrow from 4 s on
  "velocity".
- **30** All three rings came at once: 4 s on "beech", 3 s on "yaani", 5 s on "tak".
- **31** Right: CENTRED AT t = 4 s; the ring at 4 s on "interval".
- **32** The chord came with "dhaal = 3.92" already (S10 opened with its slope on): the slope now waits for line 34;
  the arrow to P₂ on "P₂".
- **33** Right: CHORD / SECANT, P₁ and P₂ ringed.
- **34** The green interval bar ran through the triangle's "Δt = 2 s": the bar is now hidden on "Toh" (the triangle's
  base is the same 3-5 s); v̄ = 7.84 m / 2 s = 3.92 m s⁻¹, dhaal = 3.92, "4 s ki velocity" ✕ right (x(4) = 5.12 m,
  the true velocity at 4 s is 3.84 m s⁻¹).

## Not fixed here (for BIE)

- The manch's road finder (`manch.road_lanes`) on plate-sadak, and no visible fallback when a road stage fails.
- `said_at` cannot time a change on "v", "Δx", "P" or a digit; the maker can only choose a neighbouring word.
- The world's corner tag ("Position-time graph") covers the axis's first number "2" when the subtitle has two lines.

film_check after the fixes: 1 problem, the S5 analogy pin (the chhaya's choice, as in the golden film), dream_problems 0.
