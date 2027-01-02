"""The fixed form on a painted picture: what a line says happens is written down in a few exact words, and code shows exactly that (1 January 2027).

Why. BIE was given a heading it had never seen (Water, 11.10.4) and made its film alone. One who heard nothing and did not know the lines (``mook``) understood 15 of its 41 lines. Code had guessed each line's showing from
free words, and the guesses went wrong in the same few ways, whatever the subject: one cell lit where the line spoke of the pair; a word standing in the air; a sugar flying out where the line says that sugar is no longer made;
"more" and "less" said and nothing seen to fall. The fixed form (``chhaya_film.KARO_VERBS``) could light, name and point; on a painting it had no word for the thing that Navin asks of every line: the state at the beginning, what happens,
and the state at the end ("Har narrated kriya ka initial state, actual process, cause aur final result visually samajh aana chahiye", 30 December 2026).

So it has those words now (``KRIYA``): a thing goes from here to there, so many of it, and is let in, turned back, stuck or used up; so many of a thing stand in a place, and become more or fewer on the word; a crowd works fast, then
slowly; things become other things; the picture itself goes from one of its drawn states to another; something presses on its wall. And a place that no map has ("both guard cells") is given by the one who looks at the picture, as an
oval on it. No subject is known here; what is drawn is BIE's own, on the heading's own picture."""
from __future__ import annotations

import math
import re

KRIYA = {
    "chale": "a thing goes from one place to another: {\"chale\": thing, \"se\": place, \"tak\": place, \"kitne\": how many (1 to 8, one unless given), \"phir\": what becomes of it there: \"rahe\" (it stays there), \"laute\" (it is turned "
             "back: the way is shut), \"atke\" (it is stuck there), \"ghul\" (it is used up there and gone), \"chaal\": \"tez\" or \"dheema\" (optional)}. Light goes this way too. A cut part of the picture goes with \"tak\" alone",
    "ginti": "so many of a thing stand in a place, and their number changes on the word: {\"ginti\": thing, \"par\": place, \"pehle\": how many stand there as the line begins, \"kitne\": how many at its end (0 to 12), \"aaye\": the place the new "
             "ones come from, \"jaaye\": the place to which those go that leave (both optional), \"chaal\": how lively they are, \"ruka\", \"dheema\" or \"tez\", or two of these [before the word, after it], \"chamak\": 1 when they react with each other "
             "(small sparks, more the livelier they are), \"phoote\": 1 when each parts into two and they double (a dividing cell)}. This is how more and less, much and little, rising and falling are shown",
    "raftaar": "how fast a thing comes, goes or is made, and that it changes on the word: {\"raftaar\": thing, \"se\": where it comes from or is made, \"tak\": to where it goes, \"pehle\": how fast as the line begins, \"kitne\": how fast after the word "
               "(both 0 to 3: 0 none at all, 1 one now and then, 3 a stream), \"phir\": \"laute\" when it is turned back there (optional)}. This is how a making or a flow slows, stops, starts or quickens",
    "badle": "things become other things there: {\"badle\": [what goes in], \"ban\": [what comes out], \"par\": place}; a thing twice in a list is two of it",
    "haalat": "the picture goes from the state it is in to another of its drawn states: {\"haalat\": the state's name}; it stays so for the next lines. Two of them on one line: as the first the line begins, and it goes to the second on its word",
    "dabaav": "something presses on its wall: {\"dabaav\": place, \"disha\": \"bahar\" (from inside) or \"andar\" (from outside), \"zor\": 1, 2 or 3}",
    "jeev": "a small living thing moves as it does in life: {\"jeev\": \"cilia\" (a row of them beats in waves), \"flagellum\" (a cell that swims by it) or \"amoeba\", \"par\": where it is, \"tak\": to where it goes (not for cilia), \"disha\": \"right\" or \"left\", the way in which "
            "cilia carry what lies on them}",
    "lau": "the flame of what burns (a candle, a lamp, a burner, a splinter): {\"lau\": thing, \"pehle\": how well it burns as the line begins, \"kitni\": how well at its end (0: it is out and smokes, 0.4: small, 1: well)}. It stays so for the next lines. The thing is painted without its flame",
    "hatao": "a painted thing is taken away, and its place stands empty: {\"hatao\": thing}; it stays away until \"laao\": {\"laao\": thing} puts it back. (Each is a cut part of the picture.) This is how one thing of several is left out in a trial",
    "laao": "what was taken away comes back: {\"laao\": thing}",
    "bole": "someone in the picture says it aloud, in a bubble by the mouth: {\"bole\": words, \"par\": person}",
    "paimana": "how much of it there is, on a gauge in a corner of the screen that rises or falls on the word: {\"paimana\": its name, \"roop\": \"thermometer\", \"battery\", \"bottle\", \"gilaas\", \"baalti\", \"chammach\", \"parakhnali\" (a test tube; with \"rang\": [the colour before, the colour after] what is in it changes its colour) or \"meter\", \"pehle\": how full as the line begins, \"kitne\": how full at its "
               "end (both 0 to 1)}. A gauge that is painted cannot move; this one does",
    "sau": "a hundred parts of a thing, in a corner of the screen, and some of them: {\"sau\": thing, \"kitne\": how many of the hundred are lit, \"gaye\": how many of them are gone (0 to 100)}. For percent, and for \"one part in a hundred\"",
}
SAATH = {"se", "kitne", "phir", "chaal", "pehle", "aaye", "jaaye", "chamak", "ban", "disha", "zor", "mota", "kata", "kaata", "roop", "gaye", "raah", "kona", "rang", "phoote", "naam", "kitni", "khane", "yahin", "faile"}      # what may stand beside them
PHIR = {"rahe": "", "laute": "rok", "atke": "atak", "ghul": "ghul"}             # what becomes of it there → the way the player has it go (studio_player ``manner``)
CHAAL = {"ruka": 0.0, "dheema": 0.6, "tez": 2.4}
SABSE = 12                                      # so many of one thing in a place, at the most: an eye still sees how many they are
EK = 8                                          # so many go at once
TEZI = 3                                        # how fast a thing comes at the most ("raftaar"); the player has each as so many a second
KIRAN = 2.6                                     # so far from each other two rays of light run, in percent of the width
TEER = 6                                        # so many arrows press on a wall
GOL_BADA = 17.0                 # percent of the width: a ring wider than this holds the picture, and points at nothing
JAGAH_BADI = re.compile(r"(?i)\b(andar|bahar|hawa|aasmaan|ghol|stroma|lumen|paani|mitti|zameen|deewar|kamra|khet|kheton?|samundar|nadi)\b")      # what is a wide place, and may well have things in it
GHERE = 28                                      # points of an oval
CHHOTI = ("anu", "kan")                         # sizes at which a thing is seen as a bead when BIE has no drawing of it
DIKHTI = ("sharir", "roz", "lab", "bhoo")       # sizes at which one sees matter and no molecules: the water in a root is drops and a stream there (a heap of H₂O models lay by a bottle as large as the bottle, 11.10.4c)
# what a thing looks like by the form that its own name says, for whatever it is made of: drops, a stream, vapour, moving air, coins, a ball
ROOP = ((re.compile(r"(?i)\b(?:boond\w*|drops?|aansu|paseen\w*)\b"), "drop", "blue"), (re.compile(r"(?i)\b(?:dhaar\w*|paani ka bahaav|stream)\b"), "water", "blue"),
        (re.compile(r"(?i)\b(?:bhaap|dhuan|dhuaan|dhuen|steam|vapou?r|smoke|kohra)\b"), "bhaap", "white"),
        (re.compile(r"(?i)\b(?:thandak|thand|thandi hawa|neel[ie] lehr\w*)\b"), "hawa", "blue"), (re.compile(r"(?i)\b(?:garam hawa|garmi|loo|heat)\b"), "hawa", "red"), (re.compile(r"(?i)\b(?:hawa|air|wind|jhonk\w*|saans)\b"), "hawa", "white"),
        (re.compile(r"(?i)\b(?:sikk\w*|rupa\w*|coins?|paise|paisa)\b"), "sikka", "gold"), (re.compile(r"(?i)\b(?:gend\w*|balls?|kankad\w*|patthar\w*|goli|goliyan)\b"), "gend", "red"),
        (re.compile(r"(?i)\b(?:bulbul\w*|bubbles?)\b"), "bubble", "white"), (re.compile(r"(?i)\b(?:bacteri\w*|jeevanu\w*)\b"), "jeevanu", "green"), (re.compile(r"(?i)\b(?:magnifier|magnifying glass|aati?shi sheesha|khojne wala lens)\b"), "lens", "white"),
        (re.compile(r"(?i)\b(?:daan[ae]|grains?|granules?)\b"), "daana", "white"), (re.compile(r"(?i)\b(?:bindu|dots?)\b"), "dot", "gold"), (re.compile(r"(?i)\b(?:chingari\w*|sparks?|(?:energy|urja)\s+(?:ki|ka|ke)\s+(?:chamak|chingari|lehar|packets?|pulse|jhatka)|excitation)\b|^\s*(?:urja|energy)\s*$"), "spark", "gold"), (re.compile(r"(?i)\b(?:dhoop|kiran\w*|ujala)\b"), "light", "gold"))
DRAV = re.compile(r"(?i)\b(?:paani|pani|jal|water|ghol|ras|khoon|tel|doodh|boond\w*)\b")      # what is wet: at sizes that one sees it goes as drops, and as a stream along a way that the picture has for it
MAND = re.compile(r"(?i)^\s*(?:naya |purana |jama )?(?:starch|mand|glycogen)\s*$")
BAHTE = ("drop", "water", "bhaap", "hawa", "bubble")      # never one alone, unless the line says one
JEEV = {"cilia": "gold", "flagellum": "green", "amoeba": "blue"}      # what lives and moves by itself in the player (``jeevStep``), and its colour when the form gives none
ROK_DOOR = 20                                   # what is stopped at a place comes from at least so far
MUH = 7                                         # a way that ends so near the place leads into it: nothing bends back to the point that the map has for its middle
PAAS_RAAH = 13                                  # so near a painted way the two ends of a going lie, and it goes along that way
PAIMANE = {"thermometer": 1, "battery": 2, "bottle": 3, "gilaas": 4, "chammach": 5, "baalti": 6, "parakhnali": 7, "meter": 8}      # the gauge's looks (card naap.star); a meter with a needle is a card of its own
STATE = re.compile(r"^(.*?)-(\d+)$")


