"""Scientific claims read as structure and checked against verified knowledge (Navin and Astra, 17 December 2026:
"beyond keyword matching": structured knowledge, mathematical consistency, reasoning).

The frozen-checker mutation test showed BIE's film checks catching mistakes only where the picture contradicts the
words or one hand-written pattern exists (batch 1: 5 of 24 new kinds; batch 2, Astra's checker-blind batch: 4 of 30).
This module reads what a line *claims* and tests the claim against knowledge kept as data:

- ``KNOWLEDGE``: entities (species with their charge and identity, compartments and the membranes between them,
  complexes and carriers with their order in the electron chain, the side they face and what they do to H⁺, organelles
  with their membranes, definitions, the pH law). Each item says where it comes from.
- Claim frames read a line into a claim with slots (a relation between two quantities, a factor over pH units, a term
  and its definition, an order of carriers, an agent and its effect, a charge, a count, a place, a passage through a
  membrane), with negation and reported beliefs ("log sochte hain …") understood, and every slot filled from the
  entity tables, never from a fixed sentence.
- Mathematics: pH is −log₁₀[H⁺], so "N guna" over k pH units must equal 10^k; a count of H⁺ from water is four per two
  waters; NADPH takes two electrons and one H⁺.

It calls no AI and never rewrites a line. A finding names the claim, what the knowledge says and its source.
"""
from __future__ import annotations

import math
import re

SOURCES = {
    "ncert-bio-11": "NCERT Class 11 Biology, Photosynthesis in Higher Plants (light reaction, chemiosmosis)",
    "ncert-bio-resp": "NCERT Class 11 Biology, Respiration in Plants (mitochondrion, ETS, oxidative phosphorylation)",
    "ncert-chem-ph": "NCERT Chemistry: pH = −log[H⁺] (Class 10 Acids, Bases and Salts; Class 11 Equilibrium)",
    "chem-redox": "NCERT Class 11 Chemistry, Redox Reactions: reduction is the gain of electrons",
    "latin": "Latin prefixes: inter- between, intra- within, extra- outside",
}

# ---- the knowledge ---------------------------------------------------------------------------------------------------
NAMES = {   # entity id → its spoken and written names (regex pieces, matched as whole words, case-insensitive)
    "h_plus": [r"h\s*⁺", r"h\s*\+", r"hydrogen\s+ions?", r"protons?"],
    "electron": [r"electrons?", r"e\s*⁻", r"e-(?=\s)"],
    "proton": [r"protons?"],
    "neutral_h": [r"hydrogen\s+atom", r"h\s+atom", r"proton\s+aur\s+(?:ek\s+)?electron\s+ka\s+joda"],
    "ph": [r"ph"],
    "lumen": [r"lumen"], "stroma": [r"stroma"], "matrix": [r"matrix"],
    "ims": [r"intermembrane\s+space", r"dono\s+membranes?\s+ke\s+beech(?:\s+ki(?:\s+patli-?si)?\s+jagah)?",
            r"beech\s+wali\s+jagah"],
    "thylakoid_membrane": [r"thylakoid\s+(?:ki\s+)?(?:membrane|jhilli)", r"thylakoid\s+membrane"],
    "chloroplast_envelope": [r"chloroplast\s+ki\s+baahari\s+membrane", r"outer\s+(?:chloroplast\s+)?membrane"],
    "outer_mito_membrane": [r"baahari\s+mitochondrial\s+membrane", r"outer\s+mitochondrial\s+membrane"],
    "lipid_layer": [r"lipid\s+ki\s+parat", r"tel\s+ki\s+parat", r"lipid\s+(?:bi)?layer"],
    "ps2": [r"ps\s*ii", r"ps\s*2", r"photosystem\s+ii"],
    "ps1": [r"ps\s*i(?!i)", r"ps\s*1", r"photosystem\s+i(?!i)"],
    "pq": [r"pq", r"plastoquinone"], "b6f": [r"b₆f", r"b6f", r"cytochrome\s+b"],
    "pc": [r"pc", r"plastocyanin"], "fd": [r"fd", r"ferredoxin"],
    "fnr": [r"fnr", r"nadp\s+reductase"], "atp_synthase": [r"atp\s+synthase"],
    "nadp": [r"nadp\s*⁺", r"nadp\s*\+"], "nadph": [r"nadph"],
    "water": [r"paani", r"water", r"h₂o", r"h2o"], "oxygen": [r"oxygen", r"o₂", r"o2"],
    "mitochondria": [r"mitochondri(?:a|on|al)"], "chloroplast": [r"chloroplast"],
    "respiration": [r"respiration"], "photosynthesis": [r"photosynthesis"],
    "ets": [r"electron\s+transport\s+system", r"\bets\b"],
}
CHAIN = ["water", "ps2", "pq", "b6f", "pc", "ps1", "fd", "fnr", "nadp"]          # the electrons' road (ncert-bio-11)
FACTS = {
    "charge": {"h_plus": +1, "proton": +1, "electron": -1},                        # ncert-bio-11, chem
    "is": {"h_plus": "proton"},
    "membranes": {"mitochondria": 2},                                              # ncert-bio-resp
    "water_split_site": "ps2", "water_split_side": "lumen",                        # ncert-bio-11
    "enzyme_of": {"nadph": "fnr", "atp": "atp_synthase"},                          # ncert-bio-11
    # what an agent does to H⁺ in each compartment: −1 takes them away, +1 adds them (ncert-bio-11)
    # the side each agent takes its H⁺ from (ncert-bio-11)
    "h_source": {"fnr": "stroma", "pq": "stroma", "atp_synthase": "lumen", "nadph": "stroma"},
    "h_effect": {("fnr", "stroma"): -1, ("pq", "stroma"): -1, ("pq", "lumen"): +1,
                 ("atp_synthase", "lumen"): -1, ("atp_synthase", "stroma"): +1, ("water", "lumen"): +1,
                 ("nadph", "stroma"): -1},
    "gradient_across": {"chloroplast": "thylakoid_membrane"},                       # ncert-bio-11
    "ims_holds_h": True, "matrix_is_inside_inner": True, "ets_on": "inner_mito_membrane",   # ncert-bio-resp
    "nadph_needs": {"electron": 2, "h_plus": 1},                                    # ncert-bio-11
    "h_per_water": 2,                                                              # 2H₂O → O₂ + 4H⁺ + 4e⁻
    "ph_sign": -1,                                                                 # more H⁺, lower pH (ncert-chem-ph)
    "prefix": {"inter": "between", "intra": "within", "extra": "outside"},          # latin
}
# on which side of a thing its own small partners are met (ncert-bio-11): a water that BIE draws by PS II stands in the lumen, and not inside the membrane or over it
PAAS_KI_TARAF = {("water", "ps2"): "lumen", ("oxygen", "ps2"): "lumen", ("nadp", "fnr"): "stroma", ("nadph", "fnr"): "stroma", ("nadp", "ps1"): "stroma", ("nadph", "ps1"): "stroma"}
# where a process happens (ncert-bio-11, ncert-bio-resp)
PROCESS_SITE = {
    "respiration": (r"(?:aerobic\s+)?respiration|shwasan", "mitochondria", r"mitochondri\w*|cytoplasm|koshika\s*dravya"),
    "photosynthesis": (r"photosynthesis|prakash\s*sanshleshan", "chloroplast", r"chloroplast\w*|patti|leaves|leaf"),
    "krebs": (r"krebs(?:\s+cycle)?|citric\s+acid\s+cycle|tca\s+cycle", "matrix", r"matrix"),
    "glycolysis": (r"glycolysis", "cytoplasm", r"cytoplasm|cytosol|koshika\s*dravya"),
    "calvin": (r"calvin(?:\s+cycle)?|dark\s+reaction|c3\s+cycle", "stroma", r"stroma"),
    "light_reaction": (r"light\s+reaction|prakash\s+abhikriya", "thylakoid", r"thylakoid\w*|grana|granum|lumen|membrane"),
}
PLACES_ANY = r"mitochondri\w*|chloroplast\w*|cytoplasm|cytosol|matrix|stroma|thylakoid\w*|lumen|nucleus|ribosomes?"
# a compartment described, and its name
DESCRIBED = [
    (r"(?:dono|do|two|both)\s+membranes?\s+ke\s+beech|between\s+the\s+(?:two\s+)?membranes|beech\s+wali", "ims",
     r"intermembrane\s+space|ims", "between the two membranes", "intermembrane space"),
    (r"inner\s+membrane\s+ke\s+andar|andar\s+wali\s+membrane\s+ke\s+andar|inside\s+the\s+inner\s+membrane", "matrix",
     r"matrix", "inside the inner membrane", "matrix"),
    (r"thylakoid\s+ke\s+andar|thaili\s+ke\s+andar|inside\s+the\s+thylakoid", "lumen", r"lumen", "inside the thylakoid", "lumen"),
    (r"thylakoid\s+ke\s+bahar|thaili\s+ke\s+bahar|outside\s+the\s+thylakoids?", "stroma", r"stroma", "around the thylakoids",
     "stroma"),
]
COMPARTMENT_NAMES = r"matrix|stroma|lumen|intermembrane\s+space|cytoplasm|nucleus"
# where H⁺ gather in each organelle, as the H⁺ pumped across its membrane (ncert-bio-11, ncert-bio-resp)
GATHER = {"mitochondria": ("intermembrane space", r"intermembrane\s+space|dono\s+membranes?\s+ke\s+beech|beech\s+wali\s+jagah"),
          "chloroplast": ("lumen", r"lumen|thaili\s+ke\s+andar|thylakoid\s+ke\s+andar")}
