"""The studio step that turns a run's slips into playable games on their own pictures (stage ``tasveer``, 29 December 2026).

    python -B tools/vm_studio.py --stage tasveer --from-run <a tags run with khel-dhaara.json or khel-jaal.json> --out <folder>

The writer's slips (``dhaara_parchi``, ``jaal_parchi``) each order one picture. Codex draws it through the plan (as the film stage does), and in one
look points at the places the slip names; BIE's eyes find each place's outline in the parts environment, where SAM 2.1 is
(``tools/khel_tasveer.py``); code says whether the picture can carry the run. One that cannot is drawn once more with the reason. A slip of a person who walks or pushes
(``sharir_parchi``) needs a puppet and its grounds: each is drawn once for all of them, and nothing is pointed at. At most
``SABSE`` pictures a job. No writer is called, nothing is billed in rupees, and nothing new is installed."""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for p in (str(ROOT), str(ROOT / "tools")):
    if p not in sys.path:
        sys.path.insert(0, p)
import khel_tasveer  # noqa: E402

SABSE = 8
SCHEMA = {"type": "object", "additionalProperties": False, "required": ["places"], "properties": {"places": {"type": "array", "items": {
    "type": "object", "additionalProperties": False, "required": ["name", "seen", "x", "y", "more", "box"],
    "properties": {"name": {"type": "string"}, "seen": {"type": "boolean"}, "x": {"type": "number"}, "y": {"type": "number"}, "more": {"type": "array", "items": {
        "type": "object", "additionalProperties": False, "required": ["x", "y"], "properties": {"x": {"type": "number"}, "y": {"type": "number"}}}},
        "box": {"type": "array", "items": {"type": "number"}}}}}}}
POOCHHO = """The picture is attached. For each name below give one point that lies well inside that very thing, far from its edge and on no other thing that stands
before it: x and y in percent of the picture's width and height, from the top left. seen is false when the thing is not in the picture. For a
hollow or open thing (a tube, a mouth of a furnace, a room) the point is in its empty inside. more is [] unless the thing is a row or a group of separate
pieces (beads in a row, two halves with a gap) or an open place that what stands before it cuts into pieces: then one point in the middle of each other piece, five at the most. box is
[left, top, right, bottom] in percent: the smallest upright box round the whole of that one thing as it is seen, without what lies on it or beside it; [] for an open place or a
ground that has no body of its own, and for a row of pieces. Names, each with how it was ordered:
{names}"""


def point(client, model: str, path: Path, names: dict) -> dict:
    """{name: [x, y]} of the places that are seen, by one look; [[x, y], ...] for one of several pieces. ``names``: {name: how it was ordered}."""
    import vm_studio
    from bie.brain.studio import parse
    said = POOCHHO.format(names="\n".join(f"- {n}: {how}" if how else f"- {n}" for n, how in names.items()))
    reply = client.chat(model=model, messages=[{"role": "user", "content": [{"type": "text", "text": said}, vm_studio.vision_part(path)]}], schema=SCHEMA)
    got = parse(reply.get("content", "")) or {}
    spot = lambda q: [round(float(q["x"]), 1), round(float(q["y"]), 1)] if 0 <= float(q["x"]) <= 100 and 0 <= float(q["y"]) <= 100 else None
    out = {}
    for r in got.get("places") or []:
        first = spot(r) if r.get("seen") and r.get("name") in names else None
        if first:
            rest = [q for q in map(spot, (r.get("more") or [])[:5]) if q and q != first]
            out[str(r["name"])] = [first, *rest] if rest else first
            box = r.get("box") or []
            if len(box) == 4 and all(isinstance(v, (int, float)) and 0 <= v <= 100 for v in box) and box[0] < first[0] < box[2] and box[1] < first[1] < box[3] and not rest:
                out.setdefault(khel_tasveer.DIBBE, {})[str(r["name"])] = [round(float(v), 1) for v in box]
    return out


PHIR_DEKHO = " (look again for this one alone: an open place may be cut by the edge of the picture, or be only a plain strip beside another thing{paas}; seen is false only when there is truly nothing of it)"


