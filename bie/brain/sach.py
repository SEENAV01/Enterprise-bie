"""Sach: a film challenged against what is settled about its process (research directions R2 and R7; Navin, 17
December 2026).

Educational mutation testing (``tools/film_mutation.py``) put controlled mistakes into the films Navin passed and
measured BIE's checks on them. Before this module they missed most mistakes of science: a road run backwards (30 %
caught), a lost charge on a moving thing, two names swapped (1 of 7), a name pointing at another thing (3 of 18), the
wrong side of the membrane in the words (11 of 29 caught when the script itself said it). Each check here answers one
of those, from data that is settled science, not from an AI:

- ``charges``: a charged thing shown or moving without its charge (H for H⁺, e for e⁻, NADP for NADP⁺);
- ``claims``: words that put a change on the wrong side (H⁺ gathering in the stroma, falling in the lumen; NADPH, the
  PQ shuttle or the FNR taking H⁺ from the lumen; water splitting into the stroma), read clause by clause, with
  questions and negations left alone;
- ``confusions``: a molecule the heading's book never names where it names its look-alike (NADH where the book says
  NADPH);
- ``roads``: an electron going back along its chain (water → PS II → PQ → b6f → PC → PS I → Fd → FNR → NADP⁺; in
  respiration the first protein to the last and O₂), and H⁺ running from the high side to the low side where no ATP
  synthase lets them;
- ``names``: a name whose point is far from the thing the picture's areas call by that name;
- an equation of numbers, said or on a board, that does not come out (``barabar``, 1 January 2027).

Every check is held at zero findings on every film Navin passed (``tests/test_sach.py``); a check that flags a passed
film is wrong, not the film. The process data is the thylakoid's light reactions and the mitochondrion's chain, the
first processes BIE's films teach; another process adds its own rows.

Sources: Taiz and Zeiger, Plant Physiology and Development (6th ed.), ch. 7; Lehninger, Principles of Biochemistry
(8th ed.), ch. 19 and 20; NCERT Biology XI, ch. 11 and 12.
"""
from __future__ import annotations

import re

from bie.brain import barabar, gyaan

# ---- the process data ------------------------------------------------------------------------------------------

# the high and the low side of the H⁺ gradient, as films and scripts name them
HIGH = ("lumen", "intermembrane space", "intermembrane", "zyada wali taraf")
LOW = ("stroma", "matrix", "kam wali taraf")
# what lets H⁺ run from the high side to the low side
GATES = re.compile(r"(?i)atp\s*synth|\bcf\s*[0o₀]|\bcf\s*1|cf₁|turbine|darwaz|atp_sir|chakki|synthase")
# the electron's chains, first to last: each entry is the names one station goes by
CHAINS = (
    (("paani", "water", "h2o", "h₂o"), ("ps ii", "psii", "p680", "p 680", "reaction centre", "photosystem ii"),
     ("pq", "plastoquinone", "pqh2", "pqh₂"), ("b6f", "b₆f", "cytochrome", "cyt b6f"), ("pc", "plastocyanin"),
     ("ps i", "psi", "p700", "p 700", "photosystem i"), ("fd", "ferredoxin"),
     ("fnr", "nadp reductase", "nadp⁺ reductase"), ("nadp+", "nadp⁺", "nadph")),
    (("ets ka pehla protein", "complex i", "nadh dehydrogenase", "pehla protein"),
     ("complex ii", "ubiquinone", "coenzyme q"), ("complex iii", "cytochrome bc1", "cytochrome c"),
     ("complex iv", "cytochrome oxidase", "ets ka aakhri protein", "aakhri protein"), ("o2", "o₂", "oxygen")),
)
# charged things and the bare names that lose the charge
CHARGED = {"h": "H⁺", "e": "e⁻", "nadp": "NADP⁺"}
# look-alike molecules: the first is wrong where the book names only the second
LOOKALIKES = (("NADH", "NADPH"), ("NAD⁺", "NADP⁺"), ("H₂O₂", "H₂O"), ("FADH₂", "NADPH"))

# ---- words ------------------------------------------------------------------------------------------------------

