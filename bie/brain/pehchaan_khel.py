"""A game made from a table of kinds and features (``saancha/pehchaan``): the child asks, the thing answers, he strikes out (29 December 2026).

A sorting game that knows its key teaches the key. Here nothing is marked by a key: a covered specimen answers what it is asked, and
whoever cannot be so is struck out by the child himself. Strike one that still can be, and it comes back with the reason; when one is left,
that is its name, reached and not guessed. Three steps, each worked out from the table alone:

- ``pehchaano``: a covered specimen; he chooses what to ask (each look is counted), strikes out, and at the end sees the shortest road there was;
- ``farq``: two that are easily taken for one another and one question only: which will part them? The others are answered the same by both;
- ``badlo``: one of them with a single feature other than it is: whose would it be now?

A form (``bie.pehchaan-khel/1``) is the table and, for each kind, its picture. Which specimens, which pairs, which changes and which other
choices: code takes those in which the table's own difficulty lies (the longest roads, the fewest differences). No AI is asked."""
from __future__ import annotations

import json
from pathlib import Path

from . import aksar
from .saancha import pehchaan as ph

KHEL = Path(__file__).resolve().parent / "khel"
SCHEMA = "bie.pehchaan-khel/1"
NAMUNE, JODE, BADLE = 3, 2, 2        # at the most: covered specimens, look-alike pairs, changes
LAMBA = {"samooh": 24, "lakshan": 30, "maan": 24, "poochho": 80, "misaal": 28}      # letters that fit where they stand


class KhelError(ValueError):
    """No fair game can be made of this table, and why."""


def namuna(t: dict, kind: str) -> dict | None:
    """One specimen of this kind whose answers lead to its name and no other: {feature: value}; None when no answers do. Where the kind has
    both values, the one that parts it from more of the others is met."""
    out = {}
    for f in ph.lakshan(t):
        vals = ph.cell(t, kind, f)
        if vals:
            out[f] = min(vals, key=lambda v: (len(ph.bache(t, {f: v})), vals.index(v)))
    return out if ph.bache(t, out) == [kind] and len(ph.raasta(t, out)) and ph.bache(t, {f: out[f] for f in ph.raasta(t, out)}) == [kind] else None


def _pehchaano(t: dict) -> list:
    """The specimens with the longest roads to their names."""
    got = []
    for k in ph.samooh(t):
        n = namuna(t, k)
        if n:
            got.append((len(ph.raasta(t, n)), k, n))
    got.sort(key=lambda r: -r[0])
    return [{"kism": "pehchaano", "sahi": k, "namuna": n, "raasta": ph.raasta(t, n)} for _, k, n in reversed(got[:NAMUNE])]      # the shortest road first


def _farq(t: dict) -> list:
    out, seen = [], set()
    for a, b, parts in ph.ulajh(t):
        same = [f for f in ph.lakshan(t) if ph.cell(t, a, f) and ph.cell(t, a, f) == ph.cell(t, b, f) and len(ph.cell(t, a, f)) == 1]
        if not parts or len(same) < 2 or {a, b} & seen:
            continue
        seen |= {a, b}
        right = parts[0]
        others = sorted(same, key=lambda f: -ph.khabar(t, list(ph.samooh(t)), f))[:3]      # a question that is good elsewhere and useless here
        order = [f for f in ph.lakshan(t) if f in (right, *others)]
        out.append({"kism": "farq", "do": [a, b], "vikalp": order, "sahi": [f for f in order if f in parts]})
        if len(out) == JODE:
            break
    return out


def _badlo(t: dict) -> list:
    out, used = [], set()
    for k in reversed(list(ph.samooh(t))):
        for f in ph.lakshan(t):
            for v in ph.lakshan(t)[f]["maan"]:
                if len(ph.cell(t, k, f)) != 1 or v in ph.cell(t, k, f):
                    continue
                now = ph.badlo(t, k, f, v)
                told = all(ph.cell(t, now[0], g) for g in ph.lakshan(t) if ph.cell(t, k, g)) if len(now) == 1 else False      # a seedless plant with a fruit is nobody's: the two must be told of alike
                if told and f not in used and k not in used:
                    used |= {f, k}
                    out.append({"kism": "badlo", "kaun": k, "lakshan": f, "maan": v, "sahi": now[0], "vikalp": _paas(t, now[0], k)})
    return out[:BADLE]


