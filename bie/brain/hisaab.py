"""The ledger engine: equations that must balance (books half A, part 3; register R3).

SAB.md 2d (ii) counts 18 predicted R3 faults (atoms, charge, energy, water, NADH totals), most in chemistry. BIE could
count atoms and charge only for species handed over one by one (``animation_intelligence.chemistry_animation_grammar``,
whose counter missed brackets: Ca(OH)₂ came out as Ca O H₂). This module reads an equation the way a book or a script
writes it and says what does not balance. It calls no AI.

- ``atoms(formula)``: a formula's atoms with brackets, hydrates and charges: "Ca(OH)₂", "CuSO₄·5H₂O", "Cr₂O₇²⁻", "e⁻".
- ``species(token)``: one term of an equation with its coefficient, phase and charge; the cell's carriers and the
  sugars and acids of photosynthesis and respiration are known by name (NADP⁺, ATP, RuBP, PGA, pyruvate ...).
- ``balance(text)``: what does not balance in "6CO₂ + 12H₂O → C₆H₁₂O₆ + 6O₂ + 6H₂O": each element, and the charge.
  When a term is known only by name, only what that name pins down is counted (carbon and phosphorus for RuBP;
  hydrogen and oxygen are left out, because books write "ADP + Pi → ATP" without its water, and phosphorus is counted
  only when the equation names ATP, ADP or Pi or has phosphates on both sides, because books write "PEP + CO₂ → OAA" without its Pi).
- ``equations_in(text)`` finds written equations in running text and ``check(text)`` returns findings shaped like the
  number engine's (``bie.brain.ank``).
"""
from __future__ import annotations

import re
import sys
from collections import Counter
from dataclasses import dataclass, field
from fractions import Fraction

ELEMENTS = set("""H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr
Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au
Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og""".split())
SUB = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")
SUPER = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻", "0123456789+-")
ARROW = re.compile(r"\s*(?:→|⟶|⇌|⇄|⟷|↔|⟹|-+>|=+>)\s*")
IGNORED = {"energy", "light", "heat", "sunlight", "hν", "hv", "δ", "Δ", "enzyme", "catalyst", "chlorophyll",
           "electricity", "uv", "work"}


class NotAFormula(ValueError):
    pass


KAN = {"e⁻": ("electron",), "H⁺": ("proton",)}       # what a line calls a particle a form writes by its sign
AKELA_NAHI = ("e⁻",)                                  # never met alone in water or in a cell: always on an atom, a molecule or a metal

def atoms(formula: str) -> Counter:
    """Atoms in a formula, brackets and hydrates included: Ca(OH)₂ -> Ca 1, O 2, H 2; CuSO₄·5H₂O -> Cu 1, S 1, O 9, H 10.
    Raises NotAFormula when a symbol is not an element."""
    text = formula.translate(SUB).replace(" ", "")
    total = Counter()
    for part in re.split(r"[·•.*]", text):
        if not part:
            continue
        m = re.match(r"(\d+)(.*)", part)
        times, part = (int(m.group(1)), m.group(2)) if m else (1, part)
        for k, v in _group(part).items():
            total[k] += v * times
    if not total:
        raise NotAFormula(formula)
    return total


def _group(text: str) -> Counter:
    stack, i = [Counter()], 0
    while i < len(text):
        ch = text[i]
        if ch in "([{":
            stack.append(Counter())
            i += 1
        elif ch in ")]}":
            if len(stack) == 1:
                raise NotAFormula(text)
            inner = stack.pop()
            m = re.match(r"\d+", text[i + 1:])
            n = int(m.group(0)) if m else 1
            for k, v in inner.items():
                stack[-1][k] += v * n
            i += 1 + (m.end() if m else 0)
        else:
            m = re.match(r"([A-Z][a-z]?)(\d*)", text[i:])
            if not m or m.group(1) not in ELEMENTS:
                raise NotAFormula(text)
            stack[-1][m.group(1)] += int(m.group(2) or 1)
            i += m.end()
    if len(stack) != 1:
        raise NotAFormula(text)
    return stack[0]


