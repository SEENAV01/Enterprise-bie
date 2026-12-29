"""Raah: does each moving thing go the way its line asks, and is every name on the thing it names? For any subject (30 December 2026).

Why. ``tools/film_mutation.py`` runs the roads of a passed film backwards, one at a time, and BIE's checks saw 39 of 127. ``sach.roads`` knows the
electron's chain and where H⁺ are many; of water behind a dam, of blood, of a river or of money it knows nothing, and no list of sciences will ever be long
enough. Astra's twentieth task (30 December 2026) showed what an eye can ask without knowing the subject: what the line says of the way, and whether
the screen goes it. Here that is asked of the film's own form and the picture's map, four ways, none of which knows a science:

- ``shabd``: the line's words: "stroma se aate hain", "lumen mein jama hote hain". The place is one the picture's map knows by that name; a road that ends where
  the line says it begins (or begins where it says it ends) goes the wrong way;
- ``manzil``: the form's own word of where the thing goes, against the road drawn for it;
- ``jhund``: many of a kind go one way in one line, and one of them comes against all the others;
- ``dohraav``: the same road, in the same picture, was gone the other way in other lines, and no word says that anything turned back.

What cannot be told from these is not guessed: ``andekha`` counts the roads of which nothing could be said, so that silence is never read as "all is well"
(NIYAM of Kaam 20: the list of what was not checked stands beside the list of faults).

No AI is asked."""
from __future__ import annotations

import re

from . import sach

SE = r"(?:\s+(?:hi|bhi|ke\s+(?:andar|bahar|paas|neeche|upar)))?\s+se\b(?!\s+(?:zyada|kam|bhi\s+zyada|alag|juda|jud|milta|pehle|bada|chhota|tez|dheem))"
MEIN = r"(?:\s+(?:hi|ke\s+(?:andar|paas)))?\s+(?:mein|tak|ko|par|ki\s+taraf)\b"
AANA = r"(?:aa\w*|ja\w*|gay\w*|pahunch\w*|chal\w*|beh\w*|bah\w*|utar\w*|gir\w*|nikal\w*|chhod\w*|bhar\w*|jama|khinch\w*|dhakel\w*|ghus\w*|chadh\w*|bhej\w*|pahuncha\w*|le\s+ja\w*|daal\w*|mil\w*)"
# "station se chadhta hai" boards at it and "darwaaze se ghusta hai" goes in by it: neither sets out from there
NAHI = re.compile(r"\b(?:nahi|nahin|mat|kabhi\s+nahi|kya|kaise|agar|kyun)\b", re.I)
PALAT = re.compile(r"\b(?:wapas|laut\w*|ulta|ulti|palat\w*|vapas|phir\s+se\s+bahar)\b", re.I)
DISHA = re.compile(r"\b(?:se\s+(?:\w+\s+){0,3}(?:tak|mein)|bahar|andar|neeche\s+se|upar\s+se)\b", re.I)     # the line itself speaks of a way
AAM = {"andar", "bahar", "kam", "zyada", "upar", "neeche", "beech", "usme", "membrane", "paani"}      # words that are a place only in a figure of speech
KAHE = {"h+": ("h⁺", "h+", "proton"), "e-": ("e⁻", "electron"), "water": ("paani", "water"), "h2o": ("paani", "h₂o", "water")}


def _of(m: dict) -> str:
    return sach._norm(m.get("what"))


def _bolta(what: str, roman: str) -> bool:
    text = roman.lower()
    return any(k in text for k in KAHE.get(what, (what,)) if k)


def _areas(maps: dict, shot: dict) -> dict:
    return {k: v for k, v in (sach._world(maps, shot).get("areas") or {}).items() if isinstance(v, dict) and (v.get("poly") or v.get("box"))}


def _door(pt, area: dict) -> float:
    """How far a point is from an area: 0 inside it, else to its nearest edge (the box of a winding area covers half the picture, so its outline is asked)."""
    if sach._inside(pt, area):
        return 0.0
    poly = area.get("poly")
    if not poly or len(poly) < 3:
        return max(0.01, sach._distance(pt, area))
    x, y = float(pt[0]), float(pt[1])
    best = 1e9
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        dx, dy = x2 - x1, y2 - y1
        t = max(0.0, min(1.0, ((x - x1) * dx + (y - y1) * dy) / ((dx * dx + dy * dy) or 1e-9)))
        best = min(best, ((x1 + t * dx - x) ** 2 + (y1 + t * dy - y) ** 2) ** 0.5)
    return max(0.01, best)


def _roads(s: dict) -> list:
    out = []
    for k, m in enumerate(s.get("moves") or []):
        p = m.get("points") or []
        if len(p) >= 2 and abs(p[0][0] - p[-1][0]) + abs(p[0][1] - p[-1][1]) > 4:
            out.append((k, m, p[0], p[-1]))
    return out


