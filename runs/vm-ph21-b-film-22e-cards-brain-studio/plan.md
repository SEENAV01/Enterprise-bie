# h2-2e · Instantaneous velocity and speed (Table 2.1) · plan, step 1

## Science check

Every number of the 40 lines and of the chhaya was worked again from x = 0.08 t³. For an interval centred at t,
Δx/Δt = 0.08 (3t² + (Δt/2)²), so at t = 4 s it is 3.84 + 0.02 Δt²: 3.92, 3.86, 3.845, 3.8402, 3.840002 (shown as
3.8400), and 3.84000002 for 0.001 s. All are right, and every real Δt gives a value above 3.84 (lines 29-30). The
other numbers are right too: 0.64 m at 2 s; 3.84 × 3.6 = 13.824 ≈ 13.8 km/h; the tangent's slope at P is 3.84.

## Lines the chhaya gets wrong (fixes.json)

- **18:** `Gaadi` is listed among the things of the Table 2.1 world. That picture has no car, and needs.json asks for a
  car cut out of the table as a part that acts: this cannot be drawn as written. Its things become those of lines 12-13
  (Sutra, Table 2.1). Its roads also end in row 1's cells (`x(t₁) khaana`), while line 18 is row 3.
- **16, 19, 21, 23:** each road ends in `Δx khaana → Δx/Δt khaana`. These are the cells lines 12-14 fill in row 1, so
  the 3.86, 3.845, 3.8402 and 3.8400 would land on top of row 1's 7.84 and 3.92. Each road now ends in its own row's
  cells (`doosri / teesri / chauthi / aakhri row ka … khaana`).
- **28, 29, 30:** the ratio's dot ends on `3.84 ka nishaan`, so the screen shows an average exactly equal to 3.84.
  Line 29 says "phir bhi theek 3.84 nahi" and line 30 "har asli Δt par … thoda sa upar hi rehta hai". The dot now ends
  at `khaali jagah (aage)`, which sits just above the 3.84 mark (a thin gap, the next place a value would land, as
  for line 26). In line 28 the gold mark rises on its own tick, not on the khaali jagah.
- **33:** the first thing of the line with a place is the camera, so code would send the tripod itself along
  "3 s → 4 s" and draw its road. The camera stands still; what closes in on 4 s are its two clicks. The line's first
  thing becomes the number they make (`Average ka number`), and the camera stays in the list.
- **40:** the road "5 s → 2 s" is a straight line across the inside of the curve, but P is a point of x = 0.08 t³ and
  must slide along the curve. The road now goes through 4 s and 3 s (each short stretch stays on the curve).

## Ways and looks (from the skill)

- The three abstract worlds (Position-time graph, Table 2.1, Limit ki patti) are clean, flat textbook figures on matte
  off-white paper, seen straight on, with no text. BIE writes every number, name and formula. One look for all three:
  charcoal lines, a deep-blue curve, a black P, amber P₁ P₂ Q₁ Q₂, a violet tangent, green Δt bands and a gold limit
  mark.
- Graph: the t axis runs from 0 (no broken axis), P sits at 4 s, and the tangent is drawn (line 35 lights it). The
  upper left is left empty for the formula (lines 1-3) and the small table (line 40).
- Table 2.1: an empty grid of 7 columns × (header + 5 rows), a plain strip under it for the 0.001 row (lines 25, 27),
  a band above it for the working, the time strip on top centred on 4.0 s (lines 5, 6, 22), and a small zoomed graph
  with P₁ Q₁ P Q₂ P₂ (no chords: BIE draws each row's chord). There is room at the lower right for the limit arrow
  (line 32) and the Ruko sign (line 25).
- Limit ki patti is drawn **upright**: the ratio's number line runs up the picture (3.80 at the bottom, 3.95 at the
  top), so "upar" in lines 26-30 is really up. The dot comes down from 3.92 and never goes below 3.84. Beside it is the
  Δt scale with its 0 at the bottom, so the Δt band shrinks down to 0 as the dot comes down to 3.84 (line 34).
- Camera wali sadak and Gaadi ka dashboard are real photographs (an everyday example). On the road, the camera stands
  on the far verge, so nothing stands in front of the car or the road. On the dashboard there is one big round
  speedometer, face-on, with its needle at 0 and no steering wheel in front of it; the signal's green lamp is lit.

