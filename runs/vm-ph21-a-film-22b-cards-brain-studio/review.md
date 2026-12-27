# h2-2b (2.2 Instantaneous velocity and speed): review, step 3 (job ph21-a, the thing cards)

I looked at the frames of every line (twice a second where things move), `watch.json` (0 screen problems; 4 still
stretches) and `form-report.json` (2 check problems). This is the first film where the measuring worlds are BIE's own
cards (karo): the number line, the Δt bar, the ratio dot, the fraction and the limit mark are drawn by code and change
by the model's numbers (x = 0.08 t³; the dot and the fraction are tied to the bar). It mostly works: the bar really
shrinks (L20, L21, L22, L25), the dot really moves towards 3.84 and the fraction is worked out again on every frame
(L21: 1.9225 m / 0.5 s = 3.845 → 0.384 m / 0.1 s = 3.8402), and the two clicks really close in on 4 s (L14, L22, L27).
No face melts (Zeno's four frames play smoothly), no bubble leaves the frame, no copy stays behind a moving part.

The faults are a few causes, not single lines:

1. **The camera leaned on the road picture (S3)** because of the cloud's glow, and the time line with the clicks and
   the bar went under the subtitle for all of L14. Code's scale on a drawn picture needs the whole picture.
2. **Gold rings in the wrong places.** A `chamke` ring is 4 wide: on a face it is a gold circle over the face (L16 Zeno,
   L19 Newton and Leibniz); next to the dot it circles the dot and the limit mark together, so the dot looks as if it
   is on the limit (L23, L24, L28); round the thin bar it cuts its "Δt = …" label (L22, L26, L28, L29); on L31 it sat
   on "v ≠ 0" with the arrow's name pin.
3. **The dot touched the gold mark** where the fixes say it never does: 1.9 units apart is touching (its glow is 2.1
   wide): L24 end (Δt 0.02), L28 (zoomed view), L30 end (Δt 0.1).
4. **A mark left alone**: L29's ✕ stayed on empty space after the 0/0 card faded; L15's "Δx = 0" stayed by the car
   after the clicks went back to 3 s and 5 s (Δt = 2 s with Δx = 0 on screen).

## Line by line

- **L1** fine: the time line, the gold clicks and the bar sit exactly on the painted ones; the ring on the camera on
  "tarkeeb". No change.
- **L2–L13 (S2, manch)** BIE's own shot. The car replays, the x–t graph gets its chords and the tangent, the read box
  works out Δt, Δx and Δx/Δt. **Wrong for a learner, not fixable in the form:** the read box rounds to two decimals, so
  Δt = 0.2 s (3.9 s to 4.1 s) reads "Δx/Δt = 3.84 m/s" on L9 and L11, the limit itself, where the script says 3.8408
  (`studio_player.html`, `F=v=>(+v.toFixed(2)+'')` for the read box). On L13 the looping car's own label reads "0.8 m/s"
  at t = 1.9 s beside "t = 4 s, v = 3.84 m/s". Both go to YAADEIN_NEW for BIE. L5 is now marked the film's
  prerequisite (average velocity, from 2.2a): the check "no sentence is a prerequisite" asked for one.
- **L14** The camera leaned in and the clicks met under the subtitle. **Changed:** S3, S8, S10 and S1 (the road
  shots with code's scale) are `whole`: no lean, everything in view. The glow on the cloud, "Δt = 2 s → 0 s" and
  "Δt = 0" in the cloud stay.
- **L15** "0/0 = ?" in the cloud with the ✕ works. **Changed:** "Δx = 0" by the car now fades with the ✕ on "koi",
  before the clicks spring back to 3 s and 5 s.
- **L16** **Changed:** the gold ring over Zeno's nose and mouth is gone; the card "Zeno · lagbhag 2500 saal pehle"
  names him; his four frames give the motion.
- **L17** The check said nothing moves on a line whose kriya is aana-jaana. **Changed:** the arrow flies a little from
  the bow (to x 38) and then hangs there, frozen in one instant, while the line says "har pal ek hi jagah tika"; the
  "?" stays on it (it moves 7 units, still under its "?"). L18 then flies it into the target.
- **L18** fine (the arrow into the target, CALCULUS).
- **L19** **Changed:** the two gold rings on the faces are gone; name pins "Newton" (on his coat, left) and "Leibniz"
  (on his wig, right), with the card "lagbhag 350 saal pehle" and CALCULUS in the dark middle band.
- **L20** Works (✕ at 0, bar 2 → 1 → 0.5, arrow towards 0). **Changed:** the Δt line now runs to 2.5 s, so the full
  2-second bar no longer covers the line's name "Δt (s)"; the arrow is moved with the scale (1 s → 0.1 s).
- **L21** Works (number line, dot and fraction appear; 3.845 → 3.8408 → 3.8402). No change.
- **L22** Works (clicks 3.5/4.5 → 3.9/4.1, "Δt = 0.2 s"). **Changed:** the ring round the thin bar is smaller (2.8),
  so it no longer cuts "Δt".
- **L23** **Changed:** the ring that circled the dot and the mark together is gone; the gold mark "limit 3.84" rises
  on "limit" with LIMIT at the top.
- **L24** **Changed:** the ring on the mark is gone, and the last step is Δt = 0.03 s (dot 3.840018, 3.4 units from the
  mark in the zoomed view) instead of 0.02 s (1.5 units: touching).
- **L25** Works (the Δt line zooms twice and the bar stays seen: 0.03 → 0.001 → 0.0001 s). **Changed:** the first zoom
  is to 0.04 s (was 0.02 s, shorter than the 0.03 s bar now).
- **L26** **Changed:** INFINITESIMALLY SMALL goes to the clear top band (it sat low, against the bar's label, with
  "behisaab chhota" run into it); "behisaab chhota" stands just above "Δt = 0.0001 s"; the ring round the bar is smaller.
- **L27** Works: the cyan "v = 3.84 m/s" on the car, the fraction 0.7682 m / 0.2 s = 3.8408 → 0.0384 m / 0.01 s =
  3.84 m/s as the clicks close, "velocity = average ki limit". No change (S10 is `whole` now).
- **L28** **Changed:** the zoomed number line is narrower around 3.84, so the dot (Δt = 0.0001 s, 3.8400000002) stands
  4 units from the mark, a hair away and not touching; it keeps its step (no tick comb on the way back, L30); the ring on
  the mark is small and no longer circles the dot.
- **L29** **Changed:** the ✕ fades with the 0/0 card on "nahi" (it stayed alone on empty space); ring smaller.
- **L30** The zoom-out drew a comb of tiny ticks for a second and the dot ended touching the mark (3.8402). **Changed:**
  the number line keeps its step through L28 (no comb); the Δt line and the bar come back fast (0.9 s), so the dot enters
  from the right at 3.845 and never passes over the mark; then Δt 0.5 → 0.2 s takes it to 3.8408, and a gold arrow on
  "kahan" points from it to the limit: where the answer is going, without touching.
- **L31** **Changed:** the cyan "v ≠ 0" arrow is higher (y 35), clear of the arrow's name pin; the ring that sat on it
  is gone.

## Left as they are

- "S1/S3/S8: the aside maps the analogy in a pin": the chhaya's choice (the golden shows asides without one).
- The still stretches watch.json names on L1, L17, L19 and L26 are lines of one event each.
- placed.json and flips.json: no change (no picture or flip-book fault seen). maps.json: the new places "hawa mein ek
  pal", "Newton ka kot", "Leibniz ka kot", the velocity arrow at y 35, the Δt line to 2.5 s; karo.json follows the film.

film_check after the changes: 3 problems, all the analogy pin above.
