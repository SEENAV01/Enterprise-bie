"""Build a section's game page from its game form (bie.khel/1): voices, pictures and the player in one file.

    python -B tools/khel_build.py FORM.json --assets DIR --out GAME.html [--voice] [--voice-dir DIR] [--book CHAPTER.txt]
                                  [--plan WORLD-PLAN.json --film FILM_DIR [--cut CUT.json]]

``--assets`` is the folder the form's picture paths are relative to. ``--voice`` says every line in its speaker's own
voice first (Kokoro through ``bie.brain.studio_voice``, free, on the CPU; the files go to ``--voice-dir``, kept, so a
second build reuses them); without it, lines already in ``--voice-dir`` are used and the rest play silently for their
length. The form is checked first (``tools/khel_check.py``); a form with problems is not built.

With ``--plan`` and ``--film`` the world is built by code from the brain's world plan on the film's picture (its places
by BIE's eyes: SAM where it runs, else a grow over colour), with the parts the cutter cut (``--cut``: the result of
``tools/picture_parts_worker.py``; a part it missed gets a stand-in cut), into ``--assets``; the placed form is written
beside the page as ``<page>.form.json`` (what the play-tester reads) and what the builder found as
``<page>.world.json``.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from bie.brain import khel, khel_jod, khel_world  # noqa: E402


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("form", type=Path)
    ap.add_argument("--assets", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--voice", action="store_true")
    ap.add_argument("--voice-dir", type=Path)
    ap.add_argument("--book", type=Path)
    ap.add_argument("--kicker")
    ap.add_argument("--plan", type=Path)
    ap.add_argument("--film", type=Path)
    ap.add_argument("--cut", type=Path)
    ap.add_argument("--world-only", action="store_true", help="with --plan: build the world and the placed form, no page")
    args = ap.parse_args(argv)
    form = json.loads(args.form.read_text(encoding="utf-8"))
    if args.plan:
        sys.path.insert(0, str(ROOT / "tools"))
        import khel_check
        cut, notes = None, []
        if args.cut:
            cut, notes = khel_world.cut_from_result(json.loads(args.cut.read_text(encoding="utf-8")))
        args.assets.mkdir(parents=True, exist_ok=True)
        form, found = khel_check.with_world(form, json.loads(args.plan.read_text(encoding="utf-8")), args.film,
                                            cutter=None, cut=cut, assets=args.assets)
        stem = args.out.with_suffix("")
        Path(f"{stem}.world.json").write_text(json.dumps({"cutter": notes, "builder": found}, ensure_ascii=False, indent=1),
                                              encoding="utf-8")
        if not form.get("world"):
            print("\n".join(found))
            print(f"{len(found)} problem(s): not built")
            return 1
        form = khel_jod.apply(form)              # how each question is played, round by round: chosen by code
        Path(f"{stem}.form.json").write_text(json.dumps(form, ensure_ascii=False, indent=1), encoding="utf-8")
        if args.world_only:                      # the studio machine builds the world where SAM runs, the page where the voice does
            print(json.dumps({"form": f"{stem}.form.json", "found": found}, ensure_ascii=False))
            return 0
    problems = khel.problems(form, args.book.read_text(encoding="utf-8") if args.book else None)
    if problems:
        print("\n".join(problems))
        print(f"{len(problems)} problem(s): not built")
        return 1
    voice_dir = args.voice_dir or args.out.parent / "voice"
    if args.voice:                               # only the lines with no voice yet, or whose words changed
        khel.voices(form, voice_dir, only=khel.stale_voices(form, voice_dir))
    report = khel.build(form, args.out, assets=args.assets, voice_dir=voice_dir, kicker=args.kicker)
    print(json.dumps(report))
    return 0


if __name__ == "__main__":
    sys.exit(main())
