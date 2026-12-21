"""Chemical names: every systematic name a text prints, read by OPSIN, the open IUPAC name-to-structure parser (books
half A, register R6's IUPAC part; 16 December 2026).

A name OPSIN cannot read is a misprint, a name the text layer broke, or an old name: Chemistry 8's "cholorethane",
"2,5-Dimethyhexane" and "1,2-Dichlorocthene" are each a letter or two off a real name. For each, BIE tries the
one-letter changes (a letter left out, one too many, one changed, two swapped) and keeps those OPSIN reads, the ones
the text itself uses first ("2,5-Dimethylhexane", "1,2-Dichloroethene"). A name it reads has a structure, and RDKit
gives its formula, so a formula printed beside the name in brackets is checked against it. An exercise that asks for
"the correct IUPAC name" prints wrong names on purpose: such a finding says so.

OPSIN: Daniel Lowe, https://github.com/dan2097/opsin, MIT licence; the release jar with its dependencies (commons-io
and log4j, Apache 2.0; dk.brics.automaton, BSD) is fetched once from the release page and checked by its sha256 into
``BIE_OPSIN`` (default ``~/.cache/bie/opsin``), and runs on Java (the machine's, or the jdk4py runtime of the studio
extra; the VM's runner fetches the jar when it installs the extras). Nothing is downloaded during a check: without Java
or the jar the register finds nothing (``available()`` says why). It calls no AI.

    python3 -m bie.brain.rasayan --fetch            # once, on a machine that may download
    python3 -m bie.brain.rasayan "2,5-Dimethyhexane" "ethanol (C₂H₅OH)"
"""
from __future__ import annotations

import hashlib
import os
import re
import shutil
import string
import subprocess
import sys
import tempfile
import urllib.request
from collections import Counter
from functools import lru_cache
from pathlib import Path

JAR = "opsin-cli-2.8.0-jar-with-dependencies.jar"
RELEASE = "https://github.com/dan2097/opsin/releases/download/2.8.0/" + JAR
SHA256 = "d25bc08f41b8f6fcd6f35e18ab83f3b8d9218cdb003d55c5f74aaefe2e0c68ab"      # read 16 December 2026
LICENCE = "OPSIN (Daniel Lowe) MIT; commons-io and log4j Apache 2.0; dk.brics.automaton BSD"
TIMEOUT = 240

# a word is a candidate when it is built as a compound's name: a chain's stem straight into its -an-, -en- or -yn-
# (pentane, but-2-ene, ethyne; Chemistry 9's misprint "Ethyene" too), a locant ("2-", "1,2-") or a substituent, and an
# ending a compound name has ("proportional" and "cyclone" are not built so)
STEM = re.compile(r"(?i)(?:meth|eth|prop|but|pent|hex|hept|oct|non|dec)(?:yl?)?(?:-?\d+(?:,\d+)*-)?(?:an|en|yn|adien|atrien)")
LOCANT = re.compile(r"(?<![A-Za-z])\d+(?:,\d+)*-[A-Za-z]")
GROUP = re.compile(r"(?i)chloro|bromo|iodo|fluoro|nitro|amino|hydroxy|methyl|ethyl|propyl|butyl|phenyl|vinyl|cyano|formyl")
ENDING = re.compile(r"(?i)(?:ane|ene|yne|anol|enol|ol|al|one|amine|amide|nitrile|oate|ide)$")
WORD = re.compile(r"[0-9A-Za-z,′'\-]+")
LOCANTS = re.compile(r"(?<=\d),\s+(?=\d+(?:,\s*\d+)*[-–][A-Za-z])")     # "2, 3-Dimethylpentane": the locants as one
DASH = re.compile(r"(?<=[A-Za-z0-9])–(?=[A-Za-z0-9])")         # "ethane–1,2–diol" printed with dashes
CUT = re.compile(r"(?<=[A-Za-z0-9])-[ \t]*\n[ \t]*(?=\d+(?:,\d+)*-|[a-z])")
# words that look like names and are not: plain words, classes of compounds, parts of a two-word name, polymers
NOT_NAMES = {"canonical", "hexagonal", "ethereal", "pentoxide", "hexachloride", "octahedral", "decimal", "phenomenal",
             "methodical", "periodical", "nonpolar", "nonmetal", "nonideal", "octane", "methane", "ethane", "propane",
             "butane", "pentane", "hexane", "benzene", "propanone", "ethanol", "methanol", "nitroprusside"}
