"""Draw the graph, and the thing goes as you drew it: a game made by code from a heading's own motion (``bie.rekha-khel/1``, 31 December 2026).

A graph of a motion is asked for in books and films as an answer: which of these four is right. What a child has in his head stays there,
and a wrong graph is only "wrong". Here the graph is what drives. The child has seen a thing go; he draws with his finger how its velocity
was; beside the real one a second one starts, on the same clock, and goes as his line says. If he drew the road and not the velocity, it
runs away from him, and he sees where. (The idea that the hand draws the graph and the world follows is Astra's nineteenth task's; there
the world was gone as soon as the graph was opened, and it was done for one world by hand.)

One colour ties the two. The time is cut where the motion changes its way (steady, faster, slower, standing, back), and each stretch has one
colour: the road gone in it and the area under the graph in it are the same colour, and for a velocity graph they are the same number of
metres. So "the area is the displacement" is seen before it is said, and a mistake is told by its colour: here your line stayed up, there
your thing went farther.

Nothing is written by hand or by an AI: ``banao`` takes the heading's motion model (``saancha/gati``), chooses the things whose graph can be
drawn with a finger, puts the easy one first, and makes after them one ask the other way round: a graph is given and he says where the thing
will be. What code proves before a child sees it (``problems``): the true line lies on the points a finger can reach; a line drawn without
looking (left at zero, level at any height, straight up) never wins; in the other ask no wrong idea (the last velocity for the whole time,
the first one for the whole time, all the way gone and not where it is) comes within what is allowed of the right place.

It knows motions, not one heading: any model of ``gati`` gives its game or says why it has none."""
from __future__ import annotations

import json
import re
from fractions import Fraction as F
from pathlib import Path

from . import aksar
from .saancha import gati

KHEL = Path(__file__).resolve().parent / "khel"
SCHEMA = "bie.rekha-khel/1"
KHAANE = [F(1, 10), F(1, 5), F(1, 2), F(1), F(2), F(5, 2), F(5), F(10), F(20), F(25), F(50), F(100), F(250), F(500)]     # steps an axis is read in
GAANTH = (4, 9)                      # so many places of time a finger sets, at the least and at the most
RANG = ("#2f8fe0", "#ef8a1d", "#2fa45a", "#d3559c", "#7a6be0")       # one colour for each stretch, on the road and under the graph
CHHOOT = F(6, 100)                   # of the whole way shown: how near the place he says must be
PHIR = 4                             # so many more graphs of the other ask are kept for whoever was wrong
SEEDHE = 4                           # of so many straight pieces a position graph may be, at the most
PAAS = F(4, 100)                     # of the way shown: how near a straight piece must lie to the true motion to stand for it on a position graph
KITNE = 2                            # graphs drawn in one heading's game; a third is asked for only by another heading
MANCH = {"imarat": "oopar", "sadak": "sadak", "rail2": "sadak", "pul": "sadak"}      # which way the line of x lies on the screen, by the model's own place
RAMP = re.compile(r"(?i)\bramp(?:_\w+)?\b|\bdhalaan\b|\bslope\b")
OOPAR = re.compile(r"(?i)\bupar\s+phenk|\bgirt[ie]\b|\bchhat\b|\bimarat\b|\bfree fall\b")
GOL = re.compile(r"(?i)\bgend\b|\bball\b|\bpatthar\b|\bstone\b")
INSAAN = re.compile(r"(?i)\bpaidal\b|\baadmi\b|\bkisaan\b")
GAADI = (("truck", re.compile(r"(?i)\btruck\b")), ("tractor", re.compile(r"(?i)\btractor\b")), ("tempo", re.compile(r"(?i)\btempo\b|\bauto\b")),
         ("van", re.compile(r"(?i)\bgaadi\b|\bcar\b|\bvan\b|\bbus\b|\bjeep\b|\bdriver\b")))

DUJA = {"van": "tempo", "tempo": "van", "truck": "van", "tractor": "truck"}      # what goes by the child's line beside the true one, so that the two are never mixed up


class RekhaError(ValueError):
    """No fair game can be made of this motion, and why."""


def _x(poly: list, t) -> F:
    return gati._val(poly, F(t))


