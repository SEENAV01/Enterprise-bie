"""An eye of its own for a measuring world: what the drawn marks say, against what the line asked for.

Why (28 December 2026, Astra's Kaam 6): of 151 lines whose numbers on the screen were right, 42 showed the wrong thing. The
ball's line stood over the car's graph, and every check passed, because each compared the drawing with the model the drawing
had itself been made from. BIE had the same hole: ``chhaya_film.off_the_model`` asks whether a curve is a motion of *some*
thing of the heading, never whether it is the thing the line speaks of. So: first the right thing, then the right number.

``padho`` reads a world the way a learner does, from the marks alone (``vastu.draw``, which is tested to be what the player
draws): the scale from the numbers printed along it, a point's value from where the dot is, a slope from the line's own ends,
a meter from its needle and the numbers round its face. It never looks at the values the card was given (``maan``), only at
which card it is. ``kiska`` then says whose motion a curve is, from its shape. ``dikha`` answers one question of the soch
(``puch``) from those readings, in this order: is the thing asked for on the screen at all, is it shown at the asked moment,
is its number right, does it point the right way. ``jaanch`` does that after every line of a film.

What it does not see: the picture behind a world, a mark's colour, words that lie on each other (``vastu.crowded``), and what
is between two lines while a thing moves. A place nobody can tell the owner of is said to be nobody's, never guessed."""
from __future__ import annotations

import math
import re

from . import vastu
from .saancha import gati

DIGIT_MIDDLE = 0.35                # a digit's middle stands this much of its size over the line it is written on
NEAR = 0.006                       # of the scale's own length: closer than this is the same place to an eye
NUMBER = re.compile(r"(?<![\w.,])([-−]?\d+(?:\.\d+)?)(?![\w.]|,\d)")
KNOWN = ("naap.graph", "naap.rekha", "naap.vakra", "naap.jeeva", "naap.bindu", "naap.tikona", "naap.patti", "naap.leti",
         "naap.meter", "naap.teer", "naap.tukde")


def _num(text: str) -> float:
    return float(text.replace("−", "-"))


def _marks(world: dict, naam: str) -> list:
    """A thing's marks where they stand in the picture, in the world's unit."""
    thing = world[naam]
    x, y, size, on = vastu._chain(world, thing)
    out = []
    for g in vastu.draw(thing["card"], thing["maan"], on):
        at = list(g["at"])
        if g["kind"] == "rect":
            at = [x + at[0] * size, y + at[1] * size, at[2] * size, at[3] * size]
        elif g["kind"] == "circle":
            at = [x + at[0] * size, y + at[1] * size, at[2] * size]
        else:
            at = [v * size + (x, y)[i % 2] for i, v in enumerate(at)]
        out.append(dict(g, at=at, size=g.get("size", 0) * size))
    return out


def _scale(ticks: list) -> dict:
    """{"f": place to value, "lo", "hi", "long"} from the printed numbers [(place, number)], or {} when they are no even scale."""
    ticks = sorted(set(ticks))
    if len(ticks) < 2 or ticks[0][0] == ticks[-1][0]:
        return {}
    (p0, v0), (p1, v1) = ticks[0], ticks[-1]
    per = (v1 - v0) / (p1 - p0)
    if not per or any(abs(v0 + (p - p0) * per - v) > 0.02 * abs(v1 - v0) for p, v in ticks):
        return {}
    return {"f": lambda p: v0 + (p - p0) * per, "lo": min(v0, v1), "hi": max(v0, v1), "tol": abs(v1 - v0) * NEAR}


def scales(marks: list) -> dict:
    """The scales printed on a thing: {"x": ..., "y": ...}. Numbers in a level row are read along, numbers over each other up."""
    seen = [(g["at"][0], g["at"][1] - DIGIT_MIDDLE * g["size"], _num(g["text"]), g["anchor"]) for g in marks
            if g["kind"] == "text" and re.fullmatch(r"[-−]?\d+(?:\.\d+)?", g["text"])]
    out = {}
    for axis, near, along in (("x", 1, 0), ("y", 0, 1)):
        rows: dict = {}
        for s in seen:
            rows.setdefault((round(s[near], 3), s[3]), []).append((s[along], s[2]))
        best = max(rows.values(), key=len, default=[])
        got = _scale(best)
        if got:
            out[axis] = got
    return out


