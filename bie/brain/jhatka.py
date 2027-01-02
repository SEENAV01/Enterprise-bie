"""A moment at which something is swapped (3 January 2027, 00:08; NIYAM TG-272).

Navin of a river bank that is undercut and falls: "microsecond ka halka sa wo state change mehsoos ho rha hai glitch sa, jaisa mitchel wali tasveer mein hua tha, 7 ya 8 second ke frame par, mitti tootkar girne se pehle". At 7.3 s the bank that only stood there had been taken from another of its drawings. No eye of a machine that looks at single
frames sees that; the frames in their order do: everywhere at once something changes at one stroke, while it changes so neither just before nor just after.

``jhatke(frames)``: where that is, in pictures that follow each other; ``raaste(...)``: the same for every way between two states of a film.
"""
from __future__ import annotations

import json
from pathlib import Path

KHANA = 30                 # a place is this many points of a picture of 480
ZOR, GUNA, KAM = 1.6, 1.6, 3   # so much (of 255) and so many times more than in the two steps before and after, at so many places at least
DIKHE = 5.0                # where it is strongest it is at least so strong: the packing of two pictures of one thing alone makes up to 4 (measured on eight ways, 3 January 2027); what Navin felt was 21, and 8 was left when half of it was mended


def jhatke(frames: list) -> list:
    """[{"kahan": the number of the picture that comes in at one stroke, "jagahen": at how many places, "at": where most (percent of the picture), "zor"}] for pictures (arrays, blue green red) that follow each other; [] without OpenCV."""
    try:
        import cv2
        import numpy as np
    except ImportError:
        return []
    small = [cv2.resize(f, (480, round(480 * f.shape[0] / f.shape[1])), interpolation=cv2.INTER_AREA).astype(np.int16) for f in frames]
    if len(small) < 4:
        return []
    h, w = small[0].shape[:2]
    steps = np.array([cv2.resize(np.abs(b - a).max(2).astype(np.float32), (w // KHANA, h // KHANA), interpolation=cv2.INTER_AREA) for a, b in zip(small, small[1:])])
    out = []
    for i in range(len(steps)):
        beside = [steps[k] for k in (i - 2, i - 1, i + 1, i + 2) if 0 <= k < len(steps)]
        over = steps[i] - np.max(beside, axis=0) * GUNA
        many = int((over > ZOR).sum())                       # (at the first and the last step only one side can be asked: a thing that just comes there is none)
        if many >= (KAM if 1 < i < len(steps) - 2 else 4 * KAM) and float(over.max()) >= DIKHE:
            y, x = np.unravel_index(int(over.argmax()), over.shape)
            out.append({"kahan": i + 1, "jagahen": many, "at": [round((x + .5) * KHANA / w * 100), round((y + .5) * KHANA / h * 100)], "zor": round(float(over.max()), 1)})
    return out


def raaste(lines: dict, folder: str | Path, tween: dict, toot: list = ()) -> list:
    """[{"line", "se": the picture before it, "tak": the picture after it, ...what ``jhatke`` says}] for every line whose picture goes from state to state. ``lines``: {line: its pictures in their order}, ``tween``: {"path|path": the files between the two}; ``toot``: the lines on which something breaks: that it breaks is no fault, and nothing else is there at one stroke."""
    try:
        import cv2
    except ImportError:
        return []
    from .tukde import KITNE, SHURU
    folder, out = Path(folder), []
    for line, names in (lines or {}).items():
        way, breaks = [folder / names[0]], set()
        for a, b in zip(names, names[1:]):
            mid = tween.get(f"{folder / a}|{folder / b}") or list(reversed(tween.get(f"{folder / b}|{folder / a}") or []))
            if line in toot and len(mid) == KITNE:
                breaks |= {len(way) + round(SHURU * (KITNE + 1)) + k for k in (-2, -1, 0, 1)}
            way += [Path(f) for f in mid] + [folder / b]
        if line in toot and any((Path(tween[k][0]).parent / f"{Path(a).stem}__{Path(b).stem}~t.json").exists() for a, b in zip(names, names[1:]) if tween.get(k := f"{folder / a}|{folder / b}")):
            continue                                         # its pictures do not stand equally far apart in time: waves strike in it
        if len(way) <= 2 * len(names) or not all(f.exists() for f in way):      # a cut is a cut
            continue
        for j in jhatke([cv2.imread(str(f)) for f in way]):
            if j["kahan"] not in breaks:
                out.append({"line": line, "se": way[j["kahan"] - 1].name, "tak": way[j["kahan"]].name, **{k: v for k, v in j.items() if k != "kahan"}})
    return out


def padho(work: str | Path, flips: dict) -> list:
    """``raaste`` of a run's folder."""
    work = Path(work)
    made = work / "tween.json"
    return raaste(flips.get("lines") or {}, work / "pictures", json.loads(made.read_text(encoding="utf-8")), flips.get("toot") or []) if made.exists() else []
