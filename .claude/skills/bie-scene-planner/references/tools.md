# BIE's film tools: what each shows and how to run it

Everything here is in the repository. The film form is `bie/brain/studio_film.py` (`schema`, the director's
instructions, `problems`, `dream_problems`, `player_data`); the player is `bie/brain/studio_player.html`. If a line needs
something not listed, write it on the needs list and build it in BIE with a test; do not shrink the plan.

## The film form (per shot, per sentence)

- **Shot:** `id`, `title`, `place`, `visual` {`type`: photo | cutaway | diagram, `image_prompt`, `same_as` (the same
  picture again, rule D8), `turn` (90: the picture turned a quarter round), `parts` (cut parts: id, name, looks, seen,
  state), `steps` (state pictures for a big change of shape), `scene3d`}, `aside` (a side story or analogy), `dive`
  {x, y} (the camera dives from that point of the previous shot into this one), `enter` (from_line, zoom_out, turn),
  `mood` (calm, mystery, warm, bright, tense: the music bed), `figure` (the book's diagram in a panel or a small
  corner inset), `split` (two halves for a comparison), `sentences`.
- **Sentence:** `roman` (the script's line, exactly), `voice`, `zoom` {x, y, scale}, and what happens on it:
  - `pins`: a name on a thing, or a word card (`card`: a term, a year, a name that is not a thing in the picture, G3).
  - `moves`: a thing travelling a path (`points`, `count`, `ms`, `by` the part that carries it, `to` the place it ends;
    `water` for a flowing stream).
  - `reacts`: a meeting of molecules (inputs with where they came from, the place, outputs, `leave`).
  - `acts` on cut parts: push, try, back, nod, shake, swing, turn, spin, stop, open, loose, tight, squeeze, suck, grab,
    carry, stick, leave, arrive, glow, stretch, go. `toward` is the point (for swing, the pivot), `turns` the degrees.
    nod, shake and swing on several people at once are one crowd act; they start about 280 ms apart.
  - `effects`: rise, rain, glow, spin, spread, level, diffuse (a scent wandering at random), smoke.
  - `words`: big moving words for a new term: show, split, fly, join, count, gone, each `on` its word.
  - `sketch`: line, steps, arrow, measure, cloud, blob, dot, text, lens (a magnifier searching along its points),
    bubble (speech: points [mouth, centre], 1-7 words; pops in, fades after 2.8 s), shake (motion lines), sparkle,
    burst (claps); styles thought, ink, red, gold, chalk. `unsketch`: shatter, fade.
  - **The film cupboard (almaari), part 1** (`bie/brain/film_almaari.py`, 3 December 2026): `colour` on a sketch, a
    move, a big word or a count's beads takes any colour by name, English or Hinglish ("green"/"hara", "orange"/
    "narangi", "pink"/"gulabi", "yellow"/"peela", "sky"/"aasmani" ... 40 names) or "#rrggbb"; a kit molecule (H⁺, ATP)
    keeps its own colours and only its trail takes the colour. `hand: true` draws a line, arrow, measure, steps, ring
    or cloud as if by hand (rough.js, MIT). Sketch kinds `ring` (a circle round a thing: its centre and a point on it,
    or a `size`), `icon` (a clean mark from 74: check, x, clock, lightbulb, lock, key, eye, search, star, flame, droplet,
    zap, sun, cloud-rain, wind, snowflake, thermometer, leaf, atom, flask-conical, microscope, magnet, battery, scale,
    globe, ban, recycle ... or sahi, galat, sawaal, dhyan, ghadi, bulb, taala, aag, boond, bijli, chumbak, ped, lehar,
    parmanu; `size` in percent of the width, 1-30; the list is `bie/brain/almaari/icons.json`) and `formula` (a formula
    or a chemical equation in TeX, chemistry as `\ce{...}`: `\ce{2H2O -> O2 + 4H+ + 4e-}`, `\ce{NADP+ + H+ + 2e- ->
    NADPH}`, `\frac{1}{2}O_2`; drawn by MathJax when the film is built, on a dark plate, white or in its colour). A film
    page carries only the icons and formulas it uses, and rough.js only when a sketch is hand-drawn.
  - `sounds`: water, applause, murmur, match, glass, whoosh, pop, tick, chime, hum, page, pump (roll is made by the
    player for a rolling ball).
  - `voices`: the people's own words [{text, who: man | man2 | woman | woman2}], 1-6 words, in Kokoro's other Hindi
    voices; played after the teacher's line, with their bubbles and the crowd's sounds, one after another.
  - `count`: beads before and after when a line says a number; `real_time`: the real time when a process is shown far
    slower or faster; `board`: the film's open questions in a corner.
- Every timed thing takes `on`: the word of the line it happens on.

## Pictures

