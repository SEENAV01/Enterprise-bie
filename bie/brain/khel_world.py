"""Part 6, step 5, part 2: a game's world built by code from a film's picture, its map and the brain's points.

The brain names what the game needs (places, regions, the pair's spots, the parts that move, whose face goes where, the
camera's views as groups of places), each as a point on the picture or as a name the film's map already holds; code
does the rest, the same way for every section:
- each place's area from the film map's areas, or from BIE's eyes (``bie.brain.aankh.areas``: SAM where it runs, else a
  grow over the place's colour), and from the area its drop reach;
- a name chip beside each place where it covers no other place and no other chip;
- a face on the upper part of each speaking place's area, sized by the area;
- a region's bead slots spread inside its area(s), clear of the places;
- each view's box around its places (and their chips);
- a carrier's sprite and the plate under it, and a turning part's roll, from BIE's part cutter (``vm_studio.cut_parts``:
  SAM + LaMa on the studio machine) when it has cut them.
Every point in the plan is a percent of the frame (x from the left, y from the top); the world is in map units (the
picture 1600 x 900), as the khel player reads it.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

PLAN = "bie.khel-world/1"
UX, UY = 16.0, 9.0        # map units per percent
CHIP_H = 38.0
OWN_AREA = 6.0        # percent of the frame: an area bigger than this is a field (stroma, lumen), not one thing
CAM_MIN_W = 760.0     # map units: a view never zooms in past about twice
PAIR_NEAR = 260.0     # map units: a pair spot this near a view's place is in that view
POOL_R = 8.0          # percent of the width: a pool on open ground holds its beads this near its point
PHONE_H = 720         # map units: the most of the picture's height a phone in landscape shows with the whole width
EDGE, EDGE_TOP = 60.0, 150.0   # beads keep off the picture's edges (the top one has the score bar over it)


def units(p) -> list:
    return [round(float(p[0]) * UX, 1), round(float(p[1]) * UY, 1)]


def _box_units(box) -> list:
    return [box[0] * UX, box[1] * UY, box[2] * UX, box[3] * UY]


def _overlap(a, b, pad=0.0) -> bool:
    return not (a[2] + pad <= b[0] or b[2] + pad <= a[0] or a[3] + pad <= b[1] or b[3] + pad <= a[1])


def _inside(poly, x, y) -> bool:
    n, c = len(poly), False
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / ((y2 - y1) or 1e-9) + x1:
            c = not c
    return c


def chip_width(name: str) -> float:
    return 18 + len(name) * 13.2


def plan_problems(plan: dict, film_world: dict | None = None) -> list:
    """What is wrong with the brain's world plan, named exactly."""
    P = []
    if plan.get("schema") != PLAN:
        P.append(f"world plan: schema must be {PLAN!r}")
    at = (film_world or {}).get("at") or {}
    ids = set()
    for p in plan.get("places") or []:
        if not p.get("id") or not p.get("name"):
            P.append(f"place {p}: needs id and name")
            continue
        ids.add(p["id"])
        if p.get("film") and p["film"] not in at:
            P.append(f"place {p['id']}: the film map has no {p['film']!r} (it has: {', '.join(sorted(at))})")
        if not p.get("film") and not _pt(p.get("at")):
            P.append(f"place {p['id']}: needs at [x, y] in percent of the picture, or film: a name of the film's map")
    for r in plan.get("regions") or []:
        ids.add(r.get("id"))
        if not r.get("id") or not r.get("name") or not [q for q in r.get("at") or [] if _pt(q)]:
            P.append(f"region {r.get('id')}: needs id, name and at: [[x, y], ...] (one point per side)")
    kit = set(json.loads((Path(__file__).resolve().parent / "molecule_kit.json").read_text(encoding="utf-8"))["molecules"])
    for r in plan.get("regions") or []:
        if r.get("bead") and r["bead"] not in kit:
            P.append(f"region {r.get('id')}: bead {r['bead']!r} is not in BIE's molecule kit ({', '.join(sorted(kit))})")
    for part in plan.get("parts") or []:
        if part.get("kind") not in ("carrier", "turn") or not _pt(part.get("at")) or not part.get("id"):
            P.append(f"part {part.get('id')}: needs id, kind carrier or turn, and at [x, y]")
    for who, where in (plan.get("faces") or {}).items():
        if not (_pt(where) or where in ids):
            P.append(f"face {who}: {where!r} is neither a place nor a point")
    for cam, group in (plan.get("cams") or {}).items():
        for g in group:
            if g not in ids and g not in ((plan.get("pair") or {}).get("spots") or {}):
                P.append(f"cam {cam}: {g!r} is not a place, region or pair spot")
    pair = plan.get("pair") or {}
    if pair:
        for k, v in (pair.get("spots") or {}).items():
            if not (_pt(v) or v in ids):
                P.append(f"pair spot {k}: {v!r} is neither a place nor a point")
        if pair.get("start") not in (pair.get("spots") or {}):
            P.append("pair: start must be one of its spots")
    return P


