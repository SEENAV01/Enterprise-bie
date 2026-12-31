"""Soch: what a teacher line means, thought out once, before a film, a game or a note is made from it (the per-line form's
second half; Navin, 27 December 2026, 10:56: a film's word and a thing's place came apart because nobody had thought the line
through; his yes to the sample "Chord se tangent", 16:29: one form, and film, game and notes all made from it).

The chhaya (``bie.line-tags/1``) says what a line shows in one kriya on one word. It does not say what the line leaves
unsaid (which two points, how much, what must not be shown yet), nor why it is true, what a learner gets wrong there, what
he does with it in a game, or where it goes in the notes. Each maker had to guess that again. The soch
(``bie.chhaya-soch/1``, one file per film, written in the same sitting as the chhaya) holds it once:

* ``lines``: per teacher line ``n``: ``ankahi`` (what the line itself does not say and the picture must have right),
  ``kise`` (what "dono", "wahi", "usi" point at), ``pal`` (each thing that happens, on the word it happens on, in the
  order spoken, and where or how far it goes: ``se``, ``tak``) and ``maan`` (every number used that the line does not say,
  with how it is worked out);
* ``baatein``: per teaching point of the script: ``shart`` (when it is true, measured from where, which way is plus),
  ``kyun`` (why it is true), ``galat`` (the wrong thought and what breaks it), ``khel`` (what the learner does, each
  wrong try with its own reason, the same idea asked again; or why no game) and ``notes`` (which kinds of box it becomes).

A heading with a motion model says one thing more: ``kiska``, whose each thing of the film is ({"Curve": "gaadi", "Velocity teer":
"cheez", "Newton": ""}), and on a moment whose it is there when it differs. "Graph", "Teer" and "Speedometer" do not say it
themselves; 58 of 71 lines of 2.2f and 2.2g could not be joined to a motion for want of it, and a join that guesses puts the car's
graph under the ball's line (Astra's sixth task, 27 December 2026).

The writer never works a number out for BIE: it says how (an ask of the heading's motion model, or a sum) and code works
it out. ``check`` names every way the form is incomplete or wrong. It cannot tell whether a reason is good teaching; that
stays with a reader. No AI is asked here, and nothing is written for one chapter or one subject. ``shart``, a reason for
each wrong try, the question asked again and units worked out with the number come from GPT-6.3 Astra's form study
(``bie.sabak/1``, 27 December 2026); ``khokhla`` comes from what that study's own checks let through.
"""
from __future__ import annotations

import ast
import math
import operator
import re
from fractions import Fraction

from . import paimana, sawaal, shabd

SCHEMA = "bie.chhaya-soch/1"
MAX_PAL = 4
MAX_ANKAHI = 3
ANKAHI_WORDS, PAL_WORDS, AIM_WORDS, BAAT_WORDS = 25, 18, 16, 30
SAME_WORDS = 8                     # notes that carry this many words of the script in a row are the script, not notes
KISE = {"dono": 2, "teeno": 3, "teenon": 3, "chaaro": 4, "chaaron": 4, "wahi": 1, "wohi": 1, "yahi": 1, "usi": 1, "isi": 1}
# units: how many of the base unit, and of which bases; °C has its own (it is not a multiple of a kelvin), and so has ₹
IKAI = {"m": (1, "L"), "km": (1000, "L"), "cm": ("0.01", "L"), "mm": ("0.001", "L"), "µm": ("0.000001", "L"), "nm": ("0.000000001", "L"),
        "pm": ("0.000000000001", "L"), "metre": (1, "L"), "metres": (1, "L"), "kilometre": (1000, "L"), "kilometres": (1000, "L"),
        "s": (1, "T"), "ms": ("0.001", "T"), "min": (60, "T"), "h": (3600, "T"), "second": (1, "T"), "seconds": (1, "T"),
        "minute": (60, "T"), "minutes": (60, "T"), "ghanta": (3600, "T"), "ghante": (3600, "T"), "kg": (1, "M"), "g": ("0.001", "M"),
        "mg": ("0.000001", "M"), "mol": (1, "n"), "K": (1, "K"), "°C": (1, "°"), "A": (1, "I"), "C": (1, "I T"), "V": (1, "M L L I- T- T- T-"),
        "N": (1, "M L T- T-"), "J": (1, "M L L T- T-"), "kJ": (1000, "M L L T- T-"), "eV": ("0.0000000000000000001602", "M L L T- T-"),
        "W": (1, "M L L T- T- T-"), "Pa": (1, "M L- T- T-"), "kPa": (1000, "M L- T- T-"), "atm": (101325, "M L- T- T-"),
        "bar": (100000, "M L- T- T-"), "Hz": (1, "T-"), "L": ("0.001", "L L L"), "litre": ("0.001", "L L L"), "mL": ("0.000001", "L L L"),
        "ml": ("0.000001", "L L L"), "%": ("0.01", ""), "₹": (1, "₹")}
