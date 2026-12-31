"""Said and shown: a side, a colour or a word to read that the voice and the picture do not agree on (register 4.4, 4.5, 4.6).

- ``disha``: "Pyruvic acid ke neeche acetyl CoA hai" while the picture has it above; "sabse upar glucose". Sides are read
  from the picture's own map, so it holds for any subject's figure; a thing the map does not have is no fault.
- ``rang``: "laal phosphate" where the film's own vastu-kosh has it orange-gold: another colour family, not a shade.
- ``padhna``: more new words come on the screen in a line than a learner can read while it is spoken. Words the voice
  says are read with the ear, so only the unsaid ones count.
- ``raftaar``: the film's pace for its report: seconds a picture stays on average, and the longest one stays.

Code only; no AI is asked.
"""
from __future__ import annotations

import re
import unicodedata

from . import rang_kunji

UP, DOWN = r"upar|oopar", r"neeche|niche"
LEFT, RIGHT = r"baayen|baayein|baayin|baaye", r"daayen|daayein|daayin|daaye|daahin\w*"
SIDE = {"up": (1, -1), "down": (1, 1), "left": (0, -1), "right": (0, 1)}      # (axis, sign): down is a larger y
WORDS = (("up", UP), ("down", DOWN), ("left", LEFT), ("right", RIGHT))
PAIR = re.compile(rf"(?i)(?P<a>[^.,;:!?]{{2,60}}?)\s+ke\s+(?:theek\s+)?(?P<w>{UP}|{DOWN}|{LEFT}|{RIGHT})\s+(?P<b>[^.,;:!?]{{2,60}}?)\s+(?:hai|hain|bana|bani|likha|dikh)\b")
MOST = re.compile(rf"(?i)\bsabse\s+(?P<w>{UP}|{DOWN})\s+(?P<a>[^.,;:!?]{{2,60}}?)\s+(?:hai|hain)\b")
SLACK = 2.0                       # percent of the frame: two names on one row are neither above nor below
READ_WPS = 3.0                    # words a second a learner reads to himself, technical words among them
LIFE = 2.6                        # words a second the narration says (a line's own time, when its sound is not known)


def _tokens(text: str) -> set:
    t = unicodedata.normalize("NFKC", re.sub(r"\([^)]*\)", " ", str(text or ""))).lower()
    return set(re.findall(r"[a-z0-9]+", t)) - {"ka", "ki", "ke", "aur", "and", "hai", "hain", "yeh", "woh", "ek", "the", "of"}


def _side(word: str) -> str:
    return next(name for name, rx in WORDS if re.fullmatch(f"(?i){rx}", word))


def _point(pt) -> bool:
    return isinstance(pt, (list, tuple)) and len(pt) == 2 and all(isinstance(v, (int, float)) for v in pt)


def _place(phrase: str, at: dict):
    """The point of the map's place a phrase names: the one whose whole name stands in it, the longest; None when none does."""
    said, best = _tokens(phrase), None
    for name, pt in (at or {}).items():
        t = _tokens(name)
        if t and t <= said and _point(pt) and (best is None or len(t) > len(best[0])):
            best = (t, pt, re.sub(r"\s*\([^)]*\)", "", str(name)))
    return best


def _world(maps: dict, shot: dict) -> dict:
    from .chhaya_film import norm
    worlds = {norm(k): v for k, v in ((maps or {}).get("worlds") or {}).items()}
    return worlds.get(norm(shot.get("place") or "")) or {}


def disha(film: dict, maps: dict) -> list:
    """Lines whose said side is the other way round on their picture."""
    out = []
    for shot in film.get("shots") or []:
        world = _world(maps, shot)
        at = world.get("at") or {}
        if not at:
            continue
        for k, s in enumerate(shot.get("sentences") or [], 1):
            line = str(s.get("roman") or "")
            for m in PAIR.finditer(line):
                a, b = _place(m["a"], at), _place(m["b"], at)
                if not a or not b or a[0] == b[0]:
                    continue
                axis, sign = SIDE[_side(m["w"])]
                if (b[1][axis] - a[1][axis]) * sign < -SLACK:
                    out.append(f"{shot.get('id')} sentence {k}: the line says {b[2]} is {m['w']} of {a[2]}, and the picture has it the other way round")
            m = MOST.search(line)
            a = _place(m["a"], at) if m else None
            if a:
                axis, sign = SIDE[_side(m["w"])]
                beyond = [n for n, pt in at.items() if _point(pt) and not (_tokens(n) & a[0])
                          and not re.search(r"(?i)khaali|empty|kinar|edge|title", str(n)) and (pt[axis] - a[1][axis]) * sign > 4 * SLACK]
                if len(beyond) > 1:
                    out.append(f"{shot.get('id')} sentence {k}: the line says {a[2]} is sabse {m['w']}, and {len(beyond)} things of the picture are beyond it")
    return out


SEEDHA = re.compile(rf"(?i)^\W*(?:(?:ab|chalo|phir|aur|dekho)\W+)*(?P<w>{UP}|{DOWN}|{LEFT}|{RIGHT})\b(?:\W+(?:dekho|wal[aei]|k[aei]|se|taraf|or|dabb[ae]|teer|khaan[ae]|hissa|yeh))*\W+(?P<a>.{{2,60}}?)\s+(?:hai|hain|se|tak|par|jaa\w*|dikh\w*)\b")      # "Upar ka dabba Ribulose-1,5-bisphosphate hai"
KINARA = 9.0                      # so far from the middle, in percent of the picture, and a thing is on a side


