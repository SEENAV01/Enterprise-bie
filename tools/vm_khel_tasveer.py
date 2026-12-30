"""The studio step that turns a run's slips into playable games on their own pictures (stage ``tasveer``, 29 December 2026).

    python -B tools/vm_studio.py --stage tasveer --from-run <a tags run with khel-dhaara.json or khel-jaal.json> --out <folder>

The writer's slips (``dhaara_parchi``, ``jaal_parchi``) each order one picture. Codex draws it through the plan (as the film stage does), and in one
look points at the places the slip names; BIE's eyes find each place's outline in the parts environment, where SAM 2.1 is
(``tools/khel_tasveer.py``); code says whether the picture can carry the run. One that cannot is drawn once more with the reason. A slip of a person who walks or pushes
(``sharir_parchi``) needs a puppet and its grounds: each is drawn once for all of them, and nothing is pointed at. At most
``SABSE`` pictures a job. No writer is called, nothing is billed in rupees, and nothing new is installed."""
from __future__ import annotations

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
    slips, persons = khel_tasveer.slips(source), khel_tasveer.sharir_hukm(source)
    if not slips and not persons:
        raise RuntimeError("the run has no slip that asks for a picture (khel-dhaara.json, khel-jaal.json, khel-pehchaan.json, khel-sharir.json)")
    if look is None:
        python = vm_studio.parts_python() or sys.executable
        look = lambda: eyes(python, source, out / "khel", pictures, at_path)
    at, why, again, drawn, report = {}, {}, set(), 0, {}
    orders = [row for sid, kind, slip in slips for row in khel_tasveer.hukm(sid, kind, slip)] + persons
    for baar in range(khel_tasveer.BAAR):
        for pid, order, names in orders:
            if baar and pid not in again or drawn >= SABSE:
                continue
            target = pictures / f"{pid}.png"
            if target.exists():
                target.rename(pictures / f"{pid}.pehli.png")          # kept: what was wrong in it is what BIE learns from
            kept = None if baar else drawn_before(args.from_run, pid)
            if kept:
                target.write_bytes(kept)                               # an earlier run of this step has drawn it: it is only looked at again
            else:
                vm_studio.draw(client, order + (khel_tasveer.PHIR.format(why="; ".join(why[pid][:3])) if baar else ""), target)
                drawn += 1
            at[pid] = point(client, model, target, names) if names else {}
            summary.setdefault("orders", []).append({"id": pid, "baar": baar + 1, "not_seen": [n for n in names if n not in at[pid]], **({"kept": True} if kept else {})})
        at_path.write_text(json.dumps(at, ensure_ascii=False, indent=1), encoding="utf-8")
        report = look()
        left = [r for r in report["khel"] if not r["bana"]]
        why = {pid: r["problems"] or ["it could not be used"] for r in left for pid in r.get("phir") or [r["id"]]}
        again = set(why)
        if not left:
            break
    summary.update(status="ok" if not left else "needs_fix", slips=report.get("slips", len(slips)), bane=report.get("bane", 0), pictures=drawn, problems=[f"{r['id']}: {'; '.join(r['problems'])}" for r in left], model=model,
                   **({"film": {k: {x: v for x, v in r.items() if x != "baaki"} for k, r in report["film"].items()}} if report.get("film") else {}))
