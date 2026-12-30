"""A slip's picture, and its game on it (29 December 2026).

Kinds that are told apart (``saancha/pehchaan``) need a picture of each kind, ordered four together and parted here; a look says whether each quarter
shows its own. Two of BIE's games need a picture that works, not one that only shows: a chain (``dhaara_parchi``) and a push or heat going through one
thing (``jaal_parchi``). The writer's slip already orders its own picture (``hukm``), says which places must be found on it (``jagahen``), and
says whether a picture carries its run (``tasveer_jaanch``). This is the step between: draw, find the places, look whether it works, ask once
more with the reason when it does not, and make the page. A third, a person who walks, pushes or jumps (``sharir_parchi``), needs no picture of its own:
two puppets and one picture for each ground serve every slip, so each is drawn once and nothing on it has to be pointed at. A chain of what bare eyes can see (carts, sacks, people)
needs none at all: BIE's own things play it (``jeeti``).

    python3 tools/khel_tasveer.py RUN_FOLDER OUT_FOLDER --pictures FOLDER --at AT.json      (pictures already drawn, places already pointed at)

``draw`` and ``point`` are given by whoever runs it: on the studio machine Codex draws (``vm_image``) and the film stage's own reader points;
in a test they are plain functions. The outline round each point is found by BIE's eyes (``aankh.areas``: its colour field, or SAM's cut).
No AI is called here; the studio's step is ``tools/vm_khel_tasveer.py``."""
from __future__ import annotations

import argparse
import base64
import io
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

BAAR = 2                             # a picture is ordered this many times at the most
PHIR = "\n\nTHE LAST PICTURE COULD NOT BE USED: {why}. Everything else in this order stands as it is."


def slips(folder: Path) -> list:
    """[(its id, the kind's module, the slip)] of a run's ``khel-dhaara.json``, ``khel-jaal.json`` and ``khel-pehchaan.json``."""
    from bie.brain import dhaara_parchi, jaal_parchi, pehchaan_khel
    out = []
    for name, kind in (("dhaara", dhaara_parchi), ("jaal", jaal_parchi), ("pehchaan", pehchaan_khel)):
        path = Path(folder) / f"khel-{name}.json"
        for i, row in enumerate(json.loads(path.read_text(encoding="utf-8")).get("khel") or [] if path.exists() else [], 1):
            out.append((f"{name}-{i}", kind, row["parchi"]))
    return out


def hukm(sid: str, kind, slip: dict) -> list:
    """[(the picture's id, its order, {each name to be found on it: how it was ordered})]: one picture of a slip that is run on it, one for every four kinds
    of a table."""
    if hasattr(kind, "chauthai"):
        rows = {g["id"]: g for g in slip["samooh"]}
        return [(f"{sid}-{n}", o["hukm"], {rows[k]["naam"]: rows[k]["roop"] for k in o["kaun"]}) for n, o in enumerate(kind.hukm(slip), 1)]
    if not kind.hukm(slip):                               # a living world is made of BIE's own things: nothing to draw
        return []
    said = {}
    for row in [*(slip.get("jagah") or {}).values(), *(slip.get("hisse") or []), *(slip.get("sire") or [])]:
        for name in (row.get("kahan") if isinstance(row.get("kahan"), list) else [row.get("kahan") or row.get("naam")]):
            if name:
                said.setdefault(str(name), str(row.get("roop") or ""))
    return [(sid, kind.hukm(slip), {n: said.get(n, "") for n in kind.jagahen(slip)})]


