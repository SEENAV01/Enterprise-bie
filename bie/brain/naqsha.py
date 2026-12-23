"""A picture that is a diagram (a flowchart, a map of a process, a drawn figure of blank boxes): each box's name stands in
its own box and stays, as in a book's figure or an exam's (rule N5; register 1.7 and 1.9).

BIE's figure pictures are drawn with their boxes blank and the eyes find where each named box is. Until 24 December 2026
code still showed such a picture as if it were a scene: a name was a word beside an arrow, or a pin near its box, and a
large molecule stood on the box it belonged to. In 12.6's figure film (6f) the names lay on one another for half the film
(28 of the screen faults of that one film). Here, for any subject's diagram:

- a name the line says is written inside its own box as the voice says it, and stays there to the picture's end;
- the arrow or word that carried that name goes, and the box itself lights;
- a molecule that only comes up on its own named box is not drawn over the name; one that travels goes small and leaves
  when its line ends.

Nothing here knows a chapter: which picture is a diagram is read from the picture's own prompt, and the boxes from its map.
"""
from __future__ import annotations

import re

from . import studio_film

DIAGRAM = re.compile(r"(?i)\b(flow ?chart|flow ?diagram|flat (?:2d |scientific |vector )*(?:diagram|flow)|schematic|block diagram|"
                     r"every box is blank|blank boxes|boxes and arrows)\b")
WIDE, TALL = (4.5, 30.0), (2.2, 12.0)        # a named box of a diagram, in percent of the frame's width and height
CHAR = 0.60                                  # a letter's width by its size
LETTERS = (1.35, 1.9)                        # the size of a name in a box, percent of the frame's width
SMALL = 6.5                                  # how wide a molecule travels on a diagram
SMALL_WORDS = {"and", "aur", "ya", "or", "the", "of"}


def is_diagram(shot: dict) -> bool:
    return bool(DIAGRAM.search(str((shot.get("visual") or {}).get("image_prompt") or "")))


def plain(name: str) -> str:
    """A place's name as its box would say it: "Simple sugars (glucose)" and "'Simple sugars' ka dabba" -> "Simple sugars"."""
    name = re.sub(r"\([^)]*\)", " ", str(name or "")).strip()
    name = re.sub(r"(?i)\s+k[aei]\s+(?:dabb?[aei]|box|khaana|khaane)\s*$", "", name)
    return re.sub(r"\s+", " ", name.strip(" '\"‘’“”")).strip()


def tokens(name: str) -> set:
    return studio_film._tokens(name) - SMALL_WORDS


def size_in(name: str, wide: float) -> float:
    """The letters' size that keeps a name inside its box, 0 when it would be too small to read."""
    size = min(LETTERS[1], wide / max(1.0, CHAR * len(name)))
    return round(size, 2) if size >= LETTERS[0] * 0.93 else 0.0


def boxes(world: dict) -> list:
    """[{"names": [...], "box": [x0, y0, x1, y1], "at": [x, y]}]: the diagram's named boxes, one entry a box however many
    names the map gives it."""
    out: list = []
    for name, places in (world.get("at") or {}).items():
        box = ((world.get("areas") or {}).get(name) or {}).get("box") or (world.get("boxes") or {}).get(name)
        at = places if places and not isinstance(places[0], (list, tuple)) else None
        if not box or not at or not (WIDE[0] <= box[2] - box[0] <= WIDE[1] and TALL[0] <= box[3] - box[1] <= TALL[1]):
            continue
        if not (box[0] - 1 <= at[0] <= box[2] + 1 and box[1] - 1.5 <= at[1] <= box[3] + 1.5) or (box[1] + box[3]) / 2 > 82:
            continue                                    # its middle is off it, or under the subtitle
        same = next((b for b in out if all(abs(p - q) <= 1.6 for p, q in zip(b["box"], box))), None)
        if same:
            same["names"].append(str(name))
            # the map puts a name beside a box's own little picture ("Carbohydrates" right of the starch heap): its point is
            # the one furthest from the box's middle that still leaves the name room
            if abs(at[0] - (box[0] + box[2]) / 2) > abs(same["at"][0] - (box[0] + box[2]) / 2) and plain(name) in same["said_as"]:
                same["at"] = [float(at[0]), (box[1] + box[3]) / 2]
        else:
            same = {"names": [str(name)], "box": [float(v) for v in box], "at": [float(at[0]), (box[1] + box[3]) / 2], "said_as": set()}
            out.append(same)
        same["said_as"].add(plain(name))
    # a small box inside another is a thing drawn in it (the starch heap in the carbohydrates' tile), not a box of its own
    inside = lambda a, b: a is not b and b[0] - 1 <= a[0] and a[2] <= b[2] + 1 and b[1] - 1 <= a[1] and a[3] <= b[3] + 1
    out = [b for b in out if not any(inside(b["box"], c["box"]) for c in out if c is not b)]
    for b in out:                                # how far a name may run over its box's ends: half way to the next box
        y0, y1 = b["box"][1], b["box"][3]
        row = [c["box"] for c in out if c is not b and c["box"][1] < y1 and c["box"][3] > y0]
        left = max([c[2] for c in row if c[2] <= b["box"][0] + 0.5] + [2.0])
        right = min([c[0] for c in row if c[0] >= b["box"][2] - 0.5] + [98.0])
        b["room"] = b["box"][2] - b["box"][0] + min(9.0, max(0.0, min(b["box"][0] - left, right - b["box"][2])))
    return out


