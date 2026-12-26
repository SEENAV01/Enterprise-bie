# h2-1f · review of the built film (step 3)

I looked at the frames of all 42 lines (the whole of every line, twice a second where something moves) and read
watch.json, form-report.json and the build report. I fixed film.json and placed.json. flips.json and maps.json are
unchanged: the Earth frames turn the right way, and no point in the map was wrong.

**film_check did not run.** The session refused the command twice (`python tools/film_check.py --film … --question …
--pictures …`, and the same with `-B` and full paths). The form below was checked by reading the JSON only. BIE's
next build is the first check of these edits.

## Causes found across many lines (not one line at a time)

1. **The board collected words that are not open questions.** "sawaal kya hai?", "kab", "kahan", "kyon", "kyon?" and
   "velocity badli kyon?" stood in a corner box from line 12 to the end of the film. They covered card C and the force
   arrow (lines 26-30, 37) and the Sun's side (line 36). Cause: code sends every quoted word that holds a question word
   (kab/kahan/kyon/kya) to the board. Fix: removed all four board adds; each word is now drawn at its own place, on its
   own line.
2. **The "aage ka naksha" arrows were drawn on lines that are not pointers forward** (lines 12, 14, 16, 22). This came
   from the same quoted question words: stray gold arrows from the top-left corner, and "kab"/"kahan" landed on the
   *velocity* signboard. All removed and redrawn on their real things.
