"""Zameen: a line in metres is measured in a real place, and that place stands behind it to the line's own scale (31 December 2026).

Why. Navin on film 2.2d, 27 December (NIYAM PH-10): "camera click ka jikar aaya tha to graph ke sath corner mein gaadi wala scene bhi hota to behtar samajh aata"; his vision for Physics (PH-1): begin in the world, the diagram and
the real thing together. BIE's measuring worlds stood on an empty dark ground: "ball 25 m oonchi chhat se phenki" was a dot on a line, and forty lines of heading 2.4 went by without the building. The manch already has the place as
a photograph (``manch.PLATES``) and the model says how tall the building is and whose motion goes there. So nothing new is asked: the plate is laid behind the line, its roof at 25 on it, its road under it.

- ``kahan(things, kiska, model)``: which lines of a world are measured in a place, and in which: a line in metres, a thing of a motion on it, and the model's own scene for that motion ("drishya": "imarat", "sadak");
- ``lagao(spec, kiska, model)``: the place put into the world as a thing of its own (``vastu_card/jagah.peeche``) that stands on the line, so it goes wherever the line goes and grows with it;
- ``banao(src, plates)``: its picture: the plate at so many pixels a metre, its sky carried on above it, its ground on both sides, and darker, so that what is measured is what is seen first;
- ``hisse(film, plates)``: those pictures for the film's page.

A line whose place BIE has no plate for, or that is far too long for one (200 km of highway), stays on the plain ground."""
from __future__ import annotations

import base64
import re
from pathlib import Path

from . import manch, vastu

CARD = "jagah.peeche"
METRE = re.compile(r"\(\s*(?:m|metre|meter)\s*\)|(?<![\w/])(?:m|metre)$")
LAMBA = {True: (8.0, 120.0), False: (8.0, 420.0)}          # how many metres a line that stands up, or lies, may show for a plate to be laid behind it
PX_M = 14.0                                                 # pixels of the picture to a metre
ROSHNI = 0.8                                                # how bright the place stays: the line, its numbers and the arrows are read on it
IMARAT_BEECH = 0.5                                          # the middle of the building's face, so far left of that edge, as a part of how tall it is
IMARAT_KINARA = 0.325                                       # the building's right edge on the plate, as a part of its width (``manch.PLATES`` asks for it in the left third)
UNCHA = {"car": 0.42, "bus": 0.36, "cycle": 0.75, "person": 2.2, "ball": 1.0}      # how tall each kind's picture is, its width being 1 (its own room is kept clear round it)
BAAYEIN, DAAYEIN = 120.0, 160.0                             # metres of an upright place at the left and the right of its nought


def khadi(line: dict) -> bool:
    return float((line.get("maan") or {}).get("khadi") or 0) > 0.5


def _jagah(model: dict | None, cheez: str) -> dict:
    """The model's own scene in which this thing moves, where BIE can show it: {"jagah", "unchai": how tall its building is}."""
    for d in (model or {}).get("drishya") or []:
        place = str(d.get("jagah") or "")
        if cheez in (d.get("cheez") or []) and place in manch.JAGAH_PLATE and place not in manch.JAGAH_FIXTURES:
            tall = next((float(s["x"][1]) for s in d.get("sthir") or [] if s.get("naam") == place), 0.0)
            return {"jagah": place, "unchai": tall}
    return {}


