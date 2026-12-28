"""Bal: what pushes and pulls gives how things move (28 December 2026).

``gati`` holds a motion that somebody wrote; here the motion is worked out. A teacher says which things there are, who pushes or
pulls whom, what touches or holds what, and how it starts; code finds how each thing goes, when it hits, where it stops, how long
each arrow is, and where the pieces go when it breaks. As data (SI units; +x to the right, +y up; a turn anticlockwise is plus):

- ``cheezein``: each thing by its id: ``mass``, ``jagah`` and ``chaal`` (where it starts, how fast), ``r`` (its size),
  ``phail`` (how its mass is spread, I = phail m r²: ring 1, disc 0.5, ball 0.4; 0 is a point that does not turn), ``kon`` and
  ``ghoom`` (its angle and spin); or ``thos``: it never moves (the ground, a wall, the Earth). ``toot``: when it breaks and how;
- ``bal``: every force that acts from outside a touch, each with ``kisne`` (who) and ``kispar`` (on whom): ``vazan`` g,
  ``dhakka`` f (``tak``: till when; ``kahan``: off its centre), ``hawa`` c v² and c1 v against a moving air, ``spring`` k (``sirf_dabe``: it only
  pushes, a bumper), ``gravitation`` mu (below zero it pushes away, as like charges do);
- ``lagaav``: what touches or holds: ``satah`` (a flat surface: ``n`` out of it, ``uchhal``, ``pakad`` and ``ghisav`` its two
  frictions), ``takkar`` (two things that can meet), ``rassi`` (a cord: it pulls and never pushes, straight or over pulleys),
  ``danda`` (a rod: both), ``dhuri`` (a hinge), ``patri`` (a straight guide). ``tak``: till when it holds (a cord
  that is cut, a hand that opens); ``kahan``: the point of the thing that touches (a ladder's foot); ``lipti``: a cord wound on a wheel.

One method for all of it. Touch and hold are rows of one small set of equations (Newton's second law with what may not
happen: no going into the ground, no stretching of a cord), solved at every step with "a surface only pushes, a cord only
pulls"; between two events the state goes on by RK4, which is exact where the forces are constant; an event (a hit, a cord
going slack, a slip that stops, the top of a flight) is found by halving, never waited for till the next frame. The other end of
every force is written by code on the other thing.

``chalao`` runs it, ``nikalo`` answers what a film, a graph, a game and notes ask, ``jaanch`` says every way it cannot be true,
``agar`` runs it again without one cause, ``likh_sakte`` says whether a number may be written on the screen (one that changes when a
chosen number is changed may not). Nothing here knows a subject or an example; g is data too. No AI is asked.

The idea and the first engine came from the seventh task of another AI (GPT-6.3 Astra), read, run and checked by Claude. This is
BIE's own: another method (its engine knew one touch at a time), with hinges, pulleys, slack cords and things pushing each
other in a row, and a sentence for every missing field.
"""
from __future__ import annotations

from copy import deepcopy
from math import cos, hypot, isfinite, sin, sqrt

SCHEMA = "bie.bal/1"
BAL = {"vazan": ("g",), "dhakka": ("f",), "hawa": (), "spring": ("k", "lambai"), "gravitation": ("mu",)}
LAGAAV = {"satah": ("n",), "takkar": (), "rassi": (), "danda": (), "dhuri": ("par",), "patri": ("n",)}
VECTOR = ("g", "f", "n", "hawa", "kahan", "jagah", "chaal", "par")
KHAANE = {"cheez": {"mass", "jagah", "chaal", "r", "phail", "kon", "ghoom", "thos", "toot", "srot", "naam"},
          "bal": {"id", "kism", "kisne", "kispar", "g", "f", "tak", "kahan", "c", "c1", "hawa", "k", "lambai", "mu", "sirf_dabe", "srot"},
          "lagaav": {"id", "kism", "kisne", "kispar", "n", "uchhal", "pakad", "ghisav", "charkhi", "lambai", "par", "motai", "tak", "kahan", "lipti", "srot"},
          "model": {"schema", "id", "heading", "T", "kahan_se", "cheezein", "bal", "lagaav", "chuna", "note", "bahar_se"}}
CHHUA, THAMA, HAUSLA = 1e-9, 1e-7, 1e-9       # a gap that is a touch (m), a speed that is no speed (m/s), a force that is none (its share of the greatest)
SO_GAYA = 1e-3                                 # m/s: a bounce slower than this is no bounce
KADAM, GHATNA = 600, 4000                      # steps in one run at least, and the most events


class Galat(ValueError):
    """The model cannot run, and why."""


def _dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def _jod(a, b, k=1.0):
    return [a[0] + k * b[0], a[1] + k * b[1]]


def _baayan(a):
    return [-a[1], a[0]]


def _ek(a):
    size = hypot(*a)
    return [a[0] / size, a[1] / size]


def _number(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool) and isfinite(v)


