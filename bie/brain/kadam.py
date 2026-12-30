"""Kadam: the working a line writes out, done again by code (30 December 2026).

Why. A lesson's lines carry their arithmetic in plain sight: "Δx = 10.0 − 2.16 = 7.84 m, aur Δx/Δt = 7.84 ÷ 2.0 = 3.92 m s⁻¹". BIE had exact
arithmetic for the questions of old papers (``pyq_math``) and equation steps for its web blocks (``toolbox.adapters.maths``), and neither read a
script. Forty lines written for Astra's 21st task (30 December 2026) showed it: of 24 wrong ones BIE's checks of a script stopped none. His task named
the idea taken here, the first step where the two sides stop being equal; the reader and the rules are BIE's own.

It reads only what is written as working, and says nothing of the rest:

- a chain "a = b = c": each side with numbers is worked out exactly (fractions), and neighbours must be equal; a side rounded for the page is let
  pass when it is the rounding of the true value ("lagbhag" lets it be rough), and a value cut short without saying so is a ``minor`` finding;
- the same in words: "80 minus 100, yaani minus 20", "27.8 minus 0, bata 10, yaani lagbhag 2.8", "1.9225 ko 0.5 se bhaag do, toh 3.845",
  "250 ka 12 % yaani 30", and three measures beside "anupaat 6 : 3 : 2";
- an equation in one unknown and what is drawn from it: "0 = 20 − 10t₁, yaani t₁ = 2 s" (put back, it must hold); a step whose solution is not one
  of the step before is wrong ("3y + 4 = 19, isliye 3y = 23"); one that loses a solution is ``minor`` ("y² = 7y, toh y = 7" loses 0), and so is an
  "identity" that holds for one value only ("(y + 2)² = y² + 4"); a step between two equations of the same letters ("x = (v² − v₀²)/2a, yaani
  v² = v₀² + 2ax") is tried with values for the letters;
- a formula simplified: "v = 0.08 × 3t² = 0.24t²" must be the same for every t.

Units: sides are taken equal when they agree as printed or in SI ("2 m + 50 cm = 2.5 m"). Whether the right formula was chosen, or months were taken for
years, is not seen here. No AI is asked."""
from __future__ import annotations

import math
import re
from fractions import Fraction

from bie.brain import ank

SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺", "0123456789-+")
VULGAR = {"½": Fraction(1, 2), "¼": Fraction(1, 4), "¾": Fraction(3, 4), "⅓": Fraction(1, 3), "⅔": Fraction(2, 3), "⅛": Fraction(1, 8)}
SUB = "₀₁₂₃₄₅₆₇₈₉ₐₑₓₘₙₛₜᵢⱼₖ"
LOOSE = Fraction(5, 100)                        # "lagbhag" may be this far off
SENTENCE = re.compile(r"(?<=[.?!।])\s+|\n+")
WORDS = ((re.compile(r"\bminus\b", re.I), "−"), (re.compile(r"\bplus\b", re.I), "+"), (re.compile(r"\binto\b", re.I), "×"),
         (re.compile(r",?\s*\bbata\b", re.I), " ⁄ "), (re.compile(r"(?<=\d)\s+bhaag\s+(?=[\d−-])", re.I), " ÷ "),
         (re.compile(r"(?<=\d)\s+guna\s+(?=[\d−-])", re.I), " × "),
         (re.compile(r"(?<=\d)\s+(?:hai|hain|hua|hue|hota hai|hote hain)\s*,?\s*yaani\b", re.I), ", yaani"),
         (re.compile(r",?\s*\btoh\s+(?:(?:yeh|woh|kul|jawab)\s+)?(?=(?:lagbhag\s+)?(?:[−+-]\s*)?\d[\d.,]*\s*(?:[^\d\s.,;]+\s+){0,3}?"
                     r"(?:hua|hue|hui|hota|hoti|aata|aati|aaya|aayi|bana|bane|banta|milta|mila|nikla|nikle|nikli)\b)", re.I), ", yaani "), (re.compile(r"\bek (lakh|crore|hazaar|hazar)\b", re.I),
          lambda m: {"lakh": "100000", "crore": "10000000"}.get(m.group(1).lower(), "1000")))