H_PLUS = r"(?:H\s*⁺|H\s*\+|proton\w*|protons?)"
PLACE = r"(lumen|stroma|matrix|intermembrane space)"
UP = r"(?:jama|ikatth|badh(?:t|e|a|n)\w*|zyada\b|bhar(?:t|e|a|\b)\w*|accumulat\w*|build(?:s|ing)?\s+up|piling)"
DOWN = r"(?:ghat\w*|kam\s+ho\w*|kharch\w*|khaali|deplet\w*|decreas\w*|used\s+up|use\s+up)"
AT_ONCE = re.compile(r"(?i)\b(ek\s+saath|ek\s+sath|ek\s+hi\s+baar|ek\s+jhatke\s+mein|at\s+once|all\s+together|"
                     r"simultaneous\w*|ek\s+hi\s+pal)\b")
# a few words between a place and its verb, none of them another place (passed script c3: "Lumen mein H⁺ badhna aur
# stroma mein ghatna" is two right claims, not one wrong one)
def _gap(n: int) -> str:
    return r"(?:\s+(?!(?:lumen|stroma|matrix|intermembrane)\b)\S+){0,%d}?" % n


NOT = re.compile(r"(?i)\b(nahi|nahin|na\s+to|not|never|kabhi\s+nahi|mat)\b|\?")
# "aur" and "and" do not cut a clause: in Hinglish "ek aur H⁺" is "one more H⁺" (mutation run 2, b2 S1.9)
CLAUSE = re.compile(r"(?i)[,;:.!?]|\s+(?:lekin|jabki|kyunki|whereas|while|but)\s+")


def _clauses(text: str) -> list[str]:
    """A line cut into clauses; a clause holding a question or a negation is dropped, since it asserts nothing."""
    out, start = [], 0
    for m in CLAUSE.finditer(text):
        piece = text[start:m.end()]
        out.append(piece)
        start = m.end()
    out.append(text[start:])
    return [c for c in (x.strip() for x in out) if c and not NOT.search(c)]


def _side(place: str) -> str:
    p = place.lower()
    if any(p.startswith(h) for h in HIGH):
        return "high"
    if any(p.startswith(lo) for lo in LOW):
        return "low"
    return ""


