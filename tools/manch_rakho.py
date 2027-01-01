"""Keeps a place's or a mover's picture that BIE has drawn, so that no film draws it again (1 January 2027, works 2 and 6 of docs/roadmap/MISSION.md).

The road, the railway line, the red car and the ball are asked with the same words for every film (``bie/brain/manch.py``), and each film drew them anew: one to
four of its pictures, about 50 seconds each, and a road that looked different in every film of one chapter. What has been drawn once, looked at and found right lies in
``bie/brain/manch_chitra`` with its job and the words it was asked with; a picture whose words have changed since is drawn again (``manch.rakha``).

    python3 tools/manch_rakho.py <an image run's folder> [<id> ...]
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def rakho(run: Path, ids: list, prompts: dict | None = None) -> list:
    """Puts the run's pictures of these ids (all it has, when none is named) on the shelf; the words each was asked with come from the run's own prompts.json, or from ``prompts``."""
    from PIL import Image

    from bie.brain import manch
    said = prompts or {p["id"]: p["prompt"] for p in json.loads((run / "prompts.json").read_text(encoding="utf-8"))["prompts"]}
    manch.SHELF.mkdir(exist_ok=True)
    record = manch.SHELF / "kahan_se.json"
    have = json.loads(record.read_text(encoding="utf-8")) if record.exists() else {}
    out = []
    for path in sorted((run / "images").iterdir()):
        pid = path.stem
        if pid not in said or ids and pid not in ids:
            continue
        target = manch.SHELF / f"{pid}.webp"
        with Image.open(path) as im:
            im.convert("RGB").save(target, "WEBP", quality=93, method=6)
            size = list(im.size)
        have[pid] = {"job": re.sub(r"^vm-|-brain-image$", "", run.name), "maker": "Codex on the ChatGPT plan", "prompt": said[pid], "sha256": hashlib.sha256(target.read_bytes()).hexdigest(), "size": size}
        out.append(pid)
    record.write_text(json.dumps(have, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    return out


if __name__ == "__main__":
    print(", ".join(rakho(Path(sys.argv[1]), sys.argv[2:])))
