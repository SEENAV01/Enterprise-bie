"""The shelf of a book's living worlds: a heading that speaks again of the place of an earlier heading goes back into that very world (31 December 2026).

Why. Heading 11.6.2 begins "Ab Z scheme yaad karo, jo hum pehle padh chuke hain" and stays there for thirty-nine lines. BIE has that world: it was made for 11.6, with its picture, its parts and their law. But each heading knew its own worlds only, so the
Z scheme was painted once more and an electron went over the new painting as a ball on a line. Of those thirty-nine lines the world of 11.6 can show thirty-two. A teacher who says "remember" points at the same drawing.

What: ``bie/brain/almaari/duniya.json`` says, book by book, which run holds the living world of which heading, picture and all. ``pehle`` gives the headings before this one; ``lao`` takes their worlds from where this heading's own run lies, and lays them
beside its own (``dhaara_shot``); ``isi_jagah`` says whether a place that this heading's form speaks of is that world. It is a matter of place and not of likeness: most of the world's parts are named in it, and none of them is said to be missing there
("PS II ki khaali jagah": the stroma lamellae have no PS II, and a world that shows one there would teach what is false).

A world comes onto the shelf by a reviewed change, when it has its picture. No subject is known here, no AI is asked."""
from __future__ import annotations

import json
import re
from pathlib import Path

FILE = Path(__file__).with_name("almaari") / "duniya.json"
SCHEMA = "bie.duniya-almaari/1"
NAHI = re.compile(r"(?i)\b(?:khaali|khali|nahi|bina|band|gayab)\b")      # a place that a form calls so holds nothing of that name
ITNE, HISSA = 3, .6                                   # so many of a world's parts are named among the form's places, and so great a share of them, or it is another place
DIKHE = .75                                           # and of the lines that ask to see something, so many are seen in it


def kram(heading) -> tuple:
    """A heading's number, to be compared: "11.6.2" -> (11, 6, 2); () when it has none."""
    got = re.match(r"\s*(\d+(?:\.\d+)*)", str(heading or ""))
    return tuple(int(x) for x in got[1].split(".")) if got else ()


def pehle(course: str, heading, shelf: dict | None = None) -> list:
    """The headings of this book that come before this one and have a living world: [{"h", "run"}], the nearest first."""
    shelf = shelf if shelf is not None else json.loads(FILE.read_text(encoding="utf-8"))
    here = kram(heading)
    rows = [r for r in shelf.get("duniyaen") or [] if r.get("kitaab") and str(r["kitaab"]).lower() in str(course or "").lower() and kram(r.get("h"))]
    return sorted((r for r in rows if here and kram(r["h"]) < here), key=lambda r: kram(r["h"]), reverse=True)


def lao(course: str, heading, source: str, read_json, read_bytes, shelf: dict | None = None) -> list:
    """The living worlds of the headings before this one, as rows of a plan (``dhaara_shot.lao``) with "pehle": the heading each belongs to. ``source``: where this heading's own run lies; the others lie beside it. ``read_json``, ``read_bytes``: (a run's
    address, a file's name). A run that cannot be read gives nothing, and the film is made as it was."""
    from . import dhaara_shot
    out, root = [], str(source).rstrip("/").rsplit("/", 1)[0]
    for row in pehle(course, heading, shelf):
        base = f"{root}/{row['run']}"
        try:
            got = dhaara_shot.lao(lambda name: read_json(base, name), lambda name: read_bytes(base, name))
        except dhaara_shot.APNI_GALTI:
            raise
        except Exception:
            continue
        mark = "h" + "-".join(map(str, kram(row["h"])))
        out += [{**k, "id": f"{mark}-{k['id']}", "pehle": str(row["h"]), "ghar": "", "naqshe": []} for k in got["khel"]]
    return out


