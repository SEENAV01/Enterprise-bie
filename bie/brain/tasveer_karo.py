"""The fixed form on a painted picture: what a line says happens is written down in a few exact words, and code shows exactly that (1 January 2027).

Why. BIE was given a heading it had never seen (Water, 11.10.4) and made its film alone. One who heard nothing and did not know the lines (``mook``) understood 15 of its 41 lines. Code had guessed each line's showing from
free words, and the guesses went wrong in the same few ways, whatever the subject: one cell lit where the line spoke of the pair; a word standing in the air; a sugar flying out where the line says that sugar is no longer made;
"more" and "less" said and nothing seen to fall. The fixed form (``chhaya_film.KARO_VERBS``) could light, name and point; on a painting it had no word for the thing that Navin asks of every line: the state at the beginning, what happens,
and the state at the end ("Har narrated kriya ka initial state, actual process, cause aur final result visually samajh aana chahiye", 30 December 2026).

So it has those words now (``KRIYA``): a thing goes from here to there, so many of it, and is let in, turned back, stuck or used up; so many of a thing stand in a place, and become more or fewer on the word; a crowd works fast, then
slowly; things become other things; the picture itself goes from one of its drawn states to another; something presses on its wall. And a place that no map has ("both guard cells") is given by the one who looks at the picture, as an
oval on it. No subject is known here; what is drawn is BIE's own, on the heading's own picture."""
from __future__ import annotations

import math
import re

KRIYA = {
    "chale": "a thing goes from one place to another: {\"chale\": thing, \"se\": place, \"tak\": place, \"kitne\": how many (1 to 8, one unless given), \"phir\": what becomes of it there: \"rahe\" (it stays there), \"laute\" (it is turned "
             "back: the way is shut), \"atke\" (it is stuck there), \"ghul\" (it is used up there and gone), \"chaal\": \"tez\" or \"dheema\" (optional)}. Light goes this way too. A cut part of the picture goes with \"tak\" alone",
    "ginti": "so many of a thing stand in a place, and their number changes on the word: {\"ginti\": thing, \"par\": place, \"pehle\": how many stand there as the line begins, \"kitne\": how many at its end (0 to 12), \"aaye\": the place the new "
             "ones come from, \"jaaye\": the place to which those go that leave (both optional), \"chaal\": how lively they are, \"ruka\", \"dheema\" or \"tez\", or two of these [before the word, after it], \"chamak\": 1 when they react with each other "
             "(small sparks, more the livelier they are)}. This is how more and less, much and little, rising and falling are shown",
    "badle": "things become other things there: {\"badle\": [what goes in], \"ban\": [what comes out], \"par\": place}; a thing twice in a list is two of it",
    "haalat": "the picture goes from the state it is in to another of its drawn states: {\"haalat\": the state's name}; it stays so for the next lines. Two of them on one line: as the first the line begins, and it goes to the second on its word",
    "dabaav": "something presses on its wall: {\"dabaav\": place, \"disha\": \"bahar\" (from inside) or \"andar\" (from outside), \"zor\": 1, 2 or 3}",
}
SAATH = {"se", "kitne", "phir", "chaal", "pehle", "aaye", "jaaye", "chamak", "ban", "disha", "zor", "mota", "kata", "kaata"}      # what may stand beside them
PHIR = {"rahe": "", "laute": "rok", "atke": "atak", "ghul": "ghul"}             # what becomes of it there → the way the player has it go (studio_player ``manner``)
CHAAL = {"ruka": 0.0, "dheema": 0.6, "tez": 2.4}
SABSE = 12                                      # so many of one thing in a place, at the most: an eye still sees how many they are
EK = 8                                          # so many go at once
KIRAN = 2.6                                     # so far from each other two rays of light run, in percent of the width
TEER = 6                                        # so many arrows press on a wall
GHERE = 28                                      # points of an oval
CHHOTI = ("anu", "kan")                         # sizes at which a thing is seen as a bead when BIE has no drawing of it
STATE = re.compile(r"^(.*?)-(\d+)$")


# ---- the places that only the maker of the form has named ------------------------------------------------------------------
def oval(at, ghera) -> list:
    """An oval's outline in percent of the picture: its middle, and how far it reaches across and down from it."""
    return [[round(at[0] + ghera[0] * math.cos(2 * math.pi * k / GHERE), 1), round(at[1] + ghera[1] * math.sin(2 * math.pi * k / GHERE), 1)] for k in range(GHERE)]


