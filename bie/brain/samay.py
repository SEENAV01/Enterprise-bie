"""When the voice says each word of a line (27 December 2026).

A line is written in Roman ("Δt = 0.01 s") and said from its Devanagari text ("डेल्टा टी बराबर ज़ीरो पॉइंट ज़ीरो वन सेकंड").
Until now a word's moment was read from where its letters stand in the Roman line: "0.01" is four letters there and four
words in the voice. Measured on the pauses of the voices of jobs ph23-a and ph23-b (50 pauses, 29 lines): 0.49 s off on
average and 1.2 s or more in one of ten; read from the voice's own words, 0.18 s and 0.26 s.

``Bola`` is a line's text that carries its voice text along; everything that times a word (``studio_film.said_at``) asks it.
"""
from __future__ import annotations

import difflib
import functools
import re
import unicodedata

WORD, STOP = 1.0, 5.0              # a word's own beat, and a comma's or a full stop's breath, in letters that sound
LEAD, TAIL = 0.12, 0.13            # the silence a clip opens and ends with, seconds

_CONS = {"क": "k", "ख": "k", "ग": "g", "घ": "g", "ङ": "n", "च": "c", "छ": "c", "ज": "j", "झ": "j", "ञ": "n", "ट": "t", "ठ": "t",
              "ड": "d", "ढ": "d", "ण": "n", "त": "t", "थ": "t", "द": "d", "ध": "d", "न": "n", "प": "p", "फ": "f", "ब": "b", "भ": "b",
              "म": "m", "य": "", "र": "r", "ल": "l", "ळ": "l", "व": "v", "श": "s", "ष": "s", "स": "s", "ह": "h", "ं": "n", "ँ": "n"}
# what a sign of the written line is in the voice: (how many words, how they sound)
SIGNS = {"=": (1, "brbr"), "×": (1, "nt"), "+": (1, "pls"), "−": (1, "mns"), "-": (0, ""), "/": (1, "b"), "÷": (1, "b"), "→": (1, "r"),
         "Δ": (1, "dlt"), "∝": (1, ""), "≈": (1, "lgbg"), "%": (1, "prtst"), "(": (0, "f"), "³": (1, "kb"), "²": (1, "skvr"),
         "°": (1, "dgr"), "√": (1, "rt"), "π": (1, "p"), "θ": (1, "tt"), "∞": (1, "nfnt")}
LETTER = {"x": "ks", "h": "c", "w": "dbl", "y": "v", "c": "s", "g": "j", "a": "", "e": "", "i": "", "o": "", "u": ""}
UNIT = {"m": "mtr", "s": "skd", "km": "klmtr", "h": "gt", "cm": "sntmtr", "kg": "klgrm", "g": "grm", "j": "jl", "n": "ntn"}
DIGIT = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")
PIECE = re.compile(r"[0-9]+(?:\.[0-9]+)?|[⁻⁺]?[¹⁰⁴-⁹]+|[₀-₉]+|[A-Za-z]+|[^\sA-Za-z0-9]")


def _sound(word: str) -> str:
    """A Devanagari word by its consonants ("सेकंड" and "second" are both "sknd")."""
    out = "".join(_CONS.get(c, "") for c in unicodedata.normalize("NFD", word))
    return re.sub(r"(.)\1+", r"\1", out)


def _roman(word: str) -> str:
    low = word.lower()
    for a, b in (("chh", "c"), ("ch", "c"), ("sh", "s"), ("kh", "k"), ("gh", "g"), ("th", "t"), ("dh", "d"), ("ph", "f"), ("bh", "b"),
                 ("jh", "j"), ("x", "ks"), ("q", "k"), ("w", "v"), ("z", "j"), ("ce", "se"), ("ci", "si"), ("cy", "sy")):
        low = low.replace(a, b if a != "ch" and a != "chh" else "\x01")
    low = re.sub(r"[aeiouy']", "", low.replace("c", "k").replace("\x01", "c"))
    return re.sub(r"(.)\1+", r"\1", low)


def _letters(word: str) -> int:
    """The letters of a Devanagari word that sound: its consonants and its vowels."""
    return sum(1 for c in unicodedata.normalize("NFD", word) if unicodedata.category(c)[0] in "LM" and c not in "़्ँं‍")


def pieces(text: str) -> list:
    """The written line in the pieces a voice says one after another: [(start, end, how many words, how it sounds or None)]."""
    out, before = [], ""
    for m in PIECE.finditer(text):
        p = m[0]
        if p[0] in "0123456789":
            whole, _, part = p.partition(".")
            n = (1 if len(whole) < 3 and int(whole) < 21 else 2) + (1 + len(part) if part else 0)
            out.append((m.start(), m.end(), n, None))
        elif p[0] in "₀₁₂₃₄₅₆₇₈₉":
            out.append((m.start(), m.end(), 1, None))
        elif p in SIGNS:
            n, sound = SIGNS[p]
            out.append((m.start(), m.end(), 1 if p == "(" and before.isalpha() and len(before) == 1 else n, sound))
        elif p.isascii() and p.isalpha():
            unit = UNIT.get(p.lower()) if re.search(r"[\d⁻¹²³/] ?$|\bm $", text[:m.start()]) else None
            out.append((m.start(), m.end(), 1, unit or (LETTER.get(p.lower(), _roman(p)) if len(p) == 1 else _roman(p))))
        elif p[0] in "⁻⁺¹⁰" or p in "⁴⁵⁶⁷⁸⁹":
            out.append((m.start(), m.end(), 0 if p[0] == "⁻" else 1, None))
        else:
            out.append((m.start(), m.end(), 0, None))          # a comma, a quote, a bracket: not said
        before = p
    return out