def isi_jagah(world: dict, slip: dict, sikhe: dict | None = None) -> bool:
    """Is this place of a form the very place of that living world? ``sikhe``: what the form calls its parts (``ghatna_film.raaste_se``)."""
    from . import ghatna_film
    from .saancha import ghatna
    p = ghatna_film.gk.ek_ling(slip)
    model = ghatna.se_parchi(p)
    naam, parts = ghatna_film.Naam(p, model), {h["id"] for h in model["hisse"]}
    for name, id_ in (sikhe or {}).items():
        naam.seekho(name, id_)
    khol = lambda ids: {q for i in ids for q in naam.samooh.get(i, [i])} & parts
    if str(world.get("scale")) == "abstract":            # a scale, a board, the shape of a Z: a drawing about the place, and not the place
        return False
    kaun = lambda j: set().union(*[naam.kaun(x) for x in [j, *re.split(r"[()]", j)] if x.strip()])      # "PS I (P 700)": both of them
    said = [(str(j), khol(kaun(str(j)))) for j in world.get("jagahen") or []]
    if any(got and NAHI.search(j) for j, got in said):
        return False
    named = set().union(*[got for _, got in said]) if said else set()
    return len(named) >= ITNE and len(named) >= HISSA * len(parts)


def naam_ke(world: dict, slip: dict) -> dict:
    """{what this heading's form calls a place of that world: what the world's own picture calls it}: "electron kadi" is its "Cytochrome kadi", "NADP⁺" lies in its "Stroma". So a line of that place that the world itself cannot tell still finds its places
    on the world's picture, and no second painting is asked for."""
    from . import ghatna_film
    from .saancha import ghatna
    p = ghatna_film.gk.ek_ling(slip)
    model = ghatna.se_parchi(p)
    naam, own, out = ghatna_film.Naam(p, model), {h["id"]: h["naam"] for h in model["hisse"]}, {}
    kahan = {h["naam"]: h.get("kahan") or h["naam"] for h in p["hisse"]}
    for said in world.get("jagahen") or []:
        ids = sorted(naam.kaun(said), key=lambda i: ("f@&=".find(i[0]), i))
        for i in ids[:1]:
            if i[0] == "=":                              # a thing: where it lies
                i = next(("@" + n for n, r in p["jagah"].items() if i[1:] in {**(r.get("hai") or {}), **(r.get("seat") or {})}), "")
            if i[:1] == "@":
                out[str(said)] = p["jagah"][i[1:]].get("kahan") or p["jagah"][i[1:]].get("naam")
            elif i[:1] == "f":
                out[str(said)] = kahan[own[i]]
    return out


def liye_gaye(plan: dict) -> list:
    """The living worlds that a film has to do with: the heading's own, and of the earlier ones those that are gone back into, for a whole place or for a few lines (a round that is told in another place: the film of 11.7.2 e stopped when that world was put away)."""
    used = {s["id"] for s in (plan.get("shots") or {}).values()}
    return [k for k in plan["khel"] if not k.get("pehle") or k.get("gharon") or k["id"] in used]


def zinda(khel: list) -> list:
    """The living worlds that a film's lines have to do with, for the lines of the same place that stand on their picture (``chitra_suchi.film_ke``): [{"id", "ghar", "world": its map, with this heading's names for its places beside its own}]."""
    out = []
    for k in khel:
        world = k.get("world") or {}
        at = world.get("at") or {}
        for ghar in k.get("gharon") or [k.get("ghar")]:
            more = {said: at[own] for said, own in ((k.get("naam_ke") or {}).get(str(ghar)) or {}).items() if own in at and said not in at}
            out.append({"id": k["id"], "ghar": ghar, "world": {**world, "at": {**at, **more}} if more else k.get("world")})
    return out


def chuno(world: dict, shelf: list, kahi) -> tuple | None:
    """Of the shelf's worlds the one in which most of this place's lines are seen: (its row, the lines, its film), or None. ``kahi``(row): what the script says on the lines of this place."""
    from . import dhaara_shot, ghatna_film
    best = None
    for k in shelf:
        try:
            if not isi_jagah(world, k["parchi"], k.get("sikhe")):
                continue
            said = kahi(k)
            film = ghatna_film.banao(k["parchi"], said, seekha=k.get("sikhe")) if len(said) >= dhaara_shot.KAM else None
        except dhaara_shot.APNI_GALTI:
            raise
        except Exception:                            # a world whose film cannot be made takes nothing
            continue
        got = [v for v in dhaara_shot.dikhta(film).values() if v is not None] if film else []
        if sum(got) >= dhaara_shot.KAM and sum(got) >= DIKHE * len(got) and (best is None or sum(got) > best[0]):
            best = (sum(got), k, said, film)
    return best[1:] if best else None
