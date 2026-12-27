"""A planned film meets its script's new words (Navin's word rule, NIYAM S-21, 27 December 2026).

A film's parts, its chhaya and its plan are made on a script's lines. When lines are reworded later, under the line guard,
each still says the same thing in the same place; but one sentence may become two (heading 2.2: 266 sentences became 269,
and the even cut into films moved four of its seven parts). ``pair`` finds, for each new sentence, the old one it stands
for; ``cuts`` keeps the film parts where they were, by the lines each part's chhaya holds; ``carry`` gives the new lines the
old lines' chhaya.
"""
from __future__ import annotations

import difflib
import re

BAND = 14          # a sentence moves at most this many places: the guard keeps the lines in order
# the words any two lines share, which say nothing of whether they are the same line
JOINS = frozenset("hai hain ho hota hoti hote tha thi the ka ki ke ko se mein par aur ya to toh yeh woh is us iska uska uski "
                  "ek jo jab tab ab bhi hi na nahi kya ki ne kar karo yaani".split())
SPLIT = 0.3        # what a second sentence for the same old line costs, so that a line of its own comes first


def _plain(line: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s]", " ", str(line or "").lower())).strip()


def _same(a: str, b: str) -> float:
    if a == b:
        return 1.0
    x, y = (set(t.split()) - JOINS or set(t.split()) for t in (a, b))
    return 0.5 * difflib.SequenceMatcher(None, a, b, autojunk=False).ratio() + \
        0.5 * len(x & y) / max(1, min(len(x), len(y)))


def pair(old: list, new: list) -> list:
    """For each new line, the index of the old line it says again (None: nothing like it stood there). In order; two new
    lines may share an old one (a sentence split), and an old line may have none (two joined)."""
    if [_plain(x) for x in old] == [_plain(x) for x in new]:
        return list(range(len(new)))
    a, b = [_plain(x) for x in old], [_plain(x) for x in new]
    band = BAND + abs(len(a) - len(b))
    worst = float("-inf")
    best = [[worst] * (len(a) + 1) for _ in range(len(b) + 1)]      # best[j][i]: the first j new lines on the first i old
    back = [[""] * (len(a) + 1) for _ in range(len(b) + 1)]
    best[0] = [0.0] * (len(a) + 1)
    back[0] = ["skip"] * (len(a) + 1)
    for j in range(1, len(b) + 1):
        for i in range(0, len(a) + 1):
            options = [(best[j - 1][i] - 0.05, "new")]               # nothing like it stood there
            if i:
                options.append((best[j][i - 1], "skip"))
                if abs(i - j) <= band:
                    like = _same(a[i - 1], b[j - 1])
                    options.append((best[j - 1][i - 1] + like, "own"))
                    options.append((best[j - 1][i] + like - SPLIT, "split"))
            best[j][i], back[j][i] = max(options, key=lambda x: x[0])
    out, i, j = [None] * len(b), len(a), len(b)
    while j:
        way = back[j][i]
        if way == "skip":
            i -= 1
            continue
        j -= 1
        if way in ("own", "split"):
            out[j] = i - 1
        if way == "own":
            i -= 1
    return out


def likeness(old: list, new: list) -> float:
    """How far the new lines are the old ones reworded: the mean likeness of each new line to the one it stands for, 0 for
    a line with none. Two different films are far below a reworded one."""
    at = pair(old, new)
    return sum(0.0 if i is None else _same(_plain(old[i]), _plain(line)) for line, i in zip(new, at)) / max(1, len(new))


def cuts(points: list, films: list) -> list:
    """The first point of each film, as the films stood: ``points`` [(point id, [its sentences])] of the heading now,
    ``films`` [[the lines of a film]] in order. [] when the heading's points no longer fall on those cuts."""
    new = [(pid, line) for pid, lines in points for line in lines]
    old = [(n, line) for n, lines in enumerate(films) for line in lines]
    if not new or not old:
        return []
    film_of = [None if at is None else old[at][0] for at in pair([x for _, x in old], [x for _, x in new])]
    out, k = [], 0
    for pid, lines in points:
        mine = [f for f in film_of[k:k + len(lines)] if f is not None]
        k += len(lines)
        if not mine:
            continue
        film = max(set(mine), key=mine.count)
        if film == len(out):
            out.append(pid)
        elif film != len(out) - 1:
            return []
    return out if len(out) == len(films) else []


def carry(rows: list, new: list) -> tuple:
    """The chhaya's lines for the film's new lines: (rows, the new numbers whose words changed, {old number: new number}).
    A sentence split off its line keeps that line's world and things, and nothing moves on it a second time."""
    was = [str(r.get("says") or "") for r in rows]
    at = pair(was, new)
    out, changed, number, seen = [], [], {}, set()
    for n, (line, i) in enumerate(zip(new, at), 1):
        if i is None:
            i = next((x for x in reversed(at[:n - 1]) if x is not None), 0)
            again = True
        else:
            again = i in seen
        row = dict(rows[i], n=n, says=line)
        if again:
            row.update(kriya="dikhna", raasta="", badlaav="", shabd="", dekhna="as the line before it stands")
        else:
            number[int(rows[i].get("n") or i + 1)] = n
        seen.add(i)
        if again or _plain(was[i]) != _plain(line):
            changed.append(n)
        out.append(row)
    return out, changed, number


def was(lines: list, rows: list) -> list:
    """Each new line's number in its point as the old script counted it (the gati models name "2.2-k18 lines 11-13" by
    it): a film opens on a point, so the point's first line tells where its count began. ``lines``: the film's
    [{"roman", "point"}]; ``rows``: the old chhaya's lines, with "says"."""
    at = pair([str(r.get("says") or "") for r in rows], [str(x.get("roman") or "") for x in lines])
    out, first, point, last = [], None, None, None
    for x, i in zip(lines, at):
        i = last if i is None else i
        if x.get("point") != point:
            point, first = x.get("point"), i
        last = i
        out.append(i - first + 1 if i is not None and first is not None else None)
    return out
