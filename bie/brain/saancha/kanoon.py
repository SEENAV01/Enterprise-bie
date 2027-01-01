"""Curves whose law is known: growth, saturation, an S, an optimum, an inverse, a wave (1 January 2027; NIYAM TG-223).

Ninety-six ideas of the four Class 11 books ask for a curve (rate against substrate, oxygen against its pressure, a population, pressure against volume, an absorption band). Until now a film's form gave a curve by points, and a writer who knew only its shape made the points up. Most of these curves have a law.
So the form may say the law and its numbers, and code works the points out; and where the numbers are the book's, it says what the book itself reads off the curve (``gawah``: at 40 mm Hg, 75 per cent), and a curve that does not go there is refused. The law and the book are two witnesses of one line.

    {"kya": "hill", "had": 100, "aadha": 26.6, "n": 2.7, "se": 0, "tak": 120, "gawah": [[40, 75], [104, 97]]}

No subject is known here: the same "hill" is an enzyme, a leaf in the light and blood with its oxygen."""
from __future__ import annotations

import math

KITNE = 48                                # points of one curve: twice what a writer may give by hand (``gati.BINDU_KITNE``)
CHHOOT = 0.06                             # how far from the book's own reading a curve may pass, as a share of its whole height

# what each law is called, what it says, and its numbers: those it must be given, and those that have a usual value
KANOON = {
    "badhat": ("shuru × e^(dar × x): it grows by the same share again and again (dar over 0), or falls so (under 0)", ("shuru", "dar"), {}),
    "S": ("had ÷ (1 + (had ÷ shuru − 1) × e^(−dar × x)): it grows fast and comes to rest at had", ("shuru", "had", "dar"), {}),
    "hill": ("had × xⁿ ÷ (aadhaⁿ + xⁿ): it rises and is full at had, half full at aadha; n = 1 a plain saturation, over 1 an S", ("had", "aadha"), {"n": 1.0}),
    "ghanti": ("a hill with its top had at beech, half as high baayein before it and daayein after it", ("had", "beech", "baayein"), {"daayein": None, "neev": 0.0}),
    "ulta": ("k ÷ xⁿ: twice the one, half the other (n = 1), a quarter (n = 2)", ("k",), {"n": 1.0}),
    "lehar": ("neev + had × sin(2π × x ÷ lambai)", ("had", "lambai"), {"neev": 0.0}),
    "jod": ("several of these added up (hisse: a list of them): two bands of one pigment", ("hisse",), {}),
}


class Galat(ValueError):
    """The law of a curve is not said so that code can work it out."""


def _ank(q: dict, k: str, usual=None) -> float:
    try:
        v = float(q.get(k, usual))
    except (TypeError, ValueError):
        raise Galat(f"{q.get('kya')}: {k} is a number") from None
    if not math.isfinite(v):
        raise Galat(f"{q.get('kya')}: {k} is a number")
    return v


def rule(q: dict):
    """The law as a function of x; what is wrong with its numbers is said."""
    kya = str((q or {}).get("kya") or "")
    if kya not in KANOON:
        raise Galat(f"kya is one of {', '.join(KANOON)}")
    _, need, usual = KANOON[kya]
    extra = set(q) - {"kya", "se", "tak", "gawah", *need, *usual}
    missing = [k for k in need if k not in q]
    if extra or missing:
        raise Galat(f"{kya}: " + "; ".join([*([f"it needs {', '.join(missing)}"] if missing else []), *([f"{', '.join(sorted(extra))} is no number of it"] if extra else [])]))
    if kya == "jod":
        parts = q["hisse"]
        if not isinstance(parts, list) or not 2 <= len(parts) <= 6 or any(not isinstance(p, dict) or p.get("kya") == "jod" for p in parts):
            raise Galat("jod: hisse is a list of 2 to 6 of the other laws")
        its = [rule(p) for p in parts]
        return lambda x: sum(f(x) for f in its)
    g = {k: _ank(q, k, usual.get(k)) for k in (*need, *usual) if q.get(k, usual.get(k)) is not None}
    over = {"hill": ("aadha", "n"), "ghanti": ("baayein",), "ulta": ("n",), "lehar": ("lambai",), "S": ("shuru", "had")}.get(kya, ())
    low = [k for k in over if g[k] <= 0] + (["daayein"] if g.get("daayein", 1) <= 0 else [])
    if low:
        raise Galat(f"{kya}: {', '.join(low)} is more than nought")
    if kya == "badhat":
        return lambda x: g["shuru"] * math.exp(g["dar"] * x)
    if kya == "S":
        return lambda x: g["had"] / (1 + (g["had"] / g["shuru"] - 1) * math.exp(-g["dar"] * x))
    if kya == "hill":
        return lambda x: g["had"] * x ** g["n"] / (g["aadha"] ** g["n"] + x ** g["n"]) if x > 0 else 0.0
    if kya == "ghanti":
        return lambda x: g["neev"] + (g["had"] - g["neev"]) * 0.5 ** (((x - g["beech"]) / (g["baayein"] if x < g["beech"] else g.get("daayein", g["baayein"]))) ** 2)
    if kya == "ulta":
        return lambda x: g["k"] / x ** g["n"]
    return lambda x: g["neev"] + g["had"] * math.sin(2 * math.pi * x / g["lambai"])


