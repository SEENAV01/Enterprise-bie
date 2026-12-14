"""Khel jod: how a game is played, chosen by code (Navin, 13 December 2026: "even with limited effects and mechanism we
can design games in different possible combinations so that student does not feel the same even playing and revising
500 games topic"; 14 December: the table of six kinds of work, each with its ways, done in full).

The maker writes a question's shape and its answers. This module chooses, deterministically:

- each question's way of being played, round by round (``as_by_round``), from the ways its work allows:

  | work | shape | ways |
  |---|---|---|
  | something taken somewhere | a drag of a thing; a choose whose every option is a thing | drag, sling, launcher, conveyor |
  | the right things chosen | a basket (a counted one: the balance) | basket, catch, balance |
  | a way or an order | a gate with a start; the challenge's order | gate, railway switch; order, domino |
  | why | a choose question | the panel, a debate of two characters, true or false |

- each later round's twist besides the rounds' own (names gone, the mirrored world): the dark with a torch ("raat") or a
  clock ("ghadi");
- the challenge's style: plain, a boss to beat ("boss") or against the clock ("tez"), and its order as dominoes.

A question is played another way in the next round where it can be; within a game every way is used before one
repeats; every round has at least three questions played with a mechanism where the game holds enough questions; and
where the cycle starts is set by the heading's place in the book, so two headings side by side never open the same way.
A question the maker gave an ``as`` keeps it in every round.

Navin, 14 December 2026, on 11.8's game (12 of 31 questions had a mechanism): "mechanism ke questions abhi bhi bahut
kam hai". So a question is played plain only where no mechanism fits: a choose question is argued, judged true or false,
or, when its options are things or molecules of BIE's kit, delivered (the molecule becomes a thing of the game); a tick
question whose options are things is caught as they float past, else each statement is marked true or false; a drag is
shot or sent, a basket caught, a gate switched.
"""
from __future__ import annotations

import hashlib
import json
import re
import unicodedata
from pathlib import Path

POOLS = {"drag": ("drag", "sling", "launcher", "conveyor"), "basket": ("basket", "catch"), "gate": ("gate", "switch")}
PLAIN = ("drag", "basket", "gate", "choose")
WHY = ("debate", "sachjhooth")
DELIVER = ("sling", "launcher", "conveyor")
TWISTS = ("raat", "ghadi")
CHALLENGE_STYLES = ("boss", "tez", "plain")
PER_ROUND = 3
KIT = Path(__file__).with_name("molecule_kit.json")
# other names the books use for the kit's molecules
ALIASES = {"bicarbonate": "HCO3-", "malicacid": "malate", "malate": "malate", "asparticacid": "aspartate",
           "aspartate": "aspartate", "pyruvicacid": "pyruvate", "oxaloaceticacid": "OAA", "oxaloacetate": "OAA",
           "phosphoenolpyruvate": "PEP", "phosphoenolpyruvicacid": "PEP", "ribulosebisphosphate": "RuBP",
           "3-phosphoglycericacid": "3-PGA", "pga": "3-PGA", "water": "H2O", "oxygen": "O2", "carbondioxide": "CO2"}


def _seed(form: dict) -> int:
    """The heading's place in the book ("11.8"): weights 37, 7 and 1 for chapter, heading and sub-heading, so two
    headings side by side differ by 1 or 7, which no cycle of two or three ways can hide; else a hash of its title."""
    sec = str(form.get("section") or form.get("id") or "")
    nums = [int(x) for x in re.findall(r"\d+", sec)[:3]]
    if nums:
        return sum(n * w for n, w in zip(nums + [0] * (3 - len(nums)), (37, 7, 1)))
    return int(hashlib.sha256(str(form.get("title") or "").encode("utf-8")).hexdigest()[:8], 16)


def _norm(s) -> str:
    return re.sub(r"[\s·.,]+", "", unicodedata.normalize("NFKC", str(s or "")).replace("\u2212", "-").lower())


def _kit_names() -> dict:
    """{a molecule's name as an option may write it: the kit's key}, for the kit's molecules with a formula."""
    kit = json.loads(KIT.read_text(encoding="utf-8"))["molecules"]
    names = {}
    for k, m in kit.items():
        if m.get("formula"):
            for n in (k, m.get("shown")):
                if n:
                    names[_norm(n)] = k
    for n, k in ALIASES.items():
        if k in kit:
            names.setdefault(_norm(n), k)
    return names


