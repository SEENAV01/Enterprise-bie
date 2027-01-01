"""What BIE can show, measured and not claimed: over the films that one who hears nothing has looked at (``mook.json``), how many lines of each kind he understood. A kind is what happens on the line (the form's "kriya": opening, filling, counting, joining ...)
and in what sort of world it happens (everyday, a cell, atoms, a drawing of code's own).

Navin, 1 January 2027, 13:17: "bie ki saari capabilities jo hume chahiye ... wo puri kar leni chahiye kya pata kab kis cheej ki kami bie mein reh jaye jiski jarurat pade". A capability counts here only when a film of BIE's own has shown it to somebody.

    python3 tools/kaabiliyat.py <run folder> [<run folder> ...] [--json out.json]

Each film is counted once, by its last look; a look whose pictures stood still says nothing and is left out. Films of passed headings may be given; nothing is changed."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

KHADA = 0.75                     # a look in which so many lines "stood still" is a fault of the look (jobs bi9-d and bi10-d), not of the film
KAM = 5                          # so few lines prove nothing either way


def film(folder: Path) -> dict | None:
    """{"film", "lines": [{"n", "kriya", "duniya", "saaf"}]} of one run; None when nobody has looked at it without its sound, or the look stood still."""
    try:
        mook, form = (json.loads((folder / name).read_text(encoding="utf-8")) for name in ("mook.json", "chhaya.json"))
    except (OSError, ValueError):
        return None
    lines = [x for x in form.get("lines") or [] if str(x.get("n") or "").isdigit()]
    said = {int(x["n"]): x for x in mook.get("lines") or []}
    if not lines or sum(str(x.get("dekha") or "").strip().lower() == "khada" for x in said.values()) >= KHADA * len(lines):
        return None
    scale = {d.get("naam"): d.get("scale") for d in form.get("duniya") or []}
    return {"film": str(form.get("film") or folder.name), "lines": [{"n": int(x["n"]), "kriya": str(x.get("kriya") or "-"), "duniya": str(scale.get(x.get("duniya")) or "apni duniya"), "saaf": said.get(int(x["n"]), {}).get("haal", "saaf") == "saaf"}
                                                                   for x in lines]}


def ginti(films: list) -> dict:
    """{"kriya": {name: [understood, of]}, "duniya": {...}, "dono": {"kriya · duniya": [...]}, "films", "lines"}, the weakest first among those with enough lines."""
    out = {"kriya": {}, "duniya": {}, "dono": {}}
    for f in films:
        for x in f["lines"]:
            for key, name in (("kriya", x["kriya"]), ("duniya", x["duniya"]), ("dono", f"{x['kriya']} · {x['duniya']}")):
                row = out[key].setdefault(name, [0, 0])
                row[0] += x["saaf"]
                row[1] += 1
    kram = lambda row: (row[1][1] < KAM, row[1][0] / row[1][1], -row[1][1])
    return {**{k: dict(sorted(v.items(), key=kram)) for k, v in out.items()}, "films": [f["film"] for f in films], "lines": sum(len(f["lines"]) for f in films)}


def likho(got: dict) -> str:
    out = [f"{got['lines']} lines of {len(got['films'])} films: {', '.join(got['films'])}"]
    for key, title in (("duniya", "In what sort of world"), ("kriya", "What happens"), ("dono", "Both")):
        out += ["", f"{title} | understood | of | share", "--- | --- | --- | ---"]
        out += [f"{name} | {a} | {b} | {round(100 * a / b)} %" + (" (too few to say)" if b < KAM else "") for name, (a, b) in got[key].items()]
    return "\n".join(out)


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("runs", nargs="+")
    p.add_argument("--json", default="")
    a = p.parse_args(argv)
    last: dict = {}
    for r in a.runs:                                     # in the order given: a later look at the same film takes the place of the earlier
        got = film(Path(r))
        if got:
            last[got["film"]] = got
        else:
            print(f"left out: {Path(r).name}", file=sys.stderr)
    got = ginti(list(last.values()))
    if a.json:
        Path(a.json).write_text(json.dumps(got, ensure_ascii=False, indent=1), encoding="utf-8")
    print(likho(got))
    return 0 if got["lines"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