# ---- what is wrong with the data, each in a sentence -----------------------------------------------------------
def dhancha(model: dict) -> list:
    """Everything that is missing or cannot be in the data itself: which field, of which thing, and what is wanted."""
    if not isinstance(model, dict) or model.get("schema") != SCHEMA:
        return [f"schema: {SCHEMA!r} is wanted"]
    out = [f"{k}: no such field" for k in model if k not in KHAANE["model"]]
    if not _number(model.get("T")) or model["T"] <= 0:
        out.append("T: how many seconds it runs, more than 0")
    if not str(model.get("kahan_se") or "").strip():
        out.append("kahan_se: what place is (0, 0), in words: \"zameen par, haath ke theek neeche\"")
    things = model.get("cheezein")
    if not isinstance(things, dict) or not things:
        return out + ["cheezein: the things, each by its id"]

    def value(where, row, key, need=True, low=None, high=None, over=None):
        if key not in row:
            return out.append(f"{where}: {key} is missing") if need else None
        v = row[key]
        if key in VECTOR:
            if not (isinstance(v, (list, tuple)) and len(v) == 2 and all(map(_number, v))):
                out.append(f"{where}: {key} is two numbers, [right, up], not {v!r}")
        elif not _number(v):
            out.append(f"{where}: {key} is a number, not {v!r}")
        elif low is not None and v < low or high is not None and v > high or over is not None and v <= over:
            out.append(f"{where}: {key} is {v}: it is " + (f"more than {over}" if over is not None else f"{low} or more" if high is None else f"{low} to {high}"))
    for i, x in things.items():
        where = f"cheez {i}"
        if not isinstance(x, dict):
            out.append(f"{where}: an object")
            continue
        out += [f"{where}: {k}: no such field" for k in x if k not in KHAANE["cheez"]]
        value(where, x, "r", False, 0)
        value(where, x, "kon", False)
        if x.get("thos") is True:
            value(where, x, "jagah", False)
            out += [f"{where}: it never moves (thos), so it has no {k}" for k in ("mass", "chaal", "ghoom", "toot") if k in x]
            continue
        if "thos" in x and x["thos"] is not False:
            out.append(f"{where}: thos is true or false")
        value(where, x, "mass", True, over=0)
        value(where, x, "jagah")
        value(where, x, "chaal")
        value(where, x, "phail", False, 0, 1)
        value(where, x, "ghoom", False)
        if _number(x.get("phail")) and x["phail"] > 0 and not x.get("r"):
            out.append(f"{where}: it turns (phail), so it has a size: r")
        if x.get("ghoom") and not x.get("phail"):
            out.append(f"{where}: it spins, so say how its mass is spread: phail (ring 1, disc 0.5, ball 0.4)")
        if "toot" in x:
            out += _toot_dhancha(where, x["toot"], things, bool(x.get("phail")))
    if not any(isinstance(x, dict) and not x.get("thos") for x in things.values()):
        out.append("cheezein: nothing here can move")
    ids, jode = set(), set()
    for group, kinds in (("bal", BAL), ("lagaav", LAGAAV)):
        rows = model.get(group, [])
        if not isinstance(rows, list):
            out.append(f"{group}: a list")
            continue
        for n, q in enumerate(rows, 1):
            if not isinstance(q, dict):
                out.append(f"{group} {n}: an object")
                continue
            where = f"{group} {q.get('id') or n}"
            out += [f"{where}: {k}: no such field" for k in q if k not in KHAANE[group]]
            bure = [k for k in ("id", "kism", "kisne", "kispar") if k in q and not isinstance(q[k], str)]
            if bure:
                out += [f"{where}: {k} is a word, not {q[k]!r}" for k in bure]
                continue
            if not str(q.get("id") or "").strip() or q["id"] in ids:
                out.append(f"{where}: an id of its own")
            ids.add(q.get("id"))
            if q.get("kism") not in kinds:
                out.append(f"{where}: kism is one of {', '.join(kinds)}, not {q.get('kism')!r}")
                continue
            for end in ("kisne", "kispar"):
                if not str(q.get(end) or "").strip():
                    out.append(f"{where}: {end} is missing: " + ("a force is always somebody's" if end == "kisne" else "on whom?"))
                elif q[end] not in things:
                    out.append(f"{where}: {end}: {q[end]!r} is not one of the things ({', '.join(things)})")
            if any(q.get(e) not in things for e in ("kisne", "kispar")):
                continue
            a, b = things[q["kisne"]], things[q["kispar"]]
            if q["kisne"] == q["kispar"]:
                out.append(f"{where}: nothing pushes itself: kisne and kispar are both {q['kisne']}")
            if isinstance(b, dict) and b.get("thos"):
                out.append(f"{where}: {q['kispar']} never moves (thos): name the thing that moves in kispar")
            jodi = (q["kism"], q["kispar"], q["kisne"], str(q.get("n")), str(q.get("par")), str(q.get("kahan")), str(q.get("tak")) if q["kism"] == "dhakka" else "")
            if jodi in jode and q["kism"] != "dhakka":
                out.append(f"{where}: the same {q['kism']} of {q['kisne']} on {q['kispar']} is there twice")
            jode.add(jodi)
            for key in kinds[q["kism"]]:
                value(where, q, key, True, *((0,) if key in ("k", "lambai") else ()))
            for key, low, high in (("tak", 0, None), ("c", 0, None), ("c1", 0, None), ("uchhal", 0, 1), ("pakad", 0, None), ("ghisav", 0, None), ("lambai", 0, None), ("motai", 0, None)):
                if key not in kinds[q["kism"]]:
                    value(where, q, key, False, low, high)
            for key in ("kahan", "hawa", "n"):
                if key not in kinds[q["kism"]]:
                    value(where, q, key, False)
            if _bura_n(q):
                out.append(f"{where}: n is a direction one long, not {q['n']!r}")
            if q["kism"] == "hawa" and not (q.get("c") or q.get("c1")):
                out.append(f"{where}: c (against v²) or c1 (against v) is missing")
            round_ = q["kism"] == "takkar" and "n" not in q
            for key, ok, why in (("pakad", q["kism"] == "satah" or q["kism"] == "takkar" and not round_, "friction is between flat faces: a satah, or a takkar with its n"),
                                 ("ghisav", q["kism"] == "satah" or q["kism"] == "takkar" and not round_, "friction is between flat faces: a satah, or a takkar with its n"),
                                 ("uchhal", q["kism"] in ("satah", "takkar"), "only a surface or a hit has a bounce"), ("sirf_dabe", q["kism"] == "spring", "only a spring can be one that only pushes"),
                                 ("kahan", q["kism"] in ("satah", "dhakka"), "only a push or a surface acts at a point of the thing"), ("lipti", q["kism"] == "rassi" and "charkhi" not in q, "only a cord is wound, and one with no pulley"), ("motai", q["kism"] == "takkar" and not round_, "motai goes with a takkar that has its n")):
                if key in q and not ok:
                    out.append(f"{where}: {key}: {why}")
            if q["kism"] in ("satah", "takkar") and _number(q.get("ghisav", 0)) and _number(q.get("pakad", 0)) and q.get("ghisav", 0) > q.get("pakad", 0):
                out.append(f"{where}: a sliding friction (ghisav) is never more than the holding one (pakad)")
            if q["kism"] in ("satah", "patri", "dhuri") and isinstance(a, dict) and not a.get("thos"):
                out.append(f"{where}: a {q['kism']} belongs to a thing that never moves (thos), and {q['kisne']} moves")
            if q["kism"] in ("vazan", "hawa") and isinstance(a, dict) and not a.get("thos"):
                out.append(f"{where}: {q['kism']} comes from the Earth or the air: a thing that never moves (thos)")
            if q.get("kahan") and any(q["kahan"]) and isinstance(b, dict) and not b.get("phail"):
                out.append(f"{where}: it acts off the centre (kahan), and {q['kispar']} is a point that cannot turn: give it phail and r")
            if q["kism"] == "dhuri" and isinstance(b, dict) and not b.get("phail"):
                out.append(f"{where}: a thing on a hinge turns: give {q['kispar']} its phail and r")
            if "sirf_dabe" in q and not isinstance(q["sirf_dabe"], bool):
                out.append(f"{where}: sirf_dabe is true or false")
            if "lipti" in q:
                z = q["lipti"]
                if not (isinstance(z, dict) and z.get("par") in (q["kisne"], q["kispar"]) and isinstance(z.get("kahan"), (list, tuple)) and len(z["kahan"]) == 2 and all(map(_number, z["kahan"])) and hypot(*z["kahan"]) > 0):
                    out.append(f"{where}: lipti is which wheel it is wound on (par: {q['kisne']} or {q['kispar']}) and where it leaves it, from its middle (kahan: two numbers)")
                elif isinstance(things[z["par"]], dict) and not things[z["par"]].get("phail"):
                    out.append(f"{where}: a wheel that a cord is wound on turns: give {z['par']} its phail and r")
            if "charkhi" in q and not (q["kism"] == "rassi" and isinstance(q["charkhi"], list) and len(q["charkhi"]) == 2 and
                                       all(isinstance(p, (list, tuple)) and len(p) == 2 and all(map(_number, p)) for p in q["charkhi"])):
                out.append(f"{where}: charkhi is where the cord leaves the pulley towards each of its two ends, [[x, y], [x, y]], first {q['kisne']}'s")
    if not out:
        for i in things:                                # two holds with friction on one stiff thing: which of them holds how much cannot be found
            rough = [q["id"] for q in model.get("lagaav", []) if q["kism"] == "satah" and q["kispar"] == i and q.get("pakad") and "kahan" in q]
            if len(rough) > 1:
                out.append(f"cheez {i}: {' and '.join(rough)} both have friction: how much each holds cannot be found; keep the friction of one")
    for path in model.get("chuna") or []:
        try:
            _padho(model, path)
        except (KeyError, IndexError, TypeError, ValueError):
            out.append(f"chuna: {path!r} is no number of this model (write it as cheezein.gend.mass or bal.w.g.1)")
    return out


def _bura_n(q) -> bool:
    n = q.get("n")
    return isinstance(n, (list, tuple)) and len(n) == 2 and all(map(_number, n)) and abs(hypot(*n) - 1) > 1e-6


def _toot_dhancha(where, z, things, turns) -> list:
    if not isinstance(z, dict):
        return [f"{where}: toot: an object"]
    out = [f"{where}: toot: {k}: no such field" for k in z if k not in ("had", "pal", "naam", "hissa", "urja", "disha")]
    if ("had" in z) == ("pal" in z):
        out.append(f"{where}: toot: either had (it breaks when it hits faster than this) or pal (at this moment)")
    out += [f"{where}: toot: {k} is a number more than 0" for k in ("had", "pal") if k in z and not (_number(z[k]) and z[k] > 0)]
    if not (_number(z.get("hissa")) and 0 < z["hissa"] < 1):
        out.append(f"{where}: toot: hissa is the first piece's share of the mass, between 0 and 1")
    if not (_number(z.get("urja")) and z["urja"] >= 0 and ("had" not in z or z["urja"] <= 1)):
        out.append(f"{where}: toot: urja is " + ("the share of the hit's energy that throws the pieces apart, 0 to 1" if "had" in z else "the energy that throws the pieces apart, in joules"))
    names = z.get("naam")
    if not (isinstance(names, list) and len(names) == 2 and all(isinstance(x, str) and x for x in names) and len(set(names)) == 2 and not set(names) & set(things)):
        out.append(f"{where}: toot: naam is two new ids for the two pieces")
    if turns:
        out.append(f"{where}: toot: only a thing that does not turn (no phail) breaks here")
    if "disha" in z and not (isinstance(z["disha"], (list, tuple)) and len(z["disha"]) == 2 and all(map(_number, z["disha"])) and hypot(*z["disha"]) > 0):
        out.append(f"{where}: toot: disha is two numbers, which way the first piece goes")
    if "pal" in z and "disha" not in z:
        out.append(f"{where}: toot: disha: which way the first piece goes")
    return out


