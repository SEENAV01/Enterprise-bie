"""A game made from one thing of many pieces: change it, guess, run both worlds together, then why (29 December 2026).

The child sees the thing as it is, once. Then one thing about it is changed (the string is pulled tighter, its far end is let free, the
push is greater), and is asked what will be different. Nothing answers yet, not even "wrong": the changed world runs beside the old one,
which goes pale, on one clock and one scale, and the child sees. Only after that is it said who was right, and why; to a wrong choice, why
that very idea fails. (Another AI's fifteenth task told the reason as soon as the child had touched a choice, and offered the run after
it: there was nothing left to look for.)

Which choice is right is never written: ``jaal.sawaal`` runs both worlds and reads it. A form (``bie.jaal-khel/1``) is:
``model`` (``saancha/jaal``), ``dikhao`` (``jaal_drishya``, one step), ``naam``, ``pehle`` (what is said of the first run), and ``sawaal``, each
{"badlo": {path: value}, "kya": "Dori aur kas di", "poochho": the question, "puch": what is read of both runs, "vikalp": {"kam" | "wahi" |
"zyada" | "ulta": the choice in words}, "wajah": why it is so, "galat": {each other choice: why not}, "roop": how the changed thing looks,
where that is seen (a heavier string is thicker), "pehle_roop": how the old one looks beside it, "T": how long
these two run, when that is not the model's own time (copper warms in minutes, wood in days)}. When it is the speed that is asked, both runs stop as the
faster one gets to the far end, so that what is left on the screen is the answer. A bar that warms (``roop`` "taap") stands under the one it is held against,
in one fire and on one scale of light.

What code proves before a child sees it: the right answer is among the choices, every wrong one has its own reason, no choice's words nor
the question tell the answer, and the two runs can be told apart by the eye (or, when nothing changes, lie on each other). No AI is asked."""
from __future__ import annotations

import json
from copy import deepcopy
from pathlib import Path

from . import jaal_drishya as jd
from . import aksar, khel_duniya, vastu
from .saancha import jaal

KHEL = Path(__file__).resolve().parent / "khel"
SCHEMA = "bie.jaal-khel/1"
FARQ = 3.0                           # of 100: at some moment the two runs must be this far apart to be told apart
FEEKA = {"dori": {"rang": "#8fa5b5", "reshe": "#c3d2dc", "mota": 0.45, "aaraam": 0}, "parat": {"rang": "#8fa5b5"}, "taap": {}}      # the world as it was, gone pale
GARMI_FARQ = 0.15                    # of the whole scale: at some moment two bars must differ by this much somewhere, or no eye tells them apart


class KhelError(ValueError):
    """No fair ask can be made of this, and why."""


def _duniya(form: dict, model: dict, k: float | dict | None, look: dict) -> dict:
    how = dict(deepcopy(form["dikhao"]), **look)
    if k:
        how["bada"] = k if isinstance(k, dict) else {"k": k}
    return jd.drishya(model, how, form.get("world") or {}, jaancho=False)


def _yahan(form: dict, q: dict) -> dict:
    """The form as this one ask runs it: for its own time, when it has one."""
    if not q.get("T"):
        return form
    T, look = float(q["T"]), form["dikhao"]
    return dict(form, model=dict(form["model"], T=T), dikhao=dict(look, kadam=[dict(look["kadam"][0], tak=T)]))


def _tak(form: dict, new: dict, puch: dict) -> dict:
    """The one step of the two runs: to the end, or, when a speed is asked, to where the faster has all but gone the whole way."""
    step = dict(form["dikhao"]["kadam"][0])
    if puch.get("kya") == "raftaar":
        far = 0.8 * new["hisse"][-1]["tak"]
        reach = []
        for m in (form["model"], new):
            try:
                reach.append(jaal.nikalo(jaal.chalao(m), {"kya": "pahunch", "kahan": far})["value"])
            except jaal.Galat:
                pass
        if reach:
            push = max([e.get("der") or 0 for e in new["sire"]])
            step["tak"] = min(float(step["tak"]), min(reach) + push / 3)
    return {"kadam": [step]}


def _hat(kahan: dict, y: float) -> dict:
    return {a: [x, h + y] for a, (x, h) in kahan.items()}


