"""Boxes that lead to one another: a cause and what comes of it, a step and the next, a kind and its kinds (1 January 2027; NIYAM TG-218).

"Water stress do raaston se rokta hai: band stomata se CO₂ kam, murjhaayi patti se sateh kam; dono se photosynthesis kam" was four boxes on a dark board, one under another, each coming and going with its own line, and not one arrow between them: who watched
without the voice could tell of none of them what it did to which. Here a world that is made of boxes stands as one picture for all its lines: whoever causes is at the left, what comes of it at the right, those of one rank one under the other; a box that has come
stays, for the next line builds on it; and the arrow from one to another grows on the word that says so.

Which box leads to which the form tells by an arrow of its own (card ``naap.kadi``: "se", "tak"); a form written before there was that card says it in its words ("water stress se pehli shaakh", "shaakh ka teer photosynthesis tak"), and those are read. No subject is
known here."""
from __future__ import annotations

import math
import re

from . import vastu

DABBA, KADI = "naap.dabba", "naap.kadi"
HIGH, UPAR, NEECHE = vastu.HIGH, 0.10, 0.80      # the part of the picture's height that is theirs: the question is above, the subtitles are below
SAB = re.compile(r"(?i)\b(?:dono|donon|teeno\w*|chaaro\w*|paancho\w*|saari|sab|sabhi|har)\b|\b(?:do|teen|chaar|paanch)\s+(?:shaakh\w*|raast\w*|teer\w*)")
SHAAKH = re.compile(r"(?i)\b(?:shaakh\w*|raasta|raaste|raaston|teer\w*|kadi\w*|lakeer\w*|nikl\w*|nikal\w*)\b")
TAK = r"(?:\s+\w+){0,2}?\s+(?:tak|par|ko|ki\s+taraf|mein\s+jaa?y?e)\b"


def _naam(x: dict) -> list:
    """What a box is called by: its own word, and its name in the list without "dabba"."""
    own = [str((x.get("maan") or {}).get("naam") or ""), re.sub(r"(?i)\s*\b(?:ka|ki|wala|wali)?\s*(?:dabba|khaana|box|card)\b", "", str(x["naam"]))]
    return [w.strip().lower() for w in own if len(w.strip()) > 1]


def _kaun(text: str, boxes: list) -> list:
    """[(where it is named, where that ends, the box's name)] in the order of the words; the longest name that fits wins."""
    low, out = text.lower(), []
    for x in boxes:
        for w in sorted(set(_naam(x)), key=len, reverse=True):
            out += [(m.start(), m.end(), x["naam"]) for m in re.finditer(rf"(?<!\w){re.escape(w)}(?!\w)", low)]
    out.sort(key=lambda q: (q[0], -q[1]))
    kept: list = []
    for q in out:
        if not kept or q[0] >= kept[-1][1]:
            kept.append(q)
    return kept


def _dabba(w, boxes: list) -> str:
    """The box that an arrow names, by its name in the list or by its word."""
    return next((x["naam"] for x in boxes if x["naam"] == w), "") or next((x["naam"] for x in boxes if str(w or "").strip().lower() in _naam(x)), "")


