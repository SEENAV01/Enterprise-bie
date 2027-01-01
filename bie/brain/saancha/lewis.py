"""Lewis: a molecule's electrons placed as the book places them, by rule and never by eye (1 January 2027, work 7 of docs/roadmap/MISSION.md).

NCERT's steps (Class 11 Chemistry, Chemical Bonding): add up the valence electrons (one more for each negative charge, one less for each positive); stand the atoms; one pair in every bond; the rest as lone pairs till every outer
atom has its octet, then on the one in the middle; where it is short, an outer atom's pair becomes a second or a third bond. Every way of doing the last is one canonical form; the formal charge of an atom is its valence
electrons less those that stand on it less half of those in its bonds. All of it is counted here, and ``jaanch`` counts it again from the picture: the electrons drawn are the electrons there are.

``ek`` takes a formula with one atom in the middle ("NO2-", "CO3^2-", "NH3") or a skeleton (``atom``, ``jude``) for any other (C₂H₄, HNO₃). ``phaila``: an atom of the third period and below may take more than eight so that fewer
charges stand (H₂SO₄ as the book draws it). Be, B and Al take no double bond to fill their octet: BF₃ is short of it, and that is the point of it. ``aakaar`` gives the shape by the pairs round the middle atom (VSEPR).

A picture of electron pairs is bookkeeping: no dot says where an electron is, and the canonical forms of one molecule are drawings of one thing, which never turns from one into the other."""
from __future__ import annotations

import itertools
import re

# valence electrons, the period, Pauling's electronegativity
TATVA = {"H": (1, 1, 2.20), "Li": (1, 2, .98), "Be": (2, 2, 1.57), "B": (3, 2, 2.04), "C": (4, 2, 2.55), "N": (5, 2, 3.04), "O": (6, 2, 3.44), "F": (7, 2, 3.98), "Na": (1, 3, .93), "Mg": (2, 3, 1.31), "Al": (3, 3, 1.61), "Si": (4, 3, 1.90),
         "P": (5, 3, 2.19), "S": (6, 3, 2.58), "Cl": (7, 3, 3.16), "Ge": (4, 4, 2.01), "As": (5, 4, 2.18), "Se": (6, 4, 2.55), "Br": (7, 4, 2.96), "Sn": (4, 5, 1.96), "I": (7, 5, 2.66), "Xe": (8, 5, 2.60)}
KAM_ME_KHUSH = ("Be", "B", "Al")               # short of an octet and they stay so
AAKAAR = {(2, 0): ("linear", 180.0), (3, 0): ("trigonal planar", 120.0), (2, 1): ("bent", 120.0), (4, 0): ("tetrahedral", 109.5), (3, 1): ("trigonal pyramidal", 109.5), (2, 2): ("bent", 109.5), (5, 0): ("trigonal bipyramidal", 90.0),
          (4, 1): ("see-saw", 90.0), (3, 2): ("T-shaped", 90.0), (2, 3): ("linear", 180.0), (6, 0): ("octahedral", 90.0), (5, 1): ("square pyramidal", 90.0), (4, 2): ("square planar", 90.0)}
NAAPA = {"CH4": 109.5, "NH3": 107.0, "H2O": 104.5, "BF3": 120.0, "SO2": 119.5, "O3": 117.0, "BeCl2": 180.0, "CO2": 180.0}      # measured, as the book gives them


class Galat(ValueError):
    """It cannot be built so, and why."""


def padho(sutra: str) -> tuple:
    """("NO2-", "CO3^2-", "NH₄⁺") -> ([atoms, the middle one first], the bonds, the charge)."""
    text = str(sutra or "").translate(str.maketrans("₀₁₂₃₄₅₆₇₈₉⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻−", "01234567890123456789+--"))
    raw = str(sutra or "")
    m = re.fullmatch(r"((?:[A-Z][a-z]?\d*)+)(?:\^?(\d?)([+-]))?", text)
    if not m:
        raise Galat(f"{sutra!r}: a formula like NO2-, CO3^2- or NH3")
    body, many, sign = m.groups()
    if sign and not many and re.search(r"\d\d[+-]$", text) and "^" not in text and re.search(r"[⁰¹²³⁴⁵⁶⁷⁸⁹]", raw):      # "CO₃²⁻" has lost the height of its 2
        body, many = text[:-2], text[-2]
    charge = int(many or 1) * (1 if sign == "+" else -1) if sign else 0
    atoms = [(a, int(n or 1)) for a, n in re.findall(r"([A-Z][a-z]?)(\d*)", body)]
    unknown = [a for a, _ in atoms if a not in TATVA]
    if unknown:
        raise Galat(f"{', '.join(unknown)}: not among the elements that are built so here")
    flat = [a for a, n in atoms for _ in range(n)]
    if len(flat) == 1:
        return flat, [], charge
    heavy = [a for a in flat if a != "H"]
    if len(heavy) == 0 or len(flat) == 2:
        return flat, [(0, 1)], charge
    singles = [a for a, n in atoms if a != "H" and n == 1]
    middle = min(singles or heavy, key=lambda a: TATVA[a][2])      # the one of its kind that holds its electrons least
    if len([a for a in heavy if a != middle]) and len(heavy) > 1 and "H" in flat and len(heavy) > 2 or sum(n for a, n in atoms if a == middle) > 1 and len(set(heavy)) > 1:
        raise Galat(f"{sutra}: which atom stands by which? give atom and jude (the bonds)")
    if "H" in flat and len(heavy) == 2:
        raise Galat(f"{sutra}: which atom holds the hydrogen? give atom and jude (the bonds)")
    rest = list(flat)
    rest.remove(middle)
    return [middle, *rest], [(0, i) for i in range(1, len(flat))], charge