CLASS_WORD = re.compile(r"(?i)alk(?:an|en|yn|yl|oxy)|^poly|^(?:di|tri|tetra)?halo|^aryl")
EXERCISE = re.compile(r"(?i)correct\s+iupac\s+name|which\s+of\s+the\s+following[^.?!]{0,80}iupac|iupac\s+names?\s+of\s+the\s+"
                      r"following|write\s+(?:the\s+)?iupac\s+names?")
FORMULA_AFTER = re.compile(r"\s*\(\s*([A-Z][A-Za-z0-9₀-₉()]*)\s*\)")


def folder() -> Path:
    return Path(os.environ.get("BIE_OPSIN") or Path.home() / ".cache" / "bie" / "opsin")


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def fetch(download: bool = True) -> Path | None:
    """The checked jar; downloaded once when allowed (``BIE_OPSIN_FETCH=0`` forbids it). None when missing or wrong."""
    path = folder() / JAR
    if not path.exists() and download and os.environ.get("BIE_OPSIN_FETCH", "1") != "0":
        path.parent.mkdir(parents=True, exist_ok=True)
        part = path.with_suffix(".part")
        try:
            with urllib.request.urlopen(RELEASE, timeout=120) as response, open(part, "wb") as out:
                while chunk := response.read(1 << 20):
                    out.write(chunk)
            if _sha256(part) != SHA256:
                part.unlink(missing_ok=True)
                return None
            part.replace(path)
        except OSError:
            part.unlink(missing_ok=True)
            return None
    return path if path.exists() and _sha256(path) == SHA256 else None


@lru_cache(maxsize=1)
def _jar() -> str | None:
    path = fetch(download=False)
    return str(path) if path else None


def java() -> str | None:
    """The Java to run OPSIN with: the machine's own, else the runtime the studio extra installs as a wheel (jdk4py: the
    VM has no Java and its runner no root; Navin, 21 December 2026, 22:06: "lga do java")."""
    found = shutil.which("java")
    if found:
        return found
    try:
        import jdk4py
        path = Path(jdk4py.JAVA)
        return str(path) if path.exists() else None
    except Exception:
        return None


def available() -> str:
    """"" when names can be read here, else why not."""
    if not java():
        return "no Java on this machine"
    if not _jar():
        return f"the OPSIN jar is not in {folder()} (python3 -m bie.brain.rasayan --fetch)"
    return ""


@lru_cache(maxsize=4096)
def _smiles_one(name: str) -> str:
    return smiles([name])[name]


def smiles(names) -> dict:
    """{name: SMILES, or "" when OPSIN cannot read it} for many names in one run of the parser."""
    names = [n for n in dict.fromkeys(names) if n and "\n" not in n]
    if not names:
        return {}
    if available():
        return {n: "" for n in names}
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as f:
        f.write("\n".join(names) + "\n")
        src = f.name
    try:
        run = subprocess.run([java(), "-jar", _jar(), "-osmi", src], capture_output=True, text=True, timeout=TIMEOUT)
    finally:
        os.unlink(src)
    lines = run.stdout.splitlines()
    if len(lines) < len(names):
        lines += [""] * (len(names) - len(lines))
    return {n: s.strip() for n, s in zip(names, lines)}


@lru_cache(maxsize=1)
def plain_words() -> frozenset:
    """Words the Biology, Physics and Geography books use (``kitab_suchi``): a word OPSIN cannot read that those books
    also use is a plain word ("cyclone", "proportional"), not a misprinted name."""
    import gzip
    import json
    from bie.brain.mel import SUCHI
    try:
        books = json.loads(gzip.decompress(SUCHI.read_bytes())).get("books") or {}
    except (OSError, ValueError):
        return frozenset()
    return frozenset(w for key, book in books.items() if not key.startswith("chemistry")
                     for chapter in (book.get("chapters") or {}).values() for w in chapter.get("vocab") or [])


def candidates(text: str) -> list:
    """[(start, end, name)] of the words built as systematic names."""
    out = []
    for m in WORD.finditer(text):
        word = m.group(0).strip("-,'′")
        if len(word) < 6 or word.lower() in NOT_NAMES or CLASS_WORD.search(word) or not ENDING.search(word):
            continue
        if not (STEM.search(word) or LOCANT.search(word) or GROUP.search(word)):
            continue
        start = m.start() + m.group(0).index(word)
        out.append((start, start + len(word), word))
    return out


