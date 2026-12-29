"""Pehchaan: kinds told apart by their features (29 December 2026).

In our reading of the four Class 11 books 77 of 487 headings are about telling kinds apart (plant groups, phyla, tissues, forests, acids,
compounds, disasters, waves): more than any other kind but the graph. BIE had no model for them. Asked from a key ("which basket?") the
child learns a list. Here the book's facts stand once, as a table of kinds and features, and everything asked is worked out from it: who
is still possible after what has been seen, which one question parts two that look alike, what a thing would become were one feature
other, and the shortest road to a name. As data:

- ``cheez``: what one of them is called ("paudha"); ``naam``: of the table;
- ``lakshan``: the features, each {"id", "naam", "poochho": the question asked of a specimen, "maan": {value: its words}, "shabd": the words by
  which the source speaks of it, "kahan": where on the thing it is seen};
- ``samooh``: the kinds, each {"id", "naam", "misaal": one of them by name, "hai": {feature: its value, or [values] when the kind has both},
  "srot": where the source describes it}; a feature the source does not tell of is left out, never guessed;
- ``gawaah``: what the source says across the kinds: {"sirf": [kinds], "lakshan", "maan", "srot"} (these and no others), {"sab": true, ...} (all),
  {"koi_nahi": true, ...} (none), {"sivay": [kinds], ...} (all but these). Books are full of such sentences, and each holds a whole column.

``jaanch`` says every way the table cannot be right or cannot be used: two kinds that nothing here parts, a feature that parts nobody, a
sentence of the source that the table breaks. ``chup`` names the cells no such sentence holds. ``kunji`` makes the book's own kind of
identification key. Nothing here knows a subject. No AI is asked."""
from __future__ import annotations

from itertools import combinations
from math import log2

SCHEMA = "bie.pehchaan/1"
GAWAAH = ("sirf", "sab", "koi_nahi", "sivay")


class Galat(ValueError):
    """The table cannot be used, and why."""


def _vals(cell) -> tuple:
    return () if cell is None else tuple(cell) if isinstance(cell, (list, tuple)) else (cell,)


def lakshan(t: dict) -> dict:
    return {f["id"]: f for f in t.get("lakshan") or []}


def samooh(t: dict) -> dict:
    return {g["id"]: g for g in t.get("samooh") or []}


def cell(t: dict, kind: str, feature: str) -> tuple:
    """The values this kind can have; () when the source does not say."""
    return _vals((samooh(t)[kind].get("hai") or {}).get(feature))


# ---- what the table answers -------------------------------------------------------------------------------------------
def bache(t: dict, dekha: dict) -> list:
    """The kinds still possible after these features have been seen ({feature: value}). One the source is silent on stays possible."""
    return [k for k in samooh(t) if all(not cell(t, k, f) or v in cell(t, k, f) for f, v in dekha.items())]


def kyun_nahi(t: dict, kind: str, dekha: dict) -> list:
    """The features seen that this kind cannot have: why it is out."""
    return [f for f, v in dekha.items() if cell(t, kind, f) and v not in cell(t, kind, f)]


def farq(t: dict, a: str, b: str) -> list:
    """The features that part these two for sure, whichever of each is met."""
    return [f for f in lakshan(t) if cell(t, a, f) and cell(t, b, f) and not set(cell(t, a, f)) & set(cell(t, b, f))]


def ulajh(t: dict) -> list:
    """The pairs that are easiest to take for one another: fewest sure differences first. [(a, b, [features])]"""
    return sorted(((a, b, farq(t, a, b)) for a, b in combinations(samooh(t), 2)), key=lambda r: (len(r[2]), -len(_same(t, r[0], r[1]))))


def _same(t: dict, a: str, b: str) -> list:
    return [f for f in lakshan(t) if cell(t, a, f) and cell(t, a, f) == cell(t, b, f)]


