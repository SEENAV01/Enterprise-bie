"""One molecule seen close, for as long as the voice speaks of it (31 December 2026).

Why. "Ab 3-PGA ko dhyan se dekho" stood before a plain ground with no 3-PGA on it; the electron went from nowhere to nowhere; the one line on which a molecule truly changed showed it for the first time (11.7.2's third film, rehearsed on 31
December 2026: eight lines). Everything was known: the form gives each molecule's structure, ``molecule_badlaav`` works out which atoms stay when one becomes another, and the form's writer says word by word what is to be lit. What was
missing is a stage on which the molecule stays: large, the same atoms in the same places, line after line.

So the lines of a world that is one molecule (``akela``: every place it names is a part of a molecule: "pehla carbon", "COOH sira", "phosphate") are told here. ``kahani`` reads them: which molecule it is now, which of its groups a word
lights, when it becomes another (only by a line that says so, and only when its skeleton stays), and who helps (ATP, NADPH: beside it, giving the very group that comes). ``rachna`` lays the atoms out flat, the carbons from left to
right, each atom with one name through every change, so that what goes over from ATP is ATP's own phosphate. ``for_player`` sets it all on the voice's seconds; ``bie/brain/khel/anu_manch.js`` draws it.

Groups, changes and who gives what come from the structures (RDKit), never from a list of a chapter's molecules. No subject is known here, no AI is asked."""
from __future__ import annotations

import functools
import re

from .sawaal import _plain

SCHEMA = "bie.anu-manch/1"
HISSE = re.compile(r"(?i)\b(?:carbon|hydrogen|oxygen|nitrogen|atom|parmanu|sira|sire|siron|bandh|bond|phosphate|carboxyl|amino|aldehyde|ketone|keto|hydroxyl|methyl|group|samooh|ring|chain|coo?h|cho|n[h₂2]+|oh|p[ᵢi])\b|₂|₃")      # the words that name a part of a molecule
BADAL = re.compile(r"\b(?:ban(?:e|a|i|ta|ti|te|kar)?|badal\w*|jud\w*|jod\w*|toot\w*|bane|naya|nayi)\b")
SAMOOH = (("COOH", "[CX3;!$(C(=O)O[P,C])](=O)[OX2H1,OX1-]"), ("CHO", "[CX3H1](=O)[#6]"), ("phosphate", "[PX4](=O)([OX1,OX2])([OX1,OX2])[OX1,OX2]"), ("NH₂", "[NX3H2]"), ("C=O", "[CX3;$([CX3]([#6])[#6])]=O"), ("OH", "[OX2H1;$([OX2H1][CX4])]"))
SHABD = (("bandh", re.compile(r"\bbandh\w*|\bbonds?\b")), ("COOH", re.compile(r"\bcarboxyl\w*|\bcooh\b|\bacid (?:wala )?sira\b")), ("CHO", re.compile(r"\baldehyde\b|\bcho\b|\bsugar (?:wala )?sira\b")), ("phosphate", re.compile(r"\bphosphate\w*|\bphospho\b|\bpᵢ|\bpi\b")),
         ("NH₂", re.compile(r"\bamino\b|\bnh₂|\bnh2\b")), ("C=O", re.compile(r"\bketo\w*\b|\bcarbonyl\b|\bc o\b")), ("OH", re.compile(r"\bhydroxyl\b")), ("C", re.compile(r"\bcarbon\b(?! dioxide)")))
LEBAL = {"COOH": "COOH", "CHO": "CHO", "phosphate": "phosphate", "NH₂": "NH₂", "C=O": "C=O", "OH": "OH"}
LIKHA = re.compile(r"(?i)\b(?:label|bade shabd|card)\s*:\s*[\"'‘“]?([^;\"'’”]{2,46})")      # the words that the form's writer wants seen
ELECTRON = re.compile(r"\belectron\w*|\be⁻")
HYDROGEN = re.compile(r"\bhydrogen\b|\breduc\w*|\boxidi\w*")
CHALE = re.compile(r"→|\btak\b|\bde\b|\bdeta\b|\bdene\b|\bmil\w*|\bpahunch\w*")
URJA = re.compile(r"\benergy\b|\burja\b|\bshakti\b")
KRAM = ("pehl[aei]", "doosr[aei]", "teesr[aei]", "chauth[aei]", "paanchv[aei]n?", "chhath[aei]")
KAUNSA = re.compile(rf"\b((?:{'|'.join(KRAM)})(?:(?: aur| ya|,)? (?:{'|'.join(KRAM)}))*) (?:wal[aei] )?carbon\b")       # "pehle aur teesre carbon": which of them, in the book's numbers
CHHOTA = 3                                      # so many heavy atoms or fewer: it stands beside the one that is spoken of, and is not itself looked into
BADA = 24                                       # and more than so many is a helper's size (ATP, NADPH), whatever its name


