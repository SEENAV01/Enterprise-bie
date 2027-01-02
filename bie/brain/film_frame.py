"""The camera never cuts what it shows (Navin, 10 December 2026, on job k17 beside Claude's demo of 11.6.3b: "film a has
a better experience film b is neat and smooth ... yeh frames se bahar view se bahar film screen ke yeh ek baar tum apni
aankh se dekho, thoda neat and smooth").

Looked at line by line from the two MP4s, k17 leaned in 1.2-1.3x on pictures whose subject already filled the frame:
the bucket's rim and sides went off the frame (L4-L7), the mitochondrion's end (L13-L14), the ring of the first place
with its PS II (L25-L26), and the outer membrane pressed against the top (L10-L12). The demo leaned less and kept its
subjects whole.

The player scales the picture about the zoom point (o, in percent), so a lean s shows the picture from u = o(1 - 1/s) to
u + 100/s on each axis. ``keep_in_frame`` holds every line's zoom and camera track of the player's data to what the
camera must keep inside ``SAFE`` (percent of the frame: a margin at the sides and the top, and the subtitle's band at
the bottom):

- the picture's things: its mapped areas that stand inside the picture and are things, not the space around others,
  and its cut parts (``picture_frame``, from the picture's map, written into the form by ``chhaya_film``);
- the line's own things: its pins, its moves' and meetings' points, its arrows, the parts it acts on or names, and the
  marks on the screen (rings, numbers, sparkles, drawn words), the earlier lines' marks too until they are taken off,
  and the big molecules earlier lines left resting on the picture;
- the whole subject, when the picture shows one thing on a plain ground that does not run from side to side (a bucket,
  a mitochondrion; ``content_box`` finds it in the picture itself, so its unmapped rim and handles count too).

Where a lean would cut one of them, the zoom point moves the least it must; where no zoom point keeps them all, the lean
shrinks. A lean shrunk below ``LEAN_MIN`` is no lean: the camera stays on the whole picture and its light points
instead (the player's rule of 23 November 2026: "zoom sahi jagah, roshni sahi jagah"; the light, not a close zoom,
points).
"""
from __future__ import annotations

import base64
import io
import math

SAFE = (2.5, 3.0, 97.5, 86.0)  # x0, y0, x1, y1 of the frame, percent: the subtitle's band is below y 86
FIT_STEP = 0.02
LEAN_MIN = 1.1                 # a lean the guard shrinks below this is no lean: the light points instead
EDGE = 4.0                     # a point this near the picture's edge is a way in or out of the picture, not a thing in it
SPAN = 3.0                     # a subject this near both side edges runs from side to side (a membrane, a landscape)
PLAIN = 0.6                    # share of the picture's border that must be its ground for a subject to be found


def _point(p) -> bool:
    return (isinstance(p, (list, tuple)) and len(p) >= 2 and all(isinstance(v, (int, float)) for v in p[:2])
            and 0 <= p[0] <= 100 and 0 <= p[1] <= 100)


def _fit_axis(o: float, s: float, lo: float, hi: float, safe_lo: float, safe_hi: float):
    """The zoom point on one axis nearest ``o`` at which [lo, hi] (percent of the picture) lies inside [safe_lo, safe_hi]
    of the frame at lean ``s``, or None when none does."""
    if s <= 1.0 + 1e-9:
        return o
    span = 1 - 1 / s
    least = max(hi - safe_hi / s, 0.0)
    most = min(lo - safe_lo / s, 100 - 100 / s)
    if least > most + 1e-9:
        return None
    u = min(max(o * span, least), most)
    return round(u / span, 1)


def frame_fit(x: float, y: float, s: float, boxes: list, safe: tuple = SAFE) -> tuple:
    """(x, y, s): the largest lean not above ``s`` and the zoom point nearest (x, y) at which every box (x0, y0, x1, y1,
    percent of the picture) lies inside the safe part of the frame. A box is first cut to what the frame shows of it
    without a lean (a thing the picture itself puts under the subtitle keeps only what shows above it)."""
    keep = []
    for b in boxes or []:
        x0, y0, x1, y1 = max(b[0], safe[0]), max(b[1], safe[1]), min(b[2], safe[2]), min(b[3], safe[3])
        if x1 >= x0 and y1 >= y0:
            keep.append((x0, y0, x1, y1))
    if not keep or s <= 1.0:
        return x, y, s
    lo_x, lo_y = min(b[0] for b in keep), min(b[1] for b in keep)
    hi_x, hi_y = max(b[2] for b in keep), max(b[3] for b in keep)
    lean = round(s, 2)
    while lean > 1.0 + 1e-9:
        fx = _fit_axis(x, lean, lo_x, hi_x, safe[0], safe[2])
        fy = _fit_axis(y, lean, lo_y, hi_y, safe[1], safe[3])
        if fx is not None and fy is not None:
            return fx, fy, lean
        lean = round(lean - FIT_STEP, 2)
    return x, y, 1.0


