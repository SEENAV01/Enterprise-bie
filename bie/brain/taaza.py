"""Dated facts: what a book states as current that has changed since (books half A, part 4; register R4).

SAB.md 2d (ii) counts 24 predicted R4 faults: a value that was right when the book was written ("38 ATP", "6 enzyme
classes", "Al Aziziyah 58 °C", "12 megadiversity countries"), a framework that has been replaced (Kyoto, now Paris), a
measured value the SI no longer fixes (273.16 K). This register holds each as data: the book's claim (a pattern), what
is current, as of when, and the source. It calls no AI. The writer keeps the book's value where the exam asks for it
(NIQAM S-14) and says the current one as well.

``check(text)`` returns findings shaped like the number engine's (``bie.brain.ank``). Each entry's ``as_of`` is the date
the current value was last confirmed; an entry older than ``STALE_YEARS`` is reported as needing a fresh look.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass

STALE_YEARS = 3


@dataclass(frozen=True)
class Dated:
    key: str
    claim: str          # regex (case-insensitive) for the book's dated statement
    now: str            # what is current
    as_of: str          # "YYYY" or "YYYY-MM" when the current value was confirmed
    source: str
    found: str          # where the khakas found it


DATED: tuple[Dated, ...] = (
    Dated("atp38", r"\b38\s*(?:molecules\s+of\s+)?ATP\b|\b38\s+ATPs?\b",
          "38 ATP per glucose is the old theoretical count; measured P/O ratios give about 30 to 32",
          "2005", "Hinkle, Biochim. Biophys. Acta 1706 (2005); Alberts, Molecular Biology of the Cell", "kebo112"),
    Dated("ec6", r"\b(?:six|6)\s+(?:main\s+|major\s+)?(?:classes|groups)\s+of\s+enzymes|enzymes\s+are\s+(?:divided|"
                 r"classified)\s+into\s+(?:six|6)\s+classes",
          "enzymes are in 7 classes: translocases became EC 7 in 2018", "2018", "IUBMB Enzyme Nomenclature (EC 7, 2018)",
          "kebo109"),
    Dated("co2", r"\b0\.03\s*(?:%|per\s*cent)?\s*(?:[–-]|to|and)\s*0\.04\s*(?:%|per\s*cent)",
          "atmospheric CO₂ is about 0.042 % (about 420 to 425 ppm)", "2024",
          "NOAA Global Monitoring Laboratory, Mauna Loa annual means (2023: 419 ppm; 2024: 425 ppm)", "kebo111"),
    Dated("elements", r"\belements?\b[^.]{0,40}\b(?:beyond|after|above|number)\s+(?:112|113|114)\b[^.]{0,80}\b(?:not\s+(?:yet\s+)?"
                      r"(?:fully\s+)?(?:been\s+)?(?:\w+\s+and\s+)?named|unnamed|yet\s+to\s+be\s+named)",
          "every element up to 118 is named (nihonium, moscovium, tennessine and oganesson in 2016)", "2016",
          "IUPAC (28 November 2016)", "kech102"),
    Dated("rocks", r"\b(?:oldest\b[^.]{0,40}\brocks?|rocks?\b[^.]{0,30}\bas\s+old\s+as)\b[^.]{0,40}\b3,?200\s+million\s+years",
          "the oldest known continental rocks are about 4,000 million years old (the Acasta Gneiss, Canada)", "2008",
          "Bowring and Williams 1999; Stern and Bleeker 1998 (about 4.03 billion years)", "kegy204"),
    Dated("albedo", r"\balbedo\b[^.]{0,40}\b35\s*(?:%|per\s*cent|units)|\b35\s*(?:%|per\s*cent|units)\b[\s\S]{0,260}?\balbedo\b",
          "the earth's albedo is about 29 to 30 %", "2023", "NASA CERES (top-of-atmosphere measurements)", "kegy208"),
    Dated("aziziyah", r"\bal[ -]?aziziyah?\b|\baziziya\b",
          "the world record is 56.7 °C at Death Valley (1913); WMO withdrew Al Aziziyah's 58 °C in 2012", "2012",
          "WMO World Weather and Climate Extremes Archive (2012 evaluation)", "kegy211"),
    Dated("warmest", r"\b1998\b[^.]{0,40}\bwarmest\b|\bwarmest\b[^.]{0,40}\b1998\b",
          "2024 is the warmest year on record, about 1.55 °C above pre-industrial (WMO, January 2025); check for a newer "
          "record before saying it", "2025-01", "WMO State of the Global Climate 2024", "kegy211"),
    Dated("kyoto", r"\bkyoto\s+protocol\b",
          "the Paris Agreement (2015, in force 2016) is the current climate framework; the Kyoto Protocol's last period "
          "ended in 2020", "2016", "UNFCCC", "kegy211"),
    Dated("megadiverse", r"\b(?:12|twelve)\s+mega[ -]?divers\w*\b|\bmega[ -]?diversity\s+cent\w*[\s\S]{0,40}?\b(?:12|twelve)\s+such\b",
          "17 countries are listed as megadiverse", "2023", "UNEP-WCMC / Conservation International", "kegy214"),
    Dated("gbf", r"\bconvention\s+on\s+biological\s+diversity\b",
          "the Kunming-Montreal Global Biodiversity Framework (December 2022) sets the current targets (30 by 30)", "2022",
          "CBD COP15 (December 2022)", "kegy214"),
    Dated("hotspot_iucn", r"\bhot\s*spots?\b[^.]{0,60}\b(?:identified|recognised|recognized|declared|listed)\s+by\s+"
                          r"(?:the\s+)?IUCN\b|\bIUCN\)?\s+has\s+identified\b[^.]{0,60}\bhot\s*spots?",
          "biodiversity hotspots were defined by Norman Myers (1988) and are mapped by Conservation International (36 "
          "hotspots), not by the IUCN; a hotspot needs 1,500 endemic plant species and 70 % of its habitat lost", "2016",
          "Conservation International; Myers et al., Nature 403 (2000)", "kegy214"),
    Dated("triple_point", r"\b273\.16\s*K\b[^.]{0,60}\b(?:exact|exactly|by\s+definition|defined)\b|\b(?:exact|exactly|"
                          r"by\s+definition|defined)\b[^.]{0,60}\b273\.16\s*K\b",
          "since the SI of 2019 the kelvin is fixed by the Boltzmann constant; water's triple point is measured, about "
          "273.16 K, not exact", "2019", "BIPM, SI Brochure 9th edition (2019)", "keph203"),
    Dated("willy", r"\bwilly[ -]?willies\b",
          "\"willy-willy\" is an old Australian word; such storms are called tropical cyclones (a willy-willy now means "
          "a dust devil)", "2020", "Australian Bureau of Meteorology", "kegy209"),
    Dated("states_uts", r"\b(?:29|twenty[ -]nine)\s+states\b|\b(?:7|seven)\s+union\s+territories\b",
          "India has 28 states and 8 union territories (since 26 January 2020)", "2020", "Government of India", "kegy101"),
    # 14 December 2026: the khakas' R4 and R12 faults the register had missed
    Dated("kinetin_natural", r"\bkinetin\s+does\s+not\s+occur\s+naturally\b",
          "kinetin has since been found in nature: cells form it from damaged DNA, and it is in plant tissues and in "
          "the DNA of cells", "1997", "Barciszewski et al., FEBS Letters 414, 457 (1997); 'Kinetin — 45 years on', "
          "Plant Science 148, 37 (1999)", "kebo113"),
    Dated("durgaduani", r"\bDurgaduani\b[^.?!]{0,80}\b(?:under\s+way|underway|coming\s+up|being\s+set\s+up)\b",
          "no tidal power plant was built in the Sundarbans: West Bengal's tidal projects there were cancelled for their "
          "high capital cost, and India has no tidal power plant", "2020",
          "MNRE's reply in Parliament, reported by Energetica India (9 March 2020) and Offshore Energy (31 March 2020)",
          "kegy213"),
    Dated("dm_bill", r"\bDisaster\s+Management\s+Bill\b",
          "it is the Disaster Management Act, 2005 (Act No. 53 of 2005, in force since 23 December 2005)", "2005",
          "Government of India, The Disaster Management Act, 2005", "kegy106"),
    # 16 December 2026: India's coastline, measured again on a new method
    Dated("coastline", r"\b(?:7,?516\.6|7,?517)\s*km\b|\bcoast\s*line\b[^.]{0,40}?\b6,?100\s*km\b",
          "India's coastline was measured again by a new method: 11,098.81 km in all (the high-water line on the "
          "national hydrographic charts at 1:250,000); 7,516.6 km is the count used since the 1970s", "2024",
          "Survey of India, 'Length of Coastline of India' (expert committee, 4 January 2024)", "kegy101"),
)


def check(text: str, today: int = 2026) -> list[dict]:
    """The dated-facts register's findings for a text."""
    out = []
    for d in DATED:
        for m in re.finditer(d.claim, text, re.I):
            why = f"dated: {d.now} (as of {d.as_of}; {d.source}); keep the book's statement where the exam asks it"
            if today - int(d.as_of[:4]) > STALE_YEARS and d.key in ("warmest", "co2"):
                why += f"; this value changes every year, check it again"
            out.append({"kind": "dated", "key": d.key, "says": m.group(0), "start": m.start(), "why": why})
    return sorted(out, key=lambda f: f["start"])


def main(argv=None) -> int:
    args = sys.argv[1:] if argv is None else argv
    text = open(args[0], encoding="utf-8").read() if args else sys.stdin.read()
    for f in check(text):
        print(f"- [{f['key']}] '{f['says']}': {f['why']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