def akela(world: dict) -> bool:
    """Is this world of the form one molecule seen close? Two places at the least, and every one of them a part of a molecule."""
    places = [str(x) for x in (world or {}).get("jagahen") or [] if str(x).strip()]
    return len(places) >= 2 and str((world or {}).get("scale")) in ("anu", "molecule", "") and all(HISSE.search(p) for p in places)


# ---- which molecules there are ------------------------------------------------------------------------------------------
class Naam:
    """The molecules a film's form gives a structure for (its ``vastu_kosh``), and BIE's own kit's, by every name they have."""

    def __init__(self, kosh: list, kit: dict | None = None):
        self.smiles, self.naam, rows = {}, {}, []
        for v in kosh or []:
            if (v or {}).get("smiles") and v.get("naam"):
                self.smiles[str(v["naam"])], self.naam[str(v["naam"])] = str(v["smiles"]), str(v["naam"])
                rows.append((_plain(v["naam"]), str(v["naam"])))
        for k, m in (kit or {}).items():
            if (m or {}).get("smiles"):
                key = next((q for q in self.smiles if _plain(q) in (_plain(k), _plain(m.get("tag")))), k)
                self.smiles.setdefault(key, str(m["smiles"]))
                self.naam.setdefault(key, str(m.get("tag") or k))
                rows += [(_plain(q), key) for q in (k, m.get("tag"), m.get("name")) if q]
        self.rows = sorted({(n, k) for n, k in rows if len(n) > 1}, key=lambda r: -len(r[0]))

    def padho(self, *texts) -> tuple:
        """([the molecules named in these words, in order], the words with those names taken out)."""
        text, got = " ; ".join(_plain(t) for t in texts if t), []
        for name, key in self.rows:
            for m in list(re.finditer(rf"(?<![\w-]){re.escape(name)}(?![\w-])", text)):
                got.append((m.start(), key))
                text = text[:m.start()] + " " * len(name) + text[m.end():]
        return list(dict.fromkeys(k for _, k in sorted(got))), text

    def bhaari(self, key: str) -> int:
        return _bhaari(self.smiles[key])

    def madad(self, key: str) -> bool:
        """Does it only help (it hands something over, or is too large to be looked into), or is it so small that nothing in it is spoken of?"""
        from . import hisaab
        bare = str(key).translate(hisaab.SUB).translate(hisaab.SUPER)
        return bare in hisaab.NAMED or self.bhaari(key) <= CHHOTA or self.bhaari(key) > BADA

    def fosfet(self, key: str) -> bool:
        """The free phosphate: a group that is going about, and no molecule to be looked into."""
        return _bhaari(self.smiles[key]) <= 6 and "P" in self.smiles[key] and "C" not in self.smiles[key]


@functools.lru_cache(maxsize=512)
def _bhaari(smiles: str) -> int:
    from .molecule_badlaav import _mol
    return _mol(smiles).GetNumHeavyAtoms()


# ---- what each line shows -----------------------------------------------------------------------------------------------
def pal_ke(row: dict, bol: str, pal: list | None = None) -> list:
    """The moments of a line: the form's own, word by word, or the one that its row of the table gives."""
    if pal:
        return [{"shabd": p.get("shabd"), "text": f"{p.get('cheez') or ''}; {p.get('dikhe') or ''}; {p.get('tak') or ''}", "cheez": str(p.get("cheez") or ""), "raah": f"{p.get('se') or ''} → {p.get('tak') or ''}" if p.get("se") or p.get("tak") else "", "kriya": p.get("kriya")} for p in pal]
    return [{"shabd": row.get("shabd"), "text": f"{'; '.join(map(str, row.get('cheezein') or []))}; {row.get('dekhna') or ''}", "cheez": "; ".join(map(str, row.get("cheezein") or [])), "raah": str(row.get("raasta") or ""), "kriya": row.get("kriya")}]


