## 26 December 2026 · 2.2a (Physics, instantaneous velocity), job ph19a: road picture + manch, code form reviewed

- **Never place a word-name on empty sky or field in maps.json.** BIE's eyes grow every name's point into an area. A
  word ("kitni tezi", "displacement", "doori") put on empty sky became the whole sky, and code lit it as an `area`
  over half the screen. Put a word on the thing it names (the car, the road between two places), or leave it out
  and write it in the review as text.
- **The code form gave a car `push` with the stopwatch as `with_part`.** The stopwatch flew across the sky with the
  car and left a copy behind. A clock in the same picture is never a pusher: use `go` for the vehicle, `spin` for the
  clock while time runs, and `stop` when the instant freezes.
- **`spin` turns clockwise.** The Earth seen from above its North Pole turns anticlockwise: use `turn` with negative
  degrees (at most 3 acts a sentence).
- **Codex drew the car twice too large the first time** (11 % of the width for a 4 m car in an 80 m road). Ask for
  "TINY, about one twentieth of the width, less than half as long as the pole is tall"; the redraw came out at 5 %.
- **Manch anchors from a "kab" fact are a trap.** "Gaadi ko 4 ghante lage" anchored line 34 at t = 14400 s, so the
  car drove past the end of the trip for the whole shot. Mend it in the manch's terms: an anchor on each line at the
  model moment it speaks of (signal 4130 s, highway 7000 s), so the car's own speed label plays the speedometer.
- **A manch camera that follows the car 30 m wide hides the origin.** For a number-line scene, one fixed camera wide
  enough for every named place (0 to 50 m) and a `markers` flag at x = 0.
- **film_check's "no picture" for manch shots is the check's fault** (it skips `same_as` and `scene3d`, not
  `type: manch`). It should be fixed in BIE with a test.
