"""The film kit's molecules drawn from their real structures (rule E2, Navin, 28 November 2026: "a molecule a line names
is drawn from its real structure"; Claude's first NADPH demo used three balls and Navin caught it; the RDKit NADPH of
demo r3 passed).

Each molecule of ``molecule_kit.json`` (except the proton and the electron, which are particles) has a SMILES string.
RDKit (BSD-3-Clause, pinned in ``pyproject.toml``) places it in 3D (ETKDG with a fixed seed, then MMFF), the shape is
turned so its longest spread lies across the screen, and it is written as the kit's own parts (``b`` bond, ``a`` atom,
``g`` glow), drawn back to front, so the film player needs no change and no RDKit. Hydrogens are drawn on the small
molecules; on the large ones only the hydrogen that matters (NADPH's) is drawn. The glow stays where the kit put the
idea: ATP's last phosphate, NADPH's extra hydrogen, the sugar ring of G3P and glucose.

``python -m bie.brain.molecule_real`` rewrites the kit's parts (and records each molecule's SMILES and formula); the
result is the same on every run.
"""
from __future__ import annotations

import json
from pathlib import Path

KIT_FILE = Path(__file__).with_name("molecule_kit.json")
SEED = 7
SMILES = {
    "H2O": "O",
    "O2": "O=O",
    "CO2": "O=C=O",
    "Pi": "OP(=O)([O-])[O-]",
    "ATP": "Nc1ncnc2c1ncn2[C@@H]1O[C@H](COP(=O)(O)OP(=O)(O)OP(=O)(O)O)[C@@H](O)[C@H]1O",
    "ADP": "Nc1ncnc2c1ncn2[C@@H]1O[C@H](COP(=O)(O)OP(=O)(O)O)[C@@H](O)[C@H]1O",
    "NADPH": ("NC(=O)C1=CN(C=CC1)[C@@H]2O[C@H](COP(=O)(O)OP(=O)(O)OC[C@H]3O[C@H]([C@H](OP(=O)(O)O)[C@@H]3O)"
              "n4cnc5c(N)ncnc54)[C@@H](O)[C@H]2O"),
    "NADP+": ("NC(=O)c1ccc[n+](c1)[C@@H]2O[C@H](COP(=O)(O)OP(=O)(O)OC[C@H]3O[C@H]([C@H](OP(=O)(O)O)[C@@H]3O)"
              "n4cnc5c(N)ncnc54)[C@@H](O)[C@H]2O"),
    "RuBP": "O=C(COP(=O)(O)O)[C@H](O)[C@H](O)COP(=O)(O)O",
    "3-PGA": "OC(=O)[C@H](O)COP(=O)(O)O",
    "G3P": "O=C[C@H](O)COP(=O)(O)O",
    "glucose": "OC[C@H]1O[C@@H](O)[C@H](O)[C@@H](O)[C@@H]1O",
    "PEP": "C=C(OP(=O)(O)O)C(=O)O",
    "pyruvate": "CC(=O)C(=O)O",
    "OAA": "OC(=O)CC(=O)C(=O)O",
    "malate": "OC(=O)C[C@H](O)C(=O)O",
    # Navin, 14 December 2026 (11.8's game): the bicarbonate PEPcase joins to PEP, and aspartic acid, the other C4 acid
    "HCO3-": "OC(=O)[O-]",
    "aspartate": "N[C@@H](CC(=O)O)C(=O)O",
}
RADIUS = {"H": 0.36, "C": 0.58, "N": 0.56, "O": 0.56, "P": 0.72, "S": 0.72}   # ball radii in angstrom: big balls, so a
#                                                     molecule travelling at actor size reads as its shape, not a scribble
SMALL = 6            # molecules with at most this many heavy atoms are drawn with their hydrogens
SCALE = 0.45         # kit units per angstrom, the same for every molecule, so a phosphate beside ADP is as small as it
#                      really is and their atoms are the same size (a water about 1.2 units across, a 3-carbon acid about
#                      3, NADPH about 7; the old drawings were 1.5 to 5.4)
GROW = 1.2           # balls a little bigger than true ball-and-stick, so a molecule at actor size reads as its shape