def claims(text: str) -> list[str]:
    """What the words put on the wrong side of the membrane, one finding per clause."""
    out = []
    text = str(text or "")
    # English order: "in the stroma, protons accumulate", "protons build up in the stroma"
    if not NOT.search(text):
        eng = [(r"\b(?:in|into)\s+the\s+" + PLACE + r"\b[^.;]{0,40}?\b" + H_PLUS + r"\s+(?:\w+\s+){0,2}?(" + UP + "|" + DOWN
                + r")", 1, 2),
               (H_PLUS + r"\s+(?:\w+\s+){0,2}?(" + UP + "|" + DOWN + r")\s+(?:\w+\s+){0,2}?(?:in|into)\s+the\s+" + PLACE +
                r"\b", 2, 1)]
        for pattern, gp, gv in eng:
            for m in re.finditer(pattern, text, re.I):
                side, up = _side(m.group(gp)), bool(re.match(UP, m.group(gv), re.I))
                if (up and side == "low") or (not up and side == "high"):
                    out.append(f"H⁺ said to {'gather' if up else 'fall'} in the {m.group(gp).lower()} ({text[:70]!r}); "
                               "they gather in the lumen and fall in the stroma")
    for c in _clauses(text):
        if re.search(H_PLUS, c, re.I):
            # H⁺ gathering: only on the high side; H⁺ falling or spent: only on the low side
            for m in re.finditer(PLACE + r"\s+(?:mein|me|main|ke\s+andar|in)\b" + _gap(5) + r"\s+" + UP, c, re.I):
                if _side(m.group(1)) == "low":
                    out.append(f"H⁺ gather in the {m.group(1).lower()} ({c[:70]!r}); they gather on the high side "
                               "(the lumen, or the intermembrane space)")
            for m in re.finditer(r"(?:in\s+the\s+)?" + PLACE + r"\s+(?:mein|me|main|ke|ka|ki|ko|in)\b" + _gap(5)
                                 + r"\s+" + DOWN, c, re.I):
                if _side(m.group(1)) == "high":
                    out.append(f"H⁺ fall in the {m.group(1).lower()} ({c[:70]!r}); they fall on the low side (the "
                               "stroma, or the matrix)")
            # NADPH, PQ and FNR take their H⁺ from the stroma
            if re.search(r"(?i)NADPH|\bPQ\b|plastoquinone|\bFNR\b|reductase", c):
                for m in re.finditer(PLACE + r"\s+(?:se|ke\s+H|ka\s+H|from)", c, re.I):
                    if _side(m.group(1)) == "high":
                        out.append(f"H⁺ taken from the {m.group(1).lower()} for NADPH or by PQ ({c[:70]!r}); they "
                                   "come from the stroma")
        # PQ picks its H⁺ up on the stroma side
        if re.search(r"(?i)\bPQ\b|plastoquinone|carrier", c):
            for m in re.finditer(PLACE + r"\s+(?:mein|me|main|se|from|in)\b" + _gap(4) + r"\s+(?:utha|uthay|pick)",
                                 c, re.I):
                if _side(m.group(1)) == "high":
                    out.append(f"PQ picks H⁺ up in the {m.group(1).lower()} ({c[:70]!r}); it picks them up in the "
                               "stroma and lets them go in the lumen")
        # the FNR (NADP reductase) sits on the stroma side of the membrane
        if re.search(r"(?i)\bFNR\b|reductase|enzyme", c) and re.search(r"(?i)\b(taraf|side|baith|sits?)\b", c):
            for m in re.finditer(PLACE + r"\s+(?:wali\s+|ki\s+|ke\s+)?(?:taraf|side)", c, re.I):
                if _side(m.group(1)) == "high" and re.search(r"(?i)\bFNR\b|reductase|NADP", text):
                    out.append(f"the FNR put on the {m.group(1).lower()} side ({c[:70]!r}); it sits on the stroma side")
        # pH: low on the high side (the lumen, about 4.5 to 5), high on the low side (the stroma, about 8)
        for m in re.finditer(PLACE + r"\s+(?:ka|ki|ke|mein|me|of\s+the)?\s*pH\b([^.,;]{0,40})", c, re.I):
            side, rest = _side(m.group(1)), m.group(2)
            # the value said of this place comes before any other place, pH or sum ("stroma ka pH minus lumen ka pH 3"
            # says nothing about the stroma's own pH being 3)
            rest = re.split(r"(?i)\b(?:minus|plus|aur|and|se|than|difference|antar|fark)\b|[−+]|" + PLACE + r"|\bpH\b",
                            rest)[0]
            num = re.search(r"\b(\d+(?:\.\d+)?)\b", rest)
            if num and side == "high" and float(num.group(1)) >= 7:
                out.append(f"the {m.group(1).lower()}'s pH said to be {num.group(1)} ({c[:70]!r}); it falls to about 5")
            elif num and side == "low" and float(num.group(1)) <= 6:
                out.append(f"the {m.group(1).lower()}'s pH said to be {num.group(1)} ({c[:70]!r}); it stays about 8")
            elif not num and side == "low" and re.search(r"(?i)\b(gir|ghat|kam\s+ho|fall|drop)", rest):
                out.append(f"the {m.group(1).lower()}'s pH said to fall ({c[:70]!r}); the lumen's pH falls")
        # one place named twice where two are meant ("stroma aur stroma ke H⁺")
        for m in re.finditer(PLACE + r"\s+(?:aur|and|or|ya)\s+(?:the\s+)?(\w+(?:\s+space)?)(?!\s+lamell)", c, re.I):
            if m.group(1).lower() == m.group(2).lower():
                out.append(f"{m.group(1).lower()} named twice ({c[:70]!r}); two places are meant")
        # what is outside is the stroma, what is inside the lumen (the balloon in the bucket)
        if re.search(r"(?i)\b(bahar|outside)\b", c) and re.search(r"(?i)\blumen\s+(?:hai|is|hota)\b", c) and \
                not re.search(r"(?i)\bstroma\b", c):
            out.append(f"the outside called the lumen ({c[:70]!r}); the outside is the stroma")
        if re.search(r"(?i)\b(andar|inside)\b", c) and re.search(r"(?i)\bstroma\s+(?:hai|is|hota)\b", c) and \
                not re.search(r"(?i)\blumen\b", c):
            out.append(f"the inside called the stroma ({c[:70]!r}); the inside is the lumen")
        # water is split on the lumen side, its H⁺ freed into the lumen
        if re.search(r"(?i)\b(paani|water|H₂O|H2O)\b", c) and re.search(r"(?i)\b(toot|tod|split)\w*", c):
            for m in re.finditer(PLACE + r"\s+(?:mein|me|main|ki\s+taraf|side|in)\b", c, re.I):
                if _side(m.group(1)) == "low" and not re.search(r"(?i)lumen", c):
                    out.append(f"water split into the {m.group(1).lower()} ({c[:70]!r}); PS II splits water on the "
                               "lumen side")
    # water's four H⁺ leave over the S-state cycle (1 : 0 : 1 : 2), one or two at a time, never all at once (Astra and
    # Navin, 17 December 2026: k18 line 10.4 said "chaar H⁺ ek saath"; corrected in its next version)
    if re.search(r"(?i)\b(paani|water|H₂O|H2O)\b", text) and re.search(r"(?i)\b(toot|tod|split)\w*", text):
        for c in _clauses(text):
            if re.search(H_PLUS, c, re.I) and re.search(AT_ONCE, c) and not NOT.search(c):
                out.append(f"water's H⁺ said to leave all at once ({c[:70]!r}); its four H⁺ leave over the S-state "
                           "cycle (1 : 0 : 1 : 2), one or two at a time")
    # the line read as claims and checked against knowledge kept as data (bie/brain/gyaan.py, 17 December 2026)
    out += [f"gyaan {x}" for x in gyaan.claims(text)]
    return out


