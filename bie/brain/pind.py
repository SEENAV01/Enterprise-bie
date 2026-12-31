"""Pind: a small solid body made by code, lit and shaded as a real one, for what moves on a picture (30 December 2026).

Why. A carrier that goes from one place to another cannot be painted into the picture it moves over: it would stand there twice. Cut out of a painted picture it leaves a hole. And Navin, of the
things BIE's code draws itself (30 December 2026): they are to look like the real things, solid, and not like signs. So code makes the body: a few balls melted into one skin (a signed distance
field), a light from the upper left, its own shade in its folds, a rim of light, a transparent ground. The same name makes the same body every time. No AI is asked, no picture is bought.

``pind(roop, rang, naam)``: "protein" (a lumpy globular one), "anu" (a small molecule: a head and a tail of beads), "gola" (a ball), "thaali" (a disc hollowed on both sides: a red blood cell),
"goli" (a capsule), "jeb" (a large protein with a hollow in its face, in which other molecules lie: an enzyme and its pocket). As a picture (RGBA) or, ``chitra``, as a data: address."""
from __future__ import annotations

import base64
import functools
import io
import random

import numpy as np

ROOP = ("protein", "anu", "gola", "thaali", "goli", "jeb")
RANG = {"red": (214, 52, 40), "blue": (46, 112, 214), "gold": (232, 172, 40), "yellow": (240, 206, 70), "green": (52, 158, 82), "purple": (132, 84, 200), "cyan": (44, 170, 190), "grey": (138, 150, 162),
        "orange": (232, 118, 40), "brown": (150, 86, 52), "white": (232, 232, 226), "teal": (28, 130, 128), "pink": (222, 110, 150)}
LIGHT = np.array([-0.52, -0.66, 0.54])          # from the upper left, and from before


def _rang(rang) -> np.ndarray:
    if isinstance(rang, str) and rang.startswith("#") and len(rang) == 7:
        return np.array([int(rang[i:i + 2], 16) for i in (1, 3, 5)], dtype=float) / 255
    return np.array(RANG.get(str(rang), RANG["blue"]), dtype=float) / 255


def _smin(a, b, k):
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0, 1)
    return b * (1 - h) + a * h - k * h * (1 - h)


def _balls(roop: str, naam: str) -> tuple:
    """The balls a body is melted from, [(x, y, z, r)], and how softly they melt together."""
    rnd = random.Random(f"pind:{roop}:{naam}")
    if roop == "protein":
        out = [(0.0, 0.0, 0.0, 0.5)]
        for i in range(15):
            a, z = rnd.uniform(0, 6.2832), rnd.uniform(-0.75, 0.95)
            s = (1 - min(0.95, z * z)) ** 0.5
            d = rnd.uniform(0.42, 0.58)
            out.append((d * s * np.cos(a) * 1.08, d * s * np.sin(a) * 0.92, d * z, rnd.uniform(0.17, 0.27)))
        return out, 0.1
    if roop == "anu":
        out = [(-0.5, 0.0, 0.0, 0.27), (-0.62, -0.17, 0.06, 0.15), (-0.62, 0.17, 0.06, 0.15), (-0.34, -0.2, 0.04, 0.13), (-0.34, 0.2, 0.04, 0.13)]
        x, y = -0.2, 0.0
        for i in range(8):
            x, y = x + 0.125, 0.06 * (1 if i % 2 else -1) + rnd.uniform(-0.015, 0.015)
            out.append((x, y, 0.0, 0.105))
        return out, 0.05
    if roop == "jeb":                                                # a thick lumpy ring about a hollow, and a floor behind it
        out = [(0.32 * np.cos(a), 0.3 * np.sin(a), -0.52, 0.34) for a in (0.4, 1.7, 2.9, 4.1, 5.3)]
        for i in range(17):
            a = i / 17 * 6.2832 + rnd.uniform(-0.1, 0.1)
            out.append((0.72 * np.cos(a), 0.7 * np.sin(a), rnd.uniform(-0.18, 0.12), rnd.uniform(0.17, 0.24)))
        for i in range(12):
            a = rnd.uniform(0, 6.2832)
            out.append((0.6 * np.cos(a), 0.58 * np.sin(a), rnd.uniform(-0.4, -0.2), rnd.uniform(0.18, 0.26)))
        return out, 0.09
    return [], 0.1