## For step 2 (maps)

- Table 2.1: put the fixed rows' cells at their own rows. In the redrawn table (y 32-70 %) the row centres are at
  y 42.4 / 48.6 / 54.9 / 61.0 / 67.1, the 0.001 strip at 73.5, and the column centres at x 12.2 / 20.5 / 28.7 /
  36.8 / 44.9 / 53.0 / 61.2. Map `doosri row ka Δx khaana`, `doosri row ka Δx/Δt khaana`, `teesri row ka x(t₁) khaana`,
  `teesri row ka x(t₂) khaana`, `teesri row ka Δx khaana`, `teesri row ka Δx/Δt khaana`, `chauthi row ka Δx khaana`,
  `chauthi row ka Δx/Δt khaana`, `aakhri row ka Δx khaana` and `aakhri row ka Δx/Δt khaana`. Plain `x(t₁) khaana` …
  `Δx/Δt khaana` stay on row 1. Leave out `Gaadi`.
- Do not cut `Chord` or `Sutra` as parts. There is no chord and no formula in any picture, and a cut chord on these
  aana-jaana lines would be sent flying into a cell.
- Graph: map `2 s`, `3 s`, `4 s` and `5 s` on the curve (the points at those times), not on the axis.
- Limit ki patti: put `khaali jagah (aage)` on the line about 2 % above the 3.84 tick, never below it. Put
  `upar ki taraf` at the top of the line.
- Dashboard: the part `Speedometer` is the red needle alone, turning about the dial's centre; `Traffic signal` is its
  green lamp. The flow is the road's lane marks going back.

## Step 2 (maps), what was found and what to check in the review

- **Lines 26, 28, 29 fixed again (fixes.json):** in a world with names that begin with a number ("3.92",
  "3.84 ka nishaan", "84"), `chhaya_film.scale_at` treats the picture as a scale. A road beginning "3.92 →" is then
  read by `needles()` as a needle's reading, and since its end is not a number, nothing travels it. The roads now
  start at `Ratio ka bindu`, which is mapped at 3.92. Line 30 already started at `upar ki taraf`.
- **Table redrawn (redraw.json):** the first table ran down to y 83 %, so there was no room above the subtitle for
  the 0.001 row (lines 25, 27), and it stood 6 % from the left edge (the room check: no closer camera on 26 lines of
  numbers). It was asked again higher and smaller. The redraw stands from y 32 % to y 70 % with plain paper under it,
  and the 0.001 row's place (73.5 %) is above the subtitle; it was mapped again. The room check still names its left
  (the table at 8.0 %) and its right (the small graph's axis at 95 %), but by less than one percent.
- **Graph:** the drawn curve keeps its shape, but its heights are not to scale (P stands at about 3.6 of the
  axis's 2 m steps where 5.12 m is true). It carries no numbers, so nothing false is shown. Codex added dots at about
  2, 3 and 5 s; they are mapped as `2 s`, `3 s` and `5 s`. Because these names begin with numbers, `scale_numbers`
  will write "2"-"5" 9.5 % under each point on the first line of S1, S10 and S13. The "4" and the "5" would float
  inside the graph: check them in the review and take out `ank4`/`ank5` (or all four) if they read as wrong labels.
  The room check names the graph (axis at 7 %, arrow at 96 %), so its lines get the light, not a closer look; that
  is enough for lines 1-3, 35 and 40.
- **Dashboard, line 39 (review):** kriya ghoomna gives the needle the act `spin` (`part_act`), which turns a part
  without end. The needle must turn once, from 0 to 13.8 km/h. The dial's arc is about 236° for 0-160, so that is
  about +20° clockwise about the hub (x 49.9, y 69.8; the part's box is centred on it). In the review, change the act
  to `turn` with `turns` 20, or to a `swing` about the hub if `turn` pivots on the needle's own middle.
- **Flows not mapped:** the road's car ("laal gaadi … chalti rahe") and the dashboard's road ("raasta peeche
  bhaagta") have no sprite in BIE (`studio_film.SPRITES`: pollen, cell, dot, drop, molecule, light, spark, water). A
  dot stream would not read as a car or a road, so both pictures stay still behind their lines. That is a needs-list
  item: a car or road mover off the manch.
- No grids, so `flips.json` is empty.
