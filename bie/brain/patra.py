"""The lines of a film's form as plain rows, each thing said once (``film-<film>.txt``).

The writer used to fill two JSON files for the same lines: ``lines-<film>.json`` (what a line does, in which world, with which
things, on which word, by which movement, what is seen) and ``soch-<film>.json`` (every moment of the line: its word, its thing,
its movement, what is seen). Counted on 641 lines of two headings, 85 of 100 lines of the first said a word and a movement that a
moment of the second said again, and the field names were written anew for each of 1,340 moments. Written tokens are what a whole
book costs, so the writer now writes one sheet of rows, and code makes both files from it:

    6 | hisaab | sutra | Car ka hisaab
    - what the line leaves unsaid
    * 100 bata 3.6 | Formula board | dikhna | pankti: 100 ÷ 3.6
    ** 27.8 | Formula board | dikhna | jawab likha jaaye | tak 100 ÷ 3.6 ≈ 27.8 m s⁻¹
    = 100 km/h metre per second mein | 100 km/h | 27.8 m s⁻¹
    @ dono: A aur B
    + Sadak

``**`` is the moment that is the line's own (its word and its movement are the line's). ``padho`` reads a sheet into the two forms BIE's
checks, code and film stage have always read, so nothing after it changes; ``likho`` writes the sheet of a form that stands already."""
from __future__ import annotations

import json
import re

from . import sawaal

LINES_SCHEMA = "bie.chhaya-lines/1"
SOCH_SCHEMA = "bie.chhaya-soch/1"
STILL = ("dikhna", "bas dikhana", "chamakna", "naapna")
SEP = re.compile(r"\s+\|\s+|\s+\|$")
KUNJI = ("tak", "se", "kiska", "chuna")
WORDS = ("raasta", "badlaav", "dekhna", "naya", "hisaab", "daave")
CHHUPA = "chhupa"


def naam(film: str) -> str:
    return f"film-{film}.txt"


def _parts(text: str) -> list:
    return [p.strip() for p in SEP.split(text.strip())]


def _own(moments: list) -> int:
    """The moment that is the line's own when none is marked: the first that moves or changes something, else the first."""
    return next((i for i, p in enumerate(moments) if p.get("kriya") not in STILL), 0)


def _pal(body: str) -> tuple:
    """(moment, what is wrong with its row)."""
    cells = _parts(body)
    if len(cells) < 4:
        return None, "a moment is: word | thing | KRIYA | what is seen (then tak, se, kiska, chuna where due)"
    one = dict(zip(("shabd", "cheez", "kriya", "dikhe"), cells))
    last = "dikhe"
    for cell in cells[4:]:
        m = re.match(rf"({'|'.join(KUNJI)})(?:\s*:\s*|\s+)(.+)", cell, re.S)
        if m and m.group(1) not in one:
            last = m.group(1)
            one[last] = m.group(2).strip()
        elif re.fullmatch("kiska:?", cell):                 # nobody's: said, and empty
            one["kiska"], last = "", "kiska"
        else:                                               # a table's row has bars of its own: "2.0 | 3.0 | 5.0"
            one[last] = f"{one[last]} | {cell}"
    return sirf_tak(one), ""


SIRF_TAK = re.compile(r"tak(?:\s*:\s*|\s+)(\S.*)", re.S)


def sirf_tak(one: dict) -> dict:
    """A moment whose sight was left out and its ``tak`` written in that place ("Board | dikhna | tak v = v₀ + at", 22 of 2.4's moments): the
    line that comes is what is seen."""
    m = SIRF_TAK.fullmatch(str(one.get("dikhe") or "").strip()) if isinstance(one, dict) and "tak" not in one else None
    return dict(one, dikhe=m.group(1), tak=re.sub(r"\s*[✓✕]\s*$", "", m.group(1))) if m else one


def _maan(body: str) -> tuple:
    cells = _parts(body)
    hidden = len(cells) > 3 and cells[-1].lower() == CHHUPA
    cells = cells[:-1] if hidden else cells
    if len(cells) < 3:
        return None, "a number is: what it is of | its sum or its ask ({...}) | as it is written (then chhupa, when it stays hidden)"
    kya, how, value = cells[0], " | ".join(cells[1:-1]), cells[-1]
    one = {"kya": kya}
    if how.startswith("{"):
        try:
            one["puch"] = json.loads(how)
        except json.JSONDecodeError as exc:
            return None, f"the ask {how!r} is not JSON: {exc}"
    elif how:
        one["hisaab"] = how
    return dict(one, likho=value, screen=not hidden), ""


