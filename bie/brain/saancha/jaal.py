"""Jaal: one thing made of many pieces, each of which knows only its neighbours (29 December 2026).

BIE could move a thing (``gati``, ``bal``) and carry a stock from one vessel to another (``dhaara``). It could not show what
happens INSIDE one thing: a pulse going along a string while every bit of the string stays where it is, a push going through
air, heat walking down a rod, a bar that comes back, then does not, then breaks, a sea wave that slows and rises as the water
gets shallow. Here the thing is cut into pieces and each piece only pulls, pushes or warms the next. As data (SI units):

- ``hisse``: the stretches of the thing, left to right, each with ``tak`` (where it ends, m) and what it is made of. The names of
  the measures say which law holds (``KAANOON``); no formula and no speed is ever written:
  a string ``tanaav`` N and ``bhaar_m`` kg/m (or ``bhaar`` kg for the whole thing); air ``dabaav`` Pa, ``gamma``, ``ghanatva`` kg/m3;
  a solid bar ``Y`` and ``ghanatva``; rock or a liquid ``B`` and ``ghanatva``; its sideways hold ``G`` (0 in a liquid); water
  whose wave is long ``gehrai`` m (one number, or [[x, depth], ...]) and ``g``; heat ``K``, ``area``, ``garmi_m3`` J/m3/K; a dye
  ``phail`` m2/s; a loaded bar ``Y`` or ``curve`` [[strain, stress], ...] with ``area``; growth ``badhna`` 1/s;
- ``sire``: the two ends: ``dhakka`` (moved by ``kitna`` m, once for ``der`` s, or again and again at ``baar`` Hz), ``bandha`` (held,
  at ``kitna`` for heat), ``khula``, ``sokhta`` (nothing comes back), ``gol`` (both: a ring);
- ``shuru``: how it begins: still (``kitna``: at which level), or ``points`` [[x, how much], ...];
- ``bhaar_pal``: for a loaded bar, [[t, N], ...]; ``nishaan``: places to watch, {"sunehra": 0.36}; ``T``: how long, s;
- ``chuna``: the paths of the numbers BIE chose; ``gawaah``: a reading the source gives, asked and answered (as in ``dhaara``).

How it is worked out. For a wave the pieces are not equal in length: each is as long as the wave goes in one step, so that in
one step every piece hands on to its neighbour exactly what came to it. Newton's law for the piece is then met without error,
however few pieces there are, and nothing ripples behind a pulse. Where two stuffs meet, the same rule for one shared piece
sends part on and part back. The speed is what comes out when two watchers note the time. For heat and dye every piece gives
its neighbour what the difference asks, and each step solves them all together. A loaded bar carries one force from end to
end, so each stretch answers by its own curve; past the bend it keeps what it gained, past the end of the curve it parts.
Water does not squeeze: where its columns come nearer the surface must rise. So one number, how far the columns went, gives
the height too, and a bit of water goes round and comes back.

``chalao`` runs it, ``nikalo`` answers what a film, a graph, a game and notes ask, ``sur`` finds its own tones another way (no
run at all), ``jaanch`` says every way it cannot be true, ``agar`` changes it, ``sawaal`` asks what a change would do and takes the
answer from the second run, ``likh_sakte`` says whether a number may be on the learner's screen. Nothing here knows a subject.
No AI is asked.

The idea of one net of neighbours for all of these, and of asking a child about a change and running it, came from the
fifteenth task of another AI (GPT-6.3 Astra), read, run and checked by Claude; the code and its method are BIE's own (its engine
stepped equal pieces and halved them until the answer stood still). That the sea wave comes out of the same net is Claude's.
"""
from __future__ import annotations

from bisect import bisect_right
from copy import deepcopy
from math import cos, isfinite, pi, sin, sqrt

SCHEMA = "bie.jaal/1"
KAANOON = {                     # what is given -> the law; a stretch gives exactly one of these
    "taar": ("tanaav", "bhaar_m"), "hawa": ("dabaav", "gamma", "ghanatva"), "chhad": ("Y", "ghanatva"), "bhara": ("B", "ghanatva"),
    "khisak": ("G", "ghanatva"), "paani": ("gehrai", "g"), "garmi": ("K", "area", "garmi_m3"), "phailaav": ("phail",),
    "kheench": ("Y", "area"), "kheench_curve": ("curve", "area"), "badhat": ("badhna",)}
KISM = {"taar": "lehar", "hawa": "lehar", "chhad": "lehar", "bhara": "lehar", "khisak": "lehar", "paani": "lehar",
        "garmi": "behav", "phailaav": "behav", "kheench": "bhaar", "kheench_curve": "bhaar", "badhat": "badhat"}
SAATH = {"hawa", "chhad", "bhara", "paani", "kheench", "kheench_curve", "badhat"}      # its pieces go along the thing; a string's and a shear's across it
SIRE = {"dhakka", "bandha", "khula", "sokhta", "gol"}
PUCH = {"jagah": "m", "chaal": "m/s", "khinchaav": "", "zor": "", "satah": "m", "matra": "", "bahaav": "W", "raftaar": "m/s",
        "pahunch": "s", "sabse": "", "lambai": "m", "badha": "m", "bacha": "m", "toota": "s", "sur": "Hz", "urja": ""}
KHAANE = {"schema", "id", "heading", "naam", "T", "kahan_se", "hisse", "bhaar", "sire", "shuru", "bhaar_pal", "nishaan", "chuna", "gawaah", "note"}
NAAP = {k for row in KAANOON.values() for k in row}
KAM, ZYADA = 160, 4000                         # the fewest pieces in a wave, and the most
PAAS = 0.003                                   # how far a stretch's own speed may be off so that all share one step
FRAME = 600                                    # moments of a slow run


