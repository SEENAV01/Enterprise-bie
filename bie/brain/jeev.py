"""Living things' scientific names: the names the books print, checked against the GBIF Backbone Taxonomy (books half A,
part 5; register R6's taxonomy, SAB.md 2d ii and iii).

The books print their organisms' genus and species names in italics. Some are old names (the book's *Rana tigrina* is
*Hoplobatrachus tigerinus* today, *Amphioxus* is *Branchiostoma*, *Paramoecium* is spelt *Paramecium*), and on the screen
and in the script every one must keep its form: a capital genus, a small species, set in italics. ``jeev_naam.json`` holds
each name BIE's survey found in italics in the books' biology files with GBIF's answer for it (rank, status, the accepted
name, kingdom to family). GBIF Backbone Taxonomy: GBIF Secretariat, https://doi.org/10.15468/39omei, CC BY 4.0 (the
credit goes with any name shown from it). It calls no AI and no network.

- ``check(text)``: a name that GBIF lists as a synonym (``synonym``: the current name is said beside the book's, which
  the exam keeps, NIYAM S-14), and a binomial written in the wrong case (``binomial_case``: "Rana Tigrina", "rana
  tigrina"). Findings are shaped like the number engine's (``bie.brain.ank``).
- ``names_in(text)``: where the text names a living thing scientifically ``[(start, end, name)]``, for the screen to set
  in italics.
- ``taxon(name)``: the register's row for a name (rank, status, kingdom ... family, the books that print it).
"""
from __future__ import annotations

import json
import re
import sys
from functools import lru_cache
from pathlib import Path

DATA = Path(__file__).with_name("jeev_naam.json")


@lru_cache(maxsize=1)
def register() -> dict:
    return json.loads(DATA.read_text(encoding="utf-8"))


def taxon(name: str) -> dict | None:
    return register()["names"].get(name)


def _rx(name: str, flags=0):
    return re.compile(r"(?<![\w-])" + re.escape(name).replace(r"\ ", r"\s+") + r"(?![\w-])", flags)


@lru_cache(maxsize=1)
def _patterns() -> list:
    # longer names first, so "Rana tigrina" is one name and not the genus "Rana" with a word after it
    return [(name, _rx(name), _rx(name, re.IGNORECASE)) for name in sorted(register()["names"], key=len, reverse=True)]


def names_in(text: str) -> list:
    """[(start, end, name)]: the register's names in the text, as printed (case kept), longest first where they overlap;
    a genus the books also use as a common noun (``also_common``) is left out where it opens a sentence."""
    taken, out = [], []
    for name, exact, _ in _patterns():
        common = (taxon(name) or {}).get("also_common")
        for m in exact.finditer(text):
            if any(a < m.end() and m.start() < b for a, b in taken):
                continue
            if common and re.search(r"(?:^|[.!?:]\s*)$", text[:m.start()]):
                continue                  # "Hippocampus" opening a sentence may be the brain's, not the sea horse's
            taken.append(m.span())
            out.append((m.start(), m.end(), name))
    return sorted(out)


def check(text: str) -> list[dict]:
    """Synonyms and binomials in the wrong case, in text order."""
    out = []
    credit = "GBIF Backbone Taxonomy, CC BY 4.0"
    for start, end, name in names_in(text):
        row = taxon(name) or {}
        if row.get("accepted"):
            out.append({"kind": "synonym", "says": text[start:end], "start": start,
                        "why": f"R6 name: '{name}' is now {row['accepted']} ({credit}); say the current name beside the "
                               f"book's, which the exam keeps (S-14), and set both in italics"})
    for name, exact, loose in _patterns():
        if " " not in name:
            continue                      # a genus alone at a sentence's start is not a wrong case
        for m in loose.finditer(text):
            said = re.sub(r"\s+", " ", m.group(0))
            if said != name:
                out.append({"kind": "binomial_case", "says": m.group(0), "start": m.start(),
                            "why": f"R6 name: write '{name}': the genus with a capital, the species small, in italics"})
    return sorted(out, key=lambda f: f["start"])


def main(argv=None) -> int:
    args = sys.argv[1:] if argv is None else argv
    text = open(args[0], encoding="utf-8").read() if args else sys.stdin.read()
    for f in check(text):
        print(f"- [{f['kind']}] '{f['says']}': {f['why']}")
    print(f"{len(names_in(text))} scientific names to set in italics")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
