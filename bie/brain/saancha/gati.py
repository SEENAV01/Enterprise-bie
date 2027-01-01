"""Gati: one motion, every view (the saancha of a motion; Physics, NCERT keph102 first; Navin, 24 December 2026, 13:57:
"pehala chapter physics ka motion in a straight line hoga").

The books work on keph102 (``docs/vision/khaka/keph102.md``, "One function, many views") found the one idea that removes a
whole class of film errors in mechanics: the object on the screen, its x–t, v–t and a–t graphs, the book's table and
the numbers the narration says all come from one motion, held once as data. Nothing is drawn by eye and no number is
typed twice.

A gati model holds, for each thing that moves (``cheezein``), its motion in pieces (``gati``). A piece covers a span of
time and says x(t) either as a polynomial in t (``"x": ["8.5", "0", "2.5"]`` is x = 8.5 + 2.5 t²) or as the start of a
uniformly accelerated motion (``"x0"``, ``"v0"``, ``"a"``, at the piece's own start; a missing x0 or v0 is carried from the
piece before). Numbers are exact fractions from their decimal text, so 0.08 t³ at t = 4 is 5.12, not 5.1199999.

From that data code answers:

- ``x``, ``v``, ``a``: where, how fast, how it changes, at any time (exact);
- ``namune``: points for a graph or a frame of film, all from the same motion;
- ``secant_table``: Δx/Δt over shrinking spans round a time (the book's Table 2.1, which its text layer loses);
- ``nikalo``: one asked quantity (average velocity and speed, path length, displacement as the area under v–t, when a
  position is reached, the highest point, the velocity of one thing as seen from another);
- ``jaanch``: is it whole and true? pieces in order and joined, no jump in x, no jump in v unless the book's own graph is
  idealised (``"jhatka": true``), units named, and every number the book states (``kitab``) agrees with the motion.

No AI is asked. The same model will drive the film's synced motion and graphs, the game's graph puzzles, the notes'
worked numbers and the tutor's "what if".
"""
from __future__ import annotations

import json
import re
import math
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

from . import kanoon

HERE = Path(__file__).resolve().parent / "gati_namune"
SCHEMA = "bie.gati/1"
# the places a scene of the model is shown in (bie/brain/manch.py PLATES; the photo-look manch, 25 December 2026)
JAGAH = ("rail2", "pul", "sadak", "imarat")
CHHOOT = Fraction(1, 100)          # a book number agrees within 1 % of itself or half its last place (or the fact's own "chhoot")


def num(value) -> Fraction:
    """An exact number from "0.08", "1/3", 4 or 2.5 (a float is read through its shortest text)."""
    if isinstance(value, Fraction):
        return value
    if isinstance(value, bool):
        raise ValueError("a number, not true/false")
    if isinstance(value, float):
        value = repr(value)
    return Fraction(str(value).strip())


@lru_cache(maxsize=32)
def lao(name: str) -> dict:
    """The gati model of that name, from ``gati_namune``."""
    model = json.loads((HERE / f"{name}.json").read_text(encoding="utf-8"))
    if model.get("schema") != SCHEMA:
        raise ValueError(f"{name}: not a {SCHEMA}")
    return model


def sab() -> list:
    return sorted(p.stem for p in HERE.glob("*.json"))


# NCERT's own book codes, the start of a model's id: heading 2.2 is in more than one book
KITAB = {"keph": ("11", "physics"), "leph": ("12", "physics"), "kech": ("11", "chemistry"), "lech": ("12", "chemistry"),
         "kebo": ("11", "biology"), "lebo": ("12", "biology"), "kegy": ("11", "geography"), "legy": ("12", "geography")}


def for_heading(heading: str, course: str) -> dict | None:
    """The motion model of a heading, the book told from the course's name ("Class 11 Physics (NCERT), Chapter 2"), or None."""
    said = str(course or "").lower()
    for name in sab():
        model, book = lao(name), KITAB.get(name[:4])
        if heading in (model.get("heading") or []) and book and all(w in said for w in book):
            return model
    return None


def puchne_ke_tareeke(model: dict) -> str:
    """How a writer asks this model for a number: its things, their formulas, and the kinds of ask (``nikalo``)."""
    unit = model.get("ikai") or {}
    return ("Things and motions (x in {x}, t in {t}):\n".format(x=unit.get("x", "m"), t=unit.get("t", "s"))
            + "\n".join("  " + line for line in sutr(model))
            + "\nAsks: " + "; ".join(('{"x": thing, "t": T} where it is', '{"v": thing, "t": T} velocity at T',
                                      '{"a": thing, "t": T}', '{"chaal": thing, "t": T} speed at T',
                                      '{"ausat_v": thing, "t": [T1, T2]} average velocity', '{"ausat_chaal": thing, "t": [T1, T2]}',
                                      '{"ausat_a": thing, "t": [T1, T2]} average acceleration, Δv/Δt',
                                      '{"doori": thing, "t": [T1, T2]} path length', '{"visthapan": thing, "t": [T1, T2]} displacement',
                                      '{"secant": thing, "t": T, "dt": d} average over a gap d with T in its middle',
                                      '{"kab": thing, "x": X} when it reaches X', '{"rukna": thing} when it stops',
                                      '{"ucchtam": thing} the largest x', '{"sapeksh_v": [b, a], "t": T} b as seen from a')))


