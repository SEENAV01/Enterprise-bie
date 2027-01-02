"""Two homes: what leaves one place arrives in another (2 January 2027, NIYAM TG-267; Kaam 45's aim, K-8).

The books' actions in which a thing changes before the eye are not a hundred. In most of them something of the thing, grain by grain, leaves the place where it was and comes to another: ice becomes the water under it, sugar is all over the water, water is steam, wax is gas, iron takes up oxygen, a bank lies further down the
river, a dry earth drinks. They differ in four things only: how the grains stand in the first place and in the second (``HAAL``), what carries them over, and what they have become. So there is one engine (the film's "ghar", ``studio_player.html``) and this table of what the words of a line ask of it. No thing is named here.

``pehchaano(text)``   which of them a line tells, from its verb;
``kinare(...)``       the outlines of the two places through the pictures of a change: what of it grows less, and what grows more.
"""
from __future__ import annotations

import re

HAAL = ("thos", "daana", "drav", "gas")       # in rows, only trembling · loose grains that lie · close by each other, sliding · far apart and quick

# (its name, the verbs, how the grains stand in the first place, in the second, what more the engine has to know). The order counts: the first that fits.
PARIVAAR = (
    ("zang", r"zang\w*|jung\s+lag\w*|rust(?:s|ed|ing)?|corro\w+", "gas", "thos", {"andar": 1, "what": "O2"}),
    ("jalna", r"jal(?:na|ne|ta|ti|te|kar|ke|i|aa?ya|aana|aane)\b(?!\s*(?:vayu|chakra))|burn\w*|combust\w*|dahan", "thos", "gas", {"uthe": 1, "garmi": 1, "what2": "CO2"}),
    ("pighalna", r"pighal\w*|melt\w*|gal(?:na|ne|ta|ti|te|kar|ke)\b", "thos", "drav", {"gire": 1, "garmi": 1}),
    ("crystal", r"crystal\w*\s+(?:ban|ug|ubhar|nikal)\w*|crystalli[sz]\w*|precipitat\w*|avakshep\w*|(?:namak|cheeni|thos)\s+(?:wapas\s+)?(?:jam|nikal)\w*", "drav", "thos", {}),
    ("jamna", r"jam(?:na|ne|ta|ti|te|kar|ke)\b(?!\s*ho)|jam\s+(?:ga|ja|kar)\w*|freez\w*|froze\w*|solidif\w*", "drav", "thos", {"thand": 1}),
    ("sanghanan", r"condens\w*|sanghan\w*|(?:os|boond\w*)\s+(?:ban|jam)\w*", "gas", "drav", {"thand": 1}),
    ("ubalna", r"ubal\w*|khaul\w*|boil\w*|(?:bhaap|vapou?r|steam)\s+(?:ban|bani|ho)\w*|evaporat\w*|vaporis\w*|udd?\s+ja\w*|sookh\s+ja\w*", "drav", "gas", {"uthe": 1, "garmi": 1}),
    ("ghulna", r"ghul(?:na|ne|ta|ti|te|kar|ke|a|i)\b|ghul\s+ja\w*|dissolv\w*", "thos", "drav", {"safar": 2.0}),
    ("sokhna", r"so[a]?kh(?:na|ne|ta|ti|te|kar|ke|a|i)?\b|so[a]?kh\s+le\w*|soak\w*|absorb\w*|ris(?:na|ne|ta|ti|te|kar)\b|seep\w*|infiltrat\w*|percolat\w*", "drav", "drav", {"gire": 1}),
    ("jamaav", r"deposit\w*|nikshep\w*|(?:ret|mitti|gaad|silt|tal\s*chhat)\s+(?:jam|bichh|baith)\w*|jama\s+(?:ho|kar)\w*|baith\s+ja\w*", "daana", "daana", {"gire": 1, "safar": 2.2}),
    ("katna", r"kat(?:av|aav|na|ne|ta|ti|te|kar|ke)\b|kat\s+ja\w*|(?:kinar\w*|mitti|chattaa?n\w*|pah[a]?ad\w*|tat)\s+(?:ko\s+)?kaat\w*|erod\w*|erosion|ghis\w*|weather(?:s|ed|ing)\b|baha\s+le\w*|beh\s+ja\w*|aprad\w*", "daana", "daana", {"safar": 2.4, "bahav": 1}),
)
_NAHI = re.compile(r"(?i)\b(?:nahi[n]?|not|never|bina)\b")
_ROK = re.compile(r"(?i)\b(?:prevent\w*|avoid\w*|reduc\w*|resist\w*|rok\w*|bach\w*)\b")           # it is kept from happening
# a word that is also said of something else: the family is meant only with (or without) these beside it. Found on 4,446 sentences of two books: chromosomes that condense, wheat's rust, "dissolved oxygen", a melting point
SAATH = {"sanghanan": re.compile(r"(?i)\b(?:vapou?r\w*|steam|moisture|humid\w*|dew|droplets?|water|gas(?:es)?|cloud\w*|bhaap|nami|os|paani|boond\w*|baadal)\b")}
BINA = {"zang": re.compile(r"(?i)\b(?:smuts?|fung\w*|puccinia|wheat|gehu\w*|kavak|spores?|disease\w*|bimari)\b"), "pighalna": re.compile(r"(?i)\bmelting\s+(?:point|temperature)|galanank"), "ubalna": re.compile(r"(?i)\bboiling\s+(?:point|temperature)|kvathanank"),
        "ghulna": re.compile(r"(?i)\b(?:dissolved\s+\w+|ghul[ai]\s+hu\w+|ghule\s+hu\w+)(?!\W*$)")}


