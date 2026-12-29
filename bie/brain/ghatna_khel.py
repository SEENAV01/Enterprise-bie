"""The chain game of separate things: who stops, when, why, and what if it had not (29 December 2026).

Made from Navin's verdict on the first chain game ("Kaunsa hissa band hai", not accepted; rules TG-17 to TG-22 of NIYAM.md). From a chain slip
and its diary (``saancha/ghatna``) code makes, for any subject:

- ``dekho``: the world runs; the child may touch a part to hear its work, or one thing to go along with it;
- ``kaise``: one part is shut. For every other part he says how it will fare: it goes on, it stops with nothing to work on, or it stops with no room
  for what it has made. So "all of them" is no answer, and the reason is thought of before the run and not after it;
- ``pakdo``: a part is shut and nobody says which. A wrong guess is not judged: its own world is run, and then the child is asked a question that he can answer
  from what he sees ("there it would have piled up here; here it is empty: is the fault before this place or after it?");
- after each, the ``kahani``: why one part stopped, as a string of events of the diary, each sentence with its own event ("PC ne ek electron le liya", "Isliye electron PC ke paas hi reh gaya",
  "Ab b6f agla electron kise de?"), and last what would have been, with the shut part opened again.

What code proves before a child sees it: every link of every ``kahani`` is a cause (``ghatna.kaato``: cut there and nowhere else, the part goes again); who stops
does not hang on the times code has chosen; no blind player wins (the same answer for all, the first of the list, all that can be
picked); and where the slip says what the source says of a shut part, the diary agrees. No AI is asked."""
from __future__ import annotations

import json
from pathlib import Path

from . import dhaara_drishya as dd
from . import dhaara_parchi as dp
from .saancha import ghatna

KHEL = Path(__file__).resolve().parent / "khel"

SCHEMA = "bie.ghatna-khel/1"
HAAL = ("chalega", "khaali", "bhara")           # how a part fares
KITNE = 3                                       # asks of each kind
LING = {"m": {"a": "a", "e": "e", "liya": "liya", "gaya": "gaya", "gaye": "gaye", "agla": "agla", "naya": "naya", "tha": "tha", "di": "diya", "aaya": "aaya", "khada": "khada"},
        "f": {"a": "i", "e": "i", "liya": "li", "gaya": "gayi", "gaye": "gayi", "agla": "agli", "naya": "nayi", "tha": "thi", "di": "di", "aaya": "aayi", "khada": "khadi"}}


class KhelError(ValueError):
    """No fair game can be made of this, and why."""


class Bol:
    """The names of a slip, and the words that must agree with them."""

    def __init__(self, p: dict, model: dict):
        self.p, self.model = p, model
        self.hissa = {h["id"]: h["naam"] for h in model["hisse"]}
        self.gaadi = {h["id"] for h in model["hisse"] if h.get("gaadi")}

    def cheez(self, key: str) -> str:
        thing = ghatna._todo(key)[0]
        return str((self.p["cheez"].get(thing) or {}).get("naam") or thing)

    def bahut(self, key: str) -> str:
        """The name when there are many of it ("boriyan"), where the slip gives one."""
        return str((self.p["cheez"].get(ghatna._todo(key)[0]) or {}).get("bahut") or self.cheez(key))

    def ling(self, key: str) -> dict:
        return LING["f" if str((self.p["cheez"].get(ghatna._todo(key)[0]) or {}).get("ling") or "m") == "f" else "m"]

    def hling(self, f: str) -> dict:
        return LING["f" if next((str(h.get("ling")) for h in self.p["hisse"] if h["naam"] == self.hissa[f]), "") == "f" else "m"]

    def jagah(self, key: str) -> str:
        return self.model["jagah"][ghatna._todo(key)[1]]["naam"]

    def chhota(self, key: str) -> bool:
        return self.model["jagah"][ghatna._todo(key)[1]]["chhota"]


# ---- why, as a string of events --------------------------------------------------------------------------------
def _pichhla(run, f: str, key: str, side: str) -> dict | None:
    """The last event in which a part put a thing at a place (or took one from there)."""
    got = None
    for e in run.kaam:
        if e.get("f") != f:
            continue
        if side == "do" and e["k"] in ("utaar", "do") and e["key"] == key:
            got = e
        if side == "lo" and (e["k"] == "laad" and e["key"] == key or e["k"] == "kaam" and any(k == key for _, k, _ in e["liya"])):
            got = e
    return got


