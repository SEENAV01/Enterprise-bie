"""Whose motion each thing of a measuring world shows, world by world, and whether the line that is drawn goes the way the words say.

Why (28 December 2026, 2.3). The form says once for a whole film whose a name is ("Curve": the ball pushed up), and "Curve" stands in five
worlds of it: over "Positive a", over the car's axes, over "a = 0". One name for all of them drew the pushed ball everywhere: "iska curve
neeche aata hai aur phir upar jaata hai" was said over a curve that goes up and comes down, "acceleration bhi plus hai" over a line that
falls, and code counted the lines as done, for every number on the screen was right.

``malik`` settles it for one world from what the form itself holds, nearest first: the thing's own ``kiska``; what the moments of this
world say of it; what the lines it is on ask of (``puch``); the constants that were typed with it, when they are another thing's motion, or nobody's (then the curve is drawn as it
was typed: a shape that belongs to no thing); its name on the screen, when that is a thing of the model; the film's word for the name. What
stands on a graph with one curve is that curve's. ``ulta`` then reads the words of a line against the line that is drawn: up, down, level;
v and a plus, minus or zero. Two that differ are said, never drawn over."""
from __future__ import annotations

import re

from . import soch_film, vastu

VAKRA = ("naap.vakra", "naap.tukde")
UPAR = re.compile(r"(?i)\bupar\s+(?:ki\s+(?:or|taraf)\s+)?(?:chadh|jaa|uth|ban)\w*|\bchadh(?:t[aie]|e|ne|en|ein)?\b|\bneeche\s+se\s+upar\b")
NEECHE = re.compile(r"(?i)\bneeche\s+(?:ki\s+(?:or|taraf)\s+)?(?:gir|jaa|aa|utar|jhuk|ban)\w*|\butar(?:t[aie]|e|ne|en|ein|kar)?\b|\bupar\s+se\s+neeche\b")
LETI = re.compile(r"(?i)\bhorizontal\b|\bleti\b")
HOTI = re.compile(r"(?i)\b(?:hone|hoti|hota|ho)\s+(?:lag|jaa|ga[yi])\w*|\bban\s+jaa\w*")      # it comes to be so: at its end, not all along
CHINH = {"plus": 1, "positive": 1, "+": 1, "minus": -1, "negative": -1, "−": -1, "-": -1, "zero": 0, "0": 0}
A_KA = (re.compile(r"(?i)\b(plus|minus|positive|negative|zero)\s+(?:a\b|acceleration)"), re.compile(r"(?i)\bacceleration\s+(?:bhi\s+|wahi\s+)?(plus|minus|positive|negative|zero)(?!\s+\d)"),
        re.compile(r"(?<![\w₀-₉])a\s*(?:=\s*)?([+−]|0)(?!\s*[\d.])"))
V_KA = (re.compile(r"(?i)\bvelocity\s+(?:bhi\s+|dono\s+)?(plus|minus|positive|negative)(?!\s+\d)"), re.compile(r"(?i)\b(plus|minus)\s+(?:x\s+)?direction\s+mein\b"), re.compile(r"(?<![\w₀-₉|])v\s*([+−])(?!\s*[\d.])"))


def _typed(maan: dict) -> list:
    """The constants somebody typed for a curve; [] when none, or all of them zero."""
    got = [float(maan.get(k) or 0) for k in "abcd"]
    return got if any(k in maan for k in "abcd") and any(got) else []


def _of(model: dict | None, thing: str, kya: str) -> list:
    """The motion of one thing as pieces of plain numbers; [] when the model has none."""
    try:
        return [(float(a), float(b), [float(c) for c in p]) for a, b, p in soch_film.motions(model, thing, kya)]
    except (KeyError, TypeError, ValueError):
        return []


def _at(poly: list, t: float) -> float:
    return sum(c * t ** k for k, c in enumerate(poly))


def jaisi(model: dict | None, poly: list, kya: str, lo: float, hi: float) -> list:
    """The things of the model whose motion these constants are, between two moments."""
    out, many = [], [lo + (hi - lo) * i / 8 for i in range(9)]
    high = max([abs(_at(poly, t)) for t in many] + [1e-9])
    for name in (model or {}).get("gati") or {}:
        pieces = _of(model, name, kya)
        have = [next((_at(p, t) for a, b, p in pieces if a - 1e-9 <= t <= b + 1e-9), None) for t in many]
        if sum(h is not None for h in have) >= 5 and all(h is None or abs(h - _at(poly, t)) <= 0.006 * high for h, t in zip(have, many)):
            out.append(name)
    return out


