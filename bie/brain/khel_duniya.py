"""A world the child sets, lets run and reads (``bie.duniya/1``): data only, one engine for every subject.

Why (28 December 2026). BIE's games ask for an answer: lift a thing, choose an option, turn an arrow. 14 of the passed game's
35 asks come again with another move and the same answer; what is tested is memory. Astra's research (task 8) showed the other
way, hand → the world runs → the reason is read from the world → a new situation by code, and its own count showed what is
missing most: of 487 Class 11 headings 90 wait for one move, "change one thing and mark on the graph what comes". The idea is
Astra's; this form, its engine and its checks are BIE's own.

What is written once, as data:

- ``maan``: the world's numbers, each with what it is, its unit, its first value and the values a new situation may give it;
  ``hisaab``: numbers worked out from them;
- ``halat``: what changes while the world runs (a place, a speed, a temperature, how much product), each with its start;
  ``chaal``: the stages in order, each with the rate of every changing thing (``dar``), when it ends (``tak``: an expression
  that reaches 0) and what jumps there (``phir``); ``ruko``: what ends the run at once (a crash), by its own expression;
- ``kadam``: what the child does, one or more on the same world: ``haath`` (the number the hand sets, and the thing it holds),
  ``lakshya`` (how far off the run ended, signed, and how much is allowed), ``soch`` (the wrong ideas), the things on the
  screen (BIE's own thing cards, ``vastu.py``, their numbers as expressions of the running world) and the words.

A wrong idea is not a list of wrong answers. It is THE SAME WORLD WITH ONE THING CHANGED ("the driver needs no time": der = 0;
"twice the speed, twice the distance": the braking grows with the speed). Code runs that world, finds what it would make the
child answer, and knows the idea by it, in every new situation, with nothing written for a situation. The screen can then show
the child the world of their own idea beside the real one.

What code proves before a child sees it (``problems``, ``sthitiyan``, ``khiladi``): each situation can be won, not without
moving the hand; every wrong idea loses, and no two of them give one answer; how often a blind hand, one remembered place and
a number read off the screen would win. The browser runs the same world by the same steps (``khel/khel_duniya.js``), so
whatever the hand sets is really run there; the tests hold both to one answer. No AI is asked for a new situation.
"""
from __future__ import annotations

import json
import math
import random
import re
import sys
from functools import lru_cache
from pathlib import Path

from . import shabd, vastu

SCHEMA = "bie.duniya/1"
HERE = Path(__file__).resolve().parent
PLAYER = HERE / "studio_player.html"               # the thing cards' drawing lives there; the game page takes the same lines
KADAM = 48                                          # steps of a run; both engines take the same ones
GRID = 60                                           # looks across the hand's reach when code solves a situation
CHAUDAI = (0.035, 0.2)                              # how much of the hand's reach may win: a finger can meet it, chance seldom does
ALAG = 0.03                                         # two answers closer than this, of the hand's reach, are one answer
OWN = ("t", "t0", "s", "chala", "pakka")            # seconds, the stage's start, the run's share done, running or done, done
NAME = re.compile(r"^[a-zA-Z][a-zA-Z0-9_]*$")


class DuniyaError(ValueError):
    """A world that cannot be read, solved or drawn, with the reason."""


# ---- expressions: the thing cards' own small language, made ready once ------------------------------------------------------
_OPS = {"+": lambda a, b: a + b, "-": lambda a, b: a - b, "*": lambda a, b: a * b, "/": lambda a, b: a / b if b else 0.0,
        "<": lambda a, b: float(a < b - 1e-12), ">": lambda a, b: float(a > b + 1e-12), "<=": lambda a, b: float(a <= b + 1e-12),
        ">=": lambda a, b: float(a >= b - 1e-12), "==": lambda a, b: float(abs(a - b) < 1e-9)}


def _ready(node):
    kind = node[0]
    if kind == "n":
        return lambda e, v=node[1]: v
    if kind == "v":
        return (lambda e: math.pi) if node[1] == "pi" else (lambda e, k=node[1]: e[k])
    if kind == "f":
        fn, args = vastu.FUNCS.get(node[1]), [_ready(a) for a in node[2]]
        if not fn:
            raise DuniyaError(f"no function is named {node[1]!r}")
        return lambda e: float(fn(*[a(e) for a in args]))
    op, a, b = _OPS[node[1]], _ready(node[2]), _ready(node[3])
    return lambda e: op(a(e), b(e))


@lru_cache(maxsize=8192)
def _fn(text: str):
    return _ready(vastu.parse(text))


def _num(expr, env: dict) -> float:
    if isinstance(expr, (int, float)):
        return float(expr)
    try:
        return float(_fn(str(expr))(env))
    except KeyError as gone:
        raise DuniyaError(f"{expr!r}: no number is named {gone.args[0]!r}") from None


def _of(expr):
    return (lambda e, v=float(expr): v) if isinstance(expr, (int, float)) else _fn(str(expr))


def naam_of(expr) -> set:
    """The names an expression reads."""
    def walk(node):
        if node[0] == "v":
            return {node[1]} - {"pi"}
        if node[0] == "f":
            return set().union(*[walk(a) for a in node[2]]) if node[2] else set()
        return walk(node[2]) | walk(node[3]) if node[0] == "op" else set()
    return walk(vastu.parse(str(expr))) if isinstance(expr, str) else set()


