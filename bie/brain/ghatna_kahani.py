"""The world of a chain does what the voice tells, when it tells it, and nothing else (30 December 2026).

Why. ``ghatna_film`` laid a film's lines on a world that runs by itself: it looked for a moment of that run at which each line is true. The film of 11.6 made so (V1) was looked at with the
sound off: 182 things happened in it, the voice told some 25 of them; P700 was seen filled six times before the voice asked "who fills it?"; an electron came, went and came again while one
journey was told; NADPH was made though no line speaks of it. Navin (30 December 2026): "Sawaal poochhne se pehle uska jawab visuals mein reveal mat karo"; "Camera movement, object movement,
labels aur narration ek hi event timeline follow karein"; "Har narrated kriya ka initial state, actual process, cause aur final result visually samajh aana chahiye."

So here the film does not look for a moment, it makes it. Each ask of a line (``ghatna_film.maang``) is a thing that must have happened by its word. From how the world stands just then code
finds the fewest turns that bring it about (``raasta``, a search over the turns the parts can do; the world's own law decides which can), and tells those parts, and nobody else, when to take and
when to give (``ghatna.chalao``'s ``kram``). There is one clock: the world's is the film's. What a line tells of something that has happened already is not made to happen again; what three
lines tell of one journey is one journey, spread over the three; "again and again" is a stretch in which all work by themselves; what had to happen before the film begins has happened
before it begins. A turn that no line told of is counted (``faaltu``).

``teen_pal`` reads the finished film for an eye without ears: of each thing told, does the state before it stand long enough to be seen, is it seen to happen, does what came of it stand; does
anything else move meanwhile; is an answer seen before its question is asked.

``haalat``: what a seat of one is called as it loses and gains (P700, P700*, P700⁺; acceptor⁻), read from the diary. No subject is known here, no AI is asked."""
from __future__ import annotations

import copy
import heapq
import math
import re

from .saancha import ghatna
from .saancha.ghatna import _todo

UDA = {"ujala": 1.0, "chalta": 0.6, "": 0.6}    # s from its hands to the place: one that light has thrown, one that a carrier lays down at the door, any other
LO = {"ujala": 1.3, "chalta": 1.5, "": 0.9}     # s till it has what it takes: the light has come and it is excited; the carrier has come and holds it; it is in its hands
RAKHE = {"ujala": 0.9, "chalta": 1.7, "": 1.1}  # s that lie between having it and giving it, at the least: excited, on its way, at its work
THEHRO = 0.35                                   # s between one turn and the next, that they are two
AAGE_TAK = 7                                    # so many lines ahead it is looked what is still to be told
JODO = 3.0                                      # s: light that is told of again so soon has gone on falling
SAAF = 0.9                                      # so much of its own time a way needs to be seen step by step
PEHLE_TAK, PEHLE_DEKHE = 40, 12000              # turns, at the most, that a world has had before its film begins, and so many states of it are looked at for them
DER = 0.75                                      # a thing has come this long after its word is begun
LAMBA = 4.5                                     # s, at the most, that one is on its way
BEECH = 0.66                                    # so far on its way a carrier stops when a later line tells the end of the same journey
ROKO = 8.0                                      # what a turn costs more that undoes what a line has said, or does what a coming line is to tell
TAIYAARI = 3.0                                  # s of the world before the film begins, after what had to be done before
PEHLE, HOTE, BAAD = 0.7, 0.5, 0.9               # s that an eye needs: for how it stood, for its happening, for what came of it
GAYA = re.compile(r"\b(?:gaya|gayi|gaye|chuka|chuki|chuke|tha|thi|the|diya|liya)\b(?!\s+\w+\s+(?:raha|rahe|rahi))")      # it has happened: the voice looks back
PHIR = re.compile(r"\b(?:phir se|dobara|fir se|ek aur|naya|nayi|naye|agla|agli)\b")
ROSHNI = re.compile(r"\b(?:photon|roshni|light|kiran|prakash|dhoop)\w*", re.I)
CHARGE = {"e⁻": -1, "H⁺": 1}


def ujala(p: dict) -> set:
    """The things of a slip that are light: they weigh nothing, lie nowhere, and are gone when taken."""
    return {t for t, r in p["cheez"].items() if (r or {}).get("roshni") or ROSHNI.fullmatch(str((r or {}).get("naam") or "").strip()) or ROSHNI.fullmatch(t.strip())}


def dhang(p: dict, model: dict) -> dict:
    """{part: how it does its turn}: "ujala": light throws what sits there on to the next place, and it is never in the part's hands; "chalta": it goes with it itself; "": it takes it in and gives."""
    light, out = ujala(p), {}
    for h, row in zip(model["hisse"], p["hisse"]):
        leta = {_todo(k)[0] for k in h["leta"]} - light
        deta = {_todo(k)[0] for k in h["deta"]}
        by_light = "roshni" in (row.get("bina") or []) or any(_todo(k)[0] in light for k in h["leta"])
        out[h["id"]] = "chalta" if row.get("chalta") else "ujala" if by_light and leta == deta and len(leta) == 1 and sum(h["deta"].values()) == 1 else ""
    return out


def laayak(p: dict, model: dict, asks: list, pehle: bool = False) -> str:
    """Why this film cannot be told so ("" when it can): where carts go and where things are counted, the world goes by its own clock (``ghatna_film``). ``pehle``: a part was shut in the shot before this one, and is so still."""
    if any(h.get("gaadi") or h.get("chalata") or h.get("mashine") for h in model["hisse"]):
        return "carts go in this world"
    if p.get("duniya") == "jeeti":
        return "people walk in this world"
    shut = pehle or next((True for a in asks if a["kya"] == "band"), False)
    if any(a.get("haal") == "ruka" and not shut for a in asks):
        return "a part is said to stand for want of something: it must have been seen at work"
    if any(a.get("gin") for a in asks):
        return "things are counted"
    return ""


CHALNA = {"aana-jaana", "le jaana", "judna"}
KARTE = ("safar", "haal", "josh", "urja", "chale", "atka")      # the asks that make something happen
STAR = re.compile(r"\b(?:scale|graph|level|star|paimana)\b")
ATAK = re.compile(r"\b(?:atak\w*|takra\w*|koshish|laut\w*|thehr\w*|ruk(?:e|ta|ti|te)?|ruk (?:jaa?\w*|ga\w*))\b")      # it would go on, and does not get through
NISHAAN = re.compile(r"\bnishaa?n\w*\b")                        # a mark: on the scale, when the scale has just been looked at
PADAAV = re.compile(r"\b(?:padaa?v|manzil|beech (?:ka|ki|ke) (?:kadam|cheez|maal|molecule))\b")      # it is on its way, and has not arrived
LAAYA = re.compile(r"\bwahi (?:hai|hain|tha|thi|the)\b.*?((?:\S+ ){1,3})(?:lekar|le kar|laa\w*|se) aa\w*")      # "these three carbons are the very ones that the three CO₂ brought": where a thing's matter is from
TEER = re.compile(r"\bteer\b")                                  # an arrow that says "on from here"
LIKHA = re.compile(r"(?i)\b(?:label|bade shabd)\s*:\s*[\"'‘“]?([^;\"'’”]{2,46})")      # the words that the writer wants seen
PAR_LIKHA = re.compile(r"(?i)(?:^|[;,.])\s*([^;:,.]+?)\s+par\s+(?:label|bade shabd)\s*:\s*[\"'‘“]?([^;\"'’”]{2,40})")      # and beside which part: "PS II par label: kaam mein 1; PS I par label: kaam mein 2"
ENERGY = re.compile(r"\b(?:energy|urja|potential|voltage|keemat|qeemat|dabav|pressure)\b")
LEHAR = re.compile(r"\b(?:lehar\w*|lehre\w*|wavelength)\b")      # the waves of light: a beam has none
JOSH = re.compile(r"\b(?:excit\w*|uttejit|uchh\w+|josh\w*|energy (?:le|li|pa|pee)\w*)\b")


def bolo(p: dict, model: dict, naam, asks: list, lines: list, shut=(), khud: bool = False) -> list:
    """The asks with what only a told world can answer: light that falls from a word on ("roshni"), a seat's thing that light excites ("josh"), and what is read off the slip's scale ("star"). ``khud``: the world runs by itself
    (``laayak``) and is only looked at: there a way is found as it was gone, and no turn is asked for in its place (the tally of ``ginti_film`` ran a push ahead of the voice, 31 December 2026)."""
    how, light, out = dhang(p, model), ujala(p), []
    lit = {h["id"]: [k for k in h["leta"] if _todo(k)[0] in light] for h in model["hisse"] if how[h["id"]] == "ujala"}
    khol = lambda ids: list(dict.fromkeys(q for i in ids or [] for q in naam.samooh.get(i, [i])))
    star = p.get("star") or {}
    levels = {k.rstrip("*"): None for k in star.get("kahan") or {}}
    khuli, jagah_ka = None, {f: "@" + _todo(next(k for k in next(h for h in model["hisse"] if h["id"] == f)["leta"] if _todo(k)[0] not in light))[1] for f in lit}      # khuli: the line that looked at the scale last
    called = {k: set(_shabd(p["jagah"][k].get("naam") if k in p["jagah"] else k)) for k in levels}
    shut = list(shut or [])

    def gina(f: str, i: int, dekho: list) -> dict | None:            # in a world laid out to be counted each part has one turn: of all the lines that tell of it the first sees it take, the next what it makes of that, any other looks back at it
        if not p.get("gina") or any(q.get("badal") == f and q["kya"] == "haal" for q in out):
            return {"kya": "dekho", "dekho": dekho} if p.get("gina") else None
        return {"kya": "haal", "haal": "liya", "liya": f, "dekho": dekho} if not any(q.get("liya") == f for q in out) and any(q.get("badal") == f for q in asks[i + 1:]) else None
    for i_, ask in enumerate(asks):
        group = [i for i in ask.get("dekho") or [] if i in naam.samooh]
        ask = {**ask, "dekho": khol(ask.get("dekho")), **({"samooh": group} if group else {}), **({"ghera": khol(ask["ghera"])} if ask.get("ghera") else {})}
        said, see = _aam(ask.get("shabd")), _aam(f"{ask.get('dikhe') or ''}")
        line = _aam(lines[ask["n"]]["bol"])
        if ask.get("atom"):                                          # "three carbons of six": counted on what lies there while the line is said (``atom_ginti``); nothing has to happen for it
            ask["kya"] = "dekho"
        if ask["kya"] == "band":
            shut = list(ask.get("hisse") or [ask["hissa"]])
        elif ask["kya"] == "kholo":
            shut = []
        par = [(next((x for x in ids if x[0] == "f"), ids[0]), m[2].strip(" .,")) for m in PAR_LIKHA.finditer(str(ask.get("dikhe") or "")) if (ids := [x for x in khol(sorted(naam.kaun(m[1]))) if x[0] in "f@"]) and not CHARGE_LIKHA.search(m[2].strip(" .,"))]
        if par:                                                      # what is written of a part stands with that part's own name
            ask["par"], ask["dekho"] = par, sorted({*ask["dekho"], *(x for x, _ in par)})
        if ask.get("barabar") and ask["phera"] and not any(q["n"] == ask["n"] and "phera" in q for q in out):      # the round of this line is told by the ring (just below)
            continue
        if ask.get("barabar") and not ask["phera"] and any("phera" in q and 0 < ask["n"] - q["n"] <= 2 for q in out):
            ask = {k: v for k, v in ask.items() if k not in ("phera", "barabar", "haal", "badal")} | {"gol": True}
        if ask.get("gol") and any("phera" in q and 0 < ask["n"] - q["n"] <= 2 for q in out):      # "it is this round that gives it its name", just after it has gone round: the ring goes the way once more
            ask.update({"kya": "dekho", "chale": True, "dekho": []})
        gate = next(((f, k) for f in shut for h in model["hisse"] if h["id"] == f for k in h["leta"] if _todo(k)[0] == ask.get("cheez")), None) if ask["kya"] == "safar" and ATAK.search(see) else None
        if gate:                                                     # it comes as far as the one that is shut, and no farther
            ask.update({"kya": "atka", "hissa": gate[0], "key": gate[1], "dekho": [gate[0], "@" + _todo(gate[1])[1]]})
            ask.pop("kami", None)
        elif not khud and ask["kya"] == "safar" and (f := next(iter(ask.get("tak") or []), "")) and ask["tak"] == [f] and how.get(f) == "" and (door := {"@" + _todo(k)[1] for h in model["hisse"] if h["id"] == f for k in h["leta"] if _todo(k)[0] == ask["cheez"]}) and door <= set(ask.get("se") or door):      # "CO₂ comes from the air to the enzyme", and the enzyme takes it out of the air itself: it has come when that one has had its turn with it
            twice = any(q["n"] == ask["n"] and q.get("badal") == f for q in out)
            baad = any(q.get("badal") == f and q["kya"] == "haal" and 0 < q["n"] - ask["n"] <= 2 for q in asks[i_ + 1:])      # what comes of it is a coming line's: this one sees it taken in hand
            ask.update({"kya": "dekho", "dekho": [f]} if twice else gina(f, i_, sorted({f, *door})) or {"kya": "haal", **({"haal": "liya", "liya": f} if baad else {"haal": "badal", "badal": f}), "dekho": sorted({f, *door})})
            ask.pop("kami", None)
        elif not khud and ask["kya"] == "safar" and ask.get("se") and ask.get("tak") and not any(_todo(k)[0] == ask["cheez"] for h in model["hisse"] for k in h["deta"]) and len(way := raah_tak(model, ask["cheez"], ask["se"], ask["tak"])) > 2:      # "from the carbon of CO₂ the round makes sugar": it never comes there as itself; the ring goes the way on which it becomes the other
            ask.update({"kya": "dekho", "raah": way, "dekho": sorted({f"@{_todo(x)[1]}" if "@" in x else x for x in (way[0], way[-1])})})
            ask.pop("kami", None)
        elif ask["kya"] == "haal" and ask.get("badal") and (ab_ := gina(ask["badal"], i_, ask["dekho"])):
            ask.pop("badal")
            ask.update(ab_)
        elif ask["kya"] == "haal" and ask.get("badal") and any(q["n"] == ask["n"] and q.get("badal") == ask["badal"] for q in out):      # "for every CO₂ one RuBP is used up": one and the same turn
            ask.update({"kya": "dekho", "dekho": [ask["badal"]]})
        elif ask["kya"] == "haal" and shut and "?" in lines[ask["n"]]["bol"]:      # what is asked is not shown
            ask["kya"] = "dekho"
        elif ask["kya"] == "safar" and not ask.get("tak") and (f := next((f for f in lit for k in next(h for h in model["hisse"] if h["id"] == f)["leta"] if "@" + _todo(k)[1] in (ask.get("se") or []) and _todo(k)[0] == ask["cheez"]), None)):
            ask.update({"kya": "josh", "hissa": f})
        elif lit and ask["kya"] == "dekho" and ask.get("kriya") == "roop badalna" and JOSH.search(f"{said} {see}") and any(i[0] == "=" for i in ask["dekho"]):      # "the electron changes: it is excited": the one that this line names, or whose turn it is
            f = next((f for f, at in jagah_ka.items() if set(_shabd(p["jagah"][at[1:]].get("naam"))) <= set(line.split())), next((q["hissa"] for q in reversed(out) if q["kya"] == "urja"), next(iter(lit))))
            ask.update({"kya": "josh", "hissa": f, "dekho": [f, jagah_ka[f]]})
        elif ask["kya"] == "dekho" and not ask.get("chale") and PADAAV.search(line) and "?" not in lines[ask["n"]]["bol"] and (way := aage_ka(model, ask["dekho"]) if not any(q["n"] == ask["n"] and q.get("raah") for q in out) else []):      # "beech ka padaav, aakhri manzil nahi": the ring comes to it and goes on (NIYAM TG-135)
            ask.update({"raah": way, "dekho": [i for i in ask["dekho"] if i[0] != "="], "poori": True})      # (the whole line is of it)
        elif ask["kya"] == "dekho" and (m := LAAYA.search(line)) and not any(q["n"] == ask["n"] and q.get("raah") for q in out) and (way := kahan_se(model, naam, m[1], out)):      # the ring goes the whole way that it has come (NIYAM TG-141)
            ask.update({"raah": way, "dekho": [], "poori": True})
        elif ask["kya"] == "dekho" and PADAAV.search(line) and (raah := next((q["raah"] for q in out if q["n"] == ask["n"] and q.get("raah")), None)) and ask["dekho"] and set(ask["dekho"]) <= {y for x in raah for y in (("=" + _todo(x)[0], "@" + _todo(x)[1]) if "@" in x else (x,))}:      # what lies on that way is passed by it
            continue
        elif ask["kya"] == "dekho" and len(ask["dekho"]) == 1 and ask["dekho"][0][0] == "=" and not par and (gaya := next((q for q in reversed(out) if q["n"] == ask["n"] and q.get("cheez") == ask["dekho"][0][1:] and q.get("se") and q.get("tak") and q["kya"] in ("safar", "haal")), None)) and (way := raah_ka(model, gaya)):      # "...yahi hawa ke carbon ki pehli pakad hai": what has just gone its way in this line is spoken of once more: the ring goes that way after it (NIYAM TG-137)
            ask.update({"raah": way, "dekho": [], "phir": True})
        elif lit and ask["kya"] == "dekho" and ROSHNI.search(str(ask.get("naam") or "")):      # it falls on the part it is said of
            par = next((set(naam.kaun(q.get("tak"))) & set(lit) for q in lines[ask["n"]].get("pal") or [] if q.get("shabd") == ask.get("shabd") and q.get("tak")), set())      # "light falls on PS I": on that one, and not on every part that works by light
            who = [i for i in ask["dekho"] if i in (par or lit)] or [f for f, k in lit.items() if any("@" + _todo(x)[1] in ask["dekho"] for x in k)]
            on = [f for f in lit for h in model["hisse"] if h["id"] == f for k in h["leta"] if _todo(k)[0] not in light and "@" + _todo(k)[1] in ask["dekho"]]      # "its energy reaches P700": it comes to the very seat
            gair = next((str(q["cheez"]) for q in lines[ask["n"]].get("pal") or [] if q.get("cheez") and not naam.kaun(q["cheez"]) and f" {_aam(q['cheez'])} " in f" {see} "), "")      # "light of 680 nm comes, PS II lights up", in a world without PS II: on another it would say what is false
            if gair or LEHAR.search(f"{said} {see}"):
                ask.update({"kya": "nahi", "dekho": [], "kami": f"{gair} is nothing of this world" if gair else "light is a beam in this world: how long its waves are is not to be seen on it"})
            elif on:
                ask.update({"kya": "urja", "hissa": on[0], "hisse": on[:1]})
            elif who:
                ask.update({"kya": "roshni", "hisse": who, "dekho": who})
        elif ask["kya"] == "dekho" and ask.get("kriya") in CHALNA and (f := next((i for i in ask["dekho"] if how.get(i) == "chalta" and set(naam.kaun(ask.get("naam"))) & {i}), None)):
            ask.update({"kya": "chale", "hissa": f})                 # a carrier is said to go: it goes with what it carries
        if star and ask["kya"] in ("dekho", "nahi") and ("%star" in ask["dekho"] or STAR.search(see) or ENERGY.search(said) or khuli is not None and ask["n"] - khuli <= 1 and NISHAAN.search(see)):
            khuli = ask["n"]
            here = set(line.split())
            ask.update({"kya": "star", "kis": [k for k, w in called.items() if w and w <= here] or [i[1:] for i in ask["dekho"] if i[0] == "@" and i[1:] in levels]})
            ask.pop("kami", None)
        if ask["kya"] == "nahi" and TEER.search(f"{_aam(ask.get('naam'))} {see}"):      # "from here it is easily given on": an arrow from the place just spoken of to the one that takes from there
            at = next((i for q in reversed(out[-6:]) for i in reversed(q["dekho"]) if i[0] == "@" and i[1:] in p["jagah"]), None)
            who = next((h["id"] for h in model["hisse"] for k in h["leta"] if at and _todo(k)[1] == at[1:]), None)
            if who:
                ask.update({"kya": "teer", "kahan": next(k for h in model["hisse"] if h["id"] == who for k in h["leta"] if _todo(k)[1] == at[1:]), "hissa": who, "dekho": [at]})      # (who takes it is not said, so it is not named)
                ask.pop("kami", None)
        if ask["kya"] == "dekho" and (m := SOCHA.search(see)) and (cheez := next((i[1:] for i in ask["dekho"] if i[0] == "="), None)):      # "the chain's electron is seen faintly near the empty place": a guess, that the voice only thinks aloud
            par = next((i for n in _tukde(m.group(2)) for i in sorted(naam.kaun(n)) if i[0] == "@" and cheez in (p["jagah"].get(i[1:]) or {}).get("seat", {})), None)
            if par:
                ask["socha"] = [f"{cheez}@{par[1:]}", sorted({f for n in _tukde(m.group(1) or "") for i in naam.kaun(n) if i[0] in "f&" for f in naam.samooh.get(i, [i])})]
                ask["dekho"] = [par]
        ask["dekho"] = [i for i in ask["dekho"] if i[0] != "%" and not (i[0] == "@" and i[1:] in p["jagah"] and set(p["jagah"][i[1:]].get("hai") or {}) and set(p["jagah"][i[1:]]["hai"]) <= light)]
        out.append(ask)
    return out


