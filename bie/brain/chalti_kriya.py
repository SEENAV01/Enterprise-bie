"""Twenty processes that go on before the eye, drawn by code from a moment in seconds: what melts, boils, spreads, bends, breaks, grows (Astra's works 45 and 45b, 2 January 2027; ``chalti_kriya.js``).

Why. Navin, 2 January 2027, 09:38: "Hmara focus tha ki kriya hoti huyi dikhe jisse film jeevant lage". BIE's own processes (``hote_hue``) are few, and a mechanism that no photograph shows (osmosis, a ray in glass, what a bar does when it bends) needs its own drawn world.

Where. ``kahan`` of each process in ``chalti_kriya.json`` is what it was seen to do on pictures that its maker had not seen: "chitra", in a world drawn for it; "photo", over a photograph. On a photograph only what goes on *over* it may be used (a wave on water, bubbles, cracks, light that is
taken in). Where the thing itself takes another form (it melts, grows, is pressed), what stood behind it has to be made up, and on eight new photographs that showed as a patch: there BIE goes from one drawn state to the other instead (``beech``).

How. ``js()`` is the code for a film's page: ``KRIYA[name].shuru(p)`` once, ``KRIYA[name].bana(ctx, W, H, t, p, h)`` for each frame over the picture; the same ``t`` gives the same picture. ``jaancho`` refuses what the code would draw wrongly without a word. Nothing here is used by a film yet: it is a part on
the shelf until the stage of the subjects' tools."""
from __future__ import annotations

import json
import math
from functools import lru_cache
from pathlib import Path

GHAR = Path(__file__).with_suffix("")
WAJAH = ("aag", "dhoop", "thand", "zor", "haath")       # what may be the cause
CHAHIYE = {"lehar": ("beech",), "gir_kar_uchhalna": ("tak",), "ubalna": ("srot",), "roshni_sokhna": ("srot",), "roshni_ka_mudna": ("srot",), "sookh_kar_phatna": ("srot",)}      # without these the code puts one of its own where the picture has none


@lru_cache(maxsize=1)
def kosh() -> dict:
    """{name: {"naam", "niyam": its science in a sentence, "source", "nahi": where it does not hold, "kahan"}}"""
    return json.loads(GHAR.with_suffix(".json").read_text(encoding="utf-8"))["kriya"]


def js() -> str:
    return GHAR.with_suffix(".js").read_text(encoding="utf-8")


def kaunsi(kahan: str) -> list:
    """The processes that may be shown there ("chitra" or "photo")."""
    return [k for k, v in kosh().items() if kahan in v["kahan"]]


def _bindu(q) -> bool:
    return isinstance(q, (list, tuple)) and len(q) == 2 and all(isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) for v in q)


def jaancho(naam: str, p: dict, kahan: str = "chitra") -> list:
    """Why this process cannot be shown with these inputs, in words; [] when it can. ``p``: outlines and points in percent of the picture."""
    row = kosh().get(naam)
    if not row:
        return [f"{naam!r} is no process of this shelf"]
    bad = [] if kahan in row["kahan"] else [f"{naam}: not clear on a {kahan} when it was tried; " + ("go from one drawn state to the other instead (beech)" if kahan == "photo" else "not used yet")]
    outline = p.get("jagah")
    if not isinstance(outline, (list, tuple)) or len(outline) < 3 or not all(_bindu(q) for q in outline):
        bad.append("jagah: an outline of three points or more, in percent")
    elif abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(outline, [*outline[1:], outline[0]]))) / 2 < 1:
        bad.append("jagah: the outline holds nothing")
    bad += [f"{k}: where it is, in percent" for k in CHAHIYE.get(naam, ()) if not _bindu(p.get(k))]
    bad += [f"{k}: a point in percent" for k in ("srot", "tak", "beech", "deewar") if k in p and k not in CHAHIYE.get(naam, ()) and not _bindu(p[k])]
    bad += [f"{k}: from 0 to 1" for k in ("pehle", "kitne") if k in p and not (isinstance(p[k], (int, float)) and 0 <= p[k] <= 1)]
    if "samay" in p and not (isinstance(p["samay"], (int, float)) and p["samay"] > 0):
        bad.append("samay: seconds, more than none")
    if kahan == "photo" and p.get("look") != "photo":
        bad.append("look: 'photo' over a photograph (else a drawn sun or hammer lies on it)")
    if kahan == "photo" and (p.get("wajah") or {}).get("kya") not in (None, *WAJAH):
        bad.append(f"wajah: one of {', '.join(WAJAH)}")
    if naam == "lehar" and kahan == "photo" and p.get("nazar") != "satah":
        bad.append("nazar: 'satah' over water in a photograph (else the bank bends with it)")
    return bad
