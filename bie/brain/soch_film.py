"""The film form of a measuring world (a graph, a scale, what stands on them), written by code from the soch (step 3 of the
order Navin locked on 27 December 2026; the faisla-patra of 4 December: the AI says which thing, what happens and on which
word; code works out where, how much and how).

Until now the AI wrote this form (``bie.karo/1``) by hand, and typed one fact many times: on 2.2d's line "Q₁Q₂ ka slope" the
chord, the bar, two points and a triangle were each given their own numbers, and the triangle's were wrong (3.2 to 7.04 m
where the motion gives 3.43 to 7.29). Nothing could catch it, because nothing said they are one thing.

Here they are one thing. A film's measuring things are listed once (the soch's ``cheezein``): each with its card, what it
stands on, and what it follows. ``duniya`` ties them: the curve to the heading's motion, every point, bar, triangle and
number to the one chord they belong to. A line then changes one number (``tak``: {"gap": 1}) and everything that follows it
moves. ``lines`` turns each moment of the soch into the film form's own words, keeping what stands from line to line.

What a thing may say: ``naam``, ``card``, ``par`` (what it stands on), ``gati`` (the model's thing whose motion a curve
draws), ``kiska`` (the chord it follows), ``kahan`` (a point's place on it: pehla, beech, doosra, or a number of its own),
and ``maan`` (only what is chosen, never what follows: an axis's range, the chord's middle and gap, a colour, a name).
No AI is asked. What this cannot do is said (``report``), never guessed.
"""
from __future__ import annotations

import json
import math
import re
from fractions import Fraction

from . import soch, vastu

CURVES = ("naap.vakra", "naap.jeeva")              # cards that carry a motion's constants a, b, c, d
NAME_ROOM = 3.4                                     # of 100 across: what a point's short name takes on each side of it
QUOTED = re.compile(r"“([^”]{1,40})”")


def tak_kadam(low: float, high: float, most: int = 10) -> float:
    """A step an axis is read in (1, 2 or 5 of a power of ten) that puts at most ``most`` marks between two values."""
    span = max(high - low, 1e-9)
    power = 10 ** math.floor(math.log10(span / most))
    return round(next(k * power for k in (1, 2, 5, 10, 20) if span / (k * power) <= most), 10)


def _n(value) -> str:
    return f"({float(value):.10g})"


def dhalaan(chord: str, poly: list) -> tuple:
    """(the slope between a chord's two ends, the height of its middle) as expressions of the chord's own middle and gap:
    no division, so it is right at gap 0 too, where the chord is the tangent."""
    a, b, c, d = (float(x) for x in (list(poly) + [0, 0, 0, 0])[:4])
    t, g = f"{{{chord}.beech}}", f"{{{chord}.gap}}"
    slope = f"{_n(b)} + {_n(2 * c)} * {t} + {_n(d)} * (3 * {t} * {t} + {g} * {g} / 4)"
    middle = f"{_n(a)} + {_n(b)} * {t} + {_n(c)} * ({t} * {t} + {g} * {g} / 4) + {_n(d)} * ({t} * {t} * {t} + 3 * {t} * {g} * {g} / 4)"
    return slope, middle


def height(x: str, poly: list) -> str:
    """The curve's height over an expression of x."""
    a, b, c, d = (float(v) for v in (list(poly) + [0, 0, 0, 0])[:4])
    return f"{_n(a)} + {x} * ({_n(b)} + {x} * ({_n(c)} + {x} * {_n(d)}))"


def motion(model: dict | None, thing: str, what: str = "x") -> list:
    """The polynomial of one thing's place (x), velocity (v) or acceleration (a), when the model gives it in one piece."""
    from .saancha import gati
    pieces = gati.tukde(model or {}, thing)
    if len(pieces) != 1 or len(pieces[0][2]) > 4:
        raise ValueError(f"{thing}: its motion is not one curve of the card's kind")
    poly = pieces[0][2]
    for _ in range({"x": 0, "v": 1, "a": 2}[what]):
        poly = gati._der(poly)
    return poly


