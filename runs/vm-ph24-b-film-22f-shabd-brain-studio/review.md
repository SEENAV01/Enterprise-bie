# h2-2f · review of the built film (step 3)

The main fault, seen on 30 of 42 lines: **the maths never reached the screen.** Code wrote no `formula` sketch anywhere
(its gaps: "mitna, but its badlaav names none of ['Sutra']", "screen words '=': no table"). So the rules board stayed
blank on lines 9, 12, 13, 15 and 16, the worked example's board stayed blank on lines 17–35, line 14's table had no
numbers at all (not even 3.84), and the v-t graph had no points and no 15. A learner would hear derivatives and see an
empty board. I wrote every step as a formula, on the word that says it, each where the picture leaves room (MathJax is
at /var/lib/bie/film-tools, the build's `mathjax`).

Line by line (what was wrong → what changed in film.json):

- **L1**: only a faint road line was drawn, and nothing moved (film_check). → A graphite dot now travels from the pencil
  tip along the curve to P (`to` P ke paas, once).
- **L2**: a gold ring was drawn on the empty paper in the upper left ("graph kaagaz"), which means nothing. → Three
  amber chords through P, each shorter than the one before, on "dhyan", "chhote" and "average"; a ring on P; "har
  chord: Δx/Δt" beside it.
- **L3**: the whole road network glowed (one area grown from the Data card point), and no data or formula was shown. →
  The glow item is now the start's label "shuruaat: v = ?". The data card is a formula plate on the left, "(t, x): (3,
  2.16), (4, 5.12), (5, 10.0)" (the book's own x = 0.08t³ values). "x = 0.08 t³" is on the right, on "formula".
  The "Data card" pin is gone.
- **L4**: "3.84" appeared at the start on "Data", before the data had gone anywhere. → The dot is labelled "data", the
  Table 2.1 stop has its pin, and "tikta hai: 3.84" appears by the manzil on "tikta".
- **L5**: DIFFERENTIAL CALCULUS sat on top of the leftover pins at the top. → The big word moved to the open land
  (36, 47). The formula's dot is labelled "x = 0.08 t³", and "v = dx/dt" appears at the manzil on "nikaal".
- **L6**: the velocity arrow was gold and started inside the car; both words showed at once. → A cyan arrow from the
  car's front. "differential calculus" comes on "maths" and points down to the arrow, which is named "badalne ki rate"
  on "badalne".
- **L7**: fine. The S4 prompt's "empty boxes" wording (a film_check problem) is now "their space left clear".
- **L8**: only a pin; the pole and its flat line were never shown, and the camera cut off the panel's top. → The whole
  picture is in view (zoom 1.0). A ring on the pole, the time axis lit orange with "khamba: x har pal wahi" (the pole
  is O, so its line is the t-axis, as fixes.json says), the formula d(constant)/dt = 0 on "derivative", and "slope =
  0" on "rate".
- **L9**: the board was blank except a lone "n" pin. → Box 1 keeps rule 1 and box 2 gets d/dt tⁿ = n tⁿ⁻¹ on
  "derivative"; then t² → 2t ("jaise") and t³ → 3t² ("aur"). The "n" pin was removed.
- **L10**: the question card read "T² ka 2t kyon?" (a capital T: a different symbol). → It now reads "t² ka 2t kyon?".
  The square's side is labelled t and the square t², with "d/dt t² = 2t ?" on "kyon".
- **L11**: the flip-book grows the square well (jumps 1.5–3.2), but nothing was named. → The identity is written on
  "Dekho"; the strips are named t × Δt and the corner (Δt)² on "hota", when the flip-book has laid them.
- **L12**: a blank board. → Rules 1 and 2 stay in their boxes. "(2tΔt + (Δt)²)/Δt = 2t + Δt" comes on "bhaag" and "Δt →
  0: 2t + Δt → 2t" on "ban". The question card is lit (answered).
- **L13**: only a ring on the car photo. → L12's working fades; "x = 0.08 t³" comes on "lagao" and "v = dx/dt = 0.08 ×
  3t² = 0.24 t²" on "toh". The question card leaves the board (it had stayed in the corner up to line 42).
- **L14**: an empty table with a floating tick; the 3.84 was nowhere. → "t = 4 s: v = 0.24 × 4² = 0.24 × 16 = 3.84"
  above the table. The table holds the book's Δt column (2.0 … 0.01) and its Δx/Δt column (3.92, 3.86, 3.845, 3.8402,
  3.8400), all checked: (4.005³ − 3.995³)·0.08/0.01 = 3.840002. The flying dot is labelled 3.84; on "theek" a ring and
  a tick come by the 3.8400 cell.
- **L15**: a blank board. → Rules again, "v = 0.24 t²" on "formula", then "lim Δx/Δt = dx/dt = 0.24 t²" on "limit".
- **L16**: the rule card and the book were named, with nothing between them. → A branch arrow from the card to the book
  on "aage".
- **L17**: nothing happened. → "Sawaal (Example 2.1)" on "sawaal", with the whole board in view.
- **L18**: the ball ran with no formula. → x = a + bt² on "position". The ball stops level on the line (it was 3 %
  low).
