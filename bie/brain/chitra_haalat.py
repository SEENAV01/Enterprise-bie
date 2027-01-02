"""The states of a heading's pictures (1 January 2027; NIYAM TG-217).

A heading's pictures are drawn once for all its films (``chitra_suchi``): that made a film four times as fast and took from it what it needs most. A pore that is always open cannot shut on its word; of the 41 lines of the blind film
of 11.10.4 the one who watched without the voice understood 15 when its pictures had states, and 7 when they had none. A third of that heading's 150 lines change the painted thing itself.

So each world of which a line says that it opens, droops, fills or empties gets its states ordered with its picture: the writer is asked once for all films (``poochho``), each state is drawn as an edit of the first picture
(``tools/vm_khel_tasveer.py``), so that it is the same thing in the same place at full size, and what the edit changed by the way is put back to what it was (``jodo``): between two states nothing moves but what the line speaks of. A film
then finds which state stands on each of its lines, and on which the picture goes from one to another (``flips``). No subject is known here."""
from __future__ import annotations

import functools
import json
import re
from pathlib import Path

from .chhaya_film import APNI, measuring, norm

BADALNA = ("roop badalna", "khulna-band", "bharna-khaali")      # the kinds of happening in which the painted thing itself becomes another
SABSE = 4                                                        # states of one picture, the first among them

POOCHHO = """You are BIE's writer. Each world of heading {title} below is ONE picture that serves all films of the heading. In it the painted thing itself becomes another on some lines (marked *): something opens and shuts, droops, swells, goes flat, dries.
BIE's code moves, counts, lights and writes things on a picture, and lowers water in a vessel; it cannot bend or open what is painted. So every state is a picture of its own, drawn by an image model as an edit of the first one. Say which states each
world needs and where. Open no other file.

- The first picture (its order stands below) is the first state. Name it, then one to three more, in the order in which one becomes the next: from the first to the third the picture passes through the second. As few as the lines need: open and shut are two;
  a thing that goes slowly and in stages has one between.
- "hai": what is different from the first picture, for the image model: English, 8 to 45 words, the thing by what it looks like, its shape, size and where it lies now. Only what changes; everything else stays as it is. The change must be seen at a glance on
  a small screen: a shut pore has no slit left at all; a drooping leaf hangs straight down. No words, signs, arrows, molecules or drops: these are BIE's own.
- A line that tells how a thing came to be so ("its leaves go limp and hang down") needs the state before it too, though no line shows the thing standing in it: the leaves firm. What is drooped from the first cannot be seen to droop. When the first
  picture shows the thing as it has become (its order says "leaves droop"), the state before it has "pehle": 1 beside its "hai"; it is not counted among the others, and "kab" says on that line that it goes from it to the first.
- What does it is at work too. When something in the picture brings the change about (a pump's handle, a lever, a hand, a flame under a pot), it stands otherwise in each state, and "hai" says how: the handle pulled right up while the tyre is flat, pressed
  down when it is full. "baar" beside "hai": how many times it works until the change is done (a pump three, a switch one; leave it out where nothing in the picture does it).
- "kab": for each film the lines on which the state is another than on the line before it in that world: {{"<film>": {{"<line>": ["<state>"]}}}}. One state: it stands so from that line's beginning. Two: it goes from the first to the second on that line's own
  word. A film's first line in the world stands in the first state when nothing is said. Read every line: on a line that says "the pore is shut, so CO₂ turns back" the shut state stands, though nothing shuts there. After what was only supposed or compared,
  say where it goes back.
- Where something "goes on behind the lines" of a world (vapour that leaves the pore), a state in which it does not go on says so: "ruka": 1. Nothing streams through what is shut.
- When all that changes in a world is BIE's own (grains that are counted, a meter, water that sinks in a jar, a word), no state is needed: {{"world": "...", "ek_hi": "<why, a few words>"}}.

THE WORLDS:
{duniya}

Write {work}/haalat.json: {{"worlds": [{{"world": "<the world, as written here>", "haalat": [{{"naam": "<one or two words>"}}, {{"naam": "...", "hai": "..."}}], "kab": {{...}}}}]}}, one for each world. Then reply DONE."""
PHIR = """BIE's code read {work}/haalat.json and found this; correct the file, change nothing else, then reply DONE:
{problems}"""
NAYI = ("The attached picture, in which only this is different: {hai} Everything else, every other object, its place and its size, the framing, the light and the colours, is exactly as in the attached picture. No text, letters, arrows or signs.")