HINT = re.compile(r"(\d)\s*(ghante|ghanta|ghanton)\b", re.I)
ROUGH = re.compile(r"(?:lagbhag|kareeb|qareeb|takreeban|about|approximately|~|≈)\s*", re.I)
FILL = re.compile(r"(?:theek|kul|sirf|poore|seedha)\s+", re.I)
STEP = re.compile(r"\b(?:yaani|toh|isliye|matlab|hence|therefore)\b|⇒|→|=>", re.I)
JOINED = re.compile(rf"(?:\b(?:bhaag|guna|jod|mein)|[\d⁺⁻)][^\s,;:]*\s+aur|\S*[\d{SUB}⁺⁻][^\s,;:]*)\s*$", re.I)      # what stands before a working that is only its tail
LINK = re.compile(r"\b(?:yaani|toh|isliye|matlab|se|ya|or|so|hence|therefore|aata|milta|deta|ban|nikla|nikli|hoga|bacha|bas)\b|⇒|→|=>", re.I)
NUMBER = re.compile(r"\d{1,3}(?:,\d{2,3})+(?:\.\d+)?|\d+(?:\.\d+)?|\.\d+")
SYMBOL = re.compile(rf"[ΔδdΣ]?[A-Za-zΑ-Ωα-ω][\u0304\u0305]?(?:[{SUB}]+|_[A-Za-z0-9]+)?['′]?")
COMMON = {"aur", "ka", "ki", "ke", "ko", "se", "to", "toh", "hai", "me", "do", "is", "us", "ye", "wo", "ya", "na", "kya", "jo", "hum", "ek", "par", "pe", "tak"}
FUNCTIONS = {"sin", "cos", "tan", "log", "ln", "lim", "exp", "sec", "cot", "cosec"}
SAMPLES = [Fraction(n, d) for n, d in ((2, 1), (3, 7), (-5, 3), (11, 4), (-7, 2), (13, 5))]
SHAPE = 6                                       # an unknown is read up to this power


class Unread(ValueError):
    """Not a working this module can read."""


# ---- a side of an equation -------------------------------------------------------------------------------------
class Side:
    """One side: its text, its tree, the unknowns in it, and whether the line calls it rough."""

    def __init__(self, text: str, tree, rough: bool = False):
        self.text, self.tree, self.rough = " ".join(text.split()), tree, rough
        self.names = sorted(_names(tree))
        self.plain = tree[0] in ("num", "unit") or tree[0] == "neg" and tree[1][0] in ("num", "unit")
        self.name = tree[1] if tree[0] == "sym" else None

    def value(self, env=None, si=False, push=None) -> Fraction:
        return _work(self.tree, env or {}, si, push)

    def span(self, env=None, si=False, whole=False) -> tuple:
        """The least and the most the side can be when each number printed with decimals was rounded for the page."""
        return tuple(f(self.value(env, si, (way, whole)) for way in ("less", "more", None)) for f in (min, max))


def _names(t) -> set:
    return {t[1]} if t[0] == "sym" else set().union(*[_names(x) for x in t[1:] if isinstance(x, tuple)], set())


def _work(t, env, si, push) -> Fraction:
    kind = t[0]
    if kind == "num":
        v, ulp, has = t[1], t[2], t[3]
        if push and push[0] and (has or push[1]):
            return v + (ulp / 2 if push[0] == "more" else -ulp / 2)
        return v
    if kind == "sym":
        if t[1] not in env:
            raise Unread(t[1])
        return env[t[1]]
    if kind == "unit":
        v = _work(t[1], env, si, push)
        return v * t[2] if si else v
    if kind == "neg":
        return -_work(t[1], env, si, push)
    if kind == "root":
        v = _work(t[1], env, si, push)
        if v < 0:
            raise Unread("√ of less than nothing")
        a, b = math.isqrt(v.numerator), math.isqrt(v.denominator)
        return Fraction(a, b) if a * a == v.numerator and b * b == v.denominator else Fraction(math.sqrt(v))
    a = _work(t[1], env, si, push)
    if kind == "pow":
        if a == 0 and t[2] <= 0 or abs(t[2]) > 60:
            raise Unread("a power")
        return a ** t[2]
    b = _work(t[2], env, si, push)
    if kind == "/":
        if b == 0:
            raise Unread("divided by zero")
        return a / b
    return a + b if kind == "+" else a - b if kind == "-" else a * b


def _exact_end(v: Fraction) -> bool:
    d = v.denominator
    for p in (2, 5):
        while d % p == 0:
            d //= p
    return d == 1


