"""What a line says happens is seen happening (2 January 2027).

Why. Of the film of 11.10.4 b, 36 of whose 41 lines were understood without a sound, Navin said (2 January 2027, 09:38): "Hmara focus tha ki kriya hoti huyi dikhe jisse film jeevant lage", and named what he missed: the push of the water on a cell's wall was six arrows; a tyre filled and no one pumped; a leaf had shrivelled and had not been seen to; "how does one show that an enzyme slows"; water flew off as a heap of models and not as vapour. And of all of it: "Kul milkar hum kriya, state, properties, physical processes ... ko jitna lively hota hua dikha sake to jyada jeevant film banegi ... ek film ke liye nahi, yeh ek general baat hai". Each of those lines had been understood; none was alive. A sign had stood for the thing that happens: an arrow for a push, a needle for a slowing, a cut for a shrinking.

What. The form of a painted line (``chhaya_film.KARO``, ``tasveer_karo.KRIYA``) is read once more before it is shown, and where a sign stands for what can be seen happening, the happening is put in its place:

- A thing that fills, opens or stands firm on its line begins as it was before that, when its picture has that state too (``ULTE``); between two states the thing itself goes (``beech``).
- What presses on a wall is seen to press: what is in it stirs, the wall goes out a little under it and comes back, again and again (``beech.phoolo``), under its arrows.
- What fills or leaves a thing is seen to come in or go out.
- Vapour leaves as vapour: molecule by molecule off the wet wall, out at the mouth, then a haze that rises and thins, less of it as the way shuts.
- Light falls on a thing as rays side by side. Where the thing is, they end and shine; as it shrinks fewer do, and nobody has counted them out: each is asked where the thing's outline is at that moment.
- Water or air in a thing is a crowd that fills it: as many as there is of it, each coming in by the wall or by what leads into it (a hose), and going out again.
- What works (an enzyme) is seen at its work, one piece after another; that it slows is the same work going slower.
- The signs stay beside it. Navin, 2 January 2027, 10:16: "Arrow meter aur dusre infographics jo use ho rahe hai yeh samjhane ke liye ki kya baat ho rahi hai wo hote rahe ... Ab is film mein to inhi se samajh aaya ki kya ho raha hai, yeh jeevant video ki understandability aur badhane mein madad karenge." So an arrow points while the wall gives, and a needle falls as the leaf shrinks, in the same moment and not after it.

The rules look at the words of the form, the names of the drawn states and the size at which a thing is seen; no subject is known here."""
from __future__ import annotations

import math
import re

KRIYA = {"bhaap", "kirnein", "kaam", "bheed", "ghar"}            # words of the form that only code writes, here
# what a thing was before it came to this (by the name of its drawn state)
ULTE = (("bhar", ("khaal", "pich", "dheel", "sukd", "sikud")), ("tan", ("pich", "dheel", "latk", "murjh")), ("phool", ("pich", "khaal", "dab")), ("khul", ("band", "moond")), ("band", ("khul",)), ("khaal", ("bhar",)), ("pich", ("bhar", "tan", "phool")),
        ("dheel", ("tan", "bhar")), ("murjh", ("tan", "hara", "taaz")), ("pighl", ("jam", "thos")), ("jam", ("pighl",)), ("garam", ("thand",)), ("thand", ("garam",)), ("jal", ("bujh",)), ("bujh", ("jal",)), ("bada", ("chhot",)), ("ug", ("beej",)))
HOTI = re.compile(r"(?i)bhar|khaal|roop|khul|band|sikud|phail|phool|ug|pighal|jam|dab|jal|bujh|badal")      # a line's ``kriya`` that is a change of the thing itself
KAM, ZYADA = re.compile(r"(?i)\b(kam|ghat\w*|dheem\w*|ruk\w*|rok\w*|band|nahi)\b"), re.compile(r"(?i)\b(zyada|badh\w*|tez|khul\w*)\b")
CHHED = re.compile(r"(?i)\b(chhed|pore|pores|darwaz\w*|muh|munh|stoma\w*|suraakh|dhakkan|tonti)\b")
KAARIGAR = re.compile(r"(?i)enzym|machine|synthase|ribosome|rubisco")      # what does one and the same work on one piece after another
GINA = re.compile(r"(?i)\b(?:ek|do|teen|chaar|paanch|chhah|saat|aath|nau|das|\d+)\s+(?:\w+\s+){0,2}(?:molecules?|kan|boond\w*|atoms?)\b")      # a line that counts them: each is to be seen by itself
AATI = re.compile(r"(?i)\b(aa\w*|bhar\w*|ja\w*|ghus\w*|soakh\w*|sokh\w*|badh\w*|mil\w*)\b")      # it comes from somewhere; without such a word it was there all the time, and is now pointed to
DHEEMA, TEZ = .24, 1.0          # how fast that work goes


