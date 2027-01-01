"""What the writer lists for a measuring world, taken as it was plainly meant (29 December 2026).

Heading 2.4's form (463 lines) was the first written on the plain sheet and the third drawn by code. Of its 371 measuring lines 229
came back undrawn, and 113 of those for a handful of slips of the list, not of the thought: a board with more lines than the card has
room for, a ball with no scale named under it, an arrow told whose it is in a field that wants a number, a colour in Hindi. One such
slip stops every line its thing is on. None of them needs the writer again: what was meant can be read, and is read here, before any
check or drawing.

The other gap was BIE's own: a thing thrown up or let fall goes along a line that stands up, and BIE's number line only lay. A field
with an upright scale beside it is that one line here (``khadi``), with the ball, its marks, its bars, its arrows and its way on it.
Every other part of the code goes on seeing a number line with things on it."""
from __future__ import annotations

import re

from . import patra, phool, seedhi, soch, vastu

MAIDAN, REKHA, GOLA = "naap.maidan", "naap.rekha", "naap.gola"
KHADA = re.compile(r"(?i)\bkhad[iae]\b|\boo?nch|\bunch|\bheight|\bgeh?ra|\bdepth|\blambi\s+line|^\s*[yh]\b")      # a line that stands up, by its own name or its quantity's ("y (m)", "height (m)")
SCALES = ("naap.graph", REKHA, MAIDAN)
DABBA = re.compile(r"(?i)\b(?:dabba|box|block|gutka)\b")
LINE = re.compile(r"p(\d{1,2})")


def rangon(maan: dict, spec: dict, rang: dict) -> dict:
    """A colour said in Hindi ("hara") in the card's own words."""
    return {k: rang.get(v.strip().lower(), v) if isinstance(v, str) and (spec.get(k) or {}).get("type") == "color" and v not in vastu.COLOURS else v for k, v in maan.items()}


def takhta(x: dict) -> dict:
    """A board given with more lines than stand on it at once: all of them are its lines (``likhe``), and the card has as many as it
    has room for. The voice brings them one by one; the oldest goes when the board is full."""
    maan = dict(x.get("maan") or {})
    lines = [str(maan[k]) for k in sorted((k for k in maan if LINE.fullmatch(k)), key=lambda k: int(k[1:])) if str(maan[k]).strip()]
    room = int(vastu.cards()["naap.board"]["maan"]["panktiyan"]["max"])
    if len(lines) <= room:
        return x
    kept = {k: v for k, v in maan.items() if not LINE.fullmatch(k)}
    return dict(x, likhe=lines, maan=dict(kept, panktiyan=min(room, int(kept.get("panktiyan") or room)), **{f"p{i + 1}": line for i, line in enumerate(lines[:room])}))


