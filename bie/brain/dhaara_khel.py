"""A game made from a run of flows on a picture: shut a part and say what stops; see what has gone wrong and find the part (29 December 2026).

BIE's film shows how one thing moves another; whether the child has it is seen only when the child must use it. Two asks, both by code, for
any model of flows (``dhaara``) laid on any picture (``dhaara_drishya``), with no question written by anyone:

- ``rukega``: one part is shut before the child's eyes. Where else will the work stop? The child touches them, the world runs, and the answer is
  the run's own (``dhaara_drishya.kaun_ruka``). Why each stopped or went on is read back along the flows: what it runs on, who made that;
- ``pakdo``: a part is shut and nobody says which. The child runs the world, sees what piles up and what runs dry, and touches the part.
  A wrong guess is not only "wrong": the world of that guess is run, so the child sees that it would have looked different.

What code proves before a child sees it: each ask has an answer that is not everything and not nothing known beforehand, and a hidden part is
asked only when its run looks unlike the run of every other part (``alag``). Numbers are not written: most of a model's rates are chosen, and
a chosen number is never put on the learner's screen (``dhaara.likh_sakte``). No AI is asked."""
from __future__ import annotations

import json
from copy import deepcopy
from pathlib import Path

from . import dhaara_drishya as dd
from . import khel_duniya, vastu
from .saancha import dhaara

KHEL = Path(__file__).resolve().parent / "khel"
SCHEMA = "bie.dhaara-khel/1"
DER = 13                             # seconds one run takes on the screen
SAAF = 2                             # by how many drawn things two runs must differ to be told apart


class KhelError(ValueError):
    """No fair ask can be made of this, and why."""


def _cheezein(dikhao: dict) -> dict:
    return {s: str(c.get("naam") or s) for s, c in dikhao["cheez"].items()}


def _jagah(dikhao: dict, s: str) -> str:
    return str((dikhao.get("jagah_naam") or {}).get(s) or dikhao["kahan"][s])


def _hissa(dikhao: dict, f: str) -> str:
    return str((dikhao.get("hisse") or {}).get(f) or dd._hisse(dikhao["kahan"][f])[0])


def kaam(model: dict, dikhao: dict, f: str) -> str:
    """What a part does, in one line, from its own flow."""
    flow, names = model["dhaara"][f], _cheezein(dikhao)
    many = lambda n: "" if n == 1 else f"{n:g} "
    left = [s for s in flow["se"] if s in names]
    right = [s for s in flow["tak"] if s in names]
    same = [(a, b) for a in left for b in right if names[a] == names[b] and flow["se"][a] == flow["tak"][b]]
    said = [f"{names[a]} le jaata hai ({_jagah(dikhao, a)} → {_jagah(dikhao, b)})" for a, b in same]
    left, right = [s for s in left if s not in [a for a, _ in same]], [s for s in right if s not in [b for _, b in same]]
    if left or right:
        go, come = " + ".join(many(flow["se"][s]) + names[s] for s in left), " + ".join(many(flow["tak"][s]) + names[s] for s in right)
        said.append(f"{go} se {come} banata hai" if go and come else f"{go} leta hai" if go else f"{come} deta hai")
    return f"{_hissa(dikhao, f)}: " + "; ".join(said) + "."


def kya_karta(model: dict, dikhao: dict, f: str) -> str:
    """Its work as a noun, for what stops: "O₂ le jaana", "NADPH banana". A heart does not stop because a cell takes no oxygen; the
    oxygen it carries on does, and that is what the game says."""
    flow, names = model["dhaara"][f], _cheezein(dikhao)
    left, right = [s for s in flow["se"] if s in names], [s for s in flow["tak"] if s in names]
    same = list(dict.fromkeys(names[a] for a in left for b in right if names[a] == names[b]))
    made = list(dict.fromkeys(names[b] for b in right if names[b] not in [names[a] for a in left]))
    said = ([" + ".join(same) + " le jaana"] if same else []) + ([" + ".join(made) + " banana"] if made else [])
    return " aur ".join(said) or " + ".join(dict.fromkeys(names[a] for a in left)) + " lena"


def _bhara(model: dict, dikhao: dict, f: str, shut_run) -> list:
    """The stocks a flow runs on, the emptiest first at the end of a run."""
    flow, ek = model["dhaara"][f], {s: float(c.get("ek") or c.get("boond") or 1) for s, c in dikhao["cheez"].items()}
    runs_on = [s for s in flow["se"] if any(s in dhaara._jad(a, model["khaane"]) for a in flow.get("x") or [])] or list(flow["se"])
    return sorted(((shut_run.par(s, shut_run.dt * (len(shut_run.pal) - 1)) / ek.get(s, 1), s) for s in runs_on))


