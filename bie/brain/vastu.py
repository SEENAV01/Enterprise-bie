"""The thing card (vastu card): one card for a thing, and code shows it in any state its card allows, with no new picture.

Why (26 December 2026). BIE asked an image model for a flat number line with a green bar on it, asked an AI step where the
line and the bar stood in that picture, and could then only fade the bar, because a painted bar cannot shrink (jobs ph19b,
ph19-k2a and k2b, 2.2b: the review's own words, "The Δt bar cannot shrink"). Navin, 26 December, 21:22: the library is
about states and properties changed by code without AI; Astra's thing cards the same night showed the contract (a name,
typed properties, named states, HOLD when a picture is truly needed), with an engine that knew each card by its number.

A card is data only (``vastu_card/*.json``, ``bie.vastu-card/1``); this module and the player's ``things`` engine know no
card by name, so a new thing needs a new file and no new code:

- ``maan``: the properties code can change, each with a type, a default and limits (as ``saanche.py``'s manifest);
- ``banao``: what is drawn, in order: line, rect, circle, poly, curve, text, tasveer (a picture of its own from
  ``vastu_card/tasveer/``: a real dial under code's needle) and khulna (one picture of a thing standing open, a stoma, a
  valve, which code closes and opens by moving its two walls; "@hissa" in place of a picture's name is a part cut from the very
  picture the thing stands on, named by its property ``hissa`` and brought by the page; the way is Astra's route A of 27 December 2026, written
  again for BIE's player), every number a small expression of the properties
  ("(maan - se) / (tak - se) * chaudai"); ``dohrao`` repeats a piece, ``kab`` shows it only when true;
- ``naksha``: for a thing others stand on (a number line, a graph): X(v) and Y(v), where a value is on it, so a dot or a
  bar whose ``par`` is that thing goes to 3.84 by saying 3.84; XL and XH, its two ends, which nothing on it runs past;
- ``jagah``: its named places (its tip, its value), for words, arrows and the camera;
- ``sthir``: what a change may leave in its place, and how a number is worked out from it: a bar's middle, ``{"shuru": ["shuru +
  lambai / 2", "m - lambai / 2"]}``; when a change keeps it, it is kept in every frame between;
- ``taar``: the names of the threads a thing may be given (``saancha/taar.py``): a path is drawn through tx(u), ty(u);
- ``ghar``: "khel" for a thing drawn for a game only, "tasveer" for one that code alone lays on a picture (``dhaara_drishya``); no
  film's writer is told of either;
- ``avastha``: named states, each a set of properties; ``nayi_tasveer``: the views code cannot make: asked for, they are
  refused with the reason (HOLD), never guessed.

Two kinds of thing (Navin's verdict on Astra's look, 26 December, 23:20: an illustration is below BIE's biology films):
measuring things (a number line, a bar, a meter, an arrow, a graph) are drawn wholly by code; real things (a cell, a
beaker, a train) keep a picture at the films' own level and code moves its parts.

Coordinates are the film's: x 0 to 100 across the picture, y 0 to 56.25 down (the player's world svg); a thing's drawing is
in the same unit from its own origin, times its ``size``.
"""
from __future__ import annotations

import base64
import hashlib
import json
import math
import re
from functools import lru_cache
from pathlib import Path

SCHEMA = "bie.vastu-card/1"
CARDS = Path(__file__).resolve().parent / "vastu_card"
TYPES = ("number", "text", "color", "choice")
HIGH = 56.25                       # the world's height in its own unit
COMMON = {"dikhe": {"type": "number", "default": 1, "min": 0, "max": 1, "kya": "seen (1) or not (0)"},
          "size": {"type": "number", "default": 1, "min": 0.2, "max": 4, "kya": "how many times its drawn size"},
          "hat_x": {"type": "number", "default": 0, "min": -100, "max": 100, "kya": "how far across it has moved from its place (code sets it)"},
          "hat_y": {"type": "number", "default": 0, "min": -60, "max": 60, "kya": "how far down it has moved from its place (code sets it)"}}
SHAPES = ("line", "rect", "circle", "poly", "curve", "text", "tasveer", "khulna")
PICTURES = CARDS / "tasveer"       # a card's own pictures (BIE's, by Codex), cut to a clear ground, each with where it came from
COLOURS = ("white", "ink", "gold", "green", "blue", "red", "purple", "cyan", "grey")
ID = re.compile(r"^[a-z][a-z0-9]*(?:\.[a-z0-9-]+)+$")
MANY = 400                         # the most pieces one thing may draw


class VastuError(ValueError):
    """A card, a thing or a change that code refuses, with the reason."""


# ---- expressions: the same small language in Python (checks, places) and in the player (every frame) ---------------------
TOKEN = re.compile(r"\s*(?:(\d+(?:\.\d+)?(?:[eE][-+]?\d+)?)|([A-Za-z_]\w*)|(<=|>=|==|[-+*/(),<>]))")
FUNCS = {"min": lambda *a: min(a), "max": lambda *a: max(a), "abs": abs, "floor": lambda v: float(math.floor(v)),
         "ceil": lambda v: float(math.ceil(v)), "round": lambda v: float(math.floor(v + 0.5)),
         "sqrt": lambda v: math.sqrt(max(0.0, v)), "sin": math.sin, "cos": math.cos, "atan2": math.atan2,
         "log10": lambda v: math.log10(v) if v > 0 else -99.0, "pow": lambda a, b: _pow(a, b),
         "mod": lambda a, b: a - b * math.floor(a / b) if b else 0.0,
         "clamp": lambda v, a, b: max(a, min(b, v)), "agar": lambda c, a, b: a if c else b}


def _pow(a: float, b: float) -> float:
    try:
        got = float(a) ** float(b)
    except (ZeroDivisionError, OverflowError):
        return 0.0
    return got if isinstance(got, float) and math.isfinite(got) else 0.0


@lru_cache(maxsize=4096)
def parse(text: str):
    """The expression as a nested tuple: ("n", 3.0), ("v", name), ("f", name, args), ("op", sign, a, b)."""
    tokens, i, src = [], 0, str(text)
    while i < len(src.rstrip()):
        m = TOKEN.match(src, i)
        if not m:
            raise VastuError(f"cannot read {src!r} at {src[i:i + 10]!r}")
        tokens.append(("n", float(m.group(1))) if m.group(1) else ("v", m.group(2)) if m.group(2) else ("o", m.group(3)))
        i = m.end()
    pos = 0

    def peek(*signs):
        return pos < len(tokens) and tokens[pos][0] == "o" and tokens[pos][1] in signs

    def take():
        nonlocal pos
        if pos >= len(tokens):
            raise VastuError(f"{src!r} ends too soon")
        pos += 1
        return tokens[pos - 1]

    def compare():
        a = total()
        if peek("<", ">", "<=", ">=", "=="):
            sign = take()[1]
            return ("op", sign, a, total())
        return a

    def total():
        a = product()
        while peek("+", "-"):
            sign = take()[1]
            a = ("op", sign, a, product())
        return a

    def product():
        a = unary()
        while peek("*", "/"):
            sign = take()[1]
            a = ("op", sign, a, unary())
        return a

    def unary():
        if peek("-"):
            take()
            return ("op", "-", ("n", 0.0), unary())
        kind, value = take()
        if kind == "n":
            return ("n", value)
        if kind == "v":
            if not peek("("):
                return ("v", value)
            take()
            args = []
            if not peek(")"):
                args.append(compare())
                while peek(","):
                    take()
                    args.append(compare())
            if not peek(")"):
                raise VastuError(f"{src!r}: a bracket is not closed")
            take()
            return ("f", value, tuple(args))
        if value == "(":
            inner = compare()
            if not peek(")"):
                raise VastuError(f"{src!r}: a bracket is not closed")
            take()
            return inner
        raise VastuError(f"{src!r}: {value!r} is out of place")

    out = compare()
    if pos != len(tokens):
        raise VastuError(f"{src!r}: {tokens[pos][1]!r} is out of place")
    return out


