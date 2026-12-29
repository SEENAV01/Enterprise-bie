"""The studio step that turns a run's slips into playable games on their own pictures (stage ``tasveer``, 29 December 2026).

    python -B tools/vm_studio.py --stage tasveer --from-run <a tags run with khel-dhaara.json or khel-jaal.json> --out <folder>

The writer's slips (``dhaara_parchi``, ``jaal_parchi``) each order one picture. Codex draws it through the plan (as the film stage does), and in one
look points at the places the slip names; BIE's eyes find each place's outline in the parts environment, where SAM 2.1 is
(``tools/khel_tasveer.py``); code says whether the picture can carry the run. One that cannot is drawn once more with the reason. A slip of a person who walks or pushes
(``sharir_parchi``) needs a puppet and its grounds: each is drawn once for all of them, and nothing is pointed at. At most
``SABSE`` pictures a job. No writer is called, nothing is billed in rupees, and nothing new is installed."""
from __future__ import annotations

import json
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
    "type": "object", "additionalProperties": False, "required": ["name", "seen", "x", "y"],
    "properties": {"name": {"type": "string"}, "seen": {"type": "boolean"}, "x": {"type": "number"}, "y": {"type": "number"}}}}}}
POOCHHO = """The picture is attached. For each name below give one point that lies well inside that very thing, far from its edge and on no other thing that stands
before it: x and y in percent of the picture's width and height, from the top left. seen is false when the thing is not in the picture. For a
hollow or open thing (a tube, a mouth of a furnace, a room) the point is in its empty inside. Names, each with how it was ordered:
{names}"""


def point(client, model: str, path: Path, names: dict) -> dict:
    """{name: [x, y]} of the places that are seen, by one look. ``names``: {name: how it was ordered}."""
    import vm_studio
    from bie.brain.studio import parse
    said = POOCHHO.format(names="\n".join(f"- {n}: {how}" if how else f"- {n}" for n, how in names.items()))
    reply = client.chat(model=model, messages=[{"role": "user", "content": [{"type": "text", "text": said}, vm_studio.vision_part(path)]}], schema=SCHEMA)
    got = parse(reply.get("content", "")) or {}
    return {str(r["name"]): [round(float(r["x"]), 1), round(float(r["y"]), 1)] for r in got.get("places") or []
            if r.get("seen") and r.get("name") in names and 0 <= float(r["x"]) <= 100 and 0 <= float(r["y"]) <= 100}


def eyes(python: str, run_folder: Path, out: Path, pictures: Path, at: Path) -> dict:
    """The games made from these pictures and points, in the environment that has SAM; the report as ``khel_tasveer`` writes it."""
    done = subprocess.run([python, "-B", str(ROOT / "tools" / "khel_tasveer.py"), str(run_folder), str(out), "--pictures", str(pictures), "--at", str(at)],
                          cwd=str(ROOT), capture_output=True, text=True, timeout=1800)
    report = out / "khel-tasveer.json"
    if done.returncode not in (0, 1) or not report.exists():
        raise RuntimeError(f"the eyes did not run: {(done.stderr or done.stdout)[-400:]}")
    return json.loads(report.read_text(encoding="utf-8"))


def run(args, client, model: str, out: Path, summary: dict, *, look=None) -> None:
    import vm_studio
    source, pictures, at_path = out / "slips", out / "pictures", out / "at.json"
    source.mkdir(parents=True, exist_ok=True)
    pictures.mkdir(exist_ok=True)
    for name in ("khel-dhaara.json", "khel-jaal.json", "khel-pehchaan.json", "khel-sharir.json"):
        found = vm_studio.maybe_json(args.from_run, name)
        if found:
            (source / name).write_text(json.dumps(found, ensure_ascii=False), encoding="utf-8")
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
            vm_studio.draw(client, order + (khel_tasveer.PHIR.format(why="; ".join(why[pid][:3])) if baar else ""), target)
            drawn += 1
            at[pid] = point(client, model, target, names) if names else {}
            summary.setdefault("orders", []).append({"id": pid, "baar": baar + 1, "not_seen": [n for n in names if n not in at[pid]]})
        at_path.write_text(json.dumps(at, ensure_ascii=False, indent=1), encoding="utf-8")
        report = look()
        left = [r for r in report["khel"] if not r["bana"]]
        why = {pid: r["problems"] or ["it could not be used"] for r in left for pid in r.get("phir") or [r["id"]]}
        again = set(why)
        if not left:
            break
    summary.update(status="ok" if not left else "needs_fix", slips=report.get("slips", len(slips)), bane=report.get("bane", 0), pictures=drawn, problems=[f"{r['id']}: {'; '.join(r['problems'])}" for r in left], model=model)
