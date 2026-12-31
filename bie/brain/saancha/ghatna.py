"""Ghatna: a world of separate things, and the diary of all that happens in it (29 December 2026).

Navin on the chain game made from a flow model: "bachche ko kya ho raha hai, yeh kaafi had tak samajh aayega. Lekin kyun ho raha hai, yeh
abhi adhura": a flow has rates and levels, and no moment at which anything happens. Here every electron and every sack is one thing with a
name of its own. A part takes it, holds it, gives it on; a cart is loaded, goes, waits before a full godown, is unloaded, comes back. So
the world has events, and the events are its diary: who took what from where and when, who waited, from when, and for what.

As data (``bie.ghatna/1``), made by ``se_parchi`` from the writer's chain slip (``bie.dhaara-parchi/1``):

- ``jagah``: {id: {"naam", "hai": {thing: how many at first}, "seat": {thing: how many it can hold}, "chhota", "bhare": {thing: it goes on coming when fewer than so many are left}}};
- ``hisse``: each {"id", "naam", "leta": {"thing@place": n}, "deta": {...}, "der": seconds of one turn, "kab": a gate}, or one that goes:
  ``gaadi`` {"kitni": how many of them, "bhaar": how many things one carries, "chal": seconds of its way, "laad": seconds for one thing,
  "rukti": does it wait till it is loaded and unloaded (a cart does, a blood cell does not)}, or one that only drives those (``chalata``: a heart).

No law of nature is in it but these: a thing is somewhere, and only at one place (or in the hands of one part); a part begins a turn when all it takes is there and what it
gives has room; it gives one thing after another, and holds what finds no room, so that a place that is said to be full is seen full; what is shut does nothing. Times are chosen by code and are never told as true (``samay``: chosen); only what does not hang on
them is asked of a child (``pakka``: the same answer when every time is made half as long or twice).

``kyun`` reads back why a part stopped: what it lacks at the end or what has no room, who should have brought it or taken it, and why that one
stopped, down to the shut part. A cause is not believed because it reads well: each link is cut at its own place (one thing is given where it
lacks one, or one seat is emptied where there is none), the world runs on, and the part must go again (``kaato``). The idea of that proof is
from Astra's seventeenth task (29 December 2026), whose links were mostly cut at the first setting and not at their own place; the engine is BIE's own.
No AI is asked."""
from __future__ import annotations

SCHEMA = "bie.ghatna/1"
DT = 0.05                                       # s: one tick of the diary
TURN = 1.5                                      # s: a turn of the busiest part, as a child can follow it
DER = (1.2, 9.0)                                # and of any (one that gives four things in a turn gives them one after another)
AAGE = (1.0, 4.5)                               # s: the next one moves up when the one before it has gone half its way, within these
DENA = 0.5                                      # s: from its hands to the place
BANANA = (3.1, 0.4)                             # s that a machine takes which is seen at its work: for what is poured in and the way to the crate, and for each small piece that comes out
CHAKKAR = 0.7                                   # a part with a wheel (an ATP synthase): so much of its turn goes by, for what goes through and for the turning, before it gives anything
PEHLI = (1.0, 0.6)                              # and one that makes something else of what it takes gives the first of it after so many seconds, or so much of a short turn: before that nothing can be seen to change
LAANA = 1.6                                     # s in which a person brings what he takes to where he works
AARAM = 0.3                                     # and comes back from where he put a thing down
LE_JAANA = 1.4                                  # and where it can be seen with bare eyes, someone walks there with it
WAPAS = 1.1                                     # and goes back for the next: seen with bare eyes, nobody leaps from the counter to the heap
UTHANA = (3.0, 2.4)                             # s, at the least, in which a man takes a sack up, carries it a few steps in his arms and lays it on a cart; and in which one on foot takes a bag (Navin, 30 December 2026: "yeh bori hatho se real admi ki tarah uthate dikhte")
DHEERE = 1.12                                   # a maker is so much slower than who takes from it: a store is not full before anything is wrong
AUR = 1.4                                       # s till a store that never ends shows its next one
DIKHE = 12                                      # as many of a kind are kept where nobody takes them on: the older ones have been used
CHUP = 9.0                                      # s with nothing new: the world has come to rest
WARM = 9.0                                      # s that the world runs whole before a part of it is shut
CHALTE = 45.0                                   # and where carts go to and fro: by then the first ones have been to the end and back
THAHAR = 1.4                                    # s for which what one round has made stands there together before it is taken on (``ek_round``): it is to be counted
BARI = 0.45                                     # s between one thing and the next that a part gives in one turn when it is told when to give (``kram``)
THEHRO = 0.6                                    # s for which what the last one gave is seen to lie there before the next one takes it, where only one works at a time
BAARI = 6.0                                     # s for which one who has had his share leaves what is there to another who needs more of it at once (less than CHUP: the last ones are not left lying)
DHER = 12                                       # of a thing that goes on coming from outside, at most so many lie there: it is never used up, and a crowd of it (forty ATP, job bi7-b) only hides what is told
SABSE = 400.0                                   # s: no run is longer


def bari_ka(kul: int) -> float:
    """s between two things that a part gives in one turn: of eight (three RuBP, three ADP, two phosphates) each has less time to itself than of two."""
    return min(BARI, 1.8 / max(1, kul - 1))


class Galat(ValueError):
    """This world cannot be, and why."""


def _todo(key: str) -> tuple:
    thing, sep, place = str(key).partition("@")
    if not sep or not thing.strip() or not place.strip():
        raise Galat(f"{key!r}: write a thing at a place, \"H⁺@lumen\"")
    return thing.strip(), place.strip()


def _keys(row: dict) -> dict:
    return {"@".join(_todo(k)): int(n) for k, n in (row or {}).items()}


