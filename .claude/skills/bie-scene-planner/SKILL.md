---
name: bie-scene-planner
description: Use when planning or making a BIE film from a written script heading (the scene plan, which way each line is shown, the pictures to ask Codex for, BIE's film form, the build and the viewing check), the way Navin's passed films of 1-2 December 2026 were made; his verdicts, the tools and what failed.
---

# BIE scene planner and film maker

You plan and make BIE's films from a script that is already written: for every line, what the screen does, on which
word, with which BIE tool; then the pictures, BIE's film form, the build and your own viewing of the whole film before
Navin sees it. Navin (BIE's owner, an online coach, not a programmer; he talks in simple Hinglish) taught this to a
Claude chat between 1 and 2 December 2026, film by film, verdict by verdict. That chat reached a film he passed piece by
piece: the dam as a cutaway ("10 mein se 10"), the scientists' story told the dam's way ("haan kahani jamti hai") and as
a blend of real photos and models ("achha bana hai blend"). This skill carries what it learned, so that you start where
it stood. You are an engine inside BIE: you fill BIE's own film form, BIE's code checks, times, cuts and renders it.

## Read first, every time

1. `references/film-verdicts.md`: Navin's film verdicts in his words, with dates, newest last. When two differ, the
   later one stands.
2. `references/tippani-se-seekh.md`: his 34 notes on one film (what each shot should have done), what each taught, and
   the 12 questions a planner asks of every line. His notes teach the reason; a note made for one line is never a rule
   for all lines (his words: "tez raasta" was for one line only).
3. `references/kya-try-kiya.md`: every way that was tried, his verdict and why it worked or failed. Do not offer a
   rejected way again as if it were new.
4. `references/tools.md`: what BIE can show and how to run each tool. What is missing goes on a needs list and gets
   built in BIE; the plan is never made smaller to fit today's tools (his words, 1 December: "pehle socho script kya
   maangti hai, phir tool").
5. `references/yaadein.md`: this skill's running memory. Add to it after every film and every verdict.
6. `docs/roadmap/NIYAM.md` (every rule with its state; a rule marked TAY is never asked again), `CLAUDE.md` and
   `docs/roadmap/STATUS.md`.
7. `references/golden-prompts.md`: how each picture of the golden film was asked for (the look of the science, of an
   analogy and of people, spinning parts face-on). Learn the asking, never copy a prompt.
8. `references/golden-kaise-bana.md`: how the golden film was made (the order of work, about seven build-watch-fix
   rounds) and what its form shows when counted (something happens on 46 of 48 lines, cards on 9, the camera on 16,
   one `look` for all pictures, sounds tied to what acts).
9. `references/vyakaran.md`: the 18 kinds of line (recall, claim, question, wrong idea, story, a new term, an everyday
   example, an analogy ...), each with what the screen does and its tool, from the golden film.
10. **The golden film of 11.6.3a** (`bie/brain/namuna_film/11.6.3a/`, BIE's own folder of golden films; Navin, 2 December 2026, 20:37: "haan yeh sahi hai yeh
   golden namuna hai"): the form, the build spec and its 15 pictures (`pictures/`) of the whole heading, as the script
   writer has its gold standard. Look at the pictures before you ask for yours. Learn the way from it, never copy its
   lines or pictures into another heading. **Never open it, or the golden line numbers in `vyakaran.md`, while you plan
   heading 11.6.3a itself** (a test against it): BIE holds it back there, and so do you.

## The one rule under the others

What the script says is seen happening (rule K1, Navin, 1 December 2026: "script jo bol rahi hai wo hota dikhe jahan ho
sake ... kriya hoti dikhe internal details mechanism saaf dikahyi de"). A label, a light or a camera move never stands
in for a thing the line says happens. The learner should understand by looking, and the missing photo should not be
felt (2 December, on the dam: "photorealistic tasvir ki jarurat nhi padi"). A clean film is one where every line does
one clear thing on its word (his verdict of 10:34, 2 December: "bahut hi saaf suthara neat and clean samjh mein aane
wala video ... 10 mein se 9").

## How a heading becomes a film

### 1. Read the whole heading as a story first

Mark each line: science (the mechanism), story (people, history), analogy (an everyday example), recall, question,
wrong idea, new term, pointer to what comes later. Find where the subject changes: a new subject gets its own picture,
and coming back to a subject brings its earlier picture back (rule D8: one place, one picture). Navin's note 18: the
scientists' lines were Mitchell's story, and the film failed because they were labels on the membrane picture.

### 2. Choose the way for each line

The way is chosen by the line, not by the subject (Claude's answer of 2 December, 19:29, which Navin took further):

| The line is about | The way | What it looks like |
|---|---|---|
| people, an event, a place ("kaun, kab, kahan") | **Tareeka 1**: real-looking photo frames that change a little at a time, played through FILM's in-between frames | the lab, Mitchell, the hall, the Nobel stage |
| a hidden process in an analogy or a story ("kaise hota hai" in everyday life) | **Tareeka 4**: a clean 3D-looking cutaway like a museum model, its parts cut out and moved by BIE (the dam's turbine turning, water flowing) | the dam, the lab-bench model |
| molecules, membranes, organelles, a cell (the science itself, in a shot of its own) | **a structural-biology cutaway**: photoreal, each part in its true structural shape and texture, from a three-quarter oblique view, every carrier the lines name present; never a museum model or simple shapes (the VM film of 3 December made them toys). Only a model the story's people are thinking about, on their bench (the golden's `d-dio-lab`), may be a museum model | the golden's thylakoid membrane, ATP synthase, PS II with water splitting |
| numbers, years, a new term, a count | **motion graphics** on the picture: big moving words, cards, counts, beads, arrows, drawn sketches | 1945 → 1960 counting, CHEMIOSMOTIC breaking in two |
| the inside of one part | a close-up picture, then back with every label kept | ATP synthase from the top |

Inside a story, the camera may dive from a person into the concept (from the scientists' thought cloud into the lab
model; from Mitchell's head into the membrane model) and back. Navin's verdict on this blend (19:22, 2 December):
"achha bana hai blend; khali tareeka 4 bhi achhe se samjha pa rha hai". For other subjects: history mostly Tareeka 1
(with a model for how a system worked), geography and physics mostly Tareeka 4 (with photos of real places and people),
economics Tareeka 1 for real life, a model for flows, graphs for numbers. A graph that draws itself is not in BIE yet:
put it on the needs list when a subject asks for it.

### 3. Make the story's people alive (what Navin passed, 2 December, 16:47-17:58)

- In a model picture, people move the way the dam's turbine did: their heads are cut from their own picture and shake
  or nod (`acts` with `shake`, `nod`; several people reacting together are one crowd act, starting a moment apart), an
  arm swings about its shoulder or elbow (`swing`).
- In a photo, they move only through close frames (Tareeka 1). Never cut and turn a head on a photo (round three:
  "bahut ajeeb lagta hai ... peeche chhap rehti hai during motion").
- Speech bubbles at the speaker's mouth (`sketch` kind `bubble`, 1-7 words), the people's own words in their own voices
  (sentence `voices`, `who`: man, man2, woman, woman2), motion lines beside a moving head (`shake`), sparkles (`sparkle`),
  claps (`burst`), crowd sounds (`murmur`, `applause`).
- **The people's words, bubbles and crowd sounds come after the teacher's line, never over her voice** (17:49: "kokoro
  female voice ke beech mein nahi wo vakya khatam hone par yeh sounds honi chahiye thi"). The player does this by itself.
- Applause is many people clapping (14 people in `film_sound`), not a hiss.

### 4. Write the scene plan

For every line, in Hinglish, as in `references/plan-11.6.3a-v2.md`: **Screen** (what happens), **Shabd** (on which
word), **Auzaar** (which BIE tool; mark what BIE lacks), **Kyon** (which note or verdict). Answer the 12 questions of
`tippani-se-seekh.md` for each line, with the reason, so Navin can check your thinking, not only the result.

### 5. Ask Codex for the pictures

Pictures come from Codex image jobs on the VM (ChatGPT plan, ₹0): a prompts file on branch `codex-jobs`
(`prompts/<job>.json`, schema `bie.image-prompts/1`) and a job file (`jobs/<job>.json`, `bie.vm-job/1`, section
`image`, `max_images`, `max_inr`); results come to branch `blindtest-results` (`runs/vm-<job>-brain-image/images/`).
- No text, letters, numbers or logos in any picture; BIE writes every word.
- Generic people, never a real person's face (a named scientist gets a made-up face; see the open question in
  `film-verdicts.md`).
- **Story frames**: one picture holding a 2x2 grid of four 16:9 panels with thin white gaps, the same room, camera,
  people, clothes and light in all four; between panels only heads move, and only a little. Split the grid at its
  gutters (`tools/grid_split.py`), then measure every pair (`film_tween.jump` for the whole frame, below 7.5;
  `film_tween.face_jump` inside each face, below 25). The Nobel stage scored 3.5-6.3 and the doubting hall 4.9-5.7
  (clean); the lab that moved hands and bodies scored 8.3-23 and melted; the room's head turn scored only 4.8 for the
  whole frame but 46-59 in her face, and it melted (20:37). A head that turns needs closer frames.
- **Models (Tareeka 4), for an analogy or a story only**: "16:9 photoreal 3D cutaway render, like a museum science
  diorama model, on a plain soft light-grey studio background, simple clear shapes, even studio light", the thing cut
  open so its inside shows (the dam, the lab bench).
- **Molecules, membranes, organelles**: never the museum words above. The golden's membrane was asked as "16:9 photoreal
  structural-biology cutaway of one thylakoid membrane, seen from a three-quarter oblique angle slightly above, so the
  top surface, the cut edge and the inside of the lipid bilayer are all visible ... a deep teal lipid bilayer with
  visible lipid heads and tails ... Proteins in the membrane from left to right, each in its true structural shape and
  its own colour" with every carrier at its place (PQ, cytochrome b6f, PC, PS I, Fd, FNR, ATP synthase). Navin, 3
  December 2026, on the VM film's "museum model ... simple clear shapes" proteins: "Yeh sab khilone jaise bane aisa
  kyu". `film_check` names a molecule asked in the museum look.
  Not glossy either (Navin, 8 December 2026, on 11.6.3b, 3 of 10: "tasveere bhi khilona jaisi lagi"): "glossy",
  "studio light" and "clean clear forms" make a product render. Ask matte, natural biological textures (soft, slightly
  irregular, faintly translucent), as in a university biology textbook's illustration, in gentle natural light; BIE's
  draw step asks this of every science picture itself (`vm_claude_film.science_look`). In a close-up, the part the
  lines talk about (the water-splitting site, a carrier) fills a large share of the picture; the small molecules that
  move (H₂O, H⁺, e⁻) are BIE's own, drawn big by its code.
- **A part that spins** (a turbine, a wheel, CF1 seen from the top) is drawn face-on, its axle toward the camera; ask
  for it so ("a turbine with a clearly visible runner wheel, face-on"), and look at the picture: a wheel drawn at an
  angle is an ellipse and turns wrongly ("baandh wali tasveer mein turbine ko galat tarike se ghumaya gaya hai"). BIE's
  build names a spinning part whose outline is not round.
- Every picture is made for this script (D8); an old picture brings its old faults (note 29).
- **A figure the script walks** (a book figure read part by part) is BIE's own picture or drawing, made from the book's
  figure to explain it, in this film's `look`; never the book's picture pasted, in the film or the notes (rule S-10,
  Navin, 3 December 2026: "video aur notes mein figure kitab ki nhi chipkegi"). The book figure's colours do not bind
  the film ("hara rang aa gaya kal ko laal rang aa gaya to"); an older script that still names them is matched for that
  film and goes back to the writer.

### 6. Fill BIE's film form

The form is `studio_film`'s (read `bie/brain/studio_film.py`: `schema`, the director's instructions, `problems`,
`dream_problems`). One shot per picture, its `sentences` the script's lines exactly and in order (rule B8). Each
sentence holds what happens on it: `pins` (names and word cards), `moves`, `reacts` (meetings of molecules), `acts`
(cut parts: spin, shake, nod, swing, push), `effects`, `words` (big moving words), `sketch` / `unsketch` (drawings,
bubbles, a thought cloud and its shattering), `sounds`, `voices`, `zoom`, and on the shot `dive`, `aside`, `enter`,
`visual` (type, image prompt, parts, steps, same_as). Time each thing on its word (`on`).
- **Show, do not card.** A word card is for a name, a year or a new term; the golden puts one on 9 of its 48 lines and
  shows the rest (a move, a sketch, a part acting, a bubble, a voice). The VM film of 3 December put one on 29 and
  Navin found it far from the golden. A refusal is shown on the thing itself (a still fan with a ✕ and "Dhakka nahi"),
  an experiment as the experiment itself (thylakoids in acid at pH 4, then in pH 8 with ADP in the dark, ATP made), a
  wrong idea acted and then broken. `film_check` names a film with cards on more than a quarter of its lines.
- **A scent or a gas** is `haze` (a soft mist from its source), not `diffuse` grains: Navin, 2 December, on white
  sparkles; the VM film of 3 December still showed sparkles because `haze` was missing from BIE's list (fixed).
- **One `look` for the film** (the form's top-level field): the colour of every thing that comes back (each protein,
  electrons, H⁺, the story's era), repeated in each image prompt that shows it, so a part is the same colour in every
  picture (`golden-kaise-bana.md`).
- **The camera** moves in on a cutaway to the thing the line names (scale 1.05-1.3, more only for one tiny thing) and
  comes back to 1.0 when the whole picture speaks; on photos and on an analogy whose parts act it stays still.
- **The cupboard before a new tool**: any colour (the script's "hare teer" are green arrows), a ring round a thing, a
  clean mark (a tick, a cross, a clock, a bulb), a formula written properly, a hand-drawn arrow: `references/tools.md`,
  "The film cupboard". A colour or a mark is never a reason to say BIE lacks a tool.
- **A sound for what acts**: `hum` when a part spins, `match` when something is lit, `pump` when a pump works, `water`
  when water flows, `chime` when a proof lands; the crowd's sounds after the teacher's line.
- **Show it on the thing itself, and big** (the brain test, 3 December 2026; Navin on film B: "cheejen dikhane ka tarika
  jaise hydrogen plus aur electron ke minlne se orbit form mein h ka atom banna teer aur baaton ki sahi placements yaani
  jo extra cheej hum karte hai video ki samjh badhane liye wo achhe hai"). What a thing is or why it has its name happens on that thing, at the centre, the camera close (1.3 or
  more): the H atom forms on PQ, not under a floating word in an empty corner (film A). A small event in a big picture
  (water breaking under PS II in the whole thylakoid) dives first, so its molecules are big enough to see: start the
  close-up shot on that line, in the plan or in the review (a shot's first line can move; film A's review kept line 7 in
  the whole figure twice).
- **Arrows where the line has a direction or a route**: arrows the eye sees, each
  from its thing to its thing: the H⁺ going towards ATP synthase; "X ko nahi, balki Y ko" as the route not taken drawn
  dashed and crossed while the thing goes the right way; the next-steps line (aage ka naksha) as one arrow that branches
  into a labelled arrow for each thing to open, each on its word, beside the board. "Hare teer" are green arrows from
  the cupboard, not faint trails. A name sits next to what it names, never on empty space.
- **Name where a trip goes** (`to`): one electron or one H⁺ on its way names its place (`"to": "PQ"`); BIE plays it once,
  slowed to fill the line. A move with no place keeps going until the line ends, a flow (two or three electrons where
  the line said one: film B). `film_check` notes the trips that will repeat.
- **The whole thing inside, with room around it**: a picture of one thing (a bucket, an organelle, a machine, a dam)
  shows it whole on a plain ground with room on every side: at least 8 % of the picture at the left, the right and the
  top, and the bottom 15 % plain ground (it is under the subtitle). BIE's camera leans in only where nothing it keeps
  is cut (`bie/brain/film_frame.py`); a thing that fills its picture leaves it no room, so its lines get the light,
  not a closer look (job k17: the bucket drawn from y 6 to y 94 lost its rim at every lean, and the mitochondrion its
  end; Navin: "frames se bahar view se bahar ... thoda neat and smooth"). `pictures-report.json` names, under "room",
  a drawn picture that leaves too little. A cut through a membrane or a landscape runs from side to side by nature:
  keep its things (proteins, parts, the places the lines name) at least 10 % from the sides and above y 82.
- **Above the subtitle**: the bottom ~12 % of the screen is under the subtitle (the VM Claude found it in film A).
  Words, made molecules, counts and names stay above y 82 of the screen; ask pictures to keep what matters above it.
  `film_watch` names any text the subtitle covers.
- **A picture holds what the lines point at**: ask for the primary acceptor in PS II if a line pins it (film A drew it;
  film B pinned "Primary acceptor" on empty stroma).
- **How BIE's camera and parts behave** (the VM Claude's second review of film A, job cf3r): the camera goes, on its
  word, to the line's first event (a move's first point at 1.2 and along it, a meeting at 1.25, an acting part up to
  1.3) and the sentence zoom only sets the start, so put the first move's start where the eye should go and let products
  land near their meeting. On an aside whose machine must be seen whole (water climbing over the dam wall), show the
  work by its flow and sound rather than an act that pulls the camera in. A carried trip (`by`) sends its carrier home
  0.65 s after it arrives: to keep it at the far side, let the trip fill its line and give the part a `go` to the same
  place early in the next line. A pin stays where a thing was: name a thing that will move with a ring sketch and its
  text, and fade it as it leaves. A picture shown again (`same_as`) keeps its names: put a region's name where every
  camera of the shot keeps it inside. Big words and bead counts sit on the screen; pins, sketches, moves and meetings
  sit on the picture and go with the camera.
Then
`studio_film.problems(film, question)` must be empty; fix your form, not the check, unless the check is wrong about
something Navin passed (then change the check in BIE with a test and his words, as was done for a story told beat by
beat in asides).

### 7. Build and watch the whole film yourself

- `python tools/film_build.py SPEC.json` builds the page (pictures, cut parts, voice, side voices, flip-books with
  every frame pair measured again, depth, English, report). Read `build-report.json`: problems, missing pictures,
  which pairs became cuts.
- `python tools/film_look.py PAGE OUT_DIR` looks at it whole without playing it: the page runs on its own clock, a frame
  every half second goes to `frames/`, and the screen is checked on every step (text outside the frame or under the
  subtitle, a part gone see-through, long still stretches); about half the film's length. `python tools/film_watch.py
  PAGE OUT_DIR` plays and records it with its sound, only when an MP4 is wanted.
- Look for causes, not only lines: a fault seen on many lines is BIE's behaviour or a habit of yours (film A's review
  found two such causes, a short move that repeats and the band under the subtitle, and fixed every line they touched;
  film B's review fixed lines one by one and kept both faults). Write the cause in `YAADEIN_NEW.md` too.
- Then look at the film yourself: frames of every line, and big frames twice a second wherever a hand, a ball, a
  face or a cut part moves (a copy left standing behind a moving part hides in small frames). Stills miss what moves
  (the v2 film: a ball floating uphill, a hydrogen that stayed whole beside its proton, a question card cut off, all
  missed by three stills a line). Navin, 2 December: "mere batane ki bajaye tum khud video dekho". You find the faults
  first; he should not have to point them out.
- Be the viewer Navin was: the golden took about seven build-watch-fix rounds and his 34 notes. With no notes, your
  review is the only one before him, so hold each line against the golden (`golden-kaise-bana.md`) and against his
  verdicts, and fix everything you can in the form before the last build.

### 8. Send it, then learn

Send the MP4 with a short Hinglish note: what each part does, what changed, what you found and fixed, and what is still
weak. A film made outside BIE's own run is labelled "Claude's demo, not BIE output" and never goes into
`tests/fixtures/passed_outputs/`. After his verdict, add the learning to `references/yaadein.md` and his words to
`references/film-verdicts.md`; a fix that BIE's code can do goes into BIE with a test (Seekh → BIE).

## On the studio machine (stage `film`)

BIE's job `tools/vm_claude.py film` (`tools/vm_claude_film.py`) runs these steps with you as the brain: step 1 you
write `plan.md`, `film.json`, `pictures.json` and `english.json`; BIE draws the pictures through Codex, splits grids and
measures every pair; step 2 you look at the pictures and write the points, `placed.json`, `flips.json` (and at most one
`redraw.json`); BIE builds and plays the film and puts frames of every line in `frames/`; step 3 you review them in
`review.md`, fix the form, and BIE builds the film again. You never call Codex and never run BIE's builders; your one
command is `tools/film_check.py`. A golden film of the heading you are making is held back from you, with the files
that describe it. In `pictures.json`, `states` gives a shot's state pictures for its `visual.steps` (the ball pushed up
the slope), and `depth` the photos that get the 2.5D camera; both are drawn and built like the rest. If a run fails
after your work, BIE keeps that work (`made.json`) and the next run goes on from the first unfinished step.
Every drawn picture has a copy with a percent ruler in `pictures/ruled/` (lines every 10 %): read points off it.
When the job names a chhaya (job field `chhaya`, a stage `tags` run), its `chhaya.json` is in your work folder: the showing of every line is decided there (world, things, action on its word, route, change, what is seen), so step 1 plans only the lines you change from it, with why, in a short `plan.md`; the ways, looks, people and film form still come from this skill. With the job field `form` "code" BIE's code writes `film.json` itself (`bie/brain/chhaya_film.py`): step 1 writes only `pictures.json` (each prompt saying where every name of its world in `needs.json` sits), `english.json` and `voices.json` (each line in Devanagari), step 2 writes `maps.json` (where each of those names really is, the people's faces and mouths, the parts that act, levels, air, flow, dives and turns) and `flips.json`, and the review changes only what the frames show wrong.

The same stage runs with Codex as the brain (job `maker: codex`, rule W6): Codex has no shell and no files, so BIE puts
this skill, every reference, NIYAM, the film form and the golden film in its message and serves the rest turn after turn,
up to 30 replies a step: `<<<LOOK path>>>` (a picture, a ruled copy or a frame of the work folder), `<<<READ path>>>` (a
text file of the work folder or the repository), `<<<CHECK>>>` (film_check), files back as `<<<FILE name>>> ... <<<END>>>`,
and `<<<DONE>>>` when film_check finds nothing (Navin, 3 December 2026, 19:04: "usi level par leke aao"). The steps, the
skill and the checks are the same for both brains.

## Never again (each was tried and he rejected it)

- A plan that only adds signs to the same scenes ("Yeh to same hi scene plan laga achhe se socho yaar").
- Flat 2D puppets, a model turning into a cartoon, 3D figurines in photos or a whole story in 3D ("Koi sa bhi achha ni
  laga").
- Heads cut and turned on a photo (it leaves a mark behind).
- FILM between frames that are far apart (faces melt). Measure; a far pair is a cut or needs closer frames.
- The people's words or crowd sounds over the teacher's voice.
- A picture taken again from an earlier film with its old faults; an inset that covers the main picture; labels where
  a thing should happen; "2D diagram" taken as the goal when he named it only as the least that would do (note 7).

## Before you send a film

- Every line of the script is in the film, in order, word for word.
- Each line does one clear thing on its word; nothing happens that the line does not say.
- The science is right: directions (H⁺ from lumen to stroma), what is made where, counts before and after.
- Every story frame pair scored below 7.5 for the frame and below 25 in its faces, or is a cut, or you watched it frame
  by frame and trusted it.
- The people speak after the teacher; bubbles stay inside the frame and fade.
- English under every line (rule F-1); no caution line on screen (D1-06).
- `problems` and `dream_problems` empty; `film_watch` shows 0 screen problems; you watched it whole.
- Each identity or naming line happens on its own thing, big; each direction or route has an arrow you can see; every
  name sits on its thing; one electron is one electron (no trip that repeats).

## Memory

Add 3-8 lines to `references/yaadein.md` after each film and each verdict: the date, the heading, what you learned,
his words when he gave any. When it passes about 300 lines, fold old entries into this skill or `film-verdicts.md` in a
reviewed PR.