def kahan(things: list, kiska: dict | None, model: dict | None, baithe: bool = True) -> dict:
    """{a line's name: {"jagah", "unchai", "cheez"}} for the lines of a world that are measured in a real place. ``baithe``: the thing that moves stands on the line already (before a world is laid out it need not).
    A line that shares its picture with a graph is that graph's help, and a photograph under the graph's numbers would hide them; a line that lies has the picture's whole width or none (2.2 a line 31, 2.2 c line 27)."""
    out = {}
    alone = [x for x in things if not x.get("par") and x.get("card") != CARD]
    for line in things:
        m = line.get("maan") or {}
        if any(x.get("card") == "naap.graph" or not khadi(line) for x in alone if x is not line):
            continue
        if line.get("card") != "naap.rekha" or line.get("par") or not METRE.search(str(m.get("naam") or "").strip()):
            continue
        try:
            wide = abs(float(m.get("tak", 10)) - float(m.get("se", 0)))
        except (TypeError, ValueError):
            continue
        low, high = LAMBA[khadi(line)]
        if khadi(line) and min(float(m.get("tak", 10)), float(m.get("se", 0))) < -0.15 * wide:      # it goes far below its nought: the nought is where a thing was let go, not the ground (the ball fell 20 m into the field, 2.4 i lines 12 to 16)
            continue
        for x in things:
            whose = str((kiska or {}).get(x.get("naam")) or x.get("gati") or "")
            place = _jagah(model, whose) if whose and (not baithe or x.get("par") == line["naam"]) else {}
            if place and low <= wide <= high and (place["jagah"] in manch.UP) == khadi(line) and (place["unchai"] or not khadi(line)):
                out[line["naam"]] = {**place, "cheez": whose}
                break
    return out


WAY_AT = 5.0                                                # a way on an upright line is drawn so far right of its own place (``naap.raasta``)


def _lautna(way: dict) -> float:
    """How far to the right of its start a way is when it is down again at the height it began from: 0 for one that goes down at once."""
    knots, side = (way.get("taar") or {}).get("ty") or [], (way.get("taar") or {}).get("bagal") or []
    if len(knots) < 2 or float(knots[0][2]) <= 0 or not side:
        return 0.0
    height, start, end = vastu.taar(knots), float(knots[0][0]), float(knots[-1][0])
    moments = [start + (end - start) * i / 200 for i in range(1, 201)]
    return vastu.taar(side)(next((t for t in moments if height(t) <= height(start)), end)) - vastu.taar(side)(start)


def _kinara(spec: dict, line: dict) -> float:
    """How far to the left of an upright line its building ends, in the line's own unit. A thing that is thrown up stands on the roof and comes down beside the wall: the wall is half-way between its going and its coming. What only falls,
    falls beside the wall. With no way drawn, the building ends past the line's numbers."""
    ways = [(float((x.get("maan") or {}).get("hat_x") or 0) + WAY_AT, _lautna(x)) for x in spec["cheezein"] if x.get("par") == line["naam"] and x.get("card") == "naap.raasta"]
    if not ways or min(ways)[0] >= 0:
        return 6.5
    at, back = min(ways)
    return max(6.5, -(at + (min(3.0, back / 2) if back else -1.0)))


def asli(x: dict, whose: str, jagah: str, model: dict | None) -> dict:
    """What makes a thing on such a line the real one: the picture of the manch's mover, for the little car, and for a dot that is called by the thing's own name ("Chitra ki ball"; "jaate hue ka point" stays a dot)."""
    look = (manch.looks_for(model or {}, [whose], jagah) or [None])[0] if whose else None
    if not look or look[0] not in UNCHA or look[0] not in manch.JAGAH_KINDS.get(jagah, ()):
        return {}
    if x.get("card") == "naap.gaadi":
        return {"asli": f"mover:{look[1]}", "asli_ulta": f"mover:{look[1]}:ulta", "asli_uncha": UNCHA[look[0]]}
    if x.get("card") == "naap.bindu" and look[0] == "ball" and manch.KINDS["ball"]["words"].search(str(x.get("naam") or "")):
        return {"asli": f"mover:{look[1]}"}
    return {}


def _per(line: dict) -> float:
    """How long a metre is on a line, in the picture's unit."""
    m = line["maan"]
    return float(m.get("chaudai", 35)) / (float(m.get("tak", 10)) - float(m.get("se", 0)))


