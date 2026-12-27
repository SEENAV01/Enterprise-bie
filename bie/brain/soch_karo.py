"""A film's measuring lines written in the fixed form (``bie.karo/1``) by code, from the soch: no AI is asked for them
(step 3 of the order Navin locked on 27 December 2026: the film form is written by code; promised on 4 December).

64 % of 2.2's 269 lines stand in worlds that only measure (a graph, a number line, a table, a board, an arrow), and until now
an AI typed each of them in the film form. The soch already says what happens on which word. What it lacked is small and is
now asked once per world: ``saamaan``, the things that stand there, each with BIE's card and how it stands at the start:

    "saamaan": {"Position-time graph": [
      {"naam": "Graph ke axes", "card": "naap.graph", "maan": {"x_se": 2, "x_tak": 6, "y_se": 0, "y_tak": 20, ...}},
      {"naam": "Curve", "card": "naap.vakra", "par": "Graph ke axes"},
      {"naam": "Chord P₁P₂", "card": "naap.jeeva", "par": "Graph ke axes", "maan": {"beech": 4, "gap": 2}},
      {"naam": "P₁", "card": "naap.bindu", "par": "Graph ke axes", "saath": "Chord P₁P₂", "kahan": "pehla"}]}

Whose motion it is comes from ``kiska`` (NIYAM TG-13). From there code reads the form's own words: "3.5 s se 4.5 s" is a
middle and a gap, "Chord Q₁Q₂" is that chord's, "100 guna zoom" a nearer window, "bade shabd CHORD" a big word, "✕" a cross
(``hilao``, ``bolta``); ``soch_film`` ties the numbers and ``naap_aankh`` reads the result back from its marks.

A line is done by code only when every moment of it became something on the screen and the eye has nothing to say. Every
other line is handed on by its number with the reason (``baaki``): a maker is asked for those lines and no more."""
from __future__ import annotations

import re

from . import naap_aankh, sawaal, soch, soch_film, vastu

SCHEMA = "bie.karo/1"
CHORDS, FOLLOW = ("naap.jeeva",), ("naap.patti", "naap.tikona", "naap.bindu")
VALUE = {"naap.bindu": "maan", "naap.khadi": "maan", "naap.gaadi": "maan", "naap.nishan": "maan", "naap.meter": "maan", "naap.teer": "maan",
         "naap.leti": "maan", "naap.patti": "lambai", "naap.ghadi": "pal"}
BIG = re.compile(r"(?i)\bbade\s+shabd\s+(?:mein\s+)?([^,;.]{2,80})")
BADA = 24                          # the longest big word the film form takes
LABEL = re.compile(r"(?i)\b(?:label|likha)\s*:?\s*(?!aaye|hai|ho\b)['‘“\"]?([^,;'’”\"]{1,40})")
CARD = re.compile(r"(?i)\bcard(?:\s+(?:par|mein))?\s*:?\s+(?!ke\b|ka\b|ki\b)([^;]{2,60})")
QUOTED = re.compile(r"[‘'“\"]([^’'”\"]{1,40})[’'”\"]")
ZOOM = re.compile(r"(?i)(\d+(?:\.\d+)?)\s*guna\b")
BOTH = re.compile(r"(?i)\bdono\s+taraf\b")
WIDE = re.compile(r"(?i)(?:Δt|gap|interval)\s*=\s*(\d+(?:\.\d+)?)|(\d+(?:\.\d+)?)\s*[a-zA-Z]+\s+(?:wal[aei]|chaud[aei]|ka\s+interval|ki\s+(?:chhoti\s+)?patti)")
PAL = re.compile(r"(?i)\bt\s*=\s*(\d+(?:\.\d+)?)(?:\s*s)?\s+(?:par|wal)|(?<![\d.])(\d+(?:\.\d+)?)\s*s\s+(?:par\b|wal)")
NAAM = re.compile(r"(?<![A-Za-z])(?:[A-Z][₀-₉]+)|(?<=[₀-₉])[A-Z][₀-₉]+")      # a point's own name: P₁, T₂, the two of Q₁Q₂
SEEN = 0.02                        # of its scale: a bar or a gap thinner than this is not seen, so the scale comes nearer (NIYAM PH-11)


def _palon(text) -> list:
    """The moments a phrase puts a thing at: "t = 0 par gola", "2.0 s wali aur 4.0 s wali jagah"."""
    return [a or b for a, b in PAL.findall(str(text or ""))]


def _refs(world: dict, naam: str) -> str:
    """The chord a thing goes with, or the thing itself when it is one."""
    if world[naam]["card"]["id"] in CHORDS:
        return naam
    return next((r[0] for x in world[naam]["jod"].values() for r in x["refs"] if world[r[0]]["card"]["id"] in CHORDS), "") or \
        str(world[naam].get("saath") or "")


def _named(world: dict, text: str, but: str = "") -> str:
    """The thing of this world that a piece of the form names ("Chord Q₁Q₂", "limit ka nishaan"), its longest name first."""
    plain = f" {sawaal._plain(text)} "
    for naam in sorted(world, key=len, reverse=True):
        if naam != but and f" {sawaal._plain(naam)} " in plain:
            return naam
    return ""


def _asked(text: str, model: dict | None, whose: str):
    """What a phrase of the form asks of the motion: "t = 4 s wali jagah" is where it is then, "3 s se 5 s wala average" the
    average between. None when it asks nothing."""
    from .saancha import gati
    if not model or whose not in (model.get("gati") or {}):
        return None
    times = [v for v, u in soch.numbers(text + " ") if u in ("s", "second", "seconds")]
    try:
        if len(times) == 1 and re.search(r"(?i)\bwali\s+jagah\b", text):
            return float(gati.x(model, whose, times[0]))
        if len(times) == 2 and re.search(r"(?i)\baverage\b", text):
            return float(gati.nikalo(model, {"ausat_v": whose, "t": times}))
        if len(times) == 1 and re.search(r"(?i)\b(?:velocity|speed)\b", text):
            return float(gati.v(model, whose, times[0]))
    except (KeyError, ValueError, ZeroDivisionError):
        return None
    return None


