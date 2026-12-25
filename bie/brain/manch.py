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

import re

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
    "engine-blue": ("Photorealistic side elevation of a modern Indian electric locomotive painted blue with a white band, "
                    "seen exactly from the side, perfectly level, facing right with its driver's cab at the right end, the "
                    "whole body, bogies and wheels in view, a pantograph folded on the roof. Alone on a plain pure white "
                    "background, no rails, no ground, no shadow, nothing else in the picture. " + NO_TEXT),
    "coach-blue": ("Photorealistic side elevation of an Indian Railways passenger coach painted blue with a white band, a "
                   "row of windows and a door near each end, seen exactly from the side, perfectly level, the whole coach, "
                   "bogies and wheels in view. Alone on a plain pure white background, no rails, no ground, no shadow, "
                   "nothing else in the picture. " + NO_TEXT),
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
LENGTH_M = {"engine-red": 20.0, "coach-red": 23.0, "cab-yellow": 21.0, "car-yellow": 21.0, "engine-blue": 20.0,
            "coach-blue": 23.0}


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
            "cards": list(scene.get("cards") or []), "marks": dict(scene.get("marks") or {}), "laid": laid,
            **({"anchor": dict(scene["anchor"])} if scene.get("anchor") else {})}


# ---- the film line: which lines go on the manch, and the shots code writes for them -----------------------------------
# a scene's trains: the first thing (the one the learner rides, near track) red, the next yellow (far track), then blue
TRAIN_LOOKS = (("engine-red", "coach-red", "#c62828"), ("cab-yellow", "car-yellow", "#b07d00"),
               ("engine-blue", "coach-blue", "#1565c0"))
# words too common in a line to say which mover it looks at ("disha" is in "apni train ki disha" and "usi disha mein")
COMMON = {"disha", "mein", "train", "ghanta", "wahi", "kilometre", "metre", "second", "lambi", "chalti", "chalta", "wali",
          "wala", "aati", "jaati", "hota", "hoti", "par"}
WORLD = "Manch: "                    # the chhaya world a scene's lines are moved to, so code's shots follow the scenes
RIDE = re.compile(r"(?i)khidki|andar|train se|apni train|aapki train|seat|dibb|saath chalt\w* camera|camera\W+(?:\w+\W+){0,3}saath")
GROUND = re.compile(r"(?i)kisaan|khet|zameen|platform|station|patri ka|do patri|kinare")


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
    section = str((question.get("heading") or {}).get("section") or "")
    says = {str(p.get("id")): list(p.get("says") or []) for part in (script or {}).get("parts") or []
            for p in part.get("points") or []}
    at = {}
    for i, line in enumerate(question.get("teacher_lines") or []):
        mine = _norm(line.get("roman"))
        for n, said in enumerate(says.get(str(line.get("point") or ""), []), 1):
            if mine and mine in _norm(said):
                at[i] = (str(line.get("point")), n)
                break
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
            if d.get("jagah") not in PLATES:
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
            scenes.append({"id": f"{name}#{k}", "naam": str(d.get("naam") or f"drishya {k + 1}"), "model": name,
                           "cheez": list(d.get("cheez") or []), "jagah": d["jagah"], "lines": lines, "anchor": anchor,
                           "facts": [f for f in facts if f["lines"]]})
    return {"scenes": scenes, "waiting": waiting} if scenes or waiting else {}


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
        for i in scene["lines"]:
            if i < len(rows):
                seen[str(i)] = rows[i]["dekha_se"] = str(rows[i].get("duniya") or "")
                the_plan.setdefault("dekhna", {})[str(i)] = str(rows[i].get("dekhna") or "")
                if rows[i].get("shape") == "sutra":            # a rule written on the screen: its quoted words
                    said = re.findall(r'"([^"]{3,80})"', str(rows[i].get("dekhna") or "") + " " + str(rows[i].get("badlaav") or ""))
                    rule = [x for x in said if re.search(r"[−=+×/-]", x)]
                    if rule:
                        the_plan.setdefault("sutra", {})[str(i)] = rule[0]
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
        ids.append("plate-" + scene["jagah"])
        for n, _ in enumerate(scene["cheez"][:len(TRAIN_LOOKS)]):
            ids += list(TRAIN_LOOKS[n][:2])
    return prompts(list(dict.fromkeys(ids)))["prompts"]


def _short(naam: str) -> str:
    """A thing's name for its arrow: "Aapki train (100 km per ghanta)" → "aapki train"; at most four words."""
    base = re.split(r"[(,;:]", str(naam or ""))[0].strip().lower()
    return " ".join(base.split()[:4]) or "cheez"


