"""The ground before which something faint is seen, and what does the work seen from near (2 January 2027, NIYAM TG-266).

Navin passed the sample of five actions that Claude had made by hand ("Tumhars demo ki sab cheejen achhi hain", 2 January 2027, 20:26) and found BIE's own film weaker in four of them. Two of the reasons were in the picture itself: the vapour rose, pale, before a pale sky, and the enzyme at its work was a tenth of the screen wide. So:

``gehri``   the open air into which vapour rises is made dark in the picture itself, in every state of it, before the in-between pictures are made;
``tukda``   what does the work is cut out of the picture, large and sharp, with the pocket in which the work is done, and the ground round it put out of focus (``film_build`` lays both on the line that goes near).

Code only; where OpenCV is not there, or the picture has no such ground, all stays as it is."""
from __future__ import annotations

from pathlib import Path

UJLA = (62.0, 26.0)              # lighter than this, and with less colour, is a ground before which pale vapour is lost
AASMAN = ((34, 62, 92), (150, 186, 216))      # the sky of a clear evening, at its top and where it meets the thing (RGB)
KAM_SE_KAM = .05                 # of the picture: less is no open air


def _lab(image):
    import cv2
    import numpy as np
    return cv2.cvtColor(image.astype(np.float32) / 255, cv2.COLOR_BGR2LAB)


def khuli(image, at: list):
    """The open ground round a point (percent), as a soft mask 0..1, where it is pale; None when it is dark, coloured or small. It spreads from the point over what goes on without an edge."""
    import cv2
    import numpy as np
    h, w = image.shape[:2]
    small = cv2.resize(image, (480, round(480 * h / w)), interpolation=cv2.INTER_AREA)
    lab = cv2.GaussianBlur(_lab(small), (0, 0), 1.2)
    sh, sw = lab.shape[:2]
    x, y = int(np.clip(at[0] / 100 * sw, 3, sw - 4)), int(np.clip(at[1] / 100 * sh, 3, sh - 4))
    here = np.median(lab[y - 3:y + 4, x - 3:x + 4].reshape(-1, 3), axis=0)
    if here[0] < UJLA[0] or np.hypot(here[1], here[2]) > UJLA[1]:
        return None
    mask = np.zeros((sh + 2, sw + 2), np.uint8)
    cv2.floodFill(lab.copy(), mask, (x, y), 0, (1.6,) * 3, (1.6,) * 3, 4 | cv2.FLOODFILL_MASK_ONLY | (1 << 8))
    found = mask[1:-1, 1:-1]
    found[np.linalg.norm(lab - here, axis=2) > 30] = 0
    if found.mean() < KAM_SE_KAM:
        return None
    # its edge as fine as the picture has it: near the edge, what has the ground's own colour is ground
    wide = cv2.resize(cv2.dilate(found, np.ones((7, 7), np.uint8)), (w, h), interpolation=cv2.INTER_NEAREST)
    sure = cv2.resize(cv2.erode(found, np.ones((7, 7), np.uint8)), (w, h), interpolation=cv2.INTER_NEAREST)
    ground = cv2.resize(cv2.blur(lab * found[..., None], (41, 41)) / np.maximum(cv2.blur(found.astype(np.float32), (41, 41)), 1e-3)[..., None], (w, h))
    off = np.linalg.norm(cv2.GaussianBlur(_lab(image), (0, 0), .8) - ground, axis=2)
    soft = np.clip((26 - off) / 16, 0, 1) * wide
    return np.maximum(soft, sure).astype(np.float32)


def gehri(image, at: list):
    """The picture with the open air at that point dark, as before evening; None when there is none that is pale."""
    import cv2
    import numpy as np
    mask = khuli(image, at)
    if mask is None:
        return None
    h = image.shape[0]
    rows = np.where(mask.max(1) > .5)[0]
    g = np.clip((np.arange(h) - rows.min()) / max(1, rows.max() - rows.min()), 0, 1)[:, None, None]
    top, low = (np.array(c[::-1], np.float32) for c in AASMAN)
    m = cv2.GaussianBlur(mask, (0, 0), .9)[..., None]
    return np.clip(image * (1 - m) + (top * (1 - g * .62) + low * g * .62) * m, 0, 255).astype(np.uint8)