3. **A road's thing was picked by the order of cheezein, not by what the line moves.** Line 22 pushed the *Position*
   dabba (with the Velocity dabba) into the circle. Line 25 put the *Position* dabba in the corner, which is a teaching
   fault: position is the heart of kinematics. Line 36 pushed the *Sun* along with the Earth, which left a second Sun
   behind. Cause: `journey` takes `parts[0]` and pushes it with `parts[1]`. My raasta fix of line 25 ("Force ka teer →
   kona") also took the force arrow out of `parts`, because it became a stop of an abstract scale. Fixed by hand: the
   Acceleration dabba goes into the ring, the Force ka teer goes to the corner, and the Earth goes alone.
4. **Pins and rings on empty space.** "lagbhag 74 hazaar guna" (top-left), "KINEMA = chaal" (empty wall, its area grown
   over the whole wall), "lagbhag 30 km har second" (empty space), and a ring on the empty "Chapter ke nishaan" spot. The
   map points I gave those labels were empty spaces, so BIE drew a pointer ring at nothing. Fix: big words, cards,
   or text next to the arrow they belong to.
5. **A part spun where nothing turns.** The Taraaju spun on line 12, and the small Earth spun in the picture's plane on
   line 11, as if it were a wheel. Fix: the Taraaju glows; the Earth does not spin.

## Line by line

- **1** Only "Ghoomne ka teer" was named. Added "size" (the ball) and "doori" (the tape) on their words. The yellow
  turning sign is now cut and spins on "ghoomne" (film_check had asked for a turn). Camera kept at 1.0.
- **2** Added a ring and a tick on the stopwatch on "socho" (the chhaya's "chhoti ghadi"). The sign stops spinning.
- **3** Ring on the Earth on "bindu". Fine. The shrink to a point and back is not possible today (BIE has no part act
  that scales a part); this is a need.
- **4** The ring sat on India, not on the Earth. It now rings the whole Earth on "badi". Added the wrong idea "itni
  badi, bindu?" in the thought style. The camera now stays at 1.0, so the ring stays in view.
- **5** Only a double ring was shown, plus a "glass" sound on "12". Now there is a measure across the Earth with
  "diameter ≈ 12,700 km", and the whole yearly path is traced on "saal" with "ek saal ka raasta ≈ 94 crore km". "Asli
  mein: ek saal" stays: it is right, since a year is shown in seconds.
- **6** The ✓ sat beside the Sun, and the 74-hazaar label was a pin at empty space. Now: the big words "lagbhag 74 hazaar
  guna", a pink dot on the Earth on "bindu" (the Earth as a point on its long path) and a ✓ next to it. The traced path
  stays.
- **7-10** The Earth frames turn west to east with the light held still. India goes from day into night across lines
  9-10. Correct. Changed: the ring on India became a curved arrow across the face (the direction of the turn) on
  "rotate", again on "Rotation" (line 9), and "din" and "raat" are written on the two halves on line 10.
- **11** Messy: two labels stacked 4 % apart, rings on three spots, ✕ on the Earth, a ✓ near the Sun, and the Earth
  spinning like a wheel. Now: the path is traced, a pink dot sits on the Earth, "ek sawaal mein bindu ✓" is written at
  the top on "bindu", and "doosre mein nahi ✕" (red) sits by the Earth on "doosre". The spin is removed.
- **12** The Taraaju spun, and an arrow pointed at the ball. Now the Taraaju glows, the turning sign is lit, and
  "sawaal kya hai?" sits at the top. Board removed.
- **13** Fine.
- **14** "kab" and "kahan" sat inside the green signboard, and stray strokes crossed the board. Now the names column
  lights on "station", the time column on "baje", "kab" sits over the time column and "kahan" over the names column.
- **15** One arrow from the board to the Velocity dabba. Added a second arrow to the Acceleration dabba.
- **16** Arrows criss-crossed between the board and the signboards. Now: the magnifier searches the board, "kyon? —
  likha nahi" sits on the board, and "dheemi kyon?" sits over the train. Line 15's arrows fade.
- **17** The Brake pin pointed at a spring, and the signal was not named. The Brake pin is now on the brake block,
  "Signal" is named and ringed, and a red "?" appears on the engine, the brake and the signal, each on its own word.
- **18** A green ✓ hung in the sky, and the ✕ came on the first word. The whole board now lights on "bayaan", and the
  ✕ on the engine comes on "wajah".
- **19** KINEMATICS. Fine (still stretch noted).
- **20** "KINEMA = chaal" was a pin at the empty wall. It is now a card. "CINEMA" sits over the reel, which spins. Added
  an arrow along the film strip, "chalti tasveerein", on "chalti".
- **21** Nothing happened for 5.5 s. Now: the train is cut and goes right on its line. There is a ring on the station
  clock and "kab? kahan?" on "kab". A green arrow, "kitni tez, kis disha", comes on "tez", and a longer orange arrow,
  "velocity kitni jaldi badli", on "jaldi".
- **22** The camera dived into the blue and green blocks, and the wrong block moved. Now the orange Acceleration dabba
  goes in next to Position and Velocity on "acceleration". A hand-drawn ring, "kinematics", closes round all three on
  "kinematics", and "velocity badli kyon?" (red) stays outside, by the force arrow, on "bahar".
- **23-24** CAUSES OF MOTION and a sparkle. Fine. The engine's forward push and the brake's backward push are not
  drawn: code made no arrow (the gap was not reported).
- **25** The Position dabba went to the corner, which is wrong science. Now the magenta Force ka teer goes to the corner.
  The three motion boxes sit inside the "chaal ka bayaan" ring (the orange one goes back in at the line's start).
- **26** The Bindu runs along the track. A pink glow is left at its start (the halo was not cut with the ball). Minor.
- **27** A *white* dot flew from the top-right corner, through card A, down to card B. Now a pink dot moves on the plane
  and turns ("mud kar").
- **28** A ring sat on the empty top-right spot. It now rings card B's tab. The camera stays whole.
- **29** Only Chapter 2 had an arrow. Added Chapter 3 → Chapter 4. "Chapter 4: Laws of Motion" is written on card C, and
  the camera stays whole so both arrows are seen.
- **30** Card C lights as a whole, and the camera leans on it (the sawaal check had failed "Chapter 4 not lit").
- **31-34** The manch's own lines. Not changed.
- **35** Fine: the farmer outlined and still, "Khet" named.
- **36** The Sun moved and left a copy, the corner said "Asli mein: 30 km har second" (a speed is no time span), and the
  label pointed at empty space. Now the Earth alone goes along its path. A green arrow under the path reads "lagbhag 30
  km har second", and "kisaan bhi saath" sits where the Earth arrives. The corner mark is set to the true time of the
  arc shown: "lagbhag dedh mahine ka safar" (45° of the orbit ≈ 46 days).
- **37** One arrow ran from the track to the force arrow with "wajah nahi". Now the three conditions are written one by
  one on their words: "1 · seedhi line", "2 · ek bindu" (the dot ringed) and "3 · sirf bayaan", with ✕ and "wajah nahi"
  on the force arrow on "wajah".
- **38** Fine.
- **39** A vertical arrow went up from the field to the sky, with no meaning. Now: a measure along the track,
  "position ka badlav", on "position"; a ring and "samay" on the clock on "samay"; and a green "velocity" arrow over the
  train on "dono".
- **40** The speedometer lights. The needle does not turn: BIE turns a cut part about its own middle, not about a hub,
  and has no "turn to a reading and stop" act. This is a need.
- **41** Now "disha? ✕" appears on "nahi" and fades. A green arrow is joined on "jodo", and "speed + disha = velocity"
  comes on "velocity".
- **42** Only a "?" sat on the train. Now a long measure appears on "pal" and shrinks to a tiny one on "samay", "samay →
  0" sits by the clock, and "ek pal ki velocity = ?" stays open on "kaise".

## Still weak (needs for BIE)

- A part act that scales a part to a point and back (lines 3, 6, 11: the Earth as a point).
- A needle that turns about its hub to a reading and stops (line 40).
- The corner time mark reads "har second" as a time span (`studio_film.RATE` knows only per/prati).
- `journey` should move the thing the raasta starts at, not `parts[0]` pushed by `parts[1]`. It should also keep a
  road's own first stop as the mover when it is a cut part.
- A quoted word with a question word inside it (kab/kahan/kyon) is not a board question unless the line asks it.
