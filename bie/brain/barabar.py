"""Is an equation of numbers true as it is written? (1 January 2027)

Why. Looking through twelve films of Physics 2.4 by eye, Claude found "20 m/s = 40 m" over the bar of a car that came at 20 m/s and stopped in 40 m. Every check had passed it: the bar stood there, its length was right,
the words were readable. What is written with "=" is a statement, and a statement of numbers and units can be worked out by code alone, in any subject and on any screen: a film, the notes, a game, a script.

- ``jhooth(text)``: what is untrue in it: two sides of one "=" (or "≈") that both come out as numbers and are not the same number, or not of the same kind (a speed and a length). A side with a letter in it ("v₀ + at"), a
  chemical formula or a name is nobody's to work out here and is left alone.

A side is read as people write it: ½, squares, "2(3 + 4)", "1/3.6 m/s" is the number and then its unit. What is rounded is allowed for: half of the last place that is written, and for "≈" a little more.
A mole "is" so many grams, degrees Celsius and kelvin are two scales, and "1 cm = 50 km" is a map's scale: these are not called untrue."""
from __future__ import annotations

import re

from . import soch

UPAR = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")
BHAAG = re.compile(r"[;,](?=\s)|\n|:\s|(?<!\w)(?:aur|yaani|toh|lekin|par|se|hai|hain|and|so|but|is)(?!\w)")      # where one statement ends and another begins
DO_PAIMANE = ({"n"}, {"°"}, {"K"})
GOL = 0.005                                                 # of a sum whose own numbers are rounded: "√(2 × 0.21 / 9.8) = √0.043"
LAGBHAG = 0.06                                              # what "≈" allows
PEECHHE = re.compile(r"(?i)(.*[\d²³)%])\s+(?!(?:lakh|crore|karod|hazaa?r|million|billion|thousand|darjan|dozen)\b)[^\W\d_]{3,}(?:\s+[^\d=≈]*)?")      # "5 × 5 = 25 hota hai": the words after it are the sentence's
NAQSHA = 999.0                                              # "1 cm = 50 km": from here on it is a scale


def _paksh(text: str) -> tuple | None:
    """(value, unit or None) of one side; None when it is not made of numbers alone."""
    said = re.sub(r"(?<=[\d)])([⁰¹²³⁴⁵⁶⁷⁸⁹]+)", lambda m: "^" + m.group(1).translate(UPAR), str(text or "").strip(" .;:'’‘\"“”"))
    said = re.sub(r"½\s*(?=[\d(])", "0.5 × ", re.sub(r"½(?=\s*[×*])", "0.5", said))
    said = re.sub(r"(?<=\d)\s*\((?=[\d+−√(-])", " × (", re.sub(r"^\s*\+\s*(?=\d)", "", said))
    if not re.search(r"\d", said) or len(re.findall(r"['’‘\"“”]", str(text or ""))) % 2:      # one quotation mark: a part of something longer ("'−4, +4 +4' = 4")
        return None
    last = re.fullmatch(r"(.*[/÷×*+−-].*\d)\s*([^\d\s()+×÷*−-][^\d()+×÷*]*(?:[²³⁻¹\s]\S*)*)", said)      # "1/3.6 m s⁻¹": the number, and then its unit
    unit = soch.ikai(last.group(2).strip()) if last else None
    try:
        if unit and soch.ganit(last.group(1))[1] is None:
            return soch.ganit(last.group(1))[0] * unit[0], unit[1]
        return soch.ganit(said)
    except (ValueError, OverflowError, KeyError):
        return None


def _ant(text: str) -> str:
    """The last side of an equation without the words that follow it in its sentence."""
    if _paksh(text) is not None:
        return text
    m = PEECHHE.fullmatch(text)
    return m.group(1) if m else text


def _dheel(text: str) -> float:
    """Half of the last place of a number as it is written, in base units; 0 for a sum."""
    own = re.fullmatch(r"\s*[+−-]?\s*\d+(?:\.(\d+))?\s*(\D.*)?", str(text))
    unit = soch.ikai(own.group(2).strip()) if own and own.group(2) else None
    return 0.5 * 10 ** -len(own.group(1) or "") * float(unit[0] if unit else 1) if own and (unit or not own.group(2)) else 0.0


def jhooth(text) -> list:
    """What is untrue in a text's equations of numbers, in words; [] when nothing is, or nothing can be worked out."""
    out = []
    for part in BHAAG.split(str(text or "")):
        bits = re.split(r"\s*([=≈])\s*", part or "")
        bits[-1] = _ant(bits[-1].strip())
        sides = [(_paksh(bits[i]), bits[i].strip()) for i in range(0, len(bits), 2)] if len(bits) > 2 else []
        for i, ((a, said), (b, then)) in enumerate(zip(sides, sides[1:])):
            sign = bits[2 * i + 1]
            if a is None or b is None:
                continue
            if a[1] and b[1] is not None and a[1] != b[1] or b[1] and a[1] is not None and a[1] != b[1]:
                if not any(u and set(u) <= m for u in (a[1], b[1]) for m in DO_PAIMANE):
                    out.append(f"{said} {sign} {then}: the two are not of one kind")
                continue
            x, y = float(a[0]), float(b[0])
            if bool(a[1]) != bool(b[1]):                 # "7.5 × (10/60) = 1.25 km": the sum is in the unit of the side that has one
                own = re.search(r"[^\W\d][^\d=]*$|%\s*$", said if a[1] else then)
                unit = soch.ikai(own.group(0).strip()) if own else None
                if not unit:
                    continue
                x, y = (x / float(unit[0]), y) if a[1] else (x, y / float(unit[0]))
            room = max(_dheel(said), _dheel(then), (LAGBHAG if sign == "≈" else GOL) * max(abs(x), abs(y)) if sign == "≈" or not (_dheel(said) and _dheel(then)) else 0.0) + 1e-9 * max(abs(x), abs(y), 1.0)
            scale = re.fullmatch(r"1\s*[^\W\d]+", said) and min(abs(x), abs(y)) > 0 and max(abs(x), abs(y)) >= NAQSHA * min(abs(x), abs(y))
            if abs(x - y) > room and not scale:
                out.append(f"{said} {sign} {then}: {x:.6g} is not {y:.6g}")
    return out