def _fit(name: str, b: dict, over: bool) -> tuple:
    """(x, size) of a name in its box: at the map's own point when it fits there, else in the box's middle; ``over``: it may
    run a little over its box's ends where nothing stands beside it."""
    x0, _, x1, _ = b["box"]
    here = 2 * min(b["at"][0] - x0, x1 - b["at"][0]) - 0.8
    size = size_in(name, here) if here > 3 else 0.0
    if size:
        return b["at"][0], size
    held = size_in(name, (x1 - x0) * 1.06)
    return (x0 + x1) / 2, held or (LETTERS[0] if over and CHAR * LETTERS[0] * len(name) <= b.get("room", 0) else 0.0)


def _label(b: dict, asked: str, said: set) -> tuple:
    """(name, x, size) for a box: what the writer asked for on this line when it fits, else the longest of the box's own
    names that the line says and that fits."""
    names = [asked] if asked else []
    for n in b["names"]:
        for half in re.split(r"\s*=\s*", plain(n)):
            if half and tokens(half) and tokens(half) <= said:
                names.append(half)
    for over in (False, True):
        for n in [names[0]] * bool(asked) + sorted(names[bool(asked):], key=lambda n: -len(n)):
            for part in ([n] if "=" not in n else [] if over else [n] + re.split(r"\s*=\s*", n)):
                x, size = _fit(part, b, over)
                if size:
                    return part, x, size
    return "", 0.0, 0.0


