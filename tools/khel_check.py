"""Check a section's game form (bie.khel/1) the way BIE's game stage does before it builds the page.

    python -B tools/khel_check.py FORM.json [--book CHAPTER.txt] [--plan WORLD-PLAN.json --film FILM_DIR]

Prints every problem, one per line, each named exactly so the writer can fix it without guessing; exits 1 when there is
any. With ``--book`` (the chapter's text as BIE read it) every ``book`` line must be the book's own words, and every
challenge blank, with its right word filled in, must be the book's sentence.

With ``--en-only`` the lines' Hinglish (``hi``) and Devanagari (``dev``) may still be empty: BIE's language step writes them
after the plan (``tools/vm_claude_khel.py``, the ``boli`` step).
With ``--plan`` (the brain's world plan, bie.khel-world/1) and ``--film`` (the film run's folder: ``maps.json`` and
``pictures/``), the world is built by code first (``bie.brain.khel_world``: places on the picture, name chips, faces,
bead slots, views; the parts as boxes, since the cutter runs only on the studio machine), the form's percent points are
placed on it, and the whole game is checked; what the world builder found (a view too tall for a phone) is printed too.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from bie.brain import khel, khel_world  # noqa: E402


def film_picture(film: Path, picture_id: str) -> Path | None:
    for ext in (".png", ".jpg", ".jpeg", ".webp"):
        if (film / "pictures" / (picture_id + ext)).exists():
            return film / "pictures" / (picture_id + ext)
    return None


def with_world(form: dict, plan: dict, film: Path, *, cutter=False, cut=None, assets=None) -> tuple[dict, list]:
    """The form with its world built from the plan on the film's picture, and what the builder found on the way
    (a plan that cannot be built leaves the form without a world)."""
    maps = json.loads((film / "maps.json").read_text(encoding="utf-8"))
    worlds = maps.get("worlds") or {}
    name = plan.get("film_world")
    if name not in worlds:
        return form, [f"world plan: film_world {name!r} is not a world of the film's maps.json (it has: {', '.join(worlds)})"]
    fw = worlds[name]
    pic = film_picture(film, str(fw.get("picture") or ""))
    if pic is None:
        return form, [f"world plan: the film has no picture {fw.get('picture')!r} for world {name!r}"]
    P = khel_world.plan_problems(plan, fw)
    if P:
        return form, P
    if assets is not None:                       # the page carries the picture: it goes beside the world's other files
        import shutil
        (assets / "pics").mkdir(parents=True, exist_ok=True)
        shutil.copy(pic, assets / "pics" / pic.name)
        pic = assets / "pics" / pic.name
    report = []
    world = khel_world.build(plan, pic, film_world=fw, cutter=cutter, cut=cut, assets=assets, report=report)
    return khel_world.place_form(form, world), report


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("form", type=Path)
    ap.add_argument("--book", type=Path)
    ap.add_argument("--plan", type=Path)
    ap.add_argument("--film", type=Path)
    ap.add_argument("--en-only", action="store_true",
                    help="the lines' English only: their Hinglish and Devanagari are written later by BIE's language step")
    args = ap.parse_args(argv)
    form = json.loads(args.form.read_text(encoding="utf-8"))
    book = args.book.read_text(encoding="utf-8") if args.book else None
    problems = []
    if args.plan:
        if not args.film:
            print("--plan needs --film (the film run's folder with maps.json and pictures/)")
            return 1
        form, problems = with_world(form, json.loads(args.plan.read_text(encoding="utf-8")), args.film)
    if form.get("world"):
        problems += khel.problems(form, book, voice_text=not args.en_only)
    elif not problems:
        problems.append("world is missing: give the form a world, or check it with --plan and --film")
    for p in problems:
        print(p)
    print(f"{len(problems)} problem(s)" + ("" if book is not None else " (book lines not checked: no --book)"))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
