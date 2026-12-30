"""A game made from a body that pushes itself along: change one thing, guess, both go together, then why (29 December 2026).

The child sees one person do one thing, once (he walks on a road). Then one thing is changed: the ground under him, the thing under his
hands, where he puts his foot. He guesses; both persons go side by side on one clock and one scale; only after that is it said who was
right and why. While they go, one line under each name says what the ground and he do to each other at that very moment, and turns when
the push turns; code writes it from the run.

A form (``bie.sharir-khel/1``): ``naam``, ``kaun`` (the puppet: ladka, ladki), ``model`` (``saancha/sharir``), ``zameen`` ({"naam": "Sadak",
"tasveer": the picture of the ground, or "rang": its colour}), ``pehle`` (what is said before the first run), and ``sawaal``, each {"badlo": {path: value},
"zameen": the changed ground's name and picture where it is the ground that changes, "naam": the changed world's name, "kya": "Ab wahi ladka barf par", "poochho",
"puch": {"kya": what is read of both runs (``sharir.PUCHHO``)}, "vikalp": {"nahi" | "kam" | "wahi" | "zyada" | "ulta" | "gira": the choice in words}, "wajah", "galat": {each
other choice: why not}}.

Which choice is right is never written: both runs are made and read. What code proves before a child sees it: the runs hold against the laws, the
right answer is among the choices, every wrong one has its own reason, the change's words do not tell the answer, the two ends are far enough apart
for the eye (a tenth of the picture; what is asked is not told by a number), and the first world does what its words say: he does not fall in it. No AI is asked."""
from __future__ import annotations

import json
from copy import deepcopy
from pathlib import Path

from . import aksar, khel_duniya
from . import sharir_drishya as sd
from .saancha import sharir

KHEL = Path(__file__).resolve().parent / "khel"
SCHEMA = "bie.sharir-khel/1"
AANKH = 0.10                                    # of the picture's width: what is asked about must differ by this much where the runs end
UTHAAN = 0.12                                   # m: a rise smaller than this is not seen
DHEEMA = 1.7                                    # the runs are shown this many times slower than they are: a step is over before the eye has it
KUCHH = 0.04                                    # m: less than this is no way gone


class KhelError(ValueError):
    """No fair ask can be made of this, and why."""


def daud(model: dict) -> sharir.Chaal:
    """The run of a model; the last few are kept, for one game asks the same two again and again."""
    key = json.dumps(model, sort_keys=True, ensure_ascii=False)
    if key not in _DAUD:
        while len(_DAUD) >= 6:
            _DAUD.pop(next(iter(_DAUD)))
        _DAUD[key] = sharir.chalao(model)
    return _DAUD[key]


_DAUD: dict = {}


def badla(model: dict, badlo: dict) -> dict:
    """The model with these paths set ("zameen.pakad", "kaam.0.aage")."""
    new = deepcopy(model)
    for path, v in badlo.items():
        at, keys = new, str(path).split(".")
        for k in keys[:-1]:
            at = at[int(k)] if isinstance(at, list) else at.setdefault(k, {})
        at[int(keys[-1]) if isinstance(at, list) else keys[-1]] = v
    if "zameen.pakad" in badlo and "zameen.ghisav" not in badlo:
        new["zameen"].pop("ghisav", None)
    return new


def sahi(old: sharir.Chaal, new: sharir.Chaal, puch: dict) -> str:
    """Which of the words is true of the changed run beside the old one."""
    kya = puch.get("kya")
    if kya == "gira":
        return "gira" if new.gira is not None and old.gira is None else "wahi"
    a, b = (sharir.nikalo(r, puch)["value"] for r in (old, new))
    small = KUCHH if kya in ("aage", "cheez", "phisla", "upar", "uthaan") else 0.02 * max(abs(a), abs(b), 1e-9)
    if abs(a - b) <= max(small / 2, 0.03 * abs(a)):
        return "wahi"
    if abs(b) <= small:
        return "nahi"
    if a * b < 0:
        return "ulta"
    return "zyada" if abs(b) > abs(a) else "kam"


def _chauda(*runs) -> float:
    """How much of the world the picture shows across, m."""
    xs = [x for r in runs for p in r.pal for x, _ in p["jod"]]
    return max(xs) - min(xs) + 0.62


