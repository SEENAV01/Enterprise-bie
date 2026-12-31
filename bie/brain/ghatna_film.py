"""A film of a chain, made by code from the diary its game is played on: the world waits for the word (29 December 2026).

Why. A chain slip gives a game (``ghatna_khel``): every electron, every sack is one thing, and what happens is a diary that has been proved. The film of the same
heading still asked an AI, line by line, what moves where in how many seconds, and code could only ask whether the screen had changed. TG-10 says that film, game and
notes are made from one form of the meaning. Here the film is made from that diary. The form of the meaning (``soch``) says what is to be seen on which word; code

1. finds which things of the world a line's words are (``Naam``): by the slip's own names, and by its witnesses: the slip says "PS I, line 5", so what line 5 calls
   "doosra acceptor" is the place to which PS I gives. A name that is nothing of this world is said to be so, and the line waits for another world;
2. turns what is to be seen into an ask of the diary (``maang``): a thing goes from here to there, a place is empty, a part is shut, a part stands;
3. looks for the moments of the diary at which each ask is true, and lays the two clocks, the film's and the world's, on each other so that each comes true on its
   word: in order, never back in time, at a pace an eye can follow, the same electron where the line says "wahi" (``ghadi``, a beam search). The times of the parts
   are chosen by code in any case, so a part may be slower where that lets the lines be seen; who stops does not hang on them (``ghatna.pakka``);
4. says where to look at each moment (``nazar``).

What cannot be met is not hidden: ``baaki`` has each such line with its reason. ``jaanch`` reads the finished film back, line by line, from the diary at the film's
own moments. No AI is asked, no picture is made: the picture is the game's. Nothing here knows a subject.

Not an invention: laying events on words is what an animator does by hand with a dope sheet. What is new for BIE is that a proved run is bent to the voice, and the
film's movements, its game's and its reasons are one thing."""
from __future__ import annotations

import json
import math
import re
from pathlib import Path

from . import aksar, anu_ginti, ghatna_gina, ginti_film, khep
from . import ghatna_khel as gk
from .bole_ginti import WORDS
from .saancha import ghatna
from .sawaal import _plain

KHEL = Path(__file__).resolve().parent / "khel"
SCHEMA = "bie.ghatna-film/1"
CHAAL = 0.45                                    # seconds of the world in one second of the film, when nothing asks for more: a trip of 2.4 s takes about five
TEZ = 2.2                                       # and the most at which an eye still follows one thing
DER = 0.9                                       # a thing has come this long after its word is begun
KAAM = {"aana-jaana", "le jaana", "bharna-khaali", "pakadna-chhodna", "judna"}      # the kriya in which a thing goes somewhere
CHHOTE = {"ki", "ka", "ke", "ko", "se", "par", "mein", "tak", "ek", "woh", "yeh", "wala", "wali", "wale", "aur", "apna", "apni", "apne", "hi", "bhi"}
PAAS = {"beech", "sira", "sire", "kinara", "kinare", "upar", "neeche", "paas", "jagah", "taraf", "or", "andar", "bahar", "ghera", "ghere", "sab", "pura", "poora", "poori"}     # where at a thing, not which
ROSHNI = ("Roshni", "Light", "Kiran", "Dhoop")     # what a part works by and nobody counts (``bina``) is seen at that part: its ray is there when it works
KHAALI, BHARA = re.compile(r"\bkh?aali\b"), re.compile(r"\bbhar[ia]\b|\bbhare\b")
BAND = re.compile(r"\bband\b|\bruk\w*|\brok\w*")
CHAMKA = re.compile(r"([^,;:]+?)\s+chamk\w+\b", re.I)            # what the form says is lit
RUKA = re.compile(r"\bruk (?:jaa?\w*|ga\w*)")
TEER_RUKA = re.compile(r"(?<!\bbina )(?<!\bnahi )\bruk(?:a|e|i|kar)\b(?! bina)")      # the arrow of a round "ruka", "dheema hokar ruke"
BINA = re.compile(r"\bbina\b|\bna (?:ho|mil\w*|aa\w*|rahe)\b|\bnahi mil\w*")      # what would be if a thing were not there
WAHI = re.compile(r"\b(?:wahi|usi|yahi|isi)\s+(\S+)")
YEH = re.compile(r"\b(?:yeh|is|use|uska|uski|inhe)\b")
KAI = re.compile(r"\bbaar[- ]baar\b|\blagataar\b")
SAB = {"chakkar", "cycle"}                      # the whole round ("Chakkar ka teer"): not a thing of the world, but all of it
KHARCH = re.compile(r"\bkharch\w*|\bnahi (?:reh|bach)\w*|\bistemal\b|\blag (?:jaa?\w*|ga\w*)|\bkhap\w*|\bkam ho\w*")      # it is used up: somebody has taken it
BAHAR = {"bahar", "baahar", "ka", "ki", "ke", "teer", "or", "taraf", "raasta", "raaste", "wala", "wale", "nikalta", "jaata", "door"}      # out of it, and no place by name
NA = re.compile(r"\b(?:na|nahi)\s+(?:ban|ho)\w*")      # "RuBP dobara na bane": who makes it is shut


def shabd(name: str) -> list:
    """The words of a name that say which thing it is ("kadi ka beech" is the kadi)."""
    all_ = [w for w in _plain(name).split() if w not in CHHOTE and not KHAALI.fullmatch(w) and not BHARA.fullmatch(w)]
    return [w for w in all_ if w not in PAAS] or all_


class Naam:
    """Which thing of the world a name in the form is: "=e⁻" (a thing), "@p700" (a place), "f3" (a part)."""

    def __init__(self, p: dict, model: dict):
        self.rows, self.seekha, self.p = [], {}, p
        for k, r in p["cheez"].items():
            self._add("=" + k, k, r.get("naam"), r.get("bahut"))
        for k, r in p["jagah"].items():
            self._add("@" + k, k, r.get("naam"), r.get("kahan"))
        for h, row in zip(model["hisse"], p["hisse"]):
            self._add(h["id"], h["naam"], row.get("kahan") if isinstance(row.get("kahan"), str) else None, *(ROSHNI if "roshni" in (row.get("bina") or []) else ()))
        by, self.samooh = {h["naam"]: h["id"] for h in model["hisse"]}, {}
        for k, r in (p.get("samooh") or {}).items():                 # "the electron chain": one name for several parts
            self.samooh["&" + k] = [by[n] for n in r.get("hisse") or [] if n in by]
            self._add("&" + k, r.get("naam"), k)
        if p.get("star"):
            self._add("%star", p["star"].get("naam"))
        for said, what in (p.get("bolte") or {}).items():            # what the film's form calls it, told by the writer of the slip, and guessed by nobody
            self.seekha[tuple(shabd(said))] = bolte_id(p, by, what)

    def _add(self, id_, *names):
        for n in names:
            if n and shabd(n):
                self.rows.append((id_, shabd(n)))

    def kaun(self, name: str | None) -> set:
        """The ids a name may stand for; empty when it is nothing of this world. The last word of a name says what it is: "PS II ka electron" is an electron."""
        q = shabd(name or "")
        if not q:
            return set()
        if tuple(q) in self.seekha:
            return {self.seekha[tuple(q)]} - {None}
        if any(n == q for id_, n in self.rows if id_[0] == "&") or any(n == q for id_, n in self.rows if id_[0] == "=") and self.samooh:      # its own name: "electron" is the electron, though the "electron kadi" has that word too
            return {id_ for id_, n in self.rows if n == q}
        if len(sab := [x for x in re.split(r"\s+aur\s+|\s*,\s*", str(name).strip()) if x.strip()]) > 1 and all(got := [self.kaun(x) for x in sab]) and not any(n == q for _, n in self.rows):      # "PS II aur PS I": both of them
            return set().union(*got)
        fit = [(id_, n) for id_, n in self.rows if set(n) <= set(q) or set(q) <= set(n)]
        head = [(id_, n) for id_, n in fit if q[-1] in n]
        tail = {id_ for id_, n in self.rows if n[-1] == q[-1] and id_[0] in "f&"} if not head and len(q) > 1 else set()
        if len(tail) == 1:                                           # "electron kadi" where the slip says "cytochrome kadi": the one kadi there is, and never the electron
            return tail
        best = max((len(set(n) & set(q)) for _, n in head or fit), default=0)
        return {id_ for id_, n in head or fit if len(set(n) & set(q)) == best}

    def apna(self, name: str | None) -> bool:
        """Is it the thing itself, and not only something of it ("PS II wala acceptor" is not PS II)?"""
        q = shabd(name or "")
        return bool(q) and (self.seekha.get(tuple(q)) is not None or any(q[-1] in n for _, n in self.rows))

    def cheez(self, name: str | None) -> str:
        """The one thing of the chain that a name means: its own, or what alone lies in the place of that name ("chhe PGA": of the 3-PGA in its tray); "" when it is none, or more than one."""
        ids = self.kaun(name)
        things = {q[1:] for q in ids if q[0] == "="} or {t for q in ids if q[0] == "@" for hai in [self.p["jagah"][q[1:]].get("hai") or {}] if len(hai) == 1 for t in hai}
        return things.pop() if len(things) == 1 else ""

    def seekho(self, name: str, id_: str) -> None:
        self.seekha[tuple(shabd(name))] = id_


def bolte_id(p: dict, by: dict, what) -> str | None:
    """The id of what the slip's "bolte" names: a part by its naam, a place or a row of parts by its key, a thing, or "star"; None: it is nothing of this world."""
    if what is None:
        return None
    return by.get(what) or ("@" + what if what in p["jagah"] else "&" + what if what in (p.get("samooh") or {}) else "=" + what if what in p["cheez"] else "%star" if what == "star" else None)


def film_ke_naam(p: dict, model: dict) -> dict:
    """{id: the name it bears in the film}: what the film's own form calls a place or a part of the world, where the slip has another word for it ("Doosra acceptor" is the "PS I ka acceptor" of the lines). From the slip's
    "bolte" alone, so that it is the same in every shot."""
    by, said, out = {h["naam"]: h["id"] for h in model["hisse"]}, {}, {}
    for n, what in (p.get("bolte") or {}).items():
        if (id_ := bolte_id(p, by, what)) and id_[0] in "@f":
            said.setdefault(id_, []).append(n)
    for id_, names in said.items():
        own = str((p["jagah"].get(id_[1:]) or {}).get("naam") or id_[1:]) if id_[0] == "@" else next(h["naam"] for h in model["hisse"] if h["id"] == id_)
        fit = [n for n in names if len(n) <= 22 and "(" not in n and not KHAALI.search(_plain(n))]
        if fit and shabd(own) not in [shabd(n) for n in names] and not (id_[0] == "f" and set(shabd(own)) <= {w for n in names for w in shabd(n)}):
            out[id_] = fit[0]
    return out