# ---- the run ----------------------------------------------------------------------------------------------------------------
def chalao(d: dict, maan: dict) -> dict:
    """The world run with these numbers: {"T": when it ended, "taar": {name: [[t, value, slope], ...]}, "ant": every number at
    the end, "ghatna": [[stage, when it ended], ...]}. Small steps of the fourth order; a stage ends at its own moment, found
    by halving, not at the next step."""
    env = {k: float(v) for k, v in maan.items()}
    env.update(t=0.0, t0=0.0)
    for name, expr in (d.get("hisaab") or {}).items():
        env[name] = _num(expr, env)
    names = list(d["halat"])
    for name in names:
        env[name] = _num(d["halat"][name], env)
    stops = [(r["id"], _of(r["jab"])) for r in d.get("ruko") or []]
    for r, _ in stops:
        env[r] = 0.0
    T, knots, seen = _num(d["had"], env), {n: [] for n in names}, []
    h, tmp, many = T / KADAM, dict(env), range(len(names))

    def step(f, e, q):
        """The numbers after ``q`` more seconds of a stage whose rates are ``f``."""
        a = [e[n] for n in names]
        tmp.update(e)
        k1 = [r(tmp) for r in f]
        tmp["t"] = e["t"] + q / 2
        for i in many:
            tmp[names[i]] = a[i] + q / 2 * k1[i]
        k2 = [r(tmp) for r in f]
        for i in many:
            tmp[names[i]] = a[i] + q / 2 * k2[i]
        k3 = [r(tmp) for r in f]
        tmp["t"] = e["t"] + q
        for i in many:
            tmp[names[i]] = a[i] + q * k3[i]
        k4 = [r(tmp) for r in f]
        out = dict(e)
        out["t"] = e["t"] + q
        for i in many:
            out[names[i]] = a[i] + q / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i])
        return out

    def knot(f, e):
        for n, r in zip(names, f):
            knots[n].append([e["t"], e[n], r(e)])

    done = False
    for p in d["chaal"]:
        if done or env["t"] >= T - 1e-9:
            break
        env["t0"] = env["t"]
        end = _of(p["tak"]) if "tak" in p else None
        f = [_of(p["dar"].get(n, 0)) for n in names]
        if end and end(env) >= 0 and end(step(f, env, h / 1000)) >= 0:
            continue                                # it is over before it starts (the brake board stands behind the car); a ball thrown up from the ground is at its end only for that instant
        watch = [w for _, w in stops] + ([end] if end else [])
        knot(f, env)
        while env["t"] < T - 1e-9:
            q = min(h, T - env["t"])
            nxt = step(f, env, q)
            if any(w(nxt) >= 0 for w in watch):
                lo, hi = 0.0, q
                for _ in range(40):
                    mid = (lo + hi) / 2
                    trial = step(f, env, mid)
                    lo, hi = (lo, mid) if any(w(trial) >= 0 for w in watch) else (mid, hi)
                env = step(f, env, hi)
                knot(f, env)
                hit = next((r for r, w in stops if w(env) >= 0), "")
                if hit:
                    env[hit], done = 1.0, True
                    seen.append([hit, env["t"]])
                break
            env = nxt
            knot(f, env)
        if done:
            break
        if p.get("phir") and (end is None or end(env) >= 0):      # where the time ran out in the middle of a stage nothing jumps: a car that still rolls was called at rest (found by Astra's task 25)
            env.update({n: _num(x, env) for n, x in p["phir"].items()})
        seen.append([p.get("id", ""), env["t"]])
    for n in names:                                 # it stays where it ended
        knots[n].append([env["t"], env[n], 0.0])
    return {"T": env["t"], "taar": knots, "ant": env, "ghatna": seen}


def pal(d: dict, run: dict, t: float) -> dict:
    """Every number of the world at one moment of its run; what ended it (``ruko``) is true only when it has happened."""
    env = dict(run["ant"], t=min(t, run["T"]), **{n: vastu.taar(k)(t) for n, k in run["taar"].items()})
    if t < run["T"] - 1e-9:
        env.update({r["id"]: 0.0 for r in d.get("ruko") or []})
    return env


# ---- a situation: what the hand can set, what wins, and what each wrong idea would set -------------------------------------
def ank_of(d: dict, k: dict) -> tuple:
    """The world's numbers as this step has them: ({name: its first value and what it may be}, {name: what the step fixes}).
    A step says either ({"shuru": 20, "badle": [15, 30, 5]}: its own first value and values) or an expression (fixed)."""
    own = {n: x for n, x in (k.get("maan") or {}).items() if isinstance(x, dict)}
    fixed = {n: x for n, x in (k.get("maan") or {}).items() if not isinstance(x, dict)}
    return {n: dict(x, **own.get(n, {})) for n, x in d["maan"].items()}, fixed


def maan_of(d: dict, k: dict, given: dict | None = None) -> dict:
    """The world's numbers in this step: their first values, then this situation's, then what the step itself fixes."""
    specs, fixed = ank_of(d, k)
    out = {n: float(x["shuru"]) for n, x in specs.items()}
    out.update({n: float(v) for n, v in (given or {}).items()})
    for n, x in fixed.items():
        out[n] = _num(x, dict(out))
    return out


def pahunch(k: dict, maan: dict, d: dict) -> tuple:
    env = _bare(d, maan)
    return _num(k["haath"]["se"], env), _num(k["haath"]["tak"], env)


def _bare(d: dict, maan: dict) -> dict:
    env = {n: float(v) for n, v in maan.items()}
    for name, expr in (d.get("hisaab") or {}).items():
        env[name] = _num(expr, env)
    return env


