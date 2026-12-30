"""The things of a living world: carts, sacks, sheds and people that BIE keeps ready and moves (29 December 2026).

Navin on the chain game: "Anaj/mandi ka living process ... bachcha dekhe ki bori gaadi par rakhi, gaadi chali, godaam mein bori utri". A picture of a
process cannot do that; a stage with things of its own can. Each thing is drawn once, alone on white paper (``HUKM``: what the picture maker is told), cut out
here, and kept with what the eye needs to move it: how wide it is in metres, where its wheels turn, where a load stands on it, where a beast is yoked, where one sits
(``SAAMAAN``: read off the kept picture, in its own pixels). People and beasts are puppets of parts (``sharir_drishya``), and a person's walk is the walk
that BIE's body with weight and push has walked (``sharir``), not a drawn one.

``naksha`` lays a world out: every place, and between two of them the way of who carries. ``rakho`` cuts and keeps the pictures (done once for each new sheet), ``saaman`` gives the page
those it needs. A chain whose things are not among them is played on a picture of its own (``ghatna_sukshm.js``) till they are drawn. No AI is asked."""
from __future__ import annotations

import base64
import io
import json
from pathlib import Path

from . import sharir_drishya as sd
from .saancha import sharir

GHAR = Path(__file__).resolve().parent / "khel" / "saamaan"         # the kept cut-outs
MITTI = " soft matt clay-like finish, gentle daylight, the same light on every one"

# {roop: (sheet, columns, rows, box, metres wide, {what the eye must know, in the sheet's pixels}, has it holes to look through)}
SAAMAAN = {
    "bailgaadi": ("gaadi", 2, 2, 0, 4.5, {"pahiye": [[287, 306, 116]], "bed": [80, 455, 236], "joda": [745, 236], "baith": [470, 206], "taar": [12, 398, 455, 190, 276]}, True),
    "truck": ("mod-truck", 2, 2, 0, 5.7, {"pahiye": [[198, 362, 67], [659, 359, 68]], "bed": [58, 462, 262], "baith": [560, 226], "sheesha": [505, 105, 600, 182]}, True),
    "tempo": ("mod-tempo", 2, 2, 0, 3.6, {"pahiye": [[233, 391, 60], [663, 386, 57]], "bed": [112, 398, 292], "baith": [470, 252]}, True),
    "thela": ("gaadi", 2, 2, 3, 3.0, {"pahiye": [[1150, 773, 118]], "bed": [905, 1370, 640], "haath": [1615, 655], "taar": [12, 1275, 1335, 610, 682]}, True),
    "shed": ("imaarat-1", 2, 1, 0, 8.6, {"farsh": [118, 712, 686]}, True),
    "godaam": ("imaarat-1", 2, 1, 1, 10.0, {"farsh": [945, 1560, 648]}, False),
    "dukaan": ("imaarat-2", 2, 1, 0, 5.8, {"farsh": [560, 692, 752], "taak": [165, 540, 606], "shutter": [152, 352, 690, 604]}, False),
    "ghar": ("imaarat-2", 2, 1, 1, 6.6, {"dwaar": [1245, 705]}, False),
    "tractor": ("mod-tractor", 2, 2, 0, 6.2, {"pahiye": [[145, 368, 59], [449, 332, 96], [721, 378, 56]], "bed": [48, 284, 322], "baith": [466, 214]}, "patte"),
    "tanker": ("mod-tanker", 2, 2, 0, 5.9, {"pahiye": [[238, 357, 62], [652, 357, 63]], "bed": [130, 500, 262], "baith": [566, 236], "dhaka": [318, 200], "sheesha": [540, 122, 642, 198]}, False),
    "van": ("mod-van", 2, 2, 0, 4.3, {"pahiye": [[236, 376, 56], [601, 376, 56]], "bed": [150, 440, 330], "baith": [545, 226], "dhaka": [305, 205], "sheesha": [488, 112, 612, 222]}, True),
    "kaarkhana": ("imaarat-3", 2, 1, 0, 10.4, {"farsh": [118, 556, 716], "takhti": [420, 452], "kaam": [660, 610]}, False),
    "kaarkhana_khaali": ("imaarat-3", 2, 1, 0, 10.4, {"farsh": [118, 556, 716], "takhti": [420, 452], "mitao": [524, 463, 760, 742, 800]}, False),      # the same hall without its machine, for one that has a machine of its own
    "haat": ("imaarat-3", 2, 1, 1, 5.8, {"taak": [950, 1560, 612]}, True),
    "baada": ("imaarat-4", 2, 1, 0, 7.6, {"farsh": [118, 716, 668]}, True),
    "daftar": ("imaarat-4", 2, 1, 1, 8.6, {"farsh": [1298, 1580, 613], "taak": [935, 1236, 527]}, False),
    "kanastar": ("saamaan-2", 4, 2, 0, 0.5, {}, True),
    "crate": ("crate", 1, 1, 0, 0.84, {}, True),                     # the empty one with six packets in it (``bhara_crate``)
    "gaanth": ("saamaan-2", 4, 2, 2, 0.86, {}, False),
    "thaan": ("saamaan-2", 4, 2, 3, 0.84, {}, False),
    "peti": ("saamaan-2", 4, 2, 4, 0.8, {}, False),
    "daak": ("saamaan-2", 4, 2, 5, 0.66, {}, False),
    "matka": ("saamaan-2", 4, 2, 6, 0.6, {}, False),
    "tokri": ("saamaan-2", 4, 2, 7, 0.78, {}, False),
    # a machine that is seen at its work: what is poured in above comes out as packets, and these fill a crate (Navin, 29 December 2026: "Machine mein doodh se packet aur packet se crate banne ki process bhi dikhao")
    "mashine": ("mashine-b", 2, 2, 0, 4.3, {"ulta": True, "wide": 680, "kuppi": [678, 49], "kuppi_kinara": [781, 49], "khidki": [586, 269], "khidki_kinara": [650, 269], "munh": [336, 318], "patta": [34, 325], "laal": [745, 217], "hari": [745, 290]}, True),
    "crate_khaali": ("mashine-b", 2, 2, 1, 0.84, {}, True),
    "packet": ("mashine-a", 2, 2, 2, 0.25, {}, False),
    "packet_leta": ("mashine-b", 2, 2, 2, 0.36, {}, False),
    "seedhi": ("seedhi-a", 2, 2, 0, 1.22, {"wide": 240, "paidan": [[205, 296], [360, 204], [585, 116]]}, False),      # the machine is higher than a man: from here his hands reach its funnel
    "kanastar_khaali": ("seedhi-a", 2, 2, 1, 0.82, {}, True),       # emptied: it lies on its side, its mouth open
    "kaagaz_thaila": ("mashine-a", 2, 2, 3, 0.3, {}, False),
    "potli": ("mashine-b", 2, 2, 3, 0.42, {}, False),
    "dher": ("saamaan", 2, 2, 0, 3.6, {}, False),
    "fasal": ("saamaan", 2, 2, 1, 6.4, {}, True),
    "bori": ("saamaan", 2, 2, 2, 0.78, {}, False),
    "thaila": ("saamaan", 2, 2, 3, 0.46, {}, True),
}
# one that goes is drawn from three more sides, on the sheet of its own side (boxes 1 to 3): towards the viewer and to the right, straight at him, away and to the right. So it is seen
# to turn as a real one does (Navin, 30 December 2026: "tempo truck proper tarike se mudte dikhte"). bed: where the tray's mouth lies, from its left, its right, its rim; baith: where he
# who drives sits; sheesha: the glass he is seen through (all in the sheet's pixels; True: whatever is grey and clear in its upper half)
MOD = {"tempo": {"paas": {"bed": [986, 1160, 176], "baith": [1262, 246]}, "aage": {"baith": [418, 690]}, "door": {"bed": [974, 1330, 664], "baith": [1408, 716]}},
       "truck": {"paas": {"bed": [900, 1190, 182], "baith": [1300, 232], "sheesha": True}, "aage": {"baith": [418, 690], "sheesha": True}, "door": {"bed": [940, 1230, 660], "baith": [1400, 700], "sheesha": True}},
       "tractor": {"paas": {"bed": [890, 1140, 246], "baith": [1284, 212]}, "aage": {"baith": [412, 660]}, "door": {"bed": [900, 1150, 730], "baith": [1290, 664]}},
       "van": {"paas": {"baith": [1400, 250], "sheesha": True}, "aage": {"baith": [412, 720], "sheesha": True}, "door": {"baith": [1440, 720], "sheesha": True}},
       "tanker": {"paas": {"baith": [1290, 236], "sheesha": [[1254, 128, 1308, 198], [1326, 116, 1454, 190]]}, "aage": {"baith": [418, 706], "sheesha": [[318, 594, 514, 668]]}, "door": {"baith": [1430, 706], "sheesha": [[1398, 602, 1454, 670]]}},
       "bailgaadi": {"paas": {"bed": [960, 1110, 184]}, "aage": {}, "door": {"bed": [960, 1160, 742]}}}