def kaunsi(films: dict) -> dict:
    """{world: [{"film", "n", "bol", "dekhna", "badle"}]}: the worlds of a heading whose painted thing changes on some line, with all their lines over all films. ``films`` as in ``chitra_suchi.maang``."""
    out: dict = {}
    for film, (shadow, lines) in films.items():
        own = {norm(x) for x in measuring(shadow)}
        for r in shadow.get("lines") or []:
            world, n = str(r.get("duniya") or ""), int(r.get("n") or 0)
            if not world or norm(world) in own or world.startswith(APNI) or not 0 < n <= len(lines):
                continue
            to = next((w for w in out if norm(w) == norm(world)), world)
            out.setdefault(to, []).append({"film": film, "n": n, "bol": str(lines[n - 1]["roman"]), "dekhna": str(r.get("dekhna") or ""), "badle": r.get("kriya") in BADALNA})
    return {w: rows for w, rows in out.items() if any(x["badle"] for x in rows)}


def sab(picture: dict) -> list:
    """[(its number, the state), ...] of a picture: the first picture is 1, those after it 2 and on, and what the thing was before the first ("pehle") is 0."""
    return [*([(0, picture["pehle"])] if picture.get("pehle") else []), *enumerate(picture.get("haalat") or [], 1)]


def _hoti(naam: str, text: str) -> bool:
    """A line says that the thing comes to be in this state, by the root of the state's name and what follows it: "latki" in "latak jaati hain", "lipte" in "gol lipat jaate hain"; not "khula" in "khule darwaze se"."""
    sookha = lambda w: re.sub(r"[aeiou]", "", re.sub(r"(.)\1", r"\1", w.lower()))
    words, mine = re.findall(r"[a-z]+", text.lower()), sookha((re.findall(r"[a-z]+", naam.lower()) or [""])[0])
    return len(mine) >= 3 and any(sookha(w) == mine and any(HOTI.match(x) for x in words[i + 1:i + 3]) for i, w in enumerate(words))


HOTI = re.compile(r"(?:ja(?:at|te|ta|ti|ye|kar)|ga(?:ya|yi|ye)|ho$|hot|hokar|hua|hui|hue|pad|lagt|uth)")      # what follows the root when something comes to be so


def pehle_bina(rows: list, picture: dict) -> list:
    """Of a world whose states are told: the lines, one in a film, that tell how the thing came to be as its first picture shows it, when it stands so already and no state is told from which it comes. [{"film", "n", ...}] as in ``kaunsi``. On 11.10.4 b's line 26
    the leaves "droop and hang down", and hung from the line's beginning."""
    if not picture.get("haalat") or picture.get("pehle"):
        return []
    told, out, done = picture.get("kab") or {}, [], set()
    for x in rows:
        if x["film"] in done:
            continue
        if str(x["n"]) in {str(n) for n in told.get(x["film"]) or {}}:       # from here on it is told how the thing stands
            done.add(x["film"])
        elif x["badle"] and _hoti(str(picture["haalat"][0].get("naam") or ""), x["bol"]):
            out.append(x)
            done.add(x["film"])
    return out


