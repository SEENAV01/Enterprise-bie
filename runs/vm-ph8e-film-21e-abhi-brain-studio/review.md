# h2-1e review: what the frames showed, line by line, and what changed

Two causes touched many lines. Each is fixed for every line it touched:

1. **The balance never tipped (lines 10-15).** The frames of lines 10, 12, 13, 14 and 15 all show the beam level,
   though the page data carries `to_step` 1, 2, 3 with their times. The cause is line 9's flip-book (frames 1-2-1-2-1
   for the wobble). The player plays a line's clip with `hold` and draws its last frame on the clip canvas. When the
   line ends, the canvas is never cleared, and it sits above the state pictures (`img.stepimg`). So the level frame
   covered every later state. Line 38 (S11, the same pictures with no flip) did tip, which confirms it.
   **Change:** the flip is removed (flips.json `lines` {}). The tips play as steps on their words: line 10 on "doori",
   12 on "bahut", 13 on "jitna". Line 9 keeps its motion lines and "?" on a still, level balance (undecided).
   BIE needs a fix: a held clip canvas should be cleared when the line ends, or when a step plays.
2. **The bridge train never moved (lines 29-37).** build-report: "S10: part train not cut cleanly (20 %)", "part
   pichhla not cut cleanly (0 %)". SAM cannot cut a thin train strip into two parts at an arbitrary coach. So the
   train stood still while the clock said 20, 30 and 50 s. On line 29 it also stayed visible beside the moving pink
   dot. **Change:** one whole-train part, pointed the way S6's train was (that cut moved cleanly, with no copy left
   behind). The rear-coach part is dropped. Every stop is now set by the bridge's own ends in the picture: engine
   front at 44.5 (0 s) and at 63.5 (20 s); last coach at 23 (20 s), 44.5 (30 s) and 63.5 (50 s).

Line by line:

- **1-2** The dot sits at the start of the phone's railway, then runs along it with the camera on the screen. The card
  maps the mark to the vehicle. No change.
- **3** The 600 m bar, a ghost dot and "?" on the drone train. The train fits (x 6-50). No change.
- **4** The zoom out from the train into Delhi works. The pins "Delhi" and "Mumbai" pointed at empty land beside the
  cities. **Moved** onto the city patches: (57, 8) and (33, 79).
- **5** The counter "Train ki lambai × 2300" ran off the right edge (watch: outside). **Moved** its centre from x 78 to 72.
- **6-7** POINT OBJECT shows, then flies to the dot. The "600 m" ring fades on "size chhod". APPROXIMATION is next to
  the dot. No change.
- **8** "lagbhag sahi tasveer" stood far from the dot, in the upper left. **Moved** to (76, 35), under APPROXIMATION
  and beside the dot. The fading "600 m" thought text moved closer too, to (40, 18).
- **9** Motion lines and "?" on the balance. The wobble flip is removed (cause 1).
- **10** The balance stayed level (cause 1). It now tips to state 1 on "doori". The pin "Palda = doori" moved under
  the right pan, to (61, 77), so it sits by the pan as it sinks. "Palda = size" moved to (26, 64).
- **11** The clock icon sits on the right pan at state 1. No change: it was placed for the tipped pan.
- **12** The ✕ "thoda sa" and ✓ "bahut chhota" moved from x 82 to 76, so they clear the goodness bar that comes on
  line 13. The tip to state 2 now plays on "bahut".
- **13** The text "seema?" was cut by the bar outline and left shards under lines 14-15 (watch: crossed, under).
  **Removed** it; the red limit line alone appears and shatters on "nahi hai". The tip to state 3 plays on "jitna".
- **14** The bar marks "kam sateek" and "bahut sateek" and the "?" read clearly. No change.
- **15** REASONABLE DURATION flew onto the bar and the clock. **Moved** it to (76, 63), right of the pan, with
  "aapke sawaal ka samay" under it at (76, 69).
- **16** The dot runs Delhi → Mumbai, with the clock, "poora din" and ✓ "bindu". The corner mark says "Asli mein:
  poora din". No change.
- **17-19** The train goes 280 m, cleanly, with nothing left behind. The 600 m and 280 m bars, the corner inset of
  the balance, and the dot shattering into ✕ "bindu nahi" all read well. No change.
- **20** Three dots on three routes, each with ✓. No change.
- **21-23** The thought cloud, then its shatter and ✕. The pebble slides its own length, with its shadow and no copy;
  the train moves on. The size ≈ doori bars, the 600 m bar and the 1400 km arrow are clear. No change.
- **24-26** The labels around the dot fade; the top spins with its stripes turning; the ring, the axis and ✕ on the
  dot follow. The arrow round the dot was jagged (6 corners). **Changed** to a smooth 9-point arc.
- **27-28** The bars 600 m and 400 m, the arrow "20 m har second" and the pin "Pul". Line 28's 600 m bar now spans
  the whole train (x 4-44.5).
- **29** The train stayed beside the moving dot (cause 2). It now fades in place, and the dot alone crosses the
  bridge, with the clock counting 0 → 20.
- **30** The ring "aakhri dibba" was on a middle coach (made for the cut-off plan). **Moved** to the real last coach,
  at (5.5, 53).
- **31-34** The train now moves as described in cause 2. On line 34 the label "400 m (pul)" was crossed by the
  600 m bar and by the "yahan utre tab paar" text (watch: crossed). **Changed:** the 400 m bar is at y 42 and the
  600 m bar at y 34 (to x 99); the formula moved to (70, 22); and "yahan utre tab paar" fades on line 34's "Yaani",
  not on line 35.
- **35-36** The clock counts 0 → 50, then the formula, then the two time bars (20 s pink, 50 s red). The corner mark
  on line 36 reads "Asli mein: 20 aur 50 second". BIE adds this mark from the line's time words; here the line shows
  no process, so the mark means little. It is left for BIE's code to settle.
- **37** The 600 m bar now runs to x 85 (the train's drawn length) under a 1000 m bar (x 44.5-99, clipped at the
  edge). The half mark is at 74.25, and "aadha: 500 m" sits above it.
- **38** The balance tips a little (state 1). "600 m (size)" sat on top of the kept pin "Palda = size"; it moved to
  (10, 54), left of the pan. ✕ "bindu nahi" is clear.

Still weak, and not fixable without new pictures:

- **The bridge picture's proportions.** Even after its one redraw the drawn train is 2.08 times the bridge, not 1.5.
  The 600 m bar is twice the 400 m bar, the 200 m gap at 20 s looks as long as the bridge, and at 50 s the engine runs
  4 % past the frame. The events are right in place and order; the lengths are not. A redraw in the next run should
  give exact widths, for example the bridge x 40-60 and the train x 10-40, and it should be checked with the ruler
  before placing.
- **Line 9 has no wobble now.** It needs the player fix in cause 1 first.
