# h2-2g · review of the built film (step 3)

I looked at frames of every line (and several frames where something moves). The film was far from clean. Causes
first, then the lines.

## Causes (each touched many lines)

1. **The eyes' areas as gold outlines.** The `names` polygons and `area` sketches of "Velocity", "zyada/kam", "graph"
   were grown over the fields, the sky and the whole graph. A gold outline wandered over the road (L1, L40, L41), the
   whole sky (L17) and the whole graph (L31), and a blob sat beside the curve (L34). Removed everywhere; each line now
   draws its own arrow, bar or ring on the thing.
2. **Parts cut only in some shots.** S1 and S16 had no cut car, so the car never moved on L2, L40 and L42. The car is
   now a part there (placed.json S1, S16).
3. **Walk targets at the middle of a house.** The map put "ghar" and "dukaan" at the buildings' middles (y 60-61), so the
   walker floated into the house (L26, L27). Acts now go to the lane at his own height (y 67.5); maps.json now has ghar
   and dukaan at the walker's height.
4. **A cut part turns about its own middle.** "spin" and "turn" turn a cut part about its mask's centre. The dashboard
   needle turned about its middle: two needles crossed (L39). For L12 the clock flew off its pole into the sky. A
   needle that must pivot on its hub cannot be a cut part today (needs list).
5. **The manch's story clock with no anchors** ran at real pace. The walk of 600 s showed only its first 22 s, and on L16
   ("wahin laut aaye") the walker was 22 m away and still going, while the card said Δx = 0. That was a science fault on
   the screen.
6. **The graph's lower part under the subtitle** (the picture's time axis at y 93, P₁ at y 86.6). Every S11 line now
   shrinks the picture towards its top (`shrink` 0.86), which brings P₁ to y 74 and the axis to y 80.

## Line by line (what was wrong → what I changed)

- **L1:** a diagonal arrow pointed into the field, and a gold polygon ran over the road. → A cyan arrow along the road
  above the car; "tezi = teer ki lambaai" on its length and a ring plus "disha = teer ka sir" at its head.
- **L2:** the car stood still, and "+" and "−" were written on top of each other on one long arrow. → The car drives
  right on "plus" and then left past O on "minus". A cyan "+" arrow is drawn first, then the "−" arrow, and O is marked
  at the pole's stripe.
