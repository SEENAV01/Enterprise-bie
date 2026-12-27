"""Hinglish says a thing in the word a student knows it by (NIYAM S-21, Navin, 27 December 2026).

His words, 10:30: "Hinglish mein ya to bahut hi jyada shudh hindi use ho rahi hai ya Hinglish mein hindi ke aise word use ho
rahe hai jinka kitab ke context mein script ke context mein meaning kuchh aur hai, English mein uske liye kayi words hain";
11:30, of the line "Jab ball apni direction reverse karti hai, uski velocity zero hoti hai": "mujhe exact wahi chahiye aise
hi". The writer says a line in plain English first (a point's ``english``), then in Hinglish with the same science words;
code here reads the two side by side and knows the words that have misled a reader (``do_matlab.json``).

Measured on Physics heading 2.2, whose words the writer changed in 60 of 201 lines that day: the two reads together name 52
of the 60 and 5 lines that were right (7 lines of the new wording, all of them right), so a finding is a question to the writer,
not an order; only "maan" for a number's value, Navin's own word, is a problem. The list was made on that heading: a new
heading is its real test.
"""
from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path

from .studio_film import SENTENCE_END as SENTENCE

LIST = Path(__file__).resolve().parent / "do_matlab.json"
# English that only sounds like a quantity: "each time" is har baar, "beyond a point" is ek had ke baad
IDIOM = re.compile(r"(?i)\b(?:each|every|this|last|first|second|third|next|some|many|any)\s+times?\b|\b(?:after|beyond|up to|at)\s+(?:a|some|one)\s+(?:certain\s+)?point\b|"
                   r"\bin\s+time\b|\bpart by part\b|\bone\s+\w+\s+at\s+a\s+time\b")


@lru_cache(maxsize=1)
def bank() -> dict:
    data = json.loads(LIST.read_text(encoding="utf-8"))
    data["read"] = [(re.compile(rf"(?i)(?<![a-z])(?:{w['word']})(?![a-z])"), w) for w in data["words"]]
    return data


def words(line: str) -> list:
    """The line's words that give way to English: [{"word", "say", "kind", "why"}], in the order they are said."""
    found = []
    for pattern, entry in bank()["read"]:
        for m in pattern.finditer(line or ""):
            found.append((m.start(), {"word": m.group(0).strip(), "say": entry["say"], "kind": entry["kind"],
                                      "why": entry.get("why") or "bookish: a student says it in English"}))
    return [entry for _, entry in sorted(found, key=lambda x: x[0])]


@lru_cache(maxsize=1)
def science() -> frozenset:
    """The everyday-looking English words that carry science, said in English whatever the chapter's term list holds."""
    words_ = bank()["science"]
    return frozenset(words_) | {w + "s" for w in words_}


def _stem(word: str) -> str:
    word = word.lower()
    for end in ("ies", "es", "ed", "ing", "s", "e", "y"):
        if word.endswith(end) and len(word) - len(end) >= 3:
            return word[:-len(end)]
    return word


def missing(english: str, hinglish: str, more=()) -> list:
    """The science words of a line's English that its Hinglish does not say (``more``: the chapter's own terms), in the
    English's order. "When the ball reverses direction" against "jab ball mudti hai": reverse, direction."""
    known = {_stem(w): w for w in list(bank()["science"]) + [w for t in more for w in re.findall(r"[A-Za-z]{4,}", t)]}
    said = {_stem(w) for w in re.findall(r"[A-Za-z]+", hinglish or "")}
    out = []
    for word in re.findall(r"[A-Za-z]+", IDIOM.sub(" ", english or "")):
        stem = _stem(word)
        if stem in known and stem not in said and known[stem] not in out:
            out.append(known[stem])
    return out


HAS = {"m": "ka uska iska apna jiska hamara tumhara bada chhota poora naya pehla doosra teesra kitna jitna itna utna wala".split(),
       "f": "ki uski iski apni jiski hamari tumhari badi chhoti poori nayi pehli doosri teesri kitni jitni itni utni wali".split()}


