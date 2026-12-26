# YAADEIN_NEW: job ph19b, 2.2b (instantaneous velocity), 26 December 2026

- **A manch scene with an anchor loses its replay.** `manch.apply` sets `loop` only when the scene has no anchor;
  2.2's car moves only 0–6 s (x = 0.08 t³). The t_par anchor at line 3 then let the story clock run on in real time
  past 6 s, and the car stood at "0 m/s" for ten lines about a moving car. For a motion much shorter than its lines,
  BIE should loop between anchors (or clamp the clock inside the model's span), never run past it. In the review:
  remove the anchors, set `loop`, and give one fixed camera over the whole stretch.
- **`manch.road_lanes` can take a hazy sky band as the road.** On plate-sadak the "widest grey band" was the pale haze
  above the field (y ≈ 0.52), not the asphalt (0.65–0.69). The car drove on the far edge of the field, and the real
  road lay under the subtitle. Code fix wanted: require asphalt darkness and the band below the horizon, or use the
  near edge the plate's prompt states (66 %).
- **The model's facts on another script point give the manch nothing.** keph102_2_2's Table 2.1 facts are keyed to
  2.2-k11, and the film was 2.2-k4, so no card, chord or table came. The form can carry them by hand
  (`marks.graph.marks`: point, span, secant, tangent by line; `marks.table.rows` as [Δt, t₁, t₂, x₁, x₂, Δx, Δx/Δt];
  `cards` with `until`). BIE should match a drishya's facts by what they compute (ausat_v on the scene's mover), not
  only by `kahan`.
- **An abstract diagram must not be a `cutaway`:** a cutaway that is not an aside gets the living wave, and a number
  line wobbles. Use `photo` for flat diagrams.
- **A cut part cannot shrink:** a Δt bar that sikudti needs a shrink act (scale along one axis about one end, and
  stay). Until then: fade the part (`leave` toward its own centre) and draw green `measure` sketches. A shot that
  comes back (`same_as`) redraws the part whole, so it flashes before it fades.
- **With no thing to carry it, a raasta with no carrier moves whatever is cut** (the cloud pushed by the photo, the
  Δt bar sent to its own middle). Read the form's acts against the chhaya before the build; plan.md had warned about
  the missing "Click ka nishaan".
- **The corner mark reads "dhai hazaar saal pehle" and "350 saal pehle" as spans.** `studio_film.time_mark` should
  skip a span followed by "pehle" or "baad" (a date, not a duration). Until then, set `real_time` to the date itself.
- **This session could not run film_check** (Bash refused in don't-ask mode). The VM's permissions for the film
  review should allow `tools/film_check.py` in the form the step gives.

## The fixed form (karo), same day

- **`karo_problems` refuses the form's own optional label:** `likho` is itself a verb, so `{"teer": [a, b], "likho": ...}`
  and every `naap` (which needs its likho) count two verbs and fail "one verb ...". `by_karo` takes the first key, so
  the build would work. Fix in code: count `likho` as an extra when the entry's verb is `teer` or `naap`. In this karo
  the labels are separate `likho ... par` entries, and no `naap` is used.
- **An act on a cut part puts the part's name on screen** (player `doAct`: a glow names it at its top, a go at its goal
  after 1.9 s). A `likho` by the same part collides with it; put the words by the place the part goes, or skip the glow.
- **Nine aana-jaana / bharna-khaali lines have nothing the rules let move:** the clicks are painted pins (no "Click ka
  nishaan" thing), the ratio dot is not drawn, and the Δt bar is a part no line names ("patti" is never said; `Δt` is
  not read as its name) and cannot shrink. karo gives them arrows (teer) only, so `asked_motion_problems` may name
  lines 14, 20-22, 24, 25, 27, 28, 30. Needs: a click-mark thing in the vastu kosh, a dot BIE draws on a number line,
  a shrink act, and `_names_part` reading "Δt" as the Δt bar's name.

## The review of the karo film (step 3), same day

- **The frames confirmed it: 22 of 31 lines "still"** where karo had only arrows. The player can do what karo's verbs
  cannot, and the review used it: a `dot` move for a painted mark that moves (the clicks 3 s → 3.5 → 3.9 s; the ratio
  3.92 → 3.85), a `leave` act on the Δt bar, `measure` sketches for each smaller Δt, `at` on a move with no spoken label
  to time it on its word. karo needs a verb for "a mark moves" (a dot from a place to a place) that is not a cut part,
  and one for "a bar gets shorter".
- **A part's name decides whether a line names it** (`_names_part`: its 4+ letter words, else its short tokens). Naming
  the bar's part "Δt" (not "Δt patti") made every line that says Δt name it, honestly: the bar is Δt.
- **Code's scale numbers ("ank") are wrong on an abstract number line:** S7/S9/S11 got "0 1 2 3" climbing diagonally
  across the zero mark again (job ph19b too), and karo's fading list took the road's "3 4 5" away on line 15. `ank`
  should not be put on a diagram whose ticks carry no unit, and should never be faded by a karo line.
- **The corner mark still reads "dhai hazaar saal pehle" as "hazaar saal"** and "350 saal pehle" as a span; set
  `real_time` to the date until `studio_film.time_mark` skips a span followed by "pehle"/"baad".
- **The manch's graph marks went to the line with the most digits**, so line 5's secant and its 3.92 came on line 3, and
  line 9's two secants drew their labels on top of each other. One mark a line, on the line whose dekhna says it; split
  a line that says two secants, or label only the newest.
- **A karo word card that repeats a question line doubles BIE's own question card** (the qcard shows every "?" line):
  never `likho` a question the line itself asks.
- **Bash ran only `ls` and film_check this time** (python refused), so every form change was a text edit.