def kadiyan(rows: list, things: list) -> dict:
    """{line: [(from, to, the word)]}: which box leads to which, and where it is said. Told by the form's own arrows, else read from its words."""
    boxes, arrows = [x for x in things if x.get("card") == DABBA], {x["naam"]: x for x in things if x.get("card") == KADI}
    known, out, sab_ka = [], {}, []
    at = lambda w: _dabba(w, boxes)
    if arrows:
        for r in rows:
            for p in r.get("pal") or []:
                a = arrows.get(p.get("cheez"))
                if a and at(a["maan"].get("se")) and at(a["maan"].get("tak")):
                    out.setdefault(int(r["n"]), []).append((at(a["maan"]["se"]), at(a["maan"]["tak"]), str(p.get("shabd") or "")))
        return out

    def jodo(n, a, b, word):
        if a and b and a != b:
            known.append((a, b)) if (a, b) not in known else None
            if (a, b) not in [q[:2] for q in out.get(n, [])]:
                out.setdefault(n, []).append((a, b, word))
    jad = ""                                                             # the box from which the branches go
    for r in rows:
        n, before = int(r["n"]), []
        for p in r.get("pal") or []:
            text, me, word = str(p.get("dikhe") or ""), str(p.get("cheez") or ""), str(p.get("shabd") or "")
            said = _kaun(text, boxes)
            if me in [x["naam"] for x in boxes] and SHAAKH.search(text):
                se = next((b for s, e, b in said if re.match(r"(?i)\s+se\b", text[e:])), "")
                tak = next((b for s, e, b in said if re.match(rf"(?i)(?:{TAK})", text[e:]) and b != se), "")
                if tak:                                                      # "shaakh ka teer photosynthesis kam tak": from the one just spoken of, or from all of them
                    for a in ([se] if se else list(dict.fromkeys(before)) if SAB.search(text) else [me] if me != tak else before[-1:]):
                        jodo(n, a, tak, word)
                elif se and SAB.search(text):                                # "water stress se do shaakhein": to all that are known, now or later
                    jad = se
                    sab_ka.append((n, se, word))
                elif se or jad and re.search(r"(?i)\bshaakh|\braast", text) and me != jad:      # "water stress se pehli shaakh: ...", and then "doosri shaakh ..."
                    jad = se or jad
                    others = [b for s, e, b in said if b != jad]
                    jodo(n, jad, me if me != jad else (others or [""])[0], word)
            before.append(me) if me in [x["naam"] for x in boxes] else None
    for n, a, word in sab_ka:
        ends = {b for _, b in known}
        for b in [q for p, q in known if p == a] or [x["naam"] for x in boxes if x["naam"] != a and x["naam"] not in {t for s, t in known if s != a} and not (len(boxes) > 3 and x["naam"] == boxes[-1]["naam"] and x["naam"] not in ends)]:
            jodo(n, a, b, word)
    return dict(sorted(out.items()))


def taraf(names: list, links: list) -> list:
    """The boxes in ranks, the causes first: each as far along as the longest way to it. [] when they go round in a ring."""
    rank = {n: 0 for n in names}
    for _ in names:
        for a, b in links:
            rank[b] = max(rank[b], rank[a] + 1)
    if any(rank[b] <= rank[a] for a, b in links):
        return []
    out: list = [[] for _ in range(max(rank.values()) + 1)]
    for n in names:
        out[rank[n]].append(n)
    return [x for x in out if x]


def khadi(boxes: list, links: list, chitra=()) -> list:
    """The boxes' names in the order in which the notes tell of their picture, when they tell it from above down ("Upar water stress; baayein shaakh: band stomata ...; daayein shaakh: wilt ...; dono neeche photosynthesis kam"): a learner draws the picture in his
    notebook as the notes say, and so it stands in the film and on the page. [] when they say nothing of it, or when the ranks are too many to stand one under another."""
    ranks = taraf([x["naam"] for x in boxes], links)
    if not 1 < len(ranks) < 4:
        return []
    for text in chitra:
        said = list(dict.fromkeys(w for _, _, w in _kaun(str(text), boxes)))
        if len(said) > 1 and re.match(r"(?i)\W*(?:sabse\s+)?upar\b", str(text)) and re.search(r"(?i)\b(?:neeche|baayein|baayin|daayein|daayin)\b", str(text)) and said[0] in ranks[0]:
            return said
    return []


def chakkar(names: list, links: list) -> list:
    """The longest way round that leads back to where it began, from the box that is first in the list: [] when none does."""
    to: dict = {}
    for a, b in links:
        to.setdefault(a, []).append(b)
    best: list = []
    for first in names:
        ways = [[first]]
        while ways:
            way = ways.pop()
            for b in to.get(way[-1]) or []:
                if b == first and len(way) > max(1, len(best)):
                    best = way
                elif b not in way and len(ways) < 2000:
                    ways.append([*way, b])
    k = min((best.index(n) for n in names if n in best), key=lambda i: names.index(best[i]), default=0)
    return best[k:] + best[:k]


ANDAR = (20.0, 8.0)                               # how wide and high a box within a ring is: the ring leaves no more room


def andar(names: list, links: list) -> list:
    """What only leads to a ring or from it, one or two boxes: they stand within it. [] when there is no ring, or too many lie outside it."""
    ring = chakkar(names, links) if not taraf(names, links) else []
    out = [n for n in names if n not in ring]
    return out if len(ring) > 2 and len(out) < 3 else []


