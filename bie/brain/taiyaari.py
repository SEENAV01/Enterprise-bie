"""The readiness check before a chapter's films (Navin, 25 December 2026, 16:55: "kitabon aur courses wale kaam ke dauran
kya kiya tha yaad hai na"): which of the chapter's golden-film ideas BIE can show today, which kits are missing, and which
lines of a chhaya need a kit BIE does not have, before any film is made.

Two inputs, both data: the 1,187 ideas of the books work (``docs/vision/khaka/taiyaari.json``, 9 December 2026) and the
kit table (``bie/brain/taiyaari_kits.json``): each kit with its state today (hai, aadha, nahi) and where it lives, the
words that call for it, and each read chapter's ideas mapped to the kits they need. An idea is showable when every kit
it needs is "hai"; when a kit is built, its state changes in one place and every chapter's count moves with it.
"""
from __future__ import annotations

import collections
import json
import re
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
KITS = HERE / "taiyaari_kits.json"
IDEAS = HERE.parents[1] / "docs" / "vision" / "khaka" / "taiyaari.json"
STATES = ("hai", "aadha", "nahi")


@lru_cache(maxsize=1)
def table() -> dict:
    data = json.loads(KITS.read_text(encoding="utf-8"))
    for kit in data["kits"]:
        kit["_words"] = re.compile(r"(?i)" + kit["words"])
    return data


def kits() -> dict:
    return {k["id"]: k for k in table()["kits"]}


def problems() -> list:
    """The kit table is whole: every state known, every idea's kit a kit, every word list a pattern."""
    out, known = [], kits()
    for k in table()["kits"]:
        if k.get("state") not in STATES:
            out.append(f"kit {k['id']}: state {k.get('state')!r} is not one of {STATES}")
        if k.get("state") == "hai" and not k.get("kahan"):
            out.append(f"kit {k['id']}: 'hai' needs where it lives (kahan)")
    for chapter, ideas in (table().get("ideas") or {}).items():
        for idea, needs in ideas.items():
            for n in needs:
                if n not in known:
                    out.append(f"{chapter} idea {idea}: kit {n!r} is not in the table")
            if not needs:
                out.append(f"{chapter} idea {idea}: no kit named")
    return out


def _ideas_of(chapter: str) -> list:
    return [x for x in json.loads(IDEAS.read_text(encoding="utf-8")) if x.get("chapter") == chapter]


def chapter(chapter_id: str) -> dict:
    """The chapter's ideas against today's kits: each idea showable (every kit hai), partly (none missing, some aadha) or
    not (a kit nahi); the 9 December label beside it; the missing kits ranked by how many ideas they would unlock."""
    known, read = kits(), (table().get("ideas") or {}).get(chapter_id)
    ideas = _ideas_of(chapter_id)
    if read is None:
        return {"chapter": chapter_id, "ideas": len(ideas), "read": False,
                "note": "this chapter's ideas are not read into kits yet (taiyaari_kits.json, ideas)"}
    rows, blocking = [], collections.Counter()
    for x in ideas:
        needs = read.get(str(x["id"]), [])
        states = {n: known[n]["state"] for n in needs if n in known}
        now = "nahi" if "nahi" in states.values() else "aadha" if "aadha" in states.values() else "hai"
        rows.append({"id": str(x["id"]), "section": x.get("section", ""), "was": x.get("label", ""), "now": now,
                     "kits": needs, "missing": [n for n, s in states.items() if s != "hai"],
                     "text": x.get("text", "")})
        for n, s in states.items():
            if s != "hai":
                blocking[n] += 1
    count = collections.Counter(r["now"] for r in rows)
    was = sum(1 for r in rows if r["was"] == "Y")
    # a kit unlocks an idea when it is the idea's only kit not yet "hai"
    unlocks = collections.Counter(r["missing"][0] for r in rows if len(r["missing"]) == 1)
    return {"chapter": chapter_id, "ideas": len(rows), "read": True,
            "showable": count["hai"], "partly": count["aadha"], "not": count["nahi"], "showable_on_9_december": was,
            "missing_kits": [{"id": n, "naam": known[n]["naam"], "state": known[n]["state"], "ideas": c,
                              "alone_unlocks": unlocks[n], "kahan": known[n].get("kahan", "")}
                             for n, c in sorted(blocking.items(), key=lambda kv: (-unlocks[kv[0]], -kv[1], kv[0]))],
            "rows": rows}


def line_kits(row: dict) -> list:
    """The kits a chhaya line's own words call for (its dekhna, badlaav, raasta and duniya), in the table's order."""
    text = " ".join(str(row.get(k) or "") for k in ("dekhna", "badlaav", "raasta", "duniya", "shape"))
    return [k["id"] for k in table()["kits"] if k["_words"].search(text)]


def lines(rows: list, film: str = "") -> dict:
    """A chhaya swept before its films: each line's kits, and the lines that need a kit BIE does not have (nahi) or has
    only in part (aadha), grouped by kit."""
    known, need = kits(), collections.defaultdict(list)
    called = 0
    for r in rows:
        ks = line_kits(r)
        called += bool(ks)
        for k in ks:
            if known[k]["state"] != "hai":
                need[k].append(f"{film}:{r.get('n')}" if film else str(r.get("n") or ""))
    short = {s: {n for k, v in need.items() if known[k]["state"] == s for n in v} for s in ("nahi", "aadha")}
    return {"lines": len(rows), "lines_calling_a_kit": called,
            "lines_short": len({n for v in need.values() for n in v}),
            "lines_missing": len(short["nahi"]), "lines_half": len(short["aadha"] - short["nahi"]),
            "by_kit": [{"id": k, "naam": known[k]["naam"], "state": known[k]["state"], "lines": v}
                       for k, v in sorted(need.items(), key=lambda kv: -len(kv[1]))]}
