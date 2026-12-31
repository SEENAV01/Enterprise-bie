"""How much may leave, so that it goes on? (30 December 2026): the ask of a cycle that gives something away in every round.

Why. That a store stays as it is only while as much comes back as goes out is among the things learners get wrong most (they look at what is there, not at what comes and goes), and it stands in every
subject: seed corn, a shop's capital, the trioses of the Calvin cycle, a herd. BIE's own writer asked for it by himself at 11.7.2-k6 ("chhe triose mein se kitne wapas?"), Navin's list has it as
"na ghate, na badhe", and Astra's twenty-second task had built one such game with its rules inside.

The child says how many of what one round makes go out. The world runs with just that share, round after round: too many go, and the next round is smaller, till nothing is left; none goes, and what
is over fills the seats till it jams (or, where the place has no last seat, lies there in a growing heap while nobody outside has had anything of it); one number keeps it going and gives the most. Which one that is code works out from the slip (``ghatna._baant``), and then asks the diary: the ask is made only when that world is
still running at the end and each of the others has come to rest.

The step (``kism`` "barabar"): ``poochho``; ``vikalp``: the numbers; ``sahi``; ``kul``: how many a round makes; ``raah`` {number: {"run", "tak": till when it is shown, "round": [when each begins],
"hua": "chala" | "khatam" | "jam" | "dher", "bol": what came of it and why, "band": the part that stands idle from the start or ""}}; ``gino`` as in ``ghatna_jama``; ``ganit``: why just so many must go back, by the atoms, where the ledger knows them ("5 G3P mein 5 × 3 = 15 carbon hain,
aur 3 RuBP mein bhi 3 × 5 = 15")."""
from __future__ import annotations

from copy import deepcopy
from math import gcd

from . import anu_ginti
from .saancha import ghatna

ROUND = 6                                       # so many rounds of the one that goes on are shown
VIKALP = 7                                      # numbers to choose from, at the most


def _jagah(model: dict) -> dict | None:
    """The branch: {"key", "bahar": the part by which it leaves, "wapas": the part that takes it back into the round, "kul", "sahi", "lauta": what comes of what goes back, "kitna": how many of that,
    "pehla": who begins the next round with it}. None when there is not just one such place."""
    turns, found = ghatna._baant(deepcopy(model["hisse"])), []
    part, used = {h["id"]: h for h in model["hisse"]}, {k for h in model["hisse"] for k in h["leta"]}
    for h in model["hisse"]:
        for key, others in (h.get("baant") or {}).items():
            back = [g for g in others if set(part[g]["deta"]) & used]
            if len(others) != 1 or len(back) != 1 or set(h["deta"]) & used:
                continue
            g, out = part[back[0]], turns[h["id"]] * h["leta"][key]
            on = [k for k in g["deta"] if k in used]
            first = [q["id"] for q in model["hisse"] if on and on[0] in q["leta"]]
            if len(on) == 1 and len(first) == 1 and model["jagah"][ghatna._todo(key)[1]]["dikhe"] and model["jagah"][ghatna._todo(on[0])[1]]["dikhe"]:
                found.append({"key": key, "bahar": h["id"], "wapas": g["id"], "kul": out + turns[g["id"]] * g["leta"][key], "sahi": out, "lauta": on[0], "kitna": turns[g["id"]] * g["deta"][on[0]], "pehla": first[0], "ek_round": turns[first[0]]})
    return found[0] if len(found) == 1 else None


def _chalao(model: dict, at: dict, x: int, T: float | None = None, tez: dict | None = None):
    """The world from its start with so many of a round's going out: who takes there have their turns in just that measure; the one whose share is nothing stands idle."""
    world, out, back = deepcopy(model), at["bahar"], at["wapas"]
    world.pop("_waits", None)
    by = {h["id"]: h for h in world["hisse"]}
    a, b = x * by[back]["leta"][at["key"]], (at["kul"] - x) * by[out]["leta"][at["key"]]
    if a and b:
        by[out]["baari"], by[back]["baari"] = a // gcd(a, b), b // gcd(a, b)
    if a:                                                            # who is to carry away more in one round has to be so much quicker about it
        by[out]["der"] = round(max(ghatna.DER[0], by[out]["der"] * min(1.0, at["sahi"] / x)) / ghatna.DT) * ghatna.DT
    return ghatna.chalao(world, T=T, tez=tez, **({} if a and b else {"band": back if a else out, "band_se": 0.0}))


def _hua(run, at: dict) -> str:
    """What came of it: still going at the end, all used up, or jammed."""
    if run.T >= ghatna.SABSE - 1 or run.T - max(run.aakhri(f) for f in run.ruka) < ghatna.CHUP - 1:
        return "chala"
    return "khatam" if run.ginti(at["lauta"], run.T) < next(h for h in run.model["hisse"] if h["id"] == at["pehla"])["leta"][at["lauta"]] else "jam"