def do_malik(things: list, rows: list, model: dict | None) -> tuple:
    """(the things, the lines): a curve that the form gives to another thing on a line of its own ("neeche girti
    seedhi line", the car that comes back) is a second curve on the same graph, as far as that thing's motion is inside it. Until now such
    a line was drawn over the first thing's curve, or sent back. The second one knows whose place it takes (``jaisa``)."""
    gati, axes = (model or {}).get("gati") or {}, {x.get("naam"): x.get("maan") or {} for x in things if x.get("card") == "naap.graph"}
    things, rows = list(things), [dict(r, pal=[dict(p) for p in r.get("pal") or []]) for r in rows]
    for x in [x for x in things if x.get("card") == "naap.vakra" and x.get("par") in axes]:
        ax = axes[x["par"]]
        kya, have = soch_film.kya_hai(ax.get("y_naam")), {y.get("naam") for y in things}
        for other in dict.fromkeys(p["kiska"] for r in rows for p in r["pal"] if p.get("cheez") == x["naam"] and p.get("kiska") in gati and p["kiska"] != x.get("gati_yahan")):
            if any(y.get("card") in VAKRA and y.get("par") == x["par"] and y is not x and (y.get("gati_yahan") or y.get("kiska")) == other for y in things):
                continue                                     # that thing has its own line here
            pieces = _of(model, other, kya)
            lo, hi, down, up = float(ax.get("x_se", 0)), float(ax.get("x_tak", 1)), float(ax.get("y_se", 0)), float(ax.get("y_tak", 1))
            room = 0.02 * (up - down)
            see = [(t, next((_at(p, t) for a, b, p in pieces if a - 1e-9 <= t <= b + 1e-9), None)) for t in (lo + (hi - lo) * i / 200 for i in range(201))]
            inside = [t for t, v in see if v is not None and down - room <= v <= up + room]
            if len(inside) < 20 or see[0][1] is None or inside[0] > lo + 1e-9:
                continue
            till = next((t for t, u in zip(inside, inside[1:]) if u - t > (hi - lo) / 100), inside[-1])
            naam = f"{x['naam']} ({other})"
            if naam in have:
                continue
            things.append({"naam": naam, "card": "naap.vakra", "par": x["par"], "kiska": other, "gati_yahan": other, "jaisa": x["naam"], "maan": {"se": lo, "tak": round(till, 6), "naam": ""}})
            for r in rows:
                for p in r["pal"]:
                    if p.get("cheez") == x["naam"] and p.get("kiska") == other:
                        p["cheez"] = naam
            if any(p.get("cheez") == naam and p.get("kriya") == "naapna" for r in rows for p in r["pal"]):      # its slope has a triangle of its own, on it
                a, b = lo + (till - lo) * 0.3, lo + (till - lo) * 0.6
                things.append({"naam": f"Tikona {naam}", "card": "naap.tikona", "par": x["par"], "maan": {k: round(v, 6) for k, v in zip(("x1", "y1", "x2", "y2"), (a, next(_at(p, a) for s, e, p in pieces if s - 1e-9 <= a <= e + 1e-9), b, next(_at(p, b) for s, e, p in pieces if s - 1e-9 <= b <= e + 1e-9)))}})
    return things, rows


def har_line(rows: list, owner: dict) -> list:
    """Whose each thing is as each line is said: the world's word for it, until a moment gives it to another ("Velocity ank" is the
    pushed ball's on line 3 and the falling ball's on line 40, on the same road)."""
    out = []
    for r in rows:
        out.append({k: v for k, v in dict(owner, **{p["cheez"]: p["kiska"] for p in r.get("pal") or [] if p.get("cheez") and p.get("kiska")}).items() if v})
    return out


