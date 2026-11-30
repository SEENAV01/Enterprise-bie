"""A cut part that opens and closes by bending its own pixels (rule E2, Navin, 28 November 2026: "a part moves its own
pixels inside the picture: bend, close and open"; demo clips f3, c1 and b6 passed).

Before this, a part told to open or close moved as one stiff piece (the player's jaw pose: a small shift, turn and
scale of the whole cut). A real jaw, lid or catalytic lobe bends: the end joined to the machine stays, the free end
swings. This module looks at the cut part (its pixels): the part's long axis, the end nearest the point it closes onto
(``toward``, the free end) and the far end (the hinge). Each frame turns every pixel about the hinge by an angle that
grows smoothly from 0 at the hinge to the full angle at the free end, so the part bends rather than tilts. The frames run
from closed tight (-CLOSE degrees) through rest (0, the cut exactly as it was) to open (+OPEN degrees), on a canvas with
room around the part for the swing. The player shows the rest frame until an act moves it: open goes to the last frame,
tight (and grab) to the first, loose back to rest.

Needs numpy and Pillow only.
"""
from __future__ import annotations

import base64
import io
import math

OPEN = 18.0           # degrees the free end swings open
CLOSE = 9.0           # degrees it presses closed (tight, grab)
STEP = 3.0            # degrees between frames, so rest is a frame of its own
ROOM = 0.3            # share of the part's longer side added on every side, for the swing
LONG = 1.15           # a part whose long axis is less than this times its short one has no clear hinge: no bend


def _mask_axis(alpha):
    import numpy as np
    ys, xs = np.nonzero(alpha > 128)
    if len(xs) < 20:
        return None
    pts = np.stack([xs, ys], 1).astype(np.float64)
    centre = pts.mean(0)
    cov = np.cov((pts - centre).T)
    values, vectors = np.linalg.eigh(cov)
    if values[0] <= 0 or math.sqrt(values[1] / values[0]) < LONG:
        return None
    return centre, vectors[:, 1], pts


def _smooth(u):
    import numpy as np
    u = np.clip(u, 0.0, 1.0)
    return u * u * (3 - 2 * u)


def plan(image, toward_px) -> dict | None:
    """Where the part bends: hinge point, the axis from hinge to free end, its length and the turn's sign for opening
    (positive turns move the free end away from ``toward``). None when the part has no clear long axis."""
    import numpy as np
    rgba = np.asarray(image.convert("RGBA"), dtype=np.float32)
    found = _mask_axis(rgba[..., 3])
    if not found:
        return None
    centre, axis, pts = found
    proj = (pts - centre) @ axis
    T = np.asarray(toward_px, dtype=np.float64)
    if (T - centre) @ axis < 0:                      # the axis points from the hinge to the free end, nearest T
        axis, proj = -axis, -proj
    hinge = centre + axis * proj.min()
    length = float(proj.max() - proj.min())
    free = hinge + axis * length

    def turned(p, angle):
        c, s = math.cos(angle), math.sin(angle)
        d = p - hinge
        return hinge + np.array([c * d[0] - s * d[1], s * d[0] + c * d[1]])
    sign = 1.0 if np.linalg.norm(turned(free, 0.05) - T) > np.linalg.norm(turned(free, -0.05) - T) else -1.0
    return {"hinge": hinge, "axis": axis, "length": length, "sign": sign}


def bend_frames(image, toward_px, open_deg: float = OPEN, close_deg: float = CLOSE, step: float = STEP):
    """The bent frames side by side (RGBA strip), the number of frames, the rest frame's index and the room added on
    each side (pixels); None when the part has no clear hinge."""
    import numpy as np
    from PIL import Image
    image = image.convert("RGBA")
    where = plan(image, toward_px)
    if not where:
        return None
    rgba = np.asarray(image, dtype=np.float32)
    h, w = rgba.shape[:2]
    room = int(round(ROOM * max(w, h)))
    W, H = w + 2 * room, h + 2 * room
    angles = list(np.arange(-close_deg, open_deg + 1e-6, step))
    rest = int(round(close_deg / step))
    hinge = where["hinge"] + room
    axis, length, sign = where["axis"], max(1.0, where["length"]), where["sign"]
    gy, gx = np.mgrid[0:H, 0:W].astype(np.float64)
    strip = np.zeros((H, W * len(angles), 4), dtype=np.float32)
    for k, degrees in enumerate(angles):
        a = math.radians(degrees) * sign
        px, py = gx.copy(), gy.copy()
        for _ in range(3):                           # the source pixel of each output pixel (the turn depends on it)
            u = ((px - hinge[0]) * axis[0] + (py - hinge[1]) * axis[1]) / length
            t = -a * _smooth(u)
            c, s = np.cos(t), np.sin(t)
            dx, dy = gx - hinge[0], gy - hinge[1]
            px, py = hinge[0] + c * dx - s * dy, hinge[1] + s * dx + c * dy
        sx, sy = px - room, py - room
        x0, y0 = np.floor(sx).astype(int), np.floor(sy).astype(int)
        fx, fy = sx - x0, sy - y0
        frame = np.zeros((H, W, 4), dtype=np.float32)
        for oy, ox, wt in ((0, 0, (1 - fx) * (1 - fy)), (0, 1, fx * (1 - fy)), (1, 0, (1 - fx) * fy), (1, 1, fx * fy)):
            yy, xx = y0 + oy, x0 + ox
            ok = (yy >= 0) & (yy < h) & (xx >= 0) & (xx < w)
            sample = np.zeros((H, W, 4), dtype=np.float32)
            sample[ok] = rgba[yy[ok], xx[ok]]
            frame += sample * wt[..., None]
        strip[:, k * W:(k + 1) * W] = frame
    return Image.fromarray(np.clip(strip, 0, 255).astype(np.uint8), "RGBA"), len(angles), rest, room


def bend_layer(image, box: list, toward: list, scale: float = 1.0) -> dict | None:
    """What the player needs to bend a part: {n, rest, frames (a WEBP strip as a data URI), box (the frames' box in
    percent of the picture, the part's box with room around it)}; None when the part has no clear hinge, ``toward`` is
    missing, or numpy is not on this machine (the part keeps its stiff jaw)."""
    try:
        from PIL import Image
        if not isinstance(image, Image.Image):
            image = Image.open(image)
        image = image.convert("RGBA")
        if scale < 1:
            image = image.resize((max(1, round(image.width * scale)), max(1, round(image.height * scale))))
        if not (box and len(box) == 4 and toward and len(toward) == 2):
            return None
        bw, bh = float(box[2]) - float(box[0]), float(box[3]) - float(box[1])
        if bw <= 0 or bh <= 0:
            return None
        tx = (float(toward[0]) - float(box[0])) / bw * image.width
        ty = (float(toward[1]) - float(box[1])) / bh * image.height
        made = bend_frames(image, (tx, ty))
    except ImportError:
        return None
    if not made:
        return None
    strip, n, rest, room = made
    rx, ry = room / image.width * bw, room / image.height * bh
    buffer = io.BytesIO()
    strip.save(buffer, "WEBP", quality=85)
    return {"n": n, "rest": rest, "box": [round(float(box[0]) - rx, 3), round(float(box[1]) - ry, 3),
                                          round(float(box[2]) + rx, 3), round(float(box[3]) + ry, 3)],
            "frames": "data:image/webp;base64," + base64.b64encode(buffer.getvalue()).decode("ascii")}