# ---- polynomials in t, exact -----------------------------------------------------------------------------------
def _val(poly: list, t: Fraction) -> Fraction:
    out = Fraction(0)
    for c in reversed(poly):
        out = out * t + c
    return out


def _der(poly: list) -> list:
    return [k * c for k, c in enumerate(poly)][1:] or [Fraction(0)]


def _int(poly: list) -> list:
    return [Fraction(0)] + [c / (k + 1) for k, c in enumerate(poly)]


def _shift(x0, v0, a, t0) -> list:
    """x0 + v0 (t − t0) + ½ a (t − t0)², as a polynomial in t."""
    h = a / 2
    return [x0 - v0 * t0 + h * t0 * t0, v0 - 2 * h * t0, h]


def tukde(model: dict, cheez: str) -> list:
    """The pieces of one thing's motion as (t0, t1, x-polynomial, jhatka), in order, starts carried from piece to piece."""
    out, last = [], None
    for p in (model.get("gati") or {}).get(cheez) or []:
        t0, t1 = (num(v) for v in p["t"])
        if "x" in p:
            poly = [num(c) for c in p["x"]]
        else:
            x0 = num(p["x0"]) if "x0" in p else (_val(last[2], t0) if last else Fraction(0))
            v0 = num(p["v0"]) if "v0" in p else (_val(_der(last[2]), t0) if last else Fraction(0))
            poly = _shift(x0, v0, num(p.get("a", 0)), t0)
        last = (t0, t1, poly, bool(p.get("jhatka")))
        out.append(last)
    return out


def _likho(poly: list) -> str:
    """A polynomial of t as it is written: "2.16 + 3 t − 0.5 t²"; a number of a third is given to four places."""
    out = ""
    for k, c in enumerate(poly):
        if c == 0:
            continue
        said = f"{abs(float(c)):.4f}".rstrip("0").rstrip(".")
        power = ["", " t", " t²", " t³"][k] if k < 4 else f" t^{k}"
        out += (" − " if c < 0 else " + ") if out else ("−" if c < 0 else "")
        out += said + power
    return out or "0"


def sutr(model: dict, pieces: int = 4) -> list:
    """The model's motions as formulas, a line for each thing: "gaadi (Fig. 2.1 wali gaadi): 0 to 6 s: x = 0.08 t³,
    v = 0.24 t²": what a graph or a meter of the film takes its numbers from (bie/brain/vastu.py's cards). A thing's first
    ``pieces`` pieces; a long journey says how many more it has."""
    out = []
    for cheez in model.get("gati") or {}:
        c, parts = (model.get("cheezein") or {}).get(cheez) or {}, tukde(model, cheez)
        said = "; ".join(f"{float(t0):g} to {float(t1):g} s: x = {_likho(p)}, v = {_likho(_der(p))}" for t0, t1, p, _ in parts[:pieces])
        out.append(f"{cheez} ({str(c.get('naam') or '')[:60].strip()}): {said}" + (f"; and {len(parts) - pieces} more pieces" if len(parts) > pieces else ""))
    return out


def hai(model: dict, poly: list) -> str:
    """Which motion of the model this polynomial of t is ("gaadi: x", "gaadi: v", "gaadi: a"), or "" when none."""
    want = [float(c) for c in poly]
    for cheez in model.get("gati") or {}:
        for _, _, p, _ in tukde(model, cheez):
            for what, have in (("x", p), ("v", _der(p)), ("a", _der(_der(p)))):
                n = max(len(want), len(have))
                if all(abs((want + [0.0] * n)[i] - float((list(have) + [Fraction(0)] * n)[i])) <= 1e-3 * max(1.0, abs(float((list(have) + [Fraction(0)] * n)[i])))
                       for i in range(n)):
                    return f"{cheez}: {what}"
    return ""


AUR_KITNI = 3                                        # a film's own motions; more is another model, and stage saancha writes that


def shakl(model: dict, cheez: str) -> tuple:
    """How a motion looks whatever its numbers: where its x–t line goes up, is level or goes down, in order, and which way it bends.
    ((-1, 1), (1,)) comes down, then goes up, and opens upward."""
    way, bend = [], []
    for lo, hi, p, _ in tukde(model, cheez):
        v = _der(p)
        for i in range(1, 40):                       # inside the piece: a moment's rest at its ends is no part of the shape
            s = _val(v, lo + (hi - lo) * Fraction(i, 40))
            way.append((s > 0) - (s < 0))
        a = _val(_der(v), (lo + hi) / 2)
        bend.append((a > 0) - (a < 0))
    way = [w for i, w in enumerate(way) if w or not (0 < i < len(way) - 1 and way[i - 1] * way[i + 1])]      # the turning instant itself is no level part
    return tuple(tuple(x for i, x in enumerate(xs) if not i or x != xs[i - 1]) for xs in (way, bend))