class Galat(ValueError):
    """The model cannot run, and why."""


def _n(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool) and isfinite(v)


def _line(points, x):
    """The value at x of [[x, y], ...], straight between, flat outside."""
    if x <= points[0][0]:
        return float(points[0][1])
    for (a, p), (b, q) in zip(points, points[1:]):
        if x <= b:
            return p + (q - p) * (x - a) / (b - a)
    return float(points[-1][1])


def kaanoon(hissa: dict) -> str:
    """Which law this stretch gives the measures of; "" when none or more than one."""
    has = {k for k in NAAP if k in hissa}
    hits = [n for n, need in KAANOON.items() if has == set(need)]
    return hits[0] if len(hits) == 1 else ""


# ---- what is written -------------------------------------------------------------------------------------------
def dhancha(model: dict) -> list:
    """What is missing or cannot be, a sentence each: which field, in what, and what is needed."""
    if not isinstance(model, dict):
        return ["the model is not a JSON object"]
    out = [] if model.get("schema") == SCHEMA else [f"schema: {SCHEMA}, not {model.get('schema')!r}"]
    out += [f"{k}: no such field (there are: {', '.join(sorted(KHAANE))})" for k in sorted(set(model) - KHAANE)]
    if not (_n(model.get("T")) and model["T"] > 0):
        out.append("T: how long it runs, in seconds")
    if not str(model.get("kahan_se") or "").strip():
        out.append("kahan_se: from where the places and the shifts are measured")
    rows = model.get("hisse")
    if not isinstance(rows, list) or not rows or not all(isinstance(r, dict) for r in rows):
        return out + ["hisse: the stretches of the thing, left to right, each an object"]
    laws, end = [], 0.0
    for i, r in enumerate(rows):
        who = f"hisse {r.get('id') or i}"
        if not str(r.get("id") or "").strip():
            out.append(f"{who}: an id")
        if not (_n(r.get("tak")) and r["tak"] > end):
            out.append(f"{who}: tak: where it ends, in metres, beyond {end:g}")
        end = r["tak"] if _n(r.get("tak")) else end
        out += [f"{who}: {k}: no such field (measures: {', '.join(sorted(NAAP))})" for k in sorted(set(r) - NAAP - {"id", "naam", "tak", "srot"})]
        law = kaanoon(dict(r, bhaar_m=1) if "tanaav" in r and _n(model.get("bhaar")) and "bhaar_m" not in r else r)
        if not law:
            got = sorted(NAAP & set(r)) or ["nothing"]
            out.append(f"{who}: its measures ({', '.join(got)}) belong to no one law; give one of: " + "; ".join(" + ".join(v) for v in KAANOON.values()))
            continue
        laws.append(law)
        for k in NAAP & set(r):
            v = r[k]
            if k in ("gehrai", "curve") and isinstance(v, list):
                good = len(v) > 1 and all(isinstance(p, (list, tuple)) and len(p) == 2 and all(map(_n, p)) for p in v) and all(a[0] < b[0] for a, b in zip(v, v[1:]))
                if not good or k == "gehrai" and any(p[1] <= 0 for p in v):
                    out.append(f"{who}: {k}: points [[a, b], ...] with a growing" + (" and every depth above zero" if k == "gehrai" else ""))
                elif k == "curve" and (list(v[0]) != [0, 0] or any(b[1] < a[1] for a, b in zip(v, v[1:]))):
                    out.append(f"{who}: curve: strain and stress from [0, 0], the stress never less than before (it breaks at the last point)")
            elif not _n(v) or v < 0 or v == 0 and k not in ("G", "badhna"):
                out.append(f"{who}: {k}: a number above zero" + (" (0: it has no sideways hold)" if k == "G" else ""))
    kinds = {KISM[x] for x in laws}
    if len(kinds) > 1:
        out.append(f"hisse: one run is of one kind, not {' and '.join(sorted(kinds))}")
    if "paani" in laws and set(laws) != {"paani"} or len({x in SAATH for x in laws}) > 1:
        out.append("hisse: the pieces of one run move the same way: all across, all along, or all water")
    if _n(model.get("bhaar")) and laws and laws[0] == "taar":
        said = sum(r["bhaar_m"] * (r["tak"] - a["tak"] if a else r["tak"]) for a, r in zip([None] + rows, rows) if _n(r.get("bhaar_m")) and _n(r.get("tak")))
        if all("bhaar_m" in r for r in rows) and abs(said - model["bhaar"]) > 1e-3 * model["bhaar"]:
            out.append(f"bhaar: the whole weighs {model['bhaar']:g} kg, its stretches add up to {said:g} kg")
    kind = next(iter(kinds), "")
    if kind in ("lehar", "behav"):
        ends = model.get("sire")
        if not isinstance(ends, list) or len(ends) != 2 or not all(isinstance(e, dict) for e in ends):
            out.append("sire: the two ends, left and right")
        else:
            for name, e in zip(("left", "right"), ends):
                kya = e.get("kya")
                if not isinstance(kya, str) or kya not in SIRE:
                    out.append(f"sire {name}: kya: one of {', '.join(sorted(SIRE))}, not {kya!r}")
                elif kind == "behav" and kya not in ("bandha", "khula"):
                    out.append(f"sire {name}: for heat or dye an end is bandha (held at kitna) or khula (nothing passes)")
                elif kind == "behav" and kya == "bandha" and not _n(e.get("kitna")):
                    out.append(f"sire {name}: kitna: at which level it is held")
                elif kya == "dhakka" and (not _n(e.get("kitna")) or not e["kitna"] or sum(k in e for k in ("der", "baar")) != 1 or not all(_n(e[k]) and e[k] > 0 for k in ("der", "baar") if k in e)):
                    out.append(f"sire {name}: a dhakka says kitna (m) and either der (s: one push) or baar (Hz: again and again)")
            if sum(e.get("kya") == "gol" for e in ends) == 1:
                out.append("sire: a ring has gol at both ends")
    if kind == "bhaar":
        load = model.get("bhaar_pal")
        if not isinstance(load, list) or len(load) < 2 or not all(isinstance(p, (list, tuple)) and len(p) == 2 and all(map(_n, p)) for p in load) or not all(a[0] < b[0] for a, b in zip(load, load[1:])):
            out.append("bhaar_pal: the load through time, [[t, N], ...]")
    start = model.get("shuru") or {}
    pts = start.get("points") if isinstance(start, dict) else 0
    if not isinstance(start, dict) or set(start) - {"kitna", "points"} or pts is not None and (not isinstance(pts, list) or len(pts) < 2 or not all(isinstance(p, (list, tuple)) and len(p) == 2 and all(map(_n, p)) for p in pts) or not all(a[0] < b[0] for a, b in zip(pts, pts[1:]))):
        out.append("shuru: {} (still), {\"kitna\": level} or {\"points\": [[x, how much], ...]}")
    if kind == "lehar" and isinstance(model.get("sire"), list) and pts is None and not any(isinstance(e, dict) and e.get("kya") == "dhakka" for e in model["sire"]):
        out.append("nothing starts it: a dhakka at an end, or shuru with points")
    marks = model.get("nishaan") or {}
    if not isinstance(marks, dict) or not all(_n(v) and 0 <= v <= end for v in marks.values()):
        out.append(f"nishaan: places inside the thing, {{\"name\": metres from 0 to {end:g}}}")
    out += [f"{k}: a list" for k in ("gawaah", "chuna") if not isinstance(model.get(k) or [], list)]
    for row in model.get("gawaah") if isinstance(model.get("gawaah"), list) else []:
        if not isinstance(row, dict) or not isinstance(row.get("puch"), dict) or not _n(row.get("kitna")) or not str(row.get("srot") or "").strip():
            out.append("gawaah: {\"puch\": {the ask}, \"kitna\": what the source says, \"srot\": where}")
    for path in model.get("chuna") if isinstance(model.get("chuna"), list) else []:
        try:
            _padho(model, path)
        except Galat as exc:
            out.append(f"chuna: {exc}")
    return out