def _norm(x):
    from .chhaya_film import norm
    return norm(x)


def ulta(naam: str, names: dict) -> str:
    """The picture of the state in which the thing was before it came to be ``naam``; ``names``: {picture: the state's name}."""
    now = _norm(names.get(naam) or "")
    for stem, before in ULTE:
        if any(w.startswith(stem) for w in now.split()):
            return next((p for b in before for p, n in names.items() if p != naam and any(w.startswith(b) for w in _norm(n).split())), "")
    return ""


def _duniya(maps: dict, name) -> dict:
    return next((w for k, w in (maps.get("worlds") or {}).items() if _norm(k) == _norm(name)), {})


def _bahta(naam, kosh: dict, world: dict) -> str:
    """What it goes as when it flows: "H2O", "hawa", "bhaap" ...; "" when it does not."""
    from . import tasveer_karo
    what = tasveer_karo.kya(naam, kosh, world)[0]
    return what if what in (*tasveer_karo.BAHTE, "H2O") else ""


def andar_ka(e_naam: str, row: dict, tags: dict, text: str, kosh: dict, world: dict) -> str:
    """What is in the thing of which the line says that it fills, empties or presses: a fluid of the form's own things that the voice names."""
    from .chhaya_film import spoken
    for v in tags.get("vastu_kosh") or []:
        naam = str(v.get("naam") or "")
        if naam and _norm(naam) != _norm(e_naam) and spoken(text, naam) and _bahta(naam, kosh, world) in ("H2O", "drop", "water"):
            return naam
    return "Hawa" if re.search(r"(?i)\bhawa\b", text) else ""


def _badli(world: dict, pehle: str, baad: str) -> str:
    """The place of the picture whose outline is most another in the second state: the thing that changes, where the form does not name it."""
    areas = lambda p: (((world.get("haalat_at") or {}).get(p) or {}).get("areas") or {}) or (world.get("areas") or {})
    a, b = areas(pehle), areas(baad)
    size = lambda x: rakba((x or {}).get("poly") or [[0, 0]])
    both = [k for k in a if (a[k] or {}).get("poly") and (b.get(k) or {}).get("poly") and abs(size(a[k]) - size(b[k])) > 1]
    return str(max(both, key=lambda k: abs(size(a[k]) - size(b[k])), default=""))


def _bheed(rows: list, kosh: dict, world: dict, text: str, seen: dict | None = None) -> list:
    """Water or air that is in a place is a crowd that fills it, and not five models in a heap (the film of 11.10.4 b against the sample that Navin had been shown, 2 January 2027, 19:12: the needle of the enzymes' work fell, and no water was seen to grow less; the tyre was pumped, and no air went in). How much of it there
    is, is how many there are: each comes in by the thing's wall or by what leads into it, and goes out again, as the amount passes its mark. What a line counts ("do molecules") stays counted."""
    from . import tasveer_karo
    out = []
    for e in rows:
        what = _bahta(e["ginti"], kosh, world) if e.get("ginti") else ""
        what = "hawa" if what == "hawa" or _norm(e.get("ginti")) == "hawa" else "H2O" if what in ("H2O", "drop", "water") and (world.get("naap") or "") not in tasveer_karo.DIKHTI else ""
        poly = tasveer_karo.ghera_ka(seen or world, e.get("par")) if what and e.get("par") and not GINA.search(text) and not e.get("phoote") else []
        if len(poly) < 3 or rakba(poly) < 2.5:
            out.append(e)
            continue
        p, k = float(e.get("pehle") or 0), float(e.get("kitne") or 0)
        most = max(p, k) or 1.0
        p, k = (v / most for v in (p, k))
        p, k = (min(v, .3) if v < max(p, k) and v else v for v in (p, k))      # fewer is seen to be fewer
        way = [round(float(v), 1) for v in tasveer_karo.kahan(world, e.get("jaaye" if k < p else "aaye") or "") or []]
        out.append({"bheed": e["ginti"], "what": what, "par": e["par"], "pehle": round(p, 2), "kitne": round(k, 2), "shabd": e.get("shabd") or "", "poly": poly, "bina": khade(world, e["par"], poly), **({"yahin": 1} if not p and not AATI.search(text) else {}), **({"kidhar": way} if way and not andar_hai(poly, *way) else {})})
    return out