def said(marks: list) -> list:
    """Every number written on a thing, with the name before it: [("Δx", 7.84)]."""
    out = []
    for g in marks:
        if g["kind"] != "text":
            continue
        name = g["text"].split("=")[0].strip() if "=" in g["text"] else ""
        tail = g["text"].split("=")[-1]
        out += [(name, _num(m)) for m in NUMBER.findall(tail)]
    return out


def padho(world: dict) -> dict:
    """What stands on the screen now, read from the marks: {thing: {"card", "par", what it reads}}."""
    out, rule = {}, {}
    for naam, thing in world.items():
        if not float(thing["maan"].get("dikhe", 1) or 0):
            continue
        card, marks = thing["card"]["id"], _marks(world, naam)
        got = {"card": card, "par": thing["par"], "likha": said(marks)}
        if card in ("naap.graph", "naap.rekha"):
            rule[naam] = scales(marks)
            got["scale"] = {k: (v["lo"], v["hi"]) for k, v in rule[naam].items()}
            got["likha"] = []                                   # its numbers are its scale, not an answer
        on = rule.get(thing["par"]) or {}
        fx, fy = (on[k]["f"] if k in on else None for k in "xy")
        got["tol"] = [on[k]["tol"] if k in on else 0.0 for k in "xy"]
        lines, dots = [g["at"] for g in marks if g["kind"] == "line"], [g["at"] for g in marks if g["kind"] == "circle"]
        if card == "naap.vakra" and fx and fy:
            at = next((g["at"] for g in marks if g["kind"] == "curve"), [])
            got["points"] = [(fx(a), fy(b)) for a, b in zip(at[::2], at[1::2])]
        elif card == "naap.tukde" and fx and fy:
            got["points"] = [(fx(a), fy(b)) for l in lines for a, b in (l[:2], l[2:])]
        elif card == "naap.jeeva" and fx and fy and lines:
            x1, y1, x2, y2 = lines[0]
            got["dhalaan"] = (fy(y2) - fy(y1)) / (fx(x2) - fx(x1)) if x1 != x2 else math.inf
            got["sire"] = sorted((fx(d[0]), fy(d[1])) for d in dots)
        elif card == "naap.bindu" and fx and dots:
            got["bindu"] = (fx(dots[-1][0]), fy(dots[-1][1]) if fy else None)
        elif card == "naap.tikona" and fx and fy:
            at = next((g["at"] for g in marks if g["kind"] == "poly"), [])
            got["kone"] = [(fx(a), fy(b)) for a, b in zip(at[::2], at[1::2])]
        elif card == "naap.patti" and fx:
            at = next((g["at"] for g in marks if g["kind"] == "rect" and g["op"] > 0.5), None)      # the bar, not its glow
            if at:
                got["patti"] = (fx(at[0]), fx(at[0] + at[2]))
        elif card == "naap.leti" and fy and lines:
            got["leti"] = fy(lines[0][1])
        elif card == "naap.teer" and lines:
            got["teer"] = (lines[0][2] - lines[0][0], lines[0][1] - lines[0][3])
        elif card == "naap.meter":
            got["sui"] = _needle(marks)
        out[naam] = got
    return out


def _needle(marks: list) -> float | None:
    """A round meter's reading: the needle's turn, on the turns of the numbers printed round its face."""
    hub = next((g["at"] for g in marks if g["kind"] == "circle"), None)
    needle = next((g["at"] for g in marks if g["kind"] == "poly"), None)
    if not hub or not needle:
        return None
    turn = lambda x, y: (math.degrees(math.atan2(y - hub[1], x - hub[0])) - 90) % 360      # from straight down, the way it goes round
    face = [(turn(g["at"][0], g["at"][1] - DIGIT_MIDDLE * g["size"]), _num(g["text"])) for g in marks
            if g["kind"] == "text" and re.fullmatch(r"[-−]?\d+(?:\.\d+)?", g["text"])]
    dial = _scale([(round(a, 2), v) for a, v in face])
    tip = max(zip(needle[::2], needle[1::2]), key=lambda p: math.hypot(p[0] - hub[0], p[1] - hub[1]))
    return dial["f"](turn(*tip)) if dial else None


