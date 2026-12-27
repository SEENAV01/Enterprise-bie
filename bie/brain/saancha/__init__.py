"""Saancha: one checked model of a process, for film, game, notes and tutor (register 2.2; Navin, 23 December 2026, 23:09:
"Film, Game, Living Book aur Tutor se pehle shared scientific model aur common IDs ka foundation").

Until now each output worked out for itself what happens in a process: the film from its chhaya's words, the game from its
form, the notes from the book's text; each could be wrong in its own way, and only words were there to compare. A saancha
holds the process once, as data:

- ``cheezein``: the things, by the ids every output uses (``pehchaan``), with a formula and a charge where they have one;
- ``jagahen``: the places, and what stands between them;
- ``kadam``: the steps. Each is done by a machine (or by itself) and says what it takes and gives, how many and where:
  ``{"anu.nadh@koshika.matrix": 1}``. A thing on both sides at another place is carried across;
- ``nateeja``: what the process has made when it ends, and where (``["anu.atp@koshika.matrix", ...]``), written from the book and
  not from the steps: a product sent to the wrong side keeps every atom, and only this sees it.

From that data code answers what each output asks, and nobody has to write it twice:

- ``jaanch``: is it true? every step keeps its atoms and its charge, every carrier that is emptied is filled again,
  nothing comes from nowhere, and the model agrees with the numbers the book states (``kitab``);
- ``chalao``: what happens, step by step, from a start (a film's events, a game's rounds);
- ``agar``: what if: a machine blocked, a thing missing; what stops, and what piles up (the tutor's and the game's "agar
  complex III ruk jaaye?");
- ``kahan_se`` and ``kahan_jaata``: where a thing came from and where it goes (rule E4, the film's corner);
- ``milao``: does a line's hisaab (what was before, what is after) agree with the step it shows? The film's own lines, a
  game's round and a note's numbers are held to the one model.

It is a net of steps over counted things, so it is not only biology: money that goes round, water that turns to vapour and
back, a circuit. The first model is NCERT 12.4.2's, ``shwasan_ets.json``. No AI is asked.
"""
from __future__ import annotations

import json
from collections import Counter
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCHEMA = "bie.saancha/1"
MAX_STEPS = 2000


@lru_cache(maxsize=16)
def lao(name: str) -> dict:
    """The model of that name (``shwasan_ets``)."""
    model = json.loads((HERE / f"{name}.json").read_text(encoding="utf-8"))
    if model.get("schema") != SCHEMA:
        raise ValueError(f"{name}: not a {SCHEMA}")
    return model


def sab() -> list:
    return sorted(p.stem for p in HERE.glob("*.json"))


def _at(key: str) -> tuple:
    """("anu.nadh", "koshika.matrix") of "anu.nadh@koshika.matrix"."""
    thing, _, place = str(key).partition("@")
    return thing, place


def _sum(model: dict, side: dict) -> tuple:
    """(atoms, charge) of one side of a step; a thing with no formula (a protein's own body) counts only its charge."""
    from .. import hisaab
    atoms, charge = Counter(), 0
    for key, n in side.items():
        thing = model["cheezein"][_at(key)[0]]
        if thing.get("sutra"):
            for element, k in hisaab.atoms(thing["sutra"]).items():
                atoms[element] += k * n
        charge += int(thing.get("charge") or 0) * n
    return +atoms, charge


def bana(model: dict, run: dict | None = None) -> set:
    """What a run leaves more of than it began with, as thing@place."""
    start, run = model.get("shuru") or {}, run or chalao(model)
    return {k for k, n in run["hai"].items() if n > start.get(k, 0)}


