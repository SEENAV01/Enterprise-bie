"""Make the books' contents that ``bie.brain.mel.book_refs`` checks a chapter's "Unit 12" and "Chapter 8" against.

    python -B tools/kitab_suchi.py DUMP_DIR [--out bie/brain/kitab_suchi.json.gz]

DUMP_DIR holds BIE's reading of the books, one file per chapter (``kebo111.txt``, ``keph203.txt``: the reader's rows as
``=== page N`` lines and ``[kind] text`` lines, the shape ``bie.brain.mel.main`` reads), in any folders below it. A
chapter's code says its book (NCERT Class 11: ``kebo1`` Biology, ``kech1``/``kech2`` Chemistry in two parts numbered on,
``keph1``/``keph2`` Physics the same, ``kegy1`` India: Physical Environment, ``kegy2`` Fundamentals of Physical
Geography). Each book's chapters get their number, name, heading words and every word they use (``mel.book_index``).
Made by code from BIE's own reading; it calls no AI.
"""
from __future__ import annotations

import argparse
import gzip
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from bie.brain import mel  # noqa: E402

BOOKS = {
    "biology-11": ("Biology, Class 11 (NCERT)", ("kebo1",)),
    "chemistry-11": ("Chemistry, Class 11 (NCERT), Parts I and II", ("kech1", "kech2")),
    "physics-11": ("Physics, Class 11 (NCERT), Parts I and II", ("keph1", "keph2")),
    "geography-11-india": ("India: Physical Environment, Class 11 (NCERT)", ("kegy1",)),
    "geography-11-fundamentals": ("Fundamentals of Physical Geography, Class 11 (NCERT)", ("kegy2",)),
}


def rows_of_dump(path: Path) -> list:
    rows, page = [], 0
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"=== page (\d+)", line)
        if m:
            page = int(m.group(1))
            continue
        m = re.match(r"\[([a-z]+)\] (.*)", line)
        if m:
            rows.append((page, m.group(1), m.group(2)))
    return rows


def build(dump: Path) -> dict:
    files = {}
    for f in sorted(dump.rglob("*.txt")):
        if re.fullmatch(r"ke[a-z]{2}\d\d\d", f.stem):
            files.setdefault(f.stem, f)              # a chapter read twice (two folders) counts once
    out = {"schema": "bie.kitab-suchi/1", "how": "tools/kitab_suchi.py from BIE's reading of the books", "books": {}}
    for key, (title, prefixes) in BOOKS.items():
        codes = sorted(c for c in files if c.startswith(prefixes))
        # books whose files are one chapter each, numbered as the files are (Biology, Geography): the file's number is
        # the chapter's where its captions do not say it
        hints = {c: int(c[-2:]) for c in codes if prefixes[0] in ("kebo1", "kegy1", "kegy2")}
        index = mel.book_index({c: rows_of_dump(files[c]) for c in codes}, hints)
        out["books"][key] = {"title": title, "codes": codes, **index}
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dump", type=Path)
    ap.add_argument("--out", type=Path, default=mel.SUCHI)
    args = ap.parse_args(argv)
    data = build(args.dump)
    raw = json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    args.out.write_bytes(gzip.compress(raw, 9, mtime=0))
    for key, b in data["books"].items():
        print(f"{key}: {len(b['chapters'])} chapters " + ", ".join(f"{n} {c['title'][:28]!r}" for n, c in
                                                                    sorted(b["chapters"].items(), key=lambda x: int(x[0]))))
    print(f"wrote {args.out} ({len(raw)} bytes, {args.out.stat().st_size} gzipped)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
