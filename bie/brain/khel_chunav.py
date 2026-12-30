"""The other thing a hand can do to a world: say how it is, by choosing, and let it run so (``chunav``, a step of ``bie.duniya/1``).

Why (29 December 2026). In the game where the world answers the child's hand sets one number. Of the 27 games the form of one heading
asked for, nine wanted something else: put a sign on each thing ("the acceleration is minus"), say which law holds, join the two parts
of a way. BIE's older games have moves for that, and there the answer is marked right or wrong by a key. The form had asked for more in
every one of the nine: "he puts plus on a, and the ball goes faster and faster into the sky". That is this step. Some of the world's own
numbers are given as choices; the child chooses each, presses Run, and THE WORLD AS HE SAID IT IS runs beside the true one, faint. He
sees what his words mean.

Nothing is marked by a key: the right choice is the option that gives the world the number it has in this situation. A wrong idea is, as
everywhere here, the same world with one thing changed. Code proves before a child sees it: one option and only one is true; every
single wrong choice is SEEN to go another way (a choice that changes nothing on the screen teaches nothing); a choice that two wrong ideas
make alike is laid to neither; and the same choice is not right in every situation, so that it is thought each time and not remembered. The browser runs the
same worlds by the same steps (``khel/khel_duniya.js``). Nothing here knows a subject.
"""
from __future__ import annotations

import itertools
import random

from . import khel_duniya as kd
from . import vastu

DIKHE = 0.06                                        # two runs that differ by less than this share of what they show look alike
PAL = (0.25, 0.5, 0.75, 1.0)
KAM = 4                                             # new situations at least
STEP = {"id": str, "maan?": dict, "theek?": [object], "chunav": [{"naam": str, "kya": kd._BAAT, "vikalp": [{"maan": object, "kahe": kd._BAAT}]}], "kahe": kd._BAAT,
        "jaankari?": [kd._CHIP], "cheezein": [kd._THING], "khidki?": {"*": [float]}, "peeche?": {"*": [dict]}, "soch?": [{"id": str, "jab?": object, "badlo": dict, "kahe": kd._BAAT}],
        "alag": kd._BAAT, "jeet": kd._BAAT, "madad": [kd._BAAT]}


def mol(d: dict, k: dict, maan: dict) -> list:
    """The number behind every option, for each choice."""
    env = kd._bare(d, maan)
    return [[kd._num(o["maan"], env) for o in c["vikalp"]] for c in k["chunav"]]


def _same(a: float, b: float) -> bool:
    return abs(a - b) <= 1e-9 * (1 + abs(a))


def sahi(d: dict, k: dict, maan: dict) -> list:
    """The true option of each choice: the one with the number this world has."""
    out = []
    for c, values in zip(k["chunav"], mol(d, k, maan)):
        at = [i for i, v in enumerate(values) if _same(v, maan[c["naam"]])]
        if len(at) != 1:
            raise kd.DuniyaError(f"{c['naam']} is {maan[c['naam']]:g} here, and {'no option says so' if not at else 'more than one option says so'}")
        out.append(at[0])
    return out


def chuna(d: dict, k: dict, maan: dict, pick: list) -> dict:
    """The world's numbers as the child has said them."""
    return dict(maan, **{c["naam"]: values[i] for c, values, i in zip(k["chunav"], mol(d, k, maan), pick)})


def akele(ideas: dict) -> dict:
    """The ideas a choice can be known by: when two choose alike here, neither is held against him."""
    said = list(ideas.values())
    return {n: v for n, v in ideas.items() if said.count(v) == 1}


def soch_ke(d: dict, k: dict, maan: dict, true: list) -> dict:
    """What each wrong idea chooses: {idea: its options}; an idea that is no choice here, or the true one, is left out."""
    out, values = {}, mol(d, k, maan)
    for s in k.get("soch") or []:
        if not kd._num(s.get("jab", 1), kd._bare(d, maan)):
            continue
        said, pick = kd.soch_mein(d, maan, s), list(true)
        for i, c in enumerate(k["chunav"]):
            if c["naam"] in s["badlo"]:
                pick[i] = next((j for j, v in enumerate(values[i]) if _same(v, said[c["naam"]])), None)
        if None not in pick and pick != true:
            out[s["id"]] = pick
    return out