def _tukde(text: str) -> list:
    """The pieces of a few words in which a name may stand, the longest first, and of two as long the later one."""
    w = str(text or "").split()
    return [" ".join(w[i:i + n]) for n in range(min(4, len(w)), 0, -1) for i in range(len(w) - n, -1, -1)]


def _shabd(name) -> list:
    from .ghatna_film import CHHOTE
    return [w for w in _aam(str(name or "")).split() if w not in CHHOTE]


# ---- how the world stands, and what can be done next -----------------------------------------------------------------
class Haal:
    """How a world stands: ``lage`` {a place's key: the numbers of what lies there}, ``haath`` {part: [(number, where it will give it)]}, ``raah`` {number: every stop it has made}, ``kya`` {number: its kind}."""

    def __init__(self, lage, haath, raah, kya):
        self.lage, self.haath, self.raah, self.kya = lage, haath, raah, kya

    def nishan(self):
        return (tuple(sorted((k, tuple(sorted(v))) for k, v in self.lage.items() if v)), tuple(sorted((f, tuple(v)) for f, v in self.haath.items())))


def ab(run) -> Haal:
    """How a run stands when it ends."""
    from .ghatna_film import padaav
    raah = {n: tuple(r[0] for r in rows) for n, rows in padaav(run).items()}
    for e in run.kaam:                                               # what was made comes from where that lay of which it was made ("the five come back to the field as seed")
        if e["k"] == "kaam":
            took, se = {n for n, _, _ in e["liya"]}, tuple(sorted({"@" + _todo(k)[1] for _, k, _ in e["liya"]}))
            for n, _, _ in e["bana"]:
                if n in raah and n not in took and raah[n][:1] == (e["f"],):
                    raah[n] = (*se, *raah[n])
    lage = {k: tuple(sorted(v.values())) for k, v in run.ab["jagah"].items()}
    for n, k in run.ab["raaste"]:
        lage[k] = tuple(sorted((*lage.get(k, ()), n)))
    return Haal(lage, {f: tuple(v) for f, v in run.ab["haath"].items()}, raah, dict(run.nag))


def aage(model: dict, h: Haal, band=()) -> list:
    """What can be done next: [("lo" or "de", part, how the world then stands)]. ``band``: who is shut: they begin nothing."""
    out = []
    for part in model["hisse"]:
        f = part["id"]
        if f in h.haath:                                             # it gives what it holds, as much as there is room for; the rest it holds
            lage, raah, rest = dict(h.lage), dict(h.raah), []
            for n, k in h.haath[f]:
                thing, place = _todo(k)
                most = model["jagah"][place]["seat"].get(thing)
                here = lage.get(k, ())
                if most is not None and len(here) >= most:
                    rest.append((n, k))
                    continue
                lage[k] = tuple(sorted((*here, n)))
                raah[n] = (*raah.get(n, (f,)), "@" + place)
            if len(rest) < len(h.haath[f]):
                out.append(("de", f, Haal(lage, {**{g: v for g, v in h.haath.items() if g != f}, **({f: tuple(rest)} if rest else {})}, raah, h.kya)))
            continue
        if f in band or not part["leta"] or any(len(h.lage.get(k, ())) < n for k, n in part["leta"].items()):
            continue
        if not part.get("pehle_le") and any((most := model["jagah"][_todo(k)[1]]["seat"].get(_todo(k)[0])) is not None and most - len(h.lage.get(k, ())) + part["leta"].get(k, 0) < 1 for k in part["deta"]):
            continue                                                 # nobody begins a turn while what it gives has no room (``ghatna.chalao``)
        gate = part.get("kab")
        if gate:
            n = len(h.lage.get(gate["kya"], ()))
            if not {">": n > gate["itna"], ">=": n >= gate["itna"], "<": n < gate["itna"], "<=": n <= gate["itna"]}[gate["se"]]:
                continue
        lage, liya, kya = dict(h.lage), [], h.kya
        for k, n in part["leta"].items():
            thing, place = _todo(k)
            took = sorted(lage[k])[:n]
            liya += took
            lage[k] = tuple(x for x in lage[k] if x not in took)
            if thing in model["jagah"][place].get("bhare", {}) and len(lage[k]) < model["jagah"][place]["bhare"][thing]:       # more of it comes by itself
                new = 10 ** 6 + len(kya)
                kya = {**kya, new: thing}
                lage[k] = (*lage[k], new)
        haath, raah = [], dict(h.raah)
        for x in liya:
            raah[x] = (*raah.get(x, ()), f)
        left = list(liya)
        for k, n in part["deta"].items():
            for _ in range(n):
                same = next((x for x in left if kya[x] == _todo(k)[0]), None)
                if same is not None:
                    left.remove(same)
                else:
                    same = 2 * 10 ** 6 + len(kya)
                    kya = {**kya, same: _todo(k)[0]}
                    raah[same] = (*sorted({"@" + _todo(q)[1] for q in part["leta"]}), f)
                haath.append((same, k))
        out.append(("lo", f, Haal(lage, {**h.haath, f: tuple(haath)}, raah, kya)))
    return out


def raasta(model: dict, h: Haal, hua, *, roko=(), band=(), most: int = 14, nodes: int = 6000):
    """The fewest turns from how the world stands to where ``hua`` (state) is true: ([(what, part)], how it then stands), or None. ``roko``: (what, part) that would undo what a line has just said: they cost more."""
    seen, tie = {h.nishan()}, 0
    heap = [(0.0, 0, (), h)]
    while heap and nodes:
        cost, _, way, now = heapq.heappop(heap)
        nodes -= 1
        if way and hua(now):
            return list(way), now
        if len(way) >= most:
            continue
        for kya, f, then in aage(model, now, band):
            mark = then.nishan()
            if mark in seen and not hua(then):
                continue
            seen.add(mark)
            tie += 1
            heapq.heappush(heap, (cost + 1.0 + (ROKO if (kya, f) in roko else 0.0), tie, (*way, (kya, f)), then))
    return None


# ---- what a line's ask comes to ---------------------------------------------------------------------------------------
def _darwaze(model: dict, b: set, thing: str) -> set:
    """The places of a thing that are a part's own doors: to a part it has come when it is at its door."""
    return {"@" + _todo(k)[1] for h in model["hisse"] if h["id"] in b for k in h["leta"] if _todo(k)[0] == thing}


def _pahuncha(h: Haal, thing: str, a: set, b: set, purana: dict | None = None) -> set:
    """The numbers of the things of this kind that stand in ``b`` and have come from ``a`` (``purana``: only those that have gone on since then)."""
    out = set()
    for n, raah in h.raah.items():
        if h.kya.get(n) != thing or not raah or raah[-1] not in b or purana is not None and len(raah) <= len(purana.get(n, ())):
            continue
        if not a or any(x in a for x in _naya_raasta(raah, purana.get(n, ()) if purana is not None else None)):
            out.add(n)
    return out


def _naya_raasta(raah: tuple, tha: tuple | None) -> tuple:
    """The stops of a journey from where it began: from how it was then on; what was in a part's hands then had just left the place it was taken from."""
    if tha is None:
        return raah[:-1]
    n = max(0, len(tha) - 1)
    return raah[max(0, n - (1 if n and raah[n][0] == "f" else 0)):-1]