def khade(world: dict, par: str, poly: list) -> list:
    """What stands in a place, that no crowd runs over (the enzymes in a cell, the pore between two guard cells): of one thing its outline, of several the middle and half width of each."""
    out = []
    for k in world.get("at") or {}:
        a = (world.get("areas") or {}).get(k) or {}
        if _norm(k) == _norm(par) or re.search(r"(?i)\b(?:hawa|paani|air|water|ghol)\b", k) or not a.get("poly") or float(a.get("share") or 99) > 6:
            continue
        spots = [j for j in jagahen(world, k) if andar_hai(poly, j[0], j[1])]
        out += spots if len(spots) > 1 else [a["poly"]] if spots else []
    return out


def _dikha(world: dict, haalat) -> dict:
    """The world as its picture is in that state: the outlines of its places there."""
    from . import tasveer_karo
    return dict(world, **{k: v for k, v in ((world.get("haalat_at") or {}).get(tasveer_karo.naam_haalat(haalat)) or {}).items() if k == "areas" and v})


def rakba(poly: list) -> float:
    """How much of the picture lies in an outline, in percent."""
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(poly, [*poly[1:], poly[0]]))) / 200


def _bhaap(rows: list, kosh: dict, world: dict) -> list:
    out = []
    for e in rows:
        naam = e.get("chale") or e.get("raftaar")
        if not naam or not (e.get("se") and e.get("tak")) or not re.search(r"(?i)\b(bhaap|steam|vapou?r)\b", str(naam)):
            out.append(e)
            continue
        speed = lambda v: {0: 0.0, 1: .14, 2: .5}.get(int(v), 1.0)
        much = speed(min(3, int(e.get("kitne") or 3)))                       # a little of it, or as much as there is
        p, k = (speed(e.get("pehle") or 0), speed(e.get("kitne") or 0)) if e.get("raftaar") else (1.0, 0.0) if e.get("phir") in ("atke", "laute") else (much, much)      # what does not get out is seen to stop
        out.append({"bhaap": naam, "se": e["se"], "tak": e["tak"], "pehle": p, "kitne": k, "shabd": e.get("shabd") or "", **({"rahe": 1} if e.get("raftaar") or e.get("rahe") else {})})
    return out


def _kirnein(rows: list, kosh: dict, world: dict, whole: dict) -> list:
    """The light that falls on a thing with an outline, and what goes by it, as one fall of rays. ``world``: as the picture stands on the line; ``whole``: as the map has it, where the thing may have an outline that it has lost since."""
    from . import tasveer_karo
    lights = [e for e in rows if e.get("chale") and e.get("se") and e.get("tak") and tasveer_karo.kya(e["chale"], kosh, world)[0] == "light"]
    poly, on = next(((p, e) for w in (world, whole) for e in lights if not tasveer_karo.JAGAH_BADI.search(str(e["tak"])) and len(p := tasveer_karo.ghera_ka(w, e["tak"])) >= 3), ([], None))
    if not on:
        return rows
    out = [e for e in rows if e not in lights and not (e.get("chamke") and _norm(e["chamke"]) == _norm(on["tak"]))]
    return [*out, {"kirnein": on["tak"], "se": on["se"], "shabd": on.get("shabd") or "", "poly": poly}]


def _kaam(rows: list, kosh: dict, world: dict, text: str) -> list:
    """An enzyme at its work: what a needle said of it, or a stream that comes out of it, is the work itself."""
    from . import tasveer_karo
    for i, e in enumerate(rows):
        naam = next((n for n in (world.get("at") or {}) if KAARIGAR.search(str(n)) and (e.get("paimana") and _norm(n) in _norm(e["paimana"]) or e.get("raftaar") and _norm(n) == _norm(e.get("se")))), None)
        if not naam:
            continue
        p, k = float(e.get("pehle") or 0), float(e.get("kitne") or 0)
        made = e.get("raftaar")
        new = {"kaam": naam, "pehle": TEZ if p >= k else DHEEMA, "kitne": DHEEMA if p > k else TEZ, "shabd": e.get("shabd") or ""}
        if made:
            went = next((x.get("badle") for x in rows if x.get("badle") and _norm(x.get("par")) == _norm(naam)), None)
            new.update(le=[str(went[0])] if went else [], de=[str(made)])
        gone = lambda x: x.get("badle") and _norm(x.get("par")) == _norm(naam)      # (what it does is the work itself)
        return [q for x in rows if not gone(x) for q in ([x, new] if x is e and e.get("paimana") else [new] if x is e else [x])]
    return rows