def _padho(model, path):
    at = model
    for key in str(path).split("."):
        if isinstance(at, list) and not key.isdigit():
            at = next(x for x in at if isinstance(x, dict) and x.get("id") == key) if any(isinstance(x, dict) and x.get("id") == key for x in at) else at[int(key)]
        else:
            at = at[int(key)] if isinstance(at, (list, tuple)) else at[key]
    if not _number(at):
        raise ValueError(path)
    return at


# ---- the state, the forces and what holds ----------------------------------------------------------------------
class Chaal:
    """One run: ``pal``: every step, {"t", "S": {id: [x, y, angle, vx, vy, spin]}, "bal", "a"}; ``ghatna``: the events in order."""

    def __init__(self, model):
        self.model, self.pal, self.ghatna = model, [], []

    def kis_pal(self, t: float) -> dict:
        """The whole state at any moment, worked on from the step before it (an event's own moment gives the state after it)."""
        if not -1e-12 <= t <= self.model["T"] + 1e-9:
            raise Galat(f"t = {t:g} s: it runs from 0 to {self.model['T']:g} s")
        lo, hi = 0, len(self.pal)
        while hi - lo > 1:
            mid = (lo + hi) // 2
            lo, hi = (mid, hi) if self.pal[mid]["t"] <= t + 1e-12 else (lo, mid)
        now = self.pal[lo]
        if t - now["t"] < 1e-12:
            return now
        duniya = now["duniya"]
        S = duniya.aage(now["S"], now["t"], t - now["t"], now["roop"])
        return duniya.dekho(S, t, now["roop"])