def _doori(p: np.ndarray, roop: str, balls: list, k: float) -> np.ndarray:
    x, y, z = p[..., 0], p[..., 1], p[..., 2]
    if roop == "gola":
        return np.sqrt(x * x + y * y + z * z) - 0.82
    if roop == "goli":
        q = np.clip(x, -0.45, 0.45)
        return np.sqrt((x - q) ** 2 + y * y + z * z) - 0.42
    if roop == "thaali":                                             # seen a little from above: tilted about its long axis
        c, s = np.cos(1.02), np.sin(1.02)
        y2, z2 = c * y - s * z, s * y + c * z
        r = np.sqrt(x * x + z2 * z2)
        half = 0.17 + 0.13 * np.clip(r / 0.62, 0, 1) ** 2 * (1 - np.clip((r - 0.62) / 0.3, 0, 1) ** 2)
        half = np.where(r < 0.62, 0.1 + 0.16 * np.clip(r / 0.62, 0, 1) ** 2.2, np.sqrt(np.clip(0.26 ** 2 - (r - 0.62) ** 2, 0, None)))
        return np.maximum(np.abs(y2) - half, r - 0.88) * 0.55
    d = None
    for bx, by, bz, br in balls:
        q = np.sqrt((x - bx) ** 2 + (y - by) ** 2 + (z - bz) ** 2) - br
        d = q if d is None else _smin(d, q, k)
    if roop in ("protein", "jeb"):                                   # a skin is not smooth
        d = d + 0.014 * np.sin(13 * x + 2) * np.sin(12 * y + 1) * np.sin(14 * z)
    return d


@functools.lru_cache(maxsize=64)
def _bana(roop: str, rang: str, naam: str, size: int) -> bytes:
    from PIL import Image
    balls, k = _balls(roop, naam)
    n = size * 2                                                     # drawn twice as large: its edge is smooth
    u = (np.arange(n) + 0.5) / n * 2 - 1
    X, Y = np.meshgrid(u, u)
    P = np.stack([X, Y, np.full_like(X, 1.25)], axis=-1)              # looked at from before, along the z axis
    hit = np.zeros(X.shape, dtype=bool)
    alive = np.ones(X.shape, dtype=bool)
    for _ in range(70):
        d = np.full(X.shape, 9.0)
        d[alive] = _doori(P[alive], roop, balls, k)
        hit |= alive & (d < 0.003)
        alive &= ~hit & (P[..., 2] > -1.3)
        if not alive.any():
            break
        P[..., 2] -= np.where(alive, np.clip(d, 0.002, 0.2), 0)
    e, q = 0.006, P[hit]
    N = np.stack([_doori(q + np.eye(3)[i] * e, roop, balls, k) - _doori(q - np.eye(3)[i] * e, roop, balls, k) for i in range(3)], axis=-1)
    N /= np.linalg.norm(N, axis=-1, keepdims=True) + 1e-9
    L = LIGHT / np.linalg.norm(LIGHT)
    lit = np.clip(N @ L, 0, 1)
    fold = np.clip(sum(_doori(q + N * h, roop, balls, k) / h for h in (0.05, 0.12, 0.22)) / 3, 0, 1)      # what lies in a fold gets less light
    H = L + np.array([0, 0, 1.0])
    H /= np.linalg.norm(H)
    shine = np.clip(N @ H, 0, 1) ** 42
    rim = (1 - np.clip(N[:, 2], 0, 1)) ** 3
    base = _rang(rang)
    col = base * (0.30 + 0.86 * lit[:, None]) * (0.35 + 0.65 * fold[:, None]) + 0.5 * shine[:, None] + rim[:, None] * (0.12 * base + 0.04)
    img = np.zeros((n, n, 4))
    img[hit, :3], img[hit, 3] = np.clip(col, 0, 1), 1
    out = Image.fromarray((img * 255).astype("uint8"), "RGBA")
    rgb = np.asarray(out).astype(float)                              # the colour goes on under the edge, or it would have a dark rim
    a = rgb[..., 3:] / 255
    small = lambda v: v.reshape(size, 2, size, 2, -1).mean(axis=(1, 3))
    A = small(a)
    C = small(rgb[..., :3] * a) / np.clip(A, 1e-3, None)
    out = Image.fromarray(np.concatenate([np.clip(C, 0, 255), A * 255], axis=-1).astype("uint8"), "RGBA")
    buf = io.BytesIO()
    out.save(buf, "PNG", optimize=True)
    return buf.getvalue()


def pind(roop: str, rang: str = "blue", naam: str = "", size: int = 220):
    """The body as a picture with a clear ground."""
    from PIL import Image
    if roop not in ROOP:
        raise ValueError(f"{roop!r}: a pind is one of {', '.join(ROOP)}")
    return Image.open(io.BytesIO(_bana(roop, str(rang), str(naam), int(size))))


def chitra(roop: str, rang: str = "blue", naam: str = "", size: int = 220) -> str:
    """The same as a data: address for a page."""
    if roop not in ROOP:
        raise ValueError(f"{roop!r}: a pind is one of {', '.join(ROOP)}")
    return "data:image/png;base64," + base64.b64encode(_bana(roop, str(rang), str(naam), int(size))).decode()