def value(expr, env: dict) -> float:
    """An expression's number with these names; a name the env does not hold is refused, a division by zero is 0."""
    if isinstance(expr, bool):
        return float(expr)
    if isinstance(expr, (int, float)):
        return float(expr)
    try:
        return float(_tez(str(expr))(env))
    except (KeyError, TypeError, ValueError, AttributeError, OverflowError):
        return float(_value(parse(str(expr)), env))      # the slow way says what is wrong


def _bhaag(a: float, b: float) -> float:
    return a / b if b else 0.0


def _code(node) -> str:
    """An expression as Python's own, for ``_tez``: what ``_value`` works out node by node. A word where a number belongs is a TypeError."""
    kind = node[0]
    if kind == "n":
        return repr(float(node[1]))
    if kind == "v":
        return repr(math.pi) if node[1] == "pi" else f"(E[{node[1]!r}] + 0.0)"
    if kind == "f":
        fn = f"F[{node[1]!r}]" if node[1] in FUNCS else f"E[{node[1]!r}]"
        return f"float({fn}({', '.join(_code(a) for a in node[2])}))"
    a, b, sign = _code(node[2]), _code(node[3]), node[1]
    return f"D({a}, {b})" if sign == "/" else f"({a} {sign} {b})" if sign in "+-*" else \
        {"<": f"float({a} < {b} - 1e-12)", ">": f"float({a} > {b} + 1e-12)", "<=": f"float({a} <= {b} + 1e-12)", ">=": f"float({a} >= {b} - 1e-12)", "==": f"float(abs({a} - {b}) < 1e-9)"}[sign]


@lru_cache(maxsize=8192)
def _tez(text: str):
    """An expression made ready once and worked out many times: a film's lines ask the same few hundred of them millions of times (a
    heading took 95 s, 28 December 2026). The same answers as ``_value``, which the tests hold it to."""
    return eval(f"lambda E: {_code(parse(text))}", {"__builtins__": {}, "float": float, "abs": abs, "F": FUNCS, "D": _bhaag})      # only what ``parse`` let through, written out by ``_code``: numbers, known names, five signs


def _value(node, env):
    kind = node[0]
    if kind == "n":
        return node[1]
    if kind == "v":
        if node[1] == "pi":
            return math.pi
        got = env.get(node[1])
        if not isinstance(got, (int, float)):
            raise VastuError(f"no number is named {node[1]!r}")
        return float(got)
    if kind == "f":
        fn = FUNCS.get(node[1]) or env.get(node[1])
        if not callable(fn):
            raise VastuError(f"no function is named {node[1]!r}")
        return float(fn(*[_value(a, env) for a in node[2]]))
    a, b = _value(node[2], env), _value(node[3], env)
    sign = node[1]
    if sign == "/":
        return a / b if b else 0.0
    return {"+": lambda: a + b, "-": lambda: a - b, "*": lambda: a * b, "<": lambda: float(a < b - 1e-12),
            ">": lambda: float(a > b + 1e-12), "<=": lambda: float(a <= b + 1e-12), ">=": lambda: float(a >= b - 1e-12),
            "==": lambda: float(abs(a - b) < 1e-9)}[sign]()


# ---- threads: a number that runs as a model says (bie/brain/saancha/taar.py) -------------------------------------------------
def taar(knots: list):
    """The number of a thread at any moment: [[t, value, slope], ...]; the cubic between two knots that keeps both values and both
    slopes; before its start and after its end it stays. Of two knots at one moment (a break) the later one counts. A net
    (``jaali``) is a thread of two numbers: a place along a thing, and the moment."""
    if isinstance(knots, dict):
        return jaali(knots)
    K = [[float(x) for x in k] for k in knots]

    def at(t: float) -> float:
        lo, hi = 0, len(K)
        while hi - lo > 1:
            mid = (lo + hi) // 2
            lo, hi = (mid, hi) if K[mid][0] <= t + 1e-12 else (lo, mid)
        a = K[lo]
        if lo + 1 >= len(K) or t <= a[0]:
            return a[1]
        b = K[lo + 1]
        h = b[0] - a[0]
        u = (t - a[0]) / h
        return (2 * u ** 3 - 3 * u * u + 1) * a[1] + (u ** 3 - 2 * u * u + u) * h * a[2] + (3 * u * u - 2 * u ** 3) * b[1] + (u ** 3 - u * u) * h * b[2]
    return at


def jaali(K: dict):
    """A net of numbers, {"x": [from, to], "nx", "t": [from, to], "nt", "k", "v": [whole numbers, moment by moment]}: k × v at any
    place and moment. Along the thing a smooth line through the four nearest, in time straight between two moments; beyond its
    edges it stays. What a thing of many pieces is doing (``saancha/jaal.py``) is far too many threads otherwise."""
    (x0, x1), (t0, t1), nx, nt, k, v = K["x"], K["t"], int(K["nx"]), int(K["nt"]), float(K["k"]), K["v"]

    def at(x: float, t: float = 0.0) -> float:
        p = max(0.0, min(nx - 1.0, (x - x0) / (x1 - x0) * (nx - 1)))
        q = max(0.0, min(nt - 1.0, (t - t0) / (t1 - t0) * (nt - 1))) if nt > 1 else 0.0
        i, j = min(int(p), nx - 2), min(int(q), max(nt - 2, 0))
        u, w = p - i, q - j

        def row(n):
            b, c = v[n * nx + i], v[n * nx + i + 1]
            a, d = v[n * nx + i - 1] if i else 2 * b - c, v[n * nx + i + 2] if i + 2 < nx else 2 * c - b
            return b + 0.5 * u * (c - a + u * (2 * a - 5 * b + 4 * c - d + u * (3 * (b - c) + d - a)))
        return k * ((1 - w) * row(j) + (w * row(j + 1) if w else 0.0))
    return at


def _jaali_galat(K: dict) -> str:
    num = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)
    ends = all(isinstance(K.get(k), list) and len(K[k]) == 2 and all(map(num, K[k])) and K[k][0] < K[k][1] for k in ("x", "t"))
    sizes = all(isinstance(K.get(k), int) and not isinstance(K.get(k), bool) for k in ("nx", "nt")) and 2 <= K["nx"] <= 200 and 1 <= K["nt"] <= 400
    if set(K) != {"x", "t", "nx", "nt", "k", "v"} or not ends or not sizes or not num(K["k"]):
        return "a net has x and t (from, to), nx (2 to 200), nt (1 to 400), k and v"
    if not isinstance(K["v"], list) or len(K["v"]) != K["nx"] * K["nt"] or len(K["v"]) > 40000 or not all(map(num, K["v"])):
        return f"a net's v is {K['nx']} × {K['nt']} numbers (40,000 at most)"
    return ""


def mod_(a: list, b: list, h: float) -> list:
    """Where between two knots a thread turns (0 to 1): a ball is at its highest for no time, and 24 looks went past it."""
    A, B, C = 6 * (a[1] - b[1]) + 3 * h * (a[2] + b[2]), -6 * (a[1] - b[1]) - 4 * h * a[2] - 2 * h * b[2], h * a[2]
    if abs(A) < 1e-9 * max(1.0, abs(B), abs(C)):
        found = [-C / B] if B else []
    else:
        D = B * B - 4 * A * C
        found = [(-B + s * math.sqrt(D)) / (2 * A) for s in (-1, 1)] if D >= 0 else []
    return [u for u in found if 1e-9 < u < 1 - 1e-9]


def kab(knots: list, v: float) -> list:
    """Every moment at which a thread has the value ``v``, in order (24 looks between two knots, and one at each turn)."""
    at, out = taar(knots), []
    near = 1e-6 * max(1e-9, max(k[1] for k in knots) - min(k[1] for k in knots))

    def add(t):
        if not out or t - out[-1] > 1e-6 * max(1e-9, knots[-1][0] - knots[0][0]):
            out.append(t)
    for a, b in zip(knots, knots[1:]):
        h, last = b[0] - a[0], None
        if h <= 0:
            continue
        for u in sorted([i / 24 for i in range(25)] + mod_(a, b, h)):
            t = a[0] + h * u
            got = (a[1] if u == 0 else b[1] if u == 1 else at(t)) - v
            if abs(got) <= near:
                add(t)
            elif last and last[1] * got < 0 and abs(last[1]) > near:
                lo, hi = last[0], t
                for _ in range(40):
                    mid = (lo + hi) / 2
                    lo, hi = (mid, hi) if (at(mid) - v) * last[1] > 0 else (lo, mid)
                add((lo + hi) / 2)
            last = (t, got)
    return out


