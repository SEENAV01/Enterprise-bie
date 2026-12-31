"""Molecules that meet, join and break, seen close, for as long as the voice speaks of them (31 December 2026).

Why. "RuBP aur CO₂ ka judna", "woh molecule turant teen-teen carbon ke do hisson mein toot jaata hai", "glucose aur fructose milkar sucrose": in heading after heading two molecules become one or one becomes two, and what the learner saw was
one drawing fading into another. Which atom goes where, which bond opens, where the water goes in: none of it was ever seen, and it is the whole of what is said. ``anu_manch`` keeps one molecule on the stage; here is the stage for more.

The parts are found in the whole from their structures (``tukde``): an atom of a part is an atom of the whole, no skeleton is rebuilt, and the books must balance: what is not in the whole is water, one for each bond that opens, or the step
is not one step and nothing is drawn of it (glucose into two pyruvic acids is ten). The whole is laid out once; a part is drawn from its own place in the whole, so that nothing but the one bond changes when they join or break.

No subject is known here, no AI is asked."""
from __future__ import annotations

import functools
import re
from collections import Counter

from .anu_manch import ENZYME_KA, SHABD, Naam, _card, bikhro, pal_ke
from .sawaal import _plain

SCHEMA = "bie.jod-tod/1"
BADA = 45                                       # more heavy atoms than this in the whole: a bead of it is too small to be followed
HISSE = 4                                       # so many parts at the most
NAYA = 5                                        # so many heavy atoms at the most, and a third of the whole, has the one that comes to a larger one: it is marked, and followed through all that becomes of it


def _heavy(mol) -> list:
    return [a.GetIdx() for a in mol.GetAtoms() if a.GetSymbol() != "H"]


def _ginti(mol) -> Counter:
    out = Counter(a.GetSymbol() for a in mol.GetAtoms())
    out["H"] += sum(a.GetTotalNumHs() for a in mol.GetAtoms())
    return out


def paani(poora: str, hisse: list) -> int | None:
    """How many waters go in when the whole breaks into these parts (0: none); None when the books do not balance: then it is not one step."""
    from .molecule_badlaav import _mol
    whole, parts = _ginti(_mol(poora)), sum((_ginti(_mol(h)) for h in hisse), Counter())
    more = {e: parts[e] - whole[e] for e in {*whole, *parts} if parts[e] != whole[e]}
    charge = sum(a.GetFormalCharge() for h in hisse for a in _mol(h).GetAtoms()) - sum(a.GetFormalCharge() for a in _mol(poora).GetAtoms())      # an acid written with its hydrogen or without it is the same acid
    k = more.pop("O", 0)
    return k if 0 <= k < len(hisse) + 1 and more.pop("H", 0) == 2 * k + charge and not more else None


def _jagahen(whole, part, used: frozenset) -> list:
    """The ways in which the part may lie in what is left of the whole: [{an atom of the part: the atom of the whole}], the largest connected piece of it that is there."""
    from rdkit import Chem
    from rdkit.Chem import rdFMCS
    left = Chem.RWMol(whole)
    for a in left.GetAtoms():
        a.SetIntProp("asli", a.GetIdx())
    left.BeginBatchEdit()
    for i in used:
        left.RemoveAtom(i)
    left.CommitBatchEdit()
    left = left.GetMol()
    if not left.GetNumAtoms():
        return []
    if part.GetNumAtoms() == 1:
        return [{0: a.GetIntProp("asli")} for a in left.GetAtoms() if a.GetSymbol() == part.GetAtomWithIdx(0).GetSymbol()]
    found = rdFMCS.FindMCS([left, part], atomCompare=rdFMCS.AtomCompare.CompareElements, bondCompare=rdFMCS.BondCompare.CompareAny, timeout=4)
    if found.numAtoms < 1:
        return []
    patt = Chem.MolFromSmarts(found.smartsString)
    out, seen = [], set()
    for m in left.GetSubstructMatches(patt, uniquify=False, maxMatches=400):
        for p in part.GetSubstructMatches(patt, uniquify=True, maxMatches=6):
            one = {i: left.GetAtomWithIdx(j).GetIntProp("asli") for i, j in zip(p, m)}
            if (key := frozenset(one.items())) not in seen:
                seen.add(key)
                out.append(one)
    return out


def _badla(whole, part, at: dict) -> int:
    """How much of the part is other than it is in the whole: a bond of another order, a carbon with more or fewer hydrogens; a bond of the part that is not there in the whole counts for ten."""
    n = sum(abs(part.GetAtomWithIdx(i).GetTotalNumHs() - whole.GetAtomWithIdx(j).GetTotalNumHs()) for i, j in at.items() if part.GetAtomWithIdx(i).GetSymbol() == "C")
    for b in part.GetBonds():
        i, j = b.GetBeginAtomIdx(), b.GetEndAtomIdx()
        if i in at and j in at:
            q = whole.GetBondBetweenAtoms(at[i], at[j])
            n += 10 if q is None else int(q.GetBondTypeAsDouble() != b.GetBondTypeAsDouble())
    return n


def _asaan(part, a: int) -> bool:
    """Is this oxygen, which is not in the whole, on an atom that water comes to: a phosphorus, the carbon of a C=O? (An acid gives its OH when it joins an alcohol or an amine, and the alcohol keeps its oxygen.)"""
    maa = next(iter(part.GetAtomWithIdx(a).GetNeighbors()), None)
    return maa is not None and (maa.GetSymbol() == "P" or any(b.GetBondTypeAsDouble() == 2 and b.GetOtherAtom(maa).GetSymbol() == "O" for b in maa.GetBonds()))


@functools.lru_cache(maxsize=256)
def _tukde(poora: str, hisse: tuple) -> tuple | None:
    from .molecule_badlaav import _mol
    k = paani(poora, list(hisse))
    whole, parts = _mol(poora), [_mol(h) for h in hisse]
    if k is None or whole.GetNumHeavyAtoms() > BADA or not 2 <= len(hisse) <= HISSE:
        return None
    order = sorted(range(len(parts)), key=lambda i: -parts[i].GetNumHeavyAtoms())
    best: list = [None, None]

    def aage(n: int, used: frozenset, got: dict, cost: int) -> None:
        if best[0] is not None and cost >= best[0]:
            return
        if n == len(order):
            if len(used) == whole.GetNumHeavyAtoms():
                best[0], best[1] = cost, dict(got)
            return
        part = parts[order[n]]
        ways = _jagahen(whole, part, used)
        if k:                                                            # an oxygen that joins two parts belongs to one of them: it may be this one's or the other's
            pul = lambda at: [i for i, j in at.items() if part.GetAtomWithIdx(i).GetSymbol() == "O" and part.GetAtomWithIdx(i).GetDegree() == 1 and whole.GetAtomWithIdx(j).GetDegree() == 2]
            ways = [*ways, *[{q: v for q, v in at.items() if q != i} for at in ways for i in pul(at) if len(at) > 1]]
        rows = [(c, len(at), at) for at in ways if (c := _badla(whole, part, at)) < 10 and part.GetNumHeavyAtoms() - len(at) <= k]
        for c, _, at in sorted(rows, key=lambda r: (-r[1], r[0]))[:16]:
            aage(n + 1, used | set(at.values()), {**got, order[n]: at}, cost + c + sum(3 if _asaan(part, a) else 4 for a in _heavy(part) if a not in at))

    aage(0, frozenset(), {}, 0)
    if best[1] is None:
        return None
    new = [parts[i].GetAtomWithIdx(a) for i, at in best[1].items() for a in _heavy(parts[i]) if a not in at]
    if [a.GetSymbol() for a in new] != ["O"] * k or any(a.GetDegree() != 1 for a in new):       # what is not in the whole is the waters' oxygen, each at an end
        return None
    return tuple(tuple(sorted(best[1][i].items())) for i in range(len(parts))), best[0]


def tukde(poora: str, hisse: list) -> list | None:
    """The parts in the whole: [{an atom of the part: the atom of the whole}] (heavy atoms, RDKit's numbers), one for each part; None when they are not its parts in one step. An atom of a part that is not named is a water's oxygen."""
    got = _tukde(str(poora), tuple(str(h) for h in hisse))
    return None if got is None else [dict(g) for g in got[0]]


# ---- the drawings: the whole laid out once, its parts drawn from their own places in it ----------------------------------
DOORI = 2.2                                     # so far apart, in bonds, that two parts are seen as two


def _mean(rows: list) -> tuple:
    return sum(p[0] for p in rows) / len(rows), sum(p[1] for p in rows) / len(rows)


