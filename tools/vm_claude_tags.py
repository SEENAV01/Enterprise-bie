"""Stage ``tags`` of the Claude maker: the chhaya. BIE's writer answers the sawaal-suchi for every teacher line of a heading,
after the script and without changing it (design v2, padav 2, route B; the blind tag tests from Navin's yes of 5 December
2026, 18:34, "Shuru karo"; the chhaya of a whole heading from his words of 6 December 2026, 09:26).

``videos`` names one film (``h11-6-3a``), a heading (``h11-7-2``: all its films) or films joined by commas. The writer
(Claude Code on this machine, a new session, NIYAM TG-1: opus, effort xhigh) gets everything in one message: the
sawaal-suchi in short, an example chhaya of another heading (a passed film's lines, tagged), the book items and the
teacher lines of every film. It writes the heading's things and worlds once (``kosh.json``) and one sheet of plain rows per
film (``film-<film>.txt``, ``bie.brain.patra``, 28 December 2026: each thing said once, under half as long as the two JSON files it
replaces). BIE joins them into each film's tags (``bie.brain.chhaya``), checks them against the lists and
gives the problems back, at most ``MAX_ROUNDS`` times, and publishes each film's tags, the chhaya bundle and its rough
storyboard (``tools/chhaya_board.py``).

With ``khel`` among ``videos`` ("h2-4,khel", or "h2-4,khel,k23" for one teaching point) the games in which the world answers are
written and made after the form (``tools/vm_claude_parchi.py``).

With ``tasveer`` among them ("h11-5,khel,tasveer") the pictures that the heading orders are drawn and placed in the same job, while the
writer's other sittings go on (1 January 2027): a film job then finds all it needs in this one run.

With ``kyun`` among ``videos`` ("h11-7-2,kyun", with ``chhaya``) only the notes' answers of a form that stands are taken further: a layer
under every KYUN and a second reader of every sentence (``gehra_kaam``); the rest is read from the run it goes on from (``pichhe.json``).

With ``chhaya`` (an earlier run of this stage) nothing is written anew: BIE's checks of today read that filling and the writer
mends only what they name (``pichhla``, ``SUDHAAR``).

In the same sitting it writes each film's soch (``bie.brain.soch``; Navin, 27 December 2026, his yes to the sample "Chord se
tangent": one form for film, game and notes): what each line leaves unsaid, every moment on its word, each number with its
working, and per teaching point the reason, the wrong thought, the learner's move and the notes' boxes. BIE works every
number out and sends back what is missing or wrong; ``soch.json`` is published beside the chhaya.

And once for the heading, what the things it opens up are made of (``banavat.json``, ``bie.brain.saancha.banavat``, 28 December
2026): what lies in what, a wall's two sides, an order. The film's planner reads it before he asks for a picture, and BIE holds
the picture to it after.

Navin, 6 December 2026: "Chhaya extra bojh na bane balki aage ka poora time aur tokens bachaye". So the writer reads no
file: what it needs is in the message, its tools are writing and editing in its work folder and reading back what it
wrote. This machine's sign-ins, keys, the chat copy, ``/etc`` and ``/root`` are refused, and so are the golden film of a
film of the heading with the files that describe it (its ``HOLD.json``) and the example tags of the same heading (Navin,
5 December 2026, 18:27).
"""
from __future__ import annotations

import json
import re
import shutil
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(ROOT / "tools"))

MAKER = "claude (Claude Code on Navin's Claude plan): BIE's writer writing the chhaya with the sawaal-suchi"
MAX_ROUNDS = 3
PUBLISH = ("tags.json", "lines.md", "check.json", "chhaya.json", "board.html", "soch.json", "soch-karo.json", "kachcha.html",
           "banavat.json", "khel-parchi.json", "khel-duniya.html", "khel-dhaara.json", "khel-jaal.json", "khel-pehchaan.json", "khel-sharir.json", "khel-rekha.json", "khel-rekha.html", "shabd.json", "chitra.json", "gehra.json", "shak.json", "dabbe.json")
PAL_KE = re.compile(r"^\S+ line \d+: (?:dekhna |shabd |kriya '[^']*' is not in the list)")      # what the soch's own check says of the moment itself
PAL_SE = ("cheezein", "kriya + shabd", "dekhna zaroori")       # what BIE takes from a line's moments
GEHRA_BAAR, GEHRA_PHIR = 3, 2                # the writer writes a KYUN's layer at most so often for the code's checks, and answers the reader's words so often
GEHRA_EK_BAAR = 60                         # so many sentences of the notes one reader judges at a sitting
SHAK_LINES = 100                            # so many lines' doubts are written at a sitting: the films of a long heading sit apart, at once
SAATH = 3                                   # so many of the writer's sittings at once, where none needs what the other writes; 1: one after the other
EXAMPLES = ("11.6.3a", "11.6.3c")          # the golden first; the other when the golden is the heading under test

TASK = """You are BIE's writer. Write the chhaya of heading {title} ({films_note}): for every teacher line, the answers of
BIE's sawaal-suchi, so that BIE's code, not a guess, decides what the film shows (and later finds old pictures, catches
faults before the film is made, and leaves the film maker nothing to guess).

The script is final. Never change, drop or join a line. When a line's showing fits no name of the lists, keep the nearest
names and write in "naya" what new saancha or way of showing it needs (the script never bends to the lists).
Everything you need is in this message: do not look for other files. BIE checks what you write and tells you any problem.

{lists}

A line that tells an everyday example (misaal) while a graph, a table or a formula is on the screen shows the example too: its
own small scene in a corner, doing the same thing on the same word (the camera's click and the graph's point, together).

Learned from the blind tests: a route is shown by the thing going along it (a line about two routes shows something
travelling them); a line that says something is made shows it being made; a question is asked by an action in the picture
when it can be (a thing tries and falls back), a card only when it cannot; every world names what keeps moving behind its
lines (peeche_chalti) when something does; a moment names exactly what is seen (which experiment, which result); a thing
going round a path is aana-jaana with its raasta, ghoomna is a spin in place.

Learned from writing many films at once: a story moves through its own places and moments (the old lab, the scientist's
room, a hall that doubts him, the experiment, the prize): each is its own world, never one world for the whole story; and
a line saying that experiments proved something shows that experiment being done and what came out, even when a later
film of the heading teaches it in full. Keep every line as full as when one film is written alone.

Molecules and what breaks or joins (21 December 2026: BIE's film code draws any molecule from its structure and checks
every break and join, so no chapter needs a list made by hand; you understand the line, the code draws and checks):
- every thing of the vastu-kosh that is a real molecule gets "smiles" (the whole molecule's SMILES; for a class, one real
  member: a fatty acid as palmitic acid, a protein as a short peptide, starch as a few glucose) and "sutra" (its formula,
  C3H8O3); a particle (electron, proton), an ion of one atom, a machine or a protein complex (ATP synthase) gets neither;
- every line whose kriya is judna, tootna or roop badalna and whose cheezein include such a molecule gets "hisaab":
  {{"pehle": {{"<vastu-kosh name>": count}}, "baad": {{"<vastu-kosh name>": count}}}}; counts are whole numbers ("kai" only
  when the book gives none). BIE checks that carbon before equals carbon after, so name what carries carbon in or out
  (CO2, CoA) and put it in the vastu-kosh too; water and phosphate may be left out. Example: a fat's split is
  {{"pehle": {{"Fat molecule": 1}}, "baad": {{"Glycerol": 1, "Fatty acid": 3}}}}.

EXAMPLE: the chhaya of another heading ({example_name}, a passed film, tagged line by line). Learn the way, never copy:
{example}

BOOK ITEMS this heading teaches:
{book}
{model}
{soch}
TEACHER LINES ({n} in all; n starts at 1 in each film; [2.2-k3] in front of a line is its teaching point):
{lines}

WRITE in {work}:
1. kosh.json: {{"schema": "bie.chhaya-kosh/1", "heading": "{heading}", "vastu_kosh": [...], "duniya": [...]}}: every
   thing and every picture world of the whole heading, once (the same thing keeps one name and one colour in every film);
2. then, film by film, one sheet each: {files}; every teacher line of that film in plain rows (HOW A SHEET IS WRITTEN, below);
3. for each film what its teaching points are, one file each: {soch_files};
4. banavat.json, once: what the things this heading opens up are made of (below).
{banavat}
When every file is written, reply DONE."""

SOCH = """THE SOCH (what each line means, thought out once: BIE makes the film, the game and the notes from this one form, and nobody
after you will think about the line again).

HOW A SHEET IS WRITTEN (film-<film>.txt: plain rows, no JSON, nothing said twice; " | " with a space on each side parts a row). One teacher line:
<n> | <KAAM, or two with a comma> | <SHAPE> | <world>
- <ankahi: one row for each sentence>
* <word> | <thing> | <KRIYA> | <what is seen> | tak <...> | se <...> | kiska <...> | chuna <...>
** <the same: the one moment that is the line's own, when it is not the first that moves or changes something>
= <what the number is of> | <its sum, or its ask as {{...}}> | <as it is written, with its unit> | chhupa
@ <dono, teeno, wahi ...>: <what it points at>
+ <a thing that also stands on the screen, and no moment names>
raasta: <from> → <to>
badlaav: <...>
hisaab: <{{...}}>
naya: <...>
Only the first row and the moments are always there; every other row, and every cell after "what is seen", only where it is due. BIE takes
the line's word, movement, things and sight from its moments: a line shows at most 4 things. What each row holds:
- ankahi (-): up to 3 short sentences: what the line itself does NOT say and the picture must have right. Ask: exactly which two
  points, from where to where, how much, on whose scale, seen by whom, what stays still, what must NOT be shown yet, what
  the picture would wrongly suggest. Never say the line again. No row when it leaves nothing unsaid.
- kise (@): only for "dono", "teeno", "chaaron", "wahi", "yahi", "usi", "isi": what the word points at, by name
  ("@ dono: A aur B").
- pal (*): 1 to 4 moments, in the order spoken: the line's own word or words (shabd), a vastu-kosh name (cheez), a
  KRIYA name, what is seen then in at most 18 words (dikhe). A thing happens on the word that says it, never before.
  A long line with one moment leaves the screen still: look for the next one.
  A thing that moves or changes ({amount}) also says how far: "tak": where it ends or how much it becomes (a named place or
  thing, or a number with its unit: "Δt = 0.1 s", "10 guna, axis 3.8 s se 4.2 s", "stroma", "₹80"), and "se": where it starts
  when the line does not say. "Smaller", "nearer", "some steps" leave the maker to guess. A number that is your own choice
  carries "chuna": why that much, in a few words.
- maan (=): every number the picture needs that the line does not say: what it is of (kya); an ask of the heading's
  model (puch), or a sum with its units (hisaab: "0.1 mol/L * 10 mL", "200 km / 4 h"); as it is written, with its
  unit (likho); and chhupa when it must stay hidden (the learner is asked for it later). BIE works each one out,
  number and unit; a number the line says is seen on its word (in dikhe, se, tak or maan); a number in ankahi, dikhe, kyun, galat, khel or notes that neither a line nor maan accounts
  for is sent back.
Think of every line by itself. One picture written on many lines, or every line changing only at its first word, is a form
filled and not thought out, and is sent back.

THE TEACHING POINTS (soch-<film>.json: {{"schema": "bie.chhaya-soch/1", "film": "<film>", "baatein": [...]}}):
"baatein": one entry per teaching point: {{"point", "shart", "kyun", "galat", "khel", "notes"}}
- shart: one sentence: when this is true, what it is measured from, which way is plus ("" for a story, a recall or a link).
- kyun: [{{"n": line, "baat": why it is true}}], the cause, only where a line states a thing without its reason.
- galat: [{{"n": line, "soch": the wrong thought a learner really has here, "sach": the case or picture that breaks it}}] (why it looks true is asked for later).
- khel: the learner's own move: {{"chaal": a CHAAL name, "lakshya": the aim, one plain sentence of at most 16 words, "badle":
  what he changes with his hand, "sahi": what the world then does when he is right, "galtiyan": at least two wrong tries a
  learner really makes, each {{"kare": what he does, "dikhe": what the WORLD then does (it runs, spills, misses, stops:
  never only a message), "wajah": why it was wrong}}, "phir": the same idea asked again with one thing changed, "ganit": the
  second step}}. The game is played first in an example the learner knows (a car and two photos, a dam, a shop), so lakshya
  names that world, never a chord, a slope or a formula. Then ganit shows the same idea once with the eye of mathematics, on
  its graph, formula or drawing: {{"lakshya", "badle", "sahi"}}; {{"nahi": "why"}} where the idea has none. The aim
  never gives away a number he has to find. A point
  that is only a link, a recall or a story gets {{"nahi": "why no game here"}}; never invent a game to fill the box.
- notes: [{{"khaana": a KHAANA name, "kya": what goes in it, at most 30 words}}]: the same idea for a reader who has not seen
  the film, said another way: eight words of the script in a row are sent back.
kyun, galat, khel and notes are read by a learner: a science word is said in English (slope, point, line, speed, rate, ratio,
decimal, axis), only the joining words are Hindi. bindu, rekha, jhukaav, raftaar, dar, anupaat and their like are sent back.
A picture never shows what is not so: if two lines would come apart under a magnifier, do not put a magnifier on them and
say they stay one; a difference the eye cannot see on the graph (well under a degree) needs another way to be seen.

{lists}

EXAMPLE of a soch (a few lines of {example_name}, another heading, as a sheet; then its teaching point; learn how it thinks, never copy):
{example}
{model}"""