def raah(knots: list, a: float, b: float, now: float | None = None, tak: float | None = None) -> list:
    """Between which two moments a thing goes from ``a`` to ``b`` on its own thread: from the moment it is at (``now``) or, not
    knowing it, the shortest way forward in time, else back; [] when the thread never has one of them (then it is no motion).
    ``tak``: the very moment it gets to, when the form knows it: a ball that passes its top is at the height it left from again."""
    ends = [tak] if tak is not None and abs(taar(knots)(tak) - b) <= 1e-4 * max(1.0, abs(b)) else kab(knots, b)
    starts = [now] if now is not None and abs(taar(knots)(now) - a) <= 1e-4 * max(1.0, abs(a)) else kab(knots, a)
    ways = [(t1 < t0, abs(t1 - t0), t0, t1) for t0 in starts for t1 in ends if abs(t1 - t0) > 1e-9]
    return list(min(ways)[2:]) if ways else []


def dhaage(given, naam: str) -> dict:
    """A thing's threads by name, each checked: {"tx": [[t, value, slope], ...]}."""
    out = {}
    for name, knots in (given or {}).items():
        if not re.fullmatch(r"[a-z][a-z0-9_]*", str(name)) or name in FUNCS or name in COMMON:
            raise VastuError(f"{naam}: a thread's name is small letters: {name!r}")
        if isinstance(knots, dict):
            said = _jaali_galat(knots)
            if said:
                raise VastuError(f"{naam}: the thread {name}: {said}")
            out[str(name)] = dict(knots)
            continue
        if not isinstance(knots, list) or not 1 <= len(knots) <= 400 or \
                any(not isinstance(k, (list, tuple)) or len(k) != 3 or any(isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x) for x in k) for k in knots) or \
                any(b[0] < a[0] for a, b in zip(knots, knots[1:])):
            raise VastuError(f"{naam}: the thread {name} is a list of [moment, value, slope] in the order of time")
        out[str(name)] = [[float(x) for x in k] for k in knots]
    return out


HOLE = re.compile(r"\{([^{}|]+)(?:\|(~?)(\d))?\}")


NAAP_HAI = re.compile(r"[+\u2212-]?\d+(?:\.\d+)?\s*[A-Za-z%\u00b0/][^\s=]*")      # a name that is itself a quantity: "20 m/s"


LAMBA = 12                                         # so many letters stand in one row where there is little room


def do_pankti(text) -> list:
    """A word of a thing in the one or two rows in which it fits beside a picture: ["Mitti", "ka ghada"]. It is broken where the longer row is shortest."""
    parts = str(text or "").split()
    if len(" ".join(parts)) <= LAMBA or len(parts) < 2:
        return [" ".join(parts)]
    k = min(range(1, len(parts)), key=lambda i: max(len(" ".join(parts[:i])), len(" ".join(parts[i:]))))
    return [" ".join(parts[:k]), " ".join(parts[k:])]


def words(template: str, env: dict) -> str:
    """A text with its holes filled: "{naam}" a word, "{maan|2}" two decimals, "{maan|~3}" at most three, "{p1#i}" the
    i-th piece (from 0) of a word whose pieces stand between bars ("2.0 | 3.0 | 5.0": a table's row), "{naam:0}" and "{naam:1}" the two rows of a long word (``do_pankti``)."""
    template = str(template)
    if template.startswith("{naam} = ") and not str(env.get("naam") or "").strip():      # a level that has no name reads "10 m/s", not "= 10 m/s" (2.4 c line 32)
        template = template[len("{naam} = "):]
    def fill(m):
        name = m.group(1).strip()
        if ":" in name:
            word, at = name.split(":", 1)
            rows = do_pankti(bina_chinh(env.get(word.strip(), "")))
            return rows[int(at)] if int(at) < len(rows) else ""
        if "#" in name:
            word, at = name.split("#", 1)
            pieces = str(env.get(word.strip(), "")).split("|")
            i = int(value(at, env))
            return pieces[i].strip() if 0 <= i < len(pieces) else ""
        if isinstance(env.get(name), str):
            return env[name]
        got, places = value(name, env), int(m.group(3) or 0)
        said = f"{abs(got) + 0.0:.{places}f}" if m.group(3) else f"{abs(got):g}"
        if m.group(2) and float(said) == 0 and 1e-9 < abs(got) < 1:
            said = f"{abs(got):.{math.ceil(-math.log10(abs(got)))}f}"      # small, never written as zero (job ph20-a, "Δt = 0 s")
        if m.group(2) and "." in said:
            said = said.rstrip("0").rstrip(".")
        return ("\u2212" if got < 0 and float(said) else "") + said
    said_ = HOLE.sub(fill, str(template))
    twice = re.fullmatch(r"(.+?) = \1", said_) if "} = {" in str(template) else None
    if twice:                                            # a side of a triangle that is named "1 s": "1 s = 1 s" stood by it (2.4 i line 31)
        return twice.group(1)
    if str(template).startswith("{naam} = ") and NAAP_HAI.fullmatch(str(env.get("naam") or "").strip()):      # the bar of the car that came at 20 m/s is 40 m long: "20 m/s = 40 m" is no equation (2.4 k lines 3, 17 and 21)
        return said_.replace(" = ", ": ", 1)
    return said_


# ---- the cards ----------------------------------------------------------------------------------------------------------
@lru_cache(maxsize=2)
def cards(folder: str = "") -> dict:
    """Every card by its id, each checked; a card that code cannot draw is an error here, not on the screen."""
    out = {}
    for path in sorted(Path(folder or CARDS).glob("*.json")):
        card = json.loads(path.read_text(encoding="utf-8"))
        found = card_problems(card)
        if found:
            raise VastuError(f"{path.name}: " + "; ".join(found))
        if card["id"] in out:
            raise VastuError(f"{path.name}: {card['id']} is there twice")
        out[card["id"]] = card
    return out


def properties(card: dict) -> dict:
    return dict(COMMON, **(card.get("maan") or {}))


def checked(card: dict, given: dict, what: str = "") -> dict:
    """The given properties, each of its type and inside its limits; anything else is refused with the reason."""
    out, known = {}, properties(card)
    where = what or card.get("naam") or card.get("id")
    for name, v in (given or {}).items():
        spec = known.get(name)
        if not spec:
            raise VastuError(f"{where}: no property {name!r} (it has {', '.join(sorted(known))})")
        if spec["type"] == "number":
            if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v):
                raise VastuError(f"{where}: {name} is a number, not {v!r}")
            lo, hi = spec.get("min"), spec.get("max")
            if (lo is not None and v < lo) or (hi is not None and v > hi):
                raise VastuError(f"{where}: {name} is {v}, outside {lo} to {hi}")
        elif spec["type"] == "color":
            if v not in COLOURS and not re.fullmatch(r"#[0-9a-fA-F]{6}", str(v)):
                raise VastuError(f"{where}: {name} is a colour ({', '.join(COLOURS)} or #rrggbb), not {v!r}")
        elif spec["type"] == "choice" and v not in spec["choices"]:
            raise VastuError(f"{where}: {name} is one of {', '.join(spec['choices'])}, not {v!r}")
        elif spec["type"] == "text" and (not isinstance(v, str) or len(v) > int(spec.get("max") or 40)):
            raise VastuError(f"{where}: {name} is a text of at most {spec.get('max') or 40} letters")
        out[name] = v
    return out


