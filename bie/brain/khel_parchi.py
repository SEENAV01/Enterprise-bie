"""The writer's short slip for a game in which the world answers (``bie.khel-parchi/1``), and code's making of the whole of it.

Why (28 December 2026). ``khel_duniya`` plays a world the child sets, but its form had to be written by hand down to where each
thing stands: 8,000 to 10,000 letters a game, half of them places, widths, tolerances and windows. A book of 300 pages has some
thousands of teaching points. So the writer says on a slip only what needs a mind:

- the world: its numbers and what each may become, how it runs (``halat``, ``chaal``, ``had``: as in ``khel_duniya``);
- the wrong ideas, each as THE SAME WORLD WITH ONE THING CHANGED;
- ``duniya``: the scene he plays in first: what his hand sets, how far off the run ended, which things are there;
- ``chunav``: when what he must say is no amount but how it IS (the sign of a number, which law holds): the choices; his world runs and the true
  one beside it (``khel_chunav``);
- ``graph``: the same world with the eye of mathematics: what is along, what is up, what he already knows; he marks what comes;
- the words;
- ``gawaah``: a number the script, the book or the heading's motion model says, which this world must give back. A game whose law
  is written wrongly balances as well as a right one (another AI's nine worlds, the same day: 8 of 13 wrong laws passed); only a
  number from outside tells them apart.

Code does the rest: where things stand, the axes, how near is near enough, where the hand starts, the window, the plain words. It
tries each and keeps the one that ``khel_duniya``'s own checks pass; what no try can mend goes back to the writer in one
sentence. No AI is asked here, and nothing is written for one heading or one subject.
"""
from __future__ import annotations

import json
import math
import random
import re
from copy import deepcopy
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

from . import khel_chunav
from . import khel_duniya as kd
from . import soch, soch_film, vastu

SCHEMA = "bie.khel-parchi/1"
LIST = "bie.khel-parchi-heading/1"
MARK = "andaza"                                    # the child's mark on the graph
TRY = 12                                           # situations that must pass before a slip is a game
LOOK = 40                                          # situations looked at for the graph's axes
SEE = Path(__file__).resolve().parent / "khel" / "jagah.json"
MOVERS = ("naap.gaadi", "naap.gola")               # the wrong idea's own is shown beside these, faint
SATH = (*MOVERS, "naap.bindu", "naap.teer", "naap.patti")   # and in a choosing step the true one's beside these
GRAPH = {"x": 46, "y": 46, "chaudai": 40, "unchai": 28}
TOKRI = 10.5                                       # how high the words over what stands on a road reach
PALETTE = ("gold", "red", "cyan", "green", "purple")

_T = {"en": str, "hi": str}
_WORLD = {"kya": _T, "ikai": str, "shuru": float, "badle?": [float], "shabd?": {"*": _T}}
_PARCHI = {
    "schema": str, "point": str, "naam": _T, "maan": {"*": _WORLD}, "hisaab?": {"*": object}, "halat": {"*": object},
    "chaal": [{"id": str, "dar": dict, "tak?": object, "phir?": dict}], "ruko?": [{"id": str, "jab": object}], "had": object, "theek?": [object],
    "gawaah": [{"kya": object, "kitna": float, "kahan": str, "maan?": dict}],
    "soch": [{"id": str, "badlo": dict, "kahe": _T, "jab?": object, "kahan?": str}],
    "duniya?": {"jagah": str, "haath": {"naam": str, "kya": _T, "ikai": str, "se": object, "tak": object, "par?": str}, "lakshya": object, "chhoot?": object, "nahi?": object,
                "maan?": dict, "theek?": [object], "cheezein": [{"naam": str, "card": str, "par?": str, "maan": dict}], "kahe": _T, "kam": _T, "zyada": _T, "jeet": _T, "madad": [_T]},
    "chunav?": {"jagah": str, "chunna": [{"naam": str, "kya": _T, "vikalp": [{"maan": object, "kahe": _T}]}], "maan?": dict, "theek?": [object],
                "cheezein": [{"naam": str, "card": str, "par?": str, "maan": dict}], "kahe": _T, "jeet": _T, "alag?": _T, "madad": [_T]},
    "graph?": {"x": {"naam": _T, "ikai": str, "kis": str}, "y": {"naam": _T, "ikai": str, "kya": object}, "maan?": dict, "theek?": [object],
               "jaana?": [{"x": object, "y": object}], "kahe": _T, "kam?": _T, "zyada?": _T, "jeet": _T, "madad": [_T]}}


class ParchiError(ValueError):
    """A slip no game can be made of, with the reason."""


@lru_cache(maxsize=1)
def jagahen() -> dict:
    return json.loads(SEE.read_text(encoding="utf-8"))


def _jagah(D: dict) -> dict:
    """The place of this step; on a road the sky is opened higher when something is to hang in it."""
    place = dict(jagahen()[D["jagah"]])
    if "upar" in place and any(not x.get("par") and (x["card"] != "naap.rekha" or soch_film.khadi(x)) for x in D["cheezein"]):
        a, b, w, h = place["khidki"]
        place["khidki"] = [a, place["upar"], w, h + b - place["upar"]]
    return place


def _both(en: str, hi: str) -> dict:
    return {"en": en, "hi": hi}


def _axis(low: float, high: float, most: int = 6, upar: float = 0.0) -> tuple:
    """(from, to, step) of an axis that holds both, from nought unless something is below it. ``upar``: the share left free at the top."""
    low, high = min(0.0, low), max(0.0, high) * (1 + upar)
    by = soch_film.tak_kadam(low, high, most)
    return math.floor(low * 1.02 / by) * by if low < 0 else 0.0, math.ceil(high * 1.02 / by) * by if high > 0 else 0.0, by


def _sthiti(form: dict, k: dict, many: int, seed: int = 5) -> list:
    """Numbers of the world as situations may give them, the form's own first; only what ``theek`` allows."""
    rng, specs, fixed = random.Random(f"{form['id']}/{seed}"), *kd.ank_of(form, k)
    free, out = [m for m in specs if m not in fixed and len(kd._values(specs[m])) > 1], []
    for i in range(many * 6):
        given = {m: rng.choice(kd._values(specs[m])) for m in free} if i else {}
        maan = kd.maan_of(form, k, given)
        env = kd._bare(form, maan)
        if all(kd._num(x, env) for x in [*(form.get("theek") or []), *(k.get("theek") or [])]):
            out.append(maan)
        if len(out) == many or not free:
            break
    return out


def _chips(form: dict, k: dict, chhodo: set) -> list:
    """What the child is told of this situation: each number that may be another one next time and on which this step rests."""
    specs, fixed = kd.ank_of(form, k)
    out, seen, todo = [], set(), [*form["halat"].values(), form["had"], *[r["jab"] for r in form.get("ruko") or []], *[v for q, v in (k.get("lakshya") or {}).items() if q != "chhoot"], *fixed.values()]
    for p in form["chaal"]:
        todo += [*p["dar"].values(), *(p.get("phir") or {}).values(), p.get("tak", 0)]
    while todo:
        for n in kd.naam_of(todo.pop()) - seen:
            seen.add(n)
            todo.append((form.get("hisaab") or {}).get(n, 0))
    for n, x in specs.items():
        if n in fixed or n in chhodo or n not in seen or len(kd._values(x)) < 2:
            continue
        unit = f" {x['ikai']}" if x["ikai"] and x["ikai"] != "₹" else ""
        money = "₹" if x["ikai"] == "₹" else ""
        cap = lambda s: s if re.match(r"[A-Za-z][\d₀-₉]*\b(?!')", s) and not s[1:2].isalpha() else s[:1].upper() + s[1:]      # "a at the start" is the symbol a, never A
        if x.get("shabd"):                         # a number that is a word to him ("plus is: up")
            out += [dict(_both(f"{cap(x['kya']['en'])}: {w['en']}", f"{cap(x['kya']['hi'])}: {w['hi']}"), jab=f"{n} == {v}") for v, w in x["shabd"].items()]
            continue
        out.append(_both(f"{cap(x['kya']['en'])}: {money}{{{n}}}{unit}", f"{cap(x['kya']['hi'])}: {money}{{{n}}}{unit}"))
    return out


