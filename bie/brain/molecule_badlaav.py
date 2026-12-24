"""Badlaav: what changes when one molecule becomes another, atom by atom (Navin, 24 December 2026, 08:05, on 12.6's
amino acids: "Usko apni aankhon se samajh aaye ki kya badla, kya bacha, kaise badla aur alag molecules alag jagah kyun
pahunchte hain").

The films drew a change of one molecule into another as a swap: alanine went into a flash and pyruvic acid came out of
it (``chhaya_film.reaction``), so nothing showed that the three carbons stayed and only the amino group went. The films
Navin passed showed the change itself: water breaking into its own H, H and O, the hydrogen's electron leaving and its
proton staying. Here the same is worked out for any two molecules, from their structures alone:

- ``milan``: the atoms both share (RDKit's maximum common substructure on the heavy atoms, elements and bond orders
  alike), the atoms that go and the atoms that come, hydrogens included (a kept carbon that holds fewer hydrogens after
  gives the rest away), each going or coming group named by its formula ("NH₂", "O") and the kept carbons in chain
  order, so a film can number them 1, 2, 3;
- ``jodi``: both molecules as kit drawings whose atoms carry ids, the second laid on the first (kept atoms at the same
  place), so the player can move only what changes (``studio_player.html``, ``badle``);
- ``bina_amino`` and ``pehchaan_ek``: the molecule an amino acid leaves when its amino group goes (the alpha carbon's
  NH₂ becomes C=O), and whether two structures are one molecule, so where a skeleton enters the pathway is decided by
  chemistry, not by a picture's guess.

It holds for any chapter and any subject with structures (digestion, a chemistry reaction, DNA's bases). No AI is asked.
"""
from __future__ import annotations

import functools
from collections import Counter

SHARE = 0.6        # two molecules are one changed into the other when they keep at least this share of the smaller's
#                    heavy atoms (alanine and pyruvic acid keep 5 of 6; NADP⁺ and ATP keep far less of each other)
SMALL = 6          # as the kit (molecule_real.SMALL): a molecule this small is drawn with all its hydrogens
SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")


def _mol(smiles: str):
    from rdkit import Chem
    mol = Chem.MolFromSmiles(str(smiles or ""))
    if mol is None:
        raise ValueError(f"not a structure: {smiles!r}")
    return mol


@functools.lru_cache(maxsize=256)
def _common(a_smiles: str, b_smiles: str) -> tuple:
    """((index in a, index in b), ...) of the heavy atoms both share, the largest such part."""
    from rdkit import Chem
    from rdkit.Chem import rdFMCS
    a, b = _mol(a_smiles), _mol(b_smiles)
    found = rdFMCS.FindMCS([a, b], atomCompare=rdFMCS.AtomCompare.CompareElements,
                           bondCompare=rdFMCS.BondCompare.CompareOrderExact, ringMatchesRingOnly=True,
                           completeRingsOnly=True, timeout=5)
    if not found.numAtoms:
        return ()
    core = Chem.MolFromSmarts(found.smartsString)
    hit_a = a.GetSubstructMatch(core)
    hits_b = b.GetSubstructMatches(core, uniquify=False, maxMatches=500)
    if not hit_a or not hits_b:
        return ()

    def cost(hit_b) -> int:
        # a symmetric core fits either way round (glutamic acid's HOOC-C-C-C-COOH): the right way keeps each atom's
        # hydrogens and neighbours, so the alpha carbon that loses NH₂ is the one that takes the O (job 12.6c, 24
        # December 2026: the first way put α-ketoglutaric acid's C=O at the far end of the chain)
        return sum(abs(a.GetAtomWithIdx(i).GetTotalNumHs() - b.GetAtomWithIdx(j).GetTotalNumHs())
                   + abs(a.GetAtomWithIdx(i).GetDegree() - b.GetAtomWithIdx(j).GetDegree())
                   for i, j in zip(hit_a, hit_b))
    return tuple(zip(hit_a, min(hits_b, key=cost)))