def film_kami(p: dict, lines: list) -> list:
    """What a film of these lines (each with what is to be seen on which word) would lack on this slip's world, in words for its writer: names the world does not know, on lines of which it shows something, and what no turn of
    its parts brings about. The slip's "bolte" answers a name: whose it is, or null when it is no thing of the chain (a meter, an arrow)."""
    if not any(x.get("pal") for x in lines):
        return []
    film, bolte = banao(p, lines), {tuple(shabd(k)) for k in p.get("bolte") or {}}
    seen = {}
    for i, a in enumerate(film["asks"]):
        seen.setdefault(a["n"], []).append(a["kya"] not in ("nahi",) and not (a["kya"] == "dekho" and not a.get("dekho") and a.get("kami")))
    mine = {n for n, v in seen.items() if any(v)}
    if len(mine) < min(3, len(lines)):
        return [f"the film's lines speak of other things: of {len(lines)} lines this world shows something on {len(mine)}"]
    names, out = {}, []
    q_ = gk.ek_ling(p)
    model = ghatna.se_parchi(q_)
    naam = Naam(q_, model)
    apne = {tuple(n) for _, n in naam.rows}
    for i, x in enumerate(lines):
        for pal in x.get("pal") or [] if i in mine else []:
            what = naam.kaun(pal.get("cheez"))
            for n in (pal.get("cheez"), *((pal.get("se"), pal.get("tak")) if {i[0] for i in what} & {"=", "f"} and pal.get("kriya") in KAAM else ())):
                q = tuple(shabd(n or ""))
                if q and q not in bolte and q not in apne and re.search(r"[^\W\d]", str(n)):
                    names.setdefault(n, []).append(x["n"])
    if names:                                                        # a name that is only like one of this world's is asked too: "PS II ka acceptor" would be taken for the one acceptor there is
        kiska = {i: n for i, n in [*((h["id"], h["naam"]) for h in model["hisse"]), *(("@" + k, r.get("naam") or k) for k, r in p["jagah"].items()), *(("&" + k, r.get("naam") or k) for k, r in (p.get("samooh") or {}).items()), *(("=" + k, r.get("naam") or k) for k, r in p["cheez"].items())]}
        said = [f"{n!r} (line {', '.join(map(str, dict.fromkeys(at)))}{'; code would take it for ' + kiska.get(g, g) if (g := next(iter(sorted(naam.kaun(n))), None)) else ''})" for n, at in names.items()]
        out.append("bolte: the film's lines speak of these, and the slip does not say whose names they are: " + "; ".join(said) + ". A thing of the chain that this world has not got gets its place or part first; what is no thing of the chain (a meter, an arrow, a label) is null")
    for b in film["baaki"]:
        if "nothing of this world" not in b["kyun"]:
            out.append(f"the film's line {b['n']} ({b['shabd']!r}): {b['kyun']}")
    return out


def gawaah(p: dict, model: dict, naam: Naam, lines: list) -> dict:
    """What the slip's witnesses teach: the part that is written from line n takes from here and gives there, so an unknown name in that line is the end that is not named. {the line's name: the id}."""
    out = {}
    for h, row in zip(model["hisse"], p["hisse"]):
        m = re.fullmatch(r"\s*(\S+)\s+line\s+(\d+)\s*", str(row.get("srot") or ""))
        if not m or len(h["leta"]) != 1 and len(h["deta"]) != 1:
            continue
        for pal in next((x["pal"] for x in lines if x["point"] == m[1] and x["n"] == int(m[2])), []):
            what = {i[1:] for i in naam.kaun(pal.get("cheez")) if i[0] == "="}
            ends = {side: [k for k in h[side] if ghatna._todo(k)[0] in what] for side in ("leta", "deta")}
            if any(len(v) != 1 for v in ends.values()):
                continue
            a, b = ("@" + ghatna._todo(ends[side][0])[1] for side in ("leta", "deta"))
            se, tak = naam.kaun(pal.get("se")), naam.kaun(pal.get("tak"))
            if pal.get("tak") and not tak and se & {a, h["id"]}:
                naam.seekho(pal["tak"], b)
                out[pal["tak"]] = b
            elif pal.get("se") and not se and tak & {b, h["id"]}:
                naam.seekho(pal["se"], a)
                out[pal["se"]] = a
    for x in lines:                                                  # "yeh Atmosphere hai, yaani hawa": the line itself says what a name means
        text = _plain(x["bol"])
        for name in {str(n) for pal in x["pal"] for n in (pal.get("se"), pal.get("tak"), pal.get("cheez")) if n and not naam.kaun(n)}:
            m = re.search(rf"(?<!\S){re.escape(_plain(name))}\s+(?:hai\s+|matlab\s+)?yaani\s+(\S+(?:\s+\S+)?)", text)
            for said in (m[1], m[1].split()[0]) if m and _plain(name) else ():
                ids = {i for i in naam.kaun(said) if i[0] in "@f&"}
                if len(ids) == 1:
                    naam.seekho(name, min(ids))
                    out[name] = min(ids)
                    break
    return out


def _beech(p: dict, model: dict, a: set, b: set) -> list:
    """What one thing passes on its shortest way from here to there: parts and places, without the two ends."""
    aage: dict = {}                                      # (thing, node) -> the nodes it goes on to
    for h in model["hisse"]:
        for k in h["leta"]:
            aage.setdefault((ghatna._todo(k)[0], "@" + ghatna._todo(k)[1]), []).append(h["id"])
        for k in h["deta"]:
            aage.setdefault((ghatna._todo(k)[0], h["id"]), []).append("@" + ghatna._todo(k)[1])
    ways = [(ch, [x]) for ch in p["cheez"] for x in sorted(a)]
    for ch, way in ways:
        for x in aage.get((ch, way[-1]), []):
            if x in b:
                return way[1:]
            if x not in way:
                ways.append((ch, [*way, x]))
    return []


def raaste_se(p: dict, model: dict, raaste: list) -> dict:
    """What the ways that a heading's form lays down teach of its names: {name: id}. "PS I → e⁻ acceptor → electron kadi → PS I": between the acceptor and PS I this world has one part, so the "electron kadi" is that part, whatever its slip calls it. A name
    that two ways place in two parts, or that has more than one part between its neighbours, teaches nothing.
    Why: the slip of 11.6.2 wrote "Cytochrome", and its lines said "kadi" eleven times: of each such line the world showed only that there are electrons (31 December 2026)."""
    naam, out, do = Naam(p, model), {}, set()
    ways = [[str(x).strip() for x in way] for way in raaste]
    for way in ways:
        ids = [{i for i in naam.kaun(x) if i[0] in "@f&"} if naam.apna(x) else set() for x in way]
        for i in range(1, len(way) - 1):
            if ids[i] or not ids[i - 1] or not ids[i + 1] or naam.apna(way[i]) or not shabd(way[i]):
                continue
            there = _beech(p, model, ids[i - 1], ids[i + 1])
            who = [x for x in there if x[0] == "f"] or there
            if len(who) == 1:
                if out.setdefault(way[i], who[0]) != who[0]:
                    do.add(way[i])
    return {n: i for n, i in out.items() if n not in do}


