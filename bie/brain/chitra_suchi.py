"""A heading's pictures, ordered once for all its films (31 December 2026).

Until now each film asked for its own: its maker read what its worlds must hold and wrote an order for each. The five films of one heading (11.7.2) stand in 21 worlds and use them 39 times: "Dukaan" is in all five, "Stroma ka
chakkar" too. Drawn film by film that is 39 pictures, the shop another shop each time. Here the worlds are gathered over the films of the heading, with everything any of them needs (``maang``), the writer is asked once for the
orders (``poochho``), they are drawn and their places read in the step that draws the games' pictures (``tools/vm_khel_tasveer.py``), and a film finds them there (``film_ke``).

Not ordered: a world that BIE's cards draw (it only measures or counts), a scene of the photo look (its plate is the manch's), and lines that a chain's game shows on its own world. No subject is known here."""
from __future__ import annotations

import re

from . import chitra_haalat, tasveer_karo
from .chhaya_film import APNI, Writer, actor, measuring, needs, norm

SCHEMA = "bie.chitra-suchi/1"
SABSE = 24                                       # pictures of one heading at the most
PEHCHAAN = re.compile(r"[^a-z0-9]+")
SHABD = re.compile(r"(?i)^(?:kam|zyada|phir|wapas)(?:\s+wali\s+taraf)?$|\bteer\b|\bnishaan\b|\b(?:soch|khayal|galatfahmi)\b")      # what stands in a form's list and is a word or a sign: BIE's own to draw

POOCHHO = """You are BIE's writer. The form of what is to be seen in the films of heading {title} is written. Below are the {kitne} worlds of it that need a picture, each with what the picture must hold (over all the films of the
heading: one picture serves them all). Write the order for each. An image model draws it from your words alone; BIE's code then moves things in it, lights them and writes every word. Open no other file.

HOW A PICTURE IS ORDERED
- English, 60 to 160 words, 16:9. What is seen, from where, the light; then where each name of its list stands, in percent of the width and height ("the shop's counter in the middle at 50 % across and 60 % down"), each clearly
  apart, whole and in view. A name that is hidden or left out cannot be shown later. A name that says what is done there is the place where it is done.
- The lowest quarter of the picture lies under the film's subtitles: no named thing or place has its middle lower than 74 % down; there the picture has only more of its plain ground.
- No text, letters, numbers, labels, arrows or logos in any picture. "holds" was made by code from the lines and may still name what a picture cannot hold: a count, a card, a cross, a word, a stage of a process that has no place of its
  own, a thing of another world that is only compared with this one. These are BIE's own: leave plain room for them where they belong and do not have them painted; name them in "bie_ke". So with every molecule, ion and electron that moves.
- One place, at one size, in one view. No inset, no magnifying circle, no split or framed second picture: a thing far smaller than the place (an enzyme in a photograph of a plant) is not painted; name it in "bie_ke".
- No gauge, dial, scale with a needle, or meter: a painted needle cannot move, and BIE draws its own, which does.
- What "acts" is cut out of the picture and moved, and BIE has no drawing of it: it is always painted, whole, by itself, with plain ground all round it, at the place where it is before it moves; nothing stands in front of it.
- What burns with a flame (a candle, a lamp, a burner, a splinter) is painted whole and NOT burning: a dark wick or tip, no flame, no glow, no smoke. BIE draws the flame: it is lit, grows small and goes out on the word.
- A world of molecules, membranes, organelles, cells: a photoreal structural-biology cutaway, each part in its true shape and its own colour, matte natural surfaces, soft light; never a model, a toy, a museum piece, glossy or simple
  shapes. A closer look into another world shows that one thing of it, large.
- An everyday place, a story, an analogy: the real thing at its real size in a real place, as a photograph ("photoreal photograph of ..."); what goes on inside a thing in an analogy may be cut open like a clean museum cutaway. People
  are generic, in plain everyday clothes of the place, never a real person's face.
- The same thing has the same colour and shape in every picture; the list of things says which.

THE THINGS, their true shape and colour:
{cheezein}
{bani}
THE WORLDS:
{duniya}

Write {work}/chitra.json: {{"pictures": [{{"world": "<the world, as written here>", "prompt": "<the order>", "kahan": {{"<a name of its list>": "<what it is in this picture and where, 4 to 12 English words>"}}, "bie_ke": ["<a name of its
list that is not painted>"]}}]}}, one for each world. Every name of its "holds" stands in one of the two, every name of its "acts" in "kahan", written as here. When a world cannot be a picture at all (it is only a table, a sum, beads that are counted, a sheet of
paper with writing), give {{"world": "...", "nahi": "<why, a few words>"}}. Then reply DONE."""
PHIR = """BIE's code read {work}/chitra.json and found this; correct the file, change nothing else, then reply DONE:
{problems}"""