MOD_DIBBE = {"paas": 1, "aage": 2, "door": 3}
MOD_PATTI = {"bailgaadi": ("mod-bailgaadi", 0.0069, 5.5, 0.5)}      # one whose own side is put together of parts, with its beast: the sheet of the others, metres to a pixel, how long it is, and how far ahead of its cart's middle its own middle lies
# a person's head with each feeling, eight on a sheet; and where his neck ends on it (a share of the box's height), where more than a neck was drawn
CHEHRE = ("aam", "bol", "gol", "khush", "udaas", "pareshan", "hairan", "band")
GALA = {"mahila": 0.838}
BAIL = (("dhad", "sir", "aage_jaangh", "aage_pindli"), ("peeche_jaangh", "peeche_pindli", "poonchh", None))
SAAJ = {"aam": (0, 4.8), "neem": (1, 3.2), "jhaadi": (2, 1.7), "puaal": (3, 2.7), "nal": (4, 1.0), "baad": (5, 1.7), "kuaan": (6, 2.0), "khaat": (7, 1.9)}      # what only stands about: its box in the sheet "saaj-gaon", metres wide
SAAMAAN.update({n: ("saaj-gaon", 4, 2, box, wide, {}, "patte" if n in ("aam", "neem") else n not in ("jhaadi", "puaal")) for n, (box, wide) in SAAJ.items()})
ZAMEEN = {"picture": "zameen-mod", "raaste": [[0.371, 0.451], [0.790, 0.885]], "modh": [0.83, 0.915, 0.99], "dhako": [["jhaadi", 26.75, 13.3]]}      # the ground with its road: where each stretch lies (shares of its height), where the bend begins, its inner and outer edge


class JeetiError(ValueError):
    """This thing cannot be cut or this world cannot be laid out, and why."""


# ---- cutting ---------------------------------------------------------------------------------------------------
def _dibba(rgb, cols: int, rows: int, n: int):
    H, W, _ = rgb.shape
    c, r = n % cols, n // cols
    return round(W * c / cols), round(H * r / rows), rgb[round(H * r / rows):round(H * (r + 1) / rows), round(W * c / cols):round(W * (c + 1) / cols)]


def _kaato(box, holes, name: str = ""):
    """(the thing with what is not it seen through, its corner): white paper that shows inside it is taken out too where the thing has such windows."""
    import numpy as np
    from PIL import Image
    solid = sd._saaf(box)
    if solid.sum() < 0.01 * solid.size:
        raise JeetiError(f"{name}: nothing stands in its box")
    ys, xs = np.where(solid)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    see = solid.copy()
    if holes:
        light = (box.min(axis=2) >= 243) & ((box.max(axis=2) - box.min(axis=2)) <= 8) & solid
        def near(m, r, how):                                         # every cell with all (or any) of the square round it
            for axis in (0, 1):
                pad = np.pad(m, [(r, r) if k == axis else (0, 0) for k in (0, 1)])
                rows = [np.take(pad, np.arange(m.shape[axis]) + k, axis=axis) for k in range(2 * r + 1)]
                m = np.logical_and.reduce(rows) if how == "all" else np.logical_or.reduce(rows)
            return m
        window = near(light, 1 if holes == "patte" else max(3, round(min(box.shape[:2]) * 0.0095)), "all")      # a window is a wide clean piece of paper; the shine on a can is not. Between leaves there are only small ones
        while True:
            more = near(window, 3, "any") & light
            if (more == window).all():
                break
            window = more
        see &= ~window
    cut = np.dstack([box[y0:y1, x0:x1].astype(np.uint8), (sd._narm_kinara(see)[y0:y1, x0:x1] * 255).astype(np.uint8)])
    return Image.fromarray(cut, "RGBA"), (int(x0), int(y0))