def state(card: dict, name: str) -> dict:
    """A named state's properties; a view only a picture can give is refused (HOLD)."""
    said = str(name or "").strip().lower()
    got = {k.lower(): v for k, v in (card.get("avastha") or {}).items()}
    if said in got:
        return checked(card, got[said])
    if said in {str(x).lower() for x in card.get("nayi_tasveer") or []}:
        raise VastuError(f"HOLD: {card.get('naam')} {name!r}: code cannot make this view, it needs a new picture")
    raise VastuError(f"{card.get('naam')}: no state {name!r} (it has {', '.join(card.get('avastha') or {}) or 'none'})")


def defaults(card: dict) -> dict:
    return {k: v["default"] for k, v in properties(card).items()}


def card_problems(card: dict) -> list:
    """What is wrong in a card, found by drawing it: its fields, and every property at its least, default and most."""
    out = []
    if card.get("schema") != SCHEMA:
        return [f"schema is {SCHEMA}"]
    if not ID.match(str(card.get("id") or "")):
        out.append("id is like group.name (small letters)")
    for key in ("naam", "kya", "banao"):
        if not card.get(key):
            out.append(f"{key} is missing")
    for name, spec in (card.get("maan") or {}).items():
        if not re.fullmatch(r"[a-z][a-z0-9_]*", name) or name in COMMON or name in FUNCS:
            out.append(f"property name {name!r}")
        if spec.get("type") not in TYPES or "default" not in spec or not spec.get("kya"):
            out.append(f"{name}: a type of {', '.join(TYPES)}, a default and kya")
            continue
        if spec["type"] == "choice" and spec["default"] not in (spec.get("choices") or []):
            out.append(f"{name}: its default is one of its choices")
    for piece in card.get("banao") or []:
        if len([k for k in piece if k in SHAPES]) != 1:
            out.append(f"a piece draws one of {', '.join(SHAPES)}: {json.dumps(piece)[:80]}")
        elif ("tasveer" in piece or "khulna" in piece) and not str(piece.get("tasveer")).startswith("@") and not picture(piece.get("tasveer") or piece["khulna"]):
            out.append(f"no picture {(piece.get('tasveer') or piece['khulna'])!r} in vastu_card/tasveer with where it came from")
        elif "khulna" in piece and len(walls(piece["khulna"]).get("openings") or []) != \
                (len(piece["kitna"]) if isinstance(piece.get("kitna"), list) else 1):
            out.append(f"the walls of {piece['khulna']!r}'s opening are not known (tools/vastu_tasveer.py --khulna)")
    if out:
        return out
    base = defaults(card)
    tries = [base]
    for name, spec in properties(card).items():
        if spec["type"] == "number":
            tries += [dict(base, **{name: spec[k]}) for k in ("min", "max") if spec.get(k) is not None]
        elif spec["type"] == "choice":
            tries += [dict(base, **{name: c}) for c in spec["choices"]]
    for name in card.get("avastha") or {}:
        try:
            tries.append(dict(base, **state(card, name)))
        except VastuError as exc:
            out.append(str(exc))
    for props in tries:
        try:
            checked(card, props)
            draw(card, props, parent=STAND_IN if card.get("chahiye_par") else None)
            for place in card.get("jagah") or {}:
                where(card, props, place, parent=STAND_IN if card.get("chahiye_par") else None)
        except VastuError as exc:
            out.append(f"at {({k: v for k, v in props.items() if base.get(k) != v}) or 'its defaults'}: {exc}")
            break
    return out


def walls(name: str) -> dict:
    """An open thing's walls as found in its picture: {"openings": [{"profile": [[y, left, right]], "axis"}], "reach"}, in
    shares of the picture; one opening (a stoma) or two, one over the other (a carrier protein, open at both ends)."""
    try:
        return dict(json.loads((PICTURES / "kahan_se.json").read_text(encoding="utf-8"))[str(name)].get("khulna") or {})
    except (OSError, ValueError, KeyError):
        return {}


def picture(name: str) -> Path | None:
    """A card's own picture, when it is there with its record (``tasveer/kahan_se.json``: the job, the prompt, its sha256)."""
    try:
        said = json.loads((PICTURES / "kahan_se.json").read_text(encoding="utf-8")).get(str(name)) or {}
    except (OSError, ValueError):
        return None
    path = PICTURES / f"{name}.webp"
    return path if said.get("job") and said.get("prompt") and path.exists() and \
        hashlib.sha256(path.read_bytes()).hexdigest() == said.get("sha256") else None


# ---- drawing ------------------------------------------------------------------------------------------------------------
STAND_IN = {"X": lambda v: float(v), "Y": lambda v: 0.0, "XL": lambda v: -1e9, "XH": lambda v: 1e9, "YL": lambda v: 1e9, "YH": lambda v: -1e9, "V": lambda v: 0.0, "KH": lambda v: 0.0, "UL": lambda v: 1.0}   # a plain scale, to check a
#                                                                        card that stands on another


def env_of(card: dict, props: dict, parent: dict | None = None, t: float = 0.0) -> dict:
    env = dict(defaults(card), **props)
    env["t"], env["badal"] = float(t), 0.0                      # seconds of the shot; 1 while a number of it changes
    env["UL"] = lambda v, *_: 1.0                               # the way a scale counts: -1 on one whose plus side is turned round; what stands on it has its numbers so too
    env.update({name: (lambda v, *_: float(v)) for name in card.get("taar") or []})      # a thread it may be given; without one a value is itself
    env.update(parent or {})
    for name, spec in (card.get("maan") or {}).items():         # how many letters a text has as it is written ("p1_l")
        if spec.get("type") == "text":
            env[name + "_l"] = float(len(" ".join(tukde(bina_chinh(env.get(name))))))
            env[name + "_m"] = float(max([len(x) for x in tukde(bina_chinh(env.get(name)))] or [0]))     # its longest piece
            env[name + "_d"] = float(max(len(x) for x in do_pankti(bina_chinh(env.get(name)))))         # and its longer row, where it stands in two
    for name, expr in (card.get("hisaab") or {}).items():       # its own worked-out numbers, in order
        env[name] = value(expr, env)
    return env


CHINH = {"roshan": "⟦⟧", "halka": "⟬⟭", "padha": "⟪⟫", "kata": "⦃⦄"}      # round one sign of a written line: that sign is lit ("dono equations ka t chamke"), or fades, or is read now (``saath_padho``: lit in its own size, so that the line does not move under the eye)
CHINH_BINA = re.compile(r"[⟦⟧⟬⟭⟪⟫⦃⦄]")


def bina_chinh(text) -> str:
    """A written line as it is read, without what says which sign of it is lit."""
    return CHINH_BINA.sub("", str(text or ""))


def tukde(text) -> list:
    """The pieces of a text whose pieces stand between bars ("v | = | v₀ | + | at"); an empty one is left out."""
    return [x.strip() for x in str(text or "").split("|") if x.strip()]


def naksha(card: dict, props: dict, parent: dict | None = None) -> dict:
    """Where a value stands on this thing, for the things on it: {"X": fn, "Y": fn}; {} when nothing stands on it."""
    env, out = env_of(card, props, parent), {}
    for axis, expr in (card.get("naksha") or {}).items():
        out[axis] = (lambda e: lambda v: value(e, dict(env, v=float(v))))(expr)
    return out


def where(card: dict, props: dict, place: str = "", parent: dict | None = None) -> list:
    """A named place of the thing, from its own origin in the world's unit: [x, y]."""
    spots = card.get("jagah") or {}
    got = spots.get(place) if place else spots.get("beech") or next(iter(spots.values()), ["0", "0"])
    if got is None:
        raise VastuError(f"{card.get('naam')}: no place {place!r} (it has {', '.join(spots)})")
    env = env_of(card, props, parent)
    return [value(got[0], env), value(got[1], env)]


