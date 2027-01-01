"""Sizes on one line: an atom, a cell and a man together (1 January 2027; NIYAM TG-222).

Eleven of the 270 ideas of Biology's nineteen chapters ask how large a thing is beside another (a bacterium and a cell, the DNA's length and the nucleus it lies in, a sarcomere and the muscle), and BIE had no way to show it: on a number line with even steps the small ones all stand at nought.
Here from one mark to the next everything is ten times as large (card ``naap.seedhi``), and each thing stands at its true size (``naap.qad``), which the form says in metres or as a person says it ("2 µm"). Code makes the line as long as the things on it need, and sets their names one over another where they would touch.
No subject is known here."""
from __future__ import annotations

import math
import re

from . import vastu

SEEDHI, QAD = "naap.seedhi", "naap.qad"
IKAI = {"km": 1e3, "m": 1.0, "metre": 1.0, "meter": 1.0, "cm": 1e-2, "centimetre": 1e-2, "mm": 1e-3, "millimetre": 1e-3, "µm": 1e-6, "μm": 1e-6, "um": 1e-6, "micrometre": 1e-6, "micron": 1e-6, "nm": 1e-9, "nanometre": 1e-9, "å": 1e-10, "angstrom": 1e-10, "pm": 1e-12}
NAAP = re.compile(r"(?i)(\d[\d,]*(?:\.\d+)?)(?:\s*(?:-|–|se|to)\s*(\d[\d,]*(?:\.\d+)?))?\s*(" + "|".join(sorted(map(re.escape, IKAI), key=len, reverse=True)) + r")s?(?![\w])")
GUNA = re.compile(r"(?i)\b(?:guna|gun[ei]|times|arc|kitn[aei]\s+(?:bad|chhot|lamb|mot)\w*)\b")
LEVEL = (6.0, 12.4, 18.8, 25.2)           # how high over the line a name may stand


def metre(text) -> list:
    """The sizes that a text says, in metres: "10–20 µm" is the size in its middle (on a line of tens: 14 µm), "2 µm" itself."""
    out = []
    for a, b, unit in NAAP.findall(str(text or "")):
        lo = float(a.replace(",", ""))
        hi = float(b.replace(",", "")) if b else lo
        if lo > 0 and hi > 0:
            out.append(math.sqrt(lo * hi) * IKAI[unit.lower()])
    return out


def qad(x: dict) -> float:
    """The size of a thing of the list in metres: its number, or what its words say. 0 when nothing says it."""
    maan = x.get("maan") or {}
    try:
        return float(maan["maan"])
    except (KeyError, TypeError, ValueError):
        said = metre(maan.get("maan")) or metre(maan.get("ikai")) or metre(x.get("naam"))
        return said[0] if said else 0.0


def naam_ki_jagah(rows: list, wide: float, most: int = len(LEVEL)) -> list:
    """[(how high over the line, how far to the side)] of the names of things that stand at the places ``rows`` [(where on the line, half the width of its words)]: no name on another, and no name across the pole of a higher one. The lower ones are liked, and those over their own pole."""
    ways = [(h, s) for h in LEVEL[:most] for s in (0, -1, 1)]
    at = [(LEVEL[0], 0)] * len(rows)

    def cost(i: int, way: tuple) -> float:
        (x, half), (h, s) = rows[i], way
        mid = x + s * half
        out = LEVEL.index(h) * 0.3 + abs(s) * 0.4 + 30 * (mid - half < -3 or mid + half > wide + 3)
        for j, ((u, hu), (k, t)) in enumerate(zip(rows, at)):
            if j != i:
                m = u + t * hu
                out += 10 * (h == k and abs(m - mid) < half + hu + 1)
                out += 6 * (k > h and abs(u - mid) < half + 0.6) + 6 * (h > k and abs(x - m) < hu + 0.6)
        return out

    def both(i: int, j: int, a: tuple, b: tuple) -> float:
        was, at[j] = at[j], b
        out = cost(i, a)
        was_i, at[i] = at[i], a
        out += cost(j, b)
        at[i], at[j] = was_i, was
        return out

    kram = sorted(range(len(rows)), key=lambda i: rows[i][0])
    for _ in range(8):                                                      # each in turn where it stands best beside the others, until none moves
        before = list(at)
        for i in kram:
            at[i] = min(ways, key=lambda way: cost(i, way))
        for i, j in zip(kram, kram[1:]):                                    # two that stand close make room for each other together
            if max(cost(i, at[i]), cost(j, at[j])) >= 6:
                at[i], at[j] = min(((a, b) for a in ways for b in ways), key=lambda q: both(i, j, *q))
        if at == before:
            break
    return [(h, round(s * half, 2)) for (_, half), (h, s) in zip(rows, at)]


