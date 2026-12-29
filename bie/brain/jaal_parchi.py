"""The writer's short slip for one thing a wave or heat goes through (``bie.jaal-parchi/1``), and code's making of its model, its game and the
order for its picture (29 December 2026).

What needs a mind is little: what the thing is, what stands at its two ends, what is changed, what the child would wrongly think, and why
it is so. What needs none: how long to run it, how wide a push must be to be seen, metres and kilograms, how copper differs from wood,
which choice is right. So the slip is:

- ``kya``: "dori" (a push along a string), "awaaz" (a push through air, another gas, a liquid or a rod) or "garmi" (heat along a bar);
- ``cheez``: {"naam": what it is called on the screen, "lambai": "72 cm"}; a dori with its ``tanaav`` ("60 N") and ``bhaar`` (of the whole, "5 g");
  the others with ``kisse``: what it is of, by name (``saancha/padarth``: hawa, helium, paani ...; copper, lakdi ...); ``chuna``: which of
  these no book gives; ``srot``: where the others are given; ``kahan``: for an awaaz inside something that is painted (a tube, a well), its name on
  the picture: the bits stay in it;
- ``sire``: the two ends, left and right: {"kya": "dhakka" | "bandha" | "khula" | "sokhta" | "garam" | "thanda", "naam": what stands there, on the
  screen, "roop": how it looks, in English, "kahan": the part of it that the thing touches, when that is not all of it ("Bhatti ka munh"),
  "kitna": "300 °C" (heat)};
- ``dekho``: {the name of a bit to be watched: "beech" | "aakhir"};
- ``pehle``: what is said before the first run; ``drishya``: the scene in an English line;
- ``gawaah``: {"chaal": "93 m/s", "srot": ...}: the wave's speed there, when the book tells it: the model must come to it;
- ``sawaal``: each {"badlo": {one thing: its new value}, "kya": the change in words, "poochho", "dekho": "raftaar" | "lautna" | "garmi", "hoga": what the
  writer believes ("kam", "wahi", "zyada", "ulta"), "srot": the line that says so, "vikalp", "wajah", "galat"}. ``badlo`` is one of tanaav,
  bhaar, kisse, dhakka ("zyada", "kam"), daayan ("khula", "bandha"), garam ("500 °C").

``hoga`` is the witness of every ask: the run says what happens, and when it is not what the writer believes one of the two is wrong,
and the slip goes back with both. Numbers BIE chose are never written on the learner's screen (``jaal.likh_sakte``).

``hukm`` orders the picture: only what stands at the two ends and the open way between them, for the string, the air's bits and the bar are
drawn by code. ``jagah`` finds the way between the two things on the picture's map. No AI is asked."""
from __future__ import annotations

from . import ank, jaal_drishya, jaal_khel, vastu
from . import dhaara_parchi as dp
from .saancha import jaal, padarth

SCHEMA = "bie.jaal-parchi/1"
KYA = {"dori": "taar", "awaaz": "lehar", "garmi": "behav"}
SIRE = {"dori": ("dhakka", ("bandha", "khula", "sokhta")), "awaaz": ("dhakka", ("bandha", "khula", "sokhta")), "garmi": ("garam", ("thanda", "khula"))}
DEKHO = {"dori": ("raftaar", "lautna"), "awaaz": ("raftaar",), "garmi": ("garmi",)}
BADLO = {"dori": ("tanaav", "bhaar", "dhakka", "daayan"), "awaaz": ("kisse", "dhakka"), "garmi": ("kisse", "garam")}
HOGA = ("kam", "wahi", "zyada", "ulta")
BEECH = {"beech": 0.5, "aakhir": 1.0}
DHAKKA = {"zyada": 1.45, "kam": 0.6}
PULSE = 0.3                          # a push is as long as this part of the thing: shorter is not seen, longer has no front
SABSE_LAMBA = 0.44                   # and no longer than this in the quickest thing the slip asks of: in helium the same push is three times as long as in air
IKAI = {"lambai": "m", "tanaav": "N", "bhaar": "kg", "chaal": "m/s"}
DOOR = 25.0                          # one stuff may be this many times as quick as another; beyond it both cannot be seen on one clock
DER = 8                              # seconds on the screen
MOTA = {"dori": None, "awaaz": 8.0, "garmi": 5.5}