def _nag(e: dict | None, key: str, side: str) -> list:
    if not e:
        return []
    return [n for n, k, _ in e["liya"] if k == key] if e["k"] == "kaam" else [e["nag"]]


def kahani(p: dict, model: dict, band: str, f: str, run=None, ruka: dict | None = None) -> list:
    """The beats of why a part stopped: [{"bol", "se", "tak" (s of the diary that is shown), "der" (s on the screen), "dekho": [parts "f2", places "@PC"], "teer": [from, to] or None,
    "nishan": [[id, "band" | "ruka" | "khaali" | "bhara"]], "nag": [numbers of the things spoken of], "khula": in the world where the shut part goes again}]."""
    run = run or ghatna.ruki_duniya(model, band)
    ruka = ruka if ruka is not None else ghatna.kaun_ruka(model, band)
    b, links, out, marks = Bol(p, model), ghatna.kyun(model, band, f, run, ruka), [], [[band, "band"]]
    at, now = lambda key: "@" + ghatna._todo(key)[1], [run.band_se]
    parts = {h["id"]: h for h in model["hisse"]}

    def beat(bol, se=None, tak=None, der=2.6, dekho=(), teer=None, nag=(), **more):
        """Nothing goes back in time: a sentence stands where the one before it ended, or later."""
        se = now[0] if se is None else max(now[0], se)
        now[0] = max(se, tak if tak is not None else se)
        out.append({"bol": bol, "se": round(se, 2), "tak": round(now[0], 2), "der": der, "dekho": list(dict.fromkeys(dekho)), "teer": teer, "nishan": [list(m) for m in marks], "nag": list(nag), **more})
    chain = links[::-1]                                              # from the shut part outwards, as it happened
    for n, link in enumerate(chain):
        ends, se, key = link["f"], link["se"], link["key"]
        g, h, first, car, me = b.hissa[ends], b.hissa[se], n == 0, bool(parts[ends].get("gaadi")), b.hling(ends)
        stopped = f"Lekin {h} band hai." if first else f"Lekin {h} ka kaam to ruk chuka hai."
        when = max(ruka[ends], run.band_se)
        if link["wajah"] == "chalak":
            beat(f"{g} khud nahi chal{me['e'] if car else me['a']}. {'Use' if not car else 'Unhe'} {h} chalata hai.", dekho=[ends, se], teer=[se, ends])
            beat(stopped, dekho=[se], der=2.2)
            marks.append([ends, "ruka"])
            beat(f"Isliye {g} wahin ke wahin ruk {me['gaye']}." if car else f"Isliye {g} ka kaam ruk {'gaya'}.", when, when + 2.5, dekho=[ends], der=3.0)
            continue
        thing, many, place, s, w, small = b.cheez(key), b.bahut(key), b.jagah(key), at(key), b.ling(key), b.chhota(key)
        if link["wajah"] == "bhara":
            e = _pichhla(run, ends, key, "do")
            t0, t1 = (max(now[0], e["t0"]), max(now[0], e["t1"])) if e else (when, when)
            nag = [e["nag"]] if e else []
            if t0 - now[0] > 2.5 and not first:                      # it went on filling while the next one already stood
                beat(f"Udhar {g} abhi chal rah{me['a']} {me['tha']}. {place} mein {many} aat{w['e']} {w['gaye']}, aur jagah bhar gayi.", now[0], t1, der=min(8.0, max(4.5, 0.5 * (t1 - now[0]))), dekho=[ends, s])
            elif small:
                beat(f"{'Dekho, ' if first else ''}{place} ne ek {thing} le {w['liya']}.", t0, t1, der=3.0, dekho=[ends, s], nag=nag)
            else:
                beat(f"{'Dekho, ' if first else ''}{place} mein ek aur {thing} aa {w['gaya']}. Ab wahan jagah nahi bachi.", t0, t1, der=3.0, dekho=[ends, s], nag=nag)
            beat(f"Ab {place} ko yeh {h} ko dena hai." if small else f"Yahan se {many} aage le jaane ka kaam {h} ka hai.", dekho=[s, se], teer=[s, se], nag=nag if small else ())
            beat(stopped, dekho=[se, s], der=2.2)
            marks.append([s, "bhara"])
            full = _khade(run, key, now[0])
            beat(f"Isliye {many if len(full) > 1 else thing} {place + ' ke paas' if small else place + ' mein'} hi reh {w['gaye'] if len(full) > 1 else w['gaya']}.", dekho=[s], nag=full)
            wait = _khadi(run, ends, now[0]) if car else None
            if wait:                                                 # the next one comes, loaded, and finds no room
                beat(f"Ab agl{me['a']} {g} {me['aaya']}. Woh {thing} kahan utaare?", now[0], wait + 0.4, der=min(7.0, max(3.4, 0.6 * (wait - now[0]))), dekho=[ends, s], sawaal=True)
                marks.append([ends, "ruka"])
                beat(f"Kahin jagah nahi. Isliye {g} wahin {me['khada']} reh {me['gaya']}.", dekho=[ends, s])
            else:
                beat(f"Ab {g} {w['agla']} {thing} {'kise de' if small else 'kahan rakhe'}?", when, dekho=[ends, s], teer=[ends, s], nag=full, der=3.0, sawaal=True)
                marks.append([ends, "ruka"])
                beat(f"Kahin jagah nahi. Isliye {g} ka kaam bhi ruk gaya.", dekho=[ends])
        elif link["wajah"] == "khaali":
            e, need = _pichhla(run, ends, key, "lo"), 1 if car else parts[ends]["leta"][key]
            some = e is not None and e["t0"] >= now[0] - 0.05
            beat(f"{g} ko {thing} chahiye. Woh {place} se milt{w['a']} hai.", dekho=[ends, s], teer=[s, ends])
            beat(f"{place} tak {thing} pahunchane ka kaam {h} ka hai.", dekho=[se, s], teer=[se, s])
            beat(stopped, dekho=[se], der=2.2)
            if some:
                beat(f"Jo {thing} bach{w['a']} {w['tha']}, woh {g} ne le {w['liya']}.", e["t0"], e["t0"] + 1.0, der=3.0, dekho=[ends, s], nag=_nag(e, key, "lo"))
            left = _khade(run, key, run.T)
            marks.append([s, "kam" if left else "khaali"])
            beat(f"Ab {place} mein sirf {len(left)} {thing} hai, aur {g} ko {need} chahiye. {w['naya'].capitalize()} {thing} aa hi nahi rah{w['a']}." if left else f"Ab {place} khaali hai. {w['naya'].capitalize()} {thing} aa hi nahi rah{w['a']}.", when, dekho=[s, se], nag=left)
            marks.append([ends, "ruka"])
            beat(f"Isliye {g} wahin {me['khada']} reh {me['gaya']}." if car else f"Isliye {g} ka kaam ruk gaya.", when, dekho=[ends])
        else:
            more = parts[ends]["kab"]["se"] in (">", ">=")
            beat(f"{g} tabhi chalt{me['a']} hai jab {place} mein {many} {'zyada' if more else 'kam'} ho.", dekho=[ends, s], teer=[s, ends])
            beat(f"Yeh kaam {h} ka tha. " + stopped, dekho=[se, s])
            marks.append([ends, "ruka"])
            beat(f"Isliye {g} ka kaam ruk gaya.", when, dekho=[ends])
    # and if it had not been shut
    link = links[0]
    key, g, me = link["key"], b.hissa[f], b.hling(f)
    marks[:] = []
    beat(f"Ab socho {b.hissa[band]} band na hot{b.hling(band)['a']}.", run.T, dekho=[band], der=2.0, khula=True)
    on = f"{g} chalt{me['a']} reht{me['a']}" if parts[f].get("gaadi") else f"{g} ka kaam chalta rehta"
    if link["wajah"] == "bhara":
        w = b.ling(key)
        said = f"{b.jagah(key)} apna {b.cheez(key)} de deta, uske paas jagah ho jaati, aur {on}." if b.chhota(key) else f"{b.jagah(key)} se {b.bahut(key)} aage jaat{w['e']}, jagah khaali hoti, aur {on}."
    elif link["wajah"] == "khaali":
        w = b.ling(key)
        said = f"{w['naya'].capitalize()} {b.cheez(key)} {b.jagah(key)} tak aat{w['a']} reht{w['a']}, aur {on}."
    else:
        said = f"{on[0].upper()}{on[1:]}."
    after = khuli(model, band, run)
    first = min([e["t1"] for e in after.kaam if e.get("f") == f and e["t0"] > run.T - 0.1] or [run.T + 6])
    beat(said, run.T, min(after.T, max(first + 0.6, run.T + 5)), der=max(5.0, min(9.0, first + 0.6 - run.T)), dekho=[band, *[at(x["key"]) for x in links if x["key"]], f], khula=True)
    return out


