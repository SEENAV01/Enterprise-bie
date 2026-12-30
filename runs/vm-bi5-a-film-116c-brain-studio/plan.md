# h11-6c · THE ELECTRON TRANSPORT · plan (step 1)

Shots: S1 (lines 1-10) and S3 (lines 12-21) are the chain's world "Dhaara: PS I ki khaali jagah". They stand on the
game's own picture `pictures/dhaara-1.png` (bie/brain/dhaara_shot.py), so no picture is asked for them. S2 (line 11,
the roller coaster) gets the one picture asked: `roller-coaster`, Tareeka 4 (a museum diorama model, because it is an
analogy), seen exactly from the side so the heights read true. Its heights follow the Z: a low start, the first peak,
the long first drop (the chain), a dip a little above the start, a second lift with its motor chain up to a peak
clearly higher than the first, then down to a raised station (NADP⁺) that is lower than both peaks. The blue car
(the electron) waits in the dip at the foot of the second chain, where line 11's route starts. Nothing stands in front
of the car or the chain.

## Lines the chhaya gets wrong (fixes.json)

- **6, 8, 10: the redox scale's height is shown in a world that has no scale.** The chain's world is the membrane
  seen from the side. In its picture the two acceptors sit at about the same height on the stroma face (dhaara-1:
  both near y 41-43). If "oonchi jagah" or "sabse upar" is shown with no scale, the learner reads it as a place in
  the membrane. That is a science fault: the height is energy, not position. Fix: a Redox patti stands beside the
  membrane (more negative at the top). Each acceptor gets its own mark on it, joined to the acceptor by a thin line,
  and PS I's acceptor's mark is higher. Line 8's electron stays on its acceptor, not on the patti.
- **10: "doosra dhakka" lit the acceptor.** The push is the 700 nm light at P700 lifting the electron, not the
  acceptor. Also, PS II's electron has stood mid-chain since line 2, and line 15 halts it there, so line 10 cannot
  place it "kadi ke sire par".
- **12: P700's electron jumps up again.** It already went to the second acceptor on line 5, and P700 has nothing
  left to give. "Chala gaya" is the electron that has already left: it glows where it is now, with a dashed line back
  to P700.
- **16: raasta "kadi → P700".** This lands the electron in P700 on the answer line. Line 17 then carries it to PS I
  again and line 18 seats it. One electron would arrive three times, and the filling would happen before line 18 says
  it. Fix: no trip; the halted electron glows, an arrow points to P700, and a ✓ shows on "sahi socha".
- **17: the trip starts at the chain's beginning.** The electron waits at "kadi ka beech" (lines 2, 15), so line 17
  starts there.

## For the review and BIE's code

- **Fixes may not reach the chain shot.** `dhaara.json` (the chain's "pal" for each line) was made at the start of
  the job from the writer's soch, before this plan. `dhaara_shot.apply` plays S1 and S3 from it, so the fixes above
  may not reach those shots. The review should check lines 6-8, 10, 12, 16 and 17 in the frames.
- **What the chain's world cannot show.** For line 8, `baaki` already reports that the Redox patti is not in the
  chain's world. Lines 6 and 7 ("oonchi jagah", "sabse upar") are in the same position. BIE needs a scale beside a
  chain's world, or these lines go back to their own picture.
- **The PS II beam is the wrong colour.** In the game's picture the beam on PS II is yellow. The book says 680 nm is
  red light too. This is not a line of this film; it is noted for the picture's next drawing.
- **The membrane's order is not drawn here.** It (banavat, Figure 11.7) is not drawn in any picture of this plan:
  the membrane shots use the game's picture.
- **Step 2 (maps): the car may not climb the lift.** The drawn roller coaster is right: the second peak (y 20) is
  well above the first (y 45), the dip (y 78) is a little above the start (y 80), and the station (y 64) is below
  both peaks. The car and the chain are clear, with nothing in front of them. The room flags (left, right, bottom)
  only stop the camera from leaning in, which line 11 does not need: it compares two heights in one view.
  Watch line 11 in the review. Because of `ON_WHEELS`, chhaya_film keeps a "gaadi" at its own height, so the car
  would slide flat instead of climbing the lift. Also, PART_GOES picks "Motor chain" (named before "chale") as the
  part that goes, with the car pushing it. The act should be: the car `go` toward the second peak (about [71, 16]),
  and the chain staying on its track. Fix this in film.json if the frames show it. For BIE's code: a vehicle on a
  slope (a lift, a hill) has to follow its track, not keep its height.
- **Lines 7 and 8 can seem to contradict each other.** Line 7 says "greater redox potential" (the book's words) and
  line 8 says "sabse zyada negative". They agree only if the patti's top is marked negative, as the line 6 fix does.