ZAMEEN = re.compile(r"(?i)\b(?:zameen|maidan|farsh|sadak)\b(?!\s+(?:par|se|tak|ke)\b)")
ZAMEEN_CHAMKE = re.compile(ZAMEEN.pattern + r"[^,;]*\b(?:chamk|gehri|ujaagar|roshan)")      # "neeche zameen ki lakeer gehri ho kar chamke"; not "zameen se upar y ki line chamke"


def roshni(lines: dict, rows: list, spec: dict) -> None:
    """"Sabse neeche zameen hai": where a line's real place is there, its ground is lit and not the whole scale that stands on it; the next line lets it go (2.4 g line 2). ``lines``: {line: entries} of this world; ``rows``: the form's."""
    jagah = {x["par"]: x["naam"] for x in spec.get("cheezein") or [] if x.get("card") == CARD}
    lit = ""
    for row in rows:
        own = lines.get(str(row["n"]))
        if own is None:
            continue
        if lit:
            own.insert(0, {"badlo": lit, "maan": {"roshan": 0}, "shabd": own[0]["shabd"] if own and own[0].get("shabd") else ""})
            lit = ""
        for p in row.get("pal") or []:
            if p.get("kriya") not in ("chamakna", "bas dikhana") or not (ZAMEEN.search(str(p.get("cheez") or "")) or ZAMEEN_CHAMKE.search(str(p.get("dikhe") or ""))):
                continue
            e = next((e for e in own if e.get("badlo") in jagah and e.get("shabd") == p.get("shabd") and (e.get("maan") or {}).get("roshan")), None)
            if e:
                lit = e["badlo"] = jagah[e["badlo"]]


def lagao(spec: dict, kiska: dict | None, model: dict | None) -> dict:
    """The world with each line's real place behind it."""
    given = (spec or {}).get("cheezein") or []
    where = kahan(given, kiska, model)
    if not where or any(x.get("card") == CARD for x in given) or len(given) + len(where) > vastu.MOST:
        return spec
    out = []
    for x in given:
        place = where.get(x.get("naam"))
        if not place:
            on = where.get(x.get("par"))
            more = asli(x, str((kiska or {}).get(x.get("naam")) or x.get("gati") or ""), on["jagah"], model) if on else {}
            line = next((y for y in given if y.get("naam") == x.get("par")), {}) if on else {}
            if on and khadi(line) and x.get("card") == "naap.patti" and on["unchai"] and abs(float(x["maan"].get("shuru") or 0)) < 1e-9 and abs(float(x["maan"].get("lambai") or 0) - on["unchai"]) < 1e-6 and abs(float(x["maan"].get("hat_x") or 0)) < 3:      # "25 m ka nishaan: chhat ki height": how high the roof is stands on the building, not beside a scale it has to be read from (2.4 g line 4)
                more = {"hat_x": round(-_kinara(spec, line) - IMARAT_BEECH * on["unchai"] * _per(line), 2)}
            out.append(dict(x, maan={**(x.get("maan") or {}), **more}) if more else x)
            continue
        x = dict(x, maan=dict(x["maan"], zameen=0))                # the real ground is there: none is drawn at its nought
        out.append(x)
        m = x["maan"]
        if khadi(x):
            per = _per(x)
            left = round(_kinara(spec, x) / per, 1)                # metres from the building's edge to the line
            src = f"{place['jagah']}:{place['unchai']:g}:{left:g}:{max(float(m.get('tak', 10)), 1) * 1.7:g}"
            size = naap(src)
        else:
            src = f"{place['jagah']}:{float(m.get('se', 0)):g}:{float(m.get('tak', 10)):g}"
            size = naap(src)
        out.append({"naam": f"{x['naam']} ki jagah", "card": CARD, "par": x["naam"], "maan": {"src": src, **size},
                    "jod": {"dikhe": f"{{{x['naam']}.dikhe}}"}})
    return dict(spec, cheezein=out)