BANAVAT = """
WHAT A THING IS MADE OF (banavat.json: {{"schema": "bie.banavat-heading/1", "banavat": [...], "nahi": ""}}). For every thing whose inside
or make-up this heading shows (a cell cut open, a heart, a leaf, a battery, the layers of the earth or the air, a machine), one entry, from
the book, never from a picture you imagine:
{{"schema": "bie.banavat/1", "cheez": "Dil", "kahan_se": "chapter and figure or paragraph",
 "hisse": [{{"naam": "Right atrium", "aur": ["the same part as your worlds name it"], "kaam": "what it does, a few words", "andar": "the part it lies inside"}}],
 "deewar": [{{"hissa": "Septum", "ek": [parts on one side], "doosri": [parts on the other], "aarpaar": [parts that stand across it]}}],
 "kram": [{{"naam": "khoon ka raasta", "hisse": [at least three parts, in order]}}],
 "upar": [["the part above", "the part below"]], "daayan": [the thing's own right], "baayan": [its left], "nazar": "saamne" or "peeche"}}
Only what the book says; leave a field out when it says nothing. upar only where up is up in the world (sea and air), not where a drawing
happens to put it. The parts carry the names your worlds' jagahen use (naam, or one of aur). When the heading opens nothing up: "banavat": []
and "nahi": why. BIE holds these already, for every heading; do not write them again, use their names: {held}."""

SOCH_MODEL = """
THE HEADING'S MOTION MODEL (one motion, held by BIE as data: ask it, never work a number out yourself):
{model}
Because this heading has one, each soch file also has "kiska", beside "baatein": for every vastu-kosh name that stands in this
film's pal, whose it is: a thing of the model above, or "" when it is nobody's motion ({{"Curve": "gaadi", "Velocity teer": "cheez",
"Newton": ""}}). A graph, a chord, an arrow, a speedometer, a table and a formula card do not say it themselves, and BIE draws them
from the motion of the thing you name. Where one name is another thing's on a line, that moment carries its own "kiska"
("Gaadi" is one car in the first story and another in the next). Name the thing the line speaks of, never the last one.

"""

SOCH_NAAP = """
BIE'S CODE DRAWS THE MEASURING WORLDS ITSELF from this form (a world of scale "abstract": a graph, a number line, a table, a board, an
arrow); no maker comes between. So each soch file also has "saamaan": for every such world of the film, the things that stand there:
{{"<the world's name>": [{{"naam": a vastu-kosh name (or a helper's own: a road, a triangle), "card": a card below, "par": the graph or number line it stands on, "saath": the
chord it belongs to, "kahan": "pehla", "beech", "doosra", "slope" or a number, "maan": {{how it stands at the start}}}}]}}. Every name the
world's pal use that a card can show is in it. A graph and a number line come before what stands on them. {curve}
a chord needs "beech" and "gap" (a tangent is a chord with gap 0); its two ends are dots with "saath" and "kahan"; its interval a
naap.patti and its triangle a naap.tikona with "saath". A table is given whole: "naam" is its columns' headings and "ikai" their units,
parted alike ("naam": "Δt | t₁ | t₂", "ikai": "s | s | s"), and every row ("p1": "2.0 | 3.0 | 5.0"); BIE opens a box when the voice says its
number; a box or a column can be said by the names on the table ("t column, 3τ wali row"). A board is given its lines ("p1", "p2", as many as there are),
one formula in each, as the voice comes to them; BIE writes each when it is said. A sign or a piece of a written line is lit or fades where it stands ("dono
equations ka t chamke", "½at² chamke", "v₀t mit jaaye"), and "teeno equations chamkein" lights them together. An arrow
has a value (below zero it points left) and is never zero long unless the line says zero; "do teer" are two things. A mark (naap.nishan)
stands on a number line. What goes up or down (a ball thrown, a fall, a depth, a level) goes along a naap.rekha with "khadi": 1: the ball is a naap.bindu on
it, its marks, arrows and bars stand on it too, and no field (naap.maidan) is listed for it; the way it goes is a naap.raasta on that line ("chhaap": 1
marks its place after every second, and "teeno gaps ke paas label: 1, 3, 5" measures between the marks). Several points on a graph are several naap.bindu, each with its own "kahan". A second graph has its own axes, and
its lines name those. An everyday example beside a graph is a naap.gaadi on its own naap.rekha. Never say where a thing stands on the
picture or how wide it is (no x, y, chaudai, size): BIE sets the picture for what is spoken of together. A thing no card shows (a hand, a
camera, a person) is not listed, and its line goes to a maker. Example:
{{"Position-time graph": [{{"naam": "Graph ke axes", "card": "naap.graph", "maan": {{"x_se": 0, "x_tak": 4, "y_se": 0, "y_tak": 40, "x_naam": "t (s)",
"y_naam": "x (m)"}}}}, {{"naam": "Curve", "card": "naap.vakra", "par": "Graph ke axes"}}, {{"naam": "Chord AB", "card": "naap.jeeva", "par":
"Graph ke axes", "maan": {{"beech": 2, "gap": 1}}}}, {{"naam": "A", "card": "naap.bindu", "par": "Graph ke axes", "saath": "Chord AB", "kahan": "pehla"}}]}}
In these worlds code reads your words exactly: "tak" of a chord or its bar is a gap ("Δt = 1 s"), its two ends ("3.5 s se 4.5 s") or
another chord's name; of a dot, a car or an arrow a value, a moment ("t = 4 s wali jagah") or a mark's name; of a board the very line
that is written there; of a table the box, row or column; "100 guna zoom, P" goes nearer to P. In dikhe, "bade shabd X" (at most 24
letters), "label: X", ✕ and ✓ are written as they are. What dikhe says and tak does not (a line that falls instead of rising) is not
drawn: give it as a thing of its own. {shape}
"2 s ka point" on a curve lights that point of it; taking an arrow's sign away ("sign mit jaaye") writes |v|.
A figure of three or four small graphs is one world: list every one of its graphs in that world's saamaan, each with its own curve on it. A
second thing's motion on the same graph is a curve of its own, listed by its own name with its kiska. An arrow, and a small picture in a
corner, that a line speaks of is a thing of the saamaan too, or it is not drawn. A part of a curve is said in the
curve's own dikhe by where it begins and ends ("0 se t₁ ka hissa chamke", "t₁ ke baad ka hissa"), and t₁ is a dot or a naap.khadi of that name
on the same graph. A tak is a number with its unit: "u metre" draws nothing. What is written beside a thing is asked with "label: ..." and
has at most 40 letters. What must be seen together ("dono", a sum, two areas) is named, each thing, in that line's own pal.
CARDS:
{cards}
"""

GATI_CURVE = "A curve needs no numbers (its motion is its kiska's);"
GATI_SHAPE = """When a line needs a graph of a SHAPE no motion above has (it comes down, has a lowest point and goes up), never put
another thing's motion there: add yours to the soch file, beside "kiska": "gati_aur": {"neeche_phir_upar": {"naam": "what it is", "t": [0, 6], "x0": "4.5",
"v0": "-3", "a": "1"}} (at most three), and name it in kiska."""

BINDU_CURVE = "A curve is given by its points (below);"
BINDU_SHAPE = """A CURVE OF THIS HEADING IS GIVEN BY ITS POINTS (it has no motion model). In the soch file, beside
"baatein": "gati_aur": {{"rate": {{"naam": "kaam ki raftaar roshni ke saath", "points": [[0, 0], [10, 7], [20, 10], [30, 10]], "srot": "shakl"}}}}, its key in
small letters, 3 to 24 points [along, up] from left to right, at most eight curves; and "kiska": {{"Rate ki curve": "rate", "B": "rate"}} says which of
them each curve is, and each dot that stands on it. "srot": "kitab" when the points are the book's or the script's own numbers; "shakl" when only the
shape is known: then give a graph from 0 to 10 or so, and BIE writes no number along its axes. BIE joins the points smoothly and never above them, so put a
point at every turn, and two level ones where it stays level. A graph the lines draw by parts ("B tak") is one curve, drawn up to there by its tak ("12", "3 hafte":
in the axis's own words). Several curves on one graph are several things, each with its own points. A tangent stands at one place of such a curve; no area under it is drawn. A year's
rain, a price, a class's marks, a dose are given so.
WHERE THE CURVE HAS A LAW, say the law in the place of "points" and make up no point: "kanoon": {{"kya": "hill", "had": 100, "aadha": 5, "se": 0, "tak": 40,
"gawah": [[10, 67]]}} (how much a medicine helps, against its dose). "gawah" is what the book itself reads off the curve; "srot": "kitab" needs one at least, and BIE refuses a law that does not
go there. The laws:
{laws}"""

LIKHA_NAHI = """BIE's code drew the measuring worlds from your form in {work}. These lines it could not draw as you mean them; the reason stands
after each:
{problems}
Where the form can say it (a tak, a thing missing from saamaan, a card), say it, in the file it names. Where no card can show it, leave
it: a maker will draw that line. Change only these lines and saamaan, and reply DONE."""

MODEL = """
THE HEADING'S CHECKED MODEL (what takes part in each step, how many and where; BIE holds every hisaab to it, so take your
counts from here and never work them out again):
{model}
"""

AGAIN = """BIE checked the chhaya in {work} against the sawaal-suchi and found these problems:
{problems}
Fix every one in the file it names (kosh.json for vastu_kosh and duniya, film-<film>.txt for a film's line,
soch-<film>.json for its teaching points and saamaan, banavat.json for what a thing is made of; change only what a problem names) and reply DONE."""


SUDHAAR = """You are BIE's writer. The chhaya and the soch of heading {title} ({films_note}) are written already, in {work}. Since then BIE's
lists and checks have grown, and they found the problems below. Everything else stays as it is: do not write a file anew, do
not touch a line that no problem names. The script is final; never change, drop or join a line. What you need is in this
message and in those files (kosh.json; film-<film>.txt; soch-<film>.json; banavat.json, which an earlier filling may lack).

{lists}

{soch}
{banavat}

THE TEACHER LINES of the films with a problem (line numbers are the films' own):
{lines}

THE PROBLEMS:
{problems}

Fix every one in the file it names, with small edits. Where a problem asks for something that was never written (a kaam with
a truer name, a game's second step), think about that line or point itself before you write. Reply DONE."""


THEEK = """You are BIE's writer. The form of what is to be seen in the films of heading {title} stands, and BIE's code found {kitne} things in it that are wrong. The rows they are in stand here whole, each with what is wrong and, for a line, what the teacher says on it.
Write each of these rows again, whole, in the marks it has, with only what is wrong put right; all that is right stays word for word. The script is final. What you need is in this message: open no file.

{rows}

Write {work}/theek.txt: for each row its heading ("== ... ==") as it stands here, and under it the row, all of it, without what is wrong and without the teacher's words. Then reply DONE."""
CHHOTI, CHHOTI_ROWS = 8, 10      # so few problems, in so few rows, are mended in a sitting of their own
LIST_KA = re.compile(r"not in the (?:vastu-kosh|list)|is not listed|saamaan")      # to mend these he needs the lists