def charges(film: dict) -> list[str]:
    """Charged things shown or moving without their charge."""
    out = []
    for shot in film.get("shots") or []:
        for n, s in enumerate(shot.get("sentences") or [], 1):
            where = f"{shot.get('id')} sentence {n}"
            named = [("a moving thing", str(m.get("what") or "")) for m in s.get("moves") or []]
            named += [("a moving thing's name", str(m.get("label") or "")) for m in s.get("moves") or []]
            named += [("a name", str(p.get("label") or "")) for p in s.get("pins") or []]
            named += [("a written word", str(w.get("text") or "")) for w in s.get("words") or []]
            for r in s.get("reacts") or []:
                named += [("a joining's input", str(i.get("what") or "")) for i in r.get("inputs") or []]
            for kind, text in named:
                for m in re.finditer(r"(?<![\w⁺⁻+\-₂])(H|e|NADP)(?![\w⁺⁻+\-₂])", text):
                    if m.group(1) == "NADP" and re.match(r"\s*(reductase|reduct)", text[m.end():], re.I):
                        continue
                    if m.group(1) == "e" and kind == "a written word":
                        continue
                    if m.group(1) == "H" and (re.search(r"(?i)hydrogen|\bcarrier|\batoms?\b", text) or
                                              kind == "a joining's input" or _counted(text, m.start())):
                        continue                  # a hydrogen atom in a joining (H → H⁺ + e⁻), the book's "H carrier"
                    out.append(f"{where}: {kind} says {text[:40]!r}: {CHARGED[m.group(1).lower()]} without its "
                               "charge")
    return out


def _canon(text: str) -> str:
    return str(text or "").replace("NAD+", "NAD⁺").replace("NADP+", "NADP⁺").replace("H2O2", "H₂O₂").replace(
        "FADH2", "FADH₂").replace("H2O", "H₂O")


def _has(text: str, name: str) -> bool:
    return bool(re.search(r"(?<![\w⁺₂])" + re.escape(name) + r"(?![\w⁺₂])", text))


def confusions(film: dict, question: dict) -> list[str]:
    """A molecule named in one line that neither the heading's book nor the film's other lines name, where they name
    its look-alike (NADH in one line of a film that says NADPH everywhere else)."""
    book = _canon(" ".join(str(p.get("point") or "") for p in question.get("points") or []))
    rows = []
    for shot in film.get("shots") or []:
        for n, s in enumerate(shot.get("sentences") or [], 1):
            rows.append((f"{shot.get('id')} sentence {n}", _canon(" ".join(
                [str(s.get("roman") or "")] + [str(p.get("label") or "") for p in s.get("pins") or []]))))
    out = []
    for k, (where, text) in enumerate(rows):
        others = book + " " + " ".join(t for j, (_, t) in enumerate(rows) if j != k)
        for wrong, right in LOOKALIKES:
            if _has(text, wrong) and not _has(others, wrong) and _has(others, right):
                out.append(f"{where}: {wrong} where the book and the film's other lines speak of {right}")
    return out


