"""A written line read with the voice: the sign that is said now is lit, and what it stands in the place of is lit with it (``bie.saath-padho``, 31 December 2026).

A board of working had its line written whole, and then stood there while the voice read it: "0 = (20)² + 2 × (−10) × (y − y₀)" takes seven seconds
to say, and nothing on the screen said which of it was being said, nor where the 20 had come from (film g of Physics 2.4 in rehearsal: five of its
lines stood still for four to five seconds). A teacher at a board has his finger under the sign he speaks, and with a new line his eye goes back to
the letter that the number has taken the place of.

So for every line of a board that the voice reads out:

- ``pad(row)``: its signs that carry something, numbers with their unit and letters with their index, each with its place in the line; operators and
  brackets are read past;
- ``jagah(pehle, naya)``: which sign of the line before stands where a sign of the new one now stands. By form alone, for any subject: what the two
  lines share is laid beside itself, and what is left over pairs off when it is letters on one side and numbers on the other, as many of each
  ("v² = v₀² + 2a(y − y₀)" to "0 = (20)² + 2 × (−10) × (y − y₀)": v 0, v₀ 20, a −10). A line that is the one before worked out ("0 = 400 − 20(y − y₀)")
  goes term by term, and only where the two terms are truly equal for any value of their letters; that is worked out, not guessed;
- a number that is an earlier line's result ("= 10 m/s", then "10 m/s × 2 s") is lit there too.

Nothing is lit that the voice does not say, and what cannot be paired is only read. No AI is asked; the film's form is not changed: the lit signs live
in the player's own copy of a line (its ``ungli``), on the seconds at which the voice comes to them."""
from __future__ import annotations

import random
import re

from . import vastu

GHAAT = "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻ⁿ"
NICHE = "₀₁₂₃₄₅₆₇₈₉ₐₑᵢⱼₖₘₙₓₛₜ"
IKAI = r"(?:%|°C?|[a-zA-Zμµ°Ω]{1,4}(?:[⁻⁰-⁹²³]+)?(?:(?:\s?/\s?|\s|·)[a-zA-Zμ]{1,4}[⁻⁰-⁹²³]*){0,2})"
NUM = rf"\d[\d,]*(?:\.\d+)?|[½¼¾⅓⅔]"
EK = rf"[Δδ]?[A-Za-z\u0100-\u017fΑ-Ωα-ω]\u0304?[{NICHE}′']*"                # one letter with its index
LADI = rf"(?:{EK})+"      # letters that stand together
SAAF = re.compile(rf"(?P<num>(?:{NUM})(?:\s{IKAI}(?![A-Za-z₀-₉(]))?)|(?P<naam>{LADI})")
FUNKSHAN = ("sin", "cos", "tan", "cot", "sec", "log", "lim", "ln", "mol")
GUNA = ("PV", "RT", "VT", "IR", "VI", "GM", "QV", "LI", "BA")      # two capitals that are multiplied; any others are one name (KE, SP, the side AB)
TEER = re.compile(r"[→⇌⟶←]")                            # a line of chemistry: its terms are read whole
CHUP = 0.7                                               # so long after its last sign the line is as it was, seconds
KAM = 0.24                                               # two signs said within this are lit one after another all the same
BHINN = {"½": "(1/2)", "¼": "(1/4)", "¾": "(3/4)", "⅓": "(1/3)", "⅔": "(2/3)"}
OOPAR = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻", "0123456789+-")


def shabd(run: str) -> bool:
    """A word of the language, not letters that are multiplied: "sabse", "Profit"; "mgh", "nRT" and "sin" are not."""
    return len(run) > 2 and run.isascii() and run.isalpha() and run not in FUNKSHAN and bool(re.search(r"[aeiouAEIOU]", run)) and run[1:].islower()


def _chinh(run: str) -> list:
    """The signs in letters that stand together: [(from, to)]: "at" is a and t, "dv" and "KE" are one each."""
    if run in FUNKSHAN or shabd(run):
        return []
    if re.fullmatch(rf"d[a-zA-Zα-ω][{NICHE}]*", run) or re.fullmatch(r"p(?:H|K|OH)|[A-Z]{2}", run) and run not in GUNA:
        return [(0, len(run))]
    return [m.span() for m in re.finditer(EK, run)]