def hilao(world: dict, naam: str, text: str, model: dict | None = None, whose: str = "") -> dict | None:
    """What a moment's ``tak`` changes, in the card's own words: {"gap": 1, "beech": 4}, {"zoom": 100}, {"maan": 5}, or
    {"ban": "Tangent"} when the thing becomes another one. None when code cannot read it."""
    text = str(text or "").strip()
    if not text:
        return {}
    card, chord = world[naam]["card"]["id"], _refs(world, naam)
    qs = soch.numbers(text + " ")
    if ZOOM.search(text) and card not in ("naap.patti",):
        at = _named(world, ZOOM.sub(" ", text), but=naam) or next((k for k, x in world.items() if x["par"] == (world[naam]["par"] or naam) and "beech" in x["maan"]), "")
        return dict({"zoom": float(ZOOM.search(text).group(1))}, **({"par": at} if at else {}))
    other = _named(world, text, but=naam)
    if not other and card in CHORDS and _named(world, text) == naam:       # "Tangent" up to "Tangent": another chord turns into it
        return {"aaya": naam}
    if chord:
        if len(qs) == 2 and qs[0][1] == qs[1][1]:
            a, b = sorted(float(v) for v, _ in qs)
            return {"gap": round(b - a, 10), "beech": round((a + b) / 2, 10)}
        if len(qs) == 1:
            return {"gap": round(float(qs[0][0]) * (2 if BOTH.search(text) else 1), 10)}
        to = other and _refs(world, other)
        if to and to != chord:
            return {"ban": to} if card in CHORDS else {k: world[to]["maan"][k] for k in ("gap", "beech")}
        return {} if to == chord else None
    if card in VALUE:
        prop = VALUE[card]
        asked = _asked(text, model, whose)
        if asked is not None:
            return {prop: asked}
        bare = soch.ank(text + " ") or ([(0, "")] if re.search(r"(?<!\d)0(?![\d.])", text) else [])
        if len(bare) == 1:
            return {prop: float(bare[0][0])}
        if other and VALUE.get(world[other]["card"]["id"]):
            return {prop: world[other]["maan"][VALUE[world[other]["card"]["id"]]]}
    if card == "naap.vakra" and not qs:                 # "curve, 2 s se 6 s": it is drawn, whole
        return {}
    return {} if card == "naap.vakra" and len(qs) == 2 else None


def bolta(dikhe: str) -> list:
    """The words and signs a moment asks to be written, in the film form's verbs: [("bada", "CHORD"), ("likho", "average"),
    ("kaato", ""), ("theek", "")]."""
    out, text = [], str(dikhe or "")
    big = BIG.search(text)
    if big and len(big.group(1).strip()) > BADA:
        out.append(("lamba", big.group(1).strip()))
    elif big:
        out.append(("bada", re.sub(r"(?i)\s+(?:baithe|chamke|aaye|saath)\b.*$", "", big.group(1)).strip()))
    elif CARD.search(text):
        out.append(("card", CARD.search(text).group(1).strip(" .'’‘")))
    elif LABEL.search(text):
        out.append(("likho", LABEL.search(text).group(1).strip()))
    if not any(k == "card" for k, _ in out):
        out += [("likho", q.strip()) for q in QUOTED.findall(text) if q.strip() and all(q.strip() not in w for _, w in out)]
    if "✕" in text:
        out.append(("kaato", ""))
    if "✓" in text:
        out.append(("theek", ""))
    return out


def card_suchi() -> str:
    """BIE's measuring cards in short, for the writer who lists a world's things: what each is and the names it is set by."""
    out = []
    for card in vastu.cards().values():
        if card["id"].startswith("naap."):
            names = [k for k in card.get("maan") or {} if k not in ("rang", "bada", "mota", "size", "dikhe", "jaali", "aks", "unchai", "chaudai", "lamba")
                     and not re.fullmatch(r"p[2-8]|[abcd]|roshan_\w|kata|takhta", k)]
            out.append(f"  {card['id']}: {card['kya']}. maan: {', '.join(names)}")
    return "\n".join(out)


def saamaan_problems(soch_form: dict, tags: dict, model: dict | None) -> list:
    """What is missing or wrong in the things a film's measuring worlds are said to hold."""
    said = soch_form.get("saamaan")
    worlds = [d["naam"] for d in tags.get("duniya") or [] if d.get("scale") == "abstract"]
    where = {r.get("n"): r.get("duniya") for r in tags.get("lines") or []}
    used: dict = {}
    for r in soch_form.get("lines") or []:
        for p in r.get("pal") or []:
            if where.get(r.get("n")) in worlds:
                used.setdefault(where[r["n"]], {}).setdefault(str(p.get("cheez")), None)
    if not used:
        return []
    if not isinstance(said, dict):
        return [f"saamaan: an object with the things of each measuring world: {', '.join(used)}"]
    out = [f"saamaan: {w} is missing" for w in used if w not in said]
    for w, things in said.items():
        if w not in used:
            continue
        try:
            from .chhaya_film import off_the_model      # a table's rows and a curve against the heading's own motion
            mine = _things(soch_form, things)
            world = vastu.things(soch_film.duniya(mine, model))
            for x in mine:                               # each thing against its own owner's motion, not against anybody's
                whose = x.get("gati")
                near = dict(model, gati={whose: model["gati"][whose]}) if model and whose in (model.get("gati") or {}) else model
                out += [f"saamaan: {w}: {y}" for y in off_the_model({x["naam"]: world[x["naam"]]}, near)]
        except KeyError as exc:
            out.append(f"saamaan: {w}: " + ("a curve draws the motion of its kiska: say whose each curve is" if exc.args == ("gati",) else f"{exc} is missing"))
        except (TypeError, ValueError, StopIteration, AttributeError) as exc:
            out.append(f"saamaan: {w}: {exc}")
    return out