NAHI_BANTI = ("kan", "anu", "abstract")           # the sizes of thing that no painter is asked for
JAGAH_NAHI = re.compile(r"(?i)[\d=+→✕?%]|\b(khaali|bhara|bhari|aadh[aie]|poora|chhoti|saal|din|ghante|minute|second|baad|aage|screen|molecule|label|board|dabba|panna)\b")      # a level, a time or a mark, and no place
INSAAN = re.compile(r"(?i)\b(man|woman|boy|girl|child|person|farmer|scientist|teacher|student|people|worker|aadmi|aurat|bachch\w*)\b")      # nobody is cut out and slid over a picture
SUKSHM = ("koshika", "kan", "anu")                # what no one sees with his eyes
YANTRA = re.compile(r"(?i)\b(?:ka|ki)\s+(?:\w+\s+)?(?:meter|paim[a]{1,2}n\w*|gauge|dial|thermometer)\b|^(?:meter|gauge|dial)\b")      # how much there is of a thing, on a needle: BIE's own, in the corner ("CO₂ ka meter", "Patti ka thermometer"); a thermometer by itself or a balance is a thing and is painted
BAHAR_KI = re.compile(r"(?i)\b(insets?|magnif(?:ication|ied|ying)\s+(?:\w+\s+)?(?:disc|circle|view|bubble|window|panel)|split[- ]screen|picture[- ]in[- ]picture|call-?outs?|dial\s+meters?|gauges?|meter\s+with\s+(?:a|one)\s+(?:\w+\s+)?needle)\b")      # what an order must not ask for (a stopwatch and a detective's glass are things, and are painted)
KOI_NAHI = ("kan", "anu", "koshika", "dharti", "antariksh", "abstract")      # the sizes of world in which nobody stands


def bina_tasveer(shadow: dict, lines: list, want: dict | None = None) -> Writer:
    """Code's own film of a form for which no picture is there yet: every name of its worlds has a place of some kind. For what is asked of it before the pictures: what it will need, and what will be read in it."""
    want = want or needs(shadow, lines)["worlds"]
    grid = lambda names: {n: [10 + (i * 37) % 80, 15 + (i * 23) % 65] for i, n in enumerate(names)}
    w = Writer(shadow, {"worlds": {k: {"picture": "p", "type": "cutaway", "at": grid(dict.fromkeys([*x["names"], *x["parts"]])), "clear": [[50, 8]]} for k, x in want.items()}}, lines)
    w.ghar_ke_shots = w.shots()
    return w


def sab_kuchh(shadow: dict, lines: list) -> dict:
    """What the worlds of a form need, read twice: once with no picture, as ``needs`` does, and once more as if every name of that first list had its place. A line asks for some things only then: that the purse of coins in the shop is to
    be a thing of its own, which can be taken and put, was asked for only once the picture was there, too late ("its road is drawn": 11.7.2, 31 December 2026)."""
    want = needs(shadow, lines)["worlds"]
    for _ in range(3):
        w = bina_tasveer(shadow, lines, want)
        more = {k: {key: [x for x in (w.wants.get(k) or {}).get(key) or [] if x and norm(x) not in {norm(y) for y in want[k][key]}] for key in ("names", "parts")} for k in want}
        if not any(x for row in more.values() for x in row.values()):
            break
        want = {k: {**x, **{key: [*x[key], *more[k][key]] for key in ("names", "parts")}} for k, x in want.items()}
    return want