def kyun(model: dict, dikhao: dict, shut: str, f: str, run=None, seen: tuple = ()) -> str:
    """Why a part stopped or went on when another was shut, read back along the flows."""
    run = run or dhaara.chalao(dd.band_karo(model, {}, shut)[0], jaancho=False)
    names, sab = _cheezein(dikhao), dd.kaun_ruka(model, shut)
    gate = model["dhaara"][f].get("darwaza")
    if f in sab["ruka"] and gate and isinstance(gate[0], str) and gate[0] in names and not dhaara._khula(gate, run.pal[-1][0]):
        word = {">": "zyada", ">=": "zyada", "<": "kam", "<=": "kam"}[gate[1]]
        return f"{_hissa(dikhao, f)} tabhi chalta hai jab {names[gate[0]]} ({_jagah(dikhao, gate[0])}) {word} ho. Ab woh {'kam' if word == 'zyada' else 'zyada'} hai."
    much, stock = _bhara(model, dikhao, f, run)[0]
    thing = f"{names[stock]} ({_jagah(dikhao, stock)})" if stock in names else str(model["khaane"][stock].get("naam") or stock)
    if f not in sab["ruka"]:
        return f"{_hissa(dikhao, f)} ko {thing} chahiye, aur woh ab bhi hai. Isliye yeh chalta raha."
    makers = [g for g, flow in model["dhaara"].items() if stock in flow["tak"]]
    dead = next((g for g in makers if g == shut), None) or next((g for g in makers if g in sab["ruka"] and g not in seen), None)
    if not dead:
        return f"{_hissa(dikhao, f)} ko {thing} chahiye, aur woh khatam ho gaya."
    more = ", jo band hai." if dead == shut else f", aur wahan kaam khud ruk gaya."
    first = "Pehle thoda chala, phir ruka. " if chala_phir_ruka(model, dikhao, shut, f, run) else ""
    if thing.startswith("khaali "):                       # a seat is no thing that comes: it is made free
        return f"{first}{_hissa(dikhao, f)} ko khaali jagah chahiye ({thing[7:]}). Jagah {_hissa(dikhao, dead)} khaali karta tha{more}"
    return f"{first}{_hissa(dikhao, f)} ko {thing} chahiye. Woh {_hissa(dikhao, dead)} se aata tha{more}"


def chala_phir_ruka(model: dict, dikhao: dict, shut: str, f: str, run=None) -> bool:
    """A part behind the shut one goes on till every seat is full, and only then stops: the jam comes back to it."""
    run = run or dhaara.chalao(dd.band_karo(model, {}, shut)[0], jaancho=False)
    drawn = [n / float(dikhao["cheez"][s].get("ek") or dikhao["cheez"][s].get("boond") or 1) for side in ("se", "tak") for s, n in model["dhaara"][f][side].items() if s in dikhao["cheez"]]
    return f in dd.kaun_ruka(model, shut)["ruka"] and run.pal[-1][2][f] * max(drawn or [0]) >= 1


def nishaani(model: dict, dikhao: dict, shut: str) -> dict:
    """How the run with one part shut looks at its end beside the whole one: {stock: how many more (+) or fewer are drawn}."""
    a, b = dhaara.chalao(model, jaancho=False), dhaara.chalao(dd.band_karo(model, {}, shut)[0], jaancho=False)
    T, out = a.dt * (len(a.pal) - 1), {}
    for s, c in dikhao["cheez"].items():
        ek = float(c.get("ek") or c.get("boond") or 1)
        out[s] = round((b.par(s, T) - a.par(s, T)) / ek)
    return out


def alag(model: dict, dikhao: dict, parts: list) -> dict:
    """{part: the parts whose run cannot be told from its own by looking}."""
    signs, lit = {f: nishaani(model, dikhao, f) for f in parts}, {f: set(dd.kaun_ruka(model, f)["ruka"]) | {f} for f in parts}
    return {f: [g for g in parts if g != f and lit[f] == lit[g] and max(abs(signs[f][s] - signs[g][s]) for s in signs[f]) < SAAF] for f in parts}


def nateeja(model: dict, dikhao: dict, shut: str) -> str:
    """What was to be seen: where a thing piled up before the shut part, and where it ran short after it."""
    names, signs, flow = _cheezein(dikhao), nishaani(model, dikhao, shut), model["dhaara"][shut]
    piled = sorted((s for s in flow["se"] if signs.get(s, 0) >= 1), key=lambda s: -signs[s])
    dry = sorted((s for s in flow["tak"] if signs.get(s, 0) <= -1), key=lambda s: signs[s])
    said = []
    if piled:
        said.append(" aur ".join(f"{names[s]} ({_jagah(dikhao, s)})" for s in piled[:2]) + " jam gaye: unhe lene wala koi nahi")
    if dry:
        said.append(" aur ".join(f"{names[s]} ({_jagah(dikhao, s)})" for s in dry[:2]) + " kam reh gaye: unhe dene wala koi nahi")
    return (". ".join(said) + ". " if said else "") + f"Dono ke beech {_hissa(dikhao, shut)} hai." if len(said) == 2 else (". ".join(said) + f". Yeh kaam {_hissa(dikhao, shut)} ka tha." if said else f"Yeh kaam {_hissa(dikhao, shut)} ka tha.")