def _naap(form: dict, new: dict) -> float | dict:
    """The one scale both runs are drawn to: how much a move is enlarged, or which level is full light."""
    look = form["dikhao"]
    first = lambda w: next(x for x in w["cheezein"] if x["card"] == jd.ROOP[look["roop"]])["maan"]
    base = first(_duniya(form, form["model"], None, {}))
    if look["roop"] != "taap":
        return base["k"]
    other = first(_duniya(form, new, None, {}))
    return {"kam": min(base["kam"], other["kam"]), "zyada": max(base["zyada"], other["zyada"])}


def _farq(a: dict, b: dict, roop: str) -> float:
    """How far apart the two runs come, at any moment, on the picture: a line by its bits, a way of bits by where it is crowded most."""
    p, q = (next(x for x in w["cheezein"] if x["card"] == jd.ROOP[roop]) for w in (a, b))
    m, n = (vastu.taar(x["taar"]["kh"]) for x in (p, q))
    U = p["taar"]["kh"]["t"][1]
    if roop == "taap":
        return FARQ / GARMI_FARQ / (p["maan"]["zyada"] - p["maan"]["kam"]) * max(abs(m(i / 40, U * j / 60) - n(i / 40, U * j / 60)) for i in range(41) for j in range(61))
    if roop == "parat":
        way = abs(p["maan"]["x2"] - p["maan"]["x1"])
        out = 0.0
        for j in range(61):
            A, B = ([abs(f(i / 60, U * j / 60)) for i in range(61)] for f in (m, n))
            if min(max(A), max(B)) > 0.5 * p["taar"]["kh"]["k"] * 9999:
                out = max(out, abs(A.index(max(A)) - B.index(max(B))) / 60 * way)
        return out
    return max(abs(p["maan"]["k"] * m(i / 40, U * j / 60) - q["maan"]["k"] * n(i / 40, U * j / 60)) for i in range(41) for j in range(61))


def problems(form: dict) -> list:
    """Every reason not to give this to a child."""
    out = [] if form.get("schema") == SCHEMA else [f"schema: {SCHEMA}"]
    look = form.get("dikhao") or {}
    if look.get("roop") not in FEEKA:
        return out + [f"dikhao: roop: a game of two worlds is made of {' or '.join(FEEKA)}, not yet of {look.get('roop')!r}"]
    if len(look.get("kadam") or []) != 1:
        return out + ["dikhao: kadam: one step, the whole run"]
    out += [f"model: {x}" for x in jaal.jaanch(form.get("model") or {})]
    if out:
        return out
    if not form.get("sawaal"):
        return ["sawaal: at least one change to ask about"]
    for i, q in enumerate(form["sawaal"], 1):
        who = f"sawaal {i}"
        gone = [x for x in ("badlo", "kya", "poochho", "puch", "vikalp", "wajah", "galat") if not q.get(x)]
        if gone:
            out.append(f"{who}: {', '.join(gone)} missing")
            continue
        here = _yahan(form, q)
        try:
            new = jaal.agar(here["model"], q["badlo"])
            bad = jaal.jaanch(new)
            if bad:
                out.append(f"{who}: the changed thing: {bad[0]}")
                continue
            sahi = jaal.sawaal(here["model"], q["badlo"], q["puch"])["sahi"]
        except jaal.Galat as exc:
            out.append(f"{who}: {exc}")
            continue
        if sahi not in q["vikalp"] or len(q["vikalp"]) < 2:
            out.append(f"{who}: what happens is {sahi!r}, and that is not among the choices ({', '.join(q['vikalp'])})")
            continue
        out += [f"{who}: galat: no reason for {x!r} ({q['vikalp'][x]})" for x in q["vikalp"] if x != sahi and not str(q["galat"].get(x) or "").strip()]
        words = lambda s: {w for w in str(s).lower().replace(",", " ").replace(".", " ").replace("?", " ").split() if len(w) > 3}
        told = words(q["vikalp"][sahi]) & (words(q["kya"]) - set().union(*[words(v) for x, v in q["vikalp"].items() if x != sahi]))
        if told:
            out.append(f"{who}: the change's own words say the answer ({', '.join(sorted(told))})")
        end, k = _tak(here, new, q["puch"]), _naap(here, new)
        gap = _farq(_duniya(here, here["model"], k, end), _duniya(here, new, k, end), look["roop"])
        if sahi != "wahi" and gap < FARQ:
            out.append(f"{who}: the two runs are at most {gap:.1f} of 100 apart; the child could not see it")
    return out


