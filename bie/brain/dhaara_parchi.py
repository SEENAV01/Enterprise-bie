"""The writer's short slip for a process on a picture (``bie.dhaara-parchi/1``), and code's making of its whole model (29 December 2026).

A model of flows (``dhaara``) asks for units, rates, ledgers, step sizes and from where each number is measured: some 6,000 letters for
four parts of one sac, most of them bookkeeping. What needs a mind is little: what there is, where it is, who takes what and gives
what, how many a carrier can hold, and what the book says comes of it. That is the slip:

- ``cheez``: {"H⁺": {"nishan": "+", "rang": "red"}}: the kinds of thing, by the name the voice says;
- ``jagah``: {"lumen": {"naam": "Lumen", "kahan": the place's name on the picture's map, "hai": {"H⁺": 2}, "seat": {"e⁻": 4}, "chhota": true for a small carrier}}: the places,
  what is in each at the start (as many as are drawn; 0 for what only comes there), and how many a carrier can hold; no ``kahan``: it is not drawn (what goes away);
- ``hisse``: [{"naam": "PS II", "kahan": ..., "leta": {"H₂O@lumen": 2}, "deta": {"H⁺@lumen": 4}, "kab": {"kya": "Ca²⁺@cytosol", "se": ">", "itna": 5},
  "bina": ["roshni"], "tez": 1, "srot": where the book says it}]: the parts, each with what it takes and gives in one turn; ``kab`` opens it
  only while some other thing is many or few; ``tez``: twice or half as fast as the rest, when the book says so;
- ``sach``: [{"kya": "H⁺@lumen", "hota": "badhta" | "ghatta" | "utna hi", "srot": "..."}]: what the book says is so when it has run;
- ``ruke``: [{"band": "PS I", "ruka": ["FNR"], "chala": [], "srot": "..."}]: what the book says stops, or goes on, when a part is shut (when it says).
- ``chalta`` {"jagah": the open place it goes through, "roop": "protein" | "anu" | "gola" | "thaali" | "goli", "rang"}: a small body that itself carries one thing from one place to the next (a carrier in a membrane, a
  porter): code draws it and it is seen to come, take, go, give and return; a part's ``kahan`` is only for what stands still. ``samooh`` {"kadi": {"naam", "hisse": [names]}}: one name for several parts together;
- ``star`` {"naam", "of", "upar", "neeche", "kahan": {a place or part: a height}, "srot"}: a scale the lines speak of (energy, a price, a pressure; ``girta`` where a thing comes down it by itself): it is shown beside the world as a graph, with the same thing on it;
  ``nm`` on a place of light: its wavelength, from which code has its colour;
- some do not stand between two places but go from one to the other: ``gaadi`` {"kitni": 2, "bhaar": 4, "rukti": false} (a cart, a blood cell; one that does not wait goes on
  empty or full); ``chalata``: ["RBC"]: a part that only drives those (a heart); ``band_nahi``: never shut itself, only asked how it fares (the families at the end);
- ``duniya``: "jeeti": what can be seen with bare eyes is shown as it is, carts and people going about (``jeeti``), each place and mover with its ``roop`` from BIE's own things;
  ``mashine`` {"banta": "packet", "kitne": 6, "se": "doodh"}: a part that is seen at its work: a can poured in, six packets, a full crate;
- ``ginti``: how many of what comes from outside make one of what comes out (``ghatna_ginti``): the child says a number, then sends them one by one; a thing with
  ``tikta`` false (light) is gone when nothing takes it;
- ``paar``: true or the measure the book names ("partial pressure"), on a part that is a wall one thing goes across by itself: it takes nothing and gives nothing, and is not said to;
- ``raaste``: two ways by which one thing comes to one place ([{"hissa", "kya": "H⁺@lumen", "naam", "bol": [...]}]): the tour follows that thing, and the child is asked which way stops first;
- ``ling`` "f", ``bahut`` (the plural), ``tirchha`` (the form before "mein" and "ka"), ``par``: how a name is said.

Code makes the model: a carrier's empty seats are things too (a full one takes no more, so a jam goes back up the chain), a part runs on
all it takes, the rates are set so that every part works and the store is most of the way used when the run ends. They are BIE's
choice, so no number of time or speed is ever written on the screen. Then the slip is held to what does not come from it: each part's turn
is an equation BIE's ledger can weigh (``hisaab.balance``: atoms and charge), the run must do what ``sach`` and ``ruke`` say, and the
picture's own checks (``dhaara_drishya.jaanch``) must pass. That model is a film's; the game (``bina_tasveer``, ``khel``) runs the same slip as a world of separate things (``ghatna_khel``). What no try can mend goes back to the writer in one sentence. No AI is asked.

The picture is asked for from the slip too (``hukm``): which places are open and how much each must hold, which parts stand between which places,
that nothing that moves is painted. A picture made for a film shows a thing; this one has to work, and ``tasveer_jaanch`` says whether it does: every
place and part found by the eyes, each part touching what it carries between. ``drishya`` (the scene in a line) and each place's and part's ``roop``
(how it looks) are the writer's."""
from __future__ import annotations

import re

from . import dhaara_drishya as dd
from . import hisaab, pind
from .saancha import dhaara

SCHEMA = "bie.dhaara-parchi/1"
T, STEPS = 30.0, 600                 # the model's own seconds; nobody is told of them
KHARCH = 0.72                        # how much of the store that runs out first is used when the run ends, about
BACHE = (0.2, 0.42)                  # and how much of it may be left: the least and the most
TRY = 40
TEER = re.compile(r"(?i)\b(teer|teeron|arrows?)\b")      # the book's figure shows a step by an arrow; a world has no arrows in it (job bi3-c: "Mudi teer" took an electron)
ANDAR = re.compile(r"(?i)\binside\b|\bwithin\b")
BHEETAR = re.compile(r"(?i)\b(?:inside|within|(?:in|at) the (?:middle|heart|centre|center|core|foot|top|bottom) of|deep in)\b")      # what stands in a part itself, when that part's own name follows


ROSHNI_KI = re.compile(r"(?i)\b(?:light|sunlight|beams?|rays?|photons?)\b")
KATAAR_KI = re.compile(r"(?i)[,;:]?\s*(?:\b(?:standing|laid out|arranged|seen)\s+)?(?:\bfrom\s+)?\b(?:left to right|right to left|top to bottom|in a (?:row|line))\b")      # a scene told as a row: a cycle's bodies stand in a ring (gol_jamaav)