def _ghuli(rows: list, text: str) -> list:
    """What is dissolved in the water is among the water, and not beside it (11.10.4 b, line 37, the silent viewer of 2 January 2027: "I saw the dissolved substances drop out of the water")."""
    wet = next((e for e in rows if e.get("ginti") and re.search(r"(?i)\bpaani\b", str(e["ginti"]))), None)
    if not wet or not re.search(r"(?i)\bghul[iea]\w*\b", text):
        return rows
    return [dict(e, faile=1) if e is wet else {"ginti": e["chale"], "faile": 1, "par": wet["par"], "pehle": 0, "kitne": max(4, int(e.get("kitne") or 4)), "chaal": "dheema", "shabd": e.get("shabd") or "", **({"chamak": 1} if re.search(r"(?i)\breactions?\b", text) else {})} if e.get("chale") and re.search(r"(?i)\bghul", str(e["chale"])) else e for e in rows]


def _andar_jaaye(rows: list, world: dict) -> list:
    """What goes into a change is what was seen to come there. ``chale`` to the very place of the change: it is the change's own coming in; to a place beside it: it stands there until its word, goes in, and the words that named it go with it."""
    from . import tasveer_karo
    out = list(rows)
    for e in rows:
        at = tasveer_karo.kahan(world, e.get("par")) if e.get("badle") and e.get("par") else []
        goes_in = {_norm(x) for x in e.get("badle") or []} if at and isinstance(e.get("badle"), list) else set()
        for c in out[:next((i for i, x in enumerate(out) if x is e), 0)] if goes_in else []:
            b = tasveer_karo.kahan(world, c.get("tak")) if c.get("chale") and c.get("se") and (c.get("phir") or "rahe") == "rahe" and not c.get("rahe") and _norm(c["chale"]) in goes_in else []
            far = math.hypot(at[0] - b[0], (at[1] - b[1]) * .5625) if b else 99.0
            if far < 5:
                out = [dict(x, se=c["se"], shabd=c.get("shabd") or x.get("shabd") or "") if x is e else x for x in out if x is not c]
                break
            if far < 26:
                out = [dict(x, yahin=c["tak"]) if x is e else dict(x, hate=e["shabd"]) if x.get("likho") and _norm(x.get("par")) == _norm(c["tak"]) and not x.get("rahe") and not x.get("hate") and e.get("shabd") and x in out[:out.index(e)] else x for x in out]
                break
    return out


def _ek_kai(rows: list, world: dict, text: str) -> list:
    """"Ek ho toh stoma, kai hon toh stomata": the one is the large one before the eye, the many are it and all the others."""
    got = re.search(r"(?i)\bek\s+ho\s+to+h?\s+([\w-]+).*?\b(?:kai|anek|zyada)\s+ho\w*\s+to+h?\s+([\w-]+)", text)
    big = next((k for k in (world.get("apni") or {}) if re.search(r"(?i)\bbad[aei]\b", k) and _norm(got.group(1))[:5] in _norm(k)), None) if got else None
    if not big:
        return rows
    one, many = got.group(1), got.group(2)
    out = []
    for e in rows:
        if e.get("likho") and _norm(e.get("par")) == _norm(many):
            out.append(dict(e, par=big))
        else:
            out.append(e)
    first = next((e.get("shabd") for e in out if e.get("likho") and _norm(e["likho"]) == _norm(one)), one)
    lit = next((e for e in out if e.get("chamke") and _norm(many)[:5] in _norm(e["chamke"]) and _norm(e["chamke"]) != _norm(big)), None)
    if lit and not any(_norm(many) == _norm(e.get("likho")) for e in out):      # the many are named as the one was
        out.append({"likho": many, "par": lit["chamke"], "shabd": many})
    return [*out, {"chamke": big, "shabd": first}]


