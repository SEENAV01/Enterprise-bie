# h2-1d · review (step 3, job ph19-k1b, the fixed form karo)

Frames of all 25 lines were seen, every half second where things move. No face melts (no flip-books; the only
people are painted), no copy stays behind a moving part (the ball, the rail car and the blue car leave clean plates),
no bubble leaves the frame. The two manch tracks are now apart (the ph18d blocker is fixed in BIE).

## Two causes behind most of what was wrong

1. **The manch clock was held (`hold`), and in S2 the hold was set before the scene's own anchor.**
   - S1: `hold: 60` stopped the clock at t = 60.0 s from line 2 to line 9. Both trains stood still for 8 lines
     (watch: "still 4-9 s" on every one), and the camera's line times all collapsed onto t = 60. So:
     - "peeche khisakti" (4), "20 km aur peeche" (5) and "peeche ja rahi" (9) were never seen;
     - the "Aapki train se" view kept the ground numbers (100 / 80 km/h) instead of "aapke liye 0" / "−20 km/h".
     The motion is uniform up to 3600 s, so nothing told is broken by letting the clock run.
   - S2: `hold: 30` with `anchor` line 15 → t = 36. The trains met at t = 30 and froze nose to nose for lines 14-15,
     so "sarr se nikal jaati hai" never happened (watch: line 15 moving 0).
   - Fix (film.json): `hold` taken out of S1 and S2; the anchors stay. BIE: no hold when the motion past the told
     moment only repeats the told velocities, and never a hold earlier than the scene's last anchor.
2. **karo marks are fixed on the picture, but the karo lines move cut parts under them.** Line 21's arrows were
   drawn on the rail car and stayed behind as it went; the labels "train: 100 km/h" and "gend: 10 km/h (train se)" ran
   into each other over the boy (watch: "stroke runs through the word"). The maps used by the build had been reset to
   step 2's points ("patri (daayein)" 60, 50, not 63.6, 42.1), so the train arrow also slanted down. The arrows of a
   moving thing go where the thing is not: in the sky above the car, at the cars' noses.

## Line by line

| Line | Seen in the frames | Changed |
|---|---|---|
| 1 | Two tracks, both trains, view "Zameen se": fine | none |
| 2 | Card was the line again on 3 rows, covered "doosri train"'s label, stayed to line 4; screen still 9 s | card "Dono ek hi disha mein →" on line 2 only; the clock runs (cause 1) |
| 3 | Line 2's card still up; still | card gone; clock runs |
| 4 | "Aapki train se" but frozen and labelled 100 / 80 km/h: nothing slides back | clock runs, so the follow camera rides the red train (cause 1) |
| 5 | Card 2 rows; gap "333 m" frozen | card "Har ghante 20 km aur peeche"; the gap now grows |
| 6 | "+ disha": fine, still | clock runs |
| 7 | Formula card: fine | none |
| 8 | Card 4 rows, covered the yellow label | card "80 − 100 = −20 km/h" |
| 9 | Card 3 rows; frozen | card "Minus = peeche ki taraf"; clock runs |
| 10 | Opposite train comes, board question: fine (the red train is 1.5 km away, out of view) | none |
| 11 | Board question, no formula given away: fine | none |
| 12 | Rule card: fine | none |
| 13 | Card 4 rows, covered "ulti train: −80 km/h" | card "−80 − 100 = −180 km/h" |
| 14 | Frozen at t = 30, noses together | `hold` out of S2; the yellow train now runs back past the red one |
| 15 | Frozen, no "sarr" | same; the whoosh now has its pass |
| 16 | The local was a 180 s time-lapse: it left the frame within the line | S3 `fit` 0-16 s: the local starts slowly (0 → 10 m) beside the standing train |
| 17 | Only the red train on screen; "doori badal rahi" not seen | same fix: the local stays in view while the gap grows (10 → 42 m) |
| 18 | Camera on the red train only: "kaun chala" had no second train | camera of line 18 keeps both trains |
| 19 | Ring on the farmer on "kisaan", whole picture: fine | none |
| 20 | The ball rolled to x 91 while the camera leaned in: it left the frame; the arrow slanted up and came after the ball had gone | ball stops at (78, 81), inside every camera; a level green arrow and "10 km/h (train se)" at the ball's start on "gend", as it starts rolling |
| 21 | Arrows on the moving car, labels on top of each other and over the boy, train arrow slanting | green 100 arrow above the car on "hisaab", sky-blue 10 head-to-tail on "gend" ("gend: 10 (train se)"), gold 110 above both with the formula on "110"; the stale "gend" pin removed |
| 22 | Blue car closes in, "kitni tezi se paas" between the cars: good. The whole road was a "name" lit on "velocity" | the road's name light removed |
| 23 | "Relative velocity" stayed up to line 24 (covered "mass (kg)"); one arrow from the blue car only, so only one car seemed to move; the ring was round the blue car, not the touch | "Relative velocity" goes on "Lagbhag"; two equal green arrows at both cars' noses with "ek hi raftaar"; a small ring and a pop at the contact on "chhoo" |
| 24 | "mass (kg)" floated in the field and on the touch line; no "takkar ka zor" (sawaal failed); the velocity words alone | "takkar ka zor" beside the touch and a ring at it on "zor"; "mass (kg)" just above the grey car and just below the blue one, chime on "mass"; the long arrows fade and short ones appear on "velocity", with "velocity kitni jaldi badli" on "jaldi" |
| 25 | Arrow straight across the two blank cards; no force arrow | magenta force arrow on the Chapter 4 card on "force"; the arrow from the cars runs under the cards to it on "baat" |

## Left as it is

- **film_check, S8:** the chapter map's photo asks for toy cars. No new picture in this step: next run, real cars or
  a map drawn by BIE.
- **Lines 16-17:** no window, no boy, no thought bubble "apni train chal padi?" / "sirf yahi dikhta": the manch has no
  window or person (sawaal fails L16, L17). A gap for BIE.
- **"Do gaadiyan" label (22, 23):** the blue car's act names it with the pair's name; it sits between the two cars,
  so it reads as both. The form cannot turn an act's name off.
- **The "Chapter ka naksha" tag** on S8 is BIE's tag for an abstract shot.
