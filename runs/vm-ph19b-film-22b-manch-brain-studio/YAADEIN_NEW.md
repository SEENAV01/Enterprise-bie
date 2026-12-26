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
