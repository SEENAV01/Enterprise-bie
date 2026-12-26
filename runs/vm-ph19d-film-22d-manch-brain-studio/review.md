# h2-2d · review of the first build (step 3)

I looked at the frames of all 34 lines (`frames/`, two a second), plus watch.json, form-report.json and the cut parts in
`built/parts/`.

## Causes behind many lines (fixed for every line they touched)

1. **Names pile up and drift on the graph.** Code pinned the names, and `jagah.settle` pushed them off the drawn lines:
   - "P" landed 7 % under P; "T₁" landed 8 % off the tangent's end; "P₁ aur P₂" floated in empty grid.
   - Every pin stayed as a small name for the rest of the shot. By line 17 the left half held eight stale names
     ("Curve", "P₁ aur P₂", "Q₁ aur Q₂", "T₁", "Tangent", "Δt patti", "P", "TANGENT").
   - Fix: on the graph, every name is now a text sketch at its exact point on the drawn figure (P, P₁, P₂, Q₁, Q₂, T₁,
     T₂ placed off the lines, read from the ruled copy). Each is faded when its job is done. There are no pins, so
     nothing is remembered and recalled.
2. **A lit "area" was drawn as a broken staircase.** The eyes grew "Position-time graph" and "T₂" into blocky polygons,
   and lines 2, 3, 14 and 24 lit them as yellow blocks. Line 27 lit the globe's grown area (a continent's outline) on
   the flat-ground picture. All area lights are removed. Each axis now lights as a gold stroke along itself, and line 27
   gets an oval on the ground around the man's feet.
3. **Labels of the whole graph over the close-up (lines 28-33).** S7 recalled every S1/S4/S5 name and the tick
   numbers onto `graph-paas`, at the whole graph's coordinates. Fixes:
   - S7's first lines draw only close-up marks, in the close-up's own coordinates (P at 50, 50.2).
   - Line 31 goes back to the whole graph (`to_step` 0), since P₁ and P₂ are not in the close-up.
   - S7's `visual.steps` is set to ["graph", "graph-paas"] (it was empty: film_check's "to_step 1 is not one of this
     picture's steps").
4. **Nothing moved where the chords should move.** The tangent was never drawn in on line 13, Δt never shrank on lines
   18 and 22, the chord never came down to the tangent on line 24, and the tikona sat on the chord on the tangent lines
   16 and 25. Now:
   - Each chord is drawn as an amber stroke when its line names it.
   - The Δt patti is a green measure on the t axis that shrinks: 2 s → 1 s → 0.5 s → 0.1 s → "Δt → 0".
   - The ends slide along the curve (gold dots) on lines 19, 21 and 23.
   - On line 24 the chords P₁P₂ → Q₁Q₂ → Δt 0.5 s → Δt 0.1 s come down one after another, each a little less steep,
     and settle on the purple tangent (the corrected chhaya: down onto P, not turning round it).
   - The tikona of lines 16 and 25 is on the tangent; that of lines 17, 20 and 31 is on its chord.

## Line by line

