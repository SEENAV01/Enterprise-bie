"""A chain's world with just so many things in it: the round that is counted (31 December 2026).

Why. A lesson counts a round out loud: "three CO₂, three RuBP: fifteen carbon; three more, eighteen; six 3-PGA; six triose; five go back, one is left". Those lines stood on a plain ground with a few molecules lying on one another, or on a
chain's world with forty of each, where "three" is nowhere. But the slip knows how many each part takes and gives. So the same world is laid out again with nothing in it but what the lines count: the stores hold what one round needs, each
part does its whole share of that round in one turn, and what is said is what lies there, to be counted by the child.

``kahe``: the numbers a line says with the chain's things ("teen CO₂ teen RuBP se jud kar chhe 3-PGA": 3, 3 and 6). ``daur``: the slip of the counted world for a stretch of lines, or None when their numbers are not those of a round of this
chain (then nothing is shown that is not so). How often each part works in one round is not chosen here: it is what the slip's own numbers leave no other way for (``saancha.ghatna._baant``). No subject is known, no AI is asked."""
from __future__ import annotations

import copy
import re

from .anu_ginti import tatva
from .bole_ginti import NOT_NUMBER, WORDS
from .saancha import ghatna
from .saancha.ghatna import _todo
from .sawaal import _plain

GUNA = (1, 2, 3)                                # so many rounds at once, at most
SAATH = 12                                      # and so many things of one kind, that they can still be counted


def _ank(word: str) -> int | None:
    return int(word) if word.isdigit() else WORDS.get(word) if word not in NOT_NUMBER else None


def kahe(naam, pal: dict) -> list:
    """[(a thing of the chain, how many)] that a moment of a line says: a number and the thing's name right after it, in its word, in what is seen, or in how far it goes."""
    out = []
    for key in ("shabd", "tak", "dikhe"):
        text = str(pal.get(key) or "")
        for clause in re.split(r"[;,:.]|\bmein\b", text):
            words = _plain(clause).split()
            for i, w in enumerate(words):
                n = _ank(w)
                if not n:
                    continue
                for k in (3, 2, 1):                                  # "chhe triose phosphate", "teen RuBP"
                    name = " ".join(words[i + 1:i + 1 + k])
                    if len(words) < i + 1 + k or any(_ank(x) for x in words[i + 1:i + 1 + k]) or tatva(name):
                        continue
                    thing = naam.cheez(name)
                    if thing and naam.apna(name):
                        out.append((thing, n))
                        break
    lone = _ank((_plain(pal.get("tak")).split() or [""])[0]) or next((n for w in _plain(pal.get("shabd")).split() if (n := _ank(w))), None)      # "wapas paanch", of a triose
    mine = naam.cheez(pal.get("cheez"))
    if lone and mine and not any(t == mine for t, _ in out) and not tatva(pal.get("cheez")):
        out.append((mine, lone))
    return list(dict.fromkeys(out))


def _kram(model: dict, pehla: str) -> list:
    """The parts in the order in which one hands on to the next, from the first one on."""
    hisse, out, now = {h["id"]: h for h in model["hisse"]}, [], [pehla]
    while now:
        f = now.pop(0)
        if f in out:
            continue
        out.append(f)
        now += [g for g, h in hisse.items() if g not in out and set(h["leta"]) & set(hisse[f]["deta"])]
    return out


