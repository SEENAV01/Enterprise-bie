"""Stage ``film`` of the Claude maker: a heading's film planned and directed by Claude Code on the studio machine, built by
BIE (Navin, 2 December 2026, 22:47: "yess for the claude film step"; the plan he passed: Claude is the brain, BIE's code
the hands, Codex draws the pictures). The film is made the way the golden film of 11.6.3a was made:

1. **Plan** (Claude): the scene plan line by line, BIE's film form and the pictures it needs (``pictures.json``), until
   ``tools/film_check.py`` finds nothing.
2. **Pictures** (BIE): each prompt drawn by Codex's image_gen on the ChatGPT plan (``tools/vm_image.py``; Claude never
   calls Codex), grids split into frames (``tools/grid_split.py``), every frame pair measured for the whole frame and
   inside each face (``tools/film_tween.py``).
3. **Placement** (Claude): every point put where the thing is in its picture, the parts to cut, the frames each line
   plays; at most one redraw of pictures that are wrong.
4. **Build** (BIE): FILM's in-between frames, cut parts, voice, the page (``tools/film_build.py``), the film played
   whole on its own clock without playing it (``tools/film_look.py``: frames every half second and the screen checks),
   and renders an MP4 frame by frame only when the job asks for one (``mp4``, ``tools/film_render.py``).
5. **Review** (Claude): the frames looked at like a learner, faults written down and fixed in the form; BIE builds
   again, and the result is published.

With a chhaya (job field ``chhaya``, a stage ``tags`` run; padav 3, 7 December 2026) step 1 makes the film from it: the
showing of every line is decided there, so the plan holds only the lines changed from it, and why.

Padav 5, kadam 3 (8 December 2026): with form ``code`` BIE's eyes lay the almaari's picture cards on the place step's maps
before code writes the form (``lay_cards``; a picture already on the shelf is not asked about again, a new one gets a
card for the shelf), and job field ``review: false`` turns step 5 off: the film is built once from code's own form.

Claude starts a new session with the ``bie-scene-planner`` skill (Navin's yes of 22:47 to Claude's suggestion: the skill,
not the 27 November chat copy, which knows no film work); the later steps go on in that session. What it may do is what
the script stage allows plus one read-only command: read the repository and its work folder, write only in the work
folder, run ``tools/film_check.py``; this machine's sign-ins, keys, the chat copy, ``/etc`` and ``/root`` are refused, and
so is a golden film of the same heading with the files that describe it (its ``HOLD.json``).
"""
from __future__ import annotations

import contextlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for path in (str(ROOT), str(ROOT / "tools")):
    if path not in sys.path:
        sys.path.insert(0, path)

MAKER = "claude (Claude Code on Navin's Claude plan, the bie-scene-planner skill); pictures by Codex image_gen"
# The same stage with Codex as the brain (Navin, 3 December 2026: "claude vm ko aur chatgpt vm ko bhi apne saman barabar
# le aao"): read-only, no shell, no files; the skill and the work files go in its message, and BIE serves what it asks
# to see, read and check, turn after turn (tools/film_brain.py, agent_step)
CODEX_MAKER = ("codex (Codex on Navin's ChatGPT plan: read-only, no shell; BIE serves what it asks to see, read and "
               "check, turn after turn; the bie-scene-planner skill in its message); pictures by Codex image_gen")
CODEX_TIMEOUT = 3600.0
BRAINS = ("claude", "codex")
MAX_PICTURES = 20
MAX_REDRAW = 4
TWEEN_FRAMES = 6
FILM_EXTRAS = ("opencv-python-headless==4.10.0.84", "playwright==1.49.1")   # Apache-2.0 both; pinned
# a look takes about 3 minutes for a 4-minute film (jobs k11 and k12: 3.2 and, looked at again here, 2.9); job k12's
# look hung on the VM for its whole old limit of 2 hours, so a look gets 20 minutes and, if it hangs, one more look
LOOK_TIMEOUT = 1200
NAMUNA = ROOT / "bie" / "brain" / "namuna_film"

PLAN_HEAD = """Use the bie-scene-planner skill: read .claude/skills/bie-scene-planner/SKILL.md and the files it names before you
plan.{hold} Course: {course}. Language: {language}.

This job makes the film of {film} ({title}). Its script lines, in order, are in {work}/lines.md ({n} lines); the
heading's question and points are in {work}/question.json and the book's text for them in {work}/book.md. You are the
planner and the director: BIE's code
draws the pictures (through Codex), cuts the parts, speaks the lines, builds and plays the film from what you write.
"""

PLAN_STORY = """
Step 1 of 3. Write, all inside {work}:
1. plan.md: the whole heading as a story first, then every line: its kind (references/vyakaran.md), Screen, Shabd,
   Auzaar, Kyon.
"""

# The film made from its chhaya (Navin, 6 December 2026, 09:26: the chhaya should be the engines' blueprint and end the
# 70-80 minute scene plan; 7 December, 04:22: Claude decides the way, he judges the finished film): the showing is
# decided in chhaya.json, so the plan holds only where the film departs from it, and why (data for BIE's code later).
PLAN_CHHAYA = """
{work}/chhaya.json is this film's chhaya, written by BIE's writer with the script and checked by BIE: for every line (n
as in lines.md) its job (kaam), the shape of its idea, its picture world (duniya), the things in it (cheezein), the
action (kriya) on its word (shabd), the route (raasta) of what goes, what has changed after it (badlaav) and what the
learner must see (dekhna); each world (duniya) with its scale, its places, where its things sit, how a misaal maps and
what keeps moving behind its lines (peeche_chalti); each thing (vastu_kosh) with its true shape, colour, moving parts
and scale. The showing is decided there: do not plan it again. Each world is a picture (a story world a grid of story
frames) drawn once and brought back when its lines come back; a line's dekhna happens on its shabd; a thing keeps its
name and colour in every shot. Take from the skill what the chhaya does not say: the way of each world (Tareeka 1 or 4,
a structural cutaway), the look of every picture, the people's moves, bubbles and sounds, the film form.

Step 1 of 3. Write, all inside {work}:
1. plan.md, short: only the lines whose showing you change from the chhaya, each with what you show and why (a line
   the chhaya leaves still where the script says something happens, a world that cannot be drawn as written, a science
   fault). No story retold, no line the chhaya already answers; "none" when there is none.
"""

PLAN_FORM = """2. film.json: BIE's film form (bie/brain/studio_film.py) for all {n} lines, its sentences the script's lines word for
   word and in order.
3. pictures.json: {{"pictures": [{{"id": "...", "prompt": "...", "grid": false}}], "shots": {{"<shot id>": "<picture id>"
   or "<picture id>-<frame 1-4>" for a frame of a grid}}}}. Prompts as the skill says: no text in a picture, generic
   people, a grid of four story frames where only heads move a little. At most {max_pictures} pictures. Two more keys
   when a shot needs them: "states": {{"<shot id>": ["<picture or frame>", ...]}}, the pictures of its visual.steps in
   order (the first is the shot's own picture), and "depth": ["<shot id>", ...], the photos that get the 2.5D camera.{no3d}
4. english.json: {{"<script line, word for word>": "<its English, technical words as they are>"}} for every line (the
   subtitle under the film, rule F-1).
Run, until it finds nothing:
{python} tools/film_check.py --film {work}/film.json --question {work}/question.json --pictures {work}/pictures.json
Reply in one line: the shots, the pictures and the problems left."""

PLAN = PLAN_HEAD + PLAN_STORY + PLAN_FORM


# Padav 4 (7 December 2026): with form "code" BIE's code writes the film form from the chhaya (bie/brain/chhaya_film.py);
# job cf4 had shown the maker's 28.7-minute plan step was the form itself. The maker writes only what code cannot: the
# pictures, the English and the narrator's Devanagari, and then, looking at the drawn pictures, where everything is.
PLAN_CHHAYA_CODE = """
{work}/chhaya.json is this film's chhaya, written by BIE's writer with the script and checked by BIE: for every line (n
as in lines.md) its job (kaam), the shape of its idea, its picture world (duniya), the things in it (cheezein), the
action (kriya) on its word (shabd), the route (raasta) of what goes, what has changed after it (badlaav) and what the
learner must see (dekhna); each world with its scale, its places, where its things sit, how a misaal maps and what
keeps moving behind its lines; each thing with its true shape, colour, moving parts and scale. BIE's code writes the
film's form from it: you do not write film.json. {work}/shots.json lists the shots as code makes them (id, world, the
lines it holds, same_as when a world comes back) and {work}/needs.json, per world, what its picture must hold: the
names to place, whether its people are needed (faces and mouths for bubbles), the parts that act, water levels, the air
a smell fills, what flows behind its lines, the world it is a closer look into (dive_from) and the analogy it may turn
to line up with (turn_after). Take from the skill the way of each world (Tareeka 1 or 4, a structural cutaway, a real
photograph), the look of every picture and its people.

Step 1 of 3. Write, all inside {work}:
1. plan.md, short: the lines the chhaya gets wrong (a science fault, a world that cannot be drawn as written), each
   with why, for the review and for BIE's writer; "none" when there is none. For each such line also write
   fixes.json: {{"lines": {{"<line number>": {{"badlaav" or "raasta" or "dekhna" or "shabd": "<the field, corrected, in the
   chhaya's own words and form>", "cheezein": ["<name>", ...], "why": "<one line>"}}}}}}, only the fields that change
   (a line's world and kriya stay). BIE's code writes the film from the corrected lines, so a fault you find is not
   shown; leave fixes.json out when nothing is wrong. Code sends each road of a raasta its own thing (the thing whose
   place it starts at; else the molecule its last stop is named after), so never put a place or a made-up carrier in
   cheezein to get two things moving.
"""
PLAN_FORM_CODE = """2. pictures.json: {{"pictures": [{{"id": "...", "prompt": "...", "grid": false}}], "shots": {{"<shot id>": "<picture id>"
   or "<picture id>-<frame 1-4>" for a frame of a grid}}}}, one picture for each shot of shots.json without same_as and
   without "by": "cards" or "game" (BIE's code shows those itself).
   Prompts as the skill says (no text in a picture, generic people, a grid of four story frames where only heads move a
   little), and each prompt says where every name of its world in needs.json sits, in percent of the picture, each
   clearly apart and in view (a hidden name cannot be shown). Nothing stands in front of a thing a line moves (a pillar,
   a pole, a person before a train that slides away): it would be cut with it or leave a hole (job ph13d's station
   picture was drawn again for its two pillars). At most {max_pictures} pictures. "states" and "depth" as the skill
   says, when a shot needs them.{no3d}
3. english.json: {{"<script line, word for word>": "<its English, technical words as they are>"}} for every line (the
   subtitle under the film, rule F-1). When it is already there, the script's writer wrote it with the line: keep it, add
   only a line it lacks, and read it beside lines.md before anything else: it says plainly what each line means.
4. voices.json: {{"<script line, word for word>": "<the same line in Devanagari, as the narrator says it>"}} for every line. When it is already
   there, BIE's code wrote those lines word by word as its makers have written these words before: keep them, add only the lines it lacks.
Reply in one line: the pictures and the lines you noted.
"""
# A film most of whose lines BIE's own game world already shows (bie/brain/dhaara_shot.py): the maker is asked only for what is left. Job bi5-a (30 December
# 2026) had one picture to ask for and used the whole plan message: 24 calls and 2.6 million tokens of input, 17 of them looking up in BIE's code whether the
# lines of the game's world were its to plan; its fixes for those lines could not reach them (what they show is worked out from the game's diary).
PLAN_KHEL = """This job makes the film of {film} ({title}). Course: {course}. Language: {language}.{hold} Its {n} lines, in order, are in {work}/lines.md.
{bana}
Step 1 of 3. {left}Write, inside {work}:
"""
PLAN_KHEL_GAMES = """BIE's code already shows {shown} of them: they are played on the world of the heading's own game, which was made, checked and played before this job
(the shots with "by": "game" in {work}/shots.json: {games}). Nothing is asked of you for those shots: no picture, no fix, no check. Do not open
dhaara.json, BIE's code or its docs to see how they are made.
"""
# The pictures that the heading ordered once for all its films (bie/brain/chitra_suchi.py) are there already, with where everything stands in them.
PLAN_KHEL_GHAR = """The pictures of {ghar} were drawn once for all the films of this heading, and where everything stands in them is known: nothing is asked of you for those
shots, no picture, no point, no check.
"""
PLAN_KHEL_PICTURE = """What is left is {shots}. {work}/needs.json says what the picture of each of their worlds must hold, and
{work}/chhaya.json (only the rows of lines {lines}, and their world) what those lines show. Read, for how a picture is asked for, sections 2 and 5 of
.claude/skills/bie-scene-planner/SKILL.md and one or two prompts of its references/golden-prompts.md that are nearest to yours; nothing else of the skill.
"""
PLAN_KHEL_FORM = """- pictures.json: {{"pictures": [{{"id": "...", "prompt": "...", "grid": false}}], "shots": {{"<shot id>": "<picture id>"}}}}, one picture for each shot
  that is left. No text in a picture; each prompt says where every name of its world in needs.json sits, in percent of the picture, each clearly apart
  and in view; nothing stands in front of a thing a line moves.{no3d}
"""
PLAN_KHEL_WORDS = """- english.json: {{"<script line, word for word>": "<its English, technical words as they are>"}} for every line of lines.md (the subtitle under the film).
  When it is already there, the script's writer wrote it: keep it, add only a line it lacks.
- voices.json: {{"<script line, word for word>": "<the same line in Devanagari, as the narrator says it>"}} for every line of lines.md.
  When it is already there, BIE's code wrote those lines: keep them, add only the lines it lacks.
- plan.md: "none"; or, when reading a line shows you a science fault in the line itself, that line and why, in one sentence.
Reply in one line.
"""
MADE_OF = """
WHAT THE THINGS OF THIS FILM ARE MADE OF (from the book, checked by BIE; also in {work}/banavat.json). Every picture that shows them keeps
this: each part on its own side, in this order, inside what holds it, and the prompt says so with the part's place. When the picture is
drawn, BIE's code holds it to this:
{parts}
"""
PLACE_CODE = """Step 2 of 3. BIE drew your pictures into {work}/pictures/ (a grid split into <id>-1.png .. <id>-4.png).
{work}/pictures-report.json gives each grid's frame pairs: the whole-frame jump (FILM is clean below 7.5) and the face
jump (clean below 25); a far pair plays as a cut unless you look at it closely and trust it. Pictures that could not be
drawn are named there, and under "room" each picture of one thing that leaves too little plain ground at a side (8 %
at the sides and top, 15 % at the bottom): BIE's camera cannot lean in on it without cutting it, so its lines get the
light, not a closer look; redraw it smaller if its lines need a closer look. Each picture also has a copy with a percent ruler in {work}/pictures/ruled/<name>.jpg (lines
every 10 %): read the points off it. Look at every picture (read the image files). Then, inside {work}:
1. maps.json, where everything really is, for BIE's code to write the film from: {{"schema": "bie.world-map/1", "worlds":
   {{"<world, as in needs.json>": {{"picture": "<picture id>", "type": "photo" or "cutaway", "at": {{"<name>": [x, y]}},
   ...}}}}}}. For every world of needs.json: "at" for each of its names that is in the picture (a stretch, such as a
   chain of carriers, as a list of points in order, through every carrier the road passes; a name not in the picture is
   left out, BIE reports it). A name of a whole thing or a space points at its middle, well inside it (the balloon at
   the middle of the balloon, not its knot; a space at its widest part); a name of a membrane or a skin points on it;
   BIE's eyes grow each place's whole area from its point; "people": [{{"face": [x, y], "mouth": [x, y], "voice": "man" or "woman"}}] when people is
   true; "painted": ["<a molecule or ion the picture itself paints>"] (BIE then never starts a moving copy on it);
   "clear": [[x, y], ...] two or three empty places for words and marks, off faces and the main structures;
   "parts": [{{"id", "name", "seen": "front", "side" or "",
   "looks", "box": [x0, y0, x1, y1], "inside": [[x, y], ...], "outside": [[x, y], ...]}}] for each needed part that is
   in the picture; "levels": {{"<name>": y}} for two water levels when levels is true; "boxes": {{"<source>": [x0, y0, x1,
   y1], "<the space it fills>": [x0, y0, x1, y1]}} when air is true; "flow": {{"what": "<H+, e-, water, light ...>",
   "points": [[x, y], ...]}} when a flow is named; "from": {{"world": "<dive_from>", "at": [x, y]}}, the point in that
   world's picture where this world is, when dive_from is named; "turned": {{"after": ["<turn_after>"], "turn": 90,
   "at": {{...}}}} only when the picture is to be turned to line up with that analogy (its places after the turn).
2. flips.json: {{"lines": {{"<shot id>|<line index in the shot, from 0>": ["<frame file name, such as lab-2.png>", ...]}}, "trust": ["<stem a>|<stem b>"]}}
   for the lines whose photo frames move; trust only a pair you looked at closely.
3. redraw.json, only if a picture is wrong for its world: {{"pictures": [{{"id", "prompt", "grid"}}]}}, at most
   {max_redraw}; BIE draws them once and you map again.
Reply in one line.
"""
# the golden film of 11.6.3a passes BIE's checks only as a planned film (studio_film.problems with question["golden"]):
# a background flow under a line that does not name it (E8), a molecule in a meeting the line does not name, more than
# one cut, no analogy pin. A form code wrote from a checked chhaya shows the same on purpose; job cf4's maker changed eight
# of the chhaya's lines to satisfy them. The review changes what the frames show wrong, not those.
REVIEW_CODE = """BIE's code wrote film.json from the chhaya and your maps ({work}/form-report.json: its gaps and BIE's checks). Change
only what the frames show wrong for a learner, or a gap you can fill from the chhaya; a finding of film_check that the
golden film shows too (a flow behind a line that does not name it, a molecule in a meeting the line does not name, more
than one cut, no analogy pin) is the chhaya's choice, not a fault: leave it. If a point is wrong, correct maps.json too.
"""
AGAIN_CODE = """BIE drew the pictures of redraw.json again into {work}/pictures/ (see {work}/pictures-report.json). Look at them and
map again as in step 2 (maps.json, flips.json); no further redraw. Reply in one line.
"""


KHEL_KA = "game"                 # shots.json, "by": the shot is played on the world of the heading's own game


def baaki_kaam(shots: list, ghar=()) -> dict:
    """What is left to a maker when the film has shots on its game's own world, or in worlds whose picture the heading has had drawn (``ghar``, the worlds): {"games": the first ones' ids, "ghar": the second ones' ids, "shown": how
    many lines the games hold, "shots": the other shots that need a picture}. Nothing when there is neither, or when a film with games only has more lines outside them (it is then planned as any other)."""
    lines = lambda rows: sum(len(x.get("lines") or []) for x in rows)
    games = [x for x in shots if x.get("by") == KHEL_KA]
    housed = [x for x in shots if x.get("by") not in (KHEL_KA, "cards") and x.get("world") in ghar]
    others = [x for x in shots if x not in games and x not in housed]
    from bie.brain import manch
    code_ke = lambda x: x.get("by") == "cards" or str(x.get("world") or "").startswith(manch.WORLD)      # drawn by code, or on the photo-look stage whose plates are BIE's own orders
    left = [x for x in others if not x.get("same_as") and not code_ke(x)]
    if others and not left and all(code_ke(x) for x in others) and not games and not housed:
        return {"games": [], "ghar": [], "shown": 0, "lines": [], "shots": []}      # a film of stage and measuring lines alone: a maker was asked to plan pictures of which there were none (rehearsal of 2.4 g, 31 December 2026)
    if not housed and (not games or lines(others) > lines(games)):
        return {}
    return {"games": [x["id"] for x in games], "ghar": [x["id"] for x in housed], "shown": lines(games), "lines": [n for x in others for n in x.get("lines") or []], "shots": left}


def plan_task(fill: dict, chhaya: bool, form: str = "", left: dict | None = None) -> str:
    """Step 1's message: the scene plan from the script, or, with a chhaya, the film from it (only the changes planned);
    with form "code", only the pictures, the English and the voices (code writes the form). ``left`` (``baaki_kaam``): the film's game shows
    the rest already."""
    if chhaya and form == "code" and left:
        said = PLAN_KHEL_PICTURE.format(work=fill["work"], lines=", ".join(map(str, left["lines"])), shots="; ".join(
            f"shot {x['id']} (lines {', '.join(map(str, x['lines']))}, world \"{x['world']}\")" for x in left["shots"])) if left["shots"] else ""
        bana = (PLAN_KHEL_GAMES.format(work=fill["work"], games=", ".join(left["games"]), shown=left["shown"]) if left["games"] else "") + (
            PLAN_KHEL_GHAR.format(ghar="shots " + ", ".join(left["ghar"])) if left.get("ghar") else "")
        return (PLAN_KHEL + (PLAN_KHEL_FORM if said else "") + PLAN_KHEL_WORDS).format(**{**fill, "left": said, "bana": bana})
    if chhaya and form == "code":
        return (PLAN_HEAD + PLAN_CHHAYA_CODE + PLAN_FORM_CODE).format(**fill)
    if not chhaya:
        return PLAN.format(**fill)
    task = PLAN_HEAD + PLAN_CHHAYA + PLAN_FORM
    return task.format(**fill).replace("Reply in one line: the shots, the pictures and the problems left.",
                                       "Reply in one line: the shots, the pictures, the lines changed from the chhaya and "
                                       "the problems left.")


PLACE = """Step 2 of 3. BIE drew your pictures into {work}/pictures/ (a grid split into <id>-1.png .. <id>-4.png).
{work}/pictures-report.json gives each grid's frame pairs: the whole-frame jump (FILM is clean below 7.5) and the face
jump (clean below 25); a far pair plays as a cut unless you look at it closely and trust it. Pictures that could not be
drawn are named there, and under "room" each picture of one thing that leaves too little plain ground at a side (8 %
at the sides and top, 15 % at the bottom): BIE's camera cannot lean in on it without cutting it, so its lines get the
light, not a closer look; redraw it smaller if its lines need a closer look.
Each picture also has a copy with a percent ruler in {work}/pictures/ruled/<name>.jpg (lines every 10 %): read the points
off it. Look at every picture (read the image files). Then, inside {work}:
1. Put every point of film.json where the thing really is in its picture (percent of the picture): names, paths, the
   parts that move, bubbles at the speaker's mouth, marks.
2. placed.json: {{"<shot id>": {{"parts": {{"<part id>": {{"inside": [[x, y], ...], "outside": [[x, y], ...], "box": [x0, y0,
   x1, y1]}}}}}}}} for each shot whose cut parts act.
3. flips.json: {{"lines": {{"<shot id>|<line index in the shot, from 0>": ["<frame file name, such as lab-2.png>", ...]}}, "trust": ["<stem a>|<stem b>"]}}
   for the lines whose photo frames move; trust only a pair you looked at closely.
4. redraw.json, only if a picture is wrong for its line: {{"pictures": [{{"id", "prompt", "grid"}}]}}, at most
   {max_redraw}; BIE draws them once and you place again.
Run film_check again. Reply in one line."""

AGAIN = """BIE drew the pictures of redraw.json again into {work}/pictures/ (see {work}/pictures-report.json). Look at them and
place again as in step 2 (film.json, placed.json, flips.json); no further redraw. Run film_check. Reply in one line."""

REVIEW = """Step 3 of 3. BIE built and played the film. {work}/frames/ holds frames of every line ("<line>-<second>.jpg",
twice a second where things move), {work}/watch.json what the watcher found, {work}/build-report.json BIE's checks and
every frame pair. Look at the frames of every line as a learner would (read the images): does each line do one clear
thing on its word, is the science right, does a face melt, does a copy stay behind a moving part, does a bubble leave
the frame? Write {work}/review.md, line by line: what is wrong and what you change. Then fix film.json, placed.json and
flips.json (no new pictures) and run film_check. Add what you learned to {work}/YAADEIN_NEW.md. Reply in one line."""


