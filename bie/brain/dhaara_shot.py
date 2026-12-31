"""The film stage's chain shots: where a heading has a chain with its game (``dhaara_parchi``, ``ghatna_khel``), its lines are played on that game's own world,
at the voice's pace (``ghatna_film``), and no AI writes what moves where (30 December 2026).

Why. ``ghatna_film`` makes a draft film of a chain from its game's diary, and the film player can play such a shot; the film stage itself still asked a maker,
line by line, for the same thing. TG-10: film, game and notes come from one form of the meaning. This is the join, the way the photo-look manch is joined
(``manch.on_stage``, ``manch.apply``):

1. ``lao``: the chain slips of the chhaya's run, each with the picture its game is played on (a run of the stage ``tasveer``; a world of BIE's own things needs none);
2. ``on_stage``: the lines of this film that the chain's world can show go to that world (``DUNIYA`` + its name): those of its own point, and those of the heading's other points that the form puts
   in the very same place (``ghar``); a line that speaks of something not in it keeps its own picture, and so does a chain that would hold fewer than two lines;
3. ``pictures``: the pictures as they are, for the work folder: the very ones of the game, nothing drawn again;
4. ``apply``: code's shots in those worlds become chain shots.

What the world does not show is told (``baaki``), never hidden. No AI is asked, no subject is known here."""
from __future__ import annotations

import io
import json
import re

DUNIYA = "Dhaara: "
PAAS_SE = "Molecule paas se"                          # molecules seen close, where the place's own name would tell what is not told yet
DOOSRA = " · 2"                                       # a second stage for the lines of one world: the learner reads the same name (``studio_film.jagah_ka_naam``)
SCHEMA = "bie.dhaara-shot/1"
KAM = 2                                              # a chain holds at least this many lines of which something is seen, or it is not gone to
SAATH = 2                                            # so many lines in a row whose thing is not in the chain's world still stay in it, when the place is the same
PAAS_KE = ("anu", "jod", "ganana", "rekha", "poorti")          # the stages that draw all that is on them: they stand on a plain ground
APNI_GALTI = (NameError, TypeError, AttributeError, ImportError)      # what a slip refused by its game never throws: BIE's own code is broken. The film stops there and then, before anybody is asked to draw what the chain's world shows (31 December 2026)
RAKHO = ("roman", "voice", "key", "english", "kriya", "pause")     # what a line keeps: its words; what it did on another picture is left out


def _ek(text) -> str:
    return re.sub(r"\s+", " ", str(text or "")).strip()