def write_names(shots: list, world_of) -> int:
    """Every diagram's names in its boxes; returns how many were written."""
    done, kept = 0, {}
    for shot in shots:
        if shot.get("aside") or not is_diagram(shot):
            continue
        world = world_of(shot) or {}
        found = boxes(world)
        if not found:
            continue
        cleared: set = set()                                             # the arrows and words the box names took the place of
        named = kept.setdefault(str(shot.get("place") or ""), {})       # a box named once keeps its name on this picture
        rows = shot.get("sentences") or []
        if named and rows:                                              # a later shot of the same picture starts with them
            rows[0]["pins"] = [dict(p, kept=True) for p in named.values()] + list(rows[0].get("pins") or [])
        for k, s in enumerate(shot.get("sentences") or []):
            said = studio_film._tokens(s.get("roman") or "")
            asked: dict = {}

            passing: list = []

            def ask(text: str, point=None) -> bool:
                """Whether a word of the line, or what its arrow points into, is written in a box instead: its own box (or
                boxes) is found and holds it. A longer form the box cannot hold ("Dihydroxyacetone phosphate = DHAP")
                passes beside it on its line, and the box keeps the short one."""
                parts = [p for p in re.split(r"(?i)\s+(?:and|aur|&)\s+|\s*,\s+(?!\d)", str(text or "")) if tokens(p)]
                got = []
                for part in parts:
                    t = tokens(part)
                    i = next((i for i, b in enumerate(found) if any(t == tokens(h) for n in b["names"] for h in [plain(n)] + plain(n).split("="))), None)
                    if i is None:
                        i = next((i for i, b in enumerate(found) if any(t <= tokens(n) for n in b["names"])), None)
                    got.append((i, part))
                if len(parts) == 1 and got[0][0] is None and point is not None:
                    i = next((i for i, b in enumerate(found) if b["box"][0] <= point[0] <= b["box"][2] and b["box"][1] - 1 <= point[1] <= b["box"][3] + 1), None)
                    got = [(i, parts[0])] if i is not None and t & {w for n in found[i]["names"] for w in tokens(n)} else [(None, "")]
                if not got or any(i is None or not (i in named or _label(found[i], part, said)[0]) for i, part in got):
                    return False
                for i, part in got:
                    asked.setdefault(i, part)
                    held = (named.get(i) or {}).get("label") or _label(found[i], part, said)[0]
                    if tokens(part) - tokens(held):
                        passing.append({"label": part, "x": round(found[i]["at"][0], 1), "y": round(found[i]["at"][1], 1), "passing": True})
                return True
            s["pins"] = [p for p in s.get("pins") or [] if p.get("kept") or p.get("bubble") or not ask(p.get("label"))]
            tips = {x.get("id"): (x.get("points") or [None])[-1] for x in s.get("sketch") or [] if x.get("kind") == "arrow"}
            gone = {x.get("id") for x in s.get("sketch") or [] if x.get("kind") == "text" and ask(x.get("text"), tips.get(x.get("id")))}
            s["sketch"] = [x for x in s.get("sketch") or [] if x.get("id") not in gone or x.get("kind") not in ("text", "arrow")]
            s["words"] = [w for w in s.get("words") or [] if w.get("do") != "show" or not ask(w.get("text"))]
            for i, b in enumerate(found):
                if i in asked or any(tokens(h) and tokens(h) <= said for n in b["names"] for h in plain(n).split("=")):
                    lit = _light(s, k, i, b, world)
                    if i in named:
                        continue
                    name, x, size = _label(b, asked.get(i, ""), said)
                    if name:
                        named[i] = {"label": name, "x": round(x, 1), "y": round(b["at"][1], 1), "boxed": size}
                        done += 1
                        s["pins"].append(dict(named[i]))
                        s["sketch"] += lit
                        if lit and k + 1 < len(rows):                   # the box is lit for its own line
                            rows[k + 1].setdefault("unsketch", []).append({"id": lit[0]["id"], "how": "fade", "on": ""})
            s["pins"] += [p for n, p in enumerate(passing) if p["label"] not in [q["label"] for q in passing[:n]]]
            cleared |= gone
            s["unsketch"] = [u for u in s.get("unsketch") or [] if u.get("id") not in cleared]
            cleared -= {x.get("id") for x in s["sketch"]}
            _keep_clear(s, [found[i]["box"] for i in named])
            _to_their_boxes(s, found)
            _count_aside(s, [b["box"] for b in found], world)
            _words_aside(s, [b["box"] for b in found], world)
    return done


def _light(s: dict, k: int, i: int, b: dict, world: dict) -> list:
    """The box lit as its name comes, unless the line lights it already."""
    if any(x.get("kind") == "area" for x in s.get("sketch") or []):
        return []
    poly = next((((world.get("areas") or {}).get(n) or {}).get("poly") for n in b["names"]
                 if len(((world.get("areas") or {}).get(n) or {}).get("poly") or []) >= 3), None)
    if not poly:
        return []
    return [{"id": f"areab{k}-{i}", "kind": "area", "points": [list(p) for p in poly], "style": "gold", "text": "", "screen": False,
             "on": next(iter(re.findall(r"\w+", plain(b["names"][0]))), ""), "hand": False}]


def _count_aside(s: dict, held: list, world: dict) -> None:
    """A line's count stands on the diagram's empty ground, not on a box."""
    count = s.get("count") or {}
    if not count.get("groups"):
        return
    wide = max(1.2 * len(str(g.get("label") or "")) + 3 * int(g.get("n") or 1) ** 0.5 + 4 for g in count["groups"]) / 2

    def free(x: float, y: float) -> bool:
        return wide < x < 100 - wide and 6 < y < 78 and not any(
            x - wide < b[2] and b[0] < x + wide and y - 4 < b[3] and b[1] < y + 4 for b in held)
    if free(float(count.get("x") or 50), float(count.get("y") or 50)):
        return
    spots = [p for p in world.get("clear") or [] if len(p) == 2] + [[x, y] for x in (88, 12, 78, 22) for y in (30, 44, 60, 72, 16)]
    at = next((p for p in spots if free(float(p[0]), float(p[1]))), None)
    if at:
        count["x"], count["y"] = float(at[0]), float(at[1])
    else:
        count["groups"] = []


