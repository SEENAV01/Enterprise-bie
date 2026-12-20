"""The name register: names, terms and their right forms (books half A, part 4; register R6, with R4's renamed places).

SAB.md 2d (ii) counts 67 predicted R6 faults across the 62 chapters: names misspelt in the book (and so spoken wrong by
the voice), places and ministries renamed since the book was written, two names for one thing taught as two things,
and words that get confused (a vector called a parasite, a meteor said to reach the ground). This module holds those as
data and checks a text against them. It calls no AI; each entry says where the khakas found it.

- ``SPELLINGS``: a wrong form as some books print it -> the right form.
- ``MISPRINTS``: misprinted words of the books' text layer (part 4), found by code and read by Claude.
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
    r"\bmonoadelphous\b": ("monadelphous", "kebo105"),
    r"\berath?osthenese\b": ("Eratosthenes", "kegy201"),
    r"\bbangarus\b": ("Bungarus (the krait)", "kebo104"),
    r"\bchameleon\s*\(\s*tree\s+lizard\s*\)": ("Chamaeleo (the chameleon, a tree lizard)", "kebo104"),
    r"\bnow\s+reaction\s+takes\s+place\s+in\s+either\b": ("No reaction takes place in either", "kech201"),
    r"\biraver\b": ("Irrawaddy", "kegy204"),
    r"\biron\s+power\b": ("iron powder (hair dye from 'indigo and minerals like iron powder')", "kech101"),
}

# misprints of ordinary and technical words in the books' text layer (part 4, 11 December 2026): found by code in BIE's
# reading of the 94 book files (a rare word one letter away, inside the word, from a word the books use often), each
# read by Claude and found in poppler's text of the same page as well (kech202 has no text map, so its words are as BIE
# reads its glyphs). The voice says a misprint as printed, so the right form is used in the script and on the screen.
MISPRINTS = {
    "elctrons": ("electrons", "kech104"), "thererfore": ("therefore", "kebo110"), "threfore": ("therefore", "kech203"),
    "comounds": ("compounds", "kech202"), "accelaration": ("acceleration", "kech102"),
    "concentartion": ("concentration", "kech106"), "postive": ("positive", "kech201"), "addision": ("addition", "keph2an"),
    "atmsphere": ("atmosphere", "kegy208"), "conatins": ("contains", "kech102"), "reequired": ("required", "keph206"),
    "reaquired": ("required", "kech101"), "photosyntesis": ("photosynthesis", "kebo111"),
    "represeted": ("represented", "kech102"), "benezene": ("benzene", "kech105"),
    "characterstics": ("characteristics", "kegy103"), "coloumn": ("column", "keph202"), "gography": ("geography", "kegy201"),
    "atomspheric": ("atmospheric", "keph203"), "passess": ("possess", "kebo118"),
    "characterstic": ("characteristic", "kebo111"), "characterestic": ("characteristic", "kebo116"),
    "prontons": ("protons", "kech1an"), "classfied": ("classified", "kebo103"), "coresponding": ("corresponding", "keph203"),
    "diretions": ("directions", "keph106"), "arragement": ("arrangement", "kebo117"), "arrangment": ("arrangement", "kech104"),
    "electromagentic": ("electromagnetic", "kech102"), "bunding": ("bonding", "kegy106"), "dinstinct": ("distinct", "kegy2gl"),
    "penisular": ("peninsular", "kegy102"), "peninuslar": ("peninsular", "kegy102"), "intertia": ("inertia", "keph106"),
    "aplical": ("apical", "kebo113"), "interection": ("interaction", "kech101"), "nuetral": ("neutral", "kech102"),
    "malting": ("melting", "kebo113"), "ethyene": ("ethylene", "kech203"), "dicotyledenous": ("dicotyledonous", "kebo113"),
    "mesures": ("measures", "keph101"), "contituent": ("constituent", "kech105"), "mersitem": ("meristem", "kebo113"),
    "hydridised": ("hybridised", "kech202"), "cordination": ("coordination", "kebo109"), "enthyne": ("ethyne", "kech2an"),
    "emperical": ("empirical", "kech202"), "emmission": ("emission", "kech102"), "seperately": ("separately", "kebo107"),
    "spliting": ("splitting", "keph106"), "disolved": ("dissolved", "keph202"),
    "electonegative": ("electronegative", "kech201"), "ractivity": ("reactivity", "kech101"),
    "reveresed": ("reversed", "keph203"), "freesing": ("freezing", "kech106"), "arbitary": ("arbitrary", "keph1a1"),
    "placentaion": ("placentation", "kebo105"), "substitutents": ("substituents", "kech202"),
    "measureable": ("measurable", "kech103"), "diaseases": ("diseases", "kebo102"), "neighouring": ("neighbouring", "keph107"),
    "utlisation": ("utilisation", "kebo1ps"), "parenchyomatous": ("parenchymatous", "kebo106"),
    "intereference": ("interference", "keph207"), "eletrophile": ("electrophile", "kech203"),
    "elctrophile": ("electrophile", "kech203"), "dirunal": ("diurnal", "kegy208"), "tropsophere": ("troposphere", "kegy207"),
    "spining": ("spinning", "keph202"), "ecounter": ("encounter", "keph104"), "dueteromycetes": ("deuteromycetes", "kebo102"),
    "farenheit": ("Fahrenheit", "keph203"), "threashold": ("threshold", "kegy104"), "heterocylic": ("heterocyclic", "kech202"),
    "hetrocyclic": ("heterocyclic", "kech202"), "polarlisation": ("polarisation", "kech202"),
    "eelctromeric": ("electromeric", "kech202"), "electomeric": ("electromeric", "kech202"), "antartica": ("Antarctica", "kegy211"),
    "varified": ("verified", "kegy209"), "toricelli": ("Torricelli", "keph202"), "cumulous": ("cumulus", "kegy210"),
    "strenghs": ("strengths", "keph201"), "temperare": ("temperature", "keph203"), "unstreched": ("unstretched", "keph206"),
    "crossection": ("cross-section", "keph202"), "oesophagous": ("oesophagus", "kebo107"),
    "accepter": ("acceptor", "kebo111"),   # the khaka's typo list; a game quoting 11.6 says "acceptor" (part 6, step 5)
}

# old name -> (current name, year it changed); the book's name stays in brackets where the exam uses it
RENAMED = {
    "Uttaranchal": ("Uttarakhand", 2007), "Orissa": ("Odisha", 2011), "Pondicherry": ("Puducherry", 2006),
    "Gurgaon": ("Gurugram", 2016), "Allahabad": ("Prayagraj", 2018), "Osmanabad": ("Dharashiv", 2023),
    "Aurangabad": ("Chhatrapati Sambhajinagar", 2023), "Bangalore": ("Bengaluru", 2014), "Bombay": ("Mumbai", 1995),
    "Madras": ("Chennai", 1996), "Calcutta": ("Kolkata", 2001), "Ministry of Environment and Forests": (
        "Ministry of Environment, Forest and Climate Change", 2014), "MoEF": ("MoEFCC", 2014),
    "Planning Commission": ("NITI Aayog", 2015),
    # Tamil Nadu's notification of 27 June 2007 made the sanctuary and park the Anamalai Tiger Reserve (kegy214)
    "Indira Gandhi National Park": ("Anamalai Tiger Reserve", 2007),
    "Indira Gandhi Wildlife Sanctuary": ("Anamalai Tiger Reserve", 2007),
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

# a short form the book prints against the science, which the exam takes from the book -> the right science (20 December
# 2026: kebo112 writes FAD⁺ in 12.4.1, in Figure 12.3 and in its summary equation; FAD carries no charge, only NAD⁺ does).
# NIYAM S-14 (Navin, 5 December 2026): the book's word or exam answer stays, and the right science is said beside it, never
# "kitaab galat hai". Not a misprint to leave out (navin-ki-baatein, 4 December: a one-off slip such as NAD for NADP): all
# three writers of 12.4.1 read FAD⁺ as one and left it unsaid, so BIE's check now says which rule it is
# (bie.brain.studio_script.padhai_problems).
NAME_SLIPS = {"FAD⁺": ("FAD carries no charge; only NAD⁺ has the plus, and FAD takes two hydrogens to become FADH₂",
                       "kebo112")}

# The same rule (S-14) for a phrase or a pair of names, with both halves checked in what a heading says (20 December
# 2026, from Gemini's and ChatGPT's blind reviews of Chapters 11 and 12): ``book`` finds the case in the heading's book
# text; ``say_book`` is the book's or exam's form the learner will meet, said as such (a script line never names the book,
# so "exam" or "aksar ... likha jaata hai"); ``say_science`` is the right science beside it. A short form already asked by
# the book-names check (``NAME_SLIPS``) is checked here for its science only.
EXAM_FORM = (r"(?:\bexam\b|\bncert\b|\bneet\b|\baksar\b[^.?!]{0,40}\blikh\w*|\blikh(?:a|i|e)\s+(?:jaata|jaati|jaate|milta|"
             r"milti|milega|dikhega))")
BOOK_VS_SCIENCE = [
    {"name": "FAD⁺", "where": "kebo112: 12.4.1, Figure 12.3 and the summary equation", "short_form": True,
     "book": r"FAD(?:⁺|\+)",
     "say_book": r"FAD(?:⁺|\+)",
     "say_science": r"(?i)\bFAD\b[^.?!]{0,120}\b(?:charge|nishaan)\b|\b(?:charge|nishaan)\b[^.?!]{0,120}\bFAD\b",
     "science": NAME_SLIPS["FAD⁺"][0]},
    {"name": "tripalmitin called a fatty acid", "where": "kebo112: 12.7",
     "book": r"(?i)\btripalmitin\b[^.]{0,80}\bfatty\s+acid\b|\bfatty\s+acid\b[^.]{0,80}\btripalmitin\b",
     "say_book": r"(?i)" + EXAM_FORM + r"[^.?!]{0,120}\bfatty\s+acid\b|\bfatty\s+acid\b[^.?!]{0,120}" + EXAM_FORM,
     "say_science": r"(?i)\btripalmitin\b[^.?!]{0,100}\b(?:triglyceride|fat)\b",
     "science": "tripalmitin is a fat (a triglyceride: glycerol with three palmitic acids); palmitic acid is the fatty acid"},
    {"name": "xanthophylls beside carotenoids", "where": "kebo111: 11.4",
     "book": r"(?is)\bxanthophyll\w*\b.{0,200}\bcarotenoid\w*\b",
     "say_book": r"(?is)\bxanthophyll\w*\b.*\bcarotenoid\w*\b|\bcarotenoid\w*\b.*\bxanthophyll\w*\b",
     "say_science": r"(?i)\bxanthophyll\w*\b[^.?!]{0,120}\bcarotenoid\w*\b|\bcarotenoid\w*\b[^.?!]{0,120}\bxanthophyll\w*\b",
     "science": "xanthophylls are carotenoids too (carotenoids are the carotenes and the xanthophylls); keep the book's "
                "four names for the exam"},
]


def book_vs_science(book_text: str) -> list:
    """The S-14 cases (``BOOK_VS_SCIENCE``) found in a heading's book text."""
    return [e for e in BOOK_VS_SCIENCE if re.search(e["book"], book_text or "")]