# ---- from the writer's slip ------------------------------------------------------------------------------------
def se_parchi(p: dict) -> dict:
    """The world of a chain slip. How often each part turns beside the others is worked out from what they hand on, so that a busy one is not
    drowned by a slow one; every time is code's choice."""
    jagah = {}
    fed = {k for h in p["hisse"] for k in _keys(h.get("deta"))}
    falls = {"@".join(_todo(s["kya"])) for s in p.get("sach") or [] if s.get("hota") == "ghatta"}
    for name, row in p["jagah"].items():
        here = {t: int(n) if f"{t}@{name}" in fed or f"{t}@{name}" in falls else min(DHER, int(n)) for t, n in (row.get("hai") or {}).items()}
        jagah[name] = {"naam": str(row.get("naam") or name), "hai": here, "seat": {t: int(n) for t, n in (row.get("seat") or {}).items()}, "chhota": bool(row.get("chhota")), "dikhe": bool(row.get("kahan") or row.get("roop") or row.get("paas")),
                       "bhare": {} if p.get("gina") else {t: (max(2, round(0.4 * n)) if f"{t}@{name}" in falls else n) for t, n in sorted(here.items()) if n and f"{t}@{name}" not in fed}}       # (in a world laid out to be counted no more comes by itself: ``ghatna_gina``)
    hisse = []
    for n, h in enumerate(p["hisse"], 1):
        row = {"id": f"f{n}", "naam": str(h["naam"]), "leta": _keys(h.get("leta")), "deta": _keys(h.get("deta"))}
        if h.get("kab"):
            row["kab"] = {"kya": "@".join(_todo(h["kab"]["kya"])), "se": h["kab"]["se"], "itna": float(h["kab"]["itna"])}
        if h.get("roop") == "paidal":
            row["paidal"] = True
        if h.get("ghoomta"):
            row["chakkar"] = True
        if p.get("duniya") == "jeeti" and not h.get("gaadi"):
            row["dena"] = LE_JAANA
            if isinstance(h.get("mashine"), dict):                    # what it takes becomes small pieces, and so many of these fill what it gives
                row["mashine"] = {"banta": str(h["mashine"].get("banta") or "packet"), "kitne": int(h["mashine"].get("kitne") or 6), "se": str(h["mashine"].get("se") or "")}
        if h.get("gaadi"):
            g = h["gaadi"] if isinstance(h["gaadi"], dict) else {}
            row["gaadi"] = {"kitni": int(g.get("kitni") or 2), "bhaar": int(g.get("bhaar") or 2), "chal": float(g.get("chal") or 3.2), "laad": max(float(g.get("laad") or 0.8), UTHANA[h.get("roop") == "paidal"] if p.get("duniya") == "jeeti" else 0.0), "rukti": bool(g.get("rukti", True))}
            row["gaadi"]["aage"] = round(min(AAGE[1], max(AAGE[0], 0.5 * row["gaadi"]["chal"])), 2)
        hisse.append(row)
    by = {h["naam"]: h["id"] for h in hisse}
    for row, h in zip(hisse, p["hisse"]):
        if h.get("chalata"):
            row["chalata"] = [by[n] for n in h["chalata"] if n in by]
    even, share = _barabar(hisse, jagah), _baant(hisse)
    even.update({f: float(n) for f, n in share.items()})
    top, late = max(even.values(), default=1.0), _peeche(hisse, jagah)
    for row in hisse:
        row["der"] = round(min(DER[1], max(DER[0], TURN * top / even[row["id"]] * DHEERE ** late[row["id"]])) / DT) * DT if row["id"] in even else TURN
        if row.get("dena") and row["leta"] and row["deta"] and not row.get("mashine"):
            row["der"] = max(row["der"], round((LAANA + sum(row["deta"].values()) * (row["dena"] + AARAM) + WAPAS) / DT) * DT)
        if row.get("mashine"):
            row["der"] = max(row["der"], round((1.3 + BANANA[0] + BANANA[1] * row["mashine"]["kitne"]) / DT) * DT)
            for g in (g for g in hisse if g.get("gaadi") and any(k in row["leta"] for k in g["deta"])):      # the carts that feed it take as long as it needs for what they bring: no queue before anything is wrong
                c = g["gaadi"]
                c["chal"] = max(c["chal"], round(0.5 * (0.92 * c["kitni"] * c["bhaar"] * row["der"] / max(row["leta"].values()) - 2 * c["laad"] * c["bhaar"]), 1))
                c["aage"] = round(min(AAGE[1], max(AAGE[0], 0.5 * c["chal"])), 2)
    model = {"schema": SCHEMA, "samay": "chosen", "jagah": jagah, "hisse": hisse}
    if share:                                                         # a round that goes back to its start is long: nothing is shut before every part of it has been seen at its work
        whole = chalao(model, T=60.0)
        first = [next((e["t1"] for e in whole.kaam if e["k"] == "kaam" and e["f"] == f and e["t1"] is not None), 0.0) for f in share]
        if max(first) + 1.0 > WARM:
            model["warm"] = round(max(first) + 1.0, 2)
    return model


def _baant(hisse: list) -> dict:
    """Where two parts take one thing from one place, how much of it is whose? What a cycle needs to go on says it: of six trioses five must go back or the next round is smaller, so one may leave. {part:
    its turns in one round of the whole}, for each such web of parts in which everything that is made is taken again and only one way to share does that; and on each part that shares: ``baant`` {key: [the
    others who take there]}, ``baari`` its turns in a round. (Our own Calvin cycle, 30 December 2026: who took one at a time took them all, the five never gathered, and no check saw that a part of the
    cycle had not worked once.) Where nothing goes round, or it can be shared in more than one way, who comes first is served first, as before."""
    work = {h["id"]: h for h in hisse if h["leta"] and h["deta"]}
    inner = sorted({k for h in work.values() for k in h["deta"]} & {k for h in work.values() for k in h["leta"]})
    web, out = {f: {f} for f in work}, {}
    for k in inner:
        one = set().union(*(web[f] for f, h in work.items() if k in h["leta"] or k in h["deta"]))
        for f in one:
            web[f] = one
    for one in {id(w): w for w in web.values()}.values():
        ids = [f for f in work if f in one]
        both = {k: who for k in inner if len(who := [f for f in ids if k in work[f]["leta"]]) > 1}
        if not both or any(work[f].get("gaadi") for f in ids):
            continue
        turns = _ek_hal([[work[f]["deta"].get(k, 0) - work[f]["leta"].get(k, 0) for f in ids] for k in inner if any(k in work[f]["leta"] or k in work[f]["deta"] for f in ids)])
        if turns is None or max(turns) > 40:
            continue
        out.update(zip(ids, turns))
        for k, who in both.items():
            for f in who:
                work[f].setdefault("baant", {})[k] = [g for g in who if g != f]
        for f, n in zip(ids, turns):
            if work[f].get("baant"):
                work[f]["baari"] = n
    return out


def ek_round(model: dict, most: int = 8) -> dict | None:
    """The same cycle, each part doing all it does in one round in one turn: so the six that one round makes stand there together and can be counted, and then five go back and one leaves. None when the
    world is no such cycle, when it is so already, or when a turn would be more than an eye can count."""
    out = {**model, "hisse": [{k: dict(v) if isinstance(v, dict) else v for k, v in h.items()} for h in model["hisse"]]}
    out.pop("_waits", None)
    turns = _baant([dict(h) for h in out["hisse"]])
    if not turns or max(turns.values()) == 1:
        return None
    for h in out["hisse"]:
        v = turns.get(h["id"], 1)
        h["leta"], h["deta"] = ({k: n * v for k, n in h[side].items()} for side in ("leta", "deta"))
        if max([*h["leta"].values(), *h["deta"].values()], default=0) > most:
            return None
        h["der"] = round(min(DER[1], h["der"] * (1 + 0.35 * (v - 1))) / DT) * DT
        if h.get("baari"):
            h["baari"] = 1
        if v > 1:
            h["thahar"] = THAHAR
    for h in out["hisse"]:                                           # what is to stand there together must have room there
        for k, n in h["deta"].items():
            seat = model["jagah"][_todo(k)[1]]["seat"].get(_todo(k)[0])
            if seat is not None and seat < n:
                return None
    return out