class Duniya:
    """The things, forces and holds that are there now (a break changes them), and the equations they make."""

    def __init__(self, model):
        self.cheez = model["cheezein"]
        self.bal, self.lagaav = model.get("bal", []), model.get("lagaav", [])
        self.chal = [i for i, x in self.cheez.items() if not x.get("thos")]
        self.m = {i: float(self.cheez[i]["mass"]) for i in self.chal}
        self.I = {i: self.cheez[i].get("phail", 0) * self.m[i] * self.cheez[i].get("r", 0) ** 2 for i in self.chal}
        self.lambai: dict = {}
        self.ek_se: set = set()                         # holds whose force cannot be told apart from another's

    def jagah(self, S, i):
        return S[i][:2] if i in S else list(self.cheez[i].get("jagah", (0, 0)))

    def gati(self, S, i):
        return S[i][3:5] if i in S else [0.0, 0.0]

    def laga(self, S, t) -> list:
        """The forces from outside a touch, at both their ends: [(row, on whom, by whom, [fx, fy], its arm)]."""
        out = []
        for q in self.bal:
            a, b, kism = q["kisne"], q["kispar"], q["kism"]
            if b not in S or kism == "dhakka" and t >= q.get("tak", 1e30) - 1e-12:
                continue
            arm = list(q.get("kahan", (0, 0)))
            if kism == "vazan":
                f = [q["g"][0] * self.m[b], q["g"][1] * self.m[b]]
            elif kism == "dhakka":
                f = list(q["f"])
            elif kism == "hawa":
                v = _jod(self.gati(S, b), q.get("hawa", (0, 0)), -1)
                k = q.get("c", 0) * hypot(*v) + q.get("c1", 0)
                f = [-k * v[0], -k * v[1]]
            else:
                d = _jod(self.jagah(S, a), self.jagah(S, b), -1)
                far = hypot(*d)
                if far < 1e-12:
                    raise Galat(f"{q['id']}: {a} and {b} are at one point: which way it pulls cannot be said")
                if q.get("sirf_dabe") and far >= q["lambai"]:
                    continue
                k = q["k"] * (far - q["lambai"]) if kism == "spring" else q["mu"] * self.m[b] / far ** 2
                f = [k * d[0] / far, k * d[1] / far]
            out.append((q, b, a, f, arm))
        return out

    def rows(self, S) -> list:
        """What touches or holds, each as a row of the equations: how the gap (or what is left of a cord) changes with each
        thing's motion (``J``), what the motion itself adds (``mudna``), the gap now, and whether it only pushes (or pulls)."""
        out = []
        for q in self.lagaav:
            a, b, kism = q["kisne"], q["kispar"], q["kism"]
            if b not in S:
                continue
            pa, pb = self.jagah(S, a), self.jagah(S, b)
            one = {"id": q["id"], "kism": kism, "q": q, "ek": kism in ("satah", "takkar", "rassi"), "mudna": 0.0, "gap": 0.0, "e": q.get("uchhal", 0.0)}
            if kism in ("satah", "patri"):
                n = list(q["n"])
                one.update(J={b: [n[0], n[1], 0.0]}, n=n, gap=_dot(_jod(pb, pa, -1), n) - (self.cheez[b].get("r", 0) if kism == "satah" else 0))
                r = self.cheez[b].get("r", 0)
                one.update(tan={b: [n[1], -n[0], r if self.I.get(b) else 0.0]}, arm=[-n[0] * r, -n[1] * r])
                if "kahan" in q:                       # that point turns with the thing
                    c, s, w = cos(S[b][2]), sin(S[b][2]), S[b][5]
                    d = [c * q["kahan"][0] - s * q["kahan"][1], s * q["kahan"][0] + c * q["kahan"][1]]
                    turn = lambda way: (d[0] * way[1] - d[1] * way[0]) if self.I.get(b) else 0.0
                    way = [n[1], -n[0]]
                    one.update(J={b: [*n, turn(n)]}, tan={b: [*way, turn(way)]}, arm=d, gap=_dot(_jod(_jod(pb, d), pa, -1), n), mudna=-w * w * _dot(d, n), tan_mudna=-w * w * _dot(d, way))
                if kism == "patri":
                    self.lambai.setdefault(q["id"], one["gap"])
                    one["gap"] -= self.lambai[q["id"]]
            elif kism == "takkar" and "n" in q:           # two flat faces: n from kisne to kispar, motai the room between their middles when they touch
                n = list(q["n"])
                one.update(tan={b: [n[1], -n[0], 0.0], a: [-n[1], n[0], 0.0]})      # one box on another: they hold each other as a floor holds a box
                one.update(J={b: [n[0], n[1], 0.0], a: [-n[0], -n[1], 0.0]}, n=n, gap=_dot(_jod(pb, pa, -1), n) - q.get("motai", self.cheez[a].get("r", 0) + self.cheez[b].get("r", 0)))
            elif kism == "takkar":
                d = _jod(pb, pa, -1)
                far = hypot(*d)
                if far < 1e-12:
                    raise Galat(f"{q['id']}: {a} and {b} are at one point")
                n, v = [d[0] / far, d[1] / far], _jod(self.gati(S, b), self.gati(S, a), -1)
                one.update(J={b: [n[0], n[1], 0.0], a: [-n[0], -n[1], 0.0]}, n=n, gap=far - self.cheez[a].get("r", 0) - self.cheez[b].get("r", 0),
                           mudna=(_dot(v, v) - _dot(v, n) ** 2) / far)
            elif kism == "dhuri":
                S_b, d = S[b], None
                key = q["id"]
                if key not in self.lambai:              # where the hinge is on the thing, in its own axes
                    away = _jod(q["par"], pb, -1)
                    c, s = cos(S_b[2]), sin(S_b[2])
                    self.lambai[key] = [c * away[0] + s * away[1], -s * away[0] + c * away[1]]
                own, c, s = self.lambai[key], cos(S_b[2]), sin(S_b[2])
                d = [c * own[0] - s * own[1], s * own[0] + c * own[1]]
                for k in (0, 1):
                    J = [1.0 - k, float(k), -d[1] if k == 0 else d[0]]
                    out.append(dict(one, id=f"{q['id']}|{'xy'[k]}", J={b: J}, n=[1.0 - k, float(k)], arm=d, gap=pb[k] + d[k] - q["par"][k], mudna=-S_b[5] ** 2 * d[k]))
                continue
            elif "lipti" in q:                          # wound on a wheel: as it turns, cord comes off; it leaves the wheel straight, at one place
                arms = {i: list(q["lipti"]["kahan"]) if i == q["lipti"]["par"] else [0.0, 0.0] for i in (a, b)}
                d = _jod(_jod(pb, arms[b]), _jod(pa, arms[a]), -1)
                far = hypot(*d)
                if far < 1e-12:
                    raise Galat(f"{q['id']}: it is wound to its end")
                u, wheel = [d[0] / far, d[1] / far], q["lipti"]["par"]
                if abs(_dot(u, arms[wheel])) > 1e-3 * hypot(*arms[wheel]):
                    raise Galat(f"{q['id']}: a cord leaves its wheel straight along the rim: at {q['lipti']['kahan']} it would have to go another way")
                v = _jod(self.gati(S, b), self.gati(S, a), -1)
                turn = {i: arms[i][0] * u[1] - arms[i][1] * u[0] for i in (a, b)}
                J = {b: [-u[0], -u[1], -turn[b]], a: [u[0], u[1], turn[a]]}
                unwound = J[wheel][2] * S[wheel][2]
                full = self.lambai.setdefault(q["id"], q.get("lambai", far) - unwound)
                one.update(J=J, n=None, arms=arms, gap=full - far + unwound, mudna=-(_dot(v, v) - _dot(v, u) ** 2) / far)
            else:                                        # a cord or a rod: its length, straight or over two fixed pulley points
                if "charkhi" in q:
                    ends = [(a, pa, list(q["charkhi"][0])), (b, pb, list(q["charkhi"][1]))]
                    between = hypot(*_jod(q["charkhi"][0], q["charkhi"][1], -1))
                else:
                    ends, between = [(b, pb, pa)], 0.0
                J, long, mudna, ways = {}, between, 0.0, {}
                for who, at, to in ends:
                    d = _jod(at, to, -1)
                    far = hypot(*d)
                    if far < 1e-12:
                        raise Galat(f"{q['id']}: {who} has reached the {'pulley' if 'charkhi' in q else 'other end'}")
                    u = [d[0] / far, d[1] / far]
                    v = self.gati(S, who) if "charkhi" in q else _jod(self.gati(S, b), self.gati(S, a), -1)
                    long, mudna = long + far, mudna + (_dot(v, v) - _dot(v, u) ** 2) / far
                    ways[who] = u
                    if who in S:
                        J[who] = [-u[0], -u[1], 0.0]
                    if "charkhi" not in q and a in S:
                        J[a], ways[a] = [u[0], u[1], 0.0], [-u[0], -u[1]]
                full = q["lambai"] if "lambai" in q else self.lambai.setdefault(q["id"], long)
                one.update(J=J, n=None, gap=full - long, mudna=-mudna)
            one["J"] = {i: j for i, j in one["J"].items() if i in S}
            if "tan" in one:
                one["tan"] = {i: j for i, j in one["tan"].items() if i in S}
            out.append(one)
        for one in out:
            one["dar"] = sum(j[0] * S[i][3] + j[1] * S[i][4] + j[2] * S[i][5] for i, j in one["J"].items())
        return out

    def _ulta_mass(self, i, j):
        return [j[0] / self.m[i], j[1] / self.m[i], j[2] / self.I[i] if self.I[i] else 0.0]

    def hal(self, S, t, roop=None) -> dict:
        """Newton's second law with what may not happen. ``roop``: which rows hold and how each friction stands; None finds it:
        a surface that would have to pull, or a cord that would have to push, lets go; a hold that is too weak slips."""
        applied = self.laga(S, t)
        Q = {i: [0.0, 0.0, 0.0] for i in self.chal if i in S}
        for q, b, a, f, arm in applied:
            Q[b] = [Q[b][0] + f[0], Q[b][1] + f[1], Q[b][2] + arm[0] * f[1] - arm[1] * f[0]]
            if a in Q:
                back = _jod(_jod(self.jagah(S, b), arm), self.jagah(S, a), -1)
                Q[a] = [Q[a][0] - f[0], Q[a][1] - f[1], Q[a][2] - back[0] * f[1] + back[1] * f[0] if q["kism"] == "dhakka" else Q[a][2]]
        rows = {r["id"]: r for r in self.rows(S)}
        great = max([1.0] + [hypot(*f) for _, _, _, f, _ in applied])
        khoj = roop is None
        if khoj:
            roop = {}
            for r in rows.values():
                if not r["ek"] or r["gap"] <= CHHUA and r["dar"] <= THAMA:
                    q, how = r["q"], ""
                    if "tan" in r and (q.get("pakad") or q.get("ghisav")):
                        slip = self._phisal(S, r)
                        how = "ruka" if abs(slip) <= THAMA else "+" if slip > 0 else "-"
                    roop[r["id"]] = how
        for _ in range(4 * len(rows) + 8):
            use = []
            for k, how in roop.items():
                r = rows[k]
                force = {i: list(j) for i, j in r["J"].items()}
                if how in ("+", "-"):
                    push = r["q"].get("ghisav", 0) * (-1 if how == "+" else 1)
                    for i, j in r["tan"].items():
                        force[i] = [force[i][n] + push * j[n] for n in range(3)]
                use.append((k, r["J"], force, r["mudna"]))
                if how == "ruka":
                    use.append((k + "|pakad", r["tan"], r["tan"], r.get("tan_mudna", 0.0)))
            self.ek_se = set()
            lam = self._suljhao(use, Q)
            if not khoj:
                break
            bad = min(((lam[k], k) for k in roop if rows[k]["ek"]), default=(0, ""))
            if bad[0] < -HAUSLA * great:
                del roop[bad[1]]
                continue
            slips = next((k for k, how in roop.items() if how == "ruka" and abs(lam[k + "|pakad"]) > rows[k]["q"].get("pakad", 0) * lam[k] + HAUSLA * great), "")
            if slips:
                roop[slips] = "-" if lam[slips + "|pakad"] > 0 else "+"      # it would slide against the hold it needed
                continue
            break
        a = {i: self._ulta_mass(i, Q[i]) for i in Q}
        touch = []
        for k, how in roop.items():
            r, N = rows[k], lam[k]
            T = lam.get(k + "|pakad", 0.0) if how == "ruka" else -N * r["q"].get("ghisav", 0) if how == "+" else N * r["q"].get("ghisav", 0) if how == "-" else 0.0
            for i, j in r["J"].items():
                d = self._ulta_mass(i, j)
                a[i] = [a[i][n] + N * d[n] for n in range(3)]
            for i, j in r.get("tan", {}).items() if T else ():
                d = self._ulta_mass(i, j)
                a[i] = [a[i][n] + T * d[n] for n in range(3)]
            touch.append((r, how, N, T))
        return {"a": a, "lam": lam, "roop": dict(roop), "rows": rows, "laga": applied, "chhua": touch, "ek_se": sorted(self.ek_se)}

    def _phisal(self, S, r):
        return sum(j[0] * S[i][3] + j[1] * S[i][4] + j[2] * S[i][5] for i, j in r["tan"].items())

    def _suljhao(self, use, Q) -> dict:
        n = len(use)
        A = [[0.0] * (n + 1) for _ in range(n)]
        for x, (_, J, _, mudna) in enumerate(use):
            free = {i: self._ulta_mass(i, Q[i]) for i in J}
            A[x][n] = -mudna - sum(sum(j[k] * free[i][k] for k in range(3)) for i, j in J.items())
            for y, (_, _, F, _) in enumerate(use):
                for i in J.keys() & F.keys():
                    d = self._ulta_mass(i, F[i])
                    A[x][y] += sum(J[i][k] * d[k] for k in range(3))
        size = max([abs(A[x][x]) for x in range(n)] + [1e-300])
        for x in range(n):                             # Gauss, the greatest first; a row that says nothing new carries nothing
            p = max(range(x, n), key=lambda y: abs(A[y][x]))
            A[x], A[p] = A[p], A[x]
            if abs(A[x][x]) < 1e-11 * size:
                self.ek_se.add(use[x][0])
                A[x] = [0.0] * x + [1.0] + [0.0] * (n - x)
                continue
            for y in range(n):
                if y != x and A[y][x]:
                    k = A[y][x] / A[x][x]
                    A[y] = [u - k * v for u, v in zip(A[y], A[x])]
        return {use[x][0]: A[x][n] / A[x][x] for x in range(n)}

    def aage(self, S, t, h, roop) -> dict:
        """The state ``h`` seconds on, what holds staying as it is (RK4)."""
        def slope(state, at):
            a = self.hal(state, at, roop)["a"]
            return {i: state[i][3:] + a[i] for i in state}

        def on(k, w):
            return {i: [x + w * d for x, d in zip(S[i], k[i])] for i in S}
        k1 = slope(S, t)
        k2 = slope(on(k1, h / 2), t + h / 2)
        k3 = slope(on(k2, h / 2), t + h / 2)
        k4 = slope(on(k3, h), t + h * (1 - 1e-12))
        return {i: [x + h / 6 * (a + 2 * b + 2 * c + d) for x, a, b, c, d in zip(S[i], k1[i], k2[i], k3[i], k4[i])] for i in S}

    def seedha(self, S, roop) -> None:
        """What a long run adds up to in a cord or a hinge is put right: the state back on what holds it."""
        for r in self.rows(S):
            if r["id"] not in roop:
                continue
            w = {i: self._ulta_mass(i, j) for i, j in r["J"].items()}
            much = sum(sum(j[k] * w[i][k] for k in range(3)) for i, j in r["J"].items())
            if much and (abs(r["gap"]) > 1e-13 or abs(r["dar"]) > 1e-13) and abs(r["gap"]) < 1e-4:
                for i in w:
                    for k in range(3):
                        S[i][k] -= w[i][k] * r["gap"] / much
                        S[i][k + 3] -= w[i][k] * r["dar"] / much

    def dekho(self, S, t, roop) -> dict:
        """One moment as it is told: the state, every force with who and on whom at both its ends, and each acceleration."""
        got, out = self.hal(S, t, roop), []

        def pair(key, kism, b, a, f, arm):
            back = _jod(_jod(self.jagah(S, b), arm), self.jagah(S, a), -1)
            out.append({"id": key, "kism": kism, "kisne": a, "kispar": b, "v": f, "kahan": arm})
            out.append({"id": key, "kism": kism, "kisne": b, "kispar": a, "v": [-f[0], -f[1]], "kahan": back})
        for q, b, a, f, arm in got["laga"]:
            pair(q["id"], q["kism"], b, a, f, arm)
        hinge: dict = {}
        for r, how, N, T in got["chhua"]:
            q = r["q"]
            a, b = q["kisne"], q["kispar"]
            if r["kism"] == "dhuri":
                hinge.setdefault(q["id"], [q, [0.0, 0.0], r["arm"]])[1]["xy".index(r["id"][-1])] = N
            elif r["kism"] in ("rassi", "danda"):
                if "charkhi" in q:                     # each end is pulled towards its own pulley
                    for who, other in ((b, a), (a, b)):
                        if who in r["J"]:
                            j = r["J"][who]
                            out.append({"id": q["id"], "kism": r["kism"], "kisne": other, "kispar": who, "v": [N * j[0], N * j[1]], "kahan": [0.0, 0.0]})
                else:
                    j, arms = r["J"][b], r.get("arms")
                    pair(q["id"], r["kism"], b, a, [N * j[0], N * j[1]], arms[b] if arms else [0.0, 0.0])
                    if arms:
                        out[-1]["kahan"] = arms[a]
            else:
                n = r["n"]
                arm = r.get("arm") or [-n[0] * self.cheez[b].get("r", 0), -n[1] * self.cheez[b].get("r", 0)]
                if N > 0 or r["kism"] == "patri":
                    pair(q["id"], "normal", b, a, [N * n[0], N * n[1]], arm if r["kism"] != "patri" else [0.0, 0.0])
                if T:
                    pair(q["id"] + ".ragad", "ragad", b, a, [T * n[1], -T * n[0]], arm)
        for key, (q, f, arm) in hinge.items():
            pair(key, "dhuri", q["kispar"], q["kisne"], f, arm)
        return {"t": t, "S": S, "bal": [f for f in out if hypot(*f["v"]) > 1e-12], "a": got["a"], "roop": roop, "duniya": self, "had": got}