def phir_dekho(client, model: str, path: Path, names: dict, order: str, at: dict) -> dict:
    """``at`` with what one more look finds of the places that the first look missed. Why: a picture with ten of its eleven places right was drawn anew because the eleventh, the way out at its edge, had been overlooked (job bi7-e, 31 December 2026); a look
    costs a few seconds, a picture a minute and what was good in it."""
    gone = [n for n in names if n not in at]
    if not gone or len(gone) > 2:                        # more than two: then it is the picture
        return at
    beside = {n: [m[1].strip() for m in re.finditer(r"(?m)^- ([^:\n]+):[^\n]*\bstands between and touches ([^\n]+)$", order) if n in [x.strip() for x in m[2].split(" and ")] and m[1].strip() in at] for n in gone}
    found = point(client, model, path, {n: (names[n] or "") + PHIR_DEKHO.format(paas=f", here beside: {', '.join(beside[n])}" if beside[n] else "") for n in gone})
    boxes = {**at.get(khel_tasveer.DIBBE, {}), **found.pop(khel_tasveer.DIBBE, {})}
    return {**at, **found, **({khel_tasveer.DIBBE: boxes} if boxes else {})}


def eyes(python: str, run_folder: Path, out: Path, pictures: Path, at: Path) -> dict:
    """The games made from these pictures and points, in the environment that has SAM; the report as ``khel_tasveer`` writes it."""
    import vm_studio
    done = subprocess.run([python, "-B", str(ROOT / "tools" / "khel_tasveer.py"), str(run_folder), str(out), "--pictures", str(pictures), "--at", str(at)],
                          cwd=str(ROOT), env=vm_studio.parts_env(), capture_output=True, text=True, timeout=1800)      # where the cutter's own model lies: without it the eyes went by colour alone (job bi2-d; k15 before it)
    report = out / "khel-tasveer.json"
    if done.returncode not in (0, 1) or not report.exists():
        raise RuntimeError(f"the eyes did not run: {(done.stderr or done.stdout)[-400:]}")
    return json.loads(report.read_text(encoding="utf-8"))


def drawn_before(source: str, pid: str) -> bytes | None:
    """This slip's picture from an earlier run of this step (``from_run`` may be one), or None."""
    import vm_studio
    try:
        data = vm_studio.read_bytes(source, f"pictures/{pid}.png", 12 * 1024 * 1024)
    except Exception:                                    # a tags run has none
        return None
    return data if data[:8] == b"\x89PNG\r\n\x1a\n" else None


def taraf(run: str, source: Path, out: Path) -> dict:
    """The sides on which the heading's form puts the bodies of a cycle, written into its slip before its picture is ordered (``gol_jamaav.disha``): the script says "upar ka dabba", and it is to be the upper one. {slip: how many}. A picture that is drawn already keeps its order."""
    from bie.brain import dhaara_shot, ghatna_film, ghatna_khel, gol_jamaav
    from bie.brain.saancha import ghatna
    path, kitne = source / "khel-dhaara.json", {}
    try:
        slips, films = json.loads(path.read_text(encoding="utf-8")), json.loads((out / "chhaya.json").read_text(encoding="utf-8"))["films"]
        soch, md = json.loads((source / "soch.json").read_text(encoding="utf-8")), (source / "lines.md").read_text(encoding="utf-8")
    except (OSError, ValueError, KeyError):               # a run without a form has no layout to go by
        return kitne
    rows = {str(w.get("naam")): w for f in films.values() for w in ((f or {}).get("tags") or {}).get("duniya") or []}
    ways = [way for f in films.values() for x in ((f or {}).get("tags") or {}).get("lines") or [] if len(way := dhaara_shot._raasta(x)) > 2]
    for i, row in enumerate(slips.get("khel") or [], 1):
        slip = row.get("parchi") or {}
        try:
            if "disha" in slip or drawn_before(run, f"dhaara-{i}") or not gol_jamaav.jamaav(slip):
                continue
            p = ghatna_khel.ek_ling(slip)
            got = gol_jamaav.disha(slip, [rows[x] for x in [dhaara_shot.ghar(slip, films, soch, md), *dhaara_shot.naqshe(slip, films, soch, md)] if x in rows], ghatna_film.raaste_se(p, ghatna.se_parchi(p), ways))
            if got and gol_jamaav.jamaav({**slip, "disha": got}):
                slip["disha"], kitne[f"dhaara-{i}"] = got, len(got)
        except Exception as exc:                         # the ring stands as code would turn it by itself
            kitne[f"dhaara-{i}"] = f"{type(exc).__name__}: {exc}"[:200]
    if any(isinstance(n, int) for n in kitne.values()):
        path.write_text(json.dumps(slips, ensure_ascii=False), encoding="utf-8")
    return kitne


