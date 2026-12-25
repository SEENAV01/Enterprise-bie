# BIE istemal register

Made by `python -B tools/istemal.py` (Navin, 21 December 2026: what BIE has built is worth something only when production uses it). **Ran** means a recorded run's own process called it (each VM studio job writes `ISTEMAL.json`); **reachable** means a stage's code could reach it by imports and file names, which over-counts. Read this before building anything new: reuse what runs, wire in or retire what does not.

Recorded runs: 46 (film, naksha, saancha, script, tags): vm-m1-saancha-1242-brain-studio, vm-ph2b-motion-naksha-brain-studio, vm-ph3-motion-21-fresh-brain-studio, vm-ph3c-motion-21-lean-brain-studio, vm-ph3f-motion-21-fresh-fix-brain-studio, vm-ph4-motion-22-fresh-brain-studio, vm-ph5-motion-24-fresh-brain-studio, vm-ph6a-motion-23-fresh-brain-studio, vm-ph6b-motion-23-perheading-brain-studio, vm-ph6c-motion-23-lean-brain-studio, vm-ph6f-motion-23-fresh-fix-brain-studio, vm-ph7-chhaya-21-brain-studio, vm-ph8d-film-21d-abhi-brain-studio, vm-ph8e-film-21e-abhi-brain-studio, vm-ph9d-film-21d-3d-brain-studio, vm-ph9e-film-21e-3d-brain-studio, vm-w10-chhaya-122-brain-studio, vm-w10a-film-122a-brain-studio, vm-w10b-film-122b-brain-studio, vm-w10c-film-122c-brain-studio ...

- bie/brain (the new brain): 126 files; 124 reachable; 47 ran in a recorded run; functions: 749 of 2475 ran
- tools: 165 files; 57 reachable; 17 ran in a recorded run; functions: 182 of 1076 ran
- the older bie packages: 1723 files; 768 reachable; 3 ran in a recorded run; functions: 18 of 6131 ran

## The steps each recorded run took (minutes)

