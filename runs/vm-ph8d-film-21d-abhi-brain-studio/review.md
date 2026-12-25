# h2-1d · review of the built film (frames, watch.json, build-report.json)

## What the frames can and cannot show

- `watch.json`: "the look's page did not move on its clock (twice) ... the frames are not to be trusted for motion"
  (`frozen: true`). After line 3, each line has one or two real frames and then black ones. Each line's first frame
  shows the end of the shot before it, in its transition. So this review can judge where things are placed when each
  shot ends. It **cannot** judge whether any act played. No cut part moves in any frame, not even on line 2, which
  was not frozen. Every motion line (1, 2, 4, 10, 15, 16, 18, 20, 21, 23) has to be watched again in a real playback
  before this film goes to Navin.
- In the transition frames, BIE hides the words (`.skt`) and keeps the strokes. So texts such as "peeche", "0", "−20",
  "100" and "kg" are missing there. Within a shot (lines 2, 3 and 17), texts show. This is not a fault of the form.
- `build-report.json`: 13 of 14 parts were cut. **S8 `yellow_coach` was not cut** ("the cut covers 46% of the
  picture, so it took the background"). So on line 16 nothing moves.

## Line by line

1. Picture right; the trains are where they are drawn. Nothing to change.
2. The arrows sit where the trains end up (100 below the red train, 80 above the yellow). BIE's corner mark "Asli mein:
   100 km per ghanta" appears (see the fault below); here it is true. No change.
3. The eye and the farmer's line of sight are good. The speed lines are placed behind the trains *after* their line-2
   `go`. In the frozen frames they lie on the trains, because the trains never moved. Kept: they are right as soon as
   the go plays. Watch it again.
4. The window picture is right and the "peeche" arrow is at the top in the sky. No change.
5. The clock, the measure 46 → 69 and the "peeche" arrow are all where planned. No change.
6-9. The number line, "+" arrow, −20 arrow, the formula and the lines joining it to the trains are good. **Fault:** the
   two joining lines (line 7) run under the line-8 formula's plate. **Change:** they fade on "Yahan" (line 8).
   BIE's mark on 8 and 9 says "Asli mein: 20 km per ghanta" (fault below).
10. **Fault:** BIE puts this question on a card at the top (y 3-10) with its own "?". My "sawaal" icon at y 11 sat
   under the card and doubled it. The board "Ulti disha se aaye to velocity?" then stayed in the bottom-right corner to
   the end of the film (it is in the frame of line 25) and sat over the road picture's "Takkar ka zor". **Change:**
   the icon and the board are removed, and the "−80" arrow moves to y 15, clear of the card.
11. **Fault:** the question card covers y 3-10, where the formula "−80 − 100 = ?" stood (y 9). BIE also adds its own
   "?" and small clock to a think question, and my clock icon doubled it. **Change:** the formula moves to y 17, and
   my clock and tick are removed.
12. The rule formula (gold) was at y 21. With the line-11 formula now at y 17 they would overlap. **Change:** moved to
   x 72, y 27, clear of the "−80" arrow (x 26-46, y 29) and the pantographs (y 33).
13. The answer formula, the −80 arrow and the −180 arrow on the strip are good. **Fault:** BIE's mark says "Asli mein: 80
   km per ghanta" beside "−180 km/h". No change in the form is possible (fault below).
14-15. The window is right; the 180 arrow and speed lines fade on "nikal". The mark on 14 says "180 km per ghanta" as if
   that were the real speed (fault below). No form change.
16. **Fault:** the coach was not cut (46 % of the picture), so the train never starts. **Change:** it is cut as two
   halves at the door's left edge, `coach_front` (x 33-69) and `coach_back` (x 0-33), each about 25 % of the picture.
   `push` on the front half with `with_part` the back half moves them together, 8 % to the left.
17. The window outline, "Sirf yahi dikhta" and the "doori" measure from the boy to the door are good. **Fault:** the
   jolt marks "(( ))" from line 16 stayed on the boy's head through line 17. **Change:** they fade on "Aisa".
18. **Fault:** the camera pulled out from the window where a girl leans out on the *platform* side. That is not the
   boy's window, which faces the yellow train. **Change:** `enter_at` moves to the red roof's far edge next to the
   yellow train (51, 42).
19. **Fault:** the eye mark sat on the farmer's cheek like an earring. **Change:** it moves in front of his face (20,
   60); the line of sight runs from there to the ball.
20. The ball and the 10 km/h arrow are right (the ball moves only in playback). The mark "Asli mein: 10 km per ghanta"
   is not the real (ground) speed (fault below).
21. The arrows 100 and 10 join head-to-tail, with the gold sum and the formula. The ring is at the ball's place after
   the train's `go` (x 45). No change; watch the ring land on the ball.
22-24. The arrows and burst sit where the cars end up after line 23's push and stick. **Fault (weak):** line 24's long
   and short green arrows and the clock had no words. **Change:** "velocity kitni jaldi badli" is added beside them on
   "jaldi".
25. There is no real frame of this shot; its placement is unchanged from step 2.

## A BIE fault no form can fix (for the needs list)

`studio_film.time_mark` / `TIME_SAID` reads "N km per ghanta" (a speed) as a time span. So every line that says a
speed gets the corner mark "Asli mein: N km per ghanta". In this film that is lines 2, 8, 9, 13, 14, 20 and 21. In a
film about relative velocity, lines 8, 9, 14 and 20 label the *relative* speed "asli" (real), and line 13 shows 80
beside −180. That is against the lesson. A `real_time` can only replace the mark with another time span, not remove
it. **Needed:** `TIME_SAID` should not match a rate ("per ghanta", "prati ghanta", "/h", "km/h"), with a test, before
this film is shown. The four motion words that E8 does not know ("bhaag rahi", "bhaagti", "ja rahi", "aa rahi";
`plan.md`) are still open too.
