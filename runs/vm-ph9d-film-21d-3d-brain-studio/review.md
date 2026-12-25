# h2-1d · review of the built film (frames of every line, watch.json, build-report.json)

Build: 6 of 6 parts cut, no missing picture, no frame pair cut, no face (no grids). Watcher: 18 findings (words
crossed by strokes, the formula under the question card, "Platform" low, line 22 still for 5 s). Science on screen
checked: 80 − 100 = −20, −80 − 100 = −180, 100 + 10 = 110; arrow lengths 100 : 80 and 20 : 180 in proportion;
directions (+ = our train's way, right) agree in the rail world and on the number line; the touch's force arrows point
away from the contact on each car. No copy left behind a moving part (yellow train, ball, grey car).

## Causes (seen on many lines)

- **BIE fault, not in the form: "Asli mein: 100 km per ghanta".** The real-time corner mark (N8, `studio_film.TIME_SAID`)
  reads a speed ("100 km per ghanta") as a time span and puts "Asli mein: …" on lines 2, 8, 9, 13, 14, 20, 21; on 8, 9,
  13 and 21 it covers the formula's right end. A form cannot switch it off (an empty `real_time` falls back to the
  regex). Fix in BIE: no time mark when the span is a rate ("per ghanta", "km/h", "har ghante"). Here I moved the formulas
  clear of the top-right corner.
- **Mover labels sit at the middle of a long train**, so two trains running side by side put their labels on top of
  each other (lines 1, 2) and a label is often off screen. Labels kept for one train per line; the speeds moved into the
  green legend (dot of the train's colour + arrow + name and speed).
- **Words at y 81 on the left go under the place chip** ("Patri ki number line", x 1-23, y 80-87) and strokes at y 78
  cross words at y 81: axis moved to y 77, left-side words lifted above it.
- **A window close to a train shows the engine as a blank wall**: the window line must look at coaches (windows sliding).

## Line by line

1. Labels "Aapki train" / "Doosri train" overlap. → only "Aapki train" (the line's word), the yellow train unlabelled.
2. Train labels on top of each other; the "80" arrow comes late (on its word, fine). "Asli mein" mark (BIE). → no
   labels on the trains; legend texts now "Aapki train: 100 km/h", "Doosri train: 80 km/h".
3. Works (the red train's tail passes, the yellow behind it streams by), but a near tree trunk and crown fill the
   left 9 %. → fov 52 → 40 and the camera looks a little down (the trunk leaves the frame; the trains are bigger).
4. The window shows the yellow engine as a flat wall, then empty fields; the "peeche" arrow comes after the train has
   gone. → story time 32 → 23.4: yellow coaches slide slowly back through the window while the sleepers below rush
   by (the contrast the line is about); the arrow on "peeche" now lands on the sliding coaches.
5. Steps and measures right at the end of the line; measure texts crossed by their own strokes. → texts moved above
   each measure (y 22), strokes at y 27.
6. "+ = apni train ki disha" under the place chip and crossed by the axis. → moved to the axis's right end, above it.
7. Formula and vectors fine; vector rows a little close to the second formula. → formula 1 at y 6, rows at y 23/28.
8. Second formula overlaps the first and "aapki velocity"; "−20" crossed by the axis. → formula 2 at y 15, axis y 77.
9. "peeche ki taraf" ran into the legend text; "−" at the left end hidden by the chip. → legend moved (6), "−" at y 73.
10. Our train only a sliver at the left edge. → camera looks 20 m nearer our engine.
11. The formula "v = ?" and the clock sat under the question card. → both at y 20, below the card.
12. Fine.
13. The vectors at the top ran through the part's name "ulti disha wali train"; "−180" hidden by the chip. → vectors
    moved below the tracks (y 67, 71.5), "−180" above the axis.
14. From 36° up the yellow train hides behind ours (only its roof strip). → camera higher (about 60°), fov 34.
15. Works: engine, coaches and gone in 4.4 s, motion lines on "sarr".
16-17. Work: only the yellow train in the window, thought cloud, the growing measure.
18. "Platform" near the subtitle band. → pin at y 72, outline bottom at y 86.
19. The "Kisaan" pin's ring sat in the sky beside him. → pin on his turban.
20. Works: the ball rolls forward, its 10 km/h arrow.
21. "train 100" was moved by the player next to the boy; the 10 arrow (3 %) read as a tick; the formula under the
    "Asli mein" mark. → names written on the arrows themselves, arrows 40 % and 4 % long, formula in the wheat field.
22. Still for 5 s (all drawings were on words late in the line). → the green arrows on "velocity", the text on
    "batati".
23-25. Work: the grey car comes alongside and touches, equal arrows; mass and the arrow shrinking fast; force arrows
    and "Chapter 4: Force".

placed.json and flips.json unchanged (the cuts were clean; no story frames).