| Run | Stage | Status | Steps |
|---|---|---|---|
| vm-m1-saancha-1242-brain-studio | saancha | ok |  |
| vm-ph2b-motion-naksha-brain-studio | naksha | ok |  |
| vm-ph3-motion-21-fresh-brain-studio | script | needs_fix |  |
| vm-ph3c-motion-21-lean-brain-studio | script | ok |  |
| vm-ph3f-motion-21-fresh-fix-brain-studio | script | needs_fix |  |
| vm-ph4-motion-22-fresh-brain-studio | script | ok |  |
| vm-ph5-motion-24-fresh-brain-studio | script | needs_fix |  |
| vm-ph6a-motion-23-fresh-brain-studio | script | needs_fix |  |
| vm-ph6b-motion-23-perheading-brain-studio | script | ok |  |
| vm-ph6c-motion-23-lean-brain-studio | script | needs_fix |  |
| vm-ph6f-motion-23-fresh-fix-brain-studio | script | needs_fix |  |
| vm-ph7-chhaya-21-brain-studio | tags | ok |  |
| vm-ph8d-film-21d-abhi-brain-studio | film | needs_fix | claude: plan 20.83, codex: pictures 6.61, pairs measured 0, claude: place 6.41, codex: pictures again 1.04, claude: place again 0.68, build 1 2.16, look 1 1.25, frames 0, claude: review 6.3, waited for the machine 3.67, build 2 1.35, look 2 1.04, render mp4 4.47, mp4 0.3 |
| vm-ph8e-film-21e-abhi-brain-studio | film | needs_fix | waited for the machine 2.46, claude: plan 27.15, codex: pictures 5.09, pairs measured 0.03, claude: place 6.52, codex: pictures again 1.66, claude: place again 2.93, in-between frames 1 1.27, build 1 1.91, look 1 2.36, frames 0, claude: review 7.11, build 2 0.89, look 2 1.57, render mp4 14.39, mp4 0.4 |
| vm-ph9d-film-21d-3d-brain-studio | film | needs_fix | claude: plan 25.4, codex: pictures 4.49, pairs measured 0, claude: place 4.34, build 1 4.69, look 1 1.5, frames 0, claude: review 6.8, waited for the machine 4.98, build 2 2.56, look 2 1.49, render mp4 14.28, mp4 0.36 |
| vm-ph9e-film-21e-3d-brain-studio | film | needs_fix | waited for the machine 18.39, claude: plan 28.65, codex: pictures 4.14, pairs measured 0.03, claude: place 6.01, codex: pictures again 1.36, claude: place again 1, in-between frames 1 4.03, build 1 5.31, look 1 1.67, frames 0, claude: review 9.05, in-between frames 2 0, build 2 3.8, look 2 1.67, render mp4 12.82, mp4 0.41 |
| vm-w10-chhaya-122-brain-studio | tags | ok |  |
| vm-w10a-film-122a-brain-studio | film | needs_fix | claude: plan 17.04, codex: pictures 6.92, pairs measured 0, claude: place 3.92, codex: pictures again 2.73, claude: place again 1.45, waited for the machine 18, eyes 0.51, code: form 0, build 1 1.28, look 1 1.29, render mp4 8.87, mp4 0.27; review: off |
| vm-w10b-film-122b-brain-studio | film | needs_fix | waited for the machine 3.16, claude: plan 16.65, codex: pictures 6.23, pairs measured 0.02, claude: place 4.54, codex: pictures again 1.14, claude: place again 0.33, eyes 0.54, code: form 0.01, in-between frames 1 2.5, build 1 1.96, look 1 3.12, render mp4 12.43, mp4 0.57; review: off |
| vm-w10c-film-122c-brain-studio | film | needs_fix | claude: plan 13.22, codex: pictures 4.73, pairs measured 0, claude: place 4.3, codex: pictures again 1.23, claude: place again 0.45, eyes 0.4, code: form 0.01, build 1 1.8, look 1 2.1, render mp4 10.81, mp4 0.54; review: off |
| vm-w10d-film-122d-brain-studio | film | needs_fix | claude: plan 14.63, codex: pictures 4.89, waited for the machine 0.86, pairs measured 0, claude: place 4.81, codex: pictures again 1.18, claude: place again 0.71, eyes 0.37, code: form 0.01, build 1 1.19, look 1 1.74, render mp4 8.42, mp4 0.46; review: off |
| vm-w10e-film-122e-brain-studio | film | needs_fix | waited for the machine 7.56, claude: plan 13.86, codex: pictures 4.62, pairs measured 0, claude: place 4.06, codex: pictures again 1.06, claude: place again 0.47, eyes 0.35, code: form 0, build 1 1.18, look 1 2.21, render mp4 8.41, mp4 0.46; review: off |
| vm-w10f-film-122f-brain-studio | film | needs_fix | claude: plan 16.4, codex: pictures 7.18, waited for the machine 1.87, pairs measured 0, claude: place 4.72, codex: pictures again 2, claude: place again 1.26, eyes 0.56, code: form 0, build 1 2.21, look 1 2.19, render mp4 15.58, mp4 0.66; review: off |
| vm-w11-chhaya-126-brain-studio | tags | ok |  |
| vm-w11a-film-126a-brain-studio | film | needs_fix | claude: plan 18.95, codex: pictures 6.1, pairs measured 0, claude: place 9.61, codex: pictures again 1.55, claude: place again 0.8, waited for the machine 1.04, eyes 0.49, code: form 0.01, build 1 1.51, look 1 1.49, render mp4 11.15, mp4 0.47; review: off |
| vm-w11b-film-126b-brain-studio | film | needs_fix | waited for the machine 0.54, claude: plan 14.07, codex: pictures 4.91, pairs measured 0, claude: place 3.8, codex: pictures again 2.77, claude: place again 1.46, eyes 0.36, code: form 0, build 1 0.91, look 1 1.43, render mp4 7.91, mp4 0.38; review: off |
| vm-w11c-film-126c-brain-studio | film | needs_fix | waited for the machine 5.28, claude: plan 18.06, codex: pictures 5.13, pairs measured 0.01, claude: place 2.89, codex: pictures again 0.86, claude: place again 0.34, eyes 0.44, code: form 0, in-between frames 1 0.1, build 1 0.93, look 1 0.77, render mp4 5.07, mp4 0.3; review: off |
| vm-w11d-film-126d-brain-studio | film | needs_fix | claude: plan 14.79, codex: pictures 4.89, waited for the machine 0.51, pairs measured 0, claude: place 5.56, codex: pictures again 1.5, claude: place again 0.68, eyes 0.39, code: form 0, build 1 1.02, look 1 1.32, render mp4 15.46, mp4 0.37; review: off |
| vm-w11e-film-126e-brain-studio | film | needs_fix | waited for the machine 11.76, claude: plan 17.47, codex: pictures 5.3, pairs measured 0, claude: place 3.51, eyes 0.5, code: form 0.01, build 1 1.7, look 1 1.63, render mp4 6.91, mp4 0.43; review: off |
| vm-w11f-film-126f-brain-studio | film | needs_fix | claude: plan 12.36, codex: pictures 1.41, pairs measured 0, claude: place 2.69, codex: pictures again 1.38, claude: place again 0.91, waited for the machine 8.56, eyes 0.16, code: form 0.01, build 1 1.11, look 1 1.55, render mp4 10.8, mp4 0.42; review: off |
| vm-w11g-film-126g-brain-studio | film | needs_fix | waited for the machine 1.45, claude: plan 20.07, codex: pictures 4.18, pairs measured 0, claude: place 4.32, codex: pictures again 2.18, claude: place again 0.97, eyes 0.39, code: form 0.01, build 1 1.17, look 1 0.98, render mp4 4.14, mp4 0.29; review: off |
| vm-w12a-film-126a-brain-studio | film | needs_fix | waited for the machine 3.2, eyes 0.08, code: form 0, build 1 1.65, look 1 1.67; review: off |
| vm-w12b-film-126b-brain-studio | film | needs_fix | waited for the machine 1.89, eyes 0.48, code: form 0.01, build 1 1.01, look 1 1.74; review: off |
| vm-w12c-film-126c-brain-studio | film | needs_fix | eyes 0.1, code: form 0.01, in-between frames 1 0.11, build 1 1.27, look 1 0.78; review: off |
| vm-w12d-film-126d-brain-studio | film | needs_fix | eyes 0.13, code: form 0.01, build 1 1.14, look 1 1.39; review: off |
| vm-w12e-film-126e-brain-studio | film | needs_fix | eyes 0.18, code: form 0.01, build 1 2.02, look 1 1.82; review: off |
| vm-w12f-film-126f-brain-studio | film | needs_fix | eyes 0.12, code: form 0.01, build 1 1.27, look 1 1.65; review: off |
| vm-w12g-film-126g-brain-studio | film | needs_fix | eyes 0.14, code: form 0.01, build 1 1.15, look 1 0.94; review: off |
| vm-w8a-film-126a-brain-studio | film | needs_fix | waited for the machine 11.87, eyes 0.12, code: form 0.02, build 1 1.87, look 1 1.59, render mp4 12.32, mp4 0.45; review: off |
| vm-w8b-film-126b-brain-studio | film | needs_fix | waited for the machine 16.05, eyes 0.26, code: form 0.01, build 1 2.25, look 1 1.32, render mp4 7.61, mp4 0.46; review: off |
| vm-w8c-film-126c-brain-studio | film | needs_fix | eyes 0.14, code: form 0.01, in-between frames 1 0.07, build 1 1.65, look 1 1.23, render mp4 4.87, mp4 0.34; review: off |
| vm-w8d-film-126d-brain-studio | film | needs_fix | eyes 0.13, code: form 0.01, build 1 2.01, look 1 1.49, render mp4 11.3, mp4 0.43; review: off |
| vm-w8e-film-126e-brain-studio | film | needs_fix | eyes 0.18, code: form 0.01, in-between frames 1 0.12, build 1 2.49, look 1 2.19, render mp4 8.66, mp4 0.55; review: off |
| vm-w8f-film-126f-brain-studio | film | needs_fix | eyes 0.2, code: form 0.02, build 1 2.16, look 1 1.82, render mp4 8.28, mp4 0.4; review: off |
| vm-w8g-film-126g-brain-studio | film | needs_fix | eyes 0.13, code: form 0.01, build 1 1.93, look 1 0.89, render mp4 4.22, mp4 0.39; review: off |
| vm-w9a-film-126a-brain-studio | film | needs_fix | eyes 0.55, code: form 0.01, build 1 1.68, look 1 1.42, render mp4 12, mp4 0.45; review: off |

## bie/brain files that never ran in a recorded run

Built (most with tests). In the runs recorded here no function of theirs was called. Each needs a decision: the stage that needs it calls it, or it is retired.