def _things(soch_form: dict, things: list) -> list:
    """The soch's list in ``soch_film``'s words: whose motion a curve draws is what ``kiska`` says of its name."""
    owner = soch_form.get("kiska") or {}
    out = []
    for x in things:
        one = {k: v for k, v in x.items() if k != "kiska"}
        if x.get("card") == "naap.patti" and x.get("saath"):
            one["alag"] = True
        whose = x.get("kiska") or owner.get(x.get("naam")) or ""
        if whose:
            one["gati"] = whose
        out.append(one)
    return out


def _whole_again(world: dict, naam: str, tak: dict, whole: dict) -> str:
    """The graph that must show all of itself again before this thing can stand on it, or ""."""
    par = world[naam]["par"]
    if par not in whole or "zoom" in tak:
        return ""
    now, start = world[par]["maan"], whole[par]
    wide = float(now["x_tak"]) - float(now["x_se"])
    if wide >= float(start["x_tak"]) - float(start["x_se"]) - 1e-9:
        return ""
    chord = _refs(world, naam)
    gap = tak.get("gap", float(world[chord]["maan"]["gap"]) if chord else 0)
    return par if gap > wide else ""


def _nearer(world: dict, naam: str, tak: dict) -> list:
    """A bar on a number line that would be too thin to see: the line comes nearer until it is a fifth of it, and says so by
    its own numbers. [(line, its new range)]."""
    thing = world[naam]
    par = thing["par"]
    if thing["card"]["id"] != "naap.patti" or not par or world[par]["card"]["id"] != "naap.rekha" or not tak.get("lambai"):
        return []
    line, long = world[par]["maan"], float(tak["lambai"])
    if long >= SEEN * (float(line["tak"]) - float(line["se"])) or float(line["se"]) != 0:
        return []
    return [(par, {"tak": round(long * 5, 10), "kadam": round(long, 10)})]


def kahi(world: dict, naam: str, said: list) -> dict:
    """Where a thing stands by the words of its own moment, when no ``tak`` says it: "3 s se 5 s" and "Δt = 2 s" of a chord and its
    bar, "t = 4 s" of a line or a dot. Only numbers in its scale's own unit; {} when the words give none, or more than one."""
    card, chord = world[naam]["card"]["id"], _refs(world, naam)
    scale = world.get(world[chord or naam]["par"]) or {"maan": {}}
    unit = (re.findall(r"\(([^)]*)\)", str(scale["maan"].get("x_naam") or scale["maan"].get("naam") or "")) or [""])[-1]
    for text in said:
        qs = [float(v) for v, u in soch.numbers(f"{text or ''} ") if u == unit]
        if not unit or not qs:
            continue
        if chord and card == "naap.bindu" and len(qs) == 1 and _end(world, naam):
            mid = float(world[chord]["maan"]["beech"])
            wide = round(2 * abs(mid - qs[0]), 10)
            return {"gap": wide} if wide and wide != float(world[chord]["maan"]["gap"]) else {}
        if chord and card in (*CHORDS, "naap.patti"):
            if len(qs) == 2 and qs[0] != qs[1]:
                return {"gap": round(abs(qs[1] - qs[0]), 10), "beech": round(sum(qs) / 2, 10)}
            many = WIDE.search(str(text)) if world[chord]["maan"]["gap"] or card == "naap.patti" else None        # a tangent has no width
            return {"gap": float(many.group(1) or many.group(2))} if many else {}
        if not chord and card in ("naap.khadi", "naap.bindu", "naap.nishan", "naap.gaadi") and len(qs) == 1:
            return {VALUE[card]: qs[0]}
        return {}
    return {}


def _end(world: dict, naam: str) -> bool:
    """A dot that is one end of its chord (its place follows the chord's gap)."""
    link = world[naam]["jod"].get("maan")
    return bool(link) and any(r[1] == "gap" for r in link["refs"])


def saaf(world: dict, rows: list, k: int, points: list) -> list:
    """What leaves as a new teaching point begins, or as the film comes back to this world: every thing that stands and that the
    point does not speak of, or lets in only later ("dikhna"). A curve and the scales stay; a road goes with its car."""
    n = int(rows[k]["n"])
    point = lambda i: points[i - 1] if 0 < i <= len(points) else ""
    if k and point(n) == point(int(rows[k - 1]["n"])) and int(rows[k - 1]["n"]) == n - 1:
        return []
    first: dict = {}
    for r in rows[k:]:
        if point(int(r["n"])) != point(n):
            break
        for p in r.get("pal") or []:
            first.setdefault(p.get("cheez"), p.get("kriya"))
    stands = {c for c, x in world.items() if x["maan"].get("dikhe") and x["card"]["id"] in CHORDS and first.get(c, "dikhna") == "dikhna"}
    going = [c for c, x in world.items() if x["maan"].get("dikhe") and x["card"]["id"] not in ("naap.graph", "naap.vakra", "naap.rekha")
             and (first.get(c, "dikhna") == "dikhna" and not (_refs(world, c) not in ("", c) and first.get(_refs(world, c), "dikhna") != "dikhna")
                  or _refs(world, c) in stands)]
    return going


LONG = 3


def purani(world: dict, rows: list, k: int) -> list:
    """What nobody has spoken of for a while and nobody will soon: a working or a bar left standing pulls the eye from what is said."""
    near = {p.get("cheez") for r in rows[max(0, k - 1):k + LONG + 1] for p in r.get("pal") or []}
    near |= {_refs(world, c) for c in near if c in world}
    return [c for c, x in world.items() if x["maan"].get("dikhe") and c not in near and _refs(world, c) not in near
            and x["card"]["id"] in ("naap.board", "naap.patti", "naap.tikona", "naap.jeeva", "naap.bhaag", "naap.dabba", "naap.tukde", "naap.leti") and k > 1]