def disha_duniya(film: dict) -> list:
    """The same on a chain's living world: a line that begins with a side ("Upar dekho, yeh Atmosphere hai") and a picture that has the thing on the other half (film d of 11.7.2: the "upper box" lay at the lower left)."""
    from . import ghatna_film, ghatna_khel
    from .saancha import ghatna
    out = []
    for shot in film.get("shots") or []:
        g = shot.get("ghatna") or {}
        world, slip = g.get("world") or {}, g.get("parchi") or {}
        if not world.get("at") or not slip.get("hisse"):
            continue
        naam = None
        for k, s in enumerate(shot.get("sentences") or [], 1):
            m = SEEDHA.search(str(s.get("roman") or ""))
            if not m:
                continue
            if naam is None:
                p = ghatna_khel.ek_ling(slip)
                model = ghatna.se_parchi(p)
                naam = ghatna_film.Naam(p, model)
                for said, i in (g.get("seekha") or {}).items():
                    naam.seekho(said, i)
                kahan = {**{h["id"]: str(r.get("kahan") or "") for h, r in zip(model["hisse"], slip["hisse"])}, **{"@" + n: str(r.get("kahan") or "") for n, r in slip["jagah"].items()}}
                ghar = {"=" + c: "@" + n for n, r in slip["jagah"].items() for c in (r.get("hai") or {}) if sum(c in (q.get("hai") or {}) for q in slip["jagah"].values()) == 1}      # a thing that lies in one place only is where that is
            i = next((q for q in (ghar.get(j, j) for j in sorted(naam.kaun(m["a"]))) if q in kahan), None)
            pt = world["at"].get(kahan.get(i) or "")
            axis, sign = SIDE[_side(m["w"])]
            if _point(pt) and ((d := (pt[axis] - 50) * sign) < -KINARA or d < KINARA and abs(pt[1 - axis] - 50) > 3 * KINARA):      # on the other half; or in the middle of that way, and far out on the other one
                out.append(f"{shot.get('id')} sentence {k}: the line says {m['w']} of {m['a']}, and it lies elsewhere in the picture ({pt[0]:.0f} across, {pt[1]:.0f} down)")
    return out


COLOUR = {**rang_kunji.HINGLISH, "laal": "red", "hare": "green", "peele": "yellow", "neele": "blue", "kaale": "black", "narangi": "orange",
          "sunehri": "gold", "sunahri": "gold", "sunehre": "gold", "gulaabi": "pink", "neeli": "blue", "peeli": "yellow", "kaali": "black"}
SHADE = {"gehra", "halka", "phika", "gehre", "halke", "gehri", "halki"}


def rang(film: dict, chhaya: dict) -> list:
    """Lines that give a thing of the vastu-kosh a colour of another family than its own."""
    kosh = [(v, _tokens(v.get("naam"))) for v in (chhaya or {}).get("vastu_kosh") or [] if v.get("rang") and _tokens(v.get("naam"))]
    out = []
    for shot in film.get("shots") or []:
        for k, s in enumerate(shot.get("sentences") or [], 1):
            words = re.findall(r"[\w⁺₀-₉-]+", str(s.get("roman") or ""))
            for i, w in enumerate(words):
                said = COLOUR.get(w.lower())
                if not said or w.lower() in SHADE:
                    continue
                after = _tokens(" ".join(words[i + 1:i + 4]))
                for v, name in kosh:
                    if name <= after and len(name) <= 2 and _tokens(words[i + 1] if i + 1 < len(words) else "") & name:
                        own = rang_kunji.english(str(v["rang"]))
                        if rang_kunji.hue_of(own) and rang_kunji.hue_of(said) and rang_kunji._differs(said, own):
                            out.append(f"{shot.get('id')} sentence {k}: the line says {w} {v['naam']}, and the film draws it {v['rang']}")
    return out


def _shown_words(s: dict) -> list:
    """The words a line puts on the screen: its names, big words and cards."""
    out = []
    for key, fields in (("pins", ("label",)), ("words", ("text",)), ("arrows", ("label",)), ("cards", ("text", "title"))):
        for row in s.get(key) or []:
            if isinstance(row, dict) and not row.get("kept"):
                out += [str(row.get(f) or "") for f in fields]
            elif isinstance(row, str):
                out.append(row)
    for key in ("word", "term", "note", "formula"):
        v = s.get(key)
        out += [v] if isinstance(v, str) else [str(x) for x in v.values() if isinstance(x, str)] if isinstance(v, dict) else []
    return [x for x in out if x.strip()]


def seconds_of(s: dict) -> float:
    return float(s.get("seconds") or 0) or len(str(s.get("roman") or "").split()) / LIFE + 0.5


def padhna(film: dict) -> list:
    """Lines that bring more unsaid words than their own time lets a learner read."""
    out, seen = [], set()
    for shot in film.get("shots") or []:
        for k, s in enumerate(shot.get("sentences") or [], 1):
            said = _tokens(s.get("roman"))
            new = [w for text in _shown_words(s) for w in re.findall(r"\w+", text) if w.lower() not in said and w.lower() not in seen]
            seen |= {w.lower() for w in new}
            need, has = len(new) / READ_WPS, seconds_of(s)
            if need > has:
                out.append(f"{shot.get('id')} sentence {k}: {len(new)} words to read that the voice does not say, {need:.1f} s of reading in a {has:.1f} s line")
    return out


def raftaar(film: dict) -> dict:
    """The film's pace, as numbers for its report: seconds a picture stays on average, and the longest any one stays."""
    stays = [sum(map(seconds_of, sh["sentences"])) for sh in film.get("shots") or [] if sh.get("sentences")]
    return {"drishya_second": round(sum(stays) / len(stays), 1), "sabse_lamba": round(max(stays), 1)} if stays else {}


def faults(film: dict, maps: dict, chhaya: dict) -> list:
    return disha(film, maps) + disha_duniya(film) + rang(film, chhaya) + padhna(film)