def _moves(d: dict, k: dict) -> bool:
    """Does the hand change the world, or only mark where it will come to?"""
    hand = k["haath"]["naam"]
    said = [*(d.get("hisaab") or {}).values(), *d["halat"].values(), d["had"], *[r["jab"] for r in d.get("ruko") or []]]
    for p in d["chaal"]:
        said += [*p["dar"].values(), *(p.get("phir") or {}).values(), p.get("tak", 0)]
    return any(hand in naam_of(x) for x in said)


def natija(d: dict, k: dict, maan: dict, hand: float, run: dict | None = None) -> dict:
    """The hand's place tried: {"kami": how far off (signed), "jeet": within what is allowed, "run": the run}."""
    hand_name = k["haath"]["naam"]
    run = run or chalao(d, dict(maan, **{hand_name: hand}))
    env = dict(run["ant"], **{hand_name: hand})
    off, room = _num(k["lakshya"]["kami"], env), _num(k["lakshya"]["chhoot"], env)
    barred = _num(k["lakshya"].get("nahi", 0), env)
    return {"kami": off, "chhoot": room, "jeet": abs(off) <= room + 1e-9 and not barred, "run": run}


def hal(d: dict, k: dict, maan: dict) -> dict:
    """Every place of the hand that wins: {"se", "tak": its reach, "jeet": [[from, to], ...], "beech": where nothing is off}."""
    lo, hi = pahunch(k, maan, d)
    if not hi > lo:
        raise DuniyaError(f"{k['id']}: the hand has no reach ({lo:g} to {hi:g})")
    fixed = None if _moves(d, k) else chalao(d, dict(maan, **{k["haath"]["naam"]: lo}))

    def tried(x):
        return natija(d, k, maan, x, fixed)
    spots = [lo + (hi - lo) * i / GRID for i in range(GRID + 1)]
    got = [tried(x) for x in spots]
    wins, start = [], None

    def edge(a, b, to):                            # between a (not ``to``) and b (``to``)
        for _ in range(30):
            m = (a + b) / 2
            a, b = (a, m) if tried(m)["jeet"] == to else (m, b)
        return b
    zero = next((x for x, g in zip(spots, got) if abs(g["kami"]) < 1e-12), None)
    for i, g in enumerate(got):
        if i and zero is None and got[i - 1]["kami"] * g["kami"] < 0:
            a, b = spots[i - 1], spots[i]
            for _ in range(40):
                m = (a + b) / 2
                a, b = (m, b) if tried(m)["kami"] * got[i - 1]["kami"] > 0 else (a, m)
            if abs(tried(b)["kami"]) <= g["chhoot"] + abs(got[i - 1]["kami"]) * 1e-6:       # a jump over zero is no zero
                zero = (a + b) / 2
        if g["jeet"] and start is None:
            start = edge(spots[i - 1], spots[i], True) if i else spots[0]
        if start is not None and not g["jeet"]:
            wins.append([start, edge(spots[i], spots[i - 1], True)])
            start = None
    if start is not None:
        wins.append([start, spots[-1]])
    if not wins and zero is not None and tried(zero)["jeet"]:      # narrower than one look
        wins = [[edge(max(lo, zero - (hi - lo) / GRID), zero, True), edge(min(hi, zero + (hi - lo) / GRID), zero, True)]]
    return {"se": lo, "tak": hi, "jeet": wins, "beech": zero}


def soch_mein(d: dict, maan: dict, soch: dict | None) -> dict:
    """The world's numbers as a wrong idea has them."""
    env = _bare(d, maan) if soch else {}
    return dict(maan, **{n: _num(x, env) for n, x in (soch or {}).get("badlo", {}).items()})


def soch_ke_hal(d: dict, k: dict, maan: dict) -> dict:
    """What each wrong idea would make the child set: {idea: place, or None when its world has no answer}. The idea's own
    world is run; the child's hand is measured against the real one."""
    out = {}
    for s in k.get("soch") or []:
        env = _bare(d, maan)
        if not _num(s.get("jab", 1), env):          # here the idea and the truth say one thing, so nothing is learnt of it
            continue
        got = hal(d, dict(k, haath=dict(k["haath"], **dict(zip(("se", "tak"), pahunch(k, maan, d))))), soch_mein(d, maan, s))
        out[s["id"]] = got["beech"] if got["beech"] is not None else (sum(got["jeet"][0]) / 2 if got["jeet"] else None)
    return out


def pehchano(k: dict, solved: dict, ideas: dict, hand: float) -> dict:
    """A try read: {"kya": "jeet" | "paas" | "soch" | "kam" | "zyada", "soch": idea}. ``paas``: a finger's width from the
    winning place, so the hand slipped and the thought is not counted wrong. An idea is named only when the hand stands at
    ITS answer and at no other's."""
    reach = solved["tak"] - solved["se"]
    if any(a - 1e-9 <= hand <= b + 1e-9 for a, b in solved["jeet"]):
        return {"kya": "jeet", "soch": ""}
    near = sorted((abs(hand - v) / reach, name) for name, v in ideas.items() if v is not None)
    slip = min((min(abs(hand - a), abs(hand - b)) for a, b in solved["jeet"]), default=reach) / reach
    if near and near[0][0] <= ALAG and near[0][0] < slip and (len(near) < 2 or near[1][0] > 1.6 * near[0][0] + 1e-9):
        return {"kya": "soch", "soch": near[0][1]}
    if slip <= 0.02:
        return {"kya": "paas", "soch": ""}
    middle = sum(solved["jeet"][0]) / 2
    return {"kya": "kam" if hand < middle else "zyada", "soch": ""}


