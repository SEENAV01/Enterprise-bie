"""What a thing is made of, and whether a picture shows it so (``bie.banavat/1``): BIE's fifth model.

Why (28 December 2026). 93 of the 487 headings of the four Class 11 books wait for the inside of a thing: a heart, a leaf, a
molecule, a cell. Astra's tenth task wrote eight such structures as data and drew each by hand: 39 more hands would be needed.
It counted 336 of 368 spoiled fields as caught; the same mistakes written the same way in both places, as a writer who believes
them writes them, were caught 0 times in 1,260 (a wrong neighbour, two parts' work changed over). **Data cannot prove itself.**

So here the structure and the place come from two different hands. The structure comes from the book, once for a thing. The
places come from a picture BIE has made and its eye has read (``bie.world-map/1``: every named part's point, and its outline cut
from the pixels). Code lays one on the other, and a mistake in either shows: a label on the wrong part, a picture with the
lumen outside, a structure that puts plastocyanin in the stroma. No picture is drawn and no AI is asked.

The form is small, because a writer fills it:

    {"schema": "bie.banavat/1", "cheez": "Thylakoid membrane", "kahan_se": "Chapter 11, Figure 11.7",
     "hisse": [{"naam": "Lumen", "aur": ["lumen (andar)"], "kaam": "...", "andar": "Thylakoid", "kitne": 1}],
     "deewar": [{"hissa": "Thylakoid membrane", "ek": ["Stroma", "FNR"], "doosri": ["Lumen", "PC"], "aarpaar": ["PS II"]}],
     "kram": [{"naam": "electron ka raasta", "hisse": ["PS II", "PQ", "Cytochrome b6f"]}],
     "upar": [["Stroma", "Lumen"]],                       only where up is up: a sea and its floor, not a drawing's habit
     "daayan": ["Right atrium"], "baayan": ["Left atrium"], "nazar": "saamne"}

- ``andar``: this part lies inside that one. - ``deewar``: a wall and what stands on its two sides, and across it (a membrane,
the septum of a heart, a dam). - ``kram``: in this order along a way or from outside in. - ``daayan``/``baayan``: the thing's own
right and left; seen from the front they stand on the reader's left and right.

``jaanch`` checks the form itself; ``milao`` lays it on a picture's map; ``sawaal`` makes "where is it" and "what comes next"
from it. What the book does not say is left out, never guessed.

Where it is used (28 December 2026): BIE's writer writes one for a thing his heading opens up (``banavat.json``, stage ``tags``,
``heading_problems``), unless it stands on the shelf already (``ghar``). The film's planner is told it before he asks for a picture
(``bolo``), and the eyes' maps are held to it after (``film``). The session that reads the places off a picture is not told: a
reader who knows where a part ought to be finds it there.
"""
from __future__ import annotations

import itertools
import json
import re
from collections import Counter
from functools import lru_cache
from pathlib import Path

import numpy as np

from ..bole_naam import plain

SCHEMA = "bie.banavat/1"
HEADING = "bie.banavat-heading/1"                   # a heading's structures, as its writer gives them
GHAR = Path(__file__).resolve().parent / "banavat_namune"
MILE = 3                                            # a structure speaks of a world that names this many of its parts
W, H = 192, 108                                     # the grid a picture's outlines are laid on
PAAS = 4.0                                          # a point this near an outline (percent of the frame) is taken as on it
DOOR = 8.0                                          # a part across a wall stands this near it (percent of the width)
MUD = 35                                            # a wall drawn in depth may turn this much from the piece that was cut
KHADA = 20                                          # and in the film's own way of showing it, this much
MOTI = 1.5                                          # two places nearer than this along a way have no order to the eye
KHAANE = {"schema", "cheez", "kahan_se", "hisse", "deewar", "kram", "upar", "daayan", "baayan", "nazar"}
HISSA = {"naam", "aur", "kaam", "andar", "kitne", "kahan_se"}


class BanavatError(ValueError):
    """A structure that cannot be read, with the reason."""


