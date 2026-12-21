"""The hisaab of a chhaya: what a line breaks or joins, written by BIE's writer in a fixed form, and the molecules it
names, written as their real structure (SMILES), so that BIE's code draws and checks any molecule of any chapter without a
list made by hand (Navin, 21 December 2026, 19:55 and 20:00: "video dar video kaam kru hai na yaar ... ek video perfect ban
gayi phir agli video par sab fail"; "jaise hi dusra subject ya chapter aayega sab fail hai").

Why: 12.6's chhaya said plainly "fat molecule toota: ek glycerol, teen fatty acid alag", but BIE's film code read the
badlaav's Hindi through its own tables of names, which knew water and the molecules of chapter 11 only, so 21 lines got
a pair of scissors. Understanding a line is the writer's work (it understood 12.6 on its first try); drawing and checking
is the code's. The writer now gives, beside its badlaav:

* in the vastu-kosh, for a thing that is a real molecule: ``smiles`` (the whole molecule; for a class, one real member:
  a fatty acid as palmitic acid, a protein as a short peptide) and ``sutra`` (its formula, as the book writes it);
* on a line whose kriya is judna, tootna or roop badalna: ``hisaab`` = {"pehle": {name: count}, "baad": {name: count}}
  with vastu-kosh names (a list of them when the line makes two changes); a count is a whole number, or "kai" only where
  the book gives none.

The code checks: the SMILES is a molecule RDKit can read; its heavy atoms are the sutra's (hydrogen and charge are left
out, since a book writes an acid both ways); and, when every thing of a hisaab has a SMILES and a number, carbon before
equals carbon after (a fat's 51 carbons are its glycerol's 3 and three fatty acids' 48). Water and phosphate carry no
carbon, so the hisaab may leave them out; whatever carries carbon in or out (CO₂, CoA) must be named.

RDKit (BSD-3-Clause, pinned in ``pyproject.toml``) is on the machines that make films; where it is missing the structure
checks are skipped, never failed.
"""
from __future__ import annotations

import re

KRIYA = ("judna", "tootna", "roop badalna")       # the kriyas whose lines carry a hisaab when they name a molecule
HEAVY = ("C", "N", "O", "P", "S")                  # the elements a sutra and its SMILES must agree on
MANY = "kai"


def _rdkit():
    try:
        from rdkit import Chem, RDLogger
        RDLogger.DisableLog("rdApp.*")
        return Chem
    except Exception:                               # no RDKit on this machine: the structure checks are skipped
        return None


def molecule(smiles: str):
    """The RDKit molecule of a SMILES, or None (bad SMILES, or no RDKit)."""
    chem = _rdkit()
    if chem is None or not str(smiles or "").strip():
        return None
    try:
        return chem.MolFromSmiles(str(smiles).strip())
    except Exception:
        return None


def atoms(smiles: str) -> dict:
    """{element: count} of a SMILES's atoms, hydrogens included; {} when it cannot be read."""
    mol = molecule(smiles)
    if mol is None:
        return {}
    out = {}
    for atom in mol.GetAtoms():
        out[atom.GetSymbol()] = out.get(atom.GetSymbol(), 0) + 1
        h = atom.GetTotalNumHs()
        if h:
            out["H"] = out.get("H", 0) + h
    return out


def formula_atoms(sutra: str) -> dict:
    """{element: count} of a formula as a book writes it ("C3H8O3", "C₁₆H₃₂O₂", "CH3(CH2)14COOH", "HPO₄²⁻"), read by the
    ledger engine (``bie.brain.hisaab.atoms``) after a charge at its end is dropped; {} when it is not a formula."""
    from . import hisaab
    text = re.sub(r"[\s]", "", str(sutra or ""))
    text = re.sub(r"[⁰¹²³⁴⁵⁶⁷⁸⁹]*[⁺⁻]+$", "", text)
    text = re.sub(r"\^?\d*[+\-]+$", "", text)
    try:
        return dict(hisaab.atoms(text))
    except Exception:
        return {}


def carbon(smiles: str) -> int:
    return atoms(smiles).get("C", 0)


def _key(name) -> str:
    return re.sub(r"\s+", " ", str(name or "").strip().lower())


def named(kosh: list) -> dict:
    """{vastu-kosh name: SMILES} for the names OPSIN, the IUPAC name reader BIE already has (``bie.brain.rasayan``, books
    register R6, 16 December 2026), reads as one molecule: "Glycerol", "Pyruvic acid", "Citric acid", "Acetyl CoA"; a
    name in Hinglish ("Fat molecule") or one OPSIN reads as two pieces is left out. {} without Java or the jar."""
    from . import rasayan
    if rasayan.available():
        return {}
    names = {}
    for thing in kosh or []:
        name = str(thing.get("naam") or "").strip()
        if name and str(thing.get("smiles") or "").strip():
            names[name] = re.sub(r"(?i)\s+(molecule|ka molecule|anu)$", "", name)
    try:
        read = rasayan.smiles(sorted(set(names.values())))
    except Exception:                               # the reader is a second opinion; its failure checks nothing
        return {}
    return {name: read.get(plain, "") for name, plain in names.items() if read.get(plain) and "." not in read[plain]}