def sthiti_problems(d: dict, k: dict, maan: dict) -> list:
    """Why this situation is not given to a child; [] when it may be."""
    out, env = [], _bare(d, maan)
    out += [f"{x} does not hold" for x in [*(d.get("theek") or []), *(k.get("theek") or [])] if not _num(x, env)]
    if out:
        return out
    solved = hal(d, k, maan)
    reach = solved["tak"] - solved["se"]
    if not solved["jeet"]:
        return ["no place of the hand wins"]
    share = sum(b - a for a, b in solved["jeet"]) / reach
    if not CHAUDAI[0] <= share <= CHAUDAI[1]:
        out.append(f"{share:.1%} of the hand's reach wins; {CHAUDAI[0]:.1%} to {CHAUDAI[1]:.0%} is right for a finger")
    first = _num(k["haath"]["shuru"], env)
    if min(min(abs(first - a), abs(first - b)) if not a <= first <= b else 0 for a, b in solved["jeet"]) / reach < 0.05:
        out.append("the hand wins where it starts, or a hair from it")
    ideas = {n: v for n, v in soch_ke_hal(d, k, maan).items() if v is not None and solved["se"] <= v <= solved["tak"]}
    for n, v in ideas.items():
        if min(max(a - v, v - b, 0) for a, b in solved["jeet"]) / reach < 0.015:
            out.append(f"the wrong idea {n} wins here")
    names = sorted(ideas, key=ideas.get)
    out += [f"the wrong ideas {a} and {b} give one answer here" for a, b in zip(names, names[1:]) if (ideas[b] - ideas[a]) / reach < ALAG]
    return out or bheed(d, k, maan, solved)


def gayab(world: dict) -> list:
    """The things that go along a line and draw nothing now, though they are told to be seen: they stand off their line (a small car's
    body is behind its front, and a road that begins at 0 has no place for it: the choosing game showed an empty road, 29 December 2026)."""
    seen = {b[0] for b in vastu.boxes(world)}
    return [n for n, x in world.items() if "andar" in (x["card"].get("hisaab") or {}) and float(x["maan"].get("dikhe", 1) or 0) > 0 and n not in seen]


def bheed(d: dict, k: dict, maan: dict, solved: dict) -> list:
    """The words of the screen that stand on each other or are cut by its edge, before the run and after a win."""
    out, hand = [], k["haath"]["naam"]
    env = _bare(d, maan)
    win = solved["beech"] if solved["beech"] is not None else sum(solved["jeet"][0]) / 2
    for place, done in ((_num(k["haath"]["shuru"], env), 0.0), (win, 1.0)):
        there = dict(maan, **{hand: place})
        run = chalao(d, there)
        for panel, world in manch(d, k, there, dict(pal(d, run, done * run["T"]), s=done, chala=done, pakka=done), run).items():
            out += [f"on the screen {a.split(':')[0]}'s words stand on {b.split(':')[0]}'s" for a, b in vastu.crowded(world)] + [f"{n} is off its line and is not seen: the line begins before it and ends after it" for n in gayab(world)]
            x, y, w, h = (k.get("khidki") or {}).get(panel) or (0, 0, 100, vastu.HIGH)
            out += [f"{b[0]}'s word is cut by the edge of {panel}" for b in vastu.boxes(world) if b[1] and (b[2] < x or b[4] > x + w or b[3] < y or b[5] > y + h)]
    return sorted(set(out))


def _values(spec: dict) -> list:
    if "badle" not in spec:
        return [float(spec["shuru"])]
    lo, hi, by = map(float, spec["badle"])
    return [round(lo + by * i, 9) for i in range(int((hi - lo) / by + 1e-6) + 1)]


def sthitiyan(d: dict, k: dict, n: int = 24, seed: int = 1, tries: int = 0) -> dict:
    """New situations, each checked, the first being the form's own: {"list": [{"maan", "hal", "soch"}], "dekhe": looked at,
    "roki": {reason: how many}}. Each next one is the one whose winning place has been met least so far and is not the last
    one's, so a remembered place is of little use; among equals the wider comes first."""
    rng, found, roki, looked, used = random.Random(f"{d['id']}/{k['id']}/{seed}"), [], {}, 0, set()
    specs, fixed = ank_of(d, k)
    free = [m for m in specs if m not in fixed and len(_values(specs[m])) > 1]

    def take(given):
        maan = maan_of(d, k, given)
        why = sthiti_problems(d, k, maan)
        for w in why:
            w = re.sub(r"[\d.]+%", "…", w)
            roki[w] = roki.get(w, 0) + 1
        if not why:
            found.append({"maan": maan, "hal": hal(d, k, maan), "soch": soch_ke_hal(d, k, maan)})
    take({})
    while len(found) < 2 * n and looked < (tries or 14 * n):
        looked += 1
        given = {m: rng.choice(_values(specs[m])) for m in free}
        key = tuple(sorted(given.items()))
        if key not in used:
            used.add(key)
            take(given)
    reach = lambda q: q["hal"]["tak"] - q["hal"]["se"]
    part = lambda q: [((a - q["hal"]["se"]) / reach(q), (b - q["hal"]["se"]) / reach(q)) for a, b in q["hal"]["jeet"]]
    meets = lambda p, q: any(a < d_ and c < b for a, b in part(p) for c, d_ in part(q))
    share = lambda q: sum(b - a for a, b in part(q))
    line = found[:1]
    rest = found[1:]
    while rest and len(line) < n:
        fit = [q for q in rest if not meets(q, line[-1])]
        if not fit:
            break
        best = min(fit, key=lambda q: (sum(meets(q, p) for p in line), -share(q)))
        rest.remove(best)
        line.append(best)
    return {"list": line, "dekhe": looked + 1, "roki": roki}


