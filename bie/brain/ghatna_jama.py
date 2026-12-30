"""Where does it gather, and what runs out? (30 December 2026): the ask for a world in which, in the end, everything stops.

Why. In a cycle every part lives on the next. Shut one and all the others stop, so "who goes on, who stops?" is no fair ask there (``ghatna_khel.sawaal`` finds none). What parts one shut world from another
is where things pile up and what is used up. That is how the cycle was found in the first place: the light is put out, and one substance grows while another vanishes. The child touches the place where it
will gather, then the place that will be empty, and only then the world runs, with the count of each place standing at it.

What is right is asked of the diary and not written by anyone: grown is a place that ends with more than it ever had while nothing was shut (or with every seat taken, where that is not its daily
state); run out is one that ends empty and is not so by day. The ask is made only when both are there, when a wrong place is there too, and when it comes out the same however long each part takes.

The step (``kism`` "jama"): ``band``; ``poochho`` [the two questions]; ``badhega``, ``ghatega``: the places that are right; ``jagahen``: all that can be touched; ``gino``: [[place, the thing's key, its name, the
name of many]]; ``tak``: till when it is shown; ``kyun`` {"badhega": {place: why, as beats}, "ghatega": the same}; ``jawab``: both in a sentence."""
from __future__ import annotations

from .saancha import ghatna

NIRBHAR = (0.55, 1.8)                           # each part once nearly twice as fast and once as slow (as ``ghatna.pakka``)
LAMBA = 60.0                                    # s of the whole world by which its daily state is known


def _lamba(model: dict) -> float:
    return LAMBA * (4 if model.get("ek_ek") else 1)                  # where one works at a time a round of the whole takes so much longer


def _roz(whole, key: str, se: float) -> tuple:
    """(the most, the mean) of a place while nothing is shut, once it runs."""
    rows, most, area = whole.levels.get(key, []), 0, 0.0
    for n, (t, many) in enumerate(rows):
        end = rows[n + 1][0] if n + 1 < len(rows) else whole.T
        if end > se:
            most, area = max(most, many), area + many * (end - max(t, se))
    return most, area / max(1e-6, whole.T - se)


def _kahan(model: dict, run, whole) -> tuple:
    """({key: how many more than ever}, [keys that have run out]) when a shut world has come to rest. Only things that the parts hand to one another: a store that never ends tells nothing."""
    made, used = {k for h in model["hisse"] for k in h["deta"]}, {k for h in model["hisse"] for k in h["leta"]}
    grown, gone = {}, []
    for key in sorted(made & used):
        thing, place = ghatna._todo(key)
        if not model["jagah"][place]["dikhe"]:
            continue
        n, seats, (most, mean) = run.ginti(key, run.T), model["jagah"][place]["seat"].get(thing), _roz(whole, key, run.band_se)
        if n >= 2 and (n > most or seats and n == seats and mean < 0.7 * seats):
            grown[key] = n - mean
        elif n == 0 and most >= 1 and mean >= 0.4:
            gone.append(key)
    return grown, gone


def sach(model: dict, band: str, run, whole) -> tuple | None:
    """What has grown and what has run out, or None when that hangs on the times code has chosen, or when there is nothing to choose."""
    grown, gone = _kahan(model, run, whole)
    places = {ghatna._todo(k)[1] for k in run.levels if model["jagah"][ghatna._todo(k)[1]]["dikhe"]}
    up, down = {ghatna._todo(k)[1] for k in grown}, {ghatna._todo(k)[1] for k in gone}
    if not up or not down or up & down or 4 * len(up) * len(down) > len(places) * (len(places) - 1):      # who touches any two places is right once in four at the most
        return None
    for h in model["hisse"]:
        for by in NIRBHAR:
            tez = {h["id"]: by}
            a, b = _kahan(model, ghatna.ruki_duniya(model, band, tez=tez), ghatna.chalao(model, T=run.band_se + _lamba(model) * max(1.0, by), tez=tez))
            if set(a) != set(grown) or set(b) != set(gone):
                return None
    if any(run.ginti(k, run.T) <= run.ginti(k, run.band_se) for k in grown):      # it was as full when it was shut: he is to see it grow
        return None
    return grown, gone


def _aakhri(run, key: str) -> float:
    """When the last one came to a place or left it."""
    return max([t for t, _ in run.levels.get(key, []) if t > run.band_se] or [run.band_se])