def lao(read_json, read_bytes) -> dict:
    """The chains of a run, given its readers (each raises when a file is not there): {"schema", "khel": [{"id", "parchi", "world", "tasveer": its bytes or None}],
    "soch", "lines_md", "nahi": [{"id", "kyun"}]}. An empty "khel" when the run has none that can be played."""
    from . import dhaara_parchi

    def pehla(names, read):                          # the run's own file before the copy that a picture run keeps of its slips: where a run goes on from another, the copy is the older one's (film 11.6 part c, 31 December 2026: three mended
        #                                              lines were read from the form before them and fell out of the living world)
        for name in names:
            try:
                got = read(name)
            except Exception:                        # not in this run, or not under this name
                continue
            if got:
                return got
        return None
    out = {"schema": SCHEMA, "khel": [], "nahi": [], "soch": pehla(("soch.json", "slips/soch.json"), read_json),
           "lines_md": pehla(("lines.md", "slips/lines.md"), read_bytes)}
    slips = pehla(("khel-dhaara.json", "slips/khel-dhaara.json"), read_json) or {}
    out["bina"] = list((pehla(("chitra.json", "slips/chitra.json"), read_json) or {}).get("nahi") or {})      # the worlds of which its order said that nothing of them is painted: they only count (``ghatna_gina``)
    if isinstance(out["lines_md"], bytes):
        out["lines_md"] = out["lines_md"].decode("utf-8")
    for i, row in enumerate(slips.get("khel") or [], 1):
        sid, slip = f"dhaara-{i}", row.get("parchi") or {}
        if not out["soch"] or not out["lines_md"]:
            out["nahi"].append({"id": sid, "kyun": "the run does not say what is to be seen on its lines (soch.json, lines.md)"})
            continue
        world = tasveer = None
        try:
            order = dhaara_parchi.hukm(slip)
        except APNI_GALTI:
            raise
        except Exception as exc:                     # a slip its own game refuses is no film's either
            out["nahi"].append({"id": sid, "kyun": f"{type(exc).__name__}: {exc}"[:300]})
            continue
        if order:                                    # played on a picture of its own: the one its game stands on, with its places found
            world = pehla((f"khel/{sid}.world.json",), read_json)
            tasveer = pehla((f"pictures/{sid}.png", f"pictures/{sid}.jpg"), read_bytes)
            if not world or not tasveer:
                out["nahi"].append({"id": sid, "kyun": "its picture is not drawn yet, or its places are not found on it (the stage tasveer does both)"})
                continue
        films = (pehla(("chhaya.json", "slips/chhaya.json"), read_json) or {}).get("films")
        out["raaste"] = [way for f in (films or {}).values() for x in ((f or {}).get("tags") or {}).get("lines") or [] if len(way := _raasta(x)) > 2]      # the ways the form lays down, over all the films: they teach what it calls a part
        out["khel"].append({"id": sid, "parchi": slip, "world": world, "tasveer": tasveer, "ghar": ghar(slip, films, out["soch"], out["lines_md"]), "naqshe": naqshe(slip, films, out["soch"], out["lines_md"])})
    return out


def dikhta(film: dict, kitna=any) -> dict:
    """{line's index: True (something of it is seen on this world; with ``kitna``=all, everything it asks), False (it speaks of what is not here), None (it asks for nothing to be seen)}."""
    by = {i: [] for i in range(len(film["lines"]))}
    for i, a in enumerate(film["asks"]):
        by[a["n"]].append(a["kya"] != "nahi" and not a.get("kami") and (a["kya"] not in ("safar", "haal") or i in film["mila"]))
    return {i: (kitna(v) if v else None) for i, v in by.items()}


def ghar(slip: dict, films: dict, soch: dict, lines_md: str) -> str:
    """The place in which the heading's form puts the chain's own lines, "" when it has none: the most used ``duniya`` of its point's lines over all the films. ``films``: {film: {"lines": [text], "tags": {"lines": [{"n", "duniya"}]}}}.
    Why: the Calvin cycle was one living world and only the fifteen lines of one point of thirteen were told on it; the other thirty-nine that spoke of the very same place stood on a painted picture of it for five to eight seconds each (11.7.2, 31 December 2026)."""
    from . import ghatna_film
    own = {_ek(x["bol"]) for x in ghatna_film.script(soch, lines_md, set(slip.get("points") or [slip.get("point")]))}
    homes = [str((x or {}).get("duniya") or "") for f in (films or {}).values() for x in ((f or {}).get("tags") or {}).get("lines") or [] for n in [int(x.get("n") or 0)] if 0 < n <= len(f.get("lines") or []) and _ek(f["lines"][n - 1]) in own]
    homes = [h for h in homes if h and not h.startswith(DUNIYA)]
    return max(sorted(set(homes)), key=homes.count) if homes else ""


