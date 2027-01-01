"""A page of the Living Book in which the picture goes with the reading (``bie.panna/1``).

Why (28 December 2026). Navin on BIE's notes of the golden 11.6.3a, 3 December: "campbell biology ki living book ... uske aas
paas bhi nhi hai". That page had eight cards of text and one picture, though its film had fifteen. Astra's task 9 then gave
the same facts to a fresh reader in the old page and in a new one: five of five answers right in both. The words were not
what failed; the picture and the page were.

So the page is made from what BIE already has. The writer's notes stay as they are. Each sentence of them is set beside the
film's own moment that says the same (the film's pictures and its spoken lines are known), or beside the picture that holds
the part the sentence names, by code: ``chuno``. On the page the picture fills the screen, stays while the text is read, goes
near the part that is being read about, lights it and names it. Nothing is asked of an AI, and no new picture is made.

A moment (``drishya``) is of one of three kinds, and the page treats them alike:

- ``tasveer``: a film's picture with its named parts (``at``/``areas`` of the film stage's world map, ``bie.world-map/1``);
- ``card``: a line of a film whose things are drawn by code (``vastu.py``), as they stand when that line has been said, moving
  as the film moves them (``tools/kachcha_film.scenes``);
- ``ghatna``: a line of a film told on a chain's own world (``ghatna_kahani``), as that world stands when the line has been said. Where something happens on that line the sentence may be touched (``chhune``): the world
  goes from how it stood to what came of it, there where one reads, and the reading goes on from that sentence (30 December 2026, after Astra's task 25). Which may be touched code says, and why the others may not.

``problems`` says what a reader would miss: a sentence with no picture of its own, a picture that is never seen, words that
are the script's own, a word a student does not say. The match is a match of words, not of meaning: a person or a second
reader still looks at each pair once (the sample's count is in ``docs/roadmap/SEEKH_LOG.md``).
"""
from __future__ import annotations

import json
import math
import re
from collections import Counter
from pathlib import Path

from . import shabd
from .bole_naam import plain

SCHEMA = "bie.panna/1"
HERE = Path(__file__).resolve().parent
# the words that join and point; they say nothing of what a sentence is about
JOD = frozenset("""a aa aage aaya aayi aaye ab abhi agar aise aisa aisi andar apna apne apni aap aur baad bas bhi bina chahiye chal chalo chuka chuke chuki de dekha dekhe dekhenge
dekho dekhte den dena dene deta deti dete diya diye do dono ek hai hain ho hoga hogi hon hona hone hota hoti hote hua hui hue hum hume hamein hamara hi iska iske iski ise isi isko isliye is ismein ja jaa jaaye
jaane jaata jaati jaate jab jahan jaise jaisa jo jise jisme jiska ka kab kabhi kahan kahin kaha kahte kehte kar karke karna karne karo karta karti karte kaun kaunsa kaunsi ke ki kis kisi kisne ko koi kuch kuchh kya
kyon kyun kyunki le lekin lekar li liya liye lo log mat matlab mein mila mile mili mujhe na nahi ne par pata pehle pehli phir raha rahi rahe rahta rakho rakhna rehta sab saath sakta sakte sakti se seedha seedhe sirf
socho sochte tab tak taraf tha thi the to toh tum tumhara tumne un unhe unhone us uska uske uski use usi usko waise wahan wahi wala wale wali woh ya yaad yaani yahan yahi yeh hamesha zaroori the of is and to in""".split())
CHHOTA = 2                                          # a sentence of fewer telling words goes with the one before it
SAAF = 0.3                                          # a question whose picture is sure
APNA = 0.06                                         # so much is given to a line of the same teaching point
HISSA = 0.2                                         # a line beside the chosen one says this share of a sentence that is still unsaid: it is told too
MUKHYA = "seedhi baat"                              # the box that states what a teaching point teaches
WAHI = 0.15                                         # so much worse is a step's moment when it is the step before's as well
PAAS = 0.17                                         # a sentence and a film line share this much of what they say: one moment
SPLIT = re.compile(r"(?<=[.!?;])\s+|(?<=—)\s*")
KHAANE = ("shuru", "card", "baat", "yaad", "jaanch")


class PannaError(ValueError):
    """A page that cannot be made from what was given, with the reason."""


def tokens(text) -> list:
    """What a sentence is about: its words without the joining ones, in one spelling (NADP⁺ and nadp+ are one), and its numbers,
    each whole (3.5 is not a 3 and a 5) and by its value (5.0 is 5)."""
    said = re.findall(r"\d+(?:\.\d+)?(?![a-z0-9.])|[a-zα-ω0-9][a-zα-ω0-9+'’-]*", plain(text).replace("p 700", "p700").replace("p 680", "p680"))
    return [repr(float(w)).removesuffix(".0") if re.fullmatch(r"\d+\.\d+", w) else w for w in said if w not in JOD and (len(w) > 1 or w.isdigit())]


def tukde(text: str) -> list:
    """The sentences of a note, a semicolon and a long dash ending one too: each may have its own picture."""
    return [t.strip() for t in SPLIT.split(str(text or "")) if t.strip()]


# ---- the film's moments -----------------------------------------------------------------------------------------------------
def drishya_film(film: dict, pictures: dict, hisse: dict, khadi: dict | None = None) -> list:
    """The moments of a film of pictures: one for each picture, with every line spoken over it and the parts named in it.
    ``pictures``: {shot: picture's name}; ``hisse``: {picture: [{"naam", "box" or "at", "aur": other names, "insaan": a person,
    who is named and not lit}]}. ``khadi``: {"<shot>|<its line, from 0>": the picture that stands at that line's end}, where the painted thing has become another (``chitra_haalat``): "the pore is shut" is read over the shut pore."""
    out, by, n = [], {}, 0
    for shot in film.get("shots") or []:
        numbers, n = [(n + j + 1, q["roman"]) for j, q in enumerate(shot.get("sentences") or []) if q.get("roman")], n + len(shot.get("sentences") or [])      # the lines of the film by their numbers: the writer's notes name them so
        its = pictures.get(shot["id"]) or pictures.get((shot.get("visual") or {}).get("same_as") or "")
        if not its:
            continue
        for j, (number, text) in enumerate(numbers):
            name = (khadi or {}).get(f"{shot['id']}|{j}") or its
            if name not in by:
                by[name] = {"id": name, "kind": "tasveer", "src": name, "lines": [], "ns": [], "naam": shot.get("title") or shot.get("key") or "", "hisse": []}
                for h in hisse.get(name) or hisse.get(its) or []:
                    box = h.get("box") or [h["at"][0] - 6, h["at"][1] - 9, h["at"][0] + 6, h["at"][1] + 9]
                    by[name]["hisse"].append({"naam": h["naam"], "box": [round(max(-6, min(106, float(v))), 2) for v in box], "aur": list(h.get("aur") or []), **({"insaan": True} if h.get("insaan") else {})})
                out.append(by[name])
            by[name]["lines"].append(text)
            by[name]["ns"].append(number)
    return out


