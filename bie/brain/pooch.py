"""Touch a thing, choose a question, and the world answers by doing it (31 December 2026).

Why. Of two hundred real questions of learners half words could be read right in twenty-one (Astra's Kaam 31); with two taps, the thing and one of a few short questions, thing and kind are plain in 143. And an answer that runs is
understood without a word (Kaam 32). What went wrong there was the question itself: 258 of 1,092 supposed something that was not so ("why did the electron not arrive?" when it had). So here no question speaks of a moment: each asks
what a part does in this world, and the slip of the chain (``bie.dhaara-parchi/1``) says that it does it.

Four kinds, for every part of every chain: from where it gets a thing; where that goes; what its work is; and what comes of it when it stands still. For the first three the telling of the film (``ghatna_kahani``) is asked to show
just that, and a question that it cannot show is not there. For the last the same world runs with that one part standing (``galat_duniya``): who stops first, for want of what, is read from its diary; and when nobody stops, that is
the answer. After an answer comes the next question on the same way: he had it from B6f; from where has B6f got it? So a learner walks back along the chain as far as it goes.

``banao`` makes it all beforehand, with no AI; ``kitab_panna.html`` puts it before the finger. No subject is known here."""
from __future__ import annotations

from .galat_duniya import duniya as ruki
from .saancha import ghatna
from .saancha.ghatna import _todo

SCHEMA = "bie.pooch/1"
KITNE = 4                                           # so many questions at the most stand before the child at once
EK_PAL = 4.4                                        # s for one thing to happen, with how it stood before
RUKA = 9.0                                          # s: a world with one part standing, from how it was to when all are still


def sawaal(p: dict, model: dict, naam: dict | None = None) -> list:
    """Every question that this world can be asked: [{"kis": part, "kism": "kahan se" | "kahan ko" | "kaam" | "na ho", "q", "a", "pal": what is to be seen, "doosra": the other part it speaks of}]. ``naam``: {part or place: the name that the film
    gives it}."""
    from . import ghatna_khel as gk
    b, naam, out = gk.Bol(p, model), naam or {}, []
    dikhe = {h["naam"] for h in p["hisse"] if h.get("sirf_dikhao")}
    parts = [h for h in model["hisse"] if not h.get("chalata") and h["naam"] not in dikhe]
    kaha = lambda f: str(naam.get(f) or b.hissa[f])
    se = lambda f: gk.tirchha(kaha(f), next((h for h in p["hisse"] if h["naam"] == b.hissa[f]), {}))
    pal = lambda key, a, z: [{"shabd": b.cheez(key), "cheez": b.cheez(key), "kriya": "aana-jaana", "se": a, "tak": z, "dikhe": ""}]
    for h in parts:
        f, mine = h["id"], b.hissa[h["id"]]
        for side, kism in (("leta", "kahan se"), ("deta", "kahan ko")):
            for key in h[side]:
                w, other = b.ling(key), [x["id"] for x in parts if key in x["deta" if side == "leta" else "leta"] and x["id"] != f]
                if len(other) != 1:                                  # it lies in a store that nobody fills, or more than one does: there is no one answer
                    continue
                o = other[0]
                if side == "leta":
                    out.append({"kis": f, "kism": kism, "q": f"{se(f)} ko {b.cheez(key)} kahan se milt{w['a']} hai?", "a": f"{gk.bada(b.cheez(key))} {se(o)} se aat{w['a']} hai.", "pal": pal(key, b.hissa[o], mine), "doosra": o})
                else:
                    out.append({"kis": f, "kism": kism, "q": f"{se(f)} ke baad {b.cheez(key)} kahan jaat{w['a']} hai?", "a": f"{gk.bada(b.cheez(key))} {se(o)} ke paas jaat{w['a']} hai.", "pal": pal(key, mine, b.hissa[o]), "doosra": o})
        if h["leta"] or h["deta"]:
            a, z = list(h["leta"].items()), list(h["deta"].items())
            ek = len(a) == len(z) == 1 and a[0][1] == z[0][1] and b.cheez(a[0][0]) == b.cheez(z[0][0]) and not b.paar(f)
            dena, lena = ([x["id"] for x in parts if key in x[side] and x["id"] != f] for key, side in ((a[0][0], "deta"), (z[0][0], "leta"))) if ek else ([], [])
            kaam = f"{kaha(f)} {b.tir(a[0][0])} ko {se(dena[0])} se {se(lena[0])} tak le jaat{b.hling(f)['a']} hai." if len(dena) == len(lena) == 1 else gk.kaam(p, model, f)      # (from whom to whom, and not from which seat to which)
            wahi = next(((x, y) for x, _ in a for y, _ in z if _todo(x)[0] == _todo(y)[0] and x != y), None)      # what it takes at one place and gives at another is followed the whole way; of what it makes, the making is seen
            naya = next((y for y, _ in z if _todo(y)[0] not in {_todo(x)[0] for x, _ in a}), None)
            if wahi and len(dena) == len(lena) == 1:
                pals = pal(wahi[0], b.hissa[dena[0]], mine) + pal(wahi[1], mine, b.hissa[lena[0]])
            elif naya or wahi:                                       # what it makes comes out of it, to the place where it is laid; else from the one place to the other
                pals = pal(naya, mine, b.jagah(naya)) if naya else pal(wahi[1], b.jagah(wahi[0]), b.jagah(wahi[1]))
            else:
                pals = [{"shabd": kaha(f), "cheez": mine, "kriya": "chamakna", "se": None, "tak": None, "dikhe": f"{mine} kaam kare"}]
            out.append({"kis": f, "kism": "kaam", "q": f"{se(f)} ka kaam kya hai?", "a": kaam, "pal": pals, "doosra": None})
    return out


