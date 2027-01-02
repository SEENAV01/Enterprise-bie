"""One thing, one picture (2 January 2027, 23:09; NIYAM TG-271).

Navin of a stick that bends under a ball: "jo wajan neeche kheench rha hai lakdi ko wo morph hota dikha rha hai jaise mitchel ke chrhro mrin hua tha". Between two drawings of the same stick the one was melted into the other, and the
bark, the cord and the ball, which the painter had drawn anew each time, swam. Here the later drawings say only *how far* it has bent and how the halves lie. What is seen is the first picture's own stick, its own cord and its own ball,
all the way: the stick is bent by the law of a beam that lies on two supports and is loaded in its middle (Euler and Bernoulli), its bark goes along with it, and what hangs from it goes down as it is, no point of it against another. When
it breaks, its own halves come down about the edges on which they lie, and only the torn ends are the last picture's. No thing is named.
"""
from __future__ import annotations

import hashlib
import json
import re
from functools import lru_cache
from pathlib import Path

from .beech import H, W, _k, _lo, _padho, _px

LAMBA = 4.5                # a body so many times longer than thick is a rod
MEL = .4                   # so much more of the bent rod than of what lies beside it has to be of its colours in the later picture
TEZ = .42                  # seconds that a half takes to come down
BHARA = 6                  # so much of a support's upper side is seen behind the rod that lies on it (points)
LAMBI_TOOT = 26            # so far on both sides of the break the rod is torn (points)


def _tang(image, sure, maybe):
    """What of ``maybe`` belongs to ``sure`` by its colours and edges."""
    import cv2
    import numpy as np
    part = np.where(maybe > 0, np.where(sure > 0, cv2.GC_FGD, cv2.GC_PR_BGD), cv2.GC_BGD).astype(np.uint8)
    if not (part == cv2.GC_FGD).any() or not (part == cv2.GC_BGD).any():
        return sure.astype(np.uint8)
    cv2.setRNGSeed(1)
    cv2.grabCut(image, part, None, np.zeros((1, 65)), np.zeros((1, 65)), 4, cv2.GC_INIT_WITH_MASK)
    return np.isin(part, (cv2.GC_FGD, cv2.GC_PR_FGD)).astype(np.uint8)


def dhancha(image, poly):
    """The rod of this outline (points), cut from its picture: 0 or 1 at every point."""
    import cv2
    import numpy as np
    near = cv2.fillPoly(np.zeros((H, W), np.uint8), [np.round(poly).astype(np.int32)], 1)
    part = np.where(cv2.dilate(near, _k(17)) > 0, np.where(near > 0, cv2.GC_PR_FGD, cv2.GC_PR_BGD), cv2.GC_BGD).astype(np.uint8)
    part[(cv2.erode(near, _k(7)) > 0)] = cv2.GC_FGD
    cv2.setRNGSeed(1)
    cv2.grabCut(image, part, None, np.zeros((1, 65)), np.zeros((1, 65)), 4, cv2.GC_INIT_WITH_MASK)
    m = np.isin(part, (cv2.GC_FGD, cv2.GC_PR_FGD)).astype(np.uint8)
    n, marks, st, _ = cv2.connectedComponentsWithStats(m)
    return (marks == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8) if n > 1 else m


def rekha(x, left: float, right: float, most: float):
    """How far down each place ``x`` of the rod has gone when its middle has gone ``most``: a beam on two supports, loaded in the middle; its free ends go up as the slope at the supports says."""
    import numpy as np
    span = right - left
    u = np.clip((x - left) / span, 0, 1)
    u = np.minimum(u, 1 - u)
    slope = 3 * most / span
    return most * (3 * u - 4 * u ** 3) - slope * np.maximum(0, left - x) - slope * np.maximum(0, x - right)


def tek(image, rod) -> tuple | None:
    """Where the rod lies on what holds it up: (the inner edge of the left support, of the right one); None when it does not lie on two."""
    import cv2
    import numpy as np
    lab = cv2.GaussianBlur(cv2.cvtColor(image.astype(np.float32) / 255, cv2.COLOR_BGR2LAB), (0, 0), 1.5)
    xs = np.where(rod.any(0))[0]
    top, foot = rod.argmax(0), H - 1 - rod[::-1].argmax(0)
    held = np.array([np.linalg.norm(lab[min(H - 1, foot[x] + 9), x] - lab[max(0, top[x] - 9), x]) > 18 for x in xs])
    mid = len(xs) // 2
    left, right = np.where(held[:mid])[0], np.where(held[mid:])[0]
    if len(left) < 6 or len(right) < 6:
        return None
    # the run of support that begins at either end: what hangs from the middle is none
    a = next((i for i in range(int(left[0]), mid) if not held[i:i + 5].any()), None)
    b = next((i for i in range(mid + int(right[-1]), mid, -1) if not held[max(0, i - 4):i + 1].any()), None)
    return None if a is None or b is None or xs[b] - xs[a] < .35 * W else (float(xs[a]), float(xs[b]))