def _khadi(run, f: str, t: float) -> float | None:
    """From when, after a time, one of those that go stands loaded before a full place."""
    rows = [a for a, z, why, who in run.ruka[f] if who is not None and z >= run.T - 1e-6 and why and why[0][0] == "bhara"]
    return max(t, min(rows)) if rows else None


def khuli(model: dict, band: str, run) -> "ghatna.Diary":
    """The same world with its shut part opened again after it had come to rest."""
    return ghatna.chalao(model, band=band, kholo=run.T, T=run.T + 16)


def _khade(run, key: str, t: float) -> list:
    """The numbers of the things that stand at a place at a time."""
    here = dict(run.shuru.get(key, {}))
    for when, kind, slot, nag in sorted([(e["t0"], 1, n, nag) for e in run.kaam if e["k"] == "kaam" for nag, k, n in e["liya"] if k == key] 
                                        + [(e["t0"], 1, e["slot"], e["nag"]) for e in run.kaam if e["k"] in ("laad", "kharch") and e["key"] == key] + [(e["t1"], 0, e["slot"], e["nag"]) for e in run.kaam if e["k"] in ("utaar", "do") and e["key"] == key]
                                        + [(e["t0"], 0, e["slot"], e["nag"]) for e in run.kaam if e["k"] == "aaya" and e["key"] == key]):
        if when > t + 1e-6:
            break
        if kind:
            here.pop(slot, None)
        else:
            here[slot] = nag
    return list(here.values())