def jodo_pehle(picture: dict, row: dict, lines: list) -> dict:
    """What a second asking adds to a picture whose states are drawn: the state before the first, and for these lines from which state it goes to which. Its states stay as they are, word for word, and so do their pictures. {} when it adds nothing."""
    names = {k: norm(s.get("naam")) for k, s in sab(row)}
    mine = {norm(s.get("naam")): k for k, s in sab({**picture, **({"pehle": row["pehle"]} if row.get("pehle") else {})})}
    kab = {f: dict(by) for f, by in (picture.get("kab") or {}).items()}
    for x in lines:
        said = (row.get("kab") or {}).get(x["film"]) or {}
        new = [mine.get(names.get(k)) for k in said.get(x["n"]) or []]
        if len(new) < 2 or None in new:
            continue
        kab.setdefault(x["film"], {})[x["n"]] = new
        for n, way in said.items():                                      # and how it stood on the film's lines before that one
            if n < x["n"] and len(way) == 1 and mine.get(names.get(way[0])) == new[0]:
                kab[x["film"]].setdefault(n, [new[0]])
    used = any(0 in way for by in kab.values() for way in by.values())
    added = any(str(x["n"]) in {str(n) for n in kab.get(x["film"]) or {}} for x in lines)
    return {"kab": {f: dict(sorted(by.items(), key=lambda q: int(q[0]))) for f, by in kab.items()}, **({"pehle": row["pehle"]} if used else {})} if added else {}


def poochho(want: dict, orders: dict, title: str, work, flows: dict | None = None, hain: dict | None = None) -> str:
    """The question for the states. ``orders``: {world: the order of its picture}; ``flows``: {world: what goes on behind its lines}; ``hain``: {world: (its picture with the states it has, the lines that want to know from which state the thing comes)}."""
    rows, purani = [], {}
    for world, (p, lines) in (hain or {}).items():
        purani[world] = ("\n  its states are drawn: " + "; ".join(f"{s.get('naam')}{': ' + s['hai'] if s.get('hai') else ' (as its picture was ordered)'}" for _, s in sab(p)) + "\n  Give them again in this order, and all of \"kab\". It is asked because "
                         + ", ".join(f"{x['film']} {x['n']}" for x in lines) + " tells how the thing came to be as the first picture shows it: say in \"kab\" from which state it comes there, one of these or one with \"pehle\": 1.")
    for world, lines in want.items():
        rows.append(f"- {world}\n  its picture: {orders[world]}" + (f"\n  goes on behind the lines: {flows[world]}" if (flows or {}).get(world) else "") + purani.get(world, "") + "\n  its lines:\n" + "\n".join(f"    {x['film']} {x['n']}{' *' if x['badle'] else ''}: {x['bol']} [seen: {x['dekhna'] or '-'}]" for x in lines))
    return POOCHHO.format(title=title, work=work, duniya="\n".join(rows))


def parkho(got, want: dict) -> tuple:
    """({world: {"haalat": [{"naam", "hai", "ruka"}], "kab": {film: {line: [state's number, ...]}}} or {"ek_hi": why}}, [what is wrong in the answer])."""
    out, bad = {}, []
    rows = got.get("worlds") if isinstance(got, dict) else None
    for row in rows if isinstance(rows, list) else []:
        world = next((w for w in want if isinstance(row, dict) and norm(w) == norm(row.get("world"))), None)
        if world is None:
            bad.append(f"{str(row.get('world') if isinstance(row, dict) else row)[:60]}: no world of the list")
            continue
        states = [x for x in row.get("haalat") or [] if isinstance(x, dict)] if isinstance(row.get("haalat"), list) else []
        before = [x for i, x in enumerate(states) if x.get("pehle") in (1, True, "1") and (x.get("hai") or i)]      # what the thing was before its first picture
        states = [*before, *(x for x in states if not any(x is b for b in before))]
        if row.get("ek_hi") and len(states) < 2:
            out[world] = {"ek_hi": str(row["ek_hi"])[:160]}
            continue
        names, here = [norm(x.get("naam")) for x in states], []
        if not 2 <= len(states) <= SABSE or len(before) > 1 or len(before) == len(states):
            bad.append(f"{world}: {len(states)} states; two to {SABSE} are asked for, the first picture's own among them, or \"ek_hi\" with the reason")
            continue
        if len(set(names)) < len(names) or not all(names):
            here.append("each state needs a name of its own")
        for x in [*before, *states[len(before) + 1:]]:
            n = len(str(x.get("hai") or "").split())
            if not 5 <= n <= 70:
                here.append(f"{x.get('naam')}: \"hai\" has {n} words; 8 to 45 are asked for")
        kab, changes = {}, 0
        for film, by in (row.get("kab") if isinstance(row.get("kab"), dict) else {}).items():
            mine = {x["n"] for x in want[world] if x["film"] == film}
            if not mine:
                here.append(f"kab: no film {film} stands in this world")
                continue
            for n, way in (by if isinstance(by, dict) else {}).items():
                way = [way] if isinstance(way, str) else way if isinstance(way, list) else []
                at = [names.index(norm(x)) + 1 - len(before) for x in way if norm(x) in names]
                if not str(n).isdigit() or int(n) not in mine:
                    here.append(f"kab: {film} {n} is no line of this world")
                elif not at or len(at) != len(way) or len(at) > SABSE:
                    here.append(f"kab: {film} {n}: {way}: names of its states are asked for")
                else:
                    kab.setdefault(film, {})[int(n)] = at
                    changes += 1
        if not changes and not here:
            here.append("kab: it says for no line where the state changes")
        if here:
            bad += [f"{world}: {b}" for b in here]
            continue
        likho = lambda x, i: {"naam": str(x["naam"]).strip()[:40], **({"hai": " ".join(str(x["hai"]).split())} if i else {}), **({"ruka": 1} if x.get("ruka") in (1, True, "1") else {}), **({"baar": min(5, int(x["baar"]))} if i and str(x.get("baar") or "").isdigit() and int(x["baar"]) > 1 else {})}
        out[world] = {"haalat": [likho(x, i) for i, x in enumerate(states[len(before):])], **({"pehle": likho(before[0], 1)} if before else {}), "kab": {f: dict(sorted(by.items())) for f, by in kab.items()}}
    bad += [f"{w}: nothing is said of it" for w in want if w not in out and not any(b.startswith(f"{w}: ") for b in bad)]
    return out, bad