# Known by name: what the name pins down, and its charge when books print it. Carriers use their fully protonated
# formulas, so ATP + H₂O -> ADP + Pi balances; NAD⁺ + 2e⁻ + H⁺ -> NADH balances in hydrogen and in charge.
NAMED = {
    "ATP": ("C10H16N5O13P3", None), "ADP": ("C10H15N5O10P2", None), "AMP": ("C10H14N5O7P", None),
    "Pi": ("H3PO4", None), "iP": ("H3PO4", None), "PPi": ("H4P2O7", None),
    "NAD+": ("C21H28N7O14P2", 1), "NADH": ("C21H29N7O14P2", 0), "NADP+": ("C21H29N7O17P3", 1),
    "NADPH": ("C21H30N7O17P3", 0), "FAD": ("C27H33N9O15P2", 0), "FADH2": ("C27H35N9O15P2", 0),
    "CoA": ("C21H36N7O16P3S", 0),
}
# Sugars and acids by name: only carbon, phosphorus and coenzyme A are pinned down (the book's own ledger of carbons).
CARBONS = {
    "rubp": (5, 2), "ribulose bisphosphate": (5, 2), "ribulose-1,5-bisphosphate": (5, 2), "pga": (3, 1),
    "3-pga": (3, 1), "3-phosphoglycerate": (3, 1), "3-phosphoglyceric acid": (3, 1), "phosphoglyceric acid": (3, 1),
    "g3p": (3, 1), "pgal": (3, 1), "glyceraldehyde-3-phosphate": (3, 1), "glyceraldehyde 3-phosphate": (3, 1),
    "triose phosphate": (3, 1), "bpga": (3, 2), "1,3-bisphosphoglycerate": (3, 2), "dhap": (3, 1),
    "pep": (3, 1), "phosphoenolpyruvate": (3, 1), "oaa": (4, 0), "oxaloacetate": (4, 0), "oxaloacetic acid": (4, 0),
    "malate": (4, 0), "malic acid": (4, 0), "pyruvate": (3, 0), "pyruvic acid": (3, 0), "lactate": (3, 0),
    "lactic acid": (3, 0), "glucose": (6, 0), "fructose": (6, 0), "sucrose": (12, 0), "citrate": (6, 0),
    "citric acid": (6, 0), "isocitrate": (6, 0), "α-ketoglutarate": (5, 0), "alpha-ketoglutarate": (5, 0),
    "α-ketoglutaric acid": (5, 0), "succinate": (4, 0), "succinic acid": (4, 0), "fumarate": (4, 0),
    "fumaric acid": (4, 0), "glucose-6-phosphate": (6, 1), "fructose-6-phosphate": (6, 1),
    "fructose-1,6-bisphosphate": (6, 2), "fructose 1,6-bisphosphate": (6, 2), "ethanol": (2, 0), "ethyl alcohol": (2, 0),
    "acetaldehyde": (2, 0), "acetyl coa": (2, 0, 1), "acetyl-coa": (2, 0, 1), "succinyl coa": (4, 0, 1),
    "succinyl-coa": (4, 0, 1), "ruBP": (5, 2),
}
CARBON_KNOWS = ("C", "P", "CoA")
PHOSPHATES = {"ATP", "ADP", "AMP", "Pi", "iP", "PPi"}


@dataclass
class Term:
    text: str
    coefficient: Fraction
    counts: Counter
    charge: int | None              # None when the book does not print it and the name does not fix it
    knows: tuple | None = None      # the elements this term pins down; None = every element (a formula)
    named: bool = False             # known by name, not by formula
    name: str = ""


def _charge(mark: str) -> int:
    t = mark.translate(SUPER).replace("–", "-").replace("−", "-").replace("^", "")
    sign = -1 if "-" in t else 1
    digits = re.sub(r"[+-]", "", t)
    if digits:
        return sign * int(digits)
    return sign * len(re.findall(r"[+-]", t))


