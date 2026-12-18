"""Daave: the checkable scientific claims a teacher line makes, written by BIE's writer with the chhaya, each in BIE's
slots and tied to the book item it rests on (approach B of the three-approach experiment, Navin, 18 December 2026:
"structured, source-grounded claims created during content production").

A daava is a small record in the chhaya line's "daave" list:

    {"relation": "move", "thing": "H⁺", "frm": "lumen", "to": "stroma", "agent": "ATP synthase", "book": "p0011-b0012"}
    {"relation": "other", "says": "PQ membrane ke andar chalta hai", "book": "p0011-b0009"}

Code then decides three things for each, and none of them takes the writer's word for it:
- truth: the claim judged against BIE's knowledge (``gyaan.judge``): supported, contradicted or unverified;
- faithfulness: whether the line itself says it, where the claim reader reads the line in that relation (True), reads it
  otherwise (False: the record and the line disagree), or cannot read it (None);
- grounding: whether the book item named is one the heading teaches.
A record made by the writer is not an independent check of the lesson (Astra, 18 December 2026); it gives code more to
read, and an independent reviewer (approach C) still reads the final lines.
"""
from __future__ import annotations

import math
import re

from bie.brain import gyaan

RELATIONS = ("move", "compare", "partition", "charge", "log", "order", "site", "count", "other")
SLOTS = {"move": ("thing", "frm", "to", "agent", "along"), "compare": ("quantity", "place", "other", "direction"),
         "partition": ("direction",), "charge": ("thing", "value"), "log": ("units", "factor"),
         "order": ("frm", "to"), "site": ("process", "place"), "count": ("value", "counted", "per", "unit"),
         "other": ("says",)}
CORE = {"move": ("thing", "frm", "to"), "compare": ("quantity", "place", "other", "direction"),
        "partition": ("direction",), "charge": ("thing", "value"), "log": ("units", "factor"), "order": ("frm", "to"),
        "site": ("process", "place"), "count": ("value", "counted", "per")}
UP_WORDS = r"(?i)^\s*(?:\+1|1|up|more|higher|zyada|jyada|adhik|ooncha|oonchi|badha|badhta|positive|dhanaatmak|\+)\s*$"
DOWN_WORDS = r"(?i)^\s*(?:-1|−1|down|less|fewer|lower|kam|neecha|neechi|ghata|ghatta|negative|rinaatmak|-|−)\s*$"
SAME_WORDS = r"(?i)^\s*(?:0|same|unchanged|wahi|utna\s+hi|nahi\s+badalta)\s*$"
COUNTS = {("electron", "nadph"): ("electrons per NADPH", gyaan.FACTS["nadph_needs"]["electron"]),
          ("membrane", "mitochondria"): ("mitochondrial membranes", gyaan.FACTS["membranes"]["mitochondria"])}
PUMPS = {"pq", "b6f", "ets", "pump"}
ALONG = r"(?i)^\s*(?:\+1|1|down|along|with|saath|sath|anusaar|neeche)\b"           # down the gradient
AGAINST = r"(?i)^\s*(?:-1|−1|up|against|ulat|viruddh|khilaaf|upar)\b"               # up it
# a place inside an organelle: where a process happens at the organelle's scale (abc1 run 1: "H⁺ jama hote hain" in the
# intermembrane space is a respiration site inside the mitochondrion, not another organelle)
INSIDE = {"mitochondria": r"mitochondri\w*|matrix|intermembrane\s+space|inner\s+(?:mitochondrial\s+)?membrane|cristae?",
          "chloroplast": r"chloroplast\w*|thylakoid\w*|lumen|stroma\w*|grana|granum"}


def _id(word):
    """A name as BIE's id: an entity or a compartment; None when it names nothing known."""
    w = str(word or "").strip()
    if not w:
        return None
    place = gyaan.COMPARTMENT.get(re.sub(r"\s+", " ", w.lower()))
    if place:
        return place
    if re.fullmatch(r"(?i)stromal?", w):
        return "stroma"
    found = gyaan._mentions(w)
    if len(found) == 1:
        eid = found[0][1]
        return "h_plus" if eid == "proton" else eid
    return None


def _sign(word):
    w = str(word if word is not None else "")
    if isinstance(word, (int, float)) and not isinstance(word, bool):
        return (word > 0) - (word < 0)
    if re.match(UP_WORDS, w):
        return +1
    if re.match(DOWN_WORDS, w):
        return -1
    if re.match(SAME_WORDS, w):
        return 0
    return None


def _along(word):
    """+1 down the gradient, -1 up it; None when not said."""
    if isinstance(word, (int, float)) and not isinstance(word, bool):
        return (word > 0) - (word < 0) or None
    w = str(word or "")
    return +1 if re.match(ALONG, w) else -1 if re.match(AGAINST, w) else None


def _number(value):
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return float(value)
    return gyaan._num(str(value or "")) if value not in (None, "") else None


def _lemma(word):
    w = str(word or "").strip().lower()
    eid = _id(w)
    if eid:
        return "nadph" if eid == "nadp" else eid
    return w[:-1] if len(w) > 3 and w.endswith("s") else (w or None)


