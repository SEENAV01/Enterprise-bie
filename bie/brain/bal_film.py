"""A film's world run by forces, asked for in the line form (1 January 2027, works 6 and 7 of docs/roadmap/MISSION.md).

``bal`` has worked out how things move since 28 December and ``bal_drishya`` lays such a run out with its arrows, bars and ways, but no form
could ask for either: a throw, a stone on a string, a block on a slope, an α-particle before a nucleus had to be typed as curves or painted.
The form of a film (``soch-<film>.json``) may now hold, for a world of scale "abstract", the run itself in place of a list of things:

    "bal": {"<the world's name>": {"model": {bie.bal/1}, "dikhao": {...}}}

``dikhao`` is ``bal_drishya``'s, and each arrow, way and bar carries ``kosh``: the name the lines call it by. A line then only says when it is:
"tak": "t = 1.5 s", or an event of the run in words ("sabse upar", "zameen par", "rassi toot-te hi", "ant"). Code runs the one clock there, and
the thing, its arrows, its way and its bars are all of that moment. What a line has not spoken of yet is not there; no number is typed.
No AI is asked here and nothing knows a subject or an example.
"""
from __future__ import annotations

import re

from . import bal_drishya, manch, vastu, zameen
from .saancha import bal

GHADI = bal_drishya.GHADI
PAL = re.compile(r"(?i)\bt\s*=\s*(\d+(?:\.\d+)?)|(?<![\d.])(\d+(?:\.\d+)?)\s*(?:s\b|sec|second)")
# the words for an event, and the events of a run they can mean (``bal``'s own names)
GHATNA = (("toota", r"toot|phat|burst|explo|bikhar"), ("kati", r"kat(?:i|te|a|ne)\b|rassi\s+toot|chhoo?t\s+ja|haath\s+se\s+chhoot"), ("mudi", r"sabse\s+(?:upar|oonch|unch|neeche|door)|\bchoti\b|\btop\b|highest|peak|mud(?:ti|ta|te|ne)|palat"),
          ("laga", r"zameen|takra|girte\s+hi|\bgir\b|\blag(?:te|i|a)\b|hit\b|land|collision|chhoo?ti\b"), ("uchhla", r"uchhal|uchhla|bounce"), ("ruka", r"\bruk|tham|stop"), ("phisla", r"phisal|phisla|slip"), ("kasi", r"\bkas(?:i|ti|te)|tani|taut"))
SHURU, ANT = re.compile(r"(?i)\b(?:shuru|start|pehle\s+pal|t₀)\b"), re.compile(r"(?i)\b(?:ant|aakhir|end|poora\s+(?:raasta|safar)|akhir)\b")
GAYA = ("mitna", "hatna", "chhupna")
CHAMAK = ("chamakna", "bas dikhana")
CHALE = re.compile(r"(?i)\b(?:chal|ud|gir|ghoom|ja(?:ti|ta|te|aye|aaye)|badh|uth|phisal|aage|neeche|upar|takra|dikhe)")