def bheetar(p: dict) -> dict:
    """{a part's name on the picture: the places that stand inside it}: a place whose own words say that it is in a part that takes from it or gives to it."""
    out: dict = {}
    for n, r in p["jagah"].items():
        said = str(r.get("roop") or "")
        if not r.get("kahan"):
            continue
        m = BHEETAR.search(said)
        for h in p["hisse"]:
            name = _first(h["kahan"]) if h.get("kahan") else ""
            near = any(_todo(k)[1] == n for k in [*(h.get("leta") or {}), *(h.get("deta") or {})] if "@" in str(k))
            if name and near and (m and re.search(rf"(?i)(?<!\w){re.escape(name)}(?!\w)", said[m.start():]) or re.search(rf"(?i)\bin (?:the )?{re.escape(name)}(?!\w)", said)):
                out.setdefault(name, []).append(n)
                break
    return out
HOTA = ("badhta", "ghatta", "utna hi")
SUPER = {"⁺": 1, "⁻": -1}


# What code reads of a slip. A word it does not know was left out in silence, and the world that then ran was not the one meant (Kaam 22's caravan: "most", how much one can carry, was dropped, and 128 of
# its 132 wins were none).
KHAANE = {
    "upar": "schema point points id tab naam drishya cheez jagah hisse sach ruke raaste ginti duniya samooh star bolte galat",
    "cheez": "naam nishan rang bahut ling tirchha roop tikta roshni",
    "jagah": "naam kahan roop hai seat chhota ling par tirchha bahut paas kaun khula nm",
    "hissa": "naam kahan roop leta deta kab bina tez srot gaadi chalata band_nahi mashine paar ling bahut tirchha par ghoomta khulta sirf_dikhao dwar kam_zyada kaun chalta nm",
    "chalta": "jagah roop rang r", "star": "naam of upar neeche upar_bhi neeche_bhi kahan srot girta", "samooh": "naam hisse",
    "gaadi": "kitni bhaar rukti laad chal roop rang", "mashine": "banta kitne se", "kab": "kya se itna",
    "sach": "kya hota srot", "ruke": "band ruka chala srot", "raaste": "hissa kya naam bol", "ginti": "do bane kitne jawab srot",
}
KHAANE = {k: frozenset(v.split()) for k, v in KHAANE.items()}
APNE = {"upar": ("disha",)}                          # what code writes into a slip itself before its picture is ordered (``gol_jamaav.disha``); no writer is told of it
GINA = {"upar": ("gina",), "hissa": ("saath",)}      # what code itself writes into the slip of a world that it lays out to be counted (``ghatna_gina``); no writer is told of these


def anjaan(p: dict) -> list:
    """Every word of the slip that nobody reads."""
    rows = [("the slip", "upar", p), *((f"{w} {n}", w, r) for w in ("cheez", "jagah") for n, r in (p.get(w) or {}).items()),
            *((f"hissa {h.get('naam')}", "hissa", h) for h in p.get("hisse") or []), *((f"hissa {h.get('naam')}: {w}", w, h.get(w)) for h in p.get("hisse") or [] for w in ("gaadi", "mashine", "kab", "chalta")),
            *((f"{w} {i}", w, r) for w in ("sach", "ruke", "raaste") if isinstance(p.get(w), list) for i, r in enumerate(p[w], 1)), ("ginti", "ginti", p.get("ginti")), ("star", "star", p.get("star")), *((f"samooh {n}", "samooh", r) for n, r in (p.get("samooh") or {}).items())]
    return [f"{where}: code does not know {', '.join(map(repr, odd))} and would leave it out in silence, so the world would not be the one you mean; say it with the words of the form ({', '.join(sorted(KHAANE[kind]))}), "
            "or, when the point hangs on it and no word of the form tells it, do not write a chain for this point"
            for where, kind, row in rows if isinstance(row, dict) for odd in [sorted(str(k) for k in row if k not in KHAANE[kind] and k not in APNE.get(kind, ()) and not (p.get("gina") is True and k in GINA.get(kind, ())))] if odd]


class ParchiError(ValueError):
    """The slip cannot be made into a run, and why, in the slip's own words."""


def _todo(key: str) -> tuple:
    thing, sep, place = str(key).partition("@")
    if not sep or not thing.strip() or not place.strip():
        raise ParchiError(f"{key!r}: write a thing at a place, \"H⁺@lumen\"")
    return thing.strip(), place.strip()


def _charge(thing: str) -> int:
    found = re.search(r"([²³⁴]?)([⁺⁻])$", thing)
    return ({"": 1, "²": 2, "³": 3, "⁴": 4}[found.group(1)] * SUPER[found.group(2)]) if found else 0


