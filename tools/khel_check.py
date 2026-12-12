"""Check a section's game form (bie.khel/1) the way BIE's game stage does before it builds the page.

    python -B tools/khel_check.py FORM.json [--book CHAPTER.txt]

Prints every problem, one per line, each named exactly so the writer can fix it without guessing; exits 1 when there is
any. With ``--book`` (the chapter's text as BIE read it) every ``book`` line must be the book's own words, and every
challenge blank, with its right word filled in, must be the book's sentence.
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
    ap.add_argument("--book", type=Path)
    args = ap.parse_args(argv)
    form = json.loads(args.form.read_text(encoding="utf-8"))
    book = args.book.read_text(encoding="utf-8") if args.book else None
    problems = khel.problems(form, book)
    for p in problems:
        print(p)
    print(f"{len(problems)} problem(s)" + ("" if book is not None else " (book lines not checked: no --book)"))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