# ---- the scene --------------------------------------------------------------------------------------------------------------
def _naap(lib: dict, group: list, envs: list) -> tuple:
    """(left, top, right, bottom) of a thing standing by itself at its size 1, with what stands on it, over the moments it is seen at."""
    seen = []
    for env in envs:
        them = []
        for x in group:
            given, card = {}, lib[x["card"]]
            for n, v in x["maan"].items():
                spec = vastu.properties(card).get(n)
                if not spec:
                    raise ParchiError(f"{x['naam']}: its card has no number {n!r}")
                given[n] = kd._clamp(spec, kd._num(v, env)) if spec["type"] == "number" else vastu.words(v, env) if spec["type"] == "text" else v
            them.append({"naam": x["naam"], "card": x["card"], **({"par": x["par"]} if them else {"x": 0, "y": 0}), "maan": dict(given, dikhe=1, **({} if them else {"size": 1}))})
        seen += [b[2:] for b in vastu.boxes(vastu.things({"cheezein": them}))]
    if not seen:
        return (-4, -4, 4, 4)
    return min(b[0] for b in seen), min(b[1] for b in seen), max(b[2] for b in seen), max(b[3] for b in seen)


def _bharo(k: dict) -> dict:
    """The step without its empty fields."""
    return {n: v for n, v in k.items() if v not in ({}, [], None)}


def _sawaar(step: str, things: list, names: set, line: dict | None, width: float) -> list:
    """What stands on another thing, each made fit for the line it stands on: a car's front at its place, bars in rows under it."""
    riders, there = [x for x in things if x.get("par")], names | ({line["naam"]} if line else set())
    for x in riders:
        if x["par"] not in there:
            raise ParchiError(f"{step}: {x['naam']} stands on {x['par']}, which is not there")
    bars = -1
    if not line:
        return riders
    for x in riders:
        m, card = x["maan"], x["card"]
        if x["par"] != line["naam"]:
            continue
        if card == "naap.gaadi":
            m.setdefault("bada", 1.4)
            m["maan"] = f"({m.get('maan', 0)}) - {3.3 * float(m['bada'] if isinstance(m['bada'], (int, float)) else 1.4):.3g} * (({line['maan']['tak']}) - ({line['maan']['se']})) / {width}"
            x["dy"] = 1.6
        elif card == "roz.board":
            x["dy"] = -3.2
        elif card == "naap.patti":
            m.setdefault("mota", 1.8)
            m.setdefault("ank", 0)
            if not m["ank"]:
                m.setdefault("naam", x["naam"][:24])      # a bar with no word says nothing
            if m.get("naam") and not m["ank"]:
                m.setdefault("sirf_naam", 1)
            with_ = next((y for y in riders if y is not x and y["card"] == "naap.patti" and "dy" in y and m.get("shuru") not in (0, "0", y["maan"].get("shuru"))), None)
            if with_:                              # it begins where another ends: one row
                x["dy"] = with_["dy"]
            else:
                bars += 1
                x["dy"] = 10.6 + 5.4 * bars
            m.setdefault("rang", PALETTE[(bars + (1 if with_ else 0)) % len(PALETTE)])
        elif card == "naap.nishan":
            m.setdefault("lamba", 4)
            m.setdefault("rang", "red")
    return riders


def _khade(step: str, lib: dict, things: list, line: dict | None, place: dict, envs: list, most: int = 3) -> list:
    """What stands by itself, each with a room of its own on the ground, as large as the room lets it be with all that stands on it. Where
    the road is the ground itself, it hangs over what goes along the road: a car would drive through the speedometer."""
    free = [x for x in things if not x.get("par") and x is not line]
    rows = [x for x in free if x["card"] == "naap.teer" and x["maan"].get("disha", 0) in (0, 180)]
    rows = rows if len(rows) > 1 else []
    slots = [[x] for x in free if x not in rows]
    if rows:
        slots.append(rows)                         # arrows along the way stand one over the other in one room
    if len(slots) > most or len(rows) > most:
        raise ParchiError(f"{step}: three things at most stand by themselves; more is a crowd, not a scene")
    top, wide_ = place["khidki"][1] + 3, place["tak"] - place["se"]
    small = [len(s) == 1 and s[0]["card"] in ("naap.meter", "naap.ghadi") for s in slots]
    if line and place["zameen"] > line["y"] * 0.5625 - 6 and any(small) and (all(small) or rows):
        few = min(wide_ / len(slots), 26)          # over a road an instrument hangs where the way begins: the board he sets stands farther on
        widths = [few if q else (wide_ - few * sum(small)) / max(1, len(slots) - sum(small)) for q in small]
    else:
        widths = [wide_ / max(1, len(slots))] * len(slots)
    where = {id(x): (place["se"] + sum(widths[:i]), widths[i]) for i, s in enumerate(slots) for x in s}
    over = line["y"] * 0.5625 - TOKRI if line and any(x.get("par") == line["naam"] for x in things) else place["zameen"]
    for x in free:
        m, (left, room) = x["maan"], where[id(x)]
        ground = min(place["zameen"], over) if x["card"].startswith("naap.") or line and place["zameen"] > line["y"] * 0.5625 - 6 else place["zameen"]      # a cup stays on its table
        high, wide = ground - top, room - 3
        for n in ("hat_x", "hat_y", "size"):          # where it stands and how large it is, is code's
            m.pop(n, None)
        if x["card"] == "naap.maidan":                # a field is made for its room, its numbers as large as anywhere
            m.update(unchai=round(high - 3.5, 2), chaudai=round(wide - 9, 2))
            if not m.get("ank_x") and all(isinstance(m.get(n, v), (int, float)) for n, v in (("x_se", 0), ("x_tak", 10), ("y_se", 0), ("y_tak", 6))):
                w, h = float(m.get("x_tak", 10)) - float(m.get("x_se", 0)), float(m.get("y_tak", 6)) - float(m.get("y_se", 0))
                more = h * min(m["chaudai"] / m["unchai"], 1.1) - w      # a tube 4 m wide and 9 high leaves its things no room for their names: the same field, wider
                if more > 0:
                    m.update(x_se=round(float(m.get("x_se", 0)) - more / 2, 4), x_tak=round(float(m.get("x_tak", 10)) + more / 2, 4))
        elif soch_film.khadi(x):
            m["chaudai"] = round(high - 5, 2)
        on = [x]
        on += [y for y in things if y.get("par") in {z["naam"] for z in on}]
        try:
            box = _naap(lib, on, envs)
        except (ParchiError, vastu.VastuError) as e:
            raise ParchiError(f"{step}: {x['naam']}: {e}".replace(f"{x['naam']}: {x['naam']}: ", f"{x['naam']}: ")) from None
        size = min(wide / max(1e-6, box[2] - box[0]), high / max(1e-6, box[3] - box[1]), 1.6)
        if x in rows:                                 # arrows along the way stand one over the other in one room
            size = min(size, (high / len(rows) - 0.5) / max(1e-6, box[3] - box[1]), 1.3)
            ground -= (len(rows) - 1 - rows.index(x)) * high / len(rows)
        m["size"] = round(size, 3)
        x["x"] = round(left + room / 2 - size * (box[0] + box[2]) / 2, 2)
        x["y"] = round((ground - size * box[3]) / 0.5625, 2)
        x["_"] = (box, left + room / 2, ground)
    arrows = [x for x in free if x["card"] == "naap.teer"]
    for x in free:                                 # arrows of one scene are of one thickness, however far each goes
        box, middle, ground = x.pop("_")
        if x in arrows and len(arrows) > 1:
            x["maan"]["size"] = size = min(y["maan"]["size"] for y in arrows)
            x["x"], x["y"] = round(middle - size * (box[0] + box[2]) / 2, 2), round((ground - size * box[3]) / 0.5625, 2)
    return free


