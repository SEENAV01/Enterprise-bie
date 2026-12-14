"""The number engine: a book's numbers, units and constants, done by code (books half A, part 3; registers R2 and R3).

SAB.md 2d (ii) counts 67 predicted faults of kind R2 across the 62 chapters (numbers, units, dimensions) and builds the
number engine and the constants table first among the registers. This module is that engine. It calls no AI.

- ``read_numbers(text)`` finds each printed number with its power of ten, its multiplier and its unit, the way books and
  the reader print them: "1.6 × 10⁻¹⁹ C", "6.4 ´ 10⁶ m" (a Symbol-font times), "1.06 ×10–10m" (a superscript lost, its
  minus kept), "3,50,000" (Indian grouping), "20 lakh", "3 × 10⁸ metre per second".
- ``unit(text)`` gives a unit's dimensions and its factor to SI ("kg m² s⁻² K⁻¹", "J/mol K", "L atm", "km h⁻¹", "joule").
- ``CONSTANTS`` is a table of sourced constants (CODATA 2018 for the physical constants, IAU and IUGG for the earth and
  the sky, standard reference values for water), each with the names books and Hinglish scripts call it by.
- ``round_book(x, n)`` and ``sig_figs(text)`` follow Physics chapter 1 (keph101, section 1.3.2): only the first dropped
  digit decides, and a dropped 5 leaves an even digit as it is and raises an odd one (2.745 → 2.74, 2.735 → 2.74).
  Decimal arithmetic, never floats.
- ``same_dimensions(equation, symbols)`` says whether the two sides of a formula have the same dimensions
  ("v = 2gh" does not; "Cv = (3/2)RT" does not).
- ``check(text)`` reads a chapter's or a script's text and returns findings: a named constant printed with a value that is
  not its value (often a lost minus: e = 1.602176634 × 10¹⁹ C), one constant given two values that disagree, "1 X = Y Z"
  conversions that do not hold, numbers grouped wrongly ("1,500,00"), superscripts the text layer lost ("× 1019"),
  dimension formulas that are not the named quantity's ("energy ... [ML²T⁻¹]") and formulas whose sides differ.

Findings are advice for the writer and the checks; a value the engine cannot tie to a unit or a name is left alone.
"""
from __future__ import annotations

import argparse
import functools
import json
import math
import re
import sys
from dataclasses import dataclass
from decimal import ROUND_DOWN, ROUND_HALF_EVEN, Decimal, InvalidOperation
from fractions import Fraction

from bie.math_intelligence.dimensional_analysis import Dimension, combine

AXES = ("M", "L", "T", "I", "Theta", "N", "J")
AXIS_NAME = {"M": "M", "L": "L", "T": "T", "I": "A", "Theta": "K", "N": "mol", "J": "cd"}
SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺", "0123456789-+")
TO_SUP = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")
DASH = "−–‒-"


def dim(**k) -> Dimension:
    return Dimension(**k)


ONE = Dimension()
LENGTH, MASS, TIME, CURRENT, TEMPERATURE, AMOUNT = dim(L=1), dim(M=1), dim(T=1), dim(I=1), dim(Theta=1), dim(N=1)
AREA, VOLUME = dim(L=2), dim(L=3)
VELOCITY, ACCELERATION = dim(L=1, T=-1), dim(L=1, T=-2)
FORCE, ENERGY, POWER = dim(M=1, L=1, T=-2), dim(M=1, L=2, T=-2), dim(M=1, L=2, T=-3)
PRESSURE, MOMENTUM, ACTION = dim(M=1, L=-1, T=-2), dim(M=1, L=1, T=-1), dim(M=1, L=2, T=-1)
CHARGE, VOLTAGE = dim(T=1, I=1), dim(M=1, L=2, T=-3, I=-1)


def formula(d: Dimension) -> str:
    """NCERT's way of writing dimensions: [M L² T⁻²]; a dimensionless quantity is [M⁰ L⁰ T⁰]."""
    parts = []
    for axis in AXES:
        p = getattr(d, axis)
        if p:
            parts.append(AXIS_NAME[axis] + ("" if p == 1 else str(p).translate(TO_SUP)))
    return "[" + (" ".join(parts) or "M⁰ L⁰ T⁰") + "]"


# --- units: symbol -> (dimensions, factor to SI)
UNITS: dict[str, tuple[Dimension, float]] = {
    "m": (LENGTH, 1.0), "g": (MASS, 1e-3), "s": (TIME, 1.0), "A": (CURRENT, 1.0), "K": (TEMPERATURE, 1.0),
    "mol": (AMOUNT, 1.0), "cd": (dim(J=1), 1.0),
    "N": (FORCE, 1.0), "J": (ENERGY, 1.0), "W": (POWER, 1.0), "Pa": (PRESSURE, 1.0), "Hz": (dim(T=-1), 1.0),
    "C": (CHARGE, 1.0), "V": (VOLTAGE, 1.0), "Ω": (dim(M=1, L=2, T=-3, I=-2), 1.0), "F": (dim(M=-1, L=-2, T=4, I=2), 1.0),
    "T": (dim(M=1, T=-2, I=-1), 1.0), "Wb": (dim(M=1, L=2, T=-2, I=-1), 1.0), "H": (dim(M=1, L=2, T=-2, I=-2), 1.0),
    "S": (dim(M=-1, L=-2, T=3, I=2), 1.0), "Wh": (ENERGY, 3600.0),
    "eV": (ENERGY, 1.602176634e-19), "cal": (ENERGY, 4.184), "erg": (ENERGY, 1e-7), "dyne": (FORCE, 1e-5),
    "bar": (PRESSURE, 1e5), "atm": (PRESSURE, 101325.0), "mmHg": (PRESSURE, 133.322387415),
    "torr": (PRESSURE, 101325 / 760), "Torr": (PRESSURE, 101325 / 760),
    "L": (VOLUME, 1e-3), "ml": (VOLUME, 1e-6), "cc": (VOLUME, 1e-6), "Å": (LENGTH, 1e-10),
    "u": (MASS, 1.66053906660e-27), "amu": (MASS, 1.66053906660e-27), "M": (dim(L=-3, N=1), 1e3),
    "min": (TIME, 60.0), "h": (TIME, 3600.0), "hr": (TIME, 3600.0), "d": (TIME, 86400.0), "yr": (TIME, 3.15576e7),
    "ly": (LENGTH, 9.4607304725808e15), "AU": (LENGTH, 1.495978707e11), "pc": (LENGTH, 3.0856775814913673e16),
    "kmph": (VELOCITY, 1000 / 3600), "ha": (AREA, 1e4),
    "rad": (ONE, 1.0), "sr": (ONE, 1.0), "°": (ONE, math.pi / 180), "%": (ONE, 0.01), "ppm": (ONE, 1e-6),
    "°C": (TEMPERATURE, 1.0),      # a temperature difference; a reading in °C is 273.15 more in K
    "oC": (TEMPERATURE, 1.0),      # "4oC": a degree sign the text layer gave as a small o
}
# Units with more than one definition in use: the calorie is 4.184 J (thermochemical), 4.1855 J (at 15 °C) or 4.1868 J
# (international table); a conversion within this share is not a fault.
UNIT_SPREAD = {"cal": 0.0007}
PREFIXED = {"m", "g", "s", "A", "K", "mol", "N", "J", "W", "Pa", "Hz", "C", "V", "Ω", "F", "T", "Wb", "H", "S", "eV", "cal",
            "bar", "L", "M", "pc", "Wh"}
