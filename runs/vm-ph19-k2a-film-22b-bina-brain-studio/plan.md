# h2-2b (2.2 Instantaneous velocity and speed): plan, step 1

Gati model `keph102_2_2`: gaadi x = 0.08 t³, so v = 0.24 t², and the car only speeds up (v(3 s) = 2.16, v(4 s) = 3.84,
v(5 s) = 6.0 m s⁻¹). The averages around 4 s are 3.84 + 0.08 h² (h = half the gap): always above 3.84, never equal to it.

## Lines the chhaya gets wrong (fixes.json carries the corrections)

- **Line 10** (science): the dekhna says the speedometer needle "jhoolta" (swings) more when the gap is big. This car
  never slows down, so the needle only climbs, one way: a big climb over 3 s → 5 s and a small one over 3.9 s → 4.1 s.
  A swing looks like the speed is going up and down. Also, the Speedometer's world "Gaadi ka dashboard" is not in the
  chhaya's duniya, and the line is on the manch, which leaves out picture actions. So the needle is not shown today
  (a note for the review and the writer).
- **Lines 24 and 30** (science and a world that cannot be drawn as written): the raasta ends at "3.84 ka nishaan", so
  the dot lands on the limit. Line 24's own dekhna says "par use chhue nahi", and line 29 says we never do 0/0. Fixed:
  the road ends at "khaali jagah (aage)", which the picture puts on the number line just short of the 3.84 tick
  (about 3.85). Line 21 already ends there.
- **Line 28** (science): "bindu sunehre nishaan par aa tike" shows the average reaching 3.84, which happens only at
  Δt = 0. That goes against lines 24 and 29. Fixed: the dot comes as close as a hair's width and never touches; a thin
  slit of the Δt bar always stays.
- **Line 19** (a world that cannot be drawn as written): the dekhna asks for the "asli purane chitra" of Newton and
  Leibniz, and the vastu kosh asks for a real portrait of Zeno too. Codex cannot bring in a real portrait, and the skill
  says a made-up face with a name card until Navin settles the open question on real faces. Fixed in line 19's dekhna.
  The vastu kosh entries for Zeno, Newton and Leibniz go back to the writer.

## Notes for BIE's writer (no field can fix these)

- Lines 8, 9, 14, 22 and 27 move "click ke nishaan" (3 s → 4 s; 5 s → 4 s), but there is no click mark in the vastu
  kosh. No road has a thing of its own, so code may move the thought cloud, the photo or the Δt bar instead. The
  sadak picture draws two small click pins at the 3 s and 5 s ticks so step 2 can map them. The writer should add a
  thing "Click ka nishaan".
- Line 11's 3.8408 (the 3.9 s to 4.1 s gap, Δt = 0.2 s) is right for the script, but the gati model has no Δt = 0.2 s
  row (it has 2, 1, 0.5, 0.1 and 0.01 s), so the manch cannot card it from a checked fact.
- Line 17: Zeno's bubble needs Zeno inside "Zeno ka teer", but the world's places do not name him. The picture has him
  in the foreground below the arrow's path.

## Pictures (5; S2 is the manch's own stage, mapped to the sadak picture as its fallback)

- `sadak` (S1, and S3, S8, S10 again; S2's fallback): a real photograph of a straight road seen from the side, with a
  red hatchback and a tripod camera on the near verge, below the road edge. Over it, as clean graphics: two printed
  photos and a grey thought cloud in the sky, and a white time line with five ticks, a green Δt bar and two click pins.
  Nothing stands in front of the road, the car, the photos, the cloud or the bar.
- `zeno-chowk` (S4): Tareeka 1, a grid of four close frames in an ancient Greek square. Only Zeno's head moves a
  little; his face is made up.
- `zeno-teer` (S5, S12 again): a photographic field seen from the side, with a bow (archer at the left edge), the arrow
  in flight against clear sky, and the target at the right. Zeno stands in the foreground below the path, face and
  mouth visible for his bubble.
- `newton-leibniz` (S6): two 1680s studies side by side with a plain dark middle band for "calculus". Made-up faces.
- `limit-patti` (S7, S9, S11 again): a clean navy diagram. The number line runs 3.82 to 3.94 (13 ticks, 3.84 taller)
  with no numbers. Below it is the Δt line with its zero mark and the green bar. The ratio dot and the gold limit mark
  are BIE's own, so they are not drawn.

One look: the car red, Δx orange, Δt green, velocity cyan, the limit gold. No depth (Navin: no 2.5D camera), no states.