def khadi_rekha(things: list, kiska: dict, model: dict | None) -> tuple:
    """(the things with an upright number line where one is meant, {a thing that is gone: the one that stands for it})."""
    lines = [x for x in things if x.get("card") == REKHA and not x.get("par")]
    fields = [x for x in things if x.get("card") == MAIDAN and not x.get("par")]
    moves = (model or {}).get("gati") or {}
    whose = lambda x: x.get("kiska") or kiska.get(x.get("naam")) or ""
    up = [x for x in lines if float((x.get("maan") or {}).get("khadi") or 0) or KHADA.search(str((x.get("maan") or {}).get("naam") or "")) or fields and KHADA.search(str(x.get("naam") or ""))]
    names: dict = {}
    if not up and len(fields) == 1 and any(x.get("card") == GOLA and whose(x) in moves for x in things):      # a field with no line of its own, and one thing that goes up or down in it
        field = fields[0]
        maan = field.get("maan") or {}
        line = {"naam": field["naam"], "card": REKHA, "maan": {"se": maan.get("y_se", 0), "tak": maan.get("y_tak", 6), "naam": f"y ({maan.get('ikai') or 'm'})", **({"kadam": maan["kadam"]} if maan.get("kadam") else {})}}
        up, fields = [line], []
        things = [line if x is field else x for x in things]
    if not up:
        return things, names
    main = up[0]["naam"]
    ground = any(float((x.get("maan") or {}).get("y_se", 1)) == 0 for x in fields) or float((up[0].get("maan") or {}).get("se", 1)) == 0
    names.update({x["naam"]: main for x in fields})
    out = []
    for x in things:
        if x in fields:
            continue
        maan = dict(x.get("maan") or {})
        if x in up:
            maan.update(khadi=1, **({"zameen": 1} if ground and x is up[0] else {}))
            maan.pop("chaudai", None)
            out.append(dict(x, maan=maan))
            continue
        par = names.get(x.get("par"), x.get("par") or "")
        card = x.get("card")
        if card == "naap.gaadi" and par in {u["naam"] for u in up}:
            card = GOLA                                  # no car stands on a line that goes up
        if card == GOLA and not par or card in ("naap.raasta", "naap.teer") and not par:
            par = main
        if card == GOLA and par in {u["naam"] for u in up}:
            maan = {"maan": maan.get("y", maan.get("maan", 0)), "ank": 0, "bada": 1.7, "rang": maan.get("rang") or "gold", "naam": maan.get("naam") or ""}
            card = "naap.bindu"
        if card == "naap.teer" and par in {u["naam"] for u in up}:
            maan.pop("disha", None)
        if card == "naap.raasta" and par in {u["naam"] for u in up}:
            maan = {k: v for k, v in maan.items() if k in ("se", "tak", "naam", "rang", "chhaap")}
        out.append(dict(x, card=card, maan=maan, **({"par": par} if par else {})))
    return out, names


TARAF = {"upar": (90, 1), "neeche": (90, -1), "daayein": (0, 1), "baayein": (0, -1), "up": (90, 1), "down": (90, -1), "right": (0, 1), "left": (0, -1)}      # an arrow's way in words: the line it lies along, and its sign on it


NAAM_ANK = re.compile(r"([+−-]?\d+(?:\.\d+)?)\s*[A-Za-z%°/²³⁻¹·]+")