PREFIX = {"Y": 1e24, "Z": 1e21, "E": 1e18, "P": 1e15, "T": 1e12, "G": 1e9, "M": 1e6, "k": 1e3, "h": 1e2, "d": 1e-1,
          "c": 1e-2, "m": 1e-3, "µ": 1e-6, "μ": 1e-6, "u": 1e-6, "n": 1e-9, "p": 1e-12, "f": 1e-15}
WORDS = {"metre": "m", "meter": "m", "kilometre": "km", "kilometer": "km", "centimetre": "cm", "centimeter": "cm",
         "millimetre": "mm", "millimeter": "mm", "micrometre": "µm", "micrometer": "µm", "micron": "µm",
         "nanometre": "nm", "nanometer": "nm", "angstrom": "Å", "gram": "g", "gramme": "g", "kilogram": "kg",
         "milligram": "mg", "tonne": "Mg", "second": "s", "minute": "min", "hour": "h", "day": "d", "year": "yr",
         "ampere": "A", "kelvin": "K", "mole": "mol", "newton": "N", "joule": "J", "kilojoule": "kJ", "watt": "W",
         "kilowatt": "kW", "pascal": "Pa", "hertz": "Hz", "coulomb": "C", "volt": "V", "ohm": "Ω", "farad": "F",
         "tesla": "T", "weber": "Wb", "henry": "H", "calorie": "cal", "kilocalorie": "kcal", "atmosphere": "atm",
         "litre": "L", "liter": "L", "millilitre": "ml", "milliliter": "ml", "electronvolt": "eV", "hectare": "ha",
         "degree": "°", "radian": "rad", "lightyear": "ly"}
WORDS.update({w + ("es" if w.endswith(("ch", "s")) else "s"): u for w, u in list(WORDS.items())
              if w not in ("hertz", "kelvin")})
WORDS.update({"light-year": "ly", "light-years": "ly", "henries": "H", "electron-volt": "eV", "electron-volts": "eV"})
POWER_WORD = {"square": 2, "cubic": 3, "squared": 2, "cubed": 3}
MULTIPLIER = {"thousand": 3, "lakh": 5, "lakhs": 5, "million": 6, "crore": 7, "crores": 7, "billion": 9, "trillion": 12}

UNIT_TOKEN = re.compile(
    r"(?P<sym>°C|°|%|[A-Za-zµμΩÅ][A-Za-zµμΩ]*(?:-[a-z]+)?)"
    r"(?P<pow>[⁻⁺]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+|\^\s?\(?[−–\-+]?\d+\)?|[−–\-]\d(?!\d)|\d(?![\d.,]))?")


def _symbol(sym: str):
    """One unit symbol or word -> (dimensions, factor), or None."""
    if sym in WORDS:
        sym = WORDS[sym]
    elif sym.lower() in WORDS:
        sym = WORDS[sym.lower()]
    if sym in UNITS:
        return UNITS[sym]
    if len(sym) > 1 and sym[0] in PREFIX and sym[1:] in UNITS and sym[1:] in PREFIXED:
        d, f = UNITS[sym[1:]]
        return d, f * PREFIX[sym[0]]
    return None


def _power(text: str | None) -> int:
    if not text:
        return 1
    t = text.translate(SUP).replace("^", "").replace("(", "").replace(")", "").replace(" ", "")
    for d in DASH:
        t = t.replace(d, "-")
    return int(t)


@dataclass(frozen=True)
class Unit:
    text: str
    dim: Dimension
    factor: float


def _read_unit(text: str, start: int = 0, end: int | None = None):
    """The longest unit that starts at ``start`` (after at most one space): (Unit, end) or (None, start)."""
    end = len(text) if end is None else end
    pos, d, f, sign, pending, last, best = start, ONE, 1.0, 1, 1, None, None
    while pos < end:
        at = pos + re.match(r"[ \t]?(?:[·⋅*][ \t]?)?", text[pos:end]).end()
        if text.startswith("/", at):
            sign, pos = -1, at + 1
            continue
        if best is not None and re.match(r"per\b", text[at:end]):
            sign, pos = -1, at + 3
            continue
        if text.startswith("(", at) and sign == -1:
            pos = at + 1
            continue
        m = UNIT_TOKEN.match(text, at, end)
        if not m or (m.end() < end and text[m.end()].isalnum()):
            break
        sym, low = m.group("sym"), m.group("sym").lower()
        if low in ("square", "cubic"):
            pending, pos = POWER_WORD[low], m.end()
            continue
        if low in ("squared", "cubed") and last is not None:
            extra = sign * (POWER_WORD[low] - 1)
            d, f = combine(d, last[0], extra), f * last[1] ** extra
            pos = m.end()
            best = (pos, d, f)
            continue
        got = _symbol(sym)
        if got is None:
            break
        p = sign * _power(m.group("pow")) * pending
        d, f = combine(d, got[0], p), f * got[1] ** p
        last, pending, pos = got, 1, m.end()
        if text.startswith(")", pos):
            pos += 1
        best = (pos, d, f)
    if best is None:
        return None, start
    stop, d, f = best
    return Unit(text[start:stop].strip(), d, f), stop


@functools.lru_cache(maxsize=512)
def unit(text: str) -> Unit | None:
    """A unit written alone: "kg m² s⁻²", "J/mol K", "km h⁻¹", "metre per second". None when it is not all a unit."""
    text = text.strip()
    got, stop = _read_unit(text)
    return got if got is not None and stop >= len(text.rstrip(").")) else None


# --- numbers
MANTISSA = r"\d{1,3}(?:,\d{2,3})+(?:\.\d+)?|\d+(?:\.\d+)?|\.\d+"
NUMBER = re.compile(
    rf"(?<![\w.,/^⁰¹²³⁴⁵⁶⁷⁸⁹])(?P<sign>[−–-](?=[\d.]))?(?P<mant>{MANTISSA})"
    r"(?:(?P<times>[ \t]?[×xX´✕][ \t]?10)"
    r"(?:[ \t]?\^[ \t]?\(?(?P<caret>[−–\-+]?[ \t]?\d+)\)?|(?P<sup>[⁻⁺]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+)"
    r"|[ \t]?(?P<dash>[−–][ \t]?\d{1,2})(?!\d)|(?P<glued>\d{1,2})(?![\d.,]))?"
    r"|(?P<e>[eE][+-]?\d+)(?![\w]))?"
    r"(?:[ \t](?P<mult>thousand|lakhs?|million|crores?|billion|trillion)\b)?")


def grouping(mantissa: str) -> str:
    """How a number's digits are grouped: "plain", "indian" (3,50,000), "international" (350,000) or "wrong"."""
    whole = mantissa.split(".")[0]
    if "," not in whole:
        return "plain"
    groups = whole.split(",")
    if all(len(g) == 3 for g in groups[1:]):
        return "international"
    if len(groups[-1]) == 3 and all(len(g) == 2 for g in groups[1:-1]) and len(groups[0]) <= 2:
        return "indian"
    return "wrong"