def hisse(model: dict, cheez: str) -> list:
    """The stretches of a motion: [(from, to, kind)], cut where it changes its way. Kinds: "ruka", "aage", "peeche" (steady), "tez", "dheema"."""
    out = []
    for t0, t1, poly, jump in gati.tukde(model, cheez):
        if jump:
            raise RekhaError("its velocity jumps from one value to another: a finger's line cannot")
        if any(c for c in poly[3:]):
            raise RekhaError("its velocity is no straight line between two moments")
        v = gati._der(poly)
        v = v + [F(0)] * (2 - len(v))
        cuts = [t0, t1]
        if v[1] and t0 < -v[0] / v[1] < t1:                      # it turns round on the way: up, then down
            cuts.insert(1, -v[0] / v[1])
        for a, b in zip(cuts, cuts[1:]):
            m = v[0] + v[1] * (a + b) / 2
            kind = ("aage" if m > 0 else "peeche" if m < 0 else "ruka") if not v[1] else ("tez" if m * v[1] > 0 else "dheema")
            if out and out[-1][2] == kind and out[-1][3] == (v[1], (m > 0) - (m < 0)):
                out[-1] = (out[-1][0], b, kind, out[-1][3])
            else:
                out.append((a, b, kind, (v[1], (m > 0) - (m < 0))))
    return out


def rang(model: dict, cheez: str) -> list:
    """A motion's stretches in the colours in which the game draws them: [[from, to, colour]], for the film too (one colour is one stretch of time, on the road and on the graph). Two at the least and no more than there are colours;
    else [], and the thing keeps its own one colour (a curve given by its points has no stretches)."""
    try:
        parts = [(a, b, k) for a, b, k, _ in hisse(model, cheez)]
    except RekhaError:                                               # a velocity that jumps cannot be drawn with a finger, and can be coloured
        parts = []
        for a, b, poly, _ in gati.tukde(model, cheez):
            v = gati._der(poly)
            kind = "ruka" if not any(v) else str([float(x) for x in v]) if len(v) < 3 else "tedha"
            if parts and parts[-1][2] == kind != "tedha":
                parts[-1] = (parts[-1][0], b, kind)
            else:
                parts.append((a, b, kind))
        if any(k == "tedha" for _, _, k in parts):
            return []
    if len(parts) > len(RANG):                                       # a walk to the shop and back: its few steps of starting and stopping are no stretches of their own
        try:
            first = gati.tukde(model, cheez)[0][0]
            parts = [(first + a, first + b, k) for a, b, k in dhaancha_x(model, cheez)["hisse"]]
        except RekhaError:
            return []
    return [[round(float(a), 4), round(float(b), 4), RANG[i]] for i, (a, b, _) in enumerate(parts)] if 2 <= len(parts) <= len(RANG) else []


def _har(poly_of, points) -> list:
    return [poly_of(t) for t in points]


def _kadam(values: list, most: int) -> F | None:
    """The largest step of ``KHAANE`` that every value stands on, when the axis then has no more than ``most`` of them."""
    span = max(values) - min(values)
    for s in reversed(KHAANE):
        if all((v / s).denominator == 1 for v in values) and span / s >= 2:
            return s if span / s <= most else None
    return None


