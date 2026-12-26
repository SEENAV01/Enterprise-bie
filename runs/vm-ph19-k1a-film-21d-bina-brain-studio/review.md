# h2-1d · review (step 3), job ph19-k1a-film-21d-bina

I looked at the frames of all 25 lines, every half second, as a learner would. The two trains are on separate tracks
now (the lane fault of job ph18d is fixed in code). Code built `film.json`; none of the earlier review's fixes were in
it. Each fix below is in `film.json`, and for line 21 also in `placed.json` and `maps.json`. No new picture was asked for.
I have not seen these fixes on screen yet: BIE's next build will show whether they work.

## Two causes behind most of the faults

1. **The manch clock stops: `hold` (BIE code, `manch.py`).** In S1, code set `hold: 60` because the facts ask for the
   velocities "at t = 60 s". From line 2 to line 9 the clock stands at `t = 60.0 s`: neither train moves on "chal rahi
   hai", "peeche khisakti dikhti hai" or "har ghante 20 km aur peeche". The riding camera of lines 4 and 9 never ends
   its ease, so "Aapki train se" is written while the labels still show the ground's "100 km/h" and "80 km/h" (the
   line says −20). In S2, `hold: 30` is earlier than the shot's own anchor (line 15 at 36 s). Its clock stops at 30 s,
   just as the two fronts meet, so on lines 14-15 the opposite train never rushes past: the "sarr" plays over a still
   picture. A steady motion has no last moment: its velocity is the same at 60 s and at 100 s. **Fix in the form:**
   `hold` removed from S1 and S2. The clock now runs at real speed after the anchor.
2. **Arrow and text share one id (form written by code).** `teer20`, `teer21`, `teer22` and `teer24` each give the
   same id to an arrow and its words. `film_frame.keep_in_frame` keeps one box per id, so the text's box replaced the
   arrow's. The camera then leaned in on line 20 and the rolling ball left the frame (frames 133.0-134.5). Every arrow
   was also a long slant from the map's "Velocity ka teer" point to the end of the road, which reads as a road, not as
   a velocity. **Fix:** each item has its own id, and each arrow starts at its thing and goes along its motion.

## Line by line

