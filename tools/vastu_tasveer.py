"""A card's own picture put in ``bie/brain/vastu_card/tasveer/``: a Codex picture of one thing alone on white, cut to a
clear ground by the manch's cutter, a round face set exactly in the middle of its square, saved small with where it came
from (``kahan_se.json``: the job, the prompt, its sha256), so no picture without a known source enters a card.

    python tools/vastu_tasveer.py PICTURE NAME --job JOB --prompts PROMPTS.json [--gol]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

WIDE = 640                         # a dial is drawn at most about a quarter of the frame across


def face(cut) -> tuple:
    """(centre x, centre y, radius) of a round thing's face in its cut picture, in pixels: the widest row gives the middle's
    height and the width, so a crown or a loop on top does not move the middle."""
    import numpy as np
    a = np.asarray(cut)[..., 3] > 128
    wide = a.sum(axis=1).astype(float)
    top = wide.max()
    rows = np.where(wide >= top * 0.995)[0]
    y = (rows.min() + rows.max()) / 2
    row = np.where(a[int(round(y))])[0]
    return (row.min() + row.max()) / 2, y, (row.max() - row.min() + 1) / 2


def opening(picture, at: list, dark: float = 0.5, smooth_walls: bool = False) -> dict:
    """An opening's two walls in a picture that shows it open (a stoma's pore, a valve): from ``at`` (percent, a point in
    the dark of it) the dark grows row by row, and each row's two edges are kept, smoothed, as shares of the picture:
    {"profile": [[y, left, right], ...], "axis": [[y0, x0], [y1, x1]], the line the walls close on, from tip to tip}."""
    import numpy as np
    from PIL import Image, ImageFilter
    im = (picture if hasattr(picture, "convert") else Image.open(picture)).convert("L").filter(ImageFilter.GaussianBlur(1.5))
    g = np.asarray(im).astype(float)
    h, w = g.shape
    x0, y0 = int(at[0] / 100 * w), int(at[1] / 100 * h)
    inside = float(np.median(g[y0 - 4:y0 + 5, x0 - 4:x0 + 5]))
    ring = float(np.median(g))
    if ring - inside < 25:                    # a thing on a dark ground (a protein in the membrane): what stands beside
        ring = float(np.percentile(g[y0 - 4:y0 + 5, max(0, x0 - w // 5):x0 + w // 5], 75))         # the opening is its wall
    edge = inside + (ring - inside) * dark
    rows = {}
    for step in (1, -1):
        y, x = y0, x0
        while 0 <= y < h:
            line = g[y] < edge
            if not line[x]:
                near = [k for k in range(max(0, x - 12), min(w, x + 13)) if line[k]]
                if not near:
                    break
                x = min(near, key=lambda k: abs(k - x))
            a, b = x, x
            while a > 0 and line[a - 1]:
                a -= 1
            while b < w - 1 and line[b + 1]:
                b += 1
            if b - a > 0.4 * w:                          # the dark ran out into the ground: no opening there
                break
            if b - a < 0.004 * w and abs(y - y0) > 0.05 * h:      # its two walls have met: past it is only a crease
                break
            rows[y] = (a, b + 1)
            x, y = (a + b) // 2, y + step
    ys = sorted(rows)
    if len(ys) < 20:
        raise SystemExit(f"no opening at {at}: {len(ys)} rows")
    left, right = (np.array([rows[y][k] for y in ys], dtype=float) for k in (0, 1))
    k = max(3, len(ys) // 24) | 1
    smooth = lambda v: np.convolve(np.pad(v, k // 2, mode="edge"), np.ones(k) / k, mode="valid")
    left, right = smooth(left), smooth(right)
    if smooth_walls:
        fits = [np.polyfit(ys, v, 2) for v in (left, right)]
        # the arms' tips past the last row the dark was found in go with them
        ys = list(range(max(0, ys[0] - h // 25), ys[0])) + ys if right[0] - left[0] > right[-1] - left[-1] else \
            ys + list(range(ys[-1] + 1, min(h, ys[-1] + h // 25)))
        left, right = (np.polyval(f, ys) for f in fits)
        right = np.maximum(left + 1, right)
    tips = [(ys[0], (left[0] + right[0]) / 2), (ys[-1], (left[-1] + right[-1]) / 2)]
    keep = sorted({ys[0], ys[-1], *ys[::max(1, len(ys) // 48)]})
    out = [[round(y / h, 5), round(left[ys.index(y)] / w, 5), round(right[ys.index(y)] / w, 5)] for y in keep]
    return {"profile": out, "axis": [[round(y / h, 5), round(x / w, 5)] for y, x in tips]}


def put_opening(picture: Path, name: str, job: str, prompt: str, at: list, reach: float, folder: Path | None = None,
                badan: float = 0.0, sthir: list | None = None) -> dict:
    """A picture of something open, whole (not cut out), with its walls found: code then closes and opens it. ``at``: a
    point in the dark of each opening (one, or two one over the other). ``badan``: how wide its wall's own body is (a
    share of the width), when it stands on a plain ground and goes over whole;
    its walls are then taken as smooth lines, so the arm goes as one body and its bumps stay bumps. ``sthir``: the rows
    (shares of the height) of what it stands in, which never moves."""
    from PIL import Image

    from bie.brain import vastu
    folder = folder or vastu.PICTURES
    folder.mkdir(parents=True, exist_ok=True)
    im = Image.open(picture).convert("RGB")
    found = sorted((opening(im, p, smooth_walls=bool(badan)) for p in at), key=lambda o: o["profile"][0][0])
    if len(found) > 2 or any(a["profile"][-1][0] > b["profile"][0][0] for a, b in zip(found, found[1:])):
        raise SystemExit("at most two openings, one over the other")
    path = folder / f"{name}.webp"
    im.resize((1280, round(im.height * 1280 / im.width)), Image.LANCZOS).save(path, "WEBP", quality=86, method=6)
    return record(folder, name, path, job, prompt, {"size": list(Image.open(path).size), "khulna": {"openings": found, "reach": reach,
                                                                                                         **({"badan": badan} if badan else {}),
                                                                                                         **({"sthir": sthir} if sthir else {})}})


def record(folder: Path, name: str, path: Path, job: str, prompt: str, more: dict) -> dict:
    book = folder / "kahan_se.json"
    known = json.loads(book.read_text(encoding="utf-8")) if book.exists() else {}
    known[name] = {"job": job, "prompt": prompt, "maker": "Codex image_gen (ChatGPT plan), for BIE", **more,
                   "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
    book.write_text(json.dumps(known, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")
    return known[name]


def put(picture: Path, name: str, job: str, prompt: str, gol: bool = False, folder: Path | None = None) -> dict:
    from PIL import Image

    from bie.brain import manch, vastu
    folder = folder or vastu.PICTURES
    folder.mkdir(parents=True, exist_ok=True)
    cut = manch.cut(picture)
    shape = {}
    if gol:                                              # its middle in the middle, its radius known to the card
        x, y, r = face(cut)
        half = max(x, cut.width - x, y, cut.height - y) + 2
        square = Image.new("RGBA", (round(half * 2),) * 2, (0, 0, 0, 0))
        square.alpha_composite(cut, (round(half - x), round(half - y)))
        cut, shape = square, {"radius": round(r / (half * 2), 4)}      # a share of the picture's width
    scale = WIDE / max(cut.size)
    if scale < 1:
        cut = cut.resize((round(cut.width * scale), round(cut.height * scale)), Image.LANCZOS)
    path = folder / f"{name}.webp"
    cut.save(path, "WEBP", quality=88, method=6)
    return record(folder, name, path, job, prompt, {"size": list(cut.size), **shape})


if __name__ == "__main__":
    ask = argparse.ArgumentParser()
    ask.add_argument("picture")
    ask.add_argument("name")
    ask.add_argument("--job", required=True)
    ask.add_argument("--prompts", required=True)
    ask.add_argument("--gol", action="store_true", help="a round face: its middle set in the middle, its radius kept")
    ask.add_argument("--khulna", action="append", help="x,y in percent: a point in the dark of an opening; its walls are found")
    ask.add_argument("--reach", type=float, default=0.24, help="how far from the opening its walls move, a share of the width")
    ask.add_argument("--badan", type=float, default=0.0, help="its wall's own width, when it stands on a plain ground and goes over whole")
    ask.add_argument("--sthir", help="y0,y1 (shares of the height): the rows of what it stands in, which never moves")
    a = ask.parse_args()
    said = {p["id"]: p["prompt"] for p in json.loads(Path(a.prompts).read_text(encoding="utf-8"))["prompts"]}
    if a.khulna:
        got = put_opening(Path(a.picture), a.name, a.job, said[a.name], [[float(v) for v in p.split(",")] for p in a.khulna], a.reach,
                          badan=a.badan, sthir=[float(v) for v in a.sthir.split(",")] if a.sthir else None)
    else:
        got = put(Path(a.picture), a.name, a.job, said[a.name], a.gol)
    print(json.dumps(got, ensure_ascii=False, indent=1))
