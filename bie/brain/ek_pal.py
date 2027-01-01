"""Everything on the screen that belongs to one moving thing stands at one moment of its motion.

A clock at 1 s beside "speed = 3 m s⁻¹" of a ball that gains 1 m s⁻¹ in each second, a ball at the top of its way under "v = 3 m s⁻¹", a
marker at 1 beside a clock at 0.5 s: each number is somewhere right, and together they are false (2.3, 28 December 2026). The heading's
model says where a thing is, how fast and when; so when a line moves one of them (the clock, the upright line on the graph, the dot on
its road, its speed), the moment is worked out from that one, and the others go there on the same word.

A value the motion has twice (a ball at 4 m going up and coming down) gives the moment after the one before it, or none when nothing
was known: then the others are left as they are. On a line that asks, what nobody has said yet does not move: the ball does not run to the
answer while the learner thinks."""
from __future__ import annotations

import math
import re

from . import soch_film

SPEED = re.compile(r"(?i)\bspeed\b|\bchaal\b|^\|")


def _pieces(model: dict | None, whose: str, kya: str) -> list:
    try:
        return [(float(a), float(b), [float(c) for c in p]) for a, b, p in soch_film.motions(model, whose, kya)] if whose else []
    except (KeyError, TypeError, ValueError):
        return []


def par(model: dict | None, whose: str, kya: str, t: float) -> float | None:
    """Its place, velocity or acceleration at a moment; None when the motion does not go there."""
    if kya == "t":
        return t
    return next((sum(c * t ** k for k, c in enumerate(p)) for a, b, p in _pieces(model, whose, kya) if a - 1e-9 <= t <= b + 1e-9), None)


def kab(model: dict | None, whose: str, kya: str, value: float, pehle: float | None = None) -> float | None:
    """The moment it has this value: the only one, or the first not before ``pehle``; None when there is none, or nothing chooses."""
    if kya == "t":
        return value
    found: list = []
    for a, b, p in _pieces(model, whose, kya):
        at = lambda t: sum(c * t ** k for k, c in enumerate(p)) - value
        if not any(p[1:]):
            if abs(at(a)) < 1e-9 and pehle is not None and a <= pehle <= b:
                return pehle                             # it has it all the time
            continue                                     # it has it from then on: the moment is the one at which it came to it, in the piece before (a car that has stopped and stands: its 0 m/s was at no moment, and the clock beside it stood still, 2.4 a line 29)
        last, small = None, 1e-7 * max(1.0, abs(value))
        turn = [-p[1] / (2 * p[2])] if len(p) == 3 and p[2] else [(-2 * p[2] + s * math.sqrt(max(0.0, 4 * p[2] ** 2 - 12 * p[3] * p[1]))) / (6 * p[3]) for s in (1, -1)] if len(p) == 4 and p[3] else []
        found += [t for t in turn if a <= t <= b and abs(at(t)) <= small]      # it only touches it: the top of a throw lies between two looks (2.4h line 2: the clock stood still)
        for i in range(65):
            t = a + (b - a) * i / 64
            v = at(t)
            if abs(v) <= small:
                found.append(t)
            elif last and last[1] * v < 0 and abs(last[1]) > small:
                lo, hi = last[0], t
                for _ in range(50):
                    mid = (lo + hi) / 2
                    lo, hi = (mid, hi) if at(mid) * last[1] > 0 else (lo, mid)
                found.append((lo + hi) / 2)
            last = (t, v)
    found = sorted({round(t, 9) for t in found})
    if len(found) > 1:
        found = [t for t in found if pehle is not None and t >= pehle - 1e-9][:1]
    return found[0] if found else None


def se_kab(model: dict | None, whose: str, kya: str, a: float, b: float) -> float | None:
    """The moment a thing leaves ``a`` when it is told to go from there to ``b``: the first time it is at ``a`` and comes to ``b`` after
    ("A se B" of a ball that is on the roof's height twice)."""
    t = kab(model, whose, kya, a, -1e9)
    return t if t is not None and kab(model, whose, kya, b, t) is not None else None


