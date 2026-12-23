"""Bole naam: every name a script says a thing by, found by code for any chapter.

Heading 12.6 and 12.2 (21-23 December 2026): of 426 faults in their 13 films, three of the largest kinds had one root.
BIE knew a thing by one name (the kit's "G3P", "pyruvate", "Fat molecule") while the script says it by several ("PGAL",
"3-phosphoglyceraldehyde", "pyruvic acid", "tel"), and the tables that bridged the two (``studio_film.SAID_AS``,
``MOVER_WORDS``, the film writer's ``FLOW_SAYS``) were written by hand for Chapter 11. In a new chapter the film then
starts a molecule at the wrong word, stops its flow for ever and reports it as never named. Navin, 23 December: "keval ek
video tak nhi ... subject badla chapetr badla to phir kaam kharab".

The names come from what the film's own chhaya and script already say, never from a list of one chapter's molecules:

1. the vastu-kosh's names for the thing (two entries of one structure are one thing: ``chhaya_film.actor``);
2. the full name the vastu-kosh gives before its description ("Glyceraldehyde 3-phosphate (3-phosphoglyceraldehyde):
   teen carbon ...");
3. an acid and its salt ("pyruvic acid", "pyruvate"): in a cell both words are one molecule;
4. the script's own definitions ("PGAL, yaani 3-phosphoglyceraldehyde"), when one side is a name already known;
5. the everyday word of what the molecule is, read from its structure (any triglyceride is "fat" and "tel", any small
   sugar "sugar", any peptide "protein").

``said`` gives {kit thing: [names]}; the film carries it (``film["said"]``), so the player's timing and the checks use the
same names as the writer, and none of them needs RDKit.
"""
from __future__ import annotations

import re

# words that name no one thing: a name is never recognised by one of these alone
GENERIC = {"acid", "molecule", "group", "atom", "ion", "carbon", "phosphate", "coenzyme", "ek", "do", "teen", "chaar",
           "paanch", "chhota", "chhoti", "lamba", "lambi", "bada", "badi", "sahayak", "tukda", "naam", "wala", "wali",
           "yaani", "the", "of", "enzyme", "compound"}
# the everyday words of a class of molecule, by its structure (SMARTS), for any chapter
CLASSES = (
    ("[CH2](OC(=O)[#6])[CH1](OC(=O)[#6])[CH2]OC(=O)[#6]", ("fat", "tel", "oil", "charbi", "triglyceride", "lipid")),
    ("[NX3][CX4][CX3](=O)[NX3][CX4][CX3](=O)", ("protein", "peptide")),
    ("[NX3;H2,H3][CX4;!$([CX4](C(=O)[NX3]))][CX3](=O)[OX2H,OX1-]", ("amino acid",)),
    ("[CH3][CH2][CH2][CH2][CH2]", ()),                                # a chain: only with the acid end below
)
DEFINED = re.compile(r"(?P<a>[\w⁺⁻₀-₉α-ωᵢ'’,\- ]{2,60}?),?\s+yaani\s+(?P<b>[\w⁺⁻₀-₉α-ωᵢ'’\- ]{2,60}?)(?=[.,;:!?]|$)")


def plain(name) -> str:
    text = str(name or "").lower().replace("’", "'")
    for a, b in zip("⁺⁻₀₁₂₃₄₅₆₇₈₉ᵢ", "+-0123456789i"):
        text = text.replace(a, b)
    return re.sub(r"\s+", " ", text).strip(" .,;:")


def words(name) -> list:
    """The words of a name that can tell it apart: "Glyceraldehyde 3-phosphate" -> ["glyceraldehyde"], "Pyruvic acid" ->
    ["pyruvic"], "Pi" -> ["pi"]; a name of only general words ("Phosphate") keeps them."""
    got = [w for w in re.findall(r"[a-zα-ω][a-z0-9α-ω+]*", plain(name)) if len(w) > 1]
    own = [w for w in got if w not in GENERIC] or [w for w in got if w not in ("atom", "molecule", "ion", "group", "ek", "tukda")]
    return own or got


def acid_pair(name) -> list:
    """The other name of an acid or its salt: "pyruvic acid" <-> "pyruvate" (not for "phosphate": phosphoric acid's own
    group has its own word in every book)."""
    text = plain(name)
    m = re.fullmatch(r"(.*?\b[\wα-ω-]{3,})ic acid", text)
    if m and not text.startswith(("organic", "nucleic", "aromatic")):
        return [m[1] + "ate"]
    m = re.fullmatch(r"(.*?\b[\wα-ω-]{3,})ate", text)
    if m and not text.endswith(("phosphate", "carbonate", "sulphate", "sulfate", "nitrate", "hydrate", "substrate")):
        return [m[1] + "ic acid"]
    return []


def full_name(shakal) -> list:
    """The names a vastu-kosh's description opens with, before its colon: "Dihydroxyacetone phosphate: teen carbon ..."
    -> ["Dihydroxyacetone phosphate"]; what stands in brackets there is another name of it."""
    head, colon, _ = str(shakal or "").partition(":")
    if not colon or len(head.split()) > 6:
        return []
    inside = re.findall(r"\(([^)]{2,40})\)", head)
    return [x.strip() for x in [re.sub(r"\([^)]*\)", "", head)] + inside if telling(x)]