def aage(source: str, out: Path, summary: dict) -> None:
    """The heading's chhaya, as the run before this one wrote it, kept beside the games: a film job is given one run (``chhaya``), and in this one it finds both what is to be
    seen on each line and the world the chain's lines are played on (bie/brain/dhaara_shot.py)."""
    import vm_studio
    from vm_claude_tags import PUBLISH
    before = vm_studio.maybe_json(source, "SUMMARY.json") or {}
    films = [str(f) for f in before.get("films") or [] if re.fullmatch(r"[a-z0-9-]{1,40}", str(f))]
    for name in [*PUBLISH, *(f"tags-{f}.json" for f in films)]:
        if name.endswith(".html"):                       # pages to be looked at: they stay where they were made
            continue
        try:
            (out / name).write_bytes(vm_studio.read_bytes(source, name))
        except Exception:                                # not in that run: this step makes its games all the same
            continue
    if films:
        summary["films"] = films


def phir_se_dekho(source: str, pid: str, target: Path) -> bool:
    """The picture that an earlier run drew and did not take, laid at ``target`` to be judged once more by today's order; False when there is none."""
    import vm_studio
    try:
        target.write_bytes(vm_studio.read_bytes(source, f"chitra/{pid}.jpg"))
        return True
    except Exception:
        return False


def ja_sakta(a, b) -> bool | str | None:
    """``beech.ho_sakta``, asked where OpenCV is: here, or in the environment in which the films' parts are cut; None when it is in neither."""
    import vm_studio
    from bie.brain import beech
    got, python = beech.ho_sakta(a, b), vm_studio.parts_python()
    if got is None and python:
        try:
            done = subprocess.run([python, str(Path(__file__).resolve().parent / "film_tween.py"), "--ho-sakta", str(a), str(b)], capture_output=True, text=True, check=True, timeout=600)
            got = json.loads(done.stdout.strip().splitlines()[-1])
        except Exception:                                # nobody can tell: nothing is drawn for it
            got = None
    return got


def _pehle_ki(source, name: str, target: Path) -> bool:
    """A picture half-way that an earlier run drew by the same order and did not take, for it did not reach the other state: it is judged again before another is drawn."""
    import vm_studio
    try:
        target.write_bytes(vm_studio.read_bytes(source, f"chitra/{name}-nahi.jpg"))
        return True
    except Exception:
        return False


EK_SAATH = 2                # pictures in hand at once: one that is drawn, one that is looked at


