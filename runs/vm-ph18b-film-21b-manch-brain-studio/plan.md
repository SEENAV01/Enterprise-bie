# h2-1b · step 1 · what the chhaya gets wrong (for the review and for BIE's writer)

## Lines corrected (fixes.json)

- **Line 20** (Saans se galaxy tak). Its raasta "saans → train → Earth → Sun → galaxy" is a road, so code would send one
  thing (the lungs or the train) through all five boxes. Nothing travels from a breath to a galaxy: each box's thing
  moves in its own place (lungs fill, train runs, Earth spins, Sun goes on, galaxy turns) and the boxes light one after
  another. Fix: raasta empty, so only each box's own motion plays. Also the Sun box was missing from cheezein: added.
- **Line 28** (geography fault). Line 27 pins the train where the photos showed it, at Kota. Line 28 then draws the
  measure line from Delhi "train tak" and labels it "200 km". That says Kota is 200 km from Delhi, but by rail Kota is
  about 460 km from New Delhi. Fix: the 200 km is shown as its own point on the line, well before Kota, and the train
  is shown at that point as the example. This is a manch line (S9), so the manch draws it from its model: the review
  checks that the manch does not name the 200 km place "Kota".

## Worlds that cannot be drawn as written (handled in pictures.json, no line changes)

- **Rail ka naksha** says "Bharat ka naksha (sirf approved base)". Codex cannot draw an approved base map: India's
  outline and borders would be invented. Line 31 needs only the Delhi flag, so picture `naksha` is a borderless relief
  map of the Delhi plains with the rail line going south. It has no country outline and no coast.
- **Earth paas se** asks for a lit day half and a dark night half. The Earth spins as a cut part (BIE's side turn,
  `part_spin`), and a painted night half would turn with the land. Day and night would then go round with the Earth,
  which is wrong. So the Earth is lit evenly. For the same reason the Earth in **Saur mandal** is lit evenly: sliding
  along its orbit, a lit half painted toward the Sun would face away from the Sun on the far side.
- Spins need the right drawing. The Earth's axis and the top's axis are drawn exactly upright, so BIE turns them about
  their upright line. The top gets red and yellow stripes running from stem to tip (bands around it would not show any
  turning). The Milky Way is drawn face-on and round, so a flat spin is its true turn. The Earth's axis is shown
  without its 23.5° tilt: the script never names the tilt, and a tilted axis cannot be turned by BIE's side turn.
- In the review: the Earth's front face must move left to right (west to east), and the Earth must go round the Sun
  anticlockwise as seen from above, in the same sense as its spin (line 11). The Sun must go round the galaxy's centre
  the way the arms trail. The Milky Way must move toward Andromeda (true: the two are coming closer).

## Manch lines (S9, S11, S13): for BIE's writer only

The chhaya's clocks 10:00, 10:05, 7:00 and 19:00 and the km 210 and 220 are numbers the script never says. The manch
writes these lines from its model (PH-5, PH-7), so nothing is changed here. Line 36's 28, 56 and 84 m follow from the
28 m/s the script does say.

## Step 2 notes (for the review)

- maps.json gives no "flow" for any world, on purpose. BIE draws a flow as seven looping dots, and every peeche_chalti
  here is a whole thing moving: the Earth spinning, the galaxy turning, a train passing, poles sliding back. That
  motion comes from the parts that act (earth, lattu, milkyway as side or front spins; the Earth sliding along its
  orbit), not from dots. BIE will report the flows as missing.
- Directions as drawn: the Earth goes round the Sun anticlockwise on screen (the orbit stretch is listed in that
  order), and its front face must turn left to right. The Milky Way's arms open anticlockwise, so the galaxy turns
  clockwise and "aage" for the Sun is clockwise (toward the bottom). The Milky Way moves toward Andromeda.
- Redrawn `milkyway` (step 2 again): the disc now runs from y 10 to y 75 with room on every side, and the Sun is at
  x 56.7 y 57.2. The Sun is still small (about 1.3 % wide, not the 2.5 % asked), so line 15 needs the camera close on
  it. Its "aage" point is clockwise at x 51.4 y 61.
- Wrong for its world, redrawn: `milkyway`. It filled the picture from y 1 to y 82, so the camera could not lean in on
  the 2 % Sun on line 15. Kept as drawn: the lattu's tip goes down to y 88, under the subtitle (only the tip, a minor
  fault), and `localgroup` is close to both sides.

## Pictures

There are 9 pictures, one for each non-manch shot: S1 `earth`, S2 `lattu`, S4 `saur`, S5 `milkyway`, S6 `localgroup`,
S7 `seedhi`, S8 `patri`, S10 `naksha`, S12 `khet`. S3 is S1 again. The manch draws its own plates and movers for S9,
S11 and S13.

Every picture is a photo-look render (PH-3), has no text, and keeps every name above y 82. The clock, the yellow turn
arrow, the axis line and the word labels are BIE's own marks, so each prompt leaves a clear place for them instead of
painting them. Nothing stands in front of a thing that moves: the farmer and the field flag stand below the train, and
the poles are behind the track only.