def _counted(text: str, at: int) -> bool:
    """An H counted as an atom beside other counted atoms ("ek O, do H", "12 H aur 6 O"), not "ek H lumen mein"."""
    num = r"(?:\d+|ek|do|teen|chaar|paanch|chhe|saat|aath|nau|das|one|two|four)"
    return bool(re.search(r"(?i)\b" + num + r"\s*$", text[:at])) and bool(
        re.search(r"(?i)\b" + num + r"\s+[CON]\b", text))


def bare_charges(text: str) -> list[str]:
    """H and NADP said without their charge in a line's words (NADP reductase and a hydrogen atom are right)."""
    out = []
    for m in re.finditer(r"(?<![\w⁺⁻+\-₂])(H|NADP)(?![\w⁺⁻+\-₂])", str(text or "")):
        after = text[m.end():m.end() + 14].lower()
        if m.group(1) == "NADP" and after.lstrip().startswith(("reductase", "reduct", "ko kam")):
            continue
        if m.group(1) == "H" and (after.lstrip().startswith(("atom", "ion", "carrier")) or
                                  re.search(r"(?i)hydrogen|\batoms?\b", text) or _counted(text, m.start())):
            continue                                # a hydrogen atom, a hydrogen ion, the book's "H carrier" (filmA)
        out.append(f"{m.group(1)} said without its charge ({CHARGED[m.group(1).lower()]})")
    return out


def words(film: dict, question: dict | None = None) -> list[str]:
    """The checks on what a film says and shows that need no picture areas: claims, charges and look-alikes."""
    out, previous = [], ""
    for shot in film.get("shots") or []:
        for n, s in enumerate(shot.get("sentences") or [], 1):
            roman = str(s.get("roman") or "")
            shown = [v for b in [*(s.get("badlo") or []), *([] if n > 1 else shot.get("vastu") or [])] for v in (b.get("maan") or {}).values() if isinstance(v, str)] + [str(w.get("text") or "") for w in s.get("words") or []] + [str(w.get("text") or w.get("words") or "") for w in s.get("sketch") or []]
            out += [f"{shot.get('id')} sentence {n}: {x}" for x in claims(roman) + bare_charges(roman) + list(dict.fromkeys(f"untrue as it is written: {q}" for t in [roman, *shown] for q in barabar.jhooth(re.sub(r"[⟦⟧⟬⟭⟪⟫⦃⦄]", "", t))))
                    + [f"gyaan {c}" for c in gyaan.claims_in_context(previous, roman)]]
            previous = roman
    out += charges(film)
    if question:
        out += confusions(film, question)
    return out


# ---- the picture's areas ------------------------------------------------------------------------------------------

def _norm(name) -> str:
    from bie.brain.chhaya_film import norm
    return norm(name)


def _inside(pt, area: dict) -> bool:
    x, y = float(pt[0]), float(pt[1])
    poly = area.get("poly")
    if poly and len(poly) >= 3:
        hit = False
        for i in range(len(poly)):
            x1, y1 = poly[i]
            x2, y2 = poly[(i + 1) % len(poly)]
            if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / ((y2 - y1) or 1e-9) + x1:
                hit = not hit
        return hit
    box = area.get("box")
    return bool(box) and box[0] <= x <= box[2] and box[1] <= y <= box[3]


def _distance(pt, area: dict) -> float:
    box = area.get("box")
    if not box:
        return 0.0
    x, y = float(pt[0]), float(pt[1])
    dx = max(box[0] - x, 0, x - box[2])
    dy = max(box[1] - y, 0, y - box[3])
    return (dx * dx + dy * dy) ** 0.5


def _world(maps: dict, shot: dict) -> dict:
    worlds = {_norm(k): v for k, v in (maps.get("worlds") or {}).items()}
    return worlds.get(_norm(shot.get("place"))) or {}


def _station(names: list[str]):
    """(chain, index) of the one station of one chain these area names agree on, or None."""
    found = set()
    for ci, chain in enumerate(CHAINS):
        for si, station in enumerate(chain):
            for n in names:
                if any(n == a or n.startswith(a + " ") or n.endswith(" " + a) for a in station):
                    found.add((ci, si))
    return found.pop() if len(found) == 1 else None


