# h2-1d · review (step 3): frames of every line, as a learner sees them

`film_check` could not be run in this session (the shell was not allowed). The edited form was checked by hand: the
brackets balance, there are no trailing or missing commas, and every sketch id that is unsketched exists.

## The causes (each touches several lines)

1. **On the manch, the far train hides behind the near one wherever the two overlap.** The far track is laid only 2-3 %
   above the near one, so the far train has no part showing above the near train. In S1 the yellow train sits on the far
   lane and the red one overtakes it at about t = 10 s. From then until about t = 35 s the yellow train is completely
   hidden. On L3 ("dono tez bhaag rahi"), L4 ("khidki se doosri train peeche khisakti") and L5 (the growing gap), only the
   red train is seen, and the "doosri train: 80 km/h" arrow floats over red coaches. In S2 the train from the other
   side passes *behind* ours, so L15 ("saamne se sarr se nikal jaati") shows nothing passing.
   **Changed (form):** in S1 and S2 the other train (bagal, ulti) is on the near lane and ours (apni) on the far lane.
   The other train is now always whole in view, and ours shows wherever it is not overlapped: ahead of the yellow train
   on L3-L5, and on L14-L15 the opposite train sweeps across in front of ours. **For BIE:** lay the far track higher (or
   raise the camera) so that two trains side by side both read. Swapping lanes is a fix for this film only.
2. **A cut part that runs off both edges leaves a hole when it slides** (station, L16): when the yellow train slid 10 %
   left, a grey smear showed at the right edge. A strip of the red coach's skirt also stayed on top of its roof.
   **Changed:** a smaller slide (5 % on L16, 4 % more on L17). The shot's `frame.things` no longer list the
   full-width train, which had stopped the camera from leaning in at all. The camera holds 1.2 on L16-L17 and 1.12 on
   L18, so the right edge stays out of view. Outside points along the red skirt and the box top raised to y 51 in
   placed.json, so the cut stops at the yellow roof.
3. **A name grown from a point on empty ground lights the wrong thing.** "apni train chal padi?" mapped on the platform
   floor lit the whole platform on the word "apni". A point on one window of a train that then slides lit a window that
   was no longer there. **Changed:** those `names` lights are removed (L16, L17). On S7 the "velocity" light that lit
   the whole road is also removed (L22, L24).
4. **A shape the code draws from "X se Y" becomes one long diagonal stroke** (L20 boy → ball; L22 and L24 grey car →
   ahead of the blue car). The strokes read as lines between things, not as velocity, and they crossed the words of
   L24 (the watcher's four "stroke runs through the word"). **Changed:** short horizontal green arrows on the things
   that move, and the words kept on clear ground.

## Line by line

| Line | What was wrong | What changed |
|---|---|---|
| 1-2 | Both trains seen. Fine. | Lane swap (cause 1). |
| 3 | Only the red train in view; the yellow hidden behind it. | Lane swap: the yellow is whole in front, and the red's front shows ahead of it. |
| 4 | Riding camera: no yellow train at all; "doosri train: −20 km/h" over red coaches. | Lane swap: the yellow slides back in front of our train. |
| 5 | "doori" measure between fronts, but one of the fronts was hidden. | Lane swap. |
| 6-9 | Card, + and − arrows, card "80 − 100 = −20" right. Yellow cars visible only behind the red's tail. | Lane swap. |
| 10 | The arrow label "ulti train: −80 km/h" shows −80 before L13 works it out. | Not changeable in the form: the player numbers every mover from the model on every line. **For BIE:** a mover's number hidden until the line that states it. |
| 11 | Card "−80 − 100 = ?" gave the working away (fixes.json did not reach the manch card, as plan.md foresaw). | Card and stage text: "aapse dekhne par velocity = ?". |
| 12-13 | Rule card, then "−80 − 100 = −180" right. L13 still for 5.5 s (the ground camera rides the moving train). | Left. |
| 14-15 | The opposite train passed behind ours: L15's flash past was not seen. | Lane swap: it now passes in front. |
| 10 (board) | Its question was added to the board and shown as still open on L25, though L13-L15 answer it. | Board add removed (the "?" card on L10 stays). |
| 16 | "apni train chal padi?" was a label pinned on the platform, not the boy's thought. The go act's label "Doosri train" sat on the red coach. Hole at the right edge (cause 2). | A thought cloud at the boy's face with "apni train chal padi?" on "lagta". "Doosri train" pinned on the yellow body on "bagal" (act `named: false`). Slide 5 % on "chalne", camera 1.2 on the window. |
| 17 | Only the right pane of the window lit. No measure ("naapna, but no two levels"). | The whole window lit and a gold ring round it on "khidki". The yellow slides 4 % more on "doori", and a measure "doori badli" from the boy to a yellow window appears on "badal". "sirf yahi dikhta" kept on the yellow train. |
| 18 | Platform pin and area right, but the stray "apni train chal padi?" stood next to "Platform". | Cloud and measure fade on "platform"; camera 1.12, so the platform shows and the hole stays out of view. |
| 19 | Farmer's view, then the dive into the coach. Fine. | — |
| 20 | Ball rolls to the front (good). The arrow was a long diagonal from the boy's chest to the far door. | A short green arrow on the ball's road on "aage", "10 km/h (train se)" on "10". |
| 21 | One arrow inside the coach labelled "100 + 10 = 110 km/h"; no train arrow, no head-to-tail. | Above the train: green "train: 100 km/h" (on "Kisaan"), "+ 10" joined at its head (on "gend"), then a gold total "100 + 10 = 110 km/h (kisaan ke liye)" (on "110"). The ball still rolls inside the coach. Camera 1.0. |
| 22 | The grey car's shadow stayed behind as a dark copy. A diagonal arrow ran across both cars. | Shadow cut with the car (inside points on the shadow). A "doori" measure between the grey car's front and the blue car's back on "kitni". The car closes in on "paas". The words "kitni tezi se paas = relative velocity" on the grass. The measure fades on "aa". |
| 23 | The touch happened (good), with a "Do gaadiyan" label on the cars. No equal velocity arrows. | Equal green arrows ahead of both cars on "raftaar". The car drifts in on "chhoo" (label off). A small sparkle at the touch on "kam". |
| 24 | "kg" on empty road where the grey car had been; strokes through "kg" and "takkar ka zor"; the screen still for 4 s. | "takkar ka zor" on the grass on "zor". "kg" on both car roofs on "mass" with an arrow up to it. The green arrows shrink on "jaldi" with a sparkle, and a second arrow goes up to "takkar ka zor" on "badli". The L22 words fade on "takkar". |
| 25 | "Chapter 4: force" lit on card 3, but no magenta force arrow; the answered L10 question on the board. | A magenta arrow through the hand and box on "force", and a gold arrow from the cars' photo to card 3 on "baat". Board fixed (above). Camera 1.0 on the whole desk. |

## Still weak (needs BIE, not the form)

- L10's −80 on the mover's arrow (above).
- The far-lane occlusion itself (cause 1); a riding camera can still lose part of our own train behind the other one.
- L21: the farmer's view of the ball should be on the manch (train and ball from one gati model), as plan.md says.
- The flows behind the window (fields running back in the dibba and the khet) need a token for a landscape scroll; the
  kit has none.