def rekha(points: list) -> list:
    """The pieces of a smooth line through points, [[x, y], ...], by the one rule that never overshoots (Fritsch and Carlson, 1980): where
    the points rise it rises, where they are level it is level, and it has a highest point only where they have one. Three points on one
    straight line are joined by a straight line ("pehle bindu ek seedhi chadhti line mein lagte hain" had a bend before its third point,
    11.10.1b, 29 December 2026). A curve of a book (rate against light, a year's rain, a demand) is known by its points, never by a formula."""
    P = [(num(x), num(y)) for x, y in points]
    if len(P) < 2 or any(b[0] <= a[0] for a, b in zip(P, P[1:])):
        raise ValueError("points: at least two [x, y], each x more than the last")
    h, s = [b[0] - a[0] for a, b in zip(P, P[1:])], [(b[1] - a[1]) / (b[0] - a[0]) for a, b in zip(P, P[1:])]
    if len(P) == 2:
        return [{"t": [str(P[0][0]), str(P[1][0])], "x": [str(P[0][1] - s[0] * P[0][0]), str(s[0])]}]

    def sira(h0, h1, s0, s1):                        # the slope at an end, from its own two stretches
        m = ((2 * h0 + h1) * s0 - h0 * s1) / (h0 + h1)
        return Fraction(0) if m * s0 <= 0 else 3 * s0 if s0 * s1 <= 0 and abs(m) > 3 * abs(s0) else m
    m = [sira(h[0], h[1], s[0], s[1])]
    for i in range(1, len(P) - 1):
        a, b, w1, w2 = s[i - 1], s[i], 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]
        m.append(Fraction(0) if a * b <= 0 else (w1 + w2) / (w1 / a + w2 / b))
    m.append(sira(h[-1], h[-2], s[-1], s[-2]))
    into, away = list(m), list(m)                       # the slope as it comes to a point, and as it leaves it
    run = [i > 0 and s[i - 1] == s[i] or i + 1 < len(s) and s[i] == s[i + 1] for i in range(len(s))]      # a stretch of a straight run
    for i, straight in enumerate(run):
        if straight:
            away[i] = into[i + 1] = s[i]
    for i in range(1, len(P) - 1):                       # where a straight run ends the next stretch goes on from it, unless it would then turn back
        if run[i - 1] and not run[i]:
            away[i] = s[i - 1] if 0 <= s[i - 1] * s[i] and abs(s[i - 1]) <= 3 * abs(s[i]) else s[i]
        if run[i] and not run[i - 1]:
            into[i] = s[i] if 0 <= s[i - 1] * s[i] and abs(s[i]) <= 3 * abs(s[i - 1]) else s[i - 1]
    out = []
    for i, (x0, y0) in enumerate(P[:-1]):
        m0, m1 = away[i], into[i + 1]
        c2, c3 = (3 * s[i] - 2 * m0 - m1) / h[i], (m0 + m1 - 2 * s[i]) / h[i] ** 2
        poly = [y0 - m0 * x0 + c2 * x0 ** 2 - c3 * x0 ** 3, m0 - 2 * c2 * x0 + 3 * c3 * x0 ** 2, c2 - 3 * c3 * x0, c3]      # in x itself, not in x - x0
        out.append({"t": [str(x0), str(P[i + 1][0])], "x": [str(q) for q in poly]})
    return out


BINDU_KITNE = (3, 24)                                # how many points a curve is given by
REKHA_KITNI = 8                                      # how many such curves one film has


def _bindu_se(naam: str, g: dict) -> dict:
    """A curve of the form given by its points, or by its law (``kanoon``), from which code works the points out: its pieces, or why not."""
    many = BINDU_KITNE[1]
    if "kanoon" in g:
        if "points" in g:
            raise ValueError("points or kanoon, not both")
        if g.get("srot") == "kitab" and not (isinstance(g["kanoon"], dict) and g["kanoon"].get("gawah")):
            raise ValueError('srot "kitab" with a law needs a witness: "gawah": [[x, what the book reads there]]')
        g, many = {**{k: v for k, v in g.items() if k != "kanoon"}, "points": kanoon.bindu(g["kanoon"])}, kanoon.KITNE
    if set(g) - {"naam", "points", "srot"} or not str(g.get("naam") or "").strip() or not re.fullmatch(r"[a-z][a-z0-9_]{1,30}", naam):
        raise ValueError("its key in small letters, and naam, points and srot, nothing else")
    if str(g.get("srot") or "") not in ("kitab", "shakl"):
        raise ValueError('srot is "kitab" (the points are the book\'s own numbers) or "shakl" (only the shape is known: no number of it is written)')
    if not isinstance(g["points"], list) or not BINDU_KITNE[0] <= len(g["points"]) <= many:
        raise ValueError(f"points: {BINDU_KITNE[0]} to {BINDU_KITNE[1]} of [along, up]")
    return rekha(g["points"])