def malik(things: list, rows: list, form: dict, model: dict | None) -> list:
    """The things of one world, each that shows a motion with ``gati_yahan``: whose it is here ("" for nobody's), and a curve that is
    nobody's with ``apni``: the constants it was typed with."""
    gati, film = (model or {}).get("gati") or {}, form.get("kiska") or {}
    chhota: dict = {}
    for k, v in ((model or {}).get("cheezein") or {}).items():
        chhota.setdefault(str((v or {}).get("chhota") or "").lower(), []).append(k)
    said, asked, bina = {}, {}, set()
    for r in rows:
        of = {w for m in r.get("maan") or [] if isinstance(m.get("puch"), dict) for v in m["puch"].values() for w in (v if isinstance(v, list) else [v]) if isinstance(w, str) and w in gati}
        for p in r.get("pal") or []:
            asked.setdefault(str(p.get("cheez")), set()).update(of)
            if not p.get("kiska"):
                bina.add(str(p.get("cheez")))
            if p.get("kiska"):
                said.setdefault(str(p.get("cheez")), set()).add(p["kiska"])
    axes = {x.get("naam"): x.get("maan") or {} for x in things if x.get("card") == "naap.graph"}
    out, on = [], {}
    for x in things:
        x, name = dict(x), str(x.get("naam"))
        its = said.get(name) or said.get(str(x.get("kaha"))) or set()
        whose = x.get("kiska") or (next(iter(its)) if len(its) == 1 else "")
        maan = x.get("maan") or {}
        if x.get("card") in VAKRA:
            label = str(maan.get("naam") or "").strip().lower()
            film_ka = film.get(name) or film.get(x.get("kaha")) or ""
            kya = soch_film.kya_hai((axes.get(x.get("par")) or {}).get("y_naam"))
            ax = axes.get(x.get("par")) or {}
            lo, hi = float(maan.get("se", ax.get("x_se", 0)) or 0), float(ax.get("x_tak", 1) if maan.get("tak") in (None, 0) else maan["tak"])
            typed = _typed(maan) if x["card"] == "naap.vakra" and hi > lo else []
            if its and film_ka and film_ka not in its and not x.get("kiska") and {name, str(x.get("kaha"))} & bina and \
                    2 * len({r.get("n") for r in rows if any(p.get("cheez") in (name, x.get("kaha")) and p.get("kiska") for p in r.get("pal") or [])}) < len({r.get("n") for r in rows if any(p.get("cheez") in (name, x.get("kaha")) for p in r.get("pal") or [])}):      # one line of several shows another thing's curve; the others are the film's (``do_malik`` makes it a second one)
                whose = film_ka
            fits = jaisi(model, typed, kya, lo, hi) if typed else []
            if not whose and typed and film_ka not in fits:
                whose = fits[0] if fits else ""
                if not fits:
                    x["apni"] = typed
            elif not whose:
                own = label if label in gati else (chhota.get(label) or [""])[0] if len(chhota.get(label) or []) == 1 else ""
                whose = own or film_ka
            on.setdefault(x.get("par"), []).append((whose, x.get("apni")))
            x["gati_yahan"] = whose
        else:                                            # "Velocity ank" is the falling ball's in one world and the pushed ball's here: the lines it is on ask of one thing
            of = asked.get(name) or asked.get(str(x.get("kaha"))) or set()
            film_ka = film.get(name) or film.get(x.get("kaha")) or ""
            if its and film_ka and not x.get("kiska") and {name, str(x.get("kaha"))} & bina:      # one line gives it to another thing, the others leave it as the film has it (``har_line``)
                whose = film_ka
            whose = whose or (next(iter(of)) if len(of) == 1 and film_ka and film_ka not in of else "")
            if whose:
                x["gati_yahan"] = whose
        out.append(x)
    lines = {x.get("naam") for x in things if x.get("card") == "naap.rekha"}
    movers: dict = {}
    for x in out:
        if x.get("par") in lines and x.get("card") in ("naap.bindu", "naap.gaadi"):
            movers.setdefault(x["par"], set()).add(x.get("gati_yahan") or x.get("kiska") or film.get(x.get("naam")) or film.get(x.get("kaha")) or "")
    for x in out:                                        # a bar on the road of one moving thing is how far that thing went
        if x.get("card") == "naap.patti" and len(movers.get(x.get("par")) or ()) == 1 and not (x.get("gati_yahan") or x.get("kiska") or film.get(x.get("naam"))):
            x["gati_yahan"] = next(iter(movers[x["par"]]))
    for x in out:                                        # a chord, a dot or an area on a graph with one curve is that curve's
        if x.get("card") in ("naap.jeeva", "naap.bindu", "naap.kshetra", "naap.tikona", "naap.khadi") and len(on.get(x.get("par")) or []) == 1 and not x.get("kiska"):
            x["gati_yahan"] = on[x["par"]][0][0]
    return out


