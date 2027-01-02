"""Two homes: what leaves one place arrives in another (2 January 2027, NIYAM TG-267; Kaam 45's aim, K-8).

The books' actions in which a thing changes before the eye are not a hundred. In most of them something of the thing, grain by grain, leaves the place where it was and comes to another: ice becomes the water under it, sugar is all over the water, water is steam, wax is gas, iron takes up oxygen, a bank lies further down the
river, a dry earth drinks. They differ in four things only: how the grains stand in the first place and in the second (``HAAL``), what carries them over, and what they have become. So there is one engine (the film's "ghar", ``studio_player.html``) and this table of what the words of a line ask of it. No thing is named here.

``pehchaano(text)``   which of them a line tells, from its verb;
``kinare(...)``       the outlines of the two places through the pictures of a change: what of it grows less, and what grows more.
"""
from __future__ import annotations

import re

HAAL = ("thos", "daana", "drav", "gas")       # in rows, only trembling · loose grains that lie · close by each other, sliding · far apart and quick

# (its name, the verbs, how the grains stand in the first place, in the second, what more the engine has to know). The order counts: the first that fits.
PARIVAAR = (
    ("zang", r"zang\w*|jung\s+lag\w*|rust(?:s|ed|ing)?|corro\w+", "gas", "thos", {"andar": 1, "what": "O2"}),
    ("jalna", r"jal(?:na|ne|ta|ti|te|kar|ke|i|aa?ya|aana|aane)\b(?!\s*(?:vayu|chakra))|burn\w*|combust\w*|dahan", "thos", "gas", {"uthe": 1, "garmi": 1, "what2": "CO2"}),
    ("pighalna", r"pighal\w*|melt\w*|gal(?:na|ne|ta|ti|te|kar|ke)\b", "thos", "drav", {"gire": 1, "garmi": 1}),
    ("crystal", r"crystal\w*\s+(?:ban|ug|ubhar|nikal)\w*|crystalli[sz]\w*|precipitat\w*|avakshep\w*|(?:namak|cheeni|thos)\s+(?:wapas\s+)?(?:jam|nikal)\w*", "drav", "thos", {}),
    ("jamna", r"jam(?:na|ne|ta|ti|te|kar|ke)\b(?!\s*ho)|jam\s+(?:ga|ja|kar)\w*|freez\w*|froze\w*|solidif\w*", "drav", "thos", {"thand": 1}),
    ("sanghanan", r"condens\w*|sanghan\w*|(?:os|boond\w*)\s+(?:ban|jam)\w*", "gas", "drav", {"thand": 1}),
    ("ubalna", r"ubal\w*|khaul\w*|boil\w*|(?:bhaap|vapou?r|steam)\s+(?:ban|bani|ho)\w*|evaporat\w*|vaporis\w*|udd?\s+ja\w*|sookh\s+ja\w*", "drav", "gas", {"uthe": 1, "garmi": 1}),
    ("ghulna", r"ghul(?:na|ne|ta|ti|te|kar|ke|a|i)\b|ghul\s+ja\w*|dissolv\w*", "thos", "drav", {"safar": 2.0}),
    ("sokhna", r"so[a]?kh(?:na|ne|ta|ti|te|kar|ke|a|i)?\b|so[a]?kh\s+le\w*|soak\w*|absorb\w*|ris(?:na|ne|ta|ti|te|kar)\b|seep\w*|infiltrat\w*|percolat\w*", "drav", "drav", {"gire": 1}),
    ("jamaav", r"deposit\w*|nikshep\w*|(?:ret|mitti|gaad|silt|tal\s*chhat)\s+(?:jam|bichh|baith)\w*|jama\s+(?:ho|kar)\w*|baith\s+ja\w*", "daana", "daana", {"gire": 1, "safar": 2.2}),
    ("katna", r"kat(?:av|aav|na|ne|ta|ti|te|kar|ke)\b|kat\s+ja\w*|(?:kinar\w*|mitti|chattaa?n\w*|pah[a]?ad\w*|tat)\s+(?:ko\s+)?kaat\w*|erod\w*|erosion|ghis\w*|weather(?:s|ed|ing)\b|baha\s+le\w*|beh\s+ja\w*|aprad\w*", "daana", "daana", {"safar": 2.4, "bahav": 1}),
)
_NAHI = re.compile(r"(?i)\b(?:nahi[n]?|not|never|bina)\b")


def pehchaano(text: str) -> dict:
    """Which of the families a line tells: {"naam", "a", "b", ...what the engine has to know}; {} when none, or when the line says that it does not happen."""
    found = []
    for naam, verbs, a, b, more in PARIVAAR:
        m = re.search(rf"(?i)\b(?:{verbs})", str(text or ""))
        if m and not _NAHI.search(text[max(0, m.start() - 8):m.end() + 14]):
            found.append((m.start(), {"naam": naam, "a": a, "b": b, **more}))
    return min(found, key=lambda f: f[0])[1] if found else {}