def jodo(model: dict | None, aur) -> tuple:
    """The heading's model with the motions a film's form adds to it (``gati_aur``), and what is wrong with them: (model, problems).

    Why (29 December 2026): a line of 2.3 speaks of an x–t graph that comes down, has a lowest point and goes up. None of the heading's
    eight things moves so. The writer drew it himself; BIE refused a curve that is no motion of the model; he then put the ramp's ball
    there, which only rises, and the picture was false. So a form may add a motion when NO motion of the model has its shape. One that
    has is asked for by its name, and its numbers stay the script's own."""
    if not aur:
        return model, []
    if not isinstance(aur, dict) or len([g for g in aur.values() if not isinstance(g, dict) or not {"points", "kanoon"} & set(g)]) > AUR_KITNI or len(aur) > REKHA_KITNI:
        return model, [f"gati_aur: an object of at most {AUR_KITNI} motions, or {REKHA_KITNI} curves with them in all, by name"]
    bare, model = model, model or {"schema": SCHEMA, "gati": {}, "cheezein": {}}      # a heading with no motion of its own: its curves are all the film's
    out, new, names = [], {}, {}
    known = {m: shakl(model, m) for m in model["gati"] if m not in (model.get("apni") or [])}
    for naam, g in aur.items():
        w = f"gati_aur {naam}"
        if naam in model["gati"]:
            if naam not in (model.get("apni") or []):
                out.append(f"{w}: the model has a thing of this name: give the new motion its own")
            continue
        if isinstance(g, dict) and {"points", "kanoon"} & set(g):
            try:
                new[naam], names[naam] = _bindu_se(naam, g), {"naam": str(g["naam"]).strip(), "chhota": str(g["naam"]).strip(), "srot": g["srot"]}
            except (KeyError, TypeError, ValueError, ZeroDivisionError) as exc:
                out.append(f"{w}: {exc}")
            continue
        if not bare:
            out.append(f'{w}: this heading has no motion model: give the curve by its points ({{"naam": what it is, "points": [[along, up], ..], "srot": "kitab" or "shakl"}})')
            continue
        try:
            piece = {"t": [num(x) for x in g["t"]], **{q: num(g.get(q, 0)) for q in ("x0", "v0", "a")}}
            if not re.fullmatch(r"[a-z][a-z0-9_]{1,30}", naam) or len(piece["t"]) != 2 or not 0 <= piece["t"][0] < piece["t"][1] or not str(g.get("naam") or "").strip() or set(g) - {"naam", "t", "x0", "v0", "a"}:
                raise ValueError
            piece = dict({q: str(piece[q]) for q in ("x0", "v0", "a")}, t=[str(x) for x in piece["t"]])
            its = shakl({"gati": {naam: [piece]}}, naam)
        except (KeyError, TypeError, ValueError, ZeroDivisionError, AttributeError):
            out.append(f'{w}: {{"naam": what it is, "t": [from, to], "x0": .., "v0": .., "a": ..}}, its key in small letters')
            continue
        like = [m for m, s in known.items() if s == its]
        if like:
            out.append(f"{w}: {', '.join(like)} of the model goes the same way: say that one in kiska")
            continue
        new[naam], names[naam] = [piece], {"naam": str(g["naam"]).strip(), "chhota": str(g["naam"]).strip()}
    if not new:
        return bare, out
    return dict(model, gati={**model["gati"], **new}, cheezein={**(model.get("cheezein") or {}), **names}, apni=[*(model.get("apni") or []), *new]), out


def _piece(model: dict, cheez: str, t) -> tuple:
    t = num(t)
    parts = tukde(model, cheez)
    if not parts:
        raise KeyError(f"{cheez}: no motion")
    for i, part in enumerate(parts):
        last = i == len(parts) - 1
        if part[0] <= t < part[1] or (last and t == part[1]):
            return part, t
    raise ValueError(f"{cheez}: t = {float(t):g} is outside {float(parts[0][0]):g}..{float(parts[-1][1]):g}")


def x(model: dict, cheez: str, t) -> Fraction:
    part, t = _piece(model, cheez, t)
    return _val(part[2], t)


def v(model: dict, cheez: str, t) -> Fraction:
    part, t = _piece(model, cheez, t)
    return _val(_der(part[2]), t)


def a(model: dict, cheez: str, t) -> Fraction:
    part, t = _piece(model, cheez, t)
    return _val(_der(_der(part[2])), t)


def span(model: dict, cheez: str) -> tuple:
    parts = tukde(model, cheez)
    return parts[0][0], parts[-1][1]


def namune(model: dict, cheez: str, n: int = 61) -> list:
    """n evenly spaced points [t, x, v, a] (floats) over the whole motion, with every join twice (each side's value)."""
    t0, t1 = span(model, cheez)
    times = sorted({t0 + (t1 - t0) * k / (n - 1) for k in range(n)} | {p[1] for p in tukde(model, cheez)[:-1]})
    return [[float(t), float(x(model, cheez, t)), float(v(model, cheez, t)), float(a(model, cheez, t))] for t in times]


def secant_table(model: dict, cheez: str, t, spans=("2", "1", "0.5", "0.1", "0.01")) -> list:
    """Rows of the limit table round time t: [Δt, t₁, t₂, x(t₁), x(t₂), Δx, Δx/Δt] (the book's Table 2.1 for x = 0.08 t³)."""
    t, rows = num(t), []
    for d in spans:
        d = num(d)
        t1, t2 = t - d / 2, t + d / 2
        x1, x2 = x(model, cheez, t1), x(model, cheez, t2)
        rows.append([d, t1, t2, x1, x2, x2 - x1, (x2 - x1) / d])
    return rows


