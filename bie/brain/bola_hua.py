"""Said to happen, seen to happen: a stage on which molecules are seen close, read against the voice, line by line (31 December 2026, NIYAM TG-139).

Why. On 31 December 2026 a film of thirty-one lines was right in every fact and large on every screen, and nine of its lines did not show their own point: "O₂ bhi jod sakta hai" over an O₂ that joined nothing, "khud nahi badalta" over an enzyme that did nothing, "COOH"
written nowhere on the line that explains the word, and an enzyme with its name behind twenty lines that knew none. A person found them, looking without the sound. What he asked of each line can be asked by code, for the stage's own rows say what happens on them.

``chup`` takes those rows (``jod_tod.for_player``, ``anu_manch.for_player``) and the sentences, and says for each line what the voice tells and the picture does not do. A question tells of nothing, and what is said not to happen need not. Nothing is asked of an AI, and no chapter is known here."""
from __future__ import annotations

import re

from .sawaal import _plain

NAHI = re.compile(r"\bna\b")                    # "jo turant na toote": what is said not to happen
KHADA = re.compile(r"\b(?:jud[aei]|joda|jodi|jode|toot[aei]|toota|tooti|bandh[aei]|lag[aei]) (?:hua |hui |hue )?(?:hai|hain|ho|hota|hoti|hote|tha|the|thi)\b")      # "teen phosphate jude hain": so it stands, and nothing happens

NAAM_TODO = re.compile(r"\bnaam (?:ko )?(?:tod\w*|toot\w*|jod\w*|jud\w*)")      # a name is taken apart, and no molecule
BANDHAN = re.compile(r"\b(?:jud|jod|toot|tod|tut)\w*")      # on the stage of one molecule: an electron that it gets (``milna``) joins nothing


def _bol(text, enzyme) -> tuple:
    """(the line without the names of enzymes, as it is searched for groups; the same made plain and without what only stands so, for what happens)."""
    raw = enzyme.sub(" ", str(text).lower())
    return raw, NAAM_TODO.sub(" ", KHADA.sub(" ", _plain(raw)))


def chup_jod(jod: dict, sentences: list) -> list:
    """What the voice tells and a stage of joining and breaking molecules does not do."""
    from .anu_manch import ENZYME_KA, LEBAL, SHABD
    from .jod_tod import ABHI, JUDE, KHUD, SE_AAYA, TOOTE
    out = []
    for r, s in zip(jod["rows"], sentences):
        raw, bol = _bol(s["text"], ENZYME_KA)
        kya, n, khud = {c["kya"] for c in r["chaal"]}, r["n"], KHUD.search(bol)
        if "?" in str(s["text"]) or (ABHI.search(bol) or NAHI.search(bol)) and not khud:
            continue
        if khud and jod.get("enz") and not {"jod", "tod"} & kya:
            out.append(f"line {n}: it is said that the enzyme is as it was, and it is not seen at work")
        elif not khud and (m := JUDE.search(bol)) and not {"jod", "bhar", "gin"} & kya:
            out.append(f"line {n}: something joins ({m.group()}), and nothing is seen to join")
        if (m := TOOTE.search(bol)) and "tod" not in kya:
            out.append(f"line {n}: something breaks ({m.group()}), and nothing is seen to break")
        yahan = [a for k in {r.get("se"), *(c["tak"] for c in r["chaal"])} if k is not None for a in jod["scenes"][k]["anu"]]
        for g, rx in SHABD:
            if g in LEBAL and rx.search(raw):
                if not any(a["samooh"].get(g) for a in yahan):
                    out.append(f"line {n}: {g} is named, and nothing that stands there has it")
                elif SE_AAYA.search(bol) and len(rx.findall(raw)) > 1 and not any("←" in str(x[0]) for p in r["pal"] for x in p.get("samooh") or []):
                    out.append(f"line {n}: it is told where each {g} is from, and it is not shown")
    return out


def chup_anu(anu: dict, sentences: list) -> list:
    """What the voice tells and a stage with one molecule on it does not do."""
    from .anu_manch import ENZYME_KA, LEBAL, SHABD
    from .jod_tod import ABHI
    out = []
    for r, s in zip(anu["rows"], sentences):
        raw, bol = _bol(s["text"], ENZYME_KA)
        n = r["n"]
        if "?" in str(s["text"]) or ABHI.search(bol) or NAHI.search(bol):
            continue
        if (m := BANDHAN.search(bol)) and r["b"] is None and not any(h.get("de") for h in r["saath"]):
            out.append(f"line {n}: something joins or breaks ({m.group()}), and the molecule stays as it is")
        yahan = [anu["anu"][k] for k in (r["a"], r["b"]) if k is not None] + [anu["anu"][h["a"]] for h in r["saath"]]
        for g, rx in SHABD:
            if g in LEBAL and rx.search(raw):
                if not any(a["samooh"].get(g) for a in yahan):
                    out.append(f"line {n}: {g} is named, and nothing that stands there has it")
                elif not any(g in p["jalao"] for p in r["pal"]) and not any(x[1] == g for x in r.get("phir") or []):
                    out.append(f"line {n}: {g} is named, and it is not lit")
    return out