def dhaancha(model: dict, cheez: str) -> dict:
    """What a finger needs to draw this thing's velocity: {"t": its places of time, "v": the true values there, "kadam": the step up and down,
    "hisse", "x0", "T"}. RekhaError when it cannot be drawn with a finger."""
    parts = hisse(model, cheez)
    t0, t1 = parts[0][0], parts[-1][1]
    ends = {p[0] - t0 for p in parts} | {parts[-1][0] - t0}
    v_at = lambda t: next(gati._val(gati._der(p), t0 + t) for a, b, p, _ in gati.tukde(model, cheez) if a - t0 <= t <= b - t0)
    for s in reversed(KHAANE):                                    # the longest step of time all changes stand on
        if any((e / s).denominator != 1 for e in ends):
            continue
        T = t1 - t0
        last = parts[-1]
        if (T / s).denominator != 1:                              # a steady end may be cut a little short: nothing happens in it
            if last[3][0] or (T // s) * s <= last[0] - t0:
                continue
            T = (T // s) * s
        n = int(T / s) + 1
        if n > GAANTH[1]:
            return _nahi(cheez, f"{n} places of time: too many for one line of a finger")
        if n < GAANTH[0]:
            continue
        t = [s * i for i in range(n)]
        v = _har(v_at, t)
        step = _kadam([F(0), *v], 12)
        if step is None:
            continue
        return {"t": t, "v": v, "kadam": step, "T": T, "x0": _x(next(p for a, b, p, _ in gati.tukde(model, cheez)), t0),
                "hisse": [(a - t0, min(b - t0, T), kind) for a, b, kind, _ in parts if a - t0 < T]}
    return _nahi(cheez, "its changes stand on no common step of time")


def dhaancha_x(model: dict, cheez: str) -> dict:
    """The same for the graph of its place: {"t", "v": its places, "kadam", "T", "x0", "hisse", "kya": "x"}. Only a motion that is, to the eye, straight
    pieces of steady going and standing (a walk to the shop and back; its few steps of starting and stopping do not show)."""
    parts = gati.tukde(model, cheez)
    t0, t1 = parts[0][0], parts[-1][1]
    x_at = lambda t: next(_x(p, t0 + t) for a, b, p, _ in parts if a - t0 <= t <= b - t0)
    fine = [x_at((t1 - t0) * i / 120) for i in range(121)]
    span = max(fine) - min(fine)
    if not span:
        _nahi(cheez, "it stands still")
    for s in reversed([q * m for m in (1, 60, 600) for q in KHAANE] + [F(120), F(180), F(300)]):
        for T in dict.fromkeys(((t1 - t0), ((t1 - t0) // s) * s)):
            if (T / s).denominator != 1 or not GAANTH[0] <= T / s + 1 <= GAANTH[1] or t1 - t0 - T > (t1 - t0) / 20:
                continue
            t = [s * i for i in range(int(T / s) + 1)]
            for step in reversed(KHAANE):
                if not 3 <= span / step <= 10:
                    continue
                v = [F(round(x_at(q) / step)) * step for q in t]
                line = lambda q: next(u + (w - u) * (q - a) / (b - a) for a, b, u, w in zip(t, t[1:], v, v[1:]) if a <= q <= b)
                if all(abs(line(T * i / 120) - x_at(T * i / 120)) <= span * PAAS for i in range(121)):
                    d = {"t": t, "v": v, "kadam": step, "T": T, "x0": v[0], "kya": "x"}
                    out = []
                    for a, b, u, w in zip(t, t[1:], v, v[1:]):
                        kind = "aage" if w > u else "peeche" if w < u else "ruka"
                        if out and out[-1][2] == kind and out[-1][3] == w - u:
                            out[-1] = (out[-1][0], b, kind, w - u)
                        else:
                            out.append((a, b, kind, w - u))
                    if len(out) <= SEEDHE and all(p[2] != q[2] for p, q in zip(out, out[1:])):      # a curve cut into short straight pieces is another graph, not this one
                        return dict(d, hisse=[p[:3] for p in out])
    return _nahi(cheez, "its place is no line of a few straight pieces")


def _nahi(cheez: str, why: str):
    raise RekhaError(f"{cheez}: {why}")


def jagah_of(d: dict, t) -> F:
    """Where the thing is at a time, by the line through its places of time: the area under it so far."""
    x, t = d["x0"], F(t)
    if d.get("kya") == "x":
        return next(u + (w - u) * (t - a) / (b - a) for a, b, u, w in zip(d["t"], d["t"][1:], d["v"], d["v"][1:]) if a <= t <= b)
    for a, b, u, w in zip(d["t"], d["t"][1:], d["v"], d["v"][1:]):
        if t <= a:
            break
        e = min(t, b)
        m = u + (w - u) * (e - a) / (b - a)
        x += (u + m) / 2 * (e - a)
    return x


def _naam(model: dict, cheez: str) -> str:
    """What the ask is called: the scene in which this thing goes alone, or else the thing's own name."""
    alone = [str(d.get("naam") or "") for d in model.get("drishya") or [] if d.get("cheez") == [cheez]]
    return next((n for n in alone if 0 < len(n) <= 44 and ":" not in n), "") or _saada(((model.get("cheezein") or {}).get(cheez) or {}).get("naam"))


def _saada(name: str) -> str:
    """The thing's name as a child reads it: what stands before the numbers."""
    said = re.split(r"[:;,(]", str(name or ""))[0].strip()
    return said if len(said) <= 34 else said[:34].rsplit(" ", 1)[0]


def manch_of(model: dict, cheez: str) -> dict:
    """Which way its line lies on the screen, and what is drawn on it: from the model's own place, or from the thing's name."""
    name = f"{((model.get('cheezein') or {}).get(cheez) or {}).get('naam')} {cheez}"
    frame = " ".join(c for c in re.split(r"[;.]", str(model.get("had") or "")) if re.search(rf"\b{re.escape(cheez)}\b", c))      # what the model says of its line of x
    place = next((MANCH.get(d.get("jagah")) for d in model.get("drishya") or [] if cheez in (d.get("cheez") or [])), None)
    way = place or ("ramp" if RAMP.search(name) or RAMP.search(frame) and not re.search(r"(?i)\bfarsh\b", frame) else "oopar" if OOPAR.search(name) else "sadak")
    thing = "gola" if GOL.search(name) else "insaan" if INSAAN.search(name) else next((g for g, r in GAADI if r.search(name)), "")
    if not thing:
        _nahi(cheez, "no picture of such a thing goes on a line yet")
    return dict({"kism": way, "cheez": thing}, **({"neeche": True} if way == "ramp" and re.search(r"(?i)\bneeche\s+plus\b", frame) else {}))


def _thik(x: F) -> float:
    return float(x)


def _bahar(d: dict, sign_room: F = F(1, 2)) -> list:
    if d.get("kya") == "x":                                          # his own line cannot put it off the graph, so not off the road either
        return [min(F(0), min(d["v"])) - (d["kadam"] if min(d["v"]) < 0 else 0), max(d["v"]) + d["kadam"]]
    return _bahar_v(d, sign_room)


def _bahar_v(d: dict, sign_room: F) -> list:
    """How much of the line of x is shown: all that the true one covers, its start's zero when near, and room for a wrong one beside it."""
    xs = [jagah_of(d, d["T"] * i / 60) for i in range(61)]
    lo, hi = min(xs), max(xs)
    room = (hi - lo) * sign_room
    return [lo - room * (1 if min(d["v"]) < 0 else F(1, 3)), hi + room]


def kheencho(model: dict, cheez: str, kya: str = "v") -> dict:
    """One ask: see it go, draw its velocity (``kya`` "x": its place), let both go."""
    who = (model.get("cheezein") or {}).get(cheez) or {}
    if who.get("anumaan"):
        _nahi(cheez, "its numbers are BIE's own choosing: none of them may stand on a graph (NIYAM PH-5)")
    d = dhaancha_x(model, cheez) if kya == "x" else dhaancha(model, cheez)
    v, step = d["v"], d["kadam"]
    if len(set(v)) == 1:
        _nahi(cheez, "one level line from end to end: nothing to draw")
    top, low = max(v), min(v)
    return {"kism": "kheencho", "kya": kya, "cheez": cheez, "naam": _naam(model, cheez), "chhota": str(who.get("chhota") or "cheez"), "manch": manch_of(model, cheez),
            "ikai": {k: str((model.get("ikai") or {}).get(k) or "") for k in ("x", "t", "v")},
            "t": [_thik(x) for x in d["t"]], "v": [_thik(x) for x in v], "kadam": _thik(step), "x0": _thik(d["x0"]),
            "y": [_thik(min(F(0), low) - (step if low < 0 else 0)), _thik(max(F(0), top) + step)], "x": [_thik(q) for q in _bahar(d)],
            "hisse": [{"se": _thik(a), "tak": _thik(b), "kism": k, "x": _thik(jagah_of(d, b) - jagah_of(d, a))} for a, b, k in d["hisse"]]}


def badle(d: dict):
    """The same motion begun at other velocities, its changes as they were (a brake is as strong, a fall as quick): the graphs of the other ask.
    A thing that came to rest stays at rest; the new line stands on the same places of time."""
    v, step = d["v"], d["kadam"]
    rest = v[-1] == 0 and v[-2] == 0
    for add in (step, -step, 2 * step, -2 * step, 3 * step, -3 * step):
        new = []
        for i, u in enumerate(v):
            w = u + add
            if rest and i and (new[-1] == 0 or (new[-1] > 0) != (w > 0)):
                w = F(0)
            new.append(w)
        if rest:                                                   # what slows down at one rate reaches zero later or sooner, by the same slope
            slope = next((v[i + 1] - v[i] for i in range(len(v) - 1) if v[i + 1] != v[i]), F(0))
            first = next(i for i in range(len(v) - 1) if v[i + 1] != v[i])
            new = [v[0] + add] * (first + 1)
            while len(new) < len(v):
                w = new[-1] + slope
                new.append(w if (w > 0) == (new[0] > 0) and new[-1] else F(0))
        if new[0] == 0 or (new[0] > 0) != (v[0] > 0) and v[0] or new == v or (rest and new[-1]):
            continue
        yield dict(d, v=new)


def badla(d: dict) -> dict | None:
    """The first of them."""
    return next(badle(d), None)


def naye_graph(d: dict, zameen: bool):
    """Every graph the other ask can be put on: the same changes begun at another velocity, and each of these stopped a little sooner. Where there is a
    ground under it (``zameen``: a thing that rises and falls, or goes on a ramp) none that would be below the lowest place of its true motion: there is no way there."""
    low = min([jagah_of(d, d["T"] * i / 60) for i in range(61)] + [F(0)])
    for cut in range(3):
        for e in ([] if cut == 0 else [d]) + list(badle(d)):
            n = len(e["t"]) - cut
            if n < GAANTH[0] or len(set(e["v"][:n])) == 1:
                continue
            e = dict(e, t=e["t"][:n], v=e["v"][:n], T=e["t"][n - 1])
            if not zameen or min(jagah_of(e, e["T"] * i / 60) for i in range(61)) >= low:
                yield e


def galat_jagah(d: dict) -> dict:
    """Where each wrong idea about a velocity graph puts the thing at the end: {idea: place}."""
    x0, T, v = d["x0"], d["T"], d["v"]
    path = sum((abs(jagah_of(d, b) - jagah_of(d, a)) for a, b in zip(sorted({F(0), T, *_shunya(d)}), sorted({F(0), T, *_shunya(d)})[1:])), F(0))
    way = 1 if jagah_of(d, T) >= x0 else -1
    return {"aakhri": x0 + v[-1] * T, "pehla": x0 + v[0] * T, "raasta": x0 + way * path, "shuru": jagah_of(d, T) - x0, "wahin": x0}


def _shunya(d: dict) -> list:
    """The moments at which its velocity goes through zero."""
    out = []
    for a, b, u, w in zip(d["t"], d["t"][1:], d["v"], d["v"][1:]):
        if u * w < 0:
            out.append(a + (b - a) * u / (u - w))
        elif w == 0:
            out.append(b)                                          # it turns at a place of time: without this, the way it comes back was not seen as a way
    return out


def _stretches(d: dict) -> list:
    """The stretches of a line that is known only by its places of time."""
    fake = {"gati": {"y": [{"t": [str(a), str(b)], "x0": str(jagah_of(d, a)), "v0": str(u), "a": str((w - u) / (b - a))} for a, b, u, w in zip(d["t"], d["t"][1:], d["v"], d["v"][1:])]}}
    return [(a, b, k) for a, b, k, _ in hisse(fake, "y")]


def kahan(model: dict, cheez: str) -> dict:
    """The other ask: a new graph is given; he says where the thing will be when the clock ends. ``aur`` holds the same ask on other graphs:
    the run shows where it really ends, so whoever was wrong is asked again on one whose answer he has not seen."""
    one, good, why = kheencho(model, cheez), [], None
    d0 = dhaancha(model, cheez)
    for d in naye_graph(d0, one["manch"]["kism"] in ("oopar", "ramp")):
        try:
            k = _ek_kahan(cheez, d)
            bad = problems(dict(one, kism="kahan", **k))
            if not bad:
                good.append((not _alag(k), (k["v"][0] > 0) != (d0["v"][0] > 0) and d0["v"][0] != 0 or k["v"][0] < 0 <= d0["v"][0], len(good), k))
            why = why or (RekhaError(f"{cheez}: {bad[0]}") if bad else None)
        except RekhaError as e:
            why = why or e
    chune = []
    for *_, k in sorted(good, key=lambda g: g[:3]):                # first those on which every wrong idea ends in a place of its own; the way it set out, before the other way
        if len(chune) <= PHIR and all(abs(k["ant"] - g["ant"]) > max(k["paas"], g["paas"]) for g in chune):      # the place he was just shown must not be right again
            chune.append(k)
    if not chune:
        raise why or RekhaError(f"{cheez}: no other start gives a motion that can be read off a graph")
    if len(chune) < 2:
        _nahi(cheez, "only one other graph of it can be asked: whoever is wrong would be asked what he has just been shown")
    return dict(one, kism="kahan", **chune[0], aur=chune[1:])


def _alag(k: dict) -> bool:
    """Every wrong idea ends in a place of its own: then the place he says tells which idea he had."""
    xs = sorted(k["galat"].values())
    return all(b - a > k["paas"] * 1.6 for a, b in zip(xs, xs[1:]))


def _ek_kahan(cheez: str, d: dict) -> dict:
    """What one graph of that ask holds."""
    end, lo_hi = jagah_of(d, d["T"]), _bahar(d)
    span = lo_hi[1] - lo_hi[0]
    near = span * CHHOOT
    if end == d["x0"]:
        _nahi(cheez, "it ends where it began: the place says nothing")
    wrong = {k: x for k, x in galat_jagah(d).items() if abs(x - end) > near}
    lost = [k for k, x in galat_jagah(d).items() if x != end and k not in wrong and not (k == "shuru" and abs(d["x0"]) < near)]
    if lost:
        _nahi(cheez, f"a wrong idea ({', '.join(lost)}) ends beside the right place")
    lo_hi = [min([lo_hi[0], *(x for x in wrong.values() if x > lo_hi[0] - span / 2)]), max([lo_hi[1], *(x for x in wrong.values() if x < lo_hi[1] + span / 2)])]
    near = min([near, *(abs(x - end) * F(45, 100) for x in wrong.values())])      # between the right place and a wrong idea's, whichever is nearer is what he said
    top, low = max(d["v"]), min(d["v"])
    return dict(t=[_thik(x) for x in d["t"]], v=[_thik(x) for x in d["v"]], ant=_thik(end), paas=_thik(near), galat={k: _thik(x) for k, x in wrong.items()},
                x=[_thik(q) for q in lo_hi], y=[_thik(min(F(0), low) - (d["kadam"] if low < 0 else 0)), _thik(max(F(0), top) + d["kadam"])],
                hisse=[{"se": _thik(a), "tak": _thik(b), "kism": k, "x": _thik(jagah_of(d, b) - jagah_of(d, a))} for a, b, k in _stretches(d)])


def mushkil(k: dict) -> tuple:
    """How hard one ask is: a motion that goes back is harder, more stretches are harder, more places of time are harder."""
    return (min(h["x"] for h in k["hisse"]) < 0 and len(k["hisse"]) > 1, len(k["hisse"]), len(k["t"]))


def andhe(k: dict) -> list:
    """Lines drawn without looking that would win: left at zero, level at any height, straight from one corner to the other."""
    v, n, steps = k["v"], len(k["t"]), round((k["y"][1] - k["y"][0]) / k["kadam"])
    out = [y for y in (k["y"][0] + i * k["kadam"] for i in range(steps + 1)) if all(abs(w - y) < 1e-9 for w in v)]
    return [f"level at {y:g}" for y in out] + (["straight up from zero to the top"] if all(abs(v[i] - k["y"][1] * i / (n - 1)) < 1e-9 for i in range(n)) else [])


def problems(k: dict) -> list:
    """Every reason not to give one ask to a child."""
    out = []
    if k["kism"] == "kheencho":
        out += [f"a line drawn without looking wins: {x}" for x in andhe(k)]
    if any(abs(v / k["kadam"] - round(v / k["kadam"])) > 1e-9 for v in k["v"]):
        out.append("the true line lies between the places a finger can reach")
    if not all(k["x"][0] <= x <= k["x"][1] for x in (k["x0"], k["x0"] + sum(h["x"] for h in k["hisse"]))):
        out.append("the thing leaves the picture")
    if len(k["hisse"]) > len(RANG):
        out.append(f"{len(k['hisse'])} stretches, {len(RANG)} colours")
    if k["kism"] == "kahan" and any(abs(x - k["ant"]) <= k["paas"] for x in k["galat"].values()):
        out.append("a wrong idea ends within what is allowed")
    return out


def banao(model: dict, kitne: int = KITNE) -> dict:
    """The heading's game as data: {"schema", "naam", "kadam", "nahi": {thing: why it has none}}. RekhaError when nothing in it can be drawn."""
    asks, why = [], {}
    for kya in "vx":                                                # its velocity where that can be drawn; else its place
        for cheez in model.get("gati") or {} if not asks else ():
            try:
                k = kheencho(model, cheez, kya)
                bad = problems(k)
                if bad:
                    raise RekhaError(f"{cheez}: {bad[0]}")
                asks.append(k)
                why.pop(cheez, None)
            except RekhaError as e:
                why.setdefault(cheez, str(e).split(": ", 1)[-1])
    if not asks:
        raise RekhaError("; ".join(f"{c}: {w}" for c, w in why.items()) or "the model has no motion")
    asks.sort(key=mushkil)
    chune, shapes = [], set()
    for k in asks:                                                 # the easiest, then the hardest of another shape
        shape = tuple(h["kism"] for h in k["hisse"])
        if not chune:
            chune.append(k), shapes.add(shape)
    for k in reversed(asks):
        if len(chune) < kitne and tuple(h["kism"] for h in k["hisse"]) not in shapes:
            chune.append(k), shapes.add(tuple(h["kism"] for h in k["hisse"]))
    ulta = None
    for k in reversed([k for k in chune if k["kya"] == "v"]):       # where it will be is read straight off a position graph: nothing to ask
        try:
            u = kahan(model, k["cheez"])
            if not problems(u):
                ulta = u
                break
        except RekhaError:
            continue
    return {"schema": SCHEMA, "naam": str((model.get("heading") or [""])[0]), "heading": list(model.get("heading") or []), "kadam": chune + ([ulta] if ulta else []), "nahi": why}


def chalne_wala(khel: list) -> dict | None:
    """The one who walks, when somebody does: his limbs, and how they go (``jeeti.chaal``: the frames of a body that really walks)."""
    if not any(k["manch"]["cheez"] == "insaan" for g in khel for k in g["kadam"]):
        return None
    import base64
    from . import jeeti
    parts = json.loads((KHEL / "saamaan" / "saamaan.json").read_text(encoding="utf-8"))["putla"]
    src = lambda p: dict(p, src="data:image/webp;base64," + base64.b64encode((KHEL / "saamaan" / p["png"]).read_bytes()).decode())
    return {"chaal": jeeti.chaal(), "putla": {who: {n: src(p) for n, p in parts[who].items() if n != "chehre"} for who in ("mazdoor", "kisaan")}}


def saamaan(khel: list) -> dict:
    """The pictures the asks need, each with its wheels: from the living world's own cut pieces."""
    import base64
    kit = json.loads((KHEL / "saamaan" / "saamaan.json").read_text(encoding="utf-8"))["cheez"]
    out = {}
    need = {k["manch"]["cheez"] for g in khel for k in g["kadam"]} & set(kit)
    for name in sorted(need | {DUJA[n] for n in need if n in DUJA}) + ["neem", "jhaadi"]:
        c = kit.get(name) or {"png": f"{name}.webp"}
        out[name] = {"src": "data:image/webp;base64," + base64.b64encode((KHEL / "saamaan" / c["png"]).read_bytes()).decode(), "m": c.get("m"), "pahiye": c.get("pahiye") or []}
    return out


def page(khel: list, out: Path, kicker: str = "") -> dict:
    """The playable page of one or more headings' games."""
    html = aksar.bharo((KHEL / "khel_duniya.html").read_text(encoding="utf-8"))
    fill = {"/*__ENGINE__*/": (KHEL / "rekha_hisaab.js").read_text(encoding="utf-8"), "/*__JS__*/": (KHEL / "rekha_khel.js").read_text(encoding="utf-8"),
            "/*__PACK__*/null": json.dumps({"khel": khel, "rang": RANG, "saamaan": saamaan(khel), "chalne": chalne_wala(khel), "kicker": kicker}, ensure_ascii=False).replace("</", "<\\/")}
    for mark, said in fill.items():
        if html.count(mark) != 1:
            raise RekhaError(f"the page has no place {mark}")
        html = html.replace(mark, said)
    Path(out).write_text(html, encoding="utf-8")
    return {"kadam": [f"{g['naam']}/{k['kism']}/{k['cheez']}" for g in khel for k in g["kadam"]], "size": len(html)}