GATHER_WRONG = {"mitochondria": r"matrix|cytoplasm", "chloroplast": r"stroma|cytoplasm"}
NOT_A_DRIVER = r"oxygen|o₂|o2|electron|glucose|sugar|cheeni|paani|water|co₂|co2|carbon\s+dioxide|temperature|taapmaan"
MEANING = {"between": r"beech|between", "within": r"andar|inside|within", "outside": r"bahar|baahar|outside"}

NUMBER_WORDS = {"ek": 1, "do": 2, "teen": 3, "chaar": 4, "char": 4, "paanch": 5, "chhe": 6, "saat": 7, "aath": 8,
                "nau": 9, "das": 10, "bees": 20, "tees": 30, "chaalis": 40, "pachaas": 50, "sau": 100, "hazaar": 1000,
                "hazar": 1000, "laakh": 100000, "lakh": 100000, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
                "ten": 10, "hundred": 100, "thousand": 1000}
UP = r"(?:zyada|jyada|adhik|badh\w*|ooncha|oonchi|upar|higher|more|increase\w*|rise\w*)"
DOWN = r"(?:kam|ghat\w*|neecha|neechi|gir\w*|lower|less|fewer|decrease\w*|fall\w*|drop\w*)"
NEG = re.compile(r"(?i)\b(nahi|nahin|na|not|never|kabhi\s+nahi|mat|bina\s+ye|n't)\b")
REPORTED = re.compile(r"(?i)\b(log\s+sochte|sochte\s+hain|aksar\s+log|galat\s+(?:dhaarna|soch|baat)|misconception|"
                      r"lagta\s+hai\s+ki|maan\s+lete|kehte\s+hain\s+ki|people\s+think|it\s+seems|myth|kya\s+)\b|\?")


def _negated(text: str, start: int, end: int) -> bool:
    """Whether the clause holding text[start:end] is negated ("… kaafi nahi"), not the whole line ("aur kuch nahi")."""
    left = max(text.rfind(ch, 0, start) for ch in ".,;") + 1
    rights = [i for i in (text.find(ch, end) for ch in ".,;") if i >= 0]
    return NEG.search(text[left:min(rights) if rights else len(text)]) is not None


def _alt(eid: str) -> str:
    return "(?:" + "|".join(NAMES[eid]) + ")"


def _has(eid: str, text: str) -> bool:
    return re.search(r"(?<![\w⁺])" + _alt(eid) + r"(?![\w])", text, re.I) is not None


def _num(token: str):
    t = token.strip().lower().replace(",", "")
    if re.fullmatch(r"\d+(?:\.\d+)?", t):
        return float(t)
    return NUMBER_WORDS.get(t)


def _finding(kind: str, claim: str, right: str, source: str, text: str) -> str:
    return f"{kind}: {claim} ({text[:80]!r}); {right} [{SOURCES[source]}]"


KATA = re.compile(r"(?i)\w*['’\"”]\s*(?:par|ke\s+upar)?\s*(?:\w+\s+)?(?:kaat|cross|struck)")      # what follows a wrong idea that the screen strikes out: "'H⁺ badhe to pH badhe' par kaata nishaan" says it is wrong


# ---- the frames ------------------------------------------------------------------------------------------------------
def _relation(text: str) -> list:
    """Two quantities that move together or apart: "jitne zyada H⁺, utna kam pH"; "H⁺ badhe toh pH ghatta hai"."""
    out = []
    q = r"(H\s*⁺|H\s*\+|protons?|pH)"
    pats = [re.compile(r"(?i)(?:jitn[eai]|the\s+more)\s+(?P<d1>" + UP + "|" + DOWN + r")\s+(?P<q1>" + q[1:-1] +
                       r")(?!\w)[^,.;]{0,20}?,?\s*(?:utn[eai]|the)\s+(?P<d2>" + UP + "|" + DOWN + r")\s+(?P<q2>" + q[1:-1] + ")"),
            # English puts the quantity first: "the more protons (there are), the higher the pH"
            re.compile(r"(?i)\bthe\s+(?P<d1>more|fewer|less)\s+(?P<q1>" + q[1:-1] + r")(?!\w)[^,.;]{0,20}?,?\s*the\s+"
                       r"(?P<d2>higher|lower|more|less|greater|smaller)\s+(?:the\s+|its\s+)?(?P<q2>" + q[1:-1] + ")"),
            re.compile(r"(?i)(?P<q1>" + q[1:-1] + r")\s+(?P<d1>badh\w*|ghat\w*|kam\s+ho\w*|increase\w*|decrease\w*)\s+"
                       r"(?:\w+\s+)?(?:toh|to|then|,)?\s*(?P<q2>" + q[1:-1] + r")\s+(?:bhi\s+)?(?P<d2>" + UP + "|" + DOWN + ")")]
    for p in pats:
        for m in p.finditer(text):
            k1 = "ph" if m.group("q1").lower() == "ph" else "h"
            k2 = "ph" if m.group("q2").lower() == "ph" else "h"
            if k1 == k2:
                continue
            s1 = 1 if re.fullmatch(UP + "|greater", m.group("d1"), re.I) else -1
            s2 = 1 if re.fullmatch(UP + "|greater", m.group("d2"), re.I) else -1
            if s1 * s2 != FACTS["ph_sign"] and not KATA.match(text[m.end():]):
                out.append(_finding("relation", "H⁺ and pH said to move the same way",
                                    "more H⁺ means a lower pH (pH = −log[H⁺])", "ncert-chem-ph", text))
    # sour and acidic go together; more H⁺ is more acidic
    for m in re.finditer(r"(?i)(khatta|khatti|sour)\b[^.;]{0,30}?\b(?:yaani|matlab|i\.e\.|=)\s*(basic|alkaline|kshariya)", text):
        if NEG.search(m.group(0)):
            continue
        out.append(_finding("definition", f"sour called {m.group(2)}", "sour, more H⁺, is acidic", "ncert-chem-ph",
                            text))
    if re.search(r"(?i)" + UP + r"\s+H\s*⁺", text) and re.search(r"(?i)\b(basic|alkaline|kshariya)\b", text) \
            and not re.search(r"(?i)\bacidic\b", text):
        out.append(_finding("definition", "more H⁺ called basic", "more H⁺ is acidic", "ncert-chem-ph", text))
    return out


def _log_scale(text: str) -> list:
    """pH is a base-10 logarithm: one unit is ten times, k units are 10^k times."""
    out = []
    if not re.search(r"(?i)\bph\b|number\s+ke\s+fark|units?\b", text):
        return out
    for m in re.finditer(r"(?i)\b(?:har\s+)?(ek|1|one)\s+(?:number|unit|ank)\w*\b[^.;]{0,30}?\b(\w+)\s+guna", text):
        f = _num(m.group(2))
        if f is not None and f != 10:
            out.append(_finding("mathematics", f"one pH unit said to be {m.group(2)} times", "one pH unit is ten times",
                                "ncert-chem-ph", text))
    for m in re.finditer(r"(?i)\b(\w+)\s+(?:number|unit|ank)\w*\s+ke\s+fark\b[^.;]{0,60}?\b(\w+)\s+guna", text):
        k, f = _num(m.group(1)), _num(m.group(2))
        if k is not None and f is not None and k != 1 and not math.isclose(f, 10 ** k):
            out.append(_finding("mathematics", f"{m.group(1)} pH units said to be {m.group(2)} times",
                                f"{m.group(1)} pH units are 10^{int(k)} = {10 ** int(k):,} times", "ncert-chem-ph", text))
    return out