def _rakho(atoms: list, bonds: list, orders, kul: int, middle: int, phaila: bool) -> dict | None:
    """The electrons of one set of bonds: lone pairs to fill each octet, what is left on the middle atom; None when that cannot be."""
    share = [sum(o for (a, b), o in zip(bonds, orders) if i in (a, b)) for i in range(len(atoms))]
    akele = [0 if a == "H" else max(0, 8 - 2 * s) for a, s in zip(atoms, share)]
    if any(a == "H" and s != 1 for a, s in zip(atoms, share)) and len(atoms) > 1:
        return None
    akele[middle] = 0 if atoms[middle] == "H" else kul - 2 * sum(orders) - sum(n for i, n in enumerate(akele) if i != middle)
    if akele[middle] < 0:
        return None
    whole = akele[middle] + 2 * share[middle]
    if atoms[middle] != "H" and whole > 8 and TATVA[atoms[middle]][1] < 3:
        return None
    charge = [TATVA[a][0] - n - s for a, n, s in zip(atoms, akele, share)]
    return {"bandh": list(orders), "akele": akele, "charge": charge, "beech": whole}


def ek(sutra: str = "", atom: list | None = None, jude: list | None = None, charge: int = 0, phaila: bool = False, beech: int | None = None) -> dict:
    """The whole of it: {"atom", "jude", "charge", "kul", "ginti" (the sum in words), "ek_bandh" (after the single bonds), "bache" (electrons left then), "akele" (after the octets of the outer atoms), "roop": [the canonical forms], "beech"}."""
    if atom:
        atoms, bonds = [str(a) for a in atom], [tuple(sorted((int(a), int(b)))) for a, b in jude or []]
        unknown = [a for a in atoms if a not in TATVA]
        if unknown or any(not 0 <= i < len(atoms) for b in bonds for i in b) or len(set(bonds)) != len(bonds):
            raise Galat(f"{', '.join(unknown) or 'jude'}: atoms by their symbols, bonds by the atoms' numbers from 0, each once")
    else:
        atoms, bonds, charge = padho(sutra)
    kul = sum(TATVA[a][0] for a in atoms) - charge
    links = [sum(i in b for b in bonds) for i in range(len(atoms))]
    middle = beech if beech is not None else max(range(len(atoms)), key=lambda i: (atoms[i] != "H", links[i], -TATVA[atoms[i]][2]))
    most = [1 if "H" in (atoms[a], atoms[b]) or atoms[a] in KAM_ME_KHUSH or atoms[b] in KAM_ME_KHUSH else 3 for a, b in bonds]
    tries = [(o, got) for o in itertools.product(*(range(1, m + 1) for m in most)) if (got := _rakho(atoms, bonds, o, kul, middle, phaila))]
    if not tries:
        raise Galat(f"{sutra or '-'.join(atoms)}: {kul} valence electrons cannot be placed on this skeleton")
    full = lambda got: got["beech"] == (2 if atoms[middle] == "H" else 8)
    kami = lambda got: abs(8 - got["beech"]) if atoms[middle] != "H" else 0
    bura = lambda got: (sum(map(abs, got["charge"])), sum(c * TATVA[a][2] for a, c in zip(atoms, got["charge"])))      # fewer charges, and the minus on the atom that holds its electrons more
    if any(full(g) for _, g in tries) and not (phaila and TATVA[atoms[middle]][1] >= 3):
        tries = [(o, g) for o, g in tries if full(g)]
    elif not phaila or TATVA[atoms[middle]][1] < 3:
        least = min(kami(g) for _, g in tries)
        tries = [(o, g) for o, g in tries if kami(g) == least]
    best = min(tuple(round(v, 6) for v in bura(g)) for _, g in tries)
    roop = [g for _, g in tries if tuple(round(v, 6) for v in bura(g)) == best]
    single = [1] * len(bonds)
    outer = [0 if a == "H" or i == middle else 6 if sum(i in b for b in bonds) == 1 else max(0, 8 - 2 * links[i]) for i, a in enumerate(atoms)]
    left = kul - 2 * len(bonds)
    give, room = list(outer), left
    for i in range(len(atoms)):
        give[i] = min(give[i], max(0, room))
        room -= give[i]
    give[middle] += max(0, room)
    words = " + ".join(str(TATVA[a][0]) for a in atoms) + (f" {'+' if charge < 0 else '−'} {abs(charge)}" if charge else "")
    return {"atom": atoms, "jude": bonds, "charge": charge, "kul": kul, "ginti": words, "ek_bandh": single, "bache": left, "akele": give, "roop": roop, "beech": middle}