# ---- the run ---------------------------------------------------------------------------------------------------
def chalao(model: dict, *, baarik: int = 1, jaancho: bool = True) -> Chaal:
    """The model run from 0 to T. ``baarik``: how many times finer the steps are. A model that cannot run says why (``Galat``)."""
    if jaancho:
        wrong = dhancha(model)
        if wrong:
            raise Galat("; ".join(wrong[:6]))
    out, T = Chaal(model), float(model["T"])
    duniya = Duniya(deepcopy({k: model.get(k, []) for k in ("cheezein", "bal", "lagaav")}))
    S = {i: [float(v) for v in (*duniya.cheez[i]["jagah"], duniya.cheez[i].get("kon", 0), *duniya.cheez[i]["chaal"], duniya.cheez[i].get("ghoom", 0))] for i in duniya.chal}
    for r in duniya.rows(S):
        if r["ek"] and r["gap"] < -1e-6:
            raise Galat(f"{r['id']}: at the start {r['q']['kispar']} is already " + ("beyond the cord's length" if r["kism"] == "rassi" else f"inside {r['q']['kisne']}") + f" by {-r['gap']:.4g} m")
    rukaav = sorted({float(q["tak"]) for q in duniya.bal if q["kism"] == "dhakka" and q.get("tak", T) < T} |
                    {float(q["tak"]) for q in duniya.lagaav if q.get("tak", T) < T} |
                    {float(x["toot"]["pal"]) for x in duniya.cheez.values() if "pal" in x.get("toot", {}) and x["toot"]["pal"] < T}) + [T]
    t, h_max = 0.0, T / (KADAM * max(1, baarik))

    def likho(kya, kise, wajah="", **more):
        out.ghatna.append(dict({"t": t, "kya": kya, "kise": kise, "wajah": wajah}, **more))
        if len(out.ghatna) > GHATNA:
            raise Galat(f"more than {GHATNA} events by {t:.4g} s: something shakes without end")

    def takrao():
        """Every hit that is at this very moment, the hardest first, till nothing goes into anything."""
        for _ in range(400):
            rows = duniya.rows(S)
            r = min((r for r in rows if r["ek"] and r["gap"] <= CHHUA and r["dar"] < -THAMA), key=lambda r: r["dar"], default=None)
            if not r:
                return
            q, speed = r["q"], -r["dar"]
            e = r["e"] if speed * r["e"] > SO_GAYA else 0.0
            who, zor = q["kispar"], duniya.cheez[q["kispar"]].get("toot") or {}
            breaks = "had" in zor and duniya.cheez[q["kisne"]].get("thos") and speed >= zor["had"] and r["kism"] != "rassi"
            if breaks:
                e = min(e, sqrt(1 - zor["urja"]))
            held = [r] + [x for x in rows if not x["ek"] and x["J"].keys() & r["J"].keys()]
            before = {i: S[i][3:] for i in r["J"]}
            use = [(x["id"], x["J"], x["J"], x["dar"] * ((1 + e) if x is r else 1)) for x in held]
            lam = duniya._suljhao(use, {i: [0.0, 0.0, 0.0] for i in S})
            for x in held:
                for i, j in x["J"].items():
                    d = duniya._ulta_mass(i, j)
                    for k in range(3):
                        S[i][k + 3] += lam[x["id"]] * d[k]
            likho("kasi" if r["kism"] == "rassi" else "laga", who, q["id"], kisse=q["kisne"], tezi=speed, jhatka={i: [lam[r["id"]] * j[0], lam[r["id"]] * j[1]] for i, j in r["J"].items()},
                  pehle=before, baad={i: S[i][3:] for i in r["J"]})
            if breaks:
                n = r["n"]
                toot(who, _baayan(n), speed * sqrt(zor["urja"] / (zor["hissa"] * (1 - zor["hissa"]))), q["id"])
            elif e:
                likho("uchhla", who, q["id"])
            for i in r["J"]:
                if i in S and hypot(*S[i][3:5]) < THAMA and hypot(*before[i][:2]) > THAMA:
                    likho("ruka", i, q["id"])

    def toot(who, way, alag, wajah):
        """One thing becomes two pieces: its momentum shared by mass, and thrown apart along ``way`` with ``alag`` between them."""
        nonlocal duniya
        x, old = duniya.cheez[who], S.pop(who)
        z, way, cheez = x["toot"], _ek(way), {i: v for i, v in duniya.cheez.items() if i != who}      # the moments before it keep the whole thing
        for name, share, kick in zip(z["naam"], (z["hissa"], 1 - z["hissa"]), (1 - z["hissa"], -z["hissa"])):
            cheez[name] = {"mass": x["mass"] * share, "r": 0, "jagah": old[:2], "chaal": [0, 0], "se": who}
            S[name] = [old[0], old[1], 0.0, old[3] + kick * alag * way[0], old[4] + kick * alag * way[1], 0.0]
        r, new = x.get("r", 0), {"cheezein": cheez}
        for group in ("bal", "lagaav"):
            rows = getattr(duniya, group)
            new[group] = [q for q in rows if who not in (q["kispar"], q["kisne"])] + \
                [dict({k: v for k, v in q.items() if k != "uchhal"}, id=f"{q['id']}.{name}", kispar=name) for q in rows if q["kispar"] == who and q["kism"] in ("vazan", "hawa", "gravitation", "satah") for name in z["naam"]]
        if r:                                            # the pieces are points: they start where the thing touched, or at its middle
            for q in new["lagaav"]:
                if q["kism"] == "satah" and q["kispar"] in z["naam"]:
                    gap = _dot(_jod(S[q["kispar"]][:2], cheez[q["kisne"]].get("jagah", (0, 0)), -1), q["n"])
                    if gap <= r + CHHUA:
                        S[q["kispar"]][:2] = _jod(S[q["kispar"]][:2], q["n"], -gap)
        purani, duniya = duniya.lambai, Duniya(new)
        duniya.lambai = {k: v for k, v in purani.items()}
        likho("toota", who, wajah, tukde=list(z["naam"]))
    for r in duniya.rows(S):
        if r["ek"] and r["kism"] == "satah" and r["gap"] > CHHUA:
            likho("chhoota", r["q"]["kispar"], "shuru")
    phisle: dict = {}
    for _ in range(60 * KADAM * max(1, baarik)):
        takrao()
        got = duniya.hal(S, t)
        roop = got["roop"]
        now = {k: how for k, how in roop.items() if how in ("+", "-")}
        for k in now:
            if k not in phisle:
                likho("phisla", got["rows"][k]["q"]["kispar"], k)
        phisle = now
        out.pal.append(duniya.dekho({i: list(v) for i, v in S.items()}, t, roop))
        if t >= T - 1e-12:
            return out
        stop = next(x for x in rukaav if x > t + 1e-12)
        h = min(h_max, stop - t)
        S_new, found = duniya.aage(S, t, h, roop), None
        for key, f in _dekhte(duniya, S, S_new, t, h, roop, got):
            lo, hi = 0.0, h if found is None else found[1]
            if f(hi) >= 0:
                continue
            for _ in range(60):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if f(mid) >= 0 else (lo, mid)
                if hi - lo < 1e-14 * max(1.0, T):
                    break
            if hi > 1e-13:
                found = (key, hi)
        if found:
            h, S_new = found[1], duniya.aage(S, t, found[1], roop)
        S, t = S_new, t + h
        duniya.seedha(S, roop)
        if found:
            kya, k = found[0][:2]
            if kya == "mudi":
                axis = found[0][2]
                S[k][3 + axis] = 0.0
                likho("ruka" if hypot(*S[k][3:5]) < THAMA else "mudi", k, "xy"[axis])
            elif kya in ("dabi", "khuli"):
                likho(kya, next(q["kispar"] for q in duniya.bal if q["id"] == k), k)
            elif kya == "chhoota":
                likho("dheeli" if got["rows"][k]["kism"] == "rassi" else "chhoota", got["rows"][k]["q"]["kispar"], k)
            elif kya == "pakda":                          # the sliding has stopped at this moment: exactly none is left
                r = next(x for x in duniya.rows(S) if x["id"] == k)
                slip, w = duniya._phisal(S, r), {i: duniya._ulta_mass(i, j) for i, j in r["tan"].items()}
                much = sum(sum(j[n] * w[i][n] for n in range(3)) for i, j in r["tan"].items())
                for i in w:
                    for n in range(3):
                        S[i][n + 3] -= w[i][n] * slip / much
                likho("pakda", r["q"]["kispar"], k)
                if hypot(*S[r["q"]["kispar"]][3:5]) < THAMA:
                    likho("ruka", r["q"]["kispar"], k)
        if abs(t - stop) < 1e-12:
            t = stop
            for q in duniya.bal:
                if q["kism"] == "dhakka" and q.get("tak") == stop and q["kispar"] in S:
                    likho("chhoda", q["kispar"], q["id"])
            gaye = [q for q in duniya.lagaav if q.get("tak") == stop]
            if gaye:
                purani, duniya = duniya.lambai, Duniya({"cheezein": duniya.cheez, "bal": duniya.bal, "lagaav": [q for q in duniya.lagaav if q not in gaye]})
                duniya.lambai = dict(purani)
                for q in gaye:
                    likho("kati" if q["kism"] == "rassi" else "chhoota", q["kispar"], q["id"])
            for i in [i for i in S if duniya.cheez[i].get("toot", {}).get("pal") == stop]:
                z = duniya.cheez[i]["toot"]
                mass = duniya.m[i]
                toot(i, z["disha"], sqrt(2 * z["urja"] / (mass * z["hissa"] * (1 - z["hissa"]))), "pal")
    raise Galat("it did not reach T: too many small steps")


