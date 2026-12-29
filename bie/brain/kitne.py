"""Kitne: a number a lesson says, against what the same lesson lists, counts on, subtracts or shows. For any subject (30 December 2026).

Why. ``tools/film_mutation.py`` changes a number in the words of a passed film ("Lumen ka pH lagbhag 5" → 6, "do hisson se bana hai" → teen) and BIE's checks
saw 5 of 56. A number no other thing in the lesson depends on can only be checked against the book (that is another check). But a teacher's number is
often held by what stands round it, and that needs no science at all:

- ``soochi``: "do hisson se bana hai: electro ..., aur chemical ...": as many things are listed as were said;
- ``kram``: "teen jagah aisi hain ... pehli jagah ... doosri jagah ... teesri jagah": the counting ends where it said it would;
- ``fark``: "lumen ka pH 5, stroma ka pH 8 ... teen number ka fark": the difference is the difference;
- ``dikhaya``: the voice says "lagbhag 5" while the name on the same line's picture says "pH 6".

Each speaks only when the lesson itself holds both sides; a line it cannot read is left alone. No AI is asked."""
from __future__ import annotations

import re

from .bole_ginti import number

NUM = r"(?P<n>do|teen|ch[a]?ar|chaar|paanch|panch|chhe|saat|aath|nau|das|\d{1,2})"
KRAM = {"pehla": 1, "pehli": 1, "pehle": 1, "doosra": 2, "doosri": 2, "doosre": 2, "dusra": 2, "dusri": 2, "dusre": 2, "teesra": 3, "teesri": 3, "teesre": 3, "tisra": 3,
        "tisri": 3, "chautha": 4, "chauthi": 4, "chauthe": 4, "paanchwa": 5, "paanchvi": 5, "paanchwi": 5, "paanchva": 5, "chhatha": 6, "chhathi": 6, "chhathe": 6}
SOOCHI = re.compile(rf"(?i)(?<![\w.]){NUM}\s+(?P<kya>[^\W\d][\w⁺⁻₀-₉'’-]*)(?P<mid>[^:.;?!,]{{0,40}}?)\s*:\s*(?P<list>(?:[^:;?!.]|\.(?=\d)){{4,220}})(?=[.;?!]|$)")
KAI = {"baar", "guna", "guni", "gune", "number", "ke", "ka", "ki", "se", "mein", "minute", "second", "ghante", "din", "saal", "hi", "aur", "ya", "alag", "mark", "marks", "tarah", "log",
       "hain", "hai", "par", "ko", "ne", "aise", "wale", "wali", "aaye", "metre", "m", "km", "cm", "kg", "aur", "lagatar", "zyada", "kam", "bhi", "toh"}
KRIYA = re.compile(r"(?i)^\w+(?:te|ta|ti|kar|na|ne|nge|enge|aaye|gaye|gayi|hue|bane|lage)$")          # "do lagte hain": a verb, not a thing
GLOSS = re.compile(r"(?i)^(?:yaani|jo|jis\w*|jin\w*|jahan|jabki|jaise|kul|chhote\s+mein|matlab|isliye|toh|par|mein|se|ek|pehl[aie]|doosr[aie]|teesr[aie])\b(?!\s+(?:\w+\s+)?wal[aie])")
BAAKI = re.compile(r"(?i)\b(?:baaki|bache|agle|agli|pichhle|pichhli|in|un|inhi|unhi|yeh|ye|woh|aur|har|kam\s+se\s+kam)\s*$")
FARK = re.compile(r"(?i)(?<![\w.])(?P<n>do|teen|chaar|paanch|chhe|saat|aath|nau|das|\d{1,3}(?:\.\d+)?)\s+(?P<unit>[A-Za-z°%][\w°%]*)\s+k[aei]\s+(?:fark|antar)\b")
ANK = re.compile(r"(?<![\w.,^⁻⁺₀-₉])(-?\d+(?:\.\d+)?)(?![\w.]*\d)(?!\s*[×x^])")


def _n(word: str):
    try:
        return float(word)
    except ValueError:
        got = number(word)
        return None if got is None else float(got)