def maang(films: dict, pal: dict | None = None) -> dict:
    """{world: {"films", "names", "parts", "people", "levels", "air", "flow", "dive_from", "turn_after", "jagah", "bol": some of its lines, "apna": the names that BIE draws itself}} over the films of a heading. ``films``: {film: (its chhaya with the lines that a game or the
    photo look shows moved to their own worlds, [{"roman"}])}. ``pal``: {film: {a line's number: the form's moments}} (``dhaara_shot.on_stage``): the coins and papers that go from place to place (``khep``) are BIE's own too: painted, they would lie
    there twice."""
    from . import khep
    out: dict = {}
    for film, (shadow, lines) in films.items():
        got = sab_kuchh(shadow, lines)
        own = {norm(x) for x in measuring(shadow)}
        rows = {norm(d.get("naam")): d for d in shadow.get("duniya") or []}
        for world, need in got.items():
            if norm(world) in own or str(world).startswith(APNI):
                continue
            to = next((w for w in out if norm(w) == norm(world)), world)
            row = out.setdefault(to, {"films": [], "names": [], "parts": [], "people": False, "levels": False, "air": False, "flow": "", "dive_from": "", "turn_after": "", "jagah": "", "bol": [], "apna": [], "_jagahen": []})
            row["films"].append(film)
            for key in ("names", "parts"):
                row[key] += [x for x in need.get(key) or [] if norm(x) not in {norm(y) for y in row[key]}]
            for key in ("people", "levels", "air", "flow", "dive_from", "turn_after"):
                row[key] = row[key] or need.get(key) or row[key]
            here = rows.get(norm(world)) or {}
            row["people"] = row["people"] and str(here.get("scale")) not in KOI_NAHI
            row["_jagahen"] += [norm(x) for x in here.get("jagahen") or []]
            things = {norm(t.get("naam")) for t in shadow.get("vastu_kosh") or [] if isinstance(t, dict) and str(t.get("scale")) not in NAHI_BANTI}
            chhoti = {norm(t.get("naam")) for t in shadow.get("vastu_kosh") or [] if isinstance(t, dict) and str(t.get("scale")) in SUKSHM} if str(here.get("scale")) in tasveer_karo.DIKHTI else set()
            row["_andekhi"] = row.get("_andekhi", set()) | (chhoti - {norm(x) for x in here.get("jagahen") or []})      # too small for this place: painted, it would need a second picture inside the first (enzymes in a round window over a flower pot, 11.10.4)
            row["_jagahen"] += [norm(c) for r in shadow.get("lines") or [] if norm(r.get("duniya")) == norm(world) for c in r.get("cheezein") or [] if norm(c) in things and norm(c) not in chhoti and norm(c) != norm(world) and not actor(c)]      # a thing that a line has in this place is painted here, though a closer look at it is a world of its own (the bell jars on Ingenhousz's table, 11.2: the order left them out, and two lines carried nothing)
            row["jagah"] = row["jagah"] or "; ".join(x for x in (", ".join(map(str, here.get("jagahen") or [])), str(here.get("cheezon_ki_jagah") or ""), str(here.get("misaal_ka_mel") or "")) if x)
            row["_pal"] = [*row.get("_pal", []), *(p for r in shadow.get("lines") or [] if norm(r.get("duniya")) == norm(world) for p in (pal or {}).get(film, {}).get(str(r.get("n"))) or [] if isinstance(p, dict))]
            row["_chhoti"] = row.get("_chhoti", set()) | {norm(t.get("naam")) for t in shadow.get("vastu_kosh") or [] if isinstance(t, dict) and (str(t.get("scale")) in NAHI_BANTI or INSAAN.search(str(t.get("asli_shakal") or "")))}
            row["_khep"] = [*row.get("_khep", []), *khep.apni(here, shadow.get("vastu_kosh") or [], [[{"n": n, "bol": "", "pal": (pal or {}).get(film, {}).get(str(n)) or []} for r in shadow.get("lines") or [] if norm(r.get("duniya")) == norm(world) for n in [int(r.get("n") or 0)]]])]
            row["bol"] += [str(lines[int(r["n"]) - 1]["roman"]) for r in shadow.get("lines") or [] if norm(r.get("duniya")) == norm(world) and 0 < int(r.get("n") or 0) <= len(lines)]
    for world, row in out.items():                                    # what code knows to be BIE's own: a molecule of its kit, a word, a sign, another world; a place the form itself names in this world is none of these
        pal_ke(row, row.pop("_pal", []), row.pop("_chhoti", set()))
        places, others = set(row.pop("_jagahen")), {norm(w) for w in out if w != world}
        going = {norm(x) for x in row.pop("_khep")} | row.pop("_andekhi", set())
        apna = lambda n: norm(n) in going or bool(YANTRA.search(str(n))) or str(n).startswith(APNI) or norm(n) not in places and (bool(actor(n)) or bool(SHABD.search(str(n))) or norm(n) in others)
        row["apna"] = list(dict.fromkeys(n for n in [*row["names"], *row["parts"]] if apna(n)))
        row["names"], row["parts"] = [n for n in row["names"] if not apna(n)], [n for n in row["parts"] if not apna(n)]
    return out