def likhe_ank(k: dict, maan: dict, d: dict) -> list:
    """The numbers a child can read on the screen before anything is run."""
    env = dict(chalao(d, maan)["ant"], s=0.0, chala=0.0, pakka=0.0)
    env.update({n: v[0][1] for n, v in chalao(d, maan)["taar"].items()})
    said = [k["kahe"]["en"], *[x["en"] for x in k.get("jaankari") or []]]
    said += [v for x in k["cheezein"] for n, v in (x.get("maan") or {}).items() if isinstance(v, str) and "{" in v and _num(x["maan"].get("dikhe", 1), env)]
    return [_num(m.group(1).strip(), env) for text in said for m in vastu.HOLE.finditer(text)]


def khiladi(d: dict, k: dict, pool: list) -> dict:
    """What each kind of player would win over these situations, worked out, not sampled: ``andha`` a blind hand (the share of
    its reach that wins), ``yaad`` the one remembered place that wins most often, ``ank`` the best of "put the hand at a number
    that is written on the screen", ``soch`` each wrong idea (won, and known by its own name), ``sahi`` the right thought."""
    n = max(1, len(pool))
    part = lambda q, x: q["hal"]["se"] + (q["hal"]["tak"] - q["hal"]["se"]) * x
    won = lambda q, x: any(a - 1e-9 <= x <= b + 1e-9 for a, b in q["hal"]["jeet"])
    blind = sum(sum(b - a for a, b in q["hal"]["jeet"]) / (q["hal"]["tak"] - q["hal"]["se"]) for q in pool) / n
    fixed = max(sum(won(q, part(q, i / 200)) for q in pool) for i in range(201)) / n
    seen = [likhe_ank(k, q["maan"], d) for q in pool]
    read = max([sum(won(q, xs[i]) for q, xs in zip(pool, seen) if i < len(xs)) / n for i in range(max([len(x) for x in seen] or [0]))] or [0])
    ideas = {}
    for s in k.get("soch") or []:
        at = [(q, q["soch"][s["id"]]) for q in pool if q["soch"].get(s["id"]) is not None and q["hal"]["se"] <= q["soch"][s["id"]] <= q["hal"]["tak"]]
        ideas[s["id"]] = {"aaya": len(at), "jeeta": sum(won(q, v) for q, v in at),
                          "pehchana": sum(pehchano(k, q["hal"], q["soch"], v)["soch"] == s["id"] for q, v in at)}
    right = sum(won(q, q["hal"]["beech"] if q["hal"]["beech"] is not None else sum(q["hal"]["jeet"][0]) / 2) for q in pool) / n
    return {"sthitiyan": len(pool), "andha": blind, "yaad": fixed, "ank": read, "soch": ideas, "sahi": right}


def khiladi_problems(r: dict) -> list:
    """Why a step is no test of a thought, by what its players win; [] when it is one."""
    out = []
    if r["sthitiyan"] < 6:
        out.append(f"only {r['sthitiyan']} situations may be given, one after another, without the same answer")
    if r["andha"] > 0.2:
        out.append(f"a blind hand wins {r['andha']:.0%}")
    if r["yaad"] > 0.4:
        out.append(f"one remembered place wins {r['yaad']:.0%} of the situations: the answer stands at the same share of the hand's reach")
    if r["ank"] > 0.4:
        out.append(f"a number written on the screen wins {r['ank']:.0%}")
    if r["sahi"] < 1:
        out.append(f"the right thought wins only {r['sahi']:.0%}")
    for n, x in r["soch"].items():
        if x["jeeta"] or x["pehchana"] < x["aaya"]:
            out.append(f"the wrong idea {n}: met {x['aaya']} times, won {x['jeeta']}, known {x['pehchana']}")
        if not x["aaya"]:
            out.append(f"the wrong idea {n} is met in no situation")
    return out


# ---- the form, read before anything is run ----------------------------------------------------------------------------------
_BAAT = {"en": str, "hi": str}                     # words for a child, in both languages
_CHIP = dict(_BAAT, **{"jab?": object})             # what the child is told of this situation; ``jab``: only when it is true here
_THING = {"naam": str, "card": str, "panel?": str, "par?": str, "x?": float, "y?": float, "dx?": float, "dy?": float, "maan": dict, "taar?": {"*": str}, "soch_mein?": bool}
_STEP = {"id": str, "maan?": dict, "theek?": [object], "haath": {"naam": str, "se": object, "tak": object, "shuru": object, "kadam?": float, "par?": str, "taraf": str, "saath?": object,
                                                                "cheez?": str, "pakad?": [float], "kinare?": bool, "ulta?": bool, "kya?": _BAAT, "ikai?": str},
         "lakshya": {"kami": object, "chhoot": object, "nahi?": object}, "kahe": _BAAT, "jaankari?": [_CHIP], "cheezein": [_THING], "khidki?": {"*": [float]},
         "rekhaen?": {"*": {"kis": str, "se": object, "tak": object, "naap": object, "n?": float}}, "peeche?": {"*": [dict]},
         "soch?": [{"id": str, "jab?": object, "badlo": dict, "kahe": _BAAT}], "kam": _BAAT, "zyada": _BAAT, "jeet": _BAAT, "madad": [_BAAT]}
_FORM = {"schema": str, "id": str, "naam": _BAAT, "kisne?": str, "maan": {"*": {"kya": _BAAT, "ikai": str, "shuru": float, "badle?": [float], "shabd?": {"*": _BAAT}}}, "hisaab?": {"*": object},
         "halat": {"*": object}, "chaal": [{"id": str, "dar": dict, "tak?": object, "phir?": dict}], "ruko?": [{"id": str, "jab": object}], "had": object, "theek?": [object], "kadam": [_STEP]}
