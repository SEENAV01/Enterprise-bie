"""Dhaara: one checked model of what changes a little at every moment (27 December 2026).

BIE had two models of what happens: ``saancha`` (steps over counted things) and ``gati`` (a thing that moves). Neither can say
how warm the tea is after three minutes, when a reaction seems to stop, why air does not rush upwards though the pressure
below is greater, or which valve of the heart is open now. A dhaara holds that kind of process once, as data:

- ``khaane``: every quantity by its id: a stock that fills and empties (``shuru``), a fixed number (``fix``) or a reading
  worked out from the others (``expr``: prefix lists, ["-", "tea", "room"]). Each says its unit, what kind of measure it is
  (``naap``) and FROM WHERE it is measured (``kahan_se``), and whether its number is the book's, set or chosen (``srot``);
  A stock of ions also says its ``charge`` and its ``jagah`` (where it is): a place has as much plus as minus when the run begins, or
  ``charge_farq`` says why not (a resting nerve's skin);
- ``dhaara``: every flow, from some stocks to others, by one of five laws: ``sthir`` k, ``maatra`` k A, ``antar`` k (A - B),
  ``guna`` k A B, ``sangat`` k A / (A + H); and the condition that opens it (``darwaza``), so a valve obeys pressure, not a clock;
- ``bachat``: what is never lost; ``nateeja``: what must be true at the start, the end or all along; ``agar``: what if;
- ``gawaah``: a reading the source itself gives, {"kya": "pan", "t": 120, "kitna": 86, "srot": "Example 10.8"}: the witness of a rate.

From that data code answers what a film, a graph, a game and the notes ask (``nikalo``): how much at a moment, how fast it
changes, when it reaches a value, when two are equal, how much flowed between two moments, when a gate opened. ``jaanch``
says every way the model cannot be true, with no answer written anywhere. Two of its checks carry most of the weight:

- what drives a flow is moved by that flow: a difference shrinks as it is used up, a reaction uses what it runs on. A flow
  tied to the wrong vessel breaks this (59 of 59 such faults that all other checks had passed, on eight models);
- a number that rests on a chosen one is never written on the learner's screen (``likh_sakte``): the shape of the curve is
  shown, the number is not.

The form and the first engine came from the fifth task of another AI (GPT-6.3 Astra), read, run and checked by Claude; this is
BIE's own version of it. Nothing here knows a subject: a store's goods and a bank's money flow by the same five laws. No AI is
asked.
"""
from __future__ import annotations

import json
import re
from collections import Counter
from copy import deepcopy
from math import cos, exp, isfinite, log, pi
from pathlib import Path

HERE = Path(__file__).resolve().parent / "dhaara_namune"
SCHEMA = "bie.dhaara/1"
NIYAM = {"sthir": 0, "maatra": 1, "antar": 2, "guna": 2, "sangat": 2}        # law: how many quantities it runs on
NAAP = ("zero", "absolute", "gauge", "level", "delta", "clock", "ratio", "signed", "factor", "index")
SROT = ("kitab", "set", "chuna", "ikai", "derived")       # ikai: a unit changed into another (1000 mL in a litre), nobody's choice
ARITY = {"log": 1, "exp": 1, "pulse": 4}
ULTA = {">": "<=", "<": ">=", ">=": "<", "<=": ">"}
MAX_STEPS = 40000
CHHOTA = 1e-8


class Galat(ValueError):
    """The model cannot run, and why."""


# ---- units and sums --------------------------------------------------------------------------------------------
def ikai(text: str) -> dict:
    """"mL.s^-1" is {"mL": 1, "s": -1}; "1" is {}."""
    out = Counter()
    for part in str(text or "").split("."):
        if part == "1":
            continue
        found = re.fullmatch(r"([A-Za-z%]+)(?:\^(-?\d+))?", part)
        if not found:
            raise Galat(f"unit {text!r} is not written as mL.s^-1")
        out[found.group(1)] += int(found.group(2) or 1)
    return {k: n for k, n in out.items() if n}


def _guna(a: dict, b: dict, power: int = 1) -> dict:
    out = Counter(a)
    for k, n in b.items():
        out[k] += power * n
    return {k: n for k, n in out.items() if n}