def rukne_par(p: dict, model: dict, f: str, naam: dict | None = None) -> tuple:
    """(what comes of it when this part stands still, in one or two sentences, and the part that stops first or None), read from the diary of the world in which it stands."""
    from . import ghatna_khel as gk
    b, naam = gk.Bol(p, model), naam or {}
    run, dikhe = ghatna.ruki_duniya(model, f), {h["naam"] for h in p["hisse"] if h.get("sirf_dikhao")}
    ruka = ghatna.kaun_ruka(model, f)
    kab = ghatna.farq_se(model, run, ruka) if ruka else {}
    row = lambda g: next((h for h in p["hisse"] if h["naam"] == b.hissa[g]), {})
    kaha = lambda g: str(naam.get(g) or b.hissa[g])
    se = lambda g: gk.tirchha(kaha(g), row(g))
    kram = [g for g in sorted(ruka, key=lambda g: kab.get(g, {"t": ruka[g]})["t"]) if b.hissa[g] not in dikhe]
    kyun = {g: (ghatna.ant_ki_wajah(run, g) or [[None]])[0] for g in kram}
    kram = [g for g in kram if kyun[g][0] in ("khaali", "bhara")]
    if not kram:
        left = next((k for k in next(h for h in model["hisse"] if h["id"] == f)["leta"] if any(k in h["deta"] for h in model["hisse"])), None)      # nobody waits for it: what it no longer takes is seen to pile up, and no more is claimed
        return f"Baaki sab chalta rehta hai, aur {b.bahut(left)} {b.mein(left)} jama hot{b.ling(left)['a']} jaat{b.ling(left)['a']} hai." if left else "Is duniya mein baaki sab waise hi chalta rehta hai.", None
    khaali = [g for g in kram if kyun[g][0] == "khaali"]
    g = (khaali or kram)[0]                                          # who lacks what the still one gave is told before who has no room for what he brings
    me, said = b.hling(g), kyun[g]
    first = f"{se(g)} ko {b.cheez(said[1])} nahi milt{b.ling(said[1])['a']}, isliye {kaha(g)} ruk jaat{me['a']} hai." if said[0] == "khaali" else f"{se(g)} ke liye {b.mein(said[1])} jagah nahi bachti, isliye {kaha(g)} ruk jaat{me['a']} hai."
    rest = len(kram) - 1
    return first + (" Phir ek-ek karke baaki sab bhi rukte hain." if rest and rest + 2 >= len([h for h in model["hisse"] if not h.get("chalata") and h["naam"] not in dikhe]) else f" Uske baad {se(next(x for x in kram if x != g))} bhi." if rest else ""), g


