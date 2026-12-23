"""Questions made from a shared model, with answers the model itself works out (register 2.4, 2.8, L.14: the game's what-if
rounds, the notes' "khud jaancho", the test, the tutor).

A question written by an AI has to be checked by someone who knows the answer. Here the answer comes first: the model is
run, and the question asks for what happened. Each question has one right option, and every wrong option is wrong by the
same run, not by opinion:

- ``agar``: a machine is stopped or a thing is missing: what piles up in front of it, and whether another step can go on.
  "Can go on" is asked of a long run (``chalta``): a step that only empties what was there at the start and then stands
  still has stopped, as in a cell (complex III blocked: NADH still fills the last UQ, then complex I stands still too);
- ``banna``: which machine makes a thing that only one step makes;
- ``raasta``: the road the electrons (or whatever is handed on) take, against the same stops in a wrong order;
- ``ginti``: a number the book states, against the model's and the book's other numbers.

``jaancho`` asks the model each question again and says which are not right: a question whose model has changed is caught.
No AI is asked.
"""
from __future__ import annotations

import hashlib
import re

from . import MAX_STEPS, _at, agar, chalao, kahan_se, naam, naap

OPTIONS = 4


def _short(model: dict, thing: str) -> str:
    """A thing's name for an option: its bracket stays only where two things would read the same without it."""
    full = naam(model, thing)
    bare = re.sub(r"\s*\([^)]*\)", "", full).strip()
    same = [t for t, v in model["cheezein"].items() if re.sub(r"\s*\([^)]*\)", "", str(v.get("naam"))).strip() == bare]
    return full if len(same) > 1 else bare


def _placed(model: dict, key: str) -> str:
    """A thing's name for an option, with its place when the model has it at more than one."""
    thing, place = _at(key)
    places = {_at(k)[1] for s in model["kadam"] for side in ("leta", "deta") for k in s.get(side) or {} if _at(k)[0] == thing}
    where = (model["jagahen"].get(place) or {}).get("naam") or place
    return _short(model, thing) + (f" ({where} mein)" if len(places) > 1 else "")


def _mix(options: list, key: str) -> list:
    """The options in an order of their own, the same every time (no question has its answer always first)."""
    return sorted(options, key=lambda o: hashlib.sha256(f"{key}|{o}".encode()).hexdigest())


def _one(kism: str, key: str, ask: str, right: str, wrong: list, why: str, **more) -> dict | None:
    wrong = [w for w in dict.fromkeys(wrong) if w != right][:OPTIONS - 1]
    if len(wrong) < 2:
        return None
    options = _mix([right, *wrong], key)
    return dict({"id": f"{kism}.{key}", "kism": kism, "sawaal": ask, "options": options, "sahi": options.index(right), "kyun": why}, **more)


def _step_name(model: dict, sid: str) -> str:
    return next((str(s.get("naam") or s["id"]) for s in model["kadam"] if s["id"] == sid), sid)


def _states(model: dict) -> set:
    """What the process itself makes and uses again (a carrier, the protons that go round): not its fuel."""
    made = {_at(k)[0] for s in model["kadam"] for k in s.get("deta") or {}}
    used = {_at(k)[0] for s in model["kadam"] for k in s.get("leta") or {}}
    return made & used


def chalta(model: dict, *, band=(), bina=()) -> dict:
    """{step: whether it keeps going} when a machine is stopped or a thing is missing. The run is made twice, the second
    time with twice the fuel: a step that keeps going happens more often then; one that stands still does not."""
    states, runs = _states(model), []
    for times in (6, 12):
        start = {k: n * (1 if _at(k)[0] in states else times) for k, n in (model.get("shuru") or {}).items()}
        done = [g["kadam"] for g in chalao(model, start, band=band, bina=bina, limit=20 * MAX_STEPS)["ghatna"]]
        runs.append({s["id"]: done.count(s["id"]) for s in model["kadam"]})
    return {sid: runs[1][sid] > runs[0][sid] for sid in runs[0]}


GOES, STOPS = "Haan, chalta rahega", "Nahi, thodi der mein ruk jaayega"