def kaun_problems(model: dict) -> list:
    """Is each step done by the one that does it? Atoms and charge cannot say (GPT-6.3 Astra's third task, 27 December 2026: 6 of
    8 wrong actors passed). Three things can: a thing the model counts acts only in a step it is in; a machine the model names
    works somewhere (give its step to another and it stands idle); what has no formula keeps its number through a step."""
    out, things = [], model.get("cheezein") or {}
    steps = model.get("kadam") or []
    counted = {_at(k)[0] for k in model.get("shuru") or {}} | {_at(k)[0] for s in steps for side in ("leta", "deta") for k in s.get(side) or {}}
    for step in steps:
        a, b = _totals(step.get("leta") or {}), _totals(step.get("deta") or {})
        who = step.get("kaun")
        if who in counted and who not in a and who not in b:
            out.append(f"{step.get('id')}: {naam(model, who)} does it, and is not in it")
        out += [f"{step.get('id')}: {naam(model, t)}: {a[t]} go in and {b[t]} come out" for t in a if t in b and a[t] != b[t]
                and t in things and not things[t].get("sutra") and not things[t].get("charge")]
    busy = counted | {s.get("kaun") for s in steps}
    idle = [naam(model, t) for t in things if t not in busy]
    if idle:
        out.append(f"{', '.join(idle)}: in the model, and no step is done by it or has it")
    return out


def nateeja_problems(model: dict) -> list:
    """Does the run end where the book says, and is each solution as neutral as it began (``neutral`` on a place)?"""
    out, run, said = [], chalao(model), set(model.get("nateeja") or [])
    if not said:
        return ["nateeja is missing: what the process has made when it ends, and where, from the book"]
    made = bana(model, run)
    out += [f"nateeja: {naam(model, k)} at {_at(k)[1]} is not made" for k in sorted(said - made)]
    out += [f"nateeja: {naam(model, k)} is left at {_at(k)[1]}, and the book does not say so" for k in sorted(made - said)]
    for place, one in (model.get("jagahen") or {}).items():
        if one.get("neutral"):
            net = sum((n - (model.get("shuru") or {}).get(k, 0)) * int((model["cheezein"].get(_at(k)[0]) or {}).get("charge") or 0)
                      for k, n in {**{k: 0 for k in model.get("shuru") or {}}, **run["hai"]}.items() if _at(k)[1] == place)
            if net:
                out.append(f"{one.get('naam') or place}: a solution stays neutral, and its charge changes by {net:+d}")
    return out