def kahani(rows: list, naam: Naam) -> list:
    """What is seen on each line: [{"n", "abhi": the molecule on the stage, "banta": what it becomes on this line or "", "pal": [{"shabd", "jalao": [groups; "naya": the group that has just come], "nambar": [which carbons, when it says which], "electron": "" | "khada" | "chale",
    "badlo": True where it changes, "card", "madad": which helper is spoken of, "naam": True where only the molecule's own name is said}],
    "saath": [(a helper, what it is when it has given, or "")]}]. ``rows``: [{"n", "bol", "row", "pal"}] of the world's lines in order. None in "abhi": nothing with a structure has been spoken of, now or later."""
    from .molecule_badlaav import saath as ek_dhaancha
    out, abhi, dekhe = [], None, []
    said = []
    for r in rows:
        moments = pal_ke(r["row"], r["bol"], r.get("pal"))
        bol, _ = naam.padho(r["bol"])
        form, _ = naam.padho(*[str(x) for x in r["row"].get("cheezein") or []], *[p["text"] for p in moments], r["row"].get("dekhna"), r["row"].get("raasta"))
        mukhya = lambda keys: [k for k in keys if not naam.madad(k) and not naam.fosfet(k)]
        said.append((moments, mukhya(bol), list(dict.fromkeys([*mukhya(bol), *mukhya(form)])), list(dict.fromkeys(k for k in [*form, *bol] if naam.madad(k)))))
    pehla = next((c[0] for _, _, c, _ in said if c), None)
    for r, (moments, bola, sab, madad) in zip(rows, said):
        words = _plain(f"{r['bol']} ; {r['row'].get('dekhna') or ''} ; {r['row'].get('badlaav') or ''}")
        if abhi is None:
            abhi = (bola or sab or [pehla])[0]
        badla = r["row"].get("shape") == "badlaav" or str(r["row"].get("kriya")) in ("judna", "tootna", "roop badalna") or bool(BADAL.search(words))
        banta = next((c for c in sab if c != abhi and c not in dekhe and badla and abhi and ek_dhaancha(naam.smiles[abhi], naam.smiles[c])), "") if abhi in sab or not sab or badla else ""
        if not banta and sab and abhi not in sab:                        # it speaks of another: that one stands here now
            abhi = (bola or sab)[0]
        saath, used = [], set()
        for k in madad:
            if k in used:
                continue
            then = next((q for q in madad if q != k and q not in used and ek_dhaancha(naam.smiles[k], naam.smiles[q]) and naam.bhaari(q) <= naam.bhaari(k)), "")
            used |= {k, then}
            saath.append((k, then))
        bolti = URJA.search(_plain(r["bol"])) or ELECTRON.search(_plain(r["bol"])) or HYDROGEN.search(_plain(r["bol"]))      # what the form adds to a line that speaks of none of it (an electron that comes once more, when the change is long done) is not shown
        saath = [two for two in saath if banta or bolti or any(k in naam.padho(r["bol"])[0] for k in two if k)][:2]
        padhe = [naam.padho(p["text"], p["shabd"]) for p in moments]      # it changes on the voice's own word of joining or becoming; else on the one that names what it becomes; else on the one by which the form speaks of becoming; else on the last
        tests = (lambda i: BADAL.search(_plain(moments[i]["shabd"])), lambda i: banta in padhe[i][0], lambda i: BADAL.search(padhe[i][1]), lambda i: i == len(moments) - 1)
        kab = next(i for t in tests for i in range(len(moments)) if t(i)) if banta else None
        phir = None
        if kab:                                                          # "carboxyl ek chhota group hai, COOH, jo CO₂ se banta hai": a group that only what it becomes has is named before the word of becoming: the change begins there, and the group is lit when that word comes
            pehle, baad = _ke_samooh(naam.smiles[abhi]), _ke_samooh(naam.smiles[banta])
            naye = [rx for g, rx in SHABD if g in baad and g not in pehle]
            phir, kab = next(((kab, i) for i in range(kab) if any(rx.search(padhe[i][1]) for rx in naye)), (None, kab))
        pal, badli = [], False
        for i, p in enumerate(moments):
            named, rest = padhe[i]
            groups = [g for g, rx in SHABD if rx.search(rest)] or ([g for g, rx in SHABD if g == "phosphate"] if any(naam.fosfet(k) for k in named) else [])
            text = _plain(p["text"])
            e, card = bolti and ELECTRON.search(text), _card(p["text"])
            hai = bool(banta) and i == kab
            if phir is not None and i == kab:
                groups, card = [], ""
            elif phir is not None and i == phir and not re.search(r"\bcarbon\b", _plain(r["bol"])):      # nobody has spoken of its carbons: they are not counted here
                groups = [g for g in groups if g != "C"]
            badli = badli or hai
            pal.append({"shabd": p["shabd"], "jalao": groups, "electron": ("chale" if p["raah"] or CHALE.search(text) else "khada") if e else "", **({"badlo": True} if hai else {}), **({"gino": True} if p["kriya"] == "ginna" else {})})
            mera, said_ = pal[-1], _plain(p["shabd"])
            if "C" in groups and (which := kaunse(f"{said_} {' '.join(_plain(r['bol']).partition(said_)[2].split()[:3]) if said_ else ''} ; {rest}")):
                mera["nambar"] = which
            if card and abhi and _plain(card) in {_plain(naam.naam[k]) for k in (abhi, banta) if k}:
                card = ""                                                 # its name stands under it already: the name itself is lit
            if card:
                mera["card"] = card
            who = next((j for j, two in enumerate(saath) if any(k in named or _plain(naam.naam[k]) in said_ for k in two if k)), None)
            if URJA.search(said_ or text):                                # energy: it is in what the helper gives, and once that is given, in what has come
                if badli and not hai:
                    groups[:] = [*groups, "naya"]
                elif who is None:
                    who = next((j for j, two in enumerate(saath) if "P" in naam.smiles[two[0]]), None)
            if who is not None and not hai:
                mera["madad"] = who
            if not (groups or e or hai or card or "madad" in mera):
                mera["naam"] = True
        nayi = []
        for i, q in enumerate(pal):
            tukde = [(rx, {"jalao": [g], "electron": ""}, (lambda r, g=g: {"jalao": [x for x in r.get("jalao") or [] if x != g]})) for g, rx in SHABD if g in q["jalao"] and g not in ("C", "bandh") and not q.get("badlo")]
            if "bandh" in q["jalao"]:                                    # its bonds, those to carbon and those to hydrogen, each when that is said
                dono = [(re.compile(rf"\b{w}\b"), {"jalao": [k], "electron": ""}, lambda r: {"jalao": [x for x in r.get("jalao") or [] if x != "bandh"]}) for w, k in (("carbon", "bandhC"), ("hydrogen", "bandhH"))]
                got = bikhro(r["bol"], {**q, "jalao": ["bandh"]}, dono, moments[i + 1]["shabd"] if i + 1 < len(moments) else "")
                tukde += dono if len(got) == 3 else []
            got = bikhro(r["bol"], q, tukde, moments[i + 1]["shabd"] if i + 1 < len(moments) else "")
            nayi += [{"jalao": [], "electron": "", **w} for w in got] if len(got) > 2 else [q]      # one alone that is named later is lit with the rest
        pal = nayi
        out.append({"n": r["n"], "abhi": abhi, "banta": banta, "pal": pal, "saath": saath})
        if abhi:
            dekhe.append(abhi)
        abhi = banta or abhi
    return out