class ParchiError(ValueError):
    """The slip cannot be made into a game, and why, in the slip's own words."""


def _si(text, kaun: str) -> float:
    """"72 cm" -> 0.72; "300 °C" -> 300.0. A number with no unit, or with one of another kind, is refused: "60" is not a pull."""
    if kaun == "kitna":
        got = ank.read_numbers(str(text).replace("°C", " ").replace("° C", " "))
        if len(got) != 1 or "°" not in str(text):
            raise ParchiError(f"{text!r}: write a temperature, \"300 °C\"")
        return float(got[0].value)
    got = ank.read_numbers(str(text))
    want = ank.unit(IKAI[kaun])
    if len(got) != 1 or got[0].unit is None or got[0].unit.dim != want.dim:
        raise ParchiError(f"{kaun}: {text!r}: write one number with its unit, like \"{ {'lambai': '72 cm', 'tanaav': '60 N', 'bhaar': '5 g', 'chaal': '93 m/s'}[kaun]}\"")
    v = got[0].si / want.factor
    if not v > 0:
        raise ParchiError(f"{kaun}: {text!r}: more than nothing")
    return v


def dekho(p: dict) -> list:
    """What is wrong in the slip as it is written, before anything runs."""
    if p.get("schema") != SCHEMA:
        return [f"schema: {SCHEMA}"]
    kya, out = p.get("kya"), []
    if kya not in KYA:
        return [f"kya: one of {', '.join(KYA)}, not {kya!r}"]
    c, ends = p.get("cheez") or {}, p.get("sire") or []
    kaam = "garmi" if kya == "garmi" else "dhwani"

    def si(text, kaun, where):
        try:
            _si(text, kaun)
        except ParchiError as exc:
            out.append(f"{where}: {exc}")

    def stuff(naam, where):
        if padarth.kaun(naam, kaam) is None:
            out.append(f"{where}: BIE has no checked numbers for {naam!r}; it has {padarth.suchi(kaam)}")
    if not str(c.get("naam") or "").strip():
        out.append("cheez: naam")
    for k in ("lambai", "tanaav", "bhaar") if kya == "dori" else ("lambai",):
        si(c.get(k), k, "cheez")
    if kya != "dori":
        stuff(c.get("kisse"), "cheez: kisse")
    odd = set(c.get("chuna") or []) - {"lambai", "tanaav", "bhaar", "kisse"}
    if odd:
        out.append(f"cheez: chuna: {', '.join(sorted(odd))}: only what the cheez itself has")
    given = [k for k in ("lambai", "tanaav", "bhaar") if k in c and k not in (c.get("chuna") or [])]
    if given and not str(c.get("srot") or "").strip():
        out.append(f"cheez: srot: where {', '.join(given)} is given; or put it in chuna")
    if len(ends) != 2:
        out.append("sire: two, left and right")
    else:
        first, second = SIRE[kya]
        for e, may, who in ((ends[0], (first,), "left"), (ends[1], second, "right")):
            if e.get("kya") not in may:
                out.append(f"sire {who}: kya: {' or '.join(may)}, not {e.get('kya')!r}")
            if not str(e.get("naam") or "").strip() or not str(e.get("roop") or "").strip():
                out.append(f"sire {who}: naam (on the screen) and roop (how it looks, in English)")
            if e.get("kya") in ("garam", "thanda"):
                si(e.get("kitna"), "kitna", f"sire {who}")
    for n, where in (p.get("dekho") or {}).items():
        if where not in BEECH:
            out.append(f"dekho {n}: beech or aakhir")
    if p.get("gawaah"):
        if kya == "garmi":
            out.append("gawaah: a speed is of a wave; heat has none")
        else:
            si(p["gawaah"].get("chaal"), "chaal", "gawaah")
        if not str(p["gawaah"].get("srot") or "").strip():
            out.append("gawaah: srot: where the book tells it")
    if not str(p.get("pehle") or "").strip() or not str(p.get("drishya") or "").strip():
        out.append("pehle (said before the first run) and drishya (the scene in one English line)")
    if not p.get("sawaal"):
        out.append("sawaal: at least one change to ask about")
    for i, q in enumerate(p.get("sawaal") or [], 1):
        who, b = f"sawaal {i}", q.get("badlo") or {}
        if len(b) != 1 or next(iter(b), None) not in BADLO[kya]:
            out.append(f"{who}: badlo: one of {', '.join(BADLO[kya])}, and only one: with two changed nobody can say which did it")
            continue
        key, value = next(iter(b.items()))
        if key in ("tanaav", "bhaar"):
            si(value, key, who)
        elif key == "garam":
            si(value, "kitna", who)
        elif key == "kisse":
            stuff(value, f"{who}: kisse")
        elif key == "dhakka" and value not in DHAKKA:
            out.append(f"{who}: dhakka: zyada or kam")
        elif key == "daayan" and value not in ("khula", "bandha"):
            out.append(f"{who}: daayan: khula or bandha")
        if q.get("dekho") not in DEKHO[kya]:
            out.append(f"{who}: dekho: {' or '.join(DEKHO[kya])}")
        if q.get("hoga") not in HOGA:
            out.append(f"{who}: hoga: what you believe will happen: {', '.join(HOGA)}")
        if not str(q.get("srot") or "").strip():
            out.append(f"{who}: srot: the line that says so")
        if q.get("dekho") == "lautna" and len(ends) == 2 and ends[1].get("kya") == "sokhta":
            out.append(f"{who}: lautna: nothing comes back from an end that takes all")
    return out


