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
        raise ValueError(f"RDKit could not place {smiles!r} in 3D")
    if mol.GetNumAtoms() > 1:
        AllChem.MMFFOptimizeMolecule(mol, maxIters=2000)
    return mol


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
        chain = [a.GetIdx() for a in mol.GetAtoms() if a.GetSymbol() == "C"]
        return chain[1:2]
    return []


def parts(name: str) -> dict:
    """One molecule as kit parts: {"parts": [...], "smiles", "formula"}; the parts drawn back to front."""
    from rdkit.Chem.rdMolDescriptors import CalcMolFormula
    smiles = SMILES[name]
    mol = _embed(smiles)
    heavy = sum(a.GetSymbol() != "H" for a in mol.GetAtoms())
    glows = glow_atoms(name, mol)
    keep = [a.GetIdx() for a in mol.GetAtoms()
            if a.GetSymbol() != "H" or heavy <= SMALL or a.GetIdx() in glows]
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
    return {"parts": [part for _, part in items], "smiles": smiles,
            "formula": CalcMolFormula(mol), "drawn_from": "RDKit ETKDGv3 (seed 7) + MMFF, longest spread across"}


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