def kahan(roman: str, areas: dict) -> list:
    """[(place's name, "se" | "tak", its area)] of what a line says of the way; [] when it says nothing plain, asks, or denies."""
    out = []
    for clause in re.split(r"[,;:.?!।]| aur | lekin | par (?=\w+ \w+ )| jabki | kyunki | taaki ", roman):
        if NAHI.search(clause):
            continue
        for name, area in areas.items():
            inner = re.search(r"\((andar|bahar)\)", str(name), re.I)          # "lumen (andar)": the line's bare "andar" is that place, "gubbare ke andar" is not
            if inner and re.search(r"(?<!ke )(?<!\w)" + inner.group(1) + r"\s+" + AANA, clause, re.I):
                out.append((str(name), "tak", area))
                continue
            n = re.split(r"[=(]", str(name))[0].strip()
            if len(n) < 3 or n.lower() in AAM or not re.search(r"[A-Za-z]{3}", n):
                continue
            at = r"(?<!\w)" + re.escape(n)
            if re.search(at + SE + r".*\b(?!chadh|ghus)" + AANA, clause, re.I) or re.search(at + r"\s+k[eoia]\s+[\w⁺⁻₂]+\s+(?:andar|bahar)\s+" + AANA, clause, re.I):
                out.append((n, "se", area))
            elif re.search(at + MEIN + r"(?:(?!\bnikal|\bchhod).)*\b(?!nikal|chhod)" + AANA, clause, re.I) and not re.search(at + r"\s+ko\b.*\bse\b", clause, re.I):
                out.append((n, "tak", area))
    return out


def shabd(film: dict, maps: dict) -> list:
    """[(shot, sentence, move, what is wrong)]: roads that run against the words of their own line."""
    out = []
    for shot in film.get("shots") or []:
        areas = _areas(maps, shot)
        for n, s in enumerate(shot.get("sentences") or [], 1):
            rows, roman = _roads(s), str(s.get("roman") or "")
            said = kahan(roman, areas) if rows else []
            kinds = {_of(m) for _, m, _, _ in rows}
            for name, way, area in said:
                for k, m, a, b in rows:
                    if not (_bolta(_of(m), roman) or len(kinds) == 1):
                        continue
                    begin, end = _door(a, area), _door(b, area)
                    pool = next((v for q, v in areas.items() if sach._norm(q) == _of(m)), None) if begin == end == 0 else None
                    if pool:                                                      # the place holds the whole road: where its own kind lies in it stands for it
                        begin, end = _door(a, pool), _door(b, pool)
                    if way == "se" and end + 3 < begin or way == "tak" and begin + 3 < end:
                        out.append((shot.get("id"), n, k, f"{m.get('what')}: the line says {'from' if way == 'se' else 'to'} {name!r}, and its road runs {'to' if way == 'se' else 'away from'} it"))
    return out


def manzil(film: dict, maps: dict) -> list:
    """The form says where a thing goes (``to``, from the plan) and its road (drawn from the picture's map) sets out from that very place and leaves it."""
    out = []
    for shot in film.get("shots") or []:
        areas = _areas(maps, shot)
        for n, s in enumerate(shot.get("sentences") or [], 1):
            for k, m, a, b in _roads(s):
                goal = sach._named_area(str(m.get("to") or ""), areas) if m.get("to") else None
                if goal and float(goal[2].get("share") or 0) < 35 and _door(a, goal[2]) == 0 and _door(b, goal[2]) > 5:
                    out.append((shot.get("id"), n, k, f"{m.get('what')} is to go to {m.get('to')!r}, and its road sets out from there and leaves it"))
    return out