- **Codex image jobs** (₹0 on the ChatGPT plan): prompts on branch `codex-jobs` in `prompts/<job>.json`
  ({"schema": "bie.image-prompts/1", "version", "prompts": [{"id", "prompt"}]}), the job in `jobs/<job>.json`
  ({"job": "bie.vm-job/1", "id", "section": "image", "prompts": the raw URL, "max_images", "max_inr", "note"}). The VM
  writes `jobs/<job>.result.json` and the images to branch `blindtest-results`, `runs/vm-<job>-brain-image/images/`.
- **Grids of story frames:** one 2x2 grid, split at its white gutters into four 1280x720 frames:
  `python tools/grid_split.py GRID.png --out DIR` (writes `<stem>-1.png` .. `<stem>-4.png`).
- `vm_studio.image_uri(path, width)`: the picture as a WebP data URI (the film is one file that plays offline).
- `vm_studio.turned_picture`: a picture turned a quarter round on a 16:9 frame (the membrane stood up like the dam wall).

## Cut parts (the dam's turbine, a head, an arm)

- `vm_studio.cut_parts(film, placed, paths, folder, python=...)`: SAM finds each part from its inside and outside
  points and box (percent of the picture); LaMa (`bie/brain/picture_parts.py`, `LamaFiller`) fills the place it
  uncovers. `placed`: {shot id: {"parts": {part id: {"inside": [[x, y]...], "outside": [...], "box": [x0, y0, x1, y1]}}}}.
  Small side-on heads cut half see-through: leave them still and let bubbles and claps carry the shot.
- `vm_studio.patch_plates` (a part on grass, sky or a wall names `fill_from` [dx, dy] so a clean place of the same
  picture is copied under it), `apply_plates`.
- `whole_from`: a part half hidden in one frame takes its pixels from another frame where it is whole (the pushed ball).

## Story frames that move (Tareeka 1)

- `tools/film_tween.py OUT N FRAME_A FRAME_B ...` (run with the parts environment's Python): FILM draws N frames between
  each two neighbours (about 15 s a frame on the CPU). It measures each pair first (`jump`, optical flow): above
  `SMOOTH_MAX` = 7.5 the pair is a cut, no frames; inside each face (`face_jump`, YuNet, MIT, pinned) above
  `FACE_MAX` = 25 too; `--trust a|b` lets a pair you watched frame by frame through. Writes `tween-report.json`.
- `film_tween.checked(made, base=...)`: measures every pair again when the film is built, so no old file escapes.
- A sentence's `clip` {frames, order, fps}: the flip-book the player shows under the drawings (built by
  `tools/film_build.py` from the spec's `flips`).

## Depth, 3D, sound, voice

- `tools/film_depth.py` / `vm_studio.depth_maps`: depth maps (Depth Anything V2 Small, CPU) for the 2.5D camera.
- `tools/film_3d.py`, `bie/brain/scene3d.html`, `vm_studio.scene_clips`: three.js scenes (people, sets lab, mlab,
  beakers, hall, none) rendered frame by frame. Navin did not take up 3D people; keep it for objects.
- The rail world (set `rail`, 25 December 2026): tracks, trains, a bridge over a river, fields, trees and poles, built by
  code; each train moves by a gati model BIE holds (`bie/brain/saancha/gati_namune/`, e.g. `keph102_2_1`: `apni`,
  `bagal`, `ulti`, `pul_train`), so the picture and the teacher's numbers are one motion. Use it where the line is about
  WHO WATCHES FROM WHERE (a farmer's field, a train window: camera keys with `pos_on`/`at_on`), a long thing against a
  point (`bindu`), or a moment on a clock (`ghadi`). Navin, 25 December: 3D where it explains better (physics,
  geography, history, polity), not for biology's molecules; the way is still chosen line by line (photo for real people
  and places, 2D for graphs and numbers).
- `bie/brain/film_sound.py`: every sound made by code (no library), the music bed by mood, the 14-person applause.
- `bie/brain/studio_voice.py`: Kokoro (hf_alpha, female) for the teacher until Navin's own voice is ready; `side_say`
  for the people's words.

## Build, watch, MP4

- `python tools/film_build.py SPEC.json`: one tool for the whole build (its docstring has the spec). Writes the page and
  `build-report.json` (BIE's checks, missing pictures, English, cut parts, every frame pair's jump and which became cuts).
- `python tools/film_watch.py PAGE OUT_DIR`: plays the film whole, full screen, records it, checks the screen four times
  a second and every line's motion, then makes the MP4 with voice, side voices, sounds and music (`watch.json`,
  `film.mp4`). Then extract frames yourself (ffmpeg) and look at every line.

## Checks that stop a film

`studio_film.problems(film, question)` (the script's lines in order, a shot for each subject, timing on words, path
ends, joinings, labels, still lines and more), `studio_film.dream_problems(film)` (the newer tools used rightly),
`studio_film.missing_pictures`, and the watcher's screen problems.