@functools.lru_cache(maxsize=1)
def sach() -> tuple:
    return tuple(json.loads((Path(__file__).resolve().parent / "haalat_sach.json").read_text(encoding="utf-8"))["rows"])


def sach_ke_saath(hai: str, hukm: str = "") -> str:
    """A state's order with what is true of the thing in that state (``haalat_sach.json``), once. ``hukm``: the order of the first picture, which says what is in it. A wilted leaf's cell was drawn with its contents shrunk away from a wall that stood as before (11.10.4 b, line 29): so it
    is in a strong solution, and not in a leaf that dries."""
    for row in sach():
        if row.get("sach") and row["sach"] not in hai and _lagta(row, hai, hukm):
            hai = f"{hai.rstrip()} {row['sach']}"
    return hai


def _lagta(row: dict, hai: str, hukm: str) -> bool:
    return bool(re.search(rf"(?i){row['cheez']}", f"{hukm} {hai}") and re.search(rf"(?i){row['haalat']}", hai) and not re.search(rf"(?i){row['nahi']}", f"{hukm} {hai}"))


def na_bane(hai: str, hukm: str = "") -> str:
    """Why a state cannot be drawn truly as an edit of its picture ("chhodo" in ``haalat_sach.json``), or "". A cell shrunk among neighbours that stay as they are was drawn twice with an empty gap round it."""
    return next((row["chhodo"] for row in sach() if row.get("chhodo") and hai and _lagta(row, hai, hukm)), "")


def baar(state: dict, hukm: str = "") -> int:
    """How many times what does it works until the change to or from this state is done: the writer's own word, else what is known of such a thing ("baar" in ``haalat_sach.json``); 1 when it goes in one."""
    return int(state.get("baar") or max([int(r["baar"]) for r in sach() if r.get("baar") and state.get("hai") and (r["sach"] in state["hai"] or _lagta(r, state["hai"], hukm))], default=1))


# ---- the picture half-way ------------------------------------------------------------------------------------------------------
RAAH = ("The attached picture a little later, on its way to this: {hai} It has gone half of that way and no further. Every part is the very same one as in the attached picture, grows or is fixed at the same place and has the same size, and stands half-way between how it stands "
        "there and how it will stand then, its surface and its colour too: what will hang straight down hangs halfway down. No part is added, lost or exchanged for another. Everything else, every other object, its place and its size, the framing, the light and the colours, is exactly as in the attached "
        "picture. No text, letters, arrows or signs.")