def hisse_of_map(world: dict) -> list:
    """The parts of a film stage's own map of a picture (``maps.json``): each named place, with its outline's box where one was cut, or the box of its points where it is a way (a rail, a slope)."""
    areas, out = world.get("areas") or {}, []
    for n, at in (world.get("at") or {}).items():
        box = (areas.get(n) or {}).get("box")
        if at and isinstance(at[0], (list, tuple)):
            xs, ys = [q[0] for q in at], [q[1] for q in at]
            at, box = [sum(xs) / len(xs), sum(ys) / len(ys)], box or [min(xs) - 2, min(ys) - 3, max(xs) + 2, max(ys) + 3]
        out.append({"naam": n, "at": at, **({"box": box} if box else {})})
    return out


def drishya_soch(films: list, points: dict | None = None) -> list:
    """The moments of films whose things code draws (``kachcha_film.scenes``): one for each line code has written; a line it
    could not write is no picture to learn from. ``points``: {film: [each line's teaching point]}."""
    return [{"id": f"{f['film']}:{line['n']}", "kind": "card", "film": i, "line": j, "lines": [line["text"]], "naam": f["title"], "hisse": [],
             **({"point": points[f["film"]][line["n"] - 1]} if (points or {}).get(f["film"]) else {})}
            for i, f in enumerate(films) for j, line in enumerate(f["lines"]) if not line["why"]]


def drishya_vastu(film: dict, film_id: str = "film") -> tuple:
    """(the moments of the lines that code draws from cards, the scenes they are drawn from) of a film stage's own film (``film.json``): each line stands as it has become when it is said, and comes to it as in the film. ([], None) when the film has none.
    Before this (1 January 2027) such a shot went onto the page as its empty ground: the notes of a film of graphs and boards had one dark picture for all of it."""
    duniya, lines, out, n = {}, [], [], 0
    for shot in film.get("shots") or []:
        said, here = shot.get("sentences") or [], str(shot.get("id"))
        if shot.get("vastu") and not shot.get("ghatna"):
            duniya[here] = shot["vastu"]
            for j, q in enumerate(said, 1):
                text = str(q.get("roman") or "")
                badlo = [{**{k: v for k, v in b.items() if k != "on"}, "at": _kab(text, b.get("on"))} for b in q.get("badlo") or []]
                lines.append({"n": n + j, "text": text, "duniya": here, "badlo": badlo})
                out.append({"id": f"{film_id}:{n + j}", "kind": "card", "film": 0, "line": len(lines) - 1, "lines": [text], "ns": [n + j], "naam": shot.get("title") or "", "hisse": []})
        n += len(said)
    return out, {"film": film_id, "title": "", "duniya": duniya, "lines": lines} if lines else None


def drishya_aur(rows: list) -> tuple:
    """(the moments, the worlds) of the shots that the film tells on a stage of their own: molecules that join and break, one molecule seen close, things that are counted, a number on its line, what goes from hand to hand (``ghatna_film.for_player``). ``rows``:
    [(the shot, the number of its first line, its picture's data address)]. Each line has its stretch of that stage, at the pace at which it would be said. (Until 1 January 2027 these lines had no moment here: of film b of 11.7.2, 25 of 31 lines.)"""
    import copy
    from . import ghatna_film as gf
    out, worlds = [], []
    for shot, first, uri in rows:
        said = [{"text": str(q.get("roman") or ""), "dur": round(max(2.5, 0.075 * len(str(q.get("roman") or ""))), 2), "after": 0.45} for q in shot.get("sentences") or []]
        try:
            told = gf.for_player(copy.deepcopy(shot["ghatna"]), said, {}, uri or None)
        except Exception:                                            # its lines are read with the moments there are
            continue
        w, t = len(worlds), 0.0
        worlds.append({"khel": told["g"], "film": told["film"], "tasveer": {told["g"]["manch"].get("tasveer") or "": uri} if uri else {}})
        for j, q in enumerate(said):
            end = t + q["dur"]
            out.append({"id": f"a{w}:{first + j}", "kind": "ghatna", "w": w, "lines": [q["text"]], "naam": shot.get("title") or "", "hisse": [], "chal": [round(t, 2), round(end + 0.4, 2)], "aaram": round(end + 0.4, 2)})
            t = end + q["after"]
    return out, worlds


def _kab(text: str, word) -> float:
    """How far into a line its word is said, 0 to 1."""
    from .sawaal import _plain
    line, said = _plain(text), _plain(word or "")
    at = line.find(said) if said else -1
    return round(at / max(1, len(line)), 3) if at >= 0 else 0.0


def dabbon_par(rows: list, films: list, known: dict, points: dict | None = None) -> None:
    """A box that tells how a picture of the chapter is drawn ("Upar water stress; baayein shaakh: band stomata ...") stands over that very picture where the film has drawn it: a board of boxes of which most of its sentences name one. All its sentences
    stand over the board as it is when all of it has come, each with the boxes it names lit ("dabbe"). In place."""
    from .shaakha import DABBA, _kaun
    boards = []
    for i, f in enumerate(films or []):
        for world, things in f["duniya"].items():
            mine = [(j, x) for j, x in enumerate(f["lines"]) if x["duniya"] == world]
            if not mine:
                continue
            naam = {x["naam"]: str((x.get("maan") or {}).get("naam") or "") for x in things if x.get("card") == DABBA}
            hai = {x["naam"] for x in things if x.get("card") == DABBA and (x.get("maan") or {}).get("dikhe", 1)}
            for j, x in mine:
                for b in x["badlo"]:
                    if b.get("thing") in naam:
                        naam[b["thing"]] = str((b.get("maan") or {}).get("naam") or naam[b["thing"]])
                        (hai.discard if (b.get("maan") or {}).get("dikhe") == 0 else hai.add)(b["thing"]) if "dikhe" in (b.get("maan") or {}) else None
            if len(hai) > 1:
                boards.append((i, mine[-1][0], [{"naam": k, "maan": {"naam": v}} for k, v in naam.items() if k in hai]))
    of = {(d["film"], d["line"]): d["id"] for d in known.values() if d["kind"] == "card"}
    for r in rows:
        if r["kism"] != "card" or r["naam"] != "chitra":
            continue
        best = max(boards, key=lambda b: (sum(bool(_kaun(q["text"], b[2])) for q in r["lines"]), b[1]), default=None)
        if not best or 2 * sum(bool(_kaun(q["text"], best[2])) for q in r["lines"]) < len(r["lines"]) or len({w for q in r["lines"] for _, _, w in _kaun(q["text"], best[2])}) < 2 or (best[0], best[1]) not in of:
            continue
        for q in r["lines"]:
            for k in ("chal", "aaram"):
                q.pop(k, None)
            q.update(drishya=of[best[0], best[1]], hisse=[], kyun="yahi chitra", dabbe=[w for _, _, w in _kaun(q["text"], best[2])])


