"""The lock on the order of work (NIYAM K-3): one stage of the mission is open, and only its work goes into main.

    python tools/kram_taala.py "<title of the change>" [file ...]

docs/roadmap/KHULA.json says which stage is open. A change names its work at the head of its title: "Stage 1: ..." for
the open stage, or one of the few kinds that may go beside it ("Records: ...", "Astra Kaam 42: ...", "Gate: ...").
Anything else is refused with the reason. A new thought is not work: it goes into the same file's list "baad".
The names of the changed files are given too: what calls itself "Records" may touch docs/roadmap alone.
"""
from __future__ import annotations
import json
import re
import sys
from pathlib import Path

FILE = Path(__file__).resolve().parents[1] / "docs" / "roadmap" / "KHULA.json"


def padho(path: Path = FILE) -> dict:
    d = json.loads(path.read_text(encoding="utf-8"))
    if d.get("schema") != "bie.khula/1" or not isinstance(d.get("khula"), int) or not str(d.get("haan") or "").strip():
        raise ValueError(f"{path.name}: it must name one open stage (a whole number) and the word of Navin that opened it")
    return d


def roko(title: str, files: list[str], d: dict) -> str:
    """Why this change may not go in now; empty when it may."""
    t = title.strip()
    m = re.match(r"Stage (\d+)\b", t)
    if m:
        return "" if int(m[1]) == d["khula"] else f"stage {m[1]} is not open: the open one is stage {d['khula']}"
    for naam in d.get("saath") or {}:
        if re.match(re.escape(naam) + r"( \d+)?:", t):
            bahar = [f for f in files if not f.startswith("docs/roadmap/")]
            if naam == "Records" and (bahar or not files):
                return "records touch docs/roadmap alone" + (f", and this changes {bahar[0]}" if bahar else ", and no file was named")
            return ""
    return f"the title names no work of the mission: begin it with \"Stage {d['khula']}: \" or " + ", ".join(f'"{n}: "' for n in d.get("saath") or {})


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__); return 2
    why = roko(argv[0], argv[1:], padho())
    print(f"REFUSED: {why}" if why else "ok"); return 1 if why else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