RAAH_AAGE = " The attached picture is on that way already: in this one it must be plainly further on than there."
NAZDEEK = .85               # how near to the other state, of what it was at first, the nearest picture on the way must be for the rest to melt (the wilting plant came to .77; 2 January 2027)
RAAH_TAK = 4                # pictures half-way drawn for one change, at most: a plant whose leaves must fall from level to hanging went only so far in one (2 January 2027)


def kahan_tak(shuru, kadi: list, ant) -> int:
    """How many of the pictures on the way are gone by when the last of them does not lie on the other state: as far as the one that is nearest to it, and only where that one is plainly nearer than the beginning (0: none is). What is left is small then, and melts."""
    from PIL import Image, ImageChops, ImageStat
    if len(kadi) < 2:
        return 0
    small = lambda f: Image.open(f).convert("RGB").resize((32, 18), Image.BOX)
    end = small(ant)
    far = [sum(ImageStat.Stat(ImageChops.difference(small(f), end)).mean) for f in (shuru, *kadi)]
    near = min(range(1, len(far)), key=far.__getitem__)
    return near if near > 1 and far[near] <= NAZDEEK * far[0] else 0


def ghulte(maps: dict) -> set:
    """{(the last picture on the way, the state)}: what is left between these two melts ("haalat_ghul" of the map), from either end."""
    return {tuple(sorted(pair)) for w in ((maps or {}).get("worlds") or {}).values() for pair in w.get("haalat_ghul") or []}


def raah_naam(pid: str, a: int, b: int, kadi: int = 1) -> str:
    """``kadi``: which of the pictures on the way, where it takes more than one."""
    return f"{pid}-{a}b{b}" + (f"-{kadi}" if kadi > 1 else "")


def raah_ke(row: dict) -> list:
    """The names of a change's pictures half-way, in the order in which the thing goes by them."""
    return [row["naam"], *(row.get("aur") or [])]


def raahen(kab: dict, hain) -> list:
    """The pairs of states that lie beside each other, each in the way in which the films let it go first ([1, 2] when none says): the half-way picture is drawn from the one in which it begins."""
    have, ways = sorted({1, *(int(k) for k in hain)}), [way for by in (kab or {}).values() for way in by.values() if len(way) > 1]
    out = []
    for a, b in zip(have, have[1:]):
        back = next((way[0] > way[-1] for way in ways if min(way) <= a and max(way) >= b), False)
        out.append((b, a) if back else (a, b))
    return out


def raah_hukm(p: dict, a: int, b: int, aage: bool = False) -> str:
    """The order of the picture half-way from state ``a`` to ``b``; the first state is told by the picture's own order. ``aage``: it is drawn from one that is on the way already."""
    to = dict(sab(p))[b]
    return RAAH.format(hai=str(to.get("hai") or f"{to.get('naam')}, as it was ordered at first: {p.get('prompt')}").strip()) + (RAAH_AAGE if aage else "")


def raah_se(flips: dict, maps: dict) -> dict:
    """flips.json with the pictures half-way ("haalat_raah" of the map: one, or all of them in their order) put between the states whose change goes by them."""
    ways = {tuple(k.split("|")): v for w in ((maps or {}).get("worlds") or {}).values() for k, v in (w.get("haalat_raah") or {}).items()}
    if not ways or not (flips or {}).get("lines"):
        return flips
    stem, out = (lambda f: str(f).rsplit("/", 1)[-1].rsplit(".", 1)[0]), {}
    for key, way in flips["lines"].items():
        new = list(way[:1])
        for a, b in zip(way, way[1:]):
            there, back = ways.get((stem(a), stem(b))) or [], ways.get((stem(b), stem(a))) or []
            there, back = ([x] if isinstance(x, str) else list(x) for x in (there, back))
            new += [*(f"{half}.png" for half in there or back[::-1]), b]
        out[key] = new
    return {**flips, "lines": out}


def naam(pid: str, k: int) -> str:
    """The name of a picture's state: the first picture is the first."""
    return f"{pid}-{k}"