def drishya_ghatna(film: dict, naam: str = "", point: str = "", ank: str = "g") -> list:
    """The moments of a film told on its world (``ghatna_film.banao`` with a ``kahani``): one a line. "aaram": the film's second at which it is read with; "chal": [from, till] of what happens on this line, with a moment before
    and after it, or None where nothing does."""
    k = film.get("kahani")
    if not k:
        raise PannaError("this film's world runs by itself: no line of it has a happening of its own")
    s, end, out = k.shuru, k.when[-1][1], []
    saath = {}                                                       # {a line: the lines whose journey it tells too}: three lines on one journey have that one happening
    for i, m in k.mila.items():
        if "saath" in m:
            saath.setdefault(k.asks[i]["n"], set()).add(k.asks[m["saath"]]["n"])
    for i, line in enumerate(film["lines"]):
        mine = [g for g in k.ghatna[k.pehle_ke:] if not g.get("pehle") and (g["n"] == i or g["n"] in saath.get(i, ()) and not any(h["n"] == i for h in k.ghatna))]
        a, b = (min(g["a"] for g in mine) - s, max(g["b"] for g in mine) - s) if mine else (0.0, 0.0)
        out.append({"id": f"{ank}:{line['n']}", "kind": "ghatna", "line": i, "lines": [line["bol"]], "naam": naam or film.get("naam") or "", "hisse": [], "aaram": round(min(end, max(line["b"], b)), 2),
                    "chal": [round(max(0.0, a - 1.0), 2), round(min(end + 1.0, b + 1.3), 2)] if mine else None, **({"point": point or line.get("point")} if point or line.get("point") else {})})
    return out


ALAG = 100000.0                                     # seconds between the clocks of two stages, when stretches are compared
BEECH_KE = 2                                        # so many happenings that no step names are run with the step before them
HADD = 2                                            # so many sentences of one teaching point may be touched: each touch stops the reading


def chhune(p: dict, hadd: int = HADD) -> dict:
    """Which sentences of a page may be touched, by code: each line gets "chhuo" True, or "kyun_nahi": nothing happens in it; the same happening has a sentence already; there are ``hadd`` for this teaching point. First comes
    the plain statement of what the point teaches, then where people go wrong, then the reason of a thing, then the rest in the order read: there a hand is worth the stop. A row of steps runs as one, step after step
    (``kadam_chal``), and is no sentence of its own: what it runs is not offered once more under a reason."""
    known, rows, taken, kul, main, steps = {d["id"]: d for d in p["drishya"]}, [], set(), Counter(), set(), []
    for i, r in enumerate(p["rows"]):
        if r["kism"] == "kadam":
            kadam_chal(r, known)
            off = ALAG * (next((w for q in r["lines"] if (w := (known.get(q["drishya"]) or {}).get("w")) is not None), -1) + 1)
            steps += [tuple(c + off for c in x["chal"]) for x in r.get("chalo") or [] if x.get("chal")]
            continue
        for j, q in enumerate(r["lines"]):
            d = known.get(q["drishya"]) or {}
            q.pop("chhuo", None)
            q.pop("kyun_nahi", None)
            if d.get("kind") != "ghatna":
                continue
            chal = q.get("chal") or d["chal"]
            if chal and d.get("w") is not None:                      # a stage of its own has its own clock
                chal = [x + ALAG * (d["w"] + 1) for x in chal]
            if not chal or q["kyun"] in ("pichhla", "chhota"):
                q["kyun_nahi"] = "is vaakya mein kuchh badalta nahi"
            elif r["kism"] in ("shuru", "jaanch") or r["kism"] == "galat" and j == 0 or "?" in q["text"]:
                q["kyun_nahi"] = "yeh sawaal ya galat soch hai: jawab yahin na khule"
            else:
                point, first = r.get("point") or "", r["naam"] == MUKHYA and r.get("point") not in main
                if first:
                    main.add(point)
                rows.append((0 if first else {"galat": 1, "kyun": 2}.get(r["kism"], 3), i, j, point, tuple(chal), q))

    def there(a, those):
        return any(min(a[1], b[1]) - max(a[0], b[0]) >= 0.8 * (a[1] - a[0]) for b in those)
    for rank, _, _, point, chal, q in sorted(rows, key=lambda x: x[:3]):
        if there(chal, taken):
            q["kyun_nahi"] = "yahi baat doosre vaakya par chalti hai"
        elif rank > 1 and there(chal, steps):
            q["kyun_nahi"] = "yahi baat kadam mein chalti hai"
        elif kul[point] >= hadd:
            q["kyun_nahi"] = f"is baat ke {hadd} vaakya pehle se chalte hain"
        else:
            taken.add(chal)
            kul[point] += 1
            q["chhuo"] = True
    return p


