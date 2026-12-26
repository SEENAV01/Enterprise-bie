# h2-2d · Instantaneous velocity and speed · plan (step 1)

## Lines the chhaya gets wrong (all in fixes.json)

- **6** (Sadak aur graph): the car sits under the leti t axis and the world links it to the graph with a khadi lakeer.
  The car's place is x, and x is read on the khadi axis. A road under the t axis makes place look like time, the same
  wrong idea line 7 breaks. Fix: the road stands upright beside the x axis (top view), the car going up from O.
  - Picture `sadak-graph` is drawn this way: the same graph as `graph`, at the same place on the screen.
- **8** (manch): "uski jagah se khadi lakeer upar curve ke bindu tak" makes the same mistake. The manch draws its own
  line, so this fix is for the writer's record. The world "Sadak aur graph" (cheezon_ki_jagah, "khadi lakeer") carries
  the same mistake.
- **21**: the route takes both ends all the way to P. That makes Δt = 0 on the camera line, while line 22 still makes Δt
  smaller and the limit comes only in lines 23-24. Fix: the clicks coming closer show the step just made (P₁→Q₁,
  P₂→Q₂), not P. The moving things are "P₁ aur P₂", not P.
- **23**: cheezein has no Q₁/Q₂. Without them, code sends the road's last stop, P itself, down the curve, and P is
  fixed. Fix: "Q₁ aur Q₂" added.
- **24**: "chord P ke gird ghoom kar" is wrong geometry. The symmetric chord never passes through P before the limit:
  P₁P₂ passes 0.96 m above P, Q₁Q₂ 0.24 m above. It slides down onto P and gets a little less steep (3.92 → 3.86 →
  3.84 m s⁻¹). The vastu "Chord" (hilte_hisse "rekha P ke gird ghoomti") needs the same fix by the writer.
- **26**: one picture cannot turn a round Earth seen from space into flat ground under the feet with a camera move.
  Fix: the next state, picture `zameen` (the same man on flat ground, a straight horizon).
- **28**: the camera leans in only up to about 1.3, which does not flatten the bend. Fix: the next state,
  `graph-paas`, a view about 12 times closer around P. In it the curve lies on the tangent, and P and the tangent sit
  at the same screen points as in `graph`.

## Not fixable in the chhaya: needs for BIE and notes for the review

- **The graph world is a drawn picture, but its lines ask for a live graph.** The lines want axes that draw themselves,
  numbers on the ticks (line 2: 0-20 m, line 3: 2-6 s), points that appear, dashed chords whose ends slide along the
  curve, a chord that settles onto the tangent, and many chords merging into one thick line (line 32). PH-1 and PH-6
  want this graph drawn by code from the model. The manch's x-t graph already draws a dashed chord and a solid tangent
  from keph102_2_2. The need: lines 1-5 and 10-33 on that graph, big. Until then `graph` is the whole book figure as
  BIE's own drawing, walked part by part (S-10): chords dashed amber, tangent solid purple (PH-6).
- **Review:** `graph-paas` has no P₁ or P₂. Put line 31 (the tikona between P₁ and P₂) back on the whole graph with
  `to_step` 0. Lines 29-30 stay on the close-up, where the tangent ✓ and the dashed chord ✕ are both in view.
- **Maps (step 2):**
  - P and the chords are painted where several lines cross. Do not cut them as parts (the fill would erase the
    crossing lines); shine or ring them instead.
  - The graph has no people; give none.
  - The world's states are `graph`, `graph-paas` and `dharti`, `zameen`.
- **S3** (lines 7-9) is the manch's. BIE draws its road plate and red car itself, so it gets no picture here.
- **PH-3:** line 6 slides a car cut out of a picture. The road is plain grey with nothing else on it, so the cut and
  the fill stay clean.

## Pictures (6)

| id | shot | what |
|---|---|---|
| graph | S1 (S4, S5, S7 same_as) | Fig. 2.1 as BIE's figure: axes, ticks, grid, x = 0.08 t³ in blue, P black, P₁ P₂ Q₁ Q₂ amber, chords dashed amber, tangent solid purple |
| graph-paas | state of S7 | about 12 times closer around P: the curve on the tangent, one dashed chord above |
| sadak-graph | S2 | the same graph, with an upright top-view road and a red car beside the x axis |
| dharti | S6 | the whole Earth from space, one man standing on top (larger than true scale) |
| zameen | state of S6 | the same man on a flat plain, a straight horizon |
| raaste | S8 | a museum-model fork of two paths, a blank card on the graph path, a graph board and an empty table board |

Coordinates used throughout: t = 2 s at x 18, 17 % of the width per second; x = 0 m at y 70, 3 % of the height per
metre. So P (4 s, 5.12 m) is at 52, 54.6; P₁ at 35, 63.5; P₂ at 69, 40; Q₁ at 43.5, 59.7; Q₂ at 60.5, 48.1. The tangent
(slope 3.84 m s⁻¹) runs from T₁ 36.7, 65 to T₂ 67.3, 44.3.
