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
draws), ``saath`` (the chord it goes with), ``kahan`` (a point's place on it: pehla, beech, doosra, or a number of its own),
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


def dabba_me(maan: dict, room: float) -> dict:
    """A box as wide as its words need (no wider than its place), and the line under its word in two when it is long: 57 letters in a
    box made for 20 were too small to read, or refused with all the rest of their world (28 December 2026)."""
    word, under = str(maan.get("naam") or ""), str(maan.get("neeche") or "")
    room, out, wide = min(max(room, 24), 90), {}, float(maan.get("chaudai", 24))
    need = lambda letters, size: 2.4 + 0.6 * size * letters
    letters = round(max(vastu.lambai(word), 0.6 * len(word)), 2)      # its real width: capitals are wider
    big = 2.4 + (2.8 if room >= 40 else 2.2) * letters
    if letters > 0.6 * len(word):
        out["naam_w"] = letters
    if need(len(under), 1.6) <= max(wide, room) or not under:
        want = max(big, need(len(under), 1.6))
    else:
        words = under.split()
        cut = min(range(1, len(words)), key=lambda i: max(len(" ".join(words[:i])), len(" ".join(words[i:]))), default=0)
        if cut:
            out.update({"neeche": " ".join(words[:cut]), "neeche2": " ".join(words[cut:]), "unchai": max(float(maan.get("unchai", 11)), 13)})
        want = max(big, need(max(len(out.get("neeche", under)), len(out.get("neeche2", ""))), 1.6))
    if want > wide:
        out["chaudai"] = round(min(want, room), 2)
    return out


def sheershak(maan: dict) -> dict:
    """A table's headings in two lines where one is too long for its column ("har metre ka average change" was half as big as the
    numbers under it), and as many columns as it has headings, not the card's own four."""
    heads = [h.strip() for h in str(maan.get("naam") or "").split("|")]
    out = {} if maan.get("khaane") or len(heads) < 2 else {"khaane": min(12, len(heads))}
    many = int(maan.get("khaane") or len(heads))
    if max(map(len, heads)) * 0.6 * 1.9 <= float(maan.get("chaudai", 80)) / many * 0.94 or maan.get("naam2"):
        return out
    first, second = [], []
    for h in heads:
        words = h.split()
        cut = min(range(1, len(words)), key=lambda i: max(len(" ".join(words[:i])), len(" ".join(words[i:]))), default=0) if len(h) > 9 else 0
        first.append(" ".join(words[:cut]) if cut else h)
        second.append(" ".join(words[cut:]) if cut else "")
    return dict(out, naam=" | ".join(first), naam2=" | ".join(second)) if any(second) else out


def _n(value) -> str:
    return f"({float(value):.10g})"


class Dhaaga(list):
    """A curve that is no single polynomial: its knots, [[x, y, slope], ...] (``saancha/taar.py``)."""


def dhalaan(chord: str, poly: list) -> tuple:
    """(the slope between a chord's two ends, the height of its middle) as expressions of the chord's own middle and gap:
    no division, so it is right at gap 0 too, where the chord is the tangent."""
    if isinstance(poly, Dhaaga):
        raise ValueError(f"{chord}: a chord or a tangent on a curve given by its points is not drawn by code")
    a, b, c, d = (float(x) for x in (list(poly) + [0, 0, 0, 0])[:4])
    t, g = f"{{{chord}.beech}}", f"{{{chord}.gap}}"
    slope = f"{_n(b)} + {_n(2 * c)} * {t} + {_n(d)} * (3 * {t} * {t} + {g} * {g} / 4)"
    middle = f"{_n(a)} + {_n(b)} * {t} + {_n(c)} * ({t} * {t} + {g} * {g} / 4) + {_n(d)} * ({t} * {t} * {t} + 3 * {t} * {g} * {g} / 4)"
    return slope, middle


def height(x: str, poly: list) -> str:
    """The curve's height over an expression of x; of a thread, by the thing's own copy of it (``ty``)."""
    if isinstance(poly, Dhaaga):
        return f"ty({x})"
    a, b, c, d = (float(v) for v in (list(poly) + [0, 0, 0, 0])[:4])
    return f"{_n(a)} + {x} * ({_n(b)} + {x} * ({_n(c)} + {x} * {_n(d)}))"


def motions(model: dict | None, thing: str, what: str = "x") -> list:
    """One thing's place (x), velocity (v) or acceleration (a), piece by piece: [(from, to, its polynomial)]."""
    from .saancha import gati
    out = []
    for p0, p1, poly, _ in gati.tukde(model or {}, thing):
        for _ in range({"x": 0, "v": 1, "a": 2}[what]):
            poly = gati._der(poly)
        out.append((p0, p1, poly))
    return out


def shuru_ki(model: dict | None, thing: str | None) -> float | None:
    """Where a thing's motion begins; None when the model has no such thing."""
    pieces = motions(model, thing) if thing and thing in ((model or {}).get("gati") or {}) else []
    return float(sum(float(c) * float(pieces[0][0]) ** k for k, c in enumerate(pieces[0][2]))) if pieces else None


def motion(model: dict | None, thing: str, what: str = "x") -> list:
    """The polynomial of one thing's place (x), velocity (v) or acceleration (a), when the model gives it in one piece."""
    pieces = motions(model, thing, what)
    if len(pieces) != 1 or len(pieces[0][2]) > 4:
        raise ValueError(f"{thing}: its motion is not one curve of the card's kind")
    return pieces[0][2]


UNIT_KA = ((r"m\s*(?:s\s*(?:⁻²|\^?-2)|/\s*s\s*(?:²|\^?2)\b|/\s*s²)", "a"), (r"(?:m|km|cm)\s*(?:s\s*(?:⁻¹|\^?-1)|h\s*⁻¹|/\s*(?:s|h|hr)\b)", "v"), (r"(?:m|km|cm)$", "x"))
NAAM_KA = ((r"a|acceleration", "a"), (r"v|u|velocity|speed", "v"), (r"x|s|y|position|displacement|distance", "x"))


def kya_hai(axis: str) -> str:
    """What a graph's upright axis measures, by its own unit and then its name: "v (m s⁻¹)" is a velocity. "x" when neither says.
    Every curve was drawn as a place, over a velocity's axis too (2.3's v–t graphs, 28 December 2026)."""
    unit = (re.findall(r"\(([^)]*)\)", str(axis or "")) or [""])[-1].strip().replace("−", "-")
    name = re.sub(r"\s*\([^)]*\)", "", str(axis or "")).strip().lower()
    return next((k for how, k in UNIT_KA if unit and re.match(how, unit)), "") or next((k for how, k in NAAM_KA if re.fullmatch(how, name)), "x")


def _axes(graph: str, cheezein: list) -> dict:
    return next((x.get("maan") or {} for x in cheezein if x.get("naam") == graph), {})


def poly_of(graph: str, cheezein: list, model: dict | None, naam: str = "") -> list:
    """The constants of the curve that is drawn on a graph (of the first one, or of the one named ``naam``: two curves on one graph are two
    motions): its thing's motion, or its own when it is nobody's (a curve that only shows a shape: "curves upward")."""
    curve = next(x for x in cheezein if x.get("par") == graph and x.get("card") == "naap.vakra" and naam in ("", x.get("naam")))
    if curve.get("dhaaga"):
        return Dhaaga(curve["dhaaga"])
    if curve.get("apni"):
        return [Fraction(str(v)) for v in curve["apni"]]
    return motion(model, curve["gati"], curve.get("kya") or kya_hai(_axes(graph, cheezein).get("y_naam")))


def _kahan(line: list | None, corners: list | None, high: float, axes: dict) -> list:
    """The moments at which a curve, or a line with corners, is at a height, inside the graph."""
    lo, hi, out = float(axes["x_se"]), float(axes["x_tak"]), []
    at = vastu.taar(line) if isinstance(line, Dhaaga) else (lambda t: sum(float(c) * t ** k for k, c in enumerate(line))) if line else (lambda t: float(sum(c * t ** k for k, c in enumerate(_seedha(corners, t))))) if corners else None
    if corners and not line:
        lo, hi = max(lo, corners[0][0]), min(hi, corners[-1][0])
    last = None
    for i in range(201) if at else ():
        t = lo + (hi - lo) * i / 200
        v = at(t) - high
        if abs(v) < 1e-9 or last is not None and last * v < 0:
            out.append(round(t, 6))
        last = v
    return out


KONE = 5                                            # the most corners a line of straight pieces has


def bindu_ke(cheezein: list, model: dict | None) -> list:
    """The graphs of curves given by their points (``gati.rekha``), each as high as its curve goes, and with no numbers along it when only the
    shape is known: a number nobody measured is never on the learner's screen, nor is a level on such a graph told in numbers."""
    names, out = (model or {}).get("cheezein") or {}, []
    for x in cheezein:
        its = [c["gati"] for c in cheezein if c.get("card") == "naap.vakra" and c.get("par") == x.get("naam") and (names.get(c.get("gati")) or {}).get("srot")] if x.get("card") == "naap.graph" else []
        if its:
            maan = dict(x.get("maan") or {})
            lo, hi = float(maan.get("x_se", 0)), float(maan.get("x_tak", 6))
            seen = [v for g in its for a, b, p in motions(model, g) for i in range(25) for t in [float(a) + (float(b) - float(a)) * i / 24] if lo - 1e-9 <= t <= hi + 1e-9 for v in [float(sum(float(c) * t ** k for k, c in enumerate(p)))]]
            if seen and max(seen) > float(maan.get("y_tak", 20)):
                step = tak_kadam(float(maan.get("y_se", 0)), max(seen), 6)
                maan["y_tak"] = round(math.ceil(max(seen) / step - 1e-9) * step, 10)
            if all(names[g]["srot"] == "shakl" for g in its):
                maan.update(ank=0, jaali=0)
            x = dict(x, maan=maan)
        out.append(x)
    bare = {x["naam"] for x in out if x.get("card") == "naap.graph" and (x.get("maan") or {}).get("ank") == 0}
    return [dict(x, maan=dict(x.get("maan") or {}, ank=0)) if x.get("par") in bare and x.get("card") == "naap.leti" else x for x in out]


def seedhe(cheezein: list, model: dict | None) -> list:
    """The things with every curve whose motion comes in several straight pieces (speeding up, then steady) given as the line with
    corners that it is: no single polynomial draws it, and a whole world stopped on it (2.3's v–t graph of a car, 28 December 2026). One
    that bends on the way, or is given by its points, runs on a thread."""
    out = []
    for x in cheezein:
        if x.get("card") == "naap.vakra" and not x.get("apni") and x.get("gati") in ((model or {}).get("gati") or {}):
            axes = _axes(x.get("par"), cheezein)
            by_points = bool(((model.get("cheezein") or {}).get(x["gati"]) or {}).get("srot") in ("kitab", "shakl"))      # its points are the graph's own: no velocity is taken of them
            kya = "x" if by_points else x.get("kya") or kya_hai(axes.get("y_naam"))
            pieces = motions(model, x["gati"], kya)
            maan = dict(x.get("maan") or {})
            lo, hi = float(maan.get("se", axes.get("x_se", 0))), float(maan.get("tak", axes.get("x_tak", 1e6)))
            if len(pieces) > 1:
                points: list = []
                for p0, p1, poly in pieces:
                    a, b = max(lo, float(p0)), min(hi, float(p1))
                    if by_points or any(float(c) for c in poly[2:]):
                        points = []
                        break
                    if a < b:
                        points += [(t, float(sum(float(c) * t ** k for k, c in enumerate(poly)))) for t in (a, b)]
                if not points and (by_points or any(float(c) for _, _, p in pieces for c in p[2:])):
                    from .saancha import taar as taar_
                    knots = taar_.gati_ki(model, x["gati"], kya)
                    maan.update(dhaaga=1, se=max(lo, knots[0][0]), tak=min(hi, knots[-1][0]))
                    out.append(dict(x, maan=maan, dhaaga=knots))
                    continue
                kept: list = []
                for q in points:                          # where two pieces meet is one corner; where they do not, the line jumps
                    if not kept or abs(q[0] - kept[-1][0]) > 1e-9 or abs(q[1] - kept[-1][1]) > 1e-9:
                        kept.append(q)
                if not 2 <= len(kept) <= KONE:
                    raise ValueError(f"{x['naam']}: the motion of {x['gati']} has {len(kept)} corners between {lo:g} and {hi:g}, at most {KONE}: give it a shorter part (se, tak)")
                x = dict(x, card="naap.tukde", maan={**{k: v for k, v in maan.items() if k in ("naam", "rang")}, "kone": len(kept), "tak": kept[-1][0],
                                                     **{f"{c}{i}": round(q["xy".index(c)], 10) for i, q in enumerate(kept, 1) for c in "xy"}})
        out.append(x)
    return out


def _kone(maan: dict) -> list:
    """The corners of a line of straight pieces: [(along, up)]; with its corners rounded (``gol``, the half width along), the points it goes through: a step is a slope, a corner a bend."""
    sharp = [(float(maan[f"x{i}"]), float(maan[f"y{i}"])) for i in range(1, int(maan.get("kone") or 4) + 1) if f"x{i}" in maan and f"y{i}" in maan]
    gol = float(maan.get("gol") or 0)
    if gol <= 0 or len(sharp) < 3:
        return sharp
    out = [sharp[0]]
    for p, k, q in zip(sharp, sharp[1:], sharp[2:]):
        if k[0] == p[0] or q[0] == k[0]:                 # a step: where its slope begins, or ends
            out.append((k[0] + gol, k[1]) if k[0] == p[0] else (k[0] - gol, k[1]))
            continue
        ml, mr = (k[1] - p[1]) / (k[0] - p[0]), (q[1] - k[1]) / (q[0] - k[0])
        out += [(k[0] + d, k[1] + ml * d + (mr - ml) * (d + gol) ** 2 / (4 * gol)) for d in (gol * i / 4 for i in range(-4, 5))]
    return [*out, sharp[-1]]


def _seedha(points: list, t: float) -> list:
    """The straight piece a moment lies in, as a polynomial; the one after a corner at the corner itself."""
    runs = [(p, q) for p, q in zip(points, points[1:]) if q[0] > p[0]]
    p, q = next(((p, q) for p, q in runs if p[0] <= t < q[0]), runs[-1])
    m = (q[1] - p[1]) / (q[0] - p[0])
    return [p[1] - m * p[0], m]


def height_kone(x: str, points: list) -> str:
    """The height of a line with corners over an expression of x."""
    runs = [(p, q) for p, q in zip(points, points[1:]) if q[0] > p[0]]
    out = height(x, _seedha(points, runs[-1][0][0]))
    for p, q in reversed(runs[:-1]):
        out = f"agar({x} < {_n(q[0])}, {height(x, _seedha(points, p[0]))}, {out})"
    return out


def gaps(cheezein: list, rows: list) -> list:
    """Every gap a chord of this film stands at: its first, and each a line sets."""
    first = [(x.get("maan") or {}).get("gap") for x in cheezein if x.get("card") == "naap.jeeva"]
    later = [(p.get("tak") or {}).get("gap") for r in rows for p in r.get("pal") or []]
    return sorted({float(g) for g in first + later if g is not None})


HIGH_OF = {"naap.graph": 46, "naap.talika": 40, "naap.board": 34, "naap.meter": 46, "naap.ghadi": 52, "naap.bhaag": 26, "naap.rekha": 20, "naap.teer": 14, "naap.dabba": 18}


def _lambi(board: dict) -> int:
    """The letters of the longest line a board will hold."""
    return max([len(str(v)) for k, v in (board.get("maan") or {}).items() if re.fullmatch(r"p\d", k)] + [int(board.get("lambi") or 0)])


CHHOTE = ("naap.ghadi", "naap.meter", "naap.dabba")


def _khaane_kitne(table: dict) -> int:
    maan = table.get("maan") or {}
    return max(int(maan.get("khaane") or 0), str(maan.get("naam") or "").count("|") + 1)


def nishani(axes: dict) -> bool:
    """A graph of signs and not of numbers: its upright axis is called "v" and says no unit (the book's Fig 2.5: v₀, t, v − v₀)."""
    return bool(re.fullmatch(r"\s*\w\s*", str(axes.get("y_naam") or "")))


def wahi_naap(line: str, naam: str) -> bool:
    """Whether an arrow is the very quantity its line measures ("v" on "v (m s⁻¹)"): it stands from nought to its value. One of the
    line's unit with another name ("Δx" on "x (m)"), or with none, is a change: from one value to another."""
    name = str(naam or "").strip()
    return bool(name) and name in (kya_hai(str(line or "")), re.split(r"\s*[,(]", str(line or ""))[0].strip())


def khadi(x: dict) -> bool:
    """A number line that stands up (a height, a depth, a level)."""
    return x.get("card") == "naap.rekha" and float((x.get("maan") or {}).get("khadi") or 0) > 0.5


LAUTA = re.compile(r"(?i)\b(?:aat[aei]|laut\w*|girt[aei]|utart[aei]|wapas\w*)\b")
LAUT = re.compile(rf"(?i)\b(?:jaat[aei]|chadht[aei])\b|{LAUTA.pattern[4:]}")
KHADI_LAMBI = 35                    # how tall such a line stands


TEER_KA_NAAM = 3.4      # an arrow's name under its head, in hundredths of the picture's width
ZAMEEN_PAR = {"hat_x": 34.0, "hat_y": 29.3, "size": 1, "chaudai": 31}      # an upright line in its real place: its top is clear of a question at the picture's head, and what goes down from its foot is clear of the subtitles
JAGAH = "jagah"                      # the ground of a world whose line is measured in a real place (``zameen``)


def _ghadi_aur_likha(two: list) -> bool:
    """A clock or a dial and a working (or a narrow table), and nothing else: both are tall."""
    kinds = {x["card"]: x for x in two}
    likha = kinds.get("naap.board") or kinds.get("naap.talika")
    return len(two) == 2 and bool(likha) and bool({"naap.ghadi", "naap.meter"} & set(kinds)) and (_lambi(likha) <= 34 if likha["card"] == "naap.board" else _khaane_kitne(likha) <= 3)


def khaane_do(alone: list, jagah: bool = False) -> dict:
    """Where the things that stand by themselves go: {naam: (x, y, width)}, percent. One has the middle; a graph has the left and
    the others a column at its right (under it the subtitles would cover them); without a graph they stand one over another. A line
    that stands up has a column of its own at the left: its marks, bars and arrows are at its right."""
    up = [x for x in alone if khadi(x)]
    if up:
        rest = [x for x in alone if x not in up]
        if not rest:
            if jagah and len(up) == 1:
                return {up[0]["naam"]: (44, 52, 31)}
            return {x["naam"]: (36 if len(up) == 1 else (22, 66)[i % 2], 44, KHADI_LAMBI) for i, x in enumerate(up)}
        graph = next((x for x in rest if x["card"] == "naap.graph"), None)
        if jagah and len(up) == 1 and not graph:       # the building is seen beside its line: both have room
            return {up[0]["naam"]: (35, 52, 31), **{x["naam"]: (82, 26 + 40 * i / max(1, len(rest) - 1) if len(rest) > 1 else 44, 32) for i, x in enumerate(rest)}}
        out = {x["naam"]: (20 + 4 * i, 44, KHADI_LAMBI) for i, x in enumerate(up)}
        others = [x for x in rest if x is not graph]
        out.update({graph["naam"]: (72, 32, 38)} if graph else {})      # its axis's arrow and name are in the picture too (2.3 g line 30)
        out.update({x["naam"]: (79, (76 if graph else 26 + 40 * i / max(1, len(others) - 1) if len(others) > 1 else 44), 38) for i, x in enumerate(others)})
        return out
    if len(alone) == 1:
        one = alone[0]
        if one["card"] == "naap.seedhi":                  # its names stand over it, and the arc under it
            return {one["naam"]: (50, float(one.get("y") or 58), float((one.get("maan") or {}).get("chaudai") or 86))}
        return {one["naam"]: (50, 36 if one["card"] == "naap.graph" else 60 if jagah and one["card"] == "naap.rekha" else 50, 84 if one["card"] == "naap.talika" and _khaane_kitne(one) > 4 or one["card"] == "naap.board" and _lambi(one) > 34 else 64)}
    if len(alone) > 1 and all(x["card"] in CHHOTE for x in alone) and (len(alone) > 2 or any(x["card"] != "naap.dabba" for x in alone)):      # five boxes one under another ran out of the picture (2.4a line 40)
        many = len(alone)
        rows_ = [alone] if many < 6 else [alone[: (many + 1) // 2], alone[(many + 1) // 2:]]
        return {x["naam"]: (round(6 + 88 * (i + 0.5) / len(row), 1), 44 if len(rows_) == 1 else (28, 62)[j], max(15, min(34, round(88 / len(row) - 2)))) for j, row in enumerate(rows_) for i, x in enumerate(row)}
    graphs = [x for x in alone if x["card"] == "naap.graph"]
    if len(graphs) in (3, 4):                         # a figure of three or four small graphs: three in a row, four in two rows
        spots = [(19, 34, 25), (51, 34, 25), (83, 34, 25)] if len(graphs) == 3 else [(27, 24, 35), (77, 24, 35), (27, 62, 35), (77, 62, 35)]
        rest = [x for x in alone if x not in graphs]
        return {**{g["naam"]: s for g, s in zip(graphs, spots)}, **{x["naam"]: (51 if len(graphs) == 3 else 50, 80, 60) for x in rest}}
    if len(graphs) == 2:                              # two graphs side by side, alike; what else stands is under them
        rest = [x for x in alone if x not in graphs]
        return {graphs[0]["naam"]: (27, 36, 38), graphs[1]["naam"]: (77, 36, 38), **{x["naam"]: ((27, 77)[i % 2], 76, 38) for i, x in enumerate(rest)}}
    main = next(iter(graphs), None)
    table = next((x for x in alone if x["card"] == "naap.talika" and _khaane_kitne(x) > 3), None)      # two or three columns stand in the narrow column like anything else
    if not graphs and len(alone) == 2 and {x["card"] for x in alone} == {"naap.board", "naap.talika"}:      # a working and its table stand side by side: one over the other both were too small to read (2.3f line 7)
        board, table_ = sorted(alone, key=lambda x: x["card"])
        if _khaane_kitne(table_) <= 3 and _lambi(board) <= 34:
            return {board["naam"]: (30, 48, 56), table_["naam"]: (80, 48, 36)}
    if main and table:                                # a table beside its graph: the graph shows one row at a time
        rest = sorted((x for x in alone if x is not main and x is not table), key=lambda x: x["card"] == "naap.board")
        under = lambda x, i: (30, 74, 57) if x["card"] == "naap.board" or i else (82, 74, 28)      # under one of the two, never across both
        return {table["naam"]: (30, 38, 57), main["naam"]: (82, 38, 28), **{x["naam"]: under(x, i) for i, x in enumerate(rest)}}
    rest = [x for x in alone if x is not main]
    small_ = [x for x in rest if x["card"] in CHHOTE]
    if not main and len(small_) > 2 and len(rest) - len(small_) == 1 and rest[0]["card"] and all(x["card"] == "naap.dabba" for x in small_):      # five boxes and the equation that joins them: the boxes in a row, the board under them (2.4a line 41)
        return {**{x["naam"]: (round(4 + 92 * (i + 0.5) / len(small_), 1), 24, max(15, min(30, round(92 / len(small_) - 1.5)))) for i, x in enumerate(small_)}, **{x["naam"]: (50, 66, 70) for x in rest if x not in small_}}
    low = None
    if main:                                          # a long word in capitals is too small in the narrow column too;  a fraction is wide, a long line is too small to read in the narrow column, and so are three things in it: one goes under the graph
        low = next((x for x in rest if x["card"] == "naap.bhaag" or x["card"] == "naap.dabba" and vastu.lambai((x.get("maan") or {}).get("naam") or "") > 12), None) or next((x for x in rest if x["card"] == "naap.board" and (len(rest) > 2 or _lambi(x) > 20)), None)
    elif (len(rest) > 2 or _ghadi_aur_likha(rest)) and any(x["card"] in CHHOTE for x in rest) and any(x["card"] not in CHHOTE for x in rest):      # a dial or a clock stands beside the others, not under them; also beside a working alone: one over the other both were small in the middle of an empty picture (2.3 g lines 33 to 36)
        wide, small = [x for x in rest if x["card"] not in CHHOTE], [x for x in rest if x["card"] in CHHOTE]
        return {**{x["naam"]: (36, 50, 58) for x in wide}, **{x["naam"]: (83, 50, 26) for x in small}}
    rest = [x for x in rest if x is not low]
    many = len(rest)
    if main:
        ys = {1: [62], 2: [30, 64], 3: [18, 44, 70]}.get(many, [14 + 60 * i / max(1, many - 1) for i in range(many)])
        mid = 37 if rest else 50
        out = {main["naam"]: (mid, 36, 54)}
        out.update({x["naam"]: (83, y, 28) for x, y in zip(rest, ys)})
        out.update({low["naam"]: (mid, 74, 54)} if low else {})
        return out
    need = [HIGH_OF.get(x["card"], 20) for x in rest]
    room, at, out = max(0.0, 78 - sum(need)) / (many + 1), 4.0, {}
    for x, high in zip(rest, need):
        at += room
        out[x["naam"]] = (50, min(96.0, round(at + high / 2, 2)), 80 if x["card"] in ("naap.talika", "naap.board") else 64)
        at += high
    return out


def duniya(cheezein: list, model: dict | None = None, rows: list = (), tasveer: str = "neela", upar: float = 1.5, sirf=None) -> dict:
    """The world of a film's measuring things, every number that follows another tied to it (``jod``), laid out by code.
    ``rows``: the soch's lines, for the range a scale must show. ``upar``: the room kept free at the picture's head (big words).
    ``sirf``: the things that stand by themselves which share the picture now; the others are not there and take no room."""
    cheezein = seedhe(bindu_ke(cheezein, model), model)
    out, poly, chords, owners = [], {}, {}, {x["naam"]: x.get("gati") for x in cheezein}
    kone = {x["par"]: _kone(dict(vastu.defaults(vastu.film_cards()["naap.tukde"]), **(x.get("maan") or {}))) for x in cheezein if x.get("card") == "naap.tukde" and x.get("par")}
    order = {c: k for k, c in enumerate(("naap.graph", "naap.rekha", "naap.vakra", "naap.jeeva"))}
    last = lambda x: x.get("card") == "naap.bhaag" and bool(x.get("saath")) or x.get("card") == "naap.teer" and bool(x.get("par"))      # what is tied to another thing comes after it
    given = sorted(cheezein, key=lambda x: (last(x), bool(x.get("par")), order.get(x.get("card"), 9)))
    places = khaane_do([x for x in given if not x.get("par") and (sirf is None or x["naam"] in sirf)], tasveer == JAGAH)
    places.update({x["naam"]: (50, 50, 64) for x in given if not x.get("par") and x["naam"] not in places})
    side = lambda x: places.get(x["naam"], (50, 50, 64))[2] < 40
    for one in given:
        thing = {"naam": one["naam"], "card": one["card"], "maan": dict(one.get("maan") or {})}
        maan, jod, par = thing["maan"], {}, one.get("par") or ""
        if par:
            thing["par"] = par
        else:
            thing.update(x=places[one["naam"]][0], y=places[one["naam"]][1])
        if one["card"] == "naap.graph":
            narrow = places[one["naam"]][2]
            maan.setdefault("chaudai", narrow)
            maan.setdefault("unchai", 14 if narrow == 35 else 22 if narrow == 25 else 30)
            maan.setdefault("jaali", 1)
            for end in "xy":
                own = tak_kadam(maan[f"{end}_se"], maan[f"{end}_tak"], 4 if narrow <= 35 else 10)
                maan[f"{end}_kadam"] = max(own, float(maan.get(f"{end}_kadam") or 0)) if narrow <= 35 else maan.get(f"{end}_kadam", own)      # a small graph has room for few numbers
        if one["card"] == "naap.rekha":
            reads = next((x for x in cheezein if x.get("par") == one["naam"] and x.get("kahan") == "slope"), None)
            chord = next((x for x in cheezein if reads and x["naam"] == reads.get("saath")), None)
            if chord and "se" not in maan:            # wide enough for every value its dot reads, with room for the names
                a, b, c, d = (float(v) for v in (list(poly_of(chord["par"], cheezein, model)) + [0, 0, 0, 0])[:4])
                t = float((chord.get("maan") or {}).get("beech"))
                said = [b + 2 * c * t + d * (3 * t * t + g * g / 4) for g in gaps(cheezein, rows)]
                room = (max(said) - min(said) or abs(said[0]) * 0.1 or 1) / 2
                step = tak_kadam(min(said) - room, max(said) + room, 4 if side(one) else 8)
                maan.update(se=round(math.floor((min(said) - room) / step + 1e-6) * step, 10),
                            tak=round(math.ceil((max(said) + room) / step - 1e-6) * step, 10), kadam=step)
            maan.setdefault("chaudai", (places[one["naam"]][2] if tasveer == JAGAH else KHADI_LAMBI) if khadi(one) else min(26, places[one["naam"]][2]) if side(one) else 64)
            if side(one) and maan.get("naam") and not khadi(one):        # a short scale has no room for a name and its unit in brackets
                maan["naam"] = re.sub(r"\s*\([^)]*\)", "", str(maan["naam"])).strip()
            maan.setdefault("kadam", tak_kadam(maan["se"], maan["tak"], 4 if side(one) and not khadi(one) else 8))
            maan.setdefault("naam_neeche", 1)         # over the line stand the bars, marks and arrows: its name lay under them ("doori (m)" under a green bar, 2.3b)
        if one["card"] == "naap.dabba":
            maan.update(dabba_me(maan, places[one["naam"]][2] if one["naam"] in places else 28))
        if one["card"] in ("naap.board", "naap.talika"):
            maan.setdefault("chaudai", places[one["naam"]][2])
            if one["card"] == "naap.talika":
                maan.update(sheershak(maan))
            if one["card"] == "naap.talika" and places[one["naam"]][2] < 70:
                maan.setdefault("aks", 1.55)
            elif side(one):
                maan.setdefault("aks", 2.4)
                maan.setdefault("unchai", 4.6)
        if one["card"] == "naap.vakra":
            poly[one["naam"]] = poly_of(par, cheezein, model, one["naam"])
            poly.setdefault(par, poly[one["naam"]])      # what stands on the graph and names no curve is of its first one
            low = next(float(x["maan"]["x_se"]) for x in out if x["naam"] == par)
            maan.setdefault("se", low)
            maan.setdefault("tak", next(float(x["maan"]["x_tak"]) for x in out if x["naam"] == par))
        if one["card"] in CURVES:
            its = poly.get(one["naam"]) or poly.get(par)
            axes = next((x["maan"] for x in out if x["naam"] == par), {})
            own = motions(model, one["gati"], kya_hai(axes.get("y_naam"))) if one["card"] == "naap.jeeva" and one.get("gati") in ((model or {}).get("gati") or {}) else []
            if own and not any(x.get("card") == "naap.vakra" and x.get("par") == par and x.get("gati") == one["gati"] for x in cheezein):      # its own thing's motion, when the curve that stands there is another's
                mid = float(maan.get("beech", 0))
                its = next((p for a, b, p in own if float(a) <= mid < float(b)), own[-1][2])
                poly[one["naam"]] = its
            elif its is None and kone.get(par):       # on a line with corners it touches the straight piece it stands at
                mid, half = float(maan.get("beech", 0)), float(maan.get("gap", 2)) / 2
                its = _seedha(kone[par], mid)
                if any(mid - half < x < mid + half for x, _ in kone[par][1:-1]) and half:
                    raise ValueError(f"{one['naam']}: a chord across a corner of the line is not drawn: let it stand in one straight piece")
                poly[one["naam"]] = its
            if its is None:
                raise ValueError(f"{one['naam']}: it needs the curve it belongs to on {par}: list that curve too")
            if isinstance(its, Dhaaga) and one["card"] != "naap.vakra":      # a chord or a tangent stands in one stretch between two points: that stretch is one cubic
                half = float(maan.get("gap", 2)) / 2
                mids = [float(maan.get("beech", 0))] + [float(p["tak"]["beech"]) for r in rows for p in r.get("pal") or [] if p.get("cheez") == one["naam"] and isinstance(p.get("tak"), dict) and p["tak"].get("beech") is not None]
                bits = [p for a, b, p in motions(model, one.get("gati") or next(x["gati"] for x in cheezein if x.get("card") == "naap.vakra" and x.get("par") == par))
                        if all(float(a) - 1e-9 <= m - half and m + half <= float(b) + 1e-9 for m in mids)]
                if not bits:
                    raise ValueError(f"{one['naam']}: a chord or a tangent on a curve given by its points stands between two of them, and stays there")
                its = poly[one["naam"]] = bits[0]
            if isinstance(its, Dhaaga):
                thing["taar"], its = {"ty": list(its)}, []
            maan.update({k: float(v) for k, v in zip("abcd", list(its) + [Fraction(0)] * 4)})
        if one["card"] == "naap.jeeva":
            chords[one["naam"]] = par
            on = next((x["maan"] for x in out if x["naam"] == par), {})
            room = float(on.get("x_tak", 4)) - float(on.get("x_se", 0))
            maan.setdefault("lamba", round(room / (8 if float(maan.get("gap", 2)) else 4), 6))      # how far it runs past its points: of its own graph
            maan.setdefault("ank", 0)
        follows = one.get("saath") or next((c for c, p in chords.items() if p == par), "") or (next(iter(chords), "") if one["card"] == "naap.bindu" and one.get("kahan") == "slope" else "")
        curve = poly.get(follows) or next((poly[x["naam"]] for x in cheezein if one.get("gati") and x.get("card") == "naap.vakra" and x.get("par") == par and x.get("gati") == one["gati"] and x["naam"] in poly), None) or poly.get(chords.get(follows) or par)
        if one["card"] == "naap.bindu":
            place = str(one.get("kahan") if one.get("kahan") is not None else "")
            if place == "slope":                      # a dot on a number line that reads the chord's slope
                jod["maan"] = dhalaan(follows, curve)[0]
            elif place in ("pehla", "doosra", "beech"):
                x = f"{{{follows}.beech}}" + {"pehla": f" - {{{follows}.gap}} / 2", "doosra": f" + {{{follows}.gap}} / 2", "beech": ""}[place]
                jod["maan"], jod["uncha"] = x, height(f"({x})", curve)
            elif not place and curve and "maan" in maan and "uncha" not in maan:      # given by its moment alone: it stands on the curve, not on the axis
                jod["uncha"] = height(f"{{{one['naam']}.maan}}", curve)      # and stays on it while it moves
            elif re.fullmatch(r"[-−]?\d+(?:\.\d+)?", place):
                maan["maan"] = float(place.replace("−", "-"))
                if curve and "uncha" not in maan:        # given its height too, it stands there: D at the foot of the dashed line, E on the upright axis (Figure 11.10: both had gone up onto the curve)
                    jod["uncha"] = height(f"{{{one['naam']}.maan}}", curve)
            on_ = lambda t: next((_seedha(kone[par], p[0]) for p, q in zip(kone[par], kone[par][1:]) if p[0] - 1e-9 <= t <= q[0] + 1e-9), None) if kone.get(par) else None
            if not curve and "uncha" in maan and "maan" in maan and on_(float(maan["maan"])) and abs(sum(float(k) * float(maan["maan"]) ** i for i, k in enumerate(on_(float(maan["maan"])))) - float(maan["uncha"])) < 1e-6:
                maan.pop("uncha")                     # given by its two numbers, and they are a point of the line: it keeps to the line when it moves (2.4b line 33)
            if not curve and kone.get(par) and "uncha" not in maan and "uncha" not in jod and "maan" in maan and place not in ("slope", "pehla", "doosra", "beech"):
                jod["uncha"] = height_kone(f"{{{one['naam']}.maan}}", kone[par])
            maan.setdefault("ank", 1 if place == "slope" else 0)
            if any(x["naam"] == par and x["card"] == "naap.graph" for x in out):
                maan["ank"] = 0                       # on a graph a dot has two numbers, and one alone over it is read as its height (2.3c line 44)
        if one["card"] == "naap.patti" and follows:
            thing["dy"] = 25
            maan.setdefault("mota", 2)
            if one.get("alag"):                       # a bar that goes by itself (an interval said before its chord comes): only its start
                at = next(x for x in out if x["naam"] == follows)["maan"]
                maan.update(shuru=float(at["beech"]) - float(at["gap"]) / 2, lambai=float(at["gap"]))
            else:
                jod = {"shuru": f"{{{follows}.beech}} - {{{follows}.gap}} / 2", "lambai": f"{{{follows}.gap}}"}
        if one["card"] == "naap.kshetra":            # the area under the line that stands there, not one typed beside it (strips under v = 2t lay under a curve that bends, 2.3h)
            level = next((x["naam"] for x in out if x.get("par") == par and x["card"] == "naap.leti"), "")
            if isinstance(poly.get(par), Dhaaga):
                raise ValueError(f"{one['naam']}: the area under a curve given by its points is not drawn by code")
            its_line = list(poly.get(par) or (_seedha(kone[par], float(maan.get("se", 0))) if kone.get(par) else []))
            flat = "y0" in maan and "m" in maan and not float(maan["m"]) and not float(maan.get("c") or 0) and any(float(v) for v in its_line[1:])      # given level under a line that is not: a rectangle ("OACD" under AB came out as the whole area, 2.4b line 18)
            if its_line and not flat:
                maan.update({k: float(v) for k, v in zip(("y0", "m", "c", "d"), its_line + [0] * (4 - len(its_line)))})
            elif level and "y0" in maan and abs(float(maan["y0"]) - float(next(x for x in out if x["naam"] == level)["maan"].get("maan", 0))) < 1e-9:
                jod["y0"] = f"{{{level}.maan}}"
        if one["card"] == "naap.patti" and not follows and any(x["naam"] == par and x["card"] == "naap.rekha" for x in out):      # a second bar of one number line stands over the first ("Δx" and "distance" lay on each other, 2.3i)
            level = [x["naam"] for x in cheezein if x.get("card") == "naap.patti" and x.get("par") == par].index(one["naam"])
            if level and not khadi(next(x for x in out if x["naam"] == par)):
                thing["dy"] = -6.4 * level
        its_curve = poly.get(one.get("saath")) or poly.get(chords.get(one.get("saath")))
        if one["card"] == "naap.bhaag" and one.get("saath") in chords and its_curve:      # Δx over Δt of that chord: both move with it (at gap 0 there is no fraction: it keeps 1 under it, and is not shown)
            own = one["saath"]
            jod = {"neeche": f"agar({{{own}.gap}} > 0, {{{own}.gap}}, 1)", "upar": f"({dhalaan(own, its_curve)[0]}) * agar({{{own}.gap}} > 0, {{{own}.gap}}, 1)"}
        if one["card"] == "naap.teer":
            on = next((x for x in out if x["naam"] == par and x["card"] == "naap.rekha"), None)
            if abs(float(maan.get("disha", 0))) == 1:   # "1" and "−1" were meant for right and left; the card's direction is in degrees
                maan["maan"] = abs(float(maan.get("maan", 0))) * (1 if float(maan["disha"]) > 0 else -1)
                maan["disha"] = 0
            if on:                                    # on a number line it starts at the thing it belongs to, or at the value it is said to start at; a length on that line's own scale is as long as it is there
                up = khadi(on)
                unit = (re.findall(r"\(([^)]*)\)", str(on["maan"].get("naam") or "")) or [""])[-1]
                long = float(on["maan"].get("chaudai") or KHADI_LAMBI)
                its = next((x["naam"] for x in out if x.get("par") == par and x["card"] in ("naap.bindu", "naap.gaadi") and one.get("gati") and owners.get(x["naam"]) == one["gati"]), "")
                movers = [x["naam"] for x in out if x.get("par") == par and x["card"] in ("naap.bindu", "naap.gaadi") and owners.get(x["naam"])]
                its = its or (movers[0] if len(movers) == 1 and one.get("gati") else "")      # of a car told with another of its runs: the arrow is still that car's, it stood in the middle of the road (2.4 a line 26)
                part = lambda v: f"({v} - {{{par}.se}}) / ({{{par}.tak}} - {{{par}.se}}) * {{{par}.chaudai}}"
                spot_ = lambda v: ("hat_y", f"clamp({{{par}.chaudai}} / 2 - {part(v)}, -59, 59)") if up else ("hat_x", f"{part(v)} - {{{par}.chaudai}} / 2")
                tail = float(str(one["kahan"]).replace("−", "-")) if re.fullmatch(r"[-−]?\d+(?:\.\d+)?", str(one.get("kahan", ""))) else None
                own = bool(unit) and unit == maan.get("ikai")
                if up:
                    maan["disha"] = 90
                    maan.setdefault("sire_par", 0 if own else 1)      # a height that is gone is said beside its middle, as on a drawing; a velocity at its tip
                else:
                    its_name = lambda x: str((x.get("maan") or {}).get("naam") or "")
                    heads = [x for x in cheezein if x.get("card") == "naap.teer" and x.get("par") == par]
                    row = lambda x: x["naam"] if str((x.get("maan") or {}).get("ikai") or "") == unit and wahi_naap(on["maan"].get("naam"), its_name(x)) else its_name(x)      # several values of the scale's own quantity all begin at nought: each on its own row (2.3d line 40)
                    level = list(dict.fromkeys(row(x) for x in heads)).index(row(one))      # v and a of one ball stand one over the other, not one on the other
                    thing["dy"] = -6 - 5 * level       # over the line, not on it
                if own:                               # a change of place begins where its thing began and does not go along with it; when the scale comes nearer, it does too
                    maan.setdefault("naam", "")       # a change with no name of its own is not "v" (2.3c line 34)
                    if tail is None and wahi_naap(on["maan"].get("naam"), maan["naam"]):      # the quantity itself: from nought ("v = 4 m s⁻¹" went from −3 to 1, 2.3c line 34)
                        tail = min(float(on["maan"]["tak"]), max(float(on["maan"]["se"]), 0.0))
                    begin = tail if tail is not None else shuru_ki(model, one.get("gati"))
                    maan.setdefault("se_par", float(on["maan"]["se"]) if begin is None else begin)
                    jod.update([spot_(f"{{{one['naam']}.se_par}}")])
                    if "per" not in maan:
                        jod["per"] = f"clamp({{{par}.chaudai}} / ({{{par}.tak}} - {{{par}.se}}), 0.000001, 100)"
                elif its and "kahan" not in one:      # the velocity of what goes along this line: the arrow starts at it, and goes with it
                    jod.update([spot_(f"{{{its}.maan}}")])
                    me, same = one["naam"], [x for x in cheezein if x.get("card") == "naap.teer" and x.get("par") == par and str((x.get("maan") or {}).get("ikai") or "") == str(maan.get("ikai") or "")]
                    if up and tasveer == JAGAH and len(same) == 1:      # on the ground an arrow downwards ends at the ground, it does not go into it under the subtitles (2.4 g lines 13 to 15); two of one quantity stay one over and one under it (2.4h line 25: "30 neeche, 20 upar")
                        jod["hat_y"] = re.sub(r", 59\)$", f", {{{par}.chaudai}} / 2 + agar({{{me}.maan}} < 0, {{{me}.maan}} * {{{me}.per}} - {TEER_KA_NAAM}, 0))", jod["hat_y"])
                elif tail is not None:
                    jod.update([spot_(_n(tail))])
                if not own and "per" not in maan:     # another quantity than the scale's: its longest is a third of the line, so that it is seen (an arrow of 1 m s⁻² was a dot, 2.3g)
                    longest = max([abs(float(v)) for x in cheezein if x.get("card") == "naap.teer" and x.get("par") == par and str((x.get("maan") or {}).get("ikai") or "") == str(maan.get("ikai") or "")
                                   for v in [(x.get("maan") or {}).get("maan", 10), *(x.get("lambaiyan") or [])]] + [1e-9])
                    maan["per"] = round((long / 6 if up else min(long / (5 if its else 3), 9 * longest)) / longest, 6)      # one that goes along with its thing needs room at both ends
            field, balls = next((x for x in out if x["naam"] == par and x["card"] == "naap.maidan"), None), [x["naam"] for x in out if x.get("par") == par and x["card"] == "naap.gola"]
            if field and len(balls) == 1 and "per" not in maan:      # in a field with one thing in it the arrow is at that thing, a quarter of the field long
                f_, g_ = field["maan"], next(x for x in out if x["naam"] == balls[0])["naam"]
                span_ = lambda e: f"({{{par}.{e}_tak}} - {{{par}.{e}_se}})"
                scale_ = f"min({{{par}.chaudai}} / max({span_('x')}, 0.000001), {{{par}.unchai}} / max({span_('y')}, 0.000001))"
                jod.update(hat_x=f"({{{g_}.x}} - ({{{par}.x_se}} + {{{par}.x_tak}}) / 2) * {scale_}", hat_y=f"(({{{par}.y_se}} + {{{par}.y_tak}}) / 2 - {{{g_}.y}}) * {scale_}")
                maan["per"] = round(float(f_.get("chaudai") or 80) / 4 / max(abs(float(maan.get("maan", 1))), 1e-6), 6)
            axes = next((x for x in out if x["naam"] == par and x["card"] == "naap.graph"), None)
            if axes:                                  # on a graph it stands up from the axis to the height it says, at the moment its line is there
                line_ = poly.get(par) or None
                at = next((t for t in _kahan(line_, kone.get(par), float(maan.get("maan", 10)), axes["maan"])), None) if "kahan" not in one else float(str(one["kahan"]).replace("−", "-")) if re.fullmatch(r"[-−]?\d+(?:\.\d+)?", str(one["kahan"])) else None
                at = float(axes["maan"]["x_se"]) if at is None else at
                span = lambda e: f"({{{par}.{e}_tak}} - {{{par}.{e}_se}})"
                maan["disha"] = 90
                jod.update(hat_x=f"({_n(at)} - {{{par}.x_se}}) / {span('x')} * {{{par}.chaudai}} * {{{par}.khinch}} - {{{par}.chaudai}} * {{{par}.khinch}} / 2", hat_y=f"{{{par}.unchai}} / 2 + {{{par}.y_se}} / {span('y')} * {{{par}.unchai}}",
                           per=f"{{{par}.unchai}} / {span('y')}")
                maan["ank"] = 0 if maan.get("naam") else 1
                if isinstance(line_, Dhaaga) and "kahan" in one:      # it stands at its own place on the curve, not on the axis under it ("girte hisse par neeche ki or teer", 11.10.1e)
                    jod["hat_y"] = f"{{{par}.unchai}} / 2 - ({_n(vastu.taar(line_)(at))} - {{{par}.y_se}}) / {span('y')} * {{{par}.unchai}}"
                less = re.fullmatch(r"\s*(\S+)\s*[−-]\s*(\S+)\s*", str(maan.get("naam") or ""))      # "v − v₀": from the height called v₀ up to v, not from the axis
                foot = next((x for x in cheezein if less and x.get("par") == par and x.get("card") in ("naap.leti", "naap.bindu") and str((x.get("maan") or {}).get("naam") or "") == less.group(2)), None)
                if foot:
                    high_ = float(foot["maan"].get("maan" if foot["card"] == "naap.leti" else "uncha", 0) or 0)
                    jod["hat_y"] = f"{{{par}.unchai}} / 2 - ({_n(high_)} - {{{par}.y_se}}) / {span('y')} * {{{par}.unchai}}"
                    at = next((t for t in _kahan(line_, kone.get(par), high_ + float(maan.get("maan", 0)), axes["maan"])), None) if "kahan" not in one else at
                    if at is not None:
                        jod["hat_x"] = f"({_n(at)} - {{{par}.x_se}}) / {span('x')} * {{{par}.chaudai}} * {{{par}.khinch}} - {{{par}.chaudai}} * {{{par}.khinch}} / 2"
        if one["card"] == "naap.leti":
            maan.setdefault("naam", "")               # a level with no name says none: "average" stood over the most a plant can do
        if one["card"] == "naap.leti" and "ikai" not in maan:      # a level on a v–t graph is written in that axis's unit, not in the card's
            own = next((x["maan"] for x in out if x["naam"] == par and x["card"] == "naap.graph"), {})
            maan["ikai"] = (re.findall(r"\(([^)]{1,8})\)", str(own.get("y_naam") or "")) or [""])[-1] if own else maan.get("ikai", "")
        if one["card"] == "naap.tikona":                 # its sides are its own graph's quantities: on a v–t graph the way up is Δv in m s⁻¹, never the card's Δx in m (2.3j line 11)
            axes = next((x["maan"] for x in out if x["naam"] == par and x["card"] == "naap.graph"), {})
            for side, k in (("aage", "x_naam"), ("upar", "y_naam")):
                m = re.fullmatch(r"\s*([A-Za-zθω])\s*\(([^)]{1,8})\)\s*", str(axes.get(k) or ""))
                if m:
                    maan.setdefault(f"{side}_naam", f"Δ{m.group(1)}")
                    maan.setdefault(f"{side}_ikai", m.group(2))
        straight = next((x for x in out if x["naam"] == follows and x["card"] == "naap.tukde"), None)
        if one["card"] == "naap.tikona" and straight:
            jod = {f"{k}{i}": f"{{{follows}.{k}1}} + ({{{follows}.{k}2}} - {{{follows}.{k}1}}) * {part}" for k in "xy" for i, part in ((1, 0.25), (2, 0.75))}
        elif one["card"] == "naap.tikona" and follows:  # the chord's own triangle; on a tangent, as wide as is asked
            slope, middle = dhalaan(follows, curve)
            gap = f"{{{follows}.gap}}"                # a chord's triangle is as wide as its interval, never wider: only a tangent has none of its own
            own = next((x["maan"] for x in out if x["naam"] == par), {})
            wide = one.get("chauda") or (float(own.get("x_tak", 4)) - float(own.get("x_se", 0))) / 4      # a quarter of the graph
            half = f"agar({gap} > 0, {gap}, {_n(wide)}) / 2"
            jod = {"x1": f"{{{follows}.beech}} - {half}", "x2": f"{{{follows}.beech}} + {half}",
                   "y1": f"{middle} - ({slope}) * {half}", "y2": f"{middle} + ({slope}) * {half}"}
        if one["card"] in ("naap.kshetra", "naap.tikona") and nishani(next((x["maan"] for x in out if x["naam"] == par), {})):
            maan["ank"] = 0
        maan.setdefault("dikhe", 0)
        if jod:
            thing["jod"] = jod
        if any("ty(" in str(e) for e in jod.values()) and isinstance(curve, Dhaaga):
            thing["taar"] = {"ty": list(curve)}
        if one["card"] == "naap.raasta" and "taar" not in one and one.get("gati") in ((model or {}).get("gati") or {}) and any(x["naam"] == par and x["card"] in ("naap.rekha", "naap.graph") for x in out):      # the way of the thing itself, from its motion
            from .saancha import taar as taar_
            knots = taar_.gati_ki(model, one["gati"])
            lo, hi = float(maan.get("se", knots[0][0])), float(maan.get("tak", knots[-1][0]))
            maan.setdefault("se", lo)
            thing["taar"] = {"tx": [[lo, lo, 1.0], [max(hi, lo + 1e-6), max(hi, lo + 1e-6), 1.0]], "ty": knots}
            scale = next(x["maan"] for x in out if x["naam"] == par)
            if next(x["card"] for x in out if x["naam"] == par) == "naap.rekha":
                thing["taar"]["bagal"] = bagal_dhaaga(knots, lo, max(hi, lo + 1e-6), float(scale.get("chaudai") or KHADI_LAMBI) / max(1e-9, abs(float(scale["tak"]) - float(scale["se"]))))
                maan["alag"] = 1
        chaal = apni_chaal(one, maan, next((x["maan"] for x in out if x["naam"] == par and x["card"] == "naap.graph"), None), model, next((x["maan"] for x in out if x["naam"] == par and x["card"] == "naap.rekha"), None)) if not (one["card"] == "naap.bindu" and "maan" in jod) else {}
        if chaal:
            thing["chaal"] = chaal
        out.append(thing)
    apni_raah(out, owners, tasveer)
    for naam, more in kataar(out).items():
        x = next(x for x in out if x["naam"] == naam)
        x["maan"].update({k: v for k, v in more.items() if k[0] != "_"})
        if DAAYEIN in more and not x.get("par"):
            x["x"], size = samao(float(x["x"]), float(x["maan"].get("size") or 1), more)
            x["maan"].update({"size": size} if size != 1 or "size" in x["maan"] else {})
    return jamao({"tasveer": tasveer, "cheezein": out}, upar, sirf, {k: v[2] for k, v in places.items()})


def raaste_par(cheezein: list, model: dict | None) -> list:
    """The things, with each mark that a thing passes on its way there and again on its way back ("jaate hue", "aate hue") as a point of the
    way it goes, where it is passed: two names on one mark said nothing. It is nobody's that moves: it stays."""
    from . import ek_pal
    out = []
    for one in cheezein:
        maan = one.get("maan") or {}
        way = next((x for x in cheezein if x.get("card") == "naap.raasta" and x.get("par") == one.get("par") and x.get("gati") in ((model or {}).get("gati") or {})), None) if one.get("card") == "naap.nishan" and LAUT.search(str(maan.get("naam") or "")) else None
        if way:
            pieces, value = motions(model, way["gati"]), float(maan.get("maan") or 0)
            lo, hi = float(pieces[0][0]), float(pieces[-1][1])
            first = ek_pal.kab(model, way["gati"], "x", value, lo)
            again = ek_pal.kab(model, way["gati"], "x", value, (first if first is not None else lo) + (hi - lo) / 1000)
            back = bool(LAUTA.search(str(maan["naam"])))
            t = again if back else first
            if t is not None:
                one = {k: v for k, v in one.items() if k != "gati"} | {"card": "naap.bindu", "maan": {"maan": value, "naam": str(maan["naam"]), "ank": 0, "bada": 0.9, "rang": "gold", "naam_kahan": 1 if back else 6, "kshan": float(t)}}      # its place aside is the way's own (``apni_raah``)
        out.append(one)
    return out


RAAH = 5.0                         # how far beside each other the two ways of a thing that turns back are drawn, going and coming


def mudne(knots: list, lo: float, hi: float) -> list:
    """The moments at which a thing turns back, between ``lo`` and ``hi``: at its top, or where it bounces."""
    out = []
    for a, b in zip(knots, knots[1:]):
        h = b[0] - a[0]
        out += [a[0] + h * u for u in vastu.mod_(a, b, h)] if h > 0 else [a[0]] if a[2] * b[2] < 0 else []
    return [t for t in sorted(out) if lo + 1e-6 < t < hi - 1e-6]


def bagal_dhaaga(knots: list, lo: float, hi: float, per: float) -> list:
    """How far aside a thing on a number line is drawn at each moment: not at all while it goes one way (what falls falls straight), and past
    each turn one step farther, so that going and coming are two straight lines beside each other with a round top. A way that opened evenly with
    time looked like a throw across the field: a ball thrown straight up does not go sideways (2.4 g; the form says so itself, "tirchhi nahi jaati")."""
    at, turns, out, far = vastu.taar(knots), mudne(knots, lo, hi), [[lo, 0.0, 0.0]], 0.0
    for i, t in enumerate(turns):
        room = 0.45 * min(t - (turns[i - 1] if i else lo), (turns[i + 1] if i + 1 < len(turns) else hi) - t)
        wide = next((room * k / 40 for k in range(1, 41) if max(abs(at(t - room * k / 40) - at(t)), abs(at(t + room * k / 40) - at(t))) * per >= 0.4 * RAAH), room)      # as round as half a circle, whatever the speed
        out += [[t - wide, far, 0.0], [t + wide, far + RAAH, 0.0]]
        far += RAAH
    return out + [[hi, far, 0.0]]


def raah_x(out: list, line: dict) -> float:
    """How far aside of an upright line the way that a thing goes begins (``naap.raasta`` draws it 5 from its own place): past the line's
    numbers, with room for the names of its points and for half of the words over the arrows that go along with the thing."""
    on = [x for x in out if x.get("par") == line["naam"]]
    names = any(x["card"] == "naap.bindu" and x["maan"].get("raah") and x["maan"].get("naam") for x in on)
    words = [0.62 * min(28, len(str(x["maan"].get("naam") or "")) + len(str(x["maan"].get("ikai") or "")) + 6) for x in on if x["card"] == "naap.teer" and "hat_x" in (x.get("jod") or {})]
    beside = teer_ki_kataar([x for x in on if x["card"] == "naap.teer" and "hat_x" in (x.get("jod") or {})])
    wide = max([k[1] for x in on if x["card"] == "naap.raasta" for k in (x.get("taar") or {}).get("bagal") or []] + [0.0])
    return -round(8.0 + wide + max(NAAM_KI_JAGAH if names else 0.0, max(words) + TEER_BAGAL * (len(beside) - 1) if words else 0.0), 2)


IMARAT = 8.0                       # the room a building needs at the picture's left, beyond the way that begins on its roof
TEER_BAGAL = 3.6                   # a second arrow of one thing (its acceleration beside its velocity) starts so far beside the first


def _teer_kaun(x: dict) -> tuple:
    """Which quantity an arrow is, in the order they stand at their thing: v at it, a beside that, and a value of one moment (v₀) outermost."""
    unit, name = str(x["maan"].get("ikai") or ""), str(x["maan"].get("naam") or "")
    return bool(re.search(r"[₀-₉]", name)), len(unit), unit, name


def teer_ki_kataar(arrows: list) -> list:
    """The arrows that begin at one thing, side by side."""
    return sorted({_teer_kaun(x) for x in arrows})


def apni_raah(out: list, owners: dict, tasveer: str = "neela") -> None:
    """What moves goes on its own way. Beside an upright line whose way is drawn, the thing itself, the points it passes and the arrows that
    begin at it are on that way, at the moment they are at; the line only reads the height (a dashed level from the thing to its number). Until
    1 January 2027 the ball ran up and down the axis and its way was drawn somewhere else: two places for one ball (2.4 g, NCERT Figure 2.6)."""
    for line in (x for x in out if x["card"] == "naap.rekha" and khadi(x)):
        on = [x for x in out if x.get("par") == line["naam"]]
        way = next((x for x in on if x["card"] == "naap.raasta" and owners.get(x["naam"]) and (x.get("taar") or {}).get("bagal")), None)
        if not way:
            continue
        side, start = way["taar"]["bagal"], float(way["maan"].get("se") or 0)
        its = [x for x in on if x["card"] == "naap.bindu" and "maan" in (x.get("chaal") or {}) and owners.get(x["naam"]) == owners[way["naam"]]]
        for x in its:
            x["maan"]["kshan"] = next(iter(vastu.kab(x["chaal"]["maan"], float(x["maan"].get("maan") or 0))), start)
        points = [x for x in on if x["card"] == "naap.bindu" and x not in its and "kshan" in x["maan"]]
        for x in its + points:
            x["maan"]["raah"] = 1
            x["taar"] = dict(x.get("taar") or {}, bagal=side)
        arrows = [x for x in on if x["card"] == "naap.teer" and any(f"{{{b['naam']}.maan}}" in str((x.get("jod") or {}).get("hat_y") or "") for b in its)]
        for x in arrows:
            ball = next(b["naam"] for b in its if f"{{{b['naam']}.maan}}" in str(x["jod"]["hat_y"]))
            x["jod"]["hat_x"] = f"{{{ball}.raah_x}} + bagal({{{ball}.kshan}})"
            x["taar"] = dict(x.get("taar") or {}, bagal=side)
            x["maan"]["naam_door"] = round(1.3 * max(float(b["maan"].get("bada") or 1.7) for b in its) + 1.1, 2)      # "v = 0 m/s" lay on the ball
        rows = teer_ki_kataar(arrows)
        long = lambda c: f"{{{c}.maan}} * {{{c}.per}}"
        for i, x in enumerate(arrows):
            me, step = x["naam"], rows.index(_teer_kaun(x)) * TEER_BAGAL
            x["jod"]["hat_x"] += f" + {_n(step)}" if step else ""
            low, near = f"{{{line['naam']}.chaudai}} / 2", "0"
            if tasveer == JAGAH:                          # down to the ground and not into it; and there its words are over it, for at its tip lies the thing itself
                if "agar(" not in x["jod"]["hat_y"]:
                    x["jod"]["hat_y"] = re.sub(r", 59\)$", f", {low} + agar({{{me}.maan}} < 0, {long(me)} - {TEER_KA_NAAM}, 0))", x["jod"]["hat_y"])
                near = f"agar({{{me}.maan}} < 0, clamp(({{{me}.hat_y}} - {long(me)} + {_n(TEER_KA_NAAM + 1.5)} - {low}) / 1.5, 0, 1), 0)"
            other = next((y["naam"] for y in arrows[:i] if _teer_kaun(y) != _teer_kaun(x)), None)      # two arrows of one thing that point one way had their words over one another at the tips (2.4 g line 42): the later one has its words at its tail while they do
            both = f"{{{other}.dikhe}} * agar(({long(other)}) * ({long(me)}) > 0, clamp(min(abs({long(other)}), abs({long(me)})) - 0.4, 0, 1), 0)" if other else "0"
            if other and tasveer == JAGAH:                # both at their tails, near the ground: one over the other
                x["jod"]["dum_door"] = f"3.3 + 2.4 * {{{other}.dikhe}} * {{{other}.naam_dum}}"
            if (near, both) != ("0", "0"):
                x["jod"]["naam_dum"] = near if both == "0" else both if near == "0" else f"max({near}, {both})"
        at = raah_x(out, line)
        way["maan"]["hat_x"] = round(at - 5, 2)
        for x in its + points:
            x["maan"]["raah_x"] = at


def samao(x: float, size: float, room: dict) -> tuple:
    """A standing line whose lanes would run out of the picture: farther to the left, and if they are still too wide, all of it smaller."""
    wide, left = room[DAAYEIN], room[BAAYEIN]
    if x + wide * size <= 98:
        return x, size
    x = round(max(min(left, x), 98 - wide * size), 2)
    return x, max(CHHOTA, min(size, round((98 - x) / wide, 3)))


DAAYEIN, BAAYEIN = "_daayein", "_baayein"      # how far a standing line's lanes reach at its right, and the room its numbers and its way need at its left


def kataar(out: list, sirf=None, lines: list = (), hadd: list = ()) -> dict:
    """Where the things on a number line stand beside one another, for those of them that share the picture (``sirf``; all of them when
    it is not given): {thing: what changes}. On a line that stands up the way gone, the arrows, the bars and outermost the names of the
    marks are side by side at its right; on one that lies, the names of the marks are above its arrows. None lies on another.
    ``lines``: what is seen on each line of the voice: two things that are never seen together may have one place, so that a ball's
    velocity is beside its ball and not at the far end of the picture (2.4h line 25). ``hadd``: on each of those lines from what height to what height of the line a bar or an arrow goes: one that ends where another begins has the same place, so that
    25 m and 20 m stand on each other beside the 45 m, and a bar that measures on the scale stands next to it and not at the far side of the picture (2.4 g lines 12 and 31)."""
    new: dict = {}
    together = lambda a, b: not lines or any(a in s and b in s for s in lines)
    def takraye(a, b):
        """Whether two things on an upright line are ever seen together at one height of it."""
        if not lines or len(hadd) != len(lines):
            return together(a, b)
        return any(a in s and b in s and (a not in h or b not in h or min(h[a][1], h[b][1]) - max(h[a][0], h[b][0]) > 1e-6) for s, h in zip(lines, hadd))
    name = lambda x: str(x["maan"].get("naam") or "")
    here = lambda x: sirf is None or x["naam"] in sirf
    for line in (x for x in out if x["card"] == "naap.rekha"):
        on = [x for x in out if x.get("par") == line["naam"] and here(x)]
        arrows, marks = [x for x in on if x["card"] == "naap.teer" and not (khadi(line) and "hat_x" in (x.get("jod") or {}))], [x for x in on if x["card"] == "naap.nishan"]
        gone, upto = {}, {}
        if not khadi(line):
            bars, cars = [x for x in on if x["card"] == "naap.patti" and not x.get("dy")], [x for x in on if x["card"] == "naap.gaadi"]
            up_ = 4.6 if cars else 0.0                    # the bar lay on the car it measured the way of
            piled = [x for x in on if x["card"] == "naap.patti" and not (x.get("dy") or 0) > 0]
            for i, x in enumerate(piled):
                new[x["naam"]] = {"hat_y": round(-up_ - 6.4 * i - float(x.get("dy") or 0), 2)}
            if bars and cars:
                new.update({x["naam"]: {"hat_y": -5.4} for x in arrows})
            for x in marks if arrows else []:
                new[x["naam"]] = {"lamba": min(20.0, round(max(-float(y.get("dy") or 0) for y in arrows) + 4.6, 1))}
            continue
        lanes: dict = {}
        ways = [x for x in on if x["card"] == "naap.raasta"]      # the way gone is at the left of the line it was gone on, past its numbers
        for x in ways:
            new[x["naam"]] = {"hat_x": round(raah_x(out, line) - 5, 2)}
        for x in marks:
            value = round(float(x["maan"].get("maan") or 0), 6)
            new[x["naam"]] = {"lamba": 2.4, "naam_hat": round(min(60.0, gone.get(value, 0)), 1), "ank": 0 if value in gone else float(x["maan"].get("ank", 1))}      # two marks at one height: their names stand in a row, and the number once
            gone[value] = gone.get(value, 0) + 1.3 * max(2, len(name(x))) + 1.4
            upto[x["naam"]] = 2.6 + gone[value]
        placed: list = []                                  # [(who, from, to)]

        def jagah(who, wide):
            """The first place of this width that nobody who is seen with them has."""
            its = [v for k, v in upto.items() if any(together(k, a) for a in who)]
            at = min(13.0, max(its)) if its else 3.4 if any(x["card"] == "naap.bindu" and any(together(x["naam"], a) for a in who) for x in on) else 0.6
            for _ in placed:
                on_it = [q for q in placed if q[1] < at + wide - 1e-9 and at < q[2] - 1e-9 and any(takraye(a, b) for a in who for b in q[0])]
                if not on_it:
                    break
                at = max(q[2] for q in on_it)
            placed.append((who, at, at + wide))
            return at
        lane = lambda x: str(x["maan"].get("ikai") or name(x))      # an arrow of the same quantity takes the same place
        faasle = [x for x in arrows if "se_par" in x["maan"] and not x["maan"].get("sire_par")]      # a change of place on this line stands next to it, from height to height, its words beside it
        for x in faasle:
            if lane(x) not in lanes:
                its = [y for y in faasle if lane(y) == lane(x)]
                lanes[lane(x)] = round(jagah([y["naam"] for y in its], 7.5 + 1.2 * min(28, max(len(name(y)) + len(str(y["maan"].get("ikai") or "")) + 6 for y in its))) + 1.2, 2)
        ek_kataar: dict = {}
        for x in (x for x in on if x["card"] == "naap.patti"):
            base = re.sub(r" gap \d+$", "", x["naam"])      # the gaps of one way stand one over another
            if base not in ek_kataar:
                ek_kataar[base] = round(jagah([y["naam"] for y in on if y["card"] == "naap.patti" and re.sub(r" gap \d+$", "", y["naam"]) == base], 4 + 1.35 * min(14, len(name(x)) + 6)) - 0.1, 2)
            new[x["naam"]] = {"hat_x": ek_kataar[base]}
        for x in arrows:
            if lane(x) not in lanes:
                wide = 0.62 * min(28, max(len(name(y)) + len(str(y["maan"].get("ikai") or "")) + 6 for y in arrows if lane(y) == lane(x)))      # half of its words: they stand over its tip
                lanes[lane(x)] = round(jagah([y["naam"] for y in arrows if lane(y) == lane(x)], 2 * wide + 1.2) + wide + 0.6, 2)
            new[x["naam"]] = {"hat_x": lanes[lane(x)]}
        for who in [x["naam"] for x in on if float((new.get(x["naam"]) or {}).get("hat_x") or 0) > 99]:      # with all of a film's things in one row the last ones went past what a card takes, and a bar of the form was left out for it (2.4 g line 31); where each stands on a line is worked out from what is seen with it
            new[who]["hat_x"] = 99.0
        new[line["naam"]] = {DAAYEIN: round(max([q[2] for q in placed] + list(upto.values()) + [3.4]), 2), BAAYEIN: round(8 - raah_x(out, line), 2) if ways else 12.0}
    return new


NAAM_KI_JAGAH = 3.4                # how much farther from the numbers a way stands on which two points have names: "coming down" has room between its dot and the numbers
FOOT = 0.86                        # the subtitle has the picture's foot


THAUR = ("chaudai", "unchai", "aks", "size")      # what decides how big a thing stands


def mandal(needs: list, naya: list = (), kism: dict | None = None) -> list:
    """The film's lines cut into stretches that share one setting of the picture: [(first, one after the last, the things)].
    ``needs``: for each line the things that stand by themselves on it. A setting costs its empty places on every line, and a
    change of it costs too, less where a new teaching point begins (``naya``): the cheapest cut wins. Until 28 December 2026
    every thing of a world had one place for good, as if all of them stood together: a table of 2.2e that is alone on its
    lines was as small as beside a graph it never meets."""
    best = [(0.0, 0)]
    kism = kism or {}
    tang = lambda union, here: 1.0 if any(kism.get(x) in ("naap.board", "naap.talika") for x in here) and any(kism.get(x) == "naap.graph" for x in union - here) else 0.0      # words beside a graph that is not there yet are half as big for nothing (2.3e line 47)
    for j in range(1, len(needs) + 1):
        tries, union, empty = [], frozenset(), 0.0
        for i in range(j - 1, -1, -1):
            union = union | needs[i]
            empty = sum(len(union) - len(needs[k]) + tang(union, needs[k]) for k in range(i, j) if needs[k])
            tries.append((best[i][0] + empty + (0 if not i else 0.9 if i in naya else 1.6), i))
        best.append(min(tries))
    out, j = [], len(needs)
    while j:
        i = best[j][1]
        out.insert(0, (i, j, frozenset().union(*needs[i:j])))
        j = i
    return out


def baithao(cheezein: list, model: dict | None, stretches: list, tasveer: str = "neela", sab: list = (), har: list = (), hadd: list = ()) -> tuple:
    """(the world, [for each stretch {thing: what changes in its place and size}]). ``stretches``: [(things that stand by
    themselves, the room kept at the head)]; ``sab``, ``har``: all that is seen in each, and on each of its lines. A thing's own place is the first it stands in; a later one is how far it moves."""
    lib = vastu.film_cards()
    def seats_of(spec):
        """Each thing's place across and down (the world's unit) and how big it is there, a card's own size where none is given."""
        return {x["naam"]: {"hat_x": float(x["x"]), "hat_y": float(x["y"]) * vastu.HIGH / 100,
                            **{k: x["maan"].get(k, v) for k, v in vastu.defaults(lib[x["card"]]).items() if k in THAUR}} for x in spec["cheezein"] if not x.get("par")}
    specs = [seats_of(duniya(cheezein, model, [], tasveer, upar, set(sirf))) for sirf, upar in stretches]
    base = duniya(cheezein, model, [], tasveer)
    own, seats = seats_of(base), []
    for (sirf, _), spec in reversed(list(zip(stretches, specs))):
        own.update({naam: spec[naam] for naam in sirf})      # where it stands first is its own place
    for x in base["cheezein"]:
        if x["naam"] in own:
            seat = own[x["naam"]]
            x.update(x=seat["hat_x"], y=round(seat["hat_y"] / vastu.HIGH * 100, 2), maan=dict(x["maan"], **{k: v for k, v in seat.items() if k in THAUR}))
    now = {naam: dict(seat) for naam, seat in own.items()}
    beside = [kataar(base["cheezein"], set(sab[i]), har[i] if i < len(har) else (), hadd[i] if i < len(hadd) else ()) if i < len(sab) and sab[i] is not None else {} for i in range(len(stretches))]      # and what stands on a number line, beside what shares it then
    rooms: dict = {}
    for i, (one, spec) in enumerate(zip(beside, specs)):     # its lanes ran out of the picture (2.4h line 19): it stands farther left while they do
        for naam in [k for k, v in one.items() if DAAYEIN in v]:
            room = one.pop(naam)
            rooms[naam] = {k: max(v, rooms.get(naam, {}).get(k, 0)) for k, v in room.items()}
            if naam in spec:
                spec[naam]["hat_x"], spec[naam]["size"] = samao(spec[naam]["hat_x"], float(spec[naam].get("size") or 1), room)
    for naam in [x["naam"] for x in cheezein if tasveer == JAGAH and x.get("card") == "naap.rekha" and not x.get("par")]:      # a line in its real place stands still through the whole film: with it the building would grow and go out of the frame (2.4g line 36)
        there = [spec[naam] for spec in specs if naam in spec]
        if there:
            still = {**min(there, key=lambda q: float(q.get("size") or 1)), "hat_x": min(q["hat_x"] for q in there), "hat_y": max(q["hat_y"] for q in there)}
            if khadi(next(x for x in cheezein if x["naam"] == naam)):
                still.update(ZAMEEN_PAR)
                still["hat_x"] = max(still["hat_x"], rooms.get(naam, {}).get(BAAYEIN, 0) + (IMARAT if any(x.get("par") == naam and x["card"] == "naap.raasta" for x in cheezein) else 0))      # the building and the way beside it have their room at the left
                if naam in rooms:                            # all that ever stands beside it has room in the picture
                    still["hat_x"], still["size"] = samao(still["hat_x"], still["size"], rooms[naam])
            for q in there:
                q.update(still)
            own[naam] = {**own[naam], **still}
            now[naam] = dict(own[naam])
            x = next(x for x in base["cheezein"] if x["naam"] == naam)
            x.update(x=still["hat_x"], y=round(still["hat_y"] / vastu.HIGH * 100, 2), maan=dict(x["maan"], **{k: v for k, v in still.items() if k in THAUR}))
    for naam in own:                                         # and where it stands first is its own place still
        first_ = next((s for (sirf, _), s in zip(stretches, specs) if naam in sirf), None)
        if first_ and any(first_[naam][k] != own[naam][k] for k in ("hat_x", "size") if k in own[naam]):
            for k in ("hat_x", "size"):
                own[naam][k] = now[naam][k] = first_[naam][k]
            x = next(x for x in base["cheezein"] if x["naam"] == naam)
            x["x"], x["maan"]["size"] = own[naam]["hat_x"], own[naam]["size"]
    for naam, more in [q for one in reversed(beside) for q in one.items()]:
        next(x for x in base["cheezein"] if x["naam"] == naam)["maan"].update(more)
    side = {x["naam"]: dict(x["maan"]) for x in base["cheezein"]}
    for i, ((sirf, _), spec) in enumerate(zip(stretches, specs)):
        seats.append({naam: {k: round(v - own[naam][k], 3) if k[:3] == "hat" else v for k, v in spec[naam].items() if v != now[naam][k]} for naam in sorted(sirf)})
        now.update({naam: dict(spec[naam]) for naam in sirf})
        for naam, more in beside[i].items():
            moved = {k: v for k, v in more.items() if v != side[naam].get(k)}
            side[naam].update(moved)
            if moved:
                seats[-1][naam] = dict(seats[-1].get(naam) or {}, **moved)
    return base, seats


CHHOTA = 0.2                       # the smallest a card is drawn; what still finds no room is said line by line, and stops no world


def jamao(spec: dict, upar: float = 1.5, sirf=None, wide: dict | None = None) -> dict:
    """The things that stand by themselves put one under another by their real height, everything that will stand on them
    counted: measured on the drawing, not guessed. A column too tall for the picture is made smaller, all of it alike, and a
    thing with no width of its own (a fraction, a dial) that is wider than its column (``wide``) is made to fit it."""
    alone = [x for x in spec["cheezein"] if not x.get("par") and (sirf is None or x["naam"] in sirf)]
    if len(alone) < 2 and upar <= 1.5:
        return spec
    def tall(side="y"):
        world = vastu.things(dict(spec, cheezein=[dict(x, maan=dict(x["maan"], dikhe=1)) for x in spec["cheezein"]]))
        for x in world.values():                          # a board that is empty now will be full
            for k in x["maan"]:
                if re.fullmatch(r"p\d", k) and not x["maan"][k] and int(k[1]) <= int(x["maan"].get("panktiyan", 0)):
                    x["maan"][k] = "x"
            line = world.get(x["par"]) or {"card": {}}
            if x["card"]["id"] == "naap.patti" and line["card"].get("id") == "naap.rekha" and "lambai" not in x["jod"]:      # a bar that is short now will be long, and its number stands over it then
                x["maan"].update(shuru=float(line["maan"]["se"]), lambai=float(line["maan"]["tak"]) - float(line["maan"]["se"]))
        falls = [x for x in world.values() if x["card"]["id"] == "naap.teer" and (world.get(x["par"]) or {"card": {}})["card"].get("id") == "naap.rekha" and float(world[x["par"]]["maan"].get("khadi") or 0) and x["maan"].get("ikai") and f"({x['maan']['ikai']})" not in str(world[x["par"]]["maan"].get("naam") or "")]
        for x in falls:                                   # a ball at the foot of its line still has its velocity's arrow under it: that room is kept
            x["maan"]["maan"] = -float(world[x["par"]]["maan"]["chaudai"]) / 6 / max(1e-9, float(x["maan"].get("per") or 1))      # its longest is a sixth of the line (``duniya``)
            for y in world.values():
                if y["card"]["id"] == "naap.bindu" and y["par"] == x["par"]:
                    y["maan"]["maan"] = float(world[x["par"]]["maan"]["se"])
        if falls:
            vastu.follow(world)
        out: dict = {}
        for naam, _, x0, y0, x1, y1 in vastu.boxes(world):
            top = naam
            while world[top]["par"]:
                top = world[top]["par"]
            a, b = out.get(top, (1e9, -1e9))
            out[top] = (min(a, y0), max(b, y1)) if side == "y" else (min(a, x0), max(b, x1))
        return {k: (a - world[k][side], b - world[k][side]) for k, (a, b) in out.items()}
    if len(alone) > 1:
        across = tall("x")
        for x in alone:
            much = across[x["naam"]][1] - across[x["naam"]][0]
            if "chaudai" not in x["maan"] and much > (wide or {}).get(x["naam"], 100):
                x["maan"]["size"] = max(CHHOTA, round(float(x["maan"].get("size", 1)) * wide[x["naam"]] / much, 3))
    columns: dict = {}
    for x in alone:
        columns.setdefault(x["x"], []).append(x)
    high = vastu.HIGH * FOOT
    many = [x for x in alone if x["card"] == "naap.graph"]
    foot = [x for x in alone if x["card"] != "naap.graph"] if len(many) in (3, 4) else []
    boxes_ = [x for x in alone if x["card"] == "naap.dabba"]
    if not foot and len(boxes_) > 2 and len(alone) == len(boxes_) + 1 and len({x["x"] for x in boxes_}) == len(boxes_):      # a row of boxes, and one thing under all of them
        foot = [x for x in alone if x not in boxes_]
    if foot:                                              # a word under a figure of four graphs has a strip of its own at the foot, and the graphs the rest (2.3g line 27)
        box = tall()
        need = max(box[x["naam"]][1] - box[x["naam"]][0] for x in foot)
        for x in foot:
            x["y"] = max(0.0, min(100.0, round((high - box[x["naam"]][1]) / vastu.HIGH * 100, 2)))
        high -= need + 0.8
        columns = {k: [x for x in v if x not in foot] for k, v in columns.items()}
        columns = {k: v for k, v in columns.items() if v}
    for things_ in columns.values():
        for _ in range(8):
            box = tall()
            need = sum(box[x["naam"]][1] - box[x["naam"]][0] for x in things_)
            most = high - upar - 1.6 * len(things_)
            if need <= most:
                break
            for x in things_:
                x["maan"]["size"] = max(CHHOTA, round(float(x["maan"].get("size", 1)) * most / need * 0.98, 3))
        gap, at = (high - upar - need) / (len(things_) + 1), upar
        for x in things_:
            up, down = box[x["naam"]]
            at += gap
            x["y"] = max(0.0, min(100.0, round((at - up) / vastu.HIGH * 100, 2)))
            at += down - up
    return spec


def _shown(world: dict, naam: str) -> bool:
    return bool(naam in world and float(world[naam]["maan"].get("dikhe") or 0))


def _reads(world: dict, naam: str) -> float | None:
    """The slope a chord or its dot writes now, or None when it writes none."""
    thing = world[naam]
    maan, card = thing["maan"], thing["card"]["id"]
    if not _shown(world, naam) or not float(maan.get("ank") or 0):
        return None
    if card == "naap.jeeva":
        a, b, c, d, t, g = (float(maan[k]) for k in ("a", "b", "c", "d", "beech", "gap"))
        return b + 2 * c * t + d * (3 * t * t + g * g / 4)
    if card in ("naap.bindu", "naap.nishan"):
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
        elif times > 1 and thing["card"]["id"] == "naap.tikona" and _shown(world, other) and \
                abs(float(thing["maan"]["x2"]) - float(thing["maan"]["x1"])) > new["x_tak"] - new["x_se"]:
            out.append((other, {"dikhe": 0}))
    return out


def soch_place(text: str, word: str) -> int:
    """Where a moment's word stands in its line; the beginning when it is not found."""
    from . import sawaal
    return max(0, sawaal._plain(text).find(sawaal._plain(word or "")))


def lines(form: dict, spec: dict, rows: list, texts: list) -> tuple:
    """({"n": [entries of the film form]}, report): each moment of the soch in the film form's words, on what stands then.
    ``rows`` are the soch's lines of this world; a line of another world is left to whoever shows it."""
    world = vastu.things(spec)
    first = {k: dict(v["maan"]) for k, v in world.items()}
    out, report, held, lit, pahuncha = {}, [], [], [], {}      # pahuncha: the moment of its own motion each thing was last at
    names, poora = {k: v["maan"].get("naam") for k, v in world.items()}, {}
    for row in rows:
        n, entries = int(row["n"]), []
        text = texts[n - 1]
        for q in soch.numbers(text):
            held = [h for h in held if not soch._same(h, q)]
        for entry in row.get("maan") or []:
            for q in soch.numbers(f"{entry.get('likho') or ''} "):
                held = [h for h in held if not soch._same(h, q)] + ([q] if entry.get("screen") is False else [])

        def put(naam, maan, word, kshan=None):
            changed = {k: v for k, v in maan.items() if world[naam]["maan"].get(k) != v}
            runs = kshan is not None and next((k for k in maan if k in world[naam]["chaal"]), "")
            if runs and pahuncha.get(naam) is not None and abs(pahuncha[naam] - kshan) > 1e-9:      # the same height again, later: it went up and came back
                changed[runs] = maan[runs]
            if not changed:
                return
            if "maan" in changed and world[naam]["maan"].get("raah"):      # on its own way it stands where it is at that moment
                changed["kshan"] = kshan if kshan is not None else vastu.pal_ka(world[naam], changed["maan"])
            vastu.change(world, naam, changed)
            last = next((e for e in entries if e.get("badlo") == naam and e.get("shabd") == word), None)
            if last:
                last["maan"].update(changed)
            else:
                last = {"badlo": naam, "maan": changed, "shabd": word}
                entries.append(last)
            if runs and runs in changed:
                last["kshan"] = pahuncha[naam] = kshan
            elif any(k in world[naam]["chaal"] for k in changed):
                pahuncha.pop(naam, None)

        def stands(word):
            """A number line that carries nothing any more goes too (a road without its car)."""
            for k, x in world.items():
                on = [c for c, y in world.items() if y["par"] == k]
                if x["card"]["id"] == "naap.rekha" and on and _shown(world, k) and not any(_shown(world, c) for c in on) and k not in named:
                    put(k, {"dikhe": 0}, word)
        lead, going = row.get("hatao") or ("", [])
        named = {p.get("cheez") for p in row.get("pal") or []} | {world[p["cheez"]]["par"] for p in row.get("pal") or [] if p.get("cheez") in world}
        for k in going:                                # what the new point does not speak of leaves on its first word
            put(k, {"dikhe": 0}, lead)
        stands(lead)
        first_word = lead or (row.get("pal") or [{}])[0].get("shabd")
        for k, seat in (row.get("jagah") or {}).items():      # the picture is set again for the things that stand together now
            put(k, seat, first_word)
        for k, x in world.items():                     # a line of a board, a box of a table that was lit is out when the voice is at another thing
            if k not in named and x["card"]["id"] in ("naap.board", "naap.talika") and first_word:
                put(k, {q: 0 for q in ("roshan_p", "roshan_k", "roshan_kai") if x["maan"].get(q)}, first_word)
        for k in lit:                                  # what glowed on the line before is only a line again
            put(k, {"roshan": 0}, first_word)
        lit, chhupe = [], {k for k in world if not _shown(world, k)}
        for one in row.get("pal") or []:
            naam, word, verb = one.get("cheez"), one.get("shabd"), one.get("kriya")
            if naam in world and world[naam]["par"] and verb != "mitna" and not _shown(world, world[naam]["par"]):
                put(world[naam]["par"], {"dikhe": 1}, word)       # a road comes with its car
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
            if one.get("pehle") and naam in chhupe and first_word and word != first_word:      # it comes into sight while its thing moves: as the line begins it is what it was before
                entries[:] = [e for e in entries if not (e.get("badlo") == naam and e.get("shabd") == first_word and set(e["maan"]) <= set(one["pehle"]["tak"]))]
                entries.insert(0, {"badlo": naam, "maan": dict(one["pehle"]["tak"]), "shabd": first_word, "kshan": one["pehle"]["kshan"]})
                vastu.change(world, naam, one["pehle"]["tak"])
            before, was = len(entries), dict(world[naam]["maan"])
            chord = world[naam]["card"]["id"] in ("naap.jeeva", "naap.tukde")
            its = [k for k, x in world.items() if any(r[0] == naam for y in x["jod"].values() for r in y["refs"])] if chord else []
            tri = next((k for k in its if world[k]["card"]["id"] == "naap.tikona"), "") if verb == "naapna" else ""
            if tri and any(k != tri and x["card"]["id"] == "naap.tikona" and _shown(world, k) and x["par"] == world[tri]["par"] for k, x in world.items()) and "ank" in world[naam]["maan"]:      # "ek taraf slope 1, doosri taraf zero": two triangles on one point were eight words on each other (2.3j line 11)
                tri = ""
            if verb == "mitna":
                for k in [naam] + [k for k in its if _shown(world, k)]:       # what goes with a chord goes when it goes
                    put(k, {"dikhe": 0}, word)
            elif tri:
                put(naam, {"dikhe": 1}, word)
                put(tri, {"dikhe": 1}, word)
            elif not _shown(world, naam):
                if tak and first_word and not one.get("pehle") and soch_place(text, word) - soch_place(text, first_word) > 6:      # hidden, it takes its value as the line begins; at its word it only comes ("Δt = 0.0112 s" ran past while a bar grew into sight, 2.2d line 16)
                    put(naam, tak, first_word, one.get("kshan"))
                    tak = {}
                put(naam, dict(tak, dikhe=1), word, one.get("kshan"))
            elif tak:
                put(naam, tak, word, one.get("kshan"))
            level = world[naam]["card"]["id"] == "naap.bindu" and "uncha" in world[naam]["maan"] and world[world[naam]["par"]]["card"]["id"] == "naap.graph"
            level = level or world[naam]["card"]["id"] == "naap.teer" and bool(world[naam]["par"]) and world[world[naam]["par"]]["card"]["id"] == "naap.graph" and bool(world[naam]["maan"].get("naam"))      # an arrow up to −v₀ says −v₀, not a length (2.3f line 37)
            level = level or world[naam]["card"]["id"] in ("naap.kshetra", "naap.tikona") and nishani((world.get(world[naam]["par"]) or {"maan": {}})["maan"])      # a figure of signs has no number to write
            if verb == "naapna" and "ank" in world[naam]["maan"] and not tri and not level and not one.get("bina_ank"):      # a graph's dot would write its moment, not its height
                put(naam, {"ank": 1}, word)
            rekha = "roshan" in world[naam]["maan"] and not one.get("dhuri")
            if rekha and (verb == "chamakna" or (len(entries) == before and not times and not one.get("tak") and not one.get("likhna") and verb != "mitna")):
                put(naam, {"roshan": 1, **({"r_se": 0, "r_tak": 0} if "r_se" in world[naam]["maan"] and "r_se" not in (one.get("tak") or {}) else {})}, word)         # a line glows whole; a ring at its middle points at another point (28 December 2026)
                lit.append(naam)
            elif world[naam]["card"]["id"] in ("naap.board", "naap.talika") and (one.get("tak") or verb == "dikhna" and re.search(r"(?i)\bkhaali\b", str(one.get("dekha") or one.get("dikhe") or ""))):
                if len(entries) == before and "roshan_p" in (one.get("tak") or {}):      # the line that is lit already is the one that is read now: it stays lit
                    entries.append({"badlo": naam, "maan": {"roshan_p": one["tak"]["roshan_p"]}, "shabd": word})      # and "khaali table" stands there, empty, as it is asked for
            elif world[naam]["card"]["id"] in ("naap.board", "naap.talika") and not one.get("tak") and not one.get("likhna") and was == world[naam]["maan"] and verb != "mitna":
                report.append(f"line {n}: {word!r}: nothing on {naam} is written or lit: say which line or box")      # a ring round the middle of a board says nothing
            elif not one.get("chup") and (verb == "chamakna" or (len(entries) == before and not times and not one.get("tak") and not one.get("likhna") and verb != "mitna")):
                last_ = max([int(k[1:]) for k, v in world[naam]["maan"].items() if re.fullmatch(r"p\d+", k) and str(v).strip()] or [0]) if world[naam]["card"]["id"] == "naap.board" else 0
                if last_:                                 # a ring round the middle of a board shows nothing: its last line is what was said
                    entries.append({"badlo": naam, "maan": {"roshan_p": int(float(world[naam]["maan"].get("roshan_p") or 0)) or last_}, "shabd": word})
                    vastu.change(world, naam, entries[-1]["maan"])
                else:
                    entries.append({"chamke": naam, "shabd": word})
            for said in QUOTED.findall(str(one.get("dikhe") or "")):
                entries.append({"likho": said, "par": naam, "shabd": word})
        for naam, thing in world.items():              # two ends that have come together: their names would lie on each other
            ends = [k for k, x in world.items() if x["card"]["id"] == "naap.bindu" and "maan" in x["jod"] and
                    x["jod"]["maan"]["refs"][0][0] == naam and _shown(world, k) and names.get(k)]
            if thing["card"]["id"] != "naap.jeeva" or not ends:
                continue
            on = world[thing["par"]]["maan"]
            wide = abs(float(thing["maan"]["gap"])) / (float(on["x_tak"]) - float(on["x_se"])) * float(on["chaudai"])
            for k in ends:
                if world[k]["maan"]["naam"]:
                    names[k] = world[k]["maan"]["naam"]
                apart = len(ends) < 2 or wide >= 2 * NAME_ROOM or (world[k]["jod"]["maan"]["e"].strip() == "r0")
                cause = next((e["shabd"] for e in entries if e.get("badlo") in (naam, thing["par"])), (row.get("pal") or [{}])[0].get("shabd"))
                put(k, {"naam": names[k] if apart else ""}, cause)
        def kept(now):
            """A number the form keeps from the learner for now (``screen`` false): he is to find it himself later."""
            return now is not None and any(abs(now - float(v)) <= 0.5 * 10 ** -len(f"{float(v)}".partition(".")[2]) + 1e-9 for v, _ in held)
        def unsaid(v):
            """A number neither the voice nor the form has given up to this line, or any number on a line about every interval."""
            return "kahe" in row and (row.get("aam") or not any(abs(abs(v) - q) < 1e-6 for q in row["kahe"]))
        for naam, x in world.items():                  # "har interval t₁ par shuru hota hai" over "Δt = 0.01 s", left from the line before (Navin, 28 December 2026)
            if x["card"]["id"] == "naap.patti" and _shown(world, naam) and x["maan"].get("naam") and not re.search(r" gap \d+$", naam):      # a gap of a strobe's way says only what the form gives it
                only = 1 if first[naam].get("sirf_naam") or unsaid(float(x["maan"]["lambai"])) else 0       # an old number goes before the bar moves; a new one is said with it; a part of the way called t₁ is no length
                put(naam, {"sirf_naam": only}, first_word if only else next((e["shabd"] for e in entries if e.get("badlo") == naam), first_word))
            elif x["card"]["id"] == "naap.patti" and _shown(world, naam) and not x["maan"].get("naam") and first[naam].get("ank", 1) and int(float(x["maan"].get("tukde") or 1)) == 1:      # "0.2 se 0.3 second": the bar is that stretch, and "0.1 s" is a number nobody gave (2.4 l line 29)
                hide = unsaid(float(x["maan"]["lambai"]))
                put(naam, {"ank": 0 if hide else 1}, first_word if hide else next((e["shabd"] for e in entries if e.get("badlo") == naam), first_word))
        for naam, x in world.items():                  # "do point jodne wali line ki slope average velocity hoti hai" over "slope = 16.1481 m s⁻¹": a chord writes no number that nobody has given (2.3c line 37)
            if x["card"]["id"] == "naap.jeeva" and _shown(world, naam) and first[naam].get("ank"):
                b, c, d, t, g = (float(x["maan"][k]) for k in ("b", "c", "d", "beech", "gap"))
                own = next((e["shabd"] for e in entries if e.get("badlo") == naam), first_word)
                put(naam, {"ank": 0 if unsaid(round(b + 2 * c * t + d * (3 * t * t + g * g / 4), 4)) else 1}, own)
        for naam, x in world.items():                  # "sab pattiyon ko jodne par poora displacement milta hai": 175.93 m is a number nobody gave (2.3h line 30)
            if x["card"]["id"] == "naap.kshetra" and _shown(world, naam) and float(x["maan"].get("ank") or 0) and first[naam].get("naam") and unsaid(round(vastu.env_of(x["card"], x["maan"], vastu._chain(world, x)[3])["kul"], 2)):
                put(naam, {"ank": 0, "naam": first[naam]["naam"]}, next((e["shabd"] for e in entries if e.get("badlo") == naam), first_word))
        for naam, x in world.items():                  # a triangle's two sides give its slope away: they carry only their names then
            if x["card"]["id"] == "naap.tikona" and _shown(world, naam):
                aage, upar = (float(x["maan"][f"{k}2"]) - float(x["maan"][f"{k}1"]) for k in "xy")
                own = next((e["shabd"] for e in entries if e.get("badlo") == naam), first_word)
                chords = [r[0] for y in x["jod"].values() for r in y["refs"] if r[1] == "gap"]
                bare = not chords or not float(world[chords[0]]["maan"]["gap"])      # a tangent has no interval of its own: how far along it is measured is anybody's choice
                bare = bare and not any(abs(float(v) - upar) < 1e-6 for v, _ in soch.numbers(text))
                tiny = re.search(r"\bdt\b", text) and re.search(r"\bd[xv]\b", text) and any(p.get("kriya") == "naapna" for p in row.get("pal") or [])
                if tiny:
                    put(naam, {"aage_naam": "dt", "upar_naam": re.sub("^Δ", "d", str(x["maan"]["upar_naam"]).split(" = ")[0])}, own)
                if not upar and aage:                  # a level line: there is no side to draw, so it is said
                    put(naam, {"upar_naam": f"{str(x['maan']['upar_naam']).split(' = ')[0]} = 0"}, own)
                put(naam, {"ank": 0 if bare or tiny or unsaid(aage) and unsaid(upar) and unsaid(upar / aage if aage else 0) or kept(upar) or aage and kept(upar / aage) else 1}, own)
        for naam, x in world.items():                  # a dot's number and its mark's stand over one place: the dot's goes under the line
            if x["card"]["id"] == "naap.bindu" and _shown(world, naam) and world[x["par"]]["card"]["id"] == "naap.rekha":
                on = world[x["par"]]["maan"]
                near = any(y["card"]["id"] == "naap.nishan" and y["par"] == x["par"] and _shown(world, k) and
                           abs(float(y["maan"]["maan"]) - float(x["maan"]["maan"])) < 0.08 * (float(on["tak"]) - float(on["se"])) for k, y in world.items())
                put(naam, {"ank_neeche": 1 if near else 0}, next((e["shabd"] for e in entries if e.get("badlo") == naam), first_word))
        whole = [abs(float(v)) for v, _ in soch.ank(" ".join([text, *(str(p.get("dekha") or "") for p in row.get("pal") or [])]) + " ")]
        for naam, x in world.items():                  # "3.84000002" said over a dot whose card rounds it to 3.84: the number is written as it is said (2.2e line 5)
            if x["card"]["id"] == "naap.bindu" and (_shown(world, naam) or naam in poora):
                v = float(x["maan"]["maan"])
                full = _shown(world, naam) and (x["maan"].get("ank") or naam in poora) and abs(round(v, 4) - v) > 1e-10 and any(abs(abs(v) - q) < 1e-12 for q in whole)
                own = next((e["shabd"] for e in entries if e.get("badlo") == naam), first_word)
                if full:
                    poora.setdefault(naam, x["maan"]["naam"])
                    put(naam, {"ank": 0, "naam": f"{v:.10g}"}, own)
                elif naam in poora:
                    put(naam, {"ank": 1, "naam": poora.pop(naam)}, own)
        for naam in world:                             # a number the learner will be asked for is not written yet
            if kept(_reads(world, naam)):
                for e in entries:
                    if e.get("badlo") == naam and "ank" in e.get("maan", {}):
                        e["maan"].pop("ank")
                vastu.change(world, naam, {"ank": 0})
                entries.insert(0, {"badlo": naam, "maan": {"ank": 0}, "shabd": row["pal"][0].get("shabd")})
        order = {id(e): (soch_place(text, e.get("shabd")), i) for i, e in enumerate(entries)}
        entries.sort(key=lambda e: order[id(e)])       # as the words are said
        out[str(n)] = [e for e in entries if e.get("maan") != {}]
    return out, report


def apni_chaal(one: dict, maan: dict, graph: dict | None, model: dict | None, par: dict | None = None) -> dict:
    """The course a thing's number runs on when it changes (``taar``): a moving thing goes as its motion goes, slow where it is slow
    and fast where it is fast; what goes along a graph's level axis (a moment, a curve being drawn) goes evenly, so that both are
    at one moment all the way. Every number used to start slowly and stop slowly, a car of constant velocity too (28 December 2026)."""
    from .saancha import taar
    moves = one.get("gati") in ((model or {}).get("gati") or {})
    if one["card"] == "naap.gaadi" and moves:
        return {"maan": taar.gati_ki(model, one["gati"])}
    if moves and not graph:                              # the ball on its line, its velocity's arrow, its clock and its way: all of them at one moment while they move, so a ball that goes from the roof to the ground goes up first (29 December 2026)
        kya = kya_hai(str(par.get("naam") or "")) if par and one["card"] == "naap.bindu" and not re.search(r"(?i)[Δā]|average|ausat", str(par.get("naam") or "")) else kya_hai(f"q ({maan.get('ikai')})") if one["card"] == "naap.teer" and maan.get("ikai") else ""
        if kya in ("x", "v") and not (one["card"] == "naap.teer" and kya == "x"):
            return {"maan": taar.gati_ki(model, one["gati"], kya)}
        whole = taar.gati_ki(model, one["gati"])
        if one["card"] == "naap.teer" and kya == "x" and "se_par" in maan and par:      # a change of place, as long as the way that is gone by then
            return {"maan": [[k[0], k[1] - float(maan["se_par"]), *k[2:]] for k in whole]}
        if one["card"] in ("naap.ghadi", "naap.raasta") and whole[-1][0] > whole[0][0]:
            return {"pal" if one["card"] == "naap.ghadi" else "tak": [[whole[0][0], whole[0][0], 1.0], [whole[-1][0], whole[-1][0], 1.0]]}
        return {}
    prop = {"naap.bindu": "maan", "naap.khadi": "maan", "naap.vakra": "tak", "naap.tukde": "tak"}.get(one["card"])
    if graph and prop and prop in maan:
        lo, hi = float(graph["x_se"]), float(graph["x_tak"])
        return {prop: [[2 * lo - hi, 2 * lo - hi, 1.0], [2 * hi - lo, 2 * hi - lo, 1.0]]}
    return {}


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
