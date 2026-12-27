## 26 December 2026 · h2-2d (Physics 2.2, instantaneous velocity), job ph19d: a book figure walked on a drawn graph

- **Codex drew the position-time graph upside down twice** (a falling, bending-down curve, the axes under the subtitle).
  It came out right only when the prompt:
  - said that y is measured DOWN from the top edge;
  - said that "the curve RISES, concave up like a ski-jump ramp, its right end far HIGHER than its left";
  - gave each point's height as a share of the axis.

  Even then it moved the axes (the corner at y 78, not 70). Read every point off the ruled copy, never from your own
  prompt.
- **Code's pins on a drawn graph drift and pile up.** `jagah.settle` pushes a name off the drawn lines ("P" 7 % under
  P, "T₁" off the tangent), and each pin stays as a small name for the shot. A later shot of the same picture recalls
  them all, even over a state's close-up. On a figure walked part by part, write each name as a text sketch at its
  exact point, fade it when its job is done, and give it no pin.
- **Do not light a grown area for an abstract name** ("Position-time graph", "T₂"). The eyes grow a blocky staircase
  polygon, and line 27 lit a continent's outline from the globe picture on the man standing on flat ground.
- **Numbers on an axis:** names in the map that start with a number ("2 s" … "6 s" at the ticks) make code write the
  numbers under them (`scale_numbers`, written for the pH strip). It numbers only one axis, and it numbers a state's
  close-up wrongly. Write the other axis's numbers as text sketches.
- **The chords sliding to the tangent can be drawn by hand coordinates over the figure:**
  - amber line sketches for each chord, faded one after another, each lower and less steep, ending on the purple
    tangent;
  - a green measure for Δt that fades and comes back shorter;
  - gold dots moving along the curve with `to`, so each goes once.

  This is a stopgap. PH-1 and PH-6 want BIE's own x-t graph from the gati model (the manch's graph already draws the
  chord dashed and the tangent solid), big, on these lines.
- **Cut parts:**
  - A car cut from a plain road left a white smear; `fill_from` [0, -22] copies clean road from above it.
  - A card on a stand was cut without its stand and left the legs and a dark smear. Where the ground behind is mixed
    (grass and path), a labelled moving dot and an arrow carry the idea without a cut.
- **`real_time` read "har aadhe second" (a tick spacing) as a slowed-down time** and put "Asli mein: aadhe second" on
  the screen. This is a fault in code's real_time rule.
- **This session could not run Bash, so film_check did not run.** The review was checked against `studio_film.problems`
  and `dream_problems` by reading them.

## 27 December 2026 · h2-2d again (job ph24-a): the figure as a world of cards (karo)

- **A walked graph figure is best given to BIE's cards, not a painted picture.** In karo's "duniya" the graph world was
  14 things: `naap.graph`, `naap.vakra` (x = 0.08 t³), the Δt bar (`naap.patti` on the graph, dy below the axis), five
  `naap.bindu` points, three `naap.jeeva` lines (tangent, chord and a grey P₁P₂ shadow) and `naap.tikona`.
  - Gains: the chord slides down onto the tangent by its real slope (3.92 → 3.86 → 3.845 → 3.8402 → 3.84). Δt shrinks
    live, and the zoom of lines 28–29 is the graph's own range (3.8–4.2 s, then 3.96–4.04 s).
  - This needed no state picture, and none of last run's drifting names.
- **Tie a dot to the curve with `jod`** (P's maan = the t dot's maan, uncha = 0.08·t³). One badlo then sweeps a point
  along the curve (line 9) and stops it at 4 s (line 10).
- **When a world is zoomed, change every line's length with it** (`vakra` se/tak, `jeeva` lamba). The cards are not
  clipped to the graph, and `outside` refuses a line that runs off the picture.
- **Do not trust likho's free place in a world of cards.**
  - Seven words landed on the tick numbers: the curve's bounding box covers the whole graph, so the numbers' strip
    looked least covered.
  - Two words on one line got the same point.
  - Place words by hand in the graph's empty corners when reviewing; BIE should fix `free_place`.
- **A jeeva's slope text and a tikona near the same point collide.** Show the slope once: either the line's own text or
  the triangle's Δx/Δt with the number in the line's words.
- **Move a tikona only while it is hidden** (fade, move in 0.4 s, show). Its live numbers in between ("Δt = 1.67 s")
  read as wrong values.
- **`naap.graph` hides the y label equal to x_se** (the "2 m" of a t axis from 2 s). Today's fix is x_se 1.9999; the
  card needs a fix.
- **karo limits met:**
  - `teer` + `likho` counts as two verbs.
  - A vehicle cannot `chale` on an upright road (ON_WHEELS keeps its y); in film.json an act `go` with `fill_from`
    does it.
  - There is no word for a picture's next state.
  - A camera lean on a photo is refused when the frame's "things" box (from a wrong area) would be cut.
- **An analogy line can draw the science's own shape** (line 26): a straight gold line at the man's feet, touching the
  round Earth at one point, is the tangent again.
