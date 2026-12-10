"""The name register: names, terms and their right forms (books half A, part 4; register R6, with R4's renamed places).

SAB.md 2d (ii) counts 67 predicted R6 faults across the 62 chapters: names misspelt in the book (and so spoken wrong by
the voice), places and ministries renamed since the book was written, two names for one thing taught as two things,
and words that get confused (a vector called a parasite, a meteor said to reach the ground). This module holds those as
data and checks a text against them. It calls no AI; each entry says where the khakas found it.

- ``SPELLINGS``: a wrong form as some books print it -> the right form.
- ``RENAMED``: an old name -> the current one, with the year it changed (dated facts, R4).
- ``SYNONYMS``: groups of names for one thing; ``book_terms`` says which one the chapter uses, so the writer says the
  book's word first.
- ``TERM_RULES``: sentences that confuse two terms, with what is right.
- ``check(text, book="")`` returns findings shaped like the number engine's (``bie.brain.ank``).
"""
from __future__ import annotations

import re
import sys

# wrong form (a regex, case-insensitive) -> (right form, where the khakas found it)
SPELLINGS = {
    r"\bplank'?s\s+(?:law|constant|radiation)": ("Planck's law", "kegy208"),
    r"\bberzilius\b": ("Berzelius", "kech202"),
    r"\bweizascar\b": ("Weizsäcker", "kegy202"),
    r"\bspiral\s+cord\b": ("spinal cord", "kebo118"),
    r"\brespiratory\s+climactic\b": ("respiratory climacteric", "kebo113"),
    r"\bsella\s+tursica\b": ("sella turcica", "kebo119"),
    r"\baxial\s+hair\b": ("axillary hair", "kebo119"),
    r"\bpoiseiulle\b": ("Poiseuille", "keph202"),
    r"\bautonomous\s+nervous\s+system\b": ("autonomic nervous system", "kebo118"),
    r"\bnew\s+guiana\b": ("New Guinea", "kegy204"),
    r"\brakinyoma\b": ("Arakan Yoma", "kegy204"),
    r"\bgondawana\b": ("Gondwana", "kegy204"),
    r"\bapical\s+cambium\b": ("apical meristem (cambium is vascular or cork)", "kebo110"),
}

# old name -> (current name, year it changed); the book's name stays in brackets where the exam uses it
RENAMED = {
    "Uttaranchal": ("Uttarakhand", 2007), "Orissa": ("Odisha", 2011), "Pondicherry": ("Puducherry", 2006),
    "Gurgaon": ("Gurugram", 2016), "Allahabad": ("Prayagraj", 2018), "Osmanabad": ("Dharashiv", 2023),
    "Aurangabad": ("Chhatrapati Sambhajinagar", 2023), "Bangalore": ("Bengaluru", 2014), "Bombay": ("Mumbai", 1995),
    "Madras": ("Chennai", 1996), "Calcutta": ("Kolkata", 2001), "Ministry of Environment and Forests": (
        "Ministry of Environment, Forest and Climate Change", 2014), "MoEF": ("MoEFCC", 2014),
    "Planning Commission": ("NITI Aayog", 2015),
}
# a name that is still used in a narrower sense, or for something else, is left out (Madras University; Bombay duck)
RENAMED_KEEP = re.compile(r"(?i)\b(?:(?:madras|bombay|calcutta)\s+(?:university|high\s+court|regiment|presidency|school|"
                          r"duck|high|natural\s+history|stock\s+exchange)|university\s+of\s+(?:madras|bombay|calcutta)|"
                          r"iit\s+(?:bombay|madras)|aurangabad\s+(?:district|caves))\b")
# an institution or a school of thought keeps the name it was founded with (job: kebo108's "Madras school" and
# "University of Madras" for G.N. Ramachandran)

# names for one thing (the first is the most common in NCERT); the writer says the chapter's own word first
SYNONYMS = [
    ("bundle of His", "AV bundle", "atrioventricular bundle"),
    ("Mycoplasma", "PPLO", "pleuropneumonia-like organisms"),
    ("cyanobacteria", "blue-green algae", "blue algae"),
    ("Krebs cycle", "TCA cycle", "citric acid cycle", "tricarboxylic acid cycle"),
    ("Calvin cycle", "C3 cycle", "C₃ cycle", "Calvin-Benson cycle"),
    ("electron transport system", "ETS", "electron transport chain", "ETC"),
    ("RuBisCO", "RuBP carboxylase-oxygenase", "ribulose bisphosphate carboxylase-oxygenase"),
    ("Golgi apparatus", "Golgi complex", "Golgi body", "dictyosome"),
    ("light-independent reactions", "dark reactions", "biosynthetic phase"),
    ("photorespiration", "C2 cycle", "C₂ cycle"),
    ("ATP synthase", "CF₀-CF₁", "F₀-F₁ particle", "coupling factor"),
]