def _likho(unit: dict) -> str:
    return ".".join(k + (f"^{n}" if n != 1 else "") for k, n in sorted(unit.items())) or "1"


def _ikai_of(x, units: dict) -> dict:
    """The unit an expression comes to; Galat when unlike units are added or a log is taken of a quantity."""
    if isinstance(x, str):
        if x not in units:
            raise Galat(f"{x!r} is not a quantity of this model (or is used before it is written)")
        return units[x]
    if isinstance(x, (int, float)) and not isinstance(x, bool):
        return {}
    if not isinstance(x, list) or not x or len(x) - 1 != ARITY.get(x[0], 2):
        raise Galat(f"{x!r} is not an expression")
    op, sides = x[0], [_ikai_of(a, units) for a in x[1:]]
    if op in ("+", "-", "min", "max"):
        if sides[0] != sides[1]:
            raise Galat(f"{op} of unlike units: {_likho(sides[0])} and {_likho(sides[1])}")
        return sides[0]
    if op in ("*", "/"):
        return _guna(sides[0], sides[1], -1 if op == "/" else 1)
    if op in ("log", "exp"):
        if sides[0]:
            raise Galat(f"{op} of a quantity with a unit ({_likho(sides[0])})")
        return {}
    if op == "pulse":
        if any(s != {"s": 1} for s in sides):
            raise Galat("pulse takes four times in s")
        return {}
    raise Galat(f"{op!r} is not + - * / min max log exp pulse")


def _nikaal(x, z: dict) -> float:
    if isinstance(x, str):
        return z[x]
    if isinstance(x, (int, float)):
        return x
    a = [_nikaal(i, z) for i in x[1:]]
    if x[0] == "+":
        return a[0] + a[1]
    if x[0] == "-":
        return a[0] - a[1]
    if x[0] == "*":
        return a[0] * a[1]
    if x[0] == "/":
        return a[0] / a[1]
    if x[0] == "log":
        return log(a[0])
    if x[0] == "exp":
        return exp(a[0])
    if x[0] in ("min", "max"):
        return (min if x[0] == "min" else max)(a)
    phase = (a[0] - a[2]) % a[1]                                    # a pulse: one smooth beat of a period
    return 0.5 * (1 - cos(2 * pi * phase / a[3])) if phase < a[3] else 0.0


def _dar(flow: dict):
    """The flow's rate as an expression: its law over what it runs on."""
    a, k, law = flow.get("x") or [], flow.get("k"), flow.get("niyam")
    if law not in NIYAM or len(a) != NIYAM[law]:
        raise Galat(f"niyam {law!r} with {len(a)} quantities")
    if law == "sthir":
        return k
    if law == "maatra":
        return ["*", k, a[0]]
    if law == "sangat":
        return ["*", k, ["/", a[0], ["+", a[0], a[1]]]]
    return ["*", k, ["-" if law == "antar" else "*", *a]]


def _khula(gate, z: dict) -> bool:
    if not gate:
        return True
    a, b = _nikaal(gate[0], z), _nikaal(gate[2], z)
    return {">": a > b, "<": a < b, ">=": a >= b, "<=": a <= b}[gate[1]]


def _jad(x, khaane: dict) -> set:
    """The stocks an expression rests on, through every reading between."""
    if isinstance(x, list):
        return set().union(*(_jad(a, khaane) for a in x[1:]))
    row = khaane.get(x) if isinstance(x, str) else None
    if not row:
        return set()
    return {x} if "shuru" in row else _jad(row["expr"], khaane) if "expr" in row else set()