@functools.lru_cache(maxsize=128)
def _ek(poora: str, p: str) -> dict:
    """The whole as a drawing about (0, 0); its atoms are named p.0, p.1 ... in RDKit's own order, hydrogens left out."""
    from .anu_manch import bithao
    from .molecule_badlaav import _mol
    mol, laid = _mol(poora), bithao([poora])[0]
    at = {i: laid["at"][f"m{i}"] for i in range(mol.GetNumAtoms())}
    xs, ys = [v[1] for v in at.values()], [v[2] for v in at.values()]
    x0, y0 = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    return {"at": {f"{p}.{i}": [v[0], round(v[1] - x0, 3), round(v[2] - y0, 3)] for i, v in at.items()}, **_hissa(mol, lambda i: f"{p}.{i}")}


def _hissa(mol, naam) -> dict:
    """Of one molecule, with its atoms' names: its bonds, its groups and its carbons in the book's order."""
    from .anu_manch import _carbon_kram, _samooh
    return {"bandh": [[naam(b.GetBeginAtomIdx()), naam(b.GetEndAtomIdx()), 2 if b.GetBondTypeAsDouble() >= 1.9 else 1] for b in mol.GetBonds()],
            "samooh": {k: [[naam(i) for i in g if mol.GetAtomWithIdx(i).GetSymbol() != "H"] for g in v] for k, v in _samooh(mol).items()}, "C": [naam(i) for i in _carbon_kram(mol)]}


def _apna(mol, sthan: dict, names: dict) -> dict:
    """A small molecule in its own shape, turned and set so that it lies as near as it can to the places (``sthan``) of its atoms."""
    import math

    from rdkit.Chem import rdDepictor
    rdDepictor.Compute2DCoords(mol)
    own = {i: tuple(v / 1.5 for v in mol.GetConformer().GetPositions()[i][:2]) for i in sthan}
    a, b = _mean(list(own.values())), _mean(list(sthan.values()))
    best = None
    for flip in (1, -1):
        rows = [((x - a[0]) * flip, y - a[1], sthan[i][0] - b[0], sthan[i][1] - b[1]) for i, (x, y) in own.items()]
        t = math.atan2(sum(x * v - y * u for x, y, u, v in rows), sum(x * u + y * v for x, y, u, v in rows))
        laid = {i: (x * math.cos(t) - y * math.sin(t) + b[0], x * math.sin(t) + y * math.cos(t) + b[1]) for i, (x, y, _, _) in zip(own, rows)}
        off = sum((laid[i][0] - sthan[i][0]) ** 2 + (laid[i][1] - sthan[i][1]) ** 2 for i in own)
        if best is None or off < best[0]:
            best = (off, laid)
    return {names[i]: [mol.GetAtomWithIdx(i).GetSymbol(), *xy] for i, xy in best[1].items()}