class Kahani:
    """A film's lines told on one world. ``asks``: as ``ghatna_film.banao`` makes them, each with ``kab`` (its word), ``ant`` (its line's end), ``n`` (its line)."""

    def __init__(self, p: dict, model: dict, asks: list, when: list, lines: list, samooh: dict | None = None, pehle: "Kahani | None" = None):
        self.p, self.dhang = p, dhang(p, model)
        self.model = {**model, "hisse": [{**h, "uda": UDA[self.dhang[h["id"]]], **({"pehle_le": True} if self.dhang[h["id"]] == "chalta" else {})} for h in model["hisse"]]}      # a carrier takes its load though the next seat is still full, and comes to it with it (plastocyanin waits before a P700 that has not lost its electron)
        self.asks, self.when, self.lines, self.samooh = asks, when, lines, samooh or {}
        self.kram: dict = copy.deepcopy(pehle.kram) if pehle else {}
        self.pal = copy.deepcopy(pehle.pal) if pehle else {}         # {part: [[its turn begins, it has what it takes, it sets out, it is at the door]]}: what the eye is to see and the diary has no word for
        self.shuru = pehle.shuru + pehle.when[-1][1] + 1.2 if pehle else 0.0      # the world's moment at which this film (or this shot of it) begins
        self.khali = self.shuru                                      # from when nothing that was told is still going on
        kul = {h["id"]: sum(h["deta"].values()) for h in model["hisse"]}
        self.ek_ek = {f: round(ghatna.bari_ka(n) * (n - 1), 2) if n > 1 else 0.0 for f, n in kul.items()}      # s from the first thing a turn gives to its last: a turn that gives eight was thought done with the first of them
        self.mila, self.ghatna, self.kami, self.akhri = {}, copy.deepcopy(pehle.ghatna) if pehle else [], [], pehle.akhri if pehle else None
        self.hua = list(pehle.hua) if pehle else []                  # the numbers of the things whose journeys were told last
        self.pehle_ke = len(self.ghatna)
        self.bina: set = set()                                       # who begins nothing because a thing is not there ("CO₂ ke bina"): that holds for its own shot, and no part is shut
        if pehle and pehle.bina:
            self.kram["band"] = [(f, a, round(self.shuru, 2) if b is None and f in pehle.bina else b) for f, a, b in self.kram.get("band", [])]
        self.koshish = list(pehle.koshish) if pehle else []           # [[a place's key, the part before which it is held up, from, till]]
        self.pata = list(pehle.pata) if pehle else []                # what has been named on the scale, in this shot's lines and in those before it
        self.peechha = None                                          # the thing that is followed while all are at work
        self.chalti = None                                           # the ask in whose stretch all work by themselves, while nothing has been told singly since
        self.banao(bool(pehle))

    def band(self) -> list:
        """Who is shut now."""
        return [f for f, _, b in self.kram.get("band", []) if b is None]

    # -- the diary so far
    def chalao(self, T: float):
        return ghatna.chalao(self.model, kram=self.kram, T=max(0.1, T))

    def tay(self, way: list, ant: float, se: float = 0.0, tak: float = 0.0) -> list:
        """When each turn of a way begins and ends if the last is to be done at ``ant``: [(what, part, begins, done)], never before all that was told is over, nor before ``se``: the line that tells of it has begun (an
        answer that sets out in the pause after its question is seen before it is said). ``tak``: it may be done as late as this, where it would else have to hurry so that one step of it is not seen (an electron that was
        excited for a fifth of a second, and 3 s of the line still to come)."""
        need = []
        for i, (kya, f) in enumerate(way):
            d = self.dhang[f]
            need.append((LO[d] if kya == "lo" else (RAKHE[d] if i and way[i - 1] == ("lo", f) else RAKHE[d] * 0.8) + UDA[d], THEHRO if kya == "lo" and i else 0.0, 0.0 if kya == "lo" else self.ek_ek[f]))
        whole, baad = sum(a + b for a, b, _ in need), sum(c for *_, c in need)
        khula = 0.0 if any(not g.get("pehle") for g in self.ghatna) else self.shuru + PEHLE + 0.05      # the very first of a film: how the world stood before is seen for a moment
        start = max(self.khali, se, khula, ant - whole - baad)
        ant = max(ant, min(tak, start + SAAF * whole + baad))
        k = min(1.0, max(0.55, (ant - start - baad) / whole)) if whole else 1.0
        out, t = [], max(start, ant - whole * k - baad)
        for (kya, f), (long, gap, last) in zip(way, need):
            t += gap * k
            out.append((kya, f, t, t + long * k + last))
            t += long * k + last
        return out

    def likho(self, rows: list, n: int | None, i: int | None = None) -> None:
        """The turns are told to the world. ``n``: the line that tells of them (None: no line does); the last of them is the one it tells of."""
        for j, (kya, f, a, b) in enumerate(rows):
            d = self.dhang[f]
            if kya == "lo":
                self.kram.setdefault(f, []).append([round(a, 2), None])
                self.pal.setdefault(f, []).append([round(a, 2), round(a + 0.8 * (b - a), 2), None, None])
            elif self.kram[f][-1][1] is None:                        # (one that has been told to give and still holds some gives it as soon as there is room)
                self.kram[f][-1][1] = round(max(self.kram[f][-1][0] + 0.1, b - UDA[d] - self.ek_ek[f]), 2)
                self.dwar_tak(f, a, b - UDA[d] - self.ek_ek[f] - 0.15)
            self.ghatna.append({"kya": kya, "f": f, "a": round(a, 2), "b": round(b, 2), "n": n, "ask": i, "akhri": j == len(rows) - 1})
        if rows:
            self.khali = max(self.khali, rows[-1][3] + (THEHRO if n is None else BAAD + 0.05))      # what came of it stands a moment before anything else goes on

    def dwar_tak(self, f: str, a: float, b: float) -> None:
        """It is at the door by ``b``, having set out at ``a``: unless it stands there already; one that waits on its way goes on."""
        row = self.pal[f][-1]
        if row[3] is not None:
            return
        row[3] = round(b, 2)
        if row[2] is None:
            row[2] = round(min(a, b - 0.15), 2)
        else:
            row[5][1] = round(max(row[5][0], min(a, b - 0.6)), 2)

    # -- a line's ask
    def uttejit(self, i: int, done: set) -> None:
        """Two events of one turn: its energy has come to the seat (now), and what sits there is excited: on the word of the next line that says so, else a moment later."""
        f, s = self.asks[i]["hissa"], self.shuru
        row = self.pal[f][-1]
        mili = row[1]
        j = next((j for j in range(i + 1, len(self.asks)) if self.asks[j]["n"] <= self.asks[i]["n"] + 2 and self.asks[j]["kya"] == "josh" and self.asks[j]["hissa"] == f), None)
        row[1] = round(mili + 0.6 if j is None else max(mili + 0.7, s + min(self.asks[j]["kab"] + 0.4, self.asks[j]["ant"] - 0.3)), 2)
        row.append(mili)                                             # the fifth: when its energy came
        if j is not None:
            done.add(j)
            self.mila[j] = {"world": row[1], "se": mili, "film": round(row[1] - s, 2), "film_se": round(mili - s, 2)}
            self.ghatna.append({"kya": "josh", "f": f, "a": round(row[1] - 0.5, 2), "b": row[1], "n": self.asks[j]["n"], "ask": j, "akhri": True})
        self.khali = max(self.khali, row[1] + BAAD + 0.05)

    def _b(self, ask: dict) -> tuple:
        """(whence, whither) of an ask as sets of stops, a name that stands for several parts opened, a part with its doors."""
        khol = lambda ids: {q for i in ids for q in self.samooh.get(i, [i])}
        a, b = khol(ask.get("se") or []), khol(ask.get("tak") or [])
        light = ujala(self.p)
        clean = lambda ids: {i for i in ids if not (i[0] == "@" and set(self.p["jagah"][i[1:]].get("hai") or {}) and set(self.p["jagah"][i[1:]].get("hai") or {}) <= light)}      # where only light lies no thing goes
        a, b = clean(a), clean(b)
        work = {f for f in b if f[0] == "f"}
        inside = {"@" + _todo(k)[1] for h in self.model["hisse"] if h["id"] in work for k in h["deta"]} & {"@" + _todo(k)[1] for h in self.model["hisse"] if h["id"] in work for k in h["leta"]} if len(work) > 1 else set()
        door = _darwaze(self.model, {f for f in work if self.dhang[f] != "chalta"} if len(work) == 1 else set(), ask.get("cheez", ""))
        return a, (b if not door else {x for x in b if x[0] != "f"}) | inside | door

    def lakshya(self, ask: dict, h: Haal) -> tuple:
        """What must be so for an ask to be met: (a test of a state, was it so already by what was seen, may it be one step on inside where it is)."""
        if ask["kya"] in ("josh", "urja", "chale"):
            return (lambda s: ask["hissa"] in s.haath), ask["hissa"] in h.haath, False
        if ask["kya"] == "haal" and ask.get("liya"):                 # it has them in hand
            return (lambda s: ask["liya"] in s.haath), ask["liya"] in h.haath, False
        if ask["kya"] == "haal" and ask.get("badal"):
            f = ask["badal"]                                         # it has given what it made: a turn of its own, and not of another ("one RuBP is used up" was met by the enzyme after it, which had just made something too: 31 December 2026)
            diya = lambda s: sum(x == f and y[0] == "@" for r in s.raah.values() for x, y in zip(r, r[1:]))
            return (lambda s, was=diya(h): f not in s.haath and diya(s) > was), False, False
        if ask["kya"] == "atka":
            return (lambda s: bool(s.lage.get(ask["key"]))), bool(h.lage.get(ask["key"])), False
        if ask["kya"] == "haal" and ask.get("haal") == "ruka" and ask.get("sab"):      # "and yet the round stops": none of its parts works any more (the door that lets out what is left over is not one of them)
            inme = {x for x in gol(self.model) if x[0] == "f"} or {h["id"] for h in self.model["hisse"]}
            test = lambda s: not inme & set(s.haath) and not any(f in inme for _, f, _ in aage(self.model, s, self.band()))
            return test, test(h), False
        if ask["kya"] == "haal" and ask.get("haal") == "ruka":
            test = lambda s: ask["hissa"] not in s.haath and not any(f == ask["hissa"] for _, f, _ in aage(self.model, s, self.band()))
            return test, test(h), False
        if ask["kya"] == "haal" and ask.get("key"):
            key, mine = ask["key"], [g["id"] for g in self.model["hisse"] if ask["key"] in g["leta"] and self.dhang[g["id"]] == "ujala"]
            n = lambda s: len(s.lage.get(key, ())) + sum(1 for f in mine for x, _ in s.haath.get(f, ()))      # what light has only excited sits there still
            most = self.model["jagah"][_todo(key)[1]]["seat"].get(_todo(key)[0]) or 1
            test = (lambda s: n(s) == 0) if ask["haal"] == "khaali" else (lambda s: n(s) >= most)
            return test, test(h), False
        if ask["kya"] == "safar":
            a, b = self._b(ask)
            if not b:                                                # it leaves where it was
                return (lambda s: any(s.kya.get(n) == ask["cheez"] and len(r) > len(h.raah.get(n, ())) and r[-1][0] == "@" and any(x in a for x in r[len(h.raah.get(n, ())) - 1:-1]) for n, r in s.raah.items())), bool(self.akhri and self.akhri["se"] & a), False
            here = _pahuncha(h, ask["cheez"], a, b)
            step = bool(here) and len(b) > 1 and not a
            if step:
                return (lambda s: any(len(s.raah[n]) > len(h.raah[n]) and s.raah[n][-1][0] == "f" for n in _pahuncha(s, ask["cheez"], a, b, h.raah) & here)), True, True
            return (lambda s: _pahuncha(s, ask["cheez"], a, b, h.raah)), bool(here), False
        return (lambda s: False), False, False

    def banao(self, chalu: bool) -> None:
        first, done = not chalu, set()
        for i, ask in enumerate(self.asks):
            if ask["kya"] == "roshni":                               # the light falls from now on
                self.mila[i] = {"film": ask["kab"], "world": self.shuru + ask["kab"]}
            if ask["kya"] in ("band", "kholo"):
                if first:
                    self.shuru = self.khali = 1.0
                first = False
                (self.roko_hissa if ask["kya"] == "band" else self.kholo)(i, ask)
                continue
            if i in done or ask["kya"] not in KARTE:
                continue
            if ask.get("kai", 1) > 1:
                self.baar(i, ask)
                first = False
                continue
            if self.chalti and ask["kya"] == "safar" and ask.get("se") and self.saath_chalo(i, ask):      # all are still at work: the eye follows one of them the whole way
                continue
            h = ab(self.chalao(max(self.khali, self.shuru)))
            if ask.get("phera") == 0 and (saath := self.phera(i, h)):
                done |= set(saath)
                first = False
                continue
            hua, so, step = self.lakshya(ask, h)
            line, said = _aam(self.lines[ask["n"]]["bol"]), self.shuru + ask["kab"]
            if ask["kya"] == "haal" and self.band() and not ask.get("badal"):      # what comes of it that one is shut: the others go on till it is so
                self.natija(i, ask, hua)
                continue
            got = raasta(self.model, h, hua, roko=self.roko(i), band=self.band())
            if got is None and first:                                # what has to be done before it takes no time of the film's: a long way is looked for too (NADPH is made of two electrons, and this world begins with none on its way)
                got = raasta(self.model, h, hua, roko=self.roko(i), band=self.band(), most=PEHLE_TAK, nodes=PEHLE_DEKHE)
            if ask["kya"] == "atka":
                self.atka(i, ask, so, got, h)
                continue
            beeta, phir = bool(GAYA.search(line)) and not PHIR.search(line), bool(PHIR.search(line))
            here = _pahuncha(h, ask["cheez"], *self._b(ask)) if ask["kya"] == "safar" else set()
            fresh = ask["kya"] in ("josh", "urja", "chale") or bool(here & set(self.hua[-1:]))      # what stands there is what was seen to go there last
            aadha = ask["kya"] == "safar" and not beeta and any(self.dhang[f] == "ujala" and h.kya.get(n) == ask["cheez"] for f, v in h.haath.items() for n, _ in v)      # one has just been excited and has not left yet: this line tells where it goes
            dam_so = 99.0 if not so or step or aadha and got is not None else 0.4 if beeta or ask["kya"] == "haal" else 3.0 if fresh else 14.0
            roka = self.roko(i)
            dam_naya = 99.0 if got is None or so and ask["kya"] in ("josh", "urja", "chale") else 1.2 * len(got[0]) + ROKO * sum(1 for x in got[0] if x in roka) + (6.0 if beeta else 0.0) - (6.0 if phir else 0.0)      # what is so already is not brought about by another's turn
            if got is not None and so and self.tay(got[0], self.shuru + ask["ant"], self.shuru + self.when[ask["n"]][0])[-1][3] > self.shuru + ask["ant"] + 0.3:
                dam_naya += 14.0                                     # there is no time for it while this line is said, and it has been seen
            if so and (dam_so <= dam_naya or got is None):           # it has been seen: the voice looks back at it
                nag = max(here & set(self.hua) or here, default=None) if ask["kya"] == "safar" else None
                self.mila[i] = {"film": round(ask["kab"], 2), "world": round(said, 2), "pehle_se": True, **({"nag": (nag,)} if nag is not None else {})}      # which one it is, is seen
                if ask["kya"] == "chale" and self.dhang[ask["hissa"]] == "chalta" and self.pal.get(ask["hissa"]) and self.pal[ask["hissa"]][-1][3] is None:
                    self.pahunche(i, ask)
                continue
            if got is None and (way := self.ring(ask)):              # there is no time or room for it to be gone just now ("the electron went straight on, from water to NADP⁺"): the ring goes the whole way, stop by stop
                ask.update({"kya": "dekho", "raah": way})
                continue
            if got is None and ask["kya"] == "haal" and (f := ask.get("badal") or ask.get("liya")) and (hua_ := [m for j, m in self.mila.items() if self.asks[j].get("badal") == f and self.asks[j]["n"] < ask["n"] and not m.get("pehle_se")]):      # it has been seen to do so in this film, and has not what it needs to do it once more: the voice looks back at it
                self.mila[i] = {"film": round(ask["kab"], 2), "world": hua_[-1]["world"], "pehle_se": True}
                continue
            if got is None:
                self.kami.append((i, "no moment of the world fits here: no turns of its parts bring this about from how it then stands"))
                continue
            way = self.pehle_ka(got[0], h, ask) if first else got[0]      # what had to be done before the film begins was done before it: only the last turn is told
            if ask["kya"] == "urja" and way == [("lo", ask["hissa"])]:      # the light has come: when it is told that this excites it, that is seen then
                self.bandho(i, [], way, h)
                self.uttejit(i, done)
                first = False
                continue
            saath = self.saath(i)                                    # what the next lines tell of the same journey
            self.bandho(i, saath, way, ab(self.chalao(max(self.khali, self.shuru))) if first else h)
            done |= set(saath)
            first = False

    def aadha(self, i: int) -> bool:
        """Does a later line tell the end of the very journey that ask ``i`` begins ("the last one goes to PS I itself"; who fills the empty place?; "it comes to P700 with the electron")? Then this line sees it on its way, and that
        one sees it arrive: standing at the door through the question it would be the answer, and the line that tells of its coming would have nothing to show (the rehearsal of 11.6 V2, 30 December 2026)."""
        me = self.asks[i]
        for q in self.asks[i + 1:]:
            if q["n"] > me["n"] + AAGE_TAK or q["kya"] in ("safar", "josh", "urja", "atka", "band", "kholo"):
                return False
            if q["kya"] == "chale" and q["hissa"] == me["hissa"] and q["n"] > me["n"]:
                return True
        return False

    def pahunche(self, i: int, ask: dict) -> None:
        """One that has its load is told to go: it goes with it to the door, and stands there till a line tells that it gives; or, when a later line tells how it comes there (``aadha``), it goes a part of the way and waits for it."""
        s, f = self.shuru, ask["hissa"]
        a = max(self.khali, s + ask["kab"] - 0.3)
        row = self.pal[f][-1]
        b = max(a + 1.2, min(a + LAMBA * (1.0 if row[2] is None else 0.6), s + ask["ant"] - 0.1))
        if row[2] is not None:                                       # the second part of its way
            row[3], row[5][1] = round(b, 2), round(a, 2)
        elif self.aadha(i):
            row += [None] * (5 - len(row)) + [[round(b, 2), None, BEECH]]      # the sixth: from when it waits on its way, till when, and where
            row[2] = round(a, 2)
        else:
            row[2:4] = [round(a, 2), round(b, 2)]
        self.ghatna.append({"kya": "chale", "f": f, "a": round(a, 2), "b": round(b, 2), "n": ask["n"], "ask": i, "akhri": True})
        self.mila[i] = {"world": round(b, 2), "se": round(a, 2), "film": round(b - s, 2), "film_se": round(a - s, 2)}
        self.khali = max(self.khali, b + BAAD)

    # -- one that is shut
    def chhodo(self, a: float) -> None:
        """One that was told to take and not yet to give would stand in everybody's way when all go on: it gives."""
        for f, rows in self.kram.items():
            if f not in ("khula", "band") and rows and rows[-1][1] is None:
                rows[-1][1] = round(a + 0.8, 2)
                self.dwar_tak(f, a, a + 0.7)

    def roko_hissa(self, i: int, ask: dict) -> None:
        """A part is shut on its word: from now on it begins nothing. That alone is seen: what comes of it waits for the line that tells of it."""
        t = max(self.shuru + ask["kab"], self.khali - BAAD)
        khule = self.bina                                            # what was wanting till now is wanting no more: one "without" at a time
        self.bina = set(ask["hisse"]) if ask.get("bina") else set()
        self.kram["band"] = [(f, a, round(t, 2)) if b is None and f in khule else (f, a, b) for f, a, b in self.kram.get("band", []) if b is not None or f in khule] + [(f, round(t, 2), None) for f in ask.get("hisse") or [ask["hissa"]]]
        self.mila[i] = {"world": round(t, 2), "film": round(t - self.shuru, 2)}
        self.khali, self.chalti = max(self.khali, t + PEHLE), None

    def kholo(self, i: int, ask: dict) -> None:
        """It is opened, and all go on till the line has been said."""
        s, self.bina = self.shuru, set()
        t = max(s + ask["kab"], self.khali)
        self.kram["band"] = [(f, a, round(t, 2) if b is None else b) for f, a, b in self.kram.get("band", [])]
        agla = next((q["kab"] for q in self.asks[i + 1:] if q["kya"] in KARTE), self.when[-1][1] + 2.0)
        b = max(t + 2.5, s + min(max(ask["ant"], ask["kab"] + 4.0), agla))
        self.chhodo(t)
        self.kram["khula"] = [*self.kram.get("khula", []), (round(t + 0.2, 2), round(b, 2), 1.0)]
        self.ghatna.append({"kya": "sab", "f": None, "a": round(t, 2), "b": round(b, 2), "n": ask["n"], "ask": i, "akhri": True})
        self.mila[i] = {"world": round(t, 2), "film": round(t - s, 2)}
        self.khali, self.akhri, self.hua, self.chalti = b + 0.8, None, [], i

    def natija(self, i: int, ask: dict, hua) -> None:
        """What comes of it that one is shut: all the others go on by themselves from this line's beginning till it is as the line says, and stays so; then they stand, till the next line tells more."""
        s = self.shuru
        a = max(self.khali, s + self.when[ask["n"]][0] + 0.2)
        self.chhodo(a)
        lamba = 90.0 if ask.get("sab") else 45.0                     # till the last of all has stopped takes longer than till the next one has
        for x in (1.0, 0.85, 0.7, 0.55, 0.42, 0.3, 0.2, 0.15):        # a big store runs dry in a time-lapse and not into the next line: "RuBP banta rahe to chakkar chalta rehta hai" was said over a world that still stood (11.7.2 c, 31 December 2026)
            kram = {**self.kram, "khula": [*self.kram.get("khula", []), (round(a, 2), round(a + lamba, 2), x)]}
            run = ghatna.chalao(self.model, kram=kram, T=a + lamba)
            tab = None
            for t in sorted({round(t, 2) for e in run.kaam for t in (e["t0"], e["t1"]) if a < t < a + lamba} | {round(a, 2)}, reverse=True):      # from the end back, as long as it is so
                if not hua(ab(ghatna.chalao(self.model, kram=kram, T=t + 0.06))):
                    break
                tab = t
            if tab is None:
                self.kami.append((i, "though the others go on, it does not come to this"))
                return
            if tab <= s + ask["ant"] - 0.2:
                break
        if tab <= a + 0.06:                                          # it is so already, and will be: the line looks at it
            self.mila[i] = {"film": round(ask["kab"], 2), "world": round(max(s + ask["kab"], self.khali), 2), "pehle_se": True}
            return
        self.kram["khula"] = [*self.kram.get("khula", []), (round(a, 2), round(tab + 0.1, 2), x)]
        self.ghatna.append({"kya": "sab", "f": None, "a": round(a, 2), "b": round(tab, 2), "n": ask["n"], "ask": i, "akhri": True})
        self.mila[i] = {"world": round(tab, 2), "se": round(a, 2), "film": round(tab - s, 2), "film_se": round(a - s, 2)}
        self.khali, self.akhri, self.hua, self.chalti = tab + BAAD, None, [], None

    def atka(self, i: int, ask: dict, so: bool, got, h: Haal) -> None:
        """It would go on, and the one before it is shut: it comes to the door, strives, and stays where it is."""
        s = self.shuru
        if not so:
            if got is None:
                self.kami.append((i, "nothing of its kind comes to the one that is shut"))
                return
            self.asks[i] = {**ask, "kab": max(self.when[ask["n"]][0], ask["kab"] - 1.5)}      # it has come there when the voice says that it does not get through
            self.bandho(i, [], got[0], h)
            self.asks[i] = ask
        a = max(self.khali - (0.0 if so else BAAD - 0.2), s + ask["kab"] - 0.3)
        b = max(a + 1.8, s + ask["ant"] - 0.1)
        self.koshish.append([ask["key"], ask["hissa"], round(a, 2), round(b, 2)])
        self.mila[i] = {"world": round(a + 0.6, 2), "se": round(a, 2), "film": round(a + 0.6 - s, 2), "film_se": round(a - s, 2), "koshish": True}
        self.khali = max(self.khali, b + 0.2)

    def roko(self, i: int) -> set:
        """What would undo what the lines hold on to: a place a line has just called empty is filled by nobody before a line tells of it."""
        out = set()
        for j in range(i - 1, -1, -1):
            a = self.asks[j]
            if a["n"] < self.asks[i]["n"] - 6:
                break
            if a["kya"] == "haal" and a.get("haal") == "khaali" and a.get("key"):
                mine = "@" + _todo(a["key"])[1]
                if mine not in self._b(self.asks[i])[1]:
                    out |= {("de", h["id"]) for h in self.model["hisse"] if a["key"] in h["deta"]}
                break
        # and what a line that is still to come tells is not done before it is told: the light does not excite it two lines early, and who fills the empty seat is not seen before that is asked
        me, apna = self.asks[i], set()
        def turns(q):
            if q["kya"] in ("josh", "urja"):
                return {("lo", q["hissa"])}
            if q["kya"] == "safar" and q.get("kai", 1) == 1:
                b = self._b(q)[1]
                return {("lo", x) for x in b if x[0] == "f"} | {("de", h["id"]) for h in self.model["hisse"] for k in h["deta"] if _todo(k)[0] == q["cheez"] and "@" + _todo(k)[1] in b}
            return set()
        apna = turns(me)
        for q in self.asks[i + 1:]:
            if q["n"] > me["n"] + AAGE_TAK or q["kya"] in ("band", "kholo"):
                break
            if q["n"] > me["n"]:
                out |= turns(q) - apna
        return out

    def saath(self, i: int) -> list:
        """The asks of the next lines that tell of this very journey on: the same thing, to the same place, and nothing else asked for in between."""
        me, out = self.asks[i], []
        if me["kya"] != "safar" or not me.get("tak"):
            return out
        b = self._b(me)[1]
        for j in range(i + 1, len(self.asks)):
            q = self.asks[j]
            if q["n"] > me["n"] + 3 or q["kya"] in ("haal", "josh", "star", "roshni", "urja", "chale", "band", "kholo", "atka"):
                break
            if q["kya"] != "safar":
                continue
            qa, qb = self._b(q)
            if q["cheez"] != me["cheez"] or q.get("kai", 1) > 1 or PHIR.search(_aam(self.lines[q["n"]]["bol"])) or GAYA.search(_aam(self.lines[q["n"]]["bol"])) or not (qb & b) or len(self._b(me)[1]) > 1 and not self._b(me)[0]:
                break
            out.append(j)
        return out

    def pehle_ka(self, way: list, h: Haal, ask: dict) -> list:
        """The turns a first line stands on, done before the film opens: all but the last thing that is told. And what those left bare is made good again where that can be done with nobody noticing."""
        last = len(way) - 1
        if way[last][0] == "de" and last and way[last - 1] == ("lo", way[last][1]):
            last -= 1
        before, told = way[:last], way[last:]
        t = 0.3
        def karo(kya, f):
            nonlocal t
            d = self.dhang[f]
            long = (LO[d] if kya == "lo" else RAKHE[d] + UDA[d]) * 0.8 + (0.0 if kya == "lo" else self.ek_ek[f])
            self.likho([(kya, f, t, t + long)], None)
            t += long + 0.1
        for kya, f in before:
            karo(kya, f)
        if before:
            rest = {k: len(v) for k, v in ab(ghatna.chalao(self.model, kram={}, T=0.1)).lage.items() if self.model["jagah"][_todo(k)[1]]["seat"].get(_todo(k)[0])}
            now = ab(self.chalao(t + 1.0))
            keep = set(told)
            for _ in range(4):                                       # a seat that was full at first and is bare now
                bare = [k for k, n in rest.items() if len(now.lage.get(k, ())) < n]
                if not bare:
                    break
                more = raasta(self.model, now, lambda s: all(len(s.lage.get(k, ())) >= rest[k] for k in bare), roko=keep, most=4, nodes=600)
                if not more or set(more[0]) & keep:
                    break
                for kya, f in more[0]:
                    karo(kya, f)
                now = ab(self.chalao(t + 1.0))
        self.shuru = round(t + TAIYAARI, 2) if before else 1.0
        self.khali = self.shuru
        for g in self.ghatna:
            g["pehle"] = True
        return told

    def poora(self, ask: dict) -> bool:
        """Does it tell of a whole journey, over three parts or more ("first PS II, then the chain, then PS I")?"""
        if ask["kya"] != "safar" or not ask.get("se") or not ask.get("tak"):
            return False
        a, b = self._b(ask)
        now, seen, n = {h["id"] for h in self.model["hisse"] if h["id"] in a or any("@" + _todo(k)[1] in a for k in h["leta"])}, set(), 0
        while now and n < 9:
            n += 1
            gives = {k for h in self.model["hisse"] if h["id"] in now for k in h["deta"] if _todo(k)[0] == ask["cheez"]}
            if now & b or any("@" + _todo(k)[1] in b for k in gives):
                return n >= 3
            seen |= now
            now = {h["id"] for h in self.model["hisse"] if set(h["leta"]) & gives} - seen
        return False

    def saath_chalo(self, i: int, ask: dict) -> bool:
        """A whole journey told while all are at work ("first PS II, then the chain, then PS I"): they go on, and of those that set out on this line's word one is followed to its end."""
        from .ghatna_film import padaav
        s, (a, b) = self.shuru, self._b(ask)
        end = s + max(ask["ant"], self.when[-1][1] if ask["n"] == len(self.lines) - 1 else 0.0) + 0.6
        since, till, x = self.kram["khula"][-1]
        kram = {**self.kram, "khula": [*self.kram["khula"][:-1], (since, round(end, 2), x)]}
        run = ghatna.chalao(self.model, kram=kram, T=end + 0.5)
        best, chala = None, None                                     # chala: one that sets out on this word and is not there yet when the line ends: the next line may follow it on
        for n, rows in padaav(run).items():
            if run.nag[n] != ask["cheez"]:
                continue
            for where, _, till in rows:
                if where in a and abs(till - s - ask["kab"]) < 2.5 and (chala is None or abs(till - s - ask["kab"]) < abs(chala[0] - s - ask["kab"])):
                    chala = (till, end, n)
            for j, (where, came, _) in enumerate(rows):
                if where in b and s + ask["kab"] < came <= end:
                    i0 = next((m for m in range(j - 1, -1, -1) if rows[m][0] in a), None)
                    if i0 is not None and n == self.peechha:         # the one that the line before this has set out with
                        best = (s + ask["kab"], came, n)
                        break
                    if i0 is not None and (best is None or best[2] != self.peechha) and (best is None or abs(rows[i0][2] - s - ask["kab"]) < abs(best[0] - s - ask["kab"])):
                        best = (rows[i0][2], came, n)
        if best is None or best[0] < s + ask["kab"] - 2.5:           # none that sets out about now comes there in time
            if chala is None:
                return False
            best = chala
        self.peechha = best[2]
        self.kram, self.khali = kram, end + 0.3
        for g in self.ghatna:
            if g["kya"] == "sab" and g["ask"] == self.chalti:
                g["b"] = round(end, 2)
        self.mila[i] = {"world": round(best[1], 2), "se": round(best[0], 2), "film": round(best[1] - s, 2), "film_se": round(best[0] - s, 2), "nag": (best[2],), "chalte": True}
        return True

    def bandho(self, i: int, saath: list, way: list, h: Haal) -> None:
        """A way laid on its words: done when its word is spoken; with ``saath``, spread over the words of all the lines that tell of it."""
        self.chalti = None
        ask, s = self.asks[i], self.shuru
        last = self.asks[saath[-1]] if saath else ask
        ant = s + min(last["kab"] + DER, last["ant"] - 0.05)
        begin = s + self.when[ask["n"]][0]
        own = {k for h in self.model["hisse"] if h["id"] in {f for _, f in way} for k in [*h["leta"], *h["deta"]]}
        baad = [q for j, q in enumerate(self.asks) if j > i and j not in saath and q["n"] == last["n"] and q["kya"] in KARTE]
        aur = ask["kya"] == "atka" or any(q["kya"] != "haal" or q.get("key") not in own for q in baad)      # the line has more to show after this, and needs its time
        tak = min([last["ant"] - 0.35, *(q["kab"] for q in baad)])      # and what it says has come of it, has come of it when it says so
        rows = self.tay(way, ant, begin, 0.0 if aur else s + tak)
        if saath and rows:
            words = [s + self.asks[j]["kab"] for j in (i, *saath)]
            f = way[-1][1]
            if len(way) <= 2 and way[-1][0] == "de":                 # one part's journey: it sets out on the first word, stands at the door on the last but one, gives on the last
                lo = [r for r in rows if r[0] == "lo"]
                a = max(self.khali, words[0])
                if lo:
                    a = max(self.khali, begin, words[0] - LO[self.dhang[f]])
                    rows = [("lo", f, a, a + LO[self.dhang[f]])]
                    a = rows[0][3]
                else:
                    rows = []
                rows.append(("de", f, a, max(ant, a + 1.2)))
                self.likho(rows, ask["n"], i)
                if len(words) > 2:                                   # and there it stands till its word
                    self.pal[f][-1][3] = round(min(self.pal[f][-1][3], words[-2] + DER), 2)
                if len(self.pal[f][-1]) < 6:
                    self.pal[f][-1][2] = round(max(a, self.pal[f][-1][3] - LAMBA), 2)      # it sets out in time, and does not creep for a quarter of a minute
            else:                                                    # over several parts: each its share of the lines
                k = (ant - max(self.khali, begin, words[0] - 0.4)) / max(0.1, rows[-1][3] - rows[0][2])
                a0 = max(self.khali, begin, words[0] - 0.4)
                rows = [(kya, f, a0 + (a - rows[0][2]) * k, a0 + (b - rows[0][2]) * k) for kya, f, a, b in rows] if k > 1 else rows
                self.likho(rows, ask["n"], i)
        else:
            f, bane = way[-1][1], s + (ask.get("bane") or 0.0)
            if ask.get("bane") and not saath and not baad and rows[-1][0] == "de" and not self.dhang[f] and bane > rows[-1][3] + 0.6:      # it is at its work from its own word on, and gives what it makes on the word that says so: the line does not stand still after a hurried turn
                end = min(bane + DER, s + last["ant"] - 0.35)
                rows[-1] = (*rows[-1][:3], end)
            self.likho(rows, ask["n"], i)
        run = self.chalao(self.khali + 0.2)
        then = ab(run)
        a, b = self._b(ask) if ask["kya"] == "safar" else (set(), set())
        moved = [n for n, r in then.raah.items() if ask["kya"] == "safar" and then.kya.get(n) == ask["cheez"] and len(r) > len(h.raah.get(n, ())) and (not b or r[-1] in b)]
        done = rows[-1][3]
        self.hua += moved[:1]
        self.akhri = {"b": done, "nag": moved, "se": {x for n in moved for x in then.raah[n][:-1][-3:]}}
        ek = {"world": round(done, 2), "se": round(rows[0][2], 2), "film": round(done - s, 2), "film_se": round(rows[0][2] - s, 2), **({"nag": tuple(moved[:1])} if moved else {})}
        self.mila[i] = {**ek, **({"ant": last["ant"]} if saath else {})}
        for j in saath:
            self.mila[j] = {**ek, "saath": i}

    def ring(self, ask: dict) -> list:
        """The way of a journey as this world's parts would take the thing, from part to part: [] when it is none, or when a part of it is shut."""
        if ask["kya"] != "safar" or not ask.get("se") or not ask.get("tak") or ask.get("kai", 1) > 1:
            return []
        a, b = ({q for i in ask[x] for q in self.samooh.get(i, [i])} for x in ("se", "tak"))
        se = {i for i in a if i[0] == "@"} | {"@" + _todo(k)[1] for h in self.model["hisse"] if h["id"] in a for k in h["deta"] if _todo(k)[0] == ask["cheez"]}
        way = raah_tak(self.model, ask["cheez"], sorted(se), sorted(b))
        return way if len(way) > 3 and not set(way) & set(self.band()) else []

    def phera(self, i: int, h: Haal) -> list:
        """One whole round, told with its stops ("P 700 se acceptor, phir kadi, phir wapas P 700"): the parts have their turns one after another without a rest, and it is home when the line has said so. [the asks that are met]; [] when the world does not
        allow it just then. (It stood still for the seven seconds of that line, and moved after it: 11.6.2, 31 December 2026.)"""
        s, me = self.shuru, self.asks[i]
        sab = [j for j, q in enumerate(self.asks) if q["n"] == me["n"] and "phera" in q]
        way, tukde = [], []
        for j in sab:
            got = raasta(self.model, h, self.lakshya(self.asks[j], h)[0], roko=self.roko(j), band=self.band())
            if got is None:
                return []
            tukde.append((j, len(got[0])))
            way, h = way + got[0], got[1]
        rows, k = self.tay(way, s + min(self.asks[sab[-1]]["kab"] + DER, me["ant"] - 0.35), s + self.when[me["n"]][0]), 0
        self.chalti = None
        for j, n in tukde:
            mine, k = rows[k:k + n], k + n
            self.likho(mine, me["n"], j)
            self.mila[j] = {"world": round(mine[-1][3], 2), "se": round(mine[0][2], 2), "film": round(mine[-1][3] - s, 2), "film_se": round(mine[0][2] - s, 2)}
        self.akhri = {"b": rows[-1][3], "nag": [], "se": set()}
        return sab

    def baar(self, i: int, ask: dict) -> None:
        """Again and again: from this word to its line's end all work as they do by themselves, as quickly as it takes for so many to come, and then stand again."""
        s = self.shuru
        agla = next((q["kab"] for q in self.asks[i + 1:] if q["kya"] in KARTE and not self.poora(q)), self.when[-1][1] + 2.0)      # and on, while the next lines ask for nothing else
        a, b = max(self.khali, s + ask["kab"] - 0.6), s + max(ask["ant"], ask["kab"] + 5.0, min(agla - 3.0, ask["kab"] + 16.0))
        se, tak = self._b(ask)
        self.chhodo(a)
        def din(khula: list) -> tuple:
            kram = {**self.kram, "khula": [*self.kram.get("khula", []), *khula]}
            run = ghatna.chalao(self.model, kram=kram, T=b + 1.0)
            return kram, [e for e in run.kaam if e["k"] == "do" and a < e["t1"] <= b + 0.6 and _todo(e["key"])[0] == ask["cheez"] and "@" + _todo(e["key"])[1] in tak]
        for x in (1.0, 0.85, 0.7, 0.6, 0.5, 0.42, 0.35):
            kram, came = din([(round(a, 2), round(b, 2), x)])
            if len(came) >= ask["kai"] or x <= 0.6 and len(came) >= 2:      # twice, that an eye can follow, is better than three times in a flurry
                break
        # "the electron that comes from PS II makes it whole again, and so it goes on and on": the first one comes while that is said. It came two seconds into the next line, and "whole" stood written over a seat with a plus (job
        # bi6-g). All set out as the line begins, and go quicker till that first one is there; then on as before
        ant = s + ask["ant"] - 0.3
        if ask.get("se") and came and came[0]["t1"] > ant:
            a = min(a, max(self.khali, s + self.when[ask["n"]][0]))
            for y in (z for z in (0.85, 0.7, 0.6, 0.5) if z <= x):
                _, jald = din([(round(a, 2), round(b, 2), y)])
                if jald and jald[0]["t1"] <= ant:
                    till = round(jald[0]["t1"] + 0.3, 2)
                    k2, c2 = din([(round(a, 2), till, y), (till, round(b, 2), x)])
                    if c2 and c2[0]["t1"] <= ant and len(c2) >= min(2, len(came)):
                        kram, came = k2, c2
                    break
        self.kram = kram
        self.ghatna.append({"kya": "sab", "f": None, "a": round(a, 2), "b": round(b, 2), "n": ask["n"], "ask": i, "akhri": True})
        self.khali = b + 0.8
        self.akhri, self.hua, self.chalti = None, [], i              # all of it went at once: a journey told of after this is shown by itself
        if len(came) < min(2, ask["kai"]):                           # twice is again; a long round does not go three times into one line
            self.kami.append((i, f"it comes {len(came)} times while the line is spoken, and {ask['kai']} are told of"))
        self.mila[i] = {"world": round(came[-1]["t1"], 2) if came else round(b, 2), "se": round(a, 2), "film": round((came[-1]["t1"] if came else b) - s, 2), "film_se": round(a - s, 2), "nag": tuple(dict.fromkeys(e["nag"] for e in came))[-3:], **({"pehla": round(came[0]["t1"] - s, 2)} if came else {})}

    # -- the film
    def film(self) -> dict:
        end = self.when[-1][1]
        run = self.chalao(self.shuru + end + 2.0)
        return {"runs": {"r0": run}, "gaanth": [[0.0, round(self.shuru, 3), "r0"], [round(end, 2), round(self.shuru + end, 3), "r0"]], "mila": self.mila, "tez": {}, "daam": 0.0, "kahani": self}