def _padho(model, path):
    here = model
    for key in str(path).split("."):
        try:
            here = here[int(key)] if isinstance(here, list) else here[key]
        except (KeyError, IndexError, ValueError, TypeError):
            raise Galat(f"{path}: not in the model") from None
    return here


# ---- cut it into pieces ----------------------------------------------------------------------------------------
class Tukde:
    """The pieces of a wave: ``x`` of every joint, ``z`` of every piece (how hard it is to move, sqrt(stiffness x mass): what it
    sends on and what it sends back), ``dt`` in which each hands on, and ``farq``: how far the worst stretch's speed is off."""

    def __init__(self, model):
        rows, a = model["hisse"], 0.0
        layers = []
        for r in rows:
            b = float(r["tak"])
            layers.append(self._layer(model, r, a, b))
            a = b
        moving = [w for w in layers if w["samay"]]
        if not moving:
            raise Galat("no stretch can carry a wave (G is 0 everywhere)")
        whole = sum(w["samay"] for w in moving)
        push = min([e["der"] for e in model["sire"] if e.get("der")] + [1 / e["baar"] for e in model["sire"] if e.get("baar")] or [whole])
        want = max(KAM, int(whole / push * 40) + 1)
        if want > ZYADA:
            raise Galat(f"the push is too short for a thing this long: it would take {want} pieces (most: {ZYADA})")
        best = None
        for n in range(want, min(2 * want, ZYADA) + 1):                   # one step shared by all the stretches, each cut into whole pieces
            dt = whole / n
            cut = [max(1, round(w["samay"] / dt)) for w in moving]
            off = max(abs(c * dt / w["samay"] - 1) for c, w in zip(cut, moving))
            if best is None or off < best[0] - 1e-12:
                best = (off, dt, cut)
            if off <= PAAS:
                break
        self.farq, self.dt, cut = best
        self.x, self.z, self.gehrai, k = [0.0], [], [], iter(cut)
        for w in layers:
            many = next(k) if w["samay"] else max(1, round((w["b"] - w["a"]) / (moving[0]["b"] - moving[0]["a"]) * cut[0]))
            for i in range(many):
                self.x.append(w["kahan"]((i + 1) / many))
                mid = w["kahan"]((i + 0.5) / many)
                self.z.append(w["z"](mid))
                self.gehrai.append(w["h"](mid) if w["h"] else 0.0)
        self.n = len(self.z)

    @staticmethod
    def _layer(model, r, a, b):
        law = kaanoon(r if "bhaar_m" in r or "tanaav" not in r else dict(r, bhaar_m=1))
        if law == "paani":
            deep = r["gehrai"] if isinstance(r["gehrai"], list) else [[a, r["gehrai"]], [b, r["gehrai"]]]
            h = lambda x: _line(deep, x)
            fine = 1 if len({p[1] for p in deep}) == 1 else 2000
            xs = [a + (b - a) * i / fine for i in range(fine + 1)]
            clock = [0.0]
            for p, q in zip(xs, xs[1:]):
                clock.append(clock[-1] + (q - p) / sqrt(r["g"] * h((p + q) / 2)))

            def kahan(part):                      # the place a wave has come to after this part of its time in the stretch
                t = part * clock[-1]
                i = min(max(bisect_right(clock, t) - 1, 0), fine - 1)
                return xs[i] + (xs[i + 1] - xs[i]) * (t - clock[i]) / (clock[i + 1] - clock[i])
            return {"a": a, "b": b, "samay": clock[-1], "z": lambda x: 1 / sqrt(r["g"] * h(x)), "h": h, "kahan": kahan}
        stiff = {"taar": lambda: r["tanaav"], "hawa": lambda: r["gamma"] * r["dabaav"], "chhad": lambda: r["Y"], "bhara": lambda: r["B"], "khisak": lambda: r["G"]}[law]()
        mass = r["ghanatva"] if law != "taar" else r["bhaar_m"] if "bhaar_m" in r else model["bhaar"] / model["hisse"][-1]["tak"]
        return {"a": a, "b": b, "samay": (b - a) / sqrt(stiff / mass) if stiff else 0.0, "z": lambda x: sqrt(stiff * mass), "h": None,
                "kahan": lambda part: a + (b - a) * part}


