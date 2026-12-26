## 26 December 2026 · 2.1e (Physics, point object), job ph18e: what this film's review taught

- A supposition line ("Train ko bindu maano ... 20 second") was anchored as a real moment of the manch's clock. The player
  keeps only anchors that grow in time and silently drops the rest, so the real moments after it (L31 "ghadi 0", L32
  "20 second") were lost: the clock read 20 s where the voice said 0. For BIE: a "maano/agar" line is not a story moment;
  when anchors are not increasing, keep the later real ones and report the dropped ones. Review rule: on every manch
  line that says a time, read the clock in the frame.
- A riding camera came from "apni lambai" (its own length) and brought 2.1d's "aapke liye 0" label into a size lesson.
  For BIE: "apni" is no riding word unless the line rides (train se, khidki, seat).
- A manch scene can hold a line it cannot show: L16's whole-day 1400 km trip on a 150 m plate gave a "1400 km" card
  under a seconds clock. A line seen from a map (dekha_se "Rail ka naksha") goes to the map's shot; the review can move
  it there with `same_as` (no new picture) and re-index the manch shot's cams, cards, marks and anchors.
- Code moves "the thing whose place the road starts at". When the line's own thing is not cut (a kit dot, an unseen
  train), it moved the whole Phone or nothing and drew a road line. A line whose dekhna says "bindu chale" needs a
  `moves` of a "dot" (one, with `to` a word the line says, so it plays once and fills the line).
- A word matching a place's name puts a ring on empty land ("lagbhag" → "lagbhag sahi tasveer", "sahi" → the same).
  Look for rings and pins on nothing; a label belongs on its thing (the pan, the glass bar, the stopwatch).
- `act` "leave" on a cut part removes it for the rest of the shot (the bindu left on L24, so L25-26 had no dot). "mitna"
  of labels is texts that fade, never the thing leaving.
- An analogy pin from the world's misaal_ka_mel ("= Earth ka rotation") lands even when its names are not mapped.
  Remove it in the review when the lines never say it.
- A grid of four balance states played as flips works well (empty → loaded → slightly → fully tipped); its pins must
  sit where they hold in the last frame (the shot's picture).
- Cards cut with "…" are unreadable; write each manch card short, with its numbers (cards are the scene's `cards` and
  each sentence's `stage_texts`).