def label(symbols) -> str:
    """A group's formula as a learner reads it: carbon first, then hydrogen, then the rest ("NH₂", "O", "CO₂")."""
    n = Counter(symbols)
    if n.get("P") == 1 and n.get("O", 0) >= 3 and set(n) <= {"P", "O", "H"}:
        return "phosphate"                 # what the book calls it (Pi), not "O₃PH₂"
    order = [e for e in ("C", "H") if e in n] + sorted(e for e in n if e not in ("C", "H"))
    if "C" not in n:                       # no carbon: the heavy atom first ("NH₂", "OH"), hydrogen after
        order = sorted(e for e in n if e != "H") + (["H"] if "H" in n else [])
    return "".join(e + (str(n[e]).translate(SUB) if n[e] > 1 else "") for e in order)


def _groups(mol, atoms: set) -> list:
    """The atoms of ``atoms`` as groups that hang together (an NH₂ is one group, a lone hydrogen another)."""
    left, out = set(atoms), []
    while left:
        start = left.pop()
        group, stack = {start}, [start]
        while stack:
            here = stack.pop()
            for x in mol.GetAtomWithIdx(here).GetNeighbors():
                if x.GetIdx() in left:
                    left.discard(x.GetIdx())
                    group.add(x.GetIdx())
                    stack.append(x.GetIdx())
        out.append(sorted(group))
    return sorted(out, key=lambda g: (-len(g), g))


def _hydrogens(mol, i: int) -> list:
    return [x.GetIdx() for x in mol.GetAtomWithIdx(i).GetNeighbors() if x.GetSymbol() == "H"]


def _chain_order(mol, carbons: list) -> list:
    """The kept carbons in the order of their chain, from an end, so "1, 2, 3" runs along the skeleton."""
    if len(carbons) <= 1:
        return list(carbons)
    near = {i: [x.GetIdx() for x in mol.GetAtomWithIdx(i).GetNeighbors() if x.GetIdx() in carbons] for i in carbons}
    ends = [i for i in carbons if len(near[i]) <= 1] or carbons[:1]
    best = []
    for start in ends:
        stack = [[start]]
        while stack:
            path = stack.pop()
            if len(path) > len(best):
                best = path
            stack += [path + [j] for j in near[path[-1]] if j not in path]
    return best + [c for c in carbons if c not in best]