def key(name) -> str:
    return re.sub(r"\s+", " ", plain(str(name or "")).strip())


# ---- the form ---------------------------------------------------------------------------------------------------------------
def naam_se(b: dict) -> dict:
    """{every spelling: the part's own name}."""
    out = {}
    for h in b.get("hisse") or []:
        for n in [h["naam"], *(h.get("aur") or [])]:
            out[key(n)] = h["naam"]
    return out


def kaunsa(names: dict, said) -> str | None:
    """The part a map's or a world's name means: "Matrix", or "stroma (upar)" and "matrix: Krebs' cycle" without what is added."""
    return names.get(key(said)) or names.get(key(re.sub(r"\s*\([^)]*\)|:.*", " ", str(said or ""))))


@lru_cache(maxsize=1)
def ghar() -> tuple:
    """The structures BIE holds already, one for a thing, whichever heading asks: a leaf's inside is not written twice."""
    return tuple(json.loads(p.read_text(encoding="utf-8")) for p in sorted(GHAR.glob("*.json")))


def jaante(forms, said, mile: int = MILE) -> list:
    """The structures that speak of a place: those that know ``mile`` or more of its names, the one that knows most first."""
    got = [(len({kaunsa(names, n) for n in said} - {None}), i, b) for i, b in enumerate(forms) for names in [naam_se(b)]]
    return [b for many, _, b in sorted(got, key=lambda g: (-g[0], g[1])) if many >= mile]


def jaanch(b: dict) -> list:
    """What is wrong with the form by itself, each a sentence that says where and what is wanted. An empty list is only a form
    that can be read: whether it is true, a picture (``milao``) or a person says."""
    if not isinstance(b, dict) or b.get("schema") != SCHEMA:
        return [f"schema: write {SCHEMA}"]
    out = [f"{k}: no such field" for k in sorted(set(b) - KHAANE)]
    if not str(b.get("cheez") or "").strip():
        out.append("cheez: name the thing")
    if not str(b.get("kahan_se") or "").strip():
        out.append("kahan_se: say where in the book this is written")
    hisse = b.get("hisse")
    if not isinstance(hisse, list) or not hisse or not all(isinstance(h, dict) and str(h.get("naam") or "").strip() for h in hisse):
        return out + ["hisse: give the parts, each with its naam"]
    seen = {}
    for h in hisse:
        out += [f"{h['naam']} · {k}: no such field" for k in sorted(set(h) - HISSA)]
        for n in [h["naam"], *(h.get("aur") or [])]:
            if seen.setdefault(key(n), h["naam"]) != h["naam"]:
                out.append(f"{n!r}: the name of both {seen[key(n)]} and {h['naam']}; give each its own")
        if h.get("kitne") is not None and (not isinstance(h["kitne"], int) or isinstance(h["kitne"], bool) or h["kitne"] < 1):
            out.append(f"{h['naam']} · kitne: a whole number, or leave it out")
    known = {h["naam"] for h in hisse}
    inside = {h["naam"]: h.get("andar") for h in hisse}
    for n, home in inside.items():
        if home and home not in known:
            out.append(f"{n} · andar: {home!r} is not one of the parts")
        trail, at = [n], home
        while at in known and at not in trail:
            trail.append(at)
            at = inside.get(at)
        if at in trail:
            out.append(f"{n} · andar: goes round to itself ({' → '.join(trail + [at])})")

    def parts(where, names, least=1):
        if not isinstance(names, list) or len(names) < least:
            out.append(f"{where}: give at least {least} part{'s' if least > 1 else ''}")
            return []
        out.extend(f"{where}: {n!r} is not one of the parts" for n in names if n not in known)
        out.extend(f"{where}: {n!r} is written twice" for n in sorted({n for n in names if names.count(n) > 1}))
        return names
    for i, d in enumerate(b.get("deewar") or [], 1):
        w = f"deewar {i}"
        if not isinstance(d, dict) or set(d) - {"hissa", "ek", "doosri", "aarpaar"} or d.get("hissa") not in known:
            out.append(f"{w}: give hissa (a part), ek, doosri and aarpaar")
            continue
        sides = parts(w + " · ek", d.get("ek")) + parts(w + " · doosri", d.get("doosri")) + (parts(w + " · aarpaar", d["aarpaar"]) if d.get("aarpaar") else [])
        out += [f"{w}: {n} cannot be in two places of one wall" for n in sorted({n for n in sides if sides.count(n) > 1})]
        if d["hissa"] in sides:
            out.append(f"{w}: {d['hissa']} is the wall itself")
    for i, k in enumerate(b.get("kram") or [], 1):
        if not isinstance(k, dict) or not str(k.get("naam") or "").strip():
            out.append(f"kram {i}: give naam and hisse")
            continue
        parts(f"kram {i} ({k['naam']})", k.get("hisse"), 3)
    for i, u in enumerate(b.get("upar") or [], 1):
        parts(f"upar {i}", u, 2)
    right, left = b.get("daayan") or [], b.get("baayan") or []
    if right or left:
        parts("daayan", right), parts("baayan", left)
        out += [f"{n}: on the right and on the left" for n in right if n in left]
        if b.get("nazar") not in ("saamne", "peeche"):
            out.append("nazar: saamne or peeche; the thing's own right is the reader's left only from the front")
    return out


