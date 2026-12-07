# The golden film of 11.6.3a, all 48 lines (2 December 2026)

**Golden.** Navin, 2 December 2026, 20:37: "haan yeh sahi hai yeh golden namuna hai bas agarbatti mein mahilla sar
ghumati hai tab thoda melting effect hai". The first golden film of a whole heading (BIE's golden films are whole
headings: "4 5 video se mera matlb 4 5 heading ki video se tha"). It was made by Claude outside BIE's own run, with
BIE's code; it is a namuna to learn the way from, like the script's gold standard in `bie/brain/namuna/`, and it never
goes into `tests/fixtures/passed_outputs/`.

**Held back:** a maker planning heading 11.6.3a itself (the Codex test, the VM Claude's test) must not be shown this
folder or the golden line numbers in `.claude/skills/bie-scene-planner/references/vyakaran.md`.

Its parts carry his verdicts:
- lines 1-10 and 20-48 as the dream film rounds made them ("10 mein se 9"; the dam's cutaway "10 mein se 10");
- the scientists' story, lines 11-19, as the blend of photo frames and models ("achha bana hai blend");
- line 17 on close frames of the doubting hall (job dream-img8);
- the room (lines 31-34) on closer frames after his note on the woman's head (job dream-img9), every pair measured for
  the whole frame and inside each face.

Files:
- `film.json`: BIE's film form, 17 shots, 48 lines. `studio_film.problems` and `dream_problems` are empty for it.
- `pictures/`: the 15 pictures its shots show (the first frame of each grid), 1280 px JPEG, named by
  `runs/golden-11.6.3a-film/pictures.json` on branch `blindtest-results`; added 3 December 2026 so the VM brains see the
  look the golden asked for (they had only its form). Never used in another heading's film (D8).
- `maps.json`: where each place and thing of the golden chhaya (`bie/brain/namuna_tags/11.6.3a.json`) sits in these
  pictures (schema `bie.world-map/1`), read by Claude on 7 December 2026 for padav 4's test of `bie/brain/chhaya_film.py`.
- `build-spec.json`: the spec `tools/film_build.py` built it from. Its paths point into the maker's working folder of
  that day; the pictures are on branch `blindtest-results` under `runs/vm-<job>-brain-image/images/` (grids split with
  `tools/grid_split.py`, in-between frames from `tools/film_tween.py`).

Which Codex job made each picture (prompts on branch `codex-jobs`, `prompts/<job>.json`):

| Shot | Lines | Picture | Job |
|---|---|---|---|
| G1 | 1-10 | v2-membrane | v2-img1 |
| P11 | 11 | d-lab-calm (2x2 grid, 4 frames) | dream-img7 |
| K12 | 12 | d-dio-lab (cutaway model) | dream-img6 |
| P13 | 13 | d-lab-nahi (4 frames) | dream-img7 |
| P14 | 14-15 | v2-mitchell (3 frames) | v2-img2 |
| G16 | 16 | d-dio-mitchell (cutaway model, ATP synthase head cut and turned) | dream-img6 |
| P17 | 17 | d-hall-doubt (4 frames, only heads move) | dream-img8 |
| J18 | 18 | d-jagendorf (the acid-bath experiment as a cutaway) | dream-img3 |
| P19 | 19 | d-nobel (4 frames) | dream-img4 |
| G6, G7, G8 | 20-30 | v2-atp, v2-ps2, v2-membrane again | v2-img1 |
| G9 | 31-34 | the room (4 frames, only her head moves) | dream-img9 |
| G10 | 35-37 | d-slope-ball, d-slope-push | dream-img2, dream-img1 |
| G11 | 38-44 | d-dam-section (cutaway; turbine and water cut and moved) | dream-img1 |
| G12 | 45-47 | the membrane again, turned | v2-img1 |
| G13 | 48 | v2-chloroplast | v2-img3 |