def chhoti_rows(problems: list, work: Path, texts: dict) -> dict:
    """{(its file, its line's number or its teaching point): (the row as it stands, [what is wrong in it], what the teacher says)} when a few problems are left and each names its row; {} when they are many, or one of them needs more than its row to be mended."""
    from bie.brain import patra
    out: dict = {}
    if not 0 < len(problems) <= CHHOTI or any(LIST_KA.search(p) for p in problems):
        return {}
    for p in problems:
        line, point = re.match(r"(film-([\w-]+)\.txt) lines? (\d+(?:, ?\d+)*)\b", p), re.match(r"(soch-([\w-]+)\.json) baat (\S+?):", p)
        if line:
            sheet = (work / line[1]).read_text(encoding="utf-8") if (work / line[1]).exists() else ""
            for n in map(int, line[3].split(",")):
                at = patra.khand(sheet, n)
                if at is None:
                    return {}
                said = (texts.get(line[2]) or [])[n - 1:n]
                out.setdefault((line[1], str(n)), (sheet[at[0]:at[1]].strip(), [], said[0] if said else ""))[1].append(p)
        elif point:
            form, _ = read_json(work / point[1], point[1])
            baat = next((b for b in (form or {}).get("baatein") or [] if isinstance(b, dict) and str(b.get("point")) == point[3]), None)
            if baat is None:
                return {}
            out.setdefault((point[1], point[3]), (json.dumps(baat, ensure_ascii=False), [], ""))[1].append(p)
        else:
            return {}
    return out if len(out) <= CHHOTI_ROWS else {}


def chhoti_task(rows: dict, work: Path, title: str) -> str:
    said = lambda key, row: f"== {key[0]} {key[1]} ==\n" + "".join(f"WRONG: {w}\n" for w in row[1]) + (f"THE TEACHER SAYS: {row[2]}\n" if row[2] else "") + row[0]
    return THEEK.format(title=title, kitne=sum(len(r[1]) for r in rows.values()), work=work, rows="\n\n".join(said(k, r) for k, r in rows.items()))


def chhoti_lagao(rows: dict, work: Path) -> int:
    """What he wrote (``theek.txt``) put in the place of the rows that were asked for, and of no others; how many were."""
    from bie.brain import patra
    path, done = work / "theek.txt", 0
    parts = re.split(r"^== *(\S+) +(\S+) *==[ \t]*$", path.read_text(encoding="utf-8"), flags=re.M) if path.exists() else []
    path.unlink(missing_ok=True)
    for file, key, new in zip(parts[1::3], parts[2::3], parts[3::3]):
        new = "\n".join(x for x in new.strip().splitlines() if not re.match(r"(?:WRONG|THE TEACHER SAYS):|```", x)).strip()
        if (file, key) not in rows or not new:
            continue
        if file.startswith("film-"):
            sheet = (work / file).read_text(encoding="utf-8")
            at = patra.khand(sheet, int(key))
            if at is None or patra.khand(new, int(key)) != (0, len(new)):      # one row, and that one
                continue
            (work / file).write_text(sheet[:at[0]] + new + "\n" + sheet[at[1]:], encoding="utf-8")
        else:
            try:
                baat = json.loads(new)
            except ValueError:
                continue
            form = json.loads((work / file).read_text(encoding="utf-8"))
            if not isinstance(baat, dict) or str(baat.get("point")) != key:
                continue
            form["baatein"] = [baat if isinstance(b, dict) and str(b.get("point")) == key else b for b in form["baatein"]]
            (work / file).write_text(json.dumps(form, ensure_ascii=False, indent=1), encoding="utf-8")
        done += 1
    return done


def brief_lists(lists: dict) -> str:
    """The sawaal-suchi in short: every closed list with what each name is and what BIE's code does with it, the fields,
    and what code works out itself."""
    out = []
    for key, what, does in (("kaam", "pehchaan", "code"), ("shape", "pehchaan", "code"), ("scale", "pehchaan", "look"),
                            ("kriya", "bie", "")):
        rows = [f"  {e['naam']}: {e.get(what, '')}" + (f" | BIE: {e[does]}" if does and e.get(does) else "")
                for e in lists.get(key) or []]
        out.append(f"{key.upper()} (only these names):\n" + "\n".join(rows))
    out.append("LINE FIELDS (the things, the movement with its word, and what is seen are the line's moments, below):\n" +
               "\n".join(f"  {f['khana']} ({f['kab']}): {f['jawab']}" for f in lists.get("line") or [] if f["khana"] not in PAL_SE))
    out.append("WORLD FIELDS (duniya: naam, scale, jagahen, cheezon_ki_jagah, misaal_ka_mel, peeche_chalti):\n" +
               "\n".join(f"  {f['khana']}: {f['jawab']}" for f in lists.get("duniya") or []))
    out.append("VASTU-KOSH FIELDS (naam, asli_shakal, rang, hilte_hisse, duniya, scale, asli_naap; smiles and sutra for a "
               "molecule): " +
               "; ".join(lists.get("vastu_kosh") or []))
    out.append("BIE'S CODE WORKS THESE OUT ITSELF (never tag them):\n" +
               "\n".join(f"  {c['cheez']}: from {c['kahan_se']}" for c in lists.get("code_khud") or []))
    return "\n\n".join(out)


def soch_task(lists: dict, model: dict | None, example_name: str, course: str = "") -> str:
    """The soch's part of the task: what each field asks, the learner's moves and the notes' boxes, an example of another
    heading, and how to ask the heading's motion model when it has one."""
    from bie.brain import aatma, bal_film, lewis_film, patra, sawaal, soch_karo
    from bie.brain.saancha import gati, kanoon
    path = sawaal.NAMUNA_TAGS / f"soch-{example_name}.json"
    rows = {key: "\n".join(f"  {e['naam']}: {e.get('pehchaan', '')}" for e in lists.get(key) or []) for key in ("chaal", "khaana")}
    example = "(none)"
    if example_name and path.exists():
        data = json.loads(path.read_text(encoding="utf-8"))
        said = {r["n"] for r in data["lines"]}
        tagged = [r for r in json.loads((sawaal.NAMUNA_TAGS / f"{example_name}.json").read_text(encoding="utf-8"))["lines"] if r["n"] in said]
        example = patra.likho(tagged, data["lines"]) + json.dumps({"baatein": data["baatein"]}, ensure_ascii=False, separators=(",", ":"))
    return SOCH.format(lists=f"CHAAL (only these names):\n{rows['chaal']}\n\nKHAANA (only these names):\n{rows['khaana']}",
                       amount=", ".join(e["naam"] for e in lists.get("kriya") or [] if e.get("kitna")),
                       example_name=example_name or "-", example=example,
                       model=(SOCH_MODEL.format(model=gati.puchne_ke_tareeke(model)) if model else "") + SOCH_NAAP.format(
                           cards=soch_karo.card_suchi(course), curve=GATI_CURVE if model else BINDU_CURVE, shape=GATI_SHAPE if model else BINDU_SHAPE.format(laws=kanoon.bolo())) +
                       (bal_film.TASK if aatma.subject_of(course) in ("physics", "chemistry") else "") + (lewis_film.TASK if aatma.subject_of(course) == "chemistry" else ""))


def banavat_task() -> str:
    """The ask for what a thing is made of, with the structures BIE holds already and their parts' names."""
    from bie.brain.saancha import banavat
    return BANAVAT.format(held="; ".join(f"{b['cheez']} ({', '.join(h['naam'] for h in b['hisse'])})" for b in banavat.ghar()) or "(none)")


def held(film_id: str) -> list:
    """The repository paths a tagger of this film may not read: its golden film with the files that describe it, and
    example tags of the same heading."""
    import vm_claude_film
    from bie.brain import sawaal
    paths = list(vm_claude_film.held(film_id))
    name = vm_claude_film.golden_of(film_id) or (film_id[1:].replace("-", ".") if film_id.startswith("h") else film_id)
    own = sawaal.NAMUNA_TAGS / f"{name}.json"
    if own.exists() and own.resolve() not in {p.resolve() for p in paths}:   # the film stage holds it too (golden film)
        paths.append(own)
    return paths


def example_for(hold: list) -> tuple:
    """(name, text) of the example chhaya the writer learns from: the golden's, unless it is held from this heading. Its things and
    worlds as they are written, its lines as a sheet's rows, each with its own movement only (it was tagged before moments were)."""
    from bie.brain import patra, sawaal
    held_paths = {Path(p) for p in hold}
    for name in EXAMPLES:
        path = sawaal.NAMUNA_TAGS / f"{name}.json"
        if path.exists() and path not in held_paths:
            data = json.loads(path.read_text(encoding="utf-8"))
            only = [{"n": r["n"], "pal": [{"shabd": r.get("shabd") or "", "cheez": (r.get("cheezein") or [""])[0], "kriya": r.get("kriya") or "", "dikhe": r.get("dekhna") or ""}]}
                    for r in data["lines"]]
            return name, (json.dumps({k: data[k] for k in ("vastu_kosh", "duniya")}, ensure_ascii=False, separators=(",", ":")) +
                          "\nIts lines (tagged before moments were written, so each has only its own movement; yours has every moment):\n" + patra.likho(data["lines"], only))
    return "", "(none)"


def command(task: str, work: Path, *, binary: str, env: dict, session: str = "", hold=(), model: str = "",
            effort: str = "") -> list:
    """The Claude Code call: write, edit and read back only in the work folder, no command and no other file; the
    machine's secrets and the held paths refused. ``model`` and ``effort`` default to the script writer's (TG-1)."""
    import vm_claude
    refused = vm_claude.refused(env)
    for path in hold:
        refused += [f"Read(/{path}/**)", f"Read(/{path})"]
    cmd = [binary, "-p", task, "--model", model or vm_claude.MODEL, "--effort", effort or vm_claude.EFFORT,
           "--output-format", "stream-json", "--verbose",
           "--permission-mode", "dontAsk", "--add-dir", str(work),
           "--allowedTools", f"Read(/{work}/**)", f"Write(/{work}/**)", f"Edit(/{work}/**)",
           "--disallowedTools", *refused]
    if session:
        cmd += ["--resume", session]
    return cmd


def line_texts(question: dict) -> list:
    return [line if isinstance(line, str) else line.get("roman") or "" for line in question.get("teacher_lines") or []]


def line_points(question: dict) -> list:
    """The script's teaching point of each line ("2.2-k10"), "" where a line carries none."""
    return ["" if isinstance(line, str) else str(line.get("point") or "") for line in question.get("teacher_lines") or []]


def lines_md(question: dict) -> str:
    out = []
    for n, line in enumerate(question.get("teacher_lines") or [], 1):
        text = line if isinstance(line, str) else line.get("roman") or ""
        note = "" if isinstance(line, str) else str(line.get("note") or "")
        point = "" if isinstance(line, str) else str(line.get("point") or "")
        out.append(f"{n}. " + (f"[{point}] " if point else "") + text + (f"\n   ({note})" if note else ""))
    return "\n".join(out) + "\n"


def film_id_of(question: dict) -> str:
    return str(question.get("film_id") or question.get("id") or "")


def heading_lines(questions: list) -> str:
    """Every film's teacher lines with its screen notes, film by film."""
    return "\n".join(f"== {film_id_of(q)}: {(q.get('heading') or {}).get('title') or ''} ({len(line_texts(q))} lines) ==\n"
                     + lines_md(q) for q in questions)


def read_json(path: Path, label: str) -> tuple:
    if not path.exists():
        return None, [f"{label} was not written"]
    try:
        return json.loads(path.read_text(encoding="utf-8")), []
    except json.JSONDecodeError as exc:
        return None, [f"{label} is not JSON: {exc}"]


def read_chhaya(work: Path, films: list) -> tuple:
    """(kosh, {film: lines}, {film: its soch}, problems reading them): each film's sheet of rows (``bie.brain.patra``) and what its
    teaching points are, made into the two forms every check and every later stage reads."""
    from bie.brain import patra
    kosh, problems = read_json(work / "kosh.json", "kosh.json")
    parts, thought = {}, {}
    for film in films:
        sheet = work / patra.naam(film)
        lines = []
        if sheet.exists():
            parts[film], own, wrong = patra.padho(sheet.read_text(encoding="utf-8"), film)
            lines = own["lines"]
            problems += [f"{patra.naam(film)} {w}" for w in wrong]
        else:
            problems.append(f"{patra.naam(film)} was not written")
        part, more = read_json(work / f"soch-{film}.json", f"soch-{film}.json")
        problems += more
        if isinstance(part, dict):
            thought[film] = dict(part, lines=lines)
        elif part is not None:
            problems.append(f"soch-{film}.json is not an object")
    return kosh, parts, thought, problems