def poly_of(graph: str, cheezein: list, model: dict | None) -> list:
    """The constants of the curve that is drawn on a graph."""
    curve = next(x for x in cheezein if x.get("par") == graph and x.get("card") == "naap.vakra")
    return motion(model, curve["gati"], curve.get("kya") or "x")


def gaps(cheezein: list, rows: list) -> list:
    """Every gap a chord of this film stands at: its first, and each a line sets."""
    first = [(x.get("maan") or {}).get("gap") for x in cheezein if x.get("card") == "naap.jeeva"]
    later = [(p.get("tak") or {}).get("gap") for r in rows for p in r.get("pal") or []]
    return sorted({float(g) for g in first + later if g is not None})


def duniya(cheezein: list, model: dict | None = None, rows: list = (), tasveer: str = "neela") -> dict:
    """The world of a film's measuring things, every number that follows another tied to it (``jod``), laid out by code.
    ``rows``: the soch's lines, for the range a scale must show."""
    out, poly, chords = [], {}, {}
    order = {c: k for k, c in enumerate(("naap.graph", "naap.rekha", "naap.vakra", "naap.jeeva"))}
    given = sorted(cheezein, key=lambda x: (bool(x.get("par")), order.get(x.get("card"), 9)))
    alone = [x for x in given if not x.get("par")]
    for one in given:
        thing = {"naam": one["naam"], "card": one["card"], "maan": dict(one.get("maan") or {})}
        maan, jod, par = thing["maan"], {}, one.get("par") or ""
        if par:
            thing["par"] = par
        elif one["card"] == "naap.graph":            # a second scale stands beside the graph: under it the subtitles would cover it
            thing.update(x=37 if len(alone) > 1 else 50, y=36)
        else:
            thing.update(x=83 if len(alone) > 1 else 50, y=62 if len(alone) > 1 else 50)
        if one["card"] == "naap.graph":
            maan.setdefault("chaudai", 54 if len(alone) > 1 else 64)
            maan.setdefault("unchai", 30)
            maan.setdefault("jaali", 1)
            for end in "xy":
                maan.setdefault(f"{end}_kadam", tak_kadam(maan[f"{end}_se"], maan[f"{end}_tak"]))
        if one["card"] == "naap.rekha":
            reads = next((x for x in cheezein if x.get("par") == one["naam"] and x.get("kahan") == "slope"), None)
            chord = next((x for x in cheezein if reads and x["naam"] == reads.get("kiska")), None)
            if chord and "se" not in maan:            # wide enough for every value its dot reads, with room for the names
                a, b, c, d = (float(v) for v in (list(poly_of(chord["par"], cheezein, model)) + [0, 0, 0, 0])[:4])
                t = float((chord.get("maan") or {}).get("beech"))
                said = [b + 2 * c * t + d * (3 * t * t + g * g / 4) for g in gaps(cheezein, rows)]
                room = (max(said) - min(said) or abs(said[0]) * 0.1 or 1) / 2
                step = tak_kadam(min(said) - room, max(said) + room, 4 if len(alone) > 1 else 8)
                maan.update(se=round(math.floor((min(said) - room) / step + 1e-6) * step, 10),
                            tak=round(math.ceil((max(said) + room) / step - 1e-6) * step, 10), kadam=step)
            maan.setdefault("chaudai", 26 if len(alone) > 1 else 64)
            if len(alone) > 1 and maan.get("naam"):   # a short scale has no room for a name and its unit in brackets
                maan["naam"] = re.sub(r"\s*\([^)]*\)", "", str(maan["naam"])).strip()
            maan.setdefault("kadam", tak_kadam(maan["se"], maan["tak"], 4 if len(alone) > 1 else 8))
        if one["card"] == "naap.vakra":
            poly[par] = poly_of(par, cheezein, model)
            low = next(float(x["maan"]["x_se"]) for x in out if x["naam"] == par)
            maan.setdefault("se", low)
            maan.setdefault("tak", next(float(x["maan"]["x_tak"]) for x in out if x["naam"] == par))
        if one["card"] in CURVES:
            maan.update({k: float(v) for k, v in zip("abcd", list(poly[par]) + [Fraction(0)] * 4)})
        if one["card"] == "naap.jeeva":
            chords[one["naam"]] = par
        follows = one.get("kiska") or next((c for c, p in chords.items() if p == par), "") or (next(iter(chords), "") if one["card"] == "naap.bindu" and one.get("kahan") == "slope" else "")
        curve = poly.get(chords.get(follows) or par)
        if one["card"] == "naap.bindu":
            place = str(one.get("kahan") or "")
            if place == "slope":                      # a dot on a number line that reads the chord's slope
                jod["maan"] = dhalaan(follows, curve)[0]
            elif place in ("pehla", "doosra", "beech"):
                x = f"{{{follows}.beech}}" + {"pehla": f" - {{{follows}.gap}} / 2", "doosra": f" + {{{follows}.gap}} / 2", "beech": ""}[place]
                jod["maan"], jod["uncha"] = x, height(f"({x})", curve)
            elif re.fullmatch(r"[-−]?\d+(?:\.\d+)?", place):
                maan["maan"] = float(place.replace("−", "-"))
                if curve:
                    maan["uncha"] = float(sum(Fraction(str(maan["maan"])) ** k * c for k, c in enumerate(curve)))
            maan.setdefault("ank", 1 if place == "slope" else 0)
        if one["card"] == "naap.patti" and follows:
            jod = {"shuru": f"{{{follows}.beech}} - {{{follows}.gap}} / 2", "lambai": f"{{{follows}.gap}}"}
            thing["dy"] = 25
            maan.setdefault("mota", 2)
        if one["card"] == "naap.tikona" and follows:  # the chord's own triangle; on a tangent, as wide as is asked
            slope, middle = dhalaan(follows, curve)
            half = f"max({{{follows}.gap}}, {_n(one.get('chauda') or 0)}) / 2"
            jod = {"x1": f"{{{follows}.beech}} - {half}", "x2": f"{{{follows}.beech}} + {half}",
                   "y1": f"{middle} - ({slope}) * {half}", "y2": f"{middle} + ({slope}) * {half}"}
        maan.setdefault("dikhe", 0)
        if jod:
            thing["jod"] = jod
        out.append(thing)
    return {"tasveer": tasveer, "cheezein": out}