# ---- the asks --------------------------------------------------------------------------------------------------
def haal(model: dict, band: str, run, ruka: dict) -> dict:
    """{part: the set of answers that are true of it when one is shut}: "chalega", "khaali" (nothing to work on), "bhara" (no room)."""
    out = {}
    for h in model["hisse"]:
        f = h["id"]
        if f == band:
            continue
        if f not in ruka:
            out[f] = {"chalega"}
            continue
        first = ghatna.kyun(model, band, f, run, ruka)[0]["wajah"]
        kinds = {w[0] for w in ghatna.ant_ki_wajah(run, f)} & {"khaali", "bhara"}
        out[f] = kinds if first in ("kab", "chalak") and kinds else {first if first in ("khaali", "bhara") else "khaali"}
    return out


def _pehle_baad(model: dict, key: str) -> tuple:
    """The parts from which a thing comes to a place, and those to which it goes on from there."""
    def spread(start, side, other):
        seen, todo = set(), list(start)
        while todo:
            f = todo.pop()
            if f in seen:
                continue
            seen.add(f)
            part = next(h for h in model["hisse"] if h["id"] == f)
            todo += [g["id"] for k in part.get(side, {}) for g in model["hisse"] if k in g.get(other, {})]
        return seen
    up = spread([h["id"] for h in model["hisse"] if key in h.get("deta", {})], "leta", "deta")
    down = spread([h["id"] for h in model["hisse"] if key in h.get("leta", {})], "deta", "leta")
    return up, down


def farq_ka_sawaal(p: dict, model: dict, sach_: str, kaha: str, runs: dict) -> dict | None:
    """The question after a wrong guess: a place that would look otherwise had the guess been right, what is seen there in truth, and whether the fault is
    before it or after it. None when no place tells."""
    b, best = Bol(p, model), None
    a, g = runs[sach_], runs[kaha]
    for key in a.levels:
        thing, place = ghatna._todo(key)
        row = model["jagah"][place]
        if not row["dikhe"]:
            continue
        seats = row["seat"].get(thing)
        kind = lambda r: "khaali" if r.ginti(key, r.T) == 0 else "bhara" if seats and r.ginti(key, r.T) >= seats - 1 else ""
        real, his = kind(a), kind(g)
        up, down = _pehle_baad(model, key)
        side = "pehle" if sach_ in up and sach_ not in down else "baad" if sach_ in down and sach_ not in up else ""
        if real and side and real != his and (real == "khaali") == (side == "pehle"):
            score = (his != "", seats is not None, -abs(a.ginti(key, a.T) - g.ginti(key, g.T)))
            if best is None or score > best[0]:
                best = (score, key, real, his, side, sorted(up if side == "pehle" else down))
    if best is None:
        return None
    _, key, real, his, side, where = best
    w, thing, place = b.ling(key), b.cheez(key), b.jagah(key)
    many, him = b.bahut(key), b.hling(kaha)
    first = many[0].upper() + many[1:] if many[0].isascii() and len(many) > 3 else many
    there = {"bhara": f"{place} mein {many} jam jaat{w['e']}", "khaali": f"{place} mein {thing} bacht{w['a']} hi nahi", "": f"{place} mein {many} aat{w['e']}-jaat{w['e']} dikht{w['e']}"}[his]
    here = {"bhara": f"{place} mein {many} jam {w['gaye']} hain", "khaali": f"{place} khaali hai"}[real]
    why = {"pehle": f"{first} {place} tak pahunch hi nahi rah{w['e']}. Matlab gadbad {place} se pehle hai.",
           "baad": f"{first} {place} tak to pahunch {w['gaye']}, par wahan se aage koi nahi le gaya. Matlab gadbad {place} ke baad hai."}[side]
    return {"jagah": "@" + ghatna._todo(key)[1], "key": key, "kaha": f"Agar {b.hissa[kaha]} band hot{him['a']}, to {there}.", "sach": f"Asli mein {here}.", "poochho": f"To gadbad {place} se pehle hui, ya uske baad?", "sahi": side, "wajah": why, "yahan": where}