def naqshe(slip: dict, films: dict, soch: dict, lines_md: str) -> list:
    """The heading's drawn boards that are this very chain ("Figure 11.8 ka chakkar"): worlds that BIE's cards would draw (``chhaya_film.measuring``), of whose lines the living world can show three and three in every four, over all the films.
    Why: the book's figure of the Calvin cycle was a row of boxes; eleven of its thirteen lines ("CO₂ aur paani pehle dabbe mein", "teer RuBP ke dabbe tak pahunch kar ghera poora kare") are what the living world does, and code could not even
    read eight of them for its boxes (31 December 2026). A sum or a table stays a board: the living world shows none of it."""
    from . import chhaya_film, ghatna_film
    boards = {str(w) for f in (films or {}).values() for w in chhaya_film.measuring((f or {}).get("tags") or {})}
    if not boards or not soch or not lines_md:
        return []
    on = {_ek(f["lines"][n - 1]): str(x.get("duniya")) for f in films.values() for x in ((f or {}).get("tags") or {}).get("lines") or [] for n in [int(x.get("n") or 0)] if 0 < n <= len(f.get("lines") or []) and str(x.get("duniya")) in boards}
    said = [x for x in ghatna_film.script(soch, lines_md, set(re.findall(r"(?m)^\d+\. \[(\S+)\]", lines_md))) if _ek(x["bol"]) in on]
    try:
        seen = dikhta(ghatna_film.banao(slip, said)) if said else {}
    except APNI_GALTI:
        raise
    except Exception:                                    # a slip whose film cannot be made takes nothing (``on_stage`` says why)
        return []
    out = []
    for board in sorted(boards):
        got = [seen[i] for i, x in enumerate(said) if on[_ek(x["bol"])] == board and seen.get(i) is not None]
        if sum(got) >= 3 and sum(got) >= .75 * len(got):
            out.append(board)
    return out


def _tukde(seen: dict, here: list, apne: set = frozenset(), kam: int = KAM) -> list:
    """The stretches of lines [(first, last)] to be played on the chain: ``here`` are this film's line numbers in order, ``seen`` says of each what ``dikhta`` said.
    A line that asks for nothing goes along between two that do; the ends of a stretch are lines of which something is seen. ``apne``: lines of the chain's own place that
    speak of what is not in it (the light that falls on it): one or two of them in a row go along too, for a cut to another picture of the same place and back again tears
    the world the child is watching (11.6c, line 3); what they lack is told in ``baaki``."""
    out, now, kami = [], [], 0
    for n in [*here, None]:
        ok = seen.get(n, False) if n is not None else False
        kami = kami + 1 if ok is False and n in apne else 0
        if 0 < kami <= SAATH:
            ok = None
        if now and (ok is False or n != now[-1] + 1):
            while now and seen.get(now[-1]) is None:
                now.pop()
            if sum(seen[x] is True for x in now) >= kam:
                out.append((now[0], now[-1]))
            now = []
        if ok is True or ok is None and now:
            now.append(n)
    return out


def _raasta(row: dict) -> list:
    """The stops of the way that the form lays down for a line."""
    return [x.strip() for x in str((row or {}).get("raasta") or "").split("→") if x.strip()]


def chakkar(row: dict, pals: list) -> list:
    """The stops of a round that the form lays down for this line ("PS I (P 700) → electron kadi → PS I (P 700)"), or that one of its asks goes ("PS I" to "PS I, do chakkar"); [] when nothing comes back in it to where it set out from."""
    from .ghatna_film import shabd
    for stops in [_raasta(row), *([str(p.get("se") or ""), str(p.get("tak") or "")] for p in pals or [])]:
        if len(stops) > 1 and stops[0] and stops[-1]:
            a, b = (x.split(",")[0] for x in (stops[0], stops[-1]))
            khaali = [set(shabd(re.sub(r"\([^)]*\)", " ", x))) for x in (a, b)]
            if khaali[0] and khaali[0] == khaali[1] and ("(" not in a or "(" not in b or set(shabd(a)) == set(shabd(b))):
                return stops
    return []