def chhupa(d: dict, k: dict, maan: dict, true: list) -> list:
    """The things that would show, before he has chosen, what is to be chosen (an arrow that points the true way): they wait."""
    def start(pick):
        there = chuna(d, k, maan, pick)
        run = kd.chalao(d, there)
        env = dict(kd.pal(d, run, 0.0), s=0.0, chala=0.0, pakka=0.0)
        return {n: (repr(x["maan"]), x["x"], x["y"]) for world in kd.manch(d, k, there, env, run).values() for n, x in world.items()}
    asked = {c["naam"] for c in k["chunav"]}
    for _ in d.get("hisaab") or {}:
        asked |= {n for n, v in d["hisaab"].items() if kd.naam_of(v) & asked}
    first, out, lib = start(true), set(), vastu.cards()
    for x in k["cheezein"]:                      # "a = 0" before he has said what a is would be an answer too
        num = {n for n, spec in vastu.properties(lib.get(x["card"]) or {}).items() if spec["type"] == "number"}
        if any(kd.naam_of(v) & asked for n, v in x["maan"].items() if n in num and isinstance(v, str)):
            out.add(x["naam"])
    for i, c in enumerate(k["chunav"]):
        for j in range(len(c["vikalp"])):
            if j != true[i]:
                other = start([*true[:i], j, *true[i + 1:]])
                out |= {n for n in first if first[n] != other[n]}
    return [x["naam"] for x in k["cheezein"] if x["naam"] in out]


def _dikha(d: dict, k: dict, maan: dict, run: dict, T: float) -> dict:
    """What the screen shows of a run at a few moments of the longer of two: {(thing, number): [values]}."""
    out: dict = {}
    for u in PAL:
        t = min(u * T, run["T"])
        env = dict(kd.pal(d, run, t), s=t / run["T"] if run["T"] else 1.0, chala=1.0, pakka=float(u == 1))
        for world in kd.manch(d, k, maan, env, run).values():
            for naam, x in world.items():
                shown = float(x["maan"].get("dikhe", 1) or 0)
                for n, v in x["maan"].items():
                    if isinstance(v, (int, float)) and not isinstance(v, bool):
                        out.setdefault((naam, n), []).append(float(v) if shown or n == "dikhe" else 0.0)
    return out


def alag_dikhe(d: dict, k: dict, a: dict, b: dict) -> bool:
    """Whether two worlds (their numbers) are seen to go differently."""
    ra, rb = kd.chalao(d, a), kd.chalao(d, b)
    T = max(ra["T"], rb["T"])
    A, B = _dikha(d, k, a, ra, T), _dikha(d, k, b, rb, T)
    for key, xs in A.items():
        ys = B.get(key) or [0.0] * len(xs)
        most = max(map(abs, [*xs, *ys]), default=0)
        if most and max(abs(x - y) for x, y in zip(xs, ys)) > DIKHE * most:
            return True
    return False


def sthiti_problems(d: dict, k: dict, maan: dict) -> list:
    """Why this situation is not given to a child; [] when it may be."""
    env = kd._bare(d, maan)
    out = [f"{x} does not hold" for x in [*(d.get("theek") or []), *(k.get("theek") or [])] if not kd._num(x, env)]
    if out:
        return out
    try:
        true = sahi(d, k, maan)
    except kd.DuniyaError as e:
        return [str(e)]
    ideas = soch_ke(d, k, maan, true)
    for i, c in enumerate(k["chunav"]):
        for j, o in enumerate(c["vikalp"]):
            pick = [*true[:i], j, *true[i + 1:]]
            if j != true[i] and not alag_dikhe(d, k, chuna(d, k, maan, pick), maan):
                out.append(f"choosing {o['kahe']['en']!r} for {c['naam']} goes on the screen as the true one does: nothing is learnt from it")
    return out or bheed(d, k, maan, [true, *ideas.values()])


