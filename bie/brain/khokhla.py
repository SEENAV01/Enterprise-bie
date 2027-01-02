"""What is hollowed from below cracks, leans and falls (3 January 2027, 00:15; NIYAM TG-271).

Navin of a river bank, twice false: "meeti ka katna bina paani lage nakli lga, aur wo ekdum se upar se ludhlna bhi nakli". So the cause is seen first: wave after wave strikes the foot, and each takes a little of it, no more; then, when nothing holds it any longer, a crack runs down from above, the piece leans slowly, and falls: the very piece that
was in the bank, out of the first picture. The painter's hollow is only what comes to light where the foot is gone; the fallen state, where there is one, says where it breaks.

It is meant for whatever stands over moving water and is undercut by it: a bank, a cliff by the sea. No thing is named; which of the map's places is the water is told by its name (``beech.NADI``), and the other is what stands.
"""
from __future__ import annotations

import hashlib
import json
from functools import lru_cache
from pathlib import Path

from .beech import H, W, _k, _padho, _px
from .jhukna import _lab, _mod, _naram, _tang

LEHREIN = 4                # so many waves strike
LEHAR = 1.35               # seconds from one to the next
PEHLI = 1.2                # the first strikes so long after the beginning
CHAKKAR = 2.4              # seconds after which the quiet water is again as it was: before and after all this it goes round
LAY = 2 * 3.141592653589793 / CHAKKAR
DARAAR, JHUKNA_, GIRNA, BAAD = 1.0, 1.6, 2.3, 1.2      # seconds: the crack runs down, the piece leans, it falls and settles, and goes down


def _chhaant(image, poly):
    """What stands, cut from its picture by its outline (points): 0 or 1."""
    import cv2
    import numpy as np
    near = cv2.fillPoly(np.zeros((H, W), np.uint8), [np.round(np.asarray(poly, float)).astype(np.int32)], 1)
    part = np.where(cv2.dilate(near, _k(31)) > 0, np.where(near > 0, cv2.GC_PR_FGD, cv2.GC_PR_BGD), cv2.GC_BGD).astype(np.uint8)
    part[cv2.erode(near, _k(41)) > 0] = cv2.GC_FGD
    cv2.setRNGSeed(1)
    cv2.grabCut(image, part, None, np.zeros((1, 65)), np.zeros((1, 65)), 5, cv2.GC_INIT_WITH_MASK)
    m = cv2.morphologyEx(np.isin(part, (cv2.GC_FGD, cv2.GC_PR_FGD)).astype(np.uint8), cv2.MORPH_CLOSE, _k(5))
    n, marks, st, _ = cv2.connectedComponentsWithStats(m)
    return (marks == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8) if n > 1 else m