REVIEW_THINGS = """

Some shots are drawn by code from cards (shot "vastu": the things as the shot opens; sentence "badlo": what changes on it,
each {"thing", "maan": {property: value}, "on": word, "ms"}). Correct them there: a wrong number, a late change, a thing to
move (its x and y are in the player's unit, 100 across and 56.25 down) or to hide ("dikhe": 0). A change stays on the
shot's later lines; a later shot of the same world opens with its own "vastu". Never paint over a card with a sketch to
hide a wrong number: change the number."""


# what code's own film_check found after the review (Navin, 26 December 2026, option b: the review's session was refused
# film_check when it typed the command another way, jobs ph16 to ph19; code runs it now and hands the result back once,
# with no change to the commands the session may run)
CHECKED = """BIE's code ran film_check on the film.json you fixed; the full result is in {work}/film-check.json. Your fixes
brought {found} findings that were not there before the review:
{listed}
Fix in film.json, placed.json and flips.json (no new pictures) what is a real fault for a learner; a finding the golden
film shows too (a flow behind a line that does not name it, a molecule in a meeting the line does not name, more than one
cut, no analogy pin) is the chhaya's choice: leave it. Reply in one line."""


# A fresh film's measuring worlds are drawn by BIE's cards, with no picture asked for (chhaya_film.measuring). Off until a
# BIE run with the cards meets the bar set for the fixed form (the first look's problems halved on 2.2b): then on for all.
FRESH_CARDS = False


KARO_BAAKI = """BIE's code has already written {done} of this film's lines in this form, from the soch: they stand in
{work}/karo.json, with their worlds in "duniya". Those lines are done and are put back as they are, whatever you write; do
not touch them, and do not change a thing they use. YOUR LINES ARE THESE AND NO OTHERS ({asked}), each with what code could
not do; what code did write for them stands in karo.json as a beginning. Write each of them whole, in karo.json, so that it
shows what its line explains:
{listed}
Before you write a line, read how the line before it leaves the world: a thing keeps its last change. What your line brings
only for itself goes again on it or is hidden (dikhe 0) on its last word, so that the next line of code finds the world as
it left it. A thing you need that is not there: add it to that world's "cheezein", under a new name, "dikhe": 0.
All you need is in this message and in {work}: do not read BIE's own code (bie/, tools/), BIE checks your lines and tells you what is wrong.

"""


def karo_task(work: Path, only: list | None = None, code: dict | None = None) -> str:
    """The maker's step for the fixed form (karo, the experiment of 26 December 2026): after mapping, each line's showing
    in a few fixed words, which code does exactly and checks before the film is built. ``only``: the worlds it is asked
    for (a fresh film's measuring worlds). ``code``: what BIE's code wrote from the soch (soch_karo.film_ka); then only the
    lines it could not do are asked for."""
    from bie.brain import chhaya_film, vastu
    verbs = "\n".join(f"   - {v}: {how}" for v, how in chhaya_film.KARO_VERBS.items())
    which = ("does not begin\nwith \"Manch: \" (the manch shows those lines from the motion model)" if only is None else
             "is one of these, drawn by\nBIE's code from its cards and by no picture: " + "; ".join(only))
    cards, moves = vastu.catalogue(), ""
    try:                                                 # the heading's own motions, so no graph's number is made up
        from bie.brain.saancha import gati
        model = chhaya_film.motions(json.loads((work / "chhaya.json").read_text(encoding="utf-8")))
        if model:
            moves = "\n   This heading's motions, from BIE's checked model; a curve, a slope or a meter takes its numbers from here:\n" + \
                "\n".join(f"   - {x}" for x in gati.sutr(model))
    except (OSError, ValueError, KeyError):
        moves = ""
    first = KARO_BAAKI.format(done=len(code["bane"]), work=work, asked=len(code["baaki"]), listed="\n".join(
        f"- line {n}: {'; '.join(why)}" for n, why in sorted(code["baaki"].items()))) if code else ""
    return (first + f"""The fixed form (karo). BIE's code will no longer guess a line's showing from the chhaya's dekhna; it does
exactly what you write here and nothing else. For every line of {work}/chhaya.json whose world (duniya) {which}, write in {work}/karo.json what the line does on the
screen, in these words only:
{verbs}
Rules:
1. A name is a name of that line's world in {work}/maps.json: a key of its "at" or the name of one of its "parts".
   chale, ghoome and ruke move cut parts ("parts"); a name of "at" can light up, carry words, be an end of an arrow or a
   measure, or be where something goes.
2. One verb in each entry, at most 6 entries a line; "shabd": the word of the line the thing happens on (a word the
   line says); "rahe": true keeps a mark on the next lines (else it fades when the next line starts).
3. A thing that measures or shows (a clock, a meter, a board, a camera, a scale) never goes and never pushes.
4. Words by a thing, never on an empty place; likho at most 40 letters, bada at most 24. A word card (likho without
   par) only for words the line says.
5. Every line shows something on its word: when nothing moves, a chamke or a likho on the thing it speaks of. A line that
   asks a question is put on the screen by BIE itself, with a "?" on what it asks about: never write the question again.
   Its card stands over the top 16 percent of the picture, and what it asks is not shown before the line that answers it:
   no live number, no mark, no box that gives the answer away.
6. A world comes back as it last stood: what an earlier line wrote and this one does not speak of (a working, a dot's
   name) is hidden first ("dikhe": 0). In a table the lit box shows where a number lands; no arrow from the working to it.
7. The chhaya's dekhna and fixes.json say what each line should show; write that, in this form. english.json says in plain
   English what each line means: where a line's Hindi can be read two ways, its English decides.
8. Things drawn by code. A world that only measures or counts (a number line, a bar, a graph, a meter, a worked fraction:
   the chhaya's scale "abstract") is made of BIE's own cards, not of its drawn picture: a painted bar cannot shrink, a
   card's bar can. Give it in "duniya", under the world's own name:
   {{"Limit ki patti": {{"tasveer": "neela", "cheezein": [
     {{"naam": "number line", "card": "naap.rekha", "x": 50, "y": 36, "maan": {{"se": 3.8, "tak": 3.95, "kadam": 0.01}}}},
     {{"naam": "Ratio ka point", "card": "naap.bindu", "par": "number line", "maan": {{"maan": 3.92}}}}]}}}}
   tasveer: neela, slate or saanjh, a quiet ground made by code in place of the drawn picture; "" keeps the drawn picture
   and puts the things on it (a speedometer beside a car, where the picture is empty). A scale painted in a picture (the
   seconds under a road) gets a number line laid over it, so dots and bars can move on it: its x, y and chaudai from the
   map's points of two of its marks, se and tak from their values. What the picture has painted and your things now show
   (a bar, a needle, a drawn arrow) cannot change with them: hide it, "chhupao": ["<a name of the map's parts>"] beside
   "cheezein", and give it as a card when the lines speak of it. x and y: percent of the picture,
   the thing's own middle; a thing with "par" stands on that thing's values instead. At most 14 things. Give each thing the
   name the chhaya gives it. Everything stands inside the picture, no two words on each other: BIE's code checks it on
   every line. "dikhe": 0 keeps a thing unseen until a line changes it to 1 (every card has dikhe and size).
   On its lines, badlo changes a thing by its real numbers (the model's and the script's, never invented): a gap that
   closes is {{"badlo": "Δt patti", "maan": {{"lambai": 0.1}}}}, a number that nears a limit is the dot's maan, zooming in
   is the number line's se, tak and kadam. A thing keeps its change on the next lines. Two numbers that belong together
   (a meter and the curve it reads, a fraction and the chord it works out) are tied, not moved side by side: "jod" on the
   later thing gives its property from the earlier one's, {{"naam": "meter", "card": "naap.meter", "x": 82, "y": 64, "jod":
   {{"maan": "0.24 * pow({{vakra.tak}}, 2)"}}}} for x = 0.08 t³; badlo then changes the curve alone and the meter follows. In the other verbs a thing's name
   is a place, and so are "<thing>: <one of its places>" and "<number line>: <a value>" ("number line: 3.84").
   The cards:
{cards}{moves}
   A thing none of these cards can show stays on the drawn picture; say in your reply which card is missing.
{{"schema": "bie.karo/1", "duniya": {{}}, "lines": {{"<line n>": [{{"chale": "...", "tak": "...", "shabd": "..."}}, ...]}}}}
Reply in one line.""")


# The script's words changed after the film was planned (Navin's word rule of 27 December 2026, NIYAM S-21: heading 2.2 had
# 60 of its 201 lines reworded while seven of its film's parts were planned and drawn): the plan, the pictures and the
# maps stand, for a reworded line says the same thing; only what is kept by the line's own words is written again.
NEW_WORDS = """The script's writer reworded lines of this film after it was planned: each says the same thing as before, in the same
place, in other words. The plan, the pictures and the maps stay. The new wordings:
{listed}
For each of them, inside {work}:
1. voices.json: add "<the new line, word for word>": "<the same line in Devanagari, as the narrator says it>", as the lines
   already there are written. Leave a line alone whose voice is said below to stand.
2. english.json: add its English in the same way ("<the new line, word for word>": "<its plain English>"), where the line has none yet.
3. The chhaya's "shabd" is the word its happening comes on. Where it is given below as no longer said, give the word of the
   new line in fixes.json, under "lines": {{"<line number>": {{"shabd": "<a word the new line says>", "why": "reworded"}}}}, beside
   what is there already.
Change nothing else. Reply in one line."""


def own_english(question: dict, work: Path) -> int:
    """The script writer's own English of the film's lines (rule S-21) put into english.json; how many lines have it."""
    own = {str(x.get("roman") or ""): str(x["english"]) for x in question.get("teacher_lines") or [] if x.get("english")}
    if own:
        path = work / "english.json"
        have = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
        path.write_text(json.dumps({**(have if isinstance(have, dict) else {}), **own}, ensure_ascii=False, indent=1), encoding="utf-8")
    return len(own)


def pal_ki_lines(work: Path, source: str, film: str, shadow: dict, question: dict) -> dict:
    """The lines on painted pictures that code can write from the form's moments (``bie/brain/pal_karo.py``, NIYAM TG-228), put into karo.json where nothing is written yet: {"lines": how many, "baaki": {line: why not, or not wholly}}; {} when the run holds no such form."""
    import vm_studio
    from bie.brain import pal_karo, sudhaar
    read = lambda name: json.loads((work / name).read_text(encoding="utf-8")) if (work / name).exists() else {}
    form = (((vm_studio.maybe_json(source, "soch.json") or {}).get("films") or {}).get(film)) or {}
    if not form.get("lines"):
        return {}
    here = read("karo.json") or {"schema": "bie.karo/1", "duniya": {}, "lines": {}}
    maps, texts = read("maps.json"), [str(x.get("roman") or "") for x in question.get("teacher_lines") or []]
    flips = ghar_ke_flips(work, read("flips.json"))
    names = {p.stem: p for p in (work / "pictures").glob("*.*") if p.suffix in (".png", ".jpg")}
    free = {n for n in range(1, len(texts) + 1) if str(n) not in (here.get("lines") or {})}
    try:
        got = pal_karo.likho(form, shadow, texts, maps, shadow.get("vastu_kosh") or [], flips.get("lines") or {}, read("shots.json") or [], sudhaar.haalaten(maps, names), sirf=free)
    except Exception as exc:                             # code's own fault costs no film: its lines are shown as before
        return {"error": f"{type(exc).__name__}: {str(exc)[:200]}"}
    if got["lines"]:
        here.update(lines={**got["lines"], **(here.get("lines") or {})}, jagah={w: {**(got["jagah"].get(w) or {}), **((here.get("jagah") or {}).get(w) or {})} for w in {*got["jagah"], *(here.get("jagah") or {})}}, se_pal=sorted({*(here.get("se_pal") or []), *map(int, got["lines"])}))
        (work / "karo.json").write_text(json.dumps(here, ensure_ascii=False, indent=1), encoding="utf-8")
    return {"lines": len(got["lines"]), "baaki": got["baaki"]}


def dabbon_ki_tasveer(work: Path, source: str, film: str, coded: dict) -> dict:
    """The small pictures that the heading had drawn for the boxes of its boards (``bie/brain/dabbe_chitra.py``, NIYAM TG-227), put beside this film's own and into its boards, in place: {world: how many boxes have one}; {} when the run has none."""
    import vm_studio
    from bie.brain import dabbe_chitra
    suchi, hain = vm_studio.maybe_json(source, "dabbe.json"), vm_studio.maybe_json(source, "dabbe-hain.json")
    mine = ((suchi or {}).get("kis") or {}).get(film) or {}
    there = set(((hain or {}).get("chitra") or {})) & {i for boxes in mine.values() for i in boxes.values() if re.fullmatch(r"[a-z0-9-]{1,40}", str(i))}
    (work / "pictures").mkdir(parents=True, exist_ok=True)
    for i in sorted(there):
        try:
            (work / "pictures" / f"dabba-{i}.webp").write_bytes(vm_studio.read_bytes(source, f"dabbe/{i}.webp"))
        except Exception:                                # not to be had: its box keeps its word
            there.discard(i)
    return dabbe_chitra.lagao(coded["karo"], mine, there) if there and coded else {}


def heading_pictures(work: Path, source: str, aur: Path | None = None) -> dict:
    """The pictures that the heading had drawn once for all its films (tools/vm_khel_tasveer.py, ``chitra``), put where this film's maker would have had them made: {"worlds": how many, "baaki": {world: why it is still asked
    for}}; {} when its run has none. ``aur``: the folder of those that this film had made in the same way (``ghar_ke_baaki``)."""
    import vm_studio
    from bie.brain import chitra_haalat, chitra_suchi
    suchi, maps = vm_studio.maybe_json(source, "chitra.json"), vm_studio.maybe_json(source, "chitra-maps.json")
    if not suchi or not maps:
        return {}
    if aur:
        mine, there = (json.loads((aur / name).read_text(encoding="utf-8")) for name in ("chitra.json", "chitra-maps.json"))
        suchi = {**suchi, "pictures": [*(p for p in suchi.get("pictures") or [] if p["world"] not in {q["world"] for q in mine["pictures"]}), *mine["pictures"]], "nahi": {**(suchi.get("nahi") or {}), **(mine.get("nahi") or {})}}
        maps = {**maps, "worlds": {**(maps.get("worlds") or {}), **there["worlds"]}}
    kahan = lambda name: str(aur) if aur and (aur / name).exists() else source
    read = lambda name: json.loads((work / name).read_text(encoding="utf-8"))
    shots = read("shots.json")
    shadow, zinda = (read(n) if (work / n).exists() else {} for n in ("chhaya.json", "zinda.json"))
    got = chitra_suchi.film_ke(suchi, maps, [x for x in shots if x.get("by") not in ("cards", KHEL_KA)], read("needs.json"), shadow.get("duniya") or [], zinda or [], str(shadow.get("film") or ""))
    got["worlds"] = {w: {**m, "at": chitra_suchi.upar_rakho(m.get("at") or {})} for w, m in got["worlds"].items()}

    def bytes_of(p: dict) -> bytes:
        if p.get("kori"):
            return chitra_suchi.zameen_ki_tasveer()
        if not p.get("se"):
            return vm_studio.read_bytes(kahan(f"chitra/{p['id']}.jpg"), f"chitra/{p['id']}.jpg")
        here = work / "pictures" / f"{p['se']}.png"      # a living world's own: it lies here where one of its shots stands in this film
        if here.exists():
            return here.read_bytes()
        try:
            return vm_studio.read_bytes(source, f"pictures/{p['se']}.png")
        except Exception:
            return vm_studio.read_bytes(source, f"pictures/{p['se']}.jpg")
    (work / "pictures").mkdir(parents=True, exist_ok=True)
    for p in list(got["pictures"]):
        mine = {p["id"], *(chitra_haalat.naam(p["id"], k) for k in p.get("haalat") or [])}
        try:
            from PIL import Image
            import io
            for k in p.get("haalat") or [None]:           # a picture's states, the first of them the picture itself (bie/brain/chitra_haalat.py)
                data = bytes_of(p) if k in (None, 1) else vm_studio.read_bytes(kahan(n := f"chitra/{chitra_haalat.naam(p['id'], k)}.jpg"), n)
                Image.open(io.BytesIO(data)).convert("RGB").save(work / "pictures" / f"{p['id'] if k is None else chitra_haalat.naam(p['id'], k)}.png")
            for half in p.get("raah") or []:              # the picture half-way between two of them
                Image.open(io.BytesIO(vm_studio.read_bytes(kahan(n := f"chitra/{half}.jpg"), n))).convert("RGB").save(work / "pictures" / f"{half}.png")
        except Exception as exc:                          # not to be had: asked for as before
            world = next(w for w, m in got["worlds"].items() if m.get("picture") in mine)
            got["baaki"][world] = f"its picture could not be read: {type(exc).__name__}"
            got["pictures"].remove(p)
            got["worlds"].pop(world)
            got["flips"] = {k: v for k, v in got["flips"].items() if got["shots"].get(k.split("|")[0]) not in mine}
            got["shots"] = {k: v for k, v in got["shots"].items() if v not in mine}
    (work / "chitra-film.json").write_text(json.dumps(got, ensure_ascii=False, indent=1), encoding="utf-8")
    return {"worlds": len(got["worlds"]), "baaki": got["baaki"], **({"haalat": sum(len(v) > 1 for v in got["flips"].values())} if got["flips"] else {})}


def ghar_ke_baaki(work: Path, source: str, baaki: dict, question: dict, *, client, model: str, course: str = "", baithak=None) -> tuple:
    """The worlds of this film whose picture its heading has not (``baaki``: heading_pictures'), made the way the heading's are: an order that stands already (its drawing had not come right) is drawn as it stands; the others are written by the writer in one short
    message (``chitra_suchi.poochho``: it holds all he needs, no skill and no code is read); each is drawn and looked at once (``vm_khel_tasveer.chitra``). (the folder they lie in, or None; what the summary says). What goes wrong here stops nothing: the
    planner is asked then, as before. (Job an1-e, 1 January 2027: for one picture of its seven the planner read the skill and BIE's own code for 2.09 million tokens, three quarters of what the whole film took.)"""
    import ek_nazar
    import vm_khel_tasveer
    import vm_studio
    from bie.brain import chitra_suchi
    from bie.brain.saancha import banavat
    norm, folder, said = chitra_suchi.norm, work / "ghar-baaki", {"worlds": len(baaki), "orders": 0, "calls": 0}
    suchi, shadow = vm_studio.maybe_json(source, "chitra.json") or {}, json.loads((work / "chhaya.json").read_text(encoding="utf-8"))
    film = str(shadow.get("film") or question.get("id") or "film")
    pal = json.loads((work / "dhaara.json").read_text(encoding="utf-8")).get("pal") or {} if (work / "dhaara.json").exists() else {}      # what goes from hand to hand is BIE's own and is not painted
    want = {w: x for w, x in chitra_suchi.maang({film: (shadow, question.get("teacher_lines") or [])}, {film: pal}).items() if norm(w) in {norm(b) for b in baaki}}
    naye = {norm(w) for w, why in baaki.items() if why.startswith("its picture was not asked for")}                 # the form names what that order had not
    orders, nahi = [p for p in suchi.get("pictures") or [] if norm(p["world"]) in {norm(w) for w in want} - naye], {}
    (folder / "chitra").mkdir(parents=True, exist_ok=True)
    for p in orders:                                     # what was drawn then and not taken is looked at once more before another is drawn
        try:
            (folder / "chitra" / f"{p['id']}.jpg").write_bytes(vm_studio.read_bytes(source, f"chitra/{p['id']}.jpg"))
        except Exception:
            continue
    left = {w: x for w, x in want.items() if norm(w) not in {norm(p["world"]) for p in orders}}
    try:
        if left and baithak:
            made = banavat.mere(vm_studio.maybe_json(source, "banavat.json"), [dict(d, jagahen=d.get("jagahen") or left[d["naam"]]["names"]) for d in shadow.get("duniya") or [] if d.get("naam") in left])
            task, sitting = chitra_suchi.poochho(left, shadow.get("vastu_kosh") or [], str((question.get("heading") or {}).get("title") or ""), work, [banavat.bolo(b) for b in made]), ""
            while task and said["calls"] < 2:
                (work / "chitra.json").unlink(missing_ok=True) if not said["calls"] else None
                sitting = baithak("chitra", task, sitting, effort="low")
                said["calls"] += 1
                got, bad = chitra_suchi.parkho(json.loads((work / "chitra.json").read_text(encoding="utf-8")), left)
                task = chitra_suchi.PHIR.format(work=work, problems="\n".join(f"- {b}" for b in bad[:40])) if bad else ""
            taken = {p["id"] for p in suchi.get("pictures") or []}
            for p in got["pictures"]:                    # one that is ordered anew is another picture than the heading's of the same place
                p["id"] = p["id"] if p["id"] not in taken else chitra_suchi.pid(p["world"], taken)
                taken.add(p["id"])
            orders, nahi = [*orders, *got["pictures"]], got["nahi"]
        (work / "chitra.json").unlink(missing_ok=True)
        said["orders"] = len(orders)
        if not orders and not nahi:
            return None, said
        (folder / "chitra.json").write_text(json.dumps({"schema": chitra_suchi.SCHEMA, "pictures": orders, "nahi": nahi}, ensure_ascii=False, indent=1), encoding="utf-8")
        summary: dict = {}
        if orders:
            vm_khel_tasveer.chitra(str(folder), client, model, folder, summary, course)
        new = json.loads((folder / "chitra-maps.json").read_text(encoding="utf-8"))["worlds"] if orders else {}
        ghar = {**((vm_studio.maybe_json(source, "chitra-maps.json") or {}).get("worlds") or {}), **new}
        new = {w: {**m, **ek_nazar.andar_se(w, next(x for k, x in want.items() if norm(k) == norm(w)), ghar)} for w, m in new.items()}       # a closer look into a world of the heading's
        (folder / "chitra-maps.json").write_text(json.dumps({"schema": "bie.world-map/1", "worlds": new}, ensure_ascii=False, indent=1), encoding="utf-8")
        said.update({k: v for k, v in (summary.get("chitra") or {}).items() if k in ("drawn", "kept", "baaki", "bina", "haalat") and v})
        return folder, said
    except (Exception, SystemExit) as exc:
        return None, {**said, "error": f"{type(exc).__name__}: {str(exc)[:200]}"}


def ghar_ke_flips(work: Path, flips) -> dict:
    """flips.json with what the heading's pictures do on this film's lines (``chitra_haalat.flips``); what stands in it already, the maker's or the fixed form's, stays."""
    path, flips = work / "chitra-film.json", flips if isinstance(flips, dict) else {}
    own = (json.loads(path.read_text(encoding="utf-8")).get("flips") or {}) if path.exists() else {}
    return {**flips, "lines": {**own, **(flips.get("lines") or {})}} if own else flips