# ---- whose motion it is ----------------------------------------------------------------------------------------------
_HELD: dict = {}                   # a motion's pieces in plain numbers, by what the model says of it: read once, asked thousands of times


def _pieces(model: dict, cheez: str) -> list:
    """[(from, to, {"x": poly, "v": ..., "a": ...})] of one thing."""
    key = (cheez, repr((model.get("gati") or {}).get(cheez)))
    if key not in _HELD:
        if len(_HELD) > 500:
            _HELD.clear()
        out = []
        for p0, p1, poly, _ in gati.tukde(model, cheez):
            v = gati._der(poly)
            out.append((float(p0), float(p1), {k: [float(c) for c in p] for k, p in (("x", poly), ("v", v), ("a", gati._der(v)))}))
        _HELD[key] = out
    return _HELD[key]


def _poly(model: dict, cheez: str, kya: str, t: float) -> float | None:
    for p0, p1, poly in _pieces(model, cheez):
        if p0 - 1e-9 <= t <= p1 + 1e-9:
            return sum(c * t ** k for k, c in enumerate(poly[kya]))
    return None


def kiska(model: dict, one: dict) -> list:
    """Whose motion a drawn curve is: [("gaadi", "x")], every (thing, quantity) of the model it lies on; [] when it is none."""
    pts, tol = one.get("points") or [], max((one.get("tol") or [0, 0])[1], 1e-9)
    if not pts:
        return []
    out = []
    for cheez in model.get("gati") or {}:
        for kya in ("x", "v", "a"):
            have = [(_poly(model, cheez, kya, t), y) for t, y in pts]
            if sum(h is not None for h, _ in have) >= max(2, 0.6 * len(have)) and all(h is None or abs(h - y) <= tol for h, y in have):
                out.append((cheez, kya))
    return out


def _on(model: dict, cheez: str, kya: str, t: float, y: float, tx: float, ty: float) -> bool:
    """A point stands on this motion, as near as an eye tells on this graph (a steep curve runs far in one hair's width)."""
    have = [h for h in (_poly(model, cheez, kya, x) for x in (t - tx, t, t + tx)) if h is not None]
    return bool(have) and min(have) - 2 * ty <= y <= max(have) + 2 * ty


def _rekha_ka(world: dict, par: str) -> str | None:
    """What a number line measures, "x", "v" or "a", or "ausat_v" and "ausat_a" when it is of averages; None when it is no number line."""
    from . import soch_film
    line = world.get(par or "")
    name = str(line["maan"].get("naam") or "") if line else ""
    if not line or line["card"]["id"] != "naap.rekha" or re.search(r"(?i)dx/dt|dv/dt", name):
        return None
    if re.search(r"(?i)[Δā]|average|ausat", name):
        return {"x": "ausat_v", "v": "ausat_a"}.get((re.findall(r"Δ([xv])\s*/\s*Δt", name) or [""])[0]) or {"m s⁻¹": "ausat_v", "m s⁻²": "ausat_a"}.get((re.findall(r"\(([^)]*)\)", name) or [""])[-1])
    return soch_film.kya_hai(line["maan"].get("naam"))


