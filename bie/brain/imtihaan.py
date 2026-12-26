"""Imtihaan: the film reviewer's fixes as questions that BIE's film form must pass, offline (padav 5, NIYAM TG-5).

Every fix the AI reviewer made to a code-written film form (cf5r, cf5s, cf5t) becomes a question with one or more
checks, written from the reviewer's own words ("the magnifier sat on the middle scientist's face"): the check looks
at a film form and the world maps of its pictures and says pass or fail with a reason. A question passed by the
reviewed form and failed by the code form is one more thing BIE's code still leaves to the reviewer; the share the code
passes is padav 5's measure (check 1: 18 of cf5t's questions, check 2: 85%).

Questions live in ``bie/brain/imtihaan_sawaal/<run>.json`` (schema ``bie.imtihaan/1``):

    {"id": "cf5t-L12", "line": 12, "kism": "naksha", "why": "<the reviewer's words>",
     "checks": [{"kind": "clear_of", "what": ["lens"], "of": ["faces"]}]}

``kism`` is what the code needs to answer it: ``niyam`` (a form rule from the chhaya), ``naksha`` (where things are in
the picture: faces, painted things, clear space), ``geometry`` (the frame alone: the subtitle band, words over words),
``samajh`` (a science judgement), ``map`` (the fix was a wrong point in the world map; not scored, since the run keeps
only the reviewed map) or ``takraar`` (a fix that contradicts another run's reviewer on the same line; not scored, and
counted as the reviewers' own disagreement). Every coordinate is a percent of the frame, x from the left, y from the top.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

SCHEMA = "bie.imtihaan/1"
HERE = Path(__file__).resolve().parent / "imtihaan_sawaal"
BAND = 86.0                      # the subtitle band: nothing the learner must see goes below this line
FACE = 7.0                       # a face, as a circle of this radius round the map's face point
SCORED = ("niyam", "naksha", "geometry", "samajh")


# ---- reading a film form -------------------------------------------------------------------------------------------

def re_words(text: str) -> list[str]:
    """The words of a text, lower case, letters and digits only (Devanagari kept)."""
    import re
    return re.findall(r"[0-9a-zऀ-ॿ⁺₀-₉]+", str(text or "").lower())


def lines_of(film: dict) -> list[tuple[int, dict, dict]]:
    """(line number from 1, shot, sentence) for every line of the film, in order."""
    out, n = [], 0
    for shot in film.get("shots") or []:
        for sentence in shot.get("sentences") or []:
            n += 1
            out.append((n, shot, sentence))
    return out


def world_of(maps: dict, shot: dict) -> dict:
    worlds = (maps or {}).get("worlds") or {}
    return worlds.get(shot.get("place") or "") or {}


def at(world: dict, name: str):
    """A named point of a world map: exact, then without case, then the only key that starts with the name."""
    points = world.get("at") or {}
    if name in points:
        return points[name]
    low = {k.lower(): v for k, v in points.items()}
    if name.lower() in low:
        return low[name.lower()]
    starts = [v for k, v in points.items() if k.lower().startswith(name.lower())]
    return starts[0] if len(starts) == 1 else None


def _pt(p):
    """A point from [x, y], or the first point of a list of points."""
    if isinstance(p, (list, tuple)) and p and isinstance(p[0], (list, tuple)):
        p = p[0]
    return (float(p[0]), float(p[1])) if isinstance(p, (list, tuple)) and len(p) >= 2 else None


def _poly(p):
    if isinstance(p, (list, tuple)) and p and isinstance(p[0], (list, tuple)):
        return [(float(q[0]), float(q[1])) for q in p if len(q) >= 2]
    one = _pt(p)
    return [one] if one else []


def shown_sketches(film: dict, n: int) -> list[dict]:
    """The sketches on screen during line n: drawn on lines of its shot up to n and not taken away before n ends."""
    rows = lines_of(film)
    shot = rows[n - 1][1]
    live: dict[str, list[dict]] = {}             # one id may name several drawings (an arrow and its "?")
    for k, sh, s in rows:
        if sh is not shot or k > n:
            continue
        for gone in s.get("unsketch") or []:
            live.pop(gone.get("id") if isinstance(gone, dict) else gone, None)
        for x in s.get("sketch") or []:
            live.setdefault(x.get("id") or f"{k}-{len(live)}", []).append(dict(x, _line=k))
    return [x for group in live.values() for x in group]


def shown_words(film: dict, n: int) -> list[dict]:
    """The big screen words standing during line n (shown or split, not yet gone or joined away)."""
    rows = lines_of(film)
    shot = rows[n - 1][1]
    live: dict[str, dict] = {}
    for k, sh, s in rows:
        if sh is not shot or k > n:
            continue
        for w in s.get("words") or []:
            do = w.get("do")
            if do in ("gone",):
                live.pop(w.get("text"), None)
            else:
                live[w.get("text")] = dict(w, _line=k)
    return list(live.values())


# ---- shapes ---------------------------------------------------------------------------------------------------------

def text_box(cx: float, cy: float, text: str, big: bool = False) -> tuple[float, float, float, float]:
    """The box a text takes on screen, centred on its point: big screen words (the player's 4.6vw capitals) or a
    sketch's small written words."""
    w = (3.0 if big else 1.5) * len(text) + 2
    h = 9.0 if big else 4.5
    return (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)


def _dist_seg(p, a, b) -> float:
    ax, ay = a
    bx, by = b
    px, py = p
    dx, dy = bx - ax, by - ay
    if dx == dy == 0:
        return math.hypot(px - ax, py - ay)
    t = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
    return math.hypot(px - (ax + t * dx), py - (ay + t * dy))


def dist_poly(p, poly) -> float:
    if not poly:
        return math.inf
    if len(poly) == 1:
        return math.hypot(p[0] - poly[0][0], p[1] - poly[0][1])
    return min(_dist_seg(p, poly[i], poly[i + 1]) for i in range(len(poly) - 1))


def _samples(poly, step: float = 1.5):
    """Points every ``step`` along a polyline (a moving lens, an arrow), ends included."""
    if len(poly) < 2:
        return list(poly)
    out = []
    for i in range(len(poly) - 1):
        (ax, ay), (bx, by) = poly[i], poly[i + 1]
        k = max(1, int(math.hypot(bx - ax, by - ay) / step))
        out += [(ax + (bx - ax) * j / k, ay + (by - ay) * j / k) for j in range(k)]
    return out + [poly[-1]]


def _box_hits_circle(box, c, r) -> bool:
    x0, y0, x1, y1 = box
    nx, ny = min(max(c[0], x0), x1), min(max(c[1], y0), y1)
    return math.hypot(c[0] - nx, c[1] - ny) < r


def _boxes_meet(a, b) -> bool:
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def shapes_of(x: dict, big: bool = False) -> list:
    """What a sketch, word or pin covers: ("box", box) or ("pts", points)."""
    if "do" in x and "text" in x and "x" in x:                       # a big screen word
        if x.get("do") == "split" and x.get("parts"):
            return [("box", text_box(float(p.get("x", x["x"])), float(p.get("y", x["y"])), p.get("text", ""), True))
                    for p in x["parts"] if isinstance(p, dict)] or [("box", text_box(x["x"], x["y"], x["text"], True))]
        return [("box", text_box(float(x["x"]), float(x["y"]), x.get("text") or "", True))]
    if "label" in x and "x" in x:                                     # a pin: its label starts at the point
        w = 1.1 * len(x.get("label") or "") + 3
        return [("box", (float(x["x"]), float(x["y"]) - 2.5, float(x["x"]) + w, float(x["y"]) + 2.5))]
    kind = x.get("kind")
    poly = _poly(x.get("points") or [])
    if kind == "text":
        return [("box", text_box(poly[0][0], poly[0][1], x.get("text") or ""))] if poly else []
    if kind == "cloud" and len(poly) >= 2:
        (ax, ay), (bx, by) = poly[0], poly[1]
        return [("box", (min(ax, bx), min(ay, by), max(ax, bx), max(ay, by)))]
    if kind == "bubble" and len(poly) >= 2:
        cx, cy = poly[1]
        return [("box", text_box(cx, cy, x.get("text") or "", False))]
    if kind == "icon" and poly:
        r = 0.8 * float(x.get("size") or 4)
        return [("box", (poly[0][0] - r, poly[0][1] - r, poly[0][0] + r, poly[0][1] + r))]
    if kind == "ring" and len(poly) >= 2:
        r = math.hypot(poly[1][0] - poly[0][0], poly[1][1] - poly[0][1])
        return [("pts", [(poly[0][0] + r * math.cos(a / 8 * math.pi), poly[0][1] + r * math.sin(a / 8 * math.pi))
                         for a in range(16)])]
    return [("pts", _samples(poly))]


def _covers(shape, region) -> bool:
    kind, val = shape
    rkind, rval = region
    if kind == "box":
        if rkind == "circle":
            return _box_hits_circle(val, rval[0], rval[1])
        if rkind == "box":
            return _boxes_meet(val, rval)
        if rkind == "band":
            return val[3] > rval
    else:
        for p in val:
            if rkind == "circle" and math.hypot(p[0] - rval[0][0], p[1] - rval[0][1]) < rval[1]:
                return True
            if rkind == "box" and rval[0] <= p[0] <= rval[2] and rval[1] <= p[1] <= rval[3]:
                return True
            if rkind == "band" and p[1] > rval:
                return True
    return False


# ---- resolving names in a question -----------------------------------------------------------------------------------

def _elements(film: dict, n: int, what: list[str]) -> list[dict]:
    """The things a check looks at on line n. Names: a sketch kind ("lens", "cloud", "text", "arrow"...),
    "icon:x" / "icon:check", "words" (big screen words drawn or moved on this line), "pins", "sketch:<id>"."""
    s = lines_of(film)[n - 1][2]
    out = []
    for name in what:
        if name == "words":
            out += [w for w in s.get("words") or [] if w.get("do") != "gone"]
        elif name == "moves":
            out += [{"kind": "path", "points": m.get("points") or [], "text": m.get("what")} for m in s.get("moves") or []]
        elif name == "crowd":                                   # a side's crowd: a looping many (count 8 or more)
            out += [{"kind": "path", "points": m.get("points") or [], "text": m.get("what")} for m in s.get("moves") or []
                    if m.get("loop") and int(m.get("count") or 1) >= 8]
        elif name == "pins":
            out += list(s.get("pins") or [])
        elif name.startswith("icon:"):
            out += [x for x in s.get("sketch") or [] if x.get("kind") == "icon" and x.get("icon") == name[5:]]
        elif name.startswith("sketch:"):
            out += [x for x in shown_sketches(film, n) if x.get("id") == name[7:]]
        else:
            out += [x for x in s.get("sketch") or [] if x.get("kind") == name]
    return out


def _regions(film: dict, maps: dict, n: int, names: list, mine: list[dict]) -> list:
    """Regions a check keeps things off: "faces", "band", "part:<id>", "at:<name>[@r]", "text" (other written words
    on screen during the line), [x0, y0, x1, y1] (a literal box)."""
    _, shot, _ = lines_of(film)[n - 1]
    world = world_of(maps, shot)
    out = []
    for name in names:
        if isinstance(name, list) and len(name) == 4:
            out.append(("box", tuple(float(v) for v in name)))
        elif name == "faces":
            out += [("circle", (_pt(p["face"]), FACE)) for p in world.get("people") or [] if _pt(p.get("face"))]
        elif name == "band":
            out.append(("band", BAND))
        elif name.startswith("part:"):
            out += [("box", tuple(float(v) for v in p["box"])) for p in world.get("parts") or []
                    if p.get("id") == name[5:] and p.get("box")]
        elif name.startswith("at:"):
            label, _, r = name[3:].partition("@")
            p = at(world, label)
            if _pt(p):
                out.append(("circle", (_pt(p), float(r or 6))))
        elif name == "moves":                 # what moves during the line: its own trips and the shot's flows so far
            rows = lines_of(film)
            roads = [m for m in rows[n - 1][2].get("moves") or []]
            roads += [m for k, sh, t in rows[: n - 1] if sh is shot for m in t.get("moves") or [] if m.get("loop")]
            for m in roads:
                out += [("circle", (q, 2.5)) for q in _samples(_poly(m.get("points") or []), 2.0)]
        elif name == "text":
            ids = {id(m) for m in mine}
            for x in shown_sketches(film, n):
                if x.get("kind") == "text" and not any(x.get("id") == m.get("id") for m in mine if m.get("id")):
                    out += [("box", sh[1]) for sh in shapes_of(x) if sh[0] == "box"]
            for w in shown_words(film, n):
                if not any(w.get("text") == m.get("text") and m.get("do") for m in mine) and id(w) not in ids:
                    out += [("box", sh[1]) for sh in shapes_of(w) if sh[0] == "box"]
    return out


def _point(film: dict, maps: dict, n: int, ref):
    """A point (or polyline) a check measures against: [x, y], "at:<name>", "sketch:<id>" (its points), "part:<id>"
    (the centre of its box), "text:<words>" (a written text on screen), "icon:<name>|<name>" (icons drawn on the
    line), "mid:<ref>" (the middle of a polyline), or a list of these names (one polyline through them all)."""
    if isinstance(ref, list):
        if ref and all(isinstance(r, str) for r in ref):
            out = []
            for r in ref:
                out += _point(film, maps, n, r)
            return out
        return _poly(ref)
    _, shot, s = lines_of(film)[n - 1]
    world = world_of(maps, shot)
    if ref.startswith("mid:"):
        poly = _point(film, maps, n, ref[4:])
        if len(poly) < 2:
            return poly
        total = sum(math.hypot(poly[i + 1][0] - poly[i][0], poly[i + 1][1] - poly[i][1]) for i in range(len(poly) - 1))
        half = total / 2
        for i in range(len(poly) - 1):
            seg = math.hypot(poly[i + 1][0] - poly[i][0], poly[i + 1][1] - poly[i][1])
            if seg >= half and seg > 0:
                t = half / seg
                return [(poly[i][0] + t * (poly[i + 1][0] - poly[i][0]), poly[i][1] + t * (poly[i + 1][1] - poly[i][1]))]
            half -= seg
        return [poly[-1]]
    if ref.startswith("text:"):
        return [p for x in shown_sketches(film, n) if x.get("kind") == "text" and x.get("text") == ref[5:]
                for p in _poly(x.get("points") or [])[:1]]
    if ref.startswith("icon:"):
        names = set(ref[5:].split("|"))
        return [p for x in s.get("sketch") or [] if x.get("kind") == "icon" and x.get("icon") in names
                for p in _poly(x.get("points") or [])[:1]]
    if ref.startswith("at:"):
        return _poly(at(world, ref[3:]) or [])
    if ref.startswith("sketch:"):                # an id's drawing with a path (the arrow before its "?")
        found = [x for x in shown_sketches(film, n) if x.get("id") == ref[7:]]
        if not found:
            found = [x for k, sh, t in lines_of(film)[: n] for x in t.get("sketch") or [] if x.get("id") == ref[7:]]
        found.sort(key=lambda x: -len(x.get("points") or []))
        return _poly(found[0].get("points") or []) if found else []
    if ref.startswith("part:"):
        for p in world.get("parts") or []:
            if p.get("id") == ref[5:] and p.get("box"):
                b = p["box"]
                return [((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)]
    return []


def _anchor(x: dict):
    """Where a mark sits: its point (icons, sparkles, texts), a ring's centre, a word's place."""
    if "x" in x and "y" in x:
        return (float(x["x"]), float(x["y"]))
    return _pt(x.get("points") or [])


# ---- the checks ------------------------------------------------------------------------------------------------------

def _same(a, b) -> bool:
    """One thing under its written names: "H⁺" and "H+", "H₂O" and "H2O"."""
    def key(x):
        return str(x or "").lower().replace("⁺", "+").replace("₂", "2").replace("⁻", "-").replace(" ", "")
    return key(a) == key(b)


def _area(world: dict, name: str) -> list:
    """A named place's outline as BIE's eyes found it (the world map's "areas"), or []."""
    found = (world or {}).get("areas") or {}
    got = found.get(name) or next((v for k, v in found.items() if str(k).lower() == str(name).lower()), None)
    return _poly((got or {}).get("poly") or [])


def _in_area(poly, p) -> bool:
    """Whether a point lies inside an outline, or within 1 percent of its edge (the even-odd rule)."""
    x, y, inside = p[0], p[1], False
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i - 1], poly[i]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / ((y2 - y1) or 1e-9) + x1:
            inside = not inside
    return inside or dist_poly(p, poly) <= 1.0


def _inside(p, regions) -> bool:
    for kind, r in regions:
        if kind == "circle" and math.hypot(p[0] - r[0][0], p[1] - r[0][1]) <= r[1]:
            return True
        if kind == "box" and r[0] <= p[0] <= r[2] and r[1] <= p[1] <= r[3]:
            return True
    return False


def _events(s: dict, prev: dict | None) -> list[str]:
    """Everything that happens on a line, by its word: non-loop moves, meetings, part acts, sketches, words, new pins,
    effects, taken-away sketches."""
    out = []
    out += [f"move:{m.get('what')}" for m in s.get("moves") or [] if not m.get("loop")]
    out += [f"react:{r['outputs'][0].get('what') if r.get('outputs') else ''}" for r in s.get("reacts") or []]
    out += [f"act:{a.get('part')}" for a in s.get("acts") or []]
    out += [f"badlo:{b.get('thing')}" for b in s.get("badlo") or []]
    out += [f"sketch:{x.get('kind')}:{x.get('on', '')}" for x in s.get("sketch") or []]
    out += [f"word:{w.get('text')}:{w.get('do')}" for w in s.get("words") or []]
    old = {p.get("label") for p in (prev or {}).get("pins") or []}
    out += [f"pin:{p.get('label')}" for p in s.get("pins") or [] if p.get("label") not in old]
    return out


def check(film: dict, maps: dict, n: int, c: dict) -> tuple[bool, str]:
    """One check of a question on line n of a film form: (passed, why)."""
    rows = lines_of(film)
    if not 1 <= n <= len(rows):
        return False, f"no line {n}"
    _, shot, s = rows[n - 1]
    kind = c.get("kind")

    if kind == "kept":                       # a thing made on this line stays for the lines that point at it
        made = [r for r in s.get("reacts") or [] if any(o.get("what") == c["thing"] for o in r.get("outputs") or [])]
        if not made:
            return False, f"{c['thing']} is not made on this line"
        ok = all(float(r.get("leave", 1) or 0) == 0 for r in made)
        return ok, "it stays" if ok else f"{c['thing']} fades (leave {made[0].get('leave')})"

    if kind == "mark_on":                    # a mark sits on what it judges (within d of it), not elsewhere
        marks = _elements(film, n, c.get("what") or ["icon:x"])
        if not marks:
            return False, f"no {c.get('what') or 'icon:x'} on this line"
        target = _point(film, maps, n, c["on"])
        if not target:
            return False, f"target {c['on']} not found"
        far = [m for m in marks if dist_poly(_anchor(m), target) > float(c.get("within", 6))]
        if far:
            return False, f"mark at {_anchor(far[0])} is {dist_poly(_anchor(far[0]), target):.1f} from {c['on']}"
        for ref in c.get("not_on") or []:
            other = _point(film, maps, n, ref)
            near = [m for m in marks if other and dist_poly(_anchor(m), other) < float(c.get("away", 5))]
            if near:
                return False, f"mark at {_anchor(near[0])} sits on {ref}"
        return True, "on its target"

    if kind == "clear_of":                   # the named things keep off faces, parts, the band, other words
        mine = _elements(film, n, c["what"])
        if not mine and c.get("need", True):
            return False, f"no {c['what']} on this line"
        regions = _regions(film, maps, n, c["of"], mine)
        for x in mine:
            for shape in shapes_of(x):
                for region in regions:
                    if _covers(shape, region):
                        label = x.get("text") or x.get("label") or x.get("kind")
                        return False, f"{label} covers {region[0]} {region[1]}"
        return True, "clear"

    if kind == "path_clear":                 # an arrow's path keeps off the picture's named things (but its ends)
        arrows = _elements(film, n, c.get("what") or ["arrow"])
        if not arrows:
            return False, "no arrow on this line"
        world = world_of(maps, shot)
        skip = set(c.get("except") or [])
        only = c.get("only")                     # the things the fault was about (the carriers an arrow ended on)
        for a in arrows:
            poly = _poly(a.get("points") or [])
            for name, p in (world.get("at") or {}).items():
                if name in skip or (only and not any(name.lower().startswith(o.lower()) for o in only)):
                    continue
                for q in _poly(p):
                    if math.hypot(q[0] - poly[0][0], q[1] - poly[0][1]) < 4:      # where the arrow starts from
                        continue
                    if dist_poly(q, poly) < float(c.get("away", 5)):
                        return False, f"arrow runs over {name}"
        return True, "the arrows run through clear space"

    if kind == "alive":                      # the line gives the learner something to watch
        prev = rows[n - 2][2] if n > 1 and rows[n - 2][1] is shot else None
        ev = _events(s, prev)
        need = int(c.get("events", 1))
        return len(ev) >= need, f"{len(ev)} event(s), need {need}"

    if kind == "no_sketch":
        bad = [x for x in s.get("sketch") or [] if x.get("kind") == c["sketch"]]
        return not bad, f"a {c['sketch']} sketch is drawn" if bad else "none"

    if kind == "unsketch":                   # this line takes away a sketch of this kind
        gone = {u.get("id") if isinstance(u, dict) else u for u in s.get("unsketch") or []}
        kinds = {x.get("id"): x.get("kind") for k, sh, t in rows[: n] if sh is shot for x in t.get("sketch") or []}
        ok = any(kinds.get(g) == c["sketch"] for g in gone)
        return ok, f"the {c['sketch']} is taken away" if ok else f"the {c['sketch']} stays"

    if kind == "on_word":                    # something happens on its own word of the line
        word = c["word"].lower()
        found = []
        for x in s.get("sketch") or []:
            if c.get("sketch") in (None, x.get("kind"), f"icon:{x.get('icon')}") and (x.get("on") or "").lower().startswith(word):
                found.append(x)
        for w in s.get("words") or []:
            if c.get("sketch") in (None, "words") and (w.get("on") or "").lower().startswith(word):
                found.append(w)
        return bool(found), f"something on '{c['word']}'" if found else f"nothing on '{c['word']}'"

    if kind == "near":                       # a thing sits near another (a tick by the paper it judges)
        mine = _elements(film, n, c["what"])
        if not mine:
            return False, f"no {c['what']} on this line"
        target = _point(film, maps, n, c["to"])
        if not target:
            return False, f"{c['to']} not found"
        d = min(dist_poly(_anchor(x), target) for x in mine)
        return d <= float(c.get("within", 10)), f"{d:.1f} from {c['to']}"

    if kind == "on_drawn":                   # an arrow ends (or a mark sits) on something drawn on screen
        mine = _elements(film, n, c.get("what") or ["arrow"])
        if not mine:
            return False, f"no {c.get('what') or 'arrow'} on this line"
        drawn = []
        for x in shown_sketches(film, n):
            if x in mine or any(x.get("id") == m.get("id") for m in mine):
                continue
            drawn += _poly(x.get("points") or [])
        for m in s.get("moves") or []:
            drawn += _poly(m.get("points") or [])
        for r in s.get("reacts") or []:
            drawn += [p for p in [_pt(r.get("at"))] if p]
        drawn += [(float(p["x"]), float(p["y"])) for p in s.get("pins") or []]
        for x in mine:
            tip = _poly(x.get("points") or [])[-1] if c.get("end", True) and x.get("kind") in ("arrow", "line") else _anchor(x)
            if not drawn or min(math.hypot(tip[0] - q[0], tip[1] - q[1]) for q in drawn) > float(c.get("within", 5)):
                return False, f"{x.get('kind')} at {tip} points at nothing drawn"
        return True, "on something drawn"

    if kind == "size":                       # a single trip is big enough to be seen beside the flow
        moved = [m for m in s.get("moves") or [] if m.get("what") == c["thing"] and not m.get("loop")]
        if not moved:
            return False, f"no single {c['thing']} trip"
        many = sum(int(m.get("count") or 1) for m in moved) >= int(c.get("or_count", 99))   # several, side by side
        ok = many or all(float(m.get("size") or 0) >= float(c["min"]) for m in moved)
        return ok, f"size {moved[0].get('size')}, {len(moved)} trip(s)"

    if kind == "trip":                       # the thing goes once (one run), not as a repeating stream like the flow
        moved = [m for m in s.get("moves") or [] if m.get("what") == c["thing"] and not m.get("loop")]
        ok = bool(moved) and all(int(m.get("count") or 1) == 1 for m in moved)
        return ok, "one trip" if ok else "no single trip within the line"

    if kind == "new":                        # the line does not only redraw what an earlier line of the shot drew
        seen = set()
        for k, sh, t in rows[: n - 1]:
            if sh is shot:
                seen |= {(x.get("kind"), x.get("text"), json.dumps(x.get("points"))) for x in t.get("sketch") or []}
        mine = {(x.get("kind"), x.get("text"), json.dumps(x.get("points"))) for x in s.get("sketch") or []}
        fresh = [x for x in mine if x not in seen]
        others = [m for m in s.get("moves") or [] if not m.get("loop")] + list(s.get("reacts") or []) + list(s.get("acts") or []) \
            + list(s.get("badlo") or [])
        ok = bool(fresh) or bool(others)
        return ok, "something new" if ok else "only a repeat of an earlier drawing"

    if kind == "move_from":                  # a move starts where the line says (grains leaving her hand)
        moved = [m for m in s.get("moves") or [] if m.get("what") == c["thing"] and not m.get("loop")]
        if not moved:
            return False, f"no {c['thing']} move"
        start = _point(film, maps, n, c["from"])
        d = math.hypot(moved[0]["points"][0][0] - start[0][0], moved[0]["points"][0][1] - start[0][1]) if start else math.inf
        return d <= float(c.get("within", 8)), f"starts {d:.1f} from {c['from']}"

    if kind == "has":                        # a sketch of this kind (an icon of this name) is drawn, on a word if given
        got = [x for x in s.get("sketch") or [] if x.get("kind") == c["sketch"] and (not c.get("icon") or x.get("icon") == c["icon"])
               and (not c.get("word") or (x.get("on") or "").lower().startswith(c["word"].lower()))]
        return bool(got), f"a {c['sketch']} is drawn" if got else f"no {c.get('icon') or c['sketch']}" + (f" on '{c['word']}'" if c.get("word") else "")

    if kind == "any_of":                     # one of several ways the reviewer's fix may be met
        notes = [check(film, maps, n, sub) for sub in c.get("checks") or []]
        ok = any(r[0] for r in notes)
        return ok, "met" if ok else "; ".join(r[1] for r in notes)

    if kind == "no_pin":                     # nothing pinned on this line (things written on the thing instead)
        return not s.get("pins"), "no pin" if not s.get("pins") else f"pin {s['pins'][0].get('label')}"

    if kind == "no_repeat_pin":              # no name pinned again that the line before already pinned
        prev = rows[n - 2][2] if n > 1 and rows[n - 2][1] is shot else {}
        old = {p.get("label") for p in prev.get("pins") or []}
        again = [p.get("label") for p in s.get("pins") or [] if p.get("label") in old and not p.get("card")]
        return not again, f"pinned again: {again}" if again else "nothing pinned again"

    if kind == "sound":                      # the line's sounds: one it must have, ones it must not
        kinds = [x.get("kind") for x in s.get("sounds") or []]
        if c.get("has") and c["has"] not in kinds:
            return False, f"no {c['has']} sound ({kinds})"
        bad = [k for k in kinds if k in (c.get("not") or [])]
        return not bad, f"a {bad[0]} sound" if bad else "sounds fit"

    if kind == "inputs_off":                 # a meeting's inputs do not start on a painted copy of themselves
        regions = _regions(film, maps, n, c["of"], [])
        for r in s.get("reacts") or []:
            for i in r.get("inputs") or []:
                p = _pt(i.get("from"))
                if p and any(rg[0] == "circle" and math.hypot(p[0] - rg[1][0][0], p[1] - rg[1][0][1]) < float(c.get("by", 5))
                             for rg in regions):
                    return False, f"{i.get('what')} starts on {c['of']} at {p}"
        return True, "the inputs come from clear space"

    if kind == "no_move":                    # no single trip of this thing on the line (a flip-book carries it)
        moved = [m for m in s.get("moves") or [] if m.get("what") == c["thing"] and not m.get("loop")
                 and float(m.get("size") or 0) < float(c.get("unless_size", 99))]
        return not moved, f"a {c['thing']} moves" if moved else f"no small {c['thing']} trip"

    if kind == "move_ends_off":              # the thing's trip stops short of a place (the electron never reaches ADP)
        moved = [m for m in s.get("moves") or [] if m.get("what") == c["thing"] and not m.get("loop")]
        target = _point(film, maps, n, c["of"])
        bad = [m for m in moved if target and math.hypot(m["points"][-1][0] - target[0][0], m["points"][-1][1] - target[0][1]) < float(c.get("by", 8))]
        return not bad, f"{c['thing']} reaches {c['of']}" if bad else "stops short"

    if kind == "voices_fit":                 # every bubble speaks in the voice of the face it comes from, never a guess
        world = world_of(maps, shot)
        known = [(tuple(f["at"]), f["voice"]) for f in c.get("faces") or []] + \
                [(tuple(p["face"]), p["voice"]) for p in world.get("people") or [] if p.get("face") and p.get("voice")]
        bubbles = [x for x in s.get("sketch") or [] if x.get("kind") == "bubble"]
        voices = [v.get("who") for v in s.get("voices") or []]
        kind_of = lambda v: "woman" if str(v).startswith("woman") else "man"
        for b, v in zip(bubbles, voices):
            m = _pt(b.get("points") or [])
            near = min(known, key=lambda kv: math.hypot(kv[0][0] - m[0], kv[0][1] - m[1]), default=None)
            if not near or math.hypot(near[0][0] - m[0], near[0][1] - m[1]) > 9:
                return False, f"'{b.get('text')}' from a face whose voice is not known: {v} is a guess"
            if kind_of(near[1]) != kind_of(v):
                return False, f"'{b.get('text')}' from a {near[1]}'s face in a {v} voice"
        return bool(bubbles), "every voice fits its face" if bubbles else "no bubble"

    if kind == "voices":                     # each spoken bubble in a voice that fits its face
        got = [v.get("who") for v in s.get("voices") or []]
        want = c["who"]
        ok = len(got) >= len(want) and all(g in w for g, w in zip(got, want))
        return ok, f"voices {got}"

    if kind in ("no_effect", "has_effect"):
        types = [e.get("type") for e in s.get("effects") or []]
        has = c["type"] in types
        return (not has, f"a {c['type']} effect" if has else f"no {c['type']}") if kind == "no_effect" else \
            (has, f"{c['type']} shown" if has else f"no {c['type']}")

    if kind == "act":                        # a cut part acts
        ok = any(a.get("part") == c["part"] and (not c.get("do") or a.get("do") == c["do"]) for a in s.get("acts") or [])
        return ok, f"{c['part']} {c.get('do', '')}" if ok else f"no act of {c['part']}"

    if kind == "no_text":                    # a word that belongs to another line is not written here
        bad = [x for x in s.get("sketch") or [] if x.get("kind") == "text" and (x.get("text") or "").lower() == c["text"].lower()]
        return not bad, f"'{c['text']}' written" if bad else "not written"

    if kind == "named":                      # a word stands on screen, written or pinned (the two sides' names)
        words = [(x.get("text") or "") for x in s.get("sketch") or [] if x.get("kind") == "text"] + \
                [(p.get("label") or "") for p in s.get("pins") or []]
        missing = [w for w in c["words"] if not any(w.lower() in x.lower() for x in words)]
        return not missing, f"not named: {missing}" if missing else "named"

    if kind == "no_loop":                    # no second background flow given on this line (the first lives on)
        loops = [m for m in s.get("moves") or [] if m.get("loop") and (not c.get("thing") or m.get("what") == c["thing"])]
        return not loops, f"a {loops[0].get('what')} flow given again" if loops else "no flow given again"

    if kind == "no_act":                     # no cut part moves (a flip-book's painted twin would stay behind)
        bad = [a for a in s.get("acts") or [] if a.get("do") not in ("glow",)]
        return not bad, f"{bad[0].get('part')} {bad[0].get('do')}" if bad else "no part moves"

    if kind == "came":                       # where a meeting's input came from, in the corner inset
        got = [i.get("came") for r in s.get("reacts") or [] for i in r.get("inputs") or []]
        bad = [g for g in got if any(w in (g or "") for w in c.get("not") or [])]
        return bool(got) and not bad, f"came {got}"

    if kind == "gather":                     # several of a thing arrive and stay inside a place (H⁺ jama in the lumen)
        region = _regions(film, maps, n, [c["into"]], [])
        if not region:
            return False, f"{c['into']} not on the map"
        moved = [m for m in s.get("moves") or [] if _same(m.get("what"), c["thing"]) and not m.get("loop")]
        inside = sum(int(m.get("count") or 1) for m in moved
                     if _poly(m.get("points") or []) and _inside(_poly(m["points"])[-1], region))
        return inside >= int(c.get("min", 3)), f"{inside} {c['thing']} end inside {c['into']}"

    if kind == "beads":                      # an amount is counted on screen (beads), not only said
        groups = (s.get("count") or {}).get("groups") or []
        total = sum(int(g.get("n") or 0) for g in groups)
        ok = total >= int(c.get("min", 1)) and len(groups) >= int(c.get("groups", 1))
        return ok, f"{total} beads in {len(groups)} group(s)"

    if kind == "marks":                      # each named place carries a mark during the line, numbered when asked
        shown = shown_sketches(film, n)
        within = float(c.get("within", 8))
        for k, ref in enumerate(c["at"], 1):
            target = _point(film, maps, n, ref)
            if not target:
                return False, f"{ref} not on the map"
            q = target[0]
            near = [x for x in shown if x.get("kind") in ("ring", "sparkle") and _anchor(x)
                    and math.hypot(_anchor(x)[0] - q[0], _anchor(x)[1] - q[1]) <= within]
            if not near:
                return False, f"no mark on {ref}"
            if c.get("numbered") and not [x for x in shown if x.get("kind") == "text" and str(x.get("text")).strip() == str(k)
                                          and math.hypot(_anchor(x)[0] - q[0], _anchor(x)[1] - q[1]) <= within + 6]:
                return False, f"no number {k} by {ref}"
        return True, f"{len(c['at'])} places marked"

    if kind == "cross_on":                   # a wrong road is drawn from A to B and crossed, never a ✕ on nothing
        a, b = _point(film, maps, n, c["from"]), _point(film, maps, n, c["to"])
        if not a or not b:
            return False, "a place is not on the map"
        w = float(c.get("within", 10))
        roads = [_poly(x.get("points") or []) for x in shown_sketches(film, n) if x.get("kind") == "arrow"]
        roads = [r for r in roads if len(r) >= 2 and math.hypot(r[0][0] - a[0][0], r[0][1] - a[0][1]) <= w
                 and math.hypot(r[-1][0] - b[0][0], r[-1][1] - b[0][1]) <= w]
        if not roads:
            return False, f"no arrow from {c['from']} to {c['to']}"
        crosses = [x for x in shown_sketches(film, n) if x.get("kind") == "icon" and x.get("icon") == "x"]
        ok = any(dist_poly(_anchor(x), r) <= 6 for x in crosses for r in roads)
        return ok, "the road is crossed" if ok else "the road is not crossed"

    if kind == "stale":                      # nothing of an earlier line stands on that this line does not speak of
        said = (s.get("roman") or "").lower()
        old_words = [w.get("text") for w in shown_words(film, n) if w.get("_line", n) < n
                     and str(w.get("text") or "").lower() not in said]
        old_rings = [x.get("id") for x in shown_sketches(film, n) if x.get("kind") == "ring" and x.get("_line", n) < n
                     and not str(x.get("id") or "").startswith("jagah")]
        ok = not old_words and not old_rings
        return ok, "nothing stale" if ok else f"still standing: {old_words + old_rings}"

    if kind == "react_size":                 # a meeting on the line is drawn big enough to see (Navin: H₂O too small)
        reacts = s.get("reacts") or []
        if not reacts:
            return False, "no meeting on this line"
        small = [r for r in reacts if float(r.get("size") or 0) < float(c["min"])]
        return not small, f"sizes {[r.get('size') for r in reacts]}"

    if kind == "has_any":
        got = [x for x in s.get("sketch") or [] if x.get("kind") in c["sketch"]]
        return bool(got), f"a {got[0]['kind']}" if got else f"none of {c['sketch']}"

    # -- job k7 (11.6.3b again, 9 December 2026): Claude's line-by-line review, Navin's 3 of 10 ---------------------------
    if kind == "hush":                       # the shot's running flow pauses on this line (a question, a word, another thing)
        return bool(s.get("hush")), "the flow pauses" if s.get("hush") else "the flow runs on"

    if kind == "plays":                      # the shot's running flow is seen on this line (it speaks of what flows)
        return not s.get("hush"), "the flow plays" if not s.get("hush") else "the flow is paused"

    if kind == "ends_in":                    # the thing's trips end inside a place's area as the eyes found it
        world = world_of(maps, lines_of(film)[n - 1][1])
        poly = _area(world, c["area"])
        if len(poly) < 3:
            return False, f"no area for {c['area']}"
        moved = [m for m in s.get("moves") or [] if _same(m.get("what"), c["thing"]) and not m.get("loop")
                 and _poly(m.get("points") or [])]
        # what ends in another place the same line fills is that place's, not a miss here (job k13, L14)
        others = [op for op in (_area(world, a) for a in c.get("with") or []) if len(op) >= 3]
        moved = [m for m in moved if _in_area(poly, _poly(m["points"])[-1])
                 or not any(_in_area(op, _poly(m["points"])[-1]) for op in others)]
        inside = sum(1 for m in moved if _in_area(poly, _poly(m["points"])[-1]))
        # what a meeting makes there gathers there too ("paani toot kar H⁺ lumen mein aayein": job b1, L15)
        made = [_pt(o.get("to")) for r in s.get("reacts") or [] for o in r.get("outputs") or []
                if _same(o.get("what"), c["thing"]) and _pt(o.get("to"))]
        inside += sum(1 for q in made if _in_area(poly, q))
        total = len(moved) + len(made)
        return inside >= int(c.get("min", 1)) and inside >= total - int(c.get("leave_out", 0)), \
            f"{inside} of {total} {c['thing']} end inside {c['area']}"

    if kind == "react_in":                   # a meeting and what it makes stay inside a place's area
        world = world_of(maps, lines_of(film)[n - 1][1])
        poly = _area(world, c["area"])
        reacts = s.get("reacts") or []
        if len(poly) < 3 or not reacts:
            return False, f"no area for {c['area']}" if len(poly) < 3 else "no meeting on this line"
        spots = [_pt(r.get("at")) for r in reacts] + [_pt(o.get("to")) for r in reacts for o in r.get("outputs") or []]
        out = [q for q in spots if q and not _in_area(poly, q)]
        return not out, f"{len(out)} of {len(spots)} outside {c['area']}"

    if kind == "lit":                        # a place is lit as a whole (its outline from the eyes), not marked at a point
        world = world_of(maps, lines_of(film)[n - 1][1])
        poly = _area(world, c["area"])
        lit = [x for x in s.get("sketch") or [] if x.get("kind") == "area" and len(x.get("points") or []) >= 3]
        if len(poly) < 3:
            return False, f"no area for {c['area']}"
        ok = any(sum(1 for q in _poly(x["points"]) if dist_poly(q, poly) <= 2.5) >= 0.8 * len(x["points"]) for x in lit)
        return ok, f"{c['area']} lit" if ok else f"{c['area']} not lit"

    if kind == "falls_on":                   # light comes from above onto a place, never away from it
        target = _point(film, maps, n, c["to"])
        lights = [_poly(m.get("points") or []) for m in s.get("moves") or [] if m.get("what") == "light"]
        if not target or not lights:
            return False, "no light or no place"
        ok = any(len(L) >= 2 and L[0][1] < L[-1][1] and math.hypot(L[-1][0] - target[0][0], L[-1][1] - target[0][1]) <= 8
                 for L in lights)
        return ok, "light falls on it" if ok else "light does not fall on it"

    if kind == "text_in":                    # a word is written on the picture inside a place's area (INTER in the band)
        world = world_of(maps, lines_of(film)[n - 1][1])
        poly = _area(world, c["area"])
        got = [_pt(x.get("points")) for x in s.get("sketch") or [] if x.get("kind") == "text" and x.get("text") == c["text"]]
        ok = len(poly) >= 3 and any(q and dist_poly(q, poly) <= float(c.get("within", 3)) or (q and _in_area(poly, q)) for q in got)
        return ok, f"{c['text']} in {c['area']}" if ok else f"{c['text']} not in {c['area']}"

    if kind == "rides":                      # a word rides on a moving thing (it goes where the thing goes)
        ok = any(_same(m.get("what"), c["thing"]) and str(m.get("label") or "") == c["text"] for m in s.get("moves") or [])
        return ok, f"{c['text']} rides on {c['thing']}" if ok else f"{c['text']} does not ride on {c['thing']}"

    if kind == "on_mover":                   # a word is written by where the line's mover ends
        moved = [_poly(m.get("points") or [])[-1] for m in s.get("moves") or [] if _same(m.get("what"), c["thing"])
                 and not m.get("loop") and _poly(m.get("points") or [])]
        got = [_pt(x.get("points")) for x in s.get("sketch") or [] if x.get("kind") == "text" and x.get("text") == c["text"]]
        d = min((math.hypot(q[0] - e[0], q[1] - e[1]) for q in got if q for e in moved), default=999)
        return d <= float(c.get("within", 14)), f"{d:.1f} from the {c['thing']}"

    if kind == "shows":                      # a word the chhaya asks for is on screen in any form: written, pinned, a big
        # word, a word riding a mover, a person's spoken bubble or the board; a sentence passes when half its words of
        # three letters or more are there, in any order (11.6.3a's golden said "kabhi nahi chhua" for "electron ne ADP ko
        # nahi chhua", "Mila hi nahi!" for "Nahi mila!")
        texts = [str(x.get("text") or "") for x in s.get("sketch") or []] + [str(p.get("label") or "") for p in s.get("pins") or []] + \
            [str(w.get("text") or "") for w in s.get("words") or [] if w.get("do") != "gone"] + \
            [str(m.get("label") or "") for m in s.get("moves") or []] + [str(v.get("text") or "") for v in s.get("voices") or []] + \
            [str((s.get("board") or {}).get("lit") or "")] + [str(a) for a in (s.get("board") or {}).get("add") or []] + \
            [str(x) for x in s.get("stage_texts") or []]        # what a manch shot's stage shows (bie/brain/manch.py)
        said = " ".join(texts).lower()
        word = str(c["word"]).lower()
        if word in said:
            return True, f"'{c['word']}' shown"
        parts = [w for w in re_words(word) if len(w) >= 3]
        have = [w for w in parts if w in re_words(said)]
        ok = bool(parts) and len(have) * 2 >= len(parts) and len(parts) >= 2
        return ok, f"'{c['word']}' shown in other words" if ok else f"'{c['word']}' not shown"

    if kind == "shrinks":                    # the picture goes small into a corner ("chhota hokar kinare jaaye")
        k = float((s.get("shrink") or {}).get("scale") or 1)
        return k < 1, f"shrinks to {k}" if k < 1 else "does not shrink"

    if kind == "close":                      # the camera comes close ("camera ... paas aaye")
        k = max([float((s.get("zoom") or {}).get("scale") or 1)] + [float(x.get("scale") or 1) for x in s.get("track") or []])
        return k >= float(c.get("scale", 1.25)), f"camera at {k:.2f}"

    if kind == "effect":                     # an effect of this type plays on the line (a water level that rises)
        got = [e for e in s.get("effects") or [] if e.get("type") == c["type"]]
        return bool(got), f"a {c['type']} effect" if got else f"no {c['type']} effect"

    if kind == "waits":                      # a question waits: the shot's flow pauses, or nothing new sets off
        moved = [m for m in s.get("moves") or [] if not m.get("loop")]
        ok = bool(s.get("hush")) or not moved
        return ok, "it waits" if ok else f"{moved[0].get('what')} sets off on a question"

    if kind == "table":                      # the shot shows the comparison's table
        shot = lines_of(film)[n - 1][1]
        rows = shot.get("table") or []
        ok = bool(rows) and bool((shot.get("split") or {}).get("left"))
        return ok, f"{len(rows)} table row(s)"

    if kind == "crowd_in":                   # a milling crowd stands inside a place's area
        world = world_of(maps, lines_of(film)[n - 1][1])
        poly = _area(world, c["area"])
        ok = len(poly) >= 3 and any(m.get("loop") and int(m.get("count") or 1) >= 6 and _poly(m.get("points") or [])
                                    and all(_in_area(poly, q) for q in _poly(m["points"])) for m in s.get("moves") or [])
        return ok, f"a crowd in {c['area']}" if ok else f"no crowd in {c['area']}"

    if kind == "arrow_into":                 # an arrow ends inside a place's area (a side the line points to)
        world = world_of(maps, lines_of(film)[n - 1][1])
        poly = _area(world, c["area"])
        arrows = [_poly(x.get("points") or []) for x in s.get("sketch") or [] if x.get("kind") == "arrow"]
        ok = len(poly) >= 3 and any(len(a) >= 2 and _in_area(poly, a[-1]) for a in arrows)
        return ok, "the arrow points into it" if ok else "no arrow into it"

    return False, f"unknown check {kind}"


# ---- running an imtihaan ---------------------------------------------------------------------------------------------

def load(run: str) -> dict:
    data = json.loads((HERE / f"{run}.json").read_text(encoding="utf-8"))
    if data.get("schema") != SCHEMA:
        raise ValueError(f"{run}: not {SCHEMA}")
    return data


def ask(film: dict, maps: dict, questions: list[dict]) -> dict:
    """Every question on a film form: {"passed": [...ids], "failed": {id: why}, "by_kism": {kism: [passed, scored]},
    "score": [passed, scored]} (questions of kism "map" are run but not scored)."""
    passed, failed = [], {}
    by: dict[str, list[int]] = {}
    for q in questions:
        notes = [check(film, maps, int(q["line"]), c) for c in q.get("checks") or []]
        ok = bool(notes) and all(r[0] for r in notes)
        kism = q.get("kism", "niyam")
        tally = by.setdefault(kism, [0, 0])
        tally[1] += 1
        if ok:
            passed.append(q["id"])
            tally[0] += 1
        else:
            failed[q["id"]] = "; ".join(r[1] for r in notes if not r[0])
    scored = [by.get(k, [0, 0]) for k in SCORED]
    return {"passed": passed, "failed": failed, "by_kism": by,
            "score": [sum(t[0] for t in scored), sum(t[1] for t in scored)]}


def main(argv=None) -> int:
    """python -m bie.brain.imtihaan RUN FILM.json MAPS.json: ask a run's questions of a film form."""
    import sys
    args = list(sys.argv[1:] if argv is None else argv)
    if len(args) != 3:
        print(main.__doc__)
        return 2
    data = load(args[0])
    film = json.loads(Path(args[1]).read_text(encoding="utf-8"))
    maps = json.loads(Path(args[2]).read_text(encoding="utf-8"))
    res = ask(film, maps, data["questions"])
    print(json.dumps({"run": args[0], "score": res["score"], "by_kism": res["by_kism"]}, ensure_ascii=False))
    for qid, why in res["failed"].items():
        print("  FAIL", qid, "-", why)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