def _roots(poly: list, lo: Fraction, hi: Fraction) -> list:
    """Real roots of a polynomial in [lo, hi], as floats, from the sign changes on a fine grid then bisection."""
    f = lambda s: float(_val(poly, Fraction(s)))
    out, steps = [], 2000
    grid = [float(lo) + (float(hi) - float(lo)) * k / steps for k in range(steps + 1)]
    for p, q in zip(grid, grid[1:]):
        fp, fq = f(p), f(q)
        if fp == 0:
            out.append(p)
        elif fp * fq < 0:
            for _ in range(80):
                m = (p + q) / 2
                if f(p) * f(m) <= 0:
                    q = m
                else:
                    p = m
            out.append((p + q) / 2)
    if f(grid[-1]) == 0:
        out.append(grid[-1])
    return sorted({round(r, 12) for r in out})


def path(model: dict, cheez: str, t1, t2) -> Fraction | float:
    """Path length between two times: |Δx| over each stretch where v keeps its sign."""
    t1, t2 = num(t1), num(t2)
    cuts = {t1, t2}
    for p0, p1, poly, _ in tukde(model, cheez):
        lo, hi = max(p0, t1), min(p1, t2)
        if lo < hi:
            cuts |= {Fraction(r).limit_denominator(10 ** 9) for r in _roots(_der(poly), lo, hi)}
            cuts |= {p0, p1} & {c for c in (p0, p1) if t1 <= c <= t2}
    cuts = sorted(cuts)
    return sum(abs(x(model, cheez, q) - x(model, cheez, p)) for p, q in zip(cuts, cuts[1:]))


def nikalo(model: dict, ask: dict):
    """One quantity the model is asked for. Kinds (key names the thing, "t" the time or span):
    {"x": c, "t": T}, {"v": c, "t": T}, {"a": c, "t": T}, {"chaal": c, "t": T} (|v|),
    {"ausat_v": c, "t": [t1, t2]}, {"ausat_chaal": c, "t": [t1, t2]}, {"doori": c, "t": [t1, t2]} (path length),
    {"visthapan": c, "t": [t1, t2]} (Δx, the area under v–t), {"secant": c, "t": T, "dt": d}, {"ausat_a": c, "t": [t1, t2]} (Δv/Δt),
    {"kab": c, "x": X} (first time x = X), {"rukna": c} (first time v = 0 after the start),
    {"ucchtam": c} (the largest x), {"sapeksh_v": [b, a], "t": T} (b's velocity as seen from a),
    {"pichhla_sira": c, "t": T} (where a long thing's back end is: x is its front, ``cheezein[c].lambai`` its length)."""
    if "x" in ask and "t" in ask:
        return x(model, ask["x"], ask["t"])
    for key, fn in (("v", v), ("a", a)):
        if key in ask:
            return fn(model, ask[key], ask["t"])
    if "chaal" in ask:
        return abs(v(model, ask["chaal"], ask["t"]))
    if "ausat_v" in ask or "visthapan" in ask:
        c = ask.get("ausat_v") or ask.get("visthapan")
        t1, t2 = (num(s) for s in ask["t"])
        d = x(model, c, t2) - x(model, c, t1)
        return d / (t2 - t1) if "ausat_v" in ask else d
    if "ausat_chaal" in ask or "doori" in ask:
        c = ask.get("ausat_chaal") or ask.get("doori")
        t1, t2 = (num(s) for s in ask["t"])
        d = path(model, c, t1, t2)
        return d / (t2 - t1) if "ausat_chaal" in ask else d
    if "ausat_a" in ask:                               # 2.3's car: 0 to 27.8 m/s in 10 s is 2.8 m/s², and nothing could be asked for it
        t1, t2 = (num(s) for s in ask["t"])
        return (v(model, ask["ausat_a"], t2) - v(model, ask["ausat_a"], t1)) / (t2 - t1)
    if "secant" in ask:
        return secant_table(model, ask["secant"], ask["t"], (ask["dt"],))[0][-1]
    if "kab" in ask or "rukna" in ask:
        c = ask.get("kab") or ask.get("rukna")
        for p0, p1, poly, _ in tukde(model, c):
            target = _der(poly) if "rukna" in ask else [poly[0] - num(ask["x"])] + poly[1:]
            found = [r for r in _roots(target, p0, p1) if "kab" in ask or r > float(p0)]
            if found:
                return found[0]
        return None
    if "ucchtam" in ask:
        c = ask["ucchtam"]
        best = None
        for p0, p1, poly, _ in tukde(model, c):
            for s in [float(p0), float(p1)] + _roots(_der(poly), p0, p1):
                val = float(_val(poly, Fraction(s).limit_denominator(10 ** 9)))
                best = val if best is None else max(best, val)
        return best
    if "sapeksh_v" in ask:
        b, a_ = ask["sapeksh_v"]
        return v(model, b, ask["t"]) - v(model, a_, ask["t"])
    if "pichhla_sira" in ask:
        c = ask["pichhla_sira"]
        return x(model, c, ask["t"]) - lambai(model, c) * (-1 if v(model, c, ask["t"]) < 0 else 1)
    raise ValueError(f"cannot work out {ask}")


# what each asked quantity is measured in: x (a place or a length), t (a time), v or a
KIS_IKAI = {"x": "x", "visthapan": "x", "doori": "x", "ucchtam": "x", "pichhla_sira": "x", "kab": "t", "rukna": "t", "v": "v",
            "chaal": "v", "ausat_v": "v", "ausat_chaal": "v", "secant": "v", "sapeksh_v": "v", "a": "a", "ausat_a": "a"}