# ---- the picture's own side ---------------------------------------------------------------------------------------------------
def _mask(poly) -> np.ndarray:
    from PIL import Image, ImageDraw
    im = Image.new("1", (W, H))
    ImageDraw.Draw(im).polygon([(x / 100 * W, y / 100 * H) for x, y in poly], fill=1, outline=1)
    return np.asarray(im)


def _rukh(mask):
    """Which way a wall runs, in degrees, from the piece of it that was cut; None when the piece is too round to say."""
    if mask is None:
        return None
    ys, xs = np.nonzero(mask)
    if len(xs) < 12:
        return None
    P = np.stack([xs / W * 100, ys / H * 100 * 9 / 16], 1)
    _, s, v = np.linalg.svd(P - P.mean(0), full_matrices=False)
    return float(np.degrees(np.arctan2(v[0][1], v[0][0]))) % 180 if s[0] > 2.5 * max(s[1], 1e-6) else None


def _do_taraf(one: list, two: list, across: list, wall: list = (), rukh=None, taraf=None) -> list:
    """The parts that stand wrong about a wall, from the points alone. A wall's own outline is cut round one point of it and is
    often only a piece (28 December 2026: 14 of 16 true pictures were blamed when it was trusted), so the wall is looked for:
    of all straight cuts through the picture, the one that leaves the fewest parts on the wrong side. ``one``/``two``/
    ``across``: [(part, point)]; a part across the wall stands near the cut, the wall's own point nearer, or past
    all of one side where the wall closes round it.
    ``rukh``: the way the wall runs, when the piece of it that was cut is long enough to say; ``taraf``: the way
    from the first side to the other in this film's other pictures."""
    best = None
    pts = {k: np.array([p for _, p in v], dtype=float).reshape(-1, 2) * (1, 9 / 16) for k, v in (("one", one), ("two", two), ("across", across), ("wall", wall))}
    for deg in range(0, 360, 5):
        if rukh is not None and abs((deg - rukh) % 180 - 90) > MUD or taraf is not None and abs((deg - taraf + 180) % 360 - 180) > KHADA:
            continue
        ax = np.array([np.cos(np.radians(deg)), np.sin(np.radians(deg))])
        a, c, m, own = (pts[k] @ ax for k in ("one", "two", "across", "wall"))
        marks = np.sort(np.concatenate([a, c, m, own]))
        for cut in [(x + y) / 2 for x, y in zip(marks, marks[1:]) if y - x > 0.5] or [marks.mean()]:
            wrong = [n for (n, _), v in zip(one, a) if v > cut] + [n for (n, _), v in zip(two, c) if v < cut] + [n for (n, _), v in zip(across, m) if abs(v - cut) > DOOR] + [n for (n, _), v in zip(wall, own) if abs(v - cut) > PAAS * 2 and not (len(a) and v < a.min() or len(c) and v > c.max())]
            room = min([cut - v for v in a if v <= cut] + [v - cut for v in c if v >= cut] + [99])
            if best is None or (len(set(wrong)), -room) < (len(set(best[0])), -best[1]):
                best = (wrong, room)
    return sorted(set(best[0])) if best else []