def _aam(text) -> str:
    from .sawaal import _plain
    return _plain(text)


def film_ka(k: Kahani, p: dict, model: dict, known: dict) -> dict:
    """The film as data, in ``ghatna_film.banao``'s form."""
    from . import ghatna_film as gf
    got, names = k.film(), {}
    for said, id_ in known.items():
        names.setdefault(id_, said)
    names = {**names, **gf.film_ke_naam(p, model)}
    lines, when, asks = k.lines, k.when, k.asks
    if p.get("gina"):
        jahan_hai(k, got["runs"]["r0"], gf.Naam(p, model))
    atom_ginti(k, got["runs"]["r0"])
    itne_ginti(k, got["runs"]["r0"], gf.gk.Bol(p, model))
    film = {"schema": gf.SCHEMA, "naam": p["naam"], "lines": [{"n": x["n"], "point": x["point"], "bol": x["bol"], "a": a, "b": b} for x, (a, b) in zip(lines, when)],
            "gaanth": got["gaanth"], "runs": got["runs"], "tez": {}, "daam": 0.0, "seekha": known, "naye_naam": names}
    film["nazar"] = nazar(k, gf.nazar(p, model, asks, k.mila, when))
    bad = dict(k.kami)
    film["baaki"] = [{"n": lines[a["n"]]["n"], "point": lines[a["n"]]["point"], "shabd": a["shabd"], "kyun": a.get("kami") or bad.get(i) or "no moment of the world fits here"}
                     for i, a in enumerate(asks) if a["kya"] == "nahi" or a.get("kami") or i in bad or a["kya"] in KARTE and i not in k.mila]
    film["asks"], film["mila"], film["kahani"] = asks, k.mila, k
    if star := star_ka(k, film):
        for r in star["rows"]:                                       # one name for one thing: on the scale as in the world
            if (known_as := names.get("@" + r[0].rstrip("*")) or names.get(r[0])):
                r[1] = known_as + ("*" if r[0].endswith("*") else "")
        film["star"] = star
    film["shabd"], film["bole"] = shabd_card(k, film, names), bole_naam(k)
    film["prashn"] = [[ask["prashn"], round(ask["kab"], 2), round(min(when[ask["n"]][1] + 1.2, when[ask["n"] + 1][0] + 0.5 if ask["n"] + 1 < len(when) else 1e9), 2)] for ask in asks if ask.get("prashn")]      # a question mark that stands at a place
    apna = {_aam(str(r.get("naam"))): key for key, r in k.p["cheez"].items() if (r or {}).get("naam") and _aam(str(r["naam"])) != _aam(key)}      # "triose phosphate" is drawn as the G3P that it is
    film["soochi"] = [[sorted([[*q, apna[_aam(q[0])]] if _aam(q[0]) in apna else q for q in ask["items"]], key=lambda q: q[2]), round(min(when[ask["n"]][1] + 1.2, when[ask["n"] + 1][0] + 0.5 if ask["n"] + 1 < len(when) else 1e9), 2), round(min(ask["kab"], *(q[2] for q in ask["items"])), 2)] for ask in asks if ask.get("items")]
    film["par"] = [[x, w, round(max(when[ask["n"]][0], ask["kab"] - 0.15), 2), round(when[ask["n"]][1], 2)] for ask in asks for x, w in ask.get("par") or []]
    return film