# ---- is it true? -----------------------------------------------------------------------------------------------
def _dhancha(model: dict) -> tuple:
    """(problems, units): the form, the units, what is kept, before anything runs."""
    out, units = [], {"t": {"s": 1}}
    khaane, dhaara = model.get("khaane") or {}, model.get("dhaara") or {}
    if model.get("schema") != SCHEMA:
        out.append(f"schema: {SCHEMA}")
    if not (isinstance(model.get("dt"), (int, float)) and model["dt"] > 0 and isinstance(model.get("steps"), int)
            and 1 <= model["steps"] <= MAX_STEPS):
        out.append(f"dt (seconds, above 0) and steps (1 to {MAX_STEPS})")
    if not khaane or not dhaara:
        out.append("khaane and dhaara: at least one of each")
    for name, row in khaane.items():
        try:
            if name in units:
                raise Galat("the name is taken")
            if sum(k in row for k in ("shuru", "fix", "expr")) != 1:
                raise Galat("one of shuru (a stock), fix (a number), expr (worked out)")
            unit = ikai(row.get("unit"))
            kind, sep, whence = str(row.get("kahan_se") or "").partition("|")
            if row.get("naap") not in NAAP or kind != row.get("naap") or not sep or not whence.strip():
                raise Galat("kahan_se: from where it is measured, as \"<naap>|<from where>\", naap one of " + ", ".join(NAAP))
            if row.get("srot") not in SROT or not str(row.get("why") or "").strip():
                raise Galat("srot (" + ", ".join(SROT) + ") and why")
            if "expr" in row:
                got = _ikai_of(row["expr"], units)
                if got != unit:
                    raise Galat(f"its sum comes to {_likho(got)}, not {_likho(unit)}")
            elif isinstance(row.get("shuru"), str):
                if "fix" not in (khaane.get(row["shuru"]) or {}) or units.get(row["shuru"]) != unit:
                    raise Galat(f"shuru {row['shuru']!r}: a fixed number of the same unit, written before it")
            elif not isfinite(row.get("fix", row.get("shuru"))):
                raise Galat("not a number")
            units[name] = unit
        except (Galat, TypeError) as exc:
            out.append(f"khaana {name}: {exc}")
    for name, flow in dhaara.items():
        try:
            se, tak = flow.get("se") or {}, flow.get("tak") or {}
            if name in units:
                raise Galat("the name is taken")
            if not se or not tak or set(se) & set(tak):
                raise Galat("se and tak: from which stocks, to which others")
            if flow.get("k") not in units:
                raise Galat(f"k {flow.get('k')!r} is not a quantity of this model")
            if not str(flow.get("srot") or "").strip():
                raise Galat("srot: where this law comes from")
            unit = ikai(flow.get("unit"))
            got = _ikai_of(_dar(flow), units)
            if got != unit:
                raise Galat(f"its law comes to {_likho(got)}, not {_likho(unit)}")
            for stock, many in {**se, **tak}.items():
                if "shuru" not in (khaane.get(stock) or {}) or not many > 0:
                    raise Galat(f"{stock}: not a stock, or not a count above 0")
                if units.get(stock) != _guna(unit, {"s": 1}):
                    raise Galat(f"{stock} is in {_likho(units.get(stock) or {})}; in a second {_likho(_guna(unit, {'s': 1}))} flows")
            gate = flow.get("darwaza")
            if gate and (len(gate) != 3 or gate[1] not in ULTA or _ikai_of(gate[0], units) != _ikai_of(gate[2], units)):
                raise Galat("darwaza: [a, > < >= or <=, b] of one unit")
            units[name] = unit
        except (Galat, TypeError) as exc:
            out.append(f"dhaara {name}: {exc}")
    if out:
        return out, units
    kept = model.get("bachat") or []
    for i, ledger in enumerate(kept, 1):
        if any("shuru" not in (khaane.get(s) or {}) for s in ledger) or len({_likho(units[s]) for s in ledger if s in units}) != 1:
            out.append(f"bachat {i}: stocks of one unit")
            continue
        for name, flow in dhaara.items():
            net = sum(ledger.get(s, 0) * n for s, n in flow["tak"].items()) - sum(ledger.get(s, 0) * n for s, n in flow["se"].items())
            if abs(net) > 1e-10:
                out.append(f"bachat {i}: {name} makes {net:+g} of it from nothing")
    loose = [s for s, r in khaane.items() if "shuru" in r and not any(s in ledger for ledger in kept) and s not in (model.get("open") or [])]
    if loose:
        out.append(f"in no bachat and not open: {', '.join(loose)}")
    for i, row in enumerate(model.get("nateeja") or [], 1):
        try:
            when, a, op, b, tol = row
            if when not in ("start", "end", "all", "some") or op not in ("~", *ULTA) or tol < 0 or _ikai_of(a, units) != _ikai_of(b, units):
                raise Galat("[start, end, all or some; a; ~ > < >= <=; b; how near], a and b of one unit")
        except (Galat, TypeError, ValueError) as exc:
            out.append(f"nateeja {i}: {exc}")
    for i, row in enumerate(model.get("gawaah") or [], 1):
        try:
            if row.get("kya") not in khaane or not 0 <= float(row["t"]) <= model["dt"] * model["steps"] or not isfinite(float(row["kitna"])) or not str(row.get("srot") or "").strip():
                raise Galat("{\"kya\": a quantity, \"t\": a moment of the run in s, \"kitna\": what the source reads there, \"srot\": where, \"paas\": how near, a share (0.05)}")
        except (AttributeError, KeyError, TypeError, ValueError) as exc:
            out.append(f"gawaah {i}: {exc}")
    if not model.get("nateeja"):
        out.append("nateeja: what must be true when it has run (a model that promises nothing cannot be caught)")
    return out, units