def kya_padhta(world: dict, naam: str) -> tuple:
    """(what of its motion a thing on the screen reads: "t", "x", "v", "a" or "chaal"; the property that holds it), ("", "") when none."""
    x = world[naam]
    card, maan, on = x["card"]["id"], x["maan"], world.get(x["par"] or "")
    if card == "naap.ghadi":
        return "t", "pal"
    if card == "naap.raasta" and on and on["card"]["id"] in ("naap.graph", "naap.rekha"):      # the way gone is drawn up to that moment
        return "t", "tak"
    if on and on["card"]["id"] == "naap.graph":
        return ("t", "maan") if card == "naap.khadi" and re.match(r"\s*t\b", str(on["maan"].get("x_naam") or "")) else ("", "")
    if card in ("naap.bindu", "naap.gaadi") and on and on["card"]["id"] == "naap.rekha":
        name = str(on["maan"].get("naam") or "")
        return ("", "") if re.search(r"(?i)[Δā]|average|ausat|dx/dt|dv/dt", name) else (soch_film.kya_hai(name), "maan")
    if card == "naap.teer" and on and on["card"]["id"] == "naap.rekha" and re.search(rf"\({re.escape(str(maan.get('ikai') or '~'))}\)", str(on["maan"].get("naam") or "")):
        return "", ""                                    # a change of place on its own scale: from where to where is said by the form
    if card in ("naap.ank", "naap.teer", "naap.meter") and maan.get("ikai"):
        own = str(maan.get("naam") or "")
        kya = soch_film.kya_hai(f"q ({maan['ikai']})")
        if re.search(r"(?i)[Δā]|average|ausat|\?|[₀-₉]|neeche", own):      # v₀, v₂: its value at one moment, whatever the clock says now
            return "", ""
        return ("chaal", "maan") if kya == "v" and (SPEED.search(own) or maan.get("bina_sign") or card == "naap.meter") else (kya, "maan")      # a speedometer has no sign
    return "", ""


def _value(model, whose, kya, t):
    got = par(model, whose, "v" if kya == "chaal" else kya, t)
    return None if got is None else abs(got) if kya == "chaal" else got