def kadam_chal(r: dict, known: dict) -> None:
    """How a row of steps runs: "chalo", its stretches in their order, {"i": the step, "chal": [from, till]} where something happens and {"i", "ruk": the second to stand at} where a state is what the step says. What the film's
    lines between two steps make happen (``BEECH_KE`` of them at the most) belongs to the step before: the world does not jump from the light to the empty seat. Two steps that are one happening run it once. None when
    fewer than two stretches happen: then the row is read, not run."""
    r.pop("chalo", None)
    row = [d for d in known.values() if d.get("kind") == "ghatna"]
    at = [None if (known.get(q["drishya"]) or {}).get("kind") != "ghatna" or q["kyun"] in ("pichhla", "chhota") else row.index(known[q["drishya"]]) for q in r["lines"]]
    if len({row[j].get("w") for j in at if j is not None}) > 1:       # steps told on more than one stage are read, each with its own
        return
    out, till = [], -1.0
    for i, (q, j) in enumerate(zip(r["lines"], at)):
        if j is None:
            continue
        nxt = next((x for x in at[i + 1:] if x is not None), None)
        more = [d["chal"] for d in row[j + 1:nxt] if d["chal"] and d.get("w") == row[j].get("w")] if nxt is not None else []
        own = q.get("chal") or row[j]["chal"]
        here = 0
        for a, b in [*([own] if own else []), *(more if len(more) <= BEECH_KE else [])]:
            a = max(a, till)
            if b - a > 0.8:
                out.append({"i": i, "chal": [round(a, 2), b]})
                till, here = b, here + 1
        if not here and not own:
            out.append({"i": i, "ruk": row[j]["aaram"]})
    if sum("chal" in x for x in out) >= 2:
        r["chalo"] = out


# ---- which moment a sentence is read with -----------------------------------------------------------------------------------
def tol(texts: list):
    """How telling each word is among these texts: one that is everywhere tells little."""
    seen = Counter(w for t in texts for w in set(tokens(t)))
    n = len(texts)
    return lambda w: math.log((n + 1) / (seen.get(w, 0) + 0.5))


def milta(a: list, b: list, idf) -> float:
    """How much of what two sentences say is the same, 0 to 1."""
    A, B = set(a), set(b)
    whole = math.sqrt(sum(map(idf, A)) * sum(map(idf, B)))
    return sum(idf(w) for w in A & B) / whole if whole else 0.0


def bole(hissa: dict, words: list, idf) -> float:
    """How surely a sentence names this part: the weight of the name's words when all of them are said; 0 when not."""
    best = 0.0
    for name in [hissa["naam"], *hissa["aur"]]:
        said = tokens(name)
        if said and set(said) <= set(words):
            best = max(best, sum(idf(w) for w in set(said)))
    return best


def alag(names: list, hisse: list) -> list:
    """The named parts, without one that holds another of them: the head of an enzyme is lit, not the head and the whole."""
    box = {h["naam"]: h["box"] for h in hisse}

    def holds(a, b):
        A, B = box[a], box[b]
        over = max(0, min(A[2], B[2]) - max(A[0], B[0])) * max(0, min(A[3], B[3]) - max(A[1], B[1]))
        return a != b and over >= 0.85 * (B[2] - B[0]) * (B[3] - B[1]) and (A[2] - A[0]) * (A[3] - A[1]) > (B[2] - B[0]) * (B[3] - B[1])
    return [a for a in names if not any(holds(a, b) for b in names)]


def naap(text_words: list, d: dict, read: list, idf, point: str = "", before: str = "") -> tuple:
    """How well one moment goes with a sentence: (score, the best line's share, [(weight, part named)])."""
    line = max((milta(text_words, t, idf) for t in read), default=0.0)
    named = [(v, n) for v, n in sorted(((bole(h, text_words, idf), h["naam"]) for h in d["hisse"]), reverse=True) if v > 0]
    total = sum(map(idf, set(text_words))) or 1.0
    return line + 0.8 * min(1.0, sum(v for v, _ in named[:3]) / total) + (0.03 if d["id"] == before else 0.0) + (APNA if line and point and d.get("point") == point else 0.0), line, named


def saath(words: list, d: dict, drishya: list, read: dict, idf) -> dict:
    """A sentence of a page often holds what the film tells in two or three lines ("light excites it and it gives its electron away"). The lines beside the chosen one that say what is still unsaid of it (``HISSA`` of the
    sentence each, and something happens on them) belong to it: {"chal": from the first's beginning to the last's end, "aaram": how it stands after the last}; {} when one line is all."""
    if d["kind"] != "ghatna" or not d["chal"]:
        return {}
    row = [x for x in drishya if x["kind"] == "ghatna" and x.get("w") == d.get("w")]
    j = a = b = row.index(d)
    left, whole = set(words) - {w for t in read[d["id"]] for w in t}, sum(map(idf, set(words))) or 1.0
    for way in (1, -1):
        k = j + way
        while 0 <= k < len(row) and row[k]["chal"]:
            more = left & {w for t in read[row[k]["id"]] for w in t}
            if sum(map(idf, more)) < HISSA * whole:
                break
            left, a, b, k = left - more, min(a, k), max(b, k), k + way
    return {"chal": [row[a]["chal"][0], row[b]["chal"][1]], "aaram": row[b]["aaram"]} if a != b else {}


def kadam(steps: list, drishya: list, pehla: str, idf, read: dict, point: str = "") -> list:
    """The moments of steps that follow one another: each step's moment is the step before it's or a later one, and the whole row is matched at once, so "the place is filled" is not read with the line that first asks who fills it."""
    words = [tokens(t) for t in steps]
    got = [[naap(w, d, read[d["id"]], idf, point) for d in drishya] for w in words]
    best, back = [0.0] * len(drishya), []
    for row in got:
        so, frm, top = [], [], 0                                     # top: the best moment before this one for the step before
        for j in range(len(drishya)):
            own = row[j][0] if row[j][0] >= PAAS else 0.0
            stay = best[j] - (WAHI if own and back else 0.0)         # two steps are two things: the same moment again only when no other says it nearly as well
            if j and best[j - 1] > best[top] + 1e-9:
                top = j - 1
            came = top if j and best[top] >= stay - 1e-9 else j
            so.append((best[came] if came != j else stay) + own)
            frm.append(came)
        best = so
        back.append(frm)
    j, way = max(range(len(drishya)), key=lambda j: (round(best[j], 9), -j)), []
    for frm in reversed(back):
        way.append(j)
        j = frm[j]
    out, before = [], pehla
    for text, w, row, j in zip(steps, words, got, reversed(way)):
        score, line, named = row[j]
        if score >= PAAS:
            before = drishya[j]["id"]
            out.append({"text": text, "drishya": before, "hisse": alag([n for _, n in named], drishya[j]["hisse"])[:2], "kyun": "film ki line" if line >= PAAS else "hisse ka naam" if named else "usi baat ki line", "kitna": round(score, 3), **saath(w, drishya[j], drishya, read, idf)})
        else:
            out.append({"text": text, "drishya": before, "hisse": [], "kyun": "pichhla", "kitna": round(score, 3)})
    return out