# ---- what a line asks of the diary --------------------------------------------------------------------------------------
def maang(p: dict, model: dict, naam: Naam, line: dict) -> list:
    """A line's asks in the order spoken: {"kya": "safar" | "haal" | "band" | "kholo" | "dekho" | "nahi", "shabd", "u" (how far into the line its word is), ...}."""
    out, text = [], _plain(line["bol"])
    seats = {"@" + k: next(iter(r.get("seat") or r.get("hai") or {"": 0})) for k, r in p["jagah"].items()}
    for pal in line["pal"]:
        said = _plain(pal.get("shabd"))
        at = text.find(said) if said else -1
        row = {"shabd": pal.get("shabd"), "u": round(max(0, at) / max(1, len(text)), 3), "dikhe": pal.get("dikhe"), "naam": pal.get("cheez"), "kriya": pal.get("kriya"), **({"itne": itne} if p.get("gina") and (itne := ghatna_gina.kahe(naam, pal)) else {})}      # (in a world laid out to be counted: how many of what this word says)
        what, se, tak = naam.kaun(pal.get("cheez")), naam.kaun(pal.get("se")), naam.kaun(pal.get("tak"))
        things, parts = {i for i in what if i[0] == "="}, {i for i in what if i[0] == "f"}
        see = _plain(f"{pal.get('dikhe') or ''} {pal.get('tak') or ''}")
        look = sorted(what | se | tak)
        if what and (se | tak) - what:                               # "the chain's far end": the chain is what is spoken of; whence and whither only help to look
            row["ghera"] = sorted(what)
        if not p.get("gina") and pal.get("kriya") == "ginna" and (items := soochi(pal, line["bol"], {i[1:]: n for i, n in naam.rows if i[0] == "="})):      # "two things are made on this way: ATP and NADPH": what is listed stands on a card, each on its own word
            out.append({**row, "kya": "soochi", "items": items, "dekho": []})
            continue
        if things and pal["kriya"] in ("mitna", "bharna-khaali", "dikhna", "bas dikhana") and BINA.search(said) and (gayi := _bina(model, min(things)[1:])):      # "CO₂ ke bina yeh chakkar chal hi nahi sakta": it is gone from where it lay, and who lives on it begins nothing (the round had gone on turning over that line: 11.7.2 d, 31 December 2026)
            out.append({**row, "kya": "band", "hissa": gayi[1][0], "hisse": gayi[1], "bina": gayi[0], "dekho": ["@" + ghatna._todo(gayi[0])[1]]})
            continue
        el = anu_ginti.tatva(pal.get("cheez"))
        if el and not what:                                          # "Carbon moti": the atoms of the things this line speaks of, counted where they lie or in the hands that hold them
            spoken = {i[1:] for q in line["pal"] for n in (q.get("cheez"), q.get("tak")) for i in naam.kaun(n) if i[0] == "="} | {i[1:] for i, words in naam.rows if i[0] == "=" and set(words) <= set(text.split())}
            ek = anu_ginti.har_ek(p, el, spoken) or anu_ginti.har_ek(p, el, set())
            kul = next((n for n in (anu_ginti.kitna(pal.get("tak")), anu_ginti.kitna(pal.get("shabd"))) if n), None) if pal["kriya"] == "ginna" else None
            if ek:
                out.append({**row, "kya": "haal" if kul else "dekho", "haal": "atom", "atom": el, "kul": kul, "ek": ek, "dekho": []})
                continue
        if not what and set(shabd(pal.get("cheez"))) & SAB:          # does it stand, or go round? ``banao`` knows whether a part is shut just then
            step = {i for i in naam.kaun(pal.get("shabd")) if i[0] == "f"} or {i for q in CHAMKA.findall(see) for i in naam.kaun(re.sub(r"\b(?:hissa|hisse|kadam|padaav|station)\b", " ", q)) if i[0] == "f"}      # "remember: the first step is carboxylation": the arrow of the round is lit at the part whose name is said, or at the one that the form lights ("carboxylation hissa chamke": NIYAM TG-147)
            if step and pal["kriya"] not in KAAM and not RUKA.search(see):
                out.append({**row, "kya": "dekho", "dekho": sorted(step)})
                continue
            out.append({**row, "kya": "haal", "haal": "ruka", "sab": True, "dekho": []} if RUKA.search(see) or TEER_RUKA.search(see) and BINA.search(text) else {**row, "kya": "dekho", "chale": True, "dekho": []})
            continue
        if not what and pal["kriya"] in ("tootna", "roop badalna", "judna") and (who := _banata(model, naam, pal)):      # "the molecule of six breaks: two PGA": the world does not hold it, for it is there only in the hands of the part that makes the PGA
            out.append({**row, "kya": "haal", "haal": "badal", "badal": who, "dekho": [who]})
            continue
        if "?" in str(pal.get("dikhe")) and (kahan := _prashn(naam, model, pal["dikhe"])):      # "a large ? comes up at the empty place of the RuBP": there, and not in a corner
            out.append({**row, "kya": "dekho", "dekho": [kahan], "ghera": [kahan], "prashn": kahan})
            continue
        if (not what or pal["kriya"] in ("judna", "roop badalna")) and (items := bahar_ka(naam, pal, line["bol"])):      # "six turns together make one glucose", in a world where no glucose is made: what comes of it stands on the card, as what it is
            out.append({**row, "kya": "soochi", "items": items, "dekho": []})
            continue
        if not what and not (se | tak) and re.search(r"\b(?:na|nahi|bina)\b", said) and "✕" in str(pal.get("dikhe")) and 0 < len(str(pal.get("cheez") or "")) <= 24 and (set(shabd(pal.get("cheez"))) & set(shabd(pal.get("shabd"))) or HAI_NAHI.search(said)):      # "there is no PS II in it": what is said to be missing stands on the card, struck out
            aur = [n for n in gk.anu_naam() if n != pal["cheez"] and all(re.search(rf"(?<![\w-]){re.escape(n)}(?![\w⁺⁻₀-₉])", str(x or "")) for x in (pal.get("shabd"), str(pal["dikhe"]).split("✕")[0]))]      # "no NADPH, no O₂": the word names both
            many = re.search(rf"(?i)\b(\d+|{'|'.join(khep.GINE)})\s+{re.escape(str(pal['cheez']))}\s+nahi\b", str(pal.get("shabd") or ""))      # "not six glucose" is not "no glucose"
            out.append({**row, "kya": "soochi", "items": [(f"{khep.GINE.get(many[1].lower(), many[1])} {pal['cheez']}" if many else str(pal["cheez"]), -1), *((n, -1) for n in aur)][:5], "dekho": []})
        elif not what and pal["kriya"] == "aana-jaana" and se and not tak and (gaya := _nikaas(model, se)):      # "the arrow says sucrose, starch; the sugar that was earned goes this way": what it becomes out there is nothing of this world, what goes out is
            out.append({**row, "kya": "safar", "cheez": ghatna._todo(gaya[0])[0], "se": ["@" + ghatna._todo(gaya[0])[1]], "tak": ["@" + ghatna._todo(gaya[1])[1]], "kai": 1, "same": "", "dekho": ["@" + ghatna._todo(k)[1] for k in gaya]})
        elif not what:
            out.append({**row, "kya": "nahi" if not (se | tak) else "dekho", "dekho": look, "kami": f"{pal.get('cheez')} is nothing of this world"})
        elif pal["kriya"] == "khulna-band" and (parts or {i for i in what if i[0] in "@&"}):
            many = [f for i in sorted(what) for f in naam.samooh.get(i, [])]      # one name for several parts: all of them are shut
            f = min(parts) if parts else many[0] if many else next((h["id"] for h in model["hisse"] if any("@" + ghatna._todo(k)[1] in what for k in h["leta"])), None)
            out.append({**row, "kya": "band" if BAND.search(see + " " + text) else "kholo", "hissa": f, "hisse": many or [f], "dekho": [i for i in sorted(what) if i[0] == "&"] or [f]})
        elif things and pal["kriya"] in KAAM and (har := _har_ek(p, model, naam, line, pal, min(things), se, see)):      # "both of them let one electron go", "the light gives a push in two places": each does it, and not the one for the other
            out += [{**row, **x} for x in har]
        elif things and pal["kriya"] in KAAM and (se | tak):
            place = lambda ids: {i for i in ids if i[0] != "="}
            a, b = place(se), place(tak)
            if not b and len(things) == 1 and (who := _jodne_wala(model, min(things), {i for i in tak if i[0] == "="})):      # "the electron comes into the hands of NADP⁺": it has come when the part that joins the two takes it
                b = {who}
            kai = 3 if (kai_ := KAI.search(f"{see} {_plain(pal.get('chuna'))} {text}")) else 1
            if b and not any(ghatna._todo(k)[0] in {t[1:] for t in things} for h in model["hisse"] for k in h["deta"]):       # it is never brought to a place (light): it has come when the part that works there takes it
                by = {h["id"] for h in model["hisse"] if any(ghatna._todo(k)[0] in {t[1:] for t in things} for k in h["leta"]) and any("@" + ghatna._todo(k)[1] in b for k in [*h["leta"], *h["deta"]])}
                b = by or b
            if "upar" in _plain(pal.get("tak")).split() and a & b:       # "se P700, tak P700 ke upar": it leaves
                b = set()
            elif a == b:
                if a and not kai_ and (phera := _phera(model, p, min(things), a, line["bol"], pal.get("shabd"))):      # "one whole round: from P700 to the acceptor, then the chain, then back": each part's turn on the word that names where it brings it
                    out += [{**row, "kya": "haal", "haal": "badal", "badal": f, "dekho": [f], "shabd": said_, "phera": j} for j, (f, said_) in enumerate(phera)]
                    continue
                if a and not kai_ and (hisse := _gol_hisse(model, min(things), a)):      # "the electron goes round from PS I and comes back there": each part's turn, spread over what is left of the line
                    out += [{**row, "kya": "haal", "haal": "badal", "badal": f, "dekho": [f], "phera": j, "barabar": [j, len(hisse)]} for j, f in enumerate(hisse)]
                    out += _baad_mein(model, naam, pal, line, row)
                    continue
                a, row["gol"] = set(), bool(a)
                if shabd(pal.get("se")) == shabd(pal.get("tak")) and not _ghera(model, b):      # "from PS I round and back to PS I", in a world where nothing comes round there: an electron that comes to it from elsewhere would show the opposite of what is said
                    out.append({**row, "kya": "dekho", "dekho": look, "kami": f"nothing goes round by way of {pal.get('tak')} in this world"})
                    continue
            here = {"@" + n for n, r in p["jagah"].items() if min(things)[1:] in (r.get("hai") or {})} | {"@" + ghatna._todo(k)[1] for h in model["hisse"] for k in [*h["leta"], *h["deta"]] if ghatna._todo(k)[0] == min(things)[1:]}
            if b and a and not a & here and all(i[0] == "@" for i in a):      # "ATP goes from the stroma to reduction", in a world where the ATP lies by the thylakoid: that it goes to reduction is what is told
                a = set()
            if not a and not b:
                out.append({**row, "kya": "dekho", "dekho": look})
                continue
            wahi = WAHI.search(text)
            same = "wahi" if wahi and naam.kaun(wahi[1]) & things else "yeh" if YEH.search(text) else ""
            adha = [n for n in (pal.get("se"), pal.get("tak")) if n and not naam.kaun(n) and not KHAALI.search(_plain(n))]      # ("where the enzyme should be, and is not": this world has none either, and that is what is said)
            if adha == [pal.get("tak")] and set(_plain(pal["tak"]).split()) <= BAHAR and (deta := {"@" + ghatna._todo(k)[1] for h in model["hisse"] if h["id"] in a for k in h["deta"] if ghatna._todo(k)[0] == min(things)[1:]}):      # "ADP, Pᵢ and NADP⁺ go out" of the part that gives them: to where this world puts what it gives (NIYAM TG-140)
                b, adha = deta, []
            if a and pal.get("tak") and not naam.kaun(pal["tak"]) and RUKA.search(see):    # "it goes as far as where the enzyme should be, finds nothing and stops": it stays where it is, and its real way on is not told before its line
                out.append({**row, "kya": "dekho", "dekho": sorted(a), "ghera": sorted(a)})
                continue
            if a and (phir := _phir_kaha(naam, line["bol"], at, said, a, min(things))):      # "this is the atmosphere; the arrow comes from there because CO₂ comes into the leaf from the air alone": the place on its own word, the way on the words that tell it
                out.append({**row, "kya": "dekho", "dekho": sorted(a), "ghera": sorted(a)})
                row = {**row, "shabd": phir[0], "u": phir[1]}
            out.append({**row, "kya": "safar", "cheez": min(things)[1:], "se": sorted(a), "tak": sorted(b), "kai": kai, "same": same, "dekho": sorted(a | b), **({"kami": f"{adha[0]} is nothing of this world"} if adha else {})})
        elif pal["kriya"] in ("roop badalna", "judna", "tootna") and (who := _banane_wala(model, things, {i for i in tak if i[0] == "="} | {i for i in naam.kaun(pal.get("dikhe")) if i[0] == "="} | _cheezein(naam, pal.get("tak")), _cheezein(naam, f"{line['bol']} {pal.get('dikhe') or ''}"))):      # one becomes another: the turn of the part that does it is seen
            out.append({**row, "kya": "haal", "haal": "badal", "badal": who, "dekho": [who]})
        elif pal["kriya"] == "judna" and len(things) == 1 and (who := _jodne_wala(model, min(things), {i for n in (pal.get("tak"), pal.get("dikhe")) for i in _cheezein(naam, n)})):      # "CO₂ joins the RuBP": two that one part takes come together in its hands
            out.append({**row, "kya": "haal", "haal": "badal", "badal": who, "dekho": [who]})
        elif pal["kriya"] == "mitna" and {i for i in what if i[0] == "@"} and KHAALI.search(_plain(pal.get("cheez"))):      # "the empty place goes out": it is filled
            key = min(i for i in what if i[0] == "@")
            out.append({**row, "kya": "haal", "key": f"{seats[key]}@{key[1:]}", "haal": "bhara", "dekho": [key]})
        elif pal["kriya"] == "mitna" and things:
            maker = next((h["id"] for h in model["hisse"] if any(ghatna._todo(k)[0] == min(things)[1:] for k in h["deta"])), None)
            taker = [h["id"] for h in model["hisse"] if any(ghatna._todo(k)[0] == min(things)[1:] for k in h["leta"])]
            if len(taker) == 1 and KHARCH.search(f"{said} {see}") and not NA.search(said):      # "one is used up for each": the turn of the part that uses it, and nobody has stopped
                out.append({**row, "kya": "haal", "haal": "badal", "badal": taker[0], "dekho": [taker[0]]})
                continue
            if maker and NA.search(said):
                out.append({**row, "kya": "band", "hissa": maker, "dekho": [maker]})
                continue
            out.append({**row, "kya": "haal", "hissa": maker, "haal": "ruka", "dekho": [maker]} if maker else {**row, "kya": "dekho", "dekho": look})
        elif {i for i in what if i[0] == "@"} and (KHAALI.search(see) or BHARA.search(see)):
            key = min(i for i in what if i[0] == "@")
            out.append({**row, "kya": "haal", "key": f"{seats[key]}@{key[1:]}", "haal": "khaali" if KHAALI.search(see) else "bhara", "dekho": [key]})
        else:
            if things and things == what and not se | tak and "dhundhl" not in see and len(kahan := _kahan(p, model, naam, min(things), pal.get("dikhe"))) == 1:      # "in P 700 one electron lights up": the electron that lies there, and not electrons as such (what is seen faintly is a guess: ``ghatna_kahani.SOCHA``)
                row["ghera"] = look = sorted(kahan)
            out.append({**row, "kya": "dekho", "dekho": look})
    return out