def readings(world: dict, model: dict, kiski: dict | None = None) -> list:
    """What the screen tells of the model's things: [{"kis": {things}, "kya", "t", "kitna", "tol", "kahan"}]. ``kis`` is
    empty when nothing on the screen says whose it is. ``kiski`` names the owner of a thing that stands on no curve (a
    meter, an arrow, a dot on a number line): {thing's naam: the model's thing}."""
    seen, out, curves = padho(world), [], {}
    for naam, one in seen.items():
        if one.get("points"):
            curves.setdefault(one["par"], []).append((naam, one, kiska(model, one)))

    def add(kis, kya, t, kitna, tol, kahan):
        out.append({"kis": set(kis), "kya": kya, "t": t, "kitna": kitna, "tol": tol, "kahan": kahan,
                    "pas": 2 * (seen[kahan]["tol"][0] if kahan in seen else 0)})          # two moments nearer than this are one
    for par, all_ in curves.items():
        for naam, one, own in all_:
            for kya in {k for _, k in own}:
                add([c for c, k in own if k == kya], f"graph {kya}", None, None, 0, naam)
                for t, y in (one["points"][0], one["points"][-1]):      # where a line begins and where it ends are read off its axes
                    add([c for c, k in own if k == kya], kya, t, y, one["tol"][1], naam)
            if not own:
                add([], "graph", None, None, 0, naam)
    for naam, one in seen.items():
        mine = [kiski[naam]] if (kiski or {}).get(naam) else []
        tx, ty = one["tol"]

        def owners(points):
            """Whose curve these points lie on: {quantity: things}."""
            got: dict = {}
            for _, _, own in curves.get(one["par"], []):
                for cheez, kya in own:
                    if all(_on(model, cheez, kya, t, y, tx, ty) for t, y in points):
                        got.setdefault(kya, set()).add(cheez)
            return got or ({None: set(mine)} if mine else {None: set()})
        if "bindu" in one:
            t, y = one["bindu"]
            if y is None:                                       # a dot on a number line is at a place, or at a velocity: what that line measures
                add(mine, _rekha_ka(world, one["par"]), None, t, tx, naam)
            else:
                for kya, who in owners([(t, y)]).items():
                    add(who, kya, t, y, ty, naam)
        for (t1, y1), (t2, y2) in ([one["sire"]] if len(one.get("sire") or []) == 2 else
                                   [(one["kone"][0], one["kone"][-1])] if len(one.get("kone") or []) == 3 else []):
            slope = one.get("dhalaan", (y2 - y1) / (t2 - t1) if abs(t2 - t1) > 1e-9 else math.inf)
            slack = 3 * ty / max(abs(t2 - t1), 1e-9) if "kone" in one else abs(slope) * 0.004 + 1e-9
            for kya, who in owners([(t1, y1), (t2, y2)]).items():
                up = {"x": "v", "v": "a"}.get(kya)
                add(who, f"antar {kya}" if kya else None, (t1, t2), y2 - y1, 2 * ty, naam)
                add(who, up, (t1, t2), slope, slack, naam)
        if "patti" in one and _rekha_ka(world, one["par"]):      # a bar from +3 to 0 on a velocity's line has the two of them at its ends
            for end in one["patti"]:
                add(mine, _rekha_ka(world, one["par"]), None, end, tx, naam)
        if "leti" in one:
            add(mine, None, None, one["leti"], ty, naam)
        if one.get("sui") is not None:
            add(mine, "chaal", None, one["sui"], abs(one["sui"]) * NEAR + 1e-3, naam)
        if "teer" in one:
            add(mine, "disha", None, math.copysign(1, one["teer"][0]) if abs(one["teer"][0]) > abs(one["teer"][1])
                else math.copysign(1, one["teer"][1]), 0, naam)
        whose = mine or sorted({c for _, _, own in curves.get(one["par"], []) for c, _ in own})
        ends = one.get("sire") if len(one.get("sire") or []) == 2 else [one["kone"][0], one["kone"][-1]] if len(one.get("kone") or []) == 3 else []
        when = tuple(t for t, _ in ends) or (one["bindu"][0] if (one.get("bindu") or (0, None))[1] is not None else None)
        for name, v in one["likha"]:                            # what a thing writes is of its own moment
            add(whose, f"likha {name}".strip(), when if ends or when is not None else None, v, min(0.5 * 10 ** -len(f"{v:.10g}".partition(".")[2]), abs(v) * 0.01), naam)
    return out


# ---- the question ------------------------------------------------------------------------------------------------------
KEYS = ("x", "v", "a", "chaal", "ausat_v", "ausat_a", "ausat_chaal", "doori", "visthapan", "secant", "kab", "rukna", "ucchtam",
        "sapeksh_v", "pichhla_sira")


def _asked(ask: dict) -> tuple:
    """(what is asked, of which things, when: a moment, a span, or None)."""
    key = "kab" if "kab" in ask else next(k for k in KEYS if k in ask)
    who = ask[key] if isinstance(ask[key], list) else [ask[key]]
    t = ask.get("t")
    if key == "secant":
        return key, who, (float(gati.num(t)) - float(gati.num(ask["dt"])) / 2, float(gati.num(t)) + float(gati.num(ask["dt"])) / 2)
    return key, who, tuple(float(gati.num(x)) for x in t) if isinstance(t, list) else None if t is None else float(gati.num(t))