def _pahiya(image, c, radius: float, spokes: int, clean) -> tuple:
    """(the cart without its wheel, the wheel alone): a spoked wheel is seen through, so it is built again from its lowest spoke (behind that one is nothing but
    paper) going round, and where it stood the cart's own side is carried on from a clean stretch of it (``clean``: x from, to, y from, to)."""
    import numpy as np
    from PIL import Image
    a = np.asarray(image).copy()
    x, y, R = c[0], c[1], int(round(radius))
    yy, xx = np.mgrid[-R:R + 1, -R:R + 1]
    far, turn = np.hypot(xx, yy), np.degrees(np.arctan2(xx, yy))        # 0: straight down
    wedge = np.mod(turn + 180 / spokes, 360 / spokes) - 180 / spokes
    sx, sy = x + far * np.sin(np.radians(wedge)), y + far * np.cos(np.radians(wedge))
    got = a[np.clip(sy.round().astype(int), 0, a.shape[0] - 1), np.clip(sx.round().astype(int), 0, a.shape[1] - 1)]
    got[..., 3] = np.where(far <= R, got[..., 3], 0)
    x0, x1, y0, y1 = clean
    E = R + 4
    for q in range(max(0, y - E), min(a.shape[0], y + E + 1)):
        half = int((E * E - (q - y) ** 2) ** 0.5)
        for p in range(max(0, x - half), min(a.shape[1], x + half + 1)):
            a[q, p] = a[q, x0 + (p - x + half) % (x1 - x0)] if y0 <= q < y1 else (0, 0, 0, 0)
    return Image.fromarray(a, "RGBA"), Image.fromarray(got.astype(np.uint8), "RGBA")


def _webp(image, *, wide: int) -> dict:
    from PIL import Image
    k = min(1.0, wide / image.width)
    if k < 1:
        image = image.resize((max(1, round(image.width * k)), max(1, round(image.height * k))), Image.LANCZOS)
    save = io.BytesIO()
    image.save(save, "WEBP", quality=86, method=6)
    return {"png": save.getvalue(), "w": image.width, "h": image.height, "k": k}


CRATE_MEIN = [[0.22, 0.34], [0.50, 0.34], [0.78, 0.34], [0.215, 0.62], [0.50, 0.62], [0.785, 0.62]]      # where the foot of each packet stands in a crate, the back row first (shares of the empty crate's picture)


def bhara_crate(sheets):
    """A full crate: six packets in the empty one, as they are seen to come into it."""
    from PIL import Image
    crate, packet = (_kaato_ek(n, sheets) for n in ("crate_khaali", "packet"))
    k = crate.width / SAAMAAN["crate_khaali"][4]
    p = packet.resize((round(SAAMAAN["packet"][4] * k), round(SAAMAAN["packet"][4] * k * packet.height / packet.width)), Image.LANCZOS)
    top = max(0, round(p.height - CRATE_MEIN[0][1] * crate.height))
    out = Image.new("RGBA", (crate.width, crate.height + top), (255, 255, 255, 0))
    for x, y in CRATE_MEIN:
        out.alpha_composite(p, (round(x * crate.width - p.width / 2), top + round(y * crate.height - p.height)))
    out.alpha_composite(crate, (0, top))
    return out


def _kaato_ek(roop: str, sheets):
    """One thing cut from its sheet, nothing else done to it."""
    import numpy as np
    from PIL import Image
    sheet, cols, rows, n, _, _, holes = SAAMAAN[roop]
    picture = sheets(sheet)
    rgb = np.asarray((picture if isinstance(picture, Image.Image) else Image.open(picture)).convert("RGB")).astype(np.int16)
    return _kaato(_dibba(rgb, cols, rows, n)[2], holes, roop)[0]


def _mitao(cut, x0: float, y0: float, x1: float, y1: float, mid: float):
    """The hall without its machine: the other half of the hall, turned over about ``mid`` / 2, laid where the machine stood, its left edge let into the wall."""
    import numpy as np
    from PIL import Image
    a = np.asarray(cut).copy()
    X0, X1, Y0, Y1 = (int(round(v)) for v in (x0, x1, y0, y1))
    xs = np.arange(X0, X1)
    other = a[Y0:Y1, np.clip(np.round(mid - xs).astype(int), 0, a.shape[1] - 1)].astype(float)
    u = np.clip((xs - X0) / 24.0, 0, 1)[None, :, None] * np.clip((np.arange(Y0, Y1) - Y0) / 4.0, 0, 1)[:, None, None]
    a[Y0:Y1, X0:X1] = np.round(a[Y0:Y1, X0:X1] * (1 - u) + other * u).astype(np.uint8)
    return Image.fromarray(a, "RGBA")