def _kahan(p: dict, model: dict, naam: Naam, thing: str, text) -> set:
    """The places, of those in which this thing lies in this world, that a few words name with "in", "on" or "by" after them."""
    here = {"@" + n for n, r in p["jagah"].items() if thing[1:] in {**(r.get("hai") or {}), **(r.get("seat") or {})}} | {"@" + ghatna._todo(k)[1] for h in model["hisse"] for k in [*h["leta"], *h["deta"]] if ghatna._todo(k)[0] == thing[1:]}
    said = " ".join(_plain(text).split())
    return {i for i, n in naam.rows if i in here and re.search(rf"(?<!\w){re.escape(' '.join(n))} (?:mein|par|ke)\b", said)}


def soochi(pal: dict, bol: str, yahan: dict) -> list:
    """What a line lists, as [(the name, how many or None)]: "2: ATP aur NADPH", "ATP 3, NADPH 2", "0 NADPH", "3 cheezein" of a line that names three molecules; [] when it lists nothing, or when this world has all of it and can show it. ``yahan``: the
    things of this world."""
    tak = str(pal.get("tak") or "").strip()
    bare = re.match(r"(\d+)\s*(?::\s*(.+)|cheez\w*)$", tak)
    def kitne(x):                                    # "4 e⁻", "ATP 3"
        aage, peeche = re.match(r"(\d+)\s*(\D\S*(?: \S+)?)$", x), re.match(r"(\D.*?)\s+(\d+)$", x)
        return (aage[2].strip(), int(aage[1])) if aage else (peeche[1].strip(), int(peeche[2])) if peeche else None
    tod = lambda x: [y.strip(" .") for y in re.split(r",|\+(?=\s)|\baur\b", x) if y.strip(" .")]
    if bare and bare[2]:
        items = [(x, None) for x in tod(bare[2])]
    elif bare:                                       # the names are the line's own
        from . import ghatna_khel
        items = [(x, None) for x in dict.fromkeys(re.findall(r"[A-Z][A-Za-z0-9₀-₉⁺⁻+]*", bol)) if len(x) > 1 and x in ghatna_khel.anu_naam()]
    else:
        items = [kitne(x) for x in tod(tak)]
    if not items or None in items or bare and len(items) != int(bare[1]) or len(items) < 2 and items[0][1] != 0 or len(items) > 5 or any(len(n) > 24 or not re.search(r"[^\W\d]", n) for n, _ in items):
        return []
    sab = {" ".join(q) for q in yahan.values()}
    return [] if all(" ".join(shabd(n)) in sab for n, _ in items) and all(k != 0 for _, k in items) else items


def _prashn(naam: Naam, model: dict, see) -> str:
    """The place or part of this world at which the form sets a question mark, "" when it sets it elsewhere."""
    clauses = re.split(r"[;,]", str(see))
    at = next((i for i, x in enumerate(clauses) if "?" in x), 0)
    said = " ".join(_plain(clauses[at].split("?")[0]).split())
    if at and re.match(r"(?:aur |phir )?(?:us|usi|wahin|wahan|wahi)\b", said):      # "the station is empty, and on it a large ?"
        said = " ".join(_plain(clauses[at - 1]).split()) + " " + said
    if not (par := list(re.finditer(r"\b(?:par|mein|ke (?:paas|upar|aage|saamne|beech))\b", said))):
        return ""
    here = [(m.start(), i, len(" ".join(n))) for i, n in [*naam.rows, *((i, list(q)) for q, i in naam.seekha.items() if i)] if i[0] in "@f&=" for m in re.finditer(rf"(?<!\w){re.escape(' '.join(n))}(?!\w)", said[:par[-1].end()])]
    here = [q for q in here if not any(o[0] <= q[0] and q[0] + q[2] <= o[0] + o[2] and o[2] > q[2] for o in here)]      # "PS I" is in no "PS II"
    ends = {q[1] for q in here if q[1][0] in "@f"}
    if re.search(r"\bke beech\b", said) and len(ends) > 1:      # "between PS II and PS I": at what lies there
        a, b = (next({q[1]} for q in sorted(here)[::s] if q[1][0] in "@f") for s in (1, -1))
        there = [x for x in _beech(naam.p, model, a, b) or _beech(naam.p, model, b, a) if x[0] == "f"]
        return there[0] if len(there) == 1 else ""
    if not here:
        return ""
    best = max(here, key=lambda q: (q[1][0] in "@f", q[2]))[1]
    if best[0] == "=":                                   # a thing: the place that is its own
        homes = [k for k, r in naam.p["jagah"].items() for hai in [{**(r.get("hai") or {}), **(r.get("seat") or {})}] if best[1:] in hai and len(hai) == 1]
        return "@" + homes[0] if len(homes) == 1 else ""
    return min(naam.samooh.get(best, [best]))


def bahar_ka(naam: Naam, pal: dict, bol: str) -> list:
    """A molecule that BIE keeps and this world does not have, where the form wants it seen, as what stands on a card: [(its name, how many or None)], or what it is made of and it: [(a, 2), ("→", None), (b, 1)]; [] when this world has it, when it is asked
    about or denied, or when the form shows nothing of it."""
    GINE = khep.GINE
    see = str(pal.get("dikhe") or "")
    if "?" in bol or "✕" in see or re.search(r"(?i)\bbade shabd\b", see) or KHAALI.search(_plain(see)) or re.search(r"\b(?:na|nahi)\b", _plain(pal.get("shabd"))):
        return []
    yahan = {" ".join(n) for i, n in naam.rows if i[0] == "="}
    kit = {q: "Pᵢ" if n == "Pi" else n for n in gk.anu_naam() for q in ((n, "Pᵢ") if n == "Pi" else (n,)) if len(n) > 1 and " ".join(shabd(n)) not in yahan and " ".join(shabd(q)) not in yahan}
    if not kit:
        return []
    kitne = lambda text, n: next((GINE.get(m[1].lower()) if m[1].lower() in GINE else int(m[1]) for m in [re.search(rf"(?i)(?<!\w)(\d+|{'|'.join(GINE)})\s+(?:hi\s+)?{re.escape(n)}(?![\w⁺⁻₀-₉])", text)] if m), None)
    if pal.get("kriya") not in ("judna", "roop badalna"):
        cheez = str(pal.get("cheez") or "")
        return [(cheez, kitne(str(pal.get("shabd") or ""), cheez))] if cheez in kit and pal.get("kriya") in ("dikhna", "chamakna", "bas dikhana", "ginna") else []
    bada = lambda x: x[:1].upper() + x[1:]
    names = {**{str(q): bada(str(r.get("naam") or k)) for k, r in naam.p["cheez"].items() for q in (r.get("naam"), r.get("nishan"), k) if q and len(str(q)) > 1}, **kit}
    found = [(m.start(), names[n]) for n in sorted(names, key=len, reverse=True) for m in re.finditer(rf"(?i)(?<![\w-]){re.escape(n)}(?![\w⁺⁻₀-₉])", see)]
    found = sorted({a: n for a, n in reversed(found)}.items())
    if not found or found[-1][1] not in kit.values() or found[-1][1] in [n for _, n in found[:-1]]:      # what is made is said last
        return []
    left = [(n, kitne(see, next((q for q in sorted(names, key=len, reverse=True) if names[q] == n and kitne(see, q)), n))) for n in dict.fromkeys(n for _, n in found[:-1])]
    out = [q for i, x in enumerate(left) for q in ([("+", None)] if i else []) + [x]]
    return [*out, *([("→", None)] if out else []), (found[-1][1], kitne(see, found[-1][1]))] if len(out) <= 5 else []


DONO = re.compile(r"\b(?:dono|donon|teeno|chaaron|sab|har ek|har jagah|har photosystem|do jagah|har \w+ ka)\b")


def _har_ek(p: dict, model: dict, naam: Naam, line: dict, pal: dict, thing: str, se: set, see: str) -> list:
    """What several parts do each for itself, as one ask for each: they are named as whence it goes ("from PS II and PS I one electron each"), or light has just fallen on them and it leaps up in each; [] when a line tells of one journey."""
    from .ghatna_kahani import JOSH, ujala
    if not DONO.search(_plain(f"{see} {pal.get('se') or ''} {pal.get('tak') or ''} {line['bol']}")):
        return []
    kind = lambda keys: {"=" + ghatna._todo(k)[0] for k in keys}
    karte = [h["id"] for h in model["hisse"] if thing in kind(h["leta"]) and thing in kind(h["deta"])]
    se_ = [f for f in karte if f in se]
    if len(se_) > 1:
        return [{"kya": "haal", "haal": "badal", "badal": f, "dekho": [f]} for f in se_]
    light = ujala(p)
    lit = [h["id"] for h in model["hisse"] if h["id"] in karte and any(ghatna._todo(k)[0] in light for k in h["leta"])]
    par = {i for q in line["pal"] if q is not pal for i in naam.kaun(q.get("tak"))}
    here = [f for f in lit if f in par]
    return [{"kya": "josh", "hissa": f, "dekho": [f]} for f in here] if len(here) > 1 and not se and JOSH.search(_plain(see)) else []


def _ghera(model: dict, stops: set) -> bool:
    """Does any round of this world pass one of these stops?"""
    from .ghatna_kahani import gol
    return bool({x if "@" not in x else "@" + x.split("@")[1] for x in gol(model)} & stops)


def _gol_hisse(model: dict, thing: str, home: set) -> list:
    """The parts that take a thing once round and home again, in their order from the place it is at home in; [] when it does not go round here as itself."""
    from .ghatna_kahani import gol
    way = gol(model)[:-1]
    if not way or any("@" in x and x.split("@")[0] != thing[1:] for x in way):
        return []
    at = next((i for i, x in enumerate(way) if "@" in x and "@" + x.split("@")[1] in home), None)
    if at is None:                                       # at home in a part: at the place from which that one takes it
        at = next((i - 1 for i, x in enumerate(way) if x in home), None)
    return [] if at is None else [x for x in [*way[at:], *way[:at]] if "@" not in x]