def s14_missing(entry: dict, said: str) -> list:
    """Which half of an S-14 case a heading's lines leave out: "the book's form", "the science" (none: both said)."""
    out = []
    if not entry.get("short_form") and not re.search(entry["say_book"], said or ""):
        out.append("the book's form")
    if not re.search(entry["say_science"], said or ""):
        out.append("the science")
    return out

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
    # 14 December 2026: the khakas' R6 faults the register had missed, each with where the right word comes from
    (r"(?i)\bunipolar\b[^.?!]{0,60}\bembryonic\b",
     "the adult body has (pseudo-)unipolar neurons too: the sensory neurons of the dorsal root ganglia; they are not "
     "only embryonic (kebo118; Purves et al., Neuroscience, 6th ed., ch. 1)"),
    (r"(?i)\b(?:24|twenty[- ]four)[- ]hours?\s*\(?\s*diurnal\s*\)?\s*rhythms?\b|\bdiurnal\s+rhythms?\b",
     "a body rhythm of about 24 hours is a circadian rhythm; 'diurnal' means active by day (kebo119; Guyton and Hall, "
     "Textbook of Medical Physiology, the pineal gland)"),
    (r"(?i)\b(?:factor\s+label|unit\s+factor)\s+method\b[^.?!]{0,40}\bdimensional\s+analysis\b",
     "here 'dimensional analysis' means the unit-factor method of converting units; physics uses the same words for "
     "checking an equation's dimensions, so say 'unit-factor method' (kech101; Physics 11, Chapter 1)"),
    (r"(?i)\bisoelectronic\s+species\b",
     "isoelectronic here means the same number of electrons (atoms and ions: O²⁻, F⁻, Na⁺, Mg²⁺); for molecules IUPAC "
     "means the same number of atoms and of valence electrons (CO and N₂), so say which (kech103; IUPAC Gold Book)"),
    (r"(?i)(?<!green\s)(?<!green-)\bblue\s+algae\b",
     "blue-green algae are cyanobacteria: bacteria, not algae (kegy202; NCERT Biology 11, Chapter 2)"),
    (r"(?i)\bSarada\b[^.?!]{0,60}\bUttar\s+Pradesh\b",
     "the Sarada (Kali) where the Shiwaliks meet the India–Nepal border is in Uttarakhand, a state since 9 November 2000 "
     "(kegy205; Uttar Pradesh Reorganisation Act, 2000)"),
    (r"(?i)(?<!be\s)\bmore\s+elastic\b(?![^.?!]{0,80}\bmisnomer\b)",
     "in physics 'more elastic' means a larger modulus: it stretches less for the same load (steel more than rubber), "
     "the opposite of daily speech; the chapter's own Points to Ponder say so (keph201)"),
    # 16 December 2026: the khakas' term faults that need the meaning read, each a reminder of a known book fault
    (r"(?i)[“\"']?\bbreak[”\"']?\s+or\s+[“\"']?burst\b|\bonset\b[^.?!]{0,40}\bbreak\b(?!\s+in\b)",
     "the monsoon's sudden onset is its 'burst'; a 'break' in the monsoon is a dry spell of a week or more inside the "
     "rainy season, as the chapter's own 'Break in the Monsoon' says: say 'burst' for the onset (kegy104; India "
     "Meteorological Department, Monsoon glossary)"),
    (r"(?i)\b(?:during\s+)?october\s+and\s+november\b[^.?!]{0,40}\bnorth[- ]?east(?:ern)?\s+monsoon\b",
     "keep the two names apart: in October and November the south-west monsoon retreats (the retreating monsoon); "
     "the north-east winds that bring Tamil Nadu its rain from October to December are the north-east monsoon "
     "(kegy104; India Meteorological Department, the four seasons)"),
    (r"(?i)\bone\s+vibrational\s+mode\s+contributes\s+two\b",
     "say which count is meant: a vibrational mode is one degree of freedom of motion but two squared energy terms "
     "(kinetic and potential), so it gets kT, not ½kT; in 'f degrees of freedom' of the energy count, each squared "
     "term counts (keph205; Halliday, Resnick and Walker, the equipartition of energy)"),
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
    for wrong, (right, where) in MISPRINTS.items():
        for m in re.finditer(_word(wrong), text, re.I):
            out.append({"kind": "misprint", "says": m.group(0), "start": m.start(),
                        "why": f"'{m.group(0)}' is '{right}' (a misprint in the book's text, {where}); write and say the "
                               f"right form"})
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
            for rx, why in TERM_RULES for m in re.finditer(rx, text)] + misnomers(text)