def chitra(source: str, client, model: str, out: Path, summary: dict, course: str = "") -> dict | None:
    """The heading's own pictures (``chitra.json``: bie/brain/chitra_suchi.py), drawn once for all its films, and where everything is in each, by one look (``ek_nazar``): ``chitra/<id>.jpg`` and ``chitra-maps.json``, which a film job
    reads instead of asking for its own. A picture in which something is missing or wrong is drawn once more with the reason; one that an earlier run of this step has drawn and placed is kept as it is. None when nothing is ordered."""
    import ek_nazar
    import vm_studio
    from PIL import Image
    from bie.brain import chitra_haalat, rang_kunji
    from vm_claude_film import JPEG_QUALITY, science_look
    suchi = vm_studio.maybe_json(source, "chitra.json") or {}
    if not suchi.get("pictures"):
        return None
    before, folder = (vm_studio.maybe_json(source, "chitra-maps.json") or {}).get("worlds") or {}, out / "chitra"
    folder.mkdir(parents=True, exist_ok=True)
    book = rang_kunji.book_of(course)
    key = rang_kunji.book_key(book) if book else {}
    worlds, said = {}, {"ordered": len(suchi["pictures"]), "kept": 0, "drawn": 0, "baaki": {}}
    needs = {q["world"]: q["need"] for q in suchi["pictures"]}

    import threading
    from concurrent.futures import ThreadPoolExecutor
    taala = threading.Lock()

    def naksha():
        kept = {q["world"]: worlds[q["world"]] for q in suchi["pictures"] if q["world"] in worlds}      # in the order they were asked for, whichever came first
        (out / "chitra-maps.json").write_text(json.dumps({"schema": "bie.world-map/1", "worlds": {w: {**m, **ek_nazar.andar_se(w, needs[w], kept)} for w, m in kept.items()}}, ensure_ascii=False, indent=1), encoding="utf-8")

    def haalatein(p):
        """The states of one picture, each drawn as an edit of the first (bie/brain/chitra_haalat.py), looked at beside it, and drawn once more with the reason when the change cannot be seen in it. One that does not come is left out, and the film stays in the state before it."""
        world, first, rows = p["world"], folder / f"{p['id']}.jpg", []
        for k, state in chitra_haalat.sab(p):
            hai, name = state.get("hai"), chitra_haalat.naam(p["id"], k)
            if not hai:
                continue
            if chitra_haalat.na_bane(hai, str(p.get("prompt") or "")):      # not true as an edit of this picture, however often it is drawn: the film stays in the state before it
                with taala:
                    said.setdefault("na_bane", []).append(f"{world}: {state['naam']}")
                continue
            sign = hashlib.sha1(f"{worlds[world]['hukm']}|{hai}".encode()).hexdigest()[:12]
            was = next((x for x in before.get(world, {}).get("haalat") or [] if x.get("k") == k and x.get("hukm") == sign), None)
            target, bad = folder / f"{name}.jpg", []
            try:
                if was:
                    target.write_bytes(vm_studio.read_bytes(source, f"chitra/{name}.jpg"))
                    rows.append(was)
                    continue
                for baar in range(2):
                    png = folder / f"{name}.png"
                    vm_studio.draw(client, chitra_haalat.NAYI.format(hai=hai) + (khel_tasveer.PHIR.format(why="; ".join(bad)[:600]) if bad else ""), png, reference=first)
                    with taala:
                        said["haalat"] = said.get("haalat", 0) + 1
                    new, share = chitra_haalat.jodo(Image.open(first), Image.open(png))
                    png.unlink()
                    new.save(target, "JPEG", quality=JPEG_QUALITY)
                    moved, bad, _ = chitra_haalat.dekho(client, model, first, target, hai, worlds[world].get("at") or {})
                    if not bad:
                        rows.append({"k": k, "naam": state["naam"], "hukm": sign, "at": moved, "badla": round(share, 2)})
                        break
            except Exception as exc:
                bad = [f"{type(exc).__name__}: {str(exc)[:160]}"]
            if bad:
                target.unlink(missing_ok=True)
                with taala:
                    said["baaki"][f"{world}: {state['naam']}"] = "; ".join(bad)[:300]
        raah = raahen(p, {1: first, **{r["k"]: folder / f"{chitra_haalat.naam(p['id'], r['k'])}.jpg" for r in rows}}, {r["k"]: r["hukm"] for r in rows})
        with taala:
            if rows:
                worlds[world] = {**worlds[world], "haalat": rows, **({"raah": raah} if raah else {})}
            naksha()

    def raahen(p, there: dict, hukm: dict) -> list:
        """The pictures half-way, for the states that cannot be laid on each other by code (``beech.ho_sakta``: a plant whose every leaf has come to hang elsewhere). Each is drawn from the one before it and is a step on the way when the thing goes to it from there by itself; they are
        kept when it goes on from the last of them to the other state, or when one of them lies plainly nearer to it than where it began ("ghul": the thing goes by them as far as that one, and the little that is left melts in a quarter of a second). Where it goes by itself but is seen twice for a moment ("mushkil") they are tried too, and it goes by itself when none is had. One was asked to do the whole way, and a plant that wilts stopped short of it twice (2 January 2027). [{"se", "tak", "naam", "aur", "hukm"}]"""
        out = []
        for a, b in chitra_haalat.raahen(p.get("kab") or {}, there) if len(there) > 1 else []:
            sign = hashlib.sha1(f"{worlds[p['world']]['hukm']}|{chitra_haalat.raah_hukm(p, a, b)}".encode()).hexdigest()[:12]
            was = next((x for x in before.get(p["world"], {}).get("raah") or [] if x.get("naam") == chitra_haalat.raah_naam(p["id"], a, b) and x.get("hukm") == sign), None)
            try:
                if was:
                    for name in chitra_haalat.raah_ke(was):
                        (folder / f"{name}.jpg").write_bytes(vm_studio.read_bytes(source, f"chitra/{name}.jpg"))
                    out.append(was)
                    continue
                khud = ja_sakta(there[a], there[b])
                if khud in (True, None):                           # it goes by itself, or nobody can tell here
                    continue
                kadi, at, how, door, far, bani = [], there[a], "", 0, False, 0
                then, pehle = before.get(p["world"], {}), {s.get("k"): s.get("hukm") for s in before.get(p["world"], {}).get("haalat") or []}
                wahi = then.get("hukm") == worlds[p["world"]]["hukm"] and all(k == 1 or pehle.get(k) == hukm.get(k) for k in (a, b))      # the same two pictures as in an earlier run: what it drew on this way and did not take is there to be looked at again
                while bani < chitra_haalat.RAAH_TAK and door < 2 and far is not True:
                    bani, name = bani + 1, chitra_haalat.raah_naam(p["id"], a, b, len(kadi) + 1)
                    png, target = folder / f"{name}.png", folder / f"{name}.jpg"
                    wahi = wahi and not door and _pehle_ki(source, name, target)
                    if not wahi:
                        vm_studio.draw(client, chitra_haalat.raah_hukm(p, a, b, bool(kadi)) + how, png, reference=at)
                        with taala:
                            said["raah_bani"] = said.get("raah_bani", 0) + 1
                        chitra_haalat.jodo(Image.open(there[a]), Image.open(png))[0].save(target, "JPEG", quality=JPEG_QUALITY)
                        png.unlink()
                    if not ja_sakta(at, target):
                        target.replace(folder / f"{name}-nahi{door + 1}.jpg")      # (to be looked at; no film asks for it)
                        door, how = door + 1, " An earlier picture had gone too far: stay nearer to the attached picture."
                        continue
                    kadi, at, how, door, far = [*kadi, name], target, "", 0, ja_sakta(target, there[b])
                tak = chitra_haalat.kahan_tak(there[a], [folder / f"{name}.jpg" for name in kadi], there[b]) if not far and not khud else 0
                if far or tak:
                    for name in kadi[tak:] if tak else []:
                        (folder / f"{name}.jpg").replace(folder / f"{name}-nahi.jpg")
                    kadi = kadi[:tak] if tak else kadi
                    out.append({"se": a, "tak": b, "naam": kadi[0], **({"aur": kadi[1:]} if kadi[1:] else {}), **({"ghul": True} if tak else {}), "hukm": sign})
                else:
                    for name in kadi:
                        (folder / f"{name}.jpg").replace(folder / f"{name}-nahi.jpg")
                    with taala:
                        said.setdefault("raah_nahi", []).append(f"{p['world']}: {a} to {b}{' (it goes, but not well)' if khud else ''}: {len(kadi)} on the way, {'the next one not near' if door else 'the last not near the end'}")
            except Exception as exc:
                with taala:
                    said.setdefault("raah_nahi", []).append(f"{p['world']}: {a} to {b}: {type(exc).__name__}: {str(exc)[:120]}")
        return out

    def ek_tasveer(p):
        pehli(p)
        if p["world"] in worlds and p.get("haalat"):
            haalatein(p)

    def pehli(p):
        world, target = p["world"], folder / f"{p['id']}.jpg"
        hukm = hashlib.sha1(p["prompt"].encode()).hexdigest()[:12]
        if before.get(world, {}).get("picture") == p["id"] and before[world].get("hukm", hukm) == hukm:      # ordered anew, it is drawn anew
            try:
                target.write_bytes(vm_studio.read_bytes(source, f"chitra/{p['id']}.jpg"))
                with taala:
                    worlds[world] = {k: v for k, v in before[world].items() if k not in ("haalat", "raah")}      # its states are asked for again below, each kept by its own words
                    worlds[world].setdefault("hukm", hukm)
                    said["kept"] += 1
                return
            except Exception:                            # its picture is not there: drawn again
                pass
        order, bad = science_look(rang_kunji.fix_prompt(p["prompt"], key)[0] if key else p["prompt"]), []
        try:
            if world not in before and phir_se_dekho(source, p["id"], target):      # drawn by an earlier run and not taken then: it is looked at once more before another is drawn (bi7-e and bi7-f: a fine kitchen, turned down for standing a little to the left)
                found, bad, _ = ek_nazar.ek(client, model, dict(p["need"], turn_after="", air=False), p["prompt"], target)
                if bad and all(b.startswith("levels:") for b in bad):      # drawn twice then, and for want of two levels alone not taken
                    said.setdefault("bina", {})[world], bad = "; ".join(bad), []
                if not bad:
                    with taala:
                        worlds[world] = {**found, "hukm": hukm}
                        said["kept"] += 1
                        naksha()
                    return
            for baar in range(2):
                png = folder / f"{p['id']}.png"
                vm_studio.draw(client, order + (khel_tasveer.PHIR.format(why="; ".join(bad)[:600]) if bad else ""), png)
                with taala:
                    said["drawn"] += 1
                Image.open(png).convert("RGB").save(target, "JPEG", quality=JPEG_QUALITY)
                png.unlink()
                found, bad, _ = ek_nazar.ek(client, model, dict(p["need"], turn_after="", air=False), p["prompt"], target)
                if bad and baar and all(b.startswith("levels:") for b in bad):      # a cracked field has no two levels of water to show, drawn twice or ten times: the picture is right, and what it lacks the film does another way (an1-c, 11.10.4: the one picture of twenty that was thrown away)
                    said.setdefault("bina", {})[world], bad = "; ".join(bad), []
                if not bad:
                    with taala:
                        worlds[world] = {**found, "hukm": hukm}
                    break
        except Exception as exc:                         # one picture that does not come keeps nobody waiting
            bad = [f"{type(exc).__name__}: {str(exc)[:160]}"]
        with taala:
            if bad:
                said["baaki"][world] = "; ".join(bad)[:300]
            naksha()                                         # after each: a job that is cut off leaves what it has made
    # one picture is drawn at a time on this machine (``generate_image``), and looking at one takes half as long again: while one is looked at, the next is drawn (job an1-c, 1 January 2027: twenty pictures, 18 minutes, one after the other)
    with ThreadPoolExecutor(max_workers=EK_SAATH) as pool:
        list(pool.map(ek_tasveer, suchi["pictures"]))
    naksha()                                             # and when all were there already: a film asks this run for its places too
    summary["chitra"] = said
    return said