def _baad_mein(model: dict, naam: Naam, pal: dict, line: dict, row: dict) -> list:
    """What the form lets happen after the first thing of a moment, on its own word ("the electron comes back; only ATP is made", of a line that goes on "aur sirf ATP banta hai")."""
    out, text = [], _plain(line["bol"])
    for clause in re.split(r"[;,]", str(pal.get("dikhe") or ""))[1:]:
        m = re.search(r"(\S+)\s+ban(?:e|ein|ta|ti|te|jaa\w*)?\b", clause)
        things = {i for i in naam.kaun(m[1]) if i[0] == "="} if m else set()
        who = {h["id"] for h in model["hisse"] for k in h["deta"] if ghatna._todo(k)[0] in {i[1:] for i in things}}
        at = text.find(_plain(m[1]), text.find(_plain(pal.get("shabd"))) + 1) if m else -1
        if len(who) == 1 and at > 0:
            f = min(who)
            out.append({**{k: v for k, v in row.items() if k not in ("ghera", "gol")}, "shabd": m[1], "u": round(at / max(1, len(text)), 3), "kya": "haal", "haal": "badal", "badal": f, "dekho": [f]})
    return out


def _phera(model: dict, p: dict, thing: str, home: set, bol: str, shabd_) -> list:
    """A line that tells of one whole round of a thing and names its stops in their order ("gol chakkar poora kiya: P 700 se acceptor, phir kadi, phir wapas P 700"): [(the part, the words on which it has brought it on)] from the
    place it sets out from back to it; [] when the thing does not go round in this world, or the line does not say where it comes by."""
    from .ghatna_kahani import gol
    way = gol(model)[:-1]
    at = next((i for i, x in enumerate(way) if "@" in x and x.split("@")[0] == thing[1:] and "@" + x.split("@")[1] in home), None)
    if at is None or any("@" in x and x.split("@")[0] != thing[1:] for x in way):      # what goes round as one thing after another (RuBP, PGA, sugar) is no journey of one
        return []
    parts = [x for x in [*way[at:], *way[:at]] if "@" not in x]
    said = str(bol)[str(bol).lower().find(str(shabd_ or "").lower()) + len(str(shabd_ or "")):]
    stops = [x.strip() for x in re.split(r"[,:;→.]|\b(?:phir|aur|se|tak)\b", said) if re.search(r"\w", x)][-len(parts) - 1:]
    ghar = set(shabd(p["jagah"][way[at].split("@")[1]].get("naam")))
    if len(stops) != len(parts) + 1 or not ghar or not ghar <= set(shabd(stops[0])) or not ghar <= set(shabd(stops[-1])):
        return []
    return list(zip(parts, stops[1:]))


CHALA = re.compile(r"\b(?:aa(?:t|y|ye|ya|yi|na|ne|kar)?\w*|jaa?t\w*|jaa?\w*|nikal\w*|pahunch\w*|utar\w*|gir\w*|chal\w*|beh\w*|gay\w*)\b")


def _phir_kaha(naam: Naam, bol: str, at: int, said: str, se: set, thing: str) -> tuple | None:
    """(the words, how far into the line) at which a line tells of the way after all, when the word that the form gives for it names only where it begins: the thing itself is named later on, and goes."""
    text = _plain(bol)
    if at < 0 or not naam.kaun(said) or naam.kaun(said) - se:
        return None
    for i, words in naam.rows:
        for m in re.finditer(rf"(?<!\S){re.escape(' '.join(words))}(?!\w)", text) if i == thing and words else ():
            if m.start() > at + len(said) + 0.2 * len(text) and CHALA.search(text[m.end():]):
                return " ".join(text[m.start():].split()[:3]), round(m.start() / max(1, len(text)), 3)
    return None


def _banane_wala(model: dict, se: set, ko: set, sab: set = frozenset()) -> str | None:
    """The one part that takes such a thing and gives such another. When several do, it is the one that takes and gives most of all that the line speaks of (``sab``): "ATP and NADPH are used up and become ADP and NADP⁺" is the
    part that uses both, though another uses ATP alone (11.7.2 e stood still for that line, 31 December 2026)."""
    kind = lambda keys: {"=" + ghatna._todo(k)[0] for k in keys}
    who = {h["id"]: len(kind(h["leta"]) & (se | sab)) + len(kind(h["deta"]) & (ko | sab)) for h in model["hisse"] if kind(h["leta"]) & se and kind(h["deta"]) & (ko - se)}
    best = [f for f, n in who.items() if n == max(who.values())]
    return best[0] if len(best) == 1 and (len(who) == 1 or sab) else None


def _cheezein(naam: Naam, text) -> set:
    """Every thing of the world that a few words speak of."""
    words = [w for w in _plain(text).split() if w not in CHHOTE]
    short = [("=" + k, shabd(r.get("nishan"))) for k, r in naam.p["cheez"].items() if str((r or {}).get("nishan") or "").strip()]      # the short name written on it ("triose", of the triose phosphate)
    return {i for i, n in [*naam.rows, *short] if i[0] == "=" and n and any(words[j:j + len(n)] == n for j in range(len(words)))}


def _nikaas(model: dict, se: set) -> tuple | None:
    """The one way out of a round from this place: (what lies there, the same thing outside), or None when there is no round here, or no way out, or more than one."""
    from .ghatna_kahani import gol
    way = gol(model)
    ways = [(a, b) for h in model["hisse"] if way and h["id"] not in way for a in h["leta"] for b in h["deta"] if ghatna._todo(a)[0] == ghatna._todo(b)[0] and {"@" + ghatna._todo(a)[1], "=" + ghatna._todo(a)[0]} & se and b not in way]
    return ways[0] if len(ways) == 1 else None


def _bina(model: dict, thing: str) -> tuple | None:
    """A thing's store that no part of this world fills, and who takes from it: ("CO₂@hawa", [parts]), or None when there is none or more than one."""
    bante = {k for h in model["hisse"] for k in h["deta"]}
    keys = sorted({k for h in model["hisse"] for k in h["leta"] if ghatna._todo(k)[0] == thing and k not in bante})
    return (keys[0], [h["id"] for h in model["hisse"] if keys[0] in h["leta"]]) if len(keys) == 1 else None


def _banata(model: dict, naam: Naam, pal: dict) -> str | None:
    """The one part that makes the one thing which the word of a moment names ("do PGA"), or how far it goes."""
    for said in (pal.get("tak"), pal.get("shabd")):
        words = [w for w in _plain(said).split() if w not in WORDS and not w.isdigit()] if said else []
        thing = next((t for k in (3, 2, 1) for a in range(len(words) - k + 1) if naam.apna(n := " ".join(words[a:a + k])) and (t := naam.cheez(n))), "")
        who = [h["id"] for h in model["hisse"] if thing in {ghatna._todo(k)[0] for k in h["deta"]} and thing not in {ghatna._todo(k)[0] for k in h["leta"]}]
        if thing and len(who) == 1:
            return who[0]
    return None


def _jodne_wala(model: dict, one: str, others: set) -> str | None:
    """The one part that takes both of two things that a line joins, and gives neither."""
    kind = lambda keys: {"=" + ghatna._todo(k)[0] for k in keys}
    who = {h["id"] for h in model["hisse"] for other in others - {one} if {one, other} <= kind(h["leta"]) and not {one, other} & kind(h["deta"])}
    return who.pop() if len(who) == 1 else None


# ---- the diary, asked ------------------------------------------------------------------------------------------------
def padaav(run) -> dict:
    """{a thing's number: its stops in order, [where, from, till]}: where is a place ("@p700") or the part that has it in hand ("f3")."""
    out = {n: [["@" + ghatna._todo(k)[1], -1.0, math.inf]] for k, row in run.shuru.items() for n in row.values()}
    todo = sorted([(e["t0"], 1, e) for e in run.kaam] + [(e["t1"], 0, e) for e in run.kaam if e["k"] in ("do", "utaar")], key=lambda r: (r[0], r[1]))
    def end(n, t):
        if out.get(n):
            out[n][-1][2] = min(out[n][-1][2], t)
    for t, first, e in todo:                                         # what comes at the very moment it is taken on has been there
        if not first:
            out.setdefault(e["nag"], []).append(["@" + ghatna._todo(e["key"])[1], t, math.inf])
        elif e["k"] == "kaam":
            for n, _, _ in e["liya"]:
                end(n, t)
                out.setdefault(n, []).append([e["f"], t + 0.75, math.inf])
            for n, _, at in e["bana"]:
                if n not in {r[0] for r in e["liya"]}:
                    out.setdefault(n, []).append([e["f"], at, math.inf])
        elif e["k"] == "laad":
            end(e["nag"], t)
            out.setdefault(e["nag"], []).append([e["f"], e["t1"], math.inf])
        elif e["k"] in ("do", "utaar", "kharch"):
            end(e["nag"], t)
        elif e["k"] == "aaya" or e["k"] == "haath" and not e.get("gaya"):      # come from outside, by itself or by a hand
            out.setdefault(e["nag"], []).append(["@" + ghatna._todo(e["key"])[1], t, math.inf])
    return out


def safar(run, stops: dict, ask: dict, model: dict) -> list:
    """Every time a thing goes as asked: [(leaves, comes, its number (or theirs, when it is asked for again and again), how long it then stays)], by when it comes."""
    a, b, out = set(ask["se"]), set(ask["tak"]), []
    door = {k for h in model["hisse"] if h["id"] in b for k in ("@" + ghatna._todo(x)[1] for x in h["leta"])}       # to a part it has come when it is at its door
    for n, rows in stops.items():
        if run.nag[n] != ask["cheez"]:
            continue
        for j in range(1, len(rows)):
            here = rows[j][0] in b or not b and rows[j - 1][0] in a
            near = not here and rows[j][0] in door
            if not here and not near:
                continue
            i = j - 1
            while a and i >= 0 and rows[i][0] not in a:
                i -= 1
            if i < 0 or any(r[0] in b for r in rows[i + 1:j]):
                continue
            if rows[i][2] < math.inf and rows[j][1] < run.T - 0.5:
                out.append((rows[i][2], rows[j][1], n, rows[j][2] - rows[j][1]))
                if near:                       # it is just being handed over: a next line may still say that the seat is filled
                    out.append((rows[i][2], rows[j - 1][2], n, 1.0))
    out.sort(key=lambda r: r[1])
    k = ask.get("kai", 1)
    return [(out[i][0], out[i + k - 1][1], tuple(r[2] for r in out[i:i + k]), 1.0) for i in range(len(out) - k + 1) if len({r[2] for r in out[i:i + k]}) == k] if k > 1 else out


def _andar(model: dict) -> list:
    """The parts that hand on to another: by them the round goes on, and not by who carries away what comes of it."""
    used = {k for h in model["hisse"] for k in h["leta"]}
    return [h["id"] for h in model["hisse"] if set(h["deta"]) & used]