def padho(spec: dict) -> dict:
    """One world of the form, run and laid out: {"run", "vastu", "naam": {the name a line uses: [the things it means]}, "chhupe": {a thing: what opens it}}."""
    model, asked = dict({"schema": bal.SCHEMA}, **(spec.get("model") or {})), dict(spec.get("dikhao") or {})
    wrong = bal.jaanch(model)
    if wrong:
        raise bal.Galat("; ".join(map(str, wrong[:4])))
    cheez, arrows, ways, bars = ({k: dict(v or {}) for k, v in (asked.get("cheez") or {}).items()}, [dict(q) for q in asked.get("teer") or []], asked.get("raah") or [], dict(asked.get("khambe") or {}))
    names: dict = {i: [i] for i, x in model["cheezein"].items() if not x.get("thos")}
    for i, x in cheez.items():
        if x.get("kosh"):
            names[str(x["kosh"])] = [i]
    for q in arrows:
        own = f"{q.get('kiska')} {q.get('kya')} {q.get('kaunsa') or ''}".strip()
        kosh, parts = str(q.pop("kosh", "") or own), q.get("hisse")
        names[kosh] = [own]
        if parts:
            names.update({str((parts if isinstance(parts, dict) else {}).get(d) or f"{kosh} {d}"): [f"{own} {d}"] for d in "xy"})
            q["hisse"] = True
    if isinstance(ways, dict):
        names.update({str(v): [f"{k} ka raasta"] for k, v in ways.items() if v})
        ways = list(ways)
    names.update({f"{k} ka raasta": [f"{k} ka raasta"] for k in ways})
    if bars:
        names[str(bars.pop("kosh", "") or "Khambe")] = ["Khambe"]
    laid = bal_drishya.drishya(model, {**{k: v for k, v in asked.items() if k not in ("cheez", "teer", "raah", "khambe")}, "cheez": {k: {a: b for a, b in v.items() if a != "kosh"} for k, v in cheez.items()}, "teer": arrows, "raah": ways,
                                       **({"khambe": bars} if bars else {})}, str(spec.get("tasveer") or "neela"))
    field = next(x for x in laid["cheezein"] if x["card"] == "naap.maidan")
    if spec.get("jagah") in manch.JAGAH_PLATE and field["maan"].get("zameen"):      # it happens somewhere: that place stands behind it to its own scale, and its ground is the real one
        field["maan"]["zameen"] = 0
        laid["cheezein"].insert(laid["cheezein"].index(field) + 1, zameen.maidan_ki(field, spec["jagah"]))
        for x in laid["cheezein"]:                       # and a ball or a car there is a real one
            said = f"{x['naam']} {(cheez.get(x['naam']) or {}).get('naam', '')} {(cheez.get(x['naam']) or {}).get('kosh', '')}"
            kind = next((k for k in ("ball", "car", "bus", "cycle") if manch.KINDS[k]["words"].search(said)), "") if x["card"] == "naap.gola" else ""
            if kind and x["maan"].get("roop") == (0 if kind == "ball" else 2):
                x["maan"].update(asli=f"mover:{manch.KINDS[kind]['looks'][0][0]}", asli_uncha=zameen.UNCHA[kind])
    there = {x["naam"] for x in laid["cheezein"]}
    names = {k: [x for x in v if x in there] for k, v in names.items()}
    later = {x for k, v in names.items() for x in v if x not in model["cheezein"]}
    likha = {}                                           # the row that writes an arrow's number, and whose it is (``bal_drishya._teer``: "<the whole arrow> <its word>")
    for x in laid["cheezein"]:
        if x["card"] == "naap.teer" and x["naam"] in later:
            whole = x["naam"][:-2] if x["naam"][-2:] in (" x", " y") and x["naam"][:-2] in later | {n for v in names.values() for n in v} else x["naam"]
            likha[f"{whole} {x['maan'].get('naam', '')}"] = x["naam"]
    doors = {}
    for x in laid["cheezein"]:                           # what no line has spoken of yet is not there
        own = x["naam"] if x["naam"] in later else likha.get(x["naam"])
        if not own:
            continue
        doors.setdefault(own, []).append(x["naam"])
        if "dikhe" in (x.get("jod") or {}):              # it also comes and goes with its force: both must hold
            door = f"Parda {own}"
            x["jod"] = dict(x["jod"], dikhe=f"({x['jod']['dikhe']}) * {{{door}.maan}}")
            doors[own] = [n for n in doors[own] if n != x["naam"]] + ([door] if door not in doors[own] else [])
        else:
            x["maan"] = dict(x.get("maan") or {}, dikhe=0)
    laid["cheezein"] += [{"naam": d, "card": "naap.ank", "x": 50, "y": 50, "maan": {"maan": 0, "dikhe": 0, "naam": ""}} for d in dict.fromkeys(d for v in doors.values() for d in v if d.startswith("Parda "))]
    order = [x["naam"] for x in laid["cheezein"]]
    laid["cheezein"].sort(key=lambda x: (not x["naam"].startswith("Parda "), order.index(x["naam"])))
    return {"run": bal.chalao(model), "model": model, "vastu": laid, "naam": names, "darwaze": doors}


def kab(text: str, got: dict, kiska: str = "", ab: float = 0.0) -> float | None:
    """The moment that words name, in seconds of the run: a time, or the next such event after now (``ab``) of that thing (of any, when it has none)."""
    text, T = str(text or ""), float(got["model"]["T"])
    said = PAL.search(text)
    if said:
        t = float(said[1] or said[2])
        return t if t <= T + 1e-9 else None
    if SHURU.search(text):
        return 0.0
    for kya, words in GHATNA:
        if re.search(rf"(?i)(?:{words})", text):
            hits = [g for g in got["run"].ghatna if g["kya"] == kya]
            mine = [g for g in hits if g["kise"] == kiska] or hits
            after = [g["t"] for g in mine if g["t"] > ab + 1e-6]
            if mine:
                return float(after[0] if after else mine[0]["t"])
    return T if ANT.search(text) else None