def pad(row: str) -> list:
    """The signs of a written line that carry something: [{"t": the sign without unit and power, "a", "b": its place, "num": True | False}]."""
    if TEER.search(row) and "lim" not in row:
        return [{"t": m.group(0), "a": m.start(), "b": m.end(), "num": False, "poora": m.group(0)} for m in re.finditer(r"[^\s→⇌⟶←+]+(?:\s(?=[A-Za-z(])[^\s→⇌⟶←+]+)*", row)]
    out = []
    for m in SAAF.finditer(row):
        if not m.group("num"):
            for a, b in _chinh(m.group(0)):
                end = m.start() + b
                while end < len(row) and row[end] in GHAAT:
                    end += 1
                out.append({"t": m.group(0)[a:b], "a": m.start() + a, "b": end, "num": False, "poora": row[m.start() + a:end]})
            continue
        a, b = m.start(), m.end()
        while b < len(row) and row[b] in GHAAT:
            b += 1
        t = re.match(NUM, m.group(0)).group(0)
        sign = re.search(r"(?:^|[(=×÷/,:])\s*([−+-])\s*$", row[:a])        # "(−10)", "= −30": the sign is the number's own
        if sign:
            a, t = sign.start(1), ("−" if sign.group(1) in "−-" else "") + t
        out.append({"t": t, "a": a, "b": b, "num": True, "poora": row[a:b]})
    return out


def _wahi(a: list, b: list) -> list:
    """The longest run of signs that both have, in order: [(i, j)]."""
    n, m = len(a), len(b)
    best = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1):
            best[i][j] = best[i + 1][j + 1] + 1 if a[i]["t"] == b[j]["t"] else max(best[i + 1][j], best[i][j + 1])
    out, i, j = [], 0, 0
    while i < n and j < m:
        if a[i]["t"] == b[j]["t"]:
            out.append((i, j))
            i, j = i + 1, j + 1
        elif best[i + 1][j] >= best[i][j + 1]:
            i += 1
        else:
            j += 1
    return out


def _bol(expr: str, env: dict):
    """What a written term comes to with these letters; None when it cannot be read."""
    out, last = [], ""
    for m in re.finditer(rf"\s*(?:(?P<n>{NUM})|(?P<s>{EK})|(?P<g>[{GHAAT}]+)|(?P<o>[()\[\]+×·÷/*−-])|(?P<x>\S))", expr):
        kind, w = m.lastgroup, m.group(m.lastgroup)
        if kind == "x":
            return None
        if kind == "g":
            power = w.translate(OOPAR)
            if not re.fullmatch(r"[+-]?\d+", power) or last not in ("v", ")"):
                return None
            at, deep = len(out) - 1, 0
            while last == ")":                           # the bracket that the power is of
                deep += (out[at] == ")") - (out[at] == "(")
                if deep == 0 or at == 0:
                    break
                at -= 1
            out[at:] = ["pow(", *out[at:], ",", f"0{power}" if power[0] in "+-" else power, ")"]
            last = "v"
            continue
        if kind == "o":
            w = {"×": "*", "·": "*", "÷": "/", "−": "-", "[": "(", "]": ")"}.get(w, w)
        if last in ("v", ")") and (kind in ("n", "s") or w == "("):
            out.append("*")
        if kind == "n":
            out.append(BHINN.get(w) or w.replace(",", ""))
        elif kind == "s":
            name = env.setdefault("naam", {}).setdefault(w, f"q{len(env['naam'])}")
            env[name] = env.get(name) or random.Random(w).uniform(1.3, 7.9)            # any value will do, the same one wherever the letter stands
            out.append(name)
        else:
            out.append(w)
        last = "v" if kind in ("n", "s") else w
    try:
        return vastu.value("".join(out), {k: v for k, v in env.items() if k != "naam"}) if out else None
    except (vastu.VastuError, TypeError, ValueError, ZeroDivisionError, OverflowError, KeyError):
        return None


