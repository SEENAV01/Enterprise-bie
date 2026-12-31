"""Which way is "more" on a scale: "greater redox potential" and its like (``bie.paimana/1``, 31 December 2026).

Navin's review of the film and the notes of 11.6: "Greater redox potential ki scientific wording film aur notes dono mein dobara
verify karke sudharo." The four lines were not false: on the book's own figure the acceptor of PS I stands higher, and higher there is more
negative. What they left out is that this is the FIGURE's way of speaking. In every chemistry book a greater reduction potential is a more
positive one, and pulls electrons harder; whoever carries the book's phrase there has learned the opposite. And nowhere was it said what
the number says of an electron.

The fault is not one heading's. Many scales can be read two ways: their values are mostly negative (electron gain enthalpy, water
potential, the energy of what is bound), or small means strong (pH, pKa, Km, a star's magnitude). So the scales are data here, and any
heading, note or answer that names one is asked three things:

- ``ulta``: does what is said to follow go with that end? ("a more negative redox potential pulls the electron harder" does not);
- ``kidhar``: a bare "greater"/"zyada"/"kam" on a scale of negative values: greater which way, more negative or more positive?
- ``do_matlab``: the book's phrase runs against the usual one: both ways are said near it, which one here and which one elsewhere.

The first is a fault. The other two are for the writer to look at again. No AI is asked; what is right is taken from the source named with
each scale."""
from __future__ import annotations

import re

SCHEMA = "bie.paimana/1"
MINUS = r"(?:zyada\s+(?:hi\s+)?(?:negative|minus)|more\s+negative|kam\s+positive|less\s+positive|(?:sabse|bahut|utna\s+hi)\s+(?:zyada\s+)?negative)"
PLUS = r"(?:zyada\s+(?:hi\s+)?(?:positive|plus)|more\s+positive|kam\s+negative|less\s+negative|(?:sabse|bahut|utna\s+hi)\s+(?:zyada\s+)?positive)"
BADA = r"(?:zyada|bada|badi|badhe|badhne|badhta|badhti|oonch[aie]|greater|higher|more|sabse\s+zyada|sabse\s+bad[ai])"
CHHOTA = r"(?:kam|chhot[aie]|ghate|ghatne|ghatta|ghatti|neech[aie]|smaller|lower|less|sabse\s+kam)"
NAHI = re.compile(r"(?i)\b(?:nahi|nahin|na|galat|ulta|not|never)\b")
CHHODE = r"electron\w*[^.;,]{0,30}?\b(?:de\s+de\w*|det[aie]|dene|chhod\w*|kho\w*|give|gives|dheel[aei]\w*|dheele)\b"
KHEENCHE = r"electron\w*[^.;,]{0,40}?\b(?:kheench\w*|khinchav|jakad\w*|le\s+le\w*|let[aie]|lene|kas\s*kar\s+pakad\w*|zor\s+se\s+pakad\w*|pull\w*|accept\w*)\b"

