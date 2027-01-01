"""Kahe: a card says itself which words of a line change it, and code makes the line's picture from them (1 January 2027, works 6 and 7 of docs/roadmap/MISSION.md).

The measuring cards (a graph, a number line, a board) are read by code that knows each of them. A subject has many more: an orbital, the boxes of a subshell, a
ladder of energies, an arrow on a plane. To teach the reader each would be code for every card. Here the card brings its own words: its ``kahe`` is a list of

    {"shabd": a pattern, "bolo": how the writer may say it, "maan": {a property: its new value}, "pehle": {what is set at once before}, "table": {a word: its number}, "doosre": n, "rang": {a colour: nanometres}}

A value is a number or a sum in the cards' small language over the card's own numbers, with ``m1``, ``m2`` for what the pattern caught (a number, or a word's number in
``table``) and, where the rule needs other things of the same kind (``doosre``), ``d_`` and ``e_`` before theirs: "A aur B ka jod" finds A and B by their names. ``ugta`` names
the number that grows from nothing when the thing is first seen; ``shuru`` how it stands before a line has changed it; ``kad`` how wide and high it stands. This code names no card and no subject. No AI is asked."""
from __future__ import annotations

import re

from . import vastu

NEECHE = str.maketrans({"ₓ": "x", "₀": "0", "₁": "1", "₂": "2", "₃": "3", "₄": "4", "₅": "5", "₆": "6", "²": "2", "³": "3", "_": "", "−": "-", "–": "-", "’": "'"})
GAYA = ("mitna", "hatna", "chhupna")
CHAMAK = ("chamakna", "bas dikhana")
CHAUDA, UNCHA, GAP = 94.0, 45.0, 5.0      # the room of the picture for them, in the world's own unit, and what stands between two


def saada(text) -> str:
    """A phrase with its small letters on the line: "2pₓ" is "2px", "−" is "-"."""
    return str(text or "").translate(NEECHE).lower()


def apna(things: list) -> bool:
    """Whether every thing of this world brings its own words (its card has ``kahe``)."""
    cards = vastu.cards()
    return bool(things) and all("kahe" in (cards.get(str(x.get("card") or "")) or {}) for x in things)


def _env(card: dict, maan: dict) -> dict:
    """The card's own numbers, and how long each of its words is ("t1_l")."""
    props = {**vastu.defaults(card), **maan}
    return {**props, **{f"{k}_l": float(len(str(props[k]))) for k, spec in card["maan"].items() if spec.get("type") == "text"}, "pi": 3.141592653589793}


def padho(card: dict, maan: dict, text: str, doosre=()) -> dict:
    """What a phrase asks of a card that stands as ``maan``: {"pehle": {...}, "maan": {...}}, both empty when it knows none of the words. ``doosre``: the numbers of the other things that the phrase names."""
    out: dict = {"pehle": {}, "maan": {}}
    text = saada(text)
    for rule in card.get("kahe") or []:
        m = re.search(rule["shabd"], text, re.I)
        if not m or len(doosre) < int(rule.get("doosre") or 0):
            continue
        env = _env(card, maan)
        for i, g in enumerate(m.groups(), 1):
            g = str(g or "").replace(" ", "")
            table = {saada(k): float(v) for k, v in (rule.get("table") or {}).items()}
            env[f"m{i}"] = table[g] if g in table else float(g) if re.fullmatch(r"[+-]?\d+(?:\.\d+)?", g) else 0.0
        for letter, other in zip("de", doosre):
            env.update({f"{letter}_{k}": v for k, v in other.items() if isinstance(v, (int, float))})
        for key in ("pehle", "maan"):
            for k, v in (rule.get(key) or {}).items():
                if k not in out[key] or key == "maan":
                    got = float(v) if isinstance(v, (int, float)) else vastu.value(str(v), env)
                    lo, hi = (card["maan"].get(k) or {}).get("min"), (card["maan"].get(k) or {}).get("max")
                    out[key].setdefault(k, round(max(got if lo is None else lo, min(got if hi is None else hi, got)), 6))
        for k, v in (rule.get("rang") or {}).items():    # a colour that comes of a number: that of light of so many nanometres
            from .ghatna_kahani import rang_nm
            nm = vastu.value(str(v), {**env, **out["pehle"], **out["maan"]})
            out["pehle"][k] = "#%02x%02x%02x" % tuple(round(c) for c in rang_nm(max(380.0, min(750.0, nm)))) if 380 <= nm <= 750 else "white"
        if not rule.get("aur"):                          # a rule that leaves room for others ("aur") lets the next ones read on
            break
    return out