def kadam(p: dict, model: dict, bol) -> tuple | None:
    """(the step, {run id: diary}), or None when there is no such place in this world, or its run does not bear out what the slip's numbers say."""
    at = _jagah(model)
    if at is None or not 1 <= at["sahi"] < at["kul"] <= 12:
        return None
    step = next(h for h in model["hisse"] if h["id"] == at["bahar"])["leta"][at["key"]]
    many = list(range(0, at["kul"] + 1, step))
    if len(many) > VIKALP:                                           # none, about the right one, and all of them
        near = sorted(many, key=lambda x: (abs(x - at["sahi"]), x))[:VIKALP - 2]
        many = sorted({0, *near, at["kul"]})
    runs, raah, dher = {}, {}, False
    k, R, w, v = at["key"], at["lauta"], bol.ling(at["key"]), bol.ling(at["lauta"])
    need, thing, back, first = at["kul"] - at["sahi"], bol.bahut(k), bol.bahut(R), bol.bahut(k)[0].upper() + bol.bahut(k)[1:] if bol.bahut(k)[:1].isascii() else bol.bahut(k)
    for x in many:
        run = _chalao(model, at, x)
        hua = _hua(run, at)
        if hua == "chala" and x < at["sahi"] and run.ginti(k, run.T) > run.ginti(k, 0.0) + at["kul"]:      # it goes on, and what was not let out lies there in a heap that grows: the Calvin cycle of job bi7-b had no game for want of this
            hua = dher = "dher"
        if (hua == "chala") != (x == at["sahi"]) or hua == "jam" and x > at["sahi"] or hua == "khatam" and x < at["sahi"] or ghatna.sach(run):
            return None
        begins = [e["t0"] for e in run.kaam if e["k"] == "kaam" and e["f"] == at["pehla"]][::at["ek_round"]]
        if not begins:
            return None
        if hua in ("chala", "dher"):
            if len(begins) <= ROUND:
                return None
            tak = begins[ROUND] - 0.1
            run = _chalao(model, at, x, T=begins[ROUND] + 2)
            begins = begins[:ROUND]
        else:
            tak = run.T - ghatna.CHUP + 2.0
        was, now = run.ginti(k, 0.0), run.ginti(k, tak)
        gone, left, n = f"{x} {thing if x != 1 else bol.cheez(k)} bahar gay{w['a'] if x == 1 and w['a'] == 'i' else 'i' if w['e'] == 'i' else 'a' if x == 1 else 'e'}", at["kul"] - x, len(begins)
        makes = f"{at['kitna']} {back} banane ko {need} {thing} chahiye"
        said = (f"{need} wapas gay{'i' if w['e'] == 'i' else 'e'}, aur unse phir {at['kitna']} {back} ban{'i' if v['e'] == 'i' else 'e'}: jitn{v['e']} lag{v['e']} th{'i' if v['e'] == 'i' else 'e'}, utn{v['e']} hi. Isliye chakkar chalta raha." if hua == "chala"
                else f"Saar{w['e']} {thing} bahar gay{'i' if w['e'] == 'i' else 'e'}. {makes[0].upper() + makes[1:]}, aur wapas kuchh nahi gaya. {n} round mein {back} khatam, aur chakkar ruk gaya." if x == at["kul"]
                else f"{gone}, {left} bach{w['e'] if left != 1 else w['a']}. Par {makes}. Isliye jitn{v['e']} {back} lag{v['e']}, utn{v['e']} wapas nahi ban{'i' if v['e'] == 'i' else 'e'}, aur {n} round ke baad chakkar ruk gaya." if hua == "khatam"
                else f"Chakkar to chala, par {'bahar kuchh nahi pahuncha' if x == 0 else 'sirf ' + gone}. {makes[0].upper() + makes[1:]}, isliye har round mein {at['sahi'] - x} bacht{w['a'] if at['sahi'] - x == 1 else w['e']} {w['gaya'] if at['sahi'] - x == 1 else w['gaye']}: {bol.mein(k)} {was} se {now} ho {w['gaye']}, aur kisi ke kaam nahi aay{'i' if w['e'] == 'i' else 'e'}." if hua == "dher"
                else f"{'Kuchh bahar nahi gaya' if x == 0 else 'Sirf ' + gone}. {makes[0].upper() + makes[1:]}, isliye har round mein {at['sahi'] - x} bacht{w['a'] if at['sahi'] - x == 1 else w['e']} {w['gaya'] if at['sahi'] - x == 1 else w['gaye']}. Dheere-dheere jagah bhar gayi, aur chakkar jam ho gaya.")
        raah[str(x)] = {"run": f"barabar:{x}", "tak": round(tak, 2), "round": [round(t, 2) for t in begins], "hua": hua, "bol": said, "band": at["bahar"] if x == 0 else at["wapas"] if x == at["kul"] else ""}
        runs[f"barabar:{x}"] = run
    place = lambda q: "@" + ghatna._todo(q)[1]
    return ({"kism": "barabar", "poochho": f"Har round mein {at['kul']} {thing} bant{w['e']} hain. {'Zyada se zyada kitn' if dher else 'Kitn'}{w['e']} bahar jaane doge, ki chakkar chalta rahe?", "aur": f"Bahar le jaane wala: {bol.hissa[at['bahar']]}. Wapas banane wala: {bol.hissa[at['wapas']]}.",
             "vikalp": many, "sahi": at["sahi"], "kul": at["kul"], "bahar": at["bahar"], "wapas": at["wapas"], "gino": [[place(q), q, bol.cheez(q), bol.bahut(q)] for q in (k, R)], "raah": raah,
             "ganit": anu_ginti.barabar(p, ghatna._todo(k)[0], need, ghatna._todo(R)[0], at["kitna"], lambda t, n: str((p["cheez"].get(t) or {}).get("bahut" if n > 1 else "naam") or (p["cheez"].get(t) or {}).get("naam") or t))}, runs)
