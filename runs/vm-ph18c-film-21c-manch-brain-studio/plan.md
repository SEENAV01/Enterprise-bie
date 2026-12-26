# h2-1c · plan (step 1): where the chhaya is wrong

## Lines corrected (fixes.json)

- **Line 6** (raasta `khula maidaan → shehar ke paas`): one fixed number, "100 km per ghanta", stands on the train while
  it runs into the town, but line 2 has just shown the train slowing near the town. One speed fits only its steady run in
  the open field: raasta `patri ka nishaan → khula maidaan`.
- **Line 8** (raasta `patri ka nishaan → khula maidaan`): after line 6 the train already stands in the open field. Going
  to the field again leaves it still, and from the town it would go backwards. It goes on forwards: `khula maidaan →
  shehar ke paas`.
- **Line 9** (science): "hara velocity teer ... phir ek baar mud jaaye" on a straight track between two stations. A train
  on a straight track cannot turn its velocity, so a bending arrow is false. The train leaves the first station and
  speeds up, and its arrow grows each second. The change of direction is shown truly on line 10, the ball reversing on
  one straight line.
- **Line 33** (science): it is on the slowing train's scene (BIE's model: 3, 2, 1, 0 m/s, acceleration −1 m/s²). The
  chhaya shows "asli pankti 0, 1, 2, 3" and "1, 1, 1" in the acceleration box. Those numbers belong to the starting
  train, and +1 is the wrong sign for a train that slows. Corrected to 3, 2, 1, 0 with "−1, −1, −1" between the boxes.
- **Line 38** (science): "chhota hara teer" on the yellow train, as seen from the red train's window, is true only if
  the yellow train is a little faster. At the same speed (as on line 36) it would look still from the window. The
  dekhna now says so.

## Worlds that cannot be drawn as written (handled in the pictures)

- **Patri ka safar**: the world puts the station first, at the left, but line 2's train goes field → town → station. Drawn
  that way, it would turn back. The picture has them in the order the train meets them, left to right: the flag (patri ka
  nishaan), the open field, the town's edge, the station. The ghadi is the station's own round clock, face-on, high above
  the shelter.
- **Do patriyan**: "aage laal train, uske peeche peeli train". Seen from the side at track level, the red train hides
  the yellow one, and a hidden train cannot be cut whole. Drawn from a raised view with a strip of grass between the
  tracks, so both trains stand whole.
- **Kisaan ka khet**: the farmer stands in front of the track. He is drawn wholly below it, so he never overlaps the train.

## For the review (BIE's behaviour, foreseen)

- Line 2: a cut part goes only to its raasta's last stop in 1.9 s, so the train would jump to the station. The review
  times three goes on their words: tez → khula maidaan, dheere → shehar ke paas, ruk → station.
- Line 10: the raasta `haath → chotti → haath` ends where the ball already is, so it would not move. The review gives
  it a go up on "Seedha upar phenki" and a go down on "neeche lautti".
- Lines 36 and 38: the two trains go as one push (with_part), at the same speed. On line 38 the yellow train needs its
  own longer go.
- Manch scenes: lines 17 (ball thrown up) and 18 (the curve) ride the straight double line, and lines 28-30 (the three
  boxes, the school uniform) ride the gati scene. The manch leaves out what these lines show on a picture. They should be
  checked on their frames. For BIE: a scene line whose dekha_se is not the motion could leave the stage.
- The trains of Patri ka safar, Do station ke beech and Do patriyan are cut from their photo and slid (PH-3 asks for a
  mover drawn alone). These lines are outside the gati model's scenes, so each train is drawn whole with nothing in
  front of it, against open sky and field.

## Step 2 (maps): left out on purpose

- The Ghadi of Patri ka safar is not a cut part, though needs.json asks for one. Line 1's cheezein are Train, Nishaan
  and Ghadi, and code's journey would push the train "with_part" the clock, so the station clock would ride along the
  track. Its "at" is given. If a tick is wanted, the review adds a sound, not a spinning dial.
- The train moves use the map's "paths" (keyed by each raasta, after fixes.json). They keep the train's centre on its
  rails (y 63.7 in patri-safar; 64.1 for the red train in do-patriyan), while each place's name points at the place
  itself.
- There are no "levels" for Kisaan ka khet: code's measure is a vertical bar at x 62, which means nothing for line 37.
  The review draws the two lines across: uncle ka nishaan (60, 46.2) → Baccha stays the same; Nishaan (24.4, 70.5) →
  Baccha grows.
- No "flow" on any world: the flows named in needs.json are trains and poles, not grains, and the trains' own goes
  carry them.
- In do-patriyan both trains are long (red x 4-79, yellow x 11-74), so a go has about 13-18 % of room before the
  engines reach the right edge.