def cheez(roop: str, sheets) -> dict:
    """One thing: {"png" (bytes), "w", "h", "m": metres wide, its marks as shares of its own size}. ``sheets``: name -> picture."""
    import numpy as np
    from PIL import Image
    sheet, cols, rows, n, metres, marks, holes = SAAMAAN[roop]
    if roop == "crate":
        full = bhara_crate(sheets)
        return {k: v for k, v in _webp(full, wide=150).items() if k != "k"} | {"m": metres}
    picture = sheets(sheet)
    rgb = np.asarray((picture if isinstance(picture, Image.Image) else Image.open(picture)).convert("RGB")).astype(np.int16)
    x, y, box = _dibba(rgb, cols, rows, n)
    cut, (dx, dy) = _kaato(box, holes, roop)
    wheel = None
    if "taar" in marks:
        n_, a, b, c, d = marks["taar"]
        (px, py, pr), left = marks["pahiye"][0], (x + dx, y + dy)
        cut, wheel = _pahiya(cut, (px - left[0], py - left[1]), pr, n_, (a - left[0], b - left[0], c - left[1], d - left[1]))
    if "mitao" in marks:
        a, b, c, d, mid = marks["mitao"]
        cut = _mitao(cut, a - x - dx, b - y - dy, c - x - dx, d - y - dy, mid - 2 * (x + dx))
    if "sheesha" in marks:
        a, b, c, d = marks["sheesha"]
        cut = _sheesha(cut, a - x - dx, b - y - dy, c - x - dx, d - y - dy)
    ulta = bool(marks.get("ulta"))
    if ulta:
        cut = cut.transpose(Image.FLIP_LEFT_RIGHT)
    got = _webp(cut, wide=marks.get("wide") or (round(metres * 88) if metres > 1 else 150))
    X, Y = (lambda v: round(1 - (v - x - dx) / cut.width if ulta else (v - x - dx) / cut.width, 4)), (lambda v: round((v - y - dy) / cut.height, 4))
    out = {k: got[k] for k in ("png", "w", "h")} | {"m": metres}
    if wheel is not None:
        out["pahiya"] = _webp(wheel, wide=260)["png"]
    for name, v in marks.items():
        if name in ("taar", "ulta", "mitao", "wide", "sheesha"):
            continue
        if name == "pahiye":
            out[name] = [[X(a), Y(b), round(r / cut.width, 4)] for a, b, r in v]
        elif name == "paidan":
            out[name] = [[X(q[0]), Y(q[1])] for q in v]
        elif name in ("bed", "farsh", "taak"):
            out[name] = [X(v[0]), X(v[1]), Y(v[2])]
        elif name == "shutter":
            out[name] = [X(v[0]), Y(v[1]), X(v[2]), Y(v[3])]
        else:
            out[name] = [X(v[0]), Y(v[1])]
    if roop in MOD:
        if roop in MOD_PATTI:
            other, per, *more = MOD_PATTI[roop]
            picture = sheets(other)
            out["mod"] = _mod(roop, np.asarray((picture if isinstance(picture, Image.Image) else Image.open(picture)).convert("RGB")).astype(np.int16), per)
            out["lamba"], out["aage"] = more
        else:
            out["mod"] = _mod(roop, rgb, metres / cut.width)
    return out


def _sheesha(cut, x0: float, y0: float, x1: float, y1: float):
    """A window's grey glass seen through, so that he who drives is seen behind it."""
    import numpy as np
    from PIL import Image
    a = np.asarray(cut).copy()
    box = a[round(y0):round(y1), round(x0):round(x1)]
    rgb = box[..., :3].astype(int)
    glass = (rgb.max(axis=2) - rgb.min(axis=2) < 34) & (rgb.min(axis=2) > 84)
    box[..., 3] = np.where(glass, np.minimum(box[..., 3], 70), box[..., 3])
    return Image.fromarray(a, "RGBA")


def _mod(roop: str, rgb, per: float) -> dict:
    """The same thing from three more sides, at the same size (``per``: metres to one pixel of the sheet)."""
    out = {}
    for name, n in MOD_DIBBE.items():
        x, y, box = _dibba(rgb, 2, 2, n)
        marks = MOD[roop][name]
        cut, (dx, dy) = _kaato(box, "patte" if roop in ("tempo", "tractor", "bailgaadi") else False, f"{roop}, {name}")
        left, top = x + dx, y + dy
        glass = marks.get("sheesha")
        for a, b, c, d in [[left, top, left + cut.width, top + 0.46 * cut.height]] if glass is True else glass or []:
            cut = _sheesha(cut, a - left, b - top, c - left, d - top)
        got, wide = _webp(cut, wide=round(cut.width * per * 88)), cut.width
        out[name] = {k: got[k] for k in ("png", "w", "h")} | {"m": round(wide * per, 3)}
        if "bed" in marks:
            a, b, c = marks["bed"]
            out[name]["bed"] = [round((a - left) / wide, 4), round((b - left) / wide, 4), round((c - top) / cut.height, 4)]
        if "baith" in marks:
            out[name]["baith"] = [round((marks["baith"][0] - left) / wide, 4), round((marks["baith"][1] - top) / cut.height, 4)]
    return out


def chehre(picture, kaun: str = "", *, high: int = 200) -> dict:
    """The eight heads of one person, each as large as the first and hung from the same place at the foot of its neck: {feeling: {"png", "w", "h", "a", "b"}}."""
    import numpy as np
    from PIL import Image
    rgb = np.asarray((picture if isinstance(picture, Image.Image) else Image.open(picture)).convert("RGB")).astype(np.int16)
    out = {}
    for n, name in enumerate(CHEHRE):
        _, _, box = _dibba(rgb, 4, 2, n)
        cut, (_, dy) = _kaato(box, False, f"{kaun}, {name}")
        if kaun in GALA:
            cut = cut.crop((0, 0, cut.width, round(GALA[kaun] * box.shape[0]) - dy))
        k = high / cut.height
        cut = cut.resize((max(1, round(cut.width * k)), high), Image.LANCZOS)
        solid = np.asarray(cut)[..., 3] > 128
        neck = np.where(solid[round(high * 0.93):round(high * 0.98)].any(axis=0))[0]
        save = io.BytesIO()
        cut.save(save, "WEBP", quality=88, method=6)
        out[name] = {"png": save.getvalue(), "w": cut.width, "h": high, "a": [round(float(neck.mean()), 2), high * 0.97], "b": [round(float(neck.mean()) + 0.08 * high, 2), 0.0]}
    return out