# ---- the model ----------------------------------------------------------------------------------------------------------
def _hissa(p: dict, kisse=None) -> dict:
    c = p["cheez"]
    row = {"id": "cheez", "tak": _si(c["lambai"], "lambai")}
    if p["kya"] == "dori":
        return dict(row, tanaav=_si(c["tanaav"], "tanaav"))
    got = padarth.naap(padarth.kaun(kisse or c["kisse"], "garmi" if p["kya"] == "garmi" else "dhwani"))
    return dict(row, **got, **({"area": 1e-4} if p["kya"] == "garmi" else {}))


def _samay(model: dict) -> float:
    """How long a wave takes from end to end, by the engine's own pieces."""
    L = model["hisse"][-1]["tak"]
    g = jaal.Tukde(dict(model, sire=[{"kya": "sokhta"}] * 2, shuru={"points": [[0, 0], [L, 0]]}))
    return g.n * g.dt


def _badlo(p: dict, model: dict, q: dict) -> tuple:
    """One ask's change: ({the model's path: its value}, how the changed thing looks, how the old one looks beside it)."""
    key, value = next(iter(q["badlo"].items()))
    if key == "tanaav":
        return {"hisse.0.tanaav": _si(value, "tanaav")}, {}, {}
    if key == "bhaar":
        now = _si(value, "bhaar")
        return {"bhaar": now}, {"mota": round(min(2.1, max(0.6, (now / model["bhaar"]) ** 0.4)), 2)}, {}
    if key == "dhakka":
        return {"sire.0.kitna": model["sire"][0]["kitna"] * DHAKKA[value]}, {}, {}
    if key == "daayan":
        return {"sire.1": {"kya": value}}, {}, {}
    if key == "garam":
        return {"sire.0.kitna": _si(value, "kitna")}, {"upar": str(value)}, {"upar": str(p["sire"][0]["kitna"])}
    if p["kya"] != "garmi":
        return {"hisse.0": _hissa(p, value)}, {}, {}
    a, b = (padarth.kaun(x, "garmi") for x in (p["cheez"]["kisse"], value))
    return {"hisse.0": _hissa(p, value)}, {"dhatu": b["rang"], "upar": b["naam"]}, {"upar": a["naam"]}