def ek_hi(world: dict, row: dict, gaye: set) -> list:
    """One line stands on a graph at a time, unless the voice names two: the chord this line does not speak of goes when another
    is spoken of, and one that had left and came back only to be compared leaves again."""
    said = {_refs(world, p.get("cheez")) for p in row.get("pal") or [] if p.get("cheez") in world} - {""}
    said |= {p["cheez"] for p in row.get("pal") or [] if p.get("cheez") in world and world[p["cheez"]]["card"]["id"] in CHORDS}
    stand = [c for c, x in world.items() if x["card"]["id"] in CHORDS and x["maan"].get("dikhe") and c not in said]
    out = [c for c in stand if c in gaye or any(world[s]["par"] == world[c]["par"] for s in said if s in world)]
    # the chord that is about to turn into another one is spoken of, though not by its name
    turn = any(str(p.get("tak") or "") and _named(world, str(p.get("tak"))) == p.get("cheez") for p in row.get("pal") or [] if p.get("cheez") in world)
    out = [] if turn and len(stand) == 1 else out
    return out + [k for k in world if k not in out and world[k]["maan"].get("dikhe") and _refs(world, k) in out and world[k]["card"]["id"] != "naap.patti"]


AXIS = (("x axis", r"horizontal|baayein se daayein|time ka axis|time axis|daayein jaane"), ("y axis", r"vertical|neeche se upar|position ka axis|upar jaane"))