def picture_frame(world: dict) -> dict:
    """What the camera keeps of a mapped picture: {"things": [boxes], "subject": box or None}. A thing is a mapped area
    that stands inside the picture (it does not touch the picture's edge) and is not the space around others (under
    45% of the width and 70% of the height), or a cut part; the subject is all the areas that stand inside together."""
    things, inside = [], []
    for a in ((world or {}).get("areas") or {}).values():
        box = a.get("box") or []
        if len(box) != 4:
            poly = a.get("poly") or []
            if not poly:
                continue
            box = [min(p[0] for p in poly), min(p[1] for p in poly), max(p[0] for p in poly), max(p[1] for p in poly)]
        box = [float(v) for v in box]
        if box[0] <= 1.5 or box[1] <= 1.5 or box[2] >= 98.5 or box[3] >= 98.5:
            continue
        inside.append(box)
        if box[2] - box[0] < 45 and box[3] - box[1] < 70:
            things.append([round(v, 1) for v in box])
    for p in (world or {}).get("parts") or []:
        box = p.get("box") or []
        if len(box) == 4:
            things.append([round(float(v), 1) for v in box])
    subject = ([round(min(b[0] for b in inside), 1), round(min(b[1] for b in inside), 1),
                round(max(b[2] for b in inside), 1), round(max(b[3] for b in inside), 1)] if inside else None)
    return {"things": things, "subject": subject}


def content_box(image) -> dict | None:
    """Where a picture's subject stands against its plain ground: {"box": [x0, y0, x1, y1] percent, "plain": share of the
    border that is the ground}. ``image`` is a data: URI, bytes or a PIL image. The ground is the border's middle
    colour; a column or row is the subject's where more than 4% of it differs from the ground. None when it cannot be
    read."""
    try:
        import numpy as np
        from PIL import Image
        if isinstance(image, str):
            if not image.startswith("data:"):
                return None
            image = base64.b64decode(image.split(",", 1)[1])
        im = Image.open(io.BytesIO(image)) if isinstance(image, (bytes, bytearray)) else image
        w, h = 160, 90
        a = np.asarray(im.convert("RGB").resize((w, h), Image.BILINEAR), dtype=np.float32)
    except Exception:                      # an unreadable picture keeps the camera as the form has it
        return None
    ring = np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]])
    ground = np.median(ring, axis=0)
    off = np.sqrt(((a - ground) ** 2).sum(axis=2)) > 30.0
    xs = np.nonzero(off.mean(axis=0) > 0.04)[0]
    ys = np.nonzero(off.mean(axis=1) > 0.04)[0]
    if not len(xs) or not len(ys):
        return None
    plain = float((np.sqrt(((ring - ground) ** 2).sum(axis=1)) < 30.0).mean())
    return {"box": [round(float(xs[0]) / w * 100, 1), round(float(ys[0]) / h * 100, 1),
                    round(float(xs[-1] + 1) / w * 100, 1), round(float(ys[-1] + 1) / h * 100, 1)], "plain": round(plain, 2)}


def subject_of(frame: dict) -> list | None:
    """The whole subject the camera keeps, or None: the picture's own subject on a plain ground (its content box, with
    the mapped subject inside it), unless it runs from side to side; a picture with no plain ground keeps its things
    only."""
    content = (frame or {}).get("content") or {}
    box = content.get("box")
    if not box or float(content.get("plain") or 0) < PLAIN:
        return None
    if box[0] <= SPAN and box[2] >= 100 - SPAN:
        return None
    mapped = (frame or {}).get("subject")
    if mapped:
        box = [min(box[0], mapped[0]), min(box[1], mapped[1]), max(box[2], mapped[2]), max(box[3], mapped[3])]
    return [float(v) for v in box]


ROOM = {"left": 8.0, "top": 8.0, "right": 8.0, "bottom": 15.0}   # plain ground a one-thing picture leaves around it


def short_room(content: dict | None) -> list:
    """The sides where a picture of one thing on a plain ground leaves less ground than ROOM (the bottom's 15% is the
    subtitle's band): there BIE's camera cannot lean in without cutting the thing (job k17: the bucket drawn from y 6
    to y 94 lost its rim at every lean). [] for a picture with no plain ground or a subject that runs from side to
    side (a membrane's cut, a landscape)."""
    if not content or float(content.get("plain") or 0) < PLAIN:
        return []
    box = content["box"]
    if box[0] <= SPAN and box[2] >= 100 - SPAN:
        return []
    room = {"left": box[0], "top": box[1], "right": 100 - box[2], "bottom": 100 - box[3]}
    return [side for side in ("left", "top", "right", "bottom") if room[side] < ROOM[side]]