def _lines(rows: list, got: dict) -> tuple:
    """({line: entries}, {line: [what code could not read]})."""
    from . import soch_karo
    out, baaki, ab, shown = {}, {}, 0.0, set()
    things = {x["naam"]: x for x in got["vastu"]["cheezein"]}
    names = {str(k).strip().lower(): v for k, v in got["naam"].items()}
    for r in rows:
        n, mine, why = int(r["n"]), [], []
        for p in r.get("pal") or []:
            word, kriya, want = str(p.get("shabd") or ""), str(p.get("kriya") or ""), str(p.get("cheez") or "").strip()
            whose = names.get(want.lower())
            clock = want.lower() in (GHADI.lower(), "clock", "stopwatch", "ghadi")
            if whose is None and not clock:
                why.append(f"'{word}': {want} is not in this world's run (its things, and what dikhao names: {', '.join(got['naam'])})")
                continue
            for one in whose or []:
                doors = got["darwaze"].get(one)
                if not doors:
                    continue
                if kriya in GAYA:
                    mine += [{"badlo": d, "maan": {"maan" if d.startswith("Parda ") else "dikhe": 0}, "shabd": word} for d in doors if one in shown]
                    shown.discard(one)
                elif one not in shown:
                    mine += [{"badlo": d, "maan": {"maan" if d.startswith("Parda ") else "dikhe": 1}, "shabd": word, **({"jhat": 1} if d.startswith("Parda ") else {})} for d in doors]
                    shown.add(one)
                elif "roshan" in vastu.cards()[things[one]["card"]]["maan"] and kriya in CHAMAK:
                    mine.append({"chamke": one, "shabd": word})
            if kriya in GAYA:
                continue
            tak = p.get("tak") or ""
            to = kab(tak, got, (whose or [""])[0].split(" ")[0], ab) if str(tak).strip() else None
            if to is None and str(tak).strip():
                why.append(f"'{word}': code finds no moment of this run in {str(tak)!r} (say a time up to {got['model']['T']:g} s, or what happens: {', '.join(sorted({g['kya'] for g in got['run'].ghatna})) or 'nothing'})")
            elif to is None and whose and whose[0] in got["model"]["cheezein"] and kriya not in CHAMAK and not any(w in kriya for w in ("dikh", "aa", "ubhar")) and CHALE.search(kriya + " " + str(p.get("dikhe") or "")):
                why.append(f"'{word}': {want} moves, and nothing says till when (tak)")
            if p.get("se") and (start := kab(p["se"], got, (whose or [""])[0].split(" ")[0], 0.0)) is not None and abs(start - ab) > 1e-6:
                mine.append({"badlo": GHADI, "maan": {"pal": round(start, 6)}, "shabd": word, "jhat": 1})      # seen again from an earlier moment
                ab = start
            if to is not None and abs(to - ab) > 1e-9:
                if to < ab:                              # the clock goes back at once, never backwards through the motion
                    mine.append({"badlo": GHADI, "maan": {"pal": 0.0}, "shabd": word, "jhat": 1})
                if to > 0:
                    mine.append({"badlo": GHADI, "maan": {"pal": round(to, 6)}, "shabd": word})
                ab = to
            elif to is None and whose and whose[0] in got["model"]["cheezein"] and not any(e.get("shabd") == word for e in mine):
                mine.append({"chamke": whose[0], "shabd": word})
            shows = str(p.get("dikhe") or "")
            mine += [{"bada": w, "shabd": word} if how == "bada" else {"likho": w, "par": (whose or [GHADI])[0], "shabd": word} for how, w in soch_karo_words(shows, soch_karo)]
        if mine:
            out[str(n)] = mine
        if why or not mine:
            baaki[n] = why or ["nothing happens on the screen"]
    return out, baaki


def soch_karo_words(shows: str, soch_karo) -> list:
    """The big word and the label that a moment asks to be written."""
    big, label = soch_karo.BIG.search(shows), soch_karo.LABEL.search(shows)
    return ([("bada", big.group(1).strip()[:soch_karo.BADA])] if big else []) + ([("likho", label.group(1).strip())] if label and not big else [])


def ek_duniya(spec: dict, rows: list) -> dict:
    """One world run by forces: {"vastu", "n": {line: entries}, "baaki": {line: [why]}}, as ``soch_karo.ek_duniya`` gives a measuring one."""
    got = padho(spec)
    lines, baaki = _lines(rows, got)
    return {"vastu": got["vastu"], "n": lines, "baaki": baaki}


def kosh_naam(spec: dict) -> dict:
    """{a name the lines may use: what it is}, as the form's ``dikhao`` gives them, for the heading's list of things."""
    d, out = (spec or {}).get("dikhao") or {}, {}
    for x in (d.get("cheez") or {}).values():
        out[str(x.get("kosh") or "")] = "a thing that forces move"
    for q in d.get("teer") or []:
        out[str(q.get("kosh") or "")] = vastu.cards()["naap.teer"]["kya"].split(":")[0]
        out.update({str(v): "a part of an arrow" for v in (q["hisse"].values() if isinstance(q.get("hisse"), dict) else ())})
    out.update({str(v): vastu.cards()["naap.raasta"]["kya"].split(",")[0] for v in (d["raah"].values() if isinstance(d.get("raah"), dict) else ())})
    out[str((d.get("khambe") or {}).get("kosh") or "")] = "bars beside each other"
    out.pop("", None)
    return out