def saamaan_kosh(kosh, thought: dict):
    """The kosh with every thing of the measuring worlds that the writer listed only in a film's ``saamaan`` (or named in its ``bal``): it is drawn by code from its card, and
    is known by that list. (11.6, 29 December 2026: told that an arrow stood nowhere, he listed it, and was then told seven times that the kosh
    did not know it; the rounds ran out on it and three games were never asked.)"""
    from bie.brain import soch_karo, vastu
    if not isinstance(kosh, dict) or not isinstance(kosh.get("vastu_kosh"), list):
        return kosh
    seen, more, cards, worlds = {str(t.get("naam") or "").strip() for t in kosh["vastu_kosh"] if isinstance(t, dict)}, [], vastu.cards(), {str(w.get("naam") or "") for w in kosh.get("duniya") or [] if isinstance(w, dict)}
    for t in thought.values():
        for world, things in (t.get("saamaan") or {}).items() if isinstance(t.get("saamaan"), dict) else ():
            for one in things if isinstance(things, list) else ():
                naam = str(one.get("naam") or "").strip() if isinstance(one, dict) else ""
                card = cards.get(str(one.get("card") or "")) if naam else None
                if card and naam not in seen and world in worlds:
                    seen.add(naam)
                    more.append({"naam": naam, "asli_shakal": card["kya"].split(";")[0][:120], "rang": "apna", "hilte_hisse": "form ke hisaab se", "duniya": world, "scale": "abstract", "asli_naap": "nahi (naap ki cheez)"})
        for mod, world, spec in [(mod, w, x) for key, mod in soch_karo.APNE.items() if isinstance(t.get(key), dict) for w, x in t[key].items() if isinstance(x, dict) and w in worlds]:      # and every name that a run of forces, a molecule is called by in the lines
            try:
                called = mod.kosh_naam(spec)
            except Exception:                            # a model that cannot stand: its own check says why
                continue
            for naam, kya in called.items():
                if naam not in seen:
                    seen.add(naam)
                    more.append({"naam": naam, "asli_shakal": kya[:120], "rang": "apna", "hilte_hisse": "model ke hisaab se", "duniya": world, "scale": "abstract", "asli_naap": "nahi (naap ki cheez)"})
    return dict(kosh, vastu_kosh=[*kosh["vastu_kosh"], *more]) if more else kosh


def kahan(problem: str, films: list) -> str:
    """A problem of a teacher line named with the sheet that line stands in."""
    from bie.brain import patra
    m = re.match(r"(?:lines-|soch-)?([\w-]+?)(?:\.json)? (lines?\b.*)", problem, re.S)
    return f"{patra.naam(m.group(1))} {m.group(2)}" if m and m.group(1) in films else problem


def _saaf(line: str) -> str:
    return " ".join(re.findall(r"\w+", str(line).lower()))


def naye_ank(old: list, new: list) -> tuple:
    """({an old line's number: the number of the same line now}, {an old line that was changed: the first line in its place}). A script in which one line was made two must not cost the film the
    thinking of the thirty lines after it (31 December 2026: "greater redox potential" said both ways)."""
    import difflib
    wahi, badli = {}, {}
    for op, a, b, c, d in difflib.SequenceMatcher(None, [_saaf(x) for x in old], [_saaf(x) for x in new], autojunk=False).get_opcodes():
        for i in range(a, b):
            if op == "equal":
                wahi[i + 1] = c + i - a + 1
            else:
                badli[i + 1] = min(c + i - a, d - 1) + 1 if d > c else min(c, len(new) - 1) + 1
    return wahi, badli


def sarkao(tags: dict, thought: dict, old: list, new: list) -> tuple:
    """(tags, thought) of a film whose script has changed, laid on the lines as they are now: each line that stands keeps its row under its new number, a changed line has none and is asked for."""
    wahi, badli = naye_ank(old, new)
    rows = lambda some: [dict(r, n=wahi[r["n"]]) for r in some or [] if isinstance(r, dict) and r.get("n") in wahi]
    line = lambda x: dict(x, n=wahi.get(x["n"], badli.get(x["n"], x["n"]))) if isinstance(x, dict) and isinstance(x.get("n"), int) else x
    points = [{k: [line(x) for x in v] if k in ("kyun", "galat") and isinstance(v, list) else v for k, v in b.items()} for b in thought.get("baatein") or []]
    return dict(tags, lines=rows(tags.get("lines"))), dict(thought, lines=rows(thought.get("lines")), **({"baatein": points} if thought.get("baatein") is not None else {}))


def pichhla(base: str, work: Path, films: list, read, texts: dict | None = None) -> list:
    """An earlier filling put back as the files its writer writes (kosh.json, film-, soch-), so that only what a newer check
    finds is written again. Returns the films it held. A chapter's form is hours of writing; a better check must not cost
    them twice (27 December 2026). ``texts``: each film's lines as the script has them now; where they are other lines than
    the filling was written for, only those are asked for (``sarkao``)."""
    from bie.brain import patra

    def maybe(name):
        try:
            return read(base, name)
        except (Exception, SystemExit):              # not there: a web address answers with an HTTP error, a folder with its own
            return {}
    bundle, soch = maybe("chhaya.json"), read(base, "soch.json")
    held, kosh = [], {}
    made_of = maybe("banavat.json")
    if made_of:
        (work / "banavat.json").write_text(json.dumps(made_of, ensure_ascii=False, indent=1), encoding="utf-8")
    for film in films:
        tags, thought = ((bundle.get("films") or {}).get(film) or {}).get("tags") or maybe(f"tags-{film}.json"), (soch.get("films") or {}).get(film)      # a run that stopped before its bundle was written still left each film's tags (ph28, 28 December 2026)
        if not tags or not thought:
            continue
        old = [str((x.get("roman") if isinstance(x, dict) else x) or "") for x in ((bundle.get("films") or {}).get(film) or {}).get("lines") or []]
        if old and (texts or {}).get(film) and [_saaf(x) for x in old] != [_saaf(x) for x in texts[film]]:
            tags, thought = sarkao(tags, thought, old, texts[film])
        held.append(film)
        if not kosh:
            kosh = {"schema": "bie.chhaya-kosh/1", "heading": tags.get("heading") or "",
                    "vastu_kosh": [{k: v for k, v in thing.items() if k != "id"} for thing in tags.get("vastu_kosh") or []],
                    "duniya": tags.get("duniya") or []}
        (work / patra.naam(film)).write_text(patra.likho(tags.get("lines") or [], thought.get("lines") or []), encoding="utf-8")
        (work / f"soch-{film}.json").write_text(json.dumps({k: v for k, v in thought.items() if k != "lines"}, ensure_ascii=False, indent=1), encoding="utf-8")
    if kosh:
        (work / "kosh.json").write_text(json.dumps(kosh, ensure_ascii=False, indent=1), encoding="utf-8")
    return held


class Saath:
    """The work that follows a right form, done at once where one piece does not need another (1 January 2027: eleven readings of the notes, the voice's words, the screen's English and the orders for the pictures of 11.2 stood in one line for twelve and a half of its
    28.6 minutes, each waiting for an answer from far away). ``kaam(name, do, after)``: ``do`` begins when all of ``after`` have ended, well or not. What goes wrong in one is written in ``summary`` under its name and stops no other; how long each took is in
    ``summary["samay"]``."""

    def __init__(self, summary: dict, saath: int):
        from concurrent.futures import ThreadPoolExecutor
        self.summary, self.pool, self.hai = summary, ThreadPoolExecutor(max_workers=12) if saath > 1 else None, {}
        summary.setdefault("samay", {})

    def kaam(self, naam: str, karo, baad=()) -> None:
        pehle = [self.hai[b] for b in baad if b in self.hai]

        def ek():
            for p in pehle:
                p.result()
            shuru = time.time()
            try:
                got = karo()
                if got is not None:
                    self.summary[naam] = got
            except (Exception, SystemExit) as exc:       # the plan's limit too: what stands stands, and whoever needed this asks for it himself, as before
                self.summary[naam] = {"error": f"{type(exc).__name__}: {str(exc)[:200]}"}
            self.summary["samay"][naam] = round((time.time() - shuru) / 60, 1)
        if self.pool:
            self.hai[naam] = self.pool.submit(ek)
        else:
            ek()

    def khatm(self) -> None:
        for f in self.hai.values():
            f.result()
        if self.pool:
            self.pool.shutdown()


def ek_saath(kaam: list) -> list:
    """What each of these gives, in their order; they are done at once when more than one sitting is allowed (``SAATH``: how many of them really sit is counted where the writer is called)."""
    if len(kaam) < 2 or SAATH < 2:
        return [k() for k in kaam]
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=len(kaam)) as pool:
        return [f.result() for f in [pool.submit(k) for k in kaam]]


def likh_do(path: Path, data: dict) -> None:
    """A file that another sitting may be reading at this moment: it is there whole, as it was or as it is."""
    import os
    half = path.with_name(path.name + ".adha")
    half.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(half, path)


def tasveer_kaam(work: Path, out: Path, course: str, before: str = "", *, client=None, model: str = "", look=None) -> dict:
    """The heading's pictures, drawn and placed now that they are ordered (``vm_khel_tasveer``, the stage ``tasveer`` of its own until 1 January 2027: a heading waited there for somebody to lay a second job). ``before``: the run this one goes on from, whose
    pictures stay where their order is the same. It reads a copy of the work folder as it stands, and writes ``chitra/``, ``dabbe/``, ``pictures/`` and their maps into ``out``."""
    import types
    import vm_claude_film
    import vm_khel_tasveer
    import vm_studio
    if client is None:
        from bie.model_gateway.live.codex_client import DEFAULT_MODEL, CodexExecClient
        client, model = CodexExecClient(), model or DEFAULT_MODEL
    nahi = vm_claude_film.cannot_draw(client)
    if nahi:
        return {"status": "stopped: codex cannot draw", "problems": nahi}
    source, said = out / "tasveer-se", {}
    shutil.rmtree(source, ignore_errors=True)
    source.mkdir(parents=True)
    for name in PUBLISH:                                  # not the whole folder: other sittings are writing in it
        if (work / name).exists():
            shutil.copy(work / name, source / name)
    if before:                                            # what an earlier run drew from the same words lies in that run
        names = ["chitra-maps.json", "dabbe-hain.json"]
        for p in (vm_studio.maybe_json(str(source), "chitra.json") or {}).get("pictures") or []:
            names += [f"chitra/{p['id']}.jpg", *(f"chitra/{h}.jpg" for h in _haalat_naam(p))]
        names += [f"dabbe/{c['id']}.webp" for c in (vm_studio.maybe_json(str(source), "dabbe.json") or {}).get("chitra") or []]
        names += [f"pictures/{x}" for x in _khel_naam(source)]
        for name in names:
            try:
                data = vm_studio.read_bytes(before, name)
            except Exception:                             # not drawn then
                continue
            (source / name).parent.mkdir(parents=True, exist_ok=True)
            (source / name).write_bytes(data)
    try:
        vm_khel_tasveer.run(types.SimpleNamespace(from_run=str(source), course=course), client, model, out, said, look=look)
    except RuntimeError as exc:                           # a heading whose lines and games need no picture of their own
        if "no slip that asks for a picture" not in str(exc):
            raise
        return {"status": "ok", "ordered": 0}
    finally:
        shutil.rmtree(source, ignore_errors=True)
    return said


def _haalat_naam(picture: dict) -> list:
    from bie.brain import chitra_haalat
    have = [k for k, h in chitra_haalat.sab(picture) if h.get("hai")]
    return [*(chitra_haalat.naam(picture["id"], k) for k in have), *(chitra_haalat.raah_naam(picture["id"], a, b, kadi) for a, b in (chitra_haalat.raahen(picture.get("kab") or {}, have) if have else []) for kadi in range(1, chitra_haalat.RAAH_TAK + 1))]      # and those half-way between two of them


def _khel_naam(source: Path) -> list:
    """The pictures that the heading's games ask for, by file name."""
    import khel_tasveer
    try:
        return [f"{row[0]}.png" for sid, kind, slip in khel_tasveer.slips(source) for row in khel_tasveer.hukm(sid, kind, slip)] + [f"{row[0]}.png" for row in khel_tasveer.sharir_hukm(source)]
    except Exception:
        return []