- **L3:** nothing showed the sign going. → "+v ya −v" → arrow → "sirf number: |v|", then MAGNITUDE.
- **L4:** a small floating SPEED. → The SPEED big word, a ring on the speed gauge and "speed = |v|".
- **L5–L7 (manch S2):** the cards mixed m/s and km/h ("Velocity +24.0 m s⁻¹: 86.4 km/h"), the arrows showed
  "−86 km/h" on a line about m/s, and on L7 the red car stood at "0 km/h" (the model's 20 s had run out). → The arrows
  are in m/s (+24, −24). The cards now say: L5 "dono ki speed 24.0 m s⁻¹", L6 "Dono speedometer: lagbhag 86 km/h
  (24.0 × 3.6 = 86.4)", L7 "Speedometer sirf speed dikhata hai, disha nahi". Anchors put 13 s of the model over L5-L6, so
  the cars cross on L6 and are still moving on L7. Still weak: L7's reverse gear cannot be shown on the manch.
- **L8:** a red ✕ sat on the speedometer itself (it read "speedometer is wrong"). → A small velocity number line in the
  sky with dots at +, 0 and −; "speed: 0 ya plus"; "speed minus" crossed.
- **L9:** nothing happened. → A cyan arrow on the car fades on "velocity"; a ring on the gauge, "speed = 0" and
  "v = 0".
- **L10:** nothing happened. → "|v| = 0 → v = 0".
- **L11:** the car only went to +30 m; there was no path line and no displacement arrow. → The car goes +20 → +50 →
  +30. The path line grows along the road. Labels show +20, +30 and +50 m, "path length = 30 + 20 = 50 m", and an orange
  arrow +20 → +30 with "displacement = +10 m".
- **L12:** the clock flew into the sky and left a broken pole. → The clock is ringed on "samay", and the formula
  average speed = kul path length ÷ kul samay is written in the sky, with the AVERAGE SPEED big word.
- **L13–L16 (manch S4):** see cause 5. → Anchors put the whole 600 s walk (out to the shop and back) over L13-L14, so the
  clock reaches 600 s as L14 ends and the walker is home for L15-L16. The camera is wide on L13-L14 (0 to 300 m in view)
  and close on L15-L16. The walker's arrow no longer shows a speed the script never says (numbers_from); the cards are
  kept.
- **L17:** a gold outline over the whole sky and a measure with no meaning. → Two bars: "average speed: 1 m s⁻¹" (tall,
  yellow) and "|average velocity|: 0" (flat, orange), with "≥" between them.
- **L18:** a measure in the sky. → A yellow back-and-forth path above an orange straight arrow, and "path length ≥
  |displacement|".
- **L19:** the walker walked straight to the shop, the opposite of laut-pher. A cut walker cannot turn round (he would
  walk back facing forward). → A yellow dot runs ghar → beech → ghar → dukaan on the lane. The yellow back-and-forth line
  and the orange straight arrow are labelled "seedha: sabse chhota" and "laut-pher: path length lambi".
- **L20:** the walker went off past the shop. → He walks to the shop front and stops; the path line grows under him;
  the orange arrow and "path length = |displacement|".
- **L21:** nothing happened. → A cyan arrow on the car, labelled |v|; a ring on the gauge; "ek pal par: speed = |v|".
- **L22:** the question card was fine. → I added "average: 1 m s⁻¹ aur 0 (farq)" and "ek pal: barabar" with a sparkle.
- **L23:** the zoom pushed the walker's feet under the subtitle. → The zoom is 1.15 on his body. He takes one short step
  forward with a short cyan arrow and "itne chhote samay mein: ek hi disha".
- **L24:** a ring labelled "speed" sat on the zero mark of the Δt line, and there was no Δt bar and no dot. → A green Δt
  bar shrinks in three steps towards 0. One gold dot labelled "speed = |v|" moves from 3.92 towards 3.84 (the gold mark
  waits for L37), as fixes.json said.
- **L25:** a measure in the sky. → A short yellow line and a short orange arrow of equal length, with "=", beside the
  walker.
- **L26:** the walker floated back to the house facing the wrong way. → He walks to the shop and stops there (the
  turning moment); a ring and "mudne ke pal: speed = 0, v = 0".
- **L27:** "0 = |0|" floated near the house. → It now sits by the stopped walker, with a chime.
- **L28:** nothing happened. → "speed = |v|"; "v = −24.0 m s⁻¹" → "|v| = 24.0 m s⁻¹" on "sign hata".
- **L29–L34 (graph):** the whole graph was outlined in gold, the chord never moved, the table was an empty ring, a gold
  blob sat by the curve, and the lower part was under the subtitle. → The picture is shrunk upward. Axis names x (m) and
  t (s) are added. L30: a ring at P (4 s) and the green interval 3 s to 5 s. L31: the chord glows, the green Δt leg and
  the orange Δx = 7.84 m leg are drawn, and the first table row is "2 s → 3.92". L32: a shorter green bar, the chord Q₁Q₂
  and the row "1 s → 3.86". L33: the chord turns a little and fades, a short chord is drawn, then the violet tangent at
  P, and the rows 3.845 → 3.840 → 3.840. L34: a ring on the settled row, "limit = 3.84 m s⁻¹", "v = dx/dt" and "|v| =
  speed", 10 % apart.
- **L35:** the car was pushed and the clock was cut at the edge. → The camera is at 1.0. The car drives on and stops at
  +30 m (one frozen moment, as fixes.json says, though code's toward is +30 m because the car is drawn at +20 m). A ring
  on the clock and "ek pal: Δt = 0".
- **L36:** there was no green bar. → The green Δt bar shrinks in two steps towards 0 and never touches it; a red ✕ and
  "Δt = 0 nahi".
- **L37:** the dot moved; kept. → A ring and the gold "3.84" where it settles.
- **L38:** the print slid down onto the road, and "3", "4", "5" sat at the road's edge. → A time strip in the sky
  (3 s, 4 s, 5 s). Click marks at 3 s and 5 s, then at 3.5 s and 4.5 s, then at 3.9 s and 4.1 s, each with a tick sound.
  "do click = t₁ aur t₂" is written, and the cyan arrow on the car reads "4 s par: 3.84 m s⁻¹". The print stays where it
  is.
- **L39:** two needles crossed (cause 4). → The painted needle fades out. A red needle is drawn from the hub at 13.8 km/h
  and then at 21.6 km/h, with "4 s: 3.84 m s⁻¹ (13.8 km/h)" and "5 s: 6.0 m s⁻¹ (21.6 km/h)" beside the dial.
- **L40:** the car stood still under a gold outline. → The car drives to +50 m while three cyan arrows, each longer than
  the last, are drawn along its way.
- **L41:** a gold outline. → A gold arrow over the growing arrows and a question mark; the question card is kept.
- **L42:** a diagonal arrow pointed at nothing. → The car drives off to the right; "Aage: velocity kitni tezi se badle?"
  with an arrow.

## Not fixed (needs BIE code or a new picture)

- A needle or clock hand that turns on its hub: a cut part needs a pivot of its own (`centre` from the map, or the
  act's `toward` as the pivot for "turn").
- A cut person who walks back should turn round, as the manch's walker does.
- L7's reverse gear: the manch has no dashboard and its model's cars do not reverse.
- Sketches do not ride with a moving car, so velocity arrows are drawn where the car is on that word.
- film_check could not be run in this session (the shell was refused). I checked the form by hand against
  `studio_film`'s schema and its sketch, unsketch and act rules: 42 lines in order, every "on" word is in its line, and
  every unsketch follows its sketch in the same shot.