def _pt(v):
    return v if isinstance(v, (list, tuple)) and len(v) == 2 and all(isinstance(c, (int, float)) for c in v) else None


def build(plan: dict, picture: Path, *, film_world: dict | None = None, cutter=None, cut: dict | None = None,
          assets: Path | None = None, report: list | None = None) -> dict:
    """The khel form's ``world`` from the brain's plan. ``film_world``: the film map's world for this picture (its named
    points and areas); ``cut``: the part cutter's result for the plan's parts ({part id: {"file": png with alpha, "box":
    [x0, y0, x1, y1] percent}, "plate": the picture with them taken out}); ``assets``: where the world's files go (the
    picture's path in the world is relative to it)."""
    from PIL import Image
    from . import aankh
    film_world = film_world or {}
    fat, fareas = film_world.get("at") or {}, film_world.get("areas") or {}
    rgb = aankh.load(picture)
    # the points: from the film's map where the plan names it, else the brain's own
    pts, names = {}, {}
    for p in plan.get("places") or []:
        pts[p["id"]] = list(fat[p["film"]]) if p.get("film") else list(p["at"])
        names[p["id"]] = p.get("film")
    want = {k: v for k, v in pts.items() if not (names.get(k) and names[k] in fareas)}
    found = aankh.areas(rgb, want, cutter) if want else {}
    area = {k: (fareas[names[k]] if names.get(k) in fareas else found.get(k)) for k in pts}
    try:
        pic = str(picture.resolve().relative_to(assets.resolve())) if assets else picture.name
    except ValueError:
        pic = picture.name
    world = {"picture": pic, "size": [1600, 900], "paper": paper(rgb), "light": bool(plan.get("light")), "places": {},
             "regions": {}, "cams": {}, "faces": {}, "parts": {}}
    boxes = {}
    for p in plan.get("places") or []:
        k = p["id"]
        x, y = units(pts[k])
        a = area.get(k)
        if a and a.get("share", 0) > OWN_AREA:
            a = None          # a field this big is the ground the place stands on, not the place
        if a and not p.get("hidden"):
            b = _box_units(a["box"])
            r = max(40.0, min(140.0, 0.45 * max(b[2] - b[0], b[3] - b[1])))
            x, y = round((b[0] + b[2]) / 2, 1), round((b[1] + b[3]) / 2, 1)   # a film's named point is where its arrow lands; the game's place is the thing's middle
        else:
            r = float(p.get("r") or 50)
            b = [x - r, y - r, x + r, y + r]
        boxes[k] = b
        place = {"x": x, "y": y, "r": round(r, 1), "name": p["name"]}
        if p.get("aliases"):
            place["aliases"] = p["aliases"]
        if p.get("hidden"):
            place["hidden"] = True
        if p.get("wall"):      # a barrier a wrong shot hits (Navin, 14 December 2026): its lines, gaps left open
            place["wall"] = True
            place["paths"] = [[[round(c, 1) for c in units(q)] for q in line if _pt(q)] for line in p.get("paths") or []]
            if p.get("thick"):
                place["thick"] = float(p["thick"])
        world["places"][k] = place
    # name chips: below, above, right or left of the place, on the picture, clear of other places and chips; a place
    # that speaks keeps the space above its face for its speech bubble
    taken, speaks = [], {w for w in (plan.get("faces") or {}).values() if isinstance(w, str)}
    for p in plan.get("places") or []:
        k = p["id"]
        if p.get("hidden"):
            continue
        place, b, w = world["places"][k], boxes[k], chip_width(p["name"])
        if _pt(p.get("label")):
            lx, ly = units(p["label"])
        else:
            cx = (b[0] + b[2]) / 2
            cands = [(cx, b[3] + 26), (cx, b[1] - 26), (b[2] + w / 2 + 10, (b[1] + b[3]) / 2), (b[0] - w / 2 - 10, (b[1] + b[3]) / 2)]
            best, bad = cands[0], 1e9
            for i, (lx, ly) in enumerate(cands):
                r = [lx - w / 2, ly - CHIP_H / 2, lx + w / 2, ly + CHIP_H / 2]
                score = i * 2.0 + (30 if i == 1 and k in speaks else 0)
                if r[0] < 8 or r[2] > 1592 or r[1] < 8 or r[3] > 892:
                    score += 100
                score += sum(10 for o, ob in boxes.items() if o != k and _overlap(r, ob))
                score += sum(40 for t in taken if _overlap(r, t, 6))
                if score < bad:
                    best, bad = (lx, ly), score
            lx, ly = best
        place["label"] = [round(lx, 1), round(ly, 1)]
        taken.append([lx - w / 2, ly - CHIP_H / 2, lx + w / 2, ly + CHIP_H / 2])
    # faces on the upper part of a speaker's area, sized by it
    for who, where in (plan.get("faces") or {}).items():
        if _pt(where):
            x, y = units(where)
            world["faces"][who] = [x, y, float((plan.get("face_scale") or {}).get(who, 1.2))]
        else:
            b = boxes[where]
            w = b[2] - b[0]
            world["faces"][who] = [round((b[0] + b[2]) / 2, 1), round(b[1] + 0.25 * (b[3] - b[1]), 1),
                                   float((plan.get("face_scale") or {}).get(who, round(max(.8, min(1.45, w / 115)), 2)))]
    # regions: their areas, slots spread inside, clear of places
    for r in plan.get("regions") or []:
        rp = {f"{r['id']}#{i}": list(q) for i, q in enumerate(r["at"])}
        ra = {}
        named = r.get("film")
        if named and named in fareas:
            ra[f"{r['id']}#0"] = fareas[named]
        rest = {k: v for k, v in rp.items() if k not in ra}
        if rest:
            ra.update(aankh.areas(rgb, rest, cutter))
        # a point on open ground has no area of its own (the eyes grow none over the plain field it stands on): its
        # beads wait in a disc round it (``r``, percent of the width), so two pools on one open field stay apart
        # (job kf1's RuBisCO picture: open stroma left of the enzyme)
        for k, q in rp.items():
            if k not in ra:
                rad = float(r.get("r") or POOL_R) / 100 * 1600
                ra[k] = {"poly": [[(q[0] * UX + rad * math.cos(t * math.pi / 12)) / UX, (q[1] * UY + rad * math.sin(t * math.pi / 12)) / UY]
                                  for t in range(24)],
                         "box": [(q[0] * UX - rad) / UX, (q[1] * UY - rad) / UY, (q[0] * UX + rad) / UX, (q[1] * UY + rad) / UY]}
        cands = []
        for k, a in ra.items():
            poly = [units(q) for q in a["poly"]]
            b = _box_units(a["box"])
            step = 58.0
            y = max(b[1] + step / 2, EDGE_TOP)
            while y < min(b[3], 900 - EDGE):
                x = max(b[0] + step / 2, EDGE)
                while x < min(b[2], 1600 - EDGE):
                    if _inside(poly, x, y) and not any(_overlap([x - 30, y - 30, x + 30, y + 30], pb) for pb in boxes.values()):
                        cands.append([round(x, 1), round(y, 1)])
                    x += step
                y += step
        start = units(r["at"][0])
        slots = []
        if cands:
            first = min(cands, key=lambda c: math.hypot(c[0] - start[0], c[1] - start[1]))
            slots.append(first)
            while len(slots) < min(14, len(cands)):
                nxt = max((c for c in cands if c not in slots), key=lambda c: min(math.hypot(c[0] - s[0], c[1] - s[1]) for s in slots))
                slots.append(nxt)
        if not slots:
            slots = [units(q) for q in r["at"]]
        world["regions"][r["id"]] = {"name": r["name"], "at": start, "points": [units(q) for q in r["at"]], "slots": slots}
        if r.get("bead"):                         # what this field's beads are (H⁺ unless the plan says): CO₂, ATP...
            world["regions"][r["id"]]["bead"] = r["bead"]
        if _pt(r.get("label")):
            world["regions"][r["id"]]["label"] = units(r["label"])
        boxes[r["id"]] = [min(s[0] for s in slots) - 30, min(s[1] for s in slots) - 30, max(s[0] for s in slots) + 30, max(s[1] for s in slots) + 30]
    # the pair's spots
    if plan.get("pair"):
        pr = plan["pair"]
        spots = {}
        for k, v in (pr.get("spots") or {}).items():
            spots[k] = units(v) if _pt(v) else [world["places"][v]["x"], world["places"][v]["y"]]
        world["pair"] = {"id": pr["id"], "mark": pr.get("mark", "2e⁻"), "start": pr["start"], "spots": spots}
    # views: a box around each group of places (and their chips), with room for the speech bubbles; a phone in landscape
    # (about 2.2 : 1) shows a view whole only if it is at most PHONE_H high, so a group that needs more is named
    spots = ((world.get("pair") or {}).get("spots") or {})
    for cam, group in (plan.get("cams") or {}).items():
        bs = [boxes[g] for g in group if g in boxes] + [[world["places"][g]["label"][0] - 60, world["places"][g]["label"][1] - 20,
                                                          world["places"][g]["label"][0] + 60, world["places"][g]["label"][1] + 20]
                                                         for g in group if g in world["places"] and "label" in world["places"][g]]
        # the pair where it may stand beside these places (a spot named in the group, or one this near a place of it),
        # with its own height above it: a learner drags what they can see
        near = [xy for k, xy in spots.items() if k in group or any(
            g in world["places"] and math.hypot(xy[0] - world["places"][g]["x"], xy[1] - world["places"][g]["y"]) < PAIR_NEAR
            for g in group)]
        bs += [[x - 70, y - 90, x + 70, y + 50] for x, y in near]
        x0, y0, x1, y1 = min(b[0] for b in bs), min(b[1] for b in bs), max(b[2] for b in bs), max(b[3] for b in bs)
        if y1 - y0 > PHONE_H and report is not None:
            report.append(f"cam {cam}: its places span {round(y1 - y0)} of the picture's 900 in height; a phone shows at most "
                          f"{PHONE_H} at once, so split it into two views")
        w = min(1600.0, max(CAM_MIN_W, (x1 - x0) * 1.3 + 100))
        h = min(float(PHONE_H), max(y1 - y0 + 100, w / 2.4))
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        bx, by = min(max(0.0, cx - w / 2), 1600 - w), min(max(0.0, cy - h / 2), 900 - h)
        world["cams"][cam] = [round(bx), round(by), round(w), round(h)]
    # moving parts, from the cutter; a part it did not cut gets a stand-in cut along its area (or a disc round its point),
    # named in the report; with no folder to write to (the maker's check) each part is only named, with its box
    plate = Image.open(cut["plate"]).convert("RGB") if cut and cut.get("plate") else None
    for part in plan.get("parts") or []:
        got = ((cut or {}).get("parts") or {}).get(part["id"])
        if not got:
            a = area.get(part["id"]) if part["id"] in area and (area.get(part["id"]) or {}).get("share", 99) <= OWN_AREA else None
            if assets is None:
                b = _box_units(a["box"]) if a else [*(v - 50 for v in units(part["at"])), *(v + 50 for v in units(part["at"]))]
                world["parts"][part["id"]] = _stub(part, b)
                continue
            got = stand_in(part, picture, a, assets)
            if plate is None:
                plate = Image.open(got["plate"]).convert("RGB")
            if report is not None:
                report.append(f"part {part['id']}: not cut by the part cutter; a stand-in cut along "
                              f"{'its area' if a else 'a disc round its point'} plays instead")
        if assets is not None:
            b = _box_units(got["box"])
            sprite = Path(got["file"])
            name = f"part-{part['id']}.png"
            Image.open(sprite).convert("RGBA").save(assets / name)
            spec = {"kind": part["kind"]}
            plate_spec = None
            if plate is not None and part["kind"] == "carrier":
                W, H = plate.size
                m = 6
                crop = (max(0, int(b[0] / 1600 * W) - m), max(0, int(b[1] / 900 * H) - m), min(W, int(b[2] / 1600 * W) + m), min(H, int(b[3] / 900 * H) + m))
                pname = f"plate-{part['id']}.png"
                plate.crop(crop).save(assets / pname)
                plate_spec = {"src": pname, "x": round(crop[0] / W * 1600, 1), "y": round(crop[1] / H * 900, 1),
                              "w": round((crop[2] - crop[0]) / W * 1600, 1), "h": round((crop[3] - crop[1]) / H * 900, 1)}
            if part["kind"] == "carrier":
                spec.update({"src": name, "w": round(b[2] - b[0], 1), "h": round(b[3] - b[1], 1), "home": [round((b[0] + b[2]) / 2, 1), round((b[1] + b[3]) / 2, 1)],
                             "who": part.get("who", part["id"])})
                if _pt(part.get("face")):
                    spec["face"] = [round(part["face"][0] * UX, 1), round(part["face"][1] * UY, 1), float(part.get("face_scale", .64))]
            else:
                # a turning part: code turns the cut sprite like a drum, row by row, into spin frames (the strip the
                # player already plays); the frames keep the sprite's outline, so the picture under it never shows
                n = int(part.get("n", 16))
                strip = spin_strip(Image.open(sprite).convert("RGBA"), n)
                sname = f"spin-{part['id']}.webp"
                strip.save(assets / sname, lossless=False, quality=88)
                spec["strip"] = {"src": sname, "n": n, "x": round(b[0], 1), "y": round(b[1], 1), "w": round(b[2] - b[0], 1),
                                 "h": round(b[3] - b[1], 1)}
                spec["plate"] = {"src": name, "x": spec["strip"]["x"], "y": spec["strip"]["y"], "w": spec["strip"]["w"],
                                 "h": spec["strip"]["h"]}
            if plate_spec:
                spec["plate"] = plate_spec
            world["parts"][part["id"]] = spec
    world["cams"].setdefault("all", [0, 0, 1600, 900])
    return world