def shabd_kaam(ask, work: Path, title: str, questions: list, before: dict) -> dict:
    """shabd.json: how the words BIE's voice list lacks are said, and the English of the lines whose script has none, asked once for all the films of the heading. ``before``: what an earlier run of it was told."""
    from bie.brain import bolo_kosh
    lines = [x for q in questions for x in line_texts(q) if x]
    have = {"bolo": dict(before.get("bolo") or {}), "english": {k: v for k, v in (before.get("english") or {}).items() if k in lines}}
    own = {str(x.get("roman")): x["english"] for q in questions for x in q.get("teacher_lines") or [] if isinstance(x, dict) and x.get("english")}
    task, words, rows = bolo_kosh.poochho(lines, title, work, {**own, **have["english"]}, have["bolo"])
    out, sitting, bad = {"words": len(words), "english": len(rows), "calls": 0}, "", []
    while task and out["calls"] < 2:
        (work / "shabd.json").unlink(missing_ok=True) if not out["calls"] else None
        sitting, _ = ask(task, sitting)
        out["calls"] += 1
        got, bad = bolo_kosh.parkho(read_json(work / "shabd.json", "shabd.json")[0], words, rows)
        if not bad:
            break
        task = bolo_kosh.PHIR.format(work=work, problems="\n".join(f"- {b}" for b in bad[:60]))
    if out["calls"]:
        have["bolo"].update(got["bolo"])
        have["english"].update(got["english"])
    if have["bolo"] or have["english"]:
        (work / "shabd.json").write_text(json.dumps({"schema": "bie.shabd-heading/1", **have}, ensure_ascii=False, indent=1), encoding="utf-8")
    return {**out, **({"baaki": bad[:40]} if bad else {})}


def parda_kaam(ask, work: Path, title: str, questions: list, tags: dict, drawn: dict, before: dict) -> dict:
    """What will be read on the screen in the heading's films, in English (``bie/brain/parda_bhasha.py``, NIYAM TG-214), put into shabd.json ("parda"): asked once for all of them. ``drawn``: {film: what code wrote of its measuring worlds}; ``before``: what an
    earlier run was told. A film asks for itself only what it has that is not here."""
    import copy
    from bie.brain import chhaya_film, chitra_suchi, parda_bhasha
    slips, rows, nahi = read_json(work / "khel-dhaara.json", "khel-dhaara.json")[0] or {}, [], []
    for q in questions:
        lines = [{"roman": x} for x in line_texts(q)]
        shots, karo = [], (drawn.get(q["id"]) or {}).get("karo") or {}
        try:
            shadow = chhaya_film.close_ups(copy.deepcopy(tags[q["id"]]))
            shots = chitra_suchi.bina_tasveer(shadow, lines).ghar_ke_shots
        except Exception as exc:                         # its film asks for its own then
            nahi.append(f"{q['id']}: {type(exc).__name__}: {str(exc)[:120]}")
        rows += parda_bhasha.form_ke(shots, karo, duniya=[d.get("naam") for d in tags[q["id"]].get("duniya") or [] if d.get("naam")])
    rows += parda_bhasha.form_ke(parchi=[r.get("parchi") or {} for r in slips.get("khel") or []])
    shabd = read_json(work / "shabd.json", "shabd.json")[0] or {"schema": "bie.shabd-heading/1"}
    have = {k: v for k, v in (before.get("parda") or {}).items()}
    left = [x for x in dict.fromkeys(rows) if x not in have and not (shabd.get("english") or {}).get(x)]
    out, sitting, bad = {"texts": len(set(rows)), "asked": len(left), "calls": 0}, "", []
    task = parda_bhasha.poochho(left, title, work) if left else ""
    while task and out["calls"] < 2:
        (work / "parda.json").unlink(missing_ok=True) if not out["calls"] else None
        sitting, _ = ask(task, sitting)
        out["calls"] += 1
        got, bad = parda_bhasha.parkho(read_json(work / "parda.json", "parda.json")[0], left)
        have.update(got)
        task = parda_bhasha.PHIR.format(work=work, problems="\n".join(f"- {b}" for b in bad[:60])) if bad else ""
    (work / "parda.json").unlink(missing_ok=True)
    if have:
        (work / "shabd.json").write_text(json.dumps({**shabd, "parda": have}, ensure_ascii=False, indent=1), encoding="utf-8")
    return {**out, **({"baaki": bad[:40]} if bad else {}), **({"nahi": nahi} if nahi else {})}


def panna_kaam(ask, work: Path, title: str, section: str, questions: list, thought: dict, before: dict) -> dict:
    """What will be read on the notes' pages of the heading's films, in English (``bie/brain/panna_bhasha.py``, NIYAM TG-214), put beside the films' own words in shabd.json ("parda"): asked once for all of them. A page asks for itself only what it has that is
    not here: the names on its pictures, what can be asked of its world."""
    from bie.brain import kitab_panna, panna_bhasha
    from bie.brain.kyun_gehra import lagao
    rows, nahi = [], []
    for q in questions:
        t = thought.get(q["id"]) or {}
        try:
            rows += kitab_panna.likha(lagao(t.get("baatein") or [], t.get("gehra"), q["id"]), line_texts(q), heading=f"{section} {(q.get('heading') or {}).get('title') or title}".strip())
        except Exception as exc:                         # its page asks for its own then
            nahi.append(f"{q['id']}: {type(exc).__name__}: {str(exc)[:120]}")
    shabd = read_json(work / "shabd.json", "shabd.json")[0] or {"schema": "bie.shabd-heading/1"}
    have = {**(before.get("parda") or {}), **(shabd.get("parda") or {})}
    rows = list(dict.fromkeys(rows))
    left = [x for x in rows if x not in have]
    out, sitting, bad = {"texts": len(rows), "asked": len(left), "calls": 0}, "", []
    task = panna_bhasha.poochho(left, f"{section} {title}".strip(), work) if left else ""
    while task and out["calls"] < 2:
        (work / "parda.json").unlink(missing_ok=True) if not out["calls"] else None
        sitting, _ = ask(task, sitting)
        out["calls"] += 1
        got, bad = panna_bhasha.parkho(read_json(work / "parda.json", "parda.json")[0], left)
        have.update(got)
        task = panna_bhasha.PHIR.format(work=work, problems="\n".join(f"- {b}" for b in bad[:60])) if bad else ""
    (work / "parda.json").unlink(missing_ok=True)
    if have:
        (work / "shabd.json").write_text(json.dumps({**shabd, "parda": have}, ensure_ascii=False, indent=1), encoding="utf-8")
    return {**out, **({"baaki": bad[:40]} if bad else {}), **({"nahi": nahi} if nahi else {})}


def padhne_wale(rows: list, work: Path, naam: str = "padh") -> list:
    """[(the entries one reader judges, the folder he writes in)]: each has a folder of his own when there is more than one, for they sit at once."""
    parts = [rows[i:i + GEHRA_EK_BAAR] for i in range(0, len(rows), GEHRA_EK_BAAR)]
    if len(parts) < 2:
        return [(some, work) for some in parts]
    out = [(some, work / f"{naam}-{i}") for i, some in enumerate(parts, 1)]
    for _, ghar in out:
        ghar.mkdir(exist_ok=True)
    return out


def gehra_kaam(ask, work: Path, title: str, thought: dict, texts: dict, book: str, sawaal: list, course: str = "") -> dict:
    """The deeper layer under every KYUN of the notes, and a second reader's judgement of every sentence of theirs (``bie/brain/kyun_gehra.py``). What an earlier run was told of a
    sentence that still stands is kept. Puts it into each film's thought ("gehra") and writes gehra.json, the whole account; returns what the summary says of it."""
    from bie.brain import kyun_gehra as kg
    cards = kg.rows(thought, texts)
    kept = kg.abhi(cards, {k: v for t in thought.values() for k, v in (t.get("gehra") or {}).items()}, course)
    left, known = [r for r in cards if r["id"] not in kept], "\n".join([book, *[x for t in texts.values() for x in t]])
    out = {"cards": len(cards), "kyun": sum(r["kism"] == "kyun" for r in cards), "kept": len(kept), "calls": 0}
    if not left:
        return out
    entries, sitting, bad = {}, "", []

    def likhwao(task: str, name: str, parkho, phir: str = "", sit: str = "", hold=(), work: Path = work) -> tuple:
        """One thing asked and read; what code finds in it is sent back twice."""
        (work / name).unlink(missing_ok=True)
        got = None
        for _ in range(GEHRA_BAAR if phir else 1):
            sit, _u = ask(task, sit, hold)
            out["calls"] += 1
            got = parkho(read_json(work / name, name)[0])
            if not got[-1]:
                break
            task = phir.format(work=work, problems="\n".join(f"- {b}" for b in got[-1][:80]))
        return got, sit
    mine, giraye = [r for r in left if r["kism"] == "kyun"] + kg.bina_lagta(left), {}
    if mine:
        (entries, bad), sitting = likhwao(kg.poochho(left, title, work, book, sawaal), "gehra.json", lambda got: kg.parkho(got, mine, known, course), kg.PHIR)
        raw = read_json(work / "gehra.json", "gehra.json")[0] or {}
        raw = {**(raw.get("galat") or {}), **(raw.get("kyun") or {})}
        giraye = {r["id"]: {"likha": raw.get(r["id"]), "kyun": [b for b in bad if b.startswith(r["id"])]} for r in mine if r["id"] not in entries}      # what code let through to nobody: kept as evidence, with why
    to_read = [r for r in left if r["kism"] != "kyun" or r["id"] in entries]
    chhupa = [work / n for n in ("gehra.json", "gehra-sudhaar.json", *[p.name for p in work.glob("soch*.json")], *[p.name for p in work.glob("film-*")])]      # he does not see how it was thought

    def padhwao(rows: list) -> dict:
        said: dict = {}
        for (got, miss), _s in ek_saath([lambda some=some, ghar=ghar: likhwao(kg.jaanch_poochho(some, {**entries, **naya}, title, ghar, book), "gehra-jaanch.json", lambda g: kg.jaanch_parkho(g, some), kg.PHIR.replace("gehra.json", "gehra-jaanch.json"), "", chhupa, ghar)
                                         for some, ghar in padhne_wale(rows, work)]):
            said.update(got)
            bad.extend(miss)
        return said
    naya: dict = {}
    faisle = padhwao(to_read)
    pehla = dict(faisle)
    sent, rakha = [r for r in to_read if (faisle.get(r["id"]) or {}).get("faisla") in ("kachcha", "galat")], {}
    for _ in range(GEHRA_PHIR):                                    # what the reader finds in the mended sentence is a new word of his: the writer hears that too (11.6's own KYUN fell out unanswered, 31 December 2026)
        if not sent:
            break
        abhi = {**entries, **naya}
        (theek, why, more), sitting = likhwao(kg.sudhaar_poochho(sent, abhi, faisle, title, work), "gehra-sudhaar.json", lambda got, sent=sent, abhi=abhi: kg.sudhaar_parkho(got, sent, abhi, known, course), kg.PHIR.replace("gehra.json", "gehra-sudhaar.json"), sitting)
        bad += more
        badle = [r for r in sent if r["id"] in theek]
        naya.update(theek), rakha.update(why)
        faisle.update(padhwao(badle))
        sent = [r for r in badle if (faisle.get(r["id"]) or {}).get("faisla") in ("kachcha", "galat")]
    baki = [r for r in to_read if (faisle.get(r["id"]) or {}).get("faisla") in ("kachcha", "galat")]
    if baki:                                                       # the two still differ: a teacher who sits down fresh writes it as he would sign it, and one more reads that
        abhi = {**entries, **naya}
        (theek, more), _s = likhwao(kg.dastakhat_poochho(baki, abhi, faisle, rakha, title, work, book), "gehra-dastakhat.json", lambda got: kg.dastakhat_parkho(got, baki, abhi, known, course), kg.PHIR.replace("gehra.json", "gehra-dastakhat.json"), "", chhupa)
        bad += more
        if theek:
            dusra = {i: faisle[i] for i in theek}
            chhupa.append(work / "gehra-dastakhat.json")
            naya.update(theek)
            faisle.update(padhwao([r for r in baki if r["id"] in theek]))
            out["dastakhat"] = {i: {"pehle_kaha": v, "ab": (faisle.get(i) or {}).get("faisla", "")} for i, v in dusra.items()}
    entries.update(naya)
    entries = kg.srot_lagao(entries, faisle, course)
    chhoda = {i: v for i, v in faisle.items() if v["faisla"] != "sahi"}      # still two minds: its deeper layer stays out, and the sentence is named here
    for r in to_read:
        if r["id"] not in entries and (faisle.get(r["id"]) or {}).get("faisla") == "sahi":
            entries[r["id"]] = {}
    keep = {**kept, **kg.rakho(left, entries, faisle, chhoda)}
    for film, t in thought.items():
        t["gehra"] = {r["id"]: keep[r["id"]] for r in cards if r["film"] == film and r["id"] in keep}
    first = [v["faisla"] for v in pehla.values()]
    out |= {"gehre": sum(bool(v.get("aur")) for v in keep.values()), "pehli_nazar": {f: first.count(f) for f in kg.FAISLA}, "badle": len(naya), "vivaad": [{"id": i, **v, **({"jawab": rakha[i]} if i in rakha else {})} for i, v in chhoda.items()], "giraye": len(giraye)}
    (work / "gehra.json").write_text(kg.dump({"schema": kg.SCHEMA, "heading": title, "films": {f: t["gehra"] for f, t in thought.items()}, "pehli_nazar": {i: v for i, v in pehla.items() if v["faisla"] != "sahi"}, "rakha": rakha, "ginti": out, **({"giraye": giraye} if giraye else {}),
                                               **({"vivaad_likha": {i: entries[i] for i in chhoda if entries.get(i)}} if chhoda else {})}), encoding="utf-8")
    return {**out, **({"baaki": bad[:40]} if bad else {})}


