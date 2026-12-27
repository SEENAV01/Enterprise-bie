# h2-2d · review of the karo build (step 3)

I looked at the frames of all 34 lines (`frames/`), watch.json, build-report.json and form-report.json. This build is
the first of this heading whose graph is drawn by BIE's cards (karo, `naap.graph` and its things), not the painted
figure.

## What works now (keep)

- The science on the graph is right, and it now moves by real numbers:
  - x = 0.08 t³ is drawn by code.
  - P (4 s, 5.12 m) and P₁, P₂, Q₁, Q₂ sit on the curve.
  - The chord's slope reads 3.92 → 3.86 → 3.845 → 3.8402 → 3.84 m/s as Δt goes 2 → 1 → 0.5 → 0.1 → 0.001 s.
  - The chord slides down onto the tangent (it never turns about P).
  - The Δt bar really shrinks.
  - Lines 28 and 29 really zoom to 3.8–4.2 s and 3.96–4.04 s, where the curve lies on the tangent.
- Line 9: the dot on the t axis carries the curve's own point with it (P is tied to it by `jod`), so "har t ke upar
  ek hi point" is seen. Line 10 stops it at 4 s and names it P.
- No faces, no bubbles, no cut parts except the car; nothing leaves the frame except line 33 (below).

## Causes behind several lines

1. **Words written by code in a world of cards fell onto the axis numbers.** `vastu.free_place` (likho) chose a spot
   below the graph on lines 14, 16, 20, 25, 31, 32 and 33; watch.json shows them under "covering" ("3.5", "4.5").
   - The curve's bounding box covers the whole graph, so every spot inside it counts as covered, and the least-covered
     spot was the strip of tick numbers.
   - Line 20's two words got the same point (50, 65.4) and lay on each other.
   - Fix: each of these words is placed by hand in an empty part of the graph (upper left x 20–50, y 15–45; lower
     right x 66–86, y 50–58), never on the numbers.
2. **The tangent's own slope text sits inside the slope triangle** (lines 16, 25, 31): "slope = 3.84 m/s" crossed the
   tikona's Δx leg. Fix: the tangent's `ank` stays 0 while the tikona shows Δx/Δt. The number is written once, in the
   line's words ("v (4 s) = slope = 3.84 m/s"). The tangent shows its slope only on line 30, beside the grey chord's
   3.92, where the comparison is the point.
3. **The graph card leaves out the y-axis number equal to x_se** (`naap.graph`: a y label is drawn only when
   `v != x_se`). With t from 2 s, the "2" of "har 2 m par ek nishaan" was missing on every graph line. Fix in this film:
   x_se 1.9999 (the axis starts 0.0001 s earlier, which cannot be seen, and its first label still reads "2"). The card
   should be fixed in BIE (below).
4. **The Δt bar's number touched the axis numbers when the bar is short** (`chhota`: the number goes 0.7 higher).
   Fix: the bar sits 1 unit lower (dy 26). It is still above the subtitle band (bar 76.7–80.3 %).

## Line by line