def seedha(things: list, kiska: dict, model: dict | None, rang: dict) -> tuple:
    """One world's list as it was meant: (things, {a name that is gone: the one that stands for it}). What cannot be read is left as
    it is, and the checks say it."""
    cards, out = vastu.cards(), []
    for x in things:
        if not isinstance(x, dict) or not x.get("naam"):
            continue
        spec = (cards.get(str(x.get("card"))) or {}).get("maan") or {}
        x = dict(x, maan=rangon(dict(x.get("maan") or {}), spec, rang))
        if x.get("card") == "naap.raasta":
            x["maan"].pop("phail", None)                 # how far aside its way is drawn is code's since 1 January 2027 (``soch_film.bagal_dhaaga``); older forms gave it a number (2.3b)
        tip = x["maan"].get("sire_par")
        if isinstance(tip, str):                         # "sire_par": "Girti gend": the arrow is that thing's
            x["maan"].pop("sire_par")
            its = next((y for y in things if isinstance(y, dict) and y.get("naam") == tip), None)
            if its and its.get("par") and not x.get("par"):
                x["par"] = its["par"]
        if x.get("card") == GOLA and "roop" in spec and "roop" not in x["maan"] and DABBA.search(f"{x['naam']} {x['maan'].get('naam') or ''}"):
            x["maan"]["roop"] = 2                        # "Dabba" in a field is a box, not a ball
        way = TARAF.get(str(x["maan"].get("disha")).strip().lower())
        if x.get("card") == "naap.teer" and way:         # "disha": "neeche" is along the upright line, and below zero on it
            x["maan"]["disha"] = way[0]
            if isinstance(x["maan"].get("maan"), (int, float)):
                x["maan"]["maan"] = way[1] * abs(x["maan"]["maan"])
        if x.get("card") == "naap.teer" and not {"ikai", "maan"} <= set(x["maan"]) and "ikai" not in x["maan"]:      # an arrow told no unit has no number to write: "F ?" was drawn "F ? = 1 m/s" (2.4d line 26)
            x["maan"].update(ikai="", ank=0)
        if x.get("card") == "naap.teer" and str(x["maan"].get("naam") or "").strip() == "g":      # g is how much, 9.8 m/s², and has no sign; "a = −g" has: "g = −9.8 m/s²" stood under "g gravity ke acceleration ka size hai" (2.4 j line 18)
            x["maan"]["bina_sign"] = 1
        if x.get("card") in ("naap.nishan", "naap.bindu") and "ank" not in x["maan"] and NAAM_ANK.fullmatch(str(x["maan"].get("naam") or "").strip()) and isinstance(x["maan"].get("maan"), (int, float)) \
                and abs(float(NAAM_ANK.fullmatch(str(x["maan"]["naam"]).strip()).group(1).replace("−", "-")) - float(x["maan"]["maan"])) < 1e-9:      # its name is its number already: "21.0 cm" over "21" (2.4 l line 15)
            x["maan"]["ank"] = 0
        if x.get("card") == "naap.meter" and not str(x["maan"].get("ikai") or "").strip():      # a meter of no unit measures little and much: "Roshni" read "3 km/h" (11.10.1d, 29 December 2026)
            x["maan"].update(ikai="", ank=0)
        if x.get("card") == "phool.naksha":                # the book's formula is what the flower is; its diagram's numbers follow it
            x["maan"].update(phool.padho(x["maan"].get("naam")))
        out.append(takhta(x) if x.get("card") == "naap.board" else x)
    out, names = khadi_rekha(out, kiska, model)
    out += gaps(out, kiska, model)
    scales = [x["naam"] for x in out if x.get("card") in SCALES and not x.get("par")]
    by = {x["naam"]: x for x in out}
    for x in out:
        on = (by.get(x.get("par")) or {}).get("maan") or {}
        its = re.search(r"\(([^()]{1,6})\)\s*$", str(on.get("naam") or ""))
        if x.get("card") == "naap.patti" and its and not str(x["maan"].get("ikai") or "").strip() and not re.search(r"[A-Za-z]{3}", its.group(1)):      # a bar on "t (τ)" is so many τ long: "6 × 1" had no unit (2.4 j line 13)
            x["maan"]["ikai"] = its.group(1)
        if x.get("card") == "naap.nishan" and "ank" in on and not on["ank"]:      # the scale writes no numbers, so its marks have none: "Prayog 2" on the line of a journey (11.10.1a, 29 December 2026)
            x["maan"]["ank"] = 0
        if x.get("card") == "naap.tikona" and on.get("x_naam") and not re.match(r"(?i)\s*(?:t|time|samay)\b", str(on["x_naam"])):      # its card's Δt and Δx are a motion's: on another graph it says nothing it was not told
            x["maan"].setdefault("aage_naam", "")
            x["maan"].setdefault("upar_naam", "")
            x["maan"].setdefault("ank", 0)
    for x in out:                                        # a thing that stands on a scale, and there is only one
        if not x.get("par") and (cards.get(str(x.get("card"))) or {}).get("chahiye_par") and len(scales) == 1:
            x["par"] = scales[0]
    return out, names


