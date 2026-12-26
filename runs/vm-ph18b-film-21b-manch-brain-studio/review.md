# h2-1b · review of the built film (step 3)

I looked at frames of every line (2 a second where things move). Below is each fault, line by line, and what I
changed in film.json and placed.json (maps.json too where a point was wrong). film_check after the fixes: `problems`,
`dream_problems`, `faults` and `science` are all empty. Left: "shot S9/S11/S13: no picture in pictures.json". That is
film_check not knowing the manch (those shots draw the manch's own plate and trains), so it is not a fault of the form.

## S1 / S3 · Earth paas se (lines 1, 3–6)

- **L1**: the big word "Earth" sat under the top (82, 72), so it read as if the top were the Earth. There were also two
  pins. → The word now sits on the Earth (37, 70). The Earth pin is gone, and the Train pin on India leaves after the
  line ("passing"). Before, it came back on lines 4–6, was pushed off the spinning Earth and floated in empty space.
- **L3**: the axis line was never drawn. "Axis ki line" was a pin at y 3 with a ring on nothing, and the poles had no
  names. → A chalk line now runs from above the North Pole to the South Pole through the centre (on "North"), with
  "North Pole" and "South Pole" pins (passing). The line stays on lines 4–6, still while the Earth turns about it.
- **L4**: the old pins ("Earth", "Train") were pushed off the spinning Earth and floated (fixed by L1 and L3 above).
- **L5**: only the Earth spun, and ROTATION sat under the top, half seen. The line names the top, not the Earth. → The
  top is now a cut part in S3 (visual parts and placed.json) and spins on L5; the Earth keeps spinning from L4, so both
  turn on their own axes. ROTATION sits between them (64, 22).
- **L6**: the "Earth rotates · 24 ghante" pin was pushed off the Earth onto the top. → It is now a text beside the
  Earth (72, 74) on "rotates".

## S2 · Lattu (line 2)

- The top spun well (the stripes turn), but **the line itself was never drawn**: "beech se khadi line" was only a pin
  on the stem. → A chalk line now runs through the top from above the stem to the tip (on "seedhi"). AXIS sits beside
  the line (46, 17) and no longer covers the mapping pin. This line is marked `part: prerequisite`: what the learner
  must know first. film_check had asked for one.

## S4 · Saur mandal (lines 7–14)

- **L7 (science, the main fault)**: the Earth never went round the Sun. Its act was a "try" toward its own place, so it
  only twitched. → It now goes round the orbit anticlockwise as seen from above, on its true path, which keeps it clear
  of the Sun. On L7 it goes right → top → left (3 go acts; BIE allows 3 a line). On L8 it goes on to the bottom, while
  REVOLUTION and an arrow along that arc appear. On L9 it comes home, then spins (rotates vs revolves, side by side in
  time).
- **L8**: the "Earth revolves round the Sun · 1 saal" pin stayed to L14, and at L11 it pointed at the empty place the
  Earth had left. → It now leaves after L8. The "try" is replaced by the go above.
- **L9**: ROTATES and REVOLVES had rings on empty space (11, 68) and (91, 50). → ROTATES now points at the Earth,
  REVOLVES at the orbit (46, 14.5), and both leave after the line. The exam star had sat beside the far star and read
  as one more star, so it moved to the right (90, 22). The L8 arrow fades.
- **L10**: nothing showed the two answers; only a ring cut off at the corner. → Pins: "Sun ke hisaab se: 24 ghante" on
  the Sun, and "taaron ke hisaab se: 23 ghante 56 minute" on the far star. The star sits beyond the Sun on the line
  from the Earth, so at the start both point the same way.
- **L12**: "+ 4 minute" had a ring on empty space, and nothing showed why 4 more minutes are needed. → From the moved
  Earth: a chalk arrow "taare ki disha", parallel to the first line from the Earth to the star, and a gold arrow "Sun
  ki disha". They now point different ways, and that gap is the 4 minutes. "+ 4 minute" now points at the Earth.
- **L13 (wrong on screen)**: the whole orbit was filled gold. A second "24 ghante" pin sat on the orbit line, and BIE
  grew its area into the orbit. The sparkle was on the far star, not on 24 ghante. → The duplicate pin is gone. The area
  is now a faint road line, and "24 ghante" points at the Sun. The sparkle is on it and the exam star beside it. The L12
  arrows fade.
- **L14**: the camera pushed in to 1.25 on a line whose chhaya asks it to pull back. → 1.0 (S5 then enters by zooming
  out from the Sun's place, which does pull back).
- Left: the "Earth" name an act puts up stays at the place the Earth leaves (L10 → L11). That is player behaviour, so
  it goes to the YAADEIN for code.

## S5 · Milky Way ke andar (lines 15–17)

- **L15**: the cut Sun (1.3 % of the picture) never showed. Its move left only a dark smudge, so the Sun vanished from
  the film, and L17's "Hamara Sun" arrow pointed at nothing. → The Sun is no longer cut (taken out of film.json,
  placed.json and maps.json). The whole galaxy now turns 25° clockwise on "Milky Way", the way its arms trail, so the
  painted Sun really goes round the centre with it.
- **L17**: "squeeze" on the galaxy (film_check, rule E2) → "glow". The "Hamara Sun" arrow ends where the Sun is after
  the turn (52.6, 59.5). MILKY WAY = AAKASHGANGA moved off the place tag (58, 76).

## S6 · Local group (lines 18–19)

- **L18 (wrong on screen)**: the Milky Way was pushed with Andromeda as its "with_part". This left two Andromedas on L19
  and a grey ghost where the Milky Way had been, and the camera zoomed in on the push. → The Milky Way now turns in
  place and steps a little toward Andromeda (true: the two are coming closer). The camera stays whole.
- **L19**: LOCAL GROUP had sat over the Milky Way → now low (47, 76). Andromeda glows on its name; it was listed as a
  part with nothing happening to it.

## S7 · Saans se galaxy tak (line 20)

- The lungs were spun and twisted like a wheel. → They now breathe ("stretch"). The galaxy spins and the Earth and the
  Sun each sparkle, one box after another. To keep dikhaya = bola, the parts are named in the line's own words
  ("saans (lungs)", "galaxy"); the Earth's box sparkles instead of spinning, as the line does not name it. Done through
  fixes.json: no road between the boxes.

## S8 · Patri ka safar (line 21)

- Two gold arrows pointed into empty sky. → Removed. "motion asal mein kya?" now sits above the train (and stays on the
  board).

## S9 / S11 / S13 · the manch (lines 22–30, 32–41, 44–46): BIE's code gaps, not fixed by hand

- **L22–24**: the script is about one frozen photo at Kota station, but the stage runs the train with a moving clock and
  a growing graph. So the question of L23 is answered on the screen, and Kota is never shown. The manch has no "one
  photo" (a frozen moment) and no station plate for these lines.
- **L26**: "kahan", "kab" and "kahan + kab" went to the board of open questions and showed with "?" until S10. → Removed
  from the board. The manch cannot fly words onto the train or the clock, so the line now shows nothing new (a gap).
- **L28 (science)**: the card says "Delhi station se 200 km aage: 200000 m" while the number line and the clock put the
  train at about 1,200 m (t = 46 s). No Delhi mark is shown, and the number and the stage disagree.
- **S11 (L32–41)**: no uncle, no farmer, no flags, no measure line; only views named "Aapki train se" and "Kisaan ki
  nazar se". The cards lag a line (L40 shows L39's "Chhota tareeka" card).
- **S13 (L44–46)**: the stage shows a train moving by a "0" mark, not standing at Delhi in two photos, and Agra is not
  shown.
- These go to YAADEIN_NEW.md for BIE's code: the manch's frozen photo, its people and flags, its station names, and
  cards that agree with the stage.

## S10 · Rail ka naksha (line 31), S12 · Kisaan ka khet (lines 42–43)

- **L31**: the flag only sparkled. → A ring on the flag on "nishaan", and "ruke ya chal rahe?" beside it (the gap
  form-report named). The board no longer shows "kahan"/"kab" as questions.
- **L42**: the sparkle sat on the train's underside (32, 49), and REFERENCE POINT covered the coach roof. → Rings on
  both flags (the uncle's seat and the field) on "nishaan", the sparkle on the field flag, the words in the sky (50, 6).
- **L43**: a big gold ring covered the boy's head, and "chalta" pointed at the uncle. → Both flags are crossed out in red
  on "bina" (mitna). "ruka?" and "chalta?" sit above the boy and "kiske hisaab se?" in the sky (the gap form-report
  named). The rings of L42 fade.

No faces melt (no story frames in this film). No bubbles. The subtitles are clear of all words.
