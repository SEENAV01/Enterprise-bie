"""Taar: a model's answer as a thread that a picture can follow (28 December 2026).

A model (``bal``, ``gati``, ``dhaara``) knows where a thing is at every moment; the film's player, a game and a page know
only numbers that change. Until now a car went from 0.64 m to 17.28 m the way every number on the screen changes: slowly at
first, fastest in the middle, slowly at the end, whatever its motion was. x = 0.08 t³ is fastest where it ends, and a car of
constant velocity has no slow start: the picture taught another motion than the voice.

A thread is a short list of knots, ``[t, value, how fast it changes]``; between two knots runs the one cubic that keeps both
values and both slopes. That is exact for every x(t) up to t³, so a constant acceleration needs two knots. Where the motion
breaks (a bounce, a force that ends) two knots stand at one moment, before and after. A bend that is no cubic gets as many knots
as its tolerance asks for. ``vastu.taar`` reads a thread in Python and the player reads the same one, so film, game, notes and
checks see one motion. Nothing here knows a subject.
"""
from __future__ import annotations

from bie.brain import vastu
from bie.brain.saancha import gati

MOST = 160                         # the most knots of one thread
KARAN = 1e-9                       # how long before a break its "before" is asked, as a share of the whole time


def bunno(f, marks: list, tol: float = 2e-4) -> list:
    """A thread through ``f``, a number at every moment: ``marks`` are the start, the end and every moment where the motion may
    break. ``tol``: how far it may be from ``f``, as a share of the whole change."""
    marks = sorted(set(float(m) for m in marks))
    whole = marks[-1] - marks[0]
    if len(marks) < 2 or whole <= 0:
        raise ValueError("a thread needs a start and an end")
    marks = [marks[0]] + [b for a, b in zip(marks, marks[1:]) if b - a > 1e-7 * whole]
    marks[-1] = max(marks[-1], marks[0] + whole)
    seen = [f(marks[0] + whole * i / 60) for i in range(61)]
    room = max(max(seen) - min(seen), 1e-9 * max(1.0, max(map(abs, seen)))) * tol
    out: list = []

    def edge(a, b):                                    # its value and slope just inside each end of a stretch
        k, end = (b - a) * 1e-3, b - KARAN * whole
        l0, l1, l2 = f(a), f(a + k), f(a + 2 * k)
        r0, r1, r2 = f(end), f(end - k), f(end - 2 * k)
        last = (3 * r0 - 4 * r1 + r2) / (2 * k)
        return [a, l0, (-3 * l0 + 4 * l1 - l2) / (2 * k)], [b, r0 + last * (b - end), last]

    def go(a, b, deep):
        left, right = edge(a, b)
        run = vastu.taar([left, right])
        if deep < 9 and any(abs(run(a + (b - a) * u) - f(a + (b - a) * u)) > room for u in (0.2, 0.5, 0.8)):
            go(a, (a + b) / 2, deep + 1)
            go((a + b) / 2, b, deep + 1)
            return
        if out and abs(out[-1][0] - left[0]) < 1e-12 and abs(out[-1][1] - left[1]) <= room and abs(out[-1][2] - left[2]) * (b - a) <= 8 * room:
            out.append(right)                          # nothing broke here: one knot is enough
        else:
            out.extend([left, right])
    for a, b in zip(marks, marks[1:]):
        go(a, b, 0)
    if len(out) > MOST:
        raise ValueError(f"{len(out)} knots: this motion is too rough for a thread")
    return [[round(x, 9) + 0.0 for x in k] for k in out]


def gati_ki(model: dict, cheez: str, kya: str = "x") -> list:
    """The thread of one thing of a ``gati`` model: its place (``x``) or its velocity (``v``) over the whole motion."""
    out = []
    for t0, t1, poly, _ in gati.tukde(model, cheez):
        poly = poly if kya == "x" else gati._der(poly)
        slope = gati._der(poly)
        if len(poly) > 4:
            got = bunno(lambda t: float(gati._val(poly, gati.num(t))), [float(t0), float(t1)])
        else:
            got = [[float(t), float(gati._val(poly, t)), float(gati._val(slope, t))] for t in (t0, t1)]
        if out and all(abs(x - y) < 1e-9 for x, y in zip(out[-1], got[0])):
            got = got[1:]
        out += got
    if not out:
        raise ValueError(f"{cheez}: no motion in this model")
    return out


def bal_ki(chaal, puch: dict, tol: float = 2e-4) -> list:
    """The thread of one ask of a run of ``bal`` ({"kya": "jagah", "kiska": "gend", "disha": "y"}): it breaks where an event is."""
    from bie.brain.saancha import bal
    T, who = float(chaal.model["T"]), puch.get("kiska")
    who = who if isinstance(who, (list, tuple)) else [who]
    lo = max([g["t"] for g in chaal.ghatna if g["kya"] == "toota" and set(g["tukde"]) & set(who)], default=0.0)      # a piece begins where the whole broke,
    hi = min([g["t"] for g in chaal.ghatna if g["kya"] == "toota" and g["kise"] in who], default=T)                    # and the whole ends there
    f = lambda t: bal.nikalo(chaal, dict(puch, t=min(max(t, lo), hi - KARAN * T if hi < T else hi)))["value"]
    marks = [lo, hi] + [g["t"] for g in chaal.ghatna] + [q["tak"] for q in chaal.model.get("bal", []) if q.get("tak", T) < T]
    return bunno(f, [t for t in marks if lo <= t <= hi], tol)