def naap(src: str) -> dict:
    """What a place's picture measures: {"mool", "lamba", "uncha", "ax", "gy"}. The picture is made to it (``banao``) and the card is drawn by it: one truth."""
    kind, *n = src.split(":")
    if kind in manch.UP:
        tall, left, top = (float(v) for v in n)
        neeche = 0.5 * tall + 0.25 * top                            # metres of ground under the foot: the line stands above the middle of the frame, and under it are the subtitles
        return {"mool": 0, "lamba": round(BAAYEIN + DAAYEIN, 2), "uncha": round(top + neeche, 2), "ax": round(BAAYEIN / (BAAYEIN + DAAYEIN), 5), "gy": round(top / (top + neeche), 5)}
    se, tak = (float(v) for v in n)
    long = tak - se
    lamba = 1.9 * long if kind in manch.TAL_PAR else max(1.9 * long, 20.0)
    high, down = (0.8, 0.62) if kind in manch.TAL_PAR else (0.62, 0.6)      # over a field things go up: its sky is taller
    return {"mool": round((se + tak) / 2, 4), "lamba": round(lamba, 2), "uncha": round(high * lamba, 2), "ax": 0.5, "gy": down}


def maidan_ki(field: dict, jagah: str) -> dict:
    """The real place behind a field with its own ground (``naap.maidan``, a world that forces move): an open playground, a laboratory's table, a road. Its ground is at the field's height 0, and it is as wide as the picture however narrow the field is."""
    m = field["maan"]
    wide, high = float(m["x_tak"]) - float(m["x_se"]), float(m["y_tak"]) - float(m["y_se"])
    per = min(float(m.get("chaudai", 80)) / max(wide, 1e-9), float(m.get("unchai", 42)) / max(high, 1e-9))
    wide, mid = max(wide, 112 / per / 1.9), (float(m["x_tak"]) + float(m["x_se"])) / 2
    src = f"{jagah}:{mid - wide / 2:.6g}:{mid + wide / 2:.6g}"
    return {"naam": f"{field['naam']} ki jagah", "card": CARD, "par": field["naam"], "maan": {"src": src, **naap(src), "dono": 1}, "jod": {"dikhe": f"{{{field['naam']}.dikhe}}"}}


def plate_ka(src: str) -> str:
    """The id of the manch's plate that a place's picture is made from."""
    return "plate-" + manch.JAGAH_PLATE[src.split(":")[0]]


def _narm(im, left: int, right: int):
    """A mask that lets the picture's left and right edges go over into what is under them."""
    from PIL import Image
    mask = Image.new("L", im.size, 255)
    for wide, at, turn in ((left, 0, False), (right, im.width - right, True)):
        if wide > 0:
            edge = Image.linear_gradient("L").rotate(90, expand=True).resize((wide, im.height))
            mask.paste(edge.transpose(Image.FLIP_LEFT_RIGHT) if turn else edge, (at, 0))
    return mask