| Line | What was wrong | Change |
|---|---|---|
| 1 | — | — |
| 2 | The y axis has no "2" | x_se 1.9999 (cause 3) |
| 3 | — | — |
| 4 | Nothing moved (film_check): the dots already stood at the arrowheads; "x badhta" sat in the far corner | The x dot drops to 0 and climbs to 20 on "upar". The t dot goes back to 2 and runs to 6 on "daayein", its number counting up. "x badhta" is beside the top of the axis. |
| 5 | — (the curve draws itself) | — |
| 6 | The car stood still (form-report: kriya aana-jaana, nothing moves). A long arrow from the car across the graph to the steep part said nothing without words. | The car drives up its road (act `go` to y 22; `fill_from` [0, −22] patches the road from clean asphalt above, as job ph19d learned). The long arrow is removed. "gaadi tez → curve kada" is written above the steep part, by its ring. The arrow up the road stays. |
| 7–8 | Manch (BIE's own): the wrong idea is not acted | Not mine to change; still on the manch's need list |
| 9 | The moving dot's number shows 4 decimals while it moves ("2.5407") | Left: it is the card's live value and settles on 6 |
| 10–13 | — | — |
| 14 | "T₁" under the 3.5 tick and "T₂" just above the 4.5 tick, far from the tangent's ends | T₁ is written beside the ring at the lower-left end (47, 59.5) and T₂ above the ring at the upper-right end (54, 36.5) |
| 15 | TANGENT stood over the tick numbers at the bottom | TANGENT goes to the empty upper left (36, 20) |
| 16 | "v (4 s) = tangent ka slope" lay on the tick numbers; the tangent's slope text crossed the triangle | The words are in the upper left, with the number: "v (4 s) = tangent ka slope = 3.84 m/s". The tangent's own text stays off; the triangle shows Δx = 3.84 m over Δt = 1 s. |
| 17 | The triangle slid from the tangent to P₁P₂ while visible and showed wrong-looking numbers ("Δt = 1.67 s, Δx = 6.52 m") | The triangle fades on "Abhi", moves while hidden (on "dekha", 0.4 s), and comes back on "slope" with Δt = 2 s, Δx = 7.84 m |
| 18–19 | — (Δt shrinks live; Q₁Q₂ takes P₁P₂'s place, P₁P₂ stays as a grey shadow with 3.92) | — |
| 20 | "average (3.5–4.5 s)" and "thodi kam jhuki" had the same point and lay on the tick numbers | "average (3.5–4.5 s)" goes under the gold 3.86 (72, 55); "thodi kam jhuki" goes above the two chords' left part (36, 42) |
| 21 | The two "click" words were under the subtitle (y 84) | They sit at the two ends of the Δt bar (40 and 60, y 78.5) |
| 22–23 | The "Δt = 0.1 / 0.001 s" number touched "4.5" | Bar 1 unit lower (cause 4) |
| 24 | "Δt → 0" under the subtitle | Above the bar's stub (50, 73.5) |
| 25 | "v (4 s) = slope" on the tick numbers; the slope text crossed the triangle | "v (4 s) = slope = 3.84 m/s" in the upper left; tangent text off |
| 26 | Nothing showed "zameen seedhi lagti" (karo has no word for a picture's next state) | A straight gold line at the man's feet, touching the globe only there, on "seedhi". It is the same picture as the tangent: flat ground = the tangent of the round Earth. |
| 27 | "bahut chhota hissa" was written in the middle of the globe, far from the small part; the camera lean was refused (the frame keeps the globe whole) | A ring on the patch under his feet, and "bahut chhota hissa" in the black space beside him (68, 19). Zoom 1.0, as it really played. |
| 28–29 | — (the zoom works; the curve lies on the tangent) | — |
| 30 | — | The tangent's slope 3.84 shows here, beside the grey chord's 3.92 |
| 31 | "average (3–5 s)" on the tick numbers, over the triangle's "Δt = 2 s" | Under the grey chord's 3.92, at the right (76, 56); tangent text off again |
| 32 | "dikhana mushkil" on the tick numbers | Upper left (36, 28) |
| 33 | The camera lean (1.4 at P) cut off the top of the graph ("20", "x (m)" outside) | Zoom 1.0; "farq nahi" above P at the left (36, 36) |
| 34 | Nothing moved (film_check); "v = ?" stood under the card; the straight arrow cut across the grass | A gold dot "limit" travels from the card up to the fork and down the table path (6 points, 3.5 s). The arrow is removed; "v = ?" is centred on the card; the ring and "numbers wala raasta" stay on the table. |

## film_check after the fixes

`problems`, `dream_problems`, `lines`, `showing`, `faults` and `science` are all empty. Two `pictures` notes remain:
"states S6/S7: one picture for each of its 0 visual.steps".
- The state pictures `zameen` and `graph-paas` were drawn for the painted figure.
- S7 is now drawn by cards, which zoom by their own numbers, so `graph-paas` is not needed.
- S6 shows the flat ground with a line on the globe instead of `zameen`, because two steps would break E2 ("3 to 5
  states"). E2 should allow two states when the second is another view of the same subject (noted in the last
  review too).

## Needs for BIE (not fixable in the form)

- `naap.graph`: draw a y label unless it stands at the axes' crossing (compare y with y_se and x with x_se, not y with
  x_se).
- `chhaya_film.by_karo` likho in a world of cards: never choose a spot on a scale's numbers. The curve's bounding box
  should not count as covering, and a word must not take the same spot as an earlier word on the line (line 20).
- karo: a word for a picture's next state (`agli haalat`, line 26's `zameen`), and `chale` for a vehicle on an upright
  road (ON_WHEELS keeps its y, so line 6 could not drive up its road in karo).
- karo: `teer` with `likho` is refused as two verbs, although the verb list offers it.
- A camera card (two clicks coming closer) for line 21; today the clicks are words at the Δt bar's ends.