def dekho(p: dict) -> list:
    """What is wrong in the slip as it is written, before anything runs."""
    out = []
    if p.get("schema") != SCHEMA:
        return [f"schema: {SCHEMA}"]
    things, places, parts = p.get("cheez") or {}, p.get("jagah") or {}, p.get("hisse") or []
    if len(parts) < 2 or not things or not places:
        return ["cheez, jagah and at least two hisse"]
    out += anjaan(p)

    def known(key, where):
        try:
            thing, place = _todo(key)
        except ParchiError as exc:
            out.append(f"{where}: {exc}")
            return
        if thing not in things:
            out.append(f"{where}: {thing!r} is not in cheez")
        if place not in places:
            out.append(f"{where}: {place!r} is not in jagah")
        elif thing not in {**(places[place].get("hai") or {}), **(places[place].get("seat") or {})}:
            out.append(f"{where}: {place} does not say that {thing} can be there; give it in hai (0 when there is none at first) or in seat")
    for name, row in places.items():
        for what in ("hai", "seat"):
            for thing, many in (row.get(what) or {}).items():
                if thing not in things:
                    out.append(f"jagah {name}: {thing!r} is not in cheez")
                elif isinstance(many, bool) or not isinstance(many, int) or not (0 if what == "hai" else 1) <= many <= dd.MOST_KAN:
                    out.append(f"jagah {name}: {what} is a whole number of drawn things, up to {dd.MOST_KAN}")
        if any((row.get("hai") or {}).get(t, 0) > n for t, n in (row.get("seat") or {}).items()):
            out.append(f"jagah {name}: more in it than its seats")
    names = [str(h.get("naam") or "") for h in parts]
    if len(set(names)) < len(names) or "" in names:
        out.append("hisse: each part has its own naam")
    for name in names:                                               # "Cytochrome kadi ne Kadi se electron liya": who took it, and from whom?
        same = next((str(r.get("naam") or n) for n, r in places.items() if (r.get("kahan") or r.get("roop") or r.get("paas")) and str(r.get("naam") or n).lower().split() == name.lower().split()[-1:]), None)
        if same:
            out.append(f"hissa {name}: a place is called {same!r}: the voice says both in one sentence, and a child cannot tell them apart; call them by two different words")
    for h in parts:
        where = f"hissa {h.get('naam')}"
        drives = h.get("chalata")
        if drives:                                                   # it takes and gives nothing: it makes others go
            out += [f"{where}: chalata: {n!r} is no hissa with gaadi" for n in drives if not any(q.get("naam") == n and q.get("gaadi") for q in parts)]
        elif not h.get("leta") or not h.get("deta"):
            out.append(f"{where}: leta and deta: what it takes and what it gives")
        for side in ("leta", "deta"):
            for key, n in (h.get(side) or {}).items():
                known(key, where)
                if isinstance(n, bool) or not isinstance(n, int) or not 1 <= n <= dd.MOST_EK_SAATH:
                    out.append(f"{where}: {key}: a whole number of things in one turn, 1 to {dd.MOST_EK_SAATH}")
        if h.get("gaadi"):
            g = h["gaadi"]
            if not isinstance(g, dict) or not all(isinstance(g.get(k, 1), int) and not isinstance(g.get(k, 1), bool) and lo <= g.get(k, 1) <= hi for k, lo, hi in (("kitni", 1, 4), ("bhaar", 1, 6))) or len(h.get("leta") or {}) != 1 or len(h.get("deta") or {}) != 1:
                out.append(f"{where}: gaadi: {{\"kitni\": 1 to 4 of them, \"bhaar\": 1 to 6 things on one}}, and one thing from one place to one place")
            elif g.get("roop") is not None and g["roop"] not in pind.ROOP:
                out.append(f"{where}: gaadi: roop is one of {', '.join(pind.ROOP)}")
        if h.get("paar"):
            things_of = [[_todo(k)[0] for k in (h.get(side) or {}) if "@" in str(k)] for side in ("leta", "deta")]
            if not (h["paar"] is True or isinstance(h["paar"], str) and h["paar"].strip()) or h.get("gaadi") or h.get("mashine") or things_of[0] != things_of[1] or len(things_of[0]) != 1 or [*(h.get("leta") or {}).values(), *(h.get("deta") or {}).values()] != [1, 1]:
                out.append(f"{where}: paar: true, or the measure the book names (\"partial pressure\"), on a wall that ONE thing goes across by itself: the same thing in leta and deta, 1 and 1")
        if h.get("mashine") is not None:
            g = h["mashine"]
            if p.get("duniya") != "jeeti" or h.get("gaadi") or not isinstance(g, dict) or not str(g.get("banta") or "").strip() or not isinstance(g.get("kitne"), int) or isinstance(g.get("kitne"), bool) or not 2 <= g["kitne"] <= 6 or list((h.get("leta") or {}).values()) != [1] or list((h.get("deta") or {}).values()) != [1]:
                out.append(f"{where}: mashine: in a jeeti world, one that stands: {{\"banta\": what the small pieces are called, \"kitne\": 2 to 6 of them fill what it gives, \"se\": what is in what it takes}}, and it takes one thing and gives one")
        if TEER.search(f"{h.get('naam') or ''} {h.get('roop') or ''}"):
            out.append(f"{where}: a part is the thing that does the work (a carrier, an enzyme, a cart, a worker), never an arrow of the book's figure: name who takes and gives there, and draw him")
        if h.get("bina") is not None and (not isinstance(h["bina"], list) or set(map(str, h["bina"])) - {"roshni"} or h.get("gaadi")):
            out.append(f"{where}: bina: [\"roshni\"], what it cannot work without and nobody counts; everything else it takes stands in leta")
        if h.get("ghoomta") is not None and (not isinstance(h["ghoomta"], list) or not all(isinstance(n, str) and n.strip() for n in h["ghoomta"]) or p.get("duniya") == "jeeti" or h.get("gaadi")):
            out.append(f"{where}: ghoomta: the names of those pieces of it on the picture that turn while it works, seen from their side")
        if h.get("khulta") is not None and (not isinstance(h["khulta"], list) or not 1 <= len(h["khulta"]) <= 8 or not all(isinstance(n, str) and n.strip() for n in h["khulta"]) or p.get("duniya") == "jeeti" or h.get("gaadi") or h.get("chalta")):
            out.append(f"{where}: khulta: the names of those pieces of it on the picture that open to let a thing through and close behind it (the two leaves of a valve, the gate of a channel; three or more: the petals of a ring, seen from above)")
        if set(h.get("leta") or {}) & set(h.get("deta") or {}):
            out.append(f"{where}: it takes and gives one thing at one place; write only what is left of it")
        if not str(h.get("srot") or "").strip():
            out.append(f"{where}: srot: where the book says it")
        if h.get("kab"):
            known(h["kab"].get("kya"), where)
            if h["kab"].get("se") not in dhaara.ULTA or not isinstance(h["kab"].get("itna"), (int, float)):
                out.append(f"{where}: kab: {{\"kya\": a thing at a place, \"se\": > or <, \"itna\": how many}}")
    out += _chalte(p, known) + _star(p)
    if p.get("bolte") is not None:
        ok = set(places) | set(things) | {str(h.get("naam")) for h in parts} | set(p.get("samooh") or {}) | ({"star"} if p.get("star") else set())
        out += ["bolte: {\"<a name of the film's form>\": the key of a place, a part's naam, a samooh's key, a thing, \"star\", or null}"] if not isinstance(p["bolte"], dict) else [f"bolte {n!r}: {w!r} is no place, part, row or thing of this slip" for n, w in p["bolte"].items() if w is not None and w not in ok]
    from . import galat_duniya
    out += galat_duniya.dekho(p)
    for i, s in enumerate(p.get("sach") or [], 1):
        known(s.get("kya"), f"sach {i}")
        if s.get("hota") not in HOTA:
            out.append(f"sach {i}: hota is {', '.join(HOTA)}")
        if not str(s.get("srot") or "").strip():
            out.append(f"sach {i}: srot: the line of the book or the script")
    if not p.get("sach"):
        out.append("sach: what the book says has grown or fallen when it has run (a slip that says nothing cannot be caught)")
    ways = p.get("raaste")
    if ways is not None:
        if not isinstance(ways, list) or len(ways) != 2 or not all(isinstance(r, dict) and str(r.get("naam") or "").strip() for r in ways):
            out.append("raaste: two ways, each {\"hissa\", \"kya\": the thing at the place, \"naam\": what the way is called, \"bol\": two sentences}")
        else:
            if ways[0].get("kya") != ways[1].get("kya") or ways[0].get("hissa") == ways[1].get("hissa"):
                out.append("raaste: the same thing at the same place, by two different parts")
            for i, r in enumerate(ways, 1):
                if r.get("kya") not in (next((h for h in parts if h.get("naam") == r.get("hissa")), {}).get("deta") or {}):
                    out.append(f"raasta {i}: {r.get('hissa')!r} does not give {r.get('kya')!r}")
    for i, r in enumerate(p.get("ruke") or [], 1):
        for n in [r.get("band"), *(r.get("ruka") or []), *(r.get("chala") or [])]:
            if n not in names:
                out.append(f"ruke {i}: {n!r} is no hissa")
    return out