def jhund(film: dict) -> list:
    """One of many against all the others: those begin together and end together, and this one begins where they end."""
    out = []
    mid = lambda pts: (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))
    far = lambda p, q: ((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2) ** 0.5
    for shot in film.get("shots") or []:
        for n, s in enumerate(shot.get("sentences") or [], 1):
            kinds: dict = {}
            for row in _roads(s):
                kinds.setdefault(_of(row[1]), []).append(row)
            for what, rows in kinds.items():
                if len(rows) < 4:
                    continue
                for k, m, a, b in rows:
                    rest = [r for r in rows if r[0] != k]
                    A, B = mid([r[2] for r in rest]), mid([r[3] for r in rest])
                    wide = max(max(far(r[2], A) for r in rest), max(far(r[3], B) for r in rest))
                    if far(A, B) > 8 and far(A, B) > 0.8 * wide and far(a, B) + far(b, A) < 0.6 * (far(a, A) + far(b, B)):
                        out.append((shot.get("id"), n, k, f"{m.get('what')}: it goes against the other {len(rest)} of its kind"))
    return out


def dohraav(film: dict) -> list:
    """The same road in the same picture, gone one way in one line and the other way in another, and neither line says a word of the way: one of the two is
    wrong. Where more lines go one way, the odd one is named; where it is one against one, both are, as one fault."""
    seen, out, told = [], [], set()
    for shot in film.get("shots") or []:
        for n, s in enumerate(shot.get("sentences") or [], 1):
            for k, m, a, b in _roads(s):
                seen.append((str(shot.get("place")), _of(m), a, b, (shot.get("id"), n), k, str(s.get("roman") or ""), m))
    near = lambda p, q: abs(p[0] - q[0]) + abs(p[1] - q[1]) < 7
    free = lambda text: bool(PALAT.search(text) or NAHI.search(text) or DISHA.search(text))
    for me in seen:
        rows = [r for r in seen if r[:2] == me[:2]]
        same = {r[4] for r in rows if near(r[2], me[2]) and near(r[3], me[3])}
        ulta = {r[4]: r for r in rows if near(r[2], me[3]) and near(r[3], me[2])}
        if not ulta or me[4] in ulta or len(ulta) < len(same) or PALAT.search(me[6]) or free(me[6]) and (_bolta(me[1], me[6]) or len(ulta) == len(same)):
            continue
        if len(ulta) == len(same):
            other = next(iter(ulta.values()))
            if len(ulta) > 1 or free(other[6]) or (other[4], me[4]) in told:
                continue
            told.add((me[4], other[4]))
        out.append((me[4][0], me[4][1], me[5], f"{me[7].get('what')}: the same road in this picture is gone the other way in " + ", ".join(f"{q[0]} sentence {q[1]}" for q in sorted(ulta)[:3])))
    return out


def naam(film: dict, maps: dict) -> list:
    """Names that stand on another thing: not on what the picture's map calls by that name, but on something else it knows."""
    out = []
    for shot in film.get("shots") or []:
        areas = _areas(maps, shot)
        for n, s in enumerate(shot.get("sentences") or [], 1):
            for k, p in enumerate(s.get("pins") or []):
                if p.get("card") or p.get("bubble") or not p.get("label"):
                    continue
                mine = sach._named_area(str(p["label"]), areas)
                if not mine:
                    continue
                pt = (float(p.get("x") or 0), float(p.get("y") or 0))
                if _door(pt, mine[2]) <= 2:
                    continue
                own = mine[2].get("box") or [0, 0, 0, 0]
                centre, words = ((own[0] + own[2]) / 2, (own[1] + own[3]) / 2), {sach._norm(x) for x in re.split(r"\s*[=(),]\s*", str(p["label"])) if x.strip()}
                other = [(float(v.get("share") or 100), a) for a, v in areas.items() if v is not mine[2] and sach._inside(pt, v) and max(abs(x - y) for x, y in zip(v.get("box") or [99] * 4, own)) > 3
                         and float(v.get("share") or 100) < 35 and not sach._inside(centre, v)
                         and not ({sach._norm(x) for x in re.split(r"\s*[=(),]\s*", str(a)) if x.strip()} & words)]
                if other:
                    out.append((shot.get("id"), n, k, f"the name {p['label']!r} stands on {min(other)[1]!r}"))
    return out


def dekho(film: dict, maps: dict) -> dict:
    """{"galti": [...], "raaste": how many roads there are, "andekha": of how many nothing could be told}."""
    found = [*shabd(film, maps), *manzil(film, maps), *jhund(film), *dohraav(film), *naam(film, maps)]
    roads = told = 0
    places: dict = {}
    for shot in film.get("shots") or []:
        for n, s in enumerate(shot.get("sentences") or [], 1):
            for k, m, a, b in _roads(s):
                places.setdefault((str(shot.get("place")), _of(m)), []).append((a, b))
    near = lambda p, q: abs(p[0] - q[0]) + abs(p[1] - q[1]) < 7
    for shot in film.get("shots") or []:
        areas = _areas(maps, shot)
        for s in shot.get("sentences") or []:
            rows = _roads(s)
            said = bool(rows and kahan(str(s.get("roman") or ""), areas))
            for k, m, a, b in rows:
                roads += 1
                many = sum(_of(r[1]) == _of(m) for r in rows) >= 4
                aim = bool(m.get("to") and sach._named_area(str(m["to"]), areas))
                again = sum(near(p, a) and near(q, b) for p, q in places[(str(shot.get("place")), _of(m))]) >= 3
                told += said or many or again or aim
    return {"galti": [f"{shot} sentence {n}: {why}" for shot, n, _, why in dict.fromkeys(found)], "raaste": roads, "andekha": roads - told}