def _parts(text: str) -> tuple:
    """(the things of a list, how many there may be at most): split at its commas, a gloss ("yaani ...", "jo ... hai") staying with its thing. Every "aur" and "ya" may
    part two things or stand inside one, so the most is counted apart: a line is wrong only when no reading of it agrees with its number."""
    text = re.sub(r"\([^)]*\)", " ", text)
    rows, wide = [], 0
    for x in re.split(r"\s*,(?!\d)(?!\s*\d+-)\s*", text):
        joined = re.match(r"(?i)(?:aur|ya|phir)\s+", x)
        if rows and x.lower().startswith("ya "):                                      # "Photosystem I, ya PS I": another name, or another thing
            wide += 1
            continue
        x = x[joined.end():] if joined else x
        if not x.strip() or (GLOSS.match(x) and rows) or re.search(r"(?i)\bnahi\b", x) and rows or re.fullmatch(r"(?i)(?:ek|doosr[aie]|teesr[aie]|pehl[aie])", x.strip()):
            wide += bool(re.search(r"(?i)\s(?:aur|ya)\s", x)) + bool(x.strip())
            continue
        rows.append(x.strip())
        wide += 1 + len(re.findall(r"(?i)\s(?:aur|ya)\s", x))
    return rows, wide


def soochi(lines: list) -> list:
    """[(line, what is wrong)]: a list that holds more or fewer things than the line said; or its numbers do not add up to it."""
    out = []
    for i, line in enumerate(lines):
        for m in SOOCHI.finditer(line):
            said, (rows, wide) = number(m["n"]), _parts(m["list"])
            if said is None or BAAKI.search(line[:m.start()]) or re.search(r"(?i)\b(?:jaise|vagairah|wagairah|aadi|etc|hamesha|har)\b", m["mid"] + " " + m["list"]):
                continue
            begin = [re.match(r"(?i)(?:sirf\s+|baaki\s+)?(\d+|\w+)\b(?![.,]\d|-)", r) for r in re.split(r"(?i)\s*,\s*(?:aur\s+)?|\s+aur\s+", m["list"])]
            nums = [_n(b[1]) if b else None for b in begin]
            if len(nums) >= 2 and all(x is not None for x in nums):                              # "aath photon: chaar PS II par, aur chaar PS I par"
                if m["kya"].lower() not in KAI and abs(sum(nums) - said) > 1e-9 and len(nums) != said and re.search(rf"(?i)\b{re.escape(m['kya'][:4])}|\b(?:se|ke|ki|par|ko|ne)\b", m["list"]):
                    out.append((i, f"says {m['n']} {m['kya']} in all, and its parts are {' + '.join(f'{x:g}' for x in nums)} = {sum(nums):g}"))
                continue
            if m["n"].isdigit() or m["kya"].lower() in KAI or KRIYA.match(m["kya"]) or any(x is not None for x in nums):
                continue
            if len(rows) >= 2 and not len(rows) <= said <= wide:
                out.append((i, f"says {m['n']} {m['kya']} and lists {len(rows)}{f' or {wide}' if wide > len(rows) else ''}: {' | '.join(rows)[:120]}"))
    return out


def _mool(word: str) -> str:
    w = re.sub(r"[^\w]", "", word.lower())
    return re.sub(r"(?:on|ein|en|iyan|iyon|e|a|i|s)$", "", w) if len(w) > 4 else w