def draw(card: dict, props: dict, parent: dict | None = None, t: float = 0.0) -> list:
    """The thing's pieces with every number worked out, as the player draws them; the player's own answer is tested against
    this one (tests/test_vastu.py), so what the checks measure is what the learner sees."""
    env, out = env_of(card, props, parent, t), []
    for piece in card["banao"]:
        again = piece.get("dohrao")
        turns = range(max(0, min(MANY, int(value(again["n"], env))))) if again else (0,)
        for i in turns:
            e = dict(env, **({again["i"]: float(i)} if again else {}))
            for name, expr in (piece.get("mano") or {}).items():
                e[name] = value(expr, e)
            if "kab" in piece and not value(piece["kab"], e):
                continue
            op = max(0.0, min(1.0, value(piece.get("op", 1), e)))
            if op <= 0:
                continue
            kind = next(k for k in SHAPES if k in piece)
            got = {"kind": kind, "op": op, "rang": colour(piece.get("rang", "white"), e)}
            if kind in ("line", "rect", "circle"):
                got["at"] = [value(x, e) for x in piece[kind]]
            elif kind in ("tasveer", "khulna"):
                got["at"], got["src"] = [value(x, e) for x in piece["box"]], str(e.get(piece[kind][1:]) or "") if piece[kind].startswith("@") else piece[kind]
                if kind == "khulna":                     # 1 as open as its picture, 0 closed; one number for each opening
                    ask = piece["kitna"] if isinstance(piece["kitna"], list) else [piece["kitna"]]
                    got["khula"] = [max(0.0, min(1.0, value(x, e))) for x in ask]
            elif kind == "poly":
                got["at"] = [value(x, e) for q in piece["poly"] for x in q]
            elif kind == "curve":
                c = piece["curve"]
                lo, hi, n = value(c["se"], e), value(c["tak"], e), max(2, min(200, int(value(c.get("n", 40), e))))
                got["at"] = []
                for j in range(n + 1):
                    step = dict(e, **{c.get("i", "u"): lo + (hi - lo) * j / n})
                    got["at"] += [value(c["x"], step), value(c["y"], step)]
            else:
                got["at"] = [value(x, e) for x in piece["at"]]
                got["text"] = words(piece["text"], e)
                if "tukde" in piece:                     # one line of pieces, the lit one (from 1; 0 none) in its own colour
                    if CHINH_BINA.search(got["text"]):
                        got["chinh"] = [[how, sign] for how, (a, b) in CHINH.items() for sign in re.findall(f"{a}([^{b}]*){b}", got["text"])]
                    got["tukde"], got["roshan"] = tukde(bina_chinh(got["text"])), int(value(piece["tukde"], e) + 0.5)
                    got["text"], got["roshan_rang"] = " ".join(got["tukde"]), colour(piece.get("roshan_rang", "gold"), e)
                got["size"] = value(piece.get("size", 2.2), e)
                got["anchor"] = piece.get("anchor", "middle")
                if not got["text"]:
                    continue
            for key in ("mota", "gol", "chamak", "bhara", "ghoom", "dhundh"):
                if key in piece:
                    got[key] = value(piece[key], e)
            if "dhuri" in piece:
                got["dhuri"] = [value(x, e) for x in piece["dhuri"]]
            if piece.get("milao") in ("multiply", "screen"):      # how it lies on the picture under it: a liquid's colour, a light
                got["milao"] = piece["milao"]
            if piece.get("tapka"):
                got["tapka"] = [float(x) for x in piece["tapka"]]
            out.append(got)
    if len(out) > MANY:
        raise VastuError(f"{card.get('naam')}: {len(out)} pieces, more than {MANY}")
    return out


# ---- a world made of things: no picture is asked for, and every place is known exactly -----------------------------------
PLATES = {"neela": ((9, 24, 40), (24, 58, 84)), "slate": ((22, 27, 31), (52, 63, 70)), "saanjh": ((30, 22, 40), (74, 52, 84))}
MOST = 30                          # the most things in one world (14 until code wrote the form too, 20 until it added second curves and their triangles: 28 December 2026)


LINK = re.compile(r"\{([^{}]+?)\.([a-z][a-z0-9_]*)\}")


def linked(naam: str, card: dict, given: dict, world: dict) -> dict:
    """The properties that follow other things' (``jod``): {"maan": "0.24 * pow({vakra.tak}, 2)"} makes the meter's value
    the speed at the moment the curve has reached, at every frame. Two numbers moved side by side by their own clocks are
    each right only at their ends (Claude's preview, 26 December 2026: the meter read 5.6 m/s where x = 0.08 t³ gives
    3.84); a link says the same thing once. Only things before it, or another number of its own (a point's height over its
    moment: it stays on the curve while it moves), only numbers."""
    out = {}
    for prop, said in (given or {}).items():
        spec = properties(card).get(prop)
        if not spec or spec["type"] != "number":
            raise VastuError(f"{naam}: jod {prop!r} is not a number of this card")
        refs = []

        def ref(m):
            thing, of = m.group(1).strip(), m.group(2)
            if thing not in world or (thing, of) == (naam, prop) or (properties(world[thing]["card"]).get(of) or {}).get("type") != "number":
                raise VastuError(f"{naam}: jod {prop}: {m.group(0)} is not a number of a thing before it")
            refs.append([thing, of])
            return f" r{len(refs) - 1} "
        expr = LINK.sub(ref, str(said))
        if not refs:
            raise VastuError(f"{naam}: jod {prop} names no other thing ({{thing.property}})")
        parse(expr)
        out[prop] = {"e": expr, "refs": refs}
    return out


def follow(world: dict) -> None:
    """Every linked property worked out again, in the things' own order, inside its limits."""
    for naam, thing in world.items():
        for prop, link in thing["jod"].items():
            got = value(link["e"], dict({k: taar(v) for k, v in (thing.get("taar") or {}).items()}, **{f"r{i}": world[a]["maan"][b] for i, (a, b) in enumerate(link["refs"])}))
            thing["maan"].update(checked(thing["card"], {prop: got}, naam))


def things(spec: dict) -> dict:
    """The world's things by name, each with its card, its parent and its first properties; what is wrong is refused."""
    lib, out = cards(), {}
    given = (spec or {}).get("cheezein") or []
    if not isinstance(given, list) or not given or len(given) > MOST:
        raise VastuError(f"cheezein is a list of 1 to {MOST} things")
    for x in given:
        naam = str((x or {}).get("naam") or "").strip()
        if not naam or naam in out or ":" in naam:
            raise VastuError(f"a thing needs its own naam (without a colon): {naam!r}")
        card = lib.get(str(x.get("card") or ""))
        if not card:
            raise VastuError(f"{naam}: no card {x.get('card')!r} (there are {', '.join(lib)}); HOLD: it needs a new card")
        extra = set(x) - {"naam", "card", "par", "x", "y", "dx", "dy", "maan", "avastha", "jod", "taar", "chaal"}
        if extra:
            raise VastuError(f"{naam}: {', '.join(sorted(extra))} is not a field of a thing")
        par = str(x.get("par") or "")
        if par and par not in out:
            raise VastuError(f"{naam}: it stands on {par!r}, which is not a thing before it")
        if par and not out[par]["card"].get("naksha"):
            raise VastuError(f"{naam}: nothing can stand on {par!r}, its card has no naksha")
        if card.get("chahiye_par") and not par:
            raise VastuError(f"{naam}: a {card['naam']} stands on a scale: give par")
        for key, hi in (("x", 100), ("y", 100)):
            if not par and not 0 <= float(x.get(key, 50)) <= hi:
                raise VastuError(f"{naam}: {key} is 0 to {hi} across the picture")
        props = dict(defaults(card), **(state(card, x["avastha"]) if x.get("avastha") else {}))
        props.update(checked(card, x.get("maan") or {}, naam))
        chaal = dhaage(x.get("chaal"), naam)
        if any((properties(card).get(k) or {}).get("type") != "number" for k in chaal):
            raise VastuError(f"{naam}: chaal gives a number of this card the course it runs on")
        out[naam] = {"naam": naam, "card": card, "par": par, "taar": dhaage(x.get("taar"), naam), "chaal": chaal, "x": float(x.get("x", 50)), "y": float(x.get("y", 50)) * HIGH / 100,
                     "dx": float(x.get("dx") or 0), "dy": float(x.get("dy") or 0), "maan": props,
                     "jod": linked(naam, card, x.get("jod") or {}, dict(out, **{naam: {"card": card}}))}
    follow(out)
    return out


