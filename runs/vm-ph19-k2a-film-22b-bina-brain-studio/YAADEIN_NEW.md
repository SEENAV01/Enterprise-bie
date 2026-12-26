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

# YAADEIN_NEW: job ph19-k2a-film-22b-bina, 2.2b again (the code's form, reviewed from its frames), 26 December 2026

- **film_check runs in this session:** `cd /var/lib/bie/repo` as its own command, then the step's command exactly
  (its `tools/film_check.py` is relative, so from the work folder it fails with "can't open file"). Other shell
  commands are refused; read and edit files with the file tools.
- **A manch scene with no checked facts teaches only in its corner graph.** S2's 12 lines had loop and secants (the
  ph19b fixes are in code now) but `facts: []`, so no card, Δx or number came on the stage, and the 390 px graph's
  13 px labels cannot be read on a phone. The form fills it from the chhaya: `cards` (line, text, until), a `span` mark
  for Δx on the number line, `graph.big` on the lines about an average or a tangent, `table.rows` (cells Δt, t₁, t₂,
  x₁, x₂, Δx, Δx/Δt, worked from the model by hand). BIE should take the model's own Table 2.1 facts (2.2-k11) for a
  scene whose dekhna names those numbers, and make the graph big on such lines itself.
- **Two marks on one line are both "strong" and print their labels over each other** (L9's two secants). One mark a
  line, or BIE stacks the labels. The graph prints two decimals, so 3.8408 reads "3.84", the instantaneous value.
- **A shrinking bar, until BIE has a shrink act:** cut the picture's bar as a part, `leave` toward its own centre
  (it fades in place, and a `leave` gets a plate), and draw the bar's new length as four stacked `line` sketches
  (style `red` for the 0.55 width, `colour` the bar's green), each step on its word with its label, the last faded by
  `unsketch`. Draw a same-size sketch bar on "" first when the part fades before the line's word. On a shot that is
  `same_as` an earlier one the part is whole again, and on a non-aside shot its act needs a line that names it (a part
  named "Δt" is named by any line that writes Δt, through the token "t").
- **`names` with a polygon draw a gold outline** (the sky and wall of L16, Leibniz's face on L19): on people it reads
  as a halo. Name a person with a pin on the body; drop the polygon names.
- **Big words sit on the screen, pins and sketches on the picture:** with the camera following a move, a word placed
  over a picture point drifts off it. Put a big word close above its thing at a 1.0–1.2 camera.
- **A number line's scale decides which values can be shown apart.** At 3.82–3.94 (0.01 per 6 %), 3.8408, 3.8402 and
  3.84 are the same tick; only Δt ≥ 0.5 s gives a dot you can see apart. Ask the picture's scale from the values the
  lines name, or show the fine steps in a table or a counter (`words` count with parts).
- **Every `go` plays the rolling-ball sound** (the thought cloud, Zeno's arrow): BIE should roll only a round part.
- **Science of a pointer:** code drew L31's velocity arrow upward from the arrow; a velocity arrow starts at the thing
  and points along its motion. Check every arrow's direction against the motion it names.
- **What code still lacks here (needs list):** a roadside camera with a flash on the manch (L2), a shrink act for a
  part, a part that starts gone on a `same_as` shot, act timing by an `on` word, the ask card clear of the small graph.