def banao(parchi: dict, world: dict | None = None, tasveer=None, told: dict | None = None) -> dict | None:
    """What the page plays: {"sawaal": [{"q", "a", "kism", "kis", "duniya": which world, "chal": [from, till], "aage": [the questions that come next]}], "kis": {part or place: [numbers of its questions, the best first]},
    "duniyaen": [{"khel": the stage's data that differ from the told film's, "film"}]}. ``told``: the page's own told film, whose names things bear."""
    from . import ghatna_film as gf, ghatna_kahani as gkh, ghatna_khel as gk
    from .dhaara_shot import dikhta
    from .kitab_panna import drishya_ghatna
    p = gk.ek_ling(parchi)
    model = ghatna.se_parchi(p)
    naam = {**gf.film_ke_naam(p, model), **{k: v for k, v in ((told or {}).get("naye_naam") or {}).items()}}
    rows = sawaal(p, model, naam)
    if not rows:
        return None
    duniyaen, out, main = [], [], {}
    for r in rows:                                                   # each answer is a telling of its own: how it stood, what happens, what comes of it, whatever was asked before
        film = gf.banao(p, [{"point": p.get("point"), "n": 1, "bol": r["a"], "pal": r["pal"]}], sec={0: EK_PAL * len(r["pal"]) + 1.0})
        if not dikhta(film)[0] or any(a.get("kami") for a in film["asks"]):
            continue
        its = drishya_ghatna(film)[0]["chal"] if film.get("kahani") else None
        khel = {"runs": {k: gk.diary(x) for k, x in film["runs"].items()}, **({"kahani": gkh.dikhao(film["kahani"], film)} if film.get("kahani") else {})}
        main = main or khel
        duniyaen.append({"khel": khel, "film": {**{k: film[k] for k in ("gaanth", "nazar", "naye_naam", "baaki") if k in film}, "naye_naam": {**film["naye_naam"], **naam}}})
        out.append({**{k: r[k] for k in ("kis", "kism", "q", "a", "doosra")}, "duniya": len(duniyaen) - 1, "chal": its or [round(film["lines"][0]["a"], 2), round(film["lines"][0]["b"], 2)]})
    for x in duniyaen[1:]:                                           # (what the first world has said already is not said again)
        x["khel"]["kahani"] = {k: v for k, v in (x["khel"].get("kahani") or {}).items() if v != (main.get("kahani") or {}).get(k)}
    for h in model["hisse"]:
        if h.get("chalata") or next((x for x in p["hisse"] if x["naam"] == h["naam"]), {}).get("sirf_dikhao"):
            continue
        said, g = rukne_par(p, model, h["id"], naam)
        still = ruki(parchi, h["naam"], world, tasveer, told)["jhooth"]
        still["khel"]["kahani"] = {k: v for k, v in (still["khel"].get("kahani") or {}).items() if v != (main.get("kahani") or {}).get(k)}      # only what is other in this world: its states
        jaldi = min(1.0, RUKA / still["chal"][1])                     # nobody speaks here: it goes by a little sooner
        still["film"]["gaanth"] = [[round(a * jaldi, 2), b, r] for a, b, r in still["film"]["gaanth"]]
        still["film"]["nazar"] = [{**r, "a": round(r["a"] * jaldi, 2), "nishan": [[h["id"], "band"]]} for r in still["film"]["nazar"]]
        duniyaen.append({"khel": still["khel"], "film": still["film"], "tag": f"{gk.bada(str(naam.get(h['id']) or h['naam']))} ruk{'i' if gk.Bol(p, model).hling(h['id'])['a'] == 'i' else 'a'} hua hai"})
        out.append({"kis": h["id"], "kism": "na ho", "q": f"{gk.bada(str(naam.get(h['id']) or h['naam']))} ruk jaaye toh kya hoga?", "a": said, "doosra": g, "duniya": len(duniyaen) - 1, "chal": [0.0, round(still["chal"][1] * jaldi, 2)]})
    kis: dict = {}
    kahe = {x for r in (told or {}).get("nazar") or [] for x in r["naam"]}      # a small place bears a name on the page only where the film has named it
    for i, r in enumerate(out):
        kis.setdefault(r["kis"], []).append(i)
    kram = {"kahan se": 0, "kahan ko": 1, "kaam": 2, "na ho": 3}
    for f, its in kis.items():
        its.sort(key=lambda i: (kram[out[i]["kism"]], i))
        while len(its) > KITNE:                                      # of several things that go one way the first is enough: the work's own answer names them all
            same = [i for i in its if [out[j]["kism"] for j in its].count(out[i]["kism"]) > 1]
            its.remove(same[-1] if same else its[-2])
    for h in model["hisse"]:                                         # a small place is asked through the part that fills it, and the one that takes from it
        for side, kism in (("deta", "kahan ko"), ("leta", "kahan se")):
            for key in h[side]:
                place = "@" + _todo(key)[1]
                if p["jagah"][_todo(key)[1]].get("chhota") and (told is None or place in kahe):
                    kis.setdefault(place, [])
                    kis[place] += [i for i, r in enumerate(out) if r["kis"] == h["id"] and r["kism"] == kism and i not in kis[place]]
    for i, r in enumerate(out):                                      # the next question on the same way
        want = {"kahan se": ("kahan se", "kaam"), "kahan ko": ("kahan ko", "kaam"), "kaam": ("na ho",), "na ho": ("kaam", "na ho")}[r["kism"]]
        whose = r["doosra"] or r["kis"]
        r["aage"] = [j for k in want for j, x in enumerate(out) if x["kis"] == whose and x["kism"] == k and j != i][:2]
        r.pop("doosra")
    return {"schema": SCHEMA, "sawaal": out, "kis": {k: v for k, v in kis.items() if v}, "duniyaen": duniyaen, "naam": {k: str(naam.get(k) or v) for k, v in {**{h["id"]: h["naam"] for h in model["hisse"]}, **{"@" + n: j["naam"] for n, j in model["jagah"].items()}}.items() if k in kis}}
