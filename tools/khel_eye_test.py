"""The game eye's own test: faults of the kinds the AI reviews fixed, put one at a time into a game that passed, each
played with shots; a fault is caught when the eye names its thing in a shot where the game as it was has no such finding
(Navin's goal of 18 December 2026: the game's picture review, about 16.5 M of a game's 25 M tokens, gives way to code
wherever code is shown to catch as much; research direction R2, educational mutation testing).

    python -B tools/khel_eye_test.py GAME.html --plan MUTATIONS.json --out DIR

The plan: {"mutations": [{"name": "...", "kind": "hidden" | "cut" | "paper" | "markup", "target": "face pepcase",
"set": {"/world/places/pd/label": [432.0, 305.5], ...}}]}: each key a path into the page's game form, each value what it
becomes. The original and every mutation are played (``tools/khel_play.py --wrong --shots --parallel``) and
``DIR/results.json`` says, per mutation, whether it was caught and in which shots. A mutation whose fault the game
already shows (the original has the same finding in the same shot) is said to be "already there", not counted. The
originals are never changed; nothing here decides a game's pass.
"""
from __future__ import annotations

import argparse
import copy
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from bie.brain import khel  # noqa: E402
import khel_play  # noqa: E402

SIZE = (844, 390)


def put(form: dict, path: str, value) -> None:
    """Set one value in the form at a path such as "/world/places/pd/label" (a missing key is made)."""
    keys = [k for k in path.split("/") if k]
    if not keys:
        raise ValueError("an empty path")
    at = form
    for k in keys[:-1]:
        at = at[int(k)] if isinstance(at, list) else at.setdefault(k, {})
    if isinstance(at, list):
        at[int(keys[-1])] = value
    else:
        at[keys[-1]] = value


def findings(play_dir: Path, form: dict) -> set:
    """Every finding of the eye, shot by shot: {(shot, rule, what, by)}."""
    report = json.loads((play_dir / "report.json").read_text(encoding="utf-8"))
    names = khel_play.names_of(form)
    return {(shot, *f) for shot, scene in (report.get("scene") or {}).items()
            for f in khel_play.scene_faults(scene, SIZE, names)}


def caught(mutation: dict, base: set, got: set) -> dict:
    """Whether the eye named the mutation's thing in a shot where the original has no such finding."""
    kind, target = mutation.get("kind", ""), mutation.get("target", "")

    def hits(found):
        return {f for f in found if f[1] == kind and (kind in ("paper", "markup") or target in f[2] or target in f[3])}
    new, old = hits(got - base), hits(got & base)
    return {"caught": bool(new), "shots": sorted({f[0] for f in new})[:6], "already_there": bool(old) and not new}


def play(page: Path, form: dict, out: Path) -> Path:
    out.mkdir(parents=True, exist_ok=True)
    (out / "KHEL.html").write_text(khel._page(form), encoding="utf-8")
    (out / "KHEL.form.json").write_text(json.dumps(form, ensure_ascii=False), encoding="utf-8")
    subprocess.run([sys.executable, "-B", str(ROOT / "tools" / "khel_play.py"), str(out / "KHEL.html"), "--form",
                    str(out / "KHEL.form.json"), "--out", str(out / "play"), "--wrong", "--shots", "--parallel"],
                   capture_output=True, text=True, timeout=3600)
    return out / "play"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("page", type=Path)
    ap.add_argument("--plan", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args(argv)
    form = khel.form_of(args.page.read_text(encoding="utf-8"))
    plan = json.loads(args.plan.read_text(encoding="utf-8"))
    base = findings(play(args.page, copy.deepcopy(form), args.out / "original"), form)
    results = {}
    for m in plan.get("mutations") or []:
        f = copy.deepcopy(form)
        for path, value in (m.get("set") or {}).items():
            put(f, path, value)
        got = findings(play(args.page, f, args.out / m["name"]), f)
        results[m["name"]] = dict(caught(m, base, got), kind=m.get("kind"), target=m.get("target"))
    counted = [r for r in results.values() if not r["already_there"]]
    summary = {"mutations": len(results), "counted": len(counted), "caught": sum(r["caught"] for r in counted),
               "original_findings": len(base), "results": results}
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "results.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: summary[k] for k in ("mutations", "counted", "caught", "original_findings")}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