def _thing_for(text: str, form: dict, *, short_ok: bool = False):
    """The thing an option names: an existing thing's id, or ("new", id, {"what", "label"}) for a molecule of the kit
    (or, with ``short_ok``, a short name of a few words drawn as a pill); else None."""
    text = str(text or "")
    bare = re.sub(r"\s*\([^)]*\)\s*", " ", text).strip() or text
    inner = re.findall(r"\(([^)]*)\)", text)
    things = form.get("things") or {}
    for tid, t in things.items():
        for n in (t.get("label"), t.get("what")):
            if n and _norm(n) in (_norm(text), _norm(bare)):
                return tid
    kit = _kit_names()
    for cand in (bare, text, *inner):
        k = kit.get(_norm(cand))
        if k:
            for tid, t in things.items():
                if t.get("what") == k:
                    return tid
            return ("new", "k_" + re.sub(r"[^a-z0-9]+", "", k.lower()), {"what": k, "label": bare})
    if short_ok and len(bare.split()) <= 3 and len(bare) <= 22 and not re.search(r"[:;]", bare):
        return ("new", "o_" + re.sub(r"[^a-z0-9]+", "", _norm(bare))[:24], {"label": bare})
    return None


def _ids(opts: list, form: dict, *, make: bool, short_ok: bool = False):
    """Each option's thing id (new things added to the form's things when ``make``), or None if one names no thing."""
    out = []
    for o in opts:
        got = _thing_for(o.get("t"), form, short_ok=short_ok)
        if got is None:
            return None
        if isinstance(got, tuple):
            _, tid, spec = got
            if make:
                form.setdefault("things", {}).setdefault(tid, spec)
            got = tid
        out.append(got)
    return out if len(set(out)) == len(out) else None


def as_delivery(beat: dict, form: dict, make: bool = False) -> dict | None:
    """A choose question whose every option is a thing (or a molecule of BIE's kit, made a thing when ``make``) and
    whose focus is a place, as a delivery: {right, tray, wrong} (the option's own reason for each wrong thing), or
    None."""
    if beat.get("ask") != "choose":
        return None
    places = set(((form.get("world") or {}).get("places") or {}))
    target = beat.get("focus")
    if target not in places:
        return None
    opts = beat.get("options") or []
    ids = _ids(opts, form, make=make) if opts else None
    if not ids:
        return None
    ok = [tid for tid, o in zip(ids, opts) if o.get("ok")]
    if len(ok) != 1:
        return None
    return {"right": [[ok[0], target]], "tray": ids,
            "wrong": {tid: o["x"] for tid, o in zip(ids, opts) if not o.get("ok") and o.get("x")}}


def as_catch(beat: dict, form: dict, make: bool = False) -> dict | None:
    """A tick question whose every option is a thing, a molecule of the kit or a short name, as things floating past to
    catch: {need, tray, decoys (each wrong one's own reason), at, title, button}, or None."""
    if beat.get("ask") != "multi":
        return None
    opts = beat.get("options") or []
    if not opts or not [o for o in opts if not o.get("ok")] or any(not o.get("ok") and not o.get("x") for o in opts):
        return None
    ids = _ids(opts, form, make=make, short_ok=True)
    if not ids:
        return None
    return {"need": [tid for tid, o in zip(ids, opts) if o.get("ok")], "tray": ids,
            "decoys": {tid: o["x"] for tid, o in zip(ids, opts) if not o.get("ok")},
            "at": beat.get("focus") if beat.get("focus") in ((form.get("world") or {}).get("places") or {}) else None,
            "title": beat.get("title") or beat.get("label") or "", "button": beat.get("button") or "Ho gaya ✓"}


def pool(beat: dict, form: dict) -> tuple:
    """The ways one question can be played."""
    kind = beat.get("ask")
    if kind == "basket" and beat.get("need_n"):
        return ("balance",)
    if kind == "drag":
        things = set(form.get("things") or {})
        pair = ((form.get("world") or {}).get("pair") or {}).get("id")
        items = [it for it, _ in beat.get("right") or []]
        if not items or any(it not in things or it == pair for it in items):
            return ("drag",)
        one_place = len({t for _, t in beat.get("right") or []}) == 1
        ways = ("sling", "launcher") + (("conveyor",) if one_place and len(beat.get("tray") or []) >= 2 else ())
        return ways
    if kind == "gate":
        return ("gate",) if beat.get("from") is None else ("switch",)
    if kind == "basket":
        return ("catch",)
    if kind == "choose":
        if not [o for o in beat.get("options") or [] if not o.get("ok")]:
            return ("choose",)
        return (*WHY, *(DELIVER if as_delivery(beat, form) else ()))
    if kind == "multi":
        if not [o for o in beat.get("options") or [] if not o.get("ok")]:
            return ("multi",)
        return ("catch", "sachjhooth") if as_catch(beat, form) else ("sachjhooth",)
    return POOLS.get(kind, ())


