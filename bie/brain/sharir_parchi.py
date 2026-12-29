"""The writer's short slip for one person who walks, stops, pushes or jumps (``bie.sharir-parchi/1``), and code's making of its model and its
game (29 December 2026).

What needs a mind: which doing shows the point, what is changed, what the child would wrongly think, and why it is so. What needs none: how
long a step is, what friction ice has, which angle a knee takes, which choice is right. So the slip is:

- ``kaun``: "ladka" or "ladki": the two puppets of all BIE's books (``sharir_drishya``), 1.5 m and 42 kg: chosen, and never said as the book's;
- ``karta``: "chalta" (three steps), "rukta" (comes walking and stops on one foot), "dhakelta" (pushes a thing along), "koodta" (straight up);
- ``zameen``: the ground under his feet, by name (``padarth.FARSH``: its friction is BIE's and has its source); a thing he pushes keeps its own friction
  when the ground under him is changed;
- ``cheez``: only for "dhakelta": {"naam", "vazan": "18 kg", "kisse": "lakdi" | "dhaatu", "srot" where that weight is given, or "chuna": true};
- ``pehle``: what is said before the first run;
- ``sawaal``: each {"badlo": {ONE of zameen: another name, pair: "neeche" (only rukta: the foot is put beneath him, not ahead), vazan: "30 kg"},
  "kya": the change in words, "poochho", "dekho": "aage" (how far he goes) | "gira" (does he fall) | "cheez" (how far the thing goes) | "upar" (how high),
  "hoga": what the source says happens ("nahi", "kam", "wahi", "zyada", "gira"), "srot": the line that says so, "vikalp", "wajah", "galat"}.

``hoga`` is the witness: the run says what happens, and when it is not what the writer believes, the slip goes back with both. The pictures are
ordered once and serve every book: a puppet's parts (``sharir_drishya.hukm``) and a ground (``hukm_zameen``). No AI is asked."""
from __future__ import annotations

from . import ank
from . import dhaara_parchi as dp
from . import sharir_drishya as sd
from . import sharir_khel as sk
from .saancha import padarth, sharir

SCHEMA = "bie.sharir-parchi/1"
KAAM = {"chalta": {"kya": "chalna", "kadam": 3, "lambai": 0.5, "samay": 0.9}, "rukta": {"kya": "rukna", "chaal": 1.4},
        "dhakelta": {"kya": "dhakelna", "kadam": 3, "lambai": 0.32, "samay": 1.0}, "koodta": {"kya": "kood", "neeche": 0.42, "samay": 0.26}}
BADLO = {"chalta": ("zameen",), "rukta": ("zameen", "pair"), "dhakelta": ("zameen", "vazan"), "koodta": ("zameen",)}
DEKHO = {"chalta": ("aage", "gira"), "rukta": ("aage", "gira"), "dhakelta": ("cheez", "gira"), "koodta": ("upar",)}
HOGA = ("nahi", "kam", "wahi", "zyada", "gira")
KAD, BHAAR = 1.5, 42                            # m, kg: the two puppets


class ParchiError(ValueError):
    """The slip cannot be made into a game, and why, in the slip's own words."""


def _kg(text) -> float:
    got = ank.read_numbers(str(text))
    want = ank.unit("kg")
    if len(got) != 1 or got[0].unit is None or got[0].unit.dim != want.dim:
        raise ParchiError(f"vazan: {text!r}: write one number with its unit, like \"18 kg\"")
    return got[0].si / want.factor


