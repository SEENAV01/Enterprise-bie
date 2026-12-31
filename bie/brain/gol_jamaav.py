"""Where the bodies of a cycle stand in its picture: in a ring, one against the next, with what feeds them in its middle (31 December 2026).

Why. The slip of the Calvin cycle asked for a row "from left to right". Its regeneration enzyme has to touch the first station of the row and the last, the thylakoid and the fluid; no row can do that. Two pictures were drawn for it, both good to look at:
in one the round was open, in the other a thing would have leapt over a tray. The picture maker was at no fault: which bodies touch which is a graph, and a cycle's graph lies flat only as a ring. So code lays it out and says where each body stands.

``jamaav(slip)`` gives the ring and what stands in its middle, all round and outside; ``bolo`` says it in the words of the order (``dhaara_parchi.hukm``). Only for a round of open stations through three parts or more that change one thing into the next;
electrons that go round through the seats of a membrane keep the membrane's own picture. No subject is known here (a cycle of the cell, of nitrogen, of water, of an engine), no AI is asked."""
from __future__ import annotations

import math

KAM, ADHIK = 3, 9                                   # so many parts a ring has: fewer make no ring, more would each be too small to tap
CX, CY, RX, RY = 50.0, 52.0, 24.0, 32.0             # the oval, in percent of the picture's sides; round it is room for what comes from outside and goes out
KONE = ((-1, -1, "upper left"), (0, -1, "top"), (1, -1, "upper right"), (-1, 0, "left"), (1, 0, "right"), (-1, 1, "lower left"), (0, 1, "bottom"), (1, 1, "lower right"))


def jamaav(p: dict) -> dict | None:
    """{"ghera": [(name, x, y)] clockwise, parts and stations by turns, "beech": the place in the middle or "", "beech_ko": [who touches it], "zameen": the open ground they all stand in or "", "bahar": [[(name, x, y), ...]: from the ring outwards]},
    each name as the picture knows it, x and y in percent; None when this slip is no such cycle, or its bodies cannot lie flat so."""
    from . import ghatna_kahani as gkh, ghatna_khel as gk
    from .dhaara_parchi import _first, bheetar
    from .saancha import ghatna
    slip = gk.ek_ling(p)
    model = ghatna.se_parchi(slip)
    stops = gkh.gol(model)[:-1]                     # station, part, station, part ...
    parts, stations = stops[1::2], [ghatna._todo(k)[1] for k in stops[::2]]
    row = dict(zip([h["id"] for h in model["hisse"]], slip["hisse"]))
    khula = lambda n: bool(slip["jagah"][n].get("kahan")) and not slip["jagah"][n].get("chhota")
    held = {n for them in bheetar(slip).values() for n in them}
    if not KAM <= len(parts) <= ADHIK or len(set(stations)) != len(stations) or not all(khula(n) and n not in held for n in stations):
        return None
    if any(h.get("chalta") or h.get("gaadi") or h.get("chalata") or not h.get("kahan") for h in row.values()) or any(r.get("chhota") for r in slip["jagah"].values()):
        return None                                 # what walks, and what sits in a seat, is laid out by the scene it belongs to
    naam = {**{f: _first(h["kahan"]) for f, h in row.items()}, **{"@" + n: str(r["kahan"]) for n, r in slip["jagah"].items() if r.get("kahan")}}
    chhue = {f: {"@" + ghatna._todo(k)[1] for k in [*h["leta"], *h["deta"]]} & set(naam) for f, h in ((h["id"], h) for h in model["hisse"])}
    ring = [x for n, f in zip(stations, parts) for x in ("@" + n, f)]
    by = {j: [f for f in parts if j in chhue[f]] for j in naam if j[0] == "@" and j not in ring}
    many = sorted((j for j in by if len(by[j]) > 1), key=lambda j: -len(by[j]))
    ground = next((j for j in many if len(by[j]) == len(parts)), None)
    middle = [j for j in many if j != ground]
    if len(middle) > 1:
        return None
    # outside: a part that is not of the round stands at the one body of the ring that it touches, and what it alone touches lies beyond it
    chains, placed = [], {*ring, ground, *middle}
    for f in chhue:
        if f in ring:
            continue
        at, beyond = [j for j in chhue[f] if j in ring], [j for j in chhue[f] if j not in ring and j != ground]
        if len(at) != 1 or len(beyond) > 1 or any(j in placed for j in beyond):
            return None
        chains.append((at[0], [f, *beyond]))
        placed |= {f, *beyond}
    for j, who in by.items():
        if j not in placed and len(who) == 1:
            chains.append((who[0], [j]))
            placed.add(j)
    if set(naam) - placed or len({at for at, _ in chains}) != len(chains) or len(chains) > 4:
        return None
    # the ring is turned so that what lies outside it lies to its sides (the picture is wider than it is high): what comes in on the left, what goes out on the right
    gives = {j for h in model["hisse"] for j in ("@" + ghatna._todo(k)[1] for k in h["deta"])}
    aana = {at: -1 if not gives & set(them) else 1 for at, them in chains}
    step = 360 / len(ring)
    turns = [a * 15.0 for a in range(24)]
    angle = lambda x, t: math.radians(t + step * ring.index(x))
    t = min(turns, key=lambda t: (round(-sum(abs(math.sin(angle(at, t))) for at, _ in chains), 3), round(-sum(aana[at] * math.sin(angle(at, t)) for at, _ in chains), 3)))
    spot = lambda x, k: (round(CX + k * RX * math.sin(angle(x, t)), 0), round(CY - k * RY * math.cos(angle(x, t)), 0))
    return {"ghera": [(naam[x], *spot(x, 1.0)) for x in ring], "beech": naam[middle[0]] if middle else "", "beech_ko": [naam[f] for f in by[middle[0]]] if middle else [], "zameen": naam[ground] if ground else "",
            "bahar": [[(naam[at], *spot(at, 1.0)), *((naam[x], *(max(6.0, min(94.0, v)) for v in spot(at, (1.46, 1.86)[i]))) for i, x in enumerate(them))] for at, them in chains]}


def _kona(x: float, y: float) -> str:
    return next(said for a, b, said in KONE if (a, b) == ((x > CX + 6) - (x < CX - 6), (y > CY + 6) - (y < CY - 6)) or (a, b) == (0, 0))


def bolo(d: dict) -> list:
    """The layout in the order's plain English, a line for each of its parts."""
    at = lambda n, x, y: f"{n} ({_kona(x, y)}: its middle about {x:.0f}% across and {y:.0f}% down)"
    ring = d["ghera"]
    out = ["ARRANGED AS ONE CLOSED RING, a wide oval round the middle of the picture, whatever the words above say of left and right. Gone round clockwise, each body lies right against the next, edge to edge, with no gap anywhere: "
           + ", then ".join(at(*x) for x in ring) + f", and so back to {ring[0][0]}. Each is one compact body in its own place on the ring, and all are about as large."]
    if d["beech"]:
        out.append(f"IN THE MIDDLE of the ring: {d['beech']}, large enough that its edge lies against {' and '.join(d['beech_ko'])}.")
    if d["zameen"]:
        out.append(f"ALL ROUND the ring and between its bodies lies {d['zameen']}: every body of the ring stands in it.")
    for (first, *_), *them in d["bahar"]:
        out.append("OUTSIDE the ring, " + ", and beyond it, touching it, ".join(at(*x) for x in them) + f"; {them[0][0]} lies right against {first}, and {them[-1][0]} goes on to that edge of the picture.")
    return out
