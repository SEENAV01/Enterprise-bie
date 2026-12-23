"""A page of a shared model (bie/brain/saancha) that runs: every count on the screen, a step at a time, any machine stopped
by a tap, and the model's own what-ifs (register 2.2: "Navin ko model page"). One file, no server, no AI.

    python tools/saancha_page.py shwasan_ets --out page.html
"""
from __future__ import annotations

import argparse
import copy
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from bie.brain import saancha  # noqa: E402
from bie.brain.saancha import sawaal  # noqa: E402


def page(model: dict, title: str = "") -> str:
    """The page of a model that holds; a model with a fault gets none."""
    wrong = saancha.jaanch(model)
    if wrong:
        raise ValueError("; ".join(wrong))
    model = copy.deepcopy(model)
    for fact in model.get("kitab") or []:
        fact["model"] = saancha.naap(model, fact)
    model["sawaal"] = sawaal.banao(model)              # each answer worked out by the model itself
    here = Path(saancha.__file__).resolve().parent
    html = (here / "page.html").read_text(encoding="utf-8")
    safe = json.dumps(model, ensure_ascii=False).replace("<", "\\u003c").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    name = (title or str(model.get("naam") or model.get("id") or "Model")).replace("&", "&amp;").replace("<", "&lt;")
    return (html.replace("__TITLE__", name).replace("/*ENGINE*/", (here / "chalao.js").read_text(encoding="utf-8"))
            .replace("/*MODEL*/null", safe))


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("model", choices=saancha.sab())
    p.add_argument("--title", default="")
    p.add_argument("--out", required=True)
    a = p.parse_args()
    Path(a.out).write_text(page(saancha.lao(a.model), a.title), encoding="utf-8")
    print(f"{a.out}: {len(saancha.lao(a.model)['kadam'])} steps")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
