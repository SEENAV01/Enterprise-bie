"""A run of flows as a real picture that lives: the counts, the ways, the gates and the levels, all from one model (29 December 2026).

``dhaara`` finds how much of everything is where at each moment; ``bal_drishya`` lays a run of forces out in thing cards. This lays a
run of flows on one of BIE's own pictures, whose parts its eyes have already found (``aankh.areas``, the map each picture keeps).

Why. Until now a film's H⁺ gathered because a line's words said "jama" (7,000 lines of rules in ``chhaya_film`` read the words); how
many, from where and through what was guessed, and one part of the picture never moved another. Here the writer says only where each
quantity is on the picture and which part each flow goes through. Everything else is worked out:

- a thing leaves the place it was in, goes through the part that lets it through and stops in the place its flow fills, so it can end
  nowhere else (another AI's fourteenth task, 29 December 2026: its H⁺ ran into the box of ATP, and nothing could tell);
- what goes in goes in first, what is made comes out after, in the numbers of the model's own flow (two waters in, four H⁺ out);
- a part shines as much as it works at that moment; the one that is shut is dark and crossed, those that only wait for it do not shine;
- shut one part (``dhaara.agar``) and run again: what stops after it, and what goes on, is the model's answer, not a writer's.

The way (a model's quantities tied to the parts of any picture in five ways: a count, a gate, a flow, a level, a light) is the idea of
that task, read, run and checked by Claude; its code and its pictures are not used. The form, the ways, the checks are BIE's own.

``dikhao`` is the whole form:
- ``kahan``: {a stock's or a flow's id: the name of a place on the picture's map; for a flow also a list, a pump and then its pipe}. A stock left out is not seen: what comes from it is
  born at the flow's part, what goes to it ends there. A flow left out goes straight from place to place;
- ``cheez``: {a stock's id: {"naam": "H⁺", "roop": "ginti" | "satah", "ek": 1, "rang", "nishan": "+", "dum": 0}}: what it is. Stocks of
  one ``naam`` are one kind: the same thing goes from one to the other and is not made anew. ``ek``: how much one drawn thing is.
  A level (``satah``) says ``bhara``, how much fills it to its top; ``boond``, how much one drop of its flow is; and, when the picture
  paints it full, ``khaali_rang``, the colour behind it (``peeche_ka_rang`` reads it from the picture);
- ``hisse``: {a flow's or a stock's id: its part's or its place's name on the screen}; ``door``: {a flow's id: how its things cross a gap}, when its part touches no place of
  theirs (water falls from the pipe's mouth);
- ``kadam``: the steps in order, each {"tak": the model's moment it runs to, "der": how many seconds it takes on the screen, "bol": the
  line said, "kya": [ids the line speaks of]}.

Nothing here knows a subject or a picture. No AI is asked.
"""
from __future__ import annotations

import heapq
import math
import random
from fractions import Fraction

from . import vastu
from .saancha import dhaara, taar

UNCHAI = vastu.HIGH                  # the picture's height in the player's unit; the map's points are in percent of each side
SAFAR = 1.25                         # the most seconds a thing takes to a part, or from it
RAFTAAR = 16.0                       # and how fast it goes (the picture is 100 wide): from one carrier to the next is no journey
MOST_KAN = 40                        # the most of one kind that are drawn
MOST_EK_SAATH = 8                    # the most that go through one part at once: more are not counted by an eye
RANG = {"ginti": ("red", "blue", "gold", "green", "purple", "cyan"), "satah": ("blue", "red", "green")}
CHHOTI = 40.0                        # a place smaller than this (the picture is 5,625) is a thing that carries, not a room
PAAS = 4.5                           # of 100: a part and a place this near touch, or the small carrier between them swims across
GHADI = "Ghadi"


class Galat(ValueError):
    """The picture cannot show this run, and why."""


# ---- places of the picture ------------------------------------------------------------------------------------------
def _andar(poly, x: float, y: float) -> bool:
    inside, j = False, len(poly) - 1
    for i, (a, b) in enumerate(poly):
        c, d = poly[j]
        if (b > y) != (d > y) and x < (c - a) * (y - b) / (d - b) + a:
            inside = not inside
        j = i
    return inside


def _kinara(poly, x: float, y: float) -> float:
    """How near a point is to an outline."""
    best = 1e9
    for (a, b), (c, d) in zip(poly, poly[1:] + poly[:1]):
        long = (c - a) ** 2 + (d - b) ** 2
        u = max(0.0, min(1.0, ((x - a) * (c - a) + (y - b) * (d - b)) / long)) if long else 0.0
        best = min(best, math.hypot(x - a - u * (c - a), y - b - u * (d - b)))
    return best


def _rakba(poly) -> float:
    return abs(sum(a * d - c * b for (a, b), (c, d) in zip(poly, poly[1:] + poly[:1]))) / 2


class Jagah:
    """One place of the picture: its point and, when the eyes found it, its outline (in the player's unit). A ground that the bodies in it cut into pieces has the
    outlines of the others in ``aur``."""

    def __init__(self, naam: str, point, poly=None, aur=()):
        self.naam, self.x, self.y = naam, float(point[0]), float(point[1]) * UNCHAI / 100
        self.poly = [(float(a), float(b) * UNCHAI / 100) for a, b in poly] if poly and len(poly) > 2 else None
        self.aur = [[(float(a), float(b) * UNCHAI / 100) for a, b in p] for p in aur if len(p) > 2] if self.poly else []
        self.rakba = sum(map(_rakba, self.sab))

    @property
    def sab(self) -> list:
        """The outlines of all its pieces."""
        return [self.poly, *self.aur] if self.poly else []

    def beech(self) -> tuple:
        """Its middle: the point the eyes were given can be at its edge."""
        if not self.poly:
            return self.x, self.y
        pts = _bharo(self.poly, 1.0)
        mid = (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))
        return mid if _andar(self.poly, *mid) else (self.x, self.y)

    def door(self, x: float, y: float) -> float:
        """How far a point is from this place: 0 inside it."""
        if not self.poly:
            return max(0.0, math.hypot(x - self.x, y - self.y) - 1.5)
        return 0.0 if any(_andar(p, x, y) for p in self.sab) else min(_kinara(p, x, y) for p in self.sab)

    def paas(self, other: "Jagah") -> float:
        """How far two places are from each other: 0 when they touch or lie in one another."""
        mine, its = self.sab or [[(self.x, self.y)]], other.sab or [[(other.x, other.y)]]
        return min(min(other.door(*p) for q in mine for p in _bharo(q)), min(self.door(*p) for q in its for p in _bharo(q)))


