"""A run of forces as a picture that moves: the place, the things, their arrows, their way, their bars, one clock (28 December 2026).

``bal`` finds how things move; this lays that run out in the thing cards, every number tied to the clock by a thread
(``taar``): nothing is typed twice, and at any moment the ball, its arrow and its bars are of one moment. The seventh task of
Astra counted 177 ideas of the four books that need such a model; of the 65 it left half done about 40 had their motion and
lacked only what stands beside it (energy bars, momentum bars, the parts of a vector, two things at once). These are here, for any
model of forces, by what is asked and never by a subject's name.

``dikhao`` says what is to be seen, all of it optional:
- ``cheez``: {id: {"naam", "roop": "gend" | "pahiya" | "dabba", "rang"}};
- ``teer``: [{"kiska": id, "kya": "bal" | "kul_bal" | "chaal" | "tvaran", "kaunsa": a force's id, "naam", "hisse": true (its parts too)}];
- ``khambe``: {"kya": "urja" | "momentum", "kiska": [ids] (all that move unless said), "garmi": true (what friction took), "disha": "x" | "y"};
- ``raah``: [ids] whose way is drawn; ``chhaap``: a mark after every this many seconds.
"""
from __future__ import annotations

import math

from . import vastu
from .saancha import bal, taar

ROOP = {"gend": 0, "pahiya": 1, "dabba": 2}
RANG = ("gold", "red", "purple", "green", "blue", "cyan")
TEER_RANG = {"chaal": "cyan", "tvaran": "purple", "kul_bal": "white", "bal": "red"}
GHADI = "Ghadi"


def _gol(v: float) -> float:
    """A step that is a round number: 1, 2 or 5 times a power of ten."""
    if v <= 0:
        return 1.0
    ten = 10.0 ** math.floor(math.log10(v))
    return next(k * ten for k in (1, 2, 5, 10) if k * ten >= v * (1 - 1e-9))