# a sentence that confuses two terms -> what is right (where the khakas found it)
TERM_RULES = [
    (r"(?i)\bmosquito(?:e?s)?\b[^.?!]{0,50}\b(?:is|are|ek|hain|hai)\b[^.?!]{0,15}\bparasites?\b",
     "a mosquito carries the parasite: it is the vector, not the parasite (kebo104)"),
    (r"(?i)\bmeteors?\b(?!ite)[^.?!]{0,40}\b(?:reach|reaches|hit|hits|fall|falls|land|lands|girte|pahunchte)\b"
     r"[^.?!]{0,25}\b(?:earth|ground|surface|zameen|dharti)",
     "what reaches the ground is a meteorite; a meteor burns up in the air (kegy203)"),
    (r"(?i)\blava\b[^.?!]{0,40}\b(?:cools?|solidif\w*|thand\w*)\b[^.?!]{0,30}\b(?:inside|within|beneath|below|under|"
     r"andar)\b[^.?!]{0,20}\b(?:crust|surface|earth)",
     "molten rock inside the crust is magma; it is lava only once it is out (kegy203)"),
    (r"(?i)\bcolou?r\s+change\w*\b[^.?!]{0,30}\bmimicry\b", "changing colour to blend in is camouflage, not mimicry (kebo107)"),
    (r"(?i)\bexothermic\b[^.?!]{0,40}\b(?:always|hamesha)\b[^.?!]{0,20}\bspontaneous\b|\bspontaneous\b[^.?!]{0,30}\bmeans?\b"
     r"[^.?!]{0,20}\bexothermic\b",
     "spontaneity is decided by ΔG, not by ΔH: some endothermic changes are spontaneous (kebo109, kech105)"),
    (r"(?i)\bspontaneous\b[^.?!]{0,25}\b(?:means?|matlab|=)\b[^.?!]{0,20}\b(?:fast|quick|jaldi|tez)\b",
     "spontaneous means it can happen, not that it is fast (kech105)"),
    (r"(?i)\btripalmitin\b[^.?!]{0,25}\bfatty\s+acid\b", "tripalmitin is a fat (a triglyceride), made of fatty acids (kebo112)"),
    (r"(?i)\bxanthophylls?\s+and\s+carotenoids\b", "xanthophylls are carotenoids (carotenes and xanthophylls) (kebo111)"),
    (r"(?i)\bmycoplasma\s+and\s+pplo\b", "Mycoplasma and PPLO are one organism under two names (kebo108)"),
    (r"(?i)\bav\s+bundle\s+and\s+(?:the\s+)?bundle\s+of\s+his\b", "the AV bundle is the bundle of His (kebo115)"),
]


def _word(name: str) -> str:
    return r"(?<![\w-])" + re.escape(name).replace(r"\ ", r"\s+") + r"(?![\w-])"


def spellings(text: str) -> list[dict]:
    out = []
    for wrong, (right, where) in SPELLINGS.items():
        for m in re.finditer(wrong, text, re.I):
            out.append({"kind": "spelling", "says": m.group(0), "start": m.start(),
                        "why": f"'{m.group(0)}' is '{right}' (a misprint the khakas found in {where}); write and say "
                               f"the right form"})
    return out


def renamed(text: str) -> list[dict]:
    out = []
    keep = [m.span() for m in RENAMED_KEEP.finditer(text)]
    for old, (new, year) in RENAMED.items():
        for m in re.finditer(_word(old), text):
            if any(a <= m.start() < b for a, b in keep):
                continue
            if re.match(r"\s*\(" + re.escape(new.split()[0]), text[m.end():m.end() + 40]) or \
                    re.search(re.escape(new.split()[0]) + r"\s*\($", text[max(0, m.start() - 40):m.start()]):
                continue                     # the current name is beside it already
            out.append({"kind": "renamed", "says": m.group(0), "start": m.start(),
                        "why": f"{old} has been {new} since {year}; say {new} (the book's '{old}' in brackets where "
                               "the exam uses it)"})
    return out


def term_rules(text: str) -> list[dict]:
    return [{"kind": "term", "says": m.group(0).strip(), "start": m.start(), "why": why}
            for rx, why in TERM_RULES for m in re.finditer(rx, text)]


def book_terms(book: str) -> dict:
    """For each synonym group the chapter uses: the chapter's own word (the one it uses most)."""
    out = {}
    for group in SYNONYMS:
        counts = {name: len(re.findall(_word(name), book, re.I)) for name in group}
        best = max(counts, key=counts.get)
        if counts[best]:
            out[group] = best
    return out


def synonyms(text: str, book: str) -> list[dict]:
    """A name the chapter does not use for a thing it names another way: the writer says the book's word first."""
    out = []
    terms = book_terms(book)
    for group, own in terms.items():
        for name in group:
            if name == own or re.search(_word(name), book, re.I):
                continue
            for m in re.finditer(_word(name), text, re.I):
                if re.search(_word(own), text, re.I):
                    continue                 # the book's word is said too
                out.append({"kind": "synonym", "says": m.group(0), "start": m.start(),
                            "why": f"'{m.group(0)}' is the chapter's '{own}'; say the book's word first"})
                break
    return out


def check(text: str, book: str = "") -> list[dict]:
    """The name register's findings for a text; ``book`` (the chapter's own text) for the synonym check."""
    text = text.replace("’", "'")
    out = spellings(text) + renamed(text) + term_rules(text)
    if book:
        out += synonyms(text, book.replace("’", "'"))
    return sorted(out, key=lambda f: f["start"])


def main(argv=None) -> int:
    args = sys.argv[1:] if argv is None else argv
    text = open(args[0], encoding="utf-8").read() if args else sys.stdin.read()
    for f in check(text):
        print(f"- [{f['kind']}] {f['why']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