_ATOM = "|".join(re.escape(u) for u in sorted(IKAI, key=len, reverse=True))
_UNIT = rf"(?:{_ATOM})(?:[²³]|\^[23])?(?:\s?/\s?(?:{_ATOM})(?:[²³]|\^?[23])?(?!\w)|[ ·](?:{_ATOM})(?:⁻[¹²³]|\^?[-−][123])| per (?:{_ATOM})(?: squared?)?(?!\w))*"
NUMBER = re.compile(rf"(?<![\w.₀-₉])([−-]?\d+(?:,\d{{2,3}})*(?:\.\d+)?)(?:\s*({_UNIT})(?![\w⁻]))?")
OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv, ast.Pow: operator.pow}
# a line that states its own condition ("... sirf X par sach hai"). A reader passes a shart that has lost it: he fills the gap
# from the line and calls the form right (seen in a blind trial, 27 December 2026)
HADD = re.compile(r"\bsirf\s+((?:[^\s,;:.?!]+\s+){1,4}?)par\s+(?:hi\s+)?(?:sach|sahi|chal|laagu|lag|kaam|theek)", re.I)
# words that tell no maker how far a thing goes (BIE's first filling, 27 December 2026: "patti kai kadamon mein sikude", "kadam-
# dar-kadam zoom": on 4 of 18 lines the maker still had to guess how much)
ANDAZA = set("""kai kuchh thoda thodi thode zara zyada kam aur bahut lagbhag bilkul chhota chhoti chhote bada badi bade paas door
    dheere tez kadam kadamon dar mein tak se ho jaaye aise waise neeche upar andar bahar""".split())
CHUNA_WORDS = 15
SAME_PICTURE = 3                   # one sentence of what is seen standing on this many lines is a form filled, not a line thought out


NAMED = re.compile(r"(?i)\b(?:table|fig(?:ure)?|example|eq(?:uation)?|section|chapter|unit|level)\.?\s*\(?\d+(?:\.\d+)*[a-z]?\)?")
AKELA = re.compile(r"(?<![\w./^₀-₉⁰¹²³⁴-⁹])(\d+(?:,\d{2,3})*(?:\.\d+)?)(?![\w²³₀-₉]|\.\d)")      # a number standing by itself


def numbers(text: str) -> list:
    """The quantities a sentence states: [(value, unit)], a number with a decimal point or a unit. "Table 2.1", "Fig. 2.1"
    and a heading's number are names, not quantities."""
    text = NAMED.sub(" ", str(text or ""))
    out = []
    for found in NUMBER.finditer(text):
        said, unit = found.group(1).replace("−", "-").replace(",", ""), found.group(2) or ""
        if unit or "." in said:
            out.append((Fraction(said), unit))
    return out


def ank(text: str) -> list:
    """Every number written in figures, with its unit when it has one ("18 hue", "45 m"), less the ones that are part of a
    name, a power or a formula's letters ("Table 2.1", "v²", "0.08 t³", "Δt/2") and a bare 0."""
    out = numbers(text)
    text = NAMED.sub(" ", str(text or ""))
    for found in AKELA.finditer(text):
        value = Fraction(found.group(1).replace(",", ""))
        if value and not any(_close(value, abs(v)) for v, _ in out):
            out.append((value, ""))
    def formula(value) -> bool:                    # "0.08 t³" and "2 t₁" are a formula's letters; "400 m²" is a quantity
        beside = re.search(rf"(?<![\d.]){re.escape(_as_said(value))}0*\s*([a-zA-Z])(?:[₀-₉]+[²³]?|[²³])", text)
        return bool(beside) and ikai(beside.group(1)) is None
    return [q for q in out if not formula(q[0])]


def _as_said(value: Fraction) -> str:
    return f"{float(abs(value)):g}"


def bola_nahi_dikha(row: dict, tag: dict, line: str) -> list:
    """The numbers the voice says on this line that nothing on the screen shows (NIYAM F-0a, dikhaya = bola). A word that is
    itself the number counts as shown, unless its own picture shows another one of its unit: "45 m" said over a sum that ends in 20 m is
    how a right sum of the wrong height was let through (Astra's fourth task, 27 December 2026)."""
    seen = [q for k in ("dekhna", "raasta", "badlaav") for q in ank(f"{tag.get(k) or ''} ")]
    for one in [p for p in row.get("pal") or [] if isinstance(p, dict)]:
        own = [q for k in ("dikhe", "se", "tak") for q in ank(f"{one.get(k) or ''} ")]
        seen += own + [q for q in ank(f"{one.get('shabd') or ''} ") if not any((q[1] and ikai(q[1])) == (o[1] and ikai(o[1])) for o in own)]
    for entry in [e for e in row.get("maan") or [] if isinstance(e, dict) and e.get("screen") is True]:
        seen += ank(f"{entry.get('likho') or ''} ") + [(Fraction(n), "") for n in re.findall(r"\d+(?:\.\d+)?", str(entry.get("hisaab") or ""))]
        for asked in (entry.get("puch") or {}).values() if isinstance(entry.get("puch"), dict) else ():
            seen += [(Fraction(str(n)), "") for n in (asked if isinstance(asked, list) else [asked])
                     if not isinstance(n, bool) and re.fullmatch(r"\d+(?:\.\d+)?", str(n))]
    return [f"{_as_said(v)}{' ' + u if u else ''}" for v, u in ank(line + " ") if not any(_close(abs(v), abs(s)) for s, _ in seen)]