| Line | Seen in the frames | Changed |
|---|---|---|
| 1 | The trains run (t 56 → 60); fine | none |
| 2 | Clock stuck at 60 s (cause 1). The card repeated the whole line in three rows and covered "doosri train: 80 km/h" | `hold` removed. Card "Dono ek hi disha mein →" (the labels already show 100 and 80) |
| 3 | Still (cause 1) | `hold` removed |
| 4 | Still. "Aapki train se" was written, but the camera stood on the ground with ground labels (cause 1) | `hold` removed: the camera rides the red train and the yellow one slides back slowly |
| 5 | Still; "doori: 333 m" never grows. The card gave away line 8's "−20 km per ghanta" | `hold` removed (the gap grows live). Card "Har ghante 20 km aur peeche" |
| 6 | "+ disha" on the number line: fine; still (cause 1) | `hold` removed |
| 7 | Formula card fine; still | `hold` removed |
| 8 | Card four rows long, covered the yellow label | Card "80 − 100 = −20 km/h" |
| 9 | Labels said 100 / 80 under "Aapki train se" (cause 1); card three rows long, ended in "hai" alone | `hold` removed. Card "Minus = peeche ki taraf" |
| 10 | The opposite train comes from the right with only "?" (no −80): fine | none |
| 11 | Question card with its clock; no formula gives the answer away: fine | none |
| 12 | Rule card: fine | none |
| 13 | Four-row card covered "ulti train: −80 km/h" | Card "−80 − 100 = −180 km/h". The camera stays on the opposite train: code found no width that holds both fronts (ph13d) |
| 14 | Clock stuck at 30 s: the two engines stand nose to nose. Card ended in "…" | `hold` removed (it passes at 50 m/s seen from the red train). Card "Minus = aapke peeche ki taraf" |
| 15 | Still for the whole line; the whoosh plays over a still picture | `hold` removed: the yellow train streaks out of the window's view |
| 16 | `fit: [0, 180]` played 3 minutes of the local's run in 21 s: it left the 120 m view within 2 s, so the line's "chalne lagti hai" was a blur. No "apni train chal padi?" (sawaal L16) | `fit: [0, 22]`, real speed: the local starts slowly beside the standing train across all three lines. Card "Lagta hai: apni train chal padi?" on this line only |
| 17 | Only the standing train was in view; the local was 1 km away, so "doori badal rahi" could not be seen | (the fit above) both fronts in view, the "doori" mark grows |
| 18 | The camera held only the standing train, so the answer (one stands, one went) was not seen | camera `movers: [khadi, local]`, `look: fronts` |
| 19 | Farmer outlined on "kisaan"; the dive into the coach starts after the line: fine | none |
| 20 | The ball rolled out of the frame at 1.25× (133.0-134.5, cause 2). The arrow was a long gold slant from the bench to the far wall, drawn on the last word | zoom 1.0. The ball's end place (87-95, 77-87) is in the shot's `frame.things`, so no lean can cut it. A short green arrow from the ball forward with "10 km/h (train se)", on "aage" |
| 21 | **The ball vanished and the car never moved.** The ball's cut was refused as a speck (0.04 %), so S6 got no plate. The train's cut had a smudged hole where the ball was. The gold slant ran from the farmer's field to the empty track | The `gend` part is removed from S6, `placed.json` and `maps.json`. The ball (33.1, 50) is now an inside point of the train's cut, so it rides inside. The train `go` +25 % (to 63.6, 42.1); its end place is in `frame.things`. Arrows: a green "train: 100 km/h" in the sky on "hisaab", a sky-blue "gend: +10" head-to-tail on "gend", and on "110" a gold arrow on the farmer's field "100 + 10 = 110 km/h". The stale "gend" name at the ball's old place is removed |
| 22 | The arrow slanted from the lane's start into the other lane, its words over the centre line. The camera wandered after the blue car, so the grey car seemed to slide left and right. The blue car was labelled "Do gaadiyan" | The arrow runs along the blue car's lane from its front (31 → 49, y 61), on "relative"; the car then drives along it. Words below the road (y 72), on "tezi". The part's name is "Neeli gaadi". The road (2-98, 41-68) is in `frame.things`, so the camera holds still and the grey car does not seem to move |
| 23 | The touch happens: good. Line 22's arrow stayed. No equal speeds. "Do gaadiyan" ringed on the grey car | Line 22's arrow and words fade on "Lagbhag". Two equal green arrows ahead of both cars on "raftaar". A small ring and a "pop" at the contact on "chhoo". Zoom 1.0 |
| 24 | "kg" on empty road, a gold slant crossing line 22's arrow in an X, "takkar ka zor" floating, a sparkle in the field | A red ring at the contact and "takkar ka zor" beside it, on "zor". "mass (kg)" at each car with sparkles, on "mass". On "badli" the long green arrows fade and short ones appear, with "velocity kitni jaldi badli". No "Vajan" anywhere |
| 25 | The camera leaned in to 1.25 and cut the Chapter 4 card at the right edge and the cars at the left. No force arrow | Zoom 1.0. A magenta force arrow on the card, on "force". A gold arrow arches over the table from the cars to the card, on "baat" |

## Left as it is

- **film_check, S8:** "the photo asks for a 'toy'". The chapter map was drawn as toy cars on a table. This step allows
  no new picture, and editing the prompt's words without a new picture would only hide the finding. Next run: real
  cars, or the map drawn by BIE's code.
- **Line 13:** the red train stays out of view. Code's camera rule found no width that keeps both fronts, and the card
  carries the "−100".
- **Lines 16-17:** there is no window, boy or thought bubble, because the manch has no person (a gap for BIE). The card
  carries line 16's thought. Line 17's "sirf yahi dikhta" stays unshown (sawaal L17).
- **Line 1:** the "aakhri dibba" tag stands at the left edge over the yellow train's row (code's tag place). Minor.

## For BIE's code (Seekh → BIE)

1. `manch.py`: set no `hold` when the told moment is on a steady stretch (`a = 0`), and never set a hold earlier than
   the shot's last anchor (S2: hold 30 < anchor 36).
2. `manch.py`: for a shown-only motion (`anumaan`), fit only the stretch the lines speak of. A whole time-lapse (2.1c)
   is wrong where the line is about the start ("chalne lagti hai").
3. `manch.py` cards from a fact's `kya` are the line said again. They wrap to 2-4 rows and cover a mover's label.
   Write the working only, and never a result a later line derives.
4. `chhaya_film`: give an arrow and its words their own ids. Start a velocity arrow at its thing, along its motion,
   not from the map's "Velocity ka teer" point to the road's end.
5. `picture_parts` / `chhaya_film`: a part refused as a speck goes into the part that contains it (an inside point),
   so the shot keeps its plate.
6. A cut part is named by what it is, not by the line's plural cheez ("Do gaadiyan" on one car).