RANG = ("blue", "gold", "purple", "green")             # a dot's own colour: white is lost on a wall and in the sky


def _bina_ikai(x: dict) -> dict:
    """A thing whose unit its writer did not say has none: a card's own "J" under heaps of RuBP is wrong (job bi7-a, 30 December 2026)."""
    spec = vastu.properties(vastu.cards().get(x["card"]) or {})
    if (spec.get("ikai") or {}).get("default"):
        x.setdefault("maan", {}).setdefault("ikai", "")
    return x


def _naap_ki(naam: str, ikai: str, sab: set) -> bool:
    """Whether a line with this name can hold a number of this unit: a speed marked on a road's metres is a false picture. A line that
    names no unit of this world is taken as fit."""
    said = set(re.findall(r"[^\s(),]+", str(naam or ""))) & sab
    return not said or not ikai or ikai in said


def _haath_ki_line(form: dict, H: dict, line: dict, there: list) -> bool:
    """Whether the hand's numbers stand on its line the other way (a depth of 0 to 180 on a line from −180 to 0). A line that holds them
    in neither way is told."""
    ends = [[kd._num(x, kd._bare(form, m)) for x in (H["se"], H["tak"], line["maan"]["se"], line["maan"]["tak"])] for m in there]
    near = lambda a, b, lo, hi: lo - 0.02 * (hi - lo) <= a and b <= hi + 0.02 * (hi - lo)
    if all(near(a, b, lo, hi) for a, b, lo, hi in ends):
        return False
    if all(near(-b, -a, lo, hi) for a, b, lo, hi in ends):
        return True
    a, b, lo, hi = next(e for e in ends if not near(*e))
    raise ParchiError(f"haath: {H['naam']} goes from {a:g} to {b:g} and its line {line['naam']} only from {lo:g} to {hi:g}: the line holds all of it")


def _saaf(things: list, there: list, form: dict, chalte: set, haath: str = "") -> None:
    """What is written on the things, as a child needs it: the only car is not called "car"; a number that is worked out is rounded; an
    instrument's number does not flicker; two marks of one standing line do not write over each other."""
    cars = [x for x in things if x["card"] == "naap.gaadi"]
    if len(cars) == 1:
        cars[0]["maan"].pop("naam", None)
    dots = [x for x in things if x["card"] == "naap.bindu"]
    for i, x in enumerate(dots):
        x["maan"].setdefault("rang", RANG[i % len(RANG)])
        if isinstance(x["maan"].get("maan"), str) and kd.naam_of(x["maan"]["maan"]) & chalte:
            x["maan"].setdefault("ank", 0)            # it goes along a scale: its number would only flicker
    for line in things:                               # two that fall side by side are seen side by side
        its = [x for x in dots if x.get("par") == line["naam"]]
        if soch_film.khadi(line) and len(its) > 1:
            wide = 5 + 1.25 * max(len(str(x["maan"].get("naam") or "")) for x in its)
            for i, x in enumerate(its):
                x["dx"] = round(3 + i * wide, 2)
                x["maan"].setdefault("naam_kahan", 1)
    for x in things:
        m, card = x["maan"], x["card"]
        said = m.get("maan" if card != "naap.ghadi" else "pal")
        moves = isinstance(said, str) and bool(kd.naam_of(said) & chalte)
        if card in ("naap.meter", "naap.ghadi") and moves:
            by = soch_film.tak_kadam(0, 60 if card == "naap.ghadi" else kd._num(m.get("tak", 100), kd._bare(form, there[0])) - kd._num(m.get("se", 0), kd._bare(form, there[0])), 300 if card == "naap.meter" else 600)
            m["maan" if card == "naap.meter" else "pal"] = f"round(({said}) / {by:g}) * {by:g}"
        if card == "naap.nishan" and isinstance(said, str) and not moves and haath not in kd.naam_of(said) and m.get("ank", 1) and any(abs(kd._num(said, kd._bare(form, q)) * 10 % 1) > 1e-6 for q in there):
            m.update(naam=f"{m.get('naam') or ''} {{{said}|~1}}".strip(), ank=0)
        if card == "naap.raasta" and "taar" not in x:      # the way of the thing beside it: the run's own thread, up to now
            its = next((y for y in things if y.get("par") == x.get("par") and y["card"] in ("naap.bindu", "naap.gola")), None)
            along, up = ((its["maan"].get("x"), its["maan"].get("y")) if its["card"] == "naap.gola" else (None, its["maan"].get("maan"))) if its else (None, None)
            x["taar"] = {q: str(v) for q, v in (("tx", along), ("ty", up)) if v is not None and (str(v) in form["halat"] or not kd.naam_of(v) & chalte)}
            m.pop("naam", None)                       # it is seen to be the way; its name would stand on the thing
            if set(x["taar"].values()) & set(form["halat"]):
                m.update(se=0, tak="t")
            else:
                del x["taar"]


def _teer(things: list, envs: list, chalte: set) -> None:
    """Arrows, by the worlds they are seen in: the longest takes a sixth of the width, and its number goes in readable steps."""
    for x in things:
        if x["card"] == "naap.teer":
            m = x["maan"]
            most = max([1e-9, *[abs(kd._num(m.get("maan", 10), e)) for e in envs]])
            if "per" not in m:
                m["per"] = float(f"{16 / most:.3g}")
            if isinstance(m.get("maan"), str) and kd.naam_of(m["maan"]) & chalte and most > 1e-6:
                by = soch_film.tak_kadam(0, most, 200)
                m["maan"] = f"round(({m['maan']}) / {by:g}) * {by:g}"