def _definitions(text: str) -> list:
    """A term and what it means: reduction, the prefixes, what H⁺ is, the two parts of an electrochemical gradient."""
    out = []
    for m in re.finditer(r"(?i)(?:electron\w*\s+(lene|lena|lekar|grahan|gain\w*|dene|dena|dekar|khone|khona|lose|losing|"
                         r"chhodne|chhodna)\w*|(gaining|gain|accepting|losing|giving\s+up|loss\s+of)\s+(?:of\s+)?(?:an\s+)?"
                         r"electrons?)\s+(?:ko|ka\s+naam|is|is\s+called|means)?\s*(?:hi\s+)?(reduction|oxidation)", text):
        verb = m.group(1) or m.group(2)
        gain = re.match(r"(?i)lene|lena|lekar|grahan|gain|accept", verb) is not None
        term = m.group(3).lower()
        if (term == "reduction") != gain:
            out.append(_finding("definition", f"{'gaining' if gain else 'losing'} electrons called {term}",
                                "gaining electrons is reduction, losing them is oxidation", "chem-redox", text))
    for m in re.finditer(r"(?i)\b(inter|intra|extra)\s+(?:yaani|matlab|means)\s+([^,.;:]{1,30})", text):
        want = FACTS["prefix"][m.group(1).lower()]
        if not re.search(r"\b(?:" + MEANING[want] + r")\b", m.group(2), re.I):
            out.append(_finding("definition", f"{m.group(1)} said to mean {m.group(2)}",
                                f"{m.group(1)} means {want}", "latin", text))
    m = re.search(r"(?i)H\s*⁺\s+(?:asal\s+mein\s+)?(?:ek\s+)?(\w+(?:\s+aur\s+(?:ek\s+)?\w+\s+ka\s+joda)?)\s+(?:hi\s+)?hai", text)
    if m and not NEG.search(text[m.start():m.end() + 10]):
        said = m.group(1).lower()
        if said not in ("proton", "positive") and re.search(r"electron|neutron|atom|joda", said):
            out.append(_finding("definition", f"H⁺ said to be {said}", "H⁺ is a bare proton (with an electron it would "
                                "be a neutral hydrogen atom)", "ncert-bio-11", text))
    for m in re.finditer(r"(?i)\b(electro|chemical)\s+yaani\s+([^,.;:]{3,40})",
                         text if re.search(r"(?i)electrochemical|electro\s+yaani", text) else ""):
        part, meaning = m.group(1).lower(), m.group(2).lower()
        ok = re.search(r"charge|bijli|electric|voltage|potential", meaning) if part == "electro" else \
            re.search(r"ginti|concentration|saandrat|kitne|number|matra", meaning)
        if not ok:
            out.append(_finding("definition", f"the {part} part said to be {meaning.strip()}",
                                "electro: the difference of charge; chemical: the difference of concentration",
                                "ncert-bio-11", text))
    return out


def _mentions(text: str) -> list:
    """Every entity mention in order: (position, entity id)."""
    found = []
    for eid in NAMES:
        for m in re.finditer(r"(?<![\w⁺])" + _alt(eid) + r"(?![\w])", text, re.I):
            found.append((m.start(), m.end(), eid))
    found.sort()
    out, last = [], -1
    for s, e, eid in found:                         # the longer name wins where names overlap
        if s >= last:
            out.append((s, eid))
            last = e
    return out


def _chain(text: str) -> list:
    """The electrons' road: who gives to whom, and through what ("X se Y ke raaste Z tak")."""
    out = []
    if not re.search(r"(?i)electron|e\s*⁻|acceptor", text):
        return out
    for clause in re.split(r"[.;,]|\b(?:aur|and|phir|fir|then|wahan\s+se)\b", text):
        # a road written with arrows: the carrier just before and just after each arrow, in the order said
        parts = re.split(r"→|->", clause)
        if len(parts) < 2 or re.search(r"(?i)\b(wapas|back|reverse|ulta|cyclic)\b", clause):
            continue
        ends = []
        for i, part in enumerate(parts):
            got = [eid for _, eid in _mentions(part) if eid in CHAIN]
            ends.append((got[0] if got and i else None, got[-1] if got else None))   # (first, last) of each part
        pairs = [(ends[i][1], ends[i + 1][0]) for i in range(len(ends) - 1)]
        wrong = [(a, b) for a, b in pairs if a and b and a != b and CHAIN.index(a) > CHAIN.index(b)]
        if wrong:
            out.append(_finding("pathway", "electrons said to go " + ", ".join(f"{a} → {b}" for a, b in wrong),
                                "the road runs water → PS II → PQ → b₆f → PC → PS I → Fd → FNR → NADP⁺",
                                "ncert-bio-11", text))
            return out
    # "X se Y tak / ko / ki taraf jaate": one hop, in words
    for c in re.split(r"[.;,]|\b(?:aur|and|phir|then)\b", text):
        if NEG.search(c) or re.search(r"(?i)\b(wapas|back|reverse|ulta|cyclic)\b", c):
            continue
        m = re.search(r"(?i)(?P<a>\S+(?:\s+\S+)?)\s+se\s+(?:nikal\w*\s+(?:kar\s+)?)?(?P<b>\S+(?:\s+\S+)?)\s+(?:tak|ko|ki\s+taraf|"
                      r"mein)\s+(?:\w+\s+)?(?:jaat|jat|jaa|pahunch|aat|bhej|chal|daud|kood|pass)\w*", c)
        if m:
            a = [eid for _, eid in _mentions(m.group("a")) if eid in CHAIN]
            b = [eid for _, eid in _mentions(m.group("b")) if eid in CHAIN]
            if a and b and a[-1] != b[0] and CHAIN.index(a[-1]) > CHAIN.index(b[0]) and \
                    re.search(r"(?i)electron|e\s*⁻", c):
                out.append(_finding("pathway", f"electrons said to go {a[-1]} → {b[0]}",
                                    "the road runs water → PS II → PQ → b₆f → PC → PS I → Fd → FNR → NADP⁺",
                                    "ncert-bio-11", text))
    for m in re.finditer(r"(?i)(?P<a>[\w ₆⁺]+?)\s+(?:ke\s+acceptor\s+)?se\s+(?P<b>[\w ₆⁺]+?)\s+ke\s+(?:raaste|zariye|through|"
                         r"hote\s+hue|se\s+hokar)\s+(?P<c>[\w ₆⁺]+?)\s+(?:tak|ko|mein|ki\s+taraf)\b", text):
        ids = []
        for part in ("a", "b", "c"):
            got = [eid for _, eid in _mentions(m.group(part)) if eid in CHAIN]
            ids.append(got[-1] if got else None)
        a, b, c = ids
        if a and b and c:
            ia, ib, ic = CHAIN.index(a), CHAIN.index(b), CHAIN.index(c)
            if not ia < ib < ic:
                out.append(_finding("pathway", f"electrons said to go {a} → {b} → {c}",
                                    "the road runs water → PS II → PQ → b₆f → PC → PS I → Fd → FNR → NADP⁺",
                                    "ncert-bio-11", text))
    # "PS I/PS II ke acceptor se Fd": Fd takes from PS I
    for m in re.finditer(r"(?i)(ps\s*i{1,2}|ps\s*[12])\s+ke\s+acceptor\s+se\s+(fd|ferredoxin)", text):
        if re.search(r"(?i)ii|2", m.group(1)):
            out.append(_finding("pathway", "ferredoxin said to take electrons from PS II", "Fd takes them from PS I",
                                "ncert-bio-11", text))
    return out


