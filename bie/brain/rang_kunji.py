"""One colour key for a book: the same thing in the same colour in every film of the book (books half A, register R14,
colour conventions; Navin, 27 November 2026, on Claude's 11.6.2 film: its faults were "a black shot, changed colours").

SAB.md 2d (ii) counts 52 predicted R14 faults (colour conventions, sizes, views, a wrong-species picture). The colour
part is the first one code can hold: a book's films draw from many prompts, written by different makers on different
days, and a part that changes colour from one heading to the next breaks what the learner has learned to recognise.
Job b1 (11.6.3d, 10 December 2026) showed it: the chhaya's vastu_kosh said the thylakoid membrane was "gulabi" (the
book figure's pink), while the golden film of 11.6.3a, and every film of 11.6.3 since, drew it deep teal; the maker
caught it by hand (its plan.md, item 3).

The key is the golden film's own look line (``bie/brain/namuna_film/<heading>/film.json``: "Thylakoid membrane deep
teal, stroma ivory, lumen gold; PS II forest green, ..."), read by code into {name: colour}. ``check_prompt`` reads a
picture prompt's stated colours (``picture_colours.stated_colours``, the same reading the drawn-picture check uses) and
reports a named thing whose colour family differs from the key's. ``check_kosh`` does the same for the chhaya's
vastu_kosh, whose colours are Hinglish words ("gulabi", "gehra teal"). Code only; no AI call.
"""
from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path

from . import picture_colours as pc

ROOT = Path(__file__).resolve().parents[2]
NAMUNA = ROOT / "bie" / "brain" / "namuna_film"
# the golden film whose look line is a subject book's colour key (the first golden of each book)
BOOK_KEYS = {"biology-11": "11.6.3a"}

# Hinglish colour words of the chhaya's vastu_kosh, as the English words picture_colours knows
HINGLISH = {"laal": "red", "lal": "red", "gulabi": "pink", "narangi": "orange", "santri": "orange", "peela": "yellow",
            "pila": "yellow", "sunehra": "gold", "sunahra": "gold", "hara": "green", "hari": "green", "neela": "blue",
            "nila": "blue", "aasmani": "sky", "baingani": "violet", "jamuni": "purple", "bhoora": "brown",
            "bhura": "brown", "tamba": "copper", "tambe": "copper", "safed": "white", "kaala": "black", "kala": "black",
            "sleti": "grey", "gehra": "deep", "halka": "pale", "phika": "pale"}


def _segments(look: str) -> list:
    return [s.strip() for s in re.split(r"[;,]", look or "") if s.strip()]


def key_of(look: str) -> dict:
    """{name: colour} from a look line's "name colour" pieces ("Thylakoid membrane deep teal", "CF0 ring amber",
    "six-lobed CF1 head violet"); a piece with no colour word at its end, or only a colourless one, is left out."""
    out = {}
    for seg in _segments(look):
        seg = seg.split(":")[-1].strip()            # "ATP synthase: CF0 ring amber" -> "CF0 ring amber"
        words = seg.split()
        k = len(words)
        while k > 0 and (pc._hues(words[k - 1]) or pc._shade(words[k - 1]) or words[k - 1].lower() in pc.COLOURLESS
                         or "-" in words[k - 1] and all(pc._hues(w) or pc._shade(w) for w in words[k - 1].split("-"))):
            k -= 1
        name, colour = " ".join(words[:k]), " ".join(words[k:])
        if not name or not colour or not pc.bands(hue_of(colour)):
            continue
        out[name] = colour
    return out


def hue_of(colour: str) -> str:
    """A colour phrase as picture_colours reads one: its hue words, at most two, joined ("deep teal" -> "teal",
    "forest green" -> "forest-green", "gold-orange" -> "gold-orange")."""
    hues = []
    for w in str(colour or "").split():
        hues += [h for h in pc._hues(w) if h not in hues]
    return "-".join(hues[:2])


@lru_cache(maxsize=None)
def book_key(book: str = "biology-11") -> dict:
    """The colour key of a subject book: its golden film's look line, read into {name: colour}."""
    golden = BOOK_KEYS.get(book)
    if not golden:
        return {}
    film = json.loads((NAMUNA / golden / "film.json").read_text(encoding="utf-8"))
    return key_of(str(film.get("look") or ""))


def family(colour: str) -> set:
    """The colour families (picture_colours.FAMILIES) a colour's hue bands fall in."""
    out = set()
    for lo, hi in pc.bands(hue_of(colour.replace("-", " ")) if " " in colour or colour not in pc.HUES else colour):
        for fam, fb in pc.FAMILIES.items():
            if any(lo < b_hi and b_lo < hi for b_lo, b_hi in fb):
                out.add(fam)
    return out


# the colour families in hue order, round the wheel: a neighbour is the same colour drawn a little warmer or cooler
RING = ("red", "orange", "yellow", "green", "teal", "blue", "violet", "pink")