def _words_aside(s: dict, held: list, world: dict) -> None:
    """A word written on a line (an arrow's note, a term, a big count) stands on the diagram's empty ground, as near to
    where it was as there is room, never on a box or on another such word."""
    from .chhaya_film import big_half
    taken = [list(b) for b in held]
    count = s.get("count") or {}
    if count.get("groups"):
        taken.append([float(count["x"]) - 9, float(count["y"]) - 3, float(count["x"]) + 9, float(count["y"]) + 3])

    def place(x: float, y: float, half: float, tall: float):
        def free(px: float, py: float) -> bool:
            return half + 1 < px < 99 - half and 4 + tall < py < 79 - tall and not any(
                px - half < b[2] and b[0] < px + half and py - tall < b[3] and b[1] < py + tall for b in taken)
        spots = [(x, y)] + sorted(((px, py) for px in range(6, 96, 3) for py in range(6, 78, 3)),
                                  key=lambda p: (p[0] - x) ** 2 + (1.4 * (p[1] - y)) ** 2)
        return next((p for p in spots if free(*p)), None)
    for x in s.get("sketch") or []:
        if x.get("kind") == "text" and x.get("points") and not x.get("keep"):
            half = 0.65 * len(str(x.get("text") or "")) + 1
            at = place(float(x["points"][0][0]), float(x["points"][0][1]), half, 2.6)
            if at:
                x["points"] = [[round(float(at[0]), 1), round(float(at[1]), 1)]]
                taken.append([at[0] - half, at[1] - 2.6, at[0] + half, at[1] + 2.6])
    for w in s.get("words") or []:
        if w.get("do") in ("show", "count", "split") and isinstance(w.get("x"), (int, float)):
            half = big_half(w)
            at = place(float(w["x"]), float(w.get("y") or 14), half, 4.2)
            if at:
                w["x"], w["y"] = round(float(at[0]), 1), round(float(at[1]), 1)
                taken.append([at[0] - half, at[1] - 4.2, at[0] + half, at[1] + 4.2])


def _to_their_boxes(s: dict, found: list) -> None:
    """On a diagram what breaks or joins goes between the boxes that name it: each molecule of a meeting starts from or goes
    to just under its own box, several of one kind as one with its number ("3 × Fatty acid")."""
    from .chhaya_film import body

    def own(what: str):
        names = [what] + [str(n) for n in studio_film.said_names(what)]
        return next((b for b in found if any(tokens(h) and any(tokens(h) == tokens(n) for n in names)
                                             for m in b["names"] for h in [plain(m)] + plain(m).split("="))), None)
    for r in s.get("reacts") or []:
        for side, end in (("inputs", "from"), ("outputs", "to")):
            kinds: dict = {}
            for x in r.get(side) or []:
                what = str(x.get("what") or "")
                if what in kinds and body(what)[0] and isinstance(kinds[what].get("n") or 1, int) and isinstance(x.get("n") or 1, int):
                    kinds[what]["n"] = int(kinds[what].get("n") or 1) + int(x.get("n") or 1)
                    continue
                kinds.setdefault(what, x)
                b = own(what)
                if b:
                    x[end] = [round(b["at"][0], 1), round(min(78.0, b["box"][3] + 3.5), 1)]
            r[side] = list({id(x): x for x in kinds.values()}.values())


def _keep_clear(s: dict, held: list) -> None:
    """No large molecule stands on a name: one that only comes up on its box is left out, one that travels goes small and
    leaves with its line."""
    def on(p) -> bool:
        return any(b[0] - 1 <= p[0] <= b[2] + 1 and b[1] - 2 <= p[1] <= b[3] + 2 for b in held)
    from .chhaya_film import body
    keep = []
    for m in s.get("moves") or []:
        w, pts = body(m.get("what"))[0], m.get("points") or []
        if m.get("loop") or not w or len(pts) < 2:
            keep.append(m)
            continue
        if on(pts[-1]) and ((pts[-1][0] - pts[0][0]) ** 2 + (0.5625 * (pts[-1][1] - pts[0][1])) ** 2) ** 0.5 < 9 and not m.get("gino"):
            continue
        if not m.get("gino"):
            m["size"] = round(min(float(m.get("size") or 1.0), SMALL / w), 2)
        if m.get("stay"):
            m["till"] = 0
        keep.append(m)
    s["moves"] = keep
    for r in s.get("reacts") or []:
        items = [x for x in (r.get("inputs") or []) + (r.get("outputs") or []) if body(x.get("what"))[0]]
        if items:
            r["size"] = round(min([float(r.get("size") or 1.0)] + [1.3 * SMALL / body(x["what"])[0] for x in items]), 2)
        for x in items:
            x.pop("size", None)
        for x in r.get("outputs") or []:
            x["till"] = 0
