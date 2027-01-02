"""BIE's eyes (aankh): what a film picture holds, read by code, written once on the picture's card (padav 5, kadam 2).

Navin, 8 December 2026: first prove the code's eyes, with each picture's card made alongside ("Pehle aankh, card saath"),
the first shelf of the almaari. The film form (``chhaya_film``) already keeps words, marks and pins off faces, painted
things and the subtitle band when the picture's world map says where they are; until now only the AI's place step said
it, looking at every picture again on every run (5-20 minutes a run, and differently each time). Here code answers the
questions placement needs, from the pixels, in well under a second a picture:

- **faces**: every face, its box and its mouth (YuNet, OpenCV Zoo's face detector, MIT, a 232 KB ONNX file pinned by its
  sha256 in ``bie/brain/almaari/models/``), run through OpenCV's ``FaceDetectorYN`` (OpenCV, Apache-2.0, which BIE's
  studio machine already has);
- **busy and clear**: how much is drawn at each place (edges and colour change, numpy and Pillow only), and from it the
  clear places a big word, a small label or a mark can take without covering anything;
- **drawn**: whether a point of the picture has something drawn on it or is plain background (a pin on empty space, a
  sparkle on empty lumen).

A picture's **card** (``bie.picture-card/1``) holds what the eyes read and what the AI's place step said once (named
points, voices, cut parts, painted things), each field with its source, keyed by the picture's sha1, so a later film
using the same picture reads the card instead of asking again. ``world_from_card`` gives ``chhaya_film`` its world map
from a card. Every coordinate is a percent of the frame, x from the left, y from the top.

Kadam 3: ``lay`` puts the shelf's cards on a film run (``tools/vm_claude_film.py``, form "code"): a picture already on
the shelf is never asked about again, and a new picture gets its card for the shelf.
"""
from __future__ import annotations

import hashlib
import json
import math
import re
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

CARD = "bie.picture-card/1"
MODELS = Path(__file__).resolve().parent / "almaari" / "models"
YUNET = MODELS / "face_detection_yunet_2023mar.onnx"
YUNET_SHA256 = "8f2383e4dd3cfbb4553ea8718107fc0423210dc964f9f4280604804ed2552fa4"
YUNET_LICENCE = "MIT (opencv_zoo/models/face_detection_yunet, Copyright (c) 2020 Shiqi Yu)"
FACE_SCORE = 0.8                 # a face the eyes are sure of; below this, a reflection or a carved head may pass
GRID = (64, 36)                  # the busy map's cells across and down (16:9)
SIZES = {"big": (34.0, 12.0), "label": (16.0, 7.0), "mark": (8.0, 8.0)}   # a clear place's width and height, percent


def sha1_of(path: str | Path) -> str:
    return hashlib.sha1(Path(path).read_bytes()).hexdigest()


def load(path: str | Path) -> np.ndarray:
    """A picture as an RGB array."""
    return np.asarray(Image.open(path).convert("RGB"))


# ---- faces ------------------------------------------------------------------------------------------------------------

_DETECTOR = {}


def _detector():
    """OpenCV's YuNet face detector, or None when OpenCV or the pinned model is missing (the card then says so)."""
    if "d" in _DETECTOR:
        return _DETECTOR["d"]
    det = None
    try:
        import cv2                                                    # noqa: PLC0415 (optional: the studio has it)
        if YUNET.exists() and hashlib.sha256(YUNET.read_bytes()).hexdigest() == YUNET_SHA256:
            det = cv2.FaceDetectorYN.create(str(YUNET), "", (320, 320), 0.6, 0.3, 5000)
    except Exception:                                                 # noqa: BLE001 (no eyes for faces: say so)
        det = None
    _DETECTOR["d"] = det
    return det


def faces(rgb: np.ndarray, min_score: float = FACE_SCORE) -> list[dict] | None:
    """Every face the eyes are sure of: {"face": [x, y] (its middle), "box": [x0, y0, x1, y1], "mouth": [x, y],
    "w": width, "score": s}, largest first; None when the eyes cannot look for faces here."""
    det = _detector()
    if det is None:
        return None
    h, w = rgb.shape[:2]
    det.setInputSize((w, h))
    bgr = np.ascontiguousarray(rgb[:, :, ::-1])
    _, found = det.detect(bgr)
    out = []
    for row in [] if found is None else found:
        x, y, fw, fh = (float(v) for v in row[:4])
        score = float(row[-1])
        if score < min_score:
            continue
        mouth = ((row[10] + row[12]) / 2, (row[11] + row[13]) / 2)   # the two mouth corners YuNet marks
        out.append({"face": [round((x + fw / 2) / w * 100, 1), round((y + fh / 2) / h * 100, 1)],
                    "box": [round(x / w * 100, 1), round(y / h * 100, 1), round((x + fw) / w * 100, 1), round((y + fh) / h * 100, 1)],
                    "mouth": [round(float(mouth[0]) / w * 100, 1), round(float(mouth[1]) / h * 100, 1)],
                    "w": round(fw / w * 100, 1), "score": round(score, 2)})
    return sorted(out, key=lambda f: -f["w"])


def person_box(f: dict) -> list:
    """Where a person stands, from their face: a little wider than the face each side, from its top to about six face
    heights below (or the frame's foot)."""
    x0, y0, x1, y1 = f["box"]
    fw, fh = x1 - x0, y1 - y0
    return [max(0.0, x0 - 1.2 * fw), max(0.0, y0 - 0.3 * fh), min(100.0, x1 + 1.2 * fw), min(100.0, y1 + 6 * fh)]


# ---- busy and clear ---------------------------------------------------------------------------------------------------

def busy_map(rgb: np.ndarray) -> np.ndarray:
    """How much is drawn in each cell of a 64 x 36 grid, 0 (plain) to 1 (as busy as the picture gets): the strength of
    edges plus the spread of colour, smoothed a little so a lone hair line does not make a wall."""
    small = Image.fromarray(rgb).resize((GRID[0] * 4, GRID[1] * 4), Image.BILINEAR)
    grey = np.asarray(small.convert("L"), dtype=np.float32) / 255.0
    edges = np.asarray(small.convert("L").filter(ImageFilter.FIND_EDGES), dtype=np.float32) / 255.0
    lab = np.asarray(small, dtype=np.float32) / 255.0
    cells = lambda a: a.reshape(GRID[1], 4, GRID[0], 4, *a.shape[2:]).swapaxes(1, 2).reshape(GRID[1], GRID[0], 16, *a.shape[2:])
    edge = cells(edges).mean(axis=2)
    spread = cells(lab).std(axis=2).mean(axis=-1) + cells(grey).std(axis=2)
    raw = edge * 2.0 + spread
    pad = np.pad(raw, 1, mode="edge")                               # a light 3 x 3 smoothing
    raw = (pad[1:-1, 1:-1] * 4 + pad[:-2, 1:-1] + pad[2:, 1:-1] + pad[1:-1, :-2] + pad[1:-1, 2:]) / 8.0
    top = float(np.percentile(raw, 98)) or 1.0
    return np.clip(raw / top, 0.0, 1.0)


def drawn(busy: np.ndarray, x: float, y: float, r: float = 3.0, level: float = 0.18) -> bool:
    """Whether something is drawn at a point (the busiest cell within r percent of it), or only plain background."""
    cx, cy = x / 100 * GRID[0], y / 100 * GRID[1]
    rx, ry = max(1, int(r / 100 * GRID[0])), max(1, int(r / 100 * GRID[1] * 16 / 9))
    patch = busy[max(0, int(cy) - ry):int(cy) + ry + 1, max(0, int(cx) - rx):int(cx) + rx + 1]
    return bool(patch.size) and float(patch.max()) >= level