def form_mein(karo: dict, tags: dict, maps: dict, texts: list) -> dict:
    """The form with what happens in the place of its signs. ``karo``: {line: its entries}; the worlds on boards stay as they are."""
    from . import do_ghar, tasveer_karo
    from .chhaya_film import spoken
    kosh, rows, out, khadi, last = {_norm(v.get("naam")): v for v in tags.get("vastu_kosh") or []}, {int(r.get("n") or 0): r for r in tags.get("lines") or []}, {}, {}, ""
    raha: dict = {}                              # in which state a world was left, also when another was shown since
    daba, faila = set(), set()                   # the worlds in which a push on a wall was seen; the places over which things are spread
    sizes = {_norm(d.get("naam")): str(d.get("scale") or "") for d in tags.get("duniya") or []}
    for n in sorted(int(k) for k in karo if str(k).isdigit()):
        mine, row, text = karo[str(n)], rows.get(n) or {}, str(texts[n - 1]) if 0 < n <= len(texts) else ""
        world = _duniya(maps, row.get("duniya"))
        if not isinstance(mine, list) or not world or world.get("vastu") or not all(isinstance(e, dict) for e in mine):
            out[str(n)] = mine
            last = ""
            continue
        world, here = dict(world, naap=sizes.get(_norm(row.get("duniya")), "")), _norm(row.get("duniya"))
        if here != last:
            khadi.pop(here, None)                # the picture is seen anew: how it stood before is not before the eye
        last, names = here, {str(k): str(v) for k, v in (world.get("haalat_naam") or {}).items()}
        goes = [e for e in mine if e.get("haalat")]
        # 1 · what fills, opens or stands firm begins as it was before
        if len(goes) == 1 and not goes[0].get("jhat") and goes[0].get("kiska") and HOTI.search(str(row.get("kriya") or "")) and not khadi.get(here):
            to = tasveer_karo.naam_haalat(goes[0]["haalat"])
            was = ulta(to, names)
            if was:
                mine = [{"haalat": was, "shabd": goes[0].get("shabd") or ""}, *mine]
                goes = [mine[0], *goes]
        now = tasveer_karo.naam_haalat(goes[-1]["haalat"]) if goes else khadi.get(here, "")
        changes = len(goes) > 1 and tasveer_karo.naam_haalat(goes[0]["haalat"]) != tasveer_karo.naam_haalat(goes[-1]["haalat"])
        thing = next((str(e["kiska"]) for e in goes if e.get("kiska")), "") or (_badli(world, *(tasveer_karo.naam_haalat(g["haalat"]) for g in (goes[0], goes[-1]))) if changes else "")
        press = next((e for e in mine if e.get("dabaav")), None)
        fluid = andar_ka(thing or str((press or {}).get("dabaav") or ""), row, tags, text, kosh, world) if changes or press else ""
        # 2 · a push is seen to push; 3 · what comes in or goes out is seen
        if press and press.get("disha", "bahar") == "bahar" and len(names) > 1 and now in names and ulta(now, names):
            mine = [dict(e, phool=ulta(now, names)) if e is press else e for e in mine]
        if press:
            daba.add(here)
        if changes and here in daba and not press and thing and _state(names, tasveer_karo.naam_haalat(goes[0]["haalat"])) and not _state(names, tasveer_karo.naam_haalat(goes[-1]["haalat"])):      # the push that an earlier line showed is gone with what pushed
            mine = [*mine, {"dabaav": thing, "disha": "bahar", "zor": 2, "shabd": goes[-1].get("shabd") or "", "hate": _aage(text, goes[-1].get("shabd") or "")}]
        if fluid and changes and not any(e.get("ginti") for e in mine):
            full, empty = (_state(names, tasveer_karo.naam_haalat(g["haalat"])) for g in (goes[-1], goes[0]))
            if full != empty:
                mine = [*mine, {"ginti": fluid, "par": thing, "pehle": 2 if full else 9, "kitne": 9 if full else 2, "chaal": "tez" if press else "dheema", "shabd": goes[-1].get("shabd") or ""}]
        # 4 · vapour, light, work, what is dissolved, one and many
        before = len(mine)
        seen = dict(world, **{k: v for k, v in ((world.get("haalat_at") or {}).get(now) or {}).items() if k == "areas" and v})
        mine = _bhaap(_andar_jaaye(mine, world), kosh, world)
        door = next((e for e in mine if e.get("bhaap") and e["pehle"] != e["kitne"]), None)
        stands = tasveer_karo.naam_haalat(goes[0]["haalat"]) if len(goes) == 1 and goes[0].get("jhat") else "" if goes else raha.get(here, "")
        if door and stands and (was := ulta(stands, names)):      # it is stopped by what shuts: that is seen to shut, and no vapour goes through a door that stands shut already (11.10.4 b, line 21)
            leaf = next((str(k) for k in world.get("at") or {} if CHHED.search(str(k))), "")
            goes = [{"haalat": was, "shabd": door["shabd"]}, {"haalat": stands, "shabd": door["shabd"], **({"kiska": leaf} if leaf else {})}]
            mine, now, changes = [*goes, *(e for e in mine if not e.get("haalat"))], stands, True
        mine = _kirnein(mine, kosh, seen, world)
        if any(e.get("kirnein") for e in mine) and KAM.search(text) and len(names) > 1 and not changes:      # fewer than before: before is seen first
            number = lambda p: int(p.rsplit("-", 1)[-1])
            earlier = max((p for p in names if p != now and p.rsplit("-", 1)[0] == now.rsplit("-", 1)[0] and number(p) < number(now)), key=number, default="") if re.search(r"-\d+$", now) else ""      # the state just before it, and not the first of all
            if earlier:
                on = next(e for e in mine if e.get("kirnein"))
                mine = [{"haalat": earlier, "shabd": on["shabd"]}, {"haalat": now, "shabd": goes[0].get("shabd") if goes else on["shabd"], "kiska": on["kirnein"]}, *[dict(e, shabd="") if e is on else e for e in mine if not e.get("haalat")]]      # (the light falls from the line's beginning, and is seen to miss what shrinks away from it)
                changes = True
        mine = _kaam(mine, kosh, world, text)
        mine = _ek_kai(_bheed(_ghuli(mine, text), kosh, world, text, _dikha(world, goes[0]["haalat"]) if goes else seen), world, text)
        faila |= {(here, _norm(e["par"])) for e in mine if e.get("faile")}
        mine = [dict(e, faile=1) if e.get("ginti") and (here, _norm(e.get("par"))) in faila else e for e in mine]      # (and stays so on the next line)
        # 5 · what leaves one place arrives in another (bie/brain/do_ghar.py)
        mine = do_ghar.form(mine, kosh, world, text) if changes else mine
        # 6 · a needle stays, and goes with what it measures
        mine = [dict(e, shabd=w) if e.get("paimana") and (w := _saath(e, mine, goes if changes and len(goes) > 1 else [])) else e for e in mine]
        if now:
            khadi[here] = raha[here] = now
        out[str(n)] = mine
    return {**karo, **out}