def sawaal(p: dict, model: dict, parts: list, kitne: int = KITNE) -> tuple:
    """(the game's steps, {part: the run with it shut}). KhelError when no fair ask is in it."""
    if len(parts) < 3:
        raise KhelError(f"{len(parts)} parts that can be shut; a choice needs three")
    runs, ruka, order, loose = {}, {}, {}, []
    for f in parts:
        try:
            got = ghatna.pakka(model, f)
        except ghatna.Galat as exc:
            loose.append(str(exc))
            continue
        runs[f], ruka[f], order[f] = ghatna.ruki_duniya(model, f), got["ruka"], got["pehla"]
        bad = ghatna.sach(runs[f])
        if bad:
            raise KhelError(bad[0])
    kadam, said = [{"kism": "dekho"}], [r["band"] for r in p.get("ruke") or []]
    names = {h["naam"]: h["id"] for h in model["hisse"]}
    first = [names[n] for n in said if n in names]
    ways = {}
    for f in runs:
        stories = {}
        for g in ruka[f]:
            if g not in parts:
                continue
            for link in ghatna.kyun(model, f, g, runs[f], ruka[f]):
                if not ghatna.kaato(model, f, link, runs[f]):
                    raise KhelError(f"{link['f']} is said to stop for want of {link['key']}, and with it given there it does not go again")
            stories[g] = kahani(p, model, f, g, runs[f], ruka[f])
        ways[f] = {"haal": {g: sorted(v) for g, v in haal(model, f, runs[f], ruka[f]).items() if g in parts}, "ruka": {g: round(t, 2) for g, t in ruka[f].items()}, "kahani": stories}
    mixed = [f for f in runs if not any(all(state in v for v in ways[f]["haal"].values()) for state in HAAL)]      # nobody wins by one answer for all
    for f in sorted(mixed, key=lambda f: (f not in first, -len({tuple(v) for v in ways[f]["haal"].values()}), parts.index(f)))[:kitne]:
        kadam.append({"kism": "kaise", "band": f})
    twins = _judwa(model, runs)
    hidden = [f for f in runs if ways[f]["kahani"] and not twins[f]]
    asked = {k.get("band") for k in kadam}
    for f in sorted(hidden, key=lambda f: (f in asked, parts.index(f)))[:kitne]:
        ask = {g: farq_ka_sawaal(p, model, f, g, runs) for g in runs if g != f}
        kadam.append({"kism": "pakdo", "band": f, "farq": {g: q for g, q in ask.items() if q}})
    if len(kadam) < 3:
        raise KhelError("fewer than two fair asks: " + ("; ".join(loose[:2]) or "with any part shut all the others fare alike, or no two shut worlds can be told apart"))
    for k in kadam[1:]:
        k.update({x: ways[k["band"]][x] for x in ("haal", "ruka", "kahani")})
    return kadam, runs


def _judwa(model: dict, runs: dict) -> dict:
    """{part: the parts whose shut world looks the same as its own when it has come to rest}."""
    def look(r):
        return {k: r.ginti(k, r.T) for k in r.levels if model["jagah"][ghatna._todo(k)[1]]["dikhe"]}
    looks = {f: look(r) for f, r in runs.items()}
    return {f: [g for g in runs if g != f and max(abs(looks[f][k] - looks[g][k]) for k in looks[f]) < 2] for f in runs}


def andhe(kadam: list) -> list:
    """The asks a blind player wins, and how: the same answer for every part, or whatever stands first in every list."""
    out = []
    for n, k in enumerate(kadam, 1):
        if k["kism"] == "kaise":
            out += [f"step {n}: {state!r} for all of them is right" for state in HAAL if all(state in v for v in k["haal"].values())]
    first = [k for k in kadam if k["kism"] == "pakdo"]
    if len(first) > 1 and len({k["band"] for k in first}) == 1:
        out.append("every hidden part is the same one")
    return out


