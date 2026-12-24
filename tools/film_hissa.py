"""A part of a film page, played on its own: a teaching sequence of some of its lines (Navin, 24 December 2026, 08:05:
"12.6 Film C mein Alanine se Pyruvate aur doosre amino acids ke respiratory pathway mein entry wale teaching sequence
ko lo ... Mujhe purana aur naya sequence saath mein dikhao").

The page stays whole (its pictures, voices and every line's form); only ``F.hissa``, the film's line numbers from 1, is
set, and the player plays those lines in order (``studio_player.html``, ``next``). The same lines of two pages of one
film (an old form and a new one) are then the same sequence, side by side.

    python3 tools/film_hissa.py FILM.html OUT.html --lines 11,12,18-27
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def numbers(spec: str) -> list:
    """"11,12,18-27" as [11, 12, 18, ..., 27]."""
    out = []
    for part in str(spec or "").split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a, b = (int(x) for x in part.split("-", 1))
            out += list(range(a, b + 1))
        else:
            out.append(int(part))
    return sorted(dict.fromkeys(n for n in out if n > 0))


def hissa(page: str, lines: list) -> str:
    """The page with ``F.hissa`` set to ``lines`` (those beyond the film's last line are left out)."""
    start = page.index("const F=") + len("const F=")
    end = page.index(";const NS=", start)
    data = json.loads(page[start:end])
    total = sum(len(s.get("sentences") or []) for s in data.get("shots") or [])
    data["hissa"] = [n for n in lines if n <= total]
    if not data["hissa"]:
        raise ValueError(f"none of the lines {lines} is in this film of {total} lines")
    text = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return page[:start] + text + page[end:]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("page", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--lines", required=True, help="the film's line numbers, from 1: 11,12,18-27")
    args = ap.parse_args(argv)
    args.out.write_text(hissa(args.page.read_text(encoding="utf-8"), numbers(args.lines)), encoding="utf-8")
    print(f"{args.out}: lines {numbers(args.lines)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