def _ek_hal(rows: list) -> list | None:
    """The one way, in smallest whole numbers, in which every row comes to nothing with every number above nothing; None when there is none, or more than one."""
    from fractions import Fraction
    from math import gcd, lcm
    m, n, lead = [[Fraction(x) for x in r] for r in rows], len(rows[0]), []
    for c in range(n):
        at = next((r for r in range(len(lead), len(m)) if m[r][c]), None)
        if at is None:
            continue
        r = len(lead)
        m[r], m[at] = m[at], m[r]
        m[r] = [x / m[r][c] for x in m[r]]
        for q in range(len(m)):
            if q != r and m[q][c]:
                m[q] = [x - m[q][c] * y for x, y in zip(m[q], m[r])]
        lead.append(c)
    loose = [c for c in range(n) if c not in lead]
    if len(loose) != 1:
        return None
    x = [Fraction(0)] * n
    x[loose[0]] = Fraction(1)
    for r, c in enumerate(lead):
        x[c] = -m[r][loose[0]]
    if min(x) <= 0:
        return None
    whole = [int(v * lcm(*(v.denominator for v in x))) for v in x]
    return [v // gcd(*whole) for v in whole]


def _barabar(hisse: list, jagah: dict) -> dict:
    """{part: how often it turns beside the others} when what one gives the next takes: found by handing on, round after round."""
    work = [h for h in hisse if h["leta"] or h["deta"]]
    rate = {h["id"]: 1.0 for h in work}
    for _ in range(40):
        for h in work:
            asks = []
            for k, n in h["leta"].items():
                makers = [g for g in work if k in g["deta"]]
                takers = [g for g in work if k in g["leta"]]
                if makers:
                    asks.append(sum(rate[g["id"]] * g["deta"][k] for g in makers) / (n * len(takers)))
            if asks:
                rate[h["id"]] = 0.5 * rate[h["id"]] + 0.5 * max(1e-3, min(asks))
    return rate


def _peeche(hisse: list, jagah: dict) -> dict:
    """{part: over how many stores with seats its things go before they are used}: so much further up it stands."""
    out = {}
    def far(h, seen):
        if h["id"] not in out:
            next_ = [g for k in h["deta"] if _todo(k)[0] in jagah[_todo(k)[1]]["seat"] for g in hisse if k in g["leta"] and g["id"] not in seen]
            out[h["id"]] = min(4, max([1 + far(g, seen | {h["id"]}) for g in next_] or [0]))
        return out[h["id"]]
    for h in hisse:
        far(h, {h["id"]})
    return out


# ---- the run ---------------------------------------------------------------------------------------------------
class Diary:
    """What happened: ``kaam`` (events in order), ``ruka`` ({part: [[from, till, why]]}: every wait), ``nag`` ({thing's own number: its kind}),
    ``T``, ``ginti(key, t)`` how many are at a place at a time, ``kul`` ({key: how many ever came there})."""

    def __init__(self, model):
        self.model, self.kaam, self.ruka, self.nag, self.T, self.levels, self.kul = model, [], {h["id"]: [] for h in model["hisse"]}, {}, 0.0, {}, {}
        self.band, self.band_se, self.kholo, self.haath, self.shuru, self.ant, self.ab = None, 0.0, None, [], {}, {}, {}      # haath: what a hand from outside put or took; ant: which seats are taken when it ends

    def ginti(self, key: str, t: float | None = None) -> int:
        now = 0
        for at, n in self.levels.get(key, []):
            if t is not None and at > t + 1e-9:
                break
            now = n
        return now

    def aakhri(self, f: str) -> float:
        """When a part last took, gave or went (0 when it never did)."""
        end = lambda e: e["t0"] if e["k"] == "kaam" else e["ruki"][0] if e.get("ruki") and e["ruki"][1] >= self.T - 0.1 else e["t1"]      # one that was stopped on its way stopped there
        return max([end(e) for e in self.kaam if e.get("f") == f] or [0.0])


def chalao(model: dict, *, band: str | None = None, band_se: float | None = None, haath: dict | list | None = None, kholo: float | None = None, T: float | None = None, tez: dict | None = None, chup: float = CHUP, ek_ek: str | bool | None = None, kram: dict | None = None) -> Diary:
    """The diary of a world. ``ek_ek``: only one part is at work at any moment (an id: the first turn is that one's), so that an eye that sees it for the first time has one thing to follow; the model's own ``ek_ek`` where nothing is said. ``band``: a part that is shut, from ``band_se`` on (what it has begun it ends); ``kholo``: when it is opened again; ``haath``: {"t", "kya": "do" or "lo",
    "key", "kitne"}, or a list of such: things put there or taken from there by a hand from outside, one after another from that moment on; ``tez``: {part: its times are so many times as long}; ``chup``: how long nothing must happen for
    the world to be at rest. ``kram``: a world in which nobody works but when he is told to (``ghatna_kahani``): {part: [[when its turn begins, when it begins to give (None: not yet told)], ...], "khula":
    [(from, till, how many times as long a turn takes)]: the stretches in which all work as they do by themselves, "band": [(part, from, till or None)]: who is shut then}."""
    out, tick = Diary(model), lambda s: max(1, round(s / DT))
    ek_ek = model.get("ek_ek", False) if ek_ek is None else ek_ek
    if band_se is None:
        band_se = CHALTE if any(h.get("gaadi") for h in model["hisse"]) else model.get("warm", WARM)
    out.band, out.band_se, out.kholo, out.haath = band, band_se, kholo, list(haath) if isinstance(haath, list) else [haath] if haath else []
    chhua = [(tick(h["t"] + 0.6 * n), h["kya"], "@".join(_todo(h["key"]))) for h in (haath if isinstance(haath, list) else [haath] if haath else []) for n in range(h.get("kitne", 1))]
    jagah, parts = model["jagah"], model["hisse"]
    slots = {}                                                       # {key: {slot: its number}}: what stands where
    kept = {}                                                        # {key: slots promised to one that is coming}
    coming, number = [], [0]
    taiyaar = {}                                                     # from when one that waits a moment for the eye has had all it needs
    nayi, bari = {}, {h["id"]: 0 for h in parts}                     # when the last one came to a place; how many turns each has begun
    khule, kahe = [(tick(a), tick(b), x) for a, b, x in (kram or {}).get("khula", [])], {h["id"]: 0 for h in parts}      # when all work by themselves; how many of the turns he was told of each has begun

    def hukm(f, i):
        """What this one is told now: ("khud", how much longer) where all work by themselves, his next turn when its time has come, or None: he waits (``rukna`` has till when)."""
        for a, b, x in khule:
            if a <= i < b:
                return ["khud", x, b]
            if i < a:
                rukna.append(a)
        mere = kram.get(f) or []
        if kahe[f] >= len(mere):
            return None
        if i < tick(mere[kahe[f]][0]):
            rukna.append(tick(mere[kahe[f]][0]))
            return None
        return mere[kahe[f]]
    used = {k for h in parts for k in h["leta"]}
    by = {h["id"]: h for h in parts}
    slow = lambda h, s: s * float((tez or {}).get(h["id"], 1.0))
    shaant = [0]                                                     # when the last one had done and all it gave had come (``ek_ek``)

    def naya(thing):
        number[0] += 1
        out.nag[number[0]] = thing
        return number[0]

    def level(key, i):
        rows = out.levels.setdefault(key, [])
        n = len(slots.get(key, {}))
        if rows and rows[-1][0] == i * DT:
            rows[-1][1] = n
        else:
            rows.append([i * DT, n])

    def free(key):
        thing, place = _todo(key)
        most = jagah[place]["seat"].get(thing)
        return None if most is None else most - len(slots.get(key, {})) - len(kept.get(key, ()))

    def atka(f, now, i):
        """Has it nothing to do but wait: shut, or all it still holds is ready and has no room?"""
        return shut(f, i) or bool(now["haath"]) and i >= now["till"] + now["der"] and all(r[0] + now["der"] <= i and free(r[2]) is not None and free(r[2]) < 1 for r in now["haath"])

    def slot(key):
        """The lowest place that is free, promised to who asks."""
        here, said = slots.setdefault(key, {}), kept.setdefault(key, set())
        n = 0
        while n in here or n in said:
            n += 1
        said.add(n)
        return n

    def rakho(key, n, nag, i):
        kept[key].discard(n)
        slots[key][n] = nag
        out.kul[key] = out.kul.get(key, 0) + 1
        nayi[key] = i
        if key not in used and _todo(key)[0] not in jagah[_todo(key)[1]]["seat"] and len(slots[key]) > DIKHE:       # used up where it came to
            old = min(slots[key], key=lambda s: slots[key][s])
            out.kaam.append({"k": "kharch", "t0": i * DT, "t1": i * DT + 0.8, "nag": slots[key].pop(old), "key": key, "slot": old})
        level(key, i)

    def uthao(key, i):
        """The one that has been there longest."""
        here = slots[key]
        n = min(here, key=lambda s: here[s])
        nag = here.pop(n)
        level(key, i)
        if len(here) + sum(1 for r in coming if r[1] == key) < jagah[_todo(key)[1]].get("bhare", {}).get(_todo(key)[0], 0):
            coming.append([i + tick(AUR) + (tick(0.7) * sum(r[0] > i for r in coming) if ek_ek else 0), key, n])      # one after another there too
            kept.setdefault(key, set()).add(n)
        return nag, n

    for name, row in jagah.items():
        for thing in sorted({*row["hai"], *row["seat"]}):
            key = f"{thing}@{name}"
            slots[key], kept[key] = {}, set()
            for n in range(row["hai"].get(thing, 0)):
                slots[key][n] = naya(thing)
            level(key, 0)
            out.shuru[key] = dict(slots[key])

    def rok(f, i, why, who=None):
        for row in out.ruka[f][-6:]:
            if row[1] is None and row[3] == who and row[2] == why:
                return
        chalu(f, i, who)
        out.ruka[f].append([i * DT, None, why, who])

    def chalu(f, i, who=None):
        for row in out.ruka[f][-6:]:
            if row[1] is None and row[3] == who:
                row[1] = i * DT

    def ruk_jao(h, i):
        """Is this one ahead of its share of what another takes there too, and that one waits for nothing but it? Then it leaves it, as long as new ones come."""
        for k, others in h["baant"].items():
            for g in (by[n] for n in others):
                if (bari[h["id"]] + 1) * g["baari"] > (bari[g["id"]] + 1) * h["baari"] and g["id"] not in busy and not shut(g["id"], i) and khula(g) and i - nayi.get(k, 0) < tick(BAARI) \
                        and all(len(slots.get(q, {})) >= n for q, n in g["leta"].items() if q != k) and all(free(q) is None or free(q) + (g["leta"].get(q) or 0) >= 1 for q in g["deta"]):
                    return nayi.get(k, 0) + tick(BAARI)
        return None

    def khula(h):
        gate = h.get("kab")
        if not gate:
            return True
        n = len(slots.get(gate["kya"], {}))
        return {">": n > gate["itna"], ">=": n >= gate["itna"], "<": n < gate["itna"], "<=": n <= gate["itna"]}[gate["se"]]

    busy, flying = {}, []
    cars = {h["id"]: [{"g": g, "kahan": "A", "till": tick(0.4 + 1.1 * g), "bed": [], "next": None} for g in range(h["gaadi"]["kitni"])] for h in parts if h.get("gaadi")}
    lines = {f: {"A": [c["g"] for c in rows], "B": [], "khaali": {}} for f, rows in cars.items()}      # who stands where, and from when each place is clear of the last one
    drives = {f: h["id"] for h in parts for f in h.get("chalata") or []}
    limit, i, last, seen = tick(T or SABSE), 0, 0, 0
    golgol = {h["id"] for h in parts if h.get("gaadi") and not h["gaadi"]["rukti"]}
    roke = [(f, tick(a), limit + 1 if b is None else tick(b)) for f, a, b in (kram or {}).get("band", [])]      # a told world may shut any part, for as long as the voice speaks of it
    shut = lambda f, i: f == band and i * DT >= band_se and (kholo is None or i * DT < kholo) or any(f == g and a <= i < b for g, a, b in roke)

    rukna = []
    while i <= limit:
        moved, rukna = False, []
        kaam_mein = ek_ek and any(not atka(f, now, i) for f, now in busy.items())      # one that stands with what he cannot put down, or is shut, keeps nobody waiting
        if ek_ek and (kaam_mein or flying):
            shaant[0] = i + tick(THEHRO)
        for _, kya, key in [h for h in chhua if h[0] == i]:
            if kya == "do":
                n, nag = slot(key), naya(_todo(key)[0])
                out.kaam.append({"k": "haath", "t0": i * DT, "t1": i * DT, "nag": nag, "key": key, "slot": n})
                rakho(key, n, nag, i)
            elif slots.get(key):
                nag, n = uthao(key, i)
                out.kaam.append({"k": "haath", "t0": i * DT, "t1": i * DT, "nag": nag, "key": key, "slot": n, "gaya": True})
            moved = True
        for row in [r for r in flying if r[0] <= i]:
            flying.remove(row)
            rakho(row[1], row[2], row[3], i)
            moved = True
        for row in [r for r in coming if r[0] <= i]:
            coming.remove(row)
            nag = naya(_todo(row[1])[0])
            out.kaam.append({"k": "aaya", "t0": i * DT, "t1": i * DT + 0.6, "nag": nag, "key": row[1], "slot": row[2]})
            kept[row[1]].discard(row[2])
            slots[row[1]][row[2]] = nag
            level(row[1], i)
        # only one at a time: he who has had the fewest turns; of those, who takes what has just been made, so that one thing leads to the next. Before he begins, what has come is seen to lie there
        abhi = None
        if ek_ek and not kaam_mein and not flying and i < shaant[0]:
            rukna.append(shaant[0])
        elif ek_ek and not kaam_mein and not flying:
            jagah_hai = lambda h, all_: all(free(k) is None or free(k) + (h["leta"].get(k) or 0) >= (n if all_ else 1) for k, n in h["deta"].items())
            can = [h for h in parts if h["id"] not in busy and not h.get("gaadi") and not h.get("chalata") and not shut(h["id"], i) and khula(h) and all(len(slots.get(k, {})) >= n for k, n in h["leta"].items()) and jagah_hai(h, False)]
            can = [h for h in can if jagah_hai(h, True)] or can      # first those who have room for all they give: another would stand there with the rest of it in his hands
            baaki = [h for h in parts if h not in can and not h.get("gaadi")]
            can = [h for h in can if not any(bari[o["id"]] < bari[h["id"]] and set(o["leta"]) & set(h["leta"]) for o in baaki)] or can      # one who has had more turns does not eat up what another is still gathering
            diya = by[out.kaam[-1]["f"]]["deta"] if out.kaam and out.kaam[-1].get("f") in by else {}
            ankhula = lambda h: 0 if bari[h["id"]] else sum(any(k in o["deta"] and not bari[o["id"]] for o in parts if o is not h) for k in h["leta"])      # so many of its things come from one who has not been seen at work yet, though some of them lie there
            abhi = min(can, key=lambda h: (not sum(bari.values()) and h["id"] != ek_ek, bari[h["id"]], ankhula(h), not set(h["leta"]) & set(diya)), default={}).get("id")
        for h in parts:
            f = h["id"]
            if h.get("gaadi"):
                moved |= _gaadi(h, cars[f], lines[f], i, tick, slow, shut, drives, out, slots, free, slot, rakho, uthao, rok, chalu)
                continue
            if h.get("chalata"):
                if shut(f, i):
                    rok(f, i, [["band"]])
                else:
                    chalu(f, i)
                continue
            if f in busy:                                            # {"at": when each thing is ready, "e": the turn}
                now = busy[f]
                if shut(f, i):                                       # its clock stands, and what it holds it holds
                    rok(f, i, [["band"]])
                    now.setdefault("jama", i)
                    continue
                if "jama" in now:
                    now["der"] += i - now["jama"]
                    now["e"]["ruki"] = [round(now["jama"] * DT, 2), round((i - 1) * DT, 2)]
                    del now["jama"]
                full = []
                for row in [r for r in now["haath"] if r[0] + now["der"] <= i]:
                    _, nag, key = row
                    if free(key) is not None and free(key) < 1:
                        full.append(["bhara", key])
                        continue
                    n = slot(key)
                    now["haath"].remove(row)
                    uda = h.get("dena", tick(h.get("uda", DENA) * now.get("x", 1.0)) * DT)
                    flying.append((i + tick(uda), key, n, nag))
                    out.kaam.append({"k": "do", "f": f, "t0": i * DT, "t1": i * DT + uda, "nag": nag, "key": key, "slot": n})
                    moved = True
                if full:
                    rok(f, i, [w for n, w in enumerate(full) if w not in full[:n]])
                elif now["haath"]:
                    chalu(f, i)
                if now["haath"] or i < now["till"] + now["der"]:
                    continue
                now["e"]["t1"] = i * DT
                del busy[f]
                moved = True if ek_ek else moved
            why = []
            if shut(f, i):
                why = [["band"]]
            else:
                if not khula(h):
                    why.append(["kab", h["kab"]["kya"]])
                why += [["khaali", k] for k, n in h["leta"].items() if len(slots.get(k, {})) < n]
                why += [["bhara", k] for k, n in h["deta"].items() if free(k) is not None and free(k) + (h["leta"].get(k) or 0) < 1 and not h.get("pehle_le")]      # (``pehle_le``: a carrier of a told world takes its load and stands with it before a door that is still full)
            if why:
                rok(f, i, why)
                continue
            chalu(f, i)
            if ek_ek and f != abhi:                                  # it could: it is another's turn
                continue
            mera = hukm(f, i) if kram is not None else None
            if kram is not None and mera is None:                    # it could, and nobody has told it to
                continue
            if mera and mera[0] == "khud" and i + tick(slow(h, h["der"] * mera[1])) > mera[2]:      # it would not have done when all are to stand again
                continue
            if h.get("thahar"):
                if i < taiyaar.setdefault(f, i) + tick(h["thahar"]):
                    rukna.append(taiyaar[f] + tick(h["thahar"]))
                    continue
                del taiyaar[f]
            if h.get("baant") and not (mera and mera[0] != "khud") and (till := ruk_jao(h, i)):      # one that is told to take does
                rukna.append(till)
                continue
            bari[f] += 1
            took = [(*uthao(k, i), k) for k, n in h["leta"].items() for _ in range(n)]
            left = [[nag, k, n] for nag, n, k in took]
            whole, hands = tick(slow(h, h["der"])), []
            if mera and mera[0] == "khud":
                whole = tick(slow(h, h["der"] * mera[1]))
            elif mera:                                               # till he is told to give, he holds it
                whole, kahe[f] = (max(1, tick(mera[1]) - i) if mera[1] is not None else tick(SABSE)), kahe[f] + 1
            ek = tick(slow(h, h["dena"] + AARAM)) if h.get("dena") and not h.get("mashine") else 0      # one pair of hands: it puts away one thing after another, and takes up the next only then
            ghar = tick(slow(h, WAPAS)) if ek and h["leta"] else 0          # and after the last of them there is time for the way back
            baaki = kul = sum(h["deta"].values())
            pehli = min(tick(slow(h, PEHLI[0])), PEHLI[1] * whole) if h["leta"] and not ek and not h.get("mashine") else 0
            for k, n in h["deta"].items():
                for j in range(n):
                    same = next((r for r in left if out.nag[r[0]] == _todo(k)[0]), None)
                    if same:
                        left.remove(same)
                    baaki -= 1
                    hands.append([i + whole + tick(bari_ka(kul)) * (kul - baaki - 1) if mera and mera[0] != "khud" else i + (whole - ghar - ek * (baaki + 1) if ek else max(1, round(whole * (CHAKKAR + (1 - CHAKKAR) * (kul - baaki) / kul))) if h.get("chakkar") else max(1, round(pehli + (whole - pehli) * j / (n - 1) if n > 1 and not same and pehli > whole / n else whole * (j + 1) / n))), same[0] if same else naya(_todo(k)[0]), k])
            e = {"k": "kaam", "f": f, "t0": i * DT, "t1": None, "liya": [[nag, k, n] for nag, n, k in took], "bana": [[nag, k, round(at * DT, 2)] for at, nag, k in hands]}
            out.kaam.append(e)
            busy[f] = {"e": e, "haath": hands, "till": i + whole, "der": 0, **({"x": mera[1]} if mera and mera[0] == "khud" else {})}
            moved = True
        last = max([last, *[round((e["t1"] or e["t0"]) / DT) for e in out.kaam[seen:] if e["k"] not in ("jaana", "lautna") or e["f"] not in golgol]])      # one that only goes round, as it always does, keeps no world awake
        seen = len(out.kaam)
        if T is None and i - last > tick(chup) and i * DT > band_se + chup:
            break
        i += 1
        if not moved:                                                # nothing can change before the next thing falls due: go there at once
            due = [last + tick(chup) + 1, tick(band_se + chup) + 1, limit, *[r[0] for r in flying], *[r[0] for r in coming], *([tick(band_se)] if band else []), *([tick(kholo)] if kholo is not None else []), *[h[0] for h in chhua], *rukna, *[x for r in roke for x in r[1:]]]
            for now in busy.values():
                due += [r[0] + now["der"] for r in now["haath"]] + [now["till"] + now["der"]] if "jama" not in now else []
            due += [c["till"] for rows in cars.values() for c in rows if "jama" not in c] + [t for row in lines.values() for t in row["khaali"].values()]
            i = max(i, min([d for d in due if d >= i], default=i))
    out.T = min(i, limit) * DT
    out.ant = {key: tuple(sorted(here)) for key, here in slots.items()}
    out.ab = {"jagah": {key: dict(here) for key, here in slots.items()}, "haath": {f: [(nag, key) for _, nag, key in now["haath"]] for f, now in busy.items()}, "raaste": [(nag, key) for _, key, _, nag in flying], "kahe": dict(kahe)}      # how all stands when it ends: what lies where, what is in whose hands, what is on its way
    for c in [c for rows in cars.values() for c in rows if "jama" in c and c.get("e")]:
        c["e"]["t1"] += out.T - c["jama"] * DT
        c["e"]["ruki"] = [round(c["jama"] * DT, 2), round(out.T, 2)]
    for f, now in busy.items():                                      # a turn that is not over: what it holds, it holds still
        if "jama" in now:
            now["der"] += round(out.T / DT) - now["jama"]
            now["e"]["ruki"] = [round(now["jama"] * DT, 2), round(out.T, 2)]
        now["e"]["t1"], now["e"]["haath"] = out.T, [nag for at, nag, _ in now["haath"] if at + now["der"] <= i]
    for rows in out.ruka.values():
        for row in rows:
            if row[1] is None:
                row[1] = out.T
    out.kaam.sort(key=lambda e: e["t0"])
    return out


def _gaadi(h, cars, line, i, tick, slow, shut, drives, out, slots, free, slot, rakho, uthao, rok, chalu) -> bool:
    """Those that go: loaded one by one, on their way, before the place (behind the one that waits there), unloaded one by one, and back."""
    f, g = h["id"], h["gaadi"]
    (a, _), (b, _) = next(iter(h["leta"].items())), next(iter(h["deta"].items()))
    driver, moved = drives.get(f), False
    stood = shut(f, i) or bool(driver and shut(driver, i))
    for c in cars:
        who = c["g"]
        if stood:                                                    # it stands where it is: its clock stands too
            rok(f, i, [["band"] if shut(f, i) else ["chalak", driver]], who)
            c.setdefault("jama", i)
            continue
        if "jama" in c:
            c["till"] += i - c["jama"]
            if c.get("e"):
                c["e"]["t1"] += (i - c["jama"]) * DT
                c["e"]["ruki"] = [round(c["jama"] * DT, 2), round((i - 1) * DT, 2)]
            del c["jama"]
        if i < c["till"]:
            continue
        if c["next"]:
            c["next"]()
            c["next"], c["e"], moved = None, None, True
        here = line[c["kahan"]] if c["kahan"] in line else []
        if c["kahan"] in line and who not in here:
            here.append(who)
        if here and here[0] != who:                                  # another stands before it
            rok(f, i, [["qataar", c["kahan"]]], who)
            continue
        if i < line["khaali"].get(c["kahan"], 0):                    # it moves up to where the last one stood
            continue

        def ab(kind, seconds, then, **more):
            till = i + tick(slow(h, seconds))
            e = {"k": kind, "f": f, "g": who, "t0": i * DT, "t1": till * DT, **more}
            out.kaam.append(e)
            c["till"], c["next"], c["e"] = till, then, e
        if c["kahan"] == "A":
            if len(c["bed"]) < g["bhaar"] and slots.get(a):
                chalu(f, i, who)
                nag, n = uthao(a, i)
                ab("laad", g["laad"], lambda c=c, nag=nag: c["bed"].append(nag), nag=nag, key=a, slot=n, seat=len(c["bed"]))
                moved = True
            elif len(c["bed"]) < g["bhaar"] and g["rukti"]:
                rok(f, i, [["khaali", a]], who)
            else:
                chalu(f, i, who)
                here.pop(0)
                line["khaali"][c["kahan"]] = i + tick(g["aage"])
                c["kahan"] = "raasta"
                ab("jaana", g["chal"], lambda c=c: c.update(kahan="B"), bed=list(c["bed"]))
                moved = True
        elif c["kahan"] == "B":
            room = free(b)
            if c["bed"] and (room is None or room > 0):
                chalu(f, i, who)
                n = slot(b)
                nag = c["bed"].pop()
                ab("utaar", g["laad"], lambda c=c, nag=nag, n=n: rakho(b, n, nag, c["till"]), nag=nag, key=b, slot=n, seat=len(c["bed"]))
                moved = True
            elif c["bed"] and g["rukti"]:
                rok(f, i, [["bhara", b]], who)
            else:
                chalu(f, i, who)
                here.pop(0)
                line["khaali"][c["kahan"]] = i + tick(g["aage"])
                c["kahan"] = "raasta"
                ab("lautna", g["chal"], lambda c=c: c.update(kahan="A"), bed=list(c["bed"]))
                moved = moved or bool(g["rukti"])
    return moved


# ---- who stopped, when, why ------------------------------------------------------------------------------------
def _lamba(run: Diary, f: str, upto: float | None = None) -> float:
    """The longest a part ever waited."""
    rows = {}
    for a, b, why, who in run.ruka[f]:
        if why and why[0][0] != "qataar":
            rows.setdefault(who, []).append((a, b))
    return max([b - a for them in rows.values() for a, b in _jodo(them)] or [0.0])


def _jodo(rows: list) -> list:
    out = []
    for a, b in sorted(rows):
        if out and a <= out[-1][1] + DT * 1.5:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


def kaun_ruka(model: dict, band: str, *, tez: dict | None = None) -> dict:
    """{part: when it ended its last work} of every part that stops for good when one is shut. A part has stopped when it waits at the end, far longer
    than it ever has to when nothing is shut."""
    waits = _waits(model, tez)
    return rukte(model, ruki_duniya(model, band, tez=tez, waits=waits), waits)


def rukte(model: dict, run: Diary, waits: dict | None = None) -> dict:
    """The same of one run, whatever a hand has done in it."""
    waits, band, out = waits if waits is not None else _waits(model, None), run.band, {}
    for h in model["hisse"]:
        f = h["id"]
        if f == band or h.get("chalata"):
            continue
        rows = [r for r in run.ruka[f] if r[1] >= run.T - 1e-6 and r[2] and r[2][0][0] != "qataar"]
        kitni = h["gaadi"]["kitni"] if h.get("gaadi") else 1
        stand = [r for r in run.ruka[f] if r[1] >= run.T - 1e-6]
        if rows and len({r[3] for r in stand}) >= kitni and run.T - run.aakhri(f) > max(CHUP * 0.7, 1.5 * waits[f]):
            out[f] = run.aakhri(f)
    return out


def _waits(model: dict, tez: dict | None) -> dict:
    """{part: the longest it ever waits while nothing is shut}. The same for whatever is shut later, so it is worked out once."""
    key = tuple(sorted((tez or {}).items()))
    kept = model.setdefault("_waits", {})
    if key not in kept:
        whole = chalao(model, T=240.0 if model.get("ek_ek") else 120.0 if any(h.get("gaadi") for h in model["hisse"]) else 60.0, tez=tez)
        kept[key] = {h["id"]: _lamba(whole, h["id"]) for h in model["hisse"]}
    return kept[key]


def ruki_duniya(model: dict, band: str, *, tez: dict | None = None, waits: dict | None = None, haath: list | None = None) -> Diary:
    """The run with one part shut, on until nothing has happened for longer than any part ever had to wait before."""
    waits = waits if waits is not None else _waits(model, tez)
    return chalao(model, band=band, tez=tez, haath=haath, chup=max(CHUP, 1.7 * max(waits.values(), default=0.0)))


def farq_se(model: dict, run: Diary, ruka: dict, sahi: Diary | None = None) -> dict:
    """{part that stopped: {"t": from when its standing is owed to what was shut, "g": {which of them: the same}}}. One that waits for its next sack waits in the whole world too; it has
    stopped only from the moment at which it would have gone on there and does not here. ``sahi``: the whole world's diary, long enough."""
    sahi = sahi or chalao(model, T=run.T + 60)
    turn = ("laad", "utaar", "jaana", "lautna", "kaam", "do")
    def rows(d, f):
        out = {}
        for e in d.kaam:
            if e.get("f") == f and e["k"] in turn:
                out.setdefault(e.get("g"), []).append((e["t0"], e["t1"]))
        return out
    out = {}
    for f in ruka:
        here, there = rows(run, f), rows(sahi, f)
        own = {g: next((t for t, _ in all_[len(here.get(g, [])):] if t >= run.band_se - DT), None) for g, all_ in there.items()}
        own = {g: round(max(t, max([z for _, z in here.get(g, [])] or [0.0])), 2) for g, t in own.items() if t is not None}
        if own:
            out[f] = {"t": min(own.values()), "g": {str(g): t for g, t in own.items() if g is not None}}
    return out


def bekaar(model: dict, run: Diary) -> dict:
    """{part: "bhara" | "khaali"}: those that go on and on though nothing is loaded or unloaded any more (a blood cell does not wait: with no room for what it
    brings it goes round full, with nothing to take it goes round empty). They have not stopped, and yet they hand the trouble on."""
    out = {}
    for h in model["hisse"]:
        if not h.get("gaadi") or h["gaadi"]["rukti"] or h["id"] == run.band:
            continue
        mine = [e for e in run.kaam if e.get("f") == h["id"]]
        did, went = max([e["t1"] for e in mine if e["k"] in ("laad", "utaar")] or [0.0]), [e for e in mine if e["k"] in ("jaana", "lautna")]
        if went and run.T - went[-1]["t0"] < 2 * h["gaadi"]["chal"] + 2 and run.T - did > max(CHUP * 0.5, 2 * h["gaadi"]["chal"]):
            out[h["id"]] = "bhara" if went[-1]["bed"] else "khaali"
    return out


def pakka(model: dict, band: str) -> dict:
    """Who stops, and when, as ``kaun_ruka`` says it: Galat when who stops hangs on the times code has chosen (every part once nearly twice as fast, and once as slow)."""
    base = kaun_ruka(model, band)
    for f in [h["id"] for h in model["hisse"]]:
        for by in (0.55, 1.8):
            got = kaun_ruka(model, band, tez={f: by})
            if set(got) != set(base):
                raise Galat(f"who stops when {band} is shut hangs on how long {f} takes: {sorted(base)} or {sorted(got)}")
    return base


def ant_ki_wajah(run: Diary, f: str) -> list:
    """What a part waits for as the run ends."""
    rows = [r for r in run.ruka[f] if r[1] >= run.T - 1e-6 and r[2] and r[2][0][0] != "qataar"]
    return rows[0][2] if rows else []


def kyun(model: dict, band: str, f: str, run: Diary | None = None, ruka: dict | None = None) -> list:
    """The way back from a part that stopped to the one that is shut: [{"f", "wajah": "khaali" | "bhara" | "kab" | "chalak", "key", "se": the part this is
    owed to}], the last with ``se`` the shut one. The shortest such way; each link stands in the diary. ``aur``, where it is there: what the same part lacks
    besides, [[kind, key]]: in a chain that comes back to its start all that goes round may be stuck before the shut part, and then the one before it has no
    room and nothing to work on either; each of the two is a true answer, and only both together set it going (BIE's writer's cyclic flow, 30 December 2026)."""
    run = run or ruki_duniya(model, band)
    ruka = ruka if ruka is not None else kaun_ruka(model, band)
    if f not in ruka:
        raise Galat(f"{f} does not stop when {band} is shut")
    round_ = bekaar(model, run)
    dead = set(ruka) | {band} | set(round_)

    def owed(g):
        out = []
        for w in ant_ki_wajah(run, g) if g not in round_ else [[round_[g], next(iter(next(h for h in model["hisse"] if h["id"] == g)["deta" if round_[g] == "bhara" else "leta"]))]]:
            if w[0] == "chalak":
                out.append(("chalak", None, w[1]))
            elif w[0] in ("khaali", "bhara", "kab"):
                side = "deta" if w[0] == "khaali" else "leta"
                sides = ("deta", "leta") if w[0] == "kab" else (side,)
                out += [(w[0], w[1], h["id"]) for h in model["hisse"] for s in sides if w[1] in h.get(s, {}) and h["id"] in dead and h["id"] != g]
        return out

    def link(g, kind, key, who):
        more = [[w[0], w[1]] for w in (ant_ki_wajah(run, g) if g not in round_ else []) if w[0] in ("khaali", "bhara") and [w[0], w[1]] != [kind, key]]
        return {"f": g, "wajah": kind, "key": key, "se": who, **({"aur": more} if more and kind in ("khaali", "bhara") else {})}
    ways, seen = [[(f, None)]], {f}
    while ways:
        way = ways.pop(0)
        for kind, key, who in sorted(owed(way[-1][0]), key=lambda r: r[2] != band):
            if who == band:
                return [link(a[0], *b[1], b[0]) for a, b in zip(way, way[1:])] + [link(way[-1][0], kind, key, band)]
            if who not in seen:
                seen.add(who)
                ways.append(way + [(who, (kind, key))])
    raise Galat(f"{f} stops when {band} is shut, and nothing it lacks leads back to it")


def kaato(model: dict, band: str, link: dict, run: Diary | None = None) -> bool:
    """Is this link a cause? The world comes to rest with the part shut; then a hand from outside does what the link says is missing, there and
    nowhere else (gives one where none is, takes one away where there is no room), and the part must work once more. The shut part stays shut. A part that lacks two things
    at once (``aur``) must go again when it has both, and must not when it has only the others: then the one named is a cause too."""
    run = run or ruki_duniya(model, band)
    f, key, phir_se = link["f"], link["key"], 12 + (sum(h["der"] for h in model["hisse"]) * 2 if model.get("ek_ek") else 0)      # where one works after another its turn comes later
    if link["wajah"] == "chalak":                                    # what drives it: opened again, they go
        after = chalao(model, band=band, kholo=run.T, T=run.T + phir_se, haath=run.haath)
        return any(e.get("f") == f and e["t0"] > run.T - DT for e in after.kaam)
    part = next(h for h in model["hisse"] if h["id"] == f)
    if link["wajah"] == "kab":
        kya, need = "do" if part["kab"]["se"] in (">", ">=") else "lo", 40
    elif link["wajah"] == "khaali":                                  # as many as one turn needs, and as many for each other that takes from there
        kya, need = "do", (1 if part.get("gaadi") else part["leta"][key]) * sum(1 for h in model["hisse"] if key in h["leta"])
    else:
        kya, need = "lo", part["deta"].get(key, 1) if model.get("ek_ek") else 1      # where one works at a time, he who has room for all of it goes before one who has room for a part of it
    mere = ("laad", "utaar") if part.get("gaadi") and not part["gaadi"]["rukti"] else ("laad", "utaar", "jaana", "kaam", "do")

    def phir(hands):
        after = chalao(model, band=band, haath=[*run.haath, *hands], T=run.T + phir_se + 0.6 * sum(q["kitne"] for q in hands))
        return any(e.get("f") == f and e["k"] in mere and e["t0"] >= run.T - DT for e in after.kaam)
    this = {"t": run.T, "kya": kya, "key": key, "kitne": need}
    if phir([this]):
        return True
    more = [{"t": run.T, "kya": "do" if kind == "khaali" else "lo", "key": k, "kitne": part["leta"][k] * (sum(1 for h in model["hisse"] if k in h["leta"]) if model.get("ek_ek") else 1) if kind == "khaali" and not part.get("gaadi") else part["deta"].get(k, 1) if model.get("ek_ek") else 1} for kind, k in link.get("aur") or []]
    return bool(more) and phir([this, *more]) and not phir(more)


# ---- what must hold in every diary -----------------------------------------------------------------------------
def sach(run: Diary) -> list:
    """The diary read from outside: nothing is at two places, nothing is lost, no place holds more than its seats, nobody works while shut."""
    hold, out, rows = {}, [], []
    for e in run.kaam:
        if e["k"] == "kaam":
            rows += [(e["t0"], 1, "lo", nag, k, n) for nag, k, n in e["liya"]]
            if hold.get(e["f"]):
                return [f"sach: at {e['t0']:.2f} s {e['f']} begins a turn with {len(hold[e['f']])} things still in its hands"]
            hold[e["f"]] = {r[0]: r[1] for r in e["bana"]}
        elif e["k"] == "do":
            if hold.get(e["f"], {}).pop(e["nag"], None) != e["key"]:
                return [f"sach: at {e['t0']:.2f} s {e['f']} gives number {e['nag']} to {e['key']}, and never made or took it for there"]
            rows.append((e["t1"], 0, "do", e["nag"], e["key"], e["slot"]))
        elif e["k"] == "laad":
            rows.append((e["t0"], 1, "lo", e["nag"], e["key"], e["slot"]))
        elif e["k"] == "utaar":
            rows.append((e["t1"], 0, "do", e["nag"], e["key"], e["slot"]))
        elif e["k"] == "aaya" or (e["k"] == "haath" and not e.get("gaya")):
            rows.append((e["t0"], 0, "do", e["nag"], e["key"], e["slot"]))
        elif e["k"] in ("kharch", "haath"):
            rows.append((e["t0"], 1, "lo", e["nag"], e["key"], e["slot"]))
    now = {k: dict(v) for k, v in run.shuru.items()}
    for t, _, kind, nag, k, n in sorted(rows, key=lambda r: (round(r[0], 4), r[1])):
        if t > run.T + 1e-6:
            continue
        here = now.setdefault(k, {})
        if kind == "lo":
            if here.get(n) != nag:
                return [f"sach: at {t:.2f} s number {nag} is taken from {k}, and it is not there"]
            del here[n]
        else:
            if n in here:
                return [f"sach: at {t:.2f} s two are put on one place of {k}"]
            if any(nag in row.values() for row in now.values()):
                return [f"sach: at {t:.2f} s number {nag} is at two places"]
            here[n] = nag
        thing, place = _todo(k)
        most = run.model["jagah"][place]["seat"].get(thing)
        if most is not None and len(here) > most:
            return [f"sach: at {t:.2f} s {k} holds {len(here)}, and it has {most} seats"]
    for k, row in now.items():
        if len(row) != run.ginti(k, run.T):
            out.append(f"sach: {k}: the diary says {run.ginti(k, run.T)} at the end, and its events leave {len(row)}")
    if run.band and any(e.get("f") == run.band and e["t0"] >= run.band_se and e["k"] != "ruk" for e in run.kaam if run.kholo is None):
        out.append(f"sach: {run.band} is shut and works")
    return out