def _embed(smiles: str):
    from rdkit import Chem
    from rdkit.Chem import AllChem
    mol = Chem.AddHs(Chem.MolFromSmiles(smiles))
    params = AllChem.ETKDGv3()
    params.randomSeed = SEED
    if AllChem.EmbedMolecule(mol, params) != 0:
        # a long flexible molecule (a fat's three tails) is placed from random coordinates, as RDKit advises; the
        # molecules placed the first way are untouched
        params.useRandomCoords = True
        if AllChem.EmbedMolecule(mol, params) != 0:
            raise ValueError(f"RDKit could not place {smiles!r} in 3D")
    if mol.GetNumAtoms() > 1:
        AllChem.MMFFOptimizeMolecule(mol, maxIters=2000)
    return mol


# long chains drawn flat, the way a book draws them (a zigzag), not as RDKit's folded 3D shape, and a fat (any glycerol
# with three fatty acids) as its three tails side by side from its glycerol (an "E"). 12.6, 21 December 2026: the 3D fat
# was a tangle no learner could read as one glycerol and three fatty acids. A rule of structure, never of names, so it
# holds for a molecule of any chapter: no kit molecule before that day has a chain this long (RuBP's is 11).
FLAT_CHAIN = 12                       # a chain of at least this many atoms outside rings is drawn flat
FAT = "[CH2](OC(=O)[#6])[CH1](OC(=O)[#6])[CH2]OC(=O)[#6]"


def chain(mol) -> int:
    """The longest run of heavy atoms outside rings (a fatty acid's 17, RuBP's 11, ATP's 8)."""
    out = [a.GetIdx() for a in mol.GetAtoms() if a.GetSymbol() != "H" and not a.IsInRing()]
    near = {i: [x.GetIdx() for x in mol.GetAtomWithIdx(i).GetNeighbors()
                if x.GetSymbol() != "H" and not x.IsInRing()] for i in out}
    best = 0
    for start in [i for i in out if len(near[i]) <= 1]:
        stack = [(start, frozenset([start]))]
        while stack:
            here, seen = stack.pop()
            best = max(best, len(seen))
            stack += [(j, seen | {j}) for j in near[here] if j not in seen]
    return best


def flat(mol) -> bool:
    return chain(mol) >= FLAT_CHAIN


def _flat(mol):
    """The heavy atoms' [x, y, 0] of a molecule drawn flat: RDKit's 2D depiction, and for a fat its three tails laid
    side by side from the glycerol's three carbons."""
    from rdkit import Chem
    from rdkit.Chem import rdDepictor
    heavy = [a.GetIdx() for a in mol.GetAtoms() if a.GetSymbol() != "H"]
    match = mol.GetSubstructMatch(Chem.MolFromSmarts(FAT))
    if not match:
        bare = Chem_without_h(mol)
        rdDepictor.SetPreferCoordGen(True)
        rdDepictor.Compute2DCoords(bare)
        pos = bare.GetConformer().GetPositions()
        return {i: [float(pos[k][0]), float(pos[k][1]), 0.0] for k, i in enumerate(heavy)}
    glycerol = sorted(match[i] for i in (0, 5, 10))         # the three glycerol carbons of the SMARTS
    out, row_gap, bond = {}, 2.9, 1.25
    for r, g in enumerate(glycerol):
        y = (r - 1) * row_gap
        out[g] = [0.0, y, 0.0]
        ester_o = next(x for x in mol.GetAtomWithIdx(g).GetNeighbors() if x.GetSymbol() == "O")
        out[ester_o.GetIdx()] = [1.2, y, 0.0]
        prev, here, k = g, ester_o.GetIdx(), 0
        while True:
            nxt = [x for x in mol.GetAtomWithIdx(here).GetNeighbors()
                   if x.GetSymbol() == "C" and x.GetIdx() != prev and x.GetIdx() not in out]
            if not nxt:
                break
            k += 1
            c = nxt[0]
            out[c.GetIdx()] = [1.2 + bond * k, y + (0.45 if k % 2 == 0 else 0.0), 0.0]
            for o in c.GetNeighbors():                      # the carbonyl oxygen, above its carbon
                if o.GetSymbol() == "O" and o.GetDegree() == 1:
                    out[o.GetIdx()] = [1.2 + bond * k, y - 1.1, 0.0]
            prev, here = here, c.GetIdx()
    for i in heavy:                                         # anything else on a fat (rare): RDKit's own place
        out.setdefault(i, [0.0, 0.0, 0.0])
    return out