| Line | What was wrong | Change |
|---|---|---|
| 1 | The camera's lean at 1.25 cut the x axis off | Zoom 1.0, whole figure |
| 2 | Staircase-shaped lit area over the graph; no numbers on the x axis | Gold stroke along the khadi axis; "x (m)"; numbers 0, 4 … 20 by the ticks; a "2 m" measure between two ticks |
| 3 | The same staircase; a stray "Asli mein: aadhe second" card (real_time) | Gold stroke along the leti axis; "t (s)"; numbers 2-6 under the ticks; a "0.5 s" measure; real_time removed |
| 4 | Dots moved, but nothing showed "x badhta / t badhta" | Rings on both arrowheads, a dot up each axis, "x badhta" and "t badhta" |
| 5 | A big ring at the curve's foot | The blue curve traced in gold; "curve: gaadi ki position" |
| 6 | "gaadi tez → curve kada" cut off at the left edge, over the road; a white smear on the road where the car was | Words moved into the graph's empty corner. The car's place is patched from clean road (`fill_from`). Gold marks beside the road at the curve's height for 2…6 s, each joined to its curve point by a faint line: place on the road = height on the graph, and the steps grow each second (the chhaya fix of step 1) |
| 7 | A glass sound with nothing breaking; the manch does not act the wrong idea | Sound removed. The wrong idea on the manch is a need for BIE (below) |
| 8 | The board "? kab, kahan" stood in the corner for the rest of the film | Board entry removed |
| 9 | Manch: no vertical line cutting the curve once | Left to the manch (need below) |
| 10 | P pinned under P, a sparkle on P₁ | Ring on P, "P" beside it, a dashed guide from P down to 4 s |
| 11 | Only "P₁ aur P₂" floating; no Δt patti | Rings and names on P₁ (3 s) and P₂ (5 s), guides to the axis, green measure "Δt = 2 s" |
| 12 | Same for Q | Rings and names on Q₁ and Q₂, a second green measure "1 s" above the first |
| 13 | The tangent not drawn in | A purple stroke draws along the tangent on "rekha"; ring at P on "chhooti" |
| 14 | T₁ and T₂ off their ends; a yellow staircase | "T₁" and "T₂" at the two ends, gold dots on the ends |
| 15 | — | An arrow along the curve's direction at P on "disha"; big word TANGENT (one of only two big-word lines) |
| 16 | Tikona on the chord, its label over the chord | Tikona on the tangent (green Δt leg, orange Δx leg), "v (4 s) = tangent ka slope" in the empty lower right; chime |
| 17 | The card stood far from its chord | Amber stroke on chord P₁P₂, its tikona, "Δx = 7.84 m", "3.92 m s⁻¹ = average (3–5 s)" |
| 18 | Δt did not shrink | The 2 s measure fades and a 1 s measure appears; guides at 3.5 s and 4.5 s |
| 19 | — (the dots moved, but old names cluttered the picture) | Dots slide P₁→Q₁ and P₂→Q₂ along the curve, the P₁P₂ stroke fades, the Q₁Q₂ stroke draws in |
| 20 | No comparison | Q₁Q₂'s tikona, "Δx = 3.86 m", "3.86 m s⁻¹ = average (3.5–4.5 s)", "3.86 < 3.92: thodi kam jhuki" |
| 21 | A brown "road" drawn from the corner to P₁ (the camera's guessed road) | Removed. Two clicks (sparkles on the t axis) at 3 s and 5 s, then nearer at 3.5 s and 4.5 s; the ends slide again; arrows along the curve towards P |
| 22 | Nothing shrank | Δt 0.5 s, then 0.1 s, each with its chord nearer the tangent |
| 23 | — | Dots slide from Q₁ and Q₂ to P; the tangent glows; ring at P |
| 24 | A stray yellow block at the right; the chord never became the tangent | Chords one after another, each lower and less steep, ending on the purple tangent; "Δt → 0"; chime |
| 25 | Tikona on the chord | Tikona on the tangent; "v (4 s) = slope" |
| 26 | — | A ring round the globe on "gol" (faded before the step to the flat ground) |
| 27 | The globe's continent outline lit on the man's legs | A gold oval on the ground round his feet; "bahut chhota hissa" |
| 28 | — | Zoom towards P, then the close-up (step 1); no marks in the wrong coordinates |
| 29 | Old names and tick numbers on the close-up | Close-up only: a gold straight stroke along the curve-and-tangent, "tangent", "P" |
| 30 | ✕ on empty ground, not on the chord | ✓ by the tangent and ✕ on the dashed chord of the close-up, with its name |
| 31 | The close-up has no P₁ or P₂ | Back to the whole graph (`to_step` 0); chord P₁P₂ stroke, rings on its ends, tikona, "average (3–5 s)" |
| 32 | Nothing | Four lines (Q₁Q₂ and two nearer chords) draw in, one after another, on top of the tangent: one thick blurred band at P |
| 33 | The lens searched over P₁ and P₂ | The lens searches round P, where the lines merge; "farq nahi dikhta" |
| 34 | The cut card left its stand and a dark smear behind; "v = ?" stayed behind at the fork; the card landed over the table board | No cut. The card stays painted with "v = ?" on it. A labelled dot "limit: v = ?" travels from the graph road over the fork onto the table road, along a curved gold arrow. The table board is ringed on "numbers" |

## Not fixed here: needs for BIE

- **The manch does not act a line's wrong idea (line 7) or a line's own mark on its graph (line 9's vertical line at
  each t).** Its sentences carry only the motion and the cards. These are manch features to build: a thought-style
  ghost of the car climbing the curve, broken with ✕; a vertical line sweeping the x-t graph.
- **The graph lines want a live graph from the model** (PH-1, PH-6; plan.md). The fixes above draw the chords and the
  shrinking Δt as sketches over a drawn figure, by hand coordinates. The manch's x-t graph from keph102_2_2 should draw
  them from the model itself.
- **film_check's E2 rule** ("steps are 3 to 5 short states") flags S6 and S7. Their two steps are a cut to a next view
  (the man on flat ground, a closer look at P), not a change of shape. The rule should allow two states when the
  second is another view of the same subject.
- **film_check was not run in this session.** Every Bash command was refused ("don't ask" mode), so film_check could
  not run. I checked the form by reading `studio_film.problems` and `dream_problems` and kept to their rules:
  - at most 3 pins (now none on the graph);
  - sketch ids, kinds, styles and points inside 0..100;
  - every unsketch names a sketch drawn earlier in its shot;
  - moves with 2-6 points, ms 800-8000, count 1, a spoken `to` and a spoken label;
  - zoom between 1.0 and its maximum.