def ghar_milao(work: Path, pictures: dict, report: dict) -> dict:
    """pictures.json with the heading's own pictures beside those that were drawn now, and the same in ``report``; as it was when the heading has none."""
    path = work / "chitra-film.json"
    if not path.exists():
        return pictures
    got = json.loads(path.read_text(encoding="utf-8"))
    ids = {p["id"] for p in got["pictures"]}
    out = {**pictures, "pictures": [p for p in pictures.get("pictures") or [] if p.get("id") not in ids] + got["pictures"], "shots": {**(pictures.get("shots") or {}), **got["shots"]}}
    (work / "pictures.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    report["made"].update({p["id"]: [f"{p['id']}-{k}.png" for k in p["haalat"]] if p.get("haalat") else [f"{p['id']}.png"] for p in got["pictures"]})
    return out


def own_voices(question: dict, work: Path, source: str = "") -> dict:
    """The lines' voice text by code (``bolo_kosh``), and the English that the form's run asked its writer for (``shabd.json``), put where the plan would have written them: {"lines": how many have a voice, "english": how
    many have their English, "of": all, "words": the words nobody knows}. What stands there already is kept."""
    import vm_studio
    from bie.brain import bolo_kosh
    got = (vm_studio.maybe_json(source, "shabd.json") or vm_studio.maybe_json(source, "slips/shabd.json") or {}) if source else {}
    lines = [str(x.get("roman") or "") for x in question.get("teacher_lines") or []]

    def add(name: str, new: dict) -> dict:
        path = work / name
        have = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
        have = {**new, **(have if isinstance(have, dict) else {})}
        if have:
            path.write_text(json.dumps(have, ensure_ascii=False, indent=1), encoding="utf-8")
        return have
    said, words = {}, {}
    for line in lines:
        text, miss = bolo_kosh.bolo(line, got.get("bolo"))
        if miss:
            words.update({w.lower(): None for w in miss})
        elif line:
            said[line] = text
    voices, english = add("voices.json", said), add("english.json", {k: v for k, v in (got.get("english") or {}).items() if k in lines})
    return {"lines": sum(bool(voices.get(x)) for x in lines), "english": sum(bool(english.get(x)) for x in lines), "of": len(lines), "words": list(words)[:60]}


def bina_awaaz_ki(work: Path, question: dict) -> list:
    """The numbers of the lines that a taken-back plan has no voice for: the script's words changed after it."""
    path = work / "voices.json"
    voices = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    return [n for n, x in enumerate(question.get("teacher_lines") or [], 1) if x.get("roman") and not voices.get(str(x["roman"]))]


def reworded(work: Path, question: dict, naye: list | None = None) -> list:
    """The lines a taken-back plan does not know: [{"n", "line", "english", "voice", "shabd"}], ``shabd`` the chhaya's word when the
    line no longer says it. ``naye``: the lines that were new before code wrote the voices it can (``own_voices``): of these
    the ones that still lack their voice, their English or their word; without it, every line that has no voice."""
    from bie.brain.chhaya_film import norm

    def read(name: str):
        path = work / name
        return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    voices, english = read("voices.json"), read("english.json")
    rows = {int(r.get("n") or 0): r for r in read("chhaya.json").get("lines") or []}
    fixed = (read("fixes.json") or {}).get("lines") or {}
    out = []
    for n, x in enumerate(question.get("teacher_lines") or [], 1):
        line = str(x.get("roman") or "")
        if not line or (voices.get(line) if naye is None else n not in naye):
            continue
        shabd = str((fixed.get(str(n)) or {}).get("shabd") or (rows.get(n) or {}).get("shabd") or "")
        row = {"n": n, "line": line, "english": str(english.get(line) or ""), "voice": bool(voices.get(line)),
               "shabd": shabd if shabd and norm(shabd) not in norm(line) else ""}
        if naye is None or not (row["voice"] and row["english"]) or row["shabd"]:
            out.append(row)
    return out


def new_words_task(work: Path, lines: list) -> str:
    listed = "\n".join(f"- line {x['n']}: {x['line']}" + ("\n  its voice stands" if x.get("voice") else "") + (f"\n  its English: {x['english']}" if x["english"] else "")
                       + (f"\n  its shabd {x['shabd']!r} is no longer said" if x["shabd"] else "") for x in lines)
    return NEW_WORDS.format(work=work, listed=listed)


KARO_FIX = """BIE's code checked {work}/karo.json and found {found} problems:
{listed}
Fix karo.json for these (the same words only). Reply in one line."""


def film_check_here(work: Path, question: dict) -> dict:
    """BIE's film_check on the work folder's film, run by code (not by the session) and kept as film-check.json."""
    import film_check
    film = json.loads((work / "film.json").read_text(encoding="utf-8"))
    pictures = json.loads((work / "pictures.json").read_text(encoding="utf-8")) if (work / "pictures.json").exists() else None
    found = film_check.check(film, question, pictures, folder=work)
    (work / "film-check.json").write_text(json.dumps(found, ensure_ascii=False, indent=1), encoding="utf-8")
    return found


def check_lines(found: dict, before: dict | None = None, most: int = 25) -> list:
    """film_check's findings as lines for the session (the kind, then the finding), only those not found before the
    review: the review's own fixes are what it is asked to check, not the chhaya's choices code's form already had (a
    planned film's rules, such as an aside's photo or a prerequisite line, fire on every code form)."""
    old = set(check_lines(before, None, 10 ** 6)) if before else set()
    lines = [f"- {k}: {x}" for k, v in found.items() if isinstance(v, list) and k != "notes" for x in v]
    return [x for x in lines if x not in old][:most]


AGAIN_FRESH = """Use the bie-scene-planner skill: read .claude/skills/bie-scene-planner/SKILL.md and the files it names first.{hold}
Course: {course}. Language: {language}. This job goes on with the film of {film} ({title}) that an earlier session
planned and placed; its work is in {work}: plan.md, film.json, pictures.json, placed.json, flips.json, english.json, the
pictures in pictures/ and their pairs in pictures-report.json; the script's lines are in lines.md, the heading in
question.json and book.md, and the film's chhaya in chhaya.json when it was made from one. Read them before the step
below. Run film_check as
{python} tools/film_check.py --film {work}/film.json --question {work}/question.json --pictures {work}/pictures.json

"""

# The place step in a session of its own (job field "place_fresh", 19 December 2026): job t1b's turn log showed the place
# step going on in the plan's session began each of its 18 calls with that session's 206 thousand tokens (the skill, its
# references and BIE's code the plan had read), for work that needs the pictures, needs.json and the maps' form.
PLACE_FRESH = """Use the bie-scene-planner skill: read .claude/skills/bie-scene-planner/SKILL.md first, and of the files it names
only what the step below needs.{hold} Course: {course}. Language: {language}. An earlier session of this job planned the
film of {film} ({title}); its work is in {work}: plan.md, pictures.json (each picture's prompt says where its names
sit), shots.json, needs.json, the chhaya in chhaya.json, the script's lines in lines.md. Read what the step needs.

"""

# What a run publishes of the maker's work, whatever happens (cf1 on 2 December 2026 lost 63 minutes of planning, drawing
# and placing to one error at the build), and what a later run takes back from it (``resume_from``).
PUBLISH = ("plan.md", "film.json", "pictures.json", "placed.json", "flips.json", "redraw.json", "review.md", "english.json",
           "YAADEIN_NEW.md", "pictures-report.json", "build-report.json", "watch.json", "lines.md", "chhaya.json",
           "shots.json", "needs.json", "maps.json", "voices.json", "form-report.json", "maps-ai.json", "eyes.json",
           "sawaal.json", "fixes.json", "banavat.json", "karo.json", "karo-report.json", "film-check.json", "film-code.json",
           "watch-1.json", "dhaara.json", "mook.json", "mook-baad.json", "mook-2.json", "mook-3.json", "mook-teen.json", "sudhaar.json", "chhupa.json", "parda-kosh.json")
TAKE_BACK = ("plan.md", "film.json", "pictures.json", "english.json", "placed.json", "flips.json", "redraw.json",
             "pictures-report.json", "review.md", "YAADEIN_NEW.md", "chhaya.json", "shots.json", "needs.json", "maps.json",
             "voices.json", "form-report.json", "maps-ai.json", "fixes.json", "dhaara.json", "parda-kosh.json")
# Padav 5, kadam 3: a picture keeps its id (the sha1 of its published JPEG, the key of its card in the almaari) from run
# to run: a resumed run keeps each taken-back JPEG and publishes it again unchanged while its picture is not redrawn
JPEG_QUALITY = 92
IDS = "pictures-sha1.json"
KEPT_JPEG = "pictures-jpg"
KEPT_CARDS = "kept-cards"      # a resumed run's pictures' own cards from the run it continues (aankh.lay reads them)
# cf1r (3 December 2026): its review was done but its MP4's pictures ran up to 35 s behind the voice; a run that goes on
# from a finished review only builds and plays the film again (with the watcher's clock), no new Claude session
RESUMABLE = ("plan", "pictures", "place", "place again", "review", "karo")
MADE_SCHEMA = "bie.claude-film-made/1"


# the parts of a run that work the machine itself; on the VM they take the machine in turn, so a second film's plan and
# pictures (Claude and Codex, on their own servers) go on while this one is seen, built, looked at and rendered
MACHINE_STEPS = re.compile(r"^(pairs measured|eyes|in-between frames|build|look|watch|frames|render mp4|mp4|tall mp4)\b")
_MACHINE = {"depth": 0, "handle": None}


@contextlib.contextmanager
def machine(summary: dict):
    """The machine's turn for this run (``BIE_HOME/machine.lock``, waited for), re-entrant; nothing off the VM."""
    home = os.environ.get("BIE_HOME")
    if not home or _MACHINE["depth"]:
        _MACHINE["depth"] += 1
        try:
            yield
        finally:
            _MACHINE["depth"] -= 1
        return
    import fcntl
    path = Path(home) / "machine.lock"
    path.parent.mkdir(parents=True, exist_ok=True)
    handle = path.open("w")
    waited = time.time()
    fcntl.flock(handle, fcntl.LOCK_EX)
    wait = (time.time() - waited) / 60
    if wait >= 0.01:
        times = summary.setdefault("times", {})
        times["waited for the machine"] = round(times.get("waited for the machine", 0.0) + wait, 2)
    _MACHINE["depth"], _MACHINE["handle"] = 1, handle
    try:
        yield
    finally:
        _MACHINE["depth"], _MACHINE["handle"] = 0, None
        handle.close()


@contextlib.contextmanager
def timed(summary: dict, name: str):
    """Minutes of one part of the run, added to ``summary["times"]`` (Navin, 3 December 2026: "ek 5 minute ki film hi 100
    minute mein bnegi to ek din mein ek chapter bhi poora nhi hoga"; cf1r's 99.8 minutes had no split by step). A part
    that works the machine waits for its turn first; the wait is counted apart."""
    with (machine(summary) if MACHINE_STEPS.match(name) else contextlib.nullcontext()):
        started = time.time()
        try:
            yield
        finally:
            times = summary.setdefault("times", {})
            times[name] = round(times.get(name, 0.0) + (time.time() - started) / 60, 2)


def _jpeg(png: Path) -> bytes:
    """A picture as a run publishes it (RGB JPEG, quality 92; the same bytes as ``bie.brain.aankh.jpeg_bytes``)."""
    import io
    from PIL import Image
    buf = io.BytesIO()
    Image.open(png).convert("RGB").save(buf, "JPEG", quality=JPEG_QUALITY)
    return buf.getvalue()


def _sha1(data: bytes) -> str:
    import hashlib
    return hashlib.sha1(data).hexdigest()


def publish(work: Path, out: Path, done: list) -> dict:
    """The maker's files and pictures copied out of the work folder (pictures as JPEG, quality 92; a taken-back picture
    not redrawn as the very JPEG it came from), the pictures' new cards (``cards/``, for the almaari) and ``made.json``:
    the steps finished and the pictures with their ids, so a later run can go on from here."""
    if not work.is_dir():
        return {}
    for name in PUBLISH:
        if (work / name).exists():
            shutil.copy(work / name, out / name)
    stems, ids = [], {}
    kept = json.loads((work / IDS).read_text(encoding="utf-8")) if (work / IDS).exists() else {}
    if (work / "pictures").is_dir():
        (out / "pictures").mkdir(exist_ok=True)
        for f in sorted((work / "pictures").glob("*.png")):
            was, original = kept.get(f.stem) or {}, work / KEPT_JPEG / (f.stem + ".jpg")
            if was.get("png") and original.exists() and was["png"] == _sha1(f.read_bytes()):
                data = original.read_bytes()
            else:
                data = _jpeg(f)
            (out / "pictures" / (f.stem + ".jpg")).write_bytes(data)
            stems.append(f.stem)
            ids[f.stem] = _sha1(data)
    if (work / "cards").is_dir():
        (out / "cards").mkdir(exist_ok=True)
        for f in sorted((work / "cards").glob("*.json")):
            shutil.copy(f, out / "cards" / f.name)
    made = {"schema": MADE_SCHEMA, "done": list(done), "pictures": stems, "ids": ids}
    (out / "made.json").write_text(json.dumps(made, indent=1), encoding="utf-8")
    return made


def take_back(source: str, work: Path) -> list:
    """A published film run's finished work put back in the work folder (``made.json`` of ``publish``); returns its
    finished steps."""
    import vm_studio
    from PIL import Image
    import io
    made = vm_studio.read_json(source, "made.json")
    if made.get("schema") != MADE_SCHEMA:
        raise SystemExit(f"resume_from: no {MADE_SCHEMA} made.json there")
    for name in TAKE_BACK:
        try:
            (work / name).write_bytes(vm_studio.read_bytes(source, name))
        except Exception:                                # a step not reached there: its file was never written
            continue
    if made.get("pictures"):
        (work / "pictures").mkdir(parents=True, exist_ok=True)
        (work / KEPT_JPEG).mkdir(parents=True, exist_ok=True)
    ids = {}
    for stem in made.get("pictures") or []:
        data = vm_studio.read_bytes(source, f"pictures/{stem}.jpg")
        Image.open(io.BytesIO(data)).convert("RGB").save(work / "pictures" / f"{stem}.png")
        (work / KEPT_JPEG / f"{stem}.jpg").write_bytes(data)
        ids[stem] = {"jpg": _sha1(data), "png": _sha1((work / "pictures" / f"{stem}.png").read_bytes())}
        # the picture's card as the earlier run's eyes wrote it, so a film continued keeps its maps exactly (job b6b,
        # 11 December 2026: the eyes, run again, grew L4's "Thylakoid membrane" where b2's had SAM's clean cut)
        try:
            card = vm_studio.read_bytes(source, f"cards/{stem}.json")
            (work / KEPT_CARDS).mkdir(exist_ok=True)
            (work / KEPT_CARDS / f"{stem}.json").write_bytes(card)
        except Exception:                                # a picture that came from the shelf has no card there
            pass
    if ids:
        (work / IDS).write_text(json.dumps(ids, indent=1), encoding="utf-8")
    done = [s for s in made.get("done") or [] if s in RESUMABLE]
    if "review" in done and not (work / "review.md").exists():
        done.remove("review")                            # a review is taken back only with its notes
    if "plan" in done and not (work / "film.json").exists():
        raise SystemExit("resume_from: the plan is marked done but its film.json is missing")
    return done


def _alag(a, b) -> bool:
    """Whether two pictures differ anywhere by more than what a JPEG adds: block by block, for what has changed may be as small as a pump's handle."""
    from PIL import ImageChops, ImageStat
    d = ImageChops.difference(a.convert("L").resize((320, 180)), b.convert("L").resize((320, 180)))
    return max(ImageStat.Stat(d.crop((x, y, x + 20, y + 20))).mean[0] for y in range(0, 180, 20) for x in range(0, 320, 20)) > 9


def naye_chitra(work: Path, source: str) -> dict:
    """A film that goes on from an earlier run keeps its plan and its pictures; what its heading has had drawn since then (a state drawn anew, a picture half-way between two states) takes the place of what it had, and the maps say what belongs to it. {"naye": [the
    pictures]}, or {} when the heading has nothing newer. Without this the third film of 11.10.4 b would have played the old tyre beside a new picture of its pump (rehearsal of 2 January 2027)."""
    import io
    import vm_studio
    from PIL import Image
    from bie.brain import chitra_haalat, chitra_suchi
    suchi, laid = vm_studio.maybe_json(source, "chitra.json"), vm_studio.maybe_json(source, "chitra-maps.json")
    read = lambda name: json.loads((work / name).read_text(encoding="utf-8")) if (work / name).exists() else None
    shots, needs, drawn, shadow = read("shots.json"), read("needs.json"), read("pictures.json"), read("chhaya.json") or {}
    if not suchi or not laid or not shots or not needs or not drawn:
        return {}
    got = chitra_suchi.film_ke(suchi, laid, [x for x in shots if x.get("by") not in ("cards", KHEL_KA)], needs, shadow.get("duniya") or [], read("zinda.json") or [], str(shadow.get("film") or ""))
    mine, naye, pehli = {p.get("id"): p for p in drawn.get("pictures") or []}, [], set()
    for p in got["pictures"]:
        if p["id"] not in mine or not mine[p["id"]].get("haalat") or not p.get("haalat"):      # another picture stands there in this film, or one that has no states
            continue
        for k, name in [*((k, chitra_haalat.naam(p["id"], k)) for k in p["haalat"]), *((None, h) for h in p.get("raah") or [])]:
            try:
                new = Image.open(io.BytesIO(vm_studio.read_bytes(source, f"chitra/{p['id'] if k == 1 else name}.jpg"))).convert("RGB")
            except Exception:                            # not to be had: what the film has stays
                continue
            have = work / "pictures" / f"{name}.png"
            if have.exists() and not _alag(new, Image.open(have)):
                continue
            new.save(have)
            (work / KEPT_JPEG / f"{name}.jpg").unlink(missing_ok=True)
            naye.append(name)
            pehli |= {p["id"]} if k == 1 else set()
        mine[p["id"]].update({k: p[k] for k in ("haalat", "raah") if p.get(k)})
    if not naye:
        return {}
    flips = read("flips.json") or {}
    jaaye = {key: way for key, way in got["flips"].items() if len(way) > 1 and len((flips.get("lines") or {}).get(key) or []) < 2 and all((work / "pictures" / x).exists() for x in way)}      # on a line on which the thing only stood, the heading now knows from what state it came to be so
    if jaaye:
        (work / "flips.json").write_text(json.dumps({**flips, "lines": {**(flips.get("lines") or {}), **jaaye}}, ensure_ascii=False, indent=1), encoding="utf-8")
    (work / "pictures.json").write_text(json.dumps(drawn, ensure_ascii=False, indent=1), encoding="utf-8")
    from bie.brain.chhaya_film import norm
    for name in ("maps.json", "maps-ai.json"):
        maps = read(name)
        for world, w in ((maps or {}).get("worlds") or {}).items():
            new = next((m for k, m in got["worlds"].items() if norm(k) == norm(world)), None)
            pid = str((new or {}).get("picture") or "").rsplit("-", 1)[0]
            if not new or not any(x == pid or x.startswith(f"{pid}-") for x in naye):
                continue
            if pid in pehli:                             # the first picture is another: all that was known of the old one goes with it
                maps["worlds"][world] = new
            else:
                w.update({k: new[k] for k in ("haalat_at", "haalat_naam", "haalat_raah", "haalat_ghul", "haalat_baar") if k in new})
        if maps:
            (work / name).write_text(json.dumps(maps, ensure_ascii=False, indent=1), encoding="utf-8")
    return {"naye": naye, **({"jaaye": sorted(jaaye)} if jaaye else {})}


def dusri_lines(work: Path, question: dict, mine: dict) -> dict:
    """A run gone on from whose film had other lines than the script has now, when this run has a form of its own for them (11.6 part c: a script of 30 lines became 32, and the form of the 30 was laid over them, so that from line 10
    on every line showed what belongs to another; rehearsal of 31 December 2026). {"number": {an old line's number: its new one}, "was": how many there were, "bina": the shots whose place has no picture there}; {} when the lines are the
    same. The pictures that the old film's shots had go to the new shots of the same places (pictures.json)."""
    import vm_claude_tags
    read = lambda name: json.loads((work / name).read_text(encoding="utf-8")) if (work / name).exists() else {}
    old = [str(s.get("roman") or "") for shot in read("film.json").get("shots") or [] for s in shot.get("sentences") or []]
    now = [str(x.get("roman") or "") for x in question.get("teacher_lines") or []]
    if not old or old == now or "shots.json" not in mine:
        return {}
    pics, was = read("pictures.json"), read("shots.json") or []
    at = {str(s.get("world")): (pics.get("shots") or {}).get(s.get("id")) for s in was if (pics.get("shots") or {}).get(s.get("id"))}
    shots = json.loads(mine["shots.json"].decode("utf-8"))
    if pics:
        pics["shots"] = {s["id"]: at[str(s.get("world"))] for s in shots if str(s.get("world")) in at}
        (work / "pictures.json").write_text(json.dumps(pics, ensure_ascii=False, indent=1), encoding="utf-8")
    known = {str(s.get("world")) for s in was}
    return {"number": vm_claude_tags.naye_ank(old, now)[0], "was": len(old), "bina": [s["id"] for s in shots if str(s.get("world")) not in known]}


def apni_duniya(work: Path, mine: dict) -> bool:
    """A run gone on from keeps its plan and its pictures, and gets the worlds that code draws as code draws them now: what was mended since then (11.7.2 b, 31 December 2026: a name over the wrong molecule) would else come back with the old
    run's dhaara.json. Only where every shot has the lines, the place and the world's own number that it had there; else the old one stays, and with it what its pictures were asked for."""
    if "dhaara.json" not in mine or "shots.json" not in mine or not (work / "dhaara.json").exists() or not (work / "shots.json").exists():
        return False
    old, new = json.loads((work / "dhaara.json").read_text(encoding="utf-8")), json.loads(mine["dhaara.json"].decode("utf-8"))
    kram = lambda rows: [(s.get("id"), s.get("world"), s.get("lines")) for s in rows or []]
    khel = lambda d: {name: (s.get("id"), sorted(s.get("lines") or {})) for name, s in (d.get("shots") or {}).items()}
    if kram(json.loads((work / "shots.json").read_text(encoding="utf-8"))) != kram(json.loads(mine["shots.json"].decode("utf-8"))) or khel(old) != khel(new) or old == new:
        return False
    (work / "dhaara.json").write_bytes(mine["dhaara.json"])
    return True


def mook_dekho(name: str, sheets: Path, work: Path, lines: list, baithak) -> dict:
    """The film looked at by one who hears nothing and has not read its lines (``bie/brain/mook.py``): what he saw and asked goes to ``work/<name>.json``, the few words of it come back. He sits in a folder of his own, where nothing but the sheets lies, and may open nothing else.
    It is a look and no gate: whatever goes wrong with it, the film stands."""
    import tempfile
    from bie.brain import mook
    with tempfile.TemporaryDirectory(prefix="mook-", dir=str(work.parent)) as tmp:
        ghar = Path(tmp)
        try:
            mine = [Path(shutil.copy(p, ghar / p.name)) for p in sorted(sheets.glob("patra-*.jpg"))]
            if not mine:
                return {"error": "no sheets"}
            bahar = [ROOT, work]
            sitting = baithak(f"{name}: dekhna", mook.dekho(mine, len(lines), ghar), "", ghar, bahar, "low")
            dekha = mook.padho(ghar / "mook.json")
            if not isinstance(dekha, dict):
                return {"error": "he wrote nothing that can be read"}
            baithak(f"{name}: milana", mook.milao(lines, ghar), sitting, ghar, bahar, "low")
            got = mook.parkho(dekha, mook.padho(ghar / "mook-milaan.json"), len(lines))
            (work / f"{name}.json").write_text(json.dumps(got, ensure_ascii=False, indent=1), encoding="utf-8")
            return mook.saar(got)
        except (Exception, SystemExit) as exc:           # the plan's limit too
            return {"error": f"{type(exc).__name__}: {str(exc)[:200]}"}


def teen_ki_rai(pehla: dict, sheets: Path, work: Path, lines: list, baithak) -> dict:
    """The finished film counted by three who hear nothing and do not know of each other: a line is understood when two of them say so. ``pehla``: the first one's look at this very film. One film had got 33 of 41 from one of them on one night and 22 from another the
    next (11.10.4 b, 2 January 2027): one look is no measure. They take the seats in which the film before this one was looked at again. {"samjhe", "kul", "na_samjhe", "har_ek": how many each understood}; with fewer than three, what there is is counted and said."""
    from bie.brain import mook
    looks = [pehla]
    for k in (2, 3):
        said = mook_dekho(f"mook-{k}", sheets, work, lines, baithak)
        if not said.get("error"):
            looks.append(json.loads((work / f"mook-{k}.json").read_text(encoding="utf-8")))
    got = mook.bahumat(looks, len(lines))
    (work / "mook-teen.json").write_text(json.dumps(got, ensure_ascii=False, indent=1), encoding="utf-8")
    return {k: got[k] for k in ("samjhe", "kul", "na_samjhe", "har_ek")}


def phir_dikhao(work: Path, shadow: dict, question: dict, film: dict, baithak, dobara) -> dict:
    """The lines whose picture told nothing, or something else, to one who hears nothing (``mook_dekho``), shown anew by the maker in the fixed form and looked at once more by the same eyes (``bie/brain/sudhaar.py``). ``dobara(name)``: the film written and built again and
    looked at (the silent look's file it gave, or {}). What came of it, in few words; whatever goes wrong here, the film stands as it was."""
    from bie.brain import chhaya_film, sudhaar
    read = lambda name: json.loads((work / name).read_text(encoding="utf-8")) if (work / name).exists() else {}
    dekha, maps, karo = read("mook.json"), read("maps.json"), read("karo.json")
    asked, lines = sudhaar.kaun(dekha, film), question.get("teacher_lines") or []
    if not asked:
        return {}
    pictures = {p.name for p in (work / "pictures").glob("*.*")}
    states = sudhaar.haalaten(maps, pictures)
    picture = lambda name: next((str(p) for p in ((work / "pictures" / "ruled" / f"{name}.jpg"), (work / "pictures" / f"{name}.png"), (work / "pictures" / f"{name}.jpg")) if p.exists()), "")
    fixed = chhaya_film.apply_fixes(shadow, read("fixes.json"))[0] if (work / "fixes.json").exists() else shadow
    before = {name: (work / name).read_bytes() for name in ("karo.json", "flips.json") if (work / name).exists()}
    out: dict = {"maange": asked}

    def pehle_jaisa() -> None:
        for name in ("karo.json", "flips.json"):
            (work / name).write_bytes(before[name]) if name in before else (work / name).unlink(missing_ok=True)
    try:
        sitting = baithak("sudhaar", sudhaar.chitthi(asked, dekha, film, fixed, maps, states, read("english.json"), read("pal.json"), picture, work, (read("flips.json") or {}).get("lines")), "", work, [ROOT], "high")
        form, bure = read("sudhaar.json"), []
        for again in (False, True):
            bure = sudhaar.galti(form, asked, maps, fixed, lines, states)
            if not bure or again:
                break
            baithak("sudhaar: again", sudhaar.PHIR_SE.format(work=work, kitne=len(bure), galti="\n".join(f"- {x}" for x in bure[:40])), sitting, work, [ROOT], "high")
            form = read("sudhaar.json")
        new, mine = sudhaar.likho(form if isinstance(form, dict) else {}, bure, asked, karo)
        out.update(likhi=mine, galti=bure[:20], nahi=(form or {}).get("nahi") or {})
        if not mine:
            return out
        (work / "karo.json").write_text(json.dumps(new, ensure_ascii=False, indent=1), encoding="utf-8")
        baad = dobara("sudhaar")
        if not baad:                                     # built, and nobody could look at it: what nobody has seen is not put in the place of what was seen
            pehle_jaisa()
            dobara("")
            return dict(out, wapas="no one could look at it again: the film stands as it was")
        got = sudhaar.tulna(dekha, baad, mine, len(lines))
        out.update(got)
        if got["wapas"]:
            flips = before.get("flips.json")
            pehle_jaisa() if flips is None else (work / "flips.json").write_bytes(flips)
            (work / "karo.json").write_text(json.dumps(sudhaar.wapas(new, karo, got["wapas"]), ensure_ascii=False, indent=1), encoding="utf-8")
            dobara("")
    except (Exception, SystemExit) as exc:               # the plan's limit too
        out["error"] = f"{type(exc).__name__}: {str(exc)[:200]}"
        if "baad" not in out:
            pehle_jaisa()
            dobara("")
    return out


PARDA = "parda-kosh.json"          # {a text as the form has it: as it is read on the screen} (bie/brain/parda_bhasha.py)


def parda_ghar(work: Path, source: str) -> None:
    """What is read on the screen, in English (NIYAM TG-214), as the heading was told it once for all its films (``shabd.json``, "parda"): laid where the build finds it."""
    import vm_studio
    have = json.loads((work / PARDA).read_text(encoding="utf-8")) if (work / PARDA).exists() else {}
    (work / PARDA).write_text(json.dumps({**((vm_studio.maybe_json(source, "shabd.json") or {}).get("parda") or {} if source else {}), **have}, ensure_ascii=False, indent=1), encoding="utf-8")


def parda(work: Path, question: dict, built: dict, baithak) -> dict:
    """What the built page still has in the form's words (``built["parda"]["bina"]``) asked of the writer in one message, and put into the page as it stands: nothing is built again. Nothing that goes wrong here stops a film: a text without its English is read as
    the form has it, and the summary says which."""
    from bie.brain import parda_bhasha
    left, page = list((built.get("parda") or {}).get("bina") or []), Path(str(built.get("page") or ""))
    out, sitting, kosh = {"badle": (built.get("parda") or {}).get("badle", 0), "asked": len(left), "calls": 0}, "", json.loads((work / PARDA).read_text(encoding="utf-8"))
    if not left or not page.is_file():
        return out
    try:
        task = parda_bhasha.poochho(left, str((question.get("heading") or {}).get("title") or ""), work)
        while task and out["calls"] < 2:
            (work / "parda.json").unlink(missing_ok=True) if not out["calls"] else None
            sitting = baithak("parda", task, sitting, effort="low")
            out["calls"] += 1
            got, bad = parda_bhasha.parkho(json.loads((work / "parda.json").read_text(encoding="utf-8")), left)
            kosh.update(got)
            task = parda_bhasha.PHIR.format(work=work, problems="\n".join(f"- {b}" for b in bad[:60])) if bad else ""
    except (Exception, SystemExit) as exc:
        out["error"] = f"{type(exc).__name__}: {str(exc)[:200]}"
    (work / PARDA).write_text(json.dumps(kosh, ensure_ascii=False, indent=1), encoding="utf-8")
    html, said = parda_bhasha.page_par(page.read_text(encoding="utf-8"), kosh)
    page.write_text(html, encoding="utf-8")
    return {**out, "badle": out["badle"] + said["badle"], **({"bina": said["bina"][:40]} if said["bina"] else {})}


def not_ready(tools: dict) -> list:
    """What the build needs and this machine lacks, found before Claude starts (cf1: the hands are checked before the
    brain is spent)."""
    out = []
    if tools.get("error"):
        out.append(tools["error"])
    for name in ("opencv", "browser"):
        if str(tools.get(name) or "missing").startswith("missing"):
            out.append(f"{name}: {tools.get(name) or 'missing'}")
    return out


FREE_PLANS = ("free",)      # ChatGPT plans whose Codex has no image model


def cannot_draw(client) -> list:
    """Why Codex cannot draw this film's pictures now, asked before Claude plans (job w5-film-126f, 20 December 2026: the
    plan took 12 minutes and 8.7 M tokens, then every picture failed with "model not supported with this ChatGPT account,
    plan type 'free'"). Empty when it can draw, and when the machine has no Codex or its plan cannot be read: the
    drawing then says why, as before."""
    login = client.login_status()
    mode = str(login.get("mode") or "")
    if not login.get("logged_in"):
        return [] if mode.startswith("codex not runnable") else [f"Codex is not signed in on this machine ({mode[:80]})"]
    usage = client.plan_usage()
    plans = {str(v).lower() for k, v in (usage or {}).items() if str(k).endswith("planType")}
    if plans and plans <= set(FREE_PLANS):
        return [f"Codex is signed in with a {'/'.join(sorted(plans))} ChatGPT plan, which has no image model; sign in "
                "again with the paid plan (sudo bie-setup)"]
    return []


def golden_of(film_id: str) -> str:
    """The golden film folder name for a film id ("h11-6-3a" -> "11.6.3a"), when one exists."""
    name = film_id[1:].replace("-", ".") if film_id.startswith("h") else film_id
    return name if (NAMUNA / name).is_dir() else ""


def held(film_id: str) -> list:
    """The repository paths a maker of this film may not read: its golden film, the files that describe it, and the
    golden's own chhaya (``bie/brain/namuna_tags``, read from the golden film line by line: it would tell a maker of
    the same film what the golden shows)."""
    name = golden_of(film_id)
    if not name:
        return []
    folder = NAMUNA / name
    paths = [folder]
    hold = folder / "HOLD.json"
    if hold.exists():
        paths += [ROOT / p for p in json.loads(hold.read_text(encoding="utf-8")).get("paths") or []]
    tags = ROOT / "bie" / "brain" / "namuna_tags" / f"{name}.json"
    if tags.exists():
        paths.append(tags)
    return paths


CHHAYA_FIELDS = ("n", "kaam", "shape", "duniya", "cheezein", "kriya", "shabd", "raasta", "badlaav", "hisaab", "dekhna",
                 "naya")


REWORDED_FROM = 0.8            # measured on Physics 2.2: its seven films, reworded, 0.94 and more; two of its films, 0.28 at most


def chhaya_for(source: str, film_id: str, n_lines: int, said: list | None = None) -> dict:
    """The film's chhaya from a stage ``tags`` run (``tags-<film>.json``, or ``tags.json`` of a one-film run): every
    line's answers, and only the worlds and things those lines use (the heading's kosh holds every film's). Refused
    when it is not this film's or its lines are not the script's lines one by one (Navin, 6 December 2026: the chhaya
    is the engines' blueprint, so the film maker should not guess what it already says). ``said``: the film's lines as the
    script says them now; a chhaya made before they were reworded is carried over to them (naye_shabd.carry), and
    "carried" names what changed."""
    import vm_studio
    from bie.brain import naye_shabd, sawaal
    try:
        tags = vm_studio.read_json(source, f"tags-{film_id}.json")
    except Exception:
        tags = vm_studio.read_json(source, "tags.json")
    if not isinstance(tags, dict) or tags.get("schema") != sawaal.SCHEMA:
        raise SystemExit(f"chhaya: no {sawaal.SCHEMA} for {film_id} there")
    if tags.get("film") and tags["film"] != film_id:
        raise SystemExit(f"chhaya: it is the chhaya of {tags['film']}, not of {film_id}")
    lines = [line for line in tags.get("lines") or [] if isinstance(line, dict)]
    carried = {}
    if said and lines and all(line.get("says") for line in lines) and [line["says"] for line in lines] != list(said):
        like = naye_shabd.likeness([line["says"] for line in lines], list(said))
        if like < REWORDED_FROM:
            raise SystemExit(f"chhaya: its lines are not the script's {n_lines} lines in order, nor these reworded "
                             f"(likeness {like:.2f})")
        lines, changed, number = naye_shabd.carry(lines, list(said))
        carried = {"carried": {"lines": changed, "number": number}}
    if [line.get("n") for line in lines] != list(range(1, n_lines + 1)):
        raise SystemExit(f"chhaya: its lines are not the script's {n_lines} lines in order")
    worlds = {line.get("duniya") for line in lines}
    things = {name for line in lines for name in line.get("cheezein") or []}
    # what a line's hisaab breaks or joins, though the line does not name it (CoA, CO2): the film draws it too
    from bie.brain import molecule_hisaab
    for line in lines:
        for change in molecule_hisaab.changes(line):
            for side in ("pehle", "baad"):
                things |= {str(name) for name in molecule_hisaab.counts((change or {}).get(side)
                                                                        if isinstance(change, dict) else None)}
    return {"schema": sawaal.SCHEMA, "film": film_id, "heading": tags.get("heading") or "",
            "duniya": [w for w in tags.get("duniya") or [] if isinstance(w, dict) and w.get("naam") in worlds],
            "vastu_kosh": [t for t in tags.get("vastu_kosh") or [] if isinstance(t, dict) and t.get("naam") in things],
            "lines": [{k: line[k] for k in CHHAYA_FIELDS if k in line} for line in lines],
            **({"gati_aur": tags["gati_aur"]} if tags.get("gati_aur") else {}), **carried}


def planned_cuts(source: str, film_id: str, script: dict) -> tuple:
    """({section: the first point of each film}, the film's chhaya lines as they were) from the chhaya's own run, so that a
    heading reworded after its films were planned keeps its parts (NIYAM S-21: 2.2's 266 sentences became 269 and the even
    cut moved four of its seven films). ({}, []) when that run does not hold every film of the heading."""
    import vm_studio
    from bie.brain import naye_shabd, studio_script
    try:
        ids = [str(x) for x in vm_studio.read_json(source, "SUMMARY.json").get("films") or []]
        for part in script.get("parts") or []:
            section = part.get("section") or ""
            mine = [i for i in ids if re.fullmatch(re.escape(studio_script.film_id(section)) + "[a-z]?", i)]
            if film_id not in mine:
                continue
            if mine != [studio_script.film_id(section)] and [i[-1] for i in mine] != list("abcdefghijklmnopqrstuvwxyz"[:len(mine)]):
                continue                                 # a run that made one part of a heading (h11-6c alone) knows nothing of where the others are cut (job bi6-f: the heading became one film, and part c was not found)
            films = [vm_studio.read_json(source, f"tags-{i}.json").get("lines") or [] for i in mine]
            points = [(str(p.get("id")), studio_script.sentences(p)) for p in part.get("points") or []
                      if studio_script.sentences(p)]
            starts = naye_shabd.cuts(points, [[str(x.get("says") or "") for x in rows] for rows in films])
            return ({section: starts} if starts else {}), films[mine.index(film_id)]
    except Exception:                                    # no such run beside this one: the script's own even cut
        pass
    return {}, []


def command(task: str, work: Path, *, binary: str, python: str, env: dict, session: str = "", hold=()) -> list:
    """The Claude Code call for one step: the script stage's tools with film_check in place of the script check, and the
    held paths refused besides the machine's secrets."""
    import vm_claude
    refused = vm_claude.refused(env)
    for path in hold:
        refused += [f"Read(/{path}/**)", f"Read(/{path})"]
    # stream-json: the step's turns come back with its result as a turn log (no words), to see where a film's share goes
    cmd = [binary, "-p", task, "--model", vm_claude.MODEL, "--effort", vm_claude.EFFORT,
           "--output-format", "stream-json", "--verbose", "--permission-mode", "dontAsk", "--add-dir", str(work),
           "--allowedTools", f"Read(/{ROOT}/**)", f"Read(/{work}/**)", "Glob", "Grep", f"Write(/{work}/**)",
           f"Edit(/{work}/**)", f"Bash({python} tools/film_check.py *)",
           "--disallowedTools", *refused]
    if session:
        cmd += ["--resume", session]
    return cmd


def ensure_tools(python: str, run=subprocess.run) -> dict:
    """The film tools in the parts environment (it already holds torch for FILM and the cutters): OpenCV for the jump
    check and the face finder, Playwright and its Chromium for playing the film; installed once (a marker beside the
    python). Each failure is reported, never hidden: the film is then built without what is missing."""
    import vm_studio
    report = {"python": python}
    if not python:
        return {**report, "error": "no parts environment on this machine (a voice job makes it)"}
    marker = vm_studio.env_root(python) / ".bie-film-extras"
    want = json.dumps(list(FILM_EXTRAS))
    try:
        marked = marker.exists() and marker.read_text(encoding="utf-8") == want
    except OSError:
        marked = False
    if not marked:
        try:
            run([python, "-m", "pip", "install", "-q", *FILM_EXTRAS], check=True, timeout=1800, capture_output=True)
            run([python, "-m", "playwright", "install", "chromium"], check=True, timeout=1800, capture_output=True)
            report["installed"] = True
        except Exception as exc:
            report["install_error"] = f"{type(exc).__name__}: {str(exc)[:200]}"
        else:
            try:
                marker.write_text(want, encoding="utf-8")
            except OSError as exc:
                report["marker_error"] = f"{type(exc).__name__}: {str(exc)[:200]}"
    report["parts_extras"] = vm_studio.ensure_parts_extras(python, run=lambda cmd, **kw: run(cmd, capture_output=True, **kw))
    report["three"] = ensure_three(vm_studio.env_root(python).parent / "film-tools", run)
    from bie.brain import film_almaari                 # formulas in films (the film cupboard, 3 December 2026)
    report["mathjax"] = film_almaari.ensure_mathjax(vm_studio.env_root(python).parent / "film-tools", run)
    for name, code in (("opencv", "import cv2; print(cv2.__version__)"),
                       ("torch", "import torch; print(torch.__version__)"),
                       ("browser", "from playwright.sync_api import sync_playwright as s; p=s().start(); "
                                   "b=p.chromium.launch(); b.close(); p.stop(); print('ok')")):
        try:
            done = run([python, "-c", code], capture_output=True, text=True, timeout=300)
            report[name] = (done.stdout or "").strip()[-60:] if done.returncode == 0 else \
                "missing: " + (done.stderr or "").strip().splitlines()[-1][-160:] if (done.stderr or "").strip() else "missing"
        except Exception as exc:
            report[name] = f"missing: {type(exc).__name__}"
    return report


THREE = "0.186.1"           # three.js, MIT, the version tools/film_3d.py and bie/brain/scene3d.html were made with


def ensure_three(folder: Path, run=subprocess.run) -> str:
    """three.js for 3D scenes (``visual.scene3d``) in ``folder``/node_modules/three, installed once with npm: its folder,
    or "missing: ..." (the planner is then told to plan no 3D scene)."""
    package = folder / "node_modules" / "three" / "package.json"

    def version():
        try:
            return json.loads(package.read_text(encoding="utf-8")).get("version")
        except (OSError, ValueError):
            return None
    if version() != THREE:
        try:
            folder.mkdir(parents=True, exist_ok=True)
            run(["npm", "install", "--prefix", str(folder), "--no-audit", "--no-fund", "--save-exact", f"three@{THREE}"],
                check=True, timeout=900, capture_output=True)
        except Exception as exc:
            return f"missing: {type(exc).__name__}: {str(exc)[:120]}"
    return str(package.parent) if version() == THREE else "missing: three.js not installed"


def lines_md(question: dict) -> str:
    return "\n".join(f"{n}. {x.get('roman')}" for n, x in enumerate(question.get("teacher_lines") or [], 1)) + "\n"


# Navin, 8 December 2026, on 11.6.3b (3 of 10): "tasveere bhi khilona jaisi lagi". Its pictures of proteins, organelles
# and membranes were asked "photoreal structural-biology" as the skill says, but with "glossy", "studio light" and "clean
# clear forms", which an image model reads as a product render. BIE's code now asks every science picture for a matte,
# natural look before Codex draws it; an analogy or story model (a dam, a bucket, a lab bench) keeps its model look.
NOT_TOY = (" Matte, natural biological textures: soft, slightly irregular, faintly translucent surfaces, as in a "
           "scientific illustration in a university biology textbook; gentle natural light with soft shadows and a little "
           "depth; never glossy, plastic, waxy or toy-like, never a 3D product render or a museum model.")
GLOSS = ((r"(?i)\bglossy but restrained\b", "matte"), (r"(?i)\b(glossy|shiny)\b", "matte"),
         (r"(?i)\bclean clear (forms|shapes)\b", r"true natural \1"), (r"(?i)\bsimple clear shapes\b", "true natural shapes"),
         (r"(?i)\bstudio light\b", "natural light"), (r"(?i)\b(plain )?(soft )?(light-grey )?studio background\b", "soft plain background"))
ANALOGY = re.compile(r"(?i)\b(museum|diorama|bucket|balti|dam|baandh|reservoir|kitchen|room|bench|scientists?|people|person|"
                     r"woman|man|hall|stage|slope|football|ball)\b")


def science_look(prompt: str) -> str:
    """A science picture's prompt asked for a matte, natural look (``NOT_TOY``), its glossy and studio words changed; an
    analogy's, a story's or a photo's prompt as it is."""
    import film_check
    text = str(prompt or "")
    if not film_check.MOLECULAR.search(text) or ANALOGY.search(text):
        return text
    for pattern, new in GLOSS:
        text = re.sub(pattern, new, text)
    return text if NOT_TOY.strip() in text else text.rstrip() + NOT_TOY


def draw(pictures: list, folder: Path, *, client=None, image_run=None) -> dict:
    """Each picture drawn by Codex (``vm_image.run``) into ``folder``; grids split into their four frames. Returns the
    files made {picture id: [file names]} and the pictures that failed."""
    import grid_split
    if not pictures:                                     # a film whose every shot is code's asks for none
        folder.mkdir(parents=True, exist_ok=True)
        return {"made": {}, "failed": []}
    folder.mkdir(parents=True, exist_ok=True)
    from bie.brain import manch
    kept = {p["id"]: manch.rakha(p["id"], p["prompt"]) for p in pictures if not p.get("grid")}      # a road, a car, a ball that is drawn already is not drawn again
    made_before = {}
    for pid, path in kept.items():
        if path:
            from PIL import Image
            Image.open(path).convert("RGB").save(folder / f"{pid}.png")
            made_before[pid] = [f"{pid}.png"]
    pictures = [p for p in pictures if p["id"] not in made_before]
    if not pictures:
        return {"made": made_before, "failed": [], "kept": sorted(made_before)}
    if image_run is None:
        import vm_image
        image_run = vm_image.run
    scratch = folder.parent / "drawn"
    prompts = {"schema": "bie.image-prompts/1", "version": time.strftime("%Y-%m-%d"),
               "prompts": [{"id": p["id"], "prompt": science_look(p["prompt"])} for p in pictures]}
    summary = image_run(prompts, scratch, client=client) if client is not None else image_run(prompts, scratch)
    made, failed = {}, []
    for p in pictures:
        found = sorted((scratch / "images").glob(p["id"] + ".*"))
        if not found:
            failed.append(p["id"])
            continue
        if p.get("grid"):
            made[p["id"]] = [f.name for f in grid_split.split(found[0], folder, stem=p["id"])]
        else:
            target = folder / (p["id"] + ".png")
            from PIL import Image
            Image.open(found[0]).convert("RGB").save(target)
            made[p["id"]] = [target.name]
    return {"made": {**made_before, **made}, "failed": failed, "status": (summary or {}).get("status"), **({"kept": sorted(made_before)} if made_before else {})}


def colour_key(pictures: dict, work: Path, course: str) -> tuple:
    """(pictures, report): the pictures file with each colour word that fights the book's colour key (bie/brain/
    rang_kunji.py, register R14; job b1: the chhaya's vastu_kosh had the thylakoid membrane "gulabi", the golden film
    and every 11.6.3 film draw it deep teal) swapped for the key's colour, written back to pictures.json when it
    changed; and the chhaya's entries that fight the key, for BIE's writer."""
    from bie.brain import rang_kunji
    book = rang_kunji.book_of(course)
    report = {"book": book, "fixed": [], "kosh": []}
    key = rang_kunji.book_key(book) if book else {}
    if not key:
        return pictures, report
    for p in pictures.get("pictures") or []:
        new, changes = rang_kunji.fix_prompt(str(p.get("prompt") or ""), key)
        if changes:
            p["prompt"] = new
            report["fixed"] += [dict(c, picture=p.get("id")) for c in changes]
    if report["fixed"]:
        (work / "pictures.json").write_text(json.dumps(pictures, ensure_ascii=False, indent=1), encoding="utf-8")
    chhaya = work / "chhaya.json"
    if chhaya.exists():
        try:
            kosh = json.loads(chhaya.read_text(encoding="utf-8")).get("vastu_kosh")
        except (OSError, ValueError):
            kosh = None
        report["kosh"] = rang_kunji.check_kosh(kosh or [], key)
    return pictures, report


def room(made: dict, folder: Path) -> dict:
    """{file name: [sides]} for each drawn picture of one thing on a plain ground that leaves too little ground at a
    side (bie/brain/film_frame.short_room): the camera cannot lean in on it without cutting it, so the light points
    instead; a picture whose lines need a closer look is drawn again smaller."""
    from bie.brain import film_frame
    out = {}
    for files in made.values():
        for name in files:
            try:
                sides = film_frame.short_room(film_frame.content_box((folder / name).read_bytes()))
            except OSError:
                continue
            if sides:
                out[name] = sides
    return out


def measure(made: dict, folder: Path, measure_pair=None, python: str = "") -> dict:
    """Every neighbouring pair of a grid's frames: the whole-frame jump and the face jump (in the parts environment when
    this one has no OpenCV, as on the studio machine)."""
    if measure_pair is None:
        import importlib.util
        import film_tween
        if importlib.util.find_spec("cv2") is not None or not python:
            measure_pair = lambda a, b: {"jump": film_tween.jump(a, b), "face": film_tween.face_jump(a, b)}
        else:
            import film_build
            pairs = {f"{Path(a).name}|{Path(b).name}": [] for files in made.values() for a, b in zip(files, files[1:])}
            listed = folder / "pairs.json"
            listed.write_text(json.dumps(pairs), encoding="utf-8")
            try:
                _, report = film_build.measured(listed, folder, (), python)
            except Exception as exc:
                report = {}
                measure_pair = lambda a, b, exc=exc: {"error": type(exc).__name__}
            else:
                measure_pair = lambda a, b: {k: v for k, v in report.get(f"{Path(a).stem}|{Path(b).stem}", {}).items()
                                             if k in ("jump", "face")}
    out = {}
    for pid, files in made.items():
        for a, b in zip(files, files[1:]):
            try:
                out[f"{Path(a).stem}|{Path(b).stem}"] = measure_pair(folder / a, folder / b)
            except Exception as exc:                     # a machine without OpenCV: the build measures again
                out[f"{Path(a).stem}|{Path(b).stem}"] = {"error": f"{type(exc).__name__}"}
    return out


def flip_names(flips: dict, folder: Path) -> dict:
    """A flip-book's frames as the files they are: a frame written without its extension ("lab50-1" for lab50-1.png)
    is the drawn picture of that name, and a frame with no picture is left out (job cf5, 7 December 2026: every frame
    written without ".png", every in-between pair failed and the build stopped)."""
    lines = {}
    for key, frames in (flips.get("lines") or {}).items():
        kept = []
        for name in frames or []:
            name = str(name)
            found = next((n for n in (name, name + ".png", name + ".jpg") if (folder / n).is_file()), "")
            if found:
                kept.append(found)
        if kept:
            lines[key] = kept
    return dict(flips, lines=lines)


def _file_sign(path: Path) -> str:
    """A picture's identity for the pair store: its bytes' hash (a redrawn picture is a new pair)."""
    import hashlib
    try:
        return hashlib.sha1(Path(path).read_bytes()).hexdigest()[:16]
    except OSError:
        return "missing"


def duniya_gayab(was: dict | None, chains: dict | None) -> str:
    """The living world that the film this one goes on from was told on, when no run that this job names holds it now; "" when it is there, or there was
    none. Then nothing is made and nothing spent: job bi10-d (1 January 2027) made 33 minutes of film without its pictures."""
    shots = (was or {}).get("shots") or {}
    return ("the world of the film it goes on from, " + ", ".join(shots) + ",") if shots and not (chains or {}).get("shots") else ""


def khaali_film(built: dict, work: Path) -> str:
    """Why this is no film to look at without sound, nor to make an MP4 of: a quarter of its shots, and two at least, have no picture. "" when it is one.
    Job bi10-d (1 January 2027) asked a silent viewer about an empty stage and made an MP4 of it for 26 minutes."""
    try:
        shots = len(json.loads((work / "film.json").read_text(encoding="utf-8")).get("shots") or [])
    except (OSError, ValueError, AttributeError):
        shots = 0
    gone = len(built.get("missing") or [])
    return f"{gone} of {shots} shots have no picture: no silent look and no MP4 were made" if gone >= max(2, 0.25 * shots) else ""


def frozen(watched: dict) -> bool:
    """A look whose page did not move: on most of its lines the screen stood still almost the whole line (a film made to
    stand still is rarer than a look that failed: the second looks of jobs cf5s and cf5t stood still on 43 and 39 of 48
    lines while their MP4s moved; the same page looked at again elsewhere stood still on 1). The screen's stillness is
    a line's "still" seconds; "moving" counts only moving things and is 0 on a line that moves none."""
    lines = [l for l in watched.get("lines") or [] if isinstance(l, dict)]
    stood = [l for l in lines if float(l.get("still") or 0) >= 0.8 * max(0.5, float(l.get("end") or 0) - float(l.get("start") or 0))]
    return len(lines) >= 5 and len(stood) >= 0.6 * len(lines)


def look_film(look_once, folder: Path) -> tuple[dict, Path]:
    """Look at the film once with ``look_once(folder) -> look.json``; once more when that look hung or its page froze.

    A look that hangs past ``LOOK_TIMEOUT`` is the look failing, not the film (job k12: 120 minutes on the VM, the same
    page looked at again elsewhere in 2.9), so it is looked at once more in a fresh folder; a second hang reaches the
    caller (the film is built but not looked at). A frozen look (``frozen``) is looked at once more as before; if that
    one froze too, its still-screen checks are left out. Returns the look kept and the folder its frames are in."""
    try:
        watched = look_once(folder)
    except subprocess.TimeoutExpired:
        folder = folder.with_name(folder.name + "-again")
        watched = dict(look_once(folder), hung_once=True)
    if frozen(watched):
        # the page stood still on the look's clock from its first line: the look failed, not the film (job cf5s: 44
        # "still" lines from line 1, while its MP4 moved); look once more, and that time every animation frame is played,
        # as the MP4's are (the caller's look knows it by the folder's name): two looks of the same kind stood still
        # alike in job bi9-d, whose MP4 moved
        again_folder = folder.with_name(folder.name + "-again")
        again = look_once(again_folder)
        if not frozen(again):
            return again, again_folder
        watched = dict(watched, frozen=True, problems=[
            p for p in watched.get("problems") or [] if "stays still" not in p and "moved on only" not in p] + [
            "the look's page did not move on its clock (twice): the still-screen checks are not counted; the frames "
            "are not to be trusted for motion"])
    return watched, folder


def aage(out: Path, known: dict, a: str, b: str) -> None:
    """What the change from the one picture to the other has told of where things stand, for the next step (``beech.aage_likho``)."""
    told = out / f"{Path(a).stem}__{Path(b).stem}~b.json"
    if known and told.exists():
        from bie.brain import beech
        beech.aage_likho(known, Path(a).stem, Path(b).stem, json.loads(told.read_text(encoding="utf-8")))


def tween_pairs(flips: dict, folder: Path, out: Path, python: str, run=subprocess.run) -> Path:
    """FILM's in-between frames for every pair the flip-books play (in the parts environment), listed in tween.json."""
    pairs, kaise = [], {}
    for kind in ("ghar", "toot"):                    # the lines on which one thing becomes another, and those on which something breaks: only there the new ways are taken (bie/brain/do_ghar.py, tukde.py); a leaf that curls was torn by them (the rehearsal of 2 January 2027, 23:11)
        for key in flips.get(kind) or []:
            way = (flips.get("lines") or {}).get(key) or []
            kaise.update({p: kind for a, b in zip(way, way[1:]) for p in ((a, b), (b, a))})
    for frames in (flips.get("lines") or {}).values():
        for a, b in zip(frames, frames[1:]):
            if (a, b) not in pairs and (b, a) not in pairs and a != b:
                pairs.append((a, b))
    made = {}
    # a pair drawn in an earlier round is not drawn again while its two pictures and its trust are the same (job cf5s:
    # the second round redrew all 23 frames' pairs, 8.2 of the run's 61.9 minutes, with flip-books the review never
    # touched)
    store = out / "pairs-done.json"
    try:
        done_before = json.loads(store.read_text(encoding="utf-8")) if store.exists() else {}
    except ValueError:
        done_before = {}
    trusted, maps = set(flips.get("trust") or []), out.parent / "maps.json"
    known, raah = json.loads(maps.read_text(encoding="utf-8")) if maps.exists() and kaise else {}, out / "maps-raah.json"      # the maps with what stands where in the pictures half-way, at which nobody has looked
    raah.unlink(missing_ok=True)
    if known:
        from bie.brain import aankh
        out.mkdir(parents=True, exist_ok=True)
        mine = {a.rsplit(".", 1)[0] for p in kaise for a in p}
        known["worlds"] = {k: w for k, w in (known.get("worlds") or {}).items() if {str(w.get("picture") or ""), *map(str, w.get("haalat_at") or {})} & mine}
        aankh.raah_dekho(known, folder)
    for a, b in pairs:
        key = f"{folder / a}|{folder / b}"
        sign = "|".join([_file_sign(folder / a), _file_sign(folder / b), str(TWEEN_FRAMES), "khud 1", *([kaise[(a, b)]] if (a, b) in kaise else []), _file_sign(maps) if maps.exists() else "",
                         str(f"{Path(a).stem}|{Path(b).stem}" in trusted)])
        earlier = done_before.get(key) or {}
        if earlier.get("sign") == sign and all(Path(f).exists() for f in earlier.get("files") or []):
            made[key] = earlier.get("files") or []
            aage(out, known, a, b)
            continue
        if (a, b) in kaise:
            raah.write_text(json.dumps({**known, "kaise": kaise[(a, b)]}), encoding="utf-8")
        try:
            done = run([python, str(ROOT / "tools" / "film_tween.py"), str(out), str(TWEEN_FRAMES), str(folder / a),
                        str(folder / b), *(["--trust", ",".join(flips.get("trust") or [])] if flips.get("trust") else []),
                        *(["--maps", str(raah if (a, b) in kaise else maps)] if maps.exists() else [])],
                       capture_output=True, text=True, check=True, timeout=3600)
            made.update(json.loads(done.stdout.strip().splitlines()[-1]))
            aage(out, known, a, b)
            done_before[key] = {"sign": sign, "files": made.get(key) or []}
        except Exception:                                # a pair that cannot be drawn between plays as a cut
            made[key] = []
    out.mkdir(parents=True, exist_ok=True)
    store.write_text(json.dumps(done_before), encoding="utf-8")
    for x in (flips.get("phool") or {}).values():      # a full thing that is pressed from inside (bie/brain/hote_hue.py)
        full, empty = folder / f"{x[0]}.png", folder / f"{x[1]}.png"
        try:
            if not list(out.glob(f"{x[0]}~p-*.webp")):
                run([python, str(ROOT / "tools" / "film_tween.py"), "--phool", str(out), str(full), str(empty), *(["--maps", str(maps)] if maps.exists() else [])], capture_output=True, text=True, check=True, timeout=600)
        except Exception:                                # the wall stands still then
            pass
    target = out.parent / "tween.json"
    target.write_text(json.dumps(made), encoding="utf-8")
    return target


def spec_of(work: Path, film: dict, pictures: dict, flips: dict, *, python: str, question_file: Path, three: str = "",
            mathjax: str = "") -> Path:
    """The build spec for ``tools/film_build.py`` from the maker's files."""
    names = {}
    for p in pictures.get("pictures") or []:
        if p.get("grid"):
            for k in (1, 2, 3, 4):
                names[f"{p['id']}-{k}"] = f"pictures/{p['id']}-{k}.png"
        names.update({f"{p['id']}-{k}": f"pictures/{p['id']}-{k}.png" for k in p.get("haalat") or []})
        names.update({half: f"pictures/{half}.png" for half in p.get("raah") or []})
        names[p["id"]] = f"pictures/{p['id']}-1.png" if p.get("grid") or p.get("haalat") else f"pictures/{p['id']}.png"
    shots = pictures.get("shots") or {}
    spec = {"film": "film.json", "question": question_file.name, "chapter": "chapter.txt",
            "subject": (json.loads(question_file.read_text(encoding="utf-8")).get("course") or ""),
            "pictures": {sid: names[name] for sid, name in shots.items() if name in names},
            "placed": "placed.json" if (work / "placed.json").exists() else "", "cache": "cache", "python": python,
            "tweens": ["tween.json"] if (work / "tween.json").exists() else [], "trust": flips.get("trust") or [],
            "flips": {k: [f"pictures/{f}" for f in v] for k, v in (flips.get("lines") or {}).items()}, "flip_par": flips.get("par") or {}, **({"phool": flips["phool"]} if flips.get("phool") else {}),
            "english": "english.json" if (work / "english.json").exists() else "", "parda": PARDA if (work / PARDA).exists() else "", "out": "built", "page": "film.html",
            "states": {sid: [names[n] for n in ns if n in names] for sid, ns in (pictures.get("states") or {}).items()
                       if isinstance(ns, list) and all(n in names for n in ns)},
            "depth": [sid for sid in pictures.get("depth") or [] if sid in shots]}
    if (work / "manch.json").exists():                   # the manch's pictures by id (bie/brain/manch.py)
        from bie.brain import manch
        spec["manch_pictures"] = {p["id"]: f"pictures/{p['id']}.png"
                                  for p in manch.pictures(json.loads((work / "manch.json").read_text(encoding="utf-8")))}
    if (work / "karo.json").exists():                    # the places behind the measuring lines, from the same plates (bie/brain/zameen.py)
        from bie.brain import zameen
        need = zameen.chahiye((json.loads((work / "karo.json").read_text(encoding="utf-8")).get("duniya") or {}).values())
        if need:
            spec["manch_pictures"] = {**{i: f"pictures/{i}.png" for i in need}, **spec.get("manch_pictures", {})}
    chhoti = {f.stem: f"pictures/{f.name}" for f in sorted((work / "pictures").glob("dabba-*.webp"))}      # the small pictures in the boxes of a board (bie/brain/dabbe_chitra.py)
    if chhoti:
        spec["manch_pictures"] = {**spec.get("manch_pictures", {}), **chhoti}
    if (work / "dhaara.json").exists():                  # a chain's shot stands on its game's own picture
        from bie.brain import dhaara_shot
        for sid, name in dhaara_shot.shot_pictures(film, json.loads((work / "dhaara.json").read_text(encoding="utf-8"))).items():
            spec["pictures"][sid] = f"pictures/{name}.png"
    if three and not three.startswith("missing"):
        spec["three"] = three
    if mathjax and not mathjax.startswith("missing"):
        spec["mathjax"] = mathjax
    target = work / "spec.json"
    target.write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
    return target


def chain_lines(source: str, shadow: dict, question: dict, work: Path, course: str = "") -> tuple:
    """(the chhaya with the lines of each chain of this run that has its game moved to that game's own world, what the summary says of it). ``source``: the chhaya's run,
    one of the stage ``tasveer`` when its chains are played on pictures of their own. The plan goes to ``work/dhaara.json``, the games' pictures to ``work/pictures``. ``course``: the book, whose earlier headings' worlds may be gone
    back into (bie/brain/duniya_almaari.py)."""
    import vm_studio
    from bie.brain import dhaara_shot, duniya_almaari
    plan = dhaara_shot.lao(lambda name: vm_studio.read_json(source, name), lambda name: vm_studio.read_bytes(source, name, 20 * 1024 * 1024))
    plan["khel"] += duniya_almaari.lao(course, (plan.get("soch") or {}).get("heading"), source, vm_studio.read_json, lambda base, name: vm_studio.read_bytes(base, name, 20 * 1024 * 1024)) if plan.get("soch") else []
    before = [k for k in plan["khel"] if k.get("pehle") and k.get("world") and k.get("tasveer")]
    shadow = dhaara_shot.on_stage(shadow, plan, question.get("teacher_lines") or [])
    plan["khel"] = duniya_almaari.liye_gaye(plan)
    if before and plan["shots"]:                     # the notes' questions go on into them, whether a line of the film stands there or not (notes_page)
        (work / "pehle").mkdir(parents=True, exist_ok=True)
        for k in before:
            (work / "pehle" / f"{k['id']}.png").write_bytes(k["tasveer"])
        (work / "pehle.json").write_text(json.dumps({"h": plan["soch"].get("heading"), "khel": [{"id": k["id"], "h": k["pehle"], "parchi": k["parchi"], "world": k["world"]} for k in before]}, ensure_ascii=False), encoding="utf-8")
    (work / "zinda.json").write_text(json.dumps(duniya_almaari.zinda(plan["khel"]), ensure_ascii=False), encoding="utf-8")      # the heading's living worlds, those of which no shot stands in this film too (heading_pictures)
    if plan.get("pal"):
        (work / "pal.json").write_text(json.dumps(plan["pal"], ensure_ascii=False), encoding="utf-8")
    if plan["shots"]:
        (work / "pictures").mkdir(parents=True, exist_ok=True)
        for name, data in dhaara_shot.pictures(plan).items():
            (work / "pictures" / f"{name}.png").write_bytes(data)
        (work / "dhaara.json").write_text(dhaara_shot.likho(plan), encoding="utf-8")
    if not plan["khel"]:
        return shadow, ({"nahi": plan["nahi"]} if plan["nahi"] else {})
    return shadow, {"shots": {k: len(v["lines"]) for k, v in plan["shots"].items()}, "unseen": len(plan["baaki"]), **({"nahi": plan["nahi"]} if plan["nahi"] else {})}


def chitra_shot(work: Path, film: dict, drawn: dict) -> dict:
    """The pictures of a film continued (``resume_from``), by the worlds they were drawn for and not by the numbers its shots had then. Code writes the form again, and a shot more or less moves every number after it: in the rehearsal of
    31 December 2026 the roller coaster was S3 in the run it came from and S2 now, and stood there without its picture. Writes pictures.json and shots.json with today's numbers; returns the pictures."""
    from bie.brain import chhaya_film
    was = json.loads((work / "shots.json").read_text(encoding="utf-8")) if (work / "shots.json").exists() else []
    world = {str(x.get("id")): chhaya_film.norm(x.get("world")) for x in was if isinstance(x, dict)}
    got = drawn.get("shots") if isinstance(drawn.get("shots"), dict) else {}
    now = {str(s["id"]): chhaya_film.norm(s.get("place")) for s in film["shots"]}
    if not got or not world or all(world.get(sid) == now.get(sid) for sid in got):
        return drawn
    of = {sid: next((n for n in (sid, *now) if now.get(n) == world.get(sid)), "") for sid in got}      # its old number where that is still its world's
    keys = lambda row: {of.get(k, k): v for k, v in row.items() if of.get(k, k) in now}
    drawn = {**drawn, "shots": keys(got), **({"states": keys(drawn["states"])} if isinstance(drawn.get("states"), dict) else {}),
             **({"depth": [of.get(k, k) for k in drawn["depth"] if of.get(k, k) in now]} if isinstance(drawn.get("depth"), list) else {})}
    by, n, rows = {chhaya_film.norm(x.get("world")): x for x in was if isinstance(x, dict)}, 0, []
    for s in film["shots"]:
        k = len(s.get("sentences") or [])
        rows.append({"id": s["id"], "world": s.get("place") or "", "same_as": (s.get("visual") or {}).get("same_as") or "", "lines": list(range(n + 1, n + k + 1)),
                     **{x: v for x, v in (by.get(chhaya_film.norm(s.get("place"))) or {}).items() if x == "by"}})
        n += k
    (work / "pictures.json").write_text(json.dumps(drawn, ensure_ascii=False, indent=1), encoding="utf-8")
    (work / "shots.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    return drawn


def code_form(work: Path, shadow: dict, question: dict, passed: dict | None = None, again=()) -> dict:
    """Padav 4: film.json written by BIE's code (``chhaya_film.write``) from the chhaya and the maker's maps, with the
    narrator's Devanagari from voices.json; placed.json from the maps' parts that act; the report keeps the gaps and
    BIE's checks on the form. ``passed``: the form of a film Navin passed with notes, continued (``chhaya_film.keep_shots``:
    its shots kept as they were, but those in ``again``)."""
    from bie.brain import chhaya_film, tasveer_karo
    import film_check
    maps = json.loads((work / "maps.json").read_text(encoding="utf-8")) if (work / "maps.json").exists() else {"worlds": {}}
    voices = json.loads((work / "voices.json").read_text(encoding="utf-8")) if (work / "voices.json").exists() else {}
    lines = [{"roman": str(x.get("roman") or ""), "voice": str(voices.get(str(x.get("roman") or "")) or "")}
             for x in question.get("teacher_lines") or []]
    flips = ghar_ke_flips(work, json.loads((work / "flips.json").read_text(encoding="utf-8")) if (work / "flips.json").exists() else {})
    drawn = json.loads((work / "pictures.json").read_text(encoding="utf-8")) if (work / "pictures.json").exists() else {}
    maps = chhaya_film.clean_part_ids(maps)          # part ids the film may carry (job k13: "atp-sir")
    fixed = []
    if (work / "fixes.json").exists():               # the plan's corrections of the chhaya's lines (job b1's plan.md)
        try:
            shadow, fixed = chhaya_film.apply_fixes(shadow, json.loads((work / "fixes.json").read_text(encoding="utf-8")))
        except ValueError as exc:
            fixed = [f"fixes.json not read: {exc}"]
    shadow = chhaya_film.close_ups(shadow, maps)     # a close-up the maps did not draw: its lines back in their world
    if (work / "karo.json").exists():                # the maker's fixed form (karo): those lines are done as written
        form_ = json.loads((work / "karo.json").read_text(encoding="utf-8"))
        karo, maps = form_.get("lines") or {}, tasveer_karo.jodo_jagah(maps, form_.get("jagah"))
        if form_.get("se_pal"):                      # a film whose painted lines code has written from the form's moments: what no one knows by sight bears its name (NIYAM TG-243)
            from bie.brain import chhupa, pal_karo
            karo = chhupa.form_mein(pal_karo.naam_do(karo, shadow, maps, [str(x.get("roman") or "") for x in lines]), shadow, chhupa.padho(work))
            from bie.brain import hote_hue           # what happens is seen happening, in the place of its signs (NIYAM TG-248)
            karo = hote_hue.form_mein(karo, shadow, maps, [str(x.get("roman") or "") for x in lines])
        shadow = dict(shadow, lines=[dict(r, karo=karo[str(r.get("n"))]) if isinstance(karo.get(str(r.get("n"))), list)
                                     and not str(r.get("duniya") or "").startswith(chhaya_film.APNI) else r
                                     for r in shadow.get("lines") or []])
    film, report = chhaya_film.write(shadow, maps, lines, title=str((question.get("heading") or {}).get("title") or ""),
                                     look=str(maps.get("look") or ""), flips=flips if isinstance(flips, dict) else {},
                                     states=drawn.get("states") if isinstance(drawn.get("states"), dict) else {})
    if report.get("haalat"):                         # the drawn states that the form asks for, on its lines (bie/brain/tasveer_karo.py)
        picture = {chhaya_film.norm(k): str(v.get("picture") or "") for k, v in (maps.get("worlds") or {}).items()}
        flips = tasveer_karo.haalatein(film, report["haalat"], flips, {s["id"]: picture.get(chhaya_film.norm(s.get("place")), "") for s in film["shots"]}, set(karo))
        (work / "flips.json").write_text(json.dumps(flips, ensure_ascii=False, indent=1), encoding="utf-8")
    if isinstance(flips, dict) and isinstance(flips.get("lines"), dict):      # a picture that changes on a line changes on the word that says so
        flips = tasveer_karo.shabd_par(film, flips, shadow.get("lines") or [])
        (work / "flips.json").write_text(json.dumps(flips, ensure_ascii=False, indent=1), encoding="utf-8")
    if report.get("phool") and isinstance(flips, dict):
        keys, n = {}, 0
        for shot in film["shots"]:
            for k, _ in enumerate(shot.get("sentences") or []):
                n += 1
                keys[n] = f"{shot['id']}|{k}"
        full = lambda key: str(((flips.get("lines") or {}).get(key) or [""])[-1]).rsplit("/", 1)[-1].rsplit(".", 1)[0]
        flips = dict(flips, phool={keys[int(i)]: [full(keys[int(i)]), *v] for i, v in report["phool"].items() if int(i) in keys and full(keys[int(i)])})
        (work / "flips.json").write_text(json.dumps(flips, ensure_ascii=False, indent=1), encoding="utf-8")
    if isinstance(flips, dict) and flips.get("lines"):      # what cannot be laid from one state on the other goes by the picture half-way
        from bie.brain import chitra_haalat
        by_half = chitra_haalat.raah_se(flips, maps)
        if by_half != flips:
            flips = by_half
            (work / "flips.json").write_text(json.dumps(flips, ensure_ascii=False, indent=1), encoding="utf-8")
    if isinstance(flips, dict) and flips.get("lines"):      # what breaks and falls, by the words of its line (bie/brain/tukde.py)
        from bie.brain import do_ghar
        there = [(f"{s['id']}|{k}", x) for s in film["shots"] for k, x in enumerate(s.get("sentences") or []) if len(flips["lines"].get(f"{s['id']}|{k}") or []) > 1]
        more = {"toot": [key for key, x in there if do_ghar.toota(str(x.get("roman") or ""))], "ghar": [key for key, x in there if any(h.get("kya") == "ghar" for h in x.get("hote") or []) and not do_ghar.toota(str(x.get("roman") or ""))]}
        if any(more[k] != (flips.get(k) or []) for k in more):
            flips = {**{k: v for k, v in flips.items() if k not in more}, **{k: v for k, v in more.items() if v}}
            (work / "flips.json").write_text(json.dumps(flips, ensure_ascii=False, indent=1), encoding="utf-8")
    if (work / "manch.json").exists():               # the scenes' shots on the photo-look manch (bie/brain/manch.py)
        from bie.brain import manch
        staged = json.loads((work / "manch.json").read_text(encoding="utf-8"))
        if fixed:                                    # the planner's fixes reach the manch's cards too (job ph18d)
            staged = manch.reread(staged, shadow)
        film = manch.apply(film, staged)
        report["manch"] = [s["id"] for s in film["shots"] if (s.get("visual") or {}).get("type") == "manch"]
        report["gaps"] = manch.off_stage_gaps(report.get("gaps"), shadow)   # the manch shows its own lines
    if (work / "dhaara.json").exists():              # the chains' shots on their games' own worlds (bie/brain/dhaara_shot.py)
        from bie.brain import dhaara_shot, manch
        chains = json.loads((work / "dhaara.json").read_text(encoding="utf-8"))
        film = dhaara_shot.apply(film, chains)
        report["dhaara"] = {"shots": list(dhaara_shot.shot_pictures(film, chains)), "baaki": chains.get("baaki") or []}
        from bie.brain import takhta                 # what the form has written on a board in the picture is written there, stop by stop
        if likha := takhta.likho(film, chains, maps, shadow):
            report["takhta"] = likha
        report["gaps"] = manch.off_stage_gaps(report.get("gaps"), shadow)
    from bie.brain import patri                      # a car on its rails runs by the law of energy, and is not slid along a line (30 December 2026)
    run = patri.apply(film, maps, lambda w: next((p for p in (work / "pictures" / f"{w.get('picture')}{end}" for end in (".png", ".jpg", ".jpeg", ".webp")) if p.exists()), None))
    if run:
        report["patri"] = run
    if (work / "pal.json").exists():                 # what goes from place to place on a painted picture goes there, coin by coin, on its word (bie/brain/khep.py)
        from bie.brain import khep
        if went := khep.apply(film, maps, shadow, json.loads((work / "pal.json").read_text(encoding="utf-8"))):
            report["khep"] = went
    # which of the question's points each shot covers: the script points its lines come from (rule: every point is
    # covered by a shot; job b1 covered none, as code never said)
    points = question.get("points") or []
    by_line = {str(x.get("roman") or "").strip(): str(x.get("point") or "") for x in question.get("teacher_lines") or []}
    for shot in film["shots"]:
        said = {by_line.get(str(x.get("roman") or "").strip()) for x in shot.get("sentences") or []} - {"", None}
        shot["covers"] = [k for k, pt in enumerate(points) if said & set(pt.get("taught_by") or [])]
    prompts = {str(p.get("id")): str(p.get("prompt") or "") for p in drawn.get("pictures") or []}
    worlds = {chhaya_film.norm(k): v for k, v in (maps.get("worlds") or {}).items()}
    for shot in film["shots"]:
        # the shot's prompt is the one its picture was drawn from (a grid's frame "lab-2" from the grid "lab"), so BIE's
        # prompt checks read what is on the screen (job cf5: code's own chhaya prompt was checked, not the drawn one)
        picture = str((worlds.get(chhaya_film.norm(shot["place"])) or {}).get("picture") or "")
        said = prompts.get(picture) or prompts.get(re.sub(r"-\d+$", "", picture))
        if said:
            shot["visual"]["image_prompt"] = said
    from bie.brain import naqsha                     # a diagram's names stand in its own boxes (rule N5)
    naqsha.write_names(film["shots"], lambda shot: worlds.get(chhaya_film.norm(shot["place"])))
    from bie.brain import pehchaan                   # what the film shows, by the ids the game and the notes use too
    film["cheezein"] = pehchaan.of_film(shadow)
    from bie.brain import saancha                    # each line's why-how chain from the heading's model, for a tap and the tutor
    from bie.brain.saancha import kadi
    model = saancha.for_heading(shadow.get("heading") or "")
    if model:
        film["kadi"] = kadi.film_ki_kadiyan(model, [str(s.get("roman") or "") for shot in film["shots"] for s in shot.get("sentences") or []])
    kept = None
    if passed is not None:                           # a passed film continued: only the shots its notes name change
        film, kept = chhaya_film.keep_shots(passed, film, again)
    (work / "film.json").write_text(json.dumps(film, ensure_ascii=False, indent=1), encoding="utf-8")
    drawn = chitra_shot(work, film, drawn)
    placed = {}
    for shot in film["shots"]:
        world = {chhaya_film.norm(k): v for k, v in (maps.get("worlds") or {}).items()}.get(chhaya_film.norm(shot["place"]))
        acting = {p["id"] for p in shot["visual"].get("parts") or []}
        for part in list((world or {}).get("parts") or []) + list((world or {}).get("hidden") or []):
            if part.get("id") in acting and part.get("box"):
                where = {k: part[k] for k in ("inside", "outside", "box", "disc") if part.get(k)}
                placed.setdefault(shot["id"], {"parts": {}})["parts"][part["id"]] = where
    if placed:
        (work / "placed.json").write_text(json.dumps(placed, ensure_ascii=False, indent=1), encoding="utf-8")
    checked = film_check.check(film, question,
                               json.loads((work / "pictures.json").read_text(encoding="utf-8"))
                               if (work / "pictures.json").exists() else None, folder=work)
    # settled science on the picture (bie.brain.sach, 17 December 2026): electrons back along their chain, H⁺ through the
    # membrane with no ATP synthase, a name far from the thing it names
    from bie.brain import sach
    checked["science"] = list(checked.get("science") or []) + sach.picture(film, maps)
    checked["science"] += saancha.film_jaanch(shadow)             # each line's hisaab against the heading's one model
    from bie.brain.saancha import banavat            # each picture against what its things are made of (28 December 2026)
    if (work / "banavat.json").exists():
        held_to = banavat.film(maps, json.loads((work / "banavat.json").read_text(encoding="utf-8")).get("banavat") or [],
                               [w.get("naam") for w in shadow.get("duniya") or [] if str(w.get("misaal_ka_mel") or "").strip()])
        checked["banavat"] = [banavat.kahiye(x) for x in held_to["shak"]]
        report["banavat"] = held_to
    from bie.brain import bola_dikha                 # a side, a colour or a word to read the voice and the picture disagree on
    checked["bola"] = bola_dikha.faults(film, maps, shadow)
    report["raftaar"] = bola_dikha.raftaar(film)
    from bie.brain import raah                       # beside the faults, how many roads nothing could be told about: silence is not "all is well"
    report["raah"] = {k: v for k, v in raah.dekho(film, maps).items() if k != "galti"}
    report = dict(report, missing_voices=sum(1 for l in lines if not l["voice"]),
                  checks={k: v for k, v in checked.items() if isinstance(v, list) and v})
    if fixed:
        report["fixes"] = fixed
    if kept is not None:
        report["kept"] = kept
    # the chhaya's own exam (bie/brain/sawaal_banao.py, 9 December 2026): what each line's chhaya asks, checked on the
    # form against the eyes' areas, for every heading with no questions written by hand; sawaal.json is published
    try:
        from bie.brain import sawaal_banao
        exam = sawaal_banao.judge(film, maps, shadow)
        (work / "sawaal.json").write_text(json.dumps(exam, ensure_ascii=False, indent=1), encoding="utf-8")
        report["sawaal"] = {"asked": exam["asked"], "passed": exam["passed"], "failed": exam["failed"],
                            "unchecked": len(exam["unchecked"])}
    except Exception as exc:                          # the exam never stops a film; its failure is reported
        report["sawaal"] = {"error": f"{type(exc).__name__}: {str(exc)[:200]}"}
    (work / "form-report.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    return report


def lay_cards(work: Path, python: str, run=subprocess.run) -> dict:
    """Padav 5, kadam 3: the almaari's picture cards laid on this run's maps by BIE's eyes (``bie.brain.aankh lay``, in
    the parts environment, which has OpenCV): a picture already on the shelf brings its card and is not asked about
    again; a new picture gets the eyes' faces and clear places and a card for the shelf (published in ``cards/``). When
    the eyes cannot run, the place step's own maps stay and the summary says why."""
    try:
        import vm_studio
        # the eyes read SAM from the parts' own model cache, as the parts worker does (job k15: no SAM, every area grown)
        done = run([python or sys.executable, "-B", "-m", "bie.brain.aankh", "lay", str(work)], cwd=str(ROOT),
                   capture_output=True, text=True, timeout=1800, env=vm_studio.parts_env())
    except Exception as exc:
        return {"error": f"{type(exc).__name__}: {str(exc)[:200]}"}
    if getattr(done, "returncode", 1) != 0 or not (work / "eyes.json").exists():
        said = (getattr(done, "stderr", "") or "").strip().splitlines()
        return {"error": (said[-1] if said else "the eyes wrote nothing")[-200:]}
    report = json.loads((work / "eyes.json").read_text(encoding="utf-8"))
    return {"from_almaari": len(report.get("almaari") or []), "new_cards": len(report.get("new") or []),
            "filled": report.get("filled") or [], "missing": report.get("missing") or [],
            "faces_by_eyes": bool(report.get("faces_by_eyes")), "sam": bool(report.get("sam"))}


def chhupao(work: Path, python: str, run=subprocess.run) -> dict:
    """The pictures without what the voice has not brought yet (``bie.brain.chhupa``, in the parts environment, which has OpenCV): {"hai": {name: the line on which it comes}, "baaki": {name: why it stays}}; a film is made without this step when it cannot run."""
    try:
        import vm_studio
        done = run([python or sys.executable, "-B", "-m", "bie.brain.chhupa", str(work)], cwd=str(ROOT), capture_output=True, text=True, timeout=900, env=vm_studio.parts_env())
        got = json.loads(done.stdout.strip().splitlines()[-1])
        return {"hai": {x["naam"]: x["line"] for x in got["hai"]}, "baaki": got["baaki"]}
    except Exception as exc:
        return {"error": f"{type(exc).__name__}: {str(exc)[:200]}"}


def pehli_tasveer(pictures: dict, sid: str, folder: Path) -> str:
    """The file of the picture on which a shot stands where no flip-book names one; ""."""
    name = (pictures.get("shots") or {}).get(sid) or ""
    name = Path(str(name.get("file") or name.get("picture") or "") if isinstance(name, dict) else str(name)).name
    return next((n for n in (name, f"{name}.png", f"{name}.jpg") if name and (folder / n).is_file()), "")


def lay_things(work: Path) -> dict:
    """The worlds the fixed form gives to cards (karo.json's "duniya", bie/brain/vastu.py) put in this run's maps: the
    ground made by code as their picture, every place known exactly, nothing for the eyes to find. A world on its drawn
    picture ("tasveer": "") keeps it and gets the things' places beside its own."""
    from bie.brain import chhaya_film, vastu
    try:
        given = json.loads((work / "karo.json").read_text(encoding="utf-8")).get("duniya") or {}
    except (OSError, ValueError, AttributeError):
        given = {}
    if not given:
        return {}
    maps = json.loads((work / "maps.json").read_text(encoding="utf-8")) if (work / "maps.json").exists() else {"worlds": {}}
    pictures = json.loads((work / "pictures.json").read_text(encoding="utf-8")) if (work / "pictures.json").exists() else {}
    shots = json.loads((work / "shots.json").read_text(encoding="utf-8")) if (work / "shots.json").exists() else []
    known = {chhaya_film.norm(k): k for k in maps.setdefault("worlds", {})}
    laid, refused = {}, []
    for name, spec in given.items():
        try:
            now = vastu.things(spec if isinstance(spec, dict) else {})
        except vastu.VastuError as exc:                 # a world that cannot be drawn keeps its drawn picture
            refused.append(f"{name}: {exc}")
            continue
        key = known.get(chhaya_film.norm(name), name)
        world = chhaya_film.things_world(maps["worlds"].get(key) or {}, spec, now)
        world.pop("vastu_now")
        if spec.get("tasveer"):
            pid = "vastu-" + (re.sub(r"[^a-z0-9]+", "-", key.lower()).strip("-")[:40] or "duniya")
            (work / "pictures").mkdir(parents=True, exist_ok=True)
            vastu.plate(str(spec["tasveer"])).save(work / "pictures" / f"{pid}.png")
            pictures["pictures"] = [p for p in pictures.get("pictures") or [] if p.get("id") != pid] + \
                [{"id": pid, "prompt": "", "grid": False, "by": "code"}]
            for shot in shots:
                if chhaya_film.norm(shot.get("place") or shot.get("world")) == chhaya_film.norm(key):
                    pictures.setdefault("shots", {})[str(shot.get("id"))] = pid
            world = {"type": "cutaway", "picture": pid, "at": world["at"], "areas": {}, "parts": [], "vastu": spec}
        maps["worlds"][key] = world
        laid[key] = len(now)
    (work / "maps.json").write_text(json.dumps(maps, ensure_ascii=False, indent=1), encoding="utf-8")
    (work / "pictures.json").write_text(json.dumps(pictures, ensure_ascii=False, indent=1), encoding="utf-8")
    return {"worlds": laid, **({"refused": refused} if refused else {})}


def notes_page(work: Path, out: Path, question: dict, film_id: str, source: str = "") -> dict:
    """The film's notes as a page of the Living Book (``kitab_panna.film_ka``), beside the film: from the film's own form, its own pictures and the boxes the form of its lines already holds. No AI is asked. Returns what the
    summary says of it; what stands in its way is said there and never stops the run."""
    import base64
    from bie.brain import dhaara_shot, kitab_panna
    try:
        film = json.loads((work / "film.json").read_text(encoding="utf-8"))
        plan = json.loads((work / "dhaara.json").read_text(encoding="utf-8")) if (work / "dhaara.json").exists() else {}
        form = plan.get("soch")
        if not form and source:
            import vm_studio
            form = vm_studio.read_json(source, "soch.json")
        drawn = json.loads((work / "pictures.json").read_text(encoding="utf-8")) if (work / "pictures.json").exists() else {}
        of = {**(drawn.get("shots") or {}), **dhaara_shot.shot_pictures(film, plan)}
        maps = json.loads((work / "maps.json").read_text(encoding="utf-8")) if (work / "maps.json").exists() else {}

        def uri(name: str) -> str:
            f = work / "pictures" / f"{name}.png"
            return "data:image/jpeg;base64," + base64.b64encode(_jpeg(f)).decode() if name and f.is_file() else ""

        def address(shot: dict) -> str:
            return uri(of.get(str(shot.get("id"))) or "")
        head = question.get("heading") or {}
        before = json.loads((work / "pehle.json").read_text(encoding="utf-8")) if (work / "pehle.json").exists() else {}
        shelf = [{**k, "tasveer": "data:image/jpeg;base64," + base64.b64encode(_jpeg(f)).decode()} for k in before.get("khel") or [] if (f := work / "pehle" / f"{k['id']}.png").is_file()]
        flips = json.loads((work / "flips.json").read_text(encoding="utf-8")) if (work / "flips.json").exists() else {}      # what the painted things become on which line
        code, kate = "", {}
        if any(shot.get("vastu") for shot in film.get("shots") or []):      # what code drew in the film it draws on the page too, with the same pictures of the places behind it
            import kachcha_film
            from bie.brain import zameen
            code, kate = kachcha_film.player_code(), zameen.hisse(film, {p.stem: p for kind in ("*.png", "dabba-*.webp") for p in (work / "pictures").glob(kind)})[0]
            zameen.bina(film, kate)
        html, said = kitab_panna.film_ka(film, form or {}, film_id, address, heading=" ".join(str(head.get(k) or "") for k in ("section", "title")).strip(), maps=maps, pehle=shelf, h=str(before.get("h") or ""), code=code, kate=kate,
                                         khadi={k: Path(str(v[-1])).stem for k, v in (flips.get("lines") or {}).items() if v}, khadi_ki=uri)
        (out / "panna.html").write_text(html, encoding="utf-8")
        return said
    except Exception as exc:
        return {"nahi": f"{type(exc).__name__}: {exc}"[:300]}


def tutor_parat(work: Path, out: Path, asli: str, film_id: str = "", source: str = "") -> dict:
    """What the tutor knows of this film (``bie/brain/tutor.py``, NIYAM TG-224): out/tutor.json. It is laid over the film's page when it is given to a learner (``python3 -m bie.brain.tutor film.html tutor.json out.html``); the film stays as it is, and is not stored twice. ``asli``: the notes' page as it was before it was put into English. No AI is asked; what stands in its way is said and stops nothing."""
    from bie.brain import panna_bhasha, tutor
    try:
        read = lambda name: json.loads((work / name).read_text(encoding="utf-8")) if (work / name).exists() else {}
        rows = [panna_bhasha.padho(x)["panna"]["rows"] for x in ((out / "panna.html").read_text(encoding="utf-8"), asli)]
        form = read("chhaya.json")
        lines = ((form.get("tags") or form).get("lines")) or []
        soch = read("dhaara.json").get("soch") or {}
        if not soch and source:
            import vm_studio
            soch = vm_studio.maybe_json(source, "soch.json") or {}
        shak = (((soch.get("films") or {}).get(film_id) or {}).get("shak") or {}).get("sawaal") or []
        data = tutor.banao(read("film.json"), read("maps.json"), {int(x["n"]): str(x.get("duniya") or "") for x in lines}, rows[0], asli=rows[1], kosh=read(PARDA), shak=shak)
        (out / "tutor.json").write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        return tutor.kitna(data)
    except Exception as exc:
        return {"nahi": f"{type(exc).__name__}: {exc}"[:300]}


def panna_parda(page: Path, work: Path, question: dict, baithak) -> dict:
    """The notes' page put into the screen's language (``bie/brain/panna_bhasha.py``, NIYAM TG-214): what the film's own list does not hold is asked of the writer in one message, and goes into the page as it stands. Nothing that goes wrong here stops a run: a text
    without its English is read as the form has it, and the summary says which."""
    from bie.brain import panna_bhasha
    html, out = page.read_text(encoding="utf-8"), {"asked": 0, "calls": 0}
    kosh = json.loads((work / PARDA).read_text(encoding="utf-8")) if (work / PARDA).exists() else {}
    left = [x for x in panna_bhasha.texts(panna_bhasha.padho(html)) if x not in kosh]
    try:
        head, sitting = question.get("heading") or {}, ""
        task = panna_bhasha.poochho(left, " ".join(str(head.get(k) or "") for k in ("section", "title")).strip(), work) if left else ""
        out["asked"] = len(left)
        while task and out["calls"] < 2:
            (work / "parda.json").unlink(missing_ok=True) if not out["calls"] else None
            sitting = baithak("parda: notes", task, sitting, effort="low")
            out["calls"] += 1
            got, bad = panna_bhasha.parkho(json.loads((work / "parda.json").read_text(encoding="utf-8")), left)
            kosh.update(got)
            task = panna_bhasha.PHIR.format(work=work, problems="\n".join(f"- {b}" for b in bad[:60])) if bad else ""
    except (Exception, SystemExit) as exc:
        out["error"] = f"{type(exc).__name__}: {str(exc)[:200]}"
    (work / PARDA).write_text(json.dumps(kosh, ensure_ascii=False, indent=1), encoding="utf-8")
    html, said = panna_bhasha.page_par(html, kosh)
    page.write_text(html, encoding="utf-8")
    return {**out, "badle": said["badle"], **({"bina": said["bina"][:40]} if said["bina"] else {})}


def frames_of(mp4: Path, watch: dict, folder: Path, run=subprocess.run) -> int:
    """Frames of every line from the film's MP4: one a second, two a second on lines that move; 640 px wide."""
    folder.mkdir(parents=True, exist_ok=True)
    count = 0
    for line in watch.get("lines") or []:
        start, end = float(line["start"]), float(line["end"])
        step = 0.5 if float(line.get("moving") or 0) > 40 else 1.0
        t = start + 0.3
        while t < end - 0.1:
            target = folder / f"{int(line['n']):02d}-{t:06.1f}.jpg"
            run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{t:.2f}", "-i", str(mp4), "-frames:v", "1",
                 "-vf", "scale=640:-1", str(target)], check=False, capture_output=True)
            count += target.exists()
            t += step
    return count


def ruler(work: Path) -> None:
    """Ruled copies of the drawn pictures for placing points (both brains); a failure only loses the copies."""
    import film_brain
    try:
        film_brain.rule(work / "pictures")
    except Exception:
        pass


def placing(work: Path, brain: str) -> list:
    """The pictures a brain without files looks at while placing (Claude reads the files itself)."""
    if brain == "claude":
        return []
    import film_brain
    pictures = json.loads((work / "pictures.json").read_text(encoding="utf-8"))
    return film_brain.ruled_images(work, pictures)


def run_film(args, *, run=subprocess.run, binary: str = "", client=None, image_run=None, build=None, watch=None,
             python: str | None = None, measure_pair=None, brain_client=None, look=None) -> dict:
    import vm_claude
    import vm_studio
    from bie.brain import studio_script
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    started = time.time()
    brain = getattr(args, "brain", "") or "claude"
    if brain not in BRAINS:
        raise SystemExit(f"brain: one of {', '.join(BRAINS)}")
    summary = {"schema": "bie.studio-run/1", "section": "studio", "stage": "film", "status": "failed",
               "maker": MAKER if brain == "claude" else CODEX_MAKER, "brain": brain,
               "model": f"{vm_claude.MODEL}, effort {vm_claude.EFFORT}", "cost": {"total_inr": 0.0}, "error": None,
               "steps": []}
    work = out / "work"
    done, usage = [], None
    try:
        base = args.chapter_map or args.from_run
        chapter = vm_studio.read_json(base, "chapter_map.json")
        naksha = vm_studio.maybe_json(base, "naksha.json")
        script = vm_studio.read_json(args.from_run, "script.json")
        cuts, planned = planned_cuts(str(getattr(args, "chhaya", "") or ""), args.videos, script) \
            if getattr(args, "chhaya", "") else ({}, [])
        films = studio_script.film_questions(script, chapter, naksha, wanted=[args.videos], cuts=cuts)["questions"]
        if len(films) != 1:
            raise SystemExit(f"videos: {args.videos!r} names {len(films)} films; one is needed")
        question = dict(films[0], course=args.course or "")
        if cuts and [x.get("says") for x in planned] != [x.get("roman") for x in question.get("teacher_lines") or []]:
            from bie.brain import naye_shabd             # reworded after its models were made: their line numbers still hold
            question["teacher_lines"] = [dict(x, **({"was": n} if n else {})) for x, n in
                                         zip(question["teacher_lines"], naye_shabd.was(question["teacher_lines"], planned))]
        items = chapter.get("items") or {}
        taught = [p.get("item_id") for p in question.get("points") or [] if p.get("item_id") in items] or \
            [i for i, item in items.items() if item.get("ncert_section") == (question.get("heading") or {}).get("section")
             and item.get("content")]
        work.mkdir(exist_ok=True)
        (work / "lines.md").write_text(lines_md(question), encoding="utf-8")
        (work / "question.json").write_text(json.dumps(question, ensure_ascii=False, indent=1), encoding="utf-8")
        (work / "book.md").write_text("\n\n".join(f"[{i}] {items[i].get('content', '')}" for i in taught), encoding="utf-8")
        (work / "chapter.txt").write_text(script.get("chapter_title") or (chapter.get("map") or {}).get("chapter_title", ""),
                                          encoding="utf-8")
        chhaya_from = str(getattr(args, "chhaya", "") or "")
        form, carried = str(getattr(args, "form", "") or ""), None
        by_cards: list = []                              # a fresh film's measuring worlds, drawn by BIE's cards
        coded: dict = {}                                 # the lines of those worlds that code wrote from the soch
        # a film gone on from has its measuring lines too: without them it came back with no scale, no board and no ball, its names on an empty ground (rehearsal of 2.4 g V2, 1 January 2027)
        purani = (vm_studio.maybe_json(args.resume_from, "karo.json") or {}) if getattr(args, "resume_from", "") and form == "code" else {}
        moved: dict = {}
        if form and (form != "code" or not chhaya_from or brain != "claude"):
            raise SystemExit("form: \"code\" only, for a film made from its chhaya with Claude as the maker")
        if chhaya_from:                                  # the film from its chhaya (a stage tags run): checked first
            shadow = chhaya_for(chhaya_from, args.videos, len(question.get("teacher_lines") or []),
                                [str(x.get("roman") or "") for x in question.get("teacher_lines") or []])
            carried = shadow.pop("carried", None)
            (work / "chhaya.json").write_text(json.dumps(shadow, ensure_ascii=False, indent=1), encoding="utf-8")
            if form == "code" and not carried and (not getattr(args, "resume_from", "") or purani):      # the measuring lines code wrote in that run (soch-karo.json)
                from bie.brain import soch_karo
                stored = vm_studio.maybe_json(chhaya_from, "soch-karo.json") or {}
                from vm_claude_tags import line_points
                coded = soch_karo.film_ka(soch_karo.aaj_ka(stored, vm_studio.maybe_json(chhaya_from, "soch.json"), vm_studio.maybe_json(chhaya_from, "chhaya.json"), args.videos,
                                                           getattr(args, "course", "") or "", line_points(question)), args.videos)
                chhoti = dabbon_ki_tasveer(work, chhaya_from, args.videos, coded)
                if chhoti:
                    summary["dabbe"] = chhoti
            summary["chhaya"] = {"from": chhaya_from, "lines": len(shadow["lines"]), "worlds": len(shadow["duniya"]),
                                 "things": len(shadow["vastu_kosh"])}
            if carried:
                summary["chhaya"]["carried"] = carried["lines"]
        if form == "code":                               # what code needs from the pictures, before they are planned
            from bie.brain import chhaya_film
            if chhaya_from:                              # a thin space's close-up world, in the chhaya the plan reads
                shadow = chhaya_film.close_ups(shadow)
                # the photo-look manch (bie/brain/manch.py; Navin, 25 December 2026): the lines a scene of the heading's
                # gati model covers go to that scene's own world, so code's shots follow the scenes and the movers go
                # where the model puts them; their pictures are the manch's (plate and movers), not the plan's
                from bie.brain import manch
                staged = manch.plan(question, script, getattr(args, "course", "") or "")
                if staged and coded:                     # what the film's own measured world shows in the same place, each thing on its word, is not given to a scene that only runs again
                    staged = manch.apni_jagah(staged, shadow, coded["karo"])
                if staged.get("scenes"):
                    shadow = manch.on_stage(shadow, staged)
                    (work / "manch.json").write_text(json.dumps(staged, ensure_ascii=False, indent=1), encoding="utf-8")
                if staged:
                    summary["manch"] = {"scenes": [{"naam": s["naam"], "lines": len(s["lines"])} for s in staged.get("scenes") or []],
                                        "waiting": [{"naam": s["naam"], "jagah": s["jagah"], "lines": len(s["lines"])}
                                                    for s in staged.get("waiting") or []]}
                # a chain of the heading that has its game: its lines are played on that game's own world, at the voice's pace (bie/brain/dhaara_shot.py)
                shadow, chains = chain_lines(chhaya_from, shadow, question, work, getattr(args, "course", "") or "")
                if chains:
                    summary["dhaara"] = chains
                gayab = duniya_gayab(vm_studio.maybe_json(args.resume_from, "dhaara.json") if getattr(args, "resume_from", "") else None, chains)
                if gayab:
                    raise SystemExit(f"{gayab} is not found from {chhaya_from}")
                if coded:                                # what those shots show, code's boards and lines do not: they are found again as those lines left them
                    from bie.brain import dhaara_shot, soch_karo
                    coded = soch_karo.bina(coded, [r["n"] for r in shadow["lines"] if str(r.get("duniya") or "").startswith((dhaara_shot.DUNIYA, manch.WORLD))], {str(r.get("duniya")) for r in shadow["lines"]},
                                           {int(r["n"]): str(r.get("duniya") or "") for r in shadow["lines"]}, [str(x.get("roman") or "") for x in question.get("teacher_lines") or []])
                (work / "chhaya.json").write_text(json.dumps(shadow, ensure_ascii=False, indent=1), encoding="utf-8")
            outline = chhaya_film.needs(shadow, [{"roman": str(x.get("roman") or "")}
                                                 for x in question.get("teacher_lines") or []])
            outline["worlds"] = {k: v for k, v in outline["worlds"].items() if not str(k).startswith(chhaya_film.APNI)}
            if form == "code" and (FRESH_CARDS or coded) and (not getattr(args, "resume_from", "") or coded):
                by_cards = [x for x in chhaya_film.measuring(shadow) if FRESH_CARDS or x in coded["karo"]["duniya"]]
                gone = {chhaya_film.norm(x) for x in by_cards}
                outline["worlds"] = {k: v for k, v in outline["worlds"].items() if chhaya_film.norm(k) not in gone}
                outline["shots"] = [dict(x, by="cards") if chhaya_film.norm(x.get("world")) in gone else x for x in outline["shots"]]
            from bie.brain import dhaara_shot
            outline["shots"] = [dict(x, by=KHEL_KA) if str(x.get("world") or "").startswith(dhaara_shot.DUNIYA) else x for x in outline["shots"]]
            (work / "shots.json").write_text(json.dumps(outline["shots"], ensure_ascii=False, indent=1), encoding="utf-8")
            (work / "needs.json").write_text(json.dumps(outline["worlds"], ensure_ascii=False, indent=1), encoding="utf-8")
            summary["form"] = {"by": "code", "shots": len(outline["shots"]), "worlds": len(outline["worlds"])}
        made_of: list = []
        if chhaya_from:                                  # what the film's things are made of: its heading's writer's, and BIE's own
            from bie.brain.saancha import banavat
            named = outline["worlds"] if form == "code" else {}      # a world whose places its writer did not list: the names it must hold
            made_of = banavat.mere(vm_studio.maybe_json(chhaya_from, "banavat.json"),
                                   [dict(w, jagahen=w.get("jagahen") or (named.get(w.get("naam")) or {}).get("names") or []) for w in shadow["duniya"]])
            if made_of:
                (work / "banavat.json").write_text(json.dumps({"schema": banavat.HEADING, "banavat": made_of}, ensure_ascii=False, indent=1),
                                                   encoding="utf-8")
                summary["banavat"] = {"cheezein": [b["cheez"] for b in made_of]}
        python = python if python is not None else (vm_studio.parts_python() or "")
        with machine(summary):            # two films at once never install the same tool at the same time
            summary["tools"] = ensure_tools(python, run) if python else {"error": "no parts environment"}
        missing = not_ready(summary["tools"])
        if missing:                                      # before Claude starts: nothing of the plan is spent
            raise SystemExit("this machine cannot build and play the film: " + "; ".join(missing))
        if getattr(args, "resume_from", ""):
            mine = {name: (work / name).read_bytes() for name in ("chhaya.json", "shots.json", "needs.json", "dhaara.json")
                    if chhaya_from and (work / name).exists()}
            done = take_back(args.resume_from, work)
            moved = dusri_lines(work, question, mine) if mine and not carried and form == "code" else {}
            for name, data in (mine if carried or moved else {}).items():              # the lines as they are said now, not as that run had them
                (work / name).write_bytes(data)
            if mine and not carried and not moved and form == "code" and apni_duniya(work, mine):
                summary["apni_duniya"] = "the worlds that code draws, as it draws them now"
            if mine and not carried and not moved and form == "code" and "pictures" in done and (new := naye_chitra(work, chhaya_from)):
                summary["naye_chitra"] = new["naye"]
            if moved:
                summary["dusri_lines"] = {"was": moved["was"], "now": len(question.get("teacher_lines") or []), "without_picture": moved["bina"]}
            if (carried or moved) and (work / "fixes.json").exists():       # its fixes by the lines' new numbers
                kept, number = json.loads((work / "fixes.json").read_text(encoding="utf-8")), (carried or moved)["number"]
                kept["lines"] = {str(number.get(int(k), k)) if str(k).strip().isdigit() else k: v
                                 for k, v in (kept.get("lines") or {}).items()}
                (work / "fixes.json").write_text(json.dumps(kept, ensure_ascii=False, indent=1), encoding="utf-8")
            redo = [x.strip() for x in str(getattr(args, "redo", "") or "").split(",") if x.strip()]
            if any(x not in RESUMABLE for x in redo):
                raise SystemExit(f"redo: steps among {', '.join(RESUMABLE)}")
            done = [x for x in done if x not in redo]   # job cx3b: the placement and the review again, the rest kept
            summary["resumed"] = {"from": args.resume_from, "done": list(done), **({"redo": redo} if redo else {})}
        # Navin, 11 December 2026, on job b3 ("Maine original mein bas teen changes karne ko bola tha"): a film he passed
        # with notes is continued, its taken-back form kept but for the shots the notes name (form_again)
        again = [x.strip() for x in str(getattr(args, "form_again", "") or "").split(",") if x.strip()]
        passed = None
        if again:
            if form != "code" or not getattr(args, "resume_from", "") or not (work / "film.json").exists():
                raise SystemExit("form_again: only with form \"code\" and resume_from a film run that has its film.json")
            passed = json.loads((work / "film.json").read_text(encoding="utf-8"))
            summary["form_again"] = again
        # padav 5, kadam 3 (Navin's plan of 7 December: one run with the review step off): no review session, and a
        # review taken back from an earlier run is not used either; code's own form is built and published as it is
        no_review = bool(getattr(args, "no_review", False))
        if no_review:
            if form != "code":
                raise SystemExit("no_review: only with form \"code\" (BIE's code writes the form the film is built from)")
            done = [x for x in done if x != "review"]
            for name in ("review.md", "YAADEIN_NEW.md"):     # an earlier run's review notes are not this film's
                (work / name).unlink(missing_ok=True)
            summary["review"] = "off"
        if image_run is None and "pictures" not in done:    # Codex must be able to draw before Claude plans
            if client is None:
                from bie.model_gateway.live.codex_client import CodexExecClient
                client = CodexExecClient()
            cannot = cannot_draw(client)
            if cannot:
                summary["status"] = "stopped: codex cannot draw"
                raise SystemExit("before Claude plans, Codex cannot draw this film's pictures: " + "; ".join(cannot))
        env = vm_claude.environment()
        binary = binary or shutil.which("claude") or "claude"
        hold = held(args.videos)
        summary["held"] = [str(p.relative_to(ROOT)) for p in hold]
        hold_note = ("" if not hold else " The golden film of this heading and the files that describe it are held back "
                     "from you (a test): plan from the script.")
        fill = dict(work=work if brain == "claude" else "{work}", film=args.videos, title=(question.get("heading") or {}).get("title") or args.videos,
                    n=len(question.get("teacher_lines") or []), course=args.course or "", language=args.language or "Hinglish",
                    python=sys.executable, max_pictures=MAX_PICTURES, max_redraw=MAX_REDRAW, hold=hold_note,
                    no3d=("" if not str(summary["tools"].get("three") or "missing").startswith("missing") else
                          " This machine cannot draw 3D scenes now: plan none (no visual.scene3d)."))
        session, usage = "", {"input_tokens": 0, "output_tokens": 0}
        if brain == "codex":
            import film_brain
            from bie.model_gateway.live.codex_client import DEFAULT_MODEL, CodexExecClient
            brain_client = brain_client or CodexExecClient(timeout=CODEX_TIMEOUT)
            codex_model = getattr(args, "model", "") or DEFAULT_MODEL
            summary["model"] = codex_model
            codex_context = film_brain.context(hold)

        def codex_step(name: str, task: str, images=()):
            """One step with Codex as an agent through BIE (``film_brain.agent_step``: Navin, 19:04, "usi level par
            leke aao"): what it asks to see, read and check is served turn after turn; it stays read-only, no shell."""
            from bie.model_gateway.live.errors import ProviderError

            def chat(messages):
                with timed(summary, f"codex: {name}"):
                    return brain_client.chat(model=codex_model, messages=messages)
            try:
                turns = film_brain.agent_step(chat, codex_context, name, task, work, images, hold)
            except ProviderError as exc:
                if exc.kind == "plan_limit":
                    raise SystemExit(f"the maker stopped at the plan's limit in step {name}: {exc}") from None
                raise
            for turn in turns:
                for k in usage:
                    usage[k] += int((turn.get("usage") or {}).get(k) or 0)
                summary["steps"].append(turn)

        def baithak(name: str, task: str, sitting: str, folder: Path = work, bahar=(), effort: str = "") -> str:
            """One message of Claude's in the sitting ``sitting`` ("": a new one), with what it used written down; the sitting to go on in. ``bahar``: what this reader may not open."""
            cmd = command(task, folder, binary=binary, python=sys.executable, env=env, session=sitting, hold=[*hold, *bahar])
            if effort:
                cmd[cmd.index("--effort") + 1] = effort
            try:
                with timed(summary, f"claude: {name}"):
                    result = vm_claude.call_writer(cmd, env, run)
            except vm_claude.Limit as stop:
                raise SystemExit(f"the maker stopped at the plan's limit in step {name}: " + stop.text) from None
            got = vm_claude.usage_of(result)
            for k in usage:
                usage[k] += got[k]
            raw = result.get("usage") or {}
            # what the step would cost at API prices (Claude Code's own figure): the yardstick for the plan's share a
            # film takes, to be set against Navin's target of 1 % of the 20x plan for a whole chapter (10 December 2026)
            notional = result.get("total_cost_usd")
            if isinstance(notional, (int, float)):
                summary["notional_usd"] = round(float(summary.get("notional_usd") or 0) + float(notional), 4)
            summary["steps"].append({"step": name, "reply": str(result.get("result") or "")[-600:],
                                     "turns": result.get("num_turns"), "usage": got,
                                     "turn_log": result.get("turn_log") or {},
                                     "notional_usd": notional if isinstance(notional, (int, float)) else None,
                                     "split": {k: int(raw.get(k) or 0) for k in ("input_tokens", "cache_read_input_tokens",
                                                                                 "cache_creation_input_tokens", "output_tokens")}})
            return str(result.get("session_id") or sitting)

        def step(name: str, task: str, images=()):
            nonlocal session
            if brain == "codex":
                return codex_step(name, task, images)
            if not session and name not in ("plan", "new words") and not task.startswith(PLACE_FRESH[:40]):   # a run that goes on from (three lines' English need no planner's skill)
                task = AGAIN_FRESH.format(**fill) + task                                        # an earlier one: a new session
            session = baithak(name, task, session)

        summary["own_english"] = own_english(question, work)
        if form == "code" and "plan" not in done:
            summary["own_voices"] = own_voices(question, work, chhaya_from)
        ghar: dict = {}                                  # the worlds whose picture the heading has had drawn once for all its films, with their maps
        if form == "code" and chhaya_from and not again and not {"plan", "pictures", "place"} & set(done):
            got = heading_pictures(work, chhaya_from)
            if got and got["baaki"] and client is not None:
                from bie.model_gateway.live.codex_client import DEFAULT_MODEL as EYES
                with timed(summary, "the pictures its heading has not"):
                    folder, summary["ghar_baaki"] = ghar_ke_baaki(work, chhaya_from, got["baaki"], question, client=client, model=EYES, course=getattr(args, "course", "") or "", baithak=baithak if brain == "claude" else None)
                got = heading_pictures(work, chhaya_from, folder) if folder else got
            if got:
                summary["ghar"] = got
                ghar = json.loads((work / "chitra-film.json").read_text(encoding="utf-8"))["worlds"]
        left = baaki_kaam(json.loads((work / "shots.json").read_text(encoding="utf-8")), ghar) if form == "code" and (work / "shots.json").exists() else {}
        if "plan" in done and form == "code" and brain == "claude" and not again:
            naye = bina_awaaz_ki(work, question)         # the script's words changed after the plan (rule S-21)
            if naye:
                summary["own_voices"] = own_voices(question, work, chhaya_from)      # code says what it can of them; a writer is asked for the rest
            new = reworded(work, question, naye)
            if new:
                summary["reworded"] = {"lines": [x["n"] for x in new]}
                step("new words", new_words_task(work, new))
                left = [x["n"] for x in reworded(work, question)]
                if left:
                    raise SystemExit(f"new words: lines {', '.join(map(str, left))} have no voice in voices.json")
        if "plan" not in done:
            golden = [] if brain == "claude" else [(f"golden picture {p.stem} (the golden film's look; never reuse it)", p)
                                                   for p in film_brain.golden_pictures(hold)]
            task = plan_task(fill, bool(chhaya_from), form, left)
            if left:
                summary["khel_ka"] = {"lines": left["shown"], "pictures_left": len(left["shots"])}
                if not left["shots"]:                    # every other shot is code's too: no picture is asked for and none is read
                    (work / "pictures.json").write_text(json.dumps({"pictures": [], "shots": {}}), encoding="utf-8")
                    (work / "maps.json").write_text(json.dumps({"schema": "bie.world-map/1", "worlds": ghar}, ensure_ascii=False, indent=1), encoding="utf-8")
                    done.append("place")
            if made_of and not (left and not left["shots"]):   # told before a picture is asked for; the step that reads the places is not told
                task += MADE_OF.format(work=fill["work"], parts="\n".join(banavat.bolo(b) for b in made_of))
            lost = [x for x in reworded(work, question) if x["shabd"]] if carried and form == "code" else []
            if lost:                                     # the chhaya's word went with the old wording
                task += ("\nThe script's lines were reworded after the chhaya was made. These no longer say their shabd; give the "
                         "word of the new line in fixes.json: " + "; ".join(f"line {x['n']} ({x['shabd']!r})" for x in lost) + ".\n")
            own = summary.get("own_voices") or {}
            if left and not left["shots"] and not lost and own.get("of") and own["lines"] == own["english"] == own["of"]:      # its game shows it, code says it: nothing is left to ask
                summary["plan"] = "none asked: every shot has its world already (its game's, or a picture of its heading's), and code has each line's voice and its English"
            else:
                step("plan", task, golden)
                if left and not left["shots"]:           # a picture nobody asked him for is not drawn
                    (work / "pictures.json").write_text(json.dumps({"pictures": [], "shots": {}}), encoding="utf-8")
            done.append("plan")
            own_english(question, work)                  # the writer's own English stands, whatever the plan wrote
        if form == "code":
            if not (work / "pictures.json").exists():
                raise SystemExit("the plan step wrote no pictures.json")
        elif not (work / "film.json").exists() or not (work / "pictures.json").exists():
            raise SystemExit("the plan step wrote no film.json or pictures.json")
        pictures = json.loads((work / "pictures.json").read_text(encoding="utf-8"))
        if "pictures" not in done:
            # one colour key for the book (register R14): a colour word that fights the book's key is swapped by code
            # before anything is drawn, and a chhaya entry that fights it is reported for BIE's writer
            pictures, summary["colour_key"] = colour_key(pictures, work, getattr(args, "course", "") or "")
        from bie.brain import zameen
        wanted = (pictures.get("pictures") or [])[:MAX_PICTURES]
        if (work / "manch.json").exists():               # the manch's plate and movers, drawn with the plan's pictures
            from bie.brain import manch
            have = {str(p.get("id")) for p in wanted}
            wanted = wanted + [p for p in manch.pictures(json.loads((work / "manch.json").read_text(encoding="utf-8")))
                               if p["id"] not in have]
        need = zameen.chahiye((((coded or {}).get("karo") or {}).get("duniya") or {}).values())
        if need:                                         # the real place behind a line in metres, and the thing that goes on it: the manch's own plates and movers
            from bie.brain import manch
            have = {str(p.get("id")) for p in wanted}
            wanted = wanted + [p for p in manch.prompts(need)["prompts"] if p["id"] not in have]
        if "pictures" not in done:
            with timed(summary, "codex: pictures"):
                drawn = draw(wanted, work / "pictures", client=client, image_run=image_run)
            with timed(summary, "pairs measured"):
                pairs = measure(drawn["made"], work / "pictures", measure_pair, python)
            report = {"made": drawn["made"], "failed": drawn["failed"], "pairs": pairs}
            pictures = ghar_milao(work, pictures, report)
            report["room"] = room(report["made"], work / "pictures")
            (work / "pictures-report.json").write_text(json.dumps(report, indent=1), encoding="utf-8")
            ruler(work)
            summary["pictures"] = {"wanted": len(wanted), "made": len([p for p in wanted if p["id"] in drawn["made"]]), "failed": drawn["failed"]}
            done.append("pictures")
        else:
            report = json.loads((work / "pictures-report.json").read_text(encoding="utf-8"))
            summary["pictures"] = {"wanted": len(wanted), "made": len(report.get("made") or {}),
                                   "failed": report.get("failed") or [], "taken_back": True}
            ruler(work)
        dekhe: dict = dict(ghar)                             # the worlds that are placed already (the heading's own), then those that one look places too, while the maker places the others
        if form == "code" and "place" not in done and not again and (client is not None or dekhe):      # one look at each picture by the eyes that drew it; what that cannot do is the maker's, as before
            import ek_nazar
            from bie.model_gateway.live.codex_client import DEFAULT_MODEL as EYES
            all_needs = json.loads((work / "needs.json").read_text(encoding="utf-8"))
            rest = {k: v for k, v in all_needs.items() if k not in dekhe}
            baaki = dict.fromkeys(rest, "not looked at")
            if rest and client is not None:
                try:
                    with timed(summary, "codex: place"):
                        seen = ek_nazar.dekho(client, EYES, work, needs=rest, pictures=pictures)
                    baaki, dekhe = seen["baaki"], {**dekhe, **seen["worlds"]}
                    for k in seen["worlds"]:                 # a closer look into a world of the heading's
                        dekhe[k] = {**ek_nazar.andar_se(k, rest[k], dekhe), **dekhe[k]}
                    summary["jagah"] = {"worlds": len(seen["worlds"]), "baaki": baaki, "usage": seen["usage"]}
                except Exception as exc:                     # the eyes did not answer: the maker is asked
                    summary["jagah"] = {"error": f"{type(exc).__name__}: {str(exc)[:200]}"}
            if dekhe and not baaki:
                (work / "maps.json").write_text(json.dumps({"schema": "bie.world-map/1", "worlds": dekhe}, ensure_ascii=False, indent=1), encoding="utf-8")
                done.append("place")
                dekhe = {}
            elif dekhe:                                      # he is asked only for the worlds that are left
                (work / "needs.json").write_text(json.dumps({k: v for k, v in all_needs.items() if k not in dekhe}, ensure_ascii=False, indent=1), encoding="utf-8")
        if "place" not in done:
            place_task = (PLACE_CODE if form == "code" else PLACE).format(**fill)
            if left:                                      # the game's own pictures are read already (its world says where everything is)
                place_task = place_task.replace("Look at every picture (read the image files).",
                                                "Look at the picture of each world of needs.json (read the image files); " + (
                                                    "the dhaara-<n> pictures are the game's, not yours to read." if left["games"] else "the ghar-... pictures are placed already, not yours to read."))
            if (getattr(args, "place_fresh", False) or left) and brain == "claude" and session:
                session = ""                                  # a new session for placing; its task says where the plan is
                summary["place_fresh"] = True
                place_task = PLACE_FRESH.format(**fill) + place_task
            step("place", place_task, placing(work, brain))
            done.append("place")
            if dekhe:
                (work / "needs.json").write_text(json.dumps(all_needs, ensure_ascii=False, indent=1), encoding="utf-8")
                his = json.loads((work / "maps.json").read_text(encoding="utf-8")) if (work / "maps.json").exists() else {"schema": "bie.world-map/1"}
                his["worlds"] = {**dekhe, **(his.get("worlds") or {})}
                (work / "maps.json").write_text(json.dumps(his, ensure_ascii=False, indent=1), encoding="utf-8")
        redraw = work / "redraw.json"
        if redraw.exists() and "place again" not in done:
            again = (json.loads(redraw.read_text(encoding="utf-8")).get("pictures") or [])[:MAX_REDRAW]
            if again:
                with timed(summary, "codex: pictures again"):
                    more = draw(again, work / "pictures", client=client, image_run=image_run)
                report["made"].update(more["made"])
                report["failed"] = sorted(set(report["failed"]) - set(more["made"]) | set(more["failed"]))
                report["pairs"].update(measure(more["made"], work / "pictures", measure_pair, python))
                report["room"] = {k: v for k, v in (report.get("room") or {}).items()
                                  if not any(k in files for files in more["made"].values())}
                report["room"].update(room(more["made"], work / "pictures"))
                (work / "pictures-report.json").write_text(json.dumps(report, indent=1), encoding="utf-8")
                summary["pictures"]["redrawn"] = len(more["made"])
                ruler(work)
                step("place again", (AGAIN_CODE if form == "code" else AGAIN).format(**fill), placing(work, brain))
            done.append("place again")
        karo_on = "karo" in [x.strip() for x in str(getattr(args, "redo", "") or "").split(",")]
        if form == "code" and (karo_on or by_cards) and "review" not in done:
            # the fixed form (karo, Navin 26 December 2026): the maker writes each line's showing in fixed words, code
            # checks the form before anything is built and hands its problems back once
            from bie.brain import chhaya_film
            from bie.brain import soch_karo
            only = None if karo_on else by_cards
            coded = {} if karo_on else coded
            if coded:                                    # code's own lines first; a maker is asked only for what it could not do
                (work / "karo.json").write_text(json.dumps(coded["karo"], ensure_ascii=False, indent=1), encoding="utf-8")
            whole = dict(coded, baaki=soch_karo.adhoori(coded)) if coded else {}
            if coded:
                whole["bane"] = {int(n) for n in coded["karo"]["lines"]} - set(whole["baaki"])      # what code shows stays as code shows it
                whole, his = soch_karo.pehle_ke(whole, {} if moved else purani)      # what a maker wrote for such a line in the run before is not asked for again
                if his:
                    (work / "karo.json").write_text(json.dumps(whole["karo"], ensure_ascii=False, indent=1), encoding="utf-8")
            if not coded or whole["baaki"]:
                step("karo", karo_task(work, only, whole or None))
            said = [{"roman": str(x.get("roman") or "")} for x in question.get("teacher_lines") or []]

            def karo_found() -> list:
                maps_now = json.loads((work / "maps.json").read_text(encoding="utf-8")) if (work / "maps.json").exists() \
                    else {"worlds": {}}
                karo = json.loads((work / "karo.json").read_text(encoding="utf-8")) if (work / "karo.json").exists() \
                    else {}
                if coded:                                # his lines beside code's, and code's as code wrote them
                    karo = soch_karo.milao(whole, karo)
                    (work / "karo.json").write_text(json.dumps(karo, ensure_ascii=False, indent=1), encoding="utf-8")
                return chhaya_film.karo_problems(karo, chhaya_film.clean_part_ids(maps_now), shadow, said, only, set(whole.get("bane") or ()))
            found = karo_found()
            summary["karo"] = dict({"problems": len(found)}, **({"by_code": len(coded["bane"]), "asked": len(whole["baaki"]), "kachche": {n: w for n, w in coded["baaki"].items() if n not in whole["baaki"]}} if coded else {}))
            if found:
                step("karo again", KARO_FIX.format(work=work, found=len(found),
                                                   listed="\n".join(f"- {x}" for x in found[:40])))
                found = karo_found()
                summary["karo"]["problems_after"] = len(found)
            (work / "karo-report.json").write_text(json.dumps(found, ensure_ascii=False, indent=1), encoding="utf-8")
        if form == "code" and not moved and isinstance(purani, dict) and purani.get("lines"):      # lines on painted pictures that the run before had shown anew (bie/brain/sudhaar.py) stay so while their words are the same
            from bie.brain import sudhaar
            phir = sudhaar.na_samjhi(vm_studio.maybe_json(args.resume_from, "mook-baad.json") or vm_studio.maybe_json(args.resume_from, "mook.json") or {}, vm_studio.maybe_json(args.resume_from, "mook-teen.json")) if purani.get("se_pal") else []
            carried_over = sudhaar.purani_lines(purani, shadow, [*((summary.get("reworded") or {}).get("lines") or []), *phir])
            if carried_over["lines"]:
                here = json.loads((work / "karo.json").read_text(encoding="utf-8")) if (work / "karo.json").exists() else {"schema": "bie.karo/1", "duniya": {}, "lines": {}}
                here["lines"] = {**carried_over["lines"], **(here.get("lines") or {})}
                here["jagah"] = {**carried_over["jagah"], **(here.get("jagah") or {})}
                if purani.get("se_pal"):
                    here["se_pal"] = sorted({*(here.get("se_pal") or []), *(int(n) for n in purani["se_pal"] if str(n) in here["lines"])})
                (work / "karo.json").write_text(json.dumps(here, ensure_ascii=False, indent=1), encoding="utf-8")
                summary["sudhri_lines"] = sorted(int(k) for k in carried_over["lines"])
                if phir:
                    summary["phir_se_lines"] = phir
        if form == "code" and "review" not in done:     # the almaari's cards and the eyes, then the form by code
            with timed(summary, "eyes"):
                summary["almaari"] = lay_cards(work, python, run)
            things = lay_things(work)                    # the worlds made of cards (bie/brain/vastu.py), over the eyes' maps
            if things:
                summary["things"] = things
        if form == "code" and chhaya_from and not moved and "review" not in done and (not getattr(args, "resume_from", "") or purani.get("se_pal")):      # the painted worlds' lines, from the form's own moments (bie/brain/pal_karo.py); a film that was made without it goes on as it was
            said_ = pal_ki_lines(work, chhaya_from, args.videos, shadow, question)
            if said_:
                summary["pal"] = said_
            if said_ or purani.get("se_pal"):            # what the voice has not brought yet is not in the picture yet (bie/brain/chhupa.py)
                summary["chhupa"] = chhupao(work, python, run)
        if form == "code" and "review" not in done:     # code writes the form from the chhaya and the maps
            with timed(summary, "code: form"):
                written = code_form(work, shadow, question, passed=passed, again=again)
            summary["form"].update(gaps=len(written["gaps"]), missing_voices=written["missing_voices"],
                                   checks=sum(len(v) for v in written["checks"].values()))
            # what the lines say that the film could not show: a film with any goes to Navin only with its list
            # (21 December 2026, Navin: "jo kaabiliyat bani hai ... phir bhi wo use nhi hoti aisa kyu"; 21 gaps of
            # "nothing BIE can split" went unread in 12.6's runs)
            summary["form"]["unshown"] = list(written["gaps"])[:60]
            if made_of and written.get("banavat"):                   # relations of the things' structure looked at on the pictures, and the doubts
                summary["banavat"].update(dekha=written["banavat"]["dekha"], shak=written["banavat"]["shak"])
            if written.get("kept"):                     # which shots of the passed film stayed, which were formed again
                summary["form"]["kept"] = written["kept"]
            if written.get("sawaal"):                   # the chhaya's own exam: asked, passed and what failed
                summary["sawaal"] = written["sawaal"]

        def make(rounds: str):
            film_now = json.loads((work / "film.json").read_text(encoding="utf-8"))
            flips = json.loads((work / "flips.json").read_text(encoding="utf-8")) if (work / "flips.json").exists() else {}
            flips = flip_names(flips, work / "pictures")
            pictures_now = json.loads((work / "pictures.json").read_text(encoding="utf-8"))
            if form == "code":
                from bie.brain import chhupa
                if gaye := chhupa.padho(work):
                    flips = chhupa.flips_mein(film_now, flips, gaye, lambda sid: pehli_tasveer(pictures_now, sid, work / "pictures"))
            if form == "code" and (work / "maps.json").exists():      # pale vapour is not seen before a pale sky (bie/brain/paas_se.py)
                from bie.brain import paas_se
                from bie.brain import ek_zameen              # what does not change in a picture's states stands still (Navin, 2 January 2027)
                changing = {str(s.get("place") or "") for s in film_now["shots"] for key in [*(flips.get("ghar") or []), *(flips.get("toot") or [])] if key.split("|")[0] == s["id"]}
                if one := ek_zameen.karo(work / "pictures", json.loads((work / "maps.json").read_text(encoding="utf-8")), changing):
                    summary["ek_zameen"] = one
                if flips.get("toot"):                        # a rod that bends under its load and breaks stays one thing (bie/brain/jhukna.py)
                    from bie.brain import jhukna
                    if one := jhukna.karo(work / "pictures", json.loads((work / "maps.json").read_text(encoding="utf-8")), [[f.rsplit(".", 1)[0] for f in flips["lines"][k]] for k in flips["toot"] if k in flips["lines"]]):
                        summary["jhukna"] = [{k: x[k] for k in ("raah", "danda", "kitna", "toota", "latka")} for x in one]
                    from bie.brain import khokhla            # what flowing water hollows from below, until it falls
                    if one := khokhla.karo(work / "pictures", json.loads((work / "maps.json").read_text(encoding="utf-8")), [[f.rsplit(".", 1)[0] for f in flips["lines"][k]] for k in flips["toot"] if k in flips["lines"]]):
                        summary["khokhla"] = [{k: x[k] for k in ("raah", "naam", "pal")} for x in one]
                if dark := paas_se.karo(work / "pictures", film_now, json.loads((work / "maps.json").read_text(encoding="utf-8"))):
                    summary["gehri_hawa"] = dark
            if flips.get("lines") and python:
                with timed(summary, f"in-between frames {rounds}"):
                    tween_pairs(flips, work / "pictures", work / "tween", python, run)
                from bie.brain import jhatka                 # a thing that is swapped for another picture of itself at one stroke (Navin, 3 January 2027)
                if found := jhatka.padho(work, flips):
                    summary["jhatke"] = found
            if form == "code" and chhaya_from:
                parda_ghar(work, chhaya_from)
            spec = spec_of(work, film_now, pictures_now, flips, python=python, question_file=work / "question.json",
                           three=str(summary["tools"].get("three") or ""),
                           mathjax=str(summary["tools"].get("mathjax") or ""))
            with timed(summary, f"build {rounds}"):
                if build is None:
                    import film_build
                    built = film_build.build(spec)
                else:
                    built = build(spec)
            if (work / PARDA).exists() and brain == "claude" and "parda" not in summary:      # once: what a later round writes anew is written in English
                summary["parda"] = parda(work, question, built, baithak)
            (work / "build-report.json").write_text(json.dumps(built, ensure_ascii=False, indent=1), encoding="utf-8")
            watched = {}
            folder = work / f"watch-{rounds}"
            # the film is looked at on its own clock, not played (tools/film_look.py; Navin, 3 December 2026, 19:33:
            # "jaanch ka kaam ke liye video chalane ki jarurat hi na pade"): frames every half second and the screen
            # checks in about half the film's length; an injected watcher (tests) keeps the older way
            def look_once(into: Path) -> dict:
                if look is not None:
                    return look(Path(built["page"]), into)
                run([python or sys.executable, str(ROOT / "tools" / "film_look.py"), built["page"], str(into), *(["--har-frame"] if into.name.endswith("-again") else [])],
                    check=True, capture_output=True, text=True, timeout=LOOK_TIMEOUT)
                return json.loads((into / "look.json").read_text(encoding="utf-8"))
            try:
                with timed(summary, f"look {rounds}" if watch is None else f"watch {rounds}"):
                    if watch is None:
                        watched, folder = look_film(look_once, folder)
                    else:
                        watched = watch(Path(built["page"]), folder)
            except Exception as exc:                     # no browser here: the film is built but not looked at
                watched = {"error": f"the film could not be looked at here: {type(exc).__name__}"}
            (work / "watch.json").write_text(json.dumps(watched, ensure_ascii=False, indent=1), encoding="utf-8")
            return built, watched, folder

        def frames_here(folder: Path) -> int:
            """The frames of every line into work/frames: film_look's own, or taken from a recording."""
            shutil.rmtree(work / "frames", ignore_errors=True)
            if (folder / "frames").is_dir():
                shutil.copytree(folder / "frames", work / "frames")
                return len(list((work / "frames").glob("*.jpg")))
            return frames_of(folder / "film.mp4", watched, work / "frames", run)

        built, watched, folder = make("1")
        summary["first_build"] = {k: built.get(k) for k in ("problems", "dream_problems", "missing", "cuts", "minutes")}
        # what the first look found and code's own form, kept beside the review's (the fixed-form experiment measures the
        # first try: the problems before any AI repair, and which lines the review had to change)
        summary["first_look"] = {"problems": len(watched.get("problems") or [])}
        shutil.copyfile(work / "watch.json", work / "watch-1.json") if (work / "watch.json").exists() else None
        if (work / "film.json").exists() and "review" not in done:
            shutil.copyfile(work / "film.json", work / "film-code.json")
        if ((folder / "frames").is_dir() or (folder / "film.mp4").exists()) and "review" not in done and not no_review:
            with timed(summary, "frames"):
                summary["frames"] = frames_here(folder)
            looked = []
            if brain == "codex":                 # a few big sheets, line by line, in place of every frame file
                looked = [(f"frames sheet {p.stem}: every line's frames, labelled line and second", p)
                          for p in film_brain.sheets(work / "frames", work / "sheets")]
            try:                                 # film_check on code's form before the review, for the review's own
                before = film_check_here(work, question) if (work / "film.json").exists() else None   # fixes below
            except Exception:
                before = None
            step("review", REVIEW.format(**fill) + (REVIEW_CODE.format(**fill) if form == "code" else "")
                 + (REVIEW_THINGS if summary.get("things") else ""), looked)
            done.append("review")
            # code runs film_check on the review's film itself and hands back once what the review's fixes brought
            # (option b): no change to the commands the session may run
            if (work / "film.json").exists():
                try:
                    checked = film_check_here(work, question)
                    new = check_lines(checked, before, 10 ** 6)
                    summary["film_check"] = {"before_review": (before or {}).get("found"),
                                             "after_review": checked.get("found", 0), "new": len(new)}
                    if new:
                        step("check", CHECKED.format(work=work, found=len(new), listed="\n".join(new[:25])))
                        summary["film_check"]["new_after_fix"] = len(check_lines(film_check_here(work, question), before,
                                                                                 10 ** 6))
                except Exception as exc:                 # the check is help, never the run's end
                    summary["film_check"] = {"error": f"{type(exc).__name__}: {exc}"[:300]}
            built, watched, folder = make("2")
        bina_tasveer = khaali_film(built, work)
        if bina_tasveer:
            summary["ruka"] = bina_tasveer
        if form == "code" and brain == "claude" and watch is None and not bina_tasveer:      # one who hears nothing and does not know the lines looks at it (bie/brain/mook.py); the finished film is then counted by three of them
            if watched.get("frozen"):                    # nothing moved on what he would be shown: he would ask of every line why the picture stands still (job bi9-d: 0.8 million tokens for that)
                summary["mook"] = {"nahi": "the look's page stood still"}
            elif (folder / "mook").is_dir():
                summary["mook"] = mook_dekho("mook", folder / "mook", work, [str(x.get("roman") or "") for x in question.get("teacher_lines") or []], baithak)
                def dobara(name: str) -> dict:
                    nonlocal built, watched, folder
                    with timed(summary, "code: form, again"):
                        summary["form"]["unshown"] = list(code_form(work, shadow, question, passed=passed, again=again)["gaps"])[:60]
                    built, watched, folder = make(name or "antim")
                    if not name or watched.get("frozen") or not (folder / "mook").is_dir():
                        return {}
                    summary["mook_baad"] = mook_dekho("mook-baad", folder / "mook", work, [str(x.get("roman") or "") for x in question.get("teacher_lines") or []], baithak)
                    return {} if summary["mook_baad"].get("error") else json.loads((work / "mook-baad.json").read_text(encoding="utf-8"))
                if (work / "mook.json").exists() and not summary["mook"].get("error") and passed is None:
                    summary["sudhaar"] = phir_dikhao(work, shadow, question, json.loads((work / "film.json").read_text(encoding="utf-8")), baithak, dobara)
                seen = [json.loads((work / f"{n}.json").read_text(encoding="utf-8")) for n in ("mook", "mook-baad") if (work / f"{n}.json").exists()]
                if seen and not watched.get("frozen") and (folder / "mook").is_dir() and passed is None:
                    back = {int(n) for n in (summary.get("sudhaar") or {}).get("wapas") or [] if str(n).isdigit()}      # a line that was put back stands as the first look saw it
                    mine = dict(seen[-1], lines=sorted([r for r in seen[-1].get("lines") or [] if r["n"] not in back] + [r for r in seen[0].get("lines") or [] if r["n"] in back], key=lambda r: r["n"])) if len(seen) > 1 else seen[0]
                    summary["mook_teen"] = teen_ki_rai(mine, folder / "mook", work, [str(x.get("roman") or "") for x in question.get("teacher_lines") or []], baithak)
        summary.update(session_steps=len(summary["steps"]))
        page = Path(str(built.get("page") or ""))
        if page.is_file():                       # the film itself: one HTML page the phone plays (since 18 November 2026)
            shutil.copyfile(page, out / "film.html")
            # every screen (Navin, 9 December 2026): the same film for a phone held upright, beside it
            if page.with_name("tall.html").is_file():
                shutil.copyfile(page.with_name("tall.html"), out / "tall.html")
            if form == "code" and args.chhaya and (work / "film.json").exists():      # film, game and notes from one form of the lines (NIYAM TG-10)
                with timed(summary, "notes page"):
                    summary["panna"] = notes_page(work, out, question, args.videos, args.chhaya)
                asli = (out / "panna.html").read_text(encoding="utf-8") if (out / "panna.html").is_file() else ""      # by the form's words a thing is found in a question
                if brain == "claude" and (out / "panna.html").is_file():
                    summary["panna_parda"] = panna_parda(out / "panna.html", work, question, baithak)
                if asli:
                    summary["tutor"] = tutor_parat(work, out, asli, args.videos, args.chhaya)
        if getattr(args, "mp4", False) and watch is None and look is None and page.is_file() and not bina_tasveer:
            # an MP4 only when one is asked for (Navin, 3 December 2026, 16:33: "youtube whatsapp par mujhe share nhi
            # karna aur karna pada to mai khud convert kar lunga"): rendered frame by frame on the page's own clock
            # (tools/film_render.py; job k17, 10 December 2026: recorded on this slow machine, the camera moved at 12.5
            # pictures a second, "film b is neat and smooth"); the recording only if the render made no MP4
            with timed(summary, "render mp4"):
                run([python or sys.executable, str(ROOT / "tools" / "film_render.py"), str(page), str(folder / "render")],
                    check=False, capture_output=True, text=True, timeout=7200)
            if (folder / "render" / "film.mp4").exists():
                shutil.copyfile(folder / "render" / "film.mp4", folder / "film.mp4")
                summary["mp4_how"] = "render"
                made = json.loads((folder / "render" / "render.json").read_text(encoding="utf-8")) \
                    if (folder / "render" / "render.json").exists() else {}
                summary["mp4_parts"] = made.get("parts")
                summary["mp4_frame"] = {k: made.get(k) for k in ("apne_frame", "minutes", "frames", "atka", "galti") if made.get(k) is not None}      # whether the browser made its frames on our word (twice as fast): a film job's longest step is told what it was
                for a, b in made.get("empty") or []:
                    # the MP4 is what Navin sees: an empty stage in it is the run's fault even when the page was right
                    # (job b3: 54 s with no picture, found by Navin at 1:40)
                    summary.setdefault("mp4_faults", []).append(f"the MP4 shows an empty stage from {a:g} s to {b:g} s")
            else:
                with timed(summary, "watch for mp4"):
                    run([python or sys.executable, str(ROOT / "tools" / "film_watch.py"), str(page), str(folder / "rec")],
                        check=False, capture_output=True, text=True, timeout=7200)
                if (folder / "rec" / "film.mp4").exists():
                    shutil.copyfile(folder / "rec" / "film.mp4", folder / "film.mp4")
                    summary["mp4_how"] = "recording"
            # and its MP4 for a phone held upright (9:16), only when asked (Navin, 9 December 2026, 15:52: the screen
            # work had taken the focus off the learner; every film no longer pays for it)
            if getattr(args, "tall", False) and page.with_name("tall.html").is_file():
                with timed(summary, "watch for tall mp4"):
                    run([python or sys.executable, str(ROOT / "tools" / "film_watch.py"), str(page), str(folder / "rec"),
                         "--tall"], check=False, capture_output=True, text=True, timeout=7200)
                if (folder / "rec" / "film-tall.mp4").exists():
                    shutil.copyfile(folder / "rec" / "film-tall.mp4", folder / "film-tall.mp4")
        for name in ("film.mp4", "film-tall.mp4"):
            if (folder / name).exists():
                with timed(summary, "mp4" if name == "film.mp4" else "tall mp4"):
                    run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(folder / name), "-c:v", "libx264", "-preset",
                         "veryfast", "-crf", "28", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart",
                         str(out / name)], check=False, capture_output=True)
        problems = list(built.get("problems") or []) + list(built.get("dream_problems") or []) + \
            [f"missing picture: {m}" for m in built.get("missing") or []] + list(watched.get("problems") or []) + \
            list(summary.get("mp4_faults") or [])
        summary.update(status="ok" if not problems and (out / "film.html").exists() else "needs_fix", problems=problems,
                       film=args.videos, played=not watched.get("error"))
        unshown = (summary.get("form") or {}).get("unshown") or []
        summary["for_navin"] = {"ready": summary["status"] == "ok" and not unshown,
                                "unshown": len(unshown), "problems": len(problems)}
        if watched.get("error"):
            summary["problems"].append(watched["error"])
    except SystemExit as exc:
        summary["error"] = str(exc)
    except Exception as exc:                        # the runner publishes the folder either way; the error says why
        summary["error"] = f"{type(exc).__name__}: {str(exc)[:300]}"
    try:                                            # the maker's work is published whatever happened
        summary["made"] = publish(work, out, done)
    except Exception as exc:
        summary["publish_error"] = f"{type(exc).__name__}: {str(exc)[:200]}"
    if usage is not None:
        summary["usage"] = usage
    shutil.rmtree(work, ignore_errors=True)
    summary["minutes"] = round((time.time() - started) / 60, 1)
    (out / "SUMMARY.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    return summary
