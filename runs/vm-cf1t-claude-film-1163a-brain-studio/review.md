# Review · 11.6.3a film, first build (Claude, step 3)

How I watched: frames of every line from `frames/`, plus `watch.json` and `build-report.json`. **The recording lagged behind
the watcher's clock** (about 1.5 s late at line 3, 8 s at line 11, around 30 s by the end), so I matched each frame to its
line by the subtitle it shows, not by its file name. Because of the lag **lines 45–48 (shot M, the standing membrane, and N,
the chloroplast) never show up in any frame**; I checked them against the pictures and fixed what the earlier shots taught,
but they still have to be watched in the next build. BIE's own checks: 0 problems, 8 of 8 parts cut, every flip pair
smooth (no cuts). Watcher: names outside the frame on lines 3, 4, 41, 42, 43; the screen still for 3.8 s on lines 24 and 31.

The one thing that runs through everything: **the player leans in about 1.2–1.3x toward each line's points**, even on lines
where I wrote zoom 1.0. Anything placed near the edge (x below 13 or above 87, y below 13 or above 85) slips out of the
frame or under the subtitle. Most of the fixes below pull points in toward the middle.

## S1 · Thylakoid membrane (lines 1–10)

- L1: the light falls on PS II and PS I on "roshni" ✓. Because of the lean the ATP synthase is half out of the frame at the
  right edge; it comes back in on L3. No change.
- L2: the electron starts at water and moves through PS II → b6f → PS I → reductase ✓, but it reaches NADP⁺ only after the
  line ends (ms 5000 starting on "electron" is longer than the line). **Fix:** ms 3800. The "paani" pin goes outside the frame
  on L3/L4 (watcher). **Fix:** paani (17,82) → (22,78), still in the lumen under PS II.
- L3: NADPH and ATP come out, but the kit molecules are huge (NADPH covers PS I) and ATP flies to the top-right corner and is
  half cut off. **Fix:** NADPH size 0.6, ATP size 0.8; ATP leaves the head up and to the LEFT (82,26)→(74,14), into open stroma.
- L4: the electron's round trip (P 700 → Fd → b6f → PC → P 700) reads well ✓; the "Gol raasta" card is fine; the same ATP
  fault. **Fix:** as on L3.
- L5: ADP appears, the red line and ✕ come on "nahi" ✓, but ADP is huge and sits on the ATP synthase head, and the red
  line runs diagonally across PS I like a link. **Fix:** ADP size 0.9 in the open stroma above the gap between b6f and PS I
  (47,28); the red line goes straight up from the electron's road in the membrane (47,52) to just under ADP (47,34), ✕ on
  it: the road below, ADP above, a clear gap.
- L6: "ATP ka banna" splits into "Kis jagah?" / "Kis tareeke se?" ✓, but at y 18 the right half covers ADP and the words
  **stay on screen through L7–L10**, covering the question card and the wrong idea. **Fix:** words in the empty lumen
  (40,76); on L7 both halves go (`gone`), and the board keeps the question.
- L7: the camera stays wide (the question card wins the camera); Pi and ADP sit under the question card at the top. **Fix:**
  ADP lower (above); Pi comes in from the left (30,20)→(41,26) and stops short; the "?" goes beside them at (53,34),
  below the card.
- L8: card ✓.
- L9: the staircase, the electron stepping down, then the pale arrow and the sparks toward ADP happen in that order ✓.
  **Fix:** staircase and path moved so they end next to ADP's new place (34,24); arrow and sparks (36,25)→(44,28).
- L10: card ✓; the arrow shatters (seen as gone in the next frames) ✓.

## A, B, A2 · the old belief and the search (lines 11–13)

- L11: the thought cloud with "e⁻ → ADP" over the scientists, the card, small nods ✓. The cloud is very flat. **Fix:** a
  little taller (62,1)–(97,18).
- L12: the dive into the lab model, the years count 1950→1960 at top right, the magnifier searching, e⁻ and the "?" ghost ✓.
  The chalk e⁻ / ADP letters are small (BIE has no size for sketch text: on the needs list).
- L13: heads lower, then the bubble "Kuch nahi mila..." at the older man's mouth, inside the frame ✓. During the change in
  from B the woman looks see-through for a moment (the crossfade) — acceptable.

## C, D · Mitchell (lines 14–16)

- L14: card ✓; the face moves smoothly, no melting ✓. The card sits over his hair (the lean); acceptable.
- L15: **the bubble "Aisa koi molecule hai hi nahi!" runs off the right edge of the frame.** **Fix:** shorter words "Koi
  molecule hai hi nahi!" (bubble and voice), bubble centre pulled in to (70,16); the ghost molecule at (82,40).
- L16: the dive from his head into the membrane model is good ✓. ATP (size 1.6) pops out over the head and over the card
  while the dive is still on. **Fix:** ATP size 0.8, it leaves the head to the right (74,26)→(84,20).

## E, F, G · doubt, proof, Nobel (lines 17–19)

- L17: the front pair turn their heads toward each other, no melting ✓; "Nahi!" ✓; "Molecule to hoga!" sits on top of
  the card, and the motion lines float in empty space between two heads. **Fix:** "Molecule to hoga!" from the
  back-row man with glasses (mouth 63,41 → bubble 78,10, voice man); motion lines beside the front woman's turning head (44,58).
- L18: the dark box glows, ✓ and chime ✓. The ✓ is small (the size of sketch text: needs list).
- L19: the medal, the smile, "Bravo! Badhaai ho!" inside the frame ✓; **the year count 1961→1978 sits on the presenter's
  head**. **Fix:** count at top right (88,10), on the dark curtain.