def bikhro(bol: str, p: dict, tukde: list, agla: str = "") -> list:
    """A moment that lights several things at once, one after another where the line goes on to name them: "Naam hi kaam batata hai: RuBP par carboxylation karne wala, aur aakhir ka -ase yaani enzyme" had all three lit at its first word and stood
    still for six seconds (11.7.2 b, 31 December 2026). ``tukde``: [(the words that name it, what of the moment goes with them, what the moment keeps then)]; ``agla``: the word of the line's next moment, behind which nothing is looked for. [the moment] as it was when nothing is named after its own word."""
    low = str(bol).lower()
    at = low.find(str(p.get("shabd") or "").lower()) if p.get("shabd") else -1
    if at < 0:
        return [p]
    at += len(p["shabd"])
    till = low.find(str(agla).lower(), at) if agla else -1
    out, rest = [], dict(p)
    for rx, its, bacha in tukde:
        m = rx.search(low, at, till if till > 0 else len(low))
        if not m or m.start() < at:
            continue
        word, b = m.group(), m.end()
        while low.find(word) != m.start() and (more := re.compile(r"\W+\w+").match(low, b)):      # the voice's second is looked up by the words: they are to be found here first
            b = more.end()
            word = low[m.start():b]
        if low.find(word) == m.start():
            out.append((m.start(), {**({k: v for k, v in p.items() if k == "madad"}), "shabd": word, **its, "saath": True}))      # what the same moment has lit before it stays as bright
            rest = {k: v for k, v in {**rest, **bacha(rest)}.items() if v not in (None, [])}
    return [rest, *(q for _, q in sorted(out, key=lambda x: x[0]))] if out else [p]


def kaunse(text: str) -> list:
    """Which carbons these words speak of, by the book's numbers: "pehle aur teesre carbon", "carbon 1 aur carbon 5"."""
    return sorted({n for n, rx in enumerate(KRAM, 1) for m in KAUNSA.findall(text) if re.search(rf"\b{rx}\b", m)} | {int(m) for m in re.findall(r"\bcarbon (?:number |no )?([1-9])\b", text)})