_SAY = {str: "words", float: "a number", dict: "a table by name", bool: "true or false", object: "a number or an expression"}


def _shape(x, want, where: str, out: list) -> None:
    """The form's own shape, before anything in it is read: what is missing, what is not a field, what is of another kind."""
    if isinstance(want, dict):
        if not isinstance(x, dict) or not x and "*" not in want:
            out.append(f"{where}: a table by name is needed")
        elif "*" in want:
            for n in x:
                _shape(x[n], want["*"], f"{where} {n}", out)
        else:
            known = {n.rstrip("?"): (n.endswith("?"), w) for n, w in want.items()}
            out += [f"{where}: {n!r} is not a field here" for n in x if n not in known]
            for n, (free, w) in known.items():
                if n in x:
                    _shape(x[n], w, f"{where}: {n}" if where else n, out)
                elif not free:
                    out.append(f"{where}: {n} is missing" if where else f"{n}: it is missing")
    elif isinstance(want, list):
        if not isinstance(x, list) or not x:
            out.append(f"{where}: a list is needed")
        else:
            for i, one in enumerate(x, 1):
                _shape(one, want[0], f"{where} {i}", out)
    else:
        number = isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)
        good = {str: isinstance(x, str) and bool(x.strip()), float: number, dict: isinstance(x, dict) and bool(x), bool: isinstance(x, bool),
                object: number or isinstance(x, str) and bool(x.strip())}[want]
        if not good and not (want is str and where.endswith("ikai") and x == ""):
            out.append(f"{where}: {_SAY[want]} is needed, not {x!r}")


def _holes(x: dict, reads, where: str, more) -> list:
    """The numbers a child's words carry ({x|~1}) are the world's own, and its Hinglish says a thing as a student does (NIYAM
    S-21): "curve", not "rekha"."""
    out = [f"{where}: hi: {w['word']!r}: say {w['say']}" for w in shabd.words(x["hi"])]
    for lang in ("en", "hi"):
        for m in vastu.HOLE.finditer(x[lang]):
            reads(m.group(1).strip(), f"{where}: {lang}", more)
    return out