def cut_request(plan: dict, picture: Path, film_world: dict | None, folder: Path, threads: int = 2) -> dict:
    """The part cutter's request for the plan's parts (``tools/picture_parts_worker.py``: SAM + LaMa on the studio
    machine): each part pointed at its point, boxed by its area where the film's map has one; a carrier moves (so the
    picture needs a plate under it)."""
    fat, fareas = (film_world or {}).get("at") or {}, (film_world or {}).get("areas") or {}
    films = {p["id"]: p.get("film") for p in plan.get("places") or []}
    parts = []
    for part in plan.get("parts") or []:
        a = fareas.get(films.get(part["id"]) or "")
        box = list(a["box"]) if a and a.get("share", 99) <= OWN_AREA else []
        parts.append({"id": part["id"], "inside": [list(part["at"])], "outside": [], "box": box,
                      "moves": part["kind"] == "carrier", "molecule": False})
    return {"threads": threads, "out": str(folder), "shots": [{"id": "khel", "image": str(picture), "parts": parts}]}


def cut_from_result(result: dict) -> tuple[dict, list]:
    """The cutter's result as ``build`` takes it ({"parts": {id: {"file", "box"}}, "plate": path}), and the parts it
    could not cut cleanly, each with its reason."""
    cut, problems = {"parts": {}, "plate": None}, []
    if result.get("error"):
        problems.append(f"the cutter failed: {str(result['error'])[:160]}")
    for row in result.get("shots") or []:
        if row.get("error"):
            problems.append(f"the cutter failed on the picture: {str(row['error'])[:160]}")
        for got in row.get("layers") or []:
            if got.get("problems") or not got.get("file"):
                problems.append(f"part {got.get('id')}: {'; '.join(got.get('problems') or ['no cut'])}")
            else:
                cut["parts"][got["id"]] = {"file": got["file"], "box": got["box"]}
        if row.get("plate"):
            cut["plate"] = row["plate"]
    return cut, problems