# id, how it is named, whether its values are mostly negative, what goes with a GREATER value (+1) and with a smaller one (-1), the book's own
# way where it runs the other way, what is right in words the writer can use, and where it stands
PAIMANE: tuple = (
    {"id": "redox", "naam": r"(?:redox|reduction|standard\s+electrode|electrode)\s+potentials?", "minus": True,
     "asar": ((-1, CHHODE + r"|\b(?:strong|accha|behtar)\s+(?:reducing\s+agent|reductant|donor)\b"), (+1, KHEENCHE + r"|\b(?:strong|accha|behtar)\s+(?:oxidi[sz]ing\s+agent|oxidant|acceptor)\b")),
     "kitaab": {"kahan": "NCERT 11 Biology, 11.6 (Z scheme)", "shabd": r"\b(?:greater|higher|zyada|bada)\s+redox\s+potential\b", "yahan": "zyada negative"},
     "sach": "redox potential says how strongly a molecule pulls an electron: more positive pulls harder, more negative lets it go more easily (its electron has more energy). On the Z scheme's figure "
             "'greater' is higher, and higher there is more negative; in Chemistry a greater reduction potential is a more positive one",
     "srot": "NCERT Class 11 Chemistry, Redox Reactions (a negative E° is a stronger reducing agent than H⁺/H₂); Govindjee, University of Illinois, The Z-scheme (what stands higher has a lower, more negative, potential)"},
    {"id": "pka", "naam": r"pK\s*a|pKₐ", "minus": False, "asar": ((-1, r"\b(?:strong|zyada\s+strong|tez)\s+acid\b"), (+1, r"\b(?:weak|kamzor|kam\s+strong)\s+acid\b")),
     "sach": "a smaller pKa is a stronger acid", "srot": "NCERT Class 11 Chemistry, Equilibrium"},
    {"id": "egh", "naam": r"electron\s+gain\s+enthalp(?:y|ies)", "minus": True, "asar": ((-1, KHEENCHE), (+1, r"electron\w*[^.;,]{0,40}?\b(?:mushkil|muskil)\b")),
     "sach": "a more negative electron gain enthalpy: more energy comes out when an electron is added, so it is added more readily", "srot": "NCERT Class 11 Chemistry, Classification of Elements and Periodicity"},
    {"id": "psi", "naam": r"water\s+potentials?", "minus": True, "asar": ((+1, r"\bpaani\w*[^.;,]{0,40}?\b(?:nikal\w*|bahar)\b"), (-1, r"\bpaani\w*[^.;,]{0,40}?\b(?:andar|khinch\w*|kheench\w*)\b")),
     "sach": "pure water stands at zero and everything else below it; water goes from the higher (less negative) water potential to the lower (more negative)", "srot": "Taiz and Zeiger, Plant Physiology and Development, ch. 3"},
    {"id": "bandhan", "naam": r"(?:potential|total)\s+energy", "minus": True, "asar": ((-1, r"\b(?:zyada\s+stable|mazboot\w*\s+(?:bandh\w*|juda|jude)|stable)\b"), (+1, r"\b(?:unstable|kam\s+stable|dheel\w*\s+bandh\w*)\b")),
     "sach": "for what is bound (an electron in an atom, a satellite, two joined atoms) the energy is below zero: more negative is more tightly bound and more stable", "srot": "NCERT Class 11 Physics, Gravitation; NCERT Class 11 Chemistry, Structure of Atom"},
    {"id": "magnitude", "naam": r"(?:taare|tare|star)\w*\s+(?:ka|ki|ke)?\s*(?:apparent\s+|absolute\s+)?magnitude", "minus": True, "asar": ((-1, r"\b(?:zyada\s+chamak\w*|chamkeela|chamkila|bright\w*)\b"), (+1, r"\b(?:dhundhl\w*|kam\s+chamak\w*|dim|faint)\b")),
     "sach": "a star's magnitude is smaller the brighter it is", "srot": "Encyclopaedia Britannica, 'magnitude' (astronomy)"},
    {"id": "km", "naam": r"K\s*m\b|Kₘ", "minus": False, "asar": ((-1, r"\b(?:affinity\s+zyada|zyada\s+affinity|high\w*\s+affinity|mazbooti\s+se\s+pakad\w*)\b"), (+1, r"\b(?:affinity\s+kam|kam\s+affinity|low\w*\s+affinity)\b")),
     "sach": "a smaller Km: half of the full speed is reached with less substrate, a higher affinity", "srot": "Lehninger, Principles of Biochemistry, ch. 6"},
)
PAAS = 3                             # so many sentences on either side in which the other way may be said


def _disha(text: str, minus: bool) -> tuple:
    """(+1 | -1 | None, was the sign said?): which end of the scale a clause speaks of."""
    signed = [(m.start(), -1) for m in re.finditer("(?i)" + MINUS, text)] + [(m.start(), +1) for m in re.finditer("(?i)" + PLUS, text)]
    if signed:
        return min(signed)[1], True
    if minus and (m := re.search(r"(?i)\b(negative|positive)\b", text)):
        return (-1 if m.group(1).lower() == "negative" else +1), True
    return None, False


def _vaakya(text: str) -> list:
    return [s.strip() for s in re.split(r"(?<=[.!?;])\s+|\n+", str(text or "")) if s.strip()]


def _taraf(clause: str, p: dict):
    """+1 | -1 | None: which end of scale ``p`` a clause speaks of."""
    way = _disha(clause, p["minus"])[0]
    if way is None and not p["minus"]:
        m = re.search(r"(?i)\b" + CHHOTA + r"\b[^.;,]{0,20}?\b(?:" + p["naam"] + r")|\b(?:" + p["naam"] + r")(?!\w)[^.;,]{0,20}?\b" + CHHOTA + r"\b", clause)
        n = re.search(r"(?i)\b" + BADA + r"\b[^.;,]{0,20}?\b(?:" + p["naam"] + r")|\b(?:" + p["naam"] + r")(?!\w)[^.;,]{0,20}?\b" + BADA + r"\b", clause)
        way = -1 if m and not n else +1 if n and not m else None
    return way