def banao(p: dict) -> tuple:
    """(model, the game's asks with every path and every reading) of a slip. ParchiError with what is wrong, in its own words."""
    wrong = dekho(p)
    if wrong:
        raise ParchiError("; ".join(wrong[:6]))
    whole, c, kya, L = 0.0, p["cheez"], p["kya"], _si(p["cheez"]["lambai"], "lambai")
    model = {"schema": jaal.SCHEMA, "kahan_se": "from the left end; across it up, or along it to the right, is plus", "hisse": [_hissa(p)],
             "nishaan": {n: BEECH[w] * L for n, w in (p.get("dekho") or {}).items()}}
    if kya == "dori":
        model["bhaar"] = _si(c["bhaar"], "bhaar")
    chuna = [{"lambai": "hisse.0.tak", "tanaav": "hisse.0.tanaav", "bhaar": "bhaar"}[k] for k in c.get("chuna") or [] if k != "kisse"]
    asks = p["sawaal"]
    if kya == "garmi":
        hot, end = _si(p["sire"][0]["kitna"], "kitna"), p["sire"][1]
        low = _si(end["kitna"], "kitna") if end["kya"] == "thanda" else 25.0
        if hot <= low:
            raise ParchiError("sire: the left end is the hot one")
        model.update(sire=[{"kya": "bandha", "kitna": hot}, {"kya": "bandha", "kitna": low} if end["kya"] == "thanda" else {"kya": "khula"}], shuru={"kitna": low}, chuna=chuna + ["hisse.0.area"])
        mark = 0.5 * L if end["kya"] == "thanda" else L
        model["T"] = 1.0
        model["T"] = _garmi_samay(model, [model["hisse"][0]], mark)
    else:
        model.update(T=1.0, sire=[{"kya": "dhakka", "kitna": L / 90, "der": 1.0}, {"kya": p["sire"][1]["kya"]}], chuna=chuna + ["sire.0.kitna", "sire.0.der", "T"])
        whole = _samay(model)
        others = [(i, _samay(jaal.agar(model, b))) for i, b in enumerate((_badlo(p, model, q)[0] for q in asks), 1) if not {"sire.1", "sire.0.kitna"} & set(b)]
        for i, t in others:
            if max(t / whole, whole / t) > DOOR:
                raise ParchiError(f"sawaal {i}: one of the two is {max(t / whole, whole / t):.0f} times as quick as the other: on one clock only one of them could be seen; change it less, or take a stuff nearer to it")
        quick, slow = min([whole, *[t for _, t in others]]), max([whole, *[t for _, t in others]])
        push = min(PULSE * whole, SABSE_LAMBA * quick)
        model["sire"][0].update(der=push, kitna=L * (0.045 * push / slow if kya == "dori" else 1e-5))       # how far it is pushed is BIE's own and is enlarged anyway: small enough for the law to hold in the slowest of them
        model["T"] = (1.72 if any(q["dekho"] == "lautna" for q in asks) else 1.55) * whole
        if p.get("gawaah"):
            model["gawaah"] = [{"puch": {"kya": "raftaar", "se": 0.07 * L, "tak": 0.55 * L}, "kitna": _si(p["gawaah"]["chaal"], "chaal"), "srot": p["gawaah"]["srot"]}]
    found = jaal.jaanch(model)
    if found:
        raise ParchiError("; ".join(found[:4]))
    out = []
    for i, q in enumerate(asks, 1):
        change, look, old = _badlo(p, model, q)
        T = model["T"]
        if q["dekho"] == "garmi":
            T = _garmi_samay(model, [model["hisse"][0], jaal.agar(model, change)["hisse"][0]], mark)
            puch = {"kya": "matra", "kahan": mark, "t": T}
        elif q["dekho"] == "lautna":
            puch = {"kya": "sabse", "kahan": 0.5 * L, "t_se": 1.15 * whole}
        else:
            two = sorted(_samay(m) for m in (model, jaal.agar(model, change)))
            far = round(max(0.2, min(0.5, 0.8 * two[0] / two[1])), 3)
            puch = {"kya": "raftaar", "se": 0.05 * L, "tak": far * L}
            T = max(model["T"], 1.1 * far * two[1] + 1.2 * model["sire"][0]["der"])        # until the slower one, too, has come to the second watcher
        try:
            got = jaal.sawaal(dict(model, T=T), change, puch)
        except jaal.Galat as exc:
            raise ParchiError(f"sawaal {i}: {exc}") from None
        if got["sahi"] != q["hoga"]:
            raise ParchiError(f"sawaal {i}: you believe {q['hoga']!r} ({q['srot']}); the run comes to {got['sahi']!r} ({got['pehle']:.3g} before, {got['baad']:.3g} after). One of the two is wrong: read the line again, then the measures")
        out.append({"badlo": change, "puch": puch, "roop": look, "pehle_roop": old, **({"T": T} if T != model["T"] else {}), **{k: q[k] for k in ("kya", "poochho", "vikalp", "wajah", "galat")}})
    return model, out