def dikha(model: dict, ask: dict, seen: list, likhna: bool = True) -> str:
    """"" when the screen (``readings``) shows what was asked, or what is wrong, in plain words. ``likhna``: False when the
    number is held back on purpose (the learner is to find it): then only the thing and the held number are looked at."""
    key, who, t = _asked(ask)
    want = gati.nikalo(model, ask)
    want = None if want is None else float(want)
    known = {c for r in seen for c in r["kis"]}
    theirs = [r for r in seen if r["kis"] & set(who)]
    if not theirs and known:
        return f"galat cheez: {', '.join(who)} pucha hai, par screen par {', '.join(sorted(known))} hai"
    if known <= set(who):                                # nothing on the screen is anybody else's: a mark that names no owner is of the one thing there
        theirs = theirs + [r for r in seen if not r["kis"]]
    same = lambda r, v: abs(r["kitna"] - v) <= r["tol"] + abs(v) * 1e-6
    moment = lambda r: r["t"] is None or t is None or _together(r["t"], t, r["pas"])
    clock = key in ("kab", "rukna")                      # "Δt = 2 s" answers a question of time, never one of place or speed
    written = [r for r in theirs if str(r["kya"] or "").startswith("likha") and want is not None
               and bool(re.match(r"likha Δ?t\b", r["kya"])) in ((True, False) if clock else (False,))
               and (not r["kya"].startswith("likha Δ") or clock or key in ("visthapan", "doori")) and moment(r)]
    if not likhna:
        early = next((r for r in written if want and same(r, want)), None)
        return f"jawab pehle dikh gaya: {early['kahan']} par {want:.6g} likha hai" if early else ""
    if want is None:
        return ""
    kinds = {"x": ("x",), "v": ("v",), "a": ("a",), "chaal": ("chaal", "v"), "secant": ("v", "ausat_v"), "ausat_v": ("v", "ausat_v"), "ausat_a": ("a", "ausat_a"),
             "visthapan": ("antar x",)}.get(key, ())
    there = [r for r in theirs if r["kya"] in kinds and r["kitna"] is not None]
    steady = kinds and isinstance(t, float) and kinds[0] in ("v", "a") and any(p0 - 1e-9 <= t <= p1 + 1e-9 and not any(poly[kinds[0]][1:]) for w in who for p0, p1, poly in _pieces(model, w))
    now = [r for r in there if moment(r) or steady and same(r, want)]      # it is that all the time: any moment of it shows it
    if key in ("doori", "visthapan") and isinstance(t, tuple) and any(abs(_poly(model, w, "x", t[0]) or 0) < 1e-9 for w in who):      # from the zero of its line, how far it came is where it stands
        now += [dict(r) for r in theirs if r["kya"] == "x" and r["kitna"] is not None and r["t"] is None and same(r, want)]
    if key == "chaal":
        now = [dict(r, kitna=abs(r["kitna"])) for r in now]
    if clock and any(isinstance(r["t"], float) and abs(r["t"] - want) <= max(r["pas"], 1e-6) and r["kitna"] is not None for r in theirs):      # a dot on its curve at that very moment, over the axis's own number
        return ""
    if any(same(r, want) for r in now) or any(same(r, want) for r in written):
        arrow = next((r for r in theirs if r["kya"] == "disha"), None)
        if arrow and key in ("v", "ausat_v", "ausat_a", "visthapan", "secant") and want and arrow["kitna"] != math.copysign(1, want):
            return f"ulti disha: {arrow['kahan']} ka teer {'peeche' if arrow['kitna'] < 0 else 'aage'} hai, maan {want:.6g} hai"
        return ""
    if any(same(r, -want) for r in now) and want:
        return f"ulta nishaan: {want:.6g} chahiye, {now[0]['kahan']} par {-want:.6g} dikhta hai"
    if now:
        near = min(now, key=lambda r: abs(r["kitna"] - want))
        return f"ank alag: {want:.6g} chahiye, {near['kahan']} par {near['kitna']:.6g} dikhta hai"
    if there:
        return f"doosra pal: {t} par pucha hai, {there[0]['kahan']} {_when(there[0]['t'])} par khada hai"
    return f"nahi dikha: {', '.join(who)} ka {key} ({want:.6g}) screen par kahin padha nahi jaata"


