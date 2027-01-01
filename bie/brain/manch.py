"""Manch: a photo-look stage where things move by code (Navin, 25 December 2026, 20:32: "Photo jaisa look chahiye jisme
cheejen code se chale"; 19:15, on 2.1's four films he failed: things cut out of a photo and slid stood still when the cut
failed, and the 3D world looked like a toy).

A shot on the manch has three layers:
- the plate: a real-looking photograph of the place with nothing that moves in it (the tracks, the fields), drawn once by
  Codex from a prompt written here;
- the movers: each moving thing drawn whole and alone by Codex (an engine, a coach), cut from its plain white ground
  here, and put together to its true length (a 260 m train is an engine and as many coaches as fit);
- the marks: arrows, the number line, the clock and the x-t graph, drawn by code.
Every mover's place at every frame comes from the heading's gati model (``bie.brain.saancha.gati``), so the picture, the
arrows, the graph and the narration's numbers agree (Astra's research note of 25 December: "ek hi gati model se usi pal
ki jaankari").
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

NO_TEXT = "No text, no letters, no numbers, no logos, no signs anywhere, no captions, no watermark."
PHOTO = "Real photograph, natural colours, documentary quality, everything sharp, soft morning daylight from the left."

# the places a manch knows; each plate is a side view so that a thing moving along the track moves straight across
PLATES = {
    # the scale is asked in metres (25 December 2026: asked "from a field", Codex drew one track from 10 m away, its
    # sleepers a hand apart, too near for a 260 m train; trains drawn on it would have looked like toys)
    "rail2": ("16:9 wide " + PHOTO + " A straight double railway line crossing flat farmland in North India, seen from "
              "the side from about 120 metres away across a field, from a slightly raised viewpoint: the frame shows "
              "about 150 metres of track from left to right. Two separate parallel tracks (four rails) run perfectly "
              "straight and level from the left edge to the right edge, as thin lines on a pale grey ballast bed: the near "
              "track at about 66 percent of the height from the top, the far track just behind it at about 61 percent. "
              "Single sleepers are too small to make out. Green wheat fields fill the bottom third in front of the line, "
              "flat fields with a few trees and electric poles beyond it, a wide pale blue sky above. The tracks are "
              "empty: no train, no people, no animals. " + NO_TEXT),
    # a place where things go up and down: the height is the line of x (2.4's ball from a building, a falling stone)
    "imarat": ("16:9 wide " + PHOTO + " The side of a plain six-storey concrete building in an Indian town, about 25 metres "
               "tall, standing in the left third of the picture, its flat roof edge clear against the sky, seen from about 70 "
               "metres away, level, so the frame shows about 55 metres from the ground to the top: the ground (a plain open "
               "dusty plot) along the bottom tenth, the building rising from it, and a wide empty pale blue sky above and to "
               "the right of it for the upper half of the picture. No people, no birds, no vehicles. " + NO_TEXT),
    "sadak": ("16:9 wide " + PHOTO + " A straight two-lane road crossing flat farmland in North India, seen from the side "
              "from about 60 metres away across a field, from a slightly raised viewpoint: the frame shows about 80 metres "
              "of road from left to right. The grey asphalt road runs perfectly straight and level from the left edge to "
              "the right edge, with a thin white line along its middle, its near edge at about 66 percent of the height "
              "from the top and its far edge at about 60 percent. Green fields in front of it fill the bottom third, flat "
              "fields with a few trees and electric poles beyond it, a wide pale blue sky above. The road is empty: no "
              "vehicle, no people, no animals. " + NO_TEXT),
    # an open place in which things are thrown, and a table on which they slide, roll and hit: worlds that forces move (1 January 2027)
    "maidan": ("16:9 wide " + PHOTO + " An open village playground in North India, seen exactly from the side from about 60 metres away, level: "
               "the frame shows about 80 metres from left to right. The ground is flat, bare, pale brown packed earth, perfectly level; "
               "its far edge is one straight horizontal line from the left edge to the right edge at about 66 percent of the height from "
               "the top, and the same plain earth fills the whole part below it. Beyond it a thin low line of distant green trees, and above "
               "it a wide, empty, clear blue sky that fills the upper 60 percent of the picture. No people, no animals, no goal posts, no "
               "buildings, no vehicles. " + NO_TEXT),
    "mez": ("16:9 wide " + PHOTO + " A long plain wooden table in a quiet Indian school laboratory, seen exactly from the side with the eye at the "
            "height of its top: the table runs from the left edge of the picture to the right edge, and its top is one perfectly straight, "
            "level, horizontal edge at about 66 percent of the height from the top, smooth light wood, nothing standing on it; below the edge only the "
            "table's own plain wooden front. The frame shows about 3 metres of the table. Behind it, far back and quite out of focus, a plain pale "
            "green wall that fills all of the picture above the table. No people, no objects, no equipment. " + NO_TEXT),
}

# how many metres across each plate shows (asked so in its prompt): the player draws a plate larger for a nearer look
PLATE_SPAN_M = {"rail2": 150.0, "sadak": 80.0, "imarat": 55.0, "maidan": 80.0, "mez": 3.0}   # imarat: metres from the ground line up

# the plate each place is drawn on, and the picture of each fixed thing a place has (a bridge is the farmland's track with
# the bridge's own spans standing from its start to its end)
# how far down such an open place's picture its ground (the table's top) begins: height 0 of the field that stands on it
TAL_PAR = {"maidan": 0.66, "mez": 0.66}
JAGAH_PLATE = {"rail2": "rail2", "pul": "rail2", "sadak": "sadak", "imarat": "imarat", "maidan": "maidan", "mez": "mez"}
JAGAH_FIXTURES = {"pul": {"pul": "pul-span"}}
SPAN_M = 50.0                    # the length of the one span a fixture's picture shows (asked so in its prompt)

# fixed things that stand on the line of x at their own place (a bridge from 0 to 400 m): drawn alone, cut, and repeated
# span by span to their length, so the place they stand is the model's, not the picture's
FIXTURES = {
    "pul-span": ("Photorealistic side elevation of ONE span of a steel through-truss railway bridge in India, grey steel, "
                 "seen exactly from the side and perfectly level, the span about 50 metres long filling the width of the "
                 "picture: the straight track deck along the bottom chord, the triangular truss above it, two concrete "
                 "piers under its two ends standing in a calm brown river, the water surface running straight across the "
                 "whole bottom of the picture. Everything above and beside the bridge is plain pure white: no sky, no "
                 "banks, no trees, no train, no people. " + NO_TEXT),
}

# the things that move, each alone on white, side view, facing right, so code can cut it and join copies end to end
MOVERS = {
    "engine-red": ("Photorealistic side elevation of a modern Indian electric locomotive painted red with a cream band, "
                   "seen exactly from the side, perfectly level, facing right with its driver's cab at the right end, the "
                   "whole body, bogies and wheels in view, a pantograph folded on the roof. Alone on a plain pure white "
                   "background, no rails, no ground, no shadow, nothing else in the picture. " + NO_TEXT),
    "coach-red": ("Photorealistic side elevation of an Indian Railways passenger coach painted red with a cream band, a row "
                  "of windows and a door near each end, seen exactly from the side, perfectly level, the whole coach, "
                  "bogies and wheels in view. Alone on a plain pure white background, no rails, no ground, no shadow, "
                  "nothing else in the picture. " + NO_TEXT),
    "cab-yellow": ("Photorealistic side elevation of an Indian suburban electric train's leading car painted yellow with a "
                   "maroon band, seen exactly from the side, perfectly level, facing right with the driver's cab at the "
                   "right end, the whole car, bogies and wheels in view. Alone on a plain pure white background, no rails, "
                   "no ground, no shadow, nothing else in the picture. " + NO_TEXT),
    "car-yellow": ("Photorealistic side elevation of a middle car of an Indian suburban electric train painted yellow with a "
                   "maroon band and a row of windows and two sliding doors, seen exactly from the side, perfectly level, "
                   "the whole car, bogies and wheels in view, no cab at either end. Alone on a plain pure white "
                   "background, no rails, no ground, no shadow, nothing else in the picture. " + NO_TEXT),
    "car-red": ("Photorealistic side elevation of a small red hatchback car, seen exactly from the side, perfectly level, "
                "facing right, the whole car and its four wheels' two visible wheels in view. Alone on a plain pure white "
                "background, no road, no ground, no shadow, nothing else in the picture. " + NO_TEXT),
    "car-blue": ("Photorealistic side elevation of a blue sedan car, seen exactly from the side, perfectly level, facing "
                 "right, the whole car and its two visible wheels in view. Alone on a plain pure white background, no road, "
                 "no ground, no shadow, nothing else in the picture. " + NO_TEXT),
    "bus-yellow": ("Photorealistic side elevation of an Indian city bus painted yellow with a green band, a row of windows "
                   "and two doors, seen exactly from the side, perfectly level, facing right, the whole bus and its wheels "
                   "in view. Alone on a plain pure white background, no road, no ground, no shadow, nothing else in the "
                   "picture. " + NO_TEXT),
    "cycle-green": ("Photorealistic side view of a young man in a green shirt riding an ordinary black bicycle, seen exactly "
                    "from the side, perfectly level, going right, the whole rider and both wheels in view. Alone on a plain "
                    "pure white background, no road, no ground, no shadow, nothing else in the picture. " + NO_TEXT),
    "ball-red": ("Photorealistic red cricket ball with its white stitched seam, seen from the side, sharp, alone on a plain "
                 "pure white background, no shadow, nothing else in the picture. " + NO_TEXT),
    # nothing white on a thing drawn on white (job manch-walker-a, 26 December 2026: the cut took the white kurta's
    # shoulder for the ground)
    "walker": ("Photorealistic side view of a young Indian man in a maroon shirt and dark grey trousers walking, seen exactly from the "
               "side, perfectly level, going right, mid-stride, the whole figure from head to shoes in view. Alone on a plain "
               "pure white background, no ground, no shadow, nothing else in the picture. " + NO_TEXT),
    "engine-blue": ("Photorealistic side elevation of a modern Indian electric locomotive painted blue with a white band, "
                    "seen exactly from the side, perfectly level, facing right with its driver's cab at the right end, the "
                    "whole body, bogies and wheels in view, a pantograph folded on the roof. Alone on a plain pure white "
                    "background, no rails, no ground, no shadow, nothing else in the picture. " + NO_TEXT),
    "coach-blue": ("Photorealistic side elevation of an Indian Railways passenger coach painted blue with a white band, a "
                   "row of windows and a door near each end, seen exactly from the side, perfectly level, the whole coach, "
                   "bogies and wheels in view. Alone on a plain pure white background, no rails, no ground, no shadow, "
                   "nothing else in the picture. " + NO_TEXT),
}


SHELF = Path(__file__).resolve().parent / "manch_chitra"      # the places and movers that are drawn already (tools/manch_rakho.py)


def rakha(pid: str, prompt: str) -> Path | None:
    """The kept picture of a place or a mover, when it was asked with the very words that are asked now and is the file on record; None: it has to be drawn."""
    try:
        said = json.loads((SHELF / "kahan_se.json").read_text(encoding="utf-8")).get(str(pid)) or {}
        path = SHELF / f"{pid}.webp"
        return path if said.get("prompt") == prompt and hashlib.sha256(path.read_bytes()).hexdigest() == said.get("sha256") else None
    except (OSError, ValueError):
        return None


def prompts(ids) -> dict:
    """A bie.image-prompts/1 file for the plates and movers named (ids "plate-rail2", "engine-red", ...)."""
    out = []
    for i in ids:
        text = PLATES[i[len("plate-"):]] if i.startswith("plate-") else FIXTURES.get(i) or MOVERS[i]
        out.append({"id": i, "prompt": text})
    return {"schema": "bie.image-prompts/1", "version": "2026-12-25.manch", "prompts": out}


# ---- cutting a mover from its plain ground ------------------------------------------------------------------------------
def _label(mask):
    """The 4-connected regions of a mask as (labels, count), like scipy.ndimage.label. Without scipy (the canonical
    gate's machine has none, 26 December 2026) each region is filled from its first pixel by Pillow's flood fill, which
    runs in C (a first try, letting each pixel take its neighbours' smallest label until none changed, took 43 s on one
    Codex engine picture)."""
    import numpy as np
    try:
        from scipy import ndimage
        return ndimage.label(mask)
    except ImportError:
        pass
    from PIL import Image, ImageDraw
    h, w = mask.shape
    out = np.zeros((h, w), np.int32)
    left = mask.copy()
    count = 0
    canvas = Image.fromarray(np.where(mask, 255, 0).astype(np.uint8), "L").copy()   # a copy: a fill on the array's own
    # image changes nothing (Pillow 13)
    while left.any():
        y, x = divmod(int(np.argmax(left)), w)
        ImageDraw.floodfill(canvas, (x, y), 128, thresh=0)      # this region only: 255 joined to (x, y) becomes 128
        got = np.asarray(canvas) == 128
        count += 1
        out[got] = count
        left &= ~got
        canvas.paste(0, mask=Image.fromarray((got * 255).astype(np.uint8), "L"))
    return out, count


def cut(image, box=None, tol: float = 28.0, feather: float = 1.2, strict: float = 6.0, shut_in: float = 0.03):
    """The mover alone, as RGBA: the ground is the colour of the picture's border (white, or a studio grey), and every
    pixel near that colour and joined to the border becomes clear; the edge is softened by ``feather`` pixels. ``box``
    (left, top, right, bottom) crops first. A thing's own white parts (a window, a band) stay, being shut in by it."""
    import numpy as np
    from PIL import Image, ImageFilter
    im = (Image.open(image) if not hasattr(image, "convert") else image).convert("RGB")
    if box:
        im = im.crop(tuple(int(v) for v in box))
    a = np.asarray(im).astype(np.float32)
    border = np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]])
    ground = np.median(border, axis=0)
    near = np.sqrt(((a - ground) ** 2).sum(axis=2)) < tol
    labels, _ = _label(near)
    edge = set(np.unique(np.concatenate([labels[0], labels[-1], labels[:, 0], labels[:, -1]]))) - {0}
    clear = np.isin(labels, list(edge))
    # the ground shut in by the thing (inside a pantograph's frame, between two struts) is the ground's own colour
    # almost exactly; a thing's own pale parts (a cream band, a lit window) are not
    exact = np.sqrt(((a - ground) ** 2).sum(axis=2)) < strict
    small, count = _label(exact & ~clear)
    if count:
        sizes = np.bincount(small.ravel(), minlength=count + 1)[1:]
        tiny = [k + 1 for k, s in enumerate(sizes) if s < shut_in * small.size]   # a bridge's arches: shut_in 1
        clear |= np.isin(small, tiny)
    alpha = Image.fromarray(np.where(clear, 0, 255).astype(np.uint8), "L")
    if feather:
        alpha = alpha.filter(ImageFilter.GaussianBlur(feather))
    out = im.convert("RGBA")
    out.putalpha(alpha)
    bbox = out.getbbox()
    return out.crop(bbox) if bbox else out


