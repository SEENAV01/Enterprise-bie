"""The voice text of a line, by code (31 December 2026): "Is energy se P700 ka ek electron excite ho jaata hai." -> "इस एनर्जी से P700 का एक इलेक्ट्रॉन एक्साइट हो जाता है।"

Why. Every film asked its maker to write each of its lines once more in Devanagari, for the voice. That is most of what is left of a film's plan when its world is a game's (7 of the 22 minutes of job bi5-a, 2.6 million tokens),
and it is no thought: BIE's makers have written the same words 1,122 lines long. ``seekho`` lays those lines beside their Roman ones, word by word, by sound; what a word is written as most often, and next to which word it is
written otherwise ("ki" कि or की), is the list ``bolo_kosh.json`` (made by ``tools/bolo_kosh_banao.py``, never by hand).

What the list does not hold is not guessed: ``bolo`` names it, and the writer is asked for those words once, for a whole heading, not for lines. Formulas and short forms stay as they are (CO₂, NADPH, P700): the voice
says them its own way (``studio_voice.spoken``). No subject is known here, no AI is asked."""
from __future__ import annotations

import collections
import difflib
import functools
import json
import re
from pathlib import Path

FILE = Path(__file__).with_name("bolo_kosh.json")
SCHEMA = "bie.bolo-kosh/1"
ROMAN = re.compile(r"[A-Za-zΔµμ][A-Za-z0-9₀-₉⁰¹²³⁴-⁹⁺⁻]*(?:'s\b)?|\d+(?:[.,]\d+)*[⁰¹²³⁴-⁹⁺⁻]*|[^\sA-Za-z\d.,;:?!'\"“”‘’()|–—-]")
NAGARI = re.compile(r"[ऀ-ॣ०-ॿ]+|[A-Za-z]+|\d+(?:[.,]\d+)*|[^\s.,;:?!'\"“”‘’()|–—\-ऀ-ॿA-Za-z\d।]")
SHUDDH = re.compile(r"[ऀ-ॿ\s]+")
KHATAM = re.compile(r"\.(?=\s|[\"'”’)]|$)(?!\.)")      # a full stop, not the point of a number
ANK = "ज़ीरो वन टू थ्री फ़ोर फ़ाइव सिक्स सेवन एट नाइन".split()
DO_ROOP = 20
BAHUT = 3                                          # a neighbour's own way counts from so many times on


def shabd(line: str) -> list:
    return ROMAN.findall(line)


NISHAN = {"=": ("बराबर",), "+": ("प्लस",), "−": ("माइनस",), "×": ("गुणा", "इनटू", "टाइम्स"), "÷": ("भाग", "बटा", "बाय"), "/": ("बाय", "बटा", "पर"), "→": ("टेंड्स टू", "से"), "%": ("परसेंट", "प्रतिशत"), "≈": ("लगभग",), "°": ("डिग्री",)}
BOLTE = {s: NISHAN[s][0] for s in "=+−×÷"}         # the signs the voice text writes out
CHHOTE = str.maketrans({**{c: f" {ANK[i]} " for i, c in enumerate("₀₁₂₃₄₅₆₇₈₉")}, **dict(zip("⁰¹⁴⁵⁶⁷⁸⁹", (f" {ANK[i]} " for i in (0, 1, 4, 5, 6, 7, 8, 9)))), "²": " स्क्वेयर ", "³": " क्यूब ", "⁺": " प्लस ", "⁻": " माइनस ", "Δ": " डेल्टा "})


@functools.lru_cache(maxsize=20000)
def _key(text: str) -> str:
    from .uchharan import key
    return key(text).replace("ai", "e").replace("au", "o")          # hai, है: the one is written with two letters


@functools.lru_cache(maxsize=20000)
def _awaazein(word: str) -> tuple:
    """The sounds a written word may have: a number as it counts or digit by digit, a sign by its names, a letter by its own."""
    if word in NISHAN:
        return tuple(_key(x) for x in NISHAN[word])
    if re.fullmatch(r"\d+(?:[.,]\d+)*", word):
        digits = " ".join(ANK[int(c)] if c.isdigit() else "पॉइंट" for c in word if c != ",")
        from .bolna import hindi_number
        whole, _, part = word.replace(",", "").partition(".")
        return tuple({_key(digits), _key(ank(word)) if word.count(".") < 2 else _key(digits), _key(" ".join([hindi_number(int(whole)), *(["पॉइंट"] if part else []), *[ANK[int(c)] for c in part if c.isdigit()]]))})
    from .studio_voice import LETTERS
    letters = " ".join(LETTERS[c.upper()] if c.isascii() and c.isalpha() else c for c in word).translate(CHHOTE) if len(word) < 9 else word
    return tuple({_key(word.translate(CHHOTE)), *([_key(letters)] if khaas(word) or len(re.sub("[^A-Za-z]", "", word)) < 3 else [])})