def ek_duniya(naam: str, things: list, rows: list, texts: list, soch_form: dict, model: dict | None, points: list = ()) -> dict:
    """One measuring world: {"vastu", "n": {line: entries}, "baaki": {line: [why]}}."""
    cheezein, whole_table = _things(soch_form, things), {}
    for x in cheezein:                                   # a table that comes empty opens box by box; one that stands already is full
        first = next((p.get("kriya") for r in rows for p in r.get("pal") or [] if p.get("cheez") == x["naam"]), "")
        if x.get("card") == "naap.talika":
            x["maan"] = dict(x["maan"])
            whole_table[x["naam"]] = [str(x["maan"].get(f"p{i}") or "") for i in range(1, int(x["maan"].get("panktiyan", 3)) + 1)]
            if first == "dikhna":
                x["maan"].update({f"p{i + 1}": "" for i in range(len(whole_table[x["naam"]]))})
    spec = soch_film.duniya(cheezein, model, [])
    world = vastu.things(spec)                          # it goes along with the lines only to read names and the last values
    owner = {x["naam"]: x.get("gati") or "" for x in cheezein}
    first_maan = {k: dict(x["maan"]) for k, x in world.items()}
    for k, v in whole_table.items():
        world[k]["poora"] = v
    baaki: dict = {}
    ready, hatao, gaye = [], {}, set()
    chords = {k: {p: float(x["maan"][p]) for p in ("gap", "beech")} for k, x in world.items() if x["card"]["id"] in CHORDS}
    for x in things:                                     # a bar that goes by itself still belongs to an interval
        world[x["naam"]]["saath"] = x.get("saath") if x.get("card") == "naap.patti" else ""
    whole = {k: dict(x["maan"]) for k, x in world.items() if x["card"]["id"] == "naap.graph"}
    for at_row, row in enumerate(rows):
        n, moments = int(row["n"]), []
        why = baaki.setdefault(n, [])
        gone = saaf(world, rows, at_row, list(points))
        gone += [k for k in ek_hi(world, row, gaye) if k not in gone]
        gone += [k for k in purani(world, rows, at_row) if k not in gone]
        lead = next((p.get("shabd") for p in row.get("pal") or [] if p.get("cheez") in world), "")
        for c in gone if lead else []:
            vastu.change(world, c, {"dikhe": 0})
        hatao[n] = (lead, gone if lead else [])
        for one in row.get("pal") or []:
            name, word, act = one.get("cheez"), one.get("shabd"), one.get("kriya")
            if name not in world:
                why.append(f"{word!r}: {name} is not among this world's things")
                continue
            whose = soch.malik(soch_form, one) or owner.get(name, "")
            words = bolta(one.get("dikhe"))
            for k, w in words:
                if k == "lamba":
                    why.append(f"{word!r}: {w!r} is too long for a big word ({len(w)} letters, at most {BADA}): put it on a board, or give its short form")
            words = [w for w in words if w[0] != "lamba"]
            card = world[name]["card"]["id"]
            if card == "naap.rekha" and act == "aana-jaana":       # what goes along a number line is the dot on it
                name = next((k for k, x in world.items() if x["par"] == name and x["card"]["id"] == "naap.bindu"), name)
                card = world[name]["card"]["id"]
            if card in ("naap.board", "naap.talika"):
                tak = _board(world[name], one, words) if card == "naap.board" else _khaane(world[name], one, texts[n - 1])
                if tak is None:
                    why.append(f"{word!r}: say in tak {'the very line that is written' if card == 'naap.board' else 'which box, row or column is meant'} on {name}, not {one.get('dikhe')!r}")
                    continue
                if card == "naap.board" and any(k == "kaato" for k, _ in words):
                    why.append(f"{word!r}: which line of {name} is crossed out is not said")
                words = [w for w in words if w[0] in ("bada",)]
                moments.append(dict({"shabd": word, "cheez": name, "kriya": "dikhna" if tak else act, "dekha": one.get("dikhe")}, **({"tak": tak} if tak else {})))
                vastu.change(world, name, dict(tak, dikhe=1))
                for k, w in words:
                    moments[-1].setdefault("likhna", []).append((k, w))
                continue
            tak = one.get("tak") if isinstance(one.get("tak"), dict) else hilao(world, name, one.get("tak"), model, whose)
            free = not _refs(world, name) and card in ("naap.bindu", "naap.gaadi", "naap.khadi")
            if tak == {} and free and act != "mitna" and len(set(_palon(one.get("dikhe")))) > 1:
                why.append(f"{word!r}: {name} is asked for at two moments at once ({one.get('dikhe')!r})")
                continue
            if tak == {} and free and act in ("dikhna", "chamakna", "bas dikhana"):       # "t = 0 par gola": where it is then
                at = next((v for v in (_asked(f"{m} s wali jagah", model, whose) for m in _palon(one.get("dikhe"))) if v is not None), None)
                scale = world[world[name]["par"]]["card"]["id"] if world[name]["par"] else ""
                tak = {VALUE[card]: at} if at is not None and scale == "naap.rekha" else kahi(world, name, [one.get("dikhe")])
            if tak == {} and act in ("dikhna", "naapna", "judna"):      # "Δt = 2 s" said as the bar comes: that is how wide it comes
                tak = kahi(world, name, [one.get("shabd"), one.get("dikhe")])
            if tak is None:
                why.append(f"{word!r}: {name} up to {one.get('tak')!r}: code cannot read how far")
                continue
            start = hilao(world, name, one.get("se"), model, whose) if one.get("se") and not isinstance(one.get("tak"), dict) else {}
            its = name if card in CHORDS else _refs(world, name) if card == "naap.bindu" and _end(world, name) else ""
            if its and not tak and act != "mitna" and not world[its]["maan"].get("dikhe") and \
                    any(abs(float(world[its]["maan"][k]) - v) > 1e-9 for k, v in chords[its].items()):
                tak = dict(chords[its])                  # a chord that comes back by its name is that chord again, not what it had shrunk to
            if world[name]["card"]["id"] == "naap.patti" and "gap" in tak and "lambai" not in world[name]["jod"] and world[world[name]["par"]]["card"]["id"] == "naap.graph":
                line = _refs(world, name)
                at = tak.get("beech", (world.get(line) or {"maan": {}})["maan"].get("beech", 0))
                own = [c for c in chords if c != line and abs(chords[c]["gap"] - tak["gap"]) < 1e-9 and abs(chords[c]["beech"] - at) < 1e-9]
                stands = next((c for c in chords if world[c]["maan"].get("dikhe") and (c == line or c not in own)), "")
                if stands and not own and any(abs(float(world[stands]["maan"][k]) - v) > 1e-9 for k, v in (("gap", tak["gap"]), ("beech", at))):
                    moments.append({"shabd": word, "cheez": stands, "kriya": "roop badalna", "tak": {"gap": tak["gap"], "beech": at}})
                    _follow(world, moments[-1:])
                tak = {"shuru": round(at - tak["gap"] / 2, 10), "lambai": tak["gap"]}
            becomes, came = tak.pop("ban", ""), tak.pop("aaya", "")
            if came:
                name = next((k for k, x in world.items() if k != came and x["card"]["id"] in CHORDS and x["maan"].get("dikhe")), "")
                becomes = came if name else ""
                name = name or came
            looks = tak.pop("par", "") if "zoom" in tak else ""      # what is gone nearer to
            if becomes:                                  # the chord turns into the tangent: it goes there, and the other stands in its place
                to = {k: world[becomes]["maan"][k] for k in ("gap", "beech")}
                chord = _refs(world, name)
                moments += [{"shabd": word, "cheez": chord, "kriya": "roop badalna", "tak": to}, {"shabd": word, "cheez": chord, "kriya": "mitna"},
                            {"shabd": word, "cheez": becomes, "kriya": "dikhna"}]
            else:
                back = _whole_again(world, name, tak, whole)
                if back:
                    moments.append({"shabd": word, "cheez": back, "kriya": "roop badalna", "tak": {"zoom": 1}})
                    vastu.change(world, back, {k: whole[back][k] for k in ("x_se", "x_tak", "x_kadam", "y_se", "y_tak", "y_kadam")})
                for par, maan in _nearer(world, name, tak):
                    moments.append({"shabd": word, "cheez": par, "kriya": "roop badalna", "tak": maan})
                    vastu.change(world, par, maan)
                if start and card == "naap.patti" and "gap" in start:
                    mid = start.get("beech", float((world.get(_refs(world, name)) or {"maan": {}})["maan"].get("beech", 0)))
                    start = {"shuru": round(mid - start["gap"] / 2, 10), "lambai": start["gap"]}
                if start and start != tak and not {"zoom", "ban", "aaya"} & set(start) and not world[name]["jod"]:
                    begin = sawaal._plain(texts[n - 1]).split()[0]      # where it starts is where it is as the line begins
                    moments.insert(0, {"shabd": begin if begin != sawaal._plain(word) else "", "cheez": name, "kriya": "dikhna", "tak": start})
                if "zoom" in tak:
                    par = world[looks or name]["par"] or name
                    if world.get(par, {}).get("card", {}).get("id") == "naap.graph":
                        for k, maan in soch_film.zoom(world, looks or name, float(tak["zoom"]), {k: dict(first_maan[k]) for k in world}):
                            vastu.change(world, k, maan)
                goes_to = _named(world, str(one.get("tak") or ""), but=name)       # what it goes to is seen
                if goes_to and world[goes_to]["card"]["id"] == "naap.nishan" and not world[goes_to]["maan"].get("dikhe"):
                    moments.append({"shabd": word, "cheez": goes_to, "kriya": "dikhna"})
                    vastu.change(world, goes_to, {"dikhe": 1})
                moments.append(dict({"shabd": word, "cheez": looks or name, "kriya": act, "dekha": one.get("dikhe")}, **({"tak": tak} if tak else {})))
            for k, w in words:
                if k == "card":
                    why.append(f"{word!r}: a card with {w!r} has no board in this world to stand on")
                elif k in ("bada", "likho", "kaato", "theek"):
                    moments[-1].setdefault("likhna", []).append((k, w))
            _follow(world, moments[-3:] if becomes else moments[-1:])
            seen = moments[-3:] if becomes else moments[-1:]
            for p in seen:
                if p["kriya"] == "mitna":
                    gaye.add(p["cheez"])
                elif p["kriya"] not in ("chamakna",):
                    gaye.discard(p["cheez"])
                vastu.change(world, p["cheez"], {"dikhe": 0 if p["kriya"] == "mitna" else 1})
                its = [k for k, x in world.items() if k != p["cheez"] and _refs(world, k) == p["cheez"] and x["card"]["id"] != "naap.patti"]
                for k in its if p["kriya"] == "mitna" else [k for k in its if world[k]["card"]["id"] == "naap.tikona"][:1] if p["kriya"] == "naapna" else []:
                    vastu.change(world, k, {"dikhe": 0 if p["kriya"] == "mitna" else 1})
            if card in CHORDS and act != "mitna":            # a chord named by its ends ("P₁P₂") has them named on it
                for c, x in world.items():
                    if x["card"]["id"] == "naap.bindu" and _end(world, c) and _refs(world, c) == (becomes or name) and not x["maan"].get("dikhe") \
                            and x["maan"].get("naam") and str(x["maan"]["naam"]) in texts[n - 1]:
                        moments.append({"shabd": word, "cheez": c, "kriya": "dikhna"})
                        vastu.change(world, c, {"dikhe": 1})
        for name, x in world.items():
            if x["card"]["id"] == "naap.talika" and x["maan"].get("dikhe") and x.get("row") and moments:
                left = [v for v in (float(q) for q, _ in soch.ank(texts[n - 1] + " ")) if not _likha_hai(x, v)]
                for v in left:
                    own = next((p for p in moments if any(abs(float(q) - v) < 1e-9 for q, _ in soch.ank(f"{p['shabd']} "))), moments[-1])
                    more = _khaane(x, {"shabd": f"{v:.10g}", "dikhe": "", "kriya": "dikhna"}, texts[n - 1])
                    if more and any(k[0] == "p" for k in more):
                        more = {k: w for k, w in more.items() if k[0] == "p"}
                        moments.append({"shabd": own["shabd"], "cheez": name, "kriya": "dikhna", "tak": more})
                        vastu.change(world, name, more)
        ready.append({"n": n, "hatao": hatao[n], "pal": moments, "maan": row.get("maan") or []})
    got, rok = soch_film.lines({}, spec, ready, texts)
    for row in ready:                                    # what is written: after the things have moved, on the same word
        n, mine = row["n"], got.setdefault(str(row["n"]), [])
        def axis(p):
            """The axis of a graph a moment means, as a place; "" for any other thing."""
            if world[p.get("cheez")]["card"]["id"] != "naap.graph":
                return ""
            return next((f": {a}" for a, how in AXIS if re.search(how, f"{p.get('shabd')} {p.get('dekha') or ''}", re.I)), "")
        for e in mine:                                   # a ring round the middle of a graph says nothing: the axis that is meant
            if e.get("chamke") and world[e["chamke"].split(":")[0]]["card"]["id"] == "naap.graph":
                p = next((p for p in row["pal"] if p["shabd"] == e.get("shabd") and p["cheez"] == e["chamke"]), {})
                e["chamke"] += axis(p) if p else ""
        for p in row["pal"]:
            for k, w in p.get("likhna") or []:
                if k == "bada":
                    mine.append({"bada": w[:24], "shabd": p["shabd"]})
                elif k == "kaato":
                    mine.append({"kaato": p["cheez"], "shabd": p["shabd"]})
                else:
                    mine.append({"likho": "✓" if k == "theek" else w[:40], "par": p["cheez"] + axis(p), "shabd": p["shabd"]})
    for said in rok:
        m = re.match(r"line (\d+): (.*)", said)
        if m:
            baaki.setdefault(int(m.group(1)), []).append(m.group(2))
    if model:
        for said in naap_aankh.jaanch(spec, {k: [e for e in v if e.get("badlo")] for k, v in got.items()}, ready, model, {k: v for k, v in owner.items() if v}):
            m = re.match(r"line (\d+): (.*)", said)
            baaki.setdefault(int(m.group(1)), []).append(m.group(2))
    for n, why in _bola(spec, got, ready, texts).items():
        baaki.setdefault(n, []).extend(why)
    for n, why in _bheed(spec, got, ready).items():
        baaki.setdefault(n, []).extend(why)
    return {"vastu": spec, "n": got, "baaki": {n: list(dict.fromkeys(w)) for n, w in baaki.items() if w}}


