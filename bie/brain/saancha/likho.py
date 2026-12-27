"""A model written in names, made into a model of ids (register 2.9 for the shared model: BIE writes a heading's saancha
itself, from the book; ``tools/vm_claude_saancha.py`` asks, this file reads and holds it).

BIE's writer never sees an id: it writes "NADH@Matrix": 1, and code gives each name its one id (``pehchaan``), so the model
of a new chapter speaks of the same NADH as every film, game and note. What it wrote is then held to the same checks as a
model written by hand (``saancha.jaanch``) and to the book: every step names the book item it comes from.

``mel`` compares two models of one heading step by step, by what each step really changes: how BIE's own model stands
against the first one, which Claude wrote.
"""
from __future__ import annotations

import re
from collections import Counter

from .. import pehchaan
from . import SCHEMA, _at, jaanch

DRAFT = "bie.saancha-likha/1"
THING = ("sutra", "charge", "electron", "machine", "bhandaar", "rang", "aaya")
MIN_STEPS, MIN_AGAR = 2, 2


def _ids(names: dict, kind: str) -> dict:
    """{name: id}. Two names of one draft that would share an id though their formula, charge or electrons differ are one
    thing in two states (the empty and the loaded carrier): the loaded one's id ends in "-bhara", as in the id book; any
    other pair is kept apart by what its name says in brackets."""
    first, state = {}, {}
    for name, row in names.items():
        row = row if isinstance(row, dict) else {}
        first[name] = pehchaan.cid(name, smiles=str(row.get("smiles") or ""), kind="anu" if row.get("sutra") else kind)
        state[name] = (row.get("sutra") or "", str(row.get("charge") or 0), str(row.get("electron") or 0))
    out, taken = {}, {}
    for name, one in first.items():
        others = [n for n in first if first[n] == one and state[n] != state[name]]
        if others and state[name][2] != "0" and all(state[n][2] == "0" for n in others):
            one += "-bhara"
        if one in taken and taken[one] != state[name]:
            one += "." + pehchaan.slug(re.sub(r"[()]", " ", name))
        taken.setdefault(one, state[name])
        out[name] = one
    return out


