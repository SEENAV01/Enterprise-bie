"""A run of a body (``saancha/sharir``) made ready to be drawn: a puppet's parts, joined and turned by the run (29 December 2026).

The model says where each joint is and how each part is turned; here each part is a picture, cut from one sheet that BIE itself orders
(``hukm``): a puppet's head, trunk, upper arm, forearm, thigh, lower leg and shoe, each alone in its box. ``kaato`` finds each part in its
box, takes the ground off it and finds its two joints from its own shape: where it is rounded, near its ends. The parts are drawn as long
as the model says that part of him is, so the picture never bends the run.

``tasveer`` gives the frames of a run, few numbers a frame, and with them the words of the push, chosen by code from the run at every
moment: the ground pushed back, pushed ahead (he slows), or giving nothing. When the push turns round, the words turn with it. What is shown of
a push is its mean over a little more than a tenth of a second, in the arrow and in the words alike. An arrow
stands where the push is, on his sole and on the ground under it, never at his middle."""
from __future__ import annotations

import base64
import io

from .saancha import sharir

DIBBE = (("sir", "dhad", "baazu", "kalai"), ("jaangh", "pindli", "pair", None))
PUTLE = {"ladka": ("boy", "short neat black hair", "a plain mustard yellow T-shirt", "plain dark blue trousers", "bright orange canvas shoe with a dark sole"),
         "ladki": ("girl", "black hair in one short ponytail", "a plain teal green T-shirt", "plain maroon trousers", "bright violet canvas shoe with a dark sole")}
# where a part's joints are, as shares of the part's own box from its top: (across, down) of the joint it hangs from and of the one beyond
JODE = {"sir": ((0.42, 0.97), (0.5, 0.0)), "dhad": ((0.5, 0.92), (0.5, 0.09)), "baazu": ((0.5, 0.16), (0.5, 0.92)), "kalai": ((0.5, 0.07), (0.5, 0.99)),
        "jaangh": ((0.5, 0.13), (0.5, 0.93)), "pindli": ((0.5, 0.08), (0.5, 0.97))}
FPS = 30
SEEDHE = ("kood", "baithna", "uthna")            # what he does goes up and down: the push to look at is the one that bears him
JHATKA = round(0.2 / sharir.H)                    # a foot's rocking in place is over in this many ticks: it is not a slip
AANKH_DER = round(0.07 / sharir.H)                # a push is shown as its mean over this many ticks each way: one that turns and turns back within a tenth of a second is no push the eye can follow
PADHO = 0.24                                    # s of the run: the shortest time for which words stand
THODA = 12.0                                    # N: a push along the ground smaller than this is not drawn as one


class DrishyaError(ValueError):
    """This cannot be drawn, and why."""


def hukm(kaun: str) -> str:
    """The order for one puppet's sheet."""
    if kaun not in PUTLE:
        raise DrishyaError(f"kaun: {kaun!r} is not one of {', '.join(PUTLE)}")
    who, hair, shirt, pants, shoe = PUTLE[kaun]
    return f"""The parts of one stop-motion puppet, laid out apart from each other to be joined later: a cheerful Indian school {who} of about twelve, soft matt clay-like finish, gentle daylight, the same light on every part. Every part is seen exactly from its side, as when the puppet faces RIGHT. 16:9, plain pure white ground, divided exactly into eight equal boxes, four in a row and two rows, by thin light grey lines. One part alone in each box, whole, in the middle, standing exactly upright, filling about four fifths of the box's height, touching no line:
- TOP ROW, box 1: the head with its neck, in true profile facing right, {hair}, calm open eye
- TOP ROW, box 2: the trunk from the shoulders to the hips in {shirt}, with no arms, no legs and no head, rounded at both ends
- TOP ROW, box 3: one upper arm in the short sleeve of the same shirt, hanging straight down, from shoulder to elbow only, rounded at both ends
- TOP ROW, box 4: one bare forearm with its hand, hanging straight down, the fingers together, the back of the hand to the viewer, rounded at the elbow end
- BOTTOM ROW, box 1: one thigh in {pants}, straight down, from hip to knee only, rounded at both ends
- BOTTOM ROW, box 2: one lower leg in the same trousers, straight down, from knee to ankle only, rounded at both ends
- BOTTOM ROW, box 3: one {shoe}, in true profile, its toe pointing RIGHT, its sole flat and level
- BOTTOM ROW, box 4: empty
The parts are a puppet's, clean and friendly; every end is a smooth rounded cloth or clay end.
DO NOT paint: strings, pins, holes, letters, numbers, labels, arrows, shadows on the ground."""