# ---- the places that only the maker of the form has named ------------------------------------------------------------------
def oval(at, ghera) -> list:
    """An oval's outline in percent of the picture: its middle, and how far it reaches across and down from it."""
    return [[round(at[0] + ghera[0] * math.cos(2 * math.pi * k / GHERE), 1), round(at[1] + ghera[1] * math.sin(2 * math.pi * k / GHERE), 1)] for k in range(GHERE)]


def jagah_problems(jagah, worlds: dict) -> list:
    """What is wrong with the places that the form adds: {world: {name: {"at": [x, y], "ghera": [across, down]}}}."""
    from .chhaya_film import norm
    out = []
    for world, names in (jagah or {}).items() if isinstance(jagah, dict) else []:
        if norm(world) not in worlds or not isinstance(names, dict):
            out.append(f"jagah {world!r}: not a world of these lines")
            continue
        for name, v in names.items():
            at, ghera = (v or {}).get("at") if isinstance(v, dict) else None, (v or {}).get("ghera") if isinstance(v, dict) else None
            number = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool)
            if not (isinstance(at, list) and len(at) == 2 and all(number(c) and 0 <= c <= 100 for c in at)):
                out.append(f"jagah {world!r}, {name!r}: at is [x, y] in percent of the picture")
            elif ghera is not None and not (isinstance(ghera, list) and len(ghera) == 2 and all(number(c) and 1 <= c <= 50 for c in ghera)):
                out.append(f"jagah {world!r}, {name!r}: ghera is [how far it reaches to each side, how far up and down], in percent of the picture")
    return out


def jodo_jagah(maps: dict, jagah) -> dict:
    """The maps with those places in them, kept apart from the map's own (``apni``), so that only the fixed form finds them."""
    from .chhaya_film import norm
    if not isinstance(jagah, dict) or not jagah:
        return maps
    mine = {norm(k): v for k, v in jagah.items() if isinstance(v, dict)}
    return dict(maps, worlds={k: dict(w, apni={norm(n): v for n, v in mine[norm(k)].items() if isinstance(v, dict) and v.get("at")}) if norm(k) in mine and isinstance(w, dict) else w for k, w in (maps.get("worlds") or {}).items()})


def naapwali(maps: dict, chhaya: dict) -> dict:
    """{a world's name: its map, with the size at which it is seen ("naap")}: what is water in a root is a molecule by an enzyme. The given maps stay as they are."""
    from .chhaya_film import norm
    size = {norm(d.get("naam")): str(d.get("scale") or "") for d in chhaya.get("duniya") or []}
    out = {norm(k): dict(v) if isinstance(v, dict) else v for k, v in (maps.get("worlds") or {}).items()}
    for k, v in out.items():
        if isinstance(v, dict) and size.get(k):
            v["naap"] = size[k]
    return out


def kahan(world: dict, naam) -> list:
    """Where a name of the form is: a place it has given itself, or one of the picture's map; []."""
    from . import chhaya_film
    mine = (world.get("apni") or {}).get(chhaya_film.norm(naam))
    return [float(c) for c in mine["at"]] if mine else chhaya_film.karo_point(world, naam)


def ghera_ka(world: dict, naam) -> list:
    """The outline of a name of the form: its own oval, or the one that the eyes found in the picture when it can be lit; []."""
    from . import chhaya_film
    mine = (world.get("apni") or {}).get(chhaya_film.norm(naam))
    if mine:
        return oval(mine["at"], mine["ghera"]) if mine.get("ghera") else []
    poly = chhaya_film.area_of(world, naam)
    at = kahan(world, naam)
    part = chhaya_film.part_of(world, naam) or {}
    if len(poly) >= 3 and tukda(poly, part):                             # one of two guard cells was lit, and one of three enzymes (11.10.4 b, lines 17 and 35): the whole of it is lit
        x0, y0, x1, y1 = part["box"]
        return oval([(x0 + x1) / 2, (y0 + y1) / 2], [(x1 - x0) / 2, (y1 - y0) / 2])
    box = part.get("box") or []      # what is known to be cut out is as large as its cut: an outline that ran over the whole leaf is not that of its guard cells (11.10.4 b lines 14 and 15)
    if len(poly) >= 3 and len(box) == 4:
        xs, ys = [q[0] for q in poly], [q[1] for q in poly]
        if max(xs) - min(xs) > 1.5 * (box[2] - box[0]) + 3 or max(ys) - min(ys) > 1.5 * (box[3] - box[1]) + 3:
            return []
    if len(poly) >= 3 and not JAGAH_BADI.search(str(naam)):              # an outline grown by its colour alone that holds three other named things has run over them: a shut pore was lit as the whole leaf
        row = next((v for k, v in (world.get("areas") or {}).items() if chhaya_film.norm(k) == chhaya_film.norm(naam)), {})
        others = [q for k, v in (world.get("at") or {}).items() if chhaya_film.norm(k) != chhaya_film.norm(naam) for q in [v[0] if v and isinstance(v[0], list) else v] if q and chhaya_film.in_poly(poly, q)]
        if row.get("by") == "grow" and float(row.get("share") or 0) > 12 and len(others) >= 3:
            return []
    return poly if len(poly) >= 3 and at and chhaya_film._solid(poly) >= chhaya_film.RAGGED_SOLID else []      # (a ragged scrap that ran into its neighbour is not the thing: 11.10.4's stoma with half a cell below it)


def tukda(poly: list, part: dict) -> bool:
    """Whether an outline is only a piece of the thing: of the points that are known to lie in it (the look's own, beside its box) a good part is outside of the outline, and the box is much wider or higher than it is."""
    from . import chhaya_film
    box, inside = part.get("box") or [], [q for q in part.get("inside") or [] if isinstance(q, list) and len(q) == 2]
    if len(box) != 4 or len(inside) < 3 or (box[2] - box[0]) * (box[3] - box[1]) > 2500:
        return False
    xs, ys = [q[0] for q in poly], [q[1] for q in poly]
    small = max(xs) - min(xs) < .7 * (box[2] - box[0]) or max(ys) - min(ys) < .6 * (box[3] - box[1])
    return small and sum(chhaya_film.in_poly(poly, q) for q in inside) <= .7 * len(inside)


def ghera_gol(world: dict, naam) -> tuple:
    """(middle, radius in percent of the width) of a ring that holds the whole of a thing whose box is known; () when none is, or a small ring does."""
    from . import chhaya_film
    box = (chhaya_film.part_of(world, naam) or {}).get("box") or []
    if len(box) != 4 or (world.get("apni") or {}).get(chhaya_film.norm(naam)):
        return ()
    half = .55 * math.hypot(box[2] - box[0], (box[3] - box[1]) * .5625)
    return ([round((box[0] + box[2]) / 2, 1), round((box[1] + box[3]) / 2, 1)], round(half, 1)) if 4 < half <= GOL_BADA else ()


def dher_ki_unchai(s: dict, at) -> float:
    """How far up from this place what this line has standing there reaches, in percent of the frame's height; 0.0 for none, or for what has no size of its own."""
    from . import chhaya_film
    tall = [chhaya_film.body(d["what"])[1] * float(d.get("size") or 1) / 2 / .5625 + at[1] - q[1] for d in s.get("dher") or [] if d.get("kitne") for q in d.get("spots") or [] if abs(q[0] - at[0]) < 1.5 and -1.5 < at[1] - q[1] < 9]      # (a place low on the picture has its things a little higher)
    return max(tall, default=0.0)


def dher_ki_bagal(s: dict, at) -> float:
    """How far to the side of this place the one large thing that this line has standing there ends; 0.0 for none, for a small one, or for several."""
    from . import chhaya_film
    wide = [chhaya_film.body(d["what"])[0] * float(d.get("size") or 1) / 2 for d in s.get("dher") or [] if d.get("kitne") == 1 and any(abs(q[0] - at[0]) < 1.5 and abs(q[1] - at[1]) < 1.5 for q in d.get("spots") or [])]
    return round(max(wide) + 2.5, 1) if wide and max(wide) > 3 else 0.0


def teer_ka_ant(s: dict, a, b) -> list:
    """Where an arrow to this place ends: before what this line has standing there, and not on it (11.10.4 b, line 6: the arrow's head lay under three drops)."""
    far = math.hypot(b[0] - a[0], (b[1] - a[1]) * .5625)
    stands = any(d.get("kitne") and any(abs(q[0] - b[0]) < 1.5 and abs(q[1] - b[1]) < 1.5 for q in d.get("spots") or []) for d in s.get("dher") or [])
    if not stands or far < 10:
        return list(b)
    k = 1 - 4.5 / far
    return [round(a[0] + (b[0] - a[0]) * k, 1), round(a[1] + (b[1] - a[1]) * k, 1)]


def teer_alag(s: dict, a, b) -> list:
    """The points of an arrow from a to b: straight, or bent to one side where another arrow of this line already runs from the same place the same way (11.10.4 b, line 6: the thin one lay on the thick one and ran on through its end, and the two were read as one)."""
    vec = lambda p, q: (q[0] - p[0], (q[1] - p[1]) * .5625)
    d = vec(a, b)
    far = math.hypot(*d)
    for x in s.get("sketch") or []:
        if x.get("kind") != "arrow" or len(x.get("points") or []) < 2 or far < 12:
            continue
        p, q = x["points"][0], x["points"][-1]
        e = vec(p, q)
        if math.hypot(*vec(p, a)) > 6 or math.hypot(*e) < 8:
            continue
        turn = math.degrees(math.atan2(e[0] * d[1] - e[1] * d[0], e[0] * d[0] + e[1] * d[1]))
        if abs(turn) < 22:
            k = .24 * (1 if turn > 0 else -1 if turn < 0 else (1 if d[0] < 0 else -1))      # away from the other one; of two that lie on one another, upwards
            mid = [(a[0] + b[0]) / 2 - k * d[1], (a[1] + b[1]) / 2 + k * d[0] / .5625]
            return [list(a), [round(min(max(mid[0], 4), 96), 1), round(min(max(mid[1], 6), 76), 1)], list(b)]
    return [list(a), list(b)]


