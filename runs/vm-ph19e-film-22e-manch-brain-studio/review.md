# h2-2e review (step 3): what the frames showed, and what I changed

I looked at frames of every line (780 frames, 6 min 30 s) as a learner would. Read this first: **the film's main
moment never happened. Table 2.1 stayed empty from line 4 to line 37.** No number reached a cell. A green bead moved
about over the empty grid (lines 14, 18), the column names came and went as floating tags, and the 0.001 row was
written in row 1, column 6. The question's `showing_moment` ("Complete Table 2.1 with stabilising ratio digits") was
not shown. No line had a science fault on screen: nothing was shown at all, so nothing was wrong.

The cause is BIE's code, not the chhaya. `chhaya_film` has no verb for "a number is worked out and written into a
cell". Its aana-jaana sends a bead along the road and writes nothing. The `sutra` shape (lines 1-3, 9, 10, 12-14)
produced no formula: line 1 split the words METRE and SECOND into "M ETRE" and "S ECOND". So I wrote film.json again
by hand, from the chhaya's dekhna for every line, using BIE's own sketch kinds (text, formula, line, arrow, ring, dot,
icon), moves and words. The pictures are unchanged.

## Line by line

| Line | Seen in the frames | Changed to |
|---|---|---|
| 1 | No formula. METRE and SECOND split into "M ETRE", "S ECOND". The labels "2"-"5" floated under the dots ("5" sat on the tangent). | The formula x = 0.08 t³ (MathJax) appears on "formula" and the curve sparkles. "x (m)" and "t (s)" name the axes. 2-6 sit under the t-axis ticks. The vertical axis gets no numbers: its drawn heights are not to scale. |
| 2 | Only a "cube" tag. | The formula t³ = t × t × t on "yaani", and "t ka cube" on "cube". |
| 3 | Nothing happened. | The formula t = 2 s: x = 0.08 × 2³ = 0.08 × 8 = 0.64 m. A ring on the 2 s point, labelled "(2 s, 0.64 m)". |
| 4 | NUMERICAL METHOD at the bottom right, by the subtitle. | Moved into the empty band above the table; it goes at line 5. |
| 5 | One ring and the label "Δt patti" (BIE's internal name). | "t = 4.0 s" over the middle tick, then five nested green bands centred on 4.0 s: 2.0, 1.0, 0.5, 0.1, 0.01 s, each labelled. |
| 6 | Labels at the strip ends. Kept the idea. | "t₁ = t − Δt/2" and "t₂ = t + Δt/2" over the 2.0 s band's ends, with rings. |
| 7 | One random cell lit. | The other bands go. Column numbers 1-7 come up over the seven columns on "column". |
| 8 | Tags floated over the header; "Δt (s)" as a big word bottom right. | "Δt (s)", "t₁ (s)" and "t₂ (s)" written into their header cells. The Δt column fills with 2.0, 1.0, 0.5, 0.1, 0.01 (chhaya dekhna). |
| 9 | Floating tags. | "x(t₁) (m)" and "x(t₂) (m)" in their headers, with the formulas x(t₁) = 0.08 t₁³ and x(t₂) = 0.08 t₂³ above. |
| 10 | Floating tags; "average velocity" over the mini graph. | "Δx (m)" and "Δx/Δt (m s⁻¹)" in their headers, Δx = x(t₂) − x(t₁) above, "average velocity" over column 7. |
| 11 | A big ring on the mini graph; "P₁ aur P₂" as one tag between two dots. | The 2.0 cell ringed; 3.0 and 5.0 into the t₁ and t₂ cells. The band's ends ringed. P₁ and P₂ each named at their own dot. |
| 12-14 | Empty table, a bead wandering. | Each working shown as a formula (0.08 × 27 = 2.16; 0.08 × 125 = 10.0; 10.0 − 2.16 = 7.84; 7.84/2.0 = 3.92). Each result flies as a labelled dot into its own row-1 cell, where its number stays. Chord P₁P₂ drawn on the mini graph on "3.92". |
| 15 | Nothing new. | Band 1.0 s, the 1.0 cell ringed, 3.5 and 4.5 in, Q₁ and Q₂ named at their dots. |
| 16 | Nothing in the table. | 3.43 and 7.29 in; the working; 3.86 flies through the Δx cell to the Δx/Δt cell (one road, as the chhaya wrote it). Chord Q₁Q₂ drawn. |
| 17 | Nothing. | Band 0.5 s, the 0.5 cell ringed. |
| 18 | Two green beads over row 2. | 3.75 and 4.25 in; 4.21875 and 6.14125 each fly from its t cell into its x cell in row 3 (the fix of step 1). |
| 19 | Nothing in the table. | 1.9225 into Δx; the working 1.9225/0.5 = 3.845; 3.845 into row 3's last cell; the 0.5 chord drawn. |
| 20 | "Δt patti" ring again. | Band 0.1 s, the 0.1 cell ringed, 3.95 and 4.05 in (chhaya dekhna). |
| 21 | Nothing in the table. | 4.93039, 5.31441, 0.38402 and 3.8402 into row 4, the last two flying cell to cell. P ringed ("chord P ke bahut paas"). |
| 22 | "Δt patti" ring. | A hairline 0.01 s band ringed; 3.995 and 4.005 in row 5. |
| 23 | Nothing. | 5.100824, 5.139224, 0.0384 and 3.8400 into row 5. A violet near-tangent drawn through P on the mini graph. |
| 24 | One random cell lit. | An arrow over the header from x(t₂) to Δx on "subtraction" and from Δx to Δx/Δt on "division"; a green arrow down the Δt column on "chhota". |
| 25 | Nothing: no Ruko sign, no clock. | A red ban icon on "ruko", a clock on "socho", and the empty next-row cell ringed with "?". |
| 26 | One dot at 3.92; no scale numbers, so the learner could not read the line. | The scale is labelled (3.80-3.95, Δt 0-2.0). The five last-column numbers are listed at the left; each flies as a labelled dot to its place on the line on its own word. A "?" sits by 3.84. |
| 27 | "0.001" written in row 1, column 6. | The whole table as it stands (a new shot starts clean). 0.001 in the strip under the Δt column; the empty Δx/Δt cell ringed with "?". |
| 28 | The gold "3.84" at the top of the line, far from 3.84. | A gold mark and "3.84" at the 3.84 tick on "84"; the ratio dot runs down and stops just above it (fix of step 1); ✓ and a chime on "sahi". |
| 29 | Dot near the top, no gap shown. | 3.84000002 joins the list and flies to just above the mark. The camera goes close (1.6×); the gap is ringed on "paas"; "phir bhi 3.84 nahi" in red on "nahi". |
| 30 | A full-height thin line across the screen; "limit" floating. | A dot comes down from the top and stays above 3.84, an arrow down from "upar", and "limit" by the mark. |
| 31 | One random cell lit, empty table. | The full table again; the 2.0 and 0.01 cells ringed; a green arrow down the Δt column on "ghatkar". |
| 32 | Two numbered rings "1" and "2" (nonsense). | A teal arrow down the Δx/Δt column, then a gold arrow to "3.84" beside it. |
| 33 | Tag "do click = t₁ aur t₂" on the car's wheel; "3 4 5" with no strip. | A time strip with ticks and "3 s", "4 s", "5 s". Two click dots close in from 3 s and 5 s towards 4 s; the camera flashes on "click". A counter steps 3.92 → 3.86 → 3.845 → 3.8402 → 3.8400. The analogy tag sits over the strip. |
| 34 | Tags "Ratio ka bindu" and "Δt patti" (internal names); LIMITING VALUE on top of the line. | The scale labels, the gold mark and "3.84". The ratio dot comes down to just above it. LIMITING VALUE shows, then flies to the mark on "ratio". The green Δt bar shrinks from 2.0 to 0.5 (on "jab") to almost 0 (on "zero"), with "Δt → 0". |
| 35 | A label tag only. | P ringed and named, the tangent traced in violet on "velocity", the formula v = dx/dt = 3.84 m s⁻¹ (t = 4.0 s) beside it, and a chime. |
| 36 | Empty table, "average" at the bottom right. | The full table; 3.8400 and its 0.01 ringed; "average" beside row 5. |
| 37 | Nothing. | 3.840002 in gold under the 3.8400 cell; an arrow up into the cell on "round"; it fades on "chhota". |
| 38 | Dial lit gold. Kept the idea. | A gold ring round the dial on "theek". |
| 39 | **The needle never moved:** the act was `spin`, which the player gives up on a part that is not round. | The act is `turn` by +20° (13.8 of 160 km/h on a 236° arc). The formula 3.84 m s⁻¹ × 3.6 ≈ 13.8 km/h, "≈ 13.8 km/h" in the dial, and a sparkle on the green signal on "chal". |
| 40 | The P dot moved; no table; "4" and "5" floating. | Axis labels as on line 1; P runs along the curve 4 → 5 → 4 → 3 → 2 s (fix of step 1); a small generic Δt / Δx/Δt table appears on "table". |

Shot S3 (lines 20-25) is joined into S2. It was the same picture, and as a new shot it would have cleared the numbers
already in the table. Shots S5, S7 and S11 come back to the table, so each writes the whole table again as it
starts.

## What I could not do or check

- **film_check was not run.** The session allows only `<job's python> tools/film_check.py *`. The step's text does not
  give the python path, and every other form was refused (python, python3, /usr/bin/python3). I checked the JSON
  only with pattern searches: no trailing commas, no missing commas, shots and sentences balanced. BIE's next build
  will check the rest.
- **Not checked in a build:**
  - whether MathJax draws every formula. `\begin{array}` on line 40 and `\dfrac` on lines 14, 16, 19 and 35 are the
    riskiest.
  - whether 8-digit numbers (5.100824, 5.139224) fit their 8.1 % cells at font 2.1: they may touch the cell lines.
  - whether the camera's own lean onto the moving dots (1.2×) keeps the table's numbers in view.
- The needle turns about the centre of its cut shape, not exactly its hub, so the hub may shift about 1 % as it
  turns. A part act that turns about a named pivot is a needs-list item for BIE.
- On line 33 the car stays still, and on lines 38-39 so does the road outside. BIE has no car or road sprite off the
  manch (needs list).
- The graph's drawn heights are not to scale (P at about 3.6 of the axis's 2 m steps against a true 5.12 m), so the
  x-axis is left without numbers.