def _roles(text: str) -> list:
    """Who does what: the site of water splitting and its side, the enzyme of NADPH, the agents' effect on H⁺."""
    out = []
    if re.search(r"(?i)\b(paani|water|h₂o)\b", text) and re.search(r"(?i)\b(toot|tod|split|photolysis|oxidi[sz])", text):
        site = re.search(r"(?i)(?:paani|water)\s+(?:ka\s+|is\s+)?(?:ps\s*(i{1,2}|[12])|photosystem\s+(i{1,2}))\s+(?:ke\s+paas|par|mein|at|near)"
                         r"\s+(?:hi\s+)?(?:toot|tod|split)|(?:toot|split)\w*\s+(?:at|near)\s+(?:ps\s*(i{1,2}|[12])|photosystem\s+(i{1,2}))\b", text)
        if site and not NEG.search(text):
            which = next(g for g in site.groups() if g)
            if which.lower() in ("i", "1"):
                out.append(_finding("site", "water said to be split at PS I", "water is split at PS II",
                                    "ncert-bio-11", text))
        if re.search(r"(?i)(?:toot|tod|split)\w*[^.;]{0,25}?\b(?:jo\s+)?(?:thaili\s+ke\s+bahar|outer\s+side\s+par|stroma\s+ki\s+taraf)"
                     r"\s*(?:hota|hoti|hai|par|mein)|(?:outer|bahari|baahari)\s+side\s+par,?\s+stroma\s+ki\s+taraf",
                     text) and not NEG.search(text) and not re.search(r"(?i)\b(whether|ya|or)\b", text):
            out.append(_finding("site", "water said to be split on the outer (stroma) side",
                                "PS II splits water on the lumen side, inside the thylakoid", "ncert-bio-11", text))
        if re.search(r"(?i)H\s*⁺", text) and re.search(r"(?i)stroma\s+mein\s+(?:chhoot|nikal|release|aa)\w*", text) \
                and not NEG.search(text):
            out.append(_finding("site", "water's H⁺ said to be freed into the stroma",
                                "they are freed into the lumen", "ncert-bio-11", text))
    m = re.search(r"(?i)(reduction|nadph\s+bana\w*)\s+(?:ko\s+)?(?:karaane|karne|banane)\s+wala\s+(?:enzyme\s+)?"
                  r"([\w ]+?)\s+hai", text)
    if m:
        got = [eid for _, eid in _mentions(m.group(2))]
        if got and got[0] not in ("fnr",):
            out.append(_finding("role", f"{got[0]} said to make NADPH", "FNR (NADP reductase) reduces NADP⁺ to NADPH",
                                "ncert-bio-11", text))
    # an agent and what it does to the H⁺ of a place
    plain = re.sub(r"(?i)nadph\s*\+\s*H\s*[⁺+]", "NADPH", text)        # "NADPH + H⁺" is the book's notation
    for m in re.finditer(r"(?i)(?P<agent>\bfnr|nadp\s+reductase|atp\s+synthase|\bpq\b|plastoquinone|nadph\s+(?:ban|bann)\w*)"
                         r"[^.;]{0,40}?\b(?P<place>stroma|lumen)\s+(?P<post>ke|ka|ki|mein|me|se)\s+(?:ek\s+aur\s+|aur\s+|kuch\s+)?"
                         r"H\s*⁺\s+(?:\w+\s+)?(?P<verb>kharch|istemal|use|utha|le\b|lete|leta|ghat|kam|bhar|bana|bante|banta|"
                         r"paida|chhod|nikal|zyada|jyada|badh)\w*", plain):
        agent = [eid for _, eid in _mentions(m.group("agent"))] or ["nadph"]
        a = agent[0]
        place = m.group("place").lower()
        effect = -1 if re.match(r"(?i)kharch|istemal|use|utha|le|ghat|kam", m.group("verb")) else +1
        if effect > 0 and m.group("post").lower() in ("ke", "ka", "ki", "se") and \
                re.match(r"(?i)bhar|chhod|nikal", m.group("verb")):
            continue                                  # "stroma ke H⁺ (andar) bhar": the place is where they come from
        source = FACTS["h_source"].get(a)
        if effect < 0 and source and place != source and m.group("post").lower() in ("ke", "ka", "ki", "se") and \
                not _negated(text, m.start(), m.end()):
            out.append(_finding("role", f"{a} said to take H⁺ from the {place}", f"{a} takes its H⁺ from the {source}",
                                "ncert-bio-11", text))
            continue
        want = FACTS["h_effect"].get((a, place))
        if want is not None and want != effect and not NEG.search(text):
            out.append(_finding("role", f"{a} said to {'take' if effect < 0 else 'add'} {place} H⁺",
                                f"{a} {'takes' if want < 0 else 'adds'} {place} H⁺", "ncert-bio-11", text))
        if want is None and a == "atp_synthase" and effect < 0 and place == "stroma":
            out.append(_finding("role", "ATP synthase said to use up stroma H⁺",
                                "ATP synthase lets lumen H⁺ back into the stroma", "ncert-bio-11", text))
    # making NADPH takes away a stroma H⁺, whatever words say when it forms
    for c in re.split(r"[.;]", plain):
        if re.search(r"(?i)nadph\s+(?:ban|bann|form)\w*|nadph\s+ke\s+bante|nadph\s+bante", c) and not NEG.search(c) and \
                re.search(r"(?i)H\s*⁺\s+(?:\w+\s+)?(?:bante|banta|banti|paida|nikalte|nikalta|release|chhoot|" + UP + r")\b", c) and \
                not re.search(r"(?i)H\s*⁺\s+(?:\w+\s+)?(?:kharch|istemal|use|ghat|kam|le\b|lete|leta)", c):
            out.append(_finding("role", "H⁺ said to be added when NADPH forms", "NADPH formation takes a stroma H⁺ away",
                                "ncert-bio-11", text))
    only = re.search(r"(?i)\b(?:sirf|keval|only|bas)\s+(?:do\s+|2\s+)?electron\w*\s+(?:hi\s+)?(?:kaafi|chahiye|lagte|zaroori|"
                     r"needed|enough|se\s+(?:hi\s+)?(?:ban|ho)\w*)", text)
    if only and re.search(r"(?i)nadp", text) and not _negated(text, only.start(), only.end()) and not re.search(r"(?i)H\s*⁺\s+(?:\w+\s+)?(?:bhi|also)\s+(?:chahiye|lagta|lagte|zaroori|needed)", text):
        out.append(_finding("role", "electrons alone said to be enough for NADPH", "NADP⁺ needs 2e⁻ and one H⁺",
                            "ncert-bio-11", text))
    return out


def _charges(text: str) -> list:
    out = []
    for m in re.finditer(r"(?i)(H\s*⁺|protons?|electrons?)(?!\w)[^.;]{0,30}?\b(?:(positive|negative|dhanaatmak|rinaatmak)\s+charge|"
                         r"charge\s+(?:\w+\s+)?(positive|negative|dhanaatmak|rinaatmak))", text):
        sp = "electron" if m.group(1).lower().startswith("electron") else "h_plus"
        word = m.group(2) or m.group(3)
        said = +1 if word.lower() in ("positive", "dhanaatmak") else -1
        if said != FACTS["charge"][sp] and not _negated(text, m.start(), m.end()):
            out.append(_finding("charge", f"{m.group(1)} said to carry a {word} charge",
                                f"{m.group(1)} is {'positive' if FACTS['charge'][sp] > 0 else 'negative'}", "ncert-bio-11", text))
    if re.search(r"(?i)\b(bina\s+charge\s+wale|uncharged|neutral)\s+H\s*⁺", text):
        out.append(_finding("charge", "H⁺ said to be uncharged", "H⁺ carries one positive charge", "ncert-bio-11", text))
    return out