| File | Lines | Functions | Reachable from | What it is |
|---|---|---|---|---|
| `ank.py` | 979 | 37 | script, chhaya, saancha, film, game, studio | The number engine: a book's numbers, units and constants, done by code (books half A, part 3; regist |
| `assets.py` | 477 | 29 | script, chhaya, saancha, film, game, studio | Open asset search and BIE's asset library, with licences kept for every file. The visual section ask |
| `band.py` | 49 | 2 | script, chhaya, saancha, film, game, studio | Material held back from BIE's development for the Unseen Chapter Challenge (Navin, 16 December 2026, |
| `bola_dikha.py` | 152 | 12 | script, chhaya, saancha, film, game, studio | Said and shown: a side, a colour or a word to read that the voice and the picture do not agree on (r |
| `canvas.py` | 1122 | 35 | script, chhaya, saancha, film, game, studio | The build-up canvas: a director's canvas plan → a scene the ``canvas_build`` / ``curve_story`` block |
| `canvas_director.py` | 1097 | 27 | script, chhaya, saancha, film, game, studio | The canvas director: one plan per script part, written by the AI maker on the director card and chec |
| `cards.py` | 236 | 16 | script, chhaya, saancha, film, game, studio | Task cards: how BIE tells the AI exactly what to make (docs/roadmap/TASK_CARD.md). Every maker or re |
| `coder.py` | 351 | 15 | script, chhaya, saancha, film, game, studio | BIE's coder: a picture no source has, drawn as SVG code from a short spec (Task 046 Part D2 addendum |
| `common.py` | 49 | 7 | script, chhaya, saancha, film, game, studio | Small shared helpers for the brain sections: JSON-schema builders, prompt formatting, reviewer findi |
| `content_types.py` | 305 | 22 | script, chhaya, saancha, film, game, studio | Content types in code: the type map (``rulebook/content_types.json``) and BIE's own type proposal pe |
| `cost.py` | 131 | 5 | script, chhaya, saancha, film, game, studio | Rupee estimate before a brain run, and rupees per section and per page after it. The estimate is pag |
| `coverage.py` | 214 | 12 | script, chhaya, saancha, film, game, studio | Which lines of the book a video taught, by code (Task 046 Part C, work B; Navin, 29 October 2026: "h |
| `dikhana.py` | 314 | 16 | script, chhaya, saancha, film, game, studio | Scene planner: what each line of a script shows, which way of showing and which tool, before the dir |
| `director.py` | 274 | 7 | script, chhaya, saancha, film, game, studio | Section 3 · Director. For each video of the lesson, BIE's director turns the teacher script into sce |
| `engines.py` | 217 | 6 | script, chhaya, saancha, film, game, studio | The old BIE engines inside the brain (Task 045, docs/roadmap/TARAZU.md rows KI, PR, RE and PED). One |
| `explanations.py` | 307 | 21 | script, chhaya, saancha, film, game, studio | The explanation library (Task 045d; Navin, 24 October 2026). Every term meaning, everyday image, ana |
| `fake.py` | 632 | 32 | script, chhaya, saancha, film, game, studio | A deterministic offline stand-in for the maker and reviewer AIs of the brain sections. It answers fr |
| `fake_codex.py` | 200 | 10 | nothing | A deterministic stand-in for the ``codex`` CLI, for offline tests of the Codex maker route. Run as ` |
| `film_review.py` | 132 | 6 | script, chhaya, saancha, film, game, studio | The per-line review page of a film (the review of 1 December 2026, task A6): every line of the film  |
| `formats.py` | 463 | 17 | script, chhaya, saancha, film, game, studio | The video path's formats, locked (Task 046 Part C, work D; Navin's verdict brief, 29 October 2026).  |
| `game.py` | 216 | 6 | script, chhaya, saancha, film, game, studio | Section 6 · Chapter game design: learning itself is the game. From the chapter map only (no drift),  |
| `game_build.py` | 262 | 7 | script, chhaya, saancha, film, game, studio | Section 6 · Game builder: the chapter game design becomes playable data for BIE's game runtime. For  |
| `game_levels.py` | 409 | 11 | script, chhaya, saancha, film, game, studio | The game-level slot (Phase 1, part B3; agreement of 3 November 2026, decision 6: a video's story bec |
| `game_runtime.py` | 399 | 2 | script, chhaya, saancha, film, game, studio | BIE's chapter game runtime: one self-contained, phone-first HTML file that plays game data. Three mi |
| `ganit.py` | 322 | 17 | script, chhaya, saancha, film, game, studio | BIE's mathematics reader: an equation the book prints as a drawing, read as a formula (Navin, 15 Dec |
| `gold/money_v2/builder.py` | 544 | 1 | script, chhaya, saancha, film, game, studio | The Money v2 scene plan (Claude's demo, not BIE output; the GOLD EXAMPLE of the agreement of 3 Novem |
| `gold/money_v2/script_data.py` | 136 | 3 | script, chhaya, saancha, film, game, studio | The Money v2 narration (Claude's demo, not BIE output; Navin's verdict of 3 November 2026: "yeh huyi |
| `gold/money_v2/timeline.py` | 3 | 0 | script, chhaya, saancha, film, game, studio | The gold example's Timeline is BIE's own (moved to ``bie/brain/video/narration.py`` in Phase 1 part  |
| `graph_data.py` | 96 | 7 | script, chhaya, saancha, film, game, studio | Graphs drawn from code (Raasta 2a, the bridge, part 2; sawaal-suchi shape "graph": "graph engine: cu |
| `hinglish.py` | 234 | 17 | script, chhaya, saancha, film, game, studio | Navin's mixed-script narration (rule S2-04, decided 23 October 2026). A script beat is written in mi |
| `khel.py` | 911 | 29 | script, chhaya, saancha, film, game, studio | Part 6, step 5: the section's revision game (khel), on the section's own film picture (Navin, 12 Dec |
| `khel_jod.py` | 282 | 12 | script, chhaya, saancha, film, game, studio | Khel jod: how a game is played, chosen by code (Navin, 13 December 2026: "even with limited effects  |
| `khel_world.py` | 496 | 16 | script, chhaya, saancha, film, game, studio | Part 6, step 5, part 2: a game's world built by code from a film's picture, its map and the brain's  |
| `lesson.py` | 1395 | 51 | script, chhaya, saancha, film, game, studio | Section 2 · Lesson plan and teacher script. From the chapter map (Section 1) BIE plans the chapter's |
| `level.py` | 168 | 8 | script, chhaya, saancha, film, game, studio | Level: how deep the teacher layer opens the book (Task 045d; Navin, 24 October 2026). BIE is the lin |
| `look.py` | 231 | 14 | script, chhaya, saancha, film, game, studio | LOOK-01: the look check (Task 046 one-shot test, after Navin rejected Part B on 26 October 2026). Th |
| `molecule_badlaav.py` | 314 | 12 | script, chhaya, saancha, film, game, studio | Badlaav: what changes when one molecule becomes another, atom by atom (Navin, 24 December 2026, 08:0 |
| `naksha.py` | 187 | 12 | script, chhaya, saancha, film, game, studio | Naksha · the compact chapter map that every later section shares. Section 1 keeps its full chapter m |
| `notes.py` | 226 | 5 | script, chhaya, saancha, film, game, studio | Section 7 · Notes: question-based summary notes as interactive infographic slides (Navin's summarise |
| `notes_pages.py` | 172 | 5 | script, chhaya, saancha, film, game, studio | The notes-page slot (Phase 1, part B4; agreement of 3 November 2026, deliverable table: one question |
| `notes_render.py` | 168 | 1 | script, chhaya, saancha, film, game, studio | Render BIE notes as one self-contained, interactive HTML deck (phone first; its print view is the PD |
| `pages.py` | 129 | 6 | script, chhaya, saancha, film, game, studio | Book pages for the brain: native text blocks from the canonical DI runtime plus a page image. The te |
| `part_bend.py` | 144 | 5 | script, chhaya, saancha, film, game, studio | A cut part that opens and closes by bending its own pixels (rule E2, Navin, 28 November 2026: "a par |
| `prerequisites.py` | 173 | 6 | script, chhaya, saancha, film, game, studio | Trim a chapter map's prerequisites to what the chapter directly needs (Navin, 23 October 2026; S1-12 |
| `pyq_bio.py` | 231 | 4 | script, chhaya, saancha, film, game, studio | Fusions and chromosome sets for the PYQ lab (Navin, 19 November 2026): who fuses with whom, and what |
| `pyq_chem.py` | 549 | 29 | script, chhaya, saancha, film, game, studio | Reaction mechanisms for the PYQ lab (Navin, 19 November 2026): electron-pair arrows applied to real  |
| `pyq_math.py` | 386 | 25 | script, chhaya, saancha, film, game, studio | Worked mathematics for the PYQ lab (Navin, 19 November 2026): exact values, units and the solving st |
| `pyq_models.py` | 193 | 6 | script, chhaya, saancha, film, game, studio | The PYQ lab's science models behind one interface (Navin, 19 November 2026). A PYQ investigation nam |
| `reading.py` | 2514 | 79 | script, chhaya, saancha, film, game, studio | Reading the printed page by code, before any AI reads it (Navin, 21 November 2026: "book ko dekh bhi |
| `regression.py` | 214 | 9 | script, chhaya, saancha, film, game, studio | Passed outputs stay passed: today's code checks re-run on everything that passed in earlier live run |
| `rulebook.py` | 105 | 7 | script, chhaya, saancha, film, game, studio | The vision rulebook: Navin's vision as versioned rules that every BIE section and reviewer loads. A  |
| `runner.py` | 410 | 16 | script, chhaya, saancha, film, game, studio | The section runner: how every BIE section works, the same way every time. One step is one unit of wo |
| `saancha/amino.py` | 119 | 5 | script, chhaya, saancha, film, game, studio | How amino acids enter respiration, as a shared model made by code from their structures (heading 12. |
| `saancha/kadi.py` | 131 | 10 | script, chhaya, saancha, film, game, studio | The why-how chain of a line, from the heading's shared model (register 2.10; Navin, 22 December 2026 |
| `saanche.py` | 130 | 6 | script, chhaya, saancha, film, game, studio | The saancha library (Phase 1, part B1; agreement of 3 November 2026, decision 2: assets are parametr |
| `shots.py` | 936 | 32 | script, chhaya, saancha, film, game, studio | The shot-list director (Task 046, Part A): one spoken sentence → one shot, decided by code. Input: a |
| `show_director.py` | 288 | 12 | script, chhaya, saancha, film, game, studio | Phase 1, part C: BIE's director writes scene plans in the plan language (agreement of 3 November 202 |
| `show_writers.py` | 209 | 10 | script, chhaya, saancha, film, game, studio | Phase 1, part C (second slice): BIE's AI writes the notes pages and the game levels in the new slots |
| `soul.py` | 681 | 42 | script, chhaya, saancha, film, game, studio | The teaching soul (Task 045d; Navin's verdict on the tissue scripts, 24 October 2026). Navin's verdi |
| `studio_dub.py` | 303 | 11 | script, chhaya, saancha, film, game, studio | Autodub: a finished studio film said again in another language mix (Navin, 21 November 2026). In his |
| `studio_game.py` | 293 | 12 | script, chhaya, saancha, film, game, studio | The film-first course studio, stage 3: the chapter's revision game (Navin, 18 November 2026). Look ( |
| `studio_pyq.py` | 416 | 11 | script, chhaya, saancha, film, game, studio | The course studio's PYQ lab (Navin, 19 November 2026): a question becomes a visual investigation of  |
| `studio_student.py` | 649 | 31 | script, chhaya, saancha, film, game, studio | The AI student and the blind second reviewer: the layers of the 10th-pass review after BIE's own cod |
| `understanding.py` | 1204 | 33 | script, chhaya, saancha, film, game, studio | Section 1 · Understanding the book. Each page is read with two eyes (native text blocks and the page |
| `video/box_rules.py` | 793 | 37 | script, chhaya, saancha, film, game, studio | The box rule (dabba-niyam), Navin 5 November 2026: "v4 abhi ACCEPT nahi. Takraav v2 se ~13 guna." Ev |
| `video/boxes.py` | 105 | 7 | script, chhaya, saancha, film, game, studio | The box rule's Python side (dabba-niyam, Navin 5 November 2026): the boxes of saanche, persons and r |
| `video/econ_graph.py` | 608 | 48 | nothing | Economics graphs from their economics, not from hand-placed points (the Sloman book, 5 November 2026 |
| `video/models3d.py` | 199 | 15 | script, chhaya, saancha, film, game, studio | The 3D layer's Python side (Navin, 5 November 2026: "3d models objects duniya process bna sakte ho a |
| `video/narration.py` | 132 | 10 | script, chhaya, saancha, film, game, studio | The narration timeline of the showing engine (Phase 1, part C; the Money v2 gold example's Timeline, |
| `video/render.py` | 209 | 13 | script, chhaya, saancha, film, game, studio | Python side of the preview renderer: bundle once, then take stills or a quick MP4 of a VideoSpec. Ne |
| `video/saanche.py` | 749 | 27 | script, chhaya, saancha, film, game, studio | Kriya ke saanche: processes built from general motion parts (Task 046 Part D2; the addendum of 2 Nov |
| `video/screen_text.py` | 201 | 9 | script, chhaya, saancha, film, game, studio | On-screen text that a learner can read and that the narration explains (Task 046 Part C, Navin's ver |
| `video/shown_said.py` | 465 | 23 | script, chhaya, saancha, film, game, studio | Dikhaya-bola, the shown-said check (Navin, 5 November 2026): "jo bola, woh dikhe" — every thing a li |
| `video/showplan.py` | 872 | 82 | script, chhaya, saancha, film, game, studio | The scene-plan language (Phase 1, part B2; agreement of 3 November 2026, decision 3). A scene plan ( |
| `video/text_audit.py` | 190 | 10 | script, chhaya, saancha, film, game, studio | The text audit of a rendered video: texts under the readable floor, and texts that cover each other  |
| `video/timing.py` | 101 | 8 | script, chhaya, saancha, film, game, studio | Frame timing for a video: beats → frames, and cue words → frames. Until the narration exists, a beat |
| `video/world.py` | 731 | 29 | script, chhaya, saancha, film, game, studio | World plan → scene spec for the L3 ``world_scene`` block (Task 046 Part C, from the economy kit of 2 |
| `visual.py` | 596 | 22 | script, chhaya, saancha, film, game, studio | Section 4 · Visuals: assets and frame layout for every scene the director planned. For each video: 1 |
| `visual_thinking.py` | 1330 | 68 | script, chhaya, saancha, film, game, studio | Dikhane ki soch: the visual-idea step before layout (Task 046 Part D1; Navin's verdict on the Money  |

## bie/brain files that ran

| File | Lines | Functions ran | Ran in | What it is |
|---|---|---|---|---|
| `aankh.py` | 819 | 25 of 31 | film | BIE's eyes (aankh): what a film picture holds, read by code, written once on the picture's card (pad |
| `aatma.py` | 355 | 3 of 18 | film | Aatma ki almaari: what a passed film's way of teaching was, kept without its subject's words (Navin, |
| `bole_ginti.py` | 112 | 3 of 3 | film | Boli hui ginti: what a line counts, read from the line itself, so a counter on the screen never says |
| `bole_naam.py` | 165 | 8 of 8 | film, script, tags | Bole naam: every name a script says a thing by, found by code for any chapter. Heading 12.6 and 12.2 |
| `bolna.py` | 236 | 10 of 12 | film | How BIE's Hindi voice says a Roman Hinglish line: in one go, every word in its own sound. Navin, 30  |
| `chapter_file.py` | 245 | 8 of 8 | film, naksha, script, tags | The chapter file ("kitaab ki file"): the whole chapter, as BIE understood it, in one file an AI can  |
| `chhaya.py` | 196 | 11 of 11 | tags | The chhaya (shadow) of a heading: BIE's blueprint of what every teacher line shows, written after th |
| `chhaya_film.py` | 6456 | 184 of 223 | film | The film form written by code from a heading's chhaya (padav 4, 7 December 2026). Job cf4 (7 Decembe |
| `daave.py` | 220 | 1 of 12 | film, tags | Daave: the checkable scientific claims a teacher line makes, written by BIE's writer with the chhaya |
| `film_almaari.py` | 234 | 14 of 14 | film, tags | BIE's film cupboard (almaari), part 1: colours, marks, formulas and hand-drawn lines that any film m |
| `film_bridge.py` | 142 | 2 of 6 | film | The bridge: BIE's own toolbox blocks inside a film (Raasta 2a, ROADMAP "Agreed on 9 December 2026"). |
| `film_frame.py` | 303 | 13 of 13 | film, script, tags | The camera never cuts what it shows (Navin, 10 December 2026, on job k17 beside Claude's demo of 11. |
| `film_sound.py` | 267 | 13 of 13 | film | The sound of a BIE film besides its voice (Navin's card of 2 December 2026, "Awaazein + halka music" |
| `gyaan.py` | 837 | 19 of 29 | film, tags | Scientific claims read as structure and checked against verified knowledge (Navin and Astra, 17 Dece |
| `hisaab.py` | 351 | 2 of 13 | saancha, tags | The ledger engine: equations that must balance (books half A, part 3; register R3). SAB.md 2d (ii) c |
| `imtihaan.py` | 884 | 14 of 29 | film | Imtihaan: the film reviewer's fixes as questions that BIE's film form must pass, offline (padav 5, N |
| `jagah.py` | 661 | 16 of 27 | film | Jagah: where things go on the screen (part 6, step 4: one placement engine). Navin, 12 December 2026 |
| `jeev.py` | 95 | 6 of 7 | script | Living things' scientific names: the names the books print, checked against the GBIF Backbone Taxono |
| `kitab_jaanch.py` | 364 | 9 of 16 | script | What Claude's reading of the whole book found wrong, loose, dated or tricky in each chapter, handed  |
| `kriya_kosh.py` | 115 | 6 of 8 | film | The kriya kosh: how a line's verb makes its thing move (part 6, step 2; Navin, 12 December 2026). `` |
| `mel.py` | 780 | 26 of 34 | script | A chapter against itself: its references, its Summary and its exercises (books half A, part 4; regis |
| `molecule_hisaab.py` | 230 | 14 of 14 | film, tags | The hisaab of a chhaya: what a line breaks or joins, written by BIE's writer in a fixed form, and th |
| `molecule_real.py` | 266 | 10 of 12 | film | The film kit's molecules drawn from their real structures (rule E2, Navin, 28 November 2026: "a mole |
| `naam.py` | 337 | 7 of 11 | film, script, tags | The name register: names, terms and their right forms (books half A, part 4; register R6, with R4's  |
| `naqsha.py` | 303 | 13 of 13 | film | A picture that is a diagram (a flowchart, a map of a process, a drawn figure of blank boxes): each b |
| `part_spin.py` | 197 | 6 of 8 | film | A cut part that spins, turning for real on screen (Navin, 24 November 2026, on the remade 11.6.3b: " |
| `pehchaan.py` | 201 | 7 of 15 | saancha, tags | Pehchaan: one id for a thing, wherever BIE shows it: film, game, notes, Living Book, tutor (register |
| `picture_colours.py` | 310 | 8 of 16 | film | Does a drawn picture paint each named part in the colour the film gave it? (r4 of 11.6.3b, 24 Novemb |
| `picture_parts.py` | 418 | 3 of 25 | film | A picture's moving parts, cut into layers that the film player moves (Navin, 23 November 2026: "phot |
| `rang_kunji.py` | 193 | 13 of 13 | film | One colour key for a book: the same thing in the same colour in every film of the book (books half A |
| `rasayan.py` | 296 | 10 of 19 | script, tags | Chemical names: every systematic name a text prints, read by OPSIN, the open IUPAC name-to-structure |
| `saancha/gati.py` | 305 | 11 of 21 | film | Gati: one motion, every view (the saancha of a motion; Physics, NCERT keph102 first; Navin, 24 Decem |
| `saancha/likho.py` | 150 | 4 of 4 | saancha | A model written in names, made into a model of ids (register 2.9 for the shared model: BIE writes a  |
| `saancha/sawaal.py` | 160 | 9 of 11 | saancha | Questions made from a shared model, with answers the model itself works out (register 2.4, 2.8, L.14 |
| `sach.py` | 404 | 21 of 21 | film | Sach: a film challenged against what is settled about its process (research directions R2 and R7; Na |
| `sawaal.py` | 334 | 5 of 11 | film, tags | The sawaal-suchi: BIE's closed lists for what each teacher line shows, a heading's line tags checked |
| `sawaal_banao.py` | 162 | 4 of 4 | film | Sawaal banao: the imtihaan's questions made by code from a heading's chhaya, for every heading (pada |
| `studio.py` | 538 | 6 of 25 | film, naksha, saancha, script, tags | The film-first course studio, stage 1: a chapter's student questions (Navin, 18 November 2026). Navi |
| `studio_book.py` | 168 | 2 of 8 | film, script, tags | The film-first course studio, stage 4: the Living Book, the chapter's notes (Navin, 18 November 2026 |
| `studio_film.py` | 4654 | 114 of 163 | film, script, tags | The film-first course studio, stage 2: one film per approved student question (Navin, 18 November 20 |
| `studio_marks.py` | 147 | 2 of 10 | film | A symbol's small letters on screen and in the voice (16 December 2026). The book reader (``reading.p |
| `studio_naksha.py` | 512 | 14 of 15 | film, naksha, script, tags | The chapter's teaching naksha: how the whole chapter is taught, film by film, before any film is wri |
| `studio_script.py` | 2068 | 48 of 66 | film, script, tags | The chapter's script: the whole chapter taught once, in one teacher's own words, before any video, n |
| `studio_voice.py` | 625 | 21 of 34 | film, script, tags | The studio's narrator voice, per language, with BIE's teacher pauses and (when it is set up) Navin's |
| `taaza.py` | 121 | 1 of 2 | script | Dated facts: what a book states as current that has changed since (books half A, part 4; register R4 |
| `tathya.py` | 367 | 2 of 3 | script | Facts, claims, qualifiers, history, sensitive words and misconceptions: the book's statements that n |
| `uchharan.py` | 189 | 1 of 11 | film | A chapter's own way of saying its words, made and checked by BIE (voice step 2). Navin, 30 November  |

## tools that ran

| File | Functions ran | Ran in |
|---|---|---|
| `tools/chhaya_board.py` | 12 of 13 | tags |
| `tools/film_brain.py` | 2 of 24 | film |
| `tools/film_build.py` | 7 of 7 | film |
| `tools/film_check.py` | 7 of 8 | film |
| `tools/film_faults.py` | 27 of 28 | film |
| `tools/film_look.py` | 2 of 2 | film |
| `tools/film_render.py` | 15 of 15 | film |
| `tools/film_watch.py` | 2 of 13 | film |
| `tools/grid_split.py` | 2 of 2 | film |
| `tools/istemal.py` | 3 of 17 | film, naksha, saancha, script, tags |
| `tools/saancha_page.py` | 1 of 2 | saancha |
| `tools/vm_claude.py` | 33 of 49 | film, saancha, script, tags |
| `tools/vm_claude_film.py` | 32 of 33 | film, tags |
| `tools/vm_claude_saancha.py` | 3 of 3 | saancha |
| `tools/vm_claude_tags.py` | 11 of 11 | saancha, tags |
| `tools/vm_image.py` | 2 of 5 | film |
| `tools/vm_studio.py` | 21 of 54 | film, naksha, saancha, script, tags |

## Not reachable by any production job

No stage's code even reaches these by imports or file names.

| File | Lines | What it is |
|---|---|---|
| `bie/brain/fake_codex.py` | 200 | A deterministic stand-in for the ``codex`` CLI, for offline tests of the Codex maker route. Run as ``python -m |
| `bie/brain/video/econ_graph.py` | 608 | Economics graphs from their economics, not from hand-placed points (the Sloman book, 5 November 2026). The gra |
| `tools/abc_experiment.py` | 351 | The three-approach experiment, run 1, on public development material (Navin, 18 December 2026: A the existing  |
| `tools/build_preview_test_fixtures.py` | 73 | Synthetic local fixture compiler, NOT a production/Linux worker fallback. Uses actual unchanged BIE compile_ga |
| `tools/build_section17_archive.py` | 33 | Write a deterministic ZIP and exact manifest of an operator-owned folder. Output must be outside the input tre |
| `tools/ci_failure_annotation.py` | 144 | Print a failed CI job's evidence summary as GitHub annotations (Task 037B). Job logs and artifacts of this rep |
| `tools/claim_eval.py` | 107 | Claim reading measured apart from claim judging (Navin and Astra, 18 December 2026). Two numbers, never mixed: |
| `tools/claim_meaning.py` | 478 | What an annotated claim states, slot by slot, so the recall scorer credits a reader's record only when both st |
| `tools/claim_sample.py` | 181 | A small, seeded sample of science lines from the locked outputs for an independent annotator, so the claim rea |
| `tools/diagnose_section18_browser_compatibility.py` | 97 | Compare existing pinned full/headless builds under the unchanged worker. This is evidence collection only (zer |
| `tools/diagnose_section18_browser_memory.py` | 51 | Observe early browser allocation failure without relaxing any sandbox guard. Only a diagnostic child receives  |
| `tools/diagnose_section18_chromium_resource_policy.py` | 296 | Owned host-only resource diagnostic; NOT a production browser broker. The unchanged canonical namespace launch |
| `tools/diagnose_section18_native_browser.py` | 66 | Bounded genuine browser launch diagnostic under unchanged compiler policy. No production runner override; this |
| `tools/dohraav.py` | 96 | Dohraav (restating) measure: how much of a run's script only restates the book (Task 045d; Navin, 24 October 2 |
| `tools/film_again.py` | 259 | The checks a change of the film code touches, on films already made, by code alone and at no cost. Navin, 23 D |
| `tools/film_jagah.py` | 82 | Jagah jaanch: a film's places and hidings judged on its own screen (part 6, step 4; bie/brain/jagah.py). usage |
| `tools/gold_money_v2.py` | 73 | The Money v2 gold example as files (Claude's demo, not BIE output; agreement of 3 November 2026): writes scrip |
| `tools/heading_page.py` | 220 | One page for a heading: its films, game, notes and script, what BIE itself still finds wrong, what it cost, an |
| `tools/look_test.py` | 59 | The look test: the same shots of finished films drawn again in another cutaway style, so Navin can put them si |
| `tools/models3d_stills.py` | 119 | The 3D model still sheets: every 3D model of ``engine/three/models3d.json`` in two or three parameter states a |
| `tools/mutation_heldout.py` | 222 | The frozen-checker mutation test (Navin, 17 December 2026, 12:15): BIE's film checks, frozen, meet mistakes th |
| `tools/naap.py` | 237 | Naap: what a heading cost, part by part, from the records every VM run already leaves (register step 3.5). Nav |
| `tools/p1_review_page.py` | 160 | The chapter review page (Phase 1, part E): one page where Navin watches, reads and plays what BIE made. python |
| `tools/page_again.py` | 59 | A film page again from today's form, with the old page's own pictures, cut parts, voice, English and sounds (p |
| `tools/passed_outputs.py` | 106 | Export the passed work of a live run as a regression set, or check sets against today's code checks. python to |
| `tools/picture_library.py` | 81 | The picture cupboard (almaari): keep the best pictures BIE has made, so later films use them again. Navin appr |
| `tools/prepare_section18_native_render.py` | 55 | Publish a canonical checked synthetic Scene IR project for native CI. No dependency installer, test renderer,  |
| `tools/rebuild_batch002_fixture_data.py` | 253 | Author Batch002 fixtures. Expected outputs are authored below, NEVER solve(). New problems, small factual even |
| `tools/rebuild_batch003_fixture_data.py` | 193 |  |
| `tools/remotion_tree_report.py` | 52 | Report how an npm lock for a Remotion project relates to the Remotion pairing check (Task 037B). ``bie.compile |
| `tools/run_section16_native_campaign_regression.py` | 26 | Run the unchanged upstream durable/worker module against this staged runtime. Separate native component regres |
| `tools/run_section17_batch003_fault_controls.py` | 55 | Inject ten controlled faults in memory; record test sensitivity before/after. Fault detections are not extra p |
| `tools/run_section17_batch003_metric_diagnostics.py` | 40 | Run 36 authored candidate scenarios through the persistent metric API. This is expected-behavior diagnostic re |
| `tools/run_section17_batch004_collectors.py` | 55 | Fresh real tool execution on authored fixtures; not a native BIE/Remotion run. |
| `tools/run_section17_batch004_diagnostics.py` | 39 | Replay60 authored metric scenarios through a real persistent local store. One isolated diagnostic campaign per |
| `tools/run_section17_batch004_fault_controls.py` | 49 | Ten reversible, in-memory fault controls; not extra test-method counts. |
| `tools/run_section17_batch005_diagnostics.py` | 87 | Execute authored 17-metric / three-rater diagnostic cohort and persist decisions. Model responses and human si |
| `tools/run_section17_batch005_fault_controls.py` | 48 | Inject one actual implementation fault per task in private copies; restore/retest. These are defect-detection  |
| `tools/run_section17_batch005_tests.py` | 80 | Run actual task tests and save candidate-bound, non-inflated evidence. |
| `tools/run_section17_fault_controls.py` | 48 | Deliberately corrupt trusted reference behavior in memory to test detection. These are fault-sensitivity contr |
| `tools/run_section17_h1_diagnostics.py` | 83 | Persist controlled H1 gate scenarios; no real production run or reviews occur. Test-only signing identities an |
| `tools/run_section17_h1_fault_controls.py` | 64 | Selected fault sensitivity: mutate only a disposable copy, then restore/retest. These ten chosen faults do not |
| `tools/run_section17_h1_tests.py` | 80 | Run actual task tests and save candidate-bound, non-inflated evidence. |
| `tools/run_section17_h2_av_diagnostics.py` | 107 | Generate authored media, then run actual full-decode AV diagnostics. No network, model API, real book, Remotio |
| `tools/run_section17_h2_mutations.py` | 44 | Ten scoped fault injections in an isolated COPY; restores every edited byte. This tests selected detection bou |
| `tools/run_section17_h2_tests.py` | 80 | Run actual task tests and save candidate-bound, non-inflated evidence. |
| `tools/run_section17_h3_diagnostics.py` | 169 | Reproducible AUTHORED diagnostic exercise, not a native BIE or learner run. Requires installed ffmpeg/ffprobe. |
| `tools/run_section17_h3_tests.py` | 80 | Run actual task tests and save candidate-bound, non-inflated evidence. |
| `tools/run_section17_h4_diagnostics.py` | 76 | Actual local browser scenarios with persisted good/negative outcomes; not native BIE E2E. |
| `tools/run_section17_h4_fault_controls.py` | 41 | Inject one fault per H4 task in an isolated source copy; require restored PASS. |
| `tools/run_section17_h4_tests.py` | 80 | Run actual task tests and save candidate-bound, non-inflated evidence. |
| `tools/run_section17_h5_tests.py` | 80 | Run actual task tests and save candidate-bound, non-inflated evidence. |
| `tools/run_section17_native_api_tests.py` | 149 | Run actual task tests and save candidate-bound, non-inflated evidence. |
| `tools/run_section17_native_campaign_diagnostics.py` | 77 | Actual authored-media/canonical-CLI campaign diagnostics, not a native book run. |
| `tools/run_section17_native_campaign_fault_controls.py` | 36 | Controlled local source mutation probes. Use only a disposable validation copy. |
| `tools/run_section17_native_campaign_tests.py` | 84 | Run actual task tests and save candidate-bound, non-inflated evidence. |
| `tools/run_section17_native_qa_diagnostics.py` | 86 | Real local component diagnostics on explicitly authored media, never a real book. Also repeats the existing HT |
| `tools/run_section17_native_qa_fault_controls.py` | 58 | Temporary, local, reversible fault injection into only the new bridge source. Run in an isolated disposable co |
| `tools/run_section17_native_qa_tests.py` | 84 | Run actual task tests and save candidate-bound, non-inflated evidence. |
| `tools/run_section17_tests.py` | 80 | Run actual task tests and save candidate-bound, non-inflated evidence. |
| `tools/run_section18_campaign_regression.py` | 24 | Explicit finding-derived race/origin controls; not additional Section17 tasks. |
| `tools/run_section18_chromium_controls.py` | 30 | Explicit H1-008 lane; no inflation of original atomic test counts. |
| `tools/run_section18_posix_validation.py` | 110 | Explicit supported-POSIX repair and inherited symlink gates; never a stub. The repair cases use canonical synt |
| `tools/run_section18_supported_flow.py` | 245 | Coherent Section18 supported operator flow; never full learning-product acceptance. Uses actual application/co |
| `tools/run_section18_tests.py` | 123 | Explicit Section 18 tests + unique identity receipts. Never future discovery. |
| `tools/run_task029_tests.py` | 83 | Safe unique-count Task029/affected receipts; raw captured failures never uploaded. |
| `tools/run_task030_tests.py` | 17 | Reuse existing safe receipt runner; count distinct modules, no repeated-count claims. |
| `tools/run_task031_tests.py` | 23 | Safe unique-count runner; canonical Math/QA/legacy suites remain selected. |
| `tools/run_task032_tests.py` | 50 | Safe unique Task032/affected receipts; inherit every Task031 preservation test. |
| `tools/run_task033_tests.py` | 24 | One unique authored/affected lane; raw private failures never reach receipts. |
| `tools/run_task034_tests.py` | 42 | Safe unique Task034 receipts; retain every selected Task033 preservation test. |
| `tools/run_task035_tests.py` | 36 | Unique Task035 technical tests plus every inherited Task034 preservation test. |
| `tools/run_task036_tests.py` | 64 | Package-aware Task036-only inventory; inherited gates retain their owners. |
| `tools/run_task038_tests.py` | 59 | Task 038 offline test lane: live-provider clients, gateway and blind-test harness (no network, no keys). Write |
| `tools/run_task039_tests.py` | 37 | Task 039 offline test lane: image parts in the gateway, the vision rulebook, the section runner and Section 1  |
| `tools/run_task043_tests.py` | 38 | Task 043 offline test lane: the cost guard (pahra) — balance errors, rupee cap, preflight, estimate and the sa |
| `tools/run_task044_tests.py` | 77 | Task 044 offline test lane: the Codex maker route (fake codex executable: success, schema error, plan-limit st |
| `tools/run_task045_tests.py` | 45 | Task 045 offline test lane: content-type detection, the naksha, task cards, the old KI, PR, RE and PED engines |
| `tools/run_task046a_tests.py` | 61 | Task 046a test lane: the toolbox registry, resolver, sources, page, the lesson licence gate of Task 046a-L and |
| `tools/section18_admission_mutations.py` | 33 | Qualified single-flight fault controls; synthetic unit evidence, no new tests. |
| `tools/section18_batch002_mutations.py` | 25 | Seeded validator/integrity bypass controls using existing authored tests. |
| `tools/section18_batch003_mutations.py` | 28 | Six meaningful seeded bypass controls; never count reruns as new tests. |
| `tools/section18_batch003b_mutations.py` | 25 | Six focused seeded controls. Replays are not new distinct tests. |
| `tools/section18_batch003c_mutations.py` | 26 | Seeded bypass checks; replays/mutations are never distinct test counts. |
| `tools/section18_batch003d_mutations.py` | 43 | Qualified seeded fault controls: baseline pass first, no test inflation. |
| `tools/section18_batch004_mutations.py` | 34 | Passing baseline then assertion-killed seeded faults, never extra tests. |
| `tools/section18_catalog_mutations.py` | 52 | Baseline-qualified catalogue faults, not additional distinct tests. |
| `tools/section18_mutation_controls.py` | 35 | Seeded bypasses must be killed by existing authored tests; not new tests. |
| `tools/section18_process_controls.py` | 77 | Baseline-qualified seeded fault controls; never new distinct test counts. All effects are process-local agains |
| `tools/section18_quality_platform_probe.py` | 14 | Demonstrate actual native secure-I/O refusal, never patch POSIX guards. |
| `tools/seekh_measure.py` | 137 | Measure live runs the same way every time, for the seekh log (docs/roadmap/SEEKH_LOG.md). python tools/seekh_m |
| `tools/shot_list.py` | 57 | Shot lists by code for the passed scripts of a lesson run (Task 046, Part A): the offline proof on v3. python  |
| `tools/smoke_section18_admin_worker.py` | 33 | Separate real worker process + restart telemetry, safe synthetic source only. |
| `tools/studio_course.py` | 102 | One course folder from the studio's runs (Navin, 18 November 2026): films, game and Living Book side by side.  |
| `tools/studio_rewrap.py` | 89 | Play a finished studio film in today's player, with the film rules decided since it was made. python3 tools/st |
| `tools/task046d2_pick_videos.py` | 75 | Pick the videos of the generality proof by code (Task 046 Part D2 addendum, Navin, 2 November 2026, point 5).  |
| `tools/task046d_ideas_page.py` | 153 | The dikhane ki list for Navin, BEFORE the render (Task 046 Part D1; Navin, 30 October 2026): for every beat of |
| `tools/task046d_look_request.py` | 89 | The LOOK-D1 request for one rendered video (Task 046 Part D1): one still per part (published by the render wor |
| `tools/trim_chapter_map.py` | 79 | Trim a passed chapter map to the items some videos actually teach (Phase 1, part F; code does the trim, never  |
| `tools/validate_section18_batch002_money.py` | 44 | Recheck real persisted inspection; missing learning outputs remain NOT_RUN. |
| `tools/validate_section18_batch003_money.py` | 44 | Real inspection recheck; never substitute fixture previews for missing media. |
| `tools/validate_section18_batch003b_money.py` | 23 | Actual Money HTTP recheck with truthful absence of evaluation/release proof. |
| `tools/validate_section18_batch003c_money.py` | 19 | Safe real inspection recheck; no fictitious product candidate or repairs. |
| `tools/validate_section18_batch003d_money.py` | 39 | Read existing real inspection via new administrative windows, no source copy. |
| `tools/validate_section18_chromium_production.py` | 70 | Credential-free, private root-owned native candidate gate; not integration. |
| `tools/validate_section18_money.py` | 54 | Authorized real-book inspection lane; never logs book text or stores it in ZIPs. |
| `tools/vault/release.py` | 163 | The vault page's release, made in one step so no fingerprint can go stale (Astra, 18 December 2026: PR #473 ch |
| `tools/verify_section17_h3_package.py` | 105 | Bounded outer-archive extraction for cumulative masters with large parent ZIPs. The caller pins the OUTER SHA2 |
| `tools/verify_section17_package.py` | 127 | Verify an exact extracted file manifest, or safely extract a ZIP to a new directory. Hashes prove identity aga |
| `tools/verify_section18_zip.py` | 32 | Fail-closed extraction and complete payload checksums; no blind overlay. |

## Data files in bie/brain no production code names

- `bie/brain/almaari/chitra/11.6.3a/adp.json`
- `bie/brain/almaari/chitra/11.6.3a/baandh.json`
- `bie/brain/almaari/chitra/11.6.3a/chloroplast.json`
- `bie/brain/almaari/chitra/11.6.3a/doraaste.json`
- `bie/brain/almaari/chitra/11.6.3a/hall-1.json`
- `bie/brain/almaari/chitra/11.6.3a/hatom-1.json`
- `bie/brain/almaari/chitra/11.6.3a/jagendorf-1.json`
- `bie/brain/almaari/chitra/11.6.3a/kamra.json`
- `bie/brain/almaari/chitra/11.6.3a/lab50-1.json`
- `bie/brain/almaari/chitra/11.6.3a/membrane.json`
- `bie/brain/almaari/chitra/11.6.3a/mitchell-1.json`
- `bie/brain/almaari/chitra/11.6.3a/nobel-1.json`
- `bie/brain/almaari/chitra/11.6.3a/pahaad.json`
- `bie/brain/almaari/chitra/11.6.3a/seedhi.json`
- `bie/brain/imtihaan_sawaal/cf5r.json`
- `bie/brain/imtihaan_sawaal/cf5s.json`
- `bie/brain/imtihaan_sawaal/cf5t.json`
- `bie/brain/imtihaan_sawaal/k6.json`
- `bie/brain/imtihaan_sawaal/k7.json`
- `bie/brain/namuna/script_11.6.3.json`
- `bie/brain/namuna_film/11.6.3a/build-spec.json`
- `bie/brain/namuna_tags/11.6.3c.json`
- `bie/brain/rulebook/econ_videos.json`
- `bie/brain/rulebook/vision-2026-10-21.json`
- `bie/brain/saancha/gati_namune/keph102_2_1.json`
- `bie/brain/saancha/gati_namune/keph102_2_2.json`
- `bie/brain/saancha/gati_namune/keph102_2_4.json`
- `bie/brain/teen_set.json`
- `bie/brain/video/engine/saanche.d/econ_charts.json`
- `bie/brain/video/engine/saanche.d/econ_finance.json`
- `bie/brain/video/engine/saanche.d/econ_things.json`
- `bie/brain/video/engine/saanche.d/econ_tools.json`