def jagah_problems(jagah, worlds: dict) -> list:
    """What is wrong with the places that the form adds: {world: {name: {"at": [x, y], "ghera": [across, down]}}}."""
    from .chhaya_film import norm
    out = []
    for world, names in (jagah or {}).items() if isinstance(jagah, dict) else []:
        if norm(world) not in worlds or not isinstance(names, dict):
            out.append(f"jagah {world!r}: not a world of these lines")
            continue
        for name, v in names.items():
            at, ghera = (v or {}).get("at") if isinstance(v, dict) else None, (v or {}).get("ghera") if isinstance(v, dict) else None
            number = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool)
            if not (isinstance(at, list) and len(at) == 2 and all(number(c) and 0 <= c <= 100 for c in at)):
                out.append(f"jagah {world!r}, {name!r}: at is [x, y] in percent of the picture")
            elif ghera is not None and not (isinstance(ghera, list) and len(ghera) == 2 and all(number(c) and 1 <= c <= 50 for c in ghera)):
                out.append(f"jagah {world!r}, {name!r}: ghera is [how far it reaches to each side, how far up and down], in percent of the picture")
    return out


def jodo_jagah(maps: dict, jagah) -> dict:
    """The maps with those places in them, kept apart from the map's own (``apni``), so that only the fixed form finds them."""
    from .chhaya_film import norm
    if not isinstance(jagah, dict) or not jagah:
        return maps
    mine = {norm(k): v for k, v in jagah.items() if isinstance(v, dict)}
    return dict(maps, worlds={k: dict(w, apni={norm(n): v for n, v in mine[norm(k)].items() if isinstance(v, dict) and v.get("at")}) if norm(k) in mine and isinstance(w, dict) else w for k, w in (maps.get("worlds") or {}).items()})


def kahan(world: dict, naam) -> list:
    """Where a name of the form is: a place it has given itself, or one of the picture's map; []."""
    from . import chhaya_film
    mine = (world.get("apni") or {}).get(chhaya_film.norm(naam))
    return [float(c) for c in mine["at"]] if mine else chhaya_film.karo_point(world, naam)


def ghera_ka(world: dict, naam) -> list:
    """The outline of a name of the form: its own oval, or the one that the eyes found in the picture when it can be lit; []."""
    from . import chhaya_film
    mine = (world.get("apni") or {}).get(chhaya_film.norm(naam))
    if mine:
        return oval(mine["at"], mine["ghera"]) if mine.get("ghera") else []
    poly = chhaya_film.area_of(world, naam)
    at = kahan(world, naam)
    return poly if len(poly) >= 3 and at and chhaya_film._solid(poly) >= chhaya_film.RAGGED_SOLID else []      # (a ragged scrap that ran into its neighbour is not the thing: 11.10.4's stoma with half a cell below it)


# ---- is it written as it can be shown? -------------------------------------------------------------------------------------
def kya(naam, kosh: dict) -> tuple:
    """(what it is drawn as, its colour) for a thing that goes or stands in numbers: the kit's own, or a bead in its own colour for another thing too small to be seen ("Ghuli cheezein"); ("", "") for what has a shape of its own. ``kosh``: {name: the form's row}."""
    from . import chhaya_film as cf
    what, row = cf.actor(str(naam)), kosh.get(cf.norm(naam)) or {}
    if what:
        return what, cf.COLOUR.get(what, "gold")
    return ("dot", cf.colour_of(row)) if row.get("scale") in CHHOTI else ("", "")