def moved_by(world: dict, name: str) -> list:
    """The things whose change moves this one: itself, what it stands on, and what its numbers follow (``jod``)."""
    out, look = [], [named(world, name)[0]]
    while look:
        naam = look.pop()
        if naam and naam not in out:
            out.append(naam)
            look += [world[naam]["par"]] + [r[0] for link in world[naam]["jod"].values() for r in link["refs"]]
    return out


def writes_a_scale(world: dict) -> bool:
    """Whether a thing here is a scale with its own numbers written: code writes no second row of them."""
    return any((t["card"].get("naksha") or {}).get("X") and not t["par"] and float(t["maan"].get("ank") or 0) > 0
               for t in world.values())


def named(world: dict, name: str) -> tuple:
    """(thing, place or value) that a name means: "Δt patti", "Δt patti: sira", "number line: 3.84"; ("", "") when none."""
    said = str(name or "").strip()
    low = {k.lower(): k for k in world}
    if said.lower() in low:
        return low[said.lower()], ""
    head, _, tail = said.partition(":")
    if tail and head.strip().lower() in low:
        return low[head.strip().lower()], tail.strip()
    return "", ""


def _chain(world: dict, thing: dict) -> tuple:
    """A thing's origin and size in the world's unit, and what it stands on."""
    if not thing["par"]:
        return thing["x"] + thing["dx"] + float(thing["maan"].get("hat_x", 0)), thing["y"] + thing["dy"] + float(thing["maan"].get("hat_y", 0)), \
            float(thing["maan"].get("size", 1)), {k: taar(v) for k, v in (thing.get("taar") or {}).items()}
    up = world[thing["par"]]
    x, y, size, on = _chain(world, up)
    return x + (thing["dx"] + float(thing["maan"].get("hat_x", 0))) * size, y + (thing["dy"] + float(thing["maan"].get("hat_y", 0))) * size, size * float(thing["maan"].get("size", 1)), \
        dict(naksha(up["card"], up["maan"], on), **{k: taar(v) for k, v in (thing.get("taar") or {}).items()})


def spot(world: dict, name: str) -> list:
    """Where a name is in the picture now, in percent [x, y] (0 to 100 both ways); [] when the world has no such name."""
    naam, tail = named(world, name)
    if not naam:
        return []
    thing = world[naam]
    x, y, size, on = _chain(world, thing)
    try:
        if tail and re.fullmatch(r"[-\u2212]?\d+(?:\.\d+)?", tail):
            p = float(tail.replace("\u2212", "-"))
            maps = naksha(thing["card"], thing["maan"], on)
            if thing["card"].get("jagah_par"):           # a curve at that moment, a graph's own axis at that value
                env = dict(env_of(thing["card"], thing["maan"], on), p=p)
                at = [value(e, env) for e in thing["card"]["jagah_par"]]
            elif "X" not in maps:
                return []
            else:
                at = [maps["X"](p), maps["V"](p) if "V" in maps else 0.0]
        else:
            at = where(thing["card"], thing["maan"], tail, on)
    except VastuError:
        return []
    return [round(x + at[0] * size, 2), round((y + at[1] * size) * 100 / HIGH, 2)]


def pal_ka(thing: dict, to: float, tak: float | None = None) -> float:
    """At which moment a thing that goes on its own way (``raah``) is when it has gone to ``to``: along its thread from where it is, as the player goes."""
    knots, now = (thing.get("chaal") or {}).get("maan"), float(thing["maan"].get("kshan") or 0)
    if not knots:
        return now
    way = raah(knots, float(thing["maan"].get("maan") or 0), float(to), now, tak)
    return way[1] if way else tak if tak is not None else now


def change(world: dict, name: str, maan: dict | None = None, avastha: str = "") -> dict:
    """What a line changes on a thing, checked (the thing keeps it for the next lines): {"thing", "maan"}."""
    naam, tail = named(world, name)
    if not naam or tail:
        raise VastuError(f"{name!r} is not a thing of this world (it has {', '.join(world)})")
    card = world[naam]["card"]
    new = dict(state(card, avastha) if avastha else {}, **checked(card, maan or {}, naam))
    if not new:
        raise VastuError(f"{naam}: say what changes (maan or avastha)")
    tied = sorted(set(new) & set(world[naam]["jod"]))
    if tied:
        raise VastuError(f"{naam}: {', '.join(tied)} follows {world[naam]['jod'][tied[0]]['refs'][0][0]!r} (jod): change that")
    if "maan" in new and "kshan" not in new and world[naam]["maan"].get("raah"):
        new["kshan"] = pal_ka(world[naam], new["maan"])
    world[naam]["maan"].update(new)
    follow(world)
    draw(card, world[naam]["maan"], _chain(world, world[naam])[3])      # it can be drawn there, or the change is refused
    return {"thing": naam, "maan": new}


def places(spec: dict) -> dict:
    """The world's map, as the place step would write it, known exactly: every thing and each of its places."""
    world, out = things(spec), {}
    for naam, thing in world.items():
        out[naam] = spot(world, naam)
        for place in thing["card"].get("jagah") or {}:
            if place != "beech":
                out[f"{naam}: {place}"] = spot(world, f"{naam}: {place}")
    return {k: v for k, v in out.items() if v}


def outside(world: dict) -> list:
    """The things whose drawing leaves the picture as they stand now (a number line longer than the frame)."""
    out = []
    for naam, _, x0, y0, x1, y1 in boxes(world):
        if naam not in out and (x0 < 0.5 or x1 > 99.5 or y0 < 0.5 or y1 > HIGH - 0.5):
            out.append(naam)
    return out


LETTER = 0.56                      # a letter's width as a share of its size (Figtree bold, measured over the cards' words)
CAPITAL = 0.1                      # and how much more a capital takes: "INSTANTANEOUS ACCELERATION" ran over the two walls of its box (28 December 2026)


def lambai(text: str) -> float:
    """How wide a text is at size 1."""
    return LETTER * len(str(text)) + CAPITAL * sum(c.isupper() for c in str(text))


def boxes(world: dict) -> list:
    """What stands in the picture now as boxes in the world's unit: (thing, its words or "", x0, y0, x1, y1)."""
    out = []
    for naam, thing in world.items():
        if not thing["maan"].get("dikhe", 1) or thing["card"].get("peeche"):      # (what stands behind it all is in nothing's way)
            continue
        x, y, size, on = _chain(world, thing)
        for g in draw(thing["card"], thing["maan"], on):
            a, pad = g["at"], g.get("mota", 0.0) / 2
            if g["kind"] == "text":
                w, h = lambai(g["text"]) * g["size"], g["size"] * 0.8
                left = a[0] - {"middle": w / 2, "end": w}.get(g["anchor"], 0.0)
                b = (left, a[1] - h, left + w, a[1])
            elif g["kind"] in ("rect", "tasveer", "khulna"):
                b = (a[0], a[1], a[0] + a[2], a[1] + a[3])
            elif g["kind"] == "circle":
                b = (a[0] - a[2], a[1] - a[2], a[0] + a[2], a[1] + a[2])
            else:
                b = (min(a[0::2]) - pad, min(a[1::2]) - pad, max(a[0::2]) + pad, max(a[1::2]) + pad)
            out.append((naam, g.get("text", ""), x + b[0] * size, y + b[1] * size, x + b[2] * size, y + b[3] * size))
    return out


FAINT = 0.3                        # a grid line or a light fill: words may stand on it
APART = 0.5                        # the least room a written word keeps from the strokes and words round it


def kshetra_ke_shabd(world: dict, par: str, wide: float, high: float) -> list:
    """Where a word of an area under a graph may stand, the best first (percent): in its middle, inside beside its height, inside over its
    base. [] when the word is of no area, or no place of it is said: then it stands over its thing like every word."""
    naam, tail = named(world, par)
    how = (world[naam]["card"].get("andar") or {}).get(tail) if naam else None      # the card says which of its places have room inside it
    if not how:
        return []
    x, y = spot(world, par)
    up = high * 100 / HIGH
    if how == "beech":
        return [[x, y], [x, y + up], [x, y - up], [x - 6, y], [x + 6, y]]
    if how == "daayein":
        return [[x + wide / 2 + 1.4, y], [x + wide / 2 + 1.4, y + up], [x - wide / 2 - 6, y]]
    return [[x, y - up * 0.9], [x - 6, y - up * 0.9], [x, y + 8]]