def padho(drishya: list, sikhaya: dict | None = None) -> dict:
    """What each moment says, in telling words: its film's own lines, and the sentences its writer has tied to it (``sikhaya``: {moment: [sentences]}): where the writer has said once which line a reason belongs to,
    another sentence of the same reason is not left to chance."""
    return {d["id"]: [tokens(t) for t in [*d["lines"], *(sikhaya or {}).get(d["id"], ())]] for d in drishya}


def chuno(lines: list, drishya: list, pehla: str = "", idf=None, point: str = "", chhota: int = CHHOTA, sikhaya: dict | None = None) -> list:
    """For each sentence the moment it is read with: [{"text", "drishya", "hisse": [names], "kyun", "kitna"}]. The film's own
    line of the same meaning decides; the parts a sentence names add to a picture that holds them; a sentence that finds
    neither keeps the picture before it (``kyun``: "pichhla"), so nothing changes for no reason, and so does a word or two
    ("Nahi;"). ``point``: the teaching point the sentences belong to; its own lines are looked at first."""
    idf = idf or tol([t for d in drishya for t in d["lines"]] + lines)
    read = padho(drishya, sikhaya)
    out, before = [], pehla
    for text in lines:
        words, best = tokens(text), None
        for d in drishya if len(set(words)) >= chhota or not before else ():
            score, line, named = naap(words, d, read[d["id"]], idf, point, before)
            if best is None or score > best[0] + 1e-9:
                best = (score, line, named, d)
        if best and best[0] >= PAAS:
            _, line, named, d = best
            out.append({"text": text, "drishya": d["id"], "hisse": alag([n for _, n in named], d["hisse"])[:2], "kyun": "film ki line" if line >= PAAS else "hisse ka naam" if named else "usi baat ki line", "kitna": round(best[0], 3), **saath(words, d, drishya, read, idf)})
            before = d["id"]
        else:
            out.append({"text": text, "drishya": before, "hisse": [], "kyun": "chhota" if best is None else "pichhla", "kitna": round(best[0], 3) if best else 0.0})
    return out


# ---- the page's own form ----------------------------------------------------------------------------------------------------
def panna(notes: dict, drishya: list, *, heading: str = "", sawaal: str = "", ishara: str = "") -> dict:
    """The page of one part: BIE's notes (``studio_book``: cards, scene, remember, check) with a moment for every sentence."""
    if not drishya:
        raise PannaError("no picture to read with: give the film's moments")
    kram = [t.strip() for t in str(notes.get("remember") or "").split(";")[0].split("→") if t.strip()]
    everything = [t for c in notes.get("cards") or [] for t in tukde(c["text"])] + [q["line"] for q in notes.get("scene") or []] + kram + ([sawaal] if sawaal else [])
    idf = tol([t for d in drishya for t in d["lines"]] + everything)
    now = drishya[0]["id"]
    rows: list = []

    def add(kism, naam, lines, **more):
        nonlocal now
        got = chuno(lines, drishya, now, idf, chhota=1 if kism == "yaad" else CHHOTA)       # a step to remember is one word and still a step
        if got:
            now = got[-1]["drishya"]
        rows.append({"kism": kism, "naam": naam, "lines": got, **more})
    if sawaal:
        add("shuru", sawaal, [t for t in (sawaal, ishara) if t])
    for c in notes.get("cards") or []:
        add("card", c["label"], tukde(c["text"]))
    if notes.get("scene"):
        add("baat", "Ek doubt", [q["line"] for q in notes["scene"]], kaun=[q["who"] for q in notes["scene"]])
    if notes.get("remember"):
        add("yaad", "Yaad rakho", kram if len(kram) > 1 else [str(notes["remember"])], poora=str(notes["remember"]))
    if notes.get("check"):
        q = notes["check"]
        add("jaanch", q["question"], [q["question"]], jawab=[{"text": t, "sahi": i == q["correct"]} for i, t in enumerate(q["choices"])], kyun=q["explanation"])
    return shuru({"schema": SCHEMA, "heading": heading, "rows": rows, "drishya": drishya})


def jawab_of(table: str) -> str:
    """A table is what it comes to, the last value of each row; its heads and first column stand in the film before it is full."""
    return ", ".join(re.split(r"→|\|", row)[-1].strip() for row in table.split(":", 1)[-1].split(";") if row.strip())


def kadmon(text: str) -> tuple:
    """The steps of a line written with arrows, and what is said after the last one ("again and again")."""
    first, *rest = [t for t in re.split(r"(?<=[.!?;])\s+", str(text or "").strip()) if t] if str(text or "").strip() else [""]
    steps = [t.strip(" ;.") for t in first.split("→") if t.strip(" ;.")]
    return steps, " ".join(rest).strip()