def _seedha(rod, rest: tuple, image):
    """The rod without what of its supports was taken along with it: its lower edge goes on over them as it runs between them."""
    import cv2
    import numpy as np
    foot = np.where(rod.any(0), H - 1 - rod[::-1].argmax(0), 0).astype(float)
    xs = np.where(rod.any(0))[0]
    free = xs[(xs > rest[0] + 12) & (xs < rest[1] - 12)]
    if len(free) < 40:
        return rod
    line = np.polyfit(free, foot[free], 1)
    for _ in range(3):
        off = foot[free] - np.polyval(line, free)
        keep = np.abs(off - np.median(off)) < max(2.0, 1.5 * np.median(np.abs(off - np.median(off))))
        line = np.polyfit(free[keep], foot[free][keep], 1)
    low = np.polyval(line, np.arange(W)) + .5
    over = (np.arange(W) < rest[0] + 12) | (np.arange(W) > rest[1] - 12)
    out = np.where(over[None] & (np.arange(H)[:, None] > low[None]), 0, rod).astype(np.uint8)
    # and by its colours: what is rather the support's than the rod's is none of it
    from .tukde import _door, _rangat
    lab, iy = _lab(image), np.arange(H)[:, None]
    held = (rod.any(0) & over)[None] & (iy > foot[None] + 8) & (iy < foot[None] + 60)
    wood = cv2.erode(rod, _k(5)) & ~over[None]
    a, b = _rangat(lab, wood.astype(np.uint8), 8), _rangat(lab, held.astype(np.uint8), 8)
    if a is not None and b is not None:
        half = np.polyval(line, np.arange(W)) - .55 * np.median(rod.sum(0)[free])
        theirs = (_door(lab, b) < _door(lab, a)) & over[None] & (iy > half[None])
        theirs = cv2.morphologyEx(theirs.astype(np.uint8), cv2.MORPH_OPEN, _k(3)) & out
        low = np.zeros_like(out)                             # only what comes up from below, from the support: a light patch of its own bark stays
        low[1:] = ((out[:-1] > 0) & (out[1:] == 0)).astype(np.uint8)
        _, marks = cv2.connectedComponents(theirs)
        under = np.unique(marks[(cv2.dilate(low, _k(5)) > 0) & (marks > 0)])
        out[np.isin(marks, under)] = 0
        out = cv2.morphologyEx(out, cv2.MORPH_OPEN, _k(5))
        edge, _ = cv2.findContours(out, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        cv2.drawContours(out, edge, -1, 1, -1)
        n, marks, st, _ = cv2.connectedComponentsWithStats(out)
        out = (marks == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8) if n > 1 else out
    return out


def dekho(images: list, poly, latka: list = (), nahi: list = ()) -> dict | None:
    """What of the first picture is the rod, what hangs from it, and how far the later ones show it bent: {"danda", "latka", "tek", "kitna": [0, points, ...], "ek"}. ``images``: the states in their order; ``latka``: outlines (points) of things in the first that may hang from it, ``nahi``: of what does not (a stream). None when it is no rod on two supports, or no later picture shows it bent as a beam bends."""
    import cv2
    import numpy as np
    from .tukde import _bina, _door, _rangat
    first = images[0]
    size = np.ptp(np.asarray(poly, float), axis=0)
    if size[0] < LAMBA * size[1] or size[0] < .4 * W:
        return None
    rod = dhancha(first, np.asarray(poly, float))
    rest = tek(first, rod)
    if rest is None:
        return None
    rod = _seedha(rod, rest, first)
    yy, xx = np.where(rod > 0)
    smooth = [cv2.GaussianBlur(i, (0, 0), 2).astype(np.float32) for i in images]
    far, own = [0.0], _rangat(_bina(first), cv2.erode(rod, _k(5)), 7)
    ring = cv2.dilate(rod, _k(25)) & (1 - cv2.dilate(rod, _k(9)))
    ry, rx = np.where(ring > 0)
    for later in images[1:]:
        like, got = (_door(_bina(later), own) < 11).astype(np.float32), []
        for most in np.arange(0, .34 * H, 1.5):
            share = []
            for py, px in ((yy, xx), (ry, rx)):
                y = np.round(py + rekha(px.astype(float), *rest, most)).astype(int)
                share.append(like[np.clip(y, 0, H - 1), px].mean())
            got.append(share[0] - share[1])
        k = int(np.argmax(got))
        if got[k] < MEL:
            break
        far.append(max(1.5 * k, far[-1]))
    if len(far) < 2 or far[-1] < 6:
        return None
    # what hangs from it: what is seen below it in the first and is gone from there in the last, round its middle
    gone = (np.abs(smooth[0] - smooth[-1]).max(2) > 15).astype(np.uint8)
    hot = (np.abs(first.astype(int) - images[-1].astype(int)).max(2) > 26).astype(np.uint8) | (gone & (1 - cv2.dilate(rod, _k(13))))
    hot[cv2.dilate(rod, _k(5)) > 0] = 0
    hot[:int(yy.min())] = 0
    n, marks, st, mid = cv2.connectedComponentsWithStats(cv2.morphologyEx(hot, cv2.MORPH_CLOSE, _k(5)))
    c = (rest[0] + rest[1]) / 2
    hang, named = np.zeros_like(rod), np.zeros_like(rod)
    under = H - 1 - rod[::-1].argmax(0)
    for k in range(1, n):
        x0, y0, w, h, area = st[k]
        if area > 60 and abs(mid[k][0] - c) < .16 * W and x0 > rest[0] and x0 + w < rest[1] and y0 < under[int(np.clip(mid[k][0], 0, W - 1))] + .3 * H and h > 8:
            hang |= (marks == k).astype(np.uint8)
    for q in latka:                                          # what the eyes name there: it hangs between the supports, under the rod, near its middle
        m, q = np.zeros((H, W), np.uint8), np.asarray(q, float)
        cv2.fillPoly(m, [np.round(q).astype(np.int32)], 1)
        if rest[0] < q[:, 0].min() and q[:, 0].max() < rest[1] and abs(q[:, 0].mean() - c) < .16 * W and q[:, 1].max() > under[int(c)] + 10:
            named |= m
    if hang.any():
        heart = cv2.erode(hang, _k(7)) | (np.abs(first.astype(int) - images[-1].astype(int)).max(2) > 60).astype(np.uint8) & hang
        hang = _tang(first, heart, cv2.dilate(hang, _k(5))) & cv2.dilate(hang, _k(3)) & (1 - rod)
    if named.any():                                          # and what joins it to the rod (a handle, a cord): what has an edge there
        nx, ny = np.where(named.any(0))[0], np.where(named.any(1))[0]
        line = (np.abs(first.astype(int) - cv2.medianBlur(first, 21).astype(int)).max(2) > 24).astype(np.uint8)
        line[:, :max(0, nx.min() - 10)] = 0
        line[:, nx.max() + 11:] = 0
        line[ny.min() + int(.3 * len(ny)):] = 0
        line[cv2.dilate(rod, _k(3)) > 0] = 0
        line[:int(yy.min())] = 0
        for q in nahi:
            m = np.zeros((H, W), np.uint8)
            cv2.fillPoly(m, [np.round(np.asarray(q, float)).astype(np.int32)], 1)
            wire = np.array([32, 32, 32]) < cv2.medianBlur(first, 21).astype(int) - first.astype(int)      # (a dark wire before a bright stream is the wire)
            line[(cv2.dilate(m, _k(9)) > 0) & ~wire.all(2)] = 0
        line = cv2.morphologyEx(line, cv2.MORPH_CLOSE, _k(3))
        n, marks, st, _ = cv2.connectedComponentsWithStats(line)
        near = cv2.dilate(named | rod, _k(9))
        for k in range(1, n):
            if st[k, 4] > 12 and (near[marks == k] > 0).any():
                hang |= (marks == k).astype(np.uint8)
    hang = (hang | named) & (1 - rod)
    return {"danda": rod, "latka": hang, "naam": named & (1 - rod), "tek": rest, "kitna": far, "ek": first}


def _mod(w: float, pivot, to):
    """The turn by ``w`` about ``pivot``, which comes to lie at ``to``."""
    import numpy as np
    c, s = np.cos(w), np.sin(w)
    return np.float32([[c, -s, to[0] - c * pivot[0] + s * pivot[1]], [s, c, to[1] - s * pivot[0] - c * pivot[1]]])


def _beech_rekha(rod):
    """The height of the middle of the rod at every place along it."""
    import numpy as np
    return (rod * np.arange(H)[:, None]).sum(0) / np.maximum(1, rod.sum(0))


def _khud_rang(image, m, andar: int = 5):
    """The picture with the thing's own colours carried a little over its edge, so that none of its old ground goes along with it."""
    import cv2
    import numpy as np
    deep = cv2.erode(m, _k(andar)) if andar > 1 else m
    if not deep.any():
        deep = m
    _, near = cv2.distanceTransformWithLabels(1 - deep, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
    at = np.zeros((near.max() + 1, 2), int)
    ys, xs = np.where(deep > 0)
    at[near[ys, xs]] = np.column_stack([ys, xs])
    back = at[near]
    return np.where(deep[..., None] > 0, image, image[back[..., 0], back[..., 1]]).astype(np.float32)


def adhe(got: dict, last) -> list | None:
    """How the two halves lie in the picture that shows it broken: [{"m": its part of the first's rod, "pivot": the edge on which it lies, "w": how far turned about it, "s": how far slid down over it, "sign", "wahan": where it is in that picture}]; None where that picture shows no such thing."""
    import cv2
    import numpy as np

    from .tukde import _bina, _door, _rangat
    rod, (left, right) = got["danda"], got["tek"]
    mid, line = round((left + right) / 2), _beech_rekha(rod)
    foot = H - 1 - rod[::-1].argmax(0)
    like = (_door(_bina(last), _rangat(_bina(got["ek"]), cv2.erode(rod, _k(7)), 7)) < 12).astype(np.uint8)
    out = []
    for pivot_x, sign in ((left, 1), (right, -1)):
        mine = rod.copy()
        if sign > 0:
            mine[:, mid:] = 0
        else:
            mine[:, :mid] = 0
        pivot = np.array([pivot_x, float(foot[int(pivot_x)])])
        ys, xs = np.where(cv2.erode(mine, _k(5)) > 0)
        inner = (xs - pivot_x) * sign > 20
        px, py = xs[inner][::7], ys[inner][::7]

        def best_of(degs, dxs, dys, start):
            best = start
            for deg in degs:
                for dx in dxs:
                    for dy in dys:
                        m = _mod(np.radians(deg) * sign, pivot, pivot + [dx, dy])
                        x, y = (m[0, 0] * px + m[0, 1] * py + m[0, 2]).round().astype(int), (m[1, 0] * px + m[1, 1] * py + m[1, 2]).round().astype(int)
                        ok = (x >= 0) & (x < W) & (y >= 0) & (y < H)
                        hit = like[y[ok], x[ok]].sum() / len(px) - .0006 * (abs(dx) + abs(dy))
                        if hit > best[0]:
                            best = (hit, deg, dx, dy)
            return best
        best = best_of(np.arange(8, 80, 3), range(-60, 61, 12), range(-36, 37, 12), (0, 0, 0, 0))
        best = best_of(np.arange(best[1] - 3, best[1] + 3.1, 1), range(best[2] - 9, best[2] + 10, 3), range(best[3] - 9, best[3] + 10, 3), best)
        if best[0] < .6:
            return None
        turn = _mod(np.radians(best[1]) * sign, pivot, pivot + np.array(best[2:], float))
        lies = cv2.warpAffine(mine, turn, (W, H), flags=cv2.INTER_NEAREST)
        wahan = _tang(last, cv2.erode(lies, _k(9)) & like, cv2.dilate(lies, _k(45)))
        n, marks, st, _ = cv2.connectedComponentsWithStats(wahan)
        wahan = (marks == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8) if n > 1 else lies
        # its torn end in that picture, and from it how the straight half lies on its edge: turned about it, and slid down over it
        ys, xs = np.where(wahan > 0)
        along = np.array([np.cos(np.radians(best[1])) * sign, np.sin(np.radians(best[1]))])
        reach = (np.column_stack([xs, ys]) - pivot) @ along
        points = np.column_stack([xs, ys]) - pivot
        end, long, high = points[reach >= np.quantile(reach, .97)].mean(0), abs(mid - pivot_x), pivot[1] - line[mid]
        on = points[(reach >= np.quantile(reach, .8)) & (reach <= np.quantile(reach, .95))].mean(0)       # in its middle, not far from that end
        far = np.sqrt(max(1.0, on @ on - high ** 2))
        slid = float(np.clip(np.quantile(reach, .99) - long, 0, 60))
        w = float(np.arcsin(np.clip(on[1] / np.hypot(far, high), -1, 1)) + np.arctan2(high, far))
        out.append({"m": mine, "pivot": pivot, "w": w * sign, "s": slid, "sign": sign, "wahan": wahan, "paas": like & cv2.dilate(lies, _k(45)), "sira": end + pivot, "long": long, "high": high})
    return out


def _rakhna(h: dict, w: float, s: float):
    """The move of a half that is turned by ``w`` about its edge and slid ``s`` down over it."""
    import numpy as np
    return _mod(w, h["pivot"], h["pivot"] + s * h["sign"] * np.array([np.cos(w), np.sin(w)]))


def _bagal(image, lost):
    """What is lost taken from beside it, from the same height, where the picture goes on best; so that a wall stays a wall and not a smear."""
    import cv2
    import numpy as np
    n, marks, st, _ = cv2.connectedComponentsWithStats(lost)
    out = image.copy()
    for k in range(1, n):
        m = (marks == k).astype(np.uint8)
        x0, y0, w, h, area = st[k]
        ring = (cv2.dilate(m, _k(13)) > 0) & (lost == 0)
        best = (26.0, None)
        if area > 300:
            for d in [s * d for d in range(24, 420, 8) for s in (1, -1)]:
                if x0 - 8 + d < 0 or x0 + w + 8 + d > W:
                    continue
                move = np.float32([[1, 0, -d], [0, 1, 0]])
                if (cv2.warpAffine(lost, move, (W, H), flags=cv2.INTER_NEAREST)[m > 0] > 0).any():
                    continue
                cost = np.abs(cv2.warpAffine(image, move, (W, H)).astype(int) - image.astype(int)).mean(2)[ring].mean() + abs(d) * .004
                if cost < best[0]:
                    best = (cost, d)
        if best[1] is None:
            out = np.where(m[..., None] > 0, cv2.inpaint(out, m, 4, cv2.INPAINT_TELEA), out)
            continue
        beside = cv2.warpAffine(image, np.float32([[1, 0, -best[1]], [0, 1, 0]]), (W, H))
        out = np.clip(out * (1 - (a := _naram(m, 5, 1.5)[..., None])) + beside * a, 0, 255).astype(np.uint8)
    return out


def peeche(got: dict, images: list, halves: list | None, aur: dict | None = None):
    """What stands behind the rod and what hangs from it: of every point what a later picture shows there, where by the law (and by how its halves lie) neither of them stands in it. ``aur``: {the number of a picture: what else of it stands there}."""
    import cv2
    import numpy as np
    first, rod, hang, rest = got["ek"], got["danda"], got["latka"], got["tek"]
    both = cv2.dilate(rod | hang, _k(7))
    lean = rod.copy()
    lean[:, int(rest[0]) + 10:int(rest[1]) - 10] = 0
    for k in range(1, 6):                                    # its shadow on what it lies on goes with it
        both[k:] |= lean[:-k]
    xx, yy = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))
    sure, seen = [], []
    for k, later in enumerate(images[1:], 1):
        if k < len(got["kitna"]):
            most = got["kitna"][k]
            go = rekha(np.arange(W, dtype=np.float32), *rest, most).astype(np.float32)
            bent = cv2.remap(rod, xx, yy - go[None], cv2.INTER_NEAREST)
            there = _tang(later, cv2.erode(bent, _k(13)), cv2.dilate(bent, _k(33))) | cv2.dilate(bent, _k(5)) | cv2.dilate(cv2.warpAffine(hang, np.float32([[1, 0, 0], [0, 1, most]]), (W, H), flags=cv2.INTER_NEAREST), _k(9))
        elif halves:
            there = halves[0]["wahan"] | halves[1]["wahan"] | halves[0]["paas"] | halves[1]["paas"]
        else:
            continue
        if aur and k in aur:
            there = there | aur[k]
        sure.append(1 - cv2.dilate(there, _k(11)))
        seen.append(later)
    behind, known = first.copy(), (both == 0).astype(np.uint8)
    for free, later in list(zip(sure, seen))[::-1]:          # the last first: in it least of them stands there
        take = ((known == 0) & (free > 0)).astype(np.uint8)
        if not take.any():
            continue
        behind[take > 0] = later[take > 0]
        known |= take
    # over the supports, where the painter's pictures lie least on each other: the support up to where the rod lay on it, the wall above; each as it is seen beside
    foot, top = np.where(rod.any(0), H - 1 - rod[::-1].argmax(0), -1), np.where(rod.any(0), rod.argmax(0), -1)
    ends = np.where(foot > 0)[0]
    for a, b, c in ((max(0, ends[0] - 6), ends[0], ends[0] + 8), (ends[-1] + 1, min(W, ends[-1] + 7), ends[-1] - 8)):      # a little beyond its ends too, where it is mixed with what lies behind it
        foot[a:b], top[a:b] = foot[c], top[c]
    foot[ends[0]:ends[0] + 8], top[ends[0]:ends[0] + 8] = foot[ends[0] + 8], top[ends[0] + 8]
    foot[ends[-1] - 8:ends[-1] + 1], top[ends[-1] - 8:ends[-1] + 1] = foot[ends[-1] - 8], top[ends[-1] - 8]
    iy, ix = np.mgrid[0:H, 0:W]
    lost = (both > 0) & (foot[None] > 0) & ((ix < rest[0] + 3) | (ix > rest[1] - 3))
    line = foot.astype(float)
    for here in ((foot > 0) & (np.arange(W) < rest[0] + 8), (foot > 0) & (np.arange(W) > rest[1] - 8)):
        at = np.where(here)[0]
        if len(at) > 12:                                     # the height at which it lay there: even, whatever its bark
            line[at] = np.polyval(np.polyfit(at[6:-6], foot[at][6:-6], 1), at)
    edge = line[None] - BHARA
    even = cv2.GaussianBlur(first, (0, 0), sigmaX=3, sigmaY=1.5).astype(float)
    low = np.clip(np.round(line).astype(int) + 8, 0, H - 1)       # its upper side, as it is seen just before the rod, with the grain that it has further down
    grain = np.clip(iy + 24, 0, H - 1)
    from_low = even[low, np.arange(W)][None] + (first[grain, ix].astype(float) - even[grain, ix]) * .7
    from_up = np.clip(2 * (top[None] - 5) - iy, 0, H - 1)
    share = np.clip((iy - edge) / 2.0 + .5, 0, 1)[..., None]
    fill = np.clip(from_low, 0, 255) * share + first[from_up, ix].astype(float) * (1 - share)
    behind[lost] = fill[lost].astype(np.uint8)
    known |= lost.astype(np.uint8)
    left = 1 - known
    return _bagal(behind, left) if left.any() else behind