def _bola(spec: dict, got: dict, ready: list, texts: list) -> dict:
    """Lines whose voice says a quantity that nothing on the screen stands at (NIYAM F-0a, dikhaya = bola)."""
    world, out = vastu.things(spec), {}
    own = {k: str(x["maan"].get("naam") or "") for k, x in world.items()}
    for row in ready:
        n, before = row["n"], naap_aankh.khade(world)
        dots = {k for k, x in world.items() if x["maan"].get("dikhe")}        # a name goes when two dots meet; its dot was there
        for e in got.get(str(n)) or []:
            if e.get("badlo") and e.get("maan"):
                vastu.change(world, e["badlo"], e["maan"])
                dots |= {k for k, x in world.items() if x["maan"].get("dikhe")}
                before += naap_aankh.khade(world)        # what it passes on this line was seen too ("2 s se ghataakar 1 s")
        written = " ".join(str(e.get(k) or "") for e in got.get(str(n)) or [] for k in ("likho", "bada")) + " " + \
            " ".join(str(v) for x in world.values() if x["maan"].get("dikhe") for k, v in x["maan"].items() if re.fullmatch(r"p\d|naam", k))
        axes = any(world[p["cheez"]]["card"]["id"] in ("naap.graph", "naap.rekha") for p in row["pal"] if p["cheez"] in world)
        gone = [q for q in naap_aankh.bola_khada(world, texts[n - 1], axes, before) if q.split()[0] not in written]
        shown = written + " " + " ".join(g["text"] for k, x in world.items() if x["maan"].get("dikhe")
                                         for g in vastu.draw(x["card"], x["maan"], vastu._chain(world, x)[3]) if g["kind"] == "text")
        names = [t for t in dict.fromkeys(NAAM.findall(texts[n - 1])) if t not in shown and not any(own.get(k) == t for k in dots)]
        if names:                                        # "T₁ uska neeche-baayein hissa hai" over a line with no T₁ on it
            out.setdefault(n, []).append(f"the voice names {', '.join(names)} and it is written nowhere: give it as a dot with its naam, or a label")
        if gone:
            out[n] = out.get(n, []) + [f"the voice says {', '.join(gone)} and nothing on the screen stands there"]
    return out


