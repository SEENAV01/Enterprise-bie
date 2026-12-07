# Yaadein from cf5r (h11-6-3a, code-written film, step 3 review), 7 December 2026

- **Bubbles in BIE's code are reversed.** The player reads a bubble's `points` as [mouth, bubble centre];
  `chhaya_film.py` (both bubble writers, near lines 1028 and 1154) writes [12 % above the mouth, mouth], so every bubble
  body lands on the speaker's mouth and face (L14, L15, L17, L19 of this film). Until the code is fixed, every bubble in a
  code-written film needs its points swapped and its centre moved to clear space beside the head. Seekh → BIE: write
  [mouth, clear point] and add a check that a bubble's body does not cover a mapped face.
- **A cut part on a shot with a flip-book leaves its twin.** Each flip frame has the part painted in, so a part that
  moves (`leave`, `go`) leaves a copy (the lab's molecule 5.9, Jagendorf's tube 10.7). On such shots show the change with
  marks (a ✕, a ring) or kit moves (drops), or cut the part only on a shot without flips. A check could name a moving part
  on a flipped line.
- **A background flow (peeche_chalti) must be given once per shot.** Actors live for the whole shot, so code that adds
  the same loop flow on every line stacks it (S10: four H⁺ flows, S13: six water streams), and BIE's camera takes a loop
  move as the line's first event, so every line's camera went to the flow's start and followed it. Give the flow on its
  first line only; choose its first point so that the camera at 1.2 (clamped to the picture) still shows what the line is
  about (L45: a lumen point kept both sides above the subtitle; a stroma point would have sent the lumen under it).
- **Big words live on the screen.** A word flown onto a part drifts off it when the camera moves; a word that must stay
  on its thing is a sketch `text` (CHEMI on CF₁, OSMOTIC on the membrane, ENERGY by the hand).
- **Smoke and haze start at (x0, y0)**, and the haze stays inside [x0..x1] × [y0..y1]: the code put the scent's source
  in the room's floor corner and the smoke 3 % off the incense tip. Read the source point off the ruled picture.
- **Read the corner inset's `came`.** Code wrote "paani se" for ADP, Pᵢ and NADP⁺; the inset shows it on screen, so it
  taught that ADP comes from water. Every `came` is checked for science, not only for length.
- **What film_check enforces that I met:** a move has 2-6 points and ms 800-8000; a pin or card must be spoken (a year
  in digits is spoken as Devanagari words, so "1961" alone fails, "Peter Mitchell · 1961" passes); after an aside the
  film cuts back (no dive from an aside's picture); two labels at least 8 % apart; a single trip without `to` repeats
  when its ms is under 60 % of the line.
- **A reaction is timed only by its product's word.** When the line never says the product (L18 "prayogon ne ... sahi
  saabit kiya"), the meeting starts at 0.3 s; a long `ms` (7000) slows it so the product comes after the other events.