def jaanch(model: dict) -> list:
    """What is wrong with a model, [] when it holds."""
    out, things, places = [], model.get("cheezein") or {}, model.get("jagahen") or {}
    made, taken = set(), set()
    for step in model.get("kadam") or []:
        sid = step.get("id")
        sides = [step.get("leta") or {}, step.get("deta") or {}]
        unknown = [k for side in sides for k in side if _at(k)[0] not in things or _at(k)[1] not in places]
        if unknown:
            out.append(f"{sid}: {', '.join(unknown)} is not a thing at a place of this model")
            continue
        if any(not isinstance(n, int) or n < 1 for side in sides for n in side.values()):
            out.append(f"{sid}: every count is a whole number")
            continue
        if step.get("kaun") and step["kaun"] not in things:
            out.append(f"{sid}: its machine {step['kaun']!r} is not a thing of this model")
        (a, qa), (b, qb) = _sum(model, sides[0]), _sum(model, sides[1])
        if a != b:
            out.append(f"{sid}: atoms are not kept: " + ", ".join(
                f"{e} {a.get(e, 0)} → {b.get(e, 0)}" for e in sorted(a | b) if a.get(e, 0) != b.get(e, 0)))
        if qa != qb:
            out.append(f"{sid}: charge is not kept: {qa:+d} → {qb:+d}")
        e = step.get("electron") or {}
        if e:
            for role, side in (("se", sides[0]), ("ko", sides[1])):
                here = sum(n for k, n in side.items() if _at(k)[0] == e.get(role))
                if role == "ko" and not here:            # what takes the electrons in and is used up by it (O₂)
                    here = sum(n for k, n in sides[0].items() if _at(k)[0] == e.get(role))
                holds = int((things.get(e.get(role)) or {}).get("electron") or 0)
                if not here or (holds and holds * here != e.get("n")):
                    out.append(f"{sid}: {e.get('n')} electrons {'from' if role == 'se' else 'to'} {e.get(role)}, which "
                               f"carries {holds} each and is here {here} times")
        taken |= {k for k in sides[0] if k not in sides[1]}
        made |= {k for k in sides[1] if k not in sides[0]}
    start = set(model.get("shuru") or {})
    lost = sorted(k for k in taken - made - start if not (things.get(_at(k)[0]) or {}).get("bhandaar"))
    if lost:
        out.append(f"nothing makes {', '.join(lost)} and it is not there at the start")
    quiet = sorted({_at(k)[0] for k in start if _at(k)[0] in things and not things[_at(k)[0]].get("aaya")
                    and any(k in (s.get("leta") or {}) for s in model.get("kadam") or [])})
    if quiet:
        out.append(f"{', '.join(naam(model, t) for t in quiet)}: used from the start, and nothing says where it came from (aaya)")
    dead = sorted(k for k, n in Counter(s.get("id") for s in model.get("kadam") or []).items() if n > 1)
    if dead:
        out.append(f"two steps are called {', '.join(dead)}")
    if not any("is not a thing at a place" in x for x in out):
        out += kaun_problems(model) + nateeja_problems(model)
    for q in model.get("agar") or []:
        odd = [x for x in [*(q.get("band") or []), *(q.get("bina") or [])] if x not in things]
        if odd or not q.get("sawaal"):
            out.append(f"what-if {q.get('sawaal')!r}: {', '.join(odd) or 'no question'} is not of this model")
        elif not agar(model, band=q.get("band") or (), bina=q.get("bina") or ())["ruke"]:
            out.append(f"what-if {q['sawaal']!r}: nothing stops, so it asks nothing")
    for fact in model.get("kitab") or []:
        got = naap(model, fact)
        if got != fact.get("kitna") and not fact.get("farak"):
            out.append(f"the book says {fact.get('kya')}: {fact.get('kitna')}; the model gives {got}")
    return out


def _endless(model: dict, bina: set) -> set:
    return {k for k, v in (model.get("cheezein") or {}).items() if v.get("bhandaar") and k not in bina}


def agla(model: dict, here: dict, *, band=(), bina=()) -> dict | None:
    """The step that happens next where ``here`` ({"thing@place": n}) is what is where: the first of the model's order whose
    machine works and whose things are all there; None when nothing can happen. (``chalao.js`` is its twin for pages.)"""
    band, bina = set(band), set(bina)
    endless = _endless(model, bina)
    for step in model.get("kadam") or []:
        if step.get("kaun") in band or step["id"] in band:
            continue
        if all(_at(k)[0] in endless or here.get(k, 0) >= n for k, n in (step.get("leta") or {}).items()):
            return step
    return None


def chalao(model: dict, start: dict | None = None, *, band=(), bina=(), limit: int = MAX_STEPS) -> dict:
    """The process run from ``start`` ({"thing@place": n}, else the model's own): each step that can happen happens, in the
    model's order, till none can. ``band``: machines that do not work; ``bina``: things that are not there. Returns
    {"ghatna": [{"kadam", "leta", "deta"}], "hai": what is where at the end, "ruke": the steps that never happened}."""
    bina = set(bina)
    here = Counter({k: n for k, n in (start if start is not None else model.get("shuru") or {}).items() if _at(k)[0] not in bina})
    endless, done = _endless(model, bina), []
    while len(done) < limit:
        step = agla(model, here, band=band, bina=bina)
        if step is None:
            break
        takes, gives = step.get("leta") or {}, step.get("deta") or {}
        for k, n in takes.items():
            here[k] -= 0 if _at(k)[0] in endless else n
        for k, n in gives.items():
            here[k] += n
        done.append({"kadam": step["id"], "leta": dict(takes), "deta": dict(gives)})
    happened = {g["kadam"] for g in done}
    return {"ghatna": done, "hai": {k: n for k, n in here.items() if n > 0},
            "ruke": [s["id"] for s in model.get("kadam") or [] if s["id"] not in happened]}