def sig_figs(mantissa: str) -> int:
    """Significant figures as printed (keph101 1.3): zeros before the first non-zero digit do not count; trailing zeros
    count after a decimal point and not without one (123 m = 12300 cm has three)."""
    t = mantissa.replace(",", "").lstrip("+-−–")
    if "." in t:
        digits = t.replace(".", "").lstrip("0")
        return max(len(digits), 1)
    digits = t.lstrip("0").rstrip("0")
    return max(len(digits), 1)


@dataclass(frozen=True)
class Number:
    text: str
    start: int
    end: int
    value: Decimal              # the printed number with its power of ten and multiplier, without its unit
    sig: int
    unit: Unit | None
    lost_superscript: bool      # "× 1019": the text layer lost the exponent's superscript
    grouping: str
    power: int = 0              # the printed power of ten

    @property
    def si(self) -> float | None:
        if self.unit is None:
            return None
        return float(self.value) * self.unit.factor

    @property
    def ulp(self) -> Decimal:
        """One unit in the last printed place; 0 for an exact 1 ("1 atm = ...")."""
        if self.value == 0:
            return Decimal(0)
        if self.value == 1 and self.sig == 1:
            return Decimal(0)
        return Decimal(1).scaleb(self.value.adjusted() - self.sig + 1)

    def as_json(self) -> dict:
        return {"says": self.text, "value": str(self.value), "unit": self.unit.text if self.unit else "",
                "si": self.si, "sig": self.sig}


def read_numbers(text: str) -> list[Number]:
    out = []
    for m in NUMBER.finditer(text):
        mant = m.group("mant")
        try:
            value = Decimal(mant.replace(",", ""))
        except InvalidOperation:
            continue
        if m.group("sign"):
            value = -value
        exp, lost = 0, False
        if m.group("times"):
            if m.group("caret"):
                exp = _power(m.group("caret"))
            elif m.group("sup"):
                exp = _power(m.group("sup"))
            elif m.group("dash"):
                exp = _power(m.group("dash"))
            elif m.group("glued") and m.group("glued").strip("0"):
                exp, lost = int(m.group("glued")), True        # "2×1030 kg": 10³⁰ with its superscript lost
            elif m.group("glued"):
                value *= int("10" + m.group("glued"))          # "× 100" is a product (a percentage), not a power
            else:
                exp = 1
        elif m.group("e"):
            exp = int(m.group("e")[1:])
        power = exp
        if m.group("mult"):
            exp += MULTIPLIER[m.group("mult")]
        value = value.scaleb(exp)
        u, stop = _read_unit(text, m.end())
        end = stop if u else m.end()
        out.append(Number(text[m.start():end], m.start(), end, value, sig_figs(mant), u, lost, grouping(mant), power))
    return out


# --- rounding the way the book teaches
def round_book(x, n: int) -> Decimal:
    """Round to ``n`` significant figures by keph101 1.3.2: only the first dropped digit decides; above 5 raises, below 5
    leaves, and a 5 raises an odd digit and leaves an even one. Works on the printed digits (Decimal), never on floats."""
    d = x if isinstance(x, Decimal) else Decimal(str(x))
    if d == 0 or n < 1:
        return d
    keep = Decimal(1).scaleb(d.adjusted() - n + 1)
    first_dropped = d.quantize(keep.scaleb(-1), rounding=ROUND_DOWN)
    return first_dropped.quantize(keep, rounding=ROUND_HALF_EVEN)


# --- constants
@dataclass(frozen=True)
class Constant:
    key: str
    name: str
    value: float
    unit: str
    source: str
    names: tuple[str, ...]
    symbols: tuple[str, ...] = ()     # matched only as "symbol = number unit" with the right dimensions
    bare: tuple[str, ...] = ()        # symbols distinctive enough to match without a unit
    spread: float = 0.0               # how much the value varies by place, condition or source (relative)
    also: tuple[str, ...] = ()        # other units books give it in; a bare number may be in any of them
    own: tuple[str, ...] = ()         # units that are this constant ("58.5 u" is a mass in u, not the value of u)

    @property
    def dim(self) -> Dimension:
        return unit(self.unit).dim if self.unit else ONE

    @property
    def si(self) -> float:
        return self.value * (unit(self.unit).factor if self.unit else 1.0)


