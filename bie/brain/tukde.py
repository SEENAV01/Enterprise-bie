"""What breaks off falls (2 January 2027, 22:05 and 22:18; NIYAM TG-269).

Navin of a river bank whose overhang was wiped away and a stick that was bent into two halves: it "ai created lagta hai". Nothing that breaks goes from the one form to the other through forms between them: it parts at once, and each
piece goes its own way, whole, under its own weight. So where a later state shows pieces at places where there were none, they are taken to be pieces of what is gone from above them: each is cut out of the picture before, and out of
the one after; how it has turned on the way is found from the two; and it goes that one turn, slow first and then ever quicker, as what falls does, lands, and throws up a little of what it falls on.

No thing is named. What is thing and what is ground is told by the other states of the same picture: where one of them shows there what the first shows, the first shows the ground (``gawah``).
"""
from __future__ import annotations

from .beech import H, W, _k

CHHOTA = .0035             # no piece is smaller than this share of the picture
NEECHE = .05               # so much of the picture's height lower it has come, or it has not fallen
KITNE = 44                 # pictures between the two: a fall is quick, and is seen only when it has enough of them
SHURU, GIRE = .30, .24     # of the time from the one state to the other: when it lets go, and how long it falls


def _bina(image):
    import cv2
    return cv2.GaussianBlur(cv2.cvtColor(image.astype("float32") / 255, cv2.COLOR_BGR2LAB), (0, 0), 2.2)


def gawah(a, b, pehle: list, baad: list) -> tuple:
    """(where the first shows a thing and the second the ground, where the second shows a thing and the first the ground, where the one look of it has given place to the other for good, where they differ at all). ``pehle``, ``baad``: the states before the two and after them."""
    import cv2
    import numpy as np

    from . import ek_zameen
    d = ek_zameen.badla(a, b, 1) > 0
    la, lb, seen = _bina(a), _bina(b), [_bina(o) for o in [*pehle, *baad]]
    far = lambda x, y: np.linalg.norm(x - y, axis=2)
    ground_a, ground_b = (np.min([far(x, o) for o in seen], axis=0) if seen else np.full((H, W), 99.0) for x in (la, lb))
    lost = d & (ground_b + 3 < ground_a) & (ground_b < 11)
    new = d & ~lost & (ground_b > 9)                     # it stands there in this state alone
    return lost, new, d & ~lost & ~new, d


def _saaf(m, n: int = 7):
    import cv2
    import numpy as np
    return cv2.morphologyEx(cv2.morphologyEx(np.asarray(m, np.uint8), cv2.MORPH_CLOSE, _k(7)), cv2.MORPH_OPEN, _k(n))