def _bharo(poly, step: float = 1.5) -> list:
    """An outline's points with more between them, so two edges that pass each other are seen to be near."""
    if len(poly) < 2:
        return list(poly)
    out = []
    for (a, b), (c, d) in zip(poly, poly[1:] + poly[:1]):
        n = max(1, int(math.hypot(c - a, d - b) / step))
        out += [(a + (c - a) * i / n, b + (d - b) * i / n) for i in range(n)]
    return out


def jagahen(world: dict) -> dict:
    """The places of a picture's map by name (``at`` and ``areas``, as every BIE world map has them)."""
    areas = world.get("areas") or {}
    return {n: Jagah(n, p, (areas.get(n) or {}).get("poly"), (areas.get(n) or {}).get("aur") or ()) for n, p in (world.get("at") or {}).items()}


def _khaali(place: Jagah, sab: dict, kitne: int, r: float, near: list, seed: int, bhare: list = (), upar: float = 0.0, khula: float = 3.0) -> list:
    """``kitne`` spots inside a place, apart from each other, off every smaller part that stands in it, off what is there already
    (``bhare``: other kinds' spots (x, y, r) and names' boxes (x0, y0, x1, y1)), near the parts its things come through. A small
    thing (a carrier, or a point alone) carries what it has on it and round it. ``upar``: so much of the picture's top is left clear, where the place has room below it; ``khula``: how much
    wider than their own room they may lie."""
    if place.rakba < CHHOTI:
        spots, ring, (cx, cy) = [], 0, place.beech()
        while len(spots) < kitne:                         # one in the middle, the rest round it, ring after ring: what piles up is seen to pile up
            n = 1 if ring == 0 else 6 * ring
            spots += [(cx + ring * 2.2 * r * math.cos(2 * math.pi * i / n - math.pi / 2), cy + ring * 2.2 * r * math.sin(2 * math.pi * i / n - math.pi / 2)) for i in range(n)]
            ring += 1
        return spots[:kitne]
    inner = [p for p in sab.values() if p.poly and p is not place and 0 < p.rakba < 0.25 * place.rakba]      # the map may name one place twice, the second a little smaller
    dice, spots = random.Random(seed), []
    xs, ys = ([p[i] for q in place.sab for p in q] for i in (0, 1))
    off = r + 0.8
    box = max(min(xs), off), min(max(xs), 100 - off), max(min(ys), off, upar + r if max(ys) > upar + 6 * r else 0.0), min(max(ys), UNCHAI - off)
    clear = lambda x, y: all(math.hypot(x - q[0], y - q[1]) > r + q[2] + 0.2 if len(q) == 3 else math.hypot(max(q[0] - x, 0, x - q[2]), max(q[1] - y, 0, y - q[3])) > r for q in bhare)
    tries = []
    for _ in range(4000):
        x, y = dice.uniform(box[0], box[1]), dice.uniform(box[2], box[3])
        if any(_andar(q, x, y) and _kinara(q, x, y) > r * 1.1 for q in place.sab) and all(p.door(x, y) > r * 1.05 for p in inner) and clear(x, y):
            tries.append((x, y))
        if len(tries) >= 900:
            break
    if near and tries:                                    # a wide place (all the liquid round a cell): only the part near its gates
        far = lambda p: min(math.hypot(p[0] - q[0], p[1] - q[1]) for q in near)
        tries.sort(key=far)
        room = max(60, int(len(tries) * min(1.0, kitne * (3.4 * r) ** 2 * khula / max(place.rakba, 1e-6))))
        tries = tries[:room]
    start = (near or [(place.x, place.y)])[0]              # the first one nearest to its gates, and each next the farthest from all that lie there
    apart = [-math.hypot(x - start[0], y - start[1]) for x, y in tries]
    while len(spots) < kitne and tries:
        k = max(range(len(tries)), key=apart.__getitem__)
        if spots and apart[k] < 2.05 * r:
            break
        x, y = tries[k]
        new = [math.hypot(p[0] - x, p[1] - y) for p in tries]
        apart = list(map(min, apart, new)) if spots else new
        spots.append((x, y))
    return spots


def naam_ki_jagah(model: dict, dikhao: dict, places: dict) -> dict:
    """Where every name of ``hisse`` stands, none on another: {id: (x0, y0, x1, y1, its size)}. A part's name is over it, else under it or beside
    it; a room's is at its own point, else elsewhere in it. Parts first, the large names first: they have the least choice."""
    names = {i: str(n) for i, n in (dikhao.get("hisse") or {}).items() if n and i in dikhao["kahan"]}
    parts = [places[_hisse(k)[0]] for i, k in dikhao["kahan"].items() if i in model["dhaara"]]
    out: dict = {}
    for i in sorted(names, key=lambda i: (i not in model["dhaara"], -vastu.lambai(names[i]))):
        place, room = places[_hisse(dikhao["kahan"][i])[0]], i not in model["dhaara"] and places[_hisse(dikhao["kahan"][i])[0]].rakba >= CHHOTI
        aks = 1.9 if i not in model["dhaara"] and not room else 2.2
        wide, (cx, cy) = vastu.lambai(names[i]) * aks + 1.4, place.beech()
        xs, ys = ([p[0] for p in place.poly], [p[1] for p in place.poly]) if place.poly else ([place.x - 2.2, place.x + 2.2], [place.y - 2.2, place.y + 2.2])
        over, under = min(ys) - 0.9, max(ys) + 0.8 + aks
        if room:
            tries = [(place.x, place.y)] + [(x, y) for y in (min(ys) + aks + 1, max(ys) - 1.2, cy) for x in (cx, min(xs) + wide / 2 + 1, max(xs) - wide / 2 - 1)] + [(cx, over), (cx, under)]
        else:
            tries = [(cx, over), (cx, under), (cx - wide / 3, over), (cx + wide / 3, over), (cx - wide / 3, under), (cx + wide / 3, under), (max(xs) + wide / 2 + 0.6, cy), (min(xs) - wide / 2 - 0.6, cy), (cx, over - aks - 0.8), (cx, under + aks + 0.8)]
        best = None
        for n, (x, y) in enumerate(tries):
            x, y = min(max(x, wide / 2 + 1), 99 - wide / 2), min(max(y, aks + 0.5), UNCHAI - 1)
            box = (x - wide / 2, y - aks, x + wide / 2, y + 0.4)
            hit = sum(max(0.0, min(box[2], q[2]) - max(box[0], q[0]) + 0.4) * max(0.0, min(box[3], q[3]) - max(box[1], q[1]) + 0.3) for q in out.values())
            hit += 0.4 * sum(p.door(box[0] + wide * k / 6, y - aks / 2) == 0 for p in parts if p is not place and p.poly for k in range(7)) if not room or n else 0
            if best is None or hit + 0.02 * n < best[0]:
                best = (hit + 0.02 * n, box)
            if hit == 0:
                break
        out[i] = (*(round(v, 2) for v in best[1]), aks)
    return out