def apna_farq(model: dict) -> list:
    """What drives a flow is moved by that flow. A difference that pushes a flow must feel both the stock it draws from and the
    one it fills (unless one side is a fixed reservoir), and must shrink by it; a law that runs on a stock must use that stock."""
    out, khaane, dhaara = [], model["khaane"], model["dhaara"]
    fixed = {k: r["fix"] for k, r in khaane.items() if "fix" in r}
    start = {k: _nikaal(r["shuru"], fixed) for k, r in khaane.items() if "shuru" in r}
    read = set().union(*(_jad(a, khaane) for f in dhaara.values() for a in f.get("x") or []))

    def farq(pair, stocks, t):
        z = {**fixed, **stocks, "t": t}
        for k, r in khaane.items():
            if "expr" in r:
                z[k] = _nikaal(r["expr"], z)
        return _nikaal(pair[0], z) - _nikaal(pair[1], z)
    for name, flow in dhaara.items():
        x, se, tak = flow.get("x") or [], flow["se"], flow["tak"]
        if flow["niyam"] != "antar":
            for a in x:
                roots = _jad(a, khaane)
                if roots and not roots & set(se):
                    out.append(f"dhaara {name}: it runs on {a}, but uses up {', '.join(se)}")
            continue
        roots = _jad(x[0], khaane) | _jad(x[1], khaane)
        if not roots:
            continue
        for stock in sorted((set(se) | set(tak)) & read - roots):
            out.append(f"dhaara {name}: it moves {stock}, but the difference that drives it does not feel that")
        small, grows = 1e-4 * max(1e-9, *(abs(v) for v in start.values())), []
        for t in (0.0, 0.3 * model["dt"] * model["steps"]):
            moved = dict(start)
            for stock, many in tak.items():
                moved[stock] += many * small
            for stock, many in se.items():
                moved[stock] -= many * small
            try:
                grows.append(farq(x, moved, t) - farq(x, start, t) > 1e-12)
            except (ZeroDivisionError, ValueError):
                grows.append(False)
        if all(grows):
            out.append(f"dhaara {name}: the more it flows, the greater the difference that drives it; se and tak look turned round")
    return out


ION = re.compile(r"(?<![A-Za-z])(?:[A-Z][a-z]?[₀-₉]*)+[²³⁴]?[⁺⁻]")


def charge(model: dict) -> list:
    """Is there as much plus as minus in every place when the run begins? A sum that is wrong at the start stays wrong in a steady way, and
    everything that asks "is it kept?" passes it: a kidney's tube with Na⁺ and nowhere its Cl⁻ ran for a whole world (another AI's twelfth
    task, 28 December 2026: 6 of its 68 silent faults were of this kind)."""
    out, khaane, there, big = [], model.get("khaane") or {}, Counter(), Counter()
    fixed = {k: r["fix"] for k, r in khaane.items() if "fix" in r}
    for name, row in khaane.items():
        if "shuru" not in row:
            continue
        q, where = row.get("charge"), str(row.get("jagah") or "").strip()
        if q is None:
            ion = ION.search(f"{row.get('naam') or ''} {row.get('why') or ''}")
            if ion:
                out.append(f"khaana {name}: it is of {ion.group(0)}, an ion: say its charge (a whole number, plus or minus) and its jagah")
            continue
        if isinstance(q, bool) or not isinstance(q, int) or not where:
            out.append(f"khaana {name}: charge is a whole number, plus or minus, and jagah the place it is in")
            continue
        held = q * _nikaal(row["shuru"], fixed)
        there[where] += held
        big[where] += abs(held)
    told = model.get("charge_farq") or {}
    for where, total in there.items():
        off = big[where] and abs(total) > 1e-6 * big[where]
        if off and not str(told.get(where) or "").strip():
            out.append(f"charge: {where} begins with {total:+.4g} more than its opposite: write the partner ions, or say in charge_farq why this place is charged")
        if where in told and not off:
            out.append(f"charge_farq: {where} is not charged at the start")
    return out + [f"charge_farq: {w} is no jagah of this model" for w in told if w not in there]


