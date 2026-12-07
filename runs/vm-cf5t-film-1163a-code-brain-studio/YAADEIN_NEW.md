# YAADEIN_NEW · cf5t, h11-6-3a, step 2 (maps again), 7 December 2026

- A map stretch only goes through named places: "PS I → NADP⁺" skipped Fd and FNR, and "PS I → kadi → P700" ran back
  up the PQ-b6f-PC chain. Named `paths` per raasta stretch (the exact chhaya text, "seedha: ..." prefix included) gave
  the real roads: linear water → P680 → PQ → (b6f) → P700 → Fd → (FNR) → NADP⁺, cyclic P700 → Fd → PQ → b6f → PC → P700.
  A path drops the stretch's `by` names, so code's kit light no longer falls (the picture paints both beams anyway).
- BIE code fault seen while mapping (not fixed here): a cut part moved by a raasta ending in "→ wapas" gets `try`
  toward the route's last point, which is its own start (no motion). So L7's Pᵢ stays a kit Pᵢ starting on the painted
  one, not a cut part. Fix in `chhaya_film.journey`: for a back route, aim `try` at the farthest point, not the last.
- `forward()` turns its arrow left when its start is right of x 60; S1's ATP spot moved to (59, 44), between PC and Fd,
  so "kahan? / kaise?" branch into the empty right side and not over PS I.
- A "✕" with no named target falls on the line's first thing (L32 "pankhe par ✕", L36): Khushboo mapped to empty upper
  air (48, 24), off the zyada → kam arrow, so the ✕ never sits on the diffusion arrow. The fan still needs the review.
- Hydrogen atom: no background flow given on purpose (a looping electron would stay over the bare proton of L28).

# Step 3 (review of the frames), 7 December 2026

- My step-2 guess was wrong: Khushboo at (48, 24) still put the ✕ of L32/L36 right above the "zyada → kam" words, so
  the screen said "spreading ✕". Mapping a thing somewhere "neutral" does not place a mark; the mark must be written on
  what it judges (a crossed `wind` icon for "no push", the ✕ on the reverse arrow). Code fix: `cross()` and the "✕"
  branch of `screen_words` should take the thing named just before "✕" (pankha, teer), and never fall back to the
  line's first thing when the dekhna names something the map lacks: leave it as a gap.
- Likewise S1's ATP at (59, 44) made the forward arrow go right but put ATP on PS I's top; the clear space at (70, 44)
  with the forward sketch written by hand was better. `forward()` should pick its side by where the clear space is
  (the map's `clear`), not by x < 60.
- A react with `leave` 0.5 on a recall line takes the product away before the next line points at it (L6's "ATP" pin
  ringed empty space). When a later line of the same shot names the product (or starts its teer from it), keep it.
- Big screen words at x 50 land on the shot's main structure (CF₁, Mitchell's head); `clear_words` moves a word only when
  it hits a pin or a sketch text, never a part of the picture. It should also test the map's places and people.
- A single H⁺ or electron trip must be bigger than the background flow of the same thing, or the learner cannot pick it
  out (L24/L25: size 0 among seven flow H⁺). Code could give a non-loop trip size ≥ 1.8 when the shot has a flow of the
  same kind.
- `to` must be a word of the line ("aar-paar" worked; "upar ki taraf", not said in the line, is an E1 problem).
- film_check's `MOVING_WORDS` misses the infinitive "jaana"/"jaane" (L33 "zyada se kam ki taraf jaana"), so a move on a
  line that speaks of going is called E8. Add `jaa(?:na|ne|ni)` to the regex, with a test.
- The thought steps (`galatfahmi` with "soch") drew a big dashed staircase over the carriers on top of the thought arrow
  of the line before; one drawing of a wrong idea is enough when the line before already drew it.
- Smoke `effects` start at (x0, y0 − ~3), not at the box middle: the incense's lit tip floated left of the stick until
  x0 sat on the stick (16) and y0 just below the tip.
- A pin draws a ring at its point; a pin on empty space (L28's "positive charge", L20's name on a chest) reads as a
  target on nothing. Write the word on the thing (a text sketch) or ring the thing itself.