def standing_on(world: dict, andar: bool = False) -> tuple:
    """What a word may not stand on, in the world's unit: (the boxes of words, solid shapes and pictures; the strokes, each
    as its short straight pieces). A curve is its own line, not the box round it: a graph's curve has a box as large as the
    graph, so every place in it counted as taken and 17 of 2.2d's 28 first problems were words put on the axis's numbers
    (job ph24-a, 27 December 2026). ``andar``: a word that belongs in an area under a graph may stand on its fill."""
    solid, strokes = [], []
    for naam, thing in world.items():
        if not thing["maan"].get("dikhe", 1) or thing["card"].get("peeche"):
            continue
        x, y, size, on = _chain(world, thing)
        for g in draw(thing["card"], thing["maan"], on):
            if g["op"] < FAINT or andar and g["kind"] == "poly" and g.get("bhara") and thing["card"].get("andar"):
                continue
            a, pad = [(x if i % 2 == 0 else y) + v * size for i, v in enumerate(g["at"])], g.get("mota", 0.0) / 2 * size
            if g["kind"] == "text":
                w, h = lambai(g["text"]) * g["size"] * size, g["size"] * 0.8 * size
                left = a[0] - {"middle": w / 2, "end": w}.get(g["anchor"], 0.0)
                solid.append((left, a[1] - h, left + w, a[1]))
            elif g["kind"] in ("rect", "tasveer", "khulna"):
                w, h = g["at"][2] * size, g["at"][3] * size
                solid.append((a[0], a[1], a[0] + w, a[1] + h))
            elif g["kind"] == "circle":
                r = g["at"][2] * size
                solid.append((a[0] - r, a[1] - r, a[0] + r, a[1] + r))
            elif g["kind"] == "poly" and g.get("bhara"):
                solid.append((min(a[0::2]), min(a[1::2]), max(a[0::2]), max(a[1::2])))
            else:
                dots = list(zip(a[0::2], a[1::2])) + ([(a[0], a[1])] if g["kind"] == "poly" else [])
                strokes += [(p[0], p[1], q[0], q[1], pad) for p, q in zip(dots, dots[1:])]
    return solid, strokes


def _inside(stroke: tuple, box: tuple) -> float:
    """How much of a straight stroke lies in a box (Liang and Barsky)."""
    ax, ay, bx, by, pad = stroke
    lo, hi = 0.0, 1.0
    for p, q0, q1 in ((bx - ax, box[0] - pad - ax, box[2] + pad - ax), (by - ay, box[1] - pad - ay, box[3] + pad - ay)):
        if abs(p) < 1e-9:
            if q0 > 0 or q1 < 0:
                return 0.0
            continue
        s, e = sorted((q0 / p, q1 / p))
        lo, hi = max(lo, s), min(hi, e)
    return max(0.0, hi - lo) * math.hypot(bx - ax, by - ay)


def free_place(world: dict, wide: float, high: float, tries: list, taken: list = (), upar: float = 1.2, andar: bool = False) -> list:
    """Where a word of this size stands on nothing: the first of ``tries`` (percent [x, y], its middle) that is clear, else
    the clear place nearest the first of them, looked for over the whole picture; the place that covers least when none is
    clear, and never a word while a stroke would do. ``taken``: boxes of words already put there, in the world's unit;
    ``upar``: the height, in the same unit, that the top of the picture is kept for (a question line's card); ``andar``: it stands in an area."""
    solid, strokes = standing_on(world, andar)
    solid += [tuple(b) for b in taken]

    def at(x, y):
        cx = max(wide / 2 + 1, min(99 - wide / 2, float(x)))
        cy = max(high / 2 + upar, min(HIGH * 0.86 - high / 2, float(y) * HIGH / 100))      # the subtitle has the foot
        a = (cx - wide / 2 - APART, cy - high / 2 - APART, cx + wide / 2 + APART, cy + high / 2 + APART)
        over = sum(max(0.0, min(a[2], b[2]) - max(a[0], b[0])) * max(0.0, min(a[3], b[3]) - max(a[1], b[1])) for b in solid)
        return over * 10 + sum(_inside(s, a) for s in strokes), cx, cy

    best = None
    for x, y in tries:
        got = at(x, y)
        if best is None or got[0] < best[0] - 1e-9:
            best = got
        if got[0] <= 0:
            break
    if best[0] > 0:
        _, nx, ny = at(*tries[0])
        near = lambda q: math.hypot(q[1] - nx, (q[2] - ny) * 1.6)         # a word beside its thing reads as its name; far above, not
        spots = [at(x, y) for x in range(4, 97, 2) for y in range(4, 87, 2)]
        clear = [q for q in spots if q[0] <= 0]
        best = min(clear, key=near) if clear else min([best, *spots], key=lambda q: (round(q[0], 1), near(q)))
    return [round(best[1], 2), round(best[2] * 100 / HIGH, 2)]


def crossed(world: dict, a: list, b: list) -> list:
    """The words a straight stroke from a to b (percent) would run through, leaving out what it starts or ends in."""
    (ax, ay), (bx, by) = ((p[0], p[1] * HIGH / 100) for p in (a, b))
    out = []
    for _, words_, x0, y0, x1, y1 in boxes(world):
        if not words_ or any(x0 - 0.4 <= x <= x1 + 0.4 and y0 - 0.4 <= y <= y1 + 0.4 for x, y in ((ax, ay), (bx, by))):
            continue
        lo, hi = 0.0, 1.0                                       # the part of the stroke inside the box (Liang and Barsky)
        for p, q0, q1 in ((bx - ax, x0 - ax, x1 - ax), (by - ay, y0 - ay, y1 - ay)):
            if abs(p) < 1e-9:
                if q0 > 0 or q1 < 0:
                    lo, hi = 1.0, 0.0
                continue
            s, e = sorted((q0 / p, q1 / p))
            lo, hi = max(lo, s), min(hi, e)
        if hi - lo > 0:
            out.append(words_)
    return out


# BIE's own question card stands at the top of the picture on a line that asks (percent of its height)
ASK_FOOT = 16.0


def under_the_question(world: dict) -> list:
    """The words that stand where a question line's card comes: [(thing, words)]."""
    return [(b[0], b[1]) for b in boxes(world) if b[1] and b[3] < ASK_FOOT * HIGH / 100 and b[4] > 8 and b[2] < 92]


def crowded(world: dict, paas: float = 0.0) -> list:
    """The pairs of words that stand on each other as the world stands now: ("3.8402" of the dot, "3.84" of the mark). ``paas``: words of
    two things on one level that stand nearer than this are read as one ("Bslope = −1") and are counted too."""
    said, out = [b for b in boxes(world) if b[1]], []
    for i, a in enumerate(said):
        for b in said[i + 1:]:
            across, down = min(a[4], b[4]) - max(a[2], b[2]), min(a[5], b[5]) - max(a[3], b[3])
            if a[0] != b[0] and (across > 0.3 and down > 0.3 or paas and across > -paas and down > 0.5 * min(a[5] - a[3], b[5] - b[3])):
                out.append((f"{a[0]}: {a[1]!r}", f"{b[0]}: {b[1]!r}"))
    return out


def kiska_naam(world: dict, k: str) -> int:
    """How many other things of its own kind the words of ``k`` stand on: a name that lies on another dot is read as that one's ("coming down" over the dot of the way up, 2.4 g)."""
    all_ = [b for b in boxes(world) if world[b[0]]["card"]["id"] == world[k]["card"]["id"]]
    mine, others = [b for b in all_ if b[0] == k and b[1]], [b for b in all_ if b[0] != k and not b[1]]
    return sum(any(min(a[4], b[4]) - max(a[2], b[2]) > 0.2 and min(a[5], b[5]) - max(a[3], b[3]) > 0.2 for a in mine) for b in others)