def gol_lines(k: dict, here: list, said: list) -> tuple | None:
    """A round told among the lines of another place, in the world that goes round: (its lines, their film), or None. ``here``: the stops of the round of the first line; ``said``: that line and those that follow it without a gap. As many of them go
    along, from the first on, as are wholly seen there.
    Why: "Gol raaste mein sirf PS I kaam karta hai, aur electron wapas P 700 par aata hai" stood in a place that the form called "Dono raaste"; so it was told in the world of the straight way, where nothing comes back, though the heading had made a world
    of that very round (11.6.2, 31 December 2026)."""
    from . import ghatna_film, ghatna_kahani
    from .duniya_almaari import NAHI
    from .saancha import ghatna
    p = ghatna_film.gk.ek_ling(k["parchi"])
    model = ghatna.se_parchi(p)
    naam = ghatna_film.Naam(p, model)
    for name, id_ in (k.get("sikhe") or {}).items():
        naam.seekho(name, id_)
    if not ghatna_kahani.gol(model) or not all(naam.kaun(x) for x in here if not NAHI.search(x)):
        return None
    while said:
        film = ghatna_film.banao(k["parchi"], said, seekha=k.get("sikhe"))
        seen = list(dikhta(film, all).values())
        kitne = next((i for i, v in enumerate(seen) if v is False), len(seen))
        while kitne and seen[kitne - 1] is None:
            kitne -= 1
        if not kitne:
            return None
        if kitne == len(said):
            return said, film
        said = said[:kitne]                              # laid again with these alone: a world told less may stand otherwise
    return None


def _molecule_ka(naam: str, told: dict) -> bool:
    """Does the place's own name tell of what stands there now: molecules, seen from close by, or one of these by its name?"""
    own = {w for n in [*(told.get("naam") or {}).values(), str((told.get("enz") or {}).get("naam") or "")] for w in re.findall(r"\w{3,}", str(n).lower())}
    return bool(re.search(r"\b(?:paas|molecules?|anu|close)\b", naam, re.I) or own & set(re.findall(r"\w{3,}", naam.lower())))


