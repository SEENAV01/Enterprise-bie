# h2-2e review (step 3, the cards run): what the frames showed, and what I changed

I read frames of all 40 lines (780 frames, 6 min 30 s) as a learner would. This film is made of BIE's cards: the graph,
Table 2.1, the limit line and the two live meters are drawn by code from karo.json (karo-report: 0 problems). Compared
with the first run, the film's main moment now happens: **Table 2.1 fills cell by cell on its words**. Every number in
it is the book's, and code checked each filled row against x = 0.08 t³. The chord on the small graph closes in on P
row by row, and the Δt bar shrinks with it, because both are tied to the same gap.

**Science:** right on every line. Points on the curve: (2 s, 0.64 m), P (4 s, 5.12 m), P₁ (3, 2.16), P₂ (5, 10.0),
Q₁ (3.5, 3.43), Q₂ (4.5, 7.29). The ratio dot follows 3.84 + 0.02 Δt² and stays above 3.84 for every Δt. The tangent's
slope is 3.84 m/s at 4 s, 1.5 m/s at 2.5 s and 6 m/s at 5 s. 3.84 m/s × 3.6 ≈ 13.8 km/h.

**Not in this film:** no faces or flip-books (no melting possible), no cut part moving (the dashboard's painted needle
is hidden under the meter card, so no copy stays behind), and no bubbles.