def _hisse(row: str) -> list:
    """The sides of a line, each cut into its terms: [[(from, to)]], the sign before a term with it."""
    sides, at = [], 0
    for side in re.split(r"(=)", row):
        if side != "=":
            terms, deep, start = [], 0, 0
            for i, ch in enumerate(side):
                deep += (ch in "([") - (ch in ")]")
                if deep == 0 and ch in "+−-" and side[:i].strip() and side[:i].rstrip()[-1] not in "×÷/*·(=":
                    terms.append((at + start, at + i))
                    start = i
            terms.append((at + start, at + len(side)))
            sides.append([(a, b) for a, b in terms if row[a:b].strip()])
        at += len(side)
    return sides


def jagah(pehle: str, naya: str) -> dict:
    """{which sign of the new line: (from, to) in the line before}: what each new sign stands in the place of. {} when the form does not say."""
    A, B = pad(pehle), pad(naya)
    words = lambda t: {w for w in re.findall(r"[A-Za-z]+", t) if shabd(w)}
    if not A or not B or words(naya) - words(pehle) or TEER.search(pehle + naya):
        return {}
    same = _wahi(A, B)
    left, came = [i for i in range(len(A)) if i not in {i for i, _ in same}], [j for j in range(len(B)) if j not in {j for _, j in same}]
    ek_naam = lambda a, b: not a["num"] and not b["num"] and a["t"].rstrip(NICHE + "′'") == b["t"].rstrip(NICHE + "′'")      # t, and t₁ for this stretch of it
    if came and len(left) == len(came) and all(not A[i]["num"] and (B[j]["num"] or ek_naam(A[i], B[j])) for i, j in zip(left, came)) and any(B[j]["num"] for j in came):
        return {j: (A[i]["a"], A[i]["b"]) for i, j in zip(left, came)}
    P, N, out, env = _hisse(pehle), _hisse(naya), {}, {}
    if len(P) != len(N) or any(len(p) != len(n) for p, n in zip(P, N)):
        return {}
    for p, n in zip([t for s in P for t in s], [t for s in N for t in s]):
        was, now = pehle[slice(*p)].strip(), naya[slice(*n)].strip()
        if was == now:
            continue
        u, v = _bol(re.sub(r"^\+", "", was), env), _bol(re.sub(r"^\+", "", now), env)
        if u is None or v is None or abs(u - v) > 1e-6 * max(1.0, abs(u)):
            return {}                                    # not the same line worked out: nothing is said of where it came from
        mine, its = [q for q in A if p[0] <= q["a"] < p[1]], [j for j, q in enumerate(B) if n[0] <= q["a"] < n[1]]
        both = _wahi(mine, [B[j] for j in its])
        gone = [q for i, q in enumerate(mine) if i not in {i for i, _ in both}]      # what was worked out, without what stands in both: "2 × (−10)" of "2 × (−10) × (y − y₀)"
        if gone:
            a, b = gone[0]["a"], gone[-1]["b"]
            a, b = a - (pehle[a:b].count(")") > pehle[a:b].count("(") and pehle[a - 1:a] == "("), b + (pehle[a:b].count("(") > pehle[a:b].count(")") and pehle[b:b + 1] == ")")
            if pehle[a - 1:a] == "(" and pehle[b:b + 1] == ")" and pehle[b + 1:b + 2] in GHAAT:      # "(20)²": the power is what was worked out
                a, b = a - 1, b + 1
            while b < len(pehle) and pehle[b] in GHAAT:
                b += 1
            out.update({its[k]: (a, b) for k in range(len(its)) if k not in {j for _, j in both} and B[its[k]]["num"]})
    return out


def natija(row: str) -> dict | None:
    """The sign a line ends in, when it is a number with a unit or of two figures and more: what later lines take from it."""
    last = pad(row)[-1:] if "=" in row else []
    return last[0] if last and last[0]["num"] and row[last[0]["b"]:].strip(" .") == "" and (len(last[0]["poora"]) > len(last[0]["t"]) or len(re.sub(r"\D", "", last[0]["t"])) > 1) else None