def telling(name) -> bool:
    """Whether a name has a word that can tell the thing apart ("ek carbon, do oxygen" describes, it does not name)."""
    got = re.findall(r"[a-zα-ω][a-z0-9α-ω+]*", plain(name))
    return bool(got) and not (set(got) & {"ek", "do", "teen", "chaar", "chhe", "chhota", "chhoti", "lamba", "lambi"}) \
        and bool(set(words(name)) - GENERIC)


def class_words(smiles: str) -> list:
    """The everyday words of what the molecule is, from its structure; [] without RDKit or for no class."""
    from .molecule_hisaab import molecule
    mol = molecule(smiles)
    if mol is None:
        return []
    from rdkit import Chem
    out: list = []
    for smarts, said in CLASSES:
        if said and mol.HasSubstructMatch(Chem.MolFromSmarts(smarts)):
            out += [w for w in said if w not in out]
            break
    count = {s: sum(a.GetSymbol() == s for a in mol.GetAtoms()) for s in "CONPS"}
    heavy = mol.GetNumHeavyAtoms()
    hydroxyl = len(mol.GetSubstructMatches(Chem.MolFromSmarts("[#6][OX2H]")))
    if not out and heavy == count["C"] + count["O"]:                  # only carbon and oxygen (and hydrogen)
        acid = mol.HasSubstructMatch(Chem.MolFromSmarts("[CX3](=O)[OX2H,OX1-]"))
        if acid and count["C"] >= 8 and count["O"] == 2:
            out += ["fatty acid"]
        elif not acid and count["C"] >= 3 and hydroxyl >= count["C"] / 2 and count["O"] >= count["C"] * 0.8 \
                and mol.HasSubstructMatch(Chem.MolFromSmarts("[CX3]=O")) | bool(mol.GetRingInfo().NumRings()):
            out += ["carbohydrate"] + (["sugar", "shakkar", "cheeni"] if count["C"] <= 12 else [])
    return out


def said(chhaya: dict, lines: list, actor, kit: dict) -> dict:
    """{kit thing: [every other name the script may say it by]}. ``actor`` gives the kit thing of a chhaya name
    (``chhaya_film.actor``), ``kit`` the kit's molecules."""
    names: dict[str, list] = {}

    def add(what: str, name) -> None:
        text = re.sub(r"\s+", " ", str(name or "")).strip()
        if what and words(text) and plain(text) not in {plain(x) for x in names.setdefault(what, [])}:
            names[what].append(text)
    for thing in chhaya.get("vastu_kosh") or []:
        what = actor(thing.get("naam"))
        if not what or what not in kit:
            continue
        add(what, thing.get("naam"))
        if thing.get("smiles"):
            for name in full_name(thing.get("asli_shakal")) + class_words(thing.get("smiles")):
                add(what, name)
    for what in list(names):
        entry = kit.get(what) or {}
        for name in dict.fromkeys([what, str(entry.get("name") or ""), str(entry.get("tag") or "")] + list(names[what])):
            for other in acid_pair(name):
                add(what, other)
    # the script's own definitions, twice, so a name learnt from one line serves the next
    for _ in range(2):
        known = {}
        for what, own in names.items():
            entry = kit.get(what) or {}
            for name in [what, entry.get("name") or "", entry.get("tag") or ""] + own:
                if words(name) and set(words(name)) - GENERIC:
                    known.setdefault(plain(name), what)
        for line in lines:
            for m in DEFINED.finditer(str(line.get("roman") if isinstance(line, dict) else line or "")):
                a, b = plain(m["a"]), plain(m["b"])
                tail = next((" ".join(a.split()[-k:]) for k in (4, 3, 2, 1) if " ".join(a.split()[-k:]) in known), "")
                if tail and b not in known and len(b.split()) <= 3 and not DESCRIBES.search(b):
                    add(known[tail], m["b"].strip())
                elif b in known:
                    own = " ".join(m["a"].replace(",", " ").split()[-1:])
                    if own and plain(own) not in known and not DESCRIBES.search(plain(own)) and own[:1].isupper():
                        add(known[b], own)
    return {k: v for k, v in names.items() if v}


# a definition's other side that describes instead of naming ("oxygen ke bina", "todne wala enzyme", "jude hue")
DESCRIBES = re.compile(r"\b(?:ke|ki|ka|ko|se|mein|par|wal[aei]|karn[aei]|kar|hon[ae]|hu[aei]|jise|jo|bina|nahi|aur|hai|hain|ek|do|"
                       r"teen|chaar)\b")


def says(names: list, tokens: set, stem) -> bool:
    """Whether a line (its word set) says one of the names: every telling word of that name is in it."""
    for name in names or []:
        own = {stem(w) for w in words(name)}
        if own and own <= tokens:
            return True
    return False