def khabar(t: dict, kinds: list, feature: str) -> float:
    """How much this one question tells, in bits, when each of these kinds is as likely: what is left to find out, less what will be left after."""
    if len(kinds) < 2:
        return 0.0
    after = 0.0
    for v in lakshan(t)[feature]["maan"]:
        share = [(1 / len(_vals_or_all(t, k, feature)) if v in _vals_or_all(t, k, feature) else 0.0) for k in kinds]
        p = sum(share) / len(kinds)
        if p:
            after += p * -sum(s / sum(share) * log2(s / sum(share)) for s in share if s)
    return log2(len(kinds)) - after


def _vals_or_all(t: dict, kind: str, feature: str) -> tuple:
    return cell(t, kind, feature) or tuple(lakshan(t)[feature]["maan"])


def sabse_achha(t: dict, kinds: list, puchhe=()) -> str:
    """The question that tells most now; "" when none tells anything."""
    left = [(round(khabar(t, kinds, f), 9), -i, f) for i, f in enumerate(lakshan(t)) if f not in puchhe]
    best = max(left, default=(0, 0, ""))
    return best[2] if best[0] > 1e-9 else ""


def raasta(t: dict, namuna: dict, kinds: list | None = None) -> list:
    """The shortest road the table knows to this specimen's name ({feature: value}): the questions in order, the best each time."""
    kinds, dekha = kinds or list(samooh(t)), {}
    while len(kinds) > 1:
        f = sabse_achha(t, kinds, dekha)
        if not f or f not in namuna:
            break
        dekha[f] = namuna[f]
        kinds = [k for k in bache(t, dekha) if k in kinds]
    return list(dekha)


def badlo(t: dict, kind: str, feature: str, value: str) -> list:
    """What a thing of this kind would be taken for, were this one feature other: the kinds that have all the rest."""
    seen = {f: cell(t, kind, f)[0] for f in lakshan(t) if cell(t, kind, f)}
    return [k for k in bache(t, dict(seen, **{feature: value})) if k != kind]


def kunji(t: dict, kinds: list | None = None, puchhe: tuple = ()) -> dict:
    """The identification key, as the book makes one: {"lakshan", "raaste": {value: a smaller key, or {"samooh": [the kinds left]}}}."""
    kinds = kinds or list(samooh(t))
    f = sabse_achha(t, kinds, puchhe) if len(kinds) > 1 else ""
    if not f:
        return {"samooh": kinds}
    ways = {v: [k for k in kinds if v in _vals_or_all(t, k, f)] for v in lakshan(t)[f]["maan"]}
    if any(len(w) == len(kinds) for w in ways.values()):
        return {"samooh": kinds}
    return {"lakshan": f, "raaste": {v: kunji(t, w, (*puchhe, f)) for v, w in ways.items() if w}}


# ---- is it so -----------------------------------------------------------------------------------------------------------
def dhancha(t: dict) -> list:
    out = [] if isinstance(t, dict) and t.get("schema") == SCHEMA else [f"schema: {SCHEMA}"]
    if out:
        return out
    feats, kinds = t.get("lakshan") or [], t.get("samooh") or []
    if len(feats) < 2 or len(kinds) < 2:
        return ["lakshan and samooh: at least two of each"]
    for rows, what in ((feats, "lakshan"), (kinds, "samooh")):
        ids = [str(r.get("id") or "") for r in rows]
        if "" in ids or len(set(ids)) < len(ids):
            out.append(f"{what}: each has its own id")
        out += [f"{what} {r.get('id')}: naam" for r in rows if not str(r.get("naam") or "").strip()]
    for f in feats:
        if not isinstance(f.get("maan"), dict) or len(f["maan"]) < 2:
            out.append(f"lakshan {f.get('id')}: maan: two values or more, each with its words")
        if not str(f.get("poochho") or "").strip():
            out.append(f"lakshan {f.get('id')}: poochho: the question asked of a specimen")
    if out:
        return out
    known = lakshan(t)
    for g in kinds:
        for f, v in (g.get("hai") or {}).items():
            if f not in known:
                out.append(f"samooh {g['id']}: {f!r} is no lakshan")
            else:
                out += [f"samooh {g['id']}: {f}: {x!r} is none of {', '.join(known[f]['maan'])}" for x in _vals(v) if x not in known[f]["maan"]]
                if v is not None and not _vals(v):
                    out.append(f"samooh {g['id']}: {f}: a value, or leave it out when the source does not say")
        if not g.get("srot"):
            out.append(f"samooh {g['id']}: srot: where the source describes it")
    for i, w in enumerate(t.get("gawaah") or [], 1):
        kind = [k for k in GAWAAH if k in w]
        if len(kind) != 1 or w.get("lakshan") not in known or w.get("maan") not in known[w["lakshan"]]["maan"] or not str(w.get("srot") or "").strip():
            out.append(f"gawaah {i}: one of {', '.join(GAWAAH)}, with lakshan, maan and srot")
        elif isinstance(w[kind[0]], list) and set(w[kind[0]]) - set(samooh(t)):
            out.append(f"gawaah {i}: no samooh {', '.join(sorted(set(w[kind[0]]) - set(samooh(t))))}")
    return out