def _ikai(text) -> str:
    """A unit in one spelling: "m s⁻²", "m/s^2" and "m/s²" are the same."""
    s = str(text or "").strip().replace("−", "-").replace("⁻", "-").replace("²", "2").replace("¹", "1").replace("^", "").replace("·", " ")
    s = "/".join(part.strip() for part in s.split("/"))
    s = s.replace("/s/s", "/s2")
    if not s:
        return ""
    head, *rest = s.split()
    for part in rest:                                          # "m s-2" is "m/s2"
        head += "/" + part.replace("-1", "").replace("-", "") if "-" in part else " " + part
    return head


def ikai_of(model: dict, ask: dict) -> str:
    """The unit the model gives this asked quantity in ("m/s²" for an acceleration, in metres and seconds)."""
    units = model.get("ikai") or {}
    want = next((KIS_IKAI[k] for k in ask if k in KIS_IKAI and not (k == "x" and "kab" in ask)), "")
    lena, samay = str(units.get("x") or ""), str(units.get("t") or "")
    return str(units.get(want) or "") or {"v": f"{lena}/{samay}", "a": f"{lena}/{samay}²"}.get(want, "")


def _gap_ok(fact: dict, want: Fraction, gap: Fraction) -> bool:
    """Near enough: the fact's own ``chhoot``, or 1 % of the number itself or half of its last written place ("3.84" is
    any number that rounds to it). Before 27 December 2026 a number under 1 was let off by a hundredth, a quarter of
    0.04 (Astra's reading of this function)."""
    if fact.get("chhoot") not in (None, ""):
        return gap <= num(fact["chhoot"]) * max(abs(want), Fraction(1))
    said = str(fact.get("kitna")).strip()
    half = Fraction(0) if "/" in said or "e" in said.lower() else Fraction(1, 2 * 10 ** (len(said.partition(".")[2])))
    return gap <= max(CHHOOT * abs(want), half)


def lambai(model: dict, cheez: str) -> Fraction:
    """A thing's own length (``cheezein[c].lambai``, in the model's unit of x); 0 for a point object."""
    return num(((model.get("cheezein") or {}).get(cheez) or {}).get("lambai") or 0)


def jaanch(model: dict) -> list:
    """What is wrong with the model, in plain words; [] when it is whole and agrees with the book."""
    wrong = []
    if model.get("schema") != SCHEMA:
        wrong.append(f"schema is not {SCHEMA}")
    units = model.get("ikai") or {}
    for need in ("x", "t"):
        if not units.get(need):
            wrong.append(f"the unit of {need} is not named (ikai.{need})")
    things = model.get("cheezein") or {}
    for c in things:
        if not (model.get("gati") or {}).get(c):
            wrong.append(f"{c}: has no motion")
    for c in (model.get("gati") or {}):
        if c not in things:
            wrong.append(f"{c}: moves but is not among the cheezein")
            continue
        try:
            parts = tukde(model, c)
        except (KeyError, ValueError, ZeroDivisionError) as exc:
            wrong.append(f"{c}: a piece cannot be read ({exc})")
            continue
        for p, q in zip(parts, parts[1:]):
            if p[1] != q[0]:
                wrong.append(f"{c}: the pieces do not join at t = {float(p[1]):g} (next starts at {float(q[0]):g})")
                continue
            if _val(p[2], p[1]) != _val(q[2], q[0]):
                wrong.append(f"{c}: x jumps at t = {float(p[1]):g}; a thing cannot be in two places")
            if not q[3] and _val(_der(p[2]), p[1]) != _val(_der(q[2]), q[0]):
                wrong.append(f"{c}: v jumps at t = {float(p[1]):g}; a real velocity cannot jump (mark the piece"
                             f" \"jhatka\": true only when the book's own graph is idealised)")
        for p in parts:
            if p[0] >= p[1]:
                wrong.append(f"{c}: a piece runs backwards in time ({float(p[0]):g} to {float(p[1]):g})")
    # every number the book states (kitab) and every number the script says (likha) agrees with the motion
    for f in (model.get("kitab") or []) + (model.get("likha") or []):
        name = f.get("kya") or "?"
        if not f.get("kahan"):
            wrong.append(f"the book or script says \"{name}\" but not where (kahan)")
        try:
            got = nikalo(model, f["nikalo"])
        except Exception as exc:  # the fact asks for what the model cannot say
            wrong.append(f"\"{name}\": the model cannot work it out ({type(exc).__name__}: {exc})")
            continue
        if got is None:
            wrong.append(f"\"{name}\": never happens in the motion")
            continue
        want = num(f["kitna"])
        unit = ikai_of(model, f["nikalo"])
        if unit and _ikai(f.get("ikai")) != _ikai(unit):         # the right number in a wrong unit (Astra's challenge, 27 December
            wrong.append(f"\"{name}\": its unit is {f.get('ikai') or 'not said'}; this quantity is in {unit}")      # 2026: "2 kg" passed)
        gap = abs(Fraction(got) - want) if isinstance(got, Fraction) else Fraction(abs(got - float(want))).limit_denominator(10 ** 9)
        if not _gap_ok(f, want, gap):
            wrong.append(f"\"{name}\": {f.get('kahan')} says {f['kitna']} {f.get('ikai', '')}, the motion gives {float(got):.6g}".rstrip())
    wrong += drishya_problems(model)
    return wrong