def drishya(model: dict, dikhao: dict | None = None, tasveer: str = "neela") -> dict:
    """The world of one run: {"tasveer", "cheezein": [...]} as ``vastu.things`` takes it. The clock's ``pal`` moves all of it."""
    dikhao, run = dikhao or {}, bal.chalao(model)
    chal = [i for i, x in model["cheezein"].items() if not x.get("thos")]
    pieces = [n for g in run.ghatna if g["kya"] == "toota" for n in g["tukde"]]
    unknown = [i for i in dikhao.get("cheez") or {} if i not in chal + pieces]
    if unknown:
        raise bal.Galat(f"dikhao: {', '.join(unknown)}: nothing here moves by that name (there are {', '.join(chal + pieces)})")
    T, all_ids = float(model["T"]), chal + pieces
    size = {i: float(model["cheezein"].get(i, {}).get("r", 0)) for i in all_ids}
    xs = [(s[0], size[i]) for p in run.pal for i, s in p["S"].items()]
    ys = [(s[1], size[i]) for p in run.pal for i, s in p["S"].items()]
    box = [min(x - r for x, r in xs), max(x + r for x, r in xs), min(y - r for y, r in ys), max(y + r for y, r in ys)]
    ground = [x for q in model.get("lagaav", []) if q["kism"] == "satah" and abs(q["n"][1]) > 0.999 for x in [float(model["cheezein"][q["kisne"]].get("jagah", (0, 0))[1])]]
    if ground and min(ground) == 0:
        box[2] = 0.0 if abs(box[2]) < 1e-3 * max(1.0, box[3]) else min(box[2], 0.0)
    level = max(y for y, _ in ys) - min(y for y, _ in ys) < 1e-6 * max(1.0, box[1] - box[0])      # it only goes along: the scale is along too
    bars = dikhao.get("khambe")
    room = (52.0, 38.0) if bars else (72.0, 38.0)
    for lo, hi, most in ((0, 1, room[0]), (2, 3, room[1])):      # a path straight up is given some width, so the scale stays one
        per = min(room[0] / max(box[1] - box[0], 1e-9), room[1] / max(box[3] - box[2], 1e-9))
        wide = box[hi] - box[lo]
        spare = max(0.08 * wide, (0.35 * most / per - wide) / 2)
        if level and lo == 2:
            spare = 0.0
        box[lo], box[hi] = box[lo] - (0 if lo == 2 and box[2] == 0 else spare), box[hi] + spare
    step = _gol((box[3] - box[2]) / 6)
    box = [round(v, 4) for v in box[:2]] + ([box[2], box[3]] if level else [math.floor(box[2] / step + 1e-6) * step, math.ceil(box[3] / step - 1e-6) * step])
    per = min(room[0] / (box[1] - box[0]), room[1] / (box[3] - box[2]))
    mid = [(box[0] + box[1]) / 2, (box[2] + box[3]) / 2]
    out = [{"naam": GHADI, "card": "naap.ghadi", "x": 90, "y": 14, "maan": {"pal": 0, "chakkar": max(1.0, _gol(T)), "size": 0.4, "aks": 5.2}},
           {"naam": "Maidan", "card": "naap.maidan", "x": 36 if bars else 47, "y": round(max(50.0, 100 - 100 / vastu.HIGH * (7 + 0.5 * per * (box[3] - box[2]))), 2) if 0.0 in ground and not level else 50, "maan": {"x_se": box[0], "x_tak": box[1], "y_se": round(box[2], 6), "y_tak": round(box[3], 6), "chaudai": room[0], "unchai": room[1],
                                                                                            "kadam": step, "zameen": 1 if 0.0 in ground else 0, "ank": 0 if level else 1, "ank_x": 1 if level else 0, "x_kadam": _gol((box[1] - box[0]) / 8)}}]
    clock = f"{{{GHADI}.pal}}"
    thread = lambda **puch: taar.bal_ki(run, puch)
    born = {n: g["t"] for g in run.ghatna if g["kya"] == "toota" for n in g["tukde"]}
    gone = {g["kise"]: g["t"] for g in run.ghatna if g["kya"] == "toota"}

    def seen(i) -> tuple:                                # a whole till it breaks, a piece from then on
        if i in gone:
            return {"hai": [[0, 1, 0], [gone[i], 1, 0], [gone[i], 0, 0]]}, {"dikhe": f"hai({clock})"}
        return ({"hai": [[0, 0, 0], [born[i], 0, 0], [born[i], 1, 0]]}, {"dikhe": f"hai({clock})"}) if i in born else ({}, {})
    for n, i in enumerate(dikhao.get("raah") or []):
        ways, jod = seen(i) if i in born else ({}, {})
        ways.update(tx=thread(kya="jagah", kiska=i, disha="x"), ty=thread(kya="jagah", kiska=i, disha="y"))
        out.append({"naam": f"{i} ka raasta", "card": "naap.raasta", "par": "Maidan", "taar": ways, "jod": dict(jod, tak=f"min({clock}, {gone[i]!r})" if i in gone else clock),
                    "maan": {"se": born.get(i, 0), "chhaap": float(dikhao.get("chhaap") or 0), "rang": "white"}})
    for n, i in enumerate(all_ids):
        said = (dikhao.get("cheez") or {}).get(i) or {}
        ways, jod = seen(i)
        ways.update(gx=thread(kya="jagah", kiska=i, disha="x"), gy=thread(kya="jagah", kiska=i, disha="y"))
        jod.update(x=f"gx({clock})", y=f"gy({clock})")
        if model["cheezein"].get(i, {}).get("phail"):
            ways["gk"], jod["kon"] = thread(kya="kon", kiska=i), f"gk({clock})"
        across = [vastu.taar(ways["gx"])(T * k / 40) for k in range(41)]
        side = 2 if level else 1 if max(across) - min(across) < 2 * step else 0      # its name keeps off its own way and its arrows
        out.append({"naam": i, "card": "naap.gola", "par": "Maidan", "taar": ways, "jod": jod,
                    "maan": {"r": size[i], "roop": ROOP[said.get("roop") or ("pahiya" if "gk" in ways else "gend")], "naam": str(said.get("naam") or ""), "naam_kahan": side, "rang": said.get("rang") or RANG[n % len(RANG)]}})
    naam = {i: str(((dikhao.get("cheez") or {}).get(i) or {}).get("naam") or i) for i in all_ids}
    colours = {x["naam"]: x["maan"]["rang"] for x in out if x["card"] == "naap.gola"}
    out += _teer(run, dikhao.get("teer") or [], clock, thread, seen, per, mid, room, colours, naam)
    if bars:
        out.append(_khambe(run, bars, all_ids, clock, thread, naam, colours))
    return {"tasveer": tasveer, "cheezein": out}