def Chem_without_h(mol):
    from rdkit import Chem
    return Chem.RemoveHs(mol)


def _turned(points):
    """The points centred and turned so the longest spread runs across (x), the next one up and down (y)."""
    import numpy as np
    p = np.asarray(points, dtype=float)
    p = p - p.mean(0)
    if len(p) < 2:
        return p
    _, _, vt = np.linalg.svd(p, full_matrices=False)
    q = p @ vt.T
    if q.shape[1] < 3:
        q = np.pad(q, ((0, 0), (0, 3 - q.shape[1])))
    return q


def glow_atoms(name: str, mol) -> list:
    """The atoms the kit's glow sits on: ATP's last phosphorus, NADPH's extra hydrogen (on the ring carbon opposite the
    ring nitrogen), the ring oxygen of a sugar (G3P has no ring: its carbon chain's middle)."""
    from rdkit import Chem
    if name == "ATP":
        phosphorus = [a.GetIdx() for a in mol.GetAtoms() if a.GetSymbol() == "P"]
        ring_o = [a.GetIdx() for a in mol.GetAtoms() if a.GetSymbol() == "O" and a.IsInRing()]
        far = Chem.GetDistanceMatrix(mol)
        return [max(phosphorus, key=lambda i: far[i][ring_o[0]])] if phosphorus and ring_o else []
    if name == "NADPH":
        for ring in mol.GetRingInfo().AtomRings():
            n = [i for i in ring if mol.GetAtomWithIdx(i).GetSymbol() == "N"]
            if len(ring) == 6 and n and not mol.GetAtomWithIdx(n[0]).GetIsAromatic():
                k = ring.index(n[0])
                c4 = mol.GetAtomWithIdx(ring[(k + 3) % 6])
                hs = [x.GetIdx() for x in c4.GetNeighbors() if x.GetSymbol() == "H"]
                return hs[:1]
        return []
    if name == "glucose":
        return [a.GetIdx() for a in mol.GetAtoms() if a.GetSymbol() == "O" and a.IsInRing()][:1]
    if name == "G3P":
        carbons = [a.GetIdx() for a in mol.GetAtoms() if a.GetSymbol() == "C"]
        return carbons[1:2]
    return []


def parts(name: str) -> dict:
    """One kit molecule as kit parts: {"parts": [...], "smiles", "formula"}; the parts drawn back to front."""
    return drawing(SMILES[name], name)