def _follow(world: dict, moments: list) -> None:
    """The reading copy of the world goes where these moments take it."""
    for p in moments:
        tak = {k: v for k, v in (p.get("tak") or {}).items() if k != "zoom"}
        chord = _refs(world, p["cheez"]) or p["cheez"]
        for k, v in tak.items():
            at = p["cheez"] if k in world[p["cheez"]]["maan"] and k not in world[p["cheez"]]["jod"] else chord
            if k in world[at]["maan"] and k not in world[at]["jod"]:
                vastu.change(world, at, {k: v})


SUTR = re.compile(r"[=→÷×/²³ⁿ⁻√±]|\bd[xt]\b|lim\b")
BACHE = re.compile(r"(?i)\b(?:bach[aeo]|bachta|reh jaaye)\s+(?:sirf\s+)?(\S[^,;]*)")


def _likha(one: dict, words: list) -> str:
    """What a moment writes on a board: its ``tak`` (the line itself), "bache 2t", one card's or one pair of quotes' words, or the
    spoken word when it is a formula. "" when the form does not say it in so many words: a board is never written by guess
    ("kitaab mein band, teer aage" stood on one in the first try, 28 December 2026)."""
    tak, word, seen = str(one.get("tak") or "").strip(), str(one.get("shabd") or "").strip(), str(one.get("dikhe") or "")
    if tak:
        return tak
    if BACHE.search(seen):
        return BACHE.search(seen).group(1).strip()
    said = [w for k, w in words if k in ("card", "likho")]
    if len(said) > 1:
        return ""                                       # two pieces, and nothing says how they stand together
    if said and (SUTR.search(said[0]) or re.search(r"\d", said[0]) or re.search(r"(?i)\bcard\s*:", seen)) and "✕" not in seen:
        return said[0]
    return word if SUTR.search(word) or re.search(r"\d", word) else ""


def _board(thing: dict, one: dict, words: list) -> dict | None:
    """The board's next line filled and lit, the line that is spoken of lit, or {} when the board only comes; on a full board the
    first line goes. None when what it should say is not said."""
    maan = thing["maan"]
    many = int(maan["panktiyan"])
    have = [str(maan[f"p{i}"]) for i in range(1, many + 1) if str(maan[f"p{i}"])] if maan.get("dikhe") else []      # it comes back clean
    plain = lambda t: sawaal._plain(t).replace(" ", "")
    act, seen = one.get("kriya"), str(one.get("dikhe") or "")
    if act in ("chamakna", "bas dikhana", "naapna"):
        for t in [w for k, w in words if k == "likho"] + [one.get("shabd")]:
            at = next((i for i, h in enumerate(have) if t and plain(t) and plain(t) in plain(h)), -1)
            if at >= 0:
                return {"roshan_p": at + 1}
        return {"roshan_p": len(have)} if have else None
    line = _likha(one, words)[:90]
    if not line:
        return {} if re.search(r"(?i)\bkhaali\b", seen) or any(k == "bada" for k, _ in words) else None
    if act == "tootna":
        return None
    at = next((i for i, h in enumerate(have) if plain(h) == plain(line)), -1)
    if at >= 0:
        return {"roshan_p": at + 1}
    have = (have + [line])[-many:]
    return dict({f"p{i + 1}": have[i] if i < len(have) else "" for i in range(many)}, roshan_p=len(have))


KRAM = ("pehl", "doosr", "teesr", "chauth", "paanchv", "chhath", "saatv", "aathv")


def _kaunsa(text: str, what: str, last: int) -> int:
    """"teesri row", "saatva column", "aakhri khaana": which one, from 1; 0 when none is named."""
    if re.search(rf"(?i)\baakhri\s+(?:{what})", text):
        return last
    return next((i for i, k in enumerate(KRAM, 1) if re.search(rf"(?i)\b{k}\w*\s+(?:{what})", text)), 0)


def _likha_hai(thing: dict, v: float) -> bool:
    """The table already shows this number in the row that is being filled."""
    cells = [c.strip().replace("−", "-") for c in str(thing["maan"].get(f"p{thing.get('row')}") or "").split("|")]
    return any(re.fullmatch(r"-?\d+(?:\.\d+)?", c) and abs(float(c) - v) < 1e-9 for c in cells)