def _counts(text: str) -> list:
    """Counts that knowledge fixes: membranes of a mitochondrion, electrons per NADPH, H⁺ per water."""
    out = []
    for m in re.finditer(r"(?i)mitochondri\w*\s+(?:ki|mein|me)\s+(?:sirf\s+)?(\w+)\s+membranes?\s+(?:hoti|hota|hai)", text):
        n = _num(m.group(1))
        if n is not None and n != FACTS["membranes"]["mitochondria"]:
            out.append(_finding("count", f"a mitochondrion said to have {m.group(1)} membrane(s)",
                                "it has two: outer and inner", "ncert-bio-resp", text))
    for m in re.finditer(r"(?i)nadp\s*[⁺+]\s+(?:sirf\s+)?(\w+)\s+electrons?\s+(?:lekar|le\s+kar|leke)", text):
        n = _num(m.group(1))
        if n is not None and n != FACTS["nadph_needs"]["electron"]:
            out.append(_finding("count", f"NADP⁺ said to take {m.group(1)} electron(s)", "it takes two (with one H⁺)",
                                "ncert-bio-11", text))
    for m in re.finditer(r"(?i)(\w+)\s+paani\s+ke\s+molecules?\s+toot\w*[^.;]{0,30}?\b(\w+)\s+H\s*⁺", text):
        w, h = _num(m.group(1)), _num(m.group(2))
        if w is not None and h is not None and h != FACTS["h_per_water"] * w:
            out.append(_finding("count", f"{m.group(1)} waters said to give {m.group(2)} H⁺",
                                f"{m.group(1)} waters give {int(FACTS['h_per_water'] * w)} H⁺", "ncert-bio-11", text))
    return out


def _places(text: str) -> list:
    """Where things are: organelles of processes, compartment names, the side H⁺ gather in a mitochondrion, the
    membrane a gradient spans, the ETS's membrane, the sac's being closed."""
    out = []
    for c in re.split(r"[.;]", text):
        if NEG.search(c):
            continue
        for name, (proc, site, right) in PROCESS_SITE.items():
            m = re.search(r"(?i)\b(?:" + proc + r")\b[^.;,]{0,25}?\b(" + PLACES_ANY + r")\s+(?:mein|me|main|ke\s+andar|in)\s+"
                          r"(?:\w+\s+)?(?:hot[aie]|chalt[aie]|hai|hain|occurs?|takes|happens?)", c)
            if m and not re.fullmatch(r"(?i)" + right, m.group(1)):
                out.append(_finding("place", f"{name.replace('_', ' ')} said to happen in the {m.group(1)}",
                                    f"it happens in the {site}", "ncert-bio-resp" if site in ("mitochondria", "matrix",
                                    "cytoplasm") else "ncert-bio-11", text))
        # a compartment described, then named: "… jagah ko X kehte hain", "X is the space …"
        for desc, eid, right, said, called in DESCRIBED:
            m = re.search(r"(?i)(?:" + desc + r")[^.;]{0,30}?(?:ko|is\s+called|kehlati|kehlata)\s+(?:the\s+)?(" +
                          COMPARTMENT_NAMES + r")\b", c) or \
                re.search(r"(?i)\b(" + COMPARTMENT_NAMES + r")\s+(?:wo|woh|vo|is\s+the|yaani)\s+(?:jagah|space|hissa)?\s*"
                          r"(?:hai\s+)?(?:jo\s+)?(?:" + desc + r")", c)
            if m and not re.fullmatch(r"(?i)" + right, m.group(1)):
                out.append(_finding("place", f"the space {said} called the {m.group(1)}", f"it is the {called}",
                                    "ncert-bio-resp" if eid in ("ims", "matrix") else "ncert-bio-11", text))
        # where pumped H⁺ gather in an organelle
        for org, (called, right) in GATHER.items():
            if not re.search(r"(?i)" + _alt(org), text) or not re.search(r"(?i)H\s*⁺|protons?", c):
                continue
            m = re.search(r"(?i)\b(" + GATHER_WRONG[org] + r")\s+(?:mein|me|main|ke\s+andar|in)\s+(?:\w+\s+){0,2}?"
                          r"(jama|ikatth|ikath|gather|accumulat|bhar|badh|collect)\w*", c)
            if m and not re.search(r"(?i)" + right, c):
                out.append(_finding("place", f"H⁺ said to gather in the {m.group(1)} of the {org}",
                                    f"they are pumped into the {called}",
                                    "ncert-bio-resp" if org == "mitochondria" else "ncert-bio-11", text))
    if re.search(r"(?i)(electron\s+transport\s+system|\bets\b)", text) and \
            re.search(r"(?i)(baahari|outer)\s+(?:mitochondrial\s+)?membrane", text) and not NEG.search(text):
        out.append(_finding("place", "the ETS put on the outer membrane", "it sits in the inner membrane",
                            "ncert-bio-resp", text))
    if re.search(r"(?i)gradient|dhalaan|fark", text) and not NEG.search(text) and \
            re.search(r"(?i)\b(?:chloroplast|mitochondri\w*)\s+(?:ki\s+)?(?:baahari|bahari|outer)\s+(?:membrane|jhilli)|"
                      r"(?:outer|baahari|bahari)\s+(?:chloroplast|mitochondrial)\s+membrane", text):
        out.append(_finding("place", "the H⁺ gradient said to span an outer membrane",
                            "it spans the thylakoid membrane in a chloroplast and the inner membrane in a mitochondrion",
                            "ncert-bio-11", text))
    if re.search(r"(?i)thylakoid|thaili|sac", text) and not NEG.search(text) and \
            re.search(r"(?i)(?:khuli|open|chhed\s+wali|leaky|phati)\s+(?:hui\s+)?(?:thaili|sac|bag)|(?:siron|donon\s+taraf|ek\s+taraf)\s+se\s+khuli",
                      text):
        out.append(_finding("place", "the thylakoid said to be an open sac", "it is a closed sac; that is what keeps "
                            "lumen and stroma apart", "ncert-bio-11", text))
    m = re.search(r"(?i)\b(" + NOT_A_DRIVER + r")\s+(?:ke\s+|ka\s+|ki\s+)?(?:gradient|dhalaan)", text)
    if m and re.search(r"(?i)\batp\b", text) and not NEG.search(text):
        out.append(_finding("coupling", f"ATP's making said to be tied to a gradient of {m.group(1)}",
                            "ATP synthase is driven by the H⁺ (proton) gradient", "ncert-bio-11", text))
    if re.search(r"(?i)\bph\b", text) and not NEG.search(text) and \
            re.search(r"(?i)(?:kul|total|poor[eai]|saar[eai])\s+(?:\w+\s+){0,3}?(?:ginti|number|sankhya|amount|matra|kitne)", text) and \
            re.search(r"(?i)volume|kitna\s+bhi|chahe|regardless|whatever", text):
        out.append(_finding("mathematics", "pH said to count the total H⁺ whatever the volume",
                            "pH depends on how concentrated H⁺ is, not on the total", "ncert-chem-ph", text))
    return out


def _passage(text: str) -> list:
    """What crosses a membrane's oily middle: not H⁺ by itself; electrons go carrier to carrier."""
    out = []
    if NEG.search(text):
        return out
    hard = re.search(r"(?i)\b(mushkil|kathin|asambhav|na-?mumkin|difficult|hard|impossible|rok\w*|ruk\w*|"
                     r"bahut\s+kam|rarely|slow\w*)\b", text)
    easy = re.search(r"(?i)\b(aasaan|asaan|aasaani|asaani|easy|easily|freely|khulkar|sahaj)\w*\b", text)
    if hard and not easy:
        pass                                            # "… guzarna mushkil hai": the membrane keeps them out
    elif re.search(r"(?i)H\s*⁺|unhe|proton", text) and (_has("lipid_layer", text) or re.search(r"(?i)membrane", text)) \
            and (re.search(r"(?i)(aasaani\s+se|asaani\s+se|easily|freely|khulkar|bina\s+(?:kisi\s+)?(?:protein|rukawat|rok|channel|"
                           r"darwaze|madad)|apne\s+aap|khud\s+hi|seedhe)\s*[^.;]{0,30}?(guzar|paar|nikal|chale|cross|aa-?ja|ghus)",
                           text) and (easy or not hard)) and not (hard and easy and hard.start() > easy.start()):
        out.append(_finding("membrane", "H⁺ said to cross the membrane easily on its own",
                            "the membrane's oily middle keeps H⁺ out; they cross through ATP synthase", "ncert-bio-11",
                            text))
    elif re.search(r"(?i)membrane\s+(?:unhe|H\s*⁺\s+ko)\s+[^.;]{0,20}?aar-paar\s+jaane\s+deti", text):
        out.append(_finding("membrane", "the membrane said to let H⁺ through", "it keeps them in", "ncert-bio-11", text))
    if re.search(r"(?i)electron", text) and (_has("lipid_layer", text) or re.search(r"(?i)membrane", text)) and \
            re.search(r"(?i)bina\s+(?:kisi\s+)?(?:carrier|vaahak|madad)|(?:seedhe|directly)\s+(?:lipid|tel|membrane)\s+(?:se|ke\s+beech|through)",
                      text):
        out.append(_finding("membrane", "electrons said to move through the lipid without carriers",
                            "they pass from one carrier to the next", "ncert-bio-11", text))
    return out