def _teer(run, asked, clock, thread, seen, per, mid, room, colours, naam) -> list:
    """The arrows, each at its own thing, all of one kind on one scale: the longest is a quarter of the picture's height. One arrow
    carries its number; of several each has its name at its tip and its number in a row at the top, where nothing moves over it."""
    out, longest, T = [], {}, run.model["T"]
    rows, likha = [], []
    for q in asked:
        puch = {k: q[k] for k in ("kya", "kiska", "kaunsa") if k in q}
        both = [thread(**puch, disha=d) for d in "xy"]
        kind = "bal" if q["kya"] in ("bal", "kul_bal") else q["kya"]
        fx, fy = map(vastu.taar, both)
        longest[kind] = max(longest.get(kind, 0), max(math.hypot(fx(T * i / 200), fy(T * i / 200)) for i in range(201)))
        rows.append((q, kind, both))
    for q, kind, (vx, vy) in rows:
        i, unit = q["kiska"], bal.PUCH[q["kya"]]
        scale = round(min(room[1] / 4 / max(longest[kind], 1e-9), 100), 6)
        ways, jod = seen(i)
        ways.update(vx=vx, vy=vy, gx=thread(kya="jagah", kiska=i, disha="x"), gy=thread(kya="jagah", kiska=i, disha="y"))
        jod.update(hat_x=f"(gx({clock}) - {mid[0]:.6f}) * {per:.6f}", hat_y=f"({mid[1]:.6f} - gy({clock})) * {per:.6f}")
        flat, up = (all(abs(k[1]) < 1e-9 and abs(k[2]) < 1e-9 for k in w) for w in (vy, vx))
        many = len(rows) > 1 or bool(q.get("hisse"))
        twin = sum(p["kya"] == q["kya"] and p.get("kaunsa", "") == q.get("kaunsa", "") for p, _, _ in rows) > 1 or len({p["kiska"] for p, _, _ in rows if p["kya"] == q["kya"]}) > 1      # the same of two things: each in its thing's colour
        base = {"per": scale, "sire_par": 1, "ank": 0 if many else 1, "ikai": unit, "rang": q.get("rang") or (colours.get(i) if twin else "") or TEER_RANG[q["kya"]], "naam": str(q.get("naam") or {"chaal": "v", "tvaran": "a", "kul_bal": "net F"}.get(q["kya"]) or q.get("kaunsa") or "F")}
        name = f"{i} {q['kya']} {q.get('kaunsa') or ''}".strip()
        if kind == "bal":                                # no force, no arrow, and no word where it was
            jod["dikhe"] = f"{jod.get('dikhe', '1')} * (abs(vx({clock})) + abs(vy({clock})) > {1e-6 * longest[kind]:.12f})"
        likho = lambda word, expr, colour: likha.append({"naam": f"{name} {word}", "card": "naap.ank", "taar": {k: ways[k] for k in ("vx", "vy")}, "jod": {"maan": f"agar(abs({expr}) < {1e-4 * longest[kind]:.12f}, 0, {expr})"}, "maan": {"naam": (f"{naam[i]}: " if twin else "") + word, "ikai": unit, "rang": colour}}) if many else None
        if flat or up:                                  # along one line: a sign says which way
            out.append({"naam": name, "card": "naap.teer", "par": "Maidan", "taar": ways, "jod": dict(jod, maan=f"{'vx' if flat else 'vy'}({clock})"), "maan": dict(base, maan=0, disha=0 if flat else 90, bina_sign=0 if q["kya"] in ("chaal", "tvaran") else 1)})
            likho(base["naam"], f"{'' if q['kya'] in ('chaal', 'tvaran') else 'abs'}({'vx' if flat else 'vy'}({clock}))", base["rang"])
            continue
        a, b = f"vx({clock})", f"vy({clock})"
        out.append({"naam": name, "card": "naap.teer", "par": "Maidan", "taar": ways, "maan": dict(base, maan=0), "jod": dict(jod, maan=f"sqrt({a} * {a} + {b} * {b})", disha=f"atan2({b}, {a}) * 180 / pi")})
        likho(base["naam"], f"sqrt({a} * {a} + {b} * {b})", base["rang"])
        if q.get("hisse"):
            for part, d in (("x", 0), ("y", 90)):
                hai = base["naam"] + ("ₓ" if part == "x" else "_y")
                beside = f"agar(abs(v{'y' if part == 'x' else 'x'}({clock})) > 0.2 * sqrt({a} * {a} + {b} * {b}), 1, 0)"      # where the whole lies along this part, one name stands at the tip
                out.append({"naam": f"{name} {part}", "card": "naap.teer", "par": "Maidan", "taar": ways, "jod": dict(jod, maan=f"v{part}({clock})", naam_dikhe=beside),
                            "maan": dict(base, maan=0, disha=d, mota=0.5, naam=hai, rang="gold" if part == "x" else "green")})
                likho(hai, f"v{part}({clock})", "gold" if part == "x" else "green")
    at = 3.0
    for x in likha[:4]:                                  # side by side at the top, left of the clock
        wide = (len(x["maan"]["naam"]) + len(x["maan"]["ikai"]) + 9) * 2.2 * 0.56
        x.update(x=round(at + wide / 2, 2), y=7)
        x["maan"]["aks"] = 2.2
        at += wide + 1.5
    return out + likha[:4]