def bheed(d: dict, k: dict, maan: dict, picks: list) -> list:
    """The words of the screen that stand on each other or are cut by its edge, before a run and after the true one and each idea's."""
    out = []
    for n, pick in enumerate(picks):
        there = chuna(d, k, maan, pick)
        run = kd.chalao(d, there)
        for done in ((0.0, 1.0) if not n else (1.0,)):
            for panel, world in kd.manch(d, k, there, dict(kd.pal(d, run, done * run["T"]), s=done, chala=done, pakka=done), run).items():
                out += [f"on the screen {a.split(':')[0]}'s words stand on {b.split(':')[0]}'s" for a, b in vastu.crowded(world)]
                out += [f"{x} is off its line and is not seen: the line begins before it and ends after it" for x in kd.gayab(world)] if not n else []      # a world of his own may run off the line; the true one stays
                x, y, w, h = (k.get("khidki") or {}).get(panel) or (0, 0, 100, vastu.HIGH)
                out += [f"{b[0]}'s word is cut by the edge of {panel}" for b in vastu.boxes(world) if b[1] and (b[2] < x or b[4] > x + w or b[3] < y or b[5] > y + h)]
    return sorted(set(out))


def sthitiyan(d: dict, k: dict, n: int = 12, seed: int = 1, tries: int = 0) -> dict:
    """New situations, each checked: {"list": [{"maan", "sahi", "soch", "kram"}], "dekhe", "roki"}. Each next one has, where it can, another
    true choice than the last; ``kram`` is the order its options stand in, new each time."""
    rng, found, roki, looked, used = random.Random(f"{d['id']}/{k['id']}/{seed}"), [], {}, 0, set()
    specs, fixed = kd.ank_of(d, k)
    free = [m for m in specs if m not in fixed and len(kd._values(specs[m])) > 1]

    def take(given):
        maan = kd.maan_of(d, k, given)
        why = sthiti_problems(d, k, maan)
        for w in why:
            roki[w] = roki.get(w, 0) + 1
        if not why:
            true = sahi(d, k, maan)
            found.append({"maan": maan, "sahi": true, "soch": akele(soch_ke(d, k, maan, true)), "chhupa": chhupa(d, k, maan, true), "kram": [rng.sample(range(len(c["vikalp"])), len(c["vikalp"])) for c in k["chunav"]]})
    take({})
    while len(found) < 3 * n and looked < (tries or 12 * n) and free:
        looked += 1
        given = {m: rng.choice(kd._values(specs[m])) for m in free}
        key = tuple(sorted(given.items()))
        if key not in used:
            used.add(key)
            take(given)
    line, rest, met = found[:1], found[1:], {}
    if line:
        met[tuple(line[0]["sahi"])] = 1
    while rest and len(line) < n:
        best = min(rest, key=lambda q: (q["sahi"] == line[-1]["sahi"], met.get(tuple(q["sahi"]), 0)))
        rest.remove(best)
        line.append(best)
        met[tuple(best["sahi"])] = met.get(tuple(best["sahi"]), 0) + 1
    return {"list": line, "dekhe": looked + 1, "roki": roki}