def _shabd_jagah(form: dict, k: dict) -> None:
    """Words that stand on words, or are cut by the edge, are mended here and not sent back: a name looks for another place; then what says
    least goes, the name of his own mark first (his finger is on it), then a number that a scale beside it says too, then a name. Each
    change is kept only if the screen is clearer for it, over several situations, before the run and after a win."""
    lib, there = vastu.cards(), _sthiti(form, k, 5)
    if "chunav" in k:
        kept = [(m, [khel_chunav.sahi(form, k, m)]) for m in there]
        kept = [(m, [t[0], *khel_chunav.soch_ke(form, k, m, t[0]).values()]) for m, t in kept]
        crowd = lambda: sum(len(khel_chunav.bheed(form, k, m, picks)) for m, picks in kept)
    else:
        kept = [(m, h) for m, h in ((m, kd.hal(form, k, m)) for m in there) if h["jeet"]]
        crowd = lambda: sum(len(kd.bheed(form, k, m, h)) for m, h in kept)
    left = crowd()
    own = (k.get("haath") or {}).get("cheez")
    spec = lambda x: vastu.properties(lib[x["card"]])
    order = sorted(k["cheezein"], key=lambda x: x["naam"] != own)
    changes = [(x, {"naam_kahan": i}) for x in order if x["maan"].get("naam") and "naam_kahan" in spec(x) and spec(x)["naam_kahan"].get("max") is not None
               for i in range(int(spec(x)["naam_kahan"].get("min", 0)), int(spec(x)["naam_kahan"]["max"]) + 1)]
    changes += [(x, {"naam": ""}) for x in order if x["naam"] == own and spec(x).get("naam", {}).get("type") == "text"]
    changes += [(x, {"ank": 0}) for x in order if x.get("par") and "ank" in spec(x)]
    changes += [(x, {"naam": ""}) for x in order if x["naam"] != own and x.get("par") and x["card"] in ("naap.nishan", "naap.patti", "naap.gaadi") and x["maan"].get("naam")]
    bars = [x for x in k["cheezein"] if x["card"] == "naap.patti" and "dy" in x]
    low = max((x["dy"] for x in bars), default=0)
    changes = [*[(x, {"dy": low + 5.4}) for i, x in enumerate(bars) if any(y["dy"] == x["dy"] for y in bars[:i])], *changes]      # two bars of one row whose names meet: each its own row
    for x, to in changes:
        if not left:
            return
        its = x if "dy" in to else x["maan"]
        was = dict(its)
        its.update(to)
        now = crowd()
        if now < left:
            left = now
        else:
            its.clear()
            its.update(was)


def _scene(form: dict, P: dict, near: float = 0.04) -> dict:
    """The first step: the scene, everything in its place. ``near``: how much of the hand's way, each side, is near enough."""
    D, place, lib = P["duniya"], _jagah(P["duniya"]), vastu.cards()
    H = D["haath"]
    k = {"id": "duniya", "maan": dict(D.get("maan") or {}), "theek": list(D.get("theek") or []),
         "haath": {"naam": H["naam"], "se": H["se"], "tak": H["tak"], "shuru": H["se"], "par": "", "taraf": "X"},
         "lakshya": {"kami": D["lakshya"], "chhoot": 1, **({"nahi": D["nahi"]} if "nahi" in D else {})},
         "kahe": D["kahe"], "cheezein": [], "khidki": {"duniya": place["khidki"]}, "peeche": {"duniya": place["peeche"]},
         "soch": [{q: s[q] for q in ("id", "jab", "badlo", "kahe") if q in s} for s in P["soch"] if s.get("kahan", "duniya") == "duniya"],
         "kam": D["kam"], "zyada": D["zyada"], "jeet": D["jeet"], "madad": D["madad"]}
    if "graph" in P:
        k["maan"][MARK] = "0"
    there = _sthiti(form, k, 6)
    if not there:
        raise ParchiError("theek: no situation keeps to it")
    first = there[0]
    reach = max(kd.pahunch(k, m, form)[1] - kd.pahunch(k, m, form)[0] for m in there)
    k["haath"]["kadam"] = soch_film.tak_kadam(0, reach, 200)
    lo, hi = kd.pahunch(k, first, form)
    run = kd.chalao(form, dict(first, **{H["naam"]: (lo + hi) / 2}))
    envs = [dict(kd.pal(form, run, u * run["T"]), s=u, chala=float(u > 0), pakka=float(u == 1), **{H["naam"]: (lo + hi) / 2}) for u in (0.0, 0.5, 1.0)]
    things, names = [_bina_ikai(deepcopy(x)) for x in D["cheezein"]], {x["naam"] for x in D["cheezein"]}
    lines = [x for x in things if x["card"] == "naap.rekha" and "par" not in x and not soch_film.khadi(x)]
    if len(lines) > 1:
        raise ParchiError("duniya: one number line at most; the scene has one way along")
    chalte = _chalte(form, {H["naam"]})
    _teer(things, envs, chalte)
    _saaf(things, there, form, chalte - {H["naam"]}, H["naam"])
    up = next((x for x in things if soch_film.khadi(x) and "par" not in x and (H.get("par") == x["naam"] or any(y.get("par") == x["naam"] and H["naam"] in kd.naam_of(str(y["maan"].get("maan", 0))) for y in things))), None)
    if up and not lines:                           # his mark goes up and down on a line that stands
        return _khada_haath(form, P, k, up, things, names, place, there, envs, near)
    if not lines:                                  # nothing to move along: the hand gets a line of its own
        name = "Haath ki line"
        lines = [{"naam": name, "card": "naap.rekha", "maan": {"se": H["se"], "tak": H["tak"], "naam": H["kya"]["en"] + (f" ({H['ikai']})" if H["ikai"] else "")}}]
        things += lines
    line = lines[0]
    slider = not _naap_ki(line["maan"].get("naam"), H["ikai"], {str(x["ikai"]) for x in form["maan"].values() if x.get("ikai")} | {"m", "cm", "km", "s", "min"})
    if slider:                                     # what he sets is no place on this line (a speed, on a road in metres): a slider of its own under the scene
        things[:] = [x for x in things if not (x.get("par") == line["naam"] and str((x.get("maan") or {}).get("maan")).strip() == H["naam"])]
        reach_ = _axis(0, max(kd._num(x["maan"]["maan"], e) for x in things if x.get("par") == line["naam"] and x["maan"].get("maan") is not None for e in envs)) if "tak" not in line["maan"] else (0, 0, 0)
        line["maan"].setdefault("se", reach_[0])
        line["maan"].setdefault("tak", reach_[1])
    line["maan"].setdefault("se", H["se"])
    line["maan"].setdefault("tak", H["tak"])
    span = max(kd._num(line["maan"]["tak"], kd._bare(form, m)) - kd._num(line["maan"]["se"], kd._bare(form, m)) for m in there)
    line["maan"].setdefault("kadam", soch_film.tak_kadam(0, span, 10))
    width = 88
    cars = [x for x in things if x["card"] == "naap.gaadi" and x.get("par") == line["naam"]]
    if cars:                                       # a car stands with its front at its place, so the road begins a car earlier
        line["maan"]["se"] = f"({line['maan']['se']}) - 0.13 * (({line['maan']['tak']}) - ({line['maan']['se']}))"
        width = 84
    line.update(x=50 if width == 88 else 48, y=place["line"])
    line["maan"].setdefault("chaudai", width)
    k["haath"]["par"] = line["naam"]
    riders = _sawaar("duniya", things, names, line, width)
    held = None if slider else next((x for x in riders if x["par"] == line["naam"] and H["naam"] in kd.naam_of(str(x["maan"].get("maan", 0))) and x["card"] != "naap.gaadi"), None)
    if slider:
        del k["haath"]["par"]
        k["haath"].update(taraf="S", kya=H["kya"], ikai=H["ikai"])
    elif not held:
        held = {"naam": "Nishaan", "card": "naap.nishan", "par": line["naam"], "maan": {"maan": H["naam"], "naam": H["kya"]["en"], "ank": 1, "ikai": "", "lamba": 4, "rang": "red"}}
        held["maan"] = {n: v for n, v in held["maan"].items() if n in vastu.properties(lib["naap.nishan"])}
        things.append(held)
    if held:
        if _haath_ki_line(form, H, line, there):
            k["haath"]["ulta"] = True
            held["maan"]["maan"] = f"-({H['naam']})"
        k["haath"].update(cheez=held["naam"], pakad=[0, 6.6 if held["card"] != "roz.board" else 7.2])
    free = _khade("duniya", lib, things, line, place, envs)
    for x in things:
        x["panel"] = "duniya"
        if x["card"] in MOVERS and k["soch"]:
            x["soch_mein"] = True
    k["cheezein"] = [line, *free, *[x for x in riders if x is not line], *([held] if held and held not in riders else [])]
    if not any(x["card"] == "naap.patti" for x in riders) and place["line"] * 0.5625 + 13.8 < sum(place["khidki"][1::2]):
        a, b, w, h = place["khidki"]               # no bars under the line: the window ends under the hand
        k["khidki"]["duniya"] = [a, b, w, round(place["line"] * 0.5625 + 13.8 - b, 2)]
    return _nazdeek(form, k, D, there, near)


