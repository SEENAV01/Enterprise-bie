"""What stands on its own goes on its own (2 January 2027, 22:05, Navin of the ice, the sugar and the stick).

``beech.banao`` lays one state on the other by what has changed, and a lump of ice on the water that has run out of it, or a ball on the cord of a stick that bends, is one patch of change: the ball was pulled out of its round,
and the ice was eaten away from one side or stood there as a pale ghost. Here the picture is taken apart into the things whose places are known in both states and the ground under them. A thing that is the same in both goes
there as it is, by its own shift alone; a thing that has another form takes it, its stuff with it; and the ground, with nothing standing on it, goes its own way (``beech.failao``: the water spreads from under the ice).
"""
from __future__ import annotations

from .beech import EKTARFA, H, W, Chikna, _bantna, _box, _doosri_cheez, _ease, _k, _lo, _saath, ektarfa, failao, kinare

WAHI, THOS, SABSE = .84, .72, .34          # from here on it is the same thing (how alike its picture is in the two); a body fills so much of its own hull; and is no larger than this share of the picture
KONE, BADHTA, BACHA = 64, 1.25, .3         # points of an outline; what becomes larger than so many times itself spreads; what the things do not account for, in share of what has changed, goes one way or the whole is left to others


def wahi(a, b, poly):
    """Where the thing of this outline (points) is in the second picture, when it is drawn there as it was: its shift, or None."""
    import cv2
    import numpy as np
    x0, y0, x1, y1 = (int(v) for v in (*np.floor(poly.min(0)), *np.ceil(poly.max(0))))
    x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    if min(x1 - x0, y1 - y0) < 14:
        return None
    far = (max(16, round(.6 * (x1 - x0))), max(16, round(.6 * (y1 - y0))))
    X0, Y0, X1, Y1 = max(0, x0 - far[0]), max(0, y0 - far[1]), min(W, x1 + far[0]), min(H, y1 + far[1])
    see = lambda i: cv2.GaussianBlur(i, (0, 0), 1.2).astype(np.float32)
    x0, y0, x1, y1 = max(0, x0 - 6), max(0, y0 - 6), min(W, x1 + 6), min(H, y1 + 6)      # with a little of what is round it: a black ball is known by its round
    X0, Y0, X1, Y1 = min(X0, x0), min(Y0, y0), max(X1, x1), max(Y1, y1)
    m = cv2.dilate(cv2.fillPoly(np.zeros((H, W), np.uint8), [np.round(poly).astype(np.int32)], 1), _k(11))[y0:y1, x0:x1]
    piece = see(a)[y0:y1, x0:x1]
    if piece[m > 0].std() < 7:                         # a plain thing is alike wherever it lies
        return None
    got = cv2.matchTemplate(see(b)[Y0:Y1, X0:X1], piece, cv2.TM_CCOEFF_NORMED, mask=np.repeat(m[..., None], 3, 2).astype(np.float32))
    got = np.where(np.isfinite(got), got, -1)
    y, x = np.unravel_index(int(got.argmax()), got.shape)
    return np.array([X0 + x - x0, Y0 + y - y0], float) if got[y, x] >= WAHI else None


def _khada(poly) -> bool:
    """A body that stands free: whole, not too large, and not cut by the rim of the picture."""
    import cv2
    import numpy as np
    q = np.float32(poly)
    size, hull = cv2.contourArea(q), cv2.contourArea(cv2.convexHull(q))
    return 120 < size < SABSE * W * H and size > THOS * hull and q.min() > 8 and q[:, 0].max() < W - 8 and q[:, 1].max() < H - 8


def cheezein(a, b, yahan: dict, wahan: dict) -> list:
    """The things that go on their own: [{"naam", "p": its outline in the first, "q": in the second, "wahi": whether it is the same there}]. ``yahan``, ``wahan``: {name: outline in points}."""
    import cv2
    import numpy as np
    fill = lambda q: cv2.fillPoly(np.zeros((H, W), np.uint8), [np.round(q).astype(np.int32)], 1)
    differs, out = np.linalg.norm(a.astype(np.float32) - b.astype(np.float32), axis=2) > 24, []
    for naam, p in yahan.items():
        p = np.array(p, float)
        if len(p) < 3 or not _khada(p):
            continue
        here = fill(p)
        if differs[here > 0].mean() < .04:                # it stands there as it stood
            continue
        p = _bantna(cv2.convexHull(p.astype(np.float32))[:, 0].astype(float), KONE)      # (whole, also where the eyes cut off a corner that the wall shines through)
        go = wahi(a, b, p)
        if go is not None:
            if np.hypot(*go) > 1:
                out.append({"naam": naam, "p": p, "q": p + go, "wahi": True})
            continue
        q = wahan.get(naam)
        if q is None or len(q) < 3:
            continue
        q = np.array(q, float)
        there = fill(q)
        both = (here & there).sum() / max(1, (here | there).sum())
        if not _khada(q) or both > .93 or not .03 < there.sum() / here.sum() < BADHTA:       # (what spreads is no body that goes: it is ground that is wetted)
            continue
        out.append({"naam": naam, "p": p, "q": _saath(_bantna(cv2.convexHull(q.astype(np.float32))[:, 0].astype(float), KONE), p), "wahi": False})
    if not out:
        return []
    # what the things do not account for: the ground that is laid bare or wetted. When much of it comes and goes (the other half of a stick of which the eyes saw one), they are not all that moves here
    for c in out:
        c["ma"], c["mb"] = fill(c["p"]), fill(c["q"])
    ma, mb = (cv2.dilate(np.max([c[k] for c in out], axis=0), _k(13)) for k in ("ma", "mb"))
    left = _doosri_cheez(a, b) & (ma == 0) & (mb == 0)
    for naam, q in wahan.items():                         # (what is known to spread there accounts for its own)
        if naam not in {c["naam"] for c in out} and len(q) >= 3 and (naam not in yahan or fill(q).sum() > BADHTA * fill(yahan[naam]).sum()):
            left &= 1 - cv2.dilate(fill(q), _k(25))
    if left.sum() > BACHA * max(1, _doosri_cheez(a, b).sum()) and ektarfa(a, b, left.astype(np.uint8)) < EKTARFA:
        return []
    return sorted(out, key=lambda c: -np.ptp(c["p"], axis=0).prod())


