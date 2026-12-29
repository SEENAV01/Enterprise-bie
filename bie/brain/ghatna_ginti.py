"""How many does it take? (29 December 2026): the ask of counting in a world of separate things (``saancha.ghatna``).

Why. BIE's writer turned "how many photons does one NADPH need?" (11.6, job bi2-c) into a dot on a number line that could be set to 37.6. It passed every
check, and nothing in it was a photon. A count is answered by the things themselves: the child first says how many, then sends them one by one, each to
where he chooses, and the world does with each what it does. One that falls where nothing can use it is seen to do nothing.

The slip (``dhaara_parchi``) says: ``"ginti": {"do": ["photon@roshni2", "photon@roshni1"], "bane": "NADPH@stroma", "kitne": 1, "jawab": 4, "srot": "..."}``: the
stores his hand fills (each is one that some part takes from), what is to be made, how many of it, and how many it takes, as the source says. Code runs the
world for every order in which he can send them till nothing new comes of it, finds the fewest, and refuses the slip when the source says another number.

The step (``kism`` "ginti"): ``taar``: the moments the world can be in, each with its run, from when to when it is shown, how many are made, and where each touch
leads (another moment, or a sentence that says why nothing came of it).
"""
from __future__ import annotations

from collections import deque
from copy import deepcopy

from .saancha import ghatna

SABSE = 60                                      # moments of the world, at the most: more is no ask for a child
RUKO = 0.6                                      # s between one thing's end and the next touch
CHUP = ghatna.DER[1] + 1.0                      # s of nothing: the slowest part has had its turn


class GintiError(ValueError):
    """This count cannot be asked, and why (told to the writer as it is)."""


def _key(k: str) -> str:
    return "@".join(ghatna._todo(k))


def dekho(p: dict) -> list:
    """What is wrong with the slip's ``ginti`` as it is written."""
    g = p.get("ginti")
    if g is None:
        return []
    if not isinstance(g, dict) or not isinstance(g.get("do"), list) or not g["do"] or not isinstance(g.get("bane"), str):
        return ["ginti: {\"do\": [\"thing@place\", ...], \"bane\": \"thing@place\", \"kitne\": 1, \"jawab\": how many it takes, \"srot\": where that stands}"]
    out = []
    try:
        do, bane = [_key(k) for k in g["do"]], _key(g["bane"])
    except ghatna.Galat as exc:
        return [f"ginti: {exc}"]
    taken = {_key(k) for h in p["hisse"] for k in h.get("leta") or {}}
    given = {_key(k) for h in p["hisse"] for k in h.get("deta") or {}}
    out += [f"ginti: do: nobody takes {k}" for k in do if k not in taken] + [f"ginti: do: {k} is made by a part; his hand can only send what comes from outside" for k in do if k in given]
    if bane not in given:
        out.append(f"ginti: bane: nobody makes {bane}")
    for what in ("kitne", "jawab"):
        if not isinstance(g.get(what, 1 if what == "kitne" else None), int) or not 1 <= int(g.get(what, 1)) <= 12:
            out.append(f"ginti: {what} is a whole number from 1 to 12")
    if not str(g.get("srot") or "").strip():
        out.append("ginti: srot: where does the source say that it takes so many?")
    if any(h.get("gaadi") for h in p["hisse"]):
        out.append("ginti: not in a world with carts: they wait for one another, and the count is lost in it")
    return out


def _model(model: dict, do: list) -> dict:
    """The same world, its light (or whatever comes from outside) in the child's hand: those stores are empty and hold one."""
    out = deepcopy(model)
    for key in do:
        thing, place = ghatna._todo(key)
        row = out["jagah"][place]
        row["hai"][thing] = 0
        row["seat"][thing] = 1
        (row.get("bhare") or {}).pop(thing, None)
    return out


def _band(run, model: dict) -> tuple:
    """What makes two moments of the world the same: the seats that are taken, and what is held."""
    seated = tuple(sorted((k, v) for k, v in run.ant.items() if ghatna._todo(k)[0] in model["jagah"][ghatna._todo(k)[1]]["seat"]))
    held = tuple(sorted((e["f"], tuple(run.nag[n] for n in e.get("haath") or [])) for e in run.kaam if e["k"] == "kaam" and e.get("haath")))
    return seated, held


def _ant(run) -> float:
    return max([e["t1"] if e["k"] != "kaam" or not e.get("haath") else e["t0"] for e in run.kaam] + [0.0])