@functools.lru_cache(maxsize=400000)
def _paas(a: tuple, b: str) -> float:
    """How alike what is written and what is said sound, 0 to 1."""
    y = _key(b)
    if not y:
        return 0.0
    whole = [""]
    for word in a:
        whole = [x + z for x in whole for z in _awaazein(word)][:8]
    return max((difflib.SequenceMatcher(None, x, y).ratio() for x in whole if x), default=0.3)


def milao(roman: list, nagari: list) -> list:
    """The two lines beside each other: [(Roman words, what is said for them)], the way through both on which all sounds most alike. One word may be said in up to six (a decimal), two in one."""
    n, m = len(roman), len(nagari)
    best = {(0, 0): (0.0, None)}
    for i in range(n + 1):
        for j in range(m + 1):
            if (i, j) not in best:
                continue
            for di, dj in ((1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (1, 6), (2, 1), (1, 0), (0, 1)):
                a, b = i + di, j + dj
                if a > n or b > m:
                    continue
                s = best[i, j][0] + (-0.6 if 0 in (di, dj) else _paas(tuple(roman[i:a]), "".join(nagari[j:b])) * (1.0 if di == 1 else 0.95) - 0.05 * (dj - 1))
                if (a, b) not in best or best[a, b][0] < s:
                    best[a, b] = (s, (i, j))
    out, at = [], (n, m)
    while best[at][1] is not None:
        was = best[at][1]
        out.append((tuple(roman[was[0]:at[0]]), tuple(nagari[was[1]:at[1]])))
        at = was
    return out[::-1]


def khaas(word: str) -> bool:
    """A formula, a short form, a name with a number: what the voice spells by itself (ATP, CO₂, P700, PS)."""
    return sum(c.isupper() for c in word) >= 2 or any(c.isupper() for c in word) and any(not c.isalpha() for c in word.replace("'s", ""))


def _aam(ways: collections.Counter) -> str:
    """The commonest: first the sound most write, then the spelling of it that most write."""
    sound = collections.Counter()
    for said, n in ways.items():
        sound[_key(said)] += n
    top = max(sound, key=lambda k: (sound[k], k))
    return max((s for s in ways if _key(s) == top), key=lambda s: (ways[s], s))


def _padosi(word: str | None) -> str:
    """A neighbour as the list knows it: a number is a number."""
    return "" if word is None else "#" if word[:1].isdigit() else word.lower()


def _paas_ke(before: str, word: str, after: str) -> list:
    """Where a word stands, the narrowest first: before that one, after that one, after one that ends so ("socho ki", "dekho ki")."""
    return [f"{word} {after}" if after else "", f"{before}| {word}" if before else "", f"~{before[-1]}| {word}" if len(before) > 2 and before.isalpha() else ""]


def seekho(pairs: list) -> dict:
    """The list from [(a Roman line, its voice)]: {"shabd": {word: how it is said}, "paas": {where it stands (``_paas_ke``): how it is said there}}, the second only where the neighbour changes it."""
    ways, near, kis = collections.defaultdict(collections.Counter), collections.defaultdict(collections.Counter), collections.defaultdict(set)
    for line, voice in pairs:
        row = [(r[0] if len(r) == 1 else None, " ".join(d)) for r, d in milao(shabd(line), NAGARI.findall(voice)) if r]
        for i, (word, said) in enumerate(row):
            if word is None or not said or not word[0].isalpha() or not SHUDDH.fullmatch(said):
                continue
            low = word.lower()
            ways[low][said] += 1
            for key in _paas_ke(_padosi(row[i - 1][0]) if i else "", low, _padosi(row[i + 1][0]) if i + 1 < len(row) else ""):
                if key:
                    near[key][said] += 1
                    kis[key].add(row[i - 1][0] if i else "")
    said = {w: _aam(c) for w, c in ways.items()}
    said = {w: way for w, way in said.items() if ways[w][way] > 1 or _paas((w,), way.replace(" ", "")) >= 0.5}      # seen once, it must at least sound like it
    beside = {}
    for key, c in near.items():
        word = key.split("| ")[-1] if "| " in key else key.split(" ")[0]
        way = _aam(c)
        if word not in said or way == said[word]:
            continue
        two = ways[word][way] >= max(DO_ROOP, 0.1 * sum(ways[word].values()))      # two words that are written alike and sound alike (कि, की), not one that is spelt in two ways
        if (_key(way) != _key(said[word]) or two) and c[way] >= BAHUT and (key[0] != "~" or len(kis[key]) >= 5) and c[way] > (6 if key[0] == "~" else 2) * (sum(c.values()) - c[way] if two else sum(n for s, n in c.items() if _key(s) != _key(way))):
            beside[key] = way
    return {"schema": SCHEMA, "shabd": dict(sorted(said.items())), "paas": dict(sorted(beside.items()))}


@functools.lru_cache(maxsize=1)
def kosh() -> dict:
    return json.loads(FILE.read_text(encoding="utf-8")) if FILE.exists() else {"shabd": {}, "paas": {}}


def ank(number: str) -> str:
    """0.05 -> ज़ीरो पॉइंट ज़ीरो फ़ाइव; 24 -> चौबीस: whole numbers as one counts, the places after the point digit by digit."""
    from .bolna import hindi_number
    whole, _, part = number.replace(",", "").partition(".")
    if not part:
        return hindi_number(int(whole))
    return " ".join([" ".join(ANK[int(c)] for c in whole) if len(whole) < 2 else hindi_number(int(whole)), "पॉइंट", *[ANK[int(c)] for c in part]])


# -- the signs of a sum, by rule: v₀², ½, 10⁻⁹, m/s, dv/dt (31 December 2026)
YUNAANI = {"Δ": "डेल्टा", "α": "अल्फ़ा", "β": "बीटा", "γ": "गामा", "δ": "डेल्टा", "ε": "एप्सिलॉन", "η": "ईटा", "θ": "थीटा", "λ": "लैम्डा", "μ": "म्यू", "µ": "म्यू", "ν": "न्यू", "π": "पाई", "ρ": "रो", "σ": "सिग्मा", "τ": "टाऊ", "φ": "फ़ाई", "ϕ": "फ़ाई", "ψ": "साई", "ω": "ओमेगा", "Ω": "ओमेगा"}
AUR_NISHAN = {"_": "", "√": "रूट", "∫": "इंटीग्रल", "ā": "ए बार", "²": "स्क्वेयर", "³": "क्यूब", **dict(zip("ₐₑₒₓₕₖₗₘₙₚₛₜ", "ए ई ओ एक्स एच के एल एम एन पी एस टी".split()))}      # (20)², dₛ: what stands alone after a bracket or a letter
TUKDE = {"½": "हाफ़", "¼": "वन फ़ोर्थ", "¾": "थ्री फ़ोर्थ", "⅓": "वन थर्ड", "⅔": "टू थर्ड"}
IKAI = {"m": "मीटर", "km": "किलोमीटर", "cm": "सेंटीमीटर", "mm": "मिलीमीटर", "s": "सेकंड", "h": "घंटा", "hr": "घंटा", "min": "मिनट", "g": "ग्राम", "kg": "किलो", "L": "लीटर", "l": "लीटर", "mol": "मोल", "N": "न्यूटन", "J": "जूल", "nm": "नैनोमीटर", "μm": "माइक्रोमीटर", "ms": "मिलीसेकंड", "μs": "माइक्रोसेकंड",
        "ns": "नैनोसेकंड", "mg": "मिलीग्राम", "μg": "माइक्रोग्राम", "mL": "मिलीलीटर", "ml": "मिलीलीटर", "μL": "माइक्रोलीटर", "μl": "माइक्रोलीटर", "A": "एम्पियर", "mA": "मिलीएम्पियर", "μA": "माइक्रोएम्पियर", "V": "वोल्ट", "mV": "मिलीवोल्ट", "kV": "किलोवोल्ट", "W": "वॉट", "kW": "किलोवॉट",
        "MW": "मेगावॉट", "kWh": "किलोवॉट आवर", "K": "केल्विन", "Hz": "हर्ट्ज़", "kHz": "किलोहर्ट्ज़", "MHz": "मेगाहर्ट्ज़", "Pa": "पास्कल", "kPa": "किलोपास्कल", "atm": "एटमॉस्फ़ियर", "kJ": "किलोजूल", "eV": "इलेक्ट्रॉन वोल्ट", "Ω": "ओम", "kΩ": "किलोओम", "cal": "कैलोरी", "kcal": "किलोकैलोरी"}
KAKSHA = {"class", "section", "kaksha", "group", "vitamin", "type", "part", "figure", "fig", "table", "chapter"}      # "Class 9 A": a letter, and no ampere
UPAR, NEECHE_ = "⁰¹²³⁴⁵⁶⁷⁸⁹", "₀₁₂₃₄₅₆₇₈₉"
SANKET = re.compile(rf"(?:[A-Za-z]|[{''.join(YUNAANI)}])[{NEECHE_}]*[{UPAR}⁺⁻]*")


def _ghaat(up: str) -> str:
    """² -> स्क्वेयर, ³ -> क्यूब, ⁵ -> की पावर पाँच, ⁻⁹ -> की पावर माइनस नौ."""
    from .bolna import hindi_number
    if up in ("²", "³"):
        return {"²": " स्क्वेयर", "³": " क्यूब"}[up]
    digits = "".join(str(UPAR.index(c)) for c in up if c in UPAR)
    return " की पावर " + ("माइनस " if up[:1] == "⁻" else "") + hindi_number(int(digits)) if digits else (" माइनस" if up[:1] == "⁻" else " प्लस" if up else "")


def _ikai(word: str) -> str | None:
    """m, s², km: the unit and its power; None when it is no unit."""
    got = re.fullmatch(rf"([A-Za-zμµΩ]+)([{UPAR}⁻]*)", word)
    naam = IKAI.get(got[1].replace("µ", "μ")) if got else None
    if not naam:
        return None
    return naam + _ghaat(got[2]) if "⁻" not in got[2] else "पर " + naam + ("" if got[2] == "⁻¹" else _ghaat(got[2][1:]))


def _ank_ka(word: str, before: str, after: str, saath: str) -> str | None:
    """½, 10⁻⁹, 5′ and the stroke between two units: what is said by rule before anything else is looked at."""
    if word in TUKDE or word in AUR_NISHAN:
        return f" {TUKDE.get(word) or AUR_NISHAN.get(word, '')} "
    if word == "′" and saath[-1:].isalnum():
        return " प्राइम"
    if (d := re.fullmatch(rf"Δ([A-Z])([{NEECHE_}]*)", word)):          # ΔG, ΔH: no short form that is spelt
        from .studio_voice import LETTERS
        return f" डेल्टा {LETTERS[d[1]]}" + "".join(" " + ANK[NEECHE_.index(c)] for c in d[2])
    power = re.fullmatch(rf"(\d+)([{UPAR}⁻]+)", word)
    if power:
        return ank(power[1]) + _ghaat(power[2])
    return " पर " if word == "/" and _ikai(before) and _ikai(after) else None      # 20 m/s: metre per second


def _sanket(word: str, before: str, after: str, saath: str, pehle: str = "") -> str | None:
    """How a sign of a sum is said, by rule and the same every time; None when it is no such sign. ``saath``: what stands right before it, with no space between. Until 31 December 2026 the writer was asked for each of these in every heading ("v₀", "at²", "½": a
    third of what was asked for Physics 2), "½ × b × h" ended in "ghanta", and "20 m/s" was metres divided by seconds."""
    from .studio_voice import LETTERS
    letter = lambda c: YUNAANI.get(c) or LETTERS.get(c.upper(), c)
    counted = before[-1:].isdigit() and not (word in tuple("AVWK") and saath[-1:].isdigit() and not (word in "VW" and len(before) > 1)) or before[-1:] in tuple(TUKDE) and saath not in tuple(TUKDE) or bool(re.fullmatch(rf"\d+[{UPAR}⁻]+", before)) or before in ("/",) or bool(_ikai(before)) and not (len(before) == 1 and not pehle[-1:].isdigit())
    if _ikai(word) and counted and pehle.lower() not in KAKSHA:
        return _ikai(word)
    if len(word) == 1 and word in "hmsgl" and ((before or " ") in "×+−=÷" and not _ikai(pehle) or after in tuple("=+−×÷") and not counted):      # a quantity of the sum: "½ × b × h", "m = 2"; in "m/s × s" it is a unit still
        return letter(word)
    if word.isascii() and not (len(word) < 4 and word.islower() and (saath[-1:].isdigit() or saath in tuple(TUKDE) or word[0] == "d" and len(word) == 2 and "/" in (before, after) or len(word) == 2 and not set(word) & set("aeiou"))):
        return None
    if word == "e⁻":
        return word
    if khaas(word) or not SANKET.fullmatch(word) and "".join(SANKET.findall(word)) != word or max(map(len, re.findall(r"[A-Za-z]+", word)), default=0) > 3:
        return None                                                  # a formula has the voice's own way (CO₂, P₁; e⁻ is said "electron")
    out = []
    for m in SANKET.finditer(word):
        base, low_, up = re.match(rf"(.)([{NEECHE_}]*)(.*)", m.group(0)).groups()
        out.append(letter(base) + "".join(" " + ANK[NEECHE_.index(c)] for c in low_) + _ghaat(up))
    return (" " if saath[-1:].isalnum() or saath[-1:] in tuple(TUKDE) else "") + " ".join(out)


def _ek(word: str, before: str, after: str, naye: dict, said: dict, juda: bool = False, saath: str = "", pehle: str = "") -> str | None:
    """How one word is said, None when nobody knows. ``before`` and ``after`` as they are written; ``juda``: a hyphen holds it to a word (fructose-6-phosphate: "six", as every teacher says it)."""
    low = word.lower()
    if low in naye:
        return naye[low]
    sign = _ank_ka(word, before, after, saath)
    if sign is not None:
        return sign
    if word == "/":                                                  # "Δx/Δt" is divided, "haan/nahi" is the one or the other
        return " बटा " if any(khaas(w) or w[:1].isdigit() or len(w) < 3 or w[:1] in "Δ(" for w in (before, after) if w) else " या "
    if word in BOLTE:
        return f" {BOLTE[word]} "
    if word[0].isdigit():
        if juda and word.isdigit():
            return " ".join(ANK[int(c)] for c in word)
        return ank(word) if re.fullmatch(r"\d+(?:\.\d+)?|\d{1,3}(?:,\d{2,3})+", word) else word
    if khaas(word) and len(word) < 14 and not (low in said["shabd"] and re.search("[a-z]", word)) or not word[0].isalpha() or word in ("I", "II") and khaas(before or ""):
        return word                                                  # the voice has its own way with these
    for key in _paas_ke(_padosi(before or None), low, _padosi(after or None)):
        if key and key in said["paas"]:
            return said["paas"][key]
    sign = _sanket(word, before, after, saath, pehle)
    if sign is not None and (len(word) == 1 or low not in said["shabd"]):
        return sign
    if low in said["shabd"]:
        return said["shabd"][low]
    from .bolna import words
    known = words()
    from .studio_voice import LETTERS
    return known["hindi"].get(low) or known["english"].get(low) or (LETTERS.get(word.upper()) if len(word) == 1 and word != "I" else None)      # y, g, u: a quantity by its letter


# -- one mark, two ways to say it: what stands beside it decides, and where nothing does, it is asked (NIYAM TG-166; 31 December 2026)
_N = r"\d+(?:\.\d+)?"
GINTI_NAHI = {*"mein me se tak ka ke ki ko par wala wale wali aur ya tha thi the hai hain hua hui hue ho hi bhi ne jaise yaani ad bc ce bce and to in of was is for tab jab jo".split()}      # after a year; after a count stands what is counted
SAAL_KE = {"san", "saal", "year", "in", "since", "sal"}
FALAN = {"log": "लॉग", "ln": "एल एन", "sin": "साइन", "cos": "कॉस", "tan": "टैन", "cot": "कॉट", "sec": "सेक", "cosec": "कोसेक"}
TULNA = {">": "ग्रेटर दैन", "<": "लेस दैन", "≥": "ग्रेटर दैन ऑर ईक्वल टू", "≤": "लेस दैन ऑर ईक्वल टू", "≠": "नॉट ईक्वल टू", "≈": "लगभग", "~": "लगभग"}


def _sankhya(n: str) -> str:
    return ank(n)


def _ghadi(h: int, m: int) -> str:
    """3:15 -> सवा तीन, 3:30 -> साढ़े तीन, 3:10 -> तीन बजकर दस मिनट."""
    from .bolna import hindi_number
    agla = hindi_number(h % 12 + 1 if h < 13 else h + 1)
    return {0: hindi_number(h) + " बजे", 15: f"सवा {hindi_number(h)} बजे", 30: {1: "डेढ़ बजे", 2: "ढाई बजे"}.get(h, f"साढ़े {hindi_number(h)} बजे"), 45: f"पौने {agla} बजे"}.get(m, f"{hindi_number(h)} बजकर {hindi_number(m)} मिनट")


def _pauna(n: int, part: str) -> str:
    """2½ -> ढाई, 5¼ -> सवा पाँच, 3¾ -> पौने चार."""
    from .bolna import hindi_number
    if part == "½":
        return {1: "डेढ़", 2: "ढाई"}.get(n, f"साढ़े {hindi_number(n)}")
    return ("सवा" if n == 1 else f"सवा {hindi_number(n)}") if part == "¼" else f"पौने {hindi_number(n + 1)}"


def do_matlab(line: str) -> list:
    """The places of a line where one mark can be said in two ways: [(from, to, how it is said; None: what stands beside it does not say, so it is asked)]. "0–5 s" is a range, "8–3 = 5" a sum, "v–t graph" two axes; "1989 mein" a year, "1989 log" so many people;
    "log x" is no people; "3:15 baje" the clock, "3:1" a ratio. Until 31 December 2026 the voice said the second of each as the first, and nobody was told: 15 of 60 such lines (Kaam 39)."""
    out = []
    def lagao(a: int, b: int, way: str | None) -> None:
        if not any(x < b and a < y for x, y, _ in out):
            out.append((a, b, way))
    baad = lambda m: line[m.end():].lstrip()
    pehle = lambda m: line[:m.start()].rstrip()
    akela = lambda m: not re.search(r"\w", line[:m.start()] + line[m.end():])
    for m in re.finditer(r"(?i)(?<![\d:.])(\d{1,2}):([0-5]\d)\s*baje\b", line):
        way = _ghadi(int(m[1]), int(m[2]))
        lagao(m.start(), m.end(), way + (" पर" if way.endswith("मिनट") and not re.match(r"(?:par|se|tak|ke|ka|ki|ko|hue?|hain?)\b", baad(m)) else ""))
    for m in re.finditer(rf"(?<![\d:.]){_N}(?:\s?:\s?{_N})+(?![\d:])", line):
        hisse = re.split(r"\s?:\s?", m[0])
        ghadi = len(hisse) == 2 and re.fullmatch(r"[0-5]\d", hisse[1]) and int(float(hisse[0])) < 25
        lagao(m.start(), m.end(), None if ghadi and not re.search(r"(?i)\bratio|\banupaa?t|\bproportion", line) or akela(m) else " अनुपात ".join(map(_sankhya, hisse)))
    for m in re.finditer(r"(?<![\d./])\d{1,2}/\d{1,2}/\d{2,4}(?![\d/])", line):
        lagao(m.start(), m.end(), None)
    for m in re.finditer(r"(?<![\d.])\d+(?:\.\d+){2,}(?![\d])", line):
        lagao(m.start(), m.end(), " पॉइंट ".join(map(_sankhya, m[0].split("."))))
    for m in re.finditer(rf"(?<![\w.–-])({_N})(\s?–\s?|-(?={_N}\s*=)|\s-\s)({_N})(?![\d.]*[–-]\d)(?![{UPAR}⁻\w])", line):
        a, b = m[1], m[3]
        if baad(m)[:1] == "=" or pehle(m)[-1:] in tuple("=+×÷") or m[2] == " - ":
            lagao(m.start(), m.end(), f"{_sankhya(a)} माइनस {_sankhya(b)}")
        elif akela(m):
            lagao(m.start(), m.end(), None)
        else:                                                        # 2024–25, one session; "3–2 se", a score
            lagao(m.start(), m.end(), f"{_sankhya(a)}{'-' if baad(m).split(' ')[0] == 'se' or len(a) == 4 and len(b) == 2 and int(b) == (int(a) + 1) % 100 else ' से '}{_sankhya(b)}")
    from .studio_voice import LETTERS
    letter = lambda c: LETTERS[c.upper()]
    for m in re.finditer(r"(?<![\w–-])([A-Za-z])(\s?[–-]\s?)([A-Za-z])(?![\w–-])", line):
        if baad(m)[:1] == "=" or pehle(m)[-1:] == "=" or m[2] == " – ":
            lagao(m.start(), m.end(), f"{letter(m[1])} माइनस {letter(m[3])}")
    for m in re.finditer(r"(?<=\d)\s+([xX])\s+(?=\d)", line):
        lagao(m.start(1), m.end(1), " गुणा ")
    for m in re.finditer(r"(?<![\d.])(\d+)\s?([½¼¾])", line):
        lagao(m.start(), m.end(), _pauna(int(m[1]), m[2]))
    for m in re.finditer(r"([½¼¾])\s*(?=([A-Za-z]+)(?!\w))", line):
        if m[0] != m[1] and (m[2] in IKAI or len(m[2]) > 2):                # "½ kg", "½ hissa"; "½gt²" is a sum
            lagao(m.start(), m.start() + 1, {"½": "आधा", "¼": "एक चौथाई", "¾": "पौन"}[m[1]] + " ")
    for m in re.finditer(r"°\s?([CF])(?![A-Za-z])|[°º]", line):
        lagao(m.start(), m.end(), " डिग्री" + {"C": " सेल्सियस", "F": " फ़ारेनहाइट"}.get(m[1] or "", "") + " ")
    if "°" in line:
        for m in re.finditer(r"(?<=\d)\s?([′″])", line):
            lagao(m.start(), m.end(), {"′": " मिनट", "″": " सेकंड"}[m[1]])
    for m in re.finditer(r"(?<=[A-Za-z)])″", line):
        lagao(m.start(), m.end(), " डबल प्राइम")
    for m in re.finditer(r"[><≥≤≠]|[≈~](?=\s*\d)", line):
        if not (m[0] in "<>" and line[m.start() - 1:m.start()] in tuple("-=")):
            lagao(m.start(), m.end(), f" {TULNA[m[0]]} ")
    for m in re.finditer(r"(?<=[\w)])\^\{?([−-]?\d+)\}?", line):
        lagao(m.start(), m.end(), _ghaat("".join("⁻" if c in "−-" else UPAR[int(c)] for c in m[1])))
    hisaab = bool(re.search(r"[=+−×÷/√²³θφ]", line))
    for m in re.finditer(r"(?<![\w-])(log|ln|sin|cos|tan|cot|sec|cosec)([₀-₉]*)(?![A-Za-z])(?=\s*\(|\s*[θαβφω]|\s*\d|\s+[A-HJ-Zxyznkab](?![A-Za-z]))", line):
        ginti = re.search(r"(?:\d|\b(?:kuch|kitne|sab|bahut|yeh|woh|jo|hum|saare))$", pehle(m))
        letter_ = re.match(r"\s+[A-Za-z]", line[m.end():])
        if m[2] or not ginti and (hisaab or not re.match(r"\s*\d", line[m.end():]) and (not letter_ or akela(m) or m[1] != "tan")):
            lagao(m.start(), m.end(), FALAN[m[1]] + "".join(" " + ANK[NEECHE_.index(c)] for c in m[2]))
    for m in re.finditer(r"(?<![\w-])lim(?=\s*[A-Za-zΔθ]*\s*(?:→|\())", line):
        lagao(m.start(), m.end(), "लिमिट")
    for m in re.finditer(r"(?<![\d.,/:–-])(1[1-9]\d\d)(?![\d/:–-]|[.,]\d)", line):
        agla = re.match(r"\s+([A-Za-zμΩ]+)", line[m.end():])
        if agla and int(m[1]) % 100 and (agla[1] in IKAI and len(agla[1]) > 0 or agla[1].islower() and agla[1] not in GINTI_NAHI) and re.sub(r".*\W", "", pehle(m)).lower() not in SAAL_KE:
            from .bolna import hindi_number
            lagao(m.start(), m.end(), f"एक हज़ार {hindi_number(int(m[1]) - 1000)}")
    return sorted(out)


def _jod_ke_akshar(line: str) -> set:
    """Where two or three small letters stand that are a product and no word: "at" in "v = u + at", "ma" in "F = ma". Only in a sum that has quantities of one letter; else "ek + ek = do" would be spelt."""
    if not re.search(r"(?<!\w)[A-Za-z](?![A-Za-z])[₀-₉²³]*\s*[=+−]|[=+−]\s*[A-Za-z](?!\w)", line):
        return set()
    return {m.start(1) for rx in (r"(?<=[=+−×÷/])\s*([a-z]{2,3})(?!\w)", r"(?<!\w)([a-z]{2,3})(?=\s*[=+−×÷/])") for m in re.finditer(rx, line) if m[1] not in GINE_ and m[1] not in IKAI and not re.match(r"d[a-z]", m[1])}


GINE_ = {*"ek do teen chaar chhe chha saat aath nau das kul sab yeh woh hai kam aur baki bas ka ke ki ko se par mein".split()}


@functools.lru_cache(maxsize=5000)
def _chup(word: str) -> bool:
    from .studio_voice import unsaid
    return bool(unsaid(word))


def bolo(line: str, naye: dict | None = None, said: dict | None = None) -> tuple:
    """(the line for the voice, [the words nobody knows]). ``naye``: {word: how it is said} for this chapter, first of all."""
    said, naye = said or kosh(), {k.lower(): v for k, v in (naye or {}).items()}
    tay = {(a, b): way for a, b, way in do_matlab(line)}
    at = sorted([(m.start(), m.end(), m.group(0)) for m in ROMAN.finditer(line) if not any(a < m.end() and m.start() < b for a, b in tay)] + [(a, b, line[a:b]) for a, b in tay])
    out, last, miss, akshar = [], 0, [], _jod_ke_akshar(line)
    for i, (a, b, word) in enumerate(at):
        if (a, b) in tay:
            way = naye.get(word.lower()) or tay[a, b]
        elif a in akshar and word.lower() not in naye:
            from .studio_voice import LETTERS
            way = " ".join(LETTERS[c.upper()] for c in word)
        else:
            way = _ek(word, at[i - 1][2] if i else "", at[i + 1][2] if i + 1 < len(at) else "", naye, said, "-" in (line[a - 1:a], line[b:b + 1]), line[a - 1:a] if a else "", at[i - 2][2] if i > 1 else "")
        if way is None or way == word and _chup(word):               # neither the list nor the voice's own rules can say it (C¹⁴, 10⁻⁹)
            miss.append(word)
        if i and a == last and (way or word)[:1].isalpha() and SHUDDH.match(out[-1][-1:] or "-"):      # 2tΔt: three words; 2H⁺: two
            out.append(" ")
        out += [line[last:a], way if way is not None else word]
        last = b
    text = "".join([*out, line[last:]])
    text = re.sub(r"(?<=[ऀ-ॣA-Za-z0-9₀-₉])–(?=[ऀ-ॣA-Za-z0-9])", "-", text)                 # the stroke that holds two words together is no pause: "v–t graph", "grana–stroma"
    text = re.sub(r"\( +", "(", re.sub(r" +(?=[,.;:?!)])", "", re.sub(r"  +", " ", text))).strip()
    return KHATAM.sub("।", re.sub(r"(?<=[ऀ-ॿ])['’](?=\s|$)", "", text)), miss      # Krebs' cycle


def anjaan(lines: list, naye: dict | None = None) -> dict:
    """{a word nobody knows: the first line it stands in}: what the writer is asked, once for all these lines."""
    out: dict = {}
    for line in lines:
        for word in bolo(line, naye)[1]:
            out.setdefault(word.lower(), line)
    return out


# -- what is asked of the writer, once for a heading
POOCHHO = """You are BIE's writer. {kitne} for the voice and the subtitles of the films of heading {title}. Everything you need stands here: open no other file.
{words}{english}
Write {work}/shabd.json: {{{form}}}. Then reply DONE."""
POOCHHO_SHABD = """
WORDS. The voice says every line from its Devanagari text, and BIE's list of how words are written there does not hold these. For each: how an Indian teacher says it in a Hinglish class, in Devanagari letters only (a Hindi word in its
right spelling; an English or science word as it sounds: "valve": "वाल्व"; what is spelt out, letter by letter: "pH": "पी एच"). Each with a line it stands in:
{rows}
"""
POOCHHO_ENGLISH = """
ENGLISH. The subtitle under each line: one plain English sentence that says what the line says, no more and no less, science words as they are.
{rows}
"""
PHIR = """BIE's code read {work}/shabd.json and found this; correct the file, change nothing else, then reply DONE:
{problems}"""


def poochho(lines: list, title: str, work, english: dict | None = None, naye: dict | None = None) -> tuple:
    """(the message, the words asked for, {number: the line whose English is asked for}); ("", {}, {}) when nothing is missing."""
    lines = list(dict.fromkeys(x for x in lines if x))
    words = anjaan(lines, naye)
    rows = {str(n): x for n, x in enumerate(lines, 1) if not (english or {}).get(x)}
    if not words and not rows:
        return "", {}, {}
    form = ", ".join([*(['"bolo": {"<word, as written here>": "<Devanagari>"}'] if words else []), *(['"english": {"<the line\'s number>": "<its English>"}'] if rows else [])])
    return POOCHHO.format(kitne="Two short lists" if words and rows else "One short list", title=title, work=work, form=form,
                          words=POOCHHO_SHABD.format(rows="\n".join(f"- {w}: {x}" for w, x in words.items())) if words else "",
                          english=POOCHHO_ENGLISH.format(rows="\n".join(f"{n}. {x}" for n, x in rows.items())) if rows else ""), words, rows


def parkho(got, words: dict, rows: dict) -> tuple:
    """({"bolo": {word: how}, "english": {line: its English}} of what is right in the answer, [what is wrong in it])."""
    got = got if isinstance(got, dict) else {}
    said, eng = {str(k).lower(): str(v).strip() for k, v in (got.get("bolo") or {}).items()}, {str(k): str(v).strip() for k, v in (got.get("english") or {}).items()}
    bad = [f"bolo: {w!r}: " + ("missing" if not said.get(w) else f"{said[w]!r} is not in Devanagari letters only") for w in words if not SHUDDH.fullmatch(said.get(w) or "x")]
    bad += [f"english: line {n}: " + ("missing" if not eng.get(n) else "still in Hindi letters") for n in rows if not eng.get(n) or re.search(r"[ऀ-ॿ]", eng[n])]
    return {"bolo": {w: said[w] for w in words if SHUDDH.fullmatch(said.get(w) or "x")}, "english": {x: eng[n] for n, x in rows.items() if eng.get(n) and not re.search(r"[ऀ-ॿ]", eng[n])}}, bad