# ---- run it ----------------------------------------------------------------------------------------------------
class Chaal:
    """A run. ``x``: the joints; ``t``: the moments kept; ``u``: at each moment, each joint's shift (m), level, or place."""

    def __init__(self, model, kism, x, t, u, **aur):
        self.model, self.kism, self.x, self.t, self.u = model, kism, x, t, u
        self.__dict__.update(aur)

    def _kab(self, t):
        if not (_n(t) and self.t[0] - 1e-12 <= t <= self.t[-1] * (1 + 1e-9)):
            raise Galat(f"t = {t} is outside the run (0 to {self.t[-1]:g} s)")
        i = min(max(bisect_right(self.t, t) - 1, 0), len(self.t) - 2)
        return i, min(max((t - self.t[i]) / (self.t[i + 1] - self.t[i]), 0.0), 1.0)

    def _kahan(self, x):
        x = (self.model.get("nishaan") or {}).get(x, x)
        if not (_n(x) and 0 <= x <= self.x[-1] * (1 + 1e-9)):
            raise Galat(f"kahan: a place from 0 to {self.x[-1]:g} m or a nishaan ({', '.join(self.model.get('nishaan') or {}) or 'none'}), not {x!r}")
        i = min(max(bisect_right(self.x, x) - 1, 0), len(self.x) - 2)
        return i, (x - self.x[i]) / (self.x[i + 1] - self.x[i])

    def u_par(self, x, t):
        (i, a), (k, b) = self._kab(t), self._kahan(x)
        return sum(w * ((1 - b) * self.u[j][k] + b * self.u[j][k + 1]) for j, w in ((i, 1 - a), (i + 1, a)))

    def dhaal(self, x, t):
        """The slope along the thing: how much nearer or farther the neighbours are, by the piece at x and those beside it."""
        (i, a), (k, _) = self._kab(t), self._kahan(x)
        lo, hi = max(k - 1, 0), min(k + 2, len(self.x) - 1)
        return sum(w * (self.u[j][hi] - self.u[j][lo]) / (self.x[hi] - self.x[lo]) for j, w in ((i, 1 - a), (i + 1, a)))

    def samay_par(self, x):
        k, b = self._kahan(x)
        return [(1 - b) * row[k] + b * row[k + 1] for row in self.u]


def chalao(model: dict, *, jaancho: bool = True) -> Chaal:
    """The model, run. Galat with every sentence of ``dhancha`` when it is not whole."""
    if jaancho:
        out = dhancha(model)
        if out:
            raise Galat("; ".join(out))
    law = kaanoon(dict(model["hisse"][0], bhaar_m=1) if "tanaav" in model["hisse"][0] else model["hisse"][0])
    return {"lehar": _lehar, "behav": _behav, "bhaar": _bhaar, "badhat": _badhat}[KISM[law]](model)


def _push(e, t):
    if "baar" in e:
        return e["kitna"] * sin(2 * pi * e["baar"] * t)
    return e["kitna"] * sin(pi * t / e["der"]) ** 2 if 0 < t < e["der"] else 0.0


def _lehar(model) -> Chaal:
    g = Tukde(model)
    n, z, dt = g.n, g.z, g.dt
    left, right = model["sire"]
    ring = left["kya"] == "gol"
    steps = max(2, int(model["T"] / dt + 0.999999))
    if steps * n > 6_000_000:
        raise Galat(f"T: {steps} steps of {n} pieces is too long a run; make T shorter")
    pts = (model.get("shuru") or {}).get("points")
    deep = [g.gehrai[0]] + [(p + q) / 2 for p, q in zip(g.gehrai, g.gehrai[1:])] + [g.gehrai[-1]] if g.gehrai[0] else [1.0] * (n + 1)   # of water, what is handed on is width times depth
    now = [_line(pts, x) * h if pts else 0.0 for x, h in zip(g.x, deep)]
    if ring:
        now[n] = now[0]

    def ends(row, t, was, older):
        for e, j, near, k in ((left, 0, 1, 0), (right, n, n - 1, n - 1)):
            if e["kya"] == "dhakka":
                row[j] = _push(e, t) * deep[j]
            elif e["kya"] == "bandha":
                row[j] = 0.0
            elif e["kya"] == "sokhta":
                row[j] = was[near]
            elif e["kya"] == "khula":
                row[j] = 2 * was[near] - older[j] if z[k] else 0.0
    if not ring:
        for e, j in ((left, 0), (right, n)):
            if e["kya"] in ("bandha", "dhakka"):
                now[j] = 0.0
    on = [2 * z[j] / (z[j - 1] + z[j]) if z[j - 1] + z[j] else 0.0 for j in range(1, n)]            # what it takes from the right neighbour, and from the left
    back = [2 * z[j - 1] / (z[j - 1] + z[j]) if z[j - 1] + z[j] else 0.0 for j in range(1, n)]

    def step(was, older, t):
        row = [0.0] + [a * p + b * q - o if a or b else 0.0 for a, b, p, q, o in zip(on, back, was[2:], was, older[1:])] + [0.0]
        if ring:
            a = 2 / (z[0] + z[-1])
            row[0] = row[n] = a * (z[0] * was[1] + z[-1] * was[n - 1]) - older[0]
        else:
            ends(row, t, was, older)
        return row
    # it begins at rest: the moment before is the moment after, so half of what a step from "nothing before" would give
    first = [v / 2 for v in step(now, [0.0] * (n + 1), dt)]
    if not ring:
        ends(first, dt, now, [now[1] if left["kya"] == "khula" else 0.0] + [0.0] * (n - 1) + [now[n - 1] if right["kya"] == "khula" else 0.0])
        for e, j, near in ((left, 0, 1), (right, n, n - 1)):
            if e["kya"] == "sokhta":
                first[j] = (now[j] + now[near]) / 2
    rows = [now, first]
    for s in range(2, steps + 1):
        rows.append(step(rows[-1], rows[-2], s * dt))
    run = Chaal(model, "lehar", g.x, [s * dt for s in range(steps + 1)], rows, tukde=g, dt=dt)
    if g.gehrai[0]:                               # a column's own shift is what was moved over its depth
        run.beha = rows
        run.u = [[v / h for v, h in zip(row, deep)] for row in rows]
    return run


