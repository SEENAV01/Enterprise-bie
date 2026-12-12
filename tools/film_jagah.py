"""Jagah jaanch: a film's places and hidings judged on its own screen (part 6, step 4; bie/brain/jagah.py).

usage: python3 tools/film_jagah.py LOOK_DIR (MAPS.json CHHAYA.json | PASSED.json.gz) [--out jagah.json]

LOOK_DIR is what ``tools/film_look.py --steps`` wrote (look.json and steps.json). Every line is judged on the three
rules of the placement engine: the place is true (what the line puts in a place ends inside it, what leaves a place
leaves it, what may not reach a place never does), nothing hides another (a mark on a moving thing or on a word, a
word or a mark on a small part of the picture), no heap (two moving things one on the other). Each fault carries the
film second it was first seen, for its frame."""
from __future__ import annotations

import argparse
import gzip
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from bie.brain import jagah  # noqa: E402

STEP_S = 0.1


def judge(look: dict, steps: dict, maps: dict, chhaya: dict) -> dict:
    worlds = (maps or {}).get("worlds") or {}
    claims = jagah.claims(chhaya, maps)
    lines, faults = [], []
    for line in look.get("lines") or []:
        n = int(line["n"])
        world = worlds.get(line.get("place") or "") or {}
        here = steps.get(str(n)) or steps.get(n) or []
        got = []
        for claim in [c for c in claims if c["line"] == n]:
            for text in jagah.place_faults(claim, world, here, float(line.get("start_pt") or 0)):
                got.append({"rule": "place", "text": text, "at": line.get("end")})
        moments = [(st["t"], jagah.judge_moment(st.get("see") or {}, world)) for st in here]
        for key, what in (("marks_on_things", "the mark {0} stands on a moving thing"),
                          ("marks_on_words", "the mark {0} lies on the word '{1}'"),
                          ("parts_hidden", "'{0}' hides the part {1}"),
                          ("heaps", "two moving things lie one on the other")):
            for pair, seconds, first in jagah.lasting(moments, STEP_S, key):
                got.append({"rule": "hide" if key != "heaps" else "heap",
                            "text": what.format(*pair) + f" for {seconds} s", "at": first})
        lines.append({"n": n, "shot": line.get("shot"), "text": line.get("text"), "faults": got})
        faults += [f"line {n} ({line.get('shot')}): {g['text']}" for g in got]
    count = {rule: sum(1 for l in lines for g in l["faults"] if g["rule"] == rule) for rule in ("place", "hide", "heap")}
    return {"claims": len(claims), "count": count, "faults": faults, "lines": lines}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("look")
    ap.add_argument("inputs", nargs="+")
    ap.add_argument("--out", default="")
    ap.add_argument("--form", default="", help="the film form (film.json): its names are judged too")
    a = ap.parse_args(argv)
    look_dir = Path(a.look)
    look = json.loads((look_dir / "look.json").read_text(encoding="utf-8"))
    steps = json.loads((look_dir / "steps.json").read_text(encoding="utf-8"))
    if len(a.inputs) == 1:
        kept = json.load(gzip.open(a.inputs[0], "rt", encoding="utf-8"))
        maps, chhaya = kept["maps"], kept["chhaya"]
    else:
        maps = json.loads(Path(a.inputs[0]).read_text(encoding="utf-8"))
        chhaya = json.loads(Path(a.inputs[1]).read_text(encoding="utf-8"))
    report = judge(look, steps, maps, chhaya)
    if a.form:
        off = jagah.names_off(json.loads(Path(a.form).read_text(encoding="utf-8")), maps)
        report["faults"] += off
        report["count"]["name"] = len(off)
    out = Path(a.out) if a.out else look_dir / "jagah.json"
    out.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({"claims": report["claims"], "count": report["count"]}))
    for f in report["faults"]:
        print(" ", f)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