# real lengths in metres of the movers' pictures, so a train is put together to scale (an Indian coach about 23 m, an
# electric locomotive about 20 m, a suburban car about 21 m)
LENGTH_M = {"engine-red": 20.0, "coach-red": 23.0, "cab-yellow": 21.0, "car-yellow": 21.0, "engine-blue": 20.0,
            "coach-blue": 23.0, "car-red": 3.8, "car-blue": 4.6, "bus-yellow": 12.0, "cycle-green": 1.8, "walker": 0.6, "ball-red": 0.072}


def to_length(sprite, metres: float, px_per_m: float):
    """The picture brought to its real length at this scale (its height follows)."""
    from PIL import Image
    w = max(2, round(metres * px_per_m))
    return sprite.resize((w, max(2, round(sprite.height * w / sprite.width))), Image.LANCZOS)


def train(engine, coach, length_m: float, px_per_m: float, engine_m: float = 20.0, coach_m: float = 23.0,
          gap_m: float = 0.6):
    """A train facing right, about ``length_m`` long: as many coaches as fit, then the engine at the right (front) end,
    each at its real length at ``px_per_m``, standing on one line (their bottoms level), ``gap_m`` apart."""
    from PIL import Image
    e, c = to_length(engine, engine_m, px_per_m), to_length(coach, coach_m, px_per_m)
    cars = max(0, round((length_m - engine_m) / (coach_m + gap_m)))
    gap = round(gap_m * px_per_m)
    h = max(e.height, c.height)
    width = cars * (c.width + gap) + e.width
    out = Image.new("RGBA", (width, h), (0, 0, 0, 0))
    for k in range(cars):
        out.alpha_composite(c, (k * (c.width + gap), h - c.height))
    out.alpha_composite(e, (cars * (c.width + gap), h - e.height))
    return out


def rails(plate, top: float = 0.3, bottom: float = 0.97, keep: int = 4) -> list:
    """The rows (fractions of the height, top first) where a rail runs across the whole plate. A rail is a thin dark line
    on lighter ballast, so in nearly every column its row is darker than the rows a few pixels above and below it; the
    score is the median over the columns of that difference (two thicknesses tried), and the strongest ``keep`` rows at
    least 0.6 % of the height apart, each at least 40 % of the best, are returned. (The first try, the median vertical
    change of a row, also took the ballast's stones for rails: plate manch-k6-d, 26 December 2026.)"""
    import numpy as np
    from PIL import Image
    im = (Image.open(plate) if not hasattr(plate, "convert") else plate).convert("L")
    a = np.asarray(im).astype(np.float32)
    h = a.shape[0]
    score = np.zeros(h, np.float32)
    for d in (3, 5):
        s = np.median(np.minimum(a[:-2 * d], a[2 * d:]) - a[d:-d], axis=1)
        score[d:h - d] = np.maximum(score[d:h - d], s)
    lo, hi = int(top * h), int(bottom * h)
    rows = sorted(range(lo, hi), key=lambda y: -score[y])
    best = float(score[rows[0]]) if rows else 0.0
    out = []
    for y in rows:
        if best <= 0 or score[y] < 0.4 * best:
            break
        if all(abs(y - o) > 0.006 * h for o in out):
            out.append(y)
        if len(out) == keep:
            break
    return sorted(round((y + 1) / h, 4) for y in out)


def tracks(plate) -> list:
    """The plate's tracks, nearest first, as (upper rail, lower rail) fractions: two rails less than 3 % of the height
    apart are one track; a mover's wheels stand on its track's lower (nearer) rail. A rail found alone (its partner too
    faint beside the strong one: job ph17's plate, one track under wires, gave "no track found" and a black manch shot)
    takes the faint rail just below it, else one a usual gauge below, if it lies on the ground half of the plate."""
    found, out = rails(plate, keep=8), []
    while len(found) >= 2:
        low = found.pop()
        if low - found[-1] < 0.03:
            out.append((found.pop(), low))
    if not out:
        lone = [r for r in rails(plate, keep=8) if r > 0.4]
        if lone:
            import numpy as np
            from PIL import Image
            im = (Image.open(plate) if not hasattr(plate, "convert") else plate).convert("L")
            a = np.asarray(im).astype(np.float32)
            h = a.shape[0]
            score = np.zeros(h, np.float32)
            for d in (2, 3):
                score[d:h - d] = np.maximum(score[d:h - d], np.median(np.minimum(a[:-2 * d], a[2 * d:]) - a[d:-d], axis=1))
            r = lone[-1]
            y0, y1 = int((r + 0.004) * h), min(h - 1, int((r + 0.03) * h))
            y = y0 + int(np.argmax(score[y0:y1])) if y1 > y0 else 0
            best = float(score[int(r * h) - 1]) if 0 < int(r * h) <= h else 0.0
            low = round((y + 1) / h, 4) if y1 > y0 and score[y] > 0.15 * max(best, 1e-6) else round(r + 0.012, 4)
            out.append((r, low))
    return out