def jaanch(model: dict) -> list:
    """Every way this model cannot be true. Empty is not a proof that it is: a number copied wrongly from the book, or a
    measure whose zero was written wrongly in both places, still passes; those are read against the source."""
    out, _ = _dhancha(model)
    if out:
        return out
    out = apna_farq(model) + charge(model)
    try:
        run, half = chalao(model, jaancho=False), chalao(model, baarik=2, jaancho=False)
    except (Galat, ZeroDivisionError, OverflowError) as exc:
        return out + [f"it does not run: {exc}"]
    out += [f"nateeja {i + 1} is not so: {model['nateeja'][i]}" for i in run.toota]
    for row in model.get("gawaah") or []:
        got, want = run.par(row["kya"], row["t"]), float(row["kitna"])
        if abs(got - want) > float(row.get("paas") or 0.05) * abs(want) + 1e-9:
            out.append(f"{row['srot']}: {row['kya']} is {want:g} at t = {float(row['t']):g} s, this model comes to {got:.4g}")
    never = [n for n, log_ in run.palat.items() if not any(state for _, state in log_)]
    if never:
        out.append(f"never open in the whole run: {', '.join(never)}")
    for k, r in model["khaane"].items():
        if "shuru" in r:
            top = max(abs(z[k]) for z, _, _ in run.pal) or 1.0
            gap = max(abs(run.pal[i][0][k] - half.pal[2 * i][0][k]) for i in range(len(run.pal)))
            if gap > 0.005 * top:
                out.append(f"dt is too coarse: {k} moves {100 * gap / top:.1f} % when the step is halved")
    return out


def bina_gawaah(model: dict) -> list:
    """The rates nobody would miss: were they ten times what is written, or a tenth of it, every check here would still pass. A
    wrong law shows itself, a wrong speed does not (12 of 16 passed, 28 December 2026; in another AI's nine worlds a cup cooled
    four times as fast as the book's own pan, and nothing spoke). A rate BIE chose is left out: its numbers are never written
    (``likh_sakte``). The cure is a ``gawaah``."""
    out = []
    for name, flow in model["dhaara"].items():
        row = model["khaane"][flow["k"]]
        if not likh_sakte(model, {"kitna": flow["k"], "t": 0}):
            continue
        for many, said in ((10, "ten times"), (0.1, "a tenth of")):
            bad = deepcopy(model)
            bad["khaane"][flow["k"]]["fix" if "fix" in row else "expr"] = row["fix"] * many if "fix" in row else ["*", many, row["expr"]]
            if not jaanch(bad):
                out.append(f"dhaara {name}: were its rate {said} this, nothing here would say so; give a gawaah: a reading of the source, away from the start")
                break
    return out


# ---- run it ----------------------------------------------------------------------------------------------------
class Chaal:
    """A run: at every step all quantities and rates, and how much each flow has carried so far."""

    def __init__(self, model, units, dt, pal, palat, toota):
        self.model, self.units, self.dt, self.pal, self.palat, self.toota = model, units, dt, pal, palat, toota

    def par(self, name: str, t: float, slot: int = 0) -> float:
        at = float(t) / self.dt
        if not 0 <= at <= len(self.pal) - 1 + 1e-7:
            raise Galat(f"t = {t} s is outside the run (0 to {self.dt * (len(self.pal) - 1):g} s)")
        i = min(int(at), len(self.pal) - 2)
        return (1 - at + i) * self.pal[i][slot][name] + (at - i) * self.pal[i + 1][slot][name]