def _paas(t: dict, right: str, was: str) -> list:
    """The choices: the right one, what it was, and those nearest to it; in the table's own order."""
    near = sorted((k for k in ph.samooh(t) if k not in (right, was)), key=lambda k: len(ph.farq(t, right, k)))
    pick = {right, was, *near[:2]}
    return [k for k in ph.samooh(t) if k in pick]


def problems(t: dict) -> list:
    """Every reason not to give this table to a child."""
    out = ph.jaanch(t)
    if out:
        return out
    for g in t["samooh"]:
        out += [f"samooh {g['id']}: {k}: {g[k]!r} is longer than the card ({LAMBA[w]} letters)" for k, w in (("naam", "samooh"), ("misaal", "misaal")) if len(str(g.get(k) or "")) > LAMBA[w]]
    for f in t["lakshan"]:
        out += [f"lakshan {f['id']}: naam: longer than {LAMBA['lakshan']} letters"] * (len(f["naam"]) > LAMBA["lakshan"])
        out += [f"lakshan {f['id']}: poochho: longer than {LAMBA['poochho']} letters"] * (len(f["poochho"]) > LAMBA["poochho"])
        out += [f"lakshan {f['id']}: maan: {w!r} is longer than {LAMBA['maan']} letters" for w in f["maan"].values() if len(w) > LAMBA["maan"]]
    if not 3 <= len(t["samooh"]) <= 9:
        out.append("samooh: three to nine kinds stand on one shelf; more is two tables")
    if len(t["lakshan"]) > 8:
        out.append("lakshan: at most eight questions")
    if not out and not _pehchaano(t):
        out.append("no specimen can be named by its answers alone: every kind shares all it has with another")
    return out


def banao(t: dict, tasveer: dict | None = None) -> dict:
    """The whole game as data; ``tasveer``: {kind: its picture's id}. KhelError with every reason when it is not fit for a child."""
    found = problems(t)
    if found:
        raise KhelError("; ".join(found[:6]))
    rows = _pehchaano(t)
    kadam = rows[:1] + _farq(t)[:1] + rows[1:2] + _badlo(t)[:1] + rows[2:] + _farq(t)[1:] + _badlo(t)[1:]
    keep = lambda row, *names: {k: row[k] for k in names if row.get(k) is not None}
    return {"schema": SCHEMA, "naam": t["naam"], "cheez": str(t.get("cheez") or "cheez"), "kadam": kadam,
            "lakshan": [keep(f, "id", "naam", "poochho", "maan") for f in t["lakshan"]],
            "samooh": [dict(keep(g, "id", "naam", "misaal"), hai={f: list(ph.cell(t, g["id"], f)) for f in g["hai"] if ph.cell(t, g["id"], f)}, tasveer=(tasveer or {}).get(g["id"]) or "") for g in t["samooh"]]}