def padho(text: str, film: str) -> tuple:
    """({"schema": lines}, {"schema": soch lines only}, problems) of one sheet."""
    tags, soch, problems = [], [], []
    row = thought = None
    mark, more = None, []

    def band():
        """The line that ends here: its word, movement, things and sight, from its moments."""
        if row is None:
            return
        moments = thought["pal"]
        at = mark if mark is not None else _own(moments)
        if moments:
            row["kriya"], row["shabd"] = moments[at]["kriya"], moments[at]["shabd"]
            if row["kriya"] in sawaal.MOVING and not row["raasta"] and moments[at].get("se") and moments[at].get("tak"):
                row["raasta"] = f"{moments[at]['se']} → {moments[at]['tak']}"      # where from and how far are its way
        row["cheezein"] = list(dict.fromkeys([p["cheez"] for p in moments] + more))[:4]
        if not row["dekhna"]:
            row["dekhna"] = "; ".join(p["dikhe"] for p in moments)
        tags.append(row)
        soch.append(thought)

    for number, raw in enumerate(str(text or "").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("```"):
            continue
        head = re.match(r"(\d+)\s*\|\s*(.*)", line)
        if head:
            band()
            cells = _parts(head.group(2))
            n = int(head.group(1))
            if len(cells) < 3:
                problems.append(f"line {n}: its first row is: n | KAAM (one, or two with a comma) | SHAPE | world")
            cells += [""] * (3 - len(cells))
            row = {"n": n, "kaam": [k.strip() for k in cells[0].split(",") if k.strip()], "shape": cells[1], "duniya": " | ".join(cells[2:]).rstrip(" |"), "cheezein": [], "kriya": "",
                   "shabd": "", "raasta": "", "badlaav": "", "dekhna": ""}
            thought = {"n": n, "ankahi": [], "kise": {}, "pal": [], "maan": []}
            mark, more = None, []
            continue
        if row is None:
            if not re.match(r"#|=+$|-+$", line):
                problems.append(f"row {number}: a line begins with its number (\"1 | KAAM | SHAPE | world\"), not {line[:40]!r}")
            continue
        where = f"line {row['n']}"
        sign = re.match(r"(\*\*?|[-–=@+])\s*(.*)", line)
        word = re.match(rf"({'|'.join(WORDS)})\s*:\s*(.*)", line)
        if word:
            key, value = word.groups()
            if key in ("hisaab", "daave"):
                try:
                    value = json.loads(value)
                except json.JSONDecodeError as exc:
                    problems.append(f"{where}: {key} is not JSON: {exc}")
                    continue
            row[key] = value
        elif sign and sign.group(1) in ("*", "**"):
            one, wrong = _pal(sign.group(2))
            if wrong:
                problems.append(f"{where}: {line[:60]!r}: {wrong}")
                continue
            if sign.group(1) == "**":
                mark = len(thought["pal"])
            thought["pal"].append(one)
        elif sign and sign.group(1) == "=":
            one, wrong = _maan(sign.group(2))
            if wrong:
                problems.append(f"{where}: {line[:60]!r}: {wrong}")
                continue
            thought["maan"].append(one)
        elif sign and sign.group(1) == "@":
            who, _, what = sign.group(2).partition(":")
            thought["kise"][who.strip().lower()] = what.strip()
        elif sign and sign.group(1) == "+":
            more += [c.strip() for c in re.split(r",|\s\|\s", sign.group(2)) if c.strip()]
        elif sign:
            thought["ankahi"].append(sign.group(2).strip())
        else:
            problems.append(f"{where}: {line[:60]!r}: a row begins with -, *, **, =, @, + or one of {', '.join(w + ':' for w in WORDS)}")
    band()
    return ({"schema": LINES_SCHEMA, "film": film, "lines": tags}, {"schema": SOCH_SCHEMA, "film": film, "lines": soch}, problems)


def khand(text: str, n: int):
    """Where the row of line ``n`` stands in a sheet, all of it: (its start, the start of the next row or the end); None when it is not there."""
    heads = [(m.start(), int(m.group(1))) for m in re.finditer(r"^[ \t]*(\d+)\s*\|", text, re.M)]
    at = next((i for i, (_, k) in enumerate(heads) if k == n), None)
    return None if at is None else (heads[at][0], heads[at + 1][0] if at + 1 < len(heads) else len(text))


def _saaf(value) -> str:
    return re.sub(r"\s*\n\s*", " ", str(value)).strip()


def likho(tags_lines: list, soch_lines: list) -> str:
    """The sheet of lines that stand already; what the moments do not say (another word, another sight) is kept as a row of its own."""
    whose = {r.get("n"): r for r in soch_lines or []}
    out = []
    for row in tags_lines or []:
        thought = whose.get(row.get("n")) or {}
        moments = thought.get("pal") or []
        kaam = row.get("kaam")
        out.append(f"{row.get('n')} | {', '.join([kaam] if isinstance(kaam, str) else kaam or [])} | {row.get('shape') or ''} | {row.get('duniya') or ''}")
        out += [f"- {_saaf(t)}" for t in thought.get("ankahi") or []]
        same = [i for i, p in enumerate(moments) if str(p.get("shabd")).lower() == str(row.get("shabd")).lower()]
        at = next((i for i in same if moments[i].get("kriya") == row.get("kriya")), next((i for i, p in enumerate(moments) if p.get("kriya") == row.get("kriya")), same[0] if same else None))
        for i, p in enumerate(moments):
            cells = [_saaf(p.get(k) or "") for k in ("shabd", "cheez", "kriya", "dikhe")] + [f"{k} {_saaf(p[k])}".strip() for k in KUNJI if k in p]
            out.append(("** " if i == at and at != _own(moments) else "* ") + " | ".join(cells))
        for e in thought.get("maan") or []:
            how = json.dumps(e["puch"], ensure_ascii=False) if e.get("puch") else _saaf(e.get("hisaab") or "")
            out.append(f"= {_saaf(e.get('kya') or '')} | {how} | {_saaf(e.get('likho') or '')}" + ("" if e.get("screen", True) else f" | {CHHUPA}"))
        out += [f"@ {k}: {_saaf(v)}" for k, v in (thought.get("kise") or {}).items()]
        said = {p.get("cheez") for p in moments}
        extra = [c for c in row.get("cheezein") or [] if c not in said]
        if extra:
            out.append("+ " + ", ".join(extra))
        out += [f"{k}: {_saaf(row[k])}" for k in ("raasta", "badlaav", "naya") if str(row.get(k) or "").strip()]
        out += [f"{k}: {json.dumps(row[k], ensure_ascii=False)}" for k in ("hisaab", "daave") if row.get(k)]
        if not moments and str(row.get("dekhna") or "").strip():
            out.append(f"dekhna: {_saaf(row['dekhna'])}")
    return "\n".join(out) + "\n"