def milan(a_smiles: str, b_smiles: str) -> dict:
    """What stays, goes and comes when molecule a becomes molecule b (both with their hydrogens):
    {"kept": [(i in a, i in b), ...], "gone": [[i in a, ...], ...], "came": [[i in b, ...], ...], "gone_names": ["NH₂",
    "H"], "came_names": ["O"], "carbons": [i in a, ...] (kept, in chain order), "share": kept heavy / smaller's heavy,
    "saath": True when b is a changed into it (``SHARE``) and something heavy goes or comes}."""
    from rdkit import Chem
    a, b = Chem.AddHs(_mol(a_smiles)), Chem.AddHs(_mol(b_smiles))
    heavy = _common(a_smiles, b_smiles)          # heavy-atom indices are the same with hydrogens added (they go last)
    kept = list(heavy)
    for ia, ib in heavy:                         # a kept atom's hydrogens: as many as both hold stay
        ha, hb = _hydrogens(a, ia), _hydrogens(b, ib)
        kept += list(zip(ha, hb))
    in_a, in_b = {i for i, _ in kept}, {j for _, j in kept}
    gone = _groups(a, {x.GetIdx() for x in a.GetAtoms()} - in_a)
    came = _groups(b, {x.GetIdx() for x in b.GetAtoms()} - in_b)
    heavy_a = sum(x.GetSymbol() != "H" for x in a.GetAtoms())
    heavy_b = sum(x.GetSymbol() != "H" for x in b.GetAtoms())
    share = len(heavy) / max(1, min(heavy_a, heavy_b))
    changed = sum(a.GetAtomWithIdx(i).GetSymbol() != "H" for g in gone for i in g) + \
        sum(b.GetAtomWithIdx(i).GetSymbol() != "H" for g in came for i in g)
    carbons = _chain_order(a, [i for i, _ in heavy if a.GetAtomWithIdx(i).GetSymbol() == "C"])
    # a group swapped on a kept skeleton, not a ring rebuilt: NADP⁺ to NADPH changes no heavy atom (its hydrogen
    # comes), and a ring drawn anew would read as atoms flying off and back
    small = 0 < changed <= max(4, len(heavy) // 2)
    # the same atoms going and coming is a molecule rearranged (DHAP and PGAL), not a group swapped: no group leaves
    gone_atoms = Counter(a.GetAtomWithIdx(i).GetSymbol() for g in gone for i in g)
    came_atoms = Counter(b.GetAtomWithIdx(i).GetSymbol() for g in came for i in g)
    small = small and gone_atoms != came_atoms
    return {"kept": kept, "gone": gone, "came": came,
            "gone_names": [label(a.GetAtomWithIdx(i).GetSymbol() for i in g) for g in gone],
            "came_names": [label(b.GetAtomWithIdx(i).GetSymbol() for i in g) for g in came],
            "carbons": carbons, "share": round(share, 3), "saath": bool(heavy) and share >= SHARE and small}


def saath(a_smiles: str, b_smiles: str) -> bool:
    """True when b is a with a group changed: the change a film shows atom by atom (``milan``'s "saath")."""
    try:
        return milan(a_smiles, b_smiles)["saath"]
    except Exception:
        return False


def _placed_3d(mol, seed: int = 7, fixed: dict | None = None):
    """3D places of a molecule with hydrogens (ETKDG, the kit's seed), the atoms of ``fixed`` held where given."""
    from rdkit.Chem import AllChem
    from rdkit.Geometry import Point3D
    params = AllChem.ETKDGv3()
    params.randomSeed = seed
    if fixed:
        params.SetCoordMap({i: Point3D(*xyz) for i, xyz in fixed.items()})
    if AllChem.EmbedMolecule(mol, params) != 0:
        params.useRandomCoords = True
        if AllChem.EmbedMolecule(mol, params) != 0:
            raise ValueError("RDKit could not place the molecule in 3D")
    if not fixed and mol.GetNumAtoms() > 1:
        AllChem.MMFFOptimizeMolecule(mol, maxIters=2000)
    return mol


def jodi(a_smiles: str, b_smiles: str) -> dict:
    """Both molecules as kit drawings whose parts carry ids, b laid on a: {"a": {"parts", "formula"}, "b": {...},
    "gone": [{"ids", "label"}], "came": [{"ids", "label"}], "carbons": [ids], "share"}. An atom part is
    ["a", element, x, y, r, id] and a bond ["b", x1, y1, x2, y2, id1, id2, order]: a kept atom has the same id ("k3")
    and the same place in both, an atom that goes is "g…" (only in a), one that comes "c…" (only in b). The old
    player draws them as any kit molecule (it reads the first five fields).

    Drawn flat, the way a book draws a structure (RDKit's 2D depiction, b laid on a's kept atoms): in the 3D drawing of
    the kit a molecule seen from one side hides one atom behind another, and the O that comes to aspartic acid's alpha
    carbon sat on its first carbon (12.6c, 24 December 2026). Flat, the O stands where the N stood."""
    from rdkit import Chem
    from rdkit.Chem import rdDepictor
    from rdkit.Chem.rdMolDescriptors import CalcMolFormula
    from . import molecule_real
    m = milan(a_smiles, b_smiles)
    a, b = Chem.AddHs(_mol(a_smiles)), Chem.AddHs(_mol(b_smiles))
    rdDepictor.SetPreferCoordGen(True)
    rdDepictor.Compute2DCoords(a)
    heavy_pairs = [(i, j) for i, j in m["kept"] if a.GetAtomWithIdx(i).GetSymbol() != "H"]
    rdDepictor.GenerateDepictionMatching2DStructure(b, a, atomMap=[(j, i) for i, j in heavy_pairs])
    import numpy as np
    pos_a, pos_b = a.GetConformer().GetPositions(), b.GetConformer().GetPositions()
    # b laid on a by its kept atoms (a rigid fit), then every kept atom exactly where a has it: nothing that stays moves
    src = np.asarray([pos_b[j][:2] for _, j in heavy_pairs]); dst = np.asarray([pos_a[i][:2] for i, _ in heavy_pairs])
    if len(src) >= 2:
        sc, dc = src.mean(0), dst.mean(0)
        u, _, vt = np.linalg.svd((src - sc).T @ (dst - dc))
        turn = (u @ vt).T
        if np.linalg.det(turn) < 0:
            vt[-1] *= -1
            turn = (u @ vt).T
        pos_b[:, :2] = (pos_b[:, :2] - sc) @ turn.T + dc
    for i, j in m["kept"]:
        pos_b[j] = pos_a[i]
    # a group that comes onto the kept atom a group left takes that group's place: the O where the N stood
    for came_group in m["came"]:
        for j in came_group:
            anchor = next((x.GetIdx() for x in b.GetAtomWithIdx(j).GetNeighbors() if x.GetIdx() not in came_group), None)
            if anchor is None:
                continue
            i_anchor = next((i for i, jj in m["kept"] if jj == anchor), None)
            left = next((x.GetIdx() for x in a.GetAtomWithIdx(i_anchor).GetNeighbors()
                         if i_anchor is not None and any(x.GetIdx() in g for g in m["gone"])
                         and x.GetSymbol() != "H"), None) if i_anchor is not None else None
            if left is not None and b.GetAtomWithIdx(j).GetSymbol() != "H":
                shift = pos_a[left] - pos_b[j]
                for jj in came_group:
                    pos_b[jj] = pos_b[jj] + shift
            break

    ids_a, ids_b = {}, {}
    for k, (i, j) in enumerate(m["kept"]):
        ids_a[i] = ids_b[j] = f"k{k}"
    for k, i in enumerate(i for g in m["gone"] for i in g):
        ids_a[i] = f"g{k}"
    for k, j in enumerate(j for g in m["came"] for j in g):
        ids_b[j] = f"c{k}"
    heavy_n = max(sum(x.GetSymbol() != "H" for x in mol.GetAtoms()) for mol in (a, b))
    changing_a = {i for g in m["gone"] for i in g}
    changing_b = {j for g in m["came"] for j in g}

    def shown(mol, changing: set) -> list:
        """The atoms drawn: every heavy atom; hydrogens on a small molecule, and those of the changing groups and of
        the kept atoms beside them (alanine's NH₂ with its two hydrogens, and the alpha carbon's one)."""
        near = {x.GetIdx() for i in changing for x in mol.GetAtomWithIdx(i).GetNeighbors()}
        out = []
        for x in mol.GetAtoms():
            i = x.GetIdx()
            if x.GetSymbol() != "H" or heavy_n <= SMALL or i in changing:
                out.append(i)
            elif any(n.GetIdx() in near | changing for n in x.GetNeighbors()):
                out.append(i)
        return out

    keep_a, keep_b = shown(a, changing_a), shown(b, changing_b)
    centre = pos_a[keep_a][:, :2].mean(0)
    r3 = lambda v: round(float(v), 3)

    def drawing(mol, pos, keep, ids) -> dict:
        # y down on the screen, as the kit's; a book's depiction scaled to the kit's atoms
        at = {i: ((pos[i][0] - centre[0]) * molecule_real.SCALE, -(pos[i][1] - centre[1]) * molecule_real.SCALE) for i in keep}
        bonds, atoms = [], []
        for bond in mol.GetBonds():
            i, j = bond.GetBeginAtomIdx(), bond.GetEndAtomIdx()
            if i in at and j in at:
                order = 2 if bond.GetBondType() == Chem.BondType.DOUBLE else 3 if bond.GetBondType() == Chem.BondType.TRIPLE else 1
                bonds.append(["b", r3(at[i][0]), r3(at[i][1]), r3(at[j][0]), r3(at[j][1]), ids[i], ids[j], order])
        for i in keep:
            symbol = mol.GetAtomWithIdx(i).GetSymbol()
            radius = r3(max(0.16, molecule_real.RADIUS.get(symbol, 0.56) * molecule_real.SCALE * molecule_real.GROW))
            atoms.append(["a", symbol, r3(at[i][0]), r3(at[i][1]), radius, ids[i]])
        return {"parts": bonds + sorted(atoms, key=lambda q: q[1] != "H"), "formula": CalcMolFormula(mol)}

    da, db = drawing(a, pos_a, keep_a, ids_a), drawing(b, pos_b, keep_b, ids_b)
    drawn_a = {p[5] for p in da["parts"] if p[0] == "a"}
    drawn_b = {p[5] for p in db["parts"] if p[0] == "a"}

    def side(mol, ids, group) -> list:
        """The way out from a group to the kept atom it hangs on, [dx, dy] of length 1 (screen's y down)."""
        pos = pos_a if mol is a else pos_b
        for i in group:
            for x in mol.GetAtomWithIdx(i).GetNeighbors():
                if x.GetIdx() not in group:
                    d = np.asarray(pos[i][:2]) - np.asarray(pos[x.GetIdx()][:2])
                    n = float(np.hypot(*d)) or 1.0
                    return [r3(d[0] / n), r3(-d[1] / n)]
        return [0.0, -1.0]
    gone = [{"ids": [ids_a[i] for i in g if ids_a[i] in drawn_a], "label": name, "out": side(a, ids_a, set(g))}
            for g, name in zip(m["gone"], m["gone_names"])]
    came = [{"ids": [ids_b[j] for j in g if ids_b[j] in drawn_b], "label": name, "out": side(b, ids_b, set(g))}
            for g, name in zip(m["came"], m["came_names"])]
    return {"a": da, "b": db, "gone": [g for g in gone if g["ids"]], "came": [c for c in came if c["ids"]],
            "carbons": [ids_a[i] for i in m["carbons"]], "share": m["share"],
            "drawn_from": "RDKit 2D depiction (CoordGen) for the first; the second laid on its kept atoms (MCS)"}


# the alpha carbon of an amino acid: its amino group goes and C=O comes (net of deamination: the amino group leaves as
# ammonia, the carbon is oxidised; in the body most amino groups go first to α-ketoglutarate, transamination, with the
# same skeleton left)
_AMINO_ACID = "[CX4:1]([NX3;H2:2])[CX3:3](=[OX1:4])[OX2H1,OX1-:5]"


def bina_amino(smiles: str) -> str:
    """The keto acid an amino acid leaves when its alpha amino group goes (alanine → pyruvic acid), as canonical
    SMILES; "" when the molecule is not an alpha amino acid."""
    from rdkit import Chem
    from rdkit.Chem import AllChem
    from . import molecule_real
    from rdkit import RDLogger
    mol = _mol(smiles)
    if not mol.HasSubstructMatch(Chem.MolFromSmarts(_AMINO_ACID)):
        return ""
    RDLogger.DisableLog("rdApp.warning")        # "mapped atoms ... not mapped in the products": the amino group, on purpose
    rxn = AllChem.ReactionFromSmarts(_AMINO_ACID + ">>[C:1](=O)[C:3](=[O:4])[O:5]")
    for products in rxn.RunReactants((mol,)):
        out = products[0]
        try:
            for atom in out.GetAtoms():
                atom.SetNoImplicit(False)
                atom.SetNumExplicitHs(0)
            Chem.SanitizeMol(out)
            return molecule_real.canonical(Chem.MolToSmiles(out))
        except Exception:
            continue
    return ""


def pehchaan_ek(a_smiles: str, b_smiles: str) -> bool:
    """True when two structures are one molecule (stereo, charge and the acid or its salt alike)."""
    from . import molecule_real
    x, y = molecule_real.canonical(a_smiles), molecule_real.canonical(b_smiles)
    return bool(x) and x == y


def carbons(smiles: str) -> int:
    return sum(1 for x in _mol(smiles).GetAtoms() if x.GetSymbol() == "C")