def ruke_jaanch(p: dict, model: dict) -> list:
    """What the source says of a shut part, and of what grows and falls, asked of the diary."""
    by, out = {h["naam"]: h["id"] for h in model["hisse"]}, []
    for i, r in enumerate(p.get("ruke") or [], 1):
        got = ghatna.kaun_ruka(model, by[r["band"]])
        out += [f"ruke {i}: the source says {n} stops when {r['band']} is shut; in this slip's world it goes on: is something it takes missing from leta, or a carrier's seat?" for n in r.get("ruka") or [] if by[n] not in got]
        out += [f"ruke {i}: the source says {n} goes on when {r['band']} is shut; in this slip's world it stops" for n in r.get("chala") or [] if by[n] in got]
    run = ghatna.chalao(model, T=30.0)
    for i, s in enumerate(p.get("sach") or [], 1):
        key = "@".join(ghatna._todo(s["kya"]))
        a, b = run.ginti(key, 0), run.ginti(key, 30)
        ok = {"badhta": b > a, "ghatta": b < a, "utna hi": abs(b - a) <= 1}[s["hota"]]
        if not ok:
            out.append(f"sach {i}: {key} should have {'grown' if s['hota'] == 'badhta' else 'fallen' if s['hota'] == 'ghatta' else 'stayed'} ({s['srot']}); it goes from {a} to {b}")
    return out


# ---- what the page is given ------------------------------------------------------------------------------------
def diary(run) -> dict:
    """A run as the page reads it: numbers only as long as they must be."""
    q = lambda v: round(v, 2)
    rows = []
    for e in run.kaam:
        row = {k: (q(v) if isinstance(v, float) else v) for k, v in e.items() if k != "ruki"}
        if e.get("ruki"):
            row["ruki"] = [e["ruki"][0], q(e["ruki"][-1])]
        rows.append(row)
    return {"T": q(run.T), "nag": run.nag, "shuru": [[nag, k, n] for k, row in run.shuru.items() for n, nag in row.items()], "kaam": rows,
            "ruka": {f: [[q(a), q(b), why, who] for a, b, why, who in v if b - a > 0.3] for f, v in run.ruka.items()}, "band": run.band, "band_se": q(run.band_se), "kholo": None if run.kholo is None else q(run.kholo)}


def kaam(p: dict, model: dict, f: str) -> str:
    """What a part does, in one line, from its own turn."""
    b, h = Bol(p, model), next(x for x in model["hisse"] if x["id"] == f)
    if h.get("chalata"):
        return f"{h['naam']}: {' aur '.join(b.hissa[g] for g in h['chalata'])} ko chalata hai."
    names = lambda row: {k: b.cheez(k) for k in row}
    left, right, said = names(h["leta"]), names(h["deta"]), []
    many = lambda n: "" if n == 1 else f"{n} "
    for a, t in list(left.items()):
        same = next((k for k, u in right.items() if u == t and h["deta"][k] == h["leta"][a]), None)
        if same:
            said.append(f"{t}: {b.jagah(a)} → {b.jagah(same)}")
            left.pop(a)
            right.pop(same)
    if left or right:
        go, come = " + ".join(many(h["leta"][k]) + t for k, t in left.items()), " + ".join(many(h["deta"][k]) + t for k, t in right.items())
        said.append(f"{go} se {come}" if go and come else f"{go} leta hai" if go else f"{come} deta hai")
    return f"{h['naam']}: " + "; ".join(said) + "."