def _gher(one: list, two: list) -> bool:
    """Is the wall closed round one of its sides (a sac, a bag, a shell)? The places named on the other side stand all round it."""
    def inside(p, ring):
        a = np.sort([np.degrees(np.arctan2((y - p[1]) * 9 / 16, x - p[0])) % 360 for _, (x, y) in ring])
        return len(a) > 2 and max(np.append(np.diff(a), a[0] + 360 - a[-1])) < 180
    return all(inside(p, one) for _, p in two) or all(inside(p, two) for _, p in one)


def tasveer(world: dict, b: dict) -> dict:
    """What a picture's map says of the parts this structure knows: {part: {"at": [points], "mask": its outline or None,
    "naam": [the map's own names]}}. A name the structure does not know is left alone."""
    names, out = naam_se(b), {}
    areas = world.get("areas") or {}
    for said, at in (world.get("at") or {}).items():
        part = kaunsa(names, said)
        if not part:
            continue
        got = out.setdefault(part, {"at": [], "mask": None, "naam": []})
        got["at"] += [[float(x), float(y)] for x, y in (at if isinstance(at[0], (list, tuple)) else [at])]       # one place, or several
        got["naam"].append(said)
        area = areas.get(said) or {}
        poly = area.get("poly")
        if poly is None and area.get("box"):
            x0, y0, x1, y1 = area["box"]
            poly = [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]
        if poly and len(poly) > 2:
            m = _mask(poly)
            got["mask"] = m if got["mask"] is None else (got["mask"] | m)
    return out


def disha(b: dict, worlds: list) -> dict:
    """Which way each wall faces in most of a film's pictures: {the wall: 0, 90, 180 or 270 degrees from its first side to the
    other: right, down, left, up}. A film that
    has the stroma above the membrane in nine pictures and below it in the tenth turns the world over in the learner's head,
    and a map with the two names changed over looks just so. Fewer than three pictures, or no clear way, say nothing."""
    out = {}
    for d in b.get("deewar") or []:
        fit, n = Counter(), 0
        for w in worlds:
            T = tasveer(w, b)
            one, two = (np.array([p for m in d[s] if m in T for p in T[m]["at"]], dtype=float).reshape(-1, 2) for s in ("ek", "doosri"))
            if not len(one) or not len(two) or not any(m in T for m in [d["hissa"], *(d.get("aarpaar") or [])]):
                continue                                                   # a scale with the two names on it has no wall
            n += 1
            for deg, (i, s) in {0: (0, 1), 90: (1, 1), 180: (0, -1), 270: (1, -1)}.items():
                fit[deg] += bool((one[:, i] * s).max() < (two[:, i] * s).min())
        if n >= 3 and fit and fit.most_common(1)[0][1] >= 0.7 * n:
            out[d["hissa"]] = fit.most_common(1)[0][0]
    return out