def _raasta(se: tuple, place: Jagah, part: Jagah) -> list:
    """From a spot in a place to the middle of a part, in at the side the place has: [the mouth, the middle]. A straight line from the
    far end of a sac to a protein's middle would go through the wall."""
    middle = part.beech()
    if not place.poly or not part.poly:
        return [middle]
    mouths = [p for p in _bharo(part.poly, 1.0) if place.door(*p) < 0.8]
    if not mouths:
        return [middle]
    def through(p):                                       # how much of the straight way is outside the place
        return sum(place.door(se[0] + (p[0] - se[0]) * i / 8, se[1] + (p[1] - se[1]) * i / 8) > 0.5 for i in range(1, 8))
    mouth = min(mouths, key=lambda p: (through(p), math.hypot(p[0] - se[0], p[1] - se[1]) + math.hypot(p[0] - middle[0], p[1] - middle[1])))
    return [mouth, middle]


# ---- the screen's clock and the model's ------------------------------------------------------------------------------
class Samay:
    """Two clocks: the screen's seconds and the model's. In each step the model runs first and the last things land before it ends,
    so no thing hangs in the air while a line is explained."""

    def __init__(self, kadam: list, T: float):
        self.rows, u, t = [], 0.0, 0.0
        for i, k in enumerate(kadam, 1):
            der, tak = float(k.get("der") or 4), float(k.get("tak", t))
            if not t - 1e-9 <= tak <= T + 1e-9:
                raise Galat(f"kadam {i}: tak {tak:g} is before the step before it or after the run's end ({T:g})")
            self.rows.append((u, max(u + der * 0.3, u + der - 2 * SAFAR), u + der, t, tak))
            u, t = u + der, tak
        self.U = u

    def t(self, u: float) -> float:
        for a, b, c, t0, t1 in self.rows:
            if u < c or c == self.U:
                return t0 + (t1 - t0) * max(0.0, min(1.0, (u - a) / (b - a)))
        return self.rows[-1][4]

    def u(self, t: float) -> tuple:
        """(when on the screen, the end of that step)."""
        for a, b, c, t0, t1 in self.rows:
            if t1 > t0 and t0 - 1e-12 <= t <= t1 + 1e-12:
                return a + (b - a) * (t - t0) / (t1 - t0), c
        return self.U, self.U

    def nishaan(self) -> list:
        return sorted({x for row in self.rows for x in row[:3]})


# ---- things that go ----------------------------------------------------------------------------------------------------
def _ek_baar(flow: dict, cheez: dict) -> tuple:
    """(how far a flow must have run for whole things to go, {stock: how many then}). Two waters and four H⁺ go as two and four."""
    many = {s: Fraction(n / float(cheez[s]["ek"])).limit_denominator(1000) for side in ("se", "tak") for s, n in flow[side].items() if s in cheez}
    if not many:
        return None, {}
    low = math.lcm(*(f.denominator for f in many.values()))
    whole = [int(f * low) for f in many.values()]
    q = Fraction(low, math.gcd(*whole))
    return float(q), {s: int(f * q) for s, f in many.items()}


def _kab(run, name: str, amount: float) -> float | None:
    """When a flow has carried this much."""
    pal, lo, hi = run.pal, 0, len(run.pal) - 1
    if pal[hi][2][name] < amount - 1e-12:
        return None
    while hi - lo > 1:
        mid = (lo + hi) // 2
        lo, hi = (lo, mid) if pal[mid][2][name] >= amount else (mid, hi)
    a, b = pal[lo][2][name], pal[hi][2][name]
    return (lo + ((amount - a) / (b - a) if b > a else 1.0)) * run.dt


class Kan:
    """One drawn thing and its way: where it is at which moment, and when it is seen. One that has gone may come again as another."""

    def __init__(self, naam: str, u: float, x: float, y: float):
        self.naam, self.raah, self.dikha, self.free = naam, [(u, x, y)], [[u, None]], u

    def phir(self, u: float, x: float, y: float) -> None:
        self.raah += [(u - 0.02, *self.raah[-1][1:]), (u - 0.01, x, y)]
        self.dikha.append([u, None])

    def jao(self, u: float, points: list, ends: float) -> None:
        """Goes from where it is through the points, a time for each leg as long as the leg."""
        points = [p for p, q in zip(points, [self.raah[-1][1:]] + points) if math.hypot(p[0] - q[0], p[1] - q[1]) > 0.05] or points[-1:]
        x, y = self.raah[-1][1:]
        legs = [math.hypot(b[0] - a[0], b[1] - a[1]) + 1e-6 for a, b in zip([(x, y)] + points, points)]
        self.raah.append((u, x, y))
        whole, gone = sum(legs), 0.0
        for leg, p in zip(legs, points):
            gone += leg
            self.raah.append((u + (ends - u) * gone / whole, *p))
        self.free = ends