def shak_kaam(ask, work: Path, title: str, thought: dict, tags: dict, texts: dict, book: str, course: str = "") -> dict:
    """The doubts a learner will have at the heading's films, with their answers (``bie/brain/shak.py``, NIYAM TG-225): asked once of the writer, read by one who did not write them, and only what he calls exactly true goes into the film's thought ("shak"). A film whose lines are
    as they were keeps those it has."""
    import hashlib
    from bie.brain import kyun_gehra as kg, shak
    mark = lambda film: hashlib.sha256("\n".join(texts[film]).encode("utf-8")).hexdigest()[:16]
    films = {f: {"lines": texts[f], "cheezein": shak.cheezein(tags[f], texts[f]), "ready": [e["q"] for e in (thought[f].get("gehra") or {}).values() if e.get("q")] + [str(x.get("soch")) for b in thought[f].get("baatein") or [] for x in b.get("galat") or [] if x.get("soch")]}
             for f in thought if f in tags and (thought[f].get("shak") or {}).get("lines") != mark(f)}
    out = {"films": len(films), "kept": len(thought) - len(films), "calls": 0}
    if not films:
        return out
    known, tolis, doubts, bad = "\n".join([book, *[x for t in texts.values() for x in t]]), [[]], {}, []
    for f in films:                                       # films that sit together: as many as hold SHAK_LINES lines, and one at least
        if tolis[-1] and sum(len(films[x]["lines"]) for x in tolis[-1]) + len(films[f]["lines"]) > SHAK_LINES:
            tolis.append([])
        tolis[-1].append(f)

    def likho(k: int, mine: dict) -> tuple:
        ghar = work if len(tolis) < 2 else work / f"shak-{k}"
        ghar.mkdir(exist_ok=True)
        (ghar / "shak.json").unlink(missing_ok=True)
        sitting, task, got, wrong, calls = "", shak.poochho(mine, title, ghar, book), {}, [], 0
        while task and calls < 2:
            sitting, _ = ask(task, sitting)
            calls += 1
            got, wrong = shak.parkho(read_json(ghar / "shak.json", "shak.json")[0], mine, known, course)
            task = shak.PHIR.format(work=ghar, problems="\n".join(f"- {b}" for b in wrong[:80])) if wrong else ""
        return got, wrong, calls
    for got, wrong, calls in ek_saath([lambda k=k, mine=toli: likho(k, {f: films[f] for f in mine}) for k, toli in enumerate(tolis, 1)]):
        doubts.update(got)
        bad += wrong
        out["calls"] += calls
    rows, entries = shak.cards(doubts, films)
    chhupa, faisle = [work / "shak.json", *work.glob("shak-*"), *work.glob("soch*.json"), *work.glob("film-*")], {}

    def padho(some: list, ghar: Path) -> dict:
        (ghar / "gehra-jaanch.json").unlink(missing_ok=True)
        ask(kg.jaanch_poochho(some, entries, title, ghar, book), "", chhupa)
        return kg.jaanch_parkho(read_json(ghar / "gehra-jaanch.json", "gehra-jaanch.json")[0], some)[0]
    log = padhne_wale(rows, work, "shak-padh")
    for got in ek_saath([lambda some=some, ghar=ghar: padho(some, ghar) for some, ghar in log]):
        faisle.update(got)
    out["calls"] += len(log)
    (work / "gehra-jaanch.json").unlink(missing_ok=True)
    good, gone = shak.pakke(doubts, faisle)
    for f, mine in good.items():
        thought[f]["shak"] = {"lines": mark(f), "sawaal": mine}
    (work / "shak.json").write_text(json.dumps({"schema": shak.SCHEMA, "heading": title, "films": good, "giraye": gone}, ensure_ascii=False, indent=1), encoding="utf-8")
    return {**out, "likhe": len(rows), "pakke": sum(map(len, good.values())), **({"giraye": [f"{g['film']} {g['n']}: {g['faisla']}: {g['kya'][:160]}" for g in gone[:30]]} if gone else {}), **({"baaki": bad[:30]} if bad else {})}


def chitra_kaam(ask, work: Path, title: str, questions: list, tags: dict, script: dict, course: str, before: dict, source: str = "") -> dict:
    """chitra.json: the pictures of the heading, ordered once for all its films (bie/brain/chitra_suchi.py). The lines are first put where the film stage will put them: a thin space in its close-up, a scene of the photo look and a
    chain's lines in their own worlds, which need no picture from here. ``before``: the orders of an earlier run of this form; a world that needs nothing new keeps its own.
    ``source``: where this book's runs lie, among them those that hold the living worlds of its earlier headings: a place that is one of them is not painted again."""
    import copy
    import vm_studio
    from bie.brain import chhaya_film, chitra_suchi, dhaara_shot, duniya_almaari, manch
    slips = read_json(work / "khel-dhaara.json", "khel-dhaara.json")[0] or {}
    films, chale, kosh, soch, md = {}, {}, [], read_json(work / "soch.json", "soch.json")[0], (work / "lines.md").read_text(encoding="utf-8") if (work / "lines.md").exists() else ""
    said = {q["id"]: {"lines": line_texts(q), "tags": tags[q["id"]]} for q in questions}
    ghar, naqshe = ({i: how(row.get("parchi") or {}, said, soch, md) for i, row in enumerate(slips.get("khel") or [], 1)} if soch and md else {} for how in (dhaara_shot.ghar, dhaara_shot.naqshe))
    shelf, wahi = [{k: x[k] for k in ("id", "parchi", "ghar", "naqshe", "pehle")} for x in duniya_almaari.lao(course, soch.get("heading"), source, vm_studio.read_json, vm_studio.read_bytes)] if source and soch else [], {}
    for q in questions:
        lines = [{"roman": x} for x in line_texts(q)]
        shadow = chhaya_film.close_ups(copy.deepcopy(tags[q["id"]]))
        try:
            staged = manch.plan(q, script, course)
            shadow = manch.on_stage(shadow, staged) if staged.get("scenes") else shadow
        except Exception:                                # the photo look has nothing to say of this heading
            pass
        plan = {"khel": [{"id": f"dhaara-{i}", "parchi": row.get("parchi") or {}, "ghar": ghar.get(i, ""), "naqshe": naqshe.get(i, [])} for i, row in enumerate(slips.get("khel") or [], 1)] + copy.deepcopy(shelf), "nahi": [], "soch": soch, "lines_md": md}
        films[q["id"]] = (dhaara_shot.on_stage(shadow, plan, lines), lines)
        for k in plan["khel"]:                                 # the places that are a living world's, with what that world calls them
            for w, names in (k.get("naam_ke") or {}).items():
                wahi.setdefault(w, {}).update(names)
        chale[q["id"]] = plan.get("pal") or {}                 # what goes from place to place, word by word (khep)
        kosh += [t for t in shadow.get("vastu_kosh") or [] if t.get("naam") not in {k.get("naam") for k in kosh}]
    want = {w: x for w, x in chitra_suchi.maang(films, chale).items() if w not in {*ghar.values(), *wahi} or x["parts"] or [n for n in x["names"] if chitra_suchi.norm(n) not in {chitra_suchi.norm(m) for m in wahi.get(w) or {}}]}       # what is left of a living world's own place, and nothing of it is to be painted, stands on the living world's picture (chitra_suchi.film_ke)
    kept = [p for p in before.get("pictures") or [] if p.get("world") in want and set(want[p["world"]]["names"]) <= {*((p.get("need") or {}).get("names") or []), *(p.get("bie_ke") or [])}
            and set(want[p["world"]]["parts"]) <= {*((p.get("need") or {}).get("names") or []), *((p.get("need") or {}).get("parts") or [])}
            and not {chitra_suchi.norm(x) for k in ("names", "parts") for x in (p.get("need") or {}).get(k) or []} & {chitra_suchi.norm(x) for x in want[p["world"]]["apna"]}]      # what acts is painted in it, or it is ordered again; and so when something is painted in it that BIE moves itself now (the shop of 11.7.2: its coins would lie there twice, 31 December 2026)
    bina = {w: why for w, why in (before.get("nahi") or {}).items() if w in want and not want[w]["parts"]}      # told then that it cannot be a picture (beads that are counted): it still cannot, while nothing of it has to be painted
    left = dict(list({w: x for w, x in want.items() if w not in {p["world"] for p in kept} and w not in bina}.items())[:chitra_suchi.SABSE - len(kept)])
    from bie.brain.saancha import banavat
    made = banavat.mere(read_json(work / "banavat.json", "banavat.json")[0], [dict(d, jagahen=d.get("jagahen") or left[d["naam"]]["names"]) for s, _ in films.values() for d in s.get("duniya") or [] if d.get("naam") in left])
    out, sitting, bad, got = {"worlds": len(want), "kept": len(kept), "asked": len(left), "calls": 0}, "", [], {"pictures": [], "nahi": {}}
    task = chitra_suchi.poochho(left, kosh, title, work, [banavat.bolo(b) for b in made]) if left else ""
    while task and out["calls"] < 2:
        (work / "chitra.json").unlink(missing_ok=True) if not out["calls"] else None
        sitting, _ = ask(task, sitting)
        out["calls"] += 1
        got, bad = chitra_suchi.parkho(read_json(work / "chitra.json", "chitra.json")[0], left)
        if not bad:
            break
        task = chitra_suchi.PHIR.format(work=work, problems="\n".join(f"- {b}" for b in bad[:40]))
    taken = {p["id"] for p in kept}
    for p in got["pictures"]:
        p["id"] = p["id"] if p["id"] not in taken else chitra_suchi.pid(p["world"], taken)
        taken.add(p["id"])
    pictures, bina = [*kept, *got["pictures"]], {**bina, **got["nahi"]}
    states = haalat_kaam(ask, work, title, films, pictures, sitting)
    (work / "chitra.json").unlink(missing_ok=True)
    if pictures:
        (work / "chitra.json").write_text(json.dumps({"schema": chitra_suchi.SCHEMA, "pictures": pictures, "nahi": bina}, ensure_ascii=False, indent=1), encoding="utf-8")
    return {**out, "pictures": len(pictures), **({"haalat": states} if states else {}), **({"nahi": bina} if bina else {}), **({"baaki": bad[:40]} if bad else {})}