def milao(b: dict, world: dict, taraf: dict | None = None) -> dict:
    """The structure laid on one picture's map: {"dekha": how many relations could be looked at, "galat": [{"rishta", "hisse",
    "kya"}], "naye": the map's names the structure does not know}. A relation whose parts are not all in the picture is not
    counted: a picture need not show everything. ``taraf``: what ``disha`` found in the film's pictures."""
    T, galat, seen = tasveer(world, b), [], 0

    def bad(rel, parts, said):
        galat.append({"rishta": rel, "hisse": list(parts), "kya": said})
    for h in b.get("hisse") or []:                                         # inside
        a, home = h["naam"], h.get("andar")
        if a in T and home in T and T[home]["mask"] is not None and _rukh(T[home]["mask"]) is None:       # a long strip is a piece of a skin seen near, and holds nothing
            ys, xs = np.nonzero(T[home]["mask"])
            box = (xs.min() / W * 100 - PAAS, ys.min() / H * 100 - PAAS, xs.max() / W * 100 + PAAS, ys.max() / H * 100 + PAAS)
            seen += 1
            if not all(box[0] <= x <= box[2] and box[1] <= y <= box[3] for x, y in T[a]["at"]):
                bad("andar", (a, home), f"{a} is not inside {home} in this picture")
    for d in b.get("deewar") or []:                                        # the two sides of a wall, and across it
        side = {s: [(n, p) for n in d.get(s) or [] if n in T for p in T[n]["at"]] for s in ("ek", "doosri", "aarpaar")}
        wall = T.get(d["hissa"]) or {"at": [], "mask": None}
        parts = {n for v in side.values() for n, _ in v} | ({d["hissa"]} if wall["at"] else set())
        way = (taraf or {}).get(d["hissa"])
        if not side["ek"] or not side["doosri"] or (len(parts) < 3 and way is None):
            continue                                                       # two names alone are on two sides of something always
        seen += len(parts)
        if _gher(side["ek"], side["doosri"]):
            continue
        for n in _do_taraf(side["ek"], side["doosri"], side["aarpaar"], [(d["hissa"], p) for p in wall["at"]], _rukh(wall["mask"]), way):
            where = "across" if n in (d.get("aarpaar") or []) or n == d["hissa"] else "on the side of " + (d["ek"] if n in d["ek"] else d["doosri"])[0]
            bad("deewar", (n, d["hissa"]), f"{n} does not stand {where} of {d['hissa']} here" if where != "across" else f"{n} does not stand at {d['hissa']} here")
    for k in b.get("kram") or []:                                          # an order along a way
        here = [n for n in k["hisse"] if n in T]
        if len(here) < 3:
            continue
        P = np.array([np.mean(T[n]["at"], axis=0) * (1, 9 / 16) for n in here])
        axis = P[-1] - P[0] if np.hypot(*(P[-1] - P[0])) > MOTI else np.linalg.svd(P - P.mean(0))[2][0]
        along = (P - P[0]) @ (axis / (np.hypot(*axis) or 1))
        for i in range(len(here) - 1):
            seen += 1
            if along[i + 1] < along[i] - MOTI:
                bad("kram", (here[i], here[i + 1]), f"{here[i + 1]} stands before {here[i]} on the way “{k['naam']}”")
    for a, c in b.get("upar") or []:                                       # up is up
        if a in T and c in T:
            seen += 1
            if np.mean(T[a]["at"], axis=0)[1] > np.mean(T[c]["at"], axis=0)[1] + MOTI:
                bad("upar", (a, c), f"{a} stands below {c}")
    front = b.get("nazar") == "saamne"
    for r, l in itertools.product(b.get("daayan") or [], b.get("baayan") or []):   # the thing's own right and left
        if r in T and l in T:
            seen += 1
            x, y = np.mean(T[r]["at"], axis=0)[0], np.mean(T[l]["at"], axis=0)[0]
            if (x > y + MOTI) if front else (x < y - MOTI):
                bad("daayan-baayan", (r, l), f"{r} stands on the {'right' if front else 'left'} of {l} as the reader sees it; from the {'front' if front else 'back'} it is the other way")
    names = naam_se(b)
    return {"dekha": seen, "galat": galat, "naye": [n for n in world.get("at") or {} if not kaunsa(names, n)]}


def shak(galat: list) -> list:
    """Which part is most likely in the wrong place: the one in most of the broken relations, first."""
    count = {}
    for g in galat:
        for n in g["hisse"][:2]:
            count[n] = count.get(n, 0) + 1
    return sorted(count, key=lambda n: (-count[n], n))