def jaanch(got: dict) -> list:
    """Every form counted again from what it draws: the electrons there are, two for a hydrogen, the molecule's own charge."""
    out = []
    for n, r in enumerate(got["roop"], 1):
        drawn = sum(r["akele"]) + 2 * sum(r["bandh"])
        if drawn != got["kul"]:
            out.append(f"form {n}: {drawn} electrons are drawn and there are {got['kul']}")
        if sum(r["charge"]) != got["charge"]:
            out.append(f"form {n}: the formal charges come to {sum(r['charge'])} and the molecule's charge is {got['charge']}")
        for i, a in enumerate(got["atom"]):
            share = sum(o for b, o in zip(got["jude"], r["bandh"]) if i in b)
            if a == "H" and (r["akele"][i] or share > 1):
                out.append(f"form {n}: a hydrogen with more than one pair")
            if TATVA[a][1] == 2 and r["akele"][i] + 2 * share > 8:
                out.append(f"form {n}: {a} has more than eight")
    return out


def aakaar(got: dict, sutra: str = "") -> dict:
    """The shape round the middle atom: {"jude": atoms joined to it, "akele": lone pairs on it, "naam", "kon": the angle (measured where the book gives it, else that of the even arrangement), "naapa": whether it is measured}."""
    r, i = got["roop"][0], got["beech"]
    n, m = sum(i in b for b in got["jude"]), (r["akele"][i] + 1) // 2
    if (n, m) not in AAKAAR:
        raise Galat(f"{n} atoms and {m} lone pairs round the middle one: no single angle tells this shape")
    naam, kon = AAKAAR[(n, m)]
    key = re.sub(r"[^A-Za-z0-9]", "", str(sutra).translate(str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")))
    return {"jude": n, "akele": m, "naam": naam, "kon": NAAPA.get(key, kon), "naapa": key in NAAPA}


def jagah(got: dict, door: float = 1.0) -> list:
    """Where each atom stands on a flat picture, the middle one at [0, 0], a bond's length ``door``: pairs round an atom keep off each other, so a lone pair takes a side too."""
    import math
    atoms, bonds, i0 = got["atom"], got["jude"], got["beech"]
    r = got["roop"][0]
    near = lambda i: [b if a == i else a for a, b in bonds if i in (a, b)]
    at, way = {i0: (0.0, 0.0)}, {}
    kids, m = near(i0), (r["akele"][i0] + 1) // 2
    first = {1: [0], 2: [180, 0] if m in (0, 3) else [215, 325], 3: [90, 210, 330] if m == 0 else [200, 270, 340] if m == 1 else [90, 0, 270], 4: [90, 180, 270, 0], 5: [90, 162, 234, 306, 18], 6: [90, 150, 210, 270, 330, 30]}[len(kids) or 1]
    line = [(k, d) for k, d in zip(kids, first)]
    while line:
        k, d = line.pop(0)
        parent = next(p for p in near(k) if p in at and k not in at)
        at[k] = (at[parent][0] + door * math.cos(math.radians(d)), at[parent][1] + door * math.sin(math.radians(d)))
        way[k] = d
        more = [q for q in near(k) if q not in at]
        share = [o for b, o in zip(bonds, r["bandh"]) if k in b]
        straight = max(share) == 3 or share.count(2) == 2
        turns = {1: [0] if straight else [60 if at[k][1] >= 0 else -60], 2: [60, -60], 3: [0, 90, -90]}[len(more)] if more else []
        line += [(q, d + t) for q, t in zip(more, turns)]
    if len(at) < len(atoms):
        raise Galat("jude: an atom stands by itself")
    out = [list(at[i]) for i in range(len(atoms))]
    if max(y for _, y in out) - min(y for _, y in out) > 1.05 * (max(x for x, _ in out) - min(x for x, _ in out)):      # a picture is wider than it is high: so lies the molecule
        out = [[y, -x] for x, y in out]
    return [[round(v, 4) + 0.0 for v in p] for p in out]


def khaali_taraf(got: dict, at: list, i: int, kitne: int) -> list:
    """On which sides of an atom its lone pairs stand (degrees, 0 right, 90 up): as far from its bonds and from each other as can be."""
    import math
    taken = [math.degrees(math.atan2(at[q][1] - at[i][1], at[q][0] - at[i][0])) % 360 for a, b in got["jude"] if i in (a, b) for q in ([b] if a == i else [a])]
    out = []
    gap = lambda a, b: min((a - b) % 360, (b - a) % 360)
    for _ in range(kitne):
        best = max(range(0, 360, 15), key=lambda d: (round(min([gap(d, t) for t in [*taken, *out]] or [360]), 3), d == 90, d in (0, 180, 270)))
        out.append(best)
    if kitne > 1 and len(taken) == 1:                   # one bond: its pairs stand at even steps round the other sides
        out = [(taken[0] + 180 + s) % 360 for s in ({2: (-60, 60), 3: (-90, 0, 90), 4: (-110, -37, 37, 110)}[kitne])]
    return out