# ---- is it written as it can be shown? -------------------------------------------------------------------------------------
def kya(naam, kosh: dict, world: dict | None = None) -> tuple:
    """(what it is drawn as, its colour) for a thing that goes or stands in numbers: the kit's own, what its name says it looks like (``ROOP``), or a bead in its own colour for another thing too small to be seen ("Ghuli cheezein"); ("", "") for what has a shape of its own.
    ``kosh``: {name: the form's row}; ``world``: where it is seen, of whose size it is asked whether molecules can be seen there."""
    from . import chhaya_film as cf
    what, row, dikhti = cf.actor(str(naam)), kosh.get(cf.norm(naam)) or {}, (world or {}).get("naap") in DIKHTI
    looks = next(((kind, rang) for words, kind, rang in ROOP if words.search(cf.norm(naam))), None)
    if what == "H2O" and dikhti:
        return looks if looks else ("drop", "blue")
    if what and not (looks and dikhti and what in ("dot", "water")):
        return what, cf.COLOUR.get(what, "gold")
    if looks:
        return looks
    if MAND.search(cf.norm(naam)) and (world or {}).get("naap") == "koshika":      # the food that a cell has laid by lies in it as grains
        return "daana", "white"
    return ("dot", cf.colour_of(row)) if row.get("scale") in CHHOTI else ("", "")


def raah_tasveer(world: dict, naam, a: list, b: list) -> list:
    """The way that the picture itself has from one place to another for this thing (the painted water in a stem; the flow that the maker of the form drew): its points from a to b, or [] when it has none there.
    Nothing that the way is not for goes along it."""
    from .chhaya_film import norm
    name, wet = norm(naam), bool(DRAV.search(norm(naam)))
    mine = lambda said: bool(said) and (any(len(w) > 2 and w in said.split() for w in name.split()) or wet and bool(DRAV.search(said)))
    ways = [(world.get("flow") or {}).get("points") or []] if mine(norm((world.get("flow") or {}).get("what"))) else []
    for k, v in (world.get("at") or {}).items():
        if isinstance(v, list) and len(v) > 3 and isinstance(v[0], list) and (mine(norm(k)) or wet and re.search(r"(?i)\b(dhaar|nal\w*|naal\w*|raasta)\b", str(k))):
            ways.append(v)
    door = lambda p, q: math.hypot(p[0] - q[0], (p[1] - q[1]) * .5625)
    best, out = 1e9, []
    for w in ways:
        i, j = min(range(len(w)), key=lambda k: door(w[k], a)), min(range(len(w)), key=lambda k: door(w[k], b))
        far = (door(w[i], a), door(w[j], b))
        if abs(i - j) < 2 or max(far) > PAAS_RAAH or sum(far) >= best:
            continue
        best, out = sum(far), [[float(c) for c in q] for q in (w[i:j + 1] if i < j else w[j:i + 1][::-1])]
    if len(out) > 4:                                                     # (a move has six points at the most)
        out = [out[round(k * (len(out) - 1) / 3)] for k in range(4)]
    return out and [*([list(a)] if door(out[0], a) > MUH else []), *out, *([list(b)] if door(out[-1], b) > MUH else [])]


def galti(e: dict, verb: str, world: dict, states: list, text: str, kosh: dict) -> list:
    """What is wrong in one entry of the form (after its names were looked for)."""
    from . import chhaya_film
    out, whole = [], lambda x, a, b: isinstance(x, int) and not isinstance(x, bool) and a <= x <= b
    kind = lambda x: bool(kya(x, kosh, world)[0])
    if verb == "chale" and (e.get("se") or e.get("kitne") or e.get("phir")):
        if not chhaya_film.part_of(world, e["chale"]) and not kind(e["chale"]):
            out.append(f"{e['chale']!r} is nothing that BIE draws (a molecule, an ion, an electron, light, water); say it with likho, chamke or haalat")
        if not e.get("se") and not kahan(world, e["chale"]):
            out.append("chale needs se (from where)")
        if e.get("phir") and e["phir"] not in PHIR:
            out.append(f"phir is one of {', '.join(PHIR)}")
        if e.get("kitne") is not None and not whole(e["kitne"], 1, EK):
            out.append(f"kitne is a whole number, 1 to {EK}")
    if verb == "ginti":
        if not kind(e["ginti"]) and not e.get("phoote"):
            out.append(f"{e['ginti']!r} is nothing that BIE draws (a molecule, an ion, an electron); say it with haalat or likho")
        if not e.get("par"):
            out.append("ginti needs par (in which place)")
        if not whole(e.get("kitne"), 0, SABSE) or not whole(e.get("pehle", e.get("kitne")), 0, SABSE):
            out.append(f"pehle and kitne are whole numbers, 0 to {SABSE}")
        elif not e["kitne"] and not e.get("pehle"):
            out.append("none of it before and none after: nothing is seen")
    if verb == "raftaar":
        if not kind(e["raftaar"]):
            out.append(f"{e['raftaar']!r} is nothing that BIE draws (a molecule, an ion, an electron, water, air); say it with haalat or paimana")
        if not e.get("se") or not e.get("tak"):
            out.append("raftaar needs se and tak (from where, to where)")
        if not whole(e.get("kitne"), 0, TEZI) or not whole(e.get("pehle"), 0, TEZI) or e["kitne"] == e["pehle"]:
            out.append(f"pehle and kitne are two different whole numbers, 0 to {TEZI}")
        if e.get("phir") not in (None, "rahe", "laute"):
            out.append("phir beside raftaar is rahe or laute")
    if verb == "badle":
        sides = [e.get("badle"), e.get("ban")]
        if any(not isinstance(x, list) or not 1 <= len(x) <= 10 for x in sides):
            out.append("badle and ban are lists of one to ten things")
        else:
            out += [f"{x!r} is nothing that BIE draws" for side in sides for x in side if not kind(x)]
        if not e.get("par"):
            out.append("badle needs par (where)")
    if verb == "jeev":
        if e["jeev"] not in JEEV:
            out.append(f"jeev is one of {', '.join(JEEV)}")
        if not kahan(world, e.get("par")):
            out.append("jeev needs par: where it is")
    if verb == "lau":
        if not kahan(world, e["lau"]):
            out.append(f"{e['lau']!r} is no place of this picture: lau names the thing that burns")
        elif lau_chitra_mein(world, e["lau"]):
            out.append(f"the flame of {e['lau']!r} is painted, and a painted flame cannot go out: say it with haalat")
        if not all(isinstance(e.get(k, 1), (int, float)) and not isinstance(e.get(k, 1), bool) and 0 <= e.get(k, 1) <= 1 for k in ("pehle", "kitni")):
            out.append("pehle and kitni say how well it burns, 0 to 1")
    if verb in ("hatao", "laao") and not chhaya_film.part_of(world, e[verb]):
        out.append(f"{e[verb]!r} is no cut part of this picture, so it cannot be taken away or put back")
    if verb == "bole" and not kahan(world, e.get("par")):
        out.append("bole needs par: who says it")
    if e.get("rang") is not None and not (isinstance(e["rang"], list) and len(e["rang"]) == 2 and all(rang_ka(x) for x in e["rang"])):
        out.append("rang is two colours: [before, after]")
    part = lambda x, most: isinstance(x, (int, float)) and not isinstance(x, bool) and 0 <= x <= most
    if verb == "paimana":
        if e.get("roop") not in PAIMANE:
            out.append(f"roop is one of {', '.join(PAIMANE)}")
        if not part(e.get("kitne"), 1) or not part(e.get("pehle", e.get("kitne")), 1):
            out.append("pehle and kitne are how full it is, 0 to 1")
    if verb == "sau" and (not part(e.get("kitne", 0), 100) or not part(e.get("gaye", 0), 100) or e.get("kitne", 0) + e.get("gaye", 0) > 100):
        out.append("kitne (lit) and gaye (gone) are parts of a hundred, together no more than a hundred")
    if verb == "haalat" and naam_haalat(e["haalat"]) not in states:
        out.append(f"{e['haalat']!r} is no drawn state of this picture ({', '.join(states) or 'it has one only'})")
    if verb == "dabaav":
        if not ghera_ka(world, e["dabaav"]):
            out.append(f"{e['dabaav']!r} has no outline to press on: give it in jagah with its ghera")
        if e.get("disha", "bahar") not in ("bahar", "andar"):
            out.append("disha is bahar or andar")
    speed = e.get("chaal")
    if speed is not None and not all(x in CHAAL for x in (speed if isinstance(speed, list) and len(speed) == 2 else [speed] if isinstance(speed, str) else [None])):
        out.append(f"chaal is {', '.join(CHAAL)}, or two of them [before, after]")
    if isinstance(e.get("kaata"), str) and not chhaya_film.on_word(text, e["kaata"]):
        out.append(f"the line does not say {e['kaata']!r} (kaata: the word on which the words are struck out)")
    return out


def naam_haalat(x) -> str:
    return re.sub(r"\.(png|jpe?g|webp)$", "", str(x or "").rsplit("/", 1)[-1])


# ---- the picture's own states ------------------------------------------------------------------------------------------------
def raasta(a: str, b: str) -> list:
    """The states from one to another, both of them: through those drawn between them ("cell-1" to "cell-4" by 2 and 3), or straight; the one alone when it stands there already."""
    ma, mb = STATE.match(a), STATE.match(b)
    if not ma or not mb or ma.group(1) != mb.group(1):
        return [a, b] if a != b else [b]
    i, j = int(ma.group(2)), int(mb.group(2))
    return [f"{ma.group(1)}-{k}" for k in range(i, j + (1 if j >= i else -1), 1 if j >= i else -1)]