def saath(world: dict, moments: list, owner: dict, model: dict | None, abhi: dict, change, ruko=lambda v: False, shuru: str = "") -> list:
    """The moments that take the other things of a moving thing along, on the word that moves the first of them. ``abhi``: the moment
    each moving thing was last known at (kept from line to line); ``change``: how the reading world is changed; ``ruko``: a value that
    may not be shown yet; ``shuru``: the line's first word."""
    out: list = []
    own = {(p["shabd"], p["cheez"]) for p in moments if p.get("tak")}
    tied = lambda c: {q[0] for link in world[c]["jod"].values() for q in link["refs"]} if c in world else set()      # a ball that is not seen now still says where its arrow stands
    here = {p["cheez"] for p in moments}
    for k, x in list(world.items()) if moments and shuru else []:      # what was only supposed ("agar a bhi zero ho jaata") does not stay for the next line
        kya, its = kya_padhta(world, k) if x["maan"].get("dikhe") and k not in here and x["card"]["id"] in ("naap.teer", "naap.meter", "naap.ank") else ("", "")
        t = abhi.get(owner.get(k) or "")
        now = _value(model, owner[k], kya, t) if kya and t is not None else None
        if now is not None and abs(now - float(x["maan"][its])) > 1e-9 and not ruko(now):
            out.append({"shabd": shuru, "cheez": k, "kriya": "aana-jaana", "tak": {its: round(now, 10)}, "kshan": round(t, 9)})
            change(k, {its: round(now, 10)})
    for i, p in enumerate(moments):                      # a clock that is to run to the moment to which its thing goes a word later waits for it: it stood at 5 s while the ball was still at its top (2.4 g line 46)
        c, prop = p["cheez"], "pal"
        if c not in world or p["kriya"] == "mitna" or kya_padhta(world, c)[0] != "t" or world[c]["card"]["id"] != "naap.ghadi" or prop not in (p.get("tak") or {}):
            continue
        for q in moments[i + 1:]:
            kya, its = kya_padhta(world, q["cheez"]) if q["cheez"] in world and q["kriya"] != "mitna" else ("", "")
            whose, own_ = p.get("kis") or owner.get(c) or owner.get(q["cheez"]) or "", (q.get("tak") or {}).get(its)
            if kya not in ("x", "v") or own_ is None or not whose or owner.get(q["cheez"]) != whose or q["shabd"] == p["shabd"]:
                continue
            t = kab(model, whose, kya, float(own_), abhi.get(whose))
            if t is not None and abhi.get(whose) is not None and t > abhi[whose] + 1e-9 and abs(t - float(p["tak"][prop])) < 1e-6:
                p["tak"] = {k: v for k, v in p["tak"].items() if k != prop}
                change(c, {prop: round(abhi[whose], 10)})
            break
    for p in [p for p in moments if p.get("andaz") and p["cheez"] in world and p["kriya"] != "mitna"]:      # "ramp ka beech": about there; what stands beside it says a number of the same thing, so it is taken at the nearest whole moment of its motion (2.3 d line 36: the ball in the middle under the speed that it has at the end)
        c, whose = p["cheez"], p.get("kis") or owner.get(p["cheez"]) or ""
        kya, prop = kya_padhta(world, c)
        v, on = (p.get("tak") or {}).get(prop), (world.get(world[c]["par"] or "") or {"maan": {}})["maan"]
        if kya != "x" or v is None or not whose or not any(k != c and x["maan"].get("dikhe") and owner.get(k) == whose and kya_padhta(world, k)[0] in ("v", "a", "chaal") for k, x in world.items()):
            continue
        t, wide = kab(model, whose, kya, float(v), -1e9), abs(float(on.get("tak") or 0) - float(on.get("se") or 0))
        whole = min((q for q in (round(t), round(2 * t) / 2) if par(model, whose, kya, q) is not None), key=lambda q: abs(par(model, whose, kya, q) - float(v)), default=None) if t is not None else None
        if whole is None or abs(par(model, whose, kya, whole) - float(v)) > 0.1 * wide:
            continue
        p.pop("andaz")
        p.update(tak=dict(p["tak"], **{prop: round(par(model, whose, kya, whole), 10)}), t=float(whole))
        change(c, {prop: p["tak"][prop]})
        if shuru and abhi.get(whose) is not None and whole < abhi[whose] - 1e-9 and not any(q["cheez"] == c and q is not p for q in moments):      # it was farther on already: it starts again, nothing runs backwards
            first = min(a for a, _, _ in _pieces(model, whose, "x"))
            moments.insert(0, {"shabd": shuru, "cheez": c, "kriya": "dikhna", "tak": {prop: round(par(model, whose, kya, first), 10)}, "t": first})
    for i, p in enumerate(moments):
        said = {q["cheez"] for q in moments[i:] if q.get("tak")}      # what has its own value on this word or a later one waits for it; what had it earlier goes along again with its thing or its clock
        pehle_ = {q["cheez"] for q in moments[:i] if q.get("tak")}
        c = p["cheez"]
        if c not in world or p["kriya"] == "mitna" or p.get("andaz"):      # "a little above the lower end" is no moment of its motion
            continue
        kya, prop = kya_padhta(world, c)
        whose = p.get("kis") or owner.get(c) or ""
        if not kya:
            continue
        if kya == "t" and not whose:                     # a stopwatch beside one thing that moves is that thing's
            others = {owner.get(k) for k, x in world.items() if k != c and x["maan"].get("dikhe") and owner.get(k) and kya_padhta(world, k)[0]}
            whose = others.pop() if len(others) == 1 else ""
        if not whose or not _pieces(model, whose, "x"):
            continue
        v = (p.get("tak") or {}).get(prop)
        if v is None and kya == "t":
            v = float(world[c]["maan"][prop])
        if v is None:                                    # it comes without a value of its own: at the moment that stands
            t = abhi.get(whose)
            now = None if t is None or not any(k != c and x["maan"].get("dikhe") and owner.get(k) == whose and kya_padhta(world, k)[0] for k, x in world.items()) else _value(model, whose, kya, t)
            if now is not None and abs(now - float(world[c]["maan"][prop])) > 1e-9 and not ruko(now) and (p["kriya"] == "dikhna" or p["kriya"] in ("chamakna", "bas dikhana", "roop badalna", "aana-jaana") and world[c]["card"]["id"] in ("naap.teer", "naap.meter")):
                p["tak"] = dict(p.get("tak") or {}, **{prop: round(now, 10)})
                change(c, {prop: round(now, 10)})
            continue
        t = p.get("t") if p.get("t") is not None else kab(model, whose, "v" if kya == "chaal" else kya, float(v), abhi.get(whose))
        if t is None and kab(model, whose, "v" if kya == "chaal" else kya, float(v), -1e9) is None:      # it never has this value: it is only supposed, and the thing is where it was
            continue
        was = abhi.get(whose)
        abhi[whose] = t
        if t is None:
            continue
        p["kshan"] = round(t, 9)                          # and the player takes it there along its motion: up over the top and down, not straight
        for k, x in world.items():
            other, its = kya_padhta(world, k) if k != c and (x["maan"].get("dikhe") or k in tied(c)) else ("", "")
            mine = owner.get(k) or (whose if other == "t" and x["card"]["id"] == "naap.ghadi" else "")
            if not other or mine != whose or (p["shabd"], k) in own or k in said and other != "t" or k in pehle_ and other != "t" and kya not in ("x", "t"):
                continue
            to = _value(model, whose, other, t)
            if to is None or abs(to - float(x["maan"][its])) <= 1e-9 or ruko(to):
                continue
            out.append({"shabd": p["shabd"], "cheez": k, "kriya": "aana-jaana", "tak": {its: round(to, 10)}, "kshan": round(t, 9)})
            old = _value(model, whose, other, was) if was is not None else None
            if old is not None:                          # should it come into sight on this word, it comes as it was and goes along ("ball gire, saath neeche ka teer": from nothing to 30 m/s, not 30 m/s from the start)
                out[-1]["pehle"] = {"tak": {its: round(old, 10)}, "kshan": round(was, 9)}
            change(k, {its: round(to, 10)})
    return out