def galti(e: dict, verb: str, world: dict, states: list, text: str, kosh: dict) -> list:
    """What is wrong in one entry of the form (after its names were looked for)."""
    from . import chhaya_film
    out, whole = [], lambda x, a, b: isinstance(x, int) and not isinstance(x, bool) and a <= x <= b
    kind = lambda x: bool(kya(x, kosh)[0])
    if verb == "chale" and (e.get("se") or e.get("kitne") or e.get("phir")):
        if not chhaya_film.part_of(world, e["chale"]) and not kind(e["chale"]):
            out.append(f"{e['chale']!r} is nothing that BIE draws (a molecule, an ion, an electron, light, water); say it with likho, chamke or haalat")
        if not e.get("se") and not kahan(world, e["chale"]):
            out.append("chale needs se (from where)")
        if e.get("phir") and e["phir"] not in PHIR:
            out.append(f"phir is one of {', '.join(PHIR)}")
        if e.get("kitne") is not None and not whole(e["kitne"], 1, EK):
            out.append(f"kitne is a whole number, 1 to {EK}")
    if verb == "ginti":
        if not kind(e["ginti"]):
            out.append(f"{e['ginti']!r} is nothing that BIE draws (a molecule, an ion, an electron); say it with haalat or likho")
        if not e.get("par"):
            out.append("ginti needs par (in which place)")
        if not whole(e.get("kitne"), 0, SABSE) or not whole(e.get("pehle", e.get("kitne")), 0, SABSE):
            out.append(f"pehle and kitne are whole numbers, 0 to {SABSE}")
        elif not e["kitne"] and not e.get("pehle"):
            out.append("none of it before and none after: nothing is seen")
    if verb == "badle":
        sides = [e.get("badle"), e.get("ban")]
        if any(not isinstance(x, list) or not 1 <= len(x) <= 10 for x in sides):
            out.append("badle and ban are lists of one to ten things")
        else:
            out += [f"{x!r} is nothing that BIE draws" for side in sides for x in side if not kind(x)]
        if not e.get("par"):
            out.append("badle needs par (where)")
    if verb == "haalat" and naam_haalat(e["haalat"]) not in states:
        out.append(f"{e['haalat']!r} is no drawn state of this picture ({', '.join(states) or 'it has one only'})")
    if verb == "dabaav":
        if not ghera_ka(world, e["dabaav"]):
            out.append(f"{e['dabaav']!r} has no outline to press on: give it in jagah with its ghera")
        if e.get("disha", "bahar") not in ("bahar", "andar"):
            out.append("disha is bahar or andar")
    speed = e.get("chaal")
    if speed is not None and not all(x in CHAAL for x in (speed if isinstance(speed, list) and len(speed) == 2 else [speed] if isinstance(speed, str) else [None])):
        out.append(f"chaal is {', '.join(CHAAL)}, or two of them [before, after]")
    if isinstance(e.get("kaata"), str) and not chhaya_film.on_word(text, e["kaata"]):
        out.append(f"the line does not say {e['kaata']!r} (kaata: the word on which the words are struck out)")
    return out


def naam_haalat(x) -> str:
    return re.sub(r"\.(png|jpe?g|webp)$", "", str(x or "").rsplit("/", 1)[-1])


# ---- the picture's own states ------------------------------------------------------------------------------------------------
def raasta(a: str, b: str) -> list:
    """The states from one to another, both of them: through those drawn between them ("cell-1" to "cell-4" by 2 and 3), or straight; the one alone when it stands there already."""
    ma, mb = STATE.match(a), STATE.match(b)
    if not ma or not mb or ma.group(1) != mb.group(1):
        return [a, b] if a != b else [b]
    i, j = int(ma.group(2)), int(mb.group(2))
    return [f"{ma.group(1)}-{k}" for k in range(i, j + (1 if j >= i else -1), 1 if j >= i else -1)]


def haalatein(film: dict, said: dict, flips: dict, base: dict, likhi=()) -> dict:
    """flips.json with the states that the form asks for: on its line the picture goes there from the state in which it stands, on its word ("par"), and stays so to the shot's end. ``said``: {line: [[state, word], ...]}, of several the line begins as the first; ``base``: {shot id: the state its picture is}. ``likhi``: the lines that the form has written (as text): what the plan had changed on them before is theirs to say now."""
    likhi = {str(x) for x in likhi}
    lines, par, n = dict((flips or {}).get("lines") or {}), dict((flips or {}).get("par") or {}), 0
    for shot in film.get("shots") or []:
        sid, now, mine = str(shot.get("id")), "", False
        for k, s in enumerate(shot.get("sentences") or []):
            n += 1
            key = f"{sid}|{k}"
            was = [naam_haalat(x) for x in lines.get(key) or []]
            want = said.get(n) or said.get(str(n))
            start = now or base.get(sid) or ""
            if want:
                start = want[0][0] if len(want) > 1 else start or (was[0] if was else want[0][0])
                way = [start]
                for state, _ in want[1:] if len(want) > 1 else want:
                    way += raasta(way[-1], state)[1:]
                lines[key], now, mine = [f"{x}.png" for x in way], way[-1], True
                par.pop(key, None)
                if want[-1][1] and len(way) > 1:
                    par[key] = want[-1][1]
            elif mine and was and str(n) not in likhi:
                if was[0] != now:                                        # the plan's own change after it: it sets out from where the picture stands now
                    was = [*raasta(now, was[0]), *was[1:]]
                lines[key], now = [f"{x}.png" for x in was], was[-1]
            elif mine:
                lines[key] = [f"{now}.png"]
            elif was:
                now = was[-1]
    return {**(flips or {}), "lines": lines, **({"par": par} if par else {})}


