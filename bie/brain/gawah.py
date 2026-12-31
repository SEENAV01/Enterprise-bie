"""Gawah: what a script says as a fact that nothing beside it vouches for: a number, a formula or a name (31 December 2026, after Astra's task 28).

A script is checked from the book's side: every item of the book is taught (``studio_script.problems``: "the facts of ... leave out the book's 680"). Nobody looked from the other side: this line says 75, and
who says so? BIE's writer already lists what his line rests on (the point's ``uses``: the facts with the book item of each; ``outside_book``; ``terms``; the items it ``teaches``; the points it ``recalls``). So
code can ask each number and each name of a line for its witness there. It asks no AI and says nothing about the truth of a fact that is listed: a fact marked as outside the book still needs a reader who knows.

``look(part, chapter, parts)`` gives [(point id, line number from 1, line, why)] for ``look_again``: lines to look at once more, never a problem that sends a script back. A number is asked for near the line (what the
point rests on, an earlier point it recalls, or what the heading has said before: it is asked for once); a name anywhere in the chapter or the script's own facts, for a name is not taken from one item. Where the chapter has the number elsewhere, the line says so.

Measured on BIE's own scripts of Biology 11 and of three headings of Physics 2: docs/roadmap/SEEKH_LOG.md, 31 December 2026, 18:45.
"""
from __future__ import annotations

import json
import re

SUB = str.maketrans("₀₁₂₃₄₅₆₇₈₉⁺⁻ᵢ−", "0123456789+-i-")
GHAAT = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")
MAANO = re.compile(r"(?i)\b(?:socho|sochiye|maan (?:lo|lijiye|liya)|jaise|agar|kalpana|misaal)\b")      # an example that the line itself sets up: its numbers are given and vouch for themselves
CHHOTE = {"1", "2"}                                   # "2 molecules": such a one is said everywhere and counted by ``kitne``
SAARANSH = {"recap", "summary", "link"}               # a point that gathers the heading rests on all of its facts


def saaf(text) -> str:
    """Small figures as figures, "P 700" as "P700", all in small letters."""
    text = re.sub(r"[⁰¹²³⁴-⁹]+", lambda m: "^" + m.group().translate(GHAAT), str(text or ""))
    return re.sub(r"\b([a-z]) (?=\d{2,}\b)", r"\1", text.translate(SUB).lower())


def ank(text) -> set:
    """The numbers written with figures: 680, 0.04, 1,000; 9.8 of "9.8t"; not the 2 of "v²", nor what a line works out itself ("10 × 4 = 40": ``kadam`` and ``ank`` do that working again)."""
    text = re.sub(r"(=\s*[-+]?)\d+(?:[.,]\d+)*", r"\1", saaf(text))
    return set(re.findall(r"(?<![\w.,^])\d+(?:[.,]\d+)*", text))


def naam(text) -> set:
    """The names and formulas: a word with a capital that does not begin its sentence, or one with a figure or two capitals in it."""
    out = set()
    for clause in re.split(r"(?<=[.?!:])\s+|[\"'“”‘’]", str(text or "")):
        for k, word in enumerate(re.findall(r"[^\s,;:.?!()|/]+", clause)):
            word = word.strip("-–")
            if re.search(r"[A-Z].*[A-Z0-9₀-₉]|[A-Za-z][₀-₉0-9]", word) or k and re.match(r"[A-Z][a-z]{3,}", word):
                out.add(word)
    return out


def _texts(x) -> list:
    return [x] if isinstance(x, str) else [t for v in (x.values() if isinstance(x, dict) else x if isinstance(x, list) else ()) for t in _texts(v)]


def _hai(number: str, text: str) -> bool:
    return bool(re.search(rf"(?<![\d.]){re.escape(number)}(?!\d|[.,]\d)", text))


def rests_on(point: dict, part: dict, chapter: dict) -> str:
    """All that a point says it rests on, as one text."""
    facts = {f.get("id"): f for f in part.get("facts") or [] if isinstance(f, dict)}
    items = chapter.get("items") or {}
    mine = list(facts.values()) if point.get("kind") in SAARANSH or point is (part.get("points") or [None])[-1] else [facts[u] for u in point.get("uses") or [] if u in facts]
    return " ".join([*(f"{f.get('fact') or ''} {f.get('term') or ''}" for f in mine), str(point.get("outside_book") or ""), json.dumps(point.get("terms") or [], ensure_ascii=False),
                     *(t for i in point.get("teaches") or [] for t in _texts(items.get(i)))])


def look(part: dict, chapter: dict, parts: list = ()) -> list:
    """The lines of one heading whose number or name has no witness: [(point id, line number, line, why)]. ``parts``: the script's headings so far, for what a point recalls."""
    every = [*parts, *([] if any(p is part for p in parts) else [part])]
    whose = {q.get("id"): (q, p) for p in every for q in p.get("points") or []}
    book = saaf(" ".join(_texts(chapter.get("items") or {})))
    known = " ".join([book, *(saaf(f"{p.get('misaal') or ''} " + " ".join(f"{f.get('fact') or ''} {f.get('term') or ''}" for f in p.get("facts") or [] if isinstance(f, dict))) for p in every)])
    out, kaha = [], ""                                               # what this heading has said so far: a number is asked for once
    for point in part.get("points") or []:
        near = " ".join([kaha, saaf(" ".join([rests_on(point, part, chapter), *(rests_on(*whose[i], chapter) for i in point.get("recalls") or [] if i in whose)]))])
        for n, line in enumerate(point.get("says") or [], 1):
            if MAANO.search(str(line)):
                near += " " + saaf(line)
            why = [f"the number {x} is in nothing this point rests on" + ("; the chapter has it elsewhere" if _hai(x, book) else ", nor in the chapter") for x in sorted(ank(line) - CHHOTE) if not _hai(x, near)]
            why += [f"the name {w} is neither in the chapter nor in the script's facts" for w in sorted(naam(line)) if not (hai := lambda x: saaf(x) in known or saaf(x) in near)(w) and not ("-" in w and all(map(hai, w.split("-"))))]
            near, kaha = near + " " + saaf(line), kaha + " " + saaf(line)
            if why:
                out.append((point.get("id"), n, str(line), "; ".join(why) + ": give its fact (kind extra, or outside_book) or take it out"))
    return out