def _near(fam: str) -> set:
    i = RING.index(fam)
    return {fam, RING[i - 1], RING[(i + 1) % len(RING)]}


def _differs(said: str, key: str) -> bool:
    """Whether two colours are of families that are not even neighbours on the wheel (pink against teal, yellow against
    violet): green for teal or orange for copper is the same colour seen in another light (the golden film's own
    diorama drew its membrane model "green" beside the look line's "deep teal")."""
    a, b = family(said), family(key)
    return bool(a) and bool(b) and not any(x in _near(y) for x in a for y in b)


def check_prompt(prompt: str, key: dict) -> list:
    """[{name, said, key}] for each thing of the key whose stated colour in the prompt is of another colour family."""
    stated = pc.stated_colours(prompt, "", list(key))
    by_norm = {pc.norm(k): k for k in key}
    out = []
    for n, colour in stated.items():
        name = by_norm.get(n)
        if name and colour and _differs(colour, key[name]):
            out.append({"name": name, "said": colour, "key": key[name]})
    return out


def english(colour: str) -> str:
    """A Hinglish colour phrase in the English words picture_colours knows ("gehra teal" -> "deep teal"); only its first
    phrase counts ("sunehra-narangi, hari lakeer ke saath" is gold-orange: the green line is a mark on it)."""
    first = re.split(r",|;|\bke saath\b|\bwith\b|\baur\b|\band\b", str(colour or ""), maxsplit=1)[0]
    return " ".join(HINGLISH.get(w.lower(), w) for w in re.split(r"[\s-]+", first) if w)


def check_kosh(kosh: dict, key: dict) -> list:
    """[{name, said, key}] for each vastu_kosh entry naming a thing of the key with a colour of another family. An
    entry is {"naam": ..., "rang": ...}; the kosh is a dict of entries or a list of them."""
    entries = kosh.values() if isinstance(kosh, dict) else kosh or []
    by_norm = {pc.norm(k): k for k in key}
    out = []
    for e in entries:
        if not isinstance(e, dict):
            continue
        n = pc.norm(str(e.get("naam") or ""))
        name = by_norm.get(n) or next((k for kn, k in by_norm.items() if kn and (n.endswith(" " + kn) or n == kn)), None)
        colour = english(str(e.get("rang") or ""))
        if name and colour and pc.bands(hue_of(colour)) and _differs(colour, key[name]):
            out.append({"name": name, "said": str(e.get("rang") or ""), "key": key[name]})
    return out


def problems(pictures: dict, kosh: dict | None = None, book: str = "biology-11") -> list:
    """The colour-key problems of a film's pictures file (and its chhaya's vastu_kosh), as one line each."""
    key = book_key(book)
    if not key:
        return []
    out = []
    for p in (pictures or {}).get("pictures") or []:
        for f in check_prompt(str(p.get("prompt") or ""), key):
            out.append(f"picture {p.get('id')}: {f['name']} is \"{f['said']}\", but this book draws it {f['key']} "
                       f"(colour key from the golden film {BOOK_KEYS[book]}, rule R14)")
    for f in check_kosh(kosh or {}, key):
        out.append(f"vastu_kosh: {f['name']} is \"{f['said']}\", but this book draws it {f['key']} (R14)")
    return out


def fix_prompt(prompt: str, key: dict) -> tuple:
    """(prompt, changes): each colour word of another family that stands next to a thing of the key (up to three words
    before its name, or right after it) replaced by the key's colour, so the image model is never asked for two colours
    of one thing. Code only: a prompt with no conflict comes back unchanged."""
    wrong = {f["name"]: f for f in check_prompt(prompt, key)}
    if not wrong:
        return prompt, []
    changes = []
    text = prompt
    for name, f in wrong.items():
        bad = set(hue_of(f["said"]).split("-"))
        words = re.escape(name).replace(r"\ ", r"\s+")
        pat = re.compile(r"(?i)((?:[\w-]+\s+){0,3})(" + words + r")((?:\s+[\w-]+){0,2})")

        def swap(m: re.Match) -> str:
            def fix(chunk: str) -> str:
                out = []
                for w in re.split(r"(\s+)", chunk):
                    core = w.strip().lower()
                    if core and any(h in bad for h in pc._hues(core)):
                        out.append(f["key"])
                        changes.append({"name": name, "was": w.strip(), "now": f["key"]})
                    else:
                        out.append(w)
                return "".join(out)
            return fix(m.group(1)) + m.group(2) + fix(m.group(3))
        text = pat.sub(swap, text)
    return text, changes


def book_of(course: str) -> str:
    """The colour key's book for a course line ("NEET + Class 11 Biology (NCERT) ..." -> "biology-11"), or ""."""
    c = str(course or "").lower()
    if "biology" in c and re.search(r"\b(?:class\s*)?11\b|\bxi\b", c):
        return "biology-11"
    return ""