def pehchaano(text: str) -> dict:
    """Which of the families a line tells: {"naam", "a", "b", ...what the engine has to know}; {} when none, or when the line says that it does not happen."""
    found, text = [], str(text or "")
    for naam, verbs, a, b, more in PARIVAAR:
        m = re.search(rf"(?i)\b(?:{verbs})", text)
        if not m or _NAHI.search(text[max(0, m.start() - 8):m.end() + 14]) or _ROK.search(text[max(0, m.start() - 26):m.end() + 12]):
            continue
        if naam in SAATH and not SAATH[naam].search(text) or naam in BINA and BINA[naam].search(text):
            continue
        found.append((m.start(), {"naam": naam, "a": a, "b": b, **more}))
    return min(found, key=lambda f: f[0])[1] if found else {}


TOOT = re.compile(r"(?i)\b(?:toot\w*|tod\w*|gir(?:na|ne|ta|ti|te|kar|a|i|e|ega|egi)\b|gir\s+(?:ja|pad|ga)\w*|dhas\w*|dhah\w*|dheh\w*|khisak\w*|chatak\w*|bikhar\w*|break(?!down)\w*|broke\w*|snap\w*|crack\w*|collaps\w*|fall(?!\s+(?:in|short)\b)\w*|fell|landslide\w*|crumbl\w*|fractur\w*)")


def toota(text: str) -> bool:
    """Whether the line tells of something that breaks or comes down: then pieces of it may have fallen from one of its states to the next (bie/brain/tukde.py), as where a river eats at its bank."""
    return bool(toot_shabd(text)) or pehchaano(text).get("naam") == "katna"


GIRNA = re.compile(r"(?i)^(?:gir|fall|fell)")
KYA_GIRA = re.compile(r"(?i)\b(?:paani|water|baarish|barish|varsha|rain\w*|boond\w*|drops?|barf|snow|dhaara?|jharna|roshni|prakash|light|kiran\w*|rays?|taapmaan|tap\w*|temperature|dabaav|dabav|pressure|star|level|dar|rate|maatra|amount|ph|keemat|price|voltage|current|speed|gati)\b[^.;,।]{0,12}$")


def toot_shabd(text: str) -> str:
    """The word at which something breaks or comes down; "" when nothing does. Water that runs into a pail falls, and a temperature falls: that is none (3 January 2027: a stick under a pail broke on "paani girta hai", the line's first words). Where a line tells of breaking and of falling, it is the breaking."""
    text = str(text or "")
    hits = [m for m in TOOT.finditer(text) if not _NAHI.search(text[max(0, m.start() - 8):m.end() + 14]) and not (GIRNA.match(m.group(0)) and KYA_GIRA.search(text[max(0, m.start() - 30):m.start()]))]
    best = next((m for m in hits if not GIRNA.match(m.group(0))), hits[0] if hits else None)
    return best.group(0) if best else ""