def haalatein(film: dict, said: dict, flips: dict, base: dict, likhi=()) -> dict:
    """flips.json with the states that the form asks for: on its line the picture goes there from the state in which it stands, on its word ("par"), and stays so to the shot's end. ``said``: {line: [[state, word], ...]}, of several the line begins as the first; ``base``: {shot id: the state its picture is}. ``likhi``: the lines that the form has written (as text): what the plan had changed on them before is theirs to say now.
    A state with a third word is how the picture stands, and no change that the line tells: as a shot begins it is there from the first (the plant stood wilted as 11.10.4 b's line 6 began and grew firm at "paudhe par", in a line about the lack of water)."""
    likhi = {str(x) for x in likhi}
    lines, par, n = dict((flips or {}).get("lines") or {}), dict((flips or {}).get("par") or {}), 0
    for shot in film.get("shots") or []:
        sid, now, mine = str(shot.get("id")), "", False
        for k, s in enumerate(shot.get("sentences") or []):
            n += 1
            key = f"{sid}|{k}"
            was = [naam_haalat(x) for x in lines.get(key) or []]
            want = said.get(n) or said.get(str(n))
            start = now or base.get(sid) or ""
            if want:
                start = want[0][0] if len(want) > 1 or not now and len(want[0]) > 2 else start or (was[0] if was else want[0][0])
                if not now and len(want) == 1 and len(want[0]) < 3 and start == want[0][0] and len(was) > 1 and was[-1] == start:      # the form says where it goes, the plan from where: the leaves that hang at the line's end were firm as it began
                    start = was[0]
                way = [start]
                for state, *_ in want[1:] if len(want) > 1 else want:
                    way += raasta(way[-1], state)[1:]
                lines[key], now, mine = [f"{x}.png" for x in way], way[-1], True
                par.pop(key, None)
                if want[-1][1] and len(way) > 1:
                    par[key] = want[-1][1]
            elif mine and was and str(n) not in likhi:
                if was[0] != now:                                        # the plan's own change after it: it sets out from where the picture stands now
                    was = [*raasta(now, was[0]), *was[1:]]
                lines[key], now = [f"{x}.png" for x in was], was[-1]
            elif mine:
                lines[key] = [f"{now}.png"]
            elif was:
                now = was[-1]
    return {**(flips or {}), "lines": lines, **({"par": par} if par else {})}


def shabd_par(film: dict, flips: dict, rows: list) -> dict:
    """flips.json with the word on which each change of the picture comes, where nobody has said it yet: the line's own word of what happens (``shabd``)."""
    from .chhaya_film import on_word
    by, par, n = {int(r.get("n") or 0): r for r in rows}, dict(flips.get("par") or {}), 0
    for shot in film.get("shots") or []:
        for k, s in enumerate(shot.get("sentences") or []):
            n += 1
            key, way = f"{shot.get('id')}|{k}", (flips.get("lines") or {}).get(f"{shot.get('id')}|{k}") or []
            word = on_word(str(s.get("roman") or ""), (by.get(n) or {}).get("shabd") or "")
            if len(way) > 1 and way[0] != way[-1] and word and key not in par:
                par[key] = word
    return {**flips, "par": par} if par else flips


# ---- shown ---------------------------------------------------------------------------------------------------------------------
def dikhao(w, s: dict, row: dict, world: dict, text: str, e: dict, verb: str, sid: str, on: str) -> bool:
    """One entry of the form on a painted picture put into the line ``s``; False: it is one of the form's older words, which ``by_karo`` shows itself."""
    from . import chhaya_film as cf
    from . import hote_hue
    world = dict(world, naap=str((w.duniya.get(cf.norm(row.get("duniya"))) or {}).get("scale") or ""))
    if verb in hote_hue.KRIYA:                                           # what goes on before the eye (bie/brain/hote_hue.py)
        return hote_hue.dikhao(w, s, row, world, text, e, verb, sid, on)
    if verb == "chale":
        flows = e.get("se") and kya(e["chale"], w.vastu, world)[0] in BAHTE      # air and water go as air and water, and no cut piece of the painted ones slides over the picture
        if cf.part_of(world, e["chale"]) and not flows or not (e.get("se") or e.get("kitne") or e.get("phir") or e.get("chaal")):
            return False
        return _chale(s, world, text, e, sid, on, w.vastu, [x for x in row.get("karo") or [] if isinstance(x, dict) and x is not e and x.get("chale")])
    if verb == "raftaar":
        (what, rang), a, b = kya(e["raftaar"], w.vastu, world), kahan(world, e.get("se")), kahan(world, e.get("tak"))
        if what and a and b:
            what = "drop" if what == "water" else what
            size = {"drop": 1.1, "hawa": 1.5, "bhaap": 1.4}.get(what) or round(cf.fit_size(what, 1.5), 2)
            way = raah_tasveer(world, e["raftaar"], a, b) or [list(a), *(kahan(world, x) for x in e.get("raah") or [] if kahan(world, x)), list(b)]
            s.setdefault("raftaar", []).append({"id": sid, "what": what, "colour": rang, "points": [[cf._clip(q[0], 2, 98), cf._clip(q[1], 2, cf.BAND_TOP)] for q in way], "pehle": int(e.get("pehle") or 0), "kitne": int(e.get("kitne") or 0), "size": size, "chaudi": round(_naap(what, size, 9)[0], 1), "on": on,
                                                 **({"laute": 1} if e.get("phir") == "laute" else {})})
            if what in ("dot", "hawa", "bhaap") and (what == "dot" or cf.spoken(text, str(e["raftaar"]))):
                s["pins"].append({"label": str(e["raftaar"])[:24], "x": cf._clip(b[0]), "y": cf._clip(b[1], 4, cf.BAND_TOP), "card": False, "bubble": False, "passing": True})
        return True
    if verb in ("hatao", "laao"):
        part = cf.part_of(world, e[verb])
        box = part.get("box") or []
        if len(box) == 4:                                                # it goes up a little as it goes, and comes down into its place
            s["acts"].append({"part": part["id"], "do": "leave" if verb == "hatao" else "arrive", "toward": [round((box[0] + box[2]) / 2, 1), round(max(3.0, (box[1] + box[3]) / 2 - 14), 1)], "turns": 0, "rider": "", "with_part": "", "follow": False, "on": on})
        return True
    if verb == "ginti":
        (what, rang), at = kya(e["ginti"], w.vastu, world), kahan(world, e.get("par"))
        kitne, pehle = int(e.get("kitne") or 0), int(e.get("pehle", e.get("kitne")) or 0)
        if not what and e.get("phoote"):                                 # what divides is a small round cell when BIE has no drawing of its own of it
            what, rang = "cell", cf.colour_of(w.vastu.get(cf.norm(e["ginti"])) or {}, "green")
        speed = e.get("chaal") or "dheema"
        speed = speed if isinstance(speed, list) else [speed, speed]
        if not what or not at or not max(kitne, pehle):
            return True
        size = 1.6 if max(kitne, pehle) <= 6 else 1.3
        size = {"drop": 1.1, "hawa": 1.3, "bhaap": 1.3}.get(what, size)
        spots, size = baitho(world, e["par"], at, max(kitne, pehle), what, cf.fit_size(what, size))
        if e.get("faile"):                                               # all over the place, and not in a heap in its middle: what the thing is full of
            spots = _faila(world, e["par"], spots, what, size, [q for d in s.get("dher") or [] if d["id"].split("|")[-1] == cf.norm(e["par"]) for q in d["spots"]])
        others = [q for d in s.get("dher") or [] if d["id"].split("|")[-1] == cf.norm(e["par"]) for q in d["spots"]]
        if others and not e.get("faile"):                                                       # two kinds in one place stand among each other, and not on each other (what is dissolved in the water)
            more, size = baitho(world, e["par"], at, 2 * len(others) + 2 * max(kitne, pehle), what, size)
            free = [q for q in more if all(math.hypot(q[0] - z[0], (q[1] - z[1]) * .5625) > 3.4 for z in others)]
            spots = free[:max(kitne, pehle)] if len(free) >= max(kitne, pehle) else spots
        row_ = {"id": f"{cf.norm(e['ginti'])}|{cf.norm(e['par'])}", "what": what, "colour": rang, "spots": spots, "pehle": pehle, "kitne": kitne, "size": size,
                "chaal": [CHAAL[speed[0]], CHAAL[speed[1]]], "on": on, **({"chamak": 1} if e.get("chamak") else {}), **({"phoote": 1} if e.get("phoote") and 0 < pehle < kitne else {})}
        for k in ("aaye", "jaaye"):
            if e.get(k) and kahan(world, e[k]):
                row_[k] = [round(c, 1) for c in kahan(world, e[k])]
        s.setdefault("dher", []).append(row_)
        if e.get("rahe"):
            w.dher_khade[(cf.norm(row.get("duniya")), row_["id"])] = {**row_, "tab_tak": int(e["rahe"]) if int(e["rahe"]) > 1 else 0, "pehle": kitne, "chaal": [row_["chaal"][1]] * 2, "on": ""}
        else:
            w.dher_khade.pop((cf.norm(row.get("duniya")), row_["id"]), None)
        return True
    if verb == "badle":
        at = kahan(world, e.get("par"))
        sides = [[(k, sum(cf.actor(str(y)) == k for y in side)) for k in dict.fromkeys(cf.actor(str(x)) for x in side) if k] for side in (e.get("badle") or [], e.get("ban") or [])]
        if at and all(sides) and not naam_aur_teer(row, world, e.get("par")):
            have = len(s["reacts"])
            w.reaction(s, dict(row, cheezein=[]), world, *sides)
            for r in s["reacts"][have:]:
                dx, dy = at[0] - r["at"][0], at[1] - r["at"][1]
                dx, dy = max(-40.0, min(40.0, dx)), max(-36.0, min(26.0, dy))
                move = lambda p: [cf._clip(p[0] + dx, 6, 94), cf._clip(p[1] + dy, 8, cf.BAND_TOP - 4)]
                r["at"] = move(r["at"])
                r["inputs"] = [dict(i, came="", **{"from": move(i["from"])}) for i in r["inputs"]]      # (its maker says from where it comes, where it matters)
                r["outputs"] = [dict(o, to=move(o["to"]), **({} if e.get("rahe") else {"till": 0})) for o in r["outputs"]]
                _andar_se(s, world, text, e, r, on)
                if on and not r.get("on"):                               # when the line does not say what comes out, it happens on the form's own word, and not as the line begins
                    r["kab"] = on
        return True
    if verb == "haalat":
        w.haalat.setdefault(int(row.get("n") or 0), []).append([naam_haalat(e["haalat"]), on, *([1] if e.get("jhat") else [])])
        return True
    if verb == "dabaav":
        if e.get("phool"):                                               # the wall itself goes out under the push and comes back (``beech.phoolo``), and the arrows with it
            w.phool[int(row.get("n") or 0)] = [str(e["phool"]), on]
        poly, zor = ghera_ka(world, e["dabaav"]), max(1, min(3, int(e.get("zor") or 2)))
        if len(poly) >= 3:
            c = [sum(q[0] for q in poly) / len(poly), sum(q[1] for q in poly) / len(poly)]
            for k in range(TEER):
                a = 2 * math.pi * (k + .5) / TEER
                d = (math.cos(a), math.sin(a))
                far = cf._ray(poly, c, d)
                if not far:
                    continue
                ends = [far * (.9 - .17 * zor), far * .95] if e.get("disha", "bahar") == "bahar" else [far * (1.06 + .17 * zor), far * 1.05]
                s["sketch"].append({**cf.sk(f"{sid}~{k}", "arrow", [[cf._clip(c[0] + r * d[0], 2, 98), cf._clip(c[1] + r * d[1], 2, cf.BAND_TOP)] for r in ends], "red", on), "mota": zor})
                if e.get("hate"):                                        # the push is there at first and goes on its word
                    s["sketch"][-1]["on"] = ""
                    s["unsketch"].append({"id": f"{sid}~{k}", "how": "fade", "on": cf.on_word(text, e["hate"]) or on})
        return True
    if verb == "bole":
        at = kahan(world, e.get("par"))
        face = min((q["face"] for q in world.get("people") or [] if len(q.get("face") or []) == 2), key=lambda q: math.hypot(q[0] - at[0], (q[1] - at[1]) * .5625), default=None) if at else None
        if at:
            x, y = face if face and math.hypot(face[0] - at[0], (face[1] - at[1]) * .5625) < 20 else (at[0], max(at[1] - 20, 16))
            s["pins"].append({"label": str(e["bole"])[:40], "x": cf._clip(x), "y": cf._clip(y, 8, cf.BAND_TOP), "card": False, "bubble": True})
        return True
    if verb == "jeev":
        kya_, a = e["jeev"], kahan(world, e.get("par"))
        if kya_ in JEEV and a:
            b, poly = kahan(world, e.get("tak")) if e.get("tak") else [], ghera_ka(world, e["par"])
            size = 1.3
            if kya_ == "cilia":                                          # along the upper edge of what bears them, or in a row through its point
                xs = [q[0] for q in poly] or [a[0] - 15, a[0] + 15]
                y = min((q[1] for q in poly), default=a[1])
                ends, size = [[cf._clip(min(xs), 4, 96), cf._clip(y, 14, cf.BAND_TOP)], [cf._clip(max(xs), 4, 96), cf._clip(y, 14, cf.BAND_TOP)]], min(1.7, max(.9, (max(xs) - min(xs)) / 24))
            else:
                b = b or [cf._clip(a[0] + (26 if a[0] < 56 else -26), 8, 92), a[1]]
                ends = [[cf._clip(q[0], 6, 94), cf._clip(q[1], 10, cf.BAND_TOP - 4)] for q in (a, b)]
            s.setdefault("jeev", []).append({"id": sid, "kya": kya_, "points": [[round(c, 1) for c in q] for q in ends], "size": round(size, 2), "colour": cf.colour_of(w.vastu.get(cf.norm(e.get("naam"))) or {}, JEEV[kya_]), "disha": e.get("disha") or "right",
                                              "ms": round(max(3000.0, .75 * cf.seconds(text) * 1000)), "on": on, **({"pehle_se": 1} if e.get("rahe") else {})})
        return True
    if verb == "lau":
        if not lau_chitra_mein(world, e["lau"]) and (at := lau_kahan(world, e["lau"])):
            last = w.lau_khadi.get((cf.norm(row.get("duniya")), cf.norm(e["lau"])))
            pehle = float(e.get("pehle", 1 if last is None else last))
            s.setdefault("lau", []).append({"id": sid, **at, "pehle": pehle, "kitni": float(e.get("kitni", 1)), "on": on})
            w.lau_khadi[(cf.norm(row.get("duniya")), cf.norm(e["lau"]))] = float(e.get("kitni", 1))
        return True
    if verb in ("paimana", "sau"):
        kone_mein(w, s, row, world, text, e, verb, on)
        return True
    if verb == "chamke" and not world.get("vastu_now"):
        poly = ghera_ka(world, e["chamke"])
        if len(poly) < 3:
            return False
        s["sketch"].append({**cf.sk(sid, "area", poly, "gold", on), **({"khane": 1} if e.get("khane") else {})})      # "khane": its surface is laid out in little squares, one after the other: so much room it takes
        return True
    return False


