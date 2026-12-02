# The film of 11.6.3a, all 48 lines (2 December 2026)

**State: Claude's demo, awaiting Navin's verdict on the whole film. Not golden, not in `tests/fixtures/passed_outputs/`.**
Its parts carry his verdicts: lines 1-10 and 20-48 as the dream film rounds made them ("10 mein se 9"; the dam "10 mein
se 10"); the scientists' story, lines 11-19, as the blend he passed at 19:22 ("achha bana hai blend"), with line 17 on
new close frames after his note of 19:29. When he passes the whole film, this folder becomes the golden namuna of a
heading's film; until then learn from its parts by their verdicts.

- `film.json`: BIE's film form, 17 shots, 48 lines, filled by Claude. `studio_film.problems` is empty for it.
- `build-spec.json`: the spec `tools/film_build.py` built it from. Its paths point into the maker's working folder of
  that day; the pictures themselves are on branch `blindtest-results` under `runs/vm-<job>-brain-image/images/`.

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
| G9 | 31-34 | the room (4 frames) | dream-img1 (d-room-grid) |
| G10 | 35-37 | d-slope-ball, d-slope-push | dream-img2, dream-img1 |
| G11 | 38-44 | d-dam-section (cutaway; turbine and water cut and moved) | dream-img1 |
| G12 | 45-47 | the membrane again, turned | v2-img1 |
| G13 | 48 | v2-chloroplast | v2-img3 |

Measured at build: every story frame pair under 7.5 except four pairs that became cuts (the lab's head turns, Mitchell
bent over → finger up) and one watched and trusted (Mitchell finger up → hand raised, 9.5); 0 problems; 4.4 minutes of
voice.
