"""Build a section's game page from its game form (bie.khel/1): voices, pictures and the player in one file.

    python -B tools/khel_build.py FORM.json --assets DIR --out GAME.html [--voice] [--voice-dir DIR] [--book CHAPTER.txt]

``--assets`` is the folder the form's picture paths are relative to. ``--voice`` says every line in its speaker's own
voice first (Kokoro through ``bie.brain.studio_voice``, free, on the CPU; the files go to ``--voice-dir``, kept, so a
second build reuses them); without it, lines already in ``--voice-dir`` are used and the rest play silently for their
length. The form is checked first (``tools/khel_check.py``); a form with problems is not built.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from bie.brain import khel  # noqa: E402


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("form", type=Path)
    ap.add_argument("--assets", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--voice", action="store_true")
    ap.add_argument("--voice-dir", type=Path)
    ap.add_argument("--book", type=Path)
    ap.add_argument("--kicker")
    args = ap.parse_args(argv)
    form = json.loads(args.form.read_text(encoding="utf-8"))
    problems = khel.problems(form, args.book.read_text(encoding="utf-8") if args.book else None)
    if problems:
        print("\n".join(problems))
        print(f"{len(problems)} problem(s): not built")
        return 1
    voice_dir = args.voice_dir or args.out.parent / "voice"
    if args.voice:
        have = {p.stem for p in voice_dir.glob("*.mp3")} if voice_dir.exists() else set()
        khel.voices(form, voice_dir, only={k for k in form["lines"] if k not in have} or {"__none__"})
    report = khel.build(form, args.out, assets=args.assets, voice_dir=voice_dir, kicker=args.kicker)
    print(json.dumps(report))
    return 0


if __name__ == "__main__":
    sys.exit(main())