def naap(model: dict, fact: dict):
    """A number the book states, worked out by the model: how many of ``cheez`` (at a place) the run from ``shuru`` makes
    for each of ``har``; ``kadam`` counts only what that step carries or makes."""
    if fact.get("kadam"):
        step = next((s for s in model["kadam"] if s["id"] == fact["kadam"]), {})
        return (step.get("deta") or {}).get(fact.get("cheez"), 0)
    run = chalao(model, fact.get("shuru"))
    before = (fact.get("shuru") or {}).get(fact.get("cheez"), 0)
    total = run["hai"].get(fact.get("cheez"), 0) - before
    per = fact.get("har") or 1
    return total // per if total % per == 0 else round(total / per, 2)


def agar(model: dict, *, band=(), bina=(), start: dict | None = None) -> dict:
    """What if a machine is blocked (``band``) or a thing is missing (``bina``): {"ruke": steps that stop only because of it,
    "jama": what piles up more than it did, "kam": what is no longer made}, each thing by "id@place"."""
    whole, now = chalao(model, start), chalao(model, start, band=band, bina=bina)
    more = {k: n - whole["hai"].get(k, 0) for k, n in now["hai"].items() if n > whole["hai"].get(k, 0)}
    less = {k: n - now["hai"].get(k, 0) for k, n in whole["hai"].items() if n > now["hai"].get(k, 0) and _at(k)[0] not in set(bina)}
    return {"ruke": [s for s in now["ruke"] if s not in whole["ruke"]], "jama": more, "kam": less}


def kahan_se(model: dict, thing: str) -> list:
    """The steps that give a thing, as [(step id, its machine)]; [] for what the process only starts with."""
    return [(s["id"], s.get("kaun") or "") for s in model.get("kadam") or []
            if any(_at(k)[0] == thing for k in s.get("deta") or {}) and not any(_at(k)[0] == thing for k in s.get("leta") or {})]


def kahan_jaata(model: dict, thing: str) -> list:
    """The steps that take a thing in, as [(step id, its machine)]."""
    return [(s["id"], s.get("kaun") or "") for s in model.get("kadam") or []
            if any(_at(k)[0] == thing for k in s.get("leta") or {}) and not any(_at(k)[0] == thing for k in s.get("deta") or {})]


def raasta(model: dict, thing: str = "kan.electron") -> list:
    """The road the electrons take, holder by holder, from the steps' own ``electron``: [[from, to], ...] in order."""
    return [[s["electron"]["se"], s["electron"]["ko"]] for s in model.get("kadam") or [] if s.get("electron")]


def naam(model: dict, thing: str) -> str:
    return str((model["cheezein"].get(_at(thing)[0]) or {}).get("naam") or _at(thing)[0])


def for_heading(heading: str) -> dict | None:
    """The model that teaches a heading ("12.4.2"), or None."""
    return next((m for m in map(lao, sab()) if str(heading or "").strip() in (m.get("heading") or [])), None)


def brief(model: dict) -> str:
    """The model in a few lines for a writer of BIE (the chhaya, a game, the notes): each step with its counts and places,
    and the book's numbers. A writer that starts from it has nothing about the process left to work out."""
    def side(d):
        return " + ".join(f"{n if n > 1 else ''} {naam(model, k)} ({(model['jagahen'].get(_at(k)[1]) or {}).get('naam') or _at(k)[1]})".strip()
                          for k, n in d.items())
    out = [f"{i}. {s.get('naam') or s['id']}" + (f" [{naam(model, s['kaun'])}]" if s.get("kaun") else "")
           + f": {side(s.get('leta') or {})} → {side(s.get('deta') or {})}" for i, s in enumerate(model.get("kadam") or [], 1)]
    out += [f"- {f['kya']}: kitab {f['kitna']}" + (f". {f['farak']}" if f.get("farak") else "") for f in model.get("kitab") or []]
    return "\n".join(out)


