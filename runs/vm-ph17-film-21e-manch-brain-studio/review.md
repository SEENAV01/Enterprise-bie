# h2-1e · review of the built film (step 3)

Watched all 38 lines in the frames (505 frames, 252 s) as a learner. **Couldn't run film_check:** the job allows only
`<job python> tools/film_check.py`, and every Python path I tried was refused in this session. I checked the edited
JSON by searching it for broken commas and brackets and by reading it back.

## Causes (faults seen on many lines)

1. **The manch shot (S10, lines 28-38) played black for 74 s.** build-report: "S10: the manch stage could not be made:
   ValueError: no track found on the plate". The rail2 plate Codex drew has one track at y 53-55, with wires, poles and
   trees above it. `manch.rails()` found no pair of rails (my guess: the strongest thin dark rows were the wires).
   The step allows no new picture, so S10 now shows S9's bridge photo (same_as) with a strip drawn to scale over the
   river: −600 m … 1000 m across x 6 … 94. The train is a red bar, the bridge is "pul 400 m", and the engine (red) and
   the last coach (gold) are dots that move on each line. A clock and the time ("0 s", "20 s", "30 s", "50 s") sit at
   the right, with the working as formulas. **For BIE:** the manch must not fail into a black screen, and
   `lay_tracks` needs to cope with a plate whose track lies under wires.
2. **Small cut parts came out as specks and never moved:** the phone's dot (S1), the map's dot and train (S2, S4).
   BIE rejects a cut under 0.05 % of the picture. Lines 2, 6, 8 and 16 showed nothing moving. Each move is now a kit
   pink dot along the drawn road, and those parts are taken out of the form and placed.json. **For me:** a part under
   about 3 % of the picture should be a kit dot or move from the start, not a cut part.
3. **A "go" or "push" moves the part's centre to `toward`, not its front.** S5 line 17 pushed the train's centre to the
   280 m mark (+54 %, about 570 m) and dragged the clock with it (`with_part`). The train left the frame and the clock
   left a copy (watch: copies on line 18).
4. **Code's wrong-idea thought held the golden film's text.** Line 22 drew "e⁻ → ? → ADP" in a cloud, off the frame, and
   shattered it at once. **For BIE:** the thought must come from the chhaya's line (21), never from a default.

## Line by line (what was wrong → what changed)

- **1:** still frame → a ring on the real train, then it fades on "nazar". The line recalls the last film's train,
  so it is now the film's prerequisite line.
- **2:** the dot never moved (speck) → a pink kit dot runs along the screen's rail line, left to right. The painted dot
  stays as its starting mark; the analogy pin stays (chhaya).
- **3:** "600 m" and "?" were drawn on top of each other ("6?0 m"), floating on the map → a measure "lagbhag 600 m"
  along the real train behind the phone, a hand arrow from the map's dot to that train, and a question mark on the
  arrow. The whole picture is in view.
- **4:** a gold ring on empty land, no city names, and the "1400 km" pin was passing → Delhi and Mumbai pinned, a gold
  hand line along the whole rail line, and "lagbhag 1400 km" written beside it.
- **5:** the count read "guna 2300" → now "raasta = train × 2300".
- **6:** the train never shrank (speck) → the camera goes close to Delhi (1.6). A ring on the toy train reads "size
  chhoda", and an arrow to the dot reads "bas bindu".
- **7:** the camera stays close to Delhi.
- **8:** "lagbhag sahi tasveer" was pinned on empty land near the plane → now pinned on the dot. The failed train
  "leave" is removed.
- **9:** the road line ran from the pillar to the pointer and back (meaningless) → a curved hand arrow over the
  pointer: it wavers.
- **10:** nothing was on the screen → "train ka size" under the high pan, "chali hui doori" by the low pan, and the
  formula size ≪ doori on "smaller".
- **11:** still for 6 s → a ring on the stopwatch in the doori pan, "is samay mein", and a tick.
- **12:** pins with rings on bare wall, and a ✓ floating on the wall → "thoda sa chhota ✕" and "bahut chhota ✓" under
  the light (size) pan.
- **13:** still for 6.5 s → a red line "tay seema?" that fades on "nahi", and a green arrow rising up the right side,
  "aur achha" (the chhaya's achhai ki patti).
- **14:** the three marks now sit on that arrow (x 93): sateek jawab at the top, mota jawab at the bottom.
- **15:** fine.
- **16:** the dot never travelled (speck) → a pink dot runs the rail line from Delhi through Kota to Mumbai and stays
  there. "bindu" and the ✓ are at Mumbai, and the stopwatch spins (cut as a part, like S5's clock).
- **17:** the train flew off the frame and the clock went with it → the train goes +27.3 % (280 m; the train's 600 m is
  58.5 % of the picture), the clock spins, and a measure "280 m" runs from the old front to the new.
- **18:** a ring on empty sky → the clock stops; "train ki lambai 600 m" is measured under the moved train, against
  the 280 m above it.
- **19:** ✕ and "bindu nahi" were on the empty track where the train had been → now on the moved train.
- **20:** a ✓ in the corner and nothing moving → three pink dots, from the train, the car and the plane, run their long
  roads to Mumbai, with a ✓ on each.
- **21:** no thought was shown → a thought cloud: "chhoti cheez = bindu" and "kankar: bindu, train: nahi".
- **22:** the biology leftover → the cloud of line 21 shatters on "nahi" (✕ on the pebble kept).
- **23:** → the pebble moves its own length (hand arrow), size ≈ doori by the pebble, size ≪ doori by the train, and
  ✓ on the train.
- **24:** the dot was faded out by a stray "leave", and 4 pins went over the limit → the dot stays, with "aage?",
  "peeche?", "upar?" and "neeche?" around it.
- **25:** an "Earth ka rotation" pin (from the Lattu world's misaal_ka_mel; no line says Earth) → removed. The four
  words fade, the yellow ring spins, and "bindu: kuch nahi badla" appears.
- **26:** fine (the top spins, ✕ on the dot).
- **27:** fine.
- **28-38:** black → the strip shot of cause 1. Each line does its own thing: the train and bridge lengths (28), the dot
  crossing in 20 s (29), "yahan se utre, tab paar" (30), the engine at the start (0 s) ringed on the photo and on the
  strip (31), the engine at the far end with the last coach 200 m short (32, 20 s), the last coach on (33, 30 s),
  400 m + 600 m = 1000 m (34), 1000 ÷ 20 = 50 s with a dot running the 1000 m (35), bars of 20 s against 50 s (36),
  the 1000 m distance with its half at 500 m against the 600 m train (37), and ✕ "bindu nahi" (38).

## Still weak (not fixable in this step)

- S5's train is still cut out of the photo and slid (PH-3 wants the manch here), and its "go" lasts 1.9 s, not the
  line's length.
- S8's ring leaves a pale circle where it was cut (the LaMa fill) while it spins.
- S10's photo still shows the real train at the bridge start while the strip moves on. It matches line 31's moment,
  not lines 32-35.
- No new picture was allowed, so the strip is a diagram, not the manch's photo-look motion.
