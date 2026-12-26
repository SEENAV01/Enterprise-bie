# h2-1d · review (step 3)

Frames of all 25 lines were seen, every half second where things move.

## The blocker: on the manch the two lanes are one (BIE code, not fixable in the form)

The built page gives `tracks: {"near": 0.4941, "far": 0.4952}` with `laid_far: true` in all three manch shots, so both
trains stand on the same line.
- **Cause.** `manch.lay_tracks` laid the far track from the plate's one track (`add_track`), then looked for tracks again
  and found only the laid one. Its fallback then used that laid track as `near` as well, and set `far` to the laid band.
  `spread_tracks` returns early when the gap is negative, so nothing separated them.
- **Lines 1-9.** The yellow train is hidden behind the red one the whole time. "Bagal ki patri par doosri train", "peeche
  khisakti" (4), "20 km aur peeche" (5) and "peeche ja rahi" (9) cannot be seen.
- **Lines 10-15.** The opposite train runs on the red train's own rails and meets it head-on (line 14's frames). That is a
  wrong and alarming picture just before the collision lines.
- **Lines 16-18.** The local pulls away on the standing train's own rails, not on the next track.

Fix in BIE, with a test on this plate:
- after `add_track`, keep the original `near` as the first track and the laid band as the second, with no second search;
- `stage` refuses `near - far < need` (spread or lay again).

Then build again. This film does not go to Navin before that.

## Line by line: what was wrong and what I changed (film.json, placed.json, maps.json)

| Line | Seen in the frames | Changed |
|---|---|---|
| 1 | Both trains start at 0; the yellow one is hidden (blocker) | none |
| 2 | The card was the whole line again, wrapped to three rows, and covered the yellow train's label | card "Dono ek hi disha mein →" (the arrows already carry 100 and 80) |
| 3 | Fine apart from the blocker | none |
| 4 | Blocker: the train that should slide back is not seen | none (code) |
| 5 | Card cut with "…"; the gap line grows correctly | card "Har ghante 20 km aur peeche" |
| 6 | "+ disha" on the line: fine | none |
| 7 | Formula card: fine | none |
| 8 | Card long, cut with "…", covered the label | card "80 − 100 = −20 km/h". The chhaya's small arrow 0 → −20 is not drawn, because the manch's number line is in metres: a gap |
| 9 | Card cut; blocker | card "Minus = peeche ki taraf" |
| 10 | No −80 on screen (PH-7 holds); the question card is up | none |
| 11 | "−80 − 100 = ?" gave away lines 12-13. `manch.json` took its `sutra` from the chhaya before fixes.json was read | card "Aapke hisaab se: ? km/h". BIE: run `manch.on_stage` after `apply_fixes` |
| 12 | Fine | none |
| 13 | Card long and cut. The graph's tangent label says "−22.22 m/s" in a km/h scene | card "−80 − 100 = −180 km/h". BIE: the tangent label should use the scene's unit |
| 14 | Card repeated the label's number (PH-7). Head-on on the same rails (blocker) | card "Minus = aapke peeche ki taraf" |
| 15 | Whoosh on "nikal": fine; blocker | none |
| 16-17 | Same rails (blocker). There is no window, no boy and no "apni train chal padi?" / "sirf yahi dikhta", because the manch has no window, person or bubble (sawaal fails L16, L17) | none (gap for BIE) |
| 18 | The camera kept only the standing train, so the line's answer (one stands, one goes) was not seen. The manch has no platform | camera of line 18 keeps both movers in view |
| 19 | The farmer is lit on "kisaan": fine | none |
| 20 | The ball rolls to the front end: good. The "10 km/h" arrow was a long gold slant from the bench to where the ball ended, which reads as a road, not a velocity | a short green arrow on the ball's start, pointing forward, with "10 km/h (train se)" just above it, on "ludhkao" |
| 21 | **The rail car never moved and the ball vanished.** The ball's cut was refused as a speck (0.04 % of the picture), the shot got no plate, and the act on the ball did nothing. One gold slant arrow and the formula sat over the cutaway, on top of the boy | ball part removed. The ball is now an inside point of the train's cut, so it rides inside it. The train goes +25 (toward 63.6, 42.1; maps' "patri (daayein)" the same). In the sky: green 100 for the train, then sky-blue 10 for the ball head-to-tail ("gend: 10"), then a gold 110 above with "100 + 10 = 110 km/h", on "hisaab", "gend" and "110". The stale "Gend" pin at the ball's first place is removed |
| 22 | The blue car comes up beside the grey one: good. The arrow ran on a slant across the centre line | the arrow runs along the blue car's own lane (27 → 49), its words below the road, on "paas" |
| 23 | The light touch happens: good. Line 22's arrow and words stayed on | they fade on "Lagbhag"; two equal green arrows ahead of both cars on "raftaar"; a small ring and a pop at the contact on "chhoo" |
| 24 | "kg" floated on empty road and an arrow slanted across the road to nowhere | "takkar ka zor" and a ring at the contact on "zor"; "mass (kg)" at each car with a sparkle on "mass"; the long green arrows fade and short ones appear on "badli", with "velocity kitni jaldi badli" |
| 25 | The camera leaned in and lost the cars; there was no force arrow | whole picture; an arrow from the two cars to the Chapter 4 card on "baat"; a magenta force arrow on the card on "force" |

## Left as it is

- **film_check, S8:** "the photo asks for a 'toy'". The chapter map was drawn as toy cars on a table (my prompt). A new
  picture is not allowed in this step. Next run: real cars, or the map drawn by BIE's code.
- **film_check, S1-S3:** "no picture in pictures.json". These are manch shots with their own plate and movers;
  film_check does not know manch shots (BIE).
- **Still screen** on manch lines 1-2, 6-8, 10-12 and 16-18 (watch.json): the trains do move there, but small against a
  220 m look. Once the lanes are fixed, look at these again.