def alag(a, b, things: list, yahan: dict, wahan: dict, shares: list) -> tuple:
    """(a function: the picture at ``s`` of the way; {name: its outline at each of ``shares``, in percent})."""
    import cv2
    import numpy as np
    fa, fb = a.astype(np.float32), b.astype(np.float32)
    ma, mb = np.zeros((H, W), np.uint8), np.zeros((H, W), np.uint8)
    for c in things:
        ma, mb = ma | c["ma"], mb | c["mb"]
    ma, mb = cv2.dilate(ma, _k(9)), cv2.dilate(mb, _k(9))

    def khaali(own, other, mine, its):                     # the ground of the one where a thing stands on it: as the other shows it, and what neither shows is closed from beside
        out = np.where((mine > 0)[..., None] & (its == 0)[..., None], other, own)
        gap = (mine & its) | (cv2.erode(mine, _k(13)) < mine)      # (close round it the ground is its own still: what the other shows comes out from under the thing)
        return cv2.inpaint(out.astype(np.uint8), gap, 4, cv2.INPAINT_TELEA).astype(np.float32) if gap.any() else out
    ga, gb = khaali(fa, fb, ma, mb), khaali(fb, fa, mb, ma)
    new = _doosri_cheez(ga.astype(np.uint8), gb.astype(np.uint8))
    ground, come, wide = failao(ga.astype(np.uint8), gb.astype(np.uint8), new) if new.any() else (lambda s: ga * (1 - s) + gb * s, None, None)
    soft = lambda m: cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.3)

    def at(s: float):
        out = np.array(ground(s), np.float32)
        for c in things:
            r = (1 - s) * c["p"] + s * c["q"]
            box = _box(r, (H, W))
            there = (slice(box[1], box[3]), slice(box[0], box[2]))
            if c["wahi"]:                                  # as it is, by its shift alone
                yy, xx = np.mgrid[box[1]:box[3], box[0]:box[2]].astype(np.float32)
                d, go = s * (c["q"] - c["p"]).mean(0), (c["q"] - c["p"]).mean(0)
                la, lb, w = np.dstack([xx - np.float32(d[0]), yy - np.float32(d[1])]), np.dstack([xx + np.float32(go[0] - d[0]), yy + np.float32(go[1] - d[1])]), _ease((s - .8) / .2)
                alpha = _lo(soft(c["ma"]), la, 0)[..., None]
                out[there] = out[there] * (1 - alpha) + (_lo(fa, la) * (1 - w) + _lo(fb, lb) * w) * alpha
                continue
            la, lb, w = Chikna(r, c["p"]).grid(box), Chikna(r, c["q"]).grid(box), _ease((s - .15) / .7)
            alpha = (_lo(soft(c["ma"]), la, 0) * (1 - w) + _lo(soft(c["mb"]), lb, 0) * w)[..., None]
            out[there] = out[there] * (1 - alpha) + (_lo(fa, la) * (1 - w) + _lo(fb, lb) * w) * alpha
        return np.clip(out, 0, 255).astype(np.uint8)
    say = lambda q: [[round(float(x) / W * 100, 1), round(float(y) / H * 100, 1)] for x, y in _bantna(q, 48)]
    raah = {c["naam"]: [say((1 - s) * c["p"] + s * c["q"]) for s in shares] for c in things}
    for naam in dict.fromkeys([*yahan, *wahan]):
        if naam not in raah and come is not None:
            if way := kinare(come, wide, *(np.array(x[naam], float) if x.get(naam) is not None else None for x in (yahan, wahan)), shares):
                raah[naam] = way
    if come is not None:
        raah["~naya"] = kinare(come, wide, None, None, shares)
    return at, raah