def clear_places(busy: np.ndarray, kind: str = "big", n: int = 4, keep_off: list | None = None,
                 band: float = 82.0) -> list[dict]:
    """The calmest places of a size for a big word, a label or a mark: {"at": [x, y], "box": [...], "busy": b}, calmest
    first, not overlapping each other, above the subtitle band and off the boxes in ``keep_off`` (faces)."""
    bw, bh = SIZES[kind]
    cw, ch = max(1, round(bw / 100 * GRID[0])), max(1, round(bh / 100 * GRID[1]))
    pad = np.pad(busy, ((1, 0), (1, 0)))
    sums = pad.cumsum(0).cumsum(1)
    rows = []
    max_y = int(band / 100 * GRID[1]) - ch
    for j in range(0, max(1, max_y + 1)):
        for i in range(0, GRID[0] - cw + 1):
            total = sums[j + ch, i + cw] - sums[j, i + cw] - sums[j + ch, i] + sums[j, i]
            peak = float(busy[j:j + ch, i:i + cw].max())
            rows.append((float(total) / (cw * ch) + 0.5 * peak, i, j))
    rows.sort()
    out = []
    for score, i, j in rows:
        box = [i / GRID[0] * 100, j / GRID[1] * 100, (i + cw) / GRID[0] * 100, (j + ch) / GRID[1] * 100]
        if any(box[0] < b[2] and b[0] < box[2] and box[1] < b[3] and b[1] < box[3] for b in [o["box"] for o in out] + (keep_off or [])):
            continue
        out.append({"at": [round((box[0] + box[2]) / 2, 1), round((box[1] + box[3]) / 2, 1)],
                    "box": [round(v, 1) for v in box], "busy": round(score, 3)})
        if len(out) >= n:
            break
    return out


# ---- the card ---------------------------------------------------------------------------------------------------------

# ---- areas (aankh 2) --------------------------------------------------------------------------------------------------
# Navin, 9 December 2026, on job k7 (11.6.3b, 3 of 10): "outer membrane inner membrane ka theek se na pata hona h plus
# inke beech mein h plus jama hote theek se nhi rakhe gaye hain". The code knew each named place only as one point, so
# four of five H⁺ that "gathered in the intermembrane space" stopped outside its thin golden band, a ring stood on the
# balloon's knot, and water split on the stroma side of PS II. A place in these pictures is a field of one colour (the
# film's ``look`` gives every region its own: lumen gold, matrix rose, stroma ivory), so its whole area is found by
# growing from its named point over the pixels of the same colour (OpenCV's flood fill in Lab, the colour range fixed to
# the point's own colour). A grow that runs over the picture's edges is the background, and one smaller than a sliver
# is a thing, not a place: neither is an area. SAM 2 on the studio machine (``picture_parts``) is the road for objects
# that are not one colour (a person, a balloon with its knot).

AREA_WIDTH = 640                  # the picture is read at this width (an area's outline needs no more)
AREA_TOLERANCES = (10, 14, 18, 22, 26)
AREA_MIN = 0.004                  # under 0.4 % of the picture: a thing or a sliver, not a place
AREA_MAX = 0.45                   # over 45 %, or holding three corners: the background
# kadam 10 (job k8): an area grows over its own colour; light and shade may change its lightness a lot, its colour only a
# little. With one tolerance for both, the bucket's blue water grew over the grey metal, the handle and the floor's
# shadow (L4, L6: its light ran out of the bucket to the frame's edges)
AREA_HUE = 10
AREAS_V = 5                       # the eyes' area rules a card's areas were made by; an older card's are made again
# the outline of an area (Claude's demo v2 of 11.6.3b, 9 December 2026: the balloon's outline came out jagged, its shine
# and shade left out of the grow, and a long outline was cut at 80 points): holes filled, bays narrower than AREA_CLOSE of
# the width closed, a nearly round field drawn as its hull, and the outline simplified, never cut
AREA_CLOSE = 0.01
AREA_ROUND = 0.92                 # a field filling this share of its hull is drawn as the hull (a balloon, a cell)
AREA_POINTS = 80
# job k13 (11.6.3b, against Claude's demo v2: Navin, "gubbare ki jhilli clear white outline hai A mein"): the balloon's
# inside stopped where its pink skin thickens by the knot and at the bottom, so its hull ran flat across the top and the
# bottom and the skin's white line was a squashed octagon. A round field whose hull an ellipse follows closely (on
# average within AREA_ELLIPSE of the width, nowhere further than four times that) is drawn as that ellipse
AREA_ELLIPSE = 0.012
ELLIPSE_POINTS = 40
ELLIPSE_OWN = 0.05                # ... and within this share of its own smaller radius on average (3x at most)
# aankh 3 (job k14, 11.6.3b): in the textured cutaways the grow over one colour finds fragments. The thylakoid's lumen came
# out as a jagged strip half its height (its H⁺ crowded in a line), "ETS ka pehla protein" grew over all four proteins and
# the membrane, the mitochondrion's matrix over a few cristae. SAM 2.1 (``picture_parts.Sam2Cutter``, the same tiny model
# that cuts moving parts, on the CPU, read only from the machine's own copy) cuts the named place from its point. Its cut
# is taken where the grow found nothing and SAM is sure, or where the grow is ragged and SAM's cut is clearly more whole
# (solidity: a field's area against its hull's). A flat field (the balloon's inside) keeps the grow; where SAM cannot run
# (no torch, no model, the CI runners) the eyes are as before.
SAM_SURE = 0.85                   # SAM's own score to take its cut where the grow found nothing
SAM_LEAST = 0.6                   # ... and to take it over a ragged grow
SAM_MIN = 0.001                   # a protein or a carrier is a place too (Fd, PC: 0.3 % of the picture)
RAGGED = 0.85                     # a grow less solid than this is ragged
MORE_WHOLE = 0.1                  # SAM's cut must be this much more solid than the ragged grow
RIM = 0.25                        # a SAM cut covering more of the frame's rim than this is the ground


DIBBA_SA = 0.6                  # a cut out of a box has a box of its own that is this much the same (their overlap over their union)
DIBBA_BHARA = (0.35, 0.96)      # and fills so much of it: a chain of beads fills less, a piece of plain ground all


def _point(value) -> list | None:
    """A named place's single point, or None for a place the map names with several points (ETS's four proteins)."""
    if isinstance(value, (list, tuple)) and len(value) == 2 and all(isinstance(v, (int, float)) for v in value):
        return [float(value[0]), float(value[1])]
    if isinstance(value, (list, tuple)) and len(value) == 1:
        return _point(value[0])
    return None


