"""The film form written by code from a heading's chhaya (padav 4, 7 December 2026).

Job cf4 (7 December 2026) gave the AI film maker the chhaya of 11.6.3a: it kept the chhaya's worlds, but its plan step
still took 28.7 minutes, 70 turns and 180 k output tokens, because its time goes into writing the film form (every
place, timing and effect) and passing BIE's checks. The sawaal-suchi was made so that "BIE's code, not an AI's guess,
decides what a film shows" (Navin, 5 December 2026: "kya dikhana hai perfect ... ai ka andaja completely kam"); its
``code`` columns say what each kaam, shape and kriya shows. This module is that code.

In:
* the chhaya (``bie.line-tags/1``): per line kaam, shape, duniya, cheezein, kriya with shabd, raasta, badlaav, dekhna;
* the maps (``bie.world-map/1``): per world its picture and where each place and thing of the chhaya sits in it
  (``at``: name -> [x, y] percent, or a list of points for a stretch such as the electron chain), its people (face,
  mouth), cut parts (id, name, looks, box), background flow, boxes (a room's air) and levels (a dam's water);
* the script's lines (roman, and voice in Devanagari when it is known).

Out: BIE's film form (``studio_film.SCHEMA``): one shot per run of lines in one world, every line's moves, reacts,
pins, cards, big words, sketches, effects, acts, sounds and camera, decided by the tables below. The quoted words of
``dekhna`` (card "...", bade shabd "...", label "...", bubble "...") are the writer's own screen words and are used as
written. What a line needs and the tables cannot give is listed in ``report["gaps"]``, never guessed.

The maps are the one thing still read off a picture (today by a person or an AI looking once at each picture, not by a
70-turn session); everything else is code.
"""
from __future__ import annotations

import collections
import copy
import math
import re

from . import bole_ginti, bole_naam, film_frame, hote_hue, kriya_kosh, samay, soch_badal, studio_film, tasveer_karo, vastu

MAP_SCHEMA = "bie.world-map/1"

# the chhaya's names for the things BIE's kit can draw and move (studio_film.ACTORS)
ACTORS = {"electron": "e-", "e-": "e-", "h+": "H+", "proton": "H+", "roshni": "light", "light": "light", "prakash": "light",
          "paani": "H2O", "h2o": "H2O", "atp": "ATP", "adp": "ADP", "pi": "Pi", "nadph": "NADPH", "nadp+": "NADP+",
          "o2": "O2", "oxygen": "O2", "co2": "CO2", "glucose": "glucose", "energy ki chingari": "spark",
          "chingari": "spark", "baandh ka paani": "water", "hydrogen atom": "H", "h": "H", "o": "O", "rubp": "RuBP",
          "3-pga": "3-PGA", "g3p": "G3P", "pep": "PEP", "pyruvate": "pyruvate", "oaa": "OAA", "malate": "malate"}
# a chhaya's own molecules (its vastu-kosh things with a smiles; 21 December 2026, Navin: "video dar video kaam kru hai
# na yaar"): their names, filled per film by ``chhaya_molecules``, so no chapter needs a list of names made by hand
CHHAYA_ACTORS: dict = {}
# words that say where or how much, never which thing ("upar", "taraf", "poora")
PLACE_COMMON = {studio_film._stem(w) for w in ("par", "hai", "hain", "mein", "bana", "bane", "banta", "banti", "jama", "aage", "teen", "judta", "molecule", "upar", "neeche", "andar", "bahar", "taraf", "side", "beech", "paas", "poora", "poori",
                                              "pehla", "pehle", "doosra", "doosre", "aakhri", "kam", "zyada", "ghar", "jagah",
                                              "hissa", "hisse", "wali", "wala", "wale", "kadam", "nishaan", "raasta", "raaste",
                                              "naam", "kone", "kona", "khaali", "bhari", "bada", "badi", "chhota", "chhoti")}
# a label that says something ("oxidation sirf O₂ se", "jalne ko O₂ chahiye") is not a thing's name, though it holds one
SAYING = re.compile(r"(?i)\b(se|sirf|hai|hain|nahi|mein|ko|liye|bina|chahiye|bant[aei]|hot[aei]|det[aei]|let[aei]|jalt[aei])\b")
_DRAWN: dict = {}                # smiles -> its drawing
HISAAB_KRIYA = ("judna", "tootna", "roop badalna")
# the words that name a kit thing in a line (kriya kosh: each clause's verb goes to the thing it names), and the
# things that take no manner (water keeps its stream; a needle's dot keeps its scale)
MANNER_NAMES = {}
for _name, _what in ACTORS.items():
    MANNER_NAMES.setdefault(_what, set()).add(_name)
MANNER_NAMES["H+"] |= {"h⁺"}
MANNER_NAMES["e-"] |= {"e⁻"}
NO_MANNER = {"water", "dot"}
# who speaks a feeling (part 6, step 3): the kit thing's own voice (studio_voice.CHARACTER_VOICES), or the wall's
CHARACTER = {"e-": "electron", "H+": "proton"}
FEEL_GAP = 4                    # never two feelings within four lines: the science is the meal, the feeling its masala
NO_FEELING = {"sawaal", "jawab", "exam", "galatfahmi", "matlab", "naya shabd"}   # nor where a word is the point
COLOUR = {"e-": "blue", "H+": "gold", "light": "gold", "spark": "gold", "water": "blue", "ATP": "gold", "ADP": "gold",
          "Pi": "gold", "NADPH": "gold", "NADP+": "gold", "H2O": "blue"}
# what a moving thing's vastu-kosh line says when it moves by itself
MOVES_ITSELF = re.compile(r"(?i)\b(chal\w*|beh\w*|gir\w*|ludhak\w*|ud\w*|aa\w*|jaat\w*|tair\w*|daud\w*|fail\w*|ghoom\w*)\b")
# a quote mark opens after no letter and closes before none: "Krebs' cycle ... Krebs' cycle" in one dekhna is not the
# quoted words " cycle ... Krebs" (12.6a, line 3: they stood on the screen as a word card, 21 December 2026)
QUOTED = re.compile(r"(?<!\w)[\"“”']([^\"“”']{1,60})[\"“”'](?!\w)")
SAYS_WORD = re.compile(r"(?i)\b(card|bade shabd|shabd|label|bubble|bole|teer|naksha)\b[^\"“”']{0,40}$")
# a machine's own sound before the water it moves (job cf5s's review, L42: a pump, not water)
SCENE_SOUND = (("pump", "pump"), ("paani", "water"), ("taaliyan", "applause"), ("taali", "applause"), ("bheed", "murmur"),
               ("aawaaz", "murmur"), ("toot", "glass"), ("nikal", "whoosh"), ("chamak", "chime"))
# what people in a story say back, in the golden's own words (vyakaran 8: a new idea gets a short bubble; 10: a crowd's
# praise or doubt in bubbles and voices after the teacher's line); used only when the writer quoted nothing for them
REACTIONS = ((re.compile(r"(?i)\b(nobel|prize|samman|puraskar|inaam)\b"), ("Badhaai ho!", "Bravo!"), "applause"),
             (re.compile(r"(?i)\b(nayi baat|naya vichaar|nayi soch|idea)\b"), ("Aha!",), ""),
             (re.compile(r"(?i)\b(nahi maani|nahi maana|inkaar)\b"), ("Nahi!", "Aisa kaise?"), "murmur"))
SAID = re.compile(r"(?i)\b(?:kaha|bole|boli|bola)\s+ki\s+(.+?)[.?!]*$")
AREA = re.compile(r"\b(stroma|lumen|ghol|bahar|andar|upar|neeche|kamra|hawa|cytoplasm|matrix|pani|paani)\b")
# what a product is always made of, when a line only says it was made ("sirf ATP bana")
MADE_OF = {"ATP": ("ADP", "Pᵢ"), "NADPH": ("NADP⁺",), "glucose": ("CO2",)}
# what joins on the stroma side of the thylakoid in the light reactions (the corner inset's "came", E4)
STROMA_SIDE = {"ADP", "Pi", "NADP+"}
# the carriers and small ions every cell keeps dissolved around its enzymes, by their plain names: an enzyme takes them
# from the space it stands in, whatever the picture has nearby
POOL = {"atp", "adp", "amp", "pi", "phosphate", "nad+", "nadh", "nadp+", "nadph", "fad", "fadh2", "coa", "h2o", "h+"}
GASES = {"co2", "o2"}
SPACE = re.compile(r"\b(stroma|lumen|matrix|cytoplasm|cytosol|intermembrane space|ghol)\b")
# a question on the screen, in any case ("'kahan?' aur 'kaise?'": job cf5's chhaya wrote them in small letters)
QUESTION = re.compile(r"(?i)\b(kis|kya|kaise|kahan|kyon|kyun|kab|kaun)\b")
# a raasta place that is no place of the picture: out of it, away from the thing ("electron ka badal → bahar")
OUTWARD = re.compile(r"(?i)^(bahar|baahar|bahar ki taraf|door|door tak)$")
# what light falls on in the light reactions (the light falls on the photosystems; the electron runs the roads)
LIGHT_TAKERS = re.compile(r"(?i)\b(ps ?i{1,2}|photosystem\w*|p ?680|p ?700|reaction cent\w*)\b")
# a thing made of grains BIE draws as a few dots ("dhuaan jaisi halki lehrein aur chhote kan")
GRAINS = re.compile(r"(?i)\bkan\b")
# the small mark a dekhna puts a ✕ on ("pankhe ke chhote nishaan par ✕"), as the almaari's icon (bie/brain/almaari/icons.json)
MARK_ICON = (("pankh", "wind"), ("hawa", "wind"), ("haath", "hand"), ("dhakk", "hand"), ("bijli", "zap"), ("aag", "flame"),
             ("suraj", "sun"), ("roshni", "sun"), ("chumbak", "magnet"), ("boond", "droplet"), ("ghadi", "clock"))
# a word of the line that says a judgement is right (where a ✓ lands)
RIGHT_WORD = re.compile(r"(?i)\b(sahi|theek|saabit|sach)\b")
# where the subtitle band begins, and the lowest a thing the learner must see may sit
BAND_TOP = 82.0
ONE_TRAVELLER = {"e-"}   # a thing a heading follows one at a time (the electron's journey); H⁺ and water come in crowds
RANG = (("baingani", "purple"), ("lavender", "purple"), ("neel", "blue"), ("laal", "red"), ("hara", "green"),
        ("safed", "white"), ("sunehr", "gold"), ("peel", "gold"))
# "X se Y tak": the two ends a teer, a thought or a slope runs between
FROM_TO = re.compile(r"(?i)\b([\w⁺₁₀ᵢ'+-]+(?:\s+[\w⁺₁₀ᵢ'+-]+){0,3}?)\s+se\s+([\w⁺₁₀ᵢ'+-]+(?:\s+[\w⁺₁₀ᵢ'+-]+){0,3}?)\s+tak\b")
POSTPOSITION = re.compile(r"(?i)\s+(?:par|pe|mein|ko|ke paas|ke upar|ke neeche|ki taraf)\s+")
CARRIED = re.compile(r"dhakel|dhakk|\bpush|le ja|\blekar\b|\bleke\b|uthaa|saath le|ke andar|dibbe mein|gaadi mein|"
                     r"train mein|\bcarr")          # a line that says one thing pushes or carries another
ANSWER_NEAR = 4                         # an answer this many lines after a board question takes it off the board
ASIDE_SCALES = ("roz", "lab")          # a story, an everyday example or an analogy is an aside from the science world
CARD_AT, CARD_Y = 50, 12
FIRST_ZOOM = {"x": 50, "y": 50, "scale": 1.0}


def norm(name) -> str:
    """A name as the maps and the chhaya both write it: lower case, sub- and superscripts as plain characters."""
    text = str(name or "").lower()
    for a, b in (("⁺", "+"), ("⁻", "-"), ("₁", "1"), ("₀", "0"), ("₂", "2"), ("ᵢ", "i"), ("₃", "3"), ("’", "'")):
        text = text.replace(a, b)
    return re.sub(r"\s+", " ", text).strip()


def bare(name) -> str:
    """The name without what stands in brackets ("PS I (P 700)" -> "ps i")."""
    return re.sub(r"\s*\([^)]*\)", "", norm(name)).strip()


def points_of(value) -> list:
    """A map entry as a list of points: [x, y] -> [[x, y]]; [[x, y], ...] stays."""
    if isinstance(value, (list, tuple)) and len(value) == 2 and all(isinstance(v, (int, float)) for v in value):
        return [[float(value[0]), float(value[1])]]
    if isinstance(value, (list, tuple)):
        return [[float(p[0]), float(p[1])] for p in value if isinstance(p, (list, tuple)) and len(p) == 2]
    return []


def find(world: dict, name) -> list:
    """Where a chhaya name sits in a world's picture: the map's own key, the same name without brackets, or the longest
    key one name holds inside the other ("electron kadi" for "kadi"); [] when the map does not have it."""
    at = world.get("at") or {}
    want, plain = norm(name), bare(name)
    if not want:
        return []
    keyed = {norm(k): v for k, v in at.items()}
    for key in (want, plain):
        if key in keyed:
            return points_of(keyed[key])
    bare_keyed = {bare(k): v for k, v in at.items()}
    if plain in bare_keyed:
        return points_of(bare_keyed[plain])
    # "lumen ke plus chinhon" is the map's "lumen ka plus chinhon", before any shorter key inside it ("lumen") is taken
    # (job b2, L31: ELECTRO flew to the lumen's middle, not onto its plus signs)
    ka = lambda s: re.sub(r"\b(?:ke|ki)\b", "ka", s)
    by_ka = {ka(k): v for k, v in keyed.items()}
    if ka(want) != want and ka(want) in by_ka:
        return points_of(by_ka[ka(want)])
    near = [k for k in keyed if len(k) >= 3 and (k in want or want in k)]
    if near:
        return points_of(keyed[max(near, key=len)])
    return []


def find_loose(world: dict, phrase) -> list:
    """A place named in running words ("upar ke paani", "blackboard par membrane", "Mitchell ke vichaar wale kagaz"):
    the words after the last postposition, with "ke" read as "ka", then the phrase's first words, longest first."""
    text = POSTPOSITION.split(" " + str(phrase or "").strip() + " ")[-1].strip()
    keyed = {norm(k): v for k, v in (world.get("at") or {}).items()}
    for name in (text, re.sub(r"(?i)\bke\b", "ka", text)):
        if norm(name) in keyed:
            return points_of(keyed[norm(name)])
    tail = re.search(r"(?i)\b(?:ka|ke|ki)\s+(\w+)$", text)
    if tail:
        # "ATP synthase ke sir": the one place that is somebody's "sir" (CF₁ ka sir), not ATP synthase's middle (job
        # cf5s's local look: CHEMI was written on the stalk, beside the screen word OSMOTIC)
        ends = [k for k in keyed if re.search(rf"\b(?:ka|ke|ki)\s+{re.escape(tail.group(1).lower())}$", k)]
        if len(ends) == 1:
            return points_of(keyed[ends[0]])
    for name in (text, re.sub(r"(?i)\bke\b", "ka", text)):
        got = find(world, name)
        if got:
            return got
    words = re.sub(r"(?i)\bke\b", "ka", text).split()
    for k in range(len(words) - 1, 0, -1):
        if words[k - 1].lower() in ("ka", "ki", "ke") or len(" ".join(words[:k])) < 3:
            continue
        got = find(world, " ".join(words[:k]))
        if got:
            return got
    return []


def colour_of(vastu: dict, default: str = "gold") -> str:
    said = norm(vastu.get("rang"))
    return next((c for w, c in RANG if w in said), default)


def centre(points: list) -> list:
    return [sum(p[0] for p in points) / len(points), sum(p[1] for p in points) / len(points)] if points else [50.0, 50.0]


def actor(name) -> str:
    """BIE's kit thing for a chhaya name, or "" when the kit has none: the kit's own names, then the chhaya's molecules
    (``chhaya_molecules``), a plural "fatty acids" as its "fatty acid"."""
    key, plain = norm(name), bare(name)
    for table in (ACTORS, CHHAYA_ACTORS):
        got = table.get(key) or table.get(plain) or (table.get(plain[:-1]) if plain.endswith("s") else "")
        if got:
            return got
    return str(name) if str(name or "") in studio_film.KIT["molecules"] else ""       # the kit's own key ("aspartate")


ELEMENTS = {"carbon": "C", "hydrogen": "H", "oxygen": "O", "nitrogen": "N", "phosphorus": "P", "sulphur": "S", "sulfur": "S"}


ELEMENT_OF = {"C": "carbon", "H": "hydrogen", "O": "oxygen", "N": "nitrogen", "P": "phosphorus", "S": "sulphur"}


def atoms_in(kit_name: str, element: str) -> int:
    """How many atoms of an element a kit molecule's own drawing has."""
    return sum(1 for q in (studio_film.KIT["molecules"].get(kit_name) or {}).get("parts") or [] if q[0] == "a" and q[1] == element)


MOL_SCALE = 2.2            # the player's: one kit unit in percent of the frame's width, at size 1
BODY, BODY_WIDE = 9.5, 16.0        # a molecule about as large as in the films Navin passed: across its body, and its longest


def body(kit_name: str) -> tuple:
    """(width, height) of a kit molecule at size 1, both in percent of the frame's width; (0, 0) for anything else."""
    parts = [q for q in (studio_film.KIT["molecules"].get(kit_name) or {}).get("parts") or [] if q[0] in ("a", "r")]
    if not parts:
        return 0.0, 0.0
    return tuple(MOL_SCALE * (max(q[k] + q[4] for q in parts) - min(q[k] - q[4] for q in parts)) for k in (2, 3))


def fit_size(kit_name: str, size: float, room: float = 1.0) -> float:
    """The size a molecule is drawn at: what was asked, but never so large that it covers the picture (12.6's and 12.2's
    films drew ATP and acetyl CoA at 22 % of the frame, over the places the line was about; in the passed films a
    molecule is about 11 % wide). ``room``: more for a molecule the line is only about."""
    w, h = body(kit_name)
    if not w:
        return size
    return round(min(size or 1.0, room * BODY / math.sqrt(w * max(h, 1.0)), room * BODY_WIDE / w), 2)


def atom_of(thing: dict) -> str:
    """The symbol of a vastu-kosh thing that is one atom ("Carbon", "Carbon atom", scale "kan"), "" for anything else
    ("Carbon ka dhaancha")."""
    m = re.fullmatch(r"(\w+)(?: atom| ka atom| parmanu)?", bare(thing.get("naam")))
    return ELEMENTS.get(m[1], "") if m and not thing.get("smiles") and str(thing.get("scale") or "") == "kan" else ""


def chhaya_molecules(chhaya: dict) -> dict:
    """The chhaya's molecules as kit things, and ``CHHAYA_ACTORS`` filled with their names: a molecule whose structure
    the kit already draws is the kit's (a chhaya's "Pyruvic acid" is the kit's pyruvate); any other is drawn from its
    smiles by RDKit (``molecule_real.drawing``) under its vastu-kosh name. Returns {kit name: kit entry} of the new ones,
    which the film carries (``film["molecules"]``) and the kit takes for the page and the checks
    (``studio_film.take_molecules``). A smiles RDKit cannot read or place stays a picture's thing."""
    from . import molecule_real
    CHHAYA_ACTORS.clear()
    kit = studio_film.KIT["molecules"]
    for old in [k for k, v in kit.items() if v.get("from") == "chhaya"]:
        del kit[old]               # the last film's molecules, under that film's names (many films in one process)
    same = {}
    for key, entry in kit.items():
        spelled = molecule_real.canonical(entry.get("smiles")) if entry.get("smiles") else ""
        if spelled:
            same.setdefault(spelled, key)
    made = {}
    for thing in chhaya.get("vastu_kosh") or []:
        # an atom the lines count or carry ("Carbon", "Carbon atom"): one ball of its element's colour. It had no smiles
        # and no kit entry, so 12.2's "6 carbon" was shown as six glucose (23 December 2026)
        name, symbol = str(thing.get("naam") or "").strip(), atom_of(thing)
        if symbol and not ACTORS.get(norm(name)) and not ACTORS.get(bare(name)):
            made[name] = {"tag": symbol, "name": name, "note": str(thing.get("asli_shakal") or ""),
                          "parts": [["a", symbol, 0.0, 0.0, 0.36]], "from": "chhaya"}
            CHHAYA_ACTORS[norm(name)] = name
    for thing in chhaya.get("vastu_kosh") or []:
        name, smiles = str(thing.get("naam") or "").strip(), str(thing.get("smiles") or "").strip()
        if not name or not smiles or ACTORS.get(norm(name)) or ACTORS.get(bare(name)):
            continue
        spelled = molecule_real.canonical(smiles)
        if spelled and spelled in same:
            key = same[spelled]
            CHHAYA_ACTORS[norm(name)] = key
            if kit[key].get("from") == "chhaya":     # drawn by an earlier write in this process: this film carries it
                made[key] = kit[key]                 # too (12.6's w11 films, 22 December 2026: film.json had none, so
            continue                                 # the checks in the next process did not know Sucrose or Glycerol)
        if not spelled:
            continue
        try:
            drawn = _DRAWN[smiles] = _DRAWN.get(smiles) or molecule_real.drawing(smiles)     # placed in 3D once a process
        except Exception:                           # RDKit could not place it: the picture shows it instead
            continue
        made[name] = {"tag": name, "note": str(thing.get("asli_shakal") or ""), **drawn, "from": "chhaya"}
        CHHAYA_ACTORS[norm(name)] = name
    for name, entry in made.items():
        kit.setdefault(name, entry)
    return made


def named_in(what: str, text: str) -> bool:
    """The line says this kit thing: its kit name, its key or its said-as words share a word with the line (the meeting
    check's own test, studio_film: "name every molecule as it meets")."""
    return studio_film.says(what, studio_film._tokens(text))


def heavy_atoms(what: str) -> int:
    """How many heavy atoms a kit thing has (its drawing's atoms that are not hydrogen); 1 for a particle."""
    parts = (studio_film.KIT["molecules"].get(what) or {}).get("parts") or []
    return max(1, sum(1 for p in parts if p and p[0] == "a" and p[1] != "H"))


def shown(what: str, count) -> int:
    """How many of a thing a meeting or a split shows for a count: all of a small molecule up to five, three of a
    middle one, two of a big one (a fat, acetyl CoA), so they do not lie on each other; "kai" shows three."""
    from . import molecule_hisaab
    n = molecule_hisaab.number(count) or 3
    size = heavy_atoms(what)
    return max(1, min(n, 5 if size <= 12 else 3 if size <= 30 else 2))


def molecule_count(count) -> int:
    """A hisaab's count as a number; 0 for "kai"."""
    from . import molecule_hisaab
    return molecule_hisaab.number(count)


UNIT_WORD = re.compile(r"(?:[a-z]{1,2}|km|cm)(?:[ /](?:s|h|m|kg)[⁻¹²³]*)?")       # "s", "m s⁻¹", "km/h": a unit points at nothing


def on_word(line_text: str, shabd: str) -> str:
    """The line's own word an action happens on: the chhaya's shabd if it is in the line, else its first word that is."""
    said = re.findall(r"(?<![\d.])\d+\.\d+", line_text or "")          # a whole number first: "0.1" is not the 0 of "4.0"
    for w in re.findall(r"\d+\.\d+", shabd or ""):
        if w in said:
            return w
    words = re.findall(r"[\w⁺₁₀ᵢ'-]+", line_text or "")
    lower = [w.lower() for w in words]
    for w in re.findall(r"[\w⁺₁₀ᵢ'-]+", shabd or ""):
        if w.lower() in lower:
            return words[lower.index(w.lower())]
    return ""


def spoken(line_text: str, label: str) -> bool:
    """dikhaya = bola: a label shares a word with its line (studio_film's own test)."""
    return bool(studio_film._tokens(label) & studio_film._tokens(line_text))


def seconds(line_text: str) -> float:
    """About how long the voice takes (0.31 s a word and 1.4 s; tools/film_check.line_seconds)."""
    return 0.307 * len(re.findall(r"\S+", line_text or "")) + 1.44


LIKHO = re.compile(r"(?i)\b(label|bade shabd|card)\s*:\s*(?![\"“”'\s])([^;\"“”']{1,90})")
KAHO = re.compile(r"(?i)\b(?:chamk|dikh|aay|aaye|rah|jud|ban|ghoom|hil|likh)\w*\s*$")      # "label: Stroma halka hile": what is to be done, and no words to write


def quoted(dekhna: str) -> list:
    """The writer's screen words in ``dekhna``, each with the word before it that says what it is (card, bade shabd,
    label, bubble, teer) or "" when nothing says. They stand in quotes, or after a colon ("label: dharti par sabse zyada protein; magnifier ..."): of the second kind seven were written for the five films of 11.7.2 and
    none was on the picture (31 December 2026)."""
    out = []
    for m in LIKHO.finditer(dekhna or ""):
        at = m.start(2)
        for piece in m.group(2).split(","):
            text = re.sub(r"\s*\(.*$", "", piece).strip(" .")
            if text and len(text) <= 40 and not KAHO.search(text) and not re.match(r"(?i)(?:phir|aur|jo|jahan)\b", text):
                out.append({"text": text, "kind": m.group(1).lower(), "at": at, "end": at + len(piece.rstrip()), "khula": True, "before": f"{(dekhna or '')[max(0, m.start() - 48):m.start()]}{m.group(1)} "})
            else:
                break                                                # what follows is no more a list of words
            at += len(piece) + 1
    for m in QUOTED.finditer(dekhna or ""):
        before = (dekhna or "")[max(0, m.start() - 48):m.start()]
        kind = SAYS_WORD.search(before)
        out.append({"text": m.group(1).strip(), "kind": (kind.group(1).lower() if kind else ""), "at": m.start(),
                    "end": m.end(), "before": before})
    return out


def route(world: dict, raasta: str) -> list:
    """A raasta ("paani → PS II → kadi → PS I → NADP⁺"; "a → b; c → wapas d") as one list of points per stretch; a named
    path in the map wins; a place the map does not have is skipped (and reported by the caller)."""
    paths = {norm(k): v for k, v in (world.get("paths") or {}).items()}
    out = []
    for stretch in [s.strip() for s in re.split(r"[;|]", raasta or "") if s.strip()]:
        if norm(stretch) in paths:
            out.append({"points": points_of(paths[norm(stretch)]), "missing": [], "back": False, "names": [], "by": []})
            continue
        names = [n.strip() for n in re.split(r"→|->", re.sub(r"^[\w ]{1,16}:\s*", "", stretch)) if n.strip()]
        pts, missing, back, by = [], [], False, []
        for n in names:
            plain = re.sub(r"(?i)\(soch mein\)|\bwapas\b", "", n).strip()
            back = back or bool(re.search(r"(?i)\bwapas\b", n))
            found = find(world, plain) if plain else []
            if not found and OUTWARD.match(plain) and pts:
                # out of the picture's thing: on from the last place, away from the middle of the map's places
                anchor = centre([p for v in (world.get("at") or {}).values() for p in points_of(v)])
                dx, dy = pts[-1][0] - anchor[0], pts[-1][1] - anchor[1]
                d = math.hypot(dx, dy) or 1.0
                dx, dy = (dx, dy) if d > 1 else (1.0, -1.0)
                found = [[_clip(pts[-1][0] + 35 * dx / max(d, 1.0), 3, 97), _clip(pts[-1][1] + 35 * dy / max(d, 1.0), 3, 82)]]
            if found:
                pts += found
                by.append((plain, found))
            elif plain:
                missing.append(plain)
            if not plain and pts:           # "→ wapas": back to where it started
                pts.append(list(pts[0]))
        tried = re.search(r"(?i)\(([^)]*\b(?:koshish|wapas)\b[^)]*)\)", names[-1]) if names else None
        if tried and len(pts) >= 2:
            # "baayein kona (koshish, phir wapas)": it tries for the place, does not reach it, and comes back
            if re.search(r"(?i)\bkoshish\b", tried.group(1)):
                a, b = pts[-2], pts[-1]
                pts[-1] = [round(a[0] + 0.7 * (b[0] - a[0]), 1), round(a[1] + 0.7 * (b[1] - a[1]), 1)]
            if re.search(r"(?i)\bwapas\b", tried.group(1)) and pts[-1] != pts[0]:
                pts.append(list(pts[0]))
        elif back and pts and pts[-1] != pts[0] and len(names) >= 2 and not find(world, re.sub(r"(?i)\bwapas\b", "", names[-1]).strip()):
            pts.append(list(pts[0]))
        out.append({"points": pts, "missing": missing, "back": back, "names": names, "by": by})
    return out


GOES = re.compile(r"(?i)\b(nikal\w*|chal\w*|ja\w*|ud\w*|ghoom\w*|laut\w*|lout\w*|fisal\w*|fisle|beh\w*|gir\w*|badh\w*|"
                  r"uchhal\w*|uchhl\w*|kood\w*|kud\w*|daud\w*|guzar\w*|guzre|aa(?:ye|ta|te|ti|kar)\w*|pahunch\w*|utar\w*|utr\w*|"
                  r"chadh\w*)\b")
# a name followed by one of these is where a thing goes or comes from, not the thing that goes ("ADP mein jaaye",
# "hydrogen atom se ... electron nikal")
PLACE_WORD = re.compile(r"(?i)^\s*(mein|tak|se|par|ki taraf|ki or|ke paas|ke andar|ke beech)\b")
# a name followed by one of these breaks; what it breaks into goes (job k6, 11.6.3b L30: "paani toote aur bane H⁺ seedhe
# lumen mein chhoot jaayein" slid a water molecule into the lumen instead of the H⁺)
BREAKS = re.compile(r"(?i)^\s*(toot\w*|phat\w*|bikhar\w*)\b")


def mover(line: dict, vastu: dict, made=(), ends=()) -> str:
    """The thing a line moves. First the one its dekhna says goes ("hydrogen atom se neela electron nikal kar bahar
    chala jaaye": the electron, not the atom; "Pᵢ ... badhe": Pᵢ, not ADP; "chingari us par fisle"), a word of a thing
    of the line meaning that thing ("paani" of "Baandh ka paani" is the dam's water); then a thing whose vastu-kosh line
    says it moves by itself; never a thing the line makes (job cf5's notes: ATP carried from pH 4 to pH 8 before it was
    made, light running the Z, ADP flying to its own empty place, the atom flying out)."""
    made = {actor(m) for m in made}
    dek = norm(line.get("dekhna"))
    # a thing's last word means it only when that word tells it apart: "acid" of "Pyruvic acid" was read in "amino acid
    # (alanine) ka chinh ... utar kar", and pyruvic acid went down the amino acids' road (12.6f, line 21)
    names = [(c, w) for c in line.get("cheezein") or [] if actor(c) and actor(c) not in made
             for told in [[x.lower() for x in bole_naam.words(c)]]
             for w in {norm(c), bare(c)} | ({norm(c).split()[-1]} & (set(told) | {"paani", "hydrogen"})) | (set(told) if len(told) == 1 else set())
             if len(w) >= 2]
    # the road itself says a phosphate leaves its molecule, though the line's list leaves it out ("BPGA ka phosphate → ADP",
    # cheezein BPGA, ADP, ATP: 12.2e, line 9, sent the ADP)
    if re.search(r"\bk[aie]\s+phosphate\s*$", norm(re.split(r"→", str(line.get("raasta") or ""))[0])) and "Pi" not in made and actor("Pᵢ"):
        names += [("Pᵢ", "phosphate")]
    names += [(k, k) for k in ACTORS if len(k) >= 3 and ACTORS[k] not in made and
              not any(actor(c) == ACTORS[k] for c in line.get("cheezein") or [])]
    found = []
    for c, w in names:
        for m in re.finditer(r"(?<![\w⁺])" + re.escape(w) + r"(?![\w⁺])", dek):
            if PLACE_WORD.match(dek[m.end():m.end() + 12]) or BREAKS.match(dek[m.end():m.end() + 12]):
                continue
            go = GOES.search(re.split(r"[;,]", re.sub(r"\([^)]*\)", "", dek[m.end():m.end() + 110])[:60])[0])   # its own clause: "chingari pump tak, ..."
            if go:
                found.append((m.start(), c))
    # light that falls is not what runs the road when something else goes ("roshni gire, electron dono raaston par
    # chale"; job cf5's notes: light ran the Z instead of the electron); it falls on its own (journey)
    runs = sorted(f for f in found if ACTORS.get(norm(f[1])) != "light" and actor(f[1]) != "light") or sorted(found)
    if runs:
        # an atom that goes with its electron: the electron is what the line is about ("PGAL se hydrogen hate to uske saath
        # neela electron bhi jaaye": 12.2d, line 8)
        electron = next((c for _, c in runs if actor(c) == "e-"), "")
        return electron if electron and actor(runs[0][1]) == "H" else runs[0][1]
    kit = [c for c in line.get("cheezein") or [] if actor(c) and actor(c) not in made]
    # nothing is said to go: what the road ends at is where it goes, so another thing of the line is what goes
    kit = [c for c in kit if actor(c) not in set(ends)] or kit
    for c in kit:
        if MOVES_ITSELF.search(str((vastu.get(norm(c)) or {}).get("hilte_hisse") or "")):
            return c
    return kit[0] if kit else ""


# the dekhna's word for a part going (a narrower list than GOES above, for choosing which part goes)
PART_GOES = re.compile(r"(?i)\baa\s+jaa\w*|\bjaaye\b|\bsarak|\bchale\b|\bchalti\b|\bghus|\bpahunch|\bbadh\w*\s+jaa|\brakh[ae]\s+jaa|\bude\b")
# a thing that measures or shows never pushes or carries (job ph19a, 2.2a: the stopwatch flew across the sky with the
# car as its "pusher" on lines 1, 6 and 32, and left a copy behind)
INSTRUMENT = re.compile(r"(?i)ghadi|stopwatch|clock|meter\b|speedometer|naksha|graph|board|camera|taraa?ju|scale\b|"
                        r"number line|thermometer|sui\b")
PAAS = 9.0                       # so near (percent of the picture's width) a way has to begin by what goes on it, and to end by where it goes


def track(world: dict, parts: list, goal: list | None) -> dict:
    """The way the picture has under a thing that goes up or down a hill (a rail, a chain, a slope, a stair): {"of": the way's own name, when it is a part of the picture
    too, "goes": the id of the part that goes on it, "road": [[x, y], ...] from by the thing to where it goes}, or {}. It is a place of the map given as a line of points, one end by the thing, the other by the goal."""
    if not goal:
        return {}
    far = lambda a, b: math.hypot(a[0] - b[0], (a[1] - b[1]) * 0.5625)
    best = {}
    for p in parts:
        b = p.get("box") or []
        if len(b) != 4:
            continue
        for name, points in (world.get("at") or {}).items():
            if not points or not isinstance(points[0], list) or len(points) < 3 or norm(name) == norm(p.get("name")):
                continue
            for road in (points, points[::-1]):
                near = min(far(road[0], c) for c in ([b[0], b[3]], [b[2], b[3]], [(b[0] + b[2]) / 2, b[3]], [(b[0] + b[2]) / 2, (b[1] + b[3]) / 2]))
                off = near + far(road[-1], goal)
                if near < PAAS and far(road[-1], goal) < PAAS and off < best.get("off", 99):
                    best = {"off": off, "of": norm(name), "goes": p.get("id"), "road": [[round(x, 1), round(y, 1)] for x, y in [*road, goal]]}
    return {k: v for k, v in best.items() if k != "off"}


ON_WHEELS = re.compile(r"(?i)\btrain\b|\bgaadi\b|\brail\b|\bengine\b|\bcar\b|\bbus\b|\btruck\b|\bcycle\b|\bscooter\b|"
                       r"\bbike\b|\bauto\b|\btram\b|\bmetro\b|\blocal\b")


# ---- karo: a line's showing in a fixed form (Navin, 26 December 2026, 19:04: "haan kar do"; the experiment of the
# fixed form). BIE's code had guessed each line's showing from the chhaya's free words (dekhna) and the same kinds of
# fault came back film after film (jobs ph18a to ph19c: the stopwatch as the car's pusher, the position box sent where
# acceleration was meant, "kab" on the board). In this form the maker writes, after mapping the pictures, what each line
# does in a few fixed words; code does exactly that and checks it before the film is built.
KARO = "bie.karo/1"
KARO_VERBS = {
    "chale": "a thing goes to a place: {\"chale\": thing, \"tak\": place, \"saath\": the part that pushes or carries it (optional)}",
    "ghoome": "a cut part turns where it stands: {\"ghoome\": part}",
    "ruke": "a cut part stops: {\"ruke\": part}",
    "chamke": "a thing or a place lights up: {\"chamke\": thing or place}",
    "likho": "short words by a thing: {\"likho\": words, \"par\": thing or place}; without par, a word card at the top",
    "bada": "a big word across the top: {\"bada\": word}",
    "teer": "an arrow between two things or places: {\"teer\": [from, to], \"likho\": words (optional)}",
    "naap": "a measure between two things or places: {\"naap\": [from, to], \"likho\": the measure, such as 280 m}",
    "kaato": "a red cross on a thing or place: {\"kaato\": thing or place}",
    "formula": "a formula written: {\"formula\": TeX, \"par\": thing or place (optional)}",
    "sawaal": "a question on the corner board that stays until answered: {\"sawaal\": question}",
    "camera": "where the camera looks: {\"camera\": \"poora\" (the whole picture) or a thing}",
    "badlo": "a thing of the world's own cards (\"duniya\") changes, over its word: {\"badlo\": thing, \"maan\": {property: value}} "
             "or {\"badlo\": thing, \"avastha\": state}; it stays so for the next lines",
    "soch": "what people wrongly think, in a cloud over the picture: {\"soch\": words, \"rahe\": 1 when a later line denies it}",
    "soch_toot": "the cloud breaks on the word that denies it: {\"soch_toot\": 1}",
}
LAMBA_LIKHO = 40                                # letters of the words beside a thing that the screen has room for
KARO_EXTRA = tasveer_karo.SAATH | {"tak", "saath", "par", "likho", "shabd", "rahe", "maan", "avastha", "hate", "kshan", "jhat", "kiska"}      # "kiska": whose state a picture goes to (the camera looks there while its word is waited for); "hate": the later word of the same line on which these words go; "jhat": 1, the change is there at once, with nothing between


# a unit as a line says it in full
HAR_UNIT = {"m": "metre", "s": "second", "km": "kilometre", "cm": "centimetre", "h": "ghante", "min": "minute", "g": "gram", "kg": "kilogram"}


def karo_verb(e: dict) -> str:
    """The one verb of an entry of the fixed form; "" when it has none, or more than one. "likho" beside an arrow or a measure is its words, and no verb (the arrow with its words was refused for two verbs until 1 January 2027)."""
    verbs = [v for v in e if v in KARO_VERBS or v in tasveer_karo.KRIYA or v in hote_hue.KRIYA] if isinstance(e, dict) else []
    return verbs[0] if len(verbs) == 1 else next((v for v in verbs if v in ("teer", "naap")), "") if set(verbs) in ({"teer", "likho"}, {"naap", "likho"}) else ""


def karo_point(world: dict, name) -> list:
    """Where a karo name is in its world's picture: a cut part's middle (its mask's centre when known), else the map's
    point; [] when the picture has neither."""
    mine = (world.get("apni") or {}).get(norm(name))     # a place that the form has given itself (tasveer_karo.jodo_jagah)
    if mine:
        return [float(c) for c in mine["at"]]
    if world.get("vastu_now"):                         # a world of things: where the thing, or the value on it, is now
        at = vastu.spot(world["vastu_now"], name)
        if at:
            return at
    p = part_of(world, name)
    if p and (p.get("centre") or len(p.get("box") or []) == 4):
        return list(p.get("centre") or [(p["box"][0] + p["box"][2]) / 2, (p["box"][1] + p["box"][3]) / 2])
    got = find(world, name)
    return list(got[0]) if got else []


def motions(chhaya: dict) -> dict | None:
    """The heading's own motion model (``saancha.gati``), or None: what its graphs and meters take their numbers from."""
    from .saancha import gati
    heading = str(chhaya.get("heading") or "").strip()
    model = next((m for m in map(gati.lao, gati.sab()) if heading in (m.get("heading") or [])), None)
    return gati.jodo(model, chhaya.get("gati_aur"))[0]


def off_the_model(now: dict, model: dict | None) -> list:
    """The curves of a world of things that are no motion of the heading's model: a number made up looks as true on a graph
    as the book's own. Level and straight lines through a motion's points are the teacher's own, so only a curve that
    bends is asked about."""
    from .saancha import gati
    out = []
    for naam, thing in (now or {}).items():
        names = (thing["card"].get("sach") or {}).get("poly")
        poly = [float(thing["maan"][k]) for k in names] if names and model else []
        if poly and any(poly[2:]) and not gati.hai(model, poly):
            out.append(f"{naam}: {gati._likho([gati.num(repr(c)) for c in poly])} is no motion of the heading's model")
        for row in (thing["card"].get("sach") or {}).get("secant") or []:
            said = secant_row(str(thing["maan"].get("naam") or ""), str(thing["maan"].get(row) or ""), model)
            if said:
                out.append(f"{naam}, {row}: {said}")
    return out


# the columns of a limit table (the book's Table 2.1), read from its head row
SECANT_COLUMNS = (("r", r"^(?:Δx\s*/\s*Δt|average|ausat)"), ("dt", r"^Δt\b"), ("dx", r"^Δx\b"), ("x1", r"^x\s*\(\s*t(?:₁|1)\s*\)"),
                  ("x2", r"^x\s*\(\s*t(?:₂|2)\s*\)"), ("t1", r"^t(?:₁|1)"), ("t2", r"^t(?:₂|2)"))


def secant_row(head: str, row: str, model: dict | None) -> str:
    """What is wrong in a filled row of a limit table: each number worked out again from the others and from the heading's
    own motion, to the places it is written with; "" when it is right, or the table is another kind."""
    from .saancha import gati
    at = {}
    for i, name in enumerate(x.strip() for x in head.split("|")):
        key = next((k for k, how in SECANT_COLUMNS if re.match(how, name, re.I)), "")
        if key and key not in at.values():
            at[i] = key
    if not {"dt", "r"} & set(at.values()) or not {"t1", "x1"} & set(at.values()):
        return ""
    got, places = {}, {}
    for i, box in enumerate(x.strip() for x in row.split("|")):
        m = re.fullmatch(r"[-−]?\d+(?:\.(\d+))?", box)
        if m and i in at:
            got[at[i]], places[at[i]] = float(box.replace("−", "-")), len(m.group(1) or "")
    def off(key, want):
        return key in got and abs(got[key] - want) > 0.51 * 10 ** -places[key]
    if {"t1", "t2", "dt"} <= set(got) and off("dt", got["t2"] - got["t1"]):
        return f"Δt is {got['dt']:g}, t₂ − t₁ is {got['t2'] - got['t1']:g}"
    movers = [c for c in (model or {}).get("gati") or {}]
    wrong = []
    for c in movers:                                     # right for one of the heading's motions is right
        try:
            if not {"t1", "t2"} <= set(got):
                return ""
            x1, x2 = (float(gati.x(model, c, gati.num(repr(got[k])))) for k in ("t1", "t2"))
        except (TypeError, ValueError, KeyError, ZeroDivisionError):
            continue
        want = {"x1": x1, "x2": x2, "dx": x2 - x1, "r": (x2 - x1) / ((got["t2"] - got["t1"]) or 1e-9)}
        bad = [f"{k} is {got[k]:g}, the model gives {v:.6g}" for k, v in want.items() if off(k, v)]
        if not bad:
            return ""
        wrong.append(bad[0])
    return min(wrong, key=len) if wrong else ""


# worlds that show their own lines by code, so that no picture is planned, mapped or asked of for them: the photo-look manch (manch.py) and a chain's own world, the one its
# game is played on (dhaara_shot.py)
APNI = ("Manch: ", "Dhaara: ")


def measuring(chhaya: dict) -> list:
    """The film's worlds that only measure or count (the chhaya's scale "abstract": a graph, a number line, a board of
    working): 54 % of Physics Chapter 2's lines stand in them (712 of 1,313, counted 26 December 2026). BIE's cards draw
    them (bie/brain/vastu.py), so no picture is asked for and nothing in one has to be found."""
    used = {norm(r.get("duniya")) for r in (chhaya or {}).get("lines") or []}
    return [str(d.get("naam")) for d in (chhaya or {}).get("duniya") or []
            if str(d.get("scale")) == "abstract" and norm(d.get("naam")) in used and not str(d.get("naam")).startswith(APNI)]


def karo_problems(karo: dict, maps: dict, chhaya: dict, lines: list, only: list | None = None, by_code: set | None = None, sirf: set | None = None, haalatein: dict | None = None) -> list:
    """What is wrong in a karo form before anything is built: a verb outside the list, a name the line's picture does not
    have, a measuring thing that goes or pushes, words too long, a word to wait for that the line does not say, and a line
    of a drawn world with no karo at all. ``only``: the worlds the form is asked for (the measuring ones, each with its
    things in "duniya"); the other worlds' lines are BIE's own to show. ``by_code``: the lines code wrote from the soch
    (bie/brain/soch_karo.py): six things a line is a limit for a hand, not for them. ``sirf``: the form is asked for these lines alone (``sudhaar``). ``haalatein``: {a world: the names of its picture's drawn states}."""
    by_code = by_code or set()
    maps = tasveer_karo.jodo_jagah(maps, (karo or {}).get("jagah"))
    kosh, drawn = {norm(v.get("naam")): v for v in chhaya.get("vastu_kosh") or []}, {norm(k): v for k, v in (haalatein or {}).items()}
    worlds = tasveer_karo.naapwali(maps, chhaya)
    given = (karo or {}).get("lines") or {}
    out = tasveer_karo.jagah_problems((karo or {}).get("jagah"), worlds)
    places = {norm(r.get("duniya")) for r in chhaya.get("lines") or []}
    for name, spec in ((karo or {}).get("duniya") or {}).items():         # the worlds of things (bie/brain/vastu.py)
        if norm(name) not in places or str(name).startswith(APNI):
            out.append(f"duniya {name!r}: not a world of the chhaya's lines")
            continue
        try:
            now = vastu.things(spec if isinstance(spec, dict) else {})
            out += painted_still(name, worlds.get(norm(name)) or {}, spec, now)
            worlds[norm(name)] = things_world(worlds.get(norm(name)) or {}, spec, now)
            out += [f"duniya {name!r}: {x} leaves the picture" for x in vastu.outside(now)]
            out += [f"duniya {name!r}: {a} and {b} stand on each other" for a, b in vastu.crowded(now)]
            out += [f"duniya {name!r}: {x} (its motions are in the task)" for x in off_the_model(now, motions(chhaya))]
        except vastu.VastuError as exc:
            out.append(f"duniya {name!r}: {exc}")
    if only is not None:
        have = {norm(k) for k in (karo or {}).get("duniya") or {}}
        out += [f"duniya {x!r}: it has no drawn picture; give its things from the cards" for x in only if norm(x) not in have]
    for row in chhaya.get("lines") or []:
        n = int(row.get("n") or 0)
        place = str(row.get("duniya") or "")
        if place.startswith(APNI):
            continue                                   # such a world's own lines: its model shows them
        if only is not None and norm(place) not in {norm(x) for x in only} or sirf is not None and n not in sirf:
            continue
        world = worlds.get(norm(place))
        entries = given.get(str(n))
        if world is None:
            continue
        if not entries:
            out.append(f"line {n}: no karo")
            continue
        if not isinstance(entries, list) or len(entries) > 6 and n not in by_code:
            out.append(f"line {n}: karo is a list of at most 6 things to do")
            continue
        text = str((lines[n - 1] if 0 < n <= len(lines) else {}).get("roman") or "")
        standing = world.get("vastu_now") or {}
        for k, e in enumerate(entries):                # what the line changes, first: its marks go where the things go
            if isinstance(e, dict) and things_change(standing, e):
                try:
                    what, new, state = things_change(standing, e)
                    vastu.change(standing, what, new, state)
                except vastu.VastuError as exc:
                    out.append(f"line {n}, karo {k + 1}: {exc}")
        if standing and any(isinstance(e, dict) and e.get("badlo") for e in entries):
            out += [f"line {n}: {x}" for x in off_the_model(standing, motions(chhaya)) if f": {x}" not in " ".join(out)]
        if standing:
            out += [f"line {n}: {x} leaves the picture" for x in vastu.outside(standing)]
            for e in entries:                          # job ph24-a, line 20: the slope's triangle got its numbers while hidden
                got = things_change(standing, e) if isinstance(e, dict) else None
                name = vastu.named(standing, got[0])[0] if got else ""
                if name and n not in by_code and set(got[1]) - {"dikhe"} and not standing[name]["maan"].get("dikhe", 1) and "dikhe" not in got[1]:
                    out.append(f"line {n}: {name!r} changes while it is hidden, so nothing is seen (give it dikhe 1 on this line, "
                               "or change it on the line that shows it)")
            out += [f"line {n}: {a} and {b} stand on each other (move one, or its ank_neeche or ank)"
                    for a, b in vastu.crowded(standing)]
            if "?" in text:
                out += [f"line {n} asks: BIE's question card stands over the top {vastu.ASK_FOOT:g} percent of the picture; "
                        f"{a} ({b!r}) is under it: hide it on this line (dikhe 0) or set the world lower"
                        for a, b in vastu.under_the_question(standing)[:2]]
        for k, e in enumerate(entries):
            verb = karo_verb(e)
            if not verb or set(e) - {verb} - KARO_EXTRA:
                out.append(f"line {n}, karo {k + 1}: one verb of {', '.join(dict.fromkeys([*KARO_VERBS, *tasveer_karo.KRIYA]))} and only "
                           f"{', '.join(sorted(KARO_EXTRA))} beside it")
                continue
            what = e[verb]
            names = []
            out += [f"line {n}, karo {k + 1}: {x}" for x in tasveer_karo.galti(e, verb, world, drawn.get(norm(place)) or [], text, kosh)]
            if (e.get("maan") or e.get("avastha")) and verb != "badlo":
                out.append(f"line {n}, karo {k + 1}: maan and avastha go with badlo")
            if verb == "badlo" and not vastu.named(standing, what)[0]:
                out.append(f"line {n}, karo {k + 1}: {what!r} is not a thing of this world's cards (its \"duniya\")")
            if verb == "chale" and vastu.named(standing, what)[0] and not things_change(standing, e):
                out.append(f"line {n}, karo {k + 1}: {what!r} goes to a value of what it stands on: badlo with its maan")
            if verb in ("chale", "ghoome", "ruke", "chamke", "kaato", "dabaav") and not (verb == "chale" and e.get("se")):
                names = [what]
            elif verb in ("teer", "naap"):
                if not (isinstance(what, list) and len(what) == 2):
                    out.append(f"line {n}, karo {k + 1}: {verb} takes [from, to]")
                    continue
                names = list(what)
            elif verb == "camera" and norm(what) != "poora":
                names = [what]
            for key in ("se", "tak", "saath", "par", "aaye", "jaaye"):
                if e.get(key) and not (key == "par" and norm(e[key]) == "upar"):
                    names.append(e[key])
            for x in names:
                if not karo_point(world, x):
                    out.append(f"line {n}, karo {k + 1}: {x!r} is not in the picture of {place!r} (use a name of its map's "
                               f"\"at\" or \"parts\")")
            if verb in ("ghoome", "ruke") and not part_of(world, what):
                out.append(f"line {n}, karo {k + 1}: {what!r} is not a cut part, so it cannot {verb}")
            if verb == "chale" and not e.get("tak"):
                out.append(f"line {n}, karo {k + 1}: chale needs tak (where it goes)")
            for x in ([what] if verb == "chale" else []) + ([e["saath"]] if e.get("saath") else []):
                if INSTRUMENT.search(str(x or "")):
                    out.append(f"line {n}, karo {k + 1}: {x!r} measures or shows; it does not go or push (job ph19a)")
            words = str(e.get("likho") or (what if verb in ("likho", "bada", "sawaal", "soch", "bole") else "") or "")
            if len(words) > (24 if verb == "bada" else soch_badal.LAMBAI if verb == "soch" else LAMBA_LIKHO):
                out.append(f"line {n}, karo {k + 1}: {words[:30]!r}… is too long for the screen")
            if e.get("shabd") and not on_word(text, e["shabd"]):
                out.append(f"line {n}, karo {k + 1}: the line does not say {e['shabd']!r}")
    return out


def things_world(world: dict, spec: dict, now: dict) -> dict:
    """The map of a world of things: every place known exactly from the cards. With a ``tasveer`` of its own the picture
    made by code replaces the drawn one; without one the things stand on the world's drawn picture."""
    drawn = {} if spec.get("tasveer") else world
    parts = list(drawn.get("parts") or []) + list(drawn.get("hidden") or [])
    hidden = [p for p in parts if norm(p.get("name") or p.get("id")) in {norm(x) for x in spec.get("chhupao") or []}]
    return dict(world, at=dict(drawn.get("at") or {}, **vastu.places(spec)), parts=[p for p in parts if p not in hidden],
                hidden=hidden, areas=dict(drawn.get("areas") or {}), vastu=spec, vastu_now=now)


# a painted thing that shows an amount: a card that shows the same amount moves and this one cannot
PAINTED_AMOUNT = re.compile(r"(?i)\b(patti|bar|gap|sui|needle|graph|vakra|curve|line|teer|arrow)\b")


def painted_still(name: str, world: dict, spec: dict, now: dict) -> list:
    """What is wrong between a world's painted picture and the things of code on it: a name to hide that is no cut part,
    and a painted bar, needle or arrow left standing while a scale of code carries the same amount (job ph20-a, 2.2b: the
    painted 2-second bar stayed under "Δt = 0" as the two clicks met)."""
    if not isinstance(spec, dict):
        return []
    parts = {norm(p.get("name") or p.get("id")): str(p.get("name") or p.get("id"))
             for p in list(world.get("parts") or []) + list(world.get("hidden") or [])}
    hide = {norm(x) for x in spec.get("chhupao") or []}
    out = [f"duniya {name!r}: chhupao {x!r} is not a cut part of its picture (\"parts\")" for x in spec.get("chhupao") or []
           if norm(x) not in parts]
    if spec.get("tasveer") or not any((t["card"].get("naksha") or {}).get("X") for t in now.values()):
        return out
    return out + [f"duniya {name!r}: the painted {said!r} stays as it is while your scale changes; hide it (chhupao) and "
                  "give it as a card if the lines speak of it" for low, said in parts.items()
                  if PAINTED_AMOUNT.search(said) and low not in hide]


def things_change(now: dict, e: dict):
    """(thing, properties, state) of a karo entry that changes a thing, or None: badlo, or chale to a value of the scale
    the thing stands on ("Ratio ka bindu" tak "number line: 3.84")."""
    if e.get("badlo"):
        return str(e["badlo"]), e.get("maan") if isinstance(e.get("maan"), dict) else {}, str(e.get("avastha") or "")
    what, _ = vastu.named(now, str(e.get("chale") or ""))
    on, tail = vastu.named(now, str(e.get("tak") or ""))
    if what and on and now[what]["par"] == on and "maan" in (now[what]["card"].get("maan") or {}) and \
            re.fullmatch(r"[-\u2212]?\d+(?:\.\d+)?", tail or ""):
        return what, {"maan": float(tail.replace("\u2212", "-"))}, ""
    return None


def part_of(world: dict, name) -> dict:
    for p in world.get("parts") or []:
        if norm(p.get("name")) == norm(name) or norm(p.get("id")) == norm(name) or bare(p.get("name")) == bare(name):
            return p
    return {}


def _clip(v: float, lo: float = 4.0, hi: float = 96.0) -> float:
    return round(max(lo, min(hi, v)), 1)


def voice_of(person: dict, k: int, turns: tuple = ("man", "woman", "man2", "woman2")) -> str:
    """A bubble's voice: the one the map gives the face under it ("voice": "woman"), else the next in turn (job cf5s's
    review: "Nahi!" from the woman in a man's voice, L17 and L19)."""
    said = str((person or {}).get("voice") or "")
    return said if said in ("man", "woman", "man2", "woman2") else turns[k % len(turns)]


def marks(s: dict) -> None:
    """✕ and ✓ drawn as BIE's icons (a red x, a green check) where a line judges a thing: as text they rendered small and
    white (job cf5s's review: lines 5, 10, 13, 18, 21, 32, 36)."""
    for x in s["sketch"]:
        if x["kind"] == "text" and x.get("text") in ("✕", "✓"):
            judged = x.pop("text")
            x.update(kind="icon", icon="x" if judged == "✕" else "check", style="red" if judged == "✕" else "gold",
                     size=6 if judged == "✕" else 5, text="")
            if judged == "✓":
                x["colour"] = "green"


def sk(sid: str, kind: str, points: list, style: str = "ink", on: str = "", text: str = "", hand: bool = False) -> dict:
    """One sketch with only the keys it uses (a sketch's size, colour and icon are left to the player)."""
    out = {"id": sid, "kind": kind, "points": [[round(p[0], 1), round(p[1], 1)] for p in points], "text": text,
           "style": style, "on": on}
    if hand:
        out["hand"] = True
    return out


def barabar_tukde(what: str, text: str, shabd: str = "") -> list:
    """[[piece, the line's words it is said by], ...] of a chain of equals ("t₁ + t₂ = 2 s + 3 s = 5 s"), each from its "=" on; []
    when it is no such chain, or the line does not say its pieces one after the other. One equation is one thing said; in a
    chain the last piece is what is found, and it stood there from the first word (2.4 g line 46; TG-170: what is asked is
    not to be read before it is found)."""
    parts = [q.strip() for q in str(what).split("=")]
    if len(parts) < 3 or not all(parts):
        return []
    low, at = text.lower(), max(0, text.lower().find(str(shabd).lower())) if shabd else 0
    out = [[parts[0], ""]]
    for q in parts[1:]:
        found = re.search(r"(?<![\w.])%s(?![\w²³]|\.\d)" % re.escape(q.lower()), low[at + 1:])
        if found:
            at += 1 + found.start()
            out[-1][0] += " "                           # (after it, so a small letter at its end does not pull the next one down)
            out.append(["= " + q, text[at:at + len(q)]])
        else:                                           # said in other words: it comes with the piece before it
            out[-1][0] += " = " + q
    return out if len(out) > 1 else []


def thin(points: list, most: int = 6) -> list:
    """A path of at most ``most`` points (BIE's moves take 2 to 6): its ends kept, and the point whose leaving changes
    the path least taken out first, so its corners stay (job: the dam's pipe climbing and turning over the wall)."""
    pts = [list(p) for p in points]
    while len(pts) > most:
        def bend(i):
            (ax, ay), (bx, by), (cx, cy) = pts[i - 1], pts[i], pts[i + 1]
            return abs((bx - ax) * (cy - ay) - (cx - ax) * (by - ay))   # twice the triangle's area: 0 on a straight line
        pts.pop(min(range(1, len(pts) - 1), key=bend))
    return pts


# ---- areas (aankh 2, job k7: Navin's 3 of 10, "h plus inke beech mein jama hote theek se nhi rakhe gaye hain") -------
# A world map may carry the eyes' areas (``bie.brain.aankh.areas``): each named place's outline, in percent. Where a
# place has one, what gathers there ends inside it and a split said to happen inside it stays inside it.

def area_of(world: dict, name) -> list:
    """The outline of a named place, or [] when the eyes found none."""
    found = (world or {}).get("areas") or {}
    if not name:
        return []
    got = found.get(name) or next((v for k, v in found.items() if norm(k) == norm(name) or bare(k) == bare(name)), None)
    return list((got or {}).get("poly") or [])


def in_poly(poly: list, p: list) -> bool:
    """Whether a point lies inside an outline (the even-odd rule)."""
    x, y, inside = p[0], p[1], False
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i - 1], poly[i]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / ((y2 - y1) or 1e-9) + x1:
            inside = not inside
    return inside


def _edge(poly: list, p: list) -> float:
    """How far a point is from an outline's nearest edge, in percent."""
    best = 1e9
    for i in range(len(poly)):
        (ax, ay), (bx, by) = poly[i - 1], poly[i]
        dx, dy = bx - ax, by - ay
        u = max(0.0, min(1.0, ((p[0] - ax) * dx + (p[1] - ay) * dy) / ((dx * dx + dy * dy) or 1e-9)))
        best = min(best, math.hypot(p[0] - ax - u * dx, p[1] - ay - u * dy))
    return best


def _poly_area(poly: list) -> float:
    """An outline's area (the shoelace sum), in square percent."""
    return abs(sum(poly[i - 1][0] * poly[i][1] - poly[i][0] * poly[i - 1][1] for i in range(len(poly)))) / 2


def _ray(poly: list, c: list, d: tuple) -> float | None:
    """How far from a point a ray in a direction last crosses an outline (in percent), or None when it never does."""
    far = None
    for i in range(len(poly)):
        (ax, ay), (bx, by) = poly[i - 1], poly[i]
        ex, ey = bx - ax, by - ay
        den = d[0] * ey - d[1] * ex
        if abs(den) < 1e-12:
            continue
        t = ((ax - c[0]) * ey - (ay - c[1]) * ex) / den
        u = ((ax - c[0]) * d[1] - (ay - c[1]) * d[0]) / den
        if t >= 0 and 0 <= u <= 1 and (far is None or t > far):
            far = t
    return far


SKIN_POINTS = 40                  # points along the middle of a skin (``Writer.skin_middle``)
RAGGED_SHARE, RAGGED_SOLID = 3.0, 0.6   # an area under 3 % of the picture and under 0.6 solid is a fragment: never lit
WALLED_SOLID = 0.85                     # a space cut whole whose edge is drawn as its membrane's line (Writer.walled_space)


def _solid(poly: list) -> float:
    """An outline's area against its convex hull's (1 for a disc or a box, low for a ragged piece)."""
    pts = sorted({(float(p[0]), float(p[1])) for p in poly})
    if len(pts) < 3:
        return 0.0

    def half(points):
        out = []
        for q in points:
            while len(out) >= 2 and (out[-1][0] - out[-2][0]) * (q[1] - out[-2][1]) - \
                    (out[-1][1] - out[-2][1]) * (q[0] - out[-2][0]) <= 0:
                out.pop()
            out.append(q)
        return out
    hull = half(pts)[:-1] + half(pts[::-1])[:-1]
    whole = _poly_area([list(q) for q in hull])
    return _poly_area(poly) / whole if whole > 0 else 0.0


THIN_SAID = re.compile(r"\bpatli\s+(jagah|patti|parat|daraar|nali)\b|\bbeech\s+ki\s+patli\b")
CLOSE_KAAM = {"matlab", "naya shabd"}
CLOSE = " paas se"


def close_ups(chhaya: dict, maps: dict = None) -> dict:
    """A thin space gets a close-up picture of its own (Claude's demo v2, L10-11: the mitochondrion's two membranes and
    the gap between them, drawn large; Navin's blind A/B of job k12, 10 December 2026, where BIE stayed on the whole
    cutaway and the band and its words came out small). A line whose dekhna names a thin space ("dono membrane ke beech
    ki patli jagah"), and the next lines of its world that only open the same term (``matlab``, ``naya shabd``), move
    to a world "<world> paas se", dived into from it, with its own entry in the chhaya's worlds. When maps are given and
    hold no such world (an older run's maps), the lines stay in their world. Returns a new chhaya; the same chhaya when
    nothing moves."""
    duniya = {norm(d.get("naam")): d for d in chhaya.get("duniya") or []}
    mapped = {norm(k) for k in ((maps or {}).get("worlds") or {})}
    back = {norm(n): str(d.get("close_up_of")) for n, d in duniya.items() if d.get("close_up_of") and mapped and n not in mapped}
    if back:                       # a close-up the maps did not draw: its lines go back to their world
        chhaya = dict(chhaya, lines=[dict(r, duniya=back[norm(r.get("duniya"))]) if norm(r.get("duniya")) in back else r
                                     for r in chhaya.get("lines") or []],
                      duniya=[d for d in chhaya.get("duniya") or [] if norm(d.get("naam")) not in back])
        return chhaya
    rows = sorted(chhaya.get("lines") or [], key=lambda r: r.get("n") or 0)
    moved, made = {}, []
    i = 0
    while i < len(rows):
        row, world = rows[i], str(rows[i].get("duniya") or "")
        base = duniya.get(norm(world)) or {}
        if world.endswith(CLOSE) or str(base.get("scale")) in ASIDE_SCALES or \
                not THIN_SAID.search(norm(row.get("dekhna"))):
            i += 1
            continue
        near = world + CLOSE
        j = i + 1
        while j < len(rows) and norm(rows[j].get("duniya")) == norm(world) and \
                set(rows[j].get("kaam") or []) and set(rows[j].get("kaam") or []) <= CLOSE_KAAM:
            j += 1
        if mapped and norm(near) not in mapped:
            i = j
            continue
        for r in rows[i:j]:
            moved[int(r.get("n") or 0)] = near
        if norm(near) not in duniya and all(norm(near) != norm(d["naam"]) for d in made):
            layers = [c for r in rows[i:j] for c in r.get("cheezein") or []]
            layers += [p for p in base.get("jagahen") or [] if re.search(r"(?i)membrane|space|jagah|parat|wali", p)]
            seen, keep = set(), []
            for p in layers:
                if norm(p) not in seen:
                    seen.add(norm(p))
                    keep.append(p)
            walls = [p for p in keep if not re.search(r"(?i)space|jagah", p)]
            gaps_ = [p for p in keep if re.search(r"(?i)space|jagah", p)]
            if len(walls) >= 2 and gaps_:           # the layers in their order: a wall, the gap, the other wall
                keep = [walls[0]] + gaps_ + walls[1:]
            made.append({"naam": near, "scale": base.get("scale") or "koshika", "jagahen": keep[:6],
                         "cheezon_ki_jagah": (f"{world} ka ek chhota hissa bahut paas se, kata hua: "
                                              f"{', '.join(keep[:6])} ek ke upar ek parton jaisi; beech ki patli jagah "
                                              "yahan chaudi aur saaf dikhe, har parat apne rang mein"),
                         "misaal_ka_mel": "", "peeche_chalti": "", "close_up_of": world})
        i = j
    if not moved:
        return chhaya
    out = dict(chhaya, lines=[dict(r, duniya=moved[int(r.get("n") or 0)]) if int(r.get("n") or 0) in moved else r
                              for r in chhaya.get("lines") or []],
               duniya=list(chhaya.get("duniya") or []) + made)
    return out


def clean_part_ids(maps: dict) -> dict:
    """The maps with every cut part's id made one a film may carry (a-z, digits and _, at most 24, unique in its world;
    job k13: the placement wrote "atp-sir", the film's check refused it). Returns new maps; the same maps when every id
    is fine."""
    worlds, changed = {}, False
    for name, w in ((maps or {}).get("worlds") or {}).items():
        parts, seen = [], set()
        shown = len((w or {}).get("parts") or [])          # the rest are the painted parts a thing of code stands for
        for p in list((w or {}).get("parts") or []) + list((w or {}).get("hidden") or []):
            pid = str(p.get("id") or "")
            new = re.sub(r"[^a-z0-9_]+", "_", pid.lower()).strip("_")[:24] or "part"
            if not new[0].isalpha():
                new = ("p" + new)[:24]
            base, k = new, 2
            while new in seen:
                new = f"{base[:21]}_{k}"
                k += 1
            seen.add(new)
            changed = changed or new != pid
            parts.append(dict(p, id=new) if new != pid else p)
        worlds[name] = dict(w, parts=parts[:shown], **({"hidden": parts[shown:]} if w.get("hidden") else {})) if parts else w
    return dict(maps, worlds=worlds) if changed else maps


NAYA_SAWAAL = re.compile(r"(?i)^\s*(?:pehla|doosra|teesra|chautha|paanchva|agla|aakhri|akhri)\s+sawaal\b(?:[^:]{0,30}:|\s*,)?\s*")      # "Doosra sawaal, yaani part (b): ...": the one before it is done with


def short_question(text: str) -> str:
    """A line's open question short enough for the corner board: what follows "sawaal (yeh) hai ki", or the line itself
    when it asks, without its fillers; "" when it stays longer than nine words or the line asks nothing."""
    t = str(text or "").strip()
    got = re.split(r"(?i)\bsawaal\s+(?:yeh\s+|ye\s+)?(?:hai|hain|uthta hai|banta hai)\s+ki\s+", t, maxsplit=1)
    if len(got) == 2:
        q = got[1]
    elif t.endswith("?"):
        q = re.sub(r"(?i)^.*?\b(socho|batao|dekho)\s*,?\s*", "", t)
    else:
        return ""
    q = re.sub(r"(?i)^(ab|abhi|toh|to|par|lekin)\s+", "", NAYA_SAWAAL.sub("", q.strip()))
    q = re.sub(r"(?i)\b(yeh|ye|woh|wo)\s+", "", q).strip().rstrip(" .?!।")
    if not q or len(q.split()) > 9:
        return ""
    return studio_film.bada_akshar(q) + "?"


def spots_in(poly: list, k: int, near: list = None, reach: float = 14.0) -> list:
    """k points inside an outline, a little apart and clear of its edge where it is wide enough, near a given point
    (the nearest first): where k things gathering in a place end."""
    if len(poly) < 3 or k <= 0:
        return []
    xs, ys = [q[0] for q in poly], [q[1] for q in poly]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    step = min(2.0, max(0.5, min(x1 - x0, y1 - y0) / 12))      # fine enough for a thin band
    grid = [[round(x0 + i * step, 1), round(y0 + j * step, 1)]
            for i in range(int((x1 - x0) / step) + 1) for j in range(int((y1 - y0) / step) + 1)]
    grid = [q for q in grid if in_poly(poly, q) and 4 <= q[0] <= 96 and 4 <= q[1] <= BAND_TOP - 1]
    roomy = [q for q in grid if _edge(poly, q) >= 1.2] or grid
    if not roomy:
        return []
    near = near or [sum(xs) / len(xs), sum(ys) / len(ys)]
    pool = roomy
    # a thin band (the intermembrane space's straight stretch) is reached along its length and not across it: the demo
    # spread the gathered H⁺ along the band (demo v2 L13), where k16's four stood in one clump by the ETS
    thick = max(_edge(poly, q) for q in roomy)
    band = 8 * thick < (x1 - x0)          # longer than four times its full thickness
    rx, ry = (2.5, 0.6) if band else (1.0, 1.0)
    for r in (reach, 1.5 * reach, 2 * reach, 3 * reach):
        # widen the reach step by step rather than spread over the whole place (job k8, L13: the H⁺ "collecting" by
        # the ETS ended all round the mitochondrion's rim)
        close = [q for q in roomy if math.hypot((q[0] - near[0]) / rx, (q[1] - near[1]) / ry) <= r]
        if len(close) >= k:
            pool = close
            break
    chosen = [min(pool, key=lambda q: math.hypot(q[0] - near[0], q[1] - near[1]))]
    while len(chosen) < k and len(chosen) < len(pool):
        chosen.append(max((q for q in pool if q not in chosen),
                          key=lambda q: min(math.hypot(q[0] - c[0], q[1] - c[1]) for c in chosen)))
    return chosen


def span_at(poly: list, x: float, near: float = None) -> tuple:
    """The top and bottom of the stretch of an outline that a vertical line at x crosses (percent): the stretch holding
    or nearest ``near`` (a ring-like space is crossed twice), else the longest; () where it is not crossed."""
    runs, start, last = [], None, None
    for k in range(0, 401):
        y = k / 4
        if in_poly(poly, [x, y]):
            start = y if start is None else start
            last = y
        elif start is not None:
            runs.append((start, last))
            start = None
    if start is not None:
        runs.append((start, last))
    if not runs:
        return ()
    if near is None:
        return max(runs, key=lambda r: r[1] - r[0])
    return min(runs, key=lambda r: 0 if r[0] <= near <= r[1] else min(abs(near - r[0]), abs(near - r[1])))


def thin_space(poly: list) -> bool:
    """A space thin across (the band between two membranes): its outline's box is under 12 % on its short side, or the
    space covers under a third of its box."""
    if len(poly) < 3:
        return False
    xs, ys = [q[0] for q in poly], [q[1] for q in poly]
    bw, bh = max(xs) - min(xs), max(ys) - min(ys)
    if min(bw, bh) < 12:
        return True
    inside = sum(in_poly(poly, [min(xs) + bw * i / 20, min(ys) + bh * j / 20]) for i in range(21) for j in range(21))
    return inside < 0.33 * 441


def roomy_spot(poly: list, half: float, avoid: list = (), near: list = None) -> list:
    """Where a long word sits inside a space: the point where the space is thickest across, with the word's half width
    inside the frame and away from the names already there (Claude's demo v2 against job k10, 9 December 2026, L10:
    INTERMEMBRANE SPACE stood on the band's own name by the frame's edge)."""
    pool = [q for q in spots_in(poly, 24, near=near, reach=80) if half + 2 <= q[0] <= 98 - half]
    if not pool:
        return []

    def score(q):
        sp = span_at(poly, q[0], q[1])
        thick = min(sp[1] - sp[0], 6.0) if sp else 0.0      # a thin space: where it is thickest, up to a limit
        mid = (sp[0] + sp[1]) / 2 if sp else q[1]
        # the word lies along the space: a stretch as long as the word runs inside it (the side of a ring-like band
        # that stands upright has room across, not along)
        along = sum(in_poly(poly, [q[0] + half * (i / 4 - 1), mid]) for i in range(9)) / 9
        clash = sum(abs(q[0] - a[0]) < half + 4 and abs(q[1] - a[1]) < 5 for a in avoid)
        return 10 * along + thick - 6 * clash - 0.03 * (math.hypot(q[0] - near[0], q[1] - near[1]) if near else 0)
    best = max(pool, key=score)
    sp = span_at(poly, best[0], best[1])
    return [best[0], round((sp[0] + sp[1]) / 2, 1)] if sp else best


def into(poly: list, p: list) -> list:
    """A point moved into an outline: itself when inside, else the nearest point well inside it."""
    if len(poly) < 3 or in_poly(poly, p):
        return list(p)
    got = spots_in(poly, 1, near=p, reach=200)
    return got[0] if got else list(p)


HANGING = {"jo", "jaise", "ka", "ki", "ke", "ko", "se", "mein", "par", "aur", "ya", "dono", "yaani", "wala", "wale", "wali", "bhi", "hi"}


def short_side(text: str, most: int, *, last: bool = False) -> str:
    """One side of an analogy as a card holds it: the thing without what is told about it ("mendhak jo dono jagah jeeta
    hai" is "mendhak"), and at most ``most`` words that do not end on a word that hangs ("... raasta jo dono"). ``last``
    keeps the last words, where a Hindi phrase has its thing ("deewaar ke peeche upar ka paani" is "upar ka paani").
    12.6e showed "jagah jeeta hai = amphibolic raasta jo dono" (24 December 2026, seen on the frame; no check had)."""
    whole = re.sub(r"\s+", " ", re.sub(r"\s*\([^)]*(?:\)|$)", " ", str(text or ""))).strip() or str(text or "").strip()
    head = re.split(r"(?i)\s+(?:jo|jise|jisme|jaise|jab|jahan|taaki|kyunki)\s+", whole)[0].strip()
    head = [x.strip() for x in re.split(r"[,;:]", head) if x.strip()][-1 if last else 0] if re.search(r"[^\s,;:]", head) else whole
    words = head.split()
    words = words[-most:] if last else words[:most]
    while len(words) > 1 and words[-1].lower() in HANGING:
        words.pop()
    while last and len(words) > 1 and words[0].lower() in ("ka", "ki", "ke", "ko", "se", "mein", "par", "aur", "ya"):
        words.pop(0)
    return " ".join(words)


def back_of(stretch: dict) -> bool:
    pts = stretch.get("points") or []
    return bool(stretch.get("back")) or len(pts) >= 3 and pts[0] == pts[-1]


BUJHTA = ("roshan", "roshan_p", "roshan_k", "roshan_kai", "dhuri")      # what is lit while it is spoken of: out when the picture opens again on another line


class Writer:
    """Writes one film: the shots, then each line's sentence."""

    RECIPE = re.compile(r"(?i)^(?P<a>.+?)\s+(?:aur\s+(?P<b>.+?)\s+)?(?:judkar|jud kar|se)\s+(?P<made>[\w⁺₁₀ᵢ+-]+)")
    PART_DOES = (("ghoom", "spin"), ("kas", "squeeze"), ("khul", "open"), ("band ho", "tight"), ("pakad", "grab"),
                 ("chhod", "leave"))

    def __init__(self, chhaya: dict, maps: dict, lines: list, flips: dict = None, states: dict = None):
        chhaya = close_ups(chhaya, maps)
        self.chhaya, self.lines = chhaya, lines
        # shots that play a flip-book: every frame paints the parts in, so a cut part that moves leaves its painted twin
        # behind (job cf5r's review: the lab's molecule, Jagendorf's tube); there things go as marks or kit drops
        flips = flips or {}
        flips = flips.get("lines") if isinstance(flips.get("lines"), dict) else flips     # flips.json: {"lines": {...}}
        self.flipped = {str(k).split("|")[0] for k, v in flips.items() if v and isinstance(v, list)}
        self.khadi_haalat = {str(k): str(v[-1]).rsplit("/", 1)[-1].rsplit(".", 1)[0] for k, v in flips.items() if v and isinstance(v, list)}      # the state in which each line leaves its picture
        # a line whose flip-book plays its shot's process states (cloud → electron going → proton alone) shows the
        # change itself: a kit move of it on top doubles it (job cf5s's review: two electrons left one hydrogen, L27)
        states = {str(k): {str(x).rsplit(".", 1)[0] for x in v} for k, v in (states or {}).items() if isinstance(v, list)}
        self.process_lines = {str(k) for k, v in flips.items() if isinstance(v, list) and len(v) >= 2 and
                              {str(x).rsplit(".", 1)[0] for x in v} <= states.get(str(k).split("|")[0], set())}
        self.shot_id = ""
        self.worlds = {norm(k): v for k, v in (maps.get("worlds") or {}).items()}
        self.duniya = {norm(d.get("naam")): d for d in chhaya.get("duniya") or []}
        self.vastu = {norm(v.get("naam")): v for v in chhaya.get("vastu_kosh") or []}
        self.molecules = chhaya_molecules(chhaya)    # the chhaya's molecules drawn from their smiles (any chapter)
        self.said = bole_naam.said(chhaya, lines, actor, studio_film.KIT["molecules"])     # every name the script says it by
        studio_film.SAID_NAMES.clear()
        studio_film.SAID_NAMES.update(self.said)
        from . import saancha
        self.name_flows()
        self.model = saancha.for_heading(chhaya.get("heading") or "")      # the heading's one checked model, where it has one
        self.rows = sorted(chhaya.get("lines") or [], key=lambda r: r.get("n") or 0)
        self.gaps: list = []
        self.here, self.wants = "", {}     # the world being written, and what each world's map must give
        self.thoughts: dict = {}           # a world's drawn wrong ideas, broken on their denial (kaam galatfahmi)
        self.ghosts: dict = {}             # a faint imagined thing drawn on a world, by its name, till it vanishes (mitna)
        self.arrows: dict = {}             # a world's last teer, which a later line can take away ("ulta teer mite")
        self.arrow_pts: dict = {}          # every teer's two ends, by its id: a ✕ that breaks or takes one away sits on it
        self.drawn_here: set = set()       # the shot's arrows and written words, so a line does not only redraw them
        self.sides_here = False            # the shot has written its two sides' words ("zyada" / "kam")
        self.written: dict = {}            # a word written on its thing (flown there), by the word, for a later join
        self.faint: set = set()            # (world, thing) a dekhna called faint or imagined: BIE draws it, no cut part
        self.last_zoom = dict(FIRST_ZOOM)
        self.soch_khule: list = []         # the cloud of a wrong thought that still stands (``soch_badal``)
        self.dher_khade: dict = {}         # the things that stand in numbers in a world till a line changes them (``tasveer_karo``)
        self.lau_khadi: dict = {}          # how well each flame of a world burns since the last line that spoke of it (``tasveer_karo.lau_khadi``)
        self.kone_khade: dict = {}         # how full each gauge in a corner stood last, by world (``tasveer_karo.kone_mein``)
        self.phool: dict = {}              # {line: [the state from which the thing came to be full, the word on which it is pressed from inside]} (``hote_hue``)
        self.haalat: dict = {}             # {line: [the drawn state its picture goes to, the word]} (``tasveer_karo``)
        self.poochha: list = []            # the "?" that stand on things till their question is answered: [(line, its id)]
        self.fading: list = []             # the last line's passing sketches (a claim, a pointer, a mark): faded next line
        self.numbers: dict = {}            # world -> {k: point}: places a line numbered in order ("number 1 par")
        self.fade_next: set = set()        # written words that sat on a thing that moves on: faded next line
        self.open_qs = []                  # the board's open questions (line, words), newest last
        self.things_now = {}               # each world of things as it stands now (bie/brain/vastu.py): it keeps its changes
        self.karo_lines = set()            # the lines code wrote from the maker's fixed form (karo), not from the dekhna
        self.kept: dict = {}
        self.stay_ends: list = []
        self.on_screen: list = []          # the shot's big words still on screen, and the parts a split left
        self.shot_pins: list = []          # the names standing on the shot's picture, kept in the camera's view
        uses = [r for r in self.rows if {"niyam", "misaal"} & set(self.kaam(r)) and not self.is_last(r)]
        self.use_n = int(uses[-1].get("n") or 0) if uses else 0
        self.khade_karo()

    def khade_karo(self) -> None:
        """A road that starts or ends at a thing of BIE's kit which the picture, rightly, does not paint ("NADPH → COOH sira"): the thing stands on plain ground of that picture, on the free spot nearest to the other end of its road. Until
        31 December 2026 such a line had no road at all (three lines of 11.7.2's five films)."""
        for row in self.rows:
            key = norm(row.get("duniya"))
            world = self.worlds.get(key)
            free = [p for p in (world or {}).get("clear") or [] if isinstance(p, list) and len(p) == 2]
            for stretch in re.split(r"[;|]", str(row.get("raasta") or "")) if free else []:
                stops = [re.sub(r"(?i)\(soch mein\)|\bwapas\b", "", n).strip() for n in re.split(r"→|->", re.sub(r"^[\w ]{1,16}:\s*", "", stretch.strip()))]
                stops = [n for n in stops if n]
                there = [p for n in stops for p in find(world, n)[:1]]
                for n in stops if len(stops) > 1 and there else []:
                    if not actor(n) or OUTWARD.match(n) or find(world, n):
                        continue
                    taken = [q for v in (world.get("at") or {}).values() for q in points_of(v)]
                    spots = [p for p in free if all(math.hypot(p[0] - q[0], p[1] - q[1]) >= 8 for q in taken) and p[1] <= 80]
                    if spots:
                        world = self.worlds[key] = dict(world, at={**(world.get("at") or {}), n: min(spots, key=lambda p: math.hypot(p[0] - there[0][0], p[1] - there[0][1]))})

    def world(self, name) -> dict:
        self.here = str(name or "")
        w = self.worlds.get(norm(name))
        if w is None:
            self.gaps.append(f"world {name!r}: no map")
            return {"at": {}}
        return w

    chup = False                                                     # while what is looked up is no need of the picture (``label``)

    def need(self, what: str, value=True) -> None:
        """What this world's map must give, recorded as the form is written (``needs``)."""
        if self.chup:
            return
        want = self.wants.setdefault(self.here, {"names": [], "people": False, "parts": [], "levels": False,
                                                 "air": False, "flow": "", "dive_from": "", "turn_after": ""})
        if isinstance(want[what], list):
            if value and norm(value) not in [norm(v) for v in want[what]]:
                want[what].append(value)
        else:
            want[what] = value

    def people(self, world: dict) -> list:
        """The people of a story's picture (face and mouth), recorded as a need of its map."""
        self.need("people")
        return list(world.get("people") or [])

    def find(self, world: dict, name) -> list:
        self.need("names", str(name or "").strip())
        return find(world, name)

    def find_loose(self, world: dict, phrase) -> list:
        got = find_loose(world, phrase)
        self.need("names", re.sub(r"(?i)\bke\b", "ka", POSTPOSITION.split(" " + str(phrase or "").strip() + " ")[-1].strip()))
        return got

    def route(self, world: dict, raasta) -> list:
        """``route``, with each place the raasta names recorded as a need of the world's map (job cf5's notes: the
        needs missed PS II, the kadi, the room's corners and the dam's waters)."""
        for stretch in re.split(r"[;|]", str(raasta or "")):
            for name in re.split(r"→|->", re.sub(r"^[\w ]{1,16}:\s*", "", stretch.strip())):
                plain = re.sub(r"(?i)\(soch mein\)|\bwapas\b", "", name).strip()
                plain = re.sub(r"\s*\((?:koshish|phir|wapas|[ ,])*\)\s*$", "", plain).strip()
                if plain and not OUTWARD.match(plain):
                    self.need("names", plain)
        return route(world, raasta or "")

    def from_to(self, world: dict, text: str):
        """The two ends "X se Y tak" names in a dekhna, as points of the picture, or None."""
        m = FROM_TO.search(text or "")
        if not m:
            return None
        a, b = self.find_loose(world, m.group(1)), self.find_loose(world, m.group(2))
        return (a[0], b[0], m.group(1), m.group(2)) if a and b else None

    # -- shots ------------------------------------------------------------------------------------------------------
    OPENERS = {"ab", "aur", "toh", "to", "par", "phir", "chalo", "jaise", "is", "isi", "yeh", "ye", "yahan", "haan", "lekin", "isliye"}

    def as_it_opens(self, shot: dict, text: str) -> None:
        """A world that comes back opens as this line needs it: what the maker set right on a word that says nothing yet
        ("Ab hamein t = 4 s par ...") is so when the shot opens, not undone before the learner (job ph23-b, 2.2c, line
        29: the scale, the chord and the triangle of an earlier shot went back one by one under the new line). Whatever the first word
        is, a thing that goes on it is not there when the shot opens, what goes out is out, and one that is not seen has its new words and numbers already: the board of the
        question before stood under "A se B: ..." for a second before its own came (2.4 g lines 34, 40 and 43)."""
        opening = re.match(r"\W*([\w'-]+)", text or "")
        if not opening:
            return
        chup = opening[1].lower() in self.OPENERS
        sentence, kept, naya = shot["sentences"][0], [], {}
        by_name = {t["naam"]: t for t in shot["vastu"]}
        for b in sentence.get("badlo") or []:
            x, maan = (by_name.get(b.get("thing")) or {}).get("maan"), b.get("maan") or {}
            if str(b.get("on") or "").lower() == opening[1].lower() and x is not None and (chup or maan.get("dikhe") == 0 or x.get("dikhe") == 0 and "dikhe" not in maan or maan and all(k in BUJHTA and not v for k, v in maan.items())):
                by_name[b["thing"]]["maan"].update(b.get("maan") or {})
                naya.setdefault(b["thing"], {}).update(b.get("maan") or {})
            else:
                kept.append(b)
        pehla = next((b for b in kept if (b.get("maan") or {}).get("dikhe") == 1), None)
        board = by_name.get((pehla or {}).get("thing")) or {}
        if board.get("card") == "naap.board" and not any(x["maan"].get("dikhe", 1) for x in shot["vastu"]):      # nothing else is there until the board comes: it stands there with its question from the start, and what it says is written on its word (2.4 g line 40: an empty screen for three seconds)
            likhe = {k: v for k, v in naya.get(board["naam"], {}).items() if k == "roshan_p" or re.fullmatch(r"p\d", k) and str(v).strip()}
            purane = [k for k, v in board["maan"].items() if re.fullmatch(r"p\d", k) and str(v).strip() and k not in likhe]
            if likhe or not purane:
                board["maan"].update({k: 0 if k == "roshan_p" else "" for k in likhe}, dikhe=1)
                pehla["maan"] = dict(likhe, **{k: v for k, v in pehla["maan"].items() if k != "dikhe"})
        if sentence.get("badlo"):
            sentence["badlo"] = kept = [b for b in kept if b.get("maan") != {}]
            if not kept:
                sentence.pop("badlo")

    def shots(self) -> list:
        runs, seen = [], {}
        for row in self.rows:
            if runs and norm(runs[-1]["world"]) == norm(row.get("duniya")) and \
                    (runs[-1]["world"].startswith(APNI[1]) or          # a chain's world is one place in which things go on happening: it is not cut into itself for its length (the ghost of a second view, bi6-g)
                     sum(len(self.text(r)) for r in runs[-1]["rows"]) + len(self.text(row)) <= 2 * studio_film.MAX_SHOT_CHARS):
                runs[-1]["rows"].append(row)
            else:
                runs.append({"world": str(row.get("duniya") or ""), "rows": [row]})
        out, prev = [], None
        self.halves_of = {}
        self.world_crowds = {}         # what crowds stood in each picture when the film last left it
        for i, run in enumerate(runs):
            w = self.world(run["world"])
            d = self.duniya.get(norm(run["world"])) or {}
            sid = f"S{i + 1}"
            first = seen.get(norm(run["world"]))
            seen.setdefault(norm(run["world"]), sid)
            kind = w.get("type") or ("photo" if str(d.get("scale")) in ASIDE_SCALES else "cutaway")
            dive = {"x": -1, "y": -1}
            came = w.get("from") or {}
            aside = str(d.get("scale")) in ASIDE_SCALES
            abstract = str(d.get("scale")) == "abstract"
            base = re.sub(r"(?i)\s*(paas se|kareeb se|ka model|ke andar|andar)\s*$", "", run["world"]).strip()
            if i and prev is not None and base != run["world"] and self.inside(base, prev["world"]):
                self.need("dive_from", prev["world"])        # a closer look at a thing of the world before
            if first and prev is not None and str((self.duniya.get(norm(prev["world"])) or {}).get("misaal_ka_mel") or ""):
                self.need("turn_after", prev["world"])       # back from an analogy: turned to line up with it?
            # an aside that stands for something (its world's misaal_ka_mel) maps it in a pin; a story or an everyday
            # example in an aside (the mustard field, the oil press of 12.6a) stands for nothing and has nothing to map
            analogy = aside and bool(str(d.get("misaal_ka_mel") or "").strip())
            if i and prev is not None and came and norm(came.get("world")) == norm(prev["world"]):
                dive = {"x": float(came["at"][0]), "y": float(came["at"][1])}
                analogy = analogy or bool(prev.get("analogy"))
                aside = aside or prev["aside"]
            elif i and prev is not None and not aside and not abstract and not prev["aside"] and not prev.get("abstract"):      # the picture before has a place of this very name ("patti ke andar" on the leaf's surface): the camera goes in there
                there = ((self.worlds.get(norm(prev["world"])) or {}).get("at") or {})      # (not by ``world``: what is asked from here on is asked of this run's own picture)
                way = next((points_of(v) for k, v in there.items() if norm(k) == norm(run["world"])), [])
                dive = {"x": float(way[0][0]), "y": float(way[0][1])} if way else dive
            turn = 0
            turned = w.get("turned") or {}
            if first and prev is not None and norm(prev["world"]) in [norm(x) for x in turned.get("after") or []]:
                # the turned picture's own places, and its own flow or none (the flat picture's flow runs the wrong way)
                turn, w = int(turned.get("turn") or 90), dict(w, at=dict(w.get("at") or {}, **(turned.get("at") or {})),
                                                             flow=turned.get("flow") or {})
            shot = {"id": sid, "title": run["world"], "key": self.key(run), "covers": [], "place": run["world"],
                    "aside": aside, **({"analogy": analogy} if aside else {}),
                    "visual": {"type": kind if kind in studio_film.VISUALS else "cutaway",
                               "image_prompt": self.prompt(run["world"], w, d, kind), "svg": "", "library": "",
                               "same_as": first or "", "turn": turn, "steps": [],
                               "parts": [{"id": p["id"], "name": p.get("name") or p["id"], "looks": p.get("looks") or "",
                                          "seen": p.get("seen") or "", "state": int(p.get("state") or 0),
                                          **({"hide": True} if p in (w.get("hidden") or []) else {})}
                                         for p in list(w.get("parts") or []) + list(w.get("hidden") or [])]},
                    "dive": dive, "enter": "", "mood": "", "sentences": []}
            if w.get("vastu"):                    # the things code draws on this picture, as they stand when it opens
                w["vastu_now"] = self.things_now.setdefault(norm(run["world"]), w.get("vastu_now") or vastu.things(w["vastu"]))
                shot["vastu"] = vastu.for_player(w["vastu_now"])
                shot["whole"] = bool(w.get("vastu_now"))      # a lean put code's scale under the subtitle (job ph21-a, L14)
            if abstract:
                # a scale or a graph is a picture of a quantity, not a place: the film cuts to it and back, as to an
                # analogy (job b1: the pH strip's two visits counted as two cuts of the one world)
                shot["abstract"] = True
            if i and prev is not None and dive["x"] == -1 and not aside and not abstract and not prev["aside"] and \
                    not prev.get("abstract"):
                # back out of a close-up of a thing this picture holds ("FNR, stroma side" into the thylakoid): the
                # camera pulls out from that thing, one world, not a cut (job b1, S2)
                close = re.split(r"\s*[,(]\s*|\s+(?:paas se|kareeb se|ka model|ke andar)\b", prev["world"])[0].strip()
                own = next((points_of(v) for k, v in (w.get("at") or {}).items() if norm(k) == norm(prev["world"])), [])      # this picture has a place of that very name: out of there
                there = own or (self.find(w, close) if close and close != run["world"] else [])
                if there and norm(close) != norm(run["world"]):
                    shot["enter"], shot["enter_at"] = "zoom_out", {"x": round(there[0][0]), "y": round(there[0][1])}
            if not turn:
                # what the camera keeps of the picture: its mapped things and its whole subject (studio_film.keep_in_frame)
                frame = film_frame.picture_frame(w)
                if frame["things"] or frame["subject"]:
                    shot["frame"] = frame
            sides = self.halves_of.get(norm(run["world"])) or halves(run["rows"])
            if sides:
                # N6: each half's name over it (demo L1); a return to the same two halves keeps their names
                self.halves_of.setdefault(norm(run["world"]), sides)
                shot["split"] = {"left": sides[0], "right": sides[1]}
            if i == len(runs) - 1 and any("ishaara" in self.kaam(r) for r in run["rows"]) and prev is not None:
                # the open question at the end: the camera comes out to the larger thing (vyakaran 18)
                # (the thylakoid is Chapter 11's larger thing: looked for, never asked of every world's picture; job
                # w5a-film-126a's needs carried a "thylakoid" into a seed's respiration film)
                inner = next(iter(self.find(w, prev["world"])), None) or next(iter(find(w, "thylakoid")), None)
                if inner:
                    shot["enter"], shot["enter_at"] = "zoom_out", {"x": round(inner[0]), "y": round(inner[1])}
            self.fading, self.on_screen, self.shot_pins = [], [], []   # a new picture starts clean
            self.soch_khule = []
            self.big_here = []             # the big words of a karo line, taken away by the next one
            self.drawn_here, self.sides_here, self.level_ids, self.texts_here = set(), False, [], {}
            self.last_pins = []
            self.kept = {}                 # a kit thing shone on this picture, where it stands (one of each)
            self.holding, self.slots = {}, {}   # what a carrier holds on this picture, and its empty place (``takes``)
            self.made_at = {}                    # where each thing made on this picture went
            self.stay_ends = []            # where the things that gathered on this picture stand
            self.flowing = False                                     # and its flow is not given yet
            self.flow_roads = []                                     # the roads its flows run (big words keep off them)
            self.word_xy = {}                                        # where each screen word stands now
            self.shot_id = sid
            for row in run["rows"]:
                self.cur_shot = shot
                for e in row.get("karo") or [] if isinstance(row.get("karo"), list) else []:      # the line's own form says in which state it leaves the picture
                    if isinstance(e, dict) and e.get("haalat"):
                        self.khadi_haalat[f"{sid}|{len(shot['sentences'])}"] = tasveer_karo.naam_haalat(e["haalat"])
                shot["sentences"].append(self.sentence(row, self.haalat_ka(w, f"{sid}|{len(shot['sentences'])}"), d))
                tasveer_karo.khade(self, shot["sentences"][-1], row)
                if first and len(shot["sentences"]) == 1 and shot.get("vastu"):
                    self.as_it_opens(shot, str(self.text(row)))
            self.flow_where_said(shot)
            self.remember_crowds(shot, run["world"], bool(first))
            if aside:
                self.analogy_pin(shot, run["rows"], w, d)
            for k, x in enumerate(shot["sentences"]):
                if f"{sid}|{k}" in self.process_lines and any(not m["loop"] for m in x["moves"]):
                    x["moves"] = [m for m in x["moves"] if m["loop"]]
                    self.alive(x, run["rows"][k], w, x["roman"], "")
            for x in shot["sentences"]:             # "laga" and "bana" on the counter named "ATP: laga / bana": one name there
                x["pins"] = [p for p in x.get("pins") or [] if not any(
                    q is not p and studio_film._tokens(p.get("label")) < studio_film._tokens(q.get("label"))
                    and math.hypot(float(p.get("x") or 0) - float(q.get("x") or 0), float(p.get("y") or 0) - float(q.get("y") or 0)) < 8
                    for q in x["pins"] if not q.get("card") and not p.get("card"))]
            self.leaves_when_done(shot)
            self.shown_once(shot)
            self.sizes(shot)
            self.words_not_things(shot, w, d)
            for k, x in enumerate(shot["sentences"]):
                named = self.named_places(self.haalat_ka(w, f"{sid}|{k}"), x["roman"])
                named += [q for q in x.pop("dekho", []) if not any(math.hypot(q["x"] - p["x"], q["y"] - p["y"]) < 6 for p in named)]      # and what the fixed form says is seen on each word
                if named:
                    x["names"] = named
            if sid in self.flipped:
                for k, x in enumerate(shot["sentences"]):
                    still = [a for a in x["acts"] if a.get("do") == "glow"]
                    for a in x["acts"]:
                        if a.get("do") != "glow":
                            self.gaps.append(f"{sid} line {k + 1}: part {a.get('part')!r} would {a.get('do')} on a "
                                             "flip-book shot (its painted twin stays); left out")
                    x["acts"] = still
            self.unused_parts(shot)
            if any(x.get("to_step", -1) >= 0 for x in shot["sentences"]) and not first:
                shot["visual"]["steps"] = [str(x) for x in w.get("states") or []]
            out.append(shot)
            prev = dict(run, aside=aside, abstract=abstract, analogy=analogy)
        return out

    def analogy_pin(self, shot: dict, rows: list, world: dict, duniya: dict) -> None:
        """An aside says what it stands for (BIE's aside rule: "the aside maps the analogy in a pin"; job b1's dam and
        lemon asides had none): an analogy's place the lines name gets "its name = what it stands for" from the world's
        misaal_ka_mel, at that place, on the line that names it; an example's reading the dekhna asks for ("pH lagbhag 2
        ka nishaan") gets "Nimbu ≈ pH 2" by the thing. Nothing when a pin of the shot already maps."""
        if any(studio_film.MAPPING.search(str(p.get("label") or "")) for x in shot["sentences"] for p in x.get("pins") or []):
            return
        pairs = []
        for part in re.split(r"\s*;\s*", str(duniya.get("misaal_ka_mel") or "")):
            if "=" in part:
                left, right = (x.strip() for x in part.split("=", 1))
                if left and right:
                    pairs.append((left, right))
        def said_in(phrase, text):
            return [w for w in bare(phrase).split() if len(w) >= 4 and re.search(r"(?<!\w)" + re.escape(w), norm(text))]

        for k, (row, x) in enumerate(zip(rows, shot["sentences"])):
            text = x.get("roman") or ""
            best = None
            for left, right in pairs:
                said = said_in(left, text)
                # where it is: its own name in the map, else the line's thing that shares its words ("Baandh ka paani"
                # for "deewaar ke peeche upar ka paani"), else the words after its last postposition
                share = [c for c in row.get("cheezein") or [] if self.find(world, c)
                         and set(w for w in bare(c).split() if len(w) >= 4) & set(bare(left).split())]
                at = (self.find(world, left) or (self.find(world, share[0]) if share else []) or
                      self.find_loose(world, left) or [None])[0]
                if said and at and (best is None or len(said) > best[0]):
                    best = (len(said), left, right, at)
            if best is None:
                # a line that says what the analogy stands for, not the analogy's own word ("Ek gram tel mein ... zyada
                # energy" over the balance, whose sparks stand for energy: 12.6c, S2): the pin is the analogy's thing,
                # named with what the line says (Navin's aside rule; job w6c had none)
                for left, right in pairs:
                    # the words in brackets too: they are often the book's own term ("(anabolism)", 12.6g)
                    said = [w for w in re.findall(r"[^\s()]+", norm(right))
                            if len(w) >= 4 and re.search(r"(?<!\w)" + re.escape(w) + r"(?!\w)", norm(text))]
                    at = (self.find(world, left) or self.find_loose(world, left) or [None])[0]
                    if said and at and (best is None or len(said) > best[0]):
                        best = (len(said), left, " ".join(said), at)
            if best:
                _, left, right, at = best
                if int(row.get("n") or 0) in self.karo_lines:
                    continue      # a line written in the fixed form shows what its form says, nothing added: the mapping
                                  # nobody said there sat on the moving bar and on the car (job ph20-a, L22 and L27)
                left = short_side(left, 3, last=True)          # "upar ka paani = lumen ke bahut H⁺"
                short = short_side(right, 4)
                label = f"{left} = {short}"
                # a pin already naming that place carries the mapping (k18's dam: "Balti ka paani" and "balti ka paani
                # = stroma" stood on each other)
                own = next((p for p in x["pins"] if not p.get("card") and math.hypot(float(p["x"]) - at[0],
                                                                                      float(p["y"]) - at[1] + 4) < 8), None)
                if own:
                    own["label"] = f"{own['label']} = {short}" if norm(left) in norm(own["label"]) or \
                        norm(own["label"]) in norm(left) else label
                else:
                    x["pins"].append({"label": label, "x": _clip(at[0], 3, 97), "y": _clip(at[1] - 4, 3, 76),
                                      "card": False, "bubble": False})
                return
            reading = re.search(r"\b(ph|taapmaan|temperature)\s+lagbhag\s+(\d+(?:\.\d+)?)\s+ka\s+nishaan", norm(row.get("dekhna")))
            thing = next((c for c in row.get("cheezein") or [] if not actor(c) and self.find(world, c)), "")
            if reading and thing and spoken(text, thing):
                at = self.find(world, thing)[0]
                name = {"ph": "pH", "taapmaan": "taapmaan", "temperature": "temperature"}[reading.group(1)]
                label = f"{thing} ≈ {name} {reading.group(2)}"
                own = next((p for p in x["pins"] if norm(p.get("label")) == norm(thing)), None)
                if own:
                    own["label"] = label          # the thing's own name carries its reading
                else:
                    x["pins"].append({"label": label, "x": _clip(at[0], 3, 97), "y": _clip(at[1] - 4, 3, 76),
                                      "card": False, "bubble": False})
                return

    def inside(self, base: str, other: str) -> bool:
        """Whether a thing (the base of a closer world's name: "Mitchell" of "Mitchell ka model") is in another world:
        in its name, its places or its lines' things."""
        d = self.duniya.get(norm(other)) or {}
        things = [other] + list(d.get("jagahen") or []) + [c for r in self.rows if norm(r.get("duniya")) == norm(other)
                                                           for c in r.get("cheezein") or []]
        b = bare(base)
        return bool(b) and any(b in bare(t) or bare(t) in b for t in things if len(bare(t)) >= 3)

    def unused_parts(self, shot: dict) -> None:
        """A cut part nothing acts on is not cut (BIE's parts rule): it stays in the picture."""
        acted = {a.get("part") for s in shot["sentences"] for a in s.get("acts") or []} | \
                {a.get("with_part") for s in shot["sentences"] for a in s.get("acts") or []}
        shot["visual"]["parts"] = [p for p in shot["visual"]["parts"] if p["id"] in acted or p.get("hide")]

    def text(self, row: dict) -> str:
        n = int(row.get("n") or 0)
        return str((self.lines[n - 1] if 0 < n <= len(self.lines) else {}).get("roman") or row.get("says") or "")

    def kaam(self, row: dict) -> list:
        k = row.get("kaam") or []
        return [k] if isinstance(k, str) else list(k)

    def key(self, run: dict) -> str:
        """The shot's takeaway: its first line's own words (the script never changes)."""
        return self.text(run["rows"][0])[:120] or run["world"]

    def prompt(self, name: str, world: dict, duniya: dict, kind: str = "cutaway") -> str:
        """The picture's prompt: the map's own when it has one, else the chhaya's layout of the world; a cutaway says
        so, as BIE's aside rule reads it (studio_film.CUTAWAY_INSIDE)."""
        given = str(world.get("prompt") or "")
        if len(given) >= 60:
            return given
        things = [v for v in self.vastu.values() if norm(v.get("duniya")) == norm(name)]
        looks = "; ".join(f"{v.get('naam')}: {v.get('asli_shakal')}, {v.get('rang')}" for v in things[:8])
        how = "A photoreal cutaway, cut open so its inside shows" if kind == "cutaway" else "A real photograph"
        return (f"{how}: {name}. {duniya.get('cheezon_ki_jagah') or ''} {looks}. 16:9; the whole subject inside the "
                "picture on a plain ground, with clear room on every side and the bottom sixth plain (the camera leans "
                "in without cutting it), no text, no labels.").strip()

    def is_last(self, row: dict) -> bool:
        return int(row.get("n") or 0) == len(self.rows)

    def part(self, row: dict) -> str:
        """The film's whole picture (studio_film.PARTS): a recall is what came before, a question opens, the rule put
        to use is the use, the open question at the end opens the next film."""
        kaam, n = self.kaam(row), int(row.get("n") or 0)
        if "yaad" in kaam:
            return "prerequisite"
        if "sawaal" in kaam and n <= len(self.rows) // 4 or self.is_last(row) and "ishaara" in kaam:
            return "hook"
        if n == self.use_n:
            return "use"
        return "concept"

    def places(self, row: dict, world: dict) -> list:
        return [(c, self.find(world, c)) for c in row.get("cheezein") or []]

    # -- one line -----------------------------------------------------------------------------------------------------
    def sentence(self, row: dict, world: dict, duniya: dict) -> dict:
        n = int(row.get("n") or 0)
        text = self.text(row)
        voice = str((self.lines[n - 1] if 0 < n <= len(self.lines) else {}).get("voice") or "")
        s = {"roman": text, "voice": voice, "pins": [], "arrows": [], "effects": [], "focus": [],
             "zoom": dict(FIRST_ZOOM), "moves": [], "grows": [], "fuses": [], "reacts": [], "cycles": [], "acts": [],
             "step": 0, "count": {"x": 50, "y": 86, "groups": [], "then": []}, "teaches": [], "beyond": "",
             "part": self.part(row), "real_time": "", "to_step": -1, "words": [], "sketch": [], "unsketch": [],
             "board": {"add": [], "lit": ""}, "sounds": [], "voices": []}
        kaam, kriya = self.kaam(row), str(row.get("kriya") or "")
        word = on_word(text, row.get("shabd") or "") or on_word(text, text.split(" ")[0])
        self.cur_world = world
        self.line_spaces = []               # the spaces this line's words are set in (the camera's close-up, demo v2)
        self.pending_arrows = []            # (word, thing, on): an analogy's "= name" pointing at its part, drawn when settled
        self.background(s, row, world, duniya)
        self.scale_numbers(s, world)
        phir = {str(e["bada"]) for e in row.get("karo") or [] if isinstance(e, dict) and e.get("bada")}
        self.big_same = {t: (x, y) for t, x, y in self.big_here if t in phir}      # said again on this line: it stays where it stands ("REACTANTS" went and came on itself: 11.10.4 b, line 4)
        s["words"] += [{"text": t, "do": "gone", "on": "", "x": x, "y": y, "parts": [], "to": [], "colour": ""} for t, x, y in self.big_here if t not in phir]      # a large word of the form's goes with its line, whoever writes the next ("REACTANTS" stood through the next two)
        self.big_here = []
        if row.get("karo"):
            return self.by_karo(s, row, world, text, word, kaam)
        # what moves, joins or breaks: the line's kriya on its own word (E1, E4)
        if self.atom_by_atom(s, row, world, text):
            pass                            # one molecule becoming another, its own atoms going and coming (badle)
        elif self.needles(s, row, world, word) or self.push(s, row, world, text, word) or \
                self.arrow_line(s, row, world, text, word):
            pass                            # a needle, a push or an arrow: the road is the arrow's, nothing travels it
        elif kriya in HISAAB_KRIYA and self.by_hisaab(s, row, world, text):
            pass                            # what breaks or joins, from the chhaya's hisaab (any chapter's molecules)
        elif kriya in ("aana-jaana", "le jaana") or \
                (kriya in ("bharna-khaali", "pakadna-chhodna") and str(row.get("raasta") or "").strip()):
            # bharna-khaali with a raasta: what fills goes its road (job cf5r's review, line 42: no water went up the
            # pump's pipe, only the meter spun)
            self.journey(s, row, world, kaam, text)
        elif kriya == "judna":
            self.joining(s, row, world, text)
        elif kriya == "tootna":
            self.breaking(s, row, world, text, word)
        elif kriya == "failna":
            self.spreading(s, row, world)
        elif kriya == "ghoomna":
            self.part_act(s, row, world, "spin", required=True)
        elif kriya == "dhoondhna":
            self.searching(s, row, world, word)
        elif kriya == "naapna":
            self.measuring(s, row, world, word)
        elif kriya == "mitna":
            self.vanishing(s, row, world, word)
        elif kriya == "bharna-khaali":
            self.filling(s, row, world, word)
        elif kriya == "ginna":
            self.counting(s, row, world, word)
        elif kriya == "chamakna" and self.numbered_places(row, world):
            self.numbering(s, row, world, word)
        elif kriya == "chamakna":
            # what the dekhna says shines first ("chloroplast mein ek thylakoid ki gulabi membrane chamke": the
            # membrane, not the chloroplast; job k8's rehearsal, L2 lit the chloroplast's envelope)
            clause = next((c for c in re.split(r"[;,]", norm(row.get("dekhna"))) if re.search(r"chamk|chamak", c)), "")
            ahead = clause[:clause.find("chamk") if "chamk" in clause else len(clause)]
            order = sorted(self.places(row, world), key=lambda cp: -max([ahead.rfind(w) for w in norm(cp[0]).split()
                                                                           if len(w) >= 4] or [-1]))
            for c, ps in order:
                if ps:
                    p = ps[0]
                    painted = {actor(x) or norm(x) for x in world.get("painted") or []}
                    if actor(c) and actor(c) not in painted and not part_of(world, c):
                        # a kit thing the picture does not paint is not there to shine: one comes up, big, and a ring
                        # marks it (job cf5t's review: a sparkle on empty lumen)
                        here = [_clip(p[0]), _clip(p[1], 4, BAND_TOP)]
                        inside = self.said_area(row, world, c)
                        if inside and not in_poly(inside, here):
                            # "lumen mein H⁺ ki bheed": the H⁺ that shines stands in the lumen, not where the map's
                            # H⁺ point fell (job k13, L16: one shone in the stroma above the sac and stayed 8 lines)
                            here = into(inside, here)
                        was = self.kept.get(actor(c))
                        if not (was and math.hypot(was[0] - here[0], was[1] - here[1]) < 10):
                            # one of it on the picture: shone again, the same one is ringed (job k8, L20: two electrons)
                            s["moves"].append({"what": actor(c), "colour": COLOUR.get(actor(c), "gold"), "label": "",
                                               "points": [[_clip(p[0] - 2), _clip(p[1] + 7, 4, BAND_TOP)], here],
                                               "count": 1, "ms": round(max(1600.0, 0.62 * seconds(text) * 1000)), "loop": False,
                                               "to": "", "by": "", "size": 2.2, "stay": True})   # comes up once, not again and again
                            self.kept[actor(c)] = here
                        # the ring marks the one that shone, where it stands (job k14, L16: it rang the map's H⁺ point
                        # in the stroma, an empty ring, while the H⁺ stood in the lumen)
                        s["sketch"].append(sk(f"chamak{n}", "ring", [[here[0], here[1]], [_clip(here[0] + 4), here[1]]],
                                              "gold", word))
                    elif self.area_mark(world, c):
                        self.light_area(s, row, self.area_mark(world, c), on_word(text, c) or word)
                    else:
                        s["sketch"].append(sk(f"chamak{n}", "sparkle", ps[:1], "gold", word))
                    break
        for k in sorted({int(x) for x in re.findall(r"(?i)\bnumber\s*(\d)\b", str(row.get("dekhna") or ""))}):
            at = self.numbers.get(norm(row.get("duniya")), {}).get(k)
            if at and kriya != "chamakna":
                s["sketch"].append(sk(f"num{row.get('n')}-{k}", "sparkle", [[at[0], _clip(at[1] - 1, 4, BAND_TOP)]], "gold", word))
        self.ghost(s, row, world, word)
        self.change(s, row, world, text, word, kriya)
        self.both_crowds(s, row, world)
        self.level_fall(s, row, world, text, word)
        self.atp_turns(s, row, world)
        self.close_question(s, row)
        self.jawab_mila(s, row)
        self.open_question(s, row, text)
        if re.search(r"chamk|chamak", norm(row.get("dekhna"))) and not any(x["kind"] in ("sparkle", "ring", "area") for x in s["sketch"]):
            # a thing that shines gets the sparkle on it ("medal chamke", "khaali jagah chamke": the place the words
            # name first); a person's idea shines by the head
            persons = self.persons()
            dek = norm(row.get("dekhna"))
            named = re.search(r"([\w⁺ ]{3,40}?)\s+chama?k", dek)
            shine, shine_name = None, ""
            if named:
                # "FNR stroma ki taraf chamke": FNR shines, on its stroma side; the side is no thing (job b1, L9: a
                # sparkle on "zyada wali taraf" at the bottom of the picture)
                words_ = re.sub(r"\s+\w+\s+k[ie]\s+(?:taraf|or)$", "", named.group(1)).split()
                for k in (2, 3, 1):
                    got = find_loose(world, " ".join(words_[-k:])) if len(words_) >= k else []
                    if got and not any(norm(c) in persons for c in [" ".join(words_[-k:])]):
                        shine, shine_name = got[0], " ".join(words_[-k:])
                        break
            if shine is None:
                shine_name, shine = next(((c, ps[0]) for c, ps in self.places(row, world)
                                          if ps and norm(c) not in persons and norm(c).split()[-1] in dek), ("", None))
            gathered = [m["points"][-1] for m in s["moves"] if m.get("stay") and shine_name and
                        m.get("what") == actor(shine_name)]
            if gathered:
                shine = centre(gathered)       # "unke plus chinh chamkein": the ones that just gathered (job b1, L32)
            if shine is None and any(norm(c) in persons for c in row.get("cheezein") or []):
                people = self.people(world)
                if people:
                    face = people[0]["face"]
                    shine = [_clip(face[0] + 18), _clip(face[1] - 12)]
            # a kit thing or the light that shines lights itself, not the space it stands in (job k8, L18: "electron
            # chamak kar upar uchhle" lit the whole stroma above the sac)
            space = self.area_at(world, shine) if shine and not actor(shine_name) else []
            if space and self.area_share(world, space) <= 35:
                # a space the dekhna says shines lights as a whole (job k7, L10: "dono membrane ke beech ki patli jagah
                # chamke" sparkled at one point of the band)
                self.light_area(s, row, space, word)
            elif shine:
                s["sketch"].append(sk(f"chamak{n}", "sparkle", [shine], "gold", word))
        self.part_act(s, row, world, "", required=False)     # a part the dekhna says acts ("uska sir ghoome")
        self.empty_place(s, row, world, word)
        self.soft_lit(s, row, world, word)
        # a magnifier that searched fades on the next line's word, as what it looked for is found or not (job cf5t's
        # review: the lens stood on through "mila hi nahi")
        s["unsketch"] += [{"id": i, "how": "fade", "on": word if i.startswith("lens") else ""} for i in self.fading]
        self.screen_words(s, row, world, text, word, kaam)
        self.word_life(s, row, world, word)
        self.words_on_things(s, row, world, text, word)
        self.meanings(s, row, world, text, word, kaam)
        self.names_by(s, row, world, text, word)
        self.exam_mark(s, row, text, kaam)
        self.exam_swap(s, row, world, text, word, kaam)
        self.cannot_cross(s, row, world, text, word)
        self.analogy_map(s, row, world, text, word, kaam)
        self.graph(s, row, text, word)
        self.table(row)
        self.empty_road(s, row, world, word)
        self.shrink_away(s, row, world, text, word)
        self.levels(s, row, world, text)
        self.alive(s, row, world, text, word)
        # job k6's look (11.6.3b): L16's ring stood in the empty lumen to L26 and "JAGAANA", written on the electron of
        # L20, stood on after the electron had gone; a line's marks are its own, a numbered place ("jagah") stays
        # the thing shone before is the one that goes on: its next trip starts where it stands and takes it along
        # (job k8: the electron that jumped at L18 stood above PS II to L26 while another one ran the chain at L21)
        for m in s["moves"]:
            was = self.kept.get(m.get("what")) if m.get("what") in ONE_TRAVELLER else None
            if was and not m.get("loop") and not m.get("stay") and int(m.get("count") or 1) == 1 and len(m.get("points") or []) >= 2:
                m["points"] = [list(was)] + m["points"][1:]
                m["from_kept"] = True
                self.kept.pop(m["what"], None)
        self.fading = sorted({x["id"] for x in s["sketch"] if re.match(r"(kabhi|naksha|cross|nishaan|sahi|lens|chamak|ring|num|nahiraah|area|exam|raah|naam\d|ginti|guna|sui|naap)", x["id"])}
                             | {x["id"] for x in s["sketch"] if x["id"] in self.fade_next})
        self.fade_next = set()
        # the sound of what the line itself says first ("pump" in the line: a pump, not the water it lifts), and no
        # water sound on a line where only other things go (job cf5s's review: water on an electron, L2; L42's pump)
        movers = {m["what"] for m in s["moves"] if not m.get("loop")}
        movers |= {i.get("what") for r in s["reacts"] for i in r.get("inputs") or []}
        if self.hushed(s, row, world):
            s["hush"] = True
        flowing = actor((world.get("flow") or {}).get("what") or "") if getattr(self, "flowing", False) and not s.get("hush") else ""
        for spoken_word, sound in sorted(SCENE_SOUND, key=lambda ws: ws[0] not in norm(text)):
            if spoken_word in norm(row.get("dekhna")) or spoken_word in norm(text):
                # a sound for what happens, not for a word (job k7: water on "teen" because the dekhna named PS II's
                # water part, a crowd's murmur under one H⁺): water only when water goes, a crowd only where people are
                if sound == "water" and not ("water" in movers or flowing == "water"
                                             or any(e.get("type") == "level" for e in s["effects"])):
                    continue
                if sound == "murmur" and not world.get("people"):
                    continue
                s["sounds"].append({"kind": sound, "on": on_word(text, spoken_word) or word})
                break
        kinds = []
        s["sounds"] = [x for x in s["sounds"] if not (x["kind"] in kinds or kinds.append(x["kind"]))]
        own = {m["what"] for m in s["moves"] if not m.get("loop")}
        if own and s["reacts"]:
            s["moves"] = [m for m in s["moves"] if not (m.get("loop") and m["what"] in own and not m.get("crowd"))]
        self.shot_pins += s["pins"]
        self.last_pins = list(s["pins"])
        gone_ids = {u.get("id") for u in s["unsketch"]}
        self.texts_here = {k: v for k, v in getattr(self, "texts_here", {}).items() if k[0] not in gone_ids}
        self.clear_words(s, world)
        self.place_meanings(s, text, word)
        if getattr(self, "tick_by_word", ""):
            # the ✓ "by the paper" stands by the word that flew onto the paper, where it landed
            flown = [x["points"][0] for x in s["sketch"] if x["id"].startswith("likh") and x["kind"] == "text" and x.get("points")]
            for x in s["sketch"]:
                if flown and x["id"] in (self.tick_by_word, self.tick_by_word + "f"):
                    dx = -6 if x["id"].endswith("f") else 0
                    x["points"] = [[_clip(flown[-1][0] + 2 + dx), _clip(flown[-1][1] - 8, 4, BAND_TOP)]]
            self.tick_by_word = ""
        for k, x in enumerate(s["sketch"]):
            if x["kind"] == "text" and x.get("points"):
                self.texts_here[(x["id"], n, k)] = (x["points"][0][0], x["points"][0][1], x.get("text") or "")
        marks(s)
        for m in s["moves"]:
            if not m.get("loop") and int(m.get("count") or 1) == 1 and not float(m.get("size") or 0) \
                    and m.get("what") not in ("water", "light"):
                m["size"] = 2.0
        small = {"H2O", "O2", "CO2", "H+", "e-", "H", "O"}
        for r in s["reacts"]:
            if not float(r.get("size") or 0) and {i.get("what") for i in r.get("inputs") or []} <= small:
                r["size"] = 2.4
        self.manners(s, row, text)
        # what the line is about, as BIE's writer read it: a line may point at its thing ("us molecule se", "Kyun?", "use
        # toda jaata hai") without its name, and the checks must know it from a thing no line speaks of (E8, the names)
        self.remember_made(s)
        if norm(row.get("kriya")) == "tootna":
            for r in s["reacts"]:
                for x in r.get("inputs") or [] if r.get("split") else []:
                    if not str(x.get("came") or "").strip():
                        x["breaks"] = True               # "starch, fat aur protein toot rahe the": each stands there and breaks
        self.unnamed(s, text)
        about = {actor(c) for c in row.get("cheezein") or []} - {""}
        about |= {m["what"] for m in s["moves"] if m["what"] in studio_film.SPRITES and not m.get("loop")}
        if about:
            s["about"] = sorted(about)
        self.badle_alone(s)
        s["zoom"] = self.camera(s, row, world, kaam)
        if s.get("badle") or s.get("milao"):
            s["zoom"] = {"x": 50, "y": 50, "scale": 1.0}     # the whole molecule stays in sight while it changes
        return s

    @staticmethod
    def pointed(world: dict, standing: set, s: dict, text: str) -> list:
        """The teacher's finger: a word or a number that stands on the screen and that the line says lights for a moment
        as it is said ("upar chadhna Δx hai aur aage badhna Δt": the triangle's Δx, then its Δt). Navin, 23 November 2026:
        "bolte huye screen par wahi step par dhyan jata hai jo ho rha hai". Only what stands there once (a 5 on two axes
        points nowhere), and not where the maker already does something on that word; three in a line at most."""
        here = [(b[0], b[1]) for b in vastu.boxes(world) if b[1]]
        plain = studio_film._plain(text)
        busy = [p for x in (s.get("badlo") or []) + s["sketch"] + s["words"] if x.get("on")
                for p in [samay.place_of(studio_film._plain(str(x["on"])), plain)] if p is not None]
        found = []
        for thing, words in here:
            number = re.fullmatch(r"[−-]?\d+(?:\.\d+)?", words)
            if len(words) > 24 or UNIT_WORD.fullmatch(words) or number and world[thing]["card"].get("naksha"):
                continue                                 # a scale's own numbers: "Δt = 2 s" is not the 2 of the time axis
            if number:                                   # the whole number, never the 3 of "3.84" or of "t³"
                whole = re.search(r"(?<![\w.])" + re.escape(words) + r"(?![\w.]*\d)", plain)
                at = whole.start() if whole else None
            else:
                at = samay.place_of(studio_film._plain(words), plain)
                if at is None and " " in words:          # an axis's own name: the line writes "x(m)", the graph "x (m)"
                    close = studio_film._plain(words).replace(" ", "")
                    at, words = (samay.place_of(close, plain), words) if len(close) > 2 else (None, words)
            if at is None or plain[at - 1:at] == "(" or (thing, words) not in standing or sum(1 for w in here if w[1] == words) > 1:
                continue                                 # nor the t₂ inside "x(t₂)"
            if all(abs(at - p) > 5 for p in busy) and all(abs(at - f[0]) > 5 for f in found):
                close = studio_film._plain(words).replace(" ", "")
                found.append((at, {"thing": thing, "bola": words, "on": words if samay.place_of(studio_film._plain(words), plain) is not None or number else close}))
        return [f[1] for f in sorted(found, key=lambda f: f[0])[:3]]

    @staticmethod
    def on_the_scale(world: dict, s: dict, text: str) -> list:
        """The teacher's finger on an axis: a value the line gives by its quantity's own name ("t = 3 s par") is ringed on
        the axis of that name (job ph24-a, 2.2d, lines 11 and 12: "yeh P₁ hai, t = 3 s par" was said over a graph that
        stood still, and the learner had to find the 3). Never a bare "2 s", which is as often a length of time. "Har 2 m
        par ek nishaan" rings the axis's first two marks, one step apart (line 2)."""
        plain, out = studio_film._plain(text), []
        for naam, thing in world.items():
            maan = thing["maan"]
            if not maan.get("dikhe", 1) or not (thing["card"].get("naksha") or {}).get("X"):
                continue
            here = [b for b in vastu.boxes({k: v for k, v in world.items() if k == naam or k == thing["par"]}) if b[0] == naam and b[1]]
            for key, anchor in (("x_naam", "middle"), ("naam", "middle"), ("y_naam", "end")):
                axis = re.fullmatch(r"\s*([^\s()]{1,4})\s*\(([^()]{1,8})\)\s*", str(maan.get(key) or ""))
                if not axis:
                    continue
                ticks = {g["text"] for g in vastu.draw(thing["card"], maan, vastu._chain(world, thing)[3])
                         if g["kind"] == "text" and g["anchor"] == anchor and re.fullmatch(r"[−-]?[\d.]+", g["text"])}
                step = re.search(r"(?i)\bhar\s+(\d+(?:\.\d+)?|aadhe|ek)\s+(%s|%s)\b" % (re.escape(axis[2]), HAR_UNIT.get(axis[2], axis[2])), plain)
                want = {"aadhe": 0.5, "ek": 1.0}.get(step[1].lower(), None) if step and not step[1][0].isdigit() else float(step[1]) if step else 0
                if step and abs(want - float(maan.get(key[0] + "_kadam", maan.get("kadam", 0)) or 0)) < 1e-9:
                    first = [b for b in here if b[1] in ticks]
                    first = sorted((b for b in first if (abs(b[5] - max(x[5] for x in first)) < 0.2) == (anchor == "middle")),
                                   key=lambda b: b[2] if anchor == "middle" else -b[3])
                    out += [(step.start(1), [round((b[2] + b[4]) / 2, 2), round((b[3] + b[5]) / 2 * 100 / vastu.HIGH, 2)],
                             max(1.7, (b[4] - b[2]) / 2 + 0.7), step[1]) for b in first[1:3]]
                for m in re.finditer(r"(?<![\w.])%s\s*=\s*([−-]?\d+(?:\.\d+)?)\s*%s(?![\w²⁻/])" % (re.escape(axis[1]), re.escape(axis[2])), plain):
                    said = vastu.words("{v|~4}", {"v": float(m[1].replace("−", "-"))})
                    box = [b for b in here if b[1] == said and said in ticks]
                    box = sorted(box, key=lambda b: b[3], reverse=anchor == "middle")[:1] if len(box) > 1 else box
                    for b in box:
                        at = [round((b[2] + b[4]) / 2, 2), round((b[3] + b[5]) / 2 * 100 / vastu.HIGH, 2)]
                        if all(math.hypot(x["points"][0][0] - at[0], x["points"][0][1] - at[1]) > 3 for x in s["sketch"] if x.get("points")):
                            out.append((m.start(1), at, max(1.7, (b[4] - b[2]) / 2 + 0.7), m[1]))
        return sorted(out)[:3]

    def by_karo(self, s: dict, row: dict, world: dict, text: str, word: str, kaam: list) -> dict:
        """A line the maker wrote in the fixed form (``KARO``): code does exactly what it says, nothing guessed from the
        dekhna. Its marks fade on the next line unless one says ``rahe``."""
        n = int(row.get("n") or 0)
        s["unsketch"] += [{"id": i, "how": "fade", "on": ""} for i in self.fading]
        keep, zoom = [], None
        now = world.get("vastu_now") or {}
        if not now:                                      # on a painting: what an earlier line has written and this one does not speak of is not there, and nothing runs on behind it ("stoma" stood under the closed pore for three lines, and letters of water went through a cell of which the line tells another thing)
            old = sorted({k[0] for k, v in getattr(self, "texts_here", {}).items() if k[0] not in self.fading and not str(k[0]).startswith("karo")})
            s["unsketch"] += [{"id": i, "how": "fade", "on": ""} for i in old]
            self.texts_here = {k: v for k, v in getattr(self, "texts_here", {}).items() if k[0] not in old}
            s["words"] += [{"text": w, "do": "gone", "on": "", "x": 50, "y": 14, "parts": [], "to": [], "colour": ""} for w in self.on_screen if isinstance(w, str) and not any(e.get("bada") == w for e in row["karo"] if isinstance(e, dict))]
            self.on_screen = []
            s["hush"] = s["likhi"] = True
        standing = {(b[0], b[1]) for b in vastu.boxes({k: dict(v, maan=dict(v["maan"], dikhe=1)) for k, v in now.items()}) if b[1]}
        stood = [tuple(b[2:]) for b in vastu.boxes(now) if b[1]]           # the words here as the line begins: they go only as it is said
        changed, put, gaye = set(), [], []              # put: the words this line writes, so the next ones keep off them
        shuru_me = {k: dict(v["maan"]) for k, v in now.items()}
        for k, e in enumerate(row.get("karo") or []):   # the world's own things change first: marks go where they go
            got = things_change(now, e) if isinstance(e, dict) else None
            if not got:
                continue
            try:
                new = vastu.change(now, *got)
            except vastu.VastuError as exc:
                self.gaps.append(f"line {n}: {exc}")
                continue
            changed.add(k)
            quick = set(new["maan"]) <= {"dikhe"}
            amount = any((new.get("maan") or {}).keys() & {p for p, x in (now[new["thing"]]["card"].get("maan") or {}).items()
                                                           if x.get("dheere")})
            s.setdefault("badlo", []).append(dict(new, on=on_word(text, e.get("shabd") or "") or word,
                                                  ms=1 if e.get("jhat") else 500 if quick else round(max(900.0, min(2600.0, 450 * seconds(text)))),
                                                  **({"dheere": True} if amount and not quick else {}), **({"kshan": float(e["kshan"])} if isinstance(e.get("kshan"), (int, float)) else {})))      # kshan: the moment of its own motion it gets to
        # a mark on a thing this line moves is drawn where the thing goes, not where it leaves (job ph19-k1b, 2.1d line
        # 21: the arrows stayed on the rail car's old place as it went, and the labels ran into each other)
        goes = {}
        for e in row.get("karo") or []:
            if isinstance(e, dict) and e.get("chale") and karo_point(world, e.get("tak")):
                goes[norm(e["chale"])] = karo_point(world, e["tak"])

        def tab(name, word_):
            """Where a name was on an earlier word of the line, before what moves on a later one."""
            moved, till = {k: dict(v, maan=dict(shuru_me[k])) for k, v in now.items()}, text.lower().find(str(word_ or "").lower())
            for x in row.get("karo") or []:
                got = things_change(moved, x) if isinstance(x, dict) else None
                if got and vastu.named(moved, got[0])[0] and text.lower().find(str(x.get("shabd") or "").lower()) <= till:
                    moved[vastu.named(moved, got[0])[0]]["maan"].update(got[1])
            return vastu.spot(moved, name)

        def here(name):
            return goes.get(norm(name)) or karo_point(world, name)

        def waits(name):
            """The things whose change moves what a mark stands on: the mark comes when they are done."""
            moving = vastu.moved_by(now, str(name)) if now else []
            return {"wait": moving} if moving else {}

        def clear(words, tries, size, mera=""):
            """Where words stand clear of the world's things (its numbers, its bar): only in a world of things. ``mera``: the thing, and the place of it, that they are written by."""
            w, h = vastu.lambai(words) * size + 0.6, size * 1.1
            me = vastu.kshetra_ke_shabd(now, mera, w, h) if mera else []      # a word of an area stands in it
            at = vastu.free_place(now, w, h, me + tries, put + stood, vastu.ASK_FOOT * vastu.HIGH / 100 if "?" in text else 1.2, bool(me))
            put.append((at[0] - w / 2, at[1] * vastu.HIGH / 100 - h / 2, at[0] + w / 2, at[1] * vastu.HIGH / 100 + h / 2))
            return at
        for k, e in enumerate(row.get("karo") or []):
            verb = karo_verb(e)
            what, sid = e.get(verb), f"karo{n}-{k}"
            there = [] if now else next((p for x in (e.get("kiska"), e.get("par"), e.get("tak"), what) if isinstance(x, str) and (p := karo_point(world, x))), [])
            if there:                                    # on a painting: where this is seen, and on which word (a pause before it is the camera's: ``studio_film.quiet_turns``)
                s.setdefault("dekho", []).append({"on": on_word(text, e.get("shabd") or "") or word, "x": round(float(there[0]), 1), "y": round(float(there[1]), 1)})
            if k in changed or verb in ("", "badlo"):
                continue
            on = on_word(text, e.get("shabd") or "") or word
            at = karo_point(world, what) if isinstance(what, str) else []
            if tasveer_karo.dikhao(self, s, row, world, text, e, verb, sid, on):
                if e.get("rahe"):
                    keep += [x["id"] for x in s["sketch"] if x["id"] == sid or x["id"].startswith(f"{sid}~")]
                continue
            if verb == "chale":
                goal, p = karo_point(world, e.get("tak")), part_of(world, what)
                if not goal:
                    continue
                if p and len(p.get("box") or []) == 4:
                    if ON_WHEELS.search(" ".join(str(p.get(x) or "") for x in ("name", "id"))):
                        goal = [goal[0], at[1]]          # a vehicle keeps to its own rails or road
                    pusher = part_of(world, e.get("saath")) if e.get("saath") and not INSTRUMENT.search(str(e["saath"])) else {}
                    s["acts"].append({"part": p["id"], "do": "push" if pusher else "go",
                                      "toward": [_clip(goal[0]), _clip(goal[1])], "turns": 0, "rider": "",
                                      "with_part": pusher.get("id", ""), "follow": False, **({"on": on} if e.get("shabd") else {})})
                elif at:
                    s["moves"].append({"what": actor(what) or "dot", "colour": COLOUR.get(actor(what), "gold"),
                                       "label": "" if actor(what) else bare(what)[:24],
                                       "points": [[_clip(at[0]), _clip(at[1], 4, BAND_TOP)],
                                                  [_clip(goal[0]), _clip(goal[1], 4, BAND_TOP)]],
                                       "count": 1, "ms": round(max(1600.0, 0.6 * seconds(text) * 1000)), "loop": False,
                                       "to": "", "by": "", "size": 2.2, "stay": True})
            elif verb in ("ghoome", "ruke", "chamke") and part_of(world, what) and not (verb == "chamke" and not now and self.shot_id in self.flipped):      # on a picture that goes from state to state no cut part lies: a ring, or its outline, lights it
                s["acts"].append({"part": part_of(world, what)["id"],
                                  "do": {"ghoome": "spin", "ruke": "stop", "chamke": "glow"}[verb],
                                  "toward": [], "turns": 0, "rider": "", "with_part": "", "follow": False})
            elif verb == "chamke" and at:
                at = here(what)
                face = next((p["face"] for p in world.get("people") or [] if len(p.get("face") or []) == 2
                             and math.hypot(p["face"][0] - at[0], (p["face"][1] - at[1]) * 0.56) < 7), None)
                if face:                        # no gold ring over a face (job ph21-a: on Zeno, Newton and Leibniz): his name
                    if spoken(text, str(what)):
                        s["pins"].append({"label": str(what)[:24], "x": _clip(face[0]), "y": _clip(face[1] + 20, 4, BAND_TOP),
                                          "card": False, "bubble": False})
                    continue
                on_it = now[vastu.named(now, str(what))[0]] if now and vastu.named(now, str(what))[0] else {}
                wide = 2.0 if on_it and on_it["card"]["id"] in ("naap.bindu", "naap.jeeva") else 2.8 if on_it else 4
                # 4 took in the mark beside the dot, 2.8 ran through the dot's own name (P₁, 3.86) above it
                if not now and (gol := tasveer_karo.ghera_gol(world, what)):      # the whole of it stands in the ring ("dono guard cells ek ghere mein")
                    at, wide = gol
                s["sketch"].append(dict(sk(sid, "ring", [[at[0], at[1]], [_clip(at[0] + wide), at[1]]], "gold", on), **waits(what)))
            elif verb == "likho" and e.get("pin") and not now:      # the name of what is painted there, pinned to it (``pal_karo.naam_do``)
                if at := here(e.get("par")):
                    door = lambda q: min((math.hypot(q[0] - z["x"], (q[1] - z["y"]) * .5625) for z in s["pins"] if not z.get("card")), default=99.0)
                    if door(at) < studio_film.PIN_GAP:            # beside another name: another point of the thing bears it
                        at = max([at, *((part_of(world, e["par"]) or {}).get("inside") or [])], key=lambda q: min(door(q), studio_film.PIN_GAP + 1) - .01 * math.hypot(q[0] - at[0], q[1] - at[1]))
                    s["pins"].append({"label": str(what), "x": _clip(at[0]), "y": _clip(at[1], 4, BAND_TOP), "card": False, "bubble": False, "passing": True, "naam": True})
            elif verb == "likho":
                where = here(e.get("par")) if e.get("par") and norm(e["par"]) != "upar" else []
                if e.get("hate"):                        # these words go on a later word of the line, and stand where their thing is now
                    where, going = (tab(e.get("par"), e.get("shabd")) if now else []) or where, on_word(text, e["hate"])
                    if going:
                        s["unsketch"].append({"id": sid, "how": "fade", "on": going})
                gone_by = lambda w: text.lower().find(str(w or "").lower()) <= text.lower().find(str(e.get("shabd") or "").lower())
                put[:] = [q for q in put if not any(q == box and gone_by(w) for w, box in gaye)]      # where words stood that have gone by now, there is room
                if where and now:
                    x, y = where
                    s["sketch"].append(sk(sid, "text", [clear(str(what), [[x, y - 8], [x, y + 11], [x + 12, y - 8], [x - 12, y - 8],
                                                                          [x, y - 15], [x + 14, y + 11], [x, y + 17]], 2.1, str(e.get("par") or ""))],
                                          "ink", on, str(what)))
                    tukde = barabar_tukde(str(what), text, str(e.get("shabd") or ""))
                    if tukde:                           # a chain of "=" is written as it is said, each "=" on its word
                        s["sketch"][-1]["tukde"] = [q for q, _ in tukde]
                        s["sketch"] += [dict(sk(f"{sid}k{i}", "text", s["sketch"][-1]["points"], "ink", w), khole=sid, k=i)
                                        for i, (_, w) in enumerate(tukde) if i]
                    if e.get("hate"):
                        gaye.append((e["hate"], put[-1]))
                elif where:
                    half, upar = .62 * len(str(what)) + 1, tasveer_karo.dher_ki_unchai(s, where)
                    upar = max(7, round(upar + 4, 1)) if upar else 7      # over what stands there, and not on it
                    if str(what) == "?" and (side := tasveer_karo.dher_ki_bagal(s, where)):      # by its side: a question's own card lies over the top of the picture (11.10.4 b, line 13)
                        where, upar = [where[0] - side if where[0] > 50 else where[0] + side, where[1]], 0
                    high = where[1] - upar if where[1] >= 8 + upar else where[1] + upar + 2
                    iska = [where[0], high]
                    came = [m["points"][-1] for m in s["moves"] if m.get("stay") and math.hypot(m["points"][-1][0] - where[0], (m["points"][-1][1] - where[1]) * .5625) < 14] if str(what) != "?" else []
                    if came and tasveer_karo.kisi_aur_par(world, e.get("par"), [where[0], high]):      # the word for what has come there is not laid on the thing above it, which it would seem to name (11.10.4 b, line 3: "raw material" stood on the protein)
                        low, left, right = max(q[1] for q in came) + 11, min(q[0] for q in came) - 5 - half, max(q[0] for q in came) + 5 + half
                        sides = [[left, came[0][1] + 2.7], [right, came[0][1] + 2.7]]
                        from_right = sum(m["points"][0][0] - m["points"][-1][0] for m in s["moves"] if m["points"][-1] in came) > 0
                        for x, y in ([where[0], low], *(sides if from_right else sides[::-1])):      # not on the road by which it comes
                            if 3 + half <= x <= 97 - half and y <= BAND_TOP and not any(tasveer_karo.kisi_aur_par(world, e.get("par"), [x + d, y]) for d in (-.8 * half, 0, .8 * half)) and all(abs(q["points"][0][0] - x) > 4 or abs(q["points"][0][1] - y) > 5 for q in s["sketch"] if q.get("kind") == "text" and q["id"] not in {u["id"] for u in s["unsketch"]}):
                                where, high = [x, where[1]], y
                                break
                    s["sketch"].append(sk(sid, "text", [[round(min(max(where[0], 3 + half), 97 - half), 1), _clip(high, 8, BAND_TOP)]], "ink", on,
                                          str(what)))
                    if iska != [where[0], high]:
                        s["sketch"][-1]["iska"] = iska       # whose word it is, for the line on which that goes (``tasveer_karo.saath_jaaye``)
                elif spoken(text, str(what)):
                    s["pins"].append({"label": str(what), "x": CARD_AT, "y": CARD_Y, "card": True, "bubble": False})
                else:
                    s["sketch"].append(sk(sid, "text", [[50, 14]], "ink", on, str(what)))
                if isinstance(e.get("kaata"), str) and s["sketch"] and s["sketch"][-1]["id"] == sid:      # words that the line denies are struck out on the word that denies them
                    (x, y), half = s["sketch"][-1]["points"][0], .62 * len(str(what)) + 1
                    s["sketch"].append(sk(f"{sid}~k", "line", [[_clip(x - half, 2, 98), y - 1.3], [_clip(x + half, 2, 98), y - 1.3]], "red", on_word(text, e["kaata"]) or on))
            elif verb == "bada":
                x, y = clear(str(what), [[50, 9], [50, 14], [50, 50], [50, 55], [50, 80], [30, 9], [70, 9]], 4.4) if now else (50, 14)
                if not now and e.get("par") and (at := here(e["par"])):      # over the small thing that it names, and over the words that stand by it already
                    half = 1.32 * len(str(what)) + 1
                    y = at[1] - max(9, tasveer_karo.dher_ki_unchai(s, at) + 6)
                    for q in sorted((z["points"][0] for z in s["sketch"] if z.get("kind") == "text"), key=lambda q: -q[1]):
                        y = min(y, q[1] - 7) if abs(q[0] - at[0]) < half + 6 and 0 <= q[1] - y + 6 < 12 else y
                    x, y = (round(min(max(at[0], 2 + half), 98 - half), 1), round(y, 1)) if y >= 9 else (50, 14)
                stood = self.big_same.get(str(what))
                if stood:
                    x, y = stood
                else:
                    s["words"].append({"text": str(what), "do": "show", "on": on, "x": x, "y": y, "parts": [], "to": [],
                                       "colour": ""})
                if not e.get("rahe"):
                    self.big_here.append((str(what), x, y))
            elif verb in ("teer", "naap") and isinstance(what, list) and len(what) == 2:
                a, b = here(what[0]), here(what[1])
                if a and b and verb == "teer" and now and vastu.crossed(now, a, b):
                    # an arrow through the world's own words hides them (job ph21-b, 2.2e: 31 of the first look's 63
                    # problems were arrows from the working to a table's box): a ring where it would have ended
                    s["sketch"].append(dict(sk(sid, "ring", [[b[0], b[1]], [_clip(b[0] + 4), b[1]]], "gold", on), **waits(what[1])))
                elif a and b:
                    b = tasveer_karo.teer_ka_ant(s, a, b) if verb == "teer" and not now else b
                    way = tasveer_karo.teer_alag(s, a, b) if verb == "teer" and not now else [a, b]
                    s["sketch"].append(sk(sid, "arrow" if verb == "teer" else "measure",
                                          [[_clip(q[0]), _clip(q[1], 4, BAND_TOP)] for q in way],
                                          "gold", on, str(e.get("likho") or ""), hand=verb == "naap"))
                    if verb == "teer" and e.get("mota"):          # how much goes that way is how thick it is
                        s["sketch"][-1]["mota"] = max(1, min(3, int(e["mota"])))
                    if verb == "teer" and e.get("kata"):          # nothing goes that way: it is cut in its middle
                        s["sketch"].append({**sk(f"{sid}~x", "icon", [[_clip((a[0] + b[0]) / 2), _clip((a[1] + b[1]) / 2, 4, BAND_TOP)]], "red", on), "icon": "x", "size": 6})
            elif verb == "kaato" and at:
                at = here(what)
                s["sketch"].append(dict(sk(sid, "text", [[_clip(at[0]), _clip(at[1] - 2, 4, BAND_TOP)]], "red", on, "✕"), **waits(what)))
            elif verb == "soch":
                box, at_ = soch_badal.jagah(str(what), (lambda w, h, tries: vastu.free_place(now, w, h, tries, put + stood)) if now else lambda w, h, tries: tries[0], vastu.standing_on(now)[0] + put if now else [])
                put.append((box[0][0], box[0][1] * vastu.HIGH / 100, box[1][0], box[1][1] * vastu.HIGH / 100))
                s["sketch"] += [sk(sid, "cloud", box, "soch", on), sk(sid + "t", "text", [at_], "soch", on, str(what))]
                if (links := soch_badal.kadiyan(str(what), text, str(e.get("shabd") or ""))) and not now:      # each link of the thought comes as it is said
                    s["sketch"][-1].update(text="".join(q for q, _ in links), tukde=[q for q, _ in links])
                    s["sketch"] += [dict(sk(f"{sid}tk{i}", "text", [at_], "soch", w), khole=sid + "t", k=i) for i, (_, w) in enumerate(links) if i]
                if e.get("rahe"):
                    self.soch_khule += [sid, sid + "t"]
                    keep.append(sid + "t")
            elif verb == "soch_toot":
                mine = [x["id"] for x in s["sketch"] if x.get("style") == "soch"]      # the thought of this very line, or the one that still stands
                s["unsketch"] += [{"id": i, "how": "shatter", "on": on} for i in dict.fromkeys([*self.soch_khule, *mine])]
                self.soch_khule = []
            elif verb == "formula":
                where = karo_point(world, e.get("par")) if e.get("par") else []
                s["sketch"].append(sk(sid, "formula", [[_clip(where[0]) if where else 50,
                                                        _clip(where[1] - 8, 6, BAND_TOP) if where else 20]], "ink", on,
                                      str(what)))
            elif verb == "sawaal":
                s["board"]["add"].append(str(what))
            elif verb == "camera" and now and at and norm(what) != "poora" and any(
                    (t["card"].get("naksha") or {}).get("X") and t["maan"].get("dikhe", 1) for t in now.values()):
                # a closer look cut a graph's own numbers off (job ph24-a, line 33); an axis is looked at whole, and to go
                # nearer is to change its range (badlo x_se, x_tak). What the maker looks at is ringed instead
                s["sketch"].append(dict(sk(sid, "ring", [[at[0], at[1]], [_clip(at[0] + 2.8), at[1]]], "gold", on), **waits(what)))
            elif verb == "camera":
                zoom = {"x": 50, "y": 50, "scale": 1.0} if norm(what) == "poora" or not at else \
                    {"x": _clip(at[0], 20, 80), "y": _clip(at[1], 20, 80), "scale": 1.4}
            if e.get("rahe"):
                keep += [sid, *(x["id"] for x in s["sketch"] if x["id"].startswith(f"{sid}~"))]
        if now:
            pointed = self.pointed(now, standing, s, text)
            if pointed:
                s["ungli"] = pointed
            for k, (_, at, wide, said) in enumerate(self.on_the_scale(now, s, text)):
                s["sketch"].append(sk(f"ank{n}-{k}", "ring", [at, [at[0] + wide, at[1]]], "gold", said))
        rings = [x for x in s["sketch"] if x.get("kind") == "ring" and x["id"].startswith("karo") and len(x["points"]) == 2]
        for x in rings:                        # four rings down a road lay on each other like a chain (job ph23-b, line 15)
            a = x["points"][0]
            near = min((math.hypot(y["points"][0][0] - a[0], (y["points"][0][1] - a[1]) * vastu.HIGH / 100) for y in rings
                        if y["points"][0] != a), default=99.0)
            wide = abs(x["points"][1][0] - a[0])
            if near < 2.1 * wide:
                x["points"][1] = [_clip(a[0] + max(1.6, 0.46 * near)), a[1]]
        gone_ids = {u["id"] for u in s["unsketch"] if u.get("on")}      # a note that went on its own word is not taken away twice
        self.fading = sorted({x["id"] for x in s["sketch"] if not x.get("keep")} - set(keep) - gone_ids)   # a scale's numbers stay
        self.fade_next = set()
        marks(s)
        self.shot_pins += [p for p in s["pins"] if not p.get("naam")]
        self.last_pins = list(s["pins"])
        # a world on a ground made by code stays whole: its two ends are its meaning (a number line cut at the frame's edge)
        shown = None if zoom or now or not any(set(e) & (set(tasveer_karo.KRIYA) - {"chale"} | tasveer_karo.SAATH) for e in row["karo"]) else tasveer_karo.nazar(s)
        s["zoom"] = zoom or ({"x": 50, "y": 50, "scale": 1.0} if now else shown or self.camera(s, row, world, kaam))
        self.karo_lines.add(n)
        self.close_question(s, row)
        self.jawab_mila(s, row)
        self.open_question(s, row, self.text(row))      # a line that code writes asks and answers as any other (2.4 g line 35: the first question stood in the corner through the whole second one)
        return s

    def manners(self, s: dict, row: dict, text: str) -> None:
        """How the line's things move, as its own words say (part 6, step 2; Navin, 12 December 2026: "hazaro effects
        based on verb in the script"): the kriya kosh's family (bie/brain/kriya_kosh.json) gives the line's moving
        things their manner (``how``), which the player plays (a wall's ripple and a spring back for "takra kar laut",
        a crouch and a leap for "uchhle", a squeeze through a gate for "nali se", ...). The line's own things only, a
        carrier's move keeps its grip (E3), water keeps its stream, and the road is drawn for one traveller, not a crowd."""
        said, line, named = kriya_kosh.for_things(row, text, MANNER_NAMES)
        if not said and not line:
            return
        own = {actor(c) for c in row.get("cheezein") or []} - {""}
        for mv in s["moves"]:
            what = mv.get("what")
            if mv.get("how") or mv.get("by") or what in NO_MANNER:
                continue
            if own and what not in own:
                continue
            m = said.get(what) or line
            if not m or m["how"] == "raasta" and (mv.get("loop") or int(mv.get("count") or 1) > 1):
                continue
            mv["how"] = m["how"]
            if m["how"] in ("rok", "atak", "takra"):
                self.to_the_wall(mv, s)

    def feelings(self, shots: list) -> None:
        """A feeling at a few turns of the film (part 6, step 3; Navin, 12 December 2026: "bhav har line par nahi ... main
        thing is teaching the science fact ... yeh sabji mein masale ki tarah use hoga"): the lines whose moving thing has
        a manner with a feeling in the kriya kosh (the wall that turns an H⁺ back: "I will not let you go!"; the electron
        that wakes: "Subah ho gayi, mamu!"), the strongest turns first, never two within FEEL_GAP lines, each feeling
        once in a film (a joke told twice is not one), not in the film's first two lines (they set the science) and never
        on a question, an answer, an exam line, a misconception or a line that gives a word its meaning. The thing's own move is untouched: the feeling adds a face
        (``bhaav``, drawn by the player), a bubble with the line, and the line in the thing's own voice after the teacher's."""
        lines = [(row, s, shot) for row, (s, shot) in zip(self.rows, ((s, shot) for shot in shots for s in shot["sentences"]))]
        found = []
        for i, (row, s, shot) in enumerate(lines):
            if i < 2 or NO_FEELING & set(self.kaam(row)) or s.get("bhaav"):
                continue
            for mv in s["moves"]:
                feel = kriya_kosh.bhaav_of(mv.get("how") or "")
                if feel and mv.get("what") in CHARACTER and len(mv.get("points") or []) >= 2:
                    found.append((feel["rank"], i, mv, feel))
                    break
        chosen = []
        for rank, i, mv, feel in sorted(found, key=lambda f: (f[0], f[1])):
            if all(abs(i - j) >= FEEL_GAP and f["naam"] != feel["naam"] for j, _, f in chosen):
                chosen.append((i, mv, feel))
        for i, mv, feel in sorted(chosen, key=lambda c: c[0]):
            row, s, shot = lines[i]
            world = self.worlds.get(norm(shot.get("place") or "")) or {}
            pts = mv["points"]
            if feel["who"] == "wall":
                k = len(pts) - 1 if len(pts) < 3 else max(range(len(pts)), key=lambda j: math.dist(pts[j], pts[0]))
                a, c = pts[max(0, k - 1)], pts[k]
                d = math.dist(a, c) or 1.0
                ux, uy = (c[0] - a[0]) / d, (c[1] - a[1]) / d
                side = 1 if c[0] < 50 else -1       # beside the ban where it turned (cannot_cross), along the wall
                at = [_clip(c[0] + 3.5 * ux - 8 * side * uy), _clip(c[1] + 3.5 * uy + 8 * side * ux * 9 / 16, 6, BAND_TOP - 4)]
            else:                    # the thing says it where its trip ends, and stays there to say it (after the line)
                at = list(pts[-1])
                if not mv.get("loop"):
                    mv["stay"] = True
            who = "wall" if feel["who"] == "wall" else CHARACTER[mv["what"]]
            s["bhaav"] = [{"who": feel["who"], "what": mv["what"], "how": mv["how"], "face": feel["face"],
                           "at": [round(at[0], 1), round(at[1], 1)], "line": feel["line"]}]
            s["sketch"].append(sk(f"bhaav{row.get('n')}", "bubble", [at, self.feeling_bubble(at, world, s, feel["line"])],
                                  "ink", "", feel["line"]))
            s["voices"].append({"text": feel.get("bolna") or feel["line"], "who": who, "on": ""})

    def feeling_bubble(self, at: list, world: dict, s: dict, line: str) -> list:
        """Where a feeling's bubble goes: beside the thing and wholly inside the frame, above the subtitle's band (Claude's
        browser check of step 3: the electron that woke at the top of k18's L18 had its bubble cut off above the frame),
        off the line's other bubbles; else where a person's bubble would go."""
        half = max(3.0, len(line) * 0.55 + 1.2)
        taken = [x["points"][1] for x in s["sketch"] if x["kind"] == "bubble" and len(x.get("points") or []) > 1]
        way = 1 if at[0] < 60 else -1
        for dx, dy in ((14, -14), (-14, -14), (16, 12), (-16, 12), (0, -18), (0, 16), (22, 0), (-22, 0)):
            c = [at[0] + way * dx, at[1] + dy]
            if half + 2 <= c[0] <= 98 - half and 7 <= c[1] <= BAND_TOP - 5 and \
                    all(abs(c[0] - b[0]) > half * 2 or abs(c[1] - b[1]) > 6 for b in taken):
                return [round(c[0], 1), round(c[1], 1)]
        return self.bubble_at(at, world, s, line)

    def to_the_wall(self, mv: dict, s: dict) -> None:
        """A thing turned back by a wall meets the wall's face, not its middle (Claude's own check of part 6 step 2, 12
        December 2026: on k18's L35 the H⁺ turned back inside the oily layer, because the road's middle point is the
        layer's own point). The contact is the road's sharpest turn (or its end); the walls are the places the eyes
        outlined that hold the contact and not the start; the contact moves to where the road first enters one of them.
        A mark that stood where it turned (the ban of demo v2's lesson) moves with it, onto the wall just past the face."""
        pts = [list(p) for p in mv.get("points") or []]
        if len(pts) < 2:
            return
        k = len(pts) - 1
        if len(pts) >= 3:
            def turn(i):
                ax, ay = pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]
                bx, by = pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]
                n = math.hypot(ax, ay) * math.hypot(bx, by)
                return (ax * bx + ay * by) / n if n else 1.0
            i = min(range(1, len(pts) - 1), key=turn)
            if turn(i) < -0.3:
                k = i
        a, c = pts[k - 1], pts[k]
        walls = [area["poly"] for area in ((self.cur_world or {}).get("areas") or {}).values()
                 if len(area.get("poly") or []) >= 3 and in_poly(area["poly"], c) and not in_poly(area["poly"], a)]
        steps = 80
        for j in range(1, steps + 1):          # the first wall the road enters on its way (its face nearest the start)
            q = [a[0] + (c[0] - a[0]) * j / steps, a[1] + (c[1] - a[1]) * j / steps]
            if any(in_poly(wall, q) for wall in walls):
                back = max(0, j - 2) / steps          # just outside its face, by half a step past rounding
                pts[k] = [round(a[0] + (c[0] - a[0]) * back, 1), round(a[1] + (c[1] - a[1]) * back, 1)]
                mv["points"] = pts
                d = math.dist(a, pts[k]) or 1.0          # the ban stands 4 past the turn (cannot_cross), on the wall
                on_wall = [_clip(pts[k][0] + 4 * (c[0] - a[0]) / math.dist(a, c)),
                           _clip(pts[k][1] + 4 * (c[1] - a[1]) / math.dist(a, c), 4, BAND_TOP)] if d else pts[k]
                for x in s.get("sketch") or []:
                    if x.get("kind") == "icon" and x.get("icon") in ("x", "ban") and x.get("points") \
                            and math.dist(x["points"][0], c) < 6.5:
                        x["points"] = [[round(on_wall[0], 1), round(on_wall[1], 1)]] + [list(q) for q in x["points"][1:]]
                return

    # -- filling, counting and places in order (job k6, 11.6.3b, 8 December 2026: Navin's 3 of 10, "jyadatar baate bas
    # name card likha aa jata hai"; the chhaya asked for these and code had no hand for them) ----------------------------
    CONTAINER = re.compile(r"(?i)\b(lumen|gubbar\w*|thaili|space|andar|beech|matrix|stroma|kamr\w*|balti|tank|jagah)\b")
    LIQUID = re.compile(r"(?i)\b(paani|pani|water|jal|level)\b")
    INSIDE = re.compile(r"(?i)\b(lumen|gubbar\w*|thaili|intermembrane|space|andar)\b")   # a closed space things pile up in
    NUMBERED = re.compile(r"([\w⁺₀-₉ ]{2,40}?)\s*\((\d)\)")

    def containers(self, row: dict, world: dict, thing: str) -> list:
        """The places a line fills, from its cheezein (never the thing that fills, never a kit thing), the ones whose
        names say a space first ("Lumen", "Intermembrane space", "Gubbara")."""
        out = []
        for c in row.get("cheezein") or []:
            if norm(c) == norm(thing) or actor(c):
                continue
            ps = self.find(world, c)
            if ps:
                out.append((c, ps[0]))
        spaces = [x for x in out if self.CONTAINER.search(x[0])]
        # two names of one space ("gubbare ke andar, yaani lumen"): the one that names it most closely, once
        rank = ("lumen", "intermembrane", "space", "matrix", "andar", "thaili", "gubbar")
        spaces.sort(key=lambda x: next((i for i, w in enumerate(rank) if w in norm(x[0])), len(rank)))
        kept = []
        for name, at in spaces:
            if all(math.hypot(at[0] - q[0], at[1] - q[1]) > 15 for _, q in kept):
                kept.append((name, at))
        # a name with no area of its own beside a space the eyes found is that space under another name ("gubbare ke
        # andar, yaani lumen": the balloon's point on its knot; job k8's rehearsal, L7: half the H⁺ gathered in the
        # bucket's water round the knot)
        found = [(n, area_of(world, n)) for n, _ in kept]
        spaces_ = [poly for _, poly in found if poly]
        if spaces_:
            kept = [(n, at) for (n, at), (_, poly) in zip(kept, found)
                    if poly or not any(in_poly(sp, at) or _edge(sp, at) <= 8 for sp in spaces_)]
        return kept or out[:1]

    def gather(self, s: dict, thing: str, target: list, k: int, source: list = None, place: str = "") -> None:
        """k of a thing come and stay inside a place, each from its own side (or out of a source), ending a little apart
        so the learner can see them gather; they stay on for the shot (``stay``). ``to`` names the place only when the
        line says it (rule E1); a staying trip goes once all the same (``studio_film.held``)."""
        what = actor(thing) or "H+"
        if s["reacts"]:
            k = min(k, 1)                  # beside a meeting, at most one thing moves (BIE's rule)
        world = getattr(self, "cur_world", None) or {}
        poly = area_of(world, place) or self.area_at(world, target)
        # near where they come in: out of their source when the line has one (the ETS), else by the place's own point
        inside = spots_in(poly, min(k, 8) + 6, near=into(poly, source or target)) if poly else []
        # not under a name standing in the place (job k8's rehearsal, L7: "lumen" sat on the gathered H⁺): a name's box
        # runs up and to the right of its point left of x 62, up and to the left beyond
        names = [(p["x"], p["y"], len(str(p.get("label") or ""))) for p in list(self.shot_pins) + list(s["pins"])
                 if not p.get("card")]

        # nor under a word an earlier line wrote that still stands (the local look of b3, L33: an H⁺ of L32's crowd
        # stood on the E of L31's ELECTRO)
        wiped = {u.get("id") for u in s["unsketch"]} | set(self.fading)     # what fades as this line starts
        words = [(x_, y_, 0.65 * len(str(t_ or "")) + 1.5) for (sid, _n, _k), (x_, y_, t_)
                 in getattr(self, "texts_here", {}).items() if sid not in wiped]

        def under_name(q):
            return any((px - 3 <= q[0] <= px + 1.1 * n + 4 if px < 62 else px - 1.1 * n - 4 <= q[0] <= px + 3)
                       and py - 7 <= q[1] <= py + 3 for px, py, n in names)

        def under_word(q):
            return any(abs(q[0] - wx) <= half + 2.5 and abs(q[1] - wy) <= 5 for wx, wy, half in words)
        inside = ([q for q in inside if not under_name(q)] or inside)[:min(k, 8)]
        # a spot under a word gives way to the nearest free one, the others keep their places (and their trips)
        free = [q for q in (spots_in(poly, 3 * min(k, 8) + 12, near=into(poly, source or target)) if poly else [])
                if not under_name(q) and not under_word(q) and q not in inside]
        kept_ = []
        for q in inside:
            if under_word(q) and free:
                q = min(free, key=lambda f: math.hypot(f[0] - q[0], f[1] - q[1]))
                free.remove(q)
            kept_.append(q)
        inside = kept_
        if not inside:
            # a little below the place's own point, away from the side its name stands on (the player sets a name up
            # and to the right of its point left of x 62, up and to the left beyond): the rehearsal's look of 11.6.3b
            # found "lumen" sitting on the gathered H⁺ (L7, L30)
            target = [_clip(target[0] + (-3 if target[0] < 62 else 3)), _clip(target[1] + 5, 4, BAND_TOP - 4)]
        place = place if place and spoken(" ".join([s.get("roman") or ""]), place) else ""
        ends = [(0, 0), (4, 1.5), (-4, 1.5), (2, -3), (-2.5, -3), (5, -1.5), (-5, -1.5), (0, 3.5)]
        wide, tall = (v * fit_size(what, 1.6) for v in body(what)) if body(what)[0] else (0.0, 0.0)
        if k >= 2 and wide > 4.0:
            row = self.side_by_side(inside[0] if inside else target, k, wide + 1.5, tall / 0.5625 + 5)
            inside = row
        for i in range(min(k, len(ends))):
            dx, dy = ends[i]
            # where the eyes found the place's area, each ends inside it (job k7, L13: four of five H⁺ "in the
            # intermembrane space" stopped below its thin golden band)
            end = list(inside[i]) if i < len(inside) else [_clip(target[0] + dx), _clip(target[1] + dy, 4, BAND_TOP - 1)]
            far = math.hypot(end[0] - target[0], end[1] - target[1])
            if place and far > 9.5:              # by the name it is said to go to, not at the far end of its area (rule E1)
                end = [round(target[0] + (end[0] - target[0]) * 9.5 / far, 1), round(target[1] + (end[1] - target[1]) * 9.5 / far, 1)]
            if source:
                start = [_clip(source[0] + (i % 3 - 1) * 2.0), _clip(source[1] + (i // 3 - 1) * 1.5, 4, BAND_TOP - 1)]
            else:
                a = 2 * math.pi * (i + 0.5) / max(k, 1) + 0.6
                start = [_clip(target[0] + 15 * math.cos(a)), _clip(target[1] + 10 * math.sin(a), 4, BAND_TOP - 1)]
            if math.hypot(end[0] - start[0], end[1] - start[1]) < 5:      # a trip shorter than this would repeat
                start = [_clip(start[0] - 6), start[1]]
            s["moves"].append({"what": what, "colour": COLOUR.get(what, "gold"), "label": "", "points": [start, end],
                               "count": 1, "ms": 1600 + 120 * i, "loop": False, "to": place, "by": "",
                               "size": 1.6, "stay": True,
                               **({"inside": True} if place and (i < len(inside) or math.hypot(end[0] - target[0], end[1] - target[1]) <= 10) else {})})
            self.stay_ends.append(list(end))

    @staticmethod
    def side_by_side(at: list, k: int, wide: float, tall: float) -> list:
        """k places of ``wide`` x ``tall`` percent around a point, in rows, inside the frame and above the subtitle: two
        molecules of a count stand beside each other, never as one heap (12.2a's line 16, two pyruvic acids)."""
        columns = max(1, min(k, int(72 // wide)))
        rows = -(-k // columns)
        x0 = min(max(at[0], 6 + wide * columns / 2), 94 - wide * columns / 2)
        y0 = min(max(at[1], 8 + tall * rows / 2), BAND_TOP - 4 - tall * rows / 2)
        out = []
        for i in range(k):
            r, c = divmod(i, columns)
            here = min(columns, k - r * columns)
            out.append([round(_clip(x0 + (c - (here - 1) / 2) * wide), 1),
                        round(_clip(y0 + (r - (rows - 1) / 2) * tall, 6, BAND_TOP - 4), 1)])
        return out

    def area_at(self, world: dict, p: list) -> list:
        """The smallest area of a closed space (lumen, intermembrane space, matrix, a balloon's inside) that holds a
        point, or []."""
        best = []
        for name, a in ((world or {}).get("areas") or {}).items():
            poly = list((a or {}).get("poly") or [])
            if self.CONTAINER.search(str(name)) and not self.MEMBRANE.search(str(name)) and len(poly) >= 3 and in_poly(poly, p) and \
                    (not best or float(a.get("share") or 100) < best[0]):
                best = [float(a.get("share") or 100), poly]
        return best[1] if best else []

    MEMBRANE = re.compile(r"(?i)\b(jhilli|membrane|chamdi|chamri|deewa+r|parat|skin|wall|khol)\b")

    def area_mark(self, world: dict, name: str) -> list:
        """The outline to light for a named place when the eyes found it and it is a place of fair size (0.4 to 35 % of
        the picture), else []."""
        found = (world or {}).get("areas") or {}
        if actor(name) or re.fullmatch(r"(?i)\s*(upar|neeche|niche|baay?ein|daay?ein|left|right|top|bottom)\s*", str(name or "")):
            # a kit thing, the light or a direction is no place (job k8, L18: "Roshni" lit the whole sky above the sac)
            return []
        got = found.get(name) or next((v for k, v in found.items() if norm(k) == norm(name) or bare(k) == bare(name)), None)
        if not got or not 0.4 <= float(got.get("share") or 0) <= 35:
            return []
        box = got.get("box") or [0, 0, 100, 100]
        if self.MEMBRANE.search(str(name)) and max(box[2] - box[0], box[3] - box[1]) < 25:
            return []          # a membrane runs across its picture; a small patch of it is texture (job k8, L29's scribble)
        return list(got.get("poly") or [])

    def area_share(self, world: dict, poly: list) -> float:
        """How much of the picture an outline of the eyes covers, in percent (100 when it is not one of theirs)."""
        return next((float(a.get("share") or 100) for a in ((world or {}).get("areas") or {}).values()
                     if list((a or {}).get("poly") or []) == poly), 100.0)

    def skin_at(self, world: dict, p: list) -> list:
        """The outline of the closed space whose edge passes by a point (a membrane named at the edge of the lumen or of
        a balloon's inside), or []."""
        best = []
        for name, a in ((world or {}).get("areas") or {}).items():
            poly = list((a or {}).get("poly") or [])
            if self.INSIDE.search(str(name)) and not self.MEMBRANE.search(str(name)) and len(poly) >= 3 and \
                    0.4 <= float(a.get("share") or 0) <= 35 and _edge(poly, p) <= 4 and \
                    (not best or float(a.get("share") or 100) < best[0]):
                best = [float(a.get("share") or 100), poly]
        return (self.skin_middle(world, best[1]) or best[1]) if best else []

    def skin_middle(self, world: dict, inside: list) -> list:
        """The line along the middle of the skin around a closed space, when the eyes found the skin as an area of its
        own (a membrane's band, its holes filled, a little bigger than the space it walls), or [].
        Job k13 against Claude's demo v2 (Navin: "gubbare ki jhilli clear white outline hai A mein"): the skin's white
        line ran along the inside's edge, inside the balloon's broad pink rim, not on the rim itself."""
        if len(inside) < 3:
            return []
        cx, cy = sum(q[0] for q in inside) / len(inside), sum(q[1] for q in inside) / len(inside)
        size = _poly_area(inside)
        walls = []
        for name, a in ((world or {}).get("areas") or {}).items():
            poly = list((a or {}).get("poly") or [])
            if not self.MEMBRANE.search(str(name)) or len(poly) < 3 or poly == inside or not in_poly(poly, [cx, cy]):
                continue
            big = _poly_area(poly)
            if size < big <= 1.8 * size and all(in_poly(poly, q) or _edge(poly, q) <= 1.5 for q in inside):
                walls.append((big, poly))
        if not walls:
            return []
        wall = min(walls)[1]
        mid = []
        for k in range(SKIN_POINTS):
            d = (math.cos(2 * math.pi * k / SKIN_POINTS), math.sin(2 * math.pi * k / SKIN_POINTS))
            r1, r2 = _ray(inside, [cx, cy], d), _ray(wall, [cx, cy], d)
            if r1 is None or r2 is None:
                return []
            r = (r1 + max(r1, r2)) / 2
            mid.append([round(cx + r * d[0], 1), round(cy + r * d[1], 1)])
        return mid

    SOFT = re.compile(r"([\w⁺ ]{3,60}?)\s+dono\s+halk\w*")
    SIDE = re.compile(r"(?i)\b(upar|neeche|niche|baay?ein|daay?ein|left|right|top|bottom)\b")

    def soft_lit(self, s: dict, row: dict, world: dict, word: str) -> None:
        """"upar stroma aur neeche lumen dono halke": each named place lit softly as a whole, both at once (job b2, 11.6.3d
        L8: the question "H⁺ kahan se aate hain?" stood over an unlit picture, and the exam found the lumen not lit). A
        place the dekhna names this way may be half the picture (a side of the membrane); a membrane is not a space."""
        for clause in re.split(r"[;]", norm(row.get("dekhna"))):
            m = self.SOFT.search(clause)
            if not m:
                continue
            found = (world or {}).get("areas") or {}
            for k, name in enumerate(x.strip() for x in re.split(r"\s+aur\s+|,", m.group(1))):
                name = self.SIDE.sub("", name).strip()
                got = next((v for key, v in found.items() if name and (norm(key) == name or bare(key) == bare(name))), None)
                poly = list((got or {}).get("poly") or [])
                if len(poly) < 3 or self.MEMBRANE.search(name) or not 0.4 <= float(got.get("share") or 0) <= 75:
                    continue
                sid = f"area{row.get('n')}-{k}"
                if not any(x["id"] == sid for x in s["sketch"]):
                    s["sketch"].append(sk(sid, "area", poly, "gold", word))

    SHAPE = re.compile(r"([\w⁺⁻]{1,12})\s+ki\s+shakal|khaali\s+([\w⁺⁻]{1,12})\s+wali\s+jagah")

    def empty_place(self, s: dict, row: dict, world: dict, word: str) -> None:
        """The empty place a carrier keeps for what it still lacks ("NADP⁺ ki khaali jagah par H⁺ ki shakal chamke"):
        what lacks is drawn there as its outline-shape, and the line's ring marks that place, not the carrier (job b2,
        11.6.3d L7-L8: the ring stood on NADP⁺ and the empty place kept no H⁺ in it)."""
        dek = norm(row.get("dekhna"))
        slots = getattr(self, "slots", {}) or {}
        if not slots or "khaali" not in dek or not re.search(r"\b(jagah|shakal)\b", dek):
            return
        named = [actor(c) for c in row.get("cheezein") or [] if actor(c)]
        key = next((k for k in slots if k in named), None)
        if key is None or any(x["id"] == f"slot{key}" for x in s["sketch"]):
            return          # the line that leaves the place empty draws its ring; its carrier's ring stays on the carrier
        slot, n = slots[key], row.get("n")
        for x in s["sketch"]:
            if x["id"] == f"chamak{n}" and x["kind"] in ("ring", "sparkle"):
                x["kind"], x["points"] = "ring", [list(slot), [_clip(slot[0] + 3.4), slot[1]]]
        if not any(x["id"] == f"chamak{n}" for x in s["sketch"]):
            s["sketch"].append(sk(f"chamak{n}", "ring", [list(slot), [_clip(slot[0] + 3.4), slot[1]]], "gold", word))
        m = self.SHAPE.search(str(row.get("dekhna") or ""))
        lack = (m.group(1) or m.group(2)) if m else ""
        if lack and actor(lack) and actor(lack) != key:
            s["sketch"].append(sk(f"shakal{n}", "text", [list(slot)], "chalk", word, lack))
            s["sketch"][-1]["keep"] = True
            self.fade_next.add(f"shakal{n}")

    def light_area(self, s: dict, row: dict, poly: list, word: str, edge: bool = False) -> None:
        """A named place lit as a whole on its word: its outline drawn and its inside softly filled (a space), or only its
        outline (a membrane, the skin of a space). Job k7 (Navin: "outer membrane inner membrane ka theek se na pata
        hona"): rings and names stood on single points while the line named a whole membrane or space."""
        sid = f"area{row.get('n')}" + ("e" if edge else "")
        if len(poly) >= 3 and not any(x["id"] == sid for x in s["sketch"]):
            s["sketch"].append(sk(sid, "area", poly, "chalk" if edge else "gold", word))

    def level_rise(self, s: dict, world: dict, thing: str, on: str = "") -> bool:
        """A body of water whose level rises a little: a band of water climbing from its surface (the dam's water behind
        the wall). The surface is the highest of the map's water places, the band runs from the left edge to the wall.
        It climbs from the line's rising word to the line's end (the rehearsal of 11.6.3b, L38: it climbed in the first
        3.6 s, before "level ... chadh gaya", and the screen then stood still 5.5 s)."""
        at = world.get("at") or {}
        water = [points_of(v)[0] for k, v in at.items() if self.LIQUID.search(k) and points_of(v)]
        if not water:
            return False
        top = min(p[1] for p in water)
        wall = next((points_of(v)[0] for k, v in at.items() if re.search(r"(?i)deewa+r|wall|baandh ki", k)
                     and not self.LIQUID.search(k) and points_of(v)), None)      # "deewaar ke peeche ka paani" is water
        mean_x = sum(p[0] for p in water) / len(water)
        if wall:
            x0, x1 = (2.0, _clip(wall[0] - 8)) if mean_x < wall[0] else (_clip(wall[0] + 8), 98.0)
        else:
            x0, x1 = max(2.0, min(p[0] for p in water) - 14), min(98.0, max(p[0] for p in water) + 14)
        s["effects"].append({"type": "level", "x0": round(x0, 1), "x1": round(x1, 1),
                             "y0": round(max(4.0, top - 7), 1), "y1": round(top + 1, 1), "on": on})
        return True

    # a level that falls ("neeche ka level gire"), or water that lessens ("neeche ka paani ghata"); never water that
    # falls onto something ("paani turbine par gire")
    FALLS = re.compile(r"\blevel\b\s+(?:\w+\s+){0,2}?(?:gir|ghat|kam ho|utar)\w*|\b(?:paani|pani|jal)\b\s+(?:\w+\s+)?(?:ghat|kam ho)\w*")

    def level_fall(self, s: dict, row: dict, world: dict, text: str, word: str) -> bool:
        """A body of water whose level falls, so the difference to the other grows ("neeche ke paani se alag nali se
        paani nikle, neeche ka level gire; upar-neeche ka farq bada dikhe"; Navin on job b2, 10 December 2026: "baandh
        ke neeche ka pani nikal liya jaaye taaki fark aur jyada bada ho jaaye to wo bada hota dikhana tha"). Its level
        is marked, then a lower one with an arrow down as the water is drawn off, and the measure from the other level
        stretches to it on the difference's word. The levels are the map's (``levels``), else the tops of the eyes'
        areas, else a little above the named points."""
        said = norm(row.get("dekhna")) + " ; " + norm(row.get("badlaav"))
        m = self.FALLS.search(said)
        if not m:
            return False
        self.need("levels")
        at, areas = world.get("at") or {}, world.get("areas") or {}
        waters = {k: points_of(v)[0] for k, v in at.items() if self.LIQUID.search(k) and points_of(v)}
        if len(waters) < 2:
            return False
        given = {norm(k): float(v) for k, v in (world.get("levels") or {}).items() if isinstance(v, (int, float))}

        def surface(name):
            if norm(name) in given:
                return given[norm(name)]
            box = (areas.get(name) or {}).get("box")
            return float(box[1]) if box else waters[name][1] - 4

        def span(name):
            box = (areas.get(name) or {}).get("box")
            return (float(box[0]), float(box[2])) if box else (waters[name][0] - 12, waters[name][0] + 12)
        lead = said[:m.start()].split()[-2:]                    # "neeche ka" level gire
        falls = next((k for k in waters if lead and norm(" ".join(lead + ["paani"])) == norm(k)), None) or \
            next((k for k in waters if lead and lead[0] in norm(k).split()), None) or \
            max(waters, key=lambda k: surface(k))
        others = [k for k in waters if k != falls and abs(surface(k) - surface(falls)) > 8]
        if not others:
            return False
        high = min(others, key=surface)
        y_up, y_low = surface(high), surface(falls)
        x0, x1 = span(falls)
        depth = max(4.0, ((areas.get(falls) or {}).get("box") or [0, 0, 0, y_low + 10])[3] - y_low)
        drop = min(5.0, 0.45 * depth)
        n = row.get("n")
        mx = _clip(x0 + 4 if x0 > span(high)[1] else x1 - 4)
        first = on_word(text, "neeche") or word
        falling = next((w for w in re.findall(r"[\w']+", text) if re.match(r"(?i)(nikal|gir|ghat|kam|utar|bah)", w)), "") or word
        grows = next((w for w in re.findall(r"[\w']+", text) if re.match(r"(?i)(bada|badh|zyada|jyada)", w)), "") or \
            on_word(text, "fark") or on_word(text, "farq") or falling
        ux = span(high)[1] if span(high)[1] < mx else span(high)[0]
        s["sketch"] += [
            sk(f"lvl{n}a", "line", [[_clip(x0 + 2), _clip(y_low)], [_clip(x1 - 2), _clip(y_low)]], "gold", first, hand=True),
            sk(f"lvl{n}u", "line", [[_clip(ux - 4), _clip(y_up)], [_clip(mx + 2), _clip(y_up)]], "chalk", first, hand=True),
            sk(f"naap{n}", "measure", [[mx, _clip(y_up)], [mx, _clip(y_low)]], "gold", first, hand=True),
            sk(f"lvl{n}b", "line", [[_clip(x0 + 2), _clip(y_low + drop)], [_clip(x1 - 2), _clip(y_low + drop)]], "gold",
               falling, hand=True),
            sk(f"lvl{n}d", "arrow", [[_clip((x0 + x1) / 2 + 6), _clip(y_low + 0.6)],
                                     [_clip((x0 + x1) / 2 + 6), _clip(y_low + drop - 0.4)]], "gold", falling, hand=True),
            sk(f"naap{n}b", "measure", [[mx, _clip(y_up)], [mx, _clip(y_low + drop)]], "gold", grows,
               text="farq ↑", hand=True)]
        s["unsketch"] += [{"id": f"lvl{n}a", "how": "fade", "on": falling}, {"id": f"naap{n}", "how": "fade", "on": grows}]
        self.fade_next |= {f"lvl{n}u", f"lvl{n}b", f"lvl{n}d", f"naap{n}b"}      # they go with the line
        return True

    def filling(self, s: dict, row: dict, world: dict, word: str) -> None:
        """bharna-khaali with no raasta: what fills gathers inside its place (H⁺ jama in the balloon, the lumen, the
        intermembrane space); a body of water's level rises."""
        who = mover(row, self.vastu) or next((c for c in row.get("cheezein") or [] if actor(c)), "")
        said = norm(row.get("badlaav")) + " " + norm(row.get("dekhna"))
        liquid = next((c for c in row.get("cheezein") or [] if self.LIQUID.search(c)), "")
        if (not who or not actor(who) or actor(who) == "water") and liquid:
            # a body of water fills: its level rises (job k6, 11.6.3b L38: "deewaar ke peeche paani ka level thoda upar
            # chadh gaya" showed a ring; the plan step had warned that code could not show it)
            line = self.text(row)
            rising = next((w for w in re.findall(r"[\w']+", line) if re.match(r"(?i)(level|badh|upar|chadh|bhar|oonch)", w)),
                          "")
            if re.search(r"\b(badh|upar|chadh|bhar|oonch)", said) and self.level_rise(s, world, liquid, rising):
                return
        if not who or not actor(who):
            self.gaps.append(f"line {row.get('n')}: bharna-khaali, but nothing of the kit fills and no water rises")
            return
        places = self.containers(row, world, who)
        if not places:
            self.gaps.append(f"line {row.get('n')}: bharna-khaali, but the map has none of the places {row.get('cheezein')}")
            return
        places = self.one_space(world, places[:2])
        if self.EMPTIES.search(said + " " + norm(row.get("shabd"))) and not self.FILLS.search(said):
            self.emptying(s, row, world, who, places[0], word)
            return
        for name, target in places:
            self.gather(s, who, target, 6 if len(places) == 1 else 4, place=name)

    def stop_thing(self, name: str) -> str:
        """The kit molecule a road's stop is named after ("pyruvic acid station (alanine)" is pyruvic acid's, "Acetyl CoA ka
        dabba" is acetyl CoA's), "" for a place that is no molecule's ("Krebs' cycle", "platform")."""
        plain = re.sub(r"\s*\([^)]*\)", " ", str(name or "")).strip()
        if actor(plain):
            return actor(plain)
        inside = [v.get("naam") for v in self.vastu.values() if v.get("smiles") and actor(v.get("naam"))
                  and re.search(r"(?<!\w)" + re.escape(norm(v.get("naam"))) + r"(?!\w)", norm(plain))]
        if not inside:                       # "Fats" is the fat molecule's store, "Proteins" the protein's
            told = {studio_film._stem(w) for w in bole_naam.words(plain)}
            inside = [v.get("naam") for v in self.vastu.values() if v.get("smiles") and actor(v.get("naam")) and told
                      and {studio_film._stem(w) for w in bole_naam.words(v.get("naam"))} == told]
        return actor(max(inside, key=len)) if inside else ""

    def riders(self, row: dict, world: dict, stretches: list) -> dict:
        """{road: its own thing} when a line's several roads start at several of its things: "carbohydrates, fats aur
        proteins raaste par aate hain" sends a starch from the carbohydrates, a fat from the fats, a protein from the
        proteins. 12.6a sent a starch from each of the three (line 14; seen on the frame, 24 December 2026; no check had).
        {} when the roads start at one place, or when a road has no thing of its own."""
        things = [c for c in row.get("cheezein") or [] if actor(c) and self.find(world, c)]
        # who starts there ("Triose phosphate (DHAP) → ..." is DHAP's road), else who boards there, said in brackets by the
        # last stop ("platform → PGAL station (glycerol); platform → acetyl CoA station (fatty acids)")
        def named(stop):
            m = re.search(r"\(([^)]+)\)\s*$", str(stop or ""))
            words = {studio_film._stem(w) for w in bole_naam.words(m.group(1))} if m else set()
            return next((c for c in row.get("cheezein") or [] if words and actor(c) and bole_naam.words(c)
                         and {studio_film._stem(w) for w in bole_naam.words(c)} <= words), "")
        told = {i: named(st["names"][0]) or named(st["names"][-1]) if st.get("names") else "" for i, st in enumerate(stretches)}
        if len(stretches) >= 2 and all(told.values()):
            return told
        starts = [st["points"][0] for st in stretches if st.get("points")]
        if len(things) < 2 or len(starts) != len(stretches) or len(starts) < 2:
            return {}
        if min(math.hypot(a[0] - b[0], a[1] - b[1]) for i, a in enumerate(starts) for b in starts[i + 1:]) < 10:
            return {}
        near = {}
        for i, a in enumerate(starts):
            near[i] = min(things, key=lambda c: min(math.hypot(a[0] - q[0], a[1] - q[1]) for q in self.find(world, c)))
        return near if len(set(near.values())) == len(starts) else {}

    EMPTIES = re.compile(r"\b(khaali|viral\w*|kam\b|ghat\w*|neeche|nikal\w*)")
    FILLS = re.compile(r"\b(bhar\w*|jama|badh\w*|upar|ikath\w*|bheed)")

    def emptying(self, s: dict, row: dict, world: dict, who: str, place: tuple, word: str) -> None:
        """bharna-khaali that empties ("stroma ko H⁺ se aur khaali kar dete hain"; dekhna "stroma ke H⁺ virale hote
        jaayein; stroma ka H⁺ level neeche"): a few of the place's things leave it, each to where the line before sent
        them ("stroma → PQ → lumen; stroma → FNR") or out across its edge, and go; the place's count is marked going down.
        Navin, 11 December 2026, on b6c: "stroma ko H⁺ se khaali kar raha hai line mein ... par H⁺ wahi ikathe hote dikh
        rahe hain": the form had gathered them in the stroma."""
        what = actor(who) or "H+"
        name, target = place
        poly = area_of(world, name) or self.area_at(world, target)
        # a few of them, spread where the place is (a place the eyes did not outline: around its point)
        starts = spots_in(poly, 4, near=into(poly, target)) if poly else \
            [[target[0] + dx, target[1] + dy] for dx, dy in ((-7, 0), (6, -2), (-2, 3), (9, 2))]
        ends = []
        n = int(row.get("n") or 0)
        for earlier in reversed(self.rows[:max(0, n - 1)][-3:]):    # where the lines just before took them from here
            for leg in re.split(r";", str(earlier.get("raasta") or "")):
                stops = [x.strip() for x in leg.split("→") if x.strip()]
                if len(stops) >= 2 and bare(stops[0]) == bare(name):
                    got = self.find(world, stops[1])
                    if got:
                        ends.append(list(got[0]))
            if ends:
                break
        if not ends and poly:                                        # else out across its nearest edge
            xs, ys = [q[0] for q in poly], [q[1] for q in poly]
            ends = [[_clip(q[0]), _clip(min(ys) - 4 if q[1] - min(ys) < max(ys) - q[1] else max(ys) + 4, 4, BAND_TOP)]
                    for q in starts]
        for k, a in enumerate(starts[:4]):
            b = ends[k % len(ends)] if ends else a
            # each goes once: its trip takes most of the line (this line does not name where they go, rule E1)
            s["moves"].append({"what": what, "colour": COLOUR.get(what, "gold"), "label": "",
                               "points": [[_clip(a[0]), _clip(a[1], 4, BAND_TOP)], [_clip(b[0]), _clip(b[1], 4, BAND_TOP)]],
                               "count": 1, "ms": round(max(1600.0, 0.8 * seconds(self.text(row)) * 1000)) + 120 * k,
                               "loop": False, "to": "", "by": "", "size": 1.6})
        if poly or starts:                                           # the place's count going down, by the place
            xs, ys = ([q[0] for q in poly], [q[1] for q in poly]) if poly else ([target[0]], [target[1] - 6])
            at = [_clip((min(xs) + max(xs)) / 2), _clip(min(ys) + (4 if poly else 0), 6, BAND_TOP - 4)]
            s["sketch"].append(sk(f"ginti{n}d", "text", [at], "gold", on_word(self.text(row), str(row.get("shabd") or ""))
                                  or word, {"H+": "H⁺", "e-": "e⁻"}.get(what, what) + " ↓"))

    ATP_HEAD = re.compile(r"(?i)(\batp\s*synthase\b|\bc?f\s*[₁1]\b)")
    ATP_MADE = re.compile(r"\batp\b[^;.]{0,40}?\bban(a|e|ta|te|ti|na)?\b")
    ACROSS = re.compile(r"\b(aar-?\s?paar|paar ja|guzar|cf[₀0]|atp synthase)")

    def atp_turns(self, s: dict, row: dict, world: dict) -> None:
        """ATP made by H⁺ crossing a membrane turns ATP synthase's head (Navin's blind A/B of job k12, 10 December 2026:
        "atp synthase ghumta hai" in Claude's demo, still in BIE's film). A part of the world's map named ATP synthase,
        CF₁ or F₁ spins on that line; with no such part the map is asked for one (``needs``), so the next picture cuts
        it. Only where the line has H⁺ going across: ATP made in glycolysis has no ATP synthase."""
        said = " ".join(norm(row.get(k)) for k in ("badlaav", "dekhna", "raasta"))
        made = any(o.get("what") == "ATP" for r in s["reacts"] for o in r.get("outputs") or []) or \
            bool(self.ATP_MADE.search(said))
        if not made or not (self.ACROSS.search(said) or self.ACROSS.search(norm(self.text(row)))):
            return
        heads = [p for p in world.get("parts") or [] if self.ATP_HEAD.search(str(p.get("name") or p.get("id") or ""))]
        if not heads:
            self.need("names", "ATP synthase")
            self.need("parts", "ATP synthase ka sir")
            return
        for p in heads:
            if not any(a.get("part") == p["id"] for a in s["acts"]):
                s["acts"].append({"part": p["id"], "do": "spin", "toward": [], "turns": 0, "rider": "", "with_part": "",
                                  "follow": False})

    open_qs: list = []                     # (line, question) on the board, newest last; set per film in __init__

    def open_question(self, s: dict, row: dict, text: str) -> None:
        """A question the next lines answer only slowly goes up on the board in the corner and stays there (Claude's demo
        v2, L16-24: "H⁺ lumen mein kaise pahunche?"; Navin's blind A/B of job k12, 10 December 2026, where BIE's film
        asked it once and let it go). A question answered on the next line (``jawab``) keeps only its card."""
        if NAYA_SAWAAL.search(text or "") and getattr(self, "open_qs", None):      # 2.4 g: "Pehla sawaal: ball kitni oonchi jaayegi?" stood in the corner to the film's end, through the whole second question
            s["board"].setdefault("drop", []).extend(q for _, q in self.open_qs)
            self.open_qs.clear()
        if "sawaal" not in self.kaam(row):
            return
        n = int(row.get("n") or 0)
        nxt = self.rows[n] if 0 < n < len(self.rows) else {}
        if "jawab" in self.kaam(nxt) or not nxt:
            return
        q = short_question(text)
        if q and q not in s["board"]["add"]:
            s["board"]["add"].append(q)
            self.open_qs.append((n, q))

    def close_question(self, s: dict, row: dict) -> None:
        """A question on the board leaves it when an answer comes within a few lines (job ph13d, 2.1d: line 10's "Ab wahi
        train ulti disha se aaye, toh kya hoga?" stayed in the corner to line 25, long after line 12 answered it); one
        answered much later (a heading's opening question) stays, as before."""
        if "jawab" not in self.kaam(row) or not getattr(self, "open_qs", None):
            return
        n = int(row.get("n") or 0)
        asked, q = self.open_qs[-1]
        if 0 < n - asked <= ANSWER_NEAR:
            self.open_qs.pop()
            s["board"].setdefault("drop", []).append(q)

    def jawab_mila(self, s: dict, row: dict) -> None:
        """A "?" that stands on a thing goes as its question is answered, or, when no line says that it answers, as the first line is told that asks nothing any more (the blind film of 11.10.4, 1 January 2027: asked on line 13 and answered on line 14, the "?" stood over the stoma to line 22)."""
        kaam, n = self.kaam(row), int(row.get("n") or 0)
        if self.poochha and ("jawab" in kaam or n > self.poochha[-1][0] + 1 and not {"sawaal"} & set(kaam)):
            s["unsketch"] += [{"id": sid, "how": "fade", "on": ""} for _, sid in self.poochha]
            self.poochha = []

    def said_area(self, row: dict, world: dict, thing: str) -> list:
        """The area of the place the dekhna puts a thing in ("lumen mein H⁺ ki bheed", "H⁺ lumen mein jama"), from the
        clause that names the thing: the longest of the last one to three words before "mein" that the eyes found as an
        area; [] when it names none."""
        key = bare(thing).split()[-1] if bare(thing) else ""
        for clause in re.split(r"[;,]", norm(row.get("dekhna"))):
            if key and key not in bare(clause):
                continue
            for m in re.finditer(r"((?:[\w⁺()]+\s+){0,2}[\w⁺()]+)\s+mein\b", clause):
                said = m.group(1).split()
                for k in range(len(said), 0, -1):
                    poly = area_of(world, " ".join(said[-k:]))
                    if poly and not bare(" ".join(said[-k:])) == key:
                        return poly
        return []

    def one_space(self, world: dict, places: list) -> list:
        """Two places of a line that are one space keep only the one with an area (job k12, L7: "gubbare ke andar, yaani
        lumen mein jama hote hain" gathered H⁺ twice, in the lumen and in the bucket's water round the balloon's point at
        its knot, so three of eight stood outside the balloon): a place with no area of its own name whose point lies in,
        or within 12 of, the other's area is that space seen as a thing (the balloon whose inside is the lumen; the space
        round a thing's point is not its inside). Two places that each have an area of their own name (the chloroplast's
        lumen and the mitochondrion's intermembrane space) both keep theirs."""
        if len(places) < 2:
            return places
        areas = [area_of(world, name) for name, _ in places]
        if bool(areas[0]) == bool(areas[1]):
            return places
        has = 0 if areas[0] else 1
        other = places[1 - has][1]
        if in_poly(areas[has], other) or _edge(areas[has], other) <= 12:
            return [places[has]]
        return places

    PER_UNIT = re.compile(r"\bhar\s+(?P<unit>[\w+]+)\s+par\s+(?P<place>[\w ]+?)\s+ka\s+counter\s*(?P<sign>[−+-])\s*(?P<k>\d+)")
    TWO_WAYS = re.compile(r"(?P<a>[\w ]+?)\s+ka\s+counter\s+(?P<va>ghat\w*|badh\w*)\s*,?\s*(?:aur\s+)?(?P<b>[\w ]+?)\s+ka\s+counter\s+"
                          r"(?P<vb>ghat\w*|badh\w*)")
    TIMES = re.compile(r"(?:×|x)\s*(?P<k>\d+)|(?P<n>\d+)\s*guna")

    def counting(self, s: dict, row: dict, world: dict, word: str) -> None:
        """ginna: the amount is counted on screen. The counter of the badlaav ("lumen counter 0 → 4", "4 → 8 → 12")
        becomes beads by the place, one group for each step, and as many of the thing gather there (out of its source
        when the line has one: water breaking into H⁺). A counter that goes down by one for each thing made ("har
        NADPH par stroma ka counter −1"), two counters going opposite ways, steps that multiply on a scale ("har ank par
        H⁺ ×10") and a crowd counted without numbers ("lumen mein ginti zyada") each have their own showing."""
        said = norm(row.get("badlaav"))
        if self.per_unit(s, row, world, said) or self.two_ways(s, row, world, said) or \
                self.times_steps(s, row, world, said) or self.crowd_count(s, row, world, said):
            return
        if "counter" not in said and not re.search(r"\d+\s*(?:→|->)\s*\d+\s*$", said):
            self.said_count(s, row, world, word)
            return
        run = re.search(r"counter\s*((?:\d+\s*(?:→|->)?\s*)+)", said) or \
            re.search(r"((?:\d+\s*(?:→|->)\s*)+\d+)\s*$", said)
        nums = [int(x) for x in re.findall(r"\d+", run.group(1))] if run else []
        if len(nums) < 2:
            nums = [0] + [int(x) for x in re.findall(r"\d+", said)][-1:]
        groups = ([nums[0]] if nums[0] > 0 else []) + [b - a for a, b in zip(nums, nums[1:]) if b > a]
        groups = [g for g in groups if g > 0][:4]
        who = next((c for c in row.get("cheezein") or [] if actor(c) and actor(c) not in ("water", "H2O")), "") or \
            next((c for c in row.get("cheezein") or [] if actor(c)), "")
        places = self.containers(row, world, who) if who else []
        if not groups or not places:
            self.gaps.append(f"line {row.get('n')}: ginna, but no counter in the badlaav or no place to count at")
            return
        name, target = places[0]
        label = str(who or "").strip() or "H⁺"
        s["count"] = {"x": _clip(target[0], 12, 88), "y": _clip(target[1] - 12, 8, BAND_TOP - 6),
                      "groups": [{"n": min(12, g), "label": label, "colour": "gold"} for g in groups], "then": []}
        if len(nums) >= 2 and nums[-1] > nums[0]:
            # the big counter the line counts with ("lumen counter 0 → 4", "4 → 8 → 12"; job k7's review, L31/L37:
            # beads alone were too small to read the count by), above the beads
            s["words"].append({"text": label, "do": "count", "on": on_word(s["roman"], str(nums[-1])) or word,
                               "x": _clip(target[0], 12, 88), "y": _clip(target[1] - 21, 8, BAND_TOP - 12),
                               "parts": [str(nums[0]), str(nums[-1])], "to": [], "colour": "gold"})
        source = next((self.find(world, c)[0] for c in row.get("cheezein") or []
                       if actor(c) in ("water", "H2O") and self.find(world, c)), None)
        self.gather(s, who or "H⁺", target, min(8, groups[-1] if len(groups) == 1 else sum(groups[1:]) or groups[-1]),
                    source=source, place=name)

    def said_count(self, s: dict, row: dict, world: dict, word: str) -> None:
        """A count with no counter of the picture's own, for any chapter: what the line itself counts
        (``bole_ginti``), so the screen never shows a number the line does not say. One thing counted gathers as beads
        beside its place under its counter; several stand as counter cards; the note's own counters ('laga: 2',
        'bana: 0') and things only the note names ("10 kadam") come when the line says their number."""
        text, things = self.text(row), {}
        atoms = self.atoms_said(row, text)
        try:
            self.count_said(s, row, world, word, {el for _, el, _, _ in atoms}, {(k, n) for k, _, n, _ in atoms})
        finally:
            self.atoms_shown(s, row, world, text, atoms)

    def atoms_said(self, row: dict, text: str) -> list:
        """[(kit molecule, element word, how many, the number's word)]: the atoms a line counts in a molecule it names
        ("glucose, jisme chhe carbon hain"; "pyruvic acid ke do molecule, har ek mein teen carbon"), only where the
        molecule's own drawn structure has exactly that many. The count is then shown on the molecule itself; loose C
        balls beside it said nothing of where those carbons are (12.6's film b, line 16, glycerol)."""
        counts = bole_ginti.said(text, {el: [el] for el in ELEMENTS})
        if not counts:
            return []
        tokens, listed = studio_film._tokens(text), [norm(c) for c in row.get("cheezein") or []]
        names = [(n, actor(str(v.get("naam") or n)) or actor(n)) for n, v in self.vastu.items()]
        names = [(n, k) for n, k in names if k and atoms_in(k, "C")]
        said = {k: self.first_said([n, k] + studio_film.telling_words(k), text) for n, k in names if studio_film.says(k, tokens)}
        others = [k for _, k in sorted((listed.index(norm(n)), k) for n, k in names if norm(n) in listed)]
        out: list = []
        for x in counts:
            # the molecule the number is said of: the one named last before it, then the next one, then the line's own
            here = int(x.get("at") or 0)
            near = sorted(said, key=lambda k: (said[k] > here, abs(said[k] - here))) + others
            k = next((k for k in near if atoms_in(k, ELEMENTS[x["thing"]]) == x["n"]), "")
            if k and x["n"] >= 2 and not any(o[0] == k for o in out):
                out.append((k, x["thing"], x["n"], self.number_word(text, x["n"])))
        return out

    @staticmethod
    def first_said(names: list, text: str) -> int:
        """Where in a line one of a thing's names is first said (whole words: "glyceraldehyde" is not in "glycerol");
        the line's end when only a word many things share ("acid") says it."""
        own = {w for n in names for w in studio_film._tokens(n)} - {"acid", "molecule", "atom", "phosphate"}
        return next((m.start() for m in re.finditer(r"[\w⁺₀-₉ᵢ-]+", text or "") if studio_film._tokens(m[0]) & own), len(text or ""))

    def atoms_shown(self, s: dict, row: dict, world: dict, text: str, atoms: list) -> None:
        """Each counted molecule stands on its line with that many of its atoms ringed and numbered one by one as the
        number is said (``gino``); a molecule the line already brings carries the count, else it comes to its place: its
        own, else over what the line says it of ("C₄ paudhon mein ... oxaloacetic acid"), and never on another one."""
        for k, el, n, on in atoms:
            mark = {"el": ELEMENTS[el], "n": n, "label": el, "on": on}
            here = [m for m in s["moves"] if m["what"] == k and not m.get("loop")]
            if here:
                for m in here:
                    m["gino"] = dict(mark)
                continue
            if any(k == i.get("what") for r in s["reacts"] for i in (r.get("inputs") or []) + (r.get("outputs") or [])):
                continue                                    # the line's joining or breaking shows it already
            name = next((x for x in self.vastu if actor(x) == k), k)
            clear = points_of(world.get("clear") or [])
            at = (self.find(world, name) or [None])[0] or self.said_over(world, text, k, name) or (clear or [None])[0] or [50.0, 40.0]
            stands = [m["points"][-1] for m in s["moves"] if not m.get("loop") and atoms_in(m["what"], "C")]
            free = lambda q: all(abs(q[0] - p[0]) > 20 or abs(q[1] - p[1]) > 24 for p in stands)
            tries = [[_clip(q[0], 14, 86), _clip(q[1], 16, BAND_TOP - 16)] for q in [at, *clear, *([at[0] + d, at[1]] for d in (24, -24, 48, -48))]]
            x, y = next((q for q in tries if free(q)), tries[0])
            s["moves"].append({"what": k, "colour": COLOUR.get(k, "gold"), "label": "", "points": [[x - 2, y + 2], [x, y]],
                               "count": 1, "ms": round(min(8000.0, 950 * seconds(text))), "loop": False, "to": "", "by": "", "size": 2.4,
                               "gino": mark})

    def said_over(self, world: dict, text: str, k: str, name: str) -> list | None:
        """Where a molecule with no place of its own stands: above the picture's thing the line says it of, the one named
        last before it by a word no other thing of the picture has ("C₃ paudhon mein ... PGA": over the C₃ plant)."""
        spots = {n: points_of(v) for n, v in (world.get("at") or {}).items() if not self.SAB_MEIN.match(norm(n))}      # "dono paudhon" is no one thing
        root = lambda w: re.sub(r"(?<=\w{3})(?:on|[aeiou])$", "", w)                 # "neela dabba", "neele dabbe mein", "neele dabbon mein"
        toks = {n: {root(w) for w in studio_film._tokens(n)} for n, v in spots.items() if v and not actor(n)}
        here, before, low = self.first_said([name, k] + studio_film.telling_words(k), text), [], studio_film._plain(text).lower()
        for n, own in toks.items():
            alone = own - set().union(*[t for m, t in toks.items() if m != n])
            at = min((m.start() for w in alone for m in re.finditer(rf"(?<!\w){re.escape(w)}\w{{0,2}}(?!\w)", low)), default=-1)
            if 0 <= at < here:
                before.append((at, n))
        if not before:
            return None
        x, y = centre(spots[max(before)[1]])
        return [x, y - 24]

    def count_said(self, s: dict, row: dict, world: dict, word: str, on_molecule: set, atoms_of: set = frozenset()) -> None:
        """``said_count`` without the atoms a molecule of the line shows on itself (``on_molecule``), and without that
        number read as so many of the molecule (``atoms_of``: "teen carbon wala PGA" is one PGA of three carbons; its
        card said "3-PGA 3", 11.7.2's film a, line 29)."""
        text, things = self.text(row), {}
        for name, v in self.vastu.items():
            label = str(v.get("naam") or name)
            if on_molecule and ELEMENT_OF.get(atom_of(v)) in on_molecule:
                continue
            things[label] = [label] + studio_film.said_names(actor(label)) + studio_film.MOVER_WORDS.get(actor(label), []) + \
                [w for w in studio_film.SAID_AS.get(actor(label), "").split() if len(w) > 2]
        listed = [norm(c) for c in row.get("cheezein") or []]
        note = self.note_counts(row)
        for label, _ in note:
            things.setdefault(label, [label])
        got = bole_ginti.totals(bole_ginti.said(text, {k: v for k, v in things.items() if norm(k) in listed})
                                or bole_ginti.said(text, things))
        for x in bole_ginti.totals(bole_ginti.said(text, {label: [label] for label, _ in note})):
            if len(got) < 4 and not any(studio_film._tokens(x["thing"]) & studio_film._tokens(" ".join(things.get(y["thing"]) or [y["thing"]]))
                                        for y in got):
                got.append(x)
        numbers = {bole_ginti.number(w) for w in re.findall(r"[\w]+", text)}
        got = [x for x in got if not studio_film._tokens(x["thing"]) & on_molecule and (actor(x["thing"]), x["n"]) not in atoms_of]
        note = [x for x in note if not studio_film._tokens(x[0]) & on_molecule]
        if not got:                     # the note names the thing, and the line says its number or its counter's name
            got = [{"n": int(n), "thing": label, "each": False} for label, n in note
                   if n != "1" and ((int(n) in numbers and spoken(text, label)) or self.counter_word(row, label, quoted_only=True))]
        if not got:
            return                      # nothing is counted aloud: no counter (the line's own light and camera show it)
        if len(got) == 1 and 2 <= got[0]["n"] <= 12 and actor(got[0]["thing"]):
            thing, n = got[0]["thing"], got[0]["n"]
            place = next(((name, at) for name, at in self.containers(row, world, thing)), None) or \
                next((("", self.find(world, c)[0]) for c in row.get("cheezein") or [] if self.find(world, c)), None)
            if place:
                x, y = _clip(place[1][0], 12, 88), place[1][1]
                s["count"] = {"x": x, "y": _clip(y - 12, 8, BAND_TOP - 6),
                              "groups": [{"n": n, "label": thing, "colour": "gold"}], "then": []}
                s["words"].append({"text": thing, "do": "count", "on": self.number_word(text, n) or word, "x": x,
                                   "y": _clip(y - 21, 8, BAND_TOP - 12), "parts": ["0", str(n)], "to": [], "colour": "gold"})
                self.gather(s, thing, place[1], min(8, n), place=place[0])
                return
        for k, x in enumerate(got[:4]):
            s["words"].append({"text": x["thing"], "do": "count", "on": self.number_word(text, x["n"]) or word, "x": 84,
                               "y": 12 + 9 * k, "parts": ["0", str(x["n"])], "to": [], "colour": "gold"})

    @staticmethod
    def number_word(text: str, n: int) -> str:
        """The line's own word for a number ("chhe" for 6), the moment its counter counts up."""
        return next((w for w in re.findall(r"\w+", text) if bole_ginti.number(w) == n), "")

    COUNTED_AS = re.compile(r"(\d+)\s+([^\d,;=()]+?)(?=\s*(?:[,;=(]|$|\d))|([A-Za-z][\w ]*?)\s*:?\s+(\d+)(?=\s*(?:[,;]|$))")

    COUNT_CUT = re.compile(r"(?i)\s+(?:par|mein|se|ke|ki|ka|ko|tak|gin\w*|lag\w*|ban\w*|bach\w*|hue|hai|hain|the|thi|alag|jude?)\b.*$")
    COUNT_LEAD = re.compile(r"(?i)^(?:net|kul|har|bhi|aur|ab|pehle|sirf|wal[aei]|gin\w*|lag\w*|ban\w*|bach\w*)\s+")

    def count_label(self, label: str) -> str:
        """What a number counts, as a name for its card: "carbon gine" -> "carbon", "kadamon par laga" -> "kadamon"; ""
        when nothing is named ("3 + 3", "4 × 3"): a card reading "+" or "×" counted nothing (12.2's and 12.6's films)."""
        label, before = re.sub(r"[+×=−→-]+", " ", label).strip(), None
        while label != before:
            before, label = label, self.COUNT_LEAD.sub("", self.COUNT_CUT.sub("", label)).strip()
        return label if re.search(r"[A-Za-zα-ω]{2}", label) and not self.COUNT_LEAD.match(label + " ") else ""

    def counter_word(self, row: dict, label: str, quoted_only: bool = False) -> bool:
        """Whether the word before a number names its counter ("laga 2, bana 0" shown as 'laga: 2'; "PGAL 2"): the
        writer quotes it for the screen, or it is a thing."""
        quoted_ = " ".join(re.findall(r"[\"“”'‘’]([^\"“”'‘’]{1,40})[\"“”'‘’]", str(row.get("dekhna") or ""))).lower()
        words_ = [w for w in re.findall(r"\w+", label.lower())]
        if not words_ or all(w in re.findall(r"\w+", quoted_) for w in words_):
            return bool(words_)
        return not quoted_only and (norm(label) in self.vastu or bool(actor(label)))

    def note_counts(self, row: dict) -> list:
        """[(name, number)] of what the writer's badlaav counts ("ginti: 10 mazdoor", "hisaab: laga 2, bana 0")."""
        said = re.sub(r"^\s*(ginti|hisaab)\s*:\s*", "", str(row.get("badlaav") or ""), flags=re.I)
        pairs: list = []
        for m in self.COUNTED_AS.finditer(said):
            n, label = (m.group(1), self.count_label(m.group(2))) if m.group(1) else (m.group(4), m.group(3).strip())
            if not m.group(1) and not self.counter_word(row, label):
                continue                # "pehle 6 carbon": the word before the number only says when
            if label and len(label) <= 24 and (label, n) not in pairs:
                pairs.append((label, n))
        return pairs

    def per_unit(self, s: dict, row: dict, world: dict, said: str) -> bool:
        """"har NADPH par stroma ka counter −1" (job b1, L10): for each thing made, one of the counted thing leaves the
        place: it goes from the place to where the thing was made, and the place shows "H⁺ −1"; the thing made is the
        one already on the picture (ringed), not a new one (b1 made a second NADPH and counted NADPH up at the stroma)."""
        m = self.PER_UNIT.search(said)
        if not m:
            return False
        unit = actor(m.group("unit"))
        who = next((c for c in row.get("cheezein") or [] if actor(c) and actor(c) != unit), "") or "H⁺"
        place = self.find_loose(world, m.group("place")) or self.find(world, m.group("place"))
        if not place:
            return False
        at = [_clip(place[0][0]), _clip(place[0][1], 6, BAND_TOP - 6)]
        made = getattr(self, "made_at", {}).get(unit)
        made = made or (self.find(world, m.group("unit")) or [None])[0]
        text = s["roman"]
        when = on_word(text, "kam") or on_word(text, "ghat") or on_word(text, who) or on_word(text, row.get("shabd") or "")
        sign = "+" if m.group("sign") == "+" else "−"
        if made:
            if sign == "−":
                s["moves"].append({"what": actor(who), "colour": COLOUR.get(actor(who), "gold"), "label": "",
                                   "points": [at, [_clip(made[0]), _clip(made[1])]], "count": 1,
                                   "ms": round(max(1600.0, 0.5 * seconds(text) * 1000)), "loop": False,
                                   "to": m.group("unit") if spoken(text, m.group("unit")) else "", "by": "", "size": 2.0})
            s["sketch"].append(sk(f"ring{row.get('n')}", "ring", [[_clip(made[0]), _clip(made[1])],
                                                                 [_clip(made[0] + 4), _clip(made[1])]], "gold",
                                  on_word(text, m.group("unit")) or when))
        s["sketch"].append(sk(f"ginti{row.get('n')}", "text", [[_clip(at[0] + 2), _clip(at[1] + 7, 6, BAND_TOP - 4)]],
                              "gold", when, f"{bare(who) if not actor(who) else who} {sign}{m.group('k')}"))
        return True

    def two_ways(self, s: dict, row: dict, world: dict, said: str) -> bool:
        """"stroma ka counter ghata, lumen ka counter badha" (job b1, L17): the thing goes from the place that loses it
        into the one that gains it and gathers there; each place shows its way ("H⁺ ↓", "H⁺ ↑")."""
        m = self.TWO_WAYS.search(said)
        if not m:
            return False
        who = next((c for c in row.get("cheezein") or [] if actor(c)), "") or "H⁺"
        ends = {}
        for name, verb in ((m.group("a"), m.group("va")), (m.group("b"), m.group("vb"))):
            got = self.find_loose(world, name) or self.find(world, name)
            if not got:
                return False
            ends["down" if verb.startswith("ghat") else "up"] = (name, got[0])
        if set(ends) != {"down", "up"}:
            return False
        text = s["roman"]
        for way, (name, p) in ends.items():
            when = on_word(text, "ghat" if way == "down" else "badh") or on_word(text, name) or on_word(text, who)
            s["sketch"].append(sk(f"ginti{row.get('n')}{way[0]}", "text",
                                  [[_clip(p[0] + 3), _clip(p[1] + (7 if way == "down" else -6), 8, BAND_TOP - 4)]], "gold", when,
                                  f"{who} {'↓' if way == 'down' else '↑'}"))
        self.gather(s, who, ends["up"][1], 4, source=ends["down"][1], place=ends["up"][0])
        return True

    def scale_at(self, world: dict, value: float) -> list:
        """Where a number sits on a world drawn as a scale (the pH strip's tiles "0 (bahut khatta)", "5", "7", "14"):
        read off the map's numbered places, in between by a straight line; None when the picture has no scale."""
        ticks = []
        for k, v in (world.get("at") or {}).items():
            m = re.match(r"\s*(\d+(?:\.\d+)?)\b", str(k))
            pts = points_of(v)
            if m and len(pts) == 1:
                ticks.append((float(m.group(1)), pts[0]))
        if len(ticks) < 2:
            return None
        ticks.sort()
        lo, hi = ticks[0], ticks[-1]
        # the numbers of one scale stand in one row (or column), evenly: "0 ka nishaan" of a Δt bar and "3.84", "3.92"
        # of the ruler above it are two rulers, not one (jobs ph19b and ph19-k2b, 2.2b: 0 1 2 3 climbed the picture)
        if len(ticks) > 2:
            span = hi[0] - lo[0] or 1.0
            for v, p in ticks[1:-1]:
                u = (v - lo[0]) / span
                if math.hypot(p[0] - lo[1][0] - u * (hi[1][0] - lo[1][0]), p[1] - lo[1][1] - u * (hi[1][1] - lo[1][1])) > 12:
                    return None
        if abs(hi[1][0] - lo[1][0]) > 8 and abs(hi[1][1] - lo[1][1]) > 8:
            return None
        for a, b in zip(ticks, ticks[1:]):
            if a[0] <= value <= b[0]:
                lo, hi = a, b
                break
        if hi[0] == lo[0]:
            return list(lo[1])
        u = (value - lo[0]) / (hi[0] - lo[0])
        return [round(lo[1][0] + u * (hi[1][0] - lo[1][0]), 1), round(lo[1][1] + u * (hi[1][1] - lo[1][1]), 1)]

    def times_steps(self, s: dict, row: dict, world: dict, said: str) -> bool:
        """Steps that multiply on a scale ("har ank par H⁺ ×10", "8 → 5: 10 × 10 × 10 = 1000 guna"; job b1, L26-L27):
        an arrow "×10" over each step between the scale's tiles, the value over each tile, and the counter stepping
        1 → 10 → 100 (→ 1000), never counting through the numbers in between (b1's frames read "H⁺ 154")."""
        dek = norm(row.get("dekhna"))
        times = self.TIMES.search(said + " " + dek)
        if not times or not self.scale_at(world, 7):
            return False
        if not re.search(r"(?i)\bguna\b|\bhar (?:ank|number|kadam)\b|×\s*10\b", " ".join([said, dek, norm(self.text(row))])):
            return False                                    # "2 line × 2 = 4 ATP" multiplies, but no scale steps
        k = int(times.group("k") or 10) if times.group("k") else 10
        pairs = [(float(a), float(b)) for a, b in re.findall(r"(\d+)\s*(?:se|→|->)\s*(\d+)", said + "; " + dek)
                 if 0 <= float(a) <= 14 and 0 <= float(b) <= 14 and a != b]
        if not pairs:
            return False
        a, b = pairs[0][0], pairs[0][1]
        if len(pairs) > 1 and abs(pairs[0][1] - pairs[0][0]) == 1:
            b = pairs[-1][1]                                 # "8 se 7, 7 se 6": one walk, 8 → 6
        step = -1.0 if b < a else 1.0
        tiles = [a + step * j for j in range(int(abs(b - a)) + 1)][:5]
        text = s["roman"]
        who = next((c for c in row.get("cheezein") or [] if actor(c)), "") or "H⁺"
        values = [k ** j for j in range(len(tiles))]
        words = [w for w in re.findall(r"[\w⁺₁₀ᵢ'-]+", text)]
        n = row.get("n")
        for j, tile in enumerate(tiles):
            p = self.scale_at(world, tile)
            when = words[min(len(words) - 1, round((j + 1) * len(words) / (len(tiles) + 1)))] if words else ""
            s["sketch"].append(sk(f"ginti{n}-{j}", "text", [[_clip(p[0]), _clip(p[1] - 13, 6, BAND_TOP - 4)]], "gold",
                                  when, f"{values[j]:,}".replace(",", "")))
            if j:
                q = self.scale_at(world, tiles[j - 1])
                s["sketch"].append(sk(f"guna{n}-{j}", "arrow", [[_clip(q[0]), _clip(q[1] - 8, 6, BAND_TOP - 4)],
                                                                 [_clip(p[0]), _clip(p[1] - 8, 6, BAND_TOP - 4)]],
                                      "gold", when, ""))
                s["sketch"].append(sk(f"guna{n}-{j}t", "text", [[_clip((q[0] + p[0]) / 2), _clip(p[1] - 19, 6, BAND_TOP - 4)]],
                                      "chalk", when, f"×{k}"))
        top = self.scale_at(world, (a + b) / 2)
        s["words"].append({"text": who, "do": "count", "on": words[0] if words else "",
                           "x": _clip(top[0], 12, 88), "y": _clip(top[1] - 32, 8, BAND_TOP - 12),
                           "parts": [str(v) for v in values], "to": [], "colour": "gold",
                           # each step as its tile's value is said: spread over the line, not 2.7 s and then still
                           "gap": round(max(900.0, 0.7 * seconds(text) * 1000 / max(1, len(values) - 1)))})
        return True

    def crowd_count(self, s: dict, row: dict, world: dict, said: str) -> bool:
        """"lumen mein ginti zyada, plus zyada" (job b1, L32): no numbers, a crowd: the thing gathers in the place the
        badlaav names (their plus signs are the H⁺'s own), with its beads by it."""
        m = re.search(r"([\w ]+?)\s+mein\s+ginti\s+zyada", said)
        if not m:
            return False
        who = next((c for c in row.get("cheezein") or [] if actor(c)), "") or "H⁺"
        got = self.find_loose(world, m.group(1)) or self.find(world, m.group(1))
        if not got:
            return False
        inside = area_of(world, m.group(1))
        target = got[0] if not inside or in_poly(inside, got[0]) else into(inside, got[0])
        s["count"] = {"x": _clip(target[0], 12, 88), "y": _clip(target[1] - 12, 8, BAND_TOP - 6),
                      "groups": [{"n": 6, "label": who, "colour": "gold"}], "then": []}
        self.gather(s, who, target, 6, place=m.group(1))
        return True

    def numbered_places(self, row: dict, world: dict) -> list:
        """The places a line lights one by one, in order: "PS II ka paani wala hissa (1), PQ (2), FNR (3)" in its
        dekhna, or its cheezein when it says "teen jagah" / "ek-ek kar"; [] for a line that lights one thing."""
        dek = str(row.get("dekhna") or "")
        named = [(int(m.group(2)), m.group(1).strip(" ,:;")) for m in self.NUMBERED.finditer(dek)]
        out = []
        if len(named) >= 2:
            things = list(row.get("cheezein") or [])
            for k, name in sorted(named):
                got = next((self.find(world, c) for c in things if norm(c) and norm(c) in norm(name)), None) or \
                    find_loose(world, name)
                if got:
                    out.append((k, name, got[0]))
        elif re.search(r"(?i)\b(teen|do|chaar|teeno|dono)\s+jagah|ek-ek kar", dek + " " + self.text(row)):
            out = [(k + 1, c, ps[0]) for k, (c, ps) in enumerate((c, ps) for c, ps in self.places(row, world) if ps)]
        return out if len(out) >= 2 else []

    def numbering(self, s: dict, row: dict, world: dict, word: str) -> None:
        """Places in order: a ring on each with its number beside it, kept for the shot, so later lines can point at
        "number 1" (job k6, 11.6.3b L22 and L26)."""
        n = row.get("n")
        here = norm(row.get("duniya"))
        for k, name, p in self.numbered_places(row, world):
            at = [_clip(p[0]), _clip(p[1], 4, BAND_TOP - 2)]
            s["sketch"].append(sk(f"jagah{n}-{k}", "ring", [at, [_clip(at[0] + 4.5), at[1]]], "gold", word, hand=True))
            s["sketch"].append(sk(f"jagah{n}-{k}n", "text", [[_clip(at[0] + 5.5), _clip(at[1] - 5.5, 5, BAND_TOP - 4)]],
                                  "gold", word, str(k)))
            self.numbers.setdefault(here, {})[k] = at

    def change(self, s: dict, row: dict, world: dict, text: str, word: str, kriya: str) -> None:
        """The badlaav's change when the line's kriya did not show it (a line can move and make: "paani toota,
        electron nikla"; "ADP aur Pᵢ judkar ATP"); a joining with a raasta also sends its mover along it; a picture's
        next state ("tasveer agli haalat mein") is the shot's next step; "lumen mein H⁺ badhe": they gather there."""
        said = norm(row.get("badlaav"))
        grows = re.search(r"([\w⁺+ ]+?)\s+mein\s+([\w⁺+]+)\s+(badh|bhar|jama)", said)
        if grows and kriya in ("aana-jaana", "le jaana") and actor(grows.group(2)) and not s["reacts"]:
            place = self.find_loose(world, grows.group(1))
            trips = [m for m in s["moves"] if not m.get("loop") and m.get("what") == actor(grows.group(2))]
            if place and not any(m.get("stay") for m in s["moves"]):
                source = trips[0]["points"][-2] if trips and len(trips[0]["points"]) >= 2 else None
                self.gather(s, grows.group(2), place[0], 4, source=source, place=grows.group(1))
        dek = norm(row.get("dekhna"))
        if kriya in ("aana-jaana", "le jaana", "bharna-khaali") and re.search(r"\bpaani\s+toot", dek) and not s["reacts"]:
            # "paani toot kar H⁺ lumen mein aayein" on a road from the water (job b1, L15): the water splits where it is
            # and its H⁺ go into the space, instead of an H⁺ gliding out of an unbroken water
            water = (self.find(world, "PS II ka paani") or self.find(world, "paani") or [None])[0]
            space = next((k for k in (world.get("areas") or {}) if self.INSIDE.search(k) and norm(k) in dek), "")
            poly = area_of(world, space)
            if water and poly:
                trips = [m for m in s["moves"] if not m.get("loop") and m.get("what") == "H+" and m.get("points")
                         and math.hypot(m["points"][0][0] - water[0], m["points"][0][1] - water[1]) < 5]
                rest = [m for m in s["moves"] if not m.get("loop") and m not in trips]
                if not trips or len(rest) > 1:
                    trips = None        # its H⁺ already come out another way (k18, L19): no second showing
            if water and poly and trips:
                s["moves"] = [m for m in s["moves"] if m not in trips]
                meet = into(poly, [water[0] + 3, water[1] + 3])
                spots = spots_in(poly, 2, near=meet, reach=10) or [[_clip(meet[0] - 4), meet[1]], [_clip(meet[0] + 4), meet[1]]]
                s["reacts"].append({"inputs": [{"what": "H2O", "from": [_clip(water[0]), _clip(water[1])], "came": "",
                                                "road": []}], "at": [_clip(meet[0]), _clip(meet[1])],
                                    "outputs": [{"what": "H+", "to": [_clip(q[0]), _clip(q[1])]} for q in spots[:2]],
                                    "label": "", "ms": 2800, "loop": False, "leave": 0, "size": 1.8})
        if not said:
            return
        changed = bool(s["reacts"] or s["unsketch"] or s["to_step"] >= 0)
        if "agli haalat" in said and (world.get("states") or []):
            s["to_step"] = 1
            return
        if kriya == "judna" and str(row.get("raasta") or "").strip() and not [m for m in s["moves"] if not m.get("loop")]:
            self.journey(s, row, world, self.kaam(row), text)
        if changed:
            return
        if re.search(r"\btoot", said):
            self.breaking(s, row, world, text, word, quiet=True)
        elif re.search(r"judkar|jud kar|\bban(a|e|i|ta)\b", said):
            self.joining(s, row, world, text, quiet=True)

    def background(self, s: dict, row: dict, world: dict, duniya: dict) -> None:
        """What keeps moving behind a world's lines (peeche_chalti): the map's flow, from the line it names on."""
        flow = world.get("flow") or {}
        said = str(duniya.get("peeche_chalti") or "")
        if said:
            self.need("flow", said)
            here = norm(row.get("duniya"))
            named = {norm(c): c for r in self.rows if norm(r.get("duniya")) == here for c in r.get("cheezein") or []}
            for wheel in self.WHEEL.findall(said):
                # a wheel the flow runs over is a cut part, so the water turns it (Navin on job b2, 10 December 2026:
                # "turbine nhi ghumta"; the map had cut nothing, as nothing asked for it); named as the lines name it
                self.need("parts", named.get(norm(wheel), wheel))
        if not flow or not said:
            return
        start = re.search(r"line\s*(\d+)", said)
        if start and int(row.get("n") or 0) < int(start.group(1)):
            return
        if not self.flow_begun(row, said):
            return
        if getattr(self, "flowing", False):
            return          # given once a shot: the player keeps a shot's actors to its end, so a flow given on every line
            # stacked (job cf5r's review: four H⁺ flows on S10, six water streams on S13, the camera chasing each)
        what = self.flow_what(flow)
        s["moves"].append({"what": what, "colour": COLOUR.get(what, "gold"), "label": "",
                           "points": thin(points_of(flow["points"])), "count": 7 if what in self.CHHOTE else 4, "ms": 7000, "loop": True, "to": "",
                           "by": "", "size": 0})
        self.flowing, self.flow_move = True, s["moves"][-1]
        self.flow_roads = list(getattr(self, "flow_roads", [])) + [s["moves"][-1]["points"]]
        self.spin_wheels(s, world, s["moves"][-1]["points"])

    WHEEL = re.compile(r"(?i)\b(turbine|pahiya|chakki|wheel|pankha|rotor)\b")

    def spin_wheels(self, s: dict, world: dict, road: list) -> None:
        """What flows past a wheel the picture cuts turns it (Navin, 1 December: "kya turbine ghuma"; jobs cf5r's and
        cf5s's reviews, L41; job b2: the dam's own flow ran past the turbine and it stood still). A wheel the map names
        on the road but has not cut is asked for (``needs``)."""
        samples = self._samples(road)
        for p in world.get("parts") or []:
            b = p.get("box") or []
            if len(b) == 4 and self.WHEEL.search(str(p.get("name") or p.get("id"))) and \
                    any(math.hypot(q[0] - (b[0] + b[2]) / 2, q[1] - (b[1] + b[3]) / 2) < 10 for q in samples) and \
                    not any(a.get("part") == p["id"] for a in s["acts"]):
                s["acts"].append({"part": p["id"], "do": "spin", "toward": [], "turns": 0, "rider": "", "with_part": "",
                                  "follow": False})
        cut = {norm(p.get("name") or p.get("id")) for p in world.get("parts") or []}
        for name, v in (world.get("at") or {}).items():
            at = points_of(v)
            if self.WHEEL.search(name) and at and norm(name) not in cut and \
                    any(math.hypot(q[0] - at[0][0], q[1] - at[0][1]) < 10 for q in samples):
                self.need("parts", name)

    FLOW_SAYS = {"e-": re.compile(r"(?i)\belectron"), "H+": re.compile(r"(?i)(\bh\+|\bh⁺|\bproton|\bhydrogen ion)"),
                 "water": re.compile(r"(?i)\b(paani|pani|water|jal|dhaara|beh\w*)\b")}
    CHHOTE = {"dot", "drop", "water", "light", "spark", "e-", "H+"}      # small enough to flow close behind one another; whole molecules need room to be told apart
    QUIET_KAAM = {"sawaal", "naya shabd", "matlab", "ishaara", "exam"}

    def name_flows(self) -> None:
        """A map that calls what flows only "drop" or "dot" gets the thing the world itself says keeps moving: "carbon ke moti
        seedhi par neeche behte rahein" flows as carbon atoms, not as seven golden drops along a railway (12.6g, seen on the
        frame, 24 December 2026). A drop stays a drop where a liquid moves. A map drawn for the whole heading says it in a sentence, "hawa se CO₂ patti mein aata rahe": that is the CO₂ of its words, and no row of golden balls that fall into a leaf
        (11.7.2 b, seen on the frame, 31 December 2026)."""
        for key, world in list(self.worlds.items()):
            flow = world.get("flow") or {}
            own = str(flow.get("what") or "")
            vaakya = bool(own) and " " in own and not (studio_film.known(own) or actor(own))
            if own not in ("drop", "dot") and not vaakya:
                continue
            said = own if vaakya else str((self.duniya.get(key) or {}).get("peeche_chalti") or "")
            order = [studio_film._stem(w) for w in re.findall(r"[a-z0-9⁺₀-₉]+", norm(said))]
            named = []
            for v in self.vastu.values():
                words = [studio_film._stem(w) for w in bole_naam.words(v.get("naam"))]
                if actor(v.get("naam")) and words and all(w in order for w in words):
                    named.append((min(order.index(w) for w in words), actor(v.get("naam"))))
            named = named or [(i, actor(w)) for i, w in enumerate(x.strip(",.;:()") for x in said.split()) if vaakya and actor(w)][:1]
            what = min(named)[1] if named else "dot" if (vaakya or flow["what"] == "drop") and said and not re.search(
                r"(?i)\b(tel|paani|pani|water|jal|dhaar|boond\w*|ras)\b", said) else "drop" if vaakya else flow["what"]
            what = "water" if vaakya and what == "H2O" else what          # what flows in a sentence is water and no single molecule of it
            if what != flow["what"]:
                self.worlds[key] = dict(world, flow=dict(flow, what=what))

    @staticmethod
    def flow_what(flow: dict) -> str:
        """What a world's flow is drawn as: a sprite or a kit thing by any of its names, else a dot (the maps of 12.6
        wrote "Gaadi" and "Sarson ka tel", which the film refused)."""
        what = str(flow.get("what") or "H+")
        return what if studio_film.known(what) else actor(what) or "dot"

    def hushed(self, s: dict, row: dict, world: dict) -> bool:
        """Whether the shot's running flow pauses on this line: it plays only on a line that speaks of what flows and
        does not move that thing itself, and never on a question, a new word, a meaning, a pointer or an exam line (job
        k7, 11.6.3b, Navin, 9 December 2026: "kaam ko ek taya cheej maan liya hai jo script ke purpose ko nhi pura krti
        dikh rahi jaise electron ka flow": seven electrons ran under 18 lines, a question and term lines among them,
        and the one electron a line was about was lost among them)."""
        flow = world.get("flow") or {}
        if not getattr(self, "flowing", False) or not flow:
            return False
        what = actor(flow.get("what") or "") or flow.get("what") or "H+"
        if world.get("ruka"):
            return True                      # the picture stands in a state in which it does not go on: vapour streamed out of a pore that was shut (11.10.4, 1 January 2027)
        if set(self.kaam(row)) & self.QUIET_KAAM:
            return True
        if re.search(r"(?i)\bnahi\s+(guzar|jaa|ja\b|chal|beh|bah|pahunch|aa)\w*", self.text(row)):
            return True                      # the line says it does not go there, so nothing goes there (12.6g, line 2)
        own = {m["what"] for m in s["moves"] if not m.get("loop")}
        own |= {i.get("what") for r in s["reacts"] for i in r.get("inputs") or []}
        own |= {o.get("what") for r in s["reacts"] for o in r.get("outputs") or []}
        if what in own or (what == "water" and own & {"H2O"}):
            return True
        says = self.FLOW_SAYS.get(what)
        line = norm(self.text(row)) + " " + norm(row.get("dekhna"))
        if says:
            return not says.search(line)
        # any other thing, by every name the script says it by (the table above knew Chapter 11's three; the glucose,
        # CO₂ and sucrose of 12.2's and 12.6's worlds stood hushed on every line, so their flow never played)
        if studio_film.known(what) and what not in studio_film.SPRITES:
            return not studio_film.says(what, studio_film._tokens(self.text(row)))
        said = str((self.duniya.get(norm(row.get("duniya"))) or {}).get("peeche_chalti") or "")
        if re.search(r"(?i)\b\w+(?:ne|na)\s+ke\s+baad\b", said):
            here = [r for r in self.rows if norm(r.get("duniya")) == norm(row.get("duniya"))]
            if next((r for r in here if self.flow_begun(r, said)), None) is row:
                return False              # the line that starts it ("agarbatti jale": the scent spreads from here)
        return not self.flow_thing_said(row, flow)

    def flow_thing_said(self, row: dict, flow: dict) -> bool:
        """Whether the line says the world's own moving thing ("gaadi", "maal", "jad"): a thing of the vastu-kosh that
        the world's ``peeche_chalti`` moves and the line names or lists."""
        moving = studio_film._tokens((self.duniya.get(norm(row.get("duniya"))) or {}).get("peeche_chalti"))
        spoken = studio_film._tokens(self.text(row))
        for name in list(self.vastu) + [norm(flow.get("what"))]:
            own = {studio_film._stem(w) for w in bole_naam.words(name)}
            if own and own <= moving and own <= spoken:
                return True
        return False

    def flow_where_said(self, shot: dict) -> None:
        """A world's flow comes with the first line that speaks of it, not with the shot's first line (rule E8): given
        hushed on the first line it flashed for a third of a second and then stood in the form as a thing that moves
        unsaid; a flow no line of the shot speaks of is not given."""
        flow, lines = getattr(self, "flow_move", None), shot["sentences"]
        self.flow_move = None
        at = next((k for k, s in enumerate(lines) if flow is not None and any(m is flow for m in s["moves"])), None)
        if at is None or not lines[at].get("hush"):
            return
        lines[at]["moves"] = [m for m in lines[at]["moves"] if m is not flow]
        later = next((k for k in range(at + 1, len(lines)) if not lines[k].get("hush")), None)
        if later is not None:
            lines[later]["moves"].append(flow)
            if flow["what"] in studio_film.SPRITES:       # it stands for the world's thing the line says ("gaadi")
                lines[later]["about"] = sorted({*lines[later].get("about", []), flow["what"]})

    def flow_begun(self, row: dict, said: str) -> bool:
        """Whether a world's flow has begun by this line: "agarbatti jalne ke baad" waits for the line that lights it,
        "jab gate khula ho" for the first line where something goes (job cf5r's review: the incense smoked before it
        was lit, the dam's water ran through the turbine from the first line)."""
        here = norm(row.get("duniya"))
        earlier = [r for r in self.rows if norm(r.get("duniya")) == here and int(r.get("n") or 0) <= int(row.get("n") or 0)]
        after = re.search(r"(?i)\b(\w+?)(?:ne|na)\s+ke\s+baad\b", said)
        if after:
            stem = after.group(1)
            return any(re.search(rf"(?i)\b{re.escape(stem)}\w*", str(r.get("dekhna") or "")) for r in earlier)
        if re.match(r"(?i)\s*jab\b", said):
            return any(str(r.get("kriya") or "") in ("aana-jaana", "le jaana", "bharna-khaali", "failna") for r in earlier)
        return True

    def journey(self, s: dict, row: dict, world: dict, kaam: list, text: str) -> None:
        """aana-jaana / le jaana: the thing goes along its raasta once, each stretch its own trip; ``to`` names the place
        only when the line says it (E1); a cut part of the picture goes as an act (push, try)."""
        stretches = self.route(world, row.get("raasta") or "")
        ends = {self.stop_thing(st["names"][-1]) for st in stretches if len(st["names"]) >= 2 and not st["back"]} - {"", "H+", "e-", "light"}
        who = mover(row, self.vastu, made=[m for m, _ in self.recipes(row)], ends=ends)
        for st in stretches:
            for m in st["missing"]:
                self.gaps.append(f"line {row.get('n')}: the map of {row.get('duniya')!r} has no place {m!r}")
        dek = norm(row.get("dekhna"))
        grain = ""
        if not who:
            # a scent's or a dust's grains go as a few dots, never as a cut part (job cf5: "a scent has no edge to cut")
            grain = next((c for c in row.get("cheezein") or [] if GRAINS.search(
                str((self.vastu.get(norm(c)) or {}).get("asli_shakal") or "") + " " + str((self.vastu.get(norm(c)) or {}).get("hilte_hisse") or ""))), "")
            who = grain
        pushed_from, carried = None, {}
        for c in (row.get("cheezein") or []) if who else []:
            # a thing the dekhna says pushes a moving thing ("haath ... khushboo ko ... dhakele") is a cut part, nudged
            # toward the goal (a cut part pushing a cut part is the push act's with_part, below)
            last = norm(c).split()[-1] if norm(c) else ""
            if c != who and last and re.search(r"(?<!\w)" + re.escape(last) + r"(?!\w)[^;]{0,48}\bdhakel", dek):
                self.need("parts", c)
                p = part_of(world, c)
                goal = stretches[0]["points"][-1] if stretches and stretches[0]["points"] else None
                if not (p and p.get("box")) and self.find(world, c):
                    pushed_from = list(self.find(world, c)[0])     # no cut part: from where the map puts the pusher
                if p and goal and p.get("box"):
                    cx, cy = (p["box"][0] + p["box"][2]) / 2, (p["box"][1] + p["box"][3]) / 2
                    # what it pushes leaves from it (job cf5t's review: the grains started above her head, not her hand)
                    pushed_from = [round(cx, 1), round(cy, 1)]
                    d = math.hypot(goal[0] - cx, goal[1] - cy) or 1.0
                    s["acts"].append({"part": p["id"], "do": "try", "toward": [_clip(cx + 8 * (goal[0] - cx) / d),
                                                                                _clip(cy + 8 * (goal[1] - cy) / d)],
                                      "turns": 0, "rider": "", "with_part": "", "follow": False})
        if not who:
            for c in row.get("cheezein") or []:
                if MOVES_ITSELF.search(str((self.vastu.get(norm(c)) or {}).get("hilte_hisse") or "")) or \
                        re.search(r"(?i)dhakel", str((self.vastu.get(norm(c)) or {}).get("hilte_hisse") or "")):
                    self.need("parts", c)            # a thing that is not a kit molecule moves as a cut part
        # a place the road starts from, passes or ends at stays where it is ("Krebs' cycle → H₂O" pulled the cycle's green
        # ring across the figure and laid it on H₂O: 12.6f, line 27, seen on the frame, 24 December 2026)
        stops = {bare(re.sub(r"\s*\([^)]*\)", " ", n)) for st in stretches for n in st["names"]}
        parts = [part_of(world, c) for c in row.get("cheezein") or [] if part_of(world, c)
                 and not (bare(c) in stops and str((self.vastu.get(norm(c)) or {}).get("scale")) == "abstract")]
        own = part_of(world, who) if who and not grain and self.shot_id not in self.flipped else {}
        if own and own.get("box"):
            # the picture paints the thing that goes and the map cut it: the painted one goes, not a small kit copy over
            # it (job cf5's notes on L7: "the picture draws Pᵢ apart ... cut part try, or the kit Pᵢ")
            parts, who = [own] + [p for p in parts if p is not own], ""
        if parts and not who and self.shot_id in self.flipped:
            # a flip-book shot: the cut part cannot move without leaving its twin, so a small drop of its colour goes
            # its road for it (job cf5r's review: Jagendorf's sacs as green drops, tube → acid → base)
            who = next((c for c in row.get("cheezein") or [] if part_of(world, c) is parts[0]), parts[0].get("name") or "")
            grain = "drop"
            b = parts[0].get("box") or []
            if len(b) == 4:
                # it leaves from the part itself, then goes the road (jobs cf5r's and cf5s's reviews: tube → acid → base)
                pushed_from = [round((b[0] + b[2]) / 2, 1), round((b[1] + b[3]) / 2, 1)]
            parts = []
        if parts and not who:
            goal = stretches[0]["points"][-1] if stretches and stretches[0]["points"] else None
            back = any(st["back"] for st in stretches)
            way = track(world, parts, goal)
            if way:                                      # the way itself goes nowhere: the chain of a roller coaster's climb was pulled up its own hill (11.6c, line 11)
                parts = [p for p in parts if p.get("id") == way["goes"]]
            if len(parts) > 1:
                # the part that goes is the one the dekhna names just before its going ("position aur velocity ke dabbe
                # andar, narangi acceleration dabba bhi andar aa jaaye"), not the first of cheezein (job ph18f, 2.1f
                # line 22 pushed the position box into the ring and left acceleration out)
                goes_at = [m.start() for m in PART_GOES.finditer(dek)]
                part_words = {id(p): set(re.findall(r"\w{3,}", norm(p.get("name")))) for p in parts}
                def named_before(p):
                    # a part is known by its own words, not those it shares ("Position ka dabba", "Velocity ka dabba")
                    own_words = part_words[id(p)] - set().union(*[w for k, w in part_words.items() if k != id(p)])
                    hits = [g - m.end() for g in goes_at for w in own_words
                            for m in re.finditer(r"(?<!\w)" + re.escape(w) + r"(?!\w)", dek.lower()) if 0 <= g - m.end() <= 60]
                    return min(hits) if hits else 10 ** 6
                sent = min(parts, key=named_before)
                if named_before(sent) < 10 ** 6 and named_before(parts[0]) >= 10 ** 6:    # the chosen mover is kept when it is named so
                    parts = [sent] + [p for p in parts if p is not sent]
            # a second cut part pushes or carries the first only when the line says so (job ph18a: two things on one
            # road, the second was taken as the first one's rider and nothing went its own way), and never the thing
            # the road goes round or along (job ph18f, 2.1f line 36: the Sun pushed along with the Earth round itself)
            route_words = norm(row.get("raasta"))
            pusher = parts[1] if len(parts) > 1 and CARRIED.search(dek + " " + norm(text)) and not (
                norm(parts[1].get("name")) and re.search(r"(?<!\w)" + re.escape(norm(parts[1].get("name")).split()[-1]) + r"(?!\w)",
                                                         route_words)) and not INSTRUMENT.search(str(parts[1].get("name") or "")) else {}
            do = "try" if back else ("push" if pusher else "go")
            # a "pusher" many times the thing's size carries it (the train the ball rolls in): the camera stays whole so
            # both are seen going; a close follow saw only the ball (job ph13d, 2.1d line 21)
            area = lambda p: max(0.0, (p.get("box") or [0, 0, 0, 0])[2] - (p.get("box") or [0, 0, 0, 0])[0]) * \
                max(0.0, (p.get("box") or [0, 0, 0, 0])[3] - (p.get("box") or [0, 0, 0, 0])[1]) if len(p.get("box") or []) == 4 else 0.0
            carries = bool(pusher) and area(pusher) > 4 * max(area(parts[0]), 1e-6)
            if way:
                do, pusher = "try" if back else "go", {}
            elif goal and ON_WHEELS.search(" ".join(str(parts[0].get(k) or "") for k in ("name", "id"))) and \
                    len(parts[0].get("box") or []) == 4:
                # a vehicle keeps to its own rails or road: it goes along, its height kept (job ph18c's review: aimed at a
                # stop's point, the train's middle went there and it rose off its rails)
                own_y = (parts[0].get("centre") or [0, (parts[0]["box"][1] + parts[0]["box"][3]) / 2])[1]
                goal = [goal[0], own_y]
            if goal:
                s["acts"].append({"part": parts[0]["id"], "do": do, "toward": [_clip(goal[0]), _clip(goal[1])], "turns": 0,
                                  "rider": "", "with_part": pusher.get("id", "") if do == "push" else "",
                                  "follow": do == "push" and not carries, **({"road": way["road"]} if way and do == "go" else {})})
            return
        if not who:
            # nothing the kit can move and no cut part, but the first thing of the line has a place in the picture: a
            # drop of its colour goes its road from there (job cf5r's review: the sacs as green drops, tube → acid → base)
            first = next((c for c in row.get("cheezein") or [] if self.find(world, c)), "")
            if first and stretches and str((self.vastu.get(norm(first)) or {}).get("scale")) in ("roz", "sharir") \
                    and not self.LIQUID.search(first):
                # a frog, a cart, a person: a green drop crossing the grass is not a frog (12.6e, line 33, seen on the
                # frame, 24 December 2026). Its road is drawn from where the picture has it, and the next picture is asked
                # for it as a part that can go
                self.need("parts", first)
                home = list(self.find(world, first)[0])
                goes = [p for st in stretches for p in st["points"]]
                road = thin([home] + [[_clip(p[0], 1, 99), _clip(p[1], 1, 99)] for p in goes])
                if len(road) >= 2:
                    s["sketch"].append(sk(f"raah{row.get('n')}", "line", road, "road", on_word(text, str(row.get("shabd") or "")) or ""))
                self.gaps.append(f"line {row.get('n')}: {first} goes somewhere, and the picture has no cut part of it; its road is drawn")
                return
            # a liquid, or a sac of the cell (Jagendorf's), goes as a drop of its colour; a molecule or an idea never does
            liquid = bool(self.LIQUID.search(first)) or str((self.vastu.get(norm(first)) or {}).get("scale")) not in ("anu", "kan", "abstract", "None", "") \
                or norm(first) in self.vastu and not (self.vastu[norm(first)].get("scale"))
            ride = {k: self.stop_thing(st["names"][0]) or self.stop_thing(st["names"][-1]) for k, st in enumerate(stretches) if st["names"]}
            if first and any(ride.values()) and not liquid:
                # "amino acid ke dhaanche → acetyl CoA": the skeleton arrives as acetyl CoA. A golden drop went to every
                # station of 12.6c and 12.6g (seen on the frames, 24 December 2026)
                who, carried = first, ride
            elif first and stretches:
                who, grain = first, "drop" if liquid else "bead"
                pushed_from = list(self.find(world, first)[0])
        if not who and self.teer_raah(s, row, world, on_word(text, str(row.get("shabd") or "")) or ""):
            return
        if not who:
            self.gaps.append(f"line {row.get('n')}: aana-jaana, but none of {row.get('cheezein')} is a thing BIE can move")
            return
        what = "drop" if grain == "drop" else "dot" if grain or carried else actor(who)
        colour = colour_of(self.vastu.get(norm(who)) or {}) if grain else COLOUR.get(what, "gold")
        line_ms = seconds(text) * 1000
        gate = None
        if what == "H+":
            # H⁺ crosses a membrane only through its channel, never through the lipid (job cf5's notes: the book's
            # "transmembrane channel of the CF₀")
            gate = next((p for k in ("CF₀", "CF0", "ATP synthase") for p in find(world, k)[:1]), None)
        first = len(s["moves"])
        # a particle on its road is the one the line names, wherever it starts ("paani ke tootne se H⁺ badhe" is H⁺)
        riders = self.riders(row, world, stretches) if not grain and not carried and not pushed_from and what not in ("H+", "e-", "light") else {}
        for sn, st in enumerate(stretches):
            if riders or carried:
                what = actor(riders[sn]) if riders else carried.get(sn) or "dot"
                colour = COLOUR.get(what, "gold")
            raw = st["points"]
            if len(st["names"]) >= 3 and what not in ("H+", "e-", "light", "dot", "drop") and not self.stop_thing(st["names"][-1]) \
                    and not back_of(st):
                # through a stop that is another molecule, into a place that is none: what goes in is that molecule
                # ("pyruvic acid → acetyl CoA → Krebs' cycle": 12.6b, line 25, sent pyruvic acid into the cycle)
                turned = self.stop_thing(st["names"][-2])
                at = next((found for name, found in st.get("by") or [] if name == st["names"][-2] and found), None)
                if turned and turned != what and at and at[0] in raw and studio_film.says(turned, studio_film._tokens(text)) \
                        and spoken(text, bare(re.sub(r"\s*\([^)]*\)", "", st["names"][-1]))) and not re.search(r"(?i)\b(nahi|bina)\b", text):
                    what, colour, raw = turned, COLOUR.get(turned, "gold"), raw[raw.index(at[0]):]
            if gate:
                for k, (name, found) in enumerate(st.get("by") or []):
                    if 0 < k < len(st["by"]) - 1 and "membrane" in norm(name) and not norm(name).endswith("tak"):
                        raw = [list(gate) if p in found else p for p in raw]
            if what == "H+":
                # H⁺ crosses a chain of proteins at one of them, it does not ride along the chain (job k7, L13: one H⁺
                # went over all four ETS proteins before it reached the intermembrane space)
                for name, found in st.get("by") or []:
                    if len(found) > 1:
                        prev = next((q for q in raw if q not in found), found[0])
                        keep = min(found, key=lambda q: math.hypot(q[0] - prev[0], q[1] - prev[1]))
                        raw = [q for q in raw if q not in found or q is keep or q == keep]
            if st["names"] and len(raw) >= 2:
                # a road that ends in a place the eyes found an area for ends inside it (job k7, L13)
                poly = area_of(world, re.sub(r"\s*\([^)]*\)\s*$", "", st["names"][-1]).strip())
                if poly:
                    raw = raw[:-1] + [into(poly, raw[-1])]
            pts = thin([[_clip(p[0], 1, 99), _clip(p[1], 1, 99)] for p in raw])
            if pushed_from and pts:
                if grain in ("drop", "bead"):
                    pts = thin([list(pushed_from)] + pts)
                else:
                    pts[0] = list(pushed_from)
            if len(pts) < 2 or all(p == pts[0] for p in pts):
                continue                                 # nowhere to go ("PS I → wapas PS I" on a map with nothing between)
            back = st["back"] or (len(pts) >= 3 and pts[0] == pts[-1])
            end = re.sub(r"(?i)\(soch mein\)|\bwapas\b", "", st["names"][-1]).strip() if st["names"] else ""
            end = re.sub(r"\s*\([^)]*\)\s*$", "", end) if back else end
            ms = max(1400.0, (0.45 if "yaad" in kaam else 0.8) * line_ms / max(1, len(stretches)))
            count = 2 if back and "sawaal" in kaam else 1
            if grain and grain not in ("drop", "bead"):
                count = 3 if re.search(r"\b(virl\w*|virale|thode|kuch)\b", dek) else 6
            to = end if end and not back and spoken(text, bare(end)) else ""
            if count == 1 and not to and ms < 0.6 * line_ms:
                # one trip lasts most of its line, so it goes once and is not read as several (film_check's repeat
                # notes: job cf5's two 1.4 s electrons in a 5.4 s line would each have run four times)
                ms = 0.62 * line_ms
            # one of a thing the picture already shows many of (its flow, its painted copy) goes big, so the eye finds
            # it (job cf5t's review: the crossing H⁺ as small as the flow's seven, a slow small H⁺ unseen, a kit Pᵢ
            # lost beside the painted one)
            flowing = actor((world.get("flow") or {}).get("what") or "")
            shown = {actor(x) or norm(x) for x in world.get("painted") or []}
            size = 1.8 if what == "e-" else (2 if count <= 2 and (what == flowing or what in shown) else 0)
            s["moves"].append({"what": what, "colour": colour, "label": "", "points": pts,
                               "count": count, "ms": round(ms), "loop": False,
                               "to": to, "by": "", "size": size})
            if len(pts) >= 4 and count == 1 and not back and not grain and "galatfahmi" not in kaam and \
                    "soch mein" not in norm(row.get("raasta")) and \
                    not any(x["id"] == f"raah{row.get('n')}" for x in s["sketch"]):
                # a journey through a chain of stops leaves its road drawn faintly behind it, so the whole route is
                # seen (Claude's demo v2 against job k14, L17: "electron ka safar" through PS II → ... → FNR)
                s["sketch"].append(sk(f"raah{row.get('n')}", "line", pts, "road",
                                      on_word(text, str(row.get("shabd") or "")) or ""))
            target = next((n for n in st["names"][1:-1] if actor(re.sub(r"(?i)\bwapas\b", "", n).strip())), "") if back else ""
            if target and self.find(world, target):
                t = self.find(world, target)[0]
                s["moves"].append({"what": actor(target), "colour": COLOUR.get(actor(target), "gold"),
                                   "label": target if spoken(text, target) else "", "points": [t, [t[0] + 0.5, t[1]]],
                                   "count": 1, "ms": round(min(8000.0, line_ms)), "loop": False, "to": "", "by": "", "size": 1.4})
        if what == "H+" and len(stretches) == 1 and len(stretches[0]["names"]) == 2 and not stretches[0]["back"] \
                and len(stretches[0]["points"]) >= 2 and self.INSIDE.search(stretches[0]["names"][-1]) and not s["reacts"]:
            # H⁺ let out straight into a space come in numbers and stay there (job k6, 11.6.3b L30: "paani ke tootne se
            # bane H⁺ seedhe lumen mein chhootte hain" showed one)
            st = stretches[0]
            self.gather(s, "H⁺", st["points"][-1], 3, source=st["points"][0], place=st["names"][-1])
        if what in ("water", "H2O", "drop") or grain:
            # what flows past a wheel the picture cuts turns it (Navin, 1 December: "kya turbine ghuma"; jobs cf5r's and
            # cf5s's reviews, L41)
            self.spin_wheels(s, world, [p for m in s["moves"] for p in m["points"]])
        light = next((c for c in row.get("cheezein") or [] if actor(c) == "light"), "")
        if light and actor(who) != "light" and re.search(rf"\b{re.escape(norm(light).split()[-1])}\b[^;,.]{{0,50}}?\b(pad|gir)\w*", dek):
            # "roshni pade": the light falls on what takes it, a short fall of its own; the electron runs the roads
            hit = []
            for st in stretches:
                for name, found in st.get("by") or []:
                    if LIGHT_TAKERS.search(name) and found and all(math.hypot(found[0][0] - h[0], found[0][1] - h[1]) > 8 for h in hit):
                        hit.append(found[0])
            for k, h in enumerate(hit[:2]):
                s["moves"].insert(first + k, {"what": "light", "colour": "gold", "label": "",
                                   "points": [[_clip(h[0] + 6, 1, 99), 2.0], [_clip(h[0], 1, 99), _clip(h[1] - 3, 1, 99)]],
                                   "count": 1, "ms": 1400, "loop": False, "to": "", "by": "", "size": 0})

    def came(self, world: dict, row: dict, point: list, what: str = "", makes=()) -> str:
        """Where a joining thing came from, in a few words, only when it is known (E4); "" when it is not.

        It is science on the screen, so it is never the nearest name of the picture: 12.6's films said "Fatty acid: Krebs'
        cycle se", "Pᵢ: fats se" and "CoA: tel ki boondein se", because those names stood nearest (23 December 2026; no
        check had caught it). Known are: what an earlier line of the film made it from ("Acetyl CoA: Fatty acid se"); the
        dissolved carriers and small ions every enzyme takes from the space around it (``POOL``), with that space's name
        when the world has one; CO₂ and O₂, from the air; and the one step of the heading's own model that makes it
        (``saancha``). The rest waits for the script's own why-how chain."""
        made = getattr(self, "made_from", {}).get(what)
        key = norm(what)
        if made and key not in POOL and made not in {self.shown_name(str(m)) for m in makes}:
            return f"{made} se"         # never "Fatty acid: Fat molecule se" where a fat is being made from it
        if self.model:
            from . import pehchaan, saancha
            gives = saancha.kahan_se(self.model, pehchaan.cid(what))
            if len(gives) == 1 and gives[0][1]:             # the model has one step that makes it ("UQH₂: Complex I se")
                return re.sub(r"\s*\([^)]*\)", "", saancha.naam(self.model, gives[0][1])).strip() + " se"
            came = str((self.model["cheezein"].get(pehchaan.cid(what)) or {}).get("aaya") or "")
            if not gives and re.search(r"\bse$", came) and len(came.split()) <= 6:      # "saans ki hawa se": short enough for the corner
                return came
        if key in GASES:
            return "hawa se"
        if key not in POOL:
            return ""
        places = [p for p in (self.duniya.get(norm(row.get("duniya"))) or {}).get("jagahen") or [] if not actor(p)]
        spaces = [(p, m.group(0)) for p in places for m in [SPACE.search(norm(p))] if m]
        if what in STROMA_SIDE:
            # ADP, Pᵢ and NADP⁺ join on the stroma side (the matrix in a mitochondrion); the lumen and the gap between
            # two membranes are where H⁺ gathers (job k13, L1: "lumen se" by ADP and Pᵢ, the only space the world named)
            spaces = [(p, w) for p, w in spaces if not re.search(r"\b(lumen|intermembrane|beech|andar)\b", norm(p))]
            chloroplast = re.search(r"\b(thylakoid|chloroplast|stroma|lumen|grana|ps ii?|photosystem|photosynthesis)\b",
                                    " ".join([norm(row.get("duniya"))] + [norm(p) for p in places]))
            if not spaces and chloroplast:
                return "stroma se"
        best, dist = "", 1e9
        for name, word in spaces:
            for p in self.find(world, name) or [[50, 50]]:
                d = math.hypot(p[0] - point[0], p[1] - point[1])
                if d < dist:
                    best, dist = word, d
        cell = any(str(d.get("scale")) == "koshika" for d in self.duniya.values())
        return f"{best} se" if best else "cell ke ghol se" if cell else "ghol se"

    def remember_made(self, s: dict) -> None:
        """What each thing of the film was made from, for the lines after (``came``): the line's own product and the
        thing it came out of."""
        self.made_from = dict(getattr(self, "made_from", {}))
        for r in s.get("reacts") or []:
            ins = [str(x.get("what")) for x in r.get("inputs") or []]
            source = {x for x in ins if norm(x) not in POOL | GASES}
            if len(source) != 1:
                continue                # two things went in and several came out: the form does not say which became which
            for o in r.get("outputs") or []:
                if str(o.get("what")) not in ins:
                    self.made_from[str(o["what"])] = self.shown_name(next(iter(source)))

    def shown_name(self, what: str) -> str:
        """A kit thing by the name this film's writer gives it ("PGAL" for G3P)."""
        return next((str(v.get("naam")) for v in self.vastu.values() if actor(v.get("naam")) == what), "") or \
            str((studio_film.KIT["molecules"].get(what) or {}).get("tag") or what)

    # a carrier taking electrons or a proton without anything made yet: "NADP⁺ ne 2 e⁻ liye", "NADP⁺ ko do electron
    # milein par NADPH na bane", "NADP⁺ electron lekar NADPH" (job b1, 11.6.3d, L2 and L6)
    _TAKEN = r"(?P<what>e-|electrons?|h\+|protons?)"
    _HOW_MANY = r"(?:(?P<n>\d+|ek|do|teen|chaar)\s*)?"
    TAKES = (re.compile(r"(?P<taker>[\w+]+)\s+ne\s+" + _HOW_MANY + _TAKEN + r"\s+(?:le\s+)?li(?:ye|ya|e)\b"),
             re.compile(r"(?P<taker>[\w+]+)\s+ko\s+" + _HOW_MANY + _TAKEN + r"\s+mil(?:e|ein|en|a|i|te)\b"),
             re.compile(r"(?P<taker>[\w+]+)\s+" + _HOW_MANY + _TAKEN + r"\s+le\s*kar\s+(?P<made>[\w+]+)"))
    COUNT_WORDS = {"ek": 1, "do": 2, "teen": 3, "chaar": 4}
    NOT_MADE = re.compile(r"\b(?:na|nahi|nahin)\s+ban(?:e|a|i|ta|te|ti)\b|\bban(?:e|a|i|ta|te|ti)\s+(?:na|nahi|nahin)\b")

    def taking(self, row: dict) -> dict:
        """What a line's badlaav, else its dekhna, says a carrier takes: {"taker", "what", "n", "made"} or {}."""
        for field in ("badlaav", "dekhna"):
            said = norm(row.get(field))
            for pattern in self.TAKES:
                m = pattern.search(said)
                if m and actor(m.group("taker")) and actor(re.sub(r"s$", "", m.group("what"))):
                    n = m.group("n") or ""
                    count = int(n) if n.isdigit() else self.COUNT_WORDS.get(n, 2 if "e" in m.group("what") else 1)
                    made = m.groupdict().get("made") or ""
                    return {"taker": m.group("taker"), "what": actor(re.sub(r"s$", "", m.group("what"))),
                            "n": max(1, min(4, count)), "made": actor(made) if made else ""}
        return {}

    def made_later(self, row: dict, made: str, inputs: int) -> bool:
        """Whether a later line of the same world makes the same thing from more than ``inputs`` things: then this line
        only takes, and the thing is made there (job b1's plan, line 2: "a product the film draws must agree with the
        lines after it"; NADPH from electrons alone on L2, then "sirf electron kaafi nahi" on L6, made on L9)."""
        n, here = int(row.get("n") or 0), norm(row.get("duniya"))
        for r in self.rows:
            if int(r.get("n") or 0) <= n or norm(r.get("duniya")) != here:
                continue
            for thing, ins in self.recipes(r):
                if actor(thing) == actor(made) and len(ins) > inputs:
                    return True
        return False

    def takes(self, s: dict, row: dict, world: dict, text: str) -> bool:
        """A carrier takes electrons (or a proton) and holds them: they travel to it and stay, timed on the line's word;
        nothing is made. A carrier already holding them is ringed, not given more; "na bane" leaves its empty place
        (a dashed ring beside it) for the lines that ask what fills it. True when the line was shown this way."""
        got = self.taking(row)
        if not got:
            return False
        if got["made"] and not self.made_later(row, got["made"], 2):
            return False                                   # "X electron lekar Y" where Y is made here: a meeting
        taker, what, n = got["taker"], got["what"], got["n"]
        at = (self.find(world, taker) or [None])[0]
        if not at:
            self.gaps.append(f"line {row.get('n')}: {taker} takes {what}, but the map does not place {taker}")
            return True
        home = [_clip(at[0]), _clip(at[1], 4, BAND_TOP - 4)]
        key = actor(taker)
        self.kept[key] = list(self.kept.get(key) or home)
        home = self.kept[key]
        holds = getattr(self, "holding", {})
        self.holding = holds
        word = on_word(text, taker) or on_word(text, what.replace("-", "")) or on_word(text, "electron") or \
            on_word(text, row.get("shabd") or "") or text.split(" ")[0]
        painted = {actor(x) or norm(x) for x in world.get("painted") or []}
        if key not in painted and key not in holds:
            # the carrier itself is on the picture before anything lands on it: a kit molecule the picture does not
            # paint comes up to its place and rests there (job b1's look, L2: two electrons stopped on empty stroma)
            s["moves"].append({"what": key, "colour": COLOUR.get(key, "gold"), "label": "",
                               "points": [[_clip(home[0] + 3), _clip(home[1] + 7, 4, BAND_TOP)], list(home)], "count": 1,
                               "ms": 1600, "loop": False, "to": "", "by": "", "size": 0, "stay": True})
        if holds.get(key, {}).get(what):
            s["sketch"].append(sk(f"chamak{row.get('n')}", "ring", [list(home), [_clip(home[0] + 4), home[1]]], "gold",
                                  word))
        else:
            start = (self.find(world, what) or [None])[0]
            flow = (world.get("flow") or {}).get("points") or []
            if what == "e-" and flow:
                start = flow[-1]                               # the electrons arrive along the world's own road
            start = start or [home[0] - 14, home[1] + 6]
            for k in range(n):
                end = [_clip(home[0] - 2.2 + 4.4 * k), _clip(home[1] - 3.5, 4, BAND_TOP)]
                s["moves"].append({"what": what, "colour": COLOUR.get(what, "gold"), "label": "",
                                   "points": [[_clip(start[0]), _clip(start[1])], end], "count": 1,
                                   "ms": round(max(1600.0, 0.5 * seconds(text) * 1000)), "loop": False, "to": "",
                                   "by": "", "size": 2.0, "stay": True})
            holds.setdefault(key, {})[what] = n
        if self.NOT_MADE.search(norm(row.get("dekhna")) + " " + norm(row.get("badlaav"))) or \
                re.search(r"\bkhaali\b", norm(row.get("dekhna"))):
            slot = [_clip(home[0] + 6), _clip(home[1] + 1, 4, BAND_TOP)]
            s["sketch"].append(dict(sk(f"slot{key}", "ring", [slot, [_clip(slot[0] + 2.6), slot[1]]], "chalk", word,
                                       hand=True), keep=True))
            self.slots = dict(getattr(self, "slots", {}), **{key: slot})
        return True

    def word_part(self, s: dict, text: str, word: str, part: str, quoted_too=()) -> bool:
        """A quoted part of a word the line says ('AN' of "Anaerobic", 'BIS' of "bisphosphate", 'r' of "ras"): that
        word as a card, split into the part and the rest, while it is said. False when no said word holds the part."""
        low = part.strip().lower()
        if not low or " " in low or low.isdigit():
            return False
        # the word this is a real piece of: its start ("DE" of "dehydrogenase"), its end, then a piece between hyphens; the
        # letters met by chance inside another word are no piece of it (12.2d's line 29 cut "DE" out of
        # "glyceraldehyde-3-phosphate" and wrote GLYCERALHYDE); a longer piece may stand anywhere
        if any(low == str(q).lower() for w in s["words"] if w.get("do") == "split" for q in w.get("parts") or []):
            return True                     # "RED" already opened "REDOX" into RED and OX: the second piece is on the screen
        said = [w for w in re.findall(r"[\w-]+", text) if low in w.lower() and len(w) > len(low)]
        others = {str(q).strip().lower() for q in quoted_too} - {low}
        fits = [lambda w: any(w.lower() in (low + q, q + low) for q in others),         # 'RED' and 'OX' quoted: "Redox"
                lambda w: any(p.startswith(low) for p in w.lower().split("-")), lambda w: any(p.endswith(low) for p in w.lower().split("-")),
                lambda w: len(low) >= 4 or len(w) <= 4]
        holder = next((w for ok in fits for w in said if ok(w)), None)
        if not holder:
            return False
        # "BIS" of "3-bisphosphoglycerate" opens "bisphosphoglycerate": cut out of the whole it left a wrong name behind
        holder = next((p for p in holder.split("-") if len(p) > len(low) and (p.lower().startswith(low) or p.lower().endswith(low))), holder)
        at = holder.lower().index(low)
        rest = (holder[:at] + holder[at + len(low):]).strip("-")
        parts = [holder[at:at + len(low)].upper(), rest.upper()] if at == 0 else [rest.upper(), holder[at:at + len(low)].upper()]
        whole = holder.upper()
        if not any(w.get("text") == whole for w in s["words"]):
            s["words"].append({"text": whole, "do": "show", "on": on_word(s["roman"], holder) or word, "x": 50, "y": 36,
                               "parts": [], "to": [], "colour": ""})
            s["words"].append({"text": whole, "do": "split", "on": on_word(s["roman"], holder) or word, "x": 50, "y": 36,
                               "parts": parts, "to": [], "colour": ""})
        return True

    # --- one molecule becoming another, atom by atom (bie/brain/molecule_badlaav.py; Navin, 24 December 2026, 08:05:
    # "Usko apni aankhon se samajh aaye ki kya badla, kya bacha, kaise badla aur alag molecules alag jagah kyun
    # pahunchte hain"). The films Navin passed showed a change on the molecule itself (water into its H, H and O; a
    # hydrogen's electron leaving and its proton staying); 12.6's films showed alanine going into a flash and pyruvic
    # acid coming out of it, and two amino acids on one line as one reaction of both (its planner's note, job w11c).

    def smiles_of(self, thing: str) -> str:
        """The structure of a kit thing: the kit's, else the vastu-kosh's; "" when it has none."""
        kit = studio_film.KIT["molecules"].get(thing) or {}
        if kit.get("smiles"):
            return str(kit["smiles"])
        return next((str(v.get("smiles")) for v in self.vastu.values()
                     if v.get("smiles") and actor(v.get("naam")) == thing), "")

    def said_name(self, row: dict, thing: str) -> str:
        """The name a learner reads for a kit thing on this line: the chhaya's own ("Pyruvic acid", not the kit's
        "pyruvate")."""
        return next((str(c) for c in row.get("cheezein") or [] if actor(c) == thing), "") or \
            next((str(v.get("naam")) for v in self.vastu.values() if actor(v.get("naam")) == thing), "") or \
            str((studio_film.KIT["molecules"].get(thing) or {}).get("tag") or thing)

    def changed_pairs(self, before: list, after: list) -> list:
        """[(a, b), ...] when each thing before becomes one thing after with its skeleton kept (``molecule_badlaav.saath``),
        one of each: alanine → pyruvic acid; glutamic acid and aspartic acid → α-ketoglutaric acid and oxaloacetic acid,
        paired by what each keeps. [] for anything else (a split, a meeting, NADP⁺ taking a hydrogen)."""
        from . import molecule_badlaav
        if not before or len(before) != len(after) or len(before) > 2 or \
                any(molecule_count(k) != 1 for _, k in list(before) + list(after)):
            return []
        left, out = [t for t, _ in after], []
        for thing, _ in before:
            sa = self.smiles_of(thing)
            scored = [(molecule_badlaav.milan(sa, self.smiles_of(u))["share"], u) for u in left
                      if sa and self.smiles_of(u)] if sa else []
            if not scored:
                return []
            best = max(scored)[1]
            if not molecule_badlaav.saath(sa, self.smiles_of(best)):
                return []
            out.append((thing, best))
            left.remove(best)
        if len(out) == 2:
            # a group handed from one to the other (ATP's phosphate to glucose) is one transfer, not two changes side
            # by side: until the player carries the group across, such a line keeps its meeting
            heavy = lambda names: {n for n in names if n not in ("H", "H₂")}
            m1, m2 = (molecule_badlaav.milan(self.smiles_of(a), self.smiles_of(b)) for a, b in out)
            if heavy(m1["gone_names"]) & heavy(m2["came_names"]) or heavy(m2["gone_names"]) & heavy(m1["came_names"]):
                return []
        return out

    def badle_of(self, row: dict, a: str, b: str, at: list, size: float, zor: str, to=None, named: bool = True) -> dict:
        from . import molecule_badlaav
        j = molecule_badlaav.jodi(self.smiles_of(a), self.smiles_of(b))
        return {"a": {"what": a, "tag": self.said_name(row, a), "parts": j["a"]["parts"]},
                "b": {"what": b, "tag": self.said_name(row, b) if named else "", "parts": j["b"]["parts"]},
                "gone": j["gone"], "came": j["came"], "carbons": j["carbons"] if len(j["carbons"]) <= 6 else [],
                "at": [round(at[0], 1), round(at[1], 1)], "size": size, "zor": zor,
                **({"to": [round(to[0], 1), round(to[1], 1)]} if to else {})}

    def ends_of(self, world: dict, row: dict) -> tuple:
        """The first place and the last place the line's raasta names in this world, as points, or (None, None)."""
        stretch = re.split(r"[;|]", str(row.get("raasta") or ""))[0]
        names = [x.strip() for x in re.split(r"→|->", stretch) if x.strip()]
        if len(names) < 2:
            return None, None
        first, last = self.find_loose(world, names[0]), self.find_loose(world, names[-1])
        return (first[0] if first else None), (last[0] if last else None)

    def atom_by_atom(self, s: dict, row: dict, world: dict, text: str) -> bool:
        """The line's change drawn on the molecule's own atoms: what the hisaab changes one into one (``badle``), two
        molecules a "tulna" line sets side by side (``milao``), and an amino group a line takes off an amino acid. The
        world steps back behind them (``manch``), as the passed films went close to the place a change happens."""
        from . import molecule_badlaav
        kriya, shape = str(row.get("kriya") or ""), str(row.get("shape") or "")
        if kriya in HISAAB_KRIYA and row.get("hisaab"):
            before, after = self.hisaab_sides(row)
            pairs = self.changed_pairs(before, after)
            if pairs:
                start, end = self.ends_of(world, row)
                if len(pairs) == 1:
                    here = [_clip(start[0], 26, 74), _clip(start[1], 24, 56)] if start and end else [50.0, 42.0]
                    s["badle"] = [self.badle_of(row, *pairs[0], here, 3.0 if end else 4.2, "bacha", to=end)]
                else:
                    s["badle"] = [self.badle_of(row, a, b, [27.0 + 46.0 * k, 42.0], 3.0, "bacha")
                                  for k, (a, b) in enumerate(pairs)]
                return True
        things = [actor(c) for c in row.get("cheezein") or [] if actor(c) and self.smiles_of(actor(c))]
        if shape == "tulna" and len(things) >= 2:
            for i, a in enumerate(things):
                b = next((u for u in things[i + 1:] if molecule_badlaav.saath(self.smiles_of(a), self.smiles_of(u))), "")
                if b:
                    j = self.badle_of(row, a, b, [28.0, 42.0], 3.4, "milao")
                    s["milao"] = [dict(j, at=[28.0, 42.0], at_b=[72.0, 42.0])]
                    return True
        group = any(re.search(r"(?i)amino group|\bNH₂\b|\bNH2\b", str(c)) for c in row.get("cheezein") or [])
        off = re.search(r"(?i)utar|chhod|hata|nikal", " ".join(str(row.get(f) or "") for f in ("badlaav", "kriya", "dekhna")))
        if group and off and not row.get("hisaab"):
            for a in things:
                gone_to = molecule_badlaav.bina_amino(self.smiles_of(a))
                b = next((u for u in studio_film.KIT["molecules"] if self.smiles_of(u)
                          and molecule_badlaav.pehchaan_ek(self.smiles_of(u), gone_to)), "") if gone_to else ""
                if b:
                    # the line names the amino group going, not what is left: what comes is drawn, its name is not
                    s["badle"] = [self.badle_of(row, a, b, [50.0, 42.0], 4.2, "gaya", named=named_in(b, text))]
                    return True
        return False

    def badle_alone(self, s: dict) -> None:
        """A line that shows a change atom by atom shows nothing else of the same molecules (the flash and the
        float the old way left beside it), and the world steps back behind it."""
        shown = [x for x in (s.get("badle") or []) + (s.get("milao") or [])]
        if not shown:
            return
        mine = {x[k]["what"] for x in shown for k in ("a", "b")}
        s["reacts"] = [r for r in s["reacts"] if not ({i.get("what") for i in r.get("inputs") or []} |
                                                      {o.get("what") for o in r.get("outputs") or []}) & mine]
        s["moves"] = [m for m in s["moves"] if m.get("what") not in mine]
        dropped = {x.get("id") for x in s["sketch"] if x.get("kind") in ("ring", "sparkle", "lens")}
        self.sketches_dropped = getattr(self, "sketches_dropped", set()) | dropped
        s["sketch"] = [x for x in s["sketch"] if x.get("kind") not in ("ring", "sparkle", "lens")]
        # the world steps back, unless the new molecule goes somewhere on it (its station must be seen)
        s["manch"] = not any(b.get("to") for b in shown)
        # what leaves goes to the side the line's big words are not on (12.6c line 20: the NH₂ flew into DEAMINATION)
        xs = [float(w["x"]) for w in s.get("words") or [] if w.get("do") != "gone" and isinstance(w.get("x"), (int, float))]
        if xs:
            for b in s.get("badle") or []:
                b["side"] = "right" if sum(xs) / len(xs) < 50 else "left"

    def hisaab_sides(self, row: dict) -> tuple:
        """The line's hisaab as ([(kit thing, count), ...] before, [...] after), only the things BIE can draw; ((), ())
        when it has none."""
        from . import molecule_hisaab
        h = (molecule_hisaab.changes(row) or [None])[0]    # a line with two changes shows its first
        if not isinstance(h, dict):
            return (), ()
        sides = []
        for side in ("pehle", "baad"):
            got = []
            for name, count in molecule_hisaab.counts(h.get(side)).items():
                thing = actor(name)
                if thing and thing not in [t for t, _ in got]:
                    got.append((thing, count))
            sides.append(got)
        return tuple(sides)

    def carbon(self, side: list):
        """The carbon atoms a side of a hisaab holds, or None when one of its things has no structure or no number."""
        from . import molecule_hisaab
        total = 0
        for what, count in side:
            n = molecule_hisaab.number(count)
            smiles = next((v.get("smiles") for v in self.vastu.values() if v.get("smiles") and actor(v.get("naam")) == what), "") \
                or (studio_film.KIT["molecules"].get(what) or {}).get("smiles")
            if not n or not smiles:
                if norm(what) in ("h+", "e-", "h", "o"):
                    continue
                return None
            total += n * molecule_hisaab.carbon(smiles)
        return total

    def by_hisaab(self, s: dict, row: dict, world: dict, text: str) -> bool:
        """judna, tootna or roop badalna from the chhaya's hisaab, for any molecule of any chapter (21 December 2026):
        one thing breaking into its parts is a split (``splitting``); things joining into one is a meeting
        (``meeting``), as many of each as the hisaab counts; anything else is one react from what was to what is. A
        thing the hisaab names that BIE cannot draw (no smiles) is left out; with nothing drawable on a side, the line
        goes the old way (its badlaav read by the tables), and a gap says why if that fails too."""
        before, after = self.hisaab_sides(row)
        # dikhaya = bola: what the hisaab counts but the line does not say (the ATP and ADP of "glucose par phosphate
        # laga") stays off the screen, so long as each side keeps something (12.2's films, 22 December 2026: 49
        # "takes part in the meeting but the line does not name it")
        said = lambda side: [(t, k) for t, k in side if named_in(t, text)] or side
        whole_before, whole_after = before, after
        before, after = said(before), said(after)
        if self.carbon(whole_before) == self.carbon(whole_after) and self.carbon(before) != self.carbon(after):
            # leaving out one side's thing broke the sum: 12.6d's first line showed one fat turning into three glucoses,
            # because its unsaid starch was left out and the glucose it gave was not
            before, after = whole_before, whole_after
        if not before or not after:
            if row.get("hisaab"):
                self.gaps.append(f"line {row.get('n')}: hisaab names nothing BIE can draw on one side "
                                 f"({row.get('hisaab')!r}); a molecule there needs its smiles in the vastu-kosh")
            return False
        before, after = self.least(before, after)
        kriya = str(row.get("kriya") or "")
        fits = lambda side, most: sum(shown(t, k) for t, k in side) <= most and all(shown(t, k) == molecule_count(k) for t, k in side)
        if len(before) == 1 and molecule_count(before[0][1]) == 1 and (kriya == "tootna" or len(after) > 1) and fits(after, 5):
            whole = before[0][0]
            names = [c for c in row.get("cheezein") or [] if actor(c) == whole]
            self.splitting(s, row, world, whole, names[0] if names else whole, [(t, shown(t, k)) for t, k in after])
            return True
        if len(after) == 1 and molecule_count(after[0][1]) == 1 and fits(before, 4 if len(before) <= 2 else 3):
            made = after[0][0]
            name = next((c for c in row.get("cheezein") or [] if actor(c) == made), made)
            self.meeting(s, row, world, name, [t for t, k in before for _ in range(shown(t, k))], quiet=False)
            return bool(s["reacts"])
        self.reaction(s, row, world, before, after)
        return True

    @staticmethod
    def least(before: list, after: list) -> tuple:
        """The two sides in their smallest whole numbers, both divided alike: 2 PGAL + 2 NAD⁺ → 2 BPGA + 2 NADH is shown
        as one of each. 12.2f showed one PGAL turning into two BPGA, and one ADP into two ATP, when only one side was cut
        to fit the screen (23 December 2026)."""
        numbers = [molecule_count(k) for _, k in before + after]
        by = math.gcd(*numbers) if all(numbers) else 1
        if by <= 1:
            return before, after
        return [(t, molecule_count(k) // by) for t, k in before], [(t, molecule_count(k) // by) for t, k in after]

    def reaction(self, s: dict, row: dict, world: dict, before: list, after: list) -> None:
        """What was, to what is, with the true count of each thing on both sides: every kind of the hisaab (at most three
        a side, the line's own named ones first), drawn as many times as there is room, else once with its number on its
        name ("8 × Acetyl CoA"), never fewer as if that were all."""
        text = self.text(row)
        pick = lambda side: sorted(side, key=lambda x: not named_in(x[0], text))[:3] if len(side) > 3 else side
        before, after = pick(before), pick(after)
        while len(before) + len(after) > studio_film.MAX_KINDS:       # a small carrier the line does not say goes first
            extra = next(((side, x) for side in (after, before) for x in side
                          if len(side) > 1 and norm(x[0]) in POOL and not named_in(x[0], text)), None)
            if not extra:
                break
            extra[0].remove(extra[1])
        aloud = {bole_ginti.number(w) for w in re.findall(r"\w+", text)}
        tag = lambda n: n if n <= 12 or n in aloud else "kai"         # "69 × CO₂" is a sum no one said

        def copies(side: list, room: int) -> list:
            free, out = room - len(side), []
            for t, k in sorted(side, key=lambda x: molecule_count(x[1]) or 3):
                n = molecule_count(k)
                want = shown(t, k)
                if (n and want < n) or want - 1 > free:
                    out.append((t, 1, tag(n) if n > 1 else 0))
                else:
                    free -= want - 1
                    out.append((t, want, 0))
            order = [t for t, _ in side]
            return sorted(out, key=lambda x: order.index(x[0]))
        ins_, outs_ = copies(before, 4 if len(before) <= 2 else 3), copies(after, 5)
        names = [c for c in row.get("cheezein") or [] if actor(c) == ins_[0][0]]
        painted = {actor(x) for x in world.get("painted") or []} - {""}
        here = next((self.find(world, x)[0] for x in names if self.find(world, x)), None)
        at = [50.0, 46.0] if here is None or ins_[0][0] in painted else [_clip(here[0], 36, 64), _clip(here[1], 24, 58)]
        flat_in = [(t, n) for t, k, n in ins_ for _ in range(k)]
        flat_out = [(t, n) for t, k, n in outs_ for _ in range(k)]
        makes = [t for t, _ in flat_out]

        def column(k: int, many: int, side: int) -> list:       # a side's things in one column, two when more than three
            cols = 1 if many <= 3 else 2
            rows, c, r = (many + cols - 1) // cols, k % cols, k // cols
            return [_clip(at[0] + side * (19 + 15 * c), 10, 90), _clip(at[1] + (r - (rows - 1) / 2) * 17, 9, 74)]
        ins, outs = [], []
        for k, (t, n) in enumerate(flat_in):
            from_at = column(k, len(flat_in), -1)
            ins.append({"what": t, "from": from_at, "came": self.came(world, row, from_at, t, makes=makes) if len(flat_in) > 1 else "",
                        "road": [], **({"n": n} if n else {})})
        for k, (t, n) in enumerate(flat_out):
            outs.append({"what": t, "to": column(k, len(flat_out), 1), **({"n": n} if n else {})})
        # "split": the first thing is the line's own, standing on the picture, not one that comes to join (E4)
        s["reacts"].append({"inputs": ins, "at": at, "outputs": outs, "label": "", "ms": 3800, "loop": False, "leave": 2.5,
                            "size": 1.8, "split": True})

    def splitting(self, s: dict, row: dict, world: dict, whole: str, said: str, parts: list, extra=()) -> None:
        """One split, the meeting turned round (``meeting``): the whole comes in where it is (with what joins it to
        split, ``extra``: the CoA that takes each piece), a flash, and its parts come out and go apart, as many as the
        hisaab counts (``shown``), at most five, in two columns with room for their tags, so long chains never lie on
        each other (12.6b's look: rows 9 apart put a glycerol's tag on a fatty acid). A whole the
        picture paints splits in clear space below it, never off its painted copy (job cf5s; 12.6b's look of 21
        December 2026: a kit fat over the painted fat's rows read as two fats in one)."""
        names = [said] + [c for c in row.get("cheezein") or [] if actor(c) == whole]
        here = next((self.find(world, x)[0] for x in names if self.find(world, x)), None)
        painted = {norm(x) for x in world.get("painted") or []}
        if here is None or any(norm(x) in painted or actor(x) in {actor(p) for p in painted} for x in names):
            here = [50, 60]
        at = [_clip(here[0], 30, 70), _clip(here[1], 20, 62)]
        flat = [thing for thing, k in parts for _ in range(k)][:5]
        cols = 1 if len(flat) == 1 else 2
        rows = (len(flat) + cols - 1) // cols
        outs = []
        for j, thing in enumerate(flat):
            col, row_ = j % cols, j // cols
            to = [at[0] + (col - (cols - 1) / 2) * 30, at[1] + 4 + (row_ - (rows - 1) / 2) * 13]
            outs.append({"what": thing, "to": [_clip(to[0], 12, 88), _clip(to[1], 6, 76)]})
        ins = [{"what": whole, "from": at, "came": "", "road": []}]
        for k, thing in enumerate(extra):            # what joins the whole to split it comes from the side
            side = [_clip(at[0] + (-22 if k % 2 == 0 else 22)), _clip(at[1] - 14)]
            ins.append({"what": thing, "from": side, "came": self.came(world, row, side, thing, makes=flat), "road": []})
        ins[0]["came"] = self.came(world, row, at, whole, makes=flat) if ins[1:] else ""
        # the parts go after the line, so the next line's split does not land on them; drawn large, since the split is
        # the line's whole point
        s["reacts"].append({"inputs": ins, "at": at, "outputs": outs, "label": "", "ms": 3600, "loop": False,
                            "leave": 2.5, "size": 1.8, "split": True})

    def joining(self, s: dict, row: dict, world: dict, text: str, quiet: bool = False) -> None:
        """judna: the things the badlaav names join into what it makes, one meeting for each thing made; a carrier that
        only takes (``takes``) holds what it took."""
        if self.takes(s, row, world, text):
            return
        got = self.recipes(row)
        if not got:
            if not quiet:
                self.gaps.append(f"line {row.get('n')}: judna, but its badlaav names nothing made ({row.get('badlaav')!r})")
            return
        chained = len(got) == 2 and any(actor(i) == actor(got[0][0]) for i in got[1][1])
        if len(got) > 1 and not chained:
            # two things made in one line ("pehle ATP bane, phir NADP⁺ judkar NADPH bane"): one meeting at a time, so
            # the earlier ones come up where they are made and the last is the line's meeting
            for made, _ in got[:-1]:
                self.appears(s, row, world, made)
            got = got[-1:]
        said, dek = norm(row.get("badlaav")), norm(row.get("dekhna"))
        for made, inputs in got:
            # what a product is always made of (MADE_OF) meets only when the line names it; else what the dekhna says
            # joins it does ("NADPH bana" with "FNR par H⁺ NADPH mein jude": H⁺; job b1, L16 met an NADP⁺ the line never
            # names, against BIE's rule that every molecule is named as it meets)
            kept = [i for i in inputs if norm(i) in said or spoken(text, i) or actor(i) in self.kept]
            if len(kept) < len(inputs):
                joiners = [c for c in row.get("cheezein") or [] if actor(c) and actor(c) != actor(made) and c not in kept
                           and spoken(text, c) and re.search(re.escape(norm(c)) + r"\s+(?:[\w+]+\s+){0,2}(?:mein\s+)?jud", dek)]
                if joiners:
                    inputs = kept + joiners
            self.meeting(s, row, world, made, inputs, quiet)

    def site(self, row: dict, world: dict, made: str) -> list:
        """Where a thing is made, kept above the subtitle with room for its tag (job cf5r's review: ATP made at y 72-78
        put its tag under the subtitle)."""
        at = self._site(row, world, made)
        return [at[0], min(float(at[1]), 72.0)] if at else at

    def _site(self, row: dict, world: dict, made: str) -> list:
        """Where a thing is made: ATP at CF₁'s head (or ATP synthase), else the raasta's start, else the thing's own
        place, else among the line's things."""
        here = norm(row.get("duniya"))
        if made in ("ATP",) and any(norm(r.get("duniya")) == here and "atp synthase" in norm(c)
                                    for r in self.rows for c in r.get("cheezein") or []):
            self.need("names", "CF₁ ka sir")          # where ATP synthase makes ATP: its head, in the stroma
        for k in ("CF₁ ka sir", "ATP synthase"):
            if made in ("ATP",) and find(world, k):
                return find(world, k)[0]
        stops = [st for st in self.route(world, row.get("raasta") or "") if st["points"]]
        if len(stops) > 1:
            # two roads ("stroma → PQ; stroma → FNR") and the dekhna says where it is made ("FNR par H⁺ NADPH mein
            # jude"): the road that ends there (job b2, L16: NADPH was made at PQ and flew along the chain to FNR)
            dek = norm(row.get("dekhna"))
            for clause in re.split(r"[;,]|\baur\b", dek):
                at_ = re.search(r"([\w⁺₁₀ ]{2,30}?)\s+par\b", clause)
                if not at_ or not re.search(r"\bjud|\bban", clause):
                    continue
                said = at_.group(1).split()
                for st in stops:
                    end = norm((st.get("names") or [""])[-1])
                    if end and any(" ".join(said[-k:]) == end for k in range(1, len(said) + 1)):
                        stops = [st] + [x for x in stops if x is not st]
                        break
                break
        names = stops[0].get("names") or [] if stops else []
        if len(names) >= 2 and len(stops[0]["points"]) >= 2 and not AREA.search(norm(names[-1])) and \
                AREA.search(norm(names[0])):
            # "stroma → FNR" with "NADP⁺ + 2e⁻ + H⁺ judkar NADPH" (job b1, L9): what the road brings from a space
            # joins at the enzyme it ends on, not in the space it left
            return stops[0]["points"][-1]
        if stops:
            return stops[0]["points"][0]
        return (self.find(world, made) or [None])[0] or \
            centre([p for c in row.get("cheezein") or [] for p in self.find(world, c)])

    def appears(self, s: dict, row: dict, world: dict, made: str) -> None:
        """A thing made in passing comes up where it is made, rising a little, once: one flow, not a second meeting."""
        at = (self.find(world, made) or [self.site(row, world, made)])[0]
        at = [at[0], min(float(at[1]), 72.0)]
        s["moves"].append({"what": actor(made), "colour": COLOUR.get(actor(made), "gold"), "label": "",
                           "points": [[_clip(at[0]), _clip(at[1] + 6)], [_clip(at[0]), _clip(at[1])]], "count": 1,
                           "ms": round(max(1600.0, 0.62 * seconds(self.text(row)) * 1000)), "loop": False, "to": "",
                           "by": "", "size": 0})

    def meeting(self, s: dict, row: dict, world: dict, made: str, inputs: list, quiet: bool) -> None:
        """One meeting: the inputs come from where they are (or near the site) and make the product at its site."""
        site = self.site(row, world, made)
        ins = []
        painted = {norm(x) for x in world.get("painted") or []}
        clear = [p for p in (world.get("clear") or []) if isinstance(p, list) and len(p) == 2]
        holding = getattr(self, "holding", {})
        held_by = {w for k_, h in holding.items() if actor(k_) in {actor(i) for i in inputs} for w in h}
        brought = {m["what"] for m in s["moves"] if not m.get("loop") and m.get("points")
                   and math.hypot(m["points"][-1][0] - site[0], m["points"][-1][1] - site[1]) < 6}
        for k, name in enumerate(inputs):
            if actor(name) in held_by or (actor(name) in brought and actor(name) not in self.kept):
                continue                # held by a carrier that comes in, or brought by this line's own road
            if actor(name) in self.kept and actor(name) in holding:
                # a carrier resting where an earlier line left it, with what it took (``takes``): it comes in itself
                was = self.kept.pop(actor(name))
                ins.append({"what": actor(name), "from": [_clip(was[0]), _clip(was[1])], "came": "",
                            "road": [], "held": True, "holds": sorted(holding.get(actor(name)) or {})})
                continue
            if norm(name) in painted or actor(name) in {actor(x) for x in painted}:
                # the picture paints it: it flies in from empty space, never off its painted copy, which would stay
                # behind as a second one (job cf5s's review: kit ADP over the painted ADP, two Pᵢ beside the painted one)
                from_at = clear[k % len(clear)] if clear else [site[0] - 14 + 14 * k, max(6.0, site[1] - 24)]
            else:
                from_at = (self.find(world, name) or [[site[0] - 12 + 6 * k, site[1] - 10]])[0]
            from_at = [_clip(from_at[0]), _clip(from_at[1])]
            ins.append({"what": actor(name), "from": from_at, "came": self.came(world, row, from_at, actor(name), makes=[actor(made)]),
                        "road": []})
        if not ins:
            # only what this line's own road brings joins ("stroma → FNR" and "FNR par H⁺ NADPH mein jude"): the trip
            # becomes the meeting's input, so the thing that arrives is the one used up (job b2, L16)
            for m in [m for m in s["moves"] if not m.get("loop") and m.get("points") and len(m["points"]) >= 2
                      and m["what"] in {actor(i) for i in inputs}
                      and math.hypot(m["points"][-1][0] - site[0], m["points"][-1][1] - site[1]) < 6][:2]:
                s["moves"].remove(m)
                ins.append({"what": m["what"], "from": [_clip(m["points"][0][0]), _clip(m["points"][0][1])], "came": "",
                            "road": []})
        if not ins:
            if not quiet:
                self.gaps.append(f"line {row.get('n')}: judna into {made!r}, but nothing it is made from is a kit thing")
            return
        out_to = (self.find(world, made) or [[site[0] + 10, site[1] - 12]])[0]
        text = self.text(row)
        # a meeting is timed by its product's word; a line that never says it starts the meeting at once, so it goes
        # slowly and the product comes late in the line (job cf5r's review, line 18)
        ms = 3200 if spoken(text, made) else round(min(8000.0, max(3200.0, 0.7 * seconds(text) * 1000)))
        leave = 0.5 if "yaad" in self.kaam(row) else 2.0
        if self.named_later(row, made):
            leave = 0           # it stays for the lines that point at it (job cf5t's review: L5 and L6 had no ATP to point at)
        self.made_at = dict(getattr(self, "made_at", {}), **{actor(made): [_clip(out_to[0]), _clip(out_to[1], 4, 78)]})
        s["reacts"].append({"inputs": ins, "at": [_clip(site[0]), _clip(site[1])],
                            "outputs": [{"what": actor(made), "to": [_clip(out_to[0]), _clip(out_to[1], 4, 78)]}],
                            "label": "", "ms": ms, "loop": False, "leave": leave, "size": 0})

    def named_later(self, row: dict, thing: str) -> bool:
        """Whether the next lines of the same world name a thing this line makes, before any of them makes it again."""
        n, here = int(row.get("n") or 0), norm(row.get("duniya"))
        for r in self.rows:
            if int(r.get("n") or 0) <= n:
                continue
            if norm(r.get("duniya")) != here:
                return False
            if any(actor(m) == actor(thing) for m, _ in self.recipes(r)):
                return False
            if any(actor(c) == actor(thing) or norm(c) == norm(thing) for c in r.get("cheezein") or []):
                return True
        return False

    def persons(self) -> set:
        """The chhaya's people: a head that turns or a mouth that speaks, or a word for people (never pinned on a photo,
        never under a word)."""
        return {k for k, v in self.vastu.items() if re.search(r"\b(sir|bol)", norm(v.get("hilte_hisse"))) or re.search(
            r"\b(insaan|vaigyanik|aadmi|aurat|ladk\w*|log|scientist|bachch\w*)", norm(v.get("asli_shakal")) + " " +
            norm(v.get("asli_naap")))}

    def recipes(self, row: dict) -> list:
        """What a badlaav says is made, and from what, clause by clause: "ADP aur Pᵢ judkar ATP", "NADP⁺ se NADPH bana",
        and a product named alone ("sirf ATP bana") from what it is always made of (MADE_OF). Nothing is guessed from the
        line's other things (job cf5's notes: "ATP + NADP⁺ → NADPH", "e⁻ → ATP", "H⁺ → ATP")."""
        out = []
        for clause in re.split(r"[,;]", str(row.get("badlaav") or "")):
            m = self.RECIPE.search(clause.strip())
            if m and actor(m.group("made")):
                inputs = [x.strip() for x in (m.group("a"), m.group("b")) if x and actor(x.strip())]
                if not inputs:
                    # "NADP⁺ + 2e⁻ + H⁺ judkar NADPH" (job b1, L9): each named thing, a count before it read off
                    parts = [re.sub(r"^\d+\s*", "", x.strip()) for side in (m.group("a"), m.group("b")) if side
                             for x in re.split(r"\s*(?:\+|,|\baur\b)\s*", side)]
                    inputs = [x for x in parts if x and actor(x)]
                out.append((m.group("made"), inputs or list(MADE_OF.get(actor(m.group("made")), ()))))
                continue
            alone = re.search(r"([\w⁺₁₀ᵢ+-]+)\s+ban(?:a|e|i|ta|te|ti)\b", clause)
            if alone and actor(alone.group(1)) in MADE_OF and not re.search(r"(?i)\bnahi\b", clause):
                out.append((alone.group(1), list(MADE_OF[actor(alone.group(1))])))
        return out

    def recipe(self, row: dict) -> tuple:
        """The first of ``recipes`` (what is made, and from what), or ("", [])."""
        got = self.recipes(row)
        return got[0] if got else ("", [])

    def breaking(self, s: dict, row: dict, world: dict, text: str, word: str, quiet: bool = False) -> None:
        """tootna: a wrong idea drawn earlier breaks on its word (kaam galatfahmi); a thought said in the line itself is
        drawn and broken there ("unhone kaha ki ... hai hi nahi"); water splits into its parts."""
        n = row.get("n")
        if self.SPLIT_FLY.search(str(row.get("dekhna") or "")) or self.SPLIT.search(str(row.get("dekhna") or "")) or \
                re.search(r"\bshabd\b[^;]*\btukd", norm(row.get("badlaav"))):
            return              # a word breaks into its parts (``word_life``), not a molecule (job b1, L31)
        thought = self.thoughts.pop(norm(row.get("duniya")), None)
        if thought:
            s["unsketch"] += [{"id": t, "how": "shatter", "on": word} for t in thought]
            return
        if self.SPLIT.search(str(row.get("dekhna") or "")):
            return                                           # a word that breaks in two: word_life() splits it
        dek = norm(row.get("dekhna"))
        broken = re.match(r"\s*(.+?)\s+toot", norm(row.get("badlaav")))
        ghost = self.find(world, broken.group(1)) if broken else []
        if ghost and "khayal" in norm(broken.group(1)):        # an imagined thing drawn faint where it is looked for
            sid = f"khayal{n}"
            s["sketch"] += [sk(sid, "blob", ghost[:1], "thought", word),
                            sk(sid + "b", "blob", [[ghost[0][0] + 1.5, ghost[0][1] - 1]], "thought", word)]
            s["unsketch"] += [{"id": sid, "how": "shatter", "on": word}, {"id": sid + "b", "how": "shatter", "on": word}]
            return
        came_out = re.search(r"toot\w*,?\s+(.+?)\s+nikl", norm(row.get("badlaav")))
        if came_out and actor(came_out.group(1)) and re.search(r"\bpaani\b", norm(row.get("badlaav"))):
            # "paani toota, electron nikla": in a recall the water gives its electron (the golden's line 2)
            at = (self.find(world, "paani") or [[24, 80]])[0]
            site = (self.find(world, "PS II") or [at])[0]
            s["reacts"].append({"inputs": [{"what": "H2O", "from": [_clip(at[0]), _clip(at[1])], "came": "", "road": []}],
                                "at": [_clip(site[0]), _clip((at[1] + site[1]) / 2)],
                                "outputs": [{"what": actor(came_out.group(1)), "to": [_clip(site[0]), _clip(site[1])]}],
                                "label": "", "ms": 2400, "loop": False, "leave": 0.5, "size": 1.8})
            return
        if "paani toot" in dek or "paani toot" in norm(row.get("badlaav")) or "h2o" in dek:
            at = (self.find(world, "paani") or [[34, 80]])[0]
            h = (self.find(world, "hydrogen atom") or [[at[0] - 4, at[1] - 20]])[0]
            close = str((self.duniya.get(norm(row.get("duniya"))) or {}).get("scale")) == "kan"
            size, leave = (2.2, 0) if close else (0, 0.5 if "yaad" in self.kaam(row) else 0)
            if not close and not leave and not any(self.named_later(row, x) for x in ("H", "O", "O₂", "oxygen")):
                leave = 1.5          # its parts go when no next line speaks of them (job k7: L23's O and H stood to L26)
            mirror = [_clip(2 * at[0] - h[0] + 8), _clip(h[1])]
            meet, o_to = [_clip(at[0] + 4), _clip((at[1] + h[1]) / 2 - 10)], [_clip(at[0] + 4), _clip((at[1] + h[1]) / 2 + 2)]
            space = self.area_at(world, at)
            if space and (self.INSIDE.search(norm(row.get("dekhna")) + " " + norm(self.text(row))) or not in_poly(space, h)):
                # water that splits inside a space splits there and its parts stay there (job k7, L23: "paani ka tootna,
                # jo thaili ke andar hota hai" split above PS II on the stroma side, its H flying to the H atom's place
                # of another line, while L28 split it in the lumen)
                meet = into(space, [at[0] + 3, at[1] - 2])
                spots = spots_in(space, 3, near=meet, reach=10)
                if len(spots) == 3:
                    spots.sort(key=lambda q: q[0])
                    h, mirror, o_to = spots[0], spots[2], spots[1]
                else:
                    h, mirror, o_to = [_clip(meet[0] - 5), meet[1]], [_clip(meet[0] + 5), meet[1]], [meet[0], _clip(meet[1] + 2)]
            s["reacts"].append({"inputs": [{"what": "H2O", "from": [_clip(at[0]), _clip(at[1])], "came": "", "road": []}],
                                "at": meet,
                                "outputs": [{"what": "H", "to": [_clip(h[0]), _clip(h[1])]}, {"what": "H", "to": mirror},
                                            {"what": "O", "to": o_to}],
                                "label": "", "ms": 3000, "loop": False, "leave": leave, "size": size})
            if re.search(r"electron nikl", norm(row.get("badlaav"))) and re.search(r"proton bach", norm(row.get("badlaav"))):
                # one H then loses its electron and the proton stays: the H⁺ the next line names
                plus = (self.find(world, "H⁺") or [[h[0] - 2, h[1] + 7]])[0]
                s["reacts"].append({"inputs": [{"what": "H", "from": [_clip(h[0]), _clip(h[1])], "came": "", "road": []}],
                                    "at": [_clip(h[0]), _clip(h[1])],
                                    "outputs": [{"what": "e-", "to": [_clip(h[0] + 5), _clip(h[1] - 24)]},
                                                {"what": "H+", "to": [_clip(plus[0]), _clip(plus[1])]}],
                                    "label": "", "ms": 2600, "loop": False, "leave": 0, "size": size or 1.8})
            return
        if "soch" in dek or "khayal" in dek or "galatfahmi" in self.kaam(row):
            people = self.people(world) or [{"face": [50, 30]}]
            face = people[0]["face"]
            sid = f"soch{n}"
            x0, x1 = (_clip(face[0] + 14, 1, 70), _clip(face[0] + 44, 30, 99)) if face[0] < 60 else \
                (_clip(face[0] - 44, 1, 70), _clip(face[0] - 14, 30, 99))
            s["sketch"].append(sk(sid, "cloud", [[x0, 3], [x1, 17], [face[0], _clip(face[1] - 4, 1, 99)]], "thought"))
            # the wrong idea in the chhaya's own words: quoted in this line's dekhna, else in the line before it (the
            # galatfahmi it breaks), else a bare "?" (job ph17, 2.1e line 22 drew the golden film's "e⁻ → ? → ADP")
            before = self.rows[n - 2] if 1 < n <= len(self.rows) else {}
            said = [q["text"] for q in quoted(str(row.get("dekhna") or ""))] or \
                [q["text"] for q in quoted(str(before.get("dekhna") or ""))]
            s["sketch"].append(sk(sid, "text", [[(x0 + x1) / 2, 11]], "thought", "", (said[0] if said else "?")[:40]))
            s["unsketch"].append({"id": sid, "how": "shatter", "on": word})
            return
        if not quiet:
            self.gaps.append(f"line {n}: tootna with no wrong idea drawn before it and nothing BIE can split")

    def spreading(self, s: dict, row: dict, world: dict) -> None:
        """failna: smoke at the source and a haze through the space it fills (the room's air box)."""
        self.need("air")
        boxes = world.get("boxes") or {}
        said = str((self.duniya.get(norm(row.get("duniya"))) or {}).get("peeche_chalti") or "")
        lit = self.flow_begun(row, said)     # "agarbatti jalne ke baad": no smoke before the line that lights it
        for name, kind in (("dhuan", "smoke"), ("poora kamra", "haze")):
            b = boxes.get(name)
            if b and (lit or kind != "smoke"):
                s["effects"].append({"type": kind, "x0": b[0], "x1": b[2], "y0": b[3], "y1": b[1]})
        src = next((ps for _, ps in self.places(row, world) if ps), [])
        if not s["effects"] and src:
            p = src[0]
            s["effects"].append({"type": "diffuse", "x0": p[0], "x1": min(99, p[0] + 60), "y0": p[1], "y1": max(5, p[1] - 40)})
        grains = any(GRAINS.search(str((self.vastu.get(norm(c)) or {}).get("asli_shakal") or "") + " " +
                                   str((self.vastu.get(norm(c)) or {}).get("hilte_hisse") or "")) for c in row.get("cheezein") or [])
        if grains and str(row.get("raasta") or "").strip() and lit:
            # never before the source is lit (job cf5s's review: L30's room spread before "jalao")
            # grains the line says go along a road drift along it as a few dots (job cf5t's review: L33 only redrew
            # L30's arrow; six scent grains drifting from the incense corner to the far side)
            self.journey(s, row, world, self.kaam(row), self.text(row))

    def part_act(self, s: dict, row: dict, world: dict, do: str, required: bool) -> None:
        """A cut part acts as the line or its dekhna says: "turbine ghoome" spins, "pump kase" squeezes."""
        dek = norm(row.get("dekhna"))

        def tool_does(name: str) -> bool:
            # "magnifier uski membranes par ghoome": the magnifier turns, not the membrane (job cf5's notes)
            at = dek.find(name)
            return at >= 0 and bool(re.search(r"\b(magnifier|camera|lens|kaanch)\b", re.split(r"[;,]", dek[:at])[-1]))
        def place_word(after: str) -> bool:
            # "lumen mein chhod aaye", "lumen ki taraf khula": the part is where something goes or faces, not what acts
            # (job k8: L24 sent the whole lumen away, L29 swung it open and the picture's corner showed to L33)
            return bool(re.match(r"\s*(mein|me|ki\s+taraf|ki\s+or|ki\s+disha|ke\s+andar|ke\s+paas|ke\s+beech|tak|se|par)\b",
                                 after))
        def acted(name: str, width: int = 24) -> str:
            # the words after each time the name is said: the first that make it act, never where it is a place
            for hit in re.finditer(re.escape(name), dek) if name else ():
                after = dek[hit.end():hit.end() + width]
                if not place_word(after):
                    how_ = next((d for w, d in self.PART_DOES if w in after), "")
                    if how_:
                        return how_
            return ""
        for c in row.get("cheezein") or []:
            if actor(c):
                continue                             # a kit molecule is drawn by BIE, never cut from the picture
            last = norm(c).split()[-1] if norm(c) else ""
            if (do or acted(last)) and not (not do and tool_does(norm(c).split()[-1])):
                self.need("parts", c)                # a thing the line turns, squeezes or opens is a cut part
        for c in list(row.get("cheezein") or []) + [p.get("name") for p in world.get("parts") or []]:
            p = part_of(world, c)
            if not p or any(a.get("part") == p["id"] for a in s["acts"]):
                continue
            how = do
            if not how:
                how = acted(norm(p.get("name"))) if norm(p.get("name")) in dek else \
                    (acted("sir", 16) if "sir " in dek and p.get("seen") == "side" else "")
                if how and norm(p.get("name")) in dek and tool_does(norm(p.get("name"))):
                    how = ""
            if how:
                s["acts"].append({"part": p["id"], "do": how, "toward": [], "turns": 0,
                                  "rider": "", "with_part": "", "follow": False})
                return
        if required:
            self.gaps.append(f"line {row.get('n')}: ghoomna, but no cut part of {row.get('cheezein')} in the map")

    def thing_in(self, row: dict, said: str) -> str:
        """The line's thing a badlaav or dekhna is about: the first whose name (or its last word) the words hold."""
        said = norm(said)
        for c in row.get("cheezein") or []:
            for w in (norm(c), bare(c), re.sub(r"\bwala\b", "wale", norm(c))):
                if w and re.search(r"(?<!\w)" + re.escape(w) + r"(?!\w)", said):
                    return c
        return ""

    def vanishing(self, s: dict, row: dict, world: dict, word: str) -> None:
        """mitna: a thing goes away on its word. A teer drawn before is taken away; a faint thing drawn before fades; a
        thing of the picture is a cut part that leaves where it stands; else it is drawn faint and fades. "kaat kar"
        crosses it first (job cf5: L13 the hazy molecule never vanished, L15 the chalk one was never crossed)."""
        n, here = row.get("n"), norm(row.get("duniya"))
        said, dek = norm(row.get("badlaav")), norm(row.get("dekhna"))
        road = re.search(r"([\w⁺₀-₉ ]+?)\s+se\s+([\w⁺₀-₉ ]+?)\s+wal[aie]\s+teer", said + " ; " + dek)
        if road:
            # "stroma se lumen wala teer mita": the road the thing never took is drawn faint and crossed out, never a
            # ✕ on nothing and never another line's arrow taken away (job k6, 11.6.3b L39: a ✕ on PS II's body, and
            # L29's "inner side" arrow removed)
            a = self.find_loose(world, road.group(1).split()[-1]) or self.find_loose(world, road.group(1))
            b = self.find_loose(world, road.group(2))
            if a and b:
                start, end = [_clip(a[0][0]), _clip(a[0][1], 4, BAND_TOP)], [_clip(b[0][0]), _clip(b[0][1], 4, BAND_TOP)]
                s["sketch"].append(sk(f"nahiraah{n}", "arrow", [start, end], "thought", word))
                said_no = on_word(self.text(row), "nahi") or word
                mid = [round((start[0] + end[0]) / 2, 1), round((start[1] + end[1]) / 2, 1)]
                s["sketch"].append(sk(f"cross{n}", "text", [mid], "red", said_no, "✕"))
                return
        if re.search(r"\bteer\b", said) or re.search(r"\bteer\b[^;]{0,30}\bmit", dek):
            arrow = self.arrows.pop(here, None)
            if arrow:
                s["unsketch"].append({"id": arrow, "how": "fade", "on": word})
                return
        thing = self.thing_in(row, said) or self.thing_in(row, dek)
        if not thing:
            self.gaps.append(f"line {n}: mitna, but its badlaav names none of {row.get('cheezein')}")
            return
        if (here, norm(thing)) not in self.faint:
            self.need("parts", thing)                # a thing of the picture that vanishes is a cut part
        at = self.find(world, thing)
        if re.search(r"\bkaa?t\b|\bkaat", said + " " + dek) and at:
            s["sketch"].append(sk(f"cross{n}", "text", [[_clip(at[0][0]), _clip(at[0][1] + 2)]], "red", word, "✕"))
        ghost = self.ghosts.pop((here, norm(thing)), None)
        if ghost:
            s["unsketch"].append({"id": ghost, "how": "fade", "on": word})
            said_no = on_word(self.text(row), "nahi")
            if said_no and at and not any(x.get("text") == "✕" for x in s["sketch"]):
                # never found: crossed on "nahi" as it fades (jobs cf5r's, cf5s's and cf5t's reviews, L13)
                s["sketch"].append(sk(f"cross{n}", "text", [[_clip(at[0][0]), _clip(at[0][1])]], "red", said_no, "✕"))
            return
        p = part_of(world, thing)
        if p and p.get("box") and self.shot_id in self.flipped:
            # a flip-book shot: a cut part that left would leave its twin, so the gone thing is crossed out instead
            b = p["box"]
            if not any(x["text"] == "✕" for x in s["sketch"]):
                s["sketch"].append(sk(f"cross{n}", "text", [[_clip((b[0] + b[2]) / 2), _clip((b[1] + b[3]) / 2)]], "red",
                                      word, "✕"))
            return
        if p and p.get("box"):
            b = p["box"]
            s["acts"].append({"part": p["id"], "do": "leave", "toward": [_clip((b[0] + b[2]) / 2), _clip((b[1] + b[3]) / 2)],
                              "turns": 0, "rider": "", "with_part": "", "follow": False})
            return
        if at:
            sid = f"mit{n}"
            s["sketch"].append(sk(sid, "blob", at[:1], "thought", ""))
            s["unsketch"].append({"id": sid, "how": "fade", "on": word})
            said_no = on_word(self.text(row), "nahi")
            if said_no and not any(x.get("text") == "✕" for x in s["sketch"]):
                # never found: crossed on "nahi" as it fades (jobs cf5r's, cf5s's and cf5t's reviews, L13)
                s["sketch"].append(sk(f"cross{n}", "text", [[_clip(at[0][0]), _clip(at[0][1])]], "red", said_no, "✕"))
            return
        self.gaps.append(f"line {n}: mitna, but the map of {row.get('duniya')!r} has no {thing!r}")

    def ghost(self, s: dict, row: dict, world: dict, word: str) -> None:
        """A faint, imagined thing in the dekhna ("soch mein electron aur ADP ke beech dhundhla molecule") is drawn faint
        where it stands, or between the two things it is between, and stays till a line takes it away; a thing cut from
        the picture is already there."""
        dek = norm(row.get("dekhna"))
        m = re.search(r"\b(?:dhundhl\w*|khayali)\s+([\w⁺]+)", dek)
        if not m or re.search(r"\b(toot|mit)", norm(row.get("badlaav"))) or str(row.get("kriya")) in ("mitna", "tootna"):
            return
        kinds = [c for c in row.get("cheezein") or [] if m.group(1) in norm(c).split()]
        thing, here = next(iter(kinds), ""), norm(row.get("duniya"))
        if len(kinds) > 1 or re.search(r"\b(?:teesr\w+|chauth\w+|ek\s+aur|nay\w+)\s+(?:dhundhl|khayali)", dek):
            # one more of a kind, which the picture does not have ("ek teesra dhundhla paudha bhi"): on open ground, never on
            # one of those that stand there (its "?" lay on the C₄ plant: 11.7.2's film a, line 32, 31 December 2026)
            named = [p for v in (world.get("at") or {}).values() for p in points_of(v)]
            mid = centre(named)
            open_ = [q for q in points_of(world.get("clear") or []) if q[1] < BAND_TOP - 8 and all(abs(q[0] - p[0]) > 16 or abs(q[1] - p[1]) > 20 for p in named)]
            at = min(open_, key=lambda q: abs(q[0] - mid[0]) + abs(q[1] - mid[1]), default=None)
            if at:
                s["sketch"].append(sk(f"dhundh{row.get('n')}", "blob", [at], "thought", on_word(self.text(row), "koi") or word))
            return
        if thing:
            self.faint.add((here, norm(thing)))
        if not thing or (here, norm(thing)) in self.ghosts or part_of(world, thing):
            return
        at = self.find(world, thing)
        between = re.search(r"([\w⁺+-]+)\s+aur\s+([\w⁺+-]+)\s+ke\s+beech", dek)
        if not at and between:
            a, b = self.find(world, between.group(1)), self.find(world, between.group(2))
            at = [[(a[0][0] + b[0][0]) / 2, (a[0][1] + b[0][1]) / 2]] if a and b else []
        if at:
            sid = f"dhundh{row.get('n')}"
            s["sketch"].append(sk(sid, "blob", at[:1], "thought", word))
            self.ghosts[(here, norm(thing))] = sid

    def lens_mein(self, row: dict, world: dict, dek: str) -> dict:
        """What is seen through the lens when what is looked for lies inside, too small for the picture ("magnifier patti par ghoome, andar RuBisCO bhare dikhen": the lens went over the leaf and was empty): a molecule of BIE's own kit, or a
        large protein, whose body code makes. Only what the line names and the picture has no place for."""
        if not re.search(r"\bandar\b", dek):
            return {}
        for c in row.get("cheezein") or []:
            v = self.vastu.get(norm(c)) or {}
            if norm(c) not in dek or self.find(world, c):
                continue
            if actor(c) and v.get("smiles"):
                return {"anu": actor(c)}
            if not v.get("smiles") and re.search(r"(?i)\b(?:protein|enzyme|complex)\b", str(v.get("asli_shakal"))):
                from . import pind
                rang = next((en for hi, en in RANG if re.search(rf"\b{hi}", str(v.get("rang")).lower())), "purple")
                return {"tasveer": pind.chitra("jeb" if re.search(r"(?i)\bjeb\b", f"{v.get('asli_shakal')} {v.get('hilte_hisse')}") else "protein", rang if rang in pind.RANG else "purple", str(v.get("naam")), 160)}
        return {}

    def searching(self, s: dict, row: dict, world: dict, word: str) -> None:
        """dhoondhna: a magnifier searches where the dekhna says it goes ("magnifier mez par ghoome"), then rises to
        what is looked for between the faces, never across one (job cf5t's review: the lens sat on the middle
        scientist's face all line)."""
        pts = [p for _, ps in self.places(row, world) for p in ps] or [[50, 50]]
        path = pts[:4] if len(pts) >= 2 else [[_clip(pts[0][0] - 8), pts[0][1]], [_clip(pts[0][0] + 8), pts[0][1]]]
        dek = norm(row.get("dekhna"))
        on = re.search(r"\b(?:magnifier|lens|kaanch)\s+([\w ]{2,20}?)\s+par\b", dek)
        base = self.find_loose(world, on.group(1)) if on else []
        persons = self.persons()
        sought = next((ps[0] for c, ps in self.places(row, world) if ps and norm(c) not in persons), None)
        faces = [p["face"] for p in world.get("people") or [] if p.get("face")]
        if base:
            b = base[0]
            y = _clip(b[1], 4, BAND_TOP)
            path = [[_clip(b[0] - 14), y], [_clip(b[0] + 12), y]]
            if sought:
                xs = [path[1][0] + d for d in (0, 4, -4, 8, -8, 12, -12, 16, -16)]
                x = max(xs, key=lambda v: min([abs(v - f[0]) for f in faces] or [99]))
                path += [[_clip(x), _clip(sought[1] + 5)], [_clip(sought[0]), _clip(sought[1])]]
        s["sketch"].append(sk(f"lens{row.get('n')}", "lens", path, "ink", word))
        if got := self.lens_mein(row, world, dek):
            s["sketch"][-1]["andar"] = got
        years = re.search(r"(\d{4})\D+(\d{4})", str(row.get("dekhna") or ""))
        if years:
            s["words"].append({"text": years.group(1), "do": "count", "on": word, "x": 88, "y": 86,
                               "parts": [years.group(1), years.group(2)], "to": [], "colour": ""})

    def measuring(self, s: dict, row: dict, world: dict, word: str) -> None:
        self.need("levels")
        levels = world.get("levels") or {}
        if len(levels) >= 2:
            (_, ya), (_, yb) = list(levels.items())[:2]
            s["sketch"].append(sk(f"naap{row.get('n')}", "measure", [[62, ya], [62, yb]], "gold", word, hand=True))
            return
        if self.scale_at(world, 7):
            # a fall measured on a scale (job b1, L19: "lumen ka pH gira, naapa ja sakta hai"): the measure runs along the
            # scale between the two readings a line of this picture gives the same thing ("lumen ki sui: 7 → 5")
            for name in row.get("cheezein") or []:
                got = self.reading(name, int(row.get("n") or 0))
                if got and len(got) == 2:
                    a, b = (self.scale_at(world, v) for v in got)
                    y = _clip(min(a[1], b[1]) - 9, 6, BAND_TOP - 4)
                    s["sketch"].append(sk(f"naap{row.get('n')}", "measure", [[a[0], y], [b[0], y]], "gold", word,
                                          text=f"{bare(name)}: {got[0]:g} → {got[1]:g}", hand=True))
                    self.needle_tip(s, a, b, y - 5, bare(name))
                    return
        self.gaps.append(f"line {row.get('n')}: naapna, but the map gives no two levels to measure between")

    NEEDLE = re.compile(r"(?:(?P<name>[\w ]+?)\s+ki\s+)?sui\s*:?\s*(?P<a>\d+(?:\.\d+)?)\s*(?:→|->)\s*(?P<to>[^;]+)|"
                        r"(?:(?P<name2>[\w ]+?)\s+ki\s+)?sui\s+(?P<at>\d+(?:\.\d+)?)\s+par\b")
    SIDE_OF_SCALE = (("baayein", 0.0), ("bahut khatta", 0.0), ("acidic", 0.0), ("daayein", 14.0), ("basic", 14.0))

    def reading(self, name: str, n: int) -> list:
        """The two readings a line of the same picture gives a thing's needle ("lumen ki sui: 7 → 5"), nearest line
        first; [] when none does."""
        here = norm(next((r.get("duniya") for r in self.rows if int(r.get("n") or 0) == n), ""))
        rows = sorted((r for r in self.rows if norm(r.get("duniya")) == here),
                      key=lambda r: abs(int(r.get("n") or 0) - n))
        for r in rows:
            for m in self.NEEDLE.finditer(norm(r.get("raasta")) + "; " + norm(r.get("dekhna"))):
                if m.group("a") and m.group("name") and bare(m.group("name")).split()[-1:] == bare(name).split()[-1:]:
                    to = re.match(r"\s*(\d+(?:\.\d+)?)", m.group("to") or "")
                    if to:
                        return [float(m.group("a")), float(to.group(1))]
        return []

    def needle_tip(self, s: dict, a: list, b: list, y: float, label: str) -> bool:
        """The needle's tip slides from one reading to the other and stops there, carrying whose needle it is, when the
        line speaks of the change ("lumen ka pH gir jaata hai"); a still arrow alone left the strip still for 5 to 7 s
        (job b1, L19 and L25). False when the line says nothing moves (rule E8)."""
        if not studio_film.speaks_of_moving(s) or abs(b[0] - a[0]) < 3:
            return False
        # it slides through most of the line and goes with it: a tip left standing sat under the next lines' words
        s["moves"].append({"what": "dot", "colour": "gold", "label": "",
                           "points": [[_clip(a[0]), _clip(y, 4, BAND_TOP)], [_clip(b[0]), _clip(y, 4, BAND_TOP)]],
                           "count": 1, "ms": round(max(1800.0, 0.8 * seconds(s["roman"]) * 1000)), "loop": False,
                           "to": "", "by": "", "size": 2.0})
        return True

    def scale_numbers(self, s: dict, world: dict) -> None:
        """A picture drawn as a scale carries no numbers (BIE's pictures hold no text), so its numbers are written under
        its tiles on the shot's first line and stay (job b1: "lumen ki sui: 7 → 5" over an unnumbered strip)."""
        if getattr(self, "numbered_scale", None) == self.shot_id or not self.scale_at(world, 7):
            return
        if vastu.writes_a_scale(world.get("vastu_now") or {}):
            return                              # the scale of code laid on it has its own (job ph20-a: every number twice)
        ticks = sorted(float(m.group(1)) for k in (world.get("at") or {})
                       for m in [re.match(r"\s*(\d+(?:\.\d+)?)\b", str(k))] if m)
        lo, hi = int(ticks[0]), int(ticks[-1])
        if not 2 <= hi - lo <= 20:
            return
        self.numbered_scale = self.shot_id
        for v in range(lo, hi + 1):
            p = self.scale_at(world, v)
            s["sketch"].append(dict(sk(f"ank{v}", "text", [[_clip(p[0], 3, 97), _clip(p[1] + 9.5, 6, BAND_TOP - 2)]], "chalk",
                                       "", str(v)), keep=True))

    def needles(self, s: dict, row: dict, world: dict, word: str) -> bool:
        """A needle on a picture drawn as a scale (job b1's pH strip: "sui: 7 → baayein 0 ki taraf", "lumen ki sui:
        7 → 5; stroma ki sui 8 par"): an arrow over the scale from one reading to the other, named for whose needle
        it is, a ring for a needle that stays; a wrong idea's needle is drawn as a thought. Nothing travels the road
        (b1 moved an H⁺ along it and acted on the strip itself). True when the line's road was a needle's."""
        if not self.scale_at(world, 7):
            return False
        road = norm(row.get("raasta"))
        found = list(self.NEEDLE.finditer(road))
        if not found and re.match(r"^\s*\d+(?:\.\d+)?\s*(?:→|->)", road):
            found = list(self.NEEDLE.finditer("sui: " + road))
        if not found:
            return False
        text, n = s["roman"], row.get("n")
        self.needled = n                    # the line's road was a needle's: no thought drawn along it again
        thought = "galatfahmi" in self.kaam(row) and not re.search(r"\basli\b", norm(row.get("dekhna")))
        style = "thought" if thought else "gold"
        for j, m in enumerate(found):
            name = (m.group("name") or m.group("name2") or "").strip()
            label = bare(name) if name and not actor(name) else ""
            when = on_word(text, name) if name else ""
            when = when or on_word(text, row.get("shabd") or "") or word
            if m.group("at"):
                p = self.scale_at(world, float(m.group("at")))
                y = _clip(p[1] - 9, 6, BAND_TOP - 4)
                s["sketch"].append(sk(f"sui{n}-{j}", "ring", [[p[0], y], [_clip(p[0] + 3), y]], style, when,
                                      label, hand=True))
                continue
            to = (m.group("to") or "").strip()
            value = re.match(r"(\d+(?:\.\d+)?)", to)
            end = float(value.group(1)) if value else next((v for w, v in self.SIDE_OF_SCALE if w in to), None)
            if end is None:
                continue
            a, b = self.scale_at(world, float(m.group("a"))), self.scale_at(world, end)
            y = _clip(min(a[1], b[1]) - 9 - 5 * j, 6, BAND_TOP - 4)
            sid = f"galat{n}" if thought else f"sui{n}-{j}"       # a wrong idea's needle waits for its break
            if not thought:
                self.needle_tip(s, a, b, y, label)
            s["sketch"].append(sk(sid, "arrow", [[a[0], y], [b[0], y]], style, when, "" if not thought else label,
                                  hand=True))
            if label and not thought:
                # whose needle it is, by where it starts: at its head the name sat on the sliding tip (job b1, L25)
                s["sketch"].append(sk(f"sui{n}-{j}t", "text", [[_clip(a[0]), _clip(y - 4.5, 6, BAND_TOP - 4)]], style,
                                      when, label))
            if thought:
                self.thought_at = dict(getattr(self, "thought_at", {}), **{sid: [(a[0] + b[0]) / 2, y]})
            if thought:
                self.thoughts.setdefault(norm(row.get("duniya")), []).append(sid)
        dek = norm(row.get("dekhna"))
        broken = re.search(r"\bsoch\s+wali\s+sui\b[^;]*\btoot", dek)
        if broken and not thought and self.thoughts.get(norm(row.get("duniya"))):
            # "soch wali sui 'ulta' par laal ✕ se toote; asli sui baayein ... chale" (job b1, L24)
            on = next((on_word(text, q["text"]) for q in quoted(str(row.get("dekhna") or "")) if on_word(text, q["text"])),
                      word)
            gone = self.thoughts.pop(norm(row.get("duniya")))
            mid = next((getattr(self, "thought_at", {}).get(x) for x in gone if getattr(self, "thought_at", {}).get(x)), None)
            if mid and "✕" in str(row.get("dekhna") or ""):
                # the ✕ lands on the wrong needle as it breaks, not on the scale's end (job b1, L24)
                s["sketch"].append(sk(f"cross{n}", "text", [[_clip(mid[0]), _clip(mid[1] - 1, 6, BAND_TOP)]], "red", on, "✕"))
            s["unsketch"] += [{"id": x, "how": "shatter", "on": on} for x in gone]
        grow = re.search(r"([\w+]+)\s+ke\s+daane\s+badh", dek)
        if grow and actor(grow.group(1)) and spoken(text, grow.group(1)):
            low = self.scale_at(world, 1.5)
            self.gather(s, grow.group(1), [low[0], _clip(low[1] - 18, 8, BAND_TOP - 6)], 4)
        return True

    def levels(self, s: dict, row: dict, world: dict, text: str) -> None:
        """A water's level the line speaks of ("paani ooncha ruka", "paani ka level bahut neeche"): a gold line on that
        water's surface on its word, and the measure between two levels the dekhna asks for ("dono levelon ke beech
        farq ki lakeer"); they go when water starts to flow (job cf5t's review: L39-40 showed the same two pins and
        nothing new)."""
        n = row.get("n")
        if getattr(self, "level_ids", None) and any(not m.get("loop") for m in s["moves"]):
            s["unsketch"] += [{"id": i, "how": "fade", "on": ""} for i in self.level_ids]
            self.level_ids = []
        dek, low = norm(row.get("dekhna")), norm(text)
        if str(row.get("kriya")) not in ("dikhna", "bas dikhana") or not re.search(r"\b(ooncha|level|levelon)\b", dek):
            return
        given = list((world.get("levels") or {}).values())
        high = [50.0, float(given[0])] if given else (self.find(world, "upar ka paani") or [None])[0]
        under = [74.0, float(given[1])] if len(given) > 1 else (self.find(world, "neeche ka paani") or [None])[0]
        ids = getattr(self, "level_ids", [])
        if high and re.search(r"\booncha\b|\boonch", low):
            sid = f"lvl{n}"
            s["sketch"].append(sk(sid, "line", [[_clip(high[0] - 30), high[1]], [_clip(high[0] + 30), high[1]]], "gold",
                                  on_word(text, "ooncha") or on_word(text, "oonchai"), hand=True))
            ids.append(sid)
        if under and re.search(r"\bneeche\b", low):
            sid = f"lvl{n}"
            s["sketch"].append(sk(sid, "line", [[_clip(under[0] - 16), under[1]], [_clip(under[0] + 14), under[1]]], "gold",
                                  on_word(text, "neeche"), hand=True))
            ids.append(sid)
            if high and re.search(r"\b(farq|fark|beech)\b", dek):
                x = _clip(under[0] - 8)
                s["sketch"].append(sk(f"naap{n}", "measure", [[x, high[1]], [x, under[1]]], "gold",
                                      on_word(text, "bahut") or on_word(text, "neeche"), hand=True))
                ids.append(f"naap{n}")
        self.level_ids = sorted(set(ids))

    def alive(self, s: dict, row: dict, world: dict, text: str, word: str) -> None:
        """A line with nothing happening on it gets one mark on what it is about: a ring on the thing its badlaav or its
        words name, on that thing's word (job cf5t's review: L27's screen stood still 4 s; the golden is always a
        little in motion)."""
        if any(not m.get("loop") for m in s["moves"]) or s["reacts"] or s["acts"] or s["sketch"] or \
                [w for w in s["words"] if w["do"] != "gone"] or s["effects"] or s["to_step"] >= 0:
            return
        # what is left at the end of the change first ("hydrogen atom ab akela proton": the proton)
        names = list(reversed(re.findall(r"[\w⁺]{4,}", norm(row.get("badlaav"))))) + [norm(c) for c in row.get("cheezein") or []]
        for name in names:
            if not spoken(text, name):
                continue
            got = find_loose(world, name)
            poly = self.area_mark(world, name) if got else []
            if poly:
                self.light_area(s, row, poly, on_word(text, name) or word)
                return
            if got:
                p = got[0]
                s["sketch"].append(sk(f"ring{row.get('n')}", "ring", [[_clip(p[0]), _clip(p[1], 4, BAND_TOP)],
                                                                      [_clip(p[0] + 6.5), _clip(p[1], 4, BAND_TOP)]],
                                      "gold", on_word(text, name) or word, hand=True))
                return

    @staticmethod
    def sizes(shot: dict) -> None:
        """Every molecule at a size that shows it and leaves the picture to be seen (``fit_size``): one scale for all the
        molecules of a meeting, so a fat is as much larger than its glycerol as it really is; one that would be too
        small to see at that scale is drawn a little larger (its own ``size``)."""
        for x in shot["sentences"]:
            for m in x["moves"]:
                if not m.get("loop") and not m.get("crowd") and int(m.get("count") or 1) == 1:
                    m["size"] = fit_size(m["what"], m.get("size") or 0, 1.45 if m.get("gino") else 1.0) \
                        if body(m["what"])[0] else m.get("size")
            for r in x["reacts"]:
                items = [i for i in (r.get("inputs") or []) + (r.get("outputs") or []) if body(i.get("what"))[0]]
                if not items:
                    continue
                r["size"] = min(fit_size(i["what"], r.get("size") or 0) for i in items)
                for i in items:
                    w = body(i["what"])[0]
                    if w >= 3 and w * r["size"] < 5.5:
                        i["size"] = round(min(5.5 / w, fit_size(i["what"], 2.5)), 2)

    def words_not_things(self, shot: dict, world: dict, duniya: dict) -> None:
        """A name stays on its picture when it names something drawn there (G2: a structure's name stays, small); a word
        the lesson is about ("OXIDATION = electron dena", "khaali roop", "1 equivalent") stands on no thing and leaves with
        its line. 12.2d's close-up had ten such words on one enzyme by its last line. What is drawn is read from the
        film's own lists: the vastu-kosh, the world's places and its cut parts."""
        things = [studio_film._tokens(n) for n in [*self.vastu, *[str(v.get("naam") or "") for v in self.vastu.values()],
                                                   *[re.sub(r"\([^)]*\)", " ", str(j)).split(":")[-1] for j in duniya.get("jagahen") or []],
                                                   *[str(p.get("name") or "") for p in world.get("parts") or []],
                                                   *[re.sub(r"\([^)]*\)", " ", str(j)).split(":")[0] for j in duniya.get("jagahen") or []]]]
        things = [t for t in things if t]
        place = studio_film._tokens(shot.get("place"))
        for s in shot["sentences"]:
            keep = []
            for p in s.get("pins") or []:
                head = studio_film._tokens(str(p.get("label") or "").split("=")[0])
                if place and head == place and not p.get("card") and "=" not in str(p.get("label") or ""):
                    continue                                        # the film's own chip says which picture this is
                says = SAYING.search(str(p.get("label") or "").split("=")[0]) and not any(head == t for t in things)
                if head and not p.get("card") and not p.get("bubble") and (says or not any(head <= t or t <= head for t in things)):
                    p["passing"] = True
                keep.append(p)
            s["pins"] = keep
            for w in s.get("words") or []:
                if w.get("do") in ("show", "split", "count") and isinstance(w.get("x"), (int, float)):
                    half = big_half(w)
                    w["x"] = round(min(max(float(w["x"]), half), 100 - half), 1)

    @staticmethod
    def leaves_when_done(shot: dict) -> None:
        """What a line made or brought to rest stays while the film still speaks of it or uses it, and then goes
        (``till``: how many more lines): in 12.6's and 12.2's films every product stood on to its picture's end, so a
        recap line had ten different molecules on the screen and later things came up on top of them. It stays one line
        more when the next line brings nothing of its own, so the picture is not emptied for a line of talk."""
        lines = shot["sentences"]
        tokens = [studio_film._tokens(x["roman"]) for x in lines]
        brings = [bool(x["reacts"] or [m for m in x["moves"] if not m.get("loop")]) for x in lines]

        def uses(j: int, what: str) -> bool:
            x = lines[j]
            return any(i.get("what") == what for r in x["reacts"] for i in r.get("inputs") or []) or \
                any(m.get("what") == what and not m.get("loop") for m in x["moves"]) or studio_film.says(what, tokens[j])
        for k, x in enumerate(lines):
            for thing in [o for r in x["reacts"] for o in r.get("outputs") or []] + [m for m in x["moves"] if m.get("stay")]:
                what = str(thing.get("what") or "")
                if what not in studio_film.KIT["molecules"] or x.get("likhi") and "till" in thing:      # the form says itself how long it stays
                    continue
                if k + 1 < len(lines) and lines[k + 1].get("likhi"):      # the next line says all that is seen on it: what this one made is not in its way ("kachcha maal" lay on the H⁺ of the line before, 11.10.4 b line 3)
                    thing["till"] = 0
                    continue
                last = k
                for j in range(k + 1, len(lines)):
                    if uses(j, what):
                        last = j
                    elif j - last >= 2:
                        break
                if last + 1 < len(lines) and not brings[last + 1]:
                    last += 1
                if last < len(lines) - 1:
                    thing["till"] = last - k

    @staticmethod
    def shown_once(shot: dict) -> None:
        """A word stands once, and a note for its time (12.6's frames, 24 December 2026; no check had seen it):
        - the same big word twice on a line ("PROTE -ASE -ASE", "AMIN AMIN") stands once;
        - a note written on empty ground ("kai kadam chhupe" stood ten lines) goes seven lines after the last line that says
          it, the longest a note stands in the films Navin passed. A name ("= stroma"), and a note by its thing, stay (G2)."""
        lines = shot["sentences"]
        told = [studio_film._tokens(x.get("roman") or "") for x in lines]
        for x in lines:
            seen, once = set(), []
            for w in x.get("words") or []:
                key = (norm(w.get("text")), w.get("do"))
                if w.get("do") == "show" and key in seen:
                    continue
                seen.add(key)
                once.append(w)
            x["words"] = once
        for k, x in enumerate(lines):
            for note in x.get("sketch") or []:
                if note.get("kind") != "text" or not note.get("points") or not re.match(r"(likh|teer)\d", str(note.get("id"))):
                    continue
                words = {w for w in studio_film._tokens(note.get("text") or "") if len(w) > 2}
                at = note["points"][0]
                by_thing = any(math.hypot(at[0] - float(n["x"]), at[1] - float(n["y"])) < 9 for y in lines for n in y.get("names") or []) or \
                    any(math.hypot(at[0] - float(p["x"]), at[1] - float(p["y"])) < 9 for y in lines for p in y.get("pins") or [])
                last = max([j for j in range(k, len(lines)) if words & told[j]] or [k])
                go = last + 7
                if by_thing or not words or "=" in str(note.get("text")) or go >= len(lines):
                    continue
                if any(u.get("id") == note["id"] for y in lines[k + 1:] for u in y.get("unsketch") or []) or \
                        any(q.get("id") == note["id"] for y in lines[k + 1:] for q in y.get("sketch") or []):
                    continue
                lines[go].setdefault("unsketch", []).append({"id": note["id"], "how": "fade", "on": ""})

    # a line that points at what comes without its name ("chhe carbon wala molecule do barabar tukdon mein tootta hai")
    POINTS_AT = re.compile(r"(?i)\b(tukd\w*|hiss\w*|molecules?|sugars?|cheez\w*|dono|inhe|unhe|padaav\w*)\b")

    def unnamed(self, s: dict, text: str) -> None:
        """Dikhaya = bola, for the name too: when a line says "tukde" or "molecule" and not which, the thing comes with
        no name on it, or with what the line does say of it ("3 carbon"); its name comes on the line that says it."""
        if not self.POINTS_AT.search(text):
            return
        tokens = studio_film._tokens(text)
        numbers = {x["n"] for x in bole_ginti.said(text, {"carbon": ["carbon"]})}
        for r in s.get("reacts") or []:
            for x in (r.get("inputs") or []) + (r.get("outputs") or []):
                what = str(x.get("what") or "")
                if what not in studio_film.KIT["molecules"] or norm(what) in POOL or norm(what) in GASES or \
                        x.get("held") or studio_film.says(what, tokens):
                    continue
                n = atoms_in(what, "C")
                x["unnamed"] = f"{n} carbon" if n in numbers else ""

    def named_places(self, world: dict, text: str) -> list:
        """[{"on", "x", "y"}]: each thing of the picture the voice names on a line, where it stands, and the word it is
        named by, in the order it is said (``studio_film.quiet_turns`` turns the camera to it when the screen would stand
        still). A name of several words is said by a word no other place of this picture shares ("pehle hisse" by
        "pehle", not by "hisse"), or by all its words; a crowd of places is not one place."""
        places = {str(k): points_of(v) for k, v in (world.get("at") or {}).items()}
        tokens = {k: studio_film._tokens(k) for k, pts in places.items() if len(pts) == 1}
        shared = collections.Counter(w for ws in tokens.values() for w in ws)
        said, out = studio_film._tokens(text), []
        for name, ws in tokens.items():
            ws = {w for w in ws if w not in PLACE_COMMON and w not in studio_film.STOP and not (len(w) < 3 and w.isalpha())}
            own = {w for w in ws if shared[w] == 1}
            if not (own & said or (ws and ws <= said)):
                continue
            if any(ws < other <= said for other in tokens.values() if other - PLACE_COMMON - studio_film.STOP > ws):
                continue                                    # "acetyl CoA" is said, not the CoA standing beside it
            on = next((w for w in re.findall(r"[\w⁺₀-₉ᵢ'-]+", text or "") if studio_film._tokens(w) & ((own & said) or ws)), "")
            if on and not any(n["on"] == on and math.hypot(n["x"] - places[name][0][0], n["y"] - places[name][0][1]) < 6 for n in out):
                x, y = places[name][0][:2]
                # an abstract name or a caption is a place to write, not a thing: its grown area is the sky, a wall or a
                # dark band, and an outline round it means nothing (jobs ph19b, ph19-k2a and k2b, L16 and L19)
                bare_place = not part_of(world, name) and ("·" in name or str(
                    (self.vastu.get(norm(name)) or {}).get("scale")) == "abstract")
                poly = [] if bare_place else self.area_mark(world, name)
                if poly and norm(name) not in self.vastu and not part_of(world, name) and \
                        min(q[1] for q in poly) < 2 and max(q[1] for q in poly) > 98:
                    poly = []                               # "calculus": the dark band between two men, top to bottom
                out.append({"on": on, "x": round(float(x), 1), "y": round(float(y), 1),
                            **({"poly": [[round(float(v), 1) for v in q] for q in poly]} if poly else {})})
        order = [w.lower() for w in re.findall(r"[\w⁺₀-₉ᵢ'-]+", text or "")]
        return sorted(out, key=lambda n: order.index(n["on"].lower()))[:6]

    # -- the writer's screen words --------------------------------------------------------------------------------------
    def screen_words(self, s: dict, row: dict, world: dict, text: str, word: str, kaam: list) -> None:
        dek = str(row.get("dekhna") or "")
        n = int(row.get("n") or 0)
        placed = [p for _, ps in self.places(row, world) for p in ps]
        words = quoted(dek)
        last = ""
        told = [m.span() for pattern in (self.SPLIT, self.FLY, self.JOIN, self.SPLIT_FLY) for m in pattern.finditer(dek)]
        # a quoted word with kab, kahan or kyon in it goes to the board as a question only when the line asks one or
        # points forward (job ph18f, 2.1f: "kab", "kahan", "kyon?", "sawaal kya hai?" stood on the board from line 12 to
        # the end, over cards and arrows, though no line asked them)
        asks = "?" in str(text or "") or "ishaara" in (kaam or [])
        for k, q in enumerate(words):
            t, kind = q["text"], q["kind"]
            if any(norm(x.get("text")) == norm(t) for x in s["sketch"] if x.get("kind") in ("text", "arrow")):
                continue                                  # the line's own showing wrote it (a push's two arrows)
            after = dek[q["at"]:q["at"] + len(t) + 40].lower()
            if re.match(r"[\"“”']\s+par\b", dek[q["end"] - 1:q["end"] + 6]) and spoken(text, t):
                continue                                  # '"nahi" par toote': the moment, not screen words
            if re.match(r"[\"“”']\s+wal[aie]\s+(teer|lakeer|badal)", dek[q["end"] - 1:q["end"] + 16]):
                continue                                  # "'soch' wala teer": how the arrow is drawn, not words on it
            between = dek[words[k - 1]["end"]:q["at"]] if k else ""
            if not kind and last in ("label", "pair") and ";" not in between:
                kind = "label" if last == "label" else "pair2"                            # 'ek taraf "Bahut saare H⁺", doosri taraf "Thode-se"'
            if not kind and k + 1 < len(words) and re.match(r"\s*aur\s*$", dek[q["end"]:words[k + 1]["at"]]):
                kind = "pair"                             # '"Zyada" aur "Kam"': two ends of one thing
            last = kind
            if kind == "card":
                if spoken(text, t):
                    s["pins"].append({"label": t, "x": CARD_AT, "y": CARD_Y, "card": True, "bubble": False})
                else:
                    self.gaps.append(f"line {n}: card {t!r} is not said in the line (dikhaya = bola)")
            elif QUESTION.search(t) and kind in ("", "teer") and asks:
                self.forward(s, row, world, word, [w["text"] for w in words if QUESTION.search(w["text"])])
                break
            elif any(a <= q["at"] < b for a, b in told):
                continue                                  # a word split or flown: word_life() reads these
            elif kind in ("bade shabd", "shabd") or (t.isupper() and len(t) > 3):
                s["words"].append({"text": t, "do": "show", "on": on_word(text, t) or word, "x": 50,
                                   "y": 14 if world.get("type") == "photo" or world.get("levels") else 36, "parts": [],
                                   "to": [], "colour": ""})
            elif kind == "label" or "label" in after or re.match(r"[\"“”']\s+likh", dek[q["end"] - 1:q["end"] + 8]):
                self.label(s, t, q, row, world, text, k)
            elif kind in ("pair", "pair2"):
                self.label(s, t, q, row, world, text, k, end=0 if kind == "pair" else 1)
            elif kind in ("bubble", "bole"):
                people = self.people(world)
                who = people[(n + k) % len(people)] if people else {"mouth": [50, 30]}
                mouth = who["mouth"]
                s["sketch"].append(sk(f"bol{n}-{k}", "bubble", [list(mouth), self.bubble_at(mouth, world, s, t)],
                                      "ink", "", t))
                if "aawaaz" in dek.lower():
                    s["voices"].append({"text": t, "who": voice_of(who, len(s["voices"])), "on": ""})
            elif kind == "teer":
                self.teer(s, row, world, word, t, dek)
            elif t.startswith(("✓", "✕")):
                at = centre(placed) if placed else [50, 30]
                s["sketch"].append(sk(f"nishaan{n}", "text", [[_clip(at[0]), _clip(at[1] - 12)]],
                                      "red" if t.startswith("✕") else "gold", word, t))
            elif "✕" in q["before"][-6:]:
                at = next((ps[0] for c, ps in self.places(row, world) if ps and norm(c)[:5] in norm(q["before"])), None)
                at = at or next((ps[0] for _, ps in self.places(row, world) if ps), [50, 20])
                s["sketch"].append(sk(f"cross{n}", "text", [[_clip(at[0]), _clip(at[1] + 2)]], "red", word, "✕"))
                if spoken(text, t):
                    s["pins"].append({"label": t, "x": _clip(at[0] + 6, 3, 97), "y": _clip(at[1] + 3, 3, 76), "card": False,
                                      "bubble": False})
            elif "daava" in kaam and re.search(r"(?i)\bnahi\b", t):
                self.never(s, row, world, word, t)
            elif "galatfahmi" in kaam:
                self.thought(s, t, row, world, word)
            elif QUESTION.search(t) and asks:
                self.forward(s, row, world, word, [w["text"] for w in words if QUESTION.search(w["text"])])
                break
            elif t.strip() == "?":
                # an open question left standing ("'?' khula rahe"): a question mark by the line's thing, kept
                at = next((ps[0] for _, ps in self.places(row, world) if ps), [50, 30])
                s["sketch"].append(sk(f"khula{n}", "text", [[_clip(at[0] + 6), _clip(at[1] - 10)]], "gold", word, "?"))
                self.poochha.append((n, f"khula{n}"))
            elif self.band_words(s, row, world, text, word, t):
                continue
            elif any(norm(x.get("text")).lstrip("×x") == norm(t).lstrip("×x") for x in s["sketch"]) or \
                    any(norm(w.get("text")) == norm(t) for w in s["words"]):
                continue                                  # already drawn by the line's own showing ("×10" on its steps)
            elif not kind and spoken(text, t) and self.find(world, t) and not actor(t):
                # a thing of the picture named in quotes and said ("beech ka dabba 'Carbohydrates' roshan"): its name on
                # it, as a label (12.6f, 21 December 2026: 31 such words of the seven films were left off, "no table";
                # Navin had seen the figure's boxes with no names)
                self.label(s, t, q, row, world, text, k)
            elif not kind and spoken(text, t) and not any(p.get("card") for p in s["pins"]):
                # words the line says and the plan quotes, with no thing of the picture to stand on ('shartein', 'ulta
                # kadam'): a word card near the top while they are said, gone with the line (Navin, 1 December 2026)
                s["pins"].append({"label": t, "x": CARD_AT, "y": CARD_Y, "card": True, "bubble": False})
            elif not kind and self.word_part(s, text, word, t, [x["text"] for x in quoted(dek)]):
                continue
            elif not kind and len(t) <= 14 and re.search(r"\w", t) and (re.search(r"[\d:=+−]", t) or len(t) <= 3) and \
                    not any(x.get("text") == t for x in s["sketch"]):
                # a short mark (a number, a sum, two or three letters) the chhaya quotes and the voice does not say as a
                # word ('laga: 1', '6', 'DI'); a name ('proton') is left to the names by its thing: written
                # small on the line's thing, the way a teacher writes beside the board (12.2's films, 22 December 2026:
                # 24 screen words had "no table"; a table of such marks would fail the next chapter)
                at = next((ps[0] for _, ps in self.places(row, world) if ps), None) or \
                    (centre(self.stay_ends) if getattr(self, "stay_ends", None) else [70, 18])
                s["sketch"].append(sk(f"chinh{n}-{len(s['sketch'])}", "text",
                                      [[_clip(at[0] + 7, 6, 94), _clip(at[1] - 9, 6, 74)]], "gold", word, t))
            else:
                self.gaps.append(f"line {n}: screen words {t!r}: no table says how to show them")
        if "✕" in QUOTED.sub("", dek) and not any(x.get("style") == "red" for x in s["sketch"]):
            self.cross(s, row, world, word, dek)
        if "galatfahmi" in kaam and "soch" in dek.lower() and not any(x["id"].startswith("galat") for x in s["sketch"]) and \
                str(row.get("kriya")) != "tootna":
            self.thought(s, "", row, world, word)
        year = re.search(r"\b(1[5-9]\d\d|20\d\d)\s+ka\s+nishaan", dek)
        if year and not any(p.get("card") for p in s["pins"]):
            # "1961 ka nishaan; ... naam ka label": a card with the year and a spoken name, since a year in digits alone
            # is not what the voice says (job cf5r's review: lines 14 and 19 had no year and no name)
            persons = {k for k, v in self.vastu.items() if re.search(r"\b(sir|bol)", norm(v.get("hilte_hisse"))) or re.search(
                r"\b(insaan|vaigyanik|aadmi|aurat|ladk\w*|log|scientist|bachch\w*)", norm(v.get("asli_shakal")) + " " +
                norm(v.get("asli_naap")))}
            who = next((c for c in row.get("cheezein") or [] if norm(c) in persons and spoken(text, c)), "")
            said = next((q["text"] for q in quoted(dek) if spoken(text, q["text"])), "")
            label = f"{who} · {year.group(1)}" if who else (f"{year.group(1)} · {said}" if said else "")
            if label:
                s["pins"].append({"label": label, "x": CARD_AT, "y": CARD_Y, "card": True, "bubble": False})
                s["pins"] = [p for p in s["pins"] if p.get("card") or norm(p["label"]) not in (norm(who), norm(said))]
        self.har_ek(s, row, world, word)
        if "kahani" in kaam and "soch ka badal" in dek.lower():
            self.cloud(s, row, world, word, dek)
        elif re.search(r"(?i)\bteer\b", QUOTED.sub("", dek)) and not any(x["kind"] == "arrow" for x in s["sketch"]) \
                and FROM_TO.search(dek) and str(row.get("kriya")) not in ("tootna", "mitna"):
            self.teer(s, row, world, word, "", dek)
        if "✓" in dek and not any("✓" in str(x.get("text")) for x in s["sketch"]):
            # the ✓ stands by what it judges: the thing the dekhna puts it by ("kagaz ke paas ... ✓"), else what the
            # line makes, on the word that says right (job cf5t's review: L18's ✓ on the man's arm before ATP was made,
            # L21's on Mitchell's shoulder)
            by = re.search(r"(\w+)\s+ke\s+paas\b[^;]*✓", dek)
            near = self.find_loose(world, by.group(1)) if by else []
            made = [o["to"] for r in s["reacts"] for o in r["outputs"] if o.get("to")]
            flown = [x["points"][0] for x in s["sketch"] if x["id"].startswith("likh") and x["kind"] == "text" and x.get("points")]
            if near:
                at = [near[0][0], near[0][1] - 12]
            elif by and flown:
                at = [flown[-1][0] + 2, flown[-1][1] - 8]     # by the word that flew onto it (job cf5s's review, L21)
            elif by and self.FLY.search(str(row.get("dekhna") or "")):
                at = [50, 30]                                  # set by the word that flies there, once it has landed
                self.tick_by_word = f"sahi{n}"
            elif made:
                at = [made[-1][0] - 8, made[-1][1] - 10]
            else:
                at = centre(placed) if placed else [50, 30]
                at = [at[0] + 10, at[1] - 14]
            for p in self.people(world) if world.get("people") else []:
                if math.hypot(at[0] - p["face"][0], at[1] - p["face"][1]) < 10:
                    at = [at[0] + (12 if at[0] >= p["face"][0] else -12), at[1]]
            right = RIGHT_WORD.search(text)
            when = on_word(text, right.group(1)) if right else word
            s["sketch"].append(sk(f"sahi{n}", "text", [[_clip(at[0]), _clip(at[1], 4, BAND_TOP)]], "gold", when, "✓"))
            if re.search(r"\b(test tube|flask|prayog ki)\b", dek):
                s["sketch"].append(dict(sk(f"sahi{n}f", "icon", [[_clip(at[0] - 6), _clip(at[1], 4, BAND_TOP)]], "ink",
                                           on_word(text, "prayog") or when), icon="flask", size=5))
        self.sides(s, row, world, text, word, dek)
        self.both_membranes(s, world, text, dek)
        if "kahani" in kaam:
            self.people_say(s, row, world, text, word, dek)
        if not s["pins"] and str(row.get("kriya")) in ("dikhna", "bas dikhana") and "kahani" not in kaam:
            persons = self.persons()
            before = {p.get("label") for p in getattr(self, "last_pins", [])}
            for c, ps in self.places(row, world):
                # a person is named by a card, never by a pin on the photo (job cf5t's review: L20's ring on Mitchell's
                # chest, its name left on his sweater)
                # a name the line before pinned is not pinned again (job cf5s's review: L39-40, "the same two pins
                # again, nothing new")
                if ps and spoken(text, c) and len(s["pins"]) < 2 and norm(c) not in persons and c not in before and \
                        norm(c) not in getattr(self, "worded", set()) and \
                        not any(norm(x.get("text")) == norm(c) for x in s["sketch"]):
                    at = [ps[0][0], ps[0][1] - 6]
                    poly = self.area_mark(world, c)
                    if poly:
                        # a place's name stands in it, and the place lights as a whole (job k7, L10: the name stood
                        # above the thin band, on the matrix)
                        self.light_area(s, row, poly, on_word(text, c) or word)
                        at = into(poly, at) if not in_poly(poly, at) else at
                    s["pins"].append({"label": c, "x": _clip(at[0], 3, 97), "y": _clip(at[1], 3, 76),
                                      "card": False, "bubble": False})

    def both_membranes(self, s: dict, world: dict, text: str, dek: str) -> None:
        """"Dono membranes ke beech ki patli jagah" (demo v2, L10 and L11): a space between two membranes is seen between
        them, so the close-up names both membranes, each where the eyes found it (job k16 named only the space)."""
        if not re.search(r"\bdono\s+membranes?\b", norm(text + " " + dek)):
            return
        at = (world or {}).get("at") or {}
        two = [(k, v) for k, v in at.items() if self.MEMBRANE.search(str(k)) and not re.search(r"(?i)beech|space|jagah", str(k))
               and isinstance(v, list) and len(v) == 2 and all(isinstance(c, (int, float)) for c in v)]
        if len(two) != 2:
            return
        have = {norm(p.get("label")) for p in list(self.shot_pins) + list(s["pins"])}
        for name, p in two:
            if norm(name) not in have:
                s["pins"].append({"label": name, "x": _clip(p[0], 3, 97), "y": _clip(p[1], 3, 76), "card": False,
                                  "bubble": False})

    def sides(self, s: dict, row: dict, world: dict, text: str, word: str, dek: str) -> None:
        """More on one side and less on the other (shape tulna, the dam's lesson put on the membrane): the thing crowds
        where the line says "bahut" or "zyada" and is a few where it says "thode" or "kam"; "dhalaan ki lakeer" draws
        the slope between them and "beech mein teer" an arrow from more to less."""
        low = norm(text + " " + dek)
        self.side_words(s, row, world, text)
        if "lakeer" in low and "dhalaan" in low and str(row.get("raasta") or "").strip():
            pts = [p for st in self.route(world, row.get("raasta")) for p in st["points"]]
            if len(pts) >= 2:                          # the slope drawn along the line's own raasta
                sid = f"dhal{row.get('n')}"
                s["sketch"] += [sk(sid, "line", [pts[0], pts[-1]], "red", word, hand=True),
                                sk(sid, "text", [[_clip((pts[0][0] + pts[-1][0]) / 2 + 4),
                                                  _clip((pts[0][1] + pts[-1][1]) / 2 - 4)]], "ink", word, "dhalaan")]
                return
        ends = self.from_to(world, dek) if "lakeer" in low and "dhalaan" in low else None
        if ends:                                       # "upar ke paani se neeche ke paani tak dhalaan jaisi lakeer"
            a, b = [_clip(ends[0][0], 2, 98), _clip(ends[0][1], 6, 80)], [_clip(ends[1][0], 2, 98), _clip(ends[1][1], 6, 80)]
            sid = f"dhal{row.get('n')}"
            # drawn on the word that names the difference (jobs cf5s's and cf5t's reviews: on "fark")
            word = on_word(text, "fark") or on_word(text, "farq") or word
            s["sketch"] += [sk(sid, "line", [a, b], "red", word, hand=True),
                            sk(sid, "text", [[_clip((a[0] + b[0]) / 2 + 4), _clip((a[1] + b[1]) / 2 - 4, 6, 80)]], "ink", word,
                               "dhalaan")]
            return
        if not re.search(r"\b(zyada|kam|bahut saare|thode|dhalaan)\b", low):
            return
        many = (self.find(world, "zyada wali taraf") or self.find(world, "zyada") or [None])[0]
        few = (self.find(world, "kam wali taraf") or self.find(world, "kam") or [None])[0]
        if many is None or few is None:
            return
        # the thing that crowds is the one the words say is many ("neeche bahut H⁺"), not the first of the line (job cf5:
        # the dam's water crowded the membrane on line 45, where the water had just turned into H⁺)
        said = [c for c in row.get("cheezein") or [] if actor(c) and re.search(
            r"\b(bahut|bahut saare|zyada|thode|thode-se)\s+" + re.escape(norm(c)) + r"(?![\w+])", low)]
        thing = next((actor(c) for c in said + list(row.get("cheezein") or []) if actor(c)), "")
        if thing and re.search(r"\bbahut saare\b", low) and re.search(r"\bthode", low):
            for at, count, other in ((many, 12, few), (few, 3, many)):
                # the crowd stays on its own side, away from the other (job cf5s's review: L45's loop ran into the lipid
                # bilayer) and above the subtitle band (job cf5t's review: L45's H⁺ ran into it at y 89)
                way = 1 if at[1] >= other[1] else -1
                loop = [[_clip(at[0] - 9), _clip(at[1] - 3 * way, 4, BAND_TOP)], [_clip(at[0] + 7), _clip(at[1] + 4 * way, 4, BAND_TOP)],
                        [_clip(at[0] - 5), _clip(at[1] + 9 * way, 4, BAND_TOP)], [_clip(at[0] - 9), _clip(at[1] - 3 * way, 4, BAND_TOP)]]
                s["moves"].append({"what": thing, "colour": COLOUR.get(thing, "gold"), "label": "", "points": loop,
                                   "count": count, "ms": 6000, "loop": True, "to": "", "by": "", "size": 0})
                # the side's word keeps off its crowd (kadam 3's rehearsal look: "thode-se" hid the few H⁺ of L45 for a
                # second): past the crowd's far edge, away from the other side, or beside it when that edge has no room
                xs, ys = [q[0] for q in loop], [q[1] for q in loop]
                for said in s["sketch"]:
                    if said["kind"] != "text" or not str(said["id"]).startswith(f"taraf{row.get('n')}-"):
                        continue
                    x, y = said["points"][0]
                    half = 0.65 * len(said.get("text") or "") + 1.5
                    if not (min(xs) - half < x < max(xs) + half and min(ys) - 3.5 < y < max(ys) + 3.5):
                        continue
                    if way < 0 and min(ys) - 5.5 >= 6:
                        said["points"] = [[x, round(min(ys) - 5.5, 1)]]
                    elif way > 0 and max(ys) + 5.5 <= BAND_TOP - 4:
                        said["points"] = [[x, round(max(ys) + 5.5, 1)]]
                    else:
                        said["points"] = [[_clip(max(xs) + half + 2, 8, 92), _clip(at[1], 6, BAND_TOP - 4)]]
        if "dhalaan ki lakeer" in low or "lakeer" in low and "dhalaan" in low:
            sid = f"dhal{row.get('n')}"
            if abs(many[0] - few[0]) < 12:
                # more below and less above (the membrane lying flat): the difference is a height, a measure from
                # the crowded side to the sparse side, not a slope through the lipid (job cf5t's review, L46)
                x = _clip(min(many[0], few[0]) - 17, 6, 94)
                s["sketch"] += [sk(sid, "measure", [[x, _clip(many[1] + 1, 6, BAND_TOP)], [x, _clip(few[1] - 3, 6, BAND_TOP)]],
                                   "gold", on_word(text, "upar-neeche") or on_word(text, "fark") or word, hand=True),
                                sk(sid, "text", [[_clip(x + 7), _clip((many[1] + few[1]) / 2)]], "ink", word, "dhalaan")]
                return
            # a slope runs down from the side with more to the side with less (the golden's line 46: high on the
            # left, low on the right), never level
            # its ends stay on the picture, clear of the subtitle band (job cf5's notes: the dam's slope ran into it)
            top, bottom = [_clip(many[0] - 12, 2, 98), _clip(many[1] - 33, 6, 80)], [_clip(few[0] + 14, 2, 98), _clip(few[1] + 40, 6, 80)]
            mid = [(top[0] + bottom[0]) / 2, (top[1] + bottom[1]) / 2]
            # the word by its slope, clear of the names the player draws beside their points (job b3, L18: "dhalaan"
            # under the label of the pin "proton gradient")
            labels = [pin_label_box(q) for q in list(self.shot_pins) + list(s["pins"]) if not q.get("card")]
            tries = [[mid[0] + f * (bottom[0] - top[0]) + 5, mid[1] + f * (bottom[1] - top[1]) - 4]
                     for f in (0.0, -0.18, 0.18, -0.32, 0.32)]
            half = 0.65 * len("dhalaan") + 1.5
            spot = next((q for q in tries if not any(q[0] - half < b[2] and b[0] < q[0] + half and q[1] - 3.2 < b[3]
                                                     and b[1] < q[1] + 3.2 for b in labels)), tries[0])
            s["sketch"] += [sk(sid, "line", [top, bottom], "red", word, hand=True),
                            sk(sid, "text", [[_clip(spot[0]), _clip(spot[1])]], "ink", word, "dhalaan")]
        elif re.search(r"\bdhalaan\b", norm(text)) and "dhalaan" in norm(dek) and \
                not any(x["kind"] in ("line", "measure") for x in s["sketch"]) and abs(many[0] - few[0]) >= 12:
            # the line says "dhalaan" over a picture with a high side and a low side: the slope drawn along it, from
            # the high side down (job cf5t's review: L44's pahaad had DHALAAN written and no slope)
            s["sketch"].append(sk(f"dhal{row.get('n')}", "line", [[_clip(many[0]), _clip(many[1], 6, 80)],
                                                                 [_clip(few[0], 2, 98), _clip(few[1], 6, 80)]], "red",
                                  on_word(text, "dhalaan") or word, hand=True))
        if "beech mein teer" in low:
            ends = [(p["x"], p["y"]) for p in s["pins"] if not p["card"]][:2]
            if len(ends) == 2:
                s["sketch"].append(sk(f"teer{row.get('n')}", "arrow", [list(ends[0]), list(ends[1])], "gold", word, hand=True))

    def haalat_ka(self, w: dict, line: str) -> dict:
        """The world as its picture stands on this line: where a state (``chitra_haalat``) has a thing elsewhere, the line finds it there, with its outline there."""
        row = (w.get("haalat_at") or {}).get(self.khadi_haalat.get(line)) or {}
        if not row:
            return w
        gaye = {norm(k) for k in row.get("at") or {}}        # what stands elsewhere now is no more in the box it was cut from: a leaf that has dropped was ringed where it had been (an1-i, 2 January 2027)
        cut = {k: [q for q in w[k] if not {norm(q.get("name")), norm(q.get("id"))} & gaye] for k in ("parts", "hidden") if gaye and w.get(k)}
        return dict(w, at={**(w.get("at") or {}), **(row.get("at") or {})}, **cut, **({"areas": row["areas"]} if row.get("areas") else {}), **({"ruka": 1} if row.get("ruka") else {}))

    def side_words(self, s: dict, row: dict, world: dict, text: str) -> None:
        """The line's own words for the two sides ("ek taraf zyada aur ek taraf kam", "bahut saare H⁺ ... thode-se")
        written where each side is, on its word, once a shot, unless an arrow "zyada → kam" already says it (job cf5t's
        review: L43 and L45 said the two sides and showed neither)."""
        if self.sides_here or str(row.get("dekhna") or "").strip() and not re.search(r"(?i)\b(taraf|side|zyada|kam|bahut|thod[eai]|bheed|lakeer|dhalaan)\b", str(row["dekhna"])):
            return                                      # the form asks for no two sides here: "asar zyada paudhe par ... photosynthesis par kam" is no more and less of a thing, and both words stood in the air for five lines (11.10.4, 1 January 2027)
        shown = [v[2] for v in getattr(self, "texts_here", {}).values()] + [x.get("text") or "" for x in s["sketch"]]
        if any("→" in t for t in shown):
            return
        many_w = re.search(r"(?i)\b(bahut saare\s+[\w⁺]+|bahut saare|zyada)(?![\w⁺])", text)
        few_w = re.search(r"(?i)\b(thode-se|thode|kam)\b", text)
        if not many_w or not few_w:
            return
        many = (self.find(world, "zyada wali taraf") or self.find(world, "zyada") or [None])[0]
        few = (self.find(world, "kam wali taraf") or self.find(world, "kam") or [None])[0]
        if many is None or few is None:
            return
        n = row.get("n")
        for k, (m, at) in enumerate(((many_w, many), (few_w, few))):
            said = m.group(1)
            s["sketch"].append(sk(f"taraf{n}-{k}", "text", [[_clip(at[0], 8, 92), _clip(at[1] - 8, 6, BAND_TOP - 4)]], "gold",
                                  on_word(text, said.split()[0]) or said.split()[0], said))
        self.sides_here = True

    def people_say(self, s: dict, row: dict, world: dict, text: str, word: str, dek: str) -> None:
        """A story's people speak (sawaal-suchi kahani): what the line says someone said ("unhone kaha ki ...") in a
        bubble at their mouth; else, when the writer quoted nothing for them, the golden's few words for a new idea,
        a prize or a crowd's doubt, with their voices after the teacher's line."""
        if any(x.get("kind") == "bubble" for x in s["sketch"]):
            return
        people = self.people(world) or []
        said = SAID.search(text)
        lines = []
        if said:
            words_ = said.group(1).strip().split()[-5:]
            lines = [" ".join(words_)[:1].upper() + " ".join(words_)[1:] + "!"]
        else:
            for pattern, says, sound in REACTIONS:
                if pattern.search(text) or pattern.search(dek):
                    lines = list(says)
                    if sound and sound not in [x["kind"] for x in s["sounds"]]:
                        s["sounds"].append({"kind": sound, "on": word})
                    break
        said_lines = [l for l in lines if l][:2]
        # the speakers are faces whose voice is known, so no voice is guessed (the eyes see a whole hall; the card says
        # whose voice a face is): a guessed voice gave a woman a man's voice (job cf5s's review, L17 and L19)
        # and a crowd's word comes from the crowd, not from the person the line is about (Mitchell does not say
        # "Bravo!" to himself)
        persons = self.persons()
        heroes = [ps[0] for c, ps in self.places(row, world) if ps and norm(c) in persons]
        crowd = [p for p in people if not any(math.hypot(p["face"][0] - h[0], p["face"][1] - h[1]) < 12 for h in heroes)] \
            if len(people) > len(said_lines) else people
        voiced = [p for p in crowd if p.get("voice")]
        pool = voiced if len(voiced) >= len(said_lines) else crowd
        for k, line in enumerate(said_lines):
            who = pool[-1 - k] if len(pool) > k else {"mouth": [60 - 30 * k, 40]}
            m = who["mouth"]
            s["sketch"].append(sk(f"bol{row.get('n')}-{k}", "bubble", [list(m), self.bubble_at(m, world, s, line)],
                                  "ink", "", line))
            s["voices"].append({"text": line, "who": voice_of(who, k, ("man", "woman2", "man2", "woman")), "on": ""})

    def bubble_at(self, mouth: list, world: dict, s: dict, text: str) -> list:
        """Where a speech bubble's body goes: the player reads a bubble as [mouth, body] (the golden: [[77, 38], [85, 9]]),
        so the body sits in clear space above and beside the head, off every face and earlier bubble of the line (job
        cf5r's review: code wrote [above the mouth, mouth], every body landed on the speaker's face)."""
        half = max(3.0, len(text) * 0.55 + 1.2)
        faces = [p.get("face") for p in world.get("people") or [] if p.get("face")]
        taken = [x["points"][1] for x in s["sketch"] if x["kind"] == "bubble" and len(x.get("points") or []) > 1]

        def clear(c):
            # the bubble's box keeps a face's width off every face (a crowded hall has many: the eyes see them all)
            x0, y0, x1, y1 = c[0] - half, c[1] - 2.5, c[0] + half, c[1] + 2.5
            return all(math.hypot(f[0] - min(max(f[0], x0), x1), f[1] - min(max(f[1], y0), y1)) > 8.5 for f in faces) and \
                all(abs(c[0] - b[0]) > half * 2 or abs(c[1] - b[1]) > 6 for b in taken)
        way = 1 if mouth[0] < 60 else -1
        tries = [(mouth[0] + way * dx, mouth[1] + dy) for dx, dy in
                 ((12, -16), (-12, -16), (16, -24), (-16, -24), (0, -28), (20, -8), (-20, -8), (24, -32), (-24, -32), (0, -36))]
        # then the picture's clear places, nearest the mouth first
        tries += sorted((tuple(q) for q in world.get("clear") or [] if isinstance(q, list) and len(q) == 2),
                        key=lambda q: math.hypot(q[0] - mouth[0], q[1] - mouth[1]))
        def room(c):                                    # how far the bubble's box stays from the nearest face
            x0, y0, x1, y1 = c[0] - half, c[1] - 2.5, c[0] + half, c[1] + 2.5
            return min([math.hypot(f[0] - min(max(f[0], x0), x1), f[1] - min(max(f[1], y0), y1)) for f in faces] or [99])
        best = None
        for x, y in tries:
            c = [round(_clip(x, half + 2, 98 - half), 1), round(_clip(y, 5, 80), 1)]
            if clear(c):
                return c
            if best is None or room(c) > room(best):
                best = c
        return best                                     # nowhere fully clear: the place that covers least

    def label(self, s: dict, t: str, q: dict, row: dict, world: dict, text: str, k: int, end: int = -1) -> None:
        """A label stands at the thing it names, or at the side the dekhna says ("ek taraf ... doosri taraf ..."); a pair
        ("Zyada" aur "Kam") stands at the two ends of what the line measures or spreads over."""
        if q.get("khula") and not self.chup:                         # words after a colon are words ("dharti par sabse zyada protein"): the eyes are not sent to look for them, and no picture is ordered anew for them
            self.chup = True
            try:
                return self.label(s, t, q, row, world, text, k, end)
            finally:
                self.chup = False
        before = q["before"].lower()
        if not spoken(text, t):
            self.gaps.append(f"line {row.get('n')}: label {t!r} is not said in the line")
            return
        on_thing = re.search(r"((?:\w+\s+){0,2}\w+)\s+par\s+label\s*$", before)
        written = re.match(r"[\"“”']\s+likh", str(row.get("dekhna") or "")[q["end"] - 1:q["end"] + 8])
        if on_thing or written:
            # "akele proton par label 'H⁺'", "'positive charge' likha aaye": written on the picture by the thing, not
            # a pin ringing an empty spot (job cf5t's review, L28)
            thing = []
            if on_thing:
                # "chikni bahari membrane par label 'bahar wali'": the bahari membrane, not any membrane (job k13, L9:
                # the map's plain "membrane" stood in the matrix, and the outer membrane's words with it)
                said = on_thing.group(1).split()
                thing = next((got for k in range(len(said), 0, -1) for got in [self.find_loose(world, " ".join(said[-k:]))]
                              if got), [])
            # the label's own point in the map, when it is by the thing (a kit thing's name moves with it: never)
            own = [q for q in (self.find(world, t) if thing and not actor(t) else [])
                   if math.hypot(q[0] - thing[0][0], q[1] - thing[0][1]) <= 30]
            spot = list(own[0]) if own else [thing[0][0], thing[0][1] + 11] if thing else (self.find(world, t) or [None])[0]
            wall = bool(thing) and bool(self.MEMBRANE.search(on_thing.group(1).split()[-1]))
            skin = self.skin_at(world, thing[0]) if wall else []
            if wall and not skin and not own:
                # a wall with no closed space by it (the mitochondrion's outer membrane at the picture's rim): its words
                # stand on its outer side, away from the picture's middle, not in the space it walls (job k13, L9)
                d = math.hypot(thing[0][0] - 50, thing[0][1] - 45) or 1.0
                spot = [thing[0][0] + 8 * (thing[0][0] - 50) / d, thing[0][1] + 8 * (thing[0][1] - 45) / d]
                if not (12 <= spot[1] <= BAND_TOP - 6 and 10 <= spot[0] <= 90):
                    # no room outside it by the frame's edge (job k14, L9: "bahar wali" went off the top when the camera
                    # leaned in): just inside it instead
                    spot = [thing[0][0] - 6 * (thing[0][0] - 50) / d, thing[0][1] - 6 * (thing[0][1] - 45) / d]
            if skin:
                # "gubbare ki jhilli par label 'thylakoid membrane'": the skin itself lights, and the words stand just
                # outside it by the named spot (job k7, L5: the words were written on the water below the balloon)
                self.light_area(s, row, skin, on_word(text, t) or "", edge=True)
                cx, cy = sum(q[0] for q in skin) / len(skin), sum(q[1] for q in skin) / len(skin)
                d = math.hypot(thing[0][0] - cx, thing[0][1] - cy) or 1.0
                spot = [thing[0][0] + 7 * (thing[0][0] - cx) / d, thing[0][1] + 7 * (thing[0][1] - cy) / d]
            if spot is None:
                # no place of its own in the map: under the line's first thing, below what is written there already
                first = next((ps[0] for _, ps in self.places(row, world) if ps), None)
                used = len([x for x in s["sketch"] if x["kind"] == "text"])
                spot = [first[0], first[1] + 11 + 8 * used] if first else None
            if spot:
                s["sketch"].append(sk(f"likh{row.get('n')}-{k}", "text", [[_clip(spot[0], 8, 92), _clip(spot[1], 6, BAND_TOP - 4)]],
                                      "gold", on_word(text, t) or "", t))
                if thing:
                    s["sketch"][-1]["_to"] = [round(thing[0][0], 1), round(thing[0][1], 1)]
                if skin:
                    s["sketch"][-1]["_skin"] = skin      # it moves only along the skin's outside (job k8, L5)
                return
        group = self.find(world, t) if not actor(t) else []
        if len(group) >= 3:
            xs, ys = [p[0] for p in group], [p[1] for p in group]
            if max(max(xs) - min(xs), max(ys) - min(ys)) >= 15:
                # a name for a chain of parts (the ETS: four proteins) is written once over all of them, with a bracket,
                # not as a pin on the first (Claude's demo v2 against job k14, L12)
                if max(xs) - min(xs) >= max(ys) - min(ys):
                    y = _clip(min(ys) - 10, 8, BAND_TOP - 8)
                    bracket = [[min(xs) - 3, y + 3], [min(xs) - 3, y], [max(xs) + 3, y], [max(xs) + 3, y + 3]]
                    spot = [sum(xs) / len(xs), y - 4]
                else:
                    x = _clip(min(xs) - 8, 6, 94)
                    bracket = [[x + 3, min(ys) - 3], [x, min(ys) - 3], [x, max(ys) + 3], [x + 3, max(ys) + 3]]
                    spot = [x - 0.65 * len(t) - 2, sum(ys) / len(ys)]
                word = on_word(text, t) or ""
                s["sketch"].append(sk(f"gut{row.get('n')}-{k}", "line", bracket, "gold", word))
                s["sketch"].append(sk(f"likh{row.get('n')}-{k}", "text", [[_clip(spot[0], 8, 92), _clip(spot[1], 6, BAND_TOP - 4)]],
                                      "gold", word, t))
                s["sketch"][-1]["keep"] = True
                return
        at = (self.find(world, t) or [None])[0]
        levels = list((world.get("levels") or {}).values())
        if at is None and end >= 0 and len(levels) >= 2:
            at = [24 if end == 0 else 80, levels[end] + (6 if end == 0 else -4)]
        if at is None and ("ek taraf" in before[-24:] or "doosri taraf" in before[-24:] or "doosri" in before[-12:]):
            other = "doosri" in before[-24:]
            side = (self.find(world, "kam wali taraf" if other else "zyada wali taraf") or [[80 if other else 16, 8]])[0]
            at = [side[0], 8]
        if at is None:
            at = next((ps[0] for _, ps in self.places(row, world) if ps), [20 + 55 * (k % 2), 40])
        if any(math.hypot(p["x"] - at[0], p["y"] - at[1]) < studio_film.PIN_GAP for p in s["pins"] if not p["card"]):
            at = [at[0], at[1] + 10]
        poly = self.area_mark(world, t) if str(row.get("kriya") or "") in ("dikhna", "chamakna") else []
        wall = next((c for c in row.get("cheezein") or [] if self.MEMBRANE.search(str(c)) and norm(t) in norm(c)), "")
        if poly and wall and self.area_share(world, poly) < RAGGED_SHARE and _solid(poly) < RAGGED_SOLID:
            # a membrane's short name ("andar wali" for "Andar wali membrane") on a small ragged piece the eyes grew is
            # not the membrane: its name stands alone (job k14, L9: a jagged gold scrap of one crista lit as the inner
            # membrane). Its whole line, as Claude's demo v2 drew it, is the edge of the space it walls, cut whole: on
            # k14 SAM from the "andar wali" point cut one fold and its edge ran straight across the matrix (not kept);
            # on k16 the eyes' SAM cut the matrix with its cristae from the matrix's own point, and that edge is the line
            poly, walled = self.walled_space(world, wall), True
        else:
            walled = False
        if poly:
            # a place named on a showing line lights as a whole, and its name stands in it (job k7, L10: the name
            # "Intermembrane space" stood on the matrix while the thin band beside it stayed dark); a membrane drawn as
            # the edge of the space it walls lights as that edge only, never as the space
            self.light_area(s, row, poly, on_word(text, t) or "", edge=walled)
            at = into(poly, at)
        s["pins"].append({"label": t, "x": _clip(at[0], 3, 97), "y": _clip(at[1], 3, 76), "card": False, "bubble": False})

    WALLS = {"andar": "matrix", "inner": "matrix", "bhitari": "matrix", "thylakoid": "lumen"}

    def walled_space(self, world: dict, wall: str) -> list:
        """The space a membrane walls, cut whole by SAM from that space's own point: its edge is the membrane's line
        (demo v2 L9 outlined the inner membrane, cristae and all). [] when the eyes have no clean cut: a SAM area of 5 to
        50 % of the picture holding the space's point, solid enough (WALLED_SOLID) that its edge follows the membrane.
        On job k16 the matrix's cut (solidity 0.79) ran straight across the tops of the cristae: drawn, it looked like a
        mistake, so it is not drawn and L9 keeps its name only."""
        key = next((space for w, space in self.WALLS.items() if re.search(rf"\b{w}", norm(wall))), "")
        point = next((v for k, v in ((world or {}).get("at") or {}).items() if norm(k) == key and isinstance(v, list)
                      and len(v) == 2), None) if key else None
        if point is None:
            return []
        best = None
        for a in ((world or {}).get("areas") or {}).values():
            poly = list((a or {}).get("poly") or [])
            share = float((a or {}).get("share") or 0)
            if (a or {}).get("by") == "sam" and len(poly) >= 3 and 5 <= share <= 50 and in_poly(poly, point) and \
                    _solid(poly) >= WALLED_SOLID and (best is None or share < best[0]):
                best = (share, poly)
        return best[1] if best else []

    def never(self, s: dict, row: dict, world: dict, word: str, t: str) -> None:
        """A claim that something never happens (daava): a red line from one thing to the other, crossed, and the
        writer's words under it (vyakaran 2)."""
        ps = [ps[0] for _, ps in self.places(row, world) if ps]
        if len(ps) < 2:
            self.gaps.append(f"line {row.get('n')}: claim {t!r} needs two things in the picture")
            return
        a, b = ps[0], ps[-1]
        mid = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]
        sid = f"kabhi{row.get('n')}"
        s["sketch"] += [sk(sid, "line", [a, mid, b], "red", word),
                        sk(sid, "line", [[mid[0] - 2.5, mid[1] - 3], [mid[0] + 2.5, mid[1] + 3]], "red", word),
                        sk(sid, "line", [[mid[0] + 2.5, mid[1] - 3], [mid[0] - 2.5, mid[1] + 3]], "red", word),
                        sk(sid, "text", [[mid[0], _clip(mid[1] + 8)]], "red", word, t)]

    def forward(self, s: dict, row: dict, world: dict, word: str, questions: list) -> None:
        """A pointer forward (ishaara, vyakaran 3): a branching arrow on empty space, each branch a question; the
        questions stay on the board."""
        sid = f"naksha{row.get('n')}"
        dek = norm(row.get("dekhna"))
        # it starts at the thing the dekhna starts it from ("ATP ke nishaan se khaali jagah ki taraf teer"), else at the left
        start = next((ps[0] for c, ps in self.places(row, world) if ps and norm(c) and re.search(
            r"(?<!\w)" + re.escape(norm(c).split()[-1]) + r"(?!\w)[^;]{0,48}\bteer", dek)), None)
        if start is None:
            x0, y0, way, scale = 6.0, 24.0, 1, 1.0
        else:
            def crowd(way_):
                # the picture's named things on that side, near the arrow's height (job cf5t's review: L6's arrow
                # pointed left onto PC and PS I, as if PC were the answer)
                lo, hi = sorted((start[0], start[0] + 40 * way_))
                pts = {(round(p[0]), round(p[1])) for k, v in (world.get("at") or {}).items()
                       if not re.search(r"(?i)\b(zyada|kam|taraf|kona)\b", k) for p in points_of(v)}
                return sum(1 for p in pts
                           if lo + 3 < p[0] < hi and abs(p[1] - start[1]) < 22 and math.hypot(p[0] - start[0], p[1] - start[1]) > 4)
            way = 1 if start[0] < 60 else -1
            if crowd(-way) < crowd(way):
                way = -way
            x0, y0 = _clip(start[0] + 4 * way, 4, 96), _clip(start[1], 16, 60)
            room = (96 - x0) if way > 0 else (x0 - 4)
            scale = max(0.45, min(1.0, room / 36))
        x1 = _clip(x0 + 14 * scale * way, 4, 96)
        s["sketch"].append(sk(sid, "arrow", [[x0, y0], [x1, y0]], "gold", word))
        for k, q in enumerate(questions[:3]):
            y = _clip(y0 - 8 + 14 * k, 6, 80)
            tip = _clip(x1 + 12 * scale * way, 4, 96)
            s["sketch"].append(sk(sid, "arrow", [[x1, y0], [tip, y]], "gold", word))
            s["sketch"].append(sk(sid, "text", [[_clip(tip + (5 if scale < 1 else 10) * way, 8, 92), y]], "gold", word, q))
        s["board"]["add"] += questions[:3]

    def teer_raah(self, s: dict, row: dict, world: dict, word: str) -> bool:
        """What goes along the road of this line is the arrow itself ("Chakkar ka teer: carboxylation → reduction"; "samudra → samudra"): it is drawn leg by leg. A road that comes back to where it began is a round: when the line names no
        more of it, its stations are those that the other lines of this picture lead through, and every leg bows outwards, so that a round is seen and not a road there and back (11.7.2, 31 December 2026)."""
        things = [str(c) for c in row.get("cheezein") or []]
        if not things or not re.search(r"(?i)\bteer\b", things[0]):
            return False
        legs = lambda way: [[re.sub(r"(?i)\(soch mein\)|\bwapas\b", "", x).strip() for x in re.split(r"→|->", re.sub(r"^[\w ]{1,16}:\s*", "", st.strip())) if x.strip()] for st in re.split(r"[;|]", str(way or "")) if st.strip()]
        drawn = 0
        for names in legs(row.get("raasta")):
            ring = len(names) > 1 and norm(names[0]) == norm(names[-1])
            if ring and len({norm(x) for x in names}) < 3:
                aage = {}
                for r in self.rows:
                    if norm(r.get("duniya")) == norm(row.get("duniya")):
                        for way in legs(r.get("raasta")):
                            for a, b in zip(way, way[1:]):
                                if norm(a) != norm(b) and self.find(world, a) and self.find(world, b):
                                    aage.setdefault(norm(a), b)
                got, at = [names[0]], norm(names[0])
                while at in aage and norm(aage[at]) not in {norm(x) for x in got}:
                    got.append(aage[at])
                    at = norm(aage[at])
                if len(got) < 3 or norm(aage.get(at, "")) != norm(names[0]):
                    continue                             # nobody has said how it goes round
                names = [*got, names[0]]
            pts = [self.find(world, x)[0] for x in names if self.find(world, x)]
            if len(pts) < 2:
                continue
            mid = centre(pts[:-1]) if ring else None
            for k, (a, b) in enumerate(zip(pts, pts[1:])):
                if math.hypot(a[0] - b[0], a[1] - b[1]) < 4:
                    continue
                way = [a, b]
                if mid:                                  # on the round that goes through the two, as far out as they lie
                    m = [(a[0] + b[0]) / 2 - mid[0], (a[1] + b[1]) / 2 - mid[1]]
                    far, now = (math.hypot(a[0] - mid[0], a[1] - mid[1]) + math.hypot(b[0] - mid[0], b[1] - mid[1])) / 2, math.hypot(*m)
                    if now > 1:
                        way = [a, [mid[0] + m[0] / now * far, mid[1] + m[1] / now * far], b]
                s["sketch"].append(sk(f"teer{row.get('n')}{'abcdefgh'[min(k, 7)]}", "arrow", [[_clip(p[0], 3, 97), _clip(p[1], 4, 82)] for p in way], "gold", word, hand=True))
                drawn += 1
        return drawn > 0

    SAB_MEIN = re.compile(r"\b(?:dono|teeno|chaaro|sabhi|har)\s+(\w{4,})")

    def har_ek(self, s: dict, row: dict, world: dict, word: str) -> bool:
        """The same round goes on in each of several things of the picture ("har hare paudhe mein yeh chakkar chalta hai, chahe woh C₃ ho ya C₄"): the sign of a round comes up at each, on the word that names it. True when the line says so and the picture
        has two of them or more, and no round of its own (an arrow was drawn from the wheat to the maize, as if the one gave it to the other: 11.7.2 e, 31 December 2026)."""
        dek, text = norm(row.get("dekhna")), self.text(row)
        m = self.SAB_MEIN.search(dek)
        if not m or not re.search(r"\b(?:chakkar|cycle)\b", dek) or self.find(world, "chakkar") or any(x["id"].startswith("chakkar") for x in s["sketch"]):
            return bool(m) and any(x["id"].startswith("chakkar") for x in s["sketch"])
        stem = m.group(1)[:4]
        there = [(k, points_of(v)[0]) for k, v in (world.get("at") or {}).items() if points_of(v) and any(w.startswith(stem) for w in norm(k).split()) and not re.match(r"(?:dono|teeno|chaaro|sabhi|har)\b", norm(k))]
        if len(there) < 2:
            return False
        for k, (name, at) in enumerate(there):
            mine = next((w for w in name.split() if not norm(w).startswith(stem) and spoken(text, w)), "")
            s["sketch"].append(dict(sk(f"chakkar{row.get('n')}{'abcdefgh'[min(k, 7)]}", "icon", [[_clip(at[0], 6, 94), _clip(at[1] - 20, 8, 70)]], "gold", mine or word), icon="refresh-cw", size=7))
        return True

    def teer(self, s: dict, row: dict, world: dict, word: str, t: str, dek: str) -> None:
        """An arrow the dekhna asks for, between the ends it names: zyada → kam when its words say so ("teer 'zyada →
        kam'"), else along the line's raasta ("ulte teer par '?'": the raasta already runs the reverse way), else "X se Y
        tak", else the line's first and last things; a "soch" or "halka" teer is a thought, broken when the idea is
        (job cf5: L8's thought arrow was drawn zyada → kam, L35's reverse arrow the forward way)."""
        n, low = row.get("n"), norm(dek)
        if self.SHRINK.search(dek) and self.TOWARD.search(dek):
            return                    # the arrow from a picture shrunk into its corner (``shrink_away``)
        if self.har_ek(s, row, world, word):
            return                    # "from both plants to this one cycle" is no arrow from the one plant to the other
        here = norm(row.get("duniya"))
        sid = f"teer{n}"
        thought = bool(re.search(r"\bsoch\b[^;]{0,14}\bteer|\bhalk[aie]\b[^;]{0,24}\bteer", low))
        a = b = None
        head = ""                      # the thing the arrow points at, by name, when the words name it
        if re.search(r"(?i)\b(zyada|kam)\b", t):
            a, b = (self.find(world, "zyada") or self.find(world, "zyada wali taraf") or [[20, 50]])[0], \
                (self.find(world, "kam") or self.find(world, "kam wali taraf") or [[75, 30]])[0]
        said = norm(self.text(row))
        if a is None and re.search(r"\bult[aei]\b", low) and re.search(r"\bkam\b.{0,30}\bse\b.{0,30}\bzyada\b", said):
            few, many = (self.find(world, "kam") or [None])[0], (self.find(world, "zyada") or [None])[0]
            if few and many:
                # "kam wali jagah se zyada wali jagah": from the less side's place to the more side's, not from a
                # corner of the room (job cf5s's review: the reverse arrow came from beyond her head)
                a, b = few, many
        if a is None and str(row.get("raasta") or "").strip():
            pts = next((st["points"] for st in self.route(world, row.get("raasta")) if len(st["points"]) >= 2), [])
            if pts:
                a = pts[0]
                b = max(pts, key=lambda p: math.hypot(p[0] - a[0], p[1] - a[1]))
        toward = re.search(r"\bteer\s+((?:[\w⁺]+\s){0,2}?[\w⁺]+)\s+ki\s+(?:or|taraf|disha)\b", low)
        if a is None and toward:
            # "teer lumen ki or": from the line's first thing to that side, into its area where the eyes found one
            # (job k7, L29: the arrow ran along the membrane to its name instead of down into the lumen)
            side = toward.group(1)
            got = self.find_loose(world, side)
            first = next((ps[0] for c, ps in self.places(row, world) if ps and bare(c) != bare(side)), None)
            if got and first:
                a, head = first, side
                poly = area_of(world, side) or next((area_of(world, c) for c in row.get("cheezein") or []
                                                     if bare(c) == bare(side)), [])
                if poly:
                    cy = sum(q[1] for q in poly) / len(poly)
                    b = into(poly, [first[0], min(cy, first[1] + 22) if cy > first[1] else max(cy, first[1] - 22)])
                else:
                    b = got[0]
        if a is None:
            ends = self.from_to(world, dek)
            if ends:
                a, b, head = ends[0], ends[1], ends[3]
                on = re.match(r"(?i)\s*(.+?)\s+par\s+\S", ends[2])
                board = self.find_loose(world, on.group(1)) if on else []
                if board and math.hypot(a[0] - board[0][0], a[1] - board[0][1]) > 25:
                    # the arrow is drawn on the board: it starts on the board, not at a thing of the same name across
                    # the room (job cf5s's review: from the table model across Mitchell's face)
                    a = board[0]
        if a is None:
            placed = [(c, ps[0]) for c, ps in self.places(row, world) if ps]
            if len(placed) >= 2:
                a, b, head = placed[0][1], placed[-1][1], placed[-1][0]
        if a is None and re.search(r"\b(zyada|kam)\b", low):
            many, few = (self.find(world, "zyada") or [None])[0], (self.find(world, "kam") or [None])[0]
            if many and few:
                a, b = many, few
        if a is None or b is None:
            self.gaps.append(f"line {n}: teer {t!r}, but no two ends for it in the map of {row.get('duniya')!r}")
            return
        if re.search(r"\bult[aei]\b", low) and re.search(r"(?i)\b(zyada|kam)\b", t) and not str(row.get("raasta") or "").strip():
            a, b = b, a                                # "ulta teer" between more and less: from less to more
        a, b = [_clip(a[0]), _clip(a[1], 4, 82)], [_clip(b[0]), _clip(b[1], 4, 82)]
        style = "thought" if thought else "gold"
        sign = ("arrow", round(a[0]), round(a[1]), round(b[0]), round(b[1]), t)
        if sign in self.drawn_here:
            return              # already on this picture: not drawn again (job cf5t's review: L33 repeated L30's arrow)
        self.drawn_here.add(sign)
        s["sketch"].append(sk(sid, "arrow", [a, b], style, word, hand=True))
        if t:
            # its words sit by its middle ("ulte teer par '?'": job cf5t's review, the "?" stood off at the top)
            at = [_clip((a[0] + b[0]) / 2), _clip((a[1] + b[1]) / 2 - 4.5)]
            s["sketch"].append(sk(sid, "text", [at], style, word, t))
            self.drawn_here.add(("at", at[0], at[1]))
        painted = {actor(x) or norm(x) for x in world.get("painted") or []}
        if head and actor(head) and actor(head) not in painted and not part_of(world, head) and not thought \
                and not any(actor(m["what"]) == actor(head) for m in s["moves"]) and not s["reacts"]:
            # an arrow to a thing the picture does not paint points at nothing: the thing's name is written at its head
            # (job cf5t's review: L16's chalk arrow ended on an empty patch of the board)
            style_head = "chalk" if re.search(r"\b(blackboard|board|chalk)\b", low) else "gold"
            s["sketch"].append(sk(f"naam{n}", "text", [[_clip(b[0] + 1.5), _clip(b[1] - 4.5)]], style_head,
                                  on_word(self.text(row), head) or word, str(head).strip()))
        self.arrow_pts[sid] = (a, b)
        self.arrows[here] = sid
        if thought:
            self.thoughts.setdefault(here, []).append(sid)

    SIRF = re.compile(r"(?i)\bsirf\s+(.{2,34}?)(?=\s+(?:se|mein|par|ko|ke|ka|ki|hi|tak)\b|\s*[,;.]|$)")

    def thought(self, s: dict, t: str, row: dict, world: dict, word: str) -> None:
        """A wrong idea drawn faint, as people think it (kaam galatfahmi): steps along the raasta the line names."""
        pts = [p for st in self.route(world, row.get("raasta") or "") for p in st["points"]]
        sid = f"galat{row.get('n')}"
        if getattr(self, "needled", None) == row.get("n"):
            return              # its needle is drawn (``needles``): job b1, L24 drew a second thought along it
        if world.get("at") and self.thoughts.get(norm(row.get("duniya"))):
            return              # one wrong idea drawn at a time (job cf5t's review: a dashed staircase over L8's arrow)
        if len(pts) < 2:
            only = self.SIRF.search(str(row.get("dekhna") or ""))
            seedhe = [only.group(1), re.sub(r"(\w)e\b", r"\1a", only.group(1))] if only and world.get("at") else []      # "sirf C₃ paudhe se": the picture calls it "C₃ paudha"
            at = next((got for name in seedhe if (got := find(world, name))), [])
            if at:                                   # "soch ke badal mein sirf C₃ paudhe se ...": the thought stands by the one thing that it is about, in words, until it is denied (11.7.2 a: nothing stood there, and then an empty cloud broke)
                x = _clip(at[0][0], 20, 80)
                top = 5 if at[0][1] > 34 else 38
                self.soch_at = [x, top + 8]
                s["sketch"] += [sk(sid, "cloud", [[x - 18, top], [x + 18, top + 15], [at[0][0], _clip(top + 24 if top < 30 else top - 4, 4, 76)]], "thought", word),
                                sk(sid, "text", [[x, top + 8]], "thought", word, f"sirf {seedhe[-1].strip()}")]
            if at or not world.get("at"):            # writing with no maps (needs): the thought still waits for its break
                self.thoughts.setdefault(norm(row.get("duniya")), []).append(sid)
            return
        s["sketch"].append(sk(sid, "steps", thin(pts), "thought", word, hand=True))
        if t:
            s["sketch"].append(sk(sid, "text", [[_clip(pts[0][0] + 4), _clip(pts[0][1] - 8)]], "thought", word, t))
        self.thoughts.setdefault(norm(row.get("duniya")), []).append(sid)

    def cloud(self, s: dict, row: dict, world: dict, word: str, dek: str) -> None:
        people = self.people(world) or [{"face": [50, 30]}]
        face = people[len(people) // 2]["face"]
        inside = re.search(r"\(([^)]+)\)", dek)
        said = inside.group(1) if inside else ""
        if not said:
            # "soch ka badal: electron se ADP tak seedha teer" -> "electron → ADP", in the writer's own words: a thought,
            # not an equation BIE would balance (job cf5: an empty cloud is a gap, Navin, 3 December)
            after = re.search(r"(?i)soch ka badal\s*:?\s*([^;]+)", dek)
            ends = FROM_TO.search(after.group(1)) if after else None
            if ends:
                said = f"{ends.group(1).strip()} → {ends.group(2).strip()}"
            elif after and ":" in after.group(0) and len(after.group(1).strip()) <= 28 and not KAHO.search(after.group(1)):      # "soch ka badal: RuBP ?": the thought itself, in a word or two
                said = after.group(1).strip()
        sid = f"soch{row.get('n')}"
        # the cloud keeps off the picture's cut parts and faint things (job cf5t's review: the cloud's tail sat on the
        # faint molecule): over the head, else to its left, else to its right
        boxes = [p["box"] for p in world.get("parts") or [] if p.get("box")]
        for x0, x1 in ((face[0] - 20, face[0] + 20), (face[0] - 46, face[0] - 10), (face[0] + 10, face[0] + 46)):
            x0, x1 = _clip(x0, 1, 99), _clip(x1, 1, 99)
            if x1 - x0 >= 24 and not any(x0 < b[2] and b[0] < x1 and 3 < b[3] and b[1] < 17 for b in boxes):
                break
        else:
            x0, x1 = _clip(face[0] - 20, 1, 99), _clip(face[0] + 20, 1, 99)
        # a little below the top edge, so it is not clipped (job cf5s's review, L11)
        s["sketch"].append(sk(sid, "cloud", [[x0, 3], [x1, 17], [face[0], _clip(face[1] - 8, 1, 99)]], "thought", word))
        if said:
            s["sketch"].append(sk(sid, "text", [[(x0 + x1) / 2, 10]], "thought", word, said))
        else:
            self.gaps.append(f"line {row.get('n')}: a thought cloud with nothing in it")

    def cross(self, s: dict, row: dict, world: dict, word: str, dek: str) -> None:
        """A ✕ on what it judges (job cf5t's review: "a mark with no named target falls on the line's first thing"):
        on the arrow the line breaks or takes away; on a small mark the dekhna names ("pankhe ke chhote nishaan par ✕",
        drawn as the almaari's icon in clear space); between two things that never touch ("electron aur ADP ke beech
        ✕", on a red line from where the one passes closest to the other); else on the thing it names."""
        n, low = row.get("n"), norm(dek)
        text = self.text(row)
        nahi = on_word(text, "nahi") or word
        gone = [u.get("id") for u in s["unsketch"] if u.get("id") in self.arrow_pts]
        if gone:
            a, b = self.arrow_pts[gone[0]]
            mid = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]
            s["sketch"].append(sk(f"cross{n}", "text", [[_clip(mid[0]), _clip(mid[1])]], "red", nahi, "✕"))
            return
        mark = re.search(r"(\w+)\s+ke\s+(?:chhot\w+\s+|halk\w+\s+)?nishaan\s+par\s+✕", low)
        icon = next((i for stem, i in MARK_ICON if mark and mark.group(1).startswith(stem)), "")
        if icon:
            taken = [p for _, ps in self.places(row, world) for p in ps] + \
                    [(p["x"], p["y"]) for p in self.shot_pins] + [v[1:3] for v in self.drawn_here if v[0] == "at"]
            spots = [p for p in world.get("clear") or [] if isinstance(p, list) and len(p) == 2] or [[50, 60]]
            at = max(spots, key=lambda p: min([math.hypot(p[0] - q[0], p[1] - q[1]) for q in taken] or [99]))
            sid = f"nishaan{n}"
            s["sketch"].append(dict(sk(sid, "icon", [[_clip(at[0]), _clip(at[1], 4, BAND_TOP)]], "ink", word), icon=icon, size=5))
            s["sketch"].append(sk(f"cross{n}", "text", [[_clip(at[0]), _clip(at[1], 4, BAND_TOP)]], "red", nahi, "✕"))
            return
        between = re.search(r"([\w⁺]+)\s+aur\s+([\w⁺]+)\s+ke\s+beech", low.split("✕")[0])
        if between:
            one, other = self.find(world, between.group(1)), self.find(world, between.group(2))
            road = [p for m in s["moves"] if not m.get("loop") and actor(m["what"]) == actor(between.group(1))
                    for p in m["points"]] or one
            if road and other:
                b = other[0]
                a = min(road, key=lambda p: math.hypot(p[0] - b[0], p[1] - b[1]))
                mid = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]
                sid = f"kabhi{n}"
                s["sketch"] += [sk(sid, "line", [a, b], "red", word, hand=True),
                                sk(f"cross{n}", "text", [[_clip(mid[0]), _clip(mid[1])]], "red", word, "✕")]
                said = next((q["text"] for q in quoted(dek) if spoken(text, q["text"])), "")
                if said:
                    s["sketch"].append(sk(sid + "t", "text", [[_clip(mid[0]), _clip(mid[1] + 7, 4, BAND_TOP)]], "red", word, said))
                return
        if "soch" in low and getattr(self, "soch_at", None):
            s["sketch"].append(sk(f"cross{n}", "text", [self.soch_at], "red", nahi, "✕"))
            self.soch_at = None
            return
        target = next((ps[0] for c, ps in self.places(row, world) if ps and norm(c)[:5] in norm(dek).split("✕")[0][-30:]),
                      None) or next((ps[0] for _, ps in self.places(row, world) if ps), [50, 40])
        s["sketch"].append(sk(f"cross{row.get('n')}", "text", [[_clip(target[0]), _clip(target[1] + 2)]], "red", word, "✕"))

    SPLIT = re.compile(r"[\"“”']([^\"“”']+)[\"“”']\s+(?:do tukdon mein|do hisson mein|beech se)\s+toot\w*(?:\s+kar)?:?\s*"
                       r"[\"“”']([^\"“”']+)[\"“”']\s+aur\s+[\"“”']([^\"“”']+)[\"“”']")
    FLY = re.compile(r"[\"“”']([^\"“”']+)[\"“”']\s+(?:ude|ud\s*kar|ud\s*ke|ud\s*jaaye)\s+(.+?)\s+par\b")
    JOIN = re.compile(r"[\"“”']([^\"“”']+)[\"“”']\s+aur\s+[\"“”']([^\"“”']+)[\"“”']\s+jud\s*kar")
    # "'ELECTROCHEMICAL' toot kar 'ELECTRO' lumen ke plus chinhon par aur 'CHEMICAL' H⁺ ki ginti par ude" (job b1, L31)
    SPLIT_FLY = re.compile(r"[\"“”']([^\"“”']+)[\"“”']\s+toot\w*(?:\s+kar)?\s+[\"“”']([^\"“”']+)[\"“”']\s+(.+?)\s+par\s+aur\s+"
                           r"[\"“”']([^\"“”']+)[\"“”']\s+(.+?)\s+par\s+(?:ude|ud\s*kar|ud\s*jaay\w*|ud\w*)")

    def band(self, row: dict, world: dict) -> tuple:
        """A long band the line names (the figure's High-Low patti): its outline and its two ends, the thick end first;
        ((), None, None) when the line names none."""
        for c in row.get("cheezein") or []:
            poly = area_of(world, c)
            if len(poly) < 3:
                continue
            xs, ys = [q[0] for q in poly], [q[1] for q in poly]
            w, h = max(xs) - min(xs), max(ys) - min(ys)
            if max(w, h) < 2.5 * max(0.5, min(w, h)):
                continue
            tall = h >= w
            lo, hi = (min(ys), max(ys)) if tall else (min(xs), max(xs))
            span = (hi - lo) / 4

            def width(a, b):
                got = [(q[0] if tall else q[1]) for q in poly if a <= (q[1] if tall else q[0]) <= b]
                return (max(got) - min(got)) if len(got) >= 2 else 0.0
            mid = (sum(xs) / len(xs)) if tall else (sum(ys) / len(ys))
            one = [mid, lo] if tall else [lo, mid]
            two = [mid, hi] if tall else [hi, mid]
            thick, thin = (one, two) if width(lo, lo + span) >= width(hi - span, hi) else (two, one)
            return poly, thick, thin
        return (), None, None

    def band_words(self, s: dict, row: dict, world: dict, text: str, word: str, t: str) -> bool:
        """Words on a band's ends (job b1, L28-L29: "uspar 'High Electrochemical Potential Gradient Low'"; "mota sira lumen
        ki taraf 'High', patla sira stroma ki taraf 'Low'"): "High" by the thick end, "Low" by the thin one, unless the
        dekhna puts them by a place; a title that runs High ... Low writes both ends and its middle words beside the
        band. Beside the band, never on it (it is the picture's own)."""
        poly, thick, thin = self.band(row, world)
        if not poly:
            return False
        dek, n = norm(row.get("dekhna")), row.get("n")
        xs = [q[0] for q in poly]
        right = max(xs) < 70
        side = (max(xs) + 2.0) if right else (min(xs) - 2.0)

        def end_for(word_: str):
            m = re.search(r"\b(mota|patla)\s+sira\s+([\w ]+?)\s+ki\s+(?:taraf|or)\s+['\"“”]" + re.escape(norm(word_)), dek)
            if m:
                return thick if m.group(1) == "mota" else thin
            return thick if re.match(r"(?i)high|zyada|ooncha", word_) else thin if re.match(r"(?i)low|kam|neecha", word_) else None

        def put(label: str, at, key: str):
            s["sketch"].append(sk(f"patti{n}-{key}", "text", [[_clip(side if right else side - len(label) * 1.1, 3, 92),
                                                                _clip(at[1], 6, BAND_TOP - 4)]], "gold",
                                  on_word(text, label.split()[0]) or word, label))
        self.worded = getattr(self, "worded", set()) | {norm(c) for c in row.get("cheezein") or [] if area_of(world, c) == list(poly)}
        words_ = t.split()
        if len(words_) >= 3 and end_for(words_[0]) and end_for(words_[-1]):
            put(words_[0], end_for(words_[0]), "a")
            put(words_[-1], end_for(words_[-1]), "z")
            # the title's middle words just inside the thin end, where the band leaves open space (job b2, L28: at the
            # band's middle they ran across the membrane and PS II)
            toward = 1 if thick[1] > thin[1] else -1
            # a full line's room from the end word, so the end word re-said on the next line stays where it was
            put(" ".join(words_[1:-1]), [thin[0], thin[1] + toward * 7.0], "m")
            return True
        at = end_for(t)
        if at is None:
            return False
        for (sid, _n, _k), v in list(getattr(self, "texts_here", {}).items()):
            if str(v[2]).strip().lower() == t.strip().lower() and sid.startswith("patti"):
                # already by its end on this picture (L28 wrote it): it comes again on its own word (L29 says it)
                s["unsketch"].append({"id": sid, "how": "fade", "on": ""})
        put(t, at, re.sub(r"[^a-z]", "", t.lower())[:6] or "w")
        return True

    def standing_words(self, s: dict) -> list:
        """The boxes (x0, y0, x1, y1) of the words earlier lines left standing on this picture, as the player draws
        them: centred on their point and kept inside the frame."""
        wiped = {u.get("id") for u in s["unsketch"]} | set(self.fading)
        out = []
        for (sid, _n, _k), (x, y, t) in getattr(self, "texts_here", {}).items():
            t = str(t or "").strip()
            if not t or sid in wiped:
                continue
            half = 0.55 * len(t) + 1.0
            x0 = min(max(2.0, float(x) - half), 98.0 - 2 * half)
            out.append((x0, float(y) - 2.8, x0 + 2 * half, float(y) + 2.8))
        return out

    def off_words(self, s: dict, a: list, b: list) -> tuple:
        """An arrow kept off the words standing on its picture (job b2 continued, 11 December 2026, L30-L33: the band's
        arrow ran through the band's own title, "Electrochemical Potential Gradient"): the end on a word's side stops
        short of it; when less than half the arrow would be left, it stands beside the words it crossed. Only for an
        arrow that stands beside something (the band's): an arrow between two named places keeps its ends (job cf5s,
        L35: "kam se zyada" must start at kam), and the look reports a word it crosses."""
        def at_end(q, d=3.0):              # a word where the arrow begins or ends names that end ("kam" → "zyada")
            return any(q[0] - d <= e[0] <= q[2] + d and q[1] - d <= e[1] <= q[3] + d for e in (a, b))
        boxes = [q for q in self.standing_words(s) if _crosses([a, b], q) and not at_end(q)]
        if not boxes:
            return a, b
        length = math.hypot(b[0] - a[0], b[1] - a[1]) or 1.0
        lo, hi = 0.0, 1.0                              # the part of a → b kept
        for q in boxes:
            inside = [k / 200 for k in range(201)
                      if q[0] - 1.5 <= a[0] + (b[0] - a[0]) * k / 200 <= q[2] + 1.5
                      and q[1] - 1.5 <= a[1] + (b[1] - a[1]) * k / 200 <= q[3] + 1.5]
            if not inside:
                continue
            if (inside[0] + inside[-1]) / 2 > 0.5:     # the word by the head: the head stops short of it
                hi = min(hi, inside[0] - 0.005)
            else:                                      # by the tail: the tail starts past it
                lo = max(lo, inside[-1] + 0.005)
        na = [a[0] + (b[0] - a[0]) * lo, a[1] + (b[1] - a[1]) * lo]
        nb = [a[0] + (b[0] - a[0]) * hi, a[1] + (b[1] - a[1]) * hi]
        if math.hypot(nb[0] - na[0], nb[1] - na[1]) >= 0.5 * length and not any(_crosses([na, nb], q) for q in boxes):
            return na, nb
        right = max(q[2] for q in boxes) + 2.5
        left = min(q[0] for q in boxes) - 2.5
        dx = right - min(a[0], b[0]) if right <= 97 else left - max(a[0], b[0])
        moved = [a[0] + dx, a[1]], [b[0] + dx, b[1]]
        if 3 <= moved[0][0] <= 97 and 3 <= moved[1][0] <= 97 and \
                not any(_crosses(list(moved), q) for q in self.standing_words(s)):
            return moved
        return a, b

    def arrow_line(self, s: dict, row: dict, world: dict, text: str, word: str) -> bool:
        """An arrow-and-force line whose dekhna draws an arrow along its road ("patti ke saath ek teer lumen se stroma ki
        taraf chale"; job b1, L30 moved an H⁺ the line never names): the arrow goes from the road's first place to its
        last, beside the band when the line names one. True when drawn."""
        dek = norm(row.get("dekhna"))
        if str(row.get("shape")) != "teer-bal" or not re.search(r"\bteer\b", dek) or "do teer" in dek:
            return False
        # the line names what goes: it goes (journey); a cut part of the picture too (job ph13d, 2.1d lines 20-21: the
        # ball the line rolls was drawn as two gold arrows, the ball never moved)
        if any((actor(c) or part_of(world, c)) and spoken(text, c) for c in row.get("cheezein") or []):
            return False
        stops = [st for st in self.route(world, row.get("raasta") or "") if len(st["points"]) >= 2]
        if not stops:
            return False
        a, b = stops[0]["points"][0], stops[0]["points"][-1]
        poly, thick, thin = self.band(row, world)
        if poly:
            near = lambda p, q: math.hypot(p[0] - q[0], p[1] - q[1])
            first, last = (thick, thin) if near(thick, a) + near(thin, b) <= near(thin, a) + near(thick, b) else (thin, thick)
            # beside the band, past its end words ("High", "Low" stand 2 beyond its edge; job b3, L30: the arrow 3 beside
            # the band's middle ran through them)
            xs_ = [q[0] for q in poly]
            x_ = max(xs_) + 8.0 if max(xs_) < 70 else min(xs_) - 8.0
            a, b = [x_, first[1]], [x_, last[1]]
        a, b = [_clip(a[0], 3, 97), _clip(a[1], 6, BAND_TOP - 4)], [_clip(b[0], 3, 97), _clip(b[1], 6, BAND_TOP - 4)]
        a, b = self.off_words(s, a, b)
        s["sketch"].append(sk(f"teer{row.get('n')}", "arrow", [a, b],
                              "gold", on_word(text, row.get("shabd") or "") or word, hand=True))
        return True

    def push(self, s: dict, row: dict, world: dict, text: str, word: str) -> bool:
        """Two forces that join into one push ("do teer, ek 'charge' ka ek 'ginti' ka, jud kar ek bada teer banein aur
        lumen ke H⁺ ko membrane ki taraf bahar dhakelein"; job b1, L33): two named arrows from the space toward its
        membrane, then one big arrow on the push's word, and the pushed things go to the membrane's face and come back
        (they cannot cross the bilayer: job b1's plan, item 2). True when drawn."""
        dek = norm(row.get("dekhna"))
        named = [q["text"] for q in quoted(str(row.get("dekhna") or ""))]
        if str(row.get("shape")) != "teer-bal" or not re.search(r"\bdo\s+teer\b", dek) or len(named) < 2 or \
                not re.search(r"\bdhakel|\bdhakk|\bpush", dek + " " + norm(text)):
            return False
        space = next((c for c in re.findall(r"(\w+)\s+ke\s+[\w+]+\s+ko\b", dek) if area_of(world, c)), "") or \
            next((k for k in (world.get("areas") or {}) if self.INSIDE.search(k) and k.lower() in dek), "")
        poly = area_of(world, space)
        here = (self.find(world, space) or [None])[0]
        if not poly or not here:
            return False
        here = here if in_poly(poly, here) else into(poly, here)
        up = _ray(poly, here, (0, -1)) or 8.0
        face = [here[0], here[1] - up + 1.2]
        n = row.get("n")
        first = on_word(text, row.get("shabd") or "") or word
        words = re.findall(r"[\w⁺₁₀ᵢ'-]+", text)
        standing = list(self.stay_ends) + [m["points"][-1] for m in s["moves"] if m.get("points")]
        words_here = [(v[0], v[1], 0.65 * len(str(v[2] or "")) + 1.5) for v in getattr(self, "texts_here", {}).values()]
        for k, (label, dx) in enumerate(zip(named[:2], (-11.0, 11.0))):
            when = words[min(k, len(words) - 1)] if words else first
            start = [_clip(here[0] + dx), _clip(here[1] + 6, 6, BAND_TOP - 4)]
            s["sketch"].append(sk(f"bal{n}-{k}", "arrow", [start, [_clip(face[0] + dx * 0.7), _clip(face[1] + 3, 6, BAND_TOP)]],
                                  "gold", when, "", hand=True))
            # each force named by where its arrow starts, clear of the space's own name at the membrane (job b2, L33:
            # "charge" at the arrow's head sat on "Lumen") and of the things standing in the space (the local look of
            # b3: "charge" below its arrow hid an H⁺ of the crowd)
            half = 0.65 * len(label) + 1.5
            out = -1 if dx < 0 else 1
            tries = [[start[0] + out * (half + 1.5), start[1]], [start[0], start[1] + 4.5],
                     [start[0] + out * (half + 1.5), start[1] + 4.5], [start[0] + out * (half + 1.5), start[1] - 4.5]]
            tries = [[_clip(q[0], half + 2, 98 - half), _clip(q[1], 6, BAND_TOP - 4)] for q in tries]
            spot = min(tries, key=lambda q: (sum(abs(q[0] - a) < half + 1.5 and abs(q[1] - b) < 4 for a, b in standing) +
                                             # and off the words earlier lines left (job b3, L33: "ginti" under CHEMICAL)
                                             sum(abs(q[0] - a) < half + h + 1 and abs(q[1] - b) < 6.5 for a, b, h in words_here),
                                             tries.index(q)))
            s["sketch"].append(sk(f"bal{n}-{k}t", "text", [spot], "gold", when, label))
            s["sketch"][-1]["keep"] = True      # set by its arrow's start: never moved with the arrow out of the space
            # (job b3, L33: moved off a mark, "ginti" took its arrow's start out of the lumen)
        s["unsketch"] += [{"id": f"bal{n}-{k}{e}", "how": "fade", "on": first} for k in range(2) for e in ("", "t")]
        s["sketch"].append(dict(sk(f"bal{n}", "arrow", [[_clip(here[0]), _clip(here[1] + 8, 6, BAND_TOP - 4)],
                                                        [_clip(face[0]), _clip(face[1] + 1.5, 6, BAND_TOP)]],
                                   "gold", first, "", hand=True), size=2))
        who = next((c for c in row.get("cheezein") or [] if actor(c)), "")
        if who:
            for k, dx in enumerate((-3.0, 0.0, 3.0)):
                s["moves"].append({"what": actor(who), "colour": COLOUR.get(actor(who), "gold"), "label": "",
                                   "points": [[_clip(here[0] + dx), _clip(here[1] + 2)], [_clip(face[0] + dx), _clip(face[1])],
                                              [_clip(here[0] + dx), _clip(here[1] + 2)]],
                                   "count": 1, "ms": 2400 + 200 * k, "loop": False,
                                   "to": "bahar" if spoken(text, "bahar") else "", "by": "", "size": 1.8})
        return True

    def word_life(self, s: dict, row: dict, world: dict, word: str) -> None:
        """Big words on a shot (vyakaran 12, 13): a word shown stays until the next line, which takes it away unless it
        splits it ("CHEMIOSMOTIC" do tukdon mein toote: "CHEMI" aur "OSMOTIC"), flies a part to where its meaning happens
        ("CHEMI" ude CF₁ ke sir par) or joins the parts into a new word (the golden's lines 20-26)."""
        dek = str(row.get("dekhna") or "")
        split, fly, join = self.SPLIT.search(dek), self.FLY.search(dek), self.JOIN.search(dek)
        new = [w for w in s["words"] if w["do"] == "show"]
        keep, left = set(), []
        words = re.findall(r"[\w⁺₁₀ᵢ'-]+", s["roman"])
        last = words[-1] if words else word
        both = self.SPLIT_FLY.search(dek)
        if both and not split:
            # the word breaks and each part flies onto what it means: written there, on the picture
            whole, a, place_a, b, place_b = (x.strip() for x in both.groups())
            s["words"] = [w for w in s["words"] if w["text"] not in (whole, a, b)]
            if whole not in self.on_screen:
                s["words"].insert(0, {"text": whole, "do": "show", "on": on_word(s["roman"], whole) or word, "x": 50,
                                      "y": 36, "parts": [], "to": [], "colour": ""})
            s["words"].append({"text": whole, "do": "split", "on": on_word(s["roman"], a) or word, "x": 50, "y": 36,
                               "parts": [a, b], "to": [], "colour": ""})
            first = None
            for part, place in ((a, place_a), (b, place_b)):
                thing = actor(place.split()[0]) if place.split() else ""
                ends = getattr(self, "stay_ends", [])
                at = (self.find(world, place) or [None])[0] or (centre(ends) if thing and ends else None) or \
                    (self.find_loose(world, place) or [None])[0] or ([first[0] + 14, first[1]] if first else [50, 40])
                inside = area_of(world, place.split()[0]) if place.split() else []
                if inside and not in_poly(inside, at):
                    at = into(inside, at)
                if first and math.hypot(at[0] - first[0], at[1] - first[1]) < 12:
                    at = [at[0] + 14, at[1]]
                first = first or at
                when = on_word(s["roman"], part) or word
                s["words"].append({"text": part, "do": "gone", "on": when, "x": 50, "y": 14, "parts": [], "to": [],
                                   "colour": ""})
                sid = f"likh{row.get('n')}-{re.sub(r'[^a-z]', '', part.lower())[:10]}"
                s["sketch"].append(sk(sid, "text", [[_clip(at[0], 8, 92), _clip(at[1] - 4, 6, 78)]], "gold", when, part))
                if inside:
                    # it stays in the space it flew to when it steps clear of a name (job b2, L31: ELECTRO stepped up
                    # off "Lumen" onto the membrane)
                    s["sketch"][-1]["_in"] = inside
                s["sketch"][-1]["_own"] = True     # on its own thing: never swapped to read left to right
                self.written[part] = sid
            self.on_screen = [t_ for t_ in self.on_screen if t_ != whole]
            return
        if split:
            whole, a, b = split.group(1), split.group(2), split.group(3)
            if whole not in self.on_screen:
                s["words"].insert(0, {"text": whole, "do": "show", "on": on_word(s["roman"], whole) or word, "x": 50,
                                      "y": 36, "parts": [], "to": [], "colour": ""})
            s["words"].append({"text": whole, "do": "split", "on": word, "x": 50, "y": 14, "parts": [a, b], "to": [],
                               "colour": ""})
            keep |= {whole}
        if fly:
            part, place = fly.group(1), fly.group(2)
            at = (self.find_loose(world, place) or [[50, 30]])[0]
            shown = [w for w in self.on_screen if isinstance(w, str)]
            parts_on = [p for w in self.on_screen if isinstance(w, tuple) for p in w]
            when = on_word(s["roman"], part) or word
            # it is written on its thing, on the picture: a screen word left beside the thing drifts off it when the
            # camera moves (job cf5r's review: CHEMI and OSMOTIC beside CF₁ and CF₀ on lines 23-25, ENERGY in mid-air)
            holder = next((w for w in shown if part in w.split() and w != part), None)
            if holder:          # a word of a phrase on screen ("CHEMIOSMOTIC HYPOTHESIS"): the phrase parts first
                s["words"].append({"text": holder, "do": "split", "on": when, "x": 50, "y": 14,
                                   "parts": holder.split(), "to": [], "colour": ""})
                keep |= {holder}
                left.append(tuple(holder.split()))
            if holder or part in shown or part in parts_on or (split and part in split.groups()[1:]):
                s["words"].append({"text": part, "do": "gone", "on": when, "x": 50, "y": 14, "parts": [], "to": [],
                                   "colour": ""})
            sid = f"likh{row.get('n')}-{re.sub(r'[^a-z]', '', part.lower())[:10]}"
            s["sketch"].append(sk(sid, "text", [[_clip(at[0], 8, 92), _clip(at[1] - 4, 6, 78)]], "gold", when, part))
            if actor(place) and actor(place) not in ("water",):
                self.fade_next.add(sid)       # a word on an electron goes when the electron goes on (job k6, L20-L26)
            if re.search(r"(?i)\b(membrane|deewaar|deewar|zameen|parda|board)\b", place):
                s["sketch"][-1]["along"] = True
            self.written[part] = sid
        split_parts = [p for w in self.on_screen if isinstance(w, tuple) for p in w]
        if join:            # "'CHEMI' aur 'OSMOTIC' jud kar ek shabd": the parts come together into the whole word
            a, b = join.group(1), join.group(2)
            s["words"].append({"text": a + b, "do": "join", "on": on_word(s["roman"], a + b) or word, "x": 50, "y": 14,
                               "parts": [a, b], "to": [], "colour": ""})
            s["unsketch"] += [{"id": self.written.pop(x), "how": "fade", "on": on_word(s["roman"], a + b) or word}
                              for x in (a, b) if x in self.written]
            self.on_screen = [w for w in self.on_screen if not (isinstance(w, tuple) and a in w)]
        elif new and split_parts and not split:          # a new word while a split's parts are on screen: they join into it
            for w in new:
                w.update(do="join", parts=list(split_parts))
        gone = [t for t in self.on_screen if isinstance(t, str) and t not in keep]
        s["words"] = [{"text": t, "do": "gone", "on": "", "x": 50, "y": 14, "parts": [], "to": [], "colour": ""}
                      for t in gone] + s["words"]
        on = [w["text"] for w in s["words"] if w["do"] in ("show", "join")
              or (w["do"] == "count" and not str(w["text"]).isdigit())]     # a labelled counter goes with its line
        if split:
            self.on_screen = [(split.group(2), split.group(3))] + [t for t in on if t != split.group(1)]
        elif fly:
            self.on_screen = [t for t in self.on_screen if isinstance(t, tuple)] + left + on
        else:
            self.on_screen = on

    # -- job k7's review (9 December 2026): words on their things, names by a thing, the exam mark, a comparison's table,
    # a question's empty road. Navin: "bahut si cheejen white akshar bade ya chhote screen par aane ke bharose chhod di
    # gayi hai"; the chhaya had asked for each of these, and the code showed the words in the air ------------------------
    ON_THING = re.compile(r"^[\"“”']\s*(?:(?:ud\s*kar|udkar|ude)\s+)?(?P<where>us\s+par|us\s+jagah\s+mein|usme|uske\s+upar|"
                          r"(?P<place>[\w⁺ ]{2,40}?)\s+(?:par|ke\s+beech|mein|ke\s+andar|ke\s+upar))\s*(?:aakar\s+)?"
                          r"(?:baith\w*|ruk\w*|aaye|faile|fail\w*|lage)?", re.I)
    WITH_MOVER = re.compile(r"^[\"“”']\s*(?:uske|us\s+ke|[\w⁺]+\s+ke)\s+saath\s+chal\w*", re.I)

    def referent(self, s: dict, row: dict, world: dict, phrase: str) -> tuple:
        """Where a word of the dekhna goes: "us"/"usme"/"us jagah" is the line's own thing (what moves on it, else a place
        it lights, else its first thing); a name is that place, inside its area where the eyes found one; "beech" is the
        space between two things (a space of the line's things). Returns (point, area outline or [])."""
        phrase = norm(phrase or "")
        lit = [x["points"] for x in s["sketch"] if x["kind"] == "area" and len(x.get("points") or []) >= 3]
        spaces = [area_of(world, c) for c in row.get("cheezein") or [] if self.INSIDE.search(str(c)) and area_of(world, c)]
        named = [(p["x"], p["y"]) for p in list(self.shot_pins) + list(s["pins"]) if not p.get("card")]

        def centre(poly):
            # a word in a ring-like space goes where the space's own name stands (job k8's look, L11: INTER and SPACE
            # went to the far side of the mitochondrion's band), else to the space's middle
            near = [q for q in named if in_poly(poly, list(q))]
            if near:
                return list(near[-1])
            xs, ys = [q[0] for q in poly], [q[1] for q in poly]
            return [sum(xs) / len(xs), sum(ys) / len(ys)]
        if not phrase or re.match(r"^(us|usme|uske|us jagah)\b", phrase):
            if "jagah" in phrase and (lit or spaces):
                poly = (lit or spaces)[0]
                return into(poly, centre(poly)), poly
            moved = [m for m in s["moves"] if not m.get("loop") and actor(m.get("what")) and m.get("what") != "light"]
            if moved:
                return moved[-1]["points"][-1], []
            if lit:
                return into(lit[0], centre(lit[0])), lit[0]
        if "beech" in phrase and spaces:
            return into(spaces[0], centre(spaces[0])), spaces[0]
        got = self.find_loose(world, phrase) if phrase else []
        if got:
            poly = next((area_of(world, c) for c in row.get("cheezein") or [] if bare(c) in phrase and area_of(world, c)), [])
            return (into(poly, got[0]) if poly else got[0]), poly
        first = next((ps[0] for _, ps in self.places(row, world) if ps), None)
        return first, []

    def words_on_things(self, s: dict, row: dict, world: dict, text: str, word: str) -> None:
        """A big word the dekhna sets on a thing ("bade shabd 'ACTIVATION OF ELECTRONS' us par", "'INTER' ud kar dono
        membrane ke beech baithe", "'SPACE' us jagah mein faile") is written on that thing, on the picture; one the dekhna
        sends along with a mover ("'TRANSPORT' uske saath chalein") rides on the mover (job k7, L11, L19-L21: each stood
        in the air, away from its thing, one over a moving H⁺)."""
        dek = str(row.get("dekhna") or "")
        n = row.get("n")
        if re.search(r"(?i)beech\s+mein\s+[\"“”']\s*=\s*[\"“”']", dek):
            return                                      # two words that mean one thing: names_by() sets them with "="
        for q in quoted(dek):
            t = q["text"]
            if not (t.isupper() and len(t) > 2) or not spoken(text, t):
                continue
            tail = dek[q["end"] - 1:q["end"] + 60]
            shown = next((w for w in s["words"] if w["text"] == t and w["do"] in ("show", "join")), None)
            ride = self.WITH_MOVER.match(tail)
            if ride:
                moved = [m for m in s["moves"] if not m.get("loop") and actor(m.get("what"))]
                if moved:
                    moved[-1]["label"] = t
                    moved[-1]["ride"] = True             # the word goes along with it (job k8, L21: it stood at the end)
                    if shown:
                        s["words"].remove(shown)
                        self.on_screen = [w for w in self.on_screen if w != t]
                continue
            on = self.ON_THING.match(tail)
            if not on or any(x.get("text") == t for x in s["sketch"]):
                continue
            where = norm(on.group("where"))
            at, poly = self.referent(s, row, world, where)
            movers = [m for m in s["moves"] if not m.get("loop") and actor(m.get("what")) and m.get("what") != "light"]
            # only where the thing is known for sure: a mover the line moves ("us par"), or a space the eyes found
            # ("usme", "us jagah", "beech"); otherwise the word stays a screen word as before
            if not at or not (poly or (re.match(r"^(us par|uske upar)", where) and movers)):
                continue
            sid = f"likh{n}-{re.sub(r'[^a-z]', '', t.lower())[:10]}"
            half = 0.65 * len(t) + 1.5                     # a long word stays whole inside the picture (job k10, L19)
            spot = [_clip(at[0], max(8, half + 2), min(92, 98 - half)), _clip(at[1] - (0 if poly else 5), 6, BAND_TOP - 4)]
            taken = [x["points"][0] for x in s["sketch"] if x["kind"] == "text" and x.get("points") and x["id"].startswith(f"likh{n}-")]
            if poly and not taken and len(t) > 10 and thin_space(poly):
                # the big word names the space now: the small name of the same space goes, and the word sits where the
                # space is roomiest (Claude's demo v2 against job k10, L10)
                s["pins"] = [p for p in s["pins"] if norm(p.get("label")) != norm(t)]
                names = [(p["x"], p["y"]) for p in list(self.shot_pins) + list(s["pins"]) if not p.get("card")
                         and norm(p.get("label")) != norm(t)]
                spot = roomy_spot(poly, 0.65 * len(t) + 1.5, names, near=centre(poly)) or spot
            if taken and poly:
                # a second word for the same space stands beside the first, inside the space (INTER, then SPACE)
                spots = [q for q in spots_in(poly, 6, near=spot, reach=30) if all(math.hypot(q[0] - a[0], q[1] - a[1]) > 9 for a in taken)]
                spot = spots[0] if spots else [_clip(spot[0] + 10, 8, 92), spot[1]]
            s["sketch"].append(sk(sid, "text", [spot], "gold", on_word(text, t) or word, t))
            s["sketch"][-1]["keep"] = True
            if poly:
                s["sketch"][-1]["_in"] = poly
            if poly and re.search(r"(?i)\bfail", tail[:40]):
                s["sketch"][-1]["along"] = True
            self.fade_next.add(sid)
            if shown:
                s["words"].remove(shown)
                self.on_screen = [w for w in self.on_screen if w != t]

    YAANI = re.compile(r"(?i)\b([\w⁺-]{2,20})\s+(?:yaani|matlab|ka matlab)\s+([\w ]{2,24}?)\s*(?=,|\.|;|\baur\b|$)")

    def meanings(self, s: dict, row: dict, world: dict, text: str, word: str, kaam: list) -> None:
        """A word split into its parts gets each part's meaning by it ("Inter yaani beech, aur space yaani jagah":
        "= beech" by INTER, "= jagah" by SPACE), and where the parts sit in a thin space the space is measured across
        beside them (Claude's demo v2 of 11.6.3b, 9 December 2026, L11; job k10 wrote INTER and SPACE alone and the
        camera left the band). The places are set once the words have settled (``place_meanings``)."""
        self.pending_meanings = []
        if "matlab" not in kaam:
            return
        n = row.get("n")
        written = {str(x.get("text") or "").upper(): x for x in s["sketch"] if x["kind"] == "text" and x.get("points")}
        for k, m in enumerate(self.YAANI.finditer(text)):
            part, mean = m.group(1), m.group(2).strip()
            x = written.get(part.upper())
            if not x or mean.upper() in written or norm(mean) == norm(part):
                continue
            sid = f"matlab{n}-{k}"
            s["sketch"].append(sk(sid, "text", [list(x["points"][0])], "gold", on_word(text, mean.split()[0]) or word,
                                  "= " + mean))
            self.fade_next.add(sid)
            self.pending_meanings.append((s["sketch"][-1], x, x.get("_in")))

    def place_meanings(self, s: dict, text: str, word: str) -> None:
        """Each meaning stands just above its part where the part has settled (below would be under the subtitles near
        the foot of the picture); a thin space the parts sit in is measured across beside them."""
        earlier = [(v[0], v[1], 0.65 * len(str(v[2] or "")) + 1.5) for v in getattr(self, "texts_here", {}).values()]
        for x, to, on in getattr(self, "pending_arrows", []):
            px, py = x["points"][0]
            half = 0.65 * len(str(x.get("text") or "")) + 1.5
            if earlier:
                # clear of the words earlier lines left on the picture (job k13, L6: "= stroma" written over
                # "= thylakoid membrane")
                def over(q):
                    return sum(abs(q[0] - ex) < half + eh + 1 and abs(q[1] - ey) < 4.5 for ex, ey, eh in earlier)
                tries = [(px, py), (px, py - 7), (px, py + 7), (px + half + 6, py), (px - half - 6, py),
                         (px, py - 14), (px, py + 14)]
                tries = [(_clip(q[0], half + 2, 98 - half), _clip(q[1], 6, BAND_TOP - 4)) for q in tries]
                best = min(tries, key=lambda q: (over(q), tries.index(q)))
                x["points"] = [[round(best[0], 1), round(best[1], 1)]]
                px, py = best
            dx, dy = to[0] - px, to[1] - py
            a = [px, py + (2.8 if dy > 0 else -2.8)] if abs(dy) > 0.3 * abs(dx) else [px + (half if dx > 0 else -half), py]
            d = math.hypot(to[0] - a[0], to[1] - a[1])
            if d >= 5:
                b = [to[0] - (to[0] - a[0]) * 2 / d, to[1] - (to[1] - a[1]) * 2 / d]
                s["sketch"].append(sk(x["id"] + "a", "arrow", [[_clip(a[0]), _clip(a[1], 4, BAND_TOP)],
                                                               [_clip(b[0]), _clip(b[1], 4, BAND_TOP)]], "gold", on, hand=True))
        self.pending_arrows = []
        spaces = []
        self._placed_meanings = list(getattr(self, "pending_meanings", []))
        busy = self.busy(getattr(self, "cur_world", {}) or {}, s) if self._placed_meanings else []
        words_at = [tuple(x["points"][0]) for x in s["sketch"] if x["kind"] == "text" and x.get("points")]
        for mean, part, inside in getattr(self, "pending_meanings", []):
            px, py = part["points"][0]
            half = 0.65 * len(str(mean.get("text") or "")) + 1.5
            # beside the part means past both halves, the part's and the meaning's (job b2, L31: "= charge ka fark" was
            # set past its own half only and ran over ELECTRO)
            reach = half + 0.65 * len(str(part.get("text") or "")) + 1.5 + 2
            tries = [(px, py - 5.5), (px, py + 6.5), (px + reach, py), (px - reach, py)]
            if py + 6.5 > BAND_TOP - 4:                      # by the foot of the picture: never under the subtitles
                tries = [q for q in tries if q[1] <= BAND_TOP - 4]

            def clash(q):
                # a meaning keeps off what the picture is about (job cf5t, L23: "= chemical kaam" on CF₁'s head)
                return sum(abs(q[0] - b[0]) < half + 1 and abs(q[1] - b[1]) < 7.5 for b in busy) + \
                    sum(abs(q[0] - b[0]) < half + 2 and abs(q[1] - b[1]) < 3.5 for b in words_at if b != (px, py))
            best = min(tries, key=lambda q: (clash(q), tries.index(q)))
            mean["points"] = [[_clip(best[0], half + 2, 98 - half), _clip(best[1], 6, BAND_TOP - 4)]]
            if inside:
                spaces.append((inside, px))
        self.pending_meanings = []
        if not spaces or not thin_space(spaces[0][0]):
            return
        poly, xs = spaces[0][0], [px for _, px in spaces]
        n = next((x["id"][6:].split("-")[0] for x in s["sketch"] if x["id"].startswith("matlab")), "")
        ys_ = [part["points"][0][1] for _m, part, _i in getattr(self, "_placed_meanings", [])]
        my = sum(ys_) / len(ys_) if ys_ else None
        for mx in (max(xs) + 12, min(xs) - 12, max(xs) + 18, min(xs) - 18):
            sp = span_at(poly, mx, my) if 6 <= mx <= 94 else ()
            if sp and sp[1] - sp[0] <= 12:
                s["sketch"].append(sk(f"naap{n}", "measure", [[round(mx, 1), sp[0]], [round(mx, 1), sp[1]]], "gold",
                                      on_word(text, "beech") or word))
                break

    def remember_crowds(self, shot: dict, world: str, back: bool) -> None:
        """The world remembers (demo v2, L8): crowds that gathered in a picture are still there when the film comes back
        to it. Job k15 L8 went back to the two halves with the swap arrows pointing at an empty lumen and an empty
        intermembrane space; the demo kept their H⁺. On a return, each line gets the crowds the picture last held,
        unless it has a crowd of that kind there already or moves that kind into that space itself (then it fills);
        then the picture's crowds are kept for the next return."""
        key = norm(world)

        def same(a: dict, b: dict) -> bool:
            return a.get("what") == b.get("what") and math.dist(a["points"][0], b["points"][0]) < 10

        def into_it(n: dict, m: dict) -> bool:
            # the line itself moves that kind into that space ("H⁺ lumen mein bharein"): it fills, it was not full
            ring = m["points"][:-1] or m["points"]
            mid = [sum(p[0] for p in ring) / len(ring), sum(p[1] for p in ring) / len(ring)]
            return n.get("what") == m.get("what") and bool(n.get("points")) and math.dist(n["points"][-1], mid) < 15

        if back:
            for x in shot["sentences"]:
                for m in self.world_crowds.get(key) or []:
                    if not any((n.get("crowd") and same(n, m)) or into_it(n, m) for n in x["moves"]):
                        x["moves"].append(dict(m, points=[list(p) for p in m["points"]]))
        kept = []
        for x in shot["sentences"]:
            for m in x["moves"]:
                if m.get("crowd") and m.get("loop") and m.get("points") and not any(same(k, m) for k in kept):
                    kept.append(dict(m, points=[list(p) for p in m["points"]]))
        if kept:
            self.world_crowds[key] = kept

    def both_crowds(self, s: dict, row: dict, world: dict) -> None:
        """A comparison that says both sides hold a crowd ("dono mein membrane ke ek taraf H⁺ ki bheed") gets a milling
        crowd in each closed space the eyes found (job k7, L1: one H⁺ crossed on the thylakoid's side and the
        mitochondrion stood idle, so the gradient both share was never seen)."""
        dek = norm(row.get("dekhna"))
        one = re.search(r"([\w⁺]+(?:\s+[\w⁺]+)?)\s+mein\s+([\w⁺+]+)\s+ki\s+bheed", dek)
        if one and not (str(row.get("shape")) == "tulna" and re.search(r"\bdono\b", dek)):
            # "lumen mein H⁺ ki bheed": a crowd mills in that one space (job k8, L16: one H⁺ and a ring stood for it)
            poly = next((area_of(world, w) for w in (one.group(1), one.group(1).split()[-1]) if area_of(world, w)), [])
            what = actor(one.group(2)) or "H+"
            if len(poly) >= 3 and not self.MEMBRANE.search(one.group(1)) and \
                    not any(m.get("crowd") and in_poly(poly, m["points"][0]) for m in s["moves"]):
                ring = spots_in(poly, 4, near=into(poly, centre(poly)), reach=12)
                if len(ring) >= 3:
                    s["moves"].append({"what": what, "colour": COLOUR.get(what, "gold"), "label": "", "points": ring + [ring[0]],
                                       "count": 8, "ms": 6000, "loop": True, "to": "", "by": "", "size": 0, "crowd": True})
            return
        if str(row.get("shape")) != "tulna" or not re.search(r"\bdono\b", dek) or not re.search(r"\bbheed\b", dek):
            return
        thing = next((c for c in row.get("cheezein") or [] if actor(c) and actor(c) not in ("ATP", "ADP")), "H⁺")
        what = actor(thing) or "H+"
        for name, a in ((world or {}).get("areas") or {}).items():
            poly = list((a or {}).get("poly") or [])
            if not self.INSIDE.search(str(name)) or self.MEMBRANE.search(str(name)) or \
                    not 0.4 <= float(a.get("share") or 0) <= 35 or len(poly) < 3:
                continue
            if any(m.get("crowd") and in_poly(poly, m["points"][0]) for m in s["moves"]):
                continue
            ring = spots_in(poly, 4, near=into(poly, centre(poly)), reach=12)
            if len(ring) >= 3:
                s["moves"].append({"what": what, "colour": COLOUR.get(what, "gold"), "label": "", "points": ring + [ring[0]],
                                   "count": 8, "ms": 6000, "loop": True, "to": "", "by": "", "size": 0, "crowd": True})

    NAMES_BY = re.compile(r"(?i)\b(?:do|teen|chaar|dono|teeno)\s+naam\s*:?\s*((?:[\"“”'][^\"“”']+[\"“”'][\s,aur]*){2,4})")

    def names_by(self, s: dict, row: dict, world: dict, text: str, word: str) -> None:
        """A thing with several names ("uske paas teen naam: 'H⁺', 'proton', 'hydrogen ion'") gets them beside it, one
        under another, each on its own word; two words that mean one thing sit on it with "=" between them ("'PROTONS' aur
        'HYDROGEN IONS' dono ek hi H⁺ par aakar baithein, beech mein '='"). Job k7, L32-L33."""
        dek = str(row.get("dekhna") or "")
        n = row.get("n")
        many = self.NAMES_BY.search(dek)
        same = re.search(r"(?i)beech\s+mein\s+[\"“”']\s*=\s*[\"“”']", dek)
        if not many and not same:
            return
        thing = next((c for c in row.get("cheezein") or [] if actor(c)), "")
        at = (self.find(world, thing) or [None])[0] if thing else None
        at = at or next((ps[0] for _, ps in self.places(row, world) if ps), [50, 40])
        # a thing given its names is first shown being born, where the kit knows how (Navin, 9 December 2026, on Claude's
        # demo v2, L32: "jab proton aur h plus same hai btana tha to hydrogen ka molecule electron ko chhodke h plus bante
        # bhi to dikhana tha"): a hydrogen atom's electron goes and the proton alone stays, so "proton" and "hydrogen ion"
        # are seen to be one thing
        born = (studio_film.KIT["molecules"].get(actor(thing)) or {}).get("born") if many and thing else None
        if born and not s["reacts"] and studio_film.KIT["molecules"].get(born.get("from")):
            src = [_clip(at[0] - 7), _clip(at[1] - 3, 6, BAND_TOP - 4)]
            gives = [{"what": g, "to": [_clip(at[0] + 6 + 4 * k), _clip(at[1] - 14 - 3 * k, 4, BAND_TOP - 4)]}
                     for k, g in enumerate(born.get("gives") or []) if studio_film.KIT["molecules"].get(g)]
            s["reacts"].append({"inputs": [{"what": born["from"], "from": src, "came": "", "road": []}],
                                "at": [_clip(at[0] - 2), _clip(at[1] - 2, 6, BAND_TOP - 4)],
                                "outputs": [{"what": actor(thing), "to": [_clip(at[0]), _clip(at[1], 6, BAND_TOP - 4)]}] + gives,
                                "label": "", "ms": 3200, "loop": False, "leave": 0, "size": 1.8})
        # the words stand by the thing where no gathered thing of the picture is under them (the rehearsal of kadam 10,
        # L32-L33: the names stood on the H⁺ that had just collected by the water-splitting site)
        avoid = list(self.stay_ends) + [m["points"][-1] for m in s["moves"] if m.get("points")] + \
            [q for r in s["reacts"] for q in [r["at"]] + [o["to"] for o in r.get("outputs") or []]]

        def spot(lines: list, x0: float, y0: float, step: float) -> list:
            half = max(4.0, 0.75 * max(len(q) for q in lines))
            for dx, dy in ((9, -9), (-9, -9), (16, -2), (-16, -2), (0, -20), (22, -12), (-22, -12), (0, 12)):
                x, y = _clip(x0 + dx, 8 + half, 92 - half), _clip(y0 + dy, 6, BAND_TOP - 4 - step * (len(lines) - 1))
                if not any(x - half - 2 <= q[0] <= x + half + 2 and y - 4 <= q[1] <= y + step * (len(lines) - 1) + 5
                           for q in avoid):
                    return [x, y]
            return [_clip(x0 + 9, 8, 92), _clip(y0 - 9, 6, BAND_TOP - 4)]
        if many:
            names = [m.group(1).strip() for m in QUOTED.finditer(many.group(1))]
            s["pins"] = [p for p in s["pins"] if p["label"] not in names]
            x, y = spot(names, at[0], at[1], 5)
            for k, name in enumerate(names):
                s["sketch"].append(sk(f"naam{n}-{k}", "text", [[x, _clip(y + 5 * k, 6, BAND_TOP - 4)]],
                                      "gold", on_word(text, name) or word, name))
            self.joined_to(s, f"naam{n}j", names, x, y, 5, at, on_word(text, names[-1]) or word)
        else:
            pair = [w for w in s["words"] if w["do"] == "show"][:2]
            if len(pair) == 2:
                for w in pair:
                    s["words"].remove(w)
                s["pins"] = [p for p in s["pins"] if not actor(p["label"])]       # the words name it now
                self.on_screen = [w for w in self.on_screen if w not in (pair[0]["text"], pair[1]["text"])]
                words3 = [pair[0]["text"], "=", pair[1]["text"]]
                half = max(4.0, 0.75 * max(len(q) for q in words3))
                # "dono ek hi H⁺ par aakar baithein": the two words sit right over the one thing, not off to a side
                # (Claude's demo v2 against job k10, L33: the stack stood at the picture's left edge)
                x, y = _clip(at[0], 8 + half, 92 - half), _clip(at[1] - 16, 6, BAND_TOP - 4 - 9)
                if any(x - half - 2 <= q[0] <= x + half + 2 and y - 4 <= q[1] <= y + 13 for q in avoid):
                    x, y = spot(words3, at[0], at[1] - 5, 4.5)
                s["sketch"] += [sk(f"same{n}-a", "text", [[x, y]], "gold", pair[0]["on"] or word, pair[0]["text"]),
                                sk(f"same{n}-e", "text", [[x, y + 4.5]], "gold", pair[1]["on"] or word, "="),
                                sk(f"same{n}-b", "text", [[x, y + 9]], "gold", pair[1]["on"] or word, pair[1]["text"])]
                self.fade_next |= {f"same{n}-a", f"same{n}-e", f"same{n}-b"}
                self.joined_to(s, f"same{n}j", words3, x, y, 4.5, at, pair[1]["on"] or word)
                self.fade_next.add(f"same{n}j")

    @staticmethod
    def joined_to(s: dict, sid: str, words: list, x: float, y: float, step: float, at: list, on: str) -> None:
        """A short hand arrow from a stack of names to the one thing they name, so the names are seen to be its own
        (Claude's demo v2 of 11.6.3b, 9 December 2026, L32-L33: each name pointed at the one H⁺; job k10's names stood
        in a list beside it)."""
        if not at:
            return
        half = max(4.0, 0.75 * max(len(q) for q in words))
        top, bottom = y - 2.5, y + step * (len(words) - 1) + 2.5
        if top <= at[1] <= bottom:                         # beside it: from the stack's near side
            a = [x - half - 1 if at[0] < x else x + half + 1, (top + bottom) / 2]
        else:                                              # above or below it: from the stack's near end
            a = [x, bottom + 0.5 if at[1] > bottom else top - 0.5]
        d = math.hypot(at[0] - a[0], at[1] - a[1])
        if d < 7:                                          # right by it already
            return
        b = [at[0] - (at[0] - a[0]) * 2.5 / d, at[1] - (at[1] - a[1]) * 2.5 / d]     # it stops short of the thing
        s["sketch"].append(sk(sid, "arrow", [[_clip(a[0]), _clip(a[1], 4, BAND_TOP)], [_clip(b[0]), _clip(b[1], 4, BAND_TOP)]],
                              "gold", on, hand=True))

    SWAP = re.compile(r"(?i)\b(ulat[\w-]*|ult[aei]\w*|palat\w*|adla[\w-]*|badal\w*)\b")

    def exam_swap(self, s: dict, row: dict, world: dict, text: str, word: str, kaam: list) -> None:
        """An exam line that warns the two sides get swapped ("exam mein yahi baat ulat-palat kar poochhi jaati hai")
        on a comparison of two spaces: two red hand arrows cross between the two spaces, the swap the exam makes (Claude's
        demo v2 of 11.6.3b, 9 December 2026, L8; job k10 showed only the exam star)."""
        if "exam" not in kaam or not self.SWAP.search(text):
            return
        spaces = []
        for name, a in ((world or {}).get("areas") or {}).items():
            poly = list((a or {}).get("poly") or [])
            if self.INSIDE.search(str(name)) and not self.MEMBRANE.search(str(name)) and len(poly) >= 3 and \
                    0.4 <= float((a or {}).get("share") or 0) <= 35:
                spaces.append(into(poly, centre(poly)))
        if len(spaces) < 2:
            return
        a, b = sorted(spaces[:2])                           # left, then right
        lift = max(8.0, abs(b[0] - a[0]) * 0.2)
        n = row.get("n")
        ulat = self.SWAP.search(text).group(1)
        s["sketch"] += [sk(f"ulat{n}a", "arrow", [a, [(a[0] + b[0]) / 2, _clip(min(a[1], b[1]) - lift, 4, BAND_TOP)], b], "red",
                           on_word(text, ulat) or word, hand=True),
                        sk(f"ulat{n}b", "arrow", [b, [(a[0] + b[0]) / 2, _clip(max(a[1], b[1]) + lift, 4, BAND_TOP - 6)], a], "red",
                           on_word(text, ulat) or word, hand=True)]
        self.fade_next |= {f"ulat{n}a", f"ulat{n}b"}

    BOUNCE = re.compile(r"(?i)\b(takra\w*|wapas|laut\w*|phisl\w*)\b")
    BLOCKED = re.compile(r"(?i)\b(nahi|na|koi na)\b.{0,30}\b(ja|pahunch|guzar|nikal|aar-paar)\w*|\b(ja|pahunch|guzar|nikal)\w*\s+(nahi|na)\b|aar-paar nahi")
    LIKE = re.compile(r"(?i)\b(\w{3,})\s+(\w{3,})\s+jaisi\s+hai\b")

    def cannot_cross(self, s: dict, row: dict, world: dict, text: str, word: str) -> None:
        """A thing that cannot get through a layer: it goes up to the layer and comes back (the journey's own bounce),
        and the layer lights, a red ✕ stands where it turned, and the layer's likeness is named by it ("parat tel jaisi
        hai": "tel jaisi parat"). Claude's demo v2 of 11.6.3b, 9 December 2026, L35-L36 (Navin: "tel jaisi parat dikhayi
        with name card aur paar nhi kar paate par cross lagaya"); job k10 showed only the bounce."""
        dek = str(row.get("dekhna") or "")
        said = dek + " " + text
        if not (self.BOUNCE.search(said) and (self.BLOCKED.search(said) or re.search(r"(?i)takra", said))):
            return
        back = [m for m in s["moves"] if not m.get("loop") and len(m.get("points") or []) >= 3
                and math.hypot(m["points"][0][0] - m["points"][-1][0], m["points"][0][1] - m["points"][-1][1]) < 6]
        if not back:
            return
        pts = back[0]["points"]
        turn = max(pts, key=lambda q: math.hypot(q[0] - pts[0][0], q[1] - pts[0][1]))
        d = math.hypot(turn[0] - pts[0][0], turn[1] - pts[0][1]) or 1.0
        mark = [turn[0] + 4 * (turn[0] - pts[0][0]) / d, turn[1] + 4 * (turn[1] - pts[0][1]) / d]
        n = row.get("n")
        layer = next((c for c in row.get("cheezein") or [] if self.MEMBRANE.search(str(c)) and self.area_mark(world, c)), "")
        if layer:
            self.light_area(s, row, self.area_mark(world, layer), on_word(text, str(layer).split()[-1]) or word)
        crosses = [x for x in s["sketch"] if x["id"] == f"cross{n}" or (x["kind"] == "icon" and x.get("icon") in ("x", "ban"))
                   or (x["kind"] == "text" and x.get("text") == "✕")]
        if crosses:
            # the line's ✕ stands where the thing turned back, not where its "nahi" happened to fall (12.6c line 18:
            # the ✕ sat on the chain's nitrogen while alanine bounced off the pathway's door below)
            for x in crosses:
                x["points"] = [[_clip(mark[0]), _clip(mark[1], 4, BAND_TOP)]]
        else:
            s["sketch"].append(dict(sk(f"cross{n}", "icon", [[_clip(mark[0]), _clip(mark[1], 4, BAND_TOP)]], "red",
                                       on_word(text, "nahi") or on_word(text, "takra") or word), icon="ban", size=7))
        like = self.LIKE.search(text)
        if like and layer:
            poly = self.area_mark(world, layer)
            xs, ys = [q[0] for q in poly], [q[1] for q in poly]
            at = [_clip(max(xs) - 12, 16, 84), _clip(min(ys) - 4, 6, BAND_TOP - 4)]
            s["sketch"].append(sk(f"likh{n}-jaisi", "text", [at], "ink", on_word(text, like.group(2)) or word,
                                  f"{like.group(2)} jaisi {like.group(1)}"))
            s["sketch"][-1]["keep"] = True

    def analogy_map(self, s: dict, row: dict, world: dict, text: str, word: str, kaam: list) -> None:
        """In an analogy's own picture, a line that says what each part stands for writes it as "= the science name" with a
        hand arrow to the part ("gubbare ki jhilli = thylakoid membrane"), so the mapping is seen, not only labelled
        (Claude's demo v2 of 11.6.3b, 9 December 2026, L5-L6)."""
        if "matlab" not in kaam or str((self.duniya.get(norm(row.get("duniya"))) or {}).get("scale")) not in ASIDE_SCALES:
            return
        here = norm(row.get("duniya"))
        if not any("misaal" in self.kaam(r) for r in self.rows if norm(r.get("duniya")) == here):
            return                                         # a story's lab or a scientist's paper is not an analogy
        quoted_ = {norm(q["text"]) for q in quoted(str(row.get("dekhna") or ""))}
        n = row.get("n")
        for x in s["sketch"]:
            if x["kind"] == "text" and str(x["id"]).startswith(f"likh{n}-") and norm(x.get("text")) in quoted_ \
                    and "_to" in x and "=" not in str(x.get("text")):
                x["text"] = "= " + x["text"]
                to = x.pop("_to", None)
                if to:          # the arrow is drawn once the words have settled (``place_meanings``)
                    self.pending_arrows.append((x, to, x.get("on") or word))
        for p in s["pins"]:
            if norm(p.get("label")) in quoted_ and "=" not in str(p.get("label")):
                p["label"] = "= " + p["label"]

    def graph(self, s: dict, row: dict, text: str, word: str) -> None:
        """A line that shows a quantity changing (chhaya shape "graph", or a dekhna asking for a graph or a curve) gets a
        graph drawn from code through the bridge (``graph_data``: a model of the book's figure with its source), in a
        panel above the subtitles, from the line's word; a line that asks for a graph no curve fits is a gap, never a
        guess (Raasta 2a, part 2)."""
        from . import graph_data
        dek = str(row.get("dekhna") or "")
        if str(row.get("shape") or "") != "graph" and not graph_data.GRAPH_WORDS.search(dek):
            return
        curve = graph_data.find(dek, text)
        if not curve:
            # a slope drawn on a picture is shape "graph" too (the golden 11.6.3a, L44: "dhalaan ki lakeer"), drawn by the
            # sketch rules; only a dekhna that names a graph or a curve and gets none is a gap
            if graph_data.GRAPH_WORDS.search(dek):
                self.gaps.append(f"line {row.get('n')}: a graph is asked for but no curve in graph_data fits")
            return
        if getattr(self, "graph_shot", None) == self.shot_id:
            return                                   # the shot's graph is up already; it stays till the shot ends
        self.graph_shot = self.shot_id
        s["block"] = {"name": curve["block"], "data": curve["data"], "box": [12.0, 8.0, 88.0, 74.0], "on": word,
                      "source": curve["source"]}

    def exam_mark(self, s: dict, row: dict, text: str, kaam: list) -> None:
        """The exam mark (sawaal-suchi kaam "exam", decided 5 December 2026): a small star by the top corner on the line
        that gives exam advice, on the word "exam" when it is said (job k7, L8 and L39: the chhaya asked for it)."""
        if "exam" not in kaam:
            return
        sid = f"exam{row.get('n')}"
        s["sketch"].append(dict(sk(sid, "icon", [[7.0, 10.0]], "gold", on_word(text, "exam") or on_word(text, text.split(" ")[0])),
                                icon="star", size=5))

    TABLE = re.compile(r"(?i)\btable\s*:\s*([^;]+)")

    def table(self, row: dict) -> None:
        """"aakhir mein table: chloroplast = lumen, mitochondria = intermembrane space": the shot of a side-by-side
        picture gets the comparison's table at its last line (job k7, L14)."""
        got = self.TABLE.search(str(row.get("dekhna") or ""))
        shot = getattr(self, "cur_shot", None)
        if not got or shot is None:
            return
        pairs = [tuple(x.strip(" .'\"“”") for x in part.split("=", 1)) for part in re.split(r",|;", got.group(1)) if "=" in part]
        if len(pairs) == 2 and all(a and b for a, b in pairs):
            shot["split"] = {"left": pairs[0][0].capitalize(), "right": pairs[1][0].capitalize()}
            shot["table"] = [{"left": pairs[0][1], "right": pairs[1][1]}]

    def empty_road(self, s: dict, row: dict, world: dict, word: str) -> None:
        """A question's road not known yet ("unke aane ka raasta khaali aur chamakta"): a faint dashed road from the
        outside to the space they gather in, with "?" on it (job k7, L16)."""
        if not re.search(r"(?i)\braasta\s+khaali", str(row.get("dekhna") or "")) or any(x["kind"] == "arrow" for x in s["sketch"]):
            return
        inside = next(((c, ps[0]) for c, ps in self.places(row, world) if ps and self.INSIDE.search(str(c))), None)
        outside = next(((c, ps[0]) for c, ps in self.places(row, world) if ps and not actor(c) and not self.INSIDE.search(str(c))
                        and (not inside or c != inside[0])), None)
        if not inside or not outside:
            return
        a, b = outside[1], inside[1]
        poly = area_of(world, inside[0])
        if poly:
            b = into(poly, b)
        n = row.get("n")
        s["sketch"] += [sk(f"raah{n}", "arrow", [[_clip(a[0]), _clip(a[1], 4, BAND_TOP)], [_clip(b[0]), _clip(b[1], 4, BAND_TOP)]],
                           "thought", word, hand=True),
                        sk(f"raah{n}q", "text", [[_clip((a[0] + b[0]) / 2 + 3), _clip((a[1] + b[1]) / 2, 6, BAND_TOP)]],
                           "gold", word, "?")]

    SHRINK = re.compile(r"(?i)\bchhot[aie]\s+ho\s*(?:kar|ke)?\s+(?:\w+\s+){0,2}(kinare|kone)")
    TOWARD = re.compile(r"(?i)\bteer\s+[\"“”']([^\"“”']+)[\"“”']\s+k[ie]\s+(?:taraf|or)")
    # what is not a thing of the picture but a place in the course (job k13, L15: the map gave "Chapter 12" a point, so
    # the shrunk picture got no arrow and no words)
    POINTER = re.compile(r"(?i)\b(chapter|adhyaa?y|unit|class|kaksha|heading)\s*\d+")

    def shrink_away(self, s: dict, row: dict, world: dict, text: str, word: str) -> None:
        """"X chhota hokar kinare jaaye; teer 'Chapter 12' ki taraf" (job k7, L15: the mitochondrion stood full size while
        the voice sent it to a later chapter): the picture shrinks into a corner and an arrow from it points at the
        named thing, written in the space the picture left."""
        dek = str(row.get("dekhna") or "")
        if not self.SHRINK.search(dek):
            return
        left = bool(re.search(r"(?i)\bbaa?y[ea]i?n\b|\bbaa?ye\b", dek))
        o, k = ([10.0, 70.0] if left else [90.0, 70.0]), 0.42
        s["shrink"] = {"x": o[0], "y": o[1], "scale": k}
        toward = self.TOWARD.search(dek)
        if not toward or (self.find(world, toward.group(1)) and not self.POINTER.search(toward.group(1))):
            return
        n, name = row.get("n"), toward.group(1).strip()
        place = next((ps[0] for c, ps in self.places(row, world) if ps), [50.0, 50.0])
        poly = area_of(world, next((c for c, ps in self.places(row, world) if ps), ""))
        if poly:
            xs, ys = [q[0] for q in poly], [q[1] for q in poly]
            place = [(min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2]
        # the arrow is drawn on the screen, not on the picture, so it keeps its size: from where the thing now stands
        # (o + (p - o)·k) to beside the word, in the room the picture left
        word_at = [64.0 if left else 36.0, 30.0]
        start = [o[0] + (place[0] - o[0]) * k, o[1] + (place[1] - o[1]) * k]
        end = [word_at[0] + (-4 if left else 4), word_at[1] + 6]
        s["sketch"] += [dict(sk(f"teer{n}", "arrow", [start, end], "gold", word, hand=True), screen=True)]
        s["words"].append({"text": name, "do": "show", "on": on_word(text, name) or word, "x": word_at[0], "y": word_at[1],
                           "parts": [], "to": [], "colour": "gold"})
        self.on_screen = [w for w in self.on_screen if w != name] + [name]
        self.fade_next.add(f"teer{n}")

    def kit_points(self, world: dict) -> list:
        """A picture's faces and its painted and kit things (ADP, CF₁'s head, ATP synthase): what no word may cover."""
        world = world or {}
        out = [tuple(p["face"]) for p in world.get("people") or [] if p.get("face")]
        things = set(self.vastu) | {norm(x) for x in world.get("painted") or []}
        for name, value in (world.get("at") or {}).items():
            if actor(name) or norm(name) in things or re.search(r"(?i)\b(sir|ka sir|synthase|cf₀|cf₁|cf0|cf1)\b", name):
                out += [tuple(p) for p in points_of(value)[:3]]
        return out

    def busy(self, world: dict, s: dict) -> list:
        """The points of a picture a big word must keep off: its people's faces, its painted and kit things (ADP, CF₁'s
        head, ATP synthase), where the line's meetings happen, and the words written on screen (job cf5t's review:
        CHEMIOSMOTIC over CF₁ and the ADP, PROTON GRADIENT over CF₁, HYPOTHESIS on Mitchell's head, DIFFUSION over
        "zyada → kam")."""
        out = self.kit_points(world)
        for road in [m["points"] for m in s["moves"]] + list(getattr(self, "flow_roads", [])):
            out += [tuple(q) for q in self._samples(road, 4.0)]         # what moves under a big word hides (job k6, L10)
        for r in s["reacts"]:
            out.append(tuple(r["at"]))
        out += [(v[0], v[1]) for v in getattr(self, "texts_here", {}).values()]
        return out

    @staticmethod
    def _samples(points: list, step: float = 3.0) -> list:
        """Points every ``step`` along a road, its ends included."""
        out = []
        for (ax, ay), (bx, by) in zip(points, points[1:]):
            k = max(1, int(math.hypot(bx - ax, by - ay) / step))
            out += [[ax + (bx - ax) * j / k, ay + (by - ay) * j / k] for j in range(k)]
        return out + [list(points[-1])] if points else out

    def clear_words(self, s: dict, world: dict = None) -> None:
        """A big word stands clear of the names on the picture, its faces and things, and the words written on it: where
        it is, else across the top, else in the map's empty places, else lower (job cf5's look: GRADIENT over "Baandh
        ki deewaar", PROTON GRADIENT over "dhalaan"; job cf5t's review: big words on CF₁, on a head, on other words)."""
        taken = [(p["x"], p["y"]) for p in self.shot_pins if not p.get("card")] + \
                [tuple(x["points"][0]) for x in s["sketch"] if x["kind"] in ("text", "bubble") and x.get("points")]
        busy = self.busy(world, s)
        placed = []                                         # this line's big words, each (x, y, half width)
        for w in s["words"]:
            if w["do"] not in ("show", "join"):
                continue
            half = max(8.0, 1.6 * len(w["text"]))          # about half the word's width, in percent
            # a word that splits on this line spreads its parts from where it stands (the player: each part
            # max(30, 5 x its letters) apart): it stands where every part stays in the frame (job b3, L31: shown at
            # x 74, its CHEMICAL flew out of the frame at the right)
            lo_x, hi_x = half + 2, 98 - half
            for v in s["words"]:
                if v["do"] == "split" and v["text"] == w["text"] and v.get("parts"):
                    n_ = len(v["parts"])
                    for i_, q in enumerate(v["parts"]):
                        off, h_ = (i_ - (n_ - 1) / 2) * max(30, len(q) * 5), max(4.0, 1.6 * len(q))
                        lo_x, hi_x = max(lo_x, 2 - off + h_), min(hi_x, 98 - off - h_)
            if lo_x > hi_x:
                lo_x = hi_x = 50.0

            def hits_at(x0, y):
                return any(abs(x - x0) < half + 4 and abs(yy - y) < 13 for x, yy in taken) or \
                    any(abs(x - x0) < half + 3 and abs(yy - y) < 12 for x, yy in busy) or \
                    any(abs(x - x0) < half + h + 2 and abs(yy - y) < 9 for x, yy, h in placed)
            spots_free = [p for p in ((world or {}).get("clear") or []) if isinstance(p, list) and len(p) == 2]
            if (not hits_at(w["x"], w["y"]) or s.get("shrink")) and lo_x <= w["x"] <= hi_x:
                placed.append((w["x"], w["y"], half))       # a shrunk picture's things are no longer where they were
                continue
            # beside the line's word before it, as it is read (job k6's rehearsal, L11: INTER and SPACE on one spot);
            # then the map's empty places (job cf5s's review: CHEMIOSMOTIC over CF₁, HYPOTHESIS over a head)
            tries = [(px + ph + half + 3, py) for px, py, ph in placed[-1:]] + \
                    [(px - ph + half, py + 10) for px, py, ph in placed[-1:]] + \
                    [(p[0], p[1]) for p in spots_free if w["do"] == "show"] + \
                    [(x, y) for y in (14, 8) for x in (50, 27, 73)] + \
                    [(x, y) for y in (36, 60) for x in (50, 27, 73)]
            roads = [tuple(q) for road in [m["points"] for m in s["moves"]] + list(getattr(self, "flow_roads", []))
                     for q in self._samples(road, 4.0)]

            def cost(x0, y):
                # what a big word would cover where nothing is clear: a moving thing hidden counts most (job k6, L10:
                # INTERMEMBRANE SPACE on the ETS's electrons), then a name, then a still thing
                return 3 * sum(abs(x - x0) < half + 3 and abs(yy - y) < 8 for x, yy in roads) + \
                    2 * sum(abs(x - x0) < half + 4 and abs(yy - y) < 13 for x, yy in taken) + \
                    sum(abs(x - x0) < half + 3 and abs(yy - y) < 12 for x, yy in busy) + \
                    9 * sum(abs(x - x0) < half + h + 2 and abs(yy - y) < 9 for x, yy, h in placed)
            least = None
            for x, y in tries:
                x, y = _clip(x, lo_x, hi_x), _clip(y, 5, 80)
                if not hits_at(x, y):
                    w["x"], w["y"] = x, y
                    break
                if least is None or cost(x, y) < cost(*least):
                    least = (x, y)
            else:
                if least and cost(*least) < cost(w["x"], w["y"]):
                    w["x"], w["y"] = least
            placed.append((w["x"], w["y"], half))
            # a word an earlier line wrote, under where this big word now stands, has had its line: it fades as the big
            # word comes (job k6's rehearsal, L10: INTERMEMBRANE SPACE over L9's "bahar wali"); kept marks stay
            gone = {u.get("id") for u in s["unsketch"]}
            for key, (x, y, _t) in list(getattr(self, "texts_here", {}).items()):
                if str(key[0]).startswith("likh") and key[0] not in gone and \
                        abs(x - w["x"]) < half + 4 and abs(y - w["y"]) < 8:
                    s["unsketch"].append({"id": key[0], "how": "fade", "on": w.get("on") or ""})
                    gone.add(key[0])
                    self.texts_here.pop(key, None)
        spots = getattr(self, "word_xy", {})
        for w in s["words"]:
            if w["do"] in ("show", "join"):
                spots[w["text"]] = (w["x"], w["y"])
            elif w["do"] == "split":
                x, y = spots.pop(w["text"], (w["x"], w["y"]))
                w["x"], w["y"] = x, y                      # a word splits where it stands
                n = len(w["parts"])
                for i, q in enumerate(w["parts"]):
                    spots[q] = (x + (i - (n - 1) / 2) * max(30, len(q) * 5), y)
            elif w["do"] == "gone":
                spots.pop(w["text"], None)
        self.word_xy = spots
        pins = [(p["x"], p["y"]) for p in self.shot_pins if not p.get("card")] + [tuple(r["at"]) for r in s["reacts"]]
        for x in s["sketch"]:
            if not (x["id"].startswith("likh") and x["kind"] == "text"):
                continue
            # a word written on its thing stays clear of the screen words and the names (job cf5s's local look: CHEMI
            # written under the screen word OSMOTIC, HYPOTHESIS over Peter Mitchell's name)
            half = max(4.0, 1.4 * len(x["text"]))
            others = [xy for k, xy in spots.items() if k != x["text"]] + pins
            road = [tuple(q) for m in s["moves"] if not m.get("loop") for q in self._samples(m["points"])]
            people = [p["face"] for p in (world or {}).get("people") or [] if p.get("face")]
            px, py = x["points"][0]
            steps = ((0, 0), (0, 8), (0, -8), (0, 14), (0, -14), (18, 0), (-18, 0), (18, -10), (-18, -10), (0, 20),
                     (26, 0), (-26, 0), (32, 10), (-32, 10))
            if x.get("along"):
                # written on a long surface (job cf5s's review: OSMOTIC on CF₀ hid the H⁺ going through; beside it on
                # the membrane)
                steps = ((0, 0), (16, 0), (-16, 0), (24, 0), (-24, 0)) + steps[1:]
            skin = x.pop("_skin", None)
            if skin:
                # a word naming a skin stays just outside it, by the skin, wherever it is clear (job k8, L5: the
                # balloon's "thylakoid membrane" went off onto the water at the bucket's foot)
                cx, cy = sum(q[0] for q in skin) / len(skin), sum(q[1] for q in skin) / len(skin)
                ring = []
                for a_, b_ in zip(skin, skin[1:] + skin[:1]):
                    for f in (0.0, 0.5):
                        q = [a_[0] + (b_[0] - a_[0]) * f, a_[1] + (b_[1] - a_[1]) * f]
                        d = math.hypot(q[0] - cx, q[1] - cy) or 1.0
                        ring.append([q[0] + 6 * (q[0] - cx) / d, q[1] + 4 * (q[1] - cy) / d])
                ring.sort(key=lambda q: math.hypot(q[0] - px, q[1] - py))
                steps = ((0, 0),) + tuple((q[0] - px, q[1] - py) for q in ring[:24])
            inside = x.pop("_in", None)          # a word set in a space stays in it (job k8: INTER left the band)
            if inside:
                near = sorted(spots_in(inside, 12, near=[px, py], reach=30), key=lambda q: math.hypot(q[0] - px, q[1] - py))
                steps = tuple((q[0] - px, q[1] - py) for q in [[px, py]] + near)
                others = others + [tuple(o["points"][0]) for o in s["sketch"] if o is not x and o["kind"] == "text"
                                   and o["id"].startswith("likh") and o.get("points") and o.get("settled")]
            if inside:
                self.line_spaces.append(inside)
            for dx, dy in steps:
                cx, cy = _clip(px + dx, 8, 92), _clip(py + dy, 6, 78)
                if inside and not in_poly(inside, [cx, cy]):
                    continue
                if all(abs(cx - ox) > half + 6 or abs(cy - oy) > 8 for ox, oy in others) and \
                        all(abs(cx - fx) > half + 6 or cy < fy - 8 for fx, fy in people) and \
                        all(abs(cx - rx) > half + 2 or abs(cy - ry) > 5 for rx, ry in road):   # never on a person or a road
                    x["points"] = [[cx, cy]]
                    break
            x.pop("along", None)
            x["settled"] = True
        for x in s["sketch"]:
            x.pop("settled", None)
        # two words the dekhna writes in turn read left to right where they share a row (the rehearsal of kadam 9, L11:
        # "SPACE INTER")
        row_words = [x for x in s["sketch"] if x["kind"] == "text" and str(x["id"]).startswith("likh") and x.get("points")]
        for a, b in zip(row_words, row_words[1:]):
            pa, pb = a["points"][0], b["points"][0]
            # a part that flew onto its own thing stays on it (job b2, L31: ELECTRO and CHEMICAL changed places)
            if abs(pa[1] - pb[1]) < 5 and pb[0] < pa[0] and not (a.get("_own") or b.get("_own")):
                a["points"], b["points"] = [list(pb)], [list(pa)]
        for x in row_words:
            x.pop("_own", None)

    # -- the camera -----------------------------------------------------------------------------------------------------
    def camera(self, s: dict, row: dict, world: dict, kaam: list) -> dict:
        """The camera goes to the line's things and never holds still from line to line: the golden's camera is always
        a little in motion (job cf4: 22 lines still against the golden's 12, measured the same way)."""
        pts = [p for _, ps in self.places(row, world) for p in ps]
        for m in s["moves"]:
            if not m.get("loop"):
                pts += m["points"]
        for r in s["reacts"]:
            pts += [r["at"]] + [i["from"] for i in r["inputs"]]
        if not pts or s["words"] or any(p.get("card") for p in s["pins"]) or s["board"]["add"]:
            z = {"x": 50, "y": 50, "scale": 1.0}
        else:
            c = centre(pts)
            spread = max(max(p[0] for p in pts) - min(p[0] for p in pts), max(p[1] for p in pts) - min(p[1] for p in pts))
            scale = 1.0 if spread > 55 else 1.1 if spread > 30 else 1.25
            if spread <= 12 and (s["reacts"] or any(actor(c) for c in row.get("cheezein") or [])):
                scale = 1.6                     # one small thing of the kit: closer, so it can be seen (job k6, L23)
            meet = [r["at"] for r in s["reacts"]] + [i["from"] for r in s["reacts"] for i in r["inputs"] if i.get("from")]
            if meet and s["reacts"] and {i.get("what") for r in s["reacts"] for i in r.get("inputs") or []} <= \
                    {"H2O", "O2", "CO2", "H+", "e-", "H", "O"}:
                # a small molecule breaking or meeting: the camera goes to it (Navin, 8 December 2026, on 11.6.3b L23:
                # "h2o ka molecule bahut chhota hai")
                m = centre(meet)
                width = max(max(p[0] for p in meet) - min(p[0] for p in meet), max(p[1] for p in meet) - min(p[1] for p in meet))
                if width <= 16:
                    c, scale = m, 1.6
            names = [n.strip() for n in re.split(r"→|->", str(row.get("raasta") or "")) if n.strip()]
            if str(row.get("kriya")) == "le jaana" and len(names) >= 3:
                # a carrier that takes a thing across: the camera goes to the carrier as close as the road allows (Navin,
                # 8 December 2026, on 11.6.3b: "electron carriers h plus carriers bahut chhote dikhayi diye")
                held = self.find(world, names[len(names) // 2])
                if held:
                    c = held[0]
                    reach = max([abs(p[1] - c[1]) for p in pts] + [abs(p[0] - c[0]) * 0.5625 for p in pts] + [1])
                    scale = round(max(scale, min(1.6, 45.0 / reach)), 2)
            ends = [m["points"][-1] for m in s["moves"] if m.get("stay") and m.get("points")]
            space = self.area_at(world, centre(ends)) if ends else []
            bw = max(q[0] for q in space) - min(q[0] for q in space) if space else 0
            bh = max(q[1] for q in space) - min(q[1] for q in space) if space else 0
            if space and (min(bw, bh) < 10 or self.area_share(world, space) < 0.3 * bw * bh / 100):
                # things gathering in a thin space (a band between two membranes): the camera goes close to them (job
                # k7, L13: the H⁺ of the intermembrane space were specks at scale 1.0)
                c, scale = centre(ends), max(scale, 1.6)
            if "kareeb se" in kaam:
                scale = 1.5
            if re.search(r"\bcamera\b[^;]{0,50}\bpaas\b", norm(row.get("dekhna"))):
                scale = max(scale, 1.25)        # "camera ... paas aaye" (jobs k12 and k13, L27: the camera stayed at 1.10)
            z = {"x": round(_clip(c[0], 20, 80)), "y": round(_clip(c[1], 25, 75)), "scale": scale}
        if any(str(x["id"]).startswith("ulat") for x in s["sketch"]):
            z = {"x": 50, "y": 50, "scale": 1.0}        # the swap's two arrows run between both sides: the whole picture
        spaces = [q for q in getattr(self, "line_spaces", []) if thin_space(q)]
        if spaces:
            # a new word set in a thin space, and its meaning on the next line: the camera leans in on the space (no further than
            # the player's lean, Navin's 1.3 of 24 November 2026; a true close-up is a dive into its own picture) so the
            # word reads inside it (Claude's demo v2 of 11.6.3b, 9 December 2026, L10-L11; job k10 stood at 1.25, the word
            # by the frame's edge, then went back to the whole picture for INTER and SPACE)
            here = [tuple(x["points"][0]) for x in s["sketch"] if x["kind"] == "text" and x.get("points")
                    and in_poly(spaces[0], x["points"][0])] or [tuple(into(spaces[0], centre(spaces[0])))]
            c = centre([list(q) for q in here])
            sp = span_at(spaces[0], c[0], c[1])
            thick = (sp[1] - sp[0]) if sp else 6.0
            z = {"x": round(_clip(c[0], 20, 80)), "y": round(_clip((sp[0] + sp[1]) / 2 if sp else c[1], 25, 75)),
                 "scale": round(min(studio_film.cam_turn(), max(1.25, 16.0 / max(thick, 1.0))), 2)}
        # this line's own names and words stay in the frame (job k6's look, 11.6.3b: "Thylakoid membrane" and "andar"
        # cut by the frame's edge); older names may leave a close-up, which the player keeps from being cut (job k7:
        # every name of the shot held the camera at 1.0 on L13 and L14)
        named = [] if spaces else [(p["x"], p["y"]) for p in s["pins"] if not p.get("card")]
        named += [tuple(x["points"][0]) for x in s["sketch"] if x["kind"] == "text" and x.get("points")]
        while z["scale"] > 1.0 and any(abs(x - z["x"]) > 50 / z["scale"] - 4 or abs(y - z["y"]) > 50 / z["scale"] - 4
                                       for x, y in named):
            z = dict(z, scale=round(max(1.0, z["scale"] - 0.1), 2))   # a name on the picture stays in the frame
        if z == self.last_zoom:                       # one step in or out, so the screen keeps moving
            z = dict(z, scale=round(z["scale"] + (0.06 if z["scale"] < 1.3 else -0.06), 2))
        self.last_zoom = z
        return z


def _crosses(points: list, box: tuple, loop: bool = False) -> bool:
    """Whether a road (a polyline in percent) passes through a box (x0, y0, x1, y1)."""
    pts = [p for p in points if isinstance(p, (list, tuple)) and len(p) >= 2]
    pairs = list(zip(pts, pts[1:])) + ([(pts[-1], pts[0])] if loop and len(pts) > 2 else [])
    if len(pts) == 1:
        pairs = [(pts[0], pts[0])]
    for a, b in pairs:
        steps = max(1, int(math.hypot(b[0] - a[0], b[1] - a[1])))
        for k in range(steps + 1):
            x, y = a[0] + (b[0] - a[0]) * k / steps, a[1] + (b[1] - a[1]) * k / steps
            if box[0] <= x <= box[2] and box[1] <= y <= box[3]:
                return True
    return False


def keep_words_off_roads(shots: list, kit=None, worlds=None) -> list:
    """A word written on the picture keeps off the roads that move under it while it stays (job k3's look, 11.6.3a L31
    and L35: L30's "zyada → kam" stood on the incense smell's road, and the smell hid under it for 1.6 s): it goes to the
    other side of its arrow, or up or down, to the first place no road of its lines crosses and that covers no face,
    kit thing (``kit(shot)``: CF₁'s head, ADP ...) or meeting. Returns what moved."""
    moved = []
    for shot in shots:
        rows = shot.get("sentences") or []
        keep_off = list(kit(shot) if kit else [])
        for i, s in enumerate(rows):
            arrows = {x["id"]: x["points"] for x in s.get("sketch") or [] if x.get("kind") == "arrow"}
            for said in s.get("sketch") or []:
                if said.get("kind") != "text" or not said.get("points") or said.get("keep"):
                    continue          # a word set on its own thing stays on it (job k8: INTER slid out of the band)
                roads, spots = [], list(keep_off)       # the roads under it from its line until it fades
                for later in rows[i:]:
                    if later is not s and any(u.get("id") == said["id"] for u in later.get("unsketch") or []):
                        break
                    roads += [(m.get("points") or [], bool(m.get("loop"))) for m in later.get("moves") or []]
                    spots += [tuple(r["at"]) for r in later.get("reacts") or [] if r.get("at")]
                if not roads:
                    continue
                half = 0.65 * len(str(said.get("text") or "")) + 1.5
                # nor onto the line's other words (job b3, L28: the band's title, stepped up off the electrons' road,
                # landed on "Low")
                words = [(o["points"][0], 0.65 * len(str(o.get("text") or "")) + 1.5) for o in s.get("sketch") or []
                         if o is not said and o.get("kind") == "text" and o.get("points")]

                def clear(at, first=False):
                    box = (at[0] - half, at[1] - 3.5, at[0] + half, at[1] + 3.5)
                    return not any(_crosses(pts, box, loop) for pts, loop in roads) and (first or not any(
                        abs(px - at[0]) < half + 3 and abs(py - at[1]) < 6 for px, py in spots)) and (first or not any(
                            abs(q[0] - at[0]) < half + h and abs(q[1] - at[1]) < 6 for q, h in words))
                x, y = said["points"][0]
                if clear((x, y), first=True):
                    continue
                tries = []
                if said["id"] in arrows and len(arrows[said["id"]]) == 2:
                    a, b = arrows[said["id"]]
                    tries.append(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 4.5))       # the arrow's other side
                tries += [(x, y + d) for d in (7, -7, 11, -11, 15, -15)]
                for tx, ty in tries:
                    at = (_clip(tx, 8, 92), _clip(ty, 6, BAND_TOP - 4))
                    if clear(at):
                        said["points"] = [[at[0], at[1]]]
                        moved.append((said["id"], [x, y], [at[0], at[1]]))
                        break
            # a name stays for the rest of its shot: it slides off the roads of its own line and the lines after
            # (job k6's rehearsal, L30: "Lumen" stood on the road of the H⁺ that go into the lumen)
            for pin in s.get("pins") or []:
                if pin.get("card") or pin.get("bubble") or not pin.get("label"):
                    continue
                roads = [(m.get("points") or [], bool(m.get("loop"))) for later in (rows[i:i + 1] if pin.get("naam") else rows[i:])      # (a painted thing's name goes with its line)
                         for m in later.get("moves") or [] if not m.get("loop")]
                if not roads:
                    continue
                half = 0.65 * len(str(pin["label"])) + 1.5
                others = keep_off + [(q["x"], q["y"]) for later in rows[:i + 1] for q in later.get("pins") or []
                                     if q is not pin]

                def free(at, first=False):
                    box = (at[0] - half, at[1] - 3.5, at[0] + half, at[1] + 3.5)
                    return not any(_crosses(pts, box, loop) for pts, loop in roads) and (first or not any(
                        abs(px - at[0]) < half + 4 and abs(py - at[1]) < 5 for px, py in others))
                x, y = float(pin["x"]), float(pin["y"])
                if free((x, y), first=True):
                    continue
                # a place's name moves only within the place (job k7, L10: "Intermembrane space" slid off the band onto
                # the matrix)
                world_ = (worlds(shot) if worlds else None) or {}
                own = area_of(world_, pin["label"])
                if not own:          # "neeche ka paani = stroma": the place the name names, as the placement engine
                    from bie.brain import jagah      # reads it (part 6, step 4; b2's L13 slid up off the lower water)
                    own = area_of(world_, jagah._place(world_, str(pin["label"]).split("=")[0]) or "")
                for dx, dy in ((0, 7), (0, -7), (half + 7, 0), (-half - 7, 0), (0, 11), (0, -11),
                               (half + 12, 0), (-half - 12, 0)):
                    at = (_clip(x + dx, half + 2, 98 - half), _clip(y + dy, 6, BAND_TOP - 4))
                    if own and not in_poly(own, list(at)):
                        continue
                    if free(at):
                        pin["x"], pin["y"] = at[0], at[1]
                        moved.append((pin["label"], [x, y], [at[0], at[1]]))
                        break
    return moved


def pin_label_box(pin: dict) -> tuple:
    """Where the player draws a pin's name (x0, y0, x1, y1): above its point, to the right of it left of x 62, to the
    left beyond (measured on job b3's frames: "proton gradient" at 71, 39 drew from about 52 to 66 across, 30 to 35)."""
    x, y, n = float(pin.get("x") or 0), float(pin.get("y") or 0), len(str(pin.get("label") or ""))
    w = 0.95 * n + 1.5
    return (x + 1, y - 10, x + 1 + w, y - 3) if x < 62 else (x - 4 - w, y - 10, x - 4, y - 3)


def keep_words_off_labels(shot: dict) -> list:
    """Words written on a line keep off the names and count chips that earlier lines of the shot left standing (job k14,
    11.6.3b: L32's "H⁺ / proton / hydrogen ion" stood under L31's "●●●● H⁺" chip, and L33's "HYDROGEN IONS" on the pin
    "Paani"). The line's words that stand together move together, to the nearest place clear of those and of the things
    on the picture (where moves end, what reacts, what arrows point at); an arrow that starts by them moves with them. A
    word set on its own thing (``keep``) and a ring's number stay. Returns what moved."""
    moved, standing, things, written = [], [], [], {}

    def box(x, y, text):
        half = 0.65 * len(str(text or "")) + 1.5
        return (x - half, y - 3.2, x + half, y + 3.2)

    def hits(b, among):
        return any(b[0] < o[2] and o[0] < b[2] and b[1] < o[3] and o[1] < b[3] for o in among)

    for s in shot.get("sentences") or []:
        for u in s.get("unsketch") or []:
            if not u.get("on"):
                written.pop(u.get("id"), None)      # wiped as the line starts: its place is the line's (job b1, L29)
        texts = [x for x in s.get("sketch") or [] if x.get("kind") == "text" and x.get("points")]
        things += [m["points"][-1] for m in s.get("moves") or [] if m.get("points")]
        things += [r["at"] for r in s.get("reacts") or [] if r.get("at")]
        things += [q for d in s.get("dher") or [] for q in d.get("spots") or []]
        things += [a["points"][-1] for a in s.get("sketch") or [] if a.get("kind") == "arrow" and a.get("points")]
        marks = [(float(p[0]) - 2.5, float(p[1]) - 2.5, float(p[0]) + 2.5, float(p[1]) + 2.5) for p in things]
        done = set()
        for t in texts:
            if id(t) in done:
                continue
            group = [u for u in texts if abs(u["points"][0][0] - t["points"][0][0]) < 4 and id(u) not in done]
            done.update(id(u) for u in group)
            if any(u.get("keep") or u.get("_to") or u.get("_skin") or str(u.get("text") or "").strip().isdigit()
                   for u in group) or all(len(str(u.get("text") or "").strip()) <= 1 for u in group):
                continue        # set on its own thing, a ring's number or a mark on an arrow ("?"): it stays with it
            if not any(hits(box(*u["points"][0], u.get("text")), standing + list(written.values())) for u in group):
                continue
            tries = sorted(((dx, dy) for dx in (0, -10, 10, -18, 18) for dy in (0, 7, -7, 11, -11, 15, -15, 19, -19)
                            if dx or dy), key=lambda d: math.hypot(d[0], d[1] * 1.5))
            for dx, dy in tries:
                spots = [(u["points"][0][0] + dx, u["points"][0][1] + dy, str(u.get("text") or "")) for u in group]
                if any(y < 6 or y > BAND_TOP - 4 or x - 0.65 * len(t) - 1.5 < 2 or x + 0.65 * len(t) + 1.5 > 98
                       for x, y, t in spots):
                    continue
                if not any(hits(box(x, y, t), standing + list(written.values()) + marks) for x, y, t in spots):
                    for a in s.get("sketch") or []:
                        if a.get("kind") == "arrow" and a.get("points") and any(
                                abs(a["points"][0][0] - u["points"][0][0]) < 0.65 * len(str(u.get("text") or "")) + 6 and
                                abs(a["points"][0][1] - u["points"][0][1]) < 6 for u in group):
                            a["points"][0] = [round(a["points"][0][0] + dx, 1), round(a["points"][0][1] + dy, 1)]
                    for u, (x, y, _) in zip(group, spots):
                        moved.append((u.get("id"), list(u["points"][0])))
                        u["points"] = [[round(x, 1), round(y, 1)]]
                    break
        for p in s.get("pins") or []:
            if not p.get("card") and not p.get("naam"):      # (a painted thing's name goes with its line, and leaves its room free)
                standing.append(box(float(p["x"]), float(p["y"]), p.get("label")))
        groups = ((s.get("count") or {}).get("groups") or [])
        if groups:
            c = s["count"]
            beads = sum(int(g.get("n") or 0) for g in groups)
            half = 1.6 * min(beads, 12) + 0.65 * len(str(groups[-1].get("label") or "")) + 2
            standing.append((float(c.get("x", 50)) - half, float(c.get("y", 86)) - 3, float(c.get("x", 50)) + half,
                             float(c.get("y", 86)) + 3))
        for u in s.get("unsketch") or []:
            written.pop(u.get("id"), None)          # wiped words free their place
        for x in s.get("sketch") or []:
            if x.get("kind") == "text" and x.get("points"):
                written[x.get("id") or id(x)] = box(*x["points"][0], x.get("text"))
    return moved


def big_half(w: dict) -> float:
    """Half the width of a big word as the player draws it: a word longer than 13 letters is drawn smaller, a count is not."""
    n = len(str(w.get("text") or ""))
    return 1.2 * (n + 3) + 1.5 if w.get("do") == "count" else 1.3 * min(13, n) + 1.5


def big_words_clear(shot: dict, standing: list | None = None) -> list:
    """A big word (a new term, its split parts, a count) stands clear of the names on the picture, of the question card and
    of the other big words still there (12.2d: "OX" on the name "oxidation sirf O₂ se" for four lines; 12.6a: "FAVOURED"
    under its question): the free place nearest to where it was. The things that act on the line are kept clear too where
    there is room. ``standing``: the names earlier shots of the same picture left on it, which come back with it (kept up
    to date here). Returns what moved."""
    moved, names, words = [], standing if standing is not None else [], {}
    hits = lambda b, among: any(b[0] < o[2] and o[0] < b[2] and b[1] < o[3] and o[1] < b[3] for o in among)
    for s in shot.get("sentences") or []:
        here = []
        for p in s.get("pins") or []:
            wide, x, y = 1.12 * len(str(p.get("label") or "")) + 2, float(p.get("x") or 50), float(p.get("y") or 50)
            if p.get("card"):
                here.append((50 - wide / 2, 8, 50 + wide / 2, 16))
            else:                                       # a name's box stands beside its place, a line's length away
                x0 = x + 4 if x < 62 else x - 4 - wide
                here.append((x0, y - 11, x0 + wide, y - 3))
        if str(s.get("roman") or "").rstrip().endswith("?"):
            here.append((6, 0, 94, 17))
        count = s.get("count") or {}
        if count.get("groups"):
            here.append((float(count["x"]) - 10, float(count["y"]) - 4, float(count["x"]) + 10, float(count["y"]) + 4))
        things = [m["points"][-1] for m in s.get("moves") or [] if m.get("points") and not m.get("loop")] + \
            [r["at"] for r in s.get("reacts") or [] if r.get("at")]
        acting = [(p[0] - 5, p[1] - 7, p[0] + 5, p[1] + 9) for p in things]
        for w in s.get("words") or []:
            text = str(w.get("text") or "")
            if w.get("do") == "gone":
                words.pop(text, None)
            if w.get("do") not in ("show", "split", "count") or not isinstance(w.get("x"), (int, float)):
                continue
            if w["do"] == "split" and text in words:    # its parts open from where the whole word stands
                x, y = words[text][4:]
                w["x"], w["y"] = x, y
                half = sum(1.3 * min(13, len(str(q))) + 4 for q in w.get("parts") or [])
                words[text] = (x - half, y - 5, x + half, y + 5, x, y)
                continue
            split = next((q for q in s["words"] if q.get("do") == "split" and q.get("text") == text), None)
            half = max(big_half(w),
                       sum(1.3 * min(13, len(str(q))) + 4 for q in (split or {}).get("parts") or []))
            half = min(half, 48.0)
            taken = names + here + [v[:4] for k, v in words.items() if k != text]
            box = lambda x, y: (x - half, y - 4.6, x + half, y + 4.6)
            x, y = min(max(float(w["x"]), half + 1), 99 - half), min(float(w.get("y") or 14), BAND_TOP - 7)     # above the subtitle
            if hits(box(x, y), taken):
                spots = sorted(((px, py) for px in range(4, 97, 4) for py in range(8, 77, 4) if half + 1 <= px <= 99 - half),
                               key=lambda q: math.hypot(q[0] - x, 1.3 * (q[1] - y)))
                at = next((q for q in spots if not hits(box(*q), taken + acting)), None) or next((q for q in spots if not hits(box(*q), taken)), None)
                if at:
                    moved.append((text, [x, y], list(at)))
                    x, y = float(at[0]), float(at[1])
            w["x"], w["y"] = round(x, 1), round(y, 1)
            words[text] = (*box(x, y), x, y)
        for p in s.get("pins") or []:                   # afterwards a structure's name stays small on it (G2)
            if not p.get("card") and not p.get("passing") and not studio_film.molecule_name(str(p.get("label") or "")):
                half = 0.55 * len(str(p.get("label") or "")) + 1
                names.append((float(p["x"]) - half, float(p["y"]) - 3, float(p["x"]) + half, float(p["y"]) + 3))
    return moved


def one_size(shot: dict) -> None:
    """One kind of thing, one size in a shot. A thing on its own is drawn at least big enough to see on a phone (the
    player's floor); a crowd of its kind was drawn at its own small size beside it. Job k14 (11.6.3b, L16-27): one big
    H⁺ stood ten lines among eight small ones. Navin, telling demo v2 apart (10 December 2026): "h2o ke molecule chhote
    hai A mein", a fault of the demo. So where a shot shows one of a kind on its own beside a crowd of it, the crowd
    takes the same floor (``floor``) and the one that came up big (a shone H⁺, 2.2) comes down to it."""
    crowds = {m.get("what") for s in shot.get("sentences") or [] for m in s.get("moves") or []
              if m.get("what") and m.get("crowd")}
    alone = {m.get("what") for s in shot.get("sentences") or [] for m in s.get("moves") or []
             if m.get("what") in crowds and not m.get("crowd") and not m.get("loop")}
    for s in shot.get("sentences") or []:
        for m in s.get("moves") or []:
            if m.get("what") in alone:
                if m.get("crowd"):
                    m["floor"] = True
                elif m.get("stay") and float(m.get("size") or 0) > 1:
                    m["size"] = 0


SIDES = re.compile(r"(?i)\bba+y[ae]?i?n?\s+([^,;]{2,30}?)\s*[,;]\s*da+y[ae]?i?n?\s+([^,;]{2,30})")


def halves(rows: list) -> tuple | None:
    """A comparison drawn as two halves (shape tulna, its dekhna "baayein thylakoid, daayein mitochondria"): the two
    names the player writes over the halves (rule N6; Claude's demo v2 titled its two halves, 10 December 2026)."""
    for row in rows:
        if str(row.get("shape")) != "tulna":
            continue
        m = SIDES.search(str(row.get("dekhna") or ""))
        if m:
            left, right = (re.sub(r"(?i)(\s+(mein|me|par|pe|khule|khula|khuli|band|dikhe|dikhein|dikhta|saath))+$", "",
                                  x.strip()) for x in m.groups())
            if len(left.split()) <= 3 and len(right.split()) <= 3:
                return left[:1].upper() + left[1:], right[:1].upper() + right[1:]
    return None


def write(chhaya: dict, maps: dict, lines: list, title: str = "", look: str = "", flips: dict = None,
          states: dict = None) -> tuple:
    """The film form for a chhaya on its maps (and the flip-books placed on its pictures, ``"S7|0": [frames]``), and a
    report: the gaps code could not fill, per line."""
    from bie.brain import jagah                    # the placement engine (part 6, step 4) reads this module's helpers
    w = Writer(chhaya, maps, lines, flips, states)
    shots = w.shots()
    w.feelings(shots)
    tasveer_karo.kone(shots)
    tasveer_karo.chalta_rahe(shots)
    tasveer_karo.sawaal_khula(shots)
    tasveer_karo.shabd_saaf(shots)
    tasveer_karo.saath_jaaye(shots)
    settled = jagah.settle(shots, chhaya, maps)    # one pass: true places, no heaps, names on their things, bubbles clear
    keep_words_off_roads(shots, lambda shot: w.kit_points(w.worlds.get(norm(shot.get("place") or "")) or {}),
                         lambda shot: w.worlds.get(norm(shot.get("place") or "")) or {})
    standing_names: dict = {}
    for shot in shots:
        one_size(shot)
        keep_words_off_labels(shot)
        big_words_clear(shot, standing_names.setdefault(norm(shot.get("place") or ""), []))
        for s in shot.get("sentences") or []:
            for x in s.get("sketch") or []:
                x.pop("keep", None)
    film = {"title": title or str(chhaya.get("film") or ""), "look": look or str(maps.get("look") or
            "one look across the film: photoreal structural-biology cutaways for molecules, real photographs for people and "
            "everyday places, soft natural light"), "shots": shots}
    if w.molecules:                                # the chhaya's own molecules, drawn from their smiles (any chapter)
        film["molecules"] = w.molecules
    used = {str(x.get("what")) for shot in shots for s in shot.get("sentences") or []
            for x in (s.get("moves") or []) + (s.get("dher") or []) + (s.get("raftaar") or []) + [dict(what=q) for h in s.get("hote") or [] for q in hote_hue.cheezein(h)] + [y for r in s.get("reacts") or []
                                               for y in (r.get("inputs") or []) + (r.get("outputs") or [])]}
    said = {k: v for k, v in w.said.items() if k in used}
    if said:                                       # the names the player's timing and the checks know a thing by
        film["said"] = said
    unsketch_drawn(shots, getattr(w, "sketches_dropped", set()))
    asked = socho_lagao(shots, chhaya)
    fixed = theek(film)
    return film, {"gaps": w.gaps, **({"socho": asked} if asked else {}), "shots": len(shots), "lines": sum(len(s["sentences"]) for s in shots),
                  "jagah": settled, **({"fixed": fixed} if fixed else {}),
                  **({"karo": sorted(w.karo_lines)} if w.karo_lines else {}), **({"haalat": w.haalat} if w.haalat else {}), **({"phool": w.phool} if w.phool else {})}


def unsketch_drawn(shots: list, dropped: set) -> None:
    """A line that shows its change atom by atom drops the ring the old way put on the same molecule (``badle_alone``):
    a later line's unsketch of that ring goes too, so no line takes away what was never drawn."""
    if not dropped:
        return
    for shot in shots:
        drawn = set()
        for s in shot.get("sentences") or []:
            drawn |= {x.get("id") for x in s.get("sketch") or []}
            if s.get("unsketch"):
                s["unsketch"] = [u for u in s["unsketch"] if u.get("id") not in dropped or u.get("id") in drawn]


def socho_lagao(shots: list, chhaya: dict) -> list:
    """The learner's own turn (Navin, 24 December 2026, 08:05: "Agar tumhari film dekhne ke baad main concept samajh jaun,
    uska kaaran bata sakun aur naye example par laga sakun, tab woh pass hai"): when a film changes two or more amino
    acids atom by atom, the shared model of their entry (``saancha.amino``) asks two questions it can answer itself:
    before the first amino acid whose change has not been shown yet, "pehle socho" (which station, from its carbons), on
    the line before it; and at the film's last line, "ulta socho" (a station's molecule taking NH₂ back: which amino
    acid). The player waits for a tap (or a few seconds) and says why. Returns what was asked, one line each."""
    from . import molecule_badlaav
    from .saancha import amino as amino_model
    kosh = [v for v in chhaya.get("vastu_kosh") or [] if v.get("smiles")]
    leaves = {}
    for v in kosh:
        try:
            left = molecule_badlaav.bina_amino(v["smiles"])
        except Exception:
            left = ""
        if left:
            leaves[str(v["naam"])] = (v["smiles"], left)
    stations = {str(v["naam"]): v["smiles"] for v in kosh
                if any(molecule_badlaav.pehchaan_ek(v["smiles"], left) for _, left in leaves.values())}
    amino = {n: sm for n, (sm, left) in leaves.items()
             if any(molecule_badlaav.pehchaan_ek(s, left) for s in stations.values())}
    if len(amino) < 2:
        return []
    model = amino_model.bano(amino, stations)
    ids = {n: amino_model._id(n, sm) for n, sm in amino.items()}
    by_kit = {actor(n): i for n, i in ids.items() if actor(n)}
    lines = [s for shot in shots for s in shot.get("sentences") or []]
    seen, asked, first_new = set(), [], None
    for k, s in enumerate(lines):
        mine = [by_kit[b["a"]["what"]] for b in s.get("badle") or [] if b["a"]["what"] in by_kit]
        new = [m for m in mine if m not in seen]
        if new and seen and first_new is None and k > 0:
            first_new = (k, new[0])
        seen |= set(mine)
    if not seen:
        return []
    order = list(ids.values())
    pehle = first_new[1] if first_new else ""
    ulta = next((a for a in reversed(order) if a != pehle and a in seen), "")
    q = amino_model.socho(model, pehle=pehle, ulta=ulta)
    if q.get("pehle") and first_new:
        lines[first_new[0] - 1]["socho"] = q["pehle"]
        asked.append(f"before line {first_new[0] + 1}: {q['pehle']['sawaal']}")
    if q.get("ulta") and not lines[-1].get("socho"):
        lines[-1]["socho"] = q["ulta"]
        asked.append(f"after line {len(lines)}: {q['ulta']['sawaal']}")
    return asked


def theek(film: dict) -> list:
    """Pakdo to theek karo (Navin, 21 December 2026, 12:11: "kya fayda ... jab wo use hi na kare system jab unki jarurat
    ho"): a fault BIE's own film checks (``studio_film.problems``) name, mended here by code before the form is checked,
    built or shown, when the mend is sure. A mend is added here only once it is shown not to take good showing away: on
    heading 12.6's seven films (21 December) most of the 98 reported faults were the checks' own misreadings of Hinglish
    lines (a part named by what it is, "sugar" for sucrose, "is tukde" for the carbon piece, "tel" too short to count;
    moving said as "bhejti" or "nikaal kar"; a mapping pin taken for every "station"), and mending them would have taken
    the showing out. Those are mended in the checks (``studio_film``), not in the film. Mended here:

    - an act that needs a place (``toward``) and has none: the player has nowhere to take it, so it glows (12.6b's
      "open on fats_box", 12.6g's "leave on nh2").

    Returns what was mended, one line each."""
    from .studio_film import TOWARD, _point
    fixed = []
    for number, shot in enumerate(film.get("shots") or [], 1):
        sid = shot.get("id") or f"shot {number}"
        for k, s in enumerate(shot.get("sentences") or [], 1):
            for act in s.get("acts") or []:
                do = act.get("do")
                if do in TOWARD and not _point(act.get("toward") or []):
                    act.update(do="glow", toward=[], turns=0)
                    act.pop("rider", None)
                    fixed.append(f"{sid} sentence {k}: part {act.get('part')!r}: {do} needs a place to go and has none; "
                                 "it glows")
    return fixed


FIXABLE = ("badlaav", "raasta", "dekhna", "cheezein", "shabd")


def keep_shots(passed: dict, film: dict, again) -> tuple:
    """A passed film continued (Navin, 11 December 2026, on job b3: "Maine original mein bas teen changes karne ko bola
    tha ... Original was ok in all other aspects"): the form written now keeps every shot of the film he passed, as it
    was, except the shots his notes name (``again``, shot ids), which take today's form. A shot whose spoken lines are
    not the passed film's is formed again too (its lines changed), and said. Returns (film, {"kept": [...],
    "formed_again": [...], "changed_lines": [...]})."""
    again = {str(x).strip() for x in again or [] if str(x).strip()}
    old = {str(s.get("id")): s for s in passed.get("shots") or []}
    unknown = sorted(again - {str(s.get("id")) for s in film.get("shots") or []})
    if unknown:
        raise ValueError(f"form_again: no such shots in this film: {', '.join(unknown)}")
    out, said = copy.deepcopy(film), {"kept": [], "formed_again": [], "changed_lines": []}

    def spoken(shot):
        return [re.sub(r"\s+", " ", str(x.get("roman") or "")).strip() for x in shot.get("sentences") or []]
    for k, shot in enumerate(out.get("shots") or []):
        sid = str(shot.get("id"))
        was = old.get(sid)
        if sid in again:
            said["formed_again"].append(sid)
        elif was is None or spoken(was) != spoken(shot):
            said["changed_lines"].append(sid)
        else:
            out["shots"][k] = copy.deepcopy(was)
            said["kept"].append(sid)
    return out, said


def apply_fixes(chhaya: dict, fixes: dict) -> tuple:
    """The planner's corrections of the chhaya's lines, for this film (job b1, 11.6.3d, 10 December 2026: the plan found
    two science faults, NADPH made on line 2 from electrons alone and line 33's H⁺ pushed through the bilayer, and wrote
    them "for BIE's writer"; code made the film from the uncorrected lines, so the faults were on the screen).

    ``fixes`` is the planner's fixes.json: {"lines": {"<n>": {"badlaav" | "raasta" | "dekhna" | "shabd": str,
    "cheezein": [str], "why": str}}}. Only these fields of an existing line change; a line's world, kriya and words
    never do (the shots and the pictures were planned on them). Returns the corrected chhaya (a copy) and what changed,
    one line each, for the report; a fix that is not one of these is named there and left out."""
    import copy
    out, changed = copy.deepcopy(chhaya), []
    rows = {int(r.get("n") or 0): r for r in out.get("lines") or []}
    for key, fix in ((fixes or {}).get("lines") or {}).items():
        try:
            n = int(str(key).strip())
        except ValueError:
            changed.append(f"line {key!r}: not a line number; left out")
            continue
        row = rows.get(n)
        if row is None or not isinstance(fix, dict):
            changed.append(f"line {n}: no such line in the chhaya; left out")
            continue
        for field, value in fix.items():
            if field == "why":
                continue
            if field not in FIXABLE:
                changed.append(f"line {n}: {field} is not changed by a fix (only {', '.join(FIXABLE)}); left out")
                continue
            if field == "cheezein":
                if not (isinstance(value, list) and value and all(isinstance(x, str) and x.strip() for x in value)):
                    changed.append(f"line {n}: cheezein must be a list of names; left out")
                    continue
                value = [x.strip() for x in value]
            elif not isinstance(value, str):
                changed.append(f"line {n}: {field} must be text; left out")
                continue
            if row.get(field) != value:
                changed.append(f"line {n} {field}: {row.get(field)!r} -> {value!r}")
                row[field] = value
    return out, changed


def needs(chhaya: dict, lines: list) -> dict:
    """What the film's pictures must hold before code can write its form: the shots (id, world, lines) and, per world,
    what its map must give (``names`` to place, its ``people``, cut ``parts``, water ``levels``, the ``air`` a smell
    fills, a ``flow`` behind its lines, the world it is a closer look into, ``dive_from``, and the analogy it may turn
    to line up with, ``turn_after``). Worked out by writing the form once with no maps and recording every lookup."""
    w = Writer(chhaya, {"worlds": {}}, lines)
    shots = w.shots()
    outline = [{"id": sh["id"], "world": sh["place"], "same_as": sh["visual"]["same_as"],
                "lines": [int(r) for r in range(0)] or [w.rows.index(r) + 1 for r in w.rows
                                                         if norm(r.get("duniya")) == norm(sh["place"])
                                                         and w.text(r) in [x["roman"] for x in sh["sentences"]]]}
               for sh in shots]
    wants = {}
    for name, want in w.wants.items():
        want = dict(want, names=sorted({x for x in want["names"] if x}, key=str.lower))
        wants[name] = want
    return {"shots": outline, "worlds": wants}