CODATA = "CODATA 2018 (NIST)"
CONSTANTS: tuple[Constant, ...] = (
    Constant("c", "speed of light in vacuum", 299792458, "m s⁻¹", CODATA + ", exact",
             ("speed of light", "velocity of light", "speed of light in vacuum", "velocity of light in vacuum", "light ki speed", "prakash ki chaal", "prakash ki speed", "roshni ki speed"), ("c",), also=("km s⁻¹", "cm s⁻¹")),
    Constant("h", "Planck constant", 6.62607015e-34, "J s", CODATA + ", exact",
             ("planck's constant", "planck constant"), ("h",), also=("eV s", "erg s")),
    Constant("e", "elementary charge", 1.602176634e-19, "C", CODATA + ", exact",
             ("elementary charge", "charge of an electron", "charge on an electron", "electronic charge",
              "charge of a proton", "charge on a proton", "magnitude of the charge of an electron", "electron ka charge", "electron par charge", "electron ka aavesh"), ("e",)),
    Constant("me", "mass of the electron", 9.1093837015e-31, "kg", CODATA,
             ("mass of an electron", "electron mass", "rest mass of an electron", "mass of the electron", "electron ka mass", "electron ka dravyaman"),
             ("me", "mₑ", "m_e"), also=("g", "u")),
    Constant("mp", "mass of the proton", 1.67262192369e-27, "kg", CODATA,
             ("mass of a proton", "proton mass", "mass of the proton", "proton ka mass", "proton ka dravyaman"), ("mp", "mₚ", "m_p"), also=("g", "u")),
    Constant("mn", "mass of the neutron", 1.67492749804e-27, "kg", CODATA,
             ("mass of a neutron", "neutron mass", "mass of the neutron", "neutron ka mass", "neutron ka dravyaman"), ("mn", "mₙ", "m_n"), also=("g", "u")),
    Constant("u", "atomic mass unit", 1.66053906660e-27, "kg", CODATA,
             ("atomic mass unit", "unified atomic mass unit"), ("u", "amu"), also=("g",), own=("u", "amu")),
    Constant("NA", "Avogadro constant", 6.02214076e23, "mol⁻¹", CODATA + ", exact",
             ("avogadro constant", "avogadro's constant", "avogadro's number", "avogadro number"),
             ("NA", "N_A", "Nₐ"), ("NA", "N_A", "Nₐ")),
    Constant("kB", "Boltzmann constant", 1.380649e-23, "J K⁻¹", CODATA + ", exact",
             ("boltzmann constant", "boltzmann's constant"), ("k", "kB", "k_B"), ("kB", "k_B"), also=("eV K⁻¹", "erg K⁻¹")),
    Constant("R", "molar gas constant", 8.314462618, "J mol⁻¹ K⁻¹", CODATA + ", exact (NA × k)",
             ("gas constant", "universal gas constant", "molar gas constant"), ("R",), also=("L atm mol⁻¹ K⁻¹", "cal mol⁻¹ K⁻¹", "L bar mol⁻¹ K⁻¹", "erg mol⁻¹ K⁻¹")),
    Constant("F", "Faraday constant", 96485.33212, "C mol⁻¹", CODATA + ", exact (NA × e)",
             ("faraday constant", "faraday's constant"), ("F",)),
    Constant("G", "Newtonian constant of gravitation", 6.67430e-11, "N m² kg⁻²", CODATA,
             ("gravitational constant", "universal gravitational constant", "constant of gravitation",
              "universal constant of gravitation"), ("G",), also=("dyne cm² g⁻²",)),
    Constant("g", "standard acceleration due to gravity", 9.80665, "m s⁻²",
             "standard gravity (CGPM 1901, exact); 9.78 at the equator to 9.83 at the poles",
             ("acceleration due to gravity", "acceleration of gravity", "gravitational acceleration", "gurutvaiya tvaran", "gravity ka acceleration"), ("g",),
             spread=0.003, also=("cm s⁻²",)),
    Constant("sigma", "Stefan-Boltzmann constant", 5.670374419e-8, "W m⁻² K⁻⁴", CODATA + ", exact",
             ("stefan-boltzmann constant", "stefan boltzmann constant", "stefan's constant", "stefan constant"), ("σ",)),
    Constant("b", "Wien displacement constant", 2.897771955e-3, "m K", CODATA + ", exact",
             ("wien's constant", "wien constant", "wien's displacement constant", "wien displacement constant"), ("b",)),
    Constant("eps0", "permittivity of free space", 8.8541878128e-12, "C² N⁻¹ m⁻²", CODATA,
             ("permittivity of free space", "permittivity of vacuum", "vacuum permittivity", "absolute permittivity"),
             ("ε0", "ε₀", "ϵ0", "ϵ₀"), ("ε0", "ε₀", "ϵ0", "ϵ₀")),
    Constant("mu0", "permeability of free space", 1.25663706212e-6, "T m A⁻¹", CODATA,
             ("permeability of free space", "permeability of vacuum", "vacuum permeability"),
             ("µ0", "μ0", "µ₀", "μ₀"), ("µ0", "μ0", "µ₀", "μ₀")),
    Constant("RH", "Rydberg constant", 1.0973731568160e7, "m⁻¹", CODATA + " (R∞; hydrogen's own R_H is 1.09678 × 10⁷)",
             ("rydberg constant", "rydberg's constant"), ("RH", "R_H", "R∞"), spread=0.0006, also=("cm⁻¹",)),
    Constant("Ry", "Rydberg energy", 2.1798723611035e-18, "J", CODATA + " (R∞ h c)",
             ("rydberg constant", "rydberg's constant", "rydberg energy"), ("RH", "R_H"), spread=0.0006, also=("eV",)),
    Constant("a0", "Bohr radius", 5.29177210903e-11, "m", CODATA,
             ("bohr radius", "radius of the first bohr orbit", "radius of the first orbit"), ("a0", "a₀"), ("a0", "a₀")),
    Constant("atm", "standard atmosphere", 101325, "Pa", "CGPM 1954, exact",
             ("standard atmospheric pressure", "normal atmospheric pressure", "standard atmosphere"), also=("mmHg", "bar", "torr", "kPa"), own=("atm",)),
    Constant("Vm", "molar volume of an ideal gas at STP", 22.414e-3, "m³ mol⁻¹",
             CODATA + ": 22.414 L at 0 °C and 1 atm; 22.711 L at 0 °C and 1 bar (IUPAC STP since 1982)",
             ("molar volume", "molar volume of a gas", "molar volume of an ideal gas"), spread=0.0135, also=("L mol⁻¹",)),
    Constant("Re", "radius of the earth", 6.371e6, "m", "IUGG mean radius; 6378 km at the equator, 6357 km at the poles",
             ("radius of the earth", "earth's radius", "radius of earth", "mean radius of the earth", "earth ka radius", "prithvi ki trijya"), spread=0.0012, also=("km",)),
    Constant("De", "diameter of the earth", 1.2742e7, "m", "twice the IUGG mean radius",
             ("diameter of the earth", "earth's diameter", "diameter of earth"), spread=0.0012, also=("km",)),
    Constant("Me", "mass of the earth", 5.9722e24, "kg", "IAU 2015 (GM of the earth divided by G)",
             ("mass of the earth", "earth's mass", "mass of earth", "earth ka mass", "prithvi ka dravyaman")),
    Constant("Ms", "mass of the sun", 1.98847e30, "kg", "IAU 2015 nominal solar mass parameter divided by G",
             ("mass of the sun", "sun's mass", "solar mass", "mass of sun", "sun ka mass", "surya ka dravyaman")),
    Constant("Rs", "radius of the sun", 6.957e8, "m", "IAU 2015 nominal solar radius",
             ("radius of the sun", "sun's radius", "solar radius", "radius of sun")),
    Constant("Mm", "mass of the moon", 7.342e22, "kg", "NASA lunar fact sheet",
             ("mass of the moon", "moon's mass", "mass of moon")),
    Constant("Rm", "radius of the moon", 1.7374e6, "m", "NASA lunar fact sheet (mean radius)",
             ("radius of the moon", "moon's radius", "radius of moon")),
    Constant("dm", "distance of the moon from the earth", 3.844e8, "m",
             "NASA lunar fact sheet (mean; 3.63 to 4.06 × 10⁸ m)",
             ("distance of the moon from the earth", "distance between the earth and the moon", "earth-moon distance",
              "distance of the moon"), spread=0.06, also=("km",)),
    Constant("AU", "astronomical unit (mean earth-sun distance)", 1.495978707e11, "m", "IAU 2012, exact; the earth's "
             "distance from the sun goes from 1.471 to 1.521 × 10¹¹ m",
             ("astronomical unit", "distance of the sun from the earth", "distance between the earth and the sun",
              "earth-sun distance", "distance of the earth from the sun"), spread=0.017, also=("km",), own=("AU",)),
    Constant("ly", "light year", 9.4607304725808e15, "m", "IAU (a Julian year at the speed of light), exact",
             ("light year", "light-year", "lightyear"), own=("ly", "light year", "light years", "light-year", "light-years")),
    Constant("rho_w", "density of water", 1000, "kg m⁻³", "999.97 kg m⁻³ at 4 °C, 998.2 at 20 °C (CRC Handbook)",
             ("density of water",), spread=0.003, also=("g cm⁻³",)),
    Constant("c_w", "specific heat of water", 4186, "J kg⁻¹ K⁻¹", "4184 J kg⁻¹ K⁻¹ at 25 °C, 4219 at 0 °C "
             "(CRC Handbook); 1 cal g⁻¹ °C⁻¹", ("specific heat of water", "specific heat capacity of water"),
             spread=0.008, also=("J g⁻¹ K⁻¹", "cal g⁻¹ K⁻¹", "kJ kg⁻¹ K⁻¹")),
    Constant("Lf", "latent heat of fusion of ice", 3.34e5, "J kg⁻¹", "333.55 kJ kg⁻¹ (CRC Handbook)",
             ("latent heat of fusion of ice", "latent heat of fusion of water", "latent heat of melting of ice",
              "specific latent heat of fusion of ice"), spread=0.002, also=("J g⁻¹", "cal g⁻¹", "kJ kg⁻¹")),
    Constant("Lv", "latent heat of vaporisation of water", 2.256e6, "J kg⁻¹", "2257 kJ kg⁻¹ at 100 °C (CRC Handbook)",
             ("latent heat of vaporisation of water", "latent heat of vaporization of water", "latent heat of steam",
              "latent heat of vaporisation of steam", "specific latent heat of vaporisation of water"), spread=0.004, also=("J g⁻¹", "cal g⁻¹", "kJ kg⁻¹")),
)
BY_KEY = {c.key: c for c in CONSTANTS}