def bano(draft: dict, heading: str, items: dict | None = None) -> tuple:
    """(the model, what is wrong with it) of a draft written in names. ``items``: the heading's book items by id."""
    wrong = []
    if not isinstance(draft, dict) or draft.get("schema") != DRAFT:
        return {}, [f"the file is not a {DRAFT} object"]
    for field, kind in (("jagahen", dict), ("cheezein", dict), ("shuru", dict), ("kadam", list), ("kitab", list), ("agar", list),
                        ("nateeja", list)):
        if not isinstance(draft.get(field), kind):
            wrong.append(f"{field} is missing or not a {kind.__name__}")
    if wrong:
        return {}, wrong
    things, places = _ids(draft["cheezein"], "koshika"), _ids(draft["jagahen"], "koshika")

    def key(k):
        name, _, place = str(k).rpartition("@")
        if name not in things or place not in places:
            wrong.append(f"{k!r}: write it as \"<name in cheezein>@<name in jagahen>\"")
        return f"{things.get(name, name)}@{places.get(place, place)}"

    def side(d):
        return {key(k): n for k, n in (d if isinstance(d, dict) else {}).items()}

    def named(n, where):
        if n not in things:
            wrong.append(f"{where}: {n!r} is not in cheezein")
        return things.get(n, str(n))
    model = {"schema": SCHEMA, "id": f"h{heading.replace('.', '-')}", "naam": str(draft.get("naam") or ""), "heading": [heading],
             "srot": {"kitab": str(draft.get("srot") or "")}, "had": str(draft.get("had") or ""),
             "jagahen": {places[n]: dict({"naam": n}, **({"beech": [places.get(b, b) for b in v["beech"]]}
                                                        if isinstance(v, dict) and v.get("beech") else {}),
                                      **({"neutral": True} if isinstance(v, dict) and v.get("neutral") else {}))
                         for n, v in draft["jagahen"].items()},
             "cheezein": {things[n]: dict({"naam": n}, **{k: v[k] for k in THING if isinstance(v, dict) and v.get(k) not in (None, "", False)})
                          for n, v in draft["cheezein"].items()},
             "shuru": side(draft["shuru"]), "nateeja": [key(k) for k in draft["nateeja"]], "kadam": [], "kitab": [], "agar": []}
    for i, s in enumerate(draft["kadam"], 1):
        s = s if isinstance(s, dict) else {}
        step = {"id": pehchaan.slug(s.get("naam") or f"kadam {i}"), "naam": str(s.get("naam") or ""), "kitab": str(s.get("kitab") or ""),
                "leta": side(s.get("leta")), "deta": side(s.get("deta")), "kehna": str(s.get("kehna") or "")}
        where = f"kadam {i} ({step['naam'] or 'no naam'})"
        if s.get("kaun"):
            step["kaun"] = named(s["kaun"], where)
        if isinstance(s.get("electron"), dict) and s["electron"]:
            e = s["electron"]
            step["electron"] = {"se": named(e.get("se"), where), "ko": named(e.get("ko"), where), "n": e.get("n")}
        if not step["naam"] or not step["kehna"]:
            wrong.append(f"{where}: naam and kehna are both due")
        if not step["leta"] or not step["deta"]:
            wrong.append(f"{where}: leta and deta both name something")
        if items is not None and step["kitab"] not in items:
            wrong.append(f"{where}: kitab {step['kitab']!r} is not a book item of this heading")
        model["kadam"].append(step)
    for i, f in enumerate(draft["kitab"], 1):
        f = f if isinstance(f, dict) else {}
        fact = {k: f[k] for k in ("kya", "kitna", "kahan", "har", "farak") if f.get(k) not in (None, "")}
        fact["cheez"] = key(f.get("cheez"))
        if f.get("kadam"):
            fact["kadam"] = pehchaan.slug(f["kadam"])
        if f.get("shuru"):
            fact["shuru"] = side(f["shuru"])
        if not isinstance(f.get("kitna"), (int, float)):
            wrong.append(f"kitab {i} ({fact.get('kya')}): kitna is a number")
        if items is not None and fact.get("kahan") not in items:
            wrong.append(f"kitab {i} ({fact.get('kya')}): kahan {fact.get('kahan')!r} is not a book item of this heading")
        model["kitab"].append(fact)
    for i, q in enumerate(draft["agar"], 1):
        q = q if isinstance(q, dict) else {}
        where = f"agar {i}"
        if not q.get("kyun"):
            wrong.append(f"{where}: kyun is due")
        model["agar"].append({"sawaal": str(q.get("sawaal") or ""), "kyun": str(q.get("kyun") or ""),
                              **({"band": [named(x, where) for x in q["band"]]} if q.get("band") else {}),
                              **({"bina": [named(x, where) for x in q["bina"]]} if q.get("bina") else {})})
    if len(model["kadam"]) < MIN_STEPS:
        wrong.append(f"a process has at least {MIN_STEPS} steps")
    if len(model["agar"]) < MIN_AGAR:
        wrong.append(f"at least {MIN_AGAR} what-ifs are due")
    return model, wrong + ([] if wrong else jaanch(model))


def _change(step: dict, leave=()) -> tuple:
    net = Counter()
    for side, sign in ((step.get("leta") or {}, -1), (step.get("deta") or {}, 1)):
        for k, n in side.items():
            net[_at(k)[0]] += sign * n
    return tuple(sorted((k, n) for k, n in net.items() if n and k not in leave))


# what two true models of one step may write differently: the proton that comes with an acid's salt, and water
LOOSE = ("kan.h-plus", "anu.water")


def mel(first: dict, second: dict) -> dict:
    """How far the second model holds the first one's steps: {"kadam": [same, of], "kam": the first's steps it does not have,
    "naye": its own, "ginti": the book's numbers both have}. A step is the same when it changes the same things by the same
    counts, whatever its name and its places; the proton and the water of a salt written as its acid do not count."""
    there = Counter(_change(s, LOOSE) for s in second.get("kadam") or [])
    same, less = 0, []
    for s in first.get("kadam") or []:
        c = _change(s, LOOSE)
        if there[c] > 0:
            there[c] -= 1
            same += 1
        else:
            less.append(s.get("naam") or s["id"])
    left = [s.get("naam") or s["id"] for s in second.get("kadam") or [] if there[_change(s, LOOSE)] > 0]
    a, b = (Counter((_at(f["cheez"])[0], f.get("kitna")) for f in m.get("kitab") or []) for m in (first, second))
    return {"kadam": [same, len(first.get("kadam") or [])], "kam": less, "naye": left, "ginti": [sum((a & b).values()), sum(a.values())]}