def kaato(picture, *, high: int = 420) -> dict:
    """The puppet's parts from its sheet: {part: {"png": bytes, "w", "h" (pixels), "a": [x, y], "b": [x, y]}}, ``a`` the joint it hangs from,
    ``b`` the one beyond it (of the shoe: its heel and its toe, on the ground)."""
    import numpy as np
    from PIL import Image
    image = picture if isinstance(picture, Image.Image) else Image.open(picture)
    rgb = np.asarray(image.convert("RGB")).astype(np.int16)
    H, W, _ = rgb.shape
    out = {}
    for r, row in enumerate(DIBBE):
        for c, name in enumerate(row):
            if not name:
                continue
            x0, x1, y0, y1 = round(W * c / 4), round(W * (c + 1) / 4), round(H * r / 2), round(H * (r + 1) / 2)
            box = rgb[y0:y1, x0:x1]
            solid = _saaf(box)
            ys, xs = np.where(solid)
            if len(ys) < 0.02 * solid.size:
                raise DrishyaError(f"{name}: nothing stands in its box")
            top, bottom, left, right = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
            if (bottom - top) < (0.25 if name == "pair" else 0.45) * box.shape[0]:
                raise DrishyaError(f"{name}: too small in its box")
            cut = np.dstack([box[top:bottom, left:right].astype(np.uint8), (_narm_kinara(solid)[top:bottom, left:right] * 255).astype(np.uint8)])
            part = Image.fromarray(cut, "RGBA")
            w, h = part.size
            k = min(1.0, high / max(w, h))
            if k < 1:
                part = part.resize((max(1, round(w * k)), max(1, round(h * k))), Image.LANCZOS)
            a, b = _jod(name, solid[top:bottom, left:right])
            save = io.BytesIO()
            part.save(save, "PNG", optimize=True)
            out[name] = {"png": save.getvalue(), "w": part.size[0], "h": part.size[1], "a": [a[0] * part.size[0], a[1] * part.size[1]], "b": [b[0] * part.size[0], b[1] * part.size[1]]}
    return out


def _saaf(box):
    """What is not the plain ground: the ground is what is nearly its colour and reaches the box's edge; the one largest thing stays."""
    import numpy as np
    h, w, _ = box.shape
    edge = np.concatenate([box[2:12].reshape(-1, 3), box[-12:-2].reshape(-1, 3), box[:, 4:12].reshape(-1, 3), box[:, -12:-4].reshape(-1, 3)])
    ground = np.median(edge, axis=0)
    far = np.abs(box - ground).max(axis=2)
    like = far < 13                                                  # a white shoe on white ground is told by its shade
    margin = max(3, round(min(h, w) * 0.012))                        # the grey lines between the boxes
    like[:margin], like[-margin:], like[:, :margin], like[:, -margin:] = True, True, True, True
    out = np.zeros((h, w), bool)
    out[0], out[-1], out[:, 0], out[:, -1] = True, True, True, True
    while True:                                                      # the ground, grown in from the edge
        grown = out.copy()
        grown[1:] |= out[:-1]
        grown[:-1] |= out[1:]
        grown[:, 1:] |= out[:, :-1]
        grown[:, :-1] |= out[:, 1:]
        for axis in (0, 1):                                          # whole runs at once, so that it is quick
            for flip in (False, True):
                g, l = (np.flip(grown, axis), np.flip(like, axis)) if flip else (grown, like)
                g = _daud(g & l, l, axis)
                grown |= np.flip(g, axis) if flip else g
        grown &= like
        if (grown == out).all():
            break
        out = grown
    return _sabse_bada(~out)