def _name_pattern(name: str) -> str:
    """"radius of the earth" also matches "radius of earth"; "planck's" also "planck’s" and "plancks"."""
    parts = []
    for w in name.split():
        if w in ("a", "an", "the"):
            parts.append(r"(?:(?:a|an|the)\s+)?")
        else:
            parts.append(re.escape(w).replace("'", "['’]?").replace(r"\-", r"[\s-]?") + r"\s+")
    return r"\b" + "".join(parts)[:-3] + r"\b"


def _names_regex() -> re.Pattern:
    names = sorted({(n, c.key) for c in CONSTANTS for n in c.names}, key=lambda x: -len(x[0]))
    parts = []
    for i, (n, _) in enumerate(names):
        parts.append(f"(?P<n{i}>{_name_pattern(n)})")
    return re.compile("|".join(parts), re.I), [k for _, k in names]


NAMES, NAME_KEYS = _names_regex()
GAP = re.compile(
    r"(?:[\s,:;=≈~]|\(\s*[^\s()]{1,6}\s*\)|\b(?:is|was|are|be|equal\s+to|equals|of|its|value|the|has|having|"
    r"approximately|about|nearly|roughly|taken\s+as|take|given\s+by|given\s+as|given|as)\b|"
    r"[A-Za-zεϵμµσ∞₀ₐₑₚₙ_]{1,3}\s*=|\b[A-Za-zεϵμµσ](?:[₀-₉ₐₑₚₙ∞]|_?[A-Za-z0-9])?\b)*", re.I)
SENTENCE_END = re.compile(r"(?<!\d)[.;?!](?:\s|$)")


def _judge(c: Constant, n: Number, need_unit: bool, symbol: bool = False) -> dict | None:
    """None when the printed number is this constant's value (to the printed precision and the constant's spread), or
    the number is not about it; else a finding. Magnitudes are compared ("g = –9.8 m s⁻²" takes down as negative). A
    number printed without its unit may be in any of the constant's usual units (R as 8.314 or 0.0821) and is judged
    only when it is near one of them or has its digits (a power of ten wrong); after its own symbol ("NA = ...")
    anything within a thousand times is judged."""
    if n.unit is not None:
        if n.unit.dim != c.dim or n.unit.text in c.own:
            return None
        targets = [(c.si, abs(n.si), float(n.ulp) * n.unit.factor)]
    else:
        if need_unit or n.value == 0:
            return None
        targets = [(c.si / f, abs(float(n.value)), float(n.ulp)) for f in [1.0] + [unit(u).factor for u in c.also]]
        lo, hi = (1e-3, 1e3) if symbol else (0.2, 5)
        if not any(lo < p / t < hi or _same_digits(p, t) for t, p, _ in targets):
            return None
    for true, printed, ulp in targets:
        if abs(printed - true) <= ulp + c.spread * abs(true) + 1e-12 * abs(true):
            return None
    true, printed, _ = min(targets, key=lambda x: abs(math.log10(x[1] / x[0])) if x[1] else 99)
    finding = {"kind": "constant", "constant": c.key, "says": n.text, "start": n.start,
               "why": f"{c.name} is printed as {n.text}; its value is {_show(c.value)} {c.unit} ({c.source})"}
    if any(_same_digits(p, t) for t, p, _ in targets):
        finding["why"] += "; the digits agree and the power of ten does not (often a lost minus or superscript)"
        finding["power"] = True
    elif abs(printed - true) < 1e-3 * abs(true):
        finding["why"] += "; an older or less exact value, wrong only in its last figures"
        finding["minor"] = True
    return finding


def _same_digits(a: float, b: float) -> bool:
    if a == 0 or b == 0:
        return False
    ma = abs(a) / 10 ** math.floor(math.log10(abs(a)))
    mb = abs(b) / 10 ** math.floor(math.log10(abs(b)))
    return abs(ma - mb) <= 0.02 * mb and round(math.log10(abs(a) / abs(b))) != 0


def _show(x: float) -> str:
    if x == 0:
        return "0"
    e = math.floor(math.log10(abs(x)))
    if -3 <= e <= 5:
        return f"{x:g}"
    m = f"{x / 10 ** e:.10g}"
    return f"{m} × 10{str(e).translate(TO_SUP)}"


def constants_in(text: str, numbers: list[Number] | None = None) -> list[tuple[Constant, Number, dict | None]]:
    """Each place the text gives a named constant a value: (constant, number, finding or None)."""
    numbers = read_numbers(text) if numbers is None else numbers
    by_start = sorted(numbers, key=lambda n: n.start)
    out, seen = [], set()

    def next_number(pos: int, limit: int):
        return next((n for n in by_start if pos <= n.start <= limit), None)

    for m in NAMES.finditer(text):
        i = next(int(k[1:]) for k, v in m.groupdict().items() if v is not None)
        key = NAME_KEYS[i]
        end_sentence = SENTENCE_END.search(text, m.end())
        limit = min(m.end() + 80, end_sentence.start() if end_sentence else len(text))
        n = next_number(m.end(), limit)
        if n is None or not GAP.fullmatch(text[m.end():n.start]):
            continue
        candidates = [c for c in CONSTANTS if c.key == key or (m.group(0).lower() in [x.lower() for x in c.names])]
        chosen = _choose(candidates, n)
        if chosen is None or (chosen.key, n.start) in seen:
            continue
        seen.add((chosen.key, n.start))
        gap = text[m.end():n.start]
        named_symbol = any(re.search(rf"(?<![\w]){re.escape(sym)}\s*=", gap) for sym in chosen.symbols)
        out.append((chosen, n, _judge(chosen, n, need_unit=False, symbol=named_symbol)))
    for c in CONSTANTS:
        for sym in c.symbols:
            for m in re.finditer(rf"(?<![\w.×*/])(?<!\d\s){re.escape(sym)}\s*=\s*", text):
                n = next((x for x in by_start if x.start == m.end()), None)
                if n is None or (c.key, n.start) in seen:
                    continue
                need_unit = sym not in c.bare
                if n.unit is None and need_unit:
                    continue
                if n.unit is not None and n.unit.dim != c.dim:
                    continue
                seen.add((c.key, n.start))
                out.append((c, n, _judge(c, n, need_unit=need_unit, symbol=True)))
    return sorted(out, key=lambda x: x[1].start)


def _choose(candidates: list[Constant], n: Number) -> Constant | None:
    if not candidates:
        return None
    if n.unit is not None:
        return next((c for c in candidates if c.dim == n.unit.dim), None)
    if len(candidates) == 1:
        return candidates[0]
    fits = [c for c in candidates if _judge(c, n, need_unit=False) is None and 1e-3 < abs(float(n.value) / c.si) < 1e3]
    return fits[0] if len(fits) == 1 else None