# ---- reading ---------------------------------------------------------------------------------------------------
def _tokens(s: str) -> list:
    """The line as tokens: ("num", value, ulp, has decimals), ("sym", name), ("op", + - * / ⁄), ("pow", n), ("(",), (")",), ("root",),
    ("unit", factor), ("eq", rough), ("yaani", rough) and ("end",) for all that is not working. Each ends with its place in the line."""
    out, i = [], 0

    def add(*t, to):
        nonlocal i
        out.append((t, i, to))
        i = to

    def last():
        return out[-1][0][0] if out else "end"

    while i < len(s):
        ch = s[i]
        if ch.isspace():
            i += 1
            continue
        glued = i > 0 and not s[i - 1].isspace()
        if last() in ("num", "sym", ")", "pow") and not (glued and last() in ("num", "pow") and SYMBOL.match(s, i) and not _unit(s, i, True)):
            got = _unit(s, i, glued)
            if got and not (last() == "sym" and not _sure(got[0])):
                add("unit", Fraction(got[1]).limit_denominator(10 ** 12), to=got[2])
                continue
        m = NUMBER.match(s, i)
        if m and not (glued and s[i - 1].isalpha()):
            t = m.group().replace(",", "")
            places = len(t.partition(".")[2])
            add("num", Fraction(t if t[0] != "." else "0" + t), Fraction(1, 10 ** places), "." in t, to=m.end())
        elif ch in VULGAR:
            add("num", VULGAR[ch], Fraction(0), False, to=i + 1)
        elif ch in "⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺":
            m = re.compile(r"[⁻⁺]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+").match(s, i)
            add(*(("pow", int(m.group().translate(SUP))) if m else ("bad",)), to=m.end() if m else i + 1)
        elif s.startswith("**", i) or ch == "^":
            m = re.compile(r"(?:\*\*|\^)\s*\(?\s*([−-]?\d+)\s*\)?").match(s, i)
            add(*(("pow", int(m.group(1).replace("−", "-"))) if m else ("bad",)), to=m.end() if m else i + 1)
        elif ch == "√":
            add("root", to=i + 1)
        elif ch in "([{":
            add("(", to=i + 1)
        elif ch in ")]}":
            add(")", to=i + 1)
        elif s.startswith("=>", i):
            add("eq", False, to=i + 2)
        elif ch in "=≈":
            m = ROUGH.match(s, i + 1 + len(s[i + 1:]) - len(s[i + 1:].lstrip()))
            add("eq", ch == "≈" or bool(m), to=m.end() if m else i + 1)
        elif ch in "+−×*·⋅÷/⁄" or ch == "-" and re.match(r"-\s*[\d(√½A-Za-z]", s[i:]) and (not glued or last() in ("(", "op") or s[i + 1:i + 2].isdigit() and last() in ("num", "pow", ")")):
            add("op", {"−": "-", "×": "*", "·": "*", "⋅": "*", "÷": "/"}.get(ch, ch), to=i + 1)
        elif re.compile(r",?\s*yaani\b", re.I).match(s, i) or ch == "," and re.compile(r",\s*yaani\b", re.I).match(s, i):
            m = re.compile(r",?\s*yaani\s*", re.I).match(s, i)
            f = FILL.match(s, m.end())
            r = ROUGH.match(s, f.end() if f else m.end())
            add("yaani", bool(r), to=(r or f or m).end())
        elif last() == "num" and ch in "xX" and re.match(r"[xX]\s*[\d(]", s[i:]) and not glued:
            add("op", "*", to=i + 1)
        elif ch.isalpha():
            word = re.compile(rf"[A-Za-zΑ-Ωα-ωΔ\u0304\u0305{SUB}_0-9'′]+").match(s, i)
            if not word:
                add("end", to=i + 1)
                continue
            w = word.group()
            letters = re.sub(rf"[{SUB}\u0304\u0305'′]|_[A-Za-z0-9]+", "", w)
            if letters.lower() in FUNCTIONS or re.fullmatch(r"d[a-z]|d", letters) and re.match(r"\s*/\s*d[a-z]", s[word.end():]):
                add("bad", to=word.end())
            elif letters.lower() == "barabar" and (last() == "sym" or last() in ("num", ")", "unit", "pow") and re.match(r"\s*(?:lagbhag\s*)?[−-]?\s*\d", s[word.end():]) and _worked(out)):
                r = ROUGH.match(s, word.end() + len(s[word.end():]) - len(s[word.end():].lstrip()))
                add("eq", bool(r), to=r.end() if r else word.end())
            elif len(letters) == 1 or len(letters) == 2 and letters[0] in "Δδ":
                add("sym", w, to=word.end())
            elif len(letters) == 3 and letters[1] in "Δδ" and letters[0].isascii():
                out.append((("sym", letters[0]), i, word.end()))
                add("sym", w[1:], to=word.end())
            elif len(letters) <= 3 and letters.isascii() and letters.islower() and (glued and last() in ("num", "pow", ")", "op", "(") or last() in ("op", "eq", "(")) \
                    and (re.match(r"\s*(?:[+−×÷/=)\],;.⁰-⁹²³]|$|\s[−-]\s)", s[word.end():]) or last() == "op" and letters not in COMMON):
                for one in SYMBOL.findall(w):
                    out.append((("sym", one), i, word.end()))
                i = word.end()
            else:
                add("end", to=word.end())
        else:
            add("end", to=i + 1)
    return out