def _daud(seed, free, axis):
    """Every free cell that a seed before it in its run reaches along the axis."""
    import numpy as np
    s, f = (seed, free) if axis == 0 else (seed.T, free.T)
    n = np.arange(s.shape[0])[:, None]
    last_seed = np.maximum.accumulate(np.where(s, n, -1), axis=0)
    last_wall = np.maximum.accumulate(np.where(f, -1, n), axis=0)
    got = f & (last_seed > last_wall)
    return got if axis == 0 else got.T


def _sabse_bada(mask):
    """The one largest joined thing of a mask."""
    import numpy as np
    left, best = mask.copy(), None
    size = 0
    while left.any():
        if best is not None and left.sum() <= size:
            break
        y, x = np.argwhere(left)[len(np.argwhere(left)) // 2]
        got = np.zeros_like(mask)
        got[y, x] = True
        while True:
            new = got.copy()
            for axis in (0, 1):
                for flip in (False, True):
                    g, l = (np.flip(new, axis), np.flip(left, axis)) if flip else (new, left)
                    g = _daud(g, l, axis)
                    new |= np.flip(g, axis) if flip else g
            if (new == got).all():
                break
            got = new
        if got.sum() > size:
            size, best = got.sum(), got
        left &= ~got
    return best if best is not None else mask


def _narm_kinara(mask):
    """The mask with its rim taken in by a pixel and made soft."""
    import numpy as np
    m = mask.astype(float)
    p = np.pad(m, 1)
    near = sum(p[1 + dy:p.shape[0] - 1 + dy, 1 + dx:p.shape[1] - 1 + dx] for dy in (-1, 0, 1) for dx in (-1, 0, 1)) / 9
    return np.where(mask, np.clip((near - 0.45) / 0.5, 0, 1), 0.0)


def _jod(name: str, solid) -> tuple:
    """A part's two joints, as shares of its own size: down as ``JODE`` says, across in the middle of the part at that height."""
    import numpy as np
    h, w = solid.shape
    if name == "pair":
        return (0.0, 1.0), (1.0, 1.0)
    out = []
    for x, y in JODE[name]:
        row = np.where(solid[min(h - 1, int(y * h))])[0]
        out.append((((row.min() + row.max() + 1) / 2 / w) if len(row) else x, y))
    return tuple(out)


# ---- the frames ------------------------------------------------------------------------------------------------
KAHO = {"aage": "Pair zameen ko peeche dhakelta hai, zameen use aage.", "peeche": "Pair zameen ko aage dhakelta hai, zameen use peeche rokti hai.",
        "kuchh_nahi": "Zameen ke saath koi dhakka nahi: pair bas phisalta hai.", "khada": "Woh {khada} hai: zameen sirf uska vazan uthaati hai.",
        "hawa": "Woh hawa mein hai: ab use koi nahi dhakelta.", "gira": "Uska beech pairon se bahar chala gaya: woh gir {raha} hai.",
        "pada": "Woh {gir}.", "phisalti": "Woh {gir}, phir bhi {phisal} ja {raha} hai: use rokne wala koi nahi.",
        "wapas": "Woh wapas zameen par {aa} hai.",
        "neeche": "Woh ghutne mod kar neeche {jaata} hai.", "upar": "Woh zameen ko zor se neeche {dhakelta} hai, zameen use upar."}
ULTA = "Ab ulta: "                              # said first where the push has just turned round
SHABD = {"ladka": {"khada": "khada", "raha": "raha", "jaata": "jaata", "aa": "aa gaya", "gir": "gir gaya", "phisal": "phisalta", "dhakelta": "dhakelta"},
         "ladki": {"khada": "khadi", "raha": "rahi", "jaata": "jaati", "aa": "aa gayi", "gir": "gir gayi", "phisal": "phisalti", "dhakelta": "dhakelti"}}


def kaho(word: str, kaun: str = "ladka") -> str:
    """The words of one moment, for him or for her."""
    return KAHO[word].format(**SHABD[kaun])


def _haal(p: dict, F: float, N: float, mu: float, vazan: float = 0.0, gira: bool = False) -> str:
    """What the ground does with him at this tick, in one word. ``vazan``: his weight (N), where what he does goes up and down; ``gira``: he falls in this run."""
    if gira and not p["tika"] and abs(p["zyada"]) > 6:
        down = any(v["F"][1] > 5 for k, v in p["chhua"].items() if not k.startswith("pair."))
        return "gira" if not down or abs(p["vy"]) > 0.15 else "phisalti" if abs(p["vx"]) > 0.3 else "pada"
    if N < 5:
        return "hawa"
    if vazan:
        return "upar" if N > 1.12 * vazan else "neeche" if p["vy"] < -0.05 else "khada" if abs(p["vy"]) < 0.03 else ""
    if F > THODA:
        return "aage"
    if F < -THODA:
        return "peeche"
    moving = max(abs(p["vx"]), *(abs(v) for v in p.get("_paon", (0.0,))))
    return "kuchh_nahi" if mu * N < THODA and moving > 0.03 else "khada" if moving < 0.05 else ""


def tasveer(run: sharir.Chaal, *, kaun: str = "ladka", fps: int = FPS) -> dict:
    """The run as frames: {"fps", "T", "ang": the parts in the order they are drawn, "lamba": each part's length (m), "fr": rows of numbers,
    "kaho": [[from (s), words]], "gira", "seedha": the push to be shown is the one up and down}. A row is x and y of each part's joint and its turn from hanging down (degrees anticlockwise), then the middle (x, y), the push
    on his nearer and his farther foot (N along the ground, N borne, where it is), then the thing under his hands (how far it has gone, what his hands give)."""
    step = 1 / fps / sharir.H
    n = int((len(run.pal) - 1) / step + 1e-9) + 1
    index = {a["id"]: i for i, a in enumerate(run.parts)}
    order = ["baazu.door", "kalai.door", "jaangh.door", "pindli.door", "pair.door", "jaangh.paas", "pindli.paas", "pair.paas", "sir", "dhad", "baazu.paas", "kalai.paas"]
    mu = float((run.model.get("zameen") or {}).get("pakad") or 0)
    push = {}                                                        # each foot's push at every tick, as the eye takes it: over a little time
    for s in sharir.TARAF:
        raw = [[sum(p["chhua"][f"pair.{s}.{w}"]["F"][k] for w in ("edi", "panja")) for k in (0, 1)] for p in run.pal]
        upto = [[0.0, 0.0]]
        for f, n_ in raw:
            upto.append([upto[-1][0] + f, upto[-1][1] + n_])
        push[s] = [[0.0, 0.0] if raw[i][1] < 5 else [(upto[min(len(raw), i + AANKH_DER + 1)][k] - upto[max(0, i - AANKH_DER)][k]) / (min(len(raw), i + AANKH_DER + 1) - max(0, i - AANKH_DER)) for k in (0, 1)] for i in range(len(raw))]
    seedha = any(k.get("kya") in SEEDHE for k in run.model.get("kaam") or [])
    pada = next((i for i, p in enumerate(run.pal) if any(v["F"][1] > 5 for k, v in p["chhua"].items() if not k.startswith("pair."))), len(run.pal))      # from when he lies on more than his feet: the arrows are of a foot's push, and would tell half of it
    rows, said, now = [], [], None
    for k in range(n):
        i = min(len(run.pal) - 1, round(k * step))
        p, q = run.pal[i], run.pal[max(0, i - JHATKA)]
        p = dict(p, _paon=[(p["chhua"][f"pair.{s}.edi"]["kahan"][0] - q["chhua"][f"pair.{s}.edi"]["kahan"][0]) / max(1, i - max(0, i - JHATKA)) / sharir.H for s in sharir.TARAF])
        row = []
        for name in order:
            j = index[name]
            if name.startswith("pair"):
                row += [*p["chhua"][name + ".edi"]["kahan"], p["kon"][j]]
            else:
                row += [*p["jod"][j], (p["kon"][j] + 90 + 180) % 360 - 180 if name not in ("sir", "dhad") else p["kon"][j] - 90]
        row += [p["x"], p["y"]]
        for s in sharir.TARAF:
            two = [p["chhua"][f"pair.{s}.{w}"] for w in ("edi", "panja")]
            N = sum(v["F"][1] for v in two)
            at = sum(v["F"][1] * v["kahan"][0] for v in two) / N if N > 1 else sum(v["kahan"][0] for v in two) / 2
            row += [*(push[s][i] if i < pada else (0.0, 0.0)), at]
        row += [p["cheez"]["x"], p["cheez"]["F"]] if p["cheez"] else [0.0, 0.0]
        rows.append([round(v, 3 if abs(v) < 20 else 1) for v in row])
        word = _haal(p, *(sum(push[s][i][k] for s in sharir.TARAF) for k in (0, 1)), mu, run.mass * 9.8 if seedha else 0.0, run.gira is not None)
        if seedha and now in ("hawa", "wapas") and word not in ("hawa", "gira"):
            word = "wapas"                                           # come down again: what he did before does not begin anew
        if now in ("pada", "phisalti") and word not in ("pada", "phisalti"):
            word = ""                                                # he is down: he does not begin to fall again
        if word and word != now:
            said.append([round(k / fps, 2), word])
            now = word
    held = []                                                        # words that would be gone before they are read are not put up: the ones before them stay, and the last ones stand to the end
    for i, (at, word) in enumerate(said):
        if i + 1 == len(said) or said[i + 1][0] - at >= PADHO:
            if not held or held[-1][1] != word:
                held.append([at if held else 0.0, word])
    said = [[at, ULTA + kaho(w, kaun)[0].lower() + kaho(w, kaun)[1:] if w == "peeche" and i and held[i - 1][1] == "aage" else kaho(w, kaun)] for i, (at, w) in enumerate(held)]
    return {"fps": fps, "T": (n - 1) / fps, "ang": order, "lamba": {a["kism"]: a["lambai"] for a in run.parts}, "takhna": sharir.TAKHNA[0] * float(run.model["sharir"]["oonchai"]),
            "oonchai": float(run.model["sharir"]["oonchai"]), "fr": rows, "kaho": said, "gira": run.gira, "seedha": seedha,
            "cheez": {"mass": run.model["cheez"]["mass"], "x": run.pal[0]["cheez"]["kahan"][0], "y": run.pal[0]["cheez"]["kahan"][1]} if run.model.get("cheez") else None}


def zameen(picture, *, wide: int = 1280) -> dict:
    """A picture of the ground as the page uses it: {"src": its data: address, "lakeer": how far down the ground begins, 0 to 1}. It begins at the
    lowest level line where the picture changes all along: the road's edge (not the field's behind it), the ice's far edge. So his feet stand on it."""
    import numpy as np
    from PIL import Image
    image = (picture if isinstance(picture, Image.Image) else Image.open(picture)).convert("RGB")
    a = np.asarray(image.resize((160, 90), Image.BILINEAR)).astype(float)
    rows = np.median(a, axis=1)
    lo, hi = 45, 80                                                 # half way down to nine tenths
    jump = [np.abs(rows[y + 1:y + 3].mean(axis=0) - rows[y - 1:y + 1].mean(axis=0)).sum() for y in range(lo, hi)]      # sharp, not a slow change of shade
    great = [i for i, v in enumerate(jump) if v >= max(24, 0.35 * max(jump))] or [0]
    first = great[-1]
    while first - 1 in great:                                       # the last stretch of change, and in it the middle of its height
        first -= 1
    at = lo + first + int(np.argmax(jump[first:great[-1] + 1]))
    if max(jump) < 24:
        raise DrishyaError("the picture has no ground: nothing in it changes all along one level line in its lower half")
    small = image.resize((wide, round(image.height * wide / image.width)), Image.LANCZOS)
    save = io.BytesIO()
    small.save(save, "JPEG", quality=84)
    return {"src": "data:image/jpeg;base64," + base64.b64encode(save.getvalue()).decode(), "lakeer": round((at + 1) / 90, 3)}


def data(png: bytes) -> str:
    return "data:image/png;base64," + base64.b64encode(png).decode()