def haal(run, ask: dict, stops: dict) -> list:
    """Every stretch of time in which a state is true: [(from, till)]; with a third, True, when it is true in the diary but does not look so."""
    if ask.get("gin"):                                               # a tally that stands at so many (ginti_film.py)
        return ginti_film.kab(run.gino, ask["gin"])
    if ask.get("atom"):
        return anu_ginti.kahan(ask["ek"], run, stops, ask["kul"])
    if ask.get("badal"):                                             # from the first new thing of a turn on, to the turn's end
        return [(min(at for _, _, at in e["bana"]), e["t1"] + 0.6) for e in run.kaam if e["k"] == "kaam" and e["f"] == ask["badal"] and e["bana"] and e["t1"] is not None and e["t1"] < run.T - 0.1]
    if ask.get("sab"):                                               # from when all stand by whom the round goes on
        last = max([run.aakhri(f) for f in _andar(run.model)] or [run.T]) + 0.3
        return [(last, run.T)] if run.T - last > 1.0 else []
    if ask.get("hissa"):
        return [(a, b) for a, b, *_ in run.ruka.get(ask["hissa"], []) if b - a > 0.4]
    rows, out = run.levels.get(ask["key"]) or [[0.0, 0]], []
    thing, place = ghatna._todo(ask["key"])
    if ask["haal"] == "khaali":                                      # from when the last one leaves till the next comes, though that one be taken on at once
        def beech(full):
            out, now = [], 0.0
            for a, b in [*sorted(full), (run.T, run.T)]:
                if a - now > 0.1:
                    out.append((now, a))
                now = max(now, b)
            return out
        full = [(a, b, v[i + 1] if i + 1 < len(v) else None) for n, v in stops.items() if run.nag[n] == thing for i, (w, a, b) in enumerate(v) if w == "@" + place]
        # a seat of one part's own: while that part still has in it what sat there, "its place is empty" is not what the eye sees (11.6-k9: an electron stood in the middle of PS I)
        kiska = [h["id"] for h in run.model["hisse"] if ask["key"] in h["leta"]] if thing in run.model["jagah"][place]["seat"] else []
        saaf = [r for r in beech([(a, z[2] if z and [z[0]] == kiska else b) for a, b, z in full]) if r[0] > 0 and r[1] - r[0] > 0.3]
        return saaf or [(*r, True) for r in beech([(a, b) for a, b, _ in full])] if kiska else beech([(a, b) for a, b, _ in full])
    most = run.model["jagah"][place]["seat"].get(thing)
    want = lambda n: n >= (most or 1)
    for (t, n), after in zip(rows, [r[0] for r in rows[1:]] + [run.T]):
        if want(n):
            out = [*out[:-1], (out[-1][0], after)] if out and abs(out[-1][1] - t) < 1e-9 else [*out, (t, after)]
    return [(a, b) for a, b in out if b - a > 0.1]


# ---- the two clocks ----------------------------------------------------------------------------------------------------
def _daam(df: float, dd: float) -> float:
    """What it costs an eye that the world goes ``dd`` while the film goes ``df``: nothing at the world's own pace, more the longer it crawls or runs."""
    if df <= 1e-6:
        return 0.0 if dd <= 1e-6 else 50.0
    r = dd / df
    return abs(math.log((r + 0.06) / (CHAAL + 0.06))) * min(df, 8.0) / 4.0 + max(0.0, r - TEZ) * 4.0 * min(df, 3.0)


CHHODA = 9.0                                    # an ask that is left out costs this


def ghadi(model: dict, run, asks: list, f0: float, d0: float, *, beam: int = 80, khula: bool = False) -> dict:
    """The asks laid on one run from a moment on: {"daam", "gaanth": [(film, world)], "mila": {ask's index: {...}}}. ``asks``: [{..., "kab": its word's moment, "ant": its line's end}].
    ``khula``: the film begins here, so the world may be found at any moment of its first minute."""
    stops = padaav(run)
    paths = [(0.0, f0, d, ((f0, d),), {}, None, None) for d in ([d0] if not khula else [2.0 * k for k in range(20)])]      # cost, film, world, knots, found, a state that must last, the thing last seen
    for i, ask in enumerate(asks):
        if ask["kya"] not in ("safar", "haal"):
            continue
        cands = safar(run, stops, ask, model) if ask["kya"] == "safar" else haal(run, ask, stops)
        nxt = []
        for cost, f, d, knots, got, held, last in paths:
            if held and (ask["n"] > held["n"] + 6):
                held = None
            nxt.append((cost + (CHHODA if not ask.get("gin") else 2 * CHHODA), f, d, knots, got, held, last))      # in lines that count, the count comes first
            if ask["kya"] == "haal":
                w = max(f + 0.05, ask["kab"])
                for a, b, *dikhe in cands:
                    if b < d + 0.1 or a > d + 60:
                        continue
                    more = (5.0 if dikhe else 0.0) + (2.0 if run.band and b < run.T - 1.0 else 0.0)      # of a world in which a part is shut a line says what comes of it, not what passes
                    if held and not (held["ask"].get("key") == ask.get("key") and held["ask"]["haal"] != ask["haal"]) and a >= held["b"]:
                        more = 8.0
                    keep = {"b": b, "n": ask["n"], "ask": ask} if ask.get("key") else held
                    for pace in (CHAAL, 0.2, 0.05):                  # it may have to last over some lines: then the world takes its time
                        e = min(max(d + pace * (w - f), a + min(0.8, 0.4 * (b - a)), d), max(d, b - 0.12))        # what has just been taken up is still near
                        nxt.append((cost + _daam(w - f, e - d) + more, w, e, (*knots, (w, e)), {**got, i: {"world": e, "film": w, "tak": b}}, keep, last))
                continue
            for a, b, nag, stay in cands:
                if b < d + 0.15 or a > d + 45:
                    continue
                fb = min(ask["kab"] + DER, ask["ant"] - 0.05) if ask.get("kai", 1) == 1 else ask["ant"] - 0.15
                fb, start = max(fb, f + 0.35), max(a, d)
                fa = max(f + 0.02, fb - min(4.5 if ask.get("kai", 1) == 1 else 9.0, max(1.1, (b - start) / 1.05)))
                more = (0.0 if a >= d else 0.1 if nag == last else 1.2) + (0.8 if stay < 0.5 else 0.0)     # what is taken on at once is not seen to have come
                if ask.get("kitna") and getattr(run, "gino", None):
                    more += ginti_film.bhul(run.gino, ask, b)
                if ask["same"] and nag != last:
                    more += 5.0 if ask["same"] == "wahi" else 0.7
                left = held
                if held and held["ask"].get("key"):
                    place = "@" + ghatna._todo(held["ask"]["key"])[1]
                    if held["ask"]["haal"] == "khaali" and place in ask["tak"] or held["ask"]["haal"] == "bhara" and place in ask["se"]:
                        more += 0.0 if abs((b if held["ask"]["haal"] == "khaali" else a) - held["b"]) < 0.06 else 6.0        # the very one that ends it
                        left = None
                    elif b > held["b"] - 0.03:
                        more += 8.0
                        left = None
                c = cost + _daam(fa - f, start - d) + max(0.0, (b - start) / max(0.2, fb - fa) - TEZ) * 4.0 + more
                nxt.append((c, fb, b, (*knots, (fa, start), (fb, b)), {**got, i: {"world": b, "se": start, "film": fb, "film_se": fa, "nag": nag if isinstance(nag, tuple) else (nag,)}}, left, nag[-1] if isinstance(nag, tuple) else nag))
        seen, paths = set(), []
        for row in sorted(nxt, key=lambda r: r[0]):
            key = (round(row[2], 1), row[6], None if row[5] is None else round(row[5]["b"], 1))
            if key not in seen:
                seen.add(key)
                paths.append(row)
            if len(paths) == beam:
                break
    cost, f, d, knots, got, held, last = min(paths, key=lambda r: r[0])
    return {"daam": cost, "gaanth": list(knots), "mila": got, "f": f, "d": d}


def _tez(model: dict) -> list:
    """The times the parts may be given: all as chosen, one of them slower, or two. A place that must stay empty over four lines wants the part that fills it slow."""
    ids, by = [h["id"] for h in model["hisse"]], (1.5, 2.2, 3.5)
    return [{}, *[{a: x} for x in by for a in ids], *([{a: x, b: y} for i, a in enumerate(ids) for b in ids[i + 1:] for x in by for y in by] if len(ids) <= 5 else [])]


def samay(lines: list, sec=None) -> list:
    """When each line is said: [(from, till)]. ``sec``: {line's index: the voice's own length}; else about 0.31 s a word and 1.4 s more, as measured on BIE's films."""
    out, t = [], 0.0
    for i, line in enumerate(lines):
        long = (sec or {}).get(i) or 0.307 * len(line["bol"].split()) + 1.44
        out.append((round(t, 2), round(t + long, 2)))
        t += long
    return out


HAI_NAHI = re.compile(r"\b(?:hai|hain|hota|hoti|hote) (?:hi )?nahi\b|\bnahi (?:hai|hain|hota|hoti|hote)\b")      # it is not there; "the last runner does not take it to the finish" says of no runner that he is missing (11.6.2 b: "Khiladi ✕")
BADE = re.compile(r"^\s*(?:(bade shabd|naam)\s+)?[\"']?([A-Z]{4,}(?:[ -][A-Z]{2,})*)[\"']?(?:\s+(ude|ubhre)\b|(?=\s*[;,]))")      # "INTERMEDIATE ude 3-PGA ke padaav par", "bade shabd DOWNHILL; DOWN = neeche": the word that the form's writer wants seen in large


def bade(p: dict) -> dict:
    """A moment of the form as every stage reads it: the word that is to be seen in large in the one form in which the stages know it ("bade shabd: DOWNHILL; ..."). The writer has three ways of saying so, and two of them were read by nobody (NIYAM TG-136)."""
    see = str(p.get("dikhe") or "")
    m = None if re.search(r"(?i)\b(?:label|bade shabd|card)\s*:", see) else BADE.search(see)
    return {**p, "dikhe": f"bade shabd: {m[2]}; {see}"} if m and (m[1] or m[3]) else p


def script(soch: dict, lines_md: str, points) -> list:
    """A run's lines of these teaching points, in the order spoken, each with what is to be seen on which word: from its ``soch.json`` and its ``lines.md``."""
    out = []
    for film, row in (soch.get("films") or {}).items():
        part = re.search(rf"^== {re.escape(film)}\b.*?$(.*?)(?=^== |\Z)", lines_md, re.M | re.S)
        said = {int(m[1]): (m[2], m[3].strip()) for m in re.finditer(r"^(\d+)\. \[(\S+)\] (.*)$", part[1] if part else "", re.M)}
        out += [{"point": said[x["n"]][0], "n": x["n"], "bol": said[x["n"]][1], "pal": [bade(p) for p in x.get("pal") or []]} for x in row.get("lines") or [] if said.get(x["n"], ("",))[0] in points]
    return out


def ginti(film: dict) -> dict:
    """{"lines", "poori": lines of which all is seen, "aadhi", "nahi": lines of which nothing is}: what this world carries of the script."""
    by = {}
    for i, a in enumerate(film["asks"]):
        by.setdefault(a["n"], []).append(a["kya"] != "nahi" and not a.get("kami") and (a["kya"] not in ("safar", "haal") or i in film["mila"]))
    poori = sum(all(v) for v in by.values())
    return {"lines": len(film["lines"]), "poori": poori, "aadhi": sum(any(v) for v in by.values()) - poori, "nahi": sum(not any(v) for v in by.values())}


PHAL = re.compile(r"\b(?:\S+ )?(?:ban(?:e|ta|ti|te|kar|jaa\w*)?|nikal\w*|taiyaar)\b")