def jagah(names: list, links: list, upar_se: list = (), chitra: bool = False) -> tuple:
    """({box: (x, y) in percent}, how wide each is, how high): ranks from left to right; a ring where they lead back to the first, and what only leads to it or from it stands within the ring. ``chitra``: small pictures stand in them, and they are as high as there is room."""
    ranks = taraf(names, links)
    if ranks and upar_se:                                                # ranks from above down, each from left to right as they are told
        most, high = max(len(r) for r in ranks), 9.5 if not chitra else min(17.0, round(((NEECHE - UPAR) * HIGH + 5) / len(ranks) - 5, 1))
        wide, step = min(34.0, round(94 / most - 5, 1)), (NEECHE - UPAR) * 100 - high / HIGH * 100
        at = lambda n: upar_se.index(n) if n in upar_se else len(upar_se)
        return {n: (round(3 + 94 * (k + .5) / len(r), 2), round(UPAR * 100 + high / HIGH * 50 + i * step / (len(ranks) - 1), 2)) for i, r in enumerate(ranks) for k, n in enumerate(sorted(r, key=at))}, wide, high
    if ranks:
        wide = min(25.0, round((94 - 7.5 * (len(ranks) - 1)) / len(ranks), 1))
        most = max(len(r) for r in ranks)
        high = min(19.0 if chitra else 13.0, round((NEECHE - UPAR) * HIGH / most - 2.4, 1))
        gap = (94 - wide * len(ranks)) / max(1, len(ranks) - 1)
        gap = min(gap, 14.0)
        left = (100 - wide * len(ranks) - gap * (len(ranks) - 1)) / 2
        mid, part = (UPAR + NEECHE) / 2 * 100, (NEECHE - UPAR) * 100
        return {n: (round(left + wide / 2 + i * (wide + gap), 2), round(mid + (k - (len(r) - 1) / 2) * part / max(2, most), 2)) for i, r in enumerate(ranks) for k, n in enumerate(r)}, wide, high
    within = andar(names, links)
    ring = chakkar(names, links) if within else []
    order, left = [ring[0] if within else names[0]], [n for n in (ring[1:] if within else names[1:])]
    while left:                                                          # round the ring, as the arrows lead
        nxt = next((b for a, b in links if a == order[-1] and b in left), left[0])
        order.append(nxt)
        left.remove(nxt)
    wide = min(24.0, round(118 / len(order), 1))
    at = {n: (round(50 + (48 - wide / 2) * math.sin(2 * math.pi * i / len(order)), 2), round(45 - 30 * math.cos(2 * math.pi * i / len(order)), 2)) for i, n in enumerate(order)}
    return {**at, **{n: (50, round(42 + (k - (len(within) - 1) / 2) * 17, 2)) for k, n in enumerate(within)}}, wide, 11.0


def _kinara(a: tuple, b: tuple, wide: float, high: float, door: float = 0.9) -> tuple:
    """Where the straight line from one box's middle to another's leaves the first, in the card's units: (x, y)."""
    dx, dy = b[0] - a[0], (b[1] - a[1]) * HIGH / 100
    k = min((wide / 2 + door) / abs(dx) if dx else 99, (high / 2 + door) / abs(dy) if dy else 99)
    return a[0] + dx * k, a[1] * HIGH / 100 + dy * k


def alag(things: list, rows: list) -> tuple:
    """(the things without the arrows between boxes, the lines without what these do): the rest of the world is laid first, as if they were not there."""
    arrows = {x["naam"] for x in things if x.get("card") == KADI}
    if not arrows:
        return things, rows
    return [x for x in things if x["naam"] not in arrows], [dict(r, pal=[p for p in r.get("pal") or [] if p.get("cheez") not in arrows]) for r in rows]


def chitra_lagao(spec: dict, chitra: dict) -> int:
    """A world of boxes laid by ``lagao`` laid once more with the small pictures that were drawn for them (``dabbe_chitra``), in place: how many boxes have one. ``chitra``: {a box's name in the list: its picture's name on the page}. Where each box stands is the same
    way as before (ranks, from above down, or a ring); only the room each has is another, and so its arrows."""
    things = spec.get("cheezein") or []
    boxes, arrows = [x for x in things if x.get("card") == DABBA], [x for x in things if x.get("card") == KADI]
    mine = {x["naam"] for x in boxes if chitra.get(x["naam"])}
    links = [(a, b) for x in arrows for a, b in [(_dabba(x["maan"].get("se"), boxes), _dabba(x["maan"].get("tak"), boxes))] if a and b]
    if not mine or not links or len(boxes) + len(arrows) < len(things):
        return 0
    names = [x["naam"] for x in boxes]
    was = {x["naam"]: (x["x"], x["y"]) for x in boxes}
    ranks = taraf(names, links)
    khada = len(ranks) > 1 and all(len({was[n][1] for n in r}) == 1 for r in ranks) and was[ranks[0][0]][1] < was[ranks[1][0]][1]
    at, wide, high = jagah(names, links, sorted(names, key=lambda n: (was[n][1], was[n][0])) if khada else [], chitra=True)
    within = andar(names, links)
    for x in boxes:
        m = x["maan"]
        m.update(chaudai=ANDAR[0] if x["naam"] in within else wide, unchai=ANDAR[1] if x["naam"] in within else high if x["naam"] in mine else min(high, 11.0))
        x.update(x=at[x["naam"]][0], y=at[x["naam"]][1])
        if x["naam"] in mine:
            m.update(chitra=chitra[x["naam"]], **({"neeche": f"{m.get('neeche') or ''} {m.pop('neeche2')}".strip()} if m.get("neeche2") else {}))
    hai = {x["naam"]: (x["maan"]["chaudai"], x["maan"]["unchai"]) for x in boxes}
    for x in arrows:
        a, b = _dabba(x["maan"].get("se"), boxes), _dabba(x["maan"].get("tak"), boxes)
        if a and b:
            yahan, kaisa = _teer(at[a], at[b], hai[a], hai[b])
            x.update(yahan)
            x["maan"].update(kaisa)
    return len(mine)