def _when(t) -> str:
    return " se ".join(f"{x:.4g}" for x in t) if isinstance(t, tuple) else f"{t:.4g}"


def _together(have, want, near: float) -> bool:
    """The same moment (or the same span) to an eye on that scale; a span as thin as nothing is its own middle moment."""
    near = max(near, 1e-6)
    if isinstance(have, tuple) and not isinstance(want, tuple):
        return abs(have[1] - have[0]) <= near and abs(sum(have) / 2 - want) <= near
    if isinstance(want, tuple) and not isinstance(have, tuple):
        return False
    return abs(have - want) <= near if not isinstance(have, tuple) else all(abs(a - b) <= near for a, b in zip(have, want))


def khade(world: dict) -> list:
    """Every value a thing on the screen stands at or spans, with the unit its scale is written in: [(value, unit, thing)]. A
    scale's own numbers are not among them: 3 is printed on the axis whether or not anything stands there."""
    out, unit = [], {}
    for naam, one in padho(world).items():
        if one["card"] in ("naap.graph", "naap.rekha"):
            maan = world[naam]["maan"]
            names = (maan.get("x_naam"), maan.get("y_naam")) if one["card"] == "naap.graph" else (maan.get("naam"), "")
            unit[naam] = [(re.findall(r"\(([^)]*)\)", str(n or "")) or [""])[-1] for n in names]
            continue
        x, y = unit.get(one["par"]) or ("", "")
        pts = [one["bindu"]] if "bindu" in one else (one.get("sire") or []) + (one.get("kone") or []) + (one.get("points") or [] if one["card"] == "naap.tukde" else [])
        out += [(p[0], x, naam) for p in pts] + [(p[1], y, naam) for p in pts if p[1] is not None]
        ends = [q[0] for q in (one.get("sire") or [])]
        out += [(ends[1] - ends[0], x, naam)] if len(ends) == 2 else []
        if "patti" in one:
            a, b = one["patti"]
            out += [(a, x, naam), (b, x, naam), (b - a, x, naam)]
        if one["card"] in ("naap.khadi", "naap.gaadi", "naap.nishan"):
            out.append((float(world[naam]["maan"]["maan"]), x, naam))
        out += [(v, "", naam) for _, v in one["likha"]]
    return out


def bola_khada(world: dict, line: str, scales_too: bool = False, before: list = ()) -> list:
    """The quantities the voice says that a thing on this world's scales could stand at and none does ("3 s se 5 s" said over a
    bar from 3.5 to 4.5). ``scales_too``: the line speaks of the axes themselves, so their own numbers count."""
    from . import soch
    stand, near, units = khade(world) + list(before), {}, set()
    for naam, one in padho(world).items():
        for axis, (lo, hi) in (one.get("scale") or {}).items():
            maan = world[naam]["maan"]
            u = (re.findall(r"\(([^)]*)\)", str(maan.get(f"{axis}_naam") or maan.get("naam") or "")) or [""])[-1]
            if u:
                units.add(u)
                near[u] = max(near.get(u, 0.0), (hi - lo) * NEAR * 2)
                if scales_too:
                    stand += [(lo, u, naam), (hi, u, naam)] + [(float(maan.get(k) or 0), u, naam) for k in (f"{axis}_kadam", "kadam") if maan.get(k)]
    out = []
    for value, u in soch.numbers(line + " "):
        if u in units and not any((w == u or not w) and abs(abs(float(value)) - abs(v)) <= max(near.get(u, 0), 1e-9) for v, w, _ in stand):
            out.append(f"{float(value):g} {u}")
    return list(dict.fromkeys(out))


EK = re.compile(r"\s*([^=:|]{1,12}?)\s*=\s*([-−]?\d+(?:\.\d+)?)\s*([^\d\s=]\S{0,7})?\s*")