def _khaas(q: dict) -> list:
    """Where a law has its top, so that a point of the curve stands there."""
    if q["kya"] == "ghanti":
        return [float(q["beech"])]
    if q["kya"] == "lehar":
        return [float(q["lambai"]) * (k / 4) for k in range(0, 200)]
    return [x for p in q.get("hisse") or [] for x in _khaas(p)]


def bindu(q: dict) -> list:
    """The points of a curve by its law, [[x, y], ...]: as many as it needs where it bends, none where it runs straight; and its witnesses are heard."""
    if not isinstance(q, dict):
        raise Galat('the law is an object: {"kya": ..., its numbers, "se": .., "tak": ..}')
    f, a, b = rule(q), _ank(q, "se", 0), _ank(q, "tak")
    if not a < b:
        raise Galat("se is less than tak")
    if q["kya"] == "ulta" and a <= 0:
        raise Galat("ulta: se is more than nought, for at nought it has no end")
    try:
        many = [a + (b - a) * i / 480 for i in range(481)]
        ys = [f(x) for x in many]
    except (OverflowError, ZeroDivisionError):
        raise Galat(f"{q['kya']}: from {a:g} to {b:g} it grows past every number") from None
    if not all(map(math.isfinite, ys)):
        raise Galat(f"{q['kya']}: from {a:g} to {b:g} it grows past every number")
    tall = (max(ys) - min(ys)) or 1.0
    for w in q.get("gawah") or []:
        if not isinstance(w, (list, tuple)) or len(w) != 2:
            raise Galat("gawah: [[x, what the book reads there], ...]")
        x, said = float(w[0]), float(w[1])
        if not a <= x <= b:
            raise Galat(f"gawah: {x:g} is outside {a:g} to {b:g}")
        if abs(f(x) - said) > CHHOOT * tall:
            raise Galat(f"gawah: the book has {said:g} at {x:g}, and this law gives {f(x):.3g} there: one of its numbers is wrong")
    at = sorted({a, b, *(x for x in _khaas(q) if a < x < b)})
    if len(at) > KITNE:
        raise Galat(f"lehar: too many waves between {a:g} and {b:g} for one picture")
    while len(at) < KITNE:                                                  # a point where a straight line from point to point is farthest from the law
        worst, where = 0.0, None
        for x0, x1 in zip(at, at[1:]):
            y0, y1 = f(x0), f(x1)
            for x, y in zip(many, ys):
                if x0 < x < x1:
                    off = abs(y - (y0 + (y1 - y0) * (x - x0) / (x1 - x0)))
                    if off > worst:
                        worst, where = off, x
        if where is None or worst < 0.004 * tall and len(at) >= 3:
            break
        at.append(where)
        at.sort()
    return [[round(x, 6), round(f(x), 6)] for x in at]


def bolo() -> str:
    """The laws in short, for the writer."""
    return "\n".join(f'  "{k}": {said}. Numbers: {", ".join(need)}{"".join(f", {u} (usually {v:g})" if v is not None else f", {u} (if not the same)" for u, v in usual.items())}' for k, (said, need, usual) in KANOON.items())