def _naam(t: dict, kinds) -> str:
    return ", ".join(samooh(t)[k]["naam"] for k in kinds)


def _gawaah(t: dict, w: dict) -> str:
    """"" when the table says what this sentence says; else how it does not."""
    f, v, all_ = w["lakshan"], w["maan"], list(samooh(t))
    have, never = [k for k in all_ if v in cell(t, k, f)], [k for k in all_ if cell(t, k, f) and v not in cell(t, k, f)]
    want = w.get("sirf") if "sirf" in w else [k for k in all_ if k not in w["sivay"]] if "sivay" in w else all_ if "sab" in w else []
    miss, more = [k for k in want if k in never], [k for k in have if k not in want]
    word = f"{lakshan(t)[f]['naam']} = {lakshan(t)[f]['maan'][v]}"
    return "; ".join([f"{w['srot']}: {word} is so of {_naam(t, miss)} too; the table says it is not"] * bool(miss) + [f"{w['srot']}: {word} is not so of {_naam(t, more)}; the table says it is"] * bool(more))


def jaanch(t: dict) -> list:
    """Every way this table is not right, or is of no use."""
    out = dhancha(t)
    if out:
        return out
    for a, b, f in ulajh(t):
        if not f:
            out.append(f"nothing here parts {_naam(t, [a])} from {_naam(t, [b])} for sure: which feature does?")
    for f, row in lakshan(t).items():
        said = {cell(t, k, f) for k in samooh(t) if cell(t, k, f)}
        if len(said) < 2:
            out.append(f"{row['naam']}: the same in all of them (or told of none): it parts nobody")
    out += [x for x in (_gawaah(t, w) for w in t.get("gawaah") or []) if x]
    return out


def chup(t: dict) -> list:
    """The cells (kind, feature) that could be changed with nothing here to say so."""
    if jaanch(t):
        return []
    out = []
    for g in t["samooh"]:
        for f in g.get("hai") or {}:
            for v in lakshan(t)[f]["maan"]:
                if v in cell(t, g["id"], f):
                    continue
                other = dict(t, samooh=[dict(x, hai=dict(x["hai"], **{f: v})) if x is g else x for x in t["samooh"]])
                if not jaanch(other):
                    out.append((g["id"], f))
                    break
    return out


def srot_jaanch(t: dict, lines: dict) -> list:
    """Does the source speak of each cell? ``lines``: {a place of the source: its text}. A kind's own places must carry one of the feature's
    words (``shabd``) for every feature told of it; one that no line speaks of is the writer's own knowledge and must be named in ``apna``."""
    out = []
    for g in t["samooh"]:
        where = [g["srot"]] if isinstance(g["srot"], str) else list(g["srot"])
        gone = [w for w in where if w not in lines]
        if gone:
            out.append(f"samooh {g['id']}: srot: no such place: {', '.join(gone)}")
            continue
        text = " ".join(str(lines[w]) for w in where).lower()
        for f in g.get("hai") or {}:
            words = [str(w).lower() for w in lakshan(t)[f].get("shabd") or [lakshan(t)[f]["naam"]]]
            if not any(w in text for w in words) and f not in (g.get("apna") or []):
                out.append(f"samooh {g['id']}: its lines say nothing of {lakshan(t)[f]['naam']!r} ({', '.join(words)}); leave it out, or name it in apna when you know it for sure")
    return out