def _energy(text: str) -> list:
    out = []
    if re.search(r"(?i)electron", text) and not NEG.search(text) and \
            re.search(r"(?i)energy\s+(?:ko\s+)?(dekar|de\s+kar|chhod\s*kar|khokar|kho\s+kar|gawa\w*|lose|losing|giving|release\w*)",
                      text) and re.search(r"(?i)uchhal|jaag|excit|upar\s+(?:ki\s+)?(?:kaksha|shell|level|jaata|jaate|chadh)|"
                                          r"higher\s+(?:level|shell|orbit)", text):
        out.append(_finding("energy", "an excited electron said to give energy away", "it takes energy in",
                            "ncert-bio-11", text))
    return out


def _stated_arithmetic(text: str) -> list:
    """A difference or sum the line states, checked against values it states itself: "lumen ko pH 5, stroma ko pH 8
    maan lo; stroma ka pH minus lumen ka pH 3 hai"."""
    out = []
    place = r"(lumen|stroma|matrix|intermembrane\s+space|cytoplasm|ghol\s*\w?|glass\s*\w?)"
    sums = list(re.finditer(r"(?i)\b" + place + r"\s+(?:ka|ki|ke)\s+pH\s+(minus|plus|−|-|\+)\s+" + place +
                            r"\s+(?:ka|ki|ke)\s+pH\s*(?:=|hai|barabar|is)?\s*([−+-]?)\s*(\d+(?:\.\d+)?)", text))
    value = {}
    for m in re.finditer(r"(?i)\b" + place + r"\s+(?:ko|ka|ki|ke|mein|me)\s+pH\s*(?:=|ko)?\s*(?:lagbhag\s+)?(\d+(?:\.\d+)?)", text):
        if not any(x.start() <= m.start() < x.end() for x in sums):      # a value stated, not the sum's own number
            value[re.sub(r"\s+", " ", m.group(1).lower())] = float(m.group(2))
    for m in sums:
        a, op, b = re.sub(r"\s+", " ", m.group(1).lower()), m.group(2).lower(), re.sub(r"\s+", " ", m.group(3).lower())
        said = float(m.group(5)) * (-1 if m.group(4) in ("−", "-") else 1)
        if a in value and b in value:
            want = value[a] - value[b] if op in ("minus", "−", "-") else value[a] + value[b]
            if not math.isclose(said, want, abs_tol=1e-9):
                out.append(_finding("mathematics", f"{a} pH {op} {b} pH said to be {said:g}",
                                    f"with the values stated, it is {want:g}", "ncert-chem-ph", text))
    return out


FRAMES = (_relation, _log_scale, _definitions, _chain, _roles, _charges, _counts, _places, _passage, _energy,
          _stated_arithmetic)


def claims(text: str) -> list[str]:
    """What is wrong in one line, read as claims and checked against the knowledge."""
    text = str(text or "")
    if not text.strip() or REPORTED.search(text):            # a belief reported to be broken, or a question
        return []
    out = []
    for frame in FRAMES:
        out += frame(text)
    # the structured reading below: a claim the knowledge contradicts (never one it cannot decide)
    for c, outcome, why in outcomes(text):
        if outcome == CONTRADICTED:
            out.append(_finding(f"claim {c['relation']}", "the line says otherwise", why, _source_of(c), text))
    return list(dict.fromkeys(out))


# a pronoun that points back to the thing the previous sentence was about ("H⁺ … . Unka charge …")
PRONOUNS = {"unka": "ka", "unki": "ki", "unke": "ke", "unhe": "ko", "unhein": "ko", "unko": "ko", "inka": "ka",
            "inki": "ki", "inke": "ke", "inhe": "ko", "inhein": "ko", "inko": "ko", "unpar": "par", "inpar": "par",
            "unmein": "mein", "inmein": "mein", "they": "", "them": "", "their": "'s"}
SPECIES = ("h_plus", "electron", "proton", "oxygen", "nadph", "nadp")
WRITTEN = {"h_plus": "H⁺", "electron": "electron", "proton": "proton", "oxygen": "O₂", "nadph": "NADPH", "nadp": "NADP⁺"}


def resolve(previous: str, text: str) -> tuple:
    """(the line with each pronoun read as the species named last before it, in the line itself or else in the sentence
    before, the species used) or (text, None) when there is no such pronoun or nothing to point back to."""
    pron = re.compile(r"(?i)\b(" + "|".join(PRONOUNS) + r")\b")
    if not pron.search(text):
        return text, None
    before = [eid for _, eid in _mentions(str(previous or "")) if eid in SPECIES]
    here = [(at, eid) for at, eid in _mentions(text) if eid in SPECIES]
    used = []

    def name(m):
        own = [eid for at, eid in here if at < m.start()]
        eid = own[-1] if own else (before[-1] if before else None)
        if eid is None:
            return m.group(0)
        used.append(WRITTEN[eid])
        post = PRONOUNS[m.group(1).lower()]
        return WRITTEN[eid] + ("" if post in ("", "'s") else " " + post) + ("'s" if post == "'s" else "")

    out = pron.sub(name, text)
    return (out, used[-1]) if used else (text, None)


def claims_in_context(previous: str, text: str) -> list[str]:
    """Claims a line makes once its pronouns are read: only those the line alone did not already show."""
    resolved, x = resolve(previous, text)
    if x is None:
        return []
    own = set(claims(text))
    return [f"{c} (reading the pronoun as {x})" for c in claims(resolved) if c not in own]


def film(film_dict: dict) -> list[str]:
    """Every spoken line of a film, read as claims."""
    out, previous = [], ""
    for shot in film_dict.get("shots") or []:
        for n, s in enumerate(shot.get("sentences") or [], 1):
            roman = str(s.get("roman") or "")
            out += [f"{shot.get('id')} sentence {n}: {x}" for x in claims(roman) + claims_in_context(previous, roman)]
            previous = roman
    return out


# ======================================================================================================================
# Claims as structure, judged three ways (Navin and Astra, 18 December 2026: "measure claim extraction coverage
# separately from verification accuracy; explicit supported, contradicted and unverified outcomes").
#
# read(text) turns a line into Claim records (what relation, which object, which quantity, from and to, which agent or
# event, which direction or state), each with the words it came from. judge(claim) decides it against the knowledge
# and the models: SUPPORTED, CONTRADICTED, or UNVERIFIED when the knowledge cannot decide (a slot missing, an
# organelle not named, a relation the tables do not hold). Unverified is never a pass. The frames above stay the
# detectors behind claims(); this layer is the measured, explainable reading.
# ======================================================================================================================
SUPPORTED, CONTRADICTED, UNVERIFIED = "supported", "contradicted", "unverified"
COMPARTMENT = {"lumen": "lumen", "stroma": "stroma", "matrix": "matrix", "intermembrane space": "ims", "ims": "ims",
               "cytoplasm": "cytoplasm", "cytosol": "cytoplasm"}
PLACE_RE = r"(lumen|stroma|matrix|intermembrane\s+space|cytoplasm|cytosol)"
ORGANELLE_OF = {"lumen": "chloroplast", "stroma": "chloroplast", "matrix": "mitochondria", "ims": "mitochondria"}
HIGH_SIDE = {"chloroplast": "lumen", "mitochondria": "ims"}         # more H⁺, lower pH (ncert-bio-11, ncert-bio-resp)
LOW_SIDE = {"chloroplast": "stroma", "mitochondria": "matrix"}
DOWNHILL = {"atp_synthase"}                                           # lets H⁺ back down their gradient, making ATP
UPHILL = {"pq", "b6f", "pump", "complex", "ets"}                     # moves H⁺ up it, from the low side to the high
H_THING = r"(H\s*⁺|H\s*\+|protons?|hydrogen\s+ions?)"
GIVE = r"(?:de(?:ta|ti|te)?\s+(?:hai|hain)|deta|deti|dete|chhod\w*|bhej\w*|gives?|donates?|releases?)"
TAKE = r"(?:le(?:ta|ti|te)?\s+(?:hai|hain)|leta|leti|lete|paata|paati|paate|grahan|receives?|accepts?|takes?)"