def choose(form: dict) -> dict:
    """{question key: {round: way}} for every question with a way besides its plain one."""
    rounds = [r.get("n") for r in form.get("rounds") or []]
    start = _seed(form)
    used, out, last_of = {}, {}, {}
    beats = [b for b in form.get("beats") or [] if b.get("ask") and b.get("key")]
    for i, b in enumerate(beats):
        ways = pool(b, form)
        if b.get("as"):
            out[b["key"]] = {str(n): b["as"] for n in (b.get("rounds") or rounds)}
            continue
        if len(ways) == 1 and ways[0] not in PLAIN:    # one way only, not the plain one (a counted basket: the balance)
            out[b["key"]] = {str(n): ways[0] for n in (b.get("rounds") or rounds)}
            continue
        if len(ways) < 2:
            continue
        got, last = {}, None
        for j, n in enumerate(b.get("rounds") or rounds):
            # not the way it was played last round, then the least used way; ties broken by the heading's place and the
            # question's own, so headings differ and a game is the same every build
            order = sorted(ways, key=lambda w: (w == last, used.get(w, 0), (ways.index(w) + start + i + j) % len(ways)))
            pick = order[0]
            used[pick] = used.get(pick, 0) + 1
            got[str(n)] = last = pick
        out[b["key"]] = got
    # every round: at least three questions played with a mechanism, the rest of a round's choose questions as debates
    # or true-false where a round has too few
    for j, n in enumerate(rounds):
        def counted():
            return sum(1 for b in beats if (out.get(b["key"]) or {}).get(str(n)) not in (None, *PLAIN)
                       and (not b.get("rounds") or n in b["rounds"]))
        k = 0
        for i, b in enumerate(beats):
            if counted() >= PER_ROUND:
                break
            if (b.get("rounds") and n not in b["rounds"]) or (out.get(b["key"]) or {}).get(str(n)) not in (None, *PLAIN):
                continue
            if b.get("ask") != "choose" or "debate" not in pool(b, form):
                continue
            prev = (out.get(b["key"]) or {}).get(str(rounds[j - 1])) if j else None
            pick = WHY[(start + i + j + k) % 2]
            if pick == prev:
                pick = WHY[(start + i + j + k + 1) % 2]
            out.setdefault(b["key"], {})[str(n)] = pick
            used[pick] = used.get(pick, 0) + 1
            k += 1
    return out


def twists(form: dict) -> dict:
    """{round: twist}: the clock on the last round (the dark, "raat", is retired: Navin, 14 December 2026, 16:03: "sirf
    kuchh hi hissa dikhta hai khali"; his card: "Hata do")."""
    rounds = [r.get("n") for r in form.get("rounds") or []]
    return {str(rounds[-1]): "ghadi"} if len(rounds) > 1 else {}


def challenge_style(form: dict) -> tuple:
    """The challenge's style and whether its order is played as dominoes."""
    start = _seed(form)
    return CHALLENGE_STYLES[start % len(CHALLENGE_STYLES)], start % 2 == 0


def apply(form: dict) -> dict:
    """The form with each question's ``as_by_round`` (and a delivery's right, tray and wrong on a choose question), each
    later round's ``twist``, the ``challenge_style`` and a domino order: the whole game's jod."""
    chosen = choose(form)
    for b in form.get("beats") or []:
        ways = chosen.get(b.get("key"))
        if ways and any(w not in PLAIN for w in ways.values()):
            b["as_by_round"] = ways
            if b.get("ask") == "choose" and set(ways.values()) & set(DELIVER):
                b.update(as_delivery(b, form, make=True) or {})
            if b.get("ask") == "multi" and "catch" in ways.values():
                for k, v in (as_catch(b, form, make=True) or {}).items():
                    b.setdefault(k, v)
        else:
            b.pop("as_by_round", None)
    tw = twists(form)
    for r in form.get("rounds") or []:
        if str(r.get("n")) in tw and not r.get("twist"):
            r["twist"] = tw[str(r.get("n"))]
    style, domino = challenge_style(form)
    form.setdefault("challenge_style", style)
    for q in form.get("challenge") or []:       # the order as dominoes, or on a factory line (14 December 2026)
        if q.get("t") == "order":
            q.setdefault("as", "domino" if domino else "factory")
    count = {}
    for ways in chosen.values():
        for w in ways.values():
            count[w] = count.get(w, 0) + 1
    form["jod"] = {"schema": "bie.khel-jod/1", "how": "khel_jod.apply", "count": dict(sorted(count.items())),
                   "twists": tw, "challenge": form.get("challenge_style"), "domino": domino}
    return form