# a conventional name the books themselves call misleading, used bare as a place's job: kebo108's "the grana ... the site
# of light reactions and the stroma of dark reactions" teaches that a part of the cell works in the dark. Photosynthesis's
# own chapter, and a script that explains the name, use it with its caveat; a text that gives the caveat is left alone.
MISNOMERS = [
    (r"(?i)\b(?:site|seat|place)\s+of\s+(?:the\s+)?dark\s+reactions?\b|\bstroma\s+(?:of|for)\s+(?:the\s+)?dark\s+reactions?\b",
     r"(?i)misnomer|by\s+convention|construed|misleading|darkness\s+(?:is\s+)?not|not\s+(?:in|need)\s+(?:the\s+)?dark|"
     r"raat[- ]only|night[- ]only|light[- ]independent",
     "say the Calvin cycle or the biosynthetic (light-independent) phase: it needs no darkness, and the book's own "
     "Photosynthesis chapter says the name 'dark reaction' must not be taken to mean darkness (kebo108; NCERT Biology "
     "11, Chapter 11)"),
]


def misnomers(text: str) -> list[dict]:
    out = []
    for rx, caveat, why in MISNOMERS:
        if re.search(caveat, text):
            continue
        # the term in quotation marks is the book naming it, not using it ("struggling to understand the 'dark reaction'")
        out += [{"kind": "term", "says": m.group(0), "start": m.start(), "why": why} for m in re.finditer(rx, text)
                if not re.search(r"[‘'\"“]\s*$", text[max(0, m.start() - 2):m.start()])]
    return out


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