def atom_ginti(k: Kahani, run) -> None:
    """The lines that count atoms: at the first moment from their word on (till the line's end) at which some place or hand holds just so many, those things and their sum are shown ("3 × 5 = 15 carbon"). Where none does, it is said."""
    from . import anu_ginti
    from .ghatna_film import padaav
    stops = None
    for i, ask in enumerate(k.asks):
        if not ask.get("atom"):
            continue
        stops = stops or padaav(run)
        t, end = ask["kab"], max(ask["kab"], ask["ant"] - 0.8)
        if not ask.get("kul"):                                       # "let us count": only what is spoken of bears its number (every ATP stood there with its own ten carbons, 31 December 2026)
            if mera := sorted({n for where, rows in anu_ginti._rakhe(ask["ek"], run, stops).items() for a, b, _, n in rows if a <= k.shuru + t <= b}):
                k.mila[i] = {"film": round(t, 2), "world": round(k.shuru + t, 2), "pehle_se": True, "nag": mera}
            continue
        while t <= end + 1e-6:
            if got := anu_ginti.pal(ask["ek"], run, stops, ask["kul"], k.shuru + t):
                ask["kab"] = round(t, 2)
                k.mila[i] = {"film": round(t, 2), "world": round(k.shuru + t, 2), "pehle_se": True, **got}
                break
            t += 0.2
        else:
            k.kami.append((i, f"while it is said nothing in this world holds {ask['kul']} atoms together"))


def jahan_hai(k: Kahani, run, naam) -> None:
    """In a world laid out to be counted a line may look at a thing that has gone on, or has become another: "a round gives two triose" when the one triose lies outside, "the very three that the CO₂ brought" when no CO₂ is left. The eye
    looks where it lies now, or at what the line says it has become."""
    from . import anu_ginti
    from .ghatna_film import _cheezein, padaav
    rakhe = anu_ginti._rakhe({t: 1 for t in k.p["cheez"]}, run, padaav(run))      # what has become another is held no more
    for ask in k.asks:
        if ask["kya"] != "dekho" or ask.get("atom") or not any(x[0] == "=" for x in ask.get("dekho") or []):
            continue
        T = k.shuru + ask["kab"] + 0.3
        kahan = {}
        for where, rows in rakhe.items():
            for n in {n for a, b, _, n in rows if a <= T <= b} if where[0] != "*" else ():
                kahan.setdefault("=" + run.nag[n], set()).add(where)
        for key in ("dekho", "ghera"):
            ids = [y for x in ask.get(key) or [] for y in ([x] if x[0] != "=" or x in kahan else sorted((_cheezein(naam, ask.get("dikhe")) - {x}) & set(kahan)))]
            now = [{x} if x[0] != "@" or not any(q[0] == "=" for q in ids) or any(x in kahan.get(q, ()) for q in ids) else {next(iter(kahan[q])) for q in ids if len(kahan.get(q, ())) == 1} for x in ids]
            if ask.get(key):
                ask[key] = list(dict.fromkeys(y for one in now for y in sorted(one))) or ask[key]


def itne_ginti(k: Kahani, run, bol) -> None:
    """In a world laid out to be counted (``ghatna_gina``): "teen CO₂", "chhe 3-PGA" is written from the moment of its line at which just so many lie or are held together, and those are the ones that are lit. Where there are never so many
    while it is said, nothing is written: the number is then only spoken."""
    from . import anu_ginti
    from .ghatna_film import padaav
    stops = None
    for i, ask in enumerate(k.asks):
        if not ask.get("itne") or ask.get("atom"):
            continue
        stops, end = stops or padaav(run), max(ask["kab"], ask["ant"] - 0.8)
        part = next((h for h in k.model["hisse"] if h["id"] == (ask.get("badal") or ask.get("liya"))), None) if ask["kya"] == "haal" else None
        itne = [(t, n) for t, n in ask["itne"] if part is None or t in {_todo(x)[0] for x in part["deta" if ask.get("badal") else "leta"]}]      # "six triose": what comes of a turn, and not the six that went into it
        agla = next((q["kab"] for q in k.asks[i + 1:] if q["n"] == ask["n"] and q["kab"] > ask["kab"] + 0.3), end)      # the next thing that this line says takes its place
        t = ask["kab"]
        last = max(min(end, agla), min((k.mila.get(i) or {}).get("film", 0.0) + 0.3, ask["ant"] + 0.4, agla if agla < end else math.inf))      # where the last of the six comes as the line ends, it is written then
        while t <= last + 1e-6:
            for thing, n in itne:
                if got := anu_ginti.pal({thing: 1}, run, stops, n, k.shuru + t):
                    name = (bol.bahut if n > 1 else bol.cheez)(f"{thing}@.")
                    k.mila[i] = {**(k.mila.get(i) or {"film": round(t, 2), "world": round(k.shuru + t, 2), "pehle_se": True}), "gine": [[1, n]], "nag": got["nag"], "gine_se": round(t, 2), "itne_ka": f"× {name}" if name[:1].isdigit() else name}
                    break
            else:
                t += 0.2
                continue
            break


EXAM = re.compile(r"\bexam\b")


def shabd_card(k: Kahani, film: dict, names: dict) -> list:
    """The words that the writer wants seen with a line and that are no thing of the picture, each a card from its word to its line's end (NIYAM G3: "a word is a card, not a pin"): [[from, till, words, "exam" when its line is on the exam]]. For an ear that is shut:
    "greater = higher on this scale" was only spoken. Left out: a name that the picture bears already, a gain or loss (the seat wears its sign), what the scale itself writes, and a line that asks (its question has its own card)."""
    star = k.p.get("star") or {}
    out, here = [], {_aam(n) for n in [*names.values(), *film["seekha"], *(h["naam"] for h in k.model["hisse"]), *(str(j.get("naam") or "") for j in k.p["jagah"].values())]} | {re.sub(r"\s*\(.*?\)", "", _aam(h["naam"])).strip() for h in k.model["hisse"]}
    ends = [set(_aam(star.get(x)).split()) for x in ("upar", "upar_bhi", "neeche", "neeche_bhi") if star.get(x)]
    likhe = {r[3] for r in (film.get("star") or {}).get("kab") or [] if len(r) > 6}
    for i, ask in enumerate(k.asks):
        a, b = k.when[ask["n"]]
        m = LIKHA.search(str(ask.get("dikhe") or ""))
        said = m.group(1).strip(" .,") if m else ""
        if said in {w for _, w in ask.get("par") or []}:
            continue
        bade = re.match(r"([^,a-z]*[A-Z]{2}[^,a-z]*),\s*(?=[a-z])", said)      # "CYCLIC, gol teer ke beech": the word, and where it is to stand
        said = bade.group(1).strip() if bade else said
        if not said or CHARGE_LIKHA.search(said) or _aam(said) in here or any(set(_aam(said).split()) <= e for e in ends) or SAWAAL.search(_aam(k.lines[ask["n"]]["bol"])) or ask["n"] in likhe and ask["kya"] == "star":
            continue
        t = round(max(a, ask["kab"] - 0.15), 2)
        if (pehla := (k.mila.get(i) or {}).get("pehla")) is not None and pehla > t:      # what is told of again and again: "whole" stands there when it is whole, and not before
            t = round(pehla, 2)
            b = max(b, t + 1.6)
        if out and out[-1][1] > t:                                   # one at a time, each long enough to be read
            t = round(max(t, min(out[-1][0] + 1.6, b - 1.2)), 2)
            out[-1][1] = t
        out.append([t, round(max(b, t + 1.4), 2), said, *(["exam"] if EXAM.search(_aam(k.lines[ask["n"]]["bol"])) else [])])      # what an exam asks for in these words wears the exam's star, as in every film
    return [r for r in out if r[1] - r[0] > 0.6]