def _saath(needle: dict, rows: list, goes: list) -> str:
    """The word on which what this needle measures goes: the work that it names, the vapour that flies off, or the change of the thing itself."""
    names = _norm(needle["paimana"])
    work = next((e for e in rows if e.get("kaam") and _norm(e["kaam"]) in names), None) or next((e for e in rows if e.get("bhaap") and e["pehle"] != e["kitne"] and re.search(r"\b(bhaap|ud\w*|paani|transpir\w*|sookh\w*)\b", names)), None)
    return str((work or {}).get("shabd") or "") or ("" if any(e.get("kaam") or e.get("bhaap") for e in rows) and not goes else str(goes[-1].get("shabd") or "") if goes else "")


def _aage(text: str, shabd: str, n: int = 2) -> str:
    """The word that the voice says ``n`` words after that one: by then what begins on it is under way."""
    words = re.findall(r"[\w⁺₀-₉-]+", text)
    low, last = [w.lower() for w in words], (re.findall(r"[\w⁺₀-₉-]+", str(shabd).lower()) or [""])[-1]
    at = low.index(last) if last in low else 0
    later = [w for w in words[at + 1:] if len(w) > 2 and low.count(w.lower()) == 1]
    return later[min(n, len(later)) - 1] if later else shabd


def _state(names: dict, picture: str) -> bool:
    """Whether that state is the full one."""
    return any(w.startswith(("bhar", "tan", "phool", "bada")) for w in _norm(names.get(picture) or "").split())