def near(p, dx: float = 2.0, dy: float = 3.5):
    """A point's small box, or None for a point at the picture's edge (a way in or out) or no point."""
    if not _point(p):
        return None
    x, y = float(p[0]), float(p[1])
    if x < EDGE or x > 100 - EDGE or y < EDGE or y > 100 - EDGE:
        return None
    return [x - dx, y - dy, x + dx, y + dy]


BIG = {"NADPH", "NADP+", "NADH", "NAD+", "ATP", "ADP", "FADH2", "FAD", "glucose", "G3P", "RuBP", "PGA", "3-PGA",
       "pyruvate", "acetyl-CoA", "chlorophyll"}


def molecule_size(what) -> tuple:
    """Half the width and height (percent) of a thing the player draws travelling or at a meeting: a large molecule
    (NADPH, ATP, glucose) as its drawn structure, up to about a fifth of the frame wide (the player's MOL_MAX), a small
    one as a sprite (job k17, L25-L26: NADPH cut by the right edge when only its point was kept; job b1, 11.6.3d
    L7-L10: NADP⁺ half off the right edge for four lines)."""
    return (11.0, 13.0) if str(what or "") in BIG else (3.0, 5.0)


def heap_size(d: dict, n: int) -> tuple:
    """The width and height (percent) of one of a heap's things as it is drawn."""
    from bie.brain import tasveer_karo
    return tasveer_karo._naap(str(d.get("what") or ""), float(d.get("size") or 1), n)


def mark_box(item: dict):
    """The box of a mark on the screen (a ring, a number, a sparkle, a drawn word or line) in percent of the picture; a
    ring's radius is its second point's distance across (percent of the width, so 16/9 of it down)."""
    pts = [p for p in item.get("points") or [] if isinstance(p, (list, tuple)) and len(p) >= 2]
    if not pts:
        return None
    if item.get("kind") == "ring" and len(pts) >= 2:
        r = max(math.hypot(pts[1][0] - pts[0][0], pts[1][1] - pts[0][1]), 1.0)
        box = [pts[0][0] - r, pts[0][1] - r * 16 / 9, pts[0][0] + r, pts[0][1] + r * 16 / 9]
    else:
        box = [min(p[0] for p in pts) - 1.5, min(p[1] for p in pts) - 2.5, max(p[0] for p in pts) + 1.5,
               max(p[1] for p in pts) + 2.5]
    if box[2] < 0 or box[0] > 100 or box[3] < 0 or box[1] > 100:
        return None
    return box


def line_things(t: dict, layers: list) -> list:
    """The boxes of what a line itself shows in the picture: its pins (not its word cards, which stand on the screen),
    its moves' points (not a crowd's milling), its meetings' points, its arrows, and the parts it acts on or names."""
    out = []
    for p in t.get("pins") or []:
        if not p.get("w") and "x" in p and "y" in p:
            out.append(near([p["x"], p["y"]]))
    for m in t.get("moves") or []:
        if not m.get("loop"):                  # a crowd that keeps milling is the picture's life, not the line's event
            out += [near(q, *molecule_size(m.get("what"))) for q in m.get("points") or []]
    for r in t.get("reacts") or []:
        out.append(near(r.get("at") or []))
        out += [near(i.get("from") or [], *molecule_size(i.get("what"))) for i in r.get("inputs") or []]
        out += [near(o.get("to") or [], *molecule_size(o.get("what"))) for o in r.get("outputs") or []]
    for a in t.get("arrows") or []:
        out += [near(q) for q in a.get("points") or []]
    for m in t.get("raftaar") or []:               # what comes or goes at a rate: its whole way
        out += [near(q, *molecule_size(m.get("what"))) for q in m.get("points") or []]
    for h in t.get("hote") or []:                  # what goes on before the eye: the vapour's way, the enzymes, the thing on which light falls
        if h.get("kya") == "ghar":                   # (its two places are the picture's own)
            if g := h.get("sheesha"):                # (and the glass beside them)
                out += [near((g["x"] + g["r"] * a, g["y"] + g["r"] * 1.78 * b)) for a, b in ((-1, 0), (1, 0), (0, -1), (0, 1.3))]
            out += [near(q) for w in (h["a"], h["b"]) for q in (w.get("poly") or ((w.get("kabhi") or [[0, []]])[0][1]))[::4]]
            continue
        if h.get("kya") == "kan" or h.get("box"):    # (in a near view the whole screen is the thing's own)
            out += [near(q) for q in (h["poly"][::4] if h.get("poly") else [[h["box"][0], h["box"][1]], [h["box"][0] + h["box"][2], h["box"][1] + h["box"][3]]])]
            continue
        out += [near(q, 4, 5) for q in ([h["se"], h["muh"], h["tak"]] if h.get("muh") else [[j[0], j[1] - 9] for j in h["jagah"]] + [j[:2] for j in h["jagah"]] if h.get("jagah") else [p for q in h.get("poly") or [] for p in (q, [max(2, q[0] - 20 * h["disha"][0]), max(3, q[1] - 20 * h["disha"][1] / .5625)])])]      # (and the light as it comes)
    for d in t.get("dher") or []:                  # what is counted or heaped in this line: three drops put in the free corner were cut by a lean to the plant beside them (11.10.4 b, line 6, 1 January 2027)
        wide, high = heap_size(d, len(d.get("spots") or []))
        out += [near(q, wide / 2, high / 2) for q in d.get("spots") or []]
    boxes = {p.get("id"): p.get("box") for p in layers or [] if len(p.get("box") or []) == 4}
    for name in [a.get("part") for a in t.get("acts") or []] + list(t.get("focus") or []):
        if boxes.get(name):
            out.append([float(v) for v in boxes[name]])
    return [b for b in out if b]