def flips(pid: str, kab: dict, film: str, shots: list, world: str, hain) -> tuple:
    """({"<shot>|<line in it>": [frames]}, {shot: the state in which it opens}) for a film's shots of one world. ``hain``: the states that were drawn (the first always is); a change to one that was not stays where it is.
    Once a state is asked for, every line of the world says which one stands, so that a picture is never left in the state of a line before it by chance."""
    by, out, opens, now, hain = {int(n): way for n, way in (kab.get(film) or {}).items()}, {}, {}, 1, {1, *hain}
    mine = [s for s in shots if norm(s.get("world")) == norm(world)]
    if not by or len(hain) < 2:
        return {}, {}
    for s in mine:
        for k, n in enumerate(s.get("lines") or []):
            way = [x for x in by.get(int(n), [now]) if x in hain] or [now]
            if len(way) > 1:                                         # through the states that were drawn between them
                way = [way[0], *[x for a, b in zip(way, way[1:]) for x in (range(a + 1, b + 1) if b > a else range(a - 1, b - 1, -1)) if x in hain]]
            if k == 0:
                opens[s["id"]] = naam(pid, way[0])
            out[f"{s['id']}|{k}"] = [f"{naam(pid, x)}.png" for x in way]
            now = way[-1]
    return out, opens


def saath_ke(ghar: dict, film: str, shots: list) -> dict:
    """{a world: {line: [its state]}} for the lines on which the writer said nothing and the same thing stands shut (open, limp) in another picture already. Two pictures of one thing, the leaf from outside and from inside, had their guard cells shut on one line and open on
    the next (11.10.4 b, lines 19 and 20; 2 January 2027). ``ghar``: {world: {"naam": [its states' names, the first first], "hain": the states that were drawn, "kab": the writer's, "at": the names of its places}}. Two worlds go together in a state only when both call it
    by the same name and have a place of the same name; a room's door that is shut shuts no leaf."""
    nam = {w: {norm(n): k for k, n in enumerate(g.get("naam") or [], 1) if k == 1 or k in set(g.get("hain") or [])} for w, g in ghar.items()}
    at = {w: {norm(x) for x in g.get("at") or []} for w, g in ghar.items()}
    by = {w: {int(n): way for n, way in ((g.get("kab") or {}).get(film) or {}).items()} for w, g in ghar.items()}
    now, out, mine, liya = {w: 1 for w in ghar}, {}, {norm(w): w for w in ghar}, set()      # ``liya``: worlds that stand in a state taken from another
    for s in shots:
        w = mine.get(norm(s.get("world")))
        for n in (s.get("lines") or []) if w is not None else []:
            said = by[w].get(int(n))
            if not said:
                if w in liya:
                    out.setdefault(w, {})[int(n)] = [now[w]]
                continue
            now[w] = said[-1]
            liya.discard(w)
            name = next((x for x, k in nam[w].items() if k == said[-1]), None)
            for v in ghar:
                if v == w or not at[v] & at[w]:
                    continue
                if name in nam[v] and nam[v][name] != 1:
                    now[v] = nam[v][name]
                    liya.add(v)
                elif said[-1] == 1 and next((x for x, k in nam[v].items() if k == now[v]), None) in nam[w]:      # it is as at first again, and so is the other
                    now[v] = 1
                    liya.add(v)
    return out


# ---- what the edit changed by the way ------------------------------------------------------------------------------------------
FARAK, POORA = 14, 0.72            # a difference (of 255) that is a change and no grain; above this share of the picture it is another picture


def _farak(a, b):
    """Where two pictures differ: a mask (0 or 255) at 418 px, and its share. What differs everywhere alike (a shade of light) is no change."""
    import numpy as np
    from PIL import Image, ImageFilter
    small = lambda im: np.asarray(im.resize((418, 235), Image.BOX).filter(ImageFilter.GaussianBlur(1.6)), dtype=np.float32)
    x, y = small(a), small(b)
    y = y - np.median(y - x, axis=(0, 1))
    far = np.abs(y - x).max(axis=2) > FARAK
    mask = Image.fromarray((far * 255).astype("uint8")).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3))      # single specks go
    mask = mask.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(5))                                                # and holes are closed
    return mask, float((np.asarray(mask) > 0).mean())