def panna_soch(baatein: list, drishya: list, *, heading: str = "", sawaal: str = "", naam: dict | None = None) -> dict:
    """The page of one part from the line form (``bie.chhaya-soch/1``), with no notes written again: each teaching point's
    condition, its boxes, its reason and the wrong thought it clears are already there (NIYAM TG-10)."""
    if not drishya:
        raise PannaError("no picture to read with: give the film's moments")
    texts = [t for b in baatein for t in [b.get("shart") or "", *[x["kya"] for x in b.get("notes") or []], *[y for x in b.get("kyun") or [] for y in (x["baat"], (x.get("aur") or {}).get("a") or "")], *[y for x in b.get("galat") or [] for y in (x["soch"], x["sach"])]] if t]
    idf, now, rows = tol([t for d in drishya for t in d["lines"]] + texts), drishya[0]["id"], []

    def its(n):
        return next((d["id"] for d in drishya if n is not None and (d["kind"] == "ghatna" and d["id"].endswith(f":{n}") or n in d.get("ns", ()))), None)
    sikhaya: dict = {}
    for b in baatein:
        for n, said in [(x.get("n"), x["baat"]) for x in b.get("kyun") or []] + [(x.get("n"), x["sach"]) for x in b.get("galat") or []]:
            if its(n):
                sikhaya.setdefault(its(n), []).append(said)

    def add(kism, title, lines, n=None, **more):
        nonlocal now
        got = kadam(lines, drishya, now, idf, padho(drishya, sikhaya), more.get("point") or "") if kism == "kadam" else chuno([jawab_of(t) for t in lines] if kism == "table" else lines, drishya, now, idf, more.get("point") or "", sikhaya=sikhaya)
        own = its(n)
        if own:                                                      # the writer has said which line of the film this belongs to
            got = [{**{k: v for k, v in g.items() if k not in ("chal", "aaram")}, "drishya": own, "kyun": "likhne wale ne line batayi"} for g in got]
        got = [{**g, "text": t} for g, t in zip(got, lines)]
        now = got[-1]["drishya"] if got else now
        rows.append({"kism": kism, "naam": title, "lines": got, **more})
    if sawaal:
        add("shuru", sawaal, [sawaal])
    for b in baatein:
        for i, x in enumerate(b.get("notes") or []):
            table, steps, after = x["khaana"] == "table" and "|" in x["kya"], *kadmon(x["kya"])
            add("table" if table else "kadam" if len(steps) > 2 else "card", x["khaana"], [x["kya"]] if table else steps if len(steps) > 2 else tukde(x["kya"]), **({"baad": after} if after and len(steps) > 2 and not table else {}), point=b["point"], **({"shart": b["shart"]} if i == 0 and b.get("shart") else {}))
        for x in b.get("kyun") or []:
            add("kyun", "Aisa kyun?", tukde(x["baat"]), n=x.get("n"), point=b["point"], **({"line": x["n"]} if x.get("n") else {}), **({"q": x["q"]} if x.get("q") else {}))
            aur = x.get("aur") or {}
            if aur.get("q") and aur.get("a"):                        # one layer under it (kyun_gehra), closed until it is asked for; read with the moment its words belong to, else with the reason's own
                got = chuno(tukde(aur["a"]), drishya, now, idf, b["point"], sikhaya=sikhaya)
                rows[-1]["aur"] = {"q": aur["q"], "lines": [{**{k: v for k, v in g.items() if k not in ("chal", "aaram")}, "kyun": "usi baat ki line" if g["kyun"] in ("pichhla", "chhota") else g["kyun"]} for g in got]}
        for x in b.get("galat") or []:
            add("galat", "Yahan log atakte hain", [x["soch"], *tukde(x["sach"])], n=x.get("n"), point=b["point"], line=x.get("n"), **({"lagta": str(x["lagta"]).strip()} if str(x.get("lagta") or "").strip() else {}))      # the half of it that is right is granted before it is broken (NIYAM TG-177)
    return shuru({"schema": SCHEMA, "heading": heading, "rows": rows, "drishya": drishya})


def sawaal_ka(lines: list) -> str:
    """The question a page opens with: the first that the film's lines ask; "" when they ask none. "Stop, think first: who fills this place?": what is asked is the page's own question."""
    from . import ghatna_kahani as gkh
    asked = re.split(r"[:;]\s+", next((x for x in lines if "?" in x and gkh.SAWAAL.search(gkh._aam(x))), ""))[-1].strip()
    return asked[:1].upper() + asked[1:]


def likha(baatein: list, lines: list, *, heading: str = "") -> list:
    """What will be read on the page of a film, before there is a film: its form's boxes as the page will have them (``panna_soch``), in the order they are read."""
    if not any(b.get("notes") for b in baatein):
        return []
    from .panna_bhasha import texts
    return texts({"panna": panna_soch(baatein, [{"id": "film", "kind": "tasveer", "src": "film", "lines": lines or [heading or "-"], "ns": list(range(1, len(lines) + 1)), "hisse": []}], heading=heading, sawaal=sawaal_ka(lines) or heading)})


def _jad(word: str) -> str:
    """What of a state's name stays when it is said another way: "khula", "khulta", "khule" are one; a short word is only itself."""
    word = word.lower()
    return re.escape(word[:max(4, len(word) - 2)]) + r"\w*" if len(word) > 4 else re.escape(word[:-1]) + "[aei]" if len(word) == 4 and word[-1] in "aei" else re.escape(word)


def haalat_par(rows: list, known: dict, maps: dict) -> None:
    """A sentence that names the state of a painted thing ("paani jaate hi pore band hota hai") is read over that state, when the line it was matched with stands over another of the same picture. ``maps``: the film's, whose worlds say what the states of their
    picture are called ("haalat_naam"). In place."""
    for world in maps.values():
        names = {k: v for k, v in (world.get("haalat_naam") or {}).items() if k in known and v.strip()}
        if len(names) < 2:
            continue
        things = {w for n in world.get("at") or {} for w in re.findall(r"\w+", n.lower())}      # "band darwaza" says "band"; the door is there in every state
        words = {k: [w for w in re.findall(r"\w+", v.lower()) if w not in things and sum(w in re.findall(r"\w+", x.lower()) for x in names.values()) == 1] for k, v in names.items()}
        said = {k: re.compile(r"(?i)\b(?:" + "|".join(map(_jad, ws)) + r")\b") for k, ws in words.items() if ws}
        for q in (q for r in rows for q in [*r["lines"], *((r.get("aur") or {}).get("lines") or [])]):
            if q.get("drishya") in names:
                own = [k for k, how in said.items() if how.search(q["text"])]
                if len(own) == 1 and own[0] != q["drishya"]:
                    q["drishya"] = own[0]


