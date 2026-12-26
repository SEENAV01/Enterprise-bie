# h2-1f · step 1 plan (lines the chhaya gets wrong, and how the pictures carry the rest)

## Lines the chhaya gets wrong (corrected in fixes.json)

- **Line 11** (Saur mandal): the dekhna asks for a split, Earth as a point on its path on one side and the big turning Earth
  close up on the other. The close-up is another world ("Earth paas se"), so the one Saur mandal picture of shot S6
  cannot hold it. Its words "revolution" and "rotation" are also not said in line 11 ("revolution" is said nowhere in
  the script), so dikhaya = bola drops them. Fixed in the line's own words, on the Saur mandal picture: the Earth on its
  path as a point with "ek sawaal mein bindu", then the Earth turning with ✕ "doosre mein nahi". **For BIE's writer and
  builders:** the line's `naya` (two scales side by side in one frame) is still a fair need; it is not built today.
- **Line 15** (Station ka board): "jagah aur samay ke khaanon se un dabbon tak teer". Code read the arrow's ends as the
  things "aur samay ka khaanon" and "un dabbon" (a pronoun); an arrow to an unpainted thing writes the thing's name at
  its head, so "un dabbon" would be written on the screen. Fixed: the arrow runs from the Time table to the Velocity
  ka dabba, both things of the picture.
- **Line 25** (Teen dabbe): raasta "ghere ke bahar → kona" starts at the same place as line 22's road, where the
  Acceleration ka dabba stands. Code sends a road the thing whose place it starts at, so the acceleration box would be
  put in the corner instead of the force arrow (the opposite of line 22's point). Fixed: "Force ka teer → kona".
- **Line 27** (Chapter ka naksha): raasta starts at "Chapter 3 ki sateh ka baayan kona", where no thing stands; the only
  Bindu sits on Chapter 2's line (line 26), so nothing would move on the plane. Fixed: the road starts at the Bindu and
  goes to the plane's left corner, then turns to its right corner.
- **Line 39** (Do station ke beech): "dono se teer hare velocity teer tak". Code read "dono" and "teer hare velocity
  teer" as things; the second would be written at the arrow's head. Fixed: an arrow from the Naap ki lakeer to the
  Velocity ka teer.
- **Line 40** (Speedometer): "ek number par ruke, jaise 60": 60 is a number the script never says (F-0a; PH-5). Fixed:
  the needle stops on one mark of the dial, with no number.

No science fault in the chhaya: 12,700 km, 94 crore km (2π × 15 crore km), 74 hazaar guna (94 crore ÷ 12,700 ≈
74,000), about 30 km/s, Chapter 2-3-4 as in today's NCERT, and the brake's push opposite the engine's are all right.

## A world that cannot be drawn the way code would move it (handled in the pictures, not a chhaya fix)

- **Earth paas se, lines 7-10 (shot S5):** BIE turns a cut Earth by rolling its own pixels (`part_spin`), light
  included, so the day half and the night half would turn with the land and India would never go from day into night.
  So the Earth is drawn as a grid of four frames (`earth`), the Sun's light fixed (day on the left, night on the right,
  the line between them upright through the poles), the globe turned a little more in each frame. They are S5's states,
  for its flip-book in step 2 (on a flip-book shot code drops the spin). **The order is always 1 → 4, never back:** the
  real Earth turns west to east, so with North at the top and the Sun at the left the face we see moves left to right;
  India comes into view in daylight on the left and goes into night on the right (lines 9-10). **Need for BIE:** a
  fixed day-night shadow over a turning globe, so a single picture can turn for as long as a line wants.
- **Saur mandal:** the small Earth moves round its path, so it is drawn softly lit all round; a baked half-dark side would
  point the wrong way once it has moved. Its direction along the near side of the path is left → right (anticlockwise
  seen from above the North Pole, as the real Earth goes). Earth and Sun are not to scale (no picture can be); line 6's
  shrink to a dot is what shows the true scale.
- **Kisaan ka khet, line 35 (shot S18):** "camera dheere upar uthne lage aur zameen gol hone lage" cannot be shown inside
  one field photo (BIE's camera cannot go wider than the picture). So `khet` is four frames of a camera rising from
  the farmer to space, the states of S18 (far apart: they play as cuts, which is right for this rise).
- **S17** (lines 31-34) is the manch's (`manch.json`, BIE's own plate and movers); no picture of mine.
- The station picture has nothing in front of the board, the train or the signal (job ph13d's two pillars).

## The look (one for the film; each prompt repeats what it shows)

Earth blue-green with white clouds; Sun golden-orange; the Bindu a glowing pink dot; the Velocity ka teer green; the
Force ka teer thick magenta; Position ka dabba blue, Velocity ka dabba green, Acceleration ka dabba orange; the train
red with a yellow stripe; the time table black with yellow lines; the speedometer a black dial, white ticks, red needle;
the stopwatch a black frame and white dial; the taraaju brass; the turning sign yellow. Space and the station are
real-looking photographs; the taraaju, the engine's brake and the abstract boxes and chapter cards are clean museum-style
renders.