def _unit(s: str, i: int, glued: bool):
    """A unit that stands here: (text, factor, end), or None. A letter glued to a number ("10x", "5t²") is an unknown, not a unit."""
    m = HINT.match(s, max(0, i - 2)) if not glued else None
    got, stop = ank._read_unit(s, i)
    if got is None:
        word = re.compile(r"\s*(ghante|ghanta|ghanton)\b", re.I).match(s, i)
        return (word.group(1), 3600.0, word.end()) if word else None
    if glued and (len(got.text) == 1 and got.text not in "%°" or got.text[0] == "/"):
        return None
    if re.fullmatch(r"[a-z]{2,3}", got.text) and got.text in ("ha", "at", "as", "do"):
        return None
    del m
    return got.text, got.factor, stop


def _worked(tokens: list) -> bool:
    """Is a sign of working already in the run that ends here?"""
    for t in reversed(tokens):
        if t[0][0] in ("end", "eq", "yaani"):
            return False
        if t[0][0] == "op":
            return True
    return False


def _sure(unit: str) -> bool:
    """A unit that cannot be another unknown standing beside the first ("t m/s" is t in m/s; "v t" is not v tonnes)."""
    return len(unit) > 1


def _side(tokens: list, s: str, rough: bool) -> Side | None:
    if not tokens or any(t[0][0] in ("bad", "end") for t in tokens):
        return None
    at = 0

    def peek(k=0):
        return tokens[at + k][0] if at + k < len(tokens) else ("stop",)

    def take():
        nonlocal at
        at += 1
        return tokens[at - 1][0]

    def atom():
        t = take()
        if t[0] == "num":
            node = t
        elif t[0] == "sym":
            node = ("sym", t[1])
            inside = _called(tokens, at)
            if inside:                          # x(t₁), x(4.0): the value at a moment, a name of its own
                node = ("sym", t[1] + s[tokens[at][1]:tokens[inside][2]].replace(" ", ""))
                nonlocal_to(inside + 1)
        elif t[0] == "(":
            node = total()
            if take()[0] != ")":
                raise Unread("a bracket")
        elif t[0] == "root":
            node = ("root", power())
            return node
        else:
            raise Unread(str(t))
        return node

    def nonlocal_to(k):
        nonlocal at
        at = k

    def power():
        node = atom()
        while peek()[0] in ("pow", "unit"):
            t = take()
            node = ("pow", node, t[1]) if t[0] == "pow" else ("unit", node, t[1])
        return node

    def signed():
        if peek()[0] == "op" and peek()[1] in "+-":
            sign = take()[1]
            inner = signed()
            return ("neg", inner) if sign == "-" else inner
        return power()

    def beside(near):
        """Is the next thing multiplied by standing beside this one: 2t, 5(t − 1); ``near``: with no space between, as in v₀²/2a."""
        t = peek()
        if t[0] not in ("num", "sym", "(", "root") or not at or tokens[at - 1][0][0] in ("op", "("):
            return False
        if near and tokens[at][1] > tokens[at - 1][2]:
            return False
        if t[0] == "num" and tokens[at - 1][0][0] != ")":
            raise Unread("two numbers side by side")
        return True

    def product():
        node = signed()
        while True:
            t = peek()
            if t[0] == "op" and t[1] in "*/":
                take()
                part, one = signed(), True
                while t[1] == "/" and beside(True):     # v²/2a is v²/(2a), and 1/2gt² could be either
                    if node[0] == "num" and one and part[0] == "num":
                        raise Unread("a half of, or one over")
                    part, one = ("*", part, power()), False
                node = (t[1], node, part)
            elif beside(False):
                node = ("*", node, power())
            else:
                return node

    def total():
        node = product()
        while peek()[0] == "op" and peek()[1] in "+-":
            sign = take()[1]
            node = (sign, node, product())
        return node

    try:
        node = total()
        if peek()[0] == "op" and peek()[1] == "⁄":
            take()
            node = ("/", node, total())
        if at != len(tokens):
            return None
    except (Unread, IndexError):
        return None
    return Side(s[tokens[0][1]:tokens[-1][2]], node, rough)


def _called(tokens: list, at: int) -> int | None:
    """The closing bracket's place when a bracket glued to a letter holds one number or one name alone, as x(4.0) does."""
    if at < len(tokens) and tokens[at][0][0] == "(" and at and tokens[at][1] == tokens[at - 1][2]:
        end = at + 2
        if end < len(tokens) and tokens[at + 1][0][0] in ("num", "sym"):
            if tokens[end][0][0] == "unit":
                end += 1
            if end < len(tokens) and tokens[end][0][0] == ")":
                return end
    return None


def _signs(sentence: str) -> str:
    """The words for signs as signs: minus, plus, into, bata, ek lakh."""
    for pattern, to in WORDS:
        sentence = pattern.sub(to, sentence)
    return sentence