def roof_row(plate, ground: float = 0.9) -> float:
    """Where an upright place's building ends at the top, as a fraction of the plate's height: the first row from the top
    where the left half differs from the sky (the top-right corner's colour) across a tenth of the width or more. The
    building of job manch-imarat-a's plate ends at 0.13: the frame shows 29 m, not the 55 m asked."""
    import numpy as np
    from PIL import Image
    im = (Image.open(plate) if not hasattr(plate, "convert") else plate).convert("RGB")
    a = np.asarray(im).astype(np.float32)
    h, w, _ = a.shape
    sky = np.median(a[: max(2, h // 20), int(w * 0.85):].reshape(-1, 3), axis=0)
    for y in range(int(0.02 * h), int(ground * h)):
        row = a[y, : w // 2]
        if (np.sqrt(((row - sky) ** 2).sum(axis=1)) > 40).mean() > 0.2:
            return round(y / h, 4)
    return round(ground * 0.2, 4)


def road_lanes(plate, lanes: int = 2) -> dict:
    """A road plate's lanes as wheel lines: the road is the widest band of rows that are grey (little colour) and of a
    middle brightness across the whole width; a near-lane vehicle's wheels stand three quarters down the band, a far
    lane's a third down."""
    import numpy as np
    from PIL import Image
    im = (Image.open(plate) if not hasattr(plate, "convert") else plate).convert("HSV")
    a = np.asarray(im).astype(np.float32)
    sat, val = np.median(a[:, :, 1], axis=1), np.median(a[:, :, 2], axis=1)
    # and even across the width: a hazy tree line is grey too, but trees and gaps make its row uneven (job ph18a's
    # plate: the road was found in the trees, and the bus ran on the field behind them)
    h = len(sat)
    # a road that leans a little, or has its white lines and dust on it, is not even row by row: then the rows that are
    # grey in each third of the width, whatever stands on them (job ph23-b, 2.2c: the drawn road was refused, and four
    # lines played on a black screen)
    third = a.shape[1] // 3
    grey_all = np.max([np.median(a[:, k * third:(k + 1) * third, 1], axis=1) for k in range(3)], axis=0) < 40
    rough = np.median(np.abs(a[:, :, 2] - val[:, None]), axis=1) < 25
    best = (0, 0)
    for even in (np.std(a[:, :, 2], axis=1) < 18, grey_all & rough):
        grey, best, start = (sat < 40) & (val > 60) & (val < 210) & even, (0, 0), None
        for y in range(1, h - 2):                  # a lane marking's row breaks the band for a row or two
            if not grey[y] and grey[y - 1] and (grey[y + 1] or grey[y + 2]):
                grey[y] = True
        for y in range(int(0.3 * h), h):
            if grey[y] and start is None:
                start = y
            if (not grey[y] or y == h - 1) and start is not None:
                if y - start > best[1] - best[0]:
                    best = (start, y)
                start = None
        if best[1] - best[0] >= 0.02 * h:
            break
    else:
        raise ValueError("no road found on the plate")
    top, bottom = best[0] / h, best[1] / h
    lines = {"near": round(top + 0.75 * (bottom - top), 4)}
    if lanes > 1:
        lines["far"] = round(top + 0.35 * (bottom - top), 4)
    return lines


def lay_tracks(plate, lanes: int = 2, scale: float = 0.85) -> tuple:
    """The plate with as many tracks as the scene has lanes, and each lane's wheel line: {"near": y, "far": y}. Codex
    drew one track where two were asked (jobs manch-k6-c and -d, 25 December 2026); then the far one is laid from the
    plate's own track (``add_track``), just behind it with a strip of field between."""
    from PIL import Image
    im = (Image.open(plate) if not hasattr(plate, "convert") else plate).convert("RGB")
    found = tracks(im)
    if not found:
        raise ValueError("no track found on the plate")
    near = found[0]
    laid = False
    if lanes > 1 and len(found) < 2:
        gauge = near[1] - near[0]
        band = (near[0] - 0.4 * gauge, near[1] + 3.0 * gauge)           # the rails and the ballast below them
        to_top = band[0] - (band[1] - band[0]) * scale
        im = add_track(im, band, to_top, scale, feather=0.006)
        laid = True
        # the plate's own track stays the near one and the laid band is the far one, exactly where it was laid: a second
        # search found only the laid track and put both lanes on it (job ph18d: both trains on one pair of rails, the
        # opposite train meeting ours head-on)
        found = [near, (to_top + 0.4 * gauge * scale, to_top + 1.4 * gauge * scale)]
    lines = {"near": round(found[0][1] + 0.001, 4)}
    if lanes > 1 and len(found) > 1:
        lines["far"] = round(found[1][1] + 0.001, 4)
    return im, lines, {"tracks_found": len(found), "laid_far": laid}


def spread_tracks(plate, lines: dict, need: float) -> tuple:
    """The far track moved up until the two lanes' wheel lines are ``need`` apart (fractions of the plate's height): the
    rows above a cut just below the far rails go up (the sky's top rows leave the frame) and the ground between the two
    tracks is stretched to fill. Job ph16 (2.1d): the far track lay 2-3 % above the near one, so wherever the two trains
    overlapped the far one hid wholly behind the near one, and the learner never saw the train the lines were about."""
    from PIL import Image
    im = (Image.open(plate) if not hasattr(plate, "convert") else plate).convert("RGB")
    gap = float(lines.get("near", 0)) - float(lines.get("far", 0))
    if "far" not in lines or gap <= 0 or gap >= need:
        return im, dict(lines)
    w, h = im.size
    shift = int(round((need - gap) * h))
    cut = int(round((float(lines["far"]) + 0.25 * gap) * h))             # just below the far rails
    low = int(round((float(lines["near"]) - 0.35 * gap) * h))            # just above the near rails
    if cut - shift < 1 or low <= cut:
        return im, dict(lines)
    out = im.copy()
    out.paste(im.crop((0, shift, w, cut)), (0, 0))                       # sky, field and far track up by ``shift``
    out.paste(im.crop((0, cut, w, low)).resize((w, low - cut + shift), Image.LANCZOS), (0, cut - shift))
    return out, {**lines, "far": round(float(lines["far"]) - shift / h, 4)}


def add_track(plate, band: tuple, to_top: float, scale: float = 0.86, feather: float = 0.02):
    """A second track behind the first, made from the plate's own track (Codex drew one track where two were asked, 25
    December 2026): the band of rows ``band`` (top, bottom fractions: rails and ballast) copied, made ``scale`` as large
    (farther away), and laid with its top at ``to_top``, its top and bottom edges faded into what lies behind."""
    import numpy as np
    from PIL import Image
    im = (Image.open(plate) if not hasattr(plate, "convert") else plate).convert("RGB")
    w, h = im.size
    strip = im.crop((0, int(band[0] * h), w, int(band[1] * h)))
    sw, sh = round(w * scale), round(strip.height * scale)
    strip = strip.resize((sw, sh), Image.LANCZOS)
    row = Image.new("RGB", (w, sh))
    for x in range(0, w, sw):                       # the farther track still runs the whole width
        row.paste(strip, (x, 0))
    fade = max(1, int(feather * h))
    alpha = np.full((sh, w), 255, np.uint8)
    for k in range(min(fade, sh // 2)):
        alpha[k, :] = alpha[sh - 1 - k, :] = int(255 * (k + 1) / (fade + 1))
    out = im.copy()
    out.paste(row, (0, int(to_top * h)), Image.fromarray(alpha, "L"))
    return out


# ---- the stage a film shot carries (studio_film visual type "manch"; the player draws it live) ------------------------
PX_PER_M = 10.0          # a mover's strip in the film page: 260 m of train is 2600 px wide, sharp at 1280 px for 115 m
COLOURS = ("#c62828", "#b07d00", "#1565c0", "#2e7d32", "#6a1b9a")


def _uri(img, kind: str = "PNG", quality: int = 86) -> str:
    import base64
    import io
    buf = io.BytesIO()
    if kind == "JPEG":
        img.convert("RGB").save(buf, "JPEG", quality=quality, optimize=True)
    else:
        img.save(buf, "PNG", optimize=True)
    return f"data:image/{kind.lower()};base64," + base64.b64encode(buf.getvalue()).decode()


def deck_row(sprite) -> float:
    """Where a bridge span's deck is, as a fraction of its picture's height: from the bottom up, past the water (rows
    nearly all solid), past the piers (rows solid only in places), the next nearly solid band is the deck; its top is
    where the rails lie. With no water below, the lowest nearly solid band."""
    import numpy as np
    a = np.asarray(sprite.convert("RGBA"))[:, :, 3] > 128
    full = a.mean(axis=1) >= 0.9
    h = len(full)
    y = h - 1
    if full[y]:
        while y >= 0 and full[y]:
            y -= 1                                       # the water
        while y >= 0 and not full[y]:
            y -= 1                                       # the piers
    else:
        while y >= 0 and not full[y]:
            y -= 1
    while y > 0 and full[y - 1]:
        y -= 1                                           # up to the deck's top
    return round(max(0, y) / max(1, h), 4)


def fixture_strip(picture, length_m: float) -> dict:
    """A fixed thing's strip for the stage: its one span cut from the ground and repeated to ``length_m`` (each copy the
    same whole number of spans' share of the length), the deck's row, and the strip's height in metres."""
    from PIL import Image
    span = cut(picture, shut_in=1.0)              # the white under the deck, shut in by the piers and the river, is ground
    copies = max(1, round(length_m / SPAN_M))
    each = length_m / copies
    one = to_length(span, each, PX_PER_M)
    strip = Image.new("RGBA", (one.width * copies, one.height), (0, 0, 0, 0))
    for k in range(copies):
        strip.alpha_composite(one, (k * one.width, 0))
    return {"img": _uri(strip), "deck": deck_row(span), "h_m": one.height / PX_PER_M, "spans": copies}


def default_layers(lines: dict) -> list:
    """The plate's bands from its wheel lines: sky and far fields slide at a quarter of the track's speed, the tracks at
    the movers' own scale, the crop in front a third faster (a riding camera sees near things fly and far things creep)."""
    top = min(lines.values()) - 0.06
    bottom = max(lines.values()) + 0.07
    return [{"top": 0, "bottom": round(top, 3), "speed": 0.25}, {"top": round(top, 3), "bottom": round(bottom, 3), "speed": 1},
            {"top": round(bottom, 3), "bottom": 1, "speed": 1.3}]


def pieces(model: dict, cheez: str) -> list:
    """One thing's motion as the player reads it: [t0, t1, [c0, c1, c2 ...]] with x = c0 + c1 t + c2 t² ... (floats)."""
    from .saancha import gati
    return [[float(t0), float(t1), [float(c) for c in poly]] for t0, t1, poly, _ in gati.tukde(model, cheez)]


def stage(scene: dict, pictures: dict, model: dict | None = None) -> dict:
    """The player's stage for a manch shot (``s.stage`` in studio_player.html) from the shot's ``visual.manch`` and the
    drawn pictures ({picture id: path}): the plate with its tracks laid (``lay_tracks``) as a JPEG, each mover cut from
    its ground and put together to the model's own length, each mover's motion as polynomial pieces from the gati model,
    and the camera, the watcher's views, the cards and the marks as the scene gives them (each keyed to its line)."""
    from PIL import Image
    from . import rekha_khel
    from .saancha import gati
    model = model or gati.lao(scene["gati"])
    movers = scene.get("movers") or []
    lanes = len({m.get("lane", "near") for m in movers}) or 1
    if scene.get("jagah") in UP:                         # an upright place: x is the height above its ground line
        plate = Image.open(pictures[scene["plate"]]).convert("RGB")
        lines, laid = {"near": 0.9}, {"up": True}
        # its building is as tall as the model says (a fixed thing "imarat", else where the first mover starts): the
        # roof found on the plate, the plate drawn to that scale and the sky carried on above it
        tall = [float(s["x"][1]) for s in scene.get("sthir") or [] if s.get("naam") == "imarat"] or \
            [max(float(gati.x(model, m["cheez"], gati.span(model, m["cheez"])[0])), 0.0) for m in movers[:1]]
        up = {"roof": roof_row(plate), "roof_m": tall[0] if tall and tall[0] > 0 else 25.0}
    elif scene.get("jagah") == "sadak":                   # a road has lanes, not rails
        plate = Image.open(pictures[scene["plate"]]).convert("RGB")
        try:
            lines, laid = road_lanes(plate, lanes), {"road": True}
        except ValueError:                                # where a field plate's road usually lies, never a black shot
            lines, laid = {"near": 0.71, **({"far": 0.69} if lanes > 1 else {})}, {"road": True, "guessed": True}
    else:
        try:
            plate, lines, laid = lay_tracks(Image.open(pictures[scene["plate"]]), lanes)
        except ValueError:
            # a plate whose track no finder reads still makes a stage, its lanes where a field plate's tracks usually
            # lie, never a black shot (job ph17: "no track found on the plate" played 74 s of black)
            plate = Image.open(pictures[scene["plate"]]).convert("RGB")
            lines, laid = ({"near": 0.62, "far": 0.56} if lanes > 1 else {"near": 0.62}), {"guessed": True}
    out, tall = [], {}
    for n, m in enumerate(movers):
        engine = cut(Image.open(pictures[m["engine"]]))
        length = float(gati.lambai(model, m["cheez"])) or float(m.get("train_m") or m.get("length_m") or 4)
        if m.get("coach"):
            strip = train(engine, cut(Image.open(pictures[m["coach"]])), length, PX_PER_M,
                          float(m.get("engine_m") or 20), float(m.get("coach_m") or 23))
            metres = strip.width / PX_PER_M
        else:                                       # one picture is the whole mover: a car, a ball, a runner, kept
            # at least 256 pixels across (a 4 m car seen 30 m wide is drawn 160 pixels long; a 7 cm ball larger than life)
            strip, metres = to_length(engine, length, max(PX_PER_M, 256.0 / max(length, 1e-3))), length
        tall[m.get("lane", "near")] = max(tall.get(m.get("lane", "near"), 0.0), strip.height / max(strip.width / metres, 1e-6))
        out.append({"id": m["id"], "img": _uri(strip), "lane": m.get("lane", "near"), "length_m": metres,
                    "naam": m.get("naam") or m["id"], "colour": m.get("colour") or COLOURS[n % len(COLOURS)],
                    **({"tags": dict(m["tags"])} if m.get("tags") else {}), **({"turns": True} if m.get("turns") else {}),
                    **({"faces": "left"} if m.get("faces") == "left" else {}),
                    **({"anumaan": True} if m.get("anumaan") else {}),
                    **({"hisse": own} if len(movers) == 1 and (own := rekha_khel.rang(model, m["cheez"])) else {})})      # one thing alone: each stretch of its motion has a colour, on its way and on its graph
    # two trains side by side both read: the far lane at least so far above the near one that 60 % of the far mover shows
    # over the near one where they overlap (its height, at the plate's own metres across)
    span_m = PLATE_SPAN_M.get(str(scene.get("plate") or "").replace("plate-", ""))
    far_scale = float(scene.get("far_scale") or 0.85)
    if span_m and "far" in lines and tall.get("near") and tall.get("far") and scene.get("jagah") not in UP:
        per = plate.width / plate.height / span_m                          # metres to fractions of the plate's height
        need = (tall["near"] - 0.4 * tall["far"] * far_scale) * per
        if float(lines["near"]) - float(lines["far"]) < 0.004:            # two lanes on one line: never (job ph18d)
            lines = {**lines, "far": round(float(lines["near"]) - need, 4)}
        plate, lines = spread_tracks(plate, lines, need)
    fixtures = []
    for f in scene.get("fixtures") or []:
        fixtures.append(dict(fixture_strip(Image.open(pictures[f["img"]]), float(f["x"][1]) - float(f["x"][0])),
                             naam=f.get("naam") or "", x0=float(f["x"][0]), x1=float(f["x"][1]), lane=f.get("lane", "near")))
    span = PLATE_SPAN_M.get(str(scene.get("plate") or "").replace("plate-", ""))
    return {"plate": _uri(plate, "JPEG"), "tracks": lines, **({"plate_span": span} if span else {}),
            "layers": scene.get("layers") or default_layers(lines), "far_scale": float(scene.get("far_scale") or 0.85),
            "plate_c": float(scene.get("plate_c") or 0), "movers": out, "fixtures": fixtures,
            **({"markers": [dict(m) for m in scene["markers"]]} if scene.get("markers") else {}),
            "gati": {m["id"]: pieces(model, m["cheez"]) for m in movers}, "from": float(scene.get("from") or 0),
            "cams": list(scene.get("cams") or []), "views": list(scene.get("views") or []),
            "cards": list(scene.get("cards") or []), "marks": dict(scene.get("marks") or {}), "laid": laid,
            **({"anchor": dict(scene["anchor"])} if scene.get("anchor") else {}),
            **({"anchors": [dict(a) for a in scene["anchors"]]} if scene.get("anchors") else {}),
            **({"loop": True} if scene.get("loop") else {}), **({"unit": scene["unit"]} if scene.get("unit") else {}),
            **({"numbers_from": int(scene["numbers_from"])} if scene.get("numbers_from") is not None else {}),
            **({"fit": [float(x) for x in scene["fit"]]} if scene.get("fit") else {}),
            **({k: float(scene[k]) for k in ("loop_from", "loop_to") if scene.get(k) is not None}),
            **({"hold": float(scene["hold"])} if scene.get("hold") is not None else {}),
            **({"dot": [int(k) for k in scene["dot"]]} if scene.get("dot") else {}),
            **({"axis": "y", **up} if scene.get("jagah") in UP else {})}


# ---- the film line: which lines go on the manch, and the shots code writes for them -----------------------------------
# a scene's trains: the first thing (the one the learner rides, near track) red, the next yellow (far track), then blue
TRAIN_LOOKS = (("engine-red", "coach-red", "#c62828"), ("cab-yellow", "car-yellow", "#b07d00"),
               ("engine-blue", "coach-blue", "#1565c0"))
# what a thing is, read from its name in the model, and how it is drawn: a train is an engine and coaches put together
# to its length; a car, a bus or a cycle is one picture at its own real length (the model's lambai when it gives one);
# each kind goes on the places it belongs to
KINDS = {
    "train": {"words": re.compile(r"(?i)\btrain|\brail\b|\bengine\b"), "looks": TRAIN_LOOKS},
    "bus": {"words": re.compile(r"(?i)\bbus\b"), "looks": (("bus-yellow", None, "#b07d00"),)},
    "cycle": {"words": re.compile(r"(?i)cycle|saikil|bicycle"), "looks": (("cycle-green", None, "#2e7d32"),)},
    "car": {"words": re.compile(r"(?i)\bcar\b|\bkaar\b|\bgaadi\b"), "looks": (("car-red", None, "#c62828"),
                                                                          ("car-blue", None, "#1565c0"))},
    # a person walking or running (2.2g: home to the shop and back); a person turns round to walk back, a vehicle does not
    "person": {"words": re.compile(r"(?i)\baadmi\b|\binsaan\b|\bladk[aie]\b|\bvyakti\b|\bperson\b|\brunner\b|"
                                   r"\bdaudne wal|\bchalne wal|\bpaidal\b|^aap\b"), "looks": (("walker", None, "#6a1b9a"),),
               "turns": True},
}
KINDS["ball"] = {"words": re.compile(r"(?i)\bgend\b|\bball\b|\bpatthar\b|\bstone\b|\bkankar\b"),
                 "looks": (("ball-red", None, "#c62828"),)}
JAGAH_KINDS = {"rail2": {"train"}, "pul": {"train"}, "sadak": {"car", "bus", "cycle", "person"}, "imarat": {"ball"}}
UP = {"imarat"}                      # the places whose line of x runs up: the stage stands it on end


def kind_of(naam: str) -> str | None:
    """The kind of a moving thing from its name ("Aapki train (100 km per ghanta)" → "train"), or None."""
    for kind, how in KINDS.items():
        if how["words"].search(str(naam or "")):
            return kind
    return None


def looks_for(model: dict, cheez: list, jagah: str = "") -> list:
    """Each thing's look in a scene: (kind, first picture, second picture or None, colour), the n-th thing of a kind in
    its n-th look; None for a thing BIE cannot draw yet. On rails a "gaadi" is a train (BIE's 2.1 model, job ph15:
    "Station par ruki gaadi jo chal padti hai" waited as a car)."""
    seen: dict = {}
    out = []
    for c in cheez:
        # its name says what it is; else its short name or its id ("paidal", chhota "aap": BIE's 2.2 model, job ph14)
        thing = (model.get("cheezein") or {}).get(c) or {}
        kind = kind_of(thing.get("naam")) or kind_of(thing.get("chhota")) or kind_of(c)
        if kind == "car" and jagah in ("rail2", "pul"):
            kind = "train"
        if not kind:
            out.append(None)
            continue
        n = seen.get(kind, 0)
        seen[kind] = n + 1
        looks = KINDS[kind]["looks"]
        out.append((kind,) + tuple(looks[n % len(looks)]))
    return out
# words too common in a line to say which mover it looks at ("disha" is in "apni train ki disha" and "usi disha mein")
COMMON = {"disha", "mein", "train", "ghanta", "wahi", "kilometre", "metre", "second", "lambi", "chalti", "chalta", "wali",
          "wala", "aati", "jaati", "hota", "hoti", "par"}
WORLD = "Manch: "                    # the chhaya world a scene's lines are moved to, so code's shots follow the scenes
ON = re.compile(r"(?i)\bchadh|\bchadt|\bchadha|\bchadhe")              # gets on (a bridge)
NOTE = re.compile(r"(?i)script kehti|gati se\b|galat andaaz|aam galti|\bgalat\b.*\bsoch")       # a fact that is a note
OFF = re.compile(r"(?i)\butar|us paar|\bpaar pahunch")                      # gets off, reaches the far end
TAIL = re.compile(r"(?i)aakhri dibb|pichhl\w* (?:sir|dibb)|peeche ka sira|last coach")
BINDU = re.compile(r"(?i)\bbindu\b|point object|\bpoint\s+(?:maan|jais[aei]|ban|samajh)")   # both wordings: S-21
NOT_BINDU = re.compile(r"(?i)(?:bindu|point)\s+nahin?|nahi\s+maan|nahin\s+maan|bindu\s+toot|approximation\s+nahi|achha\s+nahi")
SUPPOSE = re.compile(r"(?i)\bmaan(?:o|\s+kar|\s+lo|\s+lein|\s+lijiye|te\s+hue)\b|\bagar\b|\bsocho\b|\bsuppose\b")
FRONT = re.compile(r"(?i)\bengine\b|aagl\w* sira|aage ka sira")
# "dibba" alone is not a ride: "aakhri dibba pul se utre" is watched from the ground (2.1e, 26 December 2026)
# "train se chhoti" compares, it does not ride (2.1e's L18: "lakeer train se chhoti" put the camera on the train)
RIDE = re.compile(r"(?i)khidki|train ke andar|dibbe? ke andar|andar se|"
                  r"train se(?!\s+(?:chhot|bad[ae]|badi|lamb|kam\b|zyad|aage|peeche|door|pehle))|apni train|aapki train|seat|"
                  r"saath chalt\w* camera|camera\W+(?:\w+\W+){0,3}saath")
GROUND = re.compile(r"(?i)kisaan|khet|zameen|platform|station|patri ka|do patri|kinare")
# a line that fixes the plus direction ("apni train ki disha ko plus maano"), one that says minus is the other way ("minus
# yaani peeche ki taraf", "ulti disha"), and one that says the gap between two movers grows or shrinks ("har ghante woh
# aapse 20 km aur peeche ho jaati hai"): the number line's + and − arrows, and a measure between the two fronts (2.1d's
# review, job ph13d: lines 5 and 6 showed neither)
PLUS = re.compile(r"(?i)\b(?:plus|positive|dhanaatmak|dhanatmak)\b")
MINUS = re.compile(r"(?i)\bminus\b.{0,30}\bpeeche\b|\bminus\s+(?:yaani|matlab|ka matlab)\b|\bulti (?:disha|direction)|\b(?:disha|direction) ulti")
GAP = re.compile(r"(?i)peeche ho (?:jaat|gay|rah)|aage nikal|peeche reh|\bdoori\b|\bfaasl|\bfasl|\bgap\b")


def off_stage_gaps(gaps: list, chhaya: dict) -> list:
    """The form's gaps (what code could not show) less those of lines on the manch, or in another world that shows its lines itself (a chain's: dhaara_shot.py), so
    "the map of 'Manch: ...' has no place ..." is not a gap (job ph13d listed 34, every one a manch line's)."""
    from .chhaya_film import APNI
    on = {str(r.get("n")) for r in chhaya.get("lines") or [] if str(r.get("duniya") or "").startswith(APNI)}
    def staged(g):
        found = re.match(r"line (\S+?)[: ]", str(g))
        return any(w in str(g) for w in APNI) or bool(found and found.group(1) in on)
    return [g for g in gaps or [] if not staged(g)]


def _norm(text: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s]", " ", str(text or "").lower())).strip()


def plan(question: dict, script: dict, course: str = "") -> dict:
    """Which of a film's lines go on the manch: the scenes (``drishya``) of the gati models of the film's heading whose
    place BIE can show, each with the film's lines it covers (a film line belongs to a scene when it is a sentence of a
    script line the scene names: "2.1-k6 lines 1-6") and its anchor (``t_par``) as a film line. {} for a film that is not
    Physics or has no such scene."""
    from .saancha import gati
    if "physics" not in str(course or question.get("course") or "").lower():
        return {}
    from .studio_script import sentences
    section = str((question.get("heading") or {}).get("section") or "")
    # a model's "line n" is the n-th SENTENCE of its point, as BIE's writer is shown the script (vm_claude_saancha
    # script_points) and as its facts are checked; counting "says" items put BIE's own 2.1 scenes on the wrong lines
    said_in = {str(p.get("id")): [_norm(s) for s in sentences(p)] for part in (script or {}).get("parts") or []
               for p in part.get("points") or []}
    at = {}
    for i, line in enumerate(question.get("teacher_lines") or []):
        mine, here = _norm(line.get("roman")), said_in.get(str(line.get("point") or ""), [])
        # a script reworded after its models were made may count one sentence more ("was": naye_shabd.was)
        n = line.get("was") or next((k for k, s in enumerate(here, 1) if mine and mine == s), None) or \
            next((k for k, s in enumerate(here, 1) if mine and (mine in s or s in mine)), None)
        if n:
            at[i] = (str(line.get("point")), n)
    scenes, waiting = [], []
    for name in gati.sab():
        model = gati.lao(name)
        if section not in [str(h) for h in model.get("heading") or []] or gati.jaanch(model):
            continue
        for k, d in enumerate(model.get("drishya") or []):
            shown = {x for spec in d.get("kahan") or [] for x in gati.kahan_lines(spec)}
            lines = sorted(i for i, where in at.items() if where in shown)
            if not lines:
                continue
            # the place's own fixed thing (the bridge of "pul") needs its picture, and waits for it; any other (a farmer
            # standing by the track, a pole) is a named mark on its place, and an upright place's building is its plate
            missing = [s.get("naam") for s in d.get("sthir") or [] if d.get("jagah") not in UP and
                       s.get("naam") == d.get("jagah") and s.get("naam") not in JAGAH_FIXTURES.get(d.get("jagah"), {})]
            drawn = looks_for(model, list(d.get("cheez") or [])[:2], str(d.get("jagah") or ""))
            missing += [c for c, look in zip(d.get("cheez") or [], drawn)
                        if not look or look[0] not in JAGAH_KINDS.get(d.get("jagah"), set())]
            if d.get("jagah") not in JAGAH_PLATE or missing:
                waiting.append({"naam": d.get("naam"), "jagah": d.get("jagah"), "lines": lines})
                continue
            anchor = None
            if d.get("t_par"):
                where = gati.kahan_lines(d["t_par"].get("kahan"))[0]
                first = [i for i in lines if at[i] == where]
                if first:
                    anchor = [first[0], str(d["t_par"].get("t"))]
            facts = [dict(f, lines=[i for i in lines if at[i] in set(gati.kahan_lines(f.get("kahan")))])
                     for f in model.get("likha") or [] if set(gati.kahan_lines(f.get("kahan"))) & shown]
            # a fact that asks "when" (nikalo kab) is a moment of the motion its line says: it anchors the clock there;
            # never a supposition ("bindu maan kar 400 metre, yaani 20 second": job ph18e anchored it at 20 s before
            # line 5's 0 s, and the clock dropped every later moment)
            moments = [[f["lines"][-1], str(f.get("kitna"))] for f in facts
                       if f["lines"] and "kab" in (f.get("nikalo") or {}) and not SUPPOSE.search(str(f.get("kya") or ""))]
            try:
                ends = [(float(a), float(b)) for a, b in (gati.span(model, c) for c in d.get("cheez") or [])]
            except (TypeError, ValueError, KeyError):
                ends = []
            whole = max((b - a for a, b in ends), default=0.0)
            # the trip's end said as a sum ("Gaadi ko 4 ghante lage", 14400 s) is no moment of an early line: the clock
            # started at the end of the 4 hours and the car drove on past 200 km (job ph19a, 2.2a line 34)
            near_end = max((a + 0.98 * (b - a) for a, b in ends), default=None)    # the trip's last 2 %
            moments = [m for m in moments if near_end is None or float(gati.num(m[1])) < near_end or m[0] == lines[-1]]
            if not anchor and not moments and whole > 120.0:
                # with no moment, inside a motion far too long to show (a short one replays whole), what a line says at
                # a moment is that line's own time: a short window ("das second mein 280 metre", t 3600 to 3610) starts
                # on its line and ends on the next (job ph18e's L17-L18, set by hand), a value at one time ("highway par
                # sui 80", t 7000) is its line's moment (job ph19a's lines 36-39, set by hand)
                for f in facts:
                    ask = f.get("nikalo") or {}
                    if not f["lines"] or SUPPOSE.search(str(f.get("kya") or "")):
                        continue
                    i = f["lines"][-1]
                    try:
                        if isinstance(ask.get("t"), list) and len(ask["t"]) == 2:
                            t1, t2 = (float(gati.num(x)) for x in ask["t"])
                            if 0 < t2 - t1 <= 60 and whole > 10 * (t2 - t1) and i + 1 in lines:
                                moments += [[i, str(t1)], [i + 1, str(t2)]]
                        elif "t" in ask and {"x", "v", "chaal", "a"} & set(ask):
                            moments.append([i, str(float(gati.num(ask["t"])))])
                    except (TypeError, ValueError, ZeroDivisionError):
                        continue
            scenes.append({"id": f"{name}#{k}", "naam": str(d.get("naam") or f"drishya {k + 1}"), "model": name,
                           "cheez": list(d.get("cheez") or []), "jagah": d["jagah"], "lines": lines, "anchor": anchor,
                           "facts": [f for f in facts if f["lines"]], "moments": moments,
                           "sthir": [{"naam": s["naam"], "x": [float(gati.num(v)) for v in s["x"]]} for s in d.get("sthir") or []]})
    return {"scenes": scenes, "waiting": waiting} if scenes or waiting else {}


SAID_TIMES = re.compile(r"(?i)((?:\d+(?:\.\d+)?\s*(?:aur|or|,|se|-|–|tak)\s*)*\d+(?:\.\d+)?)\s*(?:second|sec\b|s\b)")
PAL_V = re.compile(r"(?i)pal\s+ki\s+(?:asli\s+)?(?:velocity|tezi|raftaar|speed)|instantaneous|tangent")


AVERAGE = re.compile(r"(?i)average|ausat|÷|Δx\s*/\s*Δt|\bratio\b")


def said_marks(sentences: list, mover: str, span, have: list) -> list:
    """The graph's marks a line asks for by the times it says, where the model's facts for them sit on other lines
    (job ph19b, 2.2b: "Pehli click 3 second par ... doosri 5 second par", "Pehle 3.5 aur 4.5 second par, phir 3.9 aur
    4.1 second par" drew nothing, because the model put its Table 2.1 facts on point k11): a pair of times said together
    is a chord between them, one time is a point, and one time with "pal ki velocity" is the tangent there. Two moments
    said apart (two clicks) are two points; their chord, and its number, waits for the line that says the average (jobs
    ph19-k2a and k2b: "3.92" stood on the graph two lines before the teacher divided). Only inside the mover's motion;
    a mark the facts already give is not drawn twice."""
    if not mover or not span:
        return []
    lo, hi = float(span[0]), float(span[1])
    out = []
    seen = {(g.get("line"), g.get("kind"), g.get("t"), g.get("t1"), g.get("t2")) for g in have}
    def add(g):
        key = (g["line"], g["kind"], g.get("t"), g.get("t1"), g.get("t2"))
        if key not in seen:
            seen.add(key)
            out.append(g)
    waiting = None
    for k, s in enumerate(sentences):
        text = str(s.get("roman") or "")
        # a moment ("3 second par", "4 second wale pal", "4 second ki taraf"), never a stretch of time ("un 2 second ki
        # average velocity", "10 second mein")
        groups = [[float(x) for x in re.findall(r"\d+(?:\.\d+)?", m.group(1))] for m in SAID_TIMES.finditer(text)
                  if re.match(r"\s*(?:par\b|pe\b|wal[eai]\b|ki\s+taraf)", text[m.end():m.end() + 14], re.I)]
        groups = [[x for x in g if lo <= x <= hi] for g in groups]
        groups = [g for g in groups if g]
        pairs = [g[:2] for g in groups if len(g) >= 2]
        singles = [g[0] for g in groups if len(g) == 1]
        if waiting and AVERAGE.search(text):
            add({"line": k, "kind": "secant", "mover": mover, "t1": waiting[0], "t2": waiting[1]})
            waiting = None
        if not pairs and len(singles) == 2 and singles[0] != singles[1]:
            waiting = sorted(singles)
            if AVERAGE.search(text):
                pairs, singles, waiting = [waiting], [], None
        for a, b in pairs:
            if a != b:
                add({"line": k, "kind": "secant", "mover": mover, "t1": min(a, b), "t2": max(a, b)})
        for t0 in singles:
            add({"line": k, "kind": "tangent" if PAL_V.search(text) else "point", "mover": mover, "t": t0})
    return out


# a line whose two moments come together: "dono click ko 4 second ki taraf paas laao", "gap jitna chhota", "Δt chhota karo"
CLOSER = re.compile(r"(?i)\b(?:gap|faasla|fasla|Δt|delta t|clicks?)\b[^.;?!]*\b(?:chhot[aei]\w*|kam|ghat\w*|sikud\w*|paas\s+(?:la|aa)\w*)|"
                    r"\bpaas\s+(?:la|aa)\w*[^.;?!]*\b(?:clicks?|pal)\b")
STILL_CLOSER = re.compile(r"(?i)\baur\s+(?:bhi\s+)?(?:chhot[aei]|kam|paas)|\bchhot[aei]\s+hota\s+ja|\bzero\s+ki\s+(?:taraf|or)\b")


def closing(sentences: list, marks: list) -> list:
    """The chords of the lines that bring two moments together without saying which (job ph20-a, 2.2b lines 7, 9 and 11:
    "Gap jitna chhota ...", "gap aur chhota karo, tab bhi number lagbhag nahi badalta" had a still graph): towards the
    chord the next lines name; past the last one named, a tenth of it, about the same moment; else the whole way again,
    from the widest chord to the narrowest. The numbers are the model's, worked out by the player at every frame."""
    out, named_ = [], sorted((g for g in marks if g.get("kind") == "secant"), key=lambda g: g["line"])
    if not named_:
        return []
    said = {g["line"] for g in marks if g.get("kind") in ("secant", "tangent")}
    limit = min([g["line"] for g in marks if g.get("kind") == "tangent"] or [len(sentences)])
    for k, s in enumerate(sentences):
        text = str(s.get("roman") or "")
        before = [g for g in named_ if g["line"] < k]
        if k in said or not before or not (CLOSER.search(text) or STILL_CLOSER.search(text)):
            continue
        then = [g for g in named_ if g["line"] > k and g["line"] < limit]
        last, first = before[-1], before[0]
        if then:
            out.append(dict(then[0], line=k, close=True))
        elif STILL_CLOSER.search(text):
            mid, half = (last["t1"] + last["t2"]) / 2, (last["t2"] - last["t1"]) / 20
            out.append(dict(last, line=k, t1=round(mid - half, 6), t2=round(mid + half, 6), close=True))
        elif last["t2"] - last["t1"] < first["t2"] - first["t1"]:
            out.append(dict(last, line=k, close=True, again=[first["t1"], first["t2"]]))
    return out


def replayed(marks: list, start: float, end: float) -> tuple:
    """The stretch of a short motion that is played again and again: a second and a half before the first moment its
    lines speak of, a second after the last. 2.2b's car (x = 0.08 t³) stood almost still for the first two seconds of
    every replay while the lines spoke of 3 to 5 seconds (job ph20-a: "the screen stays still" on seven lines)."""
    said = [float(g[f]) for g in marks for f in ("t", "t1", "t2") if g.get(f) is not None]
    if not said:
        return start, end
    a, b = max(start, min(said) - 1.5), min(end, max(said) + 1.0)
    return (a, b) if b - a >= 2.0 else (start, end)


def graph_big(sentences: list, marks: list, big: list) -> list:
    """The lines on which the graph is the picture: those that draw a chord or a tangent on it, those that name Δx or Δt
    once a chord is coming, and the one or two lines between them (a graph that grows and shrinks at every line is
    noise). A corner graph on such a line left the learner a small car on a wide road (job ph20-a, lines 2 to 13)."""
    draws = {g["line"] for g in marks if g.get("kind") in ("secant", "tangent")}
    if not draws:
        return sorted(big)
    draws |= {k for k, s in enumerate(sentences) if k < max(draws) and re.search(r"Δ\s*[xt]", str(s.get("roman") or ""))}
    all_ = sorted(draws | set(big))
    for a, b in zip(all_, all_[1:]):
        if b - a <= 3:
            all_ += range(a + 1, b)
    return sorted(set(all_))


def uniform_after(model: dict, cheezein: list, t0: float) -> bool:
    """True when every mover goes on after ``t0`` at the velocity it has there: the clock running on shows nothing the
    script did not say."""
    from .saancha import gati
    for c in cheezein:
        try:
            a, b = (float(x) for x in gati.span(model, c))
            v0 = float(gati.v(model, c, t0))
            if any(abs(float(gati.v(model, c, t0 + (b - t0) * i / 12)) - v0) > 1e-6 for i in range(1, 13) if t0 < b):
                return False
        except (TypeError, ValueError, KeyError):
            return False
    return True


def rukta_nahi(model: dict, cheezein: list, end: float) -> bool:
    """True when a mover is still gaining or losing speed as its motion ends: past that moment the model says nothing (the ball is on the ground), and a clock that ran on said "t = 14.5 s" over a line that says five (2.4 g line 46)."""
    from .saancha import gati
    for c in cheezein:
        try:
            a, b = (float(x) for x in gati.span(model, c))
            if abs(b - end) < 1e-6 and b - a > 0.2 and abs(float(gati.v(model, c, b - 0.05)) - float(gati.v(model, c, b - 0.15))) > 1e-6:
                return True
        except (TypeError, ValueError, LookupError):
            continue
    return False


def dhuri(film: dict) -> str:
    """What the film's own lines call the height or the place that is measured: "y" when they say y and not x ("y₀ = 45 m"), else "x"."""
    said = " ".join(str(s.get("roman") or "") for shot in film.get("shots") or [] for s in shot.get("sentences") or [])
    n = {k: len(re.findall(rf"(?<![A-Za-z]){k}(?![A-Za-z])", said)) for k in "xy"}
    return "y" if n["y"] > n["x"] else "x"


def forward(first, moments: list) -> list:
    """The clock's anchors, one per line, never going back in time as the lines go on: the scene's own anchor (t_par)
    stays, a later line keeps its latest moment after the last kept one, an earlier line its earliest before the next (job ph18e: 20 s at line 3 then 0 s at line 5, and the player dropped every later moment)."""
    by_line = {}
    for k, t in moments:
        by_line.setdefault(k, []).append(t)
    kept = [first] if first else []
    last = first[1] if first else None
    for k in sorted(x for x in by_line if not first or x > first[0]):
        # a later line at the same moment would stop the clock between them (2.1b: a train frozen at 1 hour over five
        # lines); the clock runs on from the earlier one instead
        ok = [t for t in by_line[k] if last is None or t > last]
        if ok:
            kept.append((k, max(ok)))
            last = max(ok)
    if first:
        nxt = first[1]
        for k in sorted((x for x in by_line if x < first[0]), reverse=True):
            ok = [t for t in by_line[k] if t < nxt]
            if ok:
                kept.append((k, min(ok)))
                nxt = min(ok)
    return sorted(kept)


def read_line(the_plan: dict, i: int, row: dict) -> None:
    """What the manch keeps of a chhaya line: how it is seen, its shape and, for a rule written on the screen, its
    quoted words (the plan's ``sutra``; none when the line no longer writes one)."""
    the_plan.setdefault("dekhna", {})[str(i)] = str(row.get("dekhna") or "")
    the_plan.setdefault("shape", {})[str(i)] = str(row.get("shape") or "")
    rule = []
    if row.get("shape") == "sutra":                     # a rule written on the screen: its quoted words
        said = re.findall(r'"([^"]{3,80})"', str(row.get("dekhna") or "") + " " + str(row.get("badlaav") or ""))
        rule = [x for x in said if re.search(r"[−=+×/-]", x)]
    if rule:
        the_plan.setdefault("sutra", {})[str(i)] = rule[0]
    else:
        (the_plan.get("sutra") or {}).pop(str(i), None)


def reread(the_plan: dict, chhaya: dict) -> dict:
    """The plan with its scene lines read again from a chhaya the planner's fixes corrected (job ph18d: a fix made line 11
    ask "Aapke hisaab se: ? km/h", but the manch had taken "−80 − 100 = ?" before the fixes were read, and the card gave
    lines 12-13 away). The worlds stay as ``on_stage`` set them."""
    import copy
    out = copy.deepcopy(the_plan)
    rows = chhaya.get("lines") or []
    for scene in out.get("scenes") or []:
        for i in scene["lines"]:
            if i < len(rows):
                read_line(out, i, rows[i])
    return out


def elsewhere(scene: dict, rows: list) -> set:
    """The scene's lines whose picture is not its motion, left in their own world (job ph18c, 2.1c: L28's three boxes and
    L30's school in the 'Station se chali gaadi' scene left the stage with only cards): a line seen from another world
    than most of the scene's lines, whose things name none of the scene's movers and nothing the manch draws (its track,
    field, station, road, bridge, marks, clock, number line, arrows, its fixed things)."""
    from collections import Counter
    from .saancha import gati
    try:
        model = gati.lao(scene["model"])
    except Exception:
        return set()
    things = model.get("cheezein") or {}
    def words(text: str) -> set:
        return set(re.findall(r"[a-z]{3,}", text.lower()))
    shown = words(" ".join(str((things.get(k) or {}).get("chhota") or "") + " " + k for k in scene.get("cheez") or []))
    if any(re.search(r"(?i)train|gaadi", str((things.get(k) or {}).get("naam") or "")) for k in scene.get("cheez") or []):
        shown |= {"train", "gaadi", "rail", "engine", "coach"}                   # never "dabba": a box too
    shown |= {"patri", "khet", "station", "platform", "sadak", "pul", "nishaan", "ghadi", "number", "teer", "imarat"}
    shown |= words(" ".join(str(s.get("naam") or "") for s in scene.get("sthir") or []))
    here = [i for i in scene["lines"] if i < len(rows)]
    main = Counter(str(rows[i].get("duniya") or "") for i in here).most_common(1)
    main = main[0][0] if main else ""
    apart = {i for i in here if str(rows[i].get("duniya") or "") != main and rows[i].get("cheezein")
             and not words(" ".join(str(x) for x in rows[i].get("cheezein") or [])) & shown}
    # a line of the same other world next to one that left goes with it, so that world is one shot, not three (2.1c's
    # L29, the boxes and the clock, between L28's boxes and L30's school)
    grew = True
    while grew:
        grew = False
        for i in here:
            world = str(rows[i].get("duniya") or "")
            if i not in apart and world != main and any(j in apart and str(rows[j].get("duniya") or "") == world
                                                        for j in (i - 1, i + 1)):
                apart.add(i)
                grew = True
    return apart


def apni_jagah(the_plan: dict, chhaya: dict, karo: dict | None) -> dict:
    """The plan without the lines that the film's own measured world shows in the same real place. ``karo``: code's form of the film ({"duniya", "lines"}).
    A scene is one motion that runs again and again under whatever is said: over "yahan y₀ = 45 m, y = 0, v₀ = 0" the ball went up and came down twice, over "yeh zameen se height nahi hai" too (2.4 g, 31 December 2026). The world the form was thought out in has the same photograph behind its line now
    (``zameen``), and in it each thing is done on its word: the ball is thrown when it is thrown, and y₀, y and v₀ stand where they are. So a line that code can do there stays there; the scene keeps the lines of a world with no place behind it, and those the form left empty."""
    import copy
    out = copy.deepcopy(the_plan)
    worlds = {w for w, spec in ((karo or {}).get("duniya") or {}).items() if any(x.get("card") == "jagah.peeche" for x in spec.get("cheezein") or [])}
    rows, done = chhaya.get("lines") or [], (karo or {}).get("lines") or {}
    shows = lambda e: bool({"likho", "bada", "chamke", "kaato"} & set(e)) or any(v for v in (e.get("maan") or {}).values())      # more than what it takes away
    own = {i for i, r in enumerate(rows) if str(r.get("duniya") or "") in worlds and any(map(shows, done.get(str(r.get("n") or i + 1)) or []))}
    own |= {i for i, r in enumerate(rows) if any("soch" in e or "soch_toot" in e for e in done.get(str(r.get("n") or i + 1)) or [])}      # a wrong thought has its cloud in the line's own world; over the scene it would be nowhere (NIYAM TG-201)
    for scene in out.get("scenes") or []:
        if own & set(scene["lines"]):                      # a board between them is still no part of the motion: it was told by the world that most of the scene's lines have, and those are gone now
            apart = elsewhere(scene, rows)
            out.setdefault("apart", {}).update({str(i): str(rows[i].get("duniya") or "") for i in apart})
            scene["lines"] = [i for i in scene["lines"] if i not in apart]
        scene["lines"] = [i for i in scene["lines"] if i not in own]
        scene["moments"] = [m for m in scene.get("moments") or [] if m[0] not in own]
        if scene.get("anchor") and scene["anchor"][0] in own:
            scene["anchor"] = None
        scene["facts"] = [dict(f, lines=[i for i in f["lines"] if i not in own]) for f in scene.get("facts") or [] if set(f["lines"]) - own]
    if "scenes" in out:
        out["scenes"] = [s for s in out["scenes"] if s["lines"]]
    return out


def on_stage(chhaya: dict, the_plan: dict) -> dict:
    """The chhaya with each scene's lines moved to that scene's own world (``WORLD`` + its name), so code's shots follow
    the scenes; each line's own world is kept as ``dekha_se`` (where it is seen from: a window rides the train, a field
    stands on the ground)."""
    import copy
    out = copy.deepcopy(chhaya)
    rows = out.get("lines") or []
    seen = the_plan.setdefault("dekha_se", {})          # kept in the plan too: apply reads it after code wrote the shots
    for scene in the_plan.get("scenes") or []:
        world = WORLD + scene["naam"]
        apart = elsewhere(scene, rows)
        if apart:
            the_plan.setdefault("apart", {}).update({str(i): str(rows[i].get("duniya") or "") for i in apart})
        for i in scene["lines"]:
            if i in apart:                                 # shown in its own world: the manch has nothing of it to show
                continue
            if i < len(rows):
                seen[str(i)] = rows[i]["dekha_se"] = str(rows[i].get("duniya") or "")
                read_line(the_plan, i, rows[i])
                rows[i]["duniya"] = world
        if not any(str(d.get("naam")) == world for d in out.get("duniya") or []):
            out.setdefault("duniya", []).append({"naam": world, "scale": "roz", "jagahen": [],
                                                 "cheezon_ki_jagah": "the photo-look manch (bie/brain/manch.py)",
                                                 "misaal_ka_mel": "", "peeche_chalti": ""})
    return out


def pictures(the_plan: dict) -> list:
    """The pictures a plan's scenes need, as the film run asks Codex for them: [{"id", "prompt"}]."""
    ids = []
    for scene in the_plan.get("scenes") or []:
        ids.append("plate-" + JAGAH_PLATE[scene["jagah"]])
        ids += [JAGAH_FIXTURES[scene["jagah"]][s["naam"]] for s in scene.get("sthir") or [] if scene["jagah"] not in UP
                and s["naam"] in JAGAH_FIXTURES.get(scene["jagah"], {})]
        from .saancha import gati
        for look in looks_for(gati.lao(scene["model"]), scene["cheez"][:2], scene["jagah"]):
            ids += [x for x in look[1:3] if x]
    return prompts(list(dict.fromkeys(ids)))["prompts"]


def _short(naam: str) -> str:
    """A thing's name for its arrow: "Aapki train (100 km per ghanta)" → "aapki train"; at most four words."""
    base = re.split(r"[(,;:]", str(naam or ""))[0].strip().lower()
    return " ".join(base.split()[:4]) or "cheez"


def _leftward(model: dict, c: str) -> bool:
    """A vehicle that goes the minus way faces it: the train coming from the other side runs engine first, its body behind
    its model front (2.1d, job ph13d: it ran cab-last, its body 220 m ahead of where the model put it)."""
    from .saancha import gati
    a, b = gati.span(model, c)
    try:
        return float(gati.x(model, c, b)) < float(gati.x(model, c, a))
    except (TypeError, ValueError):
        return False


def _card(fact: dict, unit: str = "") -> str:
    """A checked fact as a card: its own working when the fact writes one ("80 − 100 = −20 km per ghanta"), else what it
    is and its value ("engine pul ke us paar pahunchta hai: 20 s")."""
    from .saancha import gati
    kya = str(fact.get("kya") or "")
    # working is a sum ("250/9 x 10 = 277.8"); "(x = 0)" only names a place and is not a card (job ph18e's bridge cards
    # read "x = 0", "x = 400")
    inside = [x for x in re.findall(r"\(([^()]*[0-9][^()]*)\)", kya)
              if "=" in x and re.search(r"\d\s*[-−+×x*/÷]\s*\d", x)]
    if inside:
        return inside[-1].strip()[:70]
    plain = re.sub(r"\s*\([^()]*\)", "", kya).strip()
    if len(plain) > 100:                        # a long name is cut at a word, never the number it is there for
        plain = plain[:100].rsplit(" ", 1)[0].rstrip(",:;") + " …"
    try:
        value = float(gati.num(fact.get("kitna")))
        # a card that says the way in words says the distance alone: "pul se peeche: 200 m", never "peeche: −200 m"
        # (2.1e: the last coach's place, −200 m, under words that already say behind)
        if value < 0 and re.search(r"(?i)\bpeeche\b|\bpehle\b|\bdoor\b|\bdoori\b", plain):
            value = -value
        # a speed the script says in km per ghanta is shown so (BIE's facts hold m/s: "100 km per ghanta: 27.78 m/s");
        # and a number its words already say is not said twice ("Aapki train 100 km per ghanta")
        if fact.get("ikai") == "m/s" and (unit == "km/h" or re.search(r"(?i)km per ghanta|km/h|km\s*h\b|har ghante[^.]*\bkm\b", kya)):
            value, fact = value * 3.6, dict(fact, ikai="km/h")
        # a long way in a km scene in km ("200000 m" is "200 km")
        if fact.get("ikai") == "m" and abs(value) >= 1000 and (unit == "km/h" or re.search(r"(?i)\bkm\b", kya)):
            value, fact = value / 1000, dict(fact, ikai="km")
        said = re.findall(r"−?-?\d+(?:\.\d+)?", plain.replace("−", "-"))
        if any(abs(abs(float(x)) - abs(value)) < 0.01 * max(1.0, abs(value)) for x in said):
            return plain.rstrip(" :;,") + _at(fact, plain)
        shown = (f"{value:.2f}".rstrip("0").rstrip(".") or "0").replace("-", "−")
    except (TypeError, ValueError, ZeroDivisionError):
        shown = str(fact.get("kitna") or "")
    return f"{plain}: {shown} {fact.get('ikai') or ''}".strip() + _at(fact, plain)


def _at(fact: dict, plain: str) -> str:
    """When a card's number is the motion at a moment the stage may not be showing (a position after two hours, while
    the stage plays seconds: job ph18b, "Delhi station se 200 km aage" over a train at 1.2 km), the card names that
    moment, unless its words already say a time."""
    from .saancha import gati
    ask = fact.get("nikalo") or {}
    if not ({"x", "v", "chaal"} & set(ask)) or "t" not in ask or isinstance(ask.get("t"), list) or \
            re.search(r"(?i)\bghant|\bminat|\bminute|\bsecond\b|\bsekand|\bbaad\b|\bpar\b.*\bs\b", plain):
        return ""
    try:
        tt = float(gati.num(ask["t"]))
    except (TypeError, ValueError, ZeroDivisionError):
        return ""
    if tt >= 3600:
        return f" ({tt / 3600:g} ghante par)"
    if tt >= 120:
        return f" ({tt / 60:g} minute par)"
    return f" (t = {tt:g} s par)" if tt else ""


PICTURE_FIELDS = ("pins", "arrows", "moves", "acts", "focus", "sketch", "unsketch", "words", "reacts", "cycles", "grows",
                  "fuses", "effects", "to_step", "step", "count", "names", "both", "block", "badle", "milao", "shrink",
                  "manch")


def apply(film: dict, the_plan: dict) -> dict:
    """Code's shots on the manch: each shot in a scene's world becomes a manch shot (``visual.manch``) with the scene's
    movers (trains in TRAIN_LOOKS, the first on the near track), a camera per line from where the line is seen (a window
    rides the first mover, a field or a platform stands on the ground, any other line keeps the camera before it), the
    watcher's name on each change, a card on the line where the script states a number the model checks (``likha``),
    the number line, the clock and the x-t graph. What the line did on a picture (pins, moves, acts...) is left out: the
    stage shows the motion itself."""
    from .saancha import gati
    by_world = {WORLD + s["naam"]: s for s in the_plan.get("scenes") or []}
    rows = the_plan.get("dekha_se") or {}
    naam_ = dhuri(film)
    line_no = 0
    for shot in film.get("shots") or []:
        sentences = shot.get("sentences") or []
        scene = by_world.get(str(shot.get("place") or ""))
        first_line = line_no
        line_no += len(sentences)
        if not scene:
            continue
        model = gati.lao(scene["model"])
        things = model.get("cheezein") or {}
        movers = []
        for n, (c, look) in enumerate(zip(scene["cheez"][:2], looks_for(model, scene["cheez"][:2], scene["jagah"]))):   # near and far lanes
            kind, engine, coach, colour = look
            movers.append({"id": c, "cheez": c, "lane": "near" if n == 0 else "far", "engine": engine,
                           **({"turns": True} if KINDS[kind].get("turns") else {}),
                           **({"anumaan": True} if (things.get(c) or {}).get("anumaan") else {}),
                           **({"coach": coach, "coach_m": LENGTH_M[coach]} if coach else {"length_m": LENGTH_M[engine]}),
                           "engine_m": LENGTH_M[engine],
                           "naam": str((things.get(c) or {}).get("chhota") or _short((things.get(c) or {}).get("naam") or c)),
                           "colour": colour, **({"faces": "left"} if _leftward(model, c) and not KINDS[kind].get("turns") else {})})
        rider = movers[0]["id"]
        # a train the model gives no length is as long as the scene's other train (up to 400 m), else 230 m: BIE's 2.1
        # model gives only its 600 m train a length, and the other train was drawn as a lone 21 m cab (job ph15)
        given = [float(gati.lambai(model, m["cheez"])) for m in movers if m.get("coach")]
        for m in movers:
            if m.get("coach") and not float(gati.lambai(model, m["cheez"])):
                m["train_m"] = min(400.0, max([g for g in given if g] or [230.0]))
        longest = max([float(gati.lambai(model, m["cheez"])) or float(m.get("train_m") or m.get("length_m") or 0)
                       for m in movers] or [0])
        # a 600 m train needs a wider look than a 260 m one; cars and cycles a much nearer one
        wide = 220 if longest > 300 else 120 if any(m.get("coach") for m in movers) else max(30, min(80, 8 * longest))
        cams, views, cards, last = [], [], [], None
        # the words only one mover's name has (four letters or more): a line that says them looks at that mover
        words = {m["id"]: set(re.findall(r"\w{4,}", _norm((things.get(m["id"]) or {}).get("naam")))) - COMMON for m in movers}
        own = {i: w - set().union(*(v for j, v in words.items() if j != i)) for i, w in words.items()}
        looks = the_plan.get("dekhna") or {}
        watched = None                                          # the movers the last ground camera looked at
        # a line whose checked fact is between two movers (sapeksh_v: the other train seen from yours) looks at both:
        # 2.1d's line 13 subtracts our train's 100 while only the opposite train was watched (job ph13d)
        pairs = {}
        for fact in scene.get("facts") or []:
            between = [x for v in (fact.get("nikalo") or {}).values() for x in (v if isinstance(v, list) else [v])
                       if isinstance(x, str) and x in [m["id"] for m in movers]]
            if len(set(between)) > 1:
                for i in fact["lines"]:
                    if first_line <= i < line_no:
                        pairs[i - first_line] = list(dict.fromkeys(between))
        for k in range(len(sentences)):
            seen = str(rows.get(str(first_line + k)) or "")
            shown = str(looks.get(str(first_line + k)) or "")
            said_text = str(sentences[k].get("roman") or "")
            # where the line is seen from: its own world first, then what the chhaya says to see, else as the line before
            # a window, a seat or "train se" rides only a train (BIE's 2.1a: "Khidki ke bahar" over a road with a bus and a
            # cycle rode the bus, "Bus se"); "camera saath" rides whatever moves first
            rides = lambda text: bool(RIDE.search(text)) and (movers[0].get("coach") is not None or
                                                              bool(re.search(r"(?i)camera", text)))
            mode = "follow" if rides(seen) else "ground" if GROUND.search(seen) else \
                "follow" if rides(shown) else last or "ground"
            said = set(re.findall(r"\w{4,}", _norm(said_text)))
            named = [m["id"] for m in movers if own[m["id"]] & said] or watched
            # a ground camera is a new place along the track on every line (the movers cross it while the line is
            # spoken); a riding camera stays on until the line is seen from elsewhere
            # a long mover is looked at by the end the line speaks of: its last coach, or its engine
            end = "tail" if TAIL.search(said_text) else "front" if FRONT.search(said_text) else ""
            gap = GAP.search(said_text) and len(movers) > 1   # the gap between the two fronts: both in view all along
            if gap:
                named = [m["id"] for m in movers[:2]]
            elif k in pairs:
                named = pairs[k]
            if mode == "ground":
                cams.append(dict({"line": k, "mode": "ground", "w": wide}, **({"movers": named} if named else {}),
                                 **({"look": "fronts"} if gap else {"look": end} if end and longest > 300 else {})))
                watched = named
            elif last != "follow":
                # a riding camera keeps the other movers in its frame where they fit (2.1d line 9: the other train was
                # 200-245 m behind, outside a fixed -40 m look, while the line spoke of it)
                cams.append(dict({"line": k, "mode": "follow", "mover": rider, "offset": -40, "w": wide, "ease": 1.2},
                                 **({"frame": [m["id"] for m in movers[1:]]} if len(movers) > 1 else {})))
            text = ("Kisaan ki nazar se" if re.search(r"(?i)kisaan", seen + " " + said_text) else "Zameen se") \
                if mode == "ground" else movers[0]["naam"].capitalize() + " se"
            if not views or views[-1]["text"] != text:
                views.append({"line": k, "text": text, "colour": "#2e7d32" if mode == "ground" else movers[0]["colour"]})
            last = mode
        # the unit the script speaks (km per ghanta when a fact of the scene says it), for the cards as for the arrows
        unit_ = "km/h" if any(re.search(r"(?i)\bkm\b", str(f.get("kya") or "")) for f in scene.get("facts") or []) \
            or any(re.search(r"(?i)km per ghanta|km/h", str(s.get("roman") or "")) for s in sentences) else "m/s"
        for fact in scene.get("facts") or []:
            here = [i - first_line for i in fact["lines"] if first_line <= i < line_no]
            # a fact whose words are a note about the script ("script kehti hai …, gati se …") or a wrong guess is a check,
            # never a card (job ph18c: the note went onto the screen word for word and gave the answer away)
            if NOTE.search(str(fact.get("kya") or "")):
                continue
            if here:
                best = max(here, key=lambda k: len(re.findall(r"\d", str(sentences[k].get("roman") or ""))))
                same = next((c for c in cards if c["line"] == best), None)
                if same:                                   # two checked numbers on one line share its card, at most two:
                    # the first and the newest (2.1d line 13 had three, the last one's number pushed off the screen)
                    parts_ = same["text"].split(" · ")
                    same["text"] = " · ".join(parts_[:1] + [_card(fact, unit_)])
                else:
                    cards.append({"line": best, "text": _card(fact, unit_), "x": 0.4, "y": 0.24})
        rules = the_plan.get("sutra") or {}               # a rule the chhaya writes on a line, where no number card is
        for k in range(len(sentences)):
            rule = rules.get(str(first_line + k))
            if rule and not any(c["line"] == k for c in cards):
                cards.append({"line": k, "text": rule[:70], "x": 0.4, "y": 0.24})
        cards.sort(key=lambda c: c["line"])
        for a, b in zip(cards, cards[1:]):               # one card at a time: each stays until the next comes
            a["until"] = b["line"]
        scene_form = {"gati": scene["model"], "jagah": scene["jagah"], "plate": "plate-" + JAGAH_PLATE[scene["jagah"]],
                      "from": 0, "movers": movers,
                      "fixtures": [{"naam": s["naam"], "img": JAGAH_FIXTURES[scene["jagah"]][s["naam"]], "x": s["x"],
                                    "lane": "near"} for s in scene.get("sthir") or [] if scene["jagah"] not in UP
                                   and s["naam"] in JAGAH_FIXTURES.get(scene["jagah"], {})],
                      **({"sthir": [dict(s) for s in scene.get("sthir") or []]} if scene["jagah"] in UP else {}),
                      "cams": cams, "views": views, "cards": cards,
                      "marks": {"number_line": {"y": 0.78, "zero": 0, "step": 20 if wide >= 100 else 10 if wide > 45 else 5,
                                                "label": "0"}, "clock": True,
                                "graph": {"title": f"{naam_}–t graph", "naam": naam_}}}
        # the graph: big on the lines about the graph, v-t on the lines about velocity against time, and each checked
        # fact's own geometry on its line (a secant, a tangent, a point)
        shapes = the_plan.get("shape") or {}
        big = [k for k in range(len(sentences)) if shapes.get(str(first_line + k)) == "graph"
               or re.search(r"(?i)graph", str(rows.get(str(first_line + k)) or ""))]
        vt = [k for k in big if re.search(r"(?i)v\s*[-–]\s*t|velocity[- ]time", str(rows.get(str(first_line + k)) or "")
                                          + " " + str(sentences[k].get("roman") or ""))]
        marks = []
        for fact in scene.get("facts") or []:
            here = [i - first_line for i in fact["lines"] if first_line <= i < line_no]
            ask = fact.get("nikalo") or {}
            if not here:
                continue
            k = max(here, key=lambda j: len(re.findall(r"\d", str(sentences[j].get("roman") or ""))))
            try:
                if "secant" in ask and ask["secant"] in scene["cheez"]:
                    tt, d = float(gati.num(ask["t"])), float(gati.num(ask["dt"]))
                    marks.append({"line": k, "kind": "secant", "mover": ask["secant"], "t1": tt - d / 2, "t2": tt + d / 2})
                elif "visthapan" in ask and ask["visthapan"] in scene["cheez"]:
                    t1, t2 = (float(gati.num(x)) for x in ask["t"])
                    marks.append({"line": k, "kind": "span", "mover": ask["visthapan"], "t1": t1, "t2": t2})
                elif "ausat_v" in ask and ask["ausat_v"] in scene["cheez"]:
                    t1, t2 = (float(gati.num(x)) for x in ask["t"])
                    marks.append({"line": k, "kind": "secant", "mover": ask["ausat_v"], "t1": t1, "t2": t2})
                elif "v" in ask and ask["v"] in scene["cheez"]:
                    marks.append({"line": k, "kind": "tangent", "mover": ask["v"], "t": float(gati.num(ask["t"]))})
                elif "x" in ask and ask["x"] in scene["cheez"] and "t" in ask:
                    marks.append({"line": k, "kind": "point", "mover": ask["x"], "t": float(gati.num(ask["t"]))})
                elif "kab" in ask and ask["kab"] in scene["cheez"]:
                    marks.append({"line": k, "kind": "point", "mover": ask["kab"], "t": float(gati.num(fact["kitna"]))})
            except (TypeError, ValueError, KeyError, ZeroDivisionError):
                continue
        moments = [(i - first_line, float(gati.num(t))) for i, t in list(scene.get("moments") or []) if first_line <= i < line_no]
        first = scene.get("anchor")
        first = (first[0] - first_line, float(gati.num(first[1]))) if first and first_line <= first[0] < line_no else None
        anchors = forward(first, moments)
        if anchors:
            scene_form["anchors"] = [{"line": k, "t": t} for k, t in anchors]
            scene_form["anchor"] = scene_form["anchors"][0]
        if scene.get("cheez"):
            try:
                marks += said_marks(sentences, scene["cheez"][0], gati.span(model, scene["cheez"][0]), marks)
            except (TypeError, ValueError, KeyError):
                pass
        marks += closing(sentences, marks)
        big = graph_big(sentences, marks, big) if scene["jagah"] not in UP else big
        dx = [k for k, s in enumerate(sentences) if re.search(r"Δ\s*x|\bkhisk\w*", str(s.get("roman") or ""))]
        scene_form["marks"]["graph"].update(big=big, vt=vt, marks=marks, **({"dx_from": dx[0]} if dx else {}))
        plus = [k for k, s in enumerate(sentences) if PLUS.search(str(s.get("roman") or "")) and
                re.search(r"(?i)disha|direction|taraf", str(s.get("roman") or ""))]
        minus = [k for k, s in enumerate(sentences) if MINUS.search(str(s.get("roman") or ""))]
        if plus or minus:
            scene_form["marks"]["number_line"].update(plus=plus, minus=minus)
        # a long mover taken as a point ("train ko bindu maano"): on that line it is drawn as a dot at its front, its body
        # faint; "bindu nahi" brings the body back (2.1e: the chapter's point object, which the manch could not show,
        # job ph18e's L29)
        dots = [k for k, s in enumerate(sentences) if BINDU.search(str(s.get("roman") or ""))
                and not NOT_BINDU.search(str(s.get("roman") or ""))]
        if dots and any(m.get("coach") or float(gati.num((model.get("cheezein") or {}).get(m["cheez"], {}).get("lambai") or 0)) >= 20
                        for m in movers):
            scene_form["dot"] = dots
        gaps = [k for k, s in enumerate(sentences) if GAP.search(str(s.get("roman") or ""))]
        if gaps and len(movers) > 1:
            scene_form["marks"]["gap"] = {"lines": gaps, "a": movers[0]["id"], "b": movers[1]["id"]}
        # the book's limit table (Table 2.1) on the lines whose world is a table: a row for each secant a fact checks, in
        # the order the lines say them, worked out by the model (gati.secant_table)
        table_lines = [k for k in range(len(sentences)) if re.search(r"(?i)\btable\b", str(rows.get(str(first_line + k)) or ""))]
        if table_lines:
            table = []
            # every secant the scene's facts check up to this shot's end: those said in an earlier shot are on the table
            # from the start (line -1), so a table carried over two shots keeps its first rows
            for fact in scene.get("facts") or []:
                ask = fact.get("nikalo") or {}
                if "secant" not in ask or ask["secant"] not in scene["cheez"] or not fact["lines"]:
                    continue
                said = [i for i in fact["lines"] if i < line_no]
                if not said:
                    continue
                here = [i - first_line for i in said if i >= first_line]
                k = max(here, key=lambda j: len(re.findall(r"\d", str(sentences[j].get("roman") or "")))) if here else -1
                row = gati.secant_table(model, ask["secant"], ask["t"], (ask["dt"],))[0]
                table.append({"line": k, "cells": [float(v) for v in row]})
            table.sort(key=lambda r: (r["line"], -r["cells"][0]))
            if table:
                scene_form["marks"]["table"] = {"lines": table_lines, "rows": table}
        # a motion much shorter than its lines (2.2's car moves 6 s under minutes of talk) replays, its graph whole
        spans = [gati.span(model, m["cheez"]) for m in movers]
        length = float(max(b for a, b in spans) - min(a for a, b in spans)) if spans else 0.0
        said = sum(max(2.5, 0.075 * len(str(s.get("roman") or ""))) for s in sentences)
        # the last moment the scene's facts speak of: the stage shows the motion up to it, never past it (job ph18c: "3
        # second mein 4.5 metre" while the clock ran on to 54 s and the car to 15 m/s and 700 m)
        told = []
        for fact in scene.get("facts") or []:
            ask = fact.get("nikalo") or {}
            try:
                if isinstance(ask.get("t"), list):
                    told.append(max(float(gati.num(x)) for x in ask["t"]))
                elif "t" in ask:
                    told.append(float(gati.num(ask["t"])) + (float(gati.num(ask["dt"])) / 2 if "dt" in ask else 0.0))
                elif "kab" in ask:
                    told.append(float(gati.num(fact.get("kitna"))))
            except (TypeError, ValueError, ZeroDivisionError):
                continue
        start = min(a for a, b in spans) if spans else 0.0
        upto = max(told) if told else None
        end_ = float(max(b for a, b in spans)) if spans else 0.0
        # an anchor that only says the scene starts at the motion's start is no anchor for this
        loose = not anchors or (len(anchors) == 1 and anchors[0][0] == 0 and abs(anchors[0][1] - start) < 1e-6)
        # a short motion replays whole (below), told or not, anchored or not: 2.2b's car (x = 0.08 t³ for 6 s) was
        # anchored at 3 s and then stood still at "0 m/s" for ten lines about its velocity at 4 s (job ph19b)
        short = length < 0.6 * said
        if short:
            scene_form.pop("anchors", None)
            scene_form.pop("anchor", None)
        elif not loose and upto is not None and upto > start + 1.0 and upto < end_ - 0.5 and \
                not uniform_after(model, [m["cheez"] for m in movers], upto):
            # anchored: the clock stops at the last told moment when what comes after would show untold numbers (2.1c's
            # car speeding up to 15 m/s past "3 second mein 4.5 metre"), never before the scene's last anchor, and not
            # when the motion only goes on as told (job ph19-k1b, 2.1d: a hold at 60 s froze both trains for 8 lines,
            # and a hold at 30 s before the anchor at 36 s froze them nose to nose)
            last = max((float(gati.num(t)) for _, t in anchors), default=upto)
            scene_form["hold"] = round(float(max(upto, last)), 3)
        elif loose and upto is not None and upto > start + 1.0 and upto < end_ - 0.5:
            # the voice runs over [start, upto]: a slow motion when the told stretch is short, a time-lapse when long
            scene_form["fit"] = [round(float(start), 3), round(float(upto), 3)]
        elif loose and all(m.get("anumaan") for m in movers) and length > 1.5 * said:
            # a shown-only motion much longer than its lines is shown whole as a time-lapse (2.1c: the local train's
            # speeding up, steady run and slowing over three lines)
            scene_form["fit"] = [round(float(start), 3), round(float(max(b for a, b in spans)), 3)]
        elif len(anchors) == 1 and anchors[0][0] == 0 and abs(float(anchors[0][1]) - end_) < 1e-6 and rukta_nahi(model, [m["cheez"] for m in movers], end_):
            # its one moment is the motion's end, said on its first line ("2 s + 3 s = 5 s: itni der baad ball zameen se takrati hai"): the whole motion is seen up to it, not a ball that lies there
            scene_form["fit"] = [round(float(start), 3), round(end_, 3)]
        if "fit" in scene_form:                               # the told stretch sets the clock, not the start anchor
            scene_form.pop("anchors", None)
            scene_form.pop("anchor", None)
        if not short and "fit" not in scene_form and "hold" not in scene_form and rukta_nahi(model, [m["cheez"] for m in movers], end_):
            scene_form["hold"] = round(end_, 3)
        if short:
            scene_form["loop"] = True
            # a replaying motion is watched whole from one place: the stretch it covers, with room on both sides
            a_, b_ = replayed(marks, start, end_)
            if (a_, b_) != (start, end_):
                scene_form["loop_from"], scene_form["loop_to"] = round(float(a_), 3), round(float(b_), 3)   # job ph24-b: 0 as a Fraction
            reach = [float(gati.x(model, m["cheez"], min(max(p, float(gati.span(model, m["cheez"])[0])),
                                                             float(gati.span(model, m["cheez"])[1])))) for m in movers for p in (a_, b_)]
            lo, hi = min(reach), max(reach)
            scene_form["cams"] = [{"line": 0, "mode": "fixed", "c": round((lo + hi) / 2 - longest / 2, 2),
                                   "w": round(max(5 * longest, 1.2 * (hi - lo + longest)), 1)}]
            scene_form["views"] = [{"line": 0, "text": "Zameen se", "colour": "#2e7d32"}]
        # the movers' numbers wait for the first line of the scene that says a number (dikhaya = bola; job ph16, 2.1d line
        # 10: "ulti train: −80 km/h" stood on the screen while line 11 asked the learner to think what it would be)
        scene_form["numbers_from"] = next((k for k, s in enumerate(sentences) if re.search(r"\d", str(s.get("roman") or ""))),
                                          len(sentences))
        # the unit the script speaks: km per ghanta when a fact of the scene says it, else metres per second
        scene_form["unit"] = "km/h" if any(re.search(r"(?i)\bkm\b", str(f.get("kya") or "")) for f in scene.get("facts") or []) \
            or any(re.search(r"(?i)km per ghanta|km/h", str(s.get("roman") or "")) for s in sentences) else "m/s"
        if scene["jagah"] in UP:                       # an upright place is watched whole from where it stands
            scene_form["cams"] = [{"line": 0, "mode": "fixed", "c": 0, "w": PLATE_SPAN_M.get(scene["jagah"], 55.0)}]
            scene_form["views"] = [{"line": 0, "text": "Zameen se", "colour": "#2e7d32"}]
            scene_form["marks"].pop("number_line", None)
        # a fixed thing with no picture of its own: a named mark where it stands (BIE's 2.1 model: the farmer at 99.7 km)
        marks_ = [{"naam": str(s["naam"]), "x": (float(gati.num(s["x"][0])) + float(gati.num(s["x"][-1]))) / 2}
                  for s in scene.get("sthir") or [] if scene["jagah"] not in UP
                  and s["naam"] not in JAGAH_FIXTURES.get(scene["jagah"], {})]
        if marks_:
            scene_form["markers"] = marks_
        if not short and not scene_form["fixtures"] and scene["jagah"] not in UP and movers and \
                not any(c.get("mode") == "follow" for c in scene_form.get("cams") or []):
            # a whole trip short enough for one near look is watched from one place with its origin and its marks in
            # view (job ph19a, 2.2a: the camera followed the car 30 m wide, so the pole, O and the -20 m arrow's far
            # end were never seen while the car went 20 → 50 → 30 m)
            xs = [float(gati.x(model, m["cheez"], a + (b - a) * i / 40)) for m in movers
                  for a, b in [gati.span(model, m["cheez"])] for i in range(41)]
            xs += [mk["x"] for mk in marks_] + [0.0]
            lo2, hi2 = min(xs), max(xs)
            if 0 < (hi2 - lo2) + longest <= 120:
                pad = max(4.0, 0.12 * (hi2 - lo2 + longest))
                scene_form["cams"] = [{"line": 0, "mode": "fixed", "c": round((lo2 + hi2) / 2 + longest / 4, 1),
                                       "w": round((hi2 - lo2) + longest + 2 * pad, 1)}]
                scene_form["views"] = [{"line": 0, "text": "Zameen se", "colour": "#2e7d32"}]
                scene_form["marks"].get("number_line", {}).setdefault("step", 10 if hi2 - lo2 > 30 else 5)
        if scene_form["fixtures"]:
            # a scene round a fixed thing is watched whole from one place: the bridge and its two ends in view while the
            # long train crosses it (a riding or cutting camera lost the bridge in 2.1e's first try)
            a = min(f["x"][0] for f in scene_form["fixtures"])
            b = max(f["x"][1] for f in scene_form["fixtures"])
            whole = {"mode": "fixed", "c": (a + b) / 2, "w": round((b - a) * 1.45)}
            # ... and at a line that says one end of the train gets on or off it, a nearer look at that end of the bridge
            cams2, last2 = [], None
            for k, s in enumerate(sentences):
                said = str(s.get("roman") or "")
                end = a if ON.search(said) else b if OFF.search(said) else None
                want = dict(whole) if end is None else {"mode": "fixed", "c": end, "w": 160, "ease": 0.8}
                if want != last2:
                    cams2.append(dict(want, line=k))
                    last2 = want
            scene_form["cams"] = cams2
            scene_form["views"] = [{"line": 0, "text": "Zameen se", "colour": "#2e7d32"}]
            scene_form["marks"]["number_line"]["step"] = 100
        A = scene_form.get("anchors") or []
        C = scene_form.get("cams") or []
        if A and A[0]["line"] > 0 and C and C[0].get("mode") == "fixed" and movers:
            # the lines before the first anchor show the mover coming into the fixed look, not an empty place: the clock
            # starts where its front is just inside the look's near edge (2.1e's bridge: three lines of an empty bridge
            # while the train was 200-370 m off the left edge; the review set L28 at -6 s by hand)
            lead = movers[0]["cheez"]
            edge = float(C[0]["c"]) - float(C[0]["w"]) / 2
            lo_t, hi_t = float(gati.span(model, lead)[0]), float(A[0]["t"])
            if float(gati.x(model, lead, lo_t)) < edge < float(gati.x(model, lead, hi_t)):
                for _ in range(40):
                    mid = (lo_t + hi_t) / 2
                    lo_t, hi_t = (mid, hi_t) if float(gati.x(model, lead, mid)) < edge else (lo_t, mid)
                if hi_t < float(A[0]["t"]) - 0.5:
                    scene_form["anchors"] = [{"line": 0, "t": round(hi_t, 2)}] + A
                    scene_form["anchor"] = scene_form["anchors"][0]
        if movers and all(m.get("anumaan") for m in movers):
            # a motion the script shows without numbers has no ruler and no graph either (PH-5; job ph18a's road scene
            # put a number line and an x-t graph under a bus and a cycle the script gives no numbers for)
            scene_form["marks"].pop("number_line", None)
            scene_form["marks"].pop("graph", None)
        for m in movers:
            if float(gati.lambai(model, m["cheez"])) > 300:           # a long thing's two ends are named on it
                m["tags"] = {"front": "engine" if m.get("coach") else "aage", "tail": "aakhri dibba" if m.get("coach") else "peeche"}
        # what the stage shows on each line, as words BIE's checks and the chhaya's own exam read (the player draws
        # them on its canvas): the watcher's name, each mover's velocity as that watcher sees it, the cards so far
        def v_of(c):
            span = gati.span(model, c)
            return float(gati.v(model, c, span[0]))
        for k, s in enumerate(sentences):
            cam = ([c for c in scene_form["cams"] if c["line"] <= k] or [{"mode": "ground"}])[-1]
            ref = v_of(cam["mover"]) if cam["mode"] == "follow" else 0.0
            view = ([v for v in scene_form["views"] if v["line"] <= k] or [{"text": ""}])[-1]["text"]
            labels = [m["naam"] if m.get("anumaan") or k < scene_form["numbers_from"] else f"{m['naam']}: " +
                      ("aapke liye 0" if cam["mode"] == "follow" and cam["mover"] == m["id"]
                       else (f"{round((v_of(m['id']) - ref) * 3.6)} km/h" if scene_form.get("unit") == "km/h" else
                             f"{round(v_of(m['id']) - ref, 1):g} m/s".replace("-", "−"))) for m in movers]
            nl = scene_form["marks"].get("number_line") or {}
            signs = (["+ disha"] if any(p <= k for p in nl.get("plus") or []) or k in (nl.get("minus") or []) else []) + \
                (["− disha"] if k in (nl.get("minus") or []) else [])
            gap = scene_form["marks"].get("gap") or {}
            between = [f"doori: {movers[0]['naam']} se {movers[1]['naam']}"] if k in (gap.get("lines") or []) else []
            s["stage_texts"] = [view] + labels + [c["text"] for c in cards if c["line"] <= k < c.get("until", 10 ** 6)] + \
                [x for m in movers for x in (m.get("tags") or {}).values()] + signs + between + \
                [mk["naam"] for mk in scene_form.get("markers") or []] + (["bindu"] if k in (scene_form.get("dot") or []) else [])
        shot["visual"] = {"type": "manch", "manch": scene_form}
        for field in ("parts", "figure", "split", "table", "frame", "dive", "enter_at"):
            shot.pop(field, None)
        shot["dive"] = {"x": -1, "y": -1}
        for s in sentences:
            for field in PICTURE_FIELDS:
                s.pop(field, None)
            s["zoom"] = {"x": 50, "y": 50, "scale": 1.0}
    return film