def _garmi_samay(model: dict, bars: list, at: float) -> float:
    """Until the quicker of these bars has all but done what it will do at the place that is read: later all look alike, earlier none has
    changed. Each pair has its own time: copper warms in minutes, wood in days."""
    quick = max(bars, key=lambda r: r["K"] / r["garmi_m3"])
    whole = quick["tak"] ** 2 * quick["garmi_m3"] / quick["K"]
    run = jaal.chalao(dict(model, T=2 * whole, hisse=[quick]))
    lo, hi = model["shuru"]["kitna"], run.u_par(at, 2 * whole)
    return next(t for t, v in zip(run.t, run.samay_par(at)) if v >= lo + 0.8 * (hi - lo))


# ---- the game, and the picture ------------------------------------------------------------------------------------------
def form(p: dict, kahan: dict | None = None, picture: str = "", **aur) -> dict:
    """The slip as a ``jaal_khel`` form; ``kahan``: the way on the picture (``jagah``), a plain one when there is no picture yet."""
    model, asks = banao(p)
    roop = {"dori": "dori", "awaaz": "parat", "garmi": "taap"}[p["kya"]]
    look = {"roop": roop, "naam": p["cheez"]["naam"], "kahan": kahan or {"se": [18, 52], "tak": [84, 52]}, "kadam": [{"tak": model["T"], "der": DER}],
            "nishaan": {n: {"naam": n, "ny": {"dori": 12, "taap": 7}.get(roop, -8)} for n in p.get("dekho") or {}}}
    if MOTA[p["kya"]]:
        look["mota"] = MOTA[p["kya"]]
    if roop == "taap":
        row = padarth.kaun(p["cheez"]["kisse"], "garmi")
        look.update(dhatu=row["rang"], upar=row["naam"])
    look.update(aur)
    return {"schema": jaal_khel.SCHEMA, "naam": p["naam"], "model": model, "world": {"picture": picture} if picture else {}, "pehle": p["pehle"], "dikhao": look, "sawaal": asks}


def hukm(p: dict) -> str:
    """The order for the slip's picture, in plain English for the picture maker."""
    left, right = p["sire"]
    way = {"dori": "a rope", "awaaz": "a crowd of small balls", "garmi": "two straight bars, one above the other"}[p["kya"]]
    more = {"dori": "The left thing's hold and the right thing's near side are at the same height, a little below the middle of the picture.",
            "awaaz": f"Between them lies {p['cheez']['kahan']}, level, clear and empty inside, from one to the other, a little below the middle of the picture." if p["cheez"].get("kahan") else "They face each other at one height, a little below the middle of the picture.",
            "garmi": "The left thing's hot mouth is wide enough, up and down, to take both bars (a fifth of the picture's height), a little below the middle of the picture."}[p["kya"]]
    return "\n".join([f"One picture, 16:9, real-looking, for a lesson: {p['drishya'].strip()}.",
                      "It is a stage: code will draw " + way + " over it, going level from the left thing to the right one. So:",
                      *(f"- {side} EDGE, whole, with a clear outline: {e['naam']}: {e['roop']}" + (f" ({e['kahan']} is well seen, and turned to the middle)" if e.get("kahan") else "") for side, e in (("LEFT", left), ("RIGHT", right))),
                      f"- BETWEEN THEM, for more than half of the picture's width: nothing at all but a plain, even, quiet background, neither very bright nor very dark. {more}",
                      f"DO NOT paint: {way}, {p['cheez']['naam']}, any string, wire, bar, wave, arrow, letter, number, label or glow. The scene fills the picture from edge to edge."])


def _chhuta(end: dict) -> str:
    return str(end.get("kahan") or end["naam"])