def kosh_problems(kosh: list) -> list:
    """Every way the vastu-kosh's molecules are wrong: a SMILES RDKit cannot read, one whose heavy atoms are not its
    sutra's, or one whose carbons are not those of the molecule its name is (when OPSIN reads the name: a second opinion
    on a smiles and sutra that agree with each other but not with the name). Nothing when RDKit is missing."""
    if _rdkit() is None:
        return []
    out = []
    by_name = named(kosh)
    for name, smiles in by_name.items():
        thing = next(t for t in kosh if str(t.get("naam") or "").strip() == name)
        mine, theirs = carbon(thing.get("smiles")), carbon(smiles)
        if molecule(thing.get("smiles")) is not None and theirs and mine != theirs:
            out.append(f"vastu_kosh {name}: the name is a molecule of {theirs} carbons (read by OPSIN), the smiles has "
                       f"{mine}; write the smiles of {name}")
    for thing in kosh or []:
        smiles = str(thing.get("smiles") or "").strip()
        name = thing.get("naam") or "?"
        if not smiles:
            if str(thing.get("sutra") or "").strip():
                out.append(f"vastu_kosh {name}: sutra without smiles; write the molecule's smiles too")
            continue
        if molecule(smiles) is None:
            out.append(f"vastu_kosh {name}: smiles {smiles!r} is not a molecule RDKit can read")
            continue
        sutra = str(thing.get("sutra") or "").strip()
        if not sutra:
            out.append(f"vastu_kosh {name}: smiles without sutra; write its formula (C3H8O3) so BIE can check the smiles")
            continue
        want = formula_atoms(sutra)
        if not want:
            out.append(f"vastu_kosh {name}: sutra {sutra!r} is not a formula BIE can read (write it like C3H8O3)")
            continue
        got = atoms(smiles)
        diff = [e for e in HEAVY if got.get(e, 0) != want.get(e, 0)]
        if diff:
            say = ", ".join(f"{e} {got.get(e, 0)} in the smiles, {want.get(e, 0)} in the sutra" for e in diff)
            out.append(f"vastu_kosh {name}: smiles and sutra disagree ({say})")
    return out


def counts(side) -> dict:
    """{name: count} of one side of a hisaab, as written ({name: n} or [[name, n], ...] or [name, ...])."""
    if isinstance(side, dict):
        return {str(k): v for k, v in side.items()}
    if isinstance(side, str):
        return {side: 1} if side.strip() else {}
    if not isinstance(side, (list, tuple)):
        return {}
    out = {}
    for item in side:
        if isinstance(item, (list, tuple)) and item:
            out[str(item[0])] = item[1] if len(item) > 1 else 1
        elif isinstance(item, str):
            out[item] = 1
    return out


def number(count) -> int:
    """A count as a number: 3 for 3 or "3" or "teen"; 0 for "kai" or anything else."""
    if isinstance(count, bool):
        return 0
    if isinstance(count, int):
        return count
    words = {"ek": 1, "do": 2, "teen": 3, "chaar": 4, "char": 4, "paanch": 5, "chhe": 6, "saat": 7, "aath": 8}
    text = str(count or "").strip().lower()
    if text.isdigit():
        return int(text)
    return words.get(text, 0)


def changes(row: dict) -> list:
    """A line's hisaab as a list of changes ({"pehle", "baad"} each): a line with two changes ("fat ka tukda ab acetyl
    CoA; protein ka tukda ab pyruvic acid") writes a list, each balanced on its own."""
    h = row.get("hisaab")
    if h in (None, "", {}, []):
        return []
    return list(h) if isinstance(h, list) else [h]


def line_problems(row: dict, kosh: list) -> list:
    """Every way one line's hisaab is wrong: its form, names that are not in the vastu-kosh, counts that are not whole
    numbers (or "kai"), and carbon before and after that do not agree; each change of a list on its own."""
    out = []
    for h in changes(row)[:4]:
        out += _change_problems(h, kosh)
    if len(changes(row)) > 4:
        out.append("hisaab: at most four changes in one line")
    return out


def _change_problems(h, kosh: list) -> list:
    if not isinstance(h, dict) or not counts(h.get("pehle")) or not counts(h.get("baad")):
        return ['hisaab must be {"pehle": {name: count}, "baad": {name: count}} (or a list of them), both sides filled']
    by_name = {_key(t.get("naam")): t for t in kosh or []}
    out, sides = [], {}
    for side in ("pehle", "baad"):
        sides[side] = counts(h.get(side))
        for name, count in sides[side].items():
            if _key(name) not in by_name:
                out.append(f"hisaab {side}: {name!r} is not in the vastu-kosh")
            if not number(count) and str(count).strip().lower() != MANY:
                out.append(f"hisaab {side}: {name!r} count {count!r} must be a whole number, or \"kai\"")
            elif number(count) > 99:
                out.append(f"hisaab {side}: {name!r} count {count} is more than 99")
    if out or _rdkit() is None:
        return out
    things = [by_name[_key(n)] for side in sides.values() for n in side]
    if all(str(t.get("smiles") or "").strip() for t in things) and \
            all(number(c) for side in sides.values() for c in side.values()):
        c = {side: sum(carbon(by_name[_key(n)]["smiles"]) * number(k) for n, k in sides[side].items())
             for side in sides}
        if c["pehle"] != c["baad"]:
            out.append(f"hisaab: carbon pehle {c['pehle']}, baad {c['baad']}; fix a count, or name what carries carbon "
                       f"in or out (CO2, CoA)")
    return out


def needs_hisaab(row: dict, kosh: list) -> bool:
    """A line that judna, tootna or roop badalna does to a thing that has a SMILES must carry a hisaab."""
    if row.get("kriya") not in KRIYA:
        return False
    by_name = {_key(t.get("naam")): t for t in kosh or []}
    return any(str((by_name.get(_key(c)) or {}).get("smiles") or "").strip() for c in row.get("cheezein") or [])
