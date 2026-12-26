# h2-1d · plan (step 1): what the chhaya gets wrong

Shots S1-S3 (lines 1-18) are on the photo-look manch: their plate and movers are the manch's own pictures
(`manch.json`, model keph102_2_1), so pictures.json asks only for S4/S6 (the farmer's field), S5 (inside the coach),
S7 (the two cars) and S8 (the chapter map).

## Lines the chhaya gets wrong (all in fixes.json)

- **Line 10.** The dekhna puts "−80" over the yellow train, but −80 is said first on line 13. Line 10 only asks
  (F-0a: a mark shows only a number its own line says; PH-7). Fix: only "?" over the train.
- **Line 11.** "Pehle socho" asks the learner to think, and the dekhna writes "−80 − 100 = ?". That gives away
  lines 12-13 (the opposite train's minus sign and the same rule) before they are said. Fix: a big "?" over the
  train and the clock, no formula.
  **For the review / BIE:** `manch.json` took its `sutra` card for line 11 ("−80 − 100 = ?") from the chhaya before
  these fixes, so the manch may still show it. If the frames show it, that is BIE's order (`manch.on_stage` runs
  before `apply_fixes`), and it belongs in code, not in a hand edit.
- **Line 16.** "baccha halka jhatka mehsoos kare" is a physics fault. His own train is standing still, so he feels no
  jolt; the illusion is only in what the eye sees. A jolt would mean his train really moved, which goes against line 18.
  Fix: he looks out, startled, with no jolt. (This is a manch line, so the fix is for the record and for BIE's writer.)
- **Line 20.** The cheezein hold both "Gend" and "Baccha (aap)", which are both cut parts. Code then pushes the ball
  with the boy as `with_part`, and because he is more than 4× the ball's size it "carries", so the boy would slide
  across the coach with the ball. He rolls it and stays in his seat. Fix: cheezein Gend, Velocity ka teer.
- **Line 22.** The raasta "door → paas": code reads "door" as "out of the picture" (OUTWARD), so it is no place on
  the map and the road has no start. Fix: "dono lane par peeche → paas". The blue car starts behind in its lane and
  comes up beside the grey one.
- **Line 23.** Code moves a line's one cut part to the end of its *first* road. "dono lane par peeche → aage" would
  send the car ahead and the light touch would never happen. Going forward together is already the road's flow behind
  the lines (peeche_chalti). Fix: only "daayan lane → baayan lane ki or (zara sa)".
- **Line 24.** "vajan ka nishaan": vajan (weight) is not mass, and for a NEET/JEE learner that is the very confusion
  to avoid. The line says mass, and kg is the unit of mass. Fix: the dekhna says "mass ka nishaan". **For BIE's
  writer:** the vastu_kosh thing itself is named "Vajan ka nishaan" and a fix cannot rename it, so the review checks
  that "Vajan" never reaches the screen.

## For step 2 (maps), so the pictures do what the lines say

- Line 21: code pushes the Gend part to the end of the first road ("patri (daayein)"), with the Train as `with_part`.
  Put "patri (daayein)" where the *ball* should end (its start plus the train's travel, at the same height), so the
  whole rail car stays in view.
- Saath chalti gaadiyan: cut only the blue car (lower lane) as the part "Do gaadiyan". The grey car stays painted.
  Seen from the grey car, the blue one closing in is exactly the relative velocity (line 22). Then it slides up a
  little and touches (line 23). The picture is a top view: no faces, so "people" stays empty.
- Done in maps.json (step 2):
  - "patri (daayein)" is at (60, 50), the ball's end, which shifts the car by +27 so it ends at x 37-94.
  - The boy in "Train ke andar" is not cut. If fixes.json is not read, line 20 can then only roll the ball; it cannot
    slide him along with it.
  - The blue car's "paas" (57.5, 61) and "baayan lane ki or (zara sa)" (57.5, 55.8) are part-centre targets: the car
    comes up beside the grey car, then its top edge meets the grey car's bottom edge at y 51.5.
  - No "flow" is mapped in khet, dibba or sadak: a flow is seven dots on a loop, and dots along a track, a window or
    a road would read as things, not as the train or the scenery moving. The review should judge whether that motion
    is missed.
  - dibba's ball sits at y 78-86, at the top edge of the subtitle band: check it in the frames.
- These three worlds (lines 19-24) are not on the manch (no gati scene covers them), so their movers are cut from a
  photo, which PH-3 asks to avoid. This is a gap to close in BIE (a manch scene for a ball in a train and for two cars
  on the sadak plate), not something to work around here.