def dabbe_kaam(ask, work: Path, title: str, thought: dict, texts: dict, before: dict) -> dict:
    """dabbe.json: which boxes of the heading's boards show a small picture of what they name, and what is in it (``bie/brain/dabbe_chitra.py``, NIYAM TG-227); asked once for all its films. ``before``: an earlier run's; a word that it has spoken of is not asked for again. {} when no film has such a board."""
    from bie.brain import dabbe_chitra as dc
    want = dc.kaunse(thought, texts)
    if not want:
        return {}
    kaha = {dc.norm(c["naam"]): {"hai": c["hai"]} for c in before.get("chitra") or []} | {dc.norm(w): {"nahi": why} for w, why in (before.get("nahi") or {}).items()}
    left = {k: x for k, x in want.items() if k not in kaha}
    out, sitting, bad, got = {"dabbe": len(want), "asked": len(left), "calls": 0}, "", [], {}
    task = dc.poochho(left, title, work) if left else ""
    (work / "dabbe.json").unlink(missing_ok=True)
    while task and out["calls"] < 2:
        sitting, _ = ask(task, sitting)
        out["calls"] += 1
        got, bad = dc.parkho(read_json(work / "dabbe.json", "dabbe.json")[0], left)
        task = dc.PHIR.format(work=work, problems="\n".join(f"- {b}" for b in bad[:30])) if bad else ""
    made = dc.suchi(want, {**{k: kaha[k] for k in want if k in kaha}, **got}, before)
    (work / "dabbe.json").write_text(json.dumps(made, ensure_ascii=False, indent=1), encoding="utf-8")
    return {**out, "chitra": len(made["chitra"]), "nahi": len(made["nahi"]), **({"baaki": bad[:30]} if bad else {})}


def pichhe_likho(out: Path, source: str) -> None:
    """The run that this one goes on from, named where whoever reads this one finds it (``vm_studio.PICHHE``)."""
    import vm_studio
    (out / vm_studio.PICHHE).write_text(json.dumps({"schema": "bie.pichhe/1", "run": source.rstrip("/").rsplit("/", 1)[-1]}), encoding="utf-8")


def haalat_kaam(ask, work: Path, title: str, films: dict, pictures: list, sitting: str = "") -> dict:
    """The states of the heading's pictures (``bie/brain/chitra_haalat.py``), put into ``pictures`` ("haalat", "kab"): asked once for all films, in the session that wrote the orders. A picture of an earlier run whose states were told already, for these very
    lines, keeps them; one that was ordered before there were states is asked about now, and is not drawn again for it."""
    import hashlib
    from bie.brain import chitra_haalat
    by = {chitra_haalat.norm(p["world"]): p for p in pictures}
    want = {w: rows for w, rows in chitra_haalat.kaunsi(films).items() if chitra_haalat.norm(w) in by}
    sign = {w: hashlib.sha1(json.dumps([[x["film"], x["n"], x["bol"], x["dekhna"]] for x in rows], ensure_ascii=False).encode()).hexdigest()[:12] for w, rows in want.items()}
    left = {w: rows for w, rows in want.items() if by[chitra_haalat.norm(w)].get("haalat_hukm") != sign[w]}
    # and a world whose states are drawn, when a line tells how the thing came to be as its first picture shows it and no state before it was told: asked once more, and nothing that is drawn changes
    phir = {w: lines for w, rows in want.items() if w not in left and not by[chitra_haalat.norm(w)].get("haalat_phir") and (lines := chitra_haalat.pehle_bina(rows, by[chitra_haalat.norm(w)]))}
    left = {w: rows for w, rows in want.items() if w in left or w in phir}
    out, bad = {"worlds": len(want), "asked": len(left), "calls": 0}, []
    if not want:
        return {}
    task = chitra_haalat.poochho(left, {w: by[chitra_haalat.norm(w)]["prompt"] for w in left}, title, work, {w: str((by[chitra_haalat.norm(w)].get("need") or {}).get("flow") or "") for w in left}, {w: (by[chitra_haalat.norm(w)], lines) for w, lines in phir.items()}) if left else ""
    got: dict = {}
    while task and out["calls"] < 2:
        (work / "haalat.json").unlink(missing_ok=True) if not out["calls"] else None
        sitting, _ = ask(task, sitting)
        out["calls"] += 1
        got, bad = chitra_haalat.parkho(read_json(work / "haalat.json", "haalat.json")[0], left)
        task = chitra_haalat.PHIR.format(work=work, problems="\n".join(f"- {b}" for b in bad[:40])) if bad else ""
    (work / "haalat.json").unlink(missing_ok=True)
    for w, row in got.items():
        p = by[chitra_haalat.norm(w)]
        if w in phir:
            p.update(chitra_haalat.jodo_pehle(p, row, phir[w]), haalat_phir=1)
            continue
        for k in ("haalat", "kab", "ek_hi", "pehle", "haalat_phir"):
            p.pop(k, None)
        p.update(row, haalat_hukm=sign[w])
    for p in pictures:                                    # and of those that stand: a state whose order says more now is drawn again
        for _, state in chitra_haalat.sab(p):
            if state.get("hai"):
                state["hai"] = chitra_haalat.sach_ke_saath(state["hai"], str(p.get("prompt") or ""))
    return {**out, **({"phir": sorted(phir)} if phir else {}), "haalat": sum(len(chitra_haalat.sab(p)) - 1 for p in pictures if p.get("haalat")), **({"baaki": bad[:40]} if bad else {})}