def _chalte(p: dict, known=None) -> list:
    """What a part that goes with its load, a light and a name for several parts must say."""
    from . import ghatna_kahani
    out, names, light = [], [h.get("naam") for h in p["hisse"]], ghatna_kahani.ujala(p)
    split = lambda side: [_todo(k) for k in side or {} if "@" in str(k)]
    for h in p["hisse"]:
        where, c = f"hissa {h.get('naam')}", h.get("chalta")
        if c is not None:
            leta, deta = split(h.get("leta")), split(h.get("deta"))
            if not isinstance(c, dict) or c.get("jagah") not in p["jagah"] or c.get("roop") not in pind.ROOP or h.get("kahan") or h.get("gaadi") or h.get("mashine") or p.get("duniya") == "jeeti" \
                    or len(leta) != 1 or len(deta) != 1 or leta[0][0] != deta[0][0]:
                out.append(f"{where}: chalta: {{\"jagah\": the open place it moves through, \"roop\": {' or '.join(pind.ROOP)}, \"rang\": its colour}}, on a small body that itself goes from one place to another with ONE thing (the same in leta and deta); it has no kahan, for code draws it")
    for name, row in p["jagah"].items():
        nm = row.get("nm")
        if nm is not None and (isinstance(nm, bool) or not isinstance(nm, (int, float)) or not 100 <= nm <= 3000 or not set(row.get("hai") or {}) & light):
            out.append(f"jagah {name}: nm: the wavelength in nanometres of the light that is there; code paints its colour from it")
    for k, row in (p.get("samooh") or {}).items():
        if not isinstance(row, dict) or not str(row.get("naam") or "").strip() or len(row.get("hisse") or []) < 2 or any(n not in names for n in row.get("hisse") or []):
            out.append(f"samooh {k}: {{\"naam\": what the voice calls several parts together, \"hisse\": [two or more of the parts' names]}}")
    return out


def pehle_se(p: dict) -> list:
    """What light throws on is there before the light comes, and light itself is not painted: asked of a slip when it is written (one written before 30 December 2026 is played as it is)."""
    from . import ghatna_kahani
    light, out = ghatna_kahani.ujala(p), []
    for name, row in p["jagah"].items():
        if set(row.get("hai") or {}) and set(row.get("hai") or {}) <= light and row.get("kahan"):
            out.append(f"jagah {name}: only light is there: no kahan and no roop, for code draws the light, and a beam painted into the picture burns when no light should fall")
    for h in p["hisse"]:
        takes = [(_todo(k), n) for k, n in (h.get("leta") or {}).items()]
        if not any(t in light for (t, _), _ in takes) and "roshni" not in (h.get("bina") or []):
            continue
        for (t, place), need in takes:
            row = p["jagah"].get(place) or {}
            if t not in light and t in (row.get("seat") or {}) and int((row.get("hai") or {}).get(t, 0)) < need:
                out.append(f"hissa {h['naam']}: before any light falls {place} already has the {t} that light will throw on: give it in hai ({need}), or a child sees an empty place that is filled from nowhere (11.6: P700 stood empty from the first second)")
    return out


def _star(p: dict) -> list:
    """The scale of a slip: on which height a thing stands at each of its stops. A thing comes down by itself; it goes up only where something lifts it (light: the place then has a second height, written with a star)."""
    from . import ghatna_kahani
    star, out = p.get("star"), []
    if star is None:
        return out
    names, light, at = [h.get("naam") for h in p["hisse"]], ghatna_kahani.ujala(p), star.get("kahan") if isinstance(star, dict) else None
    if not isinstance(at, dict) or star.get("of") not in p["cheez"] or not all(str(star.get(k) or "").strip() for k in ("naam", "upar", "neeche", "srot")) or len(at) < 3:
        return ["star: {\"naam\": what the voice calls the scale, \"of\": the thing that stands on it, \"upar\", \"neeche\": what its two ends mean, \"kahan\": {a place or a part: a number for its height}, \"srot\"}"]
    for k, v in at.items():
        if k.rstrip("*") not in p["jagah"] and k not in names or isinstance(v, bool) or not isinstance(v, (int, float)):
            out.append(f"star: {k!r}: a place or a part of this slip, and a number")
    if out:
        return out
    for h in p["hisse"]:
        takes = [_todo(k)[1] for k in h.get("leta") or {} if "@" in str(k) and _todo(k)[0] == star["of"]]
        gives = [_todo(k)[1] for k in h.get("deta") or {} if "@" in str(k) and _todo(k)[0] == star["of"]]
        lit = any("@" in str(k) and _todo(k)[0] in light for k in h.get("leta") or {}) or "roshni" in (h.get("bina") or [])
        for a in takes:
            for b in gives:
                if a not in at or b not in at:
                    continue
                if lit and f"{a}*" not in at:
                    out.append(f"star: light lifts the {star['of']} of {a}: give its height then too, as \"{a}*\"")
                elif star.get("girta") and at[b] > (at.get(f"{a}*") if lit else at[a]) + 1e-9:
                    out.append(f"star: {h['naam']} brings {star['of']} from {a} ({at[a]}) up to {b} ({at[b]}): a thing goes up only where something lifts it; look at the book's figure again")
    return out


def santulan(p: dict) -> list:
    """Each part's turn as an equation, weighed by BIE's ledger: atoms and charge. A name the ledger does not know weighs nothing. An electron
    also has to be on something: BIE's writer's first chain (11.6, 29 December 2026) had twelve of them loose in the water, and it balanced."""
    out = []
    for name, row in (p.get("jagah") or {}).items():
        for kan in [k for k in hisaab.AKELA_NAHI if row.get("kahan") and k in (row.get("hai") or {}) and k not in (row.get("seat") or {}) and not str(row.get("khula") or "").strip()]:
            out.append(f"jagah {name}: {kan} is never loose in an open place, it is on something: let what brings it be taken and give it (with what else it gives), or give what holds it a seat; where they are loose in truth (a metal), say so in khula")
    for h in p["hisse"]:
        if h.get("chalata"):
            continue
        side = lambda row: " + ".join(f"{n} {_todo(k)[0]}" if n > 1 else _todo(k)[0] for k, n in row.items())
        eq = f"{side(h['leta'])} → {side(h['deta'])}"
        found = hisaab.balance(eq)
        if found and not str(h.get("kam_zyada") or "").strip():
            out.append(f"hissa {h['naam']}: {eq} does not balance ({'; '.join(found)}); write what is missing (a place without kahan takes what is not shown), or say in kam_zyada why it is left out")
    return out