def chaar(sid: str, kind, slip: dict, draw, point) -> dict:
    """A table's kinds, each with its own quarter of a picture: {"khel", "tasveeren", "baar", "problems", "phir": the pictures to be drawn again}."""
    import grid_split
    import tempfile
    from PIL import Image
    pics, phir, wrong, most = {}, [], [], 1
    for (pid, order, names), rows in zip(hukm(sid, kind, slip), kind.hukm(slip)):
        found = []
        for baar in range(1, BAAR + 1):
            path = draw(pid if baar == 1 else f"{pid}-phir", order + (PHIR.format(why="; ".join(found[:3])) if found else ""))
            found = (found or ["no picture came"]) if not path else kind.tasveer_jaanch(slip, rows, {n: p[0] if p and isinstance(p[0], (list, tuple)) else p for n, p in (point(path, list(names)) or {}).items()})
            most = max(most, baar)
            if not found:
                break
        if found:
            phir, wrong = [*phir, pid], [*wrong, *found]
            continue
        with tempfile.TemporaryDirectory() as box:
            for k, part in zip(rows["kaun"], grid_split.split(path, box, stem=pid)):
                image = Image.open(part).convert("RGB")
                image.thumbnail((900, 900))
                pics[k] = _uri(image, size=None)
    if wrong:
        return {"khel": None, "baar": most, "problems": wrong, "phir": phir}
    return {"khel": kind.banao(slip, {k: f"{sid}.{k}" for k in pics}), "tasveeren": {f"{sid}.{k}": v for k, v in pics.items()}, "baar": most, "problems": [], "phir": []}


def _haath(kind, slip: dict, world: dict, image) -> tuple:
    """For a slip whose first end is pushed by something on the picture: that thing cut out, and the picture without it. Only a sure cut (SAM's)
    is moved: by its colour alone half a hand was found, and the other half stayed behind."""
    from PIL import Image, ImageDraw
    from bie.brain import jaal_drishya
    if not hasattr(kind, "dhakka") or slip.get("kya") != "dori" or (world["areas"].get(kind.jagahen(slip)[0]) or {}).get("by") != "sam":
        return {}, {}, image
    import numpy as np
    poly = jaal_drishya.gher(world, kind.jagahen(slip)[0])
    mask = Image.new("L", image.size, 0)
    ImageDraw.Draw(mask).polygon([(x * image.width / 100, y * image.height / 100) for x, y in poly], fill=255)
    how, part, plate = kind.dhakka(slip, image, np.asarray(mask) > 0)
    return {"dhakka": how}, {how["hissa"]: _uri(part, "PNG")}, plate


def _uri(image, kind: str = "JPEG", size=(1600, 900)) -> str:
    box = io.BytesIO()
    (image if kind == "PNG" or not size else image.convert("RGB").resize(size)).save(box, kind, **({} if kind == "PNG" else {"quality": 86}))
    return f"data:image/{kind.lower()};base64," + base64.b64encode(box.getvalue()).decode()


def bina_kinara(image):
    """The picture without the thin pale line that its maker sometimes leaves along an edge: laid out on a whole screen it is seen."""
    import numpy as np
    from PIL import Image
    a = np.asarray(image).astype(int)
    pale = lambda line, inner: line.min(axis=1).mean() > 232 and np.abs(line - inner).mean() > 14
    h, w = a.shape[:2]
    cut = [0, 0, w, h]
    for k in range(1, 5):
        if pale(a[:, k - 1], a[:, 8]):
            cut[0] = k + 1
        if pale(a[k - 1], a[8]):
            cut[1] = k + 1
        if pale(a[:, w - k], a[:, w - 9]):
            cut[2] = w - k - 1
        if pale(a[h - k], a[h - 9]):
            cut[3] = h - k - 1
    return image if cut == [0, 0, w, h] else image.crop(cut).resize((w, h), Image.LANCZOS)


def _gher(points: list) -> list:
    """The outline round all these points (their hull), for a thing of several pieces."""
    pts = sorted({(float(x), float(y)) for x, y in points})
    if len(pts) < 3:
        return [list(p) for p in pts]
    def side(rows):
        out = []
        for p in rows:
            while len(out) > 1 and (out[-1][0] - out[-2][0]) * (p[1] - out[-2][1]) - (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0]) <= 0:
                out.pop()
            out.append(p)
        return out[:-1]
    return [list(p) for p in side(pts) + side(pts[::-1])]


