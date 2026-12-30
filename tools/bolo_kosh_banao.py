"""bie/brain/bolo_kosh.json, made from the voices BIE's own makers have written: python tools/bolo_kosh_banao.py <folder with voices.json and shabd.json files> [<folder> ...]"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from bie.brain import bolo_kosh  # noqa: E402


def pairs(folders: list) -> list:
    """Every line with each voice written for it, once."""
    seen = {}
    for folder in folders:
        for file in sorted(Path(folder).rglob("*.json")):
            data = json.loads(file.read_text(encoding="utf-8"))
            if isinstance(data, dict) and str(data.get("schema") or "").startswith("bie.shabd-heading/"):      # the words a heading's writer was asked for: each is a line of one word
                data = {w: v for w, v in (data.get("bolo") or {}).items()}
            for line, voice in data.items() if isinstance(data, dict) else ():
                if isinstance(voice, str) and bolo_kosh.NAGARI.search(voice):
                    seen[(line.strip(), voice.strip())] = None
    return list(seen)


if __name__ == "__main__":
    got = pairs(sys.argv[1:])
    table = bolo_kosh.seekho(got)
    bolo_kosh.FILE.write_text(json.dumps({**table, "se": f"{len({a for a, _ in got})} lines of BIE's films, the voices their makers wrote"}, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
    print(len(table["shabd"]), "words,", len(table["paas"]), "beside a neighbour")