def jodo(pehli, nayi) -> tuple:
    """(the new state with everything that it does not change taken from the first picture, the share of the picture that changed). An image model draws the whole picture again: a stone in the corner comes out another stone, and it would jump when the
    pore shuts. When nearly everything is another, the new picture is kept as it is."""
    import numpy as np
    from PIL import Image, ImageFilter
    pehli = pehli.convert("RGB")
    nayi = nayi.convert("RGB").resize(pehli.size, Image.LANCZOS) if nayi.size != pehli.size else nayi.convert("RGB")
    mask, share = _farak(pehli, nayi)
    if not 0 < share < POORA:
        return nayi, share
    a, b = np.asarray(pehli, dtype=np.float32), np.asarray(nayi, dtype=np.float32)
    outside = np.asarray(mask.resize(pehli.size, Image.NEAREST)) == 0
    shade = np.median((b - a)[outside], axis=0) if outside.any() else 0.0                                                        # the same light as round it
    nayi = Image.fromarray(np.clip(b - shade, 0, 255).astype("uint8"))
    soft = mask.filter(ImageFilter.MaxFilter(5)).resize(pehli.size, Image.BILINEAR).filter(ImageFilter.GaussianBlur(pehli.width / 160))
    return Image.composite(nayi, pehli, soft), share


# ---- is it the same picture, and is the change there -----------------------------------------------------------------------------
NAZAR = {"type": "object", "additionalProperties": False, "required": ["change", "same", "wrong", "moved"], "properties": {
    "change": {"type": "string", "enum": ["plain", "weak", "none"]}, "same": {"type": "boolean"}, "wrong": {"type": "string"},
    "moved": {"type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["name", "x", "y"], "properties": {"name": {"type": "string"}, "x": {"type": "number"}, "y": {"type": "number"}}}}}}
DEKHO = """Two pictures are attached: the first, and a second that was to be the same picture with only this changed: {hai}
change: is that change in the second picture "plain" (seen at once, also on a phone), "weak" (one has to search for it) or "none".
same: is all the rest the same place, the same objects, the same framing. Small differences of texture do not count.
wrong: one short line when something in the second picture is false in itself (a thing doubled, lost, fused, of another kind, written words), else empty. A detail of the change that is less strong than it was asked for is not false: when the change is plain, leave it empty.
moved: for each of these names the point where it is in the SECOND picture, in percent of the width (x) and height (y) from the top left, only when it lies more than 3 percent from where it was: {names}. A name that did not move is left out."""


def dekho(client, model: str, pehli, nayi, hai: str, at: dict) -> tuple:
    """({name: [x, y]} of what lies elsewhere in the new state, [what is wrong with it], the look's usage)."""
    import vm_studio
    from .studio import parse
    points = {k: v for k, v in at.items() if isinstance(v, list) and len(v) == 2 and not isinstance(v[0], (list, tuple))}
    names = "; ".join(f"{k} (was at {v[0]:g}, {v[1]:g})" for k, v in points.items()) or "none"
    reply = client.chat(model=model, messages=[{"role": "user", "content": [{"type": "text", "text": DEKHO.format(hai=hai, names=names)}, vm_studio.vision_part(pehli), vm_studio.vision_part(nayi)]}], schema=NAZAR)
    got = parse(reply.get("content", "")) or {}
    bad = [] if got.get("change") == "plain" else [f"the change is {got.get('change') or 'not told'}: it must be seen at a glance: {hai}"]
    bad += [] if got.get("same") is not False else ["the rest is not the same picture"]
    bad += [f"the picture itself: {str(got['wrong']).strip()[:200]}"] if re.search(r"\w", str(got.get("wrong") or "")) else []
    moved = {}
    for q in got.get("moved") or []:
        name = re.split(r"\s+\(was at", str(q.get("name") or ""))[0].strip() if isinstance(q, dict) else ""
        if name in points and all(isinstance(q.get(k), (int, float)) and 0 <= q[k] <= 100 for k in "xy"):
            moved[name] = [round(float(q["x"]), 1), round(float(q["y"]), 1)]
    return moved, bad, reply.get("usage") or {}