def _andar(poly: list, p: tuple) -> bool:
    """Whether a point is inside a polygon."""
    x, y, hit = p[0], p[1], False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            hit = not hit
    return hit


def dhake(world: dict) -> list:
    """The words another thing's stroke or shape runs over as the world stands now: [(the thing, its words, what lies on them)]. A word is
    lost when a line goes along it or a bar covers a part of it; a line that only cuts a corner of its box is not counted. ``crowded``
    knows words on words alone: "doori (m)" stood under a green bar, and "slope = 4.1" across its own triangle (28 December 2026)."""
    words_, marks = [], []
    for naam, thing in world.items():
        if not float(thing["maan"].get("dikhe", 1) or 0) or thing["card"].get("peeche"):
            continue
        x, y, size, on = _chain(world, thing)
        for g in draw(thing["card"], thing["maan"], on):
            a, pad = [(x if i % 2 == 0 else y) + v * size for i, v in enumerate(g["at"])], g.get("mota", 0.0) / 2 * size
            if g["kind"] == "text":
                if g["op"] >= FAINT:
                    w, h = lambai(g["text"]) * g["size"] * size, g["size"] * 0.72 * size
                    left = a[0] - {"middle": w / 2, "end": w}.get(g["anchor"], 0.0)
                    words_.append((naam, g["text"], (left, a[1] - h, left + w, a[1])))
            elif g["kind"] == "poly" and g.get("bhara") and g["op"] >= 0.4:
                marks.append((naam, "poly", list(zip(a[0::2], a[1::2]))))
            elif g["op"] <= 0.45 and not (g["kind"] == "line" and g["op"] > 0.36):
                continue                                 # a glow, a grid, a light fill
            elif g["kind"] in ("rect", "tasveer", "khulna") and g.get("bhara", 1) and "mota" not in g:
                marks.append((naam, "box", (a[0], a[1], a[0] + g["at"][2] * size, a[1] + g["at"][3] * size)))
            elif g["kind"] == "circle" and g.get("bhara"):
                r = g["at"][2] * size
                marks.append((naam, "box", (a[0] - r, a[1] - r, a[0] + r, a[1] + r)))
            elif g["kind"] in ("line", "curve"):
                dots = list(zip(a[0::2], a[1::2]))
                marks += [(naam, "line", (p[0], p[1], q[0], q[1], pad)) for p, q in zip(dots, dots[1:])]
    out: dict = {}
    for naam, text, b in words_:
        wide, high, lost, andar = b[2] - b[0], b[3] - b[1], {}, {}
        for other, kind, m in marks:
            if other == naam:
                continue
            if kind == "poly":                           # an area that takes in a part of a word: "t (s)" with its t under the strips (2.3h line 16)
                spots = [(b[0] + wide * (i + 0.5) / 12, b[1] + high * (j + 0.5) / 3) for i in range(12) for j in range(3)]
                share = sum(_andar(m, p) for p in spots) / len(spots)
                if 0 < share:
                    andar[other] = andar.get(other, 0) + share
            elif kind == "box":
                w, h = min(b[2], m[2]) - max(b[0], m[0]), min(b[3], m[3]) - max(b[1], m[1])
                inside = m[0] <= b[0] and m[1] <= b[1] and m[2] >= b[2] and m[3] >= b[3]
                if w > 0.25 * high and h > 0.35 * high and not inside:
                    lost[other] = lost.get(other, 0) + w / max(wide, 1e-9)
            else:
                lost[other] = lost.get(other, 0) + _inside(m, (b[0], b[1] + 0.12 * high, b[2], b[3] - 0.12 * high)) / max(min(wide, 4 * high), 1e-9)
        for other, share in andar.items():
            if 0.08 < share < 0.92:
                lost[other] = lost.get(other, 0) + 1
        for other, much in lost.items():
            if much > 0.3:
                out[(naam, text, other)] = much
    return list(out)


def chhote(world: dict, least: float = 1.0) -> list:
    """The words too small to read on a tablet as the world stands now: [(the thing, its words, how big)], in the world's unit (of 100 across)."""
    out = []
    for naam, thing in world.items():
        if float(thing["maan"].get("dikhe", 1) or 0):
            _, _, size, on = _chain(world, thing)
            out += [(naam, g["text"], round(g["size"] * size, 2)) for g in draw(thing["card"], thing["maan"], on) if g["kind"] == "text" and g["op"] >= FAINT and g["size"] * size < least - 1e-6 and g["text"].strip()]
    return out


def for_player(spec: dict) -> list:
    """The world's things as the player takes them: their card's id, their place and their properties now."""
    return [{"naam": t["naam"], "card": t["card"]["id"], "par": t["par"], "x": t["x"], "y": t["y"], "dx": t["dx"],
             "dy": t["dy"], "maan": dict(t["maan"]), **{k: t[k] for k in ("jod", "taar", "chaal") if t.get(k)}} for t in (spec if "cheezein" not in spec else things(spec)).values()]


def cards_of(ids) -> dict:
    """The cards the player needs, with only what it draws from."""
    keep = ("id", "maan", "banao", "naksha", "hisaab", "jagah", "taar", "sthir", "peeche")
    lib, out = cards(), {}
    for i in sorted(set(ids)):
        if i not in lib:
            continue
        out[i] = {k: lib[i][k] for k in keep if k in lib[i]}
        mine = {n for n in (p.get("tasveer") or p.get("khulna") for p in lib[i]["banao"]) if n and not n.startswith("@")}
        if mine:
            out[i]["tasveer"] = {n: "data:image/webp;base64," + base64.b64encode(picture(n).read_bytes()).decode() for n in sorted(mine)}
            open_ones = {p["khulna"] for p in lib[i]["banao"] if "khulna" in p}
            if open_ones:
                out[i]["khulna"] = {n: walls(n) for n in sorted(open_ones)}
    return out


def film_cards() -> dict:
    """The cards a film may use: not those whose ``ghar`` is the game ("khel"), where a drawn wall or cup is enough; in a film
    a real thing keeps a picture at the films' own level (Navin's verdict, 26 December 2026)."""
    return {i: c for i, c in cards().items() if not c.get("ghar")}


def catalogue() -> str:
    """The cards in words, for the film's maker who picks them: what each is, its properties with their limits, its places."""
    out = []
    for card in film_cards().values():
        props = []
        for name, spec in (card.get("maan") or {}).items():
            kind = f"{spec['min']:g} to {spec['max']:g}, " if spec["type"] == "number" and abs(spec["max"]) < 1e5 else \
                "a colour, " if spec["type"] == "color" else "words, " if spec["type"] == "text" else ""
            shown = json.dumps(spec["default"], ensure_ascii=False)
            props.append(f"{name} ({kind}{shown} unless given): {spec['kya']}")
        out.append(f"- {card['id']}: {card['kya']}." + (" Stands on another thing (par)." if card.get("chahiye_par") else "")
                   + (" Others stand on its values." if card.get("naksha") else "") + "\n    " + "\n    ".join(props)
                   + (f"\n    places: {', '.join(card.get('jagah') or {})}" if card.get("jagah") else "")
                   + (f"\n    states: {', '.join(card['avastha'])}" if card.get("avastha") else ""))
    return "\n".join(out)


def plate(kind: str = "neela", wide: int = 1672, high: int = 941):
    """A quiet ground for a world of things, made by code: a soft light in the middle, a fine grain so no bands show."""
    import numpy as np
    from PIL import Image
    dark, light = (np.array(c, dtype=float) for c in PLATES.get(kind) or PLATES["neela"])
    y, x = np.mgrid[0:high, 0:wide]
    far = np.sqrt(((x / wide - 0.5) / 0.75) ** 2 + ((y / high - 0.42) / 0.8) ** 2)
    k = np.clip(1 - far, 0, 1) ** 1.4
    grain = np.random.default_rng(7).normal(0, 1.6, (high, wide))
    out = dark + (light - dark) * k[..., None] + grain[..., None]
    return Image.fromarray(np.clip(out, 0, 255).astype("uint8"), "RGB")


def colour(name, env: dict) -> str:
    got = env.get(name) if isinstance(env.get(name), str) else name
    return str(got)