def _khambe(run, bars, ids, clock, thread, naam, colours) -> dict:
    """The bars beside it: the energies of a system, or each thing's momentum along one way, with all of them together."""
    who, T = [i for i in bars.get("kiska") or ids], run.model["T"]
    grid = [T * i / 200 for i in range(201)]
    if bars.get("kya") == "momentum":
        way = bars.get("disha") or "x"
        ways = [(naam[i][:10], thread(kya="momentum", kiska=i, disha=way)) for i in who[:4]]
        more = dict({"kul": 2, "kul_naam": "total", "ikai": "kg m/s"}, **{f"rang{n}": colours[i] for n, i in enumerate(who[:4], 1)})
    elif bars.get("kya") == "urja":
        se = {"se": float(bars["se"])} if "se" in bars else {}
        ways = [("KE", thread(kya="gati_urja", kiska=who)), ("PE", thread(kya="sthiti_urja", kiska=who, **se))]
        pe = [k[1] for k in ways[1][1]]
        if max(pe) - min(pe) < 1e-6 * max(1.0, max(k[1] for k in ways[0][1])):      # it does not change here: it only stands in the way
            ways.pop()
        if bars.get("garmi"):                            # what the motion has lost: the whole at the start less the whole now
            left = [vastu.taar(k) for _, k in ways]
            start = sum(f(0) for f in left)
            ways.append(("heat", taar.bunno(lambda t: max(0.0, start - sum(f(t) for f in left)), [0, T] + [g["t"] for g in run.ghatna])))
        more = {"kul": 1, "kul_naam": "total", "ikai": "J"}
    else:
        raise bal.Galat("khambe: kya is urja or momentum")
    runs = [vastu.taar(k) for _, k in ways]
    low = min(0.0, *(f(t) for f in runs for t in grid), *(sum(f(t) for f in runs) for t in grid))
    high = max(1e-9, *(f(t) for f in runs for t in grid), *(sum(f(t) for f in runs) for t in grid))
    names = "abcd"
    return {"naam": "Khambe", "card": "naap.khambe", "x": 84, "y": 62, "taar": {f"q{names[n]}": k for n, (_, k) in enumerate(ways)}, "jod": {names[n]: f"q{names[n]}({clock})" for n in range(len(ways))},
            "maan": dict({k: 0 for k in names}, **{f"naam{n}": (ways[n - 1][0] if n <= len(ways) else "") for n in range(1, 5)}, se=round(low * 1.02, 6), tak=round(high * 1.02, 6), unchai=26, mota=round(min(5.0, 17.0 / (len(ways) + 1)), 2), **more)}


def chalo(model: dict, dheema: float = 1.0) -> dict:
    """The one change that plays it: the clock from 0 to the end, in as many seconds as it takes (``dheema`` times slower)."""
    return {"thing": GHADI, "maan": {"pal": float(model["T"])}, "ms": round(model["T"] * 1000 * dheema)}