def _sides(names: list[str]) -> set:
    return {s for s in (_side(n) for n in names) if s}


def roads(film: dict, maps: dict) -> list[str]:
    """Electrons going back along their chain; H⁺ running from the high side to the low side with no gate."""
    out = []
    for shot in film.get("shots") or []:
        areas = {k: v for k, v in (_world(maps, shot).get("areas") or {}).items()
                 if isinstance(v, dict) and float(v.get("share") or 0) < 35}
        if not areas:
            continue
        for n, s in enumerate(shot.get("sentences") or [], 1):
            gate_here = bool(GATES.search(str(s.get("roman") or ""))) or any(
                GATES.search(str(a.get("part") or "")) for a in s.get("acts") or [])
            for m in s.get("moves") or []:
                pts = m.get("points") or []
                what = _norm(m.get("what"))
                if len(pts) < 2 or m.get("loop"):
                    continue
                goal = _named_area(str(m.get("to") or ""), areas) if m.get("to") else None
                if goal and _inside(pts[0], goal[2]) is False and _distance(pts[-1], goal[2]) > \
                        _distance(pts[0], goal[2]) + 5 and not _inside(pts[-1], goal[2]):
                    out.append(f"{shot.get('id')} sentence {n}: {m.get('what')} goes to {m.get('to')!r} but its road "
                               "runs away from it")
                    continue
                a = [_norm(k) for k, v in areas.items() if _inside(pts[0], v)]
                b = [_norm(k) for k, v in areas.items() if _inside(pts[-1], v)]
                if what in ("e-", "electron"):
                    sa, sb = _station(a), _station(b)
                    if sa and sb and sa[0] == sb[0] and sb[1] < sa[1]:
                        out.append(f"{shot.get('id')} sentence {n}: an electron goes back along its chain, from "
                                   f"{a[0]!r} to {b[0]!r}")
                elif what in ("h+", "proton"):
                    fa, fb = _sides(a), _sides(b)
                    if fa == {"high"} and fb == {"low"} and not gate_here and not any(
                            GATES.search(x) for x in a + b) and not NOT.search(str(s.get("roman") or "")):
                        out.append(f"{shot.get('id')} sentence {n}: H⁺ run from the high side ({a[0]!r}) to the low "
                                   f"side ({b[0]!r}) with no ATP synthase to let them through")
    return out


def _named_area(label: str, areas: dict):
    """The area a name names: the longest area name equal to the name or to one side of its '='."""
    sides = [_norm(x) for x in re.split(r"\s*=\s*", label) if x.strip()]
    best = None
    for k, v in areas.items():
        nk = _norm(k)
        if len(nk) < 2 or not isinstance(v, dict):
            continue
        if any(nk == s for s in sides) and (best is None or len(nk) > len(best[0])):
            best = (nk, k, v)
    return best


def names(film: dict, maps: dict, far: float = 12.0) -> list[str]:
    """Names whose point is far (``far`` % of the picture) from the area the picture calls by that name."""
    out = []
    for shot in film.get("shots") or []:
        areas = _world(maps, shot).get("areas") or {}
        if not areas:
            continue
        for n, s in enumerate(shot.get("sentences") or [], 1):
            for p in s.get("pins") or []:
                if p.get("card") or p.get("bubble") or not p.get("label"):
                    continue
                hit = _named_area(str(p["label"]), areas)
                if not hit or float(hit[2].get("share") or 0) >= 35:
                    continue
                pt = (float(p.get("x") or 0), float(p.get("y") or 0))
                if _inside(pt, hit[2]):
                    continue
                d = _distance(pt, hit[2])
                if d > far:
                    out.append(f"{shot.get('id')} sentence {n}: the name {p['label']!r} points {d:.0f} % away from "
                               f"its thing {hit[1]!r}")
    return out


def picture(film: dict, maps: dict) -> list[str]:
    """The checks that need the picture's areas: roads and names, by the science known here and by what the line itself says (``raah``, any subject)."""
    if not isinstance(maps, dict):
        return []
    from . import raah
    return roads(film, maps) + names(film, maps) + raah.dekho(film, maps)["galti"]