def _dhancha(p: dict) -> tuple:
    """The model with its rates still 1, its picture form, and which stock is which: (model, dikhao, ids, flows)."""
    ids, khaane, dikhao = {}, {}, {"kahan": {}, "cheez": {}, "hisse": {}, "jagah_naam": {}}
    used = [k for h in p["hisse"] for k in [*h["leta"], *h["deta"]] + ([h["kab"]["kya"]] if h.get("kab") else [])] + [s["kya"] for s in p.get("sach") or []]
    used += [f"{t}@{name}" for name, row in p["jagah"].items() for t in {**(row.get("hai") or {}), **(row.get("seat") or {})}]
    row_ = lambda **more: dict({"unit": "1", "naap": "absolute", "kahan_se": "absolute|0", "srot": "chuna", "why": "as many as are drawn"}, **more)
    named = set()
    for n, key in enumerate(dict.fromkeys("@".join(_todo(k)) for k in used), 1):
        thing, place = _todo(key)
        here, sid = p["jagah"][place], f"q{n}"
        ids[key] = sid
        many = int((here.get("hai") or {}).get(thing, 0))
        khaane[sid] = row_(shuru=many, naam=f"{thing} ({here.get('naam') or place})", jagah=place)
        if dhaara.ION.search(khaane[sid]["naam"]) or _charge(thing):
            khaane[sid]["charge"] = _charge(thing)
        seats = (here.get("seat") or {}).get(thing)
        if seats:
            ids["khaali " + key] = f"k{n}"
            khaane[f"k{n}"] = row_(shuru=int(seats) - many, naam=f"khaali {here.get('naam') or place}")
        if here.get("kahan"):
            look = p["cheez"][thing] or {}
            sign = str(look.get("nishan") if look.get("nishan") is not None else thing if len(thing) <= 6 else "")
            dikhao["kahan"][sid], dikhao["jagah_naam"][sid] = here["kahan"], here.get("naam") or place
            dikhao["cheez"][sid] = {k: v for k, v in {"naam": thing, "rang": look.get("rang"), "nishan": sign, "r": float(look.get("r") or (0.75 if not sign else 1.15 if len(sign) < 2 else 1.5 if len(sign) < 4 else 2.2)), "dum": look.get("dum")}.items() if v is not None}
            if place not in named and here.get("naam"):
                named.add(place)
                dikhao["hisse"][sid] = here["naam"]
    flows = {}
    for n, h in enumerate(p["hisse"], 1):
        f, se, tak = f"f{n}", {}, {}
        for key, many in h["leta"].items():
            key = "@".join(_todo(key))
            se[ids[key]] = many
            if "khaali " + key in ids:                    # it gives a seat back
                tak[ids["khaali " + key]] = many
        for key, many in h["deta"].items():
            key = "@".join(_todo(key))
            tak[ids[key]] = many
            if "khaali " + key in ids:
                se[ids["khaali " + key]] = many
        flows[f] = {"se": se, "tak": tak, "naam": h["naam"]}
        dikhao["hisse"][f] = h["naam"]
        if h.get("kahan"):
            dikhao["kahan"][f] = h["kahan"]
    for n, h in enumerate(p["hisse"], 1):
        if h.get("darar"):
            dikhao.setdefault("door", {})[f"f{n}"] = h["darar"]
    return khaane, dikhao, ids, flows


def _bahaav(flows: dict, khaane: dict) -> dict:
    """How often each part turns beside the others when the chain runs evenly: what a carrier is given it gives on."""
    import numpy as np
    names = list(flows)
    inside = [s for s, r in khaane.items() if any(s in f["se"] for f in flows.values()) and any(s in f["tak"] for f in flows.values()) and (s[0] == "k" or not r["shuru"])]
    rows = [[f["tak"].get(s, 0) - f["se"].get(s, 0) for f in flows.values()] for s in inside]
    heavy = 20.0
    A = np.array([[heavy * v for v in r] for r in rows] + np.eye(len(names)).tolist(), dtype=float)
    b = np.array([0.0] * len(rows) + [1.0] * len(names))
    got = np.linalg.lstsq(A, b, rcond=None)[0]
    low = max(got) * 0.02 if max(got) > 0 else 1.0
    return {n: float(max(v, low)) for n, v in zip(names, got)}


def _likho(p: dict, khaane: dict, flows: dict, speed: dict) -> dict:
    """The model at these speeds. A part runs on two of the things it takes, those it can run out of first, and slows as any other ends."""
    out, dhar, limits = dict(khaane), {}, {}
    for n, (f, flow) in enumerate(flows.items()):
        h = p["hisse"][n]
        small = sorted(flow["se"], key=lambda s: (max(_most(khaane, flows, s), 1) / flow["se"][s], s))
        main, rest = small[:2], small[2:]
        size = 1.0
        for s in main:
            size *= max(_most(khaane, flows, s), 1) / 2
        out[f"r{n}"] = {"fix": speed[f] / size, "unit": "s^-1", "naap": "absolute", "kahan_se": "absolute|0", "srot": "chuna", "why": "BIE's own speed; the book gives none"}
        k = f"r{n}"
        if rest:
            expr = k
            for s in rest:
                expr = ["*", expr, ["/", s, ["+", s, 0.5]]]
            out[f"kk{n}"] = {"expr": expr, "unit": "s^-1", "naap": "absolute", "kahan_se": "absolute|0", "srot": "derived", "why": "it slows as what else it takes runs out"}
            k = f"kk{n}"
        dhar[f] = {"se": flow["se"], "tak": flow["tak"], "niyam": "guna" if len(main) == 2 else "maatra", "k": k, "x": main, "unit": "s^-1", "srot": h["srot"]}
        if h.get("kab"):
            limits[f"h{n}"] = {"fix": float(h["kab"]["itna"]), "unit": "1", "naap": "absolute", "kahan_se": "absolute|0", "srot": "chuna", "why": "how many open it"}
            dhar[f]["darwaza"] = ["@".join(_todo(h["kab"]["kya"])), h["kab"]["se"], f"h{n}"]
    return {"khaane": dict(out, **limits), "dhaara": dhar}


def _most(khaane: dict, flows: dict, s: str) -> float:
    """The most a stock can come to hold: its seats, or all that is there and can be made of it."""
    twin = ("k" if s[0] == "q" else "q") + s[1:]
    if twin in khaane:
        return khaane[s]["shuru"] + khaane[twin]["shuru"]
    if khaane[s]["shuru"]:
        return khaane[s]["shuru"]
    return max([4.0] + [f["tak"][s] * 2.0 for f in flows.values() if s in f["tak"]])


