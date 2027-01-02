"""What lies between two drawn states of a thing: the thing itself goes from the one to the other (2 January 2027).

Why. A thing that opens, fills, droops or shrinks is drawn in two pictures, and the film went from the first to the second in a cut or in half a second of melting. Navin of that film, 2 January 2027, 09:38: "Hmara focus tha ki kriya hoti huyi dikhe jisse film jeevant lage", and of the leaf: "patti sikudne ki kriya nazar nahi aayi". Of this film's seven changes four were a plain cut, for the model that draws frames between two (``tools/film_tween.py``) melts what is far apart.

How. The two pictures are one picture but for the thing (``chitra_haalat``), so what has changed shows where the thing is. In each picture the thing is found as what stands out from the ground round that place; its outline in the one is laid on its outline in the other (by place, by the way the line runs and by how it bends there); what lies inside follows the outlines of the map's own places (a cell's vacuole) and the flow between the two once they lie on each other; what has not moved is held. Then code carries the pixels: the thing of the first picture goes to the shape of the second, and only in the middle of the way, where both have one shape, does the one's skin give way to the other's. The ground behind comes from the picture in which it is seen.
No subject is known here, and no AI is asked. A thing that does not stand free (a pore in a green skin) goes by the flow alone. Where the two cannot be laid on each other (``MEL``) nothing is made, and the caller does as before.

Needs OpenCV and NumPy; without them ``banao`` gives nothing."""
from __future__ import annotations

import json
import re
from pathlib import Path

W, H = 960, 540         # the flip-book's own size
KITNE = 24              # frames between two states
MEL = .26               # the mean cost of laying one outline on the other above which the two are not one shape going to the other (measured on 2 January 2027: the wheel .02, the cell .04, the potted plant .14 and its leaf .21 go; a whole plant whose leaves hang elsewhere .30 and .40 do not)
BACHA = 27.0            # ... and how far in colour (Lab) the two may still be inside, once they lie on each other
MUSHKIL = .17           # ... and above which it goes, but is seen twice for a moment on its way (the firm potted plant to the drooping one .21)
BAAR_KE = 11            # frames of one stroke of what does the work
GHUL_KE = 5             # frames of the last little of a way, where it melts
NISHAN = "~b"           # in a frame's name: made here, not by the model
PHOOL, PHOOL_TAK = 5, .075      # frames in which a full thing is pressed from inside, and how far it goes out (a share of the way by which it came to be full)
_U = lambda r: __import__("numpy").where(r > 0, r * __import__("numpy").log(r + 1e-12), 0)


def _lab(image):
    import cv2
    import numpy as np
    return cv2.cvtColor(image.astype(np.float32) / 255, cv2.COLOR_BGR2LAB)


def _k(n: int):
    import cv2
    return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))


def badla(a, b, far: float = 8.0):
    """Where the two pictures differ."""
    import cv2
    import numpy as np
    soft = lambda i: cv2.GaussianBlur(_lab(i), (0, 0), 1.4)
    m = (np.linalg.norm(soft(a) - soft(b), axis=2) > far).astype(np.uint8)
    return cv2.morphologyEx(cv2.morphologyEx(m, cv2.MORPH_OPEN, _k(3)), cv2.MORPH_CLOSE, _k(13))


def _bhara(m):
    """A body with its holes filled: what lies in it is its own."""
    import cv2
    import numpy as np
    out = np.zeros_like(m)
    cv2.drawContours(out, cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], -1, 1, -1)
    return out


def _zameen(image, m):
    """The ground as it would be under that place, from what stands round it: its colour, not its grain."""
    import cv2
    small = cv2.resize(image, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA)
    gap = cv2.dilate(cv2.resize(m, (small.shape[1], small.shape[0]), interpolation=cv2.INTER_NEAREST), _k(5))
    return cv2.GaussianBlur(cv2.resize(cv2.inpaint(small, gap, 4, cv2.INPAINT_TELEA), (image.shape[1], image.shape[0]), interpolation=cv2.INTER_LINEAR), (0, 0), 3)


def sharir(a, b, m, chhaya: bool = True) -> list:
    """The bodies that stand out from their ground there, in the first picture and in the second, without the shade that they throw (``chhaya``: a grey rod that lies looks like one)."""
    import cv2
    import numpy as np
    wide = cv2.dilate(_bhara(m), _k(21))
    ground, ring, out = _lab(_zameen(a, wide)), (cv2.dilate(wide, _k(41)) - wide) > 0, []
    for image in (a, b):
        d = np.linalg.norm(cv2.GaussianBlur(_lab(image), (0, 0), 1.0) - ground, axis=2)
        far = max(9.0, float(np.percentile(d[ring], 90)) + 3) if ring.any() else 9.0
        body = (d > far) & (wide > 0)
        s = _lab(cv2.GaussianBlur(image, (0, 0), 1.5)) - ground             # a shade is the ground's own colour, only darker; it lies flat, and no body stands round it
        shade = ((np.hypot(s[..., 1], s[..., 2]) < 7.5) & (s[..., 0] < -3) & (s[..., 0] > -40) & body).astype(np.uint8)
        whole = _bhara(cv2.morphologyEx(cv2.morphologyEx((body & (shade == 0)).astype(np.uint8), cv2.MORPH_OPEN, _k(3)), cv2.MORPH_CLOSE, _k(31)))
        n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(shade, cv2.MORPH_OPEN, _k(5)))
        for i in range(1, n if chhaya else 1):
            piece = lab == i
            if st[i, 4] > 60 and st[i, 2] > 1.6 * st[i, 3] and whole[piece].mean() < .45:
                body &= ~(cv2.dilate(piece.astype(np.uint8), _k(5)) > 0)
        body = cv2.morphologyEx(cv2.morphologyEx(body.astype(np.uint8), cv2.MORPH_OPEN, _k(3)), cv2.MORPH_CLOSE, _k(7))
        out.append(_bhara(body))
    return out


def _tukde(m, least: float = .003) -> list:
    import cv2
    import numpy as np
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    return [(lab == i).astype(np.uint8) for i in range(1, n) if st[i, 4] >= least * m.size]


def _baanto(big, seeds: list) -> list:
    """Two bodies that touch in one picture and stand apart in the other: each point goes to the one it lies nearer to, through the body."""
    import cv2
    import numpy as np
    core, marks = cv2.erode(big, _k(9)), np.zeros(big.shape, np.int32)
    for i, s in enumerate(seeds, 1):
        marks[(s > 0) & (core > 0)] = i
    marks[sum((s > 0).astype(int) for s in seeds) > 1] = 0
    marks[cv2.dilate(big, _k(5)) == 0] = len(seeds) + 1
    hill = np.clip(255 - cv2.distanceTransform(big, cv2.DIST_L2, 5) * 4, 0, 255).astype(np.uint8)
    cv2.watershed(np.dstack([hill] * 3), marks)
    return [_bhara(((marks == i) & (big > 0)).astype(np.uint8)) for i in range(1, len(seeds) + 1)]


def jode(first, second) -> tuple:
    """(pairs of one body in both pictures, how many of them have no other half)."""
    import numpy as np
    a, b = _tukde(first), _tukde(second)
    over = lambda x, y: int((x & y).sum()) / max(1, min(int(x.sum()), int(y.sum())))
    for mine, theirs in ((a, b), (b, a)):
        for x in list(mine):
            inside = [y for y in theirs if over(x, y) > .5 and all(over(z, y) <= over(x, y) for z in mine)]
            if len(inside) > 1:
                k = next(i for i, q in enumerate(mine) if q is x)
                mine[k:k + 1] = [p for p in _baanto(x, inside) if p.any()]
    mid = lambda m: np.array([np.where(m)[1].mean(), np.where(m)[0].mean()])
    likely = sorted(((over(x, y) + .3 * max(0, 1 - np.linalg.norm(mid(x) - mid(y)) / (.18 * first.shape[1])), i, j) for i, x in enumerate(a) for j, y in enumerate(b)), reverse=True)
    out, ua, ub = [], set(), set()
    for v, i, j in likely:
        if i in ua or j in ub or v < .1 or not .12 < a[i].sum() / b[j].sum() < 8:
            continue
        ua.add(i)
        ub.add(j)
        out.append((a[i], b[j]))
    return out, len(a) - len(ua) + len(b) - len(ub)


def _bantna(c, n: int):
    """n points at even steps round a closed line."""
    import numpy as np
    q = np.r_[c, c[:1]]
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]
    u = np.linspace(0, d[-1], n, endpoint=False)
    return np.stack([np.interp(u, d, q[:, i]) for i in (0, 1)], 1)


def kinara(m, n: int = 220):
    """A body's outline, always the same way round."""
    import cv2
    import numpy as np
    c = max(cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea)[:, 0].astype(float)
    return _bantna(c[::-1] if cv2.contourArea(c.astype(np.float32), True) < 0 else c, n)