def _card(text: str) -> str:
    m = LIKHA.search(str(text or ""))
    said = m.group(1).strip(" .,") if m else ""
    head, _, rest = said.partition(",")
    if rest and not re.search(r"[a-z]", head) and re.match(r"\s*[a-z]", rest):      # "CARBOXYLATION, tukde CARBOXYL aur ATION": the word, and what is to be done with it
        said = head.strip()
    return said if said and not any(said.lower() == v.lower() for v in LEBAL.values()) else ""


@functools.lru_cache(maxsize=512)
def _ke_samooh(smiles: str) -> frozenset:
    """The names of the groups that a molecule has."""
    from rdkit import Chem

    from .molecule_badlaav import _mol
    return frozenset(_samooh(Chem.AddHs(_mol(smiles))))


# ---- the atoms laid out ------------------------------------------------------------------------------------------------
def _samooh(mol) -> dict:
    """{a group's name: [the atoms of each such group]} of a molecule with its hydrogens."""
    from rdkit import Chem
    out, taken = {}, set()
    for name, smarts in SAMOOH:
        for hit in mol.GetSubstructMatches(Chem.MolFromSmarts(smarts)):
            atoms = [i for i in hit if not (name == "CHO" and mol.GetAtomWithIdx(i).GetSymbol() == "C" and i != hit[0])]
            if atoms[0] in taken:
                continue
            taken.add(atoms[0])
            atoms += [x.GetIdx() for i in atoms for x in mol.GetAtomWithIdx(i).GetNeighbors() if x.GetSymbol() == "H" and name in ("COOH", "CHO", "NH₂", "OH")]
            out.setdefault(name, []).append(atoms)
    return out


def _carbon_kram(mol) -> list:
    """The carbons in the order in which a book numbers them: along the longest chain, from the end that is the more oxidised (the acid's, the aldehyde's, the end nearer the C=O)."""
    from .molecule_badlaav import _chain_order
    got = _chain_order(mol, [x.GetIdx() for x in mol.GetAtoms() if x.GetSymbol() == "C"])
    rank = lambda i: sum(b.GetBondTypeAsDouble() * (b.GetOtherAtom(mol.GetAtomWithIdx(i)).GetSymbol() == "O") for b in mol.GetAtomWithIdx(i).GetBonds())
    score = lambda order: [(-rank(i)) for i in order]
    return got if score(got) <= score(got[::-1]) else got[::-1]


def rehte(a_smiles: str, b_smiles: str) -> list:
    """[(an atom of a, the same atom in b)]: what stays when a becomes b. ``milan``'s own, and with them an atom whose bond only changes its order: the oxygen of a C=O is the oxygen of the OH that it becomes, and does not go while another comes."""
    from rdkit import Chem

    from .molecule_badlaav import _hydrogens, _mol, milan
    a, b, kept = Chem.AddHs(_mol(a_smiles)), Chem.AddHs(_mol(b_smiles)), list(milan(a_smiles, b_smiles)["kept"])
    there, back = dict(kept), {j: i for i, j in kept}
    akele = lambda mol, i: mol.GetAtomWithIdx(i).GetSymbol() != "H" and sum(x.GetSymbol() != "H" for x in mol.GetAtomWithIdx(i).GetNeighbors()) == 1
    for i in [x.GetIdx() for x in a.GetAtoms() if x.GetIdx() not in there and akele(a, x.GetIdx())]:
        maa = next(x.GetIdx() for x in a.GetAtomWithIdx(i).GetNeighbors() if x.GetSymbol() != "H")
        j = next((x.GetIdx() for x in b.GetAtomWithIdx(there[maa]).GetNeighbors() if x.GetIdx() not in back and x.GetSymbol() == a.GetAtomWithIdx(i).GetSymbol() and akele(b, x.GetIdx())), None) if maa in there else None
        if j is not None:
            for p, q in [(i, j), *zip(_hydrogens(a, i), _hydrogens(b, j))]:
                if p not in there and q not in back:
                    there[p], back[q] = q, p
                    kept.append((p, q))
    return kept