def banao(model: dict) -> list:
    """Every question a model can answer, each with its one right option."""
    out = []
    for i, q in enumerate(model.get("agar") or [], 1):
        band, bina = q.get("band") or [], q.get("bina") or []
        got, whole, more = agar(model, band=band, bina=bina), chalao(model)["hai"], {"band": band, "bina": bina}
        own = [s for s in model["kadam"] if s.get("kaun") in band or {_at(k)[0] for k in s.get("leta") or {}} & set(bina)]
        waits = [k for s in own for k in s.get("leta") or {} if k in got["jama"]]
        if waits:
            best = max(waits, key=lambda k: got["jama"][k] / (whole.get(k, 0) + 1))
            more_of = {_at(k)[0] for k in got["jama"]}
            out.append(_one("agar-jama", str(i), f"{q['sawaal']} Uske saamne kya jama hota jaata hai?", _placed(model, best),
                            [_placed(model, k) for k in got["kam"] if _at(k)[0] not in more_of], q["kyun"], **more))
        keeps, mine = chalta(model, band=band, bina=bina), {s["id"] for s in own}
        for goes, answer in ((False, STOPS), (True, GOES)):
            step = next((s for s in model["kadam"] if s["id"] not in mine and keeps[s["id"]] is goes), None)
            if step:
                out.append({"id": f"agar-chalega.{i}.{step['id']}", "kism": "agar-chalega", "options": [GOES, STOPS], "sahi": [GOES, STOPS].index(answer),
                            "sawaal": f"{q['sawaal']} \"{_step_name(model, step['id'])}\" wala kadam chalta rahega?", "kyun": q["kyun"], **more})
    started = {_at(k)[0] for k in model.get("shuru") or {}}
    machines = list(dict.fromkeys(s["kaun"] for s in model["kadam"] if s.get("kaun")))
    for thing in dict.fromkeys(_at(k)[0] for s in model["kadam"] for k in s.get("deta") or {}):
        made = kahan_se(model, thing)
        if len({m for _, m in made}) == 1 and made[0][1] and thing not in started and model["cheezein"][thing].get("sutra"):
            step = next(s for s in model["kadam"] if s["id"] == made[0][0])
            out.append(_one("banna", thing, f"{_short(model, thing)} kahan banta hai?", _short(model, made[0][1]),
                            [_short(model, m) for m in machines if m != made[0][1]], str(step.get("kehna") or ""), cheez=thing))
    for road in raaste(model):
        names = [re.sub(r"\s*\([^)]*\)", "", naam(model, t)).strip() for t in road]
        if len(names) < 4 or len(set(names)) < len(names):
            continue
        wrong = [names[:1] + names[2:3] + names[1:2] + names[3:], names[::-1], names[:-2] + names[-1:] + names[-2:-1]]
        out.append(_one("raasta", road[0], f"{names[0]} se {names[-1]} tak electron ka sahi raasta kaunsa hai?", " → ".join(names),
                        [" → ".join(w) for w in wrong], "Har agla carrier electron ko pichhle se zyada zor se kheenchta hai.", cheez=road[0]))
    facts = [f for f in model.get("kitab") or [] if isinstance(f.get("kitna"), (int, float))]
    for i, f in enumerate(facts, 1):
        near = [x["kitna"] for x in facts] + [naap(model, f), f["kitna"] + 1, f["kitna"] - 1, f["kitna"] * 2]
        near = [n for n in near if n != f["kitna"] and n > 0]
        step = next((s for s in model["kadam"] if s["id"] == f.get("kadam")), {})
        out.append(_one("ginti", str(i), f"Exam mein kitna likhoge: {f['kya']}?", f"{f['kitna']:g}", [f"{n:g}" for n in near],
                        str(f.get("farak") or step.get("kehna") or ""), kahan=f.get("kahan")))
    return [q for q in out if q]


def raaste(model: dict) -> list:
    """Every road along the steps' own hand-overs, from each thing that starts one: [[thing, thing, ...], ...]."""
    hands = {}
    for s in model["kadam"]:
        e = s.get("electron")
        if e:
            hands.setdefault(e["se"], e["ko"])
    roads = []
    for start in hands:
        if start in hands.values():
            continue
        road = [start]
        while road[-1] in hands and hands[road[-1]] not in road:
            road.append(hands[road[-1]])
        roads.append(road)
    return roads


def jaancho(model: dict, questions: list) -> list:
    """The questions the model does not answer as they are written: [message]."""
    now = {q["id"]: q for q in banao(model)}
    out = []
    for q in questions:
        mine = now.get(q.get("id"))
        if mine is None:
            out.append(f"{q.get('id')}: the model no longer asks this")
        elif q["options"][q["sahi"]] != mine["options"][mine["sahi"]]:
            out.append(f"{q['id']}: its answer is {q['options'][q['sahi']]!r}; the model says {mine['options'][mine['sahi']]!r}")
    return out


def likha(model: dict) -> str:
    """The questions as lines for a maker of a game or of notes: the right option first, then the wrong ones, and why."""
    return "\n".join(f"- {q['sawaal']} SAHI: {q['options'][q['sahi']]}. GALAT: "
                     + "; ".join(o for i, o in enumerate(q["options"]) if i != q["sahi"]) + f". KYUN: {q['kyun']}" for q in banao(model))