def gaps(things: list, kiska: dict, model: dict | None) -> list:
    """How far a thing went in each equal time of its strobe way (``chhaap``): a bar for each, on the line it goes along. Its number stays
    unwritten until the form gives it."""
    from . import soch_film
    out, moves = [], (model or {}).get("gati") or {}
    for x in things:
        maan, whose = x.get("maan") or {}, x.get("kiska") or kiska.get(x.get("naam")) or ""
        line = next((y for y in things if y.get("naam") == x.get("par") and y.get("card") == REKHA), None)
        step = float(maan.get("chhaap") or 0)
        if x.get("card") != "naap.raasta" or not step or whose not in moves or not line:
            continue
        unit = (re.findall(r"\(([^)]*)\)", str(line["maan"].get("naam") or "")) or [""])[-1]
        pieces = soch_film.motions(model, whose)
        at = lambda t: next((sum(float(c) * t ** k for k, c in enumerate(poly)) for a, b, poly in pieces if float(a) - 1e-9 <= t <= float(b) + 1e-9), None)
        t, i = float(maan.get("se", pieces[0][0])), 1
        while i < 9 and t + step <= float(maan.get("tak", pieces[-1][1])) + 1e-9 and at(t) is not None and at(t + step) is not None:
            out.append({"naam": f"{x['naam']} gap {i}", "card": "naap.patti", "par": line["naam"], "maan": {"shuru": round(at(t), 10), "lambai": round(at(t + step) - at(t), 10), "ikai": unit, "naam": "", "sirf_naam": 1}})
            t, i = t + step, i + 1
    return out


GINTI = {"do": 2, "dono": 2, "teen": 3, "teeno": 3, "teenon": 3, "chaar": 4, "chaaron": 4, "paanch": 5, "paanchon": 5}
KRAM = ("pehl", "doosr", "teesr", "chauth", "paanchv", "chhath")


def gap(things, p: dict) -> list:
    """A moment that speaks of the gaps of a strobe's way, as the moments of those gaps: "doosri gap: 14.7 m", "har gap ke paas label: 1, 3, 5", "pehli
    gap ki patti doosri gap par, 3 baar"."""
    seen = str(p.get("dikhe") or "")
    mine = [x for x in things or [] if isinstance(x, dict) and re.fullmatch(rf"{re.escape(str(p.get('cheez')))} gap \d+", str(x.get("naam") or ""))] if isinstance(things, list) else []
    if not mine or not re.search(r"(?i)\bgaps?\b|\btukde\b", seen) or p.get("kriya") == "mitna":
        return [p]
    named = [i for i, k in enumerate(KRAM, 1) if re.search(rf"(?i)\b{k}\w*\s+(?:gap|tukd)", seen)]
    many = next((GINTI[m.group(1).lower()] for m in [re.search(rf"(?i)\b({'|'.join(GINTI)})\s+(?:lagatar\s+)?(?:gaps?|tukde)", seen)] if m), 0)
    pick = [mine[-1 if i > len(mine) else i - 1] for i in named] if named else mine[:many or len(mine)]
    baar = re.search(r"(\d+)\s+baar", f"{p.get('tak') or ''} {seen}")
    said = re.search(r"(?i)(?:label\s*:?|\bke)\s*((?:\d+\s*[,:]\s*)+\d+)", seen)
    names = re.findall(r"\d+", said.group(1)) if said else [m.group(1) for m in [re.search(r"(?i)\blabel\s*:\s*([^\s,;]{1,8})", seen)] if m]
    one = {k: v for k, v in p.items() if k not in ("tak", "se", "dikhe")}
    out = [dict(p, chup=1, dikhe="har second ek chhaap", kriya="dikhna" if p.get("kriya") in ("naapna", "ginna", "chamakna", "bas dikhana") else p.get("kriya"), **({} if not baar else {"tak": ""}))]      # the way itself stands there too, as far as its thing has gone
    if baar and len(named) > 1:                          # the first one laid on the second, so many times
        pick = pick[-1:]
    for i, x in enumerate(pick):
        tak = {"tukde": min(20, int(baar.group(1))), "sirf_naam": 1, "naam": baar.group(1)} if baar else {"tukde": 1}      # "3 baar": cut in three, and the 3 by it
        if len(names) == len(pick) or len(names) > len(pick) > 1:
            tak["naam"] = names[i]
        elif "?" in seen:
            tak["naam"] = "?"
        for v, u in soch.numbers(f"{seen} "):
            if u == x["maan"]["ikai"] and abs(abs(float(v)) - abs(x["maan"]["lambai"])) < 0.006 * abs(x["maan"]["lambai"]):
                tak.update(naam=f"{abs(float(v)):g} {u}")
        out.append(dict(one, cheez=x["naam"], kriya="chamakna" if baar else "dikhna" if p.get("kriya") in ("naapna", "ginna") else p.get("kriya"), dikhe="", **({"tak": tak} if tak else {})))
    return out


