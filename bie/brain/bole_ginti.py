"""Boli hui ginti: what a line counts, read from the line itself, so a counter on the screen never says another number.

12.2's and 12.6's films (21-22 December 2026) counted from the writer's note alone (``badlaav``) with one rule, "the last
number": on "pyruvic acid ke do molecule, har ek mein teen carbon" the screen counted six pyruvic acids, on "chaar glucose
todne padenge" eight glucoses, on "4 x 2 = 8 ATP" eight PGALs. A counter is a statement of science: it is shown only when
the line says that number of that thing (rule F-0a, dikhaya = bola), and the note only helps to name the thing.

``said(text, things)`` gives [{"n", "thing", "each"}] in the order spoken; ``things`` is {label: [names]}. ``each`` marks a
rate ("har glucose se do acetyl CoA", "ek-ek phosphate"), which is no total.
"""
from __future__ import annotations

import re

_ONES = ("ek do teen chaar paanch chhe saat aath nau das gyarah baarah terah chaudah pandrah solah satrah atharah unnees "
         "bees ikkees baees teis chaubees pachchees chhabbees sattaees atthaees untees tees iktees battees taintees "
         "chauntees paintees chhattees saintees adtees untalees chalees").split()
WORDS = {w: k for k, w in enumerate(_ONES, 1)}
WORDS.update({"char": 4, "panch": 5, "chhah": 6, "cheh": 6, "chah": 6, "aat": 8, "gyaarah": 11, "barah": 12, "pandhrah": 15,
              "solaah": 16, "unnis": 19, "bis": 20, "baais": 22, "teyees": 23, "chaubis": 24, "pachees": 25, "pachis": 25,
              "tis": 30, "battis": 32, "chhattis": 36, "adtis": 38, "chalis": 40, "pachaas": 50, "saath": 60, "sau": 100,
              "dono": 2, "teeno": 3, "chaaro": 4})
NOT_NUMBER = {"bis", "saath"}         # "bis yaani do" is a prefix and "saath" is "with": never read as 20 and 60
UNIT = {"molecule", "molecules", "atom", "atoms", "tukde", "tukda", "moti", "ion", "ions"}
CLAUSE = re.compile(r"[,;:.!?]|\s(?:aur|par|kyunki|isliye|toh|lekin|magar|jisme|yaani)\s")
TOKEN = re.compile(r"\d+(?=C\b)|\d[\d,]*(?:\.\d+)?|[A-Za-z\u00c0-\u024fα-ω][\w⁺⁻₀-₉ᵢ+'’]*|[=×+−,;:.!?-]")
LINKS = {"se", "ke", "ki", "ka", "ko", "mein", "ne", "aur", "baar", "guna"}     # a number never counts what stands beyond these
GINO = re.compile(r"(?i)\b([\w⁺⁻₀-₉]+)\s+gin(?:o|te|iye|ein)\b")     # "ab carbon gino: pehle chhe the"
REACH = 4                             # how many words after a number its thing may stand


def number(token: str):
    """The whole number a word says ("chhe", "12"), or None."""
    low = token.lower()
    if re.fullmatch(r"\d+", low):
        return int(low)
    return None if low in NOT_NUMBER else WORDS.get(low)


def said(text: str, things: dict) -> list:
    """What the line counts: [{"n", "thing", "each", "at"}] (``at``: where the number stands in it), in the order spoken, each number with the nearest thing it can count."""
    from .bole_naam import plain, words
    keys = {label: [[w for w in words(n)] for n in names if words(n)] for label, names in things.items()}

    def match(tokens: list, at: int):
        """(label, length) of the thing whose name starts at ``tokens[at]``."""
        best = ("", 0)
        for label, names in keys.items():
            for own in names:
                here = [plain(t) for t in tokens[at:at + len(own) + 1]]
                got = [h for h in here if h]
                stem = lambda w: re.sub(r"(?:on|s)$", "", w) if len(w) > 4 else w
                if got and stem(got[0]) == stem(own[0]) and all(any(stem(g) == stem(w) for g in got) for w in own) \
                        and len(own) > best[1]:
                    best = (label, len(own))
        return best
    out: list = []
    for m in re.finditer(r"\b(\d+)C\b", text or ""):              # "3C": three carbons
        label = next((k for k, names in keys.items() if any(n == ["carbon"] for n in names)), "")
        if label:
            out.append({"n": int(m[1]), "thing": label, "each": bool(re.search(r"\bhar\b", (text or "")[:m.start()].split(",")[-1])),
                        "at": m.start()})
    toks = [(t.group(0), t.start()) for t in TOKEN.finditer(text or "")]
    plainly = [t for t, _ in toks]
    asked = GINO.search(text or "")
    counting, told = (match([asked[1]], 0)[0] if asked else ""), False
    for i, (tok, at) in enumerate(toks):
        n = number(tok)
        if n is None:
            continue
        if n == 1 and i + 1 < len(toks) and plainly[i + 1].lower() == "bhi":
            continue                                               # "ek bhi carbon nahi gaya": none, not one
        twice = i + 2 < len(toks) and plainly[i + 1] == "-" and plainly[i + 2].lower() == tok.lower()     # "do-do"
        if i >= 2 and plainly[i - 1] == "-" and plainly[i - 2].lower() == tok.lower():
            continue                                               # the second half of "ek-ek"
        if i >= 1 and plainly[i - 1] == "-" or (not twice and i + 1 < len(toks) and plainly[i + 1] == "-"):
            continue                                               # "3-phosphoglyceric", "carbon-1": part of a name
        j, label = i + (3 if twice else 1), ""
        for k in range(j, min(len(toks), j + REACH)):
            word = plainly[k]
            if word == "×" and k == j:                             # "2 × Pyruvic acid": two of them
                continue
            if word in "=×+−,;:.!?" or number(word) is not None or word.lower() in LINKS:
                break
            label, _ = match(plainly, k)
            if label:
                break
        if not label and j < len(toks) and plainly[j].lower() in UNIT:      # "pyruvic acid ke do molecule"
            for k in range(i - 1, max(-1, i - 1 - REACH), -1):
                label, _ = match(plainly, k)
                if label:
                    break
        if not label and counting and not told:                    # the first number after "carbon gino"
            label, told = counting, True
        if not label:
            continue
        told = told or label == counting
        before = CLAUSE.split((text or "")[:at])[-1]
        out.append({"n": n, "thing": label, "each": twice or bool(re.search(r"(?i)\bhar\b", before)), "at": at})
    out.sort(key=lambda x: x["at"])
    return out


def totals(counts: list) -> list:
    """One number for each thing counted, in the order first said: its last total ("8 - 4 = 4 ATP" ends on 4), a rate only
    when no total is said. "One" is no count ("ek glucose se do PGAL" counts PGAL)."""
    got: dict = {}
    for x in counts:
        was = got.get(x["thing"])
        if was is None or was["each"] or not x["each"]:
            got[x["thing"]] = x
    return [x for x in got.values() if x["n"] != 1]
