"""Khel jod: how each question of a game is played, chosen by code (Navin, 13 December 2026: "even with limited effects
and mechanism we can design games in different possible combinations so that student does not feel the same even
playing and revising 500 games topic"; and the maker's time goes on what to ask, not on how).

The maker writes a question's shape and its answers (a drag, a basket, a gate, a choose...). This module gives each
question a mechanism for each round it is asked in (``as_by_round``: ``{"1": "drag", "2": "sling", "3": "launcher"}``),
from the mechanisms that question's shape can be played as:

- a drag of a thing (not the sunlight, not the electrons' pair): the plain drag, the sling (gulel) or the launcher;
- a basket: the plain basket or the catch (pakdo); a basket with counts (``need_n``) is always the balance (taraazu);
- a gate with a start (``from``): the plain gate or the railway switch (kaanta).

The choice is spread: within a game every mechanism a shape allows is used before one repeats, the same question is
played another way in the next round where it can be, and where the cycle starts depends on the game's own id, so two
headings side by side do not open the same way. It is deterministic (the same game always gets the same choices), so a
page can be rebuilt and replayed exactly. A question the maker gave an ``as`` keeps it in every round.
"""
from __future__ import annotations

import hashlib

POOLS = {"drag": ("drag", "sling", "launcher"), "basket": ("basket", "catch"), "gate": ("gate", "switch")}
PLAIN = ("drag", "basket", "gate")


def _seed(text: str) -> int:
    return int(hashlib.sha256(text.encode("utf-8")).hexdigest()[:8], 16)


def pool(beat: dict, form: dict) -> tuple:
    """The mechanisms one question can be played as."""
    kind = beat.get("ask")
    if kind == "basket" and beat.get("need_n"):
        return ("balance",)
    if kind == "drag":
        things = set(form.get("things") or {})
        pair = ((form.get("world") or {}).get("pair") or {}).get("id")
        items = [it for it, _ in beat.get("right") or []]
        if not items or any(it not in things or it == pair for it in items):
            return ("drag",)
    if kind == "gate" and beat.get("from") is None:
        return ("gate",)
    return POOLS.get(kind, ())


def choose(form: dict) -> dict:
    """{question key: {round: mechanism}} for every question with more than one way to be played."""
    rounds = [r.get("n") for r in form.get("rounds") or []]
    start = _seed(str(form.get("id") or form.get("section") or form.get("title") or ""))
    used = {}                       # mechanism -> times used so far in this game
    out = {}
    for i, b in enumerate(form.get("beats") or []):
        if not b.get("ask") or not b.get("key"):
            continue
        ways = pool(b, form)
        if b.get("as"):
            out[b["key"]] = {str(n): b["as"] for n in (b.get("rounds") or rounds)}
            continue
        if len(ways) == 1 and ways[0] not in PLAIN:    # one way only, and not the plain one (a counted basket: the balance)
            out[b["key"]] = {str(n): ways[0] for n in (b.get("rounds") or rounds)}
            continue
        if len(ways) < 2:
            continue
        got, last = {}, None
        for j, n in enumerate(b.get("rounds") or rounds):
            # not the one it was played as last round, then the least used of this shape's mechanisms; ties broken by the
            # game's own start and the question's place, so headings differ and a game is the same every build
            order = sorted(ways, key=lambda w: (w == last, used.get(w, 0), (ways.index(w) + start + i + j) % len(ways)))
            pick = order[0]
            used[pick] = used.get(pick, 0) + 1
            got[str(n)] = last = pick
        out[b["key"]] = got
    return out


def apply(form: dict) -> dict:
    """The form with ``as_by_round`` on each question that has a choice (a plain drag, basket or gate is left as it is)."""
    chosen = choose(form)
    for b in form.get("beats") or []:
        ways = chosen.get(b.get("key"))
        if ways and any(w not in PLAIN for w in ways.values()):
            b["as_by_round"] = ways
        else:
            b.pop("as_by_round", None)
    form["jod"] = {"schema": "bie.khel-jod/1", "how": "khel_jod.choose", "count": _count(chosen)}
    return form


def _count(chosen: dict) -> dict:
    c = {}
    for ways in chosen.values():
        for w in ways.values():
            c[w] = c.get(w, 0) + 1
    return dict(sorted(c.items()))