def _chalo(model: dict, run, dikhao: dict, samay: Samay, places: dict) -> tuple:
    """Every thing's way: ({kind: [Kan]}, {stock: [(when, how many drawn)]}, problems). A stock shown as a level has no things of its
    own; with ``boond`` its flow is seen as drops, each so much, that come out of it and go into it."""
    kahan, sab = dikhao["kahan"], {s: c if c["roop"] == "ginti" else dict(c, ek=float(c["boond"])) for s, c in dikhao["cheez"].items() if c["roop"] == "ginti" or c.get("boond")}
    cheez = {s: c for s, c in sab.items() if c["roop"] == "ginti"}
    faults, ghatna = [], []
    for name, flow in model["dhaara"].items():
        q, many = _ek_baar(flow, sab)
        if not q:
            continue
        if max(many.values()) > MOST_EK_SAATH:
            faults.append(f"{name}: {max(many.values())} things go at once; choose ek so that few go")
            continue
        k = 1
        while True:
            t = _kab(run, name, (k - 0.5) * q)
            if t is None or k > 400:
                break
            u, ends = samay.u(t)
            ghatna.append((u, len(ghatna), name, many, ends))
            k += 1
    heapq.heapify(ghatna)
    # how many spots each stock needs, and where the parts it is reached through are
    need, now = {}, {s: max(0, round(_shuru(model, s) / float(c["ek"]))) for s, c in cheez.items()}
    need.update(now)
    for _, _, name, many, _ in sorted(ghatna):
        for s, n in ((s, n) for s, n in many.items() if s in cheez):
            now[s] += n if s in model["dhaara"][name]["tak"] else -n
            need[s] = max(need[s], now[s] + n)
    spots, rests, taken = {}, {}, [q[:4] for q in naam_ki_jagah(model, dikhao, places).values()]
    for i, (s, c) in sorted(enumerate(cheez.items()), key=lambda x: -float(x[1][1].get("r") or 1.1)):      # the large ones first
        place, r = places[kahan[s]], float(c.get("r") or 1.1)
        gates = [places[_hisse(kahan[f])[0 if s in flow["se"] else -1]].beech() for f, flow in model["dhaara"].items() if f in kahan and (s in flow["se"] or s in flow["tak"])]
        for less in (1.0, 0.92, 0.85, 0.78, 0.71, 0.65):      # as large as they all fit; one kind is one size everywhere
            c["r"] = round(r * less, 3)
            spots[s] = _khaali(place, places, min(MOST_KAN, need[s] + 1), c["r"], gates, 11 + i, taken)
            if len(spots[s]) >= need[s]:
                break
        rests[s] = [None] * len(spots[s])
        if place.rakba >= CHHOTI:
            taken += [(*p, c["r"]) for p in spots[s]]
        if len(spots[s]) < need[s]:
            faults.append(f"{s}: {need[s]} things do not fit in {kahan[s]!r} (room for {len(spots[s])}); a larger ek, or a smaller thing")
    for c in cheez.values():
        c["r"] = min(d["r"] for d in cheez.values() if d["naam"] == c["naam"])
    kan, count = {}, {s: [] for s in cheez}
    here = {s: 0 for s in cheez}
    if faults:
        return kan, count, faults
    dice = random.Random(5)

    def seat(s, k, near=None):
        free = [i for i, x in enumerate(rests[s]) if x is None]
        i = min(free, key=lambda j: (6 + math.hypot(spots[s][j][0] - near[0], spots[s][j][1] - near[1])) * dice.uniform(0.3, 1.7)) if near else free[0]
        rests[s][i] = k
        return spots[s][i]
    for s, c in cheez.items():
        for _ in range(max(0, round(_shuru(model, s) / float(c["ek"])))):
            k = Kan(c["naam"], 0.0, 0, 0)
            x, y = seat(s, k)
            k.raah = [(0.0, x, y)]
            kan.setdefault(c["naam"], []).append(k)
            here[s] += 1
        count[s].append((0.0, here[s]))
    def naya(naam, u, x, y):                              # one that has gone comes again as the new one
        for k in kan.setdefault(naam, []):
            if k.dikha[-1][1] is not None and k.dikha[-1][1] + 0.25 < u:
                k.phir(u, x, y)
                return k
        kan[naam].append(Kan(naam, u, x, y))
        return kan[naam][-1]

    while ghatna:
        u, turn, name, many, ends = heapq.heappop(ghatna)
        due = [sorted(k.free for k in rests[s] if k)[many[s] - 1:many[s]] for s in model["dhaara"][name]["se"] if s in cheez and s in many]
        if any(not d or max(d[0], u) > ends - 0.72 for d in due):      # half of one is there, or it lands too late: it waits for the whole, or for the next step
            u += 0.2
            if u > ends - 0.72 or all(due):
                u, ends = next(((a, b) for a, _, b, t0, t1 in samay.rows if a >= ends - 1e-9), (None, None))
            if u is not None:
                heapq.heappush(ghatna, (u, turn, name, many, ends))
            continue
        flow, parts = model["dhaara"][name], [places[p] for p in _hisse(kahan.get(name))]
        first, last = (parts[0], parts[-1]) if parts else (None, None)
        middles = [p.beech() for p in parts]
        into, out = [(s, many[s]) for s in flow["se"] if s in many], [(s, many[s]) for s in flow["tak"] if s in many]
        going = []                                         # (from when it is free, its stock, the thing)
        for s, n in into:
            if s not in cheez:
                x, y = _munh(places[kahan[s]], first or places[kahan[out[0][0]]] if (first or out) else None)
                going += [(u, s, naya(sab[s]["naam"], u + 0.12 * j, x + dice.uniform(-1, 1), y + dice.uniform(-1, 1))) for j in range(n)]
                continue
            near = first.beech() if first else places[kahan[out[0][0]]].beech() if out else places[kahan[s]].beech()
            there = sorted((max(k.free, u), math.hypot(k.raah[-1][1] - near[0], k.raah[-1][2] - near[1]), i) for i, k in enumerate(rests[s]) if k)
            ready = [x for x in there if x[0] <= u + 1e-9]
            pick = sorted(ready, key=lambda x: x[1])[:n] if len(ready) >= n else there[:n]
            for w, _, i in pick:
                going.append((w, s, rests[s][i]))
                rests[s][i] = None
                here[s] -= 1
            count[s].append((max(w for w, _, _ in pick), here[s]))
        start = max([u] + [w for w, _, _ in going])
        legs = [math.dist(k.raah[-1][1:], middles[0] if parts else places[kahan[s]].beech()) for _, s, k in going]
        legs += [math.dist(middles[-1], places[kahan[s]].beech()) if places[kahan[s]].rakba < CHHOTI else 14.0 for s, _ in out if parts]
        half = min(max(0.34, min(SAFAR, max(legs or [14.0]) / RAFTAAR)) * (1 + 0.3 * max(0, len(parts) - 1)), max(0.35, (ends - start) / 2))
        for s, n in out:                                 # the same kind goes on; another kind is made at the part
            same = [g for g in going if sab[g[1]]["naam"] == sab[s]["naam"]] if sum(m for q, m in into if sab[q]["naam"] == sab[s]["naam"]) == n else []
            place, lands = places[kahan[s]], start + (half if into or parts else 0) + (half if same and parts else 0)
            for j in range(n):
                k = same[j][2] if same else naya(sab[s]["naam"], start + half if into else start, *(middles[-1] if parts else place.beech()))
                if same:
                    going.remove(same[j])
                near = middles[-1] if parts else k.raah[-1][1:]
                target = seat(s, k, near) if s in cheez else _munh(place, last or places[kahan[same[j][1]]] if (last or same) else None)
                away = (_raasta(target, place, last)[0:1] if parts else []) + [target]
                if same and parts:
                    come = _raasta(k.raah[-1][1:], places[kahan[same[j][1]]], first)[:1] + middles
                    go = max(start, k.dikha[-1][0])         # drops come one behind another
                    k.jao(go, come + away, go + 2 * half)
                    lands = go + 2 * half
                else:
                    k.jao(max(start, k.dikha[-1][0]), away, max(start, k.dikha[-1][0]) + half)
                    lands = k.free
                if s in cheez:
                    here[s] += 1
                else:
                    k.dikha[-1][1] = lands
            if s in cheez:
                count[s].append((lands, here[s]))
        for w, s, k in going:                              # it is used up: it ends in the part
            k.jao(start, _raasta(k.raah[-1][1:], places[kahan[s]], first)[:1] + middles if parts else [k.raah[-1][1:]], start + half)
            k.dikha[-1][1] = start + half
    for naam, all_ in kan.items():
        if len(all_) > MOST_KAN:
            faults.append(f"{naam}: {len(all_)} at one time, more than {MOST_KAN}; a larger ek")
    return kan, count, faults