def drawing(smiles: str, name: str = "") -> dict:
    """Any molecule from its SMILES as kit parts, the same way as the kit's own (a chhaya's molecule of any chapter, 21
    December 2026): {"parts": [...], "smiles", "formula", "drawn_from"}. ``name`` is a kit name only for the kit's own
    glows (ATP's last phosphate ...); a long chain is drawn flat."""
    from rdkit.Chem.rdMolDescriptors import CalcMolFormula
    mol = _embed(smiles)
    heavy = sum(a.GetSymbol() != "H" for a in mol.GetAtoms())
    glows = glow_atoms(name, mol)
    keep = [a.GetIdx() for a in mol.GetAtoms()
            if a.GetSymbol() != "H" or heavy <= SMALL or a.GetIdx() in glows]
    lying = flat(mol)
    if lying:
        import numpy as np
        laid = _flat(mol)
        keep = [i for i in keep if i in laid]
        where = np.asarray([laid[i] for i in keep], dtype=float)
        where = where - where.mean(0)
        if not mol.GetSubstructMatch(_fat()):
            where = _turned(where)
    else:
        where = _turned(mol.GetConformer().GetPositions()[keep])
    scale, grow = SCALE, GROW
    at = {i: (round(float(x) * scale, 3), round(float(y) * scale, 3), float(z)) for i, (x, y, z) in zip(keep, where)}
    items = []
    for bond in mol.GetBonds():
        i, j = bond.GetBeginAtomIdx(), bond.GetEndAtomIdx()
        if i in at and j in at:
            items.append(((at[i][2] + at[j][2]) / 2 - 0.01, ["b", at[i][0], at[i][1], at[j][0], at[j][1]]))
    depth = [at[i][2] for i in keep]
    low, high = min(depth), max(depth)
    for i in keep:
        symbol = mol.GetAtomWithIdx(i).GetSymbol()
        near = 0.88 + 0.24 * ((at[i][2] - low) / (high - low) if high > low else 0.5)     # nearer atoms a little bigger
        radius = round(max(0.16, RADIUS.get(symbol, 0.56) * scale * grow) * near, 3)
        items.append((at[i][2], ["a", symbol, at[i][0], at[i][1], radius]))
    for i in glows:
        symbol = mol.GetAtomWithIdx(i).GetSymbol()
        items.append((at[i][2] + 0.02, ["g", at[i][0], at[i][1], 0.8 if name in ("glucose", "G3P") else 0.65,
                                        "S" if name in ("glucose", "G3P") else symbol]))
    items.sort(key=lambda item: item[0])
    how = "RDKit 2D depiction, laid flat (a long chain)" if lying else "RDKit ETKDGv3 (seed 7) + MMFF, longest spread across"
    return {"parts": [part for _, part in items], "smiles": smiles, "formula": CalcMolFormula(mol), "drawn_from": how}


def _fat():
    from rdkit import Chem
    return Chem.MolFromSmarts(FAT)


def canonical(smiles: str) -> str:
    """One spelling of a molecule (RDKit's canonical SMILES, without charges' and stereo's differences counted twice),
    or "" when it cannot be read: a chhaya's "Pyruvic acid" and the kit's pyruvate meet by structure, not by name."""
    try:
        from rdkit import Chem
        from rdkit.Chem.MolStandardize import rdMolStandardize
        mol = Chem.MolFromSmiles(str(smiles or ""))
        if mol is None:
            return ""
        mol = rdMolStandardize.Uncharger().uncharge(mol)
        return Chem.MolToSmiles(mol, isomericSmiles=False)
    except Exception:
        return ""


def rewrite(kit_file: Path = KIT_FILE) -> dict:
    """The kit with every molecule that has a SMILES drawn from its real structure; returns the new kit."""
    kit = json.loads(kit_file.read_text(encoding="utf-8"))
    for name in kit["molecules"]:
        if name in SMILES:
            kit["molecules"][name].update(parts(name))
    kit["about"] = kit["about"].split(" Real structures:")[0] + (
        " Real structures: every molecule with a smiles is drawn from it by bie/brain/molecule_real.py (RDKit 3D, its "
        "longest spread across, back to front; rule E2, Navin, 28 November 2026); the proton and the electron are "
        "particles.")
    kit_file.write_text(json.dumps(kit, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return kit


if __name__ == "__main__":
    made = rewrite()
    print({n: len(m["parts"]) for n, m in made["molecules"].items()})