def _behav(model) -> Chaal:
    """Heat or dye: each piece gives its neighbour what the difference asks; all are solved together at every step (two half
    solves that never overshoot, however long the step)."""
    rows, L = model["hisse"], float(model["hisse"][-1]["tak"])
    x, give, hold, a = [0.0], [], [], 0.0
    for r in rows:
        many = max(8, round(80 * (r["tak"] - a) / L))
        dx = (r["tak"] - a) / many
        k, c = (r["K"] * r["area"], r["garmi_m3"] * r["area"]) if "K" in r else (r["phail"], 1.0)
        for i in range(many):
            x.append(a + (i + 1) * dx)
            give.append(k / dx)
            hold.append(c * dx)
        a = float(r["tak"])
    n = len(give)
    cap = [hold[0] / 2] + [(p + q) / 2 for p, q in zip(hold, hold[1:])] + [hold[-1] / 2]
    start = model.get("shuru") or {}
    u = [_line(start["points"], v) if start.get("points") else float(start.get("kitna") or 0) for v in x]
    ends = model["sire"]
    held = {j: float(e["kitna"]) for e, j in zip(ends, (0, n)) if e["kya"] == "bandha"}
    for j, v in held.items():
        u[j] = v

    def rate(u):
        flow = [g * (p - q) for g, p, q in zip(give, u, u[1:])]
        out = [(a - b) / c for a, b, c in zip([0.0] + flow, flow + [0.0], cap)]
        for j in held:
            out[j] = 0.0
        return out

    def solve(rhs, h):                            # (1 - h x rate) u = rhs, down and back up
        c, d = [0.0] * (n + 1), [0.0] * (n + 1)
        for j in range(n + 1):
            if j in held:
                d[j] = rhs[j]
                continue
            lo, hi = h * give[j - 1] / cap[j] if j else 0.0, h * give[j] / cap[j] if j < n else 0.0
            den = 1 + lo + hi - lo * (c[j - 1] if j else 0.0)
            c[j], d[j] = hi / den, (rhs[j] + lo * (d[j - 1] if j else 0.0)) / den
        for j in range(n - 1, -1, -1):
            d[j] += c[j] * d[j + 1]
        return d
    dt, out = model["T"] / FRAME, [u]
    y = 1 - 1 / sqrt(2)
    for _ in range(FRAME):
        one = solve(u, y * dt)
        k1 = rate(one)
        u = solve([v + (1 - y) * dt * k for v, k in zip(u, k1)], y * dt)
        out.append(u)
    return Chaal(model, "behav", x, [i * dt for i in range(FRAME + 1)], out, give=give, cap=cap)


def _curve(r):
    return [list(map(float, p)) for p in r["curve"]] if "curve" in r else None


def _bhaar(model) -> Chaal:
    """A bar loaded slowly: the same force everywhere, each stretch by its own curve. Let go, a stretch comes back along its
    first slope, so what it went past the bend stays. Past the last point of its curve it parts, and carries nothing more."""
    rows, load = model["hisse"], model["bhaar_pal"]
    dt = model["T"] / FRAME
    edge = [0.0] + [float(r["tak"]) for r in rows]
    x = [0.0]
    for a, b in zip(edge, edge[1:]):
        many = max(4, round(40 * (b - a) / edge[-1]))
        x += [a + (b - a) * (i + 1) / many for i in range(many)]
    top, stay = [0.0] * len(rows), [0.0] * len(rows)
    broke, u, forces, stays = None, [], [], []
    for s in range(FRAME + 1):
        F = _line(load, s * dt) if broke is None else 0.0
        strain = []
        for i, r in enumerate(rows):
            stress, c = F / r["area"], _curve(r)
            Y = c[1][1] / c[1][0] if c else r["Y"]
            if c and stress > top[i]:
                top[i] = stress
                if stress > c[-1][1] and (broke is None or stress / c[-1][1] > broke[2]):
                    broke = (i, s * dt, stress / c[-1][1])
                else:
                    stay[i] = max(stay[i], _line([[q, p] for p, q in _barhta(c)], stress) - stress / Y)
            strain.append(stress / Y + stay[i])
        if broke is not None and F:               # it parts now: the pull is gone from both sides
            F, strain = 0.0, list(stay)
        gap = 0.0
        if broke is not None:                     # the far side stays where the pull had brought it, less what it springs back
            gap = max(0.0, (u[-1][-1] if u else 0.0) - sum(e * (b - a) for e, a, b in zip(strain, edge, edge[1:])))
        row, at = [], (edge[broke[0]] + edge[broke[0] + 1]) / 2 if broke else None
        for v in x:
            move = sum(e * max(0.0, min(v, b) - a) for e, a, b in zip(strain, edge, edge[1:]))
            row.append(move + (gap if at is not None and v > at else 0.0))
        u.append(row)
        forces.append(F)
        stays.append(sum(e * (b - a) for e, a, b in zip(stay, edge, edge[1:])))
    return Chaal(model, "bhaar", x, [s * dt for s in range(FRAME + 1)], u, zor=forces, bacha=stays,
                 toota=None if broke is None else {"t": broke[1], "hissa": rows[broke[0]]["id"], "kahan": (edge[broke[0]] + edge[broke[0] + 1]) / 2})