def dabbe(source: str, client, model: str, out: Path, summary: dict, course: str = "") -> dict | None:
    """The small pictures for the boxes of the heading's boards (``dabbe.json``: bie/brain/dabbe_chitra.py): six to an order, cut apart by code, looked at once by one who is not told which is which; what does not come right is drawn once more, on another ground. ``dabbe/<id>.webp`` and
    ``dabbe-hain.json``; one that an earlier run has drawn from the same words is kept. None when nothing is ordered."""
    import vm_studio
    from PIL import Image
    from bie.brain import dabbe_chitra as dc
    suchi = vm_studio.maybe_json(source, "dabbe.json") or {}
    if not suchi.get("chitra"):
        return None
    folder, there, left = out / "dabbe", {}, []
    folder.mkdir(parents=True, exist_ok=True)
    before = (vm_studio.maybe_json(source, "dabbe-hain.json") or {}).get("chitra") or {}
    said = {"ordered": len(suchi["chitra"]), "kept": 0, "patte": 0, "baaki": {}}
    likho = lambda: (out / "dabbe-hain.json").write_text(json.dumps({"schema": dc.SCHEMA, "chitra": there}, ensure_ascii=False, indent=1), encoding="utf-8")
    for c in suchi["chitra"]:
        sign = hashlib.sha1(c["hai"].encode()).hexdigest()[:12]
        try:
            if before.get(c["id"], {}).get("hukm") != sign:
                raise KeyError(c["id"])
            (folder / f"{c['id']}.webp").write_bytes(vm_studio.read_bytes(source, f"dabbe/{c['id']}.webp"))
            there[c["id"]] = before[c["id"]]
            said["kept"] += 1
        except Exception:
            left.append({**c, "hukm": sign})
    for baar in range(2):
        phir = []
        for k, ones in enumerate(dc.patte(left), 1):
            png = folder / f"patta-{baar + 1}-{k}.png"
            try:
                vm_studio.draw(client, dc.hukm(ones, baar), png)
                said["patte"] += 1
                cut, bad = dc.kaato(Image.open(png), len(ones))
                if cut:
                    bad = {**dc.dekho(client, model, png, ones), **bad}
            except Exception as exc:                      # one order that does not come keeps nobody waiting
                cut, bad = {}, {j: f"{type(exc).__name__}: {str(exc)[:160]}" for j in range(len(ones))}
            for j, c in enumerate(ones):
                if j in cut and j not in bad:
                    (folder / f"{c['id']}.webp").write_bytes(dc.webp(cut[j]))
                    there[c["id"]] = {"hukm": c["hukm"], "naam": c["naam"]}
                    said["baaki"].pop(c["naam"], None)
                else:
                    said["baaki"][c["naam"]] = bad.get(j, "it was not cut")
                    phir.append(c)
            if png.exists():
                Image.open(png).convert("RGB").save(png.with_suffix(".jpg"), "JPEG", quality=82)      # the order as it came, to be looked at
                png.unlink()
            likho()
        left = phir
        if not left:
            break
    likho()
    summary["dabbe"] = {**said, "hain": len(there)}
    return summary["dabbe"]


