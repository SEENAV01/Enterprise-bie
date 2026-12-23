"""Pehchaan: one id for a thing, wherever BIE shows it: film, game, notes, Living Book, tutor (register L.18; Navin, 23
December 2026, 23:09: "Film, Game, Living Book aur Tutor se pehle shared scientific model aur common IDs ka foundation").

Until now each output knew a thing by the name it happened to use: the film's kit said "G3P", the chhaya "PGAL", the ledger
"glyceraldehyde-3-phosphate", the game "PGAL" again, and nothing could tell they were one. Here a thing has one id:

- a molecule is known by its structure (the first block of its InChIKey), so every name of it, and its acid and its salt,
  give the same id, in any chapter: "PGAL", "G3P" and "3-phosphoglyceraldehyde" are ``anu.g3p``. That block does not hold
  which way a molecule's arms point, so glucose and galactose share it: where such twins exist (two or more such centres)
  the name must agree too, and a sugar's ring and open chain are two structures of one thing (``keys``);
- a kind of thing ("fatty acid", "protein", ``class`` in the book) is itself: the structure it is drawn with is only an
  example of it, so a film's "Fatty acid" drawn as palmitic acid is not palmitic acid;
- a place, a particle or a structure is known by its names (``pehchaan.json``, grown from the names BIE's science already
  holds: ``gyaan.NAMES``, the molecule kit);
- a structure the book does not name yet is known by the structure itself (``anu.powrnmkqxcfhad``), so two chapters that
  call it by two names mean one thing from the first day; when the book names it, the old id stays with it (``was``);
- anything else gets its id from its own name by rule (``roz.railway-line``), the same every time.

No AI is asked. ``of_chhaya`` gives every thing of a chhaya its id; ``clashes`` says when one id would mean two different
structures or one chhaya lists one thing twice.
"""
from __future__ import annotations

import functools
import json
import re
import unicodedata
from pathlib import Path

BOOK = Path(__file__).with_name("pehchaan.json")
# the scale a chhaya gives a thing (sthool to sookshma) is the id's first part; a molecule is always "anu"
KINDS = ("anu", "kan", "koshika", "sharir", "roz", "abstract")


def plain(name: str) -> str:
    """A name with its marks as plain letters: "Fructose 1, 6-bisphosphate" and "fructose-1,6-bisphosphate" are one."""
    text = unicodedata.normalize("NFKC", str(name or "")).lower().replace("−", "-").replace("⁺", "+")
    text = re.sub(r"\([^)]*\)", " ", text)
    text = re.sub(r"(?<=\d)\s*,\s*(?=\d)", ",", text)
    return re.sub(r"[\s\-_]+", " ", text).strip(" .'\"")


def slug(name: str) -> str:
    text = plain(name).replace("+", " plus").replace("α", "alpha").replace("β", "beta").replace("γ", "gamma")
    # an accent goes from a Latin letter; the vowel signs of a Hindi, Tamil or Bangla word are its letters and stay
    text = "".join(c for c in unicodedata.normalize("NFKD", text) if not 0x300 <= ord(c) <= 0x36F)
    return "-".join("".join(c if unicodedata.category(c)[0] in "LNM" else " " for c in text).split()) or "bina-naam"


@functools.lru_cache(maxsize=4096)
def shape(smiles: str) -> tuple:
    """(the structure's key, whether it has twins): the first block of its InChIKey, the same for an acid and its salt, and
    whether two or more centres could turn the other way (glucose, galactose). ("", False) without RDKit or a smiles it
    can read."""
    try:
        from rdkit import Chem, RDLogger
        RDLogger.DisableLog("rdApp.*")
        mol = Chem.MolFromSmiles(str(smiles or ""))
        if mol is None or not mol.GetNumAtoms():
            return "", False
        return Chem.MolToInchiKey(mol).split("-")[0], len(Chem.FindMolChiralCenters(mol, includeUnassigned=True)) >= 2
    except Exception:
        return "", False


def key(smiles: str) -> str:
    return shape(smiles)[0]


@functools.lru_cache(maxsize=1)
def book() -> dict:
    """{"by_id": {id: entry}, "by_name": {plain name: id}, "by_key": {structure key: id}} from ``pehchaan.json``."""
    rows = json.loads(BOOK.read_text(encoding="utf-8"))["things"]
    out: dict = {"by_id": {}, "by_name": {}, "by_key": {}}
    for row in rows:
        for one in [row["id"], *(row.get("was") or [])]:
            out["by_id"][one] = row
        for name in row["names"]:
            out["by_name"].setdefault(plain(name), row["id"])
        for one in row.get("keys") or []:
            out["by_key"].setdefault(one, row["id"])
    return out


GENERIC = re.compile(r"\s+(?:ka |ke |ki )?(?:molecules?|ions?|gas|anu)$")     # "CO₂ molecule", "bicarbonate ion": the thing itself


def named_in_book(name: str) -> str:
    """The id of a name the book knows, "" when it does not."""
    names = book()["by_name"]
    one = plain(name)
    return names.get(one) or names.get(GENERIC.sub("", one)) or ""