def _phal_shabd(bol: str, shabd: str) -> tuple | None:
    """The words of a line, after a change's own word, on which what comes of it is said to be there ("triose phosphate ban jaate hain"): (the words, their share of the line)."""
    text, word = _plain(bol), _plain(shabd)
    at = text.find(word) if word else -1
    got = [m for m in PHAL.finditer(text) if m.start() >= at + len(word)] if at >= 0 else []
    return (got[-1].group(), got[-1].start() / max(1, len(text))) if got else None


def banao(p: dict, lines: list, *, sec: dict | None = None, when: list | None = None, kab=None, seekha: dict | None = None, pehle=None) -> dict:
    """The film as data. ``pehle``: the telling (``ghatna_kahani.Kahani``) of the shot before this one in the same world: this one goes on from how it left the world. ``seekha``: the names the whole script has taught ({name: id}), when these lines are only a shot of it. ``lines``: [{"point", "n", "bol", "pal": [...]}] in the order spoken. With a voice: ``when``, [(from, till)] of each line, and ``kab``(line, word),
    the second of its line at which the voice says a word (None: it does not)."""
    p = gk.ek_ling(p)
    model = ghatna.se_parchi(p)
    naam = Naam(p, model)
    for said, id_ in (seekha or {}).items():
        naam.seekho(said, id_)
    known = {**(seekha or {}), **gawaah(p, model, naam, lines)}
    when, asks, hua = when or samay(lines, sec), [], {}
    ginte = {i for i, x in enumerate(lines) if x["point"] == ginti_film.bindu(p)}      # the lines that count: they are played on a run in which what is sent comes one by one
    daur = ginti_film.dauren(p, model) if ginte else []
    for i, line in enumerate(lines):
        a, b = when[i]
        for ask in ginti_film.maang(p, model, naam, line, maang(p, model, naam, line), hua) if daur and i in ginte else maang(p, model, naam, line):
            at = kab(i, ask["shabd"]) if kab else None
            word = round(a + (at if at is not None else ask["u"] * (b - a - 0.4)), 2)
            if ask.get("barabar"):                                   # the turns of a round whose stops the line does not name: evenly, home when the line is over
                j, n = ask["barabar"]
                word = round(word + max(0.0, b - 1.25 - word) * j / max(1, n - 1), 2)
            if ask.get("items"):                                     # each on the word that names it; what a line lists word by word stands on one card
                ask = {**ask, "items": [[n, k, round(a + at, 2) if kab and (at := kab(i, n)) is not None else round(word + 0.5 * j, 2)] for j, (n, k) in enumerate(ask["items"])]}
                if any(n == "→" for n, *_ in ask["items"]):          # what is made comes after what it is made of
                    for q, x in zip(ask["items"], ask["items"][1:]):
                        x[2] = max(x[2], q[2])
                if (head := next((q for q in asks if q.get("items") and q["n"] == i), None)):
                    head["items"] += [x for x in ask.pop("items") if x[0] not in [q[0] for q in head["items"]]]
            if ask.get("badal") and "phera" not in ask and (phal := _phal_shabd(line["bol"], ask["shabd"])):      # "ATP aur NADPH ke kharche se 3-PGA triose phosphate ban jaate hain": it is at work from the first word, and what is made is made on the second
                at = kab(i, phal[0]) if kab else None
                ask = {**ask, "bane": round(a + (at if at is not None else phal[1] * (b - a - 0.4)), 2)}
            asks.append({**ask, "n": i, "kab": word, "ant": b} if not ask.get("ant_tak") else {**ask, "n": i, "kab": round(b - 0.05, 2), "bola": word, "ant": b})
    band = [f for f in pehle.band() if f not in pehle.bina] if pehle else []                             # who was left shut by the shot before this one
    parts, shut, gin = [[]], band[0] if band else None, None                              # a part that is shut or opened begins another run; so do the lines that count, and those after them
    for i, ask in enumerate(asks):
        if daur and (ask["n"] in ginte) != bool(gin):
            gin, shut = ask["n"] in ginte, None
            if parts[-1] or len(parts) > 1:
                parts.append([])
            parts[-1] = Hissa(gin, ask["n"])
        if ask.get("sab") and not shut or ask.get("chale") and shut:   # "the round stops" is said of a world in which something is shut; and it goes round again when that is open again
            ask.update({"kya": "dekho"} if ask.get("sab") else {"kya": "kholo", "hissa": shut, "dekho": [shut]})
        if ask["kya"] in ("band", "kholo") and (ask["hissa"] == shut) == (ask["kya"] == "band"):       # it is shut already, or was never shut
            ask["kya"] = "dekho"
        if ask["kya"] in ("band", "kholo"):
            shut = ask["hissa"] if ask["kya"] == "band" else None
            parts.append([i])
        else:
            parts[-1].append(i)
    from . import ghatna_kahani
    asks = ghatna_kahani.bolo(p, model, naam, asks, lines, band, bool(ghatna_kahani.laayak(p, model, asks, bool(band))))
    if not ghatna_kahani.laayak(p, model, asks, bool(band)):                     # the world does what the voice tells, when it tells it (30 December 2026)
        k = ghatna_kahani.Kahani(p, model, asks, when, lines, naam.samooh, pehle)
        return ghatna_kahani.film_ka(k, p, model, known)
    best, yaad = None, {}
    for world in (model, ghatna.ek_round(model)):                    # a cycle may also be played round by round, so that what one round makes stands together and is counted
        for tez in _tez(world) if world else ():
            got = _ek_tez(world, asks, parts, tez, when, daur, yaad)
            if best is None or got["daam"] < best["daam"] - (0.0 if tez else -1e-9):
                best = got
    names = {}                                                       # the word the voice uses for a thing stands on the screen, not the slip's
    for said, id_ in known.items():
        names.setdefault(id_, said)
    names = {**names, **film_ke_naam(p, model)}
    film = {"schema": SCHEMA, "naam": p["naam"], "lines": [{"n": x["n"], "point": x["point"], "bol": x["bol"], "a": a, "b": b} for x, (a, b) in zip(lines, when)],
            "gaanth": best["gaanth"], "runs": best["runs"], **({"ginti": {"run": best["ginti"][0], **ginti_film.patti(p, model, best["ginti"][1], gk.Bol(p, model))}} if best.get("ginti") else {}), "tez": best["tez"], "daam": round(best["daam"], 2), "seekha": known, "naye_naam": names}
    film["nazar"] = nazar(p, model, asks, best["mila"], when)
    film["baaki"] = [{"n": lines[a["n"]]["n"], "point": lines[a["n"]]["point"], "shabd": a["shabd"], "kyun": a.get("kami") or "no moment of the world fits here"}
                     for i, a in enumerate(asks) if a["kya"] == "nahi" or a.get("kami") or a["kya"] in ("safar", "haal") and i not in best["mila"]]
    film["asks"], film["mila"] = asks, best["mila"]
    return film


class Hissa(list):
    """The asks played on a world that begins anew at a line: one of those that count (``gin``), or the first after them."""

    def __init__(self, gin: bool, line: int):
        super().__init__()
        self.gin, self.line = gin, line


def _atomon(asks: list, run, mila: dict) -> dict:
    """What has been found, and for a count of atoms which things they are in at that moment."""
    for i, v in mila.items():
        if asks[i].get("atom"):
            v.update(anu_ginti.pal(asks[i]["ek"], run, padaav(run), asks[i]["kul"], v["world"]))
    return mila


def _ek_tez(model: dict, asks: list, parts: list, tez: dict, when: list, daur=(), yaad: dict | None = None) -> dict:
    """The film with the parts at one choice of their times: each stretch between two shuttings is one run; a run with a part shut is the same as the one before up to that moment.
    ``daur``: the runs on which the lines that count may be played (``ginti_film.dauren``)."""
    f = d = total = 0.0
    band, was, knots, runs, mila, ginti_ = None, (None, 0.0), [], {}, {}, None
    for k, group in enumerate(parts):
        long = max(90.0, 0.8 * (when[-1][1] - f) + 45.0)             # of the world, for what is left of the film
        if isinstance(group, Hissa):                                 # another run from its start: the picture is the same, the world on it begins anew
            at, name, idx = when[group.line][0], f"r{k}", dict(enumerate(group))
            if k:
                knots.append([round(at, 2), round(d + CHAAL * max(0.0, at - f), 3), f"r{k - 1}"])
            begin, tries = round(at + (0.03 if k else 0.0), 2), []
            for one in (daur if k not in (yaad or {}) else ()) if group.gin else [None]:      # a run of the count does not hang on the parts' times: it is laid on its lines once
                run = one["run"] if one else ghatna.chalao(model, tez=tez, T=long)
                start = 0.0
                if one:                                              # till the first one falls the chain is seen at work, and does not stand and wait for it
                    run.gino = one
                    start = max(one["garm"], one["se"] - CHAAL * max(0.0, next((asks[i]["kab"] for i in group if asks[i].get("kitna")), begin) - begin))
                tries.append((ghadi(model, run, [asks[i] for i in group], begin, start, khula=not one), run, one))
            got, run, one = min(tries, key=lambda x: x[0]["daam"]) if tries else yaad[k]
            if group.gin and yaad is not None:
                yaad[k] = got, run, one
            runs[name], band, was = run, None, (None, 0.0)
            ginti_ = (name, one) if one else ginti_
            total += got["daam"]
            knots += [[round(a, 2), round(b, 3), name] for a, b in got["gaanth"]]
            mila.update(_atomon(asks, run, {idx[n]: v for n, v in got["mila"].items()}))
            f, d = got["f"], got["d"]
            continue
        if k:
            head = asks[group[0]]
            at = max(f + 0.05, head["kab"])
            d, f = d + CHAAL * (at - f), at
            band = head["hissa"] if head["kya"] == "band" else None
            mila[group[0]] = {"world": d, "film": f}
        if k and band is None:                                       # opened again: the same run goes on, with its part at work from now on
            run = ghatna.chalao(model, tez=tez, band=was[0], band_se=was[1], kholo=d, T=d + long)
        else:
            run = ghatna.chalao(model, tez=tez, T=d + long) if band is None else ghatna.chalao(model, tez=tez, band=band, band_se=d, T=d + long)
            was = (band, d)
        name = f"r{k}"
        runs[name] = run
        idx = {n: i for n, i in enumerate(group)}
        got = ghadi(model, run, [asks[i] for i in group], f, d, khula=not k)
        total += got["daam"]
        knots += [[round(a, 2), round(b, 3), name] for a, b in got["gaanth"]]
        mila.update(_atomon(asks, run, {idx[n]: v for n, v in got["mila"].items()}))
        f, d = got["f"], got["d"]
    end = when[-1][1]
    knots.append([round(end, 2), round(d + CHAAL * max(0.0, end - f), 3), name])
    return {"daam": total, "gaanth": knots, "runs": runs, "tez": tez, "mila": mila, "ginti": ginti_}