def on_stage(chhaya: dict, plan: dict, lines: list) -> dict:
    """The chhaya with each chain's lines moved to the chain's own world, and the plan told which (``plan["shots"]``: {the world's name: {"id", "point", "lines": {line's
    number: what is to be seen on it}}}) and what stays unseen (``plan["baaki"]``). ``lines``: this film's lines as the script says them, in order."""
    import copy
    from . import chhaya_film, ghatna_film
    out, number = copy.deepcopy(chhaya), {}
    for n, x in enumerate(lines, 1):
        number.setdefault(_ek(x.get("roman") if isinstance(x, dict) else x), n)
    rows = {int(r.get("n") or 0): r for r in out.get("lines") or []}
    plan["shots"], plan["baaki"], taken = {}, [], set()
    duniya = lambda n: str((rows.get(n) or {}).get("duniya") or "")

    def rakho(k: dict, said: list, film: dict, apne, kam: int) -> None:
        """Its stretches of lines put on the world of this chain."""
        seen, slip = {said[i]["yahan"]: v for i, v in dikhta(film).items()}, k["parchi"]
        name = DUNIYA + _ek(slip.get("naam") or k["id"])
        homes = [duniya(n) for n, v in seen.items() if v]
        home = {max(set(homes), key=homes.count)} if homes else set()
        for a, b in _tukde(seen, sorted(seen), {n for n, v in seen.items() if v is False and duniya(n) in home | set(apne)}, kam):
            for n in range(a, b + 1):
                rows[n]["duniya"] = name
                taken.add(n)
            shot = plan["shots"].setdefault(name, {"id": k["id"], "point": str(slip.get("point") or ""), "lines": {}, "points": {}, "seekha": film["seekha"]})
            shot["lines"].update({str(x["yahan"]): x["pal"] for x in said if a <= x["yahan"] <= b})
            shot["points"].update({str(x["yahan"]): x["point"] for x in said if a <= x["yahan"] <= b})
        if name in plan["shots"] and not any(str(d.get("naam")) == name for d in out.get("duniya") or []):
            out.setdefault("duniya", []).append({"naam": name, "scale": "roz", "jagahen": [], "cheezon_ki_jagah": "the chain's own world (bie/brain/dhaara_shot.py)",
                                                 "misaal_ka_mel": "", "peeche_chalti": ""})
        plan["baaki"] += [{"n": said_n, "shabd": b["shabd"], "kyun": b["kyun"], "chain par": str(said_n) in (plan["shots"].get(name) or {"lines": {}})["lines"]}
                          for b in film["baaki"] for said_n in [next(x["yahan"] for x in said if (x["point"], x["n"]) == (b["point"], b["n"]))]]

    def kahi(k: dict, points: set, where) -> list:
        """What the script says on this film's lines of these points, or of any point in these worlds of the form, each with its number here."""
        every = set(re.findall(r"(?m)^\d+\. \[(\S+)\]", plan["lines_md"] or "")) if where else set()
        said = ghatna_film.script(plan["soch"], plan["lines_md"], points | every)
        said = [x for x in said if x["point"] in points or duniya(number.get(_ek(x["bol"]))) in where]
        said = [dict(x, yahan=number[_ek(x["bol"])]) for x in said if _ek(x["bol"]) in number and number[_ek(x["bol"])] not in taken]
        return [x for i, x in enumerate(said) if x["yahan"] not in {y["yahan"] for y in said[:i]} and not duniya(x["yahan"]).startswith("Manch: ")]
    from . import ank_rekha, anu_manch, duniya_almaari, ganana, jod_tod, poorti
    from .saancha import ghatna
    kit, every = _kit(), set(re.findall(r"(?m)^\d+\. \[(\S+)\]", plan.get("lines_md") or ""))
    pal = {number[_ek(x["bol"])]: x["pal"] for x in (ghatna_film.script(plan["soch"], plan["lines_md"], every) if plan.get("soch") and every else []) if _ek(x["bol"]) in number}

    ways = plan.get("raaste") or [way for r in rows.values() if len(way := _raasta(r)) > 2]
    for k in plan.get("khel") or []:                                 # what this heading's form calls a part of each world, taught by the ways it lays down
        if ways and "sikhe" not in k and (k.get("parchi") or {}).get("hisse"):
            try:
                p = ghatna_film.gk.ek_ling(k["parchi"])
                k["sikhe"] = ghatna_film.raaste_se(p, ghatna.se_parchi(p), ways)
            except APNI_GALTI:
                raise
            except Exception:                                        # a slip that cannot be read is told of where its lines are laid
                k["sikhe"] = {}
    plan["pal"] = {str(n): p for n, p in pal.items()}                    # what the form wants seen, word by word, for the lines that stay on painted pictures too (``khep``)

    def paas(world: dict, kis: str, kam: int = 1) -> None:
        """The lines of a world that look at molecules from close by, told on the molecules themselves: "anu", one that stays before the learner (``anu_manch``); "jod", some that join and break, "gin", how many of one another needs (``jod_tod``); the lines of a board of sums, told as the things that are counted ("ganana"); and those of a number line, on that line ("rekha")."""
        naam = str(world.get("naam"))
        if not any(duniya(n) == naam for n in rows):
            return
        try:
            told = {"jod": jod_tod.banao, "gin": jod_tod.ginti, "ganana": ganana.banao, "rekha": ank_rekha.banao, "poorti": poorti.banao}[kis](world, out, lines, pal, kit) if kis != "anu" else anu_manch.banao(naam, out, lines, pal, kit)
        except Exception as exc:                                     # a structure that cannot be read or laid out takes nothing from the film: its lines keep what they had
            plan["nahi"].append({"id": naam, "kyun": f"{type(exc).__name__}: {exc}"[:300]})
            return
        if not told or len(told["lines"]) < kam:
            return
        gair = kis == "jod" and not _molecule_ka(naam, told)
        kis = kis if kis in ("anu", "ganana", "rekha", "poorti") else "jod"                       # (one stage draws them both)
        anjaan = kis == "jod" and (told.get("enz") or {}).get("naam_kab") and told["enz"]["naam_kab"][0] > told["lines"][0]["n"]
        kahe = _ek(told["naam"]) if kis == "poorti" else PAAS_SE if anjaan or gair else _ek(naam)      # (a place of the form's own kind, "Moti ki ginti", whose lines are told on molecules is no place of beads any more: NIYAM TG-147) (an enzyme that the voice has not named yet is not named in the corner either: NIYAM TG-134) (no scales stand there any more: the corner of the picture says whose need it is)
        name = next(q for q in (DUNIYA + kahe, *(f"{DUNIYA}{kahe} · {n}" for n in range(2, 99))) if q not in plan["shots"])      # (three worlds of one film stood under one name, and there were two)
        k = {"id": f"{kis}-{len(plan['khel']) + 1}", "parchi": {"naam": naam}, "world": None, "ghar": "", "naqshe": [], "gina": True, kis: told}
        plan["khel"].append(k)
        plan["shots"][name] = {"id": k["id"], "point": "", "lines": {str(x["n"]): pal.get(x["n"]) or [] for x in told["lines"]}, "points": {}, "seekha": {}}
        for x in told["lines"]:
            rows[x["n"]]["duniya"] = name
            taken.add(x["n"])
        out["duniya"] = [*out["duniya"], {"naam": name, "scale": "anu", "jagahen": [], "cheezon_ki_jagah": "molecules seen close, things that are counted, a number line, a need that is filled (bie/brain/anu_manch.py, jod_tod.py, ganana.py, ank_rekha.py, poorti.py)", "misaal_ka_mel": "", "peeche_chalti": ""}]
    for world in list(out.get("duniya") or []):
        if anu_manch.akela(world) or jod_tod.khula(world):
            for kis in ("anu", "jod") if anu_manch.akela(world) else ("jod", "anu"):
                paas(world, kis, 1 if kis == "anu" and anu_manch.akela(world) else KAM)      # one line alone of a joining is left to the chain's living world first
    for item in [k for k in plan.get("khel") or [] if not k.get("anu") and not k.get("jod") and not k.get("pehle")]:      # the worlds that only count, first: a round of this chain laid out to be counted (``ghatna_gina``)
        for world in dict.fromkeys(duniya(n) for n in sorted(rows)):
            if world and world in {*(plan.get("bina") or []), *chhaya_film.measuring(chhaya)} - {str(item.get("ghar") or ""), *(item.get("naqshe") or [])} and (k := gina_hua(item, kahi(item, set(), {world}), len(plan["khel"]))):
                plan["khel"].append(k["khel"])
                rakho(k["khel"], k["said"], k["film"], {world}, KAM)
    for k in plan.get("khel") or []:
        if k.get("gina") or k.get("pehle"):
            continue
        slip, apna, khud = k["parchi"], str(k.get("ghar") or ""), set((k["parchi"].get("points") or [k["parchi"].get("point")]))
        said = kahi(k, khud, {apna, *(k.get("naqshe") or [])} - {""})       # its own point's lines, and those of the other points that speak of this very place, or of a board that draws the same chain
        if len(said) < KAM:
            continue
        try:
            film = ghatna_film.banao(slip, said, seekha=k.get("sikhe"))
        except APNI_GALTI:
            raise
        except Exception as exc:                     # a slip whose film cannot be made takes nothing from the film: its lines keep their pictures
            plan["nahi"].append({"id": k["id"], "kyun": f"{type(exc).__name__}: {exc}"[:300]})
            continue
        if apna and (row := next((d for d in out.get("duniya") or [] if str(d.get("naam")) == apna), None)):
            k.setdefault("naam_ke", {})[apna] = duniya_almaari.naam_ke(row, slip)
        # one line alone goes to it too where the film is there anyway: a painted picture of the same place in between would be another world
        rakho(k, said, film, k.get("naqshe") or [], 1 if apna and sum(v is True for v in dikhta(film).values()) > KAM else KAM)
    for n in sorted(rows):                                           # a round told in another place of this film: in the world that goes round, this heading's own before those of the shelf
        stops = chakkar(rows[n], pal.get(n)) if n not in taken and duniya(n) and not duniya(n).startswith(DUNIYA) else []
        for k in sorted((k for k in plan.get("khel") or [] if stops and k["parchi"].get("hisse") and not k.get("gina")), key=lambda k: bool(k.get("pehle"))):
            said = [x for x in kahi(k, set(), {duniya(n)}) if x["yahan"] >= n]
            said = [x for i, x in enumerate(said) if x["yahan"] == n + i]
            try:
                got = gol_lines(k, stops, said) if said else None
            except APNI_GALTI:
                raise
            except Exception:                                        # a world whose film cannot be made takes nothing
                got = None
            if got:
                rakho(k, *got, {duniya(n)}, 1)
                break
    shelf = [k for k in plan.get("khel") or [] if k.get("pehle") or k["parchi"].get("hisse") and not k.get("gina")]      # (this heading's own world too: its form may give one and the same place two names, "Cyclic figure" and "Stroma lamellae ki membrane")
    for world in list(out.get("duniya") or []) if shelf else []:     # a place of an earlier heading, spoken of again: that very living world is gone back into (``duniya_almaari``)
        naam = str(world.get("naam"))
        if not naam.startswith(DUNIYA) and (got := duniya_almaari.chuno(world, shelf, lambda k: kahi(k, set(), {naam}))):
            k, said, film = got
            k["gharon"] = [*(k.get("gharon") or [x for x in [str(k.get("ghar") or "")] if x]), naam]
            k.setdefault("naam_ke", {})[naam] = duniya_almaari.naam_ke(world, k["parchi"])
            rakho(k, said, film, {naam}, 1 if sum(v is True for v in dikhta(film).values()) > KAM else KAM)
    for world in list(out.get("duniya") or []):                      # what is left of a world of beads, when it tells of molecules that join or break
        if not str(world.get("naam")).startswith(DUNIYA) and (jod_tod.khula(world) or str(world.get("scale")) == "anu" and jod_tod.MOTI.search(str(world.get("naam")))):
            paas(world, "gin")                                       # how many of one for the other
            paas(world, "jod")
        if not str(world.get("naam")).startswith(DUNIYA):
            paas(world, "ganana")                                    # a sum is counted out, not written on an empty board
        if not str(world.get("naam")).startswith(DUNIYA):
            paas(world, "rekha")                                     # a number is a place on its line, and what is more than it lies on one side
        if not str(world.get("naam")).startswith(DUNIYA):
            paas(world, "poorti")                                    # what is needed, what comes and what is wanting: holes that are filled
    return out