def chains(sentence: str) -> list:
    """Every chain of a sentence: a list of sides (None for one that cannot be read), and where it starts and ends."""
    s = _signs(sentence)
    tokens = _tokens(s)
    out, run = [], []

    def close():
        nonlocal run
        cut = [k for k, t in enumerate(run) if t[0][0] in ("eq", "yaani")]
        eqs = [k for k in cut if run[k][0][0] == "eq"]
        pieces = []
        if cut and eqs:                         # "a = b, yaani c = d" are two chains; "yaani" is "=" only where a bare working goes before it
            start = 0
            for k in cut:
                if run[k][0][0] == "yaani":
                    pieces.append(run[start:k])
                    start = k + 1
            pieces.append(run[start:])
        elif cut:
            pieces = [run]
        for piece in pieces:
            sides, start, rough = [], 0, False
            for k, t in enumerate(piece + [(("eq", False), 0, 0)]):
                if t[0][0] in ("eq", "yaani"):
                    sides.append(_side(piece[start:k], s, rough))
                    start, rough = k + 1, t[0][1]
            word = not any(t[0][0] == "eq" for t in piece)
            if word and not (sides[0] and sides[0].tree[0] in "+-*/" and len(sides) > 1 and sides[1] and sides[1].plain):
                continue
            if len(sides) > 1:
                out.append((sides, piece[0][1] if piece else 0, piece[-1][2] if piece else 0))
        run = []

    for t in tokens + [(("end",), len(s), len(s))]:
        if t[0][0] == "end":
            # a comma may stand before "yaani", which is a token of its own; any other word or mark ends the working
            close()
        else:
            run.append(t)
    return [(sides, a, b, s) for sides, a, b in out]


# ---- judging ---------------------------------------------------------------------------------------------------
def _show(v: Fraction) -> str:
    if v.denominator == 1:
        return str(v.numerator)
    f = float(v)
    return f"{f:.6g}"


def _equal(a: Side, b: Side, loose_a: bool) -> tuple:
    """("same" | "rounded" | "short" | "off", what the first side is). ``short``: cut without saying so, though its value ends by itself."""
    best = "off"
    rank = {"same": 0, "rounded": 1, "short": 2, "off": 3}
    for si in (False, True):
        try:
            x, y = a.value(si=si), b.value(si=si)
        except Unread:
            continue
        if abs(x - y) <= abs(x) * Fraction(1, 10 ** 9):
            return "same", x
        rough = a.rough or b.rough
        lo, hi = b.span(si=si, whole=b.plain)
        lo2, hi2 = a.span(si=si, whole=a.plain) if loose_a else (x, x)
        got = "off"
        if lo2 <= hi and lo <= hi2:
            got = "rounded" if rough or loose_a or not _exact_end(x) or _rooted(a.tree) or b.tree[0] == "root" else "short"
        elif rough and abs(x - y) <= abs(x) * LOOSE:
            got = "rounded"
        best = min(best, got, key=rank.get)
    return best, a.value()


def _rooted(t) -> bool:
    return t[0] == "root" or any(_rooted(x) for x in t[1:] if isinstance(x, tuple))


def _found(kind: str, says: str, why: str, start: int, minor: bool = False) -> dict:
    return {"kind": kind, "key": kind, "says": says.strip(), "start": start, "why": why, **({"minor": True} if minor else {})}


def _shape(a: Side, b: Side, x: str, env: dict | None = None) -> list | None:
    """The coefficients of a − b in the unknown x (the other letters given), lowest power first; None when it is not a polynomial of a small power."""
    points = [Fraction(n) for n in range(1, SHAPE + 4)]
    try:
        values = [a.value({**(env or {}), x: p}) - b.value({**(env or {}), x: p}) for p in points]
    except Unread:
        return None
    n = SHAPE + 1
    rows = [[p ** k for k in range(n)] + [v] for p, v in zip(points[:n], values[:n])]
    for c in range(n):
        pivot = next(r for r in range(c, n) if rows[r][c] != 0)
        rows[c], rows[pivot] = rows[pivot], rows[c]
        rows[c] = [v / rows[c][c] for v in rows[c]]
        for r in range(n):
            if r != c and rows[r][c]:
                k = rows[r][c]
                rows[r] = [v - k * w for v, w in zip(rows[r], rows[c])]
    coeffs = [row[-1] for row in rows]
    for p, v in zip(points[n:], values[n:]):
        if sum(k * p ** j for j, k in enumerate(coeffs)) != v:
            return None
    while coeffs and coeffs[-1] == 0:
        coeffs.pop()
    return coeffs