def banao(p: dict, *, kitne: int = KITNE) -> dict:
    """The whole game as data, with no picture yet. KhelError with every reason when it is not fit for a child."""
    wrong = dp.dekho(p) or dp.santulan(p)
    if wrong:
        raise KhelError("; ".join(wrong[:6]))
    model = ghatna.se_parchi(p)
    found = ghatna.sach(ghatna.chalao(model, T=40.0)) + ruke_jaanch(p, model)
    if found:
        raise KhelError("; ".join(found[:4]))
    shown = [h for h in p["hisse"] if h.get("kahan")]
    parts = [h["id"] for h, row in zip(model["hisse"], p["hisse"]) if row in shown]
    kadam, runs = sawaal(p, model, parts, kitne)
    blind = andhe(kadam)
    if blind:
        raise KhelError("; ".join(blind))
    need = {k["band"] for k in kadam[1:]} | {g for k in kadam if k["kism"] == "pakdo" for g in runs}
    return {"schema": SCHEMA, "naam": str(p.get("naam") or ""), "point": str(p.get("point") or ""), "duniya": "jeeti" if p.get("duniya") == "jeeti" else "sukshm",
            "cheez": {t: {"naam": str(c.get("naam") or t), "nishan": str(c.get("nishan") if c.get("nishan") is not None else (t if len(t) < 7 else "")), "rang": str(c.get("rang") or "gold"), "r": float(c.get("r") or 1.0)} for t, c in ((t, c or {}) for t, c in p["cheez"].items())},
            "jagah": {n: {"naam": row["naam"], "seat": row["seat"], "chhota": row["chhota"], "dikhe": row["dikhe"], "kahan": p["jagah"][n].get("kahan")} for n, row in model["jagah"].items()},
            "hisse": [{"id": h["id"], "naam": h["naam"], "kaam": kaam(p, model, h["id"]), "kahan": row.get("kahan"), "leta": h["leta"], "deta": h["deta"], "gaadi": h.get("gaadi"), "chalata": h.get("chalata"), "der": h.get("der")} for h, row in zip(model["hisse"], p["hisse"])],
            "poochh": parts, "kadam": kadam, "runs": {"": diary(ghatna.chalao(model, T=60.0)), **{f: diary(runs[f]) for f in sorted(need)}, **{"khula:" + f: diary(khuli(model, f, runs[f])) for f in sorted({k["band"] for k in kadam[1:]})}}}


# ---- the unseen world, on a picture ----------------------------------------------------------------------------
def _jagahen(game: dict) -> dict:
    """{key: the most places of it that are ever needed at once} over every run."""
    most = {}
    for run in game["runs"].values():
        for rows in ([[n, k, s] for n, k, s in run["shuru"]], *[e.get("liya", []) for e in run["kaam"]], [[e["nag"], e["key"], e["slot"]] for e in run["kaam"] if "slot" in e]):
            for _, k, slot in rows:
                most[k] = max(most.get(k, 0), slot + 1)
    return most


def manch(game: dict, world: dict) -> dict:
    """Where everything of a game stands on a picture (``at`` and ``areas``, as the eyes give them). KhelError with what the picture lacks."""
    places = dd.jagahen(world)
    names = [r["kahan"] for r in game["jagah"].values() if r["dikhe"]] + [dd._hisse(h["kahan"])[0] for h in game["hisse"] if h.get("kahan")]
    gone = [n for n in names if n not in places]
    if gone:
        raise KhelError(f"not found on the picture's map: {', '.join(gone)}")
    most, out = _jagahen(game), {"tasveer": world.get("picture"), "jagah": {}, "hisse": {}}
    parts = {h["id"]: places[dd._hisse(h["kahan"])[0]] for h in game["hisse"] if h.get("kahan")}
    flat = [f"{f}: {q.naam if hasattr(q, 'naam') else ''} has no clear edge of its own" for f, q in parts.items() if not q.poly]
    if flat:
        raise KhelError("; ".join(flat))
    r2 = lambda pts: [[round(x, 2), round(y, 2)] for x, y in pts]
    full = {}
    for name, row in game["jagah"].items():
        if not row["dikhe"]:
            continue
        spot, keys = places[row["kahan"]], sorted((k for k in most if ghatna._todo(k)[1] == name), key=lambda k: -game["cheez"][ghatna._todo(k)[0]]["r"])
        near = [q.beech() for h, q in parts.items() if any(k in (next(x for x in game["hisse"] if x["id"] == h)[side]) for k in keys for side in ("leta", "deta"))]
        spots, taken = {}, full.setdefault(row["kahan"], [])
        for k in keys:
            thing = ghatna._todo(k)[0]
            seats, size = row["seat"].get(thing), game["cheez"][thing]["r"]
            need = max(most[k], seats or 0)
            got = dd._khaali(spot, places, need, size * (1.12 if seats else 1.0), near, 7 + len(taken), taken)
            if len(got) < min(need, (seats or 6)):
                raise KhelError(f"{row['kahan']} is too small on this picture for {need} {thing}")
            taken += [(x, y, size) for x, y in got]
            spots[thing] = r2(got)
        out["jagah"][name] = {"spots": spots, "poly": r2(spot.poly) if spot.poly else None, "seat": row["seat"], "naam": row["naam"], "chhota": row["chhota"]}
    for f, q in parts.items():
        out["hisse"][f] = {"poly": r2(q.poly), "c": r2([q.beech()])[0]}
    _naam_rakho(out, game, places)
    return out


