# h2-2c · Instantaneous velocity and speed · plan (step 1)

Shots as code makes them: S1 board (1-10), S2 seedhi sadak (11-12), S3 = S1 (13), S4 do raaste (14-17), S5 camera wali
sadak (18), S6 the manch's own stage (19-22: its plate, car and graph are BIE's, so pictures.json asks nothing for it),
S7 pahaadi sadak (23-24), S8 the x-t graph (25-27), S9 sadak aur graph (28), S10 = S8 (29-34). Seven pictures.

## Lines the chhaya gets wrong (corrected in fixes.json)

- **Line 12** (Seedhi sadak): the dekhna moves a "halki parchhaai" of the car, but no such thing is in the world. The car is
  a cut part, so code moves the car itself along "+20 m → aage", and the label "between car and ghost" has no place to sit.
  Corrected: the car itself goes on for 1 second at the same speed, the stopwatch hand turns 1 s, and the measure
  'dx/dt × 1 s' runs from +20 m to aage. The physics is the same (what a rate means: how far in one second at this speed).
- **Line 25** (Position-time graph): "graph ki ek seedhi rekha par tikona". A straight line drawn anywhere on the x-t
  graph is not the car's velocity. Its slope Δx/Δt is the car's average velocity only when it joins two points of the
  car's own curve. Corrected: the triangle sits on a line joining two points of the curve. The picture puts the slope
  triangle under the 3 s-5 s chord, the same triangle line 34 uses.
- **Line 27** (Position-time graph): "ek hi rekha do graph par alag scale se". This world is one graph in one picture, and
  S10 shows it again for 29-34, so a second graph at another scale cannot be drawn. Corrected: on the same graph, a copy
  of the same triangle with the t-scale changed. Its horizontal (green) side is half as long on the paper and stands for
  the same Δt; its vertical (orange) side is the same Δx. The two angles differ but Δx/Δt is the same: "kona ✕,
  Δx/Δt ✓". The badlaav now says "t ka scale badalne se" instead of "khinchne se". The picture keeps its top-left open
  for the copy.

## Checked, right (no change)

- Numbers of lines 30-34 against the book's curve x = 0.08 t³ (Fig. 2.1, Table 2.1): x(3 s) = 2.16 m, x(5 s) = 10.0 m,
  Δx = 7.84 m, Δt = 2 s, slope 3.92 m s⁻¹. The velocity at 4 s is 3.84 m s⁻¹, so line 34's ✕ ("not the velocity at 4 s")
  is true. These numbers are the book's own (not BIE's choice, so PH-5 does not apply), even though line 34's voice does
  not say them.
- Line 24: slope 10 ÷ 100 holds because the 100 m is measured flat (the chhaya puts "100 m aage" on the flat side, not
  along the road). The picture draws the road at a true 1-in-10 slope.
- Line 28: the car goes from aage towards O, so x falls and the line on the graph falls. The picture draws the car facing
  O (driving that way, not reversing) and the falling straight line ending at x = 0 when the car reaches O.

## For BIE's writer (script, not the chhaya)

- Line 9 says "chhota badlaav dx, lagbhag (dx/dt) × dt". The "≈" belongs to finite steps: Δx ≈ (dx/dt) × Δt, while
  dx = (dx/dt) dt holds exactly. The screen follows the voice, so it stays as written. A later script could say "Δx,
  lagbhag (dx/dt) × Δt".
