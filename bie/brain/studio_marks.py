"""A symbol's small letters on screen and in the voice (16 December 2026).

The book reader (``reading.py``) writes a small letter that Unicode has no subscript for after "_" (A_y, v_av, n_f, the
components of Physics 3 and Bohr's n_f of Chemistry 2) and a raised one after "^"; a group in braces holds more
(e^{-kt}). Every player (film, Living Book, both game players, PYQ) shows them as small letters below or above the line
through ``studio_marks.js``, which ``with_marks`` puts in each page's ``/*__MARKS__*/`` slot; the voice says the
letters apart ("A y"), never "underscore". This module is the same rule in Python, kept alike with the script by
``tests/test_studio_marks.py``.

What stays as written: a run of underscores (a blank to fill, "____"), words joined by "_" (more than three letters
before it, or a word of more than four letters or three digits after it: file_name, cause_effect), and any line with
a backtick (code).
"""
from __future__ import annotations

import re
import unicodedata
from pathlib import Path

SCRIPT = Path(__file__).with_name("studio_marks.js")
SLOT = "/*__MARKS__*/"
SIGNS = "+-−"
BARE = ")∆"          # a symbol on its own before a mark: (x+y)^2, the book's ∆_f H
SCRIPTS = set("⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻₀₁₂₃₄₅₆₇₈₉₊₋")


def _letter(c: str) -> bool:
    return unicodedata.category(c).startswith("L")


def _digit(c: str) -> bool:
    return unicodedata.category(c) == "Nd"


def _word(c: str) -> bool:
    return _letter(c) or _digit(c)


def _base(text: str, i: int):
    """Where the symbol before the mark at ``i`` begins, or None: at most three letters or digits (A, v, ΔH, mV, 10),
    perhaps with up to two raised or lowered digits or signs of its own (v², 2p¹), not joined to a word before them by
    "_"; or a ∆ or a closing bracket."""
    if text[i - 1] in BARE:
        return i - 1
    j = i
    while j > 0 and i - j < 2 and text[j - 1] in SCRIPTS:
        j -= 1
    end = j
    while j > 0 and _word(text[j - 1]):
        j -= 1
    if j == end or end - j > 3:
        return None
    if j > 0 and text[j - 1] == "_":
        return None
    return j


def _group(text: str, i: int, raised: bool):
    """(the group's letters, where it ends) after the mark at ``i``, or None: a group in braces, or a word of at most
    four letters or three digits standing alone (a raised one may start with a sign)."""
    k = i + 1
    sign = ""
    if raised and k < len(text) and text[k] in SIGNS:
        sign, k = text[k], k + 1
    if k < len(text) and text[k] == "{":
        end = text.find("}", k + 1)
        inner = text[k + 1:end] if end > k else ""
        if 1 <= len(inner) <= 12 and not any(c in "{}\n" for c in inner):
            return sign + inner, end + 1
        return None
    end = k
    if end < len(text) and _letter(text[end]):
        while end < len(text) and _letter(text[end]):
            end += 1
        longest = 4
    else:
        while end < len(text) and _digit(text[end]):
            end += 1
        longest = 3
    if end == k or end - k > longest or (end < len(text) and (_word(text[end]) or text[end] == "_")):
        return None
    return sign + text[k:end], end


def parts(text: str) -> list:
    """[(kind, text)] with kind "t" (as written), "sub" or "sup"; adjacent written pieces are joined."""
    text = text or ""
    out = []

    def add(kind, piece):
        if kind == "t" and out and out[-1][0] == "t":
            out[-1] = ("t", out[-1][1] + piece)
        elif piece or kind != "t":
            out.append((kind, piece))

    if "`" in text:
        return [("t", text)]
    at = i = 0
    while i < len(text):
        if text[i] in "_^" and i > 0:
            start = _base(text, i)
            found = _group(text, i, text[i] == "^") if start is not None else None
            if found:
                group, end = found
                add("t", text[at:i])
                add("sup" if text[i] == "^" else "sub", "−" + group[1:] if group.startswith("-") else group)
                at = i = end
                continue
        i += 1
    add("t", text[at:])
    return out or [("t", "")]


def marked(text: str) -> bool:
    return any(kind != "t" for kind, _ in parts(text))


def plain(text: str) -> str:
    """The words without the marks, the letters apart: A_y -> "A y", v_{av} -> "v av"."""
    return "".join(piece if kind == "t" else " " + piece for kind, piece in parts(text))


POWERS = {"2": ("स्क्वेयर", "squared"), "3": ("क्यूब", "cubed")}


def said(text: str, english: bool = False) -> str:
    """The line for the voice: a lowered letter said after its symbol (A_y -> "A y"), a raised 2 or 3 as squared or
    cubed, any other raised group as a power ("10 की पावर माइनस 3")."""
    if "_" not in text and "^" not in text:
        return text
    out = []
    for kind, piece in parts(text):
        if kind == "t":
            out.append(piece)
        elif kind == "sub":
            out.append(f" {piece} ")
        elif piece in POWERS:
            out.append(f" {POWERS[piece][1 if english else 0]} ")
        else:
            minus = "minus " if english else "माइनस "
            out.append((" to the power " if english else " की पावर ") + piece.replace("−", minus) + " ")
    return re.sub(r" {2,}", " ", "".join(out)).replace(" .", ".").replace(" ,", ",").strip()


def with_marks(page: str) -> str:
    """The page with ``studio_marks.js`` in its slot (a page without the slot is returned unchanged)."""
    return page.replace(SLOT, SCRIPT.read_text(encoding="utf-8"), 1) if SLOT in page else page