def bina_tasveer(t: dict, points: dict | None = None) -> tuple:
    """({the table, the pictures to be ordered, the game's steps}, problems): all that can be made and proved before a picture is drawn. ``points``: {a
    teaching point: its lines}; a kind's ``srot`` is a point, "<point> line <n>", or "kitab: <where>" (read against the book by a person)."""
    found = problems(t)
    found += [f"samooh {g['id']}: roop: how one of them looks, in English" for g in t.get("samooh") or [] if not str(g.get("roop") or "").strip()]
    if not found and points is not None:
        lines = {pid: " ".join(rows) for pid, rows in points.items()}
        lines.update({f"{pid} line {n}": row for pid, rows in points.items() for n, row in enumerate(rows, 1)})
        kitab = lambda g: any(str(x).lower().startswith("kitab:") for x in ([g["srot"]] if isinstance(g["srot"], str) else g["srot"]))
        found += ph.srot_jaanch(dict(t, samooh=[g for g in t["samooh"] if not kitab(g)]), lines)
        found += [f"gawaah {i}: srot: no such place: {w['srot']}" for i, w in enumerate(t.get("gawaah") or [], 1) if not str(w["srot"]).lower().startswith("kitab:") and w["srot"] not in lines]
    if found:
        return None, found
    return {"schema": ph.SCHEMA, "point": str(t.get("point") or ""), "naam": t["naam"], "parchi": t, "hukm": hukm(t), "kadam": banao(t)["kadam"]}, []


def hukm(t: dict) -> list:
    """The orders for the kinds' pictures, four to a picture (``tools/grid_split`` parts them): [{"kaun": [kinds], "hukm": the order}]. ``roop``
    is each kind's one specimen in English. Every quarter is seen alike, or the picture itself would tell which is which kind of thing."""
    rows, out = [g for g in t["samooh"] if str(g.get("roop") or "").strip()], []
    where = ("TOP LEFT", "TOP RIGHT", "BOTTOM LEFT", "BOTTOM RIGHT")
    for i in range(0, len(rows), 4):
        four = rows[i:i + 4]
        lines = [f"- {where[j]}: {four[j]['roop'].strip()}" if j < len(four) else f"- {where[j]}: the same plain ground, empty" for j in range(4)]
        out.append({"kaun": [g["id"] for g in four], "hukm": "\n".join(["One picture, 16:9, divided exactly into four equal quarters by one thin white line across the middle and one down the middle. A real photograph in each quarter:", *lines,
                    "Each quarter: one thing alone, whole, large, in the middle, close enough that its own marks are clearly seen, true in shape, colour and number of parts; the same soft daylight and the same plain pale ground in all four.",
                    "DO NOT paint: letters, numbers, labels, arrows, frames, hands or people."])})
    return out


def chauthai(point) -> int:
    """Which quarter of a picture this point (percent) lies in: 0 top left, 1 top right, 2 bottom left, 3 bottom right."""
    return (1 if point[0] > 50 else 0) + (2 if point[1] > 50 else 0)


def tasveer_jaanch(t: dict, order: dict, at: dict) -> list:
    """Does each quarter show its own kind? ``at``: {a kind's name: where a look at the picture found it}. What is said goes to the picture maker as it is."""
    names, where = [ph.samooh(t)[k] for k in order["kaun"]], ("top left", "top right", "bottom left", "bottom right")
    return [f"the {where[i]} quarter does not show {g['roop'].strip()}" for i, g in enumerate(names) if not at.get(g["naam"]) or chauthai(at[g["naam"]]) != i]


def page(khel: list, tasveeren: dict, out: Path, kicker: str = "") -> dict:
    """The playable page; ``tasveeren``: {picture id: a data: address}."""
    html = aksar.bharo((KHEL / "khel_duniya.html").read_text(encoding="utf-8"))
    need = {g["tasveer"] for k in khel for g in k["samooh"] if g["tasveer"]}
    fill = {"/*__ENGINE__*/": (KHEL / "pehchaan.css.js").read_text(encoding="utf-8"), "/*__JS__*/": (KHEL / "pehchaan_khel.js").read_text(encoding="utf-8"),
            "/*__PACK__*/null": json.dumps({"khel": khel, "tasveer": {k: tasveeren[k] for k in need}, "kicker": kicker}, ensure_ascii=False).replace("</", "<\\/")}
    for mark, said in fill.items():
        if html.count(mark) != 1:
            raise KhelError(f"the page has no place {mark}")
        html = html.replace(mark, said)
    Path(out).write_text(html, encoding="utf-8")
    return {"kadam": [k["kism"] for g in khel for k in g["kadam"]], "size": len(html)}