def karo(folder: Path, film: dict, maps: dict) -> list:
    """Every picture of a world in which vapour rises gets its dark air, before the in-between pictures are made from them. The names of those that were changed."""
    try:
        import cv2
    except ImportError:
        return []
    from .chhaya_film import norm
    done = []
    worlds = {norm(k): w for k, w in ((maps or {}).get("worlds") or {}).items()}
    for shot in film.get("shots") or []:
        up = [h["tak"] for s in shot.get("sentences") or [] for h in s.get("hote") or [] if h.get("kya") == "bhaap"]
        world = worlds.get(norm(shot.get("place"))) if up else None
        for name in dict.fromkeys([str((world or {}).get("picture") or ""), *((world or {}).get("haalat_at") or {}), *(n for v in ((world or {}).get("haalat_raah") or {}).values() for n in (v if isinstance(v, list) else [v]))]):
            path = Path(folder) / f"{name}.png"
            if not name or name in done or not path.exists():
                continue
            image = cv2.imread(str(path))
            made = gehri(image, up[0]) if image is not None else None
            if made is not None:
                cv2.imwrite(str(path), made)
                done.append(name)
    return done


def andhera(path, at: list) -> bool:
    """Whether what is at that point of the picture is dark enough that white vapour is seen before it."""
    try:
        import cv2
        import numpy as np
    except ImportError:
        return False
    image = cv2.imread(str(path))
    if image is None:
        return False
    h, w = image.shape[:2]
    x, y = int(at[0] / 100 * w), int(at[1] / 100 * h)
    part = _lab(image[max(0, y - h // 20):y + h // 20 + 1, max(0, x - w // 16):x + w // 16 + 1])
    return bool(part.size) and float(np.median(part[..., 0])) < 58


def tukda(path, at: list, wide: float = 12.0, out: int = 420) -> dict | None:
    """What stands at a point (percent), cut from its picture, large and sharp, with the pocket at its upper edge: {"chitra": RGBA, "box": [x, y, width, height] in percent, "jeb": [x, y, half width, half height], "peeche": the ground round it, out of focus}. None when it does not stand out from its ground."""
    try:
        import cv2
        import numpy as np
    except ImportError:
        return None
    image = cv2.imread(str(path))
    if image is None:
        return None
    H, W = image.shape[:2]
    r = int(wide * 1.5 / 100 * W)
    cx, cy = int(at[0] / 100 * W), int(at[1] / 100 * H)
    x0, y0, x1, y1 = max(0, cx - r), max(0, cy - r), min(W, cx + r), min(H, cy + r)
    part = image[y0:y1, x0:x1]
    lab = cv2.GaussianBlur(_lab(part), (0, 0), 1.6)
    rim = np.concatenate([lab[:6].reshape(-1, 3), lab[-6:].reshape(-1, 3), lab[:, :6].reshape(-1, 3), lab[:, -6:].reshape(-1, 3)])
    ground = np.median(rim, axis=0)
    off = np.linalg.norm((lab - ground) * np.float32([.6, 1, 1]), axis=2)      # a shade is not a thing
    far = max(14.0, float(np.percentile(np.linalg.norm((rim - ground) * np.float32([.6, 1, 1]), axis=1), 65)) + 5)
    m = cv2.morphologyEx((off > far).astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)))
    n, piece, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)))
    px, py = cx - x0, cy - y0
    near = piece[max(0, py - 8):py + 9, max(0, px - 8):px + 9]
    k = int(np.bincount(near[near > 0]).argmax()) if (near > 0).any() else 0
    if not k or st[k, 2] > 1.9 * r or st[k, 3] > 1.9 * r or st[k, 4] < .25 * st[k, 2] * st[k, 3] or st[k, 2] < 24:
        return None
    x, y, w, h = (int(v) for v in st[k, :4])
    own = ((piece == k) & (off > max(1.15 * far, .5 * float(np.median(off[piece == k]))))).astype(np.uint8)      # the thing itself, without the light round it
    lines = cv2.findContours(cv2.morphologyEx(own, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]
    body = np.zeros_like(m)
    cv2.drawContours(body, [max(lines, key=cv2.contourArea)], -1, 1, -1)
    pad = 6
    a0, b0, a1, b1 = max(0, x - pad), max(0, y - pad), min(part.shape[1], x + w + pad), min(part.shape[0], y + h + pad)
    z = out / (a1 - a0)
    big = cv2.resize(part[b0:b1, a0:a1].astype(np.float32), None, fx=z, fy=z, interpolation=cv2.INTER_CUBIC)
    big = np.clip(big + .8 * (big - cv2.GaussianBlur(big, (0, 0), 3)), 0, 255)
    alpha = np.clip(cv2.resize(cv2.GaussianBlur(body[b0:b1, a0:a1].astype(np.float32), (0, 0), 1.2), (big.shape[1], big.shape[0]), interpolation=cv2.INTER_CUBIC), 0, 1)
    bh, bw = alpha.shape
    core = alpha
    # the pocket in which the work is done: open at the top, its rim in its own shade, and what is behind is the ground
    yy, xx = np.mgrid[0:bh, 0:bw].astype(np.float32)
    first = int(np.argmax(core[:, bw // 2 - 4:bw // 2 + 5].mean(1) > .5))
    jx, jy, rx, ry = bw * .5, first + bh * .06, bw * .17, bh * .15
    d = np.hypot((xx - jx) / rx, (yy - jy) / ry)
    inside = np.clip((1.0 - d) / .07, 0, 1)[..., None]
    big *= 1 - .3 * (np.exp(-((d - 1.06) / .1) ** 2) * core)[..., None]
    alpha = alpha * (1 - inside[..., 0])                 # open: what is behind it is seen in it
    thick = cv2.morphologyEx((alpha > .4).astype(np.uint8), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17)))      # (a thin horn that the pocket left of its edge goes too)
    alpha = alpha * cv2.GaussianBlur(cv2.dilate(thick, np.ones((7, 7), np.uint8)).astype(np.float32), (0, 0), 1.5)
    # what lies round it, out of focus, as the ground of the near view
    gx0, gy0, gx1, gy1 = (int(v) for v in (max(0, cx - .16 * W), max(0, cy - .16 * H), min(W, cx + .16 * W), min(H, cy + .16 * H)))
    free = (cv2.dilate(m, np.ones((15, 15), np.uint8)) == 0).astype(np.float32)
    bare = image.astype(np.float32).copy()
    fill = cv2.GaussianBlur(part * free[..., None], (0, 0), r / 5) / np.maximum(cv2.GaussianBlur(free, (0, 0), r / 5), 1e-3)[..., None]
    bare[y0:y1, x0:x1] = bare[y0:y1, x0:x1] * free[..., None] + fill * (1 - free[..., None])
    back = cv2.GaussianBlur(cv2.resize(bare[gy0:gy1, gx0:gx1], (480, 270), interpolation=cv2.INTER_LINEAR), (0, 0), 16)
    back = back * .55 + back.reshape(-1, 3).mean(0) * .45
    yy, xx = np.mgrid[0:270, 0:480].astype(np.float32)
    back *= (1.0 - .42 * np.clip(np.hypot((xx - 240) / 285, (yy - 135) / 176), 0, 1.3) ** 2)[..., None]
    return {"chitra": np.dstack([big, alpha * 255]).astype(np.uint8), "peeche": np.clip(back, 0, 255).astype(np.uint8), "box": [round((x0 + a0) / W * 100, 2), round((y0 + b0) / H * 100, 2), round((a1 - a0) / W * 100, 2), round((b1 - b0) / H * 100, 2)],
            "jeb": [round((x0 + a0 + jx / z) / W * 100, 2), round((y0 + b0 + jy / z) / H * 100, 2), round(rx / z / W * 100, 2), round(ry / z / H * 100, 2)]}


def rang(path, poly: list) -> str:
    """The colour of the grains of a thing: its own, light enough to be seen on it."""
    try:
        import cv2
        import numpy as np
    except ImportError:
        return "#e8d9b0"
    image = cv2.imread(str(path))
    if image is None or len(poly) < 3:
        return "#e8d9b0"
    h, w = image.shape[:2]
    m = cv2.fillPoly(np.zeros((h, w), np.uint8), [np.round([(x / 100 * w, y / 100 * h) for x, y in poly]).astype(np.int32)], 1)
    if not m.any():
        return "#e8d9b0"
    lab = np.median(_lab(image)[m > 0], axis=0)
    lab[0] = min(97.0, lab[0] + (18 if lab[0] > 45 else 30))
    b, g, r = np.clip(cv2.cvtColor(np.float32([[lab]]), cv2.COLOR_LAB2BGR)[0, 0] * 255, 0, 255).astype(int)
    return f"#{r:02x}{g:02x}{b:02x}"
