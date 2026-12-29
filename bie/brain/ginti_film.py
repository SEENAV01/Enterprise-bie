"""How many, in the film of a chain: the number that is said is counted by the things themselves (30 December 2026).

Why. A lesson that counts ("one NADPH takes four photons") sent its lines to a board of its own: "2 × 2 = 4" written beside nothing. Four of the lines of 11.6-k9 could
be true of any numbers at all. The chain's slip says how the count is asked in the game (``ginti``: what is sent, what is to be made, how many it takes) and code has
already run the world for every order of sending (``ghatna_ginti``). Here the film of those lines is played on such a run: each photon falls one by one, and a tally
beside the world grows by one as each is used, so "four photons" is said when the fourth has fallen and the first NADPH is there.

- ``bindu``: the teaching point that counts, by the slip's own witness (``srot``: "11.6-k9 line 10");
- ``maang``: what a line of that point asks: "do photon" when what is sent has been used twice, "do photon PS II par" at that part, "do electron" what the maker needs;
  a board of numbers is this tally;
- ``dauren``: the runs it may be played on. A lesson tells the count of a chain that is already at work, so the world may have had a touch or two beforehand; a run is one
  only when it takes exactly the source's number, what is wanted comes with the last of them, and the world is then again as it was at first: nothing was borrowed;
- ``patti``: the tally's rows: when each one is used, and what is made.

No AI is asked and nothing here knows a subject."""
from __future__ import annotations

import re
from collections import deque

from . import ghatna_ginti
from .saancha import ghatna
from .sawaal import _plain

ANK = {"ek": 1, "do": 2, "teen": 3, "chaar": 4, "char": 4, "paanch": 5, "panch": 5, "chhe": 6, "chhah": 6, "saat": 7, "aath": 8, "nau": 9, "das": 10, "gyarah": 11, "baarah": 12}
GARM = 2                                        # so many touches beforehand, at most
AUR = 2                                         # and so many rounds more after the count, for the lines that look back at the way
VIRAM = 5.0                                     # s of the world between the count and the next round


def bindu(p: dict) -> str | None:
    """The teaching point whose lines count."""
    m = re.match(r"\s*(\S+)\s+line\s+\d+", str((p.get("ginti") or {}).get("srot") or ""))
    return m[1] if m else None


def _bich(p: dict, model: dict) -> dict:
    """What the maker takes of what the chain itself makes: {key: how many for what is wanted}."""
    g = p["ginti"]
    bane, made = ghatna_ginti._key(g["bane"]), {k for h in model["hisse"] for k in h["deta"]}
    maker = next((h for h in model["hisse"] if bane in h["deta"]), None)
    return {k: n * int(g.get("kitne") or 1) for k, n in (maker or {"leta": {}})["leta"].items() if k in made}


def _jode(naam, text) -> tuple | None:
    """(how many, which thing "=x" or None, the parts and places named) of a few spoken words."""
    words = _plain(text).split()
    for i, w in enumerate(words):
        n = ANK.get(w) or (int(w) if w.isdigit() and 0 < int(w) < 13 else None)
        if n:
            rest = " ".join(words[i + 1:i + 5])
            ids = naam.kaun(rest) if rest else set()
            ids |= {x for k in range(1, 4) for x in naam.kaun(" ".join(words[i + 1:i + 1 + k])) if x[0] == "="}
            things = [x for x in ids if x[0] == "="]
            return n, (min(things) if len(set(things)) == 1 else None), {x for x in ids if x[0] != "="}
    return None