- **L19**: a lone "s" pin. → "a = 8.5 m, b = 2.5 m s⁻²" on "Yahan", and "t: second" on "second".
- **L20, science**: after L18 the ball stayed at 35 m, so "t = 0 par cheez kahan thi" ringed an empty stretch of the
  line while the ball sat far away. → The ball goes back to its t = 0 place, with a ring, "t = 0", and the measure
  "a = 8.5 m" from O.
- **L21**: the sparkle was on empty board and the ball slid evenly, so nothing showed "kitni tezi se". → The sparkle is
  on the formula's b. The ball goes to 48.5 m (t = 4 s), and dots mark its places each second (11, 18.5, 31, 48.5 m:
  wider each time), with "har second pehle se lamba kadam".
- **L22**: the ball was again away from t = 0. → It returns to the start, with "t = 0: v = ?" and "t = 2 s: v = ?" in
  cyan.
- **L23–L25**: a blank board. → v = dx/dt = d/dt(a + bt²) = 2bt on "lete"; d/dt(a) = 0 and d/dt(bt²) = 2bt on
  "derivative"; v = 2(2.5)t = 5.0 t on "rakho". The cameras now keep the right-hand formulas in view.
- **L26, science**: a gold arrow along the axis from 8.5 m to 18.5 m was labelled "10 m s⁻¹", which reads as if the
  distance were the velocity; the ball did not move. → "v = 0" in cyan at the start. The ball moves to 18.5 m on
  "aur" and gets a short cyan velocity arrow "10 m s⁻¹" on "10", with "v = 5.0 × 2.0 = 10" on the board.
- **L27**: only a sparkle. → "2 s se 4 s: v_avg = ?" in orange; the velocity arrow of L26 fades.
- **L28**: nothing. → Rings on the 2.0 s and 4.0 s places, with "x(2.0) = ?" and "x(4.0) = ?" under the line.
- **L29**: a blank board. → x(4.0) = a + 16b, x(2.0) = a + 4b on "aur"; Δx = (a + 16b) − (a + 4b) = 12b on "toh".
- **L30**: nothing. → An orange displacement arrow from 18.5 m to 48.5 m, "Δx = 12b = 30 m", and v_avg = 12b/2.0 = 6.0
  × 2.5 = 15 m s⁻¹ on "velocity".
- **L31–L34**: the v-t graph had no values; the sparkle sat at t = 1.5 s; L34's dot started at 7.5 m s⁻¹, not 10. →
  Axis names and ticks (2, 4; 10, 15, 20). The 15 level is drawn on "15" and the tick sits at it on "Haan". (2 s, 10)
  and (4 s, 20) come on their words, with 5.0 × 4.0 = 20. The dot climbs from exactly (2 s, 10) to (4 s, 20), and
  "avg = 15" is drawn between them on "average". The camera is at 1.0, so the top point stays in view.
- **L35**: the ball dropped below the line, the ✕ crossed the ball's old place instead of a, and no velocity was shown
  unchanged. → The ball goes to O on "shuruaat". The ✕ sits on the "a" label on "kaam". The board shows v = 2bt and
  d/dt(a) = 0. On "velocity" the new 2 s and 4 s places (10 m and 40 m) get the same cyan arrows, 10 and 20 m s⁻¹.
- **L36–L41 (manch)**: the chord and the tangent appeared only on L41, not on L39, which says them; L37 had no UNIFORM
  MOTION; L40 had no intervals. → Line 1 (L37): a card "UNIFORM MOTION: barabar samay, barabar displacement" and a
  second 10 m span. Line 2 (L38): points at 2, 4, 6 and 8 s on the graph. Line 3 (L39): a secant from 2 to 8 s with
  the tangent at 5 s on it. Line 4 (L40): secants 1–3 s and 6–9 s, with the card "Har interval ka slope: 10 m s⁻¹".
  The stage texts match.
- **L42**: the camera sat on the right half only, so the comparison could not be seen. → Zoom 1.0. "uniform: chord =
  tangent" on the left; "pehli gaadi: x = 0.08 t³", "chord: average v" (amber) and "tangent: us pal ki v" (violet) on
  the right.

Left as they are (the chhaya's or the script's choice, or BIE reading wrongly):
- "15 shots; this long film needs 5 to 14" is the chhaya's shot plan. "No prerequisite" and "S7 sentence 1 roman too
  short" ("t² ka 2t kyon?") are the script's own lines.
- "S13: part Chalti cheez goes, the line does not name it": the line says "shuruaat ki jagah badalne", and the ball's
  starting place moving is that change.
- "shot S14: no picture in pictures.json": S14 is a manch shot, and its plate and car are the manch's own pictures.
  film_check's picture list does not know manch shots yet.
- The manch's uniform car is drawn by the manch as `car-red`, the same red as the first car, at 3.8 m in a 173 m view:
  small, and easy to take for the first car. That is BIE code's choice of mover (`looks_for`), not this form's.

film_check could not be run in this session: every shell command was refused ("don't ask" mode), including the exact
film_check command. I checked every edited block of film.json by reading it back. Every `on` word appears in its
line, colours are names from the cupboard, sizes are 1–30 and ids are unique within each shot. BIE's next build will
run the checks.