def banao(p: dict, world: dict | None = None) -> tuple:
    """(model, dikhao) of a slip: ParchiError with what no try could mend. The model needs no picture; ``tasveer_jaanch`` holds it to one."""
    wrong = dekho(p)
    if wrong:
        raise ParchiError("; ".join(wrong[:6]))
    wrong = santulan(p)
    if wrong:
        raise ParchiError("; ".join(wrong[:4]))
    khaane, dikhao, ids, flows = _dhancha(p)
    even = _bahaav(flows, khaane)
    tez = {f: float(h.get("tez") or 1) for f, h in zip(flows, p["hisse"])}
    fed = {s for f in flows.values() for s in f["tak"] if s[0] == "q"}
    stores = [s for s in khaane if s[0] == "q" and s not in fed and any(s in f["se"] for f in flows.values())]
    drain = {s: sum(even[f] * flow["se"].get(s, 0) for f, flow in flows.items()) for s in stores}
    turns = min([KHARCH * khaane[s]["shuru"] / d for s, d in drain.items() if d > 0 and khaane[s]["shuru"]] or [6.0 / max(even.values())]) / T
    speed = {f: even[f] * turns * 3.0 * tez[f] for f in flows}
    charged = {}
    for r in khaane.values():
        if "charge" in r:
            charged[r["jagah"]] = charged.get(r["jagah"], 0) + r["charge"] * r["shuru"]
    base = {"schema": dhaara.SCHEMA, "dt": T / STEPS, "steps": STEPS, "open": [s for s in khaane if s[0] == "q"],
            "bachat": [{s: 1, "k" + s[1:]: 1} for s in khaane if s[0] == "q" and "k" + s[1:] in khaane],
            "charge_farq": {w: "only the things of this lesson are counted here" for w, v in charged.items() if v}}
    held = {s for row in base["bachat"] for s in row}
    base["open"] = [s for s in base["open"] if s not in held]
    base["nateeja"] = [["end", ids["@".join(_todo(s["kya"]))], {"badhta": ">", "ghatta": "<", "utna hi": "~"}[s["hota"]], float(khaane[ids["@".join(_todo(s["kya"]))]]["shuru"]), 0.6] for s in p["sach"]]
    model, seen = None, []
    for _ in range(TRY):
        model = dict(base, **_likho(p, khaane, flows, speed))
        for flow in model["dhaara"].values():
            if flow.get("darwaza"):
                flow["darwaza"][0] = ids[flow["darwaza"][0]]
        try:
            run = dhaara.chalao(dict(model, nateeja=[["end", next(iter(ids.values())), ">=", 0, 0]]), jaancho=False)
        except (dhaara.Galat, ZeroDivisionError, OverflowError) as exc:
            seen.append(str(exc))
            speed = {f: v * 0.6 for f, v in speed.items()}
            continue
        change = _sudhaar(run, khaane, flows, stores)
        if not change:
            break
        speed = {f: v * change.get(f, 1.0) for f, v in speed.items()}
    model = {k: v for k, v in model.items()}
    found = dhaara.jaanch(model)
    if found:
        raise ParchiError("; ".join(_kaho(x, p, ids, flows) for x in found[:4]))
    found = _ruke(p, model, flows)
    if found:
        raise ParchiError("; ".join(found[:4]))
    return model, dikhao


def _sudhaar(run, khaane: dict, flows: dict, stores: list) -> dict:
    """{part: how many times faster}: a carrier that stays full waits for a quicker taker; a store hardly touched for quicker parts all."""
    end, out = run.dt * (len(run.pal) - 1), {}
    for s in khaane:
        twin = "k" + s[1:]
        if s[0] != "q" or twin not in khaane:
            continue
        full = run.par(s, 0.6 * end) / (khaane[s]["shuru"] + khaane[twin]["shuru"])
        takers = [f for f, flow in flows.items() if s in flow["se"]]
        if full > 0.6 and takers:
            out.update({f: 1.5 for f in takers})
    left = [run.par(s, end) / khaane[s]["shuru"] for s in stores if khaane[s]["shuru"]]      # the stores nobody fills
    if left and min(left) < BACHE[0]:                    # it has all run out before the end: nothing could be seen to stop then
        return {f: 0.8 for f in flows}
    if not out and left and min(left) > BACHE[1]:
        return {f: 1.18 for f in flows}
    return out


def _ruke(p: dict, model: dict, flows: dict) -> list:
    """What the book says of a part that is shut, asked of the run."""
    out, by = [], {flow["naam"]: f for f, flow in flows.items()}
    for i, r in enumerate(p.get("ruke") or [], 1):
        got = dd.kaun_ruka(model, by[r["band"]])
        for want, kind in ((r.get("ruka") or [], "ruka"), (r.get("chala") or [], "chala")):
            for name in want:
                if by[name] not in got[kind]:
                    now = next((k for k in got if by[name] in got[k]), "nothing")
                    out.append(f"ruke {i}: the book says {name} {'stops' if kind == 'ruka' else 'goes on'} when {r['band']} is shut; in this slip's world it is {now!r}: is something it takes missing from leta, or a carrier's seat?")
    return out


def _kaho(said: str, p: dict, ids: dict, flows: dict) -> str:
    """An engine's sentence in the slip's own names."""
    found = re.match(r"nateeja (\d+) is not so", said)
    if found:
        s = p["sach"][int(found.group(1)) - 1]
        return f"sach: {s['kya']} should have {'grown' if s['hota'] == 'badhta' else 'fallen' if s['hota'] == 'ghatta' else 'stayed'} ({s['srot']}); in this slip's world it does not"
    back = {**{v: k for k, v in ids.items()}, **{f: flow["naam"] for f, flow in flows.items()}}
    return re.sub(r"\b([qkf]\d+)\b", lambda m: str(back.get(m.group(1), m.group(1))), said)


def _chhuta(p: dict) -> dict:
    """{a part's name: the places it stands between, by their names on the picture}, from what it takes and gives."""
    out = {}
    for h in p["hisse"]:
        ends = [p["jagah"][_todo(k)[1]] for k in [*(h.get("leta") or {}), *(h.get("deta") or {})]]
        out[h["naam"]] = list(dict.fromkeys(str(e["kahan"]) for e in ends if e.get("kahan")))
    return out


def _chhuta_ka(touch: list, andar: list) -> str:
    out, bahar = f"; {' and '.join(andar)} {'are' if len(andar) > 1 else 'is'} inside it (see below)" if andar else "", [n for n in touch if n not in andar]
    return out + (f"; it stands between and touches {' and '.join(bahar)}" if bahar and not andar else f"; it touches {' and '.join(bahar)}" if bahar else "")