def _andar_se(s: dict, world: dict, text: str, e: dict, r: dict, on: str) -> None:
    """What goes into a change comes from where the form says ("se"), or is what this line has just brought there ("yahin"): the change waits for it. Two waters came up from the lumen and two others, out of nowhere, were split at the same moment (11.10.4 b, lines 2 and 3)."""
    from . import chhaya_film as cf
    a = kahan(world, e.get("se")) if e.get("se") else []
    if a:
        mid = (len(r["inputs"]) - 1) / 2
        r["inputs"] = [dict(i, **{"from": [cf._clip(a[0] + 7 * (k - mid), 6, 94), cf._clip(a[1], 8, cf.BAND_TOP - 4)]}) for k, i in enumerate(r["inputs"])]
        r["on"] = on
        side = lambda x: x - r["at"][0]
        if r["outputs"] and abs(side(a[0])) > 8 and all(side(a[0]) * side(o["to"][0]) > 0 for o in r["outputs"]):      # what comes out goes to the side from which nothing came: the pieces of the water fell on the word that stood by the water
            r["outputs"] = [dict(o, to=[cf._clip(r["at"][0] - side(o["to"][0]), 6, 94), o["to"][1]]) for o in r["outputs"]]
    b = kahan(world, e.get("yahin")) if e.get("yahin") else []
    came = [m for m in s["moves"] if b and m.get("stay") and math.hypot(m["points"][-1][0] - b[0], (m["points"][-1][1] - b[1]) * .5625) < 16]
    if came:
        there = []
        for i in r["inputs"]:
            m = next((m for m in came if m["what"] == i["what"] and not any(m is x for x in there)), None)
            there += [m] if m else []
            i.update({"from": list(m["points"][-1]), "held": True} if m else {})
        for m in there:
            m.update(ms=min(int(m["ms"]), 1300), pahunche=1)
        start = [st for m in there if (st := cf.studio_film.said_on(m.get("on") or "", text, cf.seconds(text))) is not None]
        r.update(on=on, baad=round(max(start or [0]) + 1.3 + max([float(m.get("der") or 0) for m in there] or [0]) + .25, 2))