# ---- in BIE's stages ----------------------------------------------------------------------------------------------------------
def heading_problems(given, worlds: list) -> list:
    """What is wrong with the structures a heading's writer gave (``banavat.json``), and which cut-open world of the heading
    none speaks of. He answers each time: the things his heading opens up, or why there is none. ``worlds``: the heading's
    picture worlds (its kosh's ``duniya``)."""
    if not isinstance(given, dict) or not isinstance(given.get("banavat"), list):
        return [f'write {{"schema": "{HEADING}", "banavat": [...]}}; [] with "nahi": why, when the heading opens nothing up']
    mine, out = given["banavat"], []
    if not mine and not str(given.get("nahi") or "").strip():
        out.append("banavat is empty: say in nahi why this heading opens nothing up")
    for i, b in enumerate(mine, 1):
        name = str((b.get("cheez") if isinstance(b, dict) else "") or i)
        wrong = jaanch(b)
        out += [f"{name}: {p}" for p in wrong]
        if not wrong and any(key(b["cheez"]) == key(g["cheez"]) for g in ghar()):
            out.append(f"{name}: BIE holds this one already; leave it out")
        elif not wrong and not b.get("deewar") and not b.get("kram") and not b.get("upar") and not any(h.get("andar") for h in b["hisse"]):
            out.append(f"{name}: a list of names is no structure; say what lies in what, a wall's two sides, or an order")
    sound = [b for b in mine if not jaanch(b)] + list(ghar())
    for w in worlds or []:
        places = [str(p) for p in w.get("jagahen") or []]
        if khuli(w) and not jaante(sound, places, MILE - 1):
            out.append(f"{w.get('naam')}: this world shows a thing cut open ({', '.join(places)}) and no structure names its parts; "
                       "write one, its parts' names (naam or aur) as the world has them")
    return out


DEEWAR = re.compile(r"\b(?:membrane|jhilli|deewaa?r|parat|wall|layer|septum|chhilka|crust|mantle)\b", re.I)
JAGAH = re.compile(r"\b(?:lumen|matrix|stroma|cytoplasm|space|chamber|cavity|atrium|ventricle|core|andar|bahar)\b", re.I)


def khuli(world: dict) -> bool:
    """Does this world show a thing cut open: four or more places, a wall among them, and a room inside or outside it? An example
    from daily life (its misaal says what it stands for) and a page of figures are not asked for."""
    places = [str(p) for p in world.get("jagahen") or []]
    return (len(places) >= 4 and world.get("scale") not in ("abstract", "roz", "lab") and not str(world.get("misaal_ka_mel") or "").strip()
            and any(DEEWAR.search(p) for p in places) and sum(bool(JAGAH.search(p) and not DEEWAR.search(p)) for p in places) >= 1)


def bolo(b: dict) -> str:
    """The structure in words, for the one who asks for its picture."""
    out = [f"{b['cheez']} ({b['kahan_se']}):"]
    out += [f"- {h['naam']} lies inside {h['andar']}" for h in b["hisse"] if h.get("andar")]
    for d in b.get("deewar") or []:
        out.append(f"- {d['hissa']} is a wall: on one side {', '.join(d['ek'])}; on the other {', '.join(d['doosri'])}"
                   + (f"; across it {', '.join(d['aarpaar'])}" if d.get("aarpaar") else ""))
    out += [f"- {k['naam']}, in this order: {' → '.join(k['hisse'])}" for k in b.get("kram") or []]
    out += [f"- {a} stands above {c}" for a, c in b.get("upar") or []]
    if b.get("daayan") or b.get("baayan"):
        right, left = ("left", "right") if b.get("nazar") == "saamne" else ("right", "left")
        out.append(f"- seen from the {'front' if b.get('nazar') == 'saamne' else 'back'}: {', '.join(b.get('daayan') or [])} on the {right} of the picture, "
                   f"{', '.join(b.get('baayan') or [])} on the {left}")
    return "\n".join(out)


