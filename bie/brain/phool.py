"""A flower's formula read into the numbers of its diagram (1 January 2027; NIYAM TG-230): "⊕ ⚥ K₍₅₎ C₍₅₎ A₅ G₍₂₎" says how many sepals, petals, stamens and carpels there are and which are joined, and the card ``phool.naksha`` draws from exactly these.

So the diagram is never another flower's than its formula: where a form gives both, the formula is what the book says and the numbers follow it. What a formula does not tell (which way the petals overlap, on what the stamens stand) is not drawn."""
from __future__ import annotations

import re

NEECHE = str.maketrans("₀₁₂₃₄₅₆₇₈₉₊₍₎", "0123456789+()")
HISSA = re.compile(r"(?:\b|(?<=[\s⊕⚥♂♀%†]))([KCAPG])\s*[_̲̄]?\s*(\(?\s*(?:\d+|∞)\s*\)?(?:\s*\+\s*\(?\s*(?:\d+|∞)\s*\)?)*(?:\s*\))?)")
BAHUT = 12            # "∞", many: so many are drawn


def _ank(text: str) -> tuple:
    """([the numbers of a part's rings], joined?): "(5)" → ([5], True); "3+3" → ([3, 3], False); "(9)+1" → ([9, 1], True)."""
    return [BAHUT if x == "∞" else int(x) for x in re.findall(r"\d+|∞", text)], "(" in text


def padho(formula) -> dict:
    """The card's numbers from a floral formula; {} when it is none, or has no flower's four parts."""
    got = {m.group(1): _ank(m.group(2)) for m in HISSA.finditer(str(formula or "").translate(NEECHE))}
    if not got.get("A") or not got.get("G") or not (got.get("P") or got.get("K") and got.get("C")):
        return {}
    out = {}
    if got.get("P"):                                  # one kind of leaf round the flower: its outer ring and its inner one, alike
        n, jude = got["P"]
        n = n if len(n) > 1 else [n[0] - n[0] // 2, n[0] // 2] if n[0] > 3 else n
        if len(n) < 2:
            return {}
        out.update(k=n[0], c=n[1], k_jude=int(jude), c_jude=int(jude), k_rang="#e9dca8", c_rang="#e9dca8")
    else:
        k, c = got["K"], got["C"]
        out.update(k=sum(k[0]), c=sum(c[0]), k_jude=int(k[1]), c_jude=int(c[1]))
    a, g = got["A"], got["G"]
    out.update(a=a[0][0], a2=sum(a[0][1:]), a_jude=int(a[1]), g=sum(g[0]), g_jude=int(g[1]))
    return out if 2 <= out["k"] <= 8 and 2 <= out["c"] <= 8 and 1 <= out["a"] <= BAHUT and out["a2"] <= 8 and 1 <= out["g"] <= 6 else {}