def nazar(k: Kahani, rows: list) -> list:
    """The eye's rows of a told world: one frame for each line, wide enough for all that the line tells of, taken up before it happens and held while it happens (the eye does not come nearer while
    an electron goes over); what is named is outlined on its word. A seat that wears its own state needs no plate that says "empty"."""
    saath, out = {}, []
    for i, m in k.mila.items():
        if "saath" in m:
            saath.setdefault(k.asks[m["saath"]]["n"], set()).add(k.asks[i]["n"])
    sab, gola = [(g["a"] - k.shuru, g["b"] - k.shuru) for g in k.ghatna if g["kya"] == "sab"], gol(k.model)
    def of(n):
        a, b = k.when[n]
        if any(x < b - 0.5 and a < y - 0.5 and b - a < 2 * (min(b, y) - max(a, x)) for x, y in sab):      # all are at work while it is said: all are seen
            return [h["id"] for h in k.model["hisse"]]
        ids = [x for a in k.asks if a["n"] == n for x in a.get("dekho") or [] if x[0] != "="]
        for g in k.ghatna:
            if g["n"] == n or any(n in more for first, more in saath.items() if first == g["n"]):
                h = next((h for h in k.model["hisse"] if h["id"] == g["f"]), None)
                if h:
                    ids += [h["id"], *("@" + _todo(q)[1] for q in [*h["leta"], *h["deta"]] if k.p["jagah"][_todo(q)[1]].get("seat") or q in gola)]      # and in a round whence it takes and whither it gives: "they become RuBP again" was seen with the RuBP's own place cut off
                elif g["kya"] == "sab":
                    ids += [q["id"] for q in k.model["hisse"]]
        for a in k.asks:                                             # a ring that goes round, or the way of a thing that becomes another: all of its way is in the picture
            if a["n"] == n and a["kya"] == "dekho" and (way := a.get("raah") or (gola if a.get("chale") else [])):
                ids += ["@" + _todo(x)[1] if "@" in x else x for x in way]
        for a in k.asks:
            if a["n"] == n and a["kya"] == "star":
                ids += ["@" + q for q in a.get("kis") or [] if q in k.p["jagah"]]
        return list(dict.fromkeys([*ids, *(_naam_liye(k, k.lines[n]["bol"]) if ids else [])]))      # it only widens the frame: a line that points at nothing keeps the frame it has
    last = []
    seen = {n: of(n) for n in range(len(k.lines))}
    wears = {"@" + n for n, row in k.p["jagah"].items() if row.get("chhota") and list((row.get("seat") or {}).values()) == [1] and CHARGE.get(next(iter(row["seat"])))}
    begun = {}
    ruke = [(f, q[5][0] - k.shuru, (q[5][1] if q[5][1] is not None else math.inf) - k.shuru) for f, turns in k.pal.items() for q in turns if len(q) > 5]      # one that waits on its way for the line that tells of its coming stays in the frame (it stood behind the written line while the question was asked)
    tab = {a["n"]: m["film"] for i, m in k.mila.items() for a in [k.asks[i]] if a["kya"] == "haal" and a.get("haal") == "ruka" and m.get("film_se") is not None and m["film"] > m["film_se"] + 0.3}      # "stopped" is worn from when they have stopped: "RuBisCO: ruka" stood over it while it was still at work
    rows = [q for row in rows for q in ([{**row, "nishan": [m for m in row["nishan"] if m[1] != "ruka"]}, {**row, "a": round(max(row["a"] + 0.05, tab[row["n"]] - 0.1), 2)}] if row["n"] in tab and any(m[1] == "ruka" for m in row["nishan"]) and row["kya"] == "haal" else [row])]
    for row in rows:
        n = row["n"]
        last = seen[n] or last
        if ab_tak := [f for f, x, y in ruke if f not in last and x < k.when[n][1] - 0.5 and y > k.when[n][0] + 0.5]:
            row = {**row, "bhi": ab_tak}
        row = {**row, "aankh": last, "nishan": [m for m in row["nishan"] if m[0] not in wears], "sawaal": bool(SAWAAL.search(_aam(k.lines[n]["bol"])))}
        if n not in begun:                                           # it is where it is needed before the word comes
            begun[n] = True
            a = max(0.0, k.when[n][0] - 0.25)
            if a < row["a"] - 0.1 and (not out or a > out[-1]["a"] + 0.05):
                out.append({**{x: v for x, v in row.items() if x not in ("tatva", "gine", "gine_se", "tatva_ka")}, "a": round(a, 2), "nag": [], "dekho": [], "nishan": [m for m in (out[-1]["nishan"] if out else []) if m[1] in ("band", "nahi")], "kya": "nazar", "naam": out[-1]["naam"] if out else []})      # (a number is not written before its word)
        out.append(row)
    return out


def _naam_liye(k: Kahani, bol: str) -> list:
    """The parts whose very names are said in these words, in the order of the slip: all of them are in the line's picture. "The membrane of the grana has both photosystems, PS I as well as PS II" was said with PS I half outside it."""
    words = _aam(bol).split()
    return [h["id"] for h in k.model["hisse"] if (name := _aam(h["naam"]).split()) and any(words[n:n + len(name)] == name for n in range(len(words) - len(name) + 1))]


def bole_naam(k: Kahani) -> list:
    """[[the film's second, id]]: when the voice first says the very name of a part, whatever its line asks for. "The electron of PS II is on its way" was said over a picture in which every other part had its name (job bi6-h).
    (Not so for a place: its name in the slip may be an everyday word, as "Aage", the one after.)"""
    own = [(_aam(h["naam"]).split(), h["id"]) for h in k.model["hisse"]]
    out = {}
    for x, (a, b) in zip(k.lines, k.when):
        words = _aam(x["bol"]).split()
        for name, i in own:
            at = next((n for n in range(len(words) - len(name) + 1) if name and words[n:n + len(name)] == name), None)
            if at is not None:
                out.setdefault(i, round(a + (b - a) * at / max(1, len(words)), 2))
    return sorted([t, i] for i, t in out.items())


SOCHA = re.compile(r"^(?:(.+?)\s+k[aie]\s+)?\S+\s+(.+?)\s+(?:ke\s+(?:paas|upar)|par|mein)\b[^;]*\bdhundhl\w+\s+(?:dikh|khad|nazar)")
CHARGE_LIKHA = re.compile(r"^[+−-]?\s*\d*\s*(?:e⁻|e-|H⁺|H\+|charge)\s*$|^[+−-]\s*\d")
SAWAAL = re.compile(r"\b(?:socho|sochiye|batao|bataiye|kaun|kyun|kahan|kaise|kya)\b.*\b(?:hoga|hogi|honge|socho|sochiye|bharta|bharega|batao)\b")


def jaanch(film: dict) -> list:
    """The told film read back from its diary alone: at the moment written down for each ask, is it so?"""
    k, out = film["kahani"], []
    begin = k.shuru
    for i, ask in enumerate(k.asks):
        got = k.mila.get(i)
        if not got or ask["kya"] not in KARTE:
            continue
        where = f"line {ask['n'] + 1}, {ask['shabd']!r}"
        now = ab(k.chalao(got["world"] + 0.12))
        if ask.get("kai", 1) > 1 or got.get("chalte"):
            continue                                                 # counted when it was laid (``baar``, ``saath_chalo``)
        if ask["kya"] == "safar":
            a, b = k._b(ask)
            if b and not _pahuncha(now, ask["cheez"], a, b):
                out.append(f"{where}: nothing has come at that moment")
        elif ask.get("badal"):
            f = ask["badal"]
            if not any(e["k"] == "do" and e["f"] == f and got.get("se", got["world"] - 6) - 0.1 <= e["t0"] <= got["world"] + 0.2 for e in k.chalao(got["world"] + 0.3).kaam):
                out.append(f"{where}: {f} has not had its turn then")
        elif not k.lakshya(ask, now)[1]:
            out.append(f"{where}: it is not {ask.get('haal') or 'excited'} at that moment")
        if got["film"] > got.get("ant", ask["ant"]) + 0.4 and "saath" not in got:
            out.append(f"{where}: it comes {got['film'] - ask['ant']:.1f} s after the line has ended")
        if got["world"] < begin - 1e-6:
            out.append(f"{where}: it was before the film began")
    return out


# ---- how it looks (bie/brain/khel/ghatna_kahani.js) -------------------------------------------------------------------
def rang_nm(nm: float) -> list:
    """The colour an eye sees at a wavelength (nm): [r, g, b]. After Bruton's piecewise fit to the spectrum; past 645 nm it only grows darker: 680 is red, as 700 is, and never yellow."""
    x = float(nm)
    if x < 380 or x > 780:
        return [120, 120, 130]
    r, g, b = ((440 - x) / 60, 0, 1) if x < 440 else (0, (x - 440) / 50, 1) if x < 490 else (0, 1, (510 - x) / 20) if x < 510 else ((x - 510) / 70, 1, 0) if x < 580 else (1, (645 - x) / 65, 0) if x < 645 else (1, 0, 0)
    dim = 0.35 + 0.65 * (x - 380) / 40 if x < 420 else 1.0 if x < 660 else max(0.45, 1.0 - 0.35 * (x - 660) / 60)
    return [round(255 * (dim * v) ** 0.8) if v > 0 else 0 for v in (r, g, b)]


NISHAN = {1: ("⁺", "+"), -1: ("⁻", "−")}


def haalat(k: Kahani, run) -> dict:
    """{a place that is one body: {"key", "rows": [[from when, "aam" | "josh" | "kam" | "zyada", what it is called then, its sign]]}}: a seat of one, read from the diary. One that had an electron at
    first and has lost it is X⁺; one that had none and has got one is X⁻; what light excites is X*. A thing without charge leaves no sign."""
    out = {}
    for name, row in k.p["jagah"].items():
        seats = row.get("seat") or {}
        if not row.get("chhota") or list(seats.values()) != [1]:
            continue
        thing = next(iter(seats))
        key, base, rest = f"{thing}@{name}", str(row.get("naam") or name), int((row.get("hai") or {}).get(thing, 0))
        charge = CHARGE.get(thing, 0)
        todo = [(t, n) for t, n in run.levels.get(key, [])]
        rows, held = [[-1.0, "aam", base, ""]], None
        def likho(t, n, josh=False):
            d = (n - rest) * charge
            sign = NISHAN.get(max(-1, min(1, d)), ("", ""))
            new = [round(t, 2), "josh" if josh else "aam" if n == rest else "kam" if n < rest else "zyada", base + ("*" if josh else sign[0]), "" if josh else sign[1]]
            if rows[-1][1:] != new[1:]:
                rows.append(new)
        mine = {h["id"]: k.dhang[h["id"]] for h in k.model["hisse"] if key in h["leta"]}
        turns = [e for e in run.kaam if e["k"] == "kaam" and e["f"] in mine]
        for t, n in todo:
            e = next((e for e in turns if abs(e["t0"] - t) < 0.03), None)
            if e is None or n >= rest and rest and not e:
                likho(t, n)
                continue
            told = next((q for q in k.pal.get(e["f"], []) if abs(q[0] - e["t0"]) < 0.11), None)
            de = min(at for _, _, at in e["bana"])
            aaya = told[1] if told else e["t0"] + 0.3 * (de - e["t0"])
            likho(t, n + 1)                                          # it is there when its turn begins: one that comes in that very moment never stood in the count, and its seat kept the plus of the one before
            if mine[e["f"]] == "ujala":                              # it is excited when the light has come, and has lost it when it leaves
                likho(aaya, n + 1, josh=True)
                if de < run.T:
                    likho(de + 0.05, n)
            else:                                                    # it is there till the carrier takes it up
                likho(max(t, aaya - 0.25), n)
        rows.sort(key=lambda x: x[0])
        out[name] = {"key": key, "naam": base, "rows": rows}
    return out


UTAAR = re.compile(r"\b(?:de chuk\w*|deta jaa\w*|ghat\w*|kam ho\w*|kho\w*|utar\w*|downhill|neeche aa\w*)\b")      # it comes down on the scale
CHADHAO = re.compile(r"\b(?:dobara energy|phir se energy|energy chahiye|energy deti|energy deta|energy milti|dhakka|uchhal\w*|upar uth\w*|chadh\w*)\b")      # it is lifted


def star_ka(k: Kahani, film: dict) -> dict | None:
    """The slip's scale as the film's second picture: where on it a thing stands at each of its stops, and when it is looked at. {"naam", "upar", "neeche", "rows": [[id, name, height 0 to 1]], "kab": [[from, till, [ids looked at], line, which way the energy goes, [ids named on it before]]],
    "jode": [{"naam", "ids"}]: steps that have one name together, "sire": [[from, till, which end's words, from when the way to that end is lit]]: when the voice says what an end of the scale stands for}."""
    star = k.p.get("star")
    if not star:
        return None
    by = {h["naam"]: h["id"] for h in k.model["hisse"]}
    levels = {(n if n.rstrip("*") in k.p["jagah"] else by.get(n, n)): float(v) for n, v in star["kahan"].items()}
    # a centre that light lifts, of which no line tells and on which no light falls in this film, is not put on its scale: nobody has said where it stands (bi6-d: P680 stood over P700, and it is the other way round)
    told = {x for a in k.asks for x in [*(a.get("dekho") or []), *(a.get("se") or []), *(a.get("tak") or []), *(a.get("hisse") or []), a.get("hissa")] if x} | {"@" + x.rstrip("*") for a in k.asks for x in a.get("kis") or []}
    holds = {n: {h["id"] for h in k.model["hisse"] if any(_todo(q)[1] == n for q in h["leta"])} for n in {i.rstrip("*") for i in levels if i.endswith("*")}}
    lit = {f for a in k.asks if a["kya"] in ("roshni", "urja", "josh") for f in [*(a.get("hisse") or []), a.get("hissa")] if f}
    gone = {n for n, who in holds.items() if "@" + n not in told and not who & lit}
    if len([i for i in levels if i.rstrip("*") not in gone]) > 1:
        levels = {i: v for i, v in levels.items() if i.rstrip("*") not in gone}
    low, high = min(levels.values()), max(levels.values())
    name = lambda i: (str(k.p["jagah"][i.rstrip("*")].get("naam")) + ("*" if i.endswith("*") else "")) if i.rstrip("*") in k.p["jagah"] else next((h["naam"] for h in k.model["hisse"] if h["id"] == i), i)
    kab, pata = [], list(k.pata)
    # the row of steps that is one thing to the learner (a chain of carriers): the parts on the scale, and the seats that one of them fills and another empties
    jode = []
    for g, ids in k.samooh.items():
        rows = [next(h for h in k.model["hisse"] if h["id"] == f) for f in ids]
        beech = {_todo(q)[1] for h in rows for q in h["deta"]} & {_todo(q)[1] for h in rows for q in h["leta"]}
        steps = [i for i in levels if i in ids or i in beech]
        if len(steps) > 1:
            jode.append({"naam": str(k.p["samooh"][g[1:]].get("naam") or ""), "ids": steps})
    for i, ask in enumerate(k.asks):
        if ask["kya"] == "star":
            a, b = k.when[ask["n"]]
            line = _aam(k.lines[ask["n"]]["bol"])
            bhav = "utar" if UTAAR.search(line) else "chadh" if CHADHAO.search(line) else ""
            since = max(a, min(ask["kab"] - 0.4, b - 3.4))           # what is looked at for a moment only is not seen
            way = utra(k, i, levels) if bhav == "utar" else []       # "going from one to the next it has given a part of its energy": the scale is looked at from the word on that tells of the going, and what came down is seen to
            if way:
                since = max(a, min([since, *(q["kab"] - 0.4 for j, q in enumerate(k.asks) if j < i and q["n"] == ask["n"] and q["kya"] == "safar" and k.mila.get(j, {}).get("pehle_se"))]))
            if kab and kab[-1][3] >= ask["n"] - 1 and kab[-1][1] < since:      # it stays open from one line that looks at it to the next: a graph that shuts and opens again takes the eye
                kab[-1][1] = round(since, 2)
            kis = [x for x in ask.get("kis") or [] if x in levels]
            if kab and kab[-1][3] == ask["n"] and kis:               # "PS II's is here, and PS I's is higher still": in one line the second is held against the first, and the first keeps its name
                kis = [*[x for x in kab[-1][2] if x not in kis], *kis][-2:]
            pata += [x for x in kis if x not in pata]
            kab.append([round(since, 2), round(b + 0.4, 2), kis, ask["n"], bhav, [x for x in pata if x not in kis], *([[way, str(ask.get("shabd") or ""), round(ask["kab"], 2)]] if way else [])])      # the sixth: what has been named on it before keeps a small name; the seventh: what came down, from which height to which, and the voice's words for it
            n = ask["n"] + 1                                         # and the next line says that it needs energy again, or loses more: the scale stays, and shows that
            if bhav and n < len(k.lines) and not any(q["n"] == n and q["kya"] == "star" for q in k.asks):
                line = _aam(k.lines[n]["bol"])
                then = "utar" if UTAAR.search(line) else "chadh" if CHADHAO.search(line) else ""
                if then and then != bhav and ENERGY.search(line):
                    at = max([k.when[n][0], *(q["kab"] for q in k.asks if q["n"] == n and q["kya"] in ("roshni", "urja"))]) + 0.2      # it is lifted when the light falls, and not before
                    kab[-1][1] = round(at, 2)
                    kab.append([round(at, 2), round(max(k.when[n][1] + 0.4, at + 2.4), 2), [], n, then, list(pata)])
    k.pata = pata
    return {"naam": str(star.get("naam") or ""), "of": star.get("of"), "upar": star.get("upar"), "neeche": star.get("neeche"), "upar_bhi": star.get("upar_bhi"), "neeche_bhi": star.get("neeche_bhi"),
            "rows": [[i, name(i), round((v - low) / ((high - low) or 1), 3)] for i, v in levels.items()], "kab": kab, "jode": jode, "sire": sire(k, star, kab), "aage": aage_star(k, star, levels, kab)}