def chalao(model: dict, *, baarik: int = 1, jaancho: bool = True) -> Chaal:
    """Runs it (fixed RK4). ``baarik`` cuts each step into that many. Galat when it cannot be run; with ``jaancho`` also when
    ``jaanch`` finds any fault."""
    problems, units = _dhancha(model)
    if jaancho and not problems:
        problems = jaanch(model)
    if problems:
        raise Galat("; ".join(problems[:4]))
    khaane, dhaara = model["khaane"], model["dhaara"]
    dt, steps = model["dt"] / baarik, model["steps"] * baarik
    fixed = {k: r["fix"] for k, r in khaane.items() if "fix" in r}
    y = {k: _nikaal(r["shuru"], fixed) for k, r in khaane.items() if "shuru" in r}
    sums = [(k, r["expr"]) for k, r in khaane.items() if "expr" in r]
    flows = [(n, _dar(f), f["k"], f.get("darwaza"), [(s, m) for s, m in f["tak"].items()] + [(s, -m) for s, m in f["se"].items()])
             for n, f in dhaara.items()]

    def haal(t, stocks):
        z, rate, gates = {**fixed, **stocks, "t": t}, dict.fromkeys(stocks, 0.0), {}
        for k, x in sums:
            z[k] = _nikaal(x, z)
        for n, x, k, gate, ends in flows:
            if z[k] < 0:
                raise Galat(f"{k} is below zero; a flow is turned round by se and tak, not by its k")
            gates[n] = _khula(gate, z)
            z[n] = _nikaal(x, z) if gates[n] else 0.0
            for stock, many in ends:
                rate[stock] += many * z[n]
        low = [s for s, v in stocks.items() if not v >= -CHHOTA]
        if low:
            raise Galat(f"{low[0]} falls below zero at t = {t:g} s")
        return z, rate, gates

    kept = model.get("bachat") or []
    whole = [sum(y[s] * n for s, n in ledger.items()) for ledger in kept]
    carried, pal, palat = dict.fromkeys(dhaara, 0.0), [], {n: [] for n, f in dhaara.items() if f.get("darwaza")}
    before = None
    for step in range(steps + 1):
        t = step * dt
        z, d, gates = haal(t, y)
        if not all(isfinite(v) for v in z.values()):
            raise Galat(f"no longer a number at t = {t:g} s")
        for ledger, was in zip(kept, whole):
            if abs(sum(y[s] * n for s, n in ledger.items()) - was) > 1e-6 * max(1.0, abs(was)):
                raise Galat(f"what must be kept is lost by t = {t:g} s")
        for n, turns in palat.items():
            if before is None or gates[n] != before[1][n]:
                at = t
                if before is not None:                       # between two steps, where the two sides crossed
                    a, _, b = dhaara[n]["darwaza"]
                    was, now = (_nikaal(a, q) - _nikaal(b, q) for q in (before[0], z))
                    at = t - dt * now / (now - was) if now != was else t
                turns.append((at, gates[n]))
        pal.append((z, d, carried))
        before = (z, gates)
        if step == steps:
            break

        def beech(rate, part):
            return haal(t + part * dt, {s: v + part * dt * rate[s] for s, v in y.items()})
        z2, d2, _ = beech(d, 0.5)
        z3, d3, _ = beech(d2, 0.5)
        z4, d4, _ = haal((step + 1 - 1e-10) * dt, {s: v + dt * d3[s] for s, v in y.items()})     # a gate set by t is met from the left
        y = {s: v + dt * (d[s] + 2 * d2[s] + 2 * d3[s] + d4[s]) / 6 for s, v in y.items()}
        carried = {n: v + dt * (z[n] + 2 * z2[n] + 2 * z3[n] + z4[n]) / 6 for n, v in carried.items()}
    toota = []
    for i, (when, a, op, b, tol) in enumerate(model.get("nateeja") or []):
        def sach(row):
            gap = _nikaal(a, row[0]) - _nikaal(b, row[0])
            return {"~": abs(gap) <= tol, ">": gap > tol, "<": gap < -tol, ">=": gap >= -tol, "<=": gap <= tol}[op]
        ok = sach(pal[0]) if when == "start" else sach(pal[-1]) if when == "end" else (all if when == "all" else any)(map(sach, pal))
        if not ok:
            toota.append(i)
    return Chaal(model, units, dt, pal, palat, toota)


