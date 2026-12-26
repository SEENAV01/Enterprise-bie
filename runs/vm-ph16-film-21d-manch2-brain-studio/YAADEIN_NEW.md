# YAADEIN_NEW · job ph16-film-21d-manch2 (h2-1d, 26 December 2026)

- **Manch, two trains on side-by-side tracks:** the far lane sits only 2-3 % above the near one, so the far train is
  fully hidden wherever the two overlap. Here that was about 25 s of S1 (L3-L5), and the opposite train passed unseen
  behind ours on L15. Look at frames for "is the other one there at all", not only for labels. The form's fix is to put
  the train the lines talk about (the other one) on the near lane. BIE's fix is a far track laid higher, or a higher
  camera.
- **A fixes.json change to a manch line does not reach the manch's cards.** `manch.json`'s `sutra` is copied from the
  chhaya at job start, so the corrected L11 card had to be written into film.json in the review. The player numbers
  every mover from the model on every line, so a number the script only states later (−80 on L10) cannot be held back.
- **Cut parts that run off both edges** (a train across the whole picture): a slide leaves a LaMa smear at the edge they
  leave. Keep the slide small and the camera leaned in away from that edge. Take such a thing out of the shot's
  `frame.things`, or the camera will not lean at all.
- **Two cut parts on one line make the second the pusher that follows** (`do: push`). Map only the thing that should
  move (here the boy was left uncut). A go act labels the part where it lands, at its box's top edge. For a part as wide
  as the picture that label lands on whatever is above it: set `named: false` and pin the name on the thing.
- **A name whose point is on empty ground grows into the ground's area** ("apni train chal padi?" on the platform lit the
  platform on "apni"). A thought or a bubble is never a map name to light: write it as a cloud at the face.
- **The code's arrow from "X se Y" is one long diagonal stroke.** For velocity, draw short horizontal arrows on the movers
  (equal arrows for equal speeds, shorter ones for a velocity change), head-to-tail for an addition (100 + 10 =
  110), with their words on clear ground away from every stroke.
- **A shadow drawn from straight above is a second "thing"**: put inside points on it, or it stays behind as a dark copy
  when the car moves.
- **A board question the next lines answer must not be added to the board**: it reappears as still open on the last
  (non-aside) shot.