def problems(d: dict) -> list:
    """What is wrong with a form, each a sentence that says where and what is needed; [] when it can be played."""
    out: list = []
    if not isinstance(d, dict) or d.get("schema") != SCHEMA:
        return [f"schema is {SCHEMA!r}"]
    from . import khel_chunav
    _shape(d, dict(_FORM, kadam=[dict]), "", out)
    for i, k in enumerate(d["kadam"] if isinstance(d.get("kadam"), list) else [], 1):
        if isinstance(k, dict) and k:
            _shape(k, khel_chunav.STEP if "chunav" in k else _STEP, f"kadam {i}", out)
    if out:
        return out
    known: set = set()

    def reads(expr, where, more=()):
        try:
            lost = sorted(naam_of(expr) - known - set(more)) if isinstance(expr, str) else []
            if not isinstance(expr, (str, int, float)) or isinstance(expr, bool) or (isinstance(expr, float) and not math.isfinite(expr)):
                out.append(f"{where}: a number or an expression is needed, not {expr!r}")
            elif isinstance(expr, str):
                _fn(expr)
            out.extend(f"{where}: no number is named {n!r}" for n in lost)
        except ValueError as e:
            out.append(f"{where}: {e}")

    def name(n, where):
        if not isinstance(n, str) or not NAME.match(n) or n in vastu.FUNCS or n in OWN or n == "pi":
            out.append(f"{where}: {n!r} cannot be a number's name")
        elif n in known:
            out.append(f"{where}: {n!r} is already a number's name")
        else:
            known.add(n)
    for n, x in d["maan"].items():
        name(n, "maan")
        b = x.get("badle")
        if b is not None and (len(b) != 3 or not b[1] > b[0] or not b[2] > 0 or (b[1] - b[0]) / b[2] > 1000):
            out.append(f"maan {n}: badle is [from, to, step]")
    for h in sorted({k["haath"]["naam"] for k in d["kadam"] if "haath" in k} - known):
        out.append(f"haath {h}: it is a number of the world: give it in maan with its first value")
    for n, x in (d.get("hisaab") or {}).items():
        reads(x, f"hisaab {n}")
        name(n, "hisaab")
    for n, x in d["halat"].items():
        reads(x, f"halat {n}")
    for n in d["halat"]:
        name(n, "halat")
    reads(d["had"], "had")
    running = ("t", "t0")
    for i, p in enumerate(d["chaal"], 1):
        for n, x in p["dar"].items():
            if n not in d["halat"]:
                out.append(f"chaal {i}: dar {n!r} is not in halat")
            reads(x, f"chaal {i}: dar {n}", running)
        if "tak" in p:
            reads(p["tak"], f"chaal {i}: tak", running)
        for n, x in (p.get("phir") or {}).items():
            if n not in d["halat"]:
                out.append(f"chaal {i}: phir {n!r} is not in halat")
            reads(x, f"chaal {i}: phir {n}", running)
    for r in d.get("ruko") or []:
        reads(r["jab"], f"ruko {r['id']}: jab", running)
        name(r["id"], "ruko")
    if out:
        return out
    ended = (*running, "s", "chala", "pakka")
    for k in d["kadam"]:
        w = f"kadam {k['id']}"
        for x in [*(d.get("theek") or []), *(k.get("theek") or [])]:
            reads(x, f"{w}: theek")
        for n, x in (k.get("maan") or {}).items():
            if n not in d["maan"]:
                out.append(f"{w}: maan {n!r} is not a number of the world")
            if isinstance(x, dict):
                out += [f"{w}: maan {n}: {y} is not shuru or badle" for y in sorted(set(x) - {"shuru", "badle"})]
                reads(x.get("shuru", 0), f"{w}: maan {n}: shuru")
            else:
                reads(x, f"{w}: maan {n}")
        h = k.get("haath") or {}
        if "chunav" in k:                              # he says how the world is, by choosing
            out += khel_chunav.problems(d, k, w, reads, ended)
        for x in ("se", "tak", "shuru", "saath"):
            if x in h:
                reads(h[x], f"{w}: haath {x}")
        if "pakad" in h and len(h["pakad"]) != 2 or h.get("kadam", 1) <= 0:
            out.append(f"{w}: haath: pakad is [across, down] and kadam more than 0")
        out += [f"{w}: khidki {n} is [left, top, width, height]" for n, x in (k.get("khidki") or {}).items() if len(x) != 4 or x[2] <= 0 or x[3] <= 0]
        for n, r in (k.get("rekhaen") or {}).items():
            if r["kis"] not in d["maan"] or not 4 <= r.get("n", 24) <= 80:
                out.append(f"{w}: rekhaen {n}: kis is a number of the world, n is 4 to 80")
            reads(r["se"], f"{w}: rekhaen {n}: se")
            reads(r["tak"], f"{w}: rekhaen {n}: tak")
            reads(r["naap"], f"{w}: rekhaen {n}: naap", running)
        if h and h.get("taraf") not in ("X", "Y", "V", "S"):
            out.append(f"{w}: haath: taraf is X (along), Y (up a graph), V (up a line that stands) or S (a slider under the scene)")
        elif h and (h["taraf"] == "S") == ("par" in h):
            out.append(f"{w}: haath: it moves along its par; only a slider (S) has none")
        L = k.get("lakshya") or {}
        for x in ("kami", "chhoot"):
            if h:
                reads(L[x], f"{w}: lakshya {x}", ended)
        if "nahi" in L:
            reads(L["nahi"], f"{w}: lakshya nahi", ended)
        if h and not out and not _moves(d, k) and h["naam"] not in naam_of(L["kami"]):
            out.append(f"{w}: the hand {h['naam']} changes nothing, in the world or in the aim")
        for s in k.get("soch") or []:
            for n, x in s["badlo"].items():
                if n not in d["maan"]:
                    out.append(f"{w}: soch {s['id']}: badlo {n!r} is not a number of the world")
                reads(x, f"{w}: soch {s['id']}: badlo {n}")
            reads(s.get("jab", 1), f"{w}: soch {s['id']}: jab")
            out += _holes(s["kahe"], reads, f"{w}: soch {s['id']}: kahe", ended)
        for x in ("kahe", "jeet", "kam", "zyada"):
            if x in k:
                out += _holes(k[x], reads, f"{w}: {x}", ended)
        for x in ("jaankari", "madad"):
            for i, m in enumerate(k.get(x) or [], 1):
                reads(m.get("jab", 1), f"{w}: {x} {i}: jab")
                out += _holes({q: m[q] for q in ("en", "hi")}, reads, f"{w}: {x} {i}", ended)
        if len({s["id"] for s in k.get("soch") or []}) < len(k.get("soch") or []):
            out.append(f"{w}: two wrong ideas have one id")
        if out:
            continue
        try:
            maan = maan_of(d, k)
            if h:
                pahunch(k, maan, d)
            manch(d, k, maan)
            for panel, back in (k.get("peeche") or {}).items():
                vastu.draw({"naam": panel, "banao": back}, {})
        except (ValueError, KeyError, TypeError, StopIteration, OverflowError) as e:
            out.append(f"{w}: the screen: {e}")
    return out


# ---- the screen: thing cards whose numbers are the running world's ----------------------------------------------------------
def rekhaen(d: dict, k: dict, maan: dict, soch: dict | None = None) -> dict:
    """The graphs a step needs, each a thread: how one number of the world's end goes as one of its beginnings is changed
    (``{"doori": {"kis": "v0", "se": 0, "tak": "30", "naap": "x"}}``): the world is run at each value. With a wrong idea it is
    that idea's graph, the idea thought anew at each value."""
    out = {}
    for name, r in (k.get("rekhaen") or {}).items():
        env = _bare(d, maan)
        lo, hi, n = _num(r["se"], env), _num(r["tak"], env), int(r.get("n", 24))
        at = [lo + (hi - lo) * i / n for i in range(n + 1)]
        got = [_num(r["naap"], chalao(d, soch_mein(d, dict(maan, **{r["kis"]: x}), soch))["ant"]) for x in at]
        slope = [(got[min(n, i + 1)] - got[max(0, i - 1)]) / (at[min(n, i + 1)] - at[max(0, i - 1)]) for i in range(n + 1)]
        slope[0], slope[n] = 2 * (got[1] - got[0]) / (at[1] - at[0]) - slope[1], 2 * (got[n] - got[n - 1]) / (at[n] - at[n - 1]) - slope[n - 1]
        out[name] = [[a, b, c] for a, b, c in zip(at, got, slope)]
    return out