# ---- ask it ----------------------------------------------------------------------------------------------------
PUCH = {
    "kitna": '{"kitna": id, "t": T} how much at T',
    "tezi": '{"tezi": id, "t": T} how fast it changes at T',
    "kab": '{"kab": id, "itna": V} the first moment it is V',
    "barabar": '{"barabar": [a, b]} the first moment two are equal (add "paas": how near)',
    "beha": '{"beha": flow, "t": [T1, T2]} how much flowed between two moments',
    "darwaza": '{"darwaza": flow} when its gate opened and shut',
}


def nikalo(chaal: Chaal, puch: dict) -> dict:
    """The answer to one ask: {kitna, ikai, kahan_se, likho}. ``likho`` is False when the number rests on one BIE chose: the
    film may show how it changes, never the number itself."""
    model, units = chaal.model, chaal.units
    kind = next((k for k in PUCH if k in puch), None)
    if not kind:
        raise Galat("ask one of: " + "; ".join(PUCH.values()))
    who = puch[kind]
    names = list(who) if isinstance(who, list) else [who]
    if any(n not in units for n in names):
        raise Galat(f"{', '.join(map(str, names))}: not in this model")
    row = model["khaane"].get(names[0]) or {}
    whence, unit = row.get("kahan_se") or "", units[names[0]]
    if kind == "kitna":
        got = chaal.par(names[0], puch["t"])
    elif kind == "tezi":
        unit = _guna(unit, {"s": 1}, -1)
        if "shuru" in row:
            got = chaal.par(names[0], puch["t"], 1)
        else:
            end = chaal.dt * (len(chaal.pal) - 1)
            lo, hi = max(0.0, puch["t"] - chaal.dt), min(end, puch["t"] + chaal.dt)
            got = (chaal.par(names[0], hi) - chaal.par(names[0], lo)) / (hi - lo)
    elif kind == "beha":
        if names[0] not in model["dhaara"]:
            raise Galat(f"{names[0]} is not a flow")
        a, b = puch["t"]
        got, unit, whence = chaal.par(names[0], b, 2) - chaal.par(names[0], a, 2), _guna(unit, {"s": 1}), f"delta|between {a} s and {b} s"
    elif kind == "darwaza":
        if names[0] not in chaal.palat:
            raise Galat(f"{names[0]} has no gate")
        got, unit, whence = list(chaal.palat[names[0]]), {"s": 1}, "clock|t = 0"
    else:
        if kind == "barabar":
            other = model["khaane"].get(names[1]) or {}
            if units[names[1]] != unit or other.get("naap") != row.get("naap"):
                raise Galat(f"{names[0]} and {names[1]} are not measured from one place in one unit")
        near, got, was = puch.get("paas", 1e-7), None, None
        for z, _, _ in chaal.pal:
            gap = z[names[0]] - (z[names[1]] if kind == "barabar" else puch["itna"])
            if was is not None and was * gap < 0:
                got = z["t"] - chaal.dt * gap / (gap - was)
                break
            if abs(gap) <= near:
                got = z["t"]
                break
            was = gap
        unit, whence = {"s": 1}, "clock|t = 0"
    return {"kitna": got, "ikai": _likho(unit), "kahan_se": whence, "likho": likh_sakte(model, puch)}


def likh_sakte(model: dict, puch: dict) -> bool:
    """May this answer's number stand on the learner's screen? Only when nothing it rests on was chosen by BIE."""
    khaane, dhaara = model["khaane"], model["dhaara"]
    who = next(puch[k] for k in PUCH if k in puch)
    todo, seen = list(who) if isinstance(who, list) else [who], set()
    now = "kitna" in puch and float(puch.get("t") or 0) == 0           # at the very start no flow has acted yet

    def ids(x):
        return [x] if isinstance(x, str) else [i for a in x[1:] for i in ids(a)] if isinstance(x, list) else []
    while todo:
        name = todo.pop()
        if name in seen or name == "t":
            continue
        seen.add(name)
        row = khaane.get(name)
        if row is None:
            flow = dhaara[name]
            todo += [flow["k"], *[i for a in flow.get("x") or [] for i in ids(a)], *[i for a in (flow.get("darwaza") or [])[::2] for i in ids(a)]]
            continue
        if row.get("srot") == "chuna" and "expr" not in row and not (("shuru" in row or "fix" in row) and row.get("shuru", row.get("fix")) == 0):
            return False
        todo += ids(row.get("expr")) + ids(row.get("shuru"))
        if "shuru" in row and not now:
            todo += [n for n, f in dhaara.items() if name in f["se"] or name in f["tak"]]
    return True