def _barhta(c):
    """The curve with a flat run of stress tilted by a hair, so that a stress has one strain."""
    out = [c[0]]
    for p in c[1:]:
        out.append([p[0], max(p[1], out[-1][1] + 1e-9 * c[-1][1])])
    return out


def _badhat(model) -> Chaal:
    """Growth: nobody pulls; each piece grows by its own rate on what it has become."""
    from math import exp
    rows, L, dt = model["hisse"], float(model["hisse"][-1]["tak"]), model["T"] / FRAME
    x, rate, a = [0.0], [], 0.0
    for r in rows:
        many = max(4, round(40 * (r["tak"] - a) / L))
        x += [a + (r["tak"] - a) * (i + 1) / many for i in range(many)]
        rate += [r["badhna"]] * many
        a = float(r["tak"])
    u = []
    for s in range(FRAME + 1):
        row = [0.0]
        for p, q, k in zip(x, x[1:], rate):
            row.append(row[-1] + (q - p) * (exp(k * s * dt) - 1))
        u.append(row)
    return Chaal(model, "badhat", x, [s * dt for s in range(FRAME + 1)], u, dar=rate)


# ---- ask it ----------------------------------------------------------------------------------------------------
def _pahunch(chaal, x) -> float:
    """When it first comes to this place: half way up its first rise there."""
    y = [abs(v) for v in chaal.samay_par(x)]
    top = max(y)
    if top < 1e-6 * max(max(map(abs, row)) for row in chaal.u):
        raise Galat(f"nothing comes to {x} in this run")
    i = next(i for i in range(1, len(y)) if y[i] > 0.3 * top and (i + 1 == len(y) or y[i + 1] <= y[i]))
    if i + 1 == len(y):
        raise Galat(f"it is still rising at {x} when the run ends; make T longer")
    half = y[i] / 2
    j = next(j for j in range(i, 0, -1) if y[j - 1] < half <= y[j])
    return chaal.t[j - 1] + (half - y[j - 1]) / (y[j] - y[j - 1]) * (chaal.t[j] - chaal.t[j - 1])


def _hissa(model, x):
    return next((r for r in model["hisse"] if x <= r["tak"] * (1 + 1e-12)), model["hisse"][-1])