def _tries(name: str) -> set:
    letters = string.ascii_lowercase
    tries = set()
    for i in range(len(name) + 1):
        for c in letters:
            tries.add(name[:i] + c + name[i:])
        if i < len(name):
            tries.add(name[:i] + name[i + 1:])
            for c in letters:
                tries.add(name[:i] + c + name[i + 1:])
        if i < len(name) - 1:
            tries.add(name[:i] + name[i + 1] + name[i] + name[i + 2:])
    for i, c in enumerate(name):                    # one letter moved: "cholorethane" is "chloroethane"
        rest = name[:i] + name[i + 1:]
        for j in range(len(rest) + 1):
            tries.add(rest[:j] + c + rest[j:])
    tries.discard(name)
    return tries


def repairs(name: str, near: str = "") -> list:
    """The names one letter away (left out, one too many, changed, two swapped, one moved) that OPSIN reads, those the
    nearby text uses first."""
    return _repairs_many([name], near)[name]


def formula(smi: str) -> str:
    """The molecular formula of a SMILES (RDKit), or "" when RDKit is missing or cannot read it."""
    try:
        from rdkit import Chem
        from rdkit.Chem.rdMolDescriptors import CalcMolFormula
    except ImportError:
        return ""
    mol = Chem.MolFromSmiles(smi) if smi else None
    return CalcMolFormula(mol) if mol is not None else ""


def _atoms(text: str) -> Counter | None:
    from bie.brain.hisaab import NotAFormula, atoms
    try:
        return atoms(text)
    except (NotAFormula, ValueError, KeyError):
        return None


def normal(text: str) -> str:
    """The text with its names whole: locants written apart joined ("2, 3-"), dashes inside a name read as hyphens
    ("ethane–1,2–diol"), and a name the line's end cut joined ("hexa-1,3-" / "dien-5-yne"). Lengths may change, so a
    finding's ``start`` counts in this text."""
    return CUT.sub("-", DASH.sub("-", LOCANTS.sub(",", text)))


def check(text: str) -> list[dict]:
    """Findings, shaped like the number engine's (``bie.brain.ank``): ``iupac`` (a name OPSIN cannot read, with the
    names one letter away that it reads) and ``formula`` (a name's formula against the one printed beside it)."""
    return check_many([text])[0]


def check_many(texts: list) -> list:
    """``check`` for many texts (a chapter's headings) with two runs of the parser in all: [findings per text]."""
    if available() or not any(texts):
        return [[] for _ in texts]
    texts = [normal(t or "") for t in texts]
    found = [candidates(t) for t in texts]
    read = smiles(name for f in found for _, _, name in f)
    bad = [name for name in dict.fromkeys(n for f in found for _, _, n in f) if not read.get(name)
           and re.sub(r"^[\d,]+-", "", name).lower() not in plain_words()]
    fixes = _repairs_many(bad, "\n".join(texts)) if bad else {}
    out = []
    for text, names in zip(texts, found):
        rows, seen = [], set()
        for start, end, name in names:
            if name in bad:
                if name in seen:
                    continue
                seen.add(name)
                why = f"OPSIN (the IUPAC name parser) cannot read '{name}'"
                why += (f"; one letter away it reads {', '.join(repr(f) for f in fixes[name][:4])}" if fixes.get(name)
                        else "; no name one letter away")
                if EXERCISE.search(text[max(0, start - 400):start]):
                    why += " (an exercise may print a wrong name on purpose: check the question)"
                rows.append({"kind": "iupac", "says": name, "start": start, "why": why, "fixes": fixes.get(name, [])[:4]})
                continue
            m = FORMULA_AFTER.match(text, end)
            if read.get(name) and m and m.group(1) != name:
                printed, made = _atoms(m.group(1)), formula(read[name])
                if printed is not None and made and printed != _atoms(made):
                    rows.append({"kind": "formula", "says": f"{name} ({m.group(1)})", "start": start,
                                 "why": f"{name} is {made} by its structure, not {m.group(1)}"})
        out.append(sorted(rows, key=lambda f: f["start"]))
    return out


def _repairs_many(names: list, near: str) -> dict:
    """``repairs`` for many names in one run of the parser."""
    tries = {name: _tries(name) for name in names}
    read = smiles(sorted({t for ts in tries.values() for t in ts}))
    used = set(w.lower() for w in WORD.findall(near))
    return {name: sorted((t for t in ts if read.get(t)), key=lambda n: (n.lower() not in used, abs(len(n) - len(name)), n))
            for name, ts in tries.items()}


def main(argv=None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if args[:1] == ["--fetch"]:
        path = fetch()
        print(path or "not fetched (no network, or the file did not match its sha256)")
        return 0 if path else 1
    why = available()
    if why:
        print(why)
        return 1
    for text in args:
        for f in check(text) or [{"why": "nothing found"}]:
            print(f"{text}: {f['why']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