def maang(p: dict, model: dict, naam, line: dict, asks: list, hua: dict) -> list:
    """The asks of a line that counts (one for each of its ``pal``, as ``ghatna_film.maang`` gives them), with the counting ones made asks of the tally. ``hua``: the highest count asked till now, kept from line to line."""
    g = p["ginti"]
    do = [ghatna_ginti._key(k) for k in g["do"]]
    sent, bane = {ghatna._todo(k)[0] for k in do}, ghatna._todo(g["bane"])[0]
    mid = {ghatna._todo(k)[0]: k for k in _bich(p, model)}
    parts = {h["id"]: h for h in model["hisse"]}
    maker = next((h["id"] for h in model["hisse"] if ghatna_ginti._key(g["bane"]) in h["deta"]), None)
    out = []
    for pal, ask in zip(line["pal"], asks):
        got = _jode(naam, pal.get("shabd")) if pal.get("kriya") in ("dikhna", "ginna", "chamakna") else None
        thing = got[1][1:] if got and got[1] else next((i[1:] for i in sorted(naam.kaun(pal.get("cheez"))) if i[0] == "="), None) if got else None
        row = {k: ask[k] for k in ("shabd", "u", "dikhe")}
        if got and thing in sent:
            where = [k for k in do if ghatna._todo(k)[0] == thing and any("@" + ghatna._todo(k)[1] == x or x in parts and k in parts[x]["leta"] for x in got[2])] or None
            at = tuple(where) if where else None
            if got[0] < hua.get(at, 0):                              # "each of them takes two" after four have been counted: it is looked at, not run again
                out.append({**row, "kya": "dekho", "dekho": [], "gin": True})
            else:
                hua[at] = got[0]
                see = sorted({f for f, h in parts.items() if any(k in h["leta"] for k in where)}) if where else []
                out.append({**row, "kya": "haal", "haal": "ginti", "gin": {"do": list(where or do), "n": got[0]}, "dekho": see, **({"ant_tak": True} if not where and got[0] == int(g["jawab"]) else {})})      # all of them: they have the whole line to come in
        elif got and thing in mid or got and thing == bane:
            out.append({**row, "kya": "dekho", "dekho": [maker] if maker else [], "gin": True})
        elif ask.get("kami") and pal.get("kriya") in ("dikhna", "ginna") and {i[1:] for part in re.split(r"[=:,]|\+", f"{pal.get('dikhe') or ''} = {pal.get('tak') or ''}") for i in naam.kaun(part) if i[0] == "="} & (sent | set(mid) | {bane}):
            now = hua.get(None, 0) if "?" in line["bol"] else 0      # while he is asked how many, the tally does not go on and tell him
            out.append({**row, "kya": "haal", "haal": "ginti", "gin": {"do": do, "n": now}, "dekho": [], "ant_tak": True} if now else {**row, "kya": "dekho", "dekho": [], "gin": True})      # a board of this count: the tally is that board
        else:
            if ask["kya"] == "safar" and ask["cheez"] in sent:       # the first one that falls is the first one counted
                hua["gira"] = hua.get("gira", 0) + 1
                ask = {**ask, "kitna": hua["gira"]}
            out.append(ask)
    return out