The faults were layout and timing, and I fixed them in film.json. One cause was mine: my **arrows from the working
board to the cells** (lines 3, 12–14, 16, 18, 19, 21, 23, 32, 37). The board is at the top right and the cells are at
the left, so every arrow crossed the small graph's numbers, other cells and the board's own text (watch.json:
"crossed" on 11 lines). The lit cell (the talika's roshan) already shows where each number lands, so I removed all of
them.

## Line by line

| Line | Seen in the frames | Changed |
|---|---|---|
| 1 | Curve draws itself on "position"; board x = 0.08 t³, with units; ring at the curve's end. | – |
| 2 | Board t³ = t × t × t, "t ka cube"; ring. | – |
| 3 | The (2 s, 0.64 m) dot came only in the line's last second (on "64"); the arrow ran through its own label. | Dot on "par" (as "t = 2 s par" is said); arrow removed. |
| 4 | NUMERICAL METHOD on its word; the empty table appears on "numbers". | – |
| 5 | The voice reads 2.0, 1.0, 0.5, 0.1, 0.01 s over about 8 s; the bar was at 0.01 s in under 3 s and then stood still. | The gap change runs 8 s (ms 8000) from "interval", so the bar passes each value as it is said. |
| 6 | t₁ = t − Δt/2 and t₂ = t + Δt/2 at the bar's two ends, each ringed on its word. | – |
| 7 | A ring stood on an empty cell in the middle of the table (no meaning). | Ring removed; the column light gliding 1 → 7 is the line's showing. |
| 8–10 | Head names come in on their words, the Δt column fills, the lit column follows; board shows the formulas. | – |
| 11 | Row 1 gets 2.0, 3.0, 5.0; P₁ and P₂ appear on the curve. | – |
| 12–14 | Each value lands in its cell as it is said, the board shows the working, and the chord P₁P₂ comes on "3.92". The arrows crossed the board text, the header and the time strip. | Arrows removed (12, 13, 14). |
| 15–16 | Row 2 and Q₁Q₂; the chord turns with them. Arrow crossed the graph's "20" and the board. | Arrow removed (16). |
| 17–19 | Row 3, with no point names (they would sit on P). Arrows crossed "7.84", the header and "20". | Arrows removed (18, 19). |
| 20–23 | Rows 4 and 5; the bar is a sliver at 0.01 s; the chord nearly touches the curve at P. Arrows crossed "15", "x (m)", 3.8402. | Arrows removed (21, 23). |
| 24 | Columns 6 and 7 light on "subtraction" and "division". But the row light ran up through rows 5 → 1 on the way to "none". | Row light set to 7 (off the table's end), so it steps off once instead of sweeping up the table. |
| 25 | RUKO box and stopwatch; the empty 0.001 cell lit. The small line "pehle khud socho" ran over the box's edges. | RUKO box 16 → 19 wide, in every shot of the table. |
| 26 | The dot comes down as the bar shrinks, tied to it. But its live number read "3.84" at the end, which gives away line 28's answer and goes against lines 29–30; at the switch to "3.8400" the two labels stood on each other (watch: covering). The 2 s bar hid the "Δt (s)" name. | The dot's label is each row's own value as a word (3.92, 3.86, 3.845, 3.8402, 3.8400), one on each spoken number. The Δt line runs to 2.2 s (in all three limit shots), so a 2 s bar ends before its name. |
| 27 | BIE's question card at the top covered the bar's "Δt = 0.01 s" (watch: covering). | The time strip and bar hide on "Aur" for this question line; they come back with shot S7. |
| 28 | Gold 3.84 mark rises, ring; the ✓ was drawn on the dot's "3.8400". | ✓ moved to the right of the mark (55, 30). |
| 29 | Zoom to 3.835–3.85; the dot reads 3.84000002, row 6 fills. "≠ 3.84" rendered as a broken "=/3.84", far from the dot. | Text is now "theek 3.84 nahi" (the line's own words), beside the dot's number. |
| 30 | The dot sweeps up to 3.92 as Δt grows: above 3.84 for every Δt; "limit" on the mark. | – (the bar fix of line 26 applies) |
| 31 | Row 6 shows 3.84000002; the Δt column lights from 2.0 down to 0.01 while the bar and chord shrink again. | – |
| 32 | The last column lights down to 3.8400; board "Δx/Δt → 3.84 m/s". Arrow crossed column 7's numbers and the graph. | Arrow removed. |
| 33 | The clicks close in on 4 s; the live fraction goes 7.84/2 = 3.92 → 0.0384/0.01 = 3.84 (it is right at every frame). The gold answer was low contrast on the sky (watch: 4.23); "t (s)" sat on the 5 s click. | Answer white. Time line runs 2.5–5.5 s (48 wide), so its name is clear of the click. |
| 34 | LIMITING VALUE; the dot comes down to the mark as the bar shrinks to 0.001 s. Two rings overlapped on the mark. | The dot's ring removed; the mark's ring on "limiting" stays. |
| 35 | The shot opened with line 3's old working ("0.08 × 8 = 0.64 m") and the (2 s) dot fading; a ring covered P's name and the slope label. | The shot opens with the board and the 2 s dot hidden; the board appears with v = dx/dt = 3.84 m/s on "dx"; ring removed. |
| 36 | 3.8400 and the Δt bar ringed; board "3.8400 = ek average". | – |
| 37 | Board 3.840002 ≈ 3.8400, ring on the cell. Arrow crossed column 7 and the graph. | Arrow removed. |
| 38 | The meter card covers the painted dial (painted needle hidden); ring on "theek". | – |
| 39 | The needle turns 0 → 13.8 km/h on "13"; formula above. The signal's glow did not show (the lamp is already lit). | A gold ring on the green lamp on "chal". |
| 40 | P and its tangent glide along the curve with the live slope. But the line ended at 2.5 s, where "dhaal = 1.5 m/s" sat on the time axis. | Order 4 → 2.5 s (on "kisi") → 5 s (on "velocity"); it ends on "dhaal = 6 m/s", clear of everything. |

film_check: one finding, "S8: the aside maps the analogy in a pin". This is the chhaya's analogy shot with no analogy
pin, which the step says to leave. placed.json, flips.json and maps.json are unchanged: no picture point was wrong,
and there are no flip-books.

## Still weak (not fixable in the form)

- The table's head names are small (1.35 units, about 17 px at 1280 wide). They are limited by the seven columns at
  66 wide. Making them bigger needs either a narrower small graph or a talika property for head size.
- On the road (line 33) the car stands still, and on the dashboard (38–39) the road outside does not move. There is no
  car or road card.
- karo.json still holds the first form. These fixes are in film.json only.