def utra(k: Kahani, i: int, levels: dict) -> list:
    """The heights of the scale that the thing told of has come down by, from where it was lifted last to where it stands just now, each a place of the slip: never farther than it has gone (the rehearsal's ring went on to a
    seat that the electron had not come to). [] when it has come down by no step that is on the scale."""
    ask, of = k.asks[i], (k.p.get("star") or {}).get("of")
    back = next((k.mila[j]["nag"][0] for j in range(i - 1, -1, -1) if k.asks[j]["n"] == ask["n"] and k.asks[j]["kya"] == "safar" and k.mila.get(j, {}).get("nag")), k.hua[-1] if k.hua else None)
    h = ab(k.chalao(k.shuru + k.when[ask["n"]][1]))
    if back is None or h.kya.get(back) != of:
        return []
    way = []
    for x in h.raah.get(back, ()):
        x = x.lstrip("@")
        if x + "*" in levels:
            way = []
        elif x in levels and (not way or levels[x] < levels[way[-1]]):
            way.append(x)
    return way if len(way) > 1 else []


def aage_star(k: Kahani, star: dict, levels: dict, kab: list) -> list:
    """"From here it is easily handed on" (11.6 part c, line 12): in the world an arrow points to who comes next; on the scale the way on leads down from its bar, which is why it is easy. [[id of the height, from, till]]."""
    out = []
    for ask in k.asks:
        if ask["kya"] != "teer":
            continue
        thing, _, place = ask["kahan"].partition("@")
        a, b = ask["kab"] - 0.2, k.when[ask["n"]][1]
        if thing == star.get("of") and place in levels and any(x - 0.5 <= a <= y for x, y, *_ in kab):
            out.append([place, round(a, 2), round(b, 2)])
    return out


def sire(k: Kahani, star: dict, kab: list) -> list:
    """When the voice says what one end of the scale means, that end's own words are lit, with the way to it: "higher on this scale is a more negative redox potential" was said for 9 s over a scale on which nothing stirred
    (the rehearsal of 11.6 V2, 30 December 2026). An end is spoken of when all its words stand near each other in the line, in whatever order; on a line over which the scale stands open, its telling words are enough ("upar hona, yaani zyada
    negative"), and so is the same end said from the other side ("Chemistry mein ulta: zyada positive" is the end that this scale calls less negative): both were said over a scale that stood still (V3, 31 December 2026)."""
    out, naam = [], set(_shabd(star.get("naam")))
    ulta = {"negative": "positive", "positive": "negative", "zyada": "kam", "kam": "zyada"}
    for n, line in enumerate(k.lines):
        a, b = k.when[n]
        words, khula = _aam(line["bol"]).split(), any(x < b and y > a + 0.5 for x, y, *_ in kab)
        for end in ("upar", "upar_bhi", "neeche", "neeche_bhi"):
            want = set(_shabd(star.get(end)))
            if len(want) < 2:
                continue
            khaas = want - naam
            ways = [want, *([khaas, *([{ulta.get(w, w) for w in khaas}] if khaas & {"negative", "positive"} and khaas & {"zyada", "kam"} else [])] if khula and len(khaas) > 1 else [])]
            at, w = next(((i, w) for w in ways for i in range(len(words)) if words[i] in w and w <= set(words[i:i + len(w) + 1])), (None, None))
            if at is None:
                continue
            kab_ = lambda i: a + (b - a) * i / max(1, len(words))
            t = max(a, kab_(at) - 0.3)
            if any(x - 0.5 <= t <= y for x, y, *_ in kab):
                way = next((kab_(i) for i in range(at) if words[i] == end.split("_")[0]), t)      # "... on this scale higher, and higher means ...": from the first "higher" on the eye is led up
                kaha = " ".join(ulta.get(x, x) for x in _aam(star.get(end)).split() if x in khaas) if len(ways) > 2 and w is ways[2] else ""      # its other name is written beside it: "kam negative = zyada positive"
                out.append([round(t, 2), round(max(b + 0.3, t + 2.4), 2), end, round(min(way, t), 2), *([kaha] if kaha else [])])
    return out


def sajao(p: dict, model: dict) -> dict:
    """What the drawing of such a world needs whatever is played on it (a film or a game): how each part does its turn, its light and its colour, the bodies of those that go."""
    from . import dhaara_parchi, pind
    how, light = dhang(p, model), ujala(p)
    inner = {n: name for name, places in dhaara_parchi.bheetar(p).items() for n in places}
    body = {str(row.get("kahan")): h["id"] for h, row in zip(model["hisse"], p["hisse"]) if row.get("kahan")}
    out = {"dhang": how, "pal": {}, "roshni_cheez": sorted(light), "haalat": {}, "ujala": {}, "chalte": {}}
    for h, row in zip(model["hisse"], p["hisse"]):
        f = h["id"]
        if how[f] == "ujala":
            seat = next(q for q in h["leta"] if _todo(q)[0] not in light)
            lamp = next((_todo(q)[1] for q in h["leta"] if _todo(q)[0] in light), None)
            nm = (p["jagah"].get(lamp) or {}).get("nm") if lamp else row.get("nm")
            out["ujala"][f] = {"seat": seat, "rang": rang_nm(nm) if nm else [255, 214, 90], "nm": nm, "lamp": bool(lamp), "naam": (p["jagah"].get(lamp) or {}).get("naam") if lamp else None, "kab": []}
        elif how[f] == "chalta":
            c = row["chalta"] if isinstance(row["chalta"], dict) else {"jagah": row["chalta"]}
            roop = c.get("roop") if c.get("roop") in pind.ROOP else "protein"
            out["chalte"][f] = {"chitra": pind.chitra(roop, str(c.get("rang") or "blue"), h["naam"]), "r": float(c.get("r") or (2.9 if roop == "protein" else 2.5)), "jagah": c.get("jagah")}
            ends = [next((q for q in h["leta"] if _todo(q)[0] not in light), None), next(iter(h["deta"]), None)]
            out["chalte"][f]["bheetar"] = [body.get(inner.get(_todo(q)[1])) if q else None for q in ends]      # the seat it takes from, and the one it gives to, lie inside this part (ghatna_khel.ghaat)
    return out


def dikhao(k: Kahani, film: dict) -> dict:
    """All that the told world's own drawing needs, as data for the page."""
    out = sajao(k.p, k.model)
    out.update({"koshish": k.koshish, "pal": k.pal, "haalat": haalat(k, film["runs"]["r0"]), "samooh": {i: {"naam": str(k.p["samooh"][i[1:]].get("naam") or ""), "hisse": ids} for i, ids in k.samooh.items()}})
    out["kaha"] = kaha(k)
    out["teer"] = [[a["kahan"], a["hissa"], round(k.shuru + a["kab"] - 0.2, 2), round(k.shuru + k.when[a["n"]][1], 2)] for a in k.asks if a["kya"] == "teer"]
    out["khaali"] = [[a["key"], round(max(k.mila[i]["world"], k.shuru + a["kab"]) - 0.2, 2), round(k.shuru + k.when[a["n"]][1], 2)] for i, a in enumerate(k.asks) if a["kya"] == "haal" and a.get("haal") == "khaali" and a.get("key") and i in k.mila]      # the empty place that the voice speaks of just now is what the eye should be at
    out["yaad"] = yaad(k, film)
    out["socha"] = [[*a["socha"], round(k.shuru + max(a["kab"], k.when[a["n"]][0] + 0.3), 2), round(k.shuru + k.when[a["n"]][1], 2)] for a in k.asks if a.get("socha")]
    out["ghata"] = ghata(k)
    for f, row in out["ujala"].items():                              # its light falls from the word on that tells of it, whenever it is told of again, and while all are at work
        # (it falls round every turn it does as well; when that is done it does not lie over all that is told next)
        told = [(round(k.shuru + a["kab"] - 0.3, 2), round(k.shuru + k.when[a["n"]][1], 2)) for a in k.asks if a["kya"] in ("roshni", "urja") and f in a["hisse"]]
        told += [(round(k.shuru + k.when[a["n"]][0], 2), round(k.shuru + k.when[a["n"]][1], 2)) for a in k.asks if a.get("hissa") == f and a["kya"] in ("josh", "safar") and ROSHNI.search(_aam(k.lines[a["n"]]["bol"]))]      # "as light falls, its electron leaps up"
        spans = []
        for a, b in sorted((a, round(max(b + 1.5, a + 2.0), 2)) for a, b in told):      # told of in this line and in the next, it does not go out and come again in between
            if spans and a - spans[-1][1] < JODO:
                spans[-1][1] = max(spans[-1][1], b)
            else:
                spans.append([a, b])
        row["kab"] = spans + [[g["a"], round(g["b"] + 0.6, 2)] for g in k.ghatna if g["kya"] == "sab"]
    return out


def yaad(k: Kahani, film: dict) -> list:
    """"The light on PS I does just this: it gives the electron energy again": told of once more when it is long done. On the scale a hollow ring rises; in the world light fell on a seat that had lost its electron (job bi6-g). There too a
    hollow ring now goes, from the seat that the light lifted it from to where that electron sits: [[the seat's key, the key of the place where it is now, from, till]], by the same clock as the scale's ring."""
    out, run, star = [], film["runs"]["r0"], film.get("star") or {}
    lifted = [str(r[0]).rstrip("*") for r in star.get("rows") or [] if str(r[0]).endswith("*")]
    seats = haalat(k, run) if lifted else {}
    from .ghatna_film import padaav
    for row in star.get("kab") or []:
        if row[4] != "chadh" or not lifted or lifted[-1] not in seats:
            continue
        n, t = lifted[-1], k.shuru + row[0]
        if next((r[1] for r in reversed(seats[n]["rows"]) if r[0] <= t + 0.2), "") != "kam":      # it is there, and the light lifts it now: that is seen itself
            continue
        gone = [(max(r[2] for r in stops if r[0] == "@" + n), stops) for nag, stops in padaav(run).items() if any(r[0] == "@" + n and r[2] <= t for r in stops)]
        if not gone:
            continue
        now = next((r[0] for r in reversed(max(gone, key=lambda q: q[0])[1]) if r[1] <= t), "")
        thing = _todo(seats[n]["key"])[0]
        if now.startswith("@") and now != "@" + n and thing in (k.p["jagah"][now[1:]].get("seat") or {}):
            out.append([seats[n]["key"], f"{thing}@{now[1:]}", round(t, 2), round(k.shuru + row[1], 2)])
    # the whole round ("this way is a circle: where it begins, there it comes back"): the ring goes through every place and part of it in their order and comes home
    way = gol(k.model)
    for i, ask in enumerate(k.asks):
        if ask["kya"] == "dekho" and ask.get("raah"):
            a, b = k.shuru + (k.when[ask["n"]][0] + 0.3 if ask.get("poori") else ask["kab"] - 0.2), k.shuru + min([k.when[ask["n"]][1], *(q["kab"] - 0.2 for q in k.asks[i + 1:] if q["n"] == ask["n"] and not q.get("chale"))])
            if ask.get("phir"):                                         # where its word comes too near the line's end for the ring to go all the way, it starts sooner
                a = max(k.shuru + k.when[ask["n"]][0] + 1.0, min(a, b - max(2.5, 0.8 * len(ask["raah"]))))
            if b - a >= 0.22 * len(ask["raah"]):
                out.append([ask["raah"][0], ask["raah"][-1], round(a, 2), round(b, 2), ask["raah"]])
            continue
        if not way or ask["kya"] != "dekho" or not ask.get("chale") or any(r[2] < k.shuru + ask["kab"] < r[3] for r in out if r[-1] != way):
            continue
        apna = {x for x in way if "@" not in x} | {y for x in way if "@" in x for y in ("@" + _todo(x)[1], "=" + _todo(x)[0])}      # what is looked at next on the round itself takes no eye away from it
        b = k.shuru + min([k.when[ask["n"]][1], *(q["kab"] - 0.2 for q in k.asks[i + 1:] if q["n"] == ask["n"] and not q.get("chale") and not (q["kya"] == "dekho" and set(q["dekho"]) <= apna))])
        a = max(k.shuru + k.when[ask["n"]][0] + 0.2, min(k.shuru + ask["kab"] - 0.2, b - 0.45 * len(way)))      # its word may be the line's last: then it sets out so much earlier that it comes home while the line is said
        if out and len(out[-1]) == 5 and out[-1][4] == way and a - out[-1][3] < 0.6:      # told of twice in a line: it goes on
            out[-1][3] = round(max(b, out[-1][3]), 2)
        elif b - a >= 0.4 * len(way):
            out.append([way[0], way[-1], round(a, 2), round(b, 2), way])
    # and so whatever else a line tells of once more: "P700 gave its electron away" was said over a picture on which nothing stirred for six seconds (line 19 of the same film). It went over long ago; the ring goes the way it went
    for i, ask in enumerate(k.asks):
        got = k.mila.get(i) or {}
        se, tak = [x for x in ask.get("se") or [] if x[0] == "@"], [x for x in ask.get("tak") or [] if x[0] == "@"]
        if ask["kya"] == "safar" and got.get("pehle_se") and not got.get("chalte") and ask.get("se") and ask.get("tak") and not (se and tak):      # from a part, or to one: "the electron goes on from b6f to PC"
            a = k.shuru + max(got.get("film", ask["kab"]), ask["kab"]) - 0.2
            b = k.shuru + min([k.when[ask["n"]][1], *(q["kab"] - 0.2 for q in k.asks[i + 1:] if q["n"] == ask["n"])])
            way = _gaya(k, padaav(run), ask, got.get("nag") or (), a)
            if len(way) > 1 and b - a > 1.6 and not any(x < b and a < y for _, _, x, y, *_ in out):
                out.append([way[0], way[-1], round(a, 2), round(b, 2), way])
            continue
        if ask["kya"] == "safar" and got.get("pehle_se") and not ask.get("se") and tak and got.get("nag") and not any(g["n"] == ask["n"] for g in k.ghatna):      # "yahi sugar bahar nikalta hai", two lines after it has gone out: the ring goes its last way after it (NIYAM TG-137)
            row = [r[0] for r in padaav(run).get(got["nag"][0]) or [] if r[1] <= k.shuru + ask["kab"]]
            way = next((row[j - 2:j + 1] for j in range(len(row) - 1, 1, -1) if row[j] == tak[0] and row[j - 1][0] == "f" and row[j - 2][0] == "@"), [])
            b = k.shuru + min([k.when[ask["n"]][1], *(q["kab"] - 0.2 for q in k.asks[i + 1:] if q["n"] == ask["n"])])
            a = max(k.shuru + k.when[ask["n"]][0] + 0.5, min(k.shuru + ask["kab"] - 0.2, b - 2.5))
            if way and b - a > 1.6 and not any(x < b and a < y for _, _, x, y, *_ in out):
                way = [x if x[0] == "f" else f"{ask['cheez']}{x}" for x in way]
                out.append([way[0], way[-1], round(a, 2), round(b, 2), way])
            continue
        if ask["kya"] != "safar" or not got.get("pehle_se") or not se or not tak or got.get("chalte"):
            continue
        thing, a = ask["cheez"], k.shuru + max(got.get("film", ask["kab"]), ask["kab"]) - 0.2
        b = k.shuru + min([k.when[ask["n"]][1], *(q["kab"] - 0.2 for q in k.asks[i + 1:] if q["n"] == ask["n"])])
        homes = [next((p[1:] for p in side if thing in (k.p["jagah"].get(p[1:]) or {}).get("seat", {})), None) for side in (se, tak)]
        went = any(r[0] == se[0] and r[2] <= a for stops in padaav(run).values() for r in stops) and any(r[0] == tak[0] and r[1] <= a for stops in padaav(run).values() for r in stops)
        if None not in homes and homes[0] != homes[1] and went and b - a > 1.6 and not any(x < b and a < y for _, _, x, y, *_ in out):
            out.append([f"{thing}@{homes[0]}", f"{thing}@{homes[1]}", round(a, 2), round(b, 2)])
    return sorted(out, key=lambda r: r[2])