def kram(lines: list) -> list:
    """[(line, what is wrong)]: "teen jagah ..." and then a pehli, a doosri and a chauthi, or no teesri."""
    out = []
    ank = r"\b(?P<k>" + "|".join(KRAM) + r")\b(?:\s+(?P<kya>[A-Za-z][\w'’-]*)|\s*[,:])"          # "teesri jagah", and "teesri, tez roshni" once it is counting
    for i, line in enumerate(lines):
        for m in re.finditer(rf"(?i)(?<![\w.]){NUM}\s+(?P<kya>[A-Za-z][\w'’-]*)", line):
            said, kya = number(m["n"]), _mool(m["kya"])
            if said is None or said > 6 or m["kya"].lower() in KAI or len(kya) < 3 or KRIYA.match(m["kya"]) or BAAKI.search(line[:m.start()]):
                continue
            at = {}
            for j in range(i, len(lines)):
                if j > i and re.search(rf"(?i)(?<![\w.]){NUM}\s+{re.escape(m['kya'])}\b", lines[j]):
                    break                                                           # the lesson counts anew
                for o in re.finditer("(?i)" + ank, lines[j]):
                    if _mool(o["kya"]) == kya if o["kya"] else at:
                        k = KRAM[o["k"].lower()]
                        if (j - i <= 3 if not at else j - max(at.values()) <= 12) and k not in at and k == len(at) + 1:       # counted on from there, one after another
                            at[k] = j
            if 1 in at and 2 in at and max(at) != said:
                out.append((i, f"says {m['n']} {m['kya']}, and the lesson counts them up to {max(at)}"))
    return out


def fark(lines: list) -> list:
    """[(line, what is wrong)]: a difference said, against the two numbers of the same name said in the lines just before."""
    out = []
    for i, line in enumerate(lines):
        for m in FARK.finditer(line):
            said = _n(m["n"])
            for j in range(i, max(-1, i - 4), -1):
                text = lines[j] if j < i else line[:m.start()]
                pair = list(re.finditer(r"(?i)\b(?P<q>[A-Za-z][\w]*)\s+(?:lagbhag|karib|around|about)?\s*(?P<v>-?\d+(?:\.\d+)?)(?![\d.,]*\d)", text))
                rows = [(p["q"].lower(), float(p["v"])) for p in pair]
                same = [(a, b) for k, a in enumerate(rows) for b in rows[k + 1:] if a[0] == b[0]]
                if same:
                    a, b = same[-1]
                    if abs(abs(a[1] - b[1]) - said) > 1e-6 * max(1.0, abs(said)) and said is not None:
                        out.append((i, f"says {m['n']} {m['unit']} of difference, and the lesson's {a[0]} are {a[1]:g} and {b[1]:g}"))
                    break
    return out


def dikhaya(film: dict) -> list:
    """[(shot, sentence, what is wrong)]: a quantity whose number on the picture is not the number in the same line's voice."""
    out = []
    for shot in film.get("shots") or []:
        for n, s in enumerate(shot.get("sentences") or [], 1):
            voice = str(s.get("roman") or "")
            for text in [str(p.get("label") or "") for p in s.get("pins") or []] + [str(w.get("text") or "") for w in s.get("words") or []]:
                for m in re.finditer(r"(?<![\w.])(?P<q>[A-Za-z][A-Za-z]*)\s*(?:=|≈|~|:|lagbhag|about)?\s*(?P<v>\d+(?:\.\d+)?)(?![\w.]*\d)(?!\s*[-–])", text):
                    if len(m["q"]) < 2:
                        continue
                    heard = [float(x["v"]) for x in re.finditer(rf"(?i)(?<!\w){re.escape(m['q'])}\s+(?:lagbhag|karib|ab|bhi)?\s*(?P<v>\d+(?:\.\d+)?)(?![\d.]*\d)", voice)]
                    if heard and float(m["v"]) not in heard:
                        out.append((shot.get("id"), n, f"the voice says {m['q']} {', '.join(f'{x:g}' for x in heard)} and the picture says {text[:40]!r}"))
    return out


def lines(rows: list) -> list:
    """Every fault of a lesson's lines, in order: [(line, what is wrong)]."""
    rows = [str(r or "") for r in rows]
    return sorted(dict.fromkeys(soochi(rows) + kram(rows) + fark(rows)))


def film(form: dict) -> list:
    """The same for a film: "S8 sentence 4: says teen hisson and lists 2"."""
    where, rows = [], []
    for shot in form.get("shots") or []:
        for n, s in enumerate(shot.get("sentences") or [], 1):
            where.append(f"{shot.get('id')} sentence {n}")
            rows.append(str(s.get("roman") or ""))
    return [f"{where[i]}: {why}" for i, why in lines(rows)] + [f"{a} sentence {n}: {why}" for a, n, why in dikhaya(form)]