class Claim(dict):
    """A claim's slots: relation, thing, quantity, frm, to, agent, place, other, direction, value, words."""


def _place(word: str):
    return COMPARTMENT.get(re.sub(r"\s+", " ", (word or "").lower()).strip())


def _agent(text: str):
    if re.search(r"(?i)atp\s+synthase|atp\s+ban\w*|atp\s+(?:synthesis|making|is\s+made)", text):
        return "atp_synthase"
    if re.search(r"(?i)\bpq\b|plastoquinone|b6f|b₆f|cytochrome|\bpump\w*|respiratory\s+chain|complex|\bets\b", text):
        return "pump"
    return None


def read(text: str) -> list:
    """The claims a line makes, as records. Reported beliefs and questions make none."""
    text = str(text or "")
    if not text.strip() or REPORTED.search(text):
        return []
    out = []
    for clause in re.split(r"(?<=[^0-9])[.;](?=\s|$)", text):
        c = clause.strip()
        if not c:
            continue
        neg = NEG.search(c) is not None
        # MOVE: H⁺ from one place to another ("A se B tak", "from A to B", "A → B"), with what moves them
        for m in re.finditer(r"(?i)" + PLACE_RE + r"\s+(?:se|→|->)\s+(?:\S+\s+){0,6}?" + PLACE_RE +
                             r"\s+(?:tak|mein|me|ki\s+taraf|ke\s+andar)\b|(?i:from\s+the\s+)" + PLACE_RE +
                             r"\s+(?:\w+\s+){0,6}?to\s+the\s+" + PLACE_RE, c):
            a, b = (m.group(1), m.group(2)) if m.group(1) else (m.group(3), m.group(4))
            if re.search(r"(?i)" + H_THING, c):
                out.append(Claim(relation="move", thing="h_plus", frm=_place(a), to=_place(b), agent=_agent(c),
                                 along=_along(c), negated=neg, words=c))
        # GIVE/TAKE: "A H⁺ deta hai aur B leta hai" (A gives, B takes: from A to B)
        m = re.search(r"(?i)" + PLACE_RE + r"\s+(?:\w+\s+){0,2}?" + H_THING + r"?\s*(?:\w+\s+){0,2}?" + GIVE +
                      r"[^.;]{0,40}?\b" + PLACE_RE + r"\s+(?:\w+\s+){0,2}?" + TAKE, c)
        if m and re.search(r"(?i)" + H_THING, c):
            out.append(Claim(relation="move", thing="h_plus", frm=_place(m.group(1)), to=_place(m.group(3)),
                             agent=_agent(c), along=_along(c), negated=neg, words=c))
        # COMPARE: more or fewer H⁺, or a higher or lower pH, in one place than another
        for m in re.finditer(r"(?i)" + PLACE_RE + r"\s+(?:mein|me|ka|ki|ke)\s+(?:pH\s+|H\s*⁺\s+)?(?:\w+\s+){0,2}?"
                             + PLACE_RE + r"\s+se\s+(?:\w+\s+){0,2}?(" + UP + "|" + DOWN + r")\b", c):
            qty = "ph" if re.search(r"(?i)\bpH\b", c[m.start():m.end() + 12]) else (
                "h_plus" if re.search(r"(?i)" + H_THING, c) else None)
            out.append(Claim(relation="compare", quantity=qty, place=_place(m.group(1)), other=_place(m.group(2)),
                             direction=+1 if re.fullmatch(UP, m.group(3), re.I) else -1, negated=neg, words=c))
        # CHARGE: a species and the sign of its charge
        for m in re.finditer(r"(?i)" + r"(H\s*⁺|protons?|electrons?)(?!\w)[^.;]{0,30}?\b(?:(positive|negative|dhanaatmak|"
                             r"rinaatmak)\s+charge|charge\s+(?:\w+\s+)?(positive|negative|dhanaatmak|rinaatmak))", c):
            word = (m.group(2) or m.group(3)).lower()
            owner = re.match(r"(?i)\s+(?:on|of)\s+(?:the\s+|a\s+|an\s+)?(\S+)", c[m.end():])
            if owner and not re.match(r"(?i)H\s*⁺|protons?|electrons?|it|them|each", owner.group(1)):
                continue                                  # "… a positive charge on NADPH": the charge is another's
            out.append(Claim(relation="charge", thing="electron" if m.group(1).lower().startswith("electron") else "h_plus",
                             value=+1 if word in ("positive", "dhanaatmak") else -1,
                             negated=_negated(c, m.start(), m.end()), words=c))
        # LOG: a factor over pH units
        for m in re.finditer(r"(?i)\b(\w+)\s+(?:number|unit|ank)\w*\s+(?:ke|ka)\s+(?:fark|badlaav|antar)\b[^.;]{0,60}?\b(\w+)\s+guna"
                             r"|\b(\w+)\s+guna\b[^.;]{0,60}?\b(\w+)\s+(?:number|unit|ank)\w*", c):
            k, f = (m.group(1), m.group(2)) if m.group(1) else (m.group(4), m.group(3))
            more_h = re.search(r"(?i)" + H_THING + r"[^.;]{0,40}?guna|guna\s+(?:zyada|adhik|badh)\w*\s+" + H_THING, c)
            fewer_h = re.search(r"(?i)guna\s+(?:kam|ghat)\w*", c)
            out.append(Claim(relation="log", units=_num(k), factor=_num(f), sign=_ph_sign(c),
                             h_change=-1 if fewer_h else +1 if more_h else None, negated=neg, words=c))
    # ORDER: the electrons' road, hop by hop, written with arrows or "A se B tak"
    for clause in re.split(r"[.;,]|\b(?:aur|and|phir|then)\b", text):
        if not re.search(r"(?i)electron|e\s*⁻", clause) or re.search(r"(?i)\b(wapas|back|reverse|ulta|cyclic)\b", clause):
            continue
        hops = []
        parts = re.split(r"→|->", clause)
        if len(parts) > 1:
            ends = [[eid for _, eid in _mentions(x) if eid in CHAIN] for x in parts]
            hops = [(a[-1], b[0]) for a, b in zip(ends, ends[1:]) if a and b and a[-1] != b[0]]
        else:
            m = re.search(r"(?i)(\S+(?:\s+\S+)?)\s+se\s+(?:nikal\w*\s+(?:kar\s+)?)?(\S+(?:\s+\S+)?)\s+(?:tak|ko|ki\s+taraf)\s+", clause)
            if m:
                a = [eid for _, eid in _mentions(m.group(1)) if eid in CHAIN]
                b = [eid for _, eid in _mentions(m.group(2)) if eid in CHAIN]
                if a and b and a[-1] != b[0]:
                    hops = [(a[-1], b[0])]
        for a, b in hops:
            out.append(Claim(relation="order", frm=a, to=b, negated=NEG.search(clause) is not None, words=clause.strip()))
    # SITE: where a process happens
    for name, (proc, site, right) in PROCESS_SITE.items():
        m = re.search(r"(?i)\b(?:" + proc + r")\b[^.;,]{0,25}?\b(" + PLACES_ANY + r")\s+(?:mein|me|main|ke\s+andar|in)\s+"
                      r"(?:\w+\s+)?(?:hot[aie]|chalt[aie]|hai|hain|occurs?|takes|happens?)", text)
        between = text[m.start():m.start(1)] if m else ""
        if m and (re.search(r"(?i)^\S+(?:\s+\S+)?\s+(?:mein|me|main|ke\s+dauraan|during|in)\s", between) or
                  re.search(r"(?i)" + H_THING + r"|electrons?|oxygen|O₂|ATP|NADPH", between)):
            m = None                                      # "photosynthesis mein H⁺ … lumen mein": H⁺'s place, not its
        if m:
            out.append(Claim(relation="site", process=name, place=m.group(1).lower(), right=right, site=site,
                             negated=_negated(text, m.start(), m.end()), words=text))
    # COUNT: membranes of a mitochondrion, electrons per NADPH, H⁺ per water
    for m in re.finditer(r"(?i)mitochondri\w*\s+(?:ki|mein|me|has|have)\s+(?:sirf\s+|only\s+)?(\w+)\s+membranes?", text):
        out.append(Claim(relation="count", what="mitochondrial membranes", value=_num(m.group(1)),
                         right=FACTS["membranes"]["mitochondria"], negated=_negated(text, m.start(), m.end()), words=text))
    for m in re.finditer(r"(?i)nadp\s*[⁺+]\s+(?:ko\s+)?(?:sirf\s+)?(\w+)\s+electrons?", text):
        out.append(Claim(relation="count", what="electrons per NADPH", value=_num(m.group(1)),
                         right=FACTS["nadph_needs"]["electron"], negated=_negated(text, m.start(), m.end()), words=text))
    # PARTITION (read over the whole line): an intensive quantity when one solution is only divided, nothing added
    diluted = re.search(r"(?i)(?<!bina\s)paani\s+(?:mila|daal|jod)\w*|dilut|(?<!without\s)adding\s+water", text)
    if re.search(r"(?i)\bpH\b", text) and re.search(r"(?i)\b(baant|baat|divide|split|half|aadh|hisson)\w*", text) and \
            not diluted:
        tail = re.split(r"(?i)\b(?:baant|baat|divide|split|hisson)\w*", text, maxsplit=1)[-1]
        said = 0 if re.search(r"(?i)\b(utna\s+hi|jitna\s+hi|wahi|same|unchanged|nahi\s+badl|pehle\s+jaisa)", tail) else (
            +1 if re.search(r"(?i)\bpH\b[^.;]{0,30}?" + UP, tail) else
            -1 if re.search(r"(?i)\bpH\b[^.;]{0,30}?" + DOWN, tail) else None)
        out.append(Claim(relation="partition", quantity="ph", direction=said, negated=False, words=text))
    return out