def _si_of(c: Constant, n: Number) -> tuple[float, float] | None:
    """The number's size in SI units with its last-place step; a bare number in whichever of the constant's units it
    fits. Sizes, because "a = –9.8 m s⁻²" is g taken downwards, not a second value of g."""
    if n.unit is not None:
        return abs(n.si), float(n.ulp) * n.unit.factor
    for f in [1.0] + [unit(u).factor for u in c.also]:
        true = c.si / f
        if abs(abs(float(n.value)) - true) <= float(n.ulp) + c.spread * abs(true) + 1e-12 * abs(true):
            return abs(float(n.value)) * f, float(n.ulp) * f
    return None


def two_values(found: list[tuple[Constant, Number, dict | None]]) -> list[dict]:
    """One constant given values that disagree at their own precision (3.33 × 10⁵ and 3.34 × 10⁵ J kg⁻¹). A value
    that is wrong outright has its own finding and is not counted here."""
    out = []
    by_key: dict[str, list[tuple[float, float, Number]]] = {}
    for c, n, finding in found:
        got = None if finding else _si_of(c, n)
        if got is not None:
            by_key.setdefault(c.key, []).append((*got, n))
    for key, vals in by_key.items():
        c = BY_KEY[key]
        for i in range(len(vals)):
            for j in range(i + 1, len(vals)):
                (a, ua, na), (b, ub, nb) = vals[i], vals[j]
                if abs(a - b) >= 0.999 * (ua + ub) / 2 and abs(a - b) > 1e-9 * abs(c.si):
                    out.append({"kind": "two_values", "constant": key, "says": f"{na.text} … {nb.text}",
                                "start": na.start,
                                "why": f"the text gives the {c.name} two values, {na.text} and {nb.text}; say one, or "
                                       f"say why they differ ({c.source})"})
    return out


def conversions(text: str, numbers: list[Number]) -> list[dict]:
    """"1 atm = 1.013 × 10⁵ Pa", "52.9 pm (0.529 Å)": two quantities set equal on one line must be equal."""
    out = []
    nums = sorted(numbers, key=lambda n: n.start)
    for a, b in zip(nums, nums[1:]):
        if a.unit is None or b.unit is None or a.unit.dim != b.unit.dim or a.unit.factor == b.unit.factor:
            continue
        if any(t in (a.unit.text, b.unit.text) for t in ("°C", "°", "oC")):
            continue
        gap = text[a.end:b.start]
        # on one line, or a chain the book breaks before its "≈" ("= 104.01 × 10⁵ Pa" / "≈ 104 atm", keph202; the khaka's
        # fault, 14 December 2026); an "=" on the next line may start another quantity ("10 cm" / "= 0.5 m")
        if not re.fullmatch(r"[ \t]*(?:=|≈|≅|\(|i\.e\.,?|or|,[ \t]*i\.e\.,?)[ \t]*|[ \t]*\n[ \t]*≈[ \t]*", gap):
            continue
        sa, sb = a.si, b.si
        spread = max([v for k, v in UNIT_SPREAD.items() if re.search(rf"\b\w?{k}\b", a.unit.text + " " + b.unit.text)]
                     or [0.0])
        ua, ub = float(a.ulp) * a.unit.factor, float(b.ulp) * b.unit.factor
        if abs(sa - sb) > ua + ub + spread * max(abs(sa), abs(sb)) + 1e-9 * max(abs(sa), abs(sb)):
            finding = {"kind": "conversion", "says": f"{a.text}{gap}{b.text}", "start": a.start,
                       "why": f"{a.text} is {_show(sa)} in SI units and {b.text} is {_show(sb)}; they are set equal "
                              "but are not"}
            if abs(sa - sb) < 1e-3 * max(abs(sa), abs(sb)):
                finding["why"] += " (an older or less exact value, wrong only in its last figures)"
                finding["minor"] = True
            out.append(finding)
    return out


def groupings(numbers: list[Number]) -> list[dict]:
    return [{"kind": "grouping", "says": n.text, "start": n.start,
             "why": f"{n.text} is grouped neither the Indian way (3,50,000) nor the international way (350,000); "
                    "the digits or a comma are wrong"}
            for n in numbers if n.grouping == "wrong" and n.text.count(",") >= 1 and
            any(len(g) == 3 for g in n.text.split(".")[0].split(",")[1:])]


def lost_superscripts(numbers: list[Number]) -> list[dict]:
    return [{"kind": "superscript", "says": n.text, "start": n.start,
             "why": f"{n.text}: the power of ten lost its superscript in the text layer; it means "
                    f"× 10{str(n.power).translate(TO_SUP)}, and a lost minus would make it × 10⁻{str(n.power).translate(TO_SUP)}"}
            for n in numbers if n.lost_superscript]


# --- dimensions of named quantities and of formulas
QUANTITIES = {
    "length": LENGTH, "distance": LENGTH, "displacement": LENGTH, "wavelength": LENGTH, "mass": MASS, "time": TIME,
    "time period": TIME, "area": AREA, "volume": VOLUME, "density": dim(M=1, L=-3), "speed": VELOCITY,
    "velocity": VELOCITY, "acceleration": ACCELERATION, "force": FORCE, "weight": FORCE, "thrust": FORCE,
    "momentum": MOMENTUM, "linear momentum": MOMENTUM, "impulse": MOMENTUM, "work": ENERGY, "energy": ENERGY,
    "kinetic energy": ENERGY, "potential energy": ENERGY, "heat": ENERGY, "torque": ENERGY,
    "moment of force": ENERGY, "power": POWER, "pressure": PRESSURE, "stress": PRESSURE,
    "young's modulus": PRESSURE, "bulk modulus": PRESSURE, "shear modulus": PRESSURE, "modulus of rigidity": PRESSURE,
    "strain": ONE, "angle": ONE, "refractive index": ONE, "relative density": ONE, "frequency": dim(T=-1),
    "angular velocity": dim(T=-1), "angular frequency": dim(T=-1), "angular acceleration": dim(T=-2),
    "angular momentum": ACTION, "planck's constant": ACTION, "planck constant": ACTION, "moment of inertia": dim(M=1, L=2),
    "surface tension": dim(M=1, T=-2), "spring constant": dim(M=1, T=-2), "force constant": dim(M=1, T=-2),
    "coefficient of viscosity": dim(M=1, L=-1, T=-1), "viscosity": dim(M=1, L=-1, T=-1),
    "gravitational constant": dim(M=-1, L=3, T=-2), "universal gravitational constant": dim(M=-1, L=3, T=-2),
    "gravitational potential": dim(L=2, T=-2), "gravitational intensity": ACCELERATION,
    "specific heat": dim(L=2, T=-2, Theta=-1), "specific heat capacity": dim(L=2, T=-2, Theta=-1),
    "latent heat": dim(L=2, T=-2), "heat capacity": dim(M=1, L=2, T=-2, Theta=-1),
    "boltzmann constant": dim(M=1, L=2, T=-2, Theta=-1), "gas constant": dim(M=1, L=2, T=-2, Theta=-1, N=-1),
    "thermal conductivity": dim(M=1, L=1, T=-3, Theta=-1), "temperature": TEMPERATURE, "electric current": CURRENT,
    "current": CURRENT, "charge": CHARGE, "electric charge": CHARGE, "potential difference": VOLTAGE,
    "electric potential": VOLTAGE, "resistance": dim(M=1, L=2, T=-3, I=-2), "capacitance": dim(M=-1, L=-2, T=4, I=2),
    "electric field": dim(M=1, L=1, T=-3, I=-1), "magnetic field": dim(M=1, T=-2, I=-1),
    "amount of substance": AMOUNT, "luminous intensity": dim(J=1), "stefan's constant": dim(M=1, T=-3, Theta=-4),
}
QUANTITY = re.compile(r"\b(" + "|".join(sorted((re.escape(q).replace("'", "['’]?") for q in QUANTITIES),
                                              key=len, reverse=True)) + r")\b", re.I)