def _shown(world: dict, naam: str) -> bool:
    return bool(naam in world and float(world[naam]["maan"].get("dikhe") or 0))


def _reads(world: dict, naam: str) -> float | None:
    """The slope a chord, its triangle or its dot writes now, or None when it writes none."""
    thing = world[naam]
    maan, card = thing["maan"], thing["card"]["id"]
    if not _shown(world, naam) or not float(maan.get("ank") or 0):
        return None
    if card == "naap.jeeva":
        a, b, c, d, t, g = (float(maan[k]) for k in ("a", "b", "c", "d", "beech", "gap"))
        return b + 2 * c * t + d * (3 * t * t + g * g / 4)
    if card == "naap.bindu":
        return float(maan["maan"])
    return None


def zoom(world: dict, naam: str, times: float, first: dict) -> list:
    """Going nearer on a graph: its own range closes round what is looked at, its steps and its numbers with it, and what
    is drawn on it keeps inside. 1 is the whole graph again. The curve does not change; the window does."""
    par = world[naam]["par"] or naam
    start, at = first[par], world[naam]["maan"]
    cx = float(at.get("beech", at.get("maan", (start["x_se"] + start["x_tak"]) / 2)))
    cy = float(at.get("uncha", (start["y_se"] + start["y_tak"]) / 2))
    out, new = [], {}
    for end, mid in (("x", cx), ("y", cy)):
        low, high = float(start[f"{end}_se"]), float(start[f"{end}_tak"])
        if times <= 1:
            new.update({f"{end}_se": low, f"{end}_tak": high, f"{end}_kadam": start[f"{end}_kadam"]})
            continue
        half = (high - low) / times / 2
        step = tak_kadam(mid - half, mid + half, 5)
        new.update({f"{end}_se": round(math.floor((mid - half) / step + 1e-6) * step, 10),
                    f"{end}_tak": round(math.ceil((mid + half) / step - 1e-6) * step, 10), f"{end}_kadam": step})
    out.append((par, new))
    for other, thing in world.items():
        if thing["par"] != par:
            continue
        if thing["card"]["id"] == "naap.vakra":
            out.append((other, {"se": max(new["x_se"], first[other]["se"]), "tak": min(new["x_tak"], first[other]["tak"])}))
        elif thing["card"]["id"] == "naap.jeeva":
            wide = (new["x_tak"] - new["x_se"]) * 0.36
            out.append((other, {"lamba": round(min(first[other]["lamba"], wide), 6)}))
            if times > 1 and _shown(world, other) and float(thing["maan"]["gap"]) > new["x_tak"] - new["x_se"]:
                out.append((other, {"dikhe": 0}))     # its two ends are outside the window: it would run off the graph
    return out