def bithao(smiles: list) -> list:
    """The molecules of one unbroken change, laid out flat, each atom with one name through them all: [{"at": {name: [element, x, y]}, "bandh": [[name, name, order]], "samooh": {group: [[names]]}, "C": [names, in the book's order],
    "h": [the hydrogens that are only drawn when a line speaks of them]}]. One unit is one bond. The first is laid with its first carbon on the left; each next one keeps every atom that stays where it was."""
    from rdkit import Chem
    from rdkit.Chem import rdDepictor

    from .molecule_badlaav import _mol
    out, ids, pos, last, fresh = [], {}, {}, None, 0
    for smi in smiles:
        mol = Chem.AddHs(_mol(smi))
        rdDepictor.SetPreferCoordGen(False)
        if last is None:
            rdDepictor.Compute2DCoords(mol)
            pos = {i: tuple(mol.GetConformer().GetPositions()[i][:2]) for i in range(mol.GetNumAtoms())}
            order = _carbon_kram(mol)
            if len(order) > 1 and pos[order[0]][0] > pos[order[-1]][0]:
                pos = {i: (-x, y) for i, (x, y) in pos.items()}
            ids = {i: f"m{i}" for i in pos}
            fresh = len(ids)
        else:
            m = rehte(last[0], smi)
            heavy = [(i, j) for i, j in m if last[1].GetAtomWithIdx(i).GetSymbol() != "H"]
            ref = Chem.Mol(last[1])
            for i, (x, y) in pos.items():
                ref.GetConformer().SetAtomPosition(i, (float(x), float(y), 0.0))
            rdDepictor.GenerateDepictionMatching2DStructure(mol, ref, atomMap=[(i, j) for i, j in heavy])
            new = {j: tuple(mol.GetConformer().GetPositions()[j][:2]) for j in range(mol.GetNumAtoms())}
            kept = {j: i for i, j in m}
            i0, j0 = heavy[0]
            dx, dy = pos[i0][0] - new[j0][0], pos[i0][1] - new[j0][1]
            names = {}
            for j in new:
                if j in kept:
                    names[j] = ids[kept[j]]
                else:
                    names[j], fresh = f"m{fresh}", fresh + 1
            pos = {j: pos[kept[j]] if j in kept else (new[j][0] + dx, new[j][1] + dy) for j in new}
            ids = names
        scale = 1 / 1.5                                                 # RDKit's bond is 1.5
        at = {ids[i]: [mol.GetAtomWithIdx(i).GetSymbol(), round(float(x) * scale, 3), round(-float(y) * scale, 3)] for i, (x, y) in pos.items()}
        bandh = [[ids[b.GetBeginAtomIdx()], ids[b.GetEndAtomIdx()], 2 if b.GetBondTypeAsDouble() >= 1.9 else 1] for b in mol.GetBonds()]
        heavy_n = mol.GetNumHeavyAtoms()
        groups = _samooh(mol)
        khule = {i for k in ("CHO",) for g in groups.get(k, []) for i in g}
        h = [ids[x.GetIdx()] for x in mol.GetAtoms() if x.GetSymbol() == "H" and heavy_n > 6 and x.GetIdx() not in khule]
        kram = [ids[i] for i in _carbon_kram(mol)]
        rahe = [i for i in out[-1]["C"] if i in kram] if out else []      # a carbon that stays keeps its number; the one that has come is counted after them
        out.append({"at": at, "bandh": bandh, "samooh": {k: [[ids[i] for i in g] for g in v] for k, v in groups.items()}, "C": [*rahe, *[i for i in kram if i not in rahe]], "h": h})
        last = (smi, mol)
    for a, b in zip(out, out[1:]):                                       # where nothing but hydrogen goes or comes, it is the hydrogen that is looked at: it is drawn
        ek, do = set(a["at"]) - set(b["at"]), set(b["at"]) - set(a["at"])
        if all(q["at"][i][0] == "H" for q, s in ((a, ek), (b, do)) for i in s):
            a["h"], b["h"] = [i for i in a["h"] if i not in ek], [i for i in b["h"] if i not in do]
    return out


def _dene_wala(smiles: str) -> int | None:
    """The carbon of a hydrogen carrier (NADPH, NADH, FADH₂'s ring aside) from which it gives its hydrogen: the ring's own CH₂."""
    from rdkit import Chem

    from .molecule_badlaav import _mol
    hit = _mol(smiles).GetSubstructMatches(Chem.MolFromSmarts("[CH2;R;$([CH2]([CX3]=[CX3])[CX3]=[CX3])]"))
    return hit[0][0] if hit else None


