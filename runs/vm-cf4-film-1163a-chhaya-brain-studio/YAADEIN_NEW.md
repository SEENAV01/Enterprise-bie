## 2026-12-07 · h11-6-3a made from its chhaya (job cf4), the VM Claude's own review

- **Icons are broken in BIE's player (fix in BIE, Seekh → BIE).** `sketchDo` (kind `icon`) places the icon with an SVG
  `transform` attribute, then `skPop` sets CSS `transform-origin: center; transform-box: fill-box` and animates a CSS
  `transform`. During the 0.45 s pop the CSS transform replaces the attribute: the icon flashes huge at the top-left
  (a giant flask and tick over CHEMIOSMOTIC). Afterwards the kept origin moves every icon (12 - size/2) % right and
  (12 - size/2)·16/9 % down. Fix: wrap the icon in an outer `<g>` that carries the translate, and pop the inner one
  (or set the place with x/y like formulas do). Until then, a ✕ is two red hand lines, a ✓ one three-point green
  line, and "?" / "+" are text sketches; they land where they are put.
- **Kit molecules are big.** ATP or NADPH at size 1.3-1.6 is a third of the frame and hides the protein it comes from.
  A pop beside a protein is size 0.5; keep its end at least 8 % inside the frame.
- **Effects and `arrows` stay for the whole shot.** A glow left on a molecule that "was never found" kept it on screen
  as an orange ghost for two more lines; diffuse grains from a general line stayed as white sparkles over the scent
  (Navin rejected sparkles for a smell). Use a glow only where the thing stays; spread a general "cheez" with moves of
  dots (they end with the line); a scent is haze only; pressure arrows that must go are sketches you can unsketch.
- **A pin's x, y is the thing.** BIE draws a ring there and puts the name beside it: a pin set "just above" ADP ringed
  empty space. Put the point on the thing.
- **The board of open questions sits in the bottom-right corner.** Before using it, check that corner of every picture
  where it shows; here it covered ADP's empty phosphate slot, the very place line 7 asks about. Left out of this film.
- **A soft glow cannot be cut.** SAM took the whole hydrogen atom (cloud and proton) and LaMa refilled the hole with a
  blurred cloud, so "the electron leaves" showed the proton vanishing. Cut the hard thing (the proton) and move it out of
  the cloud with the camera following; the cloud left behind reads as the electron gone.
- **A ring needs the thing still there when it is drawn.** A trip with `to` "" plays once and fades; the ring of line 26
  was drawn around nothing. A thing to be ringed hovers on a small `loop` till the shot ends.
- Story worlds worked as photo grids with flips: faces that changed more than 25 played as cuts, not melts (lab hand,
  Mitchell's head turns, Nobel). Jagendorf's experiment as four state frames of one bench read clearly in one line.
- The turned membrane (same_as + turn 90) stood like the dam wall exactly as planned, the dam inset in its corner.
