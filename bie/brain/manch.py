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
}


def prompts(ids) -> dict:
    """A bie.image-prompts/1 file for the plates and movers named (ids "plate-rail2", "engine-red", ...)."""
    out = []
    for i in ids:
        text = PLATES[i[len("plate-"):]] if i.startswith("plate-") else MOVERS[i]
        out.append({"id": i, "prompt": text})
    return {"schema": "bie.image-prompts/1", "version": "2026-12-25.manch", "prompts": out}


# ---- cutting a mover from its plain ground ------------------------------------------------------------------------------
def cut(image, box=None, tol: float = 28.0, feather: float = 1.2, strict: float = 6.0):
    """The mover alone, as RGBA: the ground is the colour of the picture's border (white, or a studio grey), and every
    pixel near that colour and joined to the border becomes clear; the edge is softened by ``feather`` pixels. ``box``
    (left, top, right, bottom) crops first. A thing's own white parts (a window, a band) stay, being shut in by it."""
    import numpy as np
    from PIL import Image, ImageFilter
    from scipy import ndimage
    im = (Image.open(image) if not hasattr(image, "convert") else image).convert("RGB")
    if box:
        im = im.crop(tuple(int(v) for v in box))
    a = np.asarray(im).astype(np.float32)
    border = np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]])
    ground = np.median(border, axis=0)
    near = np.sqrt(((a - ground) ** 2).sum(axis=2)) < tol
    labels, _ = ndimage.label(near)
    edge = set(np.unique(np.concatenate([labels[0], labels[-1], labels[:, 0], labels[:, -1]]))) - {0}
    clear = np.isin(labels, list(edge))
    # the ground shut in by the thing (inside a pantograph's frame, between two struts) is the ground's own colour
    # almost exactly; a thing's own pale parts (a cream band, a lit window) are not
    exact = np.sqrt(((a - ground) ** 2).sum(axis=2)) < strict
    small, count = ndimage.label(exact & ~clear)
    if count:
        sizes = ndimage.sum(np.ones_like(small), small, index=range(1, count + 1))
        tiny = [k + 1 for k, s in enumerate(sizes) if s < 0.03 * small.size]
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
LENGTH_M = {"engine-red": 20.0, "coach-red": 23.0, "cab-yellow": 21.0, "car-yellow": 21.0}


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
    apart are one track; a mover's wheels stand on its track's lower (nearer) rail."""
    found, out = rails(plate, keep=8), []
    while len(found) >= 2:
        low = found.pop()
        if low - found[-1] < 0.03:
            out.append((found.pop(), low))
    return out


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
        found = tracks(im)
        laid = True
    lines = {"near": round(found[0][1] + 0.001, 4)}
    if lanes > 1 and len(found) > 1:
        lines["far"] = round(found[1][1] + 0.001, 4)
    return im, lines, {"tracks_found": len(found), "laid_far": laid}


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
    from .saancha import gati
    model = model or gati.lao(scene["gati"])
    movers = scene.get("movers") or []
    lanes = len({m.get("lane", "near") for m in movers}) or 1
    plate, lines, laid = lay_tracks(Image.open(pictures[scene["plate"]]), lanes)
    out = []
    for n, m in enumerate(movers):
        engine = cut(Image.open(pictures[m["engine"]]))
        length = float(gati.lambai(model, m["cheez"])) or float(m.get("length_m") or 4)
        if m.get("coach"):
            strip = train(engine, cut(Image.open(pictures[m["coach"]])), length, PX_PER_M,
                          float(m.get("engine_m") or 20), float(m.get("coach_m") or 23))
        else:                                       # one picture is the whole mover: a car, a ball, a runner
            strip = to_length(engine, length, PX_PER_M)
        out.append({"id": m["id"], "img": _uri(strip), "lane": m.get("lane", "near"), "length_m": strip.width / PX_PER_M,
                    "naam": m.get("naam") or m["id"], "colour": m.get("colour") or COLOURS[n % len(COLOURS)]})
    width = round(plate.width * 720 / plate.height)
    return {"plate": _uri(plate.resize((width, 720)), "JPEG"), "tracks": lines,
            "layers": scene.get("layers") or default_layers(lines), "far_scale": float(scene.get("far_scale") or 0.85),
            "plate_c": float(scene.get("plate_c") or 0), "movers": out,
            "gati": {m["id"]: pieces(model, m["cheez"]) for m in movers}, "from": float(scene.get("from") or 0),
            "cams": list(scene.get("cams") or []), "views": list(scene.get("views") or []),
            "cards": list(scene.get("cards") or []), "marks": dict(scene.get("marks") or {}), "laid": laid}