def _outline(mask: np.ndarray, w: int, as_it_is: bool = False):
    """The outline of one grown field as an OpenCV contour of at most AREA_POINTS points, or None. ``as_it_is``: a body cut out whole keeps its own bumps; it is not drawn as the round
    thing it is near to (job bi2-h: a ring stood round a protein, and off it)."""
    import cv2
    m = mask.astype(np.uint8)
    found, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not found:
        return None
    c = max(found, key=cv2.contourArea)
    solid = np.zeros_like(m)
    cv2.drawContours(solid, [c], -1, 1, thickness=cv2.FILLED)          # its holes (a shine, a shade) are its own
    k = max(3, int(round(AREA_CLOSE * w)) | 1)
    solid = cv2.morphologyEx(solid, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)))
    found, _ = cv2.findContours(solid, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not found:
        return None
    c = max(found, key=cv2.contourArea)
    hull = cv2.convexHull(c)
    if cv2.contourArea(hull) > 0 and cv2.contourArea(c) / cv2.contourArea(hull) >= AREA_ROUND and not as_it_is:
        c = hull
        hx, hy = hull[:, 0, 0], hull[:, 0, 1]
        cut_by_frame = hx.min() <= 1 or hy.min() <= 1 or hx.max() >= m.shape[1] - 2 or hy.max() >= m.shape[0] - 2
        oval = None if cut_by_frame else _ellipse(c, w)     # a field the frame cuts is not a whole round thing
        if oval is not None:
            return oval
    eps = 0.004 * cv2.arcLength(c, True)
    out = cv2.approxPolyDP(c, eps, True)
    while len(out) > AREA_POINTS:
        eps *= 1.4
        out = cv2.approxPolyDP(c, eps, True)
    return out if len(out) >= 3 else None


def _ellipse(hull, w: int):
    """A round field's hull as an ellipse of ELLIPSE_POINTS points (an OpenCV contour), when the ellipse fits the hull's
    outline closely; None otherwise (a rounded box, a lens with a point)."""
    import cv2
    pts = hull.reshape(-1, 2).astype(np.float64)
    if len(pts) < 5:
        return None
    # the hull's points are few and uneven (none along a flat stretch): fit and judge on its outline walked every pixel
    walk = []
    for i in range(len(pts)):
        a, b = pts[i - 1], pts[i]
        n = max(1, int(np.ceil(np.hypot(*(b - a)))))
        walk.extend(a + (b - a) * (k / n) for k in range(n))
    walk = np.array(walk, np.float32)
    try:
        (cx, cy), (ew, eh), ang = cv2.fitEllipse(walk)
    except cv2.error:
        return None
    a, b = ew / 2, eh / 2
    if min(a, b) <= 2:
        return None
    t = np.radians(ang)
    dx, dy = walk[:, 0] - cx, walk[:, 1] - cy
    xr, yr = dx * np.cos(t) + dy * np.sin(t), -dx * np.sin(t) + dy * np.cos(t)
    off = np.abs(np.sqrt((xr / a) ** 2 + (yr / b) ** 2) - 1) * np.sqrt(a * b)
    if off.mean() > AREA_ELLIPSE * w or off.max() > 4 * AREA_ELLIPSE * w:
        return None
    # ... and closely for its own size: a short straight band is no ellipse (job k14, PS II's membrane at the frame's
    # edge was drawn as one running out of the picture); the balloon's inside is within 2 % of its radius on average
    if off.mean() > ELLIPSE_OWN * min(a, b) or off.max() > 3 * ELLIPSE_OWN * min(a, b):
        return None
    ring = [[cx + a * np.cos(s) * np.cos(t) - b * np.sin(s) * np.sin(t),
             cy + a * np.cos(s) * np.sin(t) + b * np.sin(s) * np.cos(t)]
            for s in np.linspace(0, 2 * np.pi, ELLIPSE_POINTS, endpoint=False)]
    return np.array([[[round(float(x)), round(float(y))]] for x, y in ring], np.int32)


_SAM = []


def sam_cutter():
    """BIE's SAM 2.1 cutter on this machine, made once, or None where it cannot run (no torch or transformers, no copy
    of the model on the machine, or BIE_SAM=0). It never downloads."""
    import os
    if os.environ.get("BIE_SAM", "1") == "0":
        return None
    if not _SAM:
        try:
            from bie.brain import picture_parts
            _SAM.append(picture_parts.Sam2Cutter(local_only=True))
        except Exception:
            _SAM.append(None)
    return _SAM[0]


def solidity(mask: np.ndarray) -> float:
    """How whole a field is: its biggest piece's area against that piece's hull (1 for a disc, low for a ragged one)."""
    import cv2
    found, _ = cv2.findContours(mask.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not found:
        return 0.0
    c = max(found, key=cv2.contourArea)
    hull = cv2.contourArea(cv2.convexHull(c))
    return float(cv2.contourArea(c) / hull) if hull > 0 else 0.0


def sam_or_grow(grown, cut, score: float):
    """Which field stands for a named place: the grow over its colour, or SAM's cut from its point (``None`` for either
    when there is none), and the word for the one taken ("grow", "sam" or "")."""
    def sound(m, least):
        if m is None:
            return False
        corners = int(m[0, 0]) + int(m[0, -1]) + int(m[-1, 0]) + int(m[-1, -1])
        return least <= m.mean() <= AREA_MAX and corners < 3

    def ground(m):
        # SAM cuts the plain ground the picture stands on as cleanly as a place: a cut along much of the frame's rim is
        # that ground (job k14's mitochondrion: the map's "Bahari membrane" point fell on it), whatever the map named
        rim = np.concatenate([m[0, :], m[-1, :], m[:, 0], m[:, -1]])
        return float(rim.mean()) > RIM

    good_grow = sound(grown, AREA_MIN)
    good_cut = sound(cut, SAM_MIN) and score >= SAM_LEAST and not ground(cut)
    if good_cut and not good_grow and score >= SAM_SURE:
        return cut, "sam"
    if good_cut and good_grow and cut.mean() >= AREA_MIN:     # over a grow, never a speck of it (a lipid head)
        whole_grow = solidity(grown)
        if whole_grow < RAGGED and solidity(cut) >= whole_grow + MORE_WHOLE:
            return cut, "sam"
    return (grown, "grow") if good_grow else (None, "")


def dibbe_se(small: np.ndarray, box, mask=None):
    """A thing's field from the box round it (percent of the frame), a little widened: what outside the box is like is known, so what is not like it inside is the thing (OpenCV's GrabCut). For a large
    body of many shades, of which a point tells only one (job bi2-g's PS II, green with a yellow light on it). ``mask``: a cut made some other way, held to the same test: it fills
    its box as a thing does, and reaches to its sides. None when it is no such thing (a chain of beads, a plain ground)."""
    import cv2
    h, w = small.shape[:2]
    x0, y0, x1, y1 = (float(v) for v in box)
    a, b, c, d = (int(round(v)) for v in (x0 * w / 100, y0 * h / 100, x1 * w / 100, y1 * h / 100))
    if c - a < 8 or d - b < 8 or (c - a) * (d - b) > 0.6 * w * h:
        return None
    if mask is None:
        more = lambda v, k: int(round(v * k))
        l, t, r, u = max(0, a - more(c - a, 0.06)), max(0, b - more(d - b, 0.06)), min(w, c + more(c - a, 0.06)), min(h, d + more(d - b, 0.06))
        pad = more(max(c - a, d - b), 0.4)
        X0, Y0, X1, Y1 = max(0, l - pad), max(0, t - pad), min(w, r + pad), min(h, u + pad)
        seed = np.full((h, w), cv2.GC_BGD, np.uint8)
        seed[t:u, l:r] = cv2.GC_PR_FGD
        cv2.ellipse(seed, ((a + c) // 2, (b + d) // 2), (max(2, (c - a) // 5), max(2, (d - b) // 5)), 0, 0, 360, int(cv2.GC_FGD), -1)
        part, back, front = seed[Y0:Y1, X0:X1].copy(), np.zeros((1, 65)), np.zeros((1, 65))
        try:
            cv2.setRNGSeed(1)
            cv2.grabCut(np.ascontiguousarray(small[Y0:Y1, X0:X1]), part, None, back, front, 5, cv2.GC_INIT_WITH_MASK)
        except cv2.error:
            return None
        got = ((part == cv2.GC_FGD) | (part == cv2.GC_PR_FGD)).astype(np.uint8)
        got = cv2.morphologyEx(cv2.morphologyEx(got, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)), cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
        mask = np.zeros((h, w), bool)
        mask[Y0:Y1, X0:X1] = got > 0
    n, marks, stats, _ = cv2.connectedComponentsWithStats(np.asarray(mask, np.uint8), connectivity=4)
    if n < 2:
        return None
    k = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
    px, py, pw, ph, area = (int(v) for v in stats[k])
    over = max(0, min(px + pw, c) - max(px, a)) * max(0, min(py + ph, d) - max(py, b))
    if over / (pw * ph + (c - a) * (d - b) - over) < DIBBA_SA or not DIBBA_BHARA[0] <= area / ((c - a) * (d - b)) <= DIBBA_BHARA[1]:
        return None
    return marks == k


def dibbe_ke(world: dict, hate=()) -> dict:
    """{name: {"box", "inside", "outside"}} of the named things whose box and points the look gave (``parts``): of two guard cells a point tells only one (11.10.4 b, lines 14, 15 and 23). ``hate``: names that stand elsewhere now."""
    return {str(p["name"]): {k: p.get(k) or [] for k in ("box", "inside", "outside")} for p in world.get("parts") or []
            if p.get("name") and p["name"] not in hate and len(p.get("box") or []) == 4 and len(p.get("inside") or []) >= 2}


def _sach_dibba(mask: np.ndarray, want: dict) -> bool:
    """The cut holds the points that are known to be in the thing and keeps off those known not to be: a field that runs between three bodies that stand apart is none of them."""
    h, w = mask.shape[:2]
    share = lambda pts: sum(bool(mask[min(h - 1, int(y / 100 * h)), min(w - 1, int(x / 100 * w))]) for x, y in pts) / max(1, len(pts))
    return share(want["inside"]) >= .75 and share(want["outside"]) <= .2


def haalat_ke(found: dict, pehli: dict, hate=()) -> dict:
    """The outlines of a later state without those that have run over: what stands where it stood and was so large is not half as large again (a shut pore was lit as the cell beside it)."""
    size = lambda a: (a["box"][2] - a["box"][0], a["box"][3] - a["box"][1])
    over = lambda n: n not in hate and n in pehli and any(x > 1.6 * y + 3 for x, y in zip(size(found[n]), size(pehli[n])))
    return {n: a for n, a in found.items() if not over(n)}


def _ek_dibba(mask: np.ndarray, box) -> float:
    """How far a field's own box and the box given for its thing (percent of the frame) are the same: their overlap over their union."""
    ys, xs = np.where(mask)
    if not len(xs):
        return 0.0
    h, w = mask.shape[:2]
    a, b = (xs.min() * 100 / w, ys.min() * 100 / h, (xs.max() + 1) * 100 / w, (ys.max() + 1) * 100 / h), [float(v) for v in box]
    over = max(0.0, min(a[2], b[2]) - max(a[0], b[0])) * max(0.0, min(a[3], b[3]) - max(a[1], b[1]))
    return over / ((a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - over)


def areas(rgb: np.ndarray, at: dict, cutter=None, dibbe: dict | None = None) -> dict:
    """Each named place's area in a picture: {name: {"poly": [[x, y], ...], "box": [x0, y0, x1, y1], "share": percent,
    "by": "grow" | "sam"}}, in percent of the frame; a place that is neither a field of its own colour nor a sure cut has
    none. Empty when OpenCV is missing. ``cutter``: a SAM cutter (``look``, ``mask``); by default BIE's, where it runs.
    ``dibbe``: {name: [x0, y0, x1, y1]}, the box round a thing where the look gave one: what a point alone did not find whole is
    cut out of its box ("dibba")."""
    try:
        import cv2
    except ImportError:
        return {}
    h0, w0 = rgb.shape[:2]
    w, h = AREA_WIDTH, max(1, round(h0 * AREA_WIDTH / w0))
    small = cv2.resize(np.ascontiguousarray(rgb), (w, h), interpolation=cv2.INTER_AREA)
    lab = cv2.cvtColor(cv2.GaussianBlur(small, (5, 5), 0), cv2.COLOR_RGB2Lab)
    sam = cutter if cutter is not None else sam_cutter()
    if sam is not None:
        try:
            sam.look(Image.fromarray(np.ascontiguousarray(rgb)))
        except Exception:
            sam = None
    out: dict = {}
    for name, value in (at or {}).items():
        p = _point(value)
        if p is None:
            continue
        x, y = min(w - 1, max(0, int(p[0] / 100 * w))), min(h - 1, max(0, int(p[1] / 100 * h)))
        best = None
        for tol in AREA_TOLERANCES:
            mask = np.zeros((h + 2, w + 2), np.uint8)
            near = (tol, min(tol, AREA_HUE), min(tol, AREA_HUE))
            cv2.floodFill(lab.copy(), mask, (x, y), 0, near, near,
                          4 | cv2.FLOODFILL_MASK_ONLY | cv2.FLOODFILL_FIXED_RANGE | (255 << 8))
            m = mask[1:-1, 1:-1] > 0
            corners = int(m[0, 0]) + int(m[0, -1]) + int(m[-1, 0]) + int(m[-1, -1])
            if m.mean() > AREA_MAX or corners >= 3:      # the plain ground the picture stands on
                break
            best = m
        cut, score = None, 0.0
        if sam is not None:
            try:
                full, score = sam.mask([p], [], None)
                cut = cv2.resize(np.asarray(full, np.uint8), (w, h), interpolation=cv2.INTER_NEAREST) > 0
            except Exception:
                cut = None
        best, by = sam_or_grow(best, cut, score)
        box = (dibbe or {}).get(name)
        want = box if isinstance(box, dict) else None
        box = want["box"] if want else box
        if want and sam is not None and (best is None or _ek_dibba(best, box) < DIBBA_SA):      # asked of SAM by the box alone, and taken only when it holds what is known of the thing
            try:
                full, score = sam.mask([p], [], list(box))
                whole = dibbe_se(small, box, cv2.resize(np.asarray(full, np.uint8), (w, h), interpolation=cv2.INTER_NEAREST) > 0) if score >= SAM_LEAST else None
            except Exception:
                whole = None
            if whole is not None and _sach_dibba(whole, want):
                best, by = whole, "dibba"
        box = None if want else box
        if box and (best is None or by == "grow" and best.mean() < 0.62 * (box[2] - box[0]) * (box[3] - box[1]) / 1e4 or by == "sam" and _ek_dibba(best, box) < DIBBA_SA):      # a field, or a cut, that is only a part of the thing (job bi3-e: the head of an ATP synthase, without its stalk and ring)
            whole = None
            if sam is not None:
                try:
                    full, score = sam.mask([p], [], list(box))
                    whole = dibbe_se(small, box, cv2.resize(np.asarray(full, np.uint8), (w, h), interpolation=cv2.INTER_NEAREST) > 0) if score >= SAM_LEAST else None
                except Exception:
                    whole = None
            whole = dibbe_se(small, box) if whole is None else whole
            if whole is not None:
                best, by = whole, "dibba"
        if best is None:
            continue
        c = _outline(best, w, by == "dibba" or by == "sam" and bool(box))       # a thing with a box of its own that was cut out whole keeps its own edge too (jobs bi2-i, bi3-f: a ring round PS I)
        if c is None:
            continue
        poly = [[round(float(q[0][0]) / w * 100, 1), round(float(q[0][1]) / h * 100, 1)] for q in c]
        xs, ys = [q[0] for q in poly], [q[1] for q in poly]
        out[name] = {"poly": poly, "box": [min(xs), min(ys), max(xs), max(ys)], "share": round(float(best.mean()) * 100, 1),
                     "by": by}
    return out


def _bhara(poly) -> float:
    """How much of its own hull a place fills; 1 where it is not there at all."""
    import cv2
    q = np.float32(poly or [])
    return 1.0 if len(q) < 3 else float(cv2.contourArea(q) / (cv2.contourArea(cv2.convexHull(q)) or 1))


def raah_dekho(maps: dict, folder: str | Path) -> dict:
    """The maps with what stands where in the pictures half-way of a change ("raah_at": {picture: {"areas"}}). Nobody is asked about those: they were drawn between two states whose places are known, with everything else
    standing where it stood, so a thing in them is what looks like it does in the one or the other, in the room that it has in the two together. The three pictures are cut as one (GrabCut, its colours learnt from the two that
    are known). A place that is not found so is left out."""
    try:
        import cv2
    except ImportError:
        return maps
    from . import ek_zameen
    folder, w, h = Path(folder), 480, 270
    grid = lambda name: cv2.resize(np.ascontiguousarray(load(folder / f"{name}.png")), (w, h), interpolation=cv2.INTER_AREA)
    fill = lambda poly: cv2.fillPoly(np.zeros((h, w), np.uint8), [np.round([(x / 100 * w, y / 100 * h) for x, y in poly]).astype(np.int32)], 1) if len(poly or []) >= 3 else np.zeros((h, w), np.uint8)
    spread = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))
    for world in (maps.get("worlds") or {}).values():
        known = {str(world.get("picture") or ""): world.get("areas") or {}, **{str(k): (v or {}).get("areas") or {} for k, v in (world.get("haalat_at") or {}).items()}}
        for pair, halves in (world.get("haalat_raah") or {}).items():
            one, _, two = str(pair).partition("|")
            if one not in known or two not in known:
                continue
            for half in halves if isinstance(halves, list) else [halves]:
                if half in (world.get("raah_at") or {}):
                    continue
                try:
                    strip = np.vstack([grid(one), grid(half), grid(two)])
                    a, b, c = (cv2.GaussianBlur(cv2.cvtColor(x, cv2.COLOR_RGB2Lab).astype(np.float32), (0, 0), 2) for x in (strip[:h], strip[h:2 * h], strip[2 * h:]))
                    from_one, from_two = (cv2.GaussianBlur(np.linalg.norm(b - x, axis=2), (0, 0), 3) for x in (a, c))      # it is drawn there as in the one, or as in the other already
                except OSError:
                    continue
                new_one, new_two = (ek_zameen.badla(cv2.cvtColor(x, cv2.COLOR_RGB2BGR), cv2.cvtColor(strip[h:2 * h], cv2.COLOR_RGB2BGR), 1) for x in (strip[:h], strip[2 * h:]))
                found = {}
                for name in dict.fromkeys([*known[one], *known[two]]):
                    was, will = (fill((known[p].get(name) or {}).get("poly")) for p in (one, two))
                    room = cv2.dilate(was | will, spread)
                    sure = cv2.erode(was & will, spread)
                    if not room.any() or room.mean() > .7:
                        continue
                    like = np.where(from_one < from_two, was, will)
                    clear = (np.minimum(from_one, from_two) < 3) & (np.maximum(from_one, from_two) > 7) & (was != will)
                    if was.any():                     # where it stood, and the ground that will be there is not seen yet: it is the thing, also where the wall shines through it; but not what has another colour than it (the light round a flame)
                        mine = np.median(a[was > 0], axis=0)
                        still = (was > will) & (new_one > 0) & (new_two > 0) & (np.linalg.norm(b - mine, axis=2) < 34)
                        gone = (was > will) & (new_two == 0)
                        like, clear = np.where(still, 1, np.where(gone, 0, like)), clear | still | gone
                    middle = np.where(clear, np.where(like > 0, cv2.GC_FGD, cv2.GC_BGD), np.where(like > 0, cv2.GC_PR_FGD, cv2.GC_PR_BGD))
                    part = np.vstack([np.where(was > 0, cv2.GC_FGD, cv2.GC_BGD), np.where(sure > 0, cv2.GC_FGD, np.where(room > 0, middle, cv2.GC_BGD)),
                                      np.where(will > 0, cv2.GC_FGD, cv2.GC_BGD)]).astype(np.uint8)
                    try:
                        cv2.setRNGSeed(1)
                        cv2.grabCut(strip, part, None, np.zeros((1, 65)), np.zeros((1, 65)), 4, cv2.GC_INIT_WITH_MASK)
                    except cv2.error:
                        continue
                    got = (np.isin(part[h:2 * h], (cv2.GC_FGD, cv2.GC_PR_FGD))).astype(np.uint8)
                    thick = max(3, min(13, int(cv2.distanceTransform(got, cv2.DIST_L2, 3).max())))      # what hangs on it by less than half its own breadth (a flame on a candle) is another thing
                    got = cv2.morphologyEx(cv2.morphologyEx(got, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (thick, thick))), cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
                    n, marks, stats, _ = cv2.connectedComponentsWithStats(got, connectivity=4)
                    if n < 2:
                        continue
                    got = marks == 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
                    c = _outline(got, w, True)
                    if c is not None and min(_bhara((known[p].get(name) or {}).get("poly")) for p in (one, two)) > .93:      # whole and plain at both ends, so on the way too: a corner that the wall shines through is not wanting
                        c = cv2.convexHull(c)
                        got = cv2.drawContours(np.zeros((h, w), np.uint8), [c], -1, 1, cv2.FILLED) > 0
                    if c is None or got.mean() > 1.3 * max(was.mean(), will.mean()):
                        continue
                    poly = [[round(float(q[0][0]) / w * 100, 1), round(float(q[0][1]) / h * 100, 1)] for q in c]
                    xs, ys = [q[0] for q in poly], [q[1] for q in poly]
                    found[name] = {"poly": poly, "box": [min(xs), min(ys), max(xs), max(ys)], "share": round(float(got.mean()) * 100, 1), "by": "beech"}
                if found:
                    world.setdefault("raah_at", {})[half] = {"areas": found}
    return maps


ZAMEEN_LEAST, ZAMEEN_PAAS = 0.006, 2.5      # a piece of the ground is at least so much of the picture, and lies so near (percent) to a body that stands in it


def zameen(rgb: np.ndarray, found: dict, naam: str) -> list:
    """The other pieces of the ground ``naam`` (a fluid that lies all round the bodies in it): the outlines, in percent, of what has its colour, lies against
    a body and belongs to nothing else. A ring of bodies cuts the ground it stands in into pieces, and a field is grown from one point: of the stroma round the
    Calvin cycle only the upper arc was found, and the enzyme at the foot of the ring was said not to touch the stroma it lies in (job bi7-g, 31 December 2026).
    [] when the ground itself was not found, or OpenCV is missing."""
    try:
        import cv2
    except ImportError:
        return []
    if not (found.get(naam) or {}).get("poly"):
        return []
    h0, w0 = rgb.shape[:2]
    w, h = AREA_WIDTH, max(1, round(h0 * AREA_WIDTH / w0))
    lab = cv2.cvtColor(cv2.GaussianBlur(cv2.resize(np.ascontiguousarray(rgb), (w, h), interpolation=cv2.INTER_AREA), (5, 5), 0), cv2.COLOR_RGB2Lab).astype(np.int16)

    def bhara(poly, more: int = 0) -> np.ndarray:
        m = np.zeros((h, w), np.uint8)
        pts = np.array([[round(x / 100 * w), round(y / 100 * h)] for x, y in poly], np.int32)
        cv2.fillPoly(m, [pts], 1)
        return cv2.dilate(m, np.ones((more, more), np.uint8)) if more else m
    bodies = [bhara(a["poly"]) for n, a in found.items() if n != naam and a.get("poly")]
    others = np.clip(sum(bodies, np.zeros((h, w), np.uint8)), 0, 1).astype(np.uint8)
    mine = bhara(found[naam]["poly"]) & (1 - cv2.dilate(others, np.ones((5, 5), np.uint8)))
    if mine.sum() < 50:
        return []
    mid = np.median(lab[mine > 0], axis=0)
    spread = np.maximum(np.percentile(np.abs(lab[mine > 0] - mid), 90, axis=0), 5)
    like = (np.abs(lab - mid) <= np.array([max(22, 2 * spread[0]), AREA_HUE, AREA_HUE])).all(axis=2).astype(np.uint8) & (1 - others) & (1 - bhara(found[naam]["poly"], 3))
    like = cv2.morphologyEx(like, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, marks, stats, _ = cv2.connectedComponentsWithStats(like, connectivity=4)
    near = cv2.dilate(others, np.ones((2 * round(ZAMEEN_PAAS / 100 * w) + 1,) * 2, np.uint8))
    out = []
    for i in range(1, n):
        piece = marks == i
        if stats[i, cv2.CC_STAT_AREA] < ZAMEEN_LEAST * w * h or not (piece & (near > 0)).any():
            continue
        c = _outline(piece, w, True)
        if c is not None:
            out.append([[round(float(q[0][0]) / w * 100, 1), round(float(q[0][1]) / h * 100, 1)] for q in c])
    return out


# ---- wheels (aankh 3) -------------------------------------------------------------------------------------------------
# Navin on job b2 (10 December 2026): "turbine nhi ghumta". The dam's map named the turbine but cut nothing, and the
# eyes' area for it was only the hub; a later run asked the AI's place step again for a part to cut, and with it came a
# whole new film (job b3; Navin, 11 December: "Maine original mein bas teen changes karne ko bola tha"). A face-on wheel
# is a round thing: its hub and its rim are rings around one centre, so code finds it from the pixels and the film's
# own map keeps everything else.

WHEEL = re.compile(r"(?i)\b(turbine|pahiya|chakki|wheel|pankha|rotor)\b")   # the words chhaya_film.Shadow.WHEEL turns
WHEEL_ON_FLOW = 10.0             # percent: a named wheel this near the map's flow is one the flow turns (spin_wheels)
WHEEL_WINDOW = 0.12              # the centre is looked for this far around the named point (share of the width)
WHEEL_RING = 0.6                 # share of a ring's length that must be edge for the ring to count
WHEEL_HUB = 2.0                  # a rim is at least this many times its hub's radius
WHEEL_RIM = 1.2                  # rings this close to the outermost are one rim (blade tips inside a casing)
WHEEL_ANGLES = 120


def _ring_cover(gx: np.ndarray, gy: np.ndarray, cx: float, cy: float, radii: np.ndarray) -> np.ndarray:
    """For each radius, the share of the ring around (cx, cy) that is a strong edge across the ring (a circle's edge
    crosses every ray from its centre; a blade or a pipe's edge runs along some rays and crosses few)."""
    h, w = gx.shape
    a = np.linspace(0, 2 * np.pi, WHEEL_ANGLES, endpoint=False)
    ca, sa = np.cos(a)[:, None], np.sin(a)[:, None]
    xs, ys = cx + radii[None, :] * ca, cy + radii[None, :] * sa
    inside = (xs >= 0) & (xs < w) & (ys >= 0) & (ys < h)
    xi, yi = np.clip(xs.round().astype(int), 0, w - 1), np.clip(ys.round().astype(int), 0, h - 1)
    across = np.abs(gx[yi, xi] * ca + gy[yi, xi] * sa)
    across[~inside] = 0
    across = np.maximum(across, np.maximum(np.roll(across, 1, axis=1), np.roll(across, -1, axis=1)))
    strong = np.percentile(across[inside], 80) if inside.any() else 1.0
    return ((across > strong) & inside).sum(0) / WHEEL_ANGLES


def wheel(rgb: np.ndarray, at) -> dict | None:
    """A face-on wheel around a named point (x, y in percent), or None: {"centre": [x, y] percent, "r": rim radius in
    pixels, "hub": hub radius in pixels, "box": the rim's box in percent, "rings": [[radius, share], ...]}. The centre is
    where the picture's edges point (each strong edge votes along its gradient, as Hough's circle centres), near the
    point; the wheel is two rings around it, a hub and a rim at least twice as wide, each mostly edge; the rim is the
    innermost of the outer rings (blade tips inside a casing: what turns is the blades)."""
    p = _point(at)
    if p is None:
        return None
    h, w = rgb.shape[:2]
    g = rgb.astype(float).mean(axis=2) if rgb.ndim == 3 else rgb.astype(float)
    gy, gx = np.gradient(g)
    cx0, cy0 = p[0] / 100 * w, p[1] / 100 * h
    rmin, rmax = max(6.0, 0.006 * w), 0.22 * h
    win = WHEEL_WINDOW * w
    x0, x1 = int(max(0, cx0 - win - rmax)), int(min(w, cx0 + win + rmax))
    y0, y1 = int(max(0, cy0 - win - rmax)), int(min(h, cy0 + win + rmax))
    if x1 - x0 < 8 or y1 - y0 < 8:
        return None
    sx, sy = gx[y0:y1, x0:x1], gy[y0:y1, x0:x1]
    mag = np.hypot(sx, sy)
    rows, cols = np.nonzero(mag > max(np.percentile(mag, 90), 1e-6))
    ux, uy = sx[rows, cols] / mag[rows, cols], sy[rows, cols] / mag[rows, cols]
    votes = np.zeros((y1 - y0, x1 - x0))
    for r in np.arange(rmin, rmax, 2.0):
        for sign in (1, -1):
            vx, vy = (cols + sign * r * ux).round().astype(int), (rows + sign * r * uy).round().astype(int)
            ok = (vx >= 0) & (vx < x1 - x0) & (vy >= 0) & (vy < y1 - y0)
            np.add.at(votes, (vy[ok], vx[ok]), 1)
    k5 = np.ones(5) / 5
    votes = np.apply_along_axis(lambda v: np.convolve(v, k5, mode="same"), 0, votes)
    votes = np.apply_along_axis(lambda v: np.convolve(v, k5, mode="same"), 1, votes)
    yy, xx = np.mgrid[y0:y1, x0:x1]
    votes = np.where((np.abs(xx - cx0) <= win) & (np.abs(yy - cy0) <= win), votes, 0)
    vy0, vx0 = divmod(int(np.argmax(votes)), votes.shape[1])
    radii = np.arange(rmin, rmax, 1.0)
    best = None
    for dx in np.arange(-4.5, 4.6, 1.5):              # the vote's centre, set to the pixel where the rings are sharpest
        for dy in np.arange(-4.5, 4.6, 1.5):
            cx, cy = x0 + vx0 + dx, y0 + vy0 + dy
            cover = _ring_cover(gx, gy, cx, cy, radii)
            if best is None or cover.max() > best[0]:
                best = (float(cover.max()), cx, cy, cover)
    _, cx, cy, cover = best
    rings = [i for i in range(1, len(cover) - 1)
             if cover[i] >= WHEEL_RING and cover[i] >= cover[i - 1] and cover[i] >= cover[i + 1]]
    if len(rings) < 2:
        return None
    outer = radii[rings[-1]]
    rim = float(min(radii[i] for i in rings if radii[i] >= outer / WHEEL_RIM))
    hubs = [float(radii[i]) for i in rings if radii[i] * WHEEL_HUB <= rim]
    if not hubs or math.hypot(cx - cx0, cy - cy0) > rim:
        return None                                    # no hub inside the rim, or the named point is not on this wheel
    r = rim + 1.5                                      # the blade tips' last pixel
    cx, cy = float(cx), float(cy)
    return {"centre": [round(cx / w * 100, 2), round(cy / h * 100, 2)], "r": round(r, 1), "hub": round(max(hubs), 1),
            "box": [round((cx - r) / w * 100, 2), round((cy - r) / h * 100, 2), round((cx + r) / w * 100, 2),
                    round((cy + r) / h * 100, 2)],
            "rings": [[round(float(radii[i]), 1), round(float(cover[i]), 2)] for i in rings]}


def wheel_part(name: str, found: dict, size) -> dict:
    """The map part for a wheel the eyes found: cut as a disc (``disc``: the cutter takes the box's inscribed circle,
    not SAM's guess), with points on its hub and blades inside and just past its rim outside, for any cutter that
    reads points."""
    w, h = size
    cx, cy = found["centre"][0] / 100 * w, found["centre"][1] / 100 * h
    r = float(found["r"])

    def pct(x, y):
        return [round(min(max(x, 0), w - 1) / w * 100, 2), round(min(max(y, 0), h - 1) / h * 100, 2)]
    turns = [k * math.pi / 2 + math.pi / 4 for k in range(4)]
    return {"id": re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-") or "wheel", "name": name, "seen": "front",
            "looks": "the wheel the eyes found: its hub and rim, face-on", "box": found["box"], "disc": True,
            "inside": [found["centre"]] + [pct(cx + 0.6 * r * math.cos(a), cy + 0.6 * r * math.sin(a)) for a in turns],
            "outside": [pct(cx + 1.25 * r * math.cos(a), cy + 1.25 * r * math.sin(a)) for a in turns], "by": "aankh"}


def wheels(world: dict, rgb: np.ndarray) -> tuple[list, list]:
    """The parts a world's map lacks for the wheels its flow runs past (a named point that is a wheel, near the flow,
    with no part of its name), found by the eyes; and what was looked for and not found."""
    have = {re.sub(r"\s+", " ", str(p.get(k) or "").strip().lower()) for p in world.get("parts") or [] for k in ("id", "name")}
    road = [q for q in ((world.get("flow") or {}).get("points") or []) if _point(q)]
    added, missed = [], []
    for name, v in (world.get("at") or {}).items():
        p = _point(v)
        key = re.sub(r"\s+", " ", str(name).strip().lower())
        if not p or not WHEEL.search(str(name)) or key in have or \
                not any(math.hypot(q[0] - p[0], q[1] - p[1]) <= WHEEL_ON_FLOW for q in road):
            continue
        have.add(key)
        found = wheel(rgb, p)
        if found:
            added.append(wheel_part(str(name), found, (rgb.shape[1], rgb.shape[0])))
        else:
            missed.append(str(name))
    return added, missed


def look(path: str | Path) -> dict:
    """What the eyes read in a picture: faces (or None when they cannot look for faces), clear places for each size,
    and the busy map (for ``drawn``)."""
    rgb = load(path)
    found = faces(rgb)
    busy = busy_map(rgb)
    # a person is more than a face: the clear places keep off each face and the body under it (a plain sweater looks
    # calm to the eyes, but a word on a man's chest is a fault: job cf5r's review, the bubble on his chest)
    keep = [person_box(f) for f in found or []]
    return {"size": [int(rgb.shape[1]), int(rgb.shape[0])], "faces": found,
            "clear": {k: clear_places(busy, k, keep_off=keep) for k in SIZES}, "busy": busy}


def card(path: str | Path, picture_id: str = "", world_name: str = "", world: dict | None = None,
         prompt: str = "") -> dict:
    """A picture's card: what the eyes read (faces, clear places) and what the AI's place step said once (named points,
    roads, cut parts, painted things, voices), each field with its source."""
    seen = look(path)
    world = world or {}
    people = []
    for f in seen["faces"] or []:
        # a face the AI also named keeps the AI's voice for it: whose voice a face speaks in is said once, by the AI
        near = min((p for p in world.get("people") or [] if p.get("face")),
                   key=lambda p: math.hypot(p["face"][0] - f["face"][0], p["face"][1] - f["face"][1]), default=None)
        voice = near.get("voice") if near and math.hypot(near["face"][0] - f["face"][0], near["face"][1] - f["face"][1]) < 6 else ""
        people.append({"face": f["face"], "box": f["box"], "mouth": f["mouth"], "voice": voice or "", "score": f["score"],
                       "seen": "aankh"})
    for p in world.get("people") or []:
        # a person the AI named whom the eyes cannot see as a face (a head from behind, a face in shadow) stays
        if p.get("face") and not any(math.hypot(q["face"][0] - p["face"][0], q["face"][1] - p["face"][1]) < 6 for q in people):
            people.append({"face": p["face"], "mouth": p.get("mouth") or [p["face"][0], p["face"][1] + 5],
                           "voice": p.get("voice") or "", "seen": "ai-place"})
    source = {"faces": "aankh" if seen["faces"] is not None else "none", "clear": "aankh"}
    naksha = {"people": people if seen["faces"] is not None else list(world.get("people") or []),
              "clear": seen["clear"]}
    for key in ("at", "paths", "flow", "parts", "painted", "boxes", "levels", "type", "turned"):
        if world.get(key) not in (None, [], {}):
            naksha[key] = world[key]
            source[key] = "ai-place"
    if seen["faces"] is None and world.get("people"):
        source["faces"] = "ai-place"
    found = areas(load(path), world.get("at") or {}, dibbe=dibbe_ke(world))        # aankh 2: each named place's whole area, from the pixels
    if found:
        naksha["areas"], source["areas"] = found, "aankh"
        naksha["areas_v"] = AREAS_V
    return {"schema": CARD, "id": sha1_of(path), "picture": picture_id or Path(path).stem, "world": world_name,
            "size": seen["size"], "prompt": prompt, "naksha": naksha, "source": source,
            "used_in": [], "verdicts": []}


def with_fresh_areas(c: dict, path: str | Path, at: dict | None = None) -> dict:
    """A card made by older eyes (no ``areas_v`` or an older one) with its areas made again by today's (a second or
    two); everything else on it stays as it was. The card on the shelf is not changed."""
    naksha = dict(c.get("naksha") or {})
    if naksha.get("areas_v") == AREAS_V:
        return c
    fresh = areas(load(path), {**(naksha.get("at") or {}), **(at or {})})
    if not fresh:
        return c
    return dict(c, naksha=dict(naksha, areas=fresh, areas_v=AREAS_V), source=dict(c.get("source") or {}, areas="aankh"))


def world_from_card(c: dict) -> dict:
    """The world map ``chhaya_film`` reads, from a card: the card's named points, roads and parts, every face the eyes
    found (with its mouth and the voice the AI gave it), and the clear places for big words."""
    n = c.get("naksha") or {}
    world = {k: v for k, v in n.items() if k not in ("people", "clear")}
    # left to right, as a world map lists its people (the middle one is the middle of the picture)
    world["people"] = [{"face": p["face"], "mouth": p.get("mouth") or [p["face"][0], p["face"][1] + 5],
                        **({"voice": p["voice"]} if p.get("voice") else {})}
                       for p in sorted(n.get("people") or [], key=lambda p: p["face"][0])]
    world["clear"] = [q["at"] for q in (n.get("clear") or {}).get("big") or []]
    world["picture"] = c.get("picture")
    return world


def union_world(worlds: list[dict]) -> dict:
    """What every run's AI said once about one picture's world, the first run's word first: named points and other
    fields filled from the later runs where the first left them out, every person any of them named."""
    out: dict = {}
    for w in worlds:
        for key, value in (w or {}).items():
            if key == "at":
                out["at"] = {**value, **out.get("at", {})}
            elif key == "people":
                have = out.setdefault("people", [])
                for p in value or []:
                    near = next((q for q in have if p.get("face") and q.get("face")
                                 and math.hypot(q["face"][0] - p["face"][0], q["face"][1] - p["face"][1]) < 6), None)
                    if near is None:
                        have.append(dict(p))
                    elif not near.get("voice") and p.get("voice"):
                        near["voice"] = p["voice"]
            elif key not in out or out[key] in (None, [], {}):
                out[key] = value
    return out


def apply_cards(maps: dict, cards: dict) -> dict:
    """A run's world maps with each picture's card laid on: the run's own named points and roads stay, what the card
    knows fills what the run left out (painted things, cut parts, levels), and the people and clear places are the
    card's (every face the eyes found, with the voices the AI gave once)."""
    out = json.loads(json.dumps(maps))
    by_picture = {c.get("picture"): c for c in cards.values()} if not isinstance(cards, list) else {c["picture"]: c for c in cards}
    for name, w in (out.get("worlds") or {}).items():
        c = by_picture.get(w.get("picture"))
        if not c:
            continue
        laid = world_from_card(c)
        for key in ("painted", "parts", "levels", "boxes", "flow", "voice"):
            if not w.get(key) and laid.get(key):
                w[key] = laid[key]
        w["people"], w["clear"] = laid["people"], laid["clear"]
        if laid.get("areas"):                     # the eyes' areas, for the run's own named points where they match
            w["areas"] = {k: v for k, v in laid["areas"].items() if k in (w.get("at") or {})} or laid["areas"]
    return out


# ---- the almaari's picture shelf, laid on a film run (padav 5, kadam 3) ------------------------------------------------

SHELF = Path(__file__).resolve().parent / "almaari" / "chitra"
JPEG_QUALITY = 92                # how a film run publishes its pictures (tools/vm_claude_film.py, publish)
IDS = "pictures-sha1.json"       # a resumed run's record: each taken-back picture's published JPEG and its PNG


def jpeg_bytes(png: str | Path) -> bytes:
    """A picture as the film run publishes it (RGB JPEG, quality 92); its sha1 is the picture's id on its card."""
    import io
    buf = io.BytesIO()
    Image.open(png).convert("RGB").save(buf, "JPEG", quality=JPEG_QUALITY)
    return buf.getvalue()


def picture_ids(work: str | Path) -> dict:
    """Each picture of a run's work folder (``pictures/<stem>.png``) with its id: the sha1 of the JPEG it was taken
    back from while the picture is unchanged (a resumed run), else of the JPEG it will be published as."""
    work = Path(work)
    kept = json.loads((work / IDS).read_text(encoding="utf-8")) if (work / IDS).exists() else {}
    out = {}
    for png in sorted((work / "pictures").glob("*.png")):
        was = kept.get(png.stem) or {}
        if was.get("jpg") and was.get("png") == sha1_of(png):
            out[png.stem] = was["jpg"]
        else:
            out[png.stem] = hashlib.sha1(jpeg_bytes(png)).hexdigest()
    return out


def shelf(folder: str | Path = SHELF) -> dict:
    """Every picture card on the almaari's shelf, by id."""
    out = {}
    for f in sorted(Path(folder).glob("**/*.json")):
        try:
            c = json.loads(f.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if isinstance(c, dict) and c.get("schema") == CARD and c.get("id"):
            out.setdefault(c["id"], c)
    return out


def world_pictures(work: str | Path) -> dict:
    """Each world of a run with the picture its first shot is drawn on (shots.json and pictures.json's shots)."""
    work = Path(work)
    try:
        shots = json.loads((work / "shots.json").read_text(encoding="utf-8"))
        drawn = json.loads((work / "pictures.json").read_text(encoding="utf-8")).get("shots") or {}
    except (OSError, ValueError, AttributeError):
        return {}
    out = {}
    for shot in shots if isinstance(shots, list) else []:
        if isinstance(shot, dict) and not shot.get("same_as") and drawn.get(shot.get("id")):
            out.setdefault(str(shot.get("world") or ""), str(drawn[shot["id"]]))
    return out


def lay(work: str | Path, folder: str | Path = SHELF) -> dict:
    """The almaari laid on a film run's maps (kadam 3): a picture whose card is on the shelf brings its card (no AI asked
    about it again; a world the place step left out is the card's world); a picture with no card gets one now, the eyes'
    faces and clear places with what this run's place step said, written to ``cards/`` to be put on the shelf. The AI's
    own maps are kept as ``maps-ai.json``; ``maps.json`` becomes the laid maps; ``eyes.json`` says what came from where."""
    work = Path(work)
    maps = json.loads((work / "maps.json").read_text(encoding="utf-8")) if (work / "maps.json").exists() else {}
    if maps.get("cards") and (work / "maps-ai.json").exists():       # already laid once: lay again on the AI's own
        base = json.loads((work / "maps-ai.json").read_text(encoding="utf-8"))
    else:
        base = maps or {"schema": "bie.world-map/1", "worlds": {}}
        (work / "maps-ai.json").write_text(json.dumps(base, ensure_ascii=False, indent=1), encoding="utf-8")
    ids, on_shelf = picture_ids(work), shelf(folder)
    if (work / "kept-cards").is_dir():                 # a continued film's own cards (vm_claude_film.take_back)
        kept = shelf(work / "kept-cards")
        on_shelf = {**on_shelf, **kept}                # the film's own card wins: it is what the passed film used
        report_kept = sorted(c.get("picture") or k for k, c in kept.items())
    else:
        report_kept = []
    try:
        prompts = {str(p.get("id")): str(p.get("prompt") or "") for p in
                   json.loads((work / "pictures.json").read_text(encoding="utf-8")).get("pictures") or []}
    except (OSError, ValueError, AttributeError):
        prompts = {}
    worlds = {name: dict(w) for name, w in (base.get("worlds") or {}).items() if isinstance(w, dict)}
    report = {"almaari": [], "new": [], "filled": [], "missing": []}
    if report_kept:
        report["kept"] = report_kept
    for name, pid in world_pictures(work).items():
        card_of = on_shelf.get(ids.get(pid))
        if name and name not in worlds and card_of:
            worlds[name] = world_from_card(dict(card_of, picture=pid))
            report["filled"].append(name)
    used, said = {}, {}
    for name, w in worlds.items():
        pid = str(w.get("picture") or "")
        png = work / "pictures" / f"{pid}.png"
        if not pid or not png.exists():
            report["missing"].append(name)
            continue
        c = on_shelf.get(ids.get(pid))
        if c:
            report["almaari"].append(pid)
            said[pid] = {"id": c["id"], "from": "almaari"}
            if (c.get("naksha") or {}).get("areas_v") != AREAS_V:
                c = with_fresh_areas(c, png, w.get("at") or {})
                report.setdefault("areas_again", []).append(pid)
        else:
            c = card(png, pid, name, w, prompt=prompts.get(pid) or prompts.get(pid.rsplit("-", 1)[0], ""))
            c["id"], c["file"] = ids[pid], f"pictures/{pid}.jpg"
            (work / "cards").mkdir(exist_ok=True)
            (work / "cards" / f"{pid}.json").write_text(json.dumps(c, ensure_ascii=False, indent=1) + "\n",
                                                        encoding="utf-8")
            report["new"].append(pid)
            said[pid] = {"id": c["id"], "from": "aankh"}
        used[pid] = dict(c, picture=pid)
    laid = apply_cards(dict(base, worlds=worlds), used)
    laid["cards"] = said
    for name, w in (laid.get("worlds") or {}).items():   # aankh 3: the wheels the flow turns, found and cut by code
        png = work / "pictures" / f"{w.get('picture')}.png"
        if not png.exists() or not WHEEL.search(" ".join(map(str, w.get("at") or {}))):
            continue
        added, missed = wheels(w, load(png))
        if added:
            w["parts"] = list(w.get("parts") or []) + added
            report.setdefault("wheels", []).extend({"world": name, "part": p["id"], "box": p["box"]} for p in added)
        if missed:
            report.setdefault("wheels_not_found", []).extend({"world": name, "name": m} for m in missed)
    for name, w in (laid.get("worlds") or {}).items():   # a picture's other states (bie/brain/chitra_haalat.py): a leaf that hangs has its outline where it hangs
        for stem, row in (w.get("haalat_at") or {}).items():
            png = work / "pictures" / f"{stem}.png"
            if png.exists() and w.get("at"):
                row["areas"] = haalat_ke(areas(load(png), {**w["at"], **(row.get("at") or {})}, dibbe=dibbe_ke(w, row.get("at") or {})), w.get("areas") or {}, row.get("at") or {})
                report.setdefault("haalat", []).append(stem)
    (work / "maps.json").write_text(json.dumps(laid, ensure_ascii=False, indent=1), encoding="utf-8")
    report["faces_by_eyes"] = _detector() is not None
    report["sam"] = _SAM[0] is not None if _SAM else sam_cutter() is not None     # whether SAM cut any area this run
    (work / "eyes.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    return report


def main(argv=None) -> int:
    """python -m bie.brain.aankh PICTURE...: print each picture's faces and clear places.
    python -m bie.brain.aankh cards PICTURES_DIR OUT_DIR SOURCE MAPS.json [MAPS.json ...]: write a card for every picture
    a world of the maps names (the first maps' word first), SOURCE saying where the pictures are kept.
    python -m bie.brain.aankh lay WORK: the almaari's cards laid on a film run's work folder (``lay``)."""
    import sys
    args = list(sys.argv[1:] if argv is None else argv)
    if args[:1] == ["lay"]:
        print(json.dumps(lay(args[1], *args[2:3]), ensure_ascii=False))
        return 0
    if args[:1] == ["cards"]:
        pics, out, source, *map_files = args[1:]
        worlds = [json.loads(Path(m).read_text(encoding="utf-8")).get("worlds") or {} for m in map_files]
        Path(out).mkdir(parents=True, exist_ok=True)
        done = 0
        for name in worlds[0]:
            pid = worlds[0][name].get("picture")
            path = Path(pics) / f"{pid}.jpg"
            if not pid or not path.exists():
                continue
            c = card(path, pid, name, union_world([w.get(name) or {} for w in worlds]))
            c["file"] = f"{source}/{pid}.jpg"
            (Path(out) / f"{pid}.json").write_text(json.dumps(c, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            done += 1
        print(json.dumps({"cards": done, "out": out}))
        return 0
    for p in args:
        seen = look(p)
        print(json.dumps({"picture": Path(p).name, "faces": [f["face"] for f in seen["faces"] or []],
                          "clear_big": [q["at"] for q in seen["clear"]["big"]]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
    import istemal                       # what ran, for BIE's istemal register, when a VM job started the eyes
    raise SystemExit(istemal.traced(main))
