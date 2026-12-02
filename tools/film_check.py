"""BIE's checks on a film form, for the film maker's self-check (Navin, 2 December 2026, 22:47: "yess for the claude film
step"; `.claude/skills/bie-scene-planner`). Prints BIE's own problems with the form (`studio_film.problems` against the
heading's question, `dream_problems` for the newer tools), the script's lines the form does not say in order, and the
shape of the pictures file. It only reads; BIE's film stage still runs its own checks on what is handed over.

    python3 tools/film_check.py --film film.json --question question.json [--pictures pictures.json] [--json out.json]

Exit status 0 when nothing is found, 1 otherwise.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from bie.brain import studio_film  # noqa: E402

PICTURE_ID = re.compile(r"^[a-z0-9][a-z0-9-]{0,40}$")


def said_in_order(film: dict, question: dict) -> list:
    """The script's lines the form does not say, word for word and in order (rule B8)."""
    want = [str(x.get("roman") or "").strip() for x in question.get("teacher_lines") or []]
    said = [str(s.get("roman") or "").strip() for sh in film.get("shots") or [] for s in sh.get("sentences") or []]
    if said == want:
        return []
    out = []
    for n, (a, b) in enumerate(zip(want, said), 1):
        if a != b:
            out.append(f"line {n}: the form says {b[:60]!r} where the script says {a[:60]!r}")
            break
    if len(said) != len(want):
        out.append(f"the form has {len(said)} lines; the script has {len(want)}")
    return out


def picture_problems(pictures: dict, film: dict) -> list:
    """The pictures file: {"pictures": [{"id", "prompt", "grid"}], "shots": {shot id: picture id or "<id>-<frame>"}}.
    Every shot that is not the same picture again (same_as) or a 3D scene has one; a grid's frames are <id>-1..4."""
    out = []
    items = pictures.get("pictures") if isinstance(pictures, dict) else None
    if not isinstance(items, list) or not items:
        return ["pictures: a list of {id, prompt, grid}"]
    names = set()
    for p in items:
        pid = str((p or {}).get("id") or "")
        if not PICTURE_ID.match(pid):
            out.append(f"picture {pid!r}: an id of lower-case letters, digits and dashes")
            continue
        if pid in names:
            out.append(f"picture {pid}: named twice")
        names.add(pid)
        if len(str(p.get("prompt") or "")) < 40:
            out.append(f"picture {pid}: its prompt is too short to draw from")
        if p.get("grid"):
            names.update(f"{pid}-{k}" for k in (1, 2, 3, 4))
    shots = pictures.get("shots") if isinstance(pictures.get("shots"), dict) else {}
    for shot in film.get("shots") or []:
        visual = shot.get("visual") or {}
        if (visual.get("same_as") or "").strip() or visual.get("scene3d"):
            continue
        name = shots.get(shot.get("id"))
        if not name:
            out.append(f"shot {shot.get('id')}: no picture in pictures.json")
        elif name not in names:
            out.append(f"shot {shot.get('id')}: picture {name!r} is not in the list")
    # the pictures of a shot's visual.steps, in order, and the photos with the 2.5D camera
    steps_of = {s.get("id"): (s.get("visual") or {}).get("steps") or [] for s in film.get("shots") or []}
    for sid, listed in (pictures.get("states") or {}).items():
        if sid not in steps_of:
            out.append(f"states {sid}: no such shot")
        elif not isinstance(listed, list) or len(listed) != len(steps_of[sid]):
            out.append(f"states {sid}: one picture for each of its {len(steps_of[sid])} visual.steps")
        else:
            out += [f"states {sid}: picture {n!r} is not in the list" for n in listed if n not in names]
    out += [f"depth {sid}: no picture for this shot" for sid in pictures.get("depth") or [] if sid not in shots]
    return out


def check(film: dict, question: dict, pictures: dict | None = None) -> dict:
    q = dict(question)
    q["chapter_terms"] = frozenset(q.get("chapter_terms") or [])
    out = {"problems": studio_film.problems(film, q), "dream_problems": studio_film.dream_problems(film),
           "lines": said_in_order(film, question)}
    if pictures is not None:
        out["pictures"] = picture_problems(pictures, film)
    out["found"] = sum(len(v) for v in out.values() if isinstance(v, list))
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--film", required=True)
    ap.add_argument("--question", required=True)
    ap.add_argument("--pictures", default="")
    ap.add_argument("--json", default="")
    args = ap.parse_args(argv)
    film = json.loads(Path(args.film).read_text(encoding="utf-8"))
    question = json.loads(Path(args.question).read_text(encoding="utf-8"))
    pictures = json.loads(Path(args.pictures).read_text(encoding="utf-8")) if args.pictures else None
    result = check(film, question, pictures)
    text = json.dumps(result, ensure_ascii=False, indent=1)
    if args.json:
        Path(args.json).write_text(text, encoding="utf-8")
    print(text)
    return 0 if not result["found"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