def shabd_par(film: dict, flips: dict, rows: list) -> dict:
    """flips.json with the word on which each change of the picture comes, where nobody has said it yet: the line's own word of what happens (``shabd``)."""
    from .chhaya_film import on_word
    by, par, n = {int(r.get("n") or 0): r for r in rows}, dict(flips.get("par") or {}), 0
    for shot in film.get("shots") or []:
        for k, s in enumerate(shot.get("sentences") or []):
            n += 1
            key, way = f"{shot.get('id')}|{k}", (flips.get("lines") or {}).get(f"{shot.get('id')}|{k}") or []
            word = on_word(str(s.get("roman") or ""), (by.get(n) or {}).get("shabd") or "")
            if len(way) > 1 and way[0] != way[-1] and word and key not in par:
                par[key] = word
    return {**flips, "par": par} if par else flips


# ---- shown ---------------------------------------------------------------------------------------------------------------------
def dikhao(w, s: dict, row: dict, world: dict, text: str, e: dict, verb: str, sid: str, on: str) -> bool:
    """One entry of the form on a painted picture put into the line ``s``; False: it is one of the form's older words, which ``by_karo`` shows itself."""
    from . import chhaya_film as cf
    if verb == "chale":
        if cf.part_of(world, e["chale"]) or not (e.get("se") or e.get("kitne") or e.get("phir") or e.get("chaal")):
            return False
        return _chale(s, world, text, e, sid, on, w.vastu)
    if verb == "ginti":
        (what, rang), at = kya(e["ginti"], w.vastu), kahan(world, e.get("par"))
        kitne, pehle = int(e.get("kitne") or 0), int(e.get("pehle", e.get("kitne")) or 0)
        speed = e.get("chaal") or "dheema"
        speed = speed if isinstance(speed, list) else [speed, speed]
        if not what or not at or not max(kitne, pehle):
            return True
        size = 1.6 if max(kitne, pehle) <= 6 else 1.3
        spots, size = baitho(world, e["par"], at, max(kitne, pehle), what, cf.fit_size(what, size))
        row_ = {"id": f"{cf.norm(e['ginti'])}|{cf.norm(e['par'])}", "what": what, "colour": rang, "spots": spots, "pehle": pehle, "kitne": kitne, "size": size,
                "chaal": [CHAAL[speed[0]], CHAAL[speed[1]]], "on": on, **({"chamak": 1} if e.get("chamak") else {})}
        for k in ("aaye", "jaaye"):
            if e.get(k) and kahan(world, e[k]):
                row_[k] = [round(c, 1) for c in kahan(world, e[k])]
        s.setdefault("dher", []).append(row_)
        if e.get("rahe"):
            w.dher_khade[(cf.norm(row.get("duniya")), row_["id"])] = {**row_, "pehle": kitne, "chaal": [row_["chaal"][1]] * 2, "on": ""}
        else:
            w.dher_khade.pop((cf.norm(row.get("duniya")), row_["id"]), None)
        return True
    if verb == "badle":
        at = kahan(world, e.get("par"))
        sides = [[(k, sum(cf.actor(str(y)) == k for y in side)) for k in dict.fromkeys(cf.actor(str(x)) for x in side) if k] for side in (e.get("badle") or [], e.get("ban") or [])]
        if at and all(sides):
            have = len(s["reacts"])
            w.reaction(s, dict(row, cheezein=[]), world, *sides)
            for r in s["reacts"][have:]:
                dx, dy = at[0] - r["at"][0], at[1] - r["at"][1]
                dx, dy = max(-40.0, min(40.0, dx)), max(-36.0, min(26.0, dy))
                move = lambda p: [cf._clip(p[0] + dx, 6, 94), cf._clip(p[1] + dy, 8, cf.BAND_TOP - 4)]
                r["at"] = move(r["at"])
                r["inputs"] = [dict(i, came="", **{"from": move(i["from"])}) for i in r["inputs"]]      # (its maker says from where it comes, where it matters)
                r["outputs"] = [dict(o, to=move(o["to"]), **({} if e.get("rahe") else {"till": 0})) for o in r["outputs"]]
        return True
    if verb == "haalat":
        w.haalat.setdefault(int(row.get("n") or 0), []).append([naam_haalat(e["haalat"]), on])
        return True
    if verb == "dabaav":
        poly, zor = ghera_ka(world, e["dabaav"]), max(1, min(3, int(e.get("zor") or 2)))
        if len(poly) >= 3:
            c = [sum(q[0] for q in poly) / len(poly), sum(q[1] for q in poly) / len(poly)]
            for k in range(TEER):
                a = 2 * math.pi * (k + .5) / TEER
                d = (math.cos(a), math.sin(a))
                far = cf._ray(poly, c, d)
                if not far:
                    continue
                ends = [far * (.9 - .17 * zor), far * .95] if e.get("disha", "bahar") == "bahar" else [far * (1.06 + .17 * zor), far * 1.05]
                s["sketch"].append({**cf.sk(f"{sid}~{k}", "arrow", [[cf._clip(c[0] + r * d[0], 2, 98), cf._clip(c[1] + r * d[1], 2, cf.BAND_TOP)] for r in ends], "red", on), "mota": zor})
        return True
    if verb == "chamke" and not world.get("vastu_now"):
        poly = ghera_ka(world, e["chamke"])
        if len(poly) < 3:
            return False
        s["sketch"].append(cf.sk(sid, "area", poly, "gold", on))
        return True
    return False