def taiyaar(things: list) -> list:
    """The list of a world that has a line of sizes, ready to be drawn: every thing that has a size stands on the line, the line reaches over them all, and no name lies on another. A world without such a line comes back as it was."""
    line = next((x for x in things if isinstance(x, dict) and x.get("card") == SEEDHI), None)
    if line is None:
        return things
    out, sizes = [], []
    for x in things:
        if isinstance(x, dict) and x.get("card") == QAD:
            maan = {k: v for k, v in (x.get("maan") or {}).items() if k != "ikai"}
            big = qad(x)
            said = next((m for k in ("maan", "ikai") if isinstance(maan.get(k), str) and (m := NAAP.search(maan[k])) and m.group(2)), None) if not maan.get("likha") else None
            if said:                                                        # "10–20 µm": it stands in the middle and is written as the book says it
                maan["likha"] = f"{said.group(1)}–{said.group(2)} {said.group(3)}"
            other = maan.get("guna_se")
            if isinstance(other, str):                                      # "Nucleus": how many times as large as that thing is
                twin = next((y for y in things if isinstance(y, dict) and y.get("card") == QAD and y is not x and other.strip().lower() in (str(y["naam"]).lower(), str((y.get("maan") or {}).get("naam") or "").lower())), None)
                maan["guna_se"] = qad(twin) if twin else (metre(other) or [0])[0]
            if maan.get("guna_se"):
                maan.setdefault("bana", 0)                                  # the arc grows on the word that says how many times (``bole``)
            x = {**x, "par": line["naam"], "maan": {**maan, **({"maan": big} if big else {})}}
            sizes += [v for v in (big, float(maan.get("guna_se") or 0)) if v > 0]
        out.append(x)
    if not sizes:
        return out
    lo, hi = math.floor(math.log10(min(sizes)) - 0.35), math.ceil(math.log10(max(sizes)) + 0.35)
    maan = {**(line.get("maan") or {}), "se": max(-12, min(lo, hi - 2)), "tak": min(9, hi)}
    wide = float(maan.get("chaudai") or vastu.defaults(vastu.cards()[SEEDHI])["chaudai"])
    per = wide / (maan["tak"] - maan["se"])
    arc = any(isinstance(x, dict) and x.get("card") == QAD and x["maan"].get("guna_se") for x in out)      # it needs the room under the line
    its = [x for x in out if isinstance(x, dict) and x.get("card") == QAD and (x["maan"].get("maan") or 0) > 0]
    for x, (high, side) in zip(its, naam_ki_jagah([((math.log10(float(x["maan"]["maan"])) - maan["se"]) * per,
                                                     max(vastu.lambai(str(x["maan"].get("naam") or "")) * 2.3, vastu.lambai(str(x["maan"].get("likha") or "100 µm")) * 2.0) / 2) for x in its], wide, 3 if arc else 4)):
        x["maan"].update({"lamba": high, **({"hat_naam": side} if side else {})})
    high = max((float(x["maan"]["lamba"]) for x in its), default=LEVEL[0]) + 6.6
    low = 20.5 if arc else 9.5
    y = (high + max(1.5, (vastu.HIGH * 0.84 - high - low) / 2)) / vastu.HIGH * 100      # in the middle of the picture over the subtitles
    return [{**x, "maan": maan, "y": round(y, 1)} if x is line else x for x in out]


def guna(moment: dict) -> bool:
    """Whether a moment of the form says how many times as large one thing is as another."""
    return bool(GUNA.search(" ".join(str(moment.get(k) or "") for k in ("shabd", "dikhe", "tak"))))


def kitna_guna(maan: dict) -> list:
    """[how many times as large one is as the other] of a thing whose arc stands there; [] when it has none."""
    a, b = float(maan.get("maan") or 0), float(maan.get("guna_se") or 0)
    return [max(a, b) / min(a, b)] if a > 0 and b > 0 and float(maan.get("bana") or 0) > 0 else []


def bole(things: list, pal: list) -> None:
    """A thing that is measured against another, and no moment of the form says so: the arc is there from the first. In place."""
    for x in things:
        if isinstance(x, dict) and x.get("card") == QAD and (x.get("maan") or {}).get("guna_se") and not any(p.get("cheez") == x.get("naam") and guna(p) for p in pal):
            x["maan"]["bana"] = 1