def ek_naam(world: dict, line: str) -> list:
    """One name written with two values at once: "Δt = 1 s" on a triangle over "Δt = 0.01 s" under a bar. Each number is right
    for its own thing, and a learner reads one name with two answers (Navin, 28 December 2026, 2.2d line 12: "do delta t ek ka
    maan 1 sec aur neeche 0.01 sec"). Two things may carry one name with two values only on a line whose voice says both ("minus 3" is said as 3)."""
    from . import soch
    seen: dict = {}
    for naam, thing in world.items():
        if float(thing["maan"].get("dikhe", 1) or 0) and thing["card"]["id"] != "naap.talika":
            for g in _marks(world, naam):
                got = EK.fullmatch(g.get("text", "")) if g["kind"] == "text" and float(g.get("op", 1)) > 0 else None
                if got:
                    seen.setdefault(got[1], {}).setdefault(_num(got[2]), []).append((naam, f"{got[2]} {got[3] or ''}".strip()))
    spoken, out = [float(v) for v, _ in soch.ank(line + " ")], []
    for name, values in seen.items():
        if len(values) > 1 and len({k for v in values.values() for k, _ in v}) > 1 and not all(any(abs(abs(v) - abs(q)) < 1e-9 for q in spoken) for v in values):
            out.append(f"{name} has two values at once: " + ", ".join(f"{w} on {k}" for v in values.values() for k, w in v[:1]))
    return out


def alag_chaudai(world: dict, spoken: set = frozenset()) -> list:
    """A bar that says how wide an interval is, on a graph whose chord spans another one, on a line that does not speak of the bar."""
    seen, out = padho(world), []
    for naam, one in seen.items():
        if "patti" not in one or naam in spoken or (seen.get(one["par"]) or {}).get("card") != "naap.graph":
            continue
        wide = [abs(o["sire"][1][0] - o["sire"][0][0]) for o in seen.values() if o["card"] == "naap.jeeva" and o["par"] == one["par"] and len(o.get("sire") or []) == 2]
        long, near = abs(one["patti"][1] - one["patti"][0]), 2 * one["tol"][0]
        if wide and not any(abs(w - long) <= max(near, 0.02 * w) for w in wide):
            out.append(f"{naam} spans {long:.3g} while the chord over it spans {', '.join(f'{w:.3g}' for w in wide)}")
    return out


def jaanch(spec: dict, changes: dict, rows: list, model: dict, kiski: dict | None = None) -> list:
    """A film's measuring world walked through line by line (a row's own ``kiski`` goes before the world's): what each line asked for (the soch's ``maan`` with ``puch``)
    against what stands on the screen as the line is said, one word's changes after another. ``changes``: the film form's lines, {"4": [{"badlo", "maan"}]}."""
    world, out = vastu.things(spec), []
    for row in rows:
        n, stages, whose = int(row["n"]), [], row.get("kiski") or kiski
        asks = [m for m in row.get("maan") or [] if isinstance(m.get("puch"), dict)]
        mine = [e for e in changes.get(str(n)) or [] if e.get("badlo") and e.get("maan")]
        for i, e in enumerate(mine):
            vastu.change(world, e["badlo"], e["maan"])
            if asks and i + 1 < len(mine) and mine[i + 1].get("shabd") != e.get("shabd"):
                stages.append(readings(world, model, whose))      # "1 s par plus 2, aur 2 s par plus 1": the first was there while it was said
        if not asks:
            continue
        notes = []                                       # what is written beside a thing on this line: "a = −1 m s⁻²" by the arrow
        for e in changes.get(str(n)) or []:
            par = str(e.get("par") or "").split(":")[0]
            if e.get("likho") and par in world and float(world[par]["maan"].get("dikhe", 1) or 0):
                notes += [{"kis": {whose[par]} if (whose or {}).get(par) else set(), "kya": f"likha {k}".strip(), "t": None, "kitna": v, "tol": abs(v) * 0.005, "kahan": par, "pas": 0}
                          for k, v in said([{"kind": "text", "text": e["likho"]}])]
        stages = [s + notes for s in stages + [readings(world, model, whose)]]
        for m in asks:
            whys = [dikha(model, m["puch"], seen, m.get("screen") is not False) for seen in stages]
            why = next((w for w in whys if w), "") if m.get("screen") is False else "" if "" in whys else whys[-1]
            if why:
                out.append(f"line {n}: {why}")
    return out