def kitab_rows(model: dict) -> list:
    """[kya, book's number, the motion's number, unit, where] for a page or the notes."""
    rows = []
    for f in model.get("kitab") or []:
        got = nikalo(model, f["nikalo"])
        rows.append([f.get("kya"), f.get("kitna"), None if got is None else round(float(got), 6), f.get("ikai", ""), f.get("kahan", "")])
    return rows


# ---- BIE writes the model itself (stage saancha, register 2.9; Navin, 25 December 2026, 19:07) --------------------------
def kahan_problems(model: dict, points: dict, items) -> list:
    """Every script number (``likha``) names a real line of the heading's script ("2.1-k6 line 5": the point and its line,
    counted from 1), and every book number (``kitab``) a real book item of the heading. ``points``: point id → its
    lines; ``items``: the heading's book item ids."""
    out = []
    for f in model.get("likha") or []:
        where = str(f.get("kahan") or "").strip()
        pid, _, rest = where.partition(" line ")
        if pid not in points:
            out.append(f"likha \"{f.get('kya')}\": kahan {where!r} names no point of this heading's script "
                       f"(write \"<point id> line <n>\", e.g. \"{next(iter(points), '2.1-k1')} line 2\")")
        elif not rest.strip().isdigit() or not 1 <= int(rest) <= len(points[pid]):
            out.append(f"likha \"{f.get('kya')}\": {where!r}: point {pid} has lines 1 to {len(points[pid])}")
    for f in model.get("kitab") or []:
        if str(f.get("kahan") or "") not in set(items):
            out.append(f"kitab \"{f.get('kya')}\": kahan {f.get('kahan')!r} is not a book item of this heading")
    for d in model.get("drishya") or []:               # a scene's lines are lines of this heading's script too
        for spec in list(d.get("kahan") or []) + ([d["t_par"].get("kahan")] if d.get("t_par") else []):
            for pid, n in kahan_lines(spec):
                if pid not in points or not 1 <= n <= len(points[pid]):
                    out.append(f"drishya \"{d.get('naam')}\": {spec!r} names no line of this heading's script")
                    break
    return out


def _facts(model: dict) -> list:
    out = []
    for f in (model.get("likha") or []) + (model.get("kitab") or []):
        try:
            out.append((str(f.get("kahan") or "").partition(" line ")[0], num(f["kitna"]), str(f.get("ikai") or ""),
                        num(f.get("chhoot", CHHOOT)), str(f.get("kya") or "")))
        except (KeyError, ValueError, ZeroDivisionError):
            continue
    return out


def mel(theirs: dict, ours: dict) -> dict:
    """How far two models of one heading agree, by the numbers they hold: each of ``theirs``'s facts (a number the script
    or the book says) is met when ``ours`` holds the same number, in the same unit, at the same point. Returns
    {"facts": [met, of], "kam": what ours lacks, "naye": how many of ours theirs does not hold}."""
    a, b = _facts(theirs), _facts(ours)
    def same(f, g):
        return f[0] == g[0] and f[2] == g[2] and abs(f[1] - g[1]) <= max(f[3], g[3]) * max(abs(f[1]), Fraction(1))
    met = [f for f in a if any(same(f, g) for g in b)]
    return {"facts": [len(met), len(a)], "kam": [f[4] for f in a if f not in met],
            "naye": sum(1 for g in b if not any(same(f, g) for f in a))}


def milao(new: dict, old: dict) -> dict:
    """A heading's model written again, with what the held one knew and the new one leaves out: each of ``old``'s facts
    that ``new`` lacks (``mel``) comes in with the thing it is about (its motion as it was, under its own name, or the
    new model's thing that moves just so). The new model's scenes and numbers stand; nothing BIE had checked is lost by
    writing a model again (job ph19-saancha-21-sthir: 14 scenes with their stations, and 18 of 69 facts gone, the
    Earth's among them)."""
    out = json.loads(json.dumps(new))
    lacks, moves = set(mel(old, new)["kam"]), old.get("gati") or {}
    def like(cheez):
        mine = tukde(old, cheez)
        for c in out.get("gati") or {}:
            if tukde(out, c) == mine and lambai(out, c) == lambai(old, c):
                return c
        name = cheez if cheez not in out["gati"] else cheez + "_pehle"
        out["gati"][name] = moves[cheez]
        out["cheezein"][name] = (old.get("cheezein") or {}).get(cheez) or {"naam": cheez}
        return name
    def named(x):
        return [named(v) for v in x] if isinstance(x, list) else {k: named(v) for k, v in x.items()} if isinstance(x, dict) \
            else like(x) if isinstance(x, str) and x in moves else x
    for part in ("likha", "kitab"):
        for f in old.get(part) or []:
            if str(f.get("kya") or "") not in lacks:
                continue
            before = json.loads(json.dumps(out))
            out.setdefault(part, []).append(dict(f, nikalo=named(f.get("nikalo") or {})))
            if jaanch(out):                              # a fact the merged model cannot say stays out
                out = before
    return out


# ---- scenes: which things move together where, and on which lines of the script (the photo-look manch) -------------
# what a motion's number is measured in: a length, a time, a speed, an acceleration
CHAAL_NAAP = ({"L": 1}, {"T": 1}, {"L": 1, "T": -1}, {"L": 1, "T": -2})