TERM = re.compile(
    r"^(?P<coef>\d+(?:\.\d+)?|\d+/\d+|½|¼|¾|⅓|⅔)?\s*"
    r"(?P<body>.+?)"
    r"(?P<charge>[⁰¹²³⁴⁵⁶⁷⁸⁹]*[⁺⁻]+|\^\d*[+\-−–]|(?<=[A-Za-z\])₀-₉\d])[+\-−–](?=$|\s|\())?"
    r"\s*(?P<phase>\((?:g|l|s|aq)\))?$")
FRACTIONS = {"½": Fraction(1, 2), "¼": Fraction(1, 4), "¾": Fraction(3, 4), "⅓": Fraction(1, 3), "⅔": Fraction(2, 3)}


def species(token: str) -> Term | None:
    """One term ("6CO₂", "2e⁻", "NADP⁺", "2 PGA", "Cr₂O₇²⁻(aq)"); None when it is a word to leave out (light, energy);
    raises NotAFormula when it is neither."""
    t = token.strip().strip(",;")
    if not t or t.lower() in IGNORED:
        return None
    if t.lower() in CARBONS and t[0].isdigit():                      # "3-PGA": the 3 belongs to the name, it is not how many
        c = CARBONS[t.lower()]
        return Term(token, Fraction(1), Counter({"C": c[0], "P": c[1], "CoA": c[2] if len(c) > 2 else 0}), None, CARBON_KNOWS, True, t.lower())
    m = TERM.match(t)
    if not m:
        raise NotAFormula(token)
    coef_text, body = m.group("coef"), m.group("body").strip()
    if coef_text == "1":
        raise NotAFormula(token)        # "1 O₂": books never print a 1; it is a stacked ½ that lost its 2
    coef = FRACTIONS.get(coef_text) or (Fraction(coef_text) if coef_text else Fraction(1))
    if body.lower() in IGNORED:
        return None
    if " " in body and body.lower() not in CARBONS:
        raise NotAFormula(token)        # "Cu O", "C H OH": the text layer lost a subscript; never guess it
    if m.group("charge") and re.search(r"\d$", body) and not re.search(r"[⁺⁻]", m.group("charge")):
        raise NotAFormula(token)        # "Fe3+": 3+ or 3 atoms and +? a superscript lost; never guess it
    charge = _charge(m.group("charge")) if m.group("charge") else None
    if body in ("e", "e⁻") or (body == "e" and charge == -1):
        return Term(token, coef, Counter(), -1)
    key = body.translate(SUB) + ("+" if charge and charge > 0 else "")
    if key in NAMED or body.translate(SUB) in NAMED:
        formula, fixed = NAMED.get(key) or NAMED[body.translate(SUB)]
        return Term(token, coef, atoms(formula), fixed if charge is None else charge, None, True, body.translate(SUB))
    low = body.lower()
    if low in CARBONS or body in CARBONS:
        c = CARBONS.get(low) or CARBONS[body]
        counts = Counter({"C": c[0], "P": c[1], "CoA": c[2] if len(c) > 2 else 0})
        return Term(token, coef, counts, charge, CARBON_KNOWS, True, low)
    counts = atoms(body)
    return Term(token, coef, counts, 0 if charge is None else charge)


def _split_side(side: str) -> list[str]:
    # "+" between terms has spaces round it; a charge's "+" sticks to its formula ("H+ + OH–")
    return [p for p in re.split(r"\s+\+\s+|\s+\+(?=\d)|(?<=[₀-₉)\]a-z])\s*\+\s+(?=[A-Z\d½(])", side) if p.strip()]


@dataclass
class Equation:
    text: str
    left: list = field(default_factory=list)
    right: list = field(default_factory=list)