def _naamit(text: str, things: list, khud: str) -> list:
    """The other things of the same card that a phrase names, in the order it names them."""
    low, found = saada(text), []
    me = next(x for x in things if x["naam"] == khud)
    for x in things:
        if x is me or x["card"] != me["card"]:
            continue
        names = {saada(x["naam"]), saada((x.get("maan") or {}).get("naam"))} - {""}
        at = [m.start() for n in names for m in re.finditer(rf"(?<![\w]){re.escape(n)}(?![\w])", low)]
        if at:
            found.append((min(at), x["naam"]))
    return [n for _, n in sorted(found)]


def _bithao(things: list, states: list) -> None:
    """Gives each thing that stands by itself its place and size: in one row, or in two when they are many; and a scale that others stand on is made wide enough for all they do. ``states``: how the world stands after each change, each
    {name: its numbers}."""
    cards = vastu.cards()
    roots = [x for x in things if not x.get("par")]
    for r in roots:                                      # the scale under them: whatever goes past its ends makes it longer, in whole steps
        card, kids = cards[r["card"]], [x for x in things if x.get("par") == r["naam"]]
        if not kids or not {"x_se", "x_tak", "y_se", "y_tak"} <= set(card["maan"]):
            continue
        base = dict(vastu.defaults(card), **(r.get("maan") or {}))
        on = vastu.naksha(card, base)
        per, flat = on["X"](1) - on["X"](0), on["Y"](1) - on["Y"](0)
        xs, ys = [], []
        for state in states:
            for k in kids:
                props = dict(vastu.defaults(cards[k["card"]]), **state[k["naam"]])
                if props.get("dikhe", 1) > 0.5:
                    for place in (cards[k["card"]].get("jagah") or {}):
                        x, y = vastu.where(cards[k["card"]], props, place, on)
                        xs.append((x - on["X"](0)) / per)
                        ys.append((y - on["Y"](0)) / flat)
        if xs:
            given, step = r.get("maan") or {}, max(1.0, round(max(max(xs) - min(xs), max(ys) - min(ys)) / 14))
            whole = lambda v, up: (-(-v // step) if up else v // step) * step
            lo_x, hi_x, lo_y, hi_y = whole(min(0, *xs) - 0.6 * step, False), whole(max(0, *xs) + 0.6 * step, True), whole(min(0, *ys) - 0.6 * step, False), whole(max(0, *ys) + 0.6 * step, True)
            r["maan"] = {**given, "x_se": lo_x, "x_tak": hi_x, "y_se": lo_y, "y_tak": hi_y, **({"kadam": step} if "kadam" in card["maan"] else {})}
            if "ek" in card["maan"]:
                r["maan"]["ek"] = round(min((CHAUDA - 12) / (hi_x - lo_x), (UNCHA - 6) / (hi_y - lo_y)), 4)
    size = {}
    for r in roots:
        m = dict(vastu.defaults(cards[r["card"]]), **(r.get("maan") or {}))
        kad = cards[r["card"]].get("kad") or [-20, -20, 20, 20]
        size[r["naam"]] = [vastu.value(str(v), vastu.env_of(cards[r["card"]], m)) for v in kad]
    rows = [roots] if len(roots) <= 3 and sum(s[2] - s[0] for s in size.values()) <= 1.7 * CHAUDA else [roots[:(len(roots) + 1) // 2], roots[(len(roots) + 1) // 2:]]
    high = [max(size[r["naam"]][3] - size[r["naam"]][1] for r in row) for row in rows if row]
    wide = [sum(size[r["naam"]][2] - size[r["naam"]][0] for r in row) + GAP * (len(row) - 1) for row in rows if row]
    k = min(1.5, CHAUDA / max(wide), (UNCHA - GAP * (len(high) - 1)) / sum(high))
    top = 2.5 + (UNCHA - (sum(high) * k + GAP * (len(high) - 1))) / 2
    for row, h, w in zip([r for r in rows if r], high, wide):
        left = 50 - k * w / 2
        for r in row:
            a, b, c, d = size[r["naam"]]
            r["x"], r["y"] = round(left - a * k, 2), round((top + (h - (d - b)) / 2 * k - b * k) * 100 / vastu.HIGH, 2)
            if abs(k - 1) > 0.02:
                r["maan"] = {**(r.get("maan") or {}), "size": round(k, 3)}
            left += (c - a + GAP) * k
        top += h * k + GAP


def ek_duniya(naam: str, things: list, rows: list) -> dict:
    """One world of such things: {"vastu", "n": {line: entries}, "baaki": {line: [why]}}, as ``soch_karo.ek_duniya`` gives a measuring one. What no line has spoken of yet is not there."""
    from . import soch_karo
    cards = vastu.cards()
    things = [{k: (dict(v) if isinstance(v, dict) else v) for k, v in x.items() if k in ("naam", "card", "par", "maan")} for x in things]
    for x in things:
        card = cards[x["card"]]
        x["maan"] = {k: v for k, v in (x.get("maan") or {}).items() if k in card["maan"]}
        for k, v in (card.get("shuru") or {}).items():   # how it begins, by its own numbers: the whole of its line is seen
            x["maan"].setdefault(k, vastu.value(str(v), _env(card, x["maan"])))
    now = {x["naam"]: dict(x["maan"]) for x in things}
    names = {saada(x["naam"]): x["naam"] for x in things}
    names.update({saada(x["maan"].get("naam")): x["naam"] for x in things if x["maan"].get("naam") and saada(x["maan"]["naam"]) not in names})
    shown, out, baaki, states = set(), {}, {}, [{k: dict(v, dikhe=0) for k, v in now.items()}]

    def put(mine: list, which: str, maan: dict, word: str, jhat: bool = False) -> None:
        now[which].update(maan)
        states.append({k: dict(v, dikhe=1 if k in shown else 0) for k, v in now.items()})
        mine.append({"badlo": which, "maan": maan, "shabd": word, **({"jhat": 1} if jhat else {})})
    lit: list = []
    for r in rows:
        n, mine, why = int(r["n"]), [], []
        for k in lit:
            mine.append({"badlo": k, "maan": {"roshan": 0}, "shabd": ""})
            now[k]["roshan"] = 0
        lit = []
        for p in r.get("pal") or []:
            word, kriya = str(p.get("shabd") or ""), str(p.get("kriya") or "")
            which = names.get(saada(p.get("cheez")))
            if not which:
                why.append(f"'{word}': {p.get('cheez')} is not among this world's things")
                continue
            card = cards[next(x["card"] for x in things if x["naam"] == which)]
            if kriya in GAYA:
                shown.discard(which)
                put(mine, which, {"dikhe": 0}, word)
                continue
            tak, dikhe = str(p.get("tak") or ""), str(p.get("dikhe") or "")
            read = lambda text: padho(card, now[which], text, [dict(vastu.defaults(cards[x["card"]]), **now[x["naam"]]) for o in _naamit(text, things, which)[:2] for x in things if x["naam"] == o]) if text.strip() else {"pehle": {}, "maan": {}}
            if p.get("se"):
                start = read(str(p["se"]))
                if start["maan"]:
                    put(mine, which, {**start["pehle"], **start["maan"]}, word, True)
            got = read(tak)
            got = got if got["maan"] else read(dikhe)
            fresh = which not in shown
            if fresh:
                up = next(x.get("par") for x in things if x["naam"] == which)
                for k in (up, which):
                    if k and k not in shown:
                        shown.add(k)
                        grow = card.get("ugta") if k == which else None
                        if grow and not got["maan"].get(grow):
                            got["maan"][grow] = now[which].get(grow, card["maan"][grow]["default"])
                        put(mine, k, {"dikhe": 1, **({**got["pehle"], **{g: v for g, v in got["maan"].items() if g != grow and (grow or not (card["maan"].get(g) or {}).get("dheere"))}, **({grow: 0} if grow else {})} if k == which else {})}, word, k == which and bool(grow))
                got = {"pehle": {}, "maan": got["maan"]}
            change = {k: v for k, v in got["maan"].items() if now[which].get(k, card["maan"][k]["default"]) != v or got["pehle"]}
            if got["pehle"] and change:
                put(mine, which, got["pehle"], word, True)
            if change:
                put(mine, which, change, word)
            elif not fresh:
                if "roshan" in card["maan"]:
                    put(mine, which, {"roshan": 1}, word)
                    lit.append(which)
                else:
                    mine.append({"chamke": which, "shabd": word})
                if tak.strip() and not got["maan"] and kriya not in CHAMAK:
                    why.append(f"'{word}': {which} does not know how to go to {tak!r} (it knows: {bolo(card)})")
            big, label = soch_karo.BIG.search(dikhe), soch_karo.LABEL.search(dikhe)
            if big:
                mine.append({"bada": big.group(1).strip()[:soch_karo.BADA], "shabd": word})
            elif label and saada(label.group(1)).strip() not in (saada(now[which].get("naam")), saada(which)):      # its own name stands by it already
                mine.append({"likho": label.group(1).strip(), "par": which, "shabd": word})
        if mine:
            out[str(n)] = mine
        if why or not mine:
            baaki[n] = why or ["nothing happens on the screen"]
    _bithao(things, states)
    for x in things:
        x["maan"] = {**x["maan"], "dikhe": 0}
    first = {str(r["n"]): r for r in rows}
    return {"vastu": {"tasveer": "neela", "cheezein": things}, "n": {k: v for k, v in out.items() if k in first}, "baaki": baaki}


def bolo(card: dict) -> str:
    """How a line may speak to this card, in the card's own words."""
    return "; ".join(str(r["bolo"]) for r in card.get("kahe") or [] if r.get("bolo")) or "nothing but to be seen"


def card_problems(card: dict) -> list:
    """What is wrong in a card's words: each rule's pattern reads its own example, sets only what the card has, and its sums can be worked out."""
    out = []
    base = vastu.defaults(card)
    for r in card.get("kahe") or []:
        if set(r) - {"shabd", "bolo", "maan", "pehle", "table", "doosre", "aur", "rang"} or not r.get("maan") or not r.get("bolo"):
            out.append(f"kahe: a rule has shabd, bolo and maan: {str(r)[:80]}")
            continue
        unknown = [k for k in {**(r.get("pehle") or {}), **r["maan"]} if k not in card["maan"]]
        if unknown:
            out.append(f"kahe: {r['bolo']}: the card has no {', '.join(unknown)}")
            continue
        try:
            said = re.search(r["shabd"], saada(r["bolo"].split(" (")[0]), re.I)
            others = [dict(base)] * int(r.get("doosre") or 0)
            if not said:
                out.append(f"kahe: its own example {r['bolo']!r} is not read by {r['shabd']!r}")
            elif not padho(dict(card, kahe=[r]), base, r["bolo"].split(" (")[0], others)["maan"]:
                out.append(f"kahe: {r['bolo']}: nothing comes of it")
        except (vastu.VastuError, re.error, ValueError) as exc:
            out.append(f"kahe: {r['bolo']}: {exc}")
    if card.get("ugta") and card["ugta"] not in card["maan"]:
        out.append(f"ugta: the card has no {card['ugta']}")
    return out
