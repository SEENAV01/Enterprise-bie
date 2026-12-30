"""The atoms counted in the things of a chain's world (30 December 2026): "teen RuBP, har ek mein paanch carbon: kul pandrah".

Why. BIE's writer teaches a cycle by its atoms (11.7.2-k6: 15, 18, 18, and 15 again: that is why just five of six trioses go back), and the world showed the molecules themselves, atom by atom, and could
not count one of them: in seven of fourteen lines "Carbon moti is nothing of this world". Everything needed was there: what a name pins down (``hisaab``, the same ledger that weighs each part's turn), and
the diary, which knows what lies where and who holds what.

``tatva``: the element a name means ("Carbon moti"), or None. ``ek_mein``: how many atoms of it one thing of the slip has. ``kahan``: every stretch of time in which some place, some part's hands, or all that
there is of the things spoken of, holds just so many. ``barabar``: the sentence that says why so many of one thing make so many of another. No AI is asked; no subject is known here but by its formulas."""
from __future__ import annotations

import math
import re

from . import hisaab
from .bole_ginti import NOT_NUMBER, WORDS
from .saancha import ghatna

NAAM = {"C": "carbon", "H": "hydrogen", "O": "oxygen", "N": "nitrogen", "P": "phosphorus", "S": "sulphur"}
SE = {**{v: k for k, v in NAAM.items()}, "sulfur": "S"}
AUR = {"moti", "atom", "atoms", "parmanu", "kan", "ke", "ki", "ka", "ginti", "wale", "wala"}      # what may stand beside an element's name and name nothing else
GAADI = set(hisaab.NAMED)                       # carriers (ATP, NADPH): their own carbons are not what a line about carbon speaks of


def tatva(name: str | None) -> str | None:
    """"Carbon moti", "carbon ke atom": C. "Carbon dioxide" is a thing of its own."""
    words = re.findall(r"[a-z]+", str(name or "").lower())
    got = {SE[w] for w in words if w in SE}
    return got.pop() if len(got) == 1 and all(w in SE or w in AUR for w in words) else None


def ek_mein(p: dict, thing: str, el: str) -> int:
    """Atoms of an element in one such thing, by its formula or its name; 0 when neither says it."""
    for name in (thing, (p["cheez"].get(thing) or {}).get("naam")):
        try:
            t = hisaab.species(str(name)) if name else None
        except (hisaab.NotAFormula, ValueError):
            t = None
        if t and (t.knows is None or el in t.knows):
            return int(t.counts.get(el, 0))
    return 0


def kitna(text: str | None) -> int | None:
    """The number a note of the form ends on ("15 moti", "3 = 3"), or that its words say ("kul pandrah")."""
    got = re.findall(r"\d+", str(text or ""))
    if got:
        return int(got[-1])
    said = [WORDS[w] for w in re.findall(r"[a-z]+", str(text or "").lower()) if w in WORDS and w not in NOT_NUMBER]
    return said[-1] if said else None


def har_ek(p: dict, el: str, kin: set) -> dict:
    """{thing: atoms of it in one} for the things spoken of, or for all but the carriers when none is."""
    return {t: n for t in p["cheez"] if (t in kin or not kin and str(t).translate(hisaab.SUB).translate(hisaab.SUPER) not in GAADI) and (n := ek_mein(p, t, el))}


def _rakhe(ek: dict, run, stops: dict) -> dict:
    """{who or where ("@place", "f2", "*G3P" for all there is of it): [(from, till, atoms, a thing's number)]} for the things that are counted (``har_ek``)."""
    out: dict = {}
    gaya = {n: min([at for _, _, at in e["bana"]] or [e["t1"]]) for e in run.kaam if e["k"] == "kaam" for n in {r[0] for r in e["liya"]} - {r[0] for r in e["bana"]}}      # what has become something else is held no more
    for n, rows in stops.items():
        many = ek.get(run.nag[n], 0)
        for where, a, b in rows if many else ():
            for w in (where, f"*{run.nag[n]}"):                     # all there is of one kind: two kinds are only added up where they lie or are held together
                if (till := min(b, run.T, gaya.get(n, b) if where[0] == "f" else b)) > max(0.0, a):
                    out.setdefault(w, []).append((max(0.0, a), till, many, n))
    return out


def kahan(ek: dict, run, stops: dict, kul: int) -> list:
    """[(from, till)] in which one of them holds just so many atoms of it."""
    out = []
    for rows in _rakhe(ek, run, stops).values():
        steps, now, since = sorted([(a, 1, m) for a, _, m, _ in rows] + [(b, 0, -m) for _, b, m, _ in rows if b < math.inf]), 0, None
        for t, _, m in steps:
            if since is not None and now == kul and t - since > 0.3:
                out.append((since, t))
            now, since = now + m, t if t != since else since
    return sorted(set(out))


def pal(ek: dict, run, stops: dict, kul: int, t: float) -> dict:
    """What is counted at a moment: {"nag": the things' numbers, "gine": [[how many things, atoms in each]], "kahan": where}."""
    best = None
    for where, rows in _rakhe(ek, run, stops).items():
        here = sorted({(m, n) for a, b, m, n in rows if a - 0.02 <= t <= b + 0.02})
        if not here or sum(m for m, _ in here) != kul:
            continue
        if best is None or (where[0] == "*") < (best[0][0] == "*"):
            best = (where, here)
    if best is None:
        return {}
    each = sorted({m for m, _ in best[1]}, reverse=True)
    return {"nag": [n for _, n in best[1]], "gine": [[sum(m == e for m, _ in best[1]), e] for e in each], "kahan": best[0][:1] if best[0][0] == "*" else best[0]}


def barabar(p: dict, a: str, n: int, b: str, k: int, bol=lambda t, n: t) -> str:
    """"5 triose mein 5 × 3 = 15 carbon hain, aur 3 RuBP mein bhi 3 × 5 = 15.", when the ledger bears it out for some element; else ""."""
    for el in ("C", "N"):
        x, y = ek_mein(p, a, el), ek_mein(p, b, el)
        if x and y and n * x == k * y:
            return f"{n} {bol(a, n)} mein {n} × {x} = {n * x} {NAAM[el]} hain, aur {k} {bol(b, k)} mein bhi {k} × {y} = {k * y}."
    return ""