KAN = re.compile(r"(?i)\b(?:kan|kano\w*|molecules?|anu(?:on)?|atoms?|ions?|particles?|daan[ae]|daanon|grains?)\b")
PAANI = re.compile(r"(?i)\b(?:barf|paani|bhaap|os|ice|water|steam|vapou?r|snow|jal)\b")
BAHTI = re.compile(r"(?i)\b(?:nadi|dhaara?|river|stream|leher\w*|lahar\w*|samudra|sea|paani|water|hawa|wind)\b")
LAU = re.compile(r"(?i)\b(?:lau|flame|jyoti|aag|fire)\b")
NAYA = "~naya"                                # the place that is not named: where the picture has become new


def _at(world: dict, haalat: str) -> dict:
    """{a place: its outline} as the picture is in that state."""
    areas = (((world.get("haalat_at") or {}).get(haalat) or {}).get("areas") or {}) or (world.get("areas") or {})
    return {str(k): v["poly"] for k, v in areas.items() if isinstance(v, dict) and len(v.get("poly") or []) >= 3}


def _dabba(poly: list) -> tuple:
    xs, ys = [q[0] for q in poly], [q[1] for q in poly]
    return min(xs), min(ys), max(xs), max(ys)


def chauras(x0: float, y0: float, x1: float, y1: float, n: int = 6) -> list:
    """A box as a closed line of points."""
    side = lambda a, b: [[round(a[0] + (b[0] - a[0]) * i / n, 1), round(a[1] + (b[1] - a[1]) * i / n, 1)] for i in range(n)]
    c = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    return [p for i in range(4) for p in side(c[i], c[(i + 1) % 4])]


def _hawa(poly: list) -> list:
    """The air about a thing: over it where there is room, else all along the top of the picture, on both sides of it."""
    top = _dabba(poly)[1]
    return chauras(4, 3, 96, max(30.0, min(46.0, top - 3)))