def equation(text: str) -> Equation | None:
    """The two sides of a written equation; None when it is not one this engine can read."""
    parts = ARROW.split(text.strip())
    if len(parts) != 2 or not parts[0].strip() or not parts[1].strip():
        return None
    try:
        left = [s for s in (species(p) for p in _split_side(parts[0])) if s]
        right = [s for s in (species(p) for p in _split_side(parts[1])) if s]
    except (NotAFormula, ValueError, ZeroDivisionError):
        return None
    if not left or not right:
        return None
    if not re.search(r"[\d₀-₉⁺⁻+\-–−]", text) and all(re.fullmatch(r"[A-Z]{1,2}", t.text.strip()) for t in left + right):
        return None                     # "S → P", "E + S → ES": letters for things (enzyme, substrate), not formulas
    return Equation(text.strip(), left, right)


def balance(eq: Equation | str) -> list[str]:
    """What does not balance: one line per element whose count differs, and one for the charge. Empty when it
    balances (or when nothing it can count is written)."""
    if isinstance(eq, str):
        eq = equation(eq)
        if eq is None:
            return []
    terms = eq.left + eq.right
    named = any(t.named for t in terms)
    phosphates = (not named or any(t.name in PHOSPHATES for t in terms)
                  or (any(t.counts.get("P") for t in eq.left) and any(t.counts.get("P") for t in eq.right)))
    elements = set()
    for t in terms:
        elements |= set(t.counts)
    out = []
    for el in sorted(elements):
        if named and el in ("H", "O"):
            continue        # "ADP + Pi -> ATP": books leave out water when the cell's molecules are named
        if el == "P" and not phosphates:
            continue        # "PEP + CO₂ -> OAA": a Pi left out, unless phosphates are counted on both sides
        if any(t.knows is not None and el not in t.knows for t in terms):
            continue
        a = sum(t.coefficient * t.counts.get(el, 0) for t in eq.left)
        b = sum(t.coefficient * t.counts.get(el, 0) for t in eq.right)
        if a != b:
            out.append(f"{el}: {_n(a)} on the left, {_n(b)} on the right")
    if all(t.charge is not None for t in terms):
        a = sum(t.coefficient * t.charge for t in eq.left)
        b = sum(t.coefficient * t.charge for t in eq.right)
        if a != b:
            out.append(f"charge: {_n(a, True)} on the left, {_n(b, True)} on the right")
    return out


def _n(x: Fraction, signed: bool = False) -> str:
    s = str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"
    return ("+" + s if signed and x > 0 else s)


ARROWS = "→⟶⇌⇄⟷↔"
LINE_EQUATION = re.compile(rf"[^\n.;:?!]*?[{ARROWS}][^\n;:?!]*")
TERM_RUN = r"(?:\d+\s)?[^\s+]+"
EQUATION_NUMBER = re.compile(r"\s*\(\d+(?:\.\d+)*[a-z]?\)\s*$")
LABEL = re.compile(r"^\s*\((?:[ivx]+|[a-h]|\d+)\)\s*")
# A book shows equations that are meant not to balance yet: skeletons to balance, and the steps of balancing.
NOT_YET = re.compile(r"(?i)\b(?:skeletal|skeleton|unbalanced|balanc(?:e|ed|ing)\b|step\s*\d|half[ -]reaction|"
                     r"oxidation half|reduction half)")