# ---- where to look -------------------------------------------------------------------------------------------------------
def nazar(p: dict, model: dict, asks: list, mila: dict, when: list) -> list:
    """The eye's rows in order: {"a" (film), "dekho": ids, "nag", "nishan": [[id, mark]], "naam": the ids whose names stand from now on}. A question of the voice is looked at, not answered."""
    out, shut, named, gayi = [], None, [], []
    for i, ask in enumerate(asks):
        got, marks = mila.get(i) or {}, []
        if ask["kya"] == "band" and ask.get("bina"):                 # no part is shut: a thing is not there
            key = ask["bina"]
            said = str(p["cheez"].get(ghatna._todo(key)[0], {}).get("naam") or ghatna._todo(key)[0])
            gayi, shut = [[key, "nahi", f"{said[:1].upper()}{said[1:]} nahi"]], None
        elif ask["kya"] == "band":
            shut = ask.get("hisse") or [ask["hissa"]]
        elif ask["kya"] == "kholo":
            shut, gayi = None, []
        marks += gayi
        marks += [[f, "band", *(("band" if j == len(shut) // 2 else "",) if len(shut) > 1 else ())] for j, f in enumerate(shut or [])]      # several shut under one name: that name stands over them, and "band" once
        if ask["kya"] == "haal" and got and not ask.get("gin") and not ask.get("atom") and not ask.get("badal") and not ask.get("liya"):
            marks += [[f, "ruka"] for f in _andar(model) if f not in (shut or [])] if ask.get("sab") else [[ask["hissa"], "ruka"]] if ask.get("hissa") else [["@" + ghatna._todo(ask["key"])[1], ask["haal"]]]
        ids = [x for x in [*(ask.get("dekho") or []), *([got["kahan"]] if got.get("kahan", "*") != "*" else [])] if x[0] != "="]
        named += [x for x in [*ids, *(ask.get("samooh") or [])] if x not in named and not (ask.get("samooh") and x[0] == "f" and x not in (ask.get("se") or []) + (ask.get("tak") or []))]      # several parts called by one name have that name, and not each its own
        begin = min(ask.get("bola", ask["kab"]), got.get("film_se", 1e9)) - 0.35
        out.append({"a": round(max(begin, out[-1]["a"] + 0.05 if out else 0.0), 2), "dekho": ids, "nag": list(got.get("nag") or []), "nishan": marks, "naam": list(named), "kya": ask["kya"], "n": ask["n"], **({"ghera": ask["ghera"]} if ask["kya"] == "dekho" and ask.get("ghera") else {}), **({"gin": True} if ask.get("gin") else {}), **({"tatva": ask["atom"], "gine": got.get("gine") or [], "tatva_ka": anu_ginti.NAAM[ask["atom"]]} if ask.get("atom") else {"gine": got["gine"], "gine_se": got["gine_se"], "tatva_ka": got["itne_ka"]} if got.get("itne_ka") else {})})
    return out


def jaanch(film: dict, model: dict) -> list:
    """The finished film read back at its own moments, from the diary alone: is what each line asked for true when it is said? What is not, in words."""
    if film.get("kahani"):
        from . import ghatna_kahani
        return ghatna_kahani.jaanch(film)
    out = []
    def world(f):
        rows = film["gaanth"]
        for (a, x, r), (b, y, _) in zip(rows, rows[1:]):
            if a - 0.01 <= f <= b + 0.01 and b > a:                  # up to where a part is shut both runs are one
                return x + (y - x) * min(1.0, max(0.0, (f - a) / (b - a))), r
        return rows[-1][1], rows[-1][2]
    for (a, x, r), (b, y, s) in zip(film["gaanth"], film["gaanth"][1:]):
        if b < a - 1e-6 or r == s and y < x - 1e-6:
            out.append(f"at {a} s the world goes back in time")
        elif r == s and b - a > 0.2 and (y - x) / (b - a) > TEZ + 0.9:
            out.append(f"from {a} to {b} s the world runs at {(y - x) / (b - a):.1f}: no eye follows")
    for i, ask in enumerate(film["asks"]):
        got = film["mila"].get(i)
        if not got or ask["kya"] not in ("safar", "haal"):
            continue
        t, r = world(got["film"])
        run = film["runs"][r]
        if ask["kya"] == "safar":
            if not any(abs(b - t) < 0.12 and (n if isinstance(n, tuple) else (n,)) == tuple(got["nag"]) for _, b, n, _ in safar(run, padaav(run), ask, model)):
                out.append(f"line {ask['n'] + 1}, {ask['shabd']!r}: nothing has come at that moment")
            if got["film"] > ask["ant"] + 0.4:
                out.append(f"line {ask['n'] + 1}, {ask['shabd']!r}: it comes {got['film'] - ask['ant']:.1f} s after the line has ended")
        elif not any(a - 0.05 <= t <= b + 0.05 for a, b, *_ in haal(run, ask, padaav(run))):
            out.append(f"line {ask['n'] + 1}, {ask['shabd']!r}: it is not {ask['haal']} at that moment")
    return out


def _khel(p: dict, film: dict, world: dict | None, tasveer=None) -> dict:
    """The game's data with the film's own runs on it: what the stage draws. With its picture, what turns or opens in it does so in the film too (till 30 December 2026 a wheel turned in the game and stood in the film)."""
    game = gk.duniya(p)
    game["runs"] = {k: gk.diary(r) for k, r in film["runs"].items()}
    if p.get("gina"):                                                # few things, to be counted: as large as their places hold them
        game, there = gk.ginti_ka_naap({**game, "gina": 1}, world)
    else:
        there = gk.manch(game, world)
    game["manch"] = there
    game["manch"].update(gk.hilte(game, game["manch"], world, tasveer))
    if film.get("kahani"):
        from . import ghatna_kahani
        game["kahani"] = ghatna_kahani.dikhao(film["kahani"], film)
    if film.get("soochi"):
        game["saath"] = sorted({x[3] if len(x) > 3 else x[0] for q in film["soochi"] for x in q[0]})      # their molecules are drawn too, though none of them is of this world
    return {k: v for k, v in game.items() if k != "kadam"}


def code(kinds) -> str:
    """The stage's own code for these kinds of world ("sukshm", "jeeti") and the film's, for a page that plays such a film."""
    kinds = list(dict.fromkeys(q for k in kinds for q in {"anu": ("anu", "jodtod"), "khep": ("anu", "khep"), "ganana": ("anu", "ganana"), "rekha": ("anu", "rekha"), "poorti": ("anu", "poorti")}.get(k, (k,))))      # (one hand draws the names and the light for them all: ``ghatna_anu.js``)
    return "\n".join((KHEL / f"{n}.js").read_text(encoding="utf-8") for n in ("ghatna_kaal", "ghatna_jaan", "ghatna_kahani", *(f"ghatna_{k}" for k in kinds), "ghatna_film"))


def for_player(row: dict, sentences: list, kahani: dict | None = None, tasveer=None) -> dict:
    """A shot of the film player played on a chain's world (``studio_film.player_data``): ``row`` is the shot's {"parchi", "world", "point", "pal": [each sentence's], and "points", "ns" (each sentence's teaching point and number in the script) and "seekha" (``banao``) where they are known}; ``sentences`` carry their
    voice's length ("dur"), the silence after it ("after") and, where it is known, when the voice says each word (``samay.Bola``)."""
    if row.get("anu"):                                               # one molecule seen close
        from . import anu_manch
        return anu_manch.for_player(row["anu"], sentences)
    if row.get("jod"):                                               # molecules that join and break
        from . import jod_tod
        return jod_tod.for_player(row["jod"], sentences)
    if row.get("ganana"):                                            # a sum told as the things that are counted
        from . import ganana
        return ganana.for_player(row["ganana"], sentences)
    if row.get("rekha"):                                             # a number as a place on its line
        from . import ank_rekha
        return ank_rekha.for_player(row["rekha"], sentences)
    if row.get("poorti"):                                            # a need whose holes are filled
        from . import poorti
        return poorti.for_player(row["poorti"], sentences)
    if row.get("khep"):                                              # things that go from place to place on a painted picture
        from . import khep
        return khep.for_player(row["khep"], sentences)
    when, t = [], 0.0
    for s in sentences:
        when.append((round(t, 2), round(t + float(s["dur"]), 2)))
        t += float(s["dur"]) + float(s.get("after") if s.get("after") is not None else 0.45)
    p = row["parchi"]
    points, ns = row.get("points") or [], row.get("ns") or []
    lines = [{"point": (points[i] if i < len(points) else None) or row.get("point") or p.get("point"), "n": ns[i] if i < len(ns) else i + 1, "bol": str(s["text"]), "pal": pal or []} for i, (s, pal) in enumerate(zip(sentences, row["pal"]))]

    def kab(i, word):
        text, long = sentences[i]["text"], float(sentences[i]["dur"])
        at = str(text).lower().find(str(word or "").lower()) if word else -1
        return None if at < 0 else min(long - 0.3, text.when(at, long) if hasattr(text, "when") else at / max(1, len(str(text))) * long)
    kahani = kahani if kahani is not None else {}                    # {a world's name: its telling so far}: the next shot in the same world goes on from how this one leaves it (11.6: a cut to the roller coaster and back)
    film = banao(p, lines, when=when, kab=kab, seekha=row.get("seekha"), pehle=kahani.get(p.get("naam")))
    if film.get("kahani"):
        kahani[p.get("naam")] = film["kahani"]
    from . import ghatna_kahani
    mute = ghatna_kahani.teen_pal(film)["kami"] if film.get("kahani") else ghatna_kahani.jawab_pehle(film)      # looked at with the sound off
    return {"g": _khel(p, film, row.get("world"), tasveer), "film": {k: film[k] for k in ("gaanth", "nazar", "naye_naam", "baaki", "ginti", "star", "shabd", "bole", "par", "soochi", "prashn") if k in film}, "jaanch": jaanch(film, ghatna.se_parchi(gk.ek_ling(p))) + mute}


def page(p: dict, film: dict, world: dict | None, tasveer: str | None, out: Path, kicker: str = "") -> dict:
    """The film as a page that plays, with no voice yet: the game's own picture, stage and things. ``world``: the picture's map; ``tasveer``: the picture as a data: address."""
    game = _khel(p, film, world, tasveer)
    lean = {k: film[k] for k in ("naam", "lines", "gaanth", "nazar", "naye_naam", "baaki", "ginti", "star", "shabd", "bole", "par", "soochi", "prashn") if k in film}
    html = (KHEL / "ghatna_film.html").read_text(encoding="utf-8")
    fill = {"/*__FONT__*/": aksar.css(), "/*__JS__*/": code([game["duniya"]]),
            "/*__PACK__*/null": json.dumps({"khel": [game], "film": lean, "tasveer": {game["manch"]["tasveer"]: tasveer} if game["manch"].get("tasveer") else {}, "saaman": gk.jeeti.saaman([game]), "kit": gk.anu([game]), "kicker": kicker}, ensure_ascii=False).replace("</", "<\\/")}
    for mark, said in fill.items():
        if html.count(mark) != 1:
            raise gk.KhelError(f"the page has no place {mark}")
        html = html.replace(mark, said)
    Path(out).write_text(html, encoding="utf-8")
    return {"size": len(html), "s": film["lines"][-1]["b"]}