def _chalte(form: dict, aur: set) -> set:
    """The numbers that change while the world runs, or by the child's hand."""
    out = set(form["halat"]) | {"t"} | aur
    for _ in form.get("hisaab") or {}:
        out |= {n for n, v in form["hisaab"].items() if kd.naam_of(v) & out}
    return out


def _khada_haath(form: dict, P: dict, k: dict, up: dict, things: list, names: set, place: dict, there: list, envs: list, near: float = 0.04) -> dict:
    """The scene in which the hand's own line stands: his mark goes up and down on it, held from the side."""
    D, lib = P["duniya"], vastu.cards()
    H, m = D["haath"], up["maan"]
    m.setdefault("se", H["se"])
    m.setdefault("tak", H["tak"])
    m.setdefault("kadam", soch_film.tak_kadam(0, max(kd._num(m["tak"], kd._bare(form, q)) - kd._num(m["se"], kd._bare(form, q)) for q in there), 8))
    held = next((x for x in things if x.get("par") == up["naam"] and H["naam"] in kd.naam_of(str(x["maan"].get("maan", 0)))), None)
    if not held:
        held = {"naam": "Nishaan", "card": "naap.nishan", "par": up["naam"], "maan": {"maan": H["naam"], "naam": H["kya"]["en"], "ank": 1, "rang": "red"}}
        things.append(held)
    if _haath_ki_line(form, H, up, there):
        k["haath"]["ulta"] = True
        held["maan"]["maan"] = f"-({H['naam']})"
    marks = [x for x in things if x.get("par") == up["naam"] and x["card"] == "naap.nishan"]
    for x in marks:                                # his own mark's name stands farther out than the others'
        x["maan"]["naam_hat"] = 0 if x is not held else min(40, 2 + 1.25 * max((len(vastu.words(str(y["maan"].get("naam") or ""), kd._bare(form, there[0]))) for y in marks if y is not held), default=-2))
    a, b, w, _ = place["khidki"]
    k["khidki"]["duniya"] = [a, b, w, round(place["zameen"] + 4 - b, 2)]
    riders = _sawaar("duniya", things, names, None, 0)
    free = _khade("duniya", lib, things, None, place, envs)
    for x in things:
        x["panel"] = "duniya"
        if x["card"] in (*MOVERS, "naap.bindu") and k["soch"] and x is not held:
            x["soch_mein"] = True
    hold = round(-11 * m["size"] - 4, 2)
    if up["x"] + hold < a + 5:                     # room for the finger too: the line stands a little farther in
        up["x"] = round(a + 5 - hold, 2)
    k["haath"].update(par=up["naam"], taraf="V", cheez=held["naam"], pakad=[hold, 0])
    k["cheezein"] = [*free, *riders]
    return _nazdeek(form, k, D, there, near)


def _nazdeek(form: dict, k: dict, D: dict, there: list, near: float) -> dict:
    """What is left when everything has its place: the chips, clear names, and how near is near enough."""
    k["jaankari"] = _chips(form, k, {k["haath"]["naam"], MARK})
    if "chhoot" in D:
        k["lakshya"]["chhoot"] = D["chhoot"]
    else:                                          # near enough: about a twelfth of the hand's way
        room_ = []
        for m in there:
            try:
                zero = kd.hal(form, dict(k, lakshya=dict(k["lakshya"], chhoot=1e-9)), m)["beech"]
            except (kd.DuniyaError, ZeroDivisionError, OverflowError):
                zero = None
            if zero is None:
                continue
            a, b = kd.pahunch(k, m, form)
            off = [abs(kd.natija(form, k, m, min(b, max(a, zero + d * (b - a))))["kami"]) for d in (-near, near)]
            room_.append(max(1e-9, sorted(off)[0]))
        if not room_:
            raise ParchiError("duniya: lakshya: nowhere in the hand's reach is it 0")
        k["lakshya"]["chhoot"] = float(f"{sorted(room_)[len(room_) // 2]:.3g}")
    return _bharo(k)


# ---- the choices ------------------------------------------------------------------------------------------------------------
ALAG = _both("Your world ran. The faint one is the true one: where do the two part?", "Tumhari duniya chali. Halki wali sach hai: dono kahan alag hue?")