def _along(c: str):
    if re.search(r"(?i)dhalaan\s+ke\s+(?:saath|sath|anusaar)|down\s+(?:the|its)\s+gradient|along", c):
        return +1
    if re.search(r"(?i)dhalaan\s+ke\s+(?:ulat|viruddh|khilaaf)|against\s+(?:the|its)\s+gradient|up\s+(?:the|its)\s+gradient", c):
        return -1
    return None


def _ph_sign(c: str):
    if re.search(r"(?i)\bpH\b[^.;]{0,40}?\b(badh\w*|rise\w*|increase\w*|badhotri)", c):
        return +1
    if re.search(r"(?i)\bpH\b[^.;]{0,40}?\b(gir\w*|ghat\w*|fall\w*|drop\w*|decrease\w*|giraavat)", c):
        return -1
    return None


def judge(claim: Claim) -> tuple:
    """(outcome, why) for one claim, from the knowledge and the models; negated claims are judged as their opposite
    only where the opposite is decided, else unverified."""
    r = claim.get("relation")
    if r == "move":
        a, b, agent = claim.get("frm"), claim.get("to"), claim.get("agent")
        org = ORGANELLE_OF.get(a) or ORGANELLE_OF.get(b)
        if not (a and b and org) or ORGANELLE_OF.get(a) != ORGANELLE_OF.get(b) or a == b:
            return UNVERIFIED, "the two places are not one membrane's two sides"
        downhill = (a == HIGH_SIDE[org] and b == LOW_SIDE[org])
        uphill = (a == LOW_SIDE[org] and b == HIGH_SIDE[org])
        if agent == "atp_synthase":
            ok = downhill
        elif agent == "pump":
            ok = uphill
        elif claim.get("along") is not None:
            ok = downhill if claim["along"] > 0 else uphill
        else:
            return UNVERIFIED, "nothing says what moves them"
        if claim.get("along") is not None and agent == "atp_synthase" and claim["along"] < 0:
            ok = False
        if claim.get("negated"):
            return UNVERIFIED, "a negated movement"
        return (SUPPORTED if ok else CONTRADICTED,
                f"{agent or 'the flow'} moves H⁺ {'down' if agent == 'atp_synthase' or (claim.get('along') or 0) > 0 else 'up'} "
                f"their gradient: {HIGH_SIDE[org] if agent == 'atp_synthase' else LOW_SIDE[org]} → "
                f"{LOW_SIDE[org] if agent == 'atp_synthase' else HIGH_SIDE[org]}")
    if r == "compare":
        p, q, d = claim.get("place"), claim.get("other"), claim.get("direction")
        org = ORGANELLE_OF.get(p)
        if not (claim.get("quantity") and p and q and org and ORGANELLE_OF.get(q) == org and p != q):
            return UNVERIFIED, "not one membrane's two sides, or no quantity"
        more_h = p == HIGH_SIDE[org]
        want = (+1 if more_h else -1) * (1 if claim["quantity"] == "h_plus" else -1)
        if claim.get("negated"):
            return UNVERIFIED, "a negated comparison"
        return (SUPPORTED if d == want else CONTRADICTED,
                f"the {HIGH_SIDE[org]} holds more H⁺ (a lower pH) than the {LOW_SIDE[org]}")
    if r == "partition":
        if claim.get("direction") is None or claim.get("negated"):
            return UNVERIFIED, "what happens to the pH is not said plainly"
        return (SUPPORTED if claim["direction"] == 0 else CONTRADICTED,
                "pH is intensive: dividing one solution, adding nothing, leaves it unchanged")
    if r == "charge":
        right = FACTS["charge"][claim["thing"]]
        if claim.get("negated"):
            return (SUPPORTED if claim["value"] != right else CONTRADICTED), "a negated charge"
        return (SUPPORTED if claim["value"] == right else CONTRADICTED), f"{claim['thing']} is {'+' if right > 0 else '−'}"
    if r == "log":
        k, f = claim.get("units"), claim.get("factor")
        if k is None or f is None or claim.get("negated"):
            return UNVERIFIED, "the units or the factor are not numbers"
        if not math.isclose(f, 10 ** k):
            return CONTRADICTED, f"{k:g} pH units are 10^{k:g} times, not {f:g}"
        if claim.get("sign") is not None and claim.get("h_change") is not None and claim["sign"] == claim["h_change"]:
            return CONTRADICTED, "more H⁺ lowers the pH; fewer raise it"
        return SUPPORTED, f"{k:g} pH units are 10^{k:g} times"
    if r == "order":
        if claim.get("negated"):
            return UNVERIFIED, "a negated hop"
        a, b = CHAIN.index(claim["frm"]), CHAIN.index(claim["to"])
        return (SUPPORTED if a < b else CONTRADICTED), "the road runs water → PS II → PQ → b₆f → PC → PS I → Fd → FNR → NADP⁺"
    if r == "site":
        if claim.get("negated"):
            return UNVERIFIED, "a negated place"
        ok = re.fullmatch(r"(?i)" + claim["right"], claim["place"]) is not None
        return (SUPPORTED if ok else CONTRADICTED), f"{claim['process'].replace('_', ' ')} happens in the {claim['site']}"
    if r == "count":
        if claim.get("value") is None or claim.get("negated"):
            return UNVERIFIED, "the count is not a number, or is negated"
        return (SUPPORTED if claim["value"] == claim["right"] else CONTRADICTED), f"{claim['what']}: {claim['right']}"
    return UNVERIFIED, "no knowledge for this relation"


def _source_of(claim: Claim) -> str:
    """Where the knowledge behind a judged claim comes from."""
    r = claim.get("relation")
    if r in ("partition", "log"):
        return "ncert-chem-ph"
    places = {claim.get("frm"), claim.get("to"), claim.get("place"), claim.get("other"), claim.get("site")}
    if places & {"matrix", "ims", "mitochondria", "cytoplasm"} or "mitochondrial" in str(claim.get("what", "")):
        return "ncert-bio-resp"
    return "ncert-bio-11"


def outcomes(text: str) -> list:
    """[(claim, outcome, why)] for every claim the line makes."""
    return [(c, *judge(c)) for c in read(text)]


def taraf(naam: str, paas: str) -> str:
    """The compartment in which a thing is met beside what ``paas`` names ("Paani", "PS II paas se": "lumen"); "" when nothing is known of it."""
    hai = lambda who, text: any(re.search(rf"(?i)(?<!\w){p}(?!\w)", text or "") for p in NAMES[who])
    return next((side for (a, b), side in PAAS_KI_TARAF.items() if hai(a, naam) and hai(b, paas)), "")