def run_tags(args, *, run=None, binary: str = "") -> dict:
    import subprocess
    import vm_claude
    import vm_claude_saancha
    import vm_studio
    import chhaya_board
    from bie.brain import chhaya, patra, pehchaan, saancha, sawaal, soch, soch_karo, studio_script
    from bie.brain.saancha import banavat, gati
    run = run or subprocess.run
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    started = time.time()
    model = getattr(args, "writer_model", "") or vm_claude.MODEL
    effort = getattr(args, "effort", "") or vm_claude.EFFORT
    summary = {"schema": "bie.studio-run/1", "section": "studio", "stage": "tags", "status": "failed", "maker": MAKER,
               "model": f"{model}, effort {effort}", "cost": {"total_inr": 0.0}, "error": None,
               "steps": [], "film": args.videos}
    work = out / "work"
    usage = {"input_tokens": 0, "output_tokens": 0}
    try:
        base = args.chapter_map or args.from_run
        chapter = vm_studio.read_json(base, "chapter_map.json")
        naksha = vm_studio.maybe_json(base, "naksha.json")
        script = vm_studio.read_json(args.from_run, "script.json")
        wanted = [w.strip() for w in str(args.videos or "").split(",") if w.strip()]
        khel, only = "khel" in wanted, [w for w in wanted if re.fullmatch(r"k\d+[a-z]?", w)]      # the games too; of these points alone
        banwao = "tasveer" in wanted                     # its pictures too, in this very job
        bas_kyun = "kyun" in wanted                      # of a form that stands: its notes' answers alone (a layer under each, and a second reader), nothing else is asked
        wanted = [w for w in wanted if w not in ("khel", "kyun", "tasveer") and w not in only]
        if bas_kyun and not getattr(args, "chhaya", ""):
            raise SystemExit("kyun: name the run whose form stands (chhaya)")
        questions = studio_script.film_questions(script, chapter, naksha, wanted=wanted)["questions"]
        if not questions:
            raise SystemExit(f"videos: {args.videos!r} names no film of this script")
        films = [film_id_of(q) for q in questions]
        texts = {film_id_of(q): line_texts(q) for q in questions}
        points = {film_id_of(q): line_points(q) for q in questions}
        items = chapter.get("items") or {}
        taught = []
        for q in questions:
            ids = [p.get("item_id") for p in q.get("points") or [] if p.get("item_id") in items] or \
                [i for i, item in items.items() if item.get("ncert_section") == (q.get("heading") or {}).get("section")
                 and item.get("content")]
            taught += [i for i in ids if i not in taught]
        heading = (questions[0].get("heading") or {})
        work.mkdir(exist_ok=True)
        (work / "lines.md").write_text(heading_lines(questions), encoding="utf-8")
        hold = []
        for film in films:
            hold += [p for p in held(film) if p not in hold]
        summary["held"] = [str(Path(p).relative_to(ROOT)) for p in hold]
        example_name, example = example_for(hold)
        summary["example"] = example_name
        n_all = sum(len(t) for t in texts.values())
        known = saancha.for_heading(heading.get("section") or "")     # the heading's one checked model, where it has one
        motion = gati.for_heading(heading.get("section") or "", args.course)  # and its one motion, where it has one
        summary["motion"] = (motion or {}).get("id") or ""
        if vm_claude_saancha.is_motion(args.course, heading.get("title") or ""):       # its lines that no motion stands behind: stage saancha writes them first
            said = vm_claude_saancha.script_points(script, heading.get("section") or "")
            summary["bina_gati"] = {"lines": len(gati.chhoote(None, said)), "chhoote": gati.chhoote(motion, said)}
        fill = dict(work=work, soch=soch_task(sawaal.load(), motion, example_name, args.course), banavat=banavat_task(),
                    soch_files=", ".join(f"soch-{f}.json" for f in films), title=heading.get("title") or args.videos, heading=heading.get("section") or args.videos,
                    films_note=", ".join(f"{f} ({len(texts[f])} lines)" for f in films), n=n_all,
                    lists=brief_lists(sawaal.load()), example_name=example_name, example=example,
                    book="\n\n".join(f"[{i}] {items[i].get('content', '')}" for i in taught) or "(none)",
                    model=MODEL.format(model=saancha.brief(known)) if known else "",
                    lines=heading_lines(questions), files=", ".join(patra.naam(f) for f in films))
        env = vm_claude.environment()
        binary = binary or shutil.which("claude") or "claude"
        session, problems, left = "", [], []
        kosh, parts, thought = None, {}, {}
        drawn, told, achha = {}, False, {}             # achha: the files of the last form in which nothing was wrong
        def jaancho() -> list:
            """Reads what stands in the work folder and names every problem in it."""
            nonlocal kosh, parts, thought
            kosh, parts, thought, found = read_chhaya(work, films)
            kosh = saamaan_kosh(kosh, thought)
            if kosh is not None:
                found += [p for p in chhaya.check_heading(kosh, parts, texts) if not PAL_KE.match(p)]
                if known:
                    found += [f"lines-{f}.json {m}" for f, part in parts.items() for m in saancha.film_jaanch(part, fill["heading"])]
                made_of, more = read_json(work / "banavat.json", "banavat.json")
                found += more or [f"banavat.json {m}" for m in banavat.heading_problems(made_of, kosh.get("duniya") if isinstance(kosh, dict) else [])]
                joined = chhaya.films(kosh, parts)
                found += [f"soch-{f}.json {m}" for f, t in thought.items() if f in joined
                          for m in soch.check(t, joined[f], texts[f], points[f], motion)]
                found += [f"soch-{f}.json {m}" for f, t in thought.items() if f in joined for m in [*soch_karo.saamaan_problems(t, joined[f], motion), *soch_karo.apne_problems(t, joined[f])]]
            return [kahan(p, films) for p in found]

        def banao() -> list:
            """The measuring worlds drawn by code from the form as it stands, and every line it could not draw, with why."""
            drawn.clear()
            joined = chhaya.films(kosh, parts) if kosh is not None else {}      # a heading with no motion has graphs, tables and boards too (all of Biology's went to a maker until 29 December 2026)
            for f, t in thought.items():
                if f in joined:
                    try:
                        drawn[f] = soch_karo.likho(dict(t, rang=soch_karo.rango(list(thought.values()))), joined[f], texts[f], motion, points[f])
                    except Exception as exc:         # code's own fault never costs the writer's work: it is reported, and the film's lines go to a maker
                        summary.setdefault("karo_error", {})[f] = f"{type(exc).__name__}: {str(exc)[:200]}"
                        continue
                    for w in {w for why in drawn[f]["baaki"].values() for w in why if w.startswith(soch_karo.RUKA)}:
                        summary.setdefault("karo_error", {})[f] = w
            return [f"{patra.naam(f)} line {n}: {w}" for f, d in drawn.items() for n, why in d["baaki"].items() for w in why if not w.startswith(soch_karo.RUKA)]
        first = 0
        if getattr(args, "chhaya", ""):               # an earlier filling: only what the checks of today find is written again
            back = pichhla(args.chhaya, work, films, vm_studio.read_json, texts)
            if back != films:
                raise SystemExit(f"chhaya: that run holds no filling of {', '.join(f for f in films if f not in back)}")
            problems = jaancho()
            achha = {} if problems else {p.name: p.read_bytes() for p in work.iterdir() if p.is_file()}
            summary["sudhaar"] = {"from": args.chhaya, "problems": len(problems), "found": problems[:200]}
            first = 0 if problems or not (khel or bas_kyun) and banao() else MAX_ROUNDS + 1      # asked for the games of a right form, or its notes' answers: straight to them
        chhoti = True
        for round_no in range(first, MAX_ROUNDS + 1):
            if round_no and not problems:                 # the form is right; what code could not draw from it is told once
                task = LIKHA_NAHI.format(work=work, problems="\n".join(f"- {p}" for p in left[:120]))
            elif round_no == 0 and "sudhaar" in summary and not problems:
                left, told = banao(), True
                task = LIKHA_NAHI.format(work=work, problems="\n".join(f"- {p}" for p in left[:120]))
            elif round_no == 0 and "sudhaar" in summary:
                named = [q for q, f in zip(questions, films) if any(re.search(rf"\b{re.escape(f)}\b", p) for p in problems)]
                task = SUDHAAR.format(work=work, title=fill["title"], films_note=fill["films_note"], lists=fill["lists"], soch=fill["soch"], banavat=fill["banavat"],
                                      lines=heading_lines(named or questions), problems="\n".join(f"- {p}" for p in problems))
            elif round_no == 0:
                task = TASK.format(**fill)
            else:
                task = AGAIN.format(work=work, problems="\n".join(f"- {p}" for p in problems[:80]))
            rows = chhoti_rows(problems, work, texts) if round_no and problems and chhoti else {}
            if rows:                                      # a few rows are left: mended in a short sitting of their own, without the long one being read again (job an1-a: 639 thousand tokens for three rows of 150 lines)
                was, before, number = {n: (work / n).read_bytes() for n, _ in rows}, len(problems), f"{round_no} (a few rows)"
                task, sitting = chhoti_task(rows, work, fill["title"]), ""
            else:
                was, sitting, number = {}, session, round_no
            cmd = command(task, work, binary=binary, env=env, session=sitting, hold=hold, model=model, effort=effort)
            step_started = time.time()
            try:
                result = vm_claude.call_writer(cmd, env, run)
            except vm_claude.Limit as stop:
                raise SystemExit("the writer stopped at the plan's limit: " + stop.text) from None
            session = session if rows else str(result.get("session_id") or session)
            got = vm_claude.usage_of(result)
            for k in usage:
                usage[k] += got[k]
            if rows:
                chhoti_lagao(rows, work)
            problems = jaancho()
            summary["steps"].append({"round": number, "turns": result.get("num_turns"), "usage": got,
                                     "minutes": round((time.time() - step_started) / 60, 1), "problems": len(problems),
                                     "reply": str(result.get("result") or "")[-300:]})
            if rows and len(problems) >= before:          # it did not help: as it was, and the long sitting is asked from now on
                for name, data in was.items():
                    (work / name).write_bytes(data)
                problems, chhoti = jaancho(), False
            if not problems:
                achha = {p.name: p.read_bytes() for p in work.iterdir() if p.is_file()}
                left = banao()
                if told or not left or round_no == MAX_ROUNDS:
                    break
                told = True
        if problems and achha:                            # a right form was made worse while a drawing was asked of it: the right one stands
            summary["wapas"] = problems[:80]
            for p in [p for p in work.iterdir() if p.is_file() and p.name not in achha]:
                p.unlink()
            for name, data in achha.items():
                (work / name).write_bytes(data)
            problems = jaancho()
        (work / "check.json").write_text(json.dumps({"problems": problems}, ensure_ascii=False, indent=1),
                                         encoding="utf-8")
        if kosh is not None:
            tags_by_film = chhaya.films(kosh, parts)
            for film, tags in tags_by_film.items():
                if (thought.get(film) or {}).get("gati_aur"):      # the film's own motions go with it: its curves are asked against them (chhaya_film.motions)
                    tags["gati_aur"] = thought[film]["gati_aur"]
                (out / f"tags-{film}.json").write_text(json.dumps(tags, ensure_ascii=False, indent=1), encoding="utf-8")
            if len(films) == 1 and films[0] in tags_by_film:
                (work / "tags.json").write_text(json.dumps(tags_by_film[films[0]], ensure_ascii=False, indent=1),
                                                encoding="utf-8")
            bundle = {"schema": "bie.chhaya/1", "heading": fill["heading"], "title": fill["title"],
                      "films": {f: {"title": (q.get("heading") or {}).get("title") or "", "lines": texts[f],
                                    "tags": tags_by_film[f]} for f, q in zip(films, questions) if f in tags_by_film},
                      "problems": problems, "jaan": chhaya.jaan(list(tags_by_film.values())),
                      "almaari": chhaya.almaari(kosh), "naye": chhaya.naye(tags_by_film),
                      "pehchaan": pehchaan.clashes(kosh)}         # one thing under two names, or a wrong structure: said
            (work / "soch.json").write_text(json.dumps({"schema": "bie.soch-heading/1", "heading": fill["heading"],
                                                        "motion": summary["motion"], "films": thought}, ensure_ascii=False,
                                                       indent=1), encoding="utf-8")
            summary["soch"] = {f: soch.ginti(t) for f, t in thought.items()}
            (work / "chhaya.json").write_text(json.dumps(bundle, ensure_ascii=False, indent=1), encoding="utf-8")
            left = banao()
            if any(d["naapne"] for d in drawn.values()):
                summary["karo"] = {f: {"naapne": d["naapne"], "bane": len(d["bane"]), "baaki": d["baaki"]} for f, d in drawn.items()}
                (work / "soch-karo.json").write_text(json.dumps({"schema": "bie.soch-karo/1", "heading": fill["heading"], "films": drawn},
                                                               ensure_ascii=False, indent=1), encoding="utf-8")
            summary["jaan"] = bundle["jaan"]
        summary.update(status="ok" if not problems else "needs_fix", problems=problems, rounds=len(summary["steps"]),
                       lines=n_all, films=films)
        if thought and not problems:
            import copy
            import threading
            baithe, taala = threading.BoundedSemaphore(SAATH), threading.Lock()

            def ask(words: str, sitting: str, aur_hold=()) -> tuple:
                cmd = command(words, work, binary=binary, env=env, session=sitting, hold=[*hold, *aur_hold], model=model, effort=effort)
                try:
                    with baithe:
                        result = vm_claude.call_writer(cmd, env, run)
                except vm_claude.Limit as stop:
                    raise SystemExit("the writer stopped at the plan's limit: " + stop.text) from None
                got = vm_claude.usage_of(result)
                with taala:
                    for k in usage:
                        usage[k] += got[k]
                return str(result.get("session_id") or sitting), got
            pichhli, course = getattr(args, "chhaya", "") or "", args.course or ""
            pehle_ka = lambda name: (vm_studio.maybe_json(pichhli, name) or {}) if pichhli else {}
            filmein, form = [q for q in questions if q["id"] in tags_by_film], copy.deepcopy(thought)      # the form as it stands now: the notes' deeper layer and the doubts are put into ``thought`` while others read
            saath = Saath(summary, SAATH)

            def khel_likho():
                import vm_claude_parchi
                kept = {}
                if pichhli and (slips := vm_studio.maybe_json(pichhli, "khel-parchi.json")):      # a run gone on from one that has slips: what stands of them is asked of nobody
                    old = {f: [str((x.get("roman") if isinstance(x, dict) else x) or "") for x in row.get("lines") or []] for f, row in (pehle_ka("chhaya.json").get("films") or {}).items()}
                    kept = vm_claude_parchi.rakhe(slips, pehle_ka("soch.json").get("films") or {}, old, form, texts)
                return vm_claude_parchi.likho(ask, work, title=fill["title"], thought=form, points=points, texts=texts, model=motion, only=only, kept=kept,
                                              script_points=vm_claude_saancha.script_points(script, heading.get("section") or ""))

            def soch_rakho():
                likh_do(work / "soch.json", {**(read_json(work / "soch.json", "soch.json")[0] or {}), "films": thought})

            def gehra():                                  # the notes' answers: a layer under every KYUN, and a second reader of every sentence (31 December 2026)
                gehre = [f"- ({q.get('ask')}, depth {q.get('depth')}, {q.get('basis')}) {q.get('question')} -> {q.get('answer')}" for i in taught for q in (items[i].get("teacher_understanding") or []) if q.get("ask") in ("why", "how") or (q.get("depth") or 0) > 1]
                got = gehra_kaam(ask, work, fill["title"], thought, texts, fill["book"], gehre[:90], course)
                soch_rakho()
                if bas_kyun:                              # its slips, words, orders and pictures are read from the run it goes on from
                    pichhe_likho(out, pichhli)
                return got

            def chitra_likho():
                got = chitra_kaam(ask, work, fill["title"], filmein, tags_by_film, script, course, pehle_ka("chitra.json"), args.from_run or pichhli)
                if got.get("kept") and pichhli:          # the pictures that stay lie in the run it goes on from, drawn and placed: the step that draws finds them there
                    pichhe_likho(out, pichhli)
                return got

            def shak_likho():                             # the doubts a learner will have at these films, answered before he has them
                got = shak_kaam(ask, work, fill["title"], {f: t for f, t in thought.items() if f in tags_by_film}, tags_by_film, texts, fill["book"], course)
                soch_rakho()
                return got
            if khel:
                saath.kaam("khel", khel_likho)
            saath.kaam("gehra", gehra)
            if not bas_kyun:
                # what the voice and the subtitles of these films want, what is read on their screen and on the pages of their notes: asked here once for the heading, so that no film asks for it again (31 December 2026)
                saath.kaam("shabd", lambda: shabd_kaam(ask, work, fill["title"], questions, pehle_ka("shabd.json")))
                saath.kaam("parda", lambda: parda_kaam(ask, work, fill["title"], filmein, tags_by_film, drawn, pehle_ka("shabd.json")), ("khel", "shabd"))
                saath.kaam("panna", lambda: panna_kaam(ask, work, fill["title"], str(heading.get("section") or ""), filmein, {f: dict(t) for f, t in thought.items()}, pehle_ka("shabd.json")), ("gehra", "parda"))
                if khel or not any(b.get("khel") for t in thought.values() for b in t.get("baatein") or []):      # after the slips: what a chain's world shows needs no picture from here
                    saath.kaam("chitra", chitra_likho, ("khel",))      # each film orders its own when this does not come
                    saath.kaam("dabbe", lambda: dabbe_kaam(ask, work, fill["title"], {f: t for f, t in form.items() if f in tags_by_film}, texts, pehle_ka("dabbe.json")) or None, ("chitra",))      # the small pictures in the boxes of their boards; a box keeps its word when they do not come
                    if banwao:
                        saath.kaam("tasveer", lambda: tasveer_kaam(work, out, course, pichhli), ("chitra", "dabbe"))
                saath.kaam("shak", shak_likho, ("gehra",))
            saath.khatm()
    except SystemExit as exc:
        summary["error"] = str(exc)
    except Exception as exc:                        # the runner publishes the folder either way; the error says why
        summary["error"] = f"{type(exc).__name__}: {str(exc)[:300]}"
    summary["usage"] = usage
    summary["minutes"] = round((time.time() - started) / 60, 1)
    try:
        if (work / "chhaya.json").exists():
            bundle = json.loads((work / "chhaya.json").read_text(encoding="utf-8"))
            (work / "board.html").write_text(chhaya_board.page(bundle, summary), encoding="utf-8")
    except Exception as exc:                        # the storyboard is a view; its failure is reported, not fatal
        summary["board_error"] = f"{type(exc).__name__}: {str(exc)[:300]}"
    try:
        if (work / "soch-karo.json").exists():       # the raw film, at once: what code drew, before anybody makes a film of it (promised to Navin, 27 December 2026)
            import kachcha_film
            films = kachcha_film.films_of(json.loads((work / "chhaya.json").read_text(encoding="utf-8"))["films"],
                                          json.loads((work / "soch-karo.json").read_text(encoding="utf-8"))["films"])
            if films:
                heading = re.sub(r"[a-z]$", "", films[0]["title"])
                (work / "kachcha.html").write_text("<meta charset=utf-8>" + kachcha_film.page(films, f"Kachcha film {heading}", "Jaanch ka namuna, film nahi. Form aur cheezon ki list BIE ke writer ki, chitra code ka. Awaaz nahi hai. Laal dhaari wali lines code nahi bana paya."), encoding="utf-8")
                summary["kachcha"] = {f["film"]: [len(f["lines"]), sum(not x["why"] for x in f["lines"])] for f in films}
    except Exception as exc:                        # a view too: reported, not fatal
        summary["kachcha_error"] = f"{type(exc).__name__}: {str(exc)[:300]}"
    for name in PUBLISH:
        if (work / name).exists():
            shutil.copy(work / name, out / name)
    shutil.rmtree(work, ignore_errors=True)
    (out / "SUMMARY.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    return summary