def bail(picture) -> dict:
    """The ox, a puppet of seven parts."""
    import numpy as np
    from PIL import Image
    rgb = np.asarray((picture if isinstance(picture, Image.Image) else Image.open(picture)).convert("RGB")).astype(np.int16)
    out = {}
    for r, row in enumerate(BAIL):
        for c, name in enumerate(row):
            if name:
                cut, _ = _kaato(_dibba(rgb, 4, 2, r * 4 + c)[2], False, name)
                got = _webp(cut, wide=300)
                out[name] = {k: got[k] for k in ("png", "w", "h")}
    return out


# ---- a person's walk -------------------------------------------------------------------------------------------
def chaal(frames: int = 24) -> dict:
    """One double step of BIE's own walking body, and how he stands: for each moment every part's joint beside his hip (in shares of his height) and its turn from hanging down
    (degrees anticlockwise), as ``sharir_drishya`` draws it; ``kadam``: how far he goes in it, in heights."""
    h, was = 1.65, {"schema": sharir.SCHEMA, "id": "chaal", "heading": "jeeti", "sharir": {"oonchai": 1.65, "vazan": 62}, "zameen": {"pakad": 0.8, "ghisav": 0.7}}
    run = sharir.chalao(dict(was, kaam=[{"kya": "chalna", "kadam": 6, "lambai": 0.55, "samay": 0.55}]))
    d = sd.tasveer(run, fps=60)
    if run.gira is not None:
        raise JeetiError("the walk ends in a fall")
    thigh, rows, whole = d["ang"].index("jaangh.paas") * 3, d["fr"], round(2 * 0.55 * 60)
    turn = [r[thigh + 2] for r in rows]
    a = next(i for i in range(whole, len(turn)) if turn[i - 1] >= 0 > turn[i])          # past the first steps, before the last
    b = a + whole

    def shape(r):
        return [round(v, 4) for k in range(12) for v in ((r[k * 3] - r[thigh]) / h, r[k * 3 + 1] / h, r[k * 3 + 2])]
    def between(p, q, u):
        near = lambda x, y, k: y + 360 * round((x - y) / 360) if k % 3 == 2 else y
        return [round(x + (near(x, y, k) - x) * u, 4) for k, (x, y) in enumerate(zip(p, q))]
    out = []
    for i in range(frames):                                          # its end is led into its beginning, so that it goes round
        u = i / frames
        out.append(between(shape(rows[round(a + whole * u)]), shape(rows[round(a - whole * (1 - u))]), max(0.0, (u - 0.7) / 0.3)))
    stand = sd.tasveer(sharir.chalao(dict(was, kaam=[{"kya": "khada", "der": 0.3}])), fps=30)["fr"][0]
    return {"ang": d["ang"], "lamba": {k: round(v / h, 4) for k, v in d["lamba"].items()}, "takhna": round(d["takhna"] / h, 4), "kadam": round((rows[b][thigh] - rows[a][thigh]) / h, 4), "fr": out, "khada": shape(stand)}


# ---- a world laid out ------------------------------------------------------------------------------------------
W, H = 40.0, 25.0                               # metres: as wide and as deep as one look takes in
PANKTI = ((7.7, 9.9, 8.95), (17.25, 19.6, 18.55))       # each row of the world: where its houses stand, the way out, the way back
GHAR_X = (5.2, 19.0, 33.0)                      # the first row, from left to right; the second comes back
# what a slip may ask for, each with what the writer is told of it
JAGAHEN = {"khet": "a field", "shed": "an open shed with scales", "godaam": "a godown", "dukaan": "a shop with a counter", "ghar": "a home", "kaarkhana": "a factory", "haat": "a market stall", "baada": "a cattle shed", "daftar": "an office with a counter: bank, post, panchayat"}
CHEEZEIN = {"bori": "a sack", "thaila": "a small bag", "kanastar": "a milk can", "crate": "a crate of milk pouches", "gaanth": "a bale of cotton", "thaan": "a roll of cloth", "peti": "a wooden box", "daak": "a mail bag", "matka": "a water pot", "tokri": "a basket of coal"}
SAWAARI = {"bailgaadi": "an ox cart", "tractor": "with its trolley", "truck": "a lorry", "tanker": "", "van": "", "tempo": "", "paidal": "people on foot, one thing each"}
LAMBAI = {"bailgaadi": 6.6, "truck": 6.4, "tempo": 4.4, "tractor": 6.9, "tanker": 6.6, "van": 5.0, "paidal": 1.15}
HAANKNE = {"bailgaadi": "kisaan", "tractor": "kisaan", "truck": "mazdoor", "tempo": "mazdoor", "tanker": "mazdoor", "van": "mazdoor"}


def _thikana(out: dict, hisse: list, kept: dict, todo) -> dict:
    """{(part, "A" or "B"): x} for carts of the farther row: one stands with its tray near what it loads or unloads, so that who carries a sack in his arms goes a few steps and
    does not run. Where one unloads and another loads the same heap, the heap is laid midway between their two trays."""
    got, half = {}, lambda r: SAAMAAN[r][4] / 2
    tray = lambda r: SAAMAAN[r][4] * (sum(kept[r]["bed"][:2]) / 2 - 0.5)        # from a cart's middle to the middle of its tray (it looks to the right)
    heap = lambda k: out["jagah"][todo(k)[0]]["spots"][todo(k)[1]]
    carts = [h for h in hisse if h.get("gaadi") and h["roop"] != "paidal"]
    row = lambda k: out["ghar"][out["jagah"][todo(k)[0]]["ghar"]]
    for h in carts:
        a = next(iter(h["leta"]))
        g = row(a)
        if g["pankti"]:
            continue
        most = W - 4.6 if row(next(iter(h["deta"])))["pankti"] else W
        lane = next((q for q in carts if a in q["deta"]), None)
        spots, mark = heap(a), kept.get(g["roop"], {}).get("farsh")
        if lane and mark and todo(a)[0] in out["ghar"]:
            front = 3.3 if lane["roop"] == "bailgaadi" else half(lane["roop"])
            wide = front - tray(lane["roop"]) + 0.35 + half(h["roop"]) + tray(h["roop"])
            x0, x1 = (g["x"] - g["m"] / 2 + g["m"] * mark[k] for k in (0, 1))
            left, right = min(p[0] for p in spots), max(p[0] for p in spots)
            mid = min((x0 + x1) / 2, most + tray(h["roop"]) - wide / 2)
            mid = max(x0 + (right - left) / 2 + 0.4, min(x1 - (right - left) / 2 - 0.4, mid))
            for p in spots:
                p[0] = round(p[0] + mid - (left + right) / 2, 2)
            got[(h["id"], "A")] = round(min(most, mid + wide / 2 - tray(h["roop"])), 2)
            got[(lane["id"], "B")] = round(mid - wide / 2 - tray(lane["roop"]), 2)
        else:
            got[(h["id"], "A")] = round(min(most, min(p[0] for p in spots) - 2.0 - tray(h["roop"])), 2)
    return got