def dekho(p: dict) -> list:
    """What is wrong in the slip as it is written, before anything runs."""
    if p.get("schema") != SCHEMA:
        return [f"schema: {SCHEMA}"]
    out, karta, said = [], p.get("karta"), lambda x: bool(str(x or "").strip())
    if karta not in KAAM:
        return [f"karta: one of {', '.join(KAAM)}, not {karta!r}"]
    if p.get("kaun") not in sd.PUTLE:
        out.append(f"kaun: {' or '.join(sd.PUTLE)}")

    def ground(naam, where):
        if padarth.farsh(naam) is None:
            out.append(f"{where}: BIE has no checked friction for {naam!r}; it has {', '.join(padarth.FARSH)}")

    def weight(text, where):
        try:
            if not 1 <= _kg(text) <= 60:
                out.append(f"{where}: vazan: a thing of 1 to 60 kg can be pushed by one of 42 kg")
        except ParchiError as exc:
            out.append(f"{where}: {exc}")
    ground(p.get("zameen"), "zameen")
    if not said(p.get("naam")) or not said(p.get("pehle")):
        out.append("naam, and pehle (said before the first run)")
    c = p.get("cheez")
    if karta == "dhakelta":
        if not isinstance(c, dict) or not said(c.get("naam")):
            out.append("cheez: what is pushed: naam, vazan, kisse")
        else:
            weight(c.get("vazan"), "cheez")
            if c.get("kisse") not in padarth.RAGAD:
                out.append(f"cheez: kisse: what it is of: {' or '.join(padarth.RAGAD)}")
            if not said(c.get("srot")) and c.get("chuna") is not True:
                out.append("cheez: srot: where its vazan is given; or \"chuna\": true when no source gives it")
    elif c:
        out.append(f"cheez: only one who is dhakelta has a thing under his hands, not one who is {karta}")
    if not p.get("sawaal"):
        out.append("sawaal: at least one change to ask about")
    for i, q in enumerate(p.get("sawaal") or [], 1):
        who, b = f"sawaal {i}", q.get("badlo") or {}
        gone = [x for x in ("kya", "poochho", "srot", "vikalp", "wajah", "galat") if not q.get(x)]
        if gone:
            out.append(f"{who}: {', '.join(gone)} missing")
        if len(b) != 1 or next(iter(b), None) not in BADLO[karta]:
            out.append(f"{who}: badlo: one of {', '.join(BADLO[karta])}, and only one: with two changed nobody can say which did it")
            continue
        key, value = next(iter(b.items()))
        if key == "zameen":
            ground(value, f"{who}: zameen")
            if value == p.get("zameen"):
                out.append(f"{who}: zameen: the same ground is no change")
        elif key == "vazan":
            weight(value, who)
        elif value != "neeche":
            out.append(f"{who}: pair: neeche")
        if q.get("dekho") not in DEKHO[karta]:
            out.append(f"{who}: dekho: {' or '.join(DEKHO[karta])}")
        if q.get("hoga") not in HOGA:
            out.append(f"{who}: hoga: what you believe will happen: {', '.join(HOGA)}")
    return out


def _zameen(naam: str) -> dict:
    row = padarth.farsh(naam)
    return {"pakad": row["pakad"], "ghisav": row["ghisav"]}


def form(p: dict) -> dict:
    """The slip as a ``sharir_khel`` form. ParchiError with what is wrong, in its own words."""
    wrong = dekho(p)
    if wrong:
        raise ParchiError("; ".join(wrong[:6]))
    look = lambda naam: {"naam": padarth.farsh(naam)["naam"], "tasveer": padarth.farsh(naam)["id"]}
    model = {"schema": sharir.SCHEMA, "sharir": {"oonchai": KAD, "vazan": BHAAR}, "zameen": _zameen(p["zameen"]), "kaam": [dict(KAAM[p["karta"]])],
             "kahan_se": "where his middle was when the run began", "chuna": ["sharir.oonchai", "sharir.vazan", "kaam.0"]}
    if p.get("cheez"):
        grip, rub = padarth.RAGAD[p["cheez"]["kisse"]]
        model["cheez"] = {"mass": _kg(p["cheez"]["vazan"]), "pakad": grip, "ghisav": rub}
    asks = []
    for q in p["sawaal"]:
        key, value = next(iter(q["badlo"].items()))
        change = {"zameen": lambda: {f"zameen.{k}": v for k, v in _zameen(value).items()}, "vazan": lambda: {"cheez.mass": _kg(value)}, "pair": lambda: {"kaam.0.aage": 0.03}}[key]()
        asks.append({"badlo": change, "naam": {"zameen": lambda: f"Pair {look(value)['naam'][0].lower()}{look(value)['naam'][1:]} par" if p.get("cheez") else look(value)["naam"], "vazan": lambda: f"{p['cheez']['naam']}: {value}", "pair": lambda: "Pair theek neeche"}[key](), **({"zameen": look(value)} if key == "zameen" else {}),
                     "puch": {"kya": "uthaan" if q["dekho"] == "upar" else q["dekho"]}, **{k: q[k] for k in ("kya", "poochho", "vikalp", "wajah", "galat")}})
    return {"schema": sk.SCHEMA, "naam": p["naam"], "kaun": p["kaun"], "zameen": look(p["zameen"]), "model": model, "pehle": p["pehle"], "sawaal": asks}