def hukm(p: dict, game: dict | None = None) -> str:
    """The order for the slip's picture ("" for a living world, which needs none), in plain English for the picture maker: only what the run needs of it, and nothing that code draws."""
    from . import ghatna_khel
    if p.get("duniya") == "jeeti":                       # its things are BIE's own, and code lays it out
        return ""
    at_once: dict = {}
    for key, n in ghatna_khel._jagahen(game or ghatna_khel.duniya(p)).items():      # the most that stand there at any moment of any run, or can
        at_once[_todo(key)[1]] = at_once.get(_todo(key)[1], 0) + n
    for h in p["hisse"]:
        for key in [*h["leta"], *h["deta"]] if h.get("gaadi") else []:       # those that go stand there too, each as wide as three things
            at_once[_todo(key)[1]] = at_once.get(_todo(key)[1], 0) + 6
    inner = bheetar(p)
    held = {n for them in inner.values() for n in them}
    rooms = [(n, r) for n, r in p["jagah"].items() if r.get("kahan") and not r.get("chhota") and n not in held]
    small = [(n, r) for n, r in p["jagah"].items() if r.get("kahan") and r.get("chhota") and n not in held]
    touch = _chhuta(p)
    line = lambda name, look: f"- {name}" + (f": {look}" if str(look or "").strip() else "")
    # the light is code's: a scene that says where it falls gets it painted, and then there are two (film 11.6 V1: a painted beam of another colour beside the true one)
    scene = ", ".join(q.strip() for q in str(p.get("drishya") or p.get("naam") or "").split(",") if not ROSHNI_KI.search(q)) or str(p.get("naam") or "")
    from . import gol_jamaav
    ghera = gol_jamaav.jamaav(p)                         # a cycle: its bodies stand in a ring, and code says where
    if ghera:
        scene = KATAAR_KI.split(scene)[0].strip(" ,:;") or str(p.get("naam") or "")
    out = [f"One picture, 16:9, real-looking, for a lesson: {scene.strip()}.",
           "Small things will be drawn over it by code and will move through it, so it must be a clear stage:",
           "OPEN PLACES, each one plain and even in its own colour, wide enough for the things in it:"]
    out += [line(r["kahan"], r.get("roop")) + (f" (room for about {at_once[n]} small balls, each as wide as a fiftieth of the picture)" if at_once.get(n) else " (nothing in it)") for n, r in rooms]
    going = [h for h in p["hisse"] if h.get("chalta")]
    if going:
        out.append("Between the parts there is only the open ground: nothing joins them (" + "; ".join(f"{h['naam']}, drawn by code, goes through {str((p['jagah'].get((h['chalta'] or {}).get('jagah')) or {}).get('kahan') or (h['chalta'] or {}).get('jagah'))}" for h in going) + "). Leave a clear gap there, about a seventh of the picture wide.")
    out.append("PARTS, each drawn once, whole, with a clear edge, none lying on another, each large enough to be tapped by a finger:")
    out += [line(_first(h["kahan"]), h.get("roop")) + _chhuta_ka(touch[h["naam"]], [p["jagah"][n]["kahan"] for n in inner.get(_first(h["kahan"]), [])]) + (f"; {' and '.join(map(str, h['ghoomta']))}: seen exactly from the side, upright, whole, with a clear edge of its own (code will turn it)" if h.get("ghoomta") else "") + (f"; {', '.join(map(str, h['khulta']))}: {'the petals of a ring, seen from straight above' if len(h['khulta']) > 2 else 'shut'}, each whole, with a clear edge of its own and nothing lying on it (code will open {'them' if len(h['khulta']) > 1 else 'it'})" if h.get("khulta") else "") for h in p["hisse"] if h.get("kahan") and touch[h["naam"]]]
    for name, them in inner.items():                                  # Navin, 30 December 2026, 11:55, of the demo of 26 November: there the photo-real picture itself was cut away, and the mechanism seen in it
        out.append(f"{name} IS CUT OPEN on the side towards us, as a museum model is: its outer shape stays whole all round, and its real-looking inside is seen. In it an eye finds at once, each a body of its own with a clear edge and an even face, none touching another, within its outline and never beside it, with plain ground of {name} between them: "
                   + "; ".join(f"{p['jagah'][n]['kahan']} ({p['jagah'][n]['roop']}; room for {max(1, at_once.get(n, 1))} small ball{'s' if at_once.get(n, 1) > 1 else ''} as wide as a fiftieth of the picture)" for n in them) + ".")
    movers = {h["naam"]: h for h in p["hisse"] if h.get("gaadi")}
    out += [line(_first(h["kahan"]), h.get("roop")) + f"; {', '.join(h['chalata'])} (drawn by code) will pass through it from {' to '.join(dict.fromkeys(q for n in h['chalata'] for q in touch[n]))}, so it joins them" for h in p["hisse"] if h.get("kahan") and h.get("chalata") and all(n in movers for n in h["chalata"])]
    if small:
        out.append("SMALL CARRIERS, each a small thing standing just beside the parts named with it" + (", or inside one where its line says so" if any(ANDAR.search(str(r.get("roop") or "")) for _, r in small) else "") + ":")
        out += [line(r["kahan"], r.get("roop")) + f"; {'an eye finds it there at once, a body of its own; it belongs to' if ANDAR.search(str(r.get('roop') or '')) else 'beside'} {' and '.join(dict.fromkeys(_first(h['kahan']) for h in p['hisse'] if h.get('kahan') and any(_todo(k)[1] == n for k in [*(h.get('leta') or {}), *(h.get('deta') or {})])))}" for n, r in small]
    out += gol_jamaav.bolo(ghera) if ghera else []
    out.append("DO NOT paint: " + ", ".join([*p["cheez"], *[h["naam"] for h in p["hisse"] if h.get("chalta")]]) + ", any beam or glow, any ball, dot, arrow, letter, number, label or light. The scene fills the picture from edge to edge, with only a narrow strip of plain ground over it and under it.")
    return "\n".join(out)


LINE = re.compile(r"^\s*(\S+)\s+line\s+(\d+)\b")