def _chale(s: dict, world: dict, text: str, e: dict, sid: str, on: str, kosh: dict) -> bool:
    from . import chhaya_film as cf
    (what, rang), n, phir = kya(e["chale"], kosh), max(1, min(EK, int(e.get("kitne") or 1))), e.get("phir") or "rahe"
    a, b = kahan(world, e.get("se")) or kahan(world, e["chale"]), kahan(world, e.get("tak"))
    if not a or not b or not what:
        return True
    clip = lambda p: [cf._clip(p[0], 2, 98), cf._clip(p[1], 2, cf.BAND_TOP)]
    if what == "light":                                                  # light goes as rays, side by side, from where it comes to what it falls on
        d = math.hypot(b[0] - a[0], (b[1] - a[1]) * .5625) or 1.0
        nx, ny = -(b[1] - a[1]) * .5625 / d, (b[0] - a[0]) / d
        for i in range(n):
            k = KIRAN * (i - (n - 1) / 2)
            s["sketch"].append({**cf.sk(f"{sid}~{i}", "arrow", [clip([a[0] + .45 * k * nx, a[1] + .45 * k * ny / .5625]), clip([b[0] + k * nx, b[1] + k * ny / .5625])], "gold", on), "mota": 1})
        return True
    speed = e.get("chaal") if isinstance(e.get("chaal"), str) else ""
    ms = round(max(1400.0, min(4200.0, .5 * cf.seconds(text) * 1000)) * {"tez": .6, "dheema": 1.6}.get(speed, 1.0))
    size = round(cf.fit_size(what, 2.0 if n == 1 else 1.6), 2)
    one = {"what": what, "colour": rang, "label": "", "loop": False, "to": "", "by": "", "size": size, "on": on}
    if phir == "rahe":
        ends, one["size"] = baitho(world, e["tak"], b, n, what, size) if n > 1 else ([b], size)
        for i, end in enumerate(ends):
            s["moves"].append({**one, "points": [clip([a[0] + (i % 3 - 1) * (2.2 if n > 1 else 0), a[1] + (i // 3) * 2.4]), clip(end)], "count": 1, "ms": ms, "stay": True, "der": round(.28 * i, 2), **({} if e.get("rahe") else {"till": 0}),
                               **({"how": speed} if speed else {})})
    else:
        if phir in ("laute", "atke"):                                    # it does not get through: it comes up to the place, and not into it (the CO₂ that was stopped lay on the water that stood in the pore)
            far = math.hypot(b[0] - a[0], (b[1] - a[1]) * .5625)
            k = max(.5, 1 - 4.5 / far) if far else 1
            b = [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k]
        s["moves"].append({**one, "points": [clip(a), clip(b)], "count": n, "ms": ms, "how": PHIR[phir]})
    if what == "dot":                                                    # a bead says what it is once, where it has come, and only on this line
        s["pins"].append({"label": str(e["chale"])[:24], "x": cf._clip(b[0]), "y": cf._clip(b[1], 4, cf.BAND_TOP), "card": False, "bubble": False, "passing": True})
    return True


def baitho(world: dict, naam, at: list, n: int, what: str, size: float) -> tuple:
    """(where n of a thing stand in a place, each to be told from the next; the size they are drawn at): inside its outline, drawn smaller when they would not find room there, or in rows round its point."""
    for k in (1.0, .85, .72):
        if got := _andar(world, naam, at, n, what, size * k):
            return got, round(size * k, 2)
    return _kataar(at, n, what, size), size


def _naap(what: str, size: float, n: int) -> tuple:
    from . import chhaya_film as cf
    w, h = cf.body(what) if cf.body(what)[0] else (2.4, 2.4)
    size = max(size, 3.4 / max(w, h))                                    # (the player draws nothing smaller than it can be seen: ``FLOOR``)
    return w * size + 1.1, h * size / .5625 + (4.6 if n <= 3 else 2.2)      # (of a few each bears its name under it)


def _andar(world: dict, naam, at: list, n: int, what: str, size: float) -> list:
    from . import chhaya_film as cf
    poly, (wide, tall) = ghera_ka(world, naam), _naap(what, size, n)
    if len(poly) >= 3:
        xs, ys = [q[0] for q in poly], [q[1] for q in poly]
        inside = [[round(min(xs) + wide * (i + .5 + .25 * (j % 2)), 1), round(min(ys) + tall * (j + .5), 1)] for j in range(int((max(ys) - min(ys)) / tall) + 1) for i in range(int((max(xs) - min(xs)) / wide) + 1)]
        inside = [q for q in inside if cf.in_poly(poly, q) and cf._edge(poly, q) >= 1.0 and 3 <= q[0] <= 97 and 4 <= q[1] <= cf.BAND_TOP - 2]
        if len(inside) >= n:                                             # those nearest to the place's own point, the first ones in the middle: these stay when the others go
            return sorted(inside, key=lambda q: math.hypot(q[0] - at[0], (q[1] - at[1]) * .5625))[:n]
    return []


def _kataar(at: list, n: int, what: str, size: float) -> list:
    from . import chhaya_film as cf
    wide, tall = _naap(what, size, n)
    columns = max(1, min(n, 4 if n > 4 else n))
    rows = -(-n // columns)
    x0, y0 = min(max(at[0], 4 + wide * columns / 2), 96 - wide * columns / 2), min(max(at[1], 5 + tall * rows / 2), cf.BAND_TOP - 2 - tall * rows / 2)
    spots = [[round(x0 + (i % columns - (min(columns, n - i // columns * columns) - 1) / 2) * wide, 1), round(y0 + (i // columns - (rows - 1) / 2) * tall, 1)] for i in range(n)]
    return sorted(spots, key=lambda q: math.hypot(q[0] - at[0], (q[1] - at[1]) * .5625))


def khade(w, s: dict, row: dict) -> None:
    """The things that an earlier line left standing in this world (``rahe``) stand there on this line too."""
    from . import chhaya_film as cf
    have = {d["id"] for d in s.get("dher") or []}
    for (world, sid), d in w.dher_khade.items():
        if world == cf.norm(row.get("duniya")) and sid not in have and d["kitne"]:
            s.setdefault("dher", []).append(dict(d))


def nazar(s: dict) -> dict | None:
    """Where the camera looks on a line of the form that does not say it: near all that the line shows, and never so near that any of it is cut off; None when it shows nothing at a place."""
    pts = [p for m in s["moves"] for p in m["points"]] + [p for d in s.get("dher") or [] for p in [*d["spots"], *([d["aaye"]] if d.get("aaye") else []), *([d["jaaye"]] if d.get("jaaye") else [])]]
    pts += [p for r in s["reacts"] for p in [r["at"], *(i["from"] for i in r["inputs"]), *(o["to"] for o in r["outputs"])]]
    pts += [p for x in s["sketch"] for p in x.get("points") or []]
    if not pts:
        return None
    x0, x1, y0, y1 = min(p[0] for p in pts), max(p[0] for p in pts), min(p[1] for p in pts), max(p[1] for p in pts)
    z = max(1.0, min(1.5, 72 / max(x1 - x0 + 10, 1), 58 / max(y1 - y0 + 14, 1)))
    half = 50 / z
    return {"x": round(min(max((x0 + x1) / 2, half), 100 - half), 1), "y": round(min(max((y0 + y1) / 2, half), 100 - half), 1), "scale": round(z, 2)}