def _chale(s: dict, world: dict, text: str, e: dict, sid: str, on: str, kosh: dict, aur=()) -> bool:
    """``aur``: what else goes on this line."""
    from . import chhaya_film as cf
    (what, rang), n, phir = kya(e["chale"], kosh, world), max(1, min(EK, int(e.get("kitne") or 1))), e.get("phir") or "rahe"
    a, b = kahan(world, e.get("se")) or kahan(world, e["chale"]), kahan(world, e.get("tak"))
    if not a or not b or not what:
        return True
    clip = lambda p: [cf._clip(p[0], 2, 98), cf._clip(p[1], 2, cf.BAND_TOP)]
    far_ = lambda p, q: math.hypot(p[0] - q[0], (p[1] - q[1]) * .5625) if p and q else 99.0
    if what != "light" and phir == "rahe" and any(far_(kahan(world, x.get("tak")), b) < 6 and far_(kahan(world, x.get("se")), a) > 12 for x in aur) and far_(a, b) > 12:
        k = 1 - 5.5 / far_(a, b)                                         # two come to one place from two sides: each stays on its own (vapour and CO₂ stood on each other in the shut pore, 11.10.4 b line 21)
        b = [round(a[0] + (b[0] - a[0]) * k, 1), round(a[1] + (b[1] - a[1]) * k, 1)]
    if what == "light":                                                  # light goes as rays, side by side, from where it comes to what it falls on
        d = math.hypot(b[0] - a[0], (b[1] - a[1]) * .5625) or 1.0
        nx, ny = -(b[1] - a[1]) * .5625 / d, (b[0] - a[0]) / d
        for i in range(n):
            k = KIRAN * (i - (n - 1) / 2)
            s["sketch"].append({**cf.sk(f"{sid}~{i}", "arrow", [clip([a[0] + .45 * k * nx, a[1] + .45 * k * ny / .5625]), clip([b[0] + k * nx, b[1] + k * ny / .5625])], "gold", on), "mota": 1})
        return True
    speed, had = e.get("chaal") if isinstance(e.get("chaal"), str) else "", len(s["moves"])
    way = raah_tasveer(world, e["chale"], a, b) or [list(a), *(kahan(world, x) for x in e.get("raah") or [] if kahan(world, x)), list(b)]
    if what in ("drop", "water") and len(way) > 3 and phir == "rahe" and n != 1:      # along the way that the picture has for it, water goes as a stream
        s["moves"].append({"what": "water", "colour": "blue", "label": "", "points": [clip(p) for p in way], "count": 7, "ms": round(max(1600.0, min(5000.0, .7 * cf.seconds(text) * 1000))), "loop": False, "to": "", "by": "", "size": 0, "on": on})
        return True
    what = "drop" if what == "water" else what
    ms = round(max(1400.0, min(4200.0, .5 * cf.seconds(text) * 1000)) * {"tez": .6, "dheema": 1.6}.get(speed, 1.0))
    size = round(cf.fit_size(what, 2.0 if n == 1 else 1.6), 2) if what not in BAHTE else {"drop": 1.1, "hawa": 1.5, "bhaap": 1.4}[what]
    one = {"what": what, "colour": rang, "label": "", "loop": False, "to": "", "by": "", "size": size, "on": on, "jaldi": 1, **({"sidha": True} if what == "drop" else {})}
    if phir == "rahe":
        ends, one["size"] = baitho(world, e["tak"], b, n, what, size) if n > 1 else ([b], size)
        for i, end in enumerate(ends):
            s["moves"].append({**one, "points": [clip([a[0] + (i % 3 - 1) * (2.2 if n > 1 else 0), a[1] + (i // 3) * 2.4]), *(clip(p) for p in way[1:-1]), clip(end)], "count": 1, "ms": ms, "stay": True, "der": round(.28 * i, 2), **({} if e.get("rahe") else {"till": 0}),
                               **({"how": speed} if speed else {})})
    else:
        if phir in ("laute", "atke"):                                    # it does not get through: it comes up to the place, and not into it (the CO₂ that was stopped lay on the water that stood in the pore)
            far = math.hypot(b[0] - a[0], (b[1] - a[1]) * .5625)
            if 0 < far < ROK_DOOR:                                       # it is seen to come: from far enough away, as far as the picture reaches
                a = [min(max(b[0] + (a[0] - b[0]) * ROK_DOOR / far, 3), 97), min(max(b[1] + (a[1] - b[1]) * ROK_DOOR / far, 5), cf.BAND_TOP - 3)]
                far = math.hypot(b[0] - a[0], (b[1] - a[1]) * .5625)
            k = max(.5, 1 - 4.5 / far) if far else 1
            b = [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k]
        if phir == "atke" and n > 1:                                     # they wait there, one behind the other, to the line's end
            n, tall = min(n, 3), _naap(what, size, 3)[1]                 # (three that wait are enough: more lie on one another)
            for i in range(n):
                back = [b[0], b[1] + (i - (n - 1) / 2) * tall]
                s["moves"].append({**one, "points": [clip(a), *(clip(p) for p in way[1:-1]), clip(back)], "count": 1, "ms": ms, "how": PHIR[phir], "stay": True, "till": 0, "der": round(.28 * i, 2)})
        else:
            s["moves"].append({**one, "points": [clip(a), *(clip(p) for p in way[1:-1]), clip(b)], "count": n, "ms": ms, "how": PHIR[phir], **({"stay": True, "till": 0} if phir == "atke" else {})})
        ends = [b]
    first = next((m for m in s["moves"][had:] if m["count"] == 1), None)
    if what == "dot" and first:                                          # a bead says what it is as it goes, and the name goes with it (a name left behind had its ring on an empty spot of the cell, 11.10.4 b line 37)
        first.update(label=str(e["chale"])[:24], ride=True)
    elif what in ("dot", "hawa", "bhaap") and (what == "dot" or cf.spoken(text, str(e["chale"]))):      # what has no shape of its own says it once, where it has come, and only on this line
        s["pins"].append({"label": str(e["chale"])[:24], "x": cf._clip(ends[0][0]), "y": cf._clip(ends[0][1], 4, cf.BAND_TOP), "card": False, "bubble": False, "passing": True})
    return True


def kone_mein(w, s: dict, row: dict, world: dict, text: str, e: dict, verb: str, on: str) -> None:
    """A gauge, or a hundred parts, in a corner of the screen: not on the painting, so the camera can go where it likes. It stands there as the line begins, as full as it was, and changes on the word (``kone`` puts it into the shot)."""
    from . import chhaya_film as cf, vastu
    naam = str(e[verb])
    maan = {"naam": chhota_naam(naam), "dikhe": 1}
    if verb == "sau":
        card, before, after = "naap.sau", {"roshan_n": 0, "gaye": 0}, {"roshan_n": e.get("kitne", 0), "gaye": e.get("gaye", 0)}
        maan["rang"] = kya(naam, w.vastu, world)[1] or "blue"
        before = dict(before, **w.kone_khade.get((cf.norm(row.get("duniya")), cf.norm(naam)), {}))
    else:
        dial = e["roop"] == "meter"
        card, k = ("naap.meter", "maan") if dial else ("naap.star", "bhara")
        before, after = {k: float(e.get("pehle", e["kitne"]))}, {k: float(e["kitne"])}
        maan.update({"ank": 0, "se": 0, "tak": 1, "kadam": .25, "ikai": ""} if dial else {"roop": PAIMANE[e["roop"]], "rang": "red" if e["roop"] == "thermometer" else "green" if e["roop"] == "battery" else "blue"})
        if e.get("rang") and not dial:                                   # its colour is what changes, and not how much of it there is
            maan.update(rang=rang_ka(e["rang"][0]), rang2=rang_ka(e["rang"][1]), bhara=.75)
            before, after = {"mila": 0}, {"mila": 1}
    maan = {**vastu.defaults(vastu.cards()[card]), **maan}
    w.kone_khade[(cf.norm(row.get("duniya")), cf.norm(naam))] = dict(after)
    s.setdefault("kone", []).append({"naam": naam, "card": card, "maan": {**maan, **before}, "baad": after, "on": on, "x": e.get("kona") if e.get("kona") in ("left", "right") else khaali_kona(world, [x.get(k) for x in row.get("karo") or [] if isinstance(x, dict) for k in ("par", "tak", "chamke") if isinstance(x.get(k), str)]), "neeche": "?" in text,
                                     "ms": round(max(900.0, min(2400.0, 450 * cf.seconds(text))))})


def saath_jaaye(shots: list) -> None:
    """Words that stay for the next lines and were written by small things that BIE set there ("reactant" over the water) go when those go: on 11.10.4 b the water left, and the word stood for two more lines on a protein that had nothing to do with it."""
    wahan = lambda q, at: abs(q[0] - at[0]) < 10 and -4 < q[1] - at[1] < 26
    for shot in shots:
        rows = shot.get("sentences") or []
        for i, s in enumerate(rows[:-1]):
            for x in s.get("sketch") or []:
                if x.get("kind") != "text" or not str(x.get("id") or "").startswith("karo") or any(u.get("id") == x["id"] for u in s.get("unsketch") or []):
                    continue
                at = x.pop("iska", None) or x["points"][0]
                hain = lambda r: any(d.get("kitne") and any(wahan(q, at) for q in d.get("spots") or []) for d in r.get("dher") or []) or any(m.get("stay") and m.get("points") and wahan(m["points"][-1], at) for m in r.get("moves") or [])
                rahenge = lambda r: any(m.get("stay") and "till" not in m and m.get("points") and wahan(m["points"][-1], at) for m in r.get("moves") or [])
                if not hain(s) or rahenge(s):
                    continue
                for r in rows[i + 1:]:
                    if any(u.get("id") == x["id"] for u in r.get("unsketch") or []):
                        break
                    if not hain(r):
                        r.setdefault("unsketch", []).append({"id": x["id"], "how": "fade", "on": ""})
                        break
                    if rahenge(r):
                        break
        for s in rows:
            for x in s.get("sketch") or []:
                x.pop("iska", None)


def _shabd_khana(x: dict, at=None) -> list:
    """[left, top, right, bottom] of a written word, in percent of the picture."""
    (a, b), half = at or x["points"][0], .62 * len(str(x.get("text") or "")) + .6
    return [a - half, b - 2.7, a + half, b + 2.7]


def _khade_khane(s: dict) -> list:
    """The boxes of the small things that BIE has standing in this line, as many as there are of them at most."""
    from . import chhaya_film as cf
    out = []
    for d in s.get("dher") or []:
        w, h = cf.body(d["what"]) if cf.body(d["what"])[0] else NAAP.get(d["what"], (2.4, 2.4))
        w, h = w * float(d.get("size") or 1) / 2, h * float(d.get("size") or 1) / 2 / .5625
        out += [[q[0] - w, q[1] - h, q[0] + w, q[1] + h] for q in (d.get("spots") or [])[:max(int(d.get("pehle") or 0), int(d.get("kitne") or 0))]]
    return out


def shabd_saaf(shots: list) -> None:
    """Two words that a line puts by the same thing stand one over it and one under it, and not on each other ("leaf cell" and "many reactions" in the middle of one cell: 11.10.4 b, line 34, twice), clear of the
    small things that stand there; and an arrow that leaves from a thing leaves past the word over it, and not through it (line 6: through "water"). Nothing moves where nothing lies on another."""
    from . import chhaya_film as cf
    par = lambda a, b: a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]
    for shot in shots:
        if shot.get("vastu"):                                            # (a world of BIE's own things keeps its words apart itself: ``vastu.free_place``)
            continue
        for s in shot.get("sentences") or []:
            gone = {u.get("id") for u in s.get("unsketch") or [] if not u.get("on")}
            words = [x for x in s.get("sketch") or [] if x.get("kind") == "text" and x.get("style") == "ink" and str(x.get("id") or "").startswith("karo") and x["id"] not in gone and not x.get("khole") and str(x.get("text") or "") != "?" and len(x.get("points") or []) == 1]
            kab = lambda on: str(s.get("roman") or "").lower().find(str(on or "").lower())
            goes = {u.get("id"): kab(u["on"]) for u in s.get("unsketch") or [] if u.get("on")}
            saath = lambda x, y: not any(k["id"] in goes and goes[k["id"]] <= kab(z.get("on")) for k, z in ((x, y), (y, x)))      # one that goes as the other comes is never there with it ("stoma", then "stoma = muh")
            if words:
                things, kept = _khade_khane(s), []
                clash = [x for i, x in enumerate(words) if any(par(_shabd_khana(x), _shabd_khana(y)) and saath(x, y) for j, y in enumerate(words) if j != i) or not x.get("iska") and any(par(_shabd_khana(x), q) for q in things)]
                for x in [w for w in words if not any(w is c for c in clash)] + clash:
                    a, b = x["points"][0]
                    mine, ways = [q for q in things if q[0] < _shabd_khana(x)[2] and _shabd_khana(x)[0] < q[2] and abs((q[1] + q[3]) / 2 - b) < 26], [b]
                    if any(x is c for c in clash) and not x.get("iska"):
                        top, low = min([q[1] for q in mine] + [b + 2.7]) - 2.9, max([q[3] for q in mine] + [b - 2.7]) + 2.9
                        ways = [*([b] if not mine else []), top, low, top - 5.6, low + 5.6, b]
                    fits = lambda y: 8 <= y <= cf.BAND_TOP and not any(par(_shabd_khana(x, [a, y]), _shabd_khana(k)) and saath(x, k) for k in kept)
                    y = round(next((y for y in ways if fits(y)), b), 1)
                    if y != b:
                        for z in s["sketch"]:                            # what strikes it out, and the pieces of it that come later, go with it
                            if z is x or z.get("khole") == x["id"] or z.get("id") == f"{x['id']}~k":
                                z["points"] = [[q[0], round(q[1] + y - b, 1)] for q in z["points"]]
                    kept.append(x)
            for z in s.get("sketch") or []:
                if z.get("kind") == "arrow" and str(z.get("id") or "").startswith("karo") and len(z.get("points") or []) >= 2:
                    for x in words:
                        z["points"] = _shabd_ke_paar(z["points"], _shabd_khana(x))


def chalta_rahe(shots: list) -> None:
    """A line that only gives what goes on its name ("un sabke chalne ko metabolic activity kehte hain") has it going on under the name: what the line before set going on this picture goes on, as fast as it went at last. The cell stood empty under the large word
    (11.10.4 b, line 35). A line that shows something of its own begins anew, as ever."""
    for shot in shots:
        rows = shot.get("sentences") or []
        for was, s in zip(rows, rows[1:]):
            own = {h.get("par") for h in s.get("hote") or [] if h.get("kya") == "kan"}
            bhari = [{**{k: v for k, v in h.items() if k not in ("yahin", "star", "kabhi", "aaye")}, "pehle": h["kitne"], "on": ""} for h in was.get("hote") or [] if h.get("kya") == "kan" and h.get("kitne") and h.get("par") not in own]
            if bhari:      # water that fills a cell is there in the next line too, whatever that line shows
                s["hote"] = [*bhari, *(s.get("hote") or [])]
            if any(s.get(k) for k in ("dher", "hote", "raftaar", "moves", "reacts", "acts", "jeev", "lau", "badlo", "grows", "fuses", "cycles", "ask")) or not any(w.get("do") == "show" for w in s.get("words") or []):
                continue
            last = lambda x: x[1] if isinstance(x, list) and len(x) == 2 else x
            dher = [{**d, "pehle": d["kitne"], "on": "", **({"chaal": [last(d["chaal"])] * 2} if d.get("chaal") else {})} for d in was.get("dher") or [] if d.get("kitne") and not d.get("phoote")]
            for d in dher:
                for k in ("aaye", "jaaye"):
                    d.pop(k, None)
            hote = [{**h, "pehle": h.get("kitne"), "on": ""} for h in was.get("hote") or [] if h.get("kya") in ("kaam", "bhaap", "kan") and h.get("kitne")]
            s.update({**({"dher": dher} if dher else {}), **({"hote": hote} if hote else {})})


def sawaal_khula(shots: list) -> None:
    """A box that stood as "?" when the film left its chart has its name when the film comes back to it, if the name has been said since: the lines between have answered (11.10.4 b, line 40: "water stress blocks by two ways" was said over a "?", eleven lines after
    "wilt" had been taught). What stands under the name still comes on its own word."""
    for j, shot in enumerate(shots):
        was = next((i for i in range(j - 1, -1, -1) if shots[i].get("place") == shot.get("place") and shots[i].get("vastu")), None)
        for t in (shot.get("vastu") or []) if was is not None else []:
            if str((t.get("maan") or {}).get("naam") or "") != "?":
                continue
            naam = next((str(b["maan"]["naam"]) for s in shot.get("sentences") or [] for b in s.get("badlo") or [] if b.get("thing") == t.get("naam") and str((b.get("maan") or {}).get("naam") or "?") != "?"), "")
            said = " ".join(str(s.get("roman") or "") for x in shots[was + 1:j] for s in x.get("sentences") or [])
            if naam and re.search(rf"(?i)(?<!\w){re.escape(naam)}(?!\w)", said):
                t["maan"]["naam"] = naam


def _shabd_ke_paar(way: list, khana: list) -> list:
    """An arrow's points, its beginning (or its end) put past a word that lies on its way near there; as they were when none does, or when too little of the arrow would be left."""
    way = [list(q) for q in way]
    for _ in range(2):                                                   # the beginning, then the end
        a, b = way[0], way[1]
        far = math.hypot(b[0] - a[0], (b[1] - a[1]) * .5625)
        x0, y0, x1, y1 = khana[0] + .1 * (khana[2] - khana[0]), khana[1] + .8, khana[2] - .1 * (khana[2] - khana[0]), khana[3] - .8
        on = [k for k in range(101) if x0 <= a[0] + (b[0] - a[0]) * k / 100 <= x1 and y0 <= a[1] + (b[1] - a[1]) * k / 100 <= y1]
        if on and far and on[0] / 100 * far < 7:
            k = on[-1] / 100 + 1.2 / far
            if (1 - k) * far > 8:
                way[0] = [round(a[0] + (b[0] - a[0]) * k, 1), round(a[1] + (b[1] - a[1]) * k, 1)]
        way.reverse()
    return way


def naam_aur_teer(row: dict, world: dict, par) -> bool:
    """This free corner of the picture, a place that the form has given itself, bears a name on this line and has an arrow to it: a sign, and no place where molecules meet (11.10.4 b, line 6: the water was split in the
    sky by the plant, under the word "photosynthesis" and across the arrow to it)."""
    from . import chhaya_film as cf
    here, rows = cf.norm(par), [x for x in row.get("karo") or [] if isinstance(x, dict)]
    return here in (world.get("apni") or {}) and any(x.get("likho") and not x.get("teer") and cf.norm(x.get("par")) == here for x in rows) and any(isinstance(x.get("teer"), list) and len(x["teer"]) == 2 and cf.norm(x["teer"][1]) == here for x in rows)


def rang_ka(naam) -> str:
    """A colour by the word that says it ("neeli-kaali": the first of them), as a drawing takes it; ""."""
    from . import khep
    said = str(naam or "").lower()
    return next((c for _, c in sorted((said.find(w), c) for w, c in [*khep.RANG, *RANG_AUR] if w in said)), "")


def khaali_kona(world: dict, naam=()) -> str:
    """Left or right: the upper corner from which the things that the picture names are farther, those that this line speaks of (``naam``) before the others."""
    pts = [q for v in (world.get("at") or {}).values() if v for q in (v if isinstance(v[0], list) else [v])]
    mine = [q for n in naam if (q := kahan(world, n))]
    far = lambda x, those: min([math.hypot(q[0] - x, (q[1] - 30) * .5625) for q in those] or [99.0])
    if mine and (far(12, mine) < 20) != (far(88, mine) < 20):
        return "left" if far(88, mine) < 20 else "right"
    return "left" if far(12, pts) > far(88, pts) + 4 else "right"


def chhota_naam(naam: str, most: int = 17) -> str:
    """A gauge's name as short as it fits under it: "Greenhouse ka CO₂ meter" is its CO₂ meter."""
    while len(naam) > most and re.search(r"(?i)^.+?\s(?:ka|ki|ke)\s+\S", naam):
        naam = re.sub(r"(?i)^.+?\s(?:ka|ki|ke)\s+", "", naam)
    return naam[:24]


RANG_AUR = (("saaf", "#dff1fa"), ("berang", "#dff1fa"), ("red", "#d8412f"), ("blue", "#3a7bdc"), ("green", "#3fa85c"), ("yellow", "#f4c62f"), ("brown", "#7a4a22"), ("black", "#1b1d22"), ("purple", "#8a5bd0"), ("pink", "#e58ab0"), ("orange", "#ec8a2e"), ("white", "#f2f4f5"))
KONA = {"left": 11.5, "right": 88.5}            # where a gauge stands on the screen, in percent of its width
KONA_Y, KONA_NEECHE = 16.5, 22.0                # and how far down (of 56.25), higher when no question lies over the top


def kone(shots: list) -> None:
    """The gauges of a film's lines put into its shots: each once in its shot ("kona"), there from the line that first speaks of it and gone on the first one that does not, changed on its words ("badlo")."""
    for shot in shots:
        have, seen, bhara = {}, set(), {}
        for s in shot.get("sentences") or []:
            now = s.pop("kone", None) or []
            names = {g["naam"] for g in now}
            for naam in sorted(seen - names):
                s.setdefault("badlo", []).append({"thing": naam, "maan": {"dikhe": 0}, "on": "", "ms": 400})
            for g in now:
                if g["naam"] not in have:
                    have[g["naam"]] = {"naam": g["naam"], "card": g["card"], "x": KONA[g["x"]], "y": KONA_NEECHE if g["neeche"] else KONA_Y, "maan": dict(g["maan"], dikhe=0)}
                if g["naam"] not in seen:
                    pehle = {k: g["maan"][k] for k in g["baad"] if k in g["maan"] and k in bhara.get(g["naam"], {}) and bhara[g["naam"]][k] != g["maan"][k]}      # come again in the same shot, it begins where this line begins it: its needle stood low already, and the line's word moved nothing (11.10.4 b, line 38)
                    s.setdefault("badlo", []).append({"thing": g["naam"], "maan": {"dikhe": 1, **pehle}, "on": "", "ms": 400})
                    seen.add(g["naam"])
                s.setdefault("badlo", []).append({"thing": g["naam"], "maan": dict(g["baad"]), "on": g["on"], "ms": g["ms"], "dheere": True})
                bhara[g["naam"]] = {**g["maan"], **g["baad"]}
            seen = names
        if have:
            sides: dict = {}
            for g in have.values():                                      # two of them on one side stand one under the other
                sides.setdefault(g["x"], []).append(g)
            for mine in sides.values():
                for k, g in enumerate(mine[1:], 1):
                    g["x"] = KONA["left"] if g["x"] == KONA["right"] and KONA["left"] not in sides and k == 1 else g["x"]
            shot["kona"] = list(have.values())


def kisi_aur_par(world: dict, naam, q: list) -> str:
    """The thing of the map, small enough to be one and not ``naam``, in whose outline the point lies; "" when none."""
    from . import chhaya_film as cf
    return next((str(n) for n, a in (world.get("areas") or {}).items() if cf.norm(n) != cf.norm(naam) and float(a.get("share") or 0) < 30 and len(a.get("poly") or []) >= 3 and cf.in_poly(a["poly"], q)), "")


def baitho(world: dict, naam, at: list, n: int, what: str, size: float) -> tuple:
    """(where n of a thing stand in a place, each to be told from the next; the size they are drawn at): inside its outline, drawn smaller when they would not find room there, or in rows round its point."""
    for k in (1.0, .85, .72):
        if got := _andar(world, naam, at, n, what, size * k):
            return got, round(size * k, 2)
    return _kataar(at, n, what, size), size


NAAP = {"drop": (2.9, 4.4), "hawa": (6.1, 2.2), "bhaap": (3.9, 4.3), "sikka": (3.7, 3.7), "gend": (3.2, 3.2), "bubble": (4.2, 3.4), "jeevanu": (5.0, 3.6), "lens": (5.4, 5.4), "daana": (3.4, 2.8)}      # how wide and how high these are at size 1


def _naap(what: str, size: float, n: int) -> tuple:
    from . import chhaya_film as cf
    w, h = cf.body(what) if cf.body(what)[0] else NAAP.get(what, (2.4, 2.4))
    size = max(size, 3.4 / max(w, h))                                    # (the player draws nothing smaller than it can be seen: ``FLOOR``)
    return w * size + 1.1, h * size / .5625 + (4.6 if n <= 3 else 2.2)      # (of a few each bears its name under it)


def _andar(world: dict, naam, at: list, n: int, what: str, size: float) -> list:
    from . import chhaya_film as cf
    poly, (wide, tall) = ghera_ka(world, naam), _naap(what, size, n)
    if len(poly) >= 3:
        xs, ys = [q[0] for q in poly], [q[1] for q in poly]
        inside = [[round(min(xs) + wide * (i + .5 + .25 * (j % 2)), 1), round(min(ys) + tall * (j + .5), 1)] for j in range(int((max(ys) - min(ys)) / tall) + 1) for i in range(int((max(xs) - min(xs)) / wide) + 1)]
        inside = [q for q in inside if cf.in_poly(poly, q) and cf._edge(poly, q) >= 1.0 and 3 <= q[0] <= 97 and 4 <= q[1] <= cf.BAND_TOP - 2]
        if len(inside) >= n:                                             # those nearest to the place's own point, the first ones in the middle: these stay when the others go
            return sorted(inside, key=lambda q: math.hypot(q[0] - at[0], (q[1] - at[1]) * .5625))[:n]
    return []


def _faila(world: dict, naam, spots: list, what: str, size: float, others: list) -> list:
    """As many spots, spread over the whole of the place, each as far as can be from the others and from what stands there already; as they were when the place has no outline."""
    every = _andar(world, naam, spots[0], 1, what, size) and [q for n in range(60, 3, -4) if (q := _andar(world, naam, spots[0], n, what, size))]
    every, out = every[0] if every else [], []
    far = lambda p, q: math.hypot(p[0] - q[0], (p[1] - q[1]) * .5625)
    if len(every) < len(spots) + len(others):
        return spots
    for _ in spots:
        q = max(every, key=lambda p: min([far(p, z) for z in [*out, *others]], default=-far(p, spots[0])))
        out.append(q)
    return out


def _kataar(at: list, n: int, what: str, size: float) -> list:
    from . import chhaya_film as cf
    wide, tall = _naap(what, size, n)
    columns = max(1, min(n, 4 if n > 4 else n))
    rows = -(-n // columns)
    x0, y0 = min(max(at[0], 4 + wide * columns / 2), 96 - wide * columns / 2), min(max(at[1], 5 + tall * rows / 2), cf.BAND_TOP - 2 - tall * rows / 2)
    spots = [[round(x0 + (i % columns - (min(columns, n - i // columns * columns) - 1) / 2) * wide, 1), round(y0 + (i // columns - (rows - 1) / 2) * tall, 1)] for i in range(n)]
    return sorted(spots, key=lambda q: math.hypot(q[0] - at[0], (q[1] - at[1]) * .5625))


def khade(w, s: dict, row: dict) -> None:
    """The things that an earlier line left standing in this world (``rahe``: 1, or the number of the line to which they stand) stand there on this line too."""
    from . import chhaya_film as cf
    have, n = {d["id"] for d in s.get("dher") or []}, int(row.get("n") or 0)
    w.dher_khade = {k: d for k, d in w.dher_khade.items() if not d.get("tab_tak") or n <= d["tab_tak"]}
    for (world, sid), d in w.dher_khade.items():
        if world == cf.norm(row.get("duniya")) and sid not in have and d["kitne"]:
            s.setdefault("dher", []).append({k: v for k, v in d.items() if k != "tab_tak"})
    lau_khadi(w, s, row)


LAU_CHITRA = re.compile(r"(?i)\b(?:with|has|bearing|showing|and|its|a|an|the|bright|small|yellow|orange)\s+(?:\w+\s+){0,2}flames?\b|\b(?:lit|burning|glowing)\b")
LAU_NAHI = re.compile(r"(?i)\b(?:no|without(?: an?y?)?|not|un)[- ]?(?:\w+\s+){0,2}(?:flames?|lit|burning|glowing)\b")


def lau_chitra_mein(world: dict, naam) -> bool:
    """Is its flame painted? (the map's own words of how the part looks)"""
    from . import chhaya_film as cf
    part = next((p for p in world.get("parts") or [] if cf.norm(naam) in (cf.norm(p.get("name")), cf.norm(p.get("id")))), {})
    looks = LAU_NAHI.sub("", str(part.get("looks") or ""))
    return bool(LAU_CHITRA.search(looks))


def lau_kahan(world: dict, naam) -> dict:
    """{"jagah": [x, y], "size"}: the foot of its flame, on the middle of its upper end, and how large a flame suits its width."""
    at, poly = kahan(world, naam), ghera_ka(world, naam)
    part = next((p for p in world.get("parts") or [] if str(p.get("name") or p.get("id")).lower() == str(naam).lower()), {})
    box = [min(q[0] for q in poly), min(q[1] for q in poly), max(q[0] for q in poly), max(q[1] for q in poly)] if len(poly) >= 3 else part.get("box") or []
    if not at:
        return {}
    if len(box) != 4:
        return {"jagah": [round(at[0], 1), round(at[1], 1)], "size": 1.0}
    top = [q[0] for q in poly if q[1] < box[1] + .12 * (box[3] - box[1])] or [(box[0] + box[2]) / 2]
    return {"jagah": [round(sum(top) / len(top), 1), round(box[1] + .6, 1)], "size": round(min(1.7, max(.7, (box[2] - box[0]) / 5)), 2)}


def lau_khadi(w, s: dict, row: dict) -> None:
    """A flame that a line of this world speaks of burns on its other lines too: as the last line left it, or, before the first of them, as that one finds it."""
    from . import chhaya_film as cf
    here = cf.norm(row.get("duniya"))
    world, have = w.worlds.get(here) or {}, {tuple(d["jagah"]) for d in s.get("lau") or []}
    for r in w.rows:
        for e in r.get("karo") or [] if cf.norm(r.get("duniya")) == here else []:
            if not isinstance(e, dict) or not e.get("lau"):
                continue
            key = (here, cf.norm(e["lau"]))
            level = w.lau_khadi.get(key, w.lau_khadi.setdefault(key, float(e.get("pehle", 1))))
            at = lau_kahan(world, e["lau"]) if not lau_chitra_mein(world, e["lau"]) else {}
            if at and level and tuple(at["jagah"]) not in have:
                have.add(tuple(at["jagah"]))
                s.setdefault("lau", []).append({"id": f"lau-{len(have)}", **at, "pehle": level, "kitni": level, "on": ""})


def nazar(s: dict) -> dict | None:
    """Where the camera looks on a line of the form that does not say it: near all that the line shows, and never so near that any of it is cut off; None when it shows nothing at a place."""
    pts = [p for m in s["moves"] for p in m["points"]] + [p for d in s.get("dher") or [] for p in [*([q[0] + side, q[1]] for q in d["spots"] for side in (-4, 4)), *([d["aaye"]] if d.get("aaye") else []), *([d["jaaye"]] if d.get("jaaye") else [])]]
    pts += [p for d in s.get("jeev") or [] for p in d["points"]]
    pts += [p for r in s["reacts"] for p in [r["at"], *(i["from"] for i in r["inputs"]), *(o["to"] for o in r["outputs"])]]
    pts += [p for x in s["sketch"] for p in x.get("points") or []]
    if not pts:
        return None
    x0, x1, y0, y1 = min(p[0] for p in pts), max(p[0] for p in pts), min(p[1] for p in pts), max(p[1] for p in pts)
    z = max(1.0, min(1.5, 72 / max(x1 - x0 + 10, 1), 58 / max(y1 - y0 + 14, 1)))
    half = 50 / z
    return {"x": round(min(max((x0 + x1) / 2, half), 100 - half), 1), "y": round(min(max((y0 + y1) / 2, half), 100 - half), 1), "scale": round(z, 2)}
