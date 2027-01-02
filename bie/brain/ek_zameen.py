"""What does not change stands still (Navin, 2 January 2027, 22:05: "lakdi ke sath pathar bhi hilta dikh raha hai").

The states of a thing are drawn one by one, or as the four parts of one picture, and the painter draws everything anew each time: the stones under a stick that bends come out two or three points to the side, with another
grain. Laid one after the other they tremble, and the way between the two bends them along with the stick. Here every state is laid exactly on the first, and keeps of its own only what has changed; the rest of it is the first
picture itself. No thing is named: what has changed is found from the colour, a little out of focus, so that a grain drawn anew is no change and a stick that has gone is one.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

KHURDURA = 3.0                              # how much roughness counts beside colour
NAZAR, HUA, THODA = 3.5, 11.0, 5.5         # how far out of focus it is looked at (in points of a picture 960 wide); a change for sure, and what goes along with one that is sure
SARKA, BADAL = 12.0, .8                    # no state lies further off than so many points, and none has changed in more of itself than this: else it is another picture


def _lab(image):
    import cv2
    import numpy as np
    return cv2.cvtColor(image.astype(np.float32) / 255, cv2.COLOR_BGR2LAB)


def khisko(first, other):
    """(the other laid on the first, how far it had to go in points): by what of the two is alike."""
    import cv2
    import numpy as np
    h, w = first.shape[:2]
    small = lambda i: cv2.GaussianBlur(cv2.cvtColor(cv2.resize(i, (960, 540), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY), (0, 0), 1.2).astype(np.float32)
    a, b = small(first), small(other)
    still = (cv2.GaussianBlur(np.abs(a - b), (0, 0), 6) < 9).astype(np.uint8) * 255
    way = np.eye(2, 3, dtype=np.float32)
    if (still > 0).mean() < .15:
        return other, 0.0
    try:
        sure, way = cv2.findTransformECC(a, b, way, cv2.MOTION_TRANSLATION, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 60, 1e-4), still, 5)
    except cv2.error:
        return other, 0.0
    go = float(np.hypot(way[0, 2], way[1, 2]))
    if sure < .6 or go > SARKA:
        return other, 0.0
    way[0, 2] *= w / 960
    way[1, 2] *= h / 540
    return cv2.warpAffine(other, way, (w, h), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE), go


def badla(first, other, aas: int = 13):
    """Where the other is not the first any more (0 or 1 at every point), and ``aas`` points round it."""
    import cv2
    import numpy as np
    h, w = first.shape[:2]

    def see(i):                                       # its colour a little out of focus, and how rough it is: a corner of ice is as grey as the wall behind it, and is not smooth like it
        lab = _lab(cv2.resize(i, (960, 540), interpolation=cv2.INTER_AREA))
        grey = lab[..., 0]
        rough = np.sqrt(np.maximum(0, cv2.GaussianBlur(grey * grey, (0, 0), NAZAR) - cv2.GaussianBlur(grey, (0, 0), NAZAR) ** 2))
        return np.dstack([cv2.GaussianBlur(lab, (0, 0), NAZAR), KHURDURA * np.minimum(rough, 6)])
    far = np.linalg.norm(see(first) - see(other), axis=2)
    far[:8], far[-8:] = far[8], far[-9]               # the rim is what lies next to it: a state that was moved has none of its own there
    far[:, :8], far[:, -8:] = far[:, 8:9], far[:, -9:-8]
    n, marks, stats, _ = cv2.connectedComponentsWithStats((far > THODA).astype(np.uint8), connectivity=8)
    keep = np.zeros(n, bool)
    for k in range(1, n):
        keep[k] = stats[k, cv2.CC_STAT_AREA] >= 40 and (far[marks == k] > HUA).sum() >= 12
    m = keep[marks].astype(np.uint8)
    edges, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    cv2.drawContours(m, edges, -1, 1, cv2.FILLED)     # what lies in the midst of it has changed with it
    m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (aas, aas)))
    return cv2.resize(m, (w, h), interpolation=cv2.INTER_NEAREST)


def _roshni(first, other, m):
    """What has to be given to the other so that its light is that of the first all round the patch ``m``: a wall that it shows a shade darker would stand there as a patch."""
    import cv2
    import numpy as np
    tiny = (240, 135)
    free = cv2.resize(1 - m.astype(np.float32), tiny, interpolation=cv2.INTER_AREA)[..., None]
    free = (free > .98).astype(np.float32)
    far = cv2.resize(first.astype(np.float32) - other.astype(np.float32), tiny, interpolation=cv2.INTER_AREA)
    far = np.clip(far, -14, 14) * free
    near = cv2.GaussianBlur(far, (0, 0), 9) / (cv2.GaussianBlur(free, (0, 0), 9)[..., None] + 1e-4)
    return cv2.resize(near, (first.shape[1], first.shape[0]), interpolation=cv2.INTER_LINEAR)


def ek(images: list) -> tuple:
    """(the states with one ground, what was done: [(how far it was moved, the share of it that is its own)]). The first stays as it is."""
    import cv2
    import numpy as np
    first, out, told = images[0], [images[0]], []
    for other in images[1:]:
        if other.shape != first.shape:
            other = cv2.resize(other, (first.shape[1], first.shape[0]), interpolation=cv2.INTER_CUBIC)
        laid, go = khisko(first, other)
        m = badla(first, laid)
        share = float(m.mean())
        if share > BADAL or share == 0:
            out.append(other)
            told.append((0.0, 1.0))
            continue
        soft = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 4 * first.shape[1] / 960)[..., None]
        out.append(np.clip((laid + _roshni(first, laid, m)) * soft + first * (1 - soft), 0, 255).astype(np.uint8))
        told.append((round(go, 2), round(share, 3)))
    return out, told


def karo(folder: str | Path, maps: dict, worlds=None) -> dict:
    """The pictures of every world that has states (``worlds``: of these alone), each laid on its first and with its ground. {world: what was done}; nothing without OpenCV."""
    try:
        import cv2
    except ImportError:
        return {}
    folder, done = Path(folder), {}
    mark = folder / "ek-zameen.json"
    seen = json.loads(mark.read_text(encoding="utf-8")) if mark.exists() else {}
    for world, w in ((maps or {}).get("worlds") or {}).items():
        if worlds is not None and world not in worlds:
            continue
        halves = [x for v in (w.get("haalat_raah") or {}).values() for x in (v if isinstance(v, list) else [v])]
        names = list(dict.fromkeys([str(w.get("picture") or ""), *map(str, w.get("haalat_at") or {}), *map(str, halves)]))
        files = [folder / f"{n}.png" for n in names]
        if len(names) < 2 or not files[0].exists():
            continue
        files = [f for f in files if f.exists()]
        sign = lambda: {f.name: hashlib.sha1(f.read_bytes()).hexdigest()[:16] for f in files}
        if all(seen.get(k) == v for k, v in sign().items()):      # once done it is done: a picture that is written again has its ways made again
            continue
        images = [cv2.imread(str(f)) for f in files]
        new, told = ek(images)
        for f, was, now in zip(files[1:], images[1:], new[1:]):
            if now is not was:
                cv2.imwrite(str(f), now)
        done[world] = {f.stem: t for f, t in zip(files[1:], told)}
        seen.update(sign())
        mark.write_text(json.dumps(seen), encoding="utf-8")
    return done