def _laao(first, other, m):
    """Another state laid on the first by what stands there and has not changed."""
    import cv2
    import numpy as np
    ys, xs = np.where(cv2.erode(m, _k(21)) > 0)
    if len(ys) < 4000:
        return other
    y0, y1, x0, x1 = ys.min(), int(np.percentile(ys, 62)), xs.min(), int(np.percentile(xs, 70))
    grey = lambda i: cv2.cvtColor(i, cv2.COLOR_BGR2GRAY).astype(np.float32)[y0:y1, x0:x1]
    (dx, dy), sure = cv2.phaseCorrelate(grey(first), grey(other), cv2.createHanningWindow((x1 - x0, y1 - y0), cv2.CV_32F))
    if sure < .08 or abs(dx) > 14 or abs(dy) > 14:
        return other
    return cv2.warpAffine(other, np.float32([[1, 0, -dx], [0, 1, -dy]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


def dekho(images: list, khada, jal) -> dict | None:
    """What the states tell, the water at the right (``images``: in their order, ``khada``, ``jal``: the outlines of what stands and of the water in the first, in points): {"m": what stands, "chhat": the height of the hollow's roof in every column, "q": all that is under it, "khokhla": the state that shows it hollow, "lehar": the state that shows a wave striking or None, "gira":
    where it has broken off in the last state (the column at the top) or None}; None where no state shows it hollowed at the foot and whole above."""
    import cv2
    import numpy as np
    first = images[0]
    m = _chhaant(first, khada)
    edge = int(np.where(m.any(0))[0].max())                  # what grows on it, up to the sky, belongs to it
    above = _lab(first)
    line = int(np.asarray(jal, float)[:, 1].min())
    if line > 60 and edge < W - 120:
        sky = above[4:line - 12, min(W - 60, edge + 70):].reshape(-1, 3)
        other = (np.linalg.norm(cv2.GaussianBlur(above, (0, 0), 1) - np.median(sky, axis=0), axis=2) > 12 + 2 * sky.std(0).max()).astype(np.uint8)
        top = np.where(m.any(0), m.argmax(0), 0)
        for x in range(edge + 1):
            other[top[x]:, x] = 0
        other[:, edge + 1:] = 0
        m = cv2.morphologyEx(m | other, cv2.MORPH_CLOSE, _k(5))
        n, marks, st, _ = cv2.connectedComponentsWithStats(m)
        m = (marks == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8)
    water = cv2.fillPoly(np.zeros((H, W), np.uint8), [np.round(np.asarray(jal, float)).astype(np.int32)], 1)
    top = np.where(m.any(0), m.argmax(0), H)
    foot = np.where(m.any(0), H - 1 - m[::-1].argmax(0), 0)
    laid = [first] + [_laao(first, i, m) for i in images[1:]]
    blur = lambda i, s: cv2.GaussianBlur(i.astype(np.float32), (0, 0), s)
    edge = int(np.where(m.any(0))[0].max())
    high = float(np.median((foot - top)[max(0, edge - 160):max(1, edge - 20)]))
    found = {}
    for k in range(1, len(laid)):
        new = ((np.abs(blur(laid[k], 3.5) - blur(first, 3.5)).max(2) > 13) & (m > 0)).astype(np.uint8)
        new = cv2.morphologyEx(new, cv2.MORPH_OPEN, _k(7))
        n, marks, st, _ = cv2.connectedComponentsWithStats(new)
        big = (marks == 1 + int(np.argmax(st[1:, 4]))) if n > 1 else np.zeros_like(new, bool)
        ys, xs = np.where(big)
        if len(ys) < .004 * W * H:
            continue
        cols = np.arange(max(0, edge - 90), max(1, edge - 15))
        up = float(np.mean([big[top[x]:int(top[x] + .35 * high), x].mean() for x in cols if foot[x] - top[x] > 40]))      # how much of its upper part is another
        lab = _lab(laid[k])
        pale = float(((lab[..., 0] > 62) & (np.hypot(lab[..., 1], lab[..., 2]) < 16))[big].mean())                       # foam
        found[k] = {"up": up, "pale": pale, "n": len(ys), "xs": xs, "ys": ys, "m": big}
    hollow = [k for k, f in found.items() if f["up"] < .3 and f["pale"] < .3 and f["ys"].mean() > np.median(top[top < H]) + .45 * high]
    if not hollow:
        return None
    k = max(hollow, key=lambda k: found[k]["m"].sum() * (1 - 4 * found[k]["pale"]))      # (not the one in which a wave stands before it)
    there = laid[k]
    stands = _tang(there, cv2.erode(m, _k(25)) & (found[k]["m"] == 0).astype(np.uint8), cv2.dilate(m, _k(9)))
    light = blur(_lab(there), 1.6)[..., 0]
    body = float(np.median(light[(m > 0) & (~found[k]["m"])]))
    near = cv2.dilate(found[k]["m"].astype(np.uint8), _k(15)) > 0
    roof = np.full(W, np.nan)
    for x in range(W):
        col = np.where(near[:, x] & (m[:, x] > 0))[0]
        if len(col) < 6:
            continue
        gone = (light[col, x] < .42 * body) | (stands[col, x] == 0)
        run = np.convolve(gone, np.ones(7), mode="valid")
        hit = np.where(run >= 6)[0]
        if len(hit):
            roof[x] = col[hit[0]]
    known = np.where(~np.isnan(roof))[0]
    if len(known) < 40:
        return None
    a, b = known.min(), known.max()
    roof[a:b + 1] = np.interp(np.arange(a, b + 1), known, roof[known])
    even = roof.copy()
    for x in range(a, b + 1):                                # (a root that hangs, a shadow: not the roof)
        even[x] = np.median(roof[max(a, x - 9):min(b, x + 9) + 1])
    q = np.zeros((H, W), np.uint8)
    for x in range(a, b + 1):
        q[int(even[x]):, x] = 1
    q[:, b + 1:min(W, edge + 90)] = (np.arange(H)[:, None] > even[b] - 4).astype(np.uint8)
    fallen = [j for j in range(k + 1, len(laid)) if j in found and found[j]["up"] > .6]
    broke = None
    if fallen:
        up = found[fallen[-1]]["m"]
        line = [np.where(up[int(y)])[0].min() for y in np.linspace(np.median(top[top < H]) + 30, np.median(top[top < H]) + .5 * high, 24) if up[int(y)].any()]
        broke = float(np.median(line)) if line else None
    waves = [j for j, f in found.items() if j != k and f["pale"] > .12 and f["up"] < .3]
    return {"m": m, "jal": water, "top": top, "high": high, "edge": edge, "chhat": even, "se": a, "tak": b, "q": q, "khokhla": k, "laid": laid, "lehar": waves[0] if waves else None, "gira": broke, "stands": stands}


def _shor(s: float, seed: int):
    """An even unrest over the picture, as wide as ``s``."""
    import cv2
    import numpy as np
    n = cv2.GaussianBlur(np.random.default_rng(seed).normal(0, 1, (H, W)).astype(np.float32), (0, 0), s)
    return n / n.std()


def _bagal_se(image, x0: int, x1: int):
    """The river, the far shore and the sky as they go on behind what stands: its own, from further along."""
    import cv2
    import numpy as np
    shift = min(W - 2 - (x1 + 60), x1 + 40 - x0)
    if shift < 60 or x0 + shift < x1 - 200:
        return None
    ix = np.arange(W, dtype=np.float32)
    beside = cv2.warpAffine(image, np.float32([[1, 0, -shift], [0, 1, 0]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
    a = np.clip((ix - x1) / 58, 0, 1)[None, :, None]
    return beside * (1 - a) + image * a


def chalao(got: dict):
    """(a function: the picture ``t`` seconds on, {"khokhla": when it is hollow and the last wave is over, "gira": when it lets go, "ant": the end, "lehar": when each wave strikes}); None where the water is too narrow to go on behind it."""
    import cv2
    import numpy as np

    from .chhapaka import G, chhapaka
    laid = [i.astype(np.float32) for i in got["laid"]]
    first, hollow, m, q = laid[0], laid[got["khokhla"]], got["m"], got["q"]
    iy, ix = np.mgrid[0:H, 0:W].astype(np.float32)
    blur = lambda i, s: cv2.GaussianBlur(np.asarray(i, np.float32), (0, 0), s)
    clip = lambda v, a=0.0, b=1.0: np.clip(v, a, b)
    step = lambda s, a, b: float(np.clip((s - a) / (b - a), 0, 1))
    ease = lambda v: v * v * (3 - 2 * v)
    lay = lambda out, over, a: out * (1 - a[..., None]) + over * a[..., None]
    n25, n8, n3 = _shor(25, 3), _shor(8, 1), _shor(2.5, 2)
    edge, back, deep = got["edge"], int(got["se"]), got["edge"] - int(got["se"])
    foot = np.where(m.any(0), H - 1 - m[::-1].argmax(0), 0)
    sea = float(np.median(foot[max(0, edge - 40):edge - 4]))          # where the water reaches it, at its outer edge
    shore = float(np.where(got["jal"].any(1))[0].min())
    behind = _bagal_se(hollow, back + 20, edge + 80)
    if behind is None:
        return None
    hits = [PEHLI + LEHAR * k for k in range(LEHREIN)]
    crack = hits[-1] + 1.15
    lean, go = crack + DARAAR, crack + DARAAR + JHUKNA_
    end = go + GIRNA + BAAD
    # the order in which the waves take it
    far = np.hypot(ix - (edge - 5), (iy - sea) * 1.1) / max(1, deep) + .028 * n8 + .004 * n3
    reach = [.33, .57, .80, 1.5]
    under = blur(q, .8)

    def taken(t):
        lim = -.2
        for h, s in zip(hits, reach):
            lim = lim + (s - lim) * ease(step(t, h + .02, h + .42)) if t > h else lim
        return clip((lim - far) * deep / 3.0 + .5) * under, lim
    # where it breaks: from the back of the hollow up to the grass
    rng = np.random.default_rng(7)
    low_y = float(got["chhat"][min(W - 1, back + int(.12 * deep))]) + 10
    x_low, x_up = back + .12 * deep, got["gira"] if got["gira"] else back + .31 * deep
    x_low = min(x_low, x_up)
    ys = np.arange(H)
    line = x_up + (x_low - x_up) * np.minimum(1.1, ys / low_y) + np.interp(ys, np.arange(0, H, 14), rng.normal(0, 5, len(np.arange(0, H, 14)))) + rng.normal(0, 3, H)
    line = cv2.GaussianBlur(line.astype(np.float32).reshape(-1, 1), (1, 11), 1.8).ravel()
    side = ix - line[:, None]                                 # over 0: what will fall
    wide = clip(1.15 - iy / 620 + .35 * n8, .35, 1.7)
    now = lay(first, hollow, under)                           # the bank when it is hollow: the first's own, and under it what has come to light
    stays = blur(m * (1 - q), 1.0)
    # behind the piece: the water in front keeps the hollow picture's own (the lumps that lie in it), the rest is the river from further along
    near = clip((iy - (sea + 18 - 20 * clip((ix - (back + .67 * deep)) / 24)) - 3 * np.sin(ix * .05)) / 14)
    after = lay(behind, hollow * (1 - stays[..., None]) + first * stays[..., None], near)
    left = clip(.5 - side / 2.4) * clip((sea + 32 - iy) / 6)
    after = lay(after, now, left)
    fresh = clip(side / 2.4 + .5) * clip((13 + 5 * blur(n8, 2) - side) / 3) * clip((sea - 10 - iy) / 8) * clip((iy - got["top"][None].clip(0, H - 1) - 14 - 5 * n3) / 6)
    after = lay(after, cv2.warpAffine(first, np.float32([[1, 0, 60], [0, 1, 0]]), (W, H), borderMode=cv2.BORDER_REPLICATE) * np.float32([.56, .57, .64]), fresh)
    # the piece itself
    solid = cv2.morphologyEx((m * (1 - q) * (side > 0)).astype(np.uint8), cv2.MORPH_OPEN, _k(3))
    light, there = now.mean(2), behind.mean(2)
    hair = np.maximum(clip((there - light - 9) / 26), clip((now[..., 2] - now[..., 0] - 22) / 20) * (iy < sea - 100)) * (ix > edge - 110) * (ix < edge + 76) * (iy < sea - 100) * (side > 0) * (1 - cv2.dilate(solid, _k(3)))
    hair *= (ix < edge + 46) | (iy < shore - 50)
    bright = clip((now.min(2) - 168) / 22) * (iy < got["top"][None].clip(0, H) + 110) * (iy < shore)
    shape = np.maximum(blur(cv2.dilate(solid, _k(3)), .9) * (1 - bright), (hair * .95).astype(np.float32))
    core = cv2.erode(solid, _k(3))
    dist, lab = cv2.distanceTransformWithLabels(1 - core, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
    at = np.zeros((lab.max() + 1, 2), int)
    a, b = np.where(core > 0)
    at[lab[a, b]] = np.column_stack([a, b])
    own = np.where((dist < 3)[..., None] & ~(hair > 0)[..., None], now[at[lab][..., 0], at[lab][..., 1]], now)
    hinge = np.array([x_low, low_y])
    sink = .42 * got["high"]

    def pose(t):
        w, move = .045 * step(t, lean, go) ** 2.2, np.zeros(2)
        if t > go:
            u = t - go
            w += .56 * (1 - np.exp(-(u / .62) ** 2.3)) + .05 * ease(step(u, 1.5, 4.0))
            move = np.array([30 * (1 - np.exp(-(u / .6) ** 2)), sink * (1 - np.exp(-(u / .60) ** 2.4)) + .15 * got["high"] * ease(step(u, 1.5, 4.2))])
        return _mod(w, hinge, hinge + move)
    # the waves: the state's own that shows one, else a splash
    wave = None
    if got["lehar"] is not None:
        pic = laid[got["lehar"]]
        new = clip((blur(np.abs(pic - first).max(2), 1.3) - 16) / 22)
        box = lambda x0, y0, x1, y1, fe=14: clip(np.minimum(np.minimum(ix - x0, x1 - ix), np.minimum(iy - y0, y1 - iy)) / fe)
        crest = clip(np.minimum((ix - (edge - 20)) / 45, (iy - (sea - 48) - (ix - edge) * .075) / 16)) * clip((iy - (sea - 60)) / 20)
        wave = {"pic": pic, "spray": new * box(edge - 137, sea - 178, edge + 85, sea + 72), "crest": crest.astype(np.float32)}
    bits = []
    gone = m * q
    for k, h in enumerate(hits):
        pool = np.argwhere((gone > 0) & (far > (-.2 if k == 0 else reach[k - 1])) & (far < min(reach[k], 1.3)) & (iy < sea - 10))
        for _ in range(28 if len(pool) else 0):
            y, x = pool[rng.integers(len(pool))]
            bits.append((h + rng.uniform(.03, .42), x, y, float(rng.gamma(3., 1.5) + 1.6), rng.normal(10, 26), rng.uniform(sea, sea + 36)))
    for _ in range(70):
        y = rng.uniform(40, low_y - 20)
        bits.append((rng.uniform(crack + .2, go + .25) if rng.random() < .5 else go + rng.uniform(0, .5), line[int(y)] + rng.uniform(1, 12), y, float(rng.gamma(2.4, 1.3) + 1.2), rng.normal(6, 12), rng.uniform(sea, sea + 30)))
    for _ in range(40):
        x = rng.uniform(back + .2 * deep, back + .78 * deep)
        bits.append((rng.uniform(hits[-1] + .55, go), x, got["chhat"][int(x)], float(rng.gamma(2.2, 1.2) + 1.0), rng.normal(2, 8), rng.uniform(sea, sea + 28)))
    sy, sx = np.where((cv2.erode(m * (1 - q), _k(41)) > 0) & (ix > 50) & (ix < W - 50) & (iy > 50) & (iy < H - 50))
    shapes = []
    for i, (_, _, _, r, _, _) in enumerate(bits):
        n = min(46, int(np.ceil(r * 1.5)) + 2)
        turn, out = np.sort(rng.uniform(0, 2 * np.pi, 9)), r * rng.uniform(.65, 1.3, 9)
        big = np.zeros((8 * n, 8 * n), np.uint8)
        cv2.fillPoly(big, [np.int32(np.column_stack([n * 4 + out * np.cos(turn) * 4, n * 4 + out * .85 * np.sin(turn) * 4]))], 255)
        j = rng.integers(len(sy)) if len(sy) else 0
        cut = first[sy[j] - n:sy[j] + n, sx[j] - n:sx[j] + n] if len(sy) else np.full((2 * n, 2 * n, 3), 80, np.float32)
        shapes.append((cv2.resize(big, (2 * n, 2 * n), interpolation=cv2.INTER_AREA).astype(np.float32) / 255, cut * np.float32([.78, .80, .84]) * np.linspace(1.15, .6, 2 * n)[:, None, None], n, rng.normal(0, 6)))

    def crumbs(out, t):
        for (t0, x, y, r, vx, stop, ), (a, cut, n, spin) in zip(bits, shapes):
            s = t - t0
            if s < 0:
                continue
            down, along = y + .5 * 1150 * s * s, x + vx * s
            if down < stop and cut.shape[:2] == (2 * n, 2 * n):
                x0, y0 = int(round(along)) - n, int(round(down)) - n
                if 0 <= x0 and 0 <= y0 and x0 + 2 * n < W and y0 + 2 * n < H:
                    b = cv2.warpAffine(a, cv2.getRotationMatrix2D((n, n), float(np.degrees(spin * s)), 1), (2 * n, 2 * n))[..., None]
                    z = out[y0:y0 + 2 * n, x0:x0 + 2 * n]
                    z[:] = z * (1 - b) + cut * b
        return out
    # the water goes, rises and sinks; earth makes it brown
    horizon = shore + 3
    lump = ((hollow[..., 2] - hollow[..., 0] > 42) & (iy > sea - 15) & (ix > back - 15)).astype(np.uint8)
    lump = cv2.dilate(cv2.morphologyEx(lump, cv2.MORPH_OPEN, _k(5)), _k(5))
    inner = ((q > 0) & (iy < sea - 2) & (ix < edge) & ((blur(hollow[..., 2] - hollow[..., 0], 1.5) > 30) | (blur(hollow.mean(2), 1.5) < 78))).astype(np.uint8)
    inner = cv2.morphologyEx(cv2.morphologyEx(inner, cv2.MORPH_CLOSE, _k(9)), cv2.MORPH_OPEN, _k(7))
    second = ((m * (1 - q)) | lump | inner).astype(np.uint8)
    roots = ((ix > edge - 45) & (ix < edge + 7) & (iy > shore) & (iy < sea - 98)).astype(np.uint8)
    third = ((side < 16) & (iy < sea + 30) | (lump * (iy > sea) > 0) | (ix < back + 32)).astype(np.uint8)
    edge_of = lambda m_, soft, off: clip(cv2.distanceTransform((1 - m_).astype(np.uint8), cv2.DIST_L2, 5) / soft - off)
    flows = [edge_of(x | roots if k < 2 else x, 26, .12) * clip((iy - horizon) / 10) for k, x in enumerate((m, second, third))]
    brown = [edge_of(x, 5, .2) * clip((iy - horizon) / 22) for x in (m, second, ((side < 3) & (iy < sea + 30)).astype(np.uint8) | second * (side < 3) | (lump * (iy > sea)).astype(np.uint8))]
    ground = np.median(first[m > 0], axis=0)
    water = np.median(hollow[int(sea) + 10:, edge + 30:].reshape(-1, 3), axis=0) if sea < H - 20 else np.float32([110, 120, 125])
    mud = .62 * ground / max(1.0, float(ground.mean())) * float(water.mean()) + .38 * water      # the water with the earth's colour in it
    hole = blur((q > 0) & (iy < sea + 26), 1.0) * clip((back + .78 * deep - ix) / 14)
    lumps, right = blur(lump, 1.5) * (iy > sea - 15), clip((ix - (edge - 5)) / 60) * clip((iy - shore) / 8)

    def flow(image, mask, t):
        v, p, out = -(iy - shore + 4) * .20, CHAKKAR, 0
        bob = clip((iy - horizon) / 300) * (3.2 * np.sin(ix * .018 + iy * .05 + t * LAY) + 1.6 * np.sin(ix * .041 - t * LAY))
        for part in (0, .5):
            u = (t / p + part) % 1
            out = out + cv2.remap(image.astype(np.float32), (ix - v * (u - .5) * p).astype(np.float32), (iy + bob).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT) * (1 - abs(2 * u - 1))
        return lay(image, out, mask)

    def earthy(out, t, mask):
        much = sum(.20 * step(t, h + .1, h + .8) for h in hits)
        u = max(0.0, t - go)
        r = 150 + 22 * max(0.0, t - 1) + 190 * (1 - np.exp(-max(0.0, u - .3) / 1.3))
        d = np.hypot((ix - (back + .63 * deep) - 10 * u) * .8, (iy - sea - 30) * 2.1)
        a = clip(.5 + (1.0 - d / r) * .9 + .10 * n25) * mask * min(.74, much * .7 + .45 * step(u, .3, 1.2))
        return lay(out, mud * (out.mean(2, keepdims=True) / max(1.0, float(mud.mean()))), a)

    def waves(out, t, mask):
        for k, h in enumerate(hits):
            s = t - h
            if wave is not None and -1.15 < s < .9:
                dx = 285 * max(0.0, -s) if s < 0 else 26 * s
                move = np.float32([[1, 0, dx], [0, 1, 0]])
                a = cv2.warpAffine(wave["crest"], move, (W, H)) * step(s, -1.15, -.55) * (1 - step(s, .15, .9)) * .92 * mask
                out = lay(out, cv2.warpAffine(wave["pic"], move, (W, H), borderMode=cv2.BORDER_REPLICATE), a)
        return out

    def strikes(out, t, where):
        for k, h in enumerate(hits):
            s = t - h
            if not 0 < s < 1.6:
                continue
            inward = (0, .10, .30, .42)[k] * deep             # it strikes where the foot now is
            if wave is not None and s < .9:
                rise = np.sin(np.pi / 2 * step(s, 0, .17)) if s < .2 else 1 - .72 * step(s, .26, .85) ** 1.5
                size = (1, 1.06, .74, .82)[k]
                wide_, high_ = (.55 + .45 * step(s, 0, .2) + .22 * step(s, .25, .9)) * size, max(.05, rise * size)
                cx, cy = edge - 45, sea + 36
                move = np.float32([[wide_, 0, cx - inward - wide_ * cx], [0, high_, cy - high_ * cy]])
                out = lay(out, cv2.warpAffine(wave["pic"], move, (W, H)), cv2.warpAffine(wave["spray"].astype(np.float32), move, (W, H)) * min(1, s / .03) * (1 - step(s, .34, .85)))
                if s > .2:
                    out = chhapaka(out, s + .2, edge - 20 - inward, sea + 14, 210, 46, (.9, .96, 1.0), where, 40 + k, 60)
            else:
                out = chhapaka(out, s, edge - 20 - inward, sea + 12, 250, 130, (.88, .95, 1.0), where, 40 + k, 160)
        return out

    def at(t: float):
        v, lim = taken(t)
        part = ease(step(t, hits[0], hits[-1] + .5))
        base = lay(first, hollow, np.maximum(v, np.maximum(right * part, lumps * part)))
        if lim < 1.3:                                        # the shadow under what still hangs over
            base = base * (1 - .5 * (clip(1 - np.abs(far - lim) * deep / 16) * (far < lim) * under * blur(gone, 3))[..., None])
        mask = flows[0] * (1 - part) + flows[1] * part
        hide = ease(step(t, go + .34, go + .55))
        soil = brown[0] * (1 - part) + brown[1] * part
        both = np.minimum(flows[1], flows[2])
        if t > lean:
            hole_ = hole * (1 - hide)
            base, mask = lay(after, base, hole_), flows[2] * hide + both * (1 - hide)
            soil = np.minimum(brown[1], brown[2]) * (1 - hide) + brown[2] * hide
        out = flow(base, mask, t)
        if crack - 1.4 < t <= lean:                          # the piece is a layer of its own before it moves: what stands there is the same, and nothing is swapped when it begins to lean
            a = ease(step(t, crack - 1.4, lean - .15))
            out = out * (1 - a) + lay(flow(lay(after, base, hole), both, t), own, shape) * a
        out = waves(earthy(out, t, soil), t, clip(mask * 1.5))
        run = step(t, crack, lean)
        if crack < t <= lean:
            y1 = 14 + (low_y - 12) * run ** .8
            width = (.5 + 1.9 * run) * wide * clip((y1 - iy) / 60 + .15) * (iy < y1) * blur(m, 1.0)
            out = lay(out, np.float32([14, 20, 28]), clip(width - np.abs(side) + .5) * .92)
        if t > lean:
            move = pose(t)
            a, piece = cv2.warpAffine(shape, move, (W, H)), cv2.warpAffine(own.astype(np.float32), move, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
            level = sea + 16 + 2.5 * np.sin(ix * .07 + t * 2 * LAY) + 2 * np.sin(ix * .023 - t * LAY)
            if t > go:
                a = a * clip((level - iy) / 3 + .5)
            if t > go + .6:
                piece = piece * (1 - .45 * clip((iy - level + 34) / 34))[..., None]
            out = lay(out, piece, a)
            if t > go + .7:                                  # the water that plays about it
                rim = clip(1 - np.abs(iy - level) / 3.) * blur(a * (np.abs(iy - level) < 8), 5) * 2
                out = lay(out, np.float32([196, 210, 216]), clip(rim) * (.35 + .25 * np.sin(ix * .2 + t * 2 * LAY)))
            if t < go + .1:                                  # the line of the crack stays till the gap is open
                out = lay(out, np.float32([14, 20, 28]), clip(2.4 * wide - np.abs(side) + .5) * .92 * blur(m, 1.0) * (iy < low_y) * (1 - step(t, go - .9, go + .05)))
        out = strikes(crumbs(out, t), t, soil)
        out = chhapaka(out, t - go - .36, edge - 35, sea + 22, 620, min(330., .8 * got["high"]), (.88, .95, 1.0), brown[2], 77, 420)
        return np.clip(out, 0, 255).astype(np.uint8)
    return at, {"lehar": hits, "khokhla": crack - .2, "jhuka": lean, "gira": go, "ant": end}


NAAM = "khokhla.json"      # beside the pictures: which lines' states are one thing that is undercut and falls
DHEERE, TEZ = 12, 24       # pictures a second while the waves come, and while it falls


def _sign(path: Path) -> str:
    return hashlib.sha1(path.read_bytes()).hexdigest()[:16]


def _ulta(images: list, *polys) -> tuple:
    """The same as in a mirror."""
    import numpy as np
    return [i[:, ::-1].copy() for i in images], *[np.column_stack([W - 1 - np.asarray(p, float)[:, 0], np.asarray(p, float)[:, 1]]) for p in polys]


def poora(images: list, khada, jal) -> dict | None:
    """{"at": seconds -> picture, "waqt": the moments of ``chalao``, "pal": the second at which each of the states stands}; None where the states do not show it. ``khada``, ``jal``: outlines in the first, in points."""
    import numpy as np
    left = float(np.mean(np.asarray(jal, float)[:, 0])) < float(np.mean(np.asarray(khada, float)[:, 0]))
    if left:
        images, khada, jal = _ulta(images, khada, jal)
    got = dekho(images, khada, jal)
    way = chalao(got) if got else None
    if way is None:
        return None
    at, when = way
    k, n = got["khokhla"], len(images)
    if k == n - 1:                                           # it is never seen to fall: the line does not go so far
        return None
    pal = [0.0] + [when["lehar"][0] + .15 + .4 * i for i in range(k - 1)] + [when["khokhla"]]
    pal += [when["khokhla"] + (when["ant"] - when["khokhla"]) * (i + 1) / (n - 1 - k) for i in range(n - 1 - k)]
    return {"at": (lambda t: at(t)[:, ::-1].copy()) if left else at, "waqt": when, "pal": pal, "got": got}


def _jal_aur_khada(jagah: dict) -> tuple:
    """(the name of the flowing water among the map's places, the name of what stands beside it); ("", "") when there are not both."""
    from .beech import NADI, _hissa
    water = next((n for n in jagah if NADI.search(n)), "")
    stands = max((n for n in jagah if n != water), key=lambda n: _hissa(jagah[n]), default="")
    return (water, stands) if water and stands and _hissa(jagah[stands]) > 8 else ("", "")


@lru_cache(maxsize=2)
def _phir(folder: str, raah: tuple, signs: tuple):
    import numpy as np
    one = next(x for x in json.loads((Path(folder) / NAAM).read_text(encoding="utf-8")) if tuple(x["raah"]) == raah)
    return one, poora([_padho(Path(folder) / "khokhla" / f"{n}.png") for n in raah], np.array(_px(one["khada"]), float), np.array(_px(one["jal"]), float))


def karo(folder: str | Path, maps: dict, lines: list) -> list:
    """``lines``: for every line on which something breaks, the names of its pictures in their order. Where something stands over flowing water and the later ones show it hollowed at its foot and then fallen, those pictures are made from the first; the painter's own are kept in "khokhla/". [what was done]; nothing without OpenCV."""
    try:
        import cv2
        import numpy as np
    except ImportError:
        return []
    from . import beech
    folder = Path(folder)
    note, kept = folder / NAAM, folder / "khokhla"
    done = json.loads(note.read_text(encoding="utf-8")) if note.exists() else []
    for way in lines:
        names = list(dict.fromkeys(str(n) for n in way))
        old = next((x for x in done if x["raah"] == names), None)
        if old and all((folder / f"{n}.png").exists() and _sign(folder / f"{n}.png") == s for n, s in zip(names, old["bani"])):
            continue
        if len(names) < 3 or not all((folder / f"{n}.png").exists() for n in names):
            continue
        jagah = beech.jagahen(maps, names[0], 90)
        water, stands = _jal_aur_khada(jagah)
        if not water:
            continue
        got = poora([_padho(folder / f"{n}.png") for n in names], np.array(_px(jagah[stands]), float), np.array(_px(jagah[water]), float))
        if got is None:
            continue
        kept.mkdir(exist_ok=True)
        for x, t in zip(names, got["pal"]):
            cv2.imwrite(str(kept / f"{x}.png"), cv2.imread(str(folder / f"{x}.png")))
            cv2.imwrite(str(folder / f"{x}.png"), got["at"](t))
        done = [x for x in done if x["raah"] != names] + [{"raah": names, "khada": jagah[stands], "jal": jagah[water], "naam": [stands, water], "pal": [round(t, 2) for t in got["pal"]], "waqt": got["waqt"], "bani": [_sign(folder / f"{x}.png") for x in names]}]
    if done:
        note.write_text(json.dumps(done), encoding="utf-8")
    return done


def beech_me(a_path, b_path, jagah: dict, wahan: dict) -> tuple | None:
    """What ``beech.banao`` gives back for two states that follow each other on the way of such a thing; None for any others. Its pictures have a clock of their own ("ghadi": the second of each, from the first state to the second), and before the first and after the last the quiet water goes round ("pehle", "baad")."""
    import numpy as np
    a, b = Path(a_path), Path(b_path)
    note = a.parent / NAAM
    if not note.exists():
        return None
    one = next((x for x in json.loads(note.read_text(encoding="utf-8")) if (a.stem, b.stem) in zip(x["raah"], x["raah"][1:])), None)
    if one is None:
        return None
    one, got = _phir(str(a.parent), tuple(one["raah"]), tuple(one["bani"]))
    if got is None:
        return None
    k, when = one["raah"].index(a.stem), got["waqt"]
    t0, t1, go = got["pal"][k], got["pal"][k + 1], when["gira"]
    clock, t = [], t0
    while True:
        t += 1 / (TEZ if go - .1 < t < go + 2.0 else DHEERE)
        if t >= t1 - .02:
            break
        clock.append(round(t, 3))
    if not clock:
        return None
    round_ = [CHAKKAR * i / (DHEERE * CHAKKAR) for i in range(int(DHEERE * CHAKKAR))]
    frames = [got["at"](t) for t in clock]
    names = dict.fromkeys([*jagah, *wahan])
    places = {n: [(jagah.get(n) or wahan.get(n)) if t < go + .2 else (wahan.get(n) or jagah.get(n)) for t in (t0, *clock, t1)] for n in names}
    extra = {}
    if k == 0:
        extra["pehle"] = [got["at"](t - CHAKKAR) for t in round_]
    if k + 2 == len(one["raah"]):
        extra["baad"] = [got["at"](when["ant"] + t) for t in round_]
    return frames, {"how": "khokhla", "raah": places, "box": [0.0, 0.0, 1.0, 1.0], "ghadi": {"t": [t0, *clock, t1], "gira": go, "ant": when["ant"], "chakkar": CHAKKAR}, **extra}