def lines(form: dict, spec: dict, rows: list, texts: list) -> tuple:
    """({"n": [entries of the film form]}, report): each moment of the soch in the film form's words, on what stands then.
    ``rows`` are the soch's lines of this world; a line of another world is left to whoever shows it."""
    world = vastu.things(spec)
    first = {k: dict(v["maan"]) for k, v in world.items()}
    out, report, held = {}, [], []
    names = {k: v["maan"].get("naam") for k, v in world.items()}
    for row in rows:
        n, entries = int(row["n"]), []
        text = texts[n - 1]
        for q in soch.numbers(text):
            held = [h for h in held if not soch._same(h, q)]
        for entry in row.get("maan") or []:
            for q in soch.numbers(f"{entry.get('likho') or ''} "):
                held = [h for h in held if not soch._same(h, q)] + ([q] if entry.get("screen") is False else [])

        def put(naam, maan, word):
            changed = {k: v for k, v in maan.items() if world[naam]["maan"].get(k) != v}
            if not changed:
                return
            vastu.change(world, naam, changed)
            last = next((e for e in entries if e.get("badlo") == naam and e.get("shabd") == word), None)
            if last:
                last["maan"].update(changed)
            else:
                entries.append({"badlo": naam, "maan": changed, "shabd": word})
        for one in row.get("pal") or []:
            naam, word, verb = one.get("cheez"), one.get("shabd"), one.get("kriya")
            tak = dict(one.get("tak") or {})
            if naam not in world:
                report.append(f"line {n}: {naam!r} is not a measuring thing of this world")
                continue
            times = tak.pop("zoom", None)
            for prop in list(tak):                     # a change of what follows is a change of what it follows
                link = world[naam]["jod"].get(prop)
                if link or prop not in world[naam]["maan"]:
                    chief = link["refs"][0][0] if link else next((r[0] for x in world[naam]["jod"].values() for r in x["refs"]), "")
                    if chief and prop in world[chief]["maan"]:
                        put(chief, {prop: tak.pop(prop)}, word)
                    else:
                        report.append(f"line {n}: {naam} has no {prop!r} to change")
                        tak.pop(prop)
            if times:
                for other, maan in zoom(world, naam, float(times), first):
                    put(other, maan, word)
            before = len(entries)
            if verb == "mitna":
                put(naam, {"dikhe": 0}, word)
            elif not _shown(world, naam):
                put(naam, dict(tak, dikhe=1), word)
            elif tak:
                put(naam, tak, word)
            if verb == "naapna" and "ank" in world[naam]["maan"]:
                put(naam, {"ank": 1}, word)
            if verb == "chamakna" or (len(entries) == before and not times and not one.get("tak") and verb != "mitna"):
                ends = [naam]
                if world[naam]["card"]["id"] == "naap.jeeva":      # a line is its two ends; a ring at its middle points at another point
                    a, b = vastu.spot(world, f"{naam}: pehla"), vastu.spot(world, f"{naam}: doosra")
                    ends = [f"{naam}: pehla", f"{naam}: doosra"] if math.hypot(a[0] - b[0], a[1] - b[1]) > 2 * NAME_ROOM else [naam]
                entries += [{"chamke": x, "shabd": word} for x in ends]
            for said in QUOTED.findall(str(one.get("dikhe") or "")):
                entries.append({"likho": said, "par": naam, "shabd": word})
        for naam, thing in world.items():              # two ends that have come together: their names would lie on each other
            ends = [k for k, x in world.items() if x["card"]["id"] == "naap.bindu" and "maan" in x["jod"] and
                    x["jod"]["maan"]["refs"][0][0] == naam and _shown(world, k) and names.get(k)]
            if thing["card"]["id"] != "naap.jeeva" or len(ends) < 2:
                continue
            on = world[thing["par"]]["maan"]
            wide = abs(float(thing["maan"]["gap"])) / (float(on["x_tak"]) - float(on["x_se"])) * float(on["chaudai"])
            for k in ends:
                if world[k]["maan"]["naam"]:
                    names[k] = world[k]["maan"]["naam"]
                apart = wide >= 2 * NAME_ROOM or (world[k]["jod"]["maan"]["e"].strip() == "r0")
                cause = next((e["shabd"] for e in entries if e.get("badlo") in (naam, thing["par"])), (row.get("pal") or [{}])[0].get("shabd"))
                put(k, {"naam": names[k] if apart else ""}, cause)
        for naam in world:                             # a number the learner will be asked for is not written yet
            now = _reads(world, naam)
            if now is not None and any(abs(now - float(v)) <= 0.5 * 10 ** -len(f"{float(v)}".partition(".")[2]) + 1e-9 for v, _ in held):
                for e in entries:
                    if e.get("badlo") == naam and "ank" in e.get("maan", {}):
                        e["maan"].pop("ank")
                vastu.change(world, naam, {"ank": 0})
                entries.insert(0, {"badlo": naam, "maan": {"ank": 0}, "shabd": row["pal"][0].get("shabd")})
        out[str(n)] = [e for e in entries if e.get("maan") != {}]
    return out, report