def _sign(v: float, small: float) -> int:
    return 0 if abs(v) <= small else 1 if v > 0 else -1


def _roop(card: str, maan: dict, lo: float, hi: float, kya: str, dhaaga: list | None = None) -> dict:
    """What the drawn line does between two moments: {"jaati": its way up (1), down (−1), level (0) or None when it turns, "v", "a":
    the signs of the motion it shows, or None where they change or the line does not tell}."""
    many = [lo + (hi - lo) * (i + 0.5) / 12 for i in range(12)]
    if card == "naap.vakra" and dhaaga:
        f, e = vastu.taar(dhaaga), (hi - lo) / 400
        y, dy, d2 = ([g(t) for t in many] for g in (f, lambda t: (f(t + e) - f(t - e)) / (2 * e), lambda t: (f(t + e) - 2 * f(t) + f(t - e)) / e ** 2))
    elif card == "naap.vakra":
        p = [float(maan[k]) for k in "abcd"]
        y, dy, d2 = ([f(t) for t in many] for f in (lambda t: _at(p, t), lambda t: p[1] + 2 * p[2] * t + 3 * p[3] * t * t, lambda t: 2 * p[2] + 6 * p[3] * t))
    else:
        points = soch_film._kone(maan)
        many = [t for t in many if points[0][0] <= t <= points[-1][0]] or many[:1]
        y, dy, d2 = [_at(soch_film._seedha(points, t), t) for t in many], [soch_film._seedha(points, t)[1] for t in many], [0.0]
    high = max([abs(v) for v in y] + [1e-9])
    one = lambda vals, small: (lambda s: s.pop() if len(s) == 1 else None)({_sign(v, small) for v in vals})
    out = {"jaati": one(dy, 1e-6 * high), "v": None, "a": None}
    if card == "naap.vakra" and dhaaga:               # a curve through points that rises and then stays "goes up", and it "comes to be level"
        steep = max(map(abs, dy)) or 1.0
        ways = {_sign(v, 0.02 * steep) for v in dy} - {0}
        if len(ways) == 1 and abs(y[-1] - y[0]) > 0.1 * high:
            out["jaati"] = ways.pop()
        out["ruki"] = abs(dy[-1]) < 0.15 * max(abs(vastu.taar(dhaaga)(k[0] + e) - vastu.taar(dhaaga)(k[0] - e)) / (2 * e) for k in dhaaga)
    if kya == "x":
        out.update(v=out["jaati"], a=one(d2, 1e-6 * high) if card == "naap.vakra" else 0)
    elif kya == "v":
        out.update(v=one(y, 1e-6 * high), a=out["jaati"])
    return out


def _chinh(text: str, how: tuple) -> int | None:
    """The one sign a text gives a quantity; None when it gives none, or two."""
    got = {CHINH[m.group(1).lower()] for k in how for m in k.finditer(text)}
    return got.pop() if len(got) == 1 else None


WAY = {1: "goes up", -1: "goes down", 0: "is level", None: "turns on its way"}


def ulta(card: str, maan: dict, lo: float, hi: float, kya: str, seen: str, voice: str = "", dhaaga: list | None = None) -> list:
    """How a drawn line is against the words: ``seen`` is what the moment shows, ``voice`` the line as it is said (read for the signs of
    v and a alone: it may speak of another thing's way)."""
    if hi <= lo:
        return []
    drawn, out = _roop(card, maan, lo, hi, kya, dhaaga), []
    ways = [w for how, w in ((UPAR, 1), (NEECHE, -1), (LETI, 0)) if how.search(seen)]
    if len(ways) == 1 and drawn["jaati"] != ways[0] and not (ways[0] == 0 and drawn.get("ruki") and HOTI.search(seen)):
        out.append(f"a line that {WAY[ways[0]]} is asked for and the one drawn {WAY[drawn['jaati']]}")
    for q, how, word in (("a", A_KA, "acceleration"), ("v", V_KA, "velocity")):
        want = _chinh(seen, how)
        want = _chinh(voice, how) if want is None else want
        if want is not None and kya in ("x", "v") and drawn[q] != want:
            out.append(f"{word} {({1: 'plus', -1: 'minus', 0: 'zero'})[want]} is spoken of and on the line drawn it {'changes' if drawn[q] is None else 'is ' + {1: 'plus', -1: 'minus', 0: 'zero'}[drawn[q]]}")
    return out