def gina_hua(k: dict, said: list, kitne: int) -> dict | None:
    """The lines of one counting world told on this chain's world laid out with just what they count: {"khel": the plan's row, "said", "film"}, or None when they count nothing that this chain does, or when less than three in four of
    them would be seen, or when a sum they say is found nowhere in it."""
    from . import ghatna_film, ghatna_gina
    if len(said) < KAM:
        return None
    try:
        got = ghatna_gina.daur(k["parchi"], said)
        film = ghatna_film.banao(got["parchi"], said) if got else {}
    except APNI_GALTI:
        raise
    except Exception:                                # what cannot be laid out so stays where it was
        return None
    seen = [v for v in dikhta(film).values() if v is not None] if film.get("kahani") else []
    sums = [i for i, a in enumerate(film.get("asks") or []) if a.get("atom") and a.get("kul")]
    if sum(seen) < KAM or sum(seen) < .75 * len(seen) or any(i not in film["mila"] for i in sums):
        return None
    return {"khel": {**{x: k.get(x) for x in ("world", "tasveer") if x in k}, "id": f"{k['id']}-gina-{kitne}", "parchi": got["parchi"], "ghar": "", "naqshe": [], "gina": True}, "said": said, "film": film}


def pictures(plan: dict) -> dict:
    """{picture's id: its bytes} for the film's work folder: a game's own picture; a plain ground where the chain's world is made of BIE's own things."""
    from PIL import Image
    out = {}
    for k in plan.get("khel") or []:
        if not any(s["id"] == k["id"] for s in (plan.get("shots") or {}).values()):
            continue
        if k.get("tasveer"):
            image = Image.open(io.BytesIO(k["tasveer"])).convert("RGB")
        else:
            image = Image.new("RGB", (1600, 900), (35, 60, 76) if any(k.get(x) for x in PAAS_KE) else (238, 232, 216))
        buf = io.BytesIO()
        image.save(buf, "PNG")
        out[k["id"]] = buf.getvalue()
    return out


