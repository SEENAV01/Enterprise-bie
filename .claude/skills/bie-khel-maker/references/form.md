# The two files you write

Points are percents of the film's picture (x from the left, y from the top), as in `film/maps.json`. Ids are short
lowercase words (`ps2`, `atp-head`). The examples below are from another chapter (respiration's electron transport),
so nothing here is a ready answer for your heading.

## world-plan.json (`bie.khel-world/1`)

```json
{"schema": "bie.khel-world/1", "film_world": "<a world name of film/maps.json>", "light": false,
 "places": [
   {"id": "c1", "name": "Complex I", "film": "Complex I"},
   {"id": "q", "name": "Ubiquinone", "film": "UQ", "aliases": ["UQ"]},
   {"id": "head", "name": "F1", "at": [71, 86], "aliases": ["ATP synthase"]},
   {"id": "gap", "name": "gap", "at": [48, 70], "hidden": true}],
 "regions": [
   {"id": "ims", "name": "Intermembrane space", "film": "Intermembrane space", "at": [[60, 30]]},
   {"id": "matrix", "name": "Matrix", "at": [[40, 80], [80, 85]]}],
 "faces": {"c1": "c1", "head": "head", "wall": [33, 72]},
 "cams": {"start": ["c1", "q"], "end": ["head", "gap"]},
 "pair": {"id": "duo", "mark": "2e⁻", "start": "c1", "spots": {"c1": "c1", "q": "q", "c1up": [20, 18]}},
 "parts": [{"id": "q", "kind": "carrier", "at": [28, 43], "who": "q", "face": [-1.6, -0.9]},
           {"id": "head", "kind": "turn", "at": [71, 86]}]}
```

- `film_world`: the picture the game plays on, by its world name in the film's maps.
- `places`: everything the learner drops on, taps or watches. `film`: the film map's own name for it (its point and
  area come from the map; code puts the place at the middle of the thing). Without `film`, give `at`. `hidden`: a place
  with no name on screen (a crack that appears later). `aliases`: other names the lines use.