def run(args, client, model: str, out: Path, summary: dict, *, look=None) -> None:
    import vm_studio
    source, pictures, at_path = out / "slips", out / "pictures", out / "at.json"
    source.mkdir(parents=True, exist_ok=True)
    pictures.mkdir(exist_ok=True)
    for name in ("khel-dhaara.json", "khel-jaal.json", "khel-pehchaan.json", "khel-sharir.json"):
        found = vm_studio.maybe_json(args.from_run, name) or vm_studio.maybe_json(args.from_run, f"slips/{name}")
        if found:
            (source / name).write_text(json.dumps(found, ensure_ascii=False), encoding="utf-8")
    for name in ("soch.json", "lines.md"):                     # the script's lines and what is to be seen on them: with these a chain's film is made on the game's own world
        for at in (name, f"slips/{name}"):
            try:
                (source / name).write_bytes(vm_studio.read_bytes(args.from_run, at))
                break
            except Exception:                                   # a run that has none makes its games all the same
                continue
    aage(args.from_run, out, summary)
    summary["disha"] = taraf(args.from_run, source, out)
    slips, persons = khel_tasveer.slips(source), khel_tasveer.sharir_hukm(source)
    drawn_for_films = chitra(args.from_run, client, model, out, summary, getattr(args, "course", "") or "")
    chhoti = dabbe(args.from_run, client, model, out, summary, getattr(args, "course", "") or "")
    if drawn_for_films is None and chhoti is not None:
        drawn_for_films = {"ordered": chhoti["ordered"], "drawn": chhoti["patte"], "baaki": chhoti["baaki"]}
    if not slips and not persons and drawn_for_films is not None:
        came = drawn_for_films["ordered"] > len(drawn_for_films["baaki"])          # a picture that did not come right is asked for by its film; only when none did has this step failed
        summary.update(status="ok" if came else "needs_fix", slips=0, bane=0, pictures=drawn_for_films["drawn"], problems=[f"{w}: {why}" for w, why in drawn_for_films["baaki"].items()], model=model)
        return
    if not slips and not persons:
        raise RuntimeError("the run has no slip that asks for a picture (khel-dhaara.json, khel-jaal.json, khel-pehchaan.json, khel-sharir.json)")
    if look is None:
        python = vm_studio.parts_python() or sys.executable
        look = lambda: eyes(python, source, out / "khel", pictures, at_path)
    at, why, again, drawn, report, pehle = {}, {}, set(), 0, {}, {}
    orders = [row for sid, kind, slip in slips for row in khel_tasveer.hukm(sid, kind, slip)] + persons
    rakhi: set = set()                                                  # pictures of an earlier run that are only looked at: that is no drawing, and two may still follow
    for baar in range(khel_tasveer.BAAR + 1):
        if baar == khel_tasveer.BAAR and not again & rakhi:
            break
        for pid, order, names in orders:
            if baar == khel_tasveer.BAAR and pid not in rakhi:
                continue
            if baar and pid not in again or drawn >= SABSE:
                continue
            target = pictures / f"{pid}.png"
            if target.exists():
                target.rename(pictures / f"{pid}.pehli.png")          # kept: what was wrong in it is what BIE learns from
            kept = None if baar else drawn_before(args.from_run, pid)
            if kept:
                rakhi.add(pid)
                target.write_bytes(kept)                               # an earlier run of this step has drawn it: it is only looked at again
            else:
                vm_studio.draw(client, order + (khel_tasveer.PHIR.format(why="; ".join(why[pid][:3])) if baar else ""), target)
                drawn += 1
            at[pid] = phir_dekho(client, model, target, names, order, point(client, model, target, names)) if names else {}
            summary.setdefault("orders", []).append({"id": pid, "baar": baar + 1, "not_seen": [n for n in names if n not in at[pid]], **({"kept": True} if kept else {})})
        at_path.write_text(json.dumps(at, ensure_ascii=False, indent=1), encoding="utf-8")
        report = look()
        left = [r for r in report["khel"] if not r["bana"]]
        worse = [r for r in left if len(r["problems"]) > len(pehle.get(r["id"], (r["problems"],))[0])]
        for r in worse:                                                 # the new drawing is further from what was ordered than the one before it (bi7-f: one place overlooked, and then a round that does not close): the better one stays
            for pid, was in pehle[r["id"]][1].items():
                (pictures / f"{pid}.png").rename(pictures / f"{pid}.doosri.png")
                (pictures / f"{pid}.pehli.png").rename(pictures / f"{pid}.png")
                at[pid] = was
            summary.setdefault("orders", []).append({"id": r["id"], "wapas": "the picture before it is nearer to the order", "problems": r["problems"][:4]})
        if worse:
            at_path.write_text(json.dumps(at, ensure_ascii=False, indent=1), encoding="utf-8")
            report = look()
            left = [r for r in report["khel"] if not r["bana"]]
        pehle = {r["id"]: (r["problems"], {pid: at[pid] for pid in r.get("phir") or [r["id"]] if pid in at}) for r in left}
        why = {pid: r["problems"] or ["it could not be used"] for r in left for pid in r.get("phir") or [r["id"]]}
        again = set(why)
        if not left:
            break
    summary.update(status="ok" if not left else "needs_fix", slips=report.get("slips", len(slips)), bane=report.get("bane", 0), pictures=drawn, problems=[f"{r['id']}: {'; '.join(r['problems'])}" for r in left], model=model,
                   **({"film": {k: {x: v for x, v in r.items() if x != "baaki"} for k, r in report["film"].items()}} if report.get("film") else {}))
