# Kya try kiya, kya mila: every way tried for 11.6.3a, with Navin's verdict

These are Claude's demos (learning track), not BIE output; only row 16, the full film, is golden. Each one taught something. Read this before
offering a way: what failed here fails again unless something real changed.

| # | When | What was tried | His verdict | Why, as learned |
|---|---|---|---|---|
| 1 | 1 Dec, job p4 | Codex planned and filled the film form itself under BIE's rules | "ekdum bakwas" | Labels where things should happen; one picture for science and story alike; the rules measured format, not meaning |
| 2 | 1 Dec, g1 | A film that took "2D" from his note as the goal | "2D wali baat ko itna seriously le liya gaya" | His fallback word was read as the aim (note 7); read the meaning, not a word |
| 3 | 1 Dec, 21:10 | Claude's first gold film: Claude's plan and form, old pictures reused | "abhi bhi bahut kamiyan hai" | Old pictures carried old faults; the inset covered the picture; the story did not move; the turbine was left still because the line did not name it |
| 4 | 1 Dec night, v2 | A fresh plan from the script, 11 new pictures, every line checked from three stills | "Abhi bhi kuchh kamiyan hai ... tum khud video dekho" | Three stills a line missed what moves (a ball floating uphill, an H that stayed whole, a cut card) |
| 5 | 2 Dec, dream film | One camera, the verb on its word, big words for new terms, sketches, the board of questions, sound, the dam as a cutaway | "10 mein se 9"; "baandh wali photo tasveer ki nhi thi phir bhi samjh mein aayi" | A cutaway that shows the inside of an analogy can teach better than its photo; every line doing one thing on its word reads as clean |
| 6 | 2 Dec, round two | The pushed ball turns, no ghost of the hands, 2.5D depth camera, sounds in the page, English under the film | the dam "10 mein se 10" | Physics shown truly; the dam's cutaway is a chosen tool, not a rule over photos |
| 7 | 2 Dec, round two | The story's heads cut from photos and turned (nod, shake) | "bahut ajeeb ... peeche chhap rehti hai during motion" | On a photo a cut head leaves a mark and looks like AI; on a model picture the same trick works (row 13) |
| 8 | 2 Dec, round three | FILM in-between frames for the story's photo frames | good where frames were close (Mitchell, Nobel); melted where far (the lab) | FILM is clean only between close frames; led to the jump check |
| 9 | 2 Dec, round three and four | 3D people (Quaternius, CC0) inside photos of empty places | not taken up | Placed by trial, they did not belong to the photo |
| 10 | 2 Dec, round four | The whole story in 3D (sets built in code) | not taken up | Looked like a game, not the real past |
| 11 | 2 Dec, round four | The story as museum-model cutaways like the dam (Tareeka 4), and as photos + FILM (Tareeka 1) | "tareeka 1 aur tareeka 4 hi shi hai"; the Nobel photo frames the best | The ways that kept the dam's clean look, or real photos changing little |
| 12 | 2 Dec, 16:16-16:34 | Signs on the same scenes; flat 2D puppets; a model turning into a cartoon; 3D figurines | "Yeh to same hi scene plan laga"; "Koi sa bhi achha ni laga" | He meant the people in the 2D picture moving the way the dam's turbine did; read his idea in his own picture before offering styles |
| 13 | 2 Dec, 16:47-17:58 | Lines 17-19 on model pictures: heads cut and shaking, the medal arm swinging, bubbles, the people's own voices, motion lines, sparkles, claps | "sahi hai" with two faults; after the fix "haan yeh ab perfect hai" | The people speak after the teacher's line; applause must sound like many people clapping |
| 14 | 2 Dec, 18:02-18:27 | Lines 11-19 wholly in Tareeka 4 with the people alive | "haan kahani jamti hai" | A story can be told wholly on models when people move and speak |
| 15 | 2 Dec, 18:28-19:22 | The blend: photo frames for the people (Tareeka 1), models for the concept (Tareeka 4), the camera diving from a thought or a head into the model; the jump check turning far pairs into cuts | "achha bana hai blend"; melting "kaafi had tak sahi" | Small controlled steps between frames keep faces whole; one old pair left unmeasured (the hall, 13) still melted |
| 16 | 2 Dec, 19:44-20:37 | The full 48-line film: lines 1-10 and 20-48 as in round four, the blend for 11-19, new close frames for the hall (4.9-5.7), every pair measured again at build time | "haan yeh sahi hai yeh golden namuna hai"; a little melting where the room's woman turns her head | **The golden film** (`bie/brain/namuna_film/11.6.3a/`). A face is a small part of a wide frame: its melt hid in the whole-frame mean (4.8), her face scored 46-59; faces are measured now |

## What carried over into BIE (code, with tests)

The jump check and the build-time re-check (`tools/film_tween.py`: `jump`, `checked`), the generic builder
(`tools/film_build.py`), crowd acts and the arm swing, the sketch kinds bubble, shake, sparkle and burst, side voices
after the line, the 14-person applause, story beats in asides counted as screens of their own, one aside diving into the
next, a transition keeping a flip-book's last frame, the watcher (`tools/film_watch.py`) with its magenta sync flash.