def saath_naam(pal: list) -> list:
    """A gap that was measured on this line and is then counted ("4.9 m, 14.7 m, 24.5 m: yaani 1 : 3 : 5") keeps what it measured beside
    its count: "14.7 m (3)"."""
    had: dict = {}
    for p in pal:
        tak = p.get("tak") if isinstance(p.get("tak"), dict) else {}
        name = str(tak.get("naam") or "")
        if name.isdigit() and had.get(p.get("cheez")):
            p["tak"] = dict(tak, naam=f"{had[p['cheez']]} ({name})")
        elif re.search(r"\d\s*[^\W\d]", name):
            had[p.get("cheez")] = name
    return pal


def naap(things, p: dict) -> dict:
    """A stretch of a number line that is measured ("zameen se 45 m tak") is a bar on it, listed or not."""
    line = next((x for x in things or [] if isinstance(x, dict) and x.get("naam") == p.get("cheez") and x.get("card") == REKHA), None) if isinstance(things, list) else None
    unit = (re.findall(r"\(([^)]*)\)", str((line or {}).get("maan", {}).get("naam") or "")) or [""])[-1]
    num = lambda k: [float(v) for v, u in soch.numbers(f"{p.get(k) or ''} ") if u == unit]
    if not line or not unit or len(num("tak")) != 1 or p.get("kriya") not in ("naapna", "ginna", "dikhna", "chamakna", "bas dikhana", "bharna-khaali") or isinstance(p.get("tak"), dict) or p.get("kriya") == "ginna" and len(num("dikhe")) > 1:      # "9 m aur 3 m jude": a sum, and its parts are written
        return p
    lo, hi = float(line["maan"].get("se", 0)), float(line["maan"].get("tak", 0))
    a, b = (num("se") or [0.0 if lo <= 0 <= hi else lo])[0], num("tak")[0]
    if a == b:
        return p
    bar = f"{line['naam']} ka naap"
    if b < a and round(b - a, 6) not in {round(float(v), 6) for v, u in soch.numbers(f"{p.get('shabd') or ''} {p.get('dikhe') or ''} ") if u == unit}:
        a, b = b, a                                      # how long it is has no sign, unless the line says one ("y − y₀ = −45 m")
    if not any(x.get("naam") == bar for x in things):
        things.append({"naam": bar, "card": "naap.patti", "par": line["naam"], "maan": {"shuru": a, "lambai": round(b - a, 10), "ikai": unit, "naam": ""}})
    return dict({k: v for k, v in p.items() if k != "se"}, cheez=bar, kriya="dikhna", tak=f"{a:g} {unit} se {b:g} {unit}".replace("-", "−"))


HISSE_PAR = re.compile(r"(?i)[,;]?\s*(?:us|is|usi|isi)\s+(?:hisse|tukde)\s+par\s+label\s*:\s*([^,;]{1,16}?)\s*(?=[,;]|$)")
HISSE_KE_RANG = ("cyan", "#ff9d3b", "green")


