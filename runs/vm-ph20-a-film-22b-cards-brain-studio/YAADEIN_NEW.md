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

## Job ph20-a (karo, the fixed form), 26 December 2026

- **Tie the ratio dot to the bar (jod), and the honest numbers decide what can be seen.** With
  Δx/Δt = 3.84 + 0.02 Δt², a dot tied to a Δt below about 0.2 sits on the 3.84 mark at any number-line zoom a label can
  read (Δt 0.1 → 3.8402, 1.5 units away on 3.839–3.849; Δt 0.01 → 3.840002, touching), and its label rounds to "3.84".
  So the dot stops at Δt 0.5 (3.845) on 3.80–3.95 and at 0.2 (3.8408) after the zoom, and it is hidden (dikhe 0) while
  the bar alone goes to 0.01 and 0.0001 (L25–L28). Line 28's "bindu behad paas" cannot be shown honestly with these
  cards; a number line whose zoom follows Δt² (or a label with more places) would be needed.
- **A painted bar stays painted.** On the road picture the drawn green Δt bar (3–5 s) cannot shrink or leave, so the
  click dots are cards on a card time line laid exactly over the painted one (se 3, tak 5, chaudai 33 at the map's
  3 s and 5 s), and the new gap is written by the clicks. A fade or hide verb for a cut part is missing in karo.
- **Two clicks are one truth:** Doosri click = 8 − Pehli click (jod), and the average card's Δx and Δt are tied to both
  clicks, so one badlo moves both dots and works the average out live (3.92 → 3.8408).
- **A person's map point is the face, so likho par a person writes on the face** (non-card worlds put words 7 % above
  the point). Name tags as cards (naap.dabba) beside the head were used for Zeno, Newton and Leibniz.
- **sawaal in karo never leaves the board** (no answer closes it), so Zeno's question is a word card instead.

### The review of ph20-a (step 3)

- **A line ending in "?" is put on the screen by BIE itself** (studio_film's ask card and a "?" on the named part).
  A word card with the same question says it twice: never card a question line.
- **A part that acts is labelled when any word of its name is in the line, as a substring** ("soch" in "sochte"), and
  `act_times` overwrites the form's `named: false`. A picture shown again (`same_as`) keeps that label in later shots.
  Plan the space round an acting part's name, or give the part a name the line cannot hit; BIE should match whole
  words and let the form say `named: false`.
- **A painted bar under card numbers contradicts them.** When cards carry a quantity (the clicks, the gap), fade the
  painted one in every shot of that picture (`leave` toward its own centre, with placed.json's box): it still flashes
  at the start of a returning shot.
- **chhaya_film writes its own chalk numbers for a map's "3 s / 4 s / 5 s"** (sketches `ank3..5`) even when a card time
  line carries its own: the digits doubled. Code should skip them when the world has a number-line card.
- **A badlo's ms is 450 × the line's length; a change started on a late word ends after its line** (L20 at 0.032 s, L30 at
  0.2051 s). Start the change on an early word, or give it a shorter ms, so it ends on the number the line means.
- **A card number under the line (`ank_neeche`)** keeps a moving dot's value clear of a mark at the same place.
- **film_check does not count a card change (`badlo`) as something new on the picture** (L21, L25): a check gap for BIE.
- **naap.patti prints four decimals**: below 0.00005 its label would read "Δt = 0 s". Δt 0.0001 is the least it can show.