def _teer(a: tuple, b: tuple, one: tuple, other: tuple) -> tuple:
    """An arrow from one box's edge to another's: ({"x", "y"}, {"lamba", "disha"}). ``one``, ``other``: how wide and high the two are."""
    p, q = _kinara(a, b, *one), _kinara(b, a, *other)
    return ({"x": round(p[0], 2), "y": round(p[1] / HIGH * 100, 2)}, {"lamba": round(math.hypot(q[0] - p[0], q[1] - p[1]), 2), "disha": round(-math.degrees(math.atan2(q[1] - p[1], q[0] - p[0])), 2)})


def lagao(spec: dict, lines: dict, rows: list, kadiyon: list = (), chitra=()) -> set:
    """A world of boxes put in order, in place: its boxes stand where they belong on all its lines, its arrows are there and grow on their words, and what has come stays. Returns where an arrow was told of: {(line, word)}; nothing, and nothing changed, for a world of other things, or one in which nobody says
    that one box leads to another. ``kadiyon``: the form's own arrows (``alag`` took them out). ``chitra``: what the notes say of how the chapter's pictures are drawn (``khadi``)."""
    things = [*(spec.get("cheezein") or []), *kadiyon]
    boxes = [x for x in things if x.get("card") == DABBA]
    if len(boxes) < 2 or any(x.get("card") not in (DABBA, KADI) for x in things):
        return set()
    said = kadiyan(rows, things)
    links = list(dict.fromkeys(q[:2] for qs in said.values() for q in qs))
    if not links:
        return set()
    names = [x["naam"] for x in boxes]
    upar_se = khadi(boxes, links, chitra)
    at, wide, high = jagah(names, links, upar_se)
    within = andar(names, links)
    out = []
    for x in boxes:
        maan = {k: v for k, v in x["maan"].items() if k not in ("hat_x", "hat_y", "size", "chaudai", "unchai", "naam_w")}
        if upar_se and maan.get("neeche2"):                               # a wide box holds its smaller line in one
            maan["neeche"] = f"{maan.get('neeche') or ''} {maan.pop('neeche2')}".strip()
        small = vastu.lambai(str(maan.get("naam") or "")) * 0.6 * 2.0 > wide - 2.4      # a long word is written smaller, and its box says how long it is
        out.append({**x, "x": at[x["naam"]][0], "y": at[x["naam"]][1], "maan": {**maan, "size": 1, "chaudai": ANDAR[0] if x["naam"] in within else wide, "unchai": ANDAR[1] if x["naam"] in within else max(high, 11.0) if maan.get("neeche2") else min(high, 11.0), **({"naam_w": x["maan"]["naam_w"]} if x["maan"].get("naam_w") and small else {}), "dikhe": 0}})
    hai = {x["naam"]: (x["maan"]["chaudai"], x["maan"]["unchai"]) for x in out}
    given = {(_dabba(x["maan"].get("se"), boxes), _dabba(x["maan"].get("tak"), boxes)): x for x in things if x.get("card") == KADI}
    kadi = {}
    for a, b in links:
        yahan, kaisa = _teer(at[a], at[b], hai[a], hai[b])
        one = given.get((a, b)) or {"naam": f"{a} → {b}"[:60], "card": KADI, "maan": {}}
        kadi[a, b] = one["naam"]
        out.append({**{k: v for k, v in one.items() if k not in ("x", "y")}, **yahan, "maan": {**one["maan"], "se": a[:60], "tak": b[:60], **kaisa, "bana": 0, "dikhe": 0}})
    spec["cheezein"] = out
    shown, drawn = set(), set()
    for r in rows:
        n = int(r["n"])
        own, pals = lines.get(str(n)), r.get("pal") or []
        if own is None:
            continue
        gone = {p.get("cheez") for p in pals if p.get("kriya") == "mitna"}
        asked = {e.get("par") for e in own if e.get("likho") == "?" and e.get("par") in names}
        empty = {e["badlo"] for e in own if e.get("badlo") in asked and (e.get("maan") or {}).get("naam") == ""}
        own = [e if e.get("badlo") not in empty or "naam" not in (e.get("maan") or {}) else dict(e, maan={**e["maan"], "naam": "?"}) for e in own if not (e.get("likho") == "?" and e.get("par") in empty)]      # the empty box asks itself
        clean = []
        for e in own:
            if e.get("badlo") in kadi.values():
                continue
            if e.get("badlo") in names:
                maan = {k: v for k, v in (e.get("maan") or {}).items() if k not in ("hat_x", "hat_y", "size", "chaudai", "unchai", "naam_w")}
                if upar_se and maan.get("neeche2"):
                    maan.update(neeche=f"{maan.get('neeche') or ''} {maan['neeche2']}".strip(), neeche2="")
                if maan.get("dikhe") == 0 and e["badlo"] not in gone:          # it had gone to make room: there is room
                    maan.pop("dikhe")
                if maan.get("dikhe") == 1 and e["badlo"] in shown:
                    maan.pop("dikhe")
                if not maan:
                    continue
                e = dict(e, maan=maan)
                if maan.get("dikhe") == 1:
                    shown.add(e["badlo"])
                elif maan.get("dikhe") == 0:
                    shown.discard(e["badlo"])
            clean.append(e)
        more, here = [], [q for q in said.get(n, [])]
        for a, b, word in here:
            for c in (a, b):                                                     # "do raaston se rokta hai": the two it leads to are there with their arrows
                if c not in shown:
                    i = next((i for i, e in enumerate(clean) if e.get("shabd") == word), len(clean))
                    clean.insert(i, {"badlo": c, "maan": {"dikhe": 1}, "shabd": word})
                    shown.add(c)
            if (a, b) not in drawn:
                more.append({"badlo": kadi[a, b], "maan": {"dikhe": 1, "bana": 1}, "shabd": word})
                drawn.add((a, b))
            else:
                more.append({"badlo": kadi[a, b], "maan": {"roshan": 1}, "shabd": word})
        late = str((pals or [{}])[-1].get("shabd") or "")
        for a, b in links:                                                       # both stand there, and the arrow was told of on another line
            if (a, b) not in drawn and {a, b} <= shown and not any(q[:2] == (a, b) for k, qs in said.items() for q in qs if k > n):
                more.append({"badlo": kadi[a, b], "maan": {"dikhe": 1, "bana": 1}, "shabd": late})
                drawn.add((a, b))
        for k in [kadi[q] for q in drawn if not any(e["badlo"] == kadi[q] for e in more)]:
            if any((e.get("maan") or {}).get("roshan") == 1 for m in range(1, 2) for e in lines.get(str(n - m)) or [] if e.get("badlo") == k):
                more.insert(0, {"badlo": k, "maan": {"roshan": 0}, "shabd": str((pals or [{}])[0].get("shabd") or "")})
        lines[str(n)] = clean + more
    return {(n, word) for n, qs in said.items() for _, _, word in qs}


def shuru(lines: dict, things: list, texts: list) -> None:
    """A board on which nothing stands as its line begins has its first box from the line's first word; what comes out of it comes on its own word. "Paani ne photosynthesis ko CO₂ ke raaste roka" was three seconds of an empty blue board till "CO₂" (11.10.4 b line 24)."""
    shown = {x["naam"] for x in things if (x.get("maan") or {}).get("dikhe", 1)}
    for n in sorted(lines, key=int):
        comes = [e for e in lines[n] if "badlo" in e and "dikhe" in (e.get("maan") or {})]
        new = [e for e in comes if e["maan"]["dikhe"] and e["badlo"] not in shown]
        first = re.match(r"\W*([\w'-]+)", texts[int(n) - 1] if 0 < int(n) <= len(texts) else "")
        if not shown and first and len({e["badlo"] for e in new if "→" not in e["badlo"]}) > 1 and "→" not in new[0]["badlo"] and any(e["badlo"].startswith(f"{new[0]['badlo']} → ") for e in new):
            new[0]["shabd"] = first[1]
        for e in comes:
            (shown.add if e["maan"]["dikhe"] else shown.discard)(e["badlo"])
