"""A wrong thought, run (31 December 2026): the notes say "people think that P700 gives one electron and is finished", and beside the page the world stands in which that is so, then the true one.

Why. Astra's task 27 had one question better than all the others: the child's own wrong thought ran above, the true collision below, and he saw himself where they part; nobody wrote "wrong". It also showed what such a thought
needs: ONE change of the world, at ONE place of it. In a chain that is a part that never does its work. Which part it is says the writer of the chain's slip (``galat`` of a ``bie.dhaara-parchi/1``: [{"n": the line of the
wrong thought in the point's form, "band": the part's naam}]), and only where the thought, were it true, means just that; a thought about a word or a scale has no such part and is left as text. What then happens nobody
writes: the same world runs with that part still from its first moment on, until nothing moves.

``duniya`` gives what the page plays: both worlds from one place and by one clock, their states and light. No subject is known here, no AI is asked."""
from __future__ import annotations

from types import SimpleNamespace

from .saancha import ghatna
from .saancha.ghatna import _todo

SHURU = 1.2                                         # s for how it stands before anything moves
THEHRO = 2.0                                        # s that the end of it stands: all are still
LAMBA = 12.0                                        # s: a run that takes longer goes by so much quicker
KAM = 5.0


def dekho(p: dict) -> list:
    """What is wrong with a slip's ``galat``, each a sentence for its writer."""
    rows = p.get("galat")
    if rows is None:
        return []
    names = {str(h.get("naam")) for h in p.get("hisse") or [] if isinstance(h, dict)}
    if not isinstance(rows, list) or not all(isinstance(r, dict) and set(r) == {"n", "band"} and isinstance(r["n"], int) for r in rows):
        return ["galat: [{\"n\": the n of a wrong thought of the point's form, \"band\": the naam of the one part that would never do its work if it were true}]"]
    out = [f"galat {r['n']}: {r['band']!r} is no part of this slip" for r in rows if str(r["band"]) not in names]
    return out + [f"galat {n}: said twice" for n in {r["n"] for r in rows} if sum(r["n"] == n for r in rows) > 1]


def duniya(parchi: dict, band: str, world: dict | None = None, tasveer=None, told: dict | None = None) -> dict:
    """{"jhooth": the world in which ``band`` never works, "sach": the same world with it at work}, each {"khel": the stage's data that differ from the told film's own ("runs", "kahani"), "film": its film form, "chal": [0, its
    length]}: seen from the same place, by the same clock, so that nothing but the one part is other. ``told``: the told film of the lines, whose names things bear here too."""
    from . import ghatna_film as gf, ghatna_kahani as gkh, ghatna_khel as gk
    p = gk.ek_ling(parchi)
    model = ghatna.se_parchi(p)
    f = next(h["id"] for h in model["hisse"] if h["naam"] == band)
    still = ghatna.chalao(model, band=f, band_se=0.0, chup=max(ghatna.CHUP, 1.7 * max(ghatna._waits(model, None).values(), default=0.0)))      # from the first moment on: it has never done its work
    last = max([min(e["t1"], still.T) for e in still.kaam if e["k"] in ("kaam", "do") and e["t1"] <= still.T] or [KAM]) + THEHRO
    turns = [e["t0"] for e in ghatna.chalao(model, T=60.0).kaam if e.get("f") == f and e["k"] == "kaam"]
    last = max(KAM, last, turns[1] + THEHRO if len(turns) > 1 else 0.0)      # the true world until that part is at work again: what it did the first time has been used by then
    row = next(h for h in model["hisse"] if h["id"] == f)
    doors = {_todo(q)[1] for q in [*row["leta"], *row["deta"]]}
    near = [h["id"] for h in model["hisse"] if h["id"] == f or doors & {_todo(q)[1] for q in [*h["leta"], *h["deta"]]}]
    seats = ["@" + n for n in dict.fromkeys(_todo(q)[1] for h in model["hisse"] if h["id"] in near for q in [*h["leta"], *h["deta"]]) if p["jagah"][n].get("chhota")]
    known = {x for r in (told or {}).get("nazar") or [] for x in r["naam"]}
    names = [x for x in [*near, *seats] if not known or x in known]
    whole = round(SHURU + min(LAMBA, last), 2)

    def ek(run):
        film = {"schema": gf.SCHEMA, "naam": p["naam"], "gaanth": [[0.0, 0.0, "g"], [SHURU, 0.02, "g"], [whole, round(last, 2), "g"]], "runs": {"g": run}, "naye_naam": {**gf.film_ke_naam(p, model), **((told or {}).get("naye_naam") or {})}, "baaki": [],
                "nazar": [{"a": 0.0, "n": 0, "kya": "nazar", "aankh": [*near, *seats], "dekho": [], "naam": names, "nag": [], "nishan": [], "ghera": [], "sawaal": False}]}
        game = gf._khel(parchi, film, world, tasveer)
        seen = game.get("kahani") or gkh.sajao(p, model)
        seen["haalat"] = gkh.haalat(SimpleNamespace(p=p, model=model, dhang=gkh.dhang(p, model), pal={}), run)
        for lamp in seen["ujala"].values():                          # the light goes on falling: that is not what is missing
            lamp["kab"] = [[-9.0, None]]
        return {"khel": {"runs": game["runs"], "kahani": seen}, "film": {x: film[x] for x in ("gaanth", "nazar", "naye_naam", "baaki")}, "chal": [0.0, whole]}
    return {"jhooth": ek(still), "sach": ek(ghatna.chalao(model, T=last + 1.0))}