def manch(d: dict, k: dict, maan: dict, env: dict | None = None, run: dict | None = None) -> dict:
    """The things on the screen at one moment, by the cards' own rules: {panel: vastu.things(...)}; a word or a number the card
    does not take is refused here, before a page is made."""
    lib = vastu.cards()
    run = run or chalao(d, maan)
    env = dict(run["ant"] if env is None else env)
    env.update({n: env.get(n, 0.0) for n in ("s", "chala", "pakka")})
    lines, out = rekhaen(d, k, maan), {}
    for x in k["cheezein"]:
        card = lib.get(str(x.get("card") or ""))
        if not card:
            raise DuniyaError(f"{x.get('naam')}: no card {x.get('card')!r}")
        P, props = vastu.properties(card), {}
        for n, v in (x.get("maan") or {}).items():
            spec = P.get(n)
            if not spec:
                raise DuniyaError(f"{x.get('naam')}: its card has no number {n!r}")
            if isinstance(v, bool) or not isinstance(v, str if spec["type"] != "number" else (int, float, str)):
                raise DuniyaError(f"{x['naam']}: {n} is {'a number or an expression' if spec['type'] == 'number' else 'a word'}, not {v!r}")
            odd = shabd.words(v) if spec["type"] == "text" else []
            if odd:
                raise DuniyaError(f"{x['naam']}: {odd[0]['word']!r} on the screen: say {odd[0]['say']}")
            props[n] = _clamp(spec, _num(v, env)) if spec["type"] == "number" else vastu.words(v, env) if spec["type"] == "text" else v
        one = {"naam": x["naam"], "card": x["card"], "maan": props, **{q: x[q] for q in ("par", "x", "y", "dx", "dy") if q in x}}
        if x.get("taar"):
            one["taar"] = {n: _taar_of(v, run, lines) for n, v in x["taar"].items()}
        out.setdefault(x.get("panel", "duniya"), []).append(one)
    held = (k.get("haath") or {}).get("par") if (k.get("haath") or {}).get("taraf") != "S" else None
    if held is not None and not any(x["naam"] == held for p in out.values() for x in p):
        raise DuniyaError(f"haath: it moves along {held!r}, which is not a thing here")
    return {p: vastu.things({"cheezein": xs}) for p, xs in out.items()}


def _clamp(spec: dict, v: float) -> float:
    return max(float(spec.get("min", -1e9)), min(float(spec.get("max", 1e9)), v))


def _taar_of(said: str, run: dict, lines: dict) -> list:
    if said in lines:
        return lines[said]
    if said in run["taar"]:
        return run["taar"][said]
    if said == "pal":
        return [[0.0, 0.0, 1.0], [max(1e-6, run["T"]), max(1e-6, run["T"]), 1.0]]
    if naam_of(said) <= set(run["ant"]) - set(run["taar"]) - {"t"}:      # what stands still: a ball thrown straight up keeps its place along
        c = _num(said, run["ant"])
        return [[0.0, c, 0.0], [max(1e-6, run["T"]), c, 0.0]]
    raise DuniyaError(f"taar: {said!r} is neither a graph of this step (rekhaen) nor a changing thing (halat)")


# ---- the page ---------------------------------------------------------------------------------------------------------------
def engine_js() -> str:
    """The cards' drawing, taken from the film's player as it stands: one drawing, not two."""
    text = PLAYER.read_text(encoding="utf-8")

    def cut(start, end):
        a = text.index(start)
        return text[a:text.index(end, a)]
    return ("let wsvg = null;\nfunction sv(t, a, p) { const e = document.createElementNS('http://www.w3.org/2000/svg', t); for (const k in a) "
            "e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; }\n" + cut("function mixHex(", "function colKey(")
            + cut("const TOK=/", "let TH=null;") + cut("function thPaint(", "// one picture of a thing standing open")
            + cut("function thShade(", "function thingsBuild(") + f"const COMMON = {json.dumps(vastu.COMMON)};\n")


def page(forms: list, out: Path, *, n: int = 16, seed: int = 1, kicker: str = "") -> dict:
    """The playable page of one or more worlds: every situation in it solved and checked beforehand, every run made live."""
    from . import khel_chunav
    pack, report = [], []
    for d in forms:
        found = problems(d)
        if found:
            raise DuniyaError(f"{d.get('id')}: " + "; ".join(found[:6]))
        steps = []
        for k in d["kadam"]:
            how = khel_chunav if "chunav" in k else sys.modules[__name__]
            got = how.sthitiyan(d, k, n, seed)
            played = how.khiladi(d, k, got["list"])
            found = how.khiladi_problems(played)
            if found:
                raise DuniyaError(f"{d['id']}/{k['id']}: " + "; ".join(found) + f" (of {got['dekhe']} looked at: {got['roki']})")
            steps.append(got["list"])
            report.append({"id": f"{d['id']}/{k['id']}", **played, "dekhe": got["dekhe"], "roki": got["roki"]})
        pack.append({"form": d, "sthitiyan": steps})
    ids = {x["card"] for d in forms for k in d["kadam"] for x in k["cheezein"]}
    cards = vastu.cards_of(ids)
    if any("khulna" in c for c in cards.values()):
        raise DuniyaError("a picture that opens and closes is drawn by the film's player only")
    here = HERE / "khel"
    from . import aksar
    html = aksar.bharo((here / "khel_duniya.html").read_text(encoding="utf-8"))
    fill = {"/*__ENGINE__*/": engine_js(), "/*__JS__*/": (here / "khel_duniya.js").read_text(encoding="utf-8"),
            "/*__PACK__*/null": json.dumps({"duniya": pack, "cards": cards, "kicker": kicker}, ensure_ascii=False).replace("</", "<\\/")}
    for mark, said in fill.items():
        if html.count(mark) != 1:
            raise DuniyaError(f"the page has no place {mark}")
        html = html.replace(mark, said)
    out.write_text(html, encoding="utf-8")
    return {"kadam": report, "size": len(html)}