# ---- shown ---------------------------------------------------------------------------------------------------------------------
def _path(world: dict, e: dict, naam: str) -> tuple:
    """(where it comes from, the mouth through which it goes out, where it rises to)."""
    from . import tasveer_karo
    a, b = tasveer_karo.kahan(world, e.get("se")), tasveer_karo.kahan(world, e.get("tak"))
    way = tasveer_karo.raah_tasveer(world, naam, a, b) or [list(a), list(b)]
    holes = [tasveer_karo.kahan(world, k) for k in [*(world.get("at") or {}), *(world.get("apni") or {})] if CHHED.search(str(k))]
    holes = [h for h in holes if h and min(a[1], b[1]) - 12 <= h[1] <= max(a[1], b[1]) + 2 and abs(h[0] - a[0]) < 16]
    muh = min(holes, key=lambda h: abs(h[0] - a[0])) if holes else way[len(way) // 2]
    top = b if b[1] < muh[1] - 8 else [muh[0], max(6.0, muh[1] - 34)]
    return [float(c) for c in a], [float(c) for c in muh], [float(c) for c in top]


def dikhao(w, s: dict, row: dict, world: dict, text: str, e: dict, verb: str, sid: str, on: str) -> bool:
    """One of ``KRIYA`` put into the line ``s`` ("hote"); False when it is none of them, or has no place."""
    from . import chhaya_film as cf
    from . import do_ghar, tasveer_karo
    if verb == "ghar":
        do_ghar.dikhao(s, e, sid, on)
        return True
    if verb == "bhaap":
        if not tasveer_karo.kahan(world, e.get("se")) or not tasveer_karo.kahan(world, e.get("tak")):
            return True
        a, muh, top = _path(world, e, str(e["bhaap"]))
        what = "H2O" if (world.get("naap") or "") not in tasveer_karo.DIKHTI else "drop"
        s.setdefault("hote", []).append({"id": sid, "kya": "bhaap", "what": what, "colour": "blue", "size": round(cf.fit_size("H2O", 1.25), 2) if what == "H2O" else .8, "se": a, "muh": muh, "tak": top, "pehle": e.get("pehle", 1), "kitne": e.get("kitne", 1), "on": on, **({"rahe": 1} if e.get("rahe") else {})})
        return True
    if verb == "kirnein":
        poly, a, b = e.get("poly") or tasveer_karo.ghera_ka(world, e["kirnein"]), tasveer_karo.kahan(world, e.get("se")), tasveer_karo.kahan(world, e["kirnein"])
        if len(poly) >= 3 and a and b:
            d = [b[0] - a[0], (b[1] - a[1]) * .5625]
            size = math.hypot(*d) or 1.0
            s.setdefault("hote", []).append({"id": sid, "kya": "kirnein", "par": str(e["kirnein"]), "poly": [[round(float(q[0]), 1), round(float(q[1]), 1)] for q in poly], "disha": [round(d[0] / size, 3), round(d[1] / size, 3)], "on": on})
        return True
    if verb == "bheed":
        poly = [[round(float(q[0]), 1), round(float(q[1]), 1)] for q in e.get("poly") or []]
        if len(poly) >= 3:
            size = rakba(poly)
            s.setdefault("hote", []).append({"id": sid, "kya": "kan", "what": e["what"], "colour": "blue", "par": str(e["par"]), "poly": poly, "pehle": e["pehle"], "kitne": e["kitne"], "n": 120 if e["what"] == "hawa" else int(max(34, min(130, size * 5.5))), "on": on, **{k: e[k] for k in ("yahin", "bina", "kidhar") if e.get(k)}})
        return True
    if verb == "kaam":
        spots = jagahen(world, e["kaam"])
        kaun = lambda x: ((tasveer_karo.kya(x, w.vastu, world)[0] or "dot"), tasveer_karo.kya(x, w.vastu, world)[1] or "gold")
        row_ = lambda names: [[what, rang, round(cf.fit_size(what, 1.5), 2)] for what, rang in map(kaun, names)]
        if spots:
            s.setdefault("hote", []).append({"id": sid, "kya": "kaam", "jagah": spots, "le": row_(e.get("le") or []) or [["dot", "blue", 1.9], ["dot", "gold", 1.9]], "de": row_(e.get("de") or []) or [["dot", "blue", 1.9], ["dot", "gold", 1.9]], "pehle": e.get("pehle", 1), "kitne": e.get("kitne", 1), "on": on, **({"paas": min(range(len(spots)), key=lambda i: abs(spots[i][0] - 50))} if e.get("pehle", 1) != e.get("kitne", 1) else {})})
        return True
    return False


def phir_dekho(was: dict, s: dict) -> None:
    """The line before showed this work grow slow, and this one says it of another ("photosynthesis ki apni reactions bhi dheemi"): another of those that do it is gone to, and what made the first slow is seen to do it again. Changed in ``s``."""
    near = lambda t: next((h for h in t.get("hote") or [] if h.get("kya") == "kaam" and h.get("paas") is not None), None)
    a, b = near(was), near(s)
    if not a or not b or float(b["pehle"]) <= float(a["kitne"]):
        return
    b["paas"] = (a["paas"] + 1) % len(b["jagah"]) if len(b["jagah"]) > 1 else b["paas"]
    before = {h.get("par"): h for h in was.get("hote") or [] if h.get("kya") == "kan"}
    for h in s["hote"]:
        if h.get("kya") == "kan" and not h.get("on") and h.get("par") in before:
            h["pehle"] = before[h["par"]]["pehle"]


PAAS = 26.0                      # of the screen's width: so large is what does the work in the near view


def nazdeek(s: dict, cut: dict) -> None:
    """A line whose work grows slow or quick is seen from near: one of those that do it, a quarter of the screen wide, in the midst of what it works in (the sample that Navin passed on 2 January 2027 showed one enzyme; BIE's film showed three, each a tenth wide). ``cut``: the thing, its ground and its pocket (``paas_se.tukda``), its pictures as addresses."""
    h = next(h for h in s["hote"] if h.get("kya") == "kaam" and h.get("paas") is not None)
    x, y, w, high = cut["box"]
    k = PAAS / w
    cx, cy = x + w / 2, min(y + high / 2, 96 - high * k / 2)
    at = lambda px, py: [cx + (px - x - w / 2) * k, cy + (py - y - high / 2) * k]
    jx, jy, rx, ry = cut["jeb"]
    h.update(chitra=cut["chitra"], peeche=cut["peeche"], chhota=cut["box"], box=[round(v, 2) for v in (*at(x, y), w * k, high * k)], jeb=[round(v, 2) for v in (*at(jx, jy), rx * k, ry * k)])
    h.pop("dikhe", None)
    for o in s["hote"]:
        if o.get("kya") == "kan":                        # what it works in is all round it
            o.update(poly=[[104, -6], [104, 50], [104, 106], [50, 106], [-4, 106], [-4, 50], [-4, -6], [50, -6]], bina=[[round(cx, 1), round(cy, 1), PAAS / 2]], n=210, sab=1)
            for key in ("kidhar", "moti", "kabhi", "star"):
                o.pop(key, None)


def jagahen(world: dict, naam) -> list:
    """Where the things of that name stand, each with its half width: the points known to lie in them, gathered into bodies."""
    from . import tasveer_karo
    from .chhaya_film import part_of
    part, poly = part_of(world, naam) or {}, tasveer_karo.ghera_ka(world, naam)
    inside, groups = [[float(c) for c in q] for q in part.get("inside") or []], []
    far = lambda p, q: math.hypot(p[0] - q[0], (p[1] - q[1]) * .5625)
    for q in inside:
        near = next((g for g in groups if any(far(q, p) < 7 for p in g)), None)
        near.append(q) if near else groups.append([q])
    if groups:
        return [[round(sum(q[0] for q in g) / len(g), 1), round(sum(q[1] for q in g) / len(g), 1), 5.0] for g in groups][:3]
    at = tasveer_karo.kahan(world, naam)
    wide = (max(q[0] for q in poly) - min(q[0] for q in poly)) / 2 if len(poly) >= 3 else 5.0
    return [[round(at[0], 1), round(at[1], 1), round(min(9.0, wide), 1)]] if at else []


def nishan(poly: list, kabhi: list = ()) -> list:
    """Where rays fall over a thing, side by side: [[x, y, until when they end on it]]. ``kabhi``: [(second, outline)] as the thing changes its shape; without it the outline stands."""
    shapes = [(0.0, poly), *kabhi]
    xs, ys = [q[0] for _, p in shapes for q in p], [q[1] for _, p in shapes for q in p]
    x0, x1, y0, y1, out = min(xs), max(xs), min(ys), max(ys), []
    step = max(2.2, math.sqrt(max(1.0, (x1 - x0) * (y1 - y0) * .5625) / 42))
    r, y = 0, y0 + step * .9
    while y < y1:
        x = x0 + step * (.45 if r % 2 else .95)
        while x < x1 + step * .3:
            till = 0.0
            for i, (at, p) in enumerate(shapes):
                if not andar_hai(p, x, y):
                    break
                till = shapes[i + 1][0] if i + 1 < len(shapes) else 999.0
            out.append([round(x, 1), round(y, 1), round(till, 2)])
            x += step
        y += step / .5625
        r += 1
    return out


def cheezein(h: dict) -> list:
    """What of the kit one of them draws."""
    return [h["what"]] if h.get("what") else [x[0] for x in (h.get("le") or []) + (h.get("de") or [])]


def andar_hai(poly: list, x: float, y: float) -> bool:
    inside, j = False, len(poly) - 1
    for i, (ax, ay) in enumerate(poly):
        bx, by = poly[j]
        if (ay > y) != (by > y) and x < (bx - ax) * (y - ay) / ((by - ay) or 1e-9) + ax:
            inside = not inside
        j = i
    return inside