def _card(fact: dict) -> str:
    inside = re.findall(r"\(([^()]*[0-9][^()]*)\)", str(fact.get("kya") or ""))
    return (inside[-1] if inside else str(fact.get("kya") or "")).strip()[:70]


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
        for n, c in enumerate(scene["cheez"][:2]):              # two tracks: near and far
            engine, coach, colour = TRAIN_LOOKS[n]
            movers.append({"id": c, "cheez": c, "lane": "near" if n == 0 else "far", "engine": engine, "coach": coach,
                           "engine_m": LENGTH_M[engine], "coach_m": LENGTH_M[coach],
                           "naam": str((things.get(c) or {}).get("chhota") or _short((things.get(c) or {}).get("naam") or c)),
                           "colour": colour})
        rider = movers[0]["id"]
        cams, views, cards, last = [], [], [], None
        # the words only one mover's name has (four letters or more): a line that says them looks at that mover
        words = {m["id"]: set(re.findall(r"\w{4,}", _norm((things.get(m["id"]) or {}).get("naam")))) - COMMON for m in movers}
        own = {i: w - set().union(*(v for j, v in words.items() if j != i)) for i, w in words.items()}
        looks = the_plan.get("dekhna") or {}
        watched = None                                          # the movers the last ground camera looked at
        for k in range(len(sentences)):
            seen = str(rows.get(str(first_line + k)) or "")
            shown = str(looks.get(str(first_line + k)) or "")
            said_text = str(sentences[k].get("roman") or "")
            # where the line is seen from: its own world first, then what the chhaya says to see, else as the line before
            mode = "follow" if RIDE.search(seen) else "ground" if GROUND.search(seen) else \
                "follow" if RIDE.search(shown) else last or "ground"
            said = set(re.findall(r"\w{4,}", _norm(said_text)))
            named = [m["id"] for m in movers if own[m["id"]] & said] or watched
            # a ground camera is a new place along the track on every line (the movers cross it while the line is
            # spoken); a riding camera stays on until the line is seen from elsewhere
            if mode == "ground":
                cams.append(dict({"line": k, "mode": "ground", "w": 120}, **({"movers": named} if named else {})))
                watched = named
            elif last != "follow":
                cams.append({"line": k, "mode": "follow", "mover": rider, "offset": -40, "w": 120, "ease": 1.2})
            text = ("Kisaan ki nazar se" if re.search(r"(?i)kisaan", seen + " " + said_text) else "Zameen se") \
                if mode == "ground" else movers[0]["naam"].capitalize() + " se"
            if not views or views[-1]["text"] != text:
                views.append({"line": k, "text": text, "colour": "#2e7d32" if mode == "ground" else movers[0]["colour"]})
            last = mode
        for fact in scene.get("facts") or []:
            here = [i - first_line for i in fact["lines"] if first_line <= i < line_no]
            if here:
                best = max(here, key=lambda k: len(re.findall(r"\d", str(sentences[k].get("roman") or ""))))
                cards.append({"line": best, "text": _card(fact), "x": 0.4, "y": 0.24})
        rules = the_plan.get("sutra") or {}               # a rule the chhaya writes on a line, where no number card is
        for k in range(len(sentences)):
            rule = rules.get(str(first_line + k))
            if rule and not any(c["line"] == k for c in cards):
                cards.append({"line": k, "text": rule[:70], "x": 0.4, "y": 0.24})
        cards.sort(key=lambda c: c["line"])
        for a, b in zip(cards, cards[1:]):               # one card at a time: each stays until the next comes
            a["until"] = b["line"]
        scene_form = {"gati": scene["model"], "plate": "plate-" + scene["jagah"], "from": 0, "movers": movers,
                      "cams": cams, "views": views, "cards": cards,
                      "marks": {"number_line": {"y": 0.78, "zero": 0, "step": 20, "label": "0"}, "clock": True,
                                "graph": {"title": "x–t graph (gati model se)"}}}
        if scene.get("anchor") and first_line <= scene["anchor"][0] < line_no:
            scene_form["anchor"] = {"line": scene["anchor"][0] - first_line, "t": float(gati.num(scene["anchor"][1]))}
        # what the stage shows on each line, as words BIE's checks and the chhaya's own exam read (the player draws
        # them on its canvas): the watcher's name, each mover's velocity as that watcher sees it, the cards so far
        def v_of(c):
            span = gati.span(model, c)
            return float(gati.v(model, c, span[0]))
        for k, s in enumerate(sentences):
            cam = ([c for c in cams if c["line"] <= k] or [{"mode": "ground"}])[-1]
            ref = v_of(cam["mover"]) if cam["mode"] == "follow" else 0.0
            view = ([v for v in views if v["line"] <= k] or [{"text": ""}])[-1]["text"]
            labels = [f"{m['naam']}: " + ("aapke liye 0" if cam["mode"] == "follow" and cam["mover"] == m["id"]
                                          else f"{round((v_of(m['id']) - ref) * 3.6)} km/h") for m in movers]
            s["stage_texts"] = [view] + labels + [c["text"] for c in cards if c["line"] <= k < c.get("until", 10 ** 6)]
        shot["visual"] = {"type": "manch", "manch": scene_form}
        for field in ("parts", "figure", "split", "table", "frame", "dive", "enter_at"):
            shot.pop(field, None)
        shot["dive"] = {"x": -1, "y": -1}
        for s in sentences:
            for field in PICTURE_FIELDS:
                s.pop(field, None)
            s["zoom"] = {"x": 50, "y": 50, "scale": 1.0}
    return film