def _cost(piece: tuple, words: list) -> float:
    _, _, n, sound = piece
    k = len(words)
    if sound is None:
        return 0.45 * abs(k - n)
    if k == 0:
        return 0.5 * n + 0.4 * bool(sound and n)
    like = difflib.SequenceMatcher(None, sound, "".join(words), autojunk=False).ratio() if sound or any(words) else 1.0
    return 0.55 * abs(k - max(n, 1 if sound else 0)) + (1 - like)


@functools.lru_cache(maxsize=4096)
def moments(text: str, voice: str) -> tuple:
    """((start, end, share), ...): each piece of the written line and how far into its voice it begins, 0 to 1; the last
    entry closes the line at 1."""
    said, parts = re.findall(r"\S+", voice or ""), pieces(text)
    said = [w for w in said if re.search(r"[ऀ-ॿA-Za-z0-9]", w)]
    if not parts:
        return ((0, len(text), 0.0),)
    if not said:                                               # no voice text: each piece by how long it is to say
        size = [max(1, n) * (WORD + (4 if sound is None else max(1, 1.8 * len(sound)))) if n else 0.0 for _, _, n, sound in parts]
        size = [s + (STOP if text[a:b] in ",;:.?!" and text[b:b + 1] in " " else 0) for s, (a, b, _, _) in zip(size, parts)]
        begin = [sum(size[:i]) for i in range(len(size))]
    else:
        pure = [re.sub(r"[^ऀ-ॿA-Za-z0-9]", "", w) for w in said]
        sounds = [_sound(w) if re.search(r"[ऀ-ॿ]", w) else _roman(w) for w in pure]
        size, at = [], []
        for w, p in zip(said, pure):
            at.append(sum(size))
            size.append(WORD + (_letters(p) or len(p)) + (STOP if w[-1] in ",;:।?.!" else 0))
        at.append(sum(size) - (STOP if said[-1][-1] in ",;:।?.!" else 0))
        # which words of the voice each piece is: the cheapest way through both, in order
        far, best = float("inf"), [[0.0] + [float("inf")] * len(said)]
        back = []
        for i, piece in enumerate(parts):
            row, take = [far] * (len(said) + 1), [0] * (len(said) + 1)
            for j in range(len(said) + 1):
                for k in range(0, min(j, piece[2] + 3) + 1):
                    if best[i][j - k] < far:
                        c = best[i][j - k] + _cost(piece, sounds[j - k:j])
                        if c < row[j] - 1e-9:
                            row[j], take[j] = c, k
            best.append(row)
            back.append(take)
        j, begin = len(said), [0.0] * len(parts)
        for i in range(len(parts) - 1, -1, -1):
            j -= back[i][j]
            begin[i] = at[j]
        size = [at[-1]]
    total = sum(size) or 1.0
    return tuple((a, b, min(1.0, s / total)) for (a, b, _, _), s in zip(parts, begin)) + ((len(text), len(text), 1.0),)


class Bola(str):
    """A line as it is written, that knows what its voice says."""
    voice = ""

    @classmethod
    def of(cls, text: str, voice: str = "") -> "Bola":
        line = cls(text or "")
        line.voice = voice or ""
        return line

    def when(self, place: int, seconds: float) -> float:
        """The second at which the voice comes to the letter at ``place``."""
        share = next((s for a, b, s in moments(str(self), self.voice) if place < b), 1.0)
        return LEAD + share * max(0.1, seconds - LEAD - TAIL)


def place_of(on: str, line: str) -> int | None:
    """Where the line says exactly this word, number or sign ("x", "4" of "4.0", "Δt"): the whole of a number before the
    start of one, and that before a part of one; never the "10" inside "100". A number that stands by itself comes before
    one in a sign: the 0 of "0 = 20 − 10t" was heard at the 0 of "v0", and the line stood there a second too early (2.4 g
    line 40, 31 December 2026). None when it is not there."""
    word, low = re.escape(on.lower()), line.lower()
    if not word:
        return None
    ways = ([r"(?<![\w.])%s(?![\w.]*\w)", r"(?<![\d.])%s(?![\d.]*\d)", r"(?<![\d.])%s(?!\d)", r"(?<!\d)%s(?!\d)"] if on.replace(".", "").isdigit() else
            [r"(?<!\w)%s(?!\w)"])
    for way in ways:
        found = re.search(way % word, low)
        if found:
            return found.start()
    return None
