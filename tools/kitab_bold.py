"""Make the books' bold words (``bie/brain/kitab_bold.json.gz``) that the script writer's self-check gives each heading
(``bie.brain.kitab_jaanch.bold_for_heading``) when its chapter map was made before the reader kept them.

    python -B tools/kitab_bold.py PDF... [--out bie/brain/kitab_bold.json.gz]

Each PDF is one chapter of the Class 11 NCERT books, named by its code (``kebo111.pdf``, ``keph203.pdf``); a chapter
given twice (two folders) counts once, the first by its path's sorted order (``kebo1-new`` before ``kebo1``), as in
``tools/kitab_suchi.py``. The words are what BIE's reader keeps as printed in bold
inside the text (``bie.brain.reading.bold_terms``), by block id. Made by code from BIE's own reading; it calls no AI.
"""
from __future__ import annotations

import argparse
import gzip
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from bie.brain import kitab_jaanch  # noqa: E402


def build(paths) -> dict:
    os.environ.setdefault("BIE_PICTURE_OCR", "0")        # bold is in the text layer: no OCR and no mathematics reader
    os.environ.setdefault("BIE_GANIT", "0")
    from bie.brain.pages import load_pages
    chapters = {}
    for path in sorted(str(p) for p in paths):
        code = Path(path).stem
        if not re.fullmatch(r"ke[a-z]{2}\d\d\d", code) or code in chapters:
            continue
        try:
            _, _, pages = load_pages(Path(path).read_bytes(), None, with_images=False)
        except Exception as exc:                    # a file the text layer cannot open (Biology 14's): said, skipped
            print(f"{code}: not read ({type(exc).__name__}); skipped", file=sys.stderr)
            continue
        terms = {}
        for page in pages:
            for bid, term in page.bold:
                if term not in terms.setdefault(bid, []):
                    terms[bid].append(term)
        chapters[code] = terms
    return {"schema": "bie.kitab-bold/1", "how": "tools/kitab_bold.py from BIE's reading of the books (reading.bold_terms)",
            "chapters": dict(sorted(chapters.items()))}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdfs", nargs="+")
    ap.add_argument("--out", type=Path, default=kitab_jaanch.BOLD_FILE)
    args = ap.parse_args(argv)
    data = build(args.pdfs)
    raw = json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    args.out.write_bytes(gzip.compress(raw, 9, mtime=0))
    for code, terms in data["chapters"].items():
        print(f"{code}: {sum(len(v) for v in terms.values())} bold words in {len(terms)} blocks")
    print(f"wrote {args.out} ({len(raw)} bytes, {args.out.stat().st_size} gzipped)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