def problems(form: dict) -> list:
    """Every reason not to give this to a child."""
    if form.get("schema") != SCHEMA:
        return [f"schema: {SCHEMA}"]
    out = []
    if form.get("kaun") not in sd.PUTLE:
        out.append(f"kaun: one of {', '.join(sd.PUTLE)}")
    if not (form.get("zameen") or {}).get("naam"):
        out.append("zameen: naam: what the ground is called")
    bad = sharir.jaanch(form.get("model") or {})
    out += [f"model: {x}" for x in bad]
    if not form.get("sawaal"):
        out.append("sawaal: at least one change to ask about")
    if out:
        return out
    old = daud(form["model"])
    if old.gira is not None:
        return [f"model: in the first world he falls at {old.gira:.1f} s: begin with one in which he does what he sets out to do"]
    for i, q in enumerate(form["sawaal"], 1):
        who = f"sawaal {i}"
        gone = [x for x in ("badlo", "naam", "kya", "poochho", "puch", "vikalp", "wajah", "galat") if not q.get(x)]
        if gone:
            out.append(f"{who}: {', '.join(gone)} missing")
            continue
        try:
            new_model = badla(form["model"], q["badlo"])
        except (KeyError, IndexError, ValueError, TypeError) as exc:
            out.append(f"{who}: badlo: no such place in the model ({exc})")
            continue
        bad = sharir.dhancha(new_model)
        if bad:
            out.append(f"{who}: the changed world: {bad[0]}")
            continue
        new = daud(new_model)
        bad = sharir.sach(new)
        if bad:
            out.append(f"{who}: the changed world: {bad[0]}")
            continue
        if any(k.startswith("zameen.") for k in q["badlo"]) and not (q.get("zameen") or {}).get("naam"):
            out.append(f"{who}: zameen: the ground is another one: its name")
        try:
            true = sahi(old, new, q["puch"])
        except sharir.Galat as exc:
            out.append(f"{who}: puch: {exc}")
            continue
        if true not in q["vikalp"] or len(q["vikalp"]) < 2:
            out.append(f"{who}: what happens is {true!r}, and that is not among the choices ({', '.join(q['vikalp'])})")
            continue
        out += [f"{who}: galat: no reason for {x!r} ({q['vikalp'][x]})" for x in q["vikalp"] if x != true and not str(q["galat"].get(x) or "").strip()]
        plain = lambda s: {w for w in "".join(c if c.isalnum() else " " for c in str(s).lower()).split() if len(w) > 3}
        told = plain(q["vikalp"][true]) & (plain(q["kya"]) - set().union(*[plain(v) for x, v in q["vikalp"].items() if x != true]))
        if told:
            out.append(f"{who}: the change's own words say the answer ({', '.join(sorted(told))})")
        if q["puch"]["kya"] in ("upar", "uthaan") and max(sharir.nikalo(r, q["puch"])["value"] for r in (old, new)) < UTHAAN:
            out.append(f"{who}: neither of them rises by {UTHAAN * 100:.0f} cm; the child could not see it (a deeper bend, a quicker push)")
        if true != "wahi" and q["puch"]["kya"] in ("aage", "cheez", "phisla"):
            a, b = (sharir.nikalo(r, q["puch"])["value"] for r in (old, new))
            far = abs(a - b) / _chauda(old, new)
            if far < AANKH:
                out.append(f"{who}: the two ends are {far * 100:.0f} of 100 apart on the picture; the child could not see it (more steps, or a greater change)")
    return out


def banao(form: dict) -> dict:
    """The whole game as data. KhelError with every reason when it is not fit for a child."""
    found = problems(form)
    if found:
        raise KhelError("; ".join(found[:6]))
    ground = lambda g: {"naam": g["naam"], "zameen": g.get("tasveer") or "", "rang": g.get("rang") or ""}
    first = daud(form["model"])
    old = {"d": sd.tasveer(first, kaun=form["kaun"]), **ground(form["zameen"])}
    runs, kadam = {"": [old]}, [{"kism": "dekho", "bol": str(form.get("pehle") or "")}]
    T = old["d"]["T"]
    for i, q in enumerate(form["sawaal"], 1):
        new_run = daud(badla(form["model"], q["badlo"]))
        new = {"d": sd.tasveer(new_run, kaun=form["kaun"]), **ground(q.get("zameen") or form["zameen"]), "naam": q["naam"]}
        runs[f"q{i}"] = [old, new]
        kadam.append({"kism": "badlo", "run": f"q{i}", "sahi": sahi(first, new_run, q["puch"]), **{x: q[x] for x in ("kya", "poochho", "vikalp", "wajah", "galat")}})
    return {"schema": SCHEMA, "manch": "sharir", "naam": str(form.get("naam") or ""), "kaun": form["kaun"], "tasveer": "", "ghadi": "", "T": T, "U": round(T * DHEEMA, 2), "runs": runs, "kadam": kadam}


def page(khel: list, putla: dict, zameen: dict, out: Path, kicker: str = "") -> dict:
    """The playable page; ``putla``: {kaun: the parts of ``sharir_drishya.kaato``}; ``zameen``: {picture id: what ``sharir_drishya.zameen`` gives}."""
    want = {k["kaun"] for k in khel}
    if want - set(putla):
        raise KhelError(f"no puppet for {', '.join(sorted(want - set(putla)))}")
    parts = {kaun: {name: {**{x: v for x, v in p.items() if x != "png"}, "png": sd.data(p["png"])} for name, p in putla[kaun].items()} for kaun in want}
    used = {r["zameen"] for k in khel for run in k["runs"].values() for r in run if r["zameen"]}
    if used - set(zameen):
        raise KhelError(f"no picture for {', '.join(sorted(used - set(zameen)))}")
    html = aksar.bharo((KHEL / "khel_duniya.html").read_text(encoding="utf-8"))
    fill = {"/*__ENGINE__*/": khel_duniya.engine_js() + (KHEL / "sharir_manch.js").read_text(encoding="utf-8"), "/*__JS__*/": (KHEL / "jaal_khel.js").read_text(encoding="utf-8"),
            "/*__PACK__*/null": json.dumps({"khel": khel, "cards": {}, "tasveer": {}, "putla": parts, "zameen": {k: zameen[k] for k in used}, "kicker": kicker}, ensure_ascii=False).replace("</", "<\\/")}
    for mark, said in fill.items():
        if html.count(mark) != 1:
            raise KhelError(f"the page has no place {mark}")
        html = html.replace(mark, said)
    Path(out).write_text(html, encoding="utf-8")
    return {"kadam": [k["kism"] for g in khel for k in g["kadam"]], "size": len(html)}