def cid(name: str, *, smiles: str = "", kind: str = "") -> str:
    """The id of a thing: by its structure when it has one, else by its name, else a new id made from its name by rule."""
    known, (structure, twins) = book(), shape(smiles) if smiles else ("", False)
    named = named_in_book(name)
    if named and known["by_id"][named].get("class"):
        return named
    if structure:
        same = known["by_key"].get(structure)
        if same and (not twins or named == same):
            return same
        return f"anu.{structure.lower()}" + (f".{slug(name)}" if twins else "")
    return named or f"{kind if kind in KINDS else 'abstract'}.{slug(name)}"


def of_chhaya(chhaya: dict) -> dict:
    """{a thing's name in the vastu-kosh: its id}."""
    return {str(v.get("naam")): cid(str(v.get("naam")), smiles=str(v.get("smiles") or ""), kind=str(v.get("scale") or ""))
            for v in chhaya.get("vastu_kosh") or [] if str(v.get("naam") or "").strip()}


def clashes(chhaya: dict) -> list:
    """What a chhaya gets wrong about which thing is which: one thing listed under two names, or one name with a structure
    that is not that thing's."""
    out, seen = [], {}
    known = book()
    for v in chhaya.get("vastu_kosh") or []:
        name, smiles = str(v.get("naam") or ""), str(v.get("smiles") or "")
        if not name:
            continue
        one = cid(name, smiles=smiles, kind=str(v.get("scale") or ""))
        if one in seen:
            out.append(f"{seen[one]!r} and {name!r} are one thing ({one}); one name is the other's second name or its salt")
        seen.setdefault(one, name)
        named = named_in_book(name)
        if named and smiles and key(smiles) and (known["by_id"][named].get("keys") or [key(smiles)]).count(key(smiles)) == 0:
            out.append(f"{name!r} has another thing's structure: {smiles} is not {known['by_id'][named]['names'][0]}")
    return out


def of_names(names) -> dict:
    """{name: id} for any output's own names (a film's kit names, a game's labels, the terms of the notes)."""
    return {str(n): cid(str(n)) for n in names if str(n or "").strip()}


def of_film(chhaya: dict) -> dict:
    """{id: {"names": [...], "lines": [n, ...]}}: every thing a film shows and the lines it is on, from the film's chhaya. It
    is what a tap on a thing in the notes, a doubt asked of the tutor or a game's round needs to find the film's own line."""
    ids, out = of_chhaya(chhaya), {}
    near = {plain(n): n for n in ids}
    for row in chhaya.get("lines") or []:
        for name in row.get("cheezein") or []:
            known = near.get(plain(str(name)))
            one = ids[known] if known else cid(str(name))
            got = out.setdefault(one, {"names": [], "lines": []})
            if str(known or name) not in got["names"]:
                got["names"].append(str(known or name))
            if row.get("n") not in got["lines"]:
                got["lines"].append(row.get("n"))
    return out


def of_game(names) -> dict:
    """{id: {"names": [...]}} for the things a game names (``khel._game_terms``)."""
    out: dict = {}
    for name, one in sorted(of_names(names).items()):
        out.setdefault(one, {"names": []})["names"].append(name)
    return out


def in_text(text: str, own: dict | None = None) -> dict:
    """{id: the name as the text writes it} for every known thing a running text names; ``own`` adds a chapter's own things
    ({name: id}, ``of_chhaya``). The longest name wins ("glucose-6-phosphate", not "glucose"), and a name of three letters or
    fewer only as it is written ("PC", never the "pc" of another word)."""
    names = {n: row["id"] for row in book()["by_id"].values() for n in row["names"]}
    names.update({n: one for n, one in (own or {}).items() if len(n) >= 3})
    left, out = str(text or ""), {}
    for name in sorted(names, key=len, reverse=True):
        loose = r"[\s\-]*".join(re.escape(w) for w in re.split(r"[\s\-]+", name) if w)
        pattern = re.compile(r"(?<![\w⁺])" + loose + r"(?![\w⁺])", 0 if len(name) <= 3 else re.I)
        found = pattern.search(left)
        if found:
            out.setdefault(names[name], found[0])
            left = pattern.sub(lambda m: " " * len(m[0]), left)
    return out


def of_notes(notes: dict, own: dict | None = None) -> dict:
    """{id: {"names": [...], "cards": [k, ...]}}: what a question's note cards teach, by the film's and the game's ids."""
    out: dict = {}
    for k, card in enumerate((notes or {}).get("cards") or []):
        for one, said in in_text(f"{card.get('label') or ''}. {card.get('text') or ''}", own).items():
            got = out.setdefault(one, {"names": [], "cards": []})
            if said not in got["names"]:
                got["names"].append(said)
            got["cards"].append(k)
    return out


def milan(outputs: dict) -> dict:
    """What a heading's outputs share: {"everywhere": [ids], "only": {output: [ids]}} for {output: its ``cheezein``}. A thing
    the film teaches and the game or the notes never touch is seen here, by its id and not by a name that happens to
    match."""
    sets = {k: set(v or {}) for k, v in outputs.items()}
    if not sets:
        return {"everywhere": [], "only": {}}
    return {"everywhere": sorted(set.intersection(*sets.values())),
            "only": {k: sorted(v - set().union(*(w for j, w in sets.items() if j != k))) for k, v in sets.items()}}
