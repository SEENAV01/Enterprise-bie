"""From one heading to the one before it, by asking why (31 December 2026).

Why. "No sugar was made; why?" Because no NADPH came, because no electron came, because the light was off. Four steps, three headings, and no book says them in one breath; yet that chain is what a chapter is about. Astra's Kaam 33 showed that
such a chain can be walked step by step with a witness for each; but there somebody had written the whole chapter once more, by hand. BIE has it already: the slip of each heading's living world (``bie.dhaara-parchi/1``) says who takes what
and who gives it. Laid side by side they are one chain, for what one heading makes another uses up.

So: ``jodo`` lays the slips together; ``ruke`` finds, when one thing is shut (the light, a part), who stops, in which order and for want of what; ``seedhi`` walks back from a thing that was not made to what was shut; ``aage`` says how far the
want runs on, into the headings after. Each step is a fact of a slip. What no slip of the book gives is said to lie outside it, and not guessed.

Two things decide who gives what. In its own heading a place is filled by the part that fills it there. Across headings a thing comes from the
part that brings it to the very same place, or else from the one that *makes* it (ATP synthase makes ATP; that it also lets H⁺ through makes no H⁺). And the
reason of a stop is what was missing first: long after the light is off there is no ADP either, but that is not why no ATP was made.

No subject is known here, no AI is asked."""
from __future__ import annotations

from .saancha.ghatna import _todo

SCHEMA = "bie.kyun-paar/1"
ROSHNI = "roshni"


def _jagah(slip: dict, name: str) -> str:
    """A place by the name that headings share ("Stroma", whatever its slip's own mark for it)."""
    return str((slip["jagah"].get(name) or {}).get("naam") or name).strip().lower()


def jodo(parchiyan: list) -> dict:
    """The slips of a book's headings as one: {"hisse": [{"h": heading, "id", "naam", "leta": [key], "deta": [key], "roshni": bool, "banata": [things that it makes]}], "parchi": {heading: slip}}. ``parchiyan``: [(heading, slip)] in the order of
    the book."""
    from .saancha import ghatna
    out: dict = {"hisse": [], "parchi": {}, "model": {}, "kram": [h for h, _ in parchiyan]}
    for heading, slip in parchiyan:
        model = ghatna.se_parchi(slip)
        out["parchi"][heading], out["model"][heading] = slip, model
        own = {h["naam"]: h for h in slip["hisse"]}
        for h in model["hisse"]:
            if not h["leta"] and not h["deta"]:
                continue
            takes = {_todo(k)[0] for k in h["leta"]}
            light = [k for k in h["leta"] if (slip["cheez"].get(_todo(k)[0]) or {}).get("roshni") or _todo(k)[0].lower() == "photon"]
            out["hisse"].append({"h": heading, "id": h["id"], "naam": h["naam"], "leta": [k for k in h["leta"] if k not in light], "deta": list(h["deta"]), "roshni": bool(light) or ROSHNI in (own.get(h["naam"], {}).get("bina") or []),
                                 "banata": sorted({_todo(k)[0] for k in h["deta"]} - takes)})
    return out


def dete(kitaab: dict, i: int, key: str) -> list:
    """Who gives this to the part: those of its own heading that fill that very place, or else those of other headings that make the thing; [] when it lies there from outside the book's worlds."""
    me, rows = kitaab["hisse"][i], kitaab["hisse"]
    thing, place = _todo(key)
    own = [j for j, x in enumerate(rows) if x["h"] == me["h"] and j != i and key in x["deta"]]
    if own:
        return own
    mine, out = _jagah(kitaab["parchi"][me["h"]], place), []
    laate = [j for j, x in enumerate(rows) if x["h"] != me["h"] and any(_todo(k)[0] == thing and _jagah(kitaab["parchi"][x["h"]], _todo(k)[1]) == mine for k in x["deta"])]
    if laate:                                                        # another heading's part brings it to this very place (the pump fills the tank from which the field drinks)
        return laate
    for j, x in enumerate(rows):
        if x["h"] == me["h"] or thing not in x["banata"]:
            continue
        there = kitaab["parchi"][x["h"]]
        lies = {_jagah(there, n) for n, r in there["jagah"].items() if thing in (r.get("hai") or {})}
        if mine in lies and mine not in {_jagah(there, _todo(k)[1]) for k in x["deta"] if _todo(k)[0] == thing}:      # its own heading keeps this thing in both places apart (H⁺ in the lumen is not H⁺ in the stroma)
            continue
        out.append(j)
    return out


