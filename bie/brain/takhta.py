"""What is written on a board in the picture is written there: the chain's own steps, in chalk, one after another (31 December 2026, NIYAM TG-142).

Why. "Ab unhone kadam-dar-kadam poora raasta khoj nikala", before a scientist's empty blackboard. The form asks for just what the learner should see ("board par molecule ek-ek karke likhe jaayein; board par teer molecule se molecule chale"), and the film drew a line from
the scientist's face to nowhere (11.7.2 a, looked at on 31 December 2026). A board in a laboratory, a class or a detective's room is where a way that has been found is written down, and BIE knows that way: it is the heading's own chain.

``likho`` goes through the film's painted places. Where a line's form has something written on a board that the picture has, the stops of the chain are written there: a round as a round, a way as a row, each name and the arrow to the next on its own word of the line.
Nothing is asked of an AI; no subject is known here."""
from __future__ import annotations

import math
import re

BOARD = re.compile(r"(?i)\b(?:board|blackboard|whiteboard|takht\w*|slate|shyampat\w*)\b")
LIKHA = re.compile(r"(?i)\b(?:board|blackboard|whiteboard|takht\w*|slate|shyampat\w*)\s+par\b[^;.]*\b(?:likh\w*|ban\w*|ubh\w*|utar\w*|khinch\w*|jud\w*)")
KRAM = re.compile(r"(?i)\b(?:molecules?|cheezein|cheezen|naam|kadam|padaav|raasta|chakkar|cycle|steps?|hisse)\b")      # what is written is the way's own stops, and not a formula or a word
SABSE = 6                                       # more stops than this are not read off a board in a line
AAGE = "· · ·"                                  # a stop that the voice has not named yet: the way goes by it, and its name is told when its line comes


def _point(p) -> list | None:
    p = p[0] if isinstance(p, list) and p and isinstance(p[0], list) else p
    return [float(p[0]), float(p[1])] if isinstance(p, (list, tuple)) and len(p) == 2 and all(isinstance(x, (int, float)) for x in p) else None


def jagah(world: dict) -> list | None:
    """[x0, y0, x1, y1]: the part of the picture's board that is written on: its own outline, or the points that the picture's map has on it."""
    for name, a in (world.get("areas") or {}).items():
        poly = a.get("poly") if isinstance(a, dict) else a
        if BOARD.search(str(name)) and poly and len(poly) > 2:
            xs, ys = [p[0] for p in poly], [p[1] for p in poly]
            return [min(xs) + .12 * (max(xs) - min(xs)), min(ys) + .12 * (max(ys) - min(ys)), max(xs) - .12 * (max(xs) - min(xs)), max(ys) - .12 * (max(ys) - min(ys))]
    pts = [q for name, p in (world.get("at") or {}).items() if BOARD.search(str(name)) and (q := _point(p))]
    if not pts:
        return None
    x0, x1, y = min(p[0] for p in pts), max(p[0] for p in pts), sum(p[1] for p in pts) / len(pts)
    if x1 - x0 < 24:
        x0, x1 = (x0 + x1) / 2 - 18, (x0 + x1) / 2 + 18
    return [max(4, x0), max(6, y - 13), min(96, x1), min(74, y + 7)]


def raasta(plan: dict) -> tuple:
    """([for each stop of this heading's own chain, in order, the names it has in the slip], is it a round)."""
    from . import ghatna_kahani as gk
    from .ghatna_khel import ek_ling
    from .saancha import ghatna
    for k in plan.get("khel") or []:
        slip = k.get("parchi") or {}
        if not slip.get("hisse") or k.get("gina") or k.get("pehle"):
            continue
        p = ek_ling(slip)
        model = ghatna.se_parchi(p)
        ring = gk.gol(model)
        way = ring[:-1] if ring else max((gk.aage_ka(model, ["@" + ghatna._todo(key)[1]]) for h in model["hisse"] for key in h["deta"]), key=len, default=[])
        things = list(dict.fromkeys(ghatna._todo(x)[0] for x in way if "@" in x))
        if 2 <= len(things) <= SABSE:
            return [[str(n) for n in (c, (p["cheez"].get(c) or {}).get("naam"), (p["cheez"].get(c) or {}).get("nishan")) if n] for c in things], bool(ring)
    return [], False


def suna(plan: dict, lines: list, n: int) -> str:
    """All that the voice has said by the end of this film's n-th line: this film's lines, and before them what the heading's earlier films said."""
    here = [str(x.get("roman") or "") for x in lines[:n]]
    md = str(plan.get("lines_md") or "")
    at = md.find(here[0]) if here else -1
    return ((md[:at] if at > 0 else "") + "\n" + "\n".join(here)).lower()