def ikai(text: str) -> tuple | None:
    """A unit as (how many base units, {base: power}): "km/h" is (5/18, {"L": 1, "T": -1}). None for one it does not know."""
    size, bases = Fraction(1), {}
    said = re.sub(r" per (\w+) squared?\b", r"/\1²", str(text or "").strip()).replace(" per ", "/").replace("·", " ").replace("−", "-")      # "metre per second square" is an acceleration
    said = re.sub(r"\s*/\s*", " /", said)
    for part in said.split():
        found = re.fullmatch(rf"(/?)({_ATOM})(?:\^?(⁻?[¹²³]|-?[123]))?", part)
        if not found:
            return None
        power = int((found.group(3) or "1").translate(str.maketrans("⁻¹²³", "-123"))) * (-1 if found.group(1) else 1)
        many, made = IKAI[found.group(2)]
        size *= Fraction(str(many)) ** power
        for base in made.split():
            bases[base.rstrip("-")] = bases.get(base.rstrip("-"), 0) + (-power if base.endswith("-") else power)
    return (size, {b: n for b, n in bases.items() if n}) if said else (Fraction(1), {})


def ganit(text: str) -> tuple:
    """A sum written out, worked out exactly with its units: "7.84 m ÷ 2 s" is (98/25, {"L": 1, "T": -1}), in base units.
    The second is None when no number carries a unit. Unlike units are not added; anything but numbers, units and
    + − × ÷ ^ √ ( ) is refused."""
    parts, named = [], []

    def keep(found):
        unit = ikai(found.group(2) or "") or (Fraction(1), {})
        named.append(bool(found.group(2)))
        parts.append((Fraction(found.group(1).replace("−", "-").replace(",", "")) * unit[0], unit[1]))
        return f" q{len(parts) - 1} "
    said = str(text or "").split("=")[0].replace("–", "-").replace("−", "-").replace("×", "*").replace("÷", "/")
    said = re.sub(r"(?<=[\d)a-zA-Z²³¹%])\s*-\s*(?=[\d(])", " - ", said)              # "4 - 0.2" and "4-0.2" are the same sum
    said = re.sub(r"√\s*(\d+(?:\.\d+)?|\((?:[^()]|\([^()]*\))*\))", r"(\1)^0.5", said)                 # √2 and √(2 m ÷ 5 m/s²)
    said = re.sub(r"(?<=[\d)])\s*(?:\^|\*\*)\s*(?:0\.5(?!\d)|\(\s*1\s*/\s*2\s*\))", "**half ", said)             # a square root
    said = re.sub(r"(?<=[\d)])\s*(?:\^|\*\*)\s*(\d+)", lambda m: f"**p{m.group(1)}", said)      # a power of a number; m/s^2 is a unit
    said = NUMBER.sub(keep, re.sub(r"- (?=\d)", "- + ", said)).replace("- +", "-")

    def go(node):
        if isinstance(node, ast.Expression):
            return go(node.body)
        if isinstance(node, ast.Name) and re.fullmatch(r"q\d+", node.id) and int(node.id[1:]) < len(parts):
            return parts[int(node.id[1:])]
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
            value, unit = go(node.operand)
            return (-value if isinstance(node.op, ast.USub) else value), unit
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow) and isinstance(node.right, ast.Name) and re.fullmatch(r"p\d\d?", node.right.id):
            power, (value, unit) = int(node.right.id[1:]), go(node.left)
            if power > 12:
                raise ValueError("a power is a small whole number")
            return value ** power, {b: n * power for b, n in unit.items() if n * power}
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow) and isinstance(node.right, ast.Name) and node.right.id == "half":
            value, unit = go(node.left)
            if value < 0 or any(n % 2 for n in unit.values()):
                raise ValueError(f"{text!r} takes the root of {'a minus number' if value < 0 else 'a unit that has none'}")
            return Fraction(math.sqrt(value)), {b: n // 2 for b, n in unit.items()}
        if isinstance(node, ast.BinOp) and type(node.op) in OPS and not isinstance(node.op, ast.Pow):
            (a, one), (b, two) = go(node.left), go(node.right)
            if isinstance(node.op, (ast.Add, ast.Sub)):
                if one != two:
                    raise ValueError(f"{text!r} adds or takes away unlike units")
                return OPS[type(node.op)](a, b), one
            sign = 1 if isinstance(node.op, ast.Mult) else -1
            both = {k: one.get(k, 0) + sign * two.get(k, 0) for k in {**one, **two}}
            return Fraction(OPS[type(node.op)](a, b)), {k: n for k, n in both.items() if n}
        raise ValueError("only numbers, units and + − × ÷ ^ √ ( )")
    try:
        value, unit = go(ast.parse(said.strip(), mode="eval"))
    except (SyntaxError, ZeroDivisionError, TypeError) as exc:
        raise ValueError(f"{type(exc).__name__}: only numbers, units and + − × ÷ ^ √ ( )") from None
    return value, (unit if any(named) else None)


def kitna(entry: dict, model: dict | None = None):
    """What a ``maan`` entry comes to, in the unit it is written in: its ask of the heading's motion model, or its own sum.
    ValueError says why it cannot."""
    from .saancha import gati
    if entry.get("puch"):
        if not model:
            raise ValueError("puch asks a motion model and this heading has none; write the sum in hisaab")
        try:
            got = gati.nikalo(model, entry["puch"])
        except (KeyError, TypeError, ValueError, AttributeError) as exc:
            raise ValueError(f"the model cannot answer {entry['puch']}: {exc}") from None
        if got is None:
            raise ValueError(f"the model has no answer to {entry['puch']}")
        return got
    if not entry.get("hisaab"):
        raise ValueError("say how it is worked out: puch (an ask of the model) or hisaab (a sum)")
    got, unit = ganit(entry["hisaab"])
    said = _likha(entry)[1]
    want = ikai(said) if said else (Fraction(1), {})
    if want is None:                                  # a unit of its own ("guna", "electron"): only the number is held
        return got
    if unit is None:
        if want[1] or want[0] != 1:
            raise ValueError(f'write the sum with its units, as in "7.84 m ÷ 2 s", so that {said} comes out of it')
        return got
    if unit != want[1]:
        raise ValueError(f"the sum does not come out in {said or 'a plain number'}")
    return got / want[0]


def _likha(entry: dict) -> tuple:
    """(digits, unit) of the number as the entry writes it; ("", "") when it does not start with a number."""
    found = re.match(r"^\s*([−-]?\d+(?:\.\d+)?)\s*(.*)$", str(entry.get("likho") or "").replace(",", ""))
    return (found.group(1).replace("−", "-"), found.group(2).strip()) if found else ("", "")


def maan_problems(entry: dict, model: dict | None = None) -> list:
    """What is wrong with one number of a line: its working, its value, its unit."""
    from .saancha import gati
    name = str(entry.get("kya") or "").strip()
    out = [] if name else ["maan without kya (what the number is of)"]
    digits, unit = _likha(entry)
    if not digits:
        return out + [f"maan {name or '?'}: likho must be the number as it is written, with its unit, got {entry.get('likho')!r}"]
    if not isinstance(entry.get("screen"), bool):
        out.append(f"maan {name or '?'}: screen is true or false (may this number be seen on this line?)")
    try:
        got = float(kitna(entry, model))
    except ValueError as exc:
        return out + [f"maan {name or '?'}: {exc}"]
    places = len(digits.partition(".")[2])
    if abs(got - float(digits)) > 0.5 * 10 ** -places + 1e-9:
        out.append(f"maan {name or '?'}: it comes to {got:.6g}, not {digits}")
    if entry.get("puch") and unit:
        want = gati.ikai_of(model, entry["puch"])
        if want and gati._ikai(unit) != gati._ikai(want):
            out.append(f"maan {name or '?'}: its unit is {want}, not {unit}")
    return out


def _texts(value) -> list:
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        return [t for v in value.values() for t in _texts(v)]
    if isinstance(value, (list, tuple)):
        return [t for v in value for t in _texts(v)]
    return []


def _close(a, b) -> bool:
    return abs(float(a) - float(b)) <= 1e-9 * max(1.0, abs(float(a)))


def _same(one: tuple, other: tuple) -> bool:
    """The same quantity: one value, and one unit where both name theirs (4 s is not 4 m/s)."""
    return _close(one[0], other[0]) and (not one[1] or not other[1] or ikai(one[1]) == ikai(other[1]))


def jaane_hue(tags: dict, texts: list, soch: dict, model: dict | None = None) -> list:
    """Every quantity this film may state without working it out: what its lines and things say, what the heading's model
    is made of, and each ``maan`` of the soch with the times it was asked at."""
    known = [Fraction(0)] + [v for t in texts for v, _ in numbers(t)]
    known += [v for t in _texts([tags.get("vastu_kosh"), tags.get("duniya")]) for v, _ in numbers(t)]
    for row in soch.get("lines") or []:
        for entry in row.get("maan") or []:
            if not isinstance(entry, dict):
                continue
            known += [v for v, _ in numbers(f"{entry.get('likho') or ''} ")]
            known += [Fraction(n.replace("−", "-")) for t in (str(entry.get("hisaab") or ""),) for n in re.findall(r"\d+(?:\.\d+)?", t)]
            for key, asked in (entry.get("puch") or {}).items() if isinstance(entry.get("puch"), dict) else ():
                if key not in ("t", "dt", "x"):
                    continue
                at = [Fraction(str(n).replace("−", "-")) for n in (asked if isinstance(asked, list) else [asked])
                      if not isinstance(n, bool) and re.fullmatch(r"[−-]?\d+(?:\.\d+)?", str(n))]
                known += at + ([at[1] - at[0]] if len(at) == 2 else [])      # the span between two times is known too
    for name in (model or {}).get("gati") or {}:
        from .saancha import gati
        for t0, t1, poly, _ in gati.tukde(model, name):
            known += [t0, t1, *poly]
    for fact in (model or {}).get("kitab") or []:
        try:
            known.append(Fraction(str(fact.get("kitna"))))
        except (ValueError, ZeroDivisionError):
            pass
    return known


def anjaan(text: str, known: list) -> list:
    """The quantities of a sentence that nothing accounts for, as written. A difference of two known ones is known."""
    out = []
    for value, unit in numbers(text):
        if any(_close(abs(value), abs(k)) for k in known):
            continue
        out.append(f"{float(value):g}{' ' + unit if unit else ''}")
    return out


def _run(text: str) -> list:
    return re.findall(r"[^\W_]+", str(text or "").lower())


def dohraya(note: str, texts: list, many: int = SAME_WORDS) -> str:
    """The words a note takes over from the script, when ``many`` or more stand in a row; "" when it says it its own way."""
    said = [_run(t) for t in texts]
    joined = [" " + " ".join(s) + " " for s in said]
    words = _run(note)
    for i in range(len(words) - many + 1):
        piece = " ".join(words[i:i + many])
        if any(f" {piece} " in t for t in joined):
            return piece
    return ""


def _short(where: str, field: str, text, most: int) -> list:
    if not isinstance(text, str) or not text.strip():
        return [f"{where}: {field} is empty"]
    return [f"{where}: {field} is {len(text.split())} words, at most {most}"] if len(text.split()) > most else []


def kitna_problems(moment: dict, amount: set, known: list) -> list:
    """What a moment leaves to a guess: where a thing that moves or changes ends (``tak``: a named place or thing, or a number with
    its unit; ``se`` where it starts, when the line does not say). A number nobody worked out is the writer's own choice, and
    says why it is that much (``chuna``)."""
    out, ends = [], [str(moment.get(k) or "").strip() for k in ("tak", "se")]
    if moment.get("kriya") in amount:
        words = _run(ends[0])
        if not words:
            out.append(f"{moment['kriya']} needs tak: where it ends or how much it becomes (a named place or thing, or a number with its unit)")
        elif not set(words) - ANDAZA:
            out.append(f"tak {ends[0]!r} leaves the maker to guess: name the place, or give the number")
    lost = [x for t in ends for x in anjaan(t, known)]
    if lost and not str(moment.get("chuna") or "").strip():
        out.append(f"{', '.join(lost)} in tak is worked out nowhere: put it in maan, or, when it is your own choice, say in chuna why that much")
    if str(moment.get("chuna") or "").strip():
        out += _short("a moment", "chuna", moment["chuna"], CHUNA_WORDS)
    return out


def line_problems(row: dict, tag: dict, text: str, kosh: set, kriya: set, model: dict | None = None) -> list:
    """What is wrong with one line's thinking."""
    out, unsaid = [], row.get("ankahi")
    if not isinstance(unsaid, list) or len(unsaid) > MAX_ANKAHI:
        out.append(f"ankahi is a list of at most {MAX_ANKAHI} short sentences ([] when the line leaves nothing unsaid)")
    else:
        for one in unsaid:
            out += _short("ankahi", "a sentence", one, ANKAHI_WORDS)
    points_at = row.get("kise") if isinstance(row.get("kise"), dict) else {}
    around = re.sub(r"(?i)\bchaaro(?:n)?\s+(?:taraf|or|ore)\b", " ", text)          # "all around" is not four things
    for word in dict.fromkeys(w for w in _run(around) if w in KISE):
        named = str(points_at.get(word) or "").strip()
        if not named:
            out.append(f'kise: the line says "{word}"; name what it points at')
        elif KISE[word] > 1 and len(re.split(r"\s*(?:,|\+|\baur\b|\band\b)\s*", named)) < KISE[word]:
            out.append(f'kise: "{word}" is {KISE[word]} things, and {named!r} names fewer')
    plain, last, main = sawaal._plain(text), -1, sawaal._plain((tag or {}).get("shabd"))
    moments = row.get("pal")
    if not isinstance(moments, list) or not 1 <= len(moments) <= MAX_PAL:
        return out + [f"pal: 1 to {MAX_PAL} moments, each on a word of the line"]
    heard = []
    for i, one in enumerate(moments, 1):
        if not isinstance(one, dict):
            out.append(f"pal {i}: not an object")
            continue
        word = sawaal._plain(one.get("shabd"))
        at = plain.find(word) if word else -1
        if at < 0:
            out.append(f"pal {i}: shabd {one.get('shabd')!r} is not in the line")
        else:
            again = plain.find(word, max(last, 0))      # the same word said twice: the later one counts
            if again < 0:
                out.append(f"pal {i}: {one.get('shabd')!r} is said before the moment above it; keep the order spoken")
            last = max(last, again)
            heard.append(word)
        if one.get("cheez") not in kosh:
            out.append(f"pal {i}: {one.get('cheez')!r} is not in the vastu-kosh")
        if one.get("kriya") not in kriya:
            out.append(f"pal {i}: kriya {one.get('kriya')!r} is not in the list")
        out += _short(f"pal {i}", "dikhe", one.get("dikhe"), PAL_WORDS)
    if main and main in plain and heard and not any(main in w or w in main for w in heard):
        out.append(f"pal: the line's own kriya is on {tag.get('shabd')!r}, and no moment is on that word")
    entries = row.get("maan") or []
    if not isinstance(entries, list) or any(not isinstance(e, dict) for e in entries):
        return out + ["maan is a list of {kya, puch or hisaab, likho, screen}"]
    for entry in entries:
        out += maan_problems(entry, model)
    return out


def gum_shart(shart: str, lines: dict) -> list:
    """[(n, condition)] a line of the point states ("sirf X par sach hai") and the shart does not hold: no word of X is there."""
    out = []
    for n, text in lines.items():
        for found in HADD.findall(str(text)):
            words = [w for w in re.findall(r"\w+", found.lower()) if len(w) > 3]
            if words and not any(w in str(shart).lower() for w in words):
                out.append((n, found.strip()))
    return out


GANIT = re.compile(r"\b(?:chord|tangent|graph|derivative)s?\b", re.I)     # words of mathematics alone: a hill has a slope, a road a curve


def _ganit(game: dict) -> list:
    """A game is played first in the example the learner knows, then seen once with the eye of mathematics (NIYAM TG-12)."""
    second, first = game.get("ganit"), str(game.get("lakshya") or "")
    if not isinstance(second, dict):
        return ['khel: ganit: the same idea once more on its graph, formula or drawing, {lakshya, badle, sahi}, or {"nahi": why it has none}']
    if str(second.get("nahi") or "").strip():
        return _short("khel: ganit", "nahi", second["nahi"], BAAT_WORDS)
    out = _short("khel: ganit", "lakshya", second.get("lakshya"), AIM_WORDS)
    for field in ("badle", "sahi"):
        out += _short("khel: ganit", field, second.get(field), BAAT_WORDS)
    seen = GANIT.search(first)
    if seen:
        out.append(f"khel: lakshya says {seen.group()!r}: the first aim is in the example the learner knows (the car, the dam, the shop); "
                   "its graph or formula is the second step, ganit")
    if first and sawaal._plain(first) == sawaal._plain(second.get("lakshya")):
        out.append("khel: ganit has the same lakshya as the first step: say what he does on the graph or formula")
    return out


def baat_problems(baat: dict, lines: dict, chaal: set, khaana: set, hidden: list) -> list:
    """What is wrong with one teaching point's thinking: ``lines`` is {n: text} of the point, ``hidden`` the numbers its
    lines hold back, [((value, unit), as written)]."""
    out = [f"{field}: {w['word']!r}: say {w['say']} (a learner reads this; NIYAM S-21)" for field in ("kyun", "galat", "khel", "notes")
           for t in _texts(baat.get(field)) for w in shabd.words(t)]
    held = [str(x.get(k) or "") for field, k in (("kyun", "baat"), ("galat", "sach"), ("notes", "kya")) for x in baat.get(field) or [] if isinstance(x, dict)]      # what the notes hold to be true (a wrong thought is meant to be wrong)
    out += [f"{f['says'][:80]!r}: {f['why']}" for f in paimana.check("\n".join(held))]
    if not isinstance(baat.get("shart"), str) or len(baat["shart"].split()) > BAAT_WORDS:
        out.append(f'shart is one sentence of at most {BAAT_WORDS} words ("" for a point that is only a story, a recall or a link)')
    elif not baat["shart"].strip() and (baat.get("kyun") or (isinstance(baat.get("khel"), dict) and baat["khel"].get("chaal"))):
        out.append("shart is empty: say when this is true, what it is measured from, and which way is plus")
    elif baat["shart"].strip():
        out += [f"shart: line {n} says it holds only with {what!r}, and the shart does not say so" for n, what in gum_shart(baat["shart"], lines)]
    for one in baat.get("kyun") or []:
        if not isinstance(one, dict) or one.get("n") not in lines:
            out.append("kyun: each is {n, baat}, n a line of this point")
        else:
            out += _short(f"kyun (line {one['n']})", "baat", one.get("baat"), BAAT_WORDS)
    for one in baat.get("galat") or []:
        if not isinstance(one, dict) or one.get("n") not in lines:
            out.append("galat: each is {n, soch, sach}, n a line of this point")
            continue
        out += _short(f"galat (line {one['n']})", "soch", one.get("soch"), BAAT_WORDS)
        out += _short(f"galat (line {one['n']})", "sach (what shows it is wrong)", one.get("sach"), BAAT_WORDS)
    game = baat.get("khel")
    if not isinstance(game, dict):
        out.append("khel: an object, or {\"nahi\": why this point is no game}")
    elif str(game.get("nahi") or "").strip():
        out += _short("khel", "nahi", game["nahi"], BAAT_WORDS)
    else:
        if game.get("chaal") not in chaal:
            out.append(f"khel: chaal {game.get('chaal')!r} is not in the list")
        out += _short("khel", "lakshya (the aim, one plain sentence)", game.get("lakshya"), AIM_WORDS)
        if len(re.findall(r"[.?!।](?:\s|$)", str(game.get("lakshya") or ""))) > 1:
            out.append("khel: lakshya is one sentence")
        for field, what in (("badle", "what the learner changes with his hand"), ("sahi", "what the world does when he is right"),
                            ("phir", "the same idea asked again with one thing changed")):
            out += _short("khel", f"{field} ({what})", game.get(field), BAAT_WORDS)
        out += _ganit(game)
        slips = [g for g in game.get("galtiyan") or [] if isinstance(g, dict)] if isinstance(game.get("galtiyan"), list) else []
        if len(slips) < 2:
            out.append("khel: galtiyan: at least two wrong tries a learner really makes, each {kare, dikhe, wajah}")
        for i, slip in enumerate(slips, 1):
            for field, what in (("kare", "what he does"), ("dikhe", "what the world then does, not a message"), ("wajah", "why it was wrong")):
                out += _short(f"khel: galti {i}", f"{field} ({what})", slip.get(field), BAAT_WORDS)
        if len({sawaal._plain(g.get("wajah")) for g in slips}) < len(slips):
            out.append("khel: each galti has its own wajah")
        told = [q for t in (game.get("lakshya"), game.get("badle")) for q in numbers(t)]
        given = [w for q, w in hidden if any(_same(q, t) for t in told)]
        if given:
            out.append(f"khel: it tells the learner {', '.join(given)} before he has found it")
    boxes = baat.get("notes")
    if not isinstance(boxes, list) or not boxes:
        out.append("notes: at least one box {khaana, kya}")
        boxes = []
    for one in boxes:
        if not isinstance(one, dict) or one.get("khaana") not in khaana:
            out.append(f"notes: khaana {(one or {}).get('khaana') if isinstance(one, dict) else one!r} is not in the list")
            continue
        out += _short(f"notes ({one['khaana']})", "kya", one.get("kya"), BAAT_WORDS)
        same = dohraya(one.get("kya"), list(lines.values()))
        if same:
            out.append(f"notes ({one['khaana']}): \"{same}\" is the script's own line; notes say it their own way")
    return out


def malik(soch: dict, moment: dict) -> str:
    """Whose this moment's thing is, a thing of the heading's motion model, or "" when it is nobody's motion."""
    own = moment.get("kiska")
    return str(own if own is not None else (soch.get("kiska") or {}).get(moment.get("cheez")) or "")


def malik_problems(soch: dict, model: dict | None) -> list:
    """What is not said, or said wrong, of whose each thing is; and a line that asks about one thing while everything it shows
    is another's. Only where the heading has a motion model: elsewhere there is nobody to name."""
    from .saancha import gati
    movers = list((model or {}).get("gati") or {})
    if not movers:
        return []
    said, rows = soch.get("kiska"), [r for r in soch.get("lines") or [] if isinstance(r, dict)]
    who = f"a thing of the motion model ({', '.join(movers)}), or \"\" for one that is nobody's motion"
    moments = {id(r): [p for p in r.get("pal") or [] if isinstance(p, dict)] for r in rows}
    used = list(dict.fromkeys(str(p.get("cheez")) for r in rows for p in moments[id(r)] if p.get("cheez")))
    if not isinstance(said, dict):
        return [f"kiska: an object that says whose each thing is, {who}: {', '.join(used)}"]
    cheezein = (model or {}).get("cheezein") or {}
    if all((cheezein.get(m) or {}).get("srot") for m in movers):      # no motion here, only curves given by their points: a curve says which it is, nothing else need
        used = [c for c in used if any(x.get("naam") == c and x.get("card") == "naap.vakra" for xs in (soch.get("saamaan") or {}).values() if isinstance(xs, list) for x in xs if isinstance(x, dict))]
    out, left = [], [c for c in used if not isinstance(said.get(c), str)]
    if left:
        out.append(f"kiska: whose are {', '.join(left)}? each is {who}")
    out += [f"kiska: {c}: {w!r} is not {who}" for c, w in said.items() if w and w not in movers]
    for r in rows:
        out += [f"line {r.get('n')}: kiska {p['kiska']!r} is not {who}" for p in moments[id(r)] if p.get("kiska") and p["kiska"] not in movers]
        there = {malik(soch, p) for p in moments[id(r)]} - {""}
        for entry in [e for e in r.get("maan") or [] if isinstance(e, dict) and isinstance(e.get("puch"), dict)]:
            asked = {c for v in entry["puch"].values() for c in (v if isinstance(v, list) else [v]) if c in movers}
            if asked and not asked & there:
                out.append(f"line {r.get('n')}: maan {entry.get('kya')} asks about {', '.join(sorted(asked))}, and what the line shows is "
                           + (f"{', '.join(sorted(there))}'s" if there else "nobody's") + ": say in kiska whose it is, or ask about the thing that is shown")
    return list(dict.fromkeys(out))


def khokhla(rows: list, texts: list) -> list:
    """A form that is filled but not thought out (another AI's filling of 2.2, 27 December 2026: one sentence stood on 200 of
    201 lines, and every check of its own passed it): one picture on many lines, one unsaid thing on two lines, or the
    screen changing on line after line only at the first word."""
    out, seen, unsaid, first = [], {}, {}, []
    for row in rows:
        n, moments = row.get("n"), [p for p in row.get("pal") or [] if isinstance(p, dict)]
        for text in {sawaal._plain(p.get("dikhe")) for p in moments} - {""}:
            seen.setdefault(text, []).append(n)
        for text in {sawaal._plain(a) for a in row.get("ankahi") or [] if isinstance(a, str)} - {""}:
            unsaid.setdefault(text, []).append(n)
        if n in range(1, len(texts) + 1) and moments:
            words = sawaal._plain(texts[n - 1]).split()
            if len(words) >= 6 and all((sawaal._plain(p.get("shabd")).split() or [""])[0] == words[0] for p in moments):
                first.append(n)
    for text, ns in seen.items():
        if len(ns) >= SAME_PICTURE:
            out.append(f'lines {ns}: the same picture, "{text[:60]}", on every one of them; say what each line itself changes')
    for text, ns in unsaid.items():
        if len(ns) > 1:
            out.append(f'lines {ns}: the same ankahi, "{text[:60]}"; it belongs to one line')
    if len(rows) >= 6 and len(first) * 3 > len(rows):
        out.append(f"lines {first}: everything happens on the first word; put each moment on the word that says it")
    return out


def check(soch: dict, tags: dict, texts: list, points: list, model: dict | None = None, lists: dict | None = None) -> list:
    """Every way a film's soch is incomplete or wrong. ``texts`` are its teacher lines in order, ``points`` the script's
    teaching point of each line ("2.2-k10"), ``model`` the heading's motion model when it has one."""
    lists = lists or sawaal.load()
    from .saancha import gati
    model, aur = gati.jodo(model, soch.get("gati_aur"))          # and the motions this film adds, of a shape the model has not
    kriya, chaal, khaana = (set(sawaal.names(lists, k)) for k in ("kriya", "chaal", "khaana"))
    amount = {k["naam"] for k in lists.get("kriya") or [] if isinstance(k, dict) and k.get("kitna")}
    kosh = {str(v.get("naam")) for v in tags.get("vastu_kosh") or []}
    rows = {r.get("n"): r for r in tags.get("lines") or []}
    out = [*([] if soch.get("schema") == SCHEMA else [f"schema: {SCHEMA}"]), *aur]
    given = [r for r in soch.get("lines") or [] if isinstance(r, dict)]
    ns = [r.get("n") for r in given]
    gone = [n for n in range(1, len(texts) + 1) if n not in ns]
    odd = sorted({str(n) for n in ns if n not in range(1, len(texts) + 1) or ns.count(n) > 1})
    out += [f"lines missing: {gone}"] if gone else []
    out += [f"lines that are not teacher lines, or twice: {', '.join(odd)}"] if odd else []
    known = jaane_hue(tags, texts, soch, model)
    closed, opened, names = {}, [], {}
    for row in sorted((r for r in given if r.get("n") in range(1, len(texts) + 1)), key=lambda r: r["n"]):
        n = row["n"]
        own = line_problems(row, rows.get(n) or {}, texts[n - 1], kosh, kriya, model)
        unseen = bola_nahi_dikha(row, rows.get(n) or {}, texts[n - 1])
        if unseen:
            own.append(f"the voice says {', '.join(dict.fromkeys(unseen))} and nothing shows it: put it in the picture of the word that says it "
                       "(dikhe, se, tak) or in maan (dikhaya = bola)")
        seen = [str(p.get("dikhe") or "") for p in row.get("pal") or [] if isinstance(p, dict)] + [str((rows.get(n) or {}).get("dekhna") or "")]
        for text in [*_texts(row.get("ankahi")), *seen]:
            lost = anjaan(text, known)
            if lost:
                own.append(f"{', '.join(lost)} is worked out nowhere: put it in maan with its working")
        for i, one in enumerate(row.get("pal") or [], 1):
            if isinstance(one, dict):
                own += [f"pal {i}: {p}" for p in kitna_problems(one, amount, known)]
                known += [v for k in ("tak", "se") for v, _ in numbers(f"{one.get(k) or ''} ")]      # once chosen, it is known
        for q in numbers(texts[n - 1]):               # the voice says it: from here on it is no secret
            opened.append(q)
            for hidden in [c for c in closed if _same(c, q)]:
                closed.pop(hidden)
        entries = [e for e in row.get("maan") or [] if isinstance(e, dict)]
        for entry in entries:                          # one quantity, one value, in the whole film
            key, value = sawaal._plain(entry.get("kya")), str(entry.get("likho") or "").strip()
            if key and names.setdefault(key, (n, value))[1] != value:
                own.append(f"maan {entry.get('kya')}: {value} here, {names[key][1]} on line {names[key][0]}")
            for q in numbers(value + " "):
                if entry.get("screen") is True:           # shown from here on; a number once shown is not hidden again
                    opened.append(q)
                    for hidden in [c for c in closed if _same(c, q)]:
                        closed.pop(hidden)
                elif not any(_same(q, o) for o in opened):
                    closed.setdefault(q, (n, value))
        for q, (since, value) in closed.items():
            if any(_same(q, s) for t in seen for s in numbers(t)):
                own.append(f"{value} is held back since line {since}, and this line's picture shows it")
        out += [f"line {n}: {p}" for p in dict.fromkeys(own)]
    from . import barabar                                # what is written with "=" is true (1 January 2027)
    out += [f"line {r.get('n')}: untrue as it is written: {q}" for r in given for t in _texts([p for p in r.get("pal") or []]) for q in barabar.jhooth(t)]
    out += [f"baat {b.get('point')}: untrue as it is written: {q}" for b in soch.get("baatein") or [] if isinstance(b, dict) for t in _texts([b.get(k) for k in ("kyun", "notes", "khel")]) for q in barabar.jhooth(t)]
    out += khokhla(given, texts) + malik_problems(soch, model)
    whose, said = {}, soch.get("baatein") or []
    for n, point in enumerate(points, 1):
        if point:
            whose.setdefault(point, []).append(n)
    ids = [b.get("point") for b in said if isinstance(b, dict)]
    out += [f"baatein: {p} is missing" for p in whose if p not in ids]
    out += [f"baatein: {p!r} is not a teaching point of this film, or is there twice" for p in dict.fromkeys(ids)
            if p not in whose or ids.count(p) > 1]
    for baat in said:
        if not isinstance(baat, dict) or baat.get("point") not in whose:
            continue
        lines = {n: texts[n - 1] for n in whose[baat["point"]]}
        hidden = [(q, str(e.get("likho"))) for r in given if r.get("n") in lines for e in r.get("maan") or []
                  if isinstance(e, dict) and e.get("screen") is False for q in numbers(f"{e.get('likho') or ''} ")]
        own = baat_problems(baat, lines, chaal, khaana, hidden)
        lost = [x for t in _texts([baat.get(k) for k in ("kyun", "galat", "khel", "notes")]) for x in anjaan(t, known)]
        if lost:
            own.append(f"{', '.join(dict.fromkeys(lost))} is worked out nowhere: put it in a line's maan with its working")
        out += [f"baat {baat['point']}: {p}" for p in dict.fromkeys(own)]
    return out


def ginti(soch: dict) -> dict:
    """What a soch holds, counted: how much of a film is thought out before it is made."""
    rows, said = soch.get("lines") or [], soch.get("baatein") or []
    return {"lines": len(rows), "ankahi": sum(len(r.get("ankahi") or []) for r in rows), "pal": sum(len(r.get("pal") or []) for r in rows),
            "maan": sum(len(r.get("maan") or []) for r in rows), "chhupe": sum(1 for r in rows for e in r.get("maan") or [] if e.get("screen") is False),
            "kise": sum(len(r.get("kise") or {}) for r in rows), "kyun": sum(len(b.get("kyun") or []) for b in said),
            "galat": sum(len(b.get("galat") or []) for b in said), "khel": sum(1 for b in said if (b.get("khel") or {}).get("chaal")),
            "notes": sum(len(b.get("notes") or []) for b in said)}