def agar(model: dict, badlav: dict) -> dict:
    """The model with some of its data changed ({"khaane/room/fix": 5}); its nateeja may no longer hold, which is the point."""
    out = deepcopy(model)
    for path, value in badlav.items():
        here, *keys = out, *str(path).split("/")
        for key in keys[:-1]:
            here = here.get(key) if isinstance(here, dict) else None
        if not isinstance(here, dict) or keys[-1] not in here:
            raise Galat(f"{path}: not in the model")
        here[keys[-1]] = value
    return out


# ---- spoil it, to test the checks --------------------------------------------------------------------------------
def bigaado(model: dict):
    """(kind, id, spoiled model), one fault at a time, every place it fits: a flow turned round, a wrong vessel, a wrong law, a
    k below zero, a wrong unit, a gate turned round or never open, a stock below zero. Code makes them, so a check cannot be
    praised for faults picked by hand."""
    khaane = model["khaane"]
    for name, flow in model["dhaara"].items():
        def naya(**new):
            out = deepcopy(model)
            out["dhaara"][name].update(new)
            return out
        yield "ulta", name, naya(se=dict(flow["tak"]), tak=dict(flow["se"]))
        for side in ("se", "tak"):
            for stock in flow[side]:
                for other, row in khaane.items():
                    if "shuru" in row and other not in flow["se"] and other not in flow["tak"] and row["unit"] == khaane[stock]["unit"]:
                        ends = dict(flow[side])
                        ends[other] = ends.pop(stock)
                        yield "khaana", name, naya(**{side: ends})
        law = {"maatra": "antar", "antar": "guna", "guna": "antar", "sangat": "guna", "sthir": "maatra"}[flow["niyam"]]
        x = flow.get("x") or []
        yield "niyam", name, naya(niyam=law, x=[*x, x[0]] if flow["niyam"] == "maatra" else x or [2])
        yield "unit", name, naya(unit=flow["unit"] + ".s")
        gate = flow.get("darwaza")
        yield "darwaza", name, naya(darwaza=[gate[0], ULTA[gate[1]], gate[2]] if gate else ["t", "<", ["*", 0, "t"]])
        out = deepcopy(model)
        row = out["khaane"][flow["k"]]
        if "fix" in row:
            row["fix"] = -abs(row["fix"]) or -1.0
        else:
            row["expr"] = ["*", -1, row["expr"]]
        yield "k", name, out
    for name, row in khaane.items():
        out = deepcopy(model)
        out["khaane"][name]["unit"] += ".s"
        yield "unit", name, out
        if "shuru" in row:
            out = deepcopy(model)
            out["khaane"][name]["shuru"] = -1
            yield "minus", name, out


# ---- which heading ---------------------------------------------------------------------------------------------
def sab() -> list:
    return sorted(p.stem for p in HERE.glob("*.json"))


def lao(name: str) -> dict:
    model = json.loads((HERE / f"{name}.json").read_text(encoding="utf-8"))
    if model.get("schema") != SCHEMA:
        raise Galat(f"{name}: not a {SCHEMA}")
    return model


def puchne_ke_tareeke(model: dict) -> str:
    """How a writer asks this model: its quantities and flows, and the kinds of ask."""
    rows = [f"  {k} ({r['unit']}; {r['kahan_se'].partition('|')[2]})" for k, r in model["khaane"].items()]
    rows += [f"  {n} ({f['unit']}): {' + '.join(f['se'])} -> {' + '.join(f['tak'])}" for n, f in model["dhaara"].items()]
    return "Quantities and flows:\n" + "\n".join(rows) + "\nAsks: " + "; ".join(PUCH.values())