def _kataar(im, wide: int, at: int, pehla: bool = True):
    """The picture so wide, itself at ``at`` (or its mirror, when what stands before it is itself) and mirrored on and on beside it, so no seam is seen."""
    from PIL import Image
    out, other = Image.new("RGB", (wide, im.height)), im.transpose(Image.FLIP_LEFT_RIGHT)
    k = -(max(at, 0) // im.width + 2)
    while at + k * im.width < wide:
        out.paste(im if (k % 2 == 0) == pehla else other, (at + k * im.width, 0))
        k += 1
    return out


def _zameen_ki_kataar(im) -> int:
    """How many of a picture's lowest rows are its ground: up from the foot for as long as a row is as its lowest ones are. The bushes at a field's far end were carried down with it, turned over, as a dark band under the subtitles (2.4 g)."""
    from PIL import Image
    h = im.height
    thin = im.resize((1, h), Image.BOX)
    rows = [thin.getpixel((0, y)) for y in range(h - 1, h // 2, -1)]
    foot = [sum(r[i] for r in rows[:max(2, h // 60)]) / max(2, h // 60) for i in range(3)]
    return next((k for k, r in enumerate(rows) if max(abs(r[i] - foot[i]) for i in range(3)) > 30), len(rows))


def _aage(im, up: int, down: int):
    """The picture with so many rows of its own sky above it and of its own ground under it."""
    from PIL import Image, ImageChops
    w, h = im.size
    out = Image.new("RGB", (w, h + up + down))
    out.paste(im, (0, up))
    if up:                                                          # one even sky: its own colour at the top, a little deeper higher up, and over into the picture's
        few = max(6, h // 12)
        r, g, b = im.crop((0, 0, w, max(4, h // 40))).resize((1, 1)).getpixel((0, 0))
        sky = Image.new("RGB", (1, 2))
        sky.putpixel((0, 0), (round(r * 0.72), round(g * 0.8), round(b * 0.94)))
        sky.putpixel((0, 1), (r, g, b))
        sky = sky.resize((w, up + few), Image.BILINEAR)
        fade = Image.linear_gradient("L").resize((w, few)).transpose(Image.FLIP_TOP_BOTTOM)
        mask = Image.new("L", sky.size, 255)
        mask.paste(fade, (0, up))
        out.paste(sky, (0, 0), mask)
    if down:                                                        # ground: its lowest rows, nearer and so larger the farther down, each time turned
        few = max(6, min(h // 14, round(0.8 * _zameen_ki_kataar(im))))
        tall, k = max(12, h // 5), 0
        part = im.crop((0, h - few, w, h)).resize((w, tall), Image.BICUBIC)
        ek_rang = Image.new("RGB", part.size, part.resize((1, 1), Image.BOX).getpixel((0, 0)))
        do = Image.new("RGB", (2 * w, tall))                         # itself and its mirror: from any place along it there is no seam
        do.paste(part, (0, 0))
        do.paste(part.transpose(Image.FLIP_LEFT_RIGHT), (w, 0))
        while k < down:
            nth = k // tall                                          # each time a little plainer and from another place along it: the same tufts over each other were seen as rings
            row = Image.blend(ImageChops.offset(do, round(0.37 * nth * w), 0).crop((0, 0, w, tall)), ek_rang, min(0.75, 0.3 * nth))
            out.paste(row.transpose(Image.FLIP_TOP_BOTTOM) if nth % 2 == 0 else row, (0, up + h + k))
            k += tall
    return out


def banao(src: str, plate):
    """The picture of one place: a PIL image that measures what ``naap`` says, from the manch's plate."""
    from PIL import Image, ImageEnhance
    im = (Image.open(plate) if not hasattr(plate, "convert") else plate).convert("RGB")
    kind, *n = src.split(":")
    size = naap(src)
    if kind in manch.UP:
        tall, left, top = (float(v) for v in n)
        foot, roof = 0.92, manch.roof_row(im)
        px = min(PX_M, (foot - roof) * im.height / tall)            # never larger than the plate is
        zoom = tall * px / ((foot - roof) * im.height)
        im = im.resize((max(8, round(im.width * zoom)), max(8, round(im.height * zoom))), Image.LANCZOS)
        wide, high = round(size["lamba"] * px), round(size["uncha"] * px)
        edge = round(size["ax"] * wide - left * px)                 # where the building's right edge comes
        at, up = edge - round(IMARAT_KINARA * im.width), round(size["gy"] * high - foot * im.height)
        own = _aage(im.crop((0, max(0, -up), im.width, im.height)), max(0, up), max(0, high - max(0, up) - im.height + max(0, -up)))
        side = own.crop((round(0.36 * own.width), 0, own.width, own.height))      # what is beside the building, and not the building again
        out = _kataar(side, wide, at + own.width, False)
        out.paste(own, (at, 0), _narm(own, max(8, own.width // 40), max(4, own.width // 60)))
    else:
        lane = manch.TAL_PAR[kind] if kind in manch.TAL_PAR else manch.road_lanes(im)["near"]
        across = manch.PLATE_SPAN_M[manch.JAGAH_PLATE[kind]]
        px = min(im.width / across, 2600 / size["lamba"])
        im = im.resize((round(across * px), round(across * px * im.height / im.width)), Image.LANCZOS)
        wide, high = round(size["lamba"] * px), round(size["uncha"] * px)
        up = round(size["gy"] * high - lane * im.height)
        own = _aage(im.crop((0, max(0, -up), im.width, im.height)), max(0, up), max(0, high - max(0, up) - im.height + max(0, -up)))
        out = _kataar(own, wide, wide // 2 - own.width // 2)
    out = out.crop((0, 0, wide, high))
    out = ImageEnhance.Brightness(ImageEnhance.Color(out).enhance(0.9)).enhance(ROSHNI)
    return Image.blend(out, Image.new("RGB", out.size, (10, 24, 42)), 0.12)


def mover(src: str, picture):
    """A mover's own picture, cut from its ground, in the room its card keeps for it; ``:ulta``: facing back."""
    from PIL import Image
    _, naam, *turn = src.split(":")
    kind = next(k for k, how in manch.KINDS.items() for look in how["looks"] if look[0] == naam)
    im = manch.cut(picture)
    wide = 220 if kind == "ball" else 420
    high = round(wide * UNCHA[kind])
    zoom = min(wide / im.width, high / im.height)
    im = im.resize((max(1, round(im.width * zoom)), max(1, round(im.height * zoom))), Image.LANCZOS)
    out = Image.new("RGBA", (wide, high), (0, 0, 0, 0))
    out.paste(im, ((wide - im.width) // 2, high - im.height), im)
    return out.transpose(Image.FLIP_LEFT_RIGHT) if turn else out


def _srcs(things: list) -> list:
    """The pictures these things are drawn with, by the names they have in their cards."""
    return list(dict.fromkeys(str(m[k]) for x in things for m in [x.get("maan") or {}] for k in ("src", "asli", "asli_ulta") if m.get(k) and (k != "src" or x.get("card") == CARD)))


def chahiye(specs) -> list:
    """The manch's pictures that these worlds need, by id: the plate of each place, and each real thing."""
    return list(dict.fromkeys(plate_ka(s) if not s.startswith("mover:") else s.split(":")[1] for spec in specs for s in _srcs((spec or {}).get("cheezein") or [])))


def hisse(film: dict, pictures: dict) -> tuple:
    """({a picture's name in its card: its data: address}, [what could not be made]) for the film's page. ``pictures``: {the manch picture's id: its file}. What has no picture is not drawn: its line stands on the plain ground, its dot is a dot again (``bina``)."""
    out, gone = {}, []
    for src in _srcs([x for shot in film.get("shots") or [] for x in shot.get("vastu") or []]):
        try:
            if src.startswith("mover:"):
                out[src] = manch._uri(mover(src, pictures[src.split(":")[1]]), "PNG")
            else:
                out[src] = manch._uri(banao(src, pictures[plate_ka(src)]), "JPEG", 80)
        except (KeyError, OSError, ValueError, StopIteration) as exc:
            gone.append(f"{src}: {type(exc).__name__}: {exc}")
    from . import dabbe_chitra
    for src in dabbe_chitra.srcs([x for shot in film.get("shots") or [] for x in shot.get("vastu") or []]):      # the small pictures in a board's boxes lie there ready
        try:
            out[src] = "data:image/webp;base64," + base64.b64encode(Path(pictures[src.replace(":", "-", 1)]).read_bytes()).decode()
        except (KeyError, OSError) as exc:
            gone.append(f"{src}: {type(exc).__name__}: {exc}")
    return out, gone


def bina(film: dict, bane: dict) -> dict:
    """The film with the names of pictures that could not be made taken out of its things, so each is drawn as code draws it."""
    for shot in film.get("shots") or []:
        for x in shot.get("vastu") or []:
            for k in ("src", "asli", "asli_ulta", "chitra"):
                if (x.get("maan") or {}).get(k) and x["maan"][k] not in bane and (k != "src" or x.get("card") == CARD):
                    x["maan"][k] = ""
    return film