def problems(soch_form: dict, tags: dict) -> list:
    """What is missing or wrong in the runs a film's form gives: a run that cannot be true, a world no line stands in, a name or a moment code cannot find."""
    said = soch_form.get("bal")
    if not said:
        return []
    if not isinstance(said, dict):
        return ["bal: an object with the run of each world that forces move"]
    where = {int(r.get("n") or 0): str(r.get("duniya") or "") for r in tags.get("lines") or []}
    out = []
    for world, spec in said.items():
        rows = [r for r in soch_form.get("lines") or [] if where.get(int(r.get("n") or 0)) == world]
        if not rows:
            out.append(f"bal: {world}: no line stands in this world")
            continue
        try:
            got = ek_duniya(spec if isinstance(spec, dict) else {}, rows)
            now = vastu.things(got["vastu"])
            out += [f"bal: {world}: {x} leaves the picture" for x in vastu.outside(now)]
        except (bal.Galat, vastu.VastuError, KeyError, TypeError, ValueError, AttributeError) as exc:
            out.append(f"bal: {world}: {exc}")
            continue
        out += [f"line {n}: {w}" for n, why in got["baaki"].items() for w in why]
    return out


TASK = """
WHAT FORCES MOVE. A throw, a fall, a stone on a string, a block on a slope, a collision, a cart that is pushed, a particle before a charge: you do
not draw its way and work out no number. Give the run itself, and BIE finds the whole motion by Newton's laws and shows it: put "bal" in that
film's soch file, {"<the world's name>": {"jagah": "maidan" (an open playground) | "mez" (a laboratory's table) | "sadak" (a road) | "" (no ground: space, an
atom), "model": {...}, "dikhao": {...}}}; that world (scale "abstract") then has no saamaan.
model (SI units, x to the right, y up): "T" (how many seconds it runs), "kahan_se" (the frame, in words: "zameen"), "cheezein": {id: {"mass",
"jagah": [x, y], "chaal": [vx, vy], "r" (its size, m)}; {"thos": true} for what never moves (the ground, a nucleus)}, "bal": [{"id", "kism", "kisne" (who
pushes), "kispar" (on whom), ...}]: "vazan" with "g": [0, -9.8]; "dhakka" with "f": [x, y] and "tak" (till when); "hawa" with "c"; "spring" with "k",
"lambai"; "gravitation" with "mu" (below zero it pushes away, as like charges do). "lagaav": what touches or holds: "satah" ("n" out of the surface,
"uchhal" how much it bounces, "ghisav" and "pakad" its frictions), "rassi" and "danda" ("lambai"), "takkar" (two things that can meet); "tak": till when it holds
(a cord that is cut). Several things in one run do not disturb each other unless you say a touch (three throws at 30°, 45° and 60°).
dikhao: "cheez": {id: {"naam" (the word on the screen), "roop": "gend" | "pahiya" | "dabba"}}; "teer": [{"kiska": id, "kya": "chaal" | "tvaran" | "bal" | "kul_bal",
"kaunsa": a force's id (for "bal"), "naam": "v", "kosh": the name the lines use, "hisse": {"x": its name in the lines, "y": ...} when its two parts are
spoken of}]; "raah": {id: the name the lines use for its way}; "chhaap": a mark after every so many seconds; "khambe": {"kya": "urja" | "momentum", "kosh": ...}.
In the lines a moment of such a thing says only till when: "tak": "t = 1.5 s", or what happens: "sabse upar", "zameen par", "rassi toot-te hi", "ruk jaaye",
"ant". What a line has not spoken of yet is not on the screen; an arrow, a way or a bar comes on the word of the line that first names it.
Example: {"Maidan": {"jagah": "maidan", "model": {"T": 2.9, "kahan_se": "zameen", "cheezein": {"zameen": {"thos": true}, "gend": {"mass": 0.16, "r": 0.1, "jagah": [0, 0.1], "chaal": [24.2, 14]}},
"bal": [{"id": "weight", "kism": "vazan", "kisne": "zameen", "kispar": "gend", "g": [0, -9.8]}], "lagaav": [{"id": "ground", "kism": "satah", "kisne": "zameen", "kispar": "gend", "n": [0, 1]}]},
"dikhao": {"cheez": {"gend": {"kosh": "Cricket ball"}}, "raah": {"gend": "Gend ka raasta"}, "teer": [{"kiska": "gend", "kya": "chaal", "naam": "v", "kosh": "Velocity teer", "hisse": {"x": "vₓ teer", "y": "v_y teer"}}]}}}
"""