DIM_TERM = r"(?:M|L|T|K|A|I|θ|Θ|mol|cd)(?:\s?\^\s?\(?[−–\-]?\d+\)?|[⁻]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+|\s?[−–\-]\s?\d|\d)?"
DIM_BRACKET = rf"\[\s*(?:{DIM_TERM}\s*)+\]"
BRACKET_POWER = r"(?:[⁻]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+|\^\s?[−–\-]?\d+|[−–\-]?\d(?![\d.]))?"
DIM_EXPR = re.compile(rf"{DIM_BRACKET}{BRACKET_POWER}(?:\s*[/×]?\s*{DIM_BRACKET}{BRACKET_POWER})*")
DIM_AXIS = {"M": "M", "L": "L", "T": "T", "K": "Theta", "θ": "Theta", "Θ": "Theta", "A": "I", "I": "I", "mol": "N",
            "cd": "J"}


def dimension_formula(text: str) -> Dimension | None:
    """[M L² T⁻²], [ML2T–2], [L]/[T], [M] [L]/[T]2, [M⁰ L T⁻¹] -> Dimension; None when it is not one."""
    total, sign = ONE, 1
    for m in re.finditer(rf"({DIM_BRACKET})({BRACKET_POWER})|(/)", text):
        if m.group(3):
            sign = -1
            continue
        outer = _power(m.group(2).strip()) if m.group(2) and m.group(2).strip() else 1
        for t in re.finditer(r"(mol|cd|M|L|T|K|A|I|θ|Θ)(\s?\^\s?\(?[−–\-]?\d+\)?|[⁻]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+|\s?[−–\-]\s?\d|\d)?",
                             m.group(1)):
            p = _power(t.group(2).strip()) if t.group(2) else 1
            total = combine(total, Dimension(**{DIM_AXIS[t.group(1)]: 1}), sign * p * outer)
        sign = 1
    return total


def dimension_slips(text: str) -> list[dict]:
    out = []
    for m in DIM_EXPR.finditer(text):
        before = text[max(0, m.start() - 200):m.start()]
        if not re.search(r"dimension", before, re.I):
            continue
        sentence_start = max(before.rfind(". "), before.rfind("\n"), -1) + 1
        window = before[sentence_start:]
        names = list(QUANTITY.finditer(window))
        if not names:
            continue
        name = names[-1]
        gap = window[name.end():]
        if "[" in gap or not re.fullmatch(r"[\s,:;=]*(?:(?:is|are|has|have|the|of|its|dimensions?|dimensional|"
                                          r"formula|given|by|as|written|=)\s*[,:;=]*\s*)*", gap, re.I):
            continue
        if re.search(r"[×·*/]\s*$", window[:name.start()]):
            continue
        want = QUANTITIES[name.group(1).lower().replace("’", "'")]
        got = dimension_formula(m.group(0))
        if got is not None and got != want:
            out.append({"kind": "dimension", "says": text[max(0, m.start() - 200) + sentence_start:m.end()].strip(),
                        "start": m.start(),
                        "why": f"the dimensions of {name.group(1)} are {formula(want)}; the text says {m.group(0)}"})
    return out


# formulas
KINEMATICS = {"v": "m s⁻¹", "u": "m s⁻¹", "a": "m s⁻²", "g": "m s⁻²", "t": "s", "s": "m", "h": "m", "x": "m", "m": "kg",
              "F": "N", "ρ": "kg m⁻³", "ω": "s⁻¹", "λ": "m", "ν": "s⁻¹", "Cv": "J mol⁻¹ K⁻¹", "Cp": "J mol⁻¹ K⁻¹",
              "C_v": "J mol⁻¹ K⁻¹", "C_p": "J mol⁻¹ K⁻¹"}
FRACTIONS = {"½": Fraction(1, 2), "¼": Fraction(1, 4), "¾": Fraction(3, 4), "⅓": Fraction(1, 3), "⅔": Fraction(2, 3)}
FUNCTIONS = ("sin", "cos", "tan", "log", "ln", "exp")


class Unjudged(Exception):
    """The formula has a symbol or a shape the engine does not know; it is left alone."""


class Mismatch(Exception):
    pass


def _vec(d: Dimension) -> tuple:
    return tuple(Fraction(getattr(d, a)) for a in AXES)


def _dims_of(expr: str, symbols: dict) -> tuple:
    table = {k: (_vec(v) if isinstance(v, Dimension) else _vec(unit(v).dim if v else ONE)) for k, v in symbols.items()}
    keys = sorted(table, key=len, reverse=True)
    toks, i = [], 0
    s = expr.replace("×", "*").replace("·", "*").replace("⋅", "*").replace("−", "-").replace("–", "-")
    while i < len(s):
        ch = s[i]
        if ch.isspace():
            i += 1
            continue
        if ch in FRACTIONS:
            toks.append(("num", FRACTIONS[ch]))
            i += 1
            continue
        m = re.match(r"\d+(?:\.\d+)?", s[i:])
        if m:
            toks.append(("num", Fraction(m.group(0))))
            i += m.end()
            continue
        m = re.match(r"[⁻⁺]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+", s[i:])
        if m:
            toks.append(("sup", Fraction(_power(m.group(0)))))
            i += m.end()
            continue
        if ch in "+-*/^()√=":
            toks.append(("op", ch))
            i += 1
            continue
        fn = next((f for f in FUNCTIONS if s.startswith(f, i) and not s[i + len(f):i + len(f) + 1].isalpha()), None)
        if fn:
            toks.append(("fn", fn))
            i += len(fn)
            continue
        if s.startswith("π", i):
            toks.append(("num", Fraction(3)))
            i += 1
            continue
        key = next((k for k in keys if s.startswith(k, i)), None)
        if key is None:
            raise Unjudged(f"unknown symbol at {s[i:i + 6]!r}")
        toks.append(("sym", key))
        i += len(key)
    pos = 0

    def peek():
        return toks[pos] if pos < len(toks) else ("end", None)

    def take():
        nonlocal pos
        if pos >= len(toks):
            raise Unjudged("the formula ends too soon")
        pos += 1
        return toks[pos - 1]

    def add_like(a, b):
        if a != b:
            raise Mismatch((a, b))
        return a

    def expr_():
        left = term()
        while peek() in (("op", "+"), ("op", "-")):
            take()
            left = add_like(left, term())
        return left

    def term():
        left = power()
        while True:
            t = peek()
            if t in (("op", "*"), ("op", "/")):
                take()
                right = power()
                left = tuple(x + y if t[1] == "*" else x - y for x, y in zip(left, right))
            elif t[0] in ("num", "sym", "fn") or t in (("op", "("), ("op", "√")):
                right = power()
                left = tuple(x + y for x, y in zip(left, right))
            else:
                return left

    def power():
        base = unary()
        while True:
            t = peek()
            if t[0] == "sup":
                take()
                base = tuple(x * t[1] for x in base)
            elif t == ("op", "^"):
                take()
                neg = False
                if peek() == ("op", "-"):
                    take()
                    neg = True
                n = take()
                if n[0] != "num":
                    raise Unjudged("a power that is not a number")
                base = tuple(x * (-n[1] if neg else n[1]) for x in base)
            else:
                return base

    def unary():
        t = peek()
        if t == ("op", "-"):
            take()
            return unary()
        if t == ("op", "√"):
            take()
            return tuple(x / 2 for x in unary())
        return primary()

    def primary():
        t = take()
        if t[0] == "num":
            return (Fraction(0),) * len(AXES)
        if t[0] == "sym":
            return table[t[1]]
        if t == ("op", "("):
            v = expr_()
            if take() != ("op", ")"):
                raise Unjudged("unbalanced brackets")
            return v
        if t[0] == "fn":
            v = primary()
            if any(v):
                raise Mismatch((v, (Fraction(0),) * len(AXES)))
            return v
        raise Unjudged(f"unexpected {t}")

    sides = []
    while True:
        sides.append(expr_())
        if peek() == ("op", "="):
            take()
            continue
        if peek()[0] != "end":
            raise Unjudged("leftover text")
        break
    return sides