def banao(form: dict) -> dict:
    """The whole game as data. KhelError with every reason when it is not fit for a child."""
    found = problems(form)
    if found:
        raise KhelError("; ".join(found[:6]))
    look = form["dikhao"]
    roop, U = look["roop"], float(look["kadam"][0].get("der") or 8)
    base = _duniya(form, form["model"], None, {})
    runs, kadam = {"": vastu.for_player({"cheezein": base["cheezein"]})}, [{"kism": "dekho", "bol": str(form.get("pehle") or "")}]
    for i, q in enumerate(form["sawaal"], 1):
        here = _yahan(form, q)
        new = jaal.agar(here["model"], q["badlo"])
        room = {"parat": float(look.get("mota") or 12) + 4.5, "taap": float(look.get("mota") or 6) * 1.3 + 0.9}.get(roop, 0.0)       # a way of bits, or a bar, over another is a crowd: the old world stands above
        up, down = {"parat": (room, 0.0), "taap": (room / 2, room / 2)}.get(roop, (0.0, 0.0))      # two bars share the one mouth of the fire
        apart, place = ({"kahan": _hat(look["kahan"], 100 * y / vastu.HIGH)} if y else {} for y in (-up, down))
        end, k = _tak(here, new, q["puch"]), _naap(here, new)
        old = _duniya(here, here["model"], k, dict(apart, nishaan={}, **dict(q.get("pehle_roop") or {}), **end))["cheezein"]
        seen = dict(q.get("roop") or {})
        now = _duniya(here, new, k, dict(place, **end, **dict(seen, nishaan=dict(look.get("nishaan") or {}, **(seen.get("nishaan") or {})))))["cheezein"]
        old = [dict(x, naam="Pehle", maan=dict(x["maan"], **FEEKA[roop])) for x in old if x["card"] == jd.ROOP[roop]]
        runs[f"q{i}"] = vastu.for_player({"cheezein": [now[0], *old, *now[1:]]})
        kadam.append({"kism": "badlo", "run": f"q{i}", "sahi": jaal.sawaal(here["model"], q["badlo"], q["puch"])["sahi"],
                      **{x: q[x] for x in ("kya", "poochho", "vikalp", "wajah", "galat")}})
    return {"schema": SCHEMA, "naam": str(form.get("naam") or ""), "tasveer": (form.get("world") or {}).get("picture") or "", "ghadi": jd.GHADI, "U": U, "runs": runs, "kadam": kadam}


def dekhne(got: dict, naam: str, bol: str, ant: str) -> dict:
    """A run only to be watched (``jaal_drishya.drishya``), as one step of the page: ``bol`` before it, ``ant`` when it has been seen."""
    return {"schema": SCHEMA, "naam": naam, "tasveer": got.get("tasveer") or "", "ghadi": jd.GHADI, "U": sum(k["ms"] for k in got["kadam"]) / 1000,
            "runs": {"": vastu.for_player({"cheezein": got["cheezein"]})}, "kadam": [{"kism": "dekho", "bol": bol, "ant": ant}]}


def page(khel: list, tasveeren: dict, out: Path, kicker: str = "", hisse: dict | None = None) -> dict:
    """The playable page; ``tasveeren``: {picture id: a data: address}; ``hisse``: {a cut part's name: its address} (``dhakka``)."""
    ids = {x["card"] for k in khel for run in k["runs"].values() for x in run}
    html = aksar.bharo((KHEL / "khel_duniya.html").read_text(encoding="utf-8"))
    fill = {"/*__ENGINE__*/": khel_duniya.engine_js(), "/*__JS__*/": (KHEL / "jaal_khel.js").read_text(encoding="utf-8"),
            "/*__PACK__*/null": json.dumps({"khel": khel, "cards": vastu.cards_of(ids), "tasveer": {k["tasveer"]: tasveeren[k["tasveer"]] for k in khel if k["tasveer"]}, "hisse": hisse or {}, "kicker": kicker}, ensure_ascii=False).replace("</", "<\\/")}
    for mark, said in fill.items():
        if html.count(mark) != 1:
            raise KhelError(f"the page has no place {mark}")
        html = html.replace(mark, said)
    Path(out).write_text(html, encoding="utf-8")
    return {"kadam": [k["kism"] for g in khel for k in g["kadam"]], "size": len(html)}