def _follows(first: tuple, then: tuple) -> bool | None:
    """Does an equation in several letters follow from the one before it? The other letters are given values, one is worked out from each. None: cannot say."""
    names = sorted(set(first[0].names) | set(first[1].names))
    for most in (2, 3):                         # a letter to the first power in both, if there is one
        for x in names:
            held = []
            for i in range(4):
                env = {n: SAMPLES[(i + j) % 6] + 3 for j, n in enumerate(names) if n != x}
                one, two = _shape(*first, x, env), _shape(*then, x, env)
                if not one or not two or not 1 < len(one) <= most or not 1 < len(two) <= most:
                    break
                here, there = _roots(one), _roots(two)
                if here is None or there is None or not there:
                    break
                held.append(all(any(_near(r, q, Fraction(0)) for q in here) for r in there))
            else:
                return all(held)
    return None


def _roots(c: list) -> list | None:
    """The real solutions of a polynomial of power one or two; None for a higher one."""
    if len(c) == 2:
        return [-c[0] / c[1]]
    if len(c) == 3:
        d = c[1] ** 2 - 4 * c[2] * c[0]
        if d < 0:
            return []
        a, b = math.isqrt(d.numerator), math.isqrt(d.denominator)
        r = Fraction(a, b) if a * a == d.numerator and b * b == d.denominator else Fraction(math.sqrt(d))
        return sorted({(-c[1] - r) / (2 * c[2]), (-c[1] + r) / (2 * c[2])})
    return None


def _near(v: Fraction, w: Fraction, room: Fraction) -> bool:
    return abs(v - w) <= max(room, abs(w) * Fraction(1, 10 ** 6))


def _in_words(s: str, start: int, out: list, read: list) -> None:
    """Working told in words: divided, multiplied, a per cent of, a ratio."""
    n = r"(?P<{0}>[−-]?\d[\d,]*(?:\.\d+)?)"
    unit = r"(?:\s*(?:°C|%|[A-Za-zµΩ/]+[⁻⁰¹²³⁴-⁹]*)){0,4}?"
    num = lambda t: Fraction(t.replace(",", "").replace("−", "-"))
    places = lambda t: Fraction(1, 10 ** len(t.partition(".")[2]))
    told = re.compile(n.format("a") + unit + r"\s*(?:ko|,?\s*aur)\s+" + n.format("b") + r"\s+se\s+(?P<do>bhaag|divide|guna|multiply)\s*(?:do|karo|dene|karne|kar do)?"
                      r"\s*,?\s*(?:toh|par|yaani)\s+(?P<mid>[^\d.;?!−-]{0,40}?)" + n.format("v") + r"(?!\s*(?:se|ko|ka)\b)", re.I)
    share = re.compile(n.format("a") + unit + r"\s+k[aei]\s+" + n.format("b") + r"\s*(?:%|percent|pratishat)\s*,?\s*(?:yaani|=|hota hai|hua|matlab)\s*(?P<mid>)" + n.format("v"), re.I)
    for pattern, kind in ((told, "told"), (share, "share")):
        for m in pattern.finditer(s):
            a, b, v = (num(m.group(k)) for k in "abv")
            if kind == "told" and m.group("do").lower() in ("bhaag", "divide") and not b:
                continue
            true = a * b / 100 if kind == "share" else a / b if m.group("do").lower() in ("bhaag", "divide") else a * b
            rough = bool(ROUGH.search(m.group("mid") or ""))
            read.append(m.group())
            if not (true == v or abs(true - v) <= places(m.group("v")) / 2 and (rough or not _exact_end(true)) or rough and abs(true - v) <= abs(true) * LOOSE):
                out.append(_found("hisaab", m.group(), f"yeh {_show(true)} hota hai, {m.group('v')} nahi", start + m.start()))
    m = re.search(r"\b(?:anupaat|ratio)\b[^\d]{0,30}(\d+(?:\.\d+)?(?:\s*:\s*\d+(?:\.\d+)?)+)", s, re.I)
    if m:
        terms = [Fraction(t.strip()) for t in m.group(1).split(":")]
        before = re.findall(r"(\d[\d,]*(?:\.\d+)?)\s*(cm|mm|m|km|g|kg|ml|L|litre|metre|rupaye|rupees)\b", s[:m.start()])
        if len(before) == len(terms) and len({u for _, u in before}) == 1 and all(terms):
            got = [num(b) for b, _ in before]
            read.append(m.group())
            if len({g / t for g, t in zip(got, terms)}) != 1:
                out.append(_found("anupaat", s[:m.end()], f"{' : '.join(b for b, _ in before)} ka anupaat {m.group(1)} nahi hai", start))