def hissa(things, p: dict) -> list:
    """A part of the way that gets a name of its own while its thing goes there ("ball A se B chale, us hisse par label: t₁"): a bar beside the line from the one mark to the other, with that name, and it stays there when the next part gets its own. The name hung on the ball until
    31 December 2026, and was gone as the second part began: t₁ and t₂ were never seen together (2.4 g line 39)."""
    m = HISSE_PAR.search(str(p.get("dikhe") or ""))
    by = {x.get("naam"): x for x in things if isinstance(x, dict)} if isinstance(things, list) and m else {}
    line = by.get((by.get(p.get("cheez")) or {}).get("par"))
    def at(said):
        x = by.get(str(said or "").strip()) or {}
        try:
            return float(x["maan"]["maan"]) if x.get("card") == "naap.nishan" and x.get("par") == line["naam"] else None
        except (KeyError, TypeError, ValueError):
            return None
    a, b = (at(p.get("se")), at(p.get("tak"))) if line and line.get("card") == REKHA else (None, None)
    if a is None or b is None or a == b:
        return [p]
    name = m.group(1).strip()
    bar = f"{name} wala hissa"
    if bar not in by:
        rang = HISSE_KE_RANG[sum(str(x).endswith(" wala hissa") for x in by) % len(HISSE_KE_RANG)]
        things.append({"naam": bar, "card": "naap.patti", "par": line["naam"], "maan": {"shuru": a, "lambai": round(b - a, 10), "naam": name, "sirf_naam": 1, "rang": rang}})
    return [dict(p, dikhe=HISSE_PAR.sub("", str(p["dikhe"])).strip()), {"shabd": p.get("shabd"), "cheez": bar, "kriya": "dikhna", "dikhe": ""}]


def khambe(things: list, pal: list) -> None:
    """Pillars listed by their names alone: they begin at nothing, no total stands beside them, and their scale is as high as they will be."""
    for x in things:
        if not isinstance(x, dict) or x.get("card") != "naap.khambe":
            continue
        maan = x["maan"] = dict(x.get("maan") or {})
        maan.setdefault("kul", 0)
        for c in "abcd":
            maan.setdefault(c, 0)
        for i in range(1, 5):                            # "v² wali equation" under a pillar stands in two lines, never cut at its tenth letter
            words = str(maan.get(f"naam{i}") or "").split()
            if len(" ".join(words)) > 10 and len(words) > 1 and not maan.get(f"naam{i}b"):
                cut = min(range(1, len(words)), key=lambda k: max(len(" ".join(words[:k])), len(" ".join(words[k:]))))
                maan[f"naam{i}"], maan[f"naam{i}b"] = " ".join(words[:cut]), " ".join(words[cut:])
        most = max([float(v) for p in pal if p.get("cheez") == x["naam"] for v, _ in soch.numbers(f"{p.get('tak') or ''} ")] + [float(maan[c]) for c in "abcd"] + [0.0])
        if most and "tak" not in maan:
            maan["tak"] = round(most * 1.25, 6)


def saaf(form: dict, where: dict, model: dict | None, rang: dict) -> dict:
    """The film's soch with every world's list as it was meant, and its lines speaking of what stands there. ``where``: the world of
    each line."""
    said = form.get("saamaan")
    if not isinstance(said, dict):
        return form
    kiska, worlds, names = form.get("kiska") or {}, {}, {}
    for w, things in said.items():
        worlds[w], names[w] = seedha(seedhi.taiyaar(things), kiska, model, rang) if isinstance(things, list) else (things, {})
    lines = []
    for r in form.get("lines") or []:
        w = where.get(r.get("n"))
        gone = names.get(w) or {}
        pal = [dict(p, cheez=gone.get(p.get("cheez"), p.get("cheez"))) for p in map(patra.sirf_tak, r.get("pal") or [])]
        lines.append(dict(r, pal=saath_naam([q for p in pal for h in hissa(worlds.get(w), p) for q in gap(worlds.get(w), naap(worlds.get(w), h))])))
    for w, things in worlds.items():
        for look in (khambe, seedhi.bole):
            look(things if isinstance(things, list) else [], [p for r in lines if where.get(r.get("n")) == w for p in r["pal"]])
    return dict(form, saamaan=worlds, lines=lines)