def resting_after(t: dict, resting: dict) -> dict:
    """The big molecules resting on the screen after a line (one of each kind, at the end of its last trip or where its
    meeting made it), the ones a meeting of the line took gone: they stay on the picture through the next lines (job b1,
    11.6.3d: NADP⁺ brought in on L7 stood at the right edge until L10, cut by every later lean)."""
    out = dict(resting)
    for r in t.get("reacts") or []:
        for i in r.get("inputs") or []:
            out.pop(str(i.get("what") or ""), None)
    for m in t.get("moves") or []:
        what = str(m.get("what") or "")
        if what in BIG and not m.get("loop") and m.get("points"):
            box = near(m["points"][-1], *molecule_size(what))
            if box:
                out[what] = box
    for r in t.get("reacts") or []:
        for o in r.get("outputs") or []:
            what = str(o.get("what") or "")
            if what in BIG:
                box = near(o.get("to") or [], *molecule_size(what))
                if box:
                    out[what] = box
    return out


def keep_in_frame(shot: dict, turn: float) -> None:
    """Every line's zoom and camera track of one shot of the player's data held to what the camera must keep (module
    doc). A shot's picture (a data: URI in "img") gives its content box once, kept in shot["frame"]["content"]."""
    frame = dict(shot.get("frame") or {})
    if "content" not in frame and str(shot.get("img") or "").startswith("data:"):
        found = content_box(shot["img"])
        if found:
            frame["content"] = found
    if frame:
        shot["frame"] = frame
    layers = shot.get("parts") or []
    base = [list(b) for b in frame.get("things") or []] + [[float(v) for v in p["box"]] for p in layers
                                                            if len(p.get("box") or []) == 4]
    whole = subject_of(frame)
    if whole:
        base.append(whole)
    marks, resting = {}, {}
    for t in shot.get("sentences") or []:
        for u in t.get("unsketch") or []:
            marks.pop(u.get("id"), None)
        for item in t.get("sketch") or []:
            box = mark_box(item)
            if box:
                marks[item.get("id")] = box
        keep = base + list(marks.values()) + list(resting.values()) + line_things(t, layers)
        resting = resting_after(t, resting)

        def fit(c: dict) -> dict:
            asked = max(1.0, min(turn, float(c.get("scale") or 1)))
            if asked <= 1.0:
                return c
            x0 = float(50 if c.get("x") is None else c["x"])
            y0 = float(50 if c.get("y") is None else c["y"])
            x, y, s = frame_fit(x0, y0, asked, keep)
            if s >= asked - 1e-9:
                return dict(c, x=x, y=y, scale=s)
            if s < LEAN_MIN <= asked:              # too small a lean to be a closer look: the light points instead
                if c.get("quiet") and s >= 1.02:   # a pause's slow turn may be this small: the picture breathes, cut nowhere
                    return dict(c, x=x, y=y, scale=s, light=1)
                return dict(c, x=round(x0, 1), y=round(y0, 1), scale=1.0, light=1)
            return dict(c, x=x, y=y, scale=s)
        if t.get("zoom"):
            t["zoom"] = fit(dict(t["zoom"]))
        if t.get("track"):
            t["track"] = [fit(dict(c)) for c in t["track"]]