def milao(p, q, keep: int = 60, slack: int = 60) -> tuple:
    """(points of the one outline, the same points on the other, the mean cost): the cheapest walk round both together."""
    import numpy as np
    size = lambda c: np.sqrt(max(1e-6, np.ptp(c[:, 0]) * np.ptp(c[:, 1])))
    unit = lambda d: d / np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6)
    way = lambda c, k: unit(np.roll(c, -k, 0) - np.roll(c, k, 0))
    bend = lambda c, k: (lambda u, v: u[:, 0] * v[:, 1] - u[:, 1] * v[:, 0])(unit(c - np.roll(c, k, 0)), unit(np.roll(c, -k, 0) - c))
    at = lambda c: (c - c.mean(0)) / size(c)
    n, step = len(p), .03
    cost = ((at(p)[:, None] - at(q)[None]) ** 2).sum(2) * 2 + (((p[:, None] - q[None]) / size(p)) ** 2).sum(2) * 2 + .25 * (1 - (way(p, 4)[:, None] * way(q, 4)[None]).sum(2)) + .45 * (bend(p, 8)[:, None] - bend(q, 8)[None]) ** 2
    best, line = None, np.arange(n)
    for s in range(0, n, 4):
        if best is not None and cost[line, (line + s) % n].mean() > 6 * cost.mean():
            continue
        c = np.full((n + 1, n + 1), 1e9)
        c[1:, 1:] = np.roll(cost, -s, 1)
        g = np.full((n + 1, n + 1), 1e9)
        g[0, 0] = 0
        for d in range(2, 2 * n + 1):                                       # by diagonals, all of one at once
            i = np.arange(max(1, d - n), min(n, d - 1) + 1)
            i = i[np.abs(2 * i - d) <= slack]
            if len(i):
                j = d - i
                g[i, j] = c[i, j] + np.minimum(np.minimum(g[i - 1, j - 1], g[i - 1, j] + step), g[i, j - 1] + step)
        if best is None or g[n, n] < best[0]:
            best = (float(g[n, n]), s, g)
    total, s, g = best
    i, j, walk = n, n, {}
    while i > 0 and j > 0:
        walk.setdefault(i - 1, []).append((j - 1 + s) % n)
        k = int(np.argmin([g[i - 1, j - 1], g[i - 1, j] + step, g[i, j - 1] + step]))
        i, j = (i - 1, j - 1) if k == 0 else (i - 1, j) if k == 1 else (i, j - 1)
    pairs = [(p[x], np.mean([q[y] for y in ys], 0) if max(ys) - min(ys) < n / 2 else q[ys[len(ys) // 2]]) for x, ys in sorted(walk.items())]
    pairs = pairs[::max(1, len(pairs) // keep)]
    return np.array([x for x, _ in pairs]), np.array([y for _, y in pairs]), total / n


class Chikna:
    """The smoothest map that takes the points P to Q (a thin plate), read on a coarse grid."""

    def __init__(self, p, q, lam: float = 20.0):
        import numpy as np
        n = len(p)
        m = np.zeros((n + 3, n + 3))
        m[:n, :n] = _U(((p[:, None] - p[None]) ** 2).sum(2)) + np.eye(n) * lam
        m[:n, n] = m[n, :n] = 1
        m[:n, n + 1:] = p
        m[n + 1:, :n] = p.T
        self.p, self.c = p, np.linalg.lstsq(m, np.r_[q, np.zeros((3, 2))], rcond=None)[0]

    def at(self, x):
        n = len(self.p)
        return _U(((x[:, None] - self.p[None]) ** 2).sum(2)) @ self.c[:n] + self.c[n] + x @ self.c[n + 1:]

    def grid(self, box: tuple, step: int = 6):
        import cv2
        import numpy as np
        x0, y0, x1, y1 = box
        gx, gy = np.arange(x0, x1 + step, step), np.arange(y0, y1 + step, step)
        yy, xx = np.meshgrid(gy, gx, indexing="ij")
        out = self.at(np.stack([xx.ravel(), yy.ravel()], 1).astype(float)).reshape(len(gy), len(gx), 2).astype(np.float32)
        yy, xx = np.mgrid[0:y1 - y0, 0:x1 - x0].astype(np.float32) / step
        return cv2.remap(out, xx, yy, cv2.INTER_LINEAR)


def _box(points, shape: tuple, pad: int = 16) -> tuple:
    import numpy as np
    low, high = np.maximum(points.min(0) - pad, 0).astype(int), np.minimum(points.max(0) + pad, (shape[1], shape[0])).astype(int)
    return int(low[0]), int(low[1]), int(high[0]), int(high[1])


def _lo(image, grid, edge=None):
    import cv2
    return cv2.remap(image, grid[..., 0], grid[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE if edge is None else cv2.BORDER_CONSTANT, borderValue=edge or 0)


EKTARFA = .8          # of what has changed, this much at least goes one way (from the one stuff to the other) where a thing is eaten away, wetted, rusted or spreads and stays where it is (.80 to 1.0 in 18 pairs of pictures; a stick that bends, leaves that hang .51 to .69: as much comes as goes; 2 January 2027)


FRONT = (.1, 12.5, 5.0)      # where the thing's own outline goes as well as this, or its inside lies so near, or the flow carries it so closely, no front is asked


def _doosri_cheez(a, b):
    """Where the two pictures are of other stuff, and not only a little otherwise."""
    import cv2
    import numpy as np
    d = np.linalg.norm(_lab(cv2.GaussianBlur(a, (0, 0), 2)) - _lab(cv2.GaussianBlur(b, (0, 0), 2)), axis=2)
    v = np.clip(d[d > 6], 0, 80).astype(np.uint8).reshape(-1, 1)
    far = min(max(9.0, .85 * cv2.threshold(v, 0, 255, cv2.THRESH_OTSU)[0]), 26.0) if len(v) > 50 else 20.0
    return cv2.morphologyEx(cv2.morphologyEx((d > far).astype(np.uint8), cv2.MORPH_CLOSE, _k(13)), cv2.MORPH_OPEN, _k(5))


def _chhota(x):
    import cv2
    return cv2.resize(x, (W // 4, H // 4), interpolation=cv2.INTER_AREA)


def ektarfa(a, b, m) -> float:
    """Of what has changed between the two, how much goes one way: 1 where all of it was the one stuff and is the other now, .5 where as much came as went."""
    import cv2
    import numpy as np
    small = _chhota(m.astype(np.float32)) > .5
    la, lb = (_lab(_chhota(cv2.GaussianBlur(x, (0, 0), 2))) for x in (a, b))
    n, piece, st, _ = cv2.connectedComponentsWithStats(small.astype(np.uint8))
    there = back = 0
    for i in range(1, n):
        if st[i, 4] < max(12, .08 * small.sum()):
            continue
        p = piece == i
        cv2.setRNGSeed(7)
        _, kind, _ = cv2.kmeans(np.vstack([la[p], lb[p]]).astype(np.float32), 2, None, (3, 30, .5), 4, cv2.KMEANS_PP_CENTERS)
        was, now = kind[:int(p.sum()), 0], kind[int(p.sum()):, 0]
        f, g = int(((was == 0) & (now == 1)).sum()), int(((was == 1) & (now == 0)).sum())
        there, back = there + max(f, g), back + min(f, g)
    return there / (there + back) if there else 0.0


def _kab(a, b, m, rough: float = .3, se=None):
    """When each changed place changes (0..1 of the time): a front that moves on. What is new comes from where it stands already: a place at the edge is its source when what lies beside it now looks as the place will look, and not as it looks. Where it stands nowhere yet, it begins as far as may be from what is still as it was;
    a spot with that all round it, in its own middle. As much changes in every moment as in any other. ``se``: the place of what does it (the water that eats at a bank): it begins where that touches it."""
    import heapq

    import cv2
    import numpy as np
    sm = (_chhota(m.astype(np.float32)) > .4).astype(np.uint8)
    h, w = sm.shape
    la, lb = (_lab(_chhota(cv2.GaussianBlur(x, (0, 0), 3))) for x in (a, b))
    far, near = cv2.distanceTransformWithLabels(sm, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
    ys, xs = np.where(sm == 0)
    if not len(ys) or not sm.any():
        return np.zeros((H, W), np.float32)
    of = np.zeros(int(near.max()) + 1, int)
    of[near[ys, xs]] = np.arange(len(ys))
    ny, nx = ys[of[near]], xs[of[near]]
    gy, gx = np.mgrid[0:h, 0:w]
    dy, dx = np.sign(ny - gy) * 2, np.sign(nx - gx) * 2                     # two steps out, and two in: at the edge itself the two are mixed
    oy, ox, iy, ix = np.clip(ny + dy, 0, h - 1), np.clip(nx + dx, 0, w - 1), np.clip(gy - dy, 0, h - 1), np.clip(gx - dx, 0, w - 1)
    new, old = np.linalg.norm(lb[iy, ix] - la[oy, ox], axis=2), np.linalg.norm(la[iy, ix] - la[oy, ox], axis=2)
    rim = (sm > 0) & (far < 1.6)
    seed = (rim & (new < .6 * old)).astype(np.uint8)
    seed &= (cv2.blur(seed.astype(np.float32), (5, 5)) > .12).astype(np.uint8)
    when, heap = np.full(sm.shape, np.inf, np.float32), []

    def begin(where):
        for y, x in zip(*np.where(where)):
            when[y, x] = 0
            heapq.heappush(heap, (0.0, int(y), int(x)))
    n, piece = cv2.connectedComponents(sm)
    side = None if se is None else cv2.dilate((_chhota(se.astype(np.float32)) > .5).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    for i in range(1, n):
        p = piece == i
        if side is not None and (p & side).any() and not (p & ~side).sum() < .2 * p.sum():
            begin(p & side)
            continue
        k, part, st, _ = cv2.connectedComponentsWithStats(cv2.dilate((seed & p).astype(np.uint8), np.ones((3, 3), np.uint8)) & p.astype(np.uint8))
        if k > 1 and st[1:, 4].max() >= max(3, .03 * rim[p].sum()):         # a few places that look so by chance are no source beside a whole side that is one
            begin(np.isin(part, [j for j in range(1, k) if st[j, 4] >= .3 * st[1:, 4].max()]))
            continue
        seam = rim & p & (old < .2 * new)
        if seam.sum() and seam.sum() < .8 * (rim & p).sum():
            away = cv2.distanceTransform((~seam).astype(np.uint8), cv2.DIST_L2, 5)
            begin(p & (away >= np.percentile(away[p], 93)))
        else:
            deep = cv2.distanceTransform(p.astype(np.uint8), cv2.DIST_L2, 5)
            begin(p & (deep >= deep.max() - .01))
    grain = cv2.GaussianBlur(np.random.default_rng(5).normal(0, 1, sm.shape).astype(np.float32), (0, 0), 2.2)
    slow = np.maximum(.3, 1 + rough * np.clip(grain / grain.std(), -1.5, 2))
    while heap:
        t, y, x = heapq.heappop(heap)
        if t > when[y, x]:
            continue
        for dy, dx, c in ((1, 0, 1), (-1, 0, 1), (0, 1, 1), (0, -1, 1), (1, 1, 1.41), (1, -1, 1.41), (-1, 1, 1.41), (-1, -1, 1.41)):
            v, u = y + dy, x + dx
            if 0 <= v < h and 0 <= u < w and sm[v, u] and (z := t + c * slow[v, u]) < when[v, u]:
                when[v, u] = z
                heapq.heappush(heap, (z, v, u))
    when[~np.isfinite(when)] = 0
    share = np.zeros_like(when)
    for i in range(1, n):
        p = piece == i
        share[p] = np.searchsorted(np.sort(when[p]), when[p]) / max(1, int(p.sum()))
    share = cv2.inpaint((share * 255).astype(np.uint8), 1 - sm, 3, cv2.INPAINT_TELEA).astype(np.float32) / 255
    return cv2.GaussianBlur(cv2.resize(share, (W, H), interpolation=cv2.INTER_LINEAR), (0, 0), 2)


def failao(a, b, m, soft: float = .07, se=None) -> tuple:
    """(a function: the picture at ``s`` of the way, where what is new has come as far as ``s``; a function: that part as a mask). For what stays where it is and is eaten away, wetted, rusted, or spreads; ``m``: where the two are of other stuff. What else differs between the two goes over slowly."""
    import cv2
    import numpy as np
    wide = cv2.dilate(m, _k(7))
    when, edge = _kab(a, b, wide, se=se), cv2.GaussianBlur(wide.astype(np.float32), (0, 0), 2.5)
    fa, fb = a.astype(np.float32), b.astype(np.float32)

    def come(s: float):
        v = np.clip((s * (1 + soft) - when) / soft, 0, 1)
        return v * v * (3 - 2 * v)

    def at(s: float):
        v = (come(s) * edge + s * (1 - edge))[..., None]
        return np.clip(fa * (1 - v) + fb * v, 0, 255).astype(np.uint8)
    return at, lambda s: (come(s) > .5).astype(np.uint8), wide


def _saath(line, was):
    """The same closed line, begun at that point of it at which it lies best on the line before."""
    import numpy as np
    if was is None:
        return line
    k = min(range(0, len(line), 2), key=lambda k: float(np.abs(np.roll(line, -k, 0) - was).sum()))
    return np.roll(line, -k, 0)


def kinare(come, wide, here, there, shares: list, n: int = 48) -> list:
    """The outline of a place at each of these shares of the way, in percent, where it changes by a front (``failao``): what of it was there stands until the front comes, what of it is new is there when it has come. ``here``, ``there``: its outline in the first picture and in the second (pixels); ``there`` None: nobody knows it there, and what the front has not reached (``wide``: what it reaches) is left of it. Both None: where the front has been."""
    import cv2
    import numpy as np
    fill = lambda q: cv2.fillPoly(np.zeros((H, W), np.uint8), [np.round(q).astype(np.int32)], 1) if q is not None and len(q) >= 3 else np.zeros((H, W), np.uint8)
    a, b, out, was = fill(here), fill(there), [], None
    far = lambda m: cv2.distanceTransform(m, cv2.DIST_L2, 5) - cv2.distanceTransform(1 - m, cv2.DIST_L2, 5)
    fa, fb = (far(a), far(b)) if a.any() and b.any() else (None, None)
    for s in shares:
        c = come(s)
        if fa is not None:                            # what the front does not pass (an edge that was drawn a little further in) goes evenly
            c = np.where(wide > 0, c, np.where(a > b, ((1 - s) * fa + s * fb <= 0), ((1 - s) * fa + s * fb > 0))).astype(np.uint8)
        m = c & wide if here is None and there is None else a & (1 - (c & wide)) if there is None else cv2.morphologyEx((a & b) | (a & (1 - b) & (1 - c)) | ((1 - a) & b & c), cv2.MORPH_OPEN, _k(3))
        was = _saath(kinara(m, n), was) if m.sum() > 60 else None if was is None else was.mean(0) + (was - was.mean(0)) * .5
        out.append(was)
    first = next((q for q in out if q is not None), None)
    if first is None:
        return []
    k = next(i for i, q in enumerate(out) if q is not None)
    small = first.mean(0) + (first - first.mean(0)) * .1
    return [[[round(float(x) / W * 100, 1), round(float(y) / H * 100, 1)] for x, y in (small if i < k else q)] for i, q in enumerate(out)]


def _dis(a, b):
    import cv2
    f = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    f.setFinestScale(1)
    grey = lambda i: cv2.createCLAHE(2.0, (8, 8)).apply(cv2.cvtColor(i, cv2.COLOR_BGR2GRAY))
    return f.calc(grey(a), grey(b), None)


def andar(a, b, ma, mb, p, q, more: int = 60) -> tuple:
    """(points inside the first, the same inside the second, how far in colour the two still are there): found by the flow between them once their outlines lie on each other, and kept only where the flow there and back agree."""
    import cv2
    import numpy as np
    half = (p + q) / 2
    box = _box(half, ma.shape, 12)
    ga, gb = Chikna(half, p).grid(box), Chikna(half, q).grid(box)
    x, y = _lo(a, ga), _lo(b, gb)
    m = (_lo(ma, ga) > 0) & (_lo(mb, gb) > 0)
    if not m.any() or min(m.shape) < 24:
        return np.zeros((0, 2)), np.zeros((0, 2)), 99.0
    there, back = _dis(x, y), _dis(y, x)
    yy, xx = np.mgrid[0:m.shape[0], 0:m.shape[1]].astype(np.float32)
    sure = m & (np.linalg.norm(there + _lo(back, np.dstack([xx + there[..., 0], yy + there[..., 1]])), axis=2) < 3)
    inner, step = cv2.erode(m.astype(np.uint8), _k(15)), max(14, int(np.sqrt(m.sum() / more)))
    read = lambda g, u: cv2.remap(g, np.float32([[u[0]]]), np.float32([[u[1]]]), cv2.INTER_LINEAR)[0, 0]
    pa, pb = [], []
    for v in range(step // 2, m.shape[0], step):
        for u in range(step // 2, m.shape[1], step):
            near = (slice(max(0, v - 3), v + 4), slice(max(0, u - 3), u + 4))
            if inner[v, u] and sure[near].mean() > .8:
                d, z = there[near].reshape(-1, 2).mean(0) / 2, np.array([u, v], np.float32)
                pa.append(read(ga, z - d))
                pb.append(read(gb, z + d))
    left = float(np.linalg.norm(_lab(x) - _lab(y), axis=2)[m].mean())
    return np.array(pa, float).reshape(-1, 2), np.array(pb, float).reshape(-1, 2), left


def tike(a, b, ma, mb, n: int = 40):
    """Points of the body that have not moved: it is drawn there alike in both, with a grain that would show it if it had."""
    import cv2
    import numpy as np
    d = np.linalg.norm(cv2.GaussianBlur(_lab(a), (0, 0), 1.0) - cv2.GaussianBlur(_lab(b), (0, 0), 1.0), axis=2)
    grey = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY).astype(np.float32)
    grain = cv2.GaussianBlur(np.abs(grey - cv2.GaussianBlur(grey, (0, 0), 4)), (0, 0), 3)
    ys, xs = np.where((cv2.blur((d < 4).astype(np.float32), (9, 9)) > .95) & (ma > 0) & (mb > 0) & (grain > 3))
    if len(xs) < 30:
        return np.zeros((0, 2))
    step, seen = max(8, int(np.sqrt(len(xs) / n))), {}
    for x, y in zip(xs, ys):
        seen.setdefault((x // step, y // step), (x, y))
    return np.array(list(seen.values()), float)


def _khisko(m, d):
    """A mask, pushed on by ``d``."""
    import cv2
    import numpy as np
    return cv2.warpAffine(m, np.float32([[1, 0, d[0]], [0, 1, d[1]]]), (m.shape[1], m.shape[0]), flags=cv2.INTER_NEAREST)


def jodi(a, b, andar_ke=(), wahi: bool = False) -> dict:
    """The two pictures laid on each other: {"hisse": [(body in the first, in the second, its points, the same points there)], "mel", "bacha", "akele"}; no ``hisse`` when nothing stands free."""
    import cv2
    import numpy as np

    from . import parat
    m = badla(a, b)
    bodies = sharir(a, b, m) if m.any() else None
    slide, rest = sarak(a, b, m, bodies) if bodies else [], m
    for g in slide:                                                          # what slides is out of the walk: it keeps its form
        rest = rest & (cv2.dilate(g["sab"], _k(15)) == 0).astype(np.uint8)
    pairs, alone = jode(*(sharir(a, b, rest) if slide else bodies)) if rest.any() else ([], 0)
    out, mel, left, whole = [], 0.0, 0.0, 0
    for ma, mb in pairs:
        ka, kb = kinara(ma), kinara(mb)
        p, q, cost = milao(ka, kb)
        if cost > .5 * MEL:                                                 # it has gone to another place as a whole (a handle that is pushed down): laid on each other there
            go = kb.mean(0) - ka.mean(0)
            p2, q2, cost2 = milao(ka + go, kb)
            if cost2 < .6 * cost:
                p, q, cost = p2 - go, q2, cost2
        for u, v in andar_ke:                                               # the map's own places inside it: a cell's vacuole
            u, v = np.array(u, float), np.array(v, float)
            hull = cv2.convexHull(u.astype(np.float32))[:, 0].astype(float)
            go = parat.wahi(a, b, hull) if wahi and cv2.contourArea(hull.astype(np.float32)) < .6 * ma.sum() else None
            if go is not None:                                              # it is the same there: it goes as it is, and nothing of it is pulled
                low, high = hull.min(0), hull.max(0)
                grid = np.stack(np.meshgrid(np.linspace(low[0], high[0], 9), np.linspace(low[1], high[1], 9)), -1).reshape(-1, 2)
                mine = np.vstack([_bantna(hull, 40), np.array([z for z in grid if cv2.pointPolygonTest(hull.astype(np.float32), (float(z[0]), float(z[1])), False) > 0]).reshape(-1, 2)])
                off = np.array([cv2.pointPolygonTest(hull.astype(np.float32), (float(z[0]), float(z[1])), True) for z in p]) < -6
                p, q = np.vstack([p[off], mine]), np.vstack([q[off], mine + go])
                continue
            held = lambda m_, z: np.mean([m_[min(m_.shape[0] - 1, max(0, int(y))), min(m_.shape[1] - 1, max(0, int(x)))] for x, y in z])
            au, av = (abs(cv2.contourArea(z.astype(np.float32))) for z in (u, v))
            if min(au, av) < 60 or held(ma, u) < .7 or held(mb, v) < .7 or not .08 < au / av < 12 or au > .8 * ma.sum():
                continue
            u, v = (z[::-1] if cv2.contourArea(z.astype(np.float32), True) < 0 else z for z in (u, v))
            iu, iv, c = milao(_bantna(u, 100), _bantna(v, 100), keep=26, slack=34)
            if c < .5:
                p, q = np.vstack([p, iu]), np.vstack([q, iv])
        pa, pb, bacha = andar(a, b, ma, mb, p, q)
        still = tike(a, b, ma, mb)
        moved = pa[np.linalg.norm(pa - pb, axis=1) > 5] if len(pa) else pa
        if len(still) and len(moved):                                       # a dark tread is alike where it was and where it is: what goes along with its neighbours has moved
            still = still[np.sqrt(((still[:, None] - moved[None]) ** 2).sum(2)).min(1) > 60]
        if len(still):
            near = np.sqrt(((p[:, None] - still[None]) ** 2).sum(2)).min(1) < 14
            keep = ~(near & (np.linalg.norm(p - q, axis=1) > 26))           # an outline's point beside what has not moved, sent far away: a wrong match
            p, q = np.vstack([p[keep], still]), np.vstack([q[keep], still])
        out.append((ma, mb, np.vstack([p, pa]), np.vstack([q, pb])))
        size = int(ma.sum() + mb.sum())
        mel, left, whole = mel + cost * size, left + bacha * size, whole + size
    for g in slide:
        p = kinara(g["chalta"], 40)
        g["hissa"], whole = len(out), whole + 2 * int(g["chalta"].sum())
        move = _khisko(g["chalta"], g["d"])
        out.append((g["chalta"], move, p, p + g["d"]) if not g["se"] else (move, g["chalta"], p + g["d"], p))
    return {"hisse": out, "mel": mel / whole if whole else None, "bacha": left / whole if whole else None, "akele": alone, "badla": m, "sarak": slide}


def khada(image, m, mine, other):
    """What of a body stands in this picture though it lies in the changed place: the edge of a pot over which a leaf has come to hang. It is a strip along what is alike in both (``m`` is where they differ), of that one's colour, and in the other picture something stands there too."""
    import cv2
    import numpy as np
    lab, same = _lab(cv2.GaussianBlur(image, (0, 0), 1.2)), m == 0
    steep = np.sqrt(sum(cv2.Sobel(lab[..., k], cv2.CV_32F, *d, ksize=3) ** 2 for k in range(3) for d in ((1, 0), (0, 1)))) / 8
    flat = ((mine > 0) & (steep < KHADA[0])).astype(np.uint8)
    n, piece, st, _ = cv2.connectedComponentsWithStats(flat, connectivity=4)
    stands, goes = np.zeros_like(flat), np.zeros_like(flat)
    for i in range(1, n):
        x, y, w, h, size = st[i]
        if size < 40:
            continue
        part = (slice(max(0, y - 8), y + h + 8), slice(max(0, x - 8), x + w + 8))
        it = (piece[part] == i).astype(np.uint8)
        rim = cv2.dilate(it, _k(3)) - it
        near = (cv2.dilate(it, _k(13)) > 0) & same[part]
        alike = near & (np.linalg.norm(lab[part] - np.median(lab[part][it > 0], axis=0), axis=2) < KHADA[1])
        beside = float((cv2.dilate(alike.astype(np.uint8), _k(13)) > 0)[rim > 0].mean())
        (stands if beside > KHADA[2] and (other[part] > 0)[it > 0].mean() > .9 else goes)[part][it > 0] = 1
    if not stands.any() or stands.sum() > KHADA[3] * (stands.sum() + goes.sum()):      # (a wheel is mostly the wall that is seen between its spokes: what lies on that goes with the wheel)
        return np.zeros_like(stands)
    far = lambda q: cv2.distanceTransform((q == 0).astype(np.uint8), cv2.DIST_L2, 5)
    return ((mine > 0) & (far(stands) < np.minimum(far(goes), 9))).astype(np.uint8)


KHADA = (3.0, 16.0, .33, .35)    # a step in colour from one pixel to the next that is an edge; how far in colour it may be from what stands beside it; how much of its rim must lie along that; and how much of a body may stand


_ease = lambda x: (lambda x: x * x * (3 - 2 * x))(min(1.0, max(0.0, x)))


SARAK = (.75, 14.0, 24, 40)      # how surely the far end is found again, how far in colour it may differ there, the least of it that is seen in both, and how far the mouth may have been drawn elsewhere (pixels of ``W`` x ``H``)


def _sarka(a, b, m, ma, mb) -> dict | None:
    """``sarak`` where the first picture shows more of what slides. ``ma``, ``mb``: a body of each, that may be the two ends of its way."""
    import cv2
    import numpy as np
    only = cv2.morphologyEx(ma & (cv2.dilate(mb, _k(5)) == 0), cv2.MORPH_OPEN, _k(5))
    parts = sorted(_tukde(only, .0004), key=lambda m: -int(m.sum()))
    if not parts:
        return None
    mid = lambda m: np.array([np.where(m)[1].mean(), np.where(m)[0].mean()])
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(np.float32)
    away = mid(mb) - mid(parts[0])
    if np.linalg.norm(away) < 8:
        return None
    away /= np.linalg.norm(away)
    far = (xx * away[0] + yy * away[1])
    ys, xs = np.where((ma > 0) & (far < far[ma > 0].min() + 42))             # its far end, looked for in the other picture
    x0, y0, x1, y1 = max(0, xs.min() - 4), max(0, ys.min() - 4), min(a.shape[1], xs.max() + 5), min(a.shape[0], ys.max() + 5)
    if min(x1 - x0, y1 - y0) < 12:
        return None
    seen = cv2.matchTemplate(b, a[y0:y1, x0:x1], cv2.TM_CCOEFF_NORMED)
    _, sure, _, (bx, by) = cv2.minMaxLoc(seen)
    d = np.array([bx - x0, by - y0], float)
    size = float(np.linalg.norm(d))
    if sure < SARAK[0] or size < SARAK[2]:
        return None
    way = d / size
    u, side = np.rint(xx * way[0] + yy * way[1]).astype(int), xx * way[1] - yy * way[0]
    low, edge = int(u[ma > 0].min()), side[ma > 0]                             # a part of its rod, and its mouth, are alike in both pictures: all that stands out along its way is its own
    strip = ((side > edge.min() - 4) & (side < edge.max() + 4) & (u > low - 6) & (u < low + .6 * a.shape[1])).astype(np.uint8)
    ma, mb = (_bhara(x) & strip for x in sharir(a, b, m | strip, chhaya=False))
    lab = cv2.connectedComponents(ma)[1]
    ends = lab[(ma > 0) & (u < low + 30)]
    if not len(ends):
        return None
    ma = (lab == np.bincount(ends).argmax()).astype(np.uint8)
    there = cv2.remap(b, xx + np.float32(d[0]), yy + np.float32(d[1]), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    body = ma > 0
    gap, low = np.linalg.norm(_lab(cv2.GaussianBlur(a, (0, 0), 1.0)) - _lab(cv2.GaussianBlur(there, (0, 0), 1.0)), axis=2)[body], int(u[body].min())
    at, n = u[body] - low, int(u[body].max()) - low + 1
    wide = np.bincount(at, minlength=n).astype(float)
    off = np.bincount(at, weights=gap, minlength=n) / np.maximum(wide, 1)
    end = next((i for i in range(n - 4) if (off[i:i + 4] > SARAK[1]).all()), n)      # so far it is the same piece in both: there the other picture has the mouth into which it goes
    if end < SARAK[2] or end >= n or off[:end].mean() > SARAK[1] * .7:
        return None
    wb = np.bincount((u[mb > 0] - low).clip(0), minlength=n + 400).astype(float)
    begin = int(end + size)
    lips = [begin, *([k] if (k := next((k for k in range(begin + 3, begin + SARAK[3]) if wb[k] > 1.6 * max(4.0, np.median(wb[begin:k]))), None)) else [])]      # right where it ends, or a little on, where the other picture's rod comes to what is wider
    r = SARAK[3]
    for lip in (low + k for k in lips):
        ys, xs = np.where((mb > 0) & (u >= lip) & (u < lip + 20))             # the mouth, looked for in the first picture
        if len(xs) < 60:
            continue
        x0, y0, x1, y1 = max(0, xs.min() - 4), max(0, ys.min() - 4), min(a.shape[1], xs.max() + 5), min(a.shape[0], ys.max() + 5)
        gx, gy = max(0, x0 - r), max(0, y0 - r)
        _, sure, _, (bx, by) = cv2.minMaxLoc(cv2.matchTemplate(a[gy:y1 + r, gx:x1 + r], b[y0:y1, x0:x1], cv2.TM_CCOEFF_NORMED))
        go = np.array([x0 - gx - bx, y0 - gy - by], float)                    # drawn a little further on or back
        gone = float(go @ way)
        first = lip - gone
        if sure < SARAK[0] or np.linalg.norm(go - gone * way) > 5 or abs(gone) > min(r, .5 * size) or first - low >= n:
            continue
        hid = wide[end:int(first - low)]                                      # what has gone in: one rod that fits through the mouth, and nothing between it and the mouth
        mouth = float(np.ptp(xs * way[1] - ys * way[0]))
        went = lambda upto: float((m[body & (u < upto)] > 0).mean())          # where it was it is no more: a far hedge along the same way is alike in both, and has gone nowhere
        if len(hid) >= .4 * size and hid.min() >= 2 and np.median(hid) <= 1.1 * mouth and went(low + min(30, size)) > .7 and went(first) > .5:
            return {"d": d, "way": way, "munh": (float(first), float(lip)), "chalta": (body & (u < first)).astype(np.uint8), "chauda": ((ma > 0) & (u >= first) & (u < first + 20)).astype(np.uint8), "sab": ((ma | mb) & (u < max(first, lip) + 110)).astype(np.uint8)}
    return None


def sarak(a, b, m, bodies) -> list:
    """The bodies of which one piece slides into the other as it is (a pump's rod, a piston, a drawer): [{"d": how far it goes, "way", "munh": where the mouth is in both, along that way, "chalta": what slides, as the picture shows it that shows more of it, "se": which picture that is, "sab": all of the body in
    both}]. Laid on each other as one bending outline, the collar of a pump ran along its rod (11.10.4 b, line 28, 2 January 2027)."""
    first, second = (_tukde(x, .0008) for x in bodies)
    if not first or not second or len(first) * len(second) > 30:
        return []
    out = []
    for x, y, mine, theirs, se in ((a, b, first, second, 0), (b, a, second, first, 1)):
        for c in mine:
            if any((c & g["sab"]).sum() > .3 * c.sum() for g in out):
                continue
            got = next((g for o in theirs if (g := _sarka(x, y, m, c, o))), None)
            out += [{**got, "se": se}] if got else []
    return out


def pal(a, b, j: dict):
    """A function: the picture at ``s`` of the way (0 the first state, 1 the second)."""
    import cv2
    import numpy as np
    shape = a.shape[:2]
    ua, ub = np.zeros(shape, np.uint8), np.zeros(shape, np.uint8)
    sliding = {g["hissa"] for g in j.get("sarak") or []}
    hisse = [(ma, mb, p, q) if i in sliding else (ma & (khada(a, j["badla"], ma, mb) == 0), mb & (khada(b, j["badla"], mb, ma) == 0), p, q) for i, (ma, mb, p, q) in enumerate(j["hisse"])]      # what stands is ground to what goes
    for ma, mb, *_ in hisse:
        ua, ub = ua | ma, ub | mb
    da, db = cv2.dilate(ua, _k(7)), cv2.dilate(ub, _k(7))
    slide = {g["hissa"]: dict(g) for g in j.get("sarak") or []}
    ka, kb = da.copy(), db.copy()                # what goes away from each picture: of a body that slides in only what slides, its mouth stays
    for i, g in slide.items():
        g["u"] = np.float32(g["way"][0]) * np.arange(shape[1], dtype=np.float32)[None] + np.float32(g["way"][1]) * np.arange(shape[0], dtype=np.float32)[:, None]
        for k, full, n in ((ka, da, 0), (kb, db, 1)):
            mine = cv2.dilate(j["hisse"][i][n], _k(7)) * (g["u"] < g["munh"][0 if n == g["se"] else 1]).astype(np.uint8)
            k[cv2.dilate(j["hisse"][i][n], _k(9)) > 0] = 0
            k |= mine
            full |= cv2.dilate(g["sab"], _k(7))
    half = (shape[1] // 2, shape[0] // 2)

    def close(image, gap):                       # behind what stands there in both: closed from right beside it, its shade too
        return cv2.resize(cv2.inpaint(cv2.resize(image, half, interpolation=cv2.INTER_AREA), cv2.resize(gap, half, interpolation=cv2.INTER_NEAREST), 5, cv2.INPAINT_TELEA), (shape[1], shape[0]), interpolation=cv2.INTER_LINEAR).astype(np.float32)
    fa, fb, na, nb, xa, xb = a.astype(np.float32), b.astype(np.float32), *((m > 0)[..., None] for m in (da, db, ka, kb))
    shade = close(np.clip(fa - fb + 128, 0, 255).astype(np.uint8), cv2.dilate(ua | ub, _k(9))) - 128      # the light round the thing is not the same in both (its shade goes with it): what is laid in from the other picture takes this one's
    bga, bgb = np.where(~xa, fa, np.where(~nb, fb + shade, close(a, ua if not slide else da | ka))), np.where(~xb, fb, np.where(~na, fa - shade, close(b, ub if not slide else db | kb)))
    soft = lambda m: cv2.GaussianBlur(cv2.erode(m, _k(3)).astype(np.float32), (0, 0), 1.0)
    rows = [(soft(ma), soft(mb), p, q) for ma, mb, p, q in hisse]
    here = np.dstack(np.meshgrid(np.arange(shape[1]), np.arange(shape[0]))).astype(np.float32)

    def andar_jaye(out, g: dict, z: float, s: float):
        """What slides, ``z`` of its way in, goes under the mouth, which stands where it is at ``s``."""
        u, way, (one, two) = g["u"], g["way"].astype(np.float32), g["munh"]
        z, back = (1 - z, 1 - s) if g["se"] else (z, s)                      # (from the picture that shows more of it)
        first, other = (bgb, bga) if g["se"] else (bga, bgb)
        lip, gone = one + (two - one) * back, two - one
        if abs(gone) > .5:                                                   # drawn elsewhere in the two, it goes there, and its barrel gives by so much
            held = lambda mouth: np.clip((mouth + 110 - u) / 80, 0, 1) * np.clip((u - mouth + 60) / 30, 0, 1)
            band = g["patti"] * np.clip((lip + 110 - u) / 20, 0, 1) * np.clip((u - lip + 50) / 20, 0, 1)
            moved = lambda image, by: _lo(image.astype(np.float32), here - (by * held(lip))[..., None] * way)
            w = _ease(back)
            out = out * (1 - band[..., None]) + (moved(first, gone * back) * (1 - w) + moved(other, -gone * (1 - back)) * w) * band[..., None]
        by = here - (g["d"] * z).astype(np.float32)
        alpha = (_lo(g["roop"][0], by, 0) * np.clip(lip - u, 0, 1))[..., None]
        return out * (1 - alpha) + _lo(g["roop"][1], by, 0) * alpha
    for g in slide.values():
        g["roop"] = (soft(g["chalta"]), fb if g["se"] else fa)
        side = here[..., 1] * np.float32(g["way"][0]) - here[..., 0] * np.float32(g["way"][1])      # as wide as the mouth, all along the way
        mine = side[g["chauda"] > 0]
        g["patti"] = cv2.GaussianBlur((np.abs(side - (mine.max() + mine.min()) / 2) < np.ptp(mine) / 2 + 4).astype(np.float32), (0, 0), 2)

    def at(s: float, apna: dict | None = None):
        out = bga * (1 - s) + bgb * s
        for i, (ma, mb, p, q) in enumerate(rows):
            z = (apna or {}).get(i, s)               # (what does the work goes by its own beat: ``baar_baar``)
            if i in slide:
                out = andar_jaye(out, slide[i], z, s)
                continue
            w, r = _ease((z - .38) / .24), (1 - z) * p + z * q
            box = _box(r, shape)
            ga, gb = Chikna(r, p).grid(box), Chikna(r, q).grid(box)
            alpha = (_lo(ma, ga, 0) * (1 - w) + _lo(mb, gb, 0) * w)[..., None]
            there = (slice(box[1], box[3]), slice(box[0], box[2]))
            out[there] = out[there] * (1 - alpha) + (_lo(fa, ga, 0) * (1 - w) + _lo(fb, gb, 0) * w) * alpha
        return np.clip(out, 0, 255).astype(np.uint8)
    return at


def baar_baar(t: float, n: int) -> tuple:
    """(how far the change has come at ``t`` of its time, where what does it stands: 0 as in the first picture, 1 as in the second), when it is done in ``n`` strokes: each stroke brings the change on by its share, and between two it goes back for the next."""
    z = min(1.0, max(0.0, t)) * (2 * n - 1)
    i = min(2 * n - 2, int(z))
    f = _ease(z - i)
    return ((i // 2 + (f if i % 2 == 0 else 1.0)) / n, f if i % 2 == 0 else 1.0 - f)


def karne_wale(j: dict, andar_ke=()) -> set:
    """Which bodies do the work: those in which none of the map's places lies that is told in both pictures (the wheel is named, the pump's handle beside it is not); without such a name all but the largest."""
    import cv2
    import numpy as np
    held = lambda m, z: np.mean([m[min(m.shape[0] - 1, max(0, int(y))), min(m.shape[1] - 1, max(0, int(x)))] for x, y in z])
    inside = lambda m, z: float((m & cv2.fillPoly(np.zeros_like(m), [np.array(z, np.int32)], 1)).sum()) / max(1, int(m.sum()))
    told = {i for i, (ma, *_) in enumerate(j["hisse"]) for u, _ in andar_ke if held(ma, u) > .5 or inside(ma, u) > .5}
    told = told or {max(range(len(j["hisse"])), key=lambda i: int(j["hisse"][i][0].sum()), default=-1)}
    return set(range(len(j["hisse"]))) - told


def raah(j: dict, poly: list, s: float) -> list:
    """Where an outline of the first picture stands at ``s`` of the way, in percent: it goes with the body in which it lies. An outline that is meant for the whole of that body takes the body's own edge (the eyes had drawn an oval round a flat tyre, and carried along it was no tyre: the air stood under the ground)."""
    import cv2
    import numpy as np
    q = np.array([(x / 100 * W, y / 100 * H) for x, y in poly], float)
    held = lambda m: np.mean([m[min(H - 1, max(0, int(y))), min(W - 1, max(0, int(x)))] for x, y in q])
    row = max(j["hisse"], key=lambda r: held(r[0]), default=None)
    if row is None or held(row[0]) < .5:
        return [[round(float(x), 1), round(float(y), 1)] for x, y in poly]
    mine = cv2.fillPoly(np.zeros(row[0].shape, np.uint8), [np.round(q).astype(np.int32)], 1)
    if (mine & row[0]).sum() > .7 * (mine | row[0]).sum():
        whole = cv2.morphologyEx(row[0].astype(np.uint8), cv2.MORPH_OPEN, _k(25))      # (without a hose that hangs on it)
        q = kinara(whole if whole.any() else row[0], 48)
    out = Chikna(row[2], (1 - s) * row[2] + s * row[3]).at(q)
    return [[round(float(x) / W * 100, 1), round(float(y) / H * 100, 1)] for x, y in out]


def raah_tak(j: dict, here: list, there, shares: list, gaya: bool = False) -> list:
    """``raah`` at each of these shares. Where the thing's own walk does not bring the outline to where it is known to be in the second picture (``there``, percent; the water round an ice, which is no part of the ice), the one outline goes straight over into the other. ``gaya``: in the second picture it is gone: it dwindles to its foot."""
    import cv2
    import numpy as np
    if gaya and not there:
        foot = (sum(q[0] for q in here) / len(here), max(q[1] for q in here))
        return [[[round(x + (foot[0] - x) * s * .97, 1), round(y + (foot[1] - y) * s * .97, 1)] for x, y in here] for s in shares]
    way = [raah(j, here, s) for s in shares]
    if not there:
        return way
    fill = lambda q: cv2.fillPoly(np.zeros((H, W), np.uint8), [np.round(_px(q)).astype(np.int32)], 1)
    a, b = fill(way[-1]), fill(there)
    if (a & b).sum() > .6 * (a | b).sum():
        return way
    a, b = _bantna(np.array(_px(here), float), 48), _bantna(np.array(_px(there), float), 48)
    if cv2.contourArea(a.astype(np.float32), True) * cv2.contourArea(b.astype(np.float32), True) < 0:
        b = b[::-1]
    b = _saath(b, a)
    return [[[round(float(x) / W * 100, 1), round(float(y) / H * 100, 1)] for x, y in a * (1 - s) + b * s] for s in shares]


def _gaya(other, poly: list) -> bool:
    """Whether of a place that nobody found in the second picture a good part is otherwise there."""
    import cv2
    import numpy as np
    m = cv2.fillPoly(np.zeros((H, W), np.uint8), [np.round(_px(poly)).astype(np.int32)], 1)
    return bool(m.sum()) and float(other[m > 0].mean()) > .5


def bahav(a, b):
    """``pal`` for a thing that does not stand free (a pore that shuts in a green skin): the flow between the two carries it. (function, how far in colour the two still are where they differ.)"""
    import cv2
    import numpy as np
    m = cv2.GaussianBlur(cv2.dilate(badla(a, b), _k(25)).astype(np.float32), (0, 0), 6)[..., None]
    there, back = (cv2.GaussianBlur(f, (0, 0), 2.5) * m for f in (_dis(a, b), _dis(b, a)))
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(np.float32)
    here, fa, fb = np.dstack([xx, yy]), a.astype(np.float32), b.astype(np.float32)

    def at(s: float):
        w = _ease((s - .2) / .6)
        out = _lo(fa, here + back * s) * (1 - w) + _lo(fb, here + there * (1 - s)) * w
        return np.clip(out * m + (fa * (1 - s) + fb * s) * (1 - m), 0, 255).astype(np.uint8)
    x, y = at(.499), _lo(fb, here + there * .5)
    hard = badla(a, b) > 0
    gap = np.linalg.norm(_lab(_lo(fa, here + back * .5)) - _lab(y), axis=2)
    return at, float(gap[hard].mean()) if hard.any() else 0.0


BAHAV_BACHA = 16.0      # above this the flow does not carry it: the two would show through each other


def _padho(path):
    import cv2
    import numpy as np
    return cv2.resize(cv2.imdecode(np.frombuffer(Path(path).read_bytes(), np.uint8), cv2.IMREAD_COLOR), (W, H), interpolation=cv2.INTER_AREA)


_px = lambda poly: [(x / 100 * W, y / 100 * H) for x, y in poly]


def _naapo(a, b, andar_ke, wahi: bool = False) -> dict:
    """``jodi``, from the side from which the two lie on each other better: the walk round both is not quite the same from the other."""
    j, other = jodi(a, b, andar_ke, wahi), jodi(b, a, [(v, u) for u, v in andar_ke], wahi)
    if other["hisse"] and (not j["hisse"] or other["mel"] + other["bacha"] / 100 < j["mel"] + j["bacha"] / 100):
        j = dict(other, hisse=[(mb, ma, q, p) for ma, mb, p, q in other["hisse"]], sarak=[{**g, "se": 1 - g["se"]} for g in other["sarak"]])
    return j


def ho_sakta(a_path, b_path) -> bool | str | None:
    """Whether the thing can go from the one picture to the other by ``banao``: True, False, or "mushkil" when it goes but a picture half-way would carry it better; None when nobody can tell here (no OpenCV)."""
    try:
        import cv2  # noqa: F401
    except ImportError:
        return None
    a, b = _padho(a_path), _padho(b_path)
    j = _naapo(a, b, [])
    walks = bool(j["hisse"] and j["mel"] <= MEL and j["bacha"] <= BACHA)
    if walks and j["mel"] <= MUSHKIL:
        return True
    return True if not walks and bahav(a, b)[1] <= BAHAV_BACHA else "mushkil" if walks else False


NADI = re.compile(r"(?i)\b(?:nadi|nadiya\w*|dhaara?|river|stream|samudra|samundar|sea|nahar|canal|jharna)\b")      # water that flows


def _hissa(poly: list) -> float:
    """How much of the picture a place is, in percent."""
    return abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(poly, [*poly[1:], poly[0]]))) / 200


def banao(a_path, b_path, andar_ke=(), kitne: int = KITNE, jagah: dict | None = None, baar: int = 1, ghul: bool = False, wahan: dict | None = None, gire: tuple | None = None) -> tuple:
    """(frames between the two, as arrays of W x H; what was measured). ``andar_ke``: outlines of one place in both, in percent of the picture; ``jagah``: {name: its outline in the first}, whose outline in every frame comes back in "raah" (``wahan``: the same in the second; given only where the line's action is one of ``do_ghar`` or ``tukde``, and then the ways by a front, by things on their own and by pieces that fall are open too); ``ghul``: this is the last little of a way that went by pictures half-way: where it does not go by itself it melts, in few frames."""
    try:
        import cv2
        import numpy as np
    except ImportError:
        return [], {"how": "nahi", "kyun": "no OpenCV here"}
    if gire is not None:                                     # a rod that bends under a load and breaks is the first picture's all the way (bie/brain/jhukna.py)
        from . import jhukna, khokhla, tukde
        if got := jhukna.beech_me(a_path, b_path, jagah or {}, wahan or {}, tukde.KITNE, tukde.SHURU) or khokhla.beech_me(a_path, b_path, jagah or {}, wahan or {}):      # ... and so is what water hollows from below (bie/brain/khokhla.py)
            return got
    a, b, andar_ke = _padho(a_path), _padho(b_path), [(_px(u), _px(v)) for u, v in andar_ke]
    j = _naapo(a, b, andar_ke, wahi=wahan is not None)
    note = {"mel": None if j["mel"] is None else round(j["mel"], 3), "bacha": None if j["bacha"] is None else round(j["bacha"], 1), "akele": j["akele"]}
    walks, flow = bool(j["hisse"] and j["mel"] <= MEL and j["bacha"] <= BACHA), None
    other = _doosri_cheez(a, b)
    front = wahan is not None and not (walks and (j["mel"] <= FRONT[0] or j["bacha"] <= FRONT[1])) and not j["sarak"] and other.any() and ektarfa(a, b, other) >= EKTARFA
    if front and not walks:
        flow = bahav(a, b)
        front = flow[1] > FRONT[2]
    things, fell = [], None
    if gire is not None and not (walks and j["mel"] <= FRONT[0]):                                                     # what breaks off falls (bie/brain/tukde.py); ``gire``: the states before the two, and after them
        from . import tukde
        fell = tukde.jode(a, b, *([_padho(p) for p in ps] for ps in gire), {n: _px(q) for n, q in (jagah or {}).items()})
        taken = None if fell else tukde.bahta(a, b, *([_padho(p) for p in ps] for ps in gire), next((np.array(_px(q)) for n, q in (jagah or {}).items() if NADI.search(n)), None))
        if taken:
            at, note["how"], fell = tukde.bahao(a, b, taken), "baha", {"baha": 1}
            note["raah"] = {n: [(jagah or {}).get(n) or q] * (kitne + 2) for n, q in {**(wahan or {}), **(jagah or {})}.items()}
    if fell and "baha" not in fell:
        kitne, at, note["how"], note["tukde"] = tukde.KITNE, tukde.girao(a, b, fell), "tukde", len(fell["tukde"])
        shares = [k / (kitne + 1) for k in range(kitne + 2)]
        note["raah"] = tukde.raah(fell, jagah or {}, wahan or {}, shares)
    elif not fell and wahan is not None and jagah and baar <= 1 and not j["sarak"] and not (walks and j["mel"] <= FRONT[0]):      # what stands on its own goes on its own (bie/brain/parat.py)
        from . import parat
        px = lambda d: {n: _px(q) for n, q in (d or {}).items()}
        things = parat.cheezein(a, b, px(jagah), px(wahan))
    if fell:
        pass
    elif things:
        shares = [k / (kitne + 1) for k in range(kitne + 2)]
        (at, note["raah"]), note["how"] = parat.alag(a, b, things, px(jagah), px(wahan), shares), "parat"
        note["cheezein"] = {c["naam"]: "wahi" if c["wahi"] else "roop" for c in things}
    elif front:                                                              # it stays where it is, and is eaten away, wetted, rusted, or spreads
        eats = next((_px(q) for n, q in (jagah or {}).items() if NADI.search(n)), None) if gire is not None else None
        (at, come, wide), note["how"] = failao(a, b, other, se=None if eats is None else cv2.fillPoly(np.zeros((H, W), np.uint8), [np.round(eats).astype(np.int32)], 1)), "failao"
        names, shares = dict.fromkeys([*(jagah or {}), *(wahan or {})]), [k / (kitne + 1) for k in range(kitne + 2)]
        note["raah"] = {name: way for name in names if (way := kinare(come, wide, *(_px(x[name]) if (x or {}).get(name) else None for x in (jagah, wahan)), shares))}
        note["raah"]["~naya"] = kinare(come, wide, None, None, shares)
    elif walks:
        at, note["how"] = pal(a, b, j), "kinara"
        note.update({"sarak": len(j["sarak"])} if j["sarak"] else {})
        workers = karne_wale(j, andar_ke) if baar > 1 else set()
        if workers:                                                          # stroke by stroke, as long as so many strokes take
            kitne, whole = max(kitne, BAAR_KE * (2 * baar - 1)), at
            note["baar"] = baar
            at = lambda t: whole((z := baar_baar(t, baar))[0], {i: z[1] for i in workers})
        shares = [baar_baar(k / (kitne + 1), baar)[0] if workers else k / (kitne + 1) for k in range(kitne + 2)]
        note["raah"] = {name: raah_tak(j, poly, (wahan or {}).get(name), shares, wahan is not None and name not in wahan and _gaya(badla(a, b, 4.0), poly)) for name, poly in (jagah or {}).items() if wahan is None or _hissa(poly) < 30}
    else:
        at, gap = flow or bahav(a, b)
        note.update(how="bahav", bahav=round(gap, 1))
        if gap > BAHAV_BACHA and ghul:
            kitne, note["how"] = GHUL_KE, "ghul"
        elif gap > BAHAV_BACHA:
            return [], {**note, "how": "nahi", "kyun": "the two states cannot be laid on each other"}
    m = cv2.dilate(j["badla"], _k(41))
    ys, xs = np.where(m > 0)
    if not len(xs):
        return [], {**note, "how": "nahi", "kyun": "the two are alike"}
    note["box"] = [round(float(v), 4) for v in (xs.min() / W, ys.min() / H, (xs.max() + 1) / W, (ys.max() + 1) / H)]
    return [at(k / (kitne + 1)) for k in range(1, kitne + 1)], note


def phoolo(a_path, b_path, andar_ke=()) -> list:
    """The full thing of the first picture pressed a little further by what is in it: it goes on by the way on which it came to be full from the second (a cell's wall gives under the water and comes back). [] where the two cannot be laid on each other."""
    try:
        import cv2  # noqa: F401
    except ImportError:
        return []
    a, b = _padho(a_path), _padho(b_path)
    j = jodi(a, b, [(_px(u), _px(v)) for u, v in andar_ke])
    if not j["hisse"] or j["mel"] > MEL or j["bacha"] > BACHA:
        return []
    at = pal(a, b, j)
    return [at(-PHOOL_TAK * k / PHOOL) for k in range(1, PHOOL + 1)]


def khaal(image, poly: list, most: float = .14) -> float:
    """How thick the coat of one colour is that lies just inside an outline (the black of a tyre round its bright rim), in percent of the picture's width; 0 where the thing is no ring: what is in it then is in all of it."""
    import numpy as np
    look = _lab(image)
    q = np.array(_px(poly), float)
    ring = np.vstack([q, q[:1]])
    far = np.r_[0, np.cumsum(np.hypot(*np.diff(ring, axis=0).T))]
    u = np.linspace(0, far[-1], 120, endpoint=False)
    p = np.stack([np.interp(u, far, ring[:, 0]), np.interp(u, far, ring[:, 1])], 1)
    way = np.roll(p, -2, 0) - np.roll(p, 2, 0)
    inward = np.stack([-way[:, 1], way[:, 0]], 1)
    inward /= np.linalg.norm(inward, axis=1)[:, None] + 1e-9
    inward *= np.sign(((q.mean(0) - p) * inward).sum(1))[:, None]
    at = lambda k, r: look[int(np.clip(p[k, 1] + inward[k, 1] * r, 0, H - 1)), int(np.clip(p[k, 0] + inward[k, 0] * r, 0, W - 1))]
    coat = np.median([at(k, r) for k in range(len(p)) for r in (6, 9, 12)], axis=0)
    thick = [next((r for r in range(8, int(most * W)) if all(np.linalg.norm(at(k, r + z) - coat) > 22 for z in (0, 2, 4, 6))), 0) for k in range(len(p))]
    found = [r for r in thick if r]
    return round(float(np.median(found)) / W * 100, 2) if len(found) > .7 * len(p) and np.percentile(found, 80) < 1.6 * np.percentile(found, 20) else 0.0


def nali(image, start: tuple, goal) -> list:
    """The way that leads from a point to the thing in the mask ``goal`` through what is painted there and not through the open ground (a pump's barrel and its hose), in its middle: [[x, y, its half width], ...] in percent, [] when nothing leads to it."""
    import heapq

    import cv2
    import numpy as np
    small = cv2.resize(image, (W // 2, H // 2), interpolation=cv2.INTER_AREA)
    off = np.clip(np.linalg.norm(_lab(small) - _lab(cv2.medianBlur(small, 121)), axis=2) / 35, 0, 1)      # how unlike the ground round it
    wide = cv2.distanceTransform(cv2.morphologyEx((off > .22).astype(np.uint8), cv2.MORPH_CLOSE, _k(5)), cv2.DIST_L2, 5)
    cost, end = (1 + 5 / (1 + np.minimum(wide, 3))) / (.04 + off), cv2.resize(goal.astype(np.uint8), (W // 2, H // 2), interpolation=cv2.INTER_NEAREST) > 0
    best, came = np.full(cost.shape, np.inf), {}
    first = (int(np.clip(start[1] / 2, 0, H // 2 - 1)), int(np.clip(start[0] / 2, 0, W // 2 - 1)))
    best[first], heap, last = 0.0, [(0.0, first)], None
    while heap:
        d, (y, x) = heapq.heappop(heap)
        if d > best[y, x]:
            continue
        if end[y, x]:
            last = (y, x)
            break
        for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)):
            b = (y + dy, x + dx)
            if 0 <= b[0] < H // 2 and 0 <= b[1] < W // 2 and (new := d + cost[b] * (1.41 if dy and dx else 1)) < best[b]:
                best[b], came[b] = new, (y, x)
                heapq.heappush(heap, (new, b))
    way = [last] if last else []
    while way and way[-1] in came:
        way.append(came[way[-1]])
    way = way[::-1]
    if len(way) < 8 or np.mean([off[p] < .2 for p in way]) > .25:            # it went over the open ground: nothing leads there
        return []
    pts = np.array([(x, y) for y, x in way], float)
    pts = np.stack([np.convolve(np.pad(pts[:, i], 4, mode="edge"), np.ones(9) / 9, mode="valid") for i in (0, 1)], 1)
    half = np.array([wide[y, x] for y, x in way])
    half = np.minimum(np.convolve(np.pad(half, 4, mode="edge"), np.ones(9) / 9, mode="valid"), 1.4 * np.median(half))
    return [[round(float(pts[k, 0]) / (W // 2) * 100, 1), round(float(pts[k, 1]) / (H // 2) * 100, 1), round(float(half[k]) / (W // 2) * 100, 2)] for k in [*range(0, len(pts) - 1, max(1, len(pts) // 28)), len(pts) - 1]]


def naali(way: list, g: dict | None) -> tuple:
    """(the way, up to which point of it lies the barrel): what slides in goes straight through a mouth, and as far as the way goes on in that line behind the mouth it is the barrel, as wide as its mouth; there what is pushed on waits, and the way runs in its middle. (the way as it is, 0) where nothing slides."""
    import numpy as np
    if not g or len(way) < 4:
        return way, 0
    ys, xs = np.where(g["chauda"] > 0)
    side = xs * g["way"][1] - ys * g["way"][0]
    mid, half = float(np.median(side)), float(np.ptp(side)) / 2
    at = lambda u: (u * g["way"][0] + mid * g["way"][1], u * g["way"][1] - mid * g["way"][0])
    off = lambda p: p[0] / 100 * W * g["way"][1] - p[1] / 100 * H * g["way"][0] - mid
    along = lambda p: p[0] / 100 * W * g["way"][0] + p[1] / 100 * H * g["way"][1]
    last = next((i for i, p in enumerate(way) if abs(off(p)) > 1.1 * half), len(way)) - 1
    begin = g["munh"][1] + 14
    if last < 2 or along(way[last]) - begin < 3 * half:
        return way, 0
    steps, thin = max(4, last), 1.2 * sorted(p[2] for p in way[last + 1:] or way)[len(way[last + 1:] or way) // 4]      # (where the hose lies along the edge of the floor it is no wider than elsewhere)
    line = [at(begin + (along(way[last]) - begin) * k / steps) for k in range(steps + 1)]
    return [[round(float(x) / W * 100, 1), round(float(y) / H * 100, 1), round(.8 * half / W * 100, 2)] for x, y in line] + [[p[0], p[1], min(p[2], thin)] for p in way[last + 1:]], steps


def andar_kya(a_path, b_path, andar_ke=(), jagah: dict | None = None, baar: int = 1) -> dict:
    """What is to be known of a thing that fills or empties between two pictures, for the crowd in it (``hote_hue``, "bheed"): {"baar": in how many strokes, "moti": {a place: how thick its coat is, where it is a ring}, "aaye": the way from what does the work to the thing}."""
    try:
        import cv2
        import numpy as np
    except ImportError:
        return {}
    b, pairs = _padho(b_path), [(_px(u), _px(v)) for u, v in andar_ke]
    out = {"baar": baar, "moti": {n: t for n, poly in (jagah or {}).items() if hote_bada(poly) and (t := khaal(b, poly))}}
    if baar > 1:
        j = _naapo(_padho(a_path), b, pairs)
        works = karne_wale(j, pairs)
        big = max((i for i in range(len(j["hisse"])) if i not in works), key=lambda i: int(j["hisse"][i][1].sum()), default=None)
        if works and big is not None:
            hand = np.clip(sum((j["hisse"][i][0] | j["hisse"][i][1]).astype(int) for i in works), 0, 1)
            ys, xs = np.where(hand > 0)
            slides = next((g for g in j["sarak"] if g.get("hissa") in works), None)
            foot = (float(np.median(xs[ys > ys.max() - 6])), float(ys.max()))
            if slides:                                   # right behind the mouth into which it goes
                my, mx = np.where(slides["chauda"] > 0)
                foot = (float(mx.mean()), float(my.mean()) + slides["munh"][1] - slides["munh"][0])
            way, barrel = naali(nali(b, foot, cv2.erode(j["hisse"][big][1].astype(np.uint8), _k(25))), slides)      # (a hose that runs on into the thing is no thing)
            out.update({"aaye": way, **({"naali": barrel} if barrel else {})} if way else {})
    return out


def hote_bada(poly: list) -> bool:
    return abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(poly, [*poly[1:], poly[0]]))) / 200 > 2.5


def likho(frames: list, out: Path, name: str, quality: int = 74, nishan: str = NISHAN) -> list:
    """The frames as files, ``<name>~b-01.webp`` and on."""
    import cv2
    out.mkdir(parents=True, exist_ok=True)
    files = []
    for k, f in enumerate(frames, 1):
        target = out / f"{name}{nishan}-{k:02d}.webp"
        target.write_bytes(cv2.imencode(".webp", f, [cv2.IMWRITE_WEBP_QUALITY, quality])[1].tobytes())
        files.append(str(target))
    return files


def _dekhe(w: dict) -> dict:
    """{a picture of the world: {a place: its outline}}: its states as the eyes saw them, and the pictures half-way as the change itself has left them (``aage_likho``)."""
    return {str(w.get("picture") or ""): w.get("areas") or {}, **{str(k): (v or {}).get("areas") or {} for part in ("haalat_at", "raah_at") for k, v in (w.get(part) or {}).items()}}


def aage_likho(maps: dict, a_name: str, b_name: str, raah: dict) -> bool:
    """What the eyes did not find in a picture half-way (``aankh.raah_dekho``): it stands where the change that led to it has left it, and that is written down for the next step of the way. True when something was."""
    for w in (maps.get("worlds") or {}).values():
        halves = {str(x) for v in (w.get("haalat_raah") or {}).values() for x in (v if isinstance(v, list) else [v])}
        for name, end in ((b_name, -1), (a_name, 0)):
            have = ((w.get("raah_at") or {}).get(name) or {}).get("areas") or {}
            if name in halves and (got := {k: {"poly": v[end], "share": 1.0} for k, v in raah.items() if v and v[end] and k not in have and not k.startswith("~")}):
                w.setdefault("raah_at", {})[name] = {"areas": {**have, **got}}
                return True
    return False


def jod(one: list, two: list, n: int = 48) -> list:
    """The outline of two places together (what was wet before, and what has become wet), in percent."""
    import cv2
    import numpy as np
    m = np.zeros((H, W), np.uint8)
    for q in (one, two):
        if len(q or []) >= 3:
            cv2.fillPoly(m, [np.round(_px(q)).astype(np.int32)], 1)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, _k(15))
    return [[round(float(x) / W * 100, 1), round(float(y) / H * 100, 1)] for x, y in kinara(m, n)] if m.any() else []


def naksha(maps: dict, a_name: str, b_name: str) -> list:
    """The places that the map knows in both of a world's states: [(outline in the first, outline in the second)], in percent."""
    for w in (maps.get("worlds") or {}).values():
        seen = _dekhe(w)
        if a_name in seen and b_name in seen and a_name != b_name:
            return [(seen[a_name][n]["poly"], seen[b_name][n]["poly"]) for n in seen[a_name] if (seen[b_name].get(n) or {}).get("poly") and seen[a_name][n].get("poly")]
    return []


def kram(maps: dict, a_name: str, b_name: str) -> tuple:
    """(the states of the same picture that come before the two, those that come after them), from the map's ways through the pictures half-way: what the two are seen against."""
    for w in (maps.get("worlds") or {}).values():
        for pair, v in (w.get("haalat_raah") or {}).items():
            one, _, two = str(pair).partition("|")
            way = [one, *map(str, v if isinstance(v, list) else [v]), two]
            if a_name in way and b_name in way:
                i, k = way.index(a_name), way.index(b_name)
                return (way[:i], way[k + 1:]) if i < k else (way[:k], way[i + 1:])
    return (), ()


def baar(maps: dict, *names) -> int:
    """In how many strokes the change between these pictures is done ("haalat_baar" of the map)."""
    return max([int(n) for w in (maps.get("worlds") or {}).values() for k, n in (w.get("haalat_baar") or {}).items() if k in names], default=1)


def jagahen(maps: dict, name: str, most: float = 30) -> dict:
    """{a place of the map: its outline} in that picture, of those small enough to be a thing (``most``: percent of the picture)."""
    for w in (maps.get("worlds") or {}).values():
        seen = _dekhe(w)
        if name in seen:
            return {str(n): a["poly"] for n, a in seen[name].items() if a.get("poly") and float(a.get("share") or 0) < most}
    return {}