def _chunav(form: dict, P: dict) -> dict:
    """The step in which he says how the world is by choosing: the scene, wide enough for his world and the true one. A line he moves
    nothing on may lie or stand; its reach, an arrow's length and what is drawn faint are found by running every world he can say."""
    D, place, lib = P["chunav"], _jagah(P["chunav"]), vastu.cards()
    chosen = {c["naam"] for c in D["chunna"]}
    k = {"id": "chunav", "maan": dict(D.get("maan") or {}), "theek": list(D.get("theek") or []), "chunav": deepcopy(D["chunna"]), "kahe": D["kahe"], "cheezein": [],
         "khidki": {"duniya": list(place["khidki"])}, "peeche": {"duniya": place["peeche"]},
         "soch": [{q: s[q] for q in ("id", "jab", "badlo", "kahe") if q in s} for s in P["soch"] if s.get("kahan", "chunav") == "chunav" and set(s["badlo"]) <= chosen],
         "alag": D.get("alag") or ALAG, "jeet": D["jeet"], "madad": D["madad"]}
    if "graph" in P:
        k["maan"][MARK] = "0"
    lost = sorted(chosen - set(form["maan"]))
    if lost:
        raise ParchiError(f"chunna: {', '.join(lost)}: a choice is of a number of the world: give it in maan with its true first value")
    if not k["soch"]:
        raise ParchiError(f"soch: no wrong idea is a choice here: give one whose badlo changes {', '.join(sorted(chosen))} and nothing else")
    there = _sthiti(form, k, 5)
    if not there:
        raise ParchiError("theek: no situation keeps to it")
    true, every = [], []                           # the moments of the true worlds, and of every world one choice makes
    for m in there:
        right = khel_chunav.sahi(form, k, m)
        for pick in [right, *[[*right[:i], j, *right[i + 1:]] for i, c in enumerate(k["chunav"]) for j in range(len(c["vikalp"])) if j != right[i]]]:
            run = kd.chalao(form, khel_chunav.chuna(form, k, m, pick))
            seen = [dict(kd.pal(form, run, u * run["T"]), s=u, chala=float(u > 0), pakka=float(u == 1)) for u in (0.0, 0.25, 0.5, 0.75, 1.0)]
            every += seen
            true += seen if pick == right else []
    things, names = [_bina_ikai(deepcopy(x)) for x in D["cheezein"]], {x["naam"] for x in D["cheezein"]}
    _saaf(things, there, form, _chalte(form, chosen))
    for x in things:                               # what waits till he has chosen is hidden by code; an arrow is no nought meanwhile
        if x["card"] == "naap.teer" and isinstance(x["maan"].get("maan"), str):
            x["maan"]["maan"] = re.sub(r"\bchala\b", "1", x["maan"]["maan"])
    _teer(things, every, _chalte(form, chosen))
    for x in things:
        if x["card"] == "naap.rekha":              # as far as the true worlds go
            m = x["maan"]
            at = [kd._num(y["maan"].get(n, 0), e) for y in things if y.get("par") == x["naam"] for n in ("maan", "shuru") if n in y["maan"] for e in true]
            se, tak, _ = _axis(min(at, default=0), max(at, default=10))
            m.setdefault("se", se)
            m.setdefault("tak", tak)
            span = max(kd._num(m["tak"], e) - kd._num(m["se"], e) for e in true)
            m.setdefault("kadam", soch_film.tak_kadam(0, span, 6 if soch_film.khadi(x) else 10))
            if soch_film.khadi(x):
                m.setdefault("chaudai", soch_film.KHADI_LAMBI)
    lines = [x for x in things if x["card"] == "naap.rekha" and "par" not in x and not soch_film.khadi(x)]
    if len(lines) > 1:
        raise ParchiError("one lying number line at most; the scene has one way along")
    line = lines[0] if lines else None
    if line:
        line.update(x=50, y=place["line"])
        line["maan"].setdefault("chaudai", 84)
        cars, m = [x for x in things if x["card"] == "naap.gaadi" and x.get("par") == line["naam"]], line["maan"]
        if any(kd._num(x["maan"].get("maan", 0), e) - 0.13 * (kd._num(m["tak"], e) - kd._num(m["se"], e)) < kd._num(m["se"], e) for x in cars for e in true):
            m["se"] = f"({m['se']}) - 0.13 * (({m['tak']}) - ({m['se']}))"      # here too the road begins a car earlier
    else:                                          # nothing lies under the ground: the window ends there
        a, b, w, _ = place["khidki"]
        k["khidki"]["duniya"] = [a, b, w, round(place["zameen"] + 4 - b, 2)]
    riders = _sawaar("chunav", things, names, line, 84)
    free = _khade("chunav", lib, things, line, place, every)
    moving = _chalte(form, chosen)
    for x in things:
        x["panel"] = "duniya"
        if x["card"] in SATH and any(kd.naam_of(v) & moving for n, v in x["maan"].items() if vastu.properties(lib[x["card"]]).get(n, {}).get("type") == "number"):
            x["soch_mein"] = True
    k["cheezein"] = [*([line] if line else []), *free, *riders]
    k["jaankari"] = _chips(form, k, {MARK, *chosen})
    return _bharo(k)


# ---- the graph --------------------------------------------------------------------------------------------------------------
def _chalta(P: dict) -> str:
    """The number the world itself reads for what is along the graph: "alarm" when the slip says {"alarm": "kab"}, else kab."""
    kis = P["graph"]["x"]["kis"]
    return next((n for n, v in (P["graph"].get("maan") or {}).items() if str(v).strip() == kis), kis)


def _kahan_se(form: dict, P: dict, there: list, x_se: float, y_se: float, y_tak: float, along: list) -> float:
    """Where the curve begins: at the axis, or as near to it as the curve is still on the graph (1/x has no place at nought)."""
    y, kis = str(P["graph"]["y"]["kya"]), P["graph"]["x"]["kis"]
    least = min(m[kis] for m in there)
    for share in (0.0, 0.1, 0.25, 0.4, 0.6, 0.8):
        x = x_se + share * (least - x_se)
        x = x if x else float(f"{0.002 * max(along):.3g}")
        ends = [kd._num(y, kd.chalao(form, dict(m, **{kis: x, _chalta(P): x, MARK: 0}))["ant"]) for m in there[:8]]
        if all(y_se - 0.02 * (y_tak - y_se) <= v <= y_tak * 1.02 for v in ends):
            break
    return float(f"{x:.4g}")


def _graph(form: dict, P: dict, names: int = 2, near: float = 0.042) -> dict:
    """The second step: the same world on its graph; the child marks what will come. ``names``: 2 the known points and the
    asked place say their numbers, 1 only the asked place, 0 none (their words would stand on each other)."""
    G, kis = P["graph"], P["graph"]["x"]["kis"]
    y = str(G["y"]["kya"])
    k = {"id": "graph", "maan": dict(G.get("maan") or {}), "theek": list(G.get("theek") or []),
         "haath": {"naam": MARK, "se": 0, "tak": 1, "shuru": 0, "par": "Graph", "taraf": "Y", "saath": kis, "cheez": "Nishaan", "pakad": [7.5, 0], "kinare": True},
         "lakshya": {"kami": f"{MARK} - ({y})", "chhoot": 1}, "kahe": G["kahe"], "khidki": {"graph": [17.5, 6, 61, 42]},
         "soch": [{q: s[q] for q in ("id", "jab", "badlo", "kahe") if q in s} for s in P["soch"] if s.get("kahan", "graph") == "graph"],
         "jeet": {q: re.sub(r"\{\s*" + MARK + r"\b", "{" + y, t) for q, t in G["jeet"].items()}, "madad": G["madad"]}      # what is told is what the world gave, not where the finger stood ("46 m" beside 45)
    unit = (lambda text: f"₹{text}" if G["y"]["ikai"] == "₹" else f"{text} {G['y']['ikai']}".strip())
    k["kam"] = G.get("kam") or _both(f"Too low: it is {unit('{' + y + '|~1}')}.", f"Kam: yeh {unit('{' + y + '|~1}')} hai.")
    k["zyada"] = G.get("zyada") or _both(f"Too high: it is {unit('{' + y + '|~1}')}.", f"Zyada: yeh {unit('{' + y + '|~1}')} hai.")
    there = _sthiti(form, k, LOOK)
    if not there:
        raise ParchiError("graph: theek: no situation keeps to it")
    ends, ups, along = [], [], []
    for m in there:
        env = kd.chalao(form, dict(m, **{MARK: 0}))["ant"]
        ends.append(kd._num(y, env))
        along.append(m[kis])
        for j in G.get("jaana") or []:
            along.append(kd._num(j["x"], kd._bare(form, m)))
            ups.append(kd._num(j["y"], kd._bare(form, m)))
    low, high = min(0.0, *ends, *ups), max(0.0, *ends, *ups)
    y_se, y_tak, y_by = _axis(low, high, upar=0.1)          # so that no point stands under the graph's own name
    x_se, _, by = _axis(min(along), max(along))
    known = max([0.0, *[kd._num(j["x"], kd._bare(form, m)) for m in there for j in G.get("jaana") or []]])
    x_tak = f"ceil(max({kis} * 1.1, {known:g}) / {by:g}) * {by:g}"      # what is asked stands near the right end, clear of the words over the upright axis
    span = y_tak - y_se
    if span <= 0 or max(along) <= x_se:
        raise ParchiError(f"graph: {y} is {ends[0]:g} in every situation: nothing to mark")
    k["haath"].update(se=y_se, tak=y_tak, kadam=soch_film.tak_kadam(0, span, 200))
    k["lakshya"]["chhoot"] = float(f"{near * span:.3g}")
    label = lambda a: a["naam"]["en"] + (f" ({a['ikai']})" if a["ikai"] else "")
    dot = lambda who, x, up, **more: {"naam": who, "card": "naap.bindu", "panel": "graph", "par": "Graph", "maan": {"maan": x, "uncha": up, "ank": 0, **more}}
    start, upto = _kahan_se(form, P, there, x_se, y_se, y_tak, along), kis
    behind = [str(j["x"]) for j in G.get("jaana") or [] if all(kd._num(j["x"], kd._bare(form, m)) > m[kis] for m in there)]
    if behind and len(behind) == len(G["jaana"]):  # what he knows lies beyond what is asked (a gas squeezed from 4 L to 2 L): the curve joins the two
        start, upto = kis, behind[0]
    k["rekhaen"] = {"aage": {"kis": _chalta(P), "se": start, "tak": f"({upto}) * 1.001", "naap": y, "n": 24}}
    xu = G["x"]["ikai"]
    k["cheezein"] = [
        {"naam": "Graph", "card": "naap.graph", "panel": "graph", "x": GRAPH["x"], "y": GRAPH["y"],
         "maan": {"x_se": x_se, "x_tak": x_tak, "x_kadam": by, "y_se": y_se, "y_tak": y_tak, "y_kadam": y_by,
                  "chaudai": GRAPH["chaudai"], "unchai": GRAPH["unchai"], "x_naam": label(G["x"]), "x_naam_kahan": 2, "y_naam": label(G["y"])}},
        {"naam": "Rekha", "card": "naap.raasta", "panel": "graph", "par": "Graph", **({"soch_mein": True} if k["soch"] else {}), "taar": {"ty": "aage"},
         "maan": {"se": start, "tak": f"{start} + ({upto} - {start}) * s", "dikhe": "chala", "rang": "cyan", "thos": 1}},
        *[dot(f"Jaana {i}", j["x"], j["y"], rang="gold", **({"naam": f"{{{j['x']}|~1}}: {{{j['y']}|~1}}"} if names == 2 and str(j["x"]).strip() not in ("0", "0.0") else {})) for i, j in enumerate(G.get("jaana") or [], 1)],
        {"naam": "Khadi", "card": "naap.khadi", "panel": "graph", "par": "Graph", "maan": {"maan": kis, "naam": (f"{{{kis}|~1}}" + (f" {xu}" if xu else "")) if names else ""}},
        dot("Asli", kis, y, rang="green", dikhe="pakka", bada=1.4, naam="{" + y + "|~1}"),
        dot("Nishaan", kis, MARK, rang="white", bada=1.6)]
    k["jaankari"] = _chips(form, k, {MARK, kis})
    return _bharo(k)