def _ghoom(x: float, d: int, y0: float, y1: float) -> list:
    """The round in which one that goes turns about: on past ``x`` the way it goes (``d``), over from the line ``y0`` to the line ``y1``, and back."""
    return [[x + 1.0 * d, y0], [x + 1.9 * d, y0 + (y1 - y0) * 0.28], [x + 1.9 * d, y0 + (y1 - y0) * 0.72], [x + 1.0 * d, y1]]


def naksha(game: dict) -> dict:
    """Where everything of a living world stands and by which way each one goes: the places in the order in which a thing passes them, the first three in the
    farther row, the others in the nearer one, coming back. JeetiError when it does not fit or a thing is not among those BIE keeps."""
    from .saancha import ghatna
    hisse, jagah = game["hisse"], game["jagah"]
    place = lambda key: ghatna._todo(key)[1]
    order, now = [], next((n for n in jagah if not any(place(k) == n for h in hisse for k in h["deta"])), None)
    while now and now not in order:
        order.append(now)
        now = next((place(k) for h in hisse for q in h["leta"] if place(q) == now for k in h["deta"] if place(k) not in order), None)
    if set(order) != set(jagah):
        raise JeetiError(f"not one way through all its places: {', '.join(sorted(set(jagah) - set(order)))} stand off it")
    houses = [n for n in order if jagah[n].get("roop")]
    bad = [str(jagah[n]["roop"]) for n in houses if jagah[n]["roop"] not in JAGAHEN] + [str(h.get("roop")) for h in hisse if h.get("gaadi") and h.get("roop") not in LAMBAI] + [str(c.get("roop")) for c in game["cheez"].values() if c.get("roop") not in CHEEZEIN]
    if bad:
        raise JeetiError(f"BIE keeps no such thing yet: {', '.join(bad)}; it has {', '.join([*JAGAHEN, *LAMBAI, *CHEEZEIN])}")
    if not 3 <= len(houses) <= 5:
        raise JeetiError(f"{len(houses)} places with houses of their own; a world holds three to five")
    out = {"W": W, "H": H, "ghar": {}, "jagah": {}, "gaadi": {}, "hissa": {}}
    row2 = {1: [20.0], 2: [27.4, 8.6]}[len(houses) - 3] if len(houses) > 3 else []
    for n, name in enumerate(houses):
        far = n < 3
        roop, wide = jagah[name]["roop"], 6.6 if jagah[name]["roop"] == "khet" else SAAMAAN[jagah[name]["roop"]][4]
        out["ghar"][name] = {"roop": roop, "x": GHAR_X[n] if far else row2[n - 3], "y": PANKTI[0 if far else 1][0], "m": wide, "pankti": 0 if far else 1}
    keys = sorted({k for h in hisse for k in [*h["leta"], *h["deta"]]})
    kept = json.loads((GHAR / "saamaan.json").read_text(encoding="utf-8"))["cheez"]

    def on(g: dict, mark: str, n: int, step: float) -> list:
        """n spots on a house's floor or its table, from its left, in rows of as many as it is wide."""
        row = kept[g["roop"]]
        a, b = (g["x"] - g["m"] / 2 + g["m"] * row[mark][k] for k in (0, 1))
        y, wide = g["y"] - g["m"] * row["h"] / row["w"] * (1 - row[mark][2]), max(1, min(n, int((b - a) / step + 0.02)))
        if mark == "taak":
            step, wide = (b - a) / n, n
        return [[round(a + (i % wide + 0.5) * step, 2), round(y - 0.5 * (i // wide), 2)] for i in range(n)]
    for name in order:                                               # where what lies there lies
        here = [k for k in keys if place(k) == name]
        near = name if name in out["ghar"] else jagah[name].get("paas")
        if near not in out["ghar"]:
            raise JeetiError(f"{name}: give it a roop, or paas: the place it is part of")
        g = out["ghar"][near]
        spots = {}
        for k in here:
            thing = ghatna._todo(k)[0]
            n = jagah[name]["seat"].get(thing) or 6
            size = SAAMAAN[game["cheez"][thing]["roop"]][4]
            step = size * 1.06
            if g["roop"] == "khet":
                x0, y = g["x"] + 0.4, g["y"] + 0.35
                spots[thing] = [[round(x0 + (i % 4) * step, 2), round(y - 0.55 * (i // 4), 2)] for i in range(n)]
            elif name == near and jagah[name].get("kahan") == "taak" and "taak" in kept[g["roop"]]:
                spots[thing] = on(g, "taak", n, step)
            elif name == near and "farsh" in kept[g["roop"]]:
                spots[thing] = on(g, "farsh", n, step)
            else:                                                    # beside the house, at its right; at a shop before it, for he who serves there fetches it himself
                x0, y = (g["x"] - g["m"] / 2 + g["m"] * kept[g["roop"]]["shutter"][2] + size / 2 + 0.75, g["y"] + 0.4) if "shutter" in kept[g["roop"]] else (g["x"] + g["m"] / 2 + 0.45, g["y"] + 0.12)
                spots[thing] = [[round(x0 + (i % 4) * step, 2), round(y - 0.5 * (i // 4), 2)] for i in range(n)]
        keeper = next((h["naam"] for h in hisse if name in out["ghar"] and not h.get("gaadi") and place(next(iter(h["deta"]))) == name), None)
        out["jagah"][name] = {"takhti": keeper, "spots": spots, "ghar": near, "naam": jagah[name]["naam"], "seat": jagah[name]["seat"]}
    thikana = _thikana(out, hisse, kept, lambda k: (place(k), ghatna._todo(k)[0]))
    for h in hisse:
        a, b = (next(iter(h[side])) for side in ("leta", "deta"))
        at = [out["jagah"][place(k)] for k in (a, b)]
        g, q = out["ghar"][at[0]["ghar"]], out["ghar"][at[1]["ghar"]]
        if not h.get("gaadi"):
            out["hissa"][h["id"]] = {"ghar": at[0]["ghar"], "disha": 1}
            if h.get("mashine"):                                      # it stands in the hall, filled at its left and giving at its right, the way everything goes
                if g["roop"] != "kaarkhana" or game["cheez"][ghatna._todo(b)[0]]["roop"] != "crate" or h["mashine"].get("banta") != "packet":
                    raise JeetiError(f"{h['naam']}: BIE keeps one machine that is seen at its work: it stands in a kaarkhana, makes \"packet\" and fills a crate with them")
                g["roop"] = "kaarkhana_khaali"
                out["hissa"][h["id"]]["mashine"] = {"x": round(g["x"] - g["m"] / 2 + 3.7, 2), "y": round(g["y"] - 0.38, 2), "kitne": int(h["mashine"].get("kitne") or 6)}
            continue
        roop = h["roop"]
        way, back = PANKTI[q["pankti"]][1:]
        d = 1 if q["pankti"] == 0 else -1
        if roop == "paidal":
            A, B = [g["x"] + g["m"] * -0.06, g["y"] + 0.55], [q["x"] + q["m"] / 2 + 0.2, q["y"] + 0.75]
            raah = [A, [A[0] + 2.2 * d, way - 0.5], [B[0] - 2.6 * d, way - 0.5], B]
            wapas = [B, [B[0] - 2.6 * d, back - 0.15], [A[0] + 2.2 * d, back - 0.15], A]
        elif g["pankti"] == q["pankti"]:
            brought = any(q_.get("gaadi") and out["jagah"][place(next(iter(q_["deta"])))]["ghar"] == at[0]["ghar"] for q_ in hisse)      # where one unloads before this house another loads at its far side
            A, B = [g["x"] + (3.4 if brought else -1.9) * d, way], [q["x"] - (q["m"] * 0.32 + (2.6 if roop == "bailgaadi" else 0.4)) * d, way]
            A[0], B[0] = thikana.get((h["id"], "A"), A[0]), thikana.get((h["id"], "B"), B[0])
            raah = [A, B]
            wapas = [B, *_ghoom(B[0], d, way, back), [B[0] - 2.2 * d, back], [A[0] + 2.2 * d, back], *_ghoom(A[0], -d, back, way), A]
        else:                                                        # round the bend at the right
            near, far = PANKTI[1], PANKTI[0]
            A, B = [thikana.get((h["id"], "A"), min(g["x"] + 2.6, W - 4.6)), far[1]], [q["x"] + q["m"] / 2 + 0.6, near[1]]
            raah = [A, [W - 4.0, far[1] + 0.5], [W - 1.9, far[1] + 2.4], [W - 1.2, (far[1] + near[1]) / 2], [W - 1.9, near[1] - 2.4], [W - 4.0, near[1] - 0.4], [W - 6.4, near[1]], B]
            wapas = [B, *_ghoom(B[0], -1, near[1], near[2]), [B[0] + 2.6, near[2]], [W - 6.6, near[2]], [W - 3.9, near[2] - 1.4], [W - 2.7, (far[1] + near[1]) / 2], *([p for p in ([W - 3.8, far[1] + 1.3], [W - 6.0, far[2] + 0.1]) if p[0] > A[0] + 1.8]), [A[0] + 1.4, far[2] + 0.1], *_ghoom(A[0], -1, far[2] + 0.1, far[1]), A]
        two = lambda pts: [[round(x, 2), round(y, 2)] for x, y in pts]
        out["gaadi"][h["id"]] = {"roop": roop, "kaun": h.get("kaun") or HAANKNE.get(roop) or "mahila", "A": two([A])[0], "B": two([B])[0], "raah": two(raah), "wapas": two(wapas), "disha": [1 if g["pankti"] == 0 else -1, d], "lamba": LAMBAI[roop]}
    out["saaj"] = _saaj(out)
    out["zameen"] = {"picture": ZAMEEN["picture"], "h": round(W * 9 / 16, 2)}
    return out


def _saaj(m: dict) -> list:
    """What only stands about, where nothing else does: [[what, x, y, how large]]."""
    out = [[n, x, y, 1.0] for n, x, y in ZAMEEN["dhako"]]                # flowers of the ground's own that would seem to grow on a roof
    for row, tries in ((0, ("aam", "neem", "puaal", "jhaadi")), (1, ("kuaan", "neem", "khaat", "aam", "jhaadi", "baad"))):
        full = sorted([g["x"] - g["m"] / 2 - 0.3, g["x"] + g["m"] / 2 + 0.3] for g in m["ghar"].values() if g["pankti"] == row)
        full += [[min(p[0] for p in q) - 0.6, max(p[0] for p in q) + 0.6] for n, j in m["jagah"].items() for q in j["spots"].values() if m["ghar"][j["ghar"]]["pankti"] == row]
        full.sort()
        x, n = 0.4, 0
        for a, b in [*full, [W - (1.0 if row == 0 else 5.4), W]]:
            while n < 40 and a - x > 1.7:
                what = next((t for t in tries[n % len(tries):] + tries[:n % len(tries)] if SAAJ[t][1] <= a - x), None)
                n += 1
                if not what:
                    break
                wide = SAAJ[what][1]
                out.append([what, round(x + wide / 2, 2), round(PANKTI[row][0] - 0.75 + 0.35 * (n % 3), 2), 1.0])
                x += wide + 0.7 + 0.9 * (n % 2)
            x = max(x, b)
    return out


def rakho(sheets, putle: dict, sir: dict, out: Path = GHAR) -> dict:
    """The kept cut-outs, made once from the sheets the picture maker drew (``sheets``: name -> picture; ``putle``: {kaun: picture}; ``sir``: {kaun: the sheet of his heads}): every thing, puppet and the ground as a small
    picture, and ``saamaan.json`` with what the eye must know of each."""
    from PIL import Image
    out.mkdir(parents=True, exist_ok=True)
    kept, seen = {"schema": "bie.jeeti-saamaan/1", "cheez": {}, "putla": {}, "bail": {}}, {}

    def write(name: str, data: bytes) -> str:
        (out / name).write_bytes(data)
        seen[name] = len(data)
        return name
    for roop in SAAMAAN:
        row = cheez(roop, sheets)
        kept["cheez"][roop] = _likho(roop, row, write)
    for kaun, picture in putle.items():
        kept["putla"][kaun] = {}
        for n, part in sd.kaato(picture, high=200).items():
            small = _webp(Image.open(io.BytesIO(part["png"])), wide=400)
            kept["putla"][kaun][n] = {"png": write(f"{kaun}-{n}.webp", small["png"]), "w": part["w"], "h": part["h"], **{q: [round(v, 2) for v in part[q]] for q in ("a", "b")}}
        kept["putla"][kaun].update(_sir(kaun, sir[kaun], write))
    for n, part in bail(sheets("bail")).items():
        kept["bail"][n] = {"png": write(f"bail-{n}.webp", part["png"]), "w": part["w"], "h": part["h"]}
    ground = io.BytesIO()
    picture = sheets(ZAMEEN["picture"])
    (picture if isinstance(picture, Image.Image) else Image.open(picture)).convert("RGB").save(ground, "WEBP", quality=84, method=6)
    kept["zameen"] = write("zameen.webp", ground.getvalue())
    (out / "saamaan.json").write_text(json.dumps(kept, ensure_ascii=False, indent=1), encoding="utf-8")
    return seen


def _likho(roop: str, row: dict, write) -> dict:
    """A thing's row with its pictures laid down as files: its own, its wheel, and what it is from its other sides."""
    out = {k: write(f"{roop}{'' if k == 'png' else '-' + k}.webp", v) if isinstance(v, bytes) else v for k, v in row.items()}
    if "mod" in out:
        out["mod"] = {n: dict(q, png=write(f"{roop}-{n}.webp", q["png"])) for n, q in out["mod"].items()}
    return out


def _sir(kaun: str, picture, write) -> dict:
    """{"sir": his head as it mostly is, "chehre": {feeling: his head}}."""
    rows = {n: dict(q, png=write(f"{kaun}-sir{'' if n == 'aam' else '-' + n}.webp", q["png"])) for n, q in chehre(picture, kaun).items()}
    return {"sir": rows["aam"], "chehre": {n: q for n, q in rows.items() if n != "aam"}}


def jodo(sheets, roop: list, out: Path = GHAR, sir: dict | None = None) -> dict:
    """Only these things cut and put beside those that are kept already; ``sir``: {kaun: the sheet of his heads}, for people that have but one."""
    kept, seen = json.loads((out / "saamaan.json").read_text(encoding="utf-8")), {}

    def write(name: str, data: bytes) -> str:
        (out / name).write_bytes(data)
        seen[name] = len(data)
        return name
    for n in roop:
        kept["cheez"][n] = _likho(n, cheez(n, sheets), write)
    for kaun, picture in (sir or {}).items():
        kept["putla"][kaun].update(_sir(kaun, picture, write))
    kept["cheez"] = {n: kept["cheez"][n] for n in SAAMAAN if n in kept["cheez"]}
    (out / "saamaan.json").write_text(json.dumps(kept, ensure_ascii=False, indent=1), encoding="utf-8")
    return seen


def saaman(khel: list, ghar: Path = GHAR) -> dict | None:
    """The kept pictures that the living worlds among these games need: {"cheez": {roop: ...}, "putla": {kaun: ...}, "bail", "chaal", "zameen"}; None when none of them is one."""
    maps = [(g, g["manch"]) for g in khel if g["duniya"] == "jeeti"]
    if not maps:
        return None
    kept = json.loads((ghar / "saamaan.json").read_text(encoding="utf-8"))
    need, people, ox = set(), set(), False
    for game, m in maps:
        need |= {g[0] for g in m["saaj"]} | {g["roop"] for g in m["ghar"].values()} | {g["roop"] for g in m["gaadi"].values()} | {c["roop"] for c in game["cheez"].values() if c.get("roop")}
        people |= {g["kaun"] for g in m["gaadi"].values()} | ({"mazdoor"} if any(g["roop"] != "paidal" for g in m["gaadi"].values()) else set())
        if any(h.get("mashine") for h in m["hissa"].values()):
            need |= {"mashine", "crate_khaali", "packet", "packet_leta", "seedhi", "kanastar_khaali"}
        ox = ox or any(g["roop"] == "bailgaadi" for g in m["gaadi"].values())
    if "khet" in need:
        need |= {"fasal", "dher"}
    src = lambda name: "data:image/webp;base64," + base64.b64encode((ghar / name).read_bytes()).decode()

    def with_pictures(row):
        return {k: src(v) if isinstance(v, str) and v.endswith(".webp") else with_pictures(v) if isinstance(v, dict) else v for k, v in row.items()}
    return {"cheez": {n: with_pictures(kept["cheez"][n]) for n in sorted(need - {"khet", "paidal"})}, "putla": {k: {n: with_pictures(p) for n, p in kept["putla"][k].items()} for k in sorted(people)},
            "bail": {n: with_pictures(p) for n, p in kept["bail"].items()} if ox else None, "chaal": chaal(), "zameen": src(kept["zameen"]), **({"crate_mein": CRATE_MEIN} if "mashine" in need else {})}