def claim(daava: dict) -> dict:
    """The daava in the claim reader's slots (a gyaan Claim's keys), names turned into ids."""
    rel = daava.get("relation")
    c = {"relation": rel, "negated": bool(daava.get("negated"))}
    if rel == "move":
        agent = _id(daava.get("agent"))
        c.update(thing=_id(daava.get("thing")), frm=_id(daava.get("frm")), to=_id(daava.get("to")),
                 agent="pump" if agent in PUMPS else agent, along=_along(daava.get("along")))
    elif rel == "compare":
        q = str(daava.get("quantity") or "")
        c.update(quantity="ph" if re.fullmatch(r"(?i)\s*ph\s*", q) else "h_plus" if _id(q) == "h_plus" else None,
                 place=_id(daava.get("place")), other=_id(daava.get("other")), direction=_sign(daava.get("direction")))
    elif rel == "partition":
        c.update(quantity="ph", direction=_sign(daava.get("direction")))
    elif rel == "charge":
        c.update(thing=_id(daava.get("thing")), value=_sign(daava.get("value")))
    elif rel == "log":
        c.update(units=_number(daava.get("units")), factor=_number(daava.get("factor")), sign=None, h_change=None)
    elif rel == "order":
        c.update(frm=_id(daava.get("frm")), to=_id(daava.get("to")))
    elif rel == "site":
        process = next((name for name, (proc, _, _) in gyaan.PROCESS_SITE.items()
                        if re.search(r"(?i)\b(?:" + proc + r")\b", str(daava.get("process") or ""))), None)
        place = str(daava.get("place") or "").strip().lower()
        c.update(process=process, place=place or None)
        if process:
            site = gyaan.PROCESS_SITE[process][1]
            if place and site in INSIDE and re.search(r"(?i)\b(?:" + INSIDE[site] + r")\b", place):
                c["place"] = site                       # a part of the right organelle names that organelle
            c.update(site=site, right=gyaan.PROCESS_SITE[process][2])
    elif rel == "count":
        counted, per = _lemma(daava.get("counted")), _lemma(daava.get("per"))
        what, right = COUNTS.get((counted, per), (None, None))
        c.update(value=_number(daava.get("value")), counted=counted, per=per, unit=daava.get("unit") or None,
                 what=what, right=right)
    return c


def problems(daave, book_ids=None) -> list:
    """How a line's daave break the form (empty when whole)."""
    if daave is None:
        return []
    if not isinstance(daave, list):
        return ["daave must be a list"]
    out = []
    for n, d in enumerate(daave, 1):
        if not isinstance(d, dict):
            out.append(f"daava {n}: not an object")
            continue
        rel = d.get("relation")
        if rel not in RELATIONS:
            out.append(f"daava {n}: relation must be one of {', '.join(RELATIONS)}")
            continue
        missing = [s for s in CORE.get(rel, ("says",)) if d.get(s) in (None, "")]
        if missing:
            out.append(f"daava {n} ({rel}): {', '.join(missing)} empty")
        if book_ids is not None and d.get("book") and str(d["book"]) not in book_ids:
            out.append(f"daava {n}: book {d['book']!r} is not an item this heading teaches")
    return out


def _same(a, b) -> bool:
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        return math.isclose(float(a), float(b), rel_tol=1e-9)
    return a == b


def _canonical(c: dict) -> dict:
    if c.get("relation") == "compare" and c.get("place") and c.get("other") and c.get("direction") is not None \
            and c["place"] > c["other"]:
        c = dict(c, place=c["other"], other=c["place"], direction=-c["direction"])
    return c


def faithful(line: str, c: dict):
    """True when the reader reads the line in this relation and agrees on every slot both state; False when every
    reading of that relation disagrees; None when the reader makes no record of that relation."""
    rel = c.get("relation")
    keys = [k for k in SLOTS.get(rel, ()) if k not in ("unit", "says", "counted", "per")] + ["negated"]
    if rel == "count":
        keys = ["value", "what", "negated"]
    records = [_canonical(dict(r)) for r in gyaan.read(line) if r.get("relation") == rel
               and not (rel in ("move", "order") and r.get("frm") and r.get("frm") == r.get("to"))]   # a misreading
    if not records:
        return None
    mine = _canonical(c)
    for r in records:
        if all(r.get(k) is None or mine.get(k) is None or _same(r.get(k), mine.get(k)) for k in keys if k != "negated") \
                and bool(r.get("negated")) == bool(mine.get("negated")):
            return True
    return False


def outcomes(line: str, daave, book_ids=None) -> list:
    """[{daava, claim, truth, why, faithful, grounded}] for every daava of the line."""
    out = []
    for d in daave or []:
        if not isinstance(d, dict) or d.get("relation") not in RELATIONS:
            continue
        c = claim(d)
        truth, why = (gyaan.UNVERIFIED, "no knowledge for this relation") if d["relation"] == "other" else \
            (gyaan.UNVERIFIED, "a slot is not a known name") if any(c.get(s) is None for s in CORE[d["relation"]]) \
            else (gyaan.UNVERIFIED, "no fact for this count") if d["relation"] == "count" and c.get("right") is None \
            else gyaan.judge(gyaan.Claim(c))
        out.append({"daava": d, "claim": c, "truth": truth, "why": why,
                    "faithful": None if d["relation"] == "other" else faithful(line, c),
                    "grounded": None if book_ids is None else str(d.get("book") or "") in book_ids})
    return out


def verdict(line: str, daave, book_ids=None) -> str:
    """flag, approve, unresolved or silent for one line: flag when a daava is contradicted, the line says otherwise or
    the writer wrote a doubt (shak); approve only when a daava is supported and the line is read to say it, and none is flagged."""
    got = outcomes(line, daave, book_ids)
    if not got:
        return "silent"
    if any(o["truth"] == gyaan.CONTRADICTED or o["faithful"] is False or str(o["daava"].get("shak") or "").strip()
           for o in got):
        return "flag"                                     # contradicted, not what the line says, or the writer's doubt
    if any(o["truth"] == gyaan.SUPPORTED and o["faithful"] is True for o in got):
        return "approve"
    return "unresolved"