def raah_tak(model: dict, thing: str, se: list, tak: list) -> list:
    """The shortest way on which a thing taken from ``se`` becomes what is given at ``tak``, as stops: ["CO₂@hawa", "f1", "3-PGA@pga", "f2", "G3P@triose", "f4", "G3P@bahar"]; [] when there is none."""
    line = [([k, h["id"]], h) for h in model["hisse"] for k in h["leta"] if _todo(k)[0] == thing and "@" + _todo(k)[1] in se]
    seen = {h["id"] for _, h in line}
    while line:
        way, h = line.pop(0)
        for k in h["deta"]:
            if "@" + _todo(k)[1] in tak:
                return [*way, k]
        if h["id"] in tak:
            return way
        for k in h["deta"]:
            for q in model["hisse"]:
                if k in q["leta"] and q["id"] not in seen:
                    seen.add(q["id"])
                    line.append(([*way, k, q["id"]], q))
    return []


def raah_ka(model: dict, ask: dict) -> list:
    """The way that a thing went in one ask, and on to what the part that took it makes of it: ["CO₂@hawa", "f1", "3-PGA@pga"]."""
    way = raah_tak(model, ask["cheez"], sorted(ask["se"]), sorted(ask["tak"]))
    if way and "@" not in way[-1]:
        leta = {k for h in model["hisse"] for k in h["leta"]}
        way = [*way, *[k for h in model["hisse"] if h["id"] == way[-1] for k in h["deta"] if k in leta][:1]]
    return way if len(way) > 2 else []


def kahan_se(model: dict, naam, words: str, asks: list) -> list:
    """The way of a thing named in these words, from where this world has it, through all that is made of it, to the place that was spoken of last: ["CO₂@hawa", "f1", "3-PGA@pga", "f2", "G3P@triose", "f4", "G3P@bahar"]; [] when it does not come there."""
    w = str(words).split()
    thing = next((i[1:] for n in range(len(w)) for i in sorted(naam.kaun(" ".join(w[n:]))) if i[0] == "="), None)
    se = sorted({"@" + _todo(k)[1] for h in model["hisse"] for k in h["leta"] if _todo(k)[0] == thing})
    tak = next(([i] for q in reversed(asks[-8:]) for i in [*(q.get("tak") or []), *(q.get("dekho") or [])] if i[0] == "@"), [])
    way = raah_tak(model, thing, se, tak) if thing and se and tak else []
    return way if len(way) > 3 else []


def aage_ka(model: dict, ids: list) -> list:
    """The way of what lies at one of these places, from the part that makes it, through it, to where nothing takes it any farther: ["f1", "3-PGA@pga", "f2", "G3P@triose", "f4", "G3P@bahar"]; in a round without an end, once round. [] when it is on no way."""
    leta = {k for h in model["hisse"] for k in h["leta"]}
    ant = sorted({"@" + _todo(k)[1] for h in model["hisse"] for k in h["deta"]} - {"@" + _todo(k)[1] for k in leta})
    for place in (i for i in ids if i[0] == "@"):
        key = next((k for h in model["hisse"] for k in h["deta"] if "@" + _todo(k)[1] == place and k in leta), None)
        way = raah_tak(model, _todo(key)[0], [place], ant) if key and ant else []
        if key and not way and key in (ring := gol(model)[:-1]):
            way = [*ring[ring.index(key):], *ring[:ring.index(key)], key]
        if len(way) > 2:
            return [next(h["id"] for h in model["hisse"] if key in h["deta"]), *way] if way[0] != way[-1] else way
    return []


def gol(model: dict) -> list:
    """The round of a cycle, as the stops of its way from a store through every part and place and back to that store: ["RuBP@rubp", "f1", "3-PGA@pga", "f2", ..., "RuBP@rubp"]; [] in a world that does not come back to where it began. Of several the one
    that passes the most parts; it begins where the first of its parts takes from."""
    out: list = []
    give = {h["id"]: [(k, q["id"]) for k in h["deta"] for q in model["hisse"] if k in q["leta"]] for h in model["hisse"]}

    def chalo(way, seen):
        nonlocal out
        for key, f in give[way[-1]]:
            if f == way[0] and len(way) > 1 and len(way) + 2 > len(out):
                out = [key, *way, key]
            elif f not in seen and f > way[0]:                       # each round once: from its first part
                chalo([*way, key, f], {*seen, f})
    for h in model["hisse"]:
        chalo([h["id"]], {h["id"]})
    return out if len(out) >= 5 else []


def _gaya(k: Kahani, stops: dict, ask: dict, nags, a: float) -> list:
    """The way that a thing has gone already between what a line names, as keys of its seats, and at the end the carrier that holds it now: ["e⁻@b6f", "e⁻@b6fpaas", "f5"]; [] when none has gone it."""
    thing, chalta = ask["cheez"], {h["id"] for h in k.model["hisse"] if k.dhang.get(h["id"]) == "chalta"}
    leta = {h["id"]: {_todo(x)[1] for x in h["leta"]} for h in k.model["hisse"]}
    for nag in [*nags, *(n for n in stops if n not in nags)]:
        row = [r for r in stops.get(nag) or [] if r[1] <= a]
        i = next((i for i, r in enumerate(row) if r[0] in ask["se"]), None)
        j = next((j for j in range(len(row) - 1, -1, -1) if row[j][0] in ask["tak"]), None)
        if i is None or j is None or j <= i:
            continue
        i -= 1 if i and row[i][0][0] == "f" and row[i][0] not in chalta and row[i - 1][0][1:] in leta[row[i][0]] else 0      # a part that stands takes it up at its own seat
        j += 1 if row[j][0] in chalta and j + 1 < len(row) else 0             # it has been carried on since: as far as the carrier brought it
        way = [r[0] for r in row[i:j + 1] if r[0][0] == "@"] + ([row[j][0]] if row[j][0] in chalta else [])
        if all(x[0] == "f" or thing in (k.p["jagah"][x[1:]].get("seat") or {}) for x in way):
            return [x if x[0] == "f" else f"{thing}{x}" for x in way]
    return []


def ghata(k: Kahani) -> list:
    """"The acceptor has one electron more now, and P700 one less": the writer's own "+1 e⁻" and "−1 e⁻", each beside the very seat it is said of, from its word on: [[the seat's key, the words, from, till]]. (The seat wears its small sign as well; for five
    seconds of that line nothing in the picture said which of the two the voice was at: job bi6-h.)"""
    out = []
    for a in k.asks:
        m = LIKHA.search(str(a.get("dikhe") or ""))
        said = m.group(1).strip(" .,") if m else ""
        at = next((i[1:] for i in a.get("dekho") or [] if i[0] == "@" and (k.p["jagah"].get(i[1:]) or {}).get("seat")), None)
        if at and re.match(r"[+−-]", said) and CHARGE_LIKHA.search(said):
            out.append([f"{next(iter(k.p['jagah'][at]['seat']))}@{at}", said.replace("-", "−", 1) if said[0] == "-" else said, round(k.shuru + a["kab"] - 0.15, 2), round(k.shuru + k.when[a["n"]][1], 2)])
    return out


def kaha(k: Kahani) -> dict:
    """{a thing: the film's second from which the voice has spoken of it}: what no line has named yet stands back in the picture ("molecules hi molecules dikh rahe hai bas", Navin, 30 December 2026)."""
    out = {}
    for a in k.asks:
        for t in {a.get("cheez"), *(i[1:] for i in a.get("dekho") or [] if i[0] == "=")} - {None}:
            out.setdefault(t, max(0.0, round(a["kab"] - 0.4, 2)))
    return out


def teen_pal(film: dict) -> dict:
    """The told film looked at with the sound off, from its diary and its clock alone: {"kriya": [{"line", "shabd", "kya", "pehle", "hote", "baad", "saath": how many other things go somewhere meanwhile, "kami": [...]}],
    "jawab_pehle": [...], "faaltu": [turns no line tells of], "kami": [all that is wrong, in words]}. Three moments make a happening: how it stood, how it changes, what came of it."""
    k = film["kahani"]
    run, s, end = film["runs"]["r0"], k.shuru, k.when[-1][1]
    told = {i: m for i, m in k.mila.items() if k.asks[i]["kya"] in KARTE and not m.get("pehle_se")}
    moves = [(g["a"] - s, g["b"] - s, g) for g in k.ghatna[k.pehle_ke:] if g["b"] > s and not g.get("pehle")]
    out = {"kriya": [], "jawab_pehle": [], "faaltu": [], "kami": []}
    for i, m in sorted(told.items()):
        ask = k.asks[i]
        if m.get("saath") is not None or ask.get("kai", 1) > 1 or m.get("chalte"):
            continue
        mine = [g for g in moves if g[2]["ask"] == i]
        if not mine:
            continue
        a, b = min(g[0] for g in mine), max(g[1] for g in mine)
        others = [g for g in moves if g[2]["ask"] != i]
        if "phera" in ask:                                           # the parts of one round have no rest between them: it is one happening, seen before it sets out and when it is home
            if ask["phera"]:
                continue
            ek = [g for g in moves if k.asks[g[2]["ask"]]["n"] == ask["n"] and "phera" in k.asks[g[2]["ask"]]] if all(g[2]["ask"] is not None for g in moves) else mine
            a, b, others = min(g[0] for g in ek), max(g[1] for g in ek), [g for g in others if g not in ek]
            end = max(end, b + BAAD + 0.01)                            # (its last word is its line's last: it stands in the silence after it)
        before = a - max([g[1] for g in others if g[1] <= a + 1e-6] or [0.0])
        after = min([g[0] for g in others if g[0] >= b - 1e-6] or [end]) - b
        busy = sum(1 for g in others if g[0] < b - 1e-6 and g[1] > a + 1e-6)
        row = {"line": k.lines[ask["n"]]["n"], "shabd": ask["shabd"], "kya": ask["kya"], "a": round(a, 2), "b": round(b, 2), "pehle": round(before, 2), "hote": round(b - a, 2), "baad": round(after, 2), "saath": busy, "kami": []}
        if before < PEHLE:
            row["kami"].append(f"how it stood before is seen for {before:.1f} s only")
        if b - a < HOTE:
            row["kami"].append(f"it happens in {b - a:.1f} s")
        if after < BAAD:
            row["kami"].append(f"what came of it stands for {after:.1f} s only")
        if busy:
            row["kami"].append(f"{busy} other things happen meanwhile")
        out["kriya"].append(row)
    for g in k.ghatna[k.pehle_ke:]:
        if g["n"] is None and not g.get("pehle"):
            out["faaltu"].append([g["f"], g["kya"], round(g["a"] - s, 2)])
    out["jawab_pehle"] = jawab_pehle(film)
    out["kami"] = [f"line {r['line']}, {r['shabd']!r}: {x}" for r in out["kriya"] for x in r["kami"]] + out["jawab_pehle"] + [f"{f} works at {t} s, and no line tells of it" for f, _, t in out["faaltu"]]
    return out


def jawab_pehle(film: dict) -> list:
    """Is the answer to a question of the voice seen before it is asked? A question ("who fills it?") is a line that asks and does not tell; its answer is the first thing that the lines after it make happen. In the film
    (and in the shots before it in the same world) nothing may have done that very thing before, but where a line told of it: then the question asks what has been taught. Works for any film of a chain, told or not."""
    from .ghatna_film import padaav
    asks, lines, out = film["asks"], film["lines"], []
    ends = {i: x["b"] for i, x in enumerate(lines)}
    clock = film["gaanth"]
    def world(f):
        for (a, x, r), (b, y, _) in zip(clock, clock[1:]):
            if a - 0.01 <= f <= b + 0.01 and b > a:
                return x + (y - x) * (f - a) / (b - a), r
        return clock[-1][1], clock[-1][2]
    for n, line in enumerate(lines):
        said = _aam(line["bol"])
        if not re.search(r"\b(?:socho|sochiye|batao|bataiye)\b", said) or not re.search(r"\b(?:kaun|kya|kyun|kahan|kaise|kis\w*)\b", said):
            continue
        jawab = next((a for i, a in enumerate(asks) if n < a["n"] <= n + 6 and a["kya"] == "safar" and a.get("tak") and not (film["mila"].get(i) or {}).get("pehle_se")), None)
        if jawab is None:
            continue
        t, r = world(ends[n])
        begin = min([x for _, x, q in clock if q == r] or [0.0])
        if film.get("kahani") and film["kahani"].pehle_ke:           # the shots before this one count too
            begin = 0.0
        a, b = film["kahani"]._b(jawab) if film.get("kahani") else (set(jawab.get("se") or []), set(jawab["tak"]))
        run = film["runs"][r]
        seen = [came for n_, rows in padaav(run).items() if run.nag[n_] == jawab["cheez"] for j, (where, came, _) in enumerate(rows) if j and where in b and begin < came < t - 0.05 and (not a or any(x[0] in a for x in rows[:j]))]
        told = [m["world"] for i, m in film["mila"].items() if asks[i]["kya"] == "safar" and asks[i]["n"] < n and not m.get("pehle_se") and set(asks[i].get("tak") or []) & (b | set(jawab["tak"]))]
        seen = [t for t in seen if not any(abs(t - x) < 0.8 for x in told)]
        if seen:
            out.append(f"line {line['n']} asks, and what answers it has been seen {len(seen)} times before")
    return out