def _kahan(line: str, row: str, se: int = 0) -> list:
    """Where a written line stands in the spoken one, letter by letter; [] when the voice does not read it out."""
    spots = [i for i, ch in enumerate(line) if not ch.isspace()]
    said, want = "".join(line[i] for i in spots), re.sub(r"\s", "", row)
    at = said.find(want, sum(1 for i in spots if i < se)) if len(want) > 2 else -1
    if at < 0:
        return []
    it = iter(spots[at:at + len(want)])
    return [next(it) if not ch.isspace() else -1 for ch in row]


def _jalao(row: str, spans: list) -> str:
    a, b = vastu.CHINH["padha"]
    for s, e in sorted(spans, reverse=True):
        row = row[:s] + a + row[s:e] + b + row[e:]
    return row


def lagao(sentences: list, things: list) -> None:
    """The lit signs put into a shot's sentences as the player reads them (``ungli``). ``things``: what code drew on its picture, as the shot opens."""
    boards = {x["naam"]: dict(x.get("maan") or {}) for x in things or [] if x.get("card") == "naap.board"}
    if not boards:
        return
    for s in sentences:
        line, seconds = s.get("text") or "", float(s.get("dur") or 0)
        changes = [b for b in s.get("badlo") or [] if b.get("thing") in boards]
        when = line.when if hasattr(line, "when") else (lambda place, secs: place / max(1, len(line)) * secs)
        new = []
        for name, maan in boards.items():
            mine = sorted((b for b in changes if b["thing"] == name), key=lambda b: float(b.get("at") or 0))
            written = {k: float(b.get("at") or 0) for b in mine for k in b["maan"] if re.fullmatch(r"p\d", k)}
            shown_from = 0.0 if float(maan.get("dikhe") or 0) else next((float(b.get("at") or 0) for b in mine if b["maan"].get("dikhe")), None)
            for b in mine:
                maan.update(b["maan"])
            if shown_from is None or not float(maan.get("dikhe") or 0):
                continue
            rows = {k: str(maan.get(k) or "") for k in sorted(maan) if re.fullmatch(r"p\d", k) and str(maan.get(k) or "").strip()}
            if any("|" in t or vastu.CHINH_BINA.search(t) for t in rows.values()):
                continue                                 # its form lights its pieces itself
            keys, lit, upto = list(rows), [], 0
            for i, k in enumerate(keys):
                row, spots = rows[k], _kahan(line, rows[k], upto)
                if not spots:
                    continue
                upto = max(spots) + 1
                from_ = jagah(rows[keys[i - 1]], row) if i and keys[i - 1] not in {q for q in written if written[q] > written.get(k, 0)} else {}
                for j, q in enumerate(pad(row)):
                    at = when(next(p for p in spots[q["a"]:q["b"]] if p >= 0), seconds)
                    back = [(keys[i - 1], from_[j])] if j in from_ else [(w, (r["a"], r["b"])) for w in keys[:i] for r in [natija(rows[w])] if r and q["num"] and r["poora"] == q["poora"]][-1:]
                    if at >= max(shown_from, written.get(k, 0)) + 0.1:
                        lit.append((at, k, (q["a"], q["b"]), back))
            if len(lit) < 2:
                continue
            lit.sort(key=lambda x: x[0])
            now, before = [], {}
            for n, (at, k, span, back) in enumerate(lit):
                at = max(at, now[-1]["at"] + KAM) if now else at
                if at > seconds - 0.2:
                    break
                marks: dict = {}
                for w, where in [(k, span), *back]:
                    marks.setdefault(w, []).append(where)
                want = {w: _jalao(rows[w], spans) for w, spans in marks.items()}
                now.append({"thing": name, "maan": {**{w: rows[w] for w in before if w not in want}, **want}, "at": round(at, 2), "ms": 200})
                before = want
            if now:
                end = min(seconds - 0.05, now[-1]["at"] + CHUP)
                now.append({"thing": name, "maan": {w: rows[w] for w in before}, "at": round(max(end, now[-1]["at"] + 0.1), 2), "ms": 200})
                new += now
        if new:
            s["ungli"] = sorted([*(s.get("ungli") or []), *new], key=lambda b: float(b.get("at") or 0))