def _bharo(p: dict, model: dict, turns: dict, pehla: str, kiske: set) -> tuple:
    """(the slip with each part's share of the round in one turn and only what that needs in its stores, {thing: the numbers in which it is met}); (None, {}) when a turn would be more than can be counted."""
    q, kitne = copy.deepcopy(p), {}
    work = {h["id"]: ({k: n * turns.get(h["id"], 1) for k, n in h["leta"].items()}, {k: n * turns.get(h["id"], 1) for k, n in h["deta"].items()}) for h in model["hisse"]}
    order = _kram(model, pehla)
    fed, here, need = {k for f in order for k in work[f][1]}, {}, {}
    for f in order if turns else [f for f in order if f in kiske]:      # (where the lines tell of less than a round, nothing lies there for the parts they do not speak of)
        for k, n in work[f][0].items():                              # what no part has made by then has to lie there from the first
            if here.get(k, 0) < n:
                need[k] = need.get(k, 0) + n - here.get(k, 0)
                here[k] = n
            here[k] -= n
        for k, n in work[f][1].items():
            here[k] = here.get(k, 0) + n
    if max([n for f in order for side in work[f] for k, n in side.items()] or [0]) > SAATH:
        return None, {}
    for name, row in q["jagah"].items():
        row["hai"] = {t: need.get(f"{t}@{name}", 0) for t in row.get("hai") or {}}
        for k, n in need.items():
            if _todo(k)[1] == name:
                row["hai"][_todo(k)[0]] = n
        if row.get("seat"):
            most = {t: max([n for f in work for side in work[f] for k, n in side.items() if _todo(k) == (t, name)] or [0]) for t in row["seat"]}
            row["seat"] = {t: max(int(n), most[t], row["hai"].get(t, 0)) for t, n in row["seat"].items()}
    for h, row in zip(model["hisse"], q["hisse"]):
        row["leta"], row["deta"] = ({k: n for k, n in side.items()} for side in work[h["id"]])
        if turns.get(h["id"], 1) > 1:
            row["saath"] = turns[h["id"]]                            # so many turns of it are seen as one
    for f in order:
        for side in work[f]:
            for k, n in side.items():
                kitne.setdefault(_todo(k)[0], set()).add(n)
    for k, n in need.items():
        if k in fed:
            kitne.setdefault(_todo(k)[0], set()).add(n)
    q["gina"], q["naam"] = True, f"{p['naam']}, gin kar"      # (its own name: the telling of the whole world does not go on in it: ``ghatna_film.for_player``)
    return q, kitne


def daur(p: dict, lines: list) -> dict | None:
    """{"parchi": the counted world's slip, "kahe": how many of the lines' numbers it bears out, "kul": how many they say} for a stretch of lines ([{"bol", "pal"}]), or None: they count nothing of this chain, or not as it works."""
    from .ghatna_film import Naam, maang
    from .ghatna_khel import ek_ling
    p = ek_ling(p)
    model = ghatna.se_parchi(p)
    if any(h.get("gaadi") or h.get("chalata") or h.get("mashine") for h in model["hisse"]) or p.get("duniya") == "jeeti":
        return None
    naam = Naam(p, model)
    said = [(i, t, n, x) for i, line in enumerate(lines) for x in line.get("pal") or [] for t, n in kahe(naam, x)]
    rows = [maang(p, model, naam, line) for line in lines]
    asks = [a for row in rows for a in row]
    ginte = {i for i, _, n, _ in said if n > 1} | {i for i, row in enumerate(rows) if any((a.get("kul") or 0) > 1 for a in row)}
    if 2 * len(ginte) < len([1 for line in lines if line.get("pal")]):      # "ek phosphate", "1,5": a molecule seen close names numbers too, and counts nothing; of a round that is counted, half the lines at the least say how many
        return None
    first = next((a["badal"] for a in asks if a.get("badal")), None) or next((h["id"] for _, t, _, _ in said for h in model["hisse"] if any(_todo(k)[0] == t for k in h["leta"])), None)
    if first is None or not said or len({(t, n) for _, t, n, _ in said} | {("", a["kul"]) for a in asks if a.get("kul")}) < 2:      # a sum of atoms is a number too ("kul chhe")
        return None
    round_, best = ghatna._baant([{**h, "leta": dict(h["leta"]), "deta": dict(h["deta"])} for h in model["hisse"]]), None
    for turns in [*({f: n * g for f, n in round_.items()} for g in GUNA if round_), {}]:
        q, kitne = _bharo(p, model, turns, first, {first, *(a["badal"] for a in asks if a.get("badal"))})
        if q is None:
            continue
        good = sum(n in kitne.get(t, ()) for _, t, n, _ in said)
        if best is None or good > best[0]:
            best = (good, q, kitne)
    if best is None or best[0] < 2 or best[0] < 0.6 * len(said):
        return None
    good, q, kitne = best
    q["bolte"] = dict(q.get("bolte") or {})
    for _, t, n, x in said:                                          # "wapas ka dabba", said of five triose: the part that takes just five of them; where it only hands them on, the place where they then lie
        for end in (x.get("tak"),):
            if not end or naam.kaun(end) or _plain(end).split()[0].isdigit():
                continue
            who = [(h, row) for h, row in zip(model["hisse"], q["hisse"]) if any(_todo(k)[0] == t and m == n for k, m in row["leta"].items())]
            if len(who) == 1:
                h, row = who[0]
                same = [k for k in row["deta"] if _todo(k)[0] == t]
                q["bolte"][end] = _todo(same[0])[1] if len(row["leta"]) == 1 and same else h["naam"]
    return {"parchi": q, "kahe": good, "kul": len(said)}