def rachna(story: list, naam: Naam) -> dict:
    """The drawings of a told world: {"anu": [the molecules laid out (``bithao``), each with "naam"], "lines": [{"n", "a": which drawing stands, "b": which it becomes or None, "saath": [{"a", "b", "de": the names of the atoms it gives}],
    "pal"}]}. A run of changes is laid out as one, so that nothing that stays ever moves."""
    drawings, lines, chain, first = [], [], [], 0
    def bandh_karo():
        nonlocal chain
        if chain:
            drawings.extend(dict(d, naam=naam.naam[k]) for k, d in zip(chain, bithao([naam.smiles[k] for k in chain])))
        chain = []
    for r in story:
        if r["abhi"] and (not chain or chain[-1] != r["abhi"]):
            bandh_karo()
            chain, first = [r["abhi"]], len(drawings)
        a = first + len(chain) - 1 if r["abhi"] else None
        b = None
        if r["banta"]:
            chain.append(r["banta"])
            b = a + 1
        lines.append({"n": r["n"], "a": a, "b": b, "pal": r["pal"], "saath": [list(x) for x in r["saath"]]})
    bandh_karo()
    helpers: dict = {}
    for row in lines:
        mine = []
        aaye = sorted(drawings[row["b"]]["at"][i][0] for i in set(drawings[row["b"]]["at"]) - set(drawings[row["a"]]["at"])) if row["b"] is not None else []
        for k, then in row["saath"]:
            if not then and aaye and (laid := bithao([naam.smiles[k]])[0]) and all(sorted(v[0] for v in laid["at"].values()).count(e) <= aaye.count(e) for e in {v[0] for v in laid["at"].values()}):
                drawings.append(dict(laid, naam=naam.naam[k]))             # small, and all of it is in what comes (the CO₂ that becomes a COOH): it goes over whole, and nothing of it is left behind
                mine.append({"a": len(drawings) - 1, "b": None, "de": sorted(laid["at"], key=lambda i: int(i[1:])), "naam2": "", "poora": True})
                continue
            if (k, then) not in helpers:
                two = [k]
                giver = _dene_wala(naam.smiles[k])
                if then and giver is None:
                    two.append(then)
                laid = bithao([naam.smiles[x] for x in two])
                at = len(drawings)
                drawings.extend(dict(d, naam=naam.naam[x]) for x, d in zip(two, laid))
                de = sorted(set(laid[0]["at"]) - set(laid[1]["at"]), key=lambda i: (laid[0]["at"][i][0] != "P", int(i[1:]))) if len(laid) > 1 else []
                if giver is not None and then:                           # its ring is drawn once: what it gives is one hydrogen of its CH₂
                    de = [next(q for p, q, _ in ((x, y, o) for x, y, o in laid[0]["bandh"] for x, y in ((x, y), (y, x))) if p == f"m{giver}" and laid[0]["at"][q][0] == "H")]
                    laid[0]["h"][:] = [i for i in laid[0]["h"] if i not in de]
                helpers[(k, then)] = {"a": at, "b": at + 1 if len(laid) > 1 else None, "de": de, "naam2": naam.naam[then] if then else ""}
            mine.append(helpers[(k, then)])
        row["saath"] = mine
    return {"schema": SCHEMA, "anu": drawings, "lines": lines}


def banao(world: str, chhaya: dict, lines: list, pal: dict | None = None, kit: dict | None = None) -> dict | None:
    """A world of the form told as one molecule seen close, or None when fewer than three in four of its lines have one to show. ``lines``: the film's [{"roman"}]; ``pal``: {a line's number: its moments (soch.json)}."""
    naam = Naam(chhaya.get("vastu_kosh") or [], kit)
    rows = [{"n": int(r.get("n") or 0), "bol": str(lines[int(r["n"]) - 1]["roman"]), "row": r, "pal": (pal or {}).get(int(r["n"]))} for r in sorted(chhaya.get("lines") or [], key=lambda r: int(r.get("n") or 0))
            if str(r.get("duniya")) == str(world) and 0 < int(r.get("n") or 0) <= len(lines)]
    if not rows:
        return None
    story = kahani(rows, naam)
    if not story or any(not s["abhi"] for s in story) or sum(bool(s["banta"] or s["saath"] or any(p["jalao"] or p["electron"] for p in s["pal"])) for s in story) < .75 * len(story):
        return None
    return rachna(story, naam)


# ---- on the voice's seconds ---------------------------------------------------------------------------------------------
def kab(text, word, i: int, n: int, t: float, long: float) -> float:
    """The second at which the voice says a word of its line (begun at ``t``, ``long`` seconds of it); the i-th of n where the word is not found."""
    at = str(text).lower().find(str(word or "").lower()) if word else -1
    got = (text.when(at, long) if hasattr(text, "when") else at / max(1, len(str(text))) * long) if at >= 0 else long * (i + .3) / max(1, n)
    return round(t + min(max(0.0, long - 0.6), max(0.1, got)), 2)


