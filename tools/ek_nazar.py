"""Where everything is in a film's pictures, by one look each (31 December 2026).

Until now the film's maker opened a session for it: he read every picture beside its ruled copy and wrote maps.json, 2.5 minutes and three million tokens for the one picture of job bi5-a, 8 minutes for the seven of kf2. The games
have done the same by one question to the eyes that drew the picture since 29 December (``vm_khel_tasveer``: twenty seconds a picture). This is that question for a film's world: the names it must hold, the ways things go along,
the parts that act, what flows, and where words may stand. BIE's own eyes then find every outline from these points, as before (``bie/brain/aankh.py``).

What it does not take on goes to the maker as before, and says why: frames of a grid, a world that is turned to line up with an analogy, air that a smell fills. So does a picture in
which a name was not found, or whose answer does not hold together: ``padho`` reads it against itself (a way has points in order; a part's points lie in its box; words stand on no part)."""
from __future__ import annotations

import json
import re
from pathlib import Path

_SPOT = {"type": "object", "additionalProperties": False, "required": ["x", "y"], "properties": {"x": {"type": "number"}, "y": {"type": "number"}}}
_LIST = {"type": "array", "items": _SPOT}
SCHEMA = {"type": "object", "additionalProperties": False, "required": ["kind", "places", "parts", "people", "levels", "flow", "clear", "wrong"], "properties": {
    "kind": {"type": "string", "enum": ["photo", "cutaway"]},
    "places": {"type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["name", "seen", "ordered", "points"], "properties": {"name": {"type": "string"}, "seen": {"type": "boolean"}, "ordered": {"type": "boolean"}, "points": _LIST}}},
    "parts": {"type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["name", "seen", "ordered", "view", "looks", "box", "inside", "outside"], "properties": {
        "name": {"type": "string"}, "seen": {"type": "boolean"}, "ordered": {"type": "boolean"}, "view": {"type": "string", "enum": ["front", "side", ""]}, "looks": {"type": "string"}, "box": {"type": "array", "items": {"type": "number"}}, "inside": _LIST, "outside": _LIST}}},
    "people": {"type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["face", "mouth", "voice"], "properties": {"face": _SPOT, "mouth": _SPOT, "voice": {"type": "string", "enum": ["man", "woman"]}}}},
    "levels": {"type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["name", "y"], "properties": {"name": {"type": "string"}, "y": {"type": "number"}}}},
    "flow": _LIST, "clear": _LIST, "wrong": {"type": "string"}}}
POOCHHO = """The picture is attached. It was drawn from this order: {order}
A film is made on it: BIE's code moves things from place to place in it, lights them and writes names beside them, so every point must lie where the thing really is in THIS picture, not where the order wanted it. All numbers are percent
of the picture's width (x) and height (y), from the top left.
places: for each name below its points. A thing or a space: ONE point well inside it (a balloon: its middle, not its knot; a space: where it is widest; a membrane or a skin: on it), on nothing else that stands before it. A way, a slope, a
road, a chain, a row: four to eight points along its middle, in the order in which one goes along it, every bend and every piece of it. A name that says what is done there ("get off at the middle station") is the spot where it is done.
seen is false only when nothing in the picture can be meant. ordered: does the order ask for it to be painted, in these or in other words (the names are Hindi in Latin letters or English)? The list also holds what BIE's code draws itself
(arrows, counts, small things that move, words such as "more" and "less"): for those both are false. name: exactly as it stands here, up to the "=".
{names}
parts: for each of these the picture's own thing is cut out and moved: {parts}. view: is it seen from the front or the side. looks: what it looks like, in one English line. box: [left, top, right, bottom], the smallest upright box round
the whole of it. inside: five points on it, spread over all of it. outside: six points close round it that are not on it. seen and ordered as above.
people: {people}
levels: {levels}
flow: {flow}
clear: three empty spots for a word, far from each other, on no thing named above.
kind: photo when it looks like a real place, cutaway when it shows the inside of something.
wrong: one short line when the picture shows something false for its order (a thing that is missing, doubled, of another kind, or on the other side of a thing it was to stand beside), else empty. That a thing stands higher, lower, nearer or farther
than the order said is no fault: the film takes it from where it is."""
KHISKA = re.compile(r"(?i)\b(?:lower|higher|left|right|up|down|closer|farther|further|nearer|off|away|position\w*|placed|shifted|offset)\b[^.;]*\b(?:than|from|to) (?:was |is |the )?(?:order\w*|request\w*|ask\w*|specif\w*|position)")      # it is there, only not just where the order put it
GALAT = re.compile(r"(?i)\b(?:missing|absent|no|not|none|doubl\w*|two|extra|instead|wrong side|other side|opposite|swapp\w*|merged|joined|upside|mirror\w*|text|letter\w*|number\w*)\b")


def seedha(need: dict, grid: bool = False) -> str:
    """"" when one look is enough for this world, else why not."""
    for key, why in (("air", "a smell fills the air"), ("turn_after", "it is turned to line up with an analogy")):
        if need.get(key):
            return why
    return "frames of a grid" if grid else ""


def poochho(need: dict, order: str) -> str:
    parts, kahan = [str(p) for p in need.get("parts") or []], need.get("kahan") or {}
    return POOCHHO.format(order=" ".join(str(order).split())[:1800], names="\n".join(f"- {n}" + (f" = {kahan[n]}" if kahan.get(n) else "") for n in need.get("names") or []), parts=", ".join(parts) if parts else "none, so parts is []",
                          people="for each person whose face is seen: the middle of the face, the mouth, man or woman" if need.get("people") else "none is needed, so people is []",
                          levels="the two levels of water (or of what fills the thing): what each is of, and its height y" if need.get("levels") else "none is needed, so levels is []",
                          flow=f"\"{need['flow']}\": four to eight points along the way it takes through the picture, in order" if need.get("flow") else "nothing flows, so flow is []")


def _spots(rows) -> list:
    return [[round(float(q["x"]), 1), round(float(q["y"]), 1)] for q in rows or [] if isinstance(q, dict) and all(isinstance(q.get(k), (int, float)) and 0 <= q[k] <= 100 for k in "xy")]


def padho(got: dict, need: dict, picture: str) -> tuple:
    """(the world's map as ``maps.json`` holds it, [what does not hold in the answer]). A name that is not in the picture is a fault only when the picture was to hold it: the lists of a film's form are full of what BIE's code draws itself
    ("more", an arrow, a count), and the film's form says afterwards which of its names have no place."""
    got, bad = got if isinstance(got, dict) else {}, []
    naam = lambda row: str(row.get("name") or "").split(" = ")[0].strip()
    apna = {key: {naam(r) for r in got.get(key) or [] if not r.get("seen") and r.get("ordered") is False} for key in ("places", "parts")}
    at, names, parts = {}, [str(n) for n in need.get("names") or []], [str(p) for p in need.get("parts") or []]
    for row in got.get("places") or []:
        spots = _spots(row.get("points"))
        if row.get("seen") and naam(row) in names and spots:
            at[naam(row)] = spots if len(spots) > 1 else spots[0]
    bad += [f"{n}: not found in the picture" for n in names if n not in at and n not in apna["places"]]
    bad += [] if at or not names else ["none of its names is in the picture"]
    out = {"picture": picture, "type": got.get("kind") if got.get("kind") in ("photo", "cutaway") else "cutaway", "at": at}
    cut = []
    for row in got.get("parts") or []:
        name, box = naam(row), row.get("box") or []
        if name not in parts or not row.get("seen"):
            continue
        ins, outs = _spots(row.get("inside")), _spots(row.get("outside"))
        ok = len(box) == 4 and all(isinstance(v, (int, float)) and 0 <= v <= 100 for v in box) and box[0] < box[2] and box[1] < box[3]
        within = [q for q in ins if ok and box[0] <= q[0] <= box[2] and box[1] <= q[1] <= box[3]]
        if not ok or len(within) < 3:
            bad.append(f"part {name}: " + ("its box is none" if not ok else "its points do not lie in its box"))
            continue
        cut.append({"id": "".join(c if c.isascii() and c.isalnum() else "_" for c in str(name).lower()).strip("_") or f"hissa_{len(cut) + 1}", "name": name, "seen": row.get("view") or "", "looks": str(row.get("looks") or name)[:300],
                    "box": [round(float(v), 1) for v in box], "inside": within, "outside": [q for q in outs if q not in within]})
    bad += [f"part {p}: not found in the picture" for p in parts if p not in [c["name"] for c in cut] and p not in apna["parts"]]
    if cut:
        out["parts"] = cut
    out["clear"] = [q for q in _spots(got.get("clear")) if not any(c["box"][0] <= q[0] <= c["box"][2] and c["box"][1] <= q[1] <= c["box"][3] for c in cut)]
    if need.get("people"):
        people = [{"face": _spots([p.get("face")])[0], "mouth": _spots([p.get("mouth")])[0], "voice": p["voice"]} for p in got.get("people") or [] if _spots([p.get("face")]) and _spots([p.get("mouth")]) and p.get("voice") in ("man", "woman")]
        if people:                                                   # a form may ask for faces in a world that has nobody in it (beads that are counted): then there are none
            out["people"] = people
    if need.get("levels"):
        out["levels"] = {str(r["name"]): round(float(r["y"]), 1) for r in got.get("levels") or [] if r.get("name") and isinstance(r.get("y"), (int, float)) and 0 <= r["y"] <= 100}
        bad += [] if len(out["levels"]) > 1 else ["levels: two are needed"]
    if need.get("flow"):
        road = _spots(got.get("flow"))
        if len(road) < 2:
            bad.append("flow: no way for it")
        else:
            out["flow"] = {"what": str(need["flow"]), "points": road}
    wrong = str(got.get("wrong") or "").strip()
    if wrong and not (KHISKA.search(wrong) and not GALAT.search(wrong)):      # "the sugarcane lies lower than ordered": it was drawn once more for that, and thrown away (job bi7-e, 31 December 2026)
        bad.append("the picture itself: " + str(got["wrong"]).strip()[:200])
    return out, bad


def ek(client, model: str, need: dict, order: str, path: Path) -> tuple:
    """(one world's map, [what does not hold], the look's usage)."""
    import vm_studio
    from bie.brain.studio import parse
    reply = client.chat(model=model, messages=[{"role": "user", "content": [{"type": "text", "text": poochho(need, order)}, vm_studio.vision_part(path)]}], schema=SCHEMA)
    found, bad = padho(parse(reply.get("content", "")) or {}, need, path.stem)
    return found, bad, reply.get("usage") or {}


def andar_se(world: str, need: dict, maps: dict) -> dict:
    """{"from": ...} for a world that is a closer look into another: the point of that other picture where this one is (the thing there whose name it carries), {} when none is."""
    from bie.brain.chhaya_film import norm
    home = next((v for k, v in maps.items() if norm(k) == norm(need.get("dive_from"))), None)
    mine = [w for w in norm(world).split() if w not in ("paas", "se", "kareeb", "andar", "ke", "ka", "ki")]
    for name, at in ((home or {}).get("at") or {}).items():
        if any(w in norm(name).split() for w in mine):
            return {"from": {"world": need["dive_from"], "at": at[len(at) // 2] if isinstance(at[0], list) else at}}
    return {}


def dekho(client, model: str, work: Path, *, needs: dict, pictures: dict) -> dict:
    """{"worlds": {world: its map}, "baaki": {world: why the maker is asked}, "usage"} for every world of needs.json. ``pictures``: pictures.json, with the shots' pictures; which shot stands in which world says shots.json."""
    shots = json.loads((work / "shots.json").read_text(encoding="utf-8"))
    asked = {str(p["id"]): p for p in pictures.get("pictures") or []}
    of = {}
    for shot in shots:
        pid = str((pictures.get("shots") or {}).get(shot["id"]) or "")
        if pid and shot.get("world") in needs:
            of.setdefault(shot["world"], pid)
    out, left, usage = {}, {}, {"input_tokens": 0, "output_tokens": 0}
    for world, need in needs.items():
        pid = of.get(world, "")
        row = asked.get(pid) or {}
        path = next((p for ext in ("jpg", "png") for p in [work / "pictures" / f"{pid}.{ext}"] if pid and p.exists()), None)
        why = seedha(need, bool(row.get("grid")) or pid not in asked) or ("" if path else "it has no picture")
        if why:
            left[world] = why
            continue
        found, bad, used = ek(client, model, need, row.get("prompt") or "", path)
        for k in usage:
            usage[k] += int(used.get(k) or 0)
        if bad:
            left[world] = "; ".join(bad)[:400]
        else:
            out[world] = found
    for world in out:
        out[world].update(andar_se(world, needs[world], out))
    return {"worlds": out, "baaki": left, "usage": usage}