def _totals(side: dict) -> Counter:
    out = Counter()
    for key, n in side.items():
        out[_at(key)[0]] += n
    return out


def milao(model: dict, before: dict, after: dict) -> list:
    """What a hisaab ({name: count} before and after) gets wrong against the step of the model it shows; [] when it agrees or
    when it is about something the model does not hold. A step is the one that shares the most things with it, at least one
    on each side; things it leaves out are not a fault (a line may speak of a part of a step), a wrong count, a wrong
    direction and a thing the step never makes are."""
    from .. import pehchaan
    known = set(model["cheezein"])
    said = [{pehchaan.cid(str(k)): (k, n) for k, n in side.items() if pehchaan.cid(str(k)) in known} for side in (before, after)]
    if not said[0] or not said[1]:
        return []

    def net(step):
        a, b = _totals(step.get("leta") or {}), _totals(step.get("deta") or {})
        return {t: b[t] - a[t] for t in set(a) | set(b)}, a, b
    best = None
    for step in model.get("kadam") or []:
        change, a, b = net(step)
        ahead = sum(1 for t in said[0] if t in a) + sum(1 for t in said[1] if t in b)
        back = sum(1 for t in said[0] if t in b) + sum(1 for t in said[1] if t in a)
        for score, way in ((ahead, 1), (back, -1)):
            both = (any(t in (a if way > 0 else b) for t in said[0]) and any(t in (b if way > 0 else a) for t in said[1]))
            if both and (best is None or score > best[0]):
                best = (score, way, step, change, a, b)
    if best is None:
        return []
    _, way, step, change, a, b = best
    who = naam(model, step.get("kaun") or step["id"])
    if way < 0:
        return [f"{who}: the line shows it backwards; it takes {', '.join(naam(model, t) for t in said[1])} and gives "
                f"{', '.join(naam(model, t) for t in said[0])}"]
    out, pairs = [], []
    for side, real in ((said[0], a), (said[1], b)):
        for t, (name, n) in side.items():
            if t not in real:
                out.append(f"{who}: {name} is not {'taken' if real is a else 'made'} here")
            elif str(n).isdigit() and int(n) > 0:
                # a thing carried across as well as used (H⁺ at complex IV: 8 taken, 4 of them only pumped): a line may
                # speak of all of it or of what is really used
                other = (b if real is a else a).get(t, 0)
                pairs.append((name, int(n), real[t], [real[t]] + ([real[t] - other] if 0 < other < real[t] else [])))
    if pairs:
        base = max(pairs, key=lambda p: (len(p[3]) == 1, sum(1 for q in pairs if any(q[1] * p[2] == p[1] * r for r in q[3]))))
        out += [f"{who}: {name} {n} with {base[0]} {base[1]}; the model has {' or '.join(map(str, real))} with {base[2]}"
                for name, n, _, real in pairs if not any(n * base[2] == base[1] * r for r in real)]
    return out


def film_jaanch(chhaya: dict, heading: str = "") -> list:
    """Every line of a chhaya whose hisaab disagrees with its heading's model."""
    model = for_heading(heading or chhaya.get("heading") or "")
    if not model:
        return []
    from .. import molecule_hisaab
    out = []
    for row in chhaya.get("lines") or []:
        for change in molecule_hisaab.changes(row):
            if isinstance(change, dict):
                before, after = (molecule_hisaab.counts(change.get(k)) for k in ("pehle", "baad"))
                out += [f"line {row.get('n')}: {m}" for m in milao(model, before, after)]
    return out