# ---- is it true? ------------------------------------------------------------------------------------------------------------
def gawaah_problems(form: dict, P: dict, points: dict | None = None) -> list:
    """The world against the numbers said outside it: it is run with the witness's numbers and must come to what was said; and the
    line it names does say it. ``points``: point id -> its lines."""
    out, base = [], {n: float(x["shuru"]) for n, x in form["maan"].items()}
    for i, g in enumerate(P["gawaah"], 1):
        lost = sorted(set(g.get("maan") or {}) - set(form["maan"]))
        if lost:
            out.append(f"gawaah {i}: maan {', '.join(lost)}: not a number of the world")
            continue
        try:
            maan = dict(base)
            for n, v in (g.get("maan") or {}).items():
                maan[n] = kd._num(v, dict(maan))
            got = kd._num(g["kya"], kd.chalao(form, maan)["ant"])
        except (kd.DuniyaError, vastu.VastuError) as e:
            out.append(f"gawaah {i}: {e}")
            continue
        want = float(g["kitna"])
        said = f"{g['kitna']:g}"
        places = len(said.partition(".")[2])
        if abs(got - want) > max(0.01 * abs(want), 0.5 * 10 ** -places if places else 0.02 * abs(want)) + 1e-9:
            out.append(f"gawaah {i}: {g['kahan']} says {said}, this world comes to {got:.5g}: its law or its numbers are wrong")
        where = re.fullmatch(r"\s*(\S+) line (\d+)\s*", str(g["kahan"]))
        if points is not None and where:
            lines = points.get(where.group(1)) or []
            n = int(where.group(2))
            if not 1 <= n <= len(lines):
                out.append(f"gawaah {i}: {g['kahan']!r} names no line of the script")
            elif not any(abs(abs(float(v)) - abs(want)) <= 1e-6 * max(1, abs(want)) for v, _ in soch.ank(lines[n - 1] + " ")):
                out.append(f"gawaah {i}: {g['kahan']} does not say {said}: \"{lines[n - 1][:80]}\"")
        elif points is not None and not where and not str(g["kahan"]).startswith(("model", "kitab")):
            out.append(f"gawaah {i}: kahan is \"<point> line <n>\", \"model: ...\" or \"kitab: ...\"")
    return out


def jaana_problems(form: dict, P: dict, k: dict) -> list:
    """What the child is told he already knows is what this world gives there."""
    out, kis = [], P["graph"]["x"]["kis"]
    odd = [n for n, v in (P["graph"].get("maan") or {}).items() if isinstance(v, str) and n != _chalta(P) and kis in kd.naam_of(v)]
    if odd:
        return [f"graph: maan: {', '.join(odd)} is worked out from {kis}: put that sum in hisaab, so that the curve can be drawn by changing {kis} alone"]
    for m in _sthiti(form, k, 5):
        env = kd._bare(form, m)
        for j in P["graph"].get("jaana") or []:
            at, said = kd._num(j["x"], env), kd._num(j["y"], env)
            got = kd._num(P["graph"]["y"]["kya"], kd.chalao(form, dict(m, **{kis: at, _chalta(P): at, MARK: 0}))["ant"])
            if abs(got - said) > 0.02 * max(abs(got), abs(said), 1e-6):
                out.append(f"graph: jaana: at {kis} = {at:g} it is said to be {said:.4g}, this world gives {got:.4g}")
    return sorted(set(out))[:3]


# ---- the whole game ---------------------------------------------------------------------------------------------------------
def _hand(form: dict, k: dict) -> None:
    """Where the hand stands before it is touched: the first of a few places that wins in no situation looked at."""
    there, best = _sthiti(form, k, 10), None
    for share in (0.06, 0.94, 0.5, 0.2, 0.8):
        lost = 0
        for m in there:
            a, b = kd.pahunch(k, m, form)
            lost += any(lo - 0.05 * (b - a) <= a + share * (b - a) <= hi + 0.05 * (b - a) for lo, hi in kd.hal(form, k, m)["jeet"])
        if best is None or lost < best[0]:
            best = (lost, share)
        if not lost:
            break
    k["haath"]["shuru"] = f"({k['haath']['se']}) + {best[1]} * (({k['haath']['tak']}) - ({k['haath']['se']}))"


def _parkho(form: dict, k: dict) -> tuple:
    """(what is wrong with this step as a game, its players' report)."""
    how = khel_chunav if "chunav" in k else kd
    try:
        if how is kd:
            _hand(form, k)
        _shabd_jagah(form, k)
        got = how.sthitiyan(form, k, TRY)
        played = how.khiladi(form, k, got["list"])
    except (kd.DuniyaError, vastu.VastuError, ZeroDivisionError, OverflowError) as e:
        return [str(e)], {}
    gone = [s["id"] for s in k.get("soch") or [] if not played["soch"].get(s["id"], {}).get("aaya")]
    if gone and len(gone) < len(k["soch"]):        # an idea that has no answer here is met in the other step
        k["soch"] = [s for s in k["soch"] if s["id"] not in gone]
        return _parkho(form, k)
    out = how.khiladi_problems(played)
    if out and got["roki"]:
        out.append("situations refused: " + "; ".join(f"{why} ({n})" for why, n in sorted(got["roki"].items(), key=lambda x: -x[1])[:3]))
    return out, dict(played, dekhe=got["dekhe"])