def _hisse(kahan) -> list:
    """The parts a flow goes through, in order: one name or a list of them (a pump and its pipe)."""
    return list(kahan) if isinstance(kahan, (list, tuple)) else [kahan] if kahan else []


def _munh(place: Jagah, part: Jagah | None) -> tuple:
    """A spot just inside a place, at its side near a part: where a drop comes out of a lake."""
    middle = place.beech()
    if not place.poly or not part:
        return middle
    x, y = min(_bharo(place.poly, 1.0), key=lambda p: (part.door(*p), math.hypot(p[0] - part.beech()[0], p[1] - part.beech()[1])))
    far = math.hypot(middle[0] - x, middle[1] - y) or 1.0
    step = min(4.0, far / 2)
    return x + (middle[0] - x) * step / far, y + (middle[1] - y) * step / far


def _shuru(model: dict, stock: str) -> float:
    first = model["khaane"][stock]["shuru"]
    return float(model["khaane"][first]["fix"] if isinstance(first, str) else first)


def _dhaage(kan: list, per: float) -> dict:
    """The ways of all things of one kind as three threads: thing i has the stretch from i × per. A leg starts slowly and ends slowly
    only at a rest; at a part it goes on."""
    kx, ky, kd = [], [], []
    for i, k in enumerate(kan):
        base, R = i * per, k.raah
        for j, (u, x, y) in enumerate(R):
            slope = (0.0, 0.0)
            if 0 < j < len(R) - 1:
                (ua, xa, ya), (ub, xb, yb) = R[j - 1], R[j + 1]
                if (xa, ya) != (x, y) and (xb, yb) != (x, y) and ub > ua:
                    slope = ((xb - xa) / (ub - ua), (yb - ya) / (ub - ua))
            kx.append([round(base + u, 5), round(x, 3), round(slope[0], 4)])
            ky.append([round(base + u, 5), round(y, 3), round(slope[1], 4)])
        see = [[0.0, 0.0 if k.dikha[0][0] > 0 else 1.0, 0.0]]
        for born, gone in k.dikha:
            if born > 0:
                see += [[born, 0.0, 0.0], [born + 0.15, 1.0, 0.0]]
            if gone is not None:
                see += [[max(gone - 0.12, see[-1][0]), 1.0, 0.0], [gone + 0.08, 0.0, 0.0]]
        kd += [[round(base + a, 5), b, c] for a, b, c in see] + [[round(base + per - 0.01, 5), see[-1][1], 0.0]]
        kx.append([round(base + per - 0.01, 5), round(R[-1][1], 3), 0.0])
        ky.append([round(base + per - 0.01, 5), round(R[-1][2], 3), 0.0])
    return {"kx": kx, "ky": ky, "kd": kd}


