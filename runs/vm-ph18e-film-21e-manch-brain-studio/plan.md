# h2-1e · step 1 · what the chhaya gets wrong

## Lines

- **Line 23** (Kankar aur train). The chhaya asks for two taraajus with different pans: the pebble's pans level, the
  train's distance pan down. This world has no balance in it and nothing that can tip: it has one "Taraaju" name and no
  parts. So it shows the comparison on the things themselves, with naap ki lakeerein: the pebble's size and its distance
  are about equal (✕, not a bindu), and the train's size is tiny next to its long road (✓). The fix is in fixes.json,
  and Taraaju comes out of cheezein.
- **Line 16** (on the manch, scene keph102_2_1#12). "Sawaal poore din ke safar ka ho, toh train 1400 km chalti hai,
  aur woh bindu hai" is staged on the rail2 plate, which shows 150 m of farmland. There the train leaves the frame at
  once, and it never looks like a bindu on a 1400 km road. Its dekha_se is "Rail ka naksha": the line belongs on the
  map (S2/S5's picture, a bindu running from the top end to the coast). This is a fault for BIE's code (manch.plan
  should keep a line seen from a map off the stage). It cannot be fixed in the line's own fields.

## For BIE's writer (world fields, not line fields)

- **Rail ka naksha**: "Bharat ka naksha (sirf approved base)". No approved India boundary base exists yet (the boundary
  source is still Navin's open decision). So the picture is a satellite view of the land with the three routes drawn
  on it, and no country outline, border or boundary line.
- **Lattu**: misaal_ka_mel maps the top to Earth's axis and rotation, but lines 24-26 never mention Earth. A pin from
  it would put an unspoken Earth on the screen (dikhaya = bola). The axis knob and the striped body are drawn, but they
  should get no Earth pin.

## For the place step

- Rail ka naksha's names "kam", "zyada", "kam wali taraf" and "zyada wali taraf" are lookups of words like "zyada
  galti" (line 20). They are not sides of this map, so they stay out of maps.json and nothing crowds on them.
- Taraaju is a grid of four states: 1 empty and level; 2 loaded (model train left; coiled track and stopwatch right)
  and level; 3 tipped a little; 4 tipped fully. The shot's picture is frame 4. Flips: line 9 → 1; line 10 → 2, 3, 4;
  lines 12 and 13 → 3, 4.
- Step 2: the Phone world gets no flow. A flow is seven looping dots, but line 2 says the whole vehicle is ONE small
  mark, so line 2's own raasta moves the one Bindu. The Lattu world gets no flow either (seven dots circling would look
  like an orbit); the spin is the cut Lattu part, seen face-on and round. The Lattu names "lattu ki khadi line" and
  "lattu ka apni jagah ghoomna" are not mapped, so no unspoken Earth pin can land. The Phone and Rail-map "Bindu" and
  "Train" parts are not drawn in those pictures (code's own dot and train). The Lattu picture is flagged for too
  little room at the left and bottom; its lines need no lean, so it was not redrawn.
- S4 and S9 are the manch's own shots (plate, movers, the pul-span), so pictures.json has nothing for them. Every
  train in the pictures is red with a cream band, like the manch's engine-red and coach-red.