def banao(P: dict, points: dict | None = None) -> tuple:
    """(the game's whole form or None, what is wrong with the slip): every problem a sentence the writer can act on."""
    out: list = []
    if not isinstance(P, dict) or P.get("schema") != SCHEMA:
        return None, [f"schema is {SCHEMA!r}"]
    kd._shape(P, _PARCHI, "", out)
    if out:
        return None, out
    if not {"duniya", "chunav", "graph"} & set(P):
        return None, ["duniya, chunav or graph: at least one of the three"]
    lib = vastu.cards()
    for step in ("duniya", "chunav"):
        if step in P and P[step]["jagah"] not in jagahen():
            return None, [f"{step}: jagah is one of " + ", ".join(jagahen())]
        out += [f"{step}: {x['naam']}: no card {x['card']!r}" for x in (P.get(step) or {}).get("cheezein") or [] if x["card"] not in lib]
    form = {"schema": kd.SCHEMA, "id": re.sub(r"[^a-z0-9]+", "-", P["point"].lower()).strip("-"), "naam": P["naam"], "kisne": "BIE",
            "maan": {n: dict(x) for n, x in P["maan"].items()}, "hisaab": dict(P.get("hisaab") or {}), "halat": P["halat"], "chaal": P["chaal"], "had": P["had"], "kadam": []}
    for n in ("ruko", "theek"):
        if P.get(n):
            form[n] = P[n]
    if "duniya" in P:
        H = P["duniya"]["haath"]
        if not str(H.get("ikai") or "").strip() and all(x["card"].startswith("naap.") and x["card"] not in ("naap.gaadi", "naap.gola", "naap.dabba") for x in P["duniya"]["cheezein"]):
            out.append(f"duniya: he sets how many ({H['kya'].get('en')}) and nothing here is one of them: a count on a bare line can be 37.6. Write the chain that makes it, with ginti, or show the things themselves")
        form["maan"].setdefault(H["naam"], {"kya": H["kya"], "ikai": H["ikai"], "shuru": 0})
        form["maan"][H["naam"]] = {q: v for q, v in form["maan"][H["naam"]].items() if q != "badle"}
    if "graph" in P:
        if MARK in form["maan"]:
            out.append(f"maan: {MARK} is the child's mark; give your number another name")
        form["maan"][MARK] = {"kya": _both("your mark", "tumhara nishaan"), "ikai": P["graph"]["y"]["ikai"], "shuru": 0}
        kis = P["graph"]["x"]["kis"]
        if kis not in P["maan"]:
            out.append(f"graph: x: kis {kis!r} is not a number of the world; for a graph against time it is the number that says when to look (had)")
    if out:
        return None, out
    bare = dict(form, kadam=[{"id": "x", "haath": {"naam": next(iter(form["maan"])), "se": 0, "tak": 1, "shuru": 0, "par": "x", "taraf": "X"}, "lakshya": {"kami": 1, "chhoot": 1},
                              "kahe": P["naam"], "cheezein": [{"naam": "x", "card": "naap.rekha", "maan": {"se": 0}}], "kam": P["naam"], "zyada": P["naam"], "jeet": P["naam"], "madad": [P["naam"]]}])
    out = [x for x in kd.problems(bare) if not x.startswith("kadam x")]
    if out:
        return None, out
    hand = (P.get("duniya") or {}).get("haath", {}).get("naam")
    if "chunav" in P and hand in _reads(P) and hand not in (P["chunav"].get("maan") or {}):
        return None, [f"chunav: maan: say what {hand} is while he chooses (the hand is not on it there)"]
    if "graph" in P:
        if hand in _reads(P) and hand not in (P["graph"].get("maan") or {}) and not _tak(P, P["graph"]["y"]["kya"]) & {hand, *P["halat"]}:
            P["graph"] = dict(P["graph"], maan=dict(P["graph"].get("maan") or {}, **{hand: P["duniya"]["haath"]["se"]}))      # what is asked does not hang on the hand: it rests where it begins
        if hand in _reads(P) and hand not in (P["graph"].get("maan") or {}):
            return None, [f"graph: maan: say what {hand} is while the graph is asked (the hand is not on it there)"]
        own = (P["graph"].get("maan") or {}).get(kis)
        if isinstance(own, dict) and isinstance(own.get("badle"), list) and len(own["badle"]) != 3:
            return None, [f"graph: maan {kis}: badle is [from, to, step]"]
        if not isinstance(own, (dict, type(None))) or len(kd._values(dict(P["maan"][kis], **(own or {})))) < 2:
            return None, [f"graph: x: {kis} never changes from situation to situation; give it badle"]
    try:
        out = gawaah_problems(form, P, points)
    except (kd.DuniyaError, vastu.VastuError, ZeroDivisionError, OverflowError) as e:
        return None, [f"the world does not run: {e}"]
    report = {}
    tries = {"duniya": [(_scene, (near,)) for near in ((0.04, 0.03, 0.022) if "chhoot" not in (P.get("duniya") or {}) else (0.04,))],
             "chunav": [(_chunav, ())],
             "graph": [(_graph, x) for x in ((2, 0.042), (1, 0.042), (0, 0.042), (2, 0.03), (0, 0.03))]}
    for name in ("duniya", "chunav", "graph"):
        if name not in P:
            continue
        found = []
        for make, how in tries[name]:
            try:
                k = make(form, P, *how)
            except (ParchiError, kd.DuniyaError, vastu.VastuError, KeyError, StopIteration, ZeroDivisionError, OverflowError) as e:
                found = [f"{name}: {e}" if not str(e).startswith(name) else str(e)]
                break
            found = [x.replace(f"kadam {name}", name) for x in kd.problems(dict(form, kadam=[k]))]
            if found:
                break
            if name == "graph":
                found = jaana_problems(form, P, k)
                if found:
                    break
            why, report[name] = _parkho(form, k)
            found = [f"{name}: {x}" for x in why]
            if not found:
                form["kadam"].append(k)
                break
        out += found
    if out:
        return None, list(dict.fromkeys(out))
    form["parakh"] = report
    return {n: v for n, v in form.items() if n != "parakh"}, []


def _tak(P: dict, kya) -> set:
    """Every name a sum hangs on, down through the slip's own sums ("chahiye" is 4 * n: it hangs on n and not on the hand)."""
    seen, todo = set(), list(kd.naam_of(kya))
    while todo:
        n = todo.pop()
        if n not in seen:
            seen.add(n)
            todo += list(kd.naam_of((P.get("hisaab") or {})[n])) if n in (P.get("hisaab") or {}) else []
    return seen


def _reads(P: dict) -> set:
    """Every name the running world reads."""
    said = [*(P.get("hisaab") or {}).values(), *P["halat"].values(), P["had"], *[r["jab"] for r in P.get("ruko") or []]]
    for p in P["chaal"]:
        said += [*p["dar"].values(), *(p.get("phir") or {}).values(), p.get("tak", 0)]
    return set().union(*[kd.naam_of(x) for x in said]) if said else set()


def page(forms: list, out: Path, kicker: str = "") -> dict:
    """The playable page of games made from slips, with the same situations their check passed."""
    return kd.page(forms, out, n=TRY, kicker=kicker)