def khud(naam: str, dikhe: str) -> bool:
    """Is it the thing itself that goes, by the moment's words? "cork nali ke munh par baith jaaye" says so of the cork; "mitti ka paani jad mein chadhe" not of the root, nor "calendar ke panne palte" of the calendar."""
    low = norm(dikhe)
    return any(re.search(rf"(?<!\w){re.escape(w)}(?!\w)(?!\s+(?:mein|tak|se|par|ke|ki|ka|ko|aur)\b)", low) for w in norm(naam).split() if len(w) > 2)


def pal_ke(row: dict, pal: list, chhoti: set) -> None:
    """What the form's own moments ask of a world's picture, put into its ``row``: the places from which and to which something goes, by the form's names for them, and the painted things that are carried, taken away or put on (each a part that can be cut out). Until
    1 January 2027 only the way of the line's main happening was read: 11.1 had "kaagaz ki sataah" and "poori patti" in its moments and in no picture, and its experiment, which takes one thing away at a time, could take nothing away."""
    from . import pal_karo, tasveer_karo
    have = lambda text: any(set(norm(n).split()) <= set(norm(text).split()) for n in [*row["names"], *row["parts"]])
    for p in pal:
        naam, kriya, dikhe = str(p.get("cheez") or "").strip(), str(p.get("kriya") or ""), str(p.get("dikhe") or "")
        if kriya in (*pal_karo.CHALNA, "pakadna-chhodna", "mitna") and "✕" not in dikhe and "✕" not in naam:
            apni = bool(tasveer_karo.kya(naam, {}, {"naap": "roz"})[0]) or norm(naam) in chhoti or bool(re.search(r"(?i)\b(soch|label|teer|nishaan|dabba|board|graph)\b", naam)) or bool(pal_karo.JALTI.search(naam))
            if naam and not apni and khud(naam, dikhe) and norm(naam) not in {norm(x) for x in row["parts"]}:
                row["parts"].append(naam)
        for key in ("se", "tak") if kriya in (*pal_karo.CHALNA, "failna", "dhoondhna", "pakadna-chhodna") else ():
            text = " ".join(str(p.get(key) or "").split())
            if text and len(text.split()) <= 4 and len(text) <= 32 and not JAGAH_NAHI.search(text) and norm(text) != norm(naam) and not have(text):
                row["names"].append(text)