def likho(plan: dict) -> str:
    """The plan as the work folder keeps it: everything but the pictures' bytes, which lie beside it."""
    return json.dumps({**plan, "khel": [{x: v for x, v in k.items() if x != "tasveer"} for k in plan.get("khel") or []]}, ensure_ascii=False, indent=1)


def apply(film: dict, plan: dict) -> dict:
    """Code's shots in a chain's world made chain shots: the slip, its world and what is to be seen on each line; the shot's picture is the game's (``shot_pictures``)."""
    by = {k["id"]: k for k in plan.get("khel") or []}
    line_no = 0
    for shot in film.get("shots") or []:
        sentences, first = shot.get("sentences") or [], line_no
        line_no += len(sentences)
        its = (plan.get("shots") or {}).get(str(shot.get("place") or ""))
        if not its:
            continue
        slip, anu = by[its["id"]]["parchi"], next((x for x in PAAS_KE if by[its["id"]].get(x)), "")
        shot["sentences"] = [{k: s[k] for k in RAKHO if k in s} for s in sentences]
        shot["visual"] = {"type": "photo", "image_prompt": _hukm(slip)}
        for gone in ("dive", "vastu", "split", "table", "figure", "frame", "whole", "side_words"):
            shot.pop(gone, None)
        numbers = [first + k + 1 for k in range(len(sentences))]
        if anu:                                      # molecules seen close: what is drawn on this shot's own lines
            told = by[its["id"]][anu]
            shot["ghatna"] = {anu: {**told, "lines": [x for n in numbers for x in told["lines"] if x["n"] == n]}}
            continue
        shot["ghatna"] = {"parchi": slip, "world": by[its["id"]].get("world"), "point": its["point"], "pal": [its["lines"].get(str(n)) or [] for n in numbers],
                          "points": [(its.get("points") or {}).get(str(n)) for n in numbers], "ns": numbers, "seekha": its.get("seekha") or {}}
    return film


def _kit() -> dict:
    """BIE's own molecules, with the structures it has of them."""
    from pathlib import Path
    return json.loads((Path(__file__).with_name("molecule_kit.json")).read_text(encoding="utf-8"))["molecules"]


def _hukm(slip: dict) -> str:
    from . import dhaara_parchi
    if not slip.get("hisse"):                        # molecules seen close
        return "BIE's own molecules, drawn from their structures; no picture is asked for."
    if slip.get("gina"):                             # code laid it out itself, on the picture of the chain's own world
        return "The living world's own picture, with what the lines count in it; no picture is asked for."
    return dhaara_parchi.hukm(slip) or "BIE's own things (bie/brain/khel/saamaan), drawn live; no picture is asked for."


def shot_pictures(film: dict, plan: dict) -> dict:
    """{shot's id: its picture's id} of the chain shots."""
    return {str(s.get("id")): its["id"] for s in film.get("shots") or [] for its in [(plan.get("shots") or {}).get(str(s.get("place") or ""))] if its and s.get("ghatna")}