def _naram(m, out: int = 3, soft: float = .9):
    import cv2
    import numpy as np
    return cv2.GaussianBlur((cv2.dilate(m, _k(out)) if out > 1 else m).astype(np.float32), (0, 0), soft)


def _rakho(out, image, alpha, move):
    """Lay that part of the picture down, moved."""
    import cv2
    a = cv2.warpAffine(alpha, move, (W, H))[..., None]
    return out * (1 - a) + cv2.warpAffine(image, move, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE) * a


def roop(got: dict, images: list, polys: list) -> None:
    """What hangs, as each bent state shows it, laid on the first's own ("roop": pictures), and how high what is in it stands ("bhar": rows; None where nothing in it rises). ``polys``: its outline in every state (points), or None: a pail that is empty, half full and full is one pail."""
    import cv2
    import numpy as np
    got["roop"], got["bhar"] = [got["ek"].astype(np.float32)], None
    if not polys or any(p is None for p in polys[: len(got["kitna"])]) or not got["naam"].any():
        return
    box = lambda p: (np.min(p, 0), np.max(p, 0))
    (a0, a1), inner = box(np.asarray(polys[0], float)), cv2.erode(got["naam"], _k(9)) > 0
    looks = [got["roop"][0]]
    for k in range(1, len(got["kitna"])):
        b0, b1 = box(np.asarray(polys[k], float))
        s = (b1[0] - b0[0]) / max(1.0, a1[0] - a0[0])
        if not .85 < s < 1.18:
            return
        mid, at = (a0[0] + a1[0]) / 2, (b0[0] + b1[0]) / 2
        looks.append(cv2.warpAffine(images[k], np.float32([[1 / s, 0, mid - at / s], [0, 1 / s, a1[1] - b1[1] / s]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32))
    rows = np.where(inner.any(1))[0]
    wide = np.maximum(1, inner.sum(1))
    high, soft = [float(rows.max())], [cv2.GaussianBlur(x, (0, 0), 2.5) for x in looks]
    for k in range(1, len(looks)):                           # how high the new look reaches from below
        new = (np.abs(soft[k] - soft[0]).max(2) * inner).sum(1) / wide
        new = np.convolve(new, np.ones(7) / 7, mode="same")[rows.min():rows.max() + 1]
        n = len(new)
        if new.mean() < 4:
            return
        if new[2:2 + max(6, n // 12)].mean() > .6 * new.mean():      # up to its brim
            high.append(float(rows.min() + 8))
            continue
        cut = max(range(6, n - 6), key=lambda y: (new[y:].mean() - new[:y].mean()) * (y * (n - y)) ** .5)
        if new[cut:].mean() < 1.8 * new[:cut].mean():
            return
        high.append(float(rows.min() + cut + 10))
    rises = [a - b for a, b in zip(high, high[1:])]
    if min(rises) > .12 * len(rows):
        only = cv2.GaussianBlur(cv2.dilate(got["naam"], _k(7)).astype(np.float32), (0, 0), 1.2)[..., None]      # its handle and its cord stay the first's
        got["roop"], got["bhar"] = [looks[0]] + [looks[0] * (1 - only) + x * only for x in looks[1:]], high


def _latka_ab(got: dict, k: int, s: float):
    """What hangs, ``s`` of the way from the ``k``-th state to the next: what is in it stands higher and higher."""
    import cv2
    import numpy as np
    if not got.get("bhar"):
        return got["roop"][0] if got.get("roop") else got["ek"].astype(np.float32)
    if s <= 0:
        return got["roop"][k]
    one, two, y = got["roop"][k], got["roop"][k + 1], got["bhar"][k] + (got["bhar"][k + 1] - got["bhar"][k]) * s
    iy, ix = np.mgrid[0:H, 0:W].astype(np.float32)
    inner = cv2.GaussianBlur(cv2.erode(got["naam"], _k(5)).astype(np.float32), (0, 0), 1.2)
    spread = lambda row: max(8.0, float(got["naam"][int(np.clip(row, 0, H - 1))].sum()) / 2)
    mid = float(np.where(got["naam"] > 0)[1].mean())
    below = (np.clip((iy - y - 4 - 1.2 * np.sin(ix * .06 + 9 * s)) / 3 + .5, 0, 1) * inner)[..., None]
    fresh = np.clip((got["bhar"][k] - iy) / 6 + .5, 0, 1)    # what was there already keeps its look, and takes on the next state's little by little: nothing in it jumps
    below *= np.maximum(fresh, min(1.0, 1.6 * s))[..., None]
    out = one * (1 - below) + two * below
    wide = spread(y) / spread(got["bhar"][k + 1])            # its upper side is the next state's own, as wide as the vessel is there
    top = cv2.remap(two, (ix - mid) / wide + mid, iy - y + got["bhar"][k + 1] + .8 * np.sin(25 * s + ix * .09), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    a = (np.clip((13 - np.abs(iy - y - 2)) / 5, 0, 1) * np.clip((spread(y) + 2 - np.abs(ix - mid)) / 3, 0, 1) * min(1.0, 4 * s))[..., None]
    out = out * (1 - a) + top * a
    full = float(np.clip((s - .9) / .1, 0, 1)) * cv2.GaussianBlur(cv2.dilate(got["naam"], _k(5)).astype(np.float32), (0, 0), 1.2)[..., None]
    return out * (1 - full) + two * full


DHAAR = re.compile(r"(?i)\b(?:dhaara?\w*|stream|jet|paani\s+girta|girta\s+paani)\b")


def dhaar(got: dict, images: list, polys: list) -> None:
    """The stream that runs into what hangs there ("dhaar"): its look from the state that shows it longest over the rod, straightened, and its slant; it runs, and ends where the vessel's upper side is. ``polys``: its outline in every state."""
    import cv2
    import numpy as np
    k = len(got["kitna"]) - 1
    if not polys or polys[0] is None or polys[k] is None:
        return
    q = np.asarray(polys[k], float)
    line = _beech_rekha(got["danda"])
    x = float(q[:, 0].mean())
    y0, y1 = int(max(2, q[:, 1].min() + 10)), int(line[int(x)] + got["kitna"][-1] * .9 - got["danda"][:, int(x)].sum() / 2 - 6)
    if y1 - y0 < 50 or not got["naam"].any():
        return
    far = np.abs(images[k].astype(np.float32) - got["peeche"].astype(np.float32)).max(2)
    half = int(np.clip(np.ptp(q[:, 0]) / 2, 8, 30)) + 4
    at = [(y, (far[y, max(0, int(x) - half):int(x) + half] * np.arange(max(0, int(x) - half), int(x) + half)).sum() / max(1e-3, far[y, max(0, int(x) - half):int(x) + half].sum())) for y in range(y0, y1)]
    slant = np.polyfit([a for a, _ in at], [b for _, b in at], 1)
    gx, gy = np.meshgrid(np.arange(-half, half + 1, dtype=np.float32), np.arange(y0, y1, dtype=np.float32))
    piece = cv2.remap(images[k].astype(np.float32) - got["peeche"].astype(np.float32), (gx + np.polyval(slant, gy)).astype(np.float32), gy, cv2.INTER_LINEAR)
    piece *= np.clip((half + 1 - np.abs(gx)) / 5, 0, 1)[..., None]
    piece = np.where(np.abs(piece).max(2, keepdims=True) > 7, piece, piece * .3)
    place = np.zeros((H, W), np.uint8)
    for p in polys:
        if p is not None:
            cv2.fillPoly(place, [np.round(p).astype(np.int32)], 1)
    got["dhaar"] = {"jagah": cv2.dilate(place, _k(13)), "roop": piece.astype(np.float32), "y0": y0, "slant": slant, "half": half, "muh": float(got["naam"].argmax(0)[np.where(got["naam"].any(0))[0]].mean()), "upar": float(q[:, 1].min())}


def _bahao(got: dict, out, t: float, tak: float, se: float | None = None):
    """The stream on the picture, ``t`` seconds on, from the height ``se`` down to ``tak``."""
    import cv2
    import numpy as np
    d = got.get("dhaar")
    if not d or tak <= (se or d["upar"]):
        return out
    n, half, rows = len(d["roop"]), d["half"], np.arange(H)
    run = np.zeros((H, 2 * half + 1, 3), np.float32)
    for part in (0, .5):                                     # its texture runs down, in two turns that take over from each other
        u = (t / .5 + part) % 1.0
        r = np.abs(((rows - d["y0"] - (u - .5) * 82) % (2 * n)) - n)
        run += d["roop"][np.clip(n - 1 - r, 0, n - 1).astype(int)] * (1 - abs(2 * u - 1))
    run *= (np.clip((tak - rows) / 3 + .5, 0, 1) * np.clip((rows - (se or d["upar"])) / 3 + .5, 0, 1))[:, None, None] * 1.6
    gx, gy = np.meshgrid(np.arange(W, dtype=np.float32), rows.astype(np.float32))
    return out + cv2.remap(run.astype(np.float32), (gx - np.polyval(d["slant"], gy) + half).astype(np.float32), gy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)


def chitra(got: dict):
    """A function: the picture ``s`` of the way from the ``k``-th bent state to the next."""
    import cv2
    import numpy as np
    behind = got["peeche"].astype(np.float32)
    rod, hang = _naram(cv2.erode(got["danda"], _k(3)), 1), _naram(got["latka"], 1)
    wood = _khud_rang(got["ek"], got["danda"])
    xx, yy = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))
    clean = lambda x: _khud_rang(x, got["latka"], 1) if got["latka"].any() else x
    first = got["ek"].astype(np.float32)
    stays = (1 - cv2.dilate(got["danda"], _k(5))) * (1 - cv2.dilate(got["latka"], _k(7)))      # where neither of them stood: what lay there (their shadow) goes as they leave, not at one stroke
    stays = cv2.GaussianBlur(stays.astype(np.float32), (0, 0), 1)[..., None]

    def at(k: int, s: float = 0.0, more: float = 0.0):
        far = got["kitna"]
        most = far[k] + ((far[k + 1] - far[k]) * s if s and k + 1 < len(far) else 0.0) + more
        left = stays * (1 - min(1.0, most / 14)) if k == 0 or most < 14 else 0.0
        ground = behind * (1 - left) + first * left
        if got.get("dhaar"):                                 # (the stream runs on its own)
            ground = np.where(got["dhaar"]["jagah"][..., None] > 0, behind, ground)
        out = ground if not got.get("dhaar") else _bahao(got, ground, (k + s) * JHUKE / 24, got["dhaar"]["muh"] + 6 + most)
        out = _rakho(out, clean(_latka_ab(got, k, s)), hang, np.float32([[1, 0, 0], [0, 1, most]]))
        go = rekha(np.arange(W, dtype=np.float32), *got["tek"], most).astype(np.float32)
        grid = np.dstack([xx, yy - go[None]])
        a = _lo(rod, grid, 0)[..., None]
        return np.clip(out * (1 - a) + cv2.remap(wood, grid[..., 0], grid[..., 1], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE) * a, 0, 255).astype(np.uint8)
    return at


def _lab(image):
    import cv2
    import numpy as np
    return cv2.cvtColor(image.astype(np.float32) / 255, cv2.COLOR_BGR2LAB)


def toote(got: dict, halves: list, last) -> list:
    """The halves with their torn ends, which are cut from the last picture and laid back on the first's own halves."""
    import cv2
    import numpy as np
    rod = got["danda"]
    mid, line, wood = round(sum(got["tek"]) / 2), _beech_rekha(rod), _khud_rang(got["ek"], rod)
    # what hung there went round it: where it crossed the rod the halves show their own bark, taken from beside along the rod
    over = np.where((cv2.dilate(got["latka"], _k(7)) & rod).any(0))[0]
    if len(over) and over.max() - over.min() < .3 * (got["tek"][1] - got["tek"][0]):
        a, b = max(int(got["tek"][0]) + 8, over.min() - 6), min(int(got["tek"][1]) - 8, over.max() + 7)
        for lo, hi, way in ((a, mid, -1), (mid, b, 1)):
            put = np.arange(lo, hi)
            if not len(put):
                continue
            frm = np.clip(2 * (lo if way < 0 else hi) - put - (1 if way > 0 else 0), 0, W - 1)
            for x, s in zip(put, frm):
                if rod[:, s].any():
                    wood[:, x] = np.roll(wood[:, s], int(round(line[x] - line[s])), axis=0)
    for h in halves:
        back = cv2.invertAffineTransform(_rakhna(h, h["w"], h["s"]))
        laid = cv2.warpAffine(last, back, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        ground = cv2.warpAffine(got["peeche"], back, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        d = np.abs(cv2.GaussianBlur(_lab(laid), (0, 0), 1) - cv2.GaussianBlur(_lab(ground), (0, 0), 1))
        other = np.hypot(d[..., 1], d[..., 2]) > 6                       # by its hue: a shadow on the ground has the ground's
        y, thick = int(line[mid]), int(rod[:, mid].sum() / 2 + 9)
        zone = np.zeros((H, W), bool)
        a, b = (mid - LAMBI_TOOT, mid + 2 * LAMBI_TOOT) if h["sign"] > 0 else (mid - 2 * LAMBI_TOOT, mid + LAMBI_TOOT)
        zone[y - thick:y + thick, a:b] = True
        n, marks, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx((other & zone).astype(np.uint8), cv2.MORPH_OPEN, _k(3)))
        torn = (marks == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8) if n > 1 else np.zeros_like(rod)
        torn = cv2.morphologyEx(torn, cv2.MORPH_CLOSE, _k(7))
        near = slice(mid - LAMBI_TOOT, mid - 6) if h["sign"] > 0 else slice(mid + 6, mid + LAMBI_TOOT)      # laid on the half so that the one goes on in the other
        if torn[:, near].any():
            off = float(np.average(np.arange(H), weights=rod[:, near].sum(1) + 1e-9) - np.average(np.arange(H), weights=torn[:, near].sum(1) + 1e-9))
            if abs(off) < 16:
                move = np.float32([[1, 0, 0], [0, 1, off]])
                torn, laid = cv2.warpAffine(torn, move, (W, H), flags=cv2.INTER_NEAREST), cv2.warpAffine(laid, move, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        body = h["m"].copy()
        if h["sign"] > 0:
            body[:, mid - LAMBI_TOOT + 6:] = 0
        else:
            body[:, :mid + LAMBI_TOOT - 6] = 0
        blend = np.clip((np.arange(W) - (mid - LAMBI_TOOT)) / 12, 0, 1) if h["sign"] > 0 else np.clip(((mid + LAMBI_TOOT) - np.arange(W)) / 12, 0, 1)
        mix = (_naram(torn, 1, .7) * blend[None].astype(np.float32))[..., None]
        h["roop"] = wood * (1 - mix) + (_khud_rang(laid, torn) if torn.any() else laid) * mix
        h["naram"] = np.maximum(_naram(cv2.erode(body, _k(3)), 1), _naram(torn, 1, .8))
    return halves


def _palat(got: dict, wahan) -> dict | None:
    """How a vessel that stood upright comes to lie where the last picture shows it: {"w": turned so far, "kona": about this lower corner, "neeche": dropped so far before that, "foot", "x", "wide"}; None where it is not near."""
    import cv2
    import numpy as np
    body = got["naam"] if got["naam"].any() else got["latka"]
    ys, xs = np.where(body > 0)
    there = np.zeros((H, W), np.uint8)
    q = np.asarray(wahan, float)
    cv2.fillPoly(there, [np.round(q).astype(np.int32)], 1)
    most, foot = got["kitna"][-1], float(ys.max())
    down = max(0.0, float(q[:, 1].max()) - foot - most)
    low = xs[ys > foot - .08 * (foot - ys.min())]
    best = (0.0, None)
    for sign, x in ((1, float(low.max())), (-1, float(low.min()))):
        for deg in range(0, 100, 6):
            move = _mod(np.radians(deg) * sign, np.array([x, foot]), np.array([x, foot + most + down]))
            lies = cv2.warpAffine(body, move, (W, H), flags=cv2.INTER_NEAREST)
            m = cv2.moments(lies, True)                       # (it may have slid a little: laid on by its middle)
            n = cv2.moments(there, True)
            lies = cv2.warpAffine(lies, np.float32([[1, 0, n["m10"] / max(1, n["m00"]) - m["m10"] / max(1, m["m00"])], [0, 1, 0]]), (W, H), flags=cv2.INTER_NEAREST)
            same = float((lies & there).sum()) / max(1, int((lies | there).sum()))
            if same > best[0]:
                best = (same, {"w": float(np.radians(deg)) * sign, "kona": np.array([x, foot]), "neeche": max(6.0, down)})
    if best[1] is None or best[0] < .35:
        return None
    return {**best[1], "foot": float(q[:, 1].max()), "x": float(q[:, 0].mean()), "wide": float(np.ptp(xs))}


def tootna(got: dict, halves: list, last, wahan=None):
    """A function: the picture ``t`` seconds after it has broken. The halves are straight again at once and come down about the edges on which they lie; what hung there falls, its cord sinks together over it. ``wahan``: the outline (points) in the last picture of what hung there: a vessel tips over on landing and lies as it is drawn there, and what was in it flies up (``chhapaka``)."""
    import cv2
    import numpy as np
    most = got["kitna"][-1]
    behind, first, final = got["peeche"].astype(np.float32), got["ek"].astype(np.float32), last.astype(np.float32)
    hang = got["latka"]
    from .tukde import _door, _rangat
    heavy = cv2.morphologyEx(hang, cv2.MORPH_OPEN, _k(15))
    gone, alike = None, 1.0
    if heavy.any():
        ys, xs = np.where(heavy > 0)
        x0, x1, y0, y1 = max(0, xs.min() - 5), min(W, xs.max() + 6), max(0, ys.min() - 5), min(H, ys.max() + 6)
        X0, X1 = max(0, x0 - 70), min(W, x1 + 70)
        res = cv2.matchTemplate(final[y0:, X0:X1], first[y0:y1, x0:x1], cv2.TM_CCOEFF_NORMED, mask=np.repeat(heavy[y0:y1, x0:x1, None], 3, 2).astype(np.float32))
        ry, rx = np.unravel_index(int(np.where(np.isfinite(res), res, -1).argmax()), res.shape)
        gone = np.array([X0 + rx - x0, ry], float)
        alike = float(res[ry, rx])
    tips = _palat(got, wahan) if heavy.any() and wahan is not None and (got.get("bhar") or alike < .6) else None
    if tips is not None:
        gone = None
    cord = hang & (1 - cv2.dilate(heavy, _k(5)))
    sh, sc = _naram(hang & cv2.dilate(heavy, _k(5)), 1), _naram(cord, 1, .8)
    hung = _khud_rang(got["ek"], hang, 1) if hang.any() else first
    about, shade = np.zeros((H, W), np.float32), np.ones((H, W), np.float32)
    lies = np.zeros((H, W), np.uint8)
    for h in halves:
        lies |= (cv2.warpAffine(h["naram"], _rakhna(h, h["w"], h["s"]), (W, H)) > .3).astype(np.uint8) | h["wahan"]
    la, lb = cv2.GaussianBlur(_lab(last), (0, 0), 1), cv2.GaussianBlur(_lab(got["peeche"]), (0, 0), 1)
    hue = np.hypot(la[..., 1] - lb[..., 1], la[..., 2] - lb[..., 2])
    if gone is not None:                                   # the slack cord, as the last picture shows it lying round the heavy thing
        foot, cx = np.where(heavy > 0)[0].max() + gone[1], np.where(heavy > 0)[1].mean() + gone[0]
        near = np.zeros((H, W), bool)
        near[int(max(0, foot - 26)):int(min(H, foot + 34)), int(max(0, cx - 92)):int(min(W, cx + 92))] = True
        new = (((hue > 3.5) | (np.abs(la[..., 0] - lb[..., 0]) > 7)) & near & (cv2.dilate(lies, _k(9)) == 0)).astype(np.uint8)
        its = cv2.dilate((_door(la, _rangat(cv2.GaussianBlur(_lab(got["ek"]), (0, 0), 1), heavy, 5)) < 9).astype(np.uint8) & new, _k(5))      # (the heavy thing itself is none of it)
        its &= cv2.dilate(cv2.warpAffine(heavy, np.float32([[1, 0, gone[0]], [0, 1, gone[1]]]), (W, H)), _k(13))
        about = _naram(new & (1 - its), 3, 1.0)
    low = np.arange(H)[:, None] > max(float(h["pivot"][1]) for h in halves) + .25 * H
    dark = np.where((hue < 6) & low & (about < .05), np.clip(la[..., 0] / np.maximum(1, lb[..., 0]), .35, 1), 1).astype(np.float32)
    shade = cv2.GaussianBlur(np.where(dark < .96, dark, 1), (0, 0), 2)
    fall = None if gone is None else max(4.0, gone[1] - most)
    sink = max(4.0, max(h["long"] * np.sin(abs(h["w"])) for h in halves) - most)   # as far as the torn end comes down
    drop = .3 if fall is None else TEZ * float(np.sqrt(fall / sink)) * .94         # both fall as fast as each other

    if tips is not None:                                   # all else that the last picture shows comes as it lands, under the splash; where the torn ends will lie, only with them
        iy, ix = np.mgrid[0:H, 0:W].astype(np.float32)
        (left, right), floor = got["tek"], tips["foot"]
        vessel = np.zeros((H, W), np.uint8)
        cv2.fillPoly(vessel, [np.round(np.asarray(wahan, float)).astype(np.int32)], 1)
        edge = np.where(np.abs(cv2.GaussianBlur(_lab(last), (0, 0), .7) - cv2.GaussianBlur(_lab(got["peeche"]), (0, 0), .7)).max(2) > 9, 1, 0).astype(np.uint8)
        vessel |= cv2.morphologyEx(edge, cv2.MORPH_CLOSE, _k(3)) & cv2.dilate(vessel, _k(101))       # with its handle
        between = np.minimum(np.clip((ix - left - 12) / 10, 0, 1), np.clip((right - 12 - ix) / 10, 0, 1))
        new = np.maximum(np.clip((iy - floor + 46) / 12, 0, 1) * np.clip(np.maximum(between, (iy - floor + 8) / 16), 0, 1), cv2.GaussianBlur(cv2.dilate(vessel, _k(7)).astype(np.float32), (0, 0), 2))
        new *= cv2.GaussianBlur(1 - cv2.dilate(lies, _k(5)).astype(np.float32), (0, 0), 2)
        ends = np.max([np.clip((62 - np.hypot(ix - h["sira"][0], iy - h["sira"][1] + 6)) / 16, 0, 1) for h in halves], axis=0)
        whole, LAND = _khud_rang(got["roop"][-1], got["latka"], 1), .13
        hmat = _naram(hang, 1, .8)
        wet = bool(got.get("bhar"))
        foam = np.clip((iy - floor + 30) / 20, 0, 1) * np.maximum(between, (iy > floor).astype(np.float32))
    def at(t: float):
        out = behind.copy()
        down = float(np.clip((t - TEZ * .8) / (TEZ * .2), 0, 1))
        if tips is not None:
            seen = float(np.clip((t - LAND - .15) / .07, 0, 1))
            a = (new * (seen * (1 - ends) + min(seen, float(np.clip((t - TEZ + .03) / .05, 0, 1))) * ends))[..., None]
            out = out * (1 - a) + final * a
            if got.get("dhaar") and t < 1.1:                   # the stream runs on for a moment, and out
                out = _bahao(got, out, (len(got["kitna"]) - 1) * JHUKE / 24 + t, min(floor - 16, got["dhaar"]["muh"] + 6 + most + 900 * t), got["dhaar"]["upar"] + .5 * 1300 * max(0.0, t - .3) ** 2)
            if seen < 1:
                turn = tips["w"] * float(np.clip((t - LAND) / .2, 0, 1)) ** 1.4
                move = _mod(turn, tips["kona"] + [0, most], tips["kona"] + [0, most + min(1.0, t / LAND) ** 2 * tips["neeche"]])
                move[:, 2] += move[:, :2] @ np.array([0, most])
                a = cv2.warpAffine(hmat, move, (W, H))[..., None] * (1 - seen)
                out = out * (1 - a) + cv2.warpAffine(whole, move, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE) * a
        else:
            out = out * (1 - (1 - shade) * down)[..., None]
        if gone is not None:
            land = float(np.clip((t - drop * .9) / .1, 0, 1))
            a = (about * land)[..., None]
            out = out * (1 - a) + final * a
            u = min(1.0, t / drop)
            hop = 0.0 if t <= drop else -5.0 * abs(np.sin((t - drop) * 16)) * np.exp(-(t - drop) * 9)
            y, x = most + fall * u * u + hop, gone[0] * u
            if land < 1 and cord.any():
                foot_of = float(np.where(cord > 0)[0].max())
                k = 1 - .96 * float(np.clip((t - drop * .2) / drop, 0, 1))
                out = _rakho(out, hung, sc, np.float32([[1, 0, x], [0, k, foot_of * (1 - k) + y]]))
            out = _rakho(out, hung, sh, np.float32([[1, 0, x], [0, 1, y]]))
        for h in halves:
            u = min(1.0, t / TEZ)
            w0 = float(np.arcsin(min(1.0, most / h["long"]))) * h["sign"]
            w = w0 + (h["w"] - w0) * u * u
            if t > TEZ:
                w -= h["sign"] * .03 * abs(np.sin((t - TEZ) * 15)) * np.exp(-(t - TEZ) * 9)
            out = _rakho(out, h["roop"], h["naram"], _rakhna(h, w, h["s"] * u * u))
        if tips is not None and wet:
            from .chhapaka import chhapaka
            out = chhapaka(out, t - LAND, tips["x"] + .12 * tips["wide"], floor, 3.4 * tips["wide"], 1.7 * tips["wide"], par=foam)
        return np.clip(out, 0, 255).astype(np.uint8)
    return at


JHUKE = 48                 # pictures between two bent states: as many as its time has (it bends slowly, before the eye)
SAANS = 1.5                # seconds after the break in which the last state is reached, at rest


def _kahan(first, later, q, most: float):
    """Where the thing of this outline is in a later picture in which the rod has gone down by ``most``: its outline there, near where the law puts it and as large as the painter drew it."""
    import cv2
    import numpy as np
    edge = lambda i: cv2.GaussianBlur(cv2.morphologyEx(cv2.cvtColor(i, cv2.COLOR_BGR2GRAY), cv2.MORPH_GRADIENT, _k(3)).astype(np.float32), (0, 0), 1.2)
    q = np.asarray(q, float)
    (x0, y0), (x1, y1) = np.maximum(0, q.min(0) - 6).astype(int), np.minimum([W, H], q.max(0) + 6).astype(int)
    piece, there, best = edge(first)[y0:y1, x0:x1], edge(later), (-1.0, q + [0, most])
    rim = np.zeros((H, W), np.uint8)                         # by its outline alone: what is in it may have changed
    cv2.polylines(rim, [np.round(q).astype(np.int32)], True, 1, 13)
    rim = rim[y0:y1, x0:x1].astype(np.float32)
    for s in np.arange(.94, 1.1, .01):
        small = cv2.resize(piece, None, fx=s, fy=s, interpolation=cv2.INTER_LINEAR)
        top, left = int(max(0, y0 + most - 22)), int(max(0, x0 - 22))
        window = there[top:top + small.shape[0] + 44, left:left + small.shape[1] + 44]
        if window.shape[0] < small.shape[0] or window.shape[1] < small.shape[1]:
            continue
        _, hit, _, at = cv2.minMaxLoc(np.nan_to_num(cv2.matchTemplate(window, small, cv2.TM_CCOEFF_NORMED, mask=cv2.resize(rim, (small.shape[1], small.shape[0]), interpolation=cv2.INTER_NEAREST)), nan=-1, posinf=-1, neginf=-1))
        if hit > best[0]:
            best = (hit, (q - [x0, y0]) * s + [left + at[0], top + at[1]])
    return best[1]


def poora(images: list, poly, jagah: list = ()) -> dict | None:
    """All that is asked for to show it from the first state to the last out of the first picture alone: {"at": a function (the number of a state, the share of the way to the next) -> picture, "toot": a function (seconds after the break) -> picture or None, "kitna"}. ``jagah``: for every state {name: its outline in points}.
    None where a later picture shows neither the rod bent nor its halves."""
    jagah = list(jagah) or [{}] * len(images)
    got = dekho(images, poly, [q for n, q in jagah[0].items() if not DHAAR.search(n)], [q for n, q in jagah[0].items() if DHAAR.search(n)])
    if got is None:
        return None
    n = len(got["kitna"])
    if n < len(images) - 1:                                  # more than one state after it has broken: not looked at yet
        return None
    import cv2
    import numpy as np
    hung = [k for k, q in jagah[0].items() if got["naam"].any() and got["naam"][np.clip(np.round(np.mean(q, 0)[1]).astype(int), 0, H - 1), np.clip(np.round(np.mean(q, 0)[0]).astype(int), 0, W - 1)]]
    its = [next((np.asarray(j[k], float) for k in hung if j.get(k) is not None), None) for j in jagah]
    its = [_kahan(images[0], images[k], its[0], got["kitna"][k]) if q is None and its[0] is not None and 0 < k < n else q for k, q in enumerate(its)]      # (at a picture half-way no eye has looked)
    halves = adhe(got, images[-1]) if n == len(images) - 1 else None
    if n < len(images) and halves is None:
        return None
    stands = {}                                              # what else of a later picture stands where the rod or what hangs from it stood in the first
    for k, q in enumerate(its):
        if q is not None and k:
            m = np.zeros((H, W), np.uint8)
            cv2.fillPoly(m, [np.round(q).astype(np.int32)], 1)
            if halves is not None and k == n:                # with its handle
                edge = (np.abs(images[k].astype(int) - cv2.medianBlur(images[k], 21).astype(int)).max(2) > 28).astype(np.uint8)
                m |= edge & cv2.dilate(m, _k(101))
            stands[k] = m
    runs = [next((np.asarray(q, float) for name, q in j.items() if DHAAR.search(name)), None) for j in jagah]
    runs = [np.where(runs[0] > runs[0].mean(0), runs[0] + [0, got["kitna"][k]], runs[0]) if q is None and runs[0] is not None and 0 < k < n else q for k, q in enumerate(runs)]
    lost = got["latka"].copy()
    for k, q in enumerate(runs):
        if q is not None:
            m = np.zeros((H, W), np.uint8)
            cv2.fillPoly(m, [np.round(q).astype(np.int32)], 1)
            m = cv2.dilate(m, _k(9))
            if k:
                stands[k] = stands.get(k, 0) | m
            else:
                lost |= m
    got["peeche"] = peeche({**got, "latka": lost}, images, halves, stands)
    if runs[0] is not None:
        dhaar(got, images, runs)
    roop(got, images[:n], its[:n])
    out = {"at": chitra(got), "toot": None, "kitna": got["kitna"], "got": got, "latka": hung}
    if halves is not None:
        out["toot"] = tootna(got, toote(got, halves, images[-1]), images[-1], its[-1])
        out["adhe"] = halves
    return out


NAAM = "jhukna.json"       # beside the pictures: which lines' states are one rod that bends and breaks, and what it was made from


def _sign(path: Path) -> str:
    return hashlib.sha1(path.read_bytes()).hexdigest()[:16]


@lru_cache(maxsize=2)
def _phir(folder: str, raah: tuple, signs: tuple):
    """The same again from the kept pictures (the pairs are drawn one after the other, each in a run of its own)."""
    import numpy as np
    one = next((x for x in json.loads((Path(folder) / NAAM).read_text(encoding="utf-8")) if tuple(x["raah"]) == raah), None)
    images = [_padho(Path(folder) / "jhukna" / f"{n}.png") for n in raah]
    points = lambda q: np.array(_px(q), float)
    return one, poora(images, points(one["poly"]), [{k: points(q) for k, q in j.items()} for j in one["jagah"]])


def karo(folder: str | Path, maps: dict, lines: list) -> list:
    """``lines``: for every line on which something breaks, the names of its pictures in their order. Where a thing in the first of them is a rod on two supports and the later ones show it bent and broken, those pictures are made from the first (``poora``), so that what stands on the screen at a state is the same thing as what came before it;
    the painter's own are kept in "jhukna/". [what was done]; nothing without OpenCV."""
    try:
        import cv2
        import numpy as np
    except ImportError:
        return []
    from . import beech
    folder = Path(folder)
    note, kept = folder / NAAM, folder / "jhukna"
    done = json.loads(note.read_text(encoding="utf-8")) if note.exists() else []
    for way in lines:
        names = list(dict.fromkeys(str(n) for n in way))
        old = next((x for x in done if x["raah"] == names), None)
        if old and all((folder / f"{n}.png").exists() and _sign(folder / f"{n}.png") == s for n, s in zip(names, old["bani"])):
            continue
        if len(names) < 2 or not all((folder / f"{n}.png").exists() for n in names):
            continue
        jagah = [beech.jagahen(maps, n, 75) for n in names]
        images = [_padho(folder / f"{n}.png") for n in names]
        points = lambda q: np.array(_px(q), float)
        for name, poly in jagah[0].items():
            size = np.ptp(points(poly), axis=0)
            if size[0] < LAMBA * size[1] or size[0] < .4 * W:
                continue
            got = poora(images, points(poly), [{k: points(q) for k, q in j.items() if k != name} for j in jagah])
            if got is None:
                continue
            kept.mkdir(exist_ok=True)
            n = len(got["kitna"])
            for k, x in enumerate(names):
                raw = cv2.imread(str(folder / f"{x}.png"))
                cv2.imwrite(str(kept / f"{x}.png"), raw)
                new = got["at"](k) if k < n else got["toot"](SAANS)      # (the first too: put together from its own parts as all that follow are, so that nothing is seen to change when it begins to move)
                cv2.imwrite(str(folder / f"{x}.png"), new)               # as large as the pictures between them are: made larger and small again it would look softer than they do
            done = [x for x in done if x["raah"] != names] + [{"raah": names, "danda": name, "poly": poly, "jagah": [{k: q for k, q in j.items() if k != name} for j in jagah], "kitna": got["kitna"], "toota": got["toot"] is not None,
                                                                "latka": got["latka"], "bani": [_sign(folder / f"{x}.png") for x in names]}]
            break
    if done:
        note.write_text(json.dumps(done), encoding="utf-8")
    return done


def beech_me(a_path, b_path, jagah: dict, wahan: dict, kitne_toot: int, shuru: float) -> tuple | None:
    """What ``beech.banao`` gives back for two states that follow each other on the way of such a rod: (frames, what was measured); None for any others. ``kitne_toot``, ``shuru``: how many pictures a fall has, and at which share of them it lets go."""
    import cv2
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
    k, n = one["raah"].index(a.stem), len(got["kitna"])
    falls = k + 1 == n
    kitne = kitne_toot if falls else JHUKE
    shares = [i / (kitne + 1) for i in range(kitne + 2)]
    if falls:
        sec = lambda s: (s - shuru) * (kitne + 1) / 24
        frames = [got["at"](k, 0.0, 1.5 * np.sin(2.1 * i) * i / (shuru * kitne)) if sec(s) <= 0 else got["toot"](sec(s)) for i, s in enumerate(shares) if 0 < i <= kitne]
    else:
        frames = [got["at"](k, s) for s in shares[1:-1]]
    tek, far = got["got"]["tek"], got["kitna"]
    most = lambda s: far[k] if falls else far[k] + (far[k + 1] - far[k]) * s
    places = {}
    for name in dict.fromkeys([*jagah, *wahan]):             # where every place of the map stands on the way
        one_, two_ = jagah.get(name) or wahan.get(name), wahan.get(name) or jagah.get(name)
        first = next((q for q in (one["jagah"][0].get(name), one["poly"] if name == one["danda"] else None) if q), None)
        if first and (name == one["danda"] or name in got["latka"]):
            q = np.array(first, float)
            down = lambda m, q=q, hangs=name != one["danda"]: np.column_stack([q[:, 0], q[:, 1] + (m if hangs else rekha(q[:, 0] * W / 100, *tek, m)) * 100 / H])
            places[name] = [[[round(float(x), 2), round(float(y), 2)] for x, y in down(most(s))] if not falls or s < shuru else two_ for s in shares]
        else:
            places[name] = [one_ if not falls or s < shuru else two_ for s in shares]
    moved = np.max([np.abs(f.astype(int) - frames[0].astype(int)).max(2) for f in (frames[len(frames) // 2], frames[-1])], axis=0) > 8
    ys, xs = np.where(cv2.dilate(moved.astype(np.uint8), _k(41)) > 0)
    if not len(xs):
        return None
    return frames, {"how": "jhukna", "kitna": far, "raah": places, "box": [round(float(v), 4) for v in (xs.min() / W, ys.min() / H, (xs.max() + 1) / W, (ys.max() + 1) / H)]}