POINT_ARGS = ("from", "to", "at", "via", "drop", "rider_to")


def place_form(form: dict, world: dict) -> dict:
    """The maker's form made ready for the player: with ``"units": "percent"`` every point the form writes ([x, y], a
    percent of the picture, as the film's maps give them) becomes map units, and a question's pad written as ``at``: a
    place, region or pair spot, sits on it. The world goes in as ``world``."""
    import copy
    f = copy.deepcopy(form)
    pct = f.pop("units", None) == "percent"
    f["world"] = world

    def pt(v):
        return units(v) if pct and _pt(v) else v

    def where(v):
        if _pt(v):
            return pt(v)
        if v in world.get("places", {}):
            return [world["places"][v]["x"], world["places"][v]["y"]]
        if v in world.get("regions", {}):
            return list(world["regions"][v]["at"])
        if v in ((world.get("pair") or {}).get("spots") or {}):
            return list(world["pair"]["spots"][v])
        return None

    for b in f.get("beats") or []:
        for a in b.get("do") or []:
            for arg in (a.values() if isinstance(a, dict) else []):
                if not isinstance(arg, dict):
                    continue
                for k in POINT_ARGS:
                    if k in arg:
                        arg[k] = pt(arg[k])
                if isinstance(arg.get("out"), dict) and "to" in arg["out"]:
                    arg["out"]["to"] = pt(arg["out"]["to"])
        if "from" in b:
            b["from"] = pt(b["from"])
        if isinstance(b.get("show"), list):
            b["show"] = [where(q) or q for q in b["show"]]
        for pad in b.get("pads") or []:
            if "at" in pad:
                got = where(pad.pop("at"))
                if got:
                    pad["x"], pad["y"] = got
            elif pct and isinstance(pad.get("x"), (int, float)) and isinstance(pad.get("y"), (int, float)):
                pad["x"], pad["y"] = units([pad["x"], pad["y"]])
    return f