def _read(text: str) -> tuple:
    """(findings, the workings that were read)."""
    out, read, open_ = [], [], []               # open_: equations in one unknown that wait for what is drawn from them
    where = 0
    for number, sentence in enumerate(SENTENCE.split(str(text))):
        start = str(text).find(sentence, where)
        where = start + len(sentence)
        open_ = [e for e in open_ if e["at"] >= number - 1]
        _in_words(_signs(sentence), start, out, read)
        for sides, a, b, s in chains(sentence):
            link = bool(LINK.search(s[:a])) or not s[:a].strip(" ,.;:")
            says = s[a:b]
            before, loose = None, False
            if sides[0] and ROUGH.search(s[:a]) and not s[ROUGH.search(s[:a]).end():a].strip():
                sides[0].rough = True
            if sides[0] and not sides[0].names and (JOINED.search(s[:a]) or sides[0].plain and not (sides[1] and sides[1].names) and not _measure(sides[0], sides[1])):
                sides = [None] + sides[1:]      # the working began in words that are not read ("RuBP 5 + CO₂ 1 = 6"), or two bare numbers
            for side in sides:
                if side is None:
                    before, loose = None, False
                    continue
                if not side.names:
                    try:
                        side.value()
                    except Unread:
                        before, loose = None, False
                        continue
                    if before is not None:
                        read.append(f"{before.text} = {side.text}")
                        how, value = _equal(before, side, loose)
                        if how in ("off", "short"):
                            out.append(_found("hisaab", f"{before.text} = {side.text}", _true(before, side, value) + (
                                ", yahan gol kar diya gaya hai par 'lagbhag' nahi kaha" if how == "short" else f", {side.text} nahi"), start, how == "short"))
                        loose = how in ("rounded", "short") or side.rough
                    before = side
            _formula(sides, says, start, out, read)
            _unknown(sides, says, start, number, link, open_, out, read, sentence)
    return out, read


def _true(a: Side, b: Side, value: Fraction) -> str:
    """What the left side comes to, in the right side's unit when both are measures."""
    if a.plain and b.plain and _measure(a, b):
        factor = b.tree[2] if b.tree[0] == "unit" else b.tree[1][2]
        return f"{a.text} ka matlab {_show(a.value(si=True) / factor)} {re.sub(r'^[−+-]?[0-9.,]+', '', b.text).strip()} hai"
    return f"{a.text} ka jawab {_show(value)} hai"


def _measure(a: Side, b: Side | None) -> bool:
    """May a number that stands alone on the left be held against what follows? "10 min = 600 s" and "12 = 4 × 3" may, "15 = 2" may not."""
    if b is None or b.names:
        return False
    return not b.plain or "unit" in (a.tree[0], a.tree[1][0] if a.tree[0] == "neg" else "") and "unit" in (b.tree[0], b.tree[1][0] if b.tree[0] == "neg" else "")


def _formula(sides: list, says: str, start: int, out: list, read: list) -> None:
    """Two neighbours with the same letters, after what they are the formula of, must agree for every value of the letters."""
    for k in range(len(sides) - 1):
        a, b = sides[k], sides[k + 1]
        if not a or not b or not a.names or a.names != b.names or any("(" in n for n in a.names) or not k and (a.name or b.name or len(a.names) < 2):
            continue
        try:
            same = all(a.value(env) == b.value(env) for env in ({n: SAMPLES[(i + j) % 6] + 3 for j, n in enumerate(a.names)} for i in range(4)))
        except Unread:
            continue
        if not k and not same:                  # two sides that differ may be an equation: told only as something to look at
            out.append(_found("kadam", f"{a.text} = {b.text}", f"yeh {' aur '.join(a.names)} ki har value par sach nahi", start, True))
        read.append(f"{a.text} = {b.text}")
        if not same:
            out.append(_found("kadam", f"{a.text} = {b.text}", "dono taraf har value par barabar nahi hain", start))