def _jaane(model: dict) -> list:
    """Every number of this model, by size: what the book and the script say of its motions, the moments they were asked at,
    and what the motions are made of."""
    out = []

    def rakho(value):
        try:
            out.append(abs(float(num(value))))
        except (ValueError, TypeError, ZeroDivisionError):
            pass
    for f in (model.get("kitab") or []) + (model.get("likha") or []):
        rakho(f.get("kitna"))
        ask = f.get("nikalo") or {}
        for value in (ask.get(k) for k in ("t", "dt", "x")):
            for one in value if isinstance(value, list) else [value]:
                rakho(one)
            if isinstance(value, list) and len(value) == 2:
                rakho(num(value[1]) - num(value[0]))
    for cheez, parts in (model.get("gati") or {}).items():
        rakho(((model.get("cheezein") or {}).get(cheez) or {}).get("lambai"))
        for p in parts:
            for value in (p.get("x0"), p.get("v0"), p.get("a"), *(p.get("t") or []), *(p.get("x") or [])):
                rakho(value)
    return out


def chhoote(model: dict | None, points: dict) -> dict:
    """The script's lines that say a length, a time or a speed no motion of this model gives: {"2.4-k4 line 7": ["40 m"]}.
    ``points``: point id → its lines. A model can be whole, true and still know nothing of the car the script itself brings:
    2.4's knew the book's ball and ruler, and 38 of the 81 lines that say such a number had nothing behind them; the models
    BIE's writer made of 2.1 and 2.2 from their scripts leave 4 of 36 and 1 of 72, none of them a motion's (a day of 24
    hours, a hill road). So this counts what is missing; it cannot say that a line it names must be a motion."""
    from .. import soch
    known, out = _jaane(model or {}), {}
    for pid, lines in points.items():
        for n, text in enumerate(lines, 1):
            for value, unit in soch.numbers(f"{text} "):
                size = soch.ikai(unit) if unit else None
                if not value or not size or {k: v for k, v in size[1].items() if v} not in CHAAL_NAAP:
                    continue
                said = abs(float(value * size[0]))
                if not any(abs(said - k) <= 0.02 * k for k in known):            # "lagbhag 28 m" is 27.8
                    out.setdefault(f"{pid} line {n}", []).append(f"{float(abs(value)):g} {unit}")
    return out


def kahan_lines(text: str) -> list:
    """("2.1-k6", n) for each script line a place names: "2.1-k6 line 5", "2.1-k6 lines 2-6"."""
    import re
    m = re.fullmatch(r"\s*(\S+)\s+lines?\s+(\d+)(?:\s*-\s*(\d+))?\s*", str(text or ""))
    if not m:
        return []
    a, b = int(m.group(2)), int(m.group(3) or m.group(2))
    return [(m.group(1), n) for n in range(a, b + 1)] if a <= b else []


def drishya_problems(model: dict) -> list:
    """A model's scenes (``drishya``): each names things of the model that move in it, a place BIE can show (``JAGAH``)
    and the script lines it is shown on; its anchor (``t_par``: this story time at the start of that line) is one of
    them; a fixed thing (``sthir``: a bridge) has a span on the line of x."""
    wrong = []
    things = model.get("cheezein") or {}
    guessed = {c for c, v in things.items() if (v or {}).get("anumaan")}
    for f in (model.get("likha") or []) + (model.get("kitab") or []):     # a shown-only motion has no number of its own
        named = {str(v) for v in (f.get("nikalo") or {}).values() if isinstance(v, str)} | \
            {str(x) for v in (f.get("nikalo") or {}).values() if isinstance(v, list) for x in v}
        if named & guessed:
            wrong.append(f"\"{f.get('kya')}\" is about {', '.join(sorted(named & guessed))}, a motion marked anumaan "
                         "(numbers of BIE's choosing): the script's numbers come only from motions it states")
    for n, d in enumerate(model.get("drishya") or [], 1):
        name = d.get("naam") or f"drishya {n}"
        for c in d.get("cheez") or []:
            if c not in things:
                wrong.append(f"{name}: {c} is not among the cheezein")
        if not d.get("cheez"):
            wrong.append(f"{name}: no thing moves in it")
        if d.get("jagah") not in JAGAH:
            wrong.append(f"{name}: jagah {d.get('jagah')!r} is not one BIE can show ({', '.join(JAGAH)})")
        shown = [x for k in d.get("kahan") or [] for x in kahan_lines(k)]
        if not shown:
            wrong.append(f"{name}: no script line is named (kahan: \"2.1-k6 lines 2-6\")")
        anchor = d.get("t_par") or {}
        if anchor:
            at = kahan_lines(anchor.get("kahan"))
            if len(at) != 1 or at[0] not in shown:
                wrong.append(f"{name}: its anchor names a line that is not one of its own")
            try:
                num(anchor.get("t"))
            except (TypeError, ValueError, ZeroDivisionError):
                wrong.append(f"{name}: its anchor's time cannot be read")
        for s in d.get("sthir") or []:
            try:
                a, b = (num(v) for v in s.get("x") or [])
                if a >= b:
                    raise ValueError
            except (TypeError, ValueError, ZeroDivisionError):
                wrong.append(f"{name}: the fixed thing {s.get('naam')!r} needs x as [from, to]")
    return wrong