def form(rows: list, kosh: dict, world: dict, text: str) -> list:
    """The entries of a line with the two homes of what it tells ({"ghar": the thing, "a": {...}, "b": {...}, ...}), when the line's picture changes, its words are of one of ``PARIVAAR``, and grains belong into this picture: the world is as small as they are, or the line names them."""
    from . import hote_hue, tasveer_karo
    from .chhaya_film import spoken
    fam = pehchaano(text)
    states = [tasveer_karo.naam_haalat(e["haalat"]) for e in rows if e.get("haalat")]
    if not fam or len(set(states)) < 2 or any(e.get("ghar") for e in rows):
        return rows
    if (world.get("naap") or "") in tasveer_karo.DIKHTI and not KAN.search(text):
        return rows
    was, now = _at(world, states[0]), _at(world, states[-1])
    size = lambda d, k: hote_hue.rakba(d[k]) if k in d else 0.0
    names = dict.fromkeys([*was, *now])
    less = sorted((k for k in names if size(was, k) - size(now, k) > .25), key=lambda k: (not spoken(text, k), size(now, k) - size(was, k)))
    more = sorted((k for k in names if size(now, k) - size(was, k) > .25), key=lambda k: (not spoken(text, k), size(was, k) - size(now, k)))
    thing = next((str(e["kiska"]) for e in rows if e.get("kiska") and str(e["kiska"]) in names), "")
    naam, a, b = fam["naam"], {"haal": fam["a"]}, {"haal": fam["b"]}
    if naam in ("zang", "sokhna"):                            # it comes into a thing that stays as large as it is
        thing = thing or next((k for k in names if spoken(text, k)), "")
        if not thing:
            return rows
        spring = next((k for k in less if k != thing), "") if naam == "sokhna" else ""
        x0, y0, x1, _ = _dabba(was.get(thing) or now[thing])
        a.update({"naam": spring} if spring else {"poly": _hawa(was.get(thing) or now[thing]) if naam == "zang" else chauras(x0 + 1, max(1.0, y0 - 18), x1 - 1, max(8.0, y0 - 2))})
        b["naam"] = NAYA
    elif naam in ("crystal", "jamna", "sanghanan", "jamaav"):       # it comes out of what is all round, and grows
        grown = thing if thing in more else next(iter(more), "")
        if not grown:
            return rows
        thing, home = grown, now[grown]
        b["naam"] = grown
        spring = next((k for k in less if k != grown), "") or _ghar_me(was or now, grown, home)
        a.update({"naam": spring} if spring in less else {"poly": (was.get(spring) or now.get(spring))} if spring else {"poly": _hawa(home)})
    else:                                                     # it goes from the thing into what is round it
        gone = thing if thing in less else next(iter(less), "")
        if not gone:
            return rows
        thing, home = gone, was[gone]
        a["naam"] = gone
        x0, y0, x1, y1 = _dabba(home)
        if fam["b"] == "gas":
            b["poly"] = _hawa(home)
            flame = next((k for k in names if LAU.search(k)), "")
            fam["hokar"] = {"naam": flame} if naam == "jalna" and flame else {"upar": gone} if naam == "jalna" else {"at": [round((x0 + x1) / 2, 1), round(max(2.0, y0 - 6), 1)]}
        elif naam == "ghulna":
            round_it = _ghar_me(was, gone, home)
            b["poly"] = was[round_it] if round_it else chauras(max(2, x0 - 24), max(3, y0 - 30), min(98, x1 + 24), min(97, y1 + 3))
        elif naam == "katna":
            stream = next((k for k in names if k != gone and BAHTI.search(k)), "")
            there = (was.get(stream) or now.get(stream)) if stream else chauras(*((x1 + 2, y0 + 20, 99, y1) if x0 + x1 < 100 else (1, y0 + 20, x0 - 2, y1)))
            u0, v0, u1, v1 = _dabba(there)
            right = (u0 + u1) >= (x0 + x1)
            b["poly"] = chauras((u0 + 2 * u1) / 3 if right else u0, v0 + (v1 - v0) * .15, u1 if right else (2 * u0 + u1) / 3, min(97, v1))
            b["bahav"] = 5 if right else -5
        else:
            grown = next((k for k in more if k != gone), "")
            b.update({"naam": grown} if grown else {"foot": gone})
    what = "H2O" if naam != "zang" and (PAANI.search(thing) or hote_hue._bahta(thing, kosh, world) in ("H2O", "drop", "water")) else fam.get("what") or "dana"
    if naam == "sokhna":
        what = "H2O"
    stuff = [e for e in rows if not ((e.get("ginti") or e.get("bheed") or e.get("bhaap")) and (str(e.get("par") or "") in (thing, a.get("naam"), b.get("naam")) or PAANI.search(str(e.get("ginti") or e.get("bheed") or e.get("bhaap")))))]
    more_ = {k: fam[k] for k in ("gire", "uthe", "garmi", "safar", "hokar") if k in fam}
    return [*stuff, {"ghar": thing, "parivaar": naam, "what": what, "a": a, "b": b, **({"what2": ["CO2", "H2O"]} if naam == "jalna" else {}), **more_, "shabd": next((e.get("shabd") for e in reversed(rows) if e.get("haalat") and e.get("shabd")), "")}]


def _ghar_me(areas: dict, naam: str, poly: list) -> str:
    """The smallest place of the picture in which that one lies (the water round a crystal)."""
    from . import hote_hue
    x, y = sum(q[0] for q in poly) / len(poly), sum(q[1] for q in poly) / len(poly)
    inside = [k for k, q in areas.items() if k != naam and hote_hue.andar_hai(q, x, y) and hote_hue.rakba(q) > 1.5 * hote_hue.rakba(poly)]
    return min(inside, key=lambda k: hote_hue.rakba(areas[k]), default="")


def dikhao(s: dict, e: dict, sid: str, on: str) -> None:
    """The entry put into its line of the film ("hote"); the outlines through the change come with the picture itself (``tools/film_build.py``)."""
    s.setdefault("hote", []).append({"id": sid, "kya": "ghar", "par": e["ghar"], "parivaar": e["parivaar"], "on": on, "n": 150, **{k: e[k] for k in ("what", "what2", "a", "b", "gire", "uthe", "garmi", "safar", "hokar") if k in e}})