def _unknown(sides: list, says: str, start: int, number: int, link: bool, open_: list, out: list, read: list, sentence: str) -> None:
    """Equations in one unknown: what is drawn from one must be a solution of it."""
    for a, b in zip(sides, sides[1:]):
        if not a or not b:
            continue
        names = set(a.names) | set(b.names)
        if any("(" in n for n in names):
            continue
        if len(names) > 1:
            _several(a, b, names, start, number, sentence, open_, out, read)
            continue
        if not names:
            continue
        x = names.pop()
        given = a.name == x and not b.names or b.name == x and not a.names
        c = _shape(a, b, x)
        if c is None:
            continue
        text = f"{a.text} = {b.text}"
        if not c:
            if not given:
                read.append(text)               # the same on both sides: an identity that holds
            continue
        if len(c) == 1:
            out.append(_found("kadam", text, f"yeh {x} ki kisi bhi value par sach nahi", start))
            continue
        roots = _roots(c)
        waiting = [e for e in open_ if e["x"] == x and link]
        room = Fraction(0)
        if given:
            value = b if a.name == x else a
            lo, hi = value.span(whole=value.rough or not _exact_end(Fraction(1)))
            room = (hi - lo) / 2
        for e in waiting[-1:]:
            read.append(f"{e['text']} → {text}")
            if e["roots"] is not None and roots is not None:
                wrong = [r for r in roots if not any(_near(r, q, room) for q in e["roots"])]
                if wrong:
                    hold = " ya ".join(_show(q) for q in e["roots"]) or "koi value nahi"
                    out.append(_found("kadam", f"{e['text']} → {text}", f"pehli equation se {x} = {hold} aata hai, is kadam se {' ya '.join(_show(r) for r in wrong)}", start))
                    open_.remove(e)
                    continue
                e["seen"] |= {q for q in e["roots"] if any(_near(r, q, room) for r in roots)}
            elif given and roots:
                values = [sum(k * v ** j for j, k in enumerate(e["c"])) for v in (roots[0] - room, roots[0], roots[0] + room)]
                size = sum(abs(k * roots[0] ** j) for j, k in enumerate(e["c"])) or 1
                if min(values) > 0 or max(values) < 0:
                    if min(abs(v) for v in values) / size > Fraction(1, 200):
                        out.append(_found("kadam", f"{e['text']} → {text}", f"{x} = {_show(roots[0])} us equation mein rakhne par dono taraf barabar nahi", start))
        both = a.names and b.names
        if both and not given and not waiting:
            none = Side("0", ("num", Fraction(0), Fraction(0), False))
            top = max(len(_shape(side, none, x) or []) for side in (a, b))
            if roots and (top > 2 and len(c) < top or roots == [0]):
                read.append(text)
                out.append(_found("kadam", text, f"yeh sirf {x} = {' ya '.join(_show(r) for r in roots)} par sach hai, har {x} par nahi", start, True))
        if not given:
            open_.append({"x": x, "roots": roots, "c": c, "text": text, "at": number, "seen": set(), "start": start})
        else:
            _lost(open_, x, b if a.name == x else a, sentence, out)


def _several(a: Side, b: Side, names: set, start: int, number: int, sentence: str, open_: list, out: list, read: list) -> None:
    """A step between two equations with the same letters: "x = (v² − v₀²)/2a, yaani v² = v₀² + 2ax"."""
    text = f"{a.text} = {b.text}"
    for e in [e for e in open_ if e["x"] == names][-1:]:
        if text != e["text"] and STEP.search(sentence):
            holds = _follows(e["sides"], (a, b))
            if holds is not None:
                read.append(f"{e['text']} → {text}")
            if holds is False:
                out.append(_found("kadam", f"{e['text']} → {text}", "doosri equation pehli se nahi nikalti", start))
    open_.append({"x": names, "sides": (a, b), "text": text, "at": number, "roots": None, "c": [], "seen": set(), "start": start})


def _lost(open_: list, x: str, value: Side, sentence: str, out: list) -> None:
    """A solution left out: told as something to look at, and only when nothing in the sentence speaks of it. A value with a unit is a measure of the
    world, where a negative solution is rightly dropped."""
    for e in [e for e in open_ if e["x"] == x and e["roots"] and len(e["roots"]) > 1]:
        left = [q for q in e["roots"] if q not in e["seen"]]
        left = [q for q in left if not (value.tree[0] == "unit" and q <= 0)]
        told = re.sub(r"\s", "", sentence)
        left = [q for q in left if f"{x}={_show(q)}".replace("-", "−") not in told.replace("-", "−")]
        if left and e["seen"]:
            out.append(_found("kadam", e["text"], f"{x} = {' ya '.join(_show(q) for q in left)} bhi iska hal hai, woh chhoot gaya", e["start"], True))
            open_.remove(e)


def check(text: str) -> list:
    """What in the written working of a text does not hold, shaped like the number engine's findings (``bie.brain.ank``)."""
    return sorted(_read(text)[0], key=lambda f: f["start"])


def workings(text: str) -> list:
    """The workings that were read and done again: what the check stands on, and by leaving out, what it never saw."""
    return _read(text)[1]


def unread(text: str) -> list:
    """The sentences with written working that no rule here could read or judge: what was not checked is said, never passed over. A formula alone
    ("v = v₀ + at") is not working."""
    out = []
    for sentence in SENTENCE.split(str(text)):
        if workings(sentence):
            continue
        both = any(a is None and _signed(part) or b is None and _signed(part) or a and b and a.tree[0] in "+-*/pow" and b.tree[0] in "+-*/pow" and not a.name and not b.name
                   for sides, i, j, s in chains(sentence) for part in [s[i:j]] for a, b in zip(sides, sides[1:]))
        bare = re.search(r"\d\s*[×÷]\s*\d|\d\s+[+−]\s+\d", _signs(sentence)) and re.search(r"=|\byaani\b", _signs(sentence))
        if both or bare:
            out.append(sentence.strip())
    return out


def _signed(part: str) -> bool:
    return bool(re.search(r"[×÷/*+√²³]|\d\s*−\s*\d", part))
