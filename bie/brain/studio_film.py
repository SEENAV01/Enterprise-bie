"""The film-first course studio, stage 2: one film per approved student question (Navin, 18 November 2026).

The maker writes the film as shots. Each shot has one visual (an AI photo made by Codex image_gen, or a diagram the maker
draws as SVG) and its sentences; every sentence carries what appears on screen while it is spoken: pins (label + point),
arrows, effects (rise, rain, glow), the SVG parts it lights up and where the camera moves. That is Navin's rule from the
Monsoon reviews: the picture speaks with the narration ("dikhaya = bola"), the scenes play by themselves, caution lines and
source names never reach the screen. Code checks all of it and sends the exact problems back.

Motion (Navin, 19 November 2026, to reach the Campbell 17 film): what travels is shown travelling. A sentence can send
things along a path over the picture (``moves``: pollen grains, cells, molecules, drops, light, sparks), grow a living line
(``grows``: a pollen tube, a root, a signal), show a fusion (``fuses``: two parts merge into one with its label), and move
the camera (``zoom`` up to 2.2x: from the whole flower into the anther). A shot can be a ``cutaway`` (an AI picture drawn
as a transparent scientific cutaway, like the inside of the ovule) and can ``dive`` into a point of the previous picture.
The phone's browser plays all of it; nothing is rendered on a GPU.

Living films (Navin, 20 November 2026, on the first three Photosynthesis films: "slides jaisa lag raha hai", the stroma was a
box with "CO2 fixation" written in it, and no voice reached him). A film is now one world the camera travels into: every shot
after the first dives into a point of the picture before it (at most one cut), the pictures share one look (``look``), and
processes happen on AI pictures, not on flat diagrams (at most one diagram, for a comparison or a graph). Molecules are
actors from BIE's kit (``molecule_kit.json``: ATP, NADPH, CO2, RuBP, 3-PGA, G3P, ...); ``reacts`` brings inputs in to one
point and sends the products out, ``cycles`` turns a wheel of stations (the Calvin cycle takes CO2, ATP and NADPH and gives
ADP, NADP+ and sugar as it turns), the ``spin`` effect turns a rotor. Every shot moves, at least half the sentences of a long
film move, and the film opens on a question. The player's voice goes through Web Audio (``studio_voice_player.js``).

Every book line taught (Navin, 20 November 2026, on the first living film, Q14: "video ki script jo teacher samjha raha hai
usse har baat cover honi chahiye", "tum mujhe batao is video se NCERT ka konsa text clear hota hai", the end "ek khichdi ban
gaya", and the shot numbers under the film read as slides). The maker gets the question's book lines numbered (whole
sentences with their printed page, ``studio.book_lines``) and every narration sentence names the lines it teaches
(``teaches``), anything it says beyond the book (``beyond``, for the review page only) and its ``part`` of the whole
picture. Navin's answers the same day: going beyond the book is welcome wherever it makes the concept clearer (a
prerequisite told first, an example, a story, where it is used in the real world, NEET depth: "warna bachcha kitab ki
lines hi na padh leta"), and when a film touches a process another film teaches in detail, its context and basics must
still be clear; every film carries the prerequisite, the concept and where it is used or what it causes. And words are
free ("agar mai strict boundation lga dunga ki book ki lines se bahar ek bhi word use nahi karna to humara padhana kaise
hai wala section kamjor ho jaaega"): no word, name or analogy is refused for not being in the book; words the chapter
never uses are only listed on the review page. Code checks that every line is taught by a sentence that speaks its
words, that a wheel with n stations is explained station by station, that at most MAX_KINDS different molecules are on
screen at once, and that the film has a prerequisite and a use sentence. ``coverage_page`` writes the NCERT-to-film page
Navin reads beside the book.
"""
from __future__ import annotations

import json
import math
import re
import unicodedata
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

from . import bole_naam, film_frame, goli, hote_hue, kriya_kosh, saath_padho, samay
from . import studio as studio_terms
from .studio import SOURCE_WORDS, parse
from .studio_voice import unsaid

N = {"type": "number"}
S = {"type": "string"}
DEVANAGARI = re.compile(r"[ऀ-ॿ]")
SHOTS = {"long": (5, 12), "short": (2, 5)}
# haze (Navin, 2 December 2026, a scent seen as a soft mist) is described below and played by the player, but it was
# missing here, so a maker's form could not ask for it (the VM film of 3 December showed white sparkles instead)
EFFECTS = ("rise", "rain", "glow", "spin", "spread", "level", "diffuse", "smoke", "haze")
SPRITES = ("pollen", "cell", "dot", "drop", "molecule", "light", "spark", "water", "bhaap", "hawa", "sikka", "gend", "bubble", "jeevanu", "lens", "daana")
KIT_FILE = Path(__file__).with_name("molecule_kit.json")
KIT = json.loads(KIT_FILE.read_text(encoding="utf-8"))
MOLECULES = tuple(KIT["molecules"])
ACTORS = SPRITES + MOLECULES                 # what can travel, react or ride a cycle


def known(what) -> bool:
    """A thing BIE can draw: a sprite, a kit molecule, or a film's own molecule the kit took (``take_molecules``)."""
    return what in ACTORS or (isinstance(what, str) and what in KIT["molecules"])
COLOURS = ("gold", "green", "blue", "red", "white", "purple")
VISUALS = ("photo", "cutaway", "diagram")
# the photo-look manch (Navin, 25 December 2026, 20:32: "Photo jaisa look cahhiye jisme cheejen code se chale";
# bie/brain/manch.py): a shot whose place is a Codex photograph and whose movers go where the heading's gati model puts
# them, drawn live by the player. Code writes it (chhaya_film), so it is not in the maker's SCHEMA.
CODE_VISUALS = VISUALS + ("manch",)
# what a sentence does to a part cut out of its AI picture (Navin, 23 November 2026, routeS: "pressure moving rotating khulna
# band hona jaise nigalna pakdna kisi jagah par chipkana"); bie/brain/picture_parts.py cuts the parts, the player moves them
# Navin, 24 November 2026, on the r2 remake of 11.6.3b: "hilte huye lage jaise compress hone suction effect koi chij suck
# krne ka pakde ka chipakne ka effect": squeeze (pressed, it gives), suck (its opening pulls a molecule in), grab (it closes
# on a molecule and holds it); Navin, 24 November 2026, on r3: "proton pump jeeta jaagta ... aisa lage jaise proton ko
# pakadke lumen mein chhod rha ho": carry (it grips a molecule on its near side and lets it go on the far side, at toward)
DOES = ("push", "try", "back", "nod", "shake", "swing", "turn", "spin", "stop", "open", "loose", "tight", "squeeze", "suck", "grab", "carry", "stick", "leave", "arrive",
        "glow", "stretch", "go")
TOWARD = ("open", "tight", "suck", "grab", "carry", "stick", "leave", "arrive", "stretch", "go", "push", "try", "swing")   # acts that need a point: where it closes,
#                                                                                   pulls, lets go or goes
SEEN = ("side", "front", "")   # how a part that turns is seen (job p4, 1 December 2026: the CF0 ring and the stalk, seen from
#                               the side, were turned in the picture's plane because the turn was guessed from their pixels)
RIDES = ("spin", "suck", "grab", "carry")   # acts that take a molecule: riding on a spinning part, pulled in, held, carried
UNCOVERS = ("turn", "open", "tight", "grab", "stick", "leave", "arrive", "go", "push", "try", "nod", "shake", "swing")   # acts that uncover what lay under the part (a plate)
MAX_PARTS = 6                 # parts cut from one picture
MAX_ACTS = 3                  # acts in one sentence: one thing at a time
CROWD_ACTS = ("nod", "shake", "swing")   # people in a picture reacting together (Navin, 2 December 2026: the hall shakes its
#                                    heads, the stage claps): one reaction of many people counts as one thing
PICTURE_PINS = 8              # different pins on one picture (6 until Navin, 24 November 2026: "labelling bahut kam")
ZOOM_MAX = 2.2
I = {"type": "integer"}
B = {"type": "boolean"}
# where a small inset sits (Navin, 1 December 2026, 21:10: "baandh ne poora picture dhak liya"): "" is the book figure's
# panel on the right; a corner is a small inset, about a fifth of the frame, that never covers what the line shows
CORNERS = ("", "top-left", "top-right", "bottom-left", "bottom-right")
# the dream film's tools (Navin, 2 December 2026, 07:24: "jo dream video tumne sochi hai vo banao wo bhi dekh lun"):
# big moving words for a new term, simple sketches on the picture (a thought, a staircase, a height), a corner board of
# the film's open questions, sounds besides the voice, soft music by mood and the ways a shot comes in
WORD_DOES = ("show", "split", "fly", "join", "count", "gone")
SKETCH_KINDS = ("line", "steps", "arrow", "measure", "cloud", "blob", "dot", "text", "lens", "bubble", "shake", "sparkle",
                "burst",
                "icon", "ring", "formula",   # the film cupboard's part 1 (bie/brain/film_almaari.py, 3 December 2026)
                "area")      # a named place lit as a whole, its outline from BIE's eyes (aankh 2, job k7, 9 December 2026)
CHARACTERS = ("electron", "proton", "wall")       # a thing's own voice for its feeling (part 6, step 3)
VOICE_WHO = ("man", "man2", "woman", "woman2") + CHARACTERS   # people's side voices: Kokoro's Hindi voices
SKETCH_STYLES = ("thought", "soch", "ink", "red", "gold", "chalk", "road", "syahi")   # road: a journey's route, drawn faintly; syahi: dark ink,
                                                                              # which BIE's code gives a word on a light ground
UNSKETCH = ("shatter", "fade")
SOUNDS = ("water", "applause", "murmur", "match", "glass", "whoosh", "pop", "tick", "chime", "hum", "page", "pump")
ENTERS = ("", "from_line", "zoom_out", "turn")
MOODS = ("", "calm", "mystery", "warm", "bright", "tense")
MAX_SIZE = 2.5                # a react's or a move's molecules at most this many times their size
SVG_BANNED = re.compile(r"(?i)<\s*(script|foreignObject|iframe|image|use|style)\b|\son[a-z]+\s*=|javascript:|href\s*=")
MAX_SVG = 60000
WORD = re.compile(r"[A-Za-zऀ-ॿ]{3,}")
MAX_KINDS = 5                 # different molecules on screen at once (the Q14 ending showed 8 and read as khichdi)
MAX_SHOT_CHARS = 560          # roman per shot, about 40 seconds of voice (the Q14 review: two shots of 54 s on one picture)
PIN_GAP = 8                   # percent between two pins of one sentence (the Q14 review: thylakoid and lumen stacked)
TEACHER_MATCH = 0.7           # share of a teacher's line's words the film's sentence keeps (spelling slips fixed)
ADDED_WORDS = 2               # words a script film's sentence may not add to its script line (one is a spelling slip
                              # fixed; Navin, 26 November 2026, B8: "koi chhut nahi", the film says the lines as written)
# the teacher study (four Chapter 11 teachers, 22 November 2026; Navin's yes to F1, F2 and F3, judged on a BIE video):
PROCESS_FROM = 3              # a question with this many process points tells the process step by step on one picture (F1)
STEPS_FROM = 3                # numbered steps that make a shot a process built on one picture
STEP_SHOT_SENTENCES = 10      # a stepped shot may hold more sentences, because every step changes the picture
STEP_SHOT_CHARS = 2 * MAX_SHOT_CHARS
BEADS_MAX = 12                # beads in one group of a count (F3: "5 + 1 = 6 → 3 + 3", carbon counted as beads)
NUMBER = (r"(?:\d+|one|two|three|four|five|six|seven|eight|nine|ten|twelve|ek|do|teen|chaar|char|paanch|panch|chhah|chhe|"
          r"saat|aath|nau|das|baarah)")
COUNT_SAID = re.compile(rf"\b{NUMBER}\s*(?:\+|plus)\s*{NUMBER}\s*(?:=|equals|barabar|ke barabar)", re.I)
MAPPING = re.compile(r"\S\s*[=≈]\s*\S")     # "deewaar = membrane"; an example's reading, "Nimbu ≈ pH 2"
OPENERS_FROM = 4              # answers (a sentence said right after a question) before their first words are counted
OPENER_SHARE = 0.5            # one opener on more than this share of them is a habit, not a teacher (final script round,
                              # 22 November 2026: "Dekho," opened most of 244 answers; Navin, 23 November: "Tum wali
                              # chalegi", the voice stays and only the openers vary)
SENTENCE_END = re.compile(r"(?<=[.?!])(?<!\b[A-Z]\.)\s+")   # never after an initial ("J.A. Bassham", "T.W. Engelmann")
TEACHER_OPENERS = ('"Dekho, …", "Iska seedha sa jawab hai …", "Aisa isliye hai kyunki …", "Hota yeh hai ki …", '
                   '"Wajah yeh hai ki …"')
PARTS = ("hook", "prerequisite", "concept", "use", "recap")   # the film's whole picture (Navin, 20 November 2026)
PART_NAMES = {"hook": "sawaal", "prerequisite": "pehle ki baat", "concept": "concept", "use": "kahan kaam aata hai / asar",
              "recap": "yaad rakhiye"}
STOP = set("""this that with from which there their these those have been will would into also only more most such than
then them they when where what while very each other some through because about after before being both does done made
make many much must over same shall should since upon used uses using well were your here just like even known called
take takes taken part parts form forms place given gives give provide provides show shows hence thus therefore
happen happens happened definitely right""".split())      # the last line: the book talking to the reader ("You are
# definitely right.", "Let us see how this happens.", Photosynthesis q06 and q08, 21 November 2026), never a key word


def _obj(properties: dict) -> dict:
    return {"type": "object", "properties": properties, "required": list(properties), "additionalProperties": False}


def _arr(items: dict) -> dict:
    return {"type": "array", "items": items}


WHAT = {"type": "string", "enum": list(ACTORS)}
BEADS = _arr(_obj({"n": I, "label": S, "colour": S}))     # a named colour or #rrggbb (film_almaari.resolve)
SENTENCE = _obj({
    "roman": S, "voice": S,
    "pins": _arr(_obj({"label": S, "x": N, "y": N, "card": B, "bubble": B})),
    "arrows": _arr(_obj({"points": _arr(_arr(N)), "label": S})),
    "effects": _arr(_obj({"type": {"type": "string", "enum": list(EFFECTS)}, "x0": N, "x1": N, "y0": N, "y1": N})),
    "focus": _arr(S),
    "zoom": _obj({"x": N, "y": N, "scale": N}),
    "moves": _arr(_obj({"what": {"type": "string", "enum": list(ACTORS)},
                        "colour": S, "label": S,
                        "points": _arr(_arr(N)), "count": I, "ms": N, "loop": B, "to": S, "by": S, "size": N})),
    "grows": _arr(_obj({"points": _arr(_arr(N)), "label": S, "ms": N})),
    "fuses": _arr(_obj({"x": N, "y": N, "label": S})),
    "reacts": _arr(_obj({"inputs": _arr(_obj({"what": WHAT, "from": _arr(N), "came": S, "road": _arr(S)})), "at": _arr(N),
                         "outputs": _arr(_obj({"what": WHAT, "to": _arr(N)})), "label": S, "ms": N, "loop": B,
                         "leave": N, "size": N})),
    "cycles": _arr(_obj({"x": N, "y": N, "rx": N, "ry": N, "label": S, "carriers": I, "ms": N,
                         "stations": _arr(_obj({"at": N, "label": S, "becomes": WHAT, "takes": _arr(WHAT),
                                                "gives": _arr(WHAT)}))})),
    "acts": _arr(_obj({"part": S, "do": {"type": "string", "enum": list(DOES)}, "toward": _arr(N), "turns": N,
                       "rider": {"type": "string", "enum": [""] + list(ACTORS)}, "with_part": S, "follow": B})),
    "step": I,
    "count": _obj({"x": N, "y": N, "groups": BEADS, "then": BEADS}),
    "teaches": _arr(I), "beyond": S, "part": {"type": "string", "enum": list(PARTS)},
    "real_time": S,
    "to_step": I,
    "words": _arr(_obj({"text": S, "do": {"type": "string", "enum": list(WORD_DOES)}, "on": S, "x": N, "y": N,
                        "parts": _arr(S), "to": _arr(N), "colour": S})),
    "sketch": _arr(_obj({"id": S, "kind": {"type": "string", "enum": list(SKETCH_KINDS)}, "points": _arr(_arr(N)),
                         "colour": S, "icon": S, "hand": B, "size": N,
                         "text": S, "style": {"type": "string", "enum": list(SKETCH_STYLES)}, "on": S})),
    "unsketch": _arr(_obj({"id": S, "how": {"type": "string", "enum": list(UNSKETCH)}, "on": S})),
    "board": _obj({"add": _arr(S), "lit": S}),
    "sounds": _arr(_obj({"kind": {"type": "string", "enum": list(SOUNDS)}, "on": S})),
    "voices": _arr(_obj({"text": S, "who": {"type": "string", "enum": list(VOICE_WHO)}, "on": S})),
})
SCHEMA = _obj({
    "title": S, "look": S,
    "shots": _arr(_obj({
        "id": S, "title": S, "key": S, "covers": _arr({"type": "integer"}),
        "visual": _obj({"type": {"type": "string", "enum": list(VISUALS)}, "image_prompt": S, "svg": S, "library": S,
                        "same_as": S, "turn": I, "scene3d": S,
                        "parts": _arr(_obj({"id": S, "name": S, "looks": S,
                                            "seen": {"type": "string", "enum": list(SEEN)}, "state": I,
                                            "whole_from": S, "fill_from": _arr(N)})),
                        "steps": _arr(S)}),
        "dive": _obj({"x": N, "y": N}),
        "place": S,
        "aside": B,
        "split": _obj({"left": S, "right": S}),
        "table": _arr(_obj({"left": S, "right": S})),
        "figure": _obj({"svg": S, "title": S, "on": _arr(I), "shot": S,
                        "corner": {"type": "string", "enum": list(CORNERS)}}),
        "enter": {"type": "string", "enum": list(ENTERS)},
        "enter_at": _obj({"x": N, "y": N}),
        "mood": {"type": "string", "enum": list(MOODS)},
        "sentences": _arr(SENTENCE),
    })),
})

INSTRUCTIONS = """You are BIE's film director and teacher. Write ONE film that teaches ONE student question of a {course}
chapter. Learner-facing language: {language} (Navin's natural spoken Hinglish in Roman script for "roman"; the same
sentence in Devanagari for "voice", which the narrator speaks).

How a BIE film works (approved benchmark: Monsoon and Pollen-to-seed films; Navin rejected films that felt like slides,
with a process written inside a box instead of happening on screen):
- ONE WORLD, NOT SLIDES. The film is one journey the camera makes into the real thing (leaf, then the cell, then the
  chloroplast, then the membrane and the stroma). Every shot after the first is a closer look INSIDE a point of the picture
  before it, and sets dive to that point; at most one shot may cut instead (dive -1, -1). "look" is one line of art
  direction every picture shares (palette, light, material, camera), so the pictures read as one place; it also names
  the colour of every structure that is seen in more than one picture (for example "ATP synthase: violet head, amber
  channel"), and each image_prompt draws that structure in those colours (a part that changed colour between shots
  read as a different thing). BIE adds a structure's colours only to the pictures whose image_prompt names it, so a
  structure appears only on the pictures at its own scale. {look_rule}
- REAL PLACES, LIVING PROCESSES. Places and processes are shown on AI pictures (photo or cutaway) that look like the real
  structure as electron micrographs and structural models show it (for a chloroplast: stacked thylakoid discs, the fluid
  stroma between them, membranes with depth; a protein in its known shape, such as ATP synthase: a ring in the membrane, a
  central stalk and a round head of six lobes facing the stroma), never invented blobs, ribbons or fantasy forms; a close-up
  keeps enough of the surroundings (the membrane, the stroma) that the learner knows where they are. SCALE GROWS STEP BY
  STEP: the opening picture is the biggest scale the question needs (for a process inside a cell: the leaf, then the
  cell, then the organelle, then the membrane), and a protein or molecule appears only in a picture whose scale lets it
  be seen (never a protein sitting on a whole chloroplast). A compartment whose contents matter is drawn closed (a
  thylakoid as a closed flattened sac with its lumen inside), so the learner sees what is trapped. What a sentence says
  happens is drawn so it can be seen (a leak is a clear gap that the moving H+ pass through). The process HAPPENS on
  that picture: molecules arrive, join, split, are spent and are made while the narration says so. Leave
  open space in the picture where the action will happen and say so in image_prompt. A diagram is only for a comparison or
  a graph, at most one per film; never draw a process as boxes with its name written inside.
- The film opens on the question's curiosity (its first sentence is a question) and ends on a one-line recap.
- EVERY BOOK LINE IS TAUGHT. The question's book lines are numbered (B1, B2, ...). Each sentence lists in "teaches" the
  numbers of the book lines it teaches ([] for the opening question, a bridge or the recap); together the sentences teach
  every book line, in the teacher's own words but with every fact of the line kept (names, numbers, "several molecules"),
  and a sentence that teaches a line speaks that line's own key words. Words are free: use whatever words, names,
  analogies and everyday Hinglish make the idea clear, including words the book never uses; where the book has its own
  name for something you call differently, say the book's name too, because the exam asks in the book's words.
- GO BEYOND THE BOOK WHEREVER IT MAKES THE CONCEPT CLEARER. The learner should think a step beyond the book's lines, not
  just hear them: tell the prerequisite they need first, give an example or a short story, show where and how it works in
  the real world, and go to NEET depth where it helps. "beyond" is "" when the sentence says only what the book says;
  otherwise a short note for BIE's review page (never shown) naming what it adds beyond the book, written in
  {language} in Roman script, because Navin reads that page beside the book.
- THE WHOLE PICTURE. Every sentence has its part: "hook" (the opening question), "prerequisite" (what the learner must
  already know to follow this; recall it briefly, even when another film teaches it), "concept" (the question's own
  ideas), "use" (where this concept is used next, in the plant or in life, and the effect of what happened; shown
  happening, moving, in its basic form, not as still parts) or "recap".
  The film has at least one prerequisite sentence and at least one use sentence.
- CONTEXT AND BASICS. Other films of this course teach the chapter's other questions (listed with the question). When
  this film touches a process another film teaches in detail (for example the Calvin cycle in a film about making ATP),
  its context and basics are still clear here: what goes in, what comes out, why it matters for this question, shown
  slowly; its step-by-step details stay in its own film. A process that comes back to where it began (the Calvin cycle
  making RuBP again) is shown as a wheel (cycles), so the learner sees it return.
- THE WHOLE MECHANISM. A machine that turns is shown turning, in the sentence that says so (ATP synthase: H+ flowing
  through CF0 turns the central stalk, and the turning stalk changes the shape of CF1's catalytic parts): on a photo or
  cutaway the turning part itself turns (acts, below); a spin effect only on a diagram. A sentence that says something
  is made again (RuBP dobara banta hai) has a wheel in its shot.
- MACHINE PARTS THAT MOVE (Navin, 23 November 2026, after the ATP synthase demos: "pressure, moving, rotating, khulna band
  hona jaise nigalna pakdna, kisi jagah par chipkana"). On a photo or cutaway where a machine works (a rotor turning, a
  catalytic site opening and closing, a channel opening, an enzyme gripping and joining molecules), BIE cuts the parts
  that move out of the AI picture and moves them while the narration says so. visual.parts lists them ([] when nothing
  in the picture moves): id (short, a-z and _), name (what the narration calls the part, spoken in every sentence that
  acts on it), looks (how it looks in this picture, so it can be found: colour, shape, place), seen (for a part that
  turns or spins: "side" when the picture shows it from the side, so it turns about its own up-down line, as a ring of
  CF0 in a membrane, a stalk, a drum or a turbine runner seen edge-on; "front" when its face looks at the viewer, so it
  turns in the picture's plane, as a wheel seen face-on or CF1 seen from the top; "" for a part that does not turn),
  state (0 for the picture as drawn; n for a part that moves in the picture of the n-th of visual.steps: in a story told
  in frames, Mitchell's hand pushing forward in his "no" frame, a magnifier coming to an eye; Navin, 1 December 2026:
  "mai umeed kar rha tha tum cheejon ko hila paaoge vaigyanik wali story mein"; the part is seen only in its frame). A
  part is ONE real thing in the picture (one protein, a ring, a stalk, a wheel, a hand, a ball, one molecule), named by
  what it is; never a group of things or a job ("teeno kaam", "ghoomna" are not parts: job p4 cut half a membrane with
  four proteins as "teeno kaam"). The image_prompt draws
  every listed part in its own colour, opaque and fully in view, not hidden behind another part, with the opening drawn
  where something opens and room around a part that moves, and as real and detailed as the rest of the picture (its true
  structure and surface, never a simplified or toy shape: Navin on the first parts film, 23 November 2026, "ekdum
  nakli"); a molecule that will be moved is
  drawn as one compact ball-and-stick group. Each sentence's acts show what its words say happens to a part, while it is
  said: turn (the part turns about its centre by turns degrees, -360 to 360: -120 for one step of the stalk seen from
  above), spin (a part seen from the side keeps turning until stop or the shot ends; rider: a molecule riding on it, such
  as H+ on the ring, or ""), stop, open (the site opens away from toward), loose (back to rest), tight (it closes onto
  toward with pressure: where a bond is pressed together), squeeze (the part is pressed and gives: it squashes, holds a
  moment and springs back, as a catalytic lobe pressed by the turning stalk), suck (the part's opening at toward pulls the
  rider in: a channel drawing H+ in), grab (the part closes on the rider at toward and holds it: a site gripping ADP),
  carry (the part grips the rider on its near side, squeezes it through and lets it go at toward on its far side: a
  proton pump taking H+ from the stroma into the lumen), stick (the part slides to toward and joins there, squashing a little on contact, with a glow at the joint: Pi joining
  ADP), leave (the part drifts to toward and is gone: ATP released), arrive (the part comes in from toward to its place),
  glow (the part lights up while it is named), stretch (the part stretches like a spring toward toward and springs back:
  rule E2, Navin, 28 November 2026), go (the part moves to toward and stays there: a hand pushing a ball up a slope). A
  round part seen face-on (seen "front": a ball, a wheel) that moves (go, arrive, leave) rolls as it goes, faster and
  faster going down and slower going up, as a real ball does (Navin's passed ball demo, 29 November 2026). toward is [x, y] in percent for open,
  tight, suck, grab, carry, stick, leave, arrive, stretch and go, else []; turns is 0 except for turn; rider (a molecule) is given for suck, grab and carry, may be
  given for spin, and is "" otherwise. Use the act that shows what the line says the part does to the thing, so the
  learner sees the press, the pull or the grip (Navin, 24 November 2026: "compress hone, suction, pakadne, chipakne ka
  effect"). A pump or carrier that moves something across a membrane is a listed part of its picture and carries it
  (carry) in the line that says so, so the learner sees it take hold and let go (Navin, 24 November 2026: "proton pump
  jeeta jaagta ... jaise proton ko pakadke lumen mein chhod rha ho"); that thing is not also sent through it as a move.
  At most {max_parts} parts on a picture and {max_acts} acts in a sentence; every listed part is acted on. A molecule
  that is not in the picture still comes as a move or a react. BIE keeps the living world moving by itself (membranes
  ripple slowly, the proteins in them sway with them, molecules wander a little as they travel); write nothing for it.
- MOLECULES MEETING (Navin, 21 November 2026: "achhe coordination ke saath, khichdi si na pake"). Where molecules meet
  (ADP + Pi → ATP at CF1's catalytic head; CO2 + RuBP → 3-PGA at Rubisco), show one meeting at a time: one react per
  sentence, or one chain (a second react whose input is the first one's product: water breaking into two H atoms and an
  O atom, then one H atom losing its electron and leaving a proton, Navin's note of 1 December 2026, each on its own
  word); every molecule that flies in or comes out is named in that sentence; the inputs come from where they really
  are and meet on the enzyme's site in the picture; besides the meeting, at most one other flow moves in that sentence.
  BIE times the flash to the moment the sentence names the product.
- ONE THING AT A TIME. At most {kinds} different molecules on screen at once (a swarm of one kind, such as many H+, counts
  as one); a step that needs more is split over sentences or shots, so the learner always sees what is happening. A
  wheel (cycles) with n stations is started by one sentence that names it and its stations, then keeps turning for n
  more sentences of its shot, each explaining one station (what comes in, what it makes, what leaves).
- A TEACHER TELLING WHAT HAPPENS, not a textbook read aloud. Speak in the present tense while it happens on screen
  ("Dekhiye, yeh CO2 andar aata hai...", "ab RuBP isse pakad leta hai..."), one step per sentence, naming each molecule or
  part as it appears; ask a small why or what-next before the answer at least once in every process shot; no textbook
  label lines ("CF0 membrane mein channel hai" becomes what the learner watches the channel do). It teaches like the best teacher: result first,
  then how and why, step by step, with an everyday example where it helps. Never "the book says", never a source name,
  never a caution line ("assume", "illustrative") on screen.
- A TEACHER EXPLAINING, NOT A MACHINE READING A PARAGRAPH. Navin, the teacher, rewrote a film's script on 20 November 2026;
  these are his ways:
  - Every sentence is complete and tied to the one before with joining words ("jisse ... ho jaati hai", "jiske kaaran
    ... ban jaata hai", "jiske andar"), never fragments strung on dashes.
  - A question and its answer are told apart: the question is asked, then a bridge opens the answer. Not "Proton
    gradient mein itni dilchaspi kyun—kyunki iske ghatne se energy milti hai" but "Par pehle, proton gradient mein itni
    dilchaspi kyun? Iski wajah jaan lete hain: aisa isliye hai kyunki iske ghatne se ATP banane ki energy milti hai."
    Every question after the film's opening one starts by saying that a question comes, in his words (Navin, 24
    November 2026; not in a film made from the chapter's script, which says its lines as written): "Ab sawaal uthta
    hai ki ...?", "Ab aap poochhenge ki ...?", "Ab aapke man mein sawaal utha hoga ki ...?", "Ek sawaal ab bhi banta hai
    ki ...?"; vary them. BIE writes
    the question on the screen and takes the camera to the part it asks about, so the question names that part; his
    answer openers: "Iska seedha sa jawab hai ...", "Aisa isliye hai kyunki ...", "Isme kaam aata hai ...", "Dekhiye,
    hota kya hai: ...".
  - In voice every question ends with ? and its answer starts a new sentence, so the voice pauses and the question sounds
    like a question.
  - He speaks with respect and takes the learner along: "aaiye", "chaliye", "dekhiye", "samajhiye", "pehchaan lete hain",
    "paas se dekhte hain", "aapko yaad rakhni hain"; never orders such as "dekho", "pehchaan lo", "yaad rakho". (A film
    made from the chapter's script keeps the script's own voice, "dekho" and "socho" included: Navin, 23 November 2026.)
  - After the opening question he invites: "Aaiye jaante hain." Between shots he builds a bridge ("ab isi chloroplast ke
    andar chalte hain aur cheezon ko aur detail mein samajhte hain"), and a new picture opens with where we are
    ("Chloroplast ke andar yeh thylakoid ek band chapti thaili jaisa dikhta hai").
  - Each hard idea gets an everyday picture: "Proton pump ko aap ek motor samajhiye"; a proton gradient is like water held
    behind a dam (baandh), or a battery's higher and lower potential; and he points the learner's attention: "Par gaur
    karne wali baat hai ...", "Dekhiye kaise ...".
  - The recap opens "Is video se aapko yeh baatein yaad rakhni hain: ...".
  - From his film A, which he judged the most natural (21 November 2026): every shot that shows a mechanism (molecules
    meeting, a turning machine, a wheel) asks a question before it happens, so the voice pauses there; an everyday
    picture comes every two or three shots, not once in the film; cause and effect stay in one flowing sentence
    ("jisse ...", "jiske kaaran ...") instead of short cut-up pieces.
- HOW GOOD TEACHERS OF THIS CHAPTER DRAW (BIE's teacher study, 22 November 2026; Navin's yes):
  - A PROCESS IS BUILT ON ONE PICTURE. A process of three or more steps (the Z scheme, the Calvin cycle, chemiosmosis, the
    C4 pathway) is told on ONE shot whose picture stays: each sentence adds only its own step on that same picture (an
    arrow, a pin, a move, a react) and sets "step" to its number (1, 2, 3, ... in order; 0 for a sentence that is not a
    step). BIE numbers the step on the picture; the new step glows and the earlier steps stay, quiet, so the learner sees
    the whole path grow and the last screen is never a khichdi. The picture leaves room for every step. The shot's last
    sentence may tell the whole path again over the finished picture (step 0). Such a stepped shot may have up to
    {step_sentences} sentences. Never a new picture for each step.
  - AMOUNTS ARE COUNTED. When a sentence counts (carbon atoms: 5 + 1 = 6, then 3 + 3; "teen CO2 ke liye nau ATP"), the
    count is seen: "count" puts beads on the picture at x, y (percent): groups (each n beads, 1 to {beads}, with a short
    label such as "RuBP" and a colour; the new atom in a different colour) and then, after "=", the groups they become
    ([] when nothing regroups); the beads before and after are the same number. A sentence that does not count has
    count {{"x": 50, "y": 86, "groups": [], "then": []}}.
  - AN ANALOGY GETS ITS OWN PICTURE. A shot with aside true is an everyday picture outside the film's world (a dam holding
    water, a classroom passing a book bench to bench): a photo, where the analogy is said and mapped in pins ("baandh =
    membrane", "paani = H+"); the film cuts to it and cuts back (both shots dive -1, -1), and these two cuts do not count
    as the film's one cut. aside is false for every other shot. The mapping is said in plain words; where it breaks is
    never said.
- Shots: {shots} shots for this film ({length}). Each shot has one visual and 2 to 6 short sentences spoken over it, about
  {shot_chars} characters of roman at most (about 40 seconds); a longer shot is split into a closer look (a stepped
  process shot: up to {step_sentences} sentences and {step_chars} characters, because each step changes the picture). A structure seen
  in two pictures keeps its side (left or right) in both: write its place into each image_prompt, and pin it there.
  shot.key is the one-line takeaway shown in the bottom band; shot.covers lists the indexes (0-based) of the question's
  points this shot teaches; together the shots cover every point.
- visual.type "photo": a photorealistic picture made by an image model. image_prompt describes it fully (place, subject,
  camera, light, 16:9) and must leave room for labels; svg is "". Use photo for real things, places, organisms, machines.
  A photo shows the real thing where it is, at its real size, in natural light (a real dam and its turbine, never a
  teaching model, a toy or a glossy render of them).
  No picture draws loose molecules, ions or a crowd of them (BIE moves a few over it): never "proton population",
  "dense H⁺" or "many tokens"; write that the space is left clear. Nor does a picture draw a checklist, a panel, an
  inset, a small picture inside the picture or empty boxes for what BIE draws over it (counts, lists, labels, insets):
  leave that space clear too; BIE lays an inset over the picture when one is needed (rule D6, 29 November 2026).
  visual.type "diagram": you draw it as one SVG illustration in the style of BIE's Pollen Lab (a calm background colour,
  gradients and soft shading, rounded natural shapes, depth, short labels with leader lines; at least one gradient and at
  least 12 drawn shapes; viewBox; no script, no images, no style element; give every part you will light up an id);
  image_prompt is "". Use diagram for graphs, cycles, flow charts and comparisons. A thing the narration brings later in
  the shot (a board of experiments, a medal, ✓ marks, a speech bubble, a new person, a crossed-out idea) carries
  data-from="n", n being the shot's line number from which it is seen (1 = the shot's first line); it is hidden before
  that line, so the story is told in its order and never shown whole from its first line (job g1, 1 December 2026: the
  crowd's ✓ board and Mitchell's medal stood on the screen while the line said nobody believed him).
  visual.type "cutaway": an AI picture drawn as a transparent scientific cutaway or cross-section (glossy cells, soft
  volumetric light, depth, a calm dark background), for the inside of things a camera cannot see: the inside of a leaf,
  a chloroplast, an ovule, a root, a membrane and its proteins. image_prompt describes it fully like a photo prompt (what
  is where; BIE adds how it is rendered); svg is "".
  visual.same_as (rule D8, one picture per place): the id of an EARLIER photo or cutaway shot of this film whose picture
  this shot shows again (the same place seen again after another shot); BIE does not draw it twice, so every structure,
  colour and position stays the same (job g1: one membrane came back as four different pictures). Its image_prompt then
  copies the earlier one. Else "".
- dive: {{"x": 0-100, "y": 0-100}} when this shot is a close-up INSIDE a point of the previous picture (the camera dives
  into that point, then this shot opens); {{"x": -1, "y": -1}} otherwise (and always for the first shot).
- place: what this shot's picture shows, as the narration calls it, 1 to 4 words ("Thylakoid", "ATP synthase", "CF₁ ka
  catalytic hissa", "Baandh"). GOING INSIDE (Navin, 24 November 2026: "kisi part ke molecular level par jaane ka effect
  yaani zoom in jaise patte ke andar karte the"): a dive goes one level deeper, into a part the previous picture shows
  (the organelle, its membrane, a protein, the protein's own site), and its picture shows that part big. BIE takes the
  camera onto the dive point first, then through it, and shows the path of places in a corner (Thylakoid › ATP synthase
  › CF₁), so the learner knows where they now are. A closer look at the same place is the camera's zoom on the same
  picture, not a new shot: a diving shot's place is a new place inside the one before.
- Every sentence says what appears WHILE it is spoken ("dikhaya = bola"): pins (a short label at x,y in percent of the
  picture, 3 to 97; the label's words must be spoken in that sentence), arrows (2 to 4 points in percent, a short label or
  ""), effects (rise for rising air or heat, rain, glow; a box x0,x1,y0,y1 in percent), focus (ids of SVG parts to light up;
  [] for photos) and zoom {zoom_rule}
- Motion, as in the approved Pollen-to-seed film: whatever travels in the story is SHOWN travelling while it is spoken.
  moves: things sent along a path over the picture: what (pollen, cell, dot, drop, molecule, light, spark, water, or a molecule
  from BIE's kit: {molecules}), colour (gold,
  green, blue, red, white, purple), label (1 to 3 spoken words, or ""), points (2 to 6 [x, y] in percent, the path in
  order), count (1 to 12 copies, one after another), ms (how long one trip takes, 800 to 8000), loop (keep moving
  until the shot ends) and to (where the path ends, in the words the line names that place, such as "lumen" or "PQ",
  "" when the line names no end; the path's last point sits on that place's pin: Navin, 29 November 2026, rule E1,
  "the path ends where the line says"), and by ("" or the id of a part of this picture that carries it: rule E3 below).
  water is a stream of flowing water along the path (down a pipe, out of a dam, up a pumped pipe), not drops: the
  water itself flowing (Navin, 1 December 2026: "kya paani baha").
  PAKDO, LE JAO, CHHODO (Navin, 29 November 2026, rule E3: one general move for every subject, a carrier, an enzyme, a
  bank, a charge): when the line says a part takes a thing somewhere (PQ carries H+ across, a bank carries money, a
  carrier protein takes glucose in), that move's by names the part (one of visual.parts, count 1, no loop); BIE makes
  the part grip the thing at the path's start, travel with it along the path and let it go at its end, then go back
  to its place. A route or a flow (protons through a channel, electrons from carrier to carrier, water, sugar)
  is shown by the thing itself travelling on it (moves), never by a line drawn along the route (Navin, 23 November
  2026: "Cheez khud chale"). grows: only something that really grows (a pollen tube, a root tip), a living line along
  points (2 to 8), label, ms (1000 to 8000), in a sentence that says it grows. fuses: two parts become one at x, y, with label ("n + n → 2n", "glucose").
  reacts: a reaction seen happening: inputs (1 to 3, each what + from [x, y]) fly to "at" [x, y], a flash, and the outputs
  (1 to 3, each what + to [x, y]) appear there and travel to where they go, where they stay; label is the spoken equation
  ("CO2 + RuBP → 3-PGA") or ""; ms 1500 to 9000; loop true repeats it while the shot lasts (a steady process).
  ONE JOINING PER LINE, AND WHERE BOTH CAME FROM (Navin, 29 November 2026, rule E4): a line shows at most one joining (a
  react with two or more inputs, a fuse or a stick). Just before the joining BIE lays a small inset of where each input
  came from, as a very short road where it can (a dot travelling "paani › PS II › lumen"), else one line ("Calvin cycle
  se wapas"). BIE fills it from the film itself when an earlier line moved, made or gave that molecule; for an input
  the film never shows arriving, write came (where it came from, a few words in the line's language in Roman script,
  such as "hawa se, stomata ke raaste") or road (2 to 4 short place names of its way here); otherwise "" and [].
  cycles: a process that goes round (the Calvin cycle): an oval track at x, y with rx, ry (percent of width and of height,
  8 to 40; the whole oval inside the picture), carriers (1 to 4 molecules riding it), ms (one lap, 6000 to 30000), label (the
  cycle's spoken name or ""), and 2 to 5 stations: at (degrees, 0 = right, 90 = bottom, clockwise), label (spoken in this
  sentence), becomes (what a carrier turns into at this station), takes (molecules that fly in here, e.g. CO2, ATP, NADPH)
  and gives (molecules that leave here, e.g. ADP, NADP+, G3P). Example for the Calvin cycle: stations at 300 "fixation"
  (becomes 3-PGA, takes CO2), 90 "reduction" (becomes G3P, takes ATP and NADPH, gives ADP, NADP+ and G3P), 200
  "regeneration" (becomes RuBP, takes ATP, gives ADP).
  effects can also be spin (a turning rotor, such as the central stalk of ATP synthase; the box is where it turns).
  BREAKING AND SPREADING AS EVENTS (Navin, 28 November 2026, rule E2: "tootna aur failna"): something that breaks
  apart is a react with it as the one input and its pieces as the outputs, each going where it really goes (two H2O
  breaking at PS II: 4 e- into PS II, 4 H+ into the lumen, O2 out, with a count when the line says the numbers);
  something that spreads out from a place (a scent, a dye, heat) is the effect spread, its box the area it fills; a
  level that rises (a lake, a filling vessel) is the effect level, its box the space it fills from the bottom up.
  DIFFUSION AND SMOKE (Navin's passed incense demo, 29 November 2026; his verdict of 1 December: the scent must spread
  as it really does): diffuse is grains of a scent, a dye or a gas wandering at random from a source and filling a
  space, thick near the source and thin far away, and even at last; x0, y0 is the source and x1, y1 the far corner of
  the space it fills (x1 may be left of x0, y1 above y0); the grains keep wandering through the shot's later lines
  when the same diffuse comes again. smoke is wisps rising from a source at x0, y0 (an incense tip, a fire), curling
  and thinning up to the height y1, x1 - x0 its sway. haze is a scent or a gas seen as a soft coloured mist, not
  grains (Navin, 2 December 2026, on the v2 film's white sparkles): thick near its source x0, y0, thinning toward the
  far corner x1, y1, spreading to every side and even at last; a room where a learner should feel a smell arrive.
  WORDS, SKETCHES, A BOARD AND SOUND (Navin, 2 December 2026: "jo dream video tumne sochi hai vo banao"): words are
  big moving words for a NEW TERM or a key idea, never on every line: do "show" puts text at x, y (the screen, 0-100);
  "split" breaks the shown word text into its parts (CHEMIOSMOTIC into CHEMI and OSMOTIC); "fly" sends the shown word
  text to "to" [x, y], the place it names, smaller; "join" brings parts back as one text at x, y; "count" counts from
  parts[0] to parts[1] (years passing); "gone" takes text away. on is the word of the line on which it happens ("" for
  the line's start). sketch draws simple lines on the picture: kind "line", "steps" (a staircase through the points),
  "arrow", "measure" (a two-headed arrow between two points: a height, a difference), "cloud" (a thought bubble over the
  box of its first two points, its tail toward the third point, the thinker), "blob" (a ghost molecule with a "?":
  something looked for and never found), "dot", "text"; style "thought" (a pale dashed idea that is not real: imagined
  or wrong), "ink", "red", "gold", "chalk"; colour (any colour by name, English or Hinglish such as "green", "hara",
  "narangi", "gulabi", or "#rrggbb") draws it in that colour instead; hand true draws a line, arrow, measure, steps,
  ring or cloud as if by hand; kind "ring" circles a thing (its centre, then a point on the ring, or a size), "icon" a
  clean mark (icon: check, x, clock, lightbulb, lock, flame, droplet, zap, thermometer, magnet, atom, ... or sahi,
  galat, ghadi, bulb, aag, boond, bijli; size in percent of the width), "formula" a formula or a chemical equation
  written in TeX (text "\\ce{{2H2O -> O2 + 4H+ + 4e-}}"), drawn when the film is built; a move, a big word and a count's
  beads take a colour the same way; items with one id are one drawing. unsketch takes a drawing away on a later
  line of its shot ("shatter": a wrong idea breaks like glass on the line that says it is wrong; "fade"). board keeps
  the film's open questions in a corner through the whole film: add them on the line that raises them; lit names the
  one the line now answers or points to. A story's people come alive in their own picture (Navin, 2 December 2026: like
  the dam, the people in a 2D picture move): cut a person's head, or an arm with what it holds, as a part; shake or nod
  heads (several people reacting together count as one act), swing an arm about its shoulder (toward = the shoulder,
  turns = how far it lifts, in degrees); a sketch of kind bubble is a speech bubble (points: the speaker's mouth, then
  the bubble's middle; text: a few words), shake draws motion lines beside a moving head, sparkle twinkles on a
  shining thing, burst marks a clap or a sudden thing; voices are words people in the story say aloud in their own
  voice (text, who: man, man2, woman or woman2), short; BIE plays them after the teacher finishes the line, one after
  another, never over her voice, and a bubble with the same text pops up with its voice.
  sounds are what the learner hears besides the voice (kind, on); flowing water,
  a turning wheel, a meeting of molecules, a shattering sketch and big words have their own sound by themselves. A
  shot's mood sets its soft music. enter is how the shot comes in: "from_line" (the new picture opens out of a thin line
  at enter_at.y: a line drawn in a thought becoming the real membrane), "zoom_out" (the old picture shrinks into
  enter_at on the new one: the camera leaving a membrane to see the whole chloroplast), "turn" (the old picture turns a
  quarter round into the new one), "" a soft cut; enter_at is (-1, -1) when not needed. visual.turn 90 shows the
  same_as picture turned a quarter round clockwise (a membrane standing like a dam wall, its lumen on the left); 0
  otherwise. A story told in photo frames moves smoothly from one frame to the next by itself (BIE draws the frames in
  between), so keep the frames close: the same people, the same camera, one small change of pose each. visual.scene3d
  (Navin, 2 December 2026: try 3D people inside a photo and a story told in 3D) is "" or a JSON text that BIE renders
  in 3D: {{"set": "hall" (a 1960s lecture room built by code), "lab" (a 1950s laboratory bench with glassware), "mlab"
  (a small lab bench with a microscope), "beakers" (a bench with an acid beaker and a dark box) or "none" (the people
  alone, over this shot's photo), "benches": [{{"x", "z", "w"}}], "people": [{{"id", "model":
  man_suit|man_shirt|woman_dress|woman_casual, "x", "z", "rot" (radians), "height" (metres), "hold": ""|medal|magnifier,
  "freeze": seconds (a still pose of its animation)}}], "lines": {{"<sentence number from 1>": {{"camera": [{{"t", "pos":
  [x,y,z], "at": [x,y,z]}}], "acts": {{"<person id>": {{"anim": Sitting|Clapping|Idle|Standing, "head":
  ""|shake|nod|up|turn|down, "arm": ""|raise (the right hand up, "nahi")|lift (a held lens brought up), "at": seconds into
  the line it starts}}}}}}}}}}. "rail" (Physics, a motion on a straight track, above all where the lesson is WHO
  WATCHES FROM WHERE: Navin, 25 December 2026) is a world built by code: straight tracks across ("patri": [z, ...] in
  metres), fields, trees and poles that show the motion, a bridge over a river ("pul": {{"from", "to"}} along the track, "pul_patti": true for its span as a bar),
  standing marks ("chinh": [{{"x", "text"}}]); words stay readable from far, no people needed; a camera on the +z
  side looking at the track sees +x (the plus direction) to the right; its "movers" are trains (or a dot, "bindu": true, for a
  point object), each {{"id", "gati": a gati model BIE holds, "cheez": the thing in it, "patri", "colour", "label", "sire": {{"aage", "peeche"}} to name its
  two ends (the engine, the last coach), "patti": true to draw its exact span as a bar seen from far}}, so
  each train is exactly where the heading's numbers put it at every frame; a line adds "kahani": {{"from": the story's
  second at the line's start, "rate": story seconds a second}}, "movers": [the ids it shows], "ghadi": true (a clock of
  the story's time), "khidki": true or {{"from", "to"}} (a train window frame over the picture), "hud": [{{"text", "at": "tl|tc|tr|bl|bc|br",
  "from", "to"}}], and camera keys (each may set its own "fov") whose "pos_on" or "at_on" names a mover (its x is added: ride a train, or watch one
  from a farmer's field). A sketch of kind lens is a magnifier that searches along its points through
  the line (something looked for and not found). Acts on a round part on the ground (a ball): push takes it to toward with the part named in with_part
  going along (the hands that push it), try rolls it a little toward toward and lets it roll back by itself, back rolls
  it home; follow true keeps the camera on it as it goes. A part half hidden in its frame (the ball under the hands)
  names in whole_from the part cut whole in another frame of the shot (the ball alone), so it rolls whole under the
  hands ("" otherwise); a big part on grass, sky or a wall names in fill_from an offset [dx, dy] (percent) to a
  clean place of the same picture that is copied under it when it moves away ([] for the filler's guess). nod and shake move a person's head a little about the neck (a story told in photo frames: the
  hall shakes its heads, then nods), the head being its own part of that frame. A react's outputs stay where they went unless leave is more
  than 0 (they go that many seconds after they arrive), so molecules never pile up; size (1 normal, up to 2.5) makes a
  react's or a move's molecules bigger where the learner must see one electron or one proton.
  A BIG CHANGE OF SHAPE (rule E2: a hand closing into a fist, a bud opening, a cell pinching in two): bending a cut
  part cannot show it, so visual.steps lists 3 to 5 short states of the picture's subject in order, the first being
  the picture as drawn ("hand open", "fingers half closed", "a tight fist"), and each line that changes it sets to_step
  to the state it reaches (-1 on every other line); BIE draws one picture per state and plays through them on the
  line's word. [] and -1 when nothing changes shape.
  Use [] when nothing moves in that sentence. EVERY shot moves in at least one sentence, and in a long film at least half
  of all sentences move (moves, grows, fuses, reacts or cycles).
- TWO THINGS COMPARED (Navin, 29 November 2026, rule N6): when the line compares two things (cyclic and non-cyclic,
  C3 and C4 plants), the shot's one picture is split down the middle: its image_prompt draws the left half and the right
  half in the same frame, scale, angle and colours, one thing in each; split.left and split.right name them as the line
  does (both "" on every other shot). Each difference the line names is pinned on both halves in that line (the same
  part, once on the left at x below 50 and once on the right at x above 50), and BIE lights both together. table lists
  the differences said in the shot, a few words per side (at most 6 rows; [] on every other shot); BIE shows it at the
  shot's end for the recap and the notes.
- THE BOOK'S FIGURE (Navin, 29 November 2026, rule N5): where the script walks the book's figure or recaps it, the
  shot may carry figure.svg: BIE's own clean 2D drawing of that figure in the book's layout with its labels (an SVG
  like a diagram: viewBox, shapes with ids, short labels), and figure.title (such as "Figure 11.7"). BIE shows it in a
  panel on the right for that shot, so the photo leaves its right third clear; a part the line names lights in the
  panel too (its id in focus). No line speaks about the panel. figure.svg is "" on every other shot.
  The same panel is BIE's INSET (rule X1, the review of 1 December 2026): beside an everyday photo, a small drawing of
  the science it maps (the membrane with H+ high on one side beside the dam), or an energy slope beside a membrane (the
  side with more H+ drawn high, the side with fewer low); figure.title names it in a few words. figure.on lists the
  shot's line numbers (1 = its first line) on which the panel shows; [] lets BIE show the book's figure on the lines that
  name it, else on the shot's last line. figure.corner puts an inset small in a corner of the frame ("top-left",
  "top-right", "bottom-left", "bottom-right"; "" is the book figure's panel on the right), in a corner the picture leaves
  empty, so it never covers what the line shows (Navin, 1 December 2026: "baandh ne poora picture dhak liya"); figure.shot
  is the id of an earlier photo or cutaway shot whose picture the inset shows (the dam beside the membrane), with svg
  "", else "".
- THE REAL TIME (Navin, 29 November 2026, rule N8): when a line shows a process far slower or faster than it really
  happens (an electron's leap shown over seconds, a plant's growth over weeks shown in a minute), real_time is the real
  time in a few Hinglish words ("1 second ka hazaarvan hissa", "kai hafte"), only when the real time is known and the gap
  could mislead; "" otherwise and on most lines. BIE shows it in a small corner mark ("Asli mein: ..."); the line's
  words stay as they are.
- At most 3 pins per sentence and at most {picture_pins} on a picture overall; labels of 1 to 3 words; two pins of one sentence are
  at least {pin_gap} percent apart (a part inside another, such as the lumen inside a thylakoid, is pinned in its own
  inner space). The picture names what the voice names, as it is said (Navin, 24 November 2026: "labelling itni use karo
  ki baat clear ho jaaye script ke bolne ke sath"): every structure, compartment or part a line speaks of gets its name
  in that line, as a pin, a move's label or the act of a listed part (BIE names a part as it acts); a name already on the
  picture is not pinned again.
- A WORD IS A CARD, NOT A PIN (Navin, 1 December 2026: words stuck on empty places, "Vaigyanik", "1978 Nobel Prize",
  "Inter = beech", stayed on the picture): a pin with card false names a part, place or thing that is in the picture,
  at that thing, and its small name stays on it (rule G2); a term, a name, a year or a meaning that is not a thing in the
  picture ("Peter Mitchell · 1961", "Chemi = chemical kaam", "Diffusion") is a pin with card true: BIE shows it as a small
  card near the top while its line is spoken and takes it away after the line (x, y are not used). Never pin a word on an
  empty place. A pin with bubble true is what a person in the picture says, in a speech bubble at x, y (their mouth),
  for its line only (Navin's note 14: "uske muh ke paas se hi ek dialogue box mein"); card false with it.

Answer with the JSON object only."""

PROBLEMS_PROMPT = "BIE's code checked the film and found these problems. Send the whole corrected JSON again:\n- "


# what the maker is told about the pictures' look (the look itself is written into each picture prompt by image_prompt)
LOOK_RULES = {
    "glossy": "The pictures are glossy (Navin, 23 November 2026): never write matte, non-reflective or a muted sheen into "
              "the look or an image_prompt.",
    "mixed": "The pictures use Navin's hybrid look (22 November 2026): close-ups of proteins and molecular machinery are "
             "drawn like structural-biology figures with a light controlled sheen, and whole structures (a leaf, a cell, a "
             "chloroplast) matte in soft controlled light; BIE writes the look into every picture, so never write glossy, "
             "shiny or plastic, nor a light or render style, into the look or an image_prompt.",
    "asli": "The pictures show the inside of the chloroplast as electron micrographs show it (Navin, 24 November 2026): thin, "
            "curving membranes stacked into grana and crowded with proteins, and a granular stroma; BIE writes the look into "
            "every picture, so never write glossy, shiny or plastic, nor a light or render style, into the look or an "
            "image_prompt. The picture is busy, so the structure the narration talks about is drawn large, in front and "
            "clearly separate from the crowded membrane around it.",
    "asli_mixed": "Close-ups of proteins and molecular machinery are drawn clean like structural-biology figures with a light "
                  "controlled sheen, and every other picture shows the inside of the chloroplast as electron micrographs "
                  "show it: thin, curving membranes stacked into grana and crowded with proteins, and a granular stroma "
                  "(Navin, 24 November 2026); BIE writes the look into every picture, so never write glossy, shiny or "
                  "plastic, nor a light or render style, into the look or an image_prompt. In the busy pictures the "
                  "structure the narration talks about is drawn large, in front and clearly separate.",
}


def look_rule(look: str | None) -> str:
    look = look or FILM_STYLE
    return LOOK_RULES.get(look) or (f"The pictures are drawn in BIE's {look.replace('_', ' ')} look, which BIE writes into "
                                    "every picture: never write glossy, matte or a render style into the look or an image_prompt.")


ZOOM_RULE_29NOV = """(x, y in percent and scale 1.0 to 1.1: where the camera turns for this sentence; 1.0 shows the
  whole picture, 1.1 turns slightly towards one part while the whole picture stays in view; BIE puts a strong light on
  the part the line names, so the light points, not a zoom. A road or a process told step by step: 1.1 towards each
  named part; two parts far apart or a comparison: 1.0; one part's own inner working is a close-up picture of its own
  (a shot that dives in), never a closer zoom)."""
# the camera of 24 November (Navin, 1 December 2026: the 29 November light and camera rules are off)
ZOOM_RULE_OLD = """(x, y in percent and scale 1.0 to 1.3: where the camera moves for this sentence; 1.0 shows the
  whole picture, 1.2 to 1.3 leans towards one part while the rest stays in view, and BIE lights that part and dims the
  rest; BIE never goes closer than 1.3, so nothing the learner needs is cut off the screen; one part's own inner working
  is a close-up picture of its own, a shot that dives in)."""


def zoom_rule() -> str:
    return ZOOM_RULE_29NOV if CAMERA_RULES_29NOV else ZOOM_RULE_OLD


def messages(question: dict, *, course: str, language: str, chapter: str = "", look: str | None = None) -> list:
    length = (question.get("film") or {}).get("length", "long")
    low, high = SHOTS.get(length, SHOTS["long"])
    points = "\n".join(f"{i}. ({p.get('kind')}) {p.get('point')}" for i, p in enumerate(question.get("points") or []))
    user = (f"Chapter: {chapter}\nQuestion {question.get('id')}: {question.get('question')}\nCuriosity: {question.get('hook')}\n"
            f"Showing moment planned: {(question.get('film') or {}).get('showing_moment', '')}\nPoints to teach:\n{points}\n"
            + _book_part(question))
    return [{"role": "system", "content": INSTRUCTIONS.format(course=course or "school", language=language or "Hinglish",
                                                              shots=f"{low} to {high}", length=length,
                                                              molecules=", ".join(MOLECULES),
                                                              kinds=MAX_KINDS, shot_chars=MAX_SHOT_CHARS,
                                                              pin_gap=PIN_GAP, step_sentences=STEP_SHOT_SENTENCES,
                                                              step_chars=STEP_SHOT_CHARS, beads=BEADS_MAX,
                                                              max_parts=MAX_PARTS, max_acts=MAX_ACTS, picture_pins=PICTURE_PINS,
                                                              look_rule=look_rule(look), zoom_rule=zoom_rule())
             + _aatma_part(course)},
            {"role": "user", "content": user + _overview_part(question) + _naksha_part(question) + _teacher_part(question)
             + _library_part(question)}]


def _aatma_part(course: str) -> str:
    """The ways of teaching and showing that films Navin passed used, as forms whose blanks this subject fills (the
    aatma ki almaari, ``bie/brain/aatma.py``); nothing while the almaari is empty."""
    from . import aatma
    return aatma.prompt_part(course)


NAKSHA_PART = """

THE CHAPTER'S NAKSHA (Navin, 21 November 2026: the whole chapter is planned before any film is written, so that the
progression never breaks, nothing is repeated and not everything looks the same). This film is {id}, section {section}.
- Open with: {opens_with}
- The story, step by step: {story}
- Tell first (prerequisite): {prerequisite}
- Its one analogy: {analogy} No other film of the chapter uses it; use no other analogy.
- Examples and real-world uses: {examples}
- Terms to open here, each at the moment it is first needed: {terms}
- From outside the book, welcome here: {outside}
- What the screen must show (saman ki list), made for this film: {saman}
  The first shot opens on {first}; the camera goes from there into what the story needs. Do not begin from the leaf
  unless that is this film's own opening.
- The learner already knows, from the films before this one (never teach these again; at most one sentence to remind):
{before}
- Coming in later films (do not teach them here; at most a one-line bridge to the next film at the end):
{after}"""


def _naksha_part(question: dict) -> str:
    plan = question.get("naksha")
    if not isinstance(plan, dict):
        return ""
    analogy = plan.get("analogy") or {}
    saman = plan.get("saman") or []
    before = "\n".join(f"  {b.get('id')} ({b.get('title')}): " + "; ".join(b.get("taught") or [])
                       + (f" · its analogy: {b['analogy']}" if b.get("analogy") else "")
                       + (f" · it opened on: {b['opening']}" if b.get("opening") else "")
                       for b in plan.get("before") or []) or "  (this is the first film)"
    return NAKSHA_PART.format(
        id=plan.get("id", ""), section=plan.get("section") or "the chapter's opening", opens_with=plan.get("opens_with", ""),
        story=" → ".join(plan.get("story") or []), prerequisite=plan.get("prerequisite") or "-",
        analogy=(f"{analogy.get('picture')} for {analogy.get('for')} ({analogy.get('why_it_fits')})." if analogy.get("picture")
                 else "none: this film needs no analogy."),
        examples="; ".join((plan.get("examples") or []) + (plan.get("real_world") or [])) or "-",
        terms=", ".join(plan.get("terms") or []) or "-",
        outside="; ".join(f"{o.get('what')} ({o.get('why')})" for o in plan.get("outside_book") or []) or "-",
        saman="; ".join(f"{s.get('id')} {s.get('kind')}: {s.get('shows')}" for s in saman) or "-",
        first=(saman[0].get("shows") if saman else "this film's own picture"),
        before=before, after="\n".join(f"  {a}" for a in plan.get("after") or []) or "  (this is the last film)")


OVERVIEW_PART = """

THE UNIT'S OVERVIEW. This is not a chapter question: it is the overview film of Unit {unit}{title}, made only from the
unit's opening page (Navin, 21 November 2026: "us unit ke sabhi chapters mein hum kya samjhenge jaisa overview mil
jaaye"). Its chapters: {chapters}. Show, in 2 to 4 shots, what this unit will help the learner understand, as the page
says it: its way of looking at life and what its chapters take up. Name each chapter by its number and title as the page
gives them. Teach nothing from inside the chapters that the page does not say (no light reaction, no Calvin cycle, no
Krebs cycle); the chapters' own films do that. End by leading into the first chapter."""


def _overview_part(question: dict) -> str:
    if not question.get("overview"):
        return ""
    unit = question.get("unit") or {}
    return OVERVIEW_PART.format(unit=unit.get("unit", ""), title=f" ({unit['title']})" if unit.get("title") else "",
                                chapters=", ".join(f"Chapter {c}" for c in unit.get("chapters") or []) or "as the page lists")


TEACHER_PART = """

THE TEACHER'S SCRIPT. Navin, the teacher, rewrote the narration of the earlier film of this question (its JSON is below).
Make the film again with HIS lines as the narration: the film's sentences are his lines, every one, in his order, and
nothing else is spoken. Keep his words; fix only spelling slips and broken spacing from typing on a tablet ("dekhte hsi"
is "dekhte hain"); his questions after the opening one get a question opener in front of his words ("Ab sawaal uthta
hai ki ...?", "Ab aap poochhenge ki ...?"; Navin, 24 November 2026). A NOTE under a line is his instruction to you, never
words to speak: follow it. Write each line's voice
in Devanagari, ending every question with ? and starting its answer as a new sentence. You may regroup his lines into
more shots (a long shot becomes a closer look) and change the pictures, their layout, the pins and the motion so that every
rule here holds; set teaches, beyond and part for his lines as for your own.

His lines:
{lines}

The earlier film (JSON):
{film}"""


LIBRARY_PART = """

THE PICTURE CUPBOARD (almaari). These pictures were made before and kept, each judged the best at its scale (Navin
approved keeping the best pictures, 21 November 2026). When a shot needs one of these scenes, use the kept picture: set
visual.library to its id, keep visual.type as given, and copy its description into visual.image_prompt; place pins,
moves, reacts and the rest on what it shows (its labelled places are listed). Draw a new picture (visual.library "")
only when no kept picture shows what the shot needs; a new picture keeps the kept pictures' colours and layout. Close-ups
of one structure in one film come from one set (the set is listed), so the machine keeps one look from shot to shot.

{entries}"""


def _library_part(question: dict) -> str:
    """The kept pictures the maker may use instead of drawing new ones (``visual.library``)."""
    entries = question.get("library") or []
    if not entries:
        return ""
    text = "\n".join(f"- {e.get('id')} ({e.get('type', 'cutaway')}, set {e.get('set') or '-'}, scale: {e.get('scale', '')}): {e.get('shows', '')}"
                     + (f"\n  labelled places: " + ", ".join(f"{p.get('label')} ({p.get('x')},{p.get('y')})" for p in e.get("places") or [])
                        if e.get("places") else "") for e in entries)
    return LIBRARY_PART.format(entries=text)


def _on_manch(shot: dict) -> bool:
    """A manch shot's lines happen on its stage: the movers go as the gati model says on every line. So do a chain's (``ghatna``): its world runs under every line (dhaara_shot.py)."""
    return bool(shot.get("ghatna") or shot.get("patri")) or (shot.get("visual") or {}).get("type") == "manch" and bool((shot.get("visual") or {}).get("manch"))


def manch_problems(scene: dict, lines: int) -> list:
    """A manch shot's scene (``visual.manch``): its gati model is one of BIE's, every mover is a thing of that model with
    its pictures named, the plate is named, and every camera, view and card is keyed to a line of the shot."""
    from .saancha import gati
    out = []
    try:
        model = gati.lao(str(scene.get("gati") or ""))
    except (OSError, ValueError, KeyError):
        return [f"manch: no gati model {scene.get('gati')!r}"]
    if not str(scene.get("plate") or "").strip():
        out.append("manch: the plate picture is not named")
    things = (model.get("gati") or {})
    movers = scene.get("movers") or []
    if not movers:
        out.append("manch: no movers")
    for m in movers:
        if m.get("cheez") not in things:
            out.append(f"manch: mover {m.get('id')!r} is not a thing of the gati model ({m.get('cheez')!r})")
        if not str(m.get("engine") or "").strip():
            out.append(f"manch: mover {m.get('id')!r} names no picture")
    if len({m.get("id") for m in movers}) != len(movers):
        out.append("manch: two movers share an id")
    for field in ("cams", "views", "cards"):
        for e in scene.get(field) or []:
            if not isinstance(e.get("line"), int) or not 0 <= e["line"] < max(1, lines):
                out.append(f"manch: a {field[:-1]} is keyed to line {e.get('line')!r}, not a line of the shot")
    for f in scene.get("fixtures") or []:
        try:
            ok = bool(str(f.get("img") or "").strip()) and float(f["x"][0]) < float(f["x"][1])
        except (KeyError, IndexError, TypeError, ValueError):
            ok = False
        if not ok:
            out.append(f"manch: the fixed thing {f.get('naam')!r} needs its picture and x as [from, to]")
    anchor = scene.get("anchor") or {}
    if anchor and not (isinstance(anchor.get("line"), int) and 0 <= anchor["line"] < max(1, lines)):
        out.append(f"manch: the anchor is keyed to line {anchor.get('line')!r}, not a line of the shot")
    for c in scene.get("cams") or []:
        if c.get("mode") == "follow" and c.get("mover") not in {m.get("id") for m in movers}:
            out.append(f"manch: the camera rides {c.get('mover')!r}, not a mover of the shot")
    return out


def missing_stages(film: dict, stages: dict) -> list:
    """The manch shots the build could not make a stage for (a picture missing or not cut): each would be a black screen."""
    return [s.get("id") for s in (film or {}).get("shots") or []
            if (s.get("visual") or {}).get("type") == "manch" and not (stages or {}).get(s.get("id"))]


def missing_pictures(film: dict, images: dict) -> list:
    """The shots that need a picture (photo, cutaway) and have none in ``images``: each would play as a black screen with
    only its labels (11.6.2's gulel shot, film f3, 28 November 2026)."""
    return [s.get("id") for s in (film or {}).get("shots") or []
            if (s.get("visual") or {}).get("type") in ("photo", "cutaway") and not images.get(s.get("id"))]


def same_as_problems(film: dict) -> list:
    """Rule D8: a shot that shows an earlier picture again names an earlier photo or cutaway shot of this film, and is a
    photo or cutaway itself."""
    out, earlier = [], {}
    for number, shot in enumerate((film or {}).get("shots") or [], 1):
        sid = shot.get("id") or f"shot {number}"
        visual = shot.get("visual") or {}
        same = str(visual.get("same_as") or "").strip()
        if same:
            if same not in earlier:
                out.append(f"{sid}: same_as {same!r} is not an earlier shot of this film")
            elif earlier[same] not in ("photo", "cutaway"):
                out.append(f"{sid}: same_as {same!r} is a {earlier[same]}, not a picture")
            elif visual.get("type") not in ("photo", "cutaway"):
                out.append(f"{sid}: a shot that shows an earlier picture again is a photo or cutaway")
        earlier[shot.get("id")] = visual.get("type")
    return out


def drawn_elsewhere(shot: dict) -> bool:
    """The shot's picture is not drawn from its own image_prompt: a kept picture (``library``), an earlier shot's
    (``same_as``), or that of its game's world (``ghatna``), drawn and judged before the film."""
    visual = shot.get("visual") or {}
    return bool(shot.get("ghatna")) or bool(str(visual.get("library") or "").strip() or str(visual.get("same_as") or "").strip())


def library_problems(film: dict, question: dict) -> list:
    """A shot that names a kept picture names one that is in the cupboard, of a type that is a picture."""
    kept = {e.get("id"): e for e in question.get("library") or []}
    out = []
    for number, shot in enumerate(film.get("shots") or [], 1):
        name = ((shot.get("visual") or {}).get("library") or "").strip()
        if not name:
            continue
        sid = shot.get("id") or f"shot {number}"
        if name not in kept:
            out.append(f"{sid}: no kept picture {name!r}; use one of {sorted(kept) or 'none'} or draw a new picture "
                       "(visual.library \"\")")
        elif (shot.get("visual") or {}).get("type") not in ("photo", "cutaway"):
            out.append(f"{sid}: a kept picture is a photo or cutaway visual, not {(shot.get('visual') or {}).get('type')!r}")
    used = {}
    for number, shot in enumerate(film.get("shots") or [], 1):
        e = kept.get(((shot.get("visual") or {}).get("library") or "").strip())
        if e and ":" in (e.get("scale") or "") and e.get("set"):
            group = e["scale"].split(":", 1)[0].strip().lower()
            first = used.setdefault(group, (shot.get("id") or f"shot {number}", e["set"]))
            if first[1] != e["set"]:
                out.append(f"{shot.get('id') or f'shot {number}'}: {group} comes from set {e['set']!r} here and from set "
                           f"{first[1]!r} in {first[0]}; close-ups of one structure in one film come from one set (one look)")
    return out


def without_empty_cupboard(film, question: dict):
    """With no kept pictures there is nothing to name: a visual.library is cleared and the picture is drawn from its
    image_prompt, as the films stage does anyway (the first heading films, 23 November 2026: the maker named a kept
    'motor' that never existed and spent its last round on it)."""
    if isinstance(film, dict) and not question.get("library"):
        for shot in film.get("shots") or []:
            if isinstance(shot.get("visual"), dict) and shot["visual"].get("library"):
                shot["visual"]["library"] = ""
    return film


SCRIPT_PART = """

THE CHAPTER'S SCRIPT. BIE wrote the whole chapter's script first (Navin, 22 November 2026: "script wo poora gyan hai jo
hume bache ko dena hai"); this film tells one heading of it. The film's sentences are the script's lines below, every
one, in their order, and nothing else is spoken (Navin, 26 November 2026: "koi chhut nahi"): keep their words and their
voice ("dekho", "socho" stay), fixing only a spelling slip, and leave no word out. Add nothing to a line: no answer
opener ("Iska seedha sa jawab hai ..."), no question opener ("Ab sawaal uthta hai ki ...", "Ab aap poochhenge ki ..."),
no invitation, no bridge between shots, no question of your own and no recap of your own: the film opens on the
script's first line and ends on its last. The rules above on the opening question, openers, invitations, bridges and the
closing recap are for films without a script; here the script's own lines do that work.
A PICTURE STAYS AS LONG AS ITS PLACE IS TALKED ABOUT (Navin, 29 November 2026, rule A5: "agar script ki baat ek tasveer se
ho rahi hai puri to mai jabardasti beech mein kyu tasveer badlun"): there is no count of lines or characters per picture;
a picture stays while the script speaks of the same place or mechanism, and a new picture comes only when the script
moves to a new place, a closer look or its own everyday picture. EVERY LINE BRINGS SOMETHING NEW on it, only what the
line says: a label, a move, an act of a part, or a camera move (zoom). THINGS MOVE ONLY WHEN THE LINE SPEAKS OF MOVING OR
CHANGING (rule E8): a line that explains, names or compares keeps the picture alive with labels and the camera, never with
a move it does not speak of; the rules above that every shot and half of the sentences move are for films without a
script. ONE EVENT PER LINE (rule E5): a line shows the one event it tells, with every molecule of it, and never two
separate events at once.
WHAT THE SCRIPT SAYS IS SEEN HAPPENING (Navin, 1 December 2026: "script jo bol rahi hai wo hota dikhe jahan ho sake ...
kriya hoti dikhe, internal details mechanism saaf dikhayi de"): wherever a line tells an action of the physical world,
the screen shows that action happening on the very thing that does it, while the line says it: a part grips or grabs
(acts grab, carry), presses or squeezes (squeeze, tight), turns or spins (turn, spin), opens or closes (open, loose),
sticks two things together (stick), pulls in (suck), stretches (stretch); a thing moves along its way (moves, with by when
a part carries it); something breaks or two things join (reacts); a big change of shape goes through its states (steps).
A label, a light or a camera move never stands in for an action the line tells. The inner mechanism is shown plainly:
when a line opens up a structure and tells how its parts work, the film goes into a close-up picture of that structure
(a shot that dives in, its parts cut so they can act) and shows each part doing what the line says. For ATP synthase:
H⁺ go into CF₀ one after another and make it turn; the stalk turns with it; seen from the top, the head CF₁ opens and
closes; open, it takes ADP and Pi in; closing, it presses them together into ATP; opening again, it lets ATP go (the top
view of CF₁ opening and closing and gripping ADP and Pi passed as a demo on 28 November 2026).
Where the script asks, the film asks. The screen shows what each line says while it is said (Navin, 26 November 2026: "jo script keh rahi hai wo hi visuals ke
madhyam se samajh mein aaye"): the picture, its pins and its motion follow the line, and nothing is shown that the line
does not speak of. A NOTE under a line is the script's instruction for the screen (the point's kind and what the screen
shows), never words to speak: follow it. A line of kind analogy is said on an aside shot (its own everyday picture); the
lines of a process are told on one picture, step by step. Write each line's voice in Devanagari, ending every question
with ? and starting its answer as a new sentence. Group the lines into shots so that every rule here holds; set teaches,
beyond and part for every line.

The script's lines:
{lines}"""


def _teacher_part(question: dict) -> str:
    lines = question.get("teacher_lines") or []
    if not lines:
        return ""
    text = "\n".join(f"L{n}: {line.get('roman', '').strip()}" + (f"\n    NOTE: {line['note'].strip()}" if (line.get("note") or "").strip()
                                                                   else "") for n, line in enumerate(lines, 1))
    if question.get("script_lines"):
        return SCRIPT_PART.format(lines=text) + golden_part(question)
    return TEACHER_PART.format(lines=text, film=json.dumps(question.get("earlier_film") or {}, ensure_ascii=False))


GOLDEN_PART = """
THE SCENE PLAN (Navin, 1 December 2026): this film follows a scene plan written before it (Navin's golden plan, or BIE's
scene planner with its book of ways). Each line's NOTE carries its GOLDEN PLAN: its shot, its way of showing and exactly
what the screen shows on that line. Follow it before any other rule above where they differ, and keep the facts exact
(only what is true in the subject; a structure the line needs is in the picture, such as ATP synthase wherever ATP is
made). What Navin wants, in his words: "script jo achhi bani hai use dikhaya bhi waise hi behtareen tarike se jana
chahiye ... usme hone wali ghatnayein, cheejen, kriya, processes, physics process jitne jeevant tarike se dikha sako
dikhao, but without making mistakes and precision".
Shots: each plan shot (G1, G2, ...) is a shot with that id (a second shot made from one plan shot adds a letter: G3b); a
plan shot that is "the same picture as G1" sets visual.same_as to "G1", so the place is never drawn twice (rule D8).
A story line (people, history, a thought, an argument) is a real-looking photo of the people where the plan says photo
(generic figures, never a real person's face; a name card carries the name), one scene in one picture while its moment
lasts, a later change in it told as a step of the same picture; a drawn scene only where the plan says diagram, and then
a rich illustration whose later things carry data-from (Navin on job g1: the flat 2D figures were taken "itna
seriously" where he wanted the scene itself). An analogy's photo may carry a small inset of the science it maps. Every
line moves or changes what its words tell; nothing important is left as a label. {brief}"""


def golden_part(question: dict) -> str:
    golden = question.get("golden") or {}
    if not golden:
        return ""
    brief = str(golden.get("brief") or "").strip()
    look = str(golden.get("look") or "").strip()
    return GOLDEN_PART.format(brief=(brief + (f"\nThe colours of this heading (every part of it keeps them): {look}" if look else "")))


def _book_part(question: dict) -> str:
    lines = question.get("book_lines") or []
    if lines:
        part = "\nThe question's book lines (teach every one; list their numbers in teaches):\n" + "\n".join(
            f"B{line['n']} (page {line.get('page', '')}): {line['text']}" for line in lines)
    elif question.get("source_text"):
        part = "\nThe book's lines for these points:\n" + question["source_text"]
    else:
        part = ""
    others = question.get("other_questions") or []
    if others:
        part += "\n\nTaught in this course's other films (a bridge at most here):\n" + "\n".join(f"- {o}" for o in others)
    return part


def svg_problems(svg: str) -> list:
    if not svg.strip():
        return ["the diagram has no svg"]
    out = []
    if len(svg) > MAX_SVG:
        out.append(f"the svg is {len(svg)} characters; keep it under {MAX_SVG}")
    if SVG_BANNED.search(svg):
        out.append("the svg uses a banned element or attribute (script, foreignObject, image, use, style, on*, href)")
    try:
        root = ET.fromstring(svg)
    except ET.ParseError as exc:
        return out + [f"the svg is not valid XML ({exc})"]
    if not root.tag.endswith("svg") or not root.get("viewBox"):
        out.append("the svg needs an <svg> root with a viewBox")
    return out


SHAPES = ("path", "rect", "circle", "ellipse", "polygon", "polyline", "line")
MIN_SHAPES = 12


def illustration_problems(svg: str) -> list:
    """An illustration in the Chapter 17 Pollen Lab style (Navin, 19 November 2026), not a bare sketch: at least one
    gradient and at least MIN_SHAPES drawn shapes."""
    try:
        root = ET.fromstring(svg)
    except ET.ParseError:
        return []
    tags = [el.tag.rsplit("}", 1)[-1] for el in root.iter()]
    out = []
    if not any(t in ("linearGradient", "radialGradient") for t in tags):
        out.append("the illustration has no gradient; draw it in the Pollen Lab style (gradients, soft shading, depth)")
    shapes = sum(1 for t in tags if t in SHAPES)
    if shapes < MIN_SHAPES:
        out.append(f"the illustration has {shapes} shapes; a bare sketch is not enough, draw at least {MIN_SHAPES}")
    return out


def svg_ids(svg: str) -> set:
    try:
        return {el.get("id") for el in ET.fromstring(svg).iter() if el.get("id")}
    except ET.ParseError:
        return set()


MOTION = ("moves", "grows", "fuses", "reacts", "cycles", "acts", "badlo")      # badlo: a thing's card changes (vastu.py)


def moves(sentence: dict) -> bool:
    return any(sentence.get(key) for key in MOTION)


def _inside(points, low: int, high: int) -> bool:
    return isinstance(points, list) and low <= len(points) <= high and all(
        isinstance(p, list) and len(p) == 2 and all(isinstance(v, (int, float)) and 0 <= v <= 100 for v in p) for p in points)


# a sentence in which something really grows (a pollen tube, a root): only there may a line grow along points
GROWING = re.compile(r"\b(grow\w*|elongat\w*|ug(t|n|aa?)\w*|lamb\w*\s+ho\w*|nalika|nali|tubes?|roots?|jad(ein|en)?)\b", re.I)


def motion_problems(sentence: dict, spoken: set, where: str) -> list:
    """moves, grows and fuses: inside the picture, in time ranges a learner can follow, labels spoken (dikhaya = bola)."""
    out = []
    for move in sentence.get("moves") or []:
        if not known(move.get("what")):
            out.append(f"{where}: a move's what must be one of {', '.join(SPRITES)} or a kit molecule")
        if not _inside(move.get("points"), 2, 6):
            out.append(f"{where}: a move needs 2 to 6 points [x, y] in 0..100")
        if not 1 <= int(move.get("count") or 0) <= 12:
            out.append(f"{where}: a move's count is 1 to 12")
        if not 800 <= float(move.get("ms") or 0) <= 8000:
            out.append(f"{where}: a move's ms is 800 to 8000")
        if move.get("label") and not _tokens(move["label"]) & spoken:
            out.append(f"{where}: move label {move['label']!r} is not spoken in this sentence (dikhaya = bola)")
        by = str(move.get("by") or "").strip()
        if by and (int(move.get("count") or 1) != 1 or move.get("loop")):
            out.append(f"{where}: a move carried by {by!r} is one trip (count 1, no loop) (rule E3)")
    if sentence.get("grows") and not GROWING.search(_plain(sentence.get("roman") or "")):
        out.append(f"{where}: a growing line shows a route here, but nothing grows in this line; show the moving thing "
                   "itself travelling on the route (moves), with no line (Navin, 23 November 2026: \"Cheez khud chale\")")
    for grow in sentence.get("grows") or []:
        if not _inside(grow.get("points"), 2, 8):
            out.append(f"{where}: a grow needs 2 to 8 points [x, y] in 0..100")
        if not 1000 <= float(grow.get("ms") or 0) <= 8000:
            out.append(f"{where}: a grow's ms is 1000 to 8000")
        if grow.get("label") and not _tokens(grow["label"]) & spoken:
            out.append(f"{where}: grow label {grow['label']!r} is not spoken in this sentence (dikhaya = bola)")
    for react in sentence.get("reacts") or []:
        ins, outs = react.get("inputs") or [], react.get("outputs") or []
        # up to five products of at most three kinds: two waters give four H⁺ and one O₂ at once (Claude's demo v2 of
        # 11.6.3b, L31, 9 December 2026: the meeting could not be shown whole and its fourth H⁺ came on its own)
        # four inputs of at most two kinds: a glycerol and its three fatty acids join into one fat (12.6, 21 December 2026)
        if not ((1 <= len(ins) <= 3 or (len(ins) == 4 and len({x.get("what") for x in ins}) <= 2)) and
                1 <= len(outs) <= 5 and len({x.get("what") for x in outs}) <= 3):
            out.append(f"{where}: a react has 1 to 3 inputs (or four of two kinds) and 1 to 5 outputs of at most 3 kinds")
        if any(not known(x.get("what")) for x in ins + outs):
            out.append(f"{where}: a react's what must be a sprite or a kit molecule")
        if not _inside([react.get("at")] + [x.get("from") for x in ins] + [x.get("to") for x in outs], 2, 9):
            out.append(f"{where}: a react's at, from and to are [x, y] in 0..100")
        if not 1500 <= float(react.get("ms") or 0) <= 9000:
            out.append(f"{where}: a react's ms is 1500 to 9000")
        label = react.get("label") or ""
        if _tokens(label) and not _tokens(label) & spoken:
            out.append(f"{where}: react label {label!r} is not spoken in this sentence (dikhaya = bola)")
    for cycle in sentence.get("cycles") or []:
        x, y, rx, ry = (float(cycle.get(k) or 0) for k in ("x", "y", "rx", "ry"))
        if not (8 <= rx <= 40 and 8 <= ry <= 40 and x - rx >= 2 and x + rx <= 98 and y - ry >= 2 and y + ry <= 98):
            out.append(f"{where}: a cycle's oval (x, y, rx, ry: 8 to 40) must sit inside the picture")
        if not 1 <= int(cycle.get("carriers") or 0) <= 4:
            out.append(f"{where}: a cycle has 1 to 4 carriers")
        if not 6000 <= float(cycle.get("ms") or 0) <= 30000:
            out.append(f"{where}: a cycle's ms (one lap) is 6000 to 30000")
        stations = cycle.get("stations") or []
        if not 2 <= len(stations) <= 5:
            out.append(f"{where}: a cycle has 2 to 5 stations")
        for station in stations:
            if not 0 <= float(station.get("at", -1)) < 360:
                out.append(f"{where}: a station's at is 0 to 359 degrees")
            names = [station.get("becomes")] + list(station.get("takes") or []) + list(station.get("gives") or [])
            if any(not known(n) for n in names):
                out.append(f"{where}: a station's becomes, takes and gives must be sprites or kit molecules")
            if station.get("label") and not _tokens(station["label"]) & spoken:
                out.append(f"{where}: station label {station['label']!r} is not spoken in this sentence (dikhaya = bola)")
        if cycle.get("label") and _tokens(cycle["label"]) and not _tokens(cycle["label"]) & spoken:
            out.append(f"{where}: cycle label {cycle['label']!r} is not spoken in this sentence (dikhaya = bola)")
    for fuse in sentence.get("fuses") or []:
        if not (0 <= float(fuse.get("x", -1)) <= 100 and 0 <= float(fuse.get("y", -1)) <= 100):
            out.append(f"{where}: a fuse is x, y in 0..100")
        label = fuse.get("label") or ""
        if not label.strip():
            out.append(f"{where}: a fuse needs its label (what the two parts become)")
        elif _tokens(label) and not _tokens(label) & spoken:
            out.append(f"{where}: fuse label {label!r} is not spoken in this sentence (dikhaya = bola)")
    return out


PLAIN = str.maketrans("\u2080\u2081\u2082\u2083\u2084\u2085\u2086\u2087\u2088\u2089\u2070\u00B9\u00B2\u00B3\u2074\u2075\u2076\u2077\u2078\u2079\u208A\u208B\u207A\u207B\u1D62", "01234567890123456789+-+-i")
# How a script line says a molecule of the kit in words (3 December 2026, the brain test on 11.6.3c): "do paani milkar"
# names H2O and "ADP + Pᵢ" names Pi, as the golden film's line 2 ("electron paani se chal kar", water splitting) did
SAID_AS = {"H2O": "paani pani water", "Pi": "phosphate", "O2": "oxygen", "H": "hydrogen", "e-": "electron electrons",
           "H+": "proton protons",
           # "½O₂" is one O atom (11.6.3c, lines 7-10: "ek paani se oxygen ka sirf ek atom"); job cf3r could not draw the
           # atom on line 7, which says "½O₂", and drew a whole O₂ from one water instead, against lines 9-10
           "O": "oxygen atom atoms o2"}


# {kit thing: [names]}: every other name the film's own script says a thing by, found by the film writer for any chapter
# (``bole_naam.said``, 23 December 2026) and carried by the film (``film["said"]``). The two tables above were written by
# hand on Chapter 11; what they do not know is found here.
SAID_NAMES: dict = {}


def said_names(what) -> list:
    return SAID_NAMES.get(str(what or "")) or []


def telling_words(what) -> list:
    """One telling word of each of the thing's other names ("pyruvic" of "pyruvic acid"), for the moment it is said."""
    return list(dict.fromkeys(max(bole_naam.words(n), key=len) for n in said_names(what) if bole_naam.words(n)))


def says(what, tokens: set) -> bool:
    """Whether a line (its ``_tokens``) says a kit thing by any of its names."""
    what = str(what or "")
    entry = KIT["molecules"].get(what) or {}
    return bool(tokens & (_tokens(entry.get("name") or entry.get("tag") or what) | _tokens(what) | _tokens(SAID_AS.get(what, "")))) \
        or bole_naam.says(said_names(what), tokens, _stem)


def _plain(text: str) -> str:
    """Subscript and superscript digits and charges as plain ones, so a line that writes CO\u2082 or CF\u2080 names the CO2 or CF0
    of a label or a molecule (the first heading films, 23 November 2026: "CO\u2082 ... follow karo" was refused for not naming
    CO2, and a wheel station 'CF\u2080' was never found in the line that said it)."""
    return (text or "").translate(PLAIN)


def _words(text: str) -> set:
    return {w.lower() for w in WORD.findall(_plain(text))}


SHORT_STOP = {"a", "an", "as", "at", "be", "by", "do", "ek", "hi", "in", "is", "it", "ka", "ke", "ki", "ko", "me", "na", "of",
              "on", "or", "se", "to", "ya"}


def _tokens(text: str) -> set:
    """Words for "dikhaya = bola": the words of 3+ letters and the short names a label uses (H+, Pi, CO2, O2), plural
    and H+/proton folded together, so a moving 'H+' label is spoken by a sentence that says protons (Q14 remake,
    20 November 2026: every H+ label on a move was refused)."""
    out = set()
    for w in re.findall(r"[A-Za-z][A-Za-z0-9]*|[\u0900-\u097F]{3,}", _plain(text)):
        low = w.lower()
        if len(low) >= 3 or low not in SHORT_STOP:
            out.add(_stem(low))
    return out


def problems(film, question: dict) -> list:
    if not isinstance(film, dict):
        return ["the answer is not a JSON object"]
    take_molecules(film)
    out = []
    length = (question.get("film") or {}).get("length", "long")
    low, high = SHOTS.get(length, SHOTS["long"])
    shots = film.get("shots") or []
    if question.get("script_lines"):              # Navin, 1 December 2026, 15:06: "agar har vakya ek screen par nhi
        # dikhaya ja sakta to us vakya ke liye alag se shot bane": a script film's shots follow its subjects
        high = max(high, -(-sum(len(s.get("sentences") or []) for s in shots) // 3))
        # a story told beat by beat in asides, one line to a picture (the scientists' story of 11.6.3a, lines 11-19,
        # which Navin passed on 2 December 2026: "haan kahani jamti hai", "achha bana hai blend"): each one-line aside
        # beside another aside is a screen of its own, so it does not count against the film's three lines a shot
        side = [bool(s.get("aside")) for s in shots]
        high += sum(1 for i, s in enumerate(shots) if side[i] and len(s.get("sentences") or []) == 1
                    and ((i > 0 and side[i - 1]) or (i + 1 < len(shots) and side[i + 1])))
    # a close-up dived into from the shot before is that picture seen closer, not a new screen (job k13, L10-11: the
    # thin space's own picture)
    high += sum(1 for s in shots if isinstance(s.get("dive"), dict) and float(s["dive"].get("x", -1)) >= 0)
    # a chain's world holds as many lines as it can show, where a picture holds five or so (the film of 11.6c: 20 of its 21 lines on one world)
    low = min(low, len(shots)) if any(s.get("ghatna") for s in shots) else low
    if not low <= len(shots) <= high:
        out.append(f"there are {len(shots)} shots; this {length} film needs {low} to {high}")
    covered, moving_shots, diagrams, cuts, moving, total = set(), set(), 0, 0, 0, 0
    scripted = bool(question.get("script_lines"))
    golden = bool(question.get("golden"))             # Navin's golden film: his screen plan decides shots and cuts
    for number, shot in enumerate(shots, 1):
        sid = shot.get("id") or f"shot {number}"
        covered.update(shot.get("covers") or [])
        visual = shot.get("visual") or {}
        if len((shot.get("key") or "").strip()) < 8:
            out.append(f"{sid}: key (the takeaway line) is missing")
        ids = set()
        if visual.get("type") in ("photo", "cutaway"):
            # a story told in 3D draws its own picture (tools/film_3d.py); it needs no image_prompt
            if len((visual.get("image_prompt") or "").strip()) < 60 and not drawn_in_3d(visual):
                out.append(f"{sid}: image_prompt needs a full description (at least 60 characters)")
        elif visual.get("type") == "diagram":
            diagrams += 1
            out += [f"{sid}: {p}" for p in svg_problems(visual.get("svg") or "") + illustration_problems(visual.get("svg") or "")]
            ids = svg_ids(visual.get("svg") or "")
        elif visual.get("type") == "manch":
            out += [f"{sid}: {p}" for p in manch_problems(visual.get("manch") or {}, len(shot.get("sentences") or []))]
        else:
            out.append(f"{sid}: visual.type must be photo, cutaway or diagram")
        if ((shot.get("figure") or {}).get("svg") or "").strip():          # N5: the book figure's parts light by id too
            ids = ids | svg_ids(shot["figure"]["svg"])
        dive = shot.get("dive") or {"x": -1, "y": -1}
        if not (dive.get("x") == -1 and dive.get("y") == -1) and not (0 <= float(dive.get("x", -5)) <= 100
                                                                    and 0 <= float(dive.get("y", -5)) <= 100):
            out.append(f"{sid}: dive is x, y in 0..100, or -1, -1 for no dive")
        if number == 1 and dive.get("x", -1) != -1:
            out.append(f"{sid}: the first shot cannot dive (there is no picture before it)")
        aside = bool(shot.get("aside")) or (number > 1 and bool(shots[number - 2].get("aside")))
        # a scale or a graph cuts out and back as an analogy does (chhaya_film: duniya scale "abstract"); a shot that
        # pulls out of a close-up of one of its things (enter zoom_out at that thing) is the same world, seen wider
        aside = aside or bool(shot.get("abstract")) or (number > 1 and bool(shots[number - 2].get("abstract")))
        pulled = shot.get("enter") == "zoom_out" and isinstance(shot.get("enter_at"), dict)
        if number > 1 and dive.get("x", -1) == -1 and not aside and not pulled:     # F2: an analogy cuts out and back
            cuts += 1
        sentences = shot.get("sentences") or []
        stepped = stepped_shot(shot)
        most = STEP_SHOT_SENTENCES if stepped else 6
        if scripted and not sentences:
            out.append(f"{sid}: no sentences")
        elif not scripted and not 2 <= len(sentences) <= most:
            out.append(f"{sid}: {len(sentences)} sentences; write 2 to {most}")
        labels = set()
        for k, sentence in enumerate(sentences, 1):
            where = f"{sid} sentence {k}"
            roman, voice = sentence.get("roman") or "", sentence.get("voice") or ""
            if len(roman.strip()) < (2 if scripted else 15):        # the script's own line may be one word ("Kyun?")
                out.append(f"{where}: roman is missing or too short")
            if not DEVANAGARI.search(voice):
                out.append(f"{where}: voice must be the same sentence in Devanagari")
            spoken = _tokens(roman) | _tokens(voice)
            pins = [p for p in sentence.get("pins") or [] if not p.get("boxed")]     # a diagram's own box names are its figure
            for pin in sentence.get("pins") or []:
                if pin.get("boxed") and not pin.get("kept") and not _tokens(pin.get("label")) & spoken:
                    out.append(f"{where}: pin {pin.get('label')!r} is not spoken in this sentence (dikhaya = bola)")
            if len(pins) > 3:
                out.append(f"{where}: {len(pins)} pins; at most 3 per sentence")
            marks = [p for p in pins if not p.get("card")] + [{"label": m.get("label"), "x": (m.get("points") or [[None]])[-1][0],
                             "y": (m.get("points") or [[None, None]])[-1][-1]}
                            for m in sentence.get("moves") or [] if (m.get("label") or "").strip()]
            for a, b in ((a, b) for i, a in enumerate(marks) for b in marks[i + 1:]):
                try:
                    apart = ((float(a["x"]) - float(b["x"])) ** 2 + (float(a["y"]) - float(b["y"])) ** 2) ** 0.5
                except (KeyError, TypeError, ValueError):
                    continue
                if apart < PIN_GAP and a.get("label") != b.get("label"):
                    out.append(f"{where}: labels {a.get('label')!r} and {b.get('label')!r} are {apart:.0f}% apart, on top of each "
                               f"other; keep two labels (pins, and the end of a labelled move) at least {PIN_GAP}% apart")
            for pin in pins:
                if pin.get("card"):                        # a word card: not a place on the picture
                    if not _tokens(pin.get("label")) & spoken:
                        out.append(f"{where}: card {pin.get('label')!r} is not spoken in this sentence (dikhaya = bola)")
                    continue
                labels.add(pin.get("label"))
                if not (3 <= float(pin.get("x", -1)) <= 97 and 3 <= float(pin.get("y", -1)) <= 97):
                    out.append(f"{where}: pin {pin.get('label')!r} is outside 3..97")
                if not _tokens(pin.get("label")) & spoken:
                    out.append(f"{where}: pin {pin.get('label')!r} is not spoken in this sentence (dikhaya = bola)")
            for arrow in sentence.get("arrows") or []:
                pts = arrow.get("points") or []
                if not 2 <= len(pts) <= 4 or any(len(p) != 2 or not all(0 <= v <= 100 for v in p) for p in pts):
                    out.append(f"{where}: an arrow needs 2 to 4 points [x, y] in 0..100")
            missing = [f for f in sentence.get("focus") or [] if f not in ids]
            if missing:
                out.append(f"{where}: focus ids not in the svg: {', '.join(missing[:5])}")
            zoom = sentence.get("zoom") or {}
            if not shot.get("ghatna") and not 1.0 <= float(zoom.get("scale", 0)) <= ZOOM_MAX:      # a chain's world has an eye of its own (ghatna_film.nazar)
                out.append(f"{where}: zoom.scale must be 1.0 to {ZOOM_MAX}")
            found_motion = motion_problems(sentence, spoken, where)
            out += found_motion
            total += 1
            if moves(sentence) or _on_manch(shot):           # a manch shot's movers go on every line
                moving_shots.add(sid)
                moving += 1
            if SOURCE_WORDS.search(roman) or SOURCE_WORDS.search(voice):
                out.append(f"{where}: names the source; remove it")
        if len(labels) > PICTURE_PINS:
            out.append(f"{sid}: {len(labels)} different pins on one picture; at most {PICTURE_PINS}")
        chars = sum(len((sentence.get("roman") or "").strip()) for sentence in sentences)
        most_chars = STEP_SHOT_CHARS if stepped else MAX_SHOT_CHARS
        if chars > most_chars and not scripted:            # A5: a script film has no count per picture
            out.append(f"{sid}: {chars} characters of narration (about {chars * 0.078:.0f} seconds) on one picture; at most "
                       f"{most_chars}: split it into two shots, the second a closer look")
    still = [shot.get("id") or f"shot {n}" for n, shot in enumerate(shots, 1)
             if (shot.get("id") or f"shot {n}") not in moving_shots]
    if shots and still and not scripted:                   # E8: a script film moves only where its line moves
        out.append(f"nothing moves in {', '.join(still)}: every shot shows its process happening (moves, grows, fuses, "
                   "reacts or cycles); show what travels travelling")
    if length == "long" and total and moving * 2 < total and not scripted:
        out.append(f"only {moving} of {total} sentences move; in a long film at least half move (a still picture with a "
                   "voice over it is a slide)")
    if cuts > 1 and not golden:
        out.append(f"{cuts} shots cut instead of diving; the film is one world: every shot after the first dives into a "
                   "point of the picture before it (at most one cut)")
    if diagrams > 1 and not golden:                    # a golden plan may draw 2D story scenes as diagrams
        out.append(f"{diagrams} diagram shots; at most one, for a comparison or a graph: show places and processes on AI "
                   "pictures (photo or cutaway)")
    opening = ((shots[0].get("sentences") or [{}])[0].get("roman") or "") if shots else ""
    if shots and "?" not in opening and not question.get("script_lines"):     # a script film opens on its own first line (B8)
        out.append("the film's first sentence must be the question that opens it (a learner's curiosity, ending with ?)")
    if not (film.get("look") or "").strip() or len(film.get("look", "").strip()) < 20:
        out.append("look is missing: one line of art direction every picture shares (palette, light, material, camera)")
    points = range(len(question.get("points") or []))
    missing_points = [i for i in points if i not in covered]
    if missing_points:
        out.append("no shot covers the question's points " + ", ".join(map(str, missing_points)))
    out += (picture_problems(film) + parts_problems(film) + photo_problems(film) + crowd_problems(film)
            + ([] if golden else overlay_problems(film)) + _aatma_problems(film) + time_problems(film)
            + compare_problems(film) + step_problems(film) + figure_problems(film) + dream_problems(film)
            + _bridge_problems(film)
            + (path_end_problems(film) + joining_problems(film) if scripted else [])
            # Navin's golden film (1 December 2026): the checks that stopped good showing in job p4 are off for a film made
            # to Navin's own screen plan: D6's no-inset (above), A5's something-new on every line (words were pinned on
            # empty places to pass it), E8's no move the line does not speak of, and E2's naming line that may only glow
            + (still_line_problems(film) + unspoken_move_problems(film) + naming_act_problems(film)
               + asked_motion_problems(film) if scripted and not golden else []))
    return (out + book_problems(film, question) + screen_problems(film, question) + layout_problems(film)
            + teacher_problems(film, question) + plan_problems(film, question) + library_problems(film, question)
            + same_as_problems(film)
            + mechanism_problems(film, question)
            + teaching_problems(film, question) + question_problems(film, question) + carry_problems(film) + place_problems(film))


SHOWS = ("pins", "arrows", "moves", "grows", "fuses", "reacts", "cycles", "acts", "effects", "focus", "badle", "milao")
# a line that speaks of moving or changing (rule E8): one check for every engine, kept in bie/brain/kriya_kosh.py with
# the kosh (Navin, 25 December 2026); the old word list stays there under this name
MOVING_WORDS = kriya_kosh.MOVING_WORDS


def speaks_of_moving(sentence: dict) -> bool:
    """A film sentence speaks of moving: by its words, its English (english.json, which film_check puts on the sentence)
    or its chhaya kriya (chhaya.json)."""
    return kriya_kosh.speaks_of_moving(sentence.get("roman") or "", sentence.get("english") or "",
                                       sentence.get("kriya") or "")


PATH_END_GAP = 12.0            # percent: how far a path may end from the pin of the place its line takes it to (E1)


JOINING_ACTS = ("stick",)


def joinings(sentence: dict) -> int:
    """How many joinings a line shows: a react with two or more inputs, a fuse, a part that sticks (rule E4)."""
    return (sum(len(r.get("inputs") or []) >= 2 for r in sentence.get("reacts") or [])
            + len(sentence.get("fuses") or [])
            + sum(a.get("do") in JOINING_ACTS for a in sentence.get("acts") or []))


def _tag(what: str) -> str:
    spec = KIT["molecules"].get(str(what)) or {}
    return str(spec.get("tag") or spec.get("name") or what or "")


def _road_of(move: dict, pins: list) -> list:
    """The places a move passed, in order: the pin nearest each point of its path (within 12% of the frame), then its
    ``to``; at most four stops (the first, the last and two between)."""
    stops = []
    for point in move.get("points") or []:
        try:
            px, py = float(point[0]), float(point[1])
        except (TypeError, ValueError, IndexError):
            continue
        near = min(((abs(px - x) ** 2 + abs(py - y) ** 2) ** 0.5, label) for label, x, y in pins) if pins else None
        name = short_name(near[1]) or near[1] if near else ""
        if near and near[0] <= PATH_END_GAP and (not stops or stops[-1] != name):
            stops.append(name)
    to = str(move.get("to") or "").strip()
    if to and (not stops or _tokens(stops[-1]).isdisjoint(_tokens(to))):
        stops.append(to)
    if len(stops) > 4:
        stops = [stops[0]] + stops[1:-1][:2] + [stops[-1]]
    return stops


SAB_JAGAH = {"H2O", "CO2", "O2", "N2", "H+", "Pi"}     # what is everywhere: that one reaction gave off some of it is not where another one got it


def came_from(shots: list, *, fill: bool = True) -> list:
    """Rule E4 (Navin, 29 November 2026): before a joining, an inset shows where each input came from, as a very short
    road where possible, else a line. What the shot itself showed is used first (another shot's picture is another
    place, and a recall line elsewhere is not this molecule's road): an earlier move of the same molecule gives its road
    (the pins it passed, then its ``to``), a reaction that made it gives "ADP + Pi › ATP", a cycle station that gave it
    gives "<cycle> se". The director's own ``came`` or ``road`` stays as written. Only the kit's molecules have an origin
    (a generic "molecule" has none to tell). Fills the inputs in place when ``fill``; returns the inputs that still have
    no origin, as "<shot> sentence <k>: <what>"."""
    missing = []
    for number, shot in enumerate(shots or [], 1):
        sid = shot.get("id") or f"shot {number}"
        pins, history = [], []
        for k, t in enumerate(shot.get("sentences") or [], 1):
            for pin in t.get("pins") or []:
                try:
                    pins.append((str(pin.get("t") or pin.get("label") or ""), float(pin["x"]), float(pin["y"])))
                except (KeyError, TypeError, ValueError):
                    continue
            for react in t.get("reacts") or []:
                inputs = react.get("inputs") or []
                if len(inputs) < 2:
                    continue
                # a split (one thing breaking, with the CoA that takes its pieces) is no joining of its first thing: the
                # line is about that thing, and it stands on the picture
                for x in inputs[1:] if react.get("split") else inputs:
                    road = [str(r).strip() for r in x.get("road") or [] if str(r).strip()]
                    if x.get("what") not in KIT["molecules"] or str(x.get("came") or "").strip() or len(road) >= 2 or x.get("breaks"):
                        continue                    # ``breaks``: one of several things that break on this line; nothing joins it
                    mine = [h for h in history if h[0] == x.get("what")]
                    found = next((h for h in reversed(mine) if not (h[3:] and x.get("what") in SAB_JAGAH)), None)
                    if mine and not found:      # (11.10.4 b, line 39: "H₂O: Glucose + O₂ › H₂O" stood over the making of sugar, as if its water came out of respiration)
                        continue
                    if not found:
                        missing.append(f"{sid} sentence {k}: {x.get('what')}")
                    elif fill:
                        x["came"], x["road"] = found[1], list(found[2])
            for move in t.get("moves") or []:
                road = _road_of(move, pins)
                if len(road) >= 2:
                    history.append((move.get("what"), "", road))
                elif road and len(road[0].split()) <= 3:
                    history.append((move.get("what"), f"{road[0]} se", []))
            for react in t.get("reacts") or []:
                made = " + ".join(_tag(x.get("what")) for x in react.get("inputs") or [])
                for o in react.get("outputs") or []:
                    if made:
                        history.append((o.get("what"), "", [made, _tag(o.get("what"))], True))
            for change in t.get("badle") or []:     # one molecule became another on the screen, atom by atom
                a, b = change.get("a") or {}, change.get("b") or {}
                if a.get("what") and b.get("what"):
                    history.append((b.get("what"), "", [_tag(a.get("what")), _tag(b.get("what"))], True))
            for cycle in t.get("cycles") or []:
                name = str(cycle.get("label") or "").strip()
                for station in cycle.get("stations") or []:
                    for gave in station.get("gives") or []:
                        if name:
                            history.append((gave, f"{name} se", []))
    return missing


def step_problems(film: dict) -> list:
    """E2's big change of shape: steps are 3 to 5 short states, and a line's to_step names one of them (else -1)."""
    out = []
    for number, shot in enumerate(film.get("shots") or [], 1):
        sid = shot.get("id") or f"shot {number}"
        states = [str(x) for x in (shot.get("visual") or {}).get("steps") or []]
        # two states are enough when the second is a frame for its moving parts, not a change of shape (the dream
        # film's slope: the ball alone, then the hands on it that push it up)
        framed = any(isinstance(q, dict) and int(q.get("state") or 0) > 0 for q in (shot.get("visual") or {}).get("parts") or [])
        if states and (not (2 if framed else 3) <= len(states) <= 5 or any(not x.strip() or len(x) > 80 for x in states)):
            out.append(f"{sid}: steps are 3 to 5 short states of the picture's subject, the first as drawn (rule E2)")
        if states and (shot.get("visual") or {}).get("type") not in ("photo", "cutaway"):
            out.append(f"{sid}: steps are pictures drawn by the image model (photo or cutaway)")
        for k, sentence in enumerate(shot.get("sentences") or [], 1):
            to = sentence.get("to_step")
            if to is None or to == -1:
                continue
            if not states or not isinstance(to, int) or not 0 <= to < len(states):
                out.append(f"{sid} sentence {k}: to_step {to!r} is not one of this picture's steps (or -1)")
    return out


def joining_problems(film: dict) -> list:
    """Rule E4: one joining per line, and every input of a joining has a known origin (from the film, or the director's
    ``came`` or ``road``); a came is a few words and a road 2 to 4 short places."""
    import copy
    out = []
    for where, shot, sentence in _sentences(film):
        n = joinings(sentence)
        if n > 1:
            out.append(f"{where}: {n} joinings in one line (a meeting, a fuse or a stick each); one joining per line (rule E4)")
        for react in sentence.get("reacts") or []:
            for x in react.get("inputs") or []:
                road = [str(r) for r in x.get("road") or []]
                if len(str(x.get("came") or "")) > 40 or (road and (not 2 <= len(road) <= 4 or any(len(r) > 24 for r in road))):
                    out.append(f"{where}: {x.get('what')}'s came is a few words (at most 40 characters) and its road 2 to 4 "
                               "short place names (rule E4)")
    for gap in came_from(copy.deepcopy(film.get("shots") or []), fill=False):
        out.append(f"{gap} joins here but the film never shows where it came from; give that input came (a few words) or "
                   "road (rule E4)")
    return out


def _in_outline(poly, p) -> bool:
    """Whether a point lies inside an outline (the even-odd rule)."""
    try:
        x, y = float(p[0]), float(p[1])
        pts = [(float(q[0]), float(q[1])) for q in poly]
    except (TypeError, ValueError, IndexError):
        return False
    inside = False
    for i in range(len(pts)):
        (x1, y1), (x2, y2) = pts[i - 1], pts[i]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / ((y2 - y1) or 1e-9) + x1:
            inside = not inside
    return inside


def path_end_problems(film: dict) -> list:
    """Rule E1 (Navin, 29 November 2026): a moving thing's path ends at the part the line names. The director names that
    place in the move's ``to``; the line must say it, and when the place is pinned on the picture (in this line or an
    earlier one of the shot) the path's last point must sit on its pin. Otherwise the film names the fault. A path that
    ends inside the place's own outline, lit in the shot (a crowd of H⁺ spread through the lumen), ends there too (job
    k13: six H⁺ spread through the balloon's lit inside were named as faults, 12-14 % from its one pin)."""
    out = []
    for number, shot in enumerate(film.get("shots") or [], 1):
        sid = shot.get("id") or f"shot {number}"
        pinned, lit = [], []
        for k, sentence in enumerate(shot.get("sentences") or [], 1):
            for x in sentence.get("sketch") or []:
                if x.get("kind") == "area" and len(x.get("points") or []) >= 3 and _tokens(x.get("on")):
                    lit.append((_tokens(x.get("on")), x["points"]))
            for pin in sentence.get("pins") or []:
                if pin.get("card"):                   # a word card stands near the top, not on a place (its x, y unused)
                    continue
                try:
                    pinned.append((_tokens(pin.get("label")), float(pin["x"]), float(pin["y"]), str(pin.get("label") or "")))
                except (KeyError, TypeError, ValueError):
                    continue
            spoken = _tokens(sentence.get("roman")) | _tokens(sentence.get("voice"))
            for move in sentence.get("moves") or []:
                to = str(move.get("to") or "").strip()
                points = move.get("points") or []
                if not to or move.get("loop") or len(points) < 2:
                    continue
                if move.get("inside"):          # code put it inside the place itself (its area, or the map's point), and the
                    continue                    # place's name stands clear of what gathers there (the lumen's H⁺)
                words = _tokens(to)
                if words and not words & spoken:
                    out.append(f"{sid} sentence {k}: {move.get('what') or 'a move'} ends at {to!r}, which the line does not "
                               "say; to is the place the line itself names (rule E1)")
                    continue
                # the pin of the place the move goes to: one that names that place, not one that shares a word with it
                # (12.6b and c: "Pyruvic acid station" was held to the analogy's pin "station = raaste ke beech ke")
                places = [p for p in pinned if p[0] and (p[0] <= words or words <= p[0])]
                if not places:
                    continue
                label, x, y = places[-1][3], places[-1][1], places[-1][2]
                end = points[-1]
                if any(on & words and _in_outline(poly, end) for on, poly in lit):
                    continue
                gap = ((float(end[0]) - x) ** 2 + (float(end[1]) - y) ** 2) ** 0.5
                if gap > PATH_END_GAP:
                    out.append(f"{sid} sentence {k}: {move.get('what') or 'a move'} goes to {to!r} but its path ends at "
                               f"{float(end[0]):.0f}, {float(end[1]):.0f}, {gap:.0f}% from the {label!r} pin at {x:.0f}, {y:.0f}; "
                               "end the path on that pin (rule E1)")
    return out


def unspoken_move_problems(film: dict) -> list:
    """Rule E8 (Navin, 29 November 2026): things move only when the line speaks of moving or changing. A move whose thing
    the line never names, in a line with no word of moving, is a move the line does not speak of; the director removes it
    (the light, labels and camera keep the picture alive). A script film cannot change its line (B8)."""
    out = []
    for where, shot, sentence in _sentences(film):
        roman = sentence.get("roman") or ""
        if speaks_of_moving(sentence):
            continue
        about = set(sentence.get("about") or [])         # what the line points at without its name (chhaya_film)
        for move in word_times(sentence, roman, 6.0)["moves"]:
            if move.get("at") is None and move.get("what") not in about:
                out.append(f"{where}: {move.get('what') or 'a thing'} moves but the line neither names it nor speaks of moving "
                           "(rule E8); remove the move: the light, labels and camera keep the picture alive")
    return out





# what a part does to a thing, said in the line (Navin, 23 and 24 November 2026: "pressure, moving, rotating, khulna band
# hona jaise nigalna pakdna, kisi jagah par chipkana"; "compress hone, suction, pakadne, chipakne ka effect")
ACTING_WORDS = re.compile(r"(?i)\b(?:pakad\w*|dab\w*|kas(?:ta|te|ti|kar|a|e|i)\b|khul\w*|khol\w*|band\s+(?:ho|kar)\w*|chipak\w*|"
                          r"nigal\w*|kheench\w*|khinch\w*|ghuma\w*|sikud\w*|phool\w*|daba\w*|ras\w*|"
                          r"press\w*|grip\w*|squeez\w*|rotat\w*|turn\w*|spin\w*|open\w*|clos\w*|bind\w*|attach\w*|"
                          r"grab\w*|hold\w*|suck\w*|pull\w*|push\w*|ruk\w*|tham\w*|stop\w*|dheel\w*|loos\w*)")


DOES_WORK = re.compile(r"(?i)\bkaam\b.*\bkar(?:ta|te|ti|ega|enge|egi)\b")     # "yeh kaam PQ ke saath karti hai": the act said


def naming_act_problems(film: dict) -> list:
    """Rule E2 (Navin, 28 November 2026): a line that only names or defines a part lights it and does not move it (the
    11.6.2c review: a line defining the reductase squeezed it). A part's act other than glow needs a line that speaks of
    moving, changing or acting on something; otherwise the act is a glow."""
    out = []
    for where, shot, sentence in _sentences(film):
        roman = sentence.get("roman") or ""
        if speaks_of_moving(sentence) or ACTING_WORDS.search(roman) or DOES_WORK.search(roman):
            continue
        names = {str(p.get("id")): str(p.get("name") or p.get("id")) for p in (shot.get("visual") or {}).get("parts") or []}
        flowing = any(m.get("loop") and m.get("what") in ("water", "drop") for m in sentence.get("moves") or [])
        for act in sentence.get("acts") or []:
            if act.get("do") == "spin" and flowing and WHEEL.search(names.get(str(act.get("part")), str(act.get("part")))):
                continue        # the water turns the wheel it runs over (Navin on job b2: "turbine nhi ghumta")
            if act.get("do") and act.get("do") != "glow":
                out.append(f"{where}: the line only names {act.get('part') or 'a part'} and does not say it acts; light it "
                           f"(glow) instead of {act.get('do')} (rule E2)")
    return out


WHEEL = re.compile(r"(?i)\b(turbine|pahiya|chakki|wheel|pankha|rotor)\b")


# what the chhaya's kriya asks the screen to do (bie/brain/sawaal_suchi.json, "kriya" with its "bie" way), and what in a
# film sentence does it (Navin, 25 December 2026, 19:15, on the four films of 2.1 he failed: the chhaya asked for motion
# on 14 or 15 lines of each and something moved on only 8 to 11)
ASKED_MOTION = {"aana-jaana": "moves", "le jaana": "moves", "ghoomna": "turns", "judna": "joins", "tootna": "breaks",
                "khulna-band": "opens", "pakadna-chhodna": "grips", "bharna-khaali": "fills", "failna": "spreads"}


def _shows_motion(shot: dict, sentence: dict, step_before=None) -> bool:
    """Something on the screen moves or changes on this line: a move, an act other than a glow, an effect, a reaction, a
    joining, a growing, a cycle, a step picture other than the one already shown, a 3D clip of the shot, or a word that
    flies, splits or joins."""
    if any(sentence.get(k) for k in ("moves", "effects", "reacts", "fuses", "grows", "cycles", "badlo", "jeev", "raftaar", "hote")) or any(d.get("pehle") != d.get("kitni") for d in sentence.get("lau") or []) or any(d.get("pehle") != d.get("kitne") or any(d.get("chaal") or []) for d in sentence.get("dher") or []):
        return True
    if _on_manch(shot):                              # the manch's movers go on every line (bie/brain/manch.py)
        return True
    if any(a.get("do") and a.get("do") != "glow" for a in sentence.get("acts") or []):
        return True
    if sentence.get("to_step") not in (None, "") and sentence.get("to_step") != step_before and \
            (shot.get("visual") or {}).get("steps"):
        return True
    if (shot.get("visual") or {}).get("scene3d") or sentence.get("unsketch"):
        return True
    return any(w.get("do") in ("fly", "split", "join") for w in sentence.get("words") or [])


def asked_motion_problems(film: dict) -> list:
    """A line whose chhaya kriya moves or changes a thing shows it moving or changing. The kriya is on the sentence when
    film_check reads the film's chhaya.json (``tools/film_check.with_said``); a film with no chhaya is not checked."""
    out, step = [], {}
    for where, shot, sentence in _sentences(film):
        kriya = str(sentence.get("kriya") or "").strip()
        before = step.get(id(shot), 0)
        if sentence.get("to_step") not in (None, ""):
            step[id(shot)] = sentence.get("to_step")
        if kriya in ASKED_MOTION and not _shows_motion(shot, sentence, before):
            out.append(f"{where}: the chhaya asks this line to show a thing that {ASKED_MOTION[kriya]} (kriya {kriya}), "
                       "but nothing on the screen moves or changes; show it (a move, a part's act, an effect, a step)")
    return out


def still_line_problems(film: dict) -> list:
    """Rule A5 (Navin, 29 November 2026): a picture may stay for many lines, so every line brings something new on it: a
    label, an arrow, a move, a part's act, an effect, a count, a camera turn, or a part already on the picture that the
    line names (BIE lights it). A line that brings none of these leaves the learner looking at the same still picture."""
    out = []
    for number, shot in enumerate(film.get("shots") or [], 1):
        sid = shot.get("id") or f"shot {number}"
        if _on_manch(shot):          # the manch moves on every line (its movers, cameras, cards); the look checks its stills
            continue
        names, last_zoom = set(), None
        for part in (shot.get("visual") or {}).get("parts") or []:
            names |= _tokens(part.get("name"))
        for k, sentence in enumerate(shot.get("sentences") or [], 1):
            spoken = _tokens(sentence.get("roman")) | _tokens(sentence.get("voice"))
            zoom = sentence.get("zoom") or {}
            here = (round(float(zoom.get("x", 50)), 1), round(float(zoom.get("y", 50)), 1), round(float(zoom.get("scale", 1)), 2))
            # a big word (shown, split, flown, joined, counted) or a drawing on the picture (a label, an arrow, a lit
            # place, a cross) is new on the screen too (Claude's demo 11.6.3b v2, 9 December 2026: five lines that
            # split INTERMEMBRANE SPACE, wrote ACTIVATION or joined PROTONS and HYDROGEN IONS were called still)
            drawn = [w for w in sentence.get("words") or [] if w.get("do") != "gone"] + list(sentence.get("sketch") or [])
            board = sentence.get("board") or {}
            new = (any(sentence.get(key) for key in SHOWS) or ((sentence.get("count") or {}).get("groups"))
                   or bool(sentence.get("badlo") or sentence.get("dher") or sentence.get("jeev") or sentence.get("lau") or sentence.get("raftaar") or sentence.get("hote"))          # a thing of code changes (job ph20-a: two lines called still)
                   or bool(drawn) or bool(board.get("add") or board.get("lit"))
                   or (last_zoom is not None and here != last_zoom) or bool(spoken & names))
            if k > 1 and not new:
                out.append(f"{sid} sentence {k}: nothing new on the picture while it is said; give it what the line speaks of "
                           "(a label, a move, a part's act, a camera turn) or let it name a part already on the picture, "
                           "which BIE lights")
            for pin in sentence.get("pins") or []:
                names |= _tokens(pin.get("label"))
            for move in sentence.get("moves") or []:
                names |= _tokens(move.get("label"))
            last_zoom = here
    return out


def jagah_ka_naam(place: str) -> str:
    """A place's name as the learner reads it: what a stage of BIE's own is called inside BIE ("Dhaara: Thylakoid") is no part of it."""
    from .chhaya_film import APNI
    return re.sub(r" · \d+$", "", next((place[len(a):] for a in APNI if place.startswith(a)), place))


# --- Navin, 24 November 2026, on r3 of 11.6.3b (the hybrid look passed): questions said as questions and shown on the
# screen, a pump that grips and lets go, and dives that go inside. Films made before these rules (their shots have no
# "place", such as the passed Q14 of 21 November 2026) keep the rules they were passed under.
def newer_rules(film: dict) -> bool:
    shots = film.get("shots") or []
    return bool(shots) and all(isinstance(s, dict) and "place" in s for s in shots)


ASKING = re.compile(r"(?i)\b(sawaa?l\w*|savaa?l\w*|prashn\w*|prashan\w*|poochh\w*|puchh\w*|pooch\w*)\b|\bman mein\b")


def question_problems(film: dict, question: dict | None = None) -> list:
    """Every question after the film's opening one starts by saying that a question comes (Navin, 24 November 2026:
    "prashan ab sawal uthta hai, ya ab aap puchhenge, ya ab aapke man mein sawal utha hoga, jaise vakyo se shuru ho").
    Not in a film made from the chapter's script: it says the script's lines as written (Navin, 26 November 2026, B8)."""
    if not newer_rules(film) or (question or {}).get("script_lines"):
        return []
    out, first = [], True
    for where, shot, sentence in _sentences(film):
        roman = (sentence.get("roman") or "").strip()
        if first or sentence.get("part") == "hook":
            first = False
            continue
        if ASKING.search(" ".join(roman.split()[:6])) and not roman.endswith("?") and QUESTION_WORD.search(roman):
            out.append(f"{where}: the line says a question comes but does not end with ?; end the question with ? in roman "
                       f"and voice, so it is shown on the screen and the voice pauses: \"{roman[:70]}\"")
        if roman.endswith("?") and not ASKING.search(" ".join(roman.split()[:9])):
            out.append(f"{where}: a question in the film starts by saying a question comes (\"Ab sawaal uthta hai ki ...?\", "
                       f"\"Ab aap poochhenge ki ...?\", \"Ab aapke man mein sawaal utha hoga ki ...?\"), in roman and voice: "
                       f"\"{roman[:70]}\"")
    return out


PUMPING = re.compile(r"(?i)\b(pump\w*|carriers?|transporters?)\b[^.?!;]{0,60}?\b(le ja\w*|bhej\w*|pahunch\w*|accumulat\w*|"
                     r"pakad\w*|chhod\w*|daal\w*|across|andar|paar|into|moves?|carr(y|ies))\b")
PUMP_NAME = re.compile(r"(?i)\b(pump\w*|cytochrome\w*|b[6₆] ?f|carriers?|transporters?)")
NEGATION = re.compile(r"(?i)\b(nahi|nahin|na|bina|without|not|no)\b")


def carry_problems(film: dict) -> list:
    """A pump that moves something across a membrane is seen gripping it and letting it go (Navin, 24 November 2026:
    "proton pump jeeta jaagta sath mein aisa lage jaise proton ko pakdke lumen mein chhod rha ho"): a cutaway line whose
    moving thing passes a pinned pump, or (when no pump is pinned) that says a pump moves what travels in it, carries it
    (act carry on the pump)."""
    if not newer_rules(film):
        return []
    out = []
    for number, shot in enumerate(film.get("shots") or [], 1):
        visual = shot.get("visual") or {}
        if visual.get("type") != "cutaway":
            continue
        marks = [(p.get("label") or "", p.get("x"), p.get("y")) for s in shot.get("sentences") or []
                 for p in s.get("pins") or [] if isinstance(p, dict) and PUMP_NAME.search(p.get("label") or "")]
        for k, sentence in enumerate(shot.get("sentences") or [], 1):
            if any(a.get("do") == "carry" for a in sentence.get("acts") or []):
                continue
            roman = sentence.get("roman") or ""
            paths = [p for m in sentence.get("moves") or [] for p in m.get("points") or [] if _point(p)]
            if not paths:
                continue
            near = any(math.hypot(float(x) - p[0], float(y) - p[1]) < 10 for _, x, y in marks
                       if isinstance(x, (int, float)) and isinstance(y, (int, float)) for p in paths)
            said = not marks and PUMPING.search(roman) and not NEGATION.search(roman)   # no pump pinned: what the line says
            if near or said:
                out.append(f"{shot.get('id') or f'shot {number}'} sentence {k}: a pump moves what travels here; list the pump "
                           "as a part of this picture and show it carrying the thing across (carry: rider = what it moves, "
                           "toward = where it lets go on the far side), instead of a move through it")
    return out


def place_problems(film: dict) -> list:
    """Every shot names its place, and a dive goes inside something new that the picture before shows (Navin, 24
    November 2026: "kisi part ke molecular level par jaane ka effect yaani zoom in jaise patte ke andar karte the"; r3's
    five shots in a row were each a "closer look" at the same membrane, so going inside was never felt)."""
    if not newer_rules(film):
        return []
    out, shots = [], film.get("shots") or []
    for number, shot in enumerate(shots, 1):
        sid = shot.get("id") or f"shot {number}"
        place = str(shot.get("place") or "").strip()
        if _on_manch(shot):          # a manch shot's place is its scene's world ("Manch: <the scene's name>"), never shown
            continue
        if not place or len(place.split()) > 5 or len(place) > 40:
            out.append(f"{sid}: place names what this picture shows in 1 to 4 words (\"Thylakoid\", \"ATP synthase\")")
            continue
        dive = shot.get("dive") or {}
        if number == 1 or dive.get("x", -1) == -1:
            continue
        before = shots[number - 2]
        if _plain(place).lower() == _plain(str(before.get("place") or "")).lower():
            out.append(f"{sid}: dives into {place!r} from a picture of the same place; a dive goes inside something new, and a "
                       "closer look at the same place is a zoom on the same picture")
            continue
        seen = " ".join([str(before.get("place") or ""), (before.get("visual") or {}).get("image_prompt") or ""]
                        + [f"{p.get('name') or ''} {p.get('looks') or ''}" for p in (before.get("visual") or {}).get("parts") or []
                           if isinstance(p, dict)]
                        + [f"{s.get('roman') or ''} " + " ".join(str(p.get("label") or "") for p in s.get("pins") or [])
                           for s in before.get("sentences") or []])
        if not (_tokens(place) - {"ka", "ki", "ke"}) & _tokens(seen):
            out.append(f"{sid}: dives into {place!r}, which the picture before does not show; a dive goes into a part that "
                       "picture shows")
    return out


def _turning_on(shot: dict, k: int) -> bool:
    """A part set spinning by an earlier sentence of this shot is still spinning at sentence ``k`` (1-based)."""
    on = set()
    for s in (shot.get("sentences") or [])[:k]:
        for a in s.get("acts") or []:
            if a.get("do") == "spin":
                on.add(a.get("part"))
            elif a.get("do") == "stop":
                on.discard(a.get("part"))
    return bool(on)


PART_ID = re.compile(r"^[a-z][a-z0-9_]{0,23}$")
TOUCHING = re.compile(r"\b(khul\w*|band ho\w*|band kar\w*|kas\w*|dab\w*|dabaa?v|pakad\w*|jud\w*|jod\w*|chipak\w*|nikal\w*|"
                      r"chhoot\w*|chhod\w*|ghoom\w*|ghuma\w*|opens?|clos\w*|grips?|squeez\w*|press\w*|binds?|releas\w*)\b", re.I)


def _point(value) -> bool:
    return isinstance(value, list) and len(value) == 2 and all(isinstance(v, (int, float)) and 0 <= v <= 100 for v in value)


# a part named as a job or a group is not one real thing (job p4, 1 December 2026: "teeno kaam" cut half a membrane with
# four proteins; the review's task A4 turns the director's rule into a code check)
NOT_ONE_THING = re.compile(r"(?i)(?<![a-z])(kaam|kaamon|process(es)?|prakriya|movement|motion|rotation|flow|reaction|"
                           r"teeno|teenon|dono|donon|saare|sab|sabhi|group|groups|all|both|"
                           r"ghoom(na|ta|te|ti)|ghum(na|ta|te|ti)|khul(na|ta|te|ti)|jod(na|ta|te)|tod(na|ta|te)|"
                           r"chal(na|ta|te)|pakad(na|ta|te)|chhod(na|ta|te)|daud(na|ta|te))(?![a-z])")


# a line that speaks of a part by a word pointing back ("Use dhakelne mein zor lagti hai": use = the cheez of the line
# before, 11.6.3a lines 36-37) names it, when an earlier line of the same shot said its name
REFERS_BACK = re.compile(r"(?i)\b(use|usse|usko|ise|isse|isko|inhe|unhe|woh|wo|yeh|ye|it|them)\b")


def parts_problems(film: dict) -> list:
    """Parts cut from an AI picture move as the narration says (Navin's routeS choice, 23 November 2026): every act names
    a listed part of its own picture, says what it does in a way the player can draw, and is spoken while it happens;
    every listed part is drawn in the picture and acted on; one thing at a time."""
    out = []
    for number, shot in enumerate(film.get("shots") or [], 1):
        sid = shot.get("id") or f"shot {number}"
        visual = shot.get("visual") or {}
        parts = [p for p in visual.get("parts") or [] if isinstance(p, dict)]
        sentences = shot.get("sentences") or []
        acted = [a for s in sentences for a in s.get("acts") or []]
        if parts and visual.get("type") not in ("photo", "cutaway"):
            out.append(f"{sid}: parts are cut from an AI picture (photo or cutaway); on a diagram light up its SVG ids (focus)")
            continue
        if len(parts) > MAX_PARTS:
            out.append(f"{sid}: {len(parts)} parts on one picture; at most {MAX_PARTS}")
        names, seen = {}, set()
        prompt = _content_words(visual.get("image_prompt") or "")
        for part in parts:
            pid = str(part.get("id") or "")
            if not PART_ID.match(pid) or pid in seen:
                out.append(f"{sid}: part id {pid!r} must be short, unique, a-z, digits and _")
            seen.add(pid)
            names[pid] = str(part.get("name") or "")
            job = NOT_ONE_THING.search(f"{pid.replace('_', ' ')} {part.get('name') or ''}")
            if job:
                out.append(f"{sid}: part {pid!r} ({part.get('name')}) is named as a job or a group ({job.group(0)!r}); a part is "
                           "ONE real thing in the picture (one protein, a ring, a stalk, a wheel, one molecule), named by what it is")
            if len((part.get("looks") or "").strip()) < 8:
                out.append(f"{sid}: part {pid!r} needs looks: how it looks in this picture (colour, shape, place)")
            if not (_content_words(f"{part.get('name') or ''} {part.get('looks') or ''}") & prompt):
                out.append(f"{sid}: part {pid!r} ({part.get('name')}) is not drawn by the image_prompt; describe it there as "
                           "its own clearly separate shape")
        carriers = {str(m.get("by") or "") for s in sentences for m in s.get("moves") or []} - {""}
        carriers |= {str(a.get("with_part") or "") for a in acted} - {""}     # the hands that go along with a push
        hidden = {str(p.get("id") or "") for p in parts if p.get("hide")}      # a painted part a card stands for
        hidden |= {str((shot.get("patri") or {}).get("part") or "")} - {""}    # it runs by energy
        for pid in names:
            if not any(a.get("part") == pid for a in acted) and pid not in carriers | hidden:
                out.append(f"{sid}: part {pid!r} is listed but nothing happens to it; act on it or leave it out")
        for pid in sorted(carriers - set(names)):
            out.append(f"{sid}: a move is carried by {pid!r}, which this shot's visual.parts does not list (rule E3)")
        for k, sentence in enumerate(sentences, 1):
            where = f"{sid} sentence {k}"
            acts = sentence.get("acts") or []
            crowd = [a for a in acts if a.get("do") in CROWD_ACTS]
            if len(acts) - len(crowd) + (1 if crowd else 0) > MAX_ACTS or len(crowd) > MAX_PARTS:
                out.append(f"{where}: {len(acts)} acts in one sentence; at most {MAX_ACTS}, one thing at a time (people "
                           f"nodding, shaking or swinging together count as one, up to {MAX_PARTS})")
            spoken = _spoken_words(f"{sentence.get('roman') or ''} {sentence.get('voice') or ''}")
            for act in acts:
                pid, do = act.get("part"), act.get("do")
                if pid not in names:
                    out.append(f"{where}: an act names part {pid!r}, which this shot's visual.parts does not list")
                    continue
                if do not in DOES:
                    out.append(f"{where}: act {do!r} on {pid!r}; it is one of {', '.join(DOES)}")
                    continue
                toward = act.get("toward") or []
                if do in TOWARD and not _point(toward):
                    out.append(f"{where}: {do} on {pid!r} needs toward [x, y] in 0..100 (where it closes, slides or goes)")
                if do not in TOWARD and toward:
                    out.append(f"{where}: {do} on {pid!r} takes no toward; write []")
                turns = act.get("turns") or 0
                if do == "swing" and not (isinstance(turns, (int, float)) and 5 <= abs(turns) <= 90):
                    out.append(f"{where}: swing on {pid!r} needs turns in degrees, 5 to 90 (how far the arm lifts)")
                if do == "turn" and not (isinstance(turns, (int, float)) and 5 <= abs(turns) <= 360):
                    out.append(f"{where}: turn on {pid!r} needs turns in degrees, 5 to 360 either way (-120 for one step)")
                if do not in ("turn", "swing") and turns:
                    out.append(f"{where}: {do} on {pid!r} takes turns 0")
                if do in ("suck", "grab", "carry") and not act.get("rider"):
                    what = {"suck": "pulls in", "grab": "holds", "carry": "carries across"}[do]
                    out.append(f"{where}: {do} on {pid!r} needs rider: the molecule it {what}")
                if act.get("rider") and do not in RIDES:
                    out.append(f"{where}: only {', '.join(RIDES)} take a rider; {do} on {pid!r} has rider \"\"")
                if do not in ("stop", "loose") and not shot.get("aside") and not _names_part(names[pid], spoken, sentence) \
                        and not (REFERS_BACK.search(sentence.get("roman") or "") and any(
                            _spoken_words(names[pid]) & _spoken_words(f"{s.get('roman') or ''} {s.get('voice') or ''}")
                            for s in sentences[:k - 1])):
                    out.append(f"{where}: part {names[pid]!r} {do}s here but the line does not name it (dikhaya = bola)")
            if parts and TOUCHING.search(sentence.get("roman") or "") and not acts and not moves(sentence) and not shot.get("patri") \
                    and sentence.get("part") not in ("hook", "recap"):
                out.append(f"{where}: the line says a part {TOUCHING.search(sentence.get('roman')).group(0)!r} but nothing "
                           "moves; show it on the part (acts)")
    return out


def _names_part(name: str, spoken: set, sentence: dict) -> bool:
    """Whether a line names a part: a word of 4+ letters of its name, or, for a name of short words only, one of those
    ("Tel": 12.6d's line "tel bankar beej mein jama ho jaate hain" was taken for a line that never names the oil)."""
    long = _spoken_words(name)
    if long:
        return bool(long & spoken)
    return bool(_tokens(name) & _tokens(f"{sentence.get('roman') or ''} {sentence.get('voice') or ''}"))


def picture_problems(film: dict) -> list:
    """A picture shows what its lines talk about: lines that name molecular machinery (ATP synthase, a photosystem, a
    pump) are not said over a whole-structure picture (a leaf, a cell, a chloroplast). The first heading film (11.6.3
    part b, 23 November 2026) dived leaf → cell → chloroplast while the voice already spoke of ATP synthase and H+, and
    Navin: "kheechdi si pak gayi ... wo kadi nhi ban paati". The opening question may ask before the journey."""
    out = []
    for number, shot in enumerate(film.get("shots") or [], 1):
        visual = shot.get("visual") or {}
        if shot.get("aside") or visual.get("type") not in ("photo", "cutaway") or style_for(shot) != "overview" or \
                drawn_model(visual.get("image_prompt")):
            continue
        named = [MACHINERY.search(_plain(s.get("roman") or "")) for s in shot.get("sentences") or [] if s.get("part") != "hook"]
        named = list(dict.fromkeys(m.group(0) for m in named if m))
        if named:
            out.append(f"{shot.get('id') or f'shot {number}'}: its lines talk about {', '.join(named[:3])} but its picture is a "
                       f"whole-structure view (\"{(visual.get('image_prompt') or '')[:70].strip()} ...\"); a picture shows what "
                       "its lines talk about: draw that part close up here, or say these lines on the shot that shows it")
    return out


def _int(value) -> int:
    try:
        return int(value or 0)
    except (TypeError, ValueError):
        return 0


def stepped_shot(shot: dict) -> bool:
    """A shot that builds a process on its one picture: STEPS_FROM or more numbered steps (F1)."""
    return sum(1 for sentence in shot.get("sentences") or [] if _int(sentence.get("step")) > 0) >= STEPS_FROM


def _adds(sentence: dict) -> bool:
    return any(sentence.get(key) for key in ("arrows", "pins", "moves", "grows", "fuses", "reacts", "cycles", "effects",
                                              "focus")) or bool((sentence.get("count") or {}).get("groups"))


def answer_openers(sentences: list) -> list:
    """The first word of every answer: a sentence said right after a question, itself no question."""
    out = []
    for asked, said in zip(sentences, sentences[1:]):
        if asked.rstrip().endswith("?") and not said.rstrip().endswith("?"):
            words = re.findall(r"[^\W\d_]+", said.lower())
            if words:
                out.append(words[0])
    return out


def opener_habit(sentences: list):
    """(opener, times, answers) when one first word opens more than OPENER_SHARE of at least OPENERS_FROM answers."""
    openers = answer_openers(sentences)
    if len(openers) < OPENERS_FROM:
        return None
    word, times = Counter(openers).most_common(1)[0]
    return (word, times, len(openers)) if times > OPENER_SHARE * len(openers) else None


def teaching_problems(film: dict, question: dict) -> list:
    """The teacher study's ways of drawing (22 November 2026; Navin's yes to F1, F2 and F3, judged on a BIE video):
    a process built step by step on one picture, amounts counted with beads, an analogy on its own everyday picture."""
    out, shots = [], film.get("shots") or []
    for number, shot in enumerate(shots, 1):
        sid = shot.get("id") or f"shot {number}"
        expected = 1
        for k, sentence in enumerate(shot.get("sentences") or [], 1):
            where = f"{sid} sentence {k}"
            step = _int(sentence.get("step"))
            if step:
                if step != expected:
                    out.append(f"{where}: step {step} comes where step {expected} is due; number a shot's steps 1, 2, 3 in "
                               "order on its one picture")
                expected = step + 1
                if not _adds(sentence):
                    out.append(f"{where}: step {step} adds nothing to the picture; each step draws its own arrow, pin or "
                               "motion on it")
            count = sentence.get("count") or {}
            groups, then = list(count.get("groups") or []), list(count.get("then") or [])
            if groups:
                sizes = [_int(g.get("n")) for g in groups + then]
                if any(not 1 <= n <= BEADS_MAX for n in sizes):
                    out.append(f"{where}: a bead group has 1 to {BEADS_MAX} beads")
                if then and sum(_int(g.get("n")) for g in groups) != sum(_int(g.get("n")) for g in then):
                    out.append(f"{where}: the count has {sum(_int(g.get('n')) for g in groups)} beads before = and "
                               f"{sum(_int(g.get('n')) for g in then)} after; the same atoms regroup, so both are the same")
                try:
                    inside = 3 <= float(count.get("x")) <= 97 and 3 <= float(count.get("y")) <= 97
                except (TypeError, ValueError):
                    inside = False
                if not inside:
                    out.append(f"{where}: the count's x, y are in 3..97")
            elif COUNT_SAID.search(sentence.get("roman") or "") and not shot.get("vastu"):      # on a measuring picture the sum stands on its board, in its units: beads are for atoms and things
                before = (shot.get("sentences") or [])[k - 2] if k > 1 else {}
                if not ((before.get("count") or {}).get("groups")):
                    out.append(f"{where}: the sentence counts ({COUNT_SAID.search(sentence.get('roman') or '').group(0)}); "
                               "show the count with beads (count) while it is said")
        if shot.get("aside"):
            visual = shot.get("visual") or {}
            # an aside is a photo of the analogy's own thing; a cutaway of it only when its inside is the lesson (the dam's
            # two water levels, an experiment's beakers: Navin, 2 December 2026, "10 mein se 10", as a chosen tool, never
            # a rule that replaces the photos)
            # the photo-look manch is a photo of the example's own place with its movers on it (Navin, 25 December 2026)
            if visual.get("type") not in ("photo", "manch") and not (visual.get("type") == "cutaway" and CUTAWAY_INSIDE.search(
                    visual.get("image_prompt") or "")):
                out.append(f"{sid}: an aside is an everyday picture, a photo of the analogy's own thing")
            pins = [p.get("label") or "" for sentence in shot.get("sentences") or [] for p in sentence.get("pins") or []] + \
                [str((shot.get("patri") or {}).get("mel") or "")]       # what runs by energy writes it under its peak itself (bie/brain/patri.py)
            # an aside that stands for something maps it; a story or an everyday example told in an aside has nothing to
            # map (code marks it ``analogy: false`` from its world's misaal_ka_mel; a form without the mark is judged as
            # an analogy, as before)
            if not any(MAPPING.search(label) for label in pins) and not question.get("golden") and \
                    shot.get("analogy", True) is not False:   # the plan says what it shows
                out.append(f"{sid}: the aside maps the analogy in a pin (\"baandh = membrane\")")
            # an aside cuts in from the film's world and back; inside a story told in asides, one aside may dive into the
            # next (the scientists' thought into the model of what they searched for: Navin's blend, 2 December 2026)
            inside = number > 1 and bool(shots[number - 2].get("aside"))
            if (shot.get("dive") or {}).get("x", -1) != -1 and not inside:
                out.append(f"{sid}: an aside cuts in (dive -1, -1); it is outside the film's world")
            if number < len(shots) and (shots[number].get("dive") or {}).get("x", -1) != -1 and not shots[number].get("aside"):
                out.append(f"{shots[number].get('id') or f'shot {number + 1}'}: after an aside the film cuts back to its "
                           "world (dive -1, -1)")
    process = sum(1 for point in question.get("points") or [] if isinstance(point, dict) and point.get("kind") == "process")
    if shots and process >= PROCESS_FROM and not any(stepped_shot(shot) for shot in shots):
        out.append(f"the question has {process} process points; tell the process on one picture, step by step (at least "
                   f"{STEPS_FROM} sentences with step 1, 2, 3 on one shot)")
    lines = question.get("teacher_lines") or []
    if question.get("script_lines") and lines:
        found = list(_sentences(film))
        on_aside = {}
        for line, (_where, shot, _sentence) in zip(lines, found):
            if (line.get("kind") or "") == "analogy":
                on_aside.setdefault(line.get("point") or "", []).append(bool(shot.get("aside")))
        for point, placed in on_aside.items():
            if not any(placed):
                out.append(f"the script's analogy {point} is not on its own picture; say it on an aside shot")
    if not lines:                                    # his own lines and the script's lines are said as written (B8)
        spoken = [s for _where, _shot, sentence in _sentences(film)
                  for s in SENTENCE_END.split(sentence.get("roman") or "") if s.strip()]
        habit = opener_habit(spoken)
        if habit:
            out.append(f"{habit[1]} of the film's {habit[2]} answers open with \"{habit[0].capitalize()}\"; open some with "
                       f"another teacher's opener ({TEACHER_OPENERS}), no one opener for more than half")
    return out


QUESTION_WORD = re.compile(r"\b(kyun|kyon|kyu|kaise|kya|kab|kahan|kaun|kitna|kitne|kitni)\b", re.I)
BRIDGE = re.compile(r"\b(jawab|isliye|isiliye|aisa|wajah|dekhiye|chaliye|aaiye|aayiye|isme|ismein|iska|iski|hota|suniye|samajhiye|"
                    r"nahi|nahin|haan)\b", re.I)
ORDER = re.compile(r"\b(dekho|samjho|samajho|socho|suno|rakho|chalo|jaano|batao|padho|pehchaano)\b|"
                   r"\b(pehchaan|dekh|samajh|jaan|maan|sun|soch)\s+lo\b", re.I)
INVITE = re.compile(r"\b(aaiye|aayiye|aaie|chaliye)\b", re.I)
SEPARATOR = re.compile(r"\s*(?:—|–|;|:|\?|\s-\s)\s*")


def _asked_then(roman: str):
    """(question clause, what follows it) for every clause of a line that asks (a question word among its last six words)
    and is followed by more of the same line."""
    pieces = SEPARATOR.split(roman or "")
    for before, after in zip(pieces, pieces[1:]):
        if after.strip() and QUESTION_WORD.search(" ".join(before.split()[-6:])):
            yield before, after


def added_words(line: str, said: str) -> list:
    """The words of the film's sentence that its script line does not have, in the sentence's order (an opener put in
    front, "Ab sawaal uthta hai ki ...", is three or four of them)."""
    have, out = _tokens(line), []
    for w in re.findall(r"[A-Za-z][A-Za-z0-9]*|[\u0900-\u097F]{3,}", _plain(said)):
        low = w.lower()
        if (len(low) >= 3 or low not in SHORT_STOP) and _stem(low) not in have and w not in out:
            out.append(w)
    return out


def teacher_problems(film: dict, question: dict) -> list:
    """Navin's script edits (20 November 2026) as checks: a question and its answer told apart by a bridge, the voice
    ending a question with ?, the respectful "aap" voice, an invitation after the opening question, and, when the job
    carries the teacher's own lines, every film sentence being his line in his order."""
    out, teacher = [], question.get("teacher_lines") or []
    found = list(_sentences(film))
    for where, _shot, sentence in found:
        roman, voice = sentence.get("roman") or "", sentence.get("voice") or ""
        asks = "?" in roman or any(True for _ in _asked_then(roman))
        if asks and "?" not in voice:
            out.append(f"{where}: the line asks a question; in voice end the question with ? and start its answer as a new "
                       "sentence (the voice pauses there)")
        left = unsaid(voice or roman)
        if left:
            out.append(f"{where}: the voice cannot say {' '.join(left)}; write it in words in voice (\"per\", \"aur\", "
                       "\"guna\", \"se banta hai\"), the screen keeps the sign")
        if teacher:                               # the teacher's own words are his call
            continue
        for before, after in _asked_then(roman):
            if not BRIDGE.search(" ".join(after.split()[:5])):
                out.append(f"{where}: the question runs straight into its answer ({' '.join(before.split()[-4:])} → "
                           f"{' '.join(after.split()[:3])}); ask it, then open the answer with a bridge (\"Iska seedha sa "
                           "jawab hai ...\", \"Aisa isliye hai kyunki ...\", \"Dekhiye, hota kya hai: ...\")")
        order = ORDER.search(roman)
        if order:
            out.append(f"{where}: {order.group(0)!r} orders the learner; speak with respect and take them along (dekhiye, "
                       "chaliye dekhte hain, pehchaan lete hain, aapko yaad rakhni hain)")
    if found and not teacher:
        first = found[0][2].get("roman") or ""
        second = (found[1][2].get("roman") or "") if len(found) > 1 else ""
        if not (INVITE.search(first) or INVITE.search(" ".join(second.split()[:6]))):
            out.append(f"{found[0][0]}: after the opening question invite the learner (\"Aaiye jaante hain.\")")
    if teacher:
        if len(found) != len(teacher):
            out.append(f"the film has {len(found)} sentences and the teacher's script {len(teacher)} lines: the film's "
                       "sentences are his lines, every one, in his order")
        for n, (line, (where, _shot, sentence)) in enumerate(zip(teacher, found), 1):
            words = _tokens(line.get("roman") or "")
            kept = len(words & _tokens(sentence.get("roman") or "")) / max(1, len(words))
            if kept < TEACHER_MATCH:
                start = " ".join((line.get("roman") or "").split()[:6])
                out.append(f"{where} is not the teacher's line L{n} (\"{start} ...\"; {kept:.0%} of his words kept): keep "
                           "his words, fixing only spelling slips")
            elif question.get("script_lines"):      # the script's line as written, nothing put in front (B8)
                added = added_words(line.get("roman") or "", sentence.get("roman") or "")
                if len(added) >= ADDED_WORDS:
                    out.append(f"{where} adds words the script's line L{n} does not say ({' '.join(added[:6])}): say the "
                               "line as written, with no opener, question opener or bridge in front of it")
    return out


PLANNED_WAY = re.compile(r"\bWAY ([a-z]+)\b")
PLANNED_RELATION = re.compile(r"\bRELATION ([a-z_]+):")
CROSS = re.compile(r"[\u2715\u2716\u274c\u2717]|\b(?:nahi|nahin|galat|wrong|not)\b", re.I)


def _does_something(sentence: dict) -> bool:
    return bool(sentence.get("reacts") or sentence.get("moves") or sentence.get("acts") or sentence.get("fuses")
                or sentence.get("grows") or sentence.get("cycles") or sentence.get("effects") or sentence.get("badlo"))


def _crowd(sentence: dict) -> bool:
    return any(int(m.get("count") or 1) >= 6 or m.get("loop") for m in sentence.get("moves") or [])


def _on_figure(shot: dict, k: int) -> bool:
    figure = shot.get("figure") or {}
    return bool(str(figure.get("svg") or "").strip()) and (not figure.get("on") or k in figure.get("on"))


# what each way of the book needs to be seen on its line (A7, the review of 1 December 2026: the director follows the
# scene plan line by line, checked by code; Navin on g1: "baaki kucch cheejen to tumne hi final kar di")
WAY_NEEDS = {
    "ghatna": (lambda shot, s, k: _does_something(s) or _on_manch(shot), "the event happens on its line (reacts, moves, acts or effects)"),
    "mechanism": (lambda shot, s, k: bool(s.get("acts") or s.get("reacts") or s.get("to_step") or (shot.get("visual") or {}).get("steps")),
                  "the machine works on its line (acts on its parts, a step picture, or reacts at the site)"),
    "kahani": (lambda shot, s, k: (shot.get("visual") or {}).get("type") in ("photo", "diagram"),
               "a story is told on a picture of the people (photo, or a rich illustration), not on a cutaway"),
    "misaal": (lambda shot, s, k: (shot.get("visual") or {}).get("type") == "photo",
               "an everyday example is shown on its own real photo"),
    "bheed": (lambda shot, s, k: _crowd(s) or bool(s.get("count")),
              "a crowd is many molecules moving in their place (a move with count 6 or more, or loop), or a spoken count"),
    "urja": (lambda shot, s, k: bool(s.get("pins") or s.get("moves") or s.get("effects") or s.get("acts")) or _on_figure(shot, k),
             "the high and the low are shown (cards by them, a move from high to low, or the inset)"),
    "tulna": (lambda shot, s, k: bool(shot.get("split") or shot.get("table")), "a comparison is shown side by side (split or table)"),
    "naam": (lambda shot, s, k: bool(s.get("pins") or s.get("focus")), "the name is pinned on its thing (pins or focus)"),
}


def plan_problems(film: dict, question: dict) -> list:
    """The scene plan's way (and a refusal) on each line is seen in the film: each line's NOTE carries its ``WAY <id>``
    and maybe ``RELATION reject:`` from BIE's scene planner (``bie/brain/dikhana.py``); the film's sentences are the
    script's lines in order."""
    lines = question.get("teacher_lines") or []
    if not lines:
        return []
    out = []
    for n, (line, (where, shot, sentence)) in enumerate(zip(lines, _sentences(film)), 1):
        note = str(line.get("note") or "")
        k = int(where.rsplit(" ", 1)[-1]) if where.rsplit(" ", 1)[-1].isdigit() else 0
        way = PLANNED_WAY.search(note)
        need = WAY_NEEDS.get(way.group(1)) if way else None
        if need and not need[0](shot, sentence, k):
            out.append(f"{where} (line {n}): the scene plan shows this line by the way {way.group(1)!r}: {need[1]}")
        relation = PLANNED_RELATION.search(note)
        if relation and relation.group(1) == "reject":
            labels = " ".join(str(p.get("label") or "") for p in sentence.get("pins") or [])
            if not CROSS.search(labels):
                out.append(f"{where} (line {n}): the plan says this line refuses something: a card with \u2715 on the thing "
                           "refused, on this line")
    return out


TURNING = re.compile(r"\b(ghoom\w*|ghuma\w*|rotor|rotate\w*|spin\w*)\b", re.I)
# "made again": regenerate, or again (dobara, phir se) with a making word close after it ("RuBP dobara banta hai",
# "acceptor dobara kaise milta hai"); a plain "dobara" is not a return ("dobara proton pumping ki energy": the first
# heading films, 23 November 2026, where it forced a wheel onto a proton's one-way trip)
AGAIN = re.compile(r"\bregenerat\w*|\b(?:dobara|phir se)\s+(?:\w+\s+){0,2}?(?:ban\w*|mil\w*|taiyaa?r\w*|restor\w*|renew\w*)\b",
                   re.I)
EVERYDAY = re.compile(r"\b(jaise|jaisa|jaisi|samajhiye|samjhiye|misaal|ki tarah|baandh|dam|motor|battery|turbine|conveyor)\b", re.I)


def chained(reacts: list) -> bool:
    """Two meetings that are one event in steps (Navin, 1 December 2026: "paani ko todkar do hydrogen bane ek oxygen,
    phir hydrogen se electron nikalke apne raaste par jaata aur proton bachta"): exactly two reacts, the second taking
    one of the first one's products."""
    if len(reacts) != 2:
        return False
    made = {str(o.get("what")) for o in reacts[0].get("outputs") or []}
    return any(str(i.get("what")) in made for i in reacts[1].get("inputs") or [])


ROUND_TRIP_GAP = 6.0          # percent: a path that ends this close to where it began has gone round


def round_trip(move: dict) -> bool:
    """A thing that goes round on the picture and comes back to where it started (Navin, 1 December 2026, 18:13: "cycle
    wale raaste mein electron ghum kar wahi aa rha hai"): its path has 3 or more points and ends within ROUND_TRIP_GAP of
    its start. Such a move shows a line's "ghoom kar" (the cyclic electron in 11.6.3a, line 4, was asked for a turning
    machine part)."""
    points = [p for p in move.get("points") or [] if isinstance(p, (list, tuple)) and len(p) == 2]
    if len(points) < 3:
        return False
    try:
        (x0, y0), (x1, y1) = (float(v) for v in points[0]), (float(v) for v in points[-1])
    except (TypeError, ValueError):
        return False
    return ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5 <= ROUND_TRIP_GAP


def mechanism_problems(film: dict, question: dict | None = None) -> list:
    """Navin's choice after comparing every Q14 film (21 November 2026): the whole mechanism shown (a turning machine
    turns, a returning process is a wheel), molecules meeting one at a time and named as they meet, a question before
    every mechanism, and everyday pictures through the film, as in his film A. An aside shot is an everyday picture; a
    film made from the chapter's script has the script's analogies and no others (its lines are the script's), so the
    count is the script's to keep, not the film's."""
    out, shots = [], film.get("shots") or []
    asked = 0
    met: set = set()                      # the kit things a line has said by name so far
    # a film told in the chapter's script or the teacher's own lines asks where those lines ask: r4 of 11.6.3b (24
    # November 2026) spent two rounds and ended "needs_fix" because a question demanded per mechanism shot could not be
    # added without breaking "the film's sentences are the script's lines, every one"
    lined = bool((question or {}).get("teacher_lines"))
    for number, shot in enumerate(shots, 1):
        sid = shot.get("id") or f"shot {number}"
        sentences = shot.get("sentences") or []
        has_wheel = any(s.get("cycles") for s in sentences)
        mechanism = any((s.get("reacts") or s.get("cycles") or any((e.get("type") == "spin") for e in s.get("effects") or [])
                         or s.get("acts")) and s.get("part") != "recap" for s in sentences)
        has_question = any("?" in (s.get("voice") or "") for s in sentences)
        asked += has_question
        if mechanism and not has_question and not lined:
            out.append(f"{sid}: a mechanism is shown here but no question is asked before it; ask one (it ends with ? in "
                       "voice) so the voice pauses before the answer")
        for k, s in enumerate(sentences, 1):
            where, roman = f"{sid} sentence {k}", s.get("roman") or ""
            if shot.get("ghatna"):                                   # a chain's world goes round itself, and its ring with it (ghatna_kahani.gol)
                continue
            if TURNING.search(roman) and not s.get("cycles") and not any(e.get("type") == "spin" for e in s.get("effects") or []) \
                    and not any(a.get("do") in ("turn", "spin") for a in s.get("acts") or []) and not _turning_on(shot, k) \
                    and not any(round_trip(m) for m in s.get("moves") or []):
                out.append(f"{where}: the line says something turns ({TURNING.search(roman).group(0)!r}); show it turning: "
                           "the turning part of the picture turns (acts: turn or spin), or a spin effect on a diagram")
            if AGAIN.search(roman) and not has_wheel:
                out.append(f"{where}: the line says something is made again; show the return as a wheel (cycles) in this shot")
            reacts = s.get("reacts") or []
            if len(reacts) > 1 and not chained(reacts):
                out.append(f"{where}: {len(reacts)} meetings in one sentence; one meeting at a time")
            if reacts and len(s.get("moves") or []) > 1:
                out.append(f"{where}: a meeting and {len(s.get('moves'))} other flows in one sentence; besides the meeting, "
                           "at most one flow moves")
            spoken = _tokens(roman) | _tokens(s.get("voice") or "")
            about = set(s.get("about") or [])
            here = {str(x.get("what") or "") for r in reacts for x in (r.get("inputs") or []) + (r.get("outputs") or [])}
            met |= {w for w in here | about | {str(m.get("what") or "") for m in s.get("moves") or []} if says(w, spoken)}
            for r in ([] if (question or {}).get("golden") else reacts):   # a script line names what it names (B8)
                for x in (r.get("inputs") or []) + (r.get("outputs") or []):
                    what = str(x.get("what") or "")
                    if x.get("held"):
                        continue        # resting on the picture since an earlier line named it (chhaya_film takes)
                    if "unnamed" in x:
                        continue        # the line points at it ("do tukde") and the screen puts no unsaid name on it
                    if what in about and what in met:
                        continue        # the line points at it ("use toda jaata hai") and an earlier line named it
                    if KIT["molecules"].get(what) and not says(what, spoken):
                        out.append(f"{where}: {what} takes part in the meeting but the line does not name it; name every "
                                   "molecule as it meets")
    if len(shots) >= 4:
        if asked * 2 < len(shots) and not lined:
            out.append(f"questions in {asked} of {len(shots)} shots; ask in at least half of them, as a teacher does")
        pictures = sum(1 if shot.get("aside") else sum(bool(EVERYDAY.search(s.get("roman") or "")) for s in shot.get("sentences") or [])
                       for shot in shots)
        if pictures < max(2, len(shots) // 3) and not (question or {}).get("script_lines"):
            out.append(f"{pictures} everyday picture(s) in the film; give one every two or three shots: an everyday "
                       "comparison in the line (jaise a dam, a motor, a battery, a turbine) or an aside shot")
    return out


def layout_problems(film: dict) -> list:
    """A structure pinned in two pictures stays on the same side of the other structures pinned with it (the Q14 review:
    the proton pump was left of ATP synthase in shot 4 and right of it in shot 6)."""
    places = []
    for number, shot in enumerate(film.get("shots") or [], 1):
        xs = {}
        for sentence in shot.get("sentences") or []:
            for pin in sentence.get("pins") or []:
                try:
                    xs.setdefault((pin.get("label") or "").strip().lower(), []).append(float(pin["x"]))
                except (KeyError, TypeError, ValueError):
                    continue
        places.append((shot.get("id") or f"shot {number}", {k: sum(v) / len(v) for k, v in xs.items() if k}))
    out, told = [], set()
    for i, (first, a) in enumerate(places):
        for later, b in places[i + 1:]:
            both = sorted(set(a) & set(b))
            for one, two in ((one, two) for k, one in enumerate(both) for two in both[k + 1:]):
                da, db = a[one] - a[two], b[one] - b[two]
                if da * db < 0 and abs(da) > 10 and abs(db) > 10 and (one, two) not in told:
                    told.add((one, two))
                    left, right = (one, two) if da < 0 else (two, one)
                    out.append(f"{later}: {left!r} is left of {right!r} in {first} but right of it here; keep the same "
                               "left-right layout in every picture (write it into image_prompt and pin it there)")
    return out


def _sentences(film: dict):
    for number, shot in enumerate(film.get("shots") or [], 1):
        for k, sentence in enumerate(shot.get("sentences") or [], 1):
            yield f"{shot.get('id') or f'shot {number}'} sentence {k}", shot, sentence


ALIASES = {"h": "proton", "hydrogen": "proton", "electrons": "electron", "e": "electron"}


def _stem(word: str) -> str:
    word = word.lower()
    word = word[:-1] if len(word) > 4 and word.endswith("s") and not word.endswith("ss") else word
    return ALIASES.get(word, word)


def _content_words(text: str) -> set:
    """The words that carry a book line's meaning: English words of 4+ letters (not grammar words) and its terms, plural
    and H+/proton folded together."""
    text = _plain(text)
    words = {_stem(w) for w in re.findall(r"[A-Za-z]{4,}", text) if w.lower() not in STOP}
    return words | {_stem(studio_terms._norm_term(t)) for t in studio_terms.TERM.findall(text) if studio_terms.is_term(t)}


def _spoken_words(text: str) -> set:
    text = _plain(text)
    return {_stem(w) for w in re.findall(r"[A-Za-z]{4,}", text)} | {
        _stem(studio_terms._norm_term(t)) for t in studio_terms.TERM.findall(text) if studio_terms.is_term(t)}


def book_problems(film: dict, question: dict) -> list:
    """Every book line taught by a sentence that speaks its words, and the film's prerequisite and use sentences. Words
    are free: no word is refused for not being in the book (Navin, 20 November 2026)."""
    lines = question.get("book_lines") or []
    out, claims, parts = [], {}, set()
    for where, _shot, sentence in _sentences(film):
        if lines:
            teaches = sentence.get("teaches")
            if not isinstance(teaches, list):
                out.append(f"{where}: teaches is missing (the numbers of the book lines it teaches, [] for none)")
                teaches = []
            for n in teaches:
                if not isinstance(n, int) or not 1 <= n <= len(lines):
                    out.append(f"{where}: teaches B{n}, but the book lines are B1 to B{len(lines)}")
                else:
                    claims.setdefault(n, []).append(sentence.get("roman") or "")
        if "part" in sentence:
            parts.add(sentence.get("part"))
            if sentence.get("part") not in PARTS:
                out.append(f"{where}: part must be one of {', '.join(PARTS)}")
    for line in lines:
        said = claims.get(line["n"])
        words = _content_words(line["text"])
        if not said:
            # taught by an earlier part of the same heading (job p4: 11.6.3b spent its 5 rounds on part a's line)
            if not taught_elsewhere(line["text"], question.get("earlier_parts") or []):
                out.append(f"book line B{line['n']} is not taught: {line['text'][:160]}")
        # a follow-up line with no key word of its own ("If yes, which one?", Photosynthesis q08, 21 November 2026) is
        # taught by the sentence that lists it; asking for its key words could never be met and spent 3 extra rounds
        elif words and not words & _spoken_words(" ".join(said)):
            out.append(f"book line B{line['n']} is listed in teaches, but none of its key words is spoken there: "
                       f"{line['text'][:120]}")
    if lines or parts:
        # a heading cut into several films is one lesson (NIYAM TG-84): what must be known first stands in its first film, where it is used next in its last
        head = question.get("heading") or {}
        number, films = int(head.get("film") or 1), int(head.get("films") or 1)
        for part, what in (("prerequisite", "what the learner must know first"),
                           ("use", "where this concept is used next and the effect of what happened")):
            if part not in parts and (number <= 1 if part == "prerequisite" else number >= films):
                out.append(f"no sentence is a {part} ({what}); every film has at least one")
    return out


def _molecules_of(sentence: dict) -> list:
    names = [m.get("what") for m in sentence.get("moves") or []]
    for react in sentence.get("reacts") or []:
        names += [x.get("what") for x in (react.get("inputs") or []) + (react.get("outputs") or [])]
    for cycle in sentence.get("cycles") or []:
        for station in cycle.get("stations") or []:
            names += [station.get("becomes")] + list(station.get("takes") or []) + list(station.get("gives") or [])
    return [n for n in dict.fromkeys(names) if n in KIT["molecules"]]


def _unexplained(stations: list, rest: list) -> list:
    """The stations that cannot each get a sentence of their own (a sentence that speaks the station's label or the
    molecule it makes), matched one sentence per station."""
    said = [_spoken_words((s.get("roman") or "") + " " + (s.get("voice") or "")) | _words(s.get("roman") or "")
            | _tokens(s.get("roman") or "") for s in rest]
    return _unmatched(stations, said, _station_names)


def _station_names(station: dict) -> set:
    """What names a wheel's station: the words of its label, short ones too (CF0, ATP), and the kit molecule it makes;
    a plain sprite (a dot, a drop) names nothing (the first heading films, 23 November 2026: a station that became a
    'dot' waited for a line to say "dot")."""
    label = station.get("label") or ""
    words = {_stem(w) for w in re.findall(r"[A-Za-z]{4,}", _plain(label))} | {t for t in _tokens(label) if t not in STOP}
    made = station.get("becomes") or ""
    if made in KIT["molecules"]:
        words |= {_stem(studio_terms._norm_term(t)) for t in studio_terms.TERM.findall(made) if studio_terms._norm_term(t)}
        words |= {made.lower()} | {t for t in _tokens(KIT["molecules"][made].get("name") or "") if t not in STOP}
    return words


def _unmatched(items: list, said: list, names) -> list:
    """The items that cannot each get a sentence of their own, matched one sentence per item."""
    options = [[i for i, words in enumerate(said) if names(item) & words] for item in items]
    owner = {}
    def place(j, seen):
        for i in options[j]:
            if i not in seen:
                seen.add(i)
                if i not in owner or place(owner[i], seen):
                    owner[i] = j
                    return True
        return False
    return [item for j, item in enumerate(items) if not place(j, set())]


def screen_problems(film: dict, question: dict) -> list:
    """One thing at a time: at most MAX_KINDS kit molecules on screen at once in a shot (what loops, what a reaction
    made and a turning wheel stay on screen until the shot ends); a wheel with n stations keeps turning for n more
    sentences after the one that starts it, one station explained per sentence (the Q14 ending told the whole cycle in
    one sentence)."""
    out = []
    for number, shot in enumerate(film.get("shots") or [], 1):
        sid = shot.get("id") or f"shot {number}"
        staying, leaving = set(), {}
        for k, sentence in enumerate(shot.get("sentences") or [], 1):
            leaving = {what: t for what, t in leaving.items() if t >= k}         # what its own line said goes by now
            now = staying | set(leaving) | set(_molecules_of(sentence))
            if len(now) > MAX_KINDS:
                out.append(f"{sid} sentence {k}: {len(now)} different molecules on screen at once "
                           f"({', '.join(sorted(now))}); at most {MAX_KINDS}: split the step over sentences or shots")
            staying |= {m.get("what") for m in sentence.get("moves") or [] if m.get("loop") and m.get("what") in KIT["molecules"]}
            for react in sentence.get("reacts") or []:
                for x in react.get("outputs") or []:
                    if x.get("what") in KIT["molecules"] and isinstance(x.get("till"), int):
                        leaving[x["what"]] = max(leaving.get(x["what"], 0), k + x["till"])
                    elif x.get("what") in KIT["molecules"]:
                        staying.add(x["what"])
            for cycle in sentence.get("cycles") or []:
                staying |= {n for st in cycle.get("stations") or [] for n in [st.get("becomes")] + list(st.get("takes") or [])
                            + list(st.get("gives") or []) if n in KIT["molecules"]}
            rest = (shot.get("sentences") or [])[k:]
            for cycle in sentence.get("cycles") or []:
                stations = cycle.get("stations") or []
                if len(stations) > len(rest):
                    out.append(f"{sid} sentence {k}: a wheel with {len(stations)} stations turns for only {len(rest)} "
                               f"sentence(s) after the one that starts it; keep it turning for {len(stations)} more "
                               "sentences, one station explained per sentence")
                else:
                    for station in _unexplained(stations, rest):
                        if not _station_names(station):
                            out.append(f"{sid} sentence {k}: a station of the wheel is a plain "
                                       f"{station.get('becomes') or 'dot'} with no label; label it with what happens there "
                                       "and say that in one of the sentences while the wheel turns")
                            continue
                        name = station.get("label") or station.get("becomes") or "a station"
                        out.append(f"{sid} sentence {k}: the wheel's station {name!r} is not explained in a sentence of "
                                   "its own (say its name or what it makes in one of the sentences while the wheel turns)")
    return out


def write(client, model: str, question: dict, *, course: str = "", language: str = "Hinglish", chapter: str = "",
          max_rounds: int = 3, look: str | None = None) -> dict:
    convo = messages(question, course=course, language=language, chapter=chapter, look=look)
    rounds, usage, film, found = [], {"input_tokens": 0, "output_tokens": 0}, None, ["no answer yet"]
    for number in range(1, max_rounds + 1):
        try:
            reply = _ask(client, model, convo)
        except Exception as exc:
            if film is None or getattr(exc, "kind", None) == "plan_limit":
                raise
            # a later round's call failed twice: the film of the round before stands, with its findings and why it stopped
            found = list(found) + [f"round {number}: the maker's call failed ({str(exc)[:120]}); the film of round {number - 1} is kept"]
            rounds.append({"round": number, "problems": found, "failed": str(exc)[:200]})
            break
        for key in usage:
            usage[key] += int((reply.get("usage") or {}).get(key) or 0)
        film = without_empty_cupboard(parse(reply.get("content", "")), question)
        found = problems(film, question)
        rounds.append({"round": number, "problems": found})
        if not found:
            break
        convo = convo + [{"role": "assistant", "content": reply.get("content", "")},
                         {"role": "user", "content": PROBLEMS_PROMPT + "\n- ".join(found)}]
    return {"film": film, "problems": found, "rounds": rounds, "usage": usage}


def _ask(client, model: str, convo: list) -> dict:
    """One maker call, asked once more if it fails in a way a retry can help (a stuck or timed-out call): the first
    11.6 section job (23 November 2026) lost all three films to one codex call that did not finish in 30 minutes."""
    try:
        return client.chat(model=model, messages=convo, schema=SCHEMA)
    except Exception as exc:
        if not getattr(exc, "retryable", False):
            raise
        return client.chat(model=model, messages=convo, schema=SCHEMA)


IMAGE_SUFFIX = (" Photorealistic, natural colours, documentary quality, 16:9 landscape. No text, no letters, no numbers, "
                "no labels, no arrows or symbols, no logos, no watermark, no recognisable real person.")


CUTAWAY_SUFFIX = (" Scientific cutaway illustration: transparent cross-section, glossy cells, soft volumetric light, depth, "
                  "calm dark teal background, painterly 3D look, 16:9 landscape. No text, no letters, no numbers, no labels, "
                  "no arrows or symbols, no loose molecules or balls floating in the scene (BIE animates those over the "
                  "picture), no logos, no watermark.")
NO_MARKS = (" No text, no letters, no numbers, no labels, no arrows or symbols, no loose molecules or balls floating in the "
            "scene (BIE animates those over the picture), no logos, no watermark.")
# how a cutaway looks (Navin, 22 November 2026, on the 11.6 films: "visuals asli banane the, unki quality mein girawat aayi
# hai, ab cheezen zyada banawati lag rahi hain"; what he liked: where a thing binds and where it flows, "H⁺ ko membrane se
# paas karane wala receptor achhe se present kiya hai"). "glossy" is the look the films had; the look test puts the others
# beside it on the same shots, and Navin's eye chooses.
CUTAWAY_STYLES = {
    "glossy": CUTAWAY_SUFFIX,
    "matte": (" Realistic scientific render, not a cartoon: matte non-reflective surfaces with fine natural texture, true "
              "relative sizes, soft natural light with ambient occlusion in the creases, gentle depth of field, muted natural "
              "colours. No glossy or plastic sheen, no glow, no neon, no painterly haze, no volumetric light rays, whatever "
              "the words above say about light. 16:9 landscape." + NO_MARKS),
    "structure": (" Rendered like a structural-biology figure made from real atomic structures (cryo-EM and PDB models in a "
                  "physically based renderer): each protein a matte atomic-surface model with its real shape, the membrane as "
                  "densely packed lipid heads and tails, neutral studio light, strong ambient occlusion, photographic depth of "
                  "field, colours only as tints on the real shapes. No glossy plastic, no glow, no volumetric light rays, "
                  "whatever the words above say about light. 16:9 landscape." + NO_MARKS),
    # Navin's choice after the look test (22 November 2026, open ended: "baad mein mai apni choice badal bhi sakta hun"):
    # "proteins aur molecular machinery ke close-ups mein Structure; poore chloroplast jaise overview shots mein Matte.
    # Structure ki surface par halki, controlled sheen achhi rahegi ... chloroplast ke matte structure ko controlled chamak
    # deke achha kiya ja sakta hai"
    "close_up": (" Rendered like a structural-biology figure made from real atomic structures (cryo-EM and PDB models in a "
                 "physically based renderer): each protein a smooth atomic-surface model with its real shape and a light, "
                 "controlled satin sheen (never glossy plastic, never gritty or sandpaper-rough), the membrane as a real "
                 "lipid bilayer with visible thickness (two layers of densely packed lipid heads with their tails between "
                 "them, seen at the cut edge, a living, flexible sheet that curves and ripples a little along its length, "
                 "its lipid heads slightly uneven, never a ruler-straight row of identical beads, each protein sitting "
                 "through it at its true depth), soft "
                 "neutral studio light with ambient occlusion, photographic depth of "
                 "field, colours as tints on the real shapes. No glow, no volumetric light rays, whatever the words above "
                 "say about light. 16:9 landscape." + NO_MARKS),
    "overview": (" Realistic scientific render of the whole structure at this scale, not a cartoon: natural textures, true "
                 "relative sizes, soft natural light with ambient occlusion, a light controlled satin sheen on membranes "
                 "and envelopes (never glassy or plastic, no sparkle), every membrane with its real thickness (a double "
                 "layer where it is cut) and curving naturally like living tissue, never ruler-straight, gentle depth of "
                 "field, muted natural colours. Draw "
                 "no individual proteins or molecules at this scale unless the words above name them. No glow, no "
                 "volumetric light rays, whatever the words above say about light. 16:9 landscape." + NO_MARKS),
    # Navin, 24 November 2026, 14:41, after the real electron micrographs of thylakoids and stroma: "Iska alag se pehale yha
    # banwake dekhenge"; the trial pictures (VM job a1-asli-thylakoid-stroma) were drawn with these words, and he chose
    # to see r4 of 11.6.3b in this look, in "asli_mixed" (protein close-ups as close_up, the rest asli) and in "mixed"
    "asli": (" Rendered as the real inside of a chloroplast looks in electron micrographs and cryo-electron tomograms, given "
             "soft natural colour: thylakoid membranes are thin double-layered sheets that bend, curve and ripple, stacked "
             "like coins into grana and joined by thin unstacked stroma lamellae, never a thick band and never "
             "ruler-straight; where proteins are seen, the membrane is crowded with protein complexes packed side by side "
             "like cobblestones, each with its real atomic-surface shape and a light satin sheen, with little bare lipid "
             "between them; the stroma is a dense, finely granular, slightly cloudy fluid whose grain is a soft, "
             "out-of-focus texture of tiny ribosome-sized specks belonging to the fluid itself, with an occasional dark "
             "round plastoglobule or pale starch grain, never an empty smooth background. Soft controlled light with "
             "ambient occlusion, gentle depth of field, muted natural colours. No glow, no volumetric light rays, whatever "
             "the words above say about light. 16:9 landscape." + NO_MARKS),
}
# the films' cutaways: "mixed" draws a close-up of proteins and molecular machinery as "close_up" and a whole-structure
# view as "overview"; "glossy" brings back the look the films had until 22 November 2026
# Navin, 23 November 2026, after the first heading film: "Is baar matte with controlled roshni nhi pehale wale chamakdaar
# tarike se hi banao video" (his 22 November choice was open ended); Navin, 24 November 2026, after r3 of 11.6.3b in the
# hybrid look: "Behtar laga achha bana hai", so the hybrid look is the films' look again
FILM_STYLE = "mixed"
# the parts that move are solid, so they can be cut and so the mechanism reads (Navin, 23 November 2026, on routes A and B:
# "kuchh jyada hi transparent hai ... bahut hi transparent beta aur na dikhne wali dandi"): whatever the cutaway style
# says about transparency, these parts are opaque and fully in view; "solid, separate, clean edge" made toy shapes (the
# first parts film of 11.6.3b, Navin, 23 November 2026: "ekdum nakli"), so they stay as real as the rest of the picture
SOLID_PARTS = (" These parts are opaque and fully in view, not behind glass or a see-through layer and not covered by another "
               "part, and drawn exactly as real and detailed as everything else in the picture (their true structure and "
               "surface, never a simplified, cartoon or toy shape): {parts}.")
MACHINERY = re.compile(r"(?i)\b(proteins?|complex(es)?|enzymes?|ps ?ii?\b|photosystems?|atp synthase|cf[0₀1₁]|cytochromes?|"
                       r"plastoquinone|plastocyanin|ferredoxin|rubisco|reaction cent(re|er)|molecules?|molecular|carriers?|"
                       r"channels?|pumps?|antenna)")
NO_MACHINERY = re.compile(r"(?i)\bno (individual |molecular )?(proteins?|molecules)\b")


def style_for(shot: dict) -> str:
    """How a cutaway is drawn under FILM_STYLE "mixed": a close-up of proteins or molecular machinery as a structure, a
    whole-structure view (a chloroplast, a leaf, a cell) as an overview."""
    prompt = (shot.get("visual") or {}).get("image_prompt", "")
    if NO_MACHINERY.search(prompt):
        return "overview"
    return "close_up" if MACHINERY.search(prompt) else "overview"


# a drawing of a process, not a view of a leaf or a cell: a flowchart, a pathway built as a staircase or a ladder, a clean
# molecular-scale stage. The level rule (a picture shows what its lines talk about) is about views; 11 of the 11 it named in
# 12.2 and 12.6 were such drawings (24 December 2026)
MODEL = re.compile(r"(?i)\b(flow ?chart|flow ?diagram|diagram|schematic|built as|drawn as a|laid out as|sculpture|staircase|ladder|"
                   r"at (?:the )?(?:scale of single|molecular scale)|scale of single (?:small )?molecules|teaching t(?:able|ray))")


def drawn_model(prompt: str) -> bool:
    return bool(MODEL.search(str(prompt or "")))


CLOSE = re.compile(r"(?i)\b(close[- ]?ups?|closer|magnified|enlarged|zoom(ed)? in|macro)\b")


def close_view(shot: dict) -> bool:
    """A picture that shows proteins or molecular machinery from close by (Navin's "asli_mixed" look, 24 November 2026:
    these stay as clean as the hybrid's close-ups; grana, a thylakoid, the stroma and wide membrane views are drawn asli)."""
    prompt = (shot.get("visual") or {}).get("image_prompt", "")
    return bool(CLOSE.search(prompt) and MACHINERY.search(prompt) and not NO_MACHINERY.search(prompt))


COLOUR_WORDS = {"amber", "black", "blue", "bright", "brown", "copper", "cool", "dark", "deep", "emerald", "glow", "glowing",
                "gold", "golden", "gray", "green", "grey", "ivory", "jade", "light", "orange", "pale", "pink", "purple", "red",
                "sage", "silver", "teal", "translucent", "transparent", "turquoise", "violet", "warm", "white", "yellow"}
STYLE_WORDS = {"and", "aur", "camera", "cinematic", "colour", "colours", "color", "colors", "continuous", "depth", "every", "glossy",
               "har", "journey", "lighting", "look", "macro", "material", "palette", "par", "photoreal", "photorealistic",
               "realistic", "same", "scale", "scientific", "shadow", "shadows", "soft", "structural", "the", "volumetric", "with",
               # a surface or a style, never a structure (the first heading films, 23 November 2026: "matte" in the look's
               # workshop clause matched the chloroplast picture's "matte textures", and a motor was drawn in the stroma)
               "calm", "clean", "crisp", "detailed", "documentary", "everyday", "hydrated", "matte", "natural", "painterly",
               "photographic", "rich", "sharp", "texture", "textured", "textures"}


GENERIC_WORDS = {"above", "back", "behind", "below", "beside", "biological", "bottom", "center", "central", "centre", "consistent",
                 "facing", "far", "front", "inside", "large", "leave", "left", "lower", "many", "middle", "near", "one", "open",
                 "orientation", "outside", "previous", "right", "selected", "several", "side", "small", "target", "top", "two",
                 "upper", "all", "also", "any", "are", "both", "but", "each", "for", "from", "had", "has", "have", "its", "more",
                 "not", "only", "such", "than", "that", "then", "there", "this", "very", "was", "where", "while"}


def _structure_words(text: str) -> set:
    """The words that name structures: not colours, style, places in the frame or sizes (the second Q14 remake: "proton
    pump copper left" matched a cell picture's "upper left open", and ATP synthase was drawn on the cell again)."""
    return {_stem(w.lower()) for w in re.findall(r"[A-Za-z][A-Za-z0-9+]*", text or "")
            if w.lower() not in COLOUR_WORDS | STYLE_WORDS | GENERIC_WORDS
            and (len(w) >= 3 or "+" in w or w.lower() not in SHORT_STOP)}


EVERYDAY_LOOK = re.compile(r"\b(everyday|analogy|aside)\b", re.I)


def look_for(prompt: str, look: str, aside: bool | None = None) -> str:
    """The film's look for one picture: its light and palette always, and the colours of a structure only when this
    picture shows that structure. Q14 remake (20 November 2026): the shared look named 'ATP synthase: violet CF1 head',
    and the image model drew ATP synthase on the cell picture, one scale too early, though its prompt said no proteins.
    The look of the everyday world (an "everyday workshop ...") goes only to an aside's picture (``aside`` True), never
    to the film's own world (``aside`` False)."""
    shown = _structure_words(prompt)
    kept = []
    for clause in (c.strip() for c in re.split(r";|\.(?:\s|$)", look or "")):
        if not clause:
            continue
        if aside is False and EVERYDAY_LOOK.search(clause):
            continue
        name = clause.split(":", 1)[0] if ":" in clause else ""
        if _structure_words(name):            # "ATP synthase: violet head, amber channel" (not "16:9")
            if _structure_words(name) & shown:
                kept.append(clause)
            continue
        keep, last = [], None
        for part in (f.strip() for f in clause.split(",") if f.strip()):
            first = (re.findall(r"[A-Za-z]+", part) or [""])[0].lower()
            if last is not None and first in COLOUR_WORDS:      # "silver central stalk ..." describes the structure before it
                ok = last
            else:
                ok = not _structure_words(part) or bool(_structure_words(part) & shown)
            if ok:
                keep.append(part)
            last = ok
        if keep:
            kept.append(", ".join(keep))
    return "; ".join(kept)


UNGLOSSY = re.compile(r"(?i)\b(matte|non-reflective|muted|controlled (satin )?sheen|satin sheen)\b ?")
# a picture in another look is not asked to be glossy as well, and a photo is a real photograph, never glossy (Navin, 23
# November 2026, on the two 11.6.3b films: the first film's "photorealistic hydroelectric dam" read better than the
# second's "photoreal glossy hydroelectric teaching model")
GLOSSY_WORDS = re.compile(r"(?i)\b(high-gloss|glossy|glassy|shiny)\b ?")
# an everyday photo shows the real thing where it is, at its real size: a dam, not a model of one
PHOTO_MODEL = re.compile(r"(?i)(?<!ball-and-stick )(?<!space-filling )(?<!3d )(?<!atomic )(?<!structural )(?<!scientific )"
                         r"(?<!everyday )(?<!mental )\b(models?|miniatures?|toys?|dioramas?|replicas?)\b")


# a crowd word that sits on a structure ("curved crowded membrane", "packed proteins", "dense stroma") is about the
# structure, not loose molecules: the asli look asks for exactly that, and r4a lost a round to "Retain curved crowded
# membrane and clear ion approach space below" (24 November 2026)
_ON_STRUCTURE = (r"(?!\s+([\w-]+\s+){0,2}(membranes?|stroma|proteins?|protein\s+complexes|complexes|lipids?|grana|"
                 r"surfaces?|textures?|thylakoids?|interiors?|cytoplasm|matrix|bilayers?|sheets?|stacks?)\b)")
_SWARM = rf"(population|populations|dense|densely|sparse|crowd|crowded|many|packed|swarm|swarms)\b{_ON_STRUCTURE}"
_LOOSE = r"(protons?|h\+|h⁺|ions?|electrons?|molecules?|particles?|tokens?)"
CROWD = re.compile(rf"(?i)\b{_LOOSE}(?=[^.;,]{{0,30}}\b{_SWARM})|\b{_SWARM}(?=[^.;,]{{0,30}}{_LOOSE}(?![a-z]))")


def crowd_problems(film: dict) -> list:
    """A picture draws no crowd of loose molecules or ions: BIE animates a few over it. The second 11.6.3b film's
    "visibly higher proton population space" became a lumen carpeted with H⁺ beads, and Navin found that film the more
    khichdi of the two (23 November 2026)."""
    out = []
    for number, shot in enumerate(film.get("shots") or [], 1):
        if drawn_elsewhere(shot):
            continue                          # a kept or earlier picture is already made and was chosen; its words stay
        prompt = (shot.get("visual") or {}).get("image_prompt") or ""
        found = CROWD.search(prompt)
        if found:
            out.append(f"{shot.get('id') or f'shot {number}'}: the image_prompt asks for a crowd of molecules or ions "
                       f"(\"...{prompt[max(0, found.start() - 20):found.end() + 30].strip()}...\"); the picture draws none, BIE "
                       "moves a few over it: write that the space is left clear")
    return out


OVERLAY_ASK = re.compile(r"(?i)\b(check-?lists?|(two|three|four|five|six)-item|list panels?|ui panels?|empty (bars|boxes|slots)|"
                         r"insets?|picture[- ]in[- ]picture)\b")


def overlay_problems(film: dict) -> list:
    """A picture leaves room for what BIE draws over it (a count, a checklist, labels) and never draws it itself: the
    second 11.6.3b film's "upper-center four-item checklist" came back as four empty bars painted into the picture, in
    both looks (look test, 23 November 2026)."""
    out = []
    for number, shot in enumerate(film.get("shots") or [], 1):
        if drawn_elsewhere(shot):
            continue                          # a kept or earlier picture is already made and was chosen; its words stay
        found = OVERLAY_ASK.search((shot.get("visual") or {}).get("image_prompt") or "")
        if found and re.match(r"(?i)insets?|picture", found.group(0)):
            # r4 of 11.6.3b (24 November 2026): two pictures carried a small picture of another place in a corner
            out.append(f"{shot.get('id') or f'shot {number}'}: the image_prompt asks for a {found.group(0)!r}; a picture shows "
                       "one place, with no small picture of another place in it (BIE shows the path of places in a corner)")
        elif found:
            out.append(f"{shot.get('id') or f'shot {number}'}: the image_prompt asks the picture for a {found.group(0)!r}; BIE "
                       "draws counts and lists over the picture, so write only that the space is left clear")
    return out


def _aatma_problems(film: dict) -> list:
    """The film measured against the films Navin passed (``aatma.aatma_problems``); nothing while the almaari is empty."""
    from . import aatma
    return aatma.aatma_problems(film)


def photo_problems(film: dict) -> list:
    """An everyday photo (an analogy's dam, a field, a kitchen) shows the real thing at its real size, never a teaching
    model or a toy of it (the second 11.6.3b film's turbine, 23 November 2026)."""
    out = []
    for number, shot in enumerate(film.get("shots") or [], 1):
        visual = shot.get("visual") or {}
        if visual.get("type") != "photo" or drawn_elsewhere(shot):
            continue
        found = PHOTO_MODEL.search(visual.get("image_prompt") or "")
        if found:
            out.append(f"{shot.get('id') or f'shot {number}'}: the photo asks for a {found.group(0)!r}; a photo shows the real "
                       "thing where it is, at its real size (a real dam and its turbine, not a model of them)")
    return out


def _where_in(point) -> str:
    x, y = float(point[0]), float(point[1])
    across = "left" if x < 34 else "right" if x > 66 else "centre"
    down = "upper" if y < 34 else "lower" if y > 66 else ""
    return f"{down} {across}".strip() if down or across != "centre" else "centre"


CARRIERS = re.compile(r"(?i)\b(channels?|pores?|pumps?|cf ?[0₀]|transmembrane|proteins?|complex(es)?|atp synthase|"
                      r"cytochromes?|photosystems?|ps ?ii?\b|carriers?|transporters?|ring|stalk|gates?)\b")


def route_clause(shot: dict) -> str:
    """The passages the shot's moving things go through a structure by, for its picture: each drawn as a real channel,
    open from entrance to exit (Navin, 24 November 2026, on r2 of 11.6.3b: "flow hone ke raaste ka structure sa bankar
    jaise glossy wale mein H+ ke liye bnaya hai"; 7-h11's picture had drawn the H+ channel through the membrane, and the H+
    visibly went through it). Only a route that passes a carrier (a channel, pump, protein or complex pinned near its
    middle) gets a passage: on r3 (24 November 2026) routes through the open stroma and lumen were drawn as invented tubes
    and ribbons between the proteins, which no cell has. Written by code from the film's own moves; "" when none."""
    visual = shot.get("visual") or {}
    if visual.get("type") != "cutaway":
        return ""
    marks = [(p.get("name") or p.get("label") or "", p.get("x"), p.get("y")) for p in visual.get("parts") or []
             if isinstance(p, dict) and p.get("x") is not None]
    marks += [(p.get("label") or "", p.get("x"), p.get("y")) for s in shot.get("sentences") or [] for p in s.get("pins") or []
              if isinstance(p, dict) and p.get("x") is not None]
    marks = [m for m in marks if CARRIERS.search(m[0] or "")]
    routes, seen = [], set()
    for sentence in shot.get("sentences") or []:
        for move in sentence.get("moves") or []:
            points = [p for p in move.get("points") or [] if _point(p)]
            what = str(move.get("label") or move.get("what") or "").strip()
            if len(points) < 2 or not what:
                continue
            middle = points[len(points) // 2]
            near = [(math.hypot(float(x) - middle[0], float(y) - middle[1]), name) for name, x, y in marks
                    if name and not _spoken_words(name) <= _spoken_words(what)]     # not the mover's own name
            if not near or min(near)[0] >= 14:
                continue
            through = min(near)[1]
            key = _plain(through).lower()                # one passage per structure (H⁺, "proton", "proton flow")
            if key in seen:
                continue
            seen.add(key)
            routes.append(f"the channel through the {through} that {what} pass through, from the {_where_in(points[0])} "
                          f"to the {_where_in(points[-1])}")
    if not routes:
        return ""
    return (" Draw each passage a moving thing takes through a structure as a real open channel in that structure, from its "
            "entrance to its exit and in clear view, empty of the travellers (BIE moves them over the picture): "
            + "; ".join(routes[:3]) + ". Things that move through open fluid (the stroma, the lumen) need no passage: draw "
            "no tube, pipe or ribbon between the structures.")


def step_prompt(shot: dict, look: str, style, k: int) -> str:
    """The prompt of a big change of shape's state k (rule E2): the shot's own picture, only its subject in that state."""
    states = (shot.get("visual") or {}).get("steps") or []
    return (image_prompt(shot, look, style) + f" THE SAME PICTURE, same framing, light, colours and background, with only "
            f"one change: the subject is now in this state: {states[k]} (state {k + 1} of {len(states)}, after "
            f"{states[k - 1] if k else 'none'}).")


def image_prompt(shot: dict, look: str = "", style: str | None = None) -> str:
    """The shot's picture prompt; ``look`` (the film's shared art direction) keeps every picture in one world, with a
    structure's colours only on the pictures that show it (look_for); ``style`` is how a cutaway is rendered
    (CUTAWAY_STYLES, or "mixed"; FILM_STYLE when not given)."""
    visual = shot.get("visual") or {}
    style = style or FILM_STYLE
    if style == "mixed":
        style = style_for(shot)
    elif style == "asli_mixed":
        style = "close_up" if close_view(shot) else "asli"
    suffix = CUTAWAY_STYLES.get(style, CUTAWAY_SUFFIX) if visual.get("type") == "cutaway" else IMAGE_SUFFIX
    prompt = visual.get("image_prompt", "").strip()
    shared = look_for(prompt, look, aside=bool(shot.get("aside")))
    if visual.get("type") == "photo" or style != "glossy":   # a photo, or a cutaway in another look, is never glossy
        prompt, shared = (GLOSSY_WORDS.sub("", text) for text in (prompt, shared))
    elif style == "glossy":                  # a glossy picture is not asked to be matte as well (Navin, 23 November 2026)
        prompt, shared = (UNGLOSSY.sub("", text) for text in (prompt, shared))
    shared = f" Same look as the other pictures of this film: {shared.rstrip('.').strip(' ,;')}." if shared.strip(" ,;.") else ""
    moving = acted_parts(shot)
    if moving:                               # parts BIE cuts out and moves are solid (routeS, 23 November 2026)
        suffix = SOLID_PARTS.format(parts="; ".join(f"{p.get('name')} ({p.get('looks')})" for p in moving)) + suffix
    return prompt + shared + route_clause(shot) + suffix


# only a living thing moves by itself, and a film says it is about one: a list of subjects that do not live left a graph waving
# whenever the subject's name did not reach the player (2.2d and 2.2f built again here, 27 December 2026; Navin, 20:36: "kayi
# jagah screen biology wale thylakoid membrane ki tarah lehrati hai")
LIVING = re.compile(r"(?i)biolog|jeev|botan|zoolog|anatom|physiolog|life scien|tissue|\bcells?\b|photosynth|respirat|reproduc")


def player_data(film: dict, *, images: dict, audio: dict, chapter: str, question: dict, tint: str = "#2c6e87",
                parts: dict | None = None, english: dict | None = None, steps: dict | None = None,
                sounds: dict | None = None, depths: dict | None = None, tweens: dict | None = None,
                clips: dict | None = None, voices: dict | None = None, formulas: dict | None = None,
                stages: dict | None = None) -> dict:
    """The JSON the film player reads: shots with their visual (image data URI or SVG) and timed sentences. A voiced
    sentence carries ``after``, the silence before the next one (``studio_voice.gaps``: the teacher study's pauses).
    ``parts`` ({shot id: [{id, img, box, centre}]}) are the parts cut from that shot's picture; the sentences' acts move
    them, and an act on a part that was not cut is left out. ``english`` ({(shot id, k): line}) is the English of each
    line from BIE's autodub, shown under the film while the voice stays Hinglish (Navin, 29 November 2026: "neeche jo
    subtitles likhe aa rahe hai wo english mein ho")."""
    take_molecules(film)
    from . import ghatna_film, patri
    from .studio_voice import gaps
    shots, lines, kahani = [], [], {}
    steps = steps or {}         # E2: {shot id: [picture data URI per state]}, the first the shot's own picture
    for shot in film.get("shots") or []:
        dive = shot.get("dive") or {}
        for k, sentence in enumerate(shot.get("sentences") or []):
            clip = audio.get((shot.get("id"), k)) or {}
            lines.append({"text": sentence.get("voice") or sentence.get("roman") or "", "dur": clip.get("dur") or 0,
                          "shot_start": k == 0 and bool(lines), "dive": dive.get("x", -1) != -1})
    after = iter(gaps(lines))
    path = None
    line_n = 0
    for shot in film.get("shots") or []:
        visual = shot.get("visual") or {}
        # the path of places the camera has gone inside (Thylakoid › ATP synthase › CF₁): a dive adds its place, a cut
        # starts again, an analogy's own picture has none (Navin, 24 November 2026: "taaki pata lage ki hum is cheej ke
        # molecular level par jaa rahe hai")
        place = str(shot.get("place") or "").strip()
        diving = (shot.get("dive") or {}).get("x", -1) != -1
        name = jagah_ka_naam(place)
        path = None if (shot.get("aside") or not place) else (path + [name] if diving and path else [name])
        layers = [dict(p) for p in (parts or {}).get(shot.get("id")) or [] if p.get("img") and p.get("box")]
        cut = {p.get("id") for p in layers}
        names = {p.get("id"): p.get("name") or "" for p in visual.get("parts") or [] if isinstance(p, dict)}
        seen_as = {p.get("id"): str(p.get("seen") or "") for p in visual.get("parts") or [] if isinstance(p, dict)}
        whole = {p.get("id"): str(p.get("whole_from") or "") for p in visual.get("parts") or [] if isinstance(p, dict)}
        hidden = {p.get("id") for p in visual.get("parts") or [] if isinstance(p, dict) and p.get("hide")}
        cuts = {layer.get("id"): layer for layer in layers}
        for layer in layers:                 # a half-hidden part takes the pixels of the same thing cut whole (the dream film)
            src = cuts.get(whole.get(layer.get("id")))
            if src and src is not layer:
                layer.update(whole_layer(layer, src))
        layers.sort(key=lambda layer: not whole.get(layer.get("id")))   # ... and lies under the parts that hide it
        maps = list((depths or {}).get(shot.get("id")) or [])   # 2.5D: a depth map per frame (tools/film_depth.py)
        for layer in layers:
            z = depth_at(maps[min(int(layer.get("state") or 0), len(maps) - 1)] if maps else "", layer)
            if z is not None:
                layer["z"] = z
        for layer in layers:                 # a part is named on screen as the voice names it (Navin, 24 November 2026)
            layer["name"] = names.get(layer.get("id"), "")
            if layer.get("id") in hidden:       # painted, but a thing of code stands for it (bie/brain/vastu.py)
                layer["hide"] = True
            if seen_as.get(layer.get("id")):  # a round part seen face-on (a ball, a wheel) rolls when it moves
                layer["seen"] = seen_as[layer.get("id")]
        sentences = []
        camera = steady_camera(shot.get("sentences") or [])
        state = 0                            # E2: the picture's state as the shot goes on (its line's to_step)
        part_states = {p.get("id"): int(p.get("state") or 0) for p in visual.get("parts") or [] if isinstance(p, dict)}
        for k, sentence in enumerate(shot.get("sentences") or []):
            clip = audio.get((shot.get("id"), k)) or {}
            text = samay.Bola.of(sentence.get("roman", ""), sentence.get("voice") or "")      # it knows when its voice says a word
            said = word_times(sentence, text, clip.get("dur") or max(2.5, 0.075 * len(text)))
            sentences.append({"text": text, "audio": clip.get("uri", ""),
                              "dur": clip.get("dur") or max(2.5, 0.075 * len(text)),
                              "pins": said["pins"],
                              "arrows": said["arrows"],
                              "effects": effect_times(sentence.get("effects") or [], text,
                                                      clip.get("dur") or max(2.5, 0.075 * len(text))),
                              "focus": sentence.get("focus") or [], "zoom": camera[k],
                              "moves": woken(in_time(held(said["moves"], clip.get("dur") or max(2.5, 0.075 * len(text))),
                                                     clip.get("dur") or max(2.5, 0.075 * len(text)))),
                              "grows": sentence.get("grows") or [],
                              "fuses": sentence.get("fuses") or [],
                              "bhaav": sentence.get("bhaav") or [],      # a thing's feeling at a turn (part 6, step 3)
                              "reacts": timed(sentence.get("reacts") or [], text, clip.get("dur") or max(2.5, 0.075 * len(text))),
                              "cycles": sentence.get("cycles") or [],
                              "step": _int(sentence.get("step")), "count": sentence.get("count") or {},
                              "real_time": str(sentence.get("real_time") or ""),
                              "to_step": sentence["to_step"] if isinstance(sentence.get("to_step"), int)
                              and steps.get(shot.get("id")) else -1,
                              "acts": act_times([{"part": a.get("part"), "do": a.get("do"), "toward": a.get("toward") or [],
                                                  "turns": a.get("turns") or 0, "rider": a.get("rider") or "",
                                                  **({"with": a["with_part"]} if a.get("with_part") in cut else {}),
                                                  **({"follow": True} if a.get("follow") else {}),
                                                  **({"on": a["on"]} if a.get("on") else {}),      # the word on which it acts, where the form says one
                                                  **({"road": a["road"]} if a.get("road") else {}),      # the way it goes on: a rail, a slope
                                                  **({"named": False} if a.get("named") is False else {})}
                                                 for a in sentence.get("acts") or [] if a.get("part") in cut],
                                                names, text, clip.get("dur") or max(2.5, 0.075 * len(text)))})
            seconds = sentences[-1]["dur"]
            line_n += 1
            chain = (film.get("kadi") or {}).get(str(line_n)) or (film.get("kadi") or {}).get(line_n)
            if isinstance(chain, dict) and chain.get("kyun"):    # the line's why-how chain, for a tap (register 2.11): what the
                sentences[-1]["kadi"] = {f: chain.get(f) for f in ("kya", "kisne", "kahan_se", "kahan_gaya", "kyun")}   # voice does not say
            if sentence.get("hush"):                 # the shot's running flow pauses on this line (job k7, chhaya_film)
                sentences[-1]["hush"] = True
            if sentence.get("likhi"):                # the fixed form on a painting: what an earlier line named there is named no more
                sentences[-1]["likhi"] = True
            shrink = sentence.get("shrink") or {}
            if shrink and 0.2 <= float(shrink.get("scale") or 0) < 1:   # the picture goes small to a corner (job k7, L15)
                sentences[-1]["shrink"] = {"x": float(shrink["x"]), "y": float(shrink["y"]), "scale": float(shrink["scale"])}
            for field in ("words", "sketch", "unsketch", "sounds", "voices", "badlo", "ungli", "dher", "jeev", "lau", "raftaar", "hote", "jal"):   # jeev: a living thing that moves as in life; dher: so many of a thing in a place; badlo: a thing's card changes;
                #                                                                       ungli: what stands there lights as it is said
                if sentence.get(field):
                    sentences[-1][field] = on_times(sentence[field], text, seconds)
            if sentences[-1].get("badlo"):
                sentences[-1]["badlo"] = in_the_line(sentences[-1]["badlo"], seconds, text, [
                    x["at"] for field in ("words", "sketch", "ungli") for x in sentences[-1].get(field) or []])
                sentences[-1]["sketch"] = after_the_change(sentences[-1].get("sketch") or [], sentences[-1]["badlo"], seconds)
            for field in ("badle", "milao", "socho"):   # a change atom by atom, two molecules side by side, the
                if sentence.get(field):                 # learner's turn (chhaya_film.atom_by_atom, socho_lagao)
                    sentences[-1][field] = sentence[field]
            if sentence.get("manch"):                   # the world steps back behind the molecules
                sentences[-1]["manch"] = True
            if sentences[-1].get("voices"):          # a person in the story says a word aloud, in their own voice
                sentences[-1]["voices"] = [dict(v, audio=(voices or {}).get((shot.get("id"), k, i), {}).get("uri", ""),
                                                dur=float((voices or {}).get((shot.get("id"), k, i), {}).get("dur") or 1.0))
                                           for i, v in enumerate(sentences[-1]["voices"])]
                sentences[-1]["voices"] = [v for v in sentences[-1]["voices"] if v["audio"]]
                if not sentences[-1]["voices"]:
                    del sentences[-1]["voices"]
            made = (clips or {}).get((shot.get("id"), k))           # a 3D clip of this line (tools/film_3d.py)
            if made and made.get("frames"):
                sentences[-1]["clip"] = {"frames": list(made["frames"]), "fps": made.get("fps", 12),
                                         "overlay": bool(made.get("overlay")), "at": made.get("at", 0),
                                         **({"order": [int(i) for i in made["order"]]} if made.get("order") else {})}
            board = sentence.get("board") or {}
            if board.get("add") or str(board.get("lit") or "").strip() or board.get("drop"):
                sentences[-1]["board"] = {"add": [str(q) for q in board.get("add") or [] if str(q).strip()],
                                          "lit": str(board.get("lit") or ""),
                                          **({"drop": [str(q) for q in board["drop"] if str(q).strip()]} if board.get("drop") else {})}
            block = sentence.get("block") or {}
            if block.get("name"):       # a toolbox block through the bridge, from its word (bie/brain/film_bridge.py)
                at = said_at([block["on"]], text, sentences[-1]["dur"]) if block.get("on") else None
                sentences[-1]["block"] = {"name": str(block["name"]), "data": block.get("data") or {},
                                          "box": [float(v) for v in block.get("box") or [8, 8, 92, 72]], "at": at or 0}
            if sentences[-1]["to_step"] >= 0:
                sentences[-1]["step_at"] = step_times(list(visual.get("steps") or []), state, sentences[-1]["to_step"],
                                                      text, sentences[-1]["dur"])
                sentences[-1]["acts"] = framed_acts(sentences[-1]["acts"], part_states, sentences[-1]["step_at"], state,
                                                    sentences[-1]["to_step"])
                state = sentences[-1]["to_step"]
            if text.rstrip().endswith("?"):  # the question is on the screen while it is asked (Navin, 24 November 2026)
                ask = dict({"q": ask_card(text)}, **(question_subject(text, shot, layers) or {}))
                if ask.get("x") is not None and any(
                        x.get("kind") in ("text", "formula") and x.get("points") and abs(x["points"][0][1] - (ask["y"] - 8)) < 7
                        and abs(x["points"][0][0] - ask["x"]) < 4 + 0.6 * len(str(x.get("text") or ""))
                        for x in sentences[-1].get("sketch") or []):
                    ask["mark"] = False      # the line's own words stand there: no "?" over them (job ph20-a, L17)
                sentences[-1]["ask"] = ask
            sentences[-1]["track"] = camera_track(sentences[-1], layers,
                                                  last=k == len(shot.get("sentences") or []) - 1,
                                                  question=text.rstrip().endswith("?"))
            if sentence.get("badle") or sentence.get("milao"):   # the whole molecule stays in sight while it changes
                sentences[-1]["track"] = []
            if sentence.get("names"):            # the picture's things the voice names: the camera fills a pause with them (in a line of the fixed form too, since 1 January 2027: 11.10.4 b stood still for 3.5 s and more on six of its 41 lines, each waiting for one word)
                sentences[-1]["named"] = on_times(sentence["names"], text, seconds)
                sentences[-1]["track"] = sorted(sentences[-1]["track"] + quiet_turns(sentences[-1], sentences[-1]["named"]),
                                                key=lambda c: c["at"])
            if shot.get("whole"):                # a world of things on a plain ground: no lean, no light, all of it seen
                sentences[-1]["track"] = []
            gap = next(after, 0.0)
            if sentence.get("badle"):        # the change finishes on screen before the next line begins (a learner
                gap = max(gap, 1.6)          # watching a molecule change needs it whole: 12.6c's lines are 4 s)
            if clip.get("uri"):
                sentences[-1]["after"] = gap
            english_line = (english or {}).get((shot.get("id"), k))
            if english_line:
                sentences[-1]["en"] = english_line
        dive = shot.get("dive") or {}
        saath_padho.lagao(sentences, shot.get("vastu") or [])      # a board's line is read with the voice: the sign that is said now is lit, and what it stands in the place of
        shots.append({"id": shot.get("id"), "title": shot.get("title"), "key": shot.get("key"),
                      "light": lightness(images.get(shot.get("id"), "")),
                      "type": visual.get("type"), "img": images.get(shot.get("id"), ""),
                      "dive": dive if dive.get("x", -1) != -1 else None,
                      "place": place, "path": list(path) if path else None,
                      # the living world moves by itself: a membrane ripples, its proteins sway (Navin, 24 November 2026:
                      # "thoda hilti lage na jaise ek living organism ke andar cells wagarh aise hilti hai")
                      "alive": visual.get("type") == "cutaway" and not shot.get("aside") and not shot.get("abstract")
                      and bool(LIVING.search(str((question or {}).get("course") or ""))),   # a dam's cutaway in an analogy
                      # is not a living thing (Claude's dream film, 2 December 2026), nor a road or a graph in Physics (jobs
                      # ph19b and ph19c, 2.2: the number line wobbled and the x-t graph's grid was drawn bent), nor a scale
                      # or a table in Biology
                      "svg": visual.get("svg", "") if visual.get("type") == "diagram" else "", "sentences": sentences,
                      "parts": layers,
                      "steps": list(steps.get(shot.get("id")) or []),
                      # N6 and N5 (29 November 2026): two things side by side, and the book's figure in a panel
                      "split": dict(shot.get("split") or {}) if (shot.get("split") or {}).get("left") else None,
                      # what the camera keeps of the picture (chhaya_film from the picture's map; 10 December 2026)
                      **({"frame": shot["frame"]} if shot.get("frame") else {}),
                      "table": list(shot.get("table") or []),
                      "figure": inset_of(shot, images),
                      **({"aside": True} if shot.get("aside") else {}),   # the board of open questions hides on a story
                      # the photo-look manch, drawn live by the player from its gati pieces (bie/brain/manch.py)
                      **({"stage": stages[shot.get("id")]} if (stages or {}).get(shot.get("id")) else {}),
                      # the things code draws on this picture, as they stand when the shot opens (bie/brain/vastu.py)
                      **({"vastu": shot["vastu"]} if shot.get("vastu") else {}),
                      **({"kona": shot["kona"]} if shot.get("kona") else {}),      # gauges and hundreds in a corner of the screen, over a painted picture (bie/brain/tasveer_karo.py)
                      # a chain's world: the diary of its game, bent to this voice (bie/brain/ghatna_film.py)
                      **({"ghatna": ghatna_film.for_player(shot["ghatna"], sentences, kahani, images.get(shot.get("id")) or None)} if shot.get("ghatna") else {}),
                      # a thing that runs on a way of the picture by the law of energy (bie/brain/patri.py)
                      **({"patri": patri.for_player(shot["patri"], sentences)} if shot.get("patri") else {}),
                      **({"whole": True} if shot.get("whole") else {}),
                      **({"depth": maps} if maps and visual.get("type") == "photo" else {}),
                      **({"tweens": [list(t) for t in (tweens or {}).get(shot.get("id"))]}
                         if (tweens or {}).get(shot.get("id")) else {}),
                      **entering(shot)})
    data = finish_for_player({"title": film.get("title") or question.get("question"), "question": question.get("question"),
                              "qid": question.get("id"), "chapter": chapter, "tint": tint, "shots": shots,
                              "kit": kit_for(shots), **({"sound": sounds} if sounds else {})})
    used = [x["card"] for shot in shots for x in [*(shot.get("vastu") or []), *(shot.get("kona") or [])]]
    if used:
        from . import vastu
        data["vastu"] = vastu.cards_of(used)
    living = [s["ghatna"]["g"] for s in shots if s.get("ghatna") and s["ghatna"]["g"]["duniya"] == "jeeti"]
    if living:                                          # what a world of carts and shops is drawn with is BIE's own
        from . import jeeti
        data["ghatna_saaman"] = jeeti.saaman(living)
    unseen = [s["ghatna"]["g"] for s in shots if s.get("ghatna") and s["ghatna"]["g"]["duniya"] in ("sukshm", "anu", "khep", "ganana")]
    if unseen:                                          # and what is too small to be seen is drawn as the molecule it is
        from . import ghatna_khel
        data["ghatna_kit"] = ghatna_khel.anu(unseen)
    return with_cupboard(data, formulas)


def with_cupboard(data: dict, formulas: dict | None = None) -> dict:
    """The film cupboard's part of the player data (bie/brain/film_almaari.py): every colour as the player draws it
    (the six old names kept for moving things and beads, anything else as #rrggbb), and the icons and formulas this
    film uses, nothing more."""
    from . import film_almaari
    for shot in data.get("shots") or []:
        for sentence in shot.get("sentences") or []:
            for m in sentence.get("moves") or []:
                if m.get("colour"):
                    m["colour"] = film_almaari.for_player(m["colour"])
            for key in ("groups", "then"):
                for g in (sentence.get("count") or {}).get(key) or []:
                    if g.get("colour"):
                        g["colour"] = film_almaari.for_player(g["colour"])
            for item in (sentence.get("words") or []) + (sentence.get("sketch") or []):
                if item.get("colour"):
                    item["colour"] = film_almaari.for_player(item["colour"], keep_legacy=False)
                if item.get("kind") == "icon":            # "sahi", "ghadi": the icon's own name
                    item["icon"] = film_almaari.icon_name(item.get("icon")) or item.get("icon")
    part = film_almaari.player_part(data, formulas)
    if part:
        data["almaari"] = part
    return data


def depth_at(uri: str, layer: dict) -> float | None:
    """The depth (0 far, 1 near) of a depth map's data URI at a part's centre, for the 2.5D camera; None without one."""
    if not uri or not str(uri).startswith("data:image"):
        return None
    try:
        import base64
        import io
        from PIL import Image
        image = Image.open(io.BytesIO(base64.b64decode(uri.split(",", 1)[1]))).convert("L")
        c = layer.get("centre") or [(layer["box"][0] + layer["box"][2]) / 2, (layer["box"][1] + layer["box"][3]) / 2]
        x = min(image.width - 1, max(0, round(c[0] / 100 * image.width)))
        y = min(image.height - 1, max(0, round(c[1] / 100 * image.height)))
        return round(image.getpixel((x, y)) / 255, 3)
    except Exception:
        return None


def whole_layer(layer: dict, src: dict) -> dict:
    """The pixels of ``src`` (the same thing cut whole in another frame) in ``layer``'s place: centred where the
    half-hidden part is, as wide as it, as tall as the whole cut's shape makes it (a 16:9 picture)."""
    b, s = layer["box"], src["box"]
    sw, sh = max(1e-6, (s[2] - s[0]) * 16), max(1e-6, (s[3] - s[1]) * 9)
    w = b[2] - b[0]
    h = w * 16 / 9 / (sw / sh)
    cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
    return {"img": src["img"], "box": [round(cx - w / 2, 3), round(cy - h / 2, 3), round(cx + w / 2, 3), round(cy + h / 2, 3)],
            "centre": [round(cx, 3), round(cy, 3)]}


def joined(parts: list, *, qid: str, question: str, title: str = "") -> dict:
    """One heading's whole film from the player data of its parts, in order (Navin, 26 November 2026: "har heading ki ek
    poori film"): the parts are written one by one (at most studio_script.FILM_LINES lines each, so every line is kept),
    then played as one film, every shot id made unique with its part's id."""
    shots = []
    for data in parts:
        for shot in data.get("shots") or []:
            shots.append(dict(shot, id=f"{data.get('qid') or 'part'}-{shot.get('id')}"))
    first = parts[0] if parts else {}
    return {"title": title or question, "question": question, "qid": qid, "chapter": first.get("chapter", ""),
            "tint": first.get("tint", "#2c6e87"), "shots": shots, "kit": kit_for(shots),
            "parts": [data.get("qid") for data in parts]}


def lightness(uri: str) -> float | None:
    """How light a picture is, 0 (black) to 1 (white), from its data URI; None when it cannot be read. The spotlight dims
    the rest of a close-up; on r3's cream, matte pictures (24 November 2026) its dark edge turned the background a muddy
    grey, so a light picture is dimmed gently."""
    if not uri or not str(uri).startswith("data:image"):
        return None
    try:
        import base64
        import io
        from PIL import Image, ImageStat
        image = Image.open(io.BytesIO(base64.b64decode(uri.split(",", 1)[1]))).convert("L")
        image.thumbnail((64, 64))
        return round(ImageStat.Stat(image).mean[0] / 255, 2)
    except Exception:
        return None


def effect_times(effects: list, roman: str, seconds: float) -> list:
    """An effect with a word (``on``) starts on it and lasts to the line's end: ``delay`` and ``ms`` for the player (a
    level rising on "chadh gaya", not in the line's first seconds). One without a word starts with its line."""
    low, out = (roman or "").lower(), []
    for e in effects:
        e = dict(e)
        word = str(e.pop("on", "") or "").lower()
        at = low.find(word) if word else -1
        if at >= 0 and low:
            delay = max(0.0, min(at / len(low) * seconds - 0.2, seconds - 2.8))
            e["delay"] = round(delay, 2)
            e["ms"] = int(round(max(2500.0, (seconds - delay - 0.3) * 1000)))
        out.append(e)
    return out


def timed(reacts: list, roman: str, seconds: float) -> list:
    """Each meeting's start, so its flash (at 45% of the meeting) comes when the line names its product, after the
    inputs are named (Navin, 21 November 2026: molecules meeting "achhe coordination ke saath"). ``delay`` is seconds
    after the sentence starts; without a product word the player keeps its own order."""
    # subscripts as plain digits on both sides (one character for one, so places in the line stay the same): job cf3r,
    # a product named O2 was never put on the word "O₂"
    low, out = _plain(roman or "").lower(), []
    after = 0                                     # a chain's second meeting comes after its first one's product word
    for r in reacts:
        r = dict(r)
        on, late, kab = str(r.pop("on", "") or ""), float(r.pop("baad", 0) or 0), str(r.pop("kab", "") or "")
        if on:                                    # the form gives its own word, and how long what goes in takes to be there (bie/brain/tasveer_karo.py)
            r["delay"] = round(max(0.1, min(max(said_on(on, roman, seconds) or 0.0, late), seconds - 0.6 * float(r.get("ms") or 4000) / 1000)), 2)
            out.append(r)
            continue
        names = lambda xs: [_plain(str((KIT["molecules"].get(str(x.get("what"))) or {}).get("name") or x.get("what")
                                       or "")).lower() for x in xs]
        ins = [low.rfind(n) for n in names(r.get("inputs") or []) if n and low.rfind(n) >= 0]
        start = max(ins + [after])
        words = names(r.get("outputs") or []) + [w.lower() for o in r.get("outputs") or []
                                                for w in MOVER_WORDS.get(str(o.get("what")), []) + telling_words(o.get("what"))]
        # the product's word comes after the inputs' words, not on one of them ("oxygen" names the O atoms going in, so
        # the O2 coming out waits for "O₂")
        found = [m.start() for n in words if n and len(n) > 1
                 for m in re.finditer(re.escape(n) + r"(?! synthase)", low) if m.start() > start or (not ins and m.start() >= start)]
        firsts = [low.find(n) for n in names(r.get("inputs") or []) if n and low.find(n) >= 0]
        if not found and firsts and max(firsts + [after]) < start:
            # an input said again after the product ("PQ ne H⁺ uthaye, aur NADPH banne mein bhi H⁺ kharch hue"): the
            # product's word after the inputs' first saying (job b2, L16: the meeting ran at the line's start, before
            # the H⁺ PQ picked up)
            found = [m.start() for n in words if n and len(n) > 1
                     for m in re.finditer(re.escape(n) + r"(?! synthase)", low) if m.start() > max(firsts + [after])]
        if found and low:
            ms = max(1500, min(9000, float(r.get("ms") or 4000)))
            at = min(found) / len(low) * seconds
            r["delay"] = round(max(0.3, min(at - 0.45 * ms / 1000, seconds - 0.6 * ms / 1000)), 2)
            after = min(found) + 1 if chained(reacts) else after
        elif kab and (said := said_on(kab, roman, seconds)) is not None:      # what comes out is not named: the form's own word (11.10.4 b, line 34: it ran while the picture was still coming)
            r["delay"] = round(max(0.1, min(said - 0.1, seconds - 0.6 * float(r.get("ms") or 4000) / 1000)), 2)
        out.append(r)
    return out


# the closest the camera goes inside a picture: Navin, 24 November 2026, 19:21, on r4: "jiski baat ho rahi sirf use dikhane
# ke chakkar mein bahut kuchh screen ka hissa chhup jata hai, isme sudhar karo"; the camera leans in, the light points (a
# dive into the next place is apart from this: it goes inside)
CAM_MAX = 1.3
# the camera's turn on a road or a process told step by step (Navin, 29 November 2026, rule F1 and the director's table:
# "halka sa zoom just like adjusting camera angle"; demo f1d "paas hai halka zoom aur roshni wali"); going closer is for one
# part's inner working, through a close-up picture (a dive), never a closer zoom of the same picture
SOFT = 1.1
# Navin, 1 December 2026, after job p4 ("roshni zoom ke latest niyam bhi hata do jo tab chal rahe the unhe hi chalne do"):
# the light and camera rules of 29 November (F1's light on each named place, the 1.1x turn, the director's table, F2's
# slight turn) are switched off and the camera of 24 November runs again: it leans in up to CAM_MAX on what acts,
# travels or meets, and the player's light sits gently on the camera's point. The code stays for a later choice.
CAMERA_RULES_29NOV = False
CAM_TURN = SOFT if CAMERA_RULES_29NOV else CAM_MAX

def cam_turn() -> float:
    """How far the camera leans outside a dive, read when it is used (the switch above can be turned in a test)."""
    return SOFT if CAMERA_RULES_29NOV else CAM_MAX


def _zoom(z: dict) -> tuple:
    z = z or {}
    return (50.0 if z.get("x") is None else float(z["x"]), 50.0 if z.get("y") is None else float(z["y"]),
            max(1.0, min(cam_turn(), float(z.get("scale") or 1))))


SCALE_STEP = round((SOFT - 1) / 2, 4) if CAMERA_RULES_29NOV else 0.15   # the least change of zoom that is a camera move


def steady_camera(sentences: list) -> list:
    """Each sentence's camera (zoom), held still unless the line brings something new to look at. Navin, 23 November
    2026, on the two 11.6.3b films: the first, whose camera moved on 22 of 39 lines and stayed on a step while it was
    told, explained the mechanism better than the second (28 of 39). A question keeps the camera still; a line with nothing new (no pin, move, meeting, act, step or lit part) keeps the camera of the line before; a
    change smaller than 5% of the frame or SCALE_STEP of zoom is no change (0.15 when the camera went to 1.3x; half the
    1.1x turn since rule F1 of 29 November 2026)."""
    out, last = [], (50.0, 50.0, 1.0)
    for sentence in sentences:
        want = _zoom(sentence.get("zoom"))
        # a line that draws something new (a lens searching, a thought, a big word) brings something to look at too
        new = any(sentence.get(k) for k in ("pins", "moves", "reacts", "acts", "focus", "cycles", "fuses", "sketch",
                                             "words", "badlo")) or sentence.get("step")
        question = (sentence.get("roman") or "").rstrip().endswith("?")
        small = abs(want[2] - last[2]) < SCALE_STEP - 1e-9 and (want[2] <= 1.0 or math.hypot(want[0] - last[0], want[1] - last[1]) < 5)
        keep = last if (question or not new or small) else want
        out.append({"x": keep[0], "y": keep[1], "scale": keep[2]})
        last = keep
    return out


# how close the camera goes to what the voice names now, to a thing that travels, a meeting and what a question asks
# about: 24 November's values, or 29 November's 1.1x turn while CAMERA_RULES_29NOV is on
TRACK_MIN = 1.05 if CAMERA_RULES_29NOV else 1.12
TRACK_MAX = SOFT if CAMERA_RULES_29NOV else CAM_MAX
FOLLOW_SCALE = SOFT if CAMERA_RULES_29NOV else 1.2
REACT_SCALE = SOFT if CAMERA_RULES_29NOV else 1.25
ASK_SCALE = SOFT if CAMERA_RULES_29NOV else 1.2


def bada_akshar(text: str) -> str:
    """A sentence with its first letter large, but never the letter of a quantity: "a minus kyon hai?" asks of the acceleration, and "A minus kyon hai?" of the point A (2.4 g line 14, whose picture has an A)."""
    return text if re.match(r"[a-zα-ωΔ](?![A-Za-z'’])", text or "") else (text or "")[:1].upper() + (text or "")[1:]


def ask_card(roman: str) -> str:
    """A question as the screen shows it: the words after its opener ("Ab sawaal uthta hai ki CF₁ ki shape kaise badalti
    hai?" shows "CF₁ ki shape kaise badalti hai?")."""
    text = " ".join((roman or "").split())
    found = re.match(r"^(.{0,90}?)(?:\bki\b|:)\s+(.+\?)$", text)
    if found and ASKING.search(found.group(1)):
        text = found.group(2)
    return bada_akshar(text)


def _named_at(name: str, low: str):
    """Where in a plain, lower-case line ``name`` is first said, or None."""
    best = None
    for token in re.findall(r"[a-z0-9+\-]+", _plain(str(name or "")).lower()):
        if (len(token) < 3 and not re.search(r"[0-9+]", token)) or token in SHORT_STOP or token in STOP:
            continue
        stem = token[:5] if len(token) > 5 and token.isalpha() else token
        found = re.search((r"(?<![a-z0-9])" + re.escape(stem)) if stem[0].isalnum() else re.escape(stem), low)
        if found and (best is None or found.start() < best):
            best = found.start()
    return best


def question_subject(roman: str, shot: dict, layers: list) -> dict | None:
    """The point of the picture a question asks about, for the camera, the light and the "?" mark: the first part or pinned
    structure it names, or, when it names none, the first travelling thing it names (the middle of its way). None when it
    names nothing on the picture."""
    low = _plain(roman or "").lower()
    found = []
    for layer in layers:
        box = layer.get("box")
        at = _named_at(layer.get("name") or "", low)
        if box and at is not None:
            size = max(box[2] - box[0], (box[3] - box[1]) * 0.5625, 1.0)
            found.append((0, at, (box[0] + box[2]) / 2, (box[1] + box[3]) / 2,
                          max(1.0 if CAMERA_RULES_29NOV else 1.1, min(ASK_SCALE, 40 / size))))
    for sentence in shot.get("sentences") or []:
        for pin in sentence.get("pins") or []:
            at = _named_at(pin.get("label") or "", low) if isinstance(pin, dict) and not figure_name_pin(pin) \
                and not pin.get("card") else None
            if at is not None and _point([pin.get("x"), pin.get("y")]):
                found.append((0, at, float(pin["x"]), float(pin["y"]), ASK_SCALE))
        for move in sentence.get("moves") or []:
            points = [p for p in move.get("points") or [] if _point(p)]
            at = _named_at(move.get("label") or move.get("what") or "", low)
            if points and at is not None:
                middle = points[len(points) // 2]
                found.append((1, at, float(middle[0]), float(middle[1]), 1.15))
    if not found:
        return None
    _, _, x, y, scale = min(found, key=lambda f: (f[0], f[1]))
    return {"x": round(x, 1), "y": round(y, 1), "scale": round(scale, 2)}


def camera_track(sentence: dict, layers: list, *, last: bool = False, question: bool = False) -> list:
    """Where the camera goes inside a sentence, timed to the words (Navin, 24 November 2026, on r2 of 11.6.3b: "zoom
    effects camera angles ka behtreen use krke taaki user ka dhyan script ke sath bandh jaaye"). As the voice names the
    first thing that happens (a part acting, a thing setting off, a meeting), the camera goes close to it; a thing that
    travels is followed to where it goes; the shot's last line ends on the whole picture, so the learner sees the step in
    its place. A question takes the camera, as it is asked, to the part it asks about and holds there (Navin, 24 November
    2026: "question par screen ke kis hisse par baat ho rhi ... wo thoda sa mehsoos ho camera effects ... se"); one that
    names no part keeps the camera still. At most three moves come in one line. Each move: at (seconds), x, y (percent),
    scale, ms."""
    if question:
        ask = sentence.get("ask") or {}
        if ask.get("x") is None:
            return []
        return [{"at": 0.15, "x": round(float(ask["x"]), 1), "y": round(float(ask["y"]), 1),
                 "scale": round(min(CAM_TURN, float(ask.get("scale") or ASK_SCALE)), 2), "ms": 1300}]
    dur = float(sentence.get("dur") or 0) or 3.0
    boxes = {p.get("id"): p.get("box") for p in layers if p.get("box")}
    events = []
    for act in sentence.get("acts") or []:
        box = boxes.get(act.get("part"))
        if not box or act.get("do") in ("stop", "loose"):
            continue
        size = max(box[2] - box[0], (box[3] - box[1]) * 0.5625, 1.0)
        if 40 / size < TRACK_MIN:            # a part that already fills much of the frame is seen without a push in (r3:
            continue                         # a 57% wide CF1 lobe at 1.35 cut the head and its labels off the screen)
        events.append((float(act.get("at") or 0.4), [(box[0] + box[2]) / 2, (box[1] + box[3]) / 2],
                       min(TRACK_MAX, 40 / size), None))
    for move in sentence.get("moves") or []:
        points = [p for p in move.get("points") or [] if _point(p)]
        if len(points) >= 2:
            events.append((float(move.get("at") if move.get("at") is not None else 0.3), list(points[0]), FOLLOW_SCALE,
                           (list(points[-1]), max(1.0, min(4.0, float(move.get("ms") or 3000) / 1000)))))
    for react in sentence.get("reacts") or []:
        if _point(react.get("at")):
            events.append((float(react.get("delay") or 0.3), list(react["at"]), REACT_SCALE, None))
    events.sort(key=lambda e: e[0])
    track = []
    if events:
        at, point, scale, follow = events[0]
        at = max(0.0, min(at - 0.3, dur - 1.0))
        track.append({"at": round(at, 2), "x": round(point[0], 1), "y": round(point[1], 1), "scale": round(scale, 2),
                      "ms": 1100})
        if follow and math.hypot(follow[0][0] - point[0], follow[0][1] - point[1]) > 8:
            track.append({"at": round(min(at + 0.6 * follow[1], dur - 0.8), 2), "x": round(follow[0][0], 1),
                          "y": round(follow[0][1], 1), "scale": round(scale, 2), "ms": round(follow[1] * 900)})
    if last:
        track.append({"at": round(max((track[-1]["at"] + 1.4) if track else 0.0, dur - 1.6), 2), "x": 50.0, "y": 50.0,
                      "scale": 1.0, "ms": 1400})
    return track[:3]


QUIET_S = 2.6          # this long with nothing new on the screen is a pause the camera fills (film_look reports 3.5 s)
QUIET_TURNS = 3        # at most this many such turns on one line


def busy_times(t: dict, dur: float) -> list:
    """[(from, to)] in seconds: when something of a line (its player data) is happening on the screen."""
    out = [(0.0, 0.6)]                                      # the line comes in: the subtitle, a new pin, the first lean
    for p in (t.get("pins") or []) + (t.get("arrows") or []):
        out.append((float(p.get("at") or 0.0), float(p.get("at") or 0.0) + 0.6))
    for x in (t.get("words") or []) + (t.get("sketch") or []) + (t.get("effects") or []):
        out.append((float(x.get("at") or 0.3), float(x.get("at") or 0.3) + 0.9))
    for a in t.get("acts") or []:
        out.append((float(a.get("at") or 0.4), float(a.get("at") or 0.4) + (0.9 if a.get("do") == "glow" else 2.2)))
    for m in t.get("moves") or []:
        if not m.get("loop"):                               # a running flow of specks does not carry a line by itself
            at = float(m.get("at") if m.get("at") is not None else 0.3)
            out.append((at, at + max(0.8, float(m.get("ms") or 2000) / 1000)))
    for b in t.get("badlo") or []:                          # a thing's card changes over its own time
        out.append((float(b.get("at") or 0.3), float(b.get("at") or 0.3) + float(b.get("ms") or 1200) / 1000))
    for d in (t.get("dher") or []) + (t.get("lau") or []) + (t.get("raftaar") or []):  # what is counted comes or goes, a flame goes out
        if d.get("pehle") != d.get("kitne", d.get("kitni")):
            out.append((float(d.get("at") or 0.3), float(d.get("at") or 0.3) + 1.8))
    for h in t.get("hote") or []:                            # what goes on before the eye goes on as long as the line (bie/brain/hote_hue.py)
        out.append((0.0, dur) if h.get("kya") != "bhaap" or h.get("kitne") else (0.0, float(h.get("at") or 0.3) + 2.0))
    for r in t.get("reacts") or []:
        out.append((float(r.get("delay") or 0.3), float(r.get("delay") or 0.3) + 2.6))
    for x in (t.get("grows") or []) + (t.get("fuses") or []) + (t.get("bhaav") or []) + (t.get("cycles") or []):
        out.append((0.3, 2.8))
    for at in t.get("step_at") or []:
        out.append((float(at or 0.4), float(at or 0.4) + 1.0))
    clip = t.get("clip") or {}
    if clip.get("frames") and clip.get("order"):            # a picture that goes from one drawn state to another is busy as it goes, and stands still before and after (11.10.4 b: 33 of its 41 lines lay on such a picture and were all held to be busy to their end)
        step, kram = 1 / float(clip.get("fps") or 12), [int(x) for x in clip["order"]]
        out += [(float(clip.get("at") or 0) + i * step - 0.1, float(clip.get("at") or 0) + i * step + 0.5) for i in range(1, len(kram)) if kram[i] != kram[i - 1]]
    elif clip.get("frames") or t.get("block"):
        out.append((0.0, dur))
    kahan = lambda c: (1.0, 50.0, 50.0) if float(c.get("scale") or 1) <= 1.0 else (float(c["scale"]), float(c.get("x") or 50), float(c.get("y") or 50))
    was = kahan(t.get("zoom") or {})
    for c in sorted(t.get("track") or [], key=lambda c: float(c.get("at") or 0)):
        if kahan(c) != was:                                 # a turn to where the camera stands already moves nothing
            out.append((float(c.get("at") or 0), float(c.get("at") or 0) + float(c.get("ms") or 1100) / 1000))
        was = kahan(c)
    return sorted((max(0.0, a), min(dur, b)) for a, b in out if a < dur)


def quiet_turns(t: dict, names: list) -> list:
    """The camera turns that fill a line's pauses (Raasta 2, 23 December 2026: 66 lines of the 13 films of 12.2 and 12.6
    stood still for 3.5 s and more, 58 of them with one ring or one word and then nothing): where nothing new comes for
    QUIET_S the camera goes, slowly, to the thing the voice names then (``names``: [{"on", "x", "y"}] from the picture's
    own map, timed as ``at``); a pause that names nothing is a slow turn closer to what was named last, or back to the
    whole picture when the camera is already close. A line of a shot with no place named has no such turn: its fault is
    the showing's, and the look still says so."""
    dur = float(t.get("dur") or 0)
    names = sorted((n for n in names or [] if _point([n.get("x"), n.get("y")])), key=lambda n: float(n.get("at") or 0))
    if dur < QUIET_S or not names:
        return []
    turn, out = cam_turn(), []
    zoom = t.get("zoom") or {}
    now = (float(zoom.get("x") or 50), float(zoom.get("y") or 50), float(zoom.get("scale") or 1))
    free, end = [], 0.0
    for a, b in busy_times(t, dur) + [(dur, dur)]:
        if a - end >= QUIET_S:
            free.append((end, a))
        end = max(end, b)
    ask = t.get("ask") or {}
    if ask.get("x") is not None:                            # a question's camera holds on what it asks about, coming closer
        long = free[-1:]
        return [{"at": round(long[0][0], 2), "x": round(float(ask["x"]), 1), "y": round(float(ask["y"]), 1), "scale": turn,
                 "ms": round(1000 * min(4.0, long[0][1] - long[0][0])), "quiet": 1}] if long else []
    for a, b in free:
        for c in sorted(t.get("track") or [], key=lambda c: float(c.get("at") or 0)):
            if float(c.get("at") or 0) <= a:
                now = (float(c["x"]), float(c["y"]), float(c.get("scale") or 1))
        at = a
        while b - at >= QUIET_S * 0.75 and len(out) < QUIET_TURNS:
            here = next((n for n in names if at - 0.2 <= float(n.get("at") or 0) <= b - 1.0
                         and math.hypot(n["x"] - now[0], (n["y"] - now[1]) * 0.5625) >= 4), None)
            if here is not None and float(here.get("at") or 0) - at <= QUIET_S:
                at = max(at, float(here.get("at") or 0) - 0.2)
                to = (float(here["x"]), float(here["y"]), 1.2)
            elif now[2] >= 1.12:
                to = (50.0, 50.0, 1.0)                      # already close: a slow turn back to the whole picture
            else:
                last = [n for n in names if float(n.get("at") or 0) <= at + 0.5] or names[:1]
                to = (float(last[-1]["x"]), float(last[-1]["y"]), 1.2)
            seconds = max(1.6, min(3.2, b - at))
            out.append({"at": round(at, 2), "x": round(to[0], 1), "y": round(to[1], 1),
                        "scale": round(min(turn, to[2]), 2), "ms": round(seconds * 1000), "quiet": 1})
            now, at = to, at + seconds
    return out


def quiet_marks(t: dict, names: list, tag: str) -> None:
    """Where the camera cannot come closer in a pause (the picture's subject fills the frame, so a lean would cut it:
    film_frame), the thing named then lights as it is said: its outline from BIE's eyes, else a drawn ring, gone with the
    next one. Only on such lines, so the light of 29 November that Navin turned off does not come back on every name."""
    track = t.get("track") or []
    if not any(c.get("quiet") and (c.get("light") or float(c.get("scale") or 1) <= 1.0) for c in track):
        return
    dur = float(t.get("dur") or 0)
    calm, end = [], 0.0
    for a, b in busy_times(dict(t, track=[]), dur) + [(dur, dur)]:
        if a - end >= QUIET_S * 0.75:
            calm.append((end, a))
        end = max(end, b)
    marks: list = []
    for n in sorted(names, key=lambda n: float(n.get("at") or 0)):
        at = float(n.get("at") or 0)
        if any(a - 0.3 <= at <= b - 0.4 for a, b in calm) and (not marks or at - marks[-1][0] >= 0.9) and len(marks) < 4:
            marks.append((at, n))
    for k, (at, n) in enumerate(marks):
        mid = f"dekho-{tag}-{k}"
        t.setdefault("sketch", []).append(
            {"id": mid, "kind": "area" if n.get("poly") else "ring", "style": "gold", "text": "", "on": str(n.get("on") or ""),
             "points": n["poly"] if n.get("poly") else [[n["x"], n["y"]], [min(98.0, n["x"] + 4.5), n["y"]]],
             "hand": not n.get("poly"), "screen": False, "at": round(at, 2)})
        t.setdefault("unsketch", []).append({"id": mid, "how": "fade", "at": round(min(dur, marks[k + 1][0] if k + 1 < len(marks) else at + 3.0), 2)})


FAR = 25.0             # two named places this far apart (percent of the frame width) are not lit one by one
TOGETHER = 0.8         # ... when the voice names them within this many seconds of each other


def short_name(label: str) -> str:
    """A name's short form, for the small letters it keeps on its structure after its line (rule G2, Navin, 29 November
    2026): a short form beside its own spelling-out ("PQ plastoquinone" -> "PQ", "Fd ferredoxin" -> "Fd", "cytochrome
    b6f" stays as it is); anything else stays whole. The maker may give its own (``short``)."""
    words = str(label or "").split()
    if len(words) == 2:
        a, b = words[0].rstrip(":,;"), words[1].strip(":,;()")
        def abbr(w):
            return 1 < len(w) <= 5 and any(c.isupper() or c.isdigit() for c in w)
        if abbr(a) and b.isalpha() and b.islower() and len(b) >= 4 and b[0].lower() == a[0].lower():
            return a
    return str(label or "").strip()


MOVERS = {"light": {"roshni", "light", "prakash", "photon"}, "e-": {"electron", "electrons", "e-", "e⁻"},
          "H+": {"h⁺", "h+", "proton", "protons"}, "H2O": {"paani", "pani", "h₂o", "h2o", "water"}, "O2": {"o₂", "o2", "oxygen"},
          "CO2": {"co₂", "co2"}}


def mover_name(what, label) -> bool:
    """A label that is only the travelling thing's own name (or no name): it leaves after its line (rule G2)."""
    low = str(label or "").strip().lower()
    return not low or low == str(what or "").lower() or low in MOVERS.get(str(what or ""), set())


def light_track(sentence: dict, layers: list) -> tuple:
    """Where the strong light goes inside a sentence, timed to the words (rule F1, Navin, 29 November 2026: the light on
    the part the line names, gliding to the next part as the voice names it; the camera only turns slightly towards
    it). The places a line names: its pins (at their word), its acting parts (the part's middle), where a travelling
    thing goes (rule F2: to its next stop) and a meeting's point; a question's light is on what it asks about. Returns
    (lights, wide): wide is True when the line names two places far apart at once (a comparison or two far parts:
    the director's table keeps the whole picture and no light)."""
    dur = float(sentence.get("dur") or 0) or 3.0
    named = []
    ask = sentence.get("ask") or {}
    if ask.get("x") is not None:
        named.append((0.15, float(ask["x"]), float(ask["y"])))
    for pin in sentence.get("pins") or []:
        if _point([pin.get("x"), pin.get("y")]):
            named.append((float(pin.get("at") or 0.0), float(pin["x"]), float(pin["y"])))
    boxes = {p.get("id"): p.get("box") for p in layers or [] if p.get("box")}
    for act in sentence.get("acts") or []:
        box = boxes.get(act.get("part"))
        if box and act.get("do") not in ("stop", "loose"):
            named.append((float(act.get("at") or 0.4), (box[0] + box[2]) / 2, (box[1] + box[3]) / 2))
    places = bool(named)
    for move in sentence.get("moves") or []:
        # a travelling thing lights where it goes when its time is known and it is the line's only news, or when its
        # label names that place ("PQ plastoquinone" at the end of an electron's way); a thing's own name (roshni,
        # paani, H+) does not take the light from the places the line names
        points = [p for p in move.get("points") or [] if _point(p)]
        if len(points) < 2 or move.get("at") is None or (places and mover_name(move.get("what"), move.get("label"))):
            continue
        at = float(move["at"])
        named.append((at + 0.5 * max(0.8, float(move.get("ms") or 2000) / 1000), float(points[-1][0]), float(points[-1][1])))
    for react in sentence.get("reacts") or []:
        if _point(react.get("at")):
            named.append((float(react.get("delay") or 0.3), float(react["at"][0]), float(react["at"][1])))
    named.sort()
    for a, b in zip(named, named[1:]):
        if b[0] - a[0] <= TOGETHER and math.hypot(b[1] - a[1], (b[2] - a[2]) * 0.5625) > FAR:
            return [], True
    lights = []
    for at, x, y in named:
        at = max(0.0, min(at, dur - 0.4))
        if lights and math.hypot(x - lights[-1]["x"], (y - lights[-1]["y"]) * 0.5625) < 4:
            continue
        lights.append({"at": round(at, 2), "x": round(x, 1), "y": round(y, 1)})
    return lights[:8], False


# a pin that names only the book's figure ("Figure 11.7", "Fig. 11.7", "चित्र 11.7") points at no part of the picture: in job
# p4 (11.6.3c, shot "figure") it lit an empty spot at the top and dimmed the whole diagram while the line said "Figure 11.7
# par ungli rakho"; the shot's title carries the figure's name, so the player leaves such a pin out
FIGURE_NAME = re.compile(r"(?i)^\s*(?:fig(?:ure)?\.?|chitra|चित्र)\s*\d+(?:\.\d+)*\s*[a-z]?\s*$")


def figure_name_pin(pin) -> bool:
    return isinstance(pin, dict) and bool(FIGURE_NAME.match(str(pin.get("t") or pin.get("label") or "")))


# a line that says a time span brings its own corner mark (N8): "ek second ke hazaarven hisse mein", "kai hafte"
# (all of a number of several words: "dhai hazaar saal" had been read as "hazaar saal", job ph19-k2b, 2.2b L16)
TIME_SAID = re.compile(r"(?i)\b(?:(?:\d+(?:[.,]\d+)?|ek|do|teen|chaar|paanch|chhah|chhe|saat|aath|nau|das|gyarah|barah|pandrah|bees|"
                       r"pachees|tees|chaalees|pachaas|saath|sattar|assi|nabbe|sau|hazaar|lakh|karod|arab|dhai|dedh|sava|"
                       r"saadhe|paune|kuch|kai|aadha|aadhe)\s+)+(?:\w+\s+){0,2}?(?:second|seconds|sekand|minute|minat|ghanta|ghante|ghanton|din|dinon|hafta|hafte|"
                       r"hafton|mahina|mahine|mahinon|saal|saalon|varsh|millisecond|milliseconds|microsecond|nanosecond|"
                       r"picosecond)\w*(?:\s+(?:ke|ka|ki)\s+\w+\s+hisse)?")


# "30 km har second" is a speed too (job ph18f, 2.1f line 36: "Asli mein: 30 km har second" in the corner)
# "350 saal pehle", "do ghante baad": a date, when it was, not how long it takes; the mark says how long
WHEN_SAID = re.compile(r"(?i)^\s*(?:pehle|pahle|baad|purana|purani|purane|ago|before|later)\b")
RATE = re.compile(r"(?i)\b(?:per|prati|har)\s+\w+$")


def time_mark(sentence: dict) -> str:
    """The corner mark of a line (N8): the director's real_time, else the time span the line itself says; "" else."""
    given = str(sentence.get("real_time") or "").strip()
    if given:
        return given[:60]
    # a speed is no time span: "10 km per ghanta" (job ph13d's corner mark "Asli mein: 10 km per ghanta")
    said = sentence.get("text") or sentence.get("roman") or ""
    for found in TIME_SAID.finditer(said):
        if not RATE.search(found.group(0)) and not WHEN_SAID.match(said[found.end():]):
            return found.group(0).strip()
    return ""


# N8's timeline band (Navin, 29 November 2026: "history and economics get a thin timeline band of years"): the subjects
# come from the same table that colours a course (``studio.SUBJECT_TINTS``), so a re-wrapped film knows its own
TIMELINE_TINTS = frozenset(tint for pattern, tint in studio_terms.SUBJECT_TINTS if re.search(r"histor|econom", pattern))
YEAR = re.compile(r"(?<![\d.,₹$])(1[0-9]{3}|20[0-9]{2})(?![\d.,%])(?!\s*(?:rupa|rs\b|crore|karo[dr]|lakh|hazaa?r|thousand|"
                  r"million|billion|log\b|logon|people|km|kilo|kg|ton|metre|meter|feet|gaon|gaanv))", re.I)


def timeline(data: dict) -> None:
    """N8 for history and economics: each line that says a year carries ``year`` (its first), and a film whose lines say
    two or more different years carries ``years`` [first, last] for the player's thin band of years. Money and counts
    are not years ("2000 rupaye", "1500 log"). Other subjects get no band."""
    if data.get("tint") not in TIMELINE_TINTS:
        return
    said, lines = [], []
    for shot in data.get("shots") or []:
        for t in shot.get("sentences") or []:
            found = [int(y) for y in YEAR.findall(t.get("text") or "")]
            if found:
                lines.append((t, found[0]))
                said += found
    if len(set(said)) >= 2:
        data["years"] = [min(said), max(said)]
        for t, year in lines:
            t["year"] = year


def compare_problems(film: dict) -> list:
    """N6 and N5: a split names both halves and draws them; its table is short and only on a split shot; a figure panel is a
    real SVG drawing."""
    out = []
    for number, shot in enumerate(film.get("shots") or [], 1):
        sid = shot.get("id") or f"shot {number}"
        split = shot.get("split") or {}
        left, right = str(split.get("left") or "").strip(), str(split.get("right") or "").strip()
        if bool(left) != bool(right):
            out.append(f"{sid}: a split names both halves (split.left and split.right), or neither")
        if left and right:
            prompt = (shot.get("visual") or {}).get("image_prompt") or ""
            # the halves named in English or in the chhaya's Hinglish ("baayein thylakoid ..., daayein mitochondria")
            if not (re.search(r"(?i)\bleft\b|\bba+y[ae]?i?n\b", prompt) and re.search(r"(?i)\bright\b|\bda+y[ae]?i?n\b", prompt)):
                out.append(f"{sid}: a split shot's image_prompt draws the left half ({left}) and the right half ({right}) in the "
                           "same frame")
        table = shot.get("table") or []
        if table and not (left and right):
            out.append(f"{sid}: a table of differences belongs to a split shot")
        if len(table) > 6 or any(len(str(r.get("left") or "")) > 48 or len(str(r.get("right") or "")) > 48 for r in table):
            out.append(f"{sid}: a table has at most 6 rows of a few words per side")
        figure = (shot.get("figure") or {}).get("svg") or ""
        if figure.strip():
            out += [f"{sid} figure: {p}" for p in svg_problems(figure)]
    return out


def time_problems(film: dict) -> list:
    """A real_time is a short time span (a number or a time word), never a sentence (N8)."""
    out = []
    for where, shot, sentence in _sentences(film):
        given = str(sentence.get("real_time") or "").strip()
        if given and (len(given) > 48 or not re.search(r"\d|second|minute|ghant|din|haft|mahin|saal|varsh|hissa", given, re.I)):
            out.append(f"{where}: real_time is a short time span such as \"1 second ka hazaarvan hissa\" or \"kai hafte\" "
                       "(at most 48 characters), or \"\"")
    return out


CARD_Y, CARD_STEP = 12.0, 8.0   # where a line's word cards stand (percent of the frame's height), one under another


def finish_for_player(data: dict) -> dict:
    """The decided rules laid on a film's player data (a new film's, or an old film's re-wrapped): the camera leans at
    most CAM_TURN outside a dive; while CAMERA_RULES_29NOV is on (off since 1 December 2026), each line's light track or
    the whole picture and no light for two far places named at once (F1, the director's table); each pin's short form
    (G2); a think question flagged for the player's "?" and small clock (H3); and the silences after each line with the
    question pauses of C4 and H3."""
    from .studio_voice import gaps, think_question
    came_from(data.get("shots") or [])                 # E4: where each input of a joining came from
    timeline(data)                                      # N8: the band of years, for history and economics
    lines, turn = [], cam_turn()
    if CAMERA_RULES_29NOV:
        data["camera29"] = True                         # the player's 1.1x turn and its light on each named place
    else:
        data.pop("camera29", None)
    for shot in data.get("shots") or []:
        layers = shot.get("parts") or []
        for k, t in enumerate(shot.get("sentences") or []):
            zm = dict(t.get("zoom") or {})
            if zm:
                zm["scale"] = round(max(1.0, min(turn, float(zm.get("scale") or 1))), 2)
                t["zoom"] = zm
            t["track"] = [dict(c, scale=round(max(1.0, min(turn, float(c.get("scale") or 1))), 2))
                          for c in t.get("track") or []]
            if any(figure_name_pin(p) for p in t.get("pins") or []):
                t["pins"] = [p for p in t["pins"] if not figure_name_pin(p)]
            cards = [p for p in t.get("pins") or [] if p.get("w")]
            for n, card in enumerate(cards):              # a word card sits near the top, one under another
                card["x"], card["y"] = 50.0, CARD_Y + CARD_STEP * n
            places = dict(t, pins=[p for p in t.get("pins") or [] if not p.get("w")])
            lights, wide = light_track(places, layers) if CAMERA_RULES_29NOV else ([], False)
            t["lights"] = lights
            if (shot.get("split") or {}).get("left"):          # N6: what the line names lights on both halves together
                both = [{"x": float(p["x"]), "y": float(p["y"])} for p in t.get("pins") or [] if "x" in p and "y" in p]
                if both:
                    t["both"], t["lights"], wide = both[:6], [], False
            if wide:
                t["zoom"] = {"x": 50.0, "y": 50.0, "scale": 1.0}
                t["track"] = [c for c in t["track"] if float(c.get("scale") or 1) <= 1.0]
            for pin in t.get("pins") or []:
                short = pin.get("s") or short_name(pin.get("t") or "")
                if short and short != pin.get("t"):
                    pin["s"] = short
                if not pin.get("w") and molecule_name(pin.get("t") or ""):
                    pin["m"] = 1                         # a molecule's name leaves with its line (job g1: "ADP" stayed 5 lines)
            for move in t.get("moves") or []:
                short = move.get("ls") or short_name(move.get("label") or "")
                if move.get("label") and short != move.get("label"):
                    move["ls"] = short
            if think_question(t.get("text") or ""):
                t["think"] = True
            when = time_mark(t)
            if when and (not shot.get("whole") or str(t.get("real_time") or "").strip()):
                # no "Asli mein: 2 second" over a graph that has its own seconds (a world of things, bie/brain/vastu.py)
                t["when"] = when
            lines.append((t, {"text": t.get("text") or "", "dur": float(t.get("dur") or 0),
                              "shot_start": k == 0 and bool(lines), "dive": bool(shot.get("dive"))}))
        film_frame.keep_in_frame(shot, turn)            # no lean cuts what the camera must keep (10 December 2026)
        for k, t in enumerate(shot.get("sentences") or []):
            named = t.pop("named", None)
            if named and not t.get("likhi"):            # (what the fixed form wants marked it marks itself: a ring stood on the bare skin of a leaf, 11.10.4 b line 13)
                quiet_marks(t, named, f"{shot.get('id')}-{k}")
    for (t, _), gap in zip(lines, gaps([line for _, line in lines])):
        if t.get("audio"):
            t["after"] = gap
    for shot in data.get("shots") or []:                # the people's own words come after the teacher's line, one after
        for t in shot.get("sentences") or []:          # another, each with its bubble, never over her voice (Navin,
            if not t.get("voices"):                     # 2 December 2026: "vakya khatam hone par yeh sounds honi chahiye")
                continue
            at = float(t.get("dur") or 0) + 0.25
            for v in t["voices"]:
                v["at"] = round(at, 2)
                for item in t.get("sketch") or []:
                    if item.get("kind") == "bubble" and (str(item.get("text") or "").strip() == str(v.get("text") or "").strip()
                                                         or str(item.get("id") or "").startswith("bhaav") and v.get("who") in CHARACTERS):
                        item["at"] = v["at"]                # a thing's feeling: its bubble in Roman, its voice maybe in Hindi
                at += float(v.get("dur") or 1.0) + 0.2
            t["after"] = round(max(float(t.get("after") or 0), at - float(t.get("dur") or 0) + 0.35), 2)
            for q in t.get("sounds") or []:             # the crowd's murmur or applause comes with its words
                if q.get("kind") in ("murmur", "applause"):
                    q["at"] = round(max(0.0, t["voices"][0]["at"] - 0.3), 2)
            for item in t.get("sketch") or []:          # and its claps and motion lines
                if item.get("kind") in ("burst", "shake"):
                    item["at"] = round(max(0.0, t["voices"][0]["at"] - 0.3), 2)
    for shot in data.get("shots") or []:                # N5: the book's figure for a while, not over the whole shot
        if isinstance(shot.get("figure"), dict):
            shot["figure"]["lines"] = figure_lines(shot)
    return data


def molecule_name(label: str) -> bool:
    """A pin that names a molecule or an ion (ADP, H⁺, NADPH), not a structure: it leaves after its line (G2's moving
    things), so a molecule that has gone on does not leave its name on an empty place."""
    key = re.sub(r"[\s₀-₉⁰-⁹⁺⁻+\-\u2212]", "", unicodedata.normalize("NFKC", str(label or ""))).lower()
    if not key:
        return False
    names = {re.sub(r"[\s+\-]", "", m).lower() for m in MOLECULES}
    names |= {re.sub(r"[\s+\-]", "", str((KIT["molecules"].get(m) or {}).get("name") or "")).lower() for m in MOLECULES}
    names |= {"proton", "protons", "electron", "electrons", "h", "e"}
    # any chapter's own molecules, by the kit entry its chhaya gave ("Fat molecule": 12.6b's stood on six empty lines after
    # the fat had broken) and by every name the script calls them
    names |= {re.sub(r"[\s+\-\u2212]", "", unicodedata.normalize("NFKC", str(n))).lower()
              for m, e in KIT["molecules"].items() for n in [m, (e or {}).get("name") or ""] + list(SAID_NAMES.get(m) or [])}
    return key in names - {""}


FIGURE_WORD = re.compile(r"(?i)(?<![a-z])(?:fig(?:ure)?\.?|chitra|चित्र|naksh[ae])(?![a-z])")


def inset_of(shot: dict, images: dict):
    """The shot's figure for the player: the book figure's panel, or a small inset in a corner (figure.corner) showing an
    SVG or an earlier shot's picture (figure.shot: the dam beside the membrane, Navin, 1 December 2026); None when it
    has neither."""
    figure = dict(shot.get("figure") or {})
    picture = images.get(str(figure.get("shot") or "").strip()) if figure.get("shot") else None
    if picture:
        figure["img"] = picture
    if not (figure.get("svg") or "").strip() and not picture:
        return None
    figure.pop("shot", None)
    return figure


def on_times(items: list, roman: str, seconds: float) -> list:
    """Each word, sketch, unsketch or sound of a sentence happens as the voice says its ``on`` word (``at``, seconds);
    one without an on word, or whose word the line never says, comes as the line starts."""
    out = []
    for item in items or []:
        item = dict(item)
        on = str(item.get("on") or "").strip()
        at = said_on(on, roman, seconds) if on else None
        item["at"] = at if at is not None else 0.3
        out.append(item)
    return out


QUIET = 2.5                        # so long with nothing new on the screen begins to look stopped, seconds


def in_the_line(changes: list, seconds: float, text: str = "", others: list = ()) -> list:
    """Each change of a thing ends inside its line, and before the same thing's next change begins (job ph20-a: a bar
    on its way to 0.01 s was at 0.03 s when the next line came): it goes faster, and when its word comes too late, a
    little before its word. An amount (``dheere``) that the line says its way to arrives as its last number is said: "Δt =
    2.0, 1.0, 0.5, 0.1 aur 0.01 second" took 8 s and the bar was there in 3 (job ph21-b, 2.2e, line 5). An amount whose
    end is not said goes on while nothing else happens, so the screen does not stop under the voice (job ph24-a, 2.2d,
    line 9: the dot was along the curve in 2.6 s of a line of 7). ``others``: when the line's marks come."""
    out = [dict(b) for b in changes]
    for i, b in enumerate(out):
        if set(b.get("maan") or {}) <= {"dikhe"}:
            continue
        end = seconds - 0.3
        for later in out[i + 1:]:
            if later.get("thing") == b.get("thing") and set(later.get("maan") or {}) & set(b["maan"]):
                end = min(end, float(later["at"]))
        ms = float(b.get("ms") or 1200) / 1000
        if b.pop("dheere", None):
            goes = [v for v in b["maan"].values() if isinstance(v, (int, float))]
            ends = text.when if isinstance(text, samay.Bola) else (lambda place, secs: place / max(1, len(text)) * secs)
            said = [ends(m.end(), seconds) for m in re.finditer(r"\d+(?:\.\d+)?", text)
                    if any(abs(float(m[0]) - abs(v)) < 1e-9 for v in goes)]
            ms = max(ms, min(10.0, said[-1] - float(b["at"]))) if said else ms
            after = [float(t) for t in [*others, *(c["at"] for c in out if c is not b)] if float(t) > float(b["at"]) + 0.4]
            quiet = min(after or [seconds]) - float(b["at"])
            if not said and quiet - ms > QUIET:
                ms = min(6.0, 0.85 * quiet)
        room = max(0.7, min(ms, end - float(b["at"])))
        b["at"], b["ms"] = round(max(0.1, min(float(b["at"]), end - room)), 2), round(room * 1000)
    return out


def after_the_change(marks: list, changes: list, seconds: float) -> list:
    """A mark on a thing that this line is still changing (``wait``: the things it waits for) comes when the change is
    done: a ring drawn while the scale zoomed stood on an empty place (job ph20-a, L24)."""
    out = []
    for x in marks:
        ends = [b["at"] + b["ms"] / 1000 for b in changes if b.get("thing") in (x.get("wait") or [])
                and b["at"] <= float(x.get("at") or 0) + 0.2]
        if ends:
            x = dict(x, at=round(max(float(x.get("at") or 0), min(max(ends), seconds - 0.9)), 2))
        out.append({k: v for k, v in x.items() if k != "wait"})
    return out


def entering(shot: dict) -> dict:
    """The shot's way in, its point and its mood for the player (only what is set)."""
    out, enter, at = {}, str(shot.get("enter") or ""), shot.get("enter_at") or {}
    if enter in ENTERS[1:]:
        out["enter"] = enter
        if isinstance(at.get("x"), (int, float)) and 0 <= at["x"] <= 100 and isinstance(at.get("y"), (int, float)) \
                and 0 <= at["y"] <= 100:
            out["enter_at"] = {"x": at["x"], "y": at["y"]}
    if str(shot.get("mood") or "") in MOODS[1:]:
        out["mood"] = shot["mood"]
    return out


SCENE_MODELS = ("man_suit", "man_shirt", "woman_dress", "woman_casual")
SCENE_ANIMS = ("Sitting", "Clapping", "Idle", "Standing", "Walk")
SCENE_HEADS = ("", "shake", "nod", "up", "turn", "down")
SCENE_ARMS = ("", "raise", "lift")               # the right arm raised palm forward ("nahi"), or brought up (a lens held up)
SCENE_SETS = ("hall", "lab", "mlab", "beakers", "rail", "none")    # "none" stays last: the people alone, over a photo
SCENE_HOLDS = ("", "medal", "magnifier")


def drawn_in_3d(visual: dict) -> bool:
    """A shot whose picture is a 3D scene with its own set (a story told in 3D), not a photo with people over it."""
    try:
        return json.loads(str(visual.get("scene3d") or "") or "{}").get("set") in SCENE_SETS[:-1]   # any set but "none"
    except (ValueError, AttributeError):
        return False


def scene3d_problems(sid: str, text: str) -> list:
    """A shot's 3D scene (visual.scene3d) as BIE can render it: its set, its people and each line's camera and acts."""
    try:
        scene = json.loads(text)
    except ValueError:
        return [f"{sid}: visual.scene3d is not JSON"]
    if not isinstance(scene, dict):
        return [f"{sid}: visual.scene3d is a JSON object"]
    out, ids = [], set()
    if scene.get("set") not in SCENE_SETS:
        out.append(f"{sid}: scene3d set is one of {', '.join(SCENE_SETS)}")
    for person in scene.get("people") or []:
        ids.add(str(person.get("id") or ""))
        if person.get("model") not in SCENE_MODELS:
            out.append(f"{sid}: scene3d person {person.get('id')!r} model is one of {', '.join(SCENE_MODELS)}")
        if person.get("hold", "") not in SCENE_HOLDS:
            out.append(f"{sid}: scene3d person {person.get('id')!r} holds one of {', '.join(h for h in SCENE_HOLDS if h)}")
        if not all(isinstance(person.get(k), (int, float)) for k in ("x", "z")):
            out.append(f"{sid}: scene3d person {person.get('id')!r} needs x and z")
    rail = scene.get("set") == "rail"
    if not scene.get("people") and not rail:
        out.append(f"{sid}: scene3d has no people")
    movers = {}
    if rail:
        out += _rail_problems(sid, scene, movers)
    for key, line in (scene.get("lines") or {}).items():
        if not str(key).isdigit():
            out.append(f"{sid}: scene3d lines are keyed by the sentence number from 1")
        for pid, act in ((line or {}).get("acts") or {}).items():
            if pid not in ids:
                out.append(f"{sid}: scene3d line {key} acts on {pid!r}, who is not in the scene")
            if act.get("anim", "Idle") not in SCENE_ANIMS or act.get("head", "") not in SCENE_HEADS:
                out.append(f"{sid}: scene3d line {key}: anim is one of {', '.join(SCENE_ANIMS)} and head one of "
                           f"{', '.join(h or '\'\'' for h in SCENE_HEADS)}")
            if act.get("arm", "") not in SCENE_ARMS:
                out.append(f"{sid}: scene3d line {key}: arm is raise or lift")
            if not isinstance(act.get("at", 0), (int, float)) or act.get("at", 0) < 0:
                out.append(f"{sid}: scene3d line {key}: an act's at is the seconds into the line it starts")
        for cam in (line or {}).get("camera") or []:
            if not (len(cam.get("pos") or []) == 3 and len(cam.get("at") or []) == 3):
                out.append(f"{sid}: scene3d line {key}: each camera key has pos and at as [x, y, z]")
            for which in ("pos_on", "at_on"):
                if cam.get(which) and cam[which] not in movers:
                    out.append(f"{sid}: scene3d line {key}: camera {which} {cam[which]!r} is not a mover of the scene")
        if rail:
            story = (line or {}).get("kahani") or {}
            if not isinstance(story, dict) or not all(isinstance(story.get(k, 1), (int, float)) for k in ("from", "rate")) \
                    or story.get("rate", 1) <= 0:
                out.append(f"{sid}: scene3d line {key}: kahani is {{\"from\": the story's seconds at the line's start, "
                           f"\"rate\": story seconds a second (more than 0)}}")
            for mid in (line or {}).get("movers") or []:
                if mid not in movers:
                    out.append(f"{sid}: scene3d line {key} shows {mid!r}, which is not a mover of the scene")
    return out


def _rail_problems(sid: str, scene: dict, movers: dict) -> list:
    """The rail world (set "rail"): its tracks, its bridge and its movers, each moving by a gati model BIE holds, so the
    picture can never disagree with the numbers the teacher says (one motion, every view)."""
    from .saancha import gati
    out, tracks = [], scene.get("patri", [0, 5])
    if not (isinstance(tracks, list) and tracks and all(isinstance(z, (int, float)) for z in tracks)):
        out.append(f"{sid}: scene3d patri is a list of track positions across, in metres")
        tracks = [0]
    bridge = scene.get("pul")
    if bridge is not None and not (isinstance(bridge, dict) and all(isinstance(bridge.get(k), (int, float)) for k in ("from", "to"))
                                   and bridge["from"] < bridge["to"]):
        out.append(f"{sid}: scene3d pul is {{\"from\", \"to\"}} in metres along the track")
    if not scene.get("movers"):
        out.append(f"{sid}: scene3d rail has no movers")
    for m in scene.get("movers") or []:
        mid = str(m.get("id") or "")
        if not mid or mid in movers:
            out.append(f"{sid}: scene3d mover ids are given and different ({mid!r})")
        movers[mid] = m
        if not isinstance(m.get("patri", 0), int) or not 0 <= m.get("patri", 0) < len(tracks):
            out.append(f"{sid}: scene3d mover {mid!r}: patri is the number of its track, from 0")
        try:
            model = gati.lao(str(m.get("gati") or ""))
        except (OSError, ValueError):
            out.append(f"{sid}: scene3d mover {mid!r}: gati names a model BIE holds ({', '.join(gati.sab())})")
            continue
        if m.get("cheez") not in (model.get("cheezein") or {}):
            out.append(f"{sid}: scene3d mover {mid!r}: cheez is one of {', '.join(model.get('cheezein') or {})} "
                       f"of the model {m.get('gati')}")
    return out


def rail_paths(scene: dict, line: dict, seconds: float, fps: int) -> list:
    """Each mover of a rail scene for one line: its front's x at every frame, worked out by its gati model at the story
    time of that frame (the line's kahani: from + rate × t), its length from the model, and which way it faces."""
    from .saancha import gati
    story = (line or {}).get("kahani") or {}
    start, rate = story.get("from", 0), story.get("rate", 1)
    shown = set((line or {}).get("movers") or [m.get("id") for m in scene.get("movers") or []])
    out = []
    for m in scene.get("movers") or []:
        if m.get("id") not in shown:
            continue
        model = gati.lao(m["gati"])
        lo, hi = gati.span(model, m["cheez"])
        path, facing = [], 1
        for k in range(max(1, round(seconds * fps)) + 1):
            ts = min(max(gati.num(start) + gati.num(rate) * gati.num(k) / fps, lo), hi)
            path.append([round(k / fps, 4), round(float(gati.x(model, m["cheez"], ts)), 3)])
            facing = -1 if gati.v(model, m["cheez"], ts) < 0 else 1
        out.append({key: m[key] for key in ("id", "patri", "colour", "engine", "roof", "band", "door", "label", "label_h", "bindu", "r",
                                            "sire", "patti") if key in m}
                   | {"path": path, "dir": facing, "length": 0 if m.get("bindu") else float(gati.lambai(model, m["cheez"]))})
    return out


def scene_segments(shot: dict, seconds: dict, fps: int = 12) -> list:
    """The render segments of a shot's 3D scene, one per sentence with an entry in its lines, each as long as the
    sentence's voice (``seconds``: {sentence index from 0: seconds}); tools/film_3d.py renders them."""
    scene = json.loads(str((shot.get("visual") or {}).get("scene3d") or "{}") or "{}")
    out = []
    for key, line in sorted((scene.get("lines") or {}).items(), key=lambda kv: int(kv[0])):
        k = int(key) - 1
        if k not in seconds:
            continue
        people = []
        for person in scene.get("people") or []:
            act = ((line or {}).get("acts") or {}).get(person.get("id")) or {}
            people.append(dict(person, anim=act.get("anim", person.get("anim", "Idle")), phase=person.get("phase", 0),
                               acts=[{"t": act.get("at", 0), "anim": act.get("anim", person.get("anim", "Idle")),
                                      "head": act.get("head", ""), "arm": act.get("arm", ""), "yaw": act.get("yaw", 0.6),
                                      "dur": seconds[k] + 1 - act.get("at", 0)}]))
        made = {"people": people, "camera": (line or {}).get("camera") or scene.get("camera") or []}
        if scene.get("set") == "rail":      # the rail world: movers from the gati model, the line's words, clock, window
            window = (line or {}).get("khidki")
            made |= {"movers": rail_paths(scene, line, seconds[k] + 0.5, fps), "hud": (line or {}).get("hud") or [],
                     "khidki": window if isinstance(window, dict) else bool(window)}
            if (line or {}).get("ghadi"):
                story = (line or {}).get("kahani") or {}
                made["ghadi"] = {"from": story.get("from", 0), "rate": story.get("rate", 1),
                                 "at": (line["ghadi"] if isinstance(line["ghadi"], str) else "tr")}
        out.append({"id": f"{shot.get('id')}-{k}", "k": k, "seconds": seconds[k] + 0.5, "fps": fps,
                    "overlay": scene.get("set") == "none",
                    "scene": {key2: scene[key2] for key2 in ("set", "benches", "desk", "marks", "background", "sun", "fov",
                                                             "exposure", "shadow", "ground", "cut_below", "bench_z",
                                                             "scope_x", "patri", "pul", "pul_rang", "pul_patti", "chinh", "from_x", "to_x", "fog")
                              if key2 in scene} | made})
    return out


CUTAWAY_INSIDE = re.compile(r"(?i)\b(cutaway|cut open|cut in half|cross[- ]section|museum (?:science )?model)\b")


def _bridge_problems(film: dict) -> list:
    from . import film_bridge
    return film_bridge.problems(film)


def dream_problems(film: dict) -> list:
    """The dream tools used as their rules say: words, sketches, unsketches, sounds, enter, mood, a turned picture, the
    ball's acts, sizes and leaving outputs (Navin, 2 December 2026)."""
    out, lines, worded = [], 0, 0
    inside = lambda v: isinstance(v, (int, float)) and 0 <= v <= 100
    for number, shot in enumerate(film.get("shots") or [], 1):
        sid, drawn = shot.get("id") or f"shot {number}", set()
        visual = shot.get("visual") or {}
        if str(visual.get("scene3d") or "").strip():
            out += scene3d_problems(sid, str(visual["scene3d"]))
        if (visual.get("turn") or 0) not in (0, 90):
            out.append(f"{sid}: visual.turn is 0 or 90")
        if visual.get("turn") and not str(visual.get("same_as") or "").strip():
            out.append(f"{sid}: visual.turn turns an earlier picture, so same_as names it")
        enter, at = str(shot.get("enter") or ""), shot.get("enter_at") or {}
        if enter not in ENTERS:
            out.append(f"{sid}: enter must be one of {', '.join(repr(e) for e in ENTERS)}")
        elif enter in ("from_line", "zoom_out") and not (inside(at.get("x")) and inside(at.get("y"))):
            out.append(f"{sid}: enter {enter!r} needs enter_at inside the picture (0-100)")
        if str(shot.get("mood") or "") not in MOODS:
            out.append(f"{sid}: mood must be one of {', '.join(repr(m) for m in MOODS)}")
        for k, sentence in enumerate(shot.get("sentences") or [], 1):
            where, lines = f"{sid} sentence {k}", lines + 1
            words = sentence.get("words") or []
            worded += bool(words)
            for w in words:
                do = w.get("do")
                if do not in WORD_DOES:
                    out.append(f"{where}: a word's do must be one of {', '.join(WORD_DOES)}")
                if not str(w.get("text") or "").strip() and do != "count":
                    out.append(f"{where}: a word needs its text")
                if do == "split" and len([q for q in w.get("parts") or [] if str(q).strip()]) < 2:
                    out.append(f"{where}: split {w.get('text')!r} needs at least two parts")
                if do == "fly" and not (len(w.get("to") or []) == 2 and all(inside(v) for v in w["to"])):
                    out.append(f"{where}: fly {w.get('text')!r} needs to [x, y] inside the screen")
                if do == "count":
                    try:
                        float((w.get("parts") or [])[0]), float((w.get("parts") or [])[1])
                    except (IndexError, TypeError, ValueError):
                        out.append(f"{where}: count needs parts [from, to] as two numbers")
                if do in ("show", "join", "count") and not (inside(w.get("x")) and inside(w.get("y"))):
                    out.append(f"{where}: {do} {w.get('text')!r} needs x, y inside the screen")
            for item in sentence.get("sketch") or []:
                kind, points = item.get("kind"), item.get("points") or []
                if kind not in SKETCH_KINDS or item.get("style") not in SKETCH_STYLES:
                    out.append(f"{where}: a sketch's kind is one of {', '.join(SKETCH_KINDS)} and its style one of "
                               f"{', '.join(SKETCH_STYLES)}")
                if not str(item.get("id") or "").strip():
                    out.append(f"{where}: a sketch needs an id")
                need = {"line": 2, "steps": 2, "arrow": 2, "measure": 2, "cloud": 2, "lens": 2, "bubble": 2}.get(kind, 1)
                if kind == "ring" and len(points) < 2 and not item.get("size"):
                    out.append(f"{where}: ring {item.get('id')!r} needs its centre and a point on it, or a size")
                if kind == "bubble" and not (0 < len(str(item.get("text") or "").split()) <= 7):
                    out.append(f"{where}: a speech bubble says a few words (1 to 7) in its text")
                if len(points) < need or any(len(q) != 2 or not all(inside(v) for v in q) for q in points):
                    out.append(f"{where}: sketch {item.get('id')!r} ({kind}) needs {need}+ points inside the picture")
                if kind == "text" and not str(item.get("text") or "").strip() and not item.get("khole"):      # ``khole``: it opens the next piece of a sum that stands there (TG-187)
                    out.append(f"{where}: sketch {item.get('id')!r} is text without its text")
                drawn.add(str(item.get("id") or ""))
            for item in sentence.get("unsketch") or []:
                if str(item.get("id") or "") not in drawn:
                    out.append(f"{where}: unsketch {item.get('id')!r} is not a sketch drawn earlier in this shot")
                if item.get("how") not in UNSKETCH:
                    out.append(f"{where}: unsketch is shatter or fade")
            for sound in sentence.get("sounds") or []:
                if sound.get("kind") not in SOUNDS:
                    out.append(f"{where}: a sound is one of {', '.join(SOUNDS)}")
            for said in sentence.get("voices") or []:
                if said.get("who") not in VOICE_WHO or not (0 < len(str(said.get("text") or "").split()) <= 6):
                    out.append(f"{where}: a voice is who ({', '.join(VOICE_WHO)}) saying a few words (1 to 6)")
            for key in ("moves", "reacts"):
                for m in sentence.get(key) or []:
                    size = m.get("size") or 0
                    if size and not 0.25 <= size <= MAX_SIZE:      # the player never draws one too small to see (FLOOR)
                        out.append(f"{where}: a {key[:-1]}'s size is 0.25 to {MAX_SIZE}")
            for r in sentence.get("reacts") or []:
                if (r.get("leave") or 0) < 0:
                    out.append(f"{where}: a react's leave is 0 or more seconds")
            for a in sentence.get("acts") or []:
                if a.get("do") == "push" and not str(a.get("with_part") or "").strip():
                    out.append(f"{where}: push {a.get('part')!r} names in with_part the part that pushes it")
    if lines and worded * 3 > lines:
        out.append(f"big words are on {worded} of {lines} lines; keep them for new terms and key ideas (a third at most)")
    from . import film_almaari                         # colours, icons, formulas and hand-drawn lines (3 December 2026)
    return out + film_almaari.problems(film)


def figure_problems(film: dict) -> list:
    """An inset's picture is an earlier photo or cutaway shot of the same film, and its corner one of CORNERS."""
    out, earlier = [], set()
    for number, shot in enumerate(film.get("shots") or [], 1):
        sid, figure = shot.get("id") or f"shot {number}", shot.get("figure") or {}
        wanted = str(figure.get("shot") or "").strip()
        if wanted and wanted not in earlier:
            out.append(f"{sid}: figure.shot {wanted!r} is not an earlier photo or cutaway shot of this film")
        if str(figure.get("corner") or "") not in CORNERS:
            out.append(f"{sid}: figure.corner must be one of {', '.join(repr(c) for c in CORNERS)}")
        if (shot.get("visual") or {}).get("type") in ("photo", "cutaway"):
            earlier.add(str(shot.get("id") or ""))
    return out


def figure_lines(shot: dict) -> list:
    """The lines on which the book's figure panel shows (N5: "kuchh der ke liye side pan par ya recap mein"): the lines
    that name the figure, else the shot's last line only (job g1, 1 December 2026: the panel covered a third of the
    picture for four lines and hid the electron's road to FNR)."""
    sentences = shot.get("sentences") or []
    # X1: an inset shows on the lines the director gave it (figure.on, 1 = the shot's first line)
    chosen = sorted({int(n) - 1 for n in (shot.get("figure") or {}).get("on") or []
                     if isinstance(n, (int, float)) and 1 <= int(n) <= len(sentences)})
    if chosen:
        return chosen
    named = [k for k, t in enumerate(sentences) if FIGURE_WORD.search(t.get("text") or t.get("roman") or "")]
    return named or ([len(sentences) - 1] if sentences else [])


def said_at(names: list, roman: str, seconds: float) -> float | None:
    """The second of its sentence at which the voice first says one of ``names`` (a label, a molecule's name), from where
    the word sits in the line; None when the line never says it. Navin, 23 November 2026, on the two 11.6.3b films: the
    first explained the mechanism better because "bolte huye screen par wahi step par dhyan jata hai jo ho rha hai"."""
    low = _plain(roman or "").lower()
    if not low or seconds <= 0:
        return None
    found = []
    for name in names:
        for token in re.findall(r"[a-z0-9+\-]+", _plain(str(name or "")).lower()):
            if len(token) < 2 or token in SHORT_STOP:
                continue
            stem = token[:5] if len(token) > 5 and token.isalpha() else token
            pattern = (r"(?<![a-z0-9])" + re.escape(stem)) if stem[0].isalnum() else re.escape(stem)
            found += [m.start() for m in re.finditer(pattern, low)]
    if not found:
        return None
    return _heard(min(found), roman, seconds)


def _heard(place: int, roman: str, seconds: float) -> float:
    """A little before the voice comes to the letter at ``place`` (``samay``: from the voice's own words when the line
    carries them, else from where the letter stands)."""
    when = roman.when(place, seconds) if isinstance(roman, samay.Bola) else place / max(1, len(roman)) * seconds
    return round(max(0.3, min(when - 0.2, seconds - 1.5)), 2)


def said_on(on: str, roman: str, seconds: float) -> float | None:
    """The second at which the voice says exactly this word of its line, a letter or a digit too: "x", "3", "P" and "Δt"
    were passed over as too short to look for, so 35 of the 183 marks and changes of 2.2e, and 15 of the 119 of 2.2c, all
    came as their line began and the screen then stood still (jobs ph23-a and ph23-b, 27 December 2026)."""
    place = samay.place_of(_plain(str(on or "")).strip(), _plain(roman or ""))
    return _heard(place, roman, seconds) if place is not None and seconds > 0 else said_at([on], roman, seconds)


# the words a line uses for a thing that moves (rule F-4, 29 November 2026: a move without its word started with its line;
# 29 of the 168 moves of the 11.6.3 films had no word: "e-" was never found in "electron", a drop never in "paani")
MOVER_WORDS = {"e-": ["electron"], "H+": ["proton", "hydrogen ion", "H+"], "H": ["hydrogen"], "O": ["oxygen"],
               "water": ["paani", "pani", "water", "dhaara"], "H2O": ["paani", "pani", "water", "H2O"],
               "O2": ["oxygen", "O2"], "CO2": ["CO2", "carbon dioxide"], "Pi": ["phosphate", "Pi"],
               "NADP+": ["NADP"], "glucose": ["glucose", "sugar", "shakkar"], "G3P": ["G3P", "triose", "sugar"],
               "drop": ["paani", "pani", "boond", "water", "jal"], "spark": ["bijli", "energy", "urja", "current", "turbine"],
               "light": ["roshni", "light", "photon", "prakash", "dhoop"], "pollen": ["pollen", "paraag"],
               "cell": ["cell", "koshika"]}


def step_times(states: list, start: int, target: int, roman: str, seconds: float) -> list:
    """E2's change of shape plays as the line names it (Claude's gold film of 11.6.3a, 1 December 2026: the scientists'
    faces changed 0.4 s into every line, before the voice said what changed): for each state passed on the way from
    ``start`` to ``target``, the second at which the line first says a word of that state's own description
    (visual.steps), else None, and the player keeps its own beat for it."""
    out, j = [], start
    while j != target:
        j += 1 if target > j else -1
        out.append(said_at([states[j]], roman, seconds) if 0 <= j < len(states) else None)
    return out


def word_times(sentence: dict, roman: str, seconds: float) -> dict:
    """Each pin and each move of a sentence starts as the voice says its name (``at``, seconds); one the line never
    names keeps the player's own start."""
    pins, moves = [], []
    for pin in sentence.get("pins") or []:
        pin = {"t": pin["label"], "x": pin["x"], "y": pin["y"], **({"w": 1} if pin.get("card") else {}),
               **({"b": 1} if pin.get("bubble") and not pin.get("card") else {}),
               **({"m": 1} if pin.get("passing") else {}), **({"bx": pin["boxed"]} if pin.get("boxed") else {}), **({"old": 1} if pin.get("kept") else {})}       # a name inside its box of a diagram (naqsha.py)
        at = said_at([pin["t"]], roman, seconds)
        if at is not None:
            pin["at"] = at
        pins.append(pin)
    for move in sentence.get("moves") or []:
        move = dict(move)
        what = str(move.get("what") or "")
        on, late = str(move.pop("on", "") or ""), float(move.pop("der", 0) or 0)       # the form gives its own word (bie/brain/tasveer_karo.py), and of several of it each sets out a little after the one before
        at = said_on(on, roman, seconds) if on else None
        if at is None:
            at = said_at([move.get("label") or "", (KIT["molecules"].get(what) or {}).get("name") or "", what]
                         + MOVER_WORDS.get(what, []) + telling_words(what), roman, seconds)
        if late:
            at = round((0.3 if at is None else at) + late, 2)
        if at is not None:
            move["at"] = at
        if move.get("gino"):                    # its atoms are counted on it as the number is said
            when = said_at([str(move["gino"].get("on") or "")], roman, seconds)
            move["gino"] = dict(move["gino"], at=when if when is not None else (at or 0.3) + 0.8)
        moves.append(move)
    arrows = []
    for arrow in sentence.get("arrows") or []:
        arrow = dict(arrow)
        at = said_at([arrow.get("label") or ""], roman, seconds) if (arrow.get("label") or "").strip() else None
        if at is not None:
            arrow["at"] = at
        arrows.append(arrow)
    return {"pins": pins, "moves": moves, "arrows": arrows}


def says_name(low: str, word: str) -> bool:
    """Whether a line says a part's name: the word itself, or it as a noun in the line ("darwaze", "teeron", "parts"),
    never a verb or a longer word that only begins or ends like it (job ph20-a, 2.2b: "sochte" put the name card
    "Purani soch" on the cloud, and it stood over a formula four lines later)."""
    w = re.escape(word)
    if re.search(rf"(?<![a-z0-9]){w}(?:s|es|e|on|o|en|an|yan|yon|iyan|iyon)?(?![a-z0-9])", low):
        return True
    return len(word) > 3 and word[-1] in "ai" and bool(re.search(rf"(?<![a-z0-9]){re.escape(word[:-1])}(?:e|on|o|iyan|iyon)(?![a-z0-9])", low))


def act_times(acts: list, names: dict, roman: str, seconds: float) -> list:
    """When each act starts, in seconds after its sentence starts: as the line names the part (a jaw closes as the voice
    says "beta kasta hai"), each act at least 1.2 s after the one before it (one thing at a time), and every act early
    enough to finish inside the sentence. Without the part's name in the line the acts are spread over the sentence."""
    low, out, last, cursor = _plain(roman or "").lower(), [], -1.2, 0
    n = max(1, len(acts))
    for i, act in enumerate(acts):
        act = dict(act)
        word = said_at([act.pop("on", "")], roman, seconds) if act.get("on") else None
        # a molecule's name in the part's name ("ATP" of "ATP synthase ka sir") does not name the part: the line that says
        # "ATP ka banna" does not say ATP synthase (job k13, L1: the head's name card came up on a line that never said it)
        words = [w for w in _content_words(names.get(act.get("part")) or "") if len(w) > 2 and not molecule_name(w)]
        found = [m.start() for w in words for m in re.finditer(re.escape(w), low) if m.start() >= cursor]
        guess = min(found) / max(1, len(low)) * seconds - 0.2 if found and low else seconds * (0.1 + 0.7 * i / n)
        if found:
            cursor = min(found) + 1
        at = min(max(0.3, guess, last + 1.2) if word is None else max(0.3, word), max(0.3, seconds - 1.6))
        act["at"] = round(at, 2)
        # the player names a part on screen only when the line says its name, and never when the form says not to
        act["named"] = act.get("named") is not False and any(says_name(low, w) for w in words)
        last = at
        out.append(act)
    return out


def framed_acts(acts: list, states: dict, step_at: list, start: int, target: int) -> list:
    """An act on a part of a story frame (its state) that the line does not name comes just after that frame appears
    (Claude's fresh gold film of 11.6.3a: Mitchell's hand pushed before his "no" frame was on the screen)."""
    if not step_at:
        return acts
    times, j = {}, start
    for k, at in enumerate(step_at):
        j += 1 if target > j else -1
        times[j] = at if at is not None else 0.4 + 0.52 * k
    out = []
    for act in acts:
        state = states.get(act.get("part")) or 0
        if state in times and not act.get("named"):
            act = dict(act, at=round(max(float(act.get("at") or 0), times[state] + 0.6), 2))
        out.append(act)
    return out


KEEPS_COMING = ("light", "drop", "water")    # light keeps falling, rain and water keep flowing: these may repeat


def _path_length(points) -> float:
    pts = [p for p in points or [] if isinstance(p, (list, tuple)) and len(p) >= 2]
    return sum(math.hypot(float(b[0]) - float(a[0]), float(b[1]) - float(a[1])) for a, b in zip(pts, pts[1:]))


def held(moves: list, seconds: float) -> list:
    """A move that would end long before its sentence does keeps flowing until the sentence ends (``hold``), then fades;
    it does not stay on into the next sentence the way ``loop`` does. The Q14 review: H+ flows of about 2 seconds stopped
    in sentences of 8 to 13 seconds, leaving a still picture.

    One thing on a trip to a named place (count 1, a real path, ``to`` set, not carried, not light or water) is not a
    flow: held, an electron going to PQ hopped two or three times and read as two or three electrons, an H+ taken by PQ as
    three H+ (the brain test of 3 December 2026: film B's lines 11-16, 27 and 36, which the VM Claude's own review of film
    A had found by eye). It goes once instead, slowed to 60 % of its sentence. The golden film of 11.6.3a has no such
    trip, so it plays as before. A thing that comes to stay (``stay``: H⁺ gathering in the lumen, job k6) goes once too."""
    out = []
    for move in moves:
        move = dict(move)
        count = max(1, min(12, int(move.get("count") or 1)))
        ms = max(800.0, float(move.get("ms") or 2400))
        if move.pop("pahunche", None):             # it has to be there for what comes next on its line (bie/brain/tasveer_karo.py)
            out.append(move)
            continue
        if not move.get("loop") and ms * (1 + 0.85 * (count - 1) / count) < 0.6 * seconds * 1000:
            if count == 1 and (str(move.get("to") or "").strip() or move.get("stay")) and move.get("what") not in KEEPS_COMING \
                    and not move.get("by") and _path_length(move.get("points")) > 4:
                move["ms"] = int(round(0.6 * seconds * 1000))
            else:
                move["hold"] = True
        out.append(move)
    return out


def in_time(moves: list, seconds: float) -> list:
    """A thing gets where its line puts it while the line is still on (part 6, step 4; the placement check of k18's L24
    and b2's L11: an H⁺ the line drops into the lumen was still in the membrane when the next line began, its trip
    4.8 s from its word in a line of that length): a trip that would end after its line's voice ends is made to end 0.2 s
    before. A flow that loops or is held stays as it is."""
    out = []
    for move in moves:
        move = dict(move)
        if not move.get("loop") and not move.get("hold") and move.get("how") != "jag":
            at = float(move.get("at") if move.get("at") is not None else 0.3)
            ms = float(move.get("ms") or 2400)
            count = max(1, min(12, int(move.get("count") or 1)))
            if move.pop("jaldi", None):                                   # the fixed form on a painting: where its word is among the line's last, it sets out a little before it, or it is not seen at all (11.10.4c line 5: the fresh air that the shut door stops)
                at = max(0.1, min(at, seconds - 0.2 - float(move.get("der") or 0) - min(ms, 1500.0) / 1000 * (1 + 0.85 * (count - 1) / count)))
                move["at"] = round(at, 2)
            last = at + ms / 1000 * (1 + 0.85 * (count - 1) / count)       # the last of a few leaves a little later
            if last > seconds - 0.2 and seconds - 0.2 - at > 0.8:
                move["ms"] = int(round(max(800.0, (seconds - 0.2 - at) * 1000 / (1 + 0.85 * (count - 1) / count))))
        out.append(move)
    return out


WAKE_REACH = 8.0          # a move that ends this near where a waking thing starts is what wakes it
WAKE_SEEN = 0.5           # the waking thing is seen asleep at least this long (s) before it is hit ...
WAKE_ASLEEP = 1.1         # ... and comes up to this long before, if nothing hits it in between
WAKE_AFTER = 2.2          # after the hit (s): the jolt, the crouch, the leap and a flight the eye can follow


def woken(moves: list) -> list:
    """A thing that wakes (``how`` "jag", part 6) wakes when what wakes it gets there (Navin, 12 December 2026, on step
    3's video: "activation dikhana jagana thoda sa aur effect ho sakta hai"; Claude's own check of it: on k18's L18 the
    electron leapt the moment it came, before the light that wakes it had reached it). What wakes it is the line's
    other move that ends where it starts; it hits at the end of its trip, and a held move again at the end of every
    trip. The waking thing comes a little before it is hit (seen asleep, up to WAKE_ASLEEP, with no hit in between),
    ``wake`` is the share of its trip it sleeps, and the trip is long enough for WAKE_AFTER after the hit. Times are the
    page's own (word_times, then held); a waking thing that nothing reaches keeps the player's short sleep."""
    out = [dict(m) for m in moves]
    for move in out:
        pts = move.get("points") or []
        if move.get("how") != "jag" or len(pts) < 2:
            continue
        begin = float(move.get("at") if move.get("at") is not None else 0.3)
        hits = []
        for m in out:
            q = m.get("points") or []
            if m is move or m.get("loop") or len(q) < 2 or math.dist(q[-1], pts[0]) > WAKE_REACH:
                continue
            at, trip = float(m.get("at") if m.get("at") is not None else 0.3), max(0.8, float(m.get("ms") or 2400) / 1000)
            hits.append(at + trip)
            while m.get("hold") and hits[-1] < begin + WAKE_SEEN + 1e-6:
                hits.append(hits[-1] + trip)
        later = [h for h in hits if h >= begin + WAKE_SEEN - 1e-6]
        if not later:
            continue
        hit = min(later)
        before = [h for h in hits if h < hit - 1e-6]
        start = max(0.3, min(begin, hit - WAKE_ASLEEP), max(before, default=0.0) + 0.05)
        ms = max(float(move.get("ms") or 2400), (hit - start + WAKE_AFTER) * 1000)
        move["at"] = round(start, 2)
        move["ms"] = int(round(ms))
        move["wake"] = round((hit - start) * 1000 / ms, 3)
    return out


def take_molecules(film) -> None:
    """The kit takes a film's own molecules (``film["molecules"]``: a chhaya's molecules drawn from their smiles by
    chhaya_film, 21 December 2026), so its page draws them and its checks know them; the kit's own stay as they are."""
    SAID_NAMES.clear()
    if isinstance(film, dict) and isinstance(film.get("said"), dict):
        SAID_NAMES.update({str(k): [str(x) for x in v] for k, v in film["said"].items() if isinstance(v, list)})
    if isinstance(film, dict) and isinstance(film.get("molecules"), dict):
        for name, entry in film["molecules"].items():
            if isinstance(entry, dict) and entry.get("parts"):
                KIT["molecules"].setdefault(str(name), entry)


def kit_for(shots: list) -> dict:
    """Only the kit molecules this film uses (the page stays small), with the element colours."""
    used = set()
    for shot in shots:
        for sentence in shot.get("sentences") or []:
            used.update(m.get("what") for m in [*(sentence.get("moves") or []), *(sentence.get("dher") or []), *(sentence.get("raftaar") or []), *[dict(what=q) for h in sentence.get("hote") or [] for q in hote_hue.cheezein(h)]])
            for react in sentence.get("reacts") or []:
                used.update(x.get("what") for x in (react.get("inputs") or []) + (react.get("outputs") or []))
            for cycle in sentence.get("cycles") or []:
                for station in cycle.get("stations") or []:
                    used.update([station.get("becomes")] + list(station.get("takes") or []) + list(station.get("gives") or []))
            used.update(a.get("rider") for a in sentence.get("acts") or [] if a.get("rider"))
    mine = {k: v for k, v in KIT["molecules"].items() if k in used}
    changing = [change.get(side) or {} for shot in shots for sentence in shot.get("sentences") or []      # drawn from their own atoms
                for change in (sentence.get("badle") or []) + (sentence.get("milao") or []) for side in ("a", "b")]
    return {"elements": KIT["elements"], "molecules": mine, "goli": goli.balls(KIT["elements"], [*mine.values(), *changing])}


def html(data: dict, template: str) -> str:
    from . import film_almaari
    from .studio_marks import with_marks
    from .studio_voice import with_player_voice
    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    return film_almaari.with_libs(with_marks(with_player_voice(template)).replace("/*__FILM__*/null", blob, 1), data)


TALL_TEMPLATE = Path(__file__).with_name("studio_tall.html")


def tall_html(page: str, title: str) -> str:
    """The page that plays a film for a phone held upright (every screen, Navin, 9 December 2026): the film page ``page``
    (a file name beside it) twice, the whole picture above and close up below, the line's words under both."""
    import html as _html
    from urllib.parse import quote
    from .studio_marks import with_marks
    return (with_marks(TALL_TEMPLATE.read_text(encoding="utf-8")).replace("__PAGE__", quote(page))
            .replace("__TITLE__", _html.escape(title)))


UNTAUGHT = re.compile(r"^book line B(\d+) is not taught: ")


def taught_elsewhere(line_text: str, films: list) -> dict | None:
    """A book line that one part of a heading's film leaves untaught, found in another part of the same heading (job p4,
    30 November 2026: 11.6.3b was refused 5 rounds for "The chemiosmotic hypothesis has been put forward to explain the
    mechanism", which part a teaches). A sentence there must speak at least two of the line's key words (one, for a line
    of one) and at least half of its long ones (8 letters or more: the specific words). ``films`` is [(film id, film)].
    Returns {"qid", "roman"} or None."""
    words = _content_words(line_text)
    if not words:
        return None
    long = {w for w in words if len(w) >= 8}
    for qid, film in films:
        for _where, _shot, sentence in _sentences(film if isinstance(film, dict) else {}):
            said = words & _spoken_words(sentence.get("roman") or "")
            if len(said) >= min(2, len(words)) and len(said & long) * 2 >= len(long):
                return {"qid": qid, "roman": sentence.get("roman") or ""}
    return None


def heading_lines(parts: list) -> dict:
    """The book lines each part of one heading's film does not teach (no sentence lists them in ``teaches``) but another
    part of the heading does (``taught_elsewhere``). ``parts`` is [(film id, film, book lines)]; returns
    {film id: [{"line", "text", "qid", "roman"}]}."""
    out = {}
    for qid, film, lines in parts:
        claimed = {n for _w, _s, sentence in _sentences(film if isinstance(film, dict) else {})
                   for n in sentence.get("teaches") or [] if isinstance(n, int)}
        others = [(o, f) for o, f, _l in parts if o != qid]
        for n, line in enumerate(lines or [], 1):
            if n in claimed:
                continue
            found = taught_elsewhere(line.get("text") or "", others)
            if found:
                out.setdefault(qid, []).append(dict(found, line=n, text=line.get("text") or ""))
    return out


def coverage(film: dict, question: dict) -> dict:
    """Which film sentences teach each book line, what goes beyond the book, and the sentences that only join the story."""
    lines = question.get("book_lines") or []
    taught, beyond, bridges = {line["n"]: [] for line in lines}, [], []
    for _where, shot, sentence in _sentences(film if isinstance(film, dict) else {}):
        said = {"shot": shot.get("title") or shot.get("id") or "", "roman": sentence.get("roman") or "",
                "part": sentence.get("part") or ""}
        ns = [n for n in sentence.get("teaches") or [] if n in taught]
        for n in ns:
            taught[n].append(said)
        if (sentence.get("beyond") or "").strip():
            beyond.append(dict(said, note=sentence["beyond"].strip()))
        if not ns:
            bridges.append(said)
    unknown = []
    if question.get("chapter_terms"):
        for _where, _shot, sentence in _sentences(film if isinstance(film, dict) else {}):
            unknown += [t for t in studio_terms.unknown_terms(sentence.get("roman") or "", question["chapter_terms"])
                        if t not in unknown]
    rows = [{"n": line["n"], "page": line.get("page", ""), "text": line["text"], "film": taught[line["n"]]} for line in lines]
    parts = {}
    for _where, _shot, sentence in _sentences(film if isinstance(film, dict) else {}):
        if sentence.get("part") in PARTS:
            parts[sentence["part"]] = parts.get(sentence["part"], 0) + 1
    return {"rows": rows, "taught": sum(1 for r in rows if r["film"]), "total": len(rows), "beyond": beyond,
            "bridges": bridges, "unknown_terms": unknown, "parts": parts}


def coverage_page(film: dict, question: dict, *, chapter: str = "") -> str:
    """The NCERT-to-film page for Navin (a review page: it never reaches the learner's screen). Each book line with its
    printed page and the film sentences that teach it, then what the film says beyond the book."""
    import html as _h
    c = coverage(film, question)
    e = _h.escape
    pages = sorted({r["page"] for r in c["rows"] if r["page"]}, key=lambda p: (len(p), p))
    rows = []
    for r in c["rows"]:
        said = "".join(f'<li><span class="shot">{e(s["shot"])}</span> {e(s["roman"])}</li>' for s in r["film"])
        mark = '<b class="ok">✓</b>' if r["film"] else '<b class="no">✗ nahi padhaya</b>'
        rows.append(f'<tr><td class="pg">{e(r["page"])}</td><td class="book">{e(r["text"])}</td>'
                    f'<td>{mark}<ul>{said}</ul></td></tr>')
    tag = lambda s: f'<span class="part">{e(PART_NAMES.get(s.get("part"), ""))}</span> ' if s.get("part") in PART_NAMES else ""
    extra = "".join(f'<li>{tag(b)}{e(b["roman"])}<div class="note">{e(b["note"])}</div></li>' for b in c["beyond"]) or "<li>Kuch nahi.</li>"
    joins = "".join(f'<li>{tag(b)}<span class="shot">{e(b["shot"])}</span> {e(b["roman"])}</li>' for b in c["bridges"]) or "<li>Kuch nahi.</li>"
    shape = " · ".join(f"{PART_NAMES[p]}: {c['parts'][p]}" for p in PARTS if c["parts"].get(p))
    shape = f'<p class="sum">Film ka dhaancha: {e(shape)}</p>' if shape else ""
    terms = (f'<p class="sum">Kitab se bahar ke shabd (sirf jaankari, film inse rukti nahi): '
             f'{e(", ".join(c["unknown_terms"]))}</p>' if c["unknown_terms"] else "")
    title = f'{question.get("id", "")} · {question.get("question", "")}'
    return f"""<!doctype html><html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>NCERT aur film</title><style>
:root{{--bg:#f7f5ef;--ink:#1d2326;--soft:#5d676b;--line:#ddd8cc;--ok:#1d7a46;--no:#b3261e;--card:#fff}}
@media (prefers-color-scheme:dark){{:root{{--bg:#111719;--ink:#e8ecea;--soft:#9aa6a8;--line:#2a3538;--ok:#5cc98a;--no:#ff8a80;--card:#182023}}}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,sans-serif}}main{{max-width:980px;margin:0 auto;padding:16px}}
h1{{font-size:1.25rem;margin:.2em 0}}h2{{font-size:1.05rem;margin:1.4em 0 .4em}}.sum{{color:var(--soft)}}
table{{width:100%;border-collapse:collapse;background:var(--card)}}td{{border-top:1px solid var(--line);padding:8px;vertical-align:top}}
td.pg{{white-space:nowrap;color:var(--soft);width:3em}}td.book{{width:45%}}ul{{margin:.3em 0 0;padding-left:1.1em}}.shot{{color:var(--soft);font-size:.85em}}
.ok{{color:var(--ok)}}.no{{color:var(--no)}}.note{{color:var(--soft);font-size:.9em}}.warn{{color:var(--no)}}
.part{{display:inline-block;font-size:.75em;border:1px solid var(--line);border-radius:6px;padding:0 5px;color:var(--soft)}}
@media (max-width:640px){{td{{display:block;width:auto!important;border-top:none}}tr{{display:block;border-top:1px solid var(--line);padding:6px 0}}}}
</style></head><body><main>
<p class="sum">BIE · {e(chapter)} · review page (learner ko nahi dikhta)</p>
<h1>{e(title)}</h1>
<p><b>{c["taught"]} / {c["total"]}</b> NCERT lines film mein padhayi gayi · NCERT page {e(", ".join(pages))}</p>{shape}{terms}
<table>{"".join(rows)}</table>
<h2>NCERT se bahar ki baat (BIE ne samjhane ke liye joda)</h2><ul>{extra}</ul>
<h2>Baaki lines (sawaal, pehle ki baat, kahan kaam aata hai; inmein koi NCERT line nahi)</h2><ul>{joins}</ul>
</main></body></html>"""


# --- labels placed on the picture they label (Navin's Q14 review, 20 November 2026: "stroma aur lumen dono pins left ke
# green granum stack par lag gaye", "facilitated diffusion pin right lipid bilayer par hai"). The maker writes every point
# before the picture exists, so the image model draws structures elsewhere. After each picture is made, a vision call sees
# it and moves each point onto the structure or route it names; the labels and the story do not change.

PLACE_INSTRUCTIONS = """You are BIE's layout checker for a teaching film. You see ONE picture of the film and the list of
things BIE will draw over it while the narration plays: labels (each with one point), arrows and moving paths (several
points in order), reactions (where they happen, where the inputs come from, where the products go), wheels (their
centre), camera targets and the point the next shot dives into. BIE wrote these points before the picture existed, so
some sit on the wrong structure. For every item give the points where it really belongs in THIS picture, x and y in
percent of the picture's width and height (0, 0 = top left): a label's point on the very structure it names (not on a
neighbour), a path along the real route through the real structures with the same number of points, a reaction where
the named part is, a camera target on the part the sentence talks about, the dive point on the structure the next shot
shows close up. Keep a point that is already right; keep labels 3 to 97; two labels of one sentence never point at the
same spot (a part inside another, such as the lumen inside a thylakoid, gets its own inner space). visible is false only
when the named structure is not in the picture at all.
BIE will also cut some parts out of the picture and move them (listed under "parts", with their name and how they were
meant to look). For each part give: inside, 2 to 5 points well inside the part itself (on its body, not on its edge,
spread over it; for a molecule drawn as separate balls, one point on each ball or group); outside, 1 to 3 points on the
neighbours that touch the part but are not it ([] when nothing touches it); box, [x0, y0, x1, y1] tight around the part
alone; visible false (and inside, outside, box []) when the part is not in the picture. Answer with the JSON object only."""

PLACE_SCHEMA = _obj({"items": _arr(_obj({"id": S, "points": _arr(_arr(N)), "visible": B})),
                     "parts": _arr(_obj({"id": S, "inside": _arr(_arr(N)), "outside": _arr(_arr(N)), "box": _arr(N),
                                         "visible": B}))})


def place_items(shot: dict, next_shot: dict | None = None) -> list:
    """Every point drawn over this shot's picture, as {id, what, said, points, set}; ``set`` writes corrected points back."""
    items = []

    def add(iid, what, said, points, setter, miss=None):
        items.append({"id": iid, "what": what, "said": said, "points": [list(map(float, p)) for p in points], "set": setter,
                      **({"miss": miss} if miss else {})})

    for k, s in enumerate(shot.get("sentences") or []):
        said = s.get("roman") or ""
        for j, p in enumerate(s.get("pins") or []):
            # a label whose thing the picture does not show becomes a word card, never a ring on an empty place (review
            # task A3, Navin's note on g1: words stuck on empty places)
            add(f"s{k}.pin{j}", f"label '{p.get('label')}'", said, [[p.get("x", 50), p.get("y", 50)]],
                lambda pts, p=p: p.update(x=pts[0][0], y=pts[0][1]), miss=lambda p=p: p.update(card=True))
        for j, a in enumerate(s.get("arrows") or []):
            add(f"s{k}.arrow{j}", f"arrow {a.get('label') or ''}".strip(), said, a.get("points") or [],
                lambda pts, a=a: a.update(points=pts))
        for j, m in enumerate(s.get("moves") or []):
            add(f"s{k}.move{j}", f"path of the moving {m.get('what')}", said, m.get("points") or [],
                lambda pts, m=m: m.update(points=pts))
        for j, g in enumerate(s.get("grows") or []):
            add(f"s{k}.grow{j}", f"growing line {g.get('label') or ''}".strip(), said, g.get("points") or [],
                lambda pts, g=g: g.update(points=pts))
        for j, r in enumerate(s.get("reacts") or []):
            add(f"s{k}.react{j}.at", f"where the reaction {r.get('label') or ''} happens".replace("  ", " "), said,
                [r.get("at") or [50, 50]], lambda pts, r=r: r.update(at=pts[0]))
            for i, x in enumerate(r.get("inputs") or []):
                add(f"s{k}.react{j}.in{i}", f"where {x.get('what')} comes from", said, [x.get("from") or [10, 50]],
                    lambda pts, x=x: x.update({"from": pts[0]}))
            for i, x in enumerate(r.get("outputs") or []):
                add(f"s{k}.react{j}.out{i}", f"where the product {x.get('what')} goes", said, [x.get("to") or [90, 50]],
                    lambda pts, x=x: x.update(to=pts[0]))
        for j, c in enumerate(s.get("cycles") or []):
            add(f"s{k}.cycle{j}", f"centre of the wheel {c.get('label') or ''}".strip(), said, [[c.get("x", 50), c.get("y", 50)]],
                lambda pts, c=c: c.update(x=_within(pts[0][0], c.get("rx")), y=_within(pts[0][1], c.get("ry"))))
        for j, f in enumerate(s.get("fuses") or []):
            add(f"s{k}.fuse{j}", f"where two parts become {f.get('label')}", said, [[f.get("x", 50), f.get("y", 50)]],
                lambda pts, f=f: f.update(x=pts[0][0], y=pts[0][1]))
        for j, e in enumerate(s.get("effects") or []):
            if e.get("type") in ("glow", "spin") and all(k in e for k in ("x0", "x1", "y0", "y1")):
                kind = "the turning part (a spin)" if e["type"] == "spin" else "the glowing part"
                add(f"s{k}.effect{j}", f"centre of {kind} this sentence talks about", said,
                    [[(e["x0"] + e["x1"]) / 2, (e["y0"] + e["y1"]) / 2]],
                    lambda pts, e=e: e.update(x0=e["x0"] + pts[0][0] - (e["x0"] + e["x1"]) / 2,
                                              x1=e["x1"] + pts[0][0] - (e["x0"] + e["x1"]) / 2,
                                              y0=e["y0"] + pts[0][1] - (e["y0"] + e["y1"]) / 2,
                                              y1=e["y1"] + pts[0][1] - (e["y0"] + e["y1"]) / 2))
        names = {p.get("id"): p.get("name") for p in (shot.get("visual") or {}).get("parts") or [] if isinstance(p, dict)}
        for j, a in enumerate(s.get("acts") or []):
            if a.get("do") in TOWARD and _point(a.get("toward")):
                where = {"open": "the point the part opens away from (the centre it closes onto)",
                         "tight": "the point the part closes onto", "stick": "the point the part slides to and joins",
                         "suck": "the part's opening that pulls the molecule in",
                         "grab": "the point where the part closes on the molecule it holds",
                         "carry": "where the part lets the molecule go, just past its far side (the side the molecule "
                                  "is carried to, such as the lumen below a proton pump)",
                         "leave": "where the part goes as it leaves", "arrive": "where the part comes in from"}[a["do"]]
                add(f"s{k}.act{j}", f"{where}: part '{names.get(a.get('part'), a.get('part'))}'", said, [a["toward"]],
                    lambda pts, a=a: a.update(toward=pts[0]))
        z = s.get("zoom") or {}
        if float(z.get("scale") or 1) > 1.05:
            add(f"s{k}.zoom", "camera target: the part this sentence talks about", said, [[z.get("x", 50), z.get("y", 50)]],
                lambda pts, z=z: z.update(x=pts[0][0], y=pts[0][1]))
    dive = (next_shot or {}).get("dive") or {}
    if next_shot and dive.get("x", -1) != -1:
        what = f"the point the next shot dives into: {next_shot.get('place') or next_shot.get('title') or ''}: " + \
               ((next_shot.get("visual") or {}).get("image_prompt") or "")[:220]
        add("dive", what, "", [[dive.get("x", 50), dive.get("y", 50)]], lambda pts, d=dive: d.update(x=pts[0][0], y=pts[0][1]))
    return items


def acted_parts(shot: dict) -> list:
    """The parts of this shot's picture that some sentence acts on: the ones worth cutting."""
    acted = {a.get("part") for s in shot.get("sentences") or [] for a in s.get("acts") or []}
    acted |= {m.get("by") for s in shot.get("sentences") or [] for m in s.get("moves") or [] if m.get("by")}   # E3 carriers
    acted |= {a.get("with_part") for s in shot.get("sentences") or [] for a in s.get("acts") or [] if a.get("with_part")}
    acted |= {p.get("id") for p in (shot.get("visual") or {}).get("parts") or [] if isinstance(p, dict) and p.get("hide")}
    acted |= {(shot.get("patri") or {}).get("part")} - {None}      # a car that runs by energy has no act of a line, and is cut all the same (bie/brain/patri.py)
    if (shot.get("visual") or {}).get("type") not in ("photo", "cutaway"):
        return []
    return [p for p in (shot.get("visual") or {}).get("parts") or [] if isinstance(p, dict) and p.get("id") in acted]


def place_messages(items: list, image_part: dict, parts: list = (), earlier: list = ()) -> list:
    listed = [{k: v for k, v in it.items() if k not in ("set", "miss")} for it in items]
    text = ("The picture is attached. The items BIE will draw over it, with the points BIE guessed:\n"
            + json.dumps(listed, ensure_ascii=False))
    if parts:
        text += ("\nThe parts BIE will cut out and move:\n"
                 + json.dumps([{"id": p.get("id"), "name": p.get("name"), "looks": p.get("looks")} for p in parts],
                              ensure_ascii=False))
    if earlier:
        text += ("\nAn earlier picture of this film showed parts of the same name; where they were and how they looked "
                 "there (a guide to finding them, not their place here: point at what THIS picture shows):\n"
                 + json.dumps(list(earlier), ensure_ascii=False))
    return [{"role": "system", "content": PLACE_INSTRUCTIONS},
            {"role": "user", "content": [{"type": "text", "text": text}, image_part]}]


def _within(centre, radius) -> float:
    """A wheel's centre moved by looking keeps its whole oval inside the picture (the first heading films, 23 November
    2026: the CF0 wheel was moved to x 80 with rx 20, off the picture's edge)."""
    r = float(radius or 0)
    return round(min(98.0 - r, max(2.0 + r, float(centre))), 1)


def apply_places(items: list, answer) -> dict:
    """Write the checker's points back where they are sound (same count, inside the picture); labels stay 3..97."""
    known = {it["id"]: it for it in items}
    moved, missing, refused = 0, [], 0
    for got in (answer or {}).get("items") or []:
        it = known.get(got.get("id"))
        pts = got.get("points")
        if not it or not isinstance(pts, list) or len(pts) != len(it["points"]) or not all(
                isinstance(p, list) and len(p) == 2 and all(isinstance(v, (int, float)) and 0 <= v <= 100 for v in p) for p in pts):
            refused += 1
            continue
        if ".pin" in it["id"]:
            pts = [[min(97.0, max(3.0, float(p[0]))), min(97.0, max(3.0, float(p[1])))] for p in pts]
        if [list(map(float, p)) for p in pts] != it["points"]:
            it["set"]([[round(float(v), 1) for v in p] for p in pts])
            moved += 1
        if got.get("visible") is False:
            missing.append(it["what"])
            if it.get("miss"):
                it["miss"]()
    return {"items": len(items), "moved": moved, "refused": refused, "missing": missing}


def pointed_parts(parts: list, answer) -> dict:
    """The checker's points for each part to cut, where they are sound: {id: {inside, outside, box}}; a part it could
    not see, or pointed at with no point inside the picture, is left out (the film plays it uncut)."""
    wanted = {p.get("id") for p in parts}
    found = {}
    for got in (answer or {}).get("parts") or []:
        pid = got.get("id")
        if pid not in wanted or got.get("visible") is False:
            continue
        inside = [list(map(float, q)) for q in got.get("inside") or [] if _point(q)][:6]
        outside = [list(map(float, q)) for q in got.get("outside") or [] if _point(q)][:4]
        box = got.get("box") or []
        box = [float(v) for v in box] if isinstance(box, list) and len(box) == 4 and all(
            isinstance(v, (int, float)) and 0 <= v <= 100 for v in box) and box[0] < box[2] and box[1] < box[3] else []
        if inside or box:
            found[pid] = {"inside": inside, "outside": outside, "box": box}
    return found


MOLECULE_WORDS = re.compile(r"\b(molecules?|ions?|atoms?|phosphates?)\b", re.I)


def _molecule_part(part: dict) -> bool:
    """A part that is a molecule (ADP + Pi, an ATP, an H+): cut from its points alone (bie/brain/picture_parts.py)."""
    words = {w.lower() for w in re.findall(r"[A-Za-z0-9+\-]+", _plain(f"{part.get('id') or ''} {part.get('name') or ''}"))}
    kit = {m.lower() for m in MOLECULES}
    return bool(words & kit) or bool(MOLECULE_WORDS.search(part.get("name") or ""))


def part_requests(shot: dict, pointed: dict) -> list:
    """What the cutter needs for each acted part the checker found: its points and box, whether it moves away from its
    place (so the picture needs a plate under it) and whether it is a molecule."""
    out = []
    for part in acted_parts(shot):
        got = (pointed or {}).get(part.get("id"))
        if not got:
            continue
        does = {a.get("do") for s in shot.get("sentences") or [] for a in s.get("acts") or [] if a.get("part") == part.get("id")}
        # a part that carries a molecule (a move ``by`` it) leaves its place too: with no plate under it, the picture's
        # own PQ stayed at home beside the carried one (film A of 11.6.3c, line 42: two PQs)
        carries = any(m.get("by") == part.get("id") for s in shot.get("sentences") or [] for m in s.get("moves") or [])
        out.append({"id": part["id"], "inside": got.get("inside") or [], "outside": got.get("outside") or [],
                    "box": got.get("box") or [], "moves": bool(does & set(UNCOVERS)) or carries or bool(part.get("hide")) or (shot.get("patri") or {}).get("part") == part.get("id"),
                    "molecule": _molecule_part(part),
                    **({"disc": True} if got.get("disc") else {}),
                    "state": max(0, int(part.get("state") or 0))})
    return out


def place(client, model: str, shot: dict, next_shot: dict | None, image_part: dict, earlier: list = ()) -> dict:
    """One vision call: move this shot's points onto its picture, and point at the parts to cut (``earlier``: where parts
    of the same name sat in an earlier picture, rule I2). A failed call keeps the maker's points (and cuts no part)."""
    items = place_items(shot, next_shot)
    parts = acted_parts(shot)
    if not items and not parts:
        return {"items": 0, "moved": 0, "refused": 0, "missing": [], "usage": {}}
    try:
        reply = client.chat(model=model, messages=place_messages(items, image_part, parts, earlier), schema=PLACE_SCHEMA)
        answer = parse(reply.get("content", ""))
        result = apply_places(items, answer)
        if parts:
            result["parts"] = pointed_parts(parts, answer)
        result["usage"] = reply.get("usage") or {}
    except Exception as exc:                          # the film still plays with the maker's points; the report says so
        result = {"items": len(items), "moved": 0, "refused": 0, "missing": [], "error": str(exc)[:160], "usage": {}}
    return result


def _part_key(part: dict) -> str:
    return " ".join(sorted(_tokens(part.get("name") or part.get("id") or "")))


def earlier_parts(film: dict, shot: dict, placed: dict) -> list:
    """Rule I2 (Navin, 29 November 2026): for a new picture of the same kind, the record tells how to cut, never pastes
    old pixels. For each part this shot will cut, the same-named part of the latest earlier picture the checker pointed
    at: its name, looks and box there, for the placement call to read as a guide."""
    wanted = {_part_key(p): p for p in acted_parts(shot)}
    out, seen = [], set()
    for other in reversed((film.get("shots") or [])[:(film.get("shots") or []).index(shot)] if shot in (film.get("shots") or []) else []):
        pointed = ((placed or {}).get(other.get("id")) or {}).get("parts") or {}
        for part in acted_parts(other):
            key = _part_key(part)
            got = pointed.get(part.get("id"))
            if key in wanted and key not in seen and got and got.get("box"):
                seen.add(key)
                out.append({"id": wanted[key].get("id"), "name": part.get("name"), "looks there": part.get("looks"),
                            "box there": got["box"], "picture": other.get("id")})
    return out


def parts_record(film: dict, placed: dict, report: dict) -> list:
    """Rule I2: a record of every picture's cut parts: what each is, where it sat, how it moves (turns on a cylinder,
    bends at a hinge, or the stiff jaw) and what it does in which line; one entry per picture with parts."""
    out = []
    for shot in film.get("shots") or []:
        parts = acted_parts(shot)
        if not parts:
            continue
        sid = shot.get("id")
        pointed = ((placed or {}).get(sid) or {}).get("parts") or {}
        rows = []
        for part in parts:
            pid = part.get("id")
            cut = ((report or {}).get("parts") or {}).get(f"{sid}.{pid}") or {}
            does = [{"line": k, "do": a.get("do"), "toward": a.get("toward") or []}
                    for k, s in enumerate(shot.get("sentences") or [], 1) for a in s.get("acts") or [] if a.get("part") == pid]
            does += [{"line": k, "do": "carries", "what": m.get("what")}
                     for k, s in enumerate(shot.get("sentences") or [], 1) for m in s.get("moves") or [] if m.get("by") == pid]
            how = cut.get("turns") and f"turns ({cut['turns']})" or ("bends at its hinge" if cut.get("bends") else "stiff")
            rows.append({"id": pid, "name": part.get("name"), "looks": part.get("looks"),
                         "box": cut.get("box") or (pointed.get(pid) or {}).get("box") or [],
                         "area": cut.get("area"), "cut": bool(cut) and not cut.get("problems"),
                         "moves": how, "does": does})
        out.append({"picture": sid, "parts": rows})
    return out


ACT_WORDS = {"turn": "ghoomta hai", "spin": "ghoomta rehta hai", "stop": "rukta hai", "open": "khulta hai",
             "loose": "dheela hota hai", "tight": "kasta hai (dabaav)", "squeeze": "dabta hai (sikudta, phir lautta)",
             "suck": "molecule ko andar kheenchta hai", "grab": "molecule ko pakad leta hai",
             "carry": "molecule ko pakadkar us paar chhodta hai",
             "stick": "khisak kar judta hai (jod par chamak)",
             "leave": "bahar nikal jaata hai", "arrive": "andar aata hai", "glow": "chamakta hai",
             "stretch": "spring jaisa khinchta hai, phir lautta hai"}


def acts_page(film: dict, report: dict | None = None, *, question: dict | None = None, chapter: str = "") -> str:
    """Navin's review page of the parts that move (routeS, 23 November 2026: "har film ke har asar ki suchi"): for every
    picture with parts, each part and whether BIE cut it, then each line with what happens to which part while it is
    said. A review page: it never reaches the learner's screen."""
    import html as _h
    e = _h.escape
    report = report or {}
    cut = report.get("parts") or {}
    blocks, total, shown = [], 0, 0
    for number, shot in enumerate(film.get("shots") or [], 1):
        sid = shot.get("id") or f"shot {number}"
        parts = [p for p in (shot.get("visual") or {}).get("parts") or [] if isinstance(p, dict)]
        if not parts:
            continue
        names = {p.get("id"): p.get("name") or p.get("id") for p in parts}
        rows = []
        for p in parts:
            got = cut.get(f"{sid}.{p.get('id')}")
            if got is None:
                state = '<b class="no">nahi kata (tasveer mein nahi mila)</b>' if report else '<span class="sum">—</span>'
            elif got.get("problems"):
                state = f'<b class="no">saaf nahi kata: {e("; ".join(got["problems"]))}</b>'
            else:
                state = f'<b class="ok">kata</b> <span class="sum">{got.get("area")}% tasveer</span>'
                shown += 1
            total += 1
            rows.append(f'<li><b>{e(str(p.get("name")))}</b> <span class="sum">({e(str(p.get("looks") or ""))})</span> · {state}</li>')
        lines = []
        for k, sentence in enumerate(shot.get("sentences") or [], 1):
            acts = sentence.get("acts") or []
            what = "; ".join(f"{names.get(a.get('part'), a.get('part'))} {ACT_WORDS.get(a.get('do'), a.get('do'))}"
                             + (f" ({a.get('turns'):+g}°)" if a.get("do") == "turn" else "")
                             + (f", savaar {a.get('rider')}" if a.get("rider") else "") for a in acts)
            lines.append(f'<tr><td class="pg">{k}</td><td>{e(sentence.get("roman") or "")}</td>'
                         f'<td>{e(what) if what else "<span class=sum>—</span>"}</td></tr>')
        blocks.append(f'<h2>{e(sid)} · {e(shot.get("title") or "")}</h2><ul>{"".join(rows)}</ul>'
                      f'<table><tr><td class="pg">#</td><td><b>Line</b></td><td><b>Kya hilta hai</b></td></tr>{"".join(lines)}</table>')
    body = "".join(blocks) or "<p>Is film mein koi hissa nahi hilta.</p>"
    title = f'{(question or {}).get("id", "")} · {(question or {}).get("question", film.get("title", ""))}'
    return f"""<!doctype html><html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Hilte hisse</title><style>
:root{{--bg:#f7f5ef;--ink:#1d2326;--soft:#5d676b;--line:#ddd8cc;--ok:#1d7a46;--no:#b3261e;--card:#fff}}
@media (prefers-color-scheme:dark){{:root{{--bg:#111719;--ink:#e8ecea;--soft:#9aa6a8;--line:#2a3538;--ok:#5cc98a;--no:#ff8a80;--card:#182023}}}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,sans-serif}}main{{max-width:980px;margin:0 auto;padding:16px}}
h1{{font-size:1.25rem;margin:.2em 0}}h2{{font-size:1.05rem;margin:1.4em 0 .4em}}.sum{{color:var(--soft)}}
table{{width:100%;border-collapse:collapse;background:var(--card)}}td{{border-top:1px solid var(--line);padding:8px;vertical-align:top}}
td.pg{{white-space:nowrap;color:var(--soft);width:2em}}.ok{{color:var(--ok)}}.no{{color:var(--no)}}ul{{padding-left:1.1em}}
</style></head><body><main><p class="sum">{e(chapter)} · review page (learner ko nahi dikhta)</p><h1>Hilte hisse: {e(title)}</h1>
<p class="sum">Tasveeron se kate hisse: {shown} / {total}</p>{body}</main></body></html>"""