def jhagda(world: dict, owner: dict, model: dict | None) -> list:
    """What stands on the screen of one moving thing and is of no one moment of its motion: [(a thing, what it reads, the other, what it
    reads)]. A ball in the middle of its way under the speed that it has at the end: each is somewhere right, and no check of "is it
    there" finds it. Code asks it of every line, as it leaves the screen."""
    out, by = [], {}
    for k, x in world.items():
        kya, prop = kya_padhta(world, k) if x["maan"].get("dikhe") and owner.get(k) and (not x["par"] or world[x["par"]]["maan"].get("dikhe")) else ("", "")
        if kya and x["card"]["id"] != "naap.raasta":
            by.setdefault(owner[k], []).append((k, kya, float(x["maan"][prop])))
    for whose, seen in by.items():
        if len({kya for _, kya, _ in seen}) < 2 or not _pieces(model, whose, "x"):
            continue
        small = lambda kya, v: 0.006 * max(1.0, abs(v)) if kya != "t" else 0.006
        lo, hi = min(a for a, _, _ in _pieces(model, whose, "x")), max(b for _, b, _ in _pieces(model, whose, "x"))
        times = {lo + (hi - lo) * i / 400 for i in range(401)} | {v for _, kya, v in seen if kya == "t"}
        for _, kya, v in seen:                           # every moment at which one of them is right
            at = lo - 1
            for _ in range(6):
                at = kab(model, whose, "v" if kya == "chaal" else kya, v, at + 1e-6) if kya != "t" else None
                if at is None:
                    break
                times.add(at)
        fits = lambda t, ulta=1: [q for q in seen if (now := _value(model, whose, q[1], t)) is not None and abs((now if q[1] in ("t", "chaal") else ulta * now) - q[2]) <= small(q[1], q[2])]
        if any(not any(q in fits(t) for t in times) for q in seen) or any(len(fits(t, -1)) == len(seen) for t in times):
            continue                                     # a value that its motion never has is only supposed ("agar a bhi zero hota"); and where the other way is called plus every sign is turned, and all agree
        best = max(times, key=lambda t: len(fits(t)))
        left = [q for q in seen if q not in fits(best)]
        if left:
            right = next(iter(fits(best)), seen[0])
            out += [(right[0], f"{right[1]} = {right[2]:.4g}", q[0], f"{q[1]} = {q[2]:.4g}") for q in left if q is not right]
    return out
