# h2-2a · Instantaneous velocity and speed · step 1 plan

## Lines the chhaya gets wrong (corrected in fixes.json)

- **Line 8** ("ek pal mein na samay beetta hai, na gaadi aage khisakti hai"). Raasta "+20 m → aage → +20 m" makes the car
  move forward and come back on the very words that say it does not move, and the trip back is a reverse displacement
  the line never mentions. In one instant nothing moves. Fix: the raasta is empty; dekhna: the moving car freezes
  where it is, the stopwatch hand stops on one tick, Δt = 0 and Δx = 0, and the question comes from the freeze, with
  no card.
- **Line 31** (science). Badlaav "doori ÷ samay ab displacement ÷ samay" swaps only the top of line 30's sutra, so
  the screen would read "speed = displacement ÷ samay". That is wrong: displacement ÷ time is velocity, and speed
  stays distance ÷ time. Fix: "speed" also becomes "velocity": velocity = displacement ÷ samay.
- **Line 43** (science). "gaadi ek pal par thami" reads and plays as a car that has stopped, which would mean v = 0.
  At that instant the car is moving; only the instant is frozen. Fix: the frame freezes, the cyan v arrow stays on
  the car, the sutra reads 0/0 and v's empty place glows.

## For the review and BIE's writer (notes, not faults)

- S5, S6 and S8 are manch shots, so BIE draws their plate and movers itself. pictures.json covers S1 (S4, S7 and S9
  are the same picture), S2 and S3.
- The manch scene "Bijli ka khamba origin O ..." has no fixed thing (sthir) for the pole. Lines 10, 11 and 21 point
  at the pole and at O. Needs list: the manch's pole, standing at x = 0.
- Lines 36, 37 and 39 went to the manch. The chhaya's worlds "Gaadi ka dashboard" (the needle at 50, then 0, 80 and 30)
  and "Police naka" (the speed gun) are not drawn there. Needs list: a speedometer and a speed gun on the manch.
- Line 2: the Earth is a cut part that spins, so it is drawn from above the North Pole (axis toward the camera, a
  round disc) and evenly lit, because a night side would wrongly turn with it. Seen from above the North Pole the
  Earth turns anticlockwise: the review checks the direction of the spin. The bedroom and the Earth are two parts of
  one picture (the chhaya's "do khaane"), not an inset over the room.
- Line 26: a cut part goes only to the end of its first stretch (+50 m). The review checks that the three trips
  (+30, −20, 0) show through their arrows.
- needs.json lists "Sone ka kamra" as a name in "Door ka maidan". It is not a place in that picture, so it is left out.
- The road picture is asked in the manch plate's own words (a straight two-lane road through North Indian fields, seen
  from the side, about 80 m across, the same small red hatchback). That way S4 → S5 feels like one place.

## Where the names sit (percent of the picture; read the drawn pictures before mapping)

- **Seedhi sadak** (`sadak-ghadi`): khamba (O) 16,59 (the pole's foot) · +20 m 41,63 · +30 m 53,63 · +50 m 78,63 ·
  aage 88,63 · sadak 60,63 · Gaadi 23,63 (where the picture parks it, about +5 m) · Ghadi 13,17 (the dial; a disc part,
  the crown is not part of it) · ghadi ka ek tik 13,9 · samay, pal, s⁻¹ in the sky beside the dial, 21–31 × 8–28 ·
  Sutra, upar sutra ki jagah, speed = doori ÷ samay 50,14 · m s⁻¹, per second, SI unit, m in the upper right sky,
  70–92 × 6–30 · Displacement teer, displacement in the band above the road, 41→78 at y 54 · Velocity teer, velocity,
  kitni tezi from the car's front, 26→38 at y 61 · Path length lakeer, path length, doori, distance in the field strip
  under the road, y 70 · x-axis along the road's near edge, 4→96 at y 67 · Naap patti 16→41 at y 75.
- **Sone ka kamra** (`kamra-dharti`): naak 13,44 · Hawa along the airway naak → phephde · phephde 26,53 ·
  Sota bachcha 32,58 (the chest is the part that rises and falls) · Dharti 81,40 (a disc part).
- **Door ka maidan** (`maidan-train`): Train 41,48 · Naap patti along the train 34→48 just above it, and along the
  track 4→80 below it · paas ki patri 5,73 · door kshitij 82,20.