def _kyun(model: dict, band: str, run, ruka: dict, bol, grown: dict, gone: list) -> dict:
    """The two whys, as beats (see ``ghatna_khel.kahani``)."""
    at = lambda k: "@" + ghatna._todo(k)[1]
    parts, B, out = model["hisse"], bol.hissa[band], {"badhega": {}, "ghatega": {}}
    lo, do = lambda k: [h["id"] for h in parts if k in h["leta"]], lambda k: [h["id"] for h in parts if k in h["deta"]]
    names = lambda ids: " aur ".join(bol.se(f) for f in ids)
    big = lambda s: s[0].upper() + s[1:] if s[:1].isascii() else s

    def story(rows, k):
        now, beats, marks = run.band_se, [], [[band, "band"]]
        for r in rows:
            marks += r.get("nishan", [])
            se = max(now, r.get("se", now))
            now = max(se, r.get("tak", se))
            beats.append({"bol": big(r["bol"]), "se": round(se, 2), "tak": round(now, 2), "der": r.get("der", 3.2), "dekho": list(dict.fromkeys(r["dekho"])), "teer": r.get("teer"), "nishan": [list(m) for m in marks], "nag": [], "gino": [[at(k), k, bol.cheez(k), bol.bahut(k)]]})
        return beats

    for k in sorted(grown, key=lambda q: (band not in lo(q), -grown[q])):
        w, many, place, n = bol.ling(k), bol.bahut(k), bol.mein(k), run.ginti(k, run.T)
        came, went = [f for f in do(k) if f != band], lo(k)
        rows = [{"bol": f"{place} {many} {names(came)} se aat{w['e']} hain, aur aage {names(went)} le jaat{'e' if len(went) > 1 else bol.hling(went[0])['a']} hai{'n' if len(went) > 1 else ''}.", "dekho": [*came, at(k), *went], "der": 4.2}]
        if band in went:
            rows.append({"bol": f"Lekin {B} band hai.", "dekho": [band], "der": 2.2})
        else:
            rows.append({"bol": f"{B} band hua, to {bol.kaam_ka(went[0])} bhi ruk gaya.", "dekho": [band, went[0]], "nishan": [[went[0], "ruka"]], "der": 3.4})
        rows.append({"bol": f"{names(came)} ka kaam thodi der aur chala. {big(many)} aat{w['e']} {w['gaye']}, par le jaane wala koi nahi.", "tak": _aakhri(run, k), "dekho": [*came, at(k)], "der": 6.0})
        rows.append({"bol": f"Isliye yahan {n} {many} jama ho {w['gaye']}.", "tak": run.T, "dekho": [at(k)], "nishan": [[at(k), "bhara"]]})
        out["badhega"][at(k)] = story(rows, k)
    for k in sorted(gone, key=lambda q: (band not in do(q), _aakhri(run, q))):
        w, thing, place = bol.ling(k), bol.cheez(k), bol.me(k)
        eats, makes = [f for f in lo(k) if f != band] or lo(k), do(k)
        rows = [{"bol": f"Jo {bol.bahut(k)} bach{w['e']} th{'i' if w['e'] == 'i' else 'e'}, unhe {names(eats)} ne le liya.", "tak": _aakhri(run, k), "dekho": [*eats, at(k)], "der": 4.6},
                {"bol": f"{w['naya']} {thing} banane ka kaam {names(makes)} ka hai.", "dekho": [*makes, at(k)], "teer": [makes[0], at(k)]}]
        if band in makes:
            rows.append({"bol": f"Lekin {B} band hai.", "dekho": [band], "der": 2.2})
        else:
            why = next((x for x in ghatna.kyun(model, band, makes[0], run, ruka)), None) if makes[0] in ruka else None
            lack = f"Use {bol.cheez(why['key'])} chahiye, aur {bol.hissa[band]} band hone se woh ab nahi mil rah{bol.ling(why['key'])['a']}." if why and why["wajah"] == "khaali" else f"{B} band hai, isliye uska kaam bhi ruk gaya."
            rows.append({"bol": lack, "dekho": [makes[0], *([at(why["key"])] if why and why.get("key") else []), band], "nishan": [[makes[0], "ruka"]], "der": 4.0})
        rows.append({"bol": f"Isliye {place} tak {w['naya']} {thing} nahi aa rah{w['a']}. Jo tha, khatam ho gaya.", "tak": run.T, "dekho": [at(k)], "nishan": [[at(k), "khaali"]]})
        out["ghatega"][at(k)] = story(rows, k)
    return out


def kadam(p: dict, model: dict, band: str, run, ruka: dict, bol) -> dict | None:
    """The step for one shut part, or None when there is no fair ask in it."""
    if any(h.get("gaadi") or h.get("paidal") for h in model["hisse"]):       # those that go carry things about: what is on them is at no place
        return None
    got = sach(model, band, run, ghatna.chalao(model, T=run.band_se + _lamba(model)))
    if not got:
        return None
    grown, gone = got
    at = lambda k: "@" + ghatna._todo(k)[1]
    inner = {k for h in model["hisse"] for k in h["deta"]} & {k for h in model["hisse"] for k in h["leta"]}
    seen = [k for k in run.levels if model["jagah"][ghatna._todo(k)[1]]["dikhe"] and k in inner]
    list_ = lambda ks: " aur ".join(dict.fromkeys(bol.bahut(k) for k in ks))
    B = bol.hissa[band]
    if {bol.bahut(k) for k in grown} & {bol.bahut(k) for k in gone}:      # the same thing here and there: only with its place does the sentence say anything
        list_ = lambda ks: " aur ".join(f"{bol.mein(k)} {bol.bahut(k)}" for k in ks)
    return {"kism": "jama", "band": band, "poochho": [f"{B} band hai. Ab sabse zyada kahan jama hoga?", "Aur kahan bilkul khatam ho jaayega?"], "badhega": sorted({at(k) for k in grown}), "ghatega": sorted({at(k) for k in gone}),
            "jagahen": ["@" + n for n, r in model["jagah"].items() if r["dikhe"]], "gino": [[at(k), k, bol.cheez(k), bol.bahut(k)] for k in seen], "tak": round(run.T - 0.1, 2), "kyun": _kyun(model, band, run, ruka, bol, grown, gone),
            "jawab": f"{B} band hone par {list_(grown)} jama {'hue' if len(grown) > 1 or bol.ling(next(iter(grown)))['a'] == 'a' else 'hui'}, aur {list_(gone)} khatam ho {'gaye' if len(gone) > 1 or bol.ling(gone[0])['a'] == 'a' else 'gayi'}."}
