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
def drishya_film(film: dict, pictures: dict, hisse: dict) -> list:
    """The moments of a film of pictures: one for each picture, with every line spoken over it and the parts named in it.
    ``pictures``: {shot: picture's name}; ``hisse``: {picture: [{"naam", "box" or "at", "aur": other names, "insaan": a person,
    who is named and not lit}]}."""
    out, by = [], {}
    for shot in film.get("shots") or []:
        name = pictures.get(shot["id"]) or pictures.get((shot.get("visual") or {}).get("same_as") or "")
        if not name:
            continue
        if name not in by:
            by[name] = {"id": name, "kind": "tasveer", "src": name, "lines": [], "naam": shot.get("title") or shot.get("key") or "", "hisse": []}
            for h in hisse.get(name) or []:
                box = h.get("box") or [h["at"][0] - 6, h["at"][1] - 9, h["at"][0] + 6, h["at"][1] + 9]
                by[name]["hisse"].append({"naam": h["naam"], "box": [round(max(-6, min(106, float(v))), 2) for v in box], "aur": list(h.get("aur") or []), **({"insaan": True} if h.get("insaan") else {})})
            out.append(by[name])
        by[name]["lines"] += [q["roman"] for q in shot.get("sentences") or [] if q.get("roman")]
    return out


def hisse_of_map(world: dict) -> list:
    """The parts of a film stage's own map of a picture (``maps.json``): each named place, with its outline's box where one was cut."""
    areas = world.get("areas") or {}
    return [{"naam": n, "at": at, **({"box": areas[n]["box"]} if (areas.get(n) or {}).get("box") else {})} for n, at in (world.get("at") or {}).items()]


def drishya_soch(films: list, points: dict | None = None) -> list:
    """The moments of films whose things code draws (``kachcha_film.scenes``): one for each line code has written; a line it
    could not write is no picture to learn from. ``points``: {film: [each line's teaching point]}."""
    return [{"id": f"{f['film']}:{line['n']}", "kind": "card", "film": i, "line": j, "lines": [line["text"]], "naam": f["title"], "hisse": [],
             **({"point": points[f["film"]][line["n"] - 1]} if (points or {}).get(f["film"]) else {})}
            for i, f in enumerate(films) for j, line in enumerate(f["lines"]) if not line["why"]]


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


HADD = 2                                            # so many sentences of one teaching point may be touched: each touch stops the reading


def chhune(p: dict, hadd: int = HADD) -> dict:
    """Which sentences of a page may be touched, by code: each line gets "chhuo" True, or "kyun_nahi": nothing happens in it; the same happening has a sentence already; there are ``hadd`` for this teaching point. First comes
    where people go wrong, then the reason of a thing, then the rest in the order read: there a hand is worth the stop."""
    known, rows, taken, kul = {d["id"]: d for d in p["drishya"]}, [], set(), Counter()
    for i, r in enumerate(p["rows"]):
        for j, q in enumerate(r["lines"]):
            d = known.get(q["drishya"]) or {}
            q.pop("chhuo", None)
            q.pop("kyun_nahi", None)
            if d.get("kind") != "ghatna":
                continue
            if not d["chal"] or q["kyun"] in ("pichhla", "chhota"):
                q["kyun_nahi"] = "is vaakya mein kuchh badalta nahi"
            elif r["kism"] in ("shuru", "jaanch") or r["kism"] == "galat" and j == 0 or "?" in q["text"]:
                q["kyun_nahi"] = "yeh sawaal ya galat soch hai: jawab yahin na khule"
            else:
                rows.append(({"galat": 0, "kyun": 1}.get(r["kism"], 2), i, j, r.get("point") or "", tuple(d["chal"]), q))
    for _, _, _, point, chal, q in sorted(rows, key=lambda x: x[:3]):
        if chal in taken:
            q["kyun_nahi"] = "yahi baat doosre vaakya par chalti hai"
        elif kul[point] >= hadd:
            q["kyun_nahi"] = f"is baat ke {hadd} vaakya pehle se chalte hain"
        else:
            taken.add(chal)
            kul[point] += 1
            q["chhuo"] = True
    return p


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


def chuno(lines: list, drishya: list, pehla: str = "", idf=None, point: str = "", chhota: int = CHHOTA) -> list:
    """For each sentence the moment it is read with: [{"text", "drishya", "hisse": [names], "kyun", "kitna"}]. The film's own
    line of the same meaning decides; the parts a sentence names add to a picture that holds them; a sentence that finds
    neither keeps the picture before it (``kyun``: "pichhla"), so nothing changes for no reason, and so does a word or two
    ("Nahi;"). ``point``: the teaching point the sentences belong to; its own lines are looked at first."""
    idf = idf or tol([t for d in drishya for t in d["lines"]] + lines)
    read = {d["id"]: [tokens(t) for t in d["lines"]] for d in drishya}
    out, before = [], pehla
    for text in lines:
        words, best = tokens(text), None
        for d in drishya if len(set(words)) >= chhota or not before else ():
            line = max((milta(words, t, idf) for t in read[d["id"]]), default=0.0)
            named = sorted(((bole(h, words, idf), h["naam"]) for h in d["hisse"]), reverse=True)
            named = [(v, n) for v, n in named if v > 0]
            total = sum(map(idf, set(words))) or 1.0
            score = line + 0.8 * min(1.0, sum(v for v, _ in named[:3]) / total) + (0.03 if d["id"] == before else 0.0) + (APNA if line and point and d.get("point") == point else 0.0)
            if best is None or score > best[0] + 1e-9:
                best = (score, line, named, d)
        if best and best[0] >= PAAS:
            _, line, named, d = best
            out.append({"text": text, "drishya": d["id"], "hisse": alag([n for _, n in named], d["hisse"])[:2], "kyun": "film ki line" if line >= PAAS else "hisse ka naam" if named else "usi baat ki line", "kitna": round(best[0], 3)})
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