def _naam_rakho(out: dict, game: dict, places: dict) -> None:
    """A place for every name: on or just over its own thing, off the seats, off each other (checked for a screen where a letter is 1.3 of the picture's hundred high)."""
    boxes, high = [], 2.3
    dots = [(x, y) for j in out["jagah"].values() for q in j["spots"].values() for x, y in q]
    def put(text, tries, low=False):
        wide = 0.95 * len(text) + 1.6
        def cost(x, y):
            box = (x - wide / 2, y - high / 2, x + wide / 2, y + high / 2)
            off = sum(max(0, min(box[2], b[2]) - max(box[0], b[0])) * max(0, min(box[3], b[3]) - max(box[1], b[1])) for b in boxes)
            on = sum(1 for a, b in dots if box[0] - 0.8 < a < box[2] + 0.8 and box[1] - 0.8 < b < box[3] + 0.8)
            out_ = max(0, 0.5 - box[0]) + max(0, box[2] - 99.5) + max(0, 0.5 - box[1]) + max(0, box[3] - dd.UNCHAI + 0.5)
            return 12 * off + 9 * on + 40 * out_ + (4 if y < 8 and not low else 0)
        x, y = min(tries, key=lambda t: cost(*t) + 0.02 * tries.index(t))
        boxes.append((x - wide / 2, y - high / 2, x + wide / 2, y + high / 2))
        return [round(x, 2), round(y, 2)]
    named = {h["id"]: h["naam"] for h in game["hisse"]}
    for f, h in out["hisse"].items():
        xs, ys = [p[0] for p in h["poly"]], [p[1] for p in h["poly"]]
        mid = (min(xs) + max(xs)) / 2
        h["naam_at"] = put(named[f], [(mid, min(ys) - 1.4), (mid, min(ys) + 1.6), (mid, max(ys) - 1.6), (mid, max(ys) + 1.5), (mid, (min(ys) + max(ys)) / 2)])
    for name, j in out["jagah"].items():
        pts = [p for q in j["spots"].values() for p in q]
        if j["chhota"] or not j["poly"]:
            mid, top, low = sum(p[0] for p in pts) / len(pts), min(p[1] for p in pts), max(p[1] for p in pts)
            tries = [(mid, low + 2.6), (mid, top - 2.6), (mid, low + 4.0), (mid, top - 4.2)]
        else:
            spot = places[game["jagah"][name]["kahan"]]
            xs, ys = [p[0] for p in j["poly"]], [p[1] for p in j["poly"]]
            tries = [(x, y) for y in [min(ys) + (max(ys) - min(ys)) * v / 8 for v in range(1, 8)] for x in [min(xs) + (max(xs) - min(xs)) * v / 14 for v in range(1, 14)] if dd._andar(spot.poly, x, y)] or [spot.beech()]
        j["naam_at"] = put(j["naam"], tries)


def tasveer_jaanch(p: dict, world: dict) -> list:
    """Will this picture carry the slip's game? What is said here goes to the picture maker as it is."""
    try:
        manch(banao(p), world)
        return []
    except KhelError as exc:
        return [str(exc)]


def page(khel: list, tasveeren: dict, out: Path, kicker: str = "") -> dict:
    """The playable page. ``khel``: games of ``banao``, each with its ``manch``; ``tasveeren``: {picture id: its data: address}."""
    html = (KHEL / "ghatna.html").read_text(encoding="utf-8")
    kinds = list(dict.fromkeys(k["duniya"] for k in khel))
    lean = [dict({x: v for x, v in k.items() if x != "runs"}, runs=k["runs"]) for k in khel]
    fill = {"/*__STAGE__*/": "\n".join((KHEL / f"{n}.js").read_text(encoding="utf-8") for n in ["ghatna_kaal", *[f"ghatna_{k}" for k in kinds]]), "/*__JS__*/": (KHEL / "ghatna_khel.js").read_text(encoding="utf-8"),
            "/*__PACK__*/null": json.dumps({"khel": lean, "tasveer": tasveeren, "kicker": kicker}, ensure_ascii=False).replace("</", "<\\/")}
    for mark, said in fill.items():
        if html.count(mark) != 1:
            raise KhelError(f"the page has no place {mark}")
        html = html.replace(mark, said)
    Path(out).write_text(html, encoding="utf-8")
    return {"kadam": [k["kism"] for g in khel for k in g["kadam"]], "size": len(html)}
