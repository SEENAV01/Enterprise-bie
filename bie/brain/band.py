"""Material held back from BIE's development for the Unseen Chapter Challenge (Navin, 16 December 2026, his card).

His words: reserve Class 12 NCERT material that BIE has never used for development, testing or improvement; later,
unfamiliar books from other publishers, subjects and levels too. The challenge (not started yet) runs the whole
production on it, PDF to final QA, and records the first try's quality, the human interventions, the automatic
repairs, the total time and the whole cost.

So nothing of it may enter BIE before then: no register, rule, fixture, chapter map or tuning is made from it. This
module holds the list and says whether a name (a file, a chapter code, a run's subject) is held back. Two Class 12
chapters had already been used by BIE before the decision (the PYQ runs' inputs on the blindtest-inputs branch, and an
OCR test on Class 12 Biology); they are named here and are not part of the unseen set.

``held_out(name)`` → the reason it is held back, or "" when it is not.
"""
from __future__ import annotations

import os
import re

DECIDED = "Navin, 16 December 2026: Class 12 NCERT kept unseen for the Unseen Chapter Challenge"
HELD = (
    {"what": "NCERT Class 12, every subject",
     # NCERT's own file codes for Class 12 books begin "le" (lebo, lech, leph, legy, lemh, leec ...), Class 11 "ke"
     "codes": re.compile(r"(?<![a-z])le[a-z]{2}\d{3}(?!\d)", re.I),
     "names": re.compile(r"(?i)ncert[-_ ]*class[-_ ]*(?:12|xii)\b|\bclass[-_ ]*(?:12|xii)[-_ ]+(?:ncert|biology|chemistry|"
                         r"physics|geography|mathematics|economics|history)")},
)
# used by BIE before the decision: not unseen, not held back (blindtest-inputs, 15 December 2026: the PYQ runs' inputs)
ALREADY_USED = ("ncert-class12-biology-ch2-sexual-reproduction-flowering-plants",
                "ncert-class12-chemistry-alcohols-phenols-ethers-part1")
CHALLENGE = "BIE_UNSEEN_CHALLENGE"     # set to 1 only by the challenge's own run, when Navin starts it


def held_out(name: str) -> str:
    """Why ``name`` is held back from development ("" when it is not)."""
    text = str(name or "")
    if any(used in text.lower() for used in ALREADY_USED):
        return ""
    for rule in HELD:
        if rule["codes"].search(text) or rule["names"].search(text):
            return f"{rule['what']} is held back for the Unseen Chapter Challenge ({DECIDED})"
    return ""


def check(name: str) -> None:
    """Refuse held-back material outside the challenge's own run."""
    why = held_out(name)
    if why and os.environ.get(CHALLENGE) != "1":
        raise PermissionError(why)