def nikalo(chaal: Chaal, puch: dict) -> dict:
    """One question: {"kya": what of ``PUCH``, "kahan": a place or a nishaan, "t"}. ``jagah`` is how far that bit is from its own place of
    rest, ``satah`` how high the water stands there, ``badha`` how much longer the whole is, ``bacha`` what of it stays; ``raftaar`` takes "se" and "tak" (two watchers and
    their clocks), ``sabse`` the greatest at a place ("t_se": from when; signed), ``sur`` "ginti" (the first tone, the second ...).
    {"value", "ikai"}."""
    kya, m = puch.get("kya"), chaal.model
    if kya not in PUCH:
        raise Galat(f"kya: one of {', '.join(PUCH)}, not {kya!r}")
    fit = {"satah": "beha" in chaal.__dict__, "matra": chaal.kism == "behav", "bahaav": chaal.kism == "behav", "raftaar": chaal.kism == "lehar", "pahunch": chaal.kism == "lehar",
           "sur": chaal.kism == "lehar", "urja": chaal.kism == "lehar", "jagah": chaal.kism != "behav", "lambai": chaal.kism in ("bhaar", "badhat"), "badha": chaal.kism in ("bhaar", "badhat"),
           "bacha": chaal.kism == "bhaar", "toota": chaal.kism == "bhaar", "khinchaav": chaal.kism != "behav"}
    if not fit.get(kya, True):
        raise Galat(f"{kya}: this run ({chaal.kism}) has no such thing")
    x, t = puch.get("kahan"), puch.get("t")
    if kya in ("jagah", "matra"):
        v = chaal.u_par(x, t)
    elif kya == "chaal":
        d = chaal.t[-1] / 2000 if chaal.kism != "lehar" else chaal.dt
        a, b = max(t - d, 0.0), min(t + d, chaal.t[-1])
        v = (chaal.u_par(x, b) - chaal.u_par(x, a)) / (b - a)
    elif kya == "khinchaav":
        v = chaal.dhaal(x, t)
    elif kya == "satah":                          # water does not squeeze: what a stretch lost in width it gained in height
        beha = Chaal(m, "lehar", chaal.x, chaal.t, chaal.beha)
        v = -beha.dhaal(x, t)
    elif kya == "zor":
        place = (m.get("nishaan") or {}).get(x, x)
        r = _hissa(m, place)
        if chaal.kism == "bhaar":
            i, a = chaal._kab(t)
            v = (1 - a) * chaal.zor[i] + a * chaal.zor[i + 1]
        elif chaal.kism == "lehar" and "gehrai" not in r:
            v = {"tanaav": lambda: r["tanaav"], "dabaav": lambda: r["gamma"] * r["dabaav"], "Y": lambda: r["Y"], "B": lambda: r["B"], "G": lambda: r["G"]}[next(k for k in ("tanaav", "dabaav", "Y", "B", "G") if k in r)]() * chaal.dhaal(x, t)
        else:
            raise Galat("zor: of a wave in a string, air or a solid, or of a loaded bar")
    elif kya == "bahaav":
        (i, a), (k, _) = chaal._kab(t), chaal._kahan(x)
        v = sum(w * chaal.give[k] * (chaal.u[j][k] - chaal.u[j][k + 1]) for j, w in ((i, 1 - a), (i + 1, a)))
    elif kya == "pahunch":
        v = _pahunch(chaal, x)
    elif kya == "raftaar":
        names = m.get("nishaan") or {}
        a, b = names.get(puch.get("se"), puch.get("se")), names.get(puch.get("tak"), puch.get("tak"))
        if not (_n(a) and _n(b) and a != b):
            raise Galat("raftaar: se and tak: two places")
        gap = _pahunch(chaal, b) - _pahunch(chaal, a)
        if not gap:
            raise Galat("raftaar: it comes to both places at once")
        v = (b - a) / gap
    elif kya == "sabse":
        y = [v for v, s in zip(chaal.samay_par(x), chaal.t) if s >= float(puch.get("t_se") or 0)]
        v = max(y, key=abs)
    elif kya in ("lambai", "badha"):
        v = chaal.u_par(chaal.x[-1], t) + (chaal.x[-1] if kya == "lambai" else 0.0)
    elif kya == "bacha":
        i, a = chaal._kab(t)
        v = (1 - a) * chaal.bacha[i] + a * chaal.bacha[i + 1]
    elif kya == "toota":
        if chaal.toota is None:
            raise Galat("toota: it does not break in this run")
        return {"value": chaal.toota["t"], "ikai": "s", **{k: chaal.toota[k] for k in ("hissa", "kahan")}}
    elif kya == "sur":
        v = sur(m, int(puch.get("ginti") or 1))
    else:
        i, _ = chaal._kab(t)
        v = _urja(chaal, i)
    return {"value": v, "ikai": PUCH[kya]}


def _urja(chaal, i) -> float:
    """What the wave holds between two steps: a piece's push onward and its push back, each by what it handed on."""
    p, q, z, dt = *(getattr(chaal, "beha", chaal.u)[k] for k in (i, i + 1)), chaal.tukde.z, chaal.dt
    return sum(w * ((q[j + 1] - p[j]) ** 2 + (q[j] - p[j + 1]) ** 2) for j, w in enumerate(z)) / (4 * dt)


def sur(model: dict, ginti: int = 1) -> float:
    """The thing's own tone (Hz), the ``ginti``-th, with no run: the pitch at which a swing begun at one end meets the other end's
    rule. A second witness: it shares nothing with ``chalao`` but the measures."""
    g = Tukde(model)
    ends = [e["kya"] for e in model["sire"]]
    if not set(ends) <= {"bandha", "khula", "dhakka"}:
        raise Galat("sur: of a thing with both ends held or open")
    parts, a = [], 0.0
    for r in model["hisse"]:
        w = Tukde._layer(model, r, a, float(r["tak"]))
        if not w["samay"] or w["h"]:
            raise Galat("sur: of a string, air or a solid")
        parts.append((w["samay"], w["z"](a)))
        a = float(r["tak"])
    whole = sum(p[0] for p in parts)

    def miss(f):
        w = 2 * pi * f
        u, s = (0.0, 1.0) if ends[0] != "khula" else (1.0, 0.0)          # the shift and the pull at the left end
        for tau, z in parts:
            c, k = cos(w * tau), sin(w * tau)
            u, s = u * c + s * k / (w * z), s * c - u * w * z * k
        return u if ends[1] != "khula" else s / (w * g.z[-1])
    step, f, seen = 1 / whole / 400, 1 / whole / 1000, 0
    was = miss(f)
    while f < (ginti + 2) * 2 / whole:
        now = miss(f + step)
        if was == 0 or was * now < 0:
            seen += 1
            if seen == ginti:
                lo, hi = f, f + step
                for _ in range(60):
                    mid = (lo + hi) / 2
                    lo, hi = (mid, hi) if miss(lo) * miss(mid) > 0 else (lo, mid)
                return (lo + hi) / 2
        f, was = f + step, now
    raise Galat(f"sur: found {seen} tones, not {ginti}")