# ---- the picture -------------------------------------------------------------------------------------------------------
def _ghera(place: Jagah, n: int = 90) -> dict:
    """A place's outline as threads, its points at equal steps along it; a place of one point is a small round."""
    poly = place.poly or [(place.x + 2.2 * math.cos(2 * math.pi * i / 24), place.y + 2.2 * math.sin(2 * math.pi * i / 24)) for i in range(24)]
    ring = poly + poly[:1]
    far = [0.0]
    for a, b in zip(ring, ring[1:]):
        far.append(far[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    pts, j = [], 0
    for i in range(n + 1):
        d = far[-1] * i / n
        while j < len(ring) - 2 and far[j + 1] < d:
            j += 1
        u = (d - far[j]) / max(far[j + 1] - far[j], 1e-9)
        pts.append((ring[j][0] + (ring[j + 1][0] - ring[j][0]) * u, ring[j][1] + (ring[j + 1][1] - ring[j][1]) * u))
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return {"taar": {"bx": [[i, round(p[0], 3), 0] for i, p in enumerate(pts)], "by": [[i, round(p[1], 3), 0] for i, p in enumerate(pts)]},
            "maan": {"sab": n, "upar": round(min(ys), 3), "neeche": round(max(ys), 3), "cx": round(place.beech()[0], 3), "cy": round(place.beech()[1], 3)}}


def _kinare(mask) -> list:
    """Every rim of what is lit in a mask, [(its area, its points)]: an outer rim's area is above zero, a hole's below. Each side between
    a lit dot and a dark one is one step with the lit dot on its right; the steps are followed round, and what lies on one line is one side.
    (Written here because the machines that hold BIE's gates have no OpenCV, and a picture must be the same on all of them.)"""
    import numpy as np
    lit = np.pad(mask, 1)
    go = {}
    for (dy, dx), (a, b) in {(-1, 0): ((0, 0), (1, 0)), (0, 1): ((1, 0), (1, 1)), (1, 0): ((1, 1), (0, 1)), (0, -1): ((0, 1), (0, 0))}.items():
        for y, x in zip(*np.nonzero(lit & ~np.roll(lit, (-dy, -dx), (0, 1)))):
            go.setdefault((int(x) - 1 + a[0], int(y) - 1 + a[1]), []).append((int(x) - 1 + b[0], int(y) - 1 + b[1]))
    out = []
    while go:
        start = at = next(iter(go))
        line, way = [], (0, 0)
        while at in go:
            ways = go[at]
            k = max(range(len(ways)), key=lambda k: (ways[k][0] - at[0]) * -way[1] + (ways[k][1] - at[1]) * way[0]) if len(ways) > 1 else 0      # where two dots touch by a corner it keeps to its own
            to = ways.pop(k)
            if not ways:
                del go[at]
            line.append(at)
            at, way = to, (to[0] - at[0], to[1] - at[1])
            if at == start:
                break
        size = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(line, line[1:] + line[:1])) / 2
        half = max(range(len(line)), key=lambda i: (line[i][0] - line[0][0]) ** 2 + (line[i][1] - line[0][1]) ** 2)
        out.append((size, _seedha(line[:half + 1])[:-1] + _seedha(line[half:] + line[:1])[:-1]))
    return out


def _seedha(line: list, kam: float = 1.05) -> list:
    """A line with every point left out that the line without it passes within ``kam`` of (dots): the mask's steps go, its corners stay."""
    keep, todo = {0, len(line) - 1}, [(0, len(line) - 1)]
    while todo:
        a, b = todo.pop()
        (x1, y1), (x2, y2) = line[a], line[b]
        wide = math.hypot(x2 - x1, y2 - y1) or 1.0
        far, k = max(((abs((x2 - x1) * (y1 - line[i][1]) - (x1 - line[i][0]) * (y2 - y1)) / wide if (x1, y1) != (x2, y2) else math.hypot(line[i][0] - x1, line[i][1] - y1), i) for i in range(a + 1, b)), default=(0, 0))
        if far > kam:
            keep.add(k)
            todo += [(a, k), (k, b)]
    return [line[i] for i in sorted(keep)]


def _kaato(place: Jagah, fronts: list) -> Jagah:
    """A place without what stands before it: water that goes down goes down behind the valve, not over it."""
    fronts = [p for p in fronts if p is not place and sum(place.door(*q) == 0 for q in _bharo(p.poly)) > 3]
    if not fronts or not place.poly:
        return place
    import numpy as np
    from PIL import Image, ImageDraw
    per = 12.0                                           # dots of the mask in one of the player's units
    image = Image.new("1", (int(110 * per), int((UNCHAI + 10) * per)))
    pen = ImageDraw.Draw(image)
    for p, on in [(place, 1)] + [(p, 0) for p in fronts]:
        pen.polygon([((x + 5) * per, (y + 5) * per) for x, y in p.poly], fill=on, outline=on)
    rims = _kinare(np.array(image, dtype=bool))
    if not rims:
        return place
    area, line = max(rims, key=lambda r: r[0])
    for size, hole in rims:                               # a part wholly inside: its hole is joined to the rim by a cut no eye sees
        if size < -30 and _andar(line, *hole[0]):
            a, b = min(((a, b) for a in range(len(line)) for b in range(len(hole))), key=lambda ab: (line[ab[0]][0] - hole[ab[1]][0]) ** 2 + (line[ab[0]][1] - hole[ab[1]][1]) ** 2)
            line = line[:a + 1] + hole[b:] + hole[:b + 1] + line[a:]
    out = Jagah(place.naam, (place.x, 0))
    out.y, out.poly, out.rakba = place.y, [(float(x) / per - 5, float(y) / per - 5) for x, y in line], place.rakba
    return out


def _roop(model: dict, dikhao: dict) -> dict:
    """The form's ``cheez`` with everything it left out filled in, and what is wrong in it."""
    out, colours = {}, {}
    for s, c in (dikhao.get("cheez") or {}).items():
        row = dict(c)
        row["roop"], row["naam"] = row.get("roop") or "ginti", str(row.get("naam") or model["khaane"].get(s, {}).get("naam") or s)
        row["ek"] = float(row.get("ek") or 1)
        first = RANG[row["roop"]] if row["roop"] in RANG else ("grey",)
        colours.setdefault(row["naam"], row.get("rang") or first[len(colours) % len(first)])
        row["rang"] = row.get("rang") or colours[row["naam"]]
        out[s] = row
    return out


def peeche_ka_rang(image, place: Jagah) -> str:
    """The colour that stands just over a painted vessel's top: what is seen when what fills it goes down (``image``: a Pillow picture)."""
    wide, high = image.size
    xs, top = [p[0] for p in place.poly], min(p[1] for p in place.poly)
    row = [image.convert("RGB").getpixel((int(wide * x / 100), max(0, int(high * (top - 1.6) / UNCHAI)))) for x in (min(xs) + (max(xs) - min(xs)) * i / 24 for i in range(2, 23))]
    return "#" + "".join(f"{sorted(p[c] for p in row)[len(row) // 2]:02x}" for c in range(3))


def _form(model: dict, dikhao: dict, places: dict) -> list:
    out, khaane, flows = [], model["khaane"], model["dhaara"]
    kahan, cheez = dikhao.get("kahan") or {}, dikhao["cheez"]
    for i, names in kahan.items():
        if i not in khaane and i not in flows:
            out.append(f"kahan {i}: neither a stock nor a flow of this model")
        elif i in khaane and i not in cheez:
            out.append(f"kahan {i}: cheez does not say what it is")
        elif i in khaane and not isinstance(names, str):
            out.append(f"kahan {i}: a stock is in one place")
        for name in _hisse(names) or [""]:
            if name not in places:
                out.append(f"kahan {i}: the picture has no place {name!r} (it has {', '.join(places)})")
    for s, c in cheez.items():
        if "shuru" not in khaane.get(s, {}):
            out.append(f"cheez {s}: not a stock of this model")
        elif s not in kahan:
            out.append(f"cheez {s}: kahan does not say where it is")
        if c["roop"] not in RANG or not c["ek"] > 0:
            out.append(f"cheez {s}: roop is {' or '.join(RANG)}, ek above 0")
        elif c["roop"] == "satah" and kahan.get(s) in places and not places[kahan[s]].poly:
            out.append(f"cheez {s}: {kahan[s]!r} has no outline on the map, so it cannot be filled")
        elif c["roop"] == "satah" and not float(c.get("bhara") or 0) > 0:
            out.append(f"cheez {s}: bhara: how much fills it to its top")
    for i, k in enumerate(dikhao.get("kadam") or [], 1):
        for name in k.get("kya") or []:
            if name not in kahan:
                out.append(f"kadam {i}: it speaks of {name}, which is not on the picture")
    if not dikhao.get("kadam"):
        out.append("kadam: at least one step")
    return out


def _jagah_ki_galti(model: dict, dikhao: dict, places: dict, paas: float = PAAS) -> list:
    """Is each thing where it can be? Two stocks of one kind in one place are one crowd nobody can tell apart; a flow's part touches the
    places on both its sides, as a gate does, or things would jump over what lies between."""
    out, kahan, cheez = [], dikhao["kahan"], dikhao["cheez"]
    shown = [s for s in cheez if cheez[s]["roop"] == "ginti"]
    for i, a in enumerate(shown):
        for b in shown[i + 1:]:
            if cheez[a]["naam"] == cheez[b]["naam"] and (kahan[a] == kahan[b] or (places[kahan[a]].poly and places[kahan[b]].poly and _ek_hi(places[kahan[a]], places[kahan[b]]))):
                out.append(f"{a} and {b} are both {cheez[a]['naam']} and both in one place of the picture ({kahan[a]!r}, {kahan[b]!r})")
    said = {s: str(model["khaane"][s].get("jagah") or "").strip() for s in cheez}
    same = lambda a, b: a == b or bool(places[a].poly and places[b].poly and _ek_hi(places[a], places[b]))
    names = list(cheez)
    for i, a in enumerate(names):                          # what the model keeps in two places is in two places here, and the other way round
        for b in names[i + 1:]:
            if said[a] and said[b] and (said[a] == said[b]) != same(kahan[a], kahan[b]):
                out.append(f"the model has {a} in {said[a]!r} and {b} in {said[b]!r}; on the picture they are in {kahan[a]!r} and {kahan[b]!r}")
    for name, flow in model["dhaara"].items():
        if name not in kahan:
            continue
        ends, parts = [s for s in [*flow["se"], *flow["tak"]] if s in cheez], _hisse(kahan[name])
        room = next((s for s in ends if any(same(kahan[s], p) for p in parts)), None)
        if room and any(not same(kahan[s], kahan[room]) for s in ends):
            out.append(f"{name} carries things from one place to another through {kahan[room]!r}, which is itself where {room} is: name the part they go through")
        for s in ends:
            part = parts[0] if s in flow["se"] else parts[-1]
            if kahan[s] != part:
                gap = places[part].paas(places[kahan[s]])
                if gap > paas and not str((dikhao.get("door") or {}).get(name) or "").strip():
                    out.append(f"{name} goes through {part!r}, which does not touch {kahan[s]!r} where {s} is ({gap:.0f} of 100 apart); another part, or say in door/{name} how it comes across")
    return out


def _ek_hi(a: Jagah, b: Jagah) -> bool:
    """Do two outlines enclose the same place (most of the smaller in the larger, and near it in size)?"""
    small, large = sorted((a, b), key=lambda p: p.rakba)
    pts = _bharo(small.poly)
    return large.rakba < 2.2 * small.rakba and sum(large.door(*p) < 1.0 for p in pts) > 0.7 * len(pts)


def drishya(model: dict, dikhao: dict, world: dict) -> dict:
    """The world of one run on one picture: {"tasveer", "cheezein": [...], "kadam": [{"bol", "badlo", "ms"}], "khabar": what happens in
    each step}. ``world`` is the picture's own map. Galat when the form or the model is not right."""
    dikhao = dict(dikhao, cheez=_roop(model, dikhao), kahan=dict(dikhao.get("kahan") or {}))
    places = jagahen(world)
    faults = _form(model, dikhao, places)
    faults = faults or _jagah_ki_galti(model, dikhao, places)
    if faults:
        raise Galat("; ".join(faults[:5]))
    run = dhaara.chalao(model, jaancho=not dikhao.get("agar"))
    samay = Samay(dikhao["kadam"], model["dt"] * model["steps"])
    kan, count, faults = _chalo(model, run, dikhao, samay, places)
    if faults:
        raise Galat("; ".join(faults[:5]))
    cheez, kahan, likha = dikhao["cheez"], dikhao["kahan"], naam_ki_jagah(model, dikhao, places)
    clock, marks = f"{{{GHADI}.pal}}", samay.nishaan()
    out = [{"naam": GHADI, "card": "naap.ghadi", "x": 90, "y": 14, "maan": {"pal": 0, "dikhe": 0}}]
    for s, c in cheez.items():
        if c["roop"] == "satah":
            fronts = [places[p] for f in model["dhaara"] for p in _hisse(kahan.get(f)) if places[p].poly]
            g, full = _ghera(_kaato(places[kahan[s]], fronts), 180), float(c["bhara"])
            level = lambda u, s=s, full=full: max(0.0, min(1.0, run.par(s, samay.t(u)) / full))
            out.append({"naam": f"{c['naam']} ({s})", "card": "jagah.hissa", "x": 0, "y": 0, "taar": dict(g["taar"], q=taar.bunno(level, marks, 2e-3)), "jod": {"bhar": f"q({clock})"},
                        "maan": dict(g["maan"], bharta=2 if c.get("khaali_rang") else 1, bhar_rang=c["rang"], khaali_rang=c.get("khaali_rang") or "grey")})
    for f in model["dhaara"]:
        if f not in kahan:
            continue
        most = max(z[f] for z, _, _ in run.pal)
        shut, idle = dikhao.get("agar") == f, most <= 0
        for j, part in enumerate(_hisse(kahan[f])):
            if not places[part].poly and j:                # a point on the way (a bend of a pipe) is no part that shines
                continue
            g, name = _ghera(places[part]), str((dikhao.get("hisse") or {}).get(f) or "") if j == 0 else ""
            x0, _, x1, y1, aks = likha[f] if name else (0, 0, 0, 0, 2.2)
            maan = dict(g["maan"], naam=name, band=1 if shut and j == 0 else 0, nx=round((x0 + x1) / 2, 2), ny=round(y1 - 0.4, 2), aks=aks)
            thing = {"naam": f"{part} ({f})", "card": "jagah.hissa", "x": 0, "y": 0, "taar": g["taar"], "maan": maan}
            if not (shut or idle):
                moving = [(a, b) for a, b, _, t0, t1 in samay.rows if t1 > t0]
                light = lambda u, f=f, most=most, moving=moving: (run.par(f, samay.t(u)) / most) * max([_dheere(u, a, b) for a, b in moving] or [0.0])
                thing.update(taar=dict(g["taar"], q=taar.bunno(light, sorted(set(marks + [x for a, b in moving for x in (min(a + 0.3, b), max(b - 0.3, a), min(b + 0.9, samay.U))])), 4e-3)), jod={"roshan": f"clamp(q({clock}), 0, 1)"})
            out.append(thing)
    for s in cheez:
        name = str((dikhao.get("hisse") or {}).get(s) or "")
        if name:
            x0, _, x1, y1, aks = likha[s]
            out.append({"naam": f"naam {name}", "card": "jagah.hissa", "x": 0, "y": 0, "maan": {"naam": name, "nx": round((x0 + x1) / 2, 2), "ny": round(y1 - 0.4, 2), "aks": aks}})
    per = round(samay.U + 1.0, 3)
    whose = {}
    for naam, all_ in kan.items():
        c = min((c for c in cheez.values() if c["naam"] == naam), key=lambda c: c["roop"] != "ginti")
        groups, load = [[]], 0
        for k in all_:                                   # one thing's threads hold 400 knots: many goings take a second one
            much = max(len(k.raah) + 1, 6 * len(k.dikha) + 2)
            if load + much > 390 and groups[-1]:
                groups, load = groups + [[]], 0
            groups[-1].append(k)
            load += much
        for j, group in enumerate(groups, 1):
            whose[naam if j == 1 else f"{naam} {j}"] = naam
            out.append({"naam": naam if j == 1 else f"{naam} {j}", "card": "jagah.bheed", "x": 0, "y": 0, "taar": _dhaage(group, per), "jod": {"u": clock},
                        "maan": {"n": len(group), "per": per, "r": float(c.get("r") or 1.1), "naam": str(c.get("nishan") or ""), "rang": c["rang"], "dum": float(c.get("dum") or 0), "dum_rang": c.get("dum_rang") or "gold", "hilna": float(c.get("hilna", 0.22))}})
    kadam, u = [], 0.0
    for (a, _, b, t0, t1), k in zip(samay.rows, dikhao["kadam"]):
        kadam.append({"bol": str(k.get("bol") or ""), "badlo": [{"thing": GHADI, "maan": {"pal": b}, "ms": round((b - a) * 1000)}], "ms": round((b - a) * 1000)})
    vastu.things({"cheezein": out})                      # the cards take it as it is
    got = {"tasveer": world.get("picture"), "cheezein": out, "kadam": kadam, "khabar": khabar(model, run, samay, count, dikhao), "ginti": count, "kiski": whose}
    return got


def _dheere(u: float, a: float, b: float) -> float:
    """A part's light comes up as its flow starts and goes as the last thing has gone through."""
    return max(0.0, min(1.0, (u - a) / 0.3)) * max(0.0, min(1.0, (b + 0.9 - u) / 0.9))


def khabar(model: dict, run, samay: Samay, count: dict, dikhao: dict) -> list:
    """What the screen shows in each step, in numbers: {stock: [drawn before, after]}, {flow: how much ran}. The checks read this."""
    out = []
    for a, _, b, t0, t1 in samay.rows:
        at = lambda s, u: [n for w, n in count[s] if w <= u + 1e-9][-1]
        out.append({"ginti": {s: [at(s, a), at(s, b)] for s in count},
                    "satah": {s: [run.par(s, t0) / float(c["bhara"]), run.par(s, t1) / float(c["bhara"])] for s, c in dikhao["cheez"].items() if c["roop"] == "satah"},
                    "beha": {f: run.par(f, t1, 2) - run.par(f, t0, 2) for f in model["dhaara"]}})
    return out


# ---- is it shown? ------------------------------------------------------------------------------------------------------
def jaanch(model: dict, dikhao: dict, world: dict) -> list:
    """Every way the picture would not show what the model and the lines say. Empty when it does."""
    try:
        got = drishya(model, dikhao, world)
    except (Galat, dhaara.Galat, taar.vastu.VastuError, ValueError) as exc:
        return [str(exc)]
    form = dict(dikhao, cheez=_roop(model, dikhao))
    out, run, places = [], dhaara.chalao(model, jaancho=False), jagahen(world)
    samay = Samay(form["kadam"], model["dt"] * model["steps"])
    for i, (k, now) in enumerate(zip(form["kadam"], got["khabar"]), 1):
        moved = {s for s, (a, b) in now["ginti"].items() if a != b} | {s for s, (a, b) in now["satah"].items() if abs(a - b) > 0.02} | {f for f, v in now["beha"].items() if v > 0 and f in form["kahan"]}
        shut = {f for f in form["kahan"] if f in model["dhaara"] and max(z[f] for z, _, _ in run.pal) <= 0}
        if not moved and not str(k.get("ruka") or "").strip():
            out.append(f"kadam {i}: nothing on the picture changes; run the model further, or say in ruka why it stands still")
        for name in k.get("kya") or []:
            if name not in moved | shut and not str(k.get("ruka") or "").strip():
                out.append(f"kadam {i}: the line speaks of {name}, which does not change while it is said")
    for s, rows in got["ginti"].items():
        ek, worst = form["cheez"][s]["ek"], 0.0
        for a, _, b, t0, t1 in samay.rows:
            worst = max(worst, abs([n for w, n in rows if w <= b + 1e-9][-1] * ek - run.par(s, t1)) / ek)
        step = max([m.get(s, 0) for m in (_ek_baar(f, {q: c for q, c in form["cheez"].items() if c["roop"] == "ginti"})[1] for f in model["dhaara"].values())] + [1])
        if worst > 0.5 * step + 0.51 + 0.5 * sum(s in {**f["se"], **f["tak"]} for f in model["dhaara"].values()):
            out.append(f"{s}: the number drawn is {worst:.1f} away from the model's own")
    for thing in got["cheezein"]:                         # every thing rests in its own place
        if thing["card"] != "jagah.bheed" or any(c["naam"] == got["kiski"][thing["naam"]] and c["roop"] != "ginti" for c in form["cheez"].values()):
            continue
        mine = [places[form["kahan"][s]] for s, c in form["cheez"].items() if c["naam"] == got["kiski"][thing["naam"]]]
        fx, fy, fd = (vastu.taar(thing["taar"][k]) for k in ("kx", "ky", "kd"))
        for i in range(int(thing["maan"]["n"])):
            for _, _, b, _, _ in samay.rows:
                v = i * thing["maan"]["per"] + b
                if fd(v) > 0.5 and min(p.door(fx(v), fy(v)) for p in mine) > 0.6 + 4.6 * thing["maan"]["r"] * any(p.rakba < CHHOTI for p in mine):
                    out.append(f"{thing['naam']} number {i + 1} stands outside its place at the end of a step")
                    break
    return out


def band_karo(model: dict, dikhao: dict, flow: str) -> tuple:
    """The same picture with one flow shut: (model, dikhao). What follows is the run's own answer."""
    if flow not in model["dhaara"]:
        raise Galat(f"{flow}: not a flow of this model")
    k = model["dhaara"][flow]["k"]
    shut = dhaara.agar(model, {f"dhaara/{flow}/k": "_band"})
    shut["khaane"] = {"_band": dict(model["khaane"][k], **{"fix": 0.0, "srot": "set", "why": "shut"}), **shut["khaane"]}
    shut["khaane"]["_band"].pop("expr", None)
    return shut, dict(dikhao, agar=flow)


def kaun_ruka(model: dict, flow: str, kam: float = 0.1) -> dict:
    """Shut one flow: which others all but stop ("ruka"), which run on ("chala"), which only slow ("dheema"), each with the share left of
    what it carries in the last tenth of the run. The end is asked, not the whole: what stands behind a shut part still fills up the
    empty seats before it stops too, and that first filling is not "it goes on"."""
    shut, _ = band_karo(model, {}, flow)
    a, b = dhaara.chalao(model, jaancho=False), dhaara.chalao(shut, jaancho=False)
    out, late = {"ruka": {}, "dheema": {}, "chala": {}}, int(0.9 * (len(a.pal) - 1))
    for f in model["dhaara"]:
        whole = a.pal[-1][2][f]
        if f == flow or whole <= 0:
            continue
        full, left = a.pal[-1][2][f] - a.pal[late][2][f], b.pal[-1][2][f] - b.pal[late][2][f]
        if full < 0.01 * whole:                           # it had ended by itself before that: then the whole run is asked
            full, left = whole, b.pal[-1][2][f]
        out["ruka" if left / full < kam else "chala" if left / full > 0.8 else "dheema"][f] = round(left / full, 3)
    return out