def panna_soch(baatein: list, drishya: list, *, heading: str = "", sawaal: str = "", naam: dict | None = None) -> dict:
    """The page of one part from the line form (``bie.chhaya-soch/1``), with no notes written again: each teaching point's
    condition, its boxes, its reason and the wrong thought it clears are already there (NIYAM TG-10)."""
    if not drishya:
        raise PannaError("no picture to read with: give the film's moments")
    texts = [t for b in baatein for t in [b.get("shart") or "", *[x["kya"] for x in b.get("notes") or []], *[x["baat"] for x in b.get("kyun") or []], *[y for x in b.get("galat") or [] for y in (x["soch"], x["sach"])]] if t]
    idf, now, rows = tol([t for d in drishya for t in d["lines"]] + texts), drishya[0]["id"], []

    def add(kism, title, lines, n=None, **more):
        nonlocal now
        got = chuno([jawab_of(t) for t in lines] if kism == "table" else lines, drishya, now, idf, more.get("point") or "")
        own = next((d["id"] for d in drishya if d["kind"] == "ghatna" and n is not None and d["id"].endswith(f":{n}")), None)
        if own:                                                      # the writer has said which line of the film this belongs to
            got = [{**g, "drishya": own, "kyun": "likhne wale ne line batayi"} for g in got]
        got = [{**g, "text": t} for g, t in zip(got, lines)]
        now = got[-1]["drishya"] if got else now
        rows.append({"kism": kism, "naam": title, "lines": got, **more})
    if sawaal:
        add("shuru", sawaal, [sawaal])
    for b in baatein:
        for i, x in enumerate(b.get("notes") or []):
            table = x["khaana"] == "table" and "|" in x["kya"]
            add("table" if table else "card", x["khaana"], [x["kya"]] if table else tukde(x["kya"]), point=b["point"], **({"shart": b["shart"]} if i == 0 and b.get("shart") else {}))
        for x in b.get("kyun") or []:
            add("kyun", "Aisa kyun?", tukde(x["baat"]), n=x.get("n"), point=b["point"])
        for x in b.get("galat") or []:
            add("galat", "Yahan log atakte hain", [x["soch"], *tukde(x["sach"])], n=x.get("n"), point=b["point"])
    return shuru({"schema": SCHEMA, "heading": heading, "rows": rows, "drishya": drishya})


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
        for q in r["lines"]:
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


def page(p: dict, *, tasveeren: dict | None = None, films: list | None = None, code: str = "", title: str = "Living Book", note: str = "", banavat: dict | None = None, kiska: dict | None = None, ghatna: dict | None = None) -> str:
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
    if any(d["kind"] == "ghatna" for d in p["drishya"]):
        if not ghatna:
            raise PannaError("a line told on a chain's world needs that world: the slip, its film, the picture and its map")
        from . import ghatna_film as gf
        game = gf._khel(ghatna["parchi"], ghatna["film"], ghatna.get("world"), ghatna.get("tasveer") or None)
        chain = {"khel": game, "film": {k: ghatna["film"][k] for k in ("gaanth", "nazar", "naye_naam", "baaki", "ginti", "star") if k in ghatna["film"]}, "saaman": gf.gk.jeeti.saaman([game]), "kit": gf.gk.anu([game]),
                 "tasveer": {game["manch"]["tasveer"]: ghatna.get("tasveer") or ""} if game["manch"].get("tasveer") else {}}
        stage = gf.code([game["duniya"]])
    else:
        chain, stage = None, ""
    data = {"ghatna": chain, "ghar": inside, "panna": p, "pictures": {k: v for k, v in (tasveeren or {}).items() if k in need}, "films": films or [], "cards": vastu.cards_of(ids) if ids else {}}
    html = (HERE / "kitab_panna.html").read_text(encoding="utf-8")
    fill = {"@@TITLE@@": title, "@@NOTE@@": note, "@@GHATNA@@": stage, "@@CODE@@": code or "let TH=null;function thingsStep(){}function thingsBuild(){}function thingsSet(){}",
            "@@DATA@@": json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")}
    for mark, said in fill.items():
        if html.count(mark) != 1:
            raise PannaError(f"the page has no place {mark}")
        html = html.replace(mark, said)
    return html
