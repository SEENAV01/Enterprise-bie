# h2-1c · review (step 3): what the frames showed, what changed

I looked at the frames of every line (watch.json: 274.5 s) and at the cut parts and plates in `built/parts/`.
Two faults were seen on many lines; both come from BIE's behaviour, not one line:

- **Cause 1: a cut part goes to its mask's centroid, not its box centre.** My maps put the train roads at y 63.7 (S1)
  and 64.1 (S12), the box centres. The cuts' centroids are 65.8 and 66.28 (`built/parts/result.json`; the thin
  pantograph is not in the mask), so after every go the trains floated about 2 % above their rails (lines 1, 2, 3, 4,
  6, 36, 38). All targets now use the centroids, and maps.json paths are corrected.
- **Cause 2: a push's `with_part` gets no plate** (`studio_film.part_requests` counts only a part's own acts). The
  yellow train rode the red one's push on lines 36 and 38 and left a full copy on the plate: a doubled yellow train.
  The yellow train now has its own go, so it is plated.

## Line by line

- **L1** (S1): train floats after its go → target y 65.8. Tick sound on "position" (the chhaya's ghadi tik).
- **L2**: one 1.9 s go jumped the train to the station, with no fast, slow or stop → three goes (62, 67, 72), spaced by
  BIE's act timing (first on "train"): about 12, 7 and 4.5 % a second, so it runs fast, slows and stops at the
  platform.
- **L3**: only a gold sparkle at the train's old place → the chhaya's marks, one per second: purple dots on the ballast,
  far apart in the field ("position"), close near the town ("time"), the last two on one spot with a ring at the
  station ("badalti"). Gold measures between two wide and two close dots on "kaise".
- **L4**: nothing happened for 9 s → under each mark its second ("0 s" … "7 s, 8 s") on "batana"/"describe", and the
  big word "DESCRIBE = har second, kahan".
- **L5** (S2): a gold outline traced the whole background (the "acceleration" name had grown over it, because I put
  it in empty space above the box), and the arrow went only to the green box → big words VELOCITY (green) and
  ACCELERATION (orange) on their words, names on the box fronts, and one arrow from the train's marks branching to the
  green and orange boxes. maps.json: "acceleration" now on the orange box.
- **L6** (S3): float fixed. "100 km per ghanta" is left off: the voice never says a number (PH-5, D1-06).
- **L7**: the "velocity arrow" pointed straight up, gold, at the train's old place → a green arrow along the track,
  pointing ahead, above where the train is; the text "VELOCITY = speed + disha" has its own id (it shared the arrow's,
  so the two would be drawn as one line). The train glows on "judti". "SPEED = raftaar" stays on through S3.
- **L8**: the train did not move, and a gold arrow lay along its body → the train goes on (40 → 58) with equal-spaced
  purple marks each second (steady velocity), the old arrow fades, and a green arrow appears ahead of it on "disha".
- **L9** (S4): the train stood still, with no arrow → the train is now cut (placed.json S4) and goes twice, slowly and
  then faster, out of the first station. A short green arrow appears on "baat" and fades on "velocity"; a long one on
  "badal", with orange sparkles on "badal" and "raftaar". Its centroid y (59.7) is my estimate from S1's cut: check it
  for a float.
- **L10** (S5): the ball never left the hand (its one go pointed at the hand), and an empty gold ring sat in the sky
  (the "velocity" name) → the ball goes up to the top on "gend" and comes back from about 4.6 s. Green arrows: a long
  one up on "upar", a short one up on "chotti", gone on "pal" (at the top), a short one down on "neeche", a long one
  down on "lautti"; an orange sparkle at the top on "palat". Camera at 1.0, so the whole flight is in view. Names and
  the chime removed.
- **L11-13** (S6, manch): the clock ran 0-15 s, so on L12 ("dheemi hoti hai") the graph still curved upwards → anchors
  0, 40, 118 s: L11 shows only speeding up; L12 jumps through the steady run into slowing down; L13 is still slowing,
  at real pace. Card on L13: "Velocity badli → acceleration". (L12 passes in a time-lapse: see below.)
- **L14** (S7): nothing on its word → question marks on the green and orange boxes on "naapte", and an arrow ahead on
  "aage".
- **L15-22** (S8, manch): a train at constant speed only → cards on the stage from the chhaya ("Sirf seedhi line";
  "Seedhi patri par train ✓ · seedha upar-neeche gend ✓"; "Mudta raasta: rectilinear nahi ✕"; "Bas ek number …";
  "+ ek taraf, − doosri taraf"; "Raasta seedha → rectilinear"). Big words RECTILINEAR split into "RECTI = seedha" and
  "LINEAR = line wala" on L16. "− disha" added on L21 (number_line minus), which code had left out.
- **L23-30** (S9, manch): **science fault**: the clock ran on to 54 s, so the gaadi reached 15 m/s and +700 m while
  the cards said "3 second mein 4.5 metre". The L25 card read "script kehti hai … : 4.5 m", which put meta words on
  screen and gave the answer away during the wrong guess. Changed:
  - anchors 0 → 3 s over L23, then 3.00, 3.01 … 3.06 on L24-30 (anchors must strictly increase), so the clock stands
    at 3 s;
  - camera w 40 m, look "front", ticks every 2 m, so the 0 → 4.5 m is seen;
  - cards rewritten (velocity +1 m/s: 0, 1, 2, 3; "Socha: … 3 m?"; "0 s → 0 m · 1 s → 0.5 m · 2 s → 2 m · 3 s → 4.5 m";
    "+1 velocity mein, doori mein nahi"; "Uniform = constant …"), and the L24 card removed (the question card says it);
  - the four overlapping graph points of L26 removed;
  - big words for the units on L28 and UNIFORM ACCELERATION on L29.
- **L31-33** (S10, manch): the train had stopped before "3, 2, 1, 0" was said, then stood 15 s → anchors 0 → 3 s over
  L31, then 3.00/3.01; w 40, look "front", ticks every 2 m. Cards: L31 "−1 m/s: 3, 2, 1, 0"; L32 the wrong idea; L33
  "3 → 2 → 1 → 0 · ek jaisa sirf … −1 m/s" (the chhaya's line 33, corrected in fixes.json).
- **L34**: fine (the lid is lit and named).
- **L35**: a lock on the golden box on "aage".
- **L36** (S12): the doubled yellow train (cause 2), both trains about 2 % off their rails (cause 1), and the push
  camera at 2x, so the trains filled the screen and their move could not be seen → a push without follow (both
  together), then the yellow train's own go to the same end (its plate), camera at 1.0.
- **L37** (S13): only the word "relative" → a measure from the farmer's flag to the boy, "kisaan ke nishaan se:
  chalta" on "chalna", and a short measure from the uncle's flag to the boy, "uncle ke nishaan se: ruka" on "rukna"
  (the recall; nothing in this picture moves).
- **L38** (S14): the same faults as L36 → the push together (+6), then the yellow train goes to +18 and the red one to
  +12, so the yellow one pulls ahead. A sight line from a red window to the yellow train on "dekhne"; a small green
  arrow on the yellow train with "laal train se" on "dikhti".

## Left as it is, with the reason

- film_check, S8 sentence 4 ("ghoomti" asks a spin): on L18 the word means a train going round a curve. A spinning part
  or a spin effect would show something false, and the manch cannot draw a curve; the card says it instead.
- The four manch shots have no picture in pictures.json: their pictures are the manch's own (plate-rail2, engine-red,
  coach-red).
- The L12 time-lapse: the gati model's local train speeds up for 40 s, runs steadily for 60 s and slows for 40 s, and
  15 s of voice cannot hold that without one line passing in a time-lapse.

## For BIE's code (Seekh → BIE)

1. `part_requests`: a `with_part` that rides a push leaves its place too, so it needs a plate.
2. `chhaya_film.journey`: send a cut part to each stop on its own act, not only to the last one (a route back to its
   start, the ball, did not move at all), and aim at the cut's centroid; a picture's box centre lifts a vehicle off
   its rails.
3. manch: hold the clock after the script's last moment (the model ran to 54 s past "3 second mein 4.5 metre"), and
   never show a fact whose `kya` explains a wrong guess: the model's line "Aam galat andaaza: script kehti hai …" went
   onto the screen word for word. `stage_texts` still say "km/h" where the stage shows m/s.
4. manch: a scene line whose `dekha_se` world is not the motion (L17's ball, L18's curve, L28's boxes, L30's school)
   leaves the stage with only cards.
5. The cutter leaves a pantograph stub on the plate (a thin part outside the mask): a small dark mark stays where the
   train stood (S1 x 42 y 58; S12 x 66 y 58).