def _tukde(sentence: str, p: dict) -> list:
    """The clauses of a sentence with the end of scale ``p`` each speaks of: [(clause, way)]. What follows from a clause ("..., isliye electron ko zor se kheenchta hai") speaks of the same thing as the clause and takes its
    end, and so does what a reason is given for ("..., kyunki uska potential zyada negative hai"). A clause that has an end of its own keeps it: "woh electron dheela pakadta hai, isliye electron zyada positive potential wale ke paas jaata
    hai" speaks of two molecules, and is true (31 December 2026: a right sentence of 11.6 was sent back for that, twice)."""
    out = []
    for part in re.split(r"[;:]|,\s*(?=(?:aur|lekin|par|jabki|zyada|kam)\b)|\b(?:jabki|lekin)\b", sentence):
        bits = re.split(r"(?i)(?:,\s*|\s+)(?=(?:isliye|isi\s+liye|kyunki|kyonki|because|so|therefore)\b)", part)
        got = [(b, _taraf(b, p)) for b in bits]
        for i, (b, way) in enumerate(got):
            if way is None and i and got[i - 1][1] is not None:
                got[i] = (b, got[i - 1][1])
            elif way is None and i + 1 < len(got) and re.match(r"(?i)\s*(?:kyunki|kyonki|because)\b", got[i + 1][0]):
                got[i] = (b, got[i + 1][1])
        out += got
    return out


def check(text: str, pehle_baad: str = "") -> list:
    """What is wrong or unsaid of the scales a text names: [{"kind": ulta|kidhar|do_matlab, "key", "says", "why"}], in text order. ``pehle_baad``: words that stand by it (a
    card's other sentences, the lines before and after), in which the other way may have been said."""
    out, lines = [], _vaakya(text)
    for i, s in enumerate(lines):
        for p in PAIMANE:
            name = re.search(r"(?i)\b(?:" + p["naam"] + r")(?!\w)", s) or (re.search(r"(?i)\b(?:" + p["naam"] + r")(?!\w)", lines[i - 1]) if i and re.search(r"(?i)\b(?:potential|enthalpy|energy|magnitude)\b|^(?:yeh|jitna|zyada|kam)\b", s) else None)
            if not name:
                continue
            here = s if name.string is s else ""
            near = " ".join(lines[max(0, i - PAAS):i + PAAS + 1]) + " " + pehle_baad
            for clause, way in _tukde(s, p):
                if way is None or NAHI.search(clause):
                    continue
                for sign, words in p["asar"]:
                    m = re.search("(?i)" + words, clause)
                    rest = clause[:m.start()] + " " + clause[m.end():] if m else clause      # "less stable" is not "stable"
                    if m and sign != way and not any(re.search("(?i)" + w, rest) for q, w in p["asar"] if q == way):
                        out.append({"kind": "ulta", "key": p["id"], "says": clause.strip(), "why": f"the other end of the scale does that: {p['sach']} ({p['srot']})"})
                        break
            book = p.get("kitaab")
            if book and here and re.search("(?i)" + book["shabd"], s):
                has = [bool(re.search(r"(?i)\b" + w + r"\b", near)) for w in ("negative", "positive")]
                usual = re.search(r"(?i)(?:chemistry|rasayan|aam\s+taur|baaki\s+(?:jagah|kitab|book)\w*|doosri\s+(?:jagah|kitab|book)\w*|elsewhere|usual\w*)[^.]{0,140}\bpositive\b|\bpositive\b[^.]{0,140}(?:chemistry|aam\s+taur|baaki\s+(?:jagah|kitab|book)\w*|doosri\s+(?:jagah|kitab|book)\w*)", near)
                if not has[0]:
                    out.append({"kind": "kidhar", "key": p["id"], "says": s, "why": f"which way is it greater here? In {book['kahan']} it is {book['yahan']}: {p['sach']} ({p['srot']})"})
                elif not usual:
                    out.append({"kind": "do_matlab", "key": p["id"], "says": s, "why": f"the book's phrase runs against the usual one, and only the book's way is said near it. Say both, each with its place: {p['sach']} ({p['srot']})"})
            elif p["minus"] and here and re.search(r"(?i)\b(?:" + BADA + "|" + CHHOTA + r")\s+(?:" + p["naam"] + r")(?!\w)", s) and p["id"] != "bandhan" and not re.search(r"(?i)\b(?:negative|positive|minus|plus)\b", near):
                out.append({"kind": "kidhar", "key": p["id"], "says": s, "why": f"its values lie below zero, so greater which way: more negative or less? {p['sach']} ({p['srot']})"})
    seen, got = set(), []
    for f in out:
        if (f["kind"], f["key"], f["says"]) not in seen and not (f["kind"] != "ulta" and (f["kind"], f["key"]) in {(g["kind"], g["key"]) for g in got}):      # asked once
            seen.add((f["kind"], f["key"], f["says"]))
            got.append({**f, "start": max(0, str(text).find(f["says"][:40]))})
    return got


def naam_liye(text: str) -> list:
    """The scales a text names: what a writer is told of before he writes on them (``sach`` and where it stands)."""
    return [p for p in PAIMANE if re.search(r"(?i)\b(?:" + p["naam"] + r")(?!\w)", str(text or ""))]