def _dekhte(duniya, S, S_new, t, h, roop, got) -> list:
    """What may happen inside this step, each as a number that falls below zero when it does: [(what, number after h seconds)]."""
    rows, out, new = got["rows"], [], {r["id"]: r for r in duniya.rows(S_new)}
    after = duniya.hal(S_new, t + h * (1 - 1e-12), roop)["lam"] if roop else {}
    row = lambda k, s: next(r for r in duniya.rows(duniya.aage(S, t, s, roop)) if r["id"] == k)
    lam = lambda s: duniya.hal(duniya.aage(S, t, s, roop), t + s * (1 - 1e-12), roop)["lam"]
    big = max([1.0] + [hypot(*x[3]) for x in got["laga"]])
    for k, r in rows.items():
        if r["ek"] and k not in roop:
            if new[k]["gap"] < -1e-12:
                out.append((("laga", k), lambda s, k=k: row(k, s)["gap"] + 1e-13))
            elif r["dar"] < 0 < new[k]["dar"] and min(r["gap"], new[k]["gap"]) < abs(r["dar"]) * h:      # it came near and went away inside one step: did it touch?
                lo, hi = 0.0, h
                for _ in range(40):
                    mid = (lo + hi) / 2
                    lo, hi = (mid, hi) if row(k, mid)["dar"] < 0 else (lo, mid)
                if row(k, hi)["gap"] < 0:
                    out.append((("laga", k), lambda s, k=k, hi=hi: row(k, min(s, hi))["gap"] + 1e-13))
        elif r["ek"] and after.get(k, 0) < -1e-9 * big:
            out.append((("chhoota", k), lambda s, k=k: lam(s)[k] + 1e-9 * big))
        how = roop.get(k)
        if how in ("+", "-"):
            sign = 1 if how == "+" else -1
            if abs(duniya._phisal(S, r)) > THAMA and sign * duniya._phisal(S_new, new[k]) < 0:
                out.append((("pakda", k), lambda s, k=k, sign=sign: sign * duniya._phisal(duniya.aage(S, t, s, roop), row(k, s))))
        elif how == "ruka":
            room = lambda L, k=k: rows[k]["q"].get("pakad", 0) * L[k] - abs(L[k + "|pakad"]) + 2e-9 * big
            if room(after) < 0:
                out.append((("phisalne wala", k), lambda s, room=room: room(lam(s))))
    for q in duniya.bal:                                  # a bumper begins or ends its push
        if q.get("sirf_dabe") and q["kispar"] in S:
            left = lambda state, q=q: hypot(*_jod(duniya.jagah(state, q["kispar"]), duniya.jagah(state, q["kisne"]), -1)) - q["lambai"]
            sign = 1 if left(S) > 0 else -1
            if sign * left(S_new) < 0:
                out.append((("dabi" if sign > 0 else "khuli", q["id"]), lambda s, left=left, sign=sign: sign * left(duniya.aage(S, t, s, roop))))
    for i in S:
        for axis in (0, 1):
            v = S[i][3 + axis]
            if abs(v) > THAMA and v * S_new[i][3 + axis] < 0:
                sign = 1 if v > 0 else -1
                out.append((("mudi", i, axis), lambda s, i=i, axis=axis, sign=sign: sign * duniya.aage(S, t, s, roop)[i][3 + axis]))
    return out