- A barrier the heading teaches (a thick cell wall, a membrane that gases cannot cross) is a hidden place with
  `"wall": true` and its lines in percent, gaps left open where things do cross: `{"id": "bswall", "name": "Bundle
  sheath wall", "at": [42, 70], "hidden": true, "wall": true, "paths": [[[42, 0], [42, 42]], [[42, 56], [42, 100]]]}`.
  A wrong shot (sling or gun) that crosses it hits it with a thud and falls (Navin, 14 December 2026: the play's move is
  the science's move); a right shot is never stopped.
- `regions`: the fields beads wait in (a side of a membrane, a pool of molecules). One point per separate piece (`at`:
  the fields above and below a sac are one region with two points). `film` when the map names its area. `bead`: what
  this field's beads are, a name from BIE's molecule kit (`CO2`, `ATP`, `RuBP`...); H⁺ when it is not given. A pool on
  open ground (no area of its own on the picture, such as a patch of empty stroma) holds its beads in a disc round its
  point: `r`, percent of the picture's width (8 when not given); keep pools on one open field apart.
- `faces`: who speaks from where: a place id (the face sits on the upper part of that thing) or a point. Every speaker
  in `cast` needs a face: here, a moving part's `face`, a thing's face (`thing_faces` in the form), or the pair.
- `cams`: views, each a group of places (and regions) that must be in view together. A view taller than about four
  fifths of the picture does not fit a phone in landscape: code names it, and you split it.
- `pair`: the travelling characters (two electrons, a ball and a hand). `spots`: where they can stand: a place id or a
  point (a point above a place for "they jump up").
- `parts`: what moves out of the picture. `carrier`: carries things and riders from place to place (cut from the
  picture, its home is where it was); `face` is the offset of its face from its middle, in percent. `turn`: turns when
  things flow through it (code makes its turning frames from the cut).

## khel.json (`bie.khel/1`)

```json
{"schema": "bie.khel/1", "units": "percent", "id": "<heading>", "section": "<heading number>",
 "title": "...", "book_name": "NCERT · Biology XI · Ch 14",
 "title_card": {"kicker": "BIE · XI, <heading>", "text": "<two lines: who the learner helps, what to do>",
                "legend": [{"kind": "pair", "t": "Duo = 2 e⁻"}, {"kind": "bead", "t": "1 moti = 1 H⁺"}],
                "note": "<the honest note: the game's target is not the cell's ratio>"},
 "cast": {"duo": {"name": "Duo", "colour": "#1c7ed6", "voice": "electron"},
          "c1": {"name": "Complex I", "colour": "#2f9e44", "voice": "deep"}},
 "thing_faces": {"nadh": "nadh"},
 "things": {"nadh": {"what": "NADPH", "label": "NADH", "pill": "#1c7ed6"}, "o2": {"what": "O2", "label": "O₂"},
            "patch": {"art": "patch", "label": "Oily patch"}},
 "counts": {"ims": 2, "matrix": 6}, "meter": {"a": "ims", "b": "matrix", "label": "H⁺"},
 "challenge_counts": {"ims": 6, "matrix": 2},
 "goals": [{"label": "ATP", "colour": "#e8590c"}],
 "rounds": [{"n": 1, "title": "Round 1", "sub": "naam ke saath", "names": true, "book": true, "intro": ["r1"]},
            {"n": 2, "title": "Round 2", "sub": "bina naam + what if", "intro": ["r2"]},
            {"n": 3, "title": "Round 3", "sub": "ulti duniya", "mirror": true, "intro": ["r3"]}],
 "lines": {...}, "beats": [...], "challenge": [...]}
```

- `cast`: every speaker. `voice`: one of `deep`, `bright`, `quick`, `low`, `warm`, `calm`, `big` (BIE's game voices) or
  BIE's character voices `electron`, `proton`, `wall`. Give neighbours different voices.
- `things`: what can be dragged, carried, joined or made. `what`: a name from BIE's molecule kit (`H+`, `e-`, `H2O`,
  `O2`, `CO2`, `Pi`, `ATP`, `ADP`, `NADPH`, `NADP+`, `RuBP`, `3-PGA`, `G3P`, `glucose`, `PEP`, `pyruvate`, `OAA`,
  `malate`) draws it as a molecule; otherwise `pill` (a colour) draws a labelled pill; `art: "patch"` a patch.
- `counts`: beads in each region at the start of every round (`challenge_counts` for the challenge's picture).
  `meter`: the two regions whose difference the top bar shows.
- `goals`: what the round makes, each made by an act's `out` (its `label`).
- `rounds`: round 1 `names: true` (names on the picture) and `book: true` (the book cards play); one round
  `mirror: true`. `intro`: line ids said at the round's start.

### lines

```json
"q_c1": {"who": "duo", "en": "Who takes us first from NADH?", "hi": "NADH se humein pehle kaun leta hai?",
         "dev": "एन ए डी एच से हमें पहले कौन लेता है?", "ask": true},
"b_c1": {"who": "c1", "en": "<the book's sentence, word for word>", "hi": "<its meaning, simply>",
         "dev": "<the same, for the voice>", "book": "NCERT XI 14.4"},
"eq_x": {"who": "c1", "en": "NADH → NAD⁺ + H⁺ + 2e⁻", "hi": "...", "dev": "...", "eq": "NADH → NAD⁺ + H⁺ + 2e⁻"}
```

- `en` on screen, `hi` the captions, `dev` the voice (Devanagari; numbers and symbols written as spoken words). In the
  game stage you write `en` only and check with `--en-only`: BIE's language step writes `hi` and `dev` after your check
  passes, and again for any line whose `en` you change.
- No line, label or title names the book ("the book says", "NCERT", "kitaab"): the character says it in its own words
  (BIE's check refuses it; a `book` line is the book's own sentence and is exempt).
- `book`: the line's `en` is the book's own sentence (code checks it against the chapter; `…` may leave words out,
  in order). A line without `book` shows "Yaad rakho" on its card when it is a card.
- `ask: true` on question lines. At most 190 characters in `en` and in `hi`.
- `naya: true` on a line whose fact, example or number is your own: not in lines.md (the script) or book.md (SKILL rule
  25). BIE's code registers check it, and NAYA.md carries it to the heading's script record and notes. Never on a
  `book` line.

### beats (in order; `rounds: [2]` limits a beat to those rounds)

- `{"say": "<line>", "mood": "joy"}`: a character speaks (`mood`: `joy`, `sad`, `sleep`).
- `{"book": "<line>"}`: the book card with the line (plays in rounds with `book: true`, or in the beat's `rounds`).
- `{"eq": "<line>"}`: an equation card, said without a bubble.
- `{"cam": "<view>"}`, `{"face": ["<who>", "awake"]}`, `{"target": "<line>"}` (the round's goal said over the whole
  picture), `{"judge": "<predict key>", "ok": "<line>", "no": "<line>"}` (answer a prediction after the what-if ran).
- `{"do": [ {act}, ... ]}`: the world moves. Acts (one name each):
  - `{"wake": {"place": "c1", "to": "c1up", "hole": true, "wake_face": "c1"}}`: light or a push wakes a place; the
    pair jumps to a spot; `hole`: the place is left short of electrons.
  - `{"light": {"place": "c1"}}`: light falls on a place.
  - `{"hop": {"to": "q", "via": "c1", "wake_face": "q"}}`: the pair goes to a place or spot.
  - `{"bring": {"thing": "nadh", "from": [20, 70], "to": [24, 60]}}`: a thing comes in.
  - `{"split": {"thing": "water", "at": [16, 52], "out": [{"what": "H+", "n": 2, "to": "ims"}], "rise": "[O]",
    "close": "c1"}}`: a thing breaks into beads that go to a region; `rise`: a label floats up.
  - `{"carry": {"carrier": "q", "take": {"what": "H+", "n": 2, "from": "matrix"}, "to": [34, 44], "drop": "ims",
    "rider_to": "c3", "wake_face": "c3"}}`: a carrier takes beads from a region, moves, drops them in another; the
    pair rides and gets off at `rider_to`.
  - `{"join": {"at": "c4", "thing": "o2", "take": {"what": "H+", "n": 2, "from": "matrix"},
    "out": {"label": "Water", "colour": "#1c7ed6"}, "away": true}}`: things meet at a place and make an output.
  - `{"flow": {"n": 3, "from": "ims", "via": "base", "to": "matrix", "turn": "head", "thing": "adp",
    "out": {"label": "ATP", "colour": "#e8590c", "to": [85, 82]}}}`: beads flow through a place, turning a part,
    and make an output.
  - `{"leak": {"at": "gap", "n": 3, "from": "ims", "to": "matrix", "turn": "head"}}`: beads leak through a crack.
  - What makes a way teach (Navin, 14 December 2026, 13:09; all optional, all checked):
    - a why or recall question BIE may argue as a debate: `"proof": "<a book line's id>"`, the book's own sentence that
      settles it; after the right speaker is chosen the learner picks it from three of the game's book lines, then the
      one who argued wrong owns it in its own reason (`x`);
    - a wrong statement one word away from true: `"fix": {"word": "bundle sheath", "right": "mesophyll", "wrong":
      ["xylem", "guard"]}` on that option; marked false in a true-or-false, the learner then swaps the word to make it
      true (`word` must be in the option's text);
    - a basket with counts (the scale, played as a shop): `"makes": "PEP"`, what the price buys;
    - a predict: `"try": "▶ PEPcase band karo"`, the button the learner presses to make it happen after guessing.
  - A join or a split that is a reaction the heading teaches carries it as `"eq"`, written with molecules of BIE's kit
    and counts: `{"join": {"at": "pepcase", "thing": "pep", ..., "eq": {"left": [[1, "PEP"], [1, "HCO3-"]],
    "right": [[1, "OAA"], [1, "Pi"], [1, "H+"]]}}}`. The child taps its arrow and the products come with a cheer
    (Navin, 14 December 2026: "reactions ka text with their chemical formulae"; "reaction interactive way mein aaye
    with hurray sound"). BIE writes each formula from the kit (RDKit drew it from the structure) and its check refuses
    a reaction that does not balance, atom by atom and in charge: add the water, H⁺, Pi or NADP⁺/NADPH it needs. Use
    only molecules the script or the book names, besides such helpers; the kit's names: H2O, O2, CO2, HCO3-, Pi, ATP,
    ADP, NADPH, NADP+, RuBP, 3-PGA, G3P, glucose, PEP, pyruvate, OAA, malate, aspartate, and H+.
  - `{"seal": {"at": "gap", "thing": "patch", "wake_face": "wall"}}`: the crack is closed.
  - `{"cam": "<view>"}`.
  Every move needs a question since the last move, or `"auto": true` with `"why_auto": "<reason>"` on the beat.
- Questions (each has `ask`, `key`, `label` (a short name for the score card), `q` (its line), `hint` (a line, not for
  predict), and usually `cam`, `focus` (a place to light up), `demo` (a line said while the answer is shown)):
  - `drag`: `"items": ["sun"]` (things on the picture: `sun`, `pair`) or `"tray": ["nadh", "o2", "co2"]` (a pocket),
    `"right": [["nadh", "c1"]]` (more pairs are other right answers), `"wrong": {"co2": "<line>", "@c3": "<line>",
    "o2@c1": "<line>", "*": "<line>"}`: a wrong thing, a wrong place, that thing on that place, anything else. Every
    tray thing that is not right needs its own line.
  - `choose`: `"options": [{"id": "a", "t": "<text>", "ok": true}, {"id": "b", "t": "...", "x": "<line why wrong>"}]`;
    `"why": true` makes it a why question (double points). Exactly one `ok`.
  - `multi`: as choose, several `ok`; the learner ticks and checks.
  - `predict`: as choose, before a what-if runs; no hint; `judge` it after.
  - `arrow`: `"pads": [{"id": "matrix", "at": "matrix", "label": "Matrix"}, {"id": "ims", "at": "ims"}]`,
    `"right": ["matrix", "ims"]` (from, to); a pad sits `at` a place, region or spot, or at `x`, `y` (percent).
  - `gate`: pads as arrow, `"right": "base"`, `"wrong": {"<pad>": "<line>"}` for every other pad, `"from": [60, 62]`
    and `"show": [[60, 62], "base", [80, 84]]` (the way shown when the answer is shown).
  - `basket`: `"at": "c4"`, `"title": "..."`, `"have": ["2e⁻ Duo"]`, `"tray": [...]`, `"need": [...]`,
    `"decoys": {"<thing>": "<line>"}` (each wrong thing), `"missing": {"<thing>": "<line>"}` (each needed thing),
    `"button": "Make water"`. When the number matters (3 ATP and 2 NADPH per CO₂), give `"need_n": {"atp": 3,
    "nadph": 2}` and `"extra": {"<thing>": "<line>"}` (said when too many are put on): it is played on a balance.
- How a game is played is BIE's code's choice (`bie/brain/khel_jod.py`), round by round, at least three questions a
  round with a mechanism: a drag of a thing may be a sling, a launcher or a conveyor; a choose question whose every
  option is a thing's exact label and whose `focus` is a place (where the thing goes) may be any of these too; a why or
  recall question may be a debate of two characters or true-or-false statements; a basket a catch (a balance with
  `need_n`); a gate with `from` a railway switch; each later round gets a twist (the dark with a torch, or a clock); the
  challenge a style (a boss, a fast round) and its order as dominoes. Written as `as_by_round`, `twist`,
  `challenge_style` and a challenge order's `as` in the built form. Write the question's shape and answers; to let the
  code choose, put the things a question is about in `things` with the labels its options use, give a gate its `from`,
  counts as `need_n`, and every wrong option its own reason (a debate says it, a true-false marks it). Do not write `as`
  unless a mechanism is the only fair way to ask.

### challenge (no help; mistakes come first next time)

```json
[{"key": "order", "t": "order", "label": "Kadi ka kram", "line": "c_order", "p": "Tap them in order.",
  "items": ["Complex I", "UQ", "Complex III"]},
 {"key": "d1", "t": "pick", "kind": "H⁺ ki disha", "label": "...", "p": "Complex I pumps H⁺ into the…",
  "o": ["intermembrane space", "matrix", "outer membrane"], "a": 0},
 {"key": "b1", "t": "blank", "label": "Book: ...", "p": "<the book's sentence with ____ for one word>",
  "o": ["<right>", "<wrong>", "<wrong>"], "a": 0},
 {"key": "wi", "t": "pick", "why": true, "kind": "what if", "label": "...", "p": "<what if ...?>",
  "o": ["...", "...", "..."], "a": 0, "after": "<a book line said after>"}]
```

`items` are in the right order. A `blank`, with its right word put in, must be the book's sentence, and that
sentence a book card shown in the play. Every pick and blank has three options at least, each a real mistake; a pick's
answer is said in the play (a what-if is reasoned, so it may be new). Directions, blanks and what-ifs: a few each (the
demo had one order, four directions, four blanks, one what-if).