def naam_do(stops: list, said: str) -> list:
    """The name of each stop as the voice has said it; ``AAGE`` for one that it has not named yet."""
    return [next((k for k in names if re.search(rf"(?<![\w-]){re.escape(k.lower())}(?![\w-])", said)), AAGE) for names in stops]


def rachna(names: list, box: list, gol: bool) -> tuple:
    """([where each name stands], [(from, to) of each arrow, clear of the names]) in the picture's percents."""
    x0, y0, x1, y1 = box
    cx, cy, n = (x0 + x1) / 2, (y0 + y1) / 2, len(names)
    if gol and n > 2:                               # clockwise, a long name in the middle at the top, where it has room; else the first
        top = max(range(n), key=lambda i: len(names[i]) if len(names[i]) > 8 else 0)
        at = [[cx + (x1 - x0) / 2 * .8 * math.sin(2 * math.pi * (i - top) / n), cy - (y1 - y0) / 2 * math.cos(2 * math.pi * (i - top) / n)] for i in range(n)]
    else:
        at = [[x0 + (x1 - x0) * (i + .5) / n, cy] for i in range(n)]
    half = [(.62 * len(str(s)) + 1.2, 3.4) for s in names]
    teer = []
    for i, j in [(i, i + 1) for i in range(n - 1)] + ([(n - 1, 0)] if gol else []):
        a, b = at[i], at[j]
        d = (b[0] - a[0], b[1] - a[1])
        cut = lambda h: min(h[0] / abs(d[0]) if d[0] else 9, h[1] / abs(d[1]) if d[1] else 9)      # where the way leaves the box of a name
        u, v = cut(half[i]), 1 - cut(half[j])
        if v - u < .12:
            u, v = .5 - .06, .5 + .06
        teer.append(([a[0] + d[0] * u, a[1] + d[1] * u], [a[0] + d[0] * v, a[1] + d[1] * v]))
    return at, teer


def likho(film: dict, plan: dict, maps: dict, chhaya: dict) -> list:
    """Writes the chain on the boards of the film's painted places; [what was written: {"line", "board", "names"}]. ``plan``: ``dhaara_shot``'s (its ``khel``, and ``pal``: what the form wants seen, word by word)."""
    from .chhaya_film import sk
    every = [s for shot in film.get("shots") or [] for s in shot.get("sentences") or []]
    rows, n, out, chain = {int(r.get("n") or 0): r for r in chhaya.get("lines") or []}, 0, [], None
    for shot in film.get("shots") or []:
        world = (maps.get("worlds") or {}).get(str(shot.get("place") or "")) or {}
        for s in shot.get("sentences") or []:
            n += 1
            moments = (plan.get("pal") or {}).get(str(n)) or [{"shabd": (rows.get(n) or {}).get("shabd"), "dikhe": (rows.get(n) or {}).get("dekhna")}]
            m = next((m for m in moments if (got := LIKHA.search(str(m.get("dikhe") or ""))) and KRAM.search(got.group())), None)
            box = jagah(world) if m and "ghatna" not in shot else None
            if not box:
                continue
            chain = chain or raasta(plan)
            names, gol = naam_do(chain[0], suna(plan, every, n)), chain[1]
            words = re.findall(r"[^\s,;:.?!]+", str(s.get("roman") or ""))
            first = str(m.get("shabd") or "").split()
            start = next((i for i, w in enumerate(words) if first and w.lower() == first[0].strip(",;:.?!").lower()), 0)
            left = [w for i, w in enumerate(words) if i >= start and words.index(w) == i] or words[-1:]      # the voice's second is looked up by the word: each is taken once
            if not left or sum(x != AAGE for x in names) < 2:
                continue
            left = left[:max(1, math.ceil(.7 * len(left)))]      # it stands there whole for the last of the line
            at, teer = rachna(names, box, gol)
            new = []
            for i, name in enumerate(names):
                new.append(sk(f"takhta{n}n{i}", "text", [at[i]], "chalk", "", name))
                if i < len(teer):
                    new.append(sk(f"takhta{n}t{i}", "arrow", list(teer[i]), "chalk", "", hand=True))
            for i, x in enumerate(new):
                x["on"] = left[min(len(left) - 1, i * len(left) // len(new))]
            s["sketch"] = [x for x in s.get("sketch") or [] if not (x.get("kind") in ("line", "arrow") and x.get("style") == "road" and x.get("id") == f"raah{n}")] + new
            out.append({"line": n, "board": [round(v, 1) for v in box], "names": names})
    return out