def _stub(part: dict, b: list) -> dict:
    """A part as the maker's check sees it: its kind and its box, no picture."""
    box = {"x": round(b[0], 1), "y": round(b[1], 1), "w": round(b[2] - b[0], 1), "h": round(b[3] - b[1], 1)}
    if part["kind"] == "carrier":
        return {"kind": "carrier", "src": "", "w": box["w"], "h": box["h"], "who": part.get("who", part["id"]),
                "home": [round((b[0] + b[2]) / 2, 1), round((b[1] + b[3]) / 2, 1)],
                **({"face": [round(part["face"][0] * UX, 1), round(part["face"][1] * UY, 1), .64]} if _pt(part.get("face")) else {})}
    return {"kind": "turn", "strip": dict(box, src="", n=1), "plate": dict(box, src="")}


def stand_in(part: dict, picture: Path, area: dict | None, folder: Path) -> dict:
    """A part the cutter did not cut, cut by code: along its area's outline, or a disc round its point; and a plate with
    the hole softly filled from around it. Returns what the cutter would ({"file", "box", "plate"})."""
    from PIL import Image, ImageDraw, ImageFilter
    img = Image.open(picture).convert("RGB")
    W, H = img.size
    mask = Image.new("L", img.size, 0)
    d = ImageDraw.Draw(mask)
    if area:
        d.polygon([(q[0] / 100 * W, q[1] / 100 * H) for q in area["poly"]], fill=255)
    else:
        cx, cy, r = part["at"][0] / 100 * W, part["at"][1] / 100 * H, float(part.get("r") or 3.2) / 100 * W
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=255)
    bb = mask.getbbox() or (0, 0, 1, 1)
    sprite = img.convert("RGBA")
    sprite.putalpha(mask.filter(ImageFilter.GaussianBlur(1.2)))
    f = folder / f"standin-{part['id']}.png"
    sprite.crop(bb).save(f)
    soft = img.filter(ImageFilter.GaussianBlur(max(6, (bb[2] - bb[0]) // 3)))
    plate = img.copy()
    plate.paste(soft, (0, 0), mask.filter(ImageFilter.MaxFilter(5)))
    pf = folder / f"standin-plate-{part['id']}.png"
    plate.save(pf)
    return {"file": str(f), "plate": str(pf),
            "box": [bb[0] / W * 100, bb[1] / H * 100, bb[2] / W * 100, bb[3] / H * 100]}


def _drum(a, soft, phi: float):
    """The sprite (float RGBA rows) turned ``phi`` about its upright axis, each row a drum's band."""
    import numpy as np
    frame = a.copy()
    for y in range(a.shape[0]):
        xs = np.nonzero(a[y, :, 3] > 24)[0]
        if len(xs) < 3:
            continue
        x0, x1 = xs[0], xs[-1]
        c, R = (x0 + x1) / 2.0, max(1.0, (x1 - x0) / 2.0)
        th = np.arcsin(np.clip((np.arange(x0, x1 + 1) - c) / R, -1, 1)) + phi
        th = (th + math.pi) % (2 * math.pi) - math.pi
        th = np.where(th > math.pi / 2, math.pi - th, np.where(th < -math.pi / 2, -math.pi - th, th))
        sx = c + R * np.sin(th)
        src = np.clip(np.round(sx).astype(int), x0, x1)
        mix = np.clip((0.6 - np.abs(np.gradient(sx))) / 0.6, 0, 1)[:, None]      # a band's thin edge come round: soften
        frame[y, x0:x1 + 1, :3] = a[y, src, :3] * (1 - mix) + soft[y, src, :3] * mix
    return frame


def spin_strip(sprite, n: int = 16, step: float = math.pi / 3):
    """``n`` frames of a part turning about its upright axis, side by side, looping without a jump: each frame is the
    sprite turned on by up to ``step`` (one lump of a lumpy part), fading into the sprite turned back by the rest, so
    frame n would be frame 0 again. A short turn keeps the sprite's own surface in view; frame 0 is the sprite itself."""
    import numpy as np
    from PIL import Image
    a = np.asarray(sprite.convert("RGBA")).astype(np.float32)
    h, w = a.shape[:2]
    soft = a.copy()
    for k in (1, 2, 3):
        soft[k:] += a[:-k]
        soft[:-k] += a[k:]
    soft /= 7.0
    out = np.zeros((h, w * n, 4), np.float32)
    for f in range(n):
        p = f / n
        frame = a if f == 0 else _drum(a, soft, p * step) * (1 - p) + _drum(a, soft, -(1 - p) * step) * p
        out[:, f * w:(f + 1) * w] = frame
        out[:, f * w:(f + 1) * w, 3] = a[:, :, 3]
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGBA")


def paper(rgb) -> str:
    """The colour around the picture (its border's median), so a view past the picture's edge looks like the same page."""
    import numpy as np
    a = np.asarray(rgb)
    edge = np.concatenate([a[:4].reshape(-1, 3), a[-4:].reshape(-1, 3), a[:, :4].reshape(-1, 3), a[:, -4:].reshape(-1, 3)])
    r, g, b = (int(v) for v in np.median(edge, axis=0))
    return f"#{r:02x}{g:02x}{b:02x}"