def equations_in(text: str, whole_lines: bool = False) -> list[tuple[int, Equation]]:
    """Written equations in text: (where, equation).

    ``whole_lines``: an equation counts only when its whole line is the equation (an equation number "(5.4)" or a label
    "(ii)" aside) and the line does not run on into the next ("... +" or a next line starting with "+" or an arrow).
    That is the mode for a book's text layer, which breaks displayed equations across lines. An equation within
    500 characters after (or 300 before) words about balancing ("skeletal", "balance", "Step 2", "half reaction";
    two-column pages put the words after the equation) is left alone:
    books show skeletons and half-done steps that are meant not to balance yet. Otherwise a stretch round
    an arrow is narrowed to the terms next to it, so "Yahan 2H₂O → 4H⁺ + O₂ + 4e⁻ hota hai" reads as the equation
    alone (the mode for a script's lines)."""
    out = []
    if whole_lines:
        lines = text.split("\n")
        pos = 0
        for i, line in enumerate(lines):
            start, pos = pos, pos + len(line) + 1
            if not any(a in line for a in ARROWS):
                continue
            body = LABEL.sub("", EQUATION_NUMBER.sub("", line)).strip().rstrip(".,")
            nxt = lines[i + 1].strip() if i + 1 < len(lines) else ""
            prev = lines[i - 1].strip() if i else ""
            if re.search(rf"[+{ARROWS}]\s*$", body) or re.match(rf"[+{ARROWS}]", nxt) or re.search(rf"[+{ARROWS}]\s*$", prev):
                continue
            if re.match(rf"^[+{ARROWS}]", body):
                continue
            if NOT_YET.search(text[max(0, start - 500):start]) or NOT_YET.search(text[pos:pos + 300]):
                continue
            eq = equation(body)
            if eq is not None:
                out.append((start, eq))
        return out
    for m in LINE_EQUATION.finditer(text):
        chunk = m.group(0)
        left, arrow, right = re.split(rf"([{ARROWS}])", chunk, maxsplit=1)
        left_terms = re.findall(rf"(?:{TERM_RUN}\s\+\s)*{TERM_RUN}\s*$", left)
        right_terms = re.match(rf"^\s*(?:{TERM_RUN}\s\+\s)*{TERM_RUN}", right)
        if not left_terms or not right_terms:
            continue
        candidate = f"{left_terms[0].strip()} {arrow} {right_terms.group(0).strip()}".rstrip(".,")
        eq = equation(candidate)
        if eq is not None:
            out.append((m.start() + chunk.find(left_terms[0].strip()), eq))
    return out


def claims_balance(eq: Equation, whole_lines: bool = False) -> bool:
    """Whether a written arrow claims an equation. "ATP → ADP", "H₂O → O₂" and "CO₂ → glucose" on a screen are labels of
    a change, not equations: an equation has a "+" on a side. On a book's own equation line, two formulas
    ("N₂O₄ ⇌ 2NO₂") are an equation too, but not two named molecules."""
    if len(eq.left) + len(eq.right) >= 3:
        return True
    return whole_lines and not any(t.named for t in eq.left + eq.right)


def lost_subscripts_explain(eq: Equation) -> bool:
    """Whether a "2" lost from one or two single atoms would balance it: "N (g) + O (g) ⇌ 2NO(g)" is N₂ + O₂ with the
    text layer's subscripts gone (Chemistry 6, whose subscript digits sit in a hidden font). A book's real slips are
    not of that shape: CaCo₃, a charge off by four, an H₂SO₄ short by a whole molecule."""
    import itertools
    terms = eq.left + eq.right
    singles = [(i, el) for i, t in enumerate(terms) if t.knows is None for el, n in t.counts.items() if n == 1]
    for k in (1, 2):
        for pick in itertools.combinations(singles, k):
            trial = [Term(t.text, t.coefficient, Counter(t.counts), t.charge, t.knows, t.named, t.name) for t in terms]
            for i, el in pick:
                trial[i].counts[el] = 2
            if not [x for x in balance(Equation(eq.text, trial[:len(eq.left)], trial[len(eq.left):]))
                    if not x.startswith("charge")]:
                return True
    return False


def check(text: str, whole_lines: bool = False) -> list[dict]:
    """Every written equation in the text that does not balance, as findings (``whole_lines`` for a book's text, where
    an imbalance a lost subscript explains is left alone)."""
    found = []
    for where, eq in equations_in(text, whole_lines):
        if not claims_balance(eq, whole_lines):
            continue
        if whole_lines and balance(eq) and lost_subscripts_explain(eq):
            continue
        lines = balance(eq)
        if lines:
            found.append({"kind": "balance", "says": eq.text, "start": where,
                          "why": f"'{eq.text}' does not balance: " + "; ".join(lines)})
    return found


def main(argv=None) -> int:
    for line in (argv if argv is not None else sys.argv[1:]):
        lines = balance(line)
        print(line, "->", "balances" if not lines else "; ".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