# ---- what is asked of it ---------------------------------------------------------------------------------------
PUCH = {"jagah": "m", "chaal": "m/s", "tezi": "m/s", "tvaran": "m/s²", "bal": "N", "kul_bal": "N", "momentum": "kg m/s", "gati_urja": "J", "sthiti_urja": "J",
        "kaam": "J", "rasta": "m", "doori": "m", "kon": "rad", "ghoom": "rad/s"}


def nikalo(chaal: Chaal, puch: dict) -> dict:
    """One question: {"kya": what of ``PUCH``, "kiska": a thing (or a list: a system), "t"}, with "disha" ("x", "y" or a
    direction), "kaunsa" (a force's id, or "" for all of one ``kism``), "se" (measured from this thing, or this number); or
    {"kab": an event, "kiska", "ginti"}: when. {"value", "ikai"}; a vector without a direction is [right, up]."""
    if "kab" in puch:
        hits = [g for g in chaal.ghatna if g["kya"] == puch["kab"] and puch.get("kiska") in (None, g["kise"])]
        n = int(puch.get("ginti", 1))
        if len(hits) < n:
            raise Galat(f"{puch['kab']!r} of {puch.get('kiska') or 'anything'} happened {len(hits)} times, not {n} (what happened: {', '.join(sorted({g['kya'] for g in chaal.ghatna})) or 'nothing'})")
        return {"value": hits[n - 1]["t"], "ikai": "s", "ghatna": hits[n - 1]}
    kya, kiska = puch.get("kya"), puch.get("kiska")
    if kya not in PUCH:
        raise Galat(f"kya: one of {', '.join(PUCH)}, not {kya!r}")
    system = list(kiska) if isinstance(kiska, (list, tuple)) else [kiska]
    if not _number(puch.get("t")):
        raise Galat("t: at which moment?")
    now = chaal.kis_pal(float(puch["t"]))
    duniya, S = now["duniya"], now["S"]
    gone = [i for i in system if i not in duniya.cheez]
    if gone:
        raise Galat(f"{', '.join(map(str, gone))}: not there at {puch['t']:g} s (there: {', '.join(duniya.cheez)})")

    def told(v):
        way = puch.get("disha")
        if way is None:
            return [float(v[0]), float(v[1])]
        return float(v["xy".index(way)] if way in ("x", "y") else _dot(v, _ek(way)))
    base = puch.get("se")
    origin = duniya.jagah(S, base) if base in duniya.cheez else [0.0, float(base)] if _number(base) else [0.0, 0.0]
    one = system[0]
    if kya == "jagah":
        v = told(_jod(duniya.jagah(S, one), origin, -1))
    elif kya == "chaal":
        v = told(_jod(duniya.gati(S, one), duniya.gati(S, base) if base in duniya.cheez else (0, 0), -1))
    elif kya == "tezi":
        v = hypot(*duniya.gati(S, one))
    elif kya == "tvaran":
        v = told(now["a"].get(one, (0, 0, 0)))
    elif kya in ("bal", "kul_bal"):
        got = [f for f in now["bal"] if f["kispar"] in system and (kya == "kul_bal" and f["kisne"] not in system or kya == "bal" and puch.get("kaunsa") in (f["id"], f["kism"]))]
        if kya == "bal" and puch.get("kaunsa") not in {q["id"] for q in duniya.bal + duniya.lagaav} | {q["id"] + ".ragad" for q in duniya.lagaav} | {"normal", "ragad"} | set(BAL) | set(LAGAAV):
            raise Galat(f"kaunsa: {puch.get('kaunsa')!r} is no force here (on {one} now: {', '.join(sorted({f['id'] for f in now['bal'] if f['kispar'] == one})) or 'none'})")
        v = told([sum(f["v"][k] for f in got) for k in (0, 1)])
    elif kya == "momentum":
        v = told([sum(duniya.m[i] * S[i][3 + k] for i in system if i in S) for k in (0, 1)])
    elif kya == "gati_urja":
        v = _gati_urja(now, system)
    elif kya == "sthiti_urja":
        v = _sthiti_urja(now, system, origin)
    elif kya == "kaam":
        v = _kaam(chaal, one, puch.get("kaunsa"), float(puch["t"]), float(puch.get("t_se", 0)))
    elif kya == "rasta":
        v = _rasta(chaal, one, float(puch["t"]), float(puch.get("t_se", 0)))
    elif kya == "doori":
        v = hypot(*_jod(duniya.jagah(S, one), origin, -1))
    else:
        v = S[one][2 if kya == "kon" else 5] if one in S else 0.0
    return {"value": v, "ikai": PUCH[kya]}


def _gati_urja(now, system) -> float:
    d, S = now["duniya"], now["S"]
    return sum(0.5 * d.m[i] * _dot(S[i][3:5], S[i][3:5]) + 0.5 * d.I[i] * S[i][5] ** 2 for i in system if i in S)


def _sthiti_urja(now, system, origin=(0.0, 0.0)) -> float:
    d, S, out = now["duniya"], now["S"], 0.0
    for q in d.bal:
        if q["kispar"] not in system or q["kispar"] not in S:
            continue
        at = _jod(d.jagah(S, q["kispar"]), origin, -1)
        if q["kism"] == "vazan":
            out -= d.m[q["kispar"]] * _dot(q["g"], at)
        elif q["kism"] in ("spring", "gravitation"):
            far = hypot(*_jod(d.jagah(S, q["kispar"]), d.jagah(S, q["kisne"]), -1))
            if q.get("sirf_dabe") and far >= q["lambai"]:
                continue
            out += 0.5 * q["k"] * (far - q["lambai"]) ** 2 if q["kism"] == "spring" else -q["mu"] * d.m[q["kispar"]] / far
    return out


def _tukdon_par(chaal, t, t_se, f) -> float:
    """A rate added up from t_se to t, step by step (Simpson's rule on each)."""
    marks = [t_se] + [p["t"] for p in chaal.pal if t_se < p["t"] < t] + [t]
    out = 0.0
    for a, b in zip(marks, marks[1:]):
        if b - a > 1e-13:
            left = chaal.kis_pal(a)
            step = lambda s: left["duniya"].dekho(left["duniya"].aage(left["S"], a, s, left["roop"]), a + s * (1 - 1e-12), left["roop"]) if s else left
            out += (b - a) / 6 * (f(left) + 4 * f(step((b - a) / 2)) + f(step(b - a)))
    return out


def _kaam(chaal, i, kaunsa, t, t_se) -> float:
    def power(now):
        S = now["S"].get(i)
        got = [g for g in now["bal"] if g["kispar"] == i and (kaunsa in (None, "") or kaunsa in (g["id"], g["kism"]))]
        return sum(_dot(g["v"], S[3:5]) + S[5] * (g["kahan"][0] * g["v"][1] - g["kahan"][1] * g["v"][0]) for g in got) if S else 0.0
    return _tukdon_par(chaal, t, t_se, power)


def _rasta(chaal, i, t, t_se) -> float:
    return _tukdon_par(chaal, t, t_se, lambda now: hypot(*now["S"][i][3:5]) if i in now["S"] else 0.0)


def agar(model: dict, bina=(), badlo: dict | None = None) -> dict:
    """What if: the model run without some forces, touches or things (``bina``: their ids), or with some numbers changed
    (``badlo``: {"bal.w.g.1": -1.6}). {"chaal", "nahi_hua": events that no longer happen, "naya_hua"}: worked out, never written."""
    other = deepcopy(model)
    unknown = [i for i in bina if i not in other["cheezein"] and all(i != q.get("id") for g in ("bal", "lagaav") for q in other.get(g, []))]
    if unknown:
        raise Galat(f"bina: {', '.join(unknown)}: nothing here has that id")
    other["cheezein"] = {i: x for i, x in other["cheezein"].items() if i not in bina}
    for g in ("bal", "lagaav"):
        other[g] = [q for q in other.get(g, []) if q["id"] not in bina and q["kisne"] not in bina and q["kispar"] not in bina]
    for path, v in (badlo or {}).items():
        _padho(other, path)
        *way, last = path.split(".")
        at = other
        for key in way:
            at = next((x for x in at if isinstance(x, dict) and x.get("id") == key), None) or at[int(key)] if isinstance(at, list) else at[key]
        at[int(last) if isinstance(at, list) else last] = v
    was, now = chalao(model), chalao(other)
    def ginti(c):
        out: dict = {}
        for g in c.ghatna:
            out[g["kya"], g["kise"]] = out.get((g["kya"], g["kise"]), 0) + 1
        return out
    a, b = ginti(was), ginti(now)
    return {"chaal": now, "nahi_hua": sorted(k for k in a if a[k] > b.get(k, 0)), "naya_hua": sorted(k for k in b if b[k] > a.get(k, 0))}