def mere(given, worlds: list) -> list:
    """The structures a film needs: of those its heading's writer gave and those on the shelf, each that speaks of one of its
    worlds. An example's world asks for none."""
    sound = [b for b in ((given or {}).get("banavat") if isinstance(given, dict) else None) or [] if not jaanch(b)] + list(ghar())
    asked = [w for w in worlds or [] if not str(w.get("misaal_ka_mel") or "").strip()]
    wanted = {id(b) for w in asked for b in jaante(sound, w.get("jagahen") or [], MILE - 1)}
    return [b for b in sound if id(b) in wanted]


def film(maps: dict, forms, chhod=()) -> dict:
    """A film's maps held to the structures that speak of its worlds: {"dekha": relations looked at, "shak": [{"duniya", "tasveer",
    "cheez", "naam": the part most likely in the wrong place, "kya": [what is broken]}]}. A doubt, not a verdict: on 28 December
    2026 a true picture was doubted now and then, so the review looks at the picture before anything is changed. ``chhod``: worlds not
    to look at, an example's (a balloon in a bucket is named after the lumen and is not built like one)."""
    dekha, doubts, leave = 0, [], {key(w) for w in chhod}
    worlds = {w: x for w, x in ((maps or {}).get("worlds") or {}).items() if isinstance(x, dict) and key(w) not in leave}
    for b in forms or []:
        mine = {}
        for w, x in worlds.items():
            try:
                if len(tasveer(x, b)) >= MILE:
                    mine[w] = x
            except (TypeError, ValueError, IndexError, KeyError, AttributeError):
                continue                                                   # a map that cannot be read is told by the form's own checks
        way = disha(b, list(mine.values()))
        for w, x in mine.items():
            got = milao(b, x, way)
            dekha += got["dekha"]
            if got["galat"]:
                doubts.append({"duniya": w, "tasveer": str(x.get("picture") or ""), "cheez": b["cheez"],
                               "naam": shak(got["galat"])[0], "kya": list(dict.fromkeys(g["kya"] for g in got["galat"]))})
    return {"dekha": dekha, "shak": doubts}


def kahiye(doubt: dict) -> str:
    """One doubt for the review, which looks at the picture and decides."""
    return (f"{doubt['duniya']} (picture {doubt['tasveer'] or '?'}): {'; '.join(doubt['kya'])}. Look at that picture beside the structure in banavat.json: a point "
            f"read off wrongly ({doubt['naam']} first) is corrected in maps.json and film.json; a part drawn in the wrong place is said in review.md; "
            "a picture that is right stays")


# ---- questions, from the same data ---------------------------------------------------------------------------------------------
def sawaal(b: dict, dikhe=None) -> list:
    """What can be asked of a child who sees this picture, with the answer and what each wrong answer is: "where is it", "what
    comes next", "on which side". ``dikhe``: the parts in the picture. Nothing is written for a question by hand."""
    parts = {h["naam"]: h for h in b["hisse"]}
    here = [n for n in parts if dikhe is None or n in dikhe]
    why = lambda n: parts[n].get("kaam") or ""
    out = [{"tarah": "kahan", "poocho": n, "jawab": [n], "galat": {m: why(m) for m in here if m != n}} for n in here]
    for k in b.get("kram") or []:
        way = [n for n in k["hisse"] if n in here]
        out += [{"tarah": "agla", "poocho": a, "raasta": k["naam"], "jawab": [c], "galat": {m: ("yeh isse pehle aata hai" if way.index(m) < i else "yeh aur aage hai") for m in way if m not in (a, c)}} for i, (a, c) in enumerate(zip(way, way[1:]))]
    for d in b.get("deewar") or []:
        for side, other in (("ek", "doosri"), ("doosri", "ek")):
            for n in d[side]:
                pair = [m for m in d[side] if m in here and m != n], [m for m in d[other] if m in here]
                if n in here and all(pair):
                    out.append({"tarah": "saath", "poocho": n, "deewar": d["hissa"], "jawab": pair[0], "galat": {m: f"{d['hissa']} beech mein hai" for m in pair[1]}})
    return out