def film_ka(film: dict, soch: dict, film_id: str, tasveer, *, heading: str = "", maps: dict | None = None, note: str = "", pehle: list | None = None, h: str = "", code: str = "", kate: dict | None = None, khadi: dict | None = None, khadi_ki=None) -> tuple:
    """The page of one film from what its own run already has: ``film`` (film.json: its shots, those told on a chain's world with their slip), ``soch`` (the form of its lines, whose teaching points hold the notes' boxes).
    ``tasveer``(a shot): the data address of its picture, or "". Nothing is asked of an AI and nothing is drawn again: film, game and notes come from one form (NIYAM TG-10). Returns (the page's html, what is to be said of it).
    A film on two chains is read with the one of more lines; the other's lines, and lines no picture is known for, have no moment here.
    ``khadi``: the pictures that stand on lines where the painted thing has become another ({"<shot>|<its line>": picture}), ``khadi_ki``(a picture's name): its data address.
    ``code``: the film player's own drawing of the cards (``tools/kachcha_film.player_code``) and ``kate`` the pictures those stand with ({name in the card: its data address}, ``zameen.hisse``): with it, what code drew in the film is drawn here too, line by line.
    ``pehle``: the living worlds of the book's earlier headings, the nearest first, into which the page's questions go on (``pooch.paar``); ``h``: this heading's number. A film that stands in an earlier heading's own world asks from there back."""
    from . import ghatna_film as gf
    from .kyun_gehra import lagao
    mine = (soch.get("films") or {}).get(film_id) or {}
    baatein = lagao(mine.get("baatein") or [], mine.get("gehra"), film_id)
    if not any(b.get("notes") for b in baatein):
        raise PannaError("the form of this film's lines holds no notes")
    chains, n, order, pics, hisse, data, apne = {}, 0, {}, {}, {}, {}, []
    worlds = {str(k): v for k, v in ((maps or {}).get("worlds") or {}).items()}
    for shot in film.get("shots") or []:
        said, g = shot.get("sentences") or [], shot.get("ghatna")
        if g and any(g.get(k) for k in ("anu", "jod", "khep", "ganana", "rekha", "poorti")):                                    # told on a stage of its own
            apne.append((shot, n + 1, tasveer(shot) or ""))
            n += len(said)
            continue
        if g:
            row = chains.setdefault(str(shot.get("place") or shot["id"]), {"g": g, "shot": shot, "lines": [], "seekha": g.get("seekha") or {}})
            row["lines"] += [{"point": (g.get("points") or [None] * len(said))[j] or g.get("point"), "n": n + j + 1, "bol": str(q["roman"]), "pal": g["pal"][j]} for j, q in enumerate(said)]
        elif code and shot.get("vastu"):                          # drawn by code, here as there
            pass
        elif (uri := tasveer(shot)):
            world = worlds.get(str(shot.get("place") or "")) or {}
            pics[shot["id"]] = name = str(world.get("picture") or shot["id"])
            data[name], hisse[name], order[name] = uri, hisse_of_map(world), min(order.get(name, n + 1), n + 1)
            for j in range(len(said)):                               # a state of it: the same places, but for those that lie elsewhere in it
                state = (khadi or {}).get(f"{shot['id']}|{j}")
                if not state or state == name or not khadi_ki or not (own := data.get(state) or khadi_ki(state)):
                    continue
                if state not in data:
                    data[state], hisse[state] = own, hisse_of_map({**world, "at": {**(world.get("at") or {}), **(((world.get("haalat_at") or {}).get(state) or {}).get("at") or {})}})
                order[state] = min(order.get(state, n + j + 1), n + j + 1)
        n += len(said)
    moments, stage = [(order[d["id"]], d) for d in drishya_film(film, pics, hisse, {k: v for k, v in (khadi or {}).items() if v in data})], None
    drawn, scenes = drishya_vastu(film, film_id) if code else ([], None)
    moments += [(d["ns"][0], d) for d in drawn]
    told, stages = drishya_aur(apne)
    moments += [(int(d["id"].rsplit(":", 1)[1]), d) for d in told]
    if chains:
        row = max(chains.values(), key=lambda x: len(x["lines"]))
        told = gf.banao(row["g"]["parchi"], row["lines"], seekha=row["seekha"])
        if told.get("kahani"):
            naam = str(row["g"]["parchi"].get("naam") or "")
            moments += [(x["n"], d) for x, d in zip(row["lines"], drishya_ghatna(told, naam))]
            stage = {"parchi": row["g"]["parchi"], "film": told, "world": row["g"].get("world"), "tasveer": tasveer(row["shot"])}
            its = next((i for i, x in enumerate(pehle or []) if x["parchi"] == stage["parchi"]), None)
            stage |= {"almaari": pehle, "h": h} if its is None else {"almaari": pehle[its + 1:], "h": str(pehle[its]["h"])}
    if not moments:
        raise PannaError("no picture of this film is known to this page")
    drishya = [d for _, d in sorted(moments, key=lambda x: x[0])]
    p = chhune(panna_soch(baatein, drishya, heading=heading, sawaal=sawaal_ka([str(q.get("roman") or "") for s in film["shots"] for q in s.get("sentences") or []]) or heading))
    haalat_par(p["rows"], {d["id"]: d for d in drishya}, worlds)
    if scenes:
        dabbon_par(p["rows"], [scenes], {d["id"]: d for d in drishya})
    said = {"kyun": [sum(r["kism"] == "kyun" for r in p["rows"]), sum(bool(r.get("aur")) for r in p["rows"])], "vaakya": sum(len(r["lines"]) for r in p["rows"]), "chhune": sum(bool(q.get("chhuo")) for r in p["rows"] for q in r["lines"]), "kadam": sum(bool(r.get("chalo")) for r in p["rows"]), "kami": problems(p)}
    return page(p, tasveeren=data, ghatna=stage, title=heading or "Living Book", note=note, films=[scenes] if scenes else None, code=code if scenes else "", kate=kate, aur=stages), said


def shuru(p: dict) -> dict:
    """The opening question stands over its own picture, or, when no moment says it clearly, over the one its answer begins with:
    the first thing a reader sees must not be a chance match."""
    rows = p["rows"]
    if len(rows) > 1 and rows[0]["kism"] == "shuru" and rows[0]["lines"][0]["kitna"] < SAAF:
        nxt = rows[1]["lines"][0]
        rows[0]["lines"][0].update(drishya=nxt["drishya"], hisse=[], kyun="jawab ki shuruaat")
    return p


def problems(p: dict, script: list = ()) -> list:
    """What a reader of this page would miss or meet wrongly, each a sentence that says where."""
    out, seen = [], set()
    known = {d["id"]: d for d in p["drishya"]}
    for i, r in enumerate(p["rows"], 1):
        w = f"{i} ({r['naam'][:28]})"
        for q in [*r["lines"], *(r.get("aur") or {}).get("lines", ())]:
            if q["drishya"] not in known:
                out.append(f"{w}: no picture for {q['text'][:50]!r}")
                continue
            seen.add(q["drishya"])
            if q["kyun"] == "pichhla" and r["kism"] not in ("jaanch",):
                out.append(f"{w}: {q['text'][:60]!r} has no picture of its own")
            out += [f"{w}: {x['word']!r}: say {x['say']}" for x in shabd.words(q["text"])]
    unused = [k for k, d in known.items() if d["kind"] == "tasveer" and k not in seen]
    if unused:
        out.append("pictures of the film that no sentence is read with: " + ", ".join(unused))
    if script:
        from .soch import SAME_WORDS
        said = " ".join(re.findall(r"\w+", " ".join(script).lower()))
        for i, r in enumerate(p["rows"], 1):
            if r["kism"] == "shuru":
                continue                            # the part's own question is asked in the film's words on purpose
            for q in r["lines"]:
                ws = re.findall(r"\w+", q["text"].lower())
                if any(" ".join(ws[j:j + SAME_WORDS]) in said for j in range(len(ws) - SAME_WORDS + 1)):
                    out.append(f"{i} ({r['naam'][:28]}): {q['text'][:60]!r} carries {SAME_WORDS} of the script's words in a row")
    return out