# ---- is it so --------------------------------------------------------------------------------------------------
def jaanch(model: dict) -> list:
    """Every way this model cannot be true. Empty is no proof: a measure copied wrongly passes when nothing in ``gawaah`` speaks."""
    out = dhancha(model)
    if out:
        return out
    if "gehrai" in model["hisse"][0]:
        r = model["hisse"][0]
        deep = max(p[1] for q in model["hisse"] for p in (q["gehrai"] if isinstance(q["gehrai"], list) else [[0, q["gehrai"]]]))
        long = min([e.get("der") or 1 / e["baar"] for e in model["sire"] if e["kya"] == "dhakka"] or [1e30]) * sqrt(r["g"] * deep)
        if long < 10 * deep:
            return [f"the wave is about {long:.0f} m long over water {deep:g} m deep: this law is for waves at least ten times as long as the water is deep"]
    try:
        run = chalao(model, jaancho=False)
    except (Galat, ZeroDivisionError, OverflowError) as exc:
        return [f"it does not run: {exc}"]
    if run.kism == "lehar":
        if run.tukde.farq > 3 * PAAS:
            out.append(f"the stretches share no one step: the worst is {100 * run.tukde.farq:.1f} % off")
        most = max(abs(v) for row in run.u for v in row)
        steep = max(abs(row[j + 1] - row[j]) / (run.x[j + 1] - run.x[j]) for row in run.u[:: max(1, len(run.u) // 60)] for j in range(len(row) - 1))
        if steep > 0.5:
            out.append(f"the shift ({most:g} m) is too great for this law: neighbours differ by {100 * steep:.0f} % of the gap between them; the pull would no longer be in step with the stretch")
        still = [s for s, e in enumerate(run.t) if all(k["kya"] != "dhakka" or "der" in k and e > k["der"] for k in model["sire"])][:-1]
        if still and all(e["kya"] in ("bandha", "khula", "gol", "dhakka") for e in model["sire"]):
            a, b = _urja(run, still[0] + 1 if still[0] + 2 < len(run.t) else still[0]), _urja(run, still[-1])
            if abs(a - b) > 1e-6 * max(a, b):
                out.append(f"with nothing pushing, the wave's energy went from {a:g} to {b:g}")
    if run.kism == "behav" and all(e["kya"] == "khula" for e in model["sire"]):
        a, b = (sum(c * v for c, v in zip(run.cap, run.u[i])) for i in (0, -1))
        if abs(a - b) > 1e-6 * max(abs(a), abs(b), 1e-12):
            out.append(f"shut at both ends, yet what is inside went from {a:g} to {b:g}")
    for row in model.get("gawaah") or []:
        try:
            got = nikalo(run, row["puch"])["value"]
        except Galat as exc:
            out.append(f"{row['srot']}: {exc}")
            continue
        want = float(row["kitna"])
        if abs(got - want) > float(row.get("paas") or 0.03) * abs(want) + 1e-12:
            out.append(f"{row['srot']}: {row['puch'].get('kya')} is {want:g} there, this model comes to {got:.4g}")
    return out


def bina_gawaah(model: dict) -> list:
    """The measures nobody would miss: were one ten times what is written, or a tenth of it, every check would still pass. The
    cure is a ``gawaah``: a number the source itself gives for this very thing."""
    if jaanch(model):
        return []
    out, chosen = [], set(model.get("chuna") or [])
    for i, r in enumerate(model["hisse"]):
        for k in sorted(NAAP & set(r)):
            if f"hisse.{i}.{k}" in chosen or not _n(r[k]) or not r[k]:
                continue
            for many, said in ((10, "ten times"), (0.1, "a tenth of")):
                bad = deepcopy(model)
                bad["hisse"][i][k] = r[k] * many
                if not jaanch(bad):
                    out.append(f"{r['id']}: were its {k} {said} this, nothing here would say so; give a gawaah")
                    break
    return out


# ---- change it, and ask about the change --------------------------------------------------------------------------
def agar(model: dict, badlav: dict) -> dict:
    """The model with some of its data changed: {"hisse.0.tanaav": 240} (a number), or {"sire.1": {"kya": "khula"}}."""
    out = deepcopy(model)
    for path, value in badlav.items():
        _padho(out, path)
        *way, last = str(path).split(".")
        here = _padho(out, ".".join(way)) if way else out
        here[int(last) if isinstance(here, list) else last] = value
    out.pop("gawaah", None)                                     # the source spoke of the thing as it was
    return out


def sawaal(model: dict, badlav: dict, puch: dict, *, barabar: float = 0.02) -> dict:
    """What would this change do? ``sahi`` is "kam", "wahi", "zyada" or, when the sign turns, "ulta": by running both. No answer is
    written by hand, and none is told before the run is seen (Navin's order: guess, run, look, then why)."""
    a, b = (nikalo(chalao(m), puch)["value"] for m in (model, agar(model, badlav)))
    if a * b < 0 and min(abs(a), abs(b)) > 0.05 * max(abs(a), abs(b)):
        sahi = "ulta"
    elif abs(abs(a) - abs(b)) <= barabar * max(abs(a), abs(b)):
        sahi = "wahi"
    else:
        sahi = "zyada" if abs(b) > abs(a) else "kam"
    return {"pehle": a, "baad": b, "guna": b / a if a else None, "sahi": sahi, "ikai": PUCH[puch["kya"]], "vikalp": ["kam", "wahi", "zyada"] if sahi != "ulta" else ["ulta", "wahi", "kam"]}


def likh_sakte(model: dict, puch: dict) -> bool:
    """Whether this number may be on the learner's screen: not when it moves as a number BIE chose (``chuna``) is moved."""
    def ask(m):
        try:
            return nikalo(chalao(m), puch)["value"]
        except Galat:
            return None
    was = ask(model)
    if was is None:
        return False
    for path in model.get("chuna") or []:
        v = _padho(model, path)
        if not _n(v):
            return False
        for k in (1.07, 0.94):
            other = ask(agar(model, {path: v * k if v else 0.05}))
            if other is None or abs(other - was) > 0.005 * max(abs(was), 1e-12):
                return False
    return True


def puchne_ke_tareeke(model: dict) -> str:
    """How a writer asks this model: its places and the kinds of ask."""
    rows = [f"  {r['id']}: up to {r['tak']:g} m" for r in model["hisse"]] + [f"  {k}: at {v:g} m" for k, v in (model.get("nishaan") or {}).items()]
    return "Places:\n" + "\n".join(rows) + "\nAsks: " + ", ".join(PUCH)