def dauren(p: dict, model: dict, kitni: int = 24) -> list:
    """[{"run", "se": the world's second at which the count begins, "garm": from when on it may be seen before that (the last touch beforehand is over), "do": {key: [when each is used]}, "bane": [when each is made]}], those with no touch beforehand first."""
    g = p["ginti"]
    do, bane, want, jawab = [ghatna_ginti._key(k) for k in g["do"]], ghatna_ginti._key(g["bane"]), int(g.get("kitne") or 1), int(g["jawab"])
    model = ghatna_ginti._model(model, do)

    def chala(touch, **more):
        return ghatna.chalao(model, haath=[{"t": t, "kya": "do", "key": k} for t, k in touch], band_se=0.0, **more)
    made = lambda run: run.kul.get(bane, 0)

    def aage(run, touch, key):
        """The world with one more sent, or None when nothing takes it."""
        if run.ant.get(key):
            return None
        new = [*touch, (round(ghatna_ginti._ant(run) + ghatna_ginti.RUKO, 2), key)]
        got = chala(new, chup=ghatna_ginti.CHUP)
        return None if got.ant.get(key) else (got, new)
    first = chala([], chup=ghatna_ginti.CHUP)
    if first.T >= ghatna.SABSE - 1:
        return []
    starts, line = [(first, [])], deque([(first, [])])
    while line:
        run, touch = line.popleft()
        if len(touch) >= GARM:
            continue
        for key in do:
            got = aage(run, touch, key)
            if got and made(got[0]) == 0:
                starts.append(got)
                line.append(got)
    out = []
    for run0, garm in starts:
        stack = [(run0, garm, 0)]
        while stack and len(out) < kitni:
            run, touch, n = stack.pop()
            for key in reversed(do):
                got = aage(run, touch, key)
                if not got:
                    continue
                if made(got[0]) - made(run0) >= want:
                    if n + 1 == jawab and ghatna_ginti._band(got[0], model)[0] == ghatna_ginti._band(run0, model)[0]:
                        out.append((garm, got[1], got[0]))
                elif n + 1 < jawab:
                    stack.append((*got, n + 1))
    rows = []
    for garm, touch, run in out:
        se = ghatna_ginti._ant(chala(garm, chup=ghatna_ginti.CHUP)) + 0.2 if garm else 0.0
        ant, more, now = ghatna_ginti._ant(run), list(touch), run
        t = ant + VIRAM
        for _ in range(AUR):                                         # the chain works on: a line that looks back at the way sees it once more
            for _, key in touch[len(garm):]:
                more.append((round(t, 2), key))
                got = chala(more, chup=ghatna_ginti.CHUP)
                if got.ant.get(key):
                    more.pop()
                    continue
                t, now = ghatna_ginti._ant(got) + ghatna_ginti.RUKO, got
        whole = chala(more, T=round(t + 20.0, 2))
        used = {k: [e["t0"] for e in whole.kaam if e["k"] == "kaam" and any(q[1] == k for q in e["liya"]) and se - 0.01 <= e["t0"] <= ant] for k in do}
        before = max([e["t0"] for e in whole.kaam if e["k"] == "kaam" and any(q[1] in do for q in e["liya"]) and e["t0"] < se] or [-0.8]) + 0.8
        rows.append({"run": whole, "se": round(se, 2), "garm": round(min(before, se), 2), "do": used, "bane": [e["t1"] for e in whole.kaam if e["k"] == "do" and ghatna_ginti._key(e["key"]) == bane and se <= e["t1"] <= ant + 0.01][:want]})
    return [r for r in rows if sum(map(len, r["do"].values())) == jawab and len(r["bane"]) == want]


def kab(got: dict, gin: dict) -> list:
    """When a tally stands at so many: [(from, till)]."""
    ts = sorted(t for k in gin["do"] for t in got["do"].get(k, []))
    n = gin["n"]
    if n == sum(map(len, got["do"].values())) == len(ts):            # all that it takes: said when what they make is there
        return [(max(ts[-1], got["bane"][-1]), got["run"].T)]
    return [(ts[n - 1], ts[n] if len(ts) > n else got["run"].T)] if len(ts) >= n else []


def bhul(got: dict, ask: dict, t: float) -> float:
    """What it costs that the tally does not stand, at this moment, at as many as have been spoken of."""
    return 5.0 * abs(sum(x <= t + 0.1 for ts in got["do"].values() for x in ts) - ask["kitna"]) if ask.get("kitna") else 0.0


def patti(p: dict, model: dict, got: dict, bol) -> dict:
    """The tally beside the world: {"do": [{"naam", "cheez", "ts"}], "bane": {"naam", "cheez", "ts", "kitne"}, "chahiye": what the maker needs}."""
    g = p["ginti"]
    do, bane = [ghatna_ginti._key(k) for k in g["do"]], ghatna_ginti._key(g["bane"])
    taker = {k: next((h["id"] for h in model["hisse"] if k in h["leta"]), None) for k in do}
    return {"kya": bol.bahut(do[0]), "do": [{"naam": bol.hissa[taker[k]] if taker[k] else bol.jagah(k), "hissa": taker[k], "cheez": ghatna._todo(k)[0], "ts": [round(t, 2) for t in got["do"][k]]} for k in do],
            "bane": {"naam": bol.cheez(bane), "cheez": ghatna._todo(bane)[0], "ts": [round(t, 2) for t in got["bane"]], "kitne": int(g.get("kitne") or 1)}}
