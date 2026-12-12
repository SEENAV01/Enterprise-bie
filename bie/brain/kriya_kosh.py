"""The kriya kosh: how a line's verb makes its thing move (part 6, step 2; Navin, 12 December 2026).

``kriya_kosh.json`` holds the families of the books' verbs (counted in the 94 files), each with its Hinglish words, its
English verbs, the manner the player plays (``how``) and the course principle behind it. ``family_of`` reads a scene
line and returns the family it says; ``manner_of`` the manner for its moving things. Code, not AI: the writer keeps
choosing a line's kriya, and its own words say how."""
from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path

KOSH = Path(__file__).with_name("kriya_kosh.json")


def _english(lemma: str) -> str:
    """A verb and its forms: absorb, absorbs, absorbed, absorbing; release, releases, released, releasing."""
    stem = lemma[:-1] if lemma.endswith("e") else lemma
    if lemma.endswith("y") and len(lemma) > 3 and lemma[-2] not in "aeiou":
        return rf"{lemma[:-1]}(?:y|ies|ied|ying)"
    return rf"(?:{re.escape(lemma)}|{re.escape(stem)}(?:es|ed|ing|s))" if stem != lemma else \
        rf"{re.escape(lemma)}(?:s|es|ed|ing|{re.escape(lemma[-1])}ed|{re.escape(lemma[-1])}ing)?"


@lru_cache(maxsize=1)
def families() -> tuple:
    data = json.loads(KOSH.read_text(encoding="utf-8"))
    out = []
    for f in sorted(data["families"], key=lambda f: f["pehle"]):
        words = re.compile(f["hinglish"], re.I)
        verbs = re.compile(r"\b(?:" + "|".join(_english(v) for v in f["angrezi"]) + r")\b", re.I) if f["angrezi"] else None
        out.append((f, words, verbs))
    return tuple(out)


QUOTED = re.compile(r"'[^']{1,80}'|\"[^\"]{1,80}\"|‘[^’]{1,80}’|“[^”]{1,80}”")


def found(text: str, moving: bool = True) -> list:
    """Every family the text says, in the kosh's order: [(family, the words that said it)]. Words in quotes are words
    put on the screen ('ACTIVATION OF ELECTRONS', 'JAGAANA'), not what the thing does. ``moving``: only the families
    with a manner for moving things (the others are drawn by the kriya's own engines)."""
    text = QUOTED.sub(" ", str(text or ""))
    hits = []
    for f, words, verbs in families():
        if moving and not f.get("how"):
            continue
        m = words.search(text) or (verbs.search(text) if verbs else None)
        if m:
            hits.append((f, m.group(0)))
    return hits


def family_of(*texts) -> dict | None:
    """The first family (by ``pehle``) that the first text saying any family says: a line's dekhna first, then its
    badlaav and raasta, the narration last."""
    for text in texts:
        hits = found(text)
        if hits:
            f, said = hits[0]
            return dict(f, said=said)
    return None


def manner_of(row: dict, line_text: str = "") -> dict | None:
    """The manner for a scene line's moving things: {"how", "naam", "said"}, or None when its words say no family."""
    f = family_of(row.get("dekhna"), " ".join(str(row.get(k) or "") for k in ("badlaav", "raasta")), line_text)
    return {"how": f["how"], "naam": f["naam"], "said": f["said"]} if f else None


CLAUSE = re.compile(r"[;,:]|\s(?:aur|phir|fir|then|and|jabki)\s", re.I)


def for_things(row: dict, line_text: str, names: dict) -> tuple:
    """Each thing its own verb: the line's dekhna is cut into clauses, and a clause's family goes to the things it
    names ("roshni gire; electron chamak kar upar uchhle": the light falls, the electron leaps). A clause that names
    nothing speaks of the things the clause before it named (Hindi drops the subject: "ek H⁺ ... badhe aur parat ke
    kinare atak jaaye"; "woh tel se takra kar wapas phisle"); a thing named by several clauses takes the family first
    in the kosh's order (the bounce before the glow of its charge). ``names`` maps a thing to the words that name it.
    Returns ({thing: manner}, the manner for the line's other things, the things the dekhna names)."""
    said, named, last = {}, set(), set()
    loose = None
    for clause in CLAUSE.split(QUOTED.sub(" ", str(row.get("dekhna") or ""))):
        here = {thing for thing, words in names.items()
                if any(re.search(rf"(?<![\w⁺⁻]){re.escape(w)}(?![\w⁺⁻])", clause, re.I) for w in words)}
        named |= here
        subject = here or last
        if here:
            last = here
        hits = found(clause)
        if not hits:
            continue
        f, word = hits[0]
        m = {"how": f["how"], "naam": f["naam"], "said": word, "pehle": f["pehle"]}
        if not subject:
            loose = loose or m
        for thing in subject:
            if thing not in said or m["pehle"] < said[thing]["pehle"]:
                said[thing] = m
    rest = family_of(" ".join(str(row.get(k) or "") for k in ("badlaav", "raasta")), line_text)
    line = {"how": rest["how"], "naam": rest["naam"], "said": rest["said"]} if rest else loose
    return said, line, named


def bhaav_of(how: str) -> dict | None:
    """The feeling at a manner's turn ({"who", "face", "line", "rank", ...}), or None (part 6, step 3)."""
    for f, _, _ in families():
        if f.get("how") == how and f.get("bhaav"):
            return dict(f["bhaav"], naam=f["naam"])
    return None


def hows() -> list:
    return [f["how"] for f, _, _ in families() if f.get("how")]