def ruke(kitaab: dict, band: str) -> dict:
    """Who stops when ``band`` is shut (``roshni``, a thing that comes from outside, or a part by its name), {part's number: {"baari": in which round, "kami": [what it lacks then], "sab": [what it lacks in the end]}}. All are at work at first, and
    what lies about is used up: a part stops when something it takes is given by none that still works."""
    rows, out, baari = kitaab["hisse"], {}, 0
    shut = {j for j, x in enumerate(rows) if x["naam"] == band}
    while True:
        now, baari = {}, baari + 1
        for i, me in enumerate(rows):
            if i in out:
                continue
            kami = []
            if i in shut:
                kami.append(band)
            if me["roshni"] and band == ROSHNI:
                kami.append(ROSHNI)
            for key in me["leta"]:
                who = dete(kitaab, i, key)
                if who and all(j in out for j in who) or not who and _todo(key)[0] == band:
                    kami.append(key)
            if kami:
                now[i] = kami
        if not now:
            break
        for i, kami in now.items():
            out[i] = {"baari": baari, "kami": kami, "sab": list(kami)}
    for i, r in out.items():
        for key in rows[i]["leta"]:
            who = dete(kitaab, i, key)
            if key not in r["sab"] and (who and all(j in out for j in who)):
                r["sab"].append(key)
    return out


def seedhi(kitaab: dict, cheez: str, band: str, heading: str = "") -> list | None:
    """From "this was not made" back to what was shut, step by step: [{"h", "naam", "kami": what it lacked, "aur": [what else it lacks in the end]}]; None when the want does not reach it. ``cheez``: a thing, of the heading given or of the last that
    makes it."""
    rows, stop = kitaab["hisse"], ruke(kitaab, band)
    start = [i for i, x in enumerate(rows) if any(_todo(k)[0] == cheez for k in x["deta"]) and (not heading or x["h"] == heading) and (cheez in x["banata"] or heading)]
    if not start or start[-1] not in stop:
        return None
    i, out, seen = start[-1], [], set()
    while i is not None and i not in seen:
        seen.add(i)
        me, r = rows[i], stop[i]
        nearer = lambda key: 0 if "@" not in key else min((stop[j]["baari"] for j in dete(kitaab, i, key) if j in stop), default=0)
        kami = min(r["kami"], key=lambda k: ("@" in k, nearer(k)))       # what was shut itself, or else what went missing first
        out.append({"h": me["h"], "naam": me["naam"], "kami": kami, "aur": [k for k in r["sab"] if k != kami]})
        who = [j for j in dete(kitaab, i, kami) if j in stop] if kami not in (ROSHNI, band) else []
        i = min(who, key=lambda j: stop[j]["baari"]) if who else None
    return out


def aage(kitaab: dict, band: str, heading: str = "") -> list:
    """How far the want runs: [{"h", "naam", "kami", "nahi": [what is not made any more]}] in the order in which they stop; ``heading``: only those of the headings after this one."""
    rows, stop, kram = kitaab["hisse"], ruke(kitaab, band), kitaab["kram"]
    late = kram[kram.index(heading) + 1:] if heading in kram else kram
    return [{"h": rows[i]["h"], "naam": rows[i]["naam"], "kami": stop[i]["kami"][0], "nahi": rows[i]["banata"]} for i in sorted(stop, key=lambda i: (stop[i]["baari"], i)) if rows[i]["h"] in late]


def bolo(kitaab: dict, step: dict, band: str) -> str:
    """One step as a sentence: "Reduction ke enzyme ko NADPH nahi mila."."""
    from . import ghatna_khel as gk
    slip = kitaab["parchi"][step["h"]]
    b = gk.Bol(slip, kitaab["model"][step["h"]])
    who = gk.tirchha(step["naam"], next(h for h in slip["hisse"] if h["naam"] == step["naam"]))
    if step["kami"] == ROSHNI:
        return f"{gk.bada(who)} par roshni nahi padi."
    if step["kami"] == band == step["naam"]:
        return f"{gk.bada(step['naam'])} band hai."
    return f"{gk.bada(who)} ko {b.cheez(step['kami'])} nahi mil{'i' if b.ling(step['kami'])['a'] == 'i' else 'a'}."