@lru_cache(maxsize=1)
def _genders() -> list:
    out = []
    for own, other in (("m", "f"), ("f", "m")):
        # "dekhte hain ki acceleration ..." is that, not "of": a verb before it
        said = rf"(?i)(?<!hain )(?<!hai )(?<!thi )(?<!tha )(?<!lo )(?<!karo )(?<!rakho )(?<!socho )(?<![a-z])({'|'.join(HAS[other])})\s+({'|'.join(bank()['ling'][own])})(?![a-z–-])(?!\s+(?:ka|ki|ke|wal[aie])\b)"
        out.append((re.compile(said), own))
    return out


def genders(line: str) -> list:
    """English words said in the other gender than BIE's one for them ("giri hui distance" in one heading, "chala hua
    distance" in another): [{"word", "say"}]. Only a word that agrees with it right before is read ("kitni distance")."""
    swap = {**dict(zip(HAS["m"], HAS["f"])), **dict(zip(HAS["f"], HAS["m"]))}
    return [{"word": m.group(0), "say": f"{swap[m.group(1).lower()]} {m.group(2)}"}
            for pattern, _ in _genders() for m in pattern.finditer(line or "")]


def pairs(point: dict) -> list:
    """[(sentence, its English)] of a point; the English is "" where the point has none or it does not split alike."""
    says, english = point.get("says") or [], point.get("english") or []
    out = []
    for n, line in enumerate(says):
        told = [s.strip() for s in SENTENCE.split(line or "") if s.strip()]
        mine = [s.strip() for s in SENTENCE.split(english[n] if n < len(english) else "") if s.strip()]
        out += list(zip(told, mine if len(mine) == len(told) else [""] * len(told)))
    return out


def form(points: list) -> list:
    """What is wrong with the heading's English lines (none when no point has any: a script from before the rule)."""
    if not any(p.get("english") for p in points):
        return []
    out = []
    for p in points:
        says, english = p.get("says") or [], p.get("english") or []
        if len(english) != len(says):
            out.append(f"{p.get('id')}: {len(english)} English lines for {len(says)} lines of says: one for each, written first (S-21)")
            continue
        for n, (line, plain) in enumerate(zip(says, english), 1):
            a, b = (len([s for s in SENTENCE.split(x or "") if s.strip()]) for x in (line, plain))
            if a != b:
                out.append(f"{p.get('id')} line {n}: {a} sentences in Hinglish, {b} in its English: the same line in both (S-21)")
    return out


def numbers(points: list) -> list:
    """The lines that say "maan" for the value of a number, Navin's own word (27 December 2026)."""
    return [f"{p.get('id')} line {n}: {w['word']!r} for a number: say {w['say']} (S-21, {w['why']})"
            for p in points for n, line in enumerate(p.get("says") or [], 1) for w in words(line) if w["kind"] == "number"]


def look(points: list, terms=()) -> list:
    """The lines for the writer to weigh: [(point id, line no. in the point, line, why)]."""
    out = []
    for p in points:
        english = p.get("english") or []
        for n, line in enumerate(p.get("says") or [], 1):
            why = [f"{w['word']!r}: say {w['say']} ({w['why']})" for w in words(line) if w["kind"] != "number"]
            why += [f"{g['word']!r}: say {g['say']!r} (one gender for a word in every heading)" for g in genders(line)]
            lost = missing(english[n - 1], line, terms) if len(english) >= n else []
            if lost:
                why.append(f"its English says {', '.join(lost)}, the Hinglish does not")
            if why:
                out.append((p.get("id"), n, line, "; ".join(why)))
    return out


def beside(part: dict) -> list:
    """The same words outside the spoken lines, where the notes and the screen take them from (job ph25-e: "maan" stood on in
    a fact after its line was changed): [(where, text, why)] of the heading's facts, its points' screen and terms."""
    rows = [(f"fact {f.get('id')}", str(f.get("fact") or "")) for f in part.get("facts") or [] if isinstance(f, dict)]
    for p in part.get("points") or []:
        rows += [(f"{p.get('id')} screen", str(p.get("screen") or ""))]
        rows += [(f"{p.get('id')} term {t.get('term')}", str(t.get("meaning") or "")) for t in p.get("terms") or [] if isinstance(t, dict)]
    return [(where, text, "; ".join(f"{w['word']!r}: say {w['say']}" for w in found))
            for where, text in rows for found in [words(text)] if found]