def alag(poora: str, hisse: list, p: str, q: str) -> dict:
    """The parts drawn apart, each from its own place in the whole: {"at", "anu": [{"ids", "bandh", "samooh", "C", "dwar": the way it comes and goes}], "paani": [the oxygens that water brings], "doosra": {such an oxygen: the atom at the other end of the
    bond that opened, to which the water's other hydrogen goes}}. ``q`` names the atoms that are not the whole's."""
    from .molecule_badlaav import _mol
    ek, maps, W = _ek(poora, p), tukde(poora, hisse), _mol(poora)
    parts = [_mol(h) for h in hisse]
    names = [{i: f"{p}.{at[i]}" if i in at else f"{q}{n}n{i}" for i in range(m.GetNumAtoms())} for n, (m, at) in enumerate(zip(parts, maps))]
    kiska = {j: n for n, at in enumerate(maps) for j in at.values()}
    place, paani_, doosra = {f"{p}.{j}": ek["at"][f"{p}.{j}"][:] for j in kiska}, [], {}
    for n, (m, at) in enumerate(zip(parts, maps)):
        for i in range(m.GetNumAtoms()):
            if i not in at:                                              # the water's oxygen sits where the other part hung
                maa = at[next(x.GetIdx() for x in m.GetAtomWithIdx(i).GetNeighbors())]
                door = next((x.GetIdx() for x in W.GetAtomWithIdx(maa).GetNeighbors() if kiska[x.GetIdx()] != n), None)
                a, b = ek["at"][f"{p}.{maa}"], ek["at"][f"{p}.{door}"] if door is not None else ["", 0, 9]
                L = max(1e-6, ((b[1] - a[1]) ** 2 + (b[2] - a[2]) ** 2) ** .5)
                place[names[n][i]] = ["O", a[1] + (b[1] - a[1]) / L, a[2] + (b[2] - a[2]) / L]
                paani_.append(names[n][i])
                if door is not None:
                    doosra[names[n][i]] = f"{p}.{door}"
    for m, at, nm in zip(parts, maps, names):                             # a small one has its own shape when it is free: CO₂ is straight, and bends only as it joins
        if 2 <= m.GetNumAtoms() <= 3 and len(at) == m.GetNumAtoms():
            place.update(_apna(m, {i: place[k][1:] for i, k in nm.items()}, nm))
    beech = [_mean([place[k][1:] for k in nm.values()]) for nm in names]
    sab, size = _mean([v[1:] for v in place.values()]), [len(nm) for nm in names]
    raah = []
    for n, c in enumerate(beech):
        to = beech[1 - n] if len(parts) == 2 else sab
        d = (c[0] - to[0], c[1] - to[1])
        L = (d[0] ** 2 + d[1] ** 2) ** .5
        raah.append((d[0] / L, d[1] / L) if L > .3 else (0.0, 0.0))
    kitna = [1 - s / sum(size) for s in size]
    khisak, gap = [(0.0, 0.0)] * len(parts), 0.0
    while gap < 14:
        gap += .25
        khisak = [(r[0] * k * gap * 2, r[1] * k * gap * 2) for r, k in zip(raah, kitna)]
        moved = [[(place[k][1] + s[0], place[k][2] + s[1]) for k in nm.values()] for nm, s in zip(names, khisak)]
        if all((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 >= DOORI ** 2 for i, x in enumerate(moved) for y in moved[i + 1:] for a in x for b in y):
            break
    if len(parts) > 2:                                                   # more than two stand in a row, in the order in which they hung together, each clear of the next
        row, x = sorted(range(len(parts)), key=lambda n: beech[n][0]), 0.0
        khisak = [(0.0, 0.0)] * len(parts)
        for n in row:
            xs = [place[k][1] for k in names[n].values()]
            khisak[n] = (x - min(xs), .6 * (sab[1] - beech[n][1]))
            x += max(xs) - min(xs) + DOORI * .8
        mid = (x - DOORI * .8) / 2 - sab[0]
        khisak = [(a - mid, b) for a, b in khisak]
    at = {k: [place[k][0], round(place[k][1] + s[0], 3), round(place[k][2] + s[1], 3)] for nm, s in zip(names, khisak) for k in nm.values()}
    anu = [{"ids": list(nm.values()), **_hissa(m, nm.get), "dwar": [round(r[0], 3), round(r[1], 3)] if r != (0.0, 0.0) else [0, -1]} for m, nm, r in zip(parts, names, raah)]
    return {"at": at, "anu": anu, "paani": paani_, "doosra": doosra}


# ---- what the lines tell of them -----------------------------------------------------------------------------------------
JUDE = re.compile(r"\b(?:jud\w*|jod\w*|mil(?:kar|ne|te|ta|ti|kar)|milan|baa?ndh\w*)\b")
TOOTE = re.compile(r"\b(?:toot\w*|tod\w*|tut\w*|alag|bant\w* jaa\w*)\b")
ABHI = re.compile(r"\bnahi\b|\bke liye\b|\btaiyaar\b|\btayyar\b|\bpehle se\b|\bbina\b")      # it is spoken of, and does not happen: "tootne ke liye taiyaar"
CHOOK = re.compile(r"\bchook\w*|\bbhatk\w*|\bbina enzyme\b|\benzyme ke bina\b|\bnahi (?:jud|mil)\w*")
KRIYA = re.compile(r"\breactions?\b|\babhikriya\w*\b")
ENZYME = re.compile(r"\benzymes?\b|\bcatalys\w*|\bcatalyz\w*")
SE_AAYA = re.compile(r"\bse\s+(?:hi\s+)?(?:aa(?:t|y|n|i|kar|e)\w*|ban\w*|mil\w*)")      # "naye CO₂ se aata hai", "RuBP ke apne carbon se banta hai": where a group of it is from
URJA = re.compile(r"\b(?:energy|urja|chingari|shakti)\b")     # what goes into a bond when it is made
KHUD = re.compile(r"\bkhud (?:kabhi |bilkul |to )?nahi (?:badal|kharch|ghis)\w*|\bwaisa ka waisa\b|\bbaar baar\b|\bphir se (?:taiyaar|tayyar)\b")      # what is said of an enzyme that has done its work: it does it once more
ASE = re.compile(r"(?<!\w)-?ase\b")                             # the end of an enzyme's name, spoken of by itself
DOHRA = re.compile(r"\b[a-z]{4,}ase-[a-z]{4,}ase\b")          # a name of two works: "carboxylase-oxygenase"
GINE = {"ek": 1, "do": 2, "teen": 3, "chaar": 4, "paanch": 5, "chhe": 6, "saat": 7, "aath": 8}
CARBON = re.compile(rf"\b({'|'.join(GINE)})(?:[- ](?:{'|'.join(GINE)}))? carbon\b")
JEB = re.compile(r"(?i)^(.+?) ki (?:jeb|pocket|active site)\b")
PAANI = re.compile(r"\b(?:paani|water|jal)\b|\bh[₂2]o\b")
PAAS = re.compile(r"(?i)\bmolecules?\b|\bpaas se\b|\bzanjeer\b")
MOTI = re.compile(r"(?i)\bmoti\b|\bcarbon\b|\batoms?\b")
KAM = .7                                        # of a world's lines so many must have something to show


def khula(world: dict) -> bool:
    """Does this world of the form look at molecules from close by: an enzyme's pocket, or a place that is called a molecule?"""
    names = [str((world or {}).get("naam")), *map(str, (world or {}).get("jagahen") or [])]
    return str((world or {}).get("scale")) in ("anu", "molecule") and (any(JEB.search(x) for x in names) or bool(PAAS.search(names[0])) or any(re.search(r"(?i)\bmolecule\b", x) for x in names[1:]))


def kadam(lines: list, naam: Naam) -> list:
    """The steps that a film's form tells of, in which one molecule breaks into its parts or they become one: [{"poora": key, "hisse": [keys], "kya": ["jod" (they become one), "tod" (it breaks)]}]. A step whose books do not balance, or whose parts are not in the whole, is no step."""
    out = []
    for r in lines or []:
        h = r.get("hisaab") or {}
        sides = []
        for side in ("pehle", "baad"):
            row: list = []
            for k, n in (h.get(side) or {}).items():
                key = next((q for q in naam.smiles if naam.naam[q] == str(k) or _plain(q) == _plain(k)), None)
                if key is None or not str(n).isdigit() or not 0 < int(n) <= HISSE:
                    row = []
                    break
                row += [key] * int(n)
            sides.append(row)
        for one, more in (sides, sides[::-1]):
            if len(one) != 1 or not 2 <= len(more) <= HISSE:
                continue
            step, way = {"poora": one[0], "hisse": sorted(more)}, "tod" if one is sides[0] else "jod"
            old = next((q for q in out if q["poora"] == step["poora"] and q["hisse"] == step["hisse"]), None)
            if old:
                old["kya"] = sorted({*old["kya"], way})
            elif tukde(naam.smiles[one[0]], [naam.smiles[k] for k in step["hisse"]]):
                out.append({**step, "kya": [way]})
    return out


def enzyme(world: dict, kosh: list, naam: Naam) -> dict | None:
    """The body in whose pocket it all happens, when the world has one: {"naam", "rang"}: a place "X ki jeb", X being a thing with no structure of its own."""
    for place in (world or {}).get("jagahen") or []:
        m = JEB.search(str(place).strip())
        if m and m.group(1) not in naam.smiles:
            v = next((v for v in kosh or [] if _plain(v.get("naam")) == _plain(m.group(1))), {})
            return {"naam": str(v.get("naam") or m.group(1)), "rang": str(v.get("rang") or "")}
    return None


class Kahani:
    """The lines of a world told as molecules that meet, join and break. ``scenes``: what may stand on the stage, each once; ``rows``: for each line what stands at its beginning, what happens on which word, and what is lit."""

    def __init__(self, rows: list, naam: Naam, steps: list, enz: dict | None):
        self.naam, self.steps, self.enz, self.rows = naam, steps, enz, []
        self.scenes, self.keys, self.abhi, self.pichhla = [], {}, None, None
        for r in rows:
            self.rows.append(self.line(r))

    # -- what may stand there
    def _p(self, w: str) -> str:
        return f"a{sorted({s['poora'] for s in self.steps}).index(w)}"

    def scene(self, key: tuple) -> int:
        if key in self.keys:
            return self.keys[key]
        sm = self.naam.smiles
        if key[0] == "ek":
            d = dict(_ek(sm[key[1]], self._p(key[1])))
            if (j := next((i for i, s in enumerate(self.steps) if s["poora"] == key[1] and "jod" in s["kya"]), None)) is not None:      # its carbons are counted as they came: the larger one's own numbers first, the new one after them
                d["C"] = [k for a in sorted(self.scenes[self.scene(("alag", j))]["anu"], key=lambda a: -len(a["ids"])) for k in a["C"]]
            got = {"at": d["at"], "paani": [], "anu": [{"naam": key[1], "ids": list(d["at"]), "bandh": d["bandh"], "samooh": d["samooh"], "C": d["C"], "dwar": [0, -1]}], "w": key[1]}
        else:
            s = self.steps[key[1]]
            d = alag(sm[s["poora"]], [sm[k] for k in s["hisse"]], self._p(s["poora"]), f"b{key[1]}p")
            got = {"at": d["at"], "paani": d["paani"], "doosra": d["doosra"], "anu": [{"naam": k, **a} for k, a in zip(s["hisse"], d["anu"])], "w": s["poora"]}
            if key[0] in ("badal", "badaljud"):                           # another in the place of one of them (O₂ where CO₂ was): it stands there; "badaljud": it has joined where that one joins, and nothing is known of what comes of it
                got = (self._badal if key[0] == "badal" else self._badal_juda)(got, key[2], key[3], f"c{key[1]}x{key[2]}")
        got["naye"] = [k for k in got["at"] if k.startswith(f"c{key[1]}x{key[2]}.")] if key[0].startswith("badal") else [k for k in self._naye(key) if k in got["at"]]
        self.keys[key] = len(self.scenes)
        self.scenes.append(got)
        return self.keys[key]

    def _naye(self, key: tuple) -> list:
        """The atoms of the small one that comes to a larger one (CO₂ to a sugar), in all that becomes of it: where it went is what is followed (NIYAM TG-130)."""
        w = key[1] if key[0] == "ek" else self.steps[key[1]]["poora"]
        for i, s in enumerate(self.steps):
            n = [self.naam.bhaari(k) for k in s["hisse"]]
            if s["poora"] == w and "jod" in s["kya"] and n.count(min(n)) == 1 and min(n) <= NAYA and 3 * min(n) <= self.naam.bhaari(w):
                d = alag(self.naam.smiles[w], [self.naam.smiles[k] for k in s["hisse"]], self._p(w), f"b{i}p")
                return list(d["anu"][n.index(min(n))]["ids"])
        return []

    def _badal_juda(self, scene: dict, which: int, who: str, q: str) -> dict | None:
        """The whole with another in the place of the one that came (RuBP with O₂ where CO₂ joins): it hangs on the same atom, by its nearest atom, and lies where the other lay."""
        from .anu_manch import bithao
        ek, gone, d = self.scenes[self.scene(("ek", scene["w"]))], set(scene["anu"][which]["ids"]), bithao([self.naam.smiles[who]])[0]
        whole, heavy = ek["anu"][0], [k for k, v in d["at"].items() if v[0] != "H"] or list(d["at"])
        pul = next(((a, b) for x, y, _ in whole["bandh"] for a, b in ((x, y), (y, x)) if a in gone and b not in gone), None)
        khaali = [pul[0], *(k for k in gone if k in ek["at"] and k != pul[0])] if pul else []
        if len(heavy) > len(khaali):
            return None
        heavy.sort(key=lambda k: sum(k in b[:2] for b in d["bandh"]))      # its end comes first
        name = {k: f"{q}.{k}" for k in heavy}
        at = {k: v for k, v in ek["at"].items() if k not in gone}
        at.update({name[k]: [d["at"][k][0], *ek["at"][z][1:]] for k, z in zip(heavy, khaali)})
        bada = max((a for i, a in enumerate(scene["anu"]) if i != which), key=lambda a: len(a["ids"]))["naam"]
        one = {**whole, "naam": f"{self.naam.naam[bada]} + {self.naam.naam[who]}", "ids": list(at), "bandh": [*(b for b in whole["bandh"] if b[0] not in gone and b[1] not in gone), *([name[x], name[y], 1] for x, y, _ in d["bandh"] if x in name and y in name), [pul[1], name[heavy[0]], 1]],
               "samooh": {g: left for g, rows in whole["samooh"].items() if (left := [r for r in rows if not gone & set(r)])}, "C": [k for k in whole["C"] if k not in gone]}
        return {**ek, "at": at, "paani": [], "anu": [one]}

    def judega(self) -> tuple | None:
        """The scene in which the one that stands in another's place has joined, when there is one."""
        if not self.abhi or not self.abhi[0].startswith("badal"):
            return None
        base = dict(self.scenes[self.scene(("alag", self.abhi[1]))])
        return ("badaljud", *self.abhi[1:]) if "jod" in self.steps[self.abhi[1]]["kya"] and self._badal_juda(base, self.abhi[2], self.abhi[3], "x") else None

    def _badal(self, scene: dict, which: int, who: str, q: str) -> dict:
        from .anu_manch import bithao
        gone, d = scene["anu"][which], bithao([self.naam.smiles[who]])[0]
        heavy = [k for k, v in d["at"].items() if v[0] != "H"] or list(d["at"])
        a, b = _mean([d["at"][k][1:] for k in heavy]), _mean([scene["at"][k][1:] for k in gone["ids"]])
        name = {k: f"{q}.{k}" for k in heavy}
        at = {k: v for k, v in scene["at"].items() if k not in gone["ids"]}
        at.update({name[k]: [d["at"][k][0], round(d["at"][k][1] - a[0] + b[0], 3), round(d["at"][k][2] - a[1] + b[1], 3)] for k in heavy})
        new = {"naam": who, "ids": list(name.values()), "bandh": [[name[x], name[y], o] for x, y, o in d["bandh"] if x in name and y in name], "samooh": {}, "C": [name[k] for k in d["C"]], "dwar": gone["dwar"]}
        return {**scene, "at": at, "paani": [k for k in scene["paani"] if k in at], "anu": [new if i == which else x for i, x in enumerate(scene["anu"])]}

    # -- which step is spoken of
    def chuno(self, names: list, hisaab: dict | None = None, kya: str = "") -> int | None:
        """The step that these molecules are of: the most of them named, the one that the form's own count of the line gives first, then the one that is on the stage."""
        best = None
        keys = lambda side: {k for k in self.naam.smiles if any(_plain(k) == _plain(q) for q in ((hisaab or {}).get(side) or {}))}
        before, after = keys("pehle"), keys("baad")
        for i, s in enumerate(self.steps):
            mine = {s["poora"], *s["hisse"]}
            if not mine & {*names, *before, *after} or kya and kya not in s["kya"]:
                continue
            score = (len(mine & set(names)) + 2 * (set(s["hisse"]) == before or before == {s["poora"]}) + 2 * (set(s["hisse"]) == after or after == {s["poora"]}) + (1 if self.abhi and self.scenes[self.scene(self.abhi)]["w"] == s["poora"] else 0) + (.5 if i == self.pichhla else 0), -i)
            if best is None or score > best[0]:
                best = (score, i)
        return None if best is None else best[1]

    # -- one line
    def line(self, r: dict) -> dict:
        naam, row = self.naam, r["row"]
        moments = pal_ke(row, r["bol"], r.get("pal"))
        read = [naam.padho(p["text"], p["shabd"]) for p in moments]
        bol, bol_ = naam.padho(r["bol"])
        named = list(dict.fromkeys([*(k for ks, _ in read for k in ks), *bol, *naam.padho(*[str(x) for x in row.get("cheezein") or []])[0]]))
        hisaab, poochhe = row.get("hisaab") or {}, "sawaal" in (row.get("kaam") or [])
        baad = {_plain(k) for k in hisaab.get("baad") or {}}
        out = {"n": r["n"], "se": None if self.abhi is None else self.scene(self.abhi), "chaal": [], "pal": []}
        if self._paraya(hisaab, [ks for ks, _ in read], moments):          # it tells of what these steps do not know: it is not told here
            return {**out, "tak": out["se"], "nahi": True}

        kahan_se = None if poochhe else self._kahan_se(r["bol"])

        def chahiye(key: tuple, i: int, pehle: bool = False, hona: bool = True) -> None:
            """``pehle``: it is to stand there already when the word comes. Only where nothing but the word asks for it does a molecule break or do two join; to be shown again they come anew."""
            if self.abhi == key:
                return
            was, self.abhi = self.abhi, key
            a, b = (None if was is None else self.scenes[self.scene(was)]), self.scenes[self.scene(key)]
            way = "jod" if was and (was[0], key[0]) in (("alag", "ek"), ("badal", "badaljud")) and a["w"] == b["w"] else "tod" if was and was[0] == "ek" and key[0] == "alag" and a["w"] == b["w"] else ""
            step = self.steps[(was if way == "jod" else key)[1]] if way else None
            kya = "aana" if a is None else way if way and hona and way in step["kya"] and not (pehle and way == "tod") else "badlo"
            out["chaal"].append({"se": None if was is None else self.scene(was), "tak": self.scene(key), "kya": kya, "pal": i, **({"pehle": True} if pehle else {})})

        if kahan_se:                                                     # where each group of what has come of it is from: all of it happens first, and then each is lit on its own word with the one that brought it (NIYAM TG-131)
            s, then, roshni = kahan_se
            for q, pehle in ((("alag", s), True), (("ek", self.steps[s]["poora"]), True), (("alag", then), False)):
                chahiye(q, 0, pehle)
            self.pichhla = s
            return {**out, "pal": roshni, "tak": self.scene(self.abhi)}
        hoga = [p["kriya"] in ("judna", "tootna") for p in moments]
        for i, (p, (keys, rest)) in enumerate(zip(moments, read)):
            text, word, khud = _plain(p["text"]), _plain(p["shabd"]), naam.padho(p["cheez"])[0]
            enz = bool(self.enz) and (_plain(self.enz["naam"]) in text or _plain(self.enz["naam"]) in word or bool(ENZYME.search(f"{word} ; {text}")))
            mine, chook = {}, bool(CHOOK.search(text))
            tie = p["kriya"] == "judna" or (p["kriya"] == "pakadna-chhodna" and enz) or (p["kriya"] not in ("tootna", "aana-jaana", "dikhna", "bas dikhana") and bool(JUDE.search(word)) and not ABHI.search(word))
            mila = tie or bool(JUDE.search(f"{word} ; {text}"))
            cut = (p["kriya"] == "tootna" or bool(TOOTE.search(word))) and not ABHI.search(word)
            if not tie and not cut and not chook and p["kriya"] != "aana-jaana":      # of those that the form writes there, the one that the voice itself names
                keys = [k for k in keys if k in bol] or keys
            s = None
            if poochhe:                                                  # a question is asked of what stands there: it does not run ahead to its answer
                pass
            elif chook and (s := self.chuno(keys or named, hisaab)) is not None and "jod" not in self.steps[s]["kya"]:      # with nobody to break it, it only stands there
                chahiye(("ek", self.steps[s]["poora"]), i, True)
            elif chook and s is not None:
                chahiye(("alag", s), i, True)
                who = next((j for j, a in enumerate(self.scenes[self.scene(self.abhi)]["anu"]) if a["naam"] in keys), None)
                mine["chook"] = who if who is not None else min(range(len(self.steps[s]["hisse"])), key=lambda j: naam.bhaari(self.steps[s]["hisse"][j]))
            elif tie and (s := self.chuno(keys or named, hisaab, "jod")) is not None:
                w = self.steps[s]["poora"]
                chahiye(("alag", s), i, True)
                chahiye(("ek", w), i)
                if enz and any(q.get("bina") for q in out["pal"]) and out["chaal"]:      # the enzyme comes first, and then they join in it
                    out["chaal"][-1]["der"] = .8
                then = next((j for j, q in enumerate(self.steps) if q["poora"] == w and j != s and (set(q["hisse"]) & (set(keys) - set(self.steps[s]["hisse"])) or {_plain(k) for k in q["hisse"]} == baad)), None)
                if then is not None:
                    chahiye(("alag", then), i)
            elif cut and (s := next((j for j, q in enumerate(self.steps) if "tod" in q["kya"] and {_plain(k) for k in q["hisse"]} == baad), self.chuno(keys or named, hisaab, "tod"))) is not None:
                chahiye(("ek", self.steps[s]["poora"]), i, True)
                chahiye(("alag", s), i)
            elif enz and KHUD.search(bol_) and self.abhi and self.abhi[0] in ("ek", "alag"):      # "khud nahi badalta": it does its work once more (``_phir_dikhao``)
                pass
            elif p["kriya"] in ("aana-jaana", "bharna-khaali") and URJA.search(text) and JUDE.search(f"{bol_} ; {text}") and (s := self.jo_judta([*keys, *named])) is not None:      # "aur is jodne mein energy lagti hai": they join, and the energy goes into the bond that is made (NIYAM TG-145)
                chahiye(("alag", s), i, True)
                chahiye(("ek", self.steps[s]["poora"]), i)
                mine["urja"] = True
            elif keys and p["kriya"] == "aana-jaana":
                known = {k for q in self.steps for k in (q["poora"], *q["hisse"])}
                keys = [k for k in khud if k not in known] or keys       # one that no step knows (O₂ where CO₂ was) comes in the other's place
                s = self.chuno(keys, hisaab)
                if s is not None:
                    chahiye(("alag", s) if set(keys) & set(self.steps[s]["hisse"]) else ("ek", self.steps[s]["poora"]), i, hona=False)
                elif (s := self.chuno(named, hisaab)) is not None and (new := next((k for k in keys), None)):
                    parts = self.steps[s]["hisse"]
                    chahiye(("badal", s, min((j for j in range(len(parts)) if parts[j] not in keys), key=lambda j: naam.bhaari(parts[j])), new), i)
                    if JUDE.search(bol_) and not ABHI.search(bol_) and (juda := self.judega()):      # "O₂ bhi jod sakta hai": it joins where the other does (NIYAM TG-133)
                        chahiye(juda, i)
            elif enz and not keys and not out["chaal"] and self.pichhla is not None and KRIYA.search(f"{text} ; {bol_}"):      # of the enzyme alone, and of its reaction: it runs once more, and the enzyme is as it was
                chahiye(("alag", self.pichhla), i, True)
                chahiye(("ek", self.steps[self.pichhla]["poora"]), i)
            elif keys and not any(hoga[i + 1:]) and not (enz and self.abhi) and not self._dikhta(keys, mila or bool(JUDE.search(bol_))) and (s := self.chuno(keys, hisaab)) is not None:
                chahiye(("ek", self.steps[s]["poora"]) if self.steps[s]["poora"] in keys else ("alag", s), i, hona=False)
            if s is not None and self.abhi and self.abhi[0] in ("ek", "alag") and tie:
                self.pichhla = s
            out["pal"].append({"shabd": p["shabd"], **mine, **self._roshan(p, keys, rest, word, bol_, enz, mila or enz)})
        self._card_ka(out, moments)
        naye, kahan = [], []                                             # what a moment lights together, each on its own word where the line names it later (``bikhro``)
        for i, (q, (keys, _)) in enumerate(zip(out["pal"], read)):
            kahan.append(len(naye))
            roshni = next((x for x in ("jalao", "anu") if q.get(x)), "")
            names = [re.escape(self.naam.naam[k].lower()) for k in keys if k in self.naam.naam]
            tukde = [(re.compile(rf"(?<!\w)(?:{'|'.join(names)})(?!\w)"), {roshni: q[roshni]}, lambda r, x=roshni: {x: None})] if roshni and names and (q.get("samooh") or q.get("enz")) else []
            tukde += [(dict(SHABD)[g], {"samooh": [[h, ids] for h, ids in q["samooh"] if h == g]}, lambda r, g=g: {"samooh": [x for x in r.get("samooh") or [] if x[0] != g]}) for g in dict.fromkeys(g for g, _ in q.get("samooh") or [])]
            if q.get("enz") and self.enz:
                tukde.append((re.compile(r"(?<!\w)-?ase\b"), {"enz": True, "ase": True}, lambda r: {}) if ASE.search(r["bol"].lower()) else (re.compile(rf"\benzyme\b|{re.escape(self.enz['naam'].lower())}"), {"enz": True}, lambda r: {}))
            agla = moments[i + 1]["shabd"] if i + 1 < len(moments) else ""
            got = bikhro(r["bol"], q, tukde, agla)
            naye += got if len(got) > 2 else [q]                         # one thing alone that is named later is lit with the rest
        for c in out["chaal"]:
            c["pal"] = kahan[c["pal"]] if c["pal"] < len(kahan) else c["pal"]
        out["pal"] = naye
        if not out["chaal"] and not poochhe:
            self._phir_dikhao(r["bol"], bol, bol_, out, chahiye)
        if self.abhi is None and self.enz and self.steps and not poochhe:  # nothing stands in the pocket yet: the first of its steps, its parts apart
            chahiye(("alag", 0), 0)
        out["tak"] = None if self.abhi is None else self.scene(self.abhi)
        if PAANI.search(f"{_plain(r['bol'])} ; {' ; '.join(_plain(p['text']) for p in moments)}"):      # water that the line speaks of is seen at its work; of any other nothing is made (NIYAM TG-164)
            for c in out["chaal"]:
                if c["kya"] in ("jod", "tod") and self.scenes[c["se"] if c["kya"] == "jod" else c["tak"]]["paani"]:
                    c["paani"] = True
        return out

    def _card_ka(self, out: dict, moments: list) -> None:
        """What is said in large of a molecule is said over that molecule. "STABLE · ORGANIC · INTERMEDIATE" was 3-PGA's, and came up over the six carbons that fall apart in a moment, because it was on the line's next word that they broke
        (Navin, 31 December 2026, on 11.7.2 b without its sound: "pehli baar laga ki yahi stable hai"). So what makes the molecule of the card comes before the card; and what stands there already is not made once more first (NIYAM TG-163)."""
        hai = lambda k, khud: k is not None and any(a["naam"] in khud for a in self.scenes[k]["anu"])
        for i, (q, p) in enumerate(zip(out["pal"], moments)):
            khud = set(self.naam.padho(p["cheez"])[0])
            ab = next((c["tak"] for c in reversed(out["chaal"]) if c["pal"] <= i), out["se"])
            if not q.get("card") or not khud or ab is None or hai(ab, khud):
                continue
            till = next((j for j, c in enumerate(out["chaal"]) if c["pal"] > i and hai(c["tak"], khud)), None)
            if till is None:                                             # it is nowhere on this line: the card would name the wrong one, and whoever looks at the film is told
                out.setdefault("jaanch", []).append(f"'{q['card']}' is said of {', '.join(sorted(khud))}, and stands over {', '.join(a['naam'] for a in self.scenes[ab]['anu'])}")
                continue
            for c in out["chaal"][:till + 1]:
                if c["pal"] > i:
                    c.update(pal=i, pehle=True)
            again = max((j for j, c in enumerate(out["chaal"][:till]) if c["tak"] == out["se"]), default=-1)
            del out["chaal"][:again + 1]

    def jo_judta(self, names: list) -> int | None:
        """The joining that a line speaks of when it only says "this joining": the last one that was told, or the one of what is named or stands there."""
        here = {*names, *([a["naam"] for a in self.scenes[self.scene(self.abhi)]["anu"]] if self.abhi else [])}
        rows = [i for i, s in enumerate(self.steps) if "jod" in s["kya"] and here & {s["poora"], *s["hisse"]}]
        return self.pichhla if self.pichhla in rows else next(iter(rows), None)

    def phera(self) -> list:
        """One more turn of the enzyme from what stands there: what is joined breaks (where a step breaks it), the next come in, they join, and break."""
        w = self.scenes[self.scene(self.abhi)]["w"]
        jod = self.pichhla if self.pichhla is not None and self.steps[self.pichhla]["poora"] == w else next((i for i, s in enumerate(self.steps) if s["poora"] == w and "jod" in s["kya"]), None)
        tod = next((i for i, s in enumerate(self.steps) if s["poora"] == w and "tod" in s["kya"] and i != jod), None)
        way = [("ek", w), *([("alag", tod)] if tod is not None else [])]
        if jod is None:
            return way if tod is not None else []
        return [*(way[1:] if self.abhi == ("ek", w) else []), ("alag", jod), *way]

    def _kahan_se(self, bol: str) -> tuple | None:
        """(the step in which they joined, the one in which it broke, [a moment for each group that a clause of the line says the origin of]), when the line tells where the groups of what has come of it are from ("ek ka COOH naye CO₂ se aata hai;
        doosre ka COOH RuBP ke apne carbon se banta hai"); else None."""
        low, said = bol.lower(), []
        for m in re.finditer(r"[^;,.?!]+", bol):
            keys, rest = self.naam.padho(m.group())
            g = next(((g, q) for g, rx in SHABD if g not in ("C", "bandh") and (q := rx.search(low, m.start(), m.end()))), None)
            if g and keys and SE_AAYA.search(rest):
                a, b = g[1].span()
                while low.find(low[a:b]) != a and a > m.start():         # the voice's second is looked up by the words: they are to be found here first
                    a = max(m.start(), low.rfind(" ", 0, a - 1) + 1)
                said.append((bol[a:b], g[0], keys))
        for s, q in enumerate(self.steps if said else []):
            for then, z in enumerate(self.steps):
                if "jod" not in q["kya"] or z["poora"] != q["poora"] or then == s:
                    continue
                kiska = {k: a["naam"] for a in self.scenes[self.scene(("alag", s))]["anu"] for k in a["ids"]}
                rows = [[ids, next((kiska.get(k) for k in ids if self.scenes[self.scene(("alag", then))]["at"][k][0] == "C"), kiska.get(ids[0]))] for a in self.scenes[self.scene(("alag", then))]["anu"] for ids in a["samooh"].get(said[0][1], [])]
                out = [{"shabd": w, "samooh": [[f"{g} ← {self.naam.naam[o]}", ids] for ids, o in rows if o in keys]} for w, g, keys in said]
                if len({o for _, o in rows}) > 1 and all(p["samooh"] for p in out):
                    return s, then, out
        return None

    def _phir_dikhao(self, bol: str, names: list, words: str, out: dict, chahiye) -> None:
        """A line on which nothing would happen, though it speaks of what the last ones did: it is seen once more, on the word that says so. "Gas ke carbon ko aise pakka baandh dena hi CO₂ fixation hai": they join again. "O₂ jodne ki kaabiliyat": that one joins again.
        "carboxylase-oxygenase": the one, then the other (NIYAM TG-133)."""
        if not self.abhi:
            return
        low, m, way = bol.lower(), JUDE.search(bol.lower()), []
        if self.enz and KHUD.search(words) and self.abhi[0] in ("ek", "alag"):      # "khud nahi badalta": the enzyme is seen to do its work once more, and is as it was (NIYAM TG-132)
            out["pal"].append({"shabd": bol.split()[0].lower().strip(",;:"), "saath": True})
            for key in self.phera():
                chahiye(key, len(out["pal"]) - 1)
            return
        if self.enz and (d := DOHRA.search(low)) and (juda := self.abhi if self.abhi[0] == "badaljud" else self.judega()):
            m, way = d, [("alag", juda[1]), ("ek", self.steps[juda[1]]["poora"]), ("badal", *juda[1:]), juda]
        elif self.pichhla is None or ABHI.search(words):
            return
        elif m and self.abhi[0] == "badaljud" and self.abhi[3] in names:
            way = [("badal", *self.abhi[1:]), self.abhi]
        elif m and self.abhi == ("ek", self.steps[self.pichhla]["poora"]):
            way = [("alag", self.pichhla), self.abhi]
        if way:
            word = next((low[a:m.end()] for a in [m.start(), *(x.start() for x in reversed(list(re.finditer(r"\S+", low[:m.start()]))))] if low.find(low[a:m.end()]) == a), "")
            out["pal"].append({"shabd": word, "saath": True})
            for i, key in enumerate(way):
                chahiye(key, len(out["pal"]) - 1, i == 0)

    def _paraya(self, hisaab: dict, named: list, moments: list) -> bool:
        """Does a line tell of what none of the steps knows? By the form's own count of it where there is one; else by the molecules that its moments name (one that comes into an enzyme's pocket in another's place is no stranger)."""
        known = {k for q in self.steps for k in (q["poora"], *q["hisse"])}
        sides = [{next((k for k in self.naam.smiles if _plain(k) == _plain(q)), "?" + str(q)) for q in hisaab.get(x) or {}} for x in ("pehle", "baad")]
        if all(sides):
            return not any(sides in ([a, b], [b, a]) for q in self.steps for a, b in [({q["poora"]}, set(q["hisse"])), *((set(q["hisse"]), set(o["hisse"])) for o in self.steps if o["poora"] == q["poora"])])
        return any(k not in known and self.naam.smiles[k] != "O" for ks, p in zip(named, moments) for k in ks if not (self.enz and p["kriya"] in ("aana-jaana", "dikhna", "bas dikhana") and self.naam.bhaari(k) <= 3))

    def _dikhta(self, keys: list, mila: bool) -> bool:
        """Does one of these stand there? A part that has been joined into the whole does only for words that speak of it as joined (``mila``): "ADP mein do phosphate hain" is not said before an ATP."""
        return self.abhi is not None and (any(a["naam"] in keys for a in self.scenes[self.scene(self.abhi)]["anu"]) or mila and bool(self._mool(keys)))

    def _mool(self, keys: list) -> list:
        """Of a whole that stands there, or of what it broke into: the atoms that came with these molecules."""
        if not self.abhi or self.abhi[0].startswith("badal"):
            return []
        here = self.scenes[self.scene(self.abhi)]
        for i, s in enumerate(self.steps):
            if s["poora"] == here["w"] and "jod" in s["kya"] and self.abhi != ("alag", i):
                d = self.scenes[self.scene(("alag", i))]
                got = [k for a in d["anu"] if a["naam"] in keys for k in a["ids"] if k in here["at"]]
                if got:
                    return got
        return []

    def _roshan(self, p: dict, keys: list, rest: str, word: str, bol: str, enz: bool, mila: bool) -> dict:
        """What a moment lights in what stands there once it has happened."""
        out: dict = {}
        card = _card(p["text"])
        likha = bool(enz and card and re.search(r"^\s*(?:label|naam)", str(p["text"]).split(";", 1)[-1].strip().lower()))
        if likha:                                                        # the enzyme's own name, and what is named in it is not spoken of here
            keys = []
        if enz and CHOOK.search(_plain(p["text"])):                      # "bina enzyme ke": what would be if it were not there
            enz, out["bina"] = False, True
        if self.abhi is not None:
            scene = self.scenes[self.scene(self.abhi)]
            who = [i for i, a in enumerate(scene["anu"]) if a["naam"] in keys]
            khud = self.naam.padho(p["cheez"])[0]
            if self.abhi[0] == "badaljud" and self.abhi[3] in keys:
                out["jalao"] = list(scene["naye"])
            mool = [] if not mila or any(a["naam"] in khud for a in scene["anu"]) else self._mool(khud) or ([] if who else self._mool(keys))
            who = [] if mool else who
            if who or len(mool) == len(scene["at"]):
                out["anu"] = who or [0]
            elif mool:
                out["jalao"] = [k for k in mool if scene["at"][k][0] == "C"] if re.search(r"\bcarbon\b", f"{word} ; {rest}") else mool
            groups = [(g, ids) for g, rx in SHABD if g not in ("C", "bandh") and rx.search(f"{word} ; {rest}") for n, a in enumerate(scene["anu"]) if not who or n in who for ids in a["samooh"].get(g, [])]
            if groups:
                near = set(out.get("jalao") or [])
                out["samooh"] = [[g, ids] for g, ids in groups if not near or near & set(ids)] or [[g, ids] for g, ids in groups]
            m = CARBON.search(f"{word} {' '.join(bol.partition(word)[2].split()[:3]) if word else ''}") or CARBON.search(_plain(p["text"]))
            if m and (ginti := [i for i, a in enumerate(scene["anu"]) if len(a["C"]) == GINE[m.group(1)]]):
                out["carbon"] = ginti
            same = [i for i, a in enumerate(scene["anu"]) if sum(b["naam"] == a["naam"] for b in scene["anu"]) > 1 and (a["naam"] in keys or not keys)]
            if p["kriya"] == "ginna" and same:
                out["gino"] = same
            if card and any(_plain(card) == _plain(self.naam.naam.get(a["naam"], a["naam"])) for a in scene["anu"]):
                card = ""
        if enz and self.enz:
            out["enz"] = True
            if ASE.search(str(p["shabd"] or "").lower()):
                out["ase"] = True
            if word == _plain(self.enz["naam"]) and not card:
                out["enz_naam"] = self.enz["naam"]
            if likha:
                out["enz_naam"], card = card, ""
        if card:
            out["card"] = card
        return out


def _pehchaan(enz: dict | None, lines: list) -> dict | None:
    """The enzyme with when this film first speaks of it ("aaye": [a line's number, the word]) and when it first says its own name ("naam_kab"); None for what the film never says. Nothing stands on the stage before the voice has brought it,
    and it has no name there before the voice has named it (RuBisCO stood behind twenty lines that knew no enzyme, under a name that came on the twenty-eighth: NIYAM TG-134)."""
    if not enz:
        return None
    first = lambda rx: next(([n, m.group()] for n, x in enumerate(lines, 1) if (m := rx.search(str(x["roman"]).lower()))), None)
    apna = re.compile(rf"(?<!\w){re.escape(enz['naam'].lower())}(?!\w)")
    return {**enz, "aaye": min((q for q in (first(apna), first(ENZYME_KA)) if q), default=None), "naam_kab": first(apna)}


def banao(world: dict, chhaya: dict, lines: list, pal: dict | None = None, kit: dict | None = None) -> dict | None:
    """The lines of a world that are told as molecules that join and break, or None: {"scenes", "enz", "naam": {key: as it is written}, "lines": [rows]}. A world of whose lines most tell of something else gives only those that are of these
    steps, from the first of a run to its last. ``lines``: the film's [{"roman"}]; ``pal``: {a line's number: its moments}."""
    naam = Naam(chhaya.get("vastu_kosh") or [], kit)
    steps = kadam(chhaya.get("lines") or [], naam)
    if not steps:
        return None
    rows = [{"n": int(r["n"]), "bol": str(lines[int(r["n"]) - 1]["roman"]), "row": r, "pal": (pal or {}).get(int(r["n"]))} for r in sorted(chhaya.get("lines") or [], key=lambda r: int(r.get("n") or 0))
            if str(r.get("duniya")) == str(world.get("naam")) and 0 < int(r.get("n") or 0) <= len(lines)]
    told = Kahani(rows, naam, steps, enzyme(world, chhaya.get("vastu_kosh") or [], naam))
    ho = lambda r: any(c["kya"] in ("jod", "tod") for c in r["chaal"])
    kuchh = lambda r: bool(r["chaal"]) or any(set(p) - {"shabd"} for p in r["pal"])
    keep, run = [], []
    for r in [*told.rows, {"nahi": True}]:
        if r.get("nahi"):
            hua = [i for i, x in enumerate(run) if kuchh(x)]
            if any(ho(x) for x in run):
                keep += run[hua[0]:hua[-1] + 1]
            run = []
        else:
            run.append(r)
    if not keep or sum(kuchh(r) for r in keep) < KAM * len(keep):
        return None
    return {"schema": SCHEMA, "scenes": told.scenes, "enz": _pehchaan(told.enz, lines), "naam": {k: naam.naam.get(k, k) for s in told.scenes for a in s["anu"] for k in [a["naam"]]}, "lines": keep}


# ---- how many of the one for the other: what each brings is counted ----------------------------------------------------
TATVA = (("C", re.compile(r"\bcarbon\b(?! dioxide)")), ("H", re.compile(r"\bhydrogen\b")), ("O", re.compile(r"\boxygen\b")), ("N", re.compile(r"\bnitrogen\b")), ("P", re.compile(r"\bphosphorus\b")))
NAAM_TATVA = {"C": "carbon", "H": "hydrogen", "O": "oxygen", "N": "nitrogen", "P": "phosphorus"}


def _kitne(text: str) -> set:
    """The whole numbers that are said here."""
    t = _plain(text)
    return {GINE[w] for w in re.findall(r"[a-z]+", t) if w in GINE} | {int(x) for x in re.findall(r"(?<![\w.])\d{1,2}(?![\w.])", t)}


def _tol(chhota: str, bada: str, tatva: str, n: int) -> list | None:
    """Three scenes: the small one and the large one side by side; n of the small one before the large one, whose atoms of this element are empty places; and each place filled by what one of them brings."""
    from .anu_manch import bithao
    from .molecule_badlaav import _mol
    two = []
    for smi, p in ((chhota, "x"), (bada, "y")):
        mol, d = _mol(smi), bithao([smi])[0]
        at = {i: d["at"][f"m{i}"] for i in range(mol.GetNumAtoms())}
        mid = ((min(v[1] for v in at.values()) + max(v[1] for v in at.values())) / 2, (min(v[2] for v in at.values()) + max(v[2] for v in at.values())) / 2)
        order = [int(k[1:]) for k in d["C"]] if tatva == "C" else [a.GetIdx() for a in mol.GetAtoms() if a.GetSymbol() == tatva]
        two.append({"mol": mol, "at": {i: (v[0], v[1] - mid[0], v[2] - mid[1]) for i, v in at.items()}, "gin": order, "p": p, "w": max(v[1] for v in at.values()) - min(v[1] for v in at.values()), "h": max(v[2] for v in at.values()) - min(v[2] for v in at.values())})
    x, y = two
    if not x["gin"] or n * len(x["gin"]) != len(y["gin"]) or not 2 <= n <= 12:
        return None
    col = 1 if n <= 3 else 2 if n <= 8 else 3
    rows_, dx, dy = -(-n // col), x["w"] + 1.5, x["h"] + 1.7
    left, right = -(y["w"] + col * dx + 1.6) / 2 + dx / 2, (col * dx + 1.6) / 2
    jagah = [(left + (i % col) * dx, (i // col - (rows_ - 1) / 2) * dy) for i in range(n)]
    ek = lambda i: {f"x{i}.{k}": [v[0], round(v[1] + jagah[i][0], 3), round(v[2] + jagah[i][1], 3)] for k, v in x["at"].items()}
    akela = {f"x0.{k}": [v[0], round(v[1] + left + (col - 1) * dx / 2, 3), round(v[2], 3)] for k, v in x["at"].items()}
    Y = {f"y.{k}": [v[0], round(v[1] + right, 3), round(v[2], 3)] for k, v in y["at"].items()}
    empty = [f"y.{k}" for k in y["gin"]]
    inst = lambda d, naam, ids, C: {"naam": naam, "ids": ids, "bandh": _hissa(d["mol"], naam)["bandh"], "samooh": {}, "C": C, "dwar": [-1, 0] if d is x else [1, 0]}
    X = lambda i: inst(x, lambda k: f"x{i}.{k}", list(ek(i)), [f"x{i}.{k}" for k in x["gin"]])
    lana = {e: f"x{i // len(x['gin'])}.{x['gin'][i % len(x['gin'])]}" for i, e in enumerate(empty)}      # which of them brings which
    bhara = lambda k: lana.get(f"y.{k}", f"y.{k}")
    rest = {k: v for k, v in Y.items() if k not in empty}
    ghar = {"khaali": [Y[k][1:] for k in empty]}
    side = {"at": {**akela, **Y}, "anu": [X(0), inst(y, lambda k: f"y.{k}", list(Y), empty)], "paani": []}
    many = {"at": {**{k: v for i in range(n) for k, v in ek(i).items()}, **rest}, "anu": [*(X(i) for i in range(n)), {**inst(y, lambda k: f"y.{k}", list(rest), []), "bandh": [b for b in _hissa(y["mol"], lambda k: f"y.{k}")["bandh"] if b[0] in rest and b[1] in rest]}], "paani": [], "dhundh": list(rest), **ghar}
    full = {"at": {**rest, **{lana[k]: Y[k] for k in empty}}, "anu": [inst(y, bhara, [bhara(k) for k in y["at"]], [lana[k] for k in empty])], "paani": []}
    return [side, many, full]


def ginti(world: dict, chhaya: dict, lines: list, pal: dict | None = None, kit: dict | None = None) -> dict | None:
    """The lines that ask how many of one molecule another needs ("CO₂ mein ek carbon hai, glucose mein chhe; kitne CO₂ lagenge?"), told on the two themselves, or None. The numbers are the structures' own: what the voice says is only looked for in
    them, and where it says another nothing is drawn."""
    naam = Naam(chhaya.get("vastu_kosh") or [], kit)
    rows = [{"n": int(r["n"]), "bol": str(lines[int(r["n"]) - 1]["roman"]), "row": r, "pal": (pal or {}).get(int(r["n"]))} for r in sorted(chhaya.get("lines") or [], key=lambda r: int(r.get("n") or 0))
            if str(r.get("duniya")) == str(world.get("naam")) and 0 < int(r.get("n") or 0) <= len(lines)]
    read = []
    for r in rows:
        moments = pal_ke(r["row"], r["bol"], r["pal"])
        read.append([(p, naam.padho(p["cheez"], p["shabd"])[0], naam.padho(p["text"], p["shabd"])[0], _kitne(p["shabd"]) or _kitne(p["text"])) for p in moments])
    said = " ; ".join(_plain(r["bol"]) for r in rows)
    tatva = next((e for e, rx in TATVA if rx.search(said)), None)
    named = list(dict.fromkeys(k for ms in read for _, a, b, _ in ms for k in [*a, *b] if _mein(naam.smiles[k], tatva)))
    if tatva is None or len(named) < 2:
        return None
    for x, y in ((a, b) for a in named for b in named if a != b):
        cx, cy = _mein(naam.smiles[x], tatva), _mein(naam.smiles[y], tatva)
        if not cx or cy <= cx or cy % cx:
            continue
        both = [i for i, r in enumerate(rows) if {x, y} <= set(naam.padho(r["bol"])[0]) and {cx, cy} <= _kitne(r["bol"]) and _rx(tatva).search(_plain(r["bol"]))]
        kul = [i for i, r in enumerate(rows) if both and i > both[0] and x in naam.padho(r["bol"])[0] and cy // cx in _kitne(r["bol"]) and "sawaal" not in (r["row"].get("kaam") or [])]
        scenes = _tol(naam.smiles[x], naam.smiles[y], tatva, cy // cx) if both and kul else None
        if not scenes:
            continue
        for s in scenes:
            s["w"] = f"{x}|{y}"
        for s, keys in zip(scenes, ([x, y], [*[x] * (cy // cx), y], [y])):
            for a, k in zip(s["anu"], keys):
                a["naam"] = k
        scenes[1]["dher"] = {"naam": x, "n": cy // cx}
        scenes[2]["likha"] = f"{cy // cx} × {cx} = {cy} {NAAM_TATVA[tatva]}"
        out = []
        for i in range(both[0], kul[0] + 1):
            row, chaal = {"n": rows[i]["n"], "se": 0 if i > both[0] else None, "tak": 0, "chaal": []}, []
            lit = [{"shabd": p["shabd"], **({"carbon": [[x, y].index(a[0])]} if i < kul[0] and a and a[0] in (x, y) and p["kriya"] == "ginna" else {"khaali": True} if i < kul[0] else {})} for p, a, _, _ in read[i]]
            if i == both[0]:
                chaal.append({"se": None, "tak": 0, "kya": "aana", "pal": 0, "pehle": True})
            if i == kul[0]:
                chaal += [{"se": 0, "tak": 1, "kya": "gin", "pal": 0}, {"se": 1, "tak": 2, "kya": "bhar", "pal": len(read[i]) - 1}]
                row["tak"] = 2
            out.append({**row, "chaal": chaal, "pal": lit})
        return {"schema": SCHEMA, "scenes": scenes, "enz": None, "naam": {k: naam.naam[k] for k in (x, y)}, "lines": out}
    return None


def _mein(smiles: str, tatva: str | None) -> int:
    from .molecule_badlaav import _mol
    return _ginti(_mol(smiles))[tatva] if tatva else 0


def _rx(tatva: str) -> re.Pattern:
    return dict(TATVA)[tatva]


# ---- on the voice's seconds ----------------------------------------------------------------------------------------------
KABHI = 1e6                                     # not in this shot
LAMBA = {"aana": 1.2, "jod": 1.5, "tod": 1.5, "badlo": 1.2, "gin": 1.8, "bhar": 2.2, "paani": 3.2}      # how long each takes when there is time; half of it at the least


def samay(chaal: list, shabd: list, t0: float, t1: float) -> list:
    """When each thing of a line happens: [(from, how long)]. What a word tells begins with the word; what has to stand there by then comes before it; nothing begins before the last has ended, and all of it has ended before the line has."""
    out, free = [], t0 + .1
    for c in chaal:
        at = shabd[c["pal"]] if c["pal"] < len(shabd) else t0
        lamba = LAMBA["paani" if c.get("paani") else c["kya"]]
        if c.get("pehle") or c.get("khaali"):                             # an empty stage is filled at once
            lamba = min(lamba, max(lamba / 2, at - .1 - free))
            start = max(free, at - .1 - lamba) if at - free > 3 and c["kya"] != "aana" else free
        else:
            start = max(free, at - .2 + c.get("der", 0))
        out.append([start, lamba])
        free = start + lamba
    end = t1 - .3
    for i in range(len(out) - 1, -1, -1):                                 # what would run over the line's end begins sooner, and goes faster if it must
        if out[i][0] + out[i][1] > end:
            out[i][1] = max(LAMBA["paani" if chaal[i].get("paani") else chaal[i]["kya"]] / 2, min(out[i][1], end - out[i][0]))
            out[i][0] = max(t0, end - out[i][1])
        end = out[i][0]
    return [(round(a, 2), round(b, 2)) for a, b in out]


def for_player(d: dict, sentences: list) -> dict:
    """The world on the film's clock, in the shape a chain's world has for the player: {"g", "film", "jaanch"}. ``sentences`` carry their voice's length ("dur"), the silence after it ("after") and when it says each word."""
    from . import bola_hua
    from .anu_manch import kab, suno
    rows, t, enz = [], 0.0, dict(d["enz"] or {})
    ate = {k: 0.0 if not enz.get(k) or enz[k][0] < d["lines"][0]["n"] else None for k in ("aaye", "naam_kab")}      # the second from which it stands there, and from which it has its name
    used = sorted({c[k] for r in d["lines"] for c in r["chaal"] for k in ("se", "tak") if c[k] is not None} | {r[k] for r in d["lines"] for k in ("se", "tak") if r[k] is not None})
    new = {k: i for i, k in enumerate(used)}
    for r, s in zip(d["lines"], sentences):
        long = float(s["dur"])
        end = t + long + float(s.get("after") if s.get("after") is not None else 0.45)
        pal = [{**{k: v for k, v in p.items() if k != "shabd"}, "t": kab(s["text"], p.get("shabd"), i, len(r["pal"]), t, long)} for i, p in enumerate(r["pal"])]
        for k in ate:
            if ate[k] is None and enz[k][0] <= r["n"]:
                ate[k] = 0.0 if not rows and enz[k][0] == r["n"] and kab(s["text"], enz[k][1], 0, 1, t, long) - t < 1 else kab(s["text"], enz[k][1], 0, 1, t, long) if enz[k][0] == r["n"] else t
        khada = bool(enz) and ate["aaye"] == 0
        when = samay([{**c, "khaali": c["kya"] == "aana" and not khada} for c in r["chaal"]], [p["t"] for p in pal], t, end)
        for p, q in zip(pal, r["pal"]):
            if q.get("enz"):
                p["t0"] = p["t"]                                          # the enzyme is there from its word on; what it does comes after
        chaal = [{"se": None if c["se"] is None else new[c["se"]], "tak": new[c["tak"]], "kya": c["kya"], "t": a, "d": b, **({"paani": True} if c.get("paani") else {})} for c, (a, b) in zip(r["chaal"], when)]
        for c, (a, b) in zip(r["chaal"], when):                           # what is lit in what comes is lit when it has come
            if not c.get("pehle") and c["pal"] < len(pal):
                pal[c["pal"]]["t"] = round(max(pal[c["pal"]]["t"], a + .75 * b), 2)
        rows.append({"n": r["n"], "t0": round(t, 2), "t1": round(end, 2), "se": None if r["se"] is None else new[r["se"]], "chaal": chaal, "pal": pal, "phir": suno(s["text"], [*d["naam"].values(), enz.get("naam")], [*pal, *({"t": x} for c in chaal for x in (c["t"], c["t"] + c["d"]))], t, long)})
        t = end
    scenes = [d["scenes"][k] for k in used]
    kam = [f"line {r['n']}: nothing happens on it, and nothing is lit" for r in rows if not r["chaal"] and not any(set(p) - {"t"} for p in r["pal"])] + [f"line {r['n']}: {x}" for r in d["lines"] for x in r.get("jaanch") or []]
    return {"g": {"duniya": "anu", "cheez": {}, "hisse": [], "manch": {"tasveer": "", "jagah": {}}, "jod": {"scenes": scenes, "naam": d["naam"], "enz": _deh({**enz, "se": KABHI if ate["aaye"] is None else ate["aaye"], "naam_se": KABHI if ate["naam_kab"] is None else ate["naam_kab"]} if enz else None), "rows": rows}}, "film": {"gaanth": [[0.0, 0.0, "anu"], [round(t, 2), round(t, 2), "anu"]], "nazar": [], "naye_naam": {}, "baaki": []}, "jaanch": kam + bola_hua.chup_jod({"rows": rows, "scenes": scenes, "enz": enz}, sentences)}


def _deh(enz: dict | None) -> dict | None:
    """The enzyme's body, made by code: solid, with a pocket in its face."""
    if not enz:
        return None
    from . import pind
    from .chhaya_film import RANG
    rang = next((en for hi, en in RANG if re.search(rf"\b{hi}", enz["rang"].lower())), "purple")
    return {**{k: enz[k] for k in ("se", "naam_se") if k in enz}, "naam": enz["naam"], "tasveer": pind.chitra("jeb", rang if rang in pind.RANG else "purple", enz["naam"], 380)}
