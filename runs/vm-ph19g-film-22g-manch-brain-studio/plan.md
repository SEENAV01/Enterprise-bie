# h2-2g · Instantaneous velocity and speed · step 1 plan

## Lines the chhaya gets wrong (fixed in fixes.json)

- **Line 19** (Ghar aur dukaan): its dekhna wants two walkers, one going straight and one going back and forth, but the
  vastu_kosh has one Paidal yatri and both roads start at `ghar`. Code cannot send two people from one place with one
  thing. Fix: one walker, one road `ghar → beech ki gali → ghar → dukaan`. His yellow line grows past 300 m, while the
  orange arrow ends straight from ghar to dukaan at 300 m. The straight route is the arrow itself, and it is the
  shortest.
- **Line 24** (Limit ki patti): "do bindu (speed aur |v|) ... ek hi jagah ki or". This number line belongs to the car
  (3.80–3.95, 3.92 → 3.84), and the car moves one way only. For it, average speed and |average velocity| are equal at
  every Δt (3.92, 3.86, 3.845 ...). Two dots that start apart would show a gap that does not exist, which goes against
  line 20. Fix: one ratio dot moves from 3.92 towards 3.84 and carries both names. The gold mark waits for line 37.
- **Line 33** (Position-time graph): "chord P ke gird ghoom kar tangent bane". A chord whose two ends sit on the curve
  on both sides of P cannot pass through P, because the curve bends one way. The chords of Table 2.1 (P₁P₂ from 3 s to
  5 s) lie above P. As Δt shrinks, their ends slide along the curve to P, and the chord comes down to P, turning only a
  little (slope 3.92 → 3.84), until it is the tangent. Fix: dekhna says exactly this. For the writer: the vastu_kosh
  line of Chord, "rekha P ke gird ghoomti", has the same fault.
- **Line 35** (Seedhi sadak): "gaadi aage khisakne ki koshish kare aur laut aaye". In one frozen instant the car does
  not move at all. A trip forward and back is a motion with a turn, the very case of lines 13–20 where path length is
  more than displacement. Fix: the moving car freezes at +20 m like a snapshot, and the clock's hand stops: one instant,
  Δt = 0. The raasta is `khamba (O) → +20 m`.

## Notes for the review (not faults of the chhaya)

- S2 (lines 5–7) and S4 (lines 13–16) are manch shots. Their plate (`sadak`) and movers come from `bie/brain/manch.py`,
  so pictures.json has none for them.
- Line 7's dekhna (reverse gear, needle never below 0, the dashboard window) falls in the manch scene of lines 5–7. The
  manch's sadak plate has no dashboard, and the model's two cars do not reverse, so look at what the manch shows on it.
- Lines 13–16: the manch's sadak plate has no house and no shop. Look at whether the walk ghar → dukaan → ghar reads.
- The manch draws its walker in a maroon shirt (`manch.MOVERS["walker"]`). S5's walker is asked the same, so the person
  of S4 and S5 is one; the vastu_kosh says "neeli kameez".
- Ghar aur dukaan cannot show 300 m to true scale with a walker big enough to see walking and turning. It is drawn as a
  shorter lane; the 300 m comes from the line and its cards.
- Seedhi sadak: O stands at x 22, not in the middle, so that +50 m (x 87) is in view with a car big enough to cut. A road
  photograph has no dashboard, so its speedometer is a roadside analogue speed display, and its clock is a timing clock
  fixed on the pole O.
- Line 38: its raasta `3 s → 4 s; 5 s → 4 s` names places on the time strip that have no thing of their own. See what
  code sends along them: it should be the two click marks or the photos, never the camera.

## Pictures (6; the ways from the skill: physics in the photo look of PH-3, abstract worlds as clean drawn boards)

| Shot | World | Picture | Way |
|---|---|---|---|
| S1 (and S3, S6, S10, S12, S16) | Seedhi sadak | `sadak` | real photograph: a road from the side, the red hatchback, the pole O with its timing clock, the roadside speed display |
| S5 (and S7, S9) | Ghar aur dukaan | `gali` | real photograph: a lane from the side, the house, the shop, the walker |
| S8 (and S13) | Limit ki patti | `limit-patti` | clean drawn board: two plain lines with ticks |
| S11 | Position-time graph | `graph` | clean drawn graph: axes, the blue curve x = 0.08 t³, five points, the amber chord P₁P₂ |
| S14 | Camera wali sadak | `camera-sadak` | real photograph: the road, the car, a camera on a tripod, one floating print |
| S15 | Gaadi ka dashboard | `dashboard` | real photograph from inside the car: one face-on speedometer, the open road ahead |