def sawaal(model: dict, dikhao: dict, parts: list, kitne: int = 3, pehle=()) -> list:
    """The steps of the game, in order, from the model alone; the picture is not asked. ``pehle``: the parts whose shutting the source speaks of,
    asked first. KhelError when no fair ask is in it."""
    if len(parts) < 3:
        raise KhelError(f"{len(parts)} parts that can be shut; a choice needs three")
    ruka = {f: [g for g in dd.kaun_ruka(model, f)["ruka"] if g in parts] for f in parts}
    slow = {f: [g for g in dd.kaun_ruka(model, f)["dheema"] if g in parts] for f in parts}
    twins, kadam, seen = alag(model, dikhao, parts), [{"kism": "dekho"}], []
    peeche = {f: sum(chala_phir_ruka(model, dikhao, f, g) for g in ruka[f]) for f in parts}
    for f in sorted(parts, key=lambda f: (f not in pehle, -peeche[f], abs(len(ruka[f]) - (len(parts) - 1) / 2), parts.index(f))):
        kind = "sab" if len(ruka[f]) == len(parts) - 1 else tuple(sorted(ruka[f]))      # "all of them" is asked once, where the jam comes back the farthest
        if not slow[f] and kind not in seen and len(kadam) <= kitne:       # one that only slows has no clean answer
            seen.append(kind)
            kadam.append({"kism": "rukega", "band": f, "sahi": ruka[f], "kyun": {g: kyun(model, dikhao, f, g) for g in parts if g != f}})
    hidden = [f for f in parts if not twins[f]]
    for f in sorted(hidden, key=lambda f: (f in [k.get("band") for k in kadam], parts.index(f)))[:kitne]:
        kadam.append({"kism": "pakdo", "band": f, "sahi": [f], "nateeja": nateeja(model, dikhao, f)})
    if len(kadam) < 3:
        raise KhelError("fewer than two asks whose answer can be seen: the others only slow down when a part is shut (carriers that hold too much beside the store), or two parts look alike when shut")
    return kadam


def banao(model: dict, dikhao: dict, world: dict, *, kitne: int = 3, pehle=()) -> dict:
    """The whole game as data: the runs, the parts, the steps in order. KhelError when no fair ask is in it."""
    one = dict(deepcopy(dikhao), kadam=[{"tak": model["dt"] * model["steps"], "der": DER}])
    found = dd.jaanch(model, one, world)
    if found:
        raise KhelError("; ".join(found[:4]))
    places = dd.jagahen(world)
    parts = [f for f in model["dhaara"] if f in dikhao["kahan"] and places[dd._hisse(dikhao["kahan"][f])[0]].poly]
    kadam = sawaal(model, dikhao, parts, kitne, pehle)
    runs = {"": dd.drishya(model, one, world)}
    for f in parts:
        shut, form = dd.band_karo(model, one, f)
        runs[f] = dd.drishya(shut, form, world)
    return {"schema": SCHEMA, "tasveer": world.get("picture"), "runs": {k: vastu.for_player({"cheezein": v["cheezein"]}) for k, v in runs.items()}, "ghadi": dd.GHADI,
            "cheez": [{"naam": n, "nishan": str(c.get("nishan") or ""), "rang": c["rang"]} for n, c in {c["naam"]: c for c in reversed(list(dd._roop(model, dikhao).values()))}.items()][::-1],
            "U": sum(k["ms"] for k in runs[""]["kadam"]) / 1000, "kadam": kadam,
            "hisse": [{"id": f, "naam": _hissa(dikhao, f), "kaam": kaam(model, dikhao, f), "kya": kya_karta(model, dikhao, f), "poly": [[round(x, 2), round(y, 2)] for x, y in places[dd._hisse(dikhao["kahan"][f])[0]].poly]} for f in parts]}


def page(khel: list, tasveeren: dict, out: Path, kicker: str = "") -> dict:
    """The playable page: ``khel`` as ``banao`` gives it, each with its ``naam``; ``tasveeren``: {picture id: a data: address}."""
    ids = {x["card"] for k in khel for run in k["runs"].values() for x in run}
    html = (KHEL / "khel_duniya.html").read_text(encoding="utf-8")
    fill = {"/*__ENGINE__*/": khel_duniya.engine_js(), "/*__JS__*/": (KHEL / "dhaara_khel.js").read_text(encoding="utf-8"),
            "/*__PACK__*/null": json.dumps({"khel": khel, "cards": vastu.cards_of(ids), "tasveer": {k["tasveer"]: tasveeren[k["tasveer"]] for k in khel}, "kicker": kicker}, ensure_ascii=False).replace("</", "<\\/")}
    for mark, said in fill.items():
        if html.count(mark) != 1:
            raise KhelError(f"the page has no place {mark}")
        html = html.replace(mark, said)
    out.write_text(html, encoding="utf-8")
    return {"kadam": [k["kism"] for g in khel for k in g["kadam"]], "size": len(html)}