# ---- the page ---------------------------------------------------------------------------------------------------------------
def ghar(p: dict, banavat: dict, kiska: dict) -> dict:
    """Which picture is inside which (F1, andar jao): {picture: {"bahar": [the picture round it, its name], "andar": {part as this
    picture names it: the picture of its inside}}}. ``banavat``: the structure (``saancha/banavat.py``) that says what lies in
    what; ``kiska``: {picture: the part it is a picture of}. No place is written: a part is entered where it is lit."""
    from .saancha import banavat as bn
    names, home = bn.naam_se(banavat), {h["naam"]: h.get("andar") for h in banavat["hisse"]}
    wrong = sorted(v for v in kiska.values() if v not in home)
    if wrong:
        raise PannaError("the structure has no part: " + ", ".join(wrong))
    of, out = {v: k for k, v in kiska.items()}, {}
    known = {d["id"]: d for d in p["drishya"]}

    def around(part):
        seen = []
        while home.get(part) and home[part] not in seen:
            part = home[part]
            seen.append(part)
        return seen
    for pic, part in kiska.items():
        if pic not in known:
            continue
        up = next((q for q in around(part) if q in of), "")
        inner = {}
        for h in known[pic]["hisse"]:
            what = next((names[bn.key(n)] for n in [h["naam"], *h["aur"]] if bn.key(n) in names), "")
            if what in of and part in around(what):
                inner[h["naam"]] = of[what]
        out[pic] = {**({"bahar": [of[up], up]} if up else {}), "andar": inner}
    return out


def page(p: dict, *, tasveeren: dict | None = None, films: list | None = None, code: str = "", title: str = "Living Book", note: str = "", banavat: dict | None = None, kiska: dict | None = None, ghatna: dict | None = None, kate: dict | None = None, aur: list | None = None) -> str:
    """The whole page, offline. ``ghatna``: for moments of kind ``ghatna``, {"parchi", "film", "world", "tasveer": the picture's data address}. ``tasveeren``: {picture's name: its data address or file's address}; ``films`` and ``code``
    (``tools/kachcha_film``'s scenes and the film player's drawing) when moments of kind ``card`` are among them.
    ``banavat`` and ``kiska`` (see ``ghar``) let the reader go inside a lit part and come back to the same sentence."""
    from . import vastu
    inside = ghar(p, banavat, kiska) if banavat and kiska else {}
    need = {d["src"] for d in p["drishya"] if d["kind"] == "tasveer"} & ({q["drishya"] for r in p["rows"] for q in r["lines"]} | set(inside))
    gone = sorted(need - set(tasveeren or {}))
    if gone:
        raise PannaError("no picture was given for: " + ", ".join(gone))
    if any(d["kind"] == "card" for d in p["drishya"]) and not (films and code):
        raise PannaError("a line drawn by code needs the film's scenes and the player's drawing")
    ids = sorted({x["card"] for f in films or [] for w in f["duniya"].values() for x in w})
    if any(d["kind"] == "ghatna" and d.get("w") is None for d in p["drishya"]):
        if not ghatna:
            raise PannaError("a line told on a chain's world needs that world: the slip, its film, the picture and its map")
        from . import ghatna_film as gf
        game = gf._khel(ghatna["parchi"], ghatna["film"], ghatna.get("world"), ghatna.get("tasveer") or None)
        chain = {"khel": game, "film": {k: ghatna["film"][k] for k in ("gaanth", "nazar", "naye_naam", "baaki", "ginti", "star") if k in ghatna["film"]}, "saaman": gf.gk.jeeti.saaman([game]), "kit": gf.gk.anu([game]),
                 "tasveer": {game["manch"]["tasveer"]: ghatna.get("tasveer") or ""} if game["manch"].get("tasveer") else {}}
        from . import galat_duniya                                   # a wrong thought that is one part standing still: its world runs beside the true one
        asked = {r.get("line") for r in p["rows"] if r["kism"] == "galat"}
        from . import pooch                                          # what each part of it can be asked, and the world's answers
        try:
            chain["pooch"] = pooch.banao(ghatna["parchi"], ghatna.get("world"), ghatna.get("tasveer") or None, ghatna["film"], ghatna.get("almaari"), str(ghatna.get("h") or "")) if ghatna.get("world") else None
            for x in (chain["pooch"] or {}).get("duniyaen") or []:   # (the page has the stage already: only what is other)
                if "aadhaar" not in x:
                    x["khel"]["kahani"] = {k: v for k, v in (x["khel"].get("kahani") or {}).items() if v != (game.get("kahani") or {}).get(k)}
        except Exception as exc:                                     # a chain that cannot be asked is read as before
            chain["pooch"], chain["pooch_nahi"] = None, f"{type(exc).__name__}: {exc}"[:200]
        chain["galat"] = {str(x["n"]): galat_duniya.duniya(ghatna["parchi"], x["band"], ghatna.get("world"), ghatna.get("tasveer") or None, ghatna["film"]) for x in ghatna["parchi"].get("galat") or [] if x["n"] in asked}
        stage, kinds = "", [game["duniya"]]
    else:
        chain, stage, kinds = None, "", []
    if aur:                                                          # the film's other stages, each with its own clock
        from . import ghatna_film as gf
        chain = chain or {"khel": None, "film": {}, "saaman": {}, "tasveer": {}, "pooch": None, "galat": {}}
        chain["aur"] = aur
        chain["kit"] = gf.gk.anu([g for g in [chain["khel"], *(x["khel"] for x in aur)] if g and g["duniya"] in ("sukshm", "anu", "khep", "ganana")])
        kinds += [x["khel"]["duniya"] for x in aur]
    if kinds:
        from . import ghatna_film as gf
        stage = gf.code(kinds)
    data = {"ghatna": chain, "ghar": inside, "panna": p, "pictures": {k: v for k, v in (tasveeren or {}).items() if k in need}, "films": films or [], "cards": vastu.cards_of(ids) if ids else {}, "hisse": kate or {}}
    html = (HERE / "kitab_panna.html").read_text(encoding="utf-8")
    fill = {"@@TITLE@@": title, "@@NOTE@@": note, "@@GHATNA@@": stage, "@@CODE@@": code or "let TH=null;function thingsStep(){}function thingsBuild(){}function thingsSet(){}",
            "@@DATA@@": json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")}
    for mark, said in fill.items():
        if html.count(mark) != 1:
            raise PannaError(f"the page has no place {mark}")
        html = html.replace(mark, said)
    return html