def same_dimensions(equation: str, symbols: dict | None = None) -> str | None:
    """None when every side of the equation has the same dimensions (or the engine cannot judge it); else what differs.
    ``symbols`` maps each symbol to a unit ("m s⁻¹") or a Dimension; the default is ``KINEMATICS``."""
    try:
        sides = _dims_of(equation, KINEMATICS if symbols is None else symbols)
    except Unjudged:
        return None
    except Mismatch as e:
        a, b = e.args[0]
        return f"'{equation}' adds things of different dimensions: {_fmt(a)} and {_fmt(b)}"
    if len(sides) > 1 and any(s != sides[0] for s in sides[1:]):
        return f"the two sides of '{equation}' have different dimensions: " + " and ".join(_fmt(s) for s in sides)
    return None


def _fmt(v: tuple) -> str:
    parts = []
    for axis, p in zip(AXES, v):
        if p:
            q = str(p) if p.denominator == 1 else f"{p.numerator}/{p.denominator}"
            parts.append(AXIS_NAME[axis] + ("" if p == 1 else q.translate(TO_SUP) if "/" not in q else f"^({q})"))
    return "[" + (" ".join(parts) or "M⁰ L⁰ T⁰") + "]"


EQUATION = re.compile(r"(?<![\w])((?:Cv|Cp|C_v|C_p|[vuagtshxmFρωλν])(?:[²³]|\^\d)?\s*=\s*[^=\n,;:]{1,60}?)"
                      r"(?=$|[\n,;:]|\.\s|\.$|\s(?:and|where|so|is|for|when|if)\b)")


def formula_slips(text: str, symbols: dict | None = None) -> list[dict]:
    """Formulas in running text whose two sides differ ("v = 2gh"). Left alone: a symbol given a value with a unit
    ("a = 5 m s⁻²"), a side with no symbol ("t = 2"), words ("m = mass"), and worked examples with their own
    numbers ("x = 5t + 2t²"), whose coefficients carry units the text does not print."""
    out = []
    for m in EQUATION.finditer(text):
        lhs, rhs = m.group(1).split("=", 1)
        rhs = re.split(r"\s(?=[A-Za-z]{3,})", rhs.strip())[0].strip().rstrip(".")
        eq = f"{lhs.strip()} = {rhs}"
        if any(n.unit is not None for n in read_numbers(rhs)):
            continue
        if not re.search(r"[A-Za-zρωλν]", rhs) or re.search(r"[A-Za-z]{4,}", rhs):
            continue
        if re.search(r"\d", rhs.replace("2", "").replace("3", "").replace("4", "")):
            continue
        why = same_dimensions(eq, symbols)
        if why:
            out.append({"kind": "formula", "says": eq, "start": m.start(), "why": why})
    return out


# --- everything together
# kelvin printed as a small k inside a unit ("kg m² s⁻² k⁻¹", both Class 11 books' SI tables) or named so ("The Kelvin,
# symbol k"): k is the prefix kilo (10³); the kelvin's symbol is K (SI Brochure, 9th ed., BIPM 2019, Table 2)
KELVIN_SMALL = re.compile(r"(?:\b(?:kg|mol|J|W|N|Pa|m|s|A)\s*(?:⁻?[¹²³⁴])?\s*)\bk(?=⁻[¹²³])|"
                          r"(?<![A-Za-z])(?:kg|mol|J|m|s)(?:⁻?[¹²³⁴])?k(?=⁻[¹²³])|"
                          r"\b[Kk]elvin\s*,?\s*symbol\s+k\b")


def unit_case(text: str) -> list[dict]:
    """A unit symbol in the wrong case: the kelvin printed as "k" (a lost capital the screen would copy)."""
    return [{"kind": "unit_case", "says": m.group(0), "start": m.start(),
             "why": "R2 unit symbol: the kelvin's symbol is K; a small k is the prefix kilo (10³). Show K on the screen "
                    "(SI Brochure, 9th edition, BIPM 2019)"} for m in KELVIN_SMALL.finditer(text)]


def check(text: str, symbols: dict | None = None, formulas: bool = True) -> list[dict]:
    """All the number findings for a text (a chapter's items or a script's lines), in reading order. ``formulas``:
    also check formulas in running text; off for a book's text layer, which loses the subscripts formulas need
    (v = v₀ + at reads as "v = v + at")."""
    text = text.replace("’", "'").replace("º", "°")
    numbers = read_numbers(text)
    found = constants_in(text, numbers)
    out = [f for _, _, f in found if f]
    out += two_values(found)
    out += conversions(text, numbers)
    out += groupings(numbers)
    out += lost_superscripts(numbers)
    out += dimension_slips(text)
    out += unit_case(text)
    if formulas:
        out += formula_slips(text, symbols)
    return sorted(out, key=lambda f: f["start"])


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="BIE's number engine: check a text's numbers, units and constants")
    parser.add_argument("path", help="a text file, or a chapter map (.json) whose items are read")
    parser.add_argument("--json", default="", help="also write the findings here")
    args = parser.parse_args(argv)
    raw = open(args.path, encoding="utf-8").read()
    if args.path.endswith(".json"):
        items = (json.loads(raw).get("items") or {})
        text = "\n".join(str(v.get("content", "")) for v in items.values())
    else:
        text = raw
    found = check(text)
    for f in found:
        print(f"- [{f['kind']}] {f['why']}")
    print(f"{len(found)} number findings")
    if args.json:
        with open(args.json, "w", encoding="utf-8") as fh:
            json.dump(found, fh, ensure_ascii=False, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
