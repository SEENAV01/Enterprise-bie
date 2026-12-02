"""Split a 2x2 grid picture of story frames into its four panels (Navin, 2 December 2026: the story's photo frames come
from Codex as one picture holding four 16:9 panels with thin white gaps, so the same people, room and light stay in all
four; "controlled chhote steps mein movement"). The gutters are found as the white rows and columns near the middle;
each panel is trimmed to 16:9 from its centre and saved at 1280x720 as <stem>-1.png .. <stem>-4.png (left to right, top
to bottom). Then measure each pair with ``film_tween.jump`` before FILM draws frames between them.

Usage: python tools/grid_split.py GRID.png [GRID.png ...] [--out DIR]
"""
from __future__ import annotations

import sys
from pathlib import Path


def _runs(mask) -> list:
    out, start = [], None
    for i, on in enumerate(list(mask) + [False]):
        if on and start is None:
            start = i
        if not on and start is not None:
            out.append((start, i))
            start = None
    return out


def split(path, out=None, *, size=(1280, 720), stem: str | None = None) -> list:
    """Returns the four panel files written (<stem>-1.png .. <stem>-4.png; by default the file's stem without a "d-")."""
    import numpy as np
    from PIL import Image
    path = Path(path)
    out = Path(out) if out else path.parent
    out.mkdir(parents=True, exist_ok=True)
    image = Image.open(path).convert("RGB")
    a = np.asarray(image).astype(float)
    h, w, _ = a.shape
    white = a.min(axis=2) > 225
    col, row = white.mean(axis=0) > 0.9, white.mean(axis=1) > 0.9
    cmid = [r for r in _runs(col) if w * 0.3 < (r[0] + r[1]) / 2 < w * 0.7]
    rmid = [r for r in _runs(row) if h * 0.3 < (r[0] + r[1]) / 2 < h * 0.7]
    cx = cmid[0] if cmid else (w // 2 - 2, w // 2 + 2)
    ry = rmid[0] if rmid else (h // 2 - 2, h // 2 + 2)

    def edge(mask, n):
        first = next((i for i in range(n) if not mask[i]), 0)
        last = n - next((i for i in range(n) if not mask[n - 1 - i]), 0)
        return first, last
    x0, x1 = edge(col, w)
    y0, y1 = edge(row, h)
    boxes = [(x0, y0, cx[0], ry[0]), (cx[1], y0, x1, ry[0]), (x0, ry[1], cx[0], y1), (cx[1], ry[1], x1, y1)]
    stem = stem or (path.stem[2:] if path.stem.startswith("d-") else path.stem)
    files = []
    for k, box in enumerate(boxes, 1):
        panel = image.crop(box)
        pw, ph = panel.size
        tw = min(pw, round(ph * size[0] / size[1]))
        th = round(tw * size[1] / size[0])
        left, top = (pw - tw) // 2, (ph - th) // 2
        panel = panel.crop((left, top, left + tw, top + th)).resize(size, Image.LANCZOS)
        target = out / f"{stem}-{k}.png"
        panel.save(target)
        files.append(target)
    return files


if __name__ == "__main__":
    args = sys.argv[1:]
    where = None
    if "--out" in args:
        where = args[args.index("--out") + 1]
        del args[args.index("--out"):args.index("--out") + 2]
    for name in args:
        print(name, [str(f) for f in split(name, where)])