def banao(cheezein: list, rows: list, texts: list, model: dict | None = None, tasveer: str = "neela") -> dict:
    """The whole step for one measuring world: {"vastu": its things, "n": the film form's lines, "rok": what stops it}. The
    form is made here and then read back by an eye that knows nothing of how it was made (``naap_aankh``): a line that
    asks about the ball while the car's graph stands there is stopped, though every number on that graph is right
    (28 December 2026; Astra's Kaam 6 passed 42 such lines of 151)."""
    from . import naap_aankh
    spec = duniya(cheezein, model, rows, tasveer)
    got, rok = lines({}, spec, rows, texts)
    owner = {x["naam"]: x["gati"] for x in cheezein if x.get("gati") and x.get("card") != "naap.vakra"}
    unknown = sorted({x["gati"] for x in cheezein if x.get("gati")} - set((model or {}).get("gati") or {}))
    rok += [f"{g!r} is not a thing of the heading's motion model" for g in unknown]
    if model:
        rok += naap_aankh.jaanch(spec, got, rows, model, owner)
    return {"vastu": spec, "n": got, "rok": rok}


def by_hand(form: dict) -> int:
    """How many numbers somebody typed in a film form: the measure this module is for (2.2d's 18 lines had 53)."""
    return len(re.findall(r"(?<![\w.])[-−]?\d+(?:\.\d+)?", json.dumps(form, ensure_ascii=False)))