def srot_jaanch(p: dict, points: dict | None) -> list:
    """Does the line a claim rests on speak of it? ``points``: {a teaching point: its lines}. "<point> line <n>" must be there and carry a word of the
    part or of a thing it takes or gives; "kitab: <where>" is read against the book by a person."""
    if points is None:
        return []
    out = []
    def words(*texts):                                    # "PS II" is a name too, though no word of it has three letters; and a line says "electron" where the slip has e⁻
        return {w for t in texts for w in re.findall(r"[^\W_]{3,}|[A-Z][A-Za-z]?[⁺⁻₀-₉²³]+", str(t))} | {str(t).strip() for t in texts if len(str(t).strip()) > 2} | {said for t in texts if str(t).strip() in hisaab.KAN for said in hisaab.KAN[str(t).strip()]}
    rows = [(f"hissa {h['naam']}", h, words(h["naam"], *[_todo(k)[0] for k in [*(h.get("leta") or {}), *(h.get("deta") or {})]], *(h.get("chalata") or []), *[str((p["cheez"].get(_todo(k)[0]) or {}).get("naam") or "") for k in (h.get("leta") or {})])) for h in p["hisse"]]
    rows += [(f"sach {i}", s, words(*_todo(s["kya"]))) for i, s in enumerate(p.get("sach") or [], 1)]
    rows += [(f"ruke {i}", r, words(r["band"], *(r.get("ruka") or []), *(r.get("chala") or []))) for i, r in enumerate(p.get("ruke") or [], 1)]
    if isinstance(p.get("ginti"), dict):
        rows.append(("ginti", p["ginti"], words(*[_todo(k)[0] for k in [*(p["ginti"].get("do") or []), p["ginti"].get("bane") or "?@?"]], *[str((p["cheez"].get(_todo(k)[0]) or {}).get("naam") or "") for k in p["ginti"].get("do") or []])))
    for where, row, mine in rows:
        said = str(row.get("srot") or "")
        found = LINE.match(said)
        if not found:
            if not re.match(r"(?i)\s*kitab\s*:\s*\S", said):
                out.append(f"{where}: srot is \"<teaching point> line <n>\" of the script, or \"kitab: <where>\"")
            continue
        lines = points.get(found.group(1)) or []
        n = int(found.group(2))
        if not 1 <= n <= len(lines):
            out.append(f"{where}: {said!r}: no such line")
        elif not any(re.search(rf"(?<!\w){re.escape(w.lower())}" + ("(?!\\w)" if len(w) < 6 and " " in w else ""), str(lines[n - 1]).lower()) for w in mine):
            out.append(f"{where}: {said!r} says nothing of it: {str(lines[n - 1])[:90]!r}")
    return out


def ek_jaise(slips: list) -> list:
    """The same chain written for two teaching points, once: the first of them, with ``points`` and what either says of a part that is shut. (11.6-k5 and
    -k10: one chain, two slips; the child would have played one game twice, and two pictures of one membrane would have been drawn.)"""
    out, seen = [], {}
    chain = lambda p: repr([sorted((k, sorted((r.get("hai") or {}).items()), sorted((r.get("seat") or {}).items())) for k, r in p["jagah"].items()), [(h["naam"], sorted((h.get("leta") or {}).items()), sorted((h.get("deta") or {}).items()), sorted((h.get("kab") or {}).items(), key=str)) for h in p["hisse"]]])
    for p in slips:
        first = seen.get(chain(p))
        if first is None:
            seen[chain(p)] = p = dict(p)
            out.append(p)
            continue
        first["points"] = list(dict.fromkeys([*(first.get("points") or [first.get("point")]), p.get("point")]))
        if p.get("bolte"):                                           # what either film calls them
            first["bolte"] = {**p["bolte"], **{k: v for k, v in (first.get("bolte") or {}).items() if v is not None or k not in p["bolte"]}}
        if p.get("ginti") and not first.get("ginti"):
            first["ginti"] = p["ginti"]
        first["ruke"] = [*(first.get("ruke") or []), *[r for r in p.get("ruke") or [] if r["band"] not in [q["band"] for q in first.get("ruke") or []]]]
    return out


def bina_tasveer(p: dict, points: dict | None = None, film: list | None = None) -> tuple:
    """({the slip, the picture to be ordered, the game's steps}, problems): all that can be made and proved before a picture is drawn. The game is of separate things
    (``ghatna_khel``): who stops, when, why. (Till 29 December 2026 it was made from the model of flows, in which nothing ever happens at a moment; Navin's
    verdict: "lekin kyun ho raha hai, yeh abhi adhura".) ``film``: the lines of its teaching point, each with what is to be seen on which word: the film is told on this very world, so what it would lack is said
    too, and a world in which there is no fair game still stands for its film ("khel_nahi": why there is none)."""
    from . import ghatna_khel
    wrong = dekho(p)
    if wrong:
        return None, wrong[:6]
    found = srot_jaanch(p, points) + pehle_se(p)
    try:
        game = ghatna_khel.banao(p)
        if game["duniya"] == "jeeti":
            ghatna_khel.manch(game)
    except ghatna_khel.NahiKhel as exc:
        if not film:
            return None, found + [str(exc)]
        game = {"kadam": [], "nahi": str(exc)}
    except ghatna_khel.KhelError as exc:
        return None, found + [str(exc)]
    if film:
        from . import ghatna_film
        found += ghatna_film.film_kami(p, film)
    return {"schema": SCHEMA, "point": str(p.get("point") or ""), "naam": str(p.get("naam") or ""), "parchi": p, "hukm": hukm(p, None if game.get("nahi") else game), "kadam": game["kadam"], **({"khel_nahi": game["nahi"]} if game.get("nahi") else {})}, found


def _first(kahan) -> str:
    return dd._hisse(kahan)[0]


def jagahen(p: dict) -> list:
    """The names the eyes must find on the picture: every place and every part that is drawn."""
    if p.get("duniya") == "jeeti":
        return []
    return list(dict.fromkeys([str(r["kahan"]) for r in p["jagah"].values() if r.get("kahan")] + [q for h in p["hisse"] for q in dd._hisse(h.get("kahan"))] + [str(n) for h in p["hisse"] for n in [*(h.get("ghoomta") or []), *(h.get("khulta") or [])]]))


def zameen(p: dict) -> str:
    """The place of the picture that lies all round the bodies of a cycle, which its ring cuts into pieces; "" when there is none."""
    from . import gol_jamaav
    return (gol_jamaav.jamaav(p) or {}).get("zameen") or ""


def tasveer_jaanch(p: dict, world: dict) -> list:
    """Will this picture carry the slip's run? Every place and part is on its map, every part has an outline and touches what it carries between,
    and the things fit. What is said here goes to the picture maker as it is."""
    if p.get("duniya") == "jeeti":
        from . import ghatna_khel
        return ghatna_khel.tasveer_jaanch(p)
    places, out = dd.jagahen(world), []
    chhote = {n for h in p["hisse"] for n in [*(h.get("ghoomta") or []), *(h.get("khulta") or [])]} - {q for h in p["hisse"] for q in dd._hisse(h.get("kahan"))}      # a piece that would turn or open and is not found stays still: that sends no picture back
    for name in jagahen(p):
        if name not in places and name not in chhote:
            out.append(f"{name} was not found in the picture")
    for h in p["hisse"]:
        for name in dd._hisse(h.get("kahan"))[:1]:
            if name in places and not places[name].poly:
                out.append(f"{name} has no clear edge of its own")
    if out:
        return out
    from . import ghatna_khel
    return ghatna_khel.tasveer_jaanch(p, world)


def khel(p: dict, world: dict | None = None, picture=None, **more) -> dict:
    """The slip's game, with where everything of it stands; with its ``picture`` (a path or an image) what turns or opens in it is cut out and moved."""
    from . import ghatna_khel
    game = ghatna_khel.banao(p, **more)
    there = ghatna_khel.manch(game, world)
    there.update(ghatna_khel.hilte(game, there, world, picture))
    return dict(game, manch=there)
