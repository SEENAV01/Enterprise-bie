# YAADEIN_NEW: job ph19b, 2.2b (instantaneous velocity), 26 December 2026

- **A manch scene with an anchor loses its replay.** `manch.apply` sets `loop` only when the scene has no anchor;
  2.2's car moves only 0–6 s (x = 0.08 t³). The t_par anchor at line 3 then let the story clock run on in real time
  past 6 s, and the car stood at "0 m/s" for ten lines about a moving car. For a motion much shorter than its lines,
  BIE should loop between anchors (or clamp the clock inside the model's span), never run past it. In the review:
  remove the anchors, set `loop`, and give one fixed camera over the whole stretch.
- **`manch.road_lanes` can take a hazy sky band as the road.** On plate-sadak the "widest grey band" was the pale haze
  above the field (y ≈ 0.52), not the asphalt (0.65–0.69). The car drove on the far edge of the field, and the real
  road lay under the subtitle. Code fix wanted: require asphalt darkness and the band below the horizon, or use the
  near edge the plate's prompt states (66 %).
- **The model's facts on another script point give the manch nothing.** keph102_2_2's Table 2.1 facts are keyed to
  2.2-k11, and the film was 2.2-k4, so no card, chord or table came. The form can carry them by hand
  (`marks.graph.marks`: point, span, secant, tangent by line; `marks.table.rows` as [Δt, t₁, t₂, x₁, x₂, Δx, Δx/Δt];
  `cards` with `until`). BIE should match a drishya's facts by what they compute (ausat_v on the scene's mover), not
  only by `kahan`.
- **An abstract diagram must not be a `cutaway`:** a cutaway that is not an aside gets the living wave, and a number
  line wobbles. Use `photo` for flat diagrams.
- **A cut part cannot shrink:** a Δt bar that sikudti needs a shrink act (scale along one axis about one end, and
  stay). Until then: fade the part (`leave` toward its own centre) and draw green `measure` sketches. A shot that
  comes back (`same_as`) redraws the part whole, so it flashes before it fades.
- **With no thing to carry it, a raasta with no carrier moves whatever is cut** (the cloud pushed by the photo, the
  Δt bar sent to its own middle). Read the form's acts against the chhaya before the build; plan.md had warned about
  the missing "Click ka nishaan".
- **The corner mark reads "dhai hazaar saal pehle" and "350 saal pehle" as spans.** `studio_film.time_mark` should
  skip a span followed by "pehle" or "baad" (a date, not a duration). Until then, set `real_time` to the date itself.
- **This session could not run film_check** (Bash refused in don't-ask mode). The VM's permissions for the film
  review should allow `tools/film_check.py` in the form the step gives.

# YAADEIN_NEW: job ph21-a, 2.2b with BIE's thing cards (karo), 26 December 2026

- **The cards work on real lines.** A bar that shrinks, a dot that moves and a fraction worked out again every frame,
  tied by `jod` to the model (x = 0.08 t³: dot = 3.84 + 0.02 Δt², Δx = 3.84 Δt + 0.02 Δt³): L20–L30 showed what the
  painted picture of job ph19b could not. Tie everything that belongs together; it was never wrong on the way.
- **A road picture carrying code's scale must be `whole`.** One glow act on the cloud leaned the camera and put the
  clicks and the bar under the subtitle (L14). BIE fix: a world with `vastu` things on its drawn picture (tasveer "")
  is whole, as the code-ground worlds already are.
- **A `chamke` ring is 4 wide whatever it rings.** On a face it is a gold circle over the face (L16, L19: give a name
  pin beside the person instead); beside a dot it circles the dot and the limit mark together and says "touching"
  (L23, L24, L28); round a thin bar it cuts the bar's own label. BIE fix: chamke on a person is a name pin; a ring's size
  comes from the thing (a card's box), never wider than the gap to its neighbour.
- **"Never touches" needs 4 units on screen, not 2.** A dot's glow is 2.1 wide; at 1.9 units from the mark it reads as
  on it. Check offset ÷ range × chaudai ≥ 4 on every line the dot is near a limit, and zoom or stop the steps there.
- **A zoom over many decades keeps its step.** se and tak go nearly linear around 3.84 while kadam goes by its log, so
  mid-zoom the number line drew a comb of 60 ticks (L30). Change only se and tak when the range jumps by decades.
- **A mark outlives its thing.** The ✕ stayed alone after the 0/0 card faded (L29), and "Δx = 0" stayed after the clicks
  went back to Δt = 2 s (L15). BIE fix: a ✕ or a label on a thing fades with it (unsketch on the word its thing hides).
- **The manch's read box rounds Δx/Δt to two decimals** (`studio_player.html`, `toFixed(2)`): Δt = 0.2 s reads 3.84 m/s,
  the limit itself (L9, L11), where the script and the cards say 3.8408. BIE fix: four decimals for a chord's
  average (as the cards' `{x|~4}`), so "comes close" is not shown as "arrives". The looping car's own label (0.8 m/s
  at t = 1.9 s) beside "t = 4 s, v = 3.84 m/s" (L13) is a second, smaller fault there.
- **karo's check counts `likho` as a second verb** inside `teer` and `naap` (`karo_problems`: `verbs = [v for v in e if
  v in KARO_VERBS]`), so an arrow with its words is refused though the form offers it. BIE fix: likho beside teer/naap
  is its words, not a verb.
- **film_check runs in this session now; other commands are still refused.**
