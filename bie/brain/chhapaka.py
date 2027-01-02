"""Water that is struck flies up and falls back (2 January 2027; NIYAM TG-271).

A splash is no thing that is drawn into a picture: it has a beginning (the thing strikes), rises, hangs, falls back and runs out as foam, all in little more than a second, and each drop goes its own way under its weight. Its body is four moments of one real-looking splash, drawn once by BIE's painter on black
(``chhapaka_chitra/1..4.webp``; their light is their opacity), each seen for an instant only; the drops between are counted out by code. It also covers the instant in which something under it changes.
"""
from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from .beech import H, W

FOLDER = Path(__file__).with_name("chhapaka_chitra")
G = 1400.0                 # how fast what flies is pulled down (points a second, each second)


@lru_cache(maxsize=1)
def _chitra() -> list:
    """[(opacity, colour)] of the four moments."""
    import cv2
    import numpy as np
    iy, ix = np.mgrid[0:H, 0:W].astype(np.float32)
    out = []
    for k in (1, 2, 3, 4):
        s = cv2.imread(str(FOLDER / f"{k}.webp")).astype(np.float32)
        ends = np.clip(1.25 - np.abs(ix - W / 2) / (W / 2) * 1.25, 0, 1) ** .6
        a = np.clip((s.max(2) - 14) / 150, 0, 1) ** .8 * np.clip((H - 6 - iy) / (26 if k == 4 else 70), 0, 1) * ends
        colour = np.where(a[..., None] > .02, s / np.maximum(a[..., None], .15), 0).clip(0, 255)
        out.append((a.astype(np.float32), colour.mean(2, keepdims=True).astype(np.float32)))
    return out


def _ek(out, k: int, x: float, y: float, wide: float, high: float, share: float, rang, par):
    import cv2
    import numpy as np
    if share <= 0 or high < 4:
        return out
    a, colour = _chitra()[k]
    move = np.float32([[wide / W, 0, x - wide / 2], [0, high / H, y - high]])
    a = (cv2.warpAffine(a, move, (W, H), flags=cv2.INTER_AREA) * share)
    a = (a if par is None else a * par)[..., None]
    return out * (1 - a) + cv2.warpAffine(colour, move, (W, H), flags=cv2.INTER_AREA)[..., None] * np.float32(rang) * a


def chhapaka(out, s: float, x: float, y: float, wide: float, high: float, rang=(1.0, 1.0, 1.0), par=None, seed: int = 3, boonden: int = 300):
    """The picture (floating point) with a splash on it, ``s`` seconds after something has struck the water at (x, y); at its height it is ``wide`` and ``high``. ``rang``: what colours its white (blue, green, red: earth makes it brown); ``par``: where the foam may lie (0..1 at every point)."""
    import cv2
    import numpy as np
    if not 0 < s < 1.8:
        return out
    step = lambda a, b: float(np.clip((s - a) / (b - a), 0, 1))
    foot = y + .03 * H
    out = _ek(out, 0, x, foot, wide * (.42 + 2.4 * s), high * (.32 + 4.6 * s), min(1, s / .03) * (1 - step(.10, .16)), rang, None)
    out = _ek(out, 1, x, foot + 4, wide * (.55 + 1.3 * s), high * (.5 + 3.6 * s - 7.0 * s * s), step(.06, .12) * (1 - step(.26, .46)), rang, None)
    out = _ek(out, 2, x, foot + 4 + 220 * max(0.0, s - .35) ** 2, wide * (1.02 + .35 * s), high * (1.0 - .35 * s), step(.26, .42) * (1 - step(.56, .9)), rang, None)
    out = _ek(out, 3, x, foot + 12, wide * (1.25 + .2 * s), high * 1.15, .65 * step(.38, .6) * (1 - step(.85, 1.8)), rang, par)
    rng = np.random.default_rng(seed)
    px, late = rng.normal(0, .17 * wide, boonden), rng.uniform(0, .2, boonden)
    vx, vy = px * 2.2 + rng.normal(0, .45 * wide, boonden), -rng.gamma(2.6, .30 * (2 * G * high) ** .5, boonden)
    strong, size, end = rng.uniform(.15, .6, boonden), rng.choice([1, 1, 1, 1, 2], boonden), rng.uniform(-4, 26, boonden)
    drops = np.zeros((H, W), np.float32)
    for k in range(boonden):
        q = s - late[k]
        down = vy[k] * q + .5 * G * q * q
        if q <= 0 or down > end[k]:
            continue
        dx, dy = vx[k] / 120, (vy[k] + G * q) / 120          # a short streak along its way
        short = min(1.0, 2.6 / max(1e-3, float(np.hypot(dx, dy))))
        at = np.array([x + px[k] + vx[k] * q, y - 12 + down])
        a, b = (at - short * np.array([dx, dy])) * 8, (at + short * np.array([dx, dy])) * 8
        cv2.line(drops, (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), float(strong[k]), int(size[k]), cv2.LINE_AA, 3)
    a = cv2.GaussianBlur(drops, (0, 0), .6)[..., None]
    return out * (1 - a) + 236 * np.float32(rang) * a