def taar(p: dict, model: dict) -> dict:
    """Every moment the world can come to by the child's hand: {"node": [...], "kam": the fewest touches that make it, "raah": which}. GintiError with the reason."""
    g = p["ginti"]
    do, bane, want = [_key(k) for k in g["do"]], _key(g["bane"]), int(g.get("kitne") or 1)
    model = _model(model, do)
    fades = {k for k in do if (p["cheez"].get(ghatna._todo(k)[0]) or {}).get("tikta") is False}

    def chala(touch):
        return ghatna.chalao(model, haath=[{"t": t, "kya": "do", "key": k} for t, k in touch], band_se=0.0, chup=CHUP)
    first = chala([])
    if first.T >= ghatna.SABSE - 1:
        raise GintiError("ginti: this world goes on by itself, without his hand: what it needs to work must be in do")
    made = lambda run: run.kul.get(bane, 0)
    if made(first) >= want:
        raise GintiError(f"ginti: {bane} is made before he has sent anything")
    node, seen, line = [{"run": first, "touch": [], "se": 0.0, "tak": _ant(first) + 0.3, "bana": made(first), "aage": {}, "dur": 0, "se_node": None}], {(_band(first, model), made(first)): 0}, deque([0])
    goal = None
    while line:
        at = line.popleft()
        here = node[at]
        if here["bana"] >= want or goal is not None and here["dur"] >= node[goal]["dur"] + 2:
            continue
        when = _ant(here["run"]) + RUKO
        for n, key in enumerate(do):
            if here["run"].ant.get(key):                              # one lies there already, unused
                here["aage"][n] = {"bhara": True}
                continue
            run = chala([*here["touch"], (when, key)])
            acts = [e for e in run.kaam if e.get("f") and e["k"] == "kaam" and e["t0"] >= when - 1e-6]
            if key in fades and run.ant.get(key):                     # nothing took it: light that falls on nothing is gone
                part = next(h for h in model["hisse"] if key in h["leta"])
                why = [w for w in ghatna.ant_ki_wajah(run, part["id"]) if w[0] in ("khaali", "bhara")]
                here["aage"][n] = {"khaali": True, "f": part["id"], "kyun": why[0] if why else None}
                continue
            mark = (_band(run, model), min(made(run), want))
            if mark not in seen:
                if len(node) >= SABSE:
                    raise GintiError(f"ginti: more than {SABSE} moments this world can be in; fewer seats, or fewer things to send")
                seen[mark] = len(node)
                node.append({"run": run, "touch": [*here["touch"], (when, key)], "se": when - RUKO, "tak": _ant(run) + 0.3, "bana": made(run), "aage": {}, "dur": here["dur"] + 1, "se_node": (at, n), "kaam": [e["f"] for e in acts]})
                if made(run) >= want and (goal is None or node[goal]["dur"] > here["dur"] + 1):
                    goal = seen[mark]
                line.append(seen[mark])
            here["aage"][n] = {"node": seen[mark]}
    if goal is None:
        raise GintiError(f"ginti: however he sends them, {bane} is never made {want} times")
    way, at = [], goal
    while node[at]["se_node"]:
        at, n = node[at]["se_node"]
        way.append(n)
    return {"node": node, "kam": node[goal]["dur"], "raah": way[::-1], "do": do, "bane": bane, "kitne": want, "model": model}


def kadam(p: dict, model: dict, bol) -> tuple:
    """(the step, {run id: diary}): how many does it take? ``bol``: the slip's names and the words that agree with them (``ghatna_khel.Bol``)."""
    g, got = p["ginti"], taar(p, model)
    do, bane, want, node, kam = got["do"], got["bane"], got["kitne"], got["node"], got["kam"]
    if kam != int(g["jawab"]):
        raise GintiError(f"ginti: in this slip's world it takes {kam} ({', '.join(f'{do[n]}' for n in got['raah'])}); the source says {g['jawab']}: is something it takes missing, or counted wrong, in leta?")
    things = list(dict.fromkeys(bol.bahut(k) for k in do))
    thing, one = " / ".join(things), " / ".join(dict.fromkeys(bol.cheez(k) for k in do))
    many = {n: got["raah"].count(n) for n in range(len(do))}
    said = ", ".join(f"{bol.jagah(do[n])}: {c}" for n, c in many.items() if c)
    ant = [f"{kam} {thing if kam > 1 else one} se {want} {bol.cheez(bane)} bana." if bol.ling(bane)["a"] == "a" else f"{kam} {thing if kam > 1 else one} se {want} {bol.cheez(bane)} bani.", said + "."]
    maker = next((h for h in model["hisse"] if bane in h["deta"]), None)
    made = {k for h in model["hisse"] for k in h["deta"]}
    mid = [(k, n) for k, n in (maker or {"leta": {}})["leta"].items() if k in made]
    if len(mid) == 1 and maker["deta"][bane] == 1:                    # one goes into it, so many of them, and each has had so many touches
        k, n = mid[0][0], mid[0][1] * want
        if n > 1 and all(c % n == 0 for c in many.values()):
            each = [f"{c // n} {bol.jagah(do[i])}" for i, c in many.items() if c]
            ant = [f"{want} {bol.cheez(bane)} ke liye {bol.se(maker['id'])} ko {n} {bol.bahut(k)} chahiye.", f"Har {bol.cheez(k)} ke liye {kam // n} {thing if kam // n > 1 else one}: {' + '.join(each)}.", f"Isliye {n} × {kam // n} = {kam} {thing}."]
    rows, runs = [], {}
    for i, r in enumerate(node):
        aage = {}
        for n, a in r["aage"].items():
            if a.get("khaali"):
                why, F = a.get("kyun"), bol.se(a["f"])
                lack = "" if not why else f" {bol.jagah(why[1])} khaali hai." if why[0] == "khaali" else f" {bol.mein(why[1])} jagah nahi hai."
                aage[n] = {"khaali": f"{F} par koi asar nahi.{lack}"}
            else:
                aage[n] = {k: v for k, v in a.items() if k in ("node", "bhara")}
        rows.append({"run": f"ginti:{i}", "se": round(r["se"], 2), "tak": round(r["tak"], 2), "bana": min(r["bana"], want), "aage": aage})
        runs[f"ginti:{i}"] = r["run"]
    most = max(8, kam + 3)
    return ({"kism": "ginti", "poochho": f"{want} {bol.cheez(bane)} banane ke liye kitne {thing} lagenge?", "cheez": one, "bahut": thing, "vikalp": list(range(1, most + 1)), "sahi": kam, "kitne": want,
             "do": [{"key": k, "naam": bol.jagah(k)} for k in do], "node": rows, "ant": ant, "bane": bane}, runs)