def _khaane(thing: dict, one: dict, line: str) -> dict | None:
    """The boxes of a table a moment speaks of. A number of its words fills its own box (the table's whole content was given with
    the things, and opens as the voice says it); a named column or row is lit. {} when the table only comes; None when
    nothing in the words says which box."""
    maan, text = thing["maan"], f"{one.get('shabd') or ''} {one.get('dikhe') or ''} {one.get('tak') or ''}"
    many = int(maan["panktiyan"])
    heads = [h.strip() for h in str(maan["naam"]).split("|")]
    full = thing.setdefault("poora", [str(maan[f"p{i}"]) for i in range(1, many + 1)])
    rows = [[c.strip() for c in r.split("|")] for r in full]
    row = _kaunsa(text, "row", many) or _kaunsa(line, "row", many) or thing.get("row", 0)
    seen = {i: [c.strip() for c in str(maan[f"p{i}"]).split("|")] for i in range(1, many + 1)}
    value = lambda c: float(c.replace("−", "-")) if re.fullmatch(r"[-−]?\d+(?:\.\d+)?", c) else None
    said, hit = [float(v) for v, _ in soch.ank(f"{one.get('shabd') or ''} {one.get('dikhe') or ''} ")], []
    for v in dict.fromkeys(said):
        for i in ([row] if row else []) + [i for i in range(1, many + 1) if i != row]:
            free = [k for k, c in enumerate(rows[i - 1]) if value(c) is not None and abs(value(c) - v) < 1e-9]
            free = [k for k in free if len(seen[i]) <= k or not seen[i][k]] or free
            if free and (i == row or not row or not hit):
                hit.append((i, free[0]))
                if not row or v == value(rows[i - 1][0]):
                    row = i
                break
    if hit:
        out = {}
        for i, k in hit:
            cells = (seen[i] + [""] * len(heads))[:len(heads)]
            cells[k] = rows[i - 1][k]
            seen[i] = cells
            out[f"p{i}"] = " | ".join(cells)
        thing["row"] = hit[-1][0]
        same = len({k for _, k in hit}) == 1 and len(hit) > 1
        return dict({k: v for k, v in out.items() if v != maan[k]}, roshan_p=0 if same else hit[-1][0], roshan_k=hit[-1][1] + 1 if len(hit) == 1 or same else 0)
    column = _kaunsa(text, "column|khaan", len(heads)) or next(
        (i + 1 for i, h in enumerate(heads) if h and re.search(rf"(?<!\w){re.escape(h)}(?:\s*\([^)]*\))?\s+(?:wal[aei]\s+)?(?:column|khaan)", text)), 0) or \
        next((i + 1 for i, h in enumerate(heads) if h and sawaal._plain(h) == sawaal._plain(str(one.get("shabd")).split("=")[0])), 0)
    named = _kaunsa(text, "row", many)
    if column or named:
        thing["row"] = named or thing.get("row", 0)
        return {"roshan_p": named, "roshan_k": column}
    return {} if one.get("kriya") == "dikhna" and re.search(r"(?i)\b(?:khaali|table)\b", text) else None


def _bheed(spec: dict, got: dict, ready: list) -> dict:
    """Words on words, or a thing out of the picture, as each line leaves the world. A name that is in the way of what the line
    speaks of goes until there is room again (P₁'s when Q₁ comes beside it); two things the line itself names are said."""
    world, out, names, away = vastu.things(spec), {}, {}, set()
    spoken = {str(r["n"]): {p["cheez"] for p in r["pal"]} for r in ready}
    for n in sorted(got, key=int):
        for e in got[n]:
            if e.get("badlo") and e.get("maan"):
                vastu.change(world, e["badlo"], e["maan"])
        first = next((e["shabd"] for e in got[n] if e.get("shabd")), "")
        def name(k, words):
            vastu.change(world, k, {"naam": words})
            mine = next((e for e in got[n] if e.get("badlo") == k), None)
            if mine:
                mine["maan"]["naam"] = words
            elif first:
                got[n].append({"badlo": k, "maan": {"naam": words}, "shabd": first})
        for k in sorted(away):                           # there may be room for it again
            if k in spoken.get(n, ()) or not world[k]["maan"].get("dikhe"):
                away.discard(k)
                name(k, names[k])
        for _ in range(8):
            pairs = [(a.split(":")[0], b.split(":")[0], f"{a} and {b} stand on each other") for a, b in vastu.crowded(world)]
            free = next((k for a, b, _ in pairs for k in (a, b) if k not in spoken.get(n, ()) and world[k]["maan"].get("naam")
                         and world[k]["card"]["id"] == "naap.bindu"), "")
            if not free:
                break
            names[free] = world[free]["maan"]["naam"]
            away.add(free)
            name(free, "")
        wrong = [w for _, _, w in pairs] + [f"{x} leaves the picture" for x in vastu.outside(world)]
        if wrong:
            out[int(n)] = wrong
    return out


def likho(soch_form: dict, tags: dict, texts: list, model: dict | None = None, points: list = ()) -> dict:
    """The film's fixed form for its measuring worlds: {"karo": bie.karo/1, "bane": [lines code wrote whole], "baaki":
    {line: [what is left for a maker]}, "naapne": how many lines stand in such worlds}."""
    where = {int(r["n"]): r.get("duniya") for r in tags.get("lines") or []}
    said = soch_form.get("saamaan") or {}
    karo, bane, baaki = {"schema": SCHEMA, "duniya": {}, "lines": {}}, [], {}
    measuring = [d["naam"] for d in tags.get("duniya") or [] if d.get("scale") == "abstract"]
    total = 0
    for name in measuring:
        rows = [r for r in soch_form.get("lines") or [] if where.get(int(r["n"])) == name]
        total += len(rows)
        if not rows:
            continue
        if not said.get(name):
            baaki.update({int(r["n"]): [f"{name}: its things are not listed (saamaan)"] for r in rows})
            continue
        got = ek_duniya(name, said[name], rows, texts, soch_form, model, points)
        karo["duniya"][name] = got["vastu"]
        baaki.update(got["baaki"])
        for r in rows:
            n = int(r["n"])
            karo["lines"][str(n)] = got["n"].get(str(n)) or []
            if n not in got["baaki"] and karo["lines"][str(n)]:
                bane.append(n)
            elif n not in got["baaki"]:
                baaki[n] = ["nothing happens on the screen"]
    return {"karo": karo, "bane": sorted(bane), "baaki": dict(sorted(baaki.items())), "naapne": total}