def khiladi(d: dict, k: dict, pool: list) -> dict:
    """What each kind of player wins: ``andha`` one who chooses blindly, ``yaad`` one who gives the same choice every time, ``jagah`` one
    who taps the same places, ``soch`` each wrong idea, ``sahi`` the right thought."""
    n, many = max(1, len(pool)), 1
    for c in k["chunav"]:
        many *= len(c["vikalp"])
    every = list(itertools.product(*[range(len(c["vikalp"])) for c in k["chunav"]]))
    same = max((sum(list(v) == q["sahi"] for q in pool) for v in every), default=0) / n
    place = max((sum([o[i] for o, i in zip(q["kram"], v)] == q["sahi"] for q in pool) for v in every), default=0) / n
    ideas = {s["id"]: {"aaya": sum(s["id"] in q["soch"] for q in pool), "jeeta": sum(q["soch"].get(s["id"]) == q["sahi"] for q in pool)} for s in k.get("soch") or []}
    told = [m for m, spec in kd.ank_of(d, k)[0].items() if len(kd._values(spec)) > 1 and m not in {c["naam"] for c in k["chunav"]}]
    copied = {c["naam"]: next((m for m in told if pool and all(_same(q["maan"][m], q["maan"][c["naam"]]) for q in pool)), None) for c in k["chunav"]}      # he is shown "regeneration: shut" and is to say "it is not made again": he turns the words round and thinks nothing
    return {"sthitiyan": len(pool), "nakal": {c: m for c, m in copied.items() if m}, "andha": 1 / many, "yaad": same, "jagah": place, "soch": ideas, "sahi": 1.0 if pool else 0.0}


def khiladi_problems(r: dict) -> list:
    """Why a step is no test of a thought; [] when it is one."""
    out = []
    if r["sthitiyan"] < KAM:
        out.append(f"only {r['sthitiyan']} situations may be given; at least {KAM} are needed: give the world's numbers badle")
    if r["andha"] > 0.34:
        out.append(f"a blind choice wins {r['andha']:.0%}: give more options, or one more choice")
    if r["sthitiyan"] >= KAM and r["yaad"] > 0.7:
        out.append(f"the same choice is right in {r['yaad']:.0%} of the situations, so it is remembered and not thought: let a number with badle change which one is true (for a sign: which way is plus)")
    out += [f"what he is to say of {c} is the number he is shown as {m}: he copies it. Let it follow from more than that one number, or ask for what comes of it" for c, m in (r.get("nakal") or {}).items()]
    out += [f"the wrong idea {n} is met in no situation" for n, x in r["soch"].items() if not x["aaya"]]
    return out


def problems(d: dict, k: dict, where: str, reads, ended: tuple) -> list:
    """What is wrong with the choices themselves, before anything is run. ``reads``: tells a number that is not there."""
    out, seen = [], set()
    for c in k["chunav"]:
        w = f"{where}: chunav {c['naam']}"
        if c["naam"] not in d["maan"]:
            out.append(f"{w}: it is a number of the world: give it in maan with its true first value")
        if c["naam"] in seen:
            out.append(f"{w}: it is chosen twice")
        seen.add(c["naam"])
        if not 2 <= len(c["vikalp"]) <= 5:
            out.append(f"{w}: two to five options")
        for i, o in enumerate(c["vikalp"], 1):
            reads(o["maan"], f"{w}: option {i}")
            out += kd._holes(o["kahe"], reads, f"{w}: option {i}: kahe", ended)
        out += kd._holes(c["kya"], reads, f"{w}: kya", ended)
    if len(k["chunav"]) > 4:
        out.append(f"{where}: chunav: four choices at most stand on a phone")
    for s in k.get("soch") or []:
        lost = sorted(set(s["badlo"]) - seen)
        if lost:
            out.append(f"{where}: soch {s['id']}: badlo {', '.join(lost)}: a wrong idea here is a choice: change only what is chosen ({', '.join(sorted(seen))})")
    out += kd._holes(k["alag"], reads, f"{where}: alag", ended)
    for who, text in [("kahe", k["kahe"]), *[(f"jaankari {i}", x) for i, x in enumerate(k.get("jaankari") or [], 1)]]:
        told, todo = set(), [m.group(1) for q in ("en", "hi") for m in vastu.HOLE.finditer(text[q])] + [text.get("jab", 0)]
        while todo:
            for n in kd.naam_of(todo.pop()) - told:
                told.add(n)
                todo.append((d.get("hisaab") or {}).get(n, 0))
        if told & seen:
            out.append(f"{where}: {who} says {', '.join(sorted(told & seen))}, which he is to choose")
    return out