DIBBE = "#dibbe"                     # beside the names' points: {name: the box round it}, where the look gave one


def duniya(sid: str, seen: dict, image, areas, dibbe: dict | None = None) -> dict:
    """The picture's map from what was pointed at: a name with one point has the outline round it; one with several (a row of beads) the outline
    round all its pieces."""
    many = {n: p for n, p in seen.items() if p and isinstance(p[0], (list, tuple))}
    at = {n: list(p[0]) if n in many else list(p) for n, p in seen.items()}
    found = areas(image, {**at, **{f"{n}#{i}": list(q) for n, p in many.items() for i, q in enumerate(p[1:], 1)}}, **({"dibbe": {n: b for n, b in dibbe.items() if n not in many}} if dibbe else {}))
    for n, p in many.items():
        got = {k: found.pop(k, None) for k in [n, *[f"{n}#{i}" for i in range(1, len(p))]]}
        parts = [a for a in got.values() if a]
        wide, high = (sorted(a["box"][k + 2] - a["box"][k] for a in parts)[len(parts) // 2] / 2 for k in (0, 1)) if parts else (0, 0)
        for (x, y), a in zip(p, got.values()):           # a piece that was pointed at and not cut stands where it was pointed at, as large as its like (job bi2-g: the third bead of a chain)
            if not a and parts and wide * high < 60:
                parts.append({"poly": [[x - wide, y], [x, y - high], [x + wide, y], [x, y + high]], "box": [x - wide, y - high, x + wide, y + high], "share": 0, "by": ""})
        if parts:
            poly = _gher([q for a in parts for q in a["poly"]])
            xs, ys = [q[0] for q in poly], [q[1] for q in poly]
            found[n] = {"poly": poly, "box": [min(xs), min(ys), max(xs), max(ys)], "share": round(sum(a.get("share", 0) for a in parts), 1), "by": parts[0].get("by", ""),
                        "mid": sorted([round((a["box"][0] + a["box"][2]) / 2, 1), round((a["box"][1] + a["box"][3]) / 2, 1)] for a in parts)}
    return {"picture": sid, "at": at, "areas": found}


def ek(sid: str, kind, slip: dict, draw, point, areas) -> dict:
    """One slip: {"khel", "tasveer": its address, "hisse", "baar": times ordered, "problems"}; no khel when no picture carried it."""
    from PIL import Image
    from bie.brain import jaal_drishya
    order, found, world = kind.hukm(slip), [], None
    if not order:
        return {"khel": kind.khel(slip), "tasveer": None, "hisse": {}, "baar": 0, "problems": []}
    for baar in range(1, BAAR + 1):
        path = draw(sid if baar == 1 else f"{sid}-{baar}", order + (PHIR.format(why="; ".join(found[:3])) if found else ""))
        if not path:
            found = found or ["no picture came"]         # the first one's fault is still what is wrong
            continue
        image = bina_kinara(Image.open(path).convert("RGB"))
        seen = point(path, kind.jagahen(slip)) or {}
        world = duniya(sid, {n: p for n, p in seen.items() if n in kind.jagahen(slip) and p}, image, areas, {n: b for n, b in (seen.get(DIBBE) or {}).items() if n in kind.jagahen(slip)})
        found = kind.tasveer_jaanch(slip, world)
        if found:
            continue
        look, hisse, image = _haath(kind, slip, world, image)
        if any(h.get("ghoomta") for h in slip.get("hisse") or [] if isinstance(h, dict)):
            look["picture"] = image
        if slip.get("kya") == "dori":
            way = kind.jagah(slip, world)
            look.update(jaal_drishya.dori_ka_rang(image, way))
        return {"khel": kind.khel(slip, world, **look), "tasveer": _uri(image), "hisse": hisse, "baar": baar, "problems": [], "world": world}
    return {"khel": None, "baar": BAAR, "problems": found, "world": world}


def _sharir_slips(folder: Path) -> list:
    path = Path(folder) / "khel-sharir.json"
    return [row["parchi"] for row in json.loads(path.read_text(encoding="utf-8")).get("khel") or []] if path.exists() else []


def _sid(key: str) -> str:
    return key.replace(":", "-").replace(" ", "-")


def sharir_hukm(folder: Path) -> list:
    """[(the picture's id, its order, {})] of the puppets and grounds that a run's slips need, each once; nothing is pointed at on them."""
    from bie.brain import sharir_parchi
    need = {}
    for slip in _sharir_slips(folder):
        got, _ = sharir_parchi.bina_tasveer(slip)
        need.update(got["hukm"] if got else {})
    return [(_sid(k), order, {}) for k, order in need.items()]


def sharir_ke(folder: Path, out: Path, draw, kicker: str = "") -> tuple:
    """The games of ``khel-sharir.json``: (the report's rows, their page). Each picture is ordered once for all of them; a puppet is held to be cut
    into its parts, a ground to have an edge it begins at."""
    from bie.brain import sharir_drishya, sharir_khel, sharir_parchi
    have, lost, times, rows, games = {}, {}, {}, [], []
    for i, slip in enumerate(_sharir_slips(folder), 1):
        got, found = sharir_parchi.bina_tasveer(slip)
        for key, order in (got["hukm"] if got else {}).items():
            why = ""
            for baar in range(1, BAAR + 1) if key not in have and key not in lost else ():
                sid, times[key] = _sid(key) + ("" if baar == 1 else f"-{baar}"), baar
                drawn = draw(sid, order + (PHIR.format(why=why) if why else ""))
                if not drawn:
                    why = why or "no picture came"               # the first one's fault is still what is wrong
                    continue
                try:
                    have[key] = (sharir_drishya.kaato if key.startswith("putla:") else sharir_drishya.zameen)(str(drawn))
                    break
                except sharir_drishya.DrishyaError as exc:
                    why = str(exc)
            if key not in have:
                lost[key] = lost.get(key) or why
        found = list(found) + [f"{k}: {lost[k]}" for k in (got["hukm"] if got else {}) if k in lost]
        rows.append({"id": f"sharir-{i}", "point": str(slip.get("point") or ""), "naam": str(slip.get("naam") or ""), "bana": not found, "baar": max([times.get(k, 0) for k in (got["hukm"] if got else {})] or [0]), "problems": found,
                     "phir": [_sid(k) for k in (got["hukm"] if got else {}) if k in lost]})
        if not found:
            games.append(sharir_khel.banao(sharir_parchi.form(slip)))
    if not games:
        return rows, {}
    pick = lambda kind: {k.partition(":")[2]: v for k, v in have.items() if k.startswith(kind + ":")}
    sharir_khel.page(games, pick("putla"), pick("zameen"), out / "khel-sharir.html", kicker)
    return rows, {"sharir": "khel-sharir.html"}


def kachchi(folder: Path, out: Path, made: list, kicker: str = "") -> dict:
    """The film of each chain on the world its game is played on (``ghatna_film``), when the run has the script's lines and what is to be seen on them: {slip: {"page", "lines", "poori", "aadhi", "nahi", "baaki", "jaanch"}}.
    A film that cannot be made takes nothing from the games: the reason is told."""
    from bie.brain import ghatna_film, ghatna_khel
    from bie.brain.saancha import ghatna
    soch, said, out_ = Path(folder) / "soch.json", Path(folder) / "lines.md", {}
    if not soch.exists() or not said.exists():
        return {}
    form, text, by = json.loads(soch.read_text(encoding="utf-8")), said.read_text(encoding="utf-8"), {sid: slip for sid, _, slip in slips(folder)}
    for sid, got in made:
        slip = by[sid]
        lines = ghatna_film.script(form, text, set(slip.get("points") or [slip.get("point")]))
        if not lines:
            continue
        try:
            film = ghatna_film.banao(slip, lines)
            name = f"film-{sid}.html"
            ghatna_film.page(slip, film, got.get("world"), got.get("tasveer"), out / name, kicker)
            out_[sid] = {"page": name, **ghatna_film.ginti(film), "baaki": film["baaki"], "jaanch": ghatna_film.jaanch(film, ghatna.se_parchi(ghatna_khel.ek_ling(slip)))}
        except Exception as exc:
            out_[sid] = {"page": None, "kyun": f"{type(exc).__name__}: {exc}"[:400]}
    return out_


def banao(folder: Path, out: Path, draw, point, *, areas=None, kicker: str = "") -> dict:
    """Every slip of a run made into its game; one page for the chains and one for the pushes. The report counts what stood and says what did not."""
    from bie.brain import ghatna_khel, jaal_khel, pehchaan_khel
    if areas is None:
        import numpy as np
        from bie.brain import aankh
        areas = lambda image, at, dibbe=None: aankh.areas(np.asarray(image), at, dibbe=dibbe)
    out.mkdir(parents=True, exist_ok=True)
    made, report = {"dhaara": [], "jaal": [], "pehchaan": []}, []
    for sid, kind, slip in slips(folder):
        got = chaar(sid, kind, slip, draw, point) if hasattr(kind, "chauthai") else ek(sid, kind, slip, draw, point, areas)
        report.append({"id": sid, "point": str(slip.get("point") or ""), "naam": str(slip.get("naam") or ""), "bana": bool(got["khel"]), "baar": got["baar"], "problems": got["problems"], "aankh": sorted({a.get("by") or "" for a in ((got.get("world") or {}).get("areas") or {}).values()}),
                       "phir": got.get("phir", [sid] if not got["khel"] else [])})
        if got["khel"]:
            made[sid.split("-")[0]].append((sid, got))
        if got.get("world"):
            (out / f"{sid}.world.json").write_text(json.dumps(got["world"], ensure_ascii=False, indent=1), encoding="utf-8")
    pages = {}
    for name, engine in (("dhaara", ghatna_khel), ("jaal", jaal_khel), ("pehchaan", pehchaan_khel)):
        rows = made[name]
        if rows:
            more = {"hisse": {k: v for _, g in rows for k, v in g["hisse"].items()}} if name == "jaal" else {}
            engine.page([g["khel"] for _, g in rows], {k: v for sid, g in rows for k, v in (g.get("tasveeren") or {sid: g.get("tasveer")}).items() if v}, out / f"khel-{name}.html", kicker, **more)
            pages[name] = f"khel-{name}.html"
    films = kachchi(folder, out, made["dhaara"], kicker)
    pages.update({f"film {sid}": r["page"] for sid, r in films.items() if r.get("page")})
    more, its = sharir_ke(folder, out, draw, kicker)
    report, pages = report + more, {**pages, **its}
    found = {"schema": "bie.khel-tasveer/1", "slips": len(report), "bane": sum(r["bana"] for r in report), "pages": pages, "khel": report, **({"film": films} if films else {})}
    (out / "khel-tasveer.json").write_text(json.dumps(found, ensure_ascii=False, indent=1), encoding="utf-8")
    return found


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("run")
    ap.add_argument("out")
    ap.add_argument("--pictures", required=True, help="a folder with <slip id>.png")
    ap.add_argument("--at", required=True, help="{slip id: {place's name: [x, y] in percent}}")
    a = ap.parse_args(argv)
    at = json.loads(Path(a.at).read_text(encoding="utf-8"))
    draw = lambda sid, order: next((q for q in (Path(a.pictures) / f"{sid}.{end}" for end in ("png", "jpg", "webp")) if q.exists()), None)
    got = banao(Path(a.run), Path(a.out), draw, lambda path, names: at.get(Path(path).stem) or {})
    print(json.dumps(got, ensure_ascii=False, indent=1))
    return 0 if got["slips"] and got["bane"] == got["slips"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