def likh_sakte(model: dict, puch: dict) -> bool:
    """Whether this number may be written on the learner's screen: not when it changes as a chosen number (``chuna``) is changed.
    Found by changing each a little and asking again, so a mass that cancels out does not stop anything."""
    def ask(m):
        try:
            v = nikalo(chalao(m), puch)["value"]
        except Galat:
            return None
        return v if isinstance(v, list) else [v]
    was = ask(model)
    if was is None:
        return False
    for path in model.get("chuna") or []:
        v = _padho(model, path)
        for k in (1.07, 0.94):
            other = ask(agar_model(model, path, v * k if v else 0.05))
            if other is None or any(abs(x - y) > 1e-6 * max(1.0, abs(x)) for x, y in zip(was, other)):
                return False
    return True


def agar_model(model: dict, path: str, v: float) -> dict:
    other = deepcopy(model)
    at, keys = other, path.split(".")
    for key in keys[:-1]:
        at = (next((x for x in at if isinstance(x, dict) and x.get("id") == key), None) or at[int(key)]) if isinstance(at, list) else at[key]
    at[int(keys[-1]) if isinstance(at, list) else keys[-1]] = v
    return other


# ---- is it true ------------------------------------------------------------------------------------------------
def jaanch(model: dict) -> list:
    """Every way this model cannot be true: its data first, then a run held to what is always so. No answer is written anywhere."""
    out = dhancha(model)
    if out:
        return out
    try:
        chaal = chalao(model, jaancho=False)
        out = sach(chaal)
        fine, last = chalao(model, baarik=2, jaancho=False).pal[-1]["S"], chaal.pal[-1]["S"]
    except (Galat, ZeroDivisionError, OverflowError) as exc:
        return [f"it cannot run: {exc}"]
    span = max([1e-3] + [abs(v) for p in chaal.pal[:: max(1, len(chaal.pal) // 50)] for s in p["S"].values() for v in s[:2]])
    if fine.keys() != last.keys() or any(abs(a - b) > 5e-3 * span for i in last for a, b in zip(last[i][:2], fine[i][:2])):
        out.append("a finer step gives another answer: this motion is too sudden for the model")
    return out


def sach(chaal: Chaal) -> list:
    """What must hold at every step of a run, whoever made it: [sentences]."""
    out, seen = [], set()

    def say(key, text):
        if key not in seen:
            seen.add(key)
            out.append(text)
    begin = None
    for p in chaal.pal:
        d, S, t = p["duniya"], p["S"], p["t"]
        mx = max([1.0] + [hypot(*f["v"]) for f in p["bal"]])
        for f in p["bal"]:                               # both ends, equal and opposite, on two things
            if f["kism"] not in ("rassi",) and not any(g["id"] == f["id"] and g["kispar"] == f["kisne"] and g["kisne"] == f["kispar"] and hypot(*_jod(f["v"], g["v"])) < 1e-7 * mx for g in p["bal"]):
                say(("jodi", f["id"]), f"{t:.3g} s: {f['id']} on {f['kispar']} has no equal and opposite force on {f['kisne']}")
        for i, s in S.items():
            got = [sum(f["v"][k] for f in p["bal"] if f["kispar"] == i) for k in (0, 1)]
            if any(abs(got[k] - d.m[i] * p["a"][i][k]) > 1e-6 * mx for k in (0, 1)):
                say(("f=ma", i), f"{t:.3g} s: the forces on {i} do not add up to its mass times its acceleration")
            if d.I[i]:
                turn = sum(f["kahan"][0] * f["v"][1] - f["kahan"][1] * f["v"][0] for f in p["bal"] if f["kispar"] == i)
                if abs(turn - d.I[i] * p["a"][i][2]) > 1e-6 * mx * max(1.0, d.cheez[i].get("r", 0)):
                    say(("torque", i), f"{t:.3g} s: the torques on {i} do not add up to its turning")
        for k in p["had"]["ek_se"]:
            say(("ek se", k), f"{k}: how much it pushes cannot be told apart from another touch or hold beside it: one of them is not needed")
        for r in d.rows(S):
            q = r["q"]
            if r["ek"] and r["gap"] < -1e-6:
                say(("andar", r["id"]), f"{t:.3g} s: {q['kispar']} is {-r['gap']:.3g} m " + ("beyond its cord" if r["kism"] == "rassi" else f"inside {q['kisne']}"))
            N = p["had"]["lam"].get(r["id"], 0.0)
            if r["ek"] and N < -1e-6 * mx:
                say(("kheencha", r["id"]), f"{t:.3g} s: {r['id']} " + ("pushes, and a cord only pulls" if r["kism"] == "rassi" else "pulls, and a surface only pushes"))
            if "tan" in r:
                T = sum(_dot(f["v"], [q["n"][1], -q["n"][0]]) for f in p["bal"] if f["id"] == r["id"] + ".ragad" and f["kispar"] == q["kispar"])
                slip = d._phisal(S, r)
                if abs(T) > max(q.get("pakad", 0), q.get("ghisav", 0)) * max(N, 0) + 1e-6 * mx:
                    say(("had", r["id"]), f"{t:.3g} s: the friction of {r['id']} is more than its hold")
                if abs(slip) > 1e-5 and T * slip > 1e-9 * mx:
                    say(("ulti", r["id"]), f"{t:.3g} s: the friction of {r['id']} helps the sliding")
        pushed = any(q["kism"] == "dhakka" and t < q.get("tak", 1e30) - 1e-12 and q["kispar"] in S for q in d.bal) or any(q["kism"] == "hawa" and any(q.get("hawa", (0, 0))) for q in d.bal)
        whole = _gati_urja(p, S) + _sthiti_urja(p, S)
        throws = any("pal" in x.get("toot", {}) for x in chaal.model["cheezein"].values())
        if pushed or throws:
            begin = None
        elif begin is None or whole < begin:
            begin = whole
        elif whole > begin + 1e-5 * max(1.0, abs(begin), _gati_urja(p, S)):
            say("urja", f"{t:.3g} s: the energy has risen by {whole - begin:.3g} J and nothing gave it")
    for g in chaal.ghatna:                               # a hit: nothing is lost of the two things' momentum, and no energy is made
        if g["kya"] in ("laga", "kasi") and len(g["pehle"]) == 2:
            d = next(p for p in reversed(chaal.pal) if p["t"] <= g["t"] + 1e-12)["duniya"]
            ids = [i for i in g["pehle"] if i in d.m]
            for k in (0, 1):
                was, now = (sum(d.m[i] * g[w][i][k] for i in ids) for w in ("pehle", "baad"))
                if len(ids) == 2 and abs(was - now) > 1e-7 * max(1.0, abs(was)):
                    say(("p", g["t"]), f"{g['t']:.3g} s: the hit changed the total momentum")
    for i, x in chaal.model["cheezein"].items():         # the pieces weigh what the thing weighed
        if "toot" in x and any(g["kya"] == "toota" and g["kise"] == i for g in chaal.ghatna):
            d = chaal.pal[-1]["duniya"]
            if abs(sum(d.m.get(n, 0) for n in x["toot"]["naam"]) - x["mass"]) > 1e-9 * x["mass"]:
                say(("mass", i), f"the pieces of {i} do not weigh what it weighed")
    return out


def puchne_ke_tareeke(model: dict) -> str:
    """The same in words, for the writer who asks it: the things, the forces, what is asked and what happens in it."""
    try:
        happened = ", ".join(dict.fromkeys(f"{g['kya']} ({g['kise']})" for g in chalao(model).ghatna)) or "nothing"
    except Galat as exc:
        happened = f"it cannot run: {exc}"
    ids = ", ".join(q["id"] for g in ("bal", "lagaav") for q in model.get(g, []))
    return (f"things: {', '.join(model.get('cheezein') or {})}. forces and touches: {ids}. It runs {model.get('T')} s from {model.get('kahan_se')}.\n"
            f'ask {{"bal": {{"kya": {" | ".join(PUCH)}, "kiska": a thing or a list, "t": seconds, "disha": "x" | "y", "kaunsa": a force, "se": from where}}}}\n'
            f'or {{"bal": {{"kab": an event, "kiska": a thing, "ginti": which time}}}}. What happens in it: {happened}.')