SUNO = (*((g, rx) for g, rx in SHABD if g != "bandh"), ("COOH", re.compile(r"\bacid\b")))      # (what makes a carbon compound an acid is its COOH)


ENZYME_KA = re.compile(r"(?:[\w₂₃-]+ )?\b(?!(?:re|in|de)?(?:lease|crease)\b|database|disease|purchase|(?:para)?phrase|grease|tease|please)[\w-]*(?:[a-z]{2}(?:[lntrdpg]|th)|prote|nucle)ase\b(?:-[a-z]+ase\b)?|\brubisco\b|\benzymes?\b")      # carboxylase, synthase, kinase; not a phase, a base, an increase


def suno(text, naam: list, pal: list, t: float, long: float) -> list:
    """[[second, what]]: each time the voice names a group that may stand in the picture ("phosphate", "carbon", "acid": its COOH) or a molecule's own name ("@RuBP"), that is where the eye is to go on that word (NIYAM TG-127). What the
    form's own moment lights within a second of it is not said twice. Whether the molecule that stands there has such a group is seen where it is drawn."""
    bol = str(text)
    low, hits = bol.lower(), []
    for g, rx in SUNO:
        hits += [(m.start(), g) for m in rx.finditer(low)]
    enz = [(m.start(), m.end()) for m in ENZYME_KA.finditer(low)]     # "RuBP carboxylase", "yahi enzyme": the enzyme is meant, and not RuBP
    hits = [(a, g) for a, g in hits if not any(p <= a < q for p, q in enz)] + [(p, "enz") for p, _ in enz]
    for n in sorted({str(x) for x in naam if x}, key=len, reverse=True):
        for m in re.finditer(rf"(?<![\w-]){re.escape(n.lower())}(?![\w-])", low):
            if not any(p <= m.start() < q for p, q in enz):
                hits = [(a, g) for a, g in hits if not m.start() <= a < m.end()] + [(m.start(), "@" + n)]      # "acid" within a molecule's own name is that name
    out = []
    for at, g in sorted(set(hits)):
        when = t + (text.when(at, long) if hasattr(text, "when") else at / max(1, len(bol)) * long)
        if any(abs(when - p["t"]) < 1.0 for p in pal) or out and when - out[-1][0] < 0.5:
            continue
        out.append([round(when, 2), g])
    return out


def for_player(d: dict, sentences: list) -> dict:
    """The world's drawing on the film's clock, in the shape a chain's world has for the player: {"g", "film", "jaanch"}. ``sentences`` carry their voice's length ("dur"), the silence after it ("after") and when it says each word."""
    from . import bola_hua
    rows, t = [], 0.0
    for line, s in zip(d["lines"], sentences):
        long, text = float(s["dur"]), s["text"]
        after = float(s.get("after") if s.get("after") is not None else 0.45)

        pal, end = [], t + long + after
        for i, p in enumerate(line["pal"]):
            at = kab(text, p.get("shabd"), i, len(line["pal"]), t, long)
            pal.append({**{k: v for k, v in p.items() if k != "shabd"}, "t": at})
        pal.sort(key=lambda p: p["t"])
        row = {"n": line["n"], "t0": round(t, 2), "t1": round(end, 2), "a": line["a"], "b": line["b"], "saath": line["saath"], "pal": pal, "phir": suno(text, [a["naam"] for a in d["anu"]], pal, t, long)}
        if line["b"] is not None or any(h["de"] for h in line["saath"]):
            word = next((p["t"] for p in pal if p.get("badlo")), pal[0]["t"] if pal else t + 0.5)
            lamba = min(3.4, max(2.0, end - t - 0.8))
            row["badlo"] = [round(max(t + 0.6, min(word - 0.2, end - 0.2 - lamba)), 2), round(lamba, 2)]
        rows.append(row)
        t = end
    kam = [f"line {r['n']}: nothing of the molecule is lit, changed or given on it" for r in rows if r["b"] is None and not r["saath"] and not any(p["jalao"] or p["electron"] for p in r["pal"])]
    return {"g": {"duniya": "anu", "cheez": {}, "hisse": [], "manch": {"tasveer": "", "jagah": {}}, "anu": {"anu": d["anu"], "rows": rows}}, "film": {"gaanth": [[0.0, 0.0, "anu"], [round(t, 2), round(t, 2), "anu"]], "nazar": [], "naye_naam": {}, "baaki": []}, "jaanch": kam + bola_hua.chup_anu({"rows": rows, "anu": d["anu"]}, sentences)}