## H1, H2 · the name (lines 20–26)

- L20: CHEMIOSMOTIC HYPOTHESIS at y 86 **sits on the subtitle band**. **Fix:** y 76.
- L21: card ✓.
- L22: the word splits ✓.
- L23–L24: **I showed CHEMI and OSMOTIC again before flying them, so each word appears twice** ("CHEMI CHEMI", a second
  OSMOTIC at the right), and by L25 the joined CHEMIOSMOTIC lies on top of a leftover CHEMI. **Fix:** no new `show`; L23 only
  flies the split's CHEMI to the head (64,12), L24 only flies OSMOTIC onto the membrane. The H⁺ do cross through the ring and
  leave on the stroma side ✓ (right science); L24 was still for 3.8 s, so H⁺ count 4, ms 3000.
- L25: H⁺ cross, ATP comes out ✓, but ATP runs off the top-right corner. **Fix:** as L16.
- L26: **the H⁺ I sent in sits low, half under the subtitle, and stays during the dive, as a big white "+" ball drawn
  over the hydrogen atom** (a copy over the next picture). **Fix:** no H⁺ move on L26; the camera turns toward the lumen
  (55,74, 1.6) and the dive into the atom starts there (I.dive 55,74).

## I · the hydrogen atom (lines 27–28)

- L27: the electron leaves, the proton stays the same ball ✓ (the v2 fault does not come back). **BIE fault:** the
  electron's name stays behind on the empty spot after the electron has left (on the needs list: a part that leaves takes
  its name with it).
- L28: H⁺, the gold name "proton", the "+" and the card all bunch up at the top of the proton. **Fix:** H⁺ pin on the
  sphere's upper left (44,42), "+" at its upper right (60,38), zoom 1.0.

## J · the room (lines 29–34)

- L29–L33: the incense smokes, the grains spread from the corner, thick near it and thin far away, and reach the woman;
  her head lifts a little, with no melting ✓. L31 is still for its first 3.8 s (watcher). **Fix:** L31's camera turns toward
  the incense corner (30,50, 1.1), so the shot comes alive from the first word. The grains look like white sparkles: Navin
  asked for a soft haze (2 Dec), but BIE's effect list has no `haze` yet (needs list).
- L34: DIFFUSION at y 86 **sits on the subtitle band**. **Fix:** y 76.

## K · the slope (lines 35–37)

- L35: the camera leans hard toward the ball: **"zyada" is out of the frame and "kam" sits on the bottom-left edge.**
  **Fix:** kam (32,90) on the grass beside the ball, zyada (80,34) on the slope, arrow (34,76)→(78,38).
- L36: the ball rolls up a little and rolls back ✓; the "?" from L35 stays on screen. **Fix:** fade it on "nahi" too.
- L37: **the hands and the ball are pushed up, but a copy of the hands stays behind at the foot of the slope, and the
  moving hands carry a hard-edged rectangle of sky** (the cut took the whole box). This is the fault of 22:01 again (the
  plate under a part that only goes along with a push). **Fix in my hands:** the hands' inside/outside points are placed on
  both forearms and on the sky gap between them, with the ball as an outside point, so SAM cuts the arms and not the box;
  `fill_from` [0, -28] copies clean sky from above to cover the place the hands leave. **For BIE (needs list):** a
  `with_part` that goes along with a push needs its own plate, like the pushed part.

## L · the dam (lines 38–44)

- L38–L40: names ✓, the height measure ✓.
- L41: the water flows down through the pipe and out into the river ✓, but **the turbine looks doubled while it spins**
  (part of the red casing was cut with the wheel, so a second set of blades shows). **Fix:** tighter points on the wheel only
  (centre and blades inside; red casing, axle and bearing outside), smaller box. Watcher: "neeche paani" and "ooncha paani"
  go outside on L41–L43 (the camera follows the water). **Fix:** ooncha paani (16,40), neeche paani (80,88), and the
  water's path ends next to it (78,87). The gold measure from L40 stays through L41–L42. **Fix:** it fades at the start of L41
  (it comes back on L43).
- L42: the pump wheel and meter look right; the up-flow could not be seen clearly in the lagging frames — check in the next build.
- L43: GRADIENT at (16,90) touches the subtitle. **Fix:** (18,78).
- L44: card ✓.

## M, N (lines 45–48): not in any frame

- Moved, from what the other shots taught: PROTON GRADIENT (22,94) was on the subtitle band → (24,16); "chloroplast" pin
  (50,89) on the subtitle band → (52,78) on the stroma floor; the "?" (92,10) → (84,14). To check next build: the turned
  membrane, the dam inset in the top-right corner, H⁺ crowding on the left and few on the right, and the zoom-out into the
  chloroplast.

## Needs list for BIE (from this review)

1. A part that `leave`s takes its name with it (L27).
2. A `with_part` (hands going along with a push) gets its own plate, like the pushed part (L37; the 22:01 fix covers only
   the pushed part).
3. The watcher's frames drift behind the film on a slow machine (≈30 s by the end); frames should be named by the player's
   own clock (or the subtitle), so lines 45–48 are not lost.
4. A `haze` effect in `EFFECTS` (Navin's 2 Dec note on white sparkles); a size for sketch text (✓, e⁻, ADP read too small).
5. The camera lean ignores `zoom 1.0`; either honour it or tell the planner how far it leans, so edges can be planned.