def _rangat(image, m, n: int = 6):
    """The few colours of which that part of the picture is made."""
    import cv2
    import numpy as np
    deep = cv2.erode(np.asarray(m, np.uint8), _k(9))     # (not from its edge, where it is mixed with what lies behind)
    p = image[(deep if deep.sum() > 120 else m) > 0].astype(np.float32)
    if len(p) < 40:
        return None
    p = p[:: max(1, len(p) // 4000)]
    cv2.setRNGSeed(5)
    _, kind, mid = cv2.kmeans(p, min(n, len(p) // 8), None, (3, 25, .5), 3, cv2.KMEANS_PP_CENTERS)
    return mid[np.bincount(kind.ravel(), minlength=len(mid)) > .03 * len(p)]


def _door(image, rangat):
    """How far every point of it is from the nearest of these colours."""
    import numpy as np
    return np.min([np.linalg.norm(image - c, axis=2) for c in rangat], axis=0)


def _hisse(m) -> list:
    """Its pieces, large enough to be one, whole (without holes)."""
    import cv2
    import numpy as np
    n, marks, st, _ = cv2.connectedComponentsWithStats(m, connectivity=4)
    out = []
    for k in sorted(range(1, n), key=lambda k: -st[k, 4]):
        if st[k, 4] < CHHOTA * W * H:
            break
        one = (marks == k).astype(np.uint8)
        edges, _ = cv2.findContours(one, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        out.append(cv2.drawContours(np.zeros_like(one), edges, -1, 1, cv2.FILLED))
    return out


def _alag(m) -> list:
    """Pieces that only touch each other, each on its own."""
    import cv2
    import numpy as np
    deep = cv2.distanceTransform(m, cv2.DIST_L2, 5)
    n, core, st, _ = cv2.connectedComponentsWithStats((deep > .5 * deep.max()).astype(np.uint8))
    keep = [k for k in range(1, n) if st[k, 4] > 40]
    if len(keep) < 2 or _lamba(m)[0] > 4:                 # (a long thing is one)
        return [m]
    near = np.argmin([cv2.distanceTransform((core != k).astype(np.uint8), cv2.DIST_L2, 5) for k in keep], axis=0)
    out = [(m > 0) & (near == i) for i in range(len(keep))]
    return [o.astype(np.uint8) for o in out if o.sum() > .5 * CHHOTA * W * H] or [m]


def _beech(m):
    import numpy as np
    ys, xs = np.where(m > 0)
    return np.array([xs.mean(), ys.mean()])


def _lamba(m) -> tuple:
    """(how much longer than broad it is, its direction in radians)."""
    import numpy as np
    ys, xs = np.where(m > 0)
    w, v = np.linalg.eigh(np.cov(np.stack([xs, ys])))
    return float(np.sqrt(w[1] / max(w[0], 1e-6))), float(np.arctan2(v[1, 1], v[0, 1]))


def ghuma(a, b, ma, mb) -> float:
    """By how much (radians) the piece has turned from the first to the second: by its length where it is long, else as the two pictures of it lie on each other best."""
    import cv2
    import numpy as np
    (la, wa), (lb, wb) = _lamba(ma), _lamba(mb)
    if min(la, lb) > 2.6:
        return float((wb - wa + np.pi / 2) % np.pi - np.pi / 2)
    ca, cb = _beech(ma), _beech(mb)
    r = int(1.6 * np.sqrt(max(ma.sum(), mb.sum()) / np.pi)) + 4
    flat = None
    patch = lambda i, m, c, w: (cv2.warpAffine(i.astype(np.float32), _hukm(w, c, (r, r)), (2 * r, 2 * r)), cv2.warpAffine(m.astype(np.float32), _hukm(w, c, (r, r)), (2 * r, 2 * r)))
    ib, kb = patch(cv2.GaussianBlur(b, (0, 0), 3), mb, cb, 0)
    sa, best, out = cv2.GaussianBlur(a, (0, 0), 3), 1e9, 0.0
    for w in np.radians(range(-40, 41, 4)):
        ia, ka = patch(sa, ma, ca, w)
        both, one = (ka > .5) & (kb > .5), (ka > .5) | (kb > .5)
        if not both.any():
            continue
        cost = (1 - both.sum() / one.sum()) * 120 + np.abs(ia - ib).mean(2)[both].mean()
        flat = cost if abs(w) < .01 else flat
        if cost < best:
            best, out = cost, float(w)
    return out if flat is None or best < .9 * flat else 0.0      # (a clod is alike from every side: it is not said to have turned)


def _roop(image, ground, m):
    """How much of every point of the piece ``m`` is the piece and how much the ground that is seen between its blades: by how far it is from that ground, as the other state shows it there; its inside is whole."""
    import cv2
    import numpy as np
    far = np.linalg.norm(cv2.GaussianBlur(image.astype(np.float32), (0, 0), .7) - cv2.GaussianBlur(ground.astype(np.float32), (0, 0), .7), axis=2)
    whole = cv2.GaussianBlur(cv2.erode(cv2.morphologyEx(np.asarray(m, np.uint8), cv2.MORPH_OPEN, _k(21)), _k(17)).astype(np.float32), (0, 0), 3)
    return np.maximum(whole, np.clip((far - 14) / 34, 0, 1)) * cv2.GaussianBlur(np.asarray(m, np.float32), (0, 0), 1.1)


def _hukm(w: float, c, to):
    """The turn by ``w`` about ``c``, which comes to lie at ``to``."""
    import numpy as np
    co, si = np.cos(w), np.sin(w)
    return np.float32([[co, -si, to[0] - co * c[0] + si * c[1]], [si, co, to[1] - si * c[0] - co * c[1]]])


def jode(a, b, pehle: list = (), baad: list = (), jagah: dict | None = None) -> dict | None:
    """The pieces that have fallen from the one state to the other: {"tukde": [{"ma", "mb", "w": its turn, "ca", "cb"}], "gaya", "naya", "aur"}; None where nothing has. ``jagah``: {name: outline in the first, in points}, where the map knows some."""
    import cv2
    import numpy as np
    lost, new, good, d = gawah(a, b, list(pehle), list(baad))
    la, lb = _bina(a), _bina(b)
    unlike = np.linalg.norm(la - lb, axis=2)
    shade = (la[..., 0] - lb[..., 0] > 2) & (la[..., 0] - lb[..., 0] < 30) & (np.linalg.norm(la[..., 1:] - lb[..., 1:], axis=2) < 5)
    spread, new = new & shade, new & ~shade
    new = new & (unlike > 16)                            # (a wave that is drawn elsewhere is no piece)
    there = _hisse(_saaf(new, 17)) or _hisse(_saaf(new, 9))
    if not there:
        return None
    seen = _rangat(lb, np.max(there, axis=0))            # of what has come, the colours: where the same stood before and is gone for good, it has come from
    if seen is not None and good.any():
        lost = lost | (good & (_door(la, seen) + 4 < _door(lb, seen)))
    frm = [m for m in _hisse(_saaf(lost, 11)) if unlike[m > 0].mean() > 20]
    if not frm:
        return None
    near, kinds, own_kind = [], [], []
    for m in frm:
        whole = [q for q in (cv2.fillPoly(np.zeros((H, W), np.uint8), [np.round(p).astype(np.int32)], 1) for p in (jagah or {}).values() if p is not None and len(p) > 2) if (q & m).sum() > .4 * m.sum()]
        c = _rangat(la, np.max([m, *whole], axis=0), 9)      # the colours of the whole thing of which it was a part: inside it is as dark as the thing is in its hollows
        kinds += [c] if c is not None else []
        own_kind.append(np.max(whole, axis=0) if whole else None)
        near.append(np.where(d & (_door(lb, c) + 3 < _door(la, c)), _door(lb, c) - 8 * new, 99.0) if c is not None else np.full((H, W), 99.0))
    whose, best, out, low, came = np.argmin(near, axis=0), np.min(near, axis=0), [], 0, 0
    mine_all = [[m for m in _hisse(_saaf((best < 17) & (whose == i), 7)) if (m & new).sum() > .5 * m.sum()] for i in range(len(frm))]      # of its colours, and where nothing stood in any other state
    told = np.max([m for to in mine_all for m in to] or [np.zeros((H, W), np.uint8)], axis=0)
    for t in there:                                       # what has come there and is not accounted for by its colours (a block that has turned its dark side): whole, to that of which it may be a part
        if (t & told).sum() < .5 * t.sum() and _beech(t)[1] / H > NEECHE:
            far = [np.hypot(*(_beech(t) - _beech(m))) + 1e4 * (_beech(t)[1] - _beech(m)[1] < NEECHE * H) + 1e3 * (t.sum() > 3.5 * m.sum()) for m in frm]
            i = int(np.argmin(far))
            if far[i] < .6 * W:
                mine_all[i] = [m for m in mine_all[i] if (m & t).sum() < .3 * m.sum()] + [t]
    for i, ma in enumerate(frm):
        to = [one for m in mine_all[i] if m.sum() < 3.5 * ma.sum() for one in _alag(m)][:9]
        mids = [_beech(m)[0] for m in to]
        for j, mb in enumerate(to):
            mine = ma
            if len(to) > 1:                              # it has parted: to each what lies nearest to it
                yy, xx = np.mgrid[0:H, 0:W]
                mine = ma & (np.argmin([np.abs(xx - m) for m in mids], axis=0) == j).astype(np.uint8)
            stood = own_kind[i][mb > 0].mean() if own_kind[i] is not None else (_door(la, _rangat(la, ma))[mb > 0] < 9).mean()
            if mine.sum() < .6 * CHHOTA * W * H or stood > .5:      # (where the thing itself stood before, nothing has come)
                continue
            ca, cb = _beech(mine), _beech(mb)
            fell = (cb[1] - ca[1]) / H > NEECHE
            came, low = came + int(mb.sum()), low + fell * int(mb.sum())
            if fell:
                out.append({"ma": mine, "mb": mb, "ca": ca, "cb": cb, "w": ghuma(a, b, mine, mb), "gira": True})
    if not out or low < .5 * came:
        return None
    for p in out:                                         # what has come with it and hangs on it (a torn end, the slack of a cord)
        rest = np.max([q["mb"] for q in out if q is not p] or [np.zeros((H, W), np.uint8)], axis=0)
        p["mb"] = _saaf(p["mb"] | (cv2.dilate(p["mb"], _k(27)) & new.astype(np.uint8) & (1 - rest)), 3)
        ring = cv2.dilate(p["mb"], _k(61)) & (1 - cv2.dilate(np.max([rest, p["mb"]], axis=0), _k(9))) & (1 - d.astype(np.uint8))
        beside, own = _rangat(lb, ring) if ring.sum() > 400 else None, _rangat(la, p["ma"], 9)
        if beside is not None and own is not None:        # but not what it stands in (the water about a block)
            core = _saaf(p["mb"] & ((unlike > 23) | (_door(lb, beside) > 12)), 9)
            p["mb"] = core if core.sum() > .5 * p["mb"].sum() else p["mb"]
    gone, here = np.max([p["ma"] for p in out], axis=0), np.max([p["mb"] for p in out], axis=0)
    stood = (_saaf(lost, 3) | gone) > 0
    alike = np.min([_door(la, c) for c in kinds], axis=0) < 9
    stood |= alike & d & (cv2.dilate(gone, _k(81)) > 0)   # where the first still shows the thing itself
    after = d & ~stood & ((cv2.dilate(here, _k(91)) > 0) | (new & (cv2.dilate(here, _k(161)) > 0)))      # what is new about the place where it comes down was not there before
    return {"tukde": out, "gaya": stood.astype(np.uint8), "baad": after.astype(np.uint8), "aur": d.astype(np.uint8)}


def _raasta(p: dict, u: float) -> tuple:
    """Where the piece is at ``u`` of its way: (its turn since the first, the place of its middle). One turn about one point where it turns, as a half that hangs on its support and a block that topples do; else straight down the way it has to go."""
    import numpy as np
    w, ca, cb = p["w"], p["ca"], p["cb"]
    if abs(w) < .12:
        return w * u, ca + (cb - ca) * np.array([min(1.0, u ** .75), u])
    t = np.tan(w / 2)
    mid, d = (ca + cb) / 2, cb - ca
    hinge = mid + np.array([-d[1], d[0]]) / (2 * t)
    c, s = np.cos(w * u), np.sin(w * u)
    v = ca - hinge
    return w * u, hinge + np.array([c * v[0] - s * v[1], s * v[0] + c * v[1]])


def girao(a, b, got: dict, seed: int = 3):
    """A function: the picture at ``s`` of the way from the one state to the other."""
    import cv2
    import numpy as np
    fa, fb = a.astype(np.float32), b.astype(np.float32)
    ground = fb.copy()                                     # without the pieces: what the second shows where nothing stands; about the places where they come down, what was there before
    got["gaya"] = cv2.dilate(got["gaya"], _k(7))
    later = cv2.dilate(got["baad"], _k(7)) & (1 - got["gaya"])
    for p in got["tukde"]:
        later |= cv2.dilate(p["mb"], _k(11)) & (1 - got["gaya"])
    hole = np.max([cv2.dilate(p["mb"], _k(11)) for p in got["tukde"]], axis=0) & got["gaya"]
    if hole.any():                                         # (where it stands in both, the ground is seen in neither)
        ground = cv2.inpaint(np.where(later[..., None] > 0, fa, fb).astype(np.uint8), hole, 5, cv2.INPAINT_TELEA).astype(np.float32)
    small = cv2.GaussianBlur(later.astype(np.float32), (0, 0), 1.5)[..., None]
    soft = lambda m: cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.2)
    grow = lambda m, other: cv2.dilate(m, _k(7)) & (other > 0).astype(np.uint8)
    for p in got["tukde"]:
        p["sa"], p["sb"] = (soft(m) if _lamba(m)[0] > 2.6 else _roop(x, y, m) for m, x, y in ((grow(p["ma"], got["aur"]), a, b), (grow(p["mb"], got["aur"]), b, a)))
        p["foot"] = float(np.where(p["mb"] > 0)[0].max())
    rng = np.random.default_rng(seed)
    drops = []
    for p in got["tukde"]:
        xs = np.where(p["mb"].any(0))[0]
        k = int(np.clip(p["mb"].sum() / 300, 8, 46))
        y = min(H - 3, int(p["foot"]))
        near = fb[max(0, y - 4):y + 4, max(0, xs.min() - 14):xs.max() + 14].reshape(-1, 3)
        light = near[near.sum(1) >= np.percentile(near.sum(1), 70)].mean(0) * .6 + 90
        way = np.hypot(*(p["cb"] - p["ca"]))
        for _ in range(k if p["gira"] else 0):
            drops.append((rng.uniform(xs.min() - 6, xs.max() + 6), y - rng.uniform(0, 8), rng.normal(0, .5) * (40 + .35 * way), -rng.uniform(.25, 1.0) * (30 + .5 * way), rng.uniform(1.0, 2.6), np.clip(light, 0, 255), rng.uniform(0, .05)))

    def at(s: float):
        f = (s - SHURU) / GIRE
        if f <= 0:                                         # it still holds
            return a.copy()
        here = float(np.clip((f - .82) / .2, 0, 1))
        out = ground * (1 - small * (1 - here)) + fa * small * (1 - here)
        v = float(np.clip(f / .16, 0, 1))                  # the two meet in its first moments: no thing stands there twice
        v = v * v * (3 - 2 * v)
        for p in got["tukde"]:
            if f < 1:
                u = f * f
            else:                                          # it lands, and comes to rest
                q = (f - 1) * GIRE / .09
                u = 1 - .035 * np.exp(-q) * abs(np.sin(2.2 * q))
            w, c = _raasta(p, u)
            for image, m, mid, turn, share in ((fa, p["sa"], p["ca"], w, 1.0 if v < 1 else 0.0), (fb, p["sb"], p["cb"], w - p["w"], v)):
                if share <= 0:
                    continue
                hukm = _hukm(turn, mid, c)
                alpha = (cv2.warpAffine(m, hukm, (W, H)) * share)[..., None]
                out = out * (1 - alpha) + cv2.warpAffine(image, hukm, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) * alpha
        if f < .16:
            out = fa * (1 - v) + out * v
        t = (s - SHURU - GIRE * .96)
        if t > 0 and drops:
            out = np.ascontiguousarray(out)
            for x, y, vx, vy, r, rang, late in drops:
                q = (t - late) / GIRE * .5                 # in seconds, where the fall has taken half a second
                py = y + vy * 2.2 * q + 420 * q * q
                if q > 0 and py < y + 4:
                    cv2.circle(out, (int((x + vx * 2.2 * q) * 8), int(py * 8)), int(r * 8), [float(z) for z in rang], -1, cv2.LINE_AA, 3)
        end = float(np.clip((s - .9) / .1, 0, 1))
        return np.clip(out * (1 - end) + fb * end, 0, 255).astype(np.uint8)
    return at


def raah(got: dict, yahan: dict, wahan: dict, shares: list) -> dict:
    """{a place of the map: its outline at each of ``shares``, in percent}: as it was until the pieces part from it, and as it is from then on."""
    out = {}
    for name in dict.fromkeys([*yahan, *wahan]):
        one, two = yahan.get(name) or wahan.get(name), wahan.get(name) or yahan.get(name)
        out[name] = [one if s < SHURU + GIRE * .2 else two for s in shares]
    return out


DOOBA = (.10, .72)         # of the time: from when to when what stood in the water goes down


def bahta(a, b, pehle: list, baad: list, jal: list) -> dict | None:
    """What stood free in flowing water (``jal``: its outline in the first, in points) and is gone in the second: {"ma", "foot": where the water reached it, "taraf": which way it is carried, "aur"}; None where nothing is."""
    import cv2
    import numpy as np
    if jal is None or len(jal) < 3:
        return None
    lost, new, good, d = gawah(a, b, pehle, baad)
    la, lb = _bina(a), _bina(b)
    river = cv2.fillPoly(np.zeros((H, W), np.uint8), [np.round(jal).astype(np.int32)], 1)
    gone = d & ((lost | (_door(la, _rangat(lb, river, 8)) > 14)) & (np.linalg.norm(la - lb, axis=2) > 14))
    near = cv2.dilate(river, _k(31))
    for m in _hisse(_saaf(gone, 11)):
        foot = m & near
        if foot.sum() < .25 * m.sum() or m.sum() < 1.6 * CHHOTA * W * H:
            continue
        ring = (cv2.dilate(m, _k(61)) > 0) & (cv2.dilate(m, _k(21)) == 0)
        if (_door(la, _rangat(la, m))[ring] < 9).mean() > .4:      # (it is a part of what stands beside it, and does not stand free)
            continue
        mid = np.where(river > 0)[1].mean()
        thin = cv2.dilate(m, _k(45)) & cv2.dilate((gone | lost).astype(np.uint8), _k(5)) & d.astype(np.uint8)      # with its thin edges (grass)
        return {"ma": (cv2.dilate(m, _k(7)) & d.astype(np.uint8)) | thin, "foot": float(np.percentile(np.where(m > 0)[0], 97)), "taraf": 1 if mid > W / 2 else -1, "aur": d.astype(np.uint8)}
    return None


def bahao(a, b, got: dict):
    """A function: the picture at ``s`` of the way: it gives way at its foot, goes down where it stands, is carried a little along, and the water takes the colour of it."""
    import cv2
    import numpy as np
    fa, fb = a.astype(np.float32), b.astype(np.float32)
    ys, xs = np.where(got["ma"] > 0)
    tall, foot, wide = got["foot"] - ys.min(), got["foot"], np.ptp(xs)
    own = _roop(a, b, got["ma"])
    hole = cv2.GaussianBlur(cv2.dilate(got["ma"], _k(15)).astype(np.float32), (0, 0), 2)[..., None]
    yy = np.arange(H, dtype=np.float32)[:, None]
    xx = np.arange(W, dtype=np.float32)[None]
    edge = foot + 2.5 * np.sin(xx * .11) + 1.5 * np.sin(xx * .27 + 1)      # the water's line across it
    dip = np.clip((edge - yy) / 5 + .5, 0, 1)
    came = np.clip((xx - xs.min()) * got["taraf"] / (1.6 * max(1, wide)) + (0 if got["taraf"] > 0 else 1), 0, 1)

    def at(s: float):
        z = float(np.clip((s - DOOBA[0]) / (DOOBA[1] - DOOBA[0]), 0, 1))
        g = z ** 1.5
        v = np.clip(s * 1.7 - .7 * came, 0, 1)
        v = (v * v * (3 - 2 * v))[..., None]               # its earth goes off in the water from where it stands
        base = fa * (1 - v) + fb * v
        base = base * (1 - hole) + fb * hole
        if z < 1:
            w = .10 * got["taraf"] * g
            hukm = _hukm(w, (xs.mean(), foot), (xs.mean() + got["taraf"] * .16 * wide * g, foot + (tall + 8) * g))
            alpha = (cv2.warpAffine(own, hukm, (W, H)) * (dip if z > 0 else 1))[..., None]
            base = base * (1 - alpha) + cv2.warpAffine(fa, hukm, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) * alpha
        return np.clip(base, 0, 255).astype(np.uint8)
    return at