def jagah(p: dict, world: dict) -> dict:
    """The way of the thing on this picture: from the right side of what stands at the left end to the near side of what stands at the right;
    ``mota`` too, when it goes inside something painted."""
    left, right = (jaal_drishya.gher(world, _chhuta(e)) for e in p["sire"])
    gone = [_chhuta(e) for e, r in zip(p["sire"], (left, right)) if not r]
    if gone:
        raise ParchiError(f"{', '.join(gone)}: not found on the picture's map")
    inside = jaal_drishya.gher(world, p["cheez"].get("kahan"))
    if p["cheez"].get("kahan") and not inside:
        raise ParchiError(f"{p['cheez']['kahan']}: not found on the picture's map")
    if inside:
        lo, hi = (f(q[1] for q in inside) for f in (min, max))
        x1, x2 = min(q[0] for q in inside), max(q[0] for q in inside)
        if x2 - x1 < 45:
            raise ParchiError(f"{p['cheez']['kahan']} is {x2 - x1:.0f} of the picture's width; it needs 45")
        return {"se": [round(x1 + 1, 2), round((lo + hi) / 2, 2)], "tak": [round(x2 - 1, 2), round((lo + hi) / 2, 2)], "mota": round(0.78 * (hi - lo) * vastu.HIGH / 100, 2)}
    x1, x2 = max(q[0] for q in left), min(q[0] for q in right)
    tall = lambda poly, x: [q[1] for q in poly if abs(q[0] - x) < 0.25 * (max(a[0] for a in poly) - min(a[0] for a in poly)) + 0.5]
    ys = tall(left, x1)
    y = (min(ys) + max(ys)) / 2
    if x2 - x1 < 45:
        raise ParchiError(f"the open way between {p['sire'][0]['naam']} and {p['sire'][1]['naam']} is {x2 - x1:.0f} of the picture's width; it needs 45")
    hold = tall(right, x2)
    if not min(hold) - 6 <= y <= max(hold) + 6:
        raise ParchiError(f"{p['sire'][1]['naam']} does not stand at the height of {p['sire'][0]['naam']}: a level way misses it")
    return {"se": [round(x1 - 0.6, 2), round(y, 2)], "tak": [round(x2 + 0.6, 2), round(y, 2)]}


def srot_jaanch(p: dict, points: dict | None) -> list:
    """Does the line an ask rests on speak of it? As ``dhaara_parchi.srot_jaanch``: "<teaching point> line <n>" of the script, or "kitab: <where>"."""
    if points is None:
        return []
    out = []
    for where, said in [("cheez", p["cheez"].get("srot")), ("gawaah", (p.get("gawaah") or {}).get("srot"))] + [(f"sawaal {i}", q["srot"]) for i, q in enumerate(p["sawaal"], 1)]:
        if not str(said or "").strip():
            continue
        found = dp.LINE.match(str(said))
        if not found:
            if not str(said).lower().strip().startswith("kitab:"):
                out.append(f"{where}: srot is \"<teaching point> line <n>\" of the script, or \"kitab: <where>\"")
        elif not 1 <= int(found.group(2)) <= len(points.get(found.group(1)) or []):
            out.append(f"{where}: {said!r}: no such line")
    return out


def bina_tasveer(p: dict, points: dict | None = None) -> tuple:
    """({the slip, the picture to be ordered, the game's steps}, problems): all that can be made and proved before a picture is drawn."""
    try:
        f = form(p)
    except (ParchiError, jaal.Galat) as exc:
        return None, [str(exc)]
    found = srot_jaanch(p, points) + jaal_khel.problems(f)
    if found:
        return None, found
    return {"schema": SCHEMA, "point": str(p.get("point") or ""), "naam": str(p.get("naam") or ""), "parchi": p, "hukm": hukm(p), "kadam": jaal_khel.banao(f)["kadam"]}, []


def dhakka(p: dict, image, mask) -> tuple:
    """What pushes the first end, cut out of its own picture so that it goes with that end: ({"hissa", "box"} for ``jaal_drishya``, the cut part,
    the picture with its hole filled). ``mask``: the eyes' own cut of it; the cutting and the filling are ``picture_parts``."""
    from . import picture_parts
    part, box = picture_parts.layer(image, mask)
    return {"hissa": _chhuta(p["sire"][0]), "box": [round(float(v), 3) for v in (box[0], box[1], box[2] - box[0], box[3] - box[1])]}, part, picture_parts.plate(image, [mask], shade=0.96)      # it stands before a wall or the sky, not over a pit


def tasveer_jaanch(p: dict, world: dict) -> list:
    """Will this picture carry the slip's run? What is said here goes to the picture maker as it is."""
    try:
        jagah(p, world)
        return []
    except ParchiError as exc:
        return [str(exc)]


def jagahen(p: dict) -> list:
    """The names the eyes must find on the picture."""
    return [n for n in [*(_chhuta(e) for e in p["sire"]), p["cheez"].get("kahan")] if n]


def khel(p: dict, world: dict, **aur) -> dict:
    """The slip's game on its picture."""
    way = jagah(p, world)
    return jaal_khel.banao(form(p, {k: way[k] for k in ("se", "tak")}, str(world.get("picture") or ""), **dict({"mota": way["mota"]} if "mota" in way else {}, **aur)))