def bina_tasveer(p: dict, points: dict | None = None) -> tuple:
    """({the slip, the pictures it needs, the game's steps}, problems): all that can be made and proved before a picture is drawn."""
    try:
        f = form(p)
        old = sk.daud(f["model"])
        for i, (q, ask) in enumerate(zip(p["sawaal"], f["sawaal"]), 1):
            new = sk.daud(sk.badla(f["model"], ask["badlo"]))
            got = sk.sahi(old, new, ask["puch"])
            if got != q["hoga"]:
                was, now = (sharir.nikalo(r, ask["puch"])["value"] for r in (old, new))
                say = lambda v: "he does not fall" if v is None and q["dekho"] == "gira" else f"{v:.2f}"
                raise ParchiError(f"sawaal {i}: you believe {q['hoga']!r} ({q['srot']}); the run comes to {got!r} ({say(was)} before, {say(now)} after). One of the two is wrong: read the line again, then the ground")
    except (ParchiError, sharir.Galat) as exc:
        return None, [str(exc)]
    found = srot_jaanch(p, points) + sk.problems(f)
    if found:
        return None, found
    need = {"putla:" + p["kaun"]: sd.hukm(p["kaun"]), **{"zameen:" + g["tasveer"]: hukm_zameen(g["tasveer"]) for g in [f["zameen"]] + [a["zameen"] for a in f["sawaal"] if a.get("zameen")]}}
    return {"schema": SCHEMA, "point": str(p.get("point") or ""), "naam": str(p["naam"]), "parchi": p, "hukm": need, "kadam": sk.banao(f)["kadam"]}, []


def srot_jaanch(p: dict, points: dict | None) -> list:
    """Does the line an ask rests on stand in the script? "<teaching point> line <n>", or "kitab: <where>"."""
    if points is None:
        return []
    out = []
    for where, said in [("cheez", (p.get("cheez") or {}).get("srot"))] + [(f"sawaal {i}", q["srot"]) for i, q in enumerate(p["sawaal"], 1)]:
        if not str(said or "").strip():
            continue
        found = dp.LINE.match(str(said))
        if not found:
            if not str(said).lower().strip().startswith("kitab:"):
                out.append(f"{where}: srot is \"<teaching point> line <n>\" of the script, or \"kitab: <where>\"")
        elif not 1 <= int(found.group(2)) <= len(points.get(found.group(1)) or []):
            out.append(f"{where}: {said!r}: no such line")
    return out


def hukm_zameen(naam: str) -> str:
    """The order for a ground's picture: one for all books."""
    row = padarth.farsh(naam)
    if row is None:
        raise ParchiError(f"no such ground: {naam!r}")
    return "\n".join([f"One picture, 16:9, real-looking, for a lesson: {row['roop']}, seen from the side at a standing child's eye height, soft even daylight.",
                      "It is an empty stage: code will put a walking puppet on it. So:",
                      "- The ground begins at ONE straight, exactly level line that goes from the left edge to the right edge, three quarters of the way down the picture, and from that line it fills everything to the bottom edge, flat, the same all along.",
                      "- Above that line only what is far away, quiet and a little soft; nothing stands on the ground, and nothing crosses the line.",
                      "DO NOT paint: people, animals, vehicles, posts, letters, numbers, labels, arrows, frames."])