def pid(world: str, taken=()) -> str:
    """The picture's name for a world."""
    base = PEHCHAAN.sub("-", str(world).lower().translate(str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789"))).strip("-")[:30].strip("-") or "chitra"
    name, n = f"ghar-{base}", 0
    while name in taken:                                             # a letter, for "-2" is a picture's second state (``chitra_haalat``)
        n += 1
        name = f"ghar-{base}-{'bcdefghijklmnopqrstuvwxyz'[n - 1]}"
    return name


def poochho(want: dict, kosh: list, title: str, work, bani=()) -> str:
    """The question for the orders. ``bani``: what the things are made of, in words (``saancha.banavat.bolo``)."""
    used = " ".join(norm(x) for w in want.values() for x in [*w["names"], *w["parts"]])
    things = [t for t in kosh or [] if isinstance(t, dict) and norm(t.get("naam")) and norm(t["naam"]) in used]
    rows = []
    for world, w in want.items():
        more = [f"  holds: {', '.join(w['names']) or 'nothing by name'}"]
        for key, said in (("parts", "acts"), ("apna", "BIE draws itself, never painted"), ("flow", "goes on behind the lines"), ("dive_from", "is a closer look into"), ("jagah", "how it lies")):
            if w[key]:
                more.append(f"  {said}: {', '.join(w[key]) if isinstance(w[key], list) else w[key]}")
        if w["people"]:
            more.append("  its people speak: their faces are seen, mouths free")
        if w["levels"]:
            more.append("  two levels of water (or of what fills it) are to be seen")
        more.append(f"  some of its lines: {' / '.join(w['bol'][:4])}")
        rows.append(f"- {world}\n" + "\n".join(more))
    made = "\nWHAT THEY ARE MADE OF (from the book, checked; BIE holds the drawn picture to it). Every picture that shows one keeps this, and its order says so with each part's place:\n" + "\n".join(bani) + "\n" if bani else ""
    return POOCHHO.format(title=title, kitne=len(want), work=work, duniya="\n".join(rows), bani=made,
                          cheezein="\n".join(f"- {t['naam']}: {t.get('asli_shakal') or ''}" + (f"; colour {t['rang']}" if t.get("rang") else "") for t in things) or "- none")


NEECHE, NEECHE_TAK = re.compile(r"(?i)(\d+(?:\.\d+)?)\s*(?:%|percent)\s+down"), 76      # a potato at 80 % and the stroma at 83 % had their names, and what came to them, under the subtitle (11.7.2, 31 December 2026)


def upar_rakho(at: dict) -> dict:
    """The places of a picture with none lower than the subtitles begin: a potato whose middle lies under them is reached at its upper half, and its name can be read. (A way marked by several points stays as it is.)"""
    return {k: [v[0], min(float(v[1]), float(NEECHE_TAK))] if isinstance(v, list) and len(v) == 2 and not isinstance(v[0], (list, tuple)) else v for k, v in at.items()}


def parkho(got, want: dict) -> tuple:
    """({"schema", "pictures": [{"id", "world", "prompt", "films", "need", "bie_ke"}], "nahi": {world: why}}, [what is wrong in the answer]). ``need``: what the picture is to hold, each name with what it is there; ``bie_ke``: the names that
    are not painted (BIE draws them, or nothing of them can be seen)."""
    out, bad, seen = {"schema": SCHEMA, "pictures": [], "nahi": {}}, [], set()
    rows = got.get("pictures") if isinstance(got, dict) else None
    for row in rows if isinstance(rows, list) else []:
        world = next((w for w in want if isinstance(row, dict) and norm(w) == norm(row.get("world"))), None)
        if world is None:
            bad.append(f"{str(row.get('world') if isinstance(row, dict) else row)[:60]}: no world of the list")
            continue
        if world in seen:
            bad.append(f"{world}: ordered twice")
            continue
        seen.add(world)
        prompt = " ".join(str(row.get("prompt") or "").split())
        if row.get("nahi") and not prompt:
            out["nahi"][world] = str(row["nahi"])[:160]
            continue
        n = len(prompt.split())
        if not 25 <= n <= 320:
            bad.append(f"{world}: the order has {n} words; 60 to 160 are asked for")
            continue
        if m := next((m for m in BAHAR_KI.finditer(prompt) if not re.search(r"(?i)\b(no|without|never|not|nor|or)\s+(?:\w+,?\s+){0,6}$", prompt[max(0, m.start() - 60):m.start()])), None):
            bad.append(f"{world}: the order asks for {m.group(0)!r}: one place in one view, with no picture inside the picture and no gauge (BIE draws its own): take it out and name what it showed in \"bie_ke\"")
        said = {norm(k): " ".join(str(v).split())[:160] for k, v in (row.get("kahan") if isinstance(row.get("kahan"), dict) else {}).items()}
        apne = {norm(x) for x in row.get("bie_ke") or [] if isinstance(x, str)}
        asked = list(dict.fromkeys([*want[world]["names"], *want[world]["parts"]]))
        lost = [x for x in asked if norm(x) not in said and norm(x) not in apne]
        if lost:
            bad.append(f"{world}: in neither of its two lists: {', '.join(lost)}")
        low = [x for x in asked if (m := NEECHE.search(said.get(norm(x), ""))) and float(m[1]) > NEECHE_TAK]
        if low:
            bad.append(f"{world}: {', '.join(low)}: lower than {NEECHE_TAK} % down, where the subtitles lie: set higher, in \"kahan\" and in the order's words")
        unpainted = [x for x in want[world]["parts"] if norm(x) in apne]
        if unpainted:
            bad.append(f"{world}: {', '.join(unpainted)} acts, so it is painted: BIE has no drawing of it")
        if not any(said.get(norm(x)) for x in asked):
            bad.append(f"{world}: nothing of its list is in the picture")
            continue
        here = lambda names: [x for x in names if said.get(norm(x))]
        out["pictures"].append({"id": pid(world, {p["id"] for p in out["pictures"]}), "world": world, "prompt": prompt, "films": want[world]["films"], "bie_ke": [*(want[world].get("apna") or []), *[x for x in asked if not said.get(norm(x))]],
                                "need": {**{k: want[world][k] for k in ("people", "levels", "air", "flow", "dive_from", "turn_after")}, "names": here(want[world]["names"]), "parts": here(want[world]["parts"]),
                                         "kahan": {x: said[norm(x)] for x in here(asked)}}})
    bad += [f"{w}: not ordered" for w in want if w not in seen]
    return out, bad


TARAF = {"baayein": (16.0, None), "baayin": (16.0, None), "left": (16.0, None), "daayein": (84.0, None), "daayin": (84.0, None), "right": (84.0, None), "upar": (None, 26.0), "top": (None, 26.0), "neeche": (None, 72.0), "bottom": (None, 72.0),
         "beech": (50.0, None), "middle": (50.0, None), "centre": (50.0, None), "center": (50.0, None)}
KATAAR = re.compile(r"(?i)\b(?:baayein se daayein|left to right)\b")
CHHOTE = {"ka", "ke", "ki", "ko", "se", "aur", "mein", "par", "jagah", "wala", "wali", "wale", "the", "of", "and"}      # they name no place
SEATS = [(50.0, 50.0), (32.0, 40.0), (68.0, 40.0), (32.0, 64.0), (68.0, 64.0), (50.0, 28.0), (50.0, 74.0), (14.0, 28.0), (86.0, 28.0), (14.0, 74.0), (86.0, 74.0), (14.0, 50.0), (86.0, 50.0)]      # where a thing with no place of its own is put, the best first


def _shabd(text) -> set:
    return {w for w in re.findall(r"[^\W_]+", norm(text)) if w not in CHHOTE and (len(w) > 1 or w.isdigit())}


def _mile(a: set, b: set) -> int:
    """How many words of ``a`` stand in ``b``; a plural is its own word (maala, maalaayein)."""
    return sum(any(x == y or len(x) > 3 and len(y) > 3 and (x.startswith(y) or y.startswith(x)) for y in b) for x in a)


def zameen(world: dict, need: dict) -> dict:
    """The map of a world that is all BIE's own (beads that are counted, one molecule seen close): no picture is asked for it, and its places are read from the form's own words on how it lies ("Baayein RuBP ki maalaayein, upar se CO₂ ke moti
    aate; ... daayein neeche bahar ka dabba"). ``world``: the form's row; ``need``: what the film wants of it. A name whose place is not told takes a free seat; one that a place is called by ("CO₂", "CO₂ ka moti") stands in it."""
    places, how = [str(x) for x in world.get("jagahen") or []], str(world.get("cheezon_ki_jagah") or "")
    told, at, row = [c for c in re.split(r"[;,.\n]", how) if c.strip()], {}, bool(KATAAR.search(how))
    side = lambda c: ([TARAF[w][0] for w in _shabd(c) if w in TARAF and TARAF[w][0] is not None] or [None], [TARAF[w][1] for w in _shabd(c) if w in TARAF and TARAF[w][1] is not None] or [None])
    here: dict = {}
    for name in places:
        best = max(told, key=lambda c: _mile(_shabd(name), _shabd(c)), default="")
        (x, *_), (y, *_) = side(best) if _mile(_shabd(name), _shabd(best)) else ([None], [None])
        if x is not None or y is not None:
            here.setdefault((x if x is not None else 50.0, y if y is not None else 50.0), []).append(name)
    if row:                                                          # "from left to right": its places stand in a row, in the order they are listed
        at = {n: [round(14 + 72 * (i + .5) / len(places), 1), 50.0] for i, n in enumerate(places)}
    else:
        for (x, y), names in here.items():                           # those of one side stand one under the other, those of the middle side by side
            for i, n in enumerate(names):
                off = (i - (len(names) - 1) / 2) * 24
                at[n] = [x, round(min(80.0, max(18.0, y + off)), 1)] if x != 50.0 else [round(x + off, 1), y]
    free = lambda: max(enumerate(SEATS), key=lambda s: (min(min(((s[1][0] - p[0]) ** 2 + ((s[1][1] - p[1]) * .56) ** 2) ** .5 for p in at.values()) if at else 99.0, 15.0), -s[0]))[1]
    for name in [*places, *(need.get("names") or []), *(need.get("parts") or [])]:
        if norm(name) in {norm(k) for k in at} or len(at) >= len(SEATS):
            continue
        same = max((p for p in at if p in places), key=lambda p: _mile(_shabd(name), _shabd(p)), default="")
        at[name] = list(at[same]) if same and _mile(_shabd(name), _shabd(same)) else list(free())
    return {"type": "cutaway", "at": at, "clear": [[50, 8], [50, 88]]}


def zameen_ki_tasveer() -> bytes:
    """The plain ground itself: a soft light in its middle, no thing on it."""
    import io
    from PIL import Image
    glow = Image.radial_gradient("L").resize((1600, 900))             # 0 in the middle, 255 at the corners
    out = io.BytesIO()
    Image.composite(Image.new("RGB", (1600, 900), (214, 208, 192)), Image.new("RGB", (1600, 900), (244, 240, 228)), glow).save(out, "PNG")
    return out.getvalue()


def film_ke(suchi: dict, maps: dict, shots: list, wants: dict, duniya=(), zinda=(), film: str = "") -> dict:
    """What a film takes of its heading's pictures: {"pictures": pictures.json's, "shots": {shot: picture}, "worlds": the maps of its worlds, "baaki": {world: why it is still to be asked for}, "flips": {a shot's line: the states it shows}}. ``shots``: shots.json; ``wants``: needs.json.
    ``film``: its name in the heading, by which the states of a picture (``chitra_haalat``) are told for it.

    ``duniya``: the form's worlds; one that the order said cannot be a picture (``nahi``: beads on a counter, one molecule's atoms) stands on a plain ground that code makes (``zameen``), and nobody is asked. ``zinda``: the film's living worlds
    [{"id", "ghar", "world"}] (``dhaara_shot``): a line of the very place that the living world cannot show stands on the living world's own picture, never on another painting of the same place."""
    by = {norm(p["world"]): p for p in (suchi or {}).get("pictures") or []}
    laid = {norm(k): v for k, v in ((maps or {}).get("worlds") or {}).items()}
    bina, rows, homes = {norm(w) for w in (suchi or {}).get("nahi") or {}}, {norm(d.get("naam")): d for d in duniya or []}, {norm(k["ghar"]): k for k in zinda or [] if k.get("ghar") and (k.get("world") or {}).get("at")}
    out = {"pictures": [], "shots": {}, "worlds": {}, "baaki": {}, "flips": {}}

    def rakho(world, there, picture):
        out["worlds"][world] = there
        out["pictures"].append(picture)
        out["shots"].update({s["id"]: picture["id"] for s in shots if norm(s.get("world")) == norm(world) and not s.get("same_as")})
    ghar = {w: {"naam": [s.get("naam") for s in by[norm(w)].get("haalat") or []], "hain": [1, *(int(s["k"]) for s in laid[norm(w)].get("haalat") or [])], "kab": by[norm(w)].get("kab") or {}, "at": list(laid[norm(w)].get("at") or {})}
            for w in wants if (by.get(norm(w)) or {}).get("haalat") and (laid.get(norm(w)) or {}).get("haalat")}
    saath = chitra_haalat.saath_ke(ghar, film, shots)
    for world, need in wants.items():
        need = {**need, **{k: [n for n in need.get(k) or [] if not str(n).startswith(APNI)] for k in ("names", "parts")}}      # another of BIE's own worlds, named as the place a thing comes from, is on no picture
        p, there, home = by.get(norm(world)), laid.get(norm(world)), homes.get(norm(world))
        names, taken = [*(need.get("names") or []), *(need.get("parts") or [])], {x["id"] for x in out["pictures"]} | {x["id"] for x in by.values()}
        if home and all(norm(n) in {norm(x) for x in home["world"]["at"]} or actor(n) or SHABD.search(str(n)) or norm(n) in (set(rows) | {norm(w) for w in wants}) - {norm(world)} for n in names):
            new = pid(world, taken)
            rakho(world, {"picture": new, "type": "cutaway", "at": dict(home["world"]["at"]), "clear": [[50, 8], [90, 90]]}, {"id": new, "prompt": "The living world's own picture; none is asked for.", "grid": False, "se": home["id"]})
            continue
        if not p and norm(world) in bina and norm(world) in rows:
            new = pid(world, taken)
            rakho(world, {"picture": new, **zameen(rows[norm(world)], need)}, {"id": new, "prompt": "A plain ground, made by BIE's code; no picture is asked for.", "grid": False, "kori": True})
            continue
        if not p or not there:
            out["baaki"][world] = "it was not ordered with the heading" if not p else "its picture was not drawn, or its places were not found"
            continue
        lost = [n for n in need.get("names") or [] if norm(n) not in {norm(x) for x in [*(there.get("at") or {}), *(p.get("bie_ke") or [])]}]
        if lost:                                                     # a name of a later form
            out["baaki"][world] = "its picture was not asked for " + ", ".join(lost)[:120]
            continue
        told = {k: str(s.get("hai") or "") for k, s in chitra_haalat.sab(p)}
        states = {int(s["k"]): s for s in there.get("haalat") or [] if not chitra_haalat.na_bane(told.get(int(s["k"]), ""), str(p.get("prompt") or ""))}      # one that is not true in this picture is shown by nobody, though an earlier run drew it
        ways, opens = chitra_haalat.flips(p["id"], {film: {**saath.get(world, {}), **{int(n): way for n, way in ((p.get("kab") or {}).get(film) or {}).items()}}}, film, shots, world, states)
        there = {k: v for k, v in there.items() if k not in ("haalat", "raah")}
        if not ways:
            rakho(world, there, {"id": p["id"], "prompt": p["prompt"], "grid": False})
            continue
        there = {**there, "picture": chitra_haalat.naam(p["id"], 1), "haalat_at": {chitra_haalat.naam(p["id"], k): {"at": upar_rakho(s.get("at") or {})} for k, s in states.items()}}
        there["haalat_naam"] = {chitra_haalat.naam(p["id"], k): str(s.get("naam") or "") for k, s in chitra_haalat.sab(p) if k == 1 or k in states}      # what each is called: a sentence of the notes that says it is read over it
        half = [r for r in laid[norm(world)].get("raah") or [] if int(r["se"]) in {1, *states} and int(r["tak"]) in {1, *states}]
        works = {chitra_haalat.naam(p["id"], k): n for k, s in chitra_haalat.sab(p) if k in states and (n := chitra_haalat.baar(s, str(p.get("prompt") or ""))) > 1}
        there.update({**({"haalat_raah": {f"{chitra_haalat.naam(p['id'], r['se'])}|{chitra_haalat.naam(p['id'], r['tak'])}": chitra_haalat.raah_ke(r) if r.get("aur") else r["naam"] for r in half}} if half else {}), **({"haalat_ghul": melts} if (melts := [[chitra_haalat.raah_ke(r)[-1], chitra_haalat.naam(p["id"], r["tak"])] for r in half if r.get("ghul")]) else {}), **({"haalat_baar": works} if works else {})})
        for k, s in chitra_haalat.sab(p):                          # in this state nothing goes on behind the lines
            if s.get("ruka") and (k == 1 or k in states):
                there["haalat_at"].setdefault(chitra_haalat.naam(p["id"], k), {"at": {}})["ruka"] = 1
        rakho(world, there, {"id": p["id"], "prompt": p["prompt"], "grid": False, "haalat": [1, *sorted(states)], **({"raah": [x for r in half for x in chitra_haalat.raah_ke(r)]} if half else {})})
        out["shots"].update({s: name for s, name in opens.items() if s in out["shots"]})
        out["flips"].update(ways)
    return out
